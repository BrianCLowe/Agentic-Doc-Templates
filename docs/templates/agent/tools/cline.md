# Tool install — Cline *(thin)*

> **Status key:** `cline`  
> Open only when installing or refreshing Cline for this project.  
> Docs: [Rules](https://docs.cline.bot/customization/cline-rules)

## Modular rule

| | |
|--|--|
| **Source** | Rule body from `docs/templates/agent/Modular_Documentation_Rule.mdc` (strip Cursor frontmatter; optional `paths` frontmatter for conditional rules) |
| **Install to** | `.clinerules/modular-documentation.md` *(primary — current Cline docs)* |
| **Notes** | Cline also auto-detects `AGENTS.md` and some other tools’ rule files. Prefer `.clinerules/` for pack-owned installs. |

## Optional — Template update check

If enabled: `.clinerules/template-update-check.md`.

## Optional — Doc roles

No first-class Cline agents folder in this pack. Follow role playbooks in-session. Consider [`agents-md.md`](agents-md.md) for a shared baseline.

## Skills

No skills loader. Route skill asks through the `AGENTS.md` skills table ([`agents-md.md`](agents-md.md), 9 consumer `adt-*` rows) or open `docs/templates/agent/skills/<name>/SKILL.md` directly.

## Verify

- `modular-documentation.md` exists under `.clinerules/`
- Visible/toggled in Cline’s Rules panel

## For humans

Conditional rules use YAML `paths:` frontmatter (see Cline docs). Global personal rules live under the OS Documents `Cline/Rules` folder — not used by this pack.
