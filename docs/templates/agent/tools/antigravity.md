# Tool install — Google Antigravity

> **Status key:** `antigravity`  
> Open only when installing or refreshing Google Antigravity (App, IDE, CLI, or extensions) for this project.  
> Docs: [Rules](https://antigravity.google/docs/rules/) · [Skills](https://antigravity.google/docs/migration/workflows-to-skills/) · [Custom subagents](https://antigravity.google/docs/subagents/)

## Modular rule

| | |
|--|--|
| **Source** | Rule body from `docs/templates/agent/Modular_Documentation_Rule.mdc` (**strip** Cursor `alwaysApply: true` YAML frontmatter) |
| **Install to** | `.agents/rules/modular-documentation.md` *(preferred)* **or** root `AGENTS.md` section `## Documentation workflow` |
| **Frontmatter** *(required for `.agents/rules/*.md`)* | Add YAML frontmatter with `trigger: always_on` and `description:` (see below). Plain `AGENTS.md` / `GEMINI.md` needs no frontmatter and is always on. |
| **Notes** | `.agents/rules/` is flat (immediate `*.md` children only). Missing frontmatter or an unrecognized `trigger:` value causes Antigravity to silently discard the rule. If `agents-md` already installed `## Documentation workflow` in `AGENTS.md`, do not duplicate it. |

Required frontmatter for `.agents/rules/modular-documentation.md`:

```yaml
---
trigger: always_on
description: Lean modular documentation workflow — read Master_Index first, follow Modular_Docs_Workflow for procedure
---
```

## Optional — Template update check

Only if `optional_rules.template-update-check.status` is `enabled` in `docs/ADT-settings.yaml`. Requires an `upstream:` block in that file. A session check with no interval does not write it.

| | |
|--|--|
| **Source** | Rule body from `docs/templates/agent/Template_Update_Check_Rule.mdc` (strip Cursor frontmatter) |
| **Install to** | `.agents/rules/template-update-check.md` with `trigger: always_on` + `description:` frontmatter, or section `## Template update check` in `AGENTS.md` |

## Optional — Doc roles

Only if `optional_rules.doc-roles.status` is `enabled`. Antigravity workspace custom subagents live under `.agents/agents/`.

| | |
|--|--|
| **Adapter source** | `docs/templates/agent/roles/cursor/*.md` (`understanding-author.md`, `doc-graduate.md`, `baseline-author.md`, `doc-reconcile.md`, `docs-template-sync.md`) |
| **Install to** | `.agents/agents/` (same filenames) |
| **Frontmatter transform** | Keep `name`, `description`, and `model: inherit`; add `subagent: true`, `mainAgent: false`, and an explicit `tools:` list (below). **Never omit `tools:`** — Antigravity defaults omitted `tools:` to read-only, which blocks doc edits and template sync. Use only exact verified tool names (unmapped names can hang subagents). |
| **Parent delegates** | If `.agents/agents/<name>.md` exists → delegate via `invoke_subagent` with a self-contained prompt; else follow the matching skill in-session |

Required `tools:` frontmatter for `.agents/agents/*.md`:

- **Doc roles** (`understanding-author.md`, `doc-graduate.md`, `baseline-author.md`, `doc-reconcile.md`):

```yaml
subagent: true
mainAgent: false
tools:
  - read_file
  - edit_file
  - write_file
  - send_message
```

- **Template sync** (`docs-template-sync.md` — needs shell tools for Step A ZIP/copy refresh):

```yaml
subagent: true
mainAgent: false
tools:
  - read_file
  - edit_file
  - write_file
  - run_command
  - manage_task
  - send_message
```

**Do not** install a `docs-bootstrap` adapter — bootstrap runs in the **parent** session (`docs/templates/agent/skills/adt-bootstrap/SKILL.md`).

## Skills

Copy each **consumer runtime** pack skill folder `docs/templates/agent/skills/<name>/` (the 9 folders under *Consumer runtime skills* in `docs/templates/agent/skills/README.md`, with all their files — **excluding** one-time `adt-bootstrap` and pack-maintainer `adt-generate-role-adapters`) to `.agents/skills/<name>/` byte-identical. On refresh, replace pack-owned folders, remove `.agents/skills/adt-bootstrap/` and `.agents/skills/adt-generate-role-adapters/` if present from an older install, and leave every non-pack folder under `.agents/skills/` alone. Antigravity loads skills automatically on task match and exposes them as `/<name>` slash commands (for example `/adt-template-sync`). Do not put doc-role adapters there, and do not install into deprecated `.agents/workflows/`.

## Verify

- `.agents/rules/modular-documentation.md` exists with `trigger: always_on` frontmatter (or `AGENTS.md` has `## Documentation workflow`)
- All 9 consumer `adt-*` folders under `.agents/skills/`, each with `SKILL.md` (no `adt-bootstrap` or `adt-generate-role-adapters`)
- If doc-roles enabled: five files under `.agents/agents/` (`understanding-author.md`, `doc-graduate.md`, `baseline-author.md`, `doc-reconcile.md`, `docs-template-sync.md`) with `subagent: true`, `mainAgent: false`, and explicit `tools:` (including `run_command` and `manage_task` on `docs-template-sync.md`). No `docs-bootstrap` adapter

## For humans

Inspect loaded workspace rules and skills in the Antigravity App under **Customizations → Installed** (or in the CLI via `/agents`). Cross-tool baseline: consider [`agents-md.md`](agents-md.md).

**Established / `post-release` repos with heavy existing instructions:** keep `trigger: always_on` by default so agents do not miss load-bearing invariants or tombstones on domain edits. Teams wanting zero prompt cost on unrelated quick fixes may optionally switch `.agents/rules/modular-documentation.md` to `trigger: model_decision` (mark `customized: true` in `docs/ADT-settings.yaml` so sync preserves it).

## Do not

- Leave Cursor `alwaysApply: true` frontmatter in `.agents/rules/*.md` (Antigravity ignores files without `trigger:`)
- Omit `tools:` from `.agents/agents/*.md` (defaults to read-only) or invent unverified tool names
- Install pack skills into deprecated `.agents/workflows/`
- Paste full skill or role bodies into always-on `AGENTS.md` / `GEMINI.md`
- Copy Grok-only frontmatter from `roles/grok/` into `.agents/agents/`
