# [Feature or Shared Component Name]

> Copy under `docs/features/` or `docs/_shared/` (adjust paths). Do not edit this template unless the user asks.

**Last Updated**: [YYYY-MM-DD]  
**Last reconciled with code**: [YYYY-MM-DD]  
**Related Catalog** *(optional)*: [FeatureName-Catalog.md](FeatureName-Catalog.md)

*(Shared components only — omit for features if not useful)*  
**Maturity**: draft | usable | stable  
**Consumers**: [FeatureA.md](../features/FeatureA.md), …

---

**Humans:** Non-code domain contract for an established area (whys, invariants, couplings, tombstones). How to read it: [`help/SCAFFOLDS.md`](../templates/help/SCAFFOLDS.md) · [`help/USAGE.md`](../templates/help/USAGE.md).

**Agents:** Fill-in blanks — do **not** parrot class/method/route/schema signatures (link entry points instead). Procedure & Why-Check: [`skills/adt-baseline/SKILL.md`](../templates/agent/skills/adt-baseline/SKILL.md). Reconcile: [`skills/adt-reconcile/SKILL.md`](../templates/agent/skills/adt-reconcile/SKILL.md). Decisions: [`agent/workflow/decisions.md`](../templates/agent/workflow/decisions.md). Profile: [`skills/adt-docs-profile/SKILL.md`](../templates/agent/skills/adt-docs-profile/SKILL.md) §0.1.

---

## Overview & Entry Points

[1–2 short paragraphs: what business job this area owns.]

- **Owns**: [what this domain/component is responsible for]
- **Does not own**: [explicit non-responsibilities / sibling boundaries]
- **Primary entry points**: [paths to key controllers/handlers/pages/jobs — link, do not restate signatures]

---

## Domain Rules & Why

- **[Rule]** — [Why the business/domain works this way; policy vs. historical constraint]

---

## Invariants & Load-Bearing Quirks

- **[Do not "clean up": ...]** — [Non-obvious timing, trigger, ordering, or data constraint an agent would otherwise refactor away]

---

## Cross-Cutting Couplings & Side Effects

| Boundary / trigger / job | Side effect or external coupling |
|--------------------------|----------------------------------|
| [e.g. State transition / scheduled job / DB trigger] | [Downstream queue, external reader, cache invalidation, or sibling side effect] |

---

## Frozen / Legacy Compatibility ("Tombstones") *(optional — omit if none)*

- **[Legacy path / code]** — [Retained strictly for historical records/rendering; never copy as a pattern or extend for new flows]

---

## Decisions

| Date | Decision | Rationale |
|------|----------|-----------|
| YYYY-MM-DD | [Choice] | [Why — so a later session cannot silently undo it] |

---

## Blast Radius & Non-Obvious Verification

- **Silent break risks**: [external readers, pickup outputs, shared test state]
- **Where verification lives**: [link existing project skill/runbook or note non-obvious check beyond unit tests]
