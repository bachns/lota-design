# NULL design

A UI design language for AI coding agents. It produces dense, calm, industrial interfaces
(monitoring consoles, admin tools, dashboards, exam systems) that don't look machine-generated:
one accent per theme, flat 1px hairlines, corners of 6px or less, IBM Plex type, and no
gradients, glows or blur.

It is packaged as an agent **skill**: a `SKILL.md` the agent reads when it does UI work, plus the
files it needs (a design contract, CSS tokens, a live specimen and self-hosted fonts). It started as
the stylesheet of a real-time log-tail monitor ([github.com/bachns/lota](https://github.com/bachns/lota)).

**Live specimen:** https://bachns.github.io/null-design/ (switch theme, density and font at the top)

![Console profile, NULL Graphite theme](docs/screenshots/console-null.png)

| App profile, dark | App profile, light (Inter) |
| :-- | :-- |
| ![App profile in the NULL Graphite theme](docs/screenshots/app-dark.png) | ![App profile in the NULL Paper theme](docs/screenshots/app-light.png) |

## What is in it

| File | Purpose |
| :-- | :-- |
| [`skills/null-design/SKILL.md`](skills/null-design/SKILL.md) | Entry point for the agent: when to use the skill, the procedure, the hard rules. |
| [`DESIGN.md`](skills/null-design/DESIGN.md) | The contract: principles, two density profiles, colour rules, type scale, icons, every component, accessibility, copy, React + MUI notes, Do/Don't, checklist. |
| [`tokens.css`](skills/null-design/tokens.css) | All CSS variables. Six seed colours per theme; panels, borders, tints and muted text are derived with `color-mix()`. 16 dark and 4 light themes. |
| [`reference.html`](skills/null-design/reference.html) | Specimen of every component, built from the tokens. |
| [`themes.json`](skills/null-design/themes.json) | 16-colour ANSI palettes for terminal and log views. |
| [`fonts/`](skills/null-design/fonts) | IBM Plex Sans, IBM Plex Mono and Inter (latin + vietnamese), self-hosted. |

**Two profiles share the same tokens.** *Console* is a dense, toolbar-first layout for tools that stay
open all day. *App* is roomier, with a sidebar, page header, forms and tables. Switch with
`data-density="app"` on `<html>`.

## Install

### Claude Code (plugin)

```sh
claude plugin marketplace add bachns/null-design
claude plugin install null-design@null-design
```

Start a new session. The skill loads by itself when a task involves UI, or ask for it by name
("use the null-design skill").

### Claude Code (manual) and other agents that read skill folders

```sh
git clone https://github.com/bachns/null-design.git
./null-design/adapters/install.sh          # symlinks; add --copy to copy instead
```

This links `skills/null-design` into `~/.claude/skills/` (Claude Code), `~/.gemini/config/skills/`
(Google Antigravity) and `~/.agents/skills/`. `git pull` then updates every agent at once.
For one project only, copy the folder to `<project>/.claude/skills/null-design/`.

### Claude.ai and Claude Desktop

Zip the `skills/null-design` folder (the folder itself, not its contents) and upload it from
the Skills or Plugins settings page. Each release also attaches a ready-made `null-design.zip`.

### Cursor, GitHub Copilot, Codex, Gemini CLI

These tools read instruction files, not skill folders. Copy `skills/null-design` into your project as
`design/null-design/`, then add the matching rule:

| Tool | Copy | To |
| :-- | :-- | :-- |
| Cursor | [`adapters/cursor/null-design.mdc`](adapters/cursor/null-design.mdc) | `.cursor/rules/null-design.mdc` |
| GitHub Copilot | [`adapters/copilot-instructions.md`](adapters/copilot-instructions.md) | `.github/copilot-instructions.md` (append) |
| Codex, Jules, Amp and other `AGENTS.md` readers | [`adapters/AGENTS.md`](adapters/AGENTS.md) | `AGENTS.md` (append) |
| Gemini CLI | [`adapters/GEMINI.md`](adapters/GEMINI.md) | `GEMINI.md` (append) |
| Antigravity, per project | [`adapters/antigravity-project-rule.md`](adapters/antigravity-project-rule.md) | `.agents/rules/null-design.md` |

### Without an agent

Link `tokens.css` (it imports `fonts/fonts.css`), set `data-theme` on `<html>`, and copy component
CSS from `reference.html`.

## Rules in brief

- Author six seeds per theme (`--bg --text --accent --green --amber --red`); derive everything else.
- One accent per theme, at least ΔE 25 from every status colour. Green, amber and red mean status
  only, and always come with a word.
- Text, muted text, accent and status colours reach **4.5:1** on every surface in every theme.
- A 7-step type scale (11 · 12 · 13 · 15 · 18 · 22 · 28). Caps only for eyebrows and table headers.
- One stroke icon set (Lucide, stroke 1.75).
- No gradients, glows, blur panels, pill shapes or emoji. Radius 6px or less.

The full list is in `DESIGN.md` §12 and the checklist in §13.

## Themes and contrast

Dark: `null` (default, Night Owl colours), `null-graphite`, `tabby`, `dracula`, `one-dark`, `monokai`, `nord`, `solarized-dark`,
`gruvbox-dark`, `tokyo-night`, `catppuccin-mocha`, `github-dark`, `material`,
`ayu-dark`, `cobalt2`, `tomorrow-night`. Light: `null-paper`, `github-light`, `dracula-light`, `light-owl`.

UI seeds are tuned from each original palette until they pass the rules above, so they can differ
slightly from the terminal colours in `themes.json`. Lowest contrast of each colour against panel,
surface and canvas, as measured by [`scripts/check-contrast.py`](scripts/check-contrast.py):

| Theme | text | muted | accent | green | amber | red | min ΔE accent |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| `null` | 10.86 | 5.67 | 6.40 | 7.93 | 9.18 | 4.56 | 96 |
| `null-graphite` | 9.06 | 4.93 | 6.27 | 6.03 | 8.30 | 4.60 | 26 |
| `tabby` | 8.89 | 4.82 | 8.47 | 10.22 | 10.36 | 4.93 | 64 |
| `dracula` | 9.87 | 5.43 | 5.62 | 7.67 | 9.42 | 4.58 | 60 |
| `one-dark` | 6.39 | 4.56 | 5.68 | 5.56 | 6.49 | 4.59 | 72 |
| `monokai` | 10.32 | 5.61 | 7.60 | 7.09 | 6.58 | 4.58 | 72 |
| `nord` | 7.13 | 4.68 | 4.57 | 4.72 | 6.17 | 4.60 | 45 |
| `solarized-dark` | 6.48 | 4.57 | 4.56 | 4.60 | 4.60 | 4.57 | 95 |
| `gruvbox-dark` | 8.30 | 4.67 | 4.54 | 4.61 | 4.59 | 4.60 | 54 |
| `tokyo-night` | 8.49 | 4.68 | 6.39 | 7.50 | 6.86 | 5.18 | 69 |
| `catppuccin-mocha` | 8.90 | 4.90 | 5.37 | 8.66 | 10.13 | 5.56 | 61 |
| `github-dark` | 10.08 | 5.30 | 8.00 | 6.13 | 6.16 | 6.17 | 87 |
| `material` | 9.38 | 5.23 | 5.09 | 7.02 | 6.45 | 4.59 | 61 |
| `ayu-dark` | 8.73 | 4.65 | 8.27 | 9.38 | 8.81 | 5.39 | 86 |
| `cobalt2` | 9.39 | 5.22 | 4.60 | 5.21 | 7.36 | 4.58 | 68 |
| `tomorrow-night` | 7.87 | 4.61 | 5.24 | 6.60 | 8.24 | 4.61 | 65 |
| `null-paper` | 12.65 | 4.71 | 4.59 | 5.26 | 5.06 | 4.62 | 26 |
| `github-light` | 13.24 | 4.76 | 4.59 | 4.57 | 4.58 | 4.55 | 113 |
| `dracula-light` | 11.87 | 4.67 | 4.94 | 4.54 | 4.58 | 4.58 | 96 |
| `light-owl` | 10.30 | 4.52 | 4.59 | 4.53 | 4.55 | 4.56 | 86 |

CI runs the same script on every push and pull request.

## Contributing

Issues and pull requests are welcome. To add a theme, add one seed line to `tokens.css`, run
`python3 scripts/check-contrast.py` until every theme says `ok`, and open a pull request with a
screenshot of `reference.html#theme=<id>`. Any change to a token also needs `DESIGN.md` and
`reference.html` updated in the same pull request, and an entry in [`CHANGELOG.md`](CHANGELOG.md).

## Licence

[MIT](LICENSE) for the skill, tokens, specimen and scripts. The fonts are under the SIL Open Font
License 1.1 ([`fonts/OFL.txt`](skills/null-design/fonts/OFL.txt)): IBM Plex © IBM Corp., Inter ©
The Inter Project Authors. Theme palettes are adapted from their original projects (Dracula, Nord,
Solarized, Gruvbox, Tokyo Night, Catppuccin, GitHub Primer, One Dark, Monokai, Material, Night Owl,
Ayu, Cobalt2, Tomorrow, Tabby, Light Owl); the names belong to their authors.

---

## Tiếng Việt

**NULL design** là một bộ ngôn ngữ thiết kế giao diện dành cho AI agent (Claude Code, Cursor, Copilot,
Codex, Gemini…). Agent đọc skill này khi làm giao diện và tạo ra màn hình theo phong cách "bảng điều
khiển công nghiệp": gọn, phẳng, một màu nhấn, góc vuông, chữ IBM Plex, không gradient hay hiệu ứng
phát sáng. Phù hợp cho hệ thống giám sát, trang quản trị, dashboard, hệ thống thi trực tuyến.

**Cài cho Claude Code:**

```sh
claude plugin marketplace add bachns/null-design
claude plugin install null-design@null-design
```

Hoặc clone repo rồi chạy `./adapters/install.sh`. Với Cursor, Copilot, Codex, Gemini: chép thư mục
`skills/null-design` vào dự án thành `design/null-design/` và thêm file quy tắc tương ứng trong
`adapters/` (xem bảng ở mục *Install*).

Toàn bộ 20 theme đều đạt chuẩn tương phản WCAG AA (≥ 4.5:1), được kiểm tra tự động bằng
`scripts/check-contrast.py`. Font hỗ trợ đầy đủ tiếng Việt.

Xem trực tiếp: https://bachns.github.io/null-design/
