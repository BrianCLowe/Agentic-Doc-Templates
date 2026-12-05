> **Template reference.** Do not put project-specific content in this file. Copy to `docs/Master_Index.md` for initial setup, or diff against it when syncing template improvements into the live index. Never edit this template unless the user asks you to.
>
> **Agent workflow** (paved path + router into thin modules) lives in [`Modular_Docs_Workflow.md`](templates/agent/Modular_Docs_Workflow.md) — do not duplicate it here.

# [Project Name] — Master Index

**Purpose**: Single entry point for **this project's** documentation — overview, locations, and Document Map. Read only the files relevant to the current task.

**Pack version**: *(set from [`templates/VERSION`](templates/VERSION) on bootstrap / TEMPLATE_SYNC — do not bump this template)*

## 1. Project Overview

[1–3 short paragraphs describing what the project is, its core architecture, and primary goals. Keep it high-level — details live in feature files. Whole-product end-state: [`Product-Vision.md`](Product-Vision.md).]

### 1.1 Project Profile *(optional — fill once)*

| Field | Value |
|-------|--------|
| **Project type** | e.g. game (Unreal) \| web app \| API \| mixed |
| **Stack notes** | e.g. game (Unreal) \| web app \| API |
| **Engine / stack** | e.g. UE 5.4, Next.js, … |
| **Catalog / game extensions** | Use Workflow §7 when list-heavy \| Skip |

The Document Map lists specs. Do not add a TODO column.

## 2. Key Locations & At a Glance

### 2.1 Key Locations

| Path              | Purpose |
|-------------------|---------|
| `README.md`       | Human entry point (what this is, how to run, links here). Agents start at this index, not the README |
| `docs/`           | All specs, architecture, and tracking |
| `docs/_shared/`   | Reusable **project** components used by multiple features (may be empty — do not invent filler) |
| `docs/_shared/assets/` | Screenshots for shared components (linked from the shared **spec** **Visual references**) |
| `docs/features/`  | Feature-specific specs / baseline specs (+ Understanding when the profile requires it; optional sub-indexes) |
| `docs/features/assets/` | Screenshots for features (linked from the feature **spec** **Visual references**) |
| `docs/reference/` | **Recommended:** chat exports (md) of idea threads — also design docs / PRDs / legacy specs. Not living modular docs ([Workflow](templates/agent/Modular_Docs_Workflow.md); tips: [`help/IDEA_CAPTURE_TIPS.md`](templates/help/IDEA_CAPTURE_TIPS.md)) |
| `docs/reference/visuals/` | Optional inspiration screenshots before a feature exists |
| `docs/Tooling.md` | Project tools and services (not package deps) ([`Tooling_Template.md`](templates/Tooling_Template.md)) |
| `docs/Product-Vision.md` | Whole-product end-state picture - is / is not + how the map fits. **Always create** (lightweight to start on `balanced` / `build-first` / `post-release`; deepen when identity is fuzzy, there are multiple stems, or the user asks to *lock product shape*). **`build-first` / `post-release`:** destination, not a gate until *lock product shape* ([`Product_Vision_Template.md`](templates/Product_Vision_Template.md)) |
| `docs/Human-TODO.md` | Human inbox - procure, decide, waiting (agent cannot close from assumptions) ([`Human_TODO_Template.md`](templates/Human_TODO_Template.md)) |
| `docs/decisions/` | Optional cross-cutting decisions ([`Decision_Template.md`](templates/Decision_Template.md)) |
| `docs/templates/` | Upstream template pack — **pack-owned; do not edit; full overwrite on sync** ([`README.md`](templates/README.md)). Scaffolds, `help/`, `agent/` (incl. [`Modular_Docs_Workflow.md`](templates/agent/Modular_Docs_Workflow.md) index, [`skills/`](templates/agent/skills/README.md), [`workflow/`](templates/agent/workflow/README.md), optional [`roles/`](templates/agent/roles/README.md), per-tool [`tools/`](templates/agent/tools/README.md)); also [`VERSION`](templates/VERSION) and [`CHANGELOG.md`](templates/CHANGELOG.md) (Step B scope after sync) |
| `docs/ADT-settings.yaml` | Pack preferences — **docs profile**, **standing.instructions** (playbook overrides, not a notes pad), sync mode, tools, optionals, upstream stamps ([`ADT-settings.example.yaml`](templates/agent/ADT-settings.example.yaml); Workflow [§0.1](templates/agent/skills/adt-docs-profile/SKILL.md#01-docs-profile-ceremony-modes) · [§0.2](templates/agent/skills/adt-docs-profile/SKILL.md#02-standing-workflow-instructions-user-workflow-not-pack-enums)) |
| `src/` / `backend/` / `frontend/` | Actual code (reference only) |

### 2.2 At a Glance *(pointers — full rules in the workflow)*

| Topic | Where the rule lives |
|-------|----------------------|
| **Docs profile** | `docs/ADT-settings.yaml` → `docs_profile.mode`. **`prevent`** = editors / games / multi-surface (default if unset). **`build-first`** = typed APIs / CRUD. **`balanced`** = mixed. **`post-release`** = established / live apps (existing stems = baseline spec, lazy `— *(baseline when touched)*` allowed; net-new = `balanced`). [§0.1](templates/agent/skills/adt-docs-profile/SKILL.md#01-docs-profile-ceremony-modes) |
| **File layout / kit leftovers** | Flat sibling files; no map-only planned rows; leftovers stay on the existing spec. Do not create `*-TODO.md`. [§0](templates/agent/workflow/naming-layout.md#0-naming--file-layout-read-before-creating-files) |
| **Understanding / Spec** | Shape vs contract ([§4](templates/agent/skills/adt-understanding/SKILL.md#4-understanding-features--shared) · [§2](templates/agent/skills/adt-doc-graduate/SKILL.md)); shipped stems on `post-release` use [`Baseline_Spec_Template.md`](templates/Baseline_Spec_Template.md) ([`adt-baseline`](templates/agent/skills/adt-baseline/SKILL.md) · [`adt-reconcile`](templates/agent/skills/adt-reconcile/SKILL.md)). |
| **Shared** | Only when actually shared. Same note types as features unless the user excepted them in §3.0. [§1](templates/agent/workflow/shared-components.md#1-shared-components--foundation-vs-consumption) |
| **Product vision** | [`Product-Vision.md`](Product-Vision.md) — whole-product end-state; feature Understandings must fit a **confirmed** vision. [§4.5](templates/agent/skills/adt-product-vision/SKILL.md#45-product-vision) |
| **Human inbox / Tooling** | [`Human-TODO.md`](Human-TODO.md) - [`Tooling.md`](Tooling.md) |
| **Size / split** | Split when a file is bloated. [§8](templates/agent/workflow/extensions.md#8-how-to-split-a-large-document) |

Do **not** paste playbook procedure into this table. Compaction: re-open the [workflow index](templates/agent/Modular_Docs_Workflow.md), then the matching skill or module; read another if the ask needs it.

## 3. Document Map

### 3.0 Note-type exceptions *(registry)*

Record **only** omissions the **user explicitly requested**. Agents must **not** invent exceptions to match incomplete docs, save time, or “leave for later.”

| Component / Feature | Omitted note types | Recorded |
|---------------------|-------------------|----------|
| *(example)* BlockEditor | Understanding | 2026-06-15 — **user said** “no Understanding file for BlockEditor” |
| [Add rows only after user excepts] | | |

**Default file set when adding a row (same turn, on disk)** — no map-only “planned” rows for `prevent` / `balanced` / `build-first` and net-new stems: Spec; **Understanding** per `docs_profile`; Catalog when that work applies. Under **`post-release`**, confirmed shipped domains may use `Spec: — *(baseline when touched)*` (`Understanding: —`) until seeded via [`adt-baseline`](templates/agent/skills/adt-baseline/SKILL.md). Do not create `*-TODO.md`. [§0](templates/agent/workflow/naming-layout.md#0-naming--file-layout-read-before-creating-files) · [§0.1](templates/agent/skills/adt-docs-profile/SKILL.md#01-docs-profile-ceremony-modes).

### 3.1 Shared / Core Components

Leave this table **empty** (or with a single “*(none yet)*” note) unless a piece is truly shared across features. Do not invent rows or park engine/framework overviews here.

| Component | Maturity | Spec | Understanding | Catalog |
|-----------|----------|------|---------------|---------|
| *(example — only if actually shared)* BlockEditor | draft | [_shared/BlockEditor.md](_shared/BlockEditor.md) | [_shared/BlockEditor-Understanding.md](_shared/BlockEditor-Understanding.md) | — |

**Maturity** (shared only): `draft` · `usable` · `stable`. Use **Catalog** when a shared piece has a row registry; otherwise `—`.

### 3.2 Features & Modules

| Feature          | Spec / Index                                      | Understanding | Catalog |
|------------------|---------------------------------------------------|---------------|---------|
| Main Workspace   | [features/MainWorkspace.md](features/MainWorkspace.md) | [features/MainWorkspace-Understanding.md](features/MainWorkspace-Understanding.md) | — |
| Diff Workflow    | [features/DiffWorkflow.md](features/DiffWorkflow.md)     | [features/DiffWorkflow-Understanding.md](features/DiffWorkflow-Understanding.md) | — |
| World Building   | [features/WorldBuilding-Index.md](...) *(sub-index)* | [features/WorldBuilding-Understanding.md](...) | — |
| [Add more rows as needed] | | | |

*Under **`post-release`**, confirmed shipped domains not yet seeded may list primary code path + `— *(baseline when touched)*` in **Spec / Index** and `—` in **Understanding**.*

### 3.3 Project-Level Work

| Area          | File |
|---------------|------|
| **Human inbox** (procure, decide, waiting) | [Human-TODO.md](Human-TODO.md) |

### 3.4 Reference, Decisions, Tooling & Legacy

| Document | Description |
|----------|-------------|
| [Product-Vision.md](Product-Vision.md) | Whole-product end-state — is / is not + one picture the map must fit ([`Product_Vision_Template.md`](templates/Product_Vision_Template.md)) |
| [Human-TODO.md](Human-TODO.md) | Human inbox - agent writes rows; you complete / give feedback in chat ([`Human_TODO_Template.md`](templates/Human_TODO_Template.md)) |
| [Tooling.md](Tooling.md) | Project tools and services ([`Tooling_Template.md`](templates/Tooling_Template.md)) |
| [decisions/](decisions/) | Optional cross-cutting decision files ([`Decision_Template.md`](templates/Decision_Template.md)) |
| [reference/LegacySpec.md](reference/LegacySpec.md) | Older detailed spec (read only when needed) |

## 4. Quick Start

1. Read this file; find the feature or shared component in **Section 3 Document Map**.
2. Follow **[`templates/agent/Modular_Docs_Workflow.md`](templates/agent/Modular_Docs_Workflow.md)** (paved path) — Which docs in [`workflow/implement.md`](templates/agent/workflow/implement.md) when needed.
3. If this session changed shape or contract, update the Understanding and/or spec.

**Agents:** The installed modular documentation rule is a short checklist; procedure is the workflow **index**, then the matching skill or module under `templates/agent/skills/` or `templates/agent/workflow/`; read another if the ask needs it.
