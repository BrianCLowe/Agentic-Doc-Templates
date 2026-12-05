---
name: adt-docs-profile
description: Suggest, record, or change the docs profile, and apply standing playbook overrides that need a full procedure. Use when docs_profile is unset, the user says set docs profile, or standing instructions need a cleanout or an upgrade.
---

> **Workflow module.** Open from `docs/templates/agent/Modular_Docs_Workflow.md` when docs profile or standing-instructions procedure is needed. Start here; read another module if the ask needs it.

# Docs profile & standing instructions

## 0.1 Docs profile *(ceremony modes)*

**Live setting:** `docs/ADT-settings.yaml` → `docs_profile.mode` (`prevent` | `balanced` | `build-first` | `post-release`). Example: `docs/templates/agent/ADT-settings.example.yaml`.

**Legacy value:** `ship-first` is `build-first`. When you read it, rewrite the setting to `build-first` the same turn (sync does this in TEMPLATE_SYNC **B0.1b**). Do not re-ask. Do not treat it as unset.

| Mode | Default file set on new map row | When to use |
|------|----------------------------------|-------------|
| **`prevent`** | Spec + **Understanding** (`draft`) | **Editors, games, multi-surface / identity-risky products.** Unset -> this mode (do not silent-downgrade those projects). |
| **`balanced`** | Spec; **+ Understanding** when identity is ambiguous / multi-surface / split pressure / user asked | Mid-size / mixed; you accept agent judgment on “needs shape file?” |
| **`build-first`** | Spec only (Understanding **not** required) | **Typed APIs, CRUD, clear contracts.** First-class default for those products — not a concession or “ceremony off.” Also prototypes / fix-forward teams. |
| **`post-release`** | **Existing shipped stems:** baseline spec (`docs/templates/Baseline_Spec_Template.md`, Understanding **not** required; lazy `Spec: — *(baseline when touched)*` allowed on map). **Net-new / reshaped stems:** follow **`balanced`** (files on disk same turn). | **Established / live / post-migration applications** where code and tests already define current behavior, bulk spec backfills would rot, and agents need domain *whys*, load-bearing invariants, hidden couplings, and legacy tombstones. First-class choice alongside `build-first` and `prevent`. |

The profile chooses **which docs to write**. It is not a coding gate. A `draft` Understanding is not confirmed identity; it does not forbid the harness from writing code.

**Asymmetric stem rule (`post-release`):**

- **Existing shipped stems (`baseline`):** write a lean, non-code-parroting baseline spec from `docs/templates/Baseline_Spec_Template.md` at `docs/features/<Stem>.md` or `docs/_shared/<Stem>.md` via `docs/templates/agent/skills/adt-baseline/SKILL.md` (**no** `-Understanding.md`). Confirmed shipped stems may sit on `docs/Master_Index.md` §3.2 as `Spec: — *(baseline when touched)*` (`Understanding: —`) until non-trivial domain work touches them or the user runs `adt-baseline`. Routine small fixes on an unbaselined stem do **not** force spec backfilling first. Audit drift against code via `docs/templates/agent/skills/adt-reconcile/SKILL.md`.
- **Net-new capabilities or major re-shapes** inside that repo: follow **`balanced`** (`docs/templates/Feature_Spec_Template.md` + `-Understanding.md` when identity is ambiguous / multi-surface / split / *lock shape*, same-turn files on disk), checked against existing baseline invariants and `docs/Product-Vision.md` authority/trajectory.

**Always required (all modes):** Master Index + Document Map, **spec** (under `post-release`, confirmed existing shipped stems may stay `Spec: — *(baseline when touched)*` until touched or baselined; net-new stems write their file set the same turn). Human inbox rules (§13) when a human must act. Catalog / decisions remain optional per their own sections.

**Product vision** (`docs/Product-Vision.md` - whole-product end-state): **always create** (all profiles; unset -> prevent). **`prevent`** -> `draft` + user confirms product shape. **`balanced`** -> lightweight; deepen when 2+ stems / fuzzy whole / *lock product shape*. **`build-first`** -> lightweight destination to start; deepen when identity is fuzzy, there are multiple stems, or the user asks to *lock product shape*; **not a gate** until *lock product shape* + confirm. **`post-release`** -> lightweight system-of-record boundaries, active architectural trajectory (*Moving From → To*), and deprecated/sunset surfaces; **not a gate** until *lock product shape* + confirm. Confirmed -> feature work must not fight it. `docs/templates/agent/skills/adt-product-vision/SKILL.md` Section 4.5.

**Unset `docs_profile`:** treat as **`prevent`**. Do **not** invent `build-first` or `post-release` because files are missing.

**Suggest once** *(bootstrap Step 3p preference batch / first "build from reference" / sync B0.4 if still unset)*:

1. Skim `docs/reference/` (if any), top-level repo layout (e.g. established `src/` / `app/` modules, `README.md`, existing `docs/decisions/` or `docs/releases/`), and this conversation. Do not turn a profile suggestion into a full-project audit.
2. Recommend a mode and briefly cite the reference files or repo signals you actually used (path + quote or paraphrase). If onboarding a repo with an established shipped codebase (`src/` / `app/` modules, existing ADRs/releases) rather than greenfield idea exports, recommend **`post-release`**. **Explain all 4 options in plain language** so the user is not guessing labels:
   - **prevent** — “Write Understanding and confirm is/is-not” — competing product identities; “not X”; **editors, games, multi-surface**
   - **build-first** — “Spec only; no Understanding file required” — **typed API / CRUD / clear contract** (the right default there); also prototype/spike; tiny map
   - **balanced** — “Understanding only when identity is fuzzy (multi-surface, not-X, split, or you say lock shape)” — mid-size / mixed signals
   - **post-release** — “Established / live app: lean baseline specs capturing whys, invariants, couplings, and tombstones added lazily when areas are touched (no Understanding on shipped stems, no bulk backfill); net-new or reshaped features use balanced” — **shipped codebases, post-v1 apps, migrations**
3. **Ask once** (bootstrap: inside Step 3p preference batch). Record `docs_profile.mode`, `recorded`, and `source: agent-suggested` or `user`.
4. Re-ask only on explicit *Set docs profile to prevent|balanced|build-first|post-release*.

**Upgrade / downgrade:**

| Change | Behavior |
|--------|----------|
| → **prevent** | Create missing Understandings as `draft` for map rows that lack them; do not wipe specs |
| → **balanced** | Keep existing Understandings; stop requiring new ones when identity is clear |
| → **build-first** | Stop requiring Understanding / confirm; **do not delete** existing `-Understanding.md` files |
| → **post-release** | Keep existing specs and `-Understanding.md` files on disk (**never** delete confirmed history); stop requiring `-Understanding.md` on shipped stems; net-new or reshaped stems follow `balanced`; existing build-time specs may reshape to `docs/templates/Baseline_Spec_Template.md` lazily when touched or via `docs/templates/agent/skills/adt-baseline/SKILL.md` |
| *Lock shape for [Stem]* (any mode) | Draft/update that stem’s Understanding for **that stem** |

---

## 0.2 Standing workflow instructions *(user workflow, not pack enums)*

**Live setting:** `docs/ADT-settings.yaml` → `standing.instructions` (YAML multi-line string). Example: `docs/templates/agent/ADT-settings.example.yaml`.

**Why:** Pack enums (`docs_profile`, `sync.mode`, …) cover known forks. Standing is the escape hatch when the user wants to **override an ADT playbook** (documentation or sync) and no first-class key exists yet. It is **not a scratch pad** for random notes. Do **not** quiz for standing. A docs or sync override the enums do not cover is one standing bullet; do not invent a new settings enum for it.

| Prefer | Use for |
|--------|---------|
| **First-class ADT-settings key** | When an enum/key already exists - set `docs_profile` / `sync.mode` / optionals (do **not** only put it in standing). |
| **`standing.instructions`** | Lasting **overrides of this pack’s playbooks** (docs ceremony, sync, re-ask, file-create) that no key expresses |
| **Spec Decisions (§10)** | Product/UI/interaction prefs for **one stem** (could be “improved away”) |
| **This-turn only** | One-off overrides the user does **not** want durable — apply now; **do not** write standing |
| **Do not write** | Session asides, product thoughts, chat flavor |

**Precedence (highest wins):**

1. **This-turn** explicit user instruction
2. **`standing.instructions`** (when non-empty)
3. Structured ADT-settings enums + pack defaults

**Read:** On documentation and sync paths, if `standing.instructions` is present and non-empty (ignore comment-only example lines), treat bullets as durable **playbook overrides**. Empty / missing = no ceremony — do not invent content.

### LOOKOUT — same-turn capture *(mandatory, playbook overrides only)*

Be on the lookout every turn. Capture **only** when the user is **overriding an ADT playbook** for future sessions — how *this pack* should run docs ceremony, sync, re-ask, or file-create. Same turn:

1. If a **first-class key** fits → update that key in `docs/ADT-settings.yaml` (`recorded` today, `source: user`).
2. Else → **append** one short bullet under `standing.instructions` (create `standing:` if missing). Keep bullets imperative and durable. Do **not** create the key just to have a block.
3. Tell the user in one line that you saved it (path + paraphrase). Do **not** wait for session wrap or “remember that?”
4. Apply it for the rest of the session (and future sessions via the file).

**Also capture** when they correct **pack playbook behavior** mid-run without the word “always” if the intent is durable (“stop asking the docs profile every sync” → the key is already set, so skip the ask).

**Skip** *(do not write standing)*:

- **Do not jot random notes** — session asides, “remember this,” product thoughts, or a dump of chat flavor
- **How to prompt** another model / API / third-party product (xAI, Grok.com, ChatGPT, ...) unless they are changing how an **ADT playbook** in this project should run
- One-off this-run scope ("just this run", "for today only") unless they also say to keep it
- Product/UI polish for a stem → **Decisions** (§10), not standing
- Correcting how you just worked on **product/code** (unless the correction is “stop following playbook X that way”)
- Pure spacing / ephemeral chat flavor
- Inventing standing notes from “vibes” or agent taste
- Duplicating a preference already encoded in a first-class key (update the key; drop redundant standing bullets if obvious)


**Promotion:** When a standing note becomes a common pack feature, upstream may add an enum; users can set the key and delete the standing bullet. Standing remains the escape hatch for playbook overrides.

**Bootstrap:** Do **not** quiz for standing. Skip unless they already stated a playbook override this conversation. Capture-as-you-go is the only path. Missing `standing:` is correct.

**Explicit later:** *Add standing note: …* / *Clear standing instructions* / edit `docs/ADT-settings.yaml` directly. *Add standing note* still means a **playbook override** — do not file prompt-engineering or other-product API style just because they said “remember.”

### Sync relocate *(2.7.25 one-shot — misplaced standing → live docs)*

Run only when the selected changelog catch-up includes **2.7.25** (TEMPLATE_SYNC_B Step B one-shot). Skip if `standing.instructions` is missing, empty, or comment-only examples.

**Open only:** `docs/ADT-settings.yaml` → `standing.instructions`, then **only** the one destination file a misplaced bullet names (below). Do **not** scan the Document Map or live feature/shared folder.

For **each** standing bullet:

1. **Keep** if it **overrides an ADT playbook** (docs ceremony / sync / re-ask / file-create) and no first-class key fits. Sync deletes an `orchestrator:` key (B0.5).
2. **Promote** if a first-class key fits **and that key is unset or already matches** -> **unset:** set that key (`recorded` today, `source: user`) and **delete** the standing bullet. **Already matches:** **delete** the standing bullet (do **not** restamp). If the key is already set to a **different** value -> **keep** the standing bullet; do **not** overwrite `docs_profile` / `sync.mode` or stamp `source: user`.
3. **Move then delete** anything else — do not leave a copy in standing:

| Misplaced bullet | Destination *(create the section/row if missing; do not invent a stem)* |
|------------------|------------------------------------------------------------------------|
| Product/UI / interaction for a **named** Document Map stem | That stem’s spec **Decisions** (1-line row). Fix stale Behavior / Acceptance / Visual in the **same edit** if they still state the old contract |
| How to prompt / call a **named** product API that is a map stem | That stem’s spec **Decisions** (or **Behavior** if that section already holds the call contract) |
| Machine / host tool command that is not pack ceremony | `docs/Tooling.md` |
| Cross-cutting product choice and `docs/decisions/` already exists for it | That decision file (do **not** create a new ADR for a prompt-style aside) |

4. **No named home** (bullet names nothing on the Document Map / Tooling / an existing decision) -> **delete from standing** and list the dropped text in the sync summary. Do **not** invent a map row, Understanding, spec, or `docs/decisions/` file.
5. Tell the user one line per relocated or dropped bullet (old paraphrase → new path, or “dropped, no home”).

**Do not:** invent standing; rewrite playbook-override bullets that already belong; open every spec “just in case”; treat `process-docs-only` as a ban on this one-shot (it bans a live scan, not the named destination).


---
