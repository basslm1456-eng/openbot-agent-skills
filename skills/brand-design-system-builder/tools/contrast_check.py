#!/usr/bin/env python3
"""contrast_check.py — verify text/background contrast for a brand tokens.json (WCAG 2.x relative luminance).

Usage
  python3 contrast_check.py tokens.json            # check every pair in color.pairs, print a table, exit 1 on FAIL
  python3 contrast_check.py tokens.json --write    # same, and write the measured ratio back into each pair
  python3 contrast_check.py '#1a1a1a' '#ffffff'     # one-off ratio between two colours
  python3 contrast_check.py tokens.json --css out.css   # also emit tokens.css (CSS variables) from the roles

A pair is  {"fg": "<role or hex>", "bg": "<role or hex>", "use": "...", "min": 4.5}
Roles resolve from color.roles, then color.dark (prefix "dark:" to force the dark set, e.g. "dark:text-1").
A pair with ratio < min FAILS unless it carries "override": "<member's reason>", which prints as OVERRIDE.
No third-party packages. Python 3.8+.
"""
import json
import re
import sys
from pathlib import Path

HEX = re.compile(r"^#([0-9a-fA-F]{6})$")
RGBA = re.compile(r"^rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)$")


def parse(c: str):
    c = c.strip()
    m = HEX.match(c)
    if m:
        h = m.group(1)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (1.0,)
    m = RGBA.match(c)
    if m:
        r, g, b = (float(m.group(i)) for i in (1, 2, 3))
        a = float(m.group(4)) if m.group(4) is not None else 1.0
        return (r, g, b, a)
    raise ValueError(f"unsupported colour: {c!r} (use #rrggbb or rgb()/rgba())")


def composite(fg, bg):
    """Alpha-composite fg over an opaque bg (both rgba tuples) → opaque rgb."""
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3))


def luminance(rgb):
    def ch(v):
        v = v / 255.0
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg: str, bg: str) -> float:
    f, b = parse(fg), parse(bg)
    if b[3] < 1.0:  # background with alpha: assume it sits on white unless caller composited already
        b = composite(b, (255, 255, 255, 1.0)) + (1.0,)
    f_rgb = composite(f, b) if f[3] < 1.0 else f[:3]
    l1, l2 = luminance(f_rgb), luminance(b[:3])
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def resolve(name: str, roles: dict, dark: dict):
    if name.startswith("dark:"):
        key = name[5:]
        return dark.get(key) or roles.get(key) or key
    if name.startswith("#") or name.startswith("rgb"):
        return name
    return roles.get(name, name)


def emit_css(tokens: dict, path: Path):
    lines = [":root {"]
    for k, v in tokens.get("color", {}).get("roles", {}).items():
        lines.append(f"  --color-{k}: {v};")
    fams = tokens.get("type", {}).get("families", {})
    for role, fam in fams.items():
        fb = fam.get("fallback", 'system-ui, -apple-system, "Segoe UI", sans-serif')
        lines.append(f'  --font-{role}: "{fam["name"]}", {fb};')
    for canvas, scale in tokens.get("type", {}).get("scale", {}).items():
        for role, px in scale.items():
            lines.append(f"  --size-{canvas}-{role}: {px}px;")
    for i, s in enumerate(tokens.get("space", {}).get("steps", [])):
        lines.append(f"  --space-{i + 1}: {s}px;")
    for k, v in tokens.get("radius", {}).items():
        lines.append(f"  --radius-{k}: {v}px;")
    for k, v in tokens.get("shadow", {}).items():
        lines.append(f"  --shadow-{k}: {v};")
    mo = tokens.get("motion", {})
    if mo:
        lines.append(f"  --ease: {mo.get('ease', 'ease-out')};")
        lines.append(f"  --enter-ms: {mo.get('enter_ms', 300)}ms;")
        lines.append(f"  --exit-ms: {mo.get('exit_ms', 200)}ms;")
    lines.append("}")
    dark = tokens.get("color", {}).get("dark", {})
    if dark:
        lines.append('[data-theme="dark"] {')
        for k, v in dark.items():
            lines.append(f"  --color-{k}: {v};")
        lines.append("}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {path}")


def main(argv):
    if len(argv) >= 2 and (argv[0].startswith("#") or argv[0].startswith("rgb")):
        print(f"{argv[0]} on {argv[1]}: {ratio(argv[0], argv[1])}:1")
        return 0
    if not argv:
        print(__doc__)
        return 2
    path = Path(argv[0])
    tokens = json.loads(path.read_text(encoding="utf-8"))
    color = tokens.get("color", {})
    roles, dark, pairs = color.get("roles", {}), color.get("dark", {}), color.get("pairs", [])
    if not pairs:
        print("no color.pairs in tokens — add the text/background pairs the templates use")
        return 2
    fails = 0
    print(f"{'use':<34} {'fg':<22} {'bg':<22} {'ratio':>6} {'min':>4}  result")
    for p in pairs:
        fg, bg = resolve(p["fg"], roles, dark), resolve(p["bg"], roles, dark)
        r = ratio(fg, bg)
        p["ratio"] = r
        ok = r >= float(p.get("min", 4.5))
        if ok:
            res = "PASS"
        elif p.get("override"):
            res = f"OVERRIDE ({p['override']})"
        else:
            res = "FAIL"
            fails += 1
        print(f"{p.get('use', '')[:34]:<34} {p['fg'][:22]:<22} {p['bg'][:22]:<22} {r:>6} {p.get('min', 4.5):>4}  {res}")
    if "--write" in argv:
        path.write_text(json.dumps(tokens, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"ratios written back to {path}")
    if "--css" in argv:
        emit_css(tokens, Path(argv[argv.index("--css") + 1]))
    print(f"\n{len(pairs) - fails}/{len(pairs)} pass" + (f" · {fails} FAIL" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
