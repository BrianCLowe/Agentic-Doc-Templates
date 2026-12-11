---
name: adt-baseline
description: Draft or refresh a non-code-parroting baseline spec for an existing shipped stem and run a short Why-Check. Use when the user says baseline X, draft a baseline spec for X, document existing stem X, or when non-trivial domain work touches an unbaselined or partial-seed post-release stem.
---

> **Workflow module — source of truth** for post-release baseline specs and the Why-Check. Open from `docs/templates/agent/Modular_Docs_Workflow.md` when documenting an **existing shipped stem** (under `docs_profile.mode: post-release`, or when reshaping an older build-time spec after v1 launch). Rules and roles summarize; **this file wins on conflict**.

# Baseline specs *(existing shipped stems)*

## Purpose & scope

Draft or refresh a lean, high-signal baseline spec for an **existing shipped stem** using `docs/templates/Baseline_Spec_Template.md` at `docs/features/<Stem>.md` or `docs/_shared/<Stem>.md`.

In an established or live codebase, code and tests already show *what* executes today; restating classes, endpoints, and columns in markdown creates high-maintenance rot. Baseline specs capture what code **cannot** show on its own, without inventing a `-Understanding.md` file for an already-shipped domain.

### Canonical anti-code-parroting rule

If a fact is visible from type signatures, route attributes, or schema definitions, link the entry point and do not restate it. Record only business whys, load-bearing invariants, hidden side effects, external contracts, and legacy tombstones.

---

## When to invoke

- The user says *baseline X*, *draft a baseline spec for X*, or *document existing stem X*.
- Under `docs_profile.mode: post-release`, non-trivial domain work changes business rules, cross-cutting couplings, or external contracts on an unbaselined or partial-seed shipped stem (`Spec: — *(baseline when touched)*` or `*(partial seed)*` in `docs/Master_Index.md`, or `**Last reconciled with code**: — *(partial seed)*` on the spec).
- The user asks to reshape a shipped stem's pre-launch `docs/templates/Feature_Spec_Template.md` spec into a post-release baseline spec after launch.
- **Not** for routine small fixes (typos, styling, obvious localized bug fixes) on an unbaselined or `*(partial seed)*` stem unless the user asks to baseline it.
- **Single-remark partial seed exception (`docs/templates/agent/workflow/decisions.md` #3):** If the user only accepted an offer to save a single "why" remark during a quick fix (e.g. *"yes, save that"* without asking to baseline `<Stem>`), do **not** run the full audit or Why-Check below — copy `docs/templates/Baseline_Spec_Template.md` to `docs/features/<Stem>.md` (or `docs/_shared/<Stem>.md`), fill only `Primary entry points` + that one rule/quirk, set `**Last reconciled with code**: — *(partial seed)*`, and mark the link `*(partial seed)*` in `docs/Master_Index.md`.
- **Not** for net-new capabilities or major capability re-shapes — stop and route those to `docs/templates/agent/skills/adt-understanding/SKILL.md` and `docs/templates/agent/skills/adt-docs-profile/SKILL.md` (`balanced` rules).

## Inputs

1. `docs/Master_Index.md` (Document Map rows, primary code paths, and assimilated project docs in §2.1 / §3.4)
2. `docs/Product-Vision.md` (system-of-record boundaries, active architectural trajectory, and sunset surfaces)
3. `docs/Tooling.md` (or any linked external-systems / operational runbook)
4. The stem's entry-point code and tests on disk (controllers, handlers, pages, jobs, triggers, queues, schemas)
5. Related `docs/decisions/` files on disk
6. `docs/templates/Baseline_Spec_Template.md` (scaffold for new or reshaped baseline specs)
7. Optional context *when available*: `docs/releases/` notes or local commit history (files on disk are primary — never require `git`, `gh`, branches, or version control)

## Steps

1. **Confirm existing shipped stem vs. net-new / reshaped capability.**
   - Verify that `<Stem>` is an **existing shipped capability** in the codebase on disk. Baseline specs live at `docs/features/<Stem>.md` or `docs/_shared/<Stem>.md` with **no** new `-Understanding.md` file.
   - If the ask is actually a **net-new capability or major re-shape**, **stop** and route to `docs/templates/agent/skills/adt-understanding/SKILL.md` / `balanced` rules (`docs/templates/Feature_Spec_Template.md`, plus `-Understanding.md` when identity is ambiguous, multi-surface, split, or the user says *lock shape*).
2. **Create or open the live spec (`docs/features/<Stem>.md` or `docs/_shared/<Stem>.md`) and populate its sections.**
   - If the live spec does not exist yet, copy `docs/templates/Baseline_Spec_Template.md` to `docs/features/<Stem>.md` (or `docs/_shared/<Stem>.md` for shared components) — **never** edit `docs/templates/Baseline_Spec_Template.md` in place. When upgrading an existing `*(partial seed)*` spec to a full baseline, preserve its recorded remarks while filling the remaining sections.
   - Inspect entry-point code, tests, triggers/workers/queues, and related `docs/decisions/` ADRs on disk. Extract only non-code truth into the live spec's sections:
     - `Overview & Entry Points` — 1–2 short paragraphs on the business job this area owns, `Owns` / `Does not own` boundaries (aligned with `docs/Product-Vision.md`), and `Primary entry points` (repo paths on disk; link entry points, do not restate signatures).
     - `Domain Rules & Why` — durable business or regulatory rules and *why* they work that way (policy vs. historical constraint).
     - `Invariants & Load-Bearing Quirks` — non-obvious timing, ordering, trigger, idempotency, or data constraints an agent would otherwise "clean up" or refactor away.
     - `Cross-Cutting Couplings & Side Effects` — downstream triggers, background workers, queues, shared tables/views, or external calls fired by this stem.
     - `Frozen / Legacy Compatibility ("Tombstones")` *(optional — omit section if none)* — legacy code paths, flags, or data shapes retained strictly for historical records or backward compatibility that agents must **never** copy as a pattern or extend for new flows.
     - `Decisions` — dated choices and rationale for this stem.
     - `Blast Radius & Non-Obvious Verification` — silent break risks (external DB/view/API/queue readers, file pickups, shared test-env state) and where verification lives (point to `docs/Tooling.md` or existing project runbooks/skills rather than copying repo-wide build/test commands).
   - **When converting an older build-time spec:** reshape `docs/features/<Stem>.md` (or `docs/_shared/<Stem>.md`) to match `docs/templates/Baseline_Spec_Template.md`, preserving real `Decisions`, behavioral whys, and active cross-stem dependencies while dropping stale pre-ship `- [ ] Acceptance` checklists and `In progress` build trackers. If an older confirmed `-Understanding.md` already exists on disk, leave it intact (never delete confirmed history).
3. **Stamp reconciliation dates and wire `docs/Master_Index.md`.**
   - Set both `Last Updated` and `Last reconciled with code` to today (`YYYY-MM-DD`, replacing any `— *(partial seed)*` marker).
   - If `docs/Master_Index.md` §3.1 / §3.2 listed `Spec: — *(baseline when touched)*` or carried a `*(partial seed)*` marker for `<Stem>`, update that cell to a clean working markdown link to `features/<Stem>.md` (or `_shared/<Stem>.md` for shared components) while keeping `Understanding: —`.
4. **Run a targeted Why-Check (0–5 questions, cap 5).**
   - Surface concise questions **only** for non-obvious magic values, schedules, trigger workarounds, ordering quirks, or legacy branches where code shows *what* happens without *why* (for example: *"Is the 04:05 cutoff window in `OrderRelease` a downstream settlement policy or an accidental workaround?"*).
   - **Zero questions is correct** when ADRs, tests, or code comments already explain the rationale — do **not** invent a quiz to fill a quota.
   - When the user answers, lock their answers directly into `Domain Rules & Why`, `Invariants & Load-Bearing Quirks`, `Frozen / Legacy Compatibility ("Tombstones")`, or `Decisions` in the same turn.

## Stop when

- `docs/features/<Stem>.md` (or `docs/_shared/<Stem>.md`) captures the stem's non-code truth in `docs/templates/Baseline_Spec_Template.md` shape without parroting code
- `Last Updated` and `Last reconciled with code` are stamped (`YYYY-MM-DD`) and `docs/Master_Index.md` links to the spec
- Any genuine Why-Check questions (0–5) are presented concisely (or locked into the spec if already answered)

## Do not

- Edit `docs/templates/Baseline_Spec_Template.md` in place (always copy to or update `docs/features/<Stem>.md` or `docs/_shared/<Stem>.md`)
- Parrot class names, method signatures, route attributes, request/response fields, or schema column lists that code already states directly
- Add `- [ ] Acceptance` build checklists or `In progress` trackers to baseline specs
- Invent a `-Understanding.md` file for an existing shipped stem (or delete an older confirmed `-Understanding.md` that already exists on disk)
- Duplicate repo-wide build, test, or deploy scripts into `Blast Radius & Non-Obvious Verification` — reference `docs/Tooling.md` or existing project runbooks/skills instead
- Bulk-backfill untouched stems that the user did not ask to baseline
- Block routine small fixes on unbaselined stems by forcing a baseline pass first
- Require `git`, `gh`, commits, branches, PRs, or clean-tree checks (files on disk are primary)
