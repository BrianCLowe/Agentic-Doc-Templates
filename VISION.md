# Agentic Doc Templates — Pack vision

> Maintainer file for **this** repo: the ideal whole we are working toward. Not a feature spec, not the changelog, not [`DECISIONS.md`](DECISIONS.md) (that file is “do not silently undo”). Bootstrap **Step 1d deletes** this file from whole-repo user copies. Not in the release zip.

**Status**: confirmed  
**Last Updated**: 2026-12-04  
**Related**: [README.md](README.md) · [DECISIONS.md](DECISIONS.md)

Confirmed 2026-09-23 (updated 2026-12-04). There is no `docs/reference/` of idea threads — the product was worked out in the templates, decisions, and playbooks over time. This file is the target. Do not treat the current file tree as the target.

---

## What this product is

A **repo-owned docs kit and a set of short playbooks** that any coding agent reads and updates, so the product you meant — or the live system you already ship — survives the next chat and the next tool.

It is for someone building or maintaining software with agents (Antigravity, Cursor, Grok Build, Claude Code, Copilot, OpenClaw, and the next one) who is tired of intent living only in a thread, or tired of agents “cleaning up” load-bearing quirks, reviving retired legacy patterns, and missing external couplings that code alone cannot show. One small `docs/` map holds what the product is, what each piece owns, and what must not be broken. One short ask routes to one playbook. You still pick the agent. The pack is what that agent is accountable to.

The feel is a **shared notebook with a paved path**: you can open any file and correct it; the agent, after it forgets, re-opens the path instead of inventing a process. The path is only as long as the pack needs to keep intent. It does not recruit you into a bigger process than that.

## What this product is NOT

- NOT a coding-agent runtime, harness, or replacement for Cursor / Claude / Grok / Copilot
- NOT a hosted project tool (Notion, Linear, a ticket system, a memory database)
- NOT one always-on mega-rule that tries to be the whole process, or a dump of every instruction into the session “just in case”
- NOT a single mandatory way of working past what the pack needs in order to function
- NOT a second codebase of ceremony that makes a typed API wait for a shape sermon, or forces an established app into a day-one spec backfill or code-parroting prose
- NOT a pile of templates that happen to share a repo, with no single product they are for

## End-state picture

You have an idea — or an established codebase — not a process to maintain. On a new app, you drop the messy threads into the repo (or talk the idea through in the IDE) and say *bootstrap*. On a live app, you say *bootstrap* and the agent assimilates the ADRs, runbooks, and harness skills you already keep without renaming or duplicating them, sketches the product’s system-of-record boundaries and *moving from → to* trajectory, and maps existing domains lazily with zero bulk-backfill tax. Once, the agent asks how this product should be documented and writes that choice down.

From then on, a sitting looks the same no matter which agent you opened. You say a short thing: draft the shape, update the spec, baseline a shipped domain, reconcile docs after a refactor, refresh the templates. The agent opens one skill or workflow module, reads the picture of the whole product and the stem you named, and updates the docs. On a greenfield feature it does not rebuild your product from last month’s chat or “helpfully” start a second product beside the one you confirmed. On an established stem it links code entry points instead of parroting signatures, captures only non-code whys, invariants, couplings, and tombstones (asking a short Why-Check where code shows *what* without *why*), and flags suspected invariant regressions on reconcile without requiring version control. The harness owns the code and git.

Anything the pack can function without stays optional. You turn those pieces on when you want them. Pack preferences stay first-class keys in `ADT-settings.yaml`, while custom durable project conventions belong in your harness's own rules or Agent Skills rather than a custom YAML override list inside ADT. The pack does not quiz you into its own habits. On-demand pack procedures ship as Agent Skills under `agent/skills/` (including `adt-baseline`, `adt-reconcile`, and `adt-template-sync`), so short asks and direct skill invocation share one procedure without a separate slash-command menu.

Each instruction lives in one place, and the agent is guided there when the ask needs it. When doc roles are installed, heavier moments go to a role so the parent session does not swell to hold them. Without that install, the same work stays in the parent.

When this pack itself gets better, one ask refreshes the playbooks and catches your live docs up, and your product’s intent stays yours. That refresh is two steps: first the templates are replaced, then catch-up runs from the instructions that just arrived. Catch-up is not an old procedure sitting in the same file the agent already decided was stale — that is what happened when sync was one file, and the split exists so it does not happen again.

The docs stay small enough to correct in a minute. The playbooks stay the procedure, so a new session does not have to remember how the pack works.

## How the map fits

These are the pieces that already exist in the pack, and the role each one plays in that sitting.

| Stem | Role in the whole |
|------|-------------------|
| Live scaffolds (Master Index, Product vision, Understanding, spec, Baseline spec, Tooling, Human-TODO) | The notebook: fill-in blanks a human can correct. Teaching does not live here. |
| Docs profiles (`prevent` · `build-first` · `balanced` · `post-release`) | Which docs to write. Build-first is the right path when the contract already is the shape; post-release pairs lazy non-code-parroting baseline specs on shipped stems with `balanced` on net-new work. Not a coding gate. |
| Optional settings | Pieces the pack can run without. Off until you want them, so one process is not forced on you (update-check, doc-roles). |
| `help/` | How a human uses the notebook. |
| `agent/skills/` + `agent/workflow/` + installable rules | The paved path: on-demand Agent Skills (`adt-*`, incl. `adt-baseline`, `adt-reconcile`, `adt-template-sync`) and workflow modules, starting with the one that matches the ask; read another when it is needed. Instructions stay in that one place; the session loads them when the ask needs them. |
| Optional doc roles | If installed, heavier doc moments leave the parent session. That is a reason to turn them on. Opt-in, never always-on. Bootstrap stays in the parent. |
| Template sync A, then B | A replaces the pack. B is the catch-up in the pack you just installed, so those instructions are current and are not discarded as stale. |
| `VERSION` + `CHANGELOG` | How a later pack reaches a project that already has live docs, without a second bootstrap. |
| Root `DECISIONS.md` | Why a pack choice must not be silently undone. Archaeology stays in the changelog. |
| Root `eval/` | Proof the paved path still catches the failures we have already seen. Stays upstream; not part of a user’s app. |

## Assumptions (real forks only)

## Confirmed with user

- 2026-09-23 — Drafted for review from the pack (no reference threads).
- 2026-09-23 - Corrected: do not force a process past what the pack needs (optionals + standing); sync is A then B so catch-up is the new instructions, not a stale single file; one home for each instruction, loaded when needed; roles slim the main session **if installed**.
- 2026-09-23 — Confirmed the whole picture, including build-first.
- 2026-12-04 — Updated for Agent Skills (`agent/skills/`, incl. `adt-template-sync`, D39) and docs-only separation of concerns (standing holds pack playbook overrides only, D40).
- 2026-12-04 — Updated for established / post-release codebases (`post-release` asymmetric profile, anti-code-parroting `Baseline_Spec_Template.md` + `adt-baseline` Why-Check, non-duplicating brownfield assimilation, and version-control-agnostic `adt-reconcile`, D41–D43).
- 2026-12-04 — Removed `standing` directives in favor of harness-native rules and skills (migrated on sync via B0.7), slimmed always-on rules, and retired `chat-ui` (D44–D45).
