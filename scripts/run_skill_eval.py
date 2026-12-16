"""Opt-in paired routing evaluation runner (`with` vs `without` catalog + `pass^k`).

Defaults to `--dry-run` (zero network/LLM calls, zero quota usage).
Pass `--execute` explicitly to invoke a local CLI (`claude` or `codex`) across
`evals/activation.json`, write raw run results to `.scratch/reports/evals/`,
and grade `pass@k` / `pass^k` via `workflow_eval.grade_runs`.
"""

import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

from check_repo import extract_frontmatter_description, parse_frontmatter
from workflow_eval import grade_runs


ROOT = Path(__file__).resolve().parents[1]


def build_local_catalog():
    auto_entries = []
    manual_entries = []
    for sdir in sorted((ROOT / "skills").iterdir()):
        sfile = sdir / "SKILL.md"
        if not sfile.is_file():
            continue
        fm = parse_frontmatter(sfile.read_text(encoding="utf-8"))
        is_manual = bool(fm and re.search(r"^disable-model-invocation:\s*true\s*$", fm, re.M))
        desc = extract_frontmatter_description(fm)
        item = {"name": sdir.name, "description": desc, "manual": is_manual}
        if is_manual:
            manual_entries.append(item)
        else:
            auto_entries.append(item)
    return auto_entries, manual_entries


def build_routing_prompt(case_prompt, auto_entries, manual_entries, with_catalog=True):
    if not with_catalog:
        return (
            "Return ONLY a JSON object `{\"selected_skill\": \"none\"}` if no custom skill catalog is loaded.\n"
            f"User request: {case_prompt}"
        )
    lines = ["Available automatic skills (pick exact name only when clearly applicable, else `none`):"]
    for item in auto_entries:
        lines.append(f"- {item['name']}: {item['description']}")
    lines.append(
        "\nManual-only skills (select ONLY when the user explicitly names `$<name>` or `/<name>` in the request):"
    )
    for item in manual_entries:
        lines.append(f"- {item['name']}: {item['description']}")
    lines.append(
        '\nRespond with ONLY valid JSON: {"selected_skill": "<skill-name-or-none>"} with no markdown fences.'
    )
    lines.append(f"\nUser request: {case_prompt}")
    return "\n".join(lines)


def invoke_cli(runner, prompt_text):
    exe = shutil.which(runner)
    if not exe:
        raise RuntimeError(f"Runner CLI `{runner}` not found in PATH.")
    if runner == "claude":
        cmd = [exe, "-p", prompt_text, "--output-format", "json"]
    else:
        cmd = [exe, "exec", prompt_text]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=90)
    if res.returncode != 0:
        raise RuntimeError(f"`{runner}` exited {res.returncode}: {res.stderr.strip()[:200]}")
    raw = res.stdout.strip()
    usage = {"input_tokens": 0, "output_tokens": 0, "cache_read_tokens": 0}
    text_out = raw
    try:
        outer = json.loads(raw)
        if isinstance(outer, dict):
            text_out = str(outer.get("result", raw))
            u = outer.get("usage") or {}
            usage["input_tokens"] = int(u.get("input_tokens", 0))
            usage["output_tokens"] = int(u.get("output_tokens", 0))
            usage["cache_read_tokens"] = int(u.get("cache_read_input_tokens", 0))
    except json.JSONDecodeError:
        pass
    m = re.search(r'"selected_skill"\s*:\s*"([a-z0-9-]+)"', text_out)
    selected = m.group(1) if m else "parse-error"
    return selected, usage


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runner", choices=("claude", "codex"), default="claude")
    parser.add_argument("--tier", choices=("all", "regression", "capability"), default="all")
    parser.add_argument("--cases", help="Optional comma-separated subset of case IDs")
    parser.add_argument("--mode", choices=("with", "without", "paired"), default="paired")
    parser.add_argument("--trials", type=int, default=3, help="Trials k per case for pass^k (default: 3)")
    parser.add_argument("--baseline", type=Path, help="Optional prior run JSON for SAGE regression check")
    parser.add_argument("--output", type=Path, help="Output JSON path (defaults under .scratch/reports/evals/)")
    parser.add_argument(
        "--execute",
        action="store_true",
        help="Actually invoke local CLI (spends model quota). Without this flag, runs in zero-cost dry-run mode.",
    )
    args = parser.parse_args()

    act = json.loads((ROOT / "evals" / "activation.json").read_text(encoding="utf-8"))
    cases = act.get("cases", [])
    if args.tier != "all":
        cases = [c for c in cases if c.get("tier") == args.tier]
    if args.cases:
        wanted = {x.strip() for x in args.cases.split(",") if x.strip()}
        cases = [c for c in cases if c.get("id") in wanted]

    auto_entries, manual_entries = build_local_catalog()
    modes = ("with", "without") if args.mode == "paired" else (args.mode,)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    out_path = args.output or (ROOT / ".scratch" / "reports" / "evals" / f"{ts}-activation-{args.runner}.json")

    plan = {
        "mode": "execute" if args.execute else "dry-run",
        "runner": args.runner,
        "runner_available": shutil.which(args.runner) is not None,
        "selected_cases": len(cases),
        "eval_modes": list(modes),
        "trials_per_case": args.trials,
        "total_llm_invocations": len(cases) * len(modes) * args.trials,
        "catalog_summary": {
            "auto_skills": len(auto_entries),
            "manual_only_skills": len(manual_entries),
            "auto_description_chars": sum(len(x["description"]) for x in auto_entries),
        },
        "output_path": str(out_path),
    }

    if not args.execute:
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        return

    with_results = []
    without_pass_rates = {}
    for c in cases:
        cid = c["id"]
        expected = c["expected_skill"]
        tier = c.get("tier", "regression")
        if "without" in modes:
            w_trials = []
            for _ in range(args.trials):
                sel, _ = invoke_cli(args.runner, build_routing_prompt(c["prompt"], auto_entries, manual_entries, False))
                w_trials.append(sel == expected)
            without_pass_rates[cid] = sum(w_trials) / len(w_trials)
        if "with" in modes:
            trials = []
            for _ in range(args.trials):
                sel, usage = invoke_cli(
                    args.runner, build_routing_prompt(c["prompt"], auto_entries, manual_entries, True)
                )
                trials.append({"selected": sel, "passed": sel == expected, **usage})
            entry = {"id": cid, "tier": tier, "expected_skill": expected, "trials": trials}
            if cid in without_pass_rates:
                with_rate = sum(1 for t in trials if t["passed"]) / len(trials)
                entry["paired_net_gain"] = round(with_rate - without_pass_rates[cid], 4)
            with_results.append(entry)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"plan": plan, "cases": with_results}
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    graded = grade_runs(out_path, baseline_path=args.baseline, k=args.trials)
    print(json.dumps({"output_path": str(out_path), "graded": graded}, ensure_ascii=False, indent=2))
    if not graded["valid"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
