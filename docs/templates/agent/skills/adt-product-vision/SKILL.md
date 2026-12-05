---
name: adt-product-vision
description: Draft or lock the whole-product end-state picture. Use when the user says lock product shape, draft Product-Vision, or the product vision is missing or fights a feature.
---

> **Workflow module.** Open from `docs/templates/agent/Modular_Docs_Workflow.md` when drafting or confirming **whole-product** identity / the end-state picture. Feature is / is not stays in `docs/templates/agent/skills/adt-understanding/SKILL.md` §4.

# Product vision *(whole-product end-state)*

## 4.5 Product vision

Live file: **`docs/Product-Vision.md`** (from `docs/templates/Product_Vision_Template.md`).

The Document Map + per-feature Understandings can be complete and still miss **what the product is**. This file is the cohesive **end-state picture** — one target the stems must fit. It is **not** a second spec, **not** a feature checklist, and **not** Master Index §1 (that stays a short overview + map).

**Lock gate** (obvious defaults vs real forks; examples are not the target): `docs/templates/agent/skills/adt-understanding/SKILL.md` §4. Do not restate it here. Empty Assumptions is success.

### When to create

| Profile | Create `Product-Vision.md` | Confirm & conflicts |
|---------|----------------------------|---------------------|
| **`prevent`** | **Always** at bootstrap / first live-docs (even one stem). Status starts `draft`; user confirms product shape. | Feature Understanding confirm still settles that stem's shape. A feature that fights a **confirmed** vision is a shape fight to resolve in the docs. |
| **`balanced`** | **Always** create a **lightweight** file to start. Deepen when identity is fuzzy, there are multiple stems, or the user asks to *lock product shape*. | Unchanged: Understanding only when identity is fuzzy / user locks a stem. Draft vision is **not** a coding gate. |
| **`build-first`** | **Always** create a **lightweight** file to start at bootstrap / first live-docs (and on TEMPLATE_SYNC if missing). Deepen when identity is fuzzy, there are multiple stems, or the user asks to *lock product shape*. | **Not a gate.** File is informative and evolving. A `draft` vision is the destination, not a pending confirm. The spec is the contract. *Lock product shape* only when a change needs explicit confirmation (identity fight, whole-product fork). After lock + confirm, a feature that fights it is a shape fight to resolve in the docs. |
| **`post-release`** | **Always** create a **lightweight** file to start at bootstrap / first live-docs (and on TEMPLATE_SYNC if missing). Deepen when boundaries or architectural trajectory shift, or the user asks to *lock product shape*. | **Not a gate.** Destination and trajectory reference until *lock product shape* + confirm. After lock + confirm, net-new or existing changes that fight a confirmed vision or its architectural trajectory are flagged as a shape fight to resolve in the docs. |

**Unset profile → prevent** → create + confirm gate. Destination file is created **without** *lock product shape*.

If the file is missing → create from the template and draft per **Draft source** below.

### Draft source *(sync / bootstrap — do not rebuild from the map)*

The feature map is **what exists**, not **what the product is**. Building the end-state picture by summarizing Document Map rows / feature Understandings / specs is the miss this file exists to prevent.

**When drafting or filling a missing `Product-Vision.md` (TEMPLATE_SYNC Step B, bootstrap Step 3v, first live-docs, *lock product shape*):**

1. **Peek `docs/reference/` first** if that folder has files. List names. Open **idea / identity** sources - chat exports, PRDs, "what this is" notes. If there are many files, prefer the newest identity / idea sources (or ones the user pointed at); skip vendor and API dumps unless they define the product. On **`post-release`** (established apps), also peek `README.md`, `docs/decisions/`, and migration/architecture notes on disk. Do **not** skip `docs/reference/` because the map looks complete. Do **not** inventory the whole project.
2. Draft **What this product is / is NOT** + **End-state picture** from those files + this-turn conversation. Lock obvious defaults. Examples in `reference/` are **not** the target unless the user clearly set them as the target (`docs/templates/agent/skills/adt-understanding/SKILL.md`). Empty Assumptions is success.
3. **Then** fill **How the map fits** from **existing** Document Map rows only (one line each). The map is the **fit** table, not the source of the picture. Do not invent stems.

**Do not:** Reconstruct the vision from Master Index §3 + `*-Understanding.md` + specs alone. Do not write a feature-checklist “end-state.” Do not skip `reference/` when it has idea threads.

### Shape sections only

| Section | Put here | Do not put here |
|---------|----------|-----------------|
| **What this product is** | Whole-product category, who it is for, metaphor, “feels like” as **one** thing | Per-feature flows, APIs, acceptance, module diagrams |
| **What this product is NOT** | Wrong **product** category / whole-product surface | “Not built yet,” phased backlog, one feature’s is-not |
| **End-state picture** | One cohesive image when the product is **whole** — one sitting, one product feel (and on `post-release`, active *Moving From → To* architectural trajectory + sunset surfaces; see below) | Feature checklist, greenfield "MVP → later rewrite" deferral, dated sprint/ticket roadmap |
| **How the map fits** | Each **existing** stem → one-line role in the whole | New map rows, foundation task lists, copy of every Understanding |
| **Assumptions** | Real whole-product forks only | Invented quizzes, examples-as-target |
| **Confirmed with user** | Date + what they confirmed or corrected | Relocated contract prose |

**End-state picture is the point.** If is / is not is filled but the picture is a bullet list of features, the file failed. Rewrite until a stranger could see **one product**, not a kit.

### Post-release framing *(established apps)*

Under `docs_profile.mode: post-release`, keep the exact headings in `docs/templates/Product_Vision_Template.md` without renaming them, and use them to anchor a live codebase:

- **`What this product is` / `What this product is NOT`**: **System-of-record boundaries** — what data, workflows, and domain state this app authoritatively owns vs. what it mirrors, caches, or hands off to external systems.
- **`End-state picture`**: **Active architectural trajectory ("Moving From → To")** so agents do not pattern-match legacy survivals backward, plus **Deprecated / sunset surfaces** kept in maintenance or read-only mode that new work must not copy or extend.
- **Draft source on `post-release`**: peek `README.md`, `docs/decisions/`, migration/architecture notes, and `docs/reference/` (if present), plus conversation context; then fill **How the map fits** from confirmed Document Map stems (including lazy `Spec: — *(baseline when touched)*` rows).

### Status & confirm

- A `draft` Understanding is not a coding gate (`docs/templates/agent/skills/adt-docs-profile/SKILL.md`). Product vision `draft` does **not** add a second hard coding gate.
- **`build-first`:** a `draft` vision is destination-only; the spec is the contract and no confirm is pending.
- **`post-release`:** a `draft` vision is destination and trajectory context (not a gate until *lock product shape* + confirm). Once **confirmed**, net-new or existing changes that fight system-of-record boundaries, reverse the *Moving From → To* trajectory, or extend sunset surfaces are flagged in the docs.
- **`confirmed` product vision** (after *lock product shape* + user confirm, or prevent's confirm): the whole-product shape is settled. A feature (or a feature Understanding) that **fights** it is a shape fight to resolve in the docs first: update the feature, or de-confirm the vision if the **whole product** changed.
- **`prevent` `draft` / missing:** draft the same turn you bootstrap / first live-docs. Ask the user to confirm **product** shape (is / is not + end-state picture). Do not invent Assumption quizzes.
- **`balanced` `draft`:** deepen when 2+ stems / fuzzy whole / *lock product shape*. Do not invent quizzes.
- De-confirm product vision **only** on a significant **whole-product** identity change. Adding a feature that still fits the picture is **not** a de-confirm.

### Feature Understanding vs this file

| File | Job |
|------|-----|
| `Product-Vision.md` | The **whole** — end-state picture + product is / is not |
| `*-Understanding.md` | **One stem** — must fit the vision when the vision is confirmed |
| Master Index §1 | Short overview + map — not the end-state essay |
| Feature spec | Contract for that stem |

Do **not** paste the product vision into every Understanding. One line in a feature is / is not is enough when it inherits (“this stem is the X surface of [product]”).

### Stale picture

When the user changes what the **whole product** is (or a stem’s role in the whole), update **this file** the same turn. Refresh **How the map fits** when Document Map rows are added/split/removed. Do not leave yesterday’s end-state.

### Phrases

*Lock product shape* — confirm / freeze the vision (gate starts). Destination file is created without this phrase.

Also: *Draft the product vision / end-state picture* · *What’s the product vision?* · *The product is one [X], not a pile of [Y]*

---
