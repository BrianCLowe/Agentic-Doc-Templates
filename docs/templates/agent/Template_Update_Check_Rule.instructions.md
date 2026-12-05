---
name: Template Update Check
description: Optional check for Agentic Doc Templates pack updates
applyTo: "**"
---

# Template Update Check (optional)

If `docs/ADT-settings.yaml` does not exist or `optional_rules.template-update-check.status` is not `enabled`, ignore this entire rule.

**When to act** *(once per session start, or when asked)*:
1. Read `docs/ADT-settings.yaml` (`upstream:`) and resolve `check_mode` (default **`always`** if unset):
   - **`always`** or **unset** (no check interval) → follow `docs/templates/agent/skills/adt-template-update-check/SKILL.md` (fetch upstream `VERSION`; report only if newer — stay silent when current unless the user asked). At most once per session unless asked again. Do **not** write `docs/ADT-settings.yaml` or set `last_checked`, `update_available`, or `upstream_pack_version`. The next session runs this check again.
   - **`interval`** → if `last_checked` is still within `check_interval_days` (default 7) and the user did not ask, stop. Otherwise follow `docs/templates/agent/skills/adt-template-update-check/SKILL.md` (writes `last_checked`; stay silent when current unless the user asked).
2. Never auto-sync or download the full template ZIP for a version check — run `docs/templates/agent/skills/adt-template-sync/SKILL.md` only if the user asks to update.
