---
name: adt-doc-graduate
description: Graduate a confirmed Understanding into the durable spec. Use when the user says graduate a confirmed Understanding to a spec.
---

> **Workflow module — source of truth** for Understanding → Spec graduation (§2). Open from `docs/templates/agent/Modular_Docs_Workflow.md` after shape is confirmed, or when the user asks to graduate an Understanding into the durable spec. Rules and roles summarize; **this file wins on conflict**.

# Understanding → Spec graduation

## 2. Understanding → Spec graduation

**Source of truth:** This module (§2) is the canonical graduation procedure. Feature shape, lock gate, and de-confirm rules live in `docs/templates/agent/skills/adt-understanding/SKILL.md` (§4). Rules and roles summarize; live scaffolds are fill-in blanks. **This file wins on conflict.** Applies fully under **`prevent`**, and for any stem that **has** an Understanding under other profiles. Under **`build-first`** (no Understanding), grow the **spec** directly as contract home — skip step 1 and the Understanding half of step 3.

| File | Role | When to update |
|------|------|----------------|
| `-Understanding.md` | **Feature shape / guardrails** — is / is not, Assumptions; user confirms **shape** (not the full contract) | When the profile requires it, or user locks shape / identity is ambiguous |
| `.md` spec (feature or `_shared/`) | **Durable contract** — architecture, API, decisions, stable behavior, Acceptance, Visual references | After shape confirm (if Understanding exists); as you implement under `build-first`; when code and docs must match |

**Workflow *(when Understanding is in play)*:**

1. Agent drafts `-Understanding.md` → user confirms **shape** (`confirmed`) — is / is not + any remaining **real-fork** Assumptions (empty is fine). **Not** a full spec sign-off. Lock obvious defaults; do not invent quizzes (lock gate in `docs/templates/agent/skills/adt-understanding/SKILL.md` §4).
2. Agent **graduates** durable contract into the spec: overview, architecture/contract, Behavior, **Acceptance**, **Visual references**, **Decisions**, dependencies, maturity (shared). Synthesize from Understanding **plus** conversation / decisions — do **not** only copy thin Understanding. A short Understanding is **not** permission to write a short spec. Do **not** omit confirmed Behavior / Acceptance / Visuals to "keep the pack lean" — lean is Understanding shape + no padding, not dropping contract callers need. For Acceptance, prefer a short list of coarse, observable outcomes stating who can observe the contract, not a padded checklist. For each **category enabler**: keep the lock in Understanding, add a Dependencies **Enabler** row on the spec, and add one Acceptance clause that is false when that input is missing.
3. After graduation, Understanding keeps only shape sections (`docs/templates/agent/skills/adt-understanding/SKILL.md` §4). Spec = contract truth. **In-scope spec surfaces** (kit leftovers on this stem) stay on **this stem’s spec** — a complete overview is **not** permission to omit them, and is **not** a reason to add empty map rows (`docs/templates/agent/workflow/naming-layout.md` §0 inventory).
4. If implementation diverges, update the spec **or** set Understanding to `superseded` and revise (`docs/templates/agent/skills/adt-understanding/SKILL.md` §4) — do not leave both stale.

**Workflow *(build-first / no Understanding on stem)*:** Keep a thin-but-real spec; capture lasting preferences on the spec **Decisions** table same turn (`docs/templates/agent/workflow/decisions.md` §10). Offer *lock shape* (Understanding) when identity fights start.

**Templates & related modules:** `docs/templates/Feature_Spec_Template.md` · `docs/templates/Feature_Understanding_Template.md` · `docs/templates/agent/workflow/decisions.md` · `docs/templates/Decision_Template.md` (when cross-cutting). No implementation.

---

## When to invoke

- User confirmed Understanding (or approved a plan that references it) and asks to graduate / update the spec
- User says: *Doc graduate*, *graduate Understanding to spec*
- **Not** under pure **build-first** with no Understanding — grow the spec during implement instead; only run this skill if an Understanding exists

## Inputs

1. `docs/Master_Index.md` Sections 1–3 (as needed for paths)
2. The confirmed `-Understanding.md`
3. The matching spec (`.md` without `-Understanding`)
4. `docs/templates/Feature_Spec_Template.md` only if the live spec is still a stub

## Steps

1. Verify Understanding status is **`confirmed`**. If still `draft` / `reviewed`, **stop** — do not graduate; point at `docs/templates/agent/skills/adt-understanding/SKILL.md` or ask for explicit confirm.
2. Populate the spec as **contract home** per §2 above and `docs/templates/Feature_Spec_Template.md` (overview, architecture, Behavior, Acceptance, Visual references, Decisions, dependencies, shared Maturity). Synthesize Understanding **plus** conversation / decisions — do not only copy thin Understanding; do not compress to match Understanding’s length. Move any leftover How-it-should-work / Done when / screenshot tables off Understanding into the spec. Acceptance lists coarse, observable outcomes stating who can observe the contract. A category enabler named in Understanding gets a Dependencies **Enabler** row and one Acceptance clause that is false when that input is missing. Keep in-scope kit leftovers on this stem’s spec.
3. Leave shape-only sections on Understanding. Do not delete the Understanding file.
4. Record lasting tradeoffs in the spec Decisions table, or `docs/decisions/` only if the user asked for a cross-cutting note (`docs/templates/agent/workflow/decisions.md` / `docs/templates/Decision_Template.md`).
5. Update Document Map maturity/links only if shared maturity changed.
6. Summarize what landed in the spec (especially anything never in Understanding). **Stop.**

## Stop when

- Spec holds a usable durable contract (not a stub that merely restates thin Understanding)

## Do not

- Graduate while Understanding is `draft` (unless the user explicitly waives and orders graduation — note that in the spec)
- Copy only Understanding into the spec and stop
- Thin Architecture / Behavior to “keep docs lean” when confirmed product rules or APIs exist
- Rewrite unrelated features; invent architecture/behavior the user never confirmed
- Re-draft Understanding unless the user corrected identity during this pass (then set Understanding back to `draft` and stop — do not graduate)
