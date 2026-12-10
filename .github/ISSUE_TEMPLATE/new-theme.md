---
name: Propose a theme
about: Add a dark or light theme to tokens.css
labels: theme
---

**Theme name and source** (link to the original palette and its licence):

**Seed line** for `tokens.css`:

```css
[data-theme="my-theme"] { --bg: #……; --text: #……; --accent: #……; --green: #……; --amber: #……; --red: #……; }
```

**Output of** `python3 scripts/check-contrast.py` (every theme must say `ok`):

```
```

**Screenshot** of `reference.html#theme=my-theme` in Console and App density:
