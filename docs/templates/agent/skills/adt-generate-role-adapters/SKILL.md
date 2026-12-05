---
name: adt-generate-role-adapters
description: Regenerate Cursor, Grok, and Copilot role adapters from adapter-src. Use when the user says regenerate role adapters, or sync cursor or grok agents from adapter-src.
---


> **Maintainers / pack editors.** Use when editing `docs/templates/agent/roles/adapter-src/` (see `docs/templates/agent/roles/adapter-src/README.md`) or when cursor/grok/copilot adapters drift. **No Python required** — write the markdown files directly. Do not invent a local script.

## Goal

Regenerate every harness adapter under `docs/templates/agent/roles/cursor/`, `docs/templates/agent/roles/grok/`, and `docs/templates/agent/roles/copilot/` from the single source in `docs/templates/agent/roles/adapter-src/`, then stop.

## Inputs

1. `docs/templates/agent/roles/adapter-src/manifest.json` — role list, descriptions, per-harness frontmatter, optional `grok_extra_hard_rules`
2. `docs/templates/agent/roles/adapter-src/bodies/<role>.md` — shared body (intro + Hard rules) for each role in the manifest
3. Existing `docs/templates/agent/roles/cursor/*.md`, `docs/templates/agent/roles/grok/*.md`, and `docs/templates/agent/roles/copilot/*.agent.md` only to overwrite

## Steps

For **each** role name in `manifest.json` → `roles`:

### 1. Cursor adapter → `docs/templates/agent/roles/cursor/<role>.md`

Write the file as:

```markdown
---
name: <role>
description: >-
  <manifest description, soft-wrapped ~72 cols under description: >->
<cursor frontmatter keys from manifest, one per line, e.g. model: inherit>
---

<body file contents verbatim, including trailing newline>
```

Rules:

- `name` is the role key (e.g. `understanding-author`).
- `description: >-` then indented continuation lines (same style as existing adapters).
- Emit every key in `roles.<role>.cursor` after the description (typical: `model: inherit`). Booleans as `true` / `false`.
- Body = full text of `adapter-src/bodies/<body>` from the manifest `body` field — **no edits**.

### 2. Grok adapter → `docs/templates/agent/roles/grok/<role>.md`

Same as Cursor, but:

- Use `roles.<role>.grok` for frontmatter keys (typical: `prompt_mode`, `model`, `permission_mode`, `agents_md`).
- After the shared body, if `grok_extra_hard_rules` is a non-empty array, append each item as an extra Hard-rules bullet:

```markdown
- <extra rule text>
```

Append them at the end of the existing `Hard rules:` list (do not create a second Hard rules section).

### 3. Copilot adapter → `docs/templates/agent/roles/copilot/<role>.agent.md`

Same as Cursor, but:

- Filename is `<role>.agent.md` (Copilot CLI / Agents window / Chat convention).
- Use `roles.<role>.copilot` for frontmatter keys when present. Typical: **none** beyond `name` + `description` — do **not** copy `model: inherit`.
- Body = full text of `adapter-src/bodies/<body>` — **no edits**. No grok extras.

### 4. Coverage

- Write **all three** harnesses for every role in the manifest.
- Delete `roles/cursor/<name>.md`, `roles/grok/<name>.md`, or `roles/copilot/<name>.agent.md` only if that role was **removed** from the manifest (ask before deleting if unsure).
- Bootstrap is parent-only and gets no `docs-bootstrap` adapter.

## Stop when

- Every manifest role has matching `cursor/`, `grok/`, and `copilot/` files, and
- Bodies match `adapter-src/bodies/` (plus grok extras when listed), and
- You report which roles were rewritten

## Do not

- Require or invent Python / shell generators for this pack — this playbook **is** the generator
- Hand-edit `cursor/`, `grok/`, or `copilot/` as the source of truth — edit `adapter-src/` then re-run this playbook
- Restate full Workflow gates in adapter bodies (pointers only)
- Install adapters into `.cursor/agents/` / `.grok/agents/` / `.github/agents/` here — that is `docs/templates/agent/skills/adt-rule-install/SKILL.md` / `docs/templates/agent/tools/<key>.md`

## Related

- Source layout: `docs/templates/agent/roles/adapter-src/README.md`
- Optional roles overview: `docs/templates/agent/roles/README.md`
