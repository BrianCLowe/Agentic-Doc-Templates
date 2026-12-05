# Scaffolds vs teaching

Live files under `docs/` are **fill-in blanks**. Teaching, examples, and "how to write this" live here in `help/` (humans) and in [`../agent/skills/`](../agent/skills/README.md) and [`../agent/workflow/`](../agent/workflow/README.md) (agents). Do not copy sermons into a live Understanding, spec, Product-Vision, or Master Index At a Glance.

| Live file | What you fill in | Humans read | Agents re-open when context is thin |
|-----------|------------------|-------------|-------------------------------------|
| `*-Understanding.md` | Shape blanks: is / is not, Relationship, Assumptions | This page + [`IDEA_CAPTURE_TIPS.md`](IDEA_CAPTURE_TIPS.md) | [`skills/adt-understanding/SKILL.md`](../agent/skills/adt-understanding/SKILL.md) |
| Feature / shared **spec** | Contract: Architecture, Behavior, Acceptance, Decisions, Visual refs | [`USAGE.md`](USAGE.md) | [`skills/adt-doc-graduate/SKILL.md`](../agent/skills/adt-doc-graduate/SKILL.md) §2 |
| **Baseline spec** (`post-release` shipped stem) | Non-code domain contract (`Baseline_Spec_Template.md`): whys, invariants, couplings, tombstones, Decisions, blast radius | This page + [`USAGE.md`](USAGE.md) | [`skills/adt-baseline/SKILL.md`](../agent/skills/adt-baseline/SKILL.md) · [`skills/adt-reconcile/SKILL.md`](../agent/skills/adt-reconcile/SKILL.md) |
| `Master_Index.md` | Overview + Document Map | [`SETUP.md`](SETUP.md) | [`workflow/naming-layout.md`](../agent/workflow/naming-layout.md) |
| `Product-Vision.md` | Whole-product is / is not + **end-state picture** + how the map fits | This page | [`skills/adt-product-vision/SKILL.md`](../agent/skills/adt-product-vision/SKILL.md) |
| `Human-TODO.md` / `Tooling.md` | Inbox / project tools, services, external contracts, and guardrails | This pack's help | [`workflow/human-todo.md`](../agent/workflow/human-todo.md) - [`workflow/tooling.md`](../agent/workflow/tooling.md) |
| `docs/decisions/` | Cross-cutting **why** | [`USAGE.md`](USAGE.md) | [`workflow/decisions.md`](../agent/workflow/decisions.md) |

**Compaction / new session / memory loss:** Agents re-open the [workflow index](../agent/Modular_Docs_Workflow.md), then the matching router module (read another if the ask needs it). Do not reconstruct procedure from the scaffold or from chat memory. Humans stay in `help/` — you do not need the playbooks.

---

## Reviewing Product vision *(the whole, not the map)*

The agent always drafts `docs/Product-Vision.md` (lightweight to start under **balanced** / **build-first** / **post-release**; deeper when identity is fuzzy, there are multiple stems, or you ask to *lock product shape*). Under **prevent**, you confirm **one product**:

1. **What this product is / is NOT** — category and whole-product identity (on **post-release** apps, include **system-of-record boundaries**: what this app owns vs. mirrors or hands off). Not each feature’s is-not.
2. **End-state picture** — when it is whole, what is it? One sitting, one product feel (on **post-release** apps, include **active architectural trajectory** — *moving from → to* — and any **deprecated/sunset surfaces** so agents do not copy legacy survivals backward). A feature list is the wrong confirm.
3. **How the map fits** — each stem’s one-line role in that whole. Do not invent stems to fill the table.

Empty Assumptions is correct when obvious defaults were locked. **`build-first` / `post-release`:** the file is destination-only until you *lock product shape* - it does not block spec work.

A confirmed vision is the target the feature Understandings must fit. Procedure: [`skills/adt-product-vision/SKILL.md`](../agent/skills/adt-product-vision/SKILL.md).

---

## Reviewing Understanding *(shape, not the spec)*

The agent drafts this file. You confirm **general feature shape**:

1. **What this is** — category, metaphor, “feels like,” ownership, product-defining surface.
2. **What this is NOT** — wrong category / wrong architecture identity. Not a backlog of “not built yet.”
3. **Relationship** — extends / wraps / reuses vs greenfield.
4. **Assumptions** — **real forks only.** Empty is correct when obvious defaults were locked in is / is not. Examples in `docs/reference/` are not the target unless you clearly set them as the target. A category enabler (prices; a sibling the product cannot be true without) is locked into **is** even when you did not say it ([`skills/adt-understanding/SKILL.md`](../agent/skills/adt-understanding/SKILL.md) §4). You may be **offered** an Assumptions clean-out pass (same section).

You are **not** signing off flows, API tables, or acceptance. Missing spec detail here is normal.

When shape looks right, set **Status** to `confirmed` (or tell the agent to). If the docs describe the wrong *kind of thing*, say so - the agent revises the Understanding.

Worked examples (too thin / right size / mini-spec, good vs bad is-not, lock vs invented assumption): [`skills/adt-understanding/SKILL.md`](../agent/skills/adt-understanding/SKILL.md) §4.

---

## Baseline specs vs. feature specs

- **Feature spec** ([`Feature_Spec_Template.md`](../Feature_Spec_Template.md)) = contract for net-new or active-build capabilities (`Architecture`, `Behavior`, `Acceptance`, `Decisions`, `Visual references`), paired with `-Understanding.md` when the profile requires shape confirmation.
- **Baseline spec** ([`Baseline_Spec_Template.md`](../Baseline_Spec_Template.md), same `docs/features/FeatureName.md` or `docs/_shared/ComponentName.md` path) = non-code domain contract for **existing shipped stems** under **`post-release`** (no `-Understanding.md`, no `- [ ] Acceptance` build checklists; lazy `Spec: — *(baseline when touched)*` allowed on `Master_Index.md` until touched).
- **Anti-code-parroting:** Link primary entry points (`controllers/`, `handlers/`, `jobs/`) instead of restating class, method, route, or schema signatures that code already expresses.
- **What belongs inside:** Business **whys** (`Domain Rules & Why`), **Invariants & Load-Bearing Quirks** an agent must not "clean up" (timing, ordering, triggers), **Cross-Cutting Couplings & Side Effects**, optional **Frozen / Legacy Compatibility ("Tombstones")** (retained strictly for historical data/rendering — never copy or extend), **Decisions**, and **Blast Radius & Non-Obvious Verification** (external readers, shared test state, linked runbooks).
- **Why-Check & Reconcile:** [`adt-baseline`](../agent/skills/adt-baseline/SKILL.md) asks at most **5** targeted **Why-Check** questions (zero when ADRs/comments already explain the rule) where code shows *what* happens without *why*. [`adt-reconcile`](../agent/skills/adt-reconcile/SKILL.md) audits baseline invariants and couplings against code on disk after refactors or releases and stamps `Last reconciled with code` (flagging suspected regressions rather than silently overwriting invariants).
- **Decisions** on either spec (or `docs/decisions/` if cross-cutting) = why we chose X, so a later session cannot silently undo it.

Day-to-day asks: [`USAGE.md`](USAGE.md). First install: [`SETUP.md`](SETUP.md).
