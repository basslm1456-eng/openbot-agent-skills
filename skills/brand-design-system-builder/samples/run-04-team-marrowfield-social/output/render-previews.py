#!/usr/bin/env python3
"""Render every template in templates/ to preview/ with headless Chrome — Marrowfield Social.

Two PNGs per template: the clean export and a -guides twin (safe-area box on).
One Chrome process per file (a shell loop over paths with spaces rendered nothing).
Why temp copies: headless Chrome returns a blank screenshot for a file:// URL with ?query or #hash,
so the guides switch is injected as class="show-guides" on <body> in a temporary copy.
Chrome path from $CHROME_PATH. --virtual-time-budget=20000 waits for Google Fonts.
Usage: python3 render-previews.py [stem ...]   (no args = all four)
"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TPL, OUT = HERE / "templates", HERE / "preview"
CHROME = os.environ.get("CHROME_PATH", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
SIZES = {
    "feed-portrait-hook": (1080, 1350),
    "story-reel-type": (1080, 1920),
    "carousel-case": (1080, 1350),
    "li-post-hire": (1200, 627),
    "li-post-black": (1200, 627),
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
    for stem, (w, h) in SIZES.items():
        if only and stem not in only:
            continue
        html = (TPL / f"{stem}.html").read_text(encoding="utf-8")
        for guides in (False, True):
            # match "</head>\n<body>" — a naive "<body" replace would hit the HOW TO EDIT comment first
            body = html.replace("</head>\n<body>", '</head>\n<body class="show-guides">', 1) if guides else html
            name = stem + ("-guides" if guides else "")
            tmp = TPL / f".__{name}.html"   # same folder so relative logo/photo paths still resolve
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
