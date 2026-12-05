---
name: Modular Documentation
description: Read Master_Index first; follow Modular_Docs_Workflow for procedure
applyTo: "**"
---

# Modular Documentation Rule

First, check if `docs/Master_Index.md` exists. If it does not exist, ignore this entire rule and work normally.

This project uses a lean modular documentation system. `docs/Master_Index.md` is the single entry point for **project context and the Document Map**. Procedure lives in **`docs/templates/agent/Modular_Docs_Workflow.md`** (paved path plus router), the named module under `docs/templates/agent/workflow/`, and on-demand skills under `docs/templates/agent/skills/`. Start there for the current ask. Read another module if you need it. Do **not** edit `docs/templates/` (pack-owned; overwritten on sync; see `docs/templates/README.md`).

This pack **creates and updates documentation**, and **syncs the pack**.

**Route by ask** *(open the playbook for the ask; an Adapter cell with a dash means no spawn)*:

| User ask | Open | Adapter |
|----------|------|---------|
| bootstrap / init modular docs / “Bootstrap the doc templates” / “Bootstrap modular docs” | **parent only** → `docs/templates/agent/skills/adt-bootstrap/SKILL.md` (do **not** spawn a bootstrap subagent) | — |
| update / sync doc templates / “Please update ADT” / “update ADT” / “sync ADT” / “sync the doc templates” | `docs/templates/agent/skills/adt-template-sync/SKILL.md` | `docs-template-sync.md` |
| yes to cleaning out leftover feature TODOs / "clean them out" / "delete the leftover feature TODOs" | `docs/templates/agent/skills/adt-template-sync/TEMPLATE_SYNC_B.md` **B0.6 Cleanout** only, without starting a template sync | — |
| check for template updates / “check for ADT updates” | `docs/templates/agent/skills/adt-template-update-check/SKILL.md` | — |
| install agent rules | `docs/templates/agent/skills/adt-rule-install/SKILL.md` -> `docs/templates/agent/tools/<key>.md` for each declared tool | — |
| regenerate role adapters / sync cursor\|grok agents from adapter-src | `docs/templates/agent/skills/adt-generate-role-adapters/SKILL.md` | — |
| draft / revise Understanding, new idea, capture intent, correct What this is / is NOT, build/update live docs from `docs/reference/` or reference files | `docs/templates/agent/skills/adt-understanding/SKILL.md` | `understanding-author.md` |
| graduate confirmed Understanding → spec | `docs/templates/agent/skills/adt-doc-graduate/SKILL.md` | `doc-graduate.md` |
| draft / lock product vision / lock product shape | `docs/templates/agent/skills/adt-product-vision/SKILL.md` | — |
| baseline / draft baseline spec for X / document existing shipped stem X | `docs/templates/agent/skills/adt-baseline/SKILL.md` | `baseline-author.md` |
| reconcile docs for X / check doc drift / audit baseline invariants against code | `docs/templates/agent/skills/adt-reconcile/SKILL.md` | `doc-reconcile.md` |
| feature / shared work (other) | `docs/Master_Index.md` + that stem’s spec and Understanding | — |

**Adapter** *(when that column names a file — user need not type `/`; harness-agnostic)*:
- If this harness has an installed `<name>` agent adapter in its project agents folder, delegate with a self-contained prompt (feature/component name, paths, user’s ask); otherwise follow the **Open** path in this session.
- **Parent-only** rows never spawn an adapter (including no `docs-bootstrap` adapter — bootstrap installs adapters, so run it in this session).
- Only delegate when a row above matches (stay in this session for tiny follow-ups, clarifying questions, or when told to skip subagents). Roles: `docs/templates/agent/roles/README.md`. Tool install paths: `docs/templates/agent/tools/README.md`.

**Docs profile** *(read `docs/ADT-settings.yaml` → `docs_profile.mode`; unset = **`prevent`** — Workflow §0.1. This chooses which docs to write. It is not a coding gate.)*:
| Mode | New map-row files |
|------|-------------------|
| **`prevent`** | Spec + Understanding (`draft`) |
| **`balanced`** | Spec; + Understanding when identity ambiguous / multi-surface / split / user asked |
| **`build-first`** | Spec. Right default for typed APIs / CRUD. |
| **`post-release`** | Existing shipped stems: Baseline spec (lazy `— *(baseline when touched)*` allowed on map; no Understanding). Net-new / reshaped stems: `balanced`. |
If `docs_profile` is unset at bootstrap / first build-from-reference / sync: suggest once from `docs/reference/` or established repo layout (briefly cite the files/signals you used), ask, record. Keep a project full of Understandings on its profile unless the user changes it.

**Standing workflow** *(read `docs/ADT-settings.yaml` → `standing.instructions` when present — Workflow §0.2)*:
- Non-empty bullets = durable **ADT playbook overrides** for documentation and sync. They apply before pack defaults.
- **LOOKOUT (every turn):** user wants to **override an ADT playbook** going forward (docs ceremony / sync / re-ask) -> **same turn** set the first-class ADT-settings key if one fits, else **append** a short bullet under `standing.instructions` and say you saved it. Do not wait for wrap-up. **Do not jot random notes**, prompt-engineering, or other-product API style into standing. If they told you **how to act in this project** and it is **not** a pack playbook override -> do **not** write standing. Full split: Workflow Section 0.2.
- Product/UI prefs for one stem → spec **Decisions** (§10), not standing. One-off “just this run” → stays out of standing. Standing holds only overrides the user stated.

**Session default** *(the user asked to change the product or its docs)*:
1. Read `docs_profile` if present; read non-empty `standing.instructions`; start with `docs/Master_Index.md` Sections 1-3 (map and overview), then the stem you are changing; read later sections if they are relevant. Read `docs/Product-Vision.md`.
2. Read that stem’s spec and `-Understanding.md` **if it exists**. On baseline specs, respect `Invariants & Load-Bearing Quirks` (do not "clean up") and `Tombstones` (do not copy/extend), and link code entry points instead of restating signatures/schemas (`adt-baseline`). Do not re-ask for shape review unless scope changes (Workflow §4).
3. Record a gap the confirmed spec or Understanding already makes obvious on the spec when it is contract. A leftover feature `*-TODO.md` stays until the user accepts the offer in TEMPLATE_SYNC B0.6. `auto-all` is not that acceptance.
4. If a **human** must act (`procure` / `decide` / `waiting`): write an Open row on **`docs/Human-TODO.md`** only (Workflow Section 13). Close a row only on the human's confirm. A `procure` for an API the running app will call -> also a **Services this app consumes** row on `docs/Tooling.md` (name, why, credential name; Workflow Section 11). Not a Required/Optional install row.
5. If `docs/Product-Vision.md` is missing at bootstrap / first live-docs / sync -> create a lightweight file to start (all profiles; deepen when identity is fuzzy, there are multiple stems, or the user asks to *lock product shape*). **Confirmed** vision: document only features that fit it (Workflow Section 4.5). Under **`build-first`**, `draft` is **not a documentation gate** (same on **`post-release`**).

**Open `Modular_Docs_Workflow.md` (index) when:** creating files, choosing shared vs feature, graduating Understanding -> spec, docs-profile or standing-capture questions, the user asks about procedure, **or context is thin** (new session, compaction, memory loss). Start with the module the index router names; read another module if you need it. Live scaffolds are fill-in blanks.

**Shared / files / shape** *(full procedure in the named module; mode gates are the table above)*:
- **`_shared/`** holds a project-owned piece only when two or more features use it, or the user named it. Empty §3.1 is fine. Workflow §1 · §0.
- **Document Map = files on disk** the same turn for `prevent` / `balanced` / `build-first` and net-new stems (spec; Understanding per §0.1 — add a map row only for files written that turn). Under **`post-release`**, confirmed **existing shipped** domains may list `Spec: — *(baseline when touched)*` (`Understanding: —`) until domain rules/couplings are touched or `adt-baseline` runs (do not block routine small fixes to backfill boilerplate).
- Lock obvious defaults; **Assumptions = real forks only**. Reference-doc examples are not the target unless clearly set as the target. Name a category input the product cannot be true without in **What this is**, even when the user did not say it (Workflow §4).
- A `draft` Understanding is not confirmed identity. **`confirmed`** → read it as guardrails. Additive vs shape → Workflow §4. Vague ideas → `docs/templates/help/IDEA_CAPTURE_TIPS.md`.

**While working:** Update the spec or Understanding when this session changed the contract or the shape.

**After changes:**
- Update Understanding/spec **only if this session** changed shape/contract. Preference corrections -> same-turn Decisions + fix stale Behavior/Acceptance/Visual (Section 10). **ADT playbook overrides** -> same-turn standing or first-class ADT-settings key (Section 0.2). Understanding update -> relocate overflow into the spec (Section 4). Don't start a session by reconciling every doc. Update the files this task actually changed. Do a wider pass only when the user asked for a docs audit or you found a real inconsistency in scope.

**Clarification** (*review spec* / *gaps* / *confidence* for a **named** stem): re-read that stem; stay on the named stem unless you find a documented dependency or the user widens the ask; wait for confirm.

**Also:** document only the product the docs confirm, and write the target architecture once shape is clear.
