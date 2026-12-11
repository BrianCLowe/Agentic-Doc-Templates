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

1. Read `docs/ADT-settings.yaml` (`docs_profile.mode`; else **prevent**) and [`Master_Index.md`](../../Master_Index.md) (§1–3) together, then open the stem you are changing. Open [`Product-Vision.md`](../../Product-Vision.md) when adding, scoping, or reshaping features (or checking product boundaries/trajectory)
2. That stem's spec and Understanding *(if any)*. On baseline specs, respect `Invariants & Load-Bearing Quirks` and `Tombstones` (do not block routine small fixes on `— *(baseline when touched)*` or `*(partial seed)*` rows). Record a gap those docs already make obvious on the spec when it is contract. Document only features that fit a **confirmed** product vision

**Docs on a new stem:**

| Profile | Files |
|---------|--------|
| **`prevent`** | Spec + Understanding |
| **`balanced`** | Spec; Understanding when identity is ambiguous |
| **`build-first`** | Spec. Draft Product-Vision is not a documentation gate |
| **`post-release`** | Existing shipped stem: Baseline spec (lazy `— *(baseline when touched)*` allowed; no Understanding). Net-new / reshaped stem: `balanced`. Draft Product-Vision is not a documentation gate |

**Additive vs shape (one line):** On a `confirmed` Understanding, a new research angle / extra behavior / edge case that still fits **is / is not** → **spec**, keep `confirmed`. De-confirm / re-draft **only** on a significant shape change — full rule in [`skills/adt-understanding/SKILL.md`](skills/adt-understanding/SKILL.md#4-understanding-features--shared).

**Same-turn Decisions & "why":** Preference correction or non-obvious "why" / intentional quirk a future session might mistake for a bug -> spec **Decisions** (or baseline spec's **Domain Rules & Why** / **Invariants** / **Tombstones**) same turn ([`workflow/decisions.md`](workflow/decisions.md)).

---

## Router - matching module per ask

| Situation | Start with |
|-----------|------------|
| Docs profile unset / suggest / upgrade | [`skills/adt-docs-profile/SKILL.md`](skills/adt-docs-profile/SKILL.md#01-docs-profile-ceremony-modes) (§0.1) |
| Creating files / new Document Map row / split stem / inventory vs new row | [`workflow/naming-layout.md`](workflow/naming-layout.md) (§0) |
| `_shared/` vs feature | [`workflow/shared-components.md`](workflow/shared-components.md) (Section 1) |
| Draft / revise Understanding · de-confirm gate · lock gate · assumption clean-out · relocate | [`skills/adt-understanding/SKILL.md`](skills/adt-understanding/SKILL.md#4-understanding-features--shared) (§4) |
| Whole-product vision / end-state picture / product vs feature fight | [`skills/adt-product-vision/SKILL.md`](skills/adt-product-vision/SKILL.md#45-product-vision) (§4.5) |
| Graduate confirmed shape → durable spec | [`skills/adt-doc-graduate/SKILL.md`](skills/adt-doc-graduate/SKILL.md) (§2) |
| Draft / refresh baseline spec for an existing shipped stem · anti-code-parroting · Why-Check | [`skills/adt-baseline/SKILL.md`](skills/adt-baseline/SKILL.md) |
| Reconcile specs / baseline invariants against code | [`skills/adt-reconcile/SKILL.md`](skills/adt-reconcile/SKILL.md) |
| Yes to cleaning leftover feature `*-TODO.md` files (post-2.10.1 sync offer; `auto-all` is not a yes; `Human-TODO.md` stays) | [`skills/adt-template-sync/TEMPLATE_SYNC_B.md#cleanout`](skills/adt-template-sync/TEMPLATE_SYNC_B.md#cleanout) (**B0.6 Cleanout** — does not start a template sync) |
| Which docs to open for a stem | [`workflow/implement.md`](workflow/implement.md) (§3) |
| Spec Decisions (prefs & non-obvious "why" / quirks) | [`workflow/decisions.md`](workflow/decisions.md) (§10) |
| Keep the tooling and services doc accurate | [`workflow/tooling.md`](workflow/tooling.md) (Section 11) |
| Human inbox | [`workflow/human-todo.md`](workflow/human-todo.md) (Section 13) |
| Catalog companions · sub-index · split large doc · Mermaid · game note | [`workflow/extensions.md`](workflow/extensions.md) (§6–9 · §12) |
| User asks "how does the workflow work?" | This index, then the matching module; read another if they need depth |

Module list for maintainers: [`workflow/README.md`](workflow/README.md).

---

## Instructions for AI Agents

- **Master_Index.md** = *what this project is* and *where files live*.
- **Product-Vision.md** = *the whole-product end-state* — [`skills/adt-product-vision/SKILL.md`](skills/adt-product-vision/SKILL.md). Feature map alone is not identity. **`build-first`** / **`post-release`:** destination / trajectory, not a gate.
- **This file** = *how to work*: paved path first; then the matching module from the router.
- **Tooling.md** = *the project's tools and the services the app consumes* (not package deps) - [`workflow/tooling.md`](workflow/tooling.md).
- **`Human-TODO.md`** = *what only a human can close* - [`workflow/human-todo.md`](workflow/human-todo.md).
- The installed agent rule ([`Modular_Documentation_Rule.mdc`](Modular_Documentation_Rule.mdc)) is a short checklist — open the matching skill/workflow module directly, or start at this index when context is thin.
