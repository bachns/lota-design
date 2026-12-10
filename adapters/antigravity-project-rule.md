---
trigger: always_on
description: "Every UI in this project must follow the LOTA design language."
---

# UI style: LOTA (industrial / ops-console)

All UI work in this project (HTML, CSS, components, screens) follows the LOTA design
language, vendored at `design/lota-design/`. Before writing or changing any interface:

1. Read `design/lota-design/DESIGN.md` (the contract) and pick the profile:
   Console (dense tool, toolbar-first) or App (sidebar + page header, forms, tables).
2. Use only the variables from `design/lota-design/tokens.css`; author seed colours only,
   never hard-code a derived colour. Reuse component CSS from `reference.html`.
3. Font sizes only from the 7-step scale (`--fs-xs` … `--fs-3xl`); caps only for eyebrows
   and table headers; buttons in sentence case.
4. One accent per theme; green/amber/red only for status, always with a word.
5. One stroke icon set (Lucide, stroke 1.75). Fonts self-hosted from `fonts/`, never a CDN.
6. No gradients, glows, blur panels, pill shapes or emoji; corner radius at most 6px.
7. Text, muted, accent and status colours reach 4.5:1 in every theme
   (check with `scripts/check-contrast.py` from the lota-design repo).
8. Finish with the checklist in `DESIGN.md` §13.
