---
name: adt-reconcile
description: Reconcile live specs and baseline invariants against current code and stamp Last reconciled with code. Use when the user says reconcile docs for X, check doc drift, or audit baseline invariants after a release or refactor.
---

> **Workflow module — source of truth** for reconciling live modular docs against current code on disk. Open from `docs/templates/agent/Modular_Docs_Workflow.md` when auditing doc drift or verifying baseline invariants after hotfixes, refactors, or releases. Rules and roles summarize; **this file wins on conflict**.

# Reconcile docs against code

## Purpose & scope

Catch and repair drift between live project docs (`docs/features/*.md`, `docs/_shared/*.md`, `-Understanding.md` if present, `docs/Product-Vision.md`, `docs/Tooling.md`) and current code on disk — especially after hotfixes, refactors, or releases in `post-release` projects (and whenever code and docs may have drifted under any profile).

### Scope guard

Reconcile **only** the stem(s) or release scope the user named (or the stem this turn changed). **Never** run an unprompted project-wide reconciliation scan at session start.

---

## Inputs & version-control-agnostic rule

1. `docs/Master_Index.md` (Document Map paths, entry-point pointers, and assimilated docs)
2. The in-scope live spec(s) (`docs/features/<Stem>.md`, `docs/_shared/<Stem>.md`) and matching `-Understanding.md` if present on disk
3. `docs/Product-Vision.md` (system-of-record boundaries, active architectural trajectory, and sunset surfaces) and `docs/Tooling.md` (when external consumers or environment rails are touched)
4. Current entry-point code and tests on disk for each named stem
5. **Version-control-agnostic rule:** Compare the live spec and Understanding directly against current code and tests on disk, using `Last reconciled with code` (or `Last Updated` when `Last reconciled with code` is absent) as the reference date. If local commit history or `docs/releases/` notes exist, you may skim changes since that date as optional context to narrow what moved — **never** require `git`, `gh`, branches, or commit history, and never fail when version control is unavailable.

## Steps

1. **Verify documented claims against current code and tests on disk.**
   - For each named stem, check every `Invariants & Load-Bearing Quirks`, `Domain Rules & Why`, `Frozen / Legacy Compatibility ("Tombstones")`, `Cross-Cutting Couplings & Side Effects`, and `Blast Radius & Non-Obvious Verification` claim (plus `Overview`, `Architecture`, `Behavior`, `Acceptance`, and `Dependencies` on `docs/templates/Feature_Spec_Template.md` specs) against current code and tests on disk, alongside `docs/Product-Vision.md` trajectory and boundaries.
   - If a named `post-release` stem still lists `Spec: — *(baseline when touched)*` in `docs/Master_Index.md` with no spec on disk, report it as unbaselined and offer `docs/templates/agent/skills/adt-baseline/SKILL.md` rather than inventing silent boilerplate. If the spec is a `*(partial seed)*` (`Last reconciled with code: — *(partial seed)*`), verify its recorded seed remark(s) against disk, keep `Last reconciled with code: — *(partial seed)*` intact (do **not** stamp a full reconciliation date over a partial seed), and offer `docs/templates/agent/skills/adt-baseline/SKILL.md` if the user wants a full baseline.
2. **Guard against accidental regression vs. intentional policy change.**
   - If current code *violates* a documented load-bearing invariant, copies or extends a tombstone-banned legacy path, or contradicts a confirmed `-Understanding.md` or `docs/Product-Vision.md` boundary/trajectory, **do not silently overwrite the invariant to match broken code**.
   - Flag the mismatch clearly to the user (citing the documented rule/invariant and the conflicting code path on disk) and ask once whether policy intentionally changed or code regressed. Keep the disputed invariant intact and hold off stamping `Last reconciled with code` on that stem until the user decides.
3. **Update genuinely stale non-invariant details and stamp dates.**
   - Repair moved/renamed entry-point paths, changed couplings, newly retired tombstones, updated external-consumer notes, or policy changes the user confirmed.
   - Maintain anti-code-parroting discipline (`docs/templates/agent/skills/adt-baseline/SKILL.md`): link entry points and do **not** bloat the spec with code, route, or schema dumps.
   - When a fully baselined or standard spec reconciles cleanly (or after applying confirmed updates), set `Last reconciled with code: YYYY-MM-DD` to today (add that header field beneath `Last Updated` if reconciling an older spec that lacked it; keep `— *(partial seed)*` on partial seeds), and update `Last Updated: YYYY-MM-DD` if prose changed.
4. **Report a concise summary per stem.**
   - Emit one status line per in-scope stem:
     - `clean (reconciled YYYY-MM-DD)` — all invariants, couplings, and boundaries match code on disk on a full spec; date stamped
     - `updated` — concise note of what changed in the doc; `Last Updated` stamped (plus `Last reconciled with code` on full specs; `— *(partial seed)*` preserved on partial seeds)
     - `partial seed verified` / `unbaselined` — recorded seed remark(s) verified (`— *(partial seed)*` preserved) or no spec on disk yet (`docs/templates/agent/skills/adt-baseline/SKILL.md` offered)
     - `conflict flagged` — exact invariant / tombstone / vision mismatch needing the user's call (intentional policy change vs. code regression)

## Stop when

- Every stem in the requested scope has been audited against current code on disk and reported as `clean (reconciled YYYY-MM-DD)`, `updated`, `partial seed verified` / `unbaselined`, or `conflict flagged`

## Do not

- Run an unprompted project-wide scan at session start, or audit stems outside the named scope
- Silently rewrite or delete a documented load-bearing invariant, tombstone ban, or confirmed `Understanding` / `Product-Vision` boundary to match contradicting code
- Modify application code during a doc-reconcile pass unless the user explicitly asks to fix a regression
- Add parroted class, method, route, or column inventories while refreshing a spec
- Require `git`, `gh`, commits, branches, PRs, or clean-tree gates (files on disk are primary)
