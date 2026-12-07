# Setting Up Modular Docs in Your Project

Add [Agentic Doc Templates](https://github.com/BrianCLowe/Agentic-Doc-Templates) to a codebase, then let the agent create the live `docs/` layout.

Short asks are enough — *bootstrap modular docs*, *draft Understanding for X*, *update the doc templates*. The agent routes to the matching playbook under `docs/templates/agent/`.

---

## 1. Get the pack

You need **`docs/templates/`** in your project (scaffolds, [`help/`](.), [`agent/`](../agent/)). Live project docs stay at `docs/` root — not inside `templates/`.

| Method | Notes |
|--------|--------|
| **Download release ZIP** | [Releases](https://github.com/BrianCLowe/Agentic-Doc-Templates/releases) → `agentic-doc-templates-X.Y.Z.zip` (not “Source code”) → extract into project root |
| **Copy `docs/templates/` only** | **Recommended** for existing apps — no pack root README/LICENSE/CONTRIBUTING collision |

Whole-project copies: bootstrap relocates clearly upstream root files and removes pack-only maintainer files (Steps 1b-1d). Short acquisition table also on the [upstream README - Get started](https://github.com/BrianCLowe/Agentic-Doc-Templates#get-started).

**Inside the pack:** `README.md` (do not edit — overwritten on sync), `help/` (this guide), `agent/` (bootstrap, rules, sync), plus `VERSION`, `CHANGELOG.md`, and the scaffold templates at the pack root. Pack version number lives **only** in `VERSION`.

Public example of a project that used this pack: [xAIkit](https://github.com/BrianCLowe/xAIkit) (typed API — a natural **build-first** fit).

---

## 2. Bootstrap

Ask your agent ([`skills/adt-bootstrap/SKILL.md`](../agent/skills/adt-bootstrap/SKILL.md)):

> Bootstrap modular docs using `docs/templates/agent/BOOTSTRAP.md`.

That creates `Master_Index.md`, `Tooling.md`, `Human-TODO.md`, **`Product-Vision.md`** (whole-product end-state - always created; **build-first** / **post-release** is destination-only until you *lock product shape*), `reference/` (for **chat exports** / design docs), feature/shared folders, records **project preferences in one batch** (docs profile, sync mode, optional update-check / doc-roles - agent must present and explain each), and the **profile default file set** for every Document Map row named in the bootstrap conversation (always spec on `prevent` / `balanced` / `build-first`; Understanding when the profile requires it - skip file creation if you named no features yet). Do not create a feature TODO.

**Established codebases (`post-release` — "Assimilate & Map"):** If your repo already has a shipped codebase, bootstrap recommends **`post-release`** instead of greenfield idea capture. It assimilates existing `docs/decisions/` (preserving filenames as-is), `docs/plans/`, `docs/releases/`, external-systems docs, and harness instructions/skills (`AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, skills) into `Master_Index.md` and `Tooling.md` **by linking without renaming or duplicating**. In the same preference batch, it proposes coarse shipped domain stems from top-level code boundaries: you pick any high-risk stems to seed now with [`Baseline_Spec_Template.md`](../Baseline_Spec_Template.md) ([`adt-baseline`](../agent/skills/adt-baseline/SKILL.md)), while the rest sit on `Master_Index.md` as lazy `Spec: — *(baseline when touched)*` (`Understanding: —`) — no day-one bulk backfill.

**Recommended habit** *(greenfield / net-new features, after bootstrap creates `docs/reference/`):* export idea conversations (Grok.com, ChatGPT, …) to markdown and drop them there — often many threads. Then ask: *Build or update the live docs from `docs/reference/`.* That preserves whys/motives better than a polished design doc alone ([`IDEA_CAPTURE_TIPS.md`](IDEA_CAPTURE_TIPS.md)). Bootstrap alone does not require exports first; building from `reference/` is the follow-up that fills rich Understandings (or thin specs under **build-first**).

Then you:

1. On greenfield / net-new work, drop `reference/` exports if you have them and ask the agent to build or update live docs from that folder; on **`post-release`**, confirm the coarse domain map and run [`adt-baseline`](../agent/skills/adt-baseline/SKILL.md) as you touch high-risk areas.
2. Correct overview, Document Map, Tooling, Human-TODO, and **docs profile** if you want a different ceremony level.
3. Review draft `-Understanding.md` files when your profile uses them (**prevent** default). `draft` means the shape is not confirmed yet; `confirmed` means it is settled.
4. Optionally install the modular doc rule and skills — *Install the ADT rules* ([`skills/adt-rule-install/SKILL.md`](../agent/skills/adt-rule-install/SKILL.md), dispatches to [`../agent/tools/`](../agent/tools/README.md)).
5. Optionally enable **doc roles** (Understanding author, doc graduate, baseline author, doc reconcile, template sync) — bootstrap asks; details: [`../agent/roles/README.md`](../agent/roles/README.md).

**Antigravity:** rules go under `.agents/rules/` (`trigger: always_on`), skills under `.agents/skills/`, roles under `.agents/agents/` — [`../agent/tools/antigravity.md`](../agent/tools/antigravity.md). **Cursor:** Disable **Compound Engineering** / **Superpowers** if they override the modular rule — [`../agent/tools/cursor.md`](../agent/tools/cursor.md). **Grok Build:** roles go under `.grok/agents/` — [`../agent/tools/grok-build.md`](../agent/tools/grok-build.md). **Claude Code:** roles go under `.claude/agents/` — [`../agent/tools/claude-code.md`](../agent/tools/claude-code.md). **Copilot:** roles go under `.github/agents/` (`*.agent.md`) — [`../agent/tools/github-copilot.md`](../agent/tools/github-copilot.md).

---

## 3. Folder layout after bootstrap

```
docs/
├── Master_Index.md              ← project map (you maintain)
├── Tooling.md                   ← machine tools, services, external contracts & guardrails
├── Product-Vision.md            ← whole-product end-state (all profiles; build-first / post-release = destination, not a gate)
|-- Human-TODO.md                <- human inbox (procure, decide, waiting)
├── ADT-settings.yaml            ← pack prefs (profile, tools, optionals, sync, upstream)
├── reference/                   ← design docs, chat exports, PRDs, legacy specs
│   └── visuals/                 ← optional inspiration screenshots
├── _shared/ + assets/
├── features/ + assets/          ← feature specs (+ Understanding) or baseline specs on post-release
├── decisions/                   ← optional (existing filenames preserved on brownfield repos)
└── templates/                   ← this pack (overwrite on sync; not live content)
    ├── README.md                ← pack-owned; do not edit; edits vanish on sync
    ├── VERSION / CHANGELOG.md
    ├── help/ · agent/
    └── … scaffolds + agent/Modular_Docs_Workflow.md (index) + agent/skills/ + agent/workflow/
```

Naming: [`../agent/workflow/naming-layout.md`](../agent/workflow/naming-layout.md) §0. Which docs: [`../agent/workflow/implement.md`](../agent/workflow/implement.md) §3. Index: [`../agent/Modular_Docs_Workflow.md`](../agent/Modular_Docs_Workflow.md).

---

## 4. Next

| Goal | Go here |
|------|---------|
| Day-to-day (chat → docs, mid-build ideas, design docs, `post-release` baseline & reconcile) | [`USAGE.md`](USAGE.md) |
| What to put in Understanding / spec / baseline spec / Product-Vision (fill-in blanks) | [`SCAFFOLDS.md`](SCAFFOLDS.md) |
| Optional roles (intent-first Understanding, baseline, reconcile, sync) | [`../agent/roles/README.md`](../agent/roles/README.md) |
| Describing UI / scope (esp. if new to software) | [`IDEA_CAPTURE_TIPS.md`](IDEA_CAPTURE_TIPS.md) |
| Rule / skills / harness install (Cursor, Grok Build, …) | [`../agent/tools/README.md`](../agent/tools/README.md) · human TOC: [`USING_WITH_AGENTS.md`](USING_WITH_AGENTS.md) |
| Brainstorm in Grok/ChatGPT before a project | Export chats -> `docs/reference/` - [`IDEA_CAPTURE_TIPS.md`](IDEA_CAPTURE_TIPS.md#recommended-export-idea-chats-into-docsreference) |
| Later: refresh the pack | *Update the doc templates…* — [`skills/adt-template-sync/SKILL.md`](../agent/skills/adt-template-sync/SKILL.md) / [`CHANGELOG.md`](../CHANGELOG.md). If your pack is pre-**1.2** (no sync file), copy `docs/templates/` once first. |
| Version-only ping | *Check for template updates* — [`skills/adt-template-update-check/SKILL.md`](../agent/skills/adt-template-update-check/SKILL.md) |

After bootstrap, skim `docs/Human-TODO.md` - your inbox for keys, decisions, and external waiting. Also skim `docs/Product-Vision.md` - one end-state picture the feature map must fit. Under **prevent**, confirm product shape. Under **build-first** / **post-release**, it is destination-only until you *lock product shape*.

---

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Full text: [LICENSE.md](https://github.com/BrianCLowe/Agentic-Doc-Templates/blob/main/LICENSE.md) (or under `docs/templates/agent/upstream/` if you kept a copy).

> Based on [Agentic Doc Templates](https://github.com/BrianCLowe/Agentic-Doc-Templates) by Brian Lowe, licensed under CC BY 4.0.
