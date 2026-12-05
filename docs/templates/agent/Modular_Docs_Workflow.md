> **Agent workflow index.** Paved path + router into thin modules under [`workflow/`](workflow/README.md). Sync from upstream; do **not** copy wholesale into `docs/Master_Index.md`. The live index links here; agent rules summarize and point here. Start with the matching module; read another if you need it.

Procedures that run on demand are skills: [`skills/README.md`](skills/README.md).

# Modular Documentation — Agent Workflow

**Pack version:** read [`VERSION`](../VERSION) (`pack-version`). Do not copy the number into this file. Live Master Index is stamped on bootstrap / TEMPLATE_SYNC.

**Design intent:** Short user asks go to the matching skill under [`skills/`](skills/README.md) (`adt-bootstrap`, `adt-template-sync`, `adt-template-update-check`, `adt-rule-install` -> `tools/<key>.md`, `adt-understanding`, `adt-doc-graduate`, `adt-baseline`, `adt-reconcile`, `adt-product-vision`, `adt-docs-profile`), or this index -> the matching workflow module. Start there; read another module if the ask needs it. Live scaffolds are fill-in blanks; teaching lives in [`../help/SCAFFOLDS.md`](../help/SCAFFOLDS.md) and the module or skill you open.

**Compaction / new session / memory loss:** If you cannot recall the paved path, **re-open this index**, then the matching router module (read another if the ask needs it). Do not reconstruct procedure from a live Understanding or spec or from chat memory.

**Docs profile:** `docs/ADT-settings.yaml` → `docs_profile.mode` — which docs to write. **`build-first`** = typed APIs / CRUD. **`prevent`** = editors / games / multi-surface (default if unset). **`balanced`** = mixed. **`post-release`** = established / live apps (existing shipped stems = baseline spec, lazy `— *(baseline when touched)*` allowed, no Understanding; net-new / reshaped = `balanced`). Full rules → [`skills/adt-docs-profile/SKILL.md`](skills/adt-docs-profile/SKILL.md#01-docs-profile-ceremony-modes). Never silent-downgrade a project full of Understandings. Not a coding gate.

**Optional roles:** [`roles/`](roles/README.md) — never always-on; parent spawns when adapters exist, else playbook in-session. **Bootstrap** = parent only ([`skills/adt-bootstrap/SKILL.md`](skills/adt-bootstrap/SKILL.md)). Documentation roles only: Understanding author, doc graduate, baseline author, doc reconcile, template sync.

---

## Paved path *(default — prefer this)*

Use when the stem is already **ready** under the docs profile and scope is unchanged:

1. Read `docs/ADT-settings.yaml` -> `docs_profile.mode` (else **prevent**); **`standing.instructions` if non-empty**
2. [`Master_Index.md`](../../Master_Index.md): start with Sections 1-3 (map and overview), then open the stem you are changing. Read later sections if they are relevant. Read [`Product-Vision.md`](../../Product-Vision.md) (especially when `confirmed`)
3. That stem's spec and Understanding *(if any)*. On baseline specs, respect `Invariants & Load-Bearing Quirks` and `Tombstones` (do not block routine small fixes on `— *(baseline when touched)*` rows). Record a gap those docs already make obvious on the spec when it is contract. Document only features that fit a **confirmed** product vision

**Docs on a new stem:**

| Profile | Files |
|---------|--------|
| **`prevent`** | Spec + Understanding |
| **`balanced`** | Spec; Understanding when identity is ambiguous |
| **`build-first`** | Spec. Draft Product-Vision is not a documentation gate |
| **`post-release`** | Existing shipped stem: Baseline spec (lazy `— *(baseline when touched)*` allowed; no Understanding). Net-new / reshaped stem: `balanced`. Draft Product-Vision is not a documentation gate |

**Additive vs shape (one line):** On a `confirmed` Understanding, a new research angle / extra behavior / edge case that still fits **is / is not** → **spec**, keep `confirmed`. De-confirm / re-draft **only** on a significant shape change — full rule in [`skills/adt-understanding/SKILL.md`](skills/adt-understanding/SKILL.md#4-understanding-features--shared).

**Same-turn prefs:** Product/UI correction that could be "improved away" -> spec **Decisions** ([`workflow/decisions.md`](workflow/decisions.md)). **Override an ADT playbook** (no first-class key) -> standing ([`skills/adt-docs-profile/SKILL.md`](skills/adt-docs-profile/SKILL.md#02-standing-workflow-instructions-user-workflow-not-pack-enums)). How to act in this project that is **not** a pack playbook does not go into standing. Do not jot random notes into standing.

---

## Router - matching module per ask

| Situation | Start with |
|-----------|------------|
| Docs profile unset / suggest / upgrade | [`skills/adt-docs-profile/SKILL.md`](skills/adt-docs-profile/SKILL.md#01-docs-profile-ceremony-modes) (§0.1) |
| Standing / playbook-override LOOKOUT | [`skills/adt-docs-profile/SKILL.md`](skills/adt-docs-profile/SKILL.md#02-standing-workflow-instructions-user-workflow-not-pack-enums) (§0.2) |
| Creating files / new Document Map row / split stem / inventory vs new row | [`workflow/naming-layout.md`](workflow/naming-layout.md) (§0) |
| `_shared/` vs feature | [`workflow/shared-components.md`](workflow/shared-components.md) (Section 1) |
| Draft / revise Understanding · de-confirm gate · lock gate · assumption clean-out · relocate | [`skills/adt-understanding/SKILL.md`](skills/adt-understanding/SKILL.md#4-understanding-features--shared) (§4) |
| Whole-product vision / end-state picture / product vs feature fight | [`skills/adt-product-vision/SKILL.md`](skills/adt-product-vision/SKILL.md#45-product-vision) (§4.5) |
| Graduate confirmed shape → durable spec | [`skills/adt-doc-graduate/SKILL.md`](skills/adt-doc-graduate/SKILL.md) (§2) |
| Draft / refresh baseline spec for an existing shipped stem · anti-code-parroting · Why-Check | [`skills/adt-baseline/SKILL.md`](skills/adt-baseline/SKILL.md) |
| Reconcile specs / baseline invariants against code | [`skills/adt-reconcile/SKILL.md`](skills/adt-reconcile/SKILL.md) |
| Which docs to open for a stem | [`workflow/implement.md`](workflow/implement.md) (§3) |
| Spec Decisions (product/UI) | [`workflow/decisions.md`](workflow/decisions.md) (§10) |
| Keep the tooling and services doc accurate | [`workflow/tooling.md`](workflow/tooling.md) (Section 11) |
| Human inbox | [`workflow/human-todo.md`](workflow/human-todo.md) (Section 13) |
| Catalog companions · sub-index · split large doc · Mermaid · game note | [`workflow/extensions.md`](workflow/extensions.md) (§6–9 · §12) |
| User asks "how does the workflow work?" | This index, then the matching module; read another if they need depth |

Module list for maintainers: [`workflow/README.md`](workflow/README.md).


---

## Compatibility anchors *(deep links → modules)*

Older Master Index / help links land on these headings. Prefer the router table above for new work.

### 0.1 Docs profile *(ceremony modes)*

Full procedure: [`skills/adt-docs-profile/SKILL.md`](skills/adt-docs-profile/SKILL.md#01-docs-profile-ceremony-modes).

### 0.2 Standing workflow instructions *(user workflow, not pack enums)*

Full procedure: [`skills/adt-docs-profile/SKILL.md`](skills/adt-docs-profile/SKILL.md#02-standing-workflow-instructions-user-workflow-not-pack-enums).

### 0. Naming & file layout *(read before creating files)*

Full procedure: [`workflow/naming-layout.md`](workflow/naming-layout.md#0-naming--file-layout-read-before-creating-files).

### 1. Shared Components — Foundation vs Consumption

Full procedure: [`workflow/shared-components.md`](workflow/shared-components.md#1-shared-components--foundation-vs-consumption).

### 2. Understanding → Spec graduation

Full procedure: [`skills/adt-doc-graduate/SKILL.md`](skills/adt-doc-graduate/SKILL.md).

### 3. Quick Start — Working on Any Task

Paved path is above. Which docs: [`workflow/implement.md`](workflow/implement.md#3-quick-start--working-on-any-task).

### 4. Understanding (Features & Shared)

Full procedure (incl. **de-confirm gate** + **lock gate**): [`skills/adt-understanding/SKILL.md`](skills/adt-understanding/SKILL.md#4-understanding-features--shared).

### 5. Feature TODO files on sync

A sync that crosses 2.10.1 offers to delete feature and shared `*-TODO.md` files and says why ([`TEMPLATE_SYNC_B.md`](skills/adt-template-sync/TEMPLATE_SYNC_B.md#cleanout) B0.6 Cleanout). That offer is the step: the files are deleted only after the user says yes, and `auto-all` is not a yes. `Human-TODO.md` stays. A later yes opens that Cleanout, builds the B0.6 list, then deletes those paths, and does not start a template sync.

### 7.1 Catalog companions *(list-heavy content)*

See [`workflow/extensions.md`](workflow/extensions.md#71-catalog-companions-list-heavy-content).

### 8. How to Split a Large Document

See [`workflow/extensions.md`](workflow/extensions.md#8-how-to-split-a-large-document).

### 10. Decisions *(lightweight)*

See [`workflow/decisions.md`](workflow/decisions.md#10-decisions-lightweight).

### 11. Tooling *(project tools and services)*

See [`workflow/tooling.md`](workflow/tooling.md#11-tooling-project-tools-and-services).

### 4.5 Product vision *(whole-product end-state)*

See [`skills/adt-product-vision/SKILL.md`](skills/adt-product-vision/SKILL.md#45-product-vision). Create on **all** profiles (lightweight to start on `balanced` / `build-first` / `post-release`; deepen when identity is fuzzy, there are multiple stems, or the user asks to *lock product shape*). **`build-first`** / **`post-release`:** not a gate until *lock product shape*.

### 13. Human TODO *(inbox — needs a human)*

See [`workflow/human-todo.md`](workflow/human-todo.md#13-human-todo-inbox--needs-a-human).

---

## Instructions for AI Agents

- **Master_Index.md** = *what this project is* and *where files live*.
- **Product-Vision.md** = *the whole-product end-state* — [`skills/adt-product-vision/SKILL.md`](skills/adt-product-vision/SKILL.md). Feature map alone is not identity. **`build-first`** / **`post-release`:** destination / trajectory, not a gate.
- **This file** = *how to work*: paved path first; then the matching module from the router.
- **Tooling.md** = *the project's tools and the services the app consumes* (not package deps) - [`workflow/tooling.md`](workflow/tooling.md).
- **`Human-TODO.md`** = *what only a human can close* - [`workflow/human-todo.md`](workflow/human-todo.md).
- The installed agent rule ([`Modular_Documentation_Rule.mdc`](Modular_Documentation_Rule.mdc)) is a short checklist - open this index when creating files, which docs to open, graduation, profile/standing questions, or the user asks about procedure; then start with the named module.
