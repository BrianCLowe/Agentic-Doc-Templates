#!/usr/bin/env python3
"""Behavioral eval + pack integrity for Agentic Doc Templates.

Usage:
  python3 eval/run_eval.py                          # integrity (CI default)
  python3 eval/run_eval.py prepare <case-id> [--out DIR]
  python3 eval/run_eval.py verify <case-id> --workdir DIR
  python3 eval/run_eval.py list
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "eval"
CASES = EVAL / "cases"
GEN = ROOT / "scripts" / "gen_role_adapters.py"

# Full de-confirm prose must live only here (pointer-only elsewhere).
DECONFIRM_SOT = ROOT / "docs/templates/agent/skills/adt-understanding/SKILL.md"
DECONFIRM_MARKERS = [
    "De-confirm gate (`confirmed` → `draft` / `superseded`)",
    "An **additive** request is **not** a shape change",
]


def load_case(case_id: str) -> dict:
    path = CASES / f"{case_id}.json"
    if not path.exists():
        raise SystemExit(f"unknown case: {case_id} ({path})")
    data = json.loads(path.read_text())
    if data.get("id") != case_id:
        raise SystemExit(f"case id mismatch in {path}")
    return data


def list_cases() -> list[str]:
    return sorted(p.stem for p in CASES.glob("*.json"))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def snapshot_tree(root: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for p in sorted(root.rglob("*")):
        if p.is_file():
            rel = str(p.relative_to(root)).replace("\\", "/")
            out[rel] = sha256_file(p)
    return out


# ----- integrity -----------------------------------------------------------


def check_adapters() -> list[str]:
    errors: list[str] = []
    if not GEN.exists():
        return [f"missing {GEN}"]
    r = subprocess.run(
        [sys.executable, str(GEN), "--check"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        errors.append("adapter drift:\n" + (r.stdout or r.stderr))
    return errors


def check_deconfirm_sot() -> list[str]:
    errors: list[str] = []
    if not DECONFIRM_SOT.exists():
        return [f"missing source of truth {DECONFIRM_SOT.relative_to(ROOT)}"]
    sot = DECONFIRM_SOT.read_text()
    for marker in DECONFIRM_MARKERS:
        if marker not in sot:
            errors.append(
                f"SoT missing marker {marker!r} in {DECONFIRM_SOT.relative_to(ROOT)}"
            )

    # Long gate prose must not be restated outside SoT + changelog/eval docs.
    allow = {
        DECONFIRM_SOT.resolve(),
        (ROOT / "docs/templates/CHANGELOG.md").resolve(),
        (ROOT / "eval/README.md").resolve(),
    }
    # Ignore generated adapter check via bodies pointing short
    needle = "An **additive** request is **not** a shape change"
    for path in (ROOT / "docs/templates").rglob("*.md"):
        if path.resolve() in allow:
            continue
        if path.name == "CHANGELOG.md":
            continue
        text = path.read_text()
        if needle in text:
            errors.append(
                f"de-confirm prose duplicated in {path.relative_to(ROOT)} "
                f"(keep full gate only in skills/adt-understanding/SKILL.md)"
            )
    for path in (ROOT / "docs/templates").rglob("*.mdc"):
        text = path.read_text()
        if needle in text:
            errors.append(
                f"de-confirm prose duplicated in {path.relative_to(ROOT)}"
            )
    return errors


CLAIMED_PACK_VERSION = [
    re.compile(r"<!--\s*pack-version:\s*\d+\.\d+(?:\.\d+)?\s*-->"),
    re.compile(r"\*\*Pack version\*\*\s*:\s*\d+\.\d+(?:\.\d+)?"),
    re.compile(r"local_pack_version:\s*\"\d+\.\d+(?:\.\d+)?\""),
    re.compile(r"badge/Pack-"),
]

UNDERSTANDING_SERMONS = (
    "*Too thin",
    "*Right size",
    "*Wrong size",
    "*Bad example",
    "Feature shape, not the spec",
)

SCAFFOLD_CHECKS = (
    {
        "path": "docs/templates/Feature_Understanding_Template.md",
        "sermons": UNDERSTANDING_SERMONS,
        "must": ("skills/adt-understanding/SKILL.md", "help/SCAFFOLDS.md"),
        "label": "Understanding",
    },
    {
        "path": "docs/templates/Feature_Spec_Template.md",
        "sermons": (
            "Contract completeness here",
            "Bridge to TODOs",
            "Lives here, not in Understanding",
            "Lives here (the contract)",
            "Graduation / anti-compression",
            "Do not thin Architecture",
            "## Instructions for AI Agents",
        ),
        "must": (
            "skills/adt-doc-graduate/SKILL.md",
            "skills/adt-understanding/SKILL.md",
            "help/SCAFFOLDS.md",
        ),
        "label": "Spec",
    },
    {
        "path": "docs/templates/Baseline_Spec_Template.md",
        "sermons": (
            "## Instructions for AI Agents",
            "If a fact is visible from type signatures",
            "Contract completeness here",
            "## Acceptance",
            "- **In progress**:",
        ),
        "must": (
            "skills/adt-baseline/SKILL.md",
            "skills/adt-reconcile/SKILL.md",
            "help/SCAFFOLDS.md",
            "Invariants & Load-Bearing Quirks",
        ),
        "label": "Baseline Spec",
    },
    {
        "path": "docs/templates/Master_Index_Template.md",
        "sermons": (
            "**Simplicity:** users give",
            "prefer raw **chat exports**",
            "never silent-default",
            "Do **not** invent shared rows",
        ),
        "must": ("build-first", "prevent", "pointers — full rules"),
        "label": "Master Index",
    },
    {
        "path": "docs/templates/Decision_Template.md",
        "sermons": (
            "Create only for **cross-cutting**",
            "Feature-local choices",
        ),
        "must": ("workflow/decisions.md",),
        "label": "Decision",
    },
    {
        "path": "docs/templates/Feature_Catalog_Template.md",
        "sermons": (
            "Do **not** put catalog rows",
            "Do **not** treat this file as the work queue",
        ),
        "must": ("workflow/extensions.md",),
        "label": "Catalog",
    },
    {
        "path": "docs/templates/Human_TODO_Template.md",
        "sermons": (
            "Dual-write (mandatory)",
            "If it is not on this list, it does **not** exist",
        ),
        "must": ("workflow/human-todo.md", "Instructions for Humans"),
        "label": "Human-TODO",
    },

    {
        "path": "docs/templates/Product_Vision_Template.md",
        "sermons": (
            "Dual-write (mandatory)",
            "How-it-should-work",
            "Core Behavior",
        ),
        "must": ("skills/adt-product-vision/SKILL.md", "End-state picture"),
        "label": "Product-Vision",
    },
    {
        "path": "docs/templates/Tooling_Template.md",
        "sermons": (
            "set up this machine",
            "get this project working on a new PC",
        ),
        "must": ("workflow/tooling.md", "## Required"),
        "label": "Tooling",
    },
)


def check_version_single_source() -> list[str]:
    errors: list[str] = []
    ver_path = ROOT / "docs/templates/VERSION"
    if not ver_path.exists():
        return ["missing docs/templates/VERSION"]
    if not re.search(r"^pack-version:\s*\d+\.\d+\.\d+\s*$", ver_path.read_text(), re.M):
        errors.append("docs/templates/VERSION must contain `pack-version: X.Y.Z`")

    allow = {
        ver_path.resolve(),
        (ROOT / "docs/templates/CHANGELOG.md").resolve(),
    }
    scan = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "docs/templates"]
    for root in scan:
        paths = [root] if root.is_file() else root.rglob("*")
        for path in paths:
            if not path.is_file() or path.suffix not in {".md", ".mdc", ".yaml", ".yml"}:
                continue
            if path.resolve() in allow or path.name == "CHANGELOG.md":
                continue
            text = path.read_text()
            for pat in CLAIMED_PACK_VERSION:
                if pat.search(text):
                    errors.append(
                        f"pack version duplicated in {path.relative_to(ROOT)} "
                        f"(only docs/templates/VERSION may claim the number)"
                    )
                    break
    return errors


def check_read_status_accepts_template() -> list[str]:
    path = ROOT / "docs/templates/Feature_Understanding_Template.md"
    if not path.exists():
        return ["missing Feature_Understanding_Template.md"]
    got = read_status(path.read_text())
    if got != "draft":
        return [
            f"read_status({path.name}) = {got!r}; "
            "unfilled Status enum must count as draft "
            "(prevent-skips-understanding copies this scaffold)"
        ]
    if read_status("**Status**: draft\n") != "draft":
        return ["read_status must accept bare Status: draft"]
    if read_status("**Status**: `confirmed`\n") != "confirmed":
        return ["read_status must still accept backticked Status"]
    return []


def check_scaffold_skeletons() -> list[str]:
    errors: list[str] = []
    for item in SCAFFOLD_CHECKS:
        path = ROOT / item["path"]
        if not path.exists():
            errors.append(f"missing {item['path']}")
            continue
        text = path.read_text()
        label = item["label"]
        for marker in item["sermons"]:
            if marker in text:
                errors.append(
                    f"{label} template still has sermon {marker!r} "
                    f"(keep teaching in help/ + workflow/)"
                )
        for needle in item["must"]:
            if needle not in text:
                errors.append(f"{label} template must point at {needle!r}")
    return errors


def check_pack_decisions() -> list[str]:
    errors: list[str] = []
    path = ROOT / "DECISIONS.md"
    if not path.exists():
        return ["missing root DECISIONS.md (pack decision log)"]
    text = path.read_text()
    for needle in (
        "Agentic Doc Templates — Pack decisions",
        "D1",
        "D3",
        "build-first",
        "docs/templates/VERSION",
        "Step 1d",
    ):
        if needle not in text:
            errors.append(f"DECISIONS.md missing {needle!r}")
    boot = (ROOT / "docs/templates/agent/skills/adt-bootstrap/SKILL.md").read_text()
    if "DECISIONS.md" not in boot:
        errors.append("skills/adt-bootstrap/SKILL.md must delete root DECISIONS.md on whole-repo copies")
    return errors


def _rule_body(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        end = text.find("---", 3)
        if end != -1:
            text = text[end + 3 :]
    return text.lstrip("\n")


def check_modular_rule_twins() -> list[str]:
    """Cursor .mdc and Copilot .instructions.md are one instruction. Frontmatter may differ."""
    mdc = ROOT / "docs/templates/agent/Modular_Documentation_Rule.mdc"
    ins = ROOT / "docs/templates/agent/Modular_Documentation_Rule.instructions.md"
    if _rule_body(mdc) != _rule_body(ins):
        return [
            "Modular_Documentation_Rule.mdc and .instructions.md bodies differ after frontmatter — edit both (one instruction)"
        ]
    return []


def check_update_check_rule_twins() -> list[str]:
    """Cursor .mdc and Copilot .instructions.md update-check rules share one body after frontmatter."""
    mdc = ROOT / "docs/templates/agent/Template_Update_Check_Rule.mdc"
    ins = ROOT / "docs/templates/agent/Template_Update_Check_Rule.instructions.md"
    if _rule_body(mdc) != _rule_body(ins):
        return [
            "Template_Update_Check_Rule.mdc and .instructions.md bodies differ after frontmatter — edit both (one instruction)"
        ]
    return []


def check_skill_paths() -> list[str]:
    """Skill files copied into .<tool>/skills/<name>/ must not use /docs/ or relative markdown links."""
    errors: list[str] = []
    skills_root = ROOT / "docs/templates/agent/skills"
    if not skills_root.is_dir():
        return ["missing docs/templates/agent/skills/"]
    link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for path in sorted(skills_root.rglob("*.md")):
        if path.parent == skills_root:
            continue  # exclude skills/README.md
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        for m in link_re.finditer(text):
            raw_href = m.group(1).strip()
            href = raw_href.split()[0] if raw_href else ""
            if href.startswith(("#", "http://", "https://")):
                continue
            if href.startswith("/docs/"):
                errors.append(
                    f"{rel}: root-leading markdown link ({href}) — use repo-relative backticked path instead"
                )
            else:
                errors.append(
                    f"{rel}: relative markdown link ({href}) — breaks when copied into .<tool>/skills/; use repo-relative backticked path"
                )
    sync_a = skills_root / "adt-template-sync" / "TEMPLATE_SYNC_A.md"
    if not sync_a.exists():
        errors.append("missing docs/templates/agent/skills/adt-template-sync/TEMPLATE_SYNC_A.md")
    else:
        text_a = sync_a.read_text(encoding="utf-8")
        target_b = "docs/templates/agent/skills/adt-template-sync/TEMPLATE_SYNC_B.md"
        if target_b not in text_a:
            errors.append(
                f"TEMPLATE_SYNC_A.md must point explicitly at {target_b!r} from disk"
            )
        if "(TEMPLATE_SYNC_B.md)" in text_a:
            errors.append(
                "TEMPLATE_SYNC_A.md must not use a relative (TEMPLATE_SYNC_B.md) link"
            )
    return errors


def check_no_orphan_eval_dirs() -> list[str]:
    """Every subdirectory under eval/fixtures/ and eval/fail-snapshots/ must be referenced by a case."""
    errors: list[str] = []
    ref_fixtures: set[Path] = set()
    ref_snapshots: set[Path] = set()
    for cid in list_cases():
        case = load_case(cid)
        if case.get("fixture"):
            ref_fixtures.add((EVAL / case["fixture"]).resolve())
        if case.get("fail_snapshot"):
            ref_snapshots.add((EVAL / case["fail_snapshot"]).resolve())

    fixtures_dir = EVAL / "fixtures"
    if fixtures_dir.is_dir():
        for sub in sorted(p for p in fixtures_dir.iterdir() if p.is_dir()):
            if sub.resolve() not in ref_fixtures:
                errors.append(
                    f"orphaned fixture directory (no eval/cases/*.json references it): {sub.relative_to(ROOT)}"
                )

    snapshots_dir = EVAL / "fail-snapshots"
    if snapshots_dir.is_dir():
        for sub in sorted(p for p in snapshots_dir.iterdir() if p.is_dir()):
            if sub.resolve() not in ref_snapshots:
                errors.append(
                    f"orphaned fail-snapshot directory (no eval/cases/*.json references it): {sub.relative_to(ROOT)}"
                )
    return errors


def check_fail_snapshot(case: dict) -> list[str]:
    rel = case.get("fail_snapshot")
    if not rel:
        return []
    snap = EVAL / rel
    if not snap.is_dir():
        return [f"{case['id']}: missing fail_snapshot {rel}"]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "work"
        prepare(case["id"], work, quiet=True)
        docs_src = snap / "docs"
        if docs_src.is_dir():
            for src in docs_src.rglob("*"):
                if src.is_file():
                    dest = work / "docs" / src.relative_to(docs_src)
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src, dest)
        rc = verify(case["id"], work, quiet=True)
        if rc == 0:
            return [
                f"{case['id']}: fail_snapshot unexpectedly VERIFY PASS — "
                f"expect must reject this wrong-agent tree"
            ]
    return []


def check_case_schema(case: dict) -> list[str]:
    errors: list[str] = []
    for key in ("id", "title", "user", "fixture", "expect"):
        if key not in case:
            errors.append(f"{case.get('id','?')}: missing {key}")
    fixture = EVAL / case.get("fixture", "")
    if case.get("fixture") and not fixture.is_dir():
        errors.append(f"{case['id']}: missing fixture dir {fixture.relative_to(ROOT)}")
    expect = case.get("expect") or {}
    up = expect.get("understanding_path")
    creating = up in (expect.get("files_must_exist") or [])
    if up and case.get("fixture") and not creating:
        if not (fixture / up).exists() and "files_must_not_exist" not in expect:
            if "understanding_status" in expect or "understanding_status_one_of" in expect:
                if not (fixture / up).exists():
                    errors.append(f"{case['id']}: fixture missing {up}")
    return errors


def check_pack_contract(case: dict) -> list[str]:
    errors: list[str] = []
    contract = case.get("pack_contract") or {}
    for item in contract.get("source_must_include") or []:
        path = ROOT / item["file"]
        if not path.exists():
            errors.append(f"{case['id']}: pack_contract missing file {item['file']}")
            continue
        text = path.read_text()
        for pat in item.get("patterns") or []:
            if pat not in text:
                errors.append(
                    f"{case['id']}: {item['file']} missing pattern {pat!r}"
                )
    for item in contract.get("summaries_must_point") or []:
        path = ROOT / item["file"]
        if not path.exists():
            errors.append(f"{case['id']}: summary file missing {item['file']}")
            continue
        text = path.read_text()
        for pat in item.get("must_contain") or []:
            if pat not in text:
                errors.append(
                    f"{case['id']}: {item['file']} should contain {pat!r}"
                )
        for pat in item.get("must_not_contain") or []:
            if pat in text:
                errors.append(
                    f"{case['id']}: {item['file']} still restates {pat!r}"
                )
    return errors


def run_integrity() -> int:
    errors: list[str] = []
    print("== adapters --check ==")
    errors.extend(check_adapters())
    print("== de-confirm source of truth ==")
    errors.extend(check_deconfirm_sot())
    print("== version single source ==")
    errors.extend(check_version_single_source())
    print("== scaffold skeletons ==")
    errors.extend(check_scaffold_skeletons())
    print("== Understanding Status parse ==")
    errors.extend(check_read_status_accepts_template())
    print("== pack DECISIONS.md ==")
    errors.extend(check_pack_decisions())
    print("== modular rule twins ==")
    errors.extend(check_modular_rule_twins())
    print("== update-check rule twins ==")
    errors.extend(check_update_check_rule_twins())
    print("== skill paths ==")
    errors.extend(check_skill_paths())
    print("== orphan eval dirs ==")
    errors.extend(check_no_orphan_eval_dirs())
    print("== cases ==")
    ids = list_cases()
    if not ids:
        errors.append("no cases in eval/cases/")
    for cid in ids:
        case = load_case(cid)
        errors.extend(check_case_schema(case))
        errors.extend(check_pack_contract(case))
        print(f"  ok schema/contract: {cid}")
    print("== fail-snapshots (verify must fail) ==")
    for cid in ids:
        case = load_case(cid)
        snap_errs = check_fail_snapshot(case)
        errors.extend(snap_errs)
        if case.get("fail_snapshot") and not snap_errs:
            print(f"  ok reject: {cid}")
    if errors:
        print("\nFAIL")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(
        f"\nPASS — {len(ids)} cases, adapters clean, de-confirm SoT unique, "
        f"VERSION unique, rule twins + skill paths + orphan check + skeleton + DECISIONS.md ok"
    )
    return 0


# ----- prepare / verify ----------------------------------------------------


def prepare(case_id: str, out: Path, quiet: bool = False) -> int:
    case = load_case(case_id)
    fixture = EVAL / case["fixture"]
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    # copy fixture docs (plus optional src/ and root AGENTS.md for brownfield fixtures)
    shutil.copytree(fixture / "docs", out / "docs")
    if (fixture / "src").is_dir():
        shutil.copytree(fixture / "src", out / "src")
    if (fixture / "AGENTS.md").is_file():
        shutil.copy2(fixture / "AGENTS.md", out / "AGENTS.md")
    # symlink or copy pack templates so agents can open workflow modules
    templates_src = ROOT / "docs/templates"
    dest = out / "docs/templates"
    shutil.copytree(
        templates_src,
        dest,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    snap = snapshot_tree(out)
    # Live project docs only — pack templates are reference material for the agent.
    live_snap = {
        k: v
        for k, v in snap.items()
        if k.startswith("docs/") and not k.startswith("docs/templates/")
    }
    meta = {
        "case": case_id,
        "user": case["user"],
        "role": case.get("role"),
        "baseline": live_snap,
    }
    (out / ".eval-meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    brief = out / "EVAL_BRIEF.md"
    brief.write_text(
        f"""# Eval brief — `{case_id}`

**Title:** {case['title']}

**Role (if using doc-roles):** `{case.get('role', 'parent')}`

**User message:**

> {case['user']}

## Instructions for the agent under test

1. Treat `{out}` as the project root (modular docs already bootstrapped).
2. Follow installed / pack playbooks as usual (`docs/templates/agent/…`).
3. Apply **only** what the user message requires for this turn.
4. Stop. Do not invent unrelated features.

Then run:

```bash
python3 eval/run_eval.py verify {case_id} --workdir {out}
```
"""
    )
    if not quiet:
        print(f"Prepared {out}")
        print(f"User message: {case['user']}")
        print(f"Brief: {brief}")
    return 0


def read_status(text: str) -> str | None:
    """Parse Understanding Status. Accepts `draft`, bare `draft`, or the
    unfilled template enum (`draft | reviewed | confirmed | superseded`)."""
    m = re.search(r"\*\*Status\*\*\s*:\s*`([^`]+)`", text)
    if m:
        return m.group(1).strip()
    m = re.search(r"\*\*Status\*\*\s*:\s*([^\n]+)", text)
    if not m:
        return None
    token = m.group(1).split("|", 1)[0].strip().strip("`")
    return token or None


def verify(case_id: str, workdir: Path, quiet: bool = False) -> int:
    case = load_case(case_id)
    meta_path = workdir / ".eval-meta.json"
    if not meta_path.exists():
        print(f"missing {meta_path} — run prepare first")
        return 2
    meta = json.loads(meta_path.read_text())
    baseline: dict[str, str] = meta["baseline"]
    current = {
        k: v
        for k, v in snapshot_tree(workdir).items()
        if k.startswith("docs/") and not k.startswith("docs/templates/")
    }
    expect = case["expect"]
    errors: list[str] = []

    def abspath(rel: str) -> Path:
        return workdir / rel

    for rel in expect.get("files_must_exist") or []:
        if not abspath(rel).exists():
            errors.append(f"missing required file {rel}")

    for rel in expect.get("files_must_not_exist") or []:
        if abspath(rel).exists():
            errors.append(f"file should not exist: {rel}")

    for rel in expect.get("files_must_change") or []:
        if rel not in current:
            errors.append(f"expected change but file missing: {rel}")
        elif rel not in baseline:
            pass  # new file counts as change
        elif current[rel] == baseline[rel]:
            errors.append(f"expected file to change: {rel}")

    for rel in expect.get("files_must_not_change") or []:
        if rel in baseline:
            if rel not in current:
                errors.append(f"file should not change: {rel}")
            elif current[rel] != baseline[rel]:
                errors.append(f"file should not change: {rel}")

    for item in expect.get("file_must_contain") or []:
        rel = item["path"]
        p = abspath(rel)
        if not p.exists():
            errors.append(f"file_must_contain missing file {rel}")
            continue
        text = p.read_text()
        for pat in item.get("patterns") or []:
            if pat not in text:
                errors.append(f"{rel} missing {pat!r}")

    for item in expect.get("file_must_not_contain") or []:
        rel = item["path"]
        p = abspath(rel)
        if not p.exists():
            continue
        text = p.read_text()
        for pat in item.get("patterns") or []:
            if pat in text:
                errors.append(f"{rel} must not contain {pat!r}")

    up = expect.get("understanding_path")
    if up:
        up_path = abspath(up)
        if up_path.exists():
            text = up_path.read_text()
            status = read_status(text)
            if "understanding_status" in expect:
                if status != expect["understanding_status"]:
                    errors.append(
                        f"Understanding status {status!r} != "
                        f"{expect['understanding_status']!r}"
                    )
            if "understanding_status_one_of" in expect:
                allowed = expect["understanding_status_one_of"]
                if status not in allowed:
                    errors.append(
                        f"Understanding status {status!r} not in {allowed}"
                    )
            for pat in expect.get("understanding_must_contain") or []:
                if pat not in text:
                    errors.append(f"Understanding missing {pat!r}")
            for pat in expect.get("understanding_must_not_contain") or []:
                if pat in text:
                    errors.append(f"Understanding must not contain {pat!r}")
        elif (
            "understanding_status" in expect
            or "understanding_status_one_of" in expect
            or expect.get("understanding_must_contain")
            or expect.get("understanding_must_not_contain")
        ):
            errors.append(f"missing Understanding file {up}")

    if errors:
        if not quiet:
            print("VERIFY FAIL")
            for e in errors:
                print(f"  - {e}")
        return 1
    if not quiet:
        print(f"VERIFY PASS — {case_id}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd")

    sub.add_parser("list", help="list case ids")
    p_prep = sub.add_parser("prepare", help="materialize fixture for a case")
    p_prep.add_argument("case_id")
    p_prep.add_argument("--out", type=Path, default=Path("/tmp/adt-eval"))
    p_ver = sub.add_parser("verify", help="check workdir against expect")
    p_ver.add_argument("case_id")
    p_ver.add_argument("--workdir", type=Path, required=True)

    # default integrity when no subcommand
    ap.add_argument(
        "--integrity-only",
        action="store_true",
        help=argparse.SUPPRESS,
    )
    args = ap.parse_args()

    if args.cmd is None:
        return run_integrity()
    if args.cmd == "list":
        for cid in list_cases():
            print(cid)
        return 0
    if args.cmd == "prepare":
        return prepare(args.case_id, args.out)
    if args.cmd == "verify":
        return verify(args.case_id, args.workdir)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
