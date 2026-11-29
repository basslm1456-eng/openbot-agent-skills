# Halbrook AI — Quick start (one page) · v1.0 · 2026-10-31 · direction "Ruled Ink"

> Two-minute read. Every number here comes from `tokens.json`; the full rules are in `design-system.md`. You do not need to read either to make a post. The look in one line: a figure from a paper you trust — warm paper, ink text, one thin line, one small red marker.

## Your 5 colours
| | Hex | Use it for |
|---|---|---|
| Paper (background) | `#F7F4EE` | the base of every LinkedIn image, carousel slide, X image and website share image. Warm white, never pure white |
| Ink (text) | `#161B26` | headlines, body, the 1 px rules (thin lines) and the wordmark. Labels and captions use slate `#5C6670`; the footnote / handle line uses `#626B77` |
| Deep ink blue (primary) | `#1C2D4F` | the "Book a demo" button, link text, a 2 px underline — at most one filled blue block per frame. Most posts have no blue at all, and that is correct |
| Slate (secondary) | `#5C6670` | small labels above the headline (`FIG. 1 · BILL OF LADING`), tick marks, captions, the thin lines inside a figure |
| Vermilion (accent) | `#C73E1D` | **one marker per frame**: one dot, one underline, one number or one small badge. Never a paragraph, never a background bigger than a badge |

**Cards and screenshot mats** sit on the slightly deeper paper `#EEEAE1` with a 1 px ink border, no shadow.
**Dark set (YouTube thumbnails only; carousel optional):** ink `#161B26` background, paper `#F7F4EE` text, labels `#9AA3AE`, vermilion becomes `#E8745A`. Never dark for LinkedIn, X or the share image — light is the main look.

## Your 2 fonts (+ one for Japanese, one for numbers)
- Headlines and body: **IBM Plex Sans** — headlines 500 / 600, body 400 / 500 — free (OFL licence, commercial use allowed), Google Fonts: `fonts.google.com/specimen/IBM+Plex+Sans`. Headlines in sentence case, no exclamation marks
- Japanese posts: **Noto Sans JP** 400 / 500 / 700 — free (OFL), Google Fonts: `fonts.google.com/specimen/Noto+Sans+JP`. On a Japanese post it goes first; line-height 1.5, no letter-spacing, at most 12 characters per headline line on a 1080 canvas
- Figure labels, tables and the handle line (optional): **IBM Plex Mono** 400 / 500 — free (OFL), Google Fonts: `fonts.google.com/specimen/IBM+Plex+Mono`
- Every number uses tabular figures (digits of equal width, so columns line up): the templates set `font-variant-numeric: tabular-nums` for you. No other font, ever

## 3 do · 3 don't
| Do | Don't |
|---|---|
| Thin 1 px rules, a small clear label, nothing decorative — like a figure in a scientific journal (your first like) | Purple-to-blue "AI" gradients — or any gradient, anywhere (your first dislike) |
| White space and **one vermilion marker** per frame — like the architecture site you showed us (your second like) | Robot faces, brains, neural-net glow, neon, circuit boards — anything sci-fi (your second dislike) |
| Say the limit plainly: a "flagged" number is content, not a confession — one sentence, then stop | "100% accurate", "replaces your team", or an AI-generated face (your must-avoid list) |

## Make a post in 5 steps
1. Pick the template and open it in Chrome:
   - `templates/li-post-insight.html` — 1200×627, paper. LinkedIn post image (one insight, figure-style)
   - `templates/carousel-slide.html` — 1080×1350, paper. One file = one slide; export once per slide. For a dark slide set `data-theme="dark"` on the `<html>` tag. LinkedIn takes a carousel as a PDF: combine the slide PNGs into one PDF before uploading
   - `templates/yt-thumbnail.html` — 1280×720, dark set. Headline ≤ 4 words; your real talking-head photo, never an AI face
   - `templates/web-og.html` — 1200×630, paper. Website share image — **also your X post image** (you confirmed this at M3)
2. Change the words marked `data-edit="text"`. Headline ≤ 6 words (thumbnail ≤ 4), sentence case, no "!". Put "Ledgerline" on product posts; it is not needed on every post.
3. Swap the screenshot or photo marked `data-edit="image"`. Screenshots go on the paper mat inside the 1 px ink frame; a callout is a thin slate line ending in a vermilion dot. Team photos: office daylight, people at work, not posing. Text on a photo sits on the solid ink band (the dark strip behind the text) — the band is flat, never a fade.
4. Add `?guides=1` to the address bar. Nothing may cross the dashed box (the safe area). Count the vermilion: one, or none.
5. Export one file at a time with headless Chrome, for example
   `"$CHROME_PATH" --headless --screenshot=preview/li-post-insight.png --window-size=1200,627 --virtual-time-budget=20000 templates/li-post-insight.html`
   (use the template's own width × height; the `--virtual-time-budget=20000` part is what lets the fonts load), or run `python3 render-previews.py` for all four. Post the PNG; the caption goes in the app.

## Where everything is
```
<brand folder>/
  brand-brief.md · brand-brief.json   what we agreed with you (M1)
  directions.md · directions.html     the 3 looks you chose from, and your pick (M2)
  design-system.md                    the full rules, in plain words
  tokens.json · tokens.css            every colour / size / spacing — edit here, not in the templates
  look-sheet.html · preview/          the system on one page, as pictures
  logo/draft-wordmark.svg             DRAFT wordmark, ink — AI-generated, not a final logo; a starting point for a designer
  logo/draft-wordmark-dark.svg        the same draft in paper, for dark slides and thumbnails (both are outlined paths: no font needed)
  templates/                          one editable HTML per format (the 4 files above)
  render-previews.py                  exports all templates to preview/
  prompt-kit.md                       prompts for AI images and captions (English + Japanese context)
  quick-start.md                      this page
  ASSUMPTIONS.md · CHANGELOG.md       what we guessed · what changed and when
  qc/ · PIPELINE.md                   the team's checks (you can ignore these)
```

## Before you post — 10-second check
- [ ] Body text is at least **32 px** on the 1200-wide images (LinkedIn, X, share) and **42 px** on the 1080-wide carousel; the footnote / handle line is never under **24 px** (1200) / **28 px** (1080)
- [ ] Only the colours above, nothing new; thumbnails use the dark set, everything else stays on paper
- [ ] **One vermilion marker** per frame — one dot, underline, number or badge, or none
- [ ] **No gradient anywhere** — the band behind text on a photo is a solid ink strip, not a fade; no glow, no shadow, no 3-D mockup
- [ ] Nothing in the outer **40 px** of a LinkedIn / X / share image, the outer **72 px** of a carousel slide, or the top **40 px** / bottom **120 px** of a thumbnail (the duration badge lives there)
- [ ] Wordmark has clear space (the height of its lowercase "h") on every side, is ink on paper or paper on ink, is at least 160 px wide on LinkedIn / 200 px on a carousel / 180 px on a thumbnail, and is never stretched or recoloured
- [ ] **No "100% accurate", no "replaces your team"**, no hype words (revolutionary, game-changing, magic), no exclamation marks, no emoji
- [ ] **No AI-generated faces or people**, anywhere; product screenshots are the real Ledgerline UI, never a mock
- [ ] **"Ledgerline" is on the post if it is a product post**; Japanese text has line-height 1.5 and at most 12 characters per headline line
- [ ] AI-generated texture or diagram? Label it **"AI-generated illustration — not a real document or person"** at footnote size on the footnote line · same fonts as yesterday (IBM Plex Sans + Noto Sans JP)
