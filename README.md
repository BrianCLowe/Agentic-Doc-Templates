# Agentic Doc Templates

<p align="center">
  <img src="docs/assets/github-header.jpg" alt="Agentic Doc Templates — modular docs layout for coding agents" width="100%" />
</p>

> **Stop coding agents from losing intent or building the wrong product shape.**  
> Modular Understanding and spec docs plus tool-agnostic Agent Skills (`agent/skills/`) and workflow playbooks — so Antigravity, Cursor, Grok Build, Claude Code, Copilot, OpenClaw, and friends stay aligned across chats, not just one clever session.

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
![Built for](https://img.shields.io/badge/Built%20for-Antigravity%20%7C%20Cursor%20%7C%20Grok%20Build%20%7C%20Copilot%20%7C%20Claude%20Code%20%7C%20OpenClaw-5865F2)

---

## If this sounds like you

Use this pack when any of these keep happening:

- The agent **forgets** decisions from last week and treats every chat as greenfield  
- It **builds a different product** than you meant (wrong architecture, wrong surfaces, “helpful” scope creep)  
- In a mature codebase, agents **“clean up” load-bearing quirks**, copy retired legacy patterns, or miss external DB/queue readers code can’t show  
- Intent lives only in **Grok.com / ChatGPT / Discord threads** and never becomes durable project docs  
- **`AGENTS.md` or always-on rules** grew into a second codebase and still don’t fix drift  
- Assumptions turn into **invented quizzes**, or sample walkthroughs get locked in as the product target  
- You jump between **Antigravity, Cursor, Grok Build, Claude, OpenClaw** and want the **same** docs workflow  

---

## What this is / is NOT

| This **is** | This is **not** |
|-------------|-----------------|
| Repo-owned **modular docs** + on-demand **Agent Skills** (`agent/skills/`) and short workflow playbooks | Another **coding agent runtime** (not a Cursor/Claude/Prime-Agent replacement) |
| A small `docs/` map: Master Index, features, Understandings, specs / baseline specs, Human-TODO | Notion / Linear / a hosted PM product |
| Tool-agnostic install (Antigravity, Cursor, Grok Build, Claude, Copilot, `AGENTS.md`, …) | One mega always-on rule file that tries to be the whole process |
| **Docs profiles** (`prevent` · `build-first` · `balanced` · `post-release`) — which docs to write | A memory OS, vector DB, or self-improving harness product |

You still pick your agent. This pack is what that agent **reads and updates** so intent survives the next session.

---

## Pick a docs profile — first-class, not a concession

**`build-first` is a real default for the right products.** `prevent` is the right default when identity is expensive to get wrong. **`post-release` is a first-class default for established / live apps.** Unset still treats as `prevent` for which docs to write. Bootstrap suggests a mode from your `docs/reference/` or existing codebase and asks once. The profile is not a coding gate.

| Your product | Profile | Why |
|--------------|---------|-----|
| **Typed APIs, CRUD services, clear contracts** | **`build-first`** | Spec from day one, plus a Product-Vision that starts lightweight (destination, not a gate; deepen when identity is fuzzy, there are multiple stems, or you ask to *lock product shape*). Shape is already the types / routes. This is the *correct* default here - not "ceremony off for people in a hurry." |
| **Editors, games, multi-surface apps** | **`prevent`** | Understanding + you confirm is / is *not*. A “helpful” agent will otherwise document the wrong engine, the wrong surface, or a second product. |
| Mid-size / mixed signals | **`balanced`** | Understanding only when identity is fuzzy (competing surfaces, “not X”, split pressure, or you say *lock shape*). |
| **Established / live apps** | **`post-release`** | Asymmetric: lean non-code-parroting baseline specs ([`Baseline_Spec_Template.md`](docs/templates/Baseline_Spec_Template.md)) added lazily as you touch areas, `balanced` for net-new features, no bulk backfill. |

Public example of this pack on a typed API: **[xAIkit](https://github.com/BrianCLowe/xAIkit)**.

---

## How it works

AI coding agents drift when intent lives only in chat — or when a mature codebase hides business whys and load-bearing quirks behind clean-looking code. This pack gives them a small, consistent `docs/` layout. You pick a **docs profile** at bootstrap (table above) — that choice is the product, not an afterthought.

1. You capture ideas — **recommended:** export chat threads (Grok.com, ChatGPT, …) to markdown and drop them in `docs/reference/` (often many files; they keep whys that polished design docs lose). Or talk the idea through with your **coding agent** in the IDE and have it **build or update live docs as you go**. On an **established app** (`post-release`), bootstrap assimilates your existing ADRs, runbooks, and harness skills by link without renaming or duplicating them.
2. At bootstrap the agent asks **project preferences in one batch** (docs profile, sync mode, optionals) — not a drip of separate quizzes.
3. Under **prevent**, the agent writes Understanding and you confirm shape (is / is *not* + Assumptions). Under **build-first**, the spec is the contract; *lock shape* anytime identity gets sharp. Under **post-release**, shipped areas use [`Baseline_Spec_Template.md`](docs/templates/Baseline_Spec_Template.md) lazily via [`adt-baseline`](docs/templates/agent/skills/adt-baseline/SKILL.md) (whys, invariants, couplings, tombstones + short Why-Check — no code parroting, no Understanding), [`adt-reconcile`](docs/templates/agent/skills/adt-reconcile/SKILL.md) checks invariants against code after refactors/releases, and net-new features follow **balanced**. Draft Understanding is not a coding gate.
4. Record a gap the confirmed spec or Understanding already makes obvious on the spec when it is contract.

Short asks are enough: *bootstrap*, *draft Understanding for X*, *baseline X*, *reconcile docs for X*, *update the doc templates*. The agent routes to the matching skill or playbook inside `docs/templates/`. Tips: [`docs/templates/help/IDEA_CAPTURE_TIPS.md`](docs/templates/help/IDEA_CAPTURE_TIPS.md). Scaffolds vs teaching: [`docs/templates/help/SCAFFOLDS.md`](docs/templates/help/SCAFFOLDS.md).

---

## Get started

Goal: get **`docs/templates/`** into your project, then let the agent create live docs. Deeper notes: [`docs/templates/help/SETUP.md`](docs/templates/help/SETUP.md).

### 1. Get the pack *(pick one)*

| Method | When | What to do |
|--------|------|------------|
| **Download release** | Existing project; prefer the GitHub website | Open [**Releases**](https://github.com/BrianCLowe/Agentic-Doc-Templates/releases), download **`agentic-doc-templates-X.Y.Z.zip`** (not “Source code”), extract into your **project root** so you get `docs/templates/` |
| **Copy `docs/templates/`** *(recommended for existing apps)* | You already have a repo | Clone or browse this repo, copy only **`docs/templates/`** → `your-project/docs/templates/` so pack root files never collide with yours |
| **Use this template** | Brand-new GitHub repo | Click **Use this template** (green button), clone your new repo. You get the whole pack tree; bootstrap will clean pack-owned root files |
| **Clone → rename → change remote** | New local app starting from this repo | `git clone` this repo, rename the folder to your app name, `git remote set-url origin <your-repo-url>` (create the empty GitHub repo first if needed). Same whole-repo layout as the template path — bootstrap cleans pack root / Agentic-only `.github/` |

After any method you should have **`docs/templates/`** (with `agent/skills/` and `agent/BOOTSTRAP.md` inside). Prefer **copy `docs/templates/` only** into an existing app when you can.

### 2. Bootstrap *(first install)*

Ask your agent ([`adt-bootstrap`](docs/templates/agent/skills/adt-bootstrap/SKILL.md)):

> Bootstrap modular docs using `docs/templates/agent/BOOTSTRAP.md`.

That creates the live `docs/` layout (Master Index, `reference/`, feature folders, …). On whole-repo / template installs it also auto-moves this pack’s root README/LICENSE/CONTRIBUTING into `docs/templates/agent/upstream/` when those files are clearly from Agentic Doc Templates, and **deletes pack-only leftovers** (issue forms, `FUNDING.yml`, `release.yml`, `pack-checks.yml`, `.cursor/environment.json`, `.cursor/skills/pack-release-tag/`, root `eval/`, `scripts/gen_role_adapters.py`, leftover `docs/templates/agent/scripts/*.py`, maintainer `DECISIONS.md`, maintainer `VISION.md`, pack-owned `docs/Human-TODO.md`) — bootstrap Steps 1b–1d. Prefer **copy `docs/templates/` only** so those files never land in your app.

### 3. Build live docs from ideas

1. Work ideas out in Grok.com / ChatGPT / etc. and **export** threads to markdown ([tips](docs/templates/help/IDEA_CAPTURE_TIPS.md#recommended-export-idea-chats-into-docsreference)).
2. Drop exports (and any design docs) into **`docs/reference/`**.
3. Ask: *Build or update the live docs from `docs/reference/`.*
4. Review draft Understandings for shape. Skim `docs/Product-Vision.md` — one end-state picture the feature map must fit. Under **prevent**, confirm it. Under **build-first**, it is destination-only until you *lock product shape* (and no doc status is a coding gate).

You can brainstorm before the repo exists — export now, drop into `reference/` after bootstrap.

### 4. Stay current *(later updates)*

When this pack improves, do **not** re-bootstrap. Ask:

> Update the doc templates from Agentic Doc Templates and sync our live docs.

The agent refreshes `docs/templates/`, then follows [`CHANGELOG.md`](docs/templates/CHANGELOG.md) for live-doc catch-up ([`adt-template-sync`](docs/templates/agent/skills/adt-template-sync/SKILL.md)). Optional version ping: *Check for template updates.* — [`adt-template-update-check`](docs/templates/agent/skills/adt-template-update-check/SKILL.md).

**One-time catch-up:** If your pack is from **before 1.2** (no `agent/TEMPLATE_SYNC.md`), replace `docs/templates/` once from a current release so sync playbooks exist locally.

### Cursor plugin note

**Compound Engineering** and **Superpowers** often override the modular-docs Cursor rule. Disable them (or their always-on skills) for this workspace if you rely on this pack. Details: [`USING_WITH_AGENTS.md`](docs/templates/help/USING_WITH_AGENTS.md#cursor-conflict-note).

---

## What’s in the pack

Everything ships under **`docs/templates/`**. Live project docs stay at `docs/` root.

| Area | Role |
|------|------|
| **Scaffolds** | Master Index, Product vision, Understanding, Spec, [Baseline Spec](docs/templates/Baseline_Spec_Template.md), Tooling, Human-TODO, Decision templates |
| **[`help/`](docs/templates/help/)** | Human guides — [SETUP](docs/templates/help/SETUP.md), [USAGE](docs/templates/help/USAGE.md), [SCAFFOLDS](docs/templates/help/SCAFFOLDS.md), [IDEA_CAPTURE_TIPS](docs/templates/help/IDEA_CAPTURE_TIPS.md), [USING_WITH_AGENTS](docs/templates/help/USING_WITH_AGENTS.md) |
| **[`agent/`](docs/templates/agent/)** | [`Modular_Docs_Workflow.md`](docs/templates/agent/Modular_Docs_Workflow.md), on-demand [`skills/`](docs/templates/agent/skills/README.md) (bootstrap, [`adt-rule-install`](docs/templates/agent/skills/adt-rule-install/SKILL.md) → per-tool [`tools/`](docs/templates/agent/tools/README.md), [`adt-baseline`](docs/templates/agent/skills/adt-baseline/SKILL.md), [`adt-reconcile`](docs/templates/agent/skills/adt-reconcile/SKILL.md), template sync, understanding, vision, profile), [`workflow/`](docs/templates/agent/workflow/README.md); optional [`roles/`](docs/templates/agent/roles/README.md) (Antigravity/Cursor/Grok/Copilot adapters — never always-on) |
| **[`VERSION`](docs/templates/VERSION)** / **[`CHANGELOG.md`](docs/templates/CHANGELOG.md)** | Cheap upstream compare + sync scope after a pack refresh |

---

## Live docs layout

After bootstrap, a typical project looks like:

```
docs/
├── Master_Index.md              ← project map (you maintain)
├── Product-Vision.md            ← whole-product end-state (all profiles; build-first / post-release = destination, not a gate)
├── Tooling.md                   ← machine tools, services, external contracts & guardrails
├── Human-TODO.md                ← human inbox (procure, decide, waiting)
├── ADT-settings.yaml            ← pack prefs (profile, standing playbook overrides, tools, optionals, sync, upstream)
├── reference/                   ← design docs, chat exports, PRDs, legacy specs
│   └── visuals/                 ← optional inspiration screenshots
├── _shared/                     ← reusable components (same note types as features)
│   └── ComponentName.md (+ Understanding, or baseline spec on post-release)
├── features/
│   └── FeatureName.md (+ Understanding, or baseline spec on post-release)
├── decisions/                   ← optional cross-cutting decisions
└── templates/                   ← this pack (overwrite on sync; not live content)
```

Flat sibling files per feature/shared component. Naming: [`Modular_Docs_Workflow.md` §0](docs/templates/agent/Modular_Docs_Workflow.md#0-naming--file-layout-read-before-creating-files).

---

## Ideas that guide the pack

- **Simplicity** — Short user asks; agents follow one playbook.
- **Understanding when identity is expensive** — Agent drafts shape/guardrails; you confirm is / is not (not the full contract). That file is not a coding gate.
- **Non-code whys on mature codebases** — On **`post-release`** apps, baseline specs link code entry points instead of parroting signatures, capturing only domain whys, load-bearing invariants, couplings, and tombstones lazily as areas are touched.
- **Product vision** — One end-state picture the feature map must fit (always created; all profiles; **build-first** / **post-release** is destination-only until you *lock product shape*). A complete map is not identity.
- **Modular map** — Small files + Document Map; not one giant spec.
- **Focused** - Start from the named stem and the matching playbook.
- **One folder to copy** — `docs/templates/` holds setup, workflow, and rules so your `docs/` root stays yours.
- **User workflow wins where safe** — first-class settings where the pack has enums; **standing** when you override a playbook and no key exists (not a notes pad).

Deeper day-to-day patterns: [`docs/templates/help/USAGE.md`](docs/templates/help/USAGE.md).

---

## Example prompts

- *Bootstrap modular docs.*
- *Draft (or update) docs from what we just discussed.* *(main agent delegates to Understanding author subagent if installed)*
- *Baseline `OrderRelease`.* *(drafts a non-code-parroting baseline spec + short Why-Check via [`adt-baseline`](docs/templates/agent/skills/adt-baseline/SKILL.md))*
- *Reconcile docs for `OrderRelease` against current code.* *([`adt-reconcile`](docs/templates/agent/skills/adt-reconcile/SKILL.md))*
- *Update (or sync) ADT.*
- *Check for ADT updates.*
- *Build (or update) the live docs from the reference files.*

More: [`USAGE.md`](docs/templates/help/USAGE.md).

---

## Contributing

PRs that improve the templates or workflows are welcome. Prefer focused changes; when bumping [`VERSION`](docs/templates/VERSION), update [`CHANGELOG.md`](docs/templates/CHANGELOG.md) in the same commit. **`VERSION` is the only place the pack version number lives** — do not copy it into scaffolds, README badges, or examples.

Pack-maintainer decisions (so we cannot silently undo one): root [`DECISIONS.md`](DECISIONS.md). The ideal we are working toward: root [`VISION.md`](VISION.md). Bootstrap deletes both from user copies.

**Feedback:** [Open an issue](https://github.com/BrianCLowe/Agentic-Doc-Templates/issues/new/choose). Discussions for open-ended questions. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — see [LICENSE.md](LICENSE.md).

When reusing or adapting:

> Based on [Agentic Doc Templates](https://github.com/BrianCLowe/Agentic-Doc-Templates) by Brian Lowe, licensed under CC BY 4.0.
