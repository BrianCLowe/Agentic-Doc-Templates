# Skills

## Consumer runtime skills *(9 — install into `.<tool>/skills/` or `AGENTS.md` `## Skills`)*

| Name | Path | Description |
| --- | --- | --- |
| adt-template-sync | `docs/templates/agent/skills/adt-template-sync/SKILL.md` | Refresh the ADT pack and catch live docs up. Use when the user says update or sync the doc templates, update the doc templates, update ADT, or sync ADT. If the user is only saying yes to cleaning leftover feature TODOs and is not asking to sync, open docs/templates/agent/skills/adt-template-sync/TEMPLATE_SYNC_B.md at B0.6 Cleanout and stop. Do not open Step A. |
| adt-template-update-check | `docs/templates/agent/skills/adt-template-update-check/SKILL.md` | Check whether a newer ADT pack is available. Use when the user says check for template updates or check for ADT updates. |
| adt-rule-install | `docs/templates/agent/skills/adt-rule-install/SKILL.md` | Install or refresh ADT agent rules and skills for the tools this project uses. Use when the user says install agent rules, or install Cursor, Claude, or Grok rules. |
| adt-understanding | `docs/templates/agent/skills/adt-understanding/SKILL.md` | Draft or revise a feature Understanding, capture intent, and apply the lock gate. Use when the user says draft or revise Understanding, new idea, capture intent, correct What this is / is not, or build live docs from docs/reference/. |
| adt-doc-graduate | `docs/templates/agent/skills/adt-doc-graduate/SKILL.md` | Graduate a confirmed Understanding into the durable spec. Use when the user says graduate a confirmed Understanding to a spec. |
| adt-baseline | `docs/templates/agent/skills/adt-baseline/SKILL.md` | Draft or refresh a non-code-parroting baseline spec for an existing shipped stem and run a short Why-Check. Use when the user says baseline X, draft a baseline spec for X, document existing stem X, or when non-trivial domain work touches an unbaselined or partial-seed post-release stem. |
| adt-reconcile | `docs/templates/agent/skills/adt-reconcile/SKILL.md` | Reconcile live specs and baseline invariants against current code and stamp Last reconciled with code. Use when the user says reconcile docs for X, check doc drift, or audit baseline invariants after a release or refactor. |
| adt-product-vision | `docs/templates/agent/skills/adt-product-vision/SKILL.md` | Draft or lock the whole-product end-state picture. Use when the user says lock product shape, draft Product-Vision, or the product vision is missing or fights a feature. |
| adt-docs-profile | `docs/templates/agent/skills/adt-docs-profile/SKILL.md` | Suggest, record, or change the docs profile. Use when docs_profile is unset or the user says set docs profile. |

## Bootstrap & pack-maintainer skills *(2 — open from `docs/templates/agent/skills/` directly; do not install into consumer `.<tool>/skills/` or `AGENTS.md` `## Skills`)*

| Name | Path | Description |
| --- | --- | --- |
| adt-bootstrap | `docs/templates/agent/skills/adt-bootstrap/SKILL.md` | Bootstrap modular docs in a project from the Agentic Doc Templates pack. Use when the user says bootstrap, init modular docs, or Bootstrap the doc templates. Parent session only. |
| adt-generate-role-adapters | `docs/templates/agent/skills/adt-generate-role-adapters/SKILL.md` | Regenerate Cursor, Grok, and Copilot role adapters from adapter-src. Use when the user says regenerate role adapters, or sync cursor or grok agents from adapter-src. |
