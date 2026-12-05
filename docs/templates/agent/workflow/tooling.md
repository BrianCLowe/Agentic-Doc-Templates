> **Workflow module.** Open from the [workflow index](../Modular_Docs_Workflow.md) when keeping the project tooling doc accurate.

# Tooling

## 11. Tooling *(project tools and services)*

Live file: **`docs/Tooling.md`** (from [`Tooling_Template.md`](../../Tooling_Template.md)).

`docs/Tooling.md` describes the **machine / workflow tools** (CLIs, SDKs, runtimes, engines) - **not** package-manager dependencies.

**Services this app consumes** *(same file, not an install row)*: external APIs and services the running app calls. Columns: service, why, credential **name** only, docs link. Omit the section when the app calls none. Do **not** put these in Required / Optional. A `procure` errand for one of these still belongs on Human-TODO (Workflow §13); this section is the list that stays after that errand is done.

**External consumers & shared contracts** *(optional — omit section if none)*: inbound readers or external systems outside this repo that depend on our DB tables/views, API endpoints, pickup files, or queues, and what breaks them. Columns: consumer, surface (table / view / endpoint / queue), contract / what breaks them, notes.

**Environment & test safety rails** *(optional — omit section if none)*: shared test-environment hazards (e.g. shared test DB state), local scheduler/worker switches or connection guards that must stay off locally, and prod-vs-test guardrails. Columns: environment / surface, guardrail.

**Assimilation / No-Duplication:** If the repo already maintains operational runbooks, external-systems docs, or build/test procedures in `AGENTS.md`, `copilot-instructions.md` (`.github/copilot-instructions.md`), `CLAUDE.md`, skills, or an existing `docs/` file, **link that file** from `docs/Master_Index.md` / `docs/Tooling.md` instead of copying its contents into `docs/Tooling.md`.

Do not invent tools; update the file when the stack changes.

---
