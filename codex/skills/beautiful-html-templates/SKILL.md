---
name: beautiful-html-templates
description: Use when creating, adapting, or previewing HTML slide decks with the beautiful-html-templates library from zarazhangrui/beautiful-html-templates.
metadata:
  short-description: Build HTML slide decks from beautiful template systems
---

# Beautiful HTML Templates

This skill wraps the `beautiful-html-templates` repository as a Codex skill.

Use this skill when the user asks to create a beautiful HTML slide deck, choose a slide template, adapt an existing deck from reusable HTML templates, or work with the `beautiful-html-templates` library.

## Workflow

1. Read `AGENTS.md` in this skill directory first. It is the source operating manual for template selection, previews, adaptation, and final delivery.
2. Read `index.json` to shortlist templates by occasion, mood, tone, formality, density, and scheme.
3. For selected candidates, inspect only the relevant `templates/<slug>/` folders.
4. Preserve the chosen template's design system: fonts, palette, grid, slide classes, decorative vocabulary, and navigation runtime.
5. When delivering artifacts, follow the output contract in `AGENTS.md`.

## Local Files

- `AGENTS.md`: full agent instructions from the upstream repository.
- `index.json`: template metadata and matching signals.
- `templates/`: template source folders.
- `runtime/`: shared deck runtime assets.
- `screenshots/`: gallery preview images from upstream.
