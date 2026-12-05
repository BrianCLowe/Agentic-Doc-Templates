# Template pack — do not edit

This folder is **pack-owned**. Template sync **replaces it in full**. Edits here vanish — put custom project behavior or pack tweaks in your own harness rule (always-on) or Agent Skill (on-demand) instead of editing `docs/templates/` or pack-managed `adt-*` copies.

Change the pack **upstream** ([Agentic-Doc-Templates](https://github.com/BrianCLowe/Agentic-Doc-Templates)), then ask to sync. **Project-owned** docs live beside this folder (`Master_Index.md`, `features/`, `_shared/`, `Human-TODO.md`, `ADT-settings.yaml`, …).

| Inside `docs/templates/` | What it is |
|--------------------------|------------|
| `*_Template.md` | Fill-in scaffolds copied into `docs/` by your agent |
| [`help/`](help/) | Human guides — [SETUP](help/SETUP.md), [USAGE](help/USAGE.md), [SCAFFOLDS](help/SCAFFOLDS.md) |
| `agent/` | Rules, on-demand [skills](agent/skills/README.md), and [workflow modules](agent/workflow/README.md) for your coding agent (you don't need to edit or read these manually) |
| [`VERSION`](VERSION) + [`CHANGELOG.md`](CHANGELOG.md) | Used automatically when you ask *"Update ADT"* ([sync skill](agent/skills/adt-template-sync/SKILL.md)) |
