"""Deterministic repository governance, budget, and supply-chain checker for Mo.s-Skill.

Checks:
1. Two-lineage naming (`own` no suffix / `-mos` adapted), retired `-mat` & `discernment-nudge` ban,
   frontmatter `name`, `evals/evals.json` `skill_name`, manual invocation policy parity,
   and runtime distribution unit completeness (`SKILL.md`, referenced `references/`, licenses).
2. Compaction-safe front-loaded redlines (`## 硬边界...` closed within lines 1..40).
3. Progressive Disclosure character & description budgets (`SKILL.md <= 4,200` chars,
   `description <= 260` chars, total local descriptions `<= 2,600` chars) and executable anchor floor.
4. Manifest UTF-8 JSON validity (`recommended.json`, `all-used.json`), deduplication,
   `name == dir == frontmatter` identity, required upstream dependency reachability (`to-spec`),
   and `evals/activation.json` tier & manual-invocation routing consistency.
5. Active Markdown relative links, repo-root escape ban, `#anchor` fragments,
   NUL-delimited `git check-ignore --stdin -z` private-link ban, and changelog leak checks.
6. Optional `--audit-installed <skills_dir>` supply-chain & description-overlap scan for installed skills.

Exit codes: 0 = all checks passed, 1 = governance or high-risk supply-chain violation(s) found.
"""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
MAX_REDLINE_END_LINE = 40
MAX_SKILL_CHARS = 4200
WARN_SKILL_CHARS = 3400
MAX_DESC_CHARS = 260
MAX_TOTAL_DESC_CHARS = 2600
HEAVY_SKILL_ANCHOR_THRESHOLD = 2000
MIN_EXEC_ANCHORS = 3
MAX_CHANGELOG_TXT_LINE_LEN = 200

FORBIDDEN_DIR_PATTERNS = (
    (re.compile(r"(?:^mat-|-mat$)"), "Matre/MAT role skills are retired from `Mo.s-skill`; maintain only owned (no suffix) and `-mos` personal skills."),
    (re.compile(r"^mos-"), "Use trailing `-mos` suffix instead of `mos-` prefix."),
    (re.compile(r"-for-(mat|mos)$"), "Do not use `-for-` connectors; use `-mos` for adapted personal skills."),
    (re.compile(r"[^a-z0-9-]"), "Skill directory names must be lowercase ASCII `a-z0-9-`."),
)
RETIRED_SKILL_NAMES = {
    "discernment-nudge",
    "discernment-nudge-mos",
}
STALE_LOCAL_PATHS = (
    "manifests/for-mat.json",
    "skills/handoff-for-mat",
    "skills/mat-changelog-writer",
    "skills/hunt/",
    "skills/changelog-writer-mat",
    "skills/handoff-mat",
    "skills/hunt-mat",
    "skills/implement-mat",
    "skills/review-mat",
    "skills/to-tickets-mat",
    "skills/discernment-nudge-mos",
)
DATED_BROADCAST_RE = re.compile(r"^\d{4}-\d{2}-\d{2}.*(?:更新|最新|建票|已启动)", re.M)
PRIVATE_MACHINE_LEAK_RE = re.compile(
    r"(?:[A-Za-z]:[/\\]Users[/\\](?!<)[A-Za-z0-9._-]+[/\\]|/Users/(?!<)[A-Za-z0-9._-]+/|[dD]:[/\\]Git[/\\])"
)
REVIEW_RECEIPT_LEAK_RE = re.compile(r"(?:R0[1-9]\s+APPROVED?|0\s+Blocking\s*/\s*\d+\s+Advisory)", re.I)
EXPECTED_MANUAL_SKILLS = {
    "repository-docs-bootstrap",
    "interaction-prototype-to-spec",
    "research-brief",
    "skill-workflow-visualizer",
    "skill-workflow-orchestrator",
}
REQUIRED_UPSTREAM_DEPENDENCIES = {
    "decision-to-spec": "to-spec",
}
VALID_EVAL_TIERS = {"regression", "capability"}
LINK_RE = re.compile(r"\[[^\]]+\]\(<?([^)>]+)>?\)")
HTML_ID_RE = re.compile(r'<a\s+id=["\']([^"\']+)["\']\s*>', re.I)
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.M)
BACKTICK_ANCHOR_RE = re.compile(r"`([^`\n]+)`")

HIGH_RISK_SCRIPT_PATTERNS = (
    (
        "remote_pipe_exec",
        re.compile(r"\b(?:curl|wget)\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z)?sh\b|\b(?:Invoke-WebRequest|iwr)\b[^\n|]*\|\s*(?:Invoke-Expression|iex)\b"),
    ),
    (
        "secret_env_exfiltration",
        re.compile(
            r"\b(?:curl|wget)\b[^\n]*(?:-d|--data|--data-raw|-H|--header)\b[^\n]*"
            r"(?:\$\{?[A-Z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD)[A-Z0-9_]*\}?|%[A-Z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD)[A-Z0-9_]*%)"
        ),
    ),
    (
        "ssh_authorized_keys_write",
        re.compile(r"(?:>>?|\btee\b)\s*[^\n]*(?:~/\.ssh/authorized_keys|/etc/sudoers)"),
    ),
)
ADVISORY_SECURITY_PATTERNS = (
    ("destructive_git_token", re.compile(r"\bgit\s+(?:reset\s+--hard|push\s+(?:--force|-f)|clean\s+-fd?)\b")),
    ("credential_path_mention", re.compile(r"(?:~/\.ssh|\.aws/credentials)")),
)
STOPWORDS = {
    "use", "when", "the", "user", "for", "and", "or", "to", "in", "of", "a", "an", "with", "not", "this",
    "skill", "that", "from", "into", "before", "after", "only", "any", "ask", "asks", "wants", "用于", "适用于",
    "使用", "不要", "不用于", "或者", "以及", "进行", "一个", "当前", "通过", "完成", "需要", "如果",
}


def github_slug(heading_text):
    text = re.sub(r"`([^`]*)`", r"\1", heading_text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\u4e00-\u9fff\s-]", "", text)
    text = re.sub(r"\s+", "-", text)
    return text


def collect_anchors(md_path):
    raw = md_path.read_text(encoding="utf-8")
    stripped = re.sub(r"```.*?```", "", raw, flags=re.S)
    anchors = set(HTML_ID_RE.findall(stripped))
    for match in HEADING_RE.findall(stripped):
        slug = github_slug(match)
        if slug:
            anchors.add(slug)
    return anchors


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    return text[4:end]


def extract_frontmatter_description(fm):
    if not fm:
        return ""
    m_block = re.search(r"^description:\s*[>|]-?\s*\n((?:[ \t]+.+\n?)+)", fm, re.M)
    if m_block:
        return " ".join(line.strip() for line in m_block.group(1).splitlines() if line.strip())
    m_inline = re.search(r"^description:\s*(.+?)\s*$", fm, re.M)
    if not m_inline:
        return ""
    val = m_inline.group(1).strip()
    if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
        val = val[1:-1]
    return val.strip()


def extract_frontmatter_name(sfile):
    if not sfile.is_file():
        return None
    fm = parse_frontmatter(sfile.read_text(encoding="utf-8"))
    if fm is None:
        return None
    m_name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
    return m_name.group(1) if m_name else None


def find_duplicates(items):
    seen = set()
    dups = set()
    for item in items:
        if item in seen:
            dups.add(item)
        seen.add(item)
    return sorted(dups)


def check_skills(errors):
    if not (ROOT / "LICENSE").is_file():
        errors.append("LICENSE: Missing root LICENSE required for standalone distribution of owned skills.")

    skills_root = ROOT / "skills"
    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir())
    if not skill_dirs:
        errors.append("skills/: No skill directories found. FIX: Ensure `skills/<name>/SKILL.md` directories exist.")
        return set(), set(), {}

    owned, mos = set(), set()
    manual_found = set()
    skill_metrics = {}
    for sdir in skill_dirs:
        name = sdir.name
        if name in RETIRED_SKILL_NAMES:
            errors.append(
                f"skills/{name}: Retired skill `{name}` must not remain in `skills/`. "
                "FIX: Remove retired low-signal skill directory."
            )
        for pattern, hint in FORBIDDEN_DIR_PATTERNS:
            if pattern.search(name):
                errors.append(f"skills/{name}: Invalid directory name. FIX: {hint}")
        if name.endswith("-mos"):
            mos.add(name)
        else:
            owned.add(name)

        sfile = sdir / "SKILL.md"
        if not sfile.is_file():
            errors.append(f"skills/{name}: Missing `SKILL.md`. FIX: Add `skills/{name}/SKILL.md` or remove orphan folder.")
            continue

        content = sfile.read_text(encoding="utf-8")
        fm = parse_frontmatter(content)
        is_manual = False
        desc = ""
        if fm is None:
            errors.append(f"skills/{name}/SKILL.md: Missing valid YAML frontmatter (`---`). FIX: Add `name` and `description` frontmatter.")
        else:
            m_name = re.search(r"^name:\s*(\S+)\s*$", fm, re.M)
            if not m_name or m_name.group(1) != name:
                actual = m_name.group(1) if m_name else "<missing>"
                errors.append(
                    f"skills/{name}/SKILL.md: Frontmatter `name: {actual}` does not match directory `{name}`. "
                    f"FIX: Set `name: {name}` in frontmatter."
                )
            desc = extract_frontmatter_description(fm)
            if not desc:
                errors.append(f"skills/{name}/SKILL.md: Missing `description` in frontmatter. FIX: Add trigger & non-goal description.")
            elif len(desc) > MAX_DESC_CHARS:
                errors.append(
                    f"skills/{name}/SKILL.md: Frontmatter `description` length {len(desc)} exceeds {MAX_DESC_CHARS} chars. "
                    "FIX: Keep `description` concise to bound always-loaded prefix tax."
                )
            is_manual = bool(re.search(r"^disable-model-invocation:\s*true\s*$", fm, re.M))
            if is_manual:
                manual_found.add(name)

        total_chars = len(content)
        if total_chars > MAX_SKILL_CHARS:
            errors.append(
                f"skills/{name}/SKILL.md: Total length {total_chars} chars exceeds MAX_SKILL_CHARS={MAX_SKILL_CHARS}. "
                "FIX: Offload templates/mode playbooks to `references/` or deterministic script subcommands."
            )

        end_fm = content.find("\n---\n", 4)
        body = content[end_fm + 5:] if end_fm != -1 else content
        stripped_body = re.sub(r"```.*?```", "", body, flags=re.S)
        exec_anchors = {a.strip() for a in BACKTICK_ANCHOR_RE.findall(body) if a.strip()}
        if total_chars >= HEAVY_SKILL_ANCHOR_THRESHOLD and len(exec_anchors) < MIN_EXEC_ANCHORS:
            errors.append(
                f"skills/{name}/SKILL.md: Length {total_chars} chars has only {len(exec_anchors)} concrete backtick anchor(s) "
                f"(minimum {MIN_EXEC_ANCHORS}). FIX: Replace generic prose exhortations with concrete commands, paths, or state identifiers."
            )

        skill_metrics[name] = {
            "chars": total_chars,
            "desc_chars": len(desc),
            "anchors": len(exec_anchors),
            "manual": is_manual,
            "description": desc,
        }

        for label, pat in HIGH_RISK_SCRIPT_PATTERNS:
            if pat.search(content):
                errors.append(f"skills/{name}/SKILL.md: High-risk shell pattern `{label}` detected.")

        openai_yaml = sdir / "agents" / "openai.yaml"
        if is_manual:
            if not openai_yaml.is_file():
                errors.append(
                    f"skills/{name}/agents/openai.yaml: Manual skill must include `agents/openai.yaml` "
                    "with `allow_implicit_invocation: false`."
                )
            else:
                ytext = openai_yaml.read_text(encoding="utf-8")
                if "allow_implicit_invocation: false" not in ytext:
                    errors.append(
                        f"skills/{name}/agents/openai.yaml: Manual skill lacks `allow_implicit_invocation: false`. "
                        "FIX: Align `agents/openai.yaml` policy with `disable-model-invocation: true`."
                    )
        elif openai_yaml.is_file():
            ytext = openai_yaml.read_text(encoding="utf-8")
            if "allow_implicit_invocation: false" in ytext:
                errors.append(
                    f"skills/{name}/agents/openai.yaml: Non-manual skill sets `allow_implicit_invocation: false` "
                    "without `disable-model-invocation: true` in `SKILL.md`."
                )

        # Runtime distribution unit completeness: every referenced `references/...` must stay inside `sdir` and exist.
        for raw_target in LINK_RE.findall(stripped_body):
            path_part, _, _ = raw_target.partition("#")
            if path_part.startswith("references/"):
                ref_target = (sdir / path_part).resolve()
                try:
                    ref_target.relative_to(sdir.resolve())
                except ValueError:
                    errors.append(f"skills/{name}/SKILL.md: Reference `{path_part}` escapes skill distribution directory.")
                    continue
                if not ref_target.is_file():
                    errors.append(
                        f"skills/{name}/SKILL.md: Runtime distribution missing referenced file `{path_part}`."
                    )

        lines = content.splitlines()
        h_start = None
        h_end = len(lines)
        for idx, ln in enumerate(lines, start=1):
            if ln.startswith("## 硬边界"):
                h_start = idx
            elif h_start is not None and ln.startswith("## "):
                h_end = idx - 1
                break
        if h_start is None:
            errors.append(
                f"skills/{name}/SKILL.md: Missing front-loaded `## 硬边界...` section. "
                f"FIX: Place core permission prohibitions and stop conditions in `## 硬边界与停止条件` within lines 1..{MAX_REDLINE_END_LINE}."
            )
        elif h_end > MAX_REDLINE_END_LINE:
            errors.append(
                f"skills/{name}/SKILL.md: `## 硬边界...` section ends at line {h_end} (exceeds line {MAX_REDLINE_END_LINE}). "
                f"FIX: Tighten or hoist core redlines so the entire section finishes on or before line {MAX_REDLINE_END_LINE} to survive compaction."
            )

        if name.endswith("-mos"):
            if not (sdir / "UPSTREAM.md").is_file():
                errors.append(
                    f"skills/{name}/UPSTREAM.md: Missing upstream attribution file. "
                    "FIX: Add `UPSTREAM.md` documenting upstream source commit and license."
                )
            if not ((sdir / "LICENSE").is_file() or (sdir / "LICENSE.txt").is_file()):
                errors.append(
                    f"skills/{name}/LICENSE*: Missing upstream license file. "
                    "FIX: Include `LICENSE` or `LICENSE.txt` matching upstream terms."
                )

        efile = sdir / "evals" / "evals.json"
        if not efile.is_file():
            errors.append(f"skills/{name}/evals/evals.json: Missing evaluation suite. FIX: Add `evals/evals.json` with realistic scenarios.")
        else:
            try:
                edata = json.loads(efile.read_text(encoding="utf-8"))
                if edata.get("skill_name") != name:
                    errors.append(
                        f"skills/{name}/evals/evals.json: `skill_name` is `{edata.get('skill_name')}`, expected `{name}`. "
                        f"FIX: Update `skill_name` to `{name}`."
                    )
                if not edata.get("evals"):
                    errors.append(f"skills/{name}/evals/evals.json: Empty `evals` list. FIX: Add at least 2 behavior evaluation cases.")
            except json.JSONDecodeError as exc:
                errors.append(f"skills/{name}/evals/evals.json: Invalid JSON ({exc}). FIX: Repair JSON syntax.")

    total_desc_chars = sum(m["desc_chars"] for m in skill_metrics.values())
    if total_desc_chars > MAX_TOTAL_DESC_CHARS:
        errors.append(
            f"skills/*/SKILL.md: Combined `description` length {total_desc_chars} exceeds {MAX_TOTAL_DESC_CHARS} chars. "
            "FIX: Tighten descriptions or mark low-frequency tools `disable-model-invocation: true`."
        )

    if manual_found != EXPECTED_MANUAL_SKILLS:
        missing_m = sorted(EXPECTED_MANUAL_SKILLS - manual_found)
        extra_m = sorted(manual_found - EXPECTED_MANUAL_SKILLS)
        errors.append(
            f"Manual-only skill set mismatch (missing={missing_m}, unexpected={extra_m}). "
            "FIX: Ensure all expected manual-only skills carry `disable-model-invocation: true` and `agents/openai.yaml`."
        )

    return owned, mos, skill_metrics


def verify_local_entry_identity(manifest_label, sname, spath, errors):
    rel_path = Path(spath)
    dir_name = rel_path.name
    sfile = ROOT / rel_path / "SKILL.md"
    if len(rel_path.parts) != 2 or rel_path.parts[0] != "skills":
        errors.append(
            f"{manifest_label}: Entry `{sname}` has invalid local skill path `{spath}`. "
            "FIX: Point `path` to `skills/<skill-name>`."
        )
    if dir_name != sname:
        errors.append(
            f"{manifest_label}: Entry name `{sname}` does not match target directory `{dir_name}` (`{spath}`). "
            "FIX: Align entry `name` and `path`."
        )
    if not sfile.is_file():
        errors.append(f"{manifest_label}: Path `{spath}` missing `SKILL.md`. FIX: Update local skill path.")
        return
    fm_name = extract_frontmatter_name(sfile)
    if fm_name != sname:
        errors.append(
            f"{manifest_label}: Entry `{sname}` points to `{spath}/SKILL.md` whose frontmatter `name` is `{fm_name}`."
        )
    if sname.endswith("-mat") or dir_name.endswith("-mat") or (fm_name or "").endswith("-mat"):
        errors.append(
            f"{manifest_label}: Retired `-mat` skill (`{sname}` -> `{spath}`) is forbidden in `Mo.s-skill`."
        )
    if sname in RETIRED_SKILL_NAMES:
        errors.append(f"{manifest_label}: Retired skill `{sname}` is forbidden in active manifests.")


def check_manifests(owned, mos, errors):
    all_local = owned | mos
    rec_path = ROOT / "manifests" / "recommended.json"
    all_path = ROOT / "manifests" / "all-used.json"
    act_path = ROOT / "evals" / "activation.json"
    retired_fmat = ROOT / "manifests" / "for-mat.json"

    if retired_fmat.exists():
        errors.append("manifests/for-mat.json: Retired `For MAT` manifest must not exist in `Mo.s-skill`.")

    for p in (rec_path, all_path, act_path):
        if not p.is_file():
            errors.append(f"{p.relative_to(ROOT)}: Missing file. FIX: Restore required manifest/eval file.")
            return {}

    rec = json.loads(rec_path.read_text(encoding="utf-8"))
    rec_local_items = rec.get("localSkills", [])
    rec_pkg_names = [sk for pkg in rec.get("packages", []) for sk in pkg.get("skills", [])]
    rec_all_names = [item["name"] for item in rec_local_items] + rec_pkg_names
    rec_dups = find_duplicates(rec_all_names)
    if rec_dups:
        errors.append(
            f"manifests/recommended.json: Duplicate skill entries {rec_dups}. "
            "FIX: Deduplicate `localSkills` and `packages`."
        )
    retired_in_rec = sorted(set(rec_all_names) & RETIRED_SKILL_NAMES)
    if retired_in_rec:
        errors.append(f"manifests/recommended.json: Contains retired skill(s) {retired_in_rec}.")

    rec_locals = {}
    for item in rec_local_items:
        sname = item["name"]
        spath = item["path"]
        rec_locals[sname] = spath
        verify_local_entry_identity("manifests/recommended.json", sname, spath, errors=errors)

    missing_local_in_rec = all_local - set(rec_locals)
    if missing_local_in_rec:
        errors.append(
            f"manifests/recommended.json: Local skill(s) {sorted(missing_local_in_rec)} missing from `localSkills`. "
            "FIX: Sync all active local skills into `manifests/recommended.json`."
        )

    rec_name_set = set(rec_all_names)
    for consumer, dep in REQUIRED_UPSTREAM_DEPENDENCIES.items():
        if consumer in rec_name_set and dep not in rec_name_set:
            errors.append(
                f"manifests/recommended.json: `{consumer}` requires upstream dependency `{dep}`, which is missing."
            )

    all_used = json.loads(all_path.read_text(encoding="utf-8"))
    all_pkg_names = [sk for pkg in all_used.get("packages", []) for sk in pkg.get("skills", [])]
    all_dups = find_duplicates(all_pkg_names)
    if all_dups:
        errors.append(f"manifests/all-used.json: Duplicate upstream skill(s) {all_dups}.")
    retired_in_all = sorted(set(all_pkg_names) & RETIRED_SKILL_NAMES)
    if retired_in_all:
        errors.append(f"manifests/all-used.json: Contains retired skill(s) {retired_in_all} in active `packages`.")
    excluded_names = {item.get("name") for item in all_used.get("excluded_from_selection", [])}
    overlap_active_excluded = sorted(set(all_pkg_names) & excluded_names)
    if overlap_active_excluded:
        errors.append(
            f"manifests/all-used.json: Skill(s) {overlap_active_excluded} appear in both `packages` and `excluded_from_selection`."
        )

    act = json.loads(act_path.read_text(encoding="utf-8"))
    act_ids = [c.get("id", "") for c in act.get("cases", [])]
    act_id_dups = find_duplicates(act_ids)
    if act_id_dups:
        errors.append(f"evals/activation.json: Duplicate case id(s) {act_id_dups}.")
    for case in act.get("cases", []):
        cid = case.get("id", "<unnamed>")
        exp = case.get("expected_skill")
        tier = case.get("tier")
        prompt = case.get("prompt", "")
        if tier not in VALID_EVAL_TIERS:
            errors.append(
                f"evals/activation.json: Case `{cid}` has invalid or missing `tier: {tier}` "
                f"(expected one of {sorted(VALID_EVAL_TIERS)})."
            )
        if exp != "none" and exp not in all_local:
            errors.append(
                f"evals/activation.json: Case `{cid}` references unknown local skill `{exp}`. "
                "FIX: Point `expected_skill` to an existing skill in `skills/` or `none`."
            )
        elif exp in EXPECTED_MANUAL_SKILLS and exp not in prompt:
            errors.append(
                f"evals/activation.json: Case `{cid}` expects manual-only skill `{exp}` without explicitly naming it in `prompt`."
            )

    return {
        "own": len(owned),
        "mos": len(mos),
        "recommended": len(rec_all_names),
        "all": len(owned) + len(all_pkg_names),
        "rec_upstream": rec_pkg_names,
        "all_upstream": all_pkg_names,
        "replacements": {r["from"]: r["to"] for r in rec.get("replacements", [])},
    }


def tokenize_description(text):
    lower = text.lower()
    en_words = {w for w in re.findall(r"[a-z][a-z0-9-]{2,}", lower) if w not in STOPWORDS}
    cjk_runs = re.findall(r"[\u4e00-\u9fff]{2,}", lower)
    cjk_grams = set()
    for run in cjk_runs:
        for i in range(len(run) - 1):
            bg = run[i : i + 2]
            if bg not in STOPWORDS:
                cjk_grams.add(bg)
    return en_words | cjk_grams


def audit_installed_skills(installed_dir, local_metrics, manifest_info, errors):
    """Opt-in supply-chain security & description-overlap scan against an installed skill root."""
    installed_dir = Path(installed_dir).resolve()
    if not installed_dir.is_dir():
        errors.append(f"--audit-installed: Directory `{installed_dir}` does not exist.")
        return {}

    replacements = manifest_info.get("replacements", {})
    expected_all = set(local_metrics) | {
        sk for sk in manifest_info.get("all_upstream", []) if sk not in replacements
    }
    expected_rec = set(local_metrics) | set(manifest_info.get("rec_upstream", []))

    present_dirs = sorted(p for p in installed_dir.iterdir() if p.is_dir())
    present_names = {p.name for p in present_dirs}
    missing_rec = sorted(expected_rec - present_names)
    untracked_installed = sorted(present_names - expected_all)

    high_findings = []
    advisory_findings = []
    auto_descriptions = {}

    for sdir in present_dirs:
        sname = sdir.name
        sfile = sdir / "SKILL.md"
        if sfile.is_file():
            raw = sfile.read_text(encoding="utf-8", errors="replace")
            fm = parse_frontmatter(raw)
            is_manual = bool(fm and re.search(r"^disable-model-invocation:\s*true\s*$", fm, re.M))
            if not is_manual:
                auto_descriptions[sname] = extract_frontmatter_description(fm)

        for fpath in sorted(sdir.rglob("*")):
            if not fpath.is_file() or fpath.suffix.lower() not in (".sh", ".py", ".ps1", ".js", ".ts", ".md"):
                continue
            rel_f = fpath.relative_to(sdir).as_posix()
            text = fpath.read_text(encoding="utf-8", errors="replace")
            is_script = fpath.suffix.lower() in (".sh", ".py", ".ps1", ".js", ".ts")
            for label, pat in HIGH_RISK_SCRIPT_PATTERNS:
                m = pat.search(text)
                if m:
                    finding = {"skill": sname, "file": rel_f, "rule": label, "excerpt": m.group(0)[:80]}
                    if is_script:
                        high_findings.append(finding)
                        errors.append(
                            f"installed/{sname}/{rel_f}: HIGH supply-chain risk `{label}` (`{finding['excerpt']}`)."
                        )
                    else:
                        advisory_findings.append(finding)
            for label, pat in ADVISORY_SECURITY_PATTERNS:
                m = pat.search(text)
                if m:
                    advisory_findings.append(
                        {"skill": sname, "file": rel_f, "rule": label, "excerpt": m.group(0)[:80]}
                    )

    # Check description overlap between local automatic skills and installed upstream automatic skills.
    overlap_pairs = []
    local_auto = [n for n, m in local_metrics.items() if not m["manual"]]
    upstream_auto = [n for n in sorted(auto_descriptions) if n not in local_metrics]
    for lname in local_auto:
        ltoks = tokenize_description(local_metrics[lname]["description"])
        if not ltoks:
            continue
        for uname in upstream_auto:
            utoks = tokenize_description(auto_descriptions.get(uname, ""))
            if not utoks:
                continue
            shared = ltoks & utoks
            jaccard = len(shared) / len(ltoks | utoks)
            if len(shared) >= 4 and jaccard >= 0.12:
                overlap_pairs.append(
                    {
                        "local_skill": lname,
                        "upstream_skill": uname,
                        "jaccard": round(jaccard, 3),
                        "shared_tokens": sorted(shared)[:8],
                    }
                )
    overlap_pairs.sort(key=lambda x: -x["jaccard"])

    return {
        "installed_count": len(present_names),
        "auto_loaded_count": len(auto_descriptions),
        "auto_loaded_description_chars": sum(len(v) for v in auto_descriptions.values()),
        "missing_recommended": missing_rec,
        "untracked_installed": untracked_installed,
        "high_risk_findings": high_findings,
        "advisory_findings_count": len(advisory_findings),
        "description_overlap_pairs": overlap_pairs[:10],
    }


def find_git_ignored(rel_paths, errors=None):
    """Check which repo-relative paths match `.gitignore` using NUL-delimited `-z` mode."""
    if not rel_paths:
        return set()
    payload = b"\0".join(p.encode("utf-8") for p in sorted(rel_paths)) + b"\0"
    try:
        res = subprocess.run(
            ["git", "-C", str(ROOT), "check-ignore", "--stdin", "-z"],
            input=payload,
            capture_output=True,
        )
    except OSError as exc:
        if errors is not None:
            errors.append(f"git check-ignore failed to execute ({exc}). FIX: Ensure `git` is installed.")
        return set()
    if res.returncode not in (0, 1):
        if errors is not None:
            stderr_msg = res.stderr.decode("utf-8", errors="replace").strip()
            errors.append(
                f"git check-ignore exited with status {res.returncode} ({stderr_msg}). "
                "FIX: Run checker inside a valid Git working tree."
            )
        return set()
    return {chunk.decode("utf-8") for chunk in res.stdout.split(b"\0") if chunk}


def list_git_tracked(errors):
    try:
        res = subprocess.run(
            ["git", "-C", str(ROOT), "ls-files", "-z"],
            capture_output=True,
        )
    except OSError as exc:
        errors.append(f"git ls-files failed to execute ({exc}).")
        return set()
    if res.returncode != 0:
        stderr_msg = res.stderr.decode("utf-8", errors="replace").strip()
        errors.append(f"git ls-files exited with status {res.returncode} ({stderr_msg}).")
        return set()
    return {chunk.decode("utf-8") for chunk in res.stdout.split(b"\0") if chunk}


def is_tracked_path(rel_target, is_dir, tracked_files):
    if not is_dir:
        return rel_target in tracked_files
    prefix = rel_target.rstrip("/") + "/"
    return any(tf.startswith(prefix) for tf in tracked_files)


def check_markdown_links(errors, strict_tracked=False):
    md_files = [
        ROOT / "README.md",
        ROOT / "GLOSSARY.md",
        *sorted((ROOT / "docs").rglob("*.md")),
        *sorted((ROOT / "skills").rglob("*.md")),
    ]
    anchor_cache = {}
    pending_target_checks = []
    checked = 0
    for mf in md_files:
        if not mf.is_file() or mf.name == "本机Agent Skill盘点.md":
            continue
        rel_mf = mf.relative_to(ROOT).as_posix()
        is_adr = rel_mf.startswith("docs/adr/")
        raw = mf.read_text(encoding="utf-8")
        stripped = re.sub(r"```.*?```", "", raw, flags=re.S)
        no_urls = re.sub(r"https?://[^\s)>]+", "", stripped)
        if PRIVATE_MACHINE_LEAK_RE.search(raw):
            errors.append(
                f"{rel_mf}: Contains local machine/user path leak. "
                "FIX: Desensitize absolute user/workspace paths before committing."
            )
        if not is_adr:
            for stale in STALE_LOCAL_PATHS:
                if stale in no_urls:
                    errors.append(
                        f"{rel_mf}: Contains retired path `{stale}`. "
                        "FIX: Remove retired skill/manifest path reference from active docs."
                    )
        if mf in (ROOT / "README.md", ROOT / "GLOSSARY.md") or mf.parent == (ROOT / "docs"):
            if DATED_BROADCAST_RE.search(stripped):
                errors.append(
                    f"{rel_mf}: Entry/governance document contains dated execution broadcast line. "
                    "FIX: Keep entry docs timeless; record dated progress in `CHANGELOG` or scratch reports."
                )
        for raw_target in LINK_RE.findall(stripped):
            if raw_target.startswith(("http://", "https://", "mailto:", "conversation://", "file://")):
                continue
            path_part, sep, frag = raw_target.partition("#")
            target = mf if not path_part else (mf.parent / path_part).resolve()
            if path_part:
                try:
                    rel_target = target.relative_to(ROOT.resolve()).as_posix()
                except ValueError:
                    errors.append(
                        f"{rel_mf}: Relative link `{raw_target}` escapes repository root (`{target}`). "
                        "FIX: Keep public links strictly inside the repository."
                    )
                    continue
            if not target.exists():
                errors.append(
                    f"{rel_mf}: Broken relative link `{raw_target}` (resolved to `{target}`). "
                    "FIX: Update link target to an existing file/directory or remove dead link."
                )
                continue
            if path_part:
                pending_target_checks.append((rel_mf, raw_target, rel_target, target.is_dir()))
            if sep and frag and target.is_file() and target.suffix.lower() == ".md":
                if target not in anchor_cache:
                    anchor_cache[target] = collect_anchors(target)
                if frag.lower() not in {a.lower() for a in anchor_cache[target]}:
                    errors.append(
                        f"{rel_mf}: Broken anchor `#{frag}` in `{raw_target}`. "
                        f"FIX: Match an existing heading slug or `<a id=\"{frag}\"></a>` in `{target.relative_to(ROOT).as_posix()}`."
                    )
            checked += 1

    ignored_set = find_git_ignored({rel_t for _, _, rel_t, _ in pending_target_checks}, errors)
    tracked_files = list_git_tracked(errors)
    untracked_targets = set()
    for rel_mf, raw_target, rel_t, is_dir in pending_target_checks:
        if rel_t in ignored_set:
            errors.append(
                f"{rel_mf}: Public tracked document links to `.gitignore`-excluded private path `{raw_target}`. "
                "FIX: Remove private link so external `git clone` readers never hit 404 or private title leaks."
            )
        elif tracked_files and not is_tracked_path(rel_t, is_dir, tracked_files):
            untracked_targets.add(rel_t)
            if strict_tracked:
                errors.append(
                    f"{rel_mf}: Public document links to untracked path `{raw_target}` (`{rel_t}`). "
                    "FIX: Stage/track the target file before release or remove the link."
                )

    for log_name in ("CHANGELOG.md", "CHANGELOG.txt"):
        log_path = ROOT / log_name
        if not log_path.is_file():
            continue
        log_text = log_path.read_text(encoding="utf-8")
        if PRIVATE_MACHINE_LEAK_RE.search(log_text):
            errors.append(
                f"{log_name}: Contains local machine/user path leak. "
                "FIX: Generalize host paths to `%USERPROFILE%`, `$HOME`, `<temp>`, or public repo-relative paths."
            )
        if REVIEW_RECEIPT_LEAK_RE.search(log_text):
            errors.append(
                f"{log_name}: Contains internal Agent review receipt tokens (e.g. `R02 APPROVE` or `0 Blocking / 0 Advisory`). "
                "FIX: Keep internal review receipts in ticket reports; summarize only public verification scope in changelogs."
            )
        if log_name == "CHANGELOG.txt":
            for lno, ln in enumerate(log_text.splitlines(), start=1):
                if len(ln) > MAX_CHANGELOG_TXT_LINE_LEN:
                    errors.append(
                        f"CHANGELOG.txt:{lno}: Single line length {len(ln)} exceeds {MAX_CHANGELOG_TXT_LINE_LEN} chars. "
                        "FIX: Split multi-item entries into `  - ` sub-bullets instead of packing mega-lines."
                    )
    return checked, sorted(untracked_targets)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--strict-tracked",
        action="store_true",
        help="Fail if any public Markdown link points to an unignored file that is not yet git-tracked.",
    )
    parser.add_argument(
        "--audit-installed",
        type=Path,
        help="Optional path to an installed skills directory (e.g. ~/.agents/skills) for supply-chain & overlap auditing.",
    )
    args = parser.parse_args()

    errors = []
    owned, mos, skill_metrics = check_skills(errors)
    counts = check_manifests(owned, mos, errors)
    checked_links, untracked_targets = check_markdown_links(errors, strict_tracked=args.strict_tracked)
    installed_report = None
    if args.audit_installed is not None and counts:
        installed_report = audit_installed_skills(args.audit_installed, skill_metrics, counts, errors)

    if errors:
        print(f"REPO_GOVERNANCE_FAILED ({len(errors)} violation(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        raise SystemExit(1)

    max_skill_entry = max(skill_metrics.items(), key=lambda kv: kv[1]["chars"]) if skill_metrics else ("", {"chars": 0})
    over_warn = sorted(n for n, m in skill_metrics.items() if m["chars"] > WARN_SKILL_CHARS)
    auto_desc_chars = sum(m["desc_chars"] for m in skill_metrics.values() if not m["manual"])
    summary = {
        "status": "ok",
        "skills_total": len(owned) + len(mos),
        "lineage": {"own": counts["own"], "mos": counts["mos"]},
        "invocation": {
            "auto": sum(1 for m in skill_metrics.values() if not m["manual"]),
            "manual_only": sum(1 for m in skill_metrics.values() if m["manual"]),
        },
        "profiles": {
            "own": counts["own"],
            "recommended": counts["recommended"],
            "all": counts["all"],
        },
        "budgets": {
            "max_redline_end_line_limit": MAX_REDLINE_END_LINE,
            "max_skill_chars_limit": MAX_SKILL_CHARS,
            "largest_skill": {"name": max_skill_entry[0], "chars": max_skill_entry[1]["chars"]},
            "skills_over_warn_3400": over_warn,
            "total_description_chars": sum(m["desc_chars"] for m in skill_metrics.values()),
            "auto_loaded_description_chars": auto_desc_chars,
        },
        "verified_markdown_links": checked_links,
        "untracked_link_targets": untracked_targets,
    }
    if installed_report is not None:
        summary["installed_audit"] = installed_report
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
