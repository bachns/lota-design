---
name: null-design
description: Apply the NULL "industrial / ops-console" UI language (v2.2) — six seed colours with everything else derived, one accent per theme, flat 1px hairlines, near-square corners (≤6px), no gradients or glows; IBM Plex Sans (or Inter) + IBM Plex Mono; one Lucide stroke icon set; a 7-step type scale; AA contrast in every dark and light theme; a dense Console profile and a roomier App profile for admin/forms. Use when building or restyling an interface (dashboard, monitoring or admin tool, exam/assessment app, log viewer, toolbar, form, dialog, table, settings panel) to match NULL, or when asked for a design that "doesn't look AI-made", "industrial", "ops console", "terminal-like" or "like NULL".
---

# NULL design (v2.2)

A complete, already-approved visual language. Do not reinvent it: load the files
and follow them.

## Files (in this skill folder)

| File | Read it for |
| :-- | :-- |
| `DESIGN.md` | Principles, the two profiles, colour/theme rules, typography, every component spec, accessibility (with measured contrast per theme), MUI notes, Do/Don't, checklist. **Read first.** |
| `tokens.css` | All variables: seeds, derived surfaces, type, radii, sizes, spacing, motion; `data-density="app"`, `data-font="inter"`; 16 dark + 4 light `[data-theme]` blocks; base styles (focus, scrollbars, keyframes, reduced motion). Copy into the project. |
| `reference.html` | Live specimen. Open it and use its switcher (theme · density · sans) or deep-link `reference.html#theme=null-paper&density=app&font=inter`. Copy component CSS from its `<style>` block. |
| `themes.json` | 16-colour ANSI palettes for the dark themes (terminal/log colouring, theme pickers). |
| `fonts/` | Self-hosted IBM Plex Sans + Mono and Inter (latin + vietnamese) and `fonts.css`. |

## Procedure

1. Read `DESIGN.md` fully (it is the contract). Decide the **profile** first:
   Console (dense tool, toolbar-first) or App (sidebar + page header, forms, tables).
2. Copy `tokens.css` and `fonts/` into the project (keep the relative `@import`), link
   `tokens.css`, set `data-density` / `data-font` / `data-theme` on `<html>`.
3. Build only with `var(--…)` tokens. Author seeds only; never hard-code a derived colour.
4. For each component, find it in `reference.html` (Console section or App section 3)
   and reuse its markup + CSS. For anything missing, follow `DESIGN.md` §7.
5. Match the project's stack, keep the values identical. With React + MUI, follow
   `DESIGN.md` §11 (MUI 9 class names, `ButtonBase` for self-coloured cells, flex-column
   forms in dialogs).
6. Verify with `DESIGN.md` §13: screenshot in `null` and one light theme, at
   1440 / 1024 / 820 / 390px, next to `reference.html` in the same theme and density;
   grep for `gradient`, `blur(`, glow shadows, radius > 6px and stray hex.

## Hard rules (the ones most often broken)

- One accent per theme, ΔE ≥ 25 from every status colour; green/amber/red only for status,
  always with a word. Roles and categories are neutral tags.
- Contrast 4.5:1 for text, muted, accent and status colours in every theme (re-measure edits).
- Font sizes only from the 7-step scale (`--fs-xs…3xl`); caps only for eyebrows and table headers.
- Icons only from one stroke set (Lucide, stroke 1.75); never filled Material icons.
- No gradients, glows, blur panels, soft or in-flow shadows, pill shapes, emoji.
- Radius ≤ 6px. Buttons in sentence case, never uppercase.
- One sans face per product (Plex Sans or Inter); Plex Mono or tabular figures for numbers;
  fonts self-hosted, never a CDN.
- Dialog actions always visible with a scroll-edge fade; lists longer than ~20 rows paginated;
  skeletons for loading; no horizontal page scroll.
- Copy in the product's language, sentence case, terse; shortcuts as `Action · Key`.

## Implementations

- Real-time log-tail monitor — Console profile, Plex Sans + Mono, dark themes:
  [github.com/bachns/lota](https://github.com/bachns/lota) (`web/index.html`, `web/login.html`).
- An internal **exam/assessment system** — App profile, Inter, 3 dark + 3 light themes,
  React + MUI 9 (pattern in `DESIGN.md` §11).

If a product and this skill disagree, the product is newer: update this skill from it
(tokens, specimen and `DESIGN.md` together).

## Other agents

The skill folder works unchanged in any agent that reads `SKILL.md` folders. For Cursor,
Copilot, Codex, Gemini and others, see `adapters/` in the repository:
https://github.com/bachns/null-design
