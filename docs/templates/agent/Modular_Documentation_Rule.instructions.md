---
name: Modular Documentation
description: Read Master_Index first; follow Modular_Docs_Workflow for procedure
applyTo: "**"
---

# Modular Documentation Rule

First, check if `docs/Master_Index.md` exists. If it does not exist, ignore this entire rule and work normally.

This pack **creates and updates documentation**, and **syncs the pack**. `docs/Master_Index.md` is the entry point for project context and the Document Map; procedure lives in `docs/templates/agent/Modular_Docs_Workflow.md`, `docs/templates/agent/workflow/`, and on-demand skills under `docs/templates/agent/skills/` (index: `docs/templates/agent/skills/README.md`). Do **not** edit `docs/templates/` or pack-managed rule/skill copies (overwritten on sync; see `docs/templates/README.md`) — put custom project behavior or overrides in your own harness rule (always-on constraint) or skill (on-demand procedure).

**Adapter:** Optional subagent adapters exist for five skills (`understanding-author.md`, `doc-graduate.md`, `baseline-author.md`, `doc-reconcile.md`, `docs-template-sync.md`). When a matching adapter is installed in this harness's agents folder, delegate with a self-contained prompt (stem, paths, ask) — skip for tiny follow-ups; otherwise follow the skill in-session. Bootstrap is parent-only (do **not** spawn a bootstrap subagent; no `docs-bootstrap` adapter).

**Docs profile** *(`docs/ADT-settings.yaml` → `docs_profile.mode`; unset = **`prevent`**. Chooses which docs to write — not a coding gate. Full rules: `docs/templates/agent/skills/adt-docs-profile/SKILL.md`)*:

| Mode | New map-row files |
|------|-------------------|
| **`prevent`** | Spec + Understanding (`draft`) |
| **`balanced`** | Spec; + Understanding when identity is ambiguous / multi-surface / split / user asked |
| **`build-first`** | Spec |
| **`post-release`** | Existing shipped stems: Baseline spec (lazy `— *(baseline when touched)*` allowed on map; no Understanding). Net-new / reshaped stems: `balanced`. |

**Session default** *(changing the product or its docs)*:
1. Read `docs/ADT-settings.yaml` (`docs_profile`) and `docs/Master_Index.md` (§1–3) together, then open the target stem's spec + `-Understanding.md` (if any). Open `docs/Product-Vision.md` when adding, scoping, or reshaping features (or checking whole-product boundaries/trajectory).
2. Respect confirmed shape and vision: `draft` Understanding is not confirmed identity; `confirmed` Understanding is guardrails (additive work updates the spec and keeps `confirmed`; don't re-ask shape unless scope changes). Only document features that fit a `confirmed` `Product-Vision.md` (`draft` is not a gate under `build-first` / `post-release`).
3. On `post-release` baseline specs, respect `Invariants & Load-Bearing Quirks` (do not "clean up") and `Tombstones` (do not copy/extend); link code entry points instead of parroting signatures/schemas; do not block routine small fixes on `— *(baseline when touched)*` or `*(partial seed)*` rows.
4. If a **human** must act (`procure` / `decide` / `waiting`), follow `docs/templates/agent/workflow/human-todo.md` (Open rows on `docs/Human-TODO.md` only; close only on human confirm).
5. Update only docs this task changed (contract/shape changes, obvious contract gaps on the spec, or durable preference corrections / non-obvious "why" explanations a future session might mistake for a bug → same-turn spec per `docs/templates/agent/workflow/decisions.md`). Never start a session with a project-wide doc audit.

**Procedure (open directly):** files/map layout → `docs/templates/agent/workflow/naming-layout.md` · `_shared/` → `workflow/shared-components.md` · tooling/catalogs/splits → `workflow/tooling.md`, `workflow/extensions.md` · overview or thin context (new session / compaction) → `docs/templates/agent/Modular_Docs_Workflow.md`.
