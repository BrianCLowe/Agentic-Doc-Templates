> **Workflow module.** Open from the [workflow index](../Modular_Docs_Workflow.md) for same-turn Decisions and non-obvious "why" capture.

# Decisions

## 10. Decisions & non-obvious "why" *(lightweight)*

Record **why** something works the way it does — not every task, only choices and explanations with lasting impact. **Capture in the same turn** — do not rely on the user asking to wrap up the session.

| Where | Use for |
|-------|---------|
| **Decisions** section in feature or shared **spec** *(or on a baseline spec: **Domain Rules & Why**, **Invariants & Load-Bearing Quirks**, or **Tombstones**)* | Choices, preference corrections, and non-obvious "why" / intentional quirks local to that stem ([`Feature_Spec_Template.md`](../../Feature_Spec_Template.md), [`Baseline_Spec_Template.md`](../../Baseline_Spec_Template.md)) |
| `docs/decisions/YYYY-MM-DD-short-title.md` | Cross-cutting choices or rationale affecting multiple stems ([`Decision_Template.md`](../../Decision_Template.md)) |

**When to record:**

1. **Understanding review** — user confirms a tradeoff → add row(s) when graduating / updating the spec (§2).
2. **Implement / polish** *(confirmed stem)* — user corrects a **preference that could be “improved away”** (e.g. always-on vs proximity chrome, confirm-before-delete, hide type while writing, empty lines aren’t chunks) → **same turn** append 1-line row(s) to that stem’s **Decisions** table. If Behavior / Acceptance / Visual references still state the old contract, fix those sentences in the **same edit**.
3. **Non-obvious "why" / intentional quirk** *(any profile — greenfield, games, or legacy/shipped apps)* — user explains *why* something works in a way a future session would otherwise suspect is a bug, typo, or cleanup target (an intentional weird mechanic/name, business or regulatory rule, load-bearing quirk, hidden external consumer, or legacy trap) → **same turn** record it in that stem's spec (`Decisions`, or on a baseline spec whichever of `Domain Rules & Why`, `Invariants & Load-Bearing Quirks`, or `Tombstones` fits best — and fix any contradicting spec sentence). If the stem has no spec yet (e.g. `— *(baseline when touched)*`), **offer** to capture it rather than silently creating a full baseline spec for a single remark.

**Skip:** pure spacing / pixel tweaks, routine narration, or facts already obvious from code, types, or tests unless the user says “remember this.” Do **not** create `docs/decisions/` ADRs for feature-local choices or polish — those go on that stem’s spec. ADT records durable rationale in **docs** (`docs/`); inline code comments (`// WHY:`) follow your repo’s own rules or conventions.

**Pattern:** `date | choice | why (short)`. Prefer several rows on one polish burst over separate ADR files.

Link standalone decision files from Master Index §3.4.

---
