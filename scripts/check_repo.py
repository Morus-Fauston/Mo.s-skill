"""Deterministic repository governance checker for Mo.s-Skill.

Checks:
1. Three-suffix lineage naming (no-suffix owned / `-mos` adapted / `-mat` Matre-scoped),
   frontmatter `name`, `evals/evals.json` `skill_name`, manual invocation policy parity,
   and runtime distribution unit completeness (`SKILL.md`, referenced `references/`, licenses).
2. Compaction-safe front-loaded redlines (`## 硬边界...` closed within lines 1..40).
3. Manifest UTF-8 JSON validity, deduplication, `name == dir == frontmatter` identity,
   required upstream dependency reachability (`to-spec`), 1-to-1 disjoint mother-set partition
   between `recommended.json` and `for-mat.json`, and role-scope locks.
4. Active Markdown relative file/directory links, repo-root escape ban, `#anchor` fragments,
   NUL-delimited `git check-ignore --stdin -z` private-link ban, and changelog leak checks.

Exit codes: 0 = all checks passed, 1 = governance violation(s) found.
"""

import argparse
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
EXPECTED_MANUAL_SKILLS = {
    "repository-docs-bootstrap",
    "interaction-prototype-to-spec",
    "skill-workflow-visualizer",
    "skill-workflow-orchestrator",
}
FOR_MAT_ROLE_LOCKS = {
    "changelog-writer-mat": ["提交"],
    "implement-mat": ["开发"],
    "to-tickets-mat": ["主管"],
    "remonstrate": ["主管"],
    "discernment-nudge-mos": ["主管"],
}
REQUIRED_UPSTREAM_DEPENDENCIES = {
    "decision-to-spec": "to-spec",
}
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
        return set(), set(), set()

    owned, mos, mat = set(), set(), set()
    manual_found = set()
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
        is_manual = False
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
            if is_manual:
                manual_found.add(name)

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
        stripped_body = re.sub(r"```.*?```", "", content, flags=re.S)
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

        if name.endswith("-mos") or (name.endswith("-mat") and name not in OWNED_MAT_SKILLS):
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

    if manual_found != EXPECTED_MANUAL_SKILLS:
        missing_m = sorted(EXPECTED_MANUAL_SKILLS - manual_found)
        extra_m = sorted(manual_found - EXPECTED_MANUAL_SKILLS)
        errors.append(
            f"Manual-only skill set mismatch (missing={missing_m}, unexpected={extra_m}). "
            "FIX: Ensure the four manual-only skills carry `disable-model-invocation: true` and `agents/openai.yaml`."
        )

    return owned, mos, mat


def verify_local_entry_identity(manifest_label, sname, spath, allow_mat, errors):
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
    if not allow_mat and (sname.endswith("-mat") or dir_name.endswith("-mat") or (fm_name or "").endswith("-mat")):
        errors.append(
            f"{manifest_label}: `-mat` skill (`{sname}` -> `{spath}`) leaked into personal `recommended` profile. "
            "FIX: Keep `-mat` skills exclusively in `manifests/for-mat.json`."
        )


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
    rec_local_items = rec.get("localSkills", [])
    rec_pkg_names = [sk for pkg in rec.get("packages", []) for sk in pkg.get("skills", [])]
    rec_all_names = [item["name"] for item in rec_local_items] + rec_pkg_names
    rec_dups = find_duplicates(rec_all_names)
    if rec_dups:
        errors.append(
            f"manifests/recommended.json: Duplicate skill entries {rec_dups}. "
            "FIX: Deduplicate `localSkills` and `packages`."
        )

    rec_locals = {}
    for item in rec_local_items:
        sname = item["name"]
        spath = item["path"]
        rec_locals[sname] = spath
        verify_local_entry_identity("manifests/recommended.json", sname, spath, allow_mat=False, errors=errors)

    missing_owned_in_rec = owned - set(rec_locals)
    if missing_owned_in_rec:
        errors.append(
            f"manifests/recommended.json: Owned skill(s) {sorted(missing_owned_in_rec)} missing from `localSkills`. "
            "FIX: Sync `own` skills into `manifests/recommended.json`."
        )

    rec_name_set = set(rec_all_names)
    for consumer, dep in REQUIRED_UPSTREAM_DEPENDENCIES.items():
        if consumer in rec_name_set and dep not in rec_name_set:
            errors.append(
                f"manifests/recommended.json: `{consumer}` requires upstream dependency `{dep}`, which is missing."
            )

    fmat = json.loads(fmat_path.read_text(encoding="utf-8"))
    fmat_entries = fmat.get("entries", [])
    fmat_excluded = fmat.get("excluded", [])
    fmat_entry_names = [e["name"] for e in fmat_entries]
    fmat_excl_names = [e["name"] for e in fmat_excluded]

    entry_dups = find_duplicates(fmat_entry_names)
    if entry_dups:
        errors.append(f"manifests/for-mat.json: Duplicate `entries` skill(s) {entry_dups}.")
    excl_dups = find_duplicates(fmat_excl_names)
    if excl_dups:
        errors.append(f"manifests/for-mat.json: Duplicate `excluded` skill(s) {excl_dups}.")

    fmat_locals = {}
    kept_from_rec = set()
    replaced_from_rec = set()
    for entry in fmat_entries:
        ename = entry["name"]
        if entry.get("source") == "local":
            epath = entry.get("path", "")
            fmat_locals[ename] = epath
            verify_local_entry_identity("manifests/for-mat.json", ename, epath, allow_mat=True, errors=errors)
        if ename in FOR_MAT_ROLE_LOCKS and entry.get("types") != FOR_MAT_ROLE_LOCKS[ename]:
            errors.append(
                f"manifests/for-mat.json: Role lock violation for `{ename}` "
                f"(got `types={entry.get('types')}`, expected `{FOR_MAT_ROLE_LOCKS[ename]}`)."
            )
        if ename in rec_name_set:
            kept_from_rec.add(ename)
        else:
            rep_targets = [t for t in entry.get("replaces", []) if t in rec_name_set]
            if len(rep_targets) != 1:
                errors.append(
                    f"manifests/for-mat.json: Non-recommended entry `{ename}` must replace exactly 1 `recommended` "
                    f"item via `replaces` (matched {rep_targets}; use `absorbs` for extra methodology sources)."
                )
            else:
                target = rep_targets[0]
                if target in replaced_from_rec:
                    errors.append(
                        f"manifests/for-mat.json: `recommended` item `{target}` is replaced by multiple entries."
                    )
                replaced_from_rec.add(target)

    missing_mat = mat - set(fmat_locals)
    if missing_mat:
        errors.append(
            f"manifests/for-mat.json: `-mat` skill(s) {sorted(missing_mat)} missing from `entries`. "
            "FIX: Register all `-mat` skills in `manifests/for-mat.json`."
        )

    fmat_name_set = set(fmat_entry_names)
    for consumer, dep in REQUIRED_UPSTREAM_DEPENDENCIES.items():
        if consumer in fmat_name_set and dep not in fmat_name_set:
            errors.append(
                f"manifests/for-mat.json: `{consumer}` requires upstream dependency `{dep}`, which is missing."
            )

    excl_set = set(fmat_excl_names)
    unknown_excl = sorted(excl_set - rec_name_set)
    if unknown_excl:
        errors.append(
            f"manifests/for-mat.json: `excluded` contains item(s) not present in `recommended`: {unknown_excl}."
        )
    overlap_kr = sorted(kept_from_rec & replaced_from_rec)
    overlap_ke = sorted(kept_from_rec & excl_set)
    overlap_re = sorted(replaced_from_rec & excl_set)
    if overlap_kr or overlap_ke or overlap_re:
        errors.append(
            "manifests/for-mat.json: Overlapping mother-set dispositions "
            f"(kept&replaced={overlap_kr}, kept&excluded={overlap_ke}, replaced&excluded={overlap_re}). "
            "FIX: Give each `recommended` skill a single disposition (`entries`, `replaces`, or `excluded`); "
            "record secondary methodology inspirations in `absorbs`."
        )
    accounted_set = kept_from_rec | replaced_from_rec | excl_set
    missing_from_fmat = sorted(rec_name_set - accounted_set)
    if missing_from_fmat:
        errors.append(
            f"manifests/for-mat.json: Unaccounted `recommended` item(s): {missing_from_fmat}. "
            "FIX: Account for every `recommended` skill in `for-mat.json` (`entries`, `replaces`, or `excluded`)."
        )

    all_used = json.loads(all_path.read_text(encoding="utf-8"))
    all_pkg_names = [sk for pkg in all_used.get("packages", []) for sk in pkg.get("skills", [])]
    all_dups = find_duplicates(all_pkg_names)
    if all_dups:
        errors.append(f"manifests/all-used.json: Duplicate upstream skill(s) {all_dups}.")

    act = json.loads(act_path.read_text(encoding="utf-8"))
    act_ids = [c.get("id", "") for c in act.get("cases", [])]
    act_id_dups = find_duplicates(act_ids)
    if act_id_dups:
        errors.append(f"evals/activation.json: Duplicate case id(s) {act_id_dups}.")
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
        "recommended": len(rec_all_names),
        "for_mat": len(fmat_entries),
        "all": len(owned) + len(all_pkg_names),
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
    args = parser.parse_args()

    errors = []
    owned, mos, mat = check_skills(errors)
    counts = check_manifests(owned, mos, mat, errors)
    checked_links, untracked_targets = check_markdown_links(errors, strict_tracked=args.strict_tracked)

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
        "untracked_link_targets": untracked_targets,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
