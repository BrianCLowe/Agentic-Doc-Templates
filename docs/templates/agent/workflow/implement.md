> **Workflow module.** Open from the [workflow index](../Modular_Docs_Workflow.md) when you need which docs to open for a stem. This pack does not run implementation.

# Working on a stem

## 3. Quick Start — Working on Any Task

The harness does the building. This pack keeps the docs those sessions read.

1. Read `docs_profile` (if set) + `Master_Index.md`: start with Sections 1-3 (map and overview), then open the stem you are changing. Read later sections if they are relevant. Read `docs/Product-Vision.md`. Under **`prevent`**, the file set includes Understanding. Under **`build-first`**, the spec is enough. Under **`post-release`**, existing shipped stems use baseline specs (no Understanding; lazy `— *(baseline when touched)*` allowed on the map), while net-new or reshaped stems follow **`balanced`**. That choice is which docs to write. It is not a coding gate.
2. Open that stem's spec and `-Understanding.md` if it exists. Record a gap the confirmed docs already make obvious on the spec when it is contract.
3. If this session changed shape or contract, update the Understanding and/or spec. Otherwise leave them.

### Post-release stems (`docs_profile.mode: post-release`)

- **Baseline spec present (`features/<Stem>.md` / `_shared/<Stem>.md`):** read it first; respect **`Invariants & Load-Bearing Quirks`** (do **not** "clean up" load-bearing quirks) and **`Tombstones`** (do **not** copy retired patterns or extend them for new flows). Check `Blast Radius & Non-Obvious Verification`.
- **Map row says `Spec: — *(baseline when touched)*`:** do **not** block trivial or localized fixes to backfill boilerplate. When changing domain rules, invariants, or cross-cutting couplings on that stem, draft or refresh its baseline spec via [`skills/adt-baseline/SKILL.md`](../skills/adt-baseline/SKILL.md) (link code entry points; do not parrot signatures/schemas).
- **Net-new capability or major re-shape:** follow **`balanced`** (`Feature_Spec_Template.md`, plus `-Understanding.md` when identity is ambiguous / multi-surface / split / *lock shape*, files on disk same turn), checked against existing baseline invariants and `docs/Product-Vision.md` trajectory.
- **Drift audit:** after refactors or releases, reconcile touched stems or run [`skills/adt-reconcile/SKILL.md`](../skills/adt-reconcile/SKILL.md) when asked.

### Shared vs feature

- Shared foundation → `_shared/[ComponentName].md` (and Understanding when the profile requires it)
- Feature → `features/[FeatureName].md` (same rule)
- If the work is really shared foundation, document it there — do not copy it into a feature spec

**Golden Rule**: If you find yourself scrolling through a long file, stop and split (§8).
