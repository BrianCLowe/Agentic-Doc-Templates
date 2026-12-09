> **Workflow module.** Open from the [workflow index](../Modular_Docs_Workflow.md) when creating files or Document Map rows. Start here; read another module if the ask needs it.

# Naming & file layout

## 0. Naming & file layout *(read before creating files)*

**Layout:** **Flat sibling files** in `docs/features/` and `docs/_shared/` — one **file set** per feature or shared component. Match the **Document Map** paths in `Master_Index.md` §3.

| Kind | Create this path |
|------|------------------|
| Feature spec | `docs/features/FeatureName.md` |
| Feature Understanding | `docs/features/FeatureName-Understanding.md` |
| Feature Catalog *(optional — §7 / list-heavy)* | `docs/features/FeatureName-Catalog.md` |
| Shared spec | `docs/_shared/ComponentName.md` |
| Shared Understanding | `docs/_shared/ComponentName-Understanding.md` |
| Shared Catalog *(optional)* | `docs/_shared/ComponentName-Catalog.md` |
| Baseline spec (`post-release` shipped stem) | `docs/features/FeatureName.md` or `docs/_shared/ComponentName.md` (from [`Baseline_Spec_Template.md`](../../Baseline_Spec_Template.md) — same flat path) |
| Sub-index *(large feature only)* | `docs/features/FeatureName-Index.md` |
| Screenshots | `docs/features/assets/…` or `docs/_shared/assets/…` |
| Product vision *(whole-product end-state)* | `docs/Product-Vision.md` - **always create** (lightweight to start on `balanced` / `build-first` / `post-release`; deepen when identity is fuzzy, there are multiple stems, or the user asks to *lock product shape*). **`build-first`** / **`post-release`:** not a gate until *lock product shape*. [`skills/adt-product-vision/SKILL.md`](../skills/adt-product-vision/SKILL.md#45-product-vision) Section 4.5 |

**Use the same name stem** across the set (`MainWorkspace`, `BlockEditor`, …). Copy spelling from the Document Map when adding to an existing project.

**Case & brownfield ADRs:** Pick one convention per project (PascalCase or kebab-case) in Project Profile (Master Index §1.1) and stay consistent. On brownfield repos, preserve existing `docs/decisions/` filenames as-is when assimilating into Master Index §3.4 — do **not** rename non-date-prefixed ADR files.

**When adding a new feature or shared component:**

1. Add a row to Master Index §3.1 or §3.2 with the exact paths (**working markdown links** — not “planned” placeholders with nowhere to click; see **`post-release` shipped-domain exception** below for existing code domains).
2. Create the **default file set for the active docs profile** (§0.1) at those paths **in the same turn**:
   - **`prevent` / `balanced` / `build-first` (and net-new or reshaped stems under `post-release`):** [`Feature_Spec_Template.md`](../../Feature_Spec_Template.md), plus **Understanding** ([`Feature_Understanding_Template.md`](../../Feature_Understanding_Template.md)) when required (under **`prevent`**; under **`balanced`** / **`post-release` net-new** when identity is ambiguous / multi-surface / split / user asked; under **`build-first`** only if user asked *lock shape* or an Understanding already exists for that stem)
   - **`post-release` existing shipped stems (when baselining):** [`Baseline_Spec_Template.md`](../../Baseline_Spec_Template.md) at `docs/features/FeatureName.md` or `docs/_shared/ComponentName.md` (`Understanding: —`; procedure in [`skills/adt-baseline/SKILL.md`](../skills/adt-baseline/SKILL.md))
   - Add [`Feature_Catalog_Template.md`](../../Feature_Catalog_Template.md) only when §7 / list-heavy rules apply
3. All files for one feature live **directly** in `features/` (or `_shared/`), not in a subfolder named after the feature.

**Map without files = incomplete documentation** *(for `prevent`, `balanced`, `build-first`, and all **net-new** stems)*: Add a Document Map row and its files in the same turn; file creation does not wait “until the user picks where to start.” Bootstrap Step 3d and this section require the profile’s default file set on disk. Under **`prevent`**, create `-Understanding.md` even while status is `draft`. Draft is not confirmed identity. It is not a coding gate.

**`post-release` shipped-domain exception:** Confirmed **existing** code domains in an established codebase may appear in Master Index §3.2 (or §3.1) with their primary code entry point and `Spec: — *(baseline when touched)*` (`Understanding: —`) — or a minimal `*(partial seed)*` baseline spec after a single-remark "why" capture ([`workflow/decisions.md`](decisions.md) #3) — until baselined via [`skills/adt-baseline/SKILL.md`](../skills/adt-baseline/SKILL.md) or non-trivial domain edits. Never apply this exception to net-new capabilities or vague planned-only ideas.

**`docs/reference/`:** Drop zone for **source** materials. **Recommended habit:** markdown **chat exports** of idea threads (often many files) — they preserve user whys/motives better than polished-only design docs ([`../../help/IDEA_CAPTURE_TIPS.md`](../../help/IDEA_CAPTURE_TIPS.md)). Also fine: PRDs, legacy specs. Not Document Map rows. Read when the user points at a file or asks to convert / **build or update** live docs from them. Optional `docs/reference/visuals/` for inspiration screenshots.

**One identity per stem:** If conversation or `reference/` material describes **two (or more) finished-feature identities** that do different jobs (different category, product surface, or ownership) — **split**. Add separate Document Map rows + default file sets (§0) in the same turn; move misplaced shape/contract content into the correct stem. Do **not** keep unlike things in one Understanding to avoid creating files or because the user mentioned them together. Prefer asking one clarifying question over silently merging. User correction (“those are two features”) → split immediately — do not wait for them to name paths.

**Inventory / catch-all vs new map rows:** A Document Map row is a surface you are **about to build** (or just ranked as the next unlike winner) — **not** every method, endpoint, or leftover API in a kit.

**Do not add map rows for vague planned-only items.** “Maybe a playground later,” “billing someday,” “whatever else we think of” — no identity, no implementable contract, needs a product decision the docs do not answer. Those stay off the map until they become a real slice. **Map row = files on disk the same turn** still holds: never add a planned-only placeholder row with nowhere to click.

**Terse ≠ vague.** If the idea is **actionable without further information** — e.g. a **library** whose job is to fully wrap a **documented public API** / upstream SDK — do **not** treat it as a stub idea and do **not** interview the user through each uncovered facet. Record the in-scope surfaces on **this stem’s spec**. Record a gap those docs already make obvious on the spec when it is contract.

**Do not** split each leftover into its own map row “for completeness” — that is empty spec files. **Split** when the user names it as its own finished-feature identity. Methods of one kit stay one identity until a surface becomes its own product.

**Master Index §2.2** is a pointer table, not a second playbook. Do not paste this module (or §0.1 / §5 / §13) into At a Glance.

---
