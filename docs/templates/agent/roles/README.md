# Optional doc roles

Procedures that run on demand are skills: [`skills/README.md`](../skills/README.md). Role playbooks under `roles/*.md` redirect to their matching skill under `../skills/`.

> **Opt-in only.** These roles are **not** always-on and must not compete with the modular documentation rule. Default project work still uses one agent + the modular rule (installed via [`../tools/`](../tools/README.md)).

Thin, playbook-bound roles for documentation moments (intent capture, graduation, baseline specs, drift reconciliation, sync). Each role points at an existing skill — it does **not** restate the workflow.

## Roles

| Role | Skill / file | Job | Stop when |
|------|--------------|-----|-----------|
| **Understanding author** | [`../skills/adt-understanding/SKILL.md`](../skills/adt-understanding/SKILL.md) *(redirect: [`understanding-author.md`](understanding-author.md))* | Capture **feature shape** first (is / is not); draft/revise `-Understanding.md` (required under **prevent**; on demand under build-first via *lock shape*) | Ready for human **shape** review (`draft`) |
| **Doc graduate** | [`../skills/adt-doc-graduate/SKILL.md`](../skills/adt-doc-graduate/SKILL.md) *(redirect: [`doc-graduate.md`](doc-graduate.md))* | Confirmed shape → durable **contract** spec (when Understanding exists) | Spec updated |
| **Baseline author** | [`../skills/adt-baseline/SKILL.md`](../skills/adt-baseline/SKILL.md) *(redirect: [`baseline-author.md`](baseline-author.md))* | Draft/refresh a non-code-parroting **baseline spec** (`Baseline_Spec_Template.md`) for an existing shipped stem + short Why-Check | Baseline spec written + Why-Check asked (or zero questions needed) |
| **Doc reconcile** | [`../skills/adt-reconcile/SKILL.md`](../skills/adt-reconcile/SKILL.md) *(redirect: [`doc-reconcile.md`](doc-reconcile.md))* | Audit live specs and baseline invariants against current code on disk; flag regressions and stamp `Last reconciled with code` | Stem(s) reconciled (`clean`, `updated`, or `conflict flagged`) |
| **Bootstrap** | [`../skills/adt-bootstrap/SKILL.md`](../skills/adt-bootstrap/SKILL.md) *(redirect: [`bootstrap.md`](bootstrap.md))* | **Parent-only** first-time layout (no harness adapter — bootstrap *installs* the adapters) | [`../skills/adt-bootstrap/SKILL.md`](../skills/adt-bootstrap/SKILL.md) complete |
| **Template sync** | [`../skills/adt-template-sync/SKILL.md`](../skills/adt-template-sync/SKILL.md) *(redirect: [`template-sync.md`](template-sync.md))* | Pack refresh (A) then live Step B | [`../skills/adt-template-sync/SKILL.md`](../skills/adt-template-sync/SKILL.md) → A → B |

## How to use *(no install required)*

Short asks are enough — the main agent routes by intent:

- *Draft Understanding for [Feature] from what I said — I’ll review.*
- *Graduate this Understanding into the spec.*
- *Baseline [Stem] from the existing code and ask any Why-Check questions.*
- *Reconcile docs for [Stem] against current code.*
- *Update the doc templates and sync our live docs.*

## Harness adapters *(optional install)*

Bootstrap Step 3p (doc-roles enable) / [`adt-rule-install`](../skills/adt-rule-install/SKILL.md) → each [`../tools/<key>.md`](../tools/README.md) installs adapters when `doc-roles` is enabled:

| Harness | Adapter source | Install to |
|---------|----------------|------------|
| Antigravity | `cursor/` copies (+ `subagent: true`, `mainAgent: false`) | `.agents/agents/` |
| Cursor | [`cursor/`](cursor/) | `.cursor/agents/` |
| Grok Build | [`grok/`](grok/) | `.grok/agents/` |
| Claude Code | `cursor/` copies (compatible shape) | `.claude/agents/` |
| Copilot (CLI / Agents window / Chat) | [`copilot/`](copilot/) (`*.agent.md`) | `.github/agents/` |
| OpenClaw / Continue / Cline | — | No agents folder; parent follows playbooks in-session — still **ask** when `optional_rules.doc-roles` is unset (record enabled/declined); “no adapters” ≠ “nothing to offer” |

Installed adapters: `understanding-author`, `doc-graduate`, `baseline-author`, `doc-reconcile`, `docs-template-sync`.
