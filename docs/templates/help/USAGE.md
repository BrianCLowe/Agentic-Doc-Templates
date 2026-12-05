# How to Use These Templates

Day-to-day workflows after setup. First-time install: [`SETUP.md`](SETUP.md). What each live file is for: [`SCAFFOLDS.md`](SCAFFOLDS.md). Describing ideas in plain language: [`IDEA_CAPTURE_TIPS.md`](IDEA_CAPTURE_TIPS.md).

---

## The loop

Depends on **docs profile** in `docs/ADT-settings.yaml` — a first-class choice ([Workflow §0.1](../agent/skills/adt-docs-profile/SKILL.md#01-docs-profile-ceremony-modes)). **`build-first`** is the right default for typed APIs / CRUD. **`prevent`** is the right default for editors / games / multi-surface (and the fallback if unset). **`post-release`** is the right default for established / live applications:

1. You capture ideas (recommended: chat exports in `docs/reference/`, or a mid-build correction in chat) — or, on **`post-release`**, onboard the existing codebase without a day-one spec backfill.
2. **`prevent` (default):** agent drafts `Product-Vision.md` (whole-product end-state) **and** `-Understanding.md` (per-feature shape); you confirm both; `confirmed` means the shape is settled. **`build-first`:** agent drafts thin **spec** plus a `Product-Vision.md` that starts lightweight (destination, **not a gate**; deepen when identity is fuzzy, there are multiple stems, or you *lock product shape*). **`balanced`:** always a lightweight Product-Vision; Understanding when identity is ambiguous; deepen the vision when 2+ stems, the whole is fuzzy, or you *lock product shape*. **`post-release`:** asymmetric — existing shipped stems get lean, non-code-parroting **baseline specs** ([`Baseline_Spec_Template.md`](../Baseline_Spec_Template.md) via [`adt-baseline`](../agent/skills/adt-baseline/SKILL.md), lazy `— *(baseline when touched)*` allowed on the map, no Understanding), net-new features follow **`balanced`**, and `Product-Vision.md` starts lightweight (destination, **not a gate**, capturing system-of-record boundaries and *moving from → to* trajectory).
3. When Understanding is used: **you confirm shape** — is / is *not* + any remaining **real-fork** Assumptions (empty is fine; not a full-spec review). Under **prevent**, confirm **Product-Vision** as one product (end-state picture), not a feature list. Under **build-first** / **post-release**, confirm vision only after *lock product shape*. Agents should lock obvious defaults and not treat examples in `docs/reference/` as the target unless you clearly set them as the target.
4. Durable contract lives on the **spec** (or **baseline spec** on shipped `post-release` stems). Record a gap that spec or Understanding already makes obvious on the spec when it is contract. Under build-first, grow the spec as the harness builds; use *lock shape for X* if identity fights start. Under post-release, use [`adt-baseline`](../agent/skills/adt-baseline/SKILL.md) when touching domain rules/couplings and [`adt-reconcile`](../agent/skills/adt-reconcile/SKILL.md) after refactors or releases. *Lock product shape* only when the whole product needs a confirm gate.

### Recommended practice — chat exports in `reference/`

Work ideas out in chat (Grok.com, ChatGPT, …), **export** threads to markdown, and drop them in **`docs/reference/`** — often many files as you explore different aspects. That raw trail keeps **whys and motives** that polished design docs often lose. Then ask the agent to draft Understandings from those files. Details: [Recommended: export idea chats](IDEA_CAPTURE_TIPS.md#recommended-export-idea-chats-into-docsreference). Optional helper: [AI Exporter](https://saveai.net/) (Markdown + **timestamps** so agents can tell which decisions are newer **across** different conversation exports; not required).

Short asks are enough. Prefer full messy exports over a cleaned summary when you have them.

---

## Pattern 1 — Long chat → documentation *(via export)*

**When:** Brainstorming in Grok, ChatGPT, Claude web, etc.

1. **Export** the thread(s) to markdown (keep the full messy conversation).
2. After the project has `docs/reference/` (bootstrap creates it), drop the exports there.
3. Ask:

> Build or update the live docs from `docs/reference/`.

Do **not** attach a chat-only `AGENT.md` in the web UI for this pack right now — that path is paused; export is the supported route ([`IDEA_CAPTURE_TIPS.md`](IDEA_CAPTURE_TIPS.md#recommended-export-idea-chats-into-docsreference)).

With an IDE already open on the project, you can also say:

> Using `docs/templates/`, create project documentation from our conversation so far. Do not invent features we did not talk about.

Your job is to correct wrong **identity** assumptions — not to write Understanding from scratch.

---

## Pattern 2 — Idea mid-development

**When:** Already building; a new idea or scope change appears.

> New idea: [brief]. Add it to the docs - draft Understanding; I'll review.

*(Under **build-first**, say *spec* instead of Understanding, or *lock shape* if you want the prevent gate for that stem.)*

> Update `RoleEditor-Understanding.md` — fix What this is NOT: separate UI on the existing editor, not a new editor engine.

Docs stay the living record so the next session does not re-derive from chat alone.

---

## Pattern 3 — `docs/reference/` exports → modular docs *(recommended)*

**Preferred:** drop **chat exports** (markdown dumps from Grok.com / ChatGPT / etc.) into `docs/reference/` as you go — several files is normal. Optionally add a polished design doc too; do not delete the chats that produced it.

**Simple ask** (new or already-started docs):

> Build or update the live docs from `docs/reference/`.

That covers first-time build and later drops of new exports. Point at named files if you only want a subset:

> Build or update live docs from `docs/reference/combat-feel-chat.md` and `docs/reference/inventory-thread.md`.

Agents should split unlike **finished-feature identities** on their own (Workflow / Understanding author) — you should not need to remind them every time. If they still merge two features, correct shape once. Leftover **methods of one kit** stay on that stem’s spec (not a stack of empty spec files, and not a TODO). A terse “wrap this public API” is **actionable** (record the surfaces on the spec); vague planned-only extras do **not** get map rows.

Polished PRD-only path still works:

> Read `docs/reference/Original_Design.md`. Convert into modular docs. Keep the original in `reference/`. Prefer also keeping any chat export that led to it.

---

## Pattern 4 - Bootstrap (first time in a project)

Copy `docs/templates/`, then:

> Bootstrap modular docs using `docs/templates/agent/BOOTSTRAP.md`.

Procedure: [`skills/adt-bootstrap/SKILL.md`](../agent/skills/adt-bootstrap/SKILL.md). Full copy-vs-whole-project notes and layout: [`SETUP.md`](SETUP.md). Optional rules & skills install: [`skills/adt-rule-install/SKILL.md`](../agent/skills/adt-rule-install/SKILL.md).

---

## Pattern 5 — Update templates from upstream

> Update the doc templates from Agentic Doc Templates and sync our live docs.

Agent overwrites `docs/templates/` ([`TEMPLATE_SYNC_A.md`](../agent/skills/adt-template-sync/TEMPLATE_SYNC_A.md)), then runs catch-up **from→to** via [`TEMPLATE_SYNC_B.md`](../agent/skills/adt-template-sync/TEMPLATE_SYNC_B.md) — union Live impact tags across the jump (D18), not the top [`CHANGELOG.md`](../CHANGELOG.md) entry only. The sync summary lists **from→to** and the **unioned** tags that ran. Optional passes that sit in the tag table but were not tagged in this jump are not “skipped instructions.” `auto-all` means execute unioned tagged passes on all stems — not run every catalog row. Procedure and tagged optional passes: [`TEMPLATE_SYNC_B.md`](../agent/skills/adt-template-sync/TEMPLATE_SYNC_B.md). Entry: [`skills/adt-template-sync/SKILL.md`](../agent/skills/adt-template-sync/SKILL.md) (in the pack since **1.2**; A/B split in **2.6.8**).

**Before 1.2:** If `docs/templates/agent/TEMPLATE_SYNC.md` is missing, copy/replace `docs/templates/` from the upstream pack once (or ask the agent to), then use the sync ask for later updates.

Version check only: *Check for template updates.* — [`skills/adt-template-update-check/SKILL.md`](../agent/skills/adt-template-update-check/SKILL.md).

---

## Pattern 6 - Human inbox

Anything only you can close → `docs/Human-TODO.md`: procure, decide/sign-off, external waiting. That inbox is the only list. You work the Open list; tell the agent in chat when done or with feedback.

> What’s left on the human TODO?

> Decided Default theme — keep Dev for boot.

> Still waiting on Steam; leave it open.

> Add Azure Bot registration to Human-TODO — we’re blocked.

---

## Pattern 7 — Established / post-release apps

**When:** Onboarding a live codebase, touching a legacy domain with hidden rules/quirks, or checking doc drift after a refactor or release.

1. **Onboard without bulk backfill (`adt-bootstrap`):** Pick **`post-release`**. Bootstrap assimilates existing ADRs, runbooks, and harness skills by link (without renaming or duplicating), drafts a lightweight `Product-Vision.md` (system-of-record boundaries + *moving from → to* trajectory), and records coarse shipped domains on `Master_Index.md` as `Spec: — *(baseline when touched)*` (`Understanding: —`) unless you ask to seed high-risk stems right away.
2. **Baseline when touching a domain (`/adt-baseline`):** Routine small fixes do not force backfilling a spec first. When changing domain rules, couplings, or refactoring an unbaselined stem, ask:

> Baseline `OrderSettlement` — draft a baseline spec and run a Why-Check.

The agent writes `docs/features/OrderSettlement.md` from [`Baseline_Spec_Template.md`](../Baseline_Spec_Template.md) (linking entry points instead of parroting code; recording whys, load-bearing invariants, couplings, and tombstones) and asks 0–5 **Why-Check** questions only where code shows *what* happens without *why*. Net-new capabilities in the same repo follow **`balanced`**.

3. **Audit drift after refactors or releases (`/adt-reconcile`):**

> Reconcile docs for `OrderSettlement` against current code.

The agent compares baseline invariants, tombstones, and couplings against code on disk (flagging suspected regressions rather than silently overwriting invariants) and updates `Last reconciled with code`.

---

## Prompt cheat sheet

| Goal | Say something like |
|------|-------------------|
| Chat → docs | *Build or update the live docs from `docs/reference/`.* *(export threads there first)* |
| New idea | *Add [idea] to the docs — draft Understanding; I'll review.* *(build-first: spec; or *lock shape for X*)* |
| Product vision | *Lock product shape.* / *Draft the end-state picture.* / *What’s the product vision?* |
| Fix misunderstanding | *Update [Feature]-Understanding.md — especially What this is NOT.* |
| UI screenshot | *Save to `docs/features/assets/`, add Visual references on the **spec** (similar vs different).* |
| Vague idea | *Interview me using IDEA_CAPTURE_TIPS.md, then draft [Feature]-Understanding.md.* |
| Chat exports → docs | *Build or update the live docs from `docs/reference/`.* |
| Design doc | *Convert `docs/reference/[file]` to modular docs; keep original (and any chat export) in reference/.* |
| Bootstrap | *Bootstrap modular docs.* ([`adt-bootstrap`](../agent/skills/adt-bootstrap/SKILL.md)) |
| Baseline stem | *Baseline [Stem].* / *Draft a baseline spec for [Stem].* ([`adt-baseline`](../agent/skills/adt-baseline/SKILL.md) — non-code-parroting + Why-Check) |
| Reconcile docs | *Reconcile docs for [Stem].* / *Audit baseline invariants against code.* ([`adt-reconcile`](../agent/skills/adt-reconcile/SKILL.md)) |
| Install rule | *Install the ADT rules for [tool].* ([`adt-rule-install`](../agent/skills/adt-rule-install/SKILL.md)) |
| Sync pack | *Update the doc templates from Agentic Doc Templates and sync our live docs.* *(or run the [`adt-template-sync`](../agent/skills/adt-template-sync/SKILL.md) skill)* |
| Sync mode | *Set sync to auto.* / *Set sync to auto-all.* / *Set sync to choose.* *(recorded in `docs/ADT-settings.yaml`)* |
| Update-check cadence | *Check for template updates every session.* / *Only check every week.* |
| Optional role — intent | *Draft Understanding for [Feature] from what I said — I’ll review.* (main agent delegates if subagents installed) |
| Docs | *Draft Understanding for X.* / *Update the spec for X.* |
| Standing playbook override | *Add standing note: ask each sync before reshaping live docs.* / *From now on, present the docs-profile menu before recording my choice.* *(agent should save without being asked twice - only playbook overrides, not random notes)* |
| Optional role — graduate | *Understanding confirmed — graduate to the spec.* |
| Force a subagent | `/understanding-author` … *(optional; usually unnecessary)* |
| Human TODO | *What's left on the human TODO?* / *Done [item].* / *Decided [item] - [choice].* |

Optional roles (opt-in, never always-on): [`../agent/roles/README.md`](../agent/roles/README.md). Tool install paths: [`USING_WITH_AGENTS.md`](USING_WITH_AGENTS.md).

---

## What good output looks like

| Path | Role |
|------|------|
| `docs/Master_Index.md` | Entry point + Document Map |
| `docs/Product-Vision.md` | Whole-product end-state picture (always created; build-first / post-release = destination until *lock product shape*) |
| `docs/features/FeatureName-Understanding.md` | Shape only — is / is not, Relationship, real-fork Assumptions (not full-spec review) |
| `docs/features/FeatureName.md` | Durable contract after shape confirm — or non-code-parroting baseline spec on `post-release` shipped stems |
| `docs/_shared/…` | Only for truly shared project pieces (may be empty) |
| `docs/Tooling.md` / `docs/Human-TODO.md` | Project tools, services, external contracts & guardrails / human inbox (procure - decide - waiting) |
| `docs/reference/` | Source materials (not the living map) |
| `docs/templates/` | Upstream pack — not live feature content |

Start with Master Index + one feature; grow as ideas arrive.
