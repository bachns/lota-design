# NULL design language — v2.2

An industrial, ops-console style for tools people operate all day: monitors,
admin consoles, exam/assessment systems, dashboards. It should read like
instrumentation, not like a marketing site.

- **Values** live in `tokens.css`. **Components** live in `reference.html`
  (open it; it has a theme, density and font switcher).
- **Origin:** the real-time log-tail monitor ([github.com/bachns/lota](https://github.com/bachns/lota), `web/`).
  **Second implementation:** an internal exam/assessment system (React + MUI, App profile). When a product and this file disagree, fix whichever is
  wrong and keep tokens, specimen and this file in step.

Not to be confused with Material, Fluent, glassmorphism, neumorphism,
neo-brutalism, or IBM Carbon (only the typeface is shared).

**v2.2 changes:**
- The default theme `null` uses the Night Owl colours; the old warm default is now `null-graphite`.

**v2.1 changes:**
- Warning hue moved away from the accent in NULL Graphite and NULL Paper.
- Every theme reaches AA.
- Lighter tints.
- One 7-step type scale, and caps only for eyebrows and table headers.
- One stroke icon set.
- Lighter status chips, and roles shown as neutral tags.
- Scroll-edge fade in dialogs.
- New specs for loading, tabs, toast, switch, progress, countdown, upload, date and charts.

---

## 1. Principles

1. **Information first.** Dense, aligned, scannable. Decoration is a cost.
2. **One signal colour per screen.** The theme's single accent means
   *primary / selected / focused*. Green, amber and red mean *status* and
   nothing else.
3. **Flat and hairline.** Structure comes from 1px borders and tonal steps
   (`--bg` → `--surface` → `--panel`), never from gradients, glows or soft shadows.
4. **Near-square.** Corners ≤ 6px. Nothing pill-shaped or circular except
   status dots (square, 1px radius) and radio buttons.
5. **Two voices.** A sans face carries sentences; IBM Plex Mono (or tabular
   figures) carries data, identifiers and numbers.
6. **Quiet hierarchy.** Few sizes, few caps. Hierarchy comes from size steps and
   weight, not from shouting.
7. **Keyboard-first.** Frequent actions have shortcuts, shown in tooltips and
   `<kbd>` hints; focus is always visible.
8. **Quiet motion.** Colour transitions (0.14s) and a short page entrance
   (0.22s). No bounce, spring, scale, parallax. `prefers-reduced-motion` turns it off.

## 2. Profiles

One language, two densities. Pick per product, not per screen.

| | **Console** (default) | **App** — `data-density="app"` |
| :-- | :-- | :-- |
| For | monitors, log viewers, toolbars-first tools | admin, forms, data entry, exams, reports |
| Body text | `--fs-sm` 12px | `--fs-md` 13px |
| Controls | 30px (38px on standalone forms) | 34px (42px on sign-in) |
| Radii `--r-1/2/3` | 2 / 3 / 4px | 3 / 4 / 6px |
| Shell | full-bleed toolbar + popovers | top bar 58px + sidebar 248px + page header |
| Eyebrows | Plex Mono, caps, 11px | sans, caps, 11px |
| Font | IBM Plex Sans + Mono | Plex Sans, or Inter (`data-font="inter"`) + Plex Mono / tabular figures |
| Example | NULL log monitor | exam / admin app |

## 3. Colour

### 3.1 Seeds

Each theme authors six seeds; `--on-accent` is `--bg` on dark themes and white on
light ones.

| Seed | Role | NULL Night Owl (default) | NULL Paper |
| :-- | :-- | :-- | :-- |
| `--bg` | page canvas | `#011627` | `#f3efe6` |
| `--text` | primary text | `#d6deeb` | `#22201c` |
| `--accent` | primary action, selection, focus, links | `#82aaff` periwinkle blue | `#975303` burnt amber |
| `--green` | ok, live, passed, published, submitted | `#22da6e` | `#376630` |
| `--amber` | warning, paused, draft, in progress | `#addb67` yellow-green | `#6e5d02` dark ochre |
| `--red` | error, down, failed, expired, destructive | `#f65a56` | `#b43826` |

The default takes its colours from Night Owl. The previous warm default is kept as
`null-graphite` (`#1b1a17` canvas, `#e5a04a` amber accent).

In the amber-accent themes (`null-graphite`, `null-paper`) the status "amber" is
deliberately **yellow ochre**, not amber. With an amber brand
accent, an amber warning was indistinguishable from the accent (ΔE 9–14): admin
looked like "in progress", info looked like warning. Seeds were tuned in OKLab, so
hue is kept and only lightness moves. The ANSI palettes in `themes.json` are untouched.

### 3.2 Derived tokens (never hard-code)

| Token | Dark formula | Light formula | Use |
| :-- | :-- | :-- | :-- |
| `--panel` | bg 90% + text | bg 28% + white | toolbar, sidebar, cards, dialogs, menus |
| `--surface` | bg 95% + text | bg 94% + text | inputs, wells, table headers |
| `--btn` | bg 84% + text | bg 89% + text | hover fill for rows/items/quiet buttons; skeleton |
| `--btn-hover` | bg 74% + text | bg 82% + text | pressed |
| `--border` | bg 80% + text | bg 83% + text | **every** hairline |
| `--muted` | text **70%** + bg | text **68%** + bg | secondary text, labels, idle icons (per-theme override where needed for AA) |
| `--accent-soft` | accent 16% | accent 12% | hover on accent-tinted controls, text selection |
| `--accent-wash` | accent **7%** on surface | accent **6%** on panel | selected row / nav item fill |
| `--accent-line` | accent 45% on border | accent 42% on border | selected border |
| `--tint-fill` / `--tint-line` | 9% / 38% | same | the one status-tint recipe (below) |

**Status tint recipe** for alerts, highlighted rows, answer options, timers:
fill `color-mix(in srgb, var(--c) var(--tint-fill), var(--surface))`,
border `color-mix(in srgb, var(--c) var(--tint-line), var(--border))`.
Chips use 12% fill on transparent, no border.

Selection is shown by **line, not fill**. The nav item gets a 3px accent bar and
`--accent-line`; the wash stays faint. Large warm surfaces under an amber tint turn
muddy.

### 3.3 Themes

- **Dark (16):** `null` (default, Night Owl colours) plus 15 alternates in `tokens.css`,
  including `null-graphite` (the previous warm default).
  `themes.json` holds their 16-colour ANSI palettes for terminal/log text.
- **Light (4):** `null-paper`, `github-light`, `dracula-light`, `light-owl`. Light themes use
  their own derivation block. To add one, add its id to that selector list **and**
  give it a seed line.
- Products ship a **curated subset** (e.g. 3 dark + 3 light). Avoid near-duplicates:
  two themes with the same canvas family *and* the same accent hue add nothing.
- Any accent hue is allowed (amber, blue, violet, teal…) if it:
  - reaches 4.5:1 on `--panel`, `--surface` and `--bg`;
  - is at least **ΔE 25** (CIELAB) from each status colour;
  - is the only accent in the theme.
- Theme switch = set `data-theme` on `<html>`. If a framework theme object also
  needs the colours (MUI, Chakra…), generate it from the **same** seed table and
  keep both in sync (e.g. `themes.ts` ↔ `tokens.css`).

### 3.4 Charts

| Token | Value | Series |
| :-- | :-- | :-- |
| `--chart-1` | accent | first / primary series |
| `--chart-2` | text 78% | second |
| `--chart-3` | accent 52% on bg (light: 50% on white) | third |
| `--chart-4` | text 46% (light: 40%) | fourth |
| `--chart-5` | accent 50% + text | fifth |
| `--chart-other` | border | everything folded into "Other" |
| `--chart-grid` | border 70% | dashed 1px gridlines |

- At most five series. Beyond that, fold the rest into "Other" or use a table.
- Never use green/amber/red as categories; use them only when the series *is* a status (passed/failed).
- Bars are square (1px radius) with a 1px gap between stacked parts.
- No area gradients and no 3D. A legend is always present.

## 4. Typography

### 4.1 Scale

One 7-step scale; the profile only decides which step is body.

| Token | Size | Used for |
| :-- | :-- | :-- |
| `--fs-xs` | 11px | eyebrows, table headers, captions, kbd, counters |
| `--fs-sm` | 12px | **Console body**; App hints, field labels, chips, pagination, tooltips |
| `--fs-md` | 13px | **App body**, buttons, inputs, table cells, alerts, tabs, section titles |
| `--fs-lg` | 15px | dialog / card titles, wordmark, sign-in inputs & button, exam question text |
| `--fs-xl` | 18px | section titles, page title on phones |
| `--fs-2xl` | 22px | page title |
| `--fs-3xl` | 28px | KPI numbers, sign-in headline |

- Never use a size outside the scale: no 10, 10.5, 11.5, 12.5, 13.5, 14, 16, 19px…
- Exceptions: print (fixed print sizes) and wall/TV displays (their own larger scale).
- Weights: 400 / 500 / 600; 700 only for the wordmark and KPI numbers. No 300, no 800+.
- Headings use letter-spacing `-0.02em` (2xl/3xl) and `-0.01em` (xl). Body uses 0.

### 4.2 Caps

Uppercase is allowed in **two roles only**, both 11px / 600 / `--ls-caps` (0.06em) /
`--muted`:

1. **Eyebrows:** the overline above a title, sidebar group names, KPI labels, menu headers.
2. **Table header cells.**

Everything else is sentence case: section titles, field labels, buttons, chips, tabs,
tooltips, badges, error messages.

### 4.3 Faces

- **IBM Plex Sans** is the default sans. **Inter** is allowed for App-profile products
  with a lot of prose (`data-font="inter"`). Never mix the two in one product.
- IBM Plex Mono is the only monospace. Products may use tabular figures of their sans
  instead.
- All fonts are self-hosted in `fonts/` (latin + vietnamese subsets). Never load from a CDN.

## 5. Icons

- **One stroke family: Lucide** (ISC licence).
  - 24px grid, stroke `--icon-stroke` (1.75), round caps and joins, `currentColor`.
  - Rendered at 15–16px in controls, 17px in the sidebar, 18px in toasts, 22px in drop zones, 32–36px in empty states.
- Never mix filled and outlined sets.
  - The only filled glyph is a **state**: a filled bookmark means "flagged".
  - Filled Material icons, emoji and icon fonts are not allowed.
- Icon colour: `--muted` when idle, `--text` on hover, status/accent only when the icon carries that meaning.
- React + MUI: wrap Lucide nodes in `createSvgIcon` (see §11) so `fontSize`, `color` and `sx` keep working.
  Swap MUI's built-in icons (Alert, Select, pagination, toasts) for the same set.

## 6. Shape, borders, elevation, motion

- Radii, never above 6px:
  - `--r-1`: chips, tags, kbd, checkboxes, skeleton blocks.
  - `--r-2`: buttons, rows, menu items, alerts, tooltips.
  - `--r-3`: inputs (Console), cards, dialogs, tables, popovers.
- Borders: always 1px `--border`.
  - Selected: `--accent-line`, plus a faint `--accent-wash`.
  - Focused input: `--accent` (1.5px allowed in App).
- Elevation: none in flow (cards, tables, panels are flat). `--shadow-pop` only on
  floating layers: dialog, menu, popover, tooltip, toast.
- Focus: `:focus-visible` → `outline: 2px solid var(--accent); outline-offset: 1px`.
  No glow rings.
- Motion:
  - `--t-fast` for colour, border and background.
  - `.page-enter` (fade + 4px rise, 0.22s) on route change.
  - Staggered `page-in` (≤ 3 items, 70ms apart) only on sign-in/landing.
  - Live dots blink with `steps(2, jump-none)` over 2s.
  - Skeletons pulse opacity over 1.6s.
- **Scroll edges:** the class `.scroll-edges` (in `tokens.css`) fades the edge that still has content.
  - It is a colourless `mask-image`, scroll-driven, and does nothing in browsers without support.
  - Every scrolling dialog body uses it, so cut-off content never looks like a bug.

## 7. Components

### 7.1 Shared

**Brand mark.** NULL uses the *Live Tail Bars* mark: four stacked 2px-radius bars,
the bottom row in `--accent`, the others in `--text`/`--muted` at 65–82% opacity
(see `reference.html`). Other products use a **solid accent block** (9–10 × 18px,
1px radius) before the wordmark. A brand mark never uses a gradient.

**Status chip.**
- Look: `--h-chip`, `--r-1`, `--fs-sm`/500 (Console: Plex Mono `--fs-xs`), **sentence case**.
- Colour `c` comes from the state: 12% fill, no border, text `c`, 6px square dot (1px radius).
- The dot blinks only for "live / in progress".
- One component owns the state→colour map (e.g. a `StatusChip` component); never hand-roll chips per page.

**Tag** (role, category, code): same size as a chip, 1px `--border`, no fill, no dot.
Text is `--muted`, or `--text`/600 for emphasis (e.g. "Admin"). Roles and categories
are **never** status-coloured.

**Buttons.**

| Kind | Look | Use |
| :-- | :-- | :-- |
| Primary | solid `--accent`, text `--on-accent`, hover `brightness(1.06)` | one per region |
| Destructive / success / warning | solid status colour, same mechanics | confirm delete, submit |
| Secondary | `--panel` fill, `--border`, hover `--accent-line` + `--btn` | cancel and other actions |
| Status-outlined | transparent, border `--tint-line` of the status, text status | "Reset", "Clear leaderboard" |
| Quiet / text | no border, hover `--btn` | tertiary |
| Icon | transparent, `--muted` icon → `--text` + `--btn` on hover; tooltip with shortcut | toolbars, row actions |

- Button text is `--fs-md`/600 in sentence case (Console uses `--fs-sm`).
- Disabled = `--btn` fill + `--muted` text.
- Height follows `--h-control`.

**Segmented control (button group).**
- Use for **2–4** short, mutually exclusive text options (e.g. view mode, density, time range).
- Container: `inline-flex`, `1px` `--border`, `--r-2`, `overflow: hidden`, **no inner padding**.
- Segments: height `calc(var(--h-control) - 2px)` (or `26px` in compact toolbars), `padding: 0 10px`, `border: 0`, sentence case, `--muted` text (`--fs-sm` in Console, `--fs-md` in App), hover `--btn` + `--text`.
- Dividers: `1px` `--border` between adjacent buttons (`button + button { border-left: 1px solid var(--border); }`).
- Selected (`aria-pressed="true"`): `--accent-wash` fill, `--text` `600`. **Never** put a second 4-sided border box around the active button inside a padded wrapper.
- For **5 or more** categories/filters, use **Tabs**, a **Select**, or **Picker + Pills** instead of a segmented bar.

**Inputs & selects.**
- Field: `--surface` fill, 1px `--border`, `--r-2/3`. Hover border is accent 55%; focus border is `--accent`.
- Error: `--red` border with `--fs-sm` red text below.
- Label: above the field, sentence case, `--fs-sm`/500, `--text`. Placeholder `--muted`.
- Select chevron: Lucide `chevron-down`, 18px, `--muted`.
- **Date:** a native `<input type="date">` inside the input frame, with a calendar icon on the left and tabular figures.

**Upload (drop zone).**
- `--surface`, 1px **dashed** `--border`, `--r-3`, 22px padding.
- Content: upload icon, one bold line ("Drop an .xlsx file or choose one"), and one muted line with the template and size limit.
- Hover/drag-over: `--accent` border on `--accent-wash`.

**Tabs.**
- 40px high with a bottom hairline. Tab text is `--fs-md`/600 `--muted`; the active tab is `--text` with a 2px `--accent` underline.
- An optional count badge (`--btn`, `--fs-xs`, tabular) sits after the label.

**Tooltips.** `--panel`, 1px border, `--shadow-pop`, `--fs-sm`, format `Action · Key`.

**Menus / popovers.**
- Surface: `--panel`, 1px border, `--r-3`, `--shadow-pop`.
- Items: `--r-2`, hover `--btn`, selected `--accent-wash` + 600.
- `Esc` or an outside click closes them; only one is open at a time.

**Alerts / inline notices.**
- `--r-2`, `--fs-md`, text stays `--text`.
- Only the icon and the tint recipe carry the status colour. Info uses the accent.

**Toasts.**
- `--panel`, 1px border plus a **3px left rule** in the status colour, status icon, `--shadow-pop`, `--fs-md`.
- At most 3 on screen; auto-hide after 3.5s, except errors that need action.

**Switch.** 32×18, `--r-1` track (`--border`, on = `--accent`), 14px square knob.
The label sits to the right in sentence case.

**Progress bar.** 6px, `--surface` track with hairline, `--accent` fill, `--r-1`.
The label row above it shows name and `done / total` (tabular).

**Countdown timer.**
- Plex Mono `--fs-lg`/600, tabular, in an input-sized frame with a clock icon.
- Neutral above 5 min; amber tint recipe under 5 min; red tint recipe under 1 min.
- Never blinks. Announce the 5- and 1-minute marks with a toast (and `aria-live`).

**Loading (skeleton).**
- Flat `--btn` blocks shaped like the final content, `--r-1`, opacity pulse (`.skeleton`). No shimmer gradient.
- Appear only after ~300ms. Tables keep their header and show 3–5 skeleton rows.
- Use a spinner only inside a button that is busy.

**Empty state.**
- Muted 32–36px stroke icon, one bold line saying what is missing, one muted line saying what happens next.
- Inside a horizontally scrolling table, wrap it in `position: sticky; left: 16px`.

### 7.2 Console profile (NULL)

**Toolbar.** `--h-toolbar` (`56px` Console / `58px` App), `--panel`, bottom hairline, one row, `14px` gaps:
brand · status chip · divider · picker + active pills · (flex) · `.controls` (search ·
icon-prefixed selects · icon-button group · stats). Wraps to two rows under 900px; on phones
the controls wrap and never widen the page.

**Toolbar controls (`.controls`).**
- Gap `--s-3` (`8px`). Every item in the right-hand strip shares `--h-control` height (`30px`
  Console / `34px` App), `--surface` fill, `1px` `--border`, and `--r-3` corners so inputs,
  selects, button groups and stats align on a single baseline.
- **Toolbar search (`.search`):** leading `14px` `--muted` icon, trailing `<kbd>/</kbd>`
  shortcut hint (hidden on `:focus` or when non-empty), expands on focus (`170px` → `230px`),
  `accent 60%` border when active.
- **Icon-prefixed select (`.rate-select`):** `--h-control` `--surface` frame with a leading
  `--muted` icon and a borderless transparent `<select>` inside; highlights the outer frame
  with `--accent` via `:focus-within`.

**Pills.**
- `--h-pill` (`26px`), Plex Mono `--fs-sm`.
- Active: `--accent-wash` + `--accent-line` + a 5px accent square.
- The trailing × turns red-tinted on hover. Pills scroll horizontally with a mask fade.

**Picker + checkbox menu.**
- Picker: `--h-control` button with icon, label, `n/m` badge and chevron.
- Menu: 280px wide. Header = eyebrow + `All`/`None` text actions in accent.
- Checkbox: 16px square, filled accent, with a bg-coloured tick.

**Icon-button group (`.btn-group`).**
- One `--h-control` `--surface` container (`--r-3`, `1px` `--border`, `2px` padding and gaps).
  Buttons inside are `(var(--h-icon-btn) + 6px)` × `--h-icon-btn` (`30×24` Console / `34×28` App),
  `--r-2`, `--muted` icon → `--text` + `--btn` on hover.
- Toggled on = `--accent` on `--accent-soft` (no inner border); paused/warning toggle =
  `--amber` on `16% --amber`; every button has an accessible name and `Action · Key` tooltip.

**Stats.** Plex Mono `--fs-md` bold number + `--fs-xs` muted unit; optional 56×18
stepped 1.5px sparkline, no area fill.

**Data surface (terminal/log).** `--bg`, Plex Mono; colours from the ANSI palette in
`themes.json`, never from UI tokens.

### 7.3 App profile

**Shell.**
- Top bar: `--h-toolbar`, `--panel`, bottom hairline, square.
- Sidebar: 248px, `--panel`, right hairline. Groups have eyebrow labels.
  - Items: 36px high, 17px icon, `--fs-md`.
  - Active item: `--accent-wash` + `--accent-line` + 3px accent bar on the left edge + accent icon + 600.
- Content: `max-width: 1440px`, padding 16/24/28px, `.page-enter` on route change.
- Phones: the sidebar becomes a temporary drawer.

**Page header.**
- Optional eyebrow · title (`--fs-2xl`, `--fs-xl` on phones) + badge · muted description · actions on the right.
- Bottom hairline, 16px below. All page actions live here.
- On phones it stacks and the actions row takes the full width.

**KPI tile.**
- Flat card: eyebrow + 30px icon box (`--surface`, hairline, hidden on phones).
- Number: `--fs-3xl`/600, tabular. Then a muted caption.
- Grid: 2 columns on phones, 3–5 on desktop (`repeat(n, minmax(0, 1fr))`).
- Use a status colour only if the number *is* a status.

**Data table.**
- Container: `--panel`, hairline, `--r-3`, scrolls horizontally.
- Header: `--surface`, caps `--fs-xs` `--muted`, no wrap.
- Cells: `--fs-md`, padding 11×14, hairline rows, no zebra. Hover `--btn`, selected `--accent-wash`. Numbers tabular.
- **Any list that can exceed ~20 rows is paginated.**
  - 20 rows per page; reset to page 1 when a filter changes; scroll to the top on page change.
  - Pagination arrows are Lucide chevrons.

**Dialog.**
- Surface: `--panel`, hairline, `--r-3`, `--shadow-pop`.
- Title: `--fs-lg`/600 with a bottom hairline.
- Content: padding 20px, `.scroll-edges`.
- Actions bar: `--surface` with a top hairline, right-aligned `[Cancel (secondary)] [Confirm (primary or destructive)]`.
- When a `<form>` wraps title, content and actions, it must be a flex column so **only the content scrolls and the actions stay visible**.
- Destructive confirmations go through one shared confirm dialog.

**Option list (quiz answers).**
- Each option is a row with an 18px square letter key (A/B/C/D).
- Correct = green key + green tint recipe; chosen-but-wrong = red; others muted.
- Never render an empty option row.

**Question palette.**
- 36px square cells in an auto-fill grid, with a legend above and a "next unanswered" action.
- Current = solid accent; answered = green tint; flagged = amber border (+ filled bookmark icon).

**Sign-in.**
- Desktop: two columns.
  - Left: `--panel` with brand, eyebrow, a `--fs-3xl` headline (one accent phrase), one sentence, a bordered list of 3 features, and a footer.
  - Right: a 380px form with title, a one-line hint, sentence-case labels, 42px inputs at `--fs-lg`, a Caps Lock warning, and the error above the fields with a 3px red left rule.
- Phones: form only.

**Print.** Reports print on white with fixed print greys, A4, regardless of theme.
This is the only place hex colours and off-scale sizes are allowed in components.

## 8. Layout & density

- Spacing scale: 4 · 6 · 8 · 12 · 16 · 20 · 24 · 32 (`--s-1…8`).
- Console: full-bleed shell, toolbar + popovers; prefer popovers to sidebars.
- App: sidebar shell, page header, cards/tables in a 16–24px rhythm, 1440px max.
- Breakpoints: 600 / 900 / 1200px.
  - Below 900, the sidebar becomes a drawer.
  - Below 600, headers stack and KPI grids go to 2 columns.
- **No horizontal page scroll, ever**: only tables scroll, inside their container.

## 9. Accessibility

- **Contrast (WCAG 2.2 AA):** `--text`, `--muted`, `--accent` and all three status
  colours reach **4.5:1** against `--panel`, `--surface` and `--bg`, in every theme.
  A new or edited theme must be re-measured before it ships.
  - The measurements below are the worst case across those three surfaces.
  - The last column is the CIELAB distance from the accent to the nearest status colour (target ≥ 25).

| Theme | text | muted | accent | green | amber | red | accent ↔ nearest status (ΔE) |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| `null` | 10.9 | 5.7 | 6.4 | 7.9 | 9.2 | 4.6 | 96 |
| `null-graphite` | 9.1 | 4.9 | 6.3 | 6.0 | 8.3 | 4.6 | 26 |
| `tabby` | 8.9 | 4.8 | 8.5 | 10.2 | 10.4 | 4.9 | 64 |
| `dracula` | 9.9 | 5.4 | 5.6 | 7.7 | 9.4 | 4.6 | 60 |
| `one-dark` | 6.4 | 4.6 | 5.7 | 5.6 | 6.5 | 4.6 | 72 |
| `monokai` | 10.3 | 5.6 | 7.6 | 7.1 | 6.6 | 4.6 | 72 |
| `nord` | 7.1 | 4.7 | 4.6 | 4.7 | 6.2 | 4.6 | 45 |
| `solarized-dark` | 6.5 | 4.6 | 4.6 | 4.6 | 4.6 | 4.6 | 95 |
| `gruvbox-dark` | 8.3 | 4.7 | 4.5 | 4.6 | 4.6 | 4.6 | 54 |
| `tokyo-night` | 8.5 | 4.7 | 6.4 | 7.5 | 6.9 | 5.2 | 69 |
| `catppuccin-mocha` | 8.9 | 4.9 | 5.4 | 8.7 | 10.1 | 5.6 | 61 |
| `github-dark` | 10.1 | 5.3 | 8.0 | 6.1 | 6.2 | 6.2 | 87 |
| `material` | 9.4 | 5.2 | 5.1 | 7.0 | 6.4 | 4.6 | 61 |
| `ayu-dark` | 8.7 | 4.7 | 8.3 | 9.4 | 8.8 | 5.4 | 86 |
| `cobalt2` | 9.4 | 5.2 | 4.6 | 5.2 | 7.4 | 4.6 | 68 |
| `tomorrow-night` | 7.9 | 4.6 | 5.2 | 6.6 | 8.2 | 4.6 | 65 |
| `null-paper` | 12.6 | 4.7 | 4.6 | 5.3 | 5.1 | 4.6 | 26 |
| `github-light` | 13.2 | 4.8 | 4.6 | 4.6 | 4.6 | 4.6 | 113 |
| `dracula-light` | 11.9 | 4.7 | 4.9 | 4.5 | 4.6 | 4.6 | 96 |
| `light-owl` | 10.3 | 4.5 | 4.6 | 4.5 | 4.6 | 4.6 | 86 |

- Every icon-only button has an accessible name (aria-label or tooltip title).
- Status is never colour-only: chips carry a word, palettes carry a legend, timers
  carry the time.
- Touch targets ≥ 34px in App profile on phones.
- `prefers-reduced-motion` disables animation (already in `tokens.css`).

## 10. Copy

- Use the product's language (NULL: English; a Vietnamese product uses full diacritics).
  Sentence case, terse. Labels are nouns, actions are verbs.
- Empty states say what is missing and what to do next. No exclamation marks,
  no emoji, no "Oops".
- `·` as separator, `…` for ellipsis, `Action · Key` for shortcuts.
- Keep domain terms consistent: pick one word for each concept (e.g. the people taking
  an exam) and use it everywhere; scores as `60/100 points`, never `60%` when the scale is points.

## 11. Implementation notes

**Plain HTML/CSS:** link `tokens.css`, set `data-theme` / `data-density` / `data-font`
on `<html>`, copy component CSS from `reference.html`.

**React + MUI:**
- **Theme:** build the MUI theme from the same seed table (`themes.ts`, with `mutedMix` where a theme overrides `--muted`).
  Point palette and component overrides at `var(--…)`; set `elevation: 0`, `disableElevation`,
  `textTransform: 'none'`, `backgroundImage: 'none'` on Paper.
- **Typography:** map the MUI variants onto the scale: h1 28 · h2–h4 22 · h5 18 · h6/subtitle1 15 ·
  subtitle2/body/button 13 · caption 12 · overline 11. In `sx`, use `'var(--fs-md)'` etc.,
  never raw pixel strings.
- **Icons:** one module (e.g. `components/Common/icons.tsx`) builds MUI icons from Lucide nodes:
  ```tsx
  const make = (node: IconNode, name: string, filled = false) => createSvgIcon(
    <g fill={filled ? 'currentColor' : 'none'} stroke="currentColor" strokeWidth={1.75}
       strokeLinecap="round" strokeLinejoin="round">
      {node.map(([tag, attrs], i) => createElement(tag, { key: i, ...attrs }))}
    </g>, name);
  export const Edit = make(Pencil, 'Edit');
  ```
  - Remove `@mui/icons-material` from the project.
  - Set `MuiAlert.defaultProps.iconMapping`, `MuiSelect.defaultProps.IconComponent` and
    `MuiTablePagination.defaultProps.slots.actions` to icons from this module.
  - Pass notistack `iconVariant` from the same module.
- **MUI 9 class names:** variant and colour are two classes —
  `&.MuiButton-outlined.MuiButton-colorWarning`, `&.MuiAlert-standard.MuiAlert-colorError`.
  The old compound classes (`outlinedWarning`, `containedError`, `standardError`) no
  longer exist and silently do nothing.
- **Self-coloured elements:** theme overrides on `Button` use two classes, so `sx` colours on a `Button` lose.
  Elements that colour themselves by state (palette cells, segmented toggles) use `ButtonBase`.
- **Dialog content:** put the scroll-edge fade in `MuiDialogContent` under
  `@supports (animation-timeline: scroll())`, using the `null-scroll-edges` keyframes from `tokens.css`.
- **Dialog forms:** put a `<form>` inside a dialog as `<Box component="form">`, and make it a flex column in
  the `MuiDialog` paper override.

## 12. Do / Don't

**Do**
- Author only seeds; derive the rest with `color-mix()`.
- Use 1px hairlines and tonal steps for structure; show selection with a line.
- Use one shared component for status, tags, page header, confirm dialog, pagination, icons.
- Show shortcuts in tooltips; keep focus visible.
- Test every screen in the default dark theme, one light theme and on a 390px phone.

**Don't**
- No gradients on fills, text, logos, buttons or charts. The only exception is a colourless `mask-image`
  fade on a scrolling area.
- No glow, neon, `box-shadow: 0 0 Npx colour`, pulsing halos, ping rings.
- No glassmorphism / `backdrop-filter` panels.
- No radius above 6px, no pill buttons, no circular icon buttons or avatars.
- No shadow on in-flow elements; no card-per-everything grids; no hero illustrations.
- No second accent hue; no status colours as decoration, categories, roles or chart series.
- No caps outside eyebrows and table headers; no uppercase buttons or chips.
- No font sizes outside the scale; no weights 300/800+; no CDN fonts; no emoji.
- No filled icon sets and no mixing of icon families.
- No hard-coded hex in components (print styles excepted).
- No unpaginated long lists, no horizontal page scroll, no full-page spinners for tables.

## 13. Checklist before you finish

- [ ] Only seeds authored; every other colour is a `var(--…)` / `color-mix()`.
- [ ] A new or edited theme is re-measured: 4.5:1 for all six text-capable colours, ΔE ≥ 25 between the accent and each status.
- [ ] Exactly one accent hue; status colours used only for status, always with a word.
- [ ] `grep` finds no `gradient` (except mask fades), `blur(`, glow shadows, radius > 6px or stray hex.
- [ ] Every font size is a scale token; caps only on eyebrows and table headers.
- [ ] Fonts come from `fonts/`, one sans face per product, numbers tabular.
- [ ] Icons all come from the one stroke set; no `@mui/icons-material` or other icon packs.
- [ ] Icon buttons are named and tooltipped; `:focus-visible` is visible; reduced motion is respected.
- [ ] Dialog actions always visible, with a scroll-edge fade; long lists paginated; loading shows skeletons; empty states written.
- [ ] Looks right in `null` and one light theme, at 1440 / 1024 / 820 / 390px.
- [ ] Compared side by side with `reference.html` in the same theme and density.
