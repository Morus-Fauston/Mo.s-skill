"""Deterministic repository governance checker for Mo.s-Skill.

Checks:
1. Three-suffix lineage naming (no-suffix owned / `-mos` adapted / `-mat` Matre-scoped),
   frontmatter `name`, `evals/evals.json` `skill_name`, and manual invocation metadata.
2. Compaction-safe front-loaded redlines (`## 硬边界...` closed within lines 1..40).
3. Manifest UTF-8 JSON validity, local skill path existence, and no `-mat` leakage into
   personal `recommended.json`.
4. Active Markdown relative file/directory links, `#anchor` fragments, and stale path ban.

Exit codes: 0 = all checks passed, 1 = governance violation(s) found.
"""

import json
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
MAX_REDLINE_END_LINE = 40
MAX_CHANGELOG_TXT_LINE_LEN = 200
FORBIDDEN_DIR_PATTERNS = (
    (re.compile(r"^mat-"), "Use trailing `-mat` suffix instead of `mat-` prefix (e.g. `changelog-writer-mat`)."),
    (re.compile(r"-for-(mat|mos)$"), "Use `-mat` or `-mos` directly without `-for-` connector (e.g. `handoff-mat`)."),
    (re.compile(r"[^a-z0-9-]"), "Skill directory names must be lowercase ASCII `a-z0-9-`."),
)
STALE_LOCAL_PATHS = (
    "skills/handoff-for-mat",
    "skills/mat-changelog-writer",
    "skills/hunt/",
)
DATED_BROADCAST_RE = re.compile(r"^\d{4}-\d{2}-\d{2}.*(?:更新|最新|建票|已启动)", re.M)
PRIVATE_MACHINE_LEAK_RE = re.compile(
    r"(?:[A-Za-z]:[/\\]Users[/\\](?!<)[A-Za-z0-9._-]+[/\\]|/Users/(?!<)[A-Za-z0-9._-]+/|[dD]:[/\\]Git[/\\])"
)
REVIEW_RECEIPT_LEAK_RE = re.compile(r"(?:R0[1-9]\s+APPROVED?|0\s+Blocking\s*/\s*\d+\s+Advisory)", re.I)
OWNED_MAT_SKILLS = {"changelog-writer-mat"}
LINK_RE = re.compile(r"\[[^\]]+\]\(<?([^)>]+)>?\)")
HTML_ID_RE = re.compile(r'<a\s+id=["\']([^"\']+)["\']\s*>', re.I)
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.M)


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


def check_skills(errors):
    skills_root = ROOT / "skills"
    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir())
    if not skill_dirs:
        errors.append("skills/: No skill directories found. FIX: Ensure `skills/<name>/SKILL.md` directories exist.")
        return set(), set(), set()

    owned, mos, mat = set(), set(), set()
    for sdir in skill_dirs:
        name = sdir.name
        for pattern, hint in FORBIDDEN_DIR_PATTERNS:
            if pattern.search(name):
                errors.append(f"skills/{name}: Invalid directory name. FIX: {hint}")
        if name.endswith("-mat"):
            mat.add(name)
        elif name.endswith("-mos"):
            mos.add(name)
        else:
            owned.add(name)

        sfile = sdir / "SKILL.md"
        if not sfile.is_file():
            errors.append(f"skills/{name}: Missing `SKILL.md`. FIX: Add `skills/{name}/SKILL.md` or remove orphan folder.")
            continue

        content = sfile.read_text(encoding="utf-8")
        fm = parse_frontmatter(content)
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
            if not re.search(r"^description:\s*\S+", fm, re.M):
                errors.append(f"skills/{name}/SKILL.md: Missing `description` in frontmatter. FIX: Add trigger & non-goal description.")
            is_manual = bool(re.search(r"^disable-model-invocation:\s*true\s*$", fm, re.M))
            openai_yaml = sdir / "agents" / "openai.yaml"
            if is_manual and openai_yaml.is_file():
                ytext = openai_yaml.read_text(encoding="utf-8")
                if "allow_implicit_invocation: false" not in ytext:
                    errors.append(
                        f"skills/{name}/agents/openai.yaml: Manual skill lacks `allow_implicit_invocation: false`. "
                        "FIX: Align `agents/openai.yaml` policy with `disable-model-invocation: true`."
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

        if (name.endswith("-mos") or (name.endswith("-mat") and name not in OWNED_MAT_SKILLS)):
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

    return owned, mos, mat


def check_manifests(owned, mos, mat, errors):
    all_local = owned | mos | mat
    rec_path = ROOT / "manifests" / "recommended.json"
    fmat_path = ROOT / "manifests" / "for-mat.json"
    all_path = ROOT / "manifests" / "all-used.json"
    act_path = ROOT / "evals" / "activation.json"

    for p in (rec_path, fmat_path, all_path, act_path):
        if not p.is_file():
            errors.append(f"{p.relative_to(ROOT)}: Missing file. FIX: Restore required manifest/eval file.")
            return {}

    rec = json.loads(rec_path.read_text(encoding="utf-8"))
    rec_locals = {item["name"]: item["path"] for item in rec.get("localSkills", [])}
    for sname, spath in rec_locals.items():
        if sname.endswith("-mat"):
            errors.append(
                f"manifests/recommended.json: `-mat` skill `{sname}` leaked into personal `recommended` profile. "
                "FIX: Keep `-mat` skills exclusively in `manifests/for-mat.json`."
            )
        if not (ROOT / spath / "SKILL.md").is_file():
            errors.append(f"manifests/recommended.json: Path `{spath}` missing `SKILL.md`. FIX: Update `localSkills` path.")
    missing_owned_in_rec = owned - set(rec_locals)
    if missing_owned_in_rec:
        errors.append(
            f"manifests/recommended.json: Owned skill(s) {sorted(missing_owned_in_rec)} missing from `localSkills`. "
            "FIX: Sync `own` skills into `manifests/recommended.json`."
        )

    fmat = json.loads(fmat_path.read_text(encoding="utf-8"))
    fmat_locals = {}
    for entry in fmat.get("entries", []):
        if entry.get("source") == "local":
            fmat_locals[entry["name"]] = entry.get("path", "")
            if not (ROOT / entry.get("path", "") / "SKILL.md").is_file():
                errors.append(
                    f"manifests/for-mat.json: Entry `{entry['name']}` path `{entry.get('path')}` missing `SKILL.md`. "
                    "FIX: Update `path` to match renamed or current directory under `skills/`."
                )
    missing_mat = mat - set(fmat_locals)
    if missing_mat:
        errors.append(
            f"manifests/for-mat.json: `-mat` skill(s) {sorted(missing_mat)} missing from `entries`. "
            "FIX: Register all `-mat` skills in `manifests/for-mat.json`."
        )
    rec_total = len(rec_locals) + sum(len(pkg["skills"]) for pkg in rec.get("packages", []))
    fmat_accounted = len(fmat.get("entries", [])) + len(fmat.get("excluded", []))
    if rec_total != fmat_accounted:
        errors.append(
            f"manifests/for-mat.json: Mother-set accounting mismatch (`recommended` has {rec_total}, "
            f"but `for-mat` entries + excluded = {fmat_accounted}). "
            "FIX: Account for every `recommended` item in `for-mat.json` (`entries` or `excluded`)."
        )

    all_used = json.loads(all_path.read_text(encoding="utf-8"))
    act = json.loads(act_path.read_text(encoding="utf-8"))
    for case in act.get("cases", []):
        exp = case.get("expected_skill")
        if exp != "none" and exp not in all_local:
            errors.append(
                f"evals/activation.json: Case `{case.get('id')}` references unknown local skill `{exp}`. "
                "FIX: Point `expected_skill` to an existing skill in `skills/` or `none`."
            )

    return {
        "own": len(owned),
        "mos": len(mos),
        "mat": len(mat),
        "recommended": len(rec_locals) + sum(len(pkg["skills"]) for pkg in rec.get("packages", [])),
        "for_mat": len(fmat.get("entries", [])),
        "all": len(owned) + sum(len(pkg["skills"]) for pkg in all_used.get("packages", [])),
    }


def find_git_ignored(rel_paths):
    if not rel_paths:
        return set()
    payload = "\n".join(sorted(rel_paths)) + "\n"
    res = subprocess.run(
        ["git", "-C", str(ROOT), "check-ignore", "--stdin"],
        input=payload,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if res.returncode not in (0, 1):
        return set()
    return {ln.strip() for ln in res.stdout.splitlines() if ln.strip()}


def check_markdown_links(errors):
    md_files = [
        ROOT / "README.md",
        ROOT / "GLOSSARY.md",
        *sorted((ROOT / "docs").rglob("*.md")),
        *sorted((ROOT / "skills").rglob("*.md")),
    ]
    anchor_cache = {}
    pending_ignore_checks = []
    checked = 0
    for mf in md_files:
        if not mf.is_file() or mf.name == "本机Agent Skill盘点.md":
            continue
        rel_mf = mf.relative_to(ROOT).as_posix()
        raw = mf.read_text(encoding="utf-8")
        stripped = re.sub(r"```.*?```", "", raw, flags=re.S)
        no_urls = re.sub(r"https?://[^\s)>]+", "", stripped)
        if PRIVATE_MACHINE_LEAK_RE.search(raw):
            errors.append(
                f"{rel_mf}: Contains local machine/user path leak. "
                "FIX: Desensitize absolute user/workspace paths before committing."
            )
        for stale in STALE_LOCAL_PATHS:
            if stale in no_urls:
                errors.append(
                    f"{rel_mf}: Contains retired directory path `{stale}`. "
                    "FIX: Update reference to three-suffix path (`handoff-mat`, `changelog-writer-mat`, or `hunt-mat`)."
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
            if not target.exists():
                errors.append(
                    f"{rel_mf}: Broken relative link `{raw_target}` (resolved to `{target}`). "
                    "FIX: Update link target to an existing file/directory or remove dead link."
                )
                continue
            if path_part:
                try:
                    rel_target = target.resolve().relative_to(ROOT.resolve()).as_posix()
                    pending_ignore_checks.append((rel_mf, raw_target, rel_target))
                except ValueError:
                    pass
            if sep and frag and target.is_file() and target.suffix.lower() == ".md":
                if target not in anchor_cache:
                    anchor_cache[target] = collect_anchors(target)
                if frag.lower() not in {a.lower() for a in anchor_cache[target]}:
                    errors.append(
                        f"{rel_mf}: Broken anchor `#{frag}` in `{raw_target}`. "
                        f"FIX: Match an existing heading slug or `<a id=\"{frag}\"></a>` in `{target.relative_to(ROOT).as_posix()}`."
                    )
            checked += 1
    ignored_set = find_git_ignored({rel_t for _, _, rel_t in pending_ignore_checks})
    for rel_mf, raw_target, rel_t in pending_ignore_checks:
        if rel_t in ignored_set:
            errors.append(
                f"{rel_mf}: Public tracked document links to `.gitignore`-excluded private path `{raw_target}`. "
                "FIX: Remove private link so external `git clone` readers never hit 404 or private title leaks."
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
    return checked


def main():
    errors = []
    owned, mos, mat = check_skills(errors)
    counts = check_manifests(owned, mos, mat, errors)
    checked_links = check_markdown_links(errors)

    if errors:
        print(f"REPO_GOVERNANCE_FAILED ({len(errors)} violation(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        raise SystemExit(1)

    summary = {
        "status": "ok",
        "skills_total": len(owned) + len(mos) + len(mat),
        "lineage": {"own": counts["own"], "mos": counts["mos"], "mat": counts["mat"]},
        "profiles": {
            "own": counts["own"],
            "recommended": counts["recommended"],
            "all": counts["all"],
            "for_mat": counts["for_mat"],
        },
        "max_redline_end_line_limit": MAX_REDLINE_END_LINE,
        "verified_markdown_links": checked_links,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
