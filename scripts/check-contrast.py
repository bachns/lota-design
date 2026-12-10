#!/usr/bin/env python3
"""Check every theme in tokens.css against the LOTA v2.1 colour rules.

For each [data-theme] (and the :root default) it rebuilds --panel, --surface and
--muted the same way tokens.css does (color-mix in sRGB), then checks:

  * --text, --muted, --accent, --green, --amber, --red  >= 4.5:1 on --panel, --surface, --bg
  * --accent is at least dE 25 (CIELAB, D65) from --green, --amber and --red

Usage:  python3 scripts/check-contrast.py [path/to/tokens.css] [--markdown]
Exit status is 1 if any theme fails. Standard library only.
"""
import math
import re
import sys
from pathlib import Path

MIN_CONTRAST = 4.5
MIN_DELTA_E = 25
FOREGROUNDS = ("text", "muted", "accent", "green", "amber", "red")
STATUS = ("green", "amber", "red")


def hex_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def mix(a, b, wa):
    """color-mix(in srgb, a wa, b): interpolate the encoded sRGB channels."""
    return tuple(x * wa + y * (1 - wa) for x, y in zip(a, b))


def _lin(v):
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def luminance(c):
    r, g, b = map(_lin, c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def lab(c):
    r, g, b = map(_lin, c)
    x = (r * 0.4124 + g * 0.3576 + b * 0.1805) / 0.95047
    y = r * 0.2126 + g * 0.7152 + b * 0.0722
    z = (r * 0.0193 + g * 0.1192 + b * 0.9505) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))


def delta_e(a, b):
    return math.dist(lab(a), lab(b))


def parse(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    seed_re = re.compile(r"--(bg|text|accent|green|amber|red):\s*(#[0-9a-fA-F]{3,6})")
    muted_re = re.compile(r"--muted:\s*color-mix\(in srgb,\s*var\(--text\)\s*(\d+)%")
    themes = {}

    root = re.search(r":root\s*\{(.*?)\n\}", css, re.S).group(1)
    themes["lota"] = dict(seed_re.findall(root))
    default_muted = int(muted_re.search(root).group(1))

    # The block that lists the light themes and holds their derivation.
    light_block = re.search(r"((?:\[data-theme=\"[\w-]+\"\],\s*)+\[data-theme=\"[\w-]+\"\])\s*\{(.*?)\}", css, re.S)
    light = set(re.findall(r"\[data-theme=\"([\w-]+)\"\]", light_block.group(1)))
    light_muted = int(muted_re.search(light_block.group(2)).group(1))
    panel_m = re.search(r"--panel:\s*color-mix\(in srgb,\s*var\(--bg\)\s*(\d+)%,\s*#ffffff\)", light_block.group(2))
    light_panel = int(panel_m.group(1)) if panel_m else 28

    overrides = {}
    for name, body in re.findall(r"\[data-theme=\"([\w-]+)\"\]\s*\{([^}]*)\}", css):
        seeds = dict(seed_re.findall(body))
        if "bg" in seeds:
            themes[name] = seeds
        m = muted_re.search(body)
        if m:
            overrides[name] = int(m.group(1))

    out = {}
    for name, s in themes.items():
        is_light = name in light
        muted = overrides.get(name, light_muted if is_light else default_muted)
        out[name] = dict(s, light=is_light, muted_pct=muted, light_panel=light_panel)
    return out


def check(name, t):
    bg, text = hex_rgb(t["bg"]), hex_rgb(t["text"])
    if t["light"]:
        surfaces = {"panel": mix(bg, (1, 1, 1), t["light_panel"] / 100), "surface": mix(bg, text, 0.94), "bg": bg}
    else:
        surfaces = {"panel": mix(bg, text, 0.90), "surface": mix(bg, text, 0.95), "bg": bg}
    colours = {k: hex_rgb(t[k]) for k in ("text", "accent", "green", "amber", "red")}
    colours["muted"] = mix(text, bg, t["muted_pct"] / 100)

    worst = {k: min(contrast(colours[k], s) for s in surfaces.values()) for k in FOREGROUNDS}
    de = {k: delta_e(colours["accent"], colours[k]) for k in STATUS}
    problems = [f"{k} {v:.2f}:1" for k, v in worst.items() if v < MIN_CONTRAST]
    problems += [f"accent~{k} dE {v:.0f}" for k, v in de.items() if v < MIN_DELTA_E]
    return worst, de, problems


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    markdown = "--markdown" in sys.argv
    path = Path(args[0]) if args else Path(__file__).resolve().parent.parent / "skills/lota-design/tokens.css"
    themes = parse(path.read_text(encoding="utf-8"))

    failed = 0
    if markdown:
        print("| Theme | text | muted | accent | green | amber | red | min ΔE accent |")
        print("| :-- | --: | --: | --: | --: | --: | --: | --: |")
    for name, t in themes.items():
        worst, de, problems = check(name, t)
        failed += bool(problems)
        if markdown:
            cells = " | ".join(f"{worst[k]:.2f}" for k in FOREGROUNDS)
            print(f"| `{name}` | {cells} | {min(de.values()):.0f} |")
        else:
            status = "FAIL " + ", ".join(problems) if problems else "ok"
            lowest = min(worst.values())
            print(f"{name:18} {'light' if t['light'] else 'dark ':5}  lowest {lowest:5.2f}:1  "
                  f"min dE {min(de.values()):3.0f}  {status}")
    if not markdown:
        print(f"\n{len(themes)} themes, {failed} failing (rules: >= {MIN_CONTRAST}:1, accent dE >= {MIN_DELTA_E})")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
