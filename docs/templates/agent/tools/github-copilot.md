# Tool install — GitHub Copilot (VS Code Chat, Agents window, CLI)

> **Status key:** `github-copilot`  
> Open only when installing or refreshing Copilot for this project.  
> Docs: [Custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions) · [Custom agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents) · [CLI custom agents](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-custom-agents) · [Agents window](https://code.visualstudio.com/docs/copilot/agents/agents-window)

## Modular rule

| | |
|--|--|
| **Source** | `docs/templates/agent/Modular_Documentation_Rule.instructions.md` |
| **Install to** | `.github/instructions/modular-documentation.instructions.md` *(preferred)* **or** append a labeled section to `.github/copilot-instructions.md` |
| **Notes** | Applies to Chat / Agent mode, not inline autocomplete. Ask before overwriting. Enable `.github/instructions` in workspace settings if needed (`chat.instructionsFilesLocations`). |

## Optional — Template update check

Only if `optional_rules.template-update-check.status` is `enabled`.

| | |
|--|--|
| **Source** | `docs/templates/agent/Template_Update_Check_Rule.instructions.md` |
| **Install to** | `.github/instructions/template-update-check.instructions.md` or labeled section in `copilot-instructions.md` |

## Optional — Doc roles

Only if `optional_rules.doc-roles.status` is `enabled`. Copilot custom agents (CLI, Agents window, Chat dropdown): [CLI custom agents](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli) → `.github/agents/*.agent.md`.

Copilot does **not** load `.cursor/agents/` / `.grok/agents/` as named subagents. Install the Copilot adapters into `.github/agents/` so the Agents window and `copilot` CLI can see them.

| | |
|--|--|
| **Adapter source** | `docs/templates/agent/roles/copilot/*.agent.md` *(generated from [`../roles/adapter-src/`](../roles/adapter-src/README.md) — do not hand-edit; do not copy `roles/cursor/` here)* |
| **Install to** | `.github/agents/` (same filenames, including the `.agent.md` suffix) |
| **Parent delegates** | If `.github/agents/<name>.agent.md` exists → delegate that custom agent with a self-contained prompt (CLI `/agent` or inference; Agents window / Chat dropdown). Else role playbook fallback |
| **Do not** | Install under `.cursor/agents/`; copy Cursor `model: inherit` adapters into `.github/agents/`; use user-global `~/.copilot/agents/` as the pack target |

Files: `understanding-author.agent.md`, `doc-graduate.agent.md`, `baseline-author.agent.md`, `doc-reconcile.agent.md`, `docs-template-sync.agent.md`.

**Do not** install a `docs-bootstrap` adapter - bootstrap runs in the **parent** session (`BOOTSTRAP.md`).

## Skills

Copy each **consumer runtime** pack skill folder `docs/templates/agent/skills/<name>/` (the 9 folders under *Consumer runtime skills* in `docs/templates/agent/skills/README.md`, with all their files — **excluding** one-time `adt-bootstrap` and pack-maintainer `adt-generate-role-adapters`) to `.github/skills/<name>/` byte-identical. On refresh, replace pack-owned folders, remove `.github/skills/adt-bootstrap/` and `.github/skills/adt-generate-role-adapters/` if present from an older install, and leave every non-pack folder under `.github/skills` alone. Do not put doc-role adapters there.

The update skill runs as `/adt-template-sync`; Copilot reads `name` and `description` from SKILL.md.

## Verify

- Modular instructions exist under `.github/instructions/` or `copilot-instructions.md`
- Optional: `/init` then confirm modular docs section present
- If doc-roles enabled: five files under `.github/agents/` (`understanding-author.agent.md`, `doc-graduate.agent.md`, `baseline-author.agent.md`, `doc-reconcile.agent.md`, `docs-template-sync.agent.md`). No `docs-bootstrap` adapter
- Custom agents appear in Chat **Configure Custom Agents** / CLI `/agent` (custom list) / Agents window Customizations
- All 9 consumer `adt-*` folders under `.github/skills`, each with `SKILL.md` (no `adt-bootstrap` or `adt-generate-role-adapters`).


## For humans

Chat view and the Agents window share `.github/agents/` and `.github/instructions/`, but **not** the same chat history (Agents window / CLI are Agent Host sessions). When you open a subfolder of a larger project, turn on the VS Code setting that loads customizations from parent folders. Docs: [VS Code custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions) / [Agents window](https://code.visualstudio.com/docs/copilot/agents/agents-window).

**Established / `post-release` repos with heavy existing `copilot-instructions.md`:** keep `applyTo: "**"` on `.github/instructions/modular-documentation.instructions.md` by default so agents do not miss load-bearing invariants or tombstones on domain edits. Teams wanting zero prompt cost on unrelated quick fixes may optionally omit or narrow `applyTo:` so Copilot attaches the instruction by `description:` / path match (mark `customized: true` in `docs/ADT-settings.yaml` so sync preserves it).

## Do not

- Expect Copilot to load `.cursor/agents/` as subagents
- Paste role playbook bodies into always-on Copilot instructions
- Skip offering doc-roles because an older pack said Install was None — this tool now has an agents-folder install
