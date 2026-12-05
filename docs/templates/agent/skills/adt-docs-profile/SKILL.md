---
name: adt-docs-profile
description: Suggest, record, or change the docs profile. Use when docs_profile is unset or the user says set docs profile.
---

> **Workflow module.** Open from `docs/templates/agent/Modular_Docs_Workflow.md` when docs profile procedure is needed. Start here; read another module if the ask needs it.

# Docs profile

## 0.1 Docs profile *(ceremony modes)*

**Live setting:** `docs/ADT-settings.yaml` → `docs_profile.mode` (`prevent` | `balanced` | `build-first` | `post-release`). Example: `docs/templates/agent/ADT-settings.example.yaml`.

**Legacy value:** `ship-first` is `build-first`. When you read it, rewrite the setting to `build-first` the same turn (sync does this in TEMPLATE_SYNC **B0.1b**). Do not re-ask. Do not treat it as unset.

| Mode | Default file set on new map row | When to use |
|------|----------------------------------|-------------|
| **`prevent`** | Spec + **Understanding** (`draft`) | **Editors, games, multi-surface / identity-risky products.** Unset -> this mode (do not silent-downgrade those projects). |
| **`balanced`** | Spec; **+ Understanding** when identity is ambiguous / multi-surface / split pressure / user asked | Mid-size / mixed; you accept agent judgment on “needs shape file?” |
| **`build-first`** | Spec only (Understanding **not** required) | **Typed APIs, CRUD, clear contracts.** First-class default for those products — not a concession or “ceremony off.” Also prototypes / fix-forward teams. |
| **`post-release`** | **Existing shipped stems:** baseline spec (`docs/templates/Baseline_Spec_Template.md`, Understanding **not** required; lazy `Spec: — *(baseline when touched)*` allowed on map). **Net-new / reshaped stems:** follow **`balanced`** (files on disk same turn). | **Established / live / post-migration applications** where code and tests already define current behavior, bulk spec backfills would rot, and agents need domain *whys*, load-bearing invariants, hidden couplings, and legacy tombstones. First-class choice alongside `build-first` and `prevent`. |

The profile chooses **which docs to write**. It is not a coding gate. A `draft` Understanding is not confirmed identity; it does not forbid the harness from writing code.

**Asymmetric stem rule (`post-release`):**

- **Existing shipped stems (`baseline`):** write a lean, non-code-parroting baseline spec from `docs/templates/Baseline_Spec_Template.md` at `docs/features/<Stem>.md` or `docs/_shared/<Stem>.md` via `docs/templates/agent/skills/adt-baseline/SKILL.md` (**no** `-Understanding.md`). Confirmed shipped stems may sit on `docs/Master_Index.md` §3.2 as `Spec: — *(baseline when touched)*` (`Understanding: —`) until non-trivial domain work touches them or the user runs `adt-baseline`. Routine small fixes on an unbaselined stem do **not** force spec backfilling first. Audit drift against code via `docs/templates/agent/skills/adt-reconcile/SKILL.md`.
- **Net-new capabilities or major re-shapes** inside that repo: follow **`balanced`** (`docs/templates/Feature_Spec_Template.md` + `-Understanding.md` when identity is ambiguous / multi-surface / split / *lock shape*, same-turn files on disk), checked against existing baseline invariants and `docs/Product-Vision.md` authority/trajectory.

**Always required (all modes):** Master Index + Document Map, **spec** (under `post-release`, confirmed existing shipped stems may stay `Spec: — *(baseline when touched)*` until touched or baselined; net-new stems write their file set the same turn). Human inbox rules (§13) when a human must act. Catalog / decisions remain optional per their own sections.

**Product vision** (`docs/Product-Vision.md` - whole-product end-state): **always create** (all profiles; unset -> prevent). **`prevent`** -> `draft` + user confirms product shape. **`balanced`** -> lightweight; deepen when 2+ stems / fuzzy whole / *lock product shape*. **`build-first`** -> lightweight destination to start; deepen when identity is fuzzy, there are multiple stems, or the user asks to *lock product shape*; **not a gate** until *lock product shape* + confirm. **`post-release`** -> lightweight system-of-record boundaries, active architectural trajectory (*Moving From → To*), and deprecated/sunset surfaces; **not a gate** until *lock product shape* + confirm. Confirmed -> feature work must not fight it. `docs/templates/agent/skills/adt-product-vision/SKILL.md` Section 4.5.

**Unset `docs_profile`:** treat as **`prevent`**. Do **not** invent `build-first` or `post-release` because files are missing.

**Suggest once** *(bootstrap Step 3p preference batch / first "build from reference" / sync B0.4 if still unset)*:

1. Skim `docs/reference/` (if any), top-level repo layout (e.g. established `src/` / `app/` modules, `README.md`, existing `docs/decisions/` or `docs/releases/`), and this conversation. Do not turn a profile suggestion into a full-project audit.
2. Recommend a mode and briefly cite the reference files or repo signals you actually used (path + quote or paraphrase). If onboarding a repo with an established shipped codebase (`src/` / `app/` modules, existing ADRs/releases) rather than greenfield idea exports, recommend **`post-release`**. **Explain all 4 options in plain language** so the user is not guessing labels:
   - **prevent** — “Write Understanding and confirm is/is-not” — competing product identities; “not X”; **editors, games, multi-surface**
   - **build-first** — “Spec only; no Understanding file required” — **typed API / CRUD / clear contract** (the right default there); also prototype/spike; tiny map
   - **balanced** — “Understanding only when identity is fuzzy (multi-surface, not-X, split, or you say lock shape)” — mid-size / mixed signals
   - **post-release** — “Established / live app: lean baseline specs capturing whys, invariants, couplings, and tombstones added lazily when areas are touched (no Understanding on shipped stems, no bulk backfill); net-new or reshaped features use balanced” — **shipped codebases, post-v1 apps, migrations**
3. **Ask once** (bootstrap: inside Step 3p preference batch). Record `docs_profile.mode`, `recorded`, and `source: agent-suggested` or `user`.
4. Re-ask only on explicit *Set docs profile to prevent|balanced|build-first|post-release*.

**Upgrade / downgrade:**

| Change | Behavior |
|--------|----------|
| → **prevent** | Create missing Understandings as `draft` for map rows that lack them; do not wipe specs |
| → **balanced** | Keep existing Understandings; stop requiring new ones when identity is clear |
| → **build-first** | Stop requiring Understanding / confirm; **do not delete** existing `-Understanding.md` files |
| → **post-release** | Keep existing specs and `-Understanding.md` files on disk (**never** delete confirmed history); stop requiring `-Understanding.md` on shipped stems; net-new or reshaped stems follow `balanced`; existing build-time specs may reshape to `docs/templates/Baseline_Spec_Template.md` lazily when touched or via `docs/templates/agent/skills/adt-baseline/SKILL.md` |
| *Lock shape for [Stem]* (any mode) | Draft/update that stem’s Understanding for **that stem** |
