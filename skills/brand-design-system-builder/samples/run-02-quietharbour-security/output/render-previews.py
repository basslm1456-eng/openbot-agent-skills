#!/usr/bin/env python3
"""Render every template in templates/ to preview/ with headless Chrome.

Writes two PNGs per template: the clean export and a -guides version (safe-area box on).
carousel-slide.html is rendered in both themes. Chrome path from $CHROME_PATH.
Why temp copies: headless Chrome on macOS returned a blank screenshot for file URLs carrying
?query or #hash, so the switches are injected into a temporary copy instead of the URL.
"""
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TPL, OUT = HERE / "templates", HERE / "preview"
CHROME = os.environ.get("CHROME_PATH", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
SIZES = {"li-post-insight": (1200, 627), "yt-thumbnail": (1280, 720), "carousel-slide": (1080, 1350), "profile": (1000, 1000)}
THEMES = {"carousel-slide": ["dark", "light"]}


def shot(src: Path, png: Path, w: int, h: int):
    cmd = [CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars",
           f"--window-size={w},{h}", "--virtual-time-budget=8000", f"--screenshot={png}", src.as_uri()]
    subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return png.exists() and png.stat().st_size > 10_000


def main():
    if not Path(CHROME).exists():
        print(f"Chrome not found at {CHROME} — set CHROME_PATH"); return 1
    OUT.mkdir(exist_ok=True)
    ok = True
    for stem, (w, h) in SIZES.items():
        html = (TPL / f"{stem}.html").read_text(encoding="utf-8")
        for theme in THEMES.get(stem, [None]):
            for guides in (False, True):
                body = html
                if theme:
                    # swap the attribute on the #frame element only (the CSS selector also contains data-theme="dark")
                    body = body.replace('<div id="frame" data-format="carousel" data-brand="Quietharbour Security" data-theme="dark">',
                                        f'<div id="frame" data-format="carousel" data-brand="Quietharbour Security" data-theme="{theme}">', 1)
                if guides:
                    body = body.replace("<body>", '<body class="guides">', 1)
                name = stem + (f"-{theme}" if theme else "") + ("-guides" if guides else "")
                tmp = OUT / f".__{name}.html"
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
