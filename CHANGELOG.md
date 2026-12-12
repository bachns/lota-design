# Changelog

Versions follow [Semantic Versioning](https://semver.org/). A change to a seed colour or a derived
formula changes what users see, so it is at least a minor version.

## 2.2.0 — 2026-12-10

- The default theme `null` now uses the Night Owl colours: canvas `#011627`, text `#d6deeb`,
  accent `#82aaff`, status `#22da6e` / `#addb67` / `#f65a56`. The old warm default moves to the
  new id `null-graphite`. `night-owl` is no longer a separate theme; `data-theme="night-owl"`
  still works and falls back to the default.

## 2.1.0 — 2026-12-10

First public release.

- Accent kept at least ΔE 25 from every status colour. The warning colour in NULL Graphite and
  NULL Paper moves from amber to yellow ochre.
- Every theme measured: text, muted text, accent and status colours reach 4.5:1 on panel, surface
  and canvas. Per-theme `--muted` overrides where needed. `scripts/check-contrast.py` runs in CI.
- Lighter tints: `--tint-fill` 9%, `--tint-line` 38%; `--accent-wash` 7% (6% on light themes).
- One 7-step type scale (`--fs-xs` … `--fs-3xl`) with role aliases; caps only for eyebrows and
  table headers (`--ls-caps`).
- One stroke icon set (Lucide, `--icon-stroke: 1.75`).
- Status chips in sentence case without a border; roles and categories as neutral tags.
- Scroll-edge fade (`.scroll-edges`) for dialogs and long lists; skeleton loading (`.skeleton`).
- New component specs: tabs, toast, tooltip, switch, progress, countdown, upload, date field,
  chart palette (`--chart-1` … `--chart-5`).
- Specimen fits a 390px phone without horizontal scroll.
- New light theme `light-owl` (from Light Owl): canvas `#f0f0f0`, panel ≈ `#fbfbfb`, accent `#3561bf`.
- Adapters for Cursor, GitHub Copilot, Codex (`AGENTS.md`), Gemini CLI and Antigravity; packaged
  as a Claude Code plugin.

## 2.0.0

- Two density profiles (Console, App) on one token set; Inter as an alternative sans.
- Three light themes (`null-paper`, `github-light`, `dracula-light`).

## 1.0.0

- Extracted from the real-time log-tail monitor (now NULL): seed colours, derived surfaces, IBM Plex, 16 dark themes.
