# Using These Templates With AI Coding Agents

The modular documentation **workflow is tool-agnostic**. What differs is **where each harness expects instructions**.

**Agents:** Install via [`../agent/skills/adt-rule-install/SKILL.md`](../agent/skills/adt-rule-install/SKILL.md) — ask which tools, record `docs/ADT-settings.yaml`, then open [`../agent/tools/<key>.md`](../agent/tools/README.md) for each confirmed tool.

**Humans:** Use the table below. Detailed install/verify steps live in the tool playbooks (single source of truth — do not duplicate long essays here).

## Tool index

| Tool | Status key | Agent install playbook | Rule & skills land in |
|------|------------|------------------------|-----------------------|
| [Antigravity](https://antigravity.google) | `antigravity` | [`../agent/tools/antigravity.md`](../agent/tools/antigravity.md) | `.agents/rules/` or `AGENTS.md` · skills → `.agents/skills/` · roles → `.agents/agents/` |
| [Cursor](https://cursor.com) | `cursor` | [`../agent/tools/cursor.md`](../agent/tools/cursor.md) | `.cursor/rules/` · skills → `.cursor/skills/` · roles → `.cursor/agents/` |
| [Grok Build](https://docs.x.ai/build/overview) | `grok-build` | [`../agent/tools/grok-build.md`](../agent/tools/grok-build.md) | `AGENTS.md` / `.grok/rules/` · skills → `.grok/skills/` · roles → `.grok/agents/` |
| [GitHub Copilot](https://github.com/features/copilot) | `github-copilot` | [`../agent/tools/github-copilot.md`](../agent/tools/github-copilot.md) | `.github/instructions/` · skills → `.github/skills/` · roles → `.github/agents/` |
| [Claude Code](https://code.claude.com) | `claude-code` | [`../agent/tools/claude-code.md`](../agent/tools/claude-code.md) | `.claude/rules/` or `CLAUDE.md` · skills → `.claude/skills/` |
| Cross-tool [`AGENTS.md`](https://agents.md/) | `agents-md` | [`../agent/tools/agents-md.md`](../agent/tools/agents-md.md) | root `AGENTS.md` (incl. `## Skills` table) |
| [OpenClaw](https://docs.openclaw.ai/concepts/agent-workspace) | `openclaw` | [`../agent/tools/openclaw.md`](../agent/tools/openclaw.md) | workspace `AGENTS.md` (incl. `## Skills` table; prefer project as workspace) |
| [Continue](https://continue.dev) | `continue` | [`../agent/tools/continue.md`](../agent/tools/continue.md) | `.continue/rules/` (skills via `AGENTS.md` `## Skills` or direct) |
| [Cline](https://cline.bot) | `cline` | [`../agent/tools/cline.md`](../agent/tools/cline.md) | `.clinerules/` (skills via `AGENTS.md` `## Skills` or direct) |

**No-project brainstorms:** export chat threads to markdown -> `docs/reference/` (do not attach a chat-only AGENT.md - that path is paused). See [`IDEA_CAPTURE_TIPS.md`](IDEA_CAPTURE_TIPS.md#recommended-export-idea-chats-into-docsreference).

**Recommended:** `agents-md` (shared baseline) **plus** the tool-specific playbook for your daily harness.

The modular rule guards itself: *"If `docs/Master_Index.md` does not exist, ignore this entire rule."*

**Core install:** the modular documentation rule and the 11 `adt-*` skills. The harness owns how code is written and checked.

## Optional extras

| Extra | What | Where |
|-------|------|--------|
| **Project prefs (batch)** | Docs profile, update-check, doc-roles, sync mode - **one** bootstrap ask. Standing is set only when the user states an override | Bootstrap **Step 3p** / live keys in [`docs/ADT-settings.yaml`](../agent/ADT-settings.example.yaml) |
| **Docs profile** | First-class choice: `build-first` (typed APIs / CRUD), `prevent` (editors / games / multi-surface; default if unset), `balanced` (Understanding when identity fuzzy), `post-release` (established / live apps: lazy baseline specs for shipped stems, `balanced` for net-new) | Workflow [§0.1](../agent/skills/adt-docs-profile/SKILL.md#01-docs-profile-ceremony-modes) · `docs_profile` |
| **Product vision** | Whole-product end-state picture. **Always create** (lightweight to start on `balanced` / `build-first` / `post-release`; deepen when identity is fuzzy, there are multiple stems, or you ask to *lock product shape*). **`build-first` / `post-release`:** not a gate until *lock product shape*. Confirmed vision: features must not fight it | [`Product_Vision_Template.md`](../Product_Vision_Template.md) / [Section 4.5](../agent/skills/adt-product-vision/SKILL.md#45-product-vision) |
| **Standing instructions** | Durable **ADT playbook overrides** when no first-class key exists. Lookout-capture only when they change how a pack playbook runs — **not** a notes pad | Workflow [§0.2](../agent/skills/adt-docs-profile/SKILL.md#02-standing-workflow-instructions-user-workflow-not-pack-enums) · `standing.instructions` |
| Template update check | Upstream `VERSION` ping — default every session, no settings write; interval optional (then `last_checked`) | Step 3p · [`skills/adt-template-update-check/SKILL.md`](../agent/skills/adt-template-update-check/SKILL.md) |
| Doc roles | Understanding author, doc graduate, baseline author, doc reconcile, template sync | Step 3p · [`../agent/roles/README.md`](../agent/roles/README.md) — Antigravity → `.agents/agents/`; Cursor → `.cursor/agents/`; Grok Build → `.grok/agents/`; Copilot → `.github/agents/` |
| Sync mode | `auto` applies tagged docs updates; `auto-all` also enables unset pack optionals; `choose` asks once per tagged pass | Step 3p - `sync.mode` |

Parent agents delegate a doc role when an ask matches. Role playbooks stay under `skills/` (with redirects in `roles/*.md`) - never paste them into always-on rules. Settings live in **`docs/ADT-settings.yaml`** (docs profile, **standing.instructions**, tools, optionals, sync mode, upstream stamps).

## Antigravity note

Files in `.agents/rules/*.md` require YAML frontmatter with `trigger: always_on` (Antigravity ignores Cursor's `alwaysApply: true`). Skills install to `.agents/skills/<name>/` and work as `/adt-*` slash commands across App, IDE, and CLI. Details: [`../agent/tools/antigravity.md`](../agent/tools/antigravity.md).

## Cursor conflict note

**Compound Engineering** and **Superpowers** often override the modular rule. Disable them for workspaces that rely on this pack. Details: [`../agent/tools/cursor.md`](../agent/tools/cursor.md).

## Grok Build note

`.cursor/agents/` is **not** a Grok spawn path. Use [`../agent/tools/grok-build.md`](../agent/tools/grok-build.md) so doc roles install under `.grok/agents/`.

## Copilot note

`.cursor/agents/` is **not** a Copilot custom-agent path. Use [`../agent/tools/github-copilot.md`](../agent/tools/github-copilot.md) so doc roles install under `.github/agents/` (`*.agent.md`). Chat, the Agents window, and Copilot CLI share those files; they do **not** share chat history.

## OpenClaw note

OpenClaw loads workspace bootstrap files (especially `AGENTS.md`), not `.cursor/rules/`. Prefer pointing the agent workspace at the **project root**, then install via [`../agent/tools/openclaw.md`](../agent/tools/openclaw.md). Do not confuse OpenClaw’s workspace `TOOLS.md` with project `docs/Tooling.md`.

## What to expect

| Expectation | Reality |
|-------------|---------|
| Agent always reads Master_Index first | Usually, if the rule is loaded - not guaranteed. |
| Preference polish sticks across sessions | Rule captures lasting UI choices into spec **Decisions** same turn (no wrap-up ask needed) |
| Playbook overrides stick | Agents lookout-capture into `standing.instructions` (or first-class keys) same turn — only when they **override an ADT playbook**, not random notes — Workflow §0.2 |
| Same behavior across tools | Similar, not identical |
| Rules affect inline autocomplete | Generally **no** — chat/agent sessions only |

## Updating upstream

Ask: *Update the doc templates from Agentic Doc Templates and sync our live docs.* — [`skills/adt-template-sync/SKILL.md`](../agent/skills/adt-template-sync/SKILL.md).

When the changelog tags `rules`, refresh **only** tools with `status: installed` by re-opening each `tools/<key>.md`. Version-only ping: *Check for template updates.* — [`skills/adt-template-update-check/SKILL.md`](../agent/skills/adt-template-update-check/SKILL.md).
