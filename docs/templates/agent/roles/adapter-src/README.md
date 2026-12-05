# Role adapter source

> **Maintainers only.** Cursor, Grok, and Copilot adapters under `../cursor/`, `../grok/`, and `../copilot/` are **generated**. Edit here, then regenerate — do not hand-edit the harness copies.

## Layout

| Path | Role |
|------|------|
| [`manifest.json`](manifest.json) | Role list, descriptions, per-harness frontmatter, optional grok-only hard-rule extras |
| [`bodies/*.md`](bodies/) | Shared adapter body (intro + Hard rules) for all harnesses |

## Regenerate

Ask your agent (or follow yourself):

> Regenerate role adapters using `docs/templates/agent/skills/adt-generate-role-adapters/SKILL.md`.

**No Python in the pack.** Upstream maintenance may use a root `scripts/` helper; consumers never need it.

## Rules

- Hard rules stay short. Full procedure lives in `../../skills/` and `../../workflow/`.
- De-confirm / additive-vs-shape and lock-gate / real-fork Assumptions: **one pointer** to `../../skills/adt-understanding/SKILL.md` §4 — do not restate the gate prose here.
- Never add a `docs-bootstrap` adapter (parent-only). Bootstrap installs doc-roles — a bootstrap adapter cannot exist until after the job it was meant to do.
