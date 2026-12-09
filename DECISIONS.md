# Agentic Doc Templates — Pack decisions

Maintainer-only record of **why** this pack is the way it is. Whole-repo / “Use this template” installs: bootstrap **Step 1d** **deletes** this file (same gate as `eval/` / `scripts/`). Not in the release zip.

**Why this file exists:** CHANGELOG is archaeology (what shipped). Without a decision log, a later edit can undo a choice and look like a cleanup. Read this before changing pack behavior. If you reverse a row, set it `superseded` and add the replacement — do not delete history.

**Post hoc:** Older rows below were reconstructed from [`docs/templates/CHANGELOG.md`](docs/templates/CHANGELOG.md). When in doubt, the changelog entry in **Since** wins on “what we shipped”; this file wins on “do not silently undo.”

| ID | Decision | Status | Since |
|----|----------|--------|-------|
| D1 | Pack version number lives **only** in `docs/templates/VERSION` | accepted | 2.7.27 |
| D2 | Live scaffolds are fill-in blanks; teaching lives in `help/` + `workflow/` | accepted | 2.7.27 |
| D3 | `build-first` is first-class for typed APIs / CRUD; `prevent` for identity-risky | accepted | 2.7.27 |
| D4 | This root `DECISIONS.md` is the pack’s own decision log | accepted | 2.7.27 |
| D5 | Integrity eval (incl. fail-snapshots) stays in pack-checks | accepted | 2.7.27 |
| D6 | Standing is playbook overrides only; omit the key when empty | superseded | 2.7.25 |
| D7 | Host worktrees are not a settings key; pack does not create trees | superseded | 2.7.24 |
| D8 | `milestone-pr` is a multi-TODO cut, not one-TODO serial PRs | superseded | 2.7.21 |
| D9 | Do not migrate an already-set `orchestrator.git.mode` | superseded | 2.7.20 |
| D10 | Additive request ≠ shape change; de-confirm SoT is `workflow/understanding.md` | accepted | 2.7.14 |
| D11 | User-facing “done” needs an exercise path (operable) | superseded | 2.7.8 |
| D12 | Kit leftovers stay as covering TODOs on an existing stem | superseded | 2.7.19 |
| D13 | Unset `docs_profile` → `prevent` (no silent downgrade) | accepted | 2.7.7 |
| D14 | Release zip is pack-only `docs/templates/`; maintainer dirs stay upstream | accepted | 2.7.17 |
| D15 | Workflow is an index + modules; not a monolith | accepted | 2.7.15 |
| D16 | Roles never always-on; bootstrap stays parent-session only | accepted | 2.7.7 |
| D17 | Assumptions = real forks only; lock obvious defaults; examples are not identity | accepted | 2.7.28 |
| D18 | Sync summaries report the catch-up union only; `auto-all` ≠ every catalog tag | accepted | 2.7.29 |
| D19 | Optional `team_inbox` is opt-in; unset = human-only inbox; do not force a bot org chart | superseded | 2.8.0 |
| D20 | Team roster is two-stage (read vs self-ID); Name / Jobs / Anti-jobs if defined; one initial PR for a full team | superseded | 2.8.1 |
| D21 | Product vision is the whole-product end-state picture; feature map alone is not identity | superseded | 2.9.0 |
| D22 | Named humans self-ID onto the roster with their own slug; generic `human` is leftover bucket, not a teammate | superseded | 2.9.1 |
| D23 | Destination file always; implementation gate only after *lock product shape* + confirm (or prevent’s confirm) | accepted | 2.9.3 |
| D24 | Session-default docs freshness; pack lessons live on the routed path, not only the discovery playbook | superseded | 2.9.4 |
| D25 | Bugbot reads the PR until ready; squash-before-ready is not required (HEAD-only reviewers use standing) | superseded | 2.9.4 |
| D26 | Sibling `docs/` drift is content (`git diff`), not ancestry (`git log` after squash-merge) | superseded | 2.9.5 |
| D27 | Docs profile value `ship-first` is renamed `build-first`; sync rewrites the setting | accepted | 2.9.6 |
| D28 | Slash commands are an opt-in menu for sync and orchestrate only | superseded | 2.9.6 |
| D29 | Repo behavior that is not a pack playbook is asked as a rule or a skill, not filed in standing | superseded | 2.9.6 |
| D30 | Drained child tasks are not capability-done; an Outcomes row stays open until a passing exercise note | superseded | 2.9.9 |
| D31 | Completed is not a repair log; incidental fixes stay in git, not a new Completed row | superseded | 2.9.10 |
| D32 | No check interval means the update check does not write settings | accepted | 2.9.13 |
| D33 | A category enabler is named even when unspoken; a write that needs it waits until that portion is fully functional | superseded | 2.9.14 |
| D34 | Current focus is a handoff note; the instructed task is the work | superseded | 2.9.15 |
| D35 | The pack documents and syncs | accepted | 2.10.0 |
| D36 | Leftover feature TODOs are an offer; `auto-all` is not a yes | accepted | 2.10.1 |
| D37 | Drop anti-overthinking scope caps and older-model rails; start at the matching module and read another when needed | accepted | 2.11.0 |
| D38 | Pack is version-control-agnostic (no git/gh/worktree/PR workflow or session-freshness probe in the shipped pack) | accepted | 2.12.0 |
| D39 | On-demand pack procedures are Agent Skills (`agent/skills/<name>/SKILL.md`); legacy stubs stay short; no `/sync` command | accepted | 2.13.0 |
| D40 | Docs-only separation of concerns: one human inbox, description-only `Tooling.md`, no `team_inbox` / `playtest` / non-pack rule offer | accepted | 2.14.0 |
| D41 | `post-release` profile is asymmetric: existing shipped stems get baseline specs (lazy `— *(baseline when touched)*` allowed, no Understanding); net-new / reshaped stems follow `balanced` | accepted | 2.15.0 |
| D42 | `Baseline_Spec_Template.md` and `adt-baseline` enforce anti-code-parroting (link entry points; record only whys, load-bearing invariants, couplings, tombstones, and blast radius + Why-Check) | accepted | 2.15.0 |
| D43 | Brownfield bootstrap assimilates existing repo docs/skills without renaming or duplicating into `Tooling.md`, and `adt-reconcile` audits drift on disk without requiring version control (D38) | accepted | 2.15.0 |
| D44 | Always-on rules hold routing + runtime invariants only; delete retired features outright instead of leaving tombstone notes outside `CHANGELOG.md` / `DECISIONS.md` / `TEMPLATE_SYNC_B.md` | accepted | 2.16.0 |
| D45 | Remove `standing.instructions` altogether; `TEMPLATE_SYNC_B` B0.7 removes `standing:` and asks whether to migrate bullets into harness-native rules or Agent Skills | accepted | 2.16.0 |
| D46 | Consumer harnesses install only the 9 runtime `adt-*` skills (excluding one-time `adt-bootstrap` and pack-maintainer `adt-generate-role-adapters`), and single-remark "why" captures on unbaselined stems write a minimal `*(partial seed)*` spec without running a full baseline audit | accepted | 2.16.3 |

---

## D1 — Version single source

**Decision:** The current pack version number exists only in `docs/templates/VERSION` (`pack-version:`). CHANGELOG records history. Live Master Index is **stamped** from VERSION on bootstrap / TEMPLATE_SYNC. Do not copy the number into scaffolds, workflow comments, README badges, or `ADT-settings.example.yaml`.

**Do not:** Re-introduce `<!-- pack-version: X.Y.Z -->`, a hardcoded **Pack version** on templates, or a README Pack badge (number or `docs/templates/VERSION` stand-in).

## D2 — Skeleton scaffolds, sermons in help / playbooks

**Decision:** Live scaffolds (Understanding, spec, TODO, Master Index At a Glance, Catalog, Decision) are fill-in blanks. Teaching lives in `docs/templates/help/` and `docs/templates/agent/workflow/`. Human-TODO keeps inbox kinds / chat phrases (humans do not open playbooks); Tooling keeps tables. After compaction / a new session, agents re-open the [workflow index](docs/templates/agent/Modular_Docs_Workflow.md) then one module — they do not reconstruct procedure from the scaffold. **Sync:** when 2.7.27 is in catch-up, `optional-live-reshape` **strips** copied sermons / long Instructions / inline section essays from live Understanding / spec / TODO **including stems with no Understanding** (keep user fill-in and loud phased-bridge notes; leave a short pointer). `master-index` adopts slimmer At a Glance even if reshape is declined.

**Do not:** Paste playbook essays back into `Feature_Understanding_Template.md`, `Feature_Spec_Template.md`, `TODO_Template.md`, or Master Index §2.2. Do not ship a pack bump that changes the live scaffold without a Step B strip for existing copies.

## D3 — Build-first is first-class

**Decision:** Profile is a product choice, not a concession. **`build-first`** is the right default for typed APIs, CRUD, and clear contracts. **`prevent`** is the right default for editors, games, and multi-surface / identity-risky apps. Unset still means `prevent` so those repos do not lose the gate (D13).

**Do not:** Frame build-first as “if you prefer less ceremony” or “for people in a hurry.”

## D4 — Pack decision log at repo root

**Decision:** Lasting pack choices live in this file. Consumer projects use `docs/decisions/` / spec Decisions tables. Bootstrap deletes this file from user copies.

## D5 — Eval integrity in pack-checks

**Decision:** `python3 eval/run_eval.py` (no model) stays on `.github/workflows/pack-checks.yml`. Cases include **fail-snapshots** a wrong agent output must fail. Grow from integrity; prepare/verify remains the behavioral loop.

**Named fail modes to keep covered:** wrong-engine build (identity, not a second surface); inventing Understanding under **build-first**; prevent still writes Understanding and is not a coding gate; invented-decision Assumptions / example-as-identity; always-mode update check writing settings; kit leftovers stay on the existing spec.

## D6 — Standing is not a notes pad

**Status:** superseded by **D45**. `standing.instructions` removed altogether; `TEMPLATE_SYNC_B` B0.7 removes `standing:` and offers rule/skill migration.

**Decision:** `standing.instructions` holds lasting **ADT playbook overrides** only. Missing / empty is correct. Do not quiz for standing. Do not copy example bullets into live settings. The seven `orchestrator.git.mode` values stay the menu; custom handling (merge commit, rebase-merge, always squash before ready for a HEAD-only reviewer, custom close-out) is a **write-in on that ask**, not an eighth mode. *(Note: the `orchestrator.git.mode` write-in portion was superseded by D35; `standing.instructions` was removed in D45.)*


## D7 — Host worktrees are playbook-only

**Decision:** No `orchestrator.git.worktrees` key. Detect a host worktree and stay. No host isolation → serial implementers.

## D8 — Milestone ≠ one TODO

**Decision:** `milestone-pr` groups related TODOs and may spawn concurrent implementers when work does not overlap **and** the host can isolate. Squash-before-ready is not part of this cut (D25).

## D9 — Do not migrate a set git mode

**Decision:** Sync / pack recommend must not rewrite `orchestrator.git.mode` once set. Exception: explicit user ask this turn (`source: user`). Cloud Agent may this-run `milestone-pr` without writing the file.

## D10 — Additive vs shape

**Decision:** Full de-confirm gate lives only in `workflow/understanding.md`. Additive work → spec + TODO, keep `confirmed`. De-confirm only on a significant is / is-not / surface / ownership change. Elsewhere: one-line pointers.

## D11 — Operable done

**Decision:** Library/tests `[x]` is not product-done on a user-facing stem. Need an exercise path, a loud phase, or `library-only`. Open operable Acceptance with no covering TODO is incomplete.

## D12 — Finished-kit covering TODOs

**Decision:** In-scope spec leftovers get implementable TODOs on an **existing** stem. Filling those rows is not inventing work. No empty map rows for vague planned-only items. No wait-for-pickup.

## D13 — Unset profile is prevent

**Decision:** Missing `docs_profile.mode` → treat as `prevent`. Missing Understanding files are not a reason to pick `build-first`.

## D14 — Pack vs consumer tree

**Decision:** GitHub Release zip is `docs/templates/` only. Root `eval/`, `scripts/`, this file, pack-checks workflow, issue forms, FUNDING, release.yml, pack `.cursor/environment.json`, and `.cursor/skills/pack-release-tag/` are upstream-only and must not stay in a user’s app. Bootstrap Step 1c deletes that skill directory when its `name:` is `pack-release-tag`, and leaves the user’s other skills.

## D15 — Thin workflow index

**Decision:** `Modular_Docs_Workflow.md` is paved path + router. Full procedure lives in one `workflow/` module per topic. Agents start at the index and the matching module and read another module when they need it. Do not re-inflate the monolith.

## D16 — Roles are opt-in; bootstrap stays parent

**Decision:** Doc-role adapters are opt-in, not always-on. Bootstrap runs in the parent session only, not as an installed or spawned `docs-bootstrap` subagent type (orchestrator was likewise parent-only before removal in D35). Bootstrap is what *installs* the adapters.

## D17 — Lock obvious; Assumptions are real forks

**Decision:** Full lock-gate prose lives only in `workflow/understanding.md` §4. Agents lock the obvious best default into **is / is not** and list it in one line on review. **Assumptions** hold only real forks (no obvious winner). Empty Assumptions is success. If the design is already clear, **zero Assumption asks is correct** — do not invent a quiz. Examples in `docs/reference/` / chat are not the target unless the user **clearly set them as the target**. If unsure whether a choice is a real fork, ask once, clearly. Offer an **`optional-assumption-cleanout`** pass on existing Understandings. Elsewhere: one-line pointers.

**Do not:** Treat “needs user confirmation” as a license to invent quizzes. Do not promote a reference example into identity or a spec constraint.

## D18 — Sync summary is the union, not the catalog

**Decision:** A sync summary reports **from→to**, the **unioned** Live impact tags, and executed / offered / declined **of those tags**. The CHANGELOG / Step B tag table is a lasting capability catalog. A tag fires only when a selected catch-up entry lists it. Do **not** name catalog optional tags that were not in the union as “skipped” — that reads as missed instructions. `auto-all` means: when a tagged pass is in the union, execute it on all Document Map stems without asking. It does **not** mean run every optional pass every sync. Reserve “skipped” for a unioned tagged pass the user declined (`choose`) or a path check that did not apply (B8 modern layout).

**Do not:** Treat the tag table as a per-sync checklist. Do not invent a broader audit than the union to “cover” catalog rows that sit behind the old stamp.

## D19 — Team inbox is optional and non-forcing

**Status:** superseded by **D40** (2.14.0). `team_inbox` removed; `Human-TODO.md` is one human inbox.

**Decision:** `team_inbox` is an optional ADT-settings key for projects that want a human *or* a designated team-bot assignee on Human-TODO (and optionally human-gated feature TODO rows). Omit / unset / `enabled: false` = today’s human-only inbox (**no auto-stamp**). Enabling opts into **assign-all-at-once**: stamp Assignee from `kind_defaults` on dual-write; one-shot *apply defaults to Open* backfill for leftover unassigned rows — **both** only when that `role_id` is Active on the roster (else leave `unassigned`). Do not re-stamp an explicit (claimed / reassigned) assignee. Claim / reassign is **override only**, not the bulk path. Bots discover work via “my open rows” / one digest ping — not one PR per claim. `kind_defaults` are the stamp map, still project-owned — not a mandatory org chart. Do not silent-enable, do not copy Brian’s (or any team’s) bot roster as pack-required defaults, do not auto-close without the assignee’s confirm report.

**Do not:** Treat team routing as the new default. Do not replace feature `*-TODO.md` ownership of code work. Do not require a per-row claim to fill Assignee when `team_inbox` is enabled. Do not backfill an id that is not Active on the roster.

## D20 — Team roster is two-stage (read vs self-ID)

**Status:** superseded by **D40** (2.14.0). `Team-Roster.md` removed along with `team_inbox`.

**Decision:** When `team_inbox` is enabled, live **`docs/Team-Roster.md`** (from `Team_Roster_Template.md`) is the project-owned directory of **who exists** (**Name**), their **Jobs**, **Anti-jobs** *(only if defined — empty / `—` is correct)*, and **how to hand off**. `kind_defaults` stay the stamp map — stamp a `role_id` only when that id is **Active** on the roster. **Unset `team_inbox` → do not create the file.** When Name / Jobs / Anti-jobs / Follow-ups / Handoff **change**, the owning teammate updates **their** row the same turn (report-only asks the proxy). Do not leave a stale job on the roster.

**Two stages:** (1) A coding agent that received a **handoff** **reads** the roster and assigns only to Active ids. Empty Active is correct. Missing default → `unassigned` (do not fallback-stamp leftover `human` for human-gated kinds). (2) **Teammates identify themselves** — named humans and bots write or refresh **their own** row only. **Report-only** bots do not edit the roster; they ask another bot/agent or the human to add **one** requested row. A human naming a teammate *this turn* may be written as that one row.

**One initial PR:** standing up `team_inbox` or adding a **full team** is **one scribe / one PR** that creates the roster (plus settings if needed). Other bots do **not** open competing `Team-Roster.md` PRs — join the open roster PR or wait for merge, then self-ID. Later one-bot updates may be their own PR, one writer at a time.

**Create `Team-Roster.md` only when `team_inbox` is enabled** (a human-only inbox has no roster file). **Do not:** Treat pack adapters as roster bots. Do not race N roster-create PRs.

---

## D21 — Product vision is the whole-product end-state

**Status:** superseded by **D23** (2.9.3). Create-on-`prevent`-only / omit-on-`build-first` is reversed. End-state-picture job stays.

**Decision:** Live **`docs/Product-Vision.md`** (from `Product_Vision_Template.md`) is the cohesive **end-state picture** for the product — what it is / is not as **one** thing, plus how existing Document Map stems fit that whole. Per-feature Understandings and the Document Map stay the inventory of pieces. Master Index §1 stays a short overview. A complete feature map without this file can still be the wrong product.

**Create (2.9.0):** **`prevent`** (and unset → prevent) at bootstrap / first live-docs build / 2.9.0 sync. **`balanced`** when 2+ feature stems or whole-product identity is fuzzy. **`build-first`:** omit unless *lock product shape* / identity fight / file already exists. **Draft source:** peek `docs/reference/` first (idea/identity exports); then fit existing map rows. **Do not** reconstruct the picture from the Document Map / feature Understandings / specs. **Draft does not add a second hard coding gate.** **Confirmed** vision: do not implement a feature that fights it. Lock gate and real-fork Assumptions are Workflow §4 (do not restate). Empty Assumptions is success. Do not invent anti-product quizzes. Do not treat `docs/reference/` examples as the target unless clearly set. End-state picture is **not** a feature checklist or a phased roadmap.

**Do not (2.9.0):** Silent-create on `build-first`. Paste the vision into every Understanding. Turn Master Index into the end-state essay. De-confirm on an additive feature that still fits the picture. Skip `reference/` because the map looks complete.

---

## D22 — Named humans are first-class roster assignees

**Status:** superseded by **D40** (2.14.0). Roster assignees removed with `team_inbox` / `Team-Roster.md`.

**Decision:** When `team_inbox` is enabled, human teammates put **themselves** on `docs/Team-Roster.md` with **their own** `role_id` / Name (slug of their name — `alex`, not leftover `human`). Human-TODO stays the inbox of *work*. Assignee is the named person’s slug so follow-ups go to that person. Generic `human` is an **optional leftover bucket** for unsigned human work, and only stamps when that id is Active. Missing Active default → `unassigned` so later *apply defaults to Open* can move the row after a bot or named human self-IDs.

**Do not:** Dump every human onto leftover `human` / treat Human-TODO as the people directory. Do not fallback-stamp `human` for human-gated kinds when no Active row matches. Do not silent-enable `team_inbox` so people can “have a roster.”

---

## D23 — Destination file always; gate only after lock + confirm

**Decision:** Documenting the destination and gating implementation are **two jobs**. **Always create** a lightweight `docs/Product-Vision.md` to start (bootstrap / first live-docs / TEMPLATE_SYNC if missing) on **every** profile, including `build-first`; deepen it when identity is fuzzy, there are multiple stems, or the user asks to *lock product shape*. **`prevent`:** status `draft`; user confirms product shape; Understanding confirm still gates that stem. **`balanced`:** always the file; deepen when 2+ stems / fuzzy whole / *lock product shape*; Understanding rules unchanged. **`build-first`:** file is informative and evolving - **not a gate**. Agents read it for destination; they do **not** wait for confirm before spec/TODO work. *Lock product shape* is the only build-first path that starts a confirm gate (identity fight / whole-product fork). After lock + confirm, do not implement a fighting feature. Unset profile still treats as prevent. Draft source unchanged (D21): peek `docs/reference/` first; do not rebuild from the map. Empty Assumptions is success.

**Do not:** Omit the file on `build-first`. Treat `draft` vision as a coding blocker on `build-first`. Invent Understandings under `build-first`. Invent anti-product quizzes. Rebuild the picture from the Document Map. Turn Master Index §1 into the vision essay. Paste the vision into every Understanding. De-confirm on an additive feature that still fits.

---

## D24 — Route the lesson where it is needed

**Status:** superseded by **D38** (2.12.0) for git/PR session-freshness checks (pack-owned `docs/templates/README.md` warning and parent-only bootstrap stay in force).

**Decision:** A pack lesson that lives only in the playbook where it was discovered is invisible to an agent working from a different playbook. Two field misses (dirty-tree / worktree stale-docs only in TEMPLATE_SYNC A0 + orchestrator-git; do-not-edit-templates only in RULE_INSTALL + TEMPLATE_SYNC) are the same shape: the knowledge existed, the routing did not.

**Where it must live:**

- **Docs as source of truth** depend on this checkout’s `docs/` being current. Session default (always-loaded rule + paved path) runs a cheap `git status` + `git worktree list` **before** treating Master Index / TODOs as current. Sibling worktree with **newer `docs/` content** (`git diff`) or uncommitted sibling `docs/` → hard stop. Ancestry-only (`git log HEAD..<other> -- docs` after squash-merge) is not drift (D26). Dirty **this** tree is a note, not an implement hard stop (A0 stays the overwrite hard stop). Full procedure: `workflow/session-freshness.md`. Host worktrees “stay” is isolation — stay ≠ current.
- **Pack-owned `docs/templates/`** warning lives at `docs/templates/README.md` (where an agent wanders to “fix a rule”), not only in install/sync playbooks.
- **Bootstrap is parent-only** — same as orchestrator. A `docs-bootstrap` harness adapter is installed *by* bootstrap / rule-install, so it cannot exist for the first (and usual) bootstrap ask. Keep `roles/bootstrap.md` as an in-session wrapper; never generate or install `docs-bootstrap` adapters. Sync B deletes leftovers.
- **Docs-overlapping PRs** — live TODO/spec/Understanding are rewritten every session. Two PRs on the same stem conflict even when `src/` files differ. Session default + Grok parent spawn path: list open PRs; add to the PR that already owns that stem’s docs. Do not leave this only in `tools/grok-build.md` (install-only). Orchestrator “do not share files” includes docs.

**Do not:** File the next field lesson only in the playbook that first hit it. Do not treat already-in-a-worktree as proof the docs are current. Do not omit `rules` on a bump that changes the always-loaded session default (installed copies would not get the gate). Do not re-add a `docs-bootstrap` adapter “for completeness.” Do not spawn a new Grok coding agent + PR per successive complaint on a stem that already has an open PR.

---

## D25 — Bugbot reads the PR until ready

**Decision:** Squash-before-ready is **not** required for Bugbot. Bugbot reviews the **PR** (all commits) until the PR is marked ready. Commits that follow ready are tip-only. `milestone-pr` marks ready on the milestone’s existing commits, waits CI/Bugbot, then squash-merges at the forge. **`branch-pr-squash`** stays the one-morning-PR option. A reviewer that **only ever reads HEAD** (another product, or a standing preference) is a write-in: *always squash before mark ready*.

**Do not:** Restore mandatory squash-before-ready “so tip-only bots see the whole cut.” Do not treat forge squash-merge (how the slice lands on default) as the same as rewriting the PR branch before ready.

---

## D26 — Sibling docs drift is content, not ancestry

**Status:** superseded by **D38** (2.12.0). Session-freshness git probe removed; pack is version-control-agnostic.

**Decision:** The session-freshness sibling probe stops and asks on **uncommitted sibling `docs/`** or **`git diff --quiet HEAD <other-HEAD> -- docs` failing**. `git log HEAD..<other-HEAD> -- docs` only **names** commits in a real stop message. Squash-merge (GitHub default; `branch-pr-squash`; standing squash-before-ready) severs ancestry: the worktree is “behind” on the graph and **identical** on `docs/` content. That is not drift. A pre-merge re-check does not catch the state the squash **creates**; the content verdict does.

**Do not:** Verdict sibling drift from `git log HEAD..<other> -- docs` alone. Do not restore “this HEAD lacks `docs/` commits the other tree has” as a hard stop.

---

## D27 — Profile value `ship-first` is renamed `build-first`

**Decision:** The docs-profile mode for typed APIs / CRUD / clear contracts is **`build-first`**. The behavior is unchanged from D3 (spec + TODO, no Understanding gate, not a concession). The old settings value **`ship-first`** is a legacy spelling of the same mode. TEMPLATE_SYNC **B0.1b** (every sync) and Workflow §0.1 (on sight) rewrite `docs_profile.mode` from `ship-first` to `build-first`. Do not re-ask. Do not treat the old value as unset. This is a rename, not a migrate of a chosen profile (D9 still forbids rewriting a set `orchestrator.git.mode`).

**Do not:** Leave live settings on `ship-first`. Do not invent a second mode. Do not frame `build-first` as ceremony-off or for people in a hurry (D3).

---

## D28 — Slash commands are opt-in

**Status:** superseded by **D35** (2.10.0, `/orchestrate` removed) and **D39** (2.13.0, `/sync` replaced by `agent/skills/`).

**Decision:** `optional_rules.slash-commands` is an optional menu for two asks: `/sync` and `/orchestrate`. They point at the same playbooks as the short asks. Missing / unset means ask once (bootstrap Step 3p **F**, sync step 10, rule install). **Decline** is correct when the user would rather just ask. Do not silent-enable except under `sync.mode: auto-all` (same as other unset optionals). Do not add more commands. Cursor, Claude Code, and Copilot get the files. Other tools record the choice and install nothing.

---

## D29 — Repo behavior that is not pack behavior

**Status:** superseded by **D40** (2.14.0). Non-pack repo-behavior rule-or-skill offer removed; `standing.instructions` remains ADT playbook overrides only (D6).

**Decision:** `standing.instructions` stays ADT playbook overrides only (D6). When the user tells the agent **how to act in this repo** and that guideline does **not** change an ADT playbook, the agent **asks once**: an always-on **rule / instruction**, or a **skill** opened when that kind of work comes up. It does not write standing. It does not create the rule or skill before the answer. Product/UI for one stem stays on spec Decisions. **Sync cleanout (2.9.6):** when that version is in catch-up, remove non-pack behavior from standing and ask once per removed bullet: rule, skill, or dropped. Do not leave it in standing until they answer. Do not silent-create under `auto` or `auto-all`.

**Do not:** File repo working guidelines in standing. Do not silent-create a rule or skill. Do not treat “make a rule” as the only home — always-on is the rule, loaded-when-needed is the skill.

---

## D30 — Sticky outcomes

**Decision:** D11 still requires an exercise path on a user-facing stem. D30 adds the sticky row. Each operable Acceptance line has an unchecked `## Outcomes` row. Child tasks stay flat and carry `outcome: <slug>`. Completing the children does not check the outcome or that Acceptance line. Only the outcome audit may check them, and only when a Completed exercise item is a current passing note and the outcome is still open. A passing note uses the stem’s exercise path (UI, CLI, product API, or documented smoke), not a unit-test file, and states what happened for each observable clause in the outcome sentence. A passing note checks the outcome even when other children remain. An outcome already checked stays checked while that note is current. A code change that alters an observable the outcome names, or a human report that the scenario did not hold, unchecks the outcome and Acceptance and adds one Exercise. A copy or typo fix does not. The check waits until after work-verifier pass when that step is in the turn, because the verifier fails a unit that checks the row. Work-verifier compares that one claimed item to the unit’s diff. Warden honesty reopens a checked item the code does not implement. Declining doc-roles does not skip either compare. A falsely checked Acceptance line is unchecked in that same pass. A Completed break note does not spawn a second Exercise in that same pass; it spawns cited follow-ups, unless that write needs an unfinished enabler (D33). An empty High/Medium/Low list while an outcome is open is not stem-drained. The sync pass `optional-todo-outcomes` retrofits existing stems; it does not invent the remaining path from a code diff. Doc-roles are optional. Declining them, and a one-off change with no orchestrator, still run that audit in the parent session before a feature, stem, or outcome is called done, and when the last child or an exercise item just finished. The audit fills the next blank. It is also the only creator of a human-verify playtest, and only after that passing note.

**Do not:** Nest children under a parent checkbox. Do not let a slice check operable Acceptance. Do not treat a unit-test path or a skipped observable as proof. Do not leave an outcome checked after a change to an observable it names, or after a human report that the scenario did not hold. Do not treat warden `clean` plus an open outcome as feature done. Do not skip the audit or the unit compare because doc-roles are declined. Do not let the orchestrator or implementer write a human-verify playtest outside the audit. Do not ask the human to look at an outcome that is still open.

---

## D31 — Completed is not a repair log

**Decision:** `## Completed` records a plotted slice that was finished, and the exercise note that proves an Outcome. An incidental fix — a review patch, a Bugbot finding, a copy or typo change — is already in git. Do not write a new checkbox for it. If that fix changes an observable an Outcome names, the outcome audit unchecks the outcome and adds one Exercise. The sentence on the outcome is why. A copy or typo fix stays checked.

**Do not:** Append a checked row straight into Completed for a fix that was never an open task. Do not delete a plotted slice or an exercise note. Sync pass `optional-todo-completed-cleanout` is the cleanout: it removes a Completed checkbox that git shows was never an open task. A normal warden pass does not purge older rows.

---

## D32 — No interval, no check stamp

**Decision:** `check_mode: always` (and unset `check_mode`) has no check interval. The session fetches upstream `VERSION`, reports in chat, and stops. It does not write `last_checked`, `update_available`, or `upstream_pack_version`, and it does not commit or open a pull request for that check. The rule runs again next session. `check_mode: interval` still writes `last_checked` (and the availability keys) so the next session can skip until `check_interval_days` elapses. That write does not open a pull request. If the user does not opt to update, the stamp goes in the same commit as the session's other changes. If they opt to update, TEMPLATE_SYNC carries settings. Sync still sets `local_pack_version` from local `VERSION`. On sync, no-interval settings drop those three check-log keys inside the pack/stamp commit.

**Do not:** Restore “always set `last_checked`” on a session check. Do not open a pull request for an interval check stamp. Do not commit that stamp by itself when the session has other changes and the user did not opt to update.

---

## D33 — Category enablers

**Decision:** An **enabler** is something a stem’s real results cannot be true without. It is either a category input the user will not think to name (a trading product needs prices) or another portion of this app that must itself be fully functional for the clauses that depend on it. Existence is a lock in **What this is** (spec Overview under build-first). Which source is an Assumption only when two live options have no winner. Fully functional means those sibling outcomes have a current passing exercise, or the live source is actually supplying the input. Other open work on that stem does not keep the block. “The process is running” is not fully functional. While the enabler is unfinished, the dependent must not write any data that needs the enabler’s information. Scores, fills, and “performed badly” are examples, not the boundary. Those rows are bad data: incomplete upstream work looks like a real result. Stop the writes. Leave the TODO open with a blocked-until note. A covering TODO for the enabler on the owning stem is ordinary work, not inventing. A passing note that used a stub, a constant, an empty feed, or an unfinished sibling is not passing. A Completed break note does not add cited follow-ups or a re-run Exercise while that write still needs the unfinished enabler. Source of truth: Workflow §5.6. Sync does not scan live stems to invent enablers.

**Do not:** Quiz “does a trading app need prices?” Do not mark the dependent done because it ran. Do not keep rows written from an unfinished enabler as the result. Do not treat kit-coverage’s “user never named it” ban as permission to omit the enabler. Do not limit the write ban to scores or “performed badly.” Do not file cited-break follow-ups from a break that is the unfinished enabler.

---

## D34 — Current focus is a note

**Status:** superseded by **D35** (2.10.0). The note is gone. Do not restore it as a softer cap.

---

## D35 — Documentation and sync

**Decision:** This pack creates and updates documentation and syncs the pack. A gap the confirmed spec or Understanding already makes obvious is recorded on the spec when it is contract. Human errands stay on `Human-TODO.md`. Docs profile chooses which docs to write (`prevent` / `balanced` / `build-first`). A draft Understanding is not a coding gate. Category inputs stay in **What this is** and on the spec (Dependencies + an Acceptance clause that is false when the input is missing). Kit leftovers stay on the existing spec (D12's "no empty map rows" stands; the covering-TODO list does not). Standing is still ADT playbook overrides only (D6, D29). Supersedes D7, D8, D9, D11, D12's TODO list, D25, D30, D31, and D33's write-ban and TODO follow-ups.

**Do not:** Delete a consumer `*-TODO.md` on sync unless the user explicitly accepts the B0.6 offer (D36). `auto` and `auto-all` are not that acceptance.

---

## D36 — Leftover feature TODOs are an offer

**Decision:** A consumer repo can still have feature `*-TODO.md` files after 2.10.0. When a sync crosses 2.10.1, the step is to offer to delete `*-TODO.md` files under `docs/features/` and `docs/_shared/`, and to say why the pack removed them: an agent that opens a leftover file still sees the old boxes. Sending that offer finishes the step. `sync.mode: auto` and `sync.mode: auto-all` do not answer the offer. Silence does not. The files stay until the user says yes. `docs/Human-TODO.md` is not part of the offer. Source of truth: TEMPLATE_SYNC B0.6.

**Do not:** Delete those files because the mode is `auto-all`. Do not turn the offer into a Live impact tag that auto-executes. Do not treat the cleanout as the step. Do not edit the files while offering. Do not include Human-TODO. Do not offer again after **from** is already ≥ 2.10.1.

---

## D37 — Drop anti-overthinking scope caps and older-model rails

**Decision:** Since 2.11.0, agents start at the workflow index and the matching module or skill, and read another module when the ask needs it. Drop rigid single-module caps (“only the matching module”, “do not load other modules”) and older-model formatting rails that artificially block needed context.

**Do not:** Re-introduce “open only one module” hard caps when a cross-cutting ask genuinely needs a second module.

---

## D38 — Version-control-agnostic pack

**Decision:** Since 2.12.0, the shipped pack contains no git, `gh`, worktree, branch, or pull-request workflow and no session-freshness git probe. Version control and branching belong to the user and the coding harness. Supersedes D24’s git/PR session-freshness checks and D26.

**Do not:** Re-introduce git/PR delivery modes, worktree probes, or `git diff`/`git log` freshness gates into the shipped pack.

---

## D39 — On-demand pack procedures are Agent Skills

**Decision:** Since 2.13.0, on-demand pack procedures live as Agent Skills under `docs/templates/agent/skills/<name>/SKILL.md` (installed into `.cursor/skills/`, `.claude/skills/`, `.github/skills/`, `.grok/skills/`, or the `AGENTS.md` `## Skills` table). Legacy playbook paths (`agent/*.md`, migrated `workflow/*.md`, `roles/*.md`) stay short redirect stubs pointing at the canonical skills. No optional `/sync` slash command is shipped (supersedes D28’s remaining `/sync` command).

**Do not:** Duplicate full skill procedures back into legacy stubs or always-on rules. Do not re-add an optional `/sync` slash command.

---

## D40 — Docs-only separation of concerns

**Decision:** Since 2.14.0, the pack stays strictly focused on documentation and pack sync. Remove `team_inbox` and `Team-Roster.md` (supersedes D19, D20, D22), remove `playtest` from `Human-TODO.md`, remove legacy `optional-todo-*` passes, remove machine setup/verify procedures, and remove the non-pack repo-behavior rule-or-skill offer (supersedes D29; `standing.instructions` remains ADT playbook overrides only). `docs/Tooling.md` is description only (project tools and services). `docs/Human-TODO.md` is one human inbox (`procure`, `decide`, `waiting`); `decide` picks live on the spec Decisions table.

**Do not:** Re-introduce team rosters, `playtest` inbox kinds, machine setup/verify automation, or non-pack rule/skill offers into the docs pack.

---

## D41 — Asymmetric `post-release` profile

**Decision:** `post-release` is a first-class `docs_profile.mode` for established / live applications alongside `prevent`, `build-first`, and `balanced`. It is asymmetric by stem kind: **existing shipped stems** use `Baseline_Spec_Template.md` at `docs/features/<Stem>.md` or `docs/_shared/<Stem>.md` with **no** `-Understanding.md`, and confirmed shipped domains may sit on `Master_Index.md` §3.2 as `Spec: — *(baseline when touched)*` (`Understanding: —`) until non-trivial domain work touches them or the user invokes `adt-baseline` (routine small fixes do not force spec backfilling first). **Net-new capabilities or major re-shapes** in the same repo follow **`balanced`** (same-turn files on disk, `-Understanding.md` when identity is ambiguous / multi-surface / split / *lock shape*), checked against existing baseline invariants and `docs/Product-Vision.md` system-of-record boundaries and *moving from → to* trajectory. Transitioning an existing ADT repo to `post-release` never deletes confirmed specs or Understandings already on disk. Unset `docs_profile.mode` still treats as `prevent` (D13).

**Do not:** Force a day-one bulk spec backfill across untouched shipped domains. Do not invent `-Understanding.md` for existing shipped stems. Do not allow `Spec: — *(baseline when touched)*` map-only rows under `prevent`, `balanced`, `build-first`, or for net-new planned-only ideas.

---

## D42 — Anti-code-parroting baseline specs and Why-Check

**Decision:** `Baseline_Spec_Template.md` (skeleton fill-in blanks per D2) and `adt-baseline` enforce anti-code-parroting: if a fact is visible from type signatures, route attributes, or schema definitions, link the primary entry point and do not restate it. Baseline specs record only what code alone cannot tell a future session — business whys (`Domain Rules & Why`), `Invariants & Load-Bearing Quirks` an agent must not “clean up,” `Cross-Cutting Couplings & Side Effects`, optional `Frozen / Legacy Compatibility ("Tombstones")` that must never be copied or extended, `Decisions`, and `Blast Radius & Non-Obvious Verification`. Baseline specs omit `- [ ] Acceptance` and `In progress` build checklists. `adt-baseline` runs a 0–5 question **Why-Check** (cap 5; zero when ADRs/comments already explain the rule) only for non-obvious magic values, schedules, or workarounds where code shows *what* happens without *why*.

**Do not:** Parrot class, method, route, or column inventories into baseline specs. Do not add pre-ship `- [ ] Acceptance` checklists to `Baseline_Spec_Template.md` or paste teaching essays / `## Instructions for AI Agents` footers into the scaffold (D2). Do not invent a Why-Check quiz when existing docs or comments already state the reason (D17).

---

## D43 — Non-destructive brownfield assimilation and version-control-agnostic reconcile

**Decision:** Onboarding an established repo (`adt-bootstrap` “Assimilate & Map”) indexes existing `docs/decisions/` (preserving non-date-prefixed filenames), `docs/plans/`, `docs/releases/`, external-systems docs, and harness instructions/skills (`AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, skills) by linking them from `Master_Index.md` / `Tooling.md` rather than renaming files or duplicating operational runbooks and build/test scripts into `Tooling.md`. `Tooling_Template.md` adds optional `External consumers & shared contracts` and `Environment & test safety rails` sections for couplings and guardrails not already owned elsewhere. `adt-reconcile` audits named stems against current code and tests on disk and stamps `Last reconciled with code` without requiring `git`, `gh`, commits, or dirty-tree gates (D38); local history or `docs/releases/` is optional context only. When code contradicts a documented load-bearing invariant, tombstone ban, or confirmed boundary, `adt-reconcile` flags the conflict and asks once whether policy changed or code regressed instead of silently overwriting the invariant.

**Do not:** Rename existing ADR files or copy existing build/test/deploy runbooks into `Tooling.md`. Do not require `git` in `adt-reconcile` or run unprompted project-wide reconcile scans at session start. Do not silently overwrite a violated baseline invariant to match broken code.

---

## D44 — Lean always-on rules and no ghosts of retired features

**Decision:** Always-on rules (`Modular_Documentation_Rule.*`, `Template_Update_Check_Rule.*`) stay strictly scoped to: bailout, `skills/README.md` pointer + compact `Adapter` delegation, `Docs profile` summary, runtime-only session invariants, and direct paths to skills/workflow modules (avoiding stale `Workflow §X` double-hops). Do not keep a hardcoded `Route by ask` / `User ask` prompt-phrase table in the always-on rule — agents match asks against `docs/templates/agent/skills/` directly. Setup/bootstrap/sync migration logic, skill-authoring pedagogy (e.g. Understanding lock gate, `Tooling.md` schema, `_shared/` rules), and pack-maintainer-only skills (`adt-generate-role-adapters`) stay in their owning skill or workflow module rather than riding on every turn. When a pack feature or setting is retired, **delete its references outright** from always-on rules, templates, settings examples, and non-sync playbooks instead of leaving "do not use old X anymore" tombstone notes — history lives in `CHANGELOG.md` and `DECISIONS.md`, and live migration for older consumer repos lives exclusively in `adt-template-sync` (`TEMPLATE_SYNC_B.md`).

**Do not:** Re-inflate `Modular_Documentation_Rule.*` with a `User ask` prompt-phrase table, skill procedures, bootstrap/sync edge cases, or maintainer routes. Do not leave "removed/paused/legacy X" warnings in consumer-facing rules or templates when simply deleting X prevents agents from ever considering it.

---

## D45 — Remove `standing.instructions`; migrate existing bullets to harness-native rules or skills on sync

**Decision:** Remove `standing.instructions` (`§0.2`, always-on lookout, settings example key, bootstrap/workflow/help mentions) completely (supersedes D6). Pack preferences use first-class keys in `docs/ADT-settings.yaml` (`docs_profile`, `sync.mode`, `optional_rules`), while custom durable conventions or tweaks belong in a user-owned harness rule (always-on constraint) or Agent Skill (on-demand procedure) — not edits to `docs/templates/` or pack-managed rule/skill copies that sync overwrites. On sync, `TEMPLATE_SYNC_B.md` **B0.7** removes any remaining `standing:` key from `docs/ADT-settings.yaml` and asks once for each non-empty bullet whether to turn it into a rule, a skill (recommending whichever fits better), or drop it — never silently creating files before confirmation (`auto` and `auto-all` are not a yes).

**Do not:** Re-introduce `standing.instructions` or an every-turn standing lookout into always-on rules, `adt-docs-profile`, `ADT-settings.example.yaml`, or bootstrap. Do not silently create rule or skill files during B0.7 without user confirmation, and do not satisfy custom project tweaks by editing pack-owned files under `docs/templates/` or installed `adt-*` copies.

---

## D46 — Consumer skill-install footprint (9 runtime skills) and `*(partial seed)*` single-remark baseline capture

**Decision:** Consumer tool installers (`tools/*.md`) and `TEMPLATE_SYNC_B.md` install only the **9 consumer runtime** `adt-*` skills into `.<tool>/skills/` (and `AGENTS.md` `## Skills`), excluding one-time `adt-bootstrap` (which runs before `adt-rule-install`) and pack-maintainer `adt-generate-role-adapters` (which edits pack-owned `docs/templates/agent/roles/`, D44), and remove leftover installed copies of those two skills on refresh while keeping both under `docs/templates/agent/skills/`. When a user accepts a single-remark non-obvious "why" capture offer on an unbaselined stem (`workflow/decisions.md` #3 — e.g. *"yes, save that"* during a quick fix without asking to baseline the whole stem), the agent creates a minimal `*(partial seed)*` spec from `Baseline_Spec_Template.md` (primary entry points + that remark, `Last reconciled with code: — *(partial seed)*`, and `*(partial seed)*` on `Master_Index.md`) without running a full `adt-baseline` subsystem audit or Why-Check; `adt-baseline` upgrades `*(partial seed)*` specs when non-trivial domain work touches the stem, and `adt-reconcile` does not overwrite `— *(partial seed)*` with a full reconciliation date.

**Do not:** Copy `adt-generate-role-adapters` or `adt-bootstrap` into consumer `.<tool>/skills/` folders or `AGENTS.md` `## Skills` tables, or filter the 9 runtime skills by `docs_profile.mode` (since `post-release` still uses `adt-understanding` / `adt-doc-graduate` for net-new stems). Do not turn a single-remark *"yes, save that"* during a quick fix into a full `adt-baseline` interview, and do not stamp a `YYYY-MM-DD` reconciliation date on a partial seed that has not been baselined.

---

## Public example

[xAIkit](https://github.com/BrianCLowe/xAIkit) used this pack on a typed API (a natural **build-first** fit).
