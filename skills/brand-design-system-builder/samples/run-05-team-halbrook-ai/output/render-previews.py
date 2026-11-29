#!/usr/bin/env python3
"""Render every template in templates/ to preview/ with headless Chrome — Halbrook AI.

Per template: the clean export and a -guides twin (safe-area box on). The carousel is rendered in both
themes (carousel-slide = light, carousel-slide-dark = dark) by swapping data-theme on <html> in a temp copy.
One Chrome process per file (a shell loop over paths with spaces rendered nothing).
Why temp copies: headless Chrome returns a blank screenshot for a file:// URL with ?query or #hash,
so the guides switch is injected as class="show-guides" on <body> (matched after </head>, never the
<body> mentioned in the HOW TO EDIT comment). Chrome path from $CHROME_PATH.
--virtual-time-budget=20000 waits for Google Fonts.

Usage: python3 render-previews.py [stem ...]   e.g. python3 render-previews.py yt-thumbnail
"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TPL, OUT = HERE / "templates", HERE / "preview"
CHROME = os.environ.get("CHROME_PATH", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
# stem -> (source template, width, height, theme or None)
JOBS = {
    "li-post-insight": ("li-post-insight", 1200, 627, None),
    "carousel-slide": ("carousel-slide", 1080, 1350, "light"),
    "carousel-slide-dark": ("carousel-slide", 1080, 1350, "dark"),
    "yt-thumbnail": ("yt-thumbnail", 1280, 720, None),
    "web-og": ("web-og", 1200, 630, None),
}


def shot(src: Path, png: Path, w: int, h: int) -> bool:
    cmd = [CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars",
           f"--window-size={w},{h}", "--virtual-time-budget=20000", f"--screenshot={png}", src.as_uri()]
    subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    return png.exists() and png.stat().st_size > 10_000


def main() -> int:
    if not Path(CHROME).exists():
        print(f"Chrome not found at {CHROME} — set CHROME_PATH")
        return 1
    OUT.mkdir(exist_ok=True)
    only = set(sys.argv[1:])
    ok = True
    for stem, (src_stem, w, h, theme) in JOBS.items():
        if only and stem not in only and src_stem not in only:
            continue
        html = (TPL / f"{src_stem}.html").read_text(encoding="utf-8")
        if theme:
            html = html.replace('<html lang="en" data-theme="light">', f'<html lang="en" data-theme="{theme}">', 1)
        for guides in (False, True):
            body = html.replace("</head>\n<body>", '</head>\n<body class="show-guides">', 1) if guides else html
            name = stem + ("-guides" if guides else "")
            tmp = TPL / f".__{name}.html"   # same folder so the relative --logo path still resolves
            tmp.write_text(body, encoding="utf-8")
            try:
                good = shot(tmp, OUT / f"{name}.png", w, h)
            finally:
                tmp.unlink(missing_ok=True)
            print(("ok   " if good else "FAIL ") + f"{name}.png {w}x{h}")
            ok &= good
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
