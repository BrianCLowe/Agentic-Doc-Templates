# Tool install playbooks

Procedures that run on demand are skills: [`skills/README.md`](../skills/README.md).

> **Machine-oriented.** Bootstrap / [`adt-rule-install`](../skills/adt-rule-install/SKILL.md) / template sync open **only** the tool files for tools in `docs/ADT-settings.yaml` (or the one tool the user just named). Do not open every file here.

Each file is an **install/sync adapter**: where the modular rule goes, optional update-check path, optional doc-roles format, `skills/` install (or `AGENTS.md` `## Skills` table), conflicts, verify. It does **not** restate Understanding / Workflow procedure.

## Index *(status key → file)*

| Status key | File | Ships |
|------------|------|-------|
| `antigravity` | [`antigravity.md`](antigravity.md) | yes |
| `cursor` | [`cursor.md`](cursor.md) | yes |
| `grok-build` | [`grok-build.md`](grok-build.md) | yes |
| `claude-code` | [`claude-code.md`](claude-code.md) | yes |
| `github-copilot` | [`github-copilot.md`](github-copilot.md) | yes |
| `agents-md` | [`agents-md.md`](agents-md.md) | yes |
| `openclaw` | [`openclaw.md`](openclaw.md) | yes |
| `continue` | [`continue.md`](continue.md) | thin |
| `cline` | [`cline.md`](cline.md) | thin |

Human overview (TOC): [`../../help/USING_WITH_AGENTS.md`](../../help/USING_WITH_AGENTS.md).

Shared sources (do not duplicate into tool files):

- Modular rule bodies: [`../Modular_Documentation_Rule.mdc`](../Modular_Documentation_Rule.mdc), [`../Modular_Documentation_Rule.instructions.md`](../Modular_Documentation_Rule.instructions.md)
- Skills: [`../skills/`](../skills/README.md) (9 consumer runtime `adt-*` folders installed; 11 total in pack)
- Role playbooks: [`../roles/`](../roles/README.md)
- Role adapters: [`../roles/cursor/`](../roles/cursor/), [`../roles/grok/`](../roles/grok/), [`../roles/copilot/`](../roles/copilot/)

## Dispatcher rules

1. Read `docs/ADT-settings.yaml` (migrate legacy status files first if needed — TEMPLATE_SYNC_B B0.1).
2. For each tool to install or refresh, open `tools/<key>.md` and execute that file.
