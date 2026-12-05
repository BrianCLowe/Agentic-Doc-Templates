---
name: adt-template-sync
description: Refresh the ADT pack and catch live docs up. Use when the user says update or sync the doc templates, update the doc templates, update ADT, or sync ADT. If the user is only saying yes to cleaning leftover feature TODOs and is not asking to sync, open docs/templates/agent/skills/adt-template-sync/TEMPLATE_SYNC_B.md at B0.6 Cleanout and stop. Do not open Step A.
---

**Cleanout only.** If the user is only saying yes to cleaning leftover feature TODOs and is not asking to sync, open `docs/templates/agent/skills/adt-template-sync/TEMPLATE_SYNC_B.md` at **B0.6 Cleanout** and stop. Do not open Step A. `auto` and `auto-all` are not a yes. Cleanout builds the **B0.6 list** first (paths only), then deletes those paths.

> Use when the user asks to sync, migrate, or **update the doc templates**. Typical ask: *"Update the doc templates from Agentic Doc Templates and sync our live docs."*

**On a sync, do not read Step B here** — it lives in a separate file so you do not load live-doc procedure before the pack overwrite. The cleanout-only path above is the exception: open B at **B0.6 Cleanout** only.

| Order | Open only | What |
|-------|-----------|------|
| 1 | `docs/templates/agent/skills/adt-template-sync/TEMPLATE_SYNC_A.md` | Download / replace `docs/templates/` |
| 2 | `docs/templates/agent/skills/adt-template-sync/TEMPLATE_SYNC_B.md` | **After** A finishes (or pack already refreshed) — changelog-gated live updates |

**On a sync, stop after opening A.** Follow A to the end; A tells you when to open `docs/templates/agent/skills/adt-template-sync/TEMPLATE_SYNC_B.md` from disk. Never open B for context before A completes, and never open any copy of `TEMPLATE_SYNC_B.md` under `.agents/skills/`, `.cursor/skills/`, `.claude/skills/`, `.github/skills/`, or `.grok/skills/` (installed skills stay pre-overwrite until Step B refreshes rules and skills). The cleanout-only path above does not open A.
