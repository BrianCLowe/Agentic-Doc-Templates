# Tool install — Claude Code

> **Status key:** `claude-code`  
> Open only when installing or refreshing Claude Code for this project.  
> Docs: [Memory](https://code.claude.com/docs/en/memory) · [Subagents](https://code.claude.com/docs/en/sub-agents)

## Modular rule

| | |
|--|--|
| **Source** | Rule body from `docs/templates/agent/Modular_Documentation_Rule.mdc` (**strip** Cursor YAML frontmatter) |
| **Install to** | `.claude/rules/modular-documentation.md` *(preferred for modular rules)* **or** section in `./CLAUDE.md` / `./.claude/CLAUDE.md` |
| **Notes** | Ask before merging into an existing `CLAUDE.md`. Keep concise (Claude recommends short instruction files). Claude does **not** auto-load root `AGENTS.md` — if using [`agents-md.md`](agents-md.md), put `@AGENTS.md` in `CLAUDE.md`. |

## Optional — Template update check

Only if `optional_rules.template-update-check.status` is `enabled`.

| | |
|--|--|
| **Source** | Rule body from `docs/templates/agent/Template_Update_Check_Rule.mdc` (no Cursor frontmatter) |
| **Install to** | `.claude/rules/template-update-check.md` or labeled section in `CLAUDE.md` |

## Optional — Doc roles

Only if `optional_rules.doc-roles.status` is `enabled`. Claude project subagents: [Create custom subagents](https://code.claude.com/docs/en/sub-agents) → `.claude/agents/`.

| | |
|--|--|
| **Adapter source** | `docs/templates/agent/roles/cursor/*.md` *(name + description + body; Claude also accepts `model: inherit`)* |
| **Install to** | `.claude/agents/` (same filenames) |
| **Parent delegates** | If `.claude/agents/<name>.md` exists → Task/delegate to that subagent with a self-contained prompt; else role playbook fallback |
| **Note** | User-scope `~/.claude/agents/` is personal — prefer project `.claude/agents/` for this pack |

Copy the five `roles/cursor/*.md` adapters (`understanding-author.md`, `doc-graduate.md`, `baseline-author.md`, `doc-reconcile.md`, `docs-template-sync.md`). **Do not** invent a `docs-bootstrap` adapter - bootstrap is parent-only.

## Skills

Copy each **consumer runtime** pack skill folder `docs/templates/agent/skills/<name>/` (the 9 folders under *Consumer runtime skills* in `docs/templates/agent/skills/README.md`, with all their files — **excluding** one-time `adt-bootstrap` and pack-maintainer `adt-generate-role-adapters`) to `.claude/skills/<name>/` byte-identical. On refresh, replace pack-owned folders, remove `.claude/skills/adt-bootstrap/` and `.claude/skills/adt-generate-role-adapters/` if present from an older install, and leave every non-pack folder under `.claude/skills` alone. Do not put doc-role adapters there.

## Verify

- Modular rule file or `CLAUDE.md` section exists
- Optional: `/memory` shows the modular docs section
- If doc-roles enabled: five files under `.claude/agents/` (`understanding-author.md`, `doc-graduate.md`, `baseline-author.md`, `doc-reconcile.md`, `docs-template-sync.md`). No `docs-bootstrap` adapter
- All 9 consumer `adt-*` folders under `.claude/skills`, each with `SKILL.md` (no `adt-bootstrap` or `adt-generate-role-adapters`).


## For humans

Docs: [Claude Code memory](https://code.claude.com/docs/en/memory). Cross-tool baseline: consider [`agents-md.md`](agents-md.md).

## Do not

- Paste full role playbooks into always-on `CLAUDE.md`
- Use Grok-only frontmatter from `roles/grok/` here
