# Marrowfield Social — Quick start (one page) · v1.0 · 2026-10-31

> Two-minute read. Every number here comes from `tokens.json`; the full rules are in `design-system.md`. You do not need to read either to make a post.

## Your 5 colours
| | Hex | Use it for |
|---|---|---|
| Black (background) | `#0A0A0A` | the base of every feed post, Reel/Story and LinkedIn image. Not pure #000 — this one holds its edges in compressed video |
| Off-white (text) | `#F2F2EE` | body text and any headline that is not lime. Captions and the @marrowfield handle use the greyer `#A3A39C` |
| Lime (primary) | `#C8FF3D` | the one colour that says "us": headline words, key words, buttons, underline bars, the wordmark on black. **Never lime text on white or paper** — it disappears (measured 1.18:1 and 1.04:1). On a light base lime is only a block with black text inside |
| White (secondary) | `#FFFFFF` | the chip behind client screenshots. Screenshots never sit straight on black |
| Orange (accent) | `#FF4F1F` | **one small thing per post**: one sticker, badge or word. Black text on it, never white. On the paper carousel orange is a badge fill only, never a word |

**The paper set (case-study carousel only):** warm paper `#F4F1E8` background, ink `#121212` text, lime as a highlighter block behind one word, orange as a badge. Same type, same lime, same orange — just on paper so screenshots read.
**Lime-flood frame (hiring posts only, one per series):** lime background, black type, black wordmark, no orange.

## Your 2 fonts
- Headlines: **Anton** 400 (its only weight) — free (OFL licence, commercial use allowed), Google Fonts: `fonts.google.com/specimen/Anton`. Always CAPS. Portuguese accents (ã õ ç é) included
- Body: **Archivo** 400 and 600 — free (OFL), Google Fonts: `fonts.google.com/specimen/Archivo`. Sentence case
- One CSS line loads both: `family=Anton&family=Archivo:wght@400;600`. No third font, ever — "every post a different font" is the thing we are fixing

## 3 do · 3 don't
| Do | Don't |
|---|---|
| Huge type, one message per frame — headline max 6 words (hook max 4), CAPS, like a magazine cover | Blue gradients or pastels — if it could be a corporate agency slide, it is wrong |
| One orange surprise per post — one sticker, badge or word, never two | Stock photos of people laughing at laptops; no soft glow, no dreamy blur |
| Black + lime on every post, @marrowfield bottom-left, wordmark bottom-right | Rocket (or any) emojis, "guaranteed results" wording, a client's logo or numbers without written permission on file |

## Make a post in 5 steps
1. Pick the template and open it in Chrome:
   - `templates/feed-portrait-hook.html` — 1080×1350, black. Type-only feed post
   - `templates/story-reel-type.html` — 1080×1920, black. Reel cover / Story
   - `templates/carousel-case.html` — 1080×1350, paper. Case-study carousel (one file = one slide; export once per slide). The `<div id="frame">` has `data-theme="dark"` — despite the name, that switch turns on the **paper look** (warm paper + ink). Leave it in
   - `templates/li-post-black.html` — 1200×627, black. The normal LinkedIn post (black card in a white feed)
   - `templates/li-post-hire.html` — 1200×627, lime-flood. LinkedIn hiring post only — the one exception to the black base (no orange on this one)
2. Change the words marked `data-edit="text"`. Headline ≤ 6 words, hook ≤ 4, CAPS. Portuguese lines run longer, same limits apply. Leave `@marrowfield` where it is.
3. Swap the photo or screenshot marked `data-edit="image"`. Screenshots go inside the white chip (black set) or the ink-ruled card (paper set). Only use a client screenshot with written permission on file.
4. Add `?guides=1` to the address bar. Nothing may cross the dashed box. Count the orange: one, or none.
5. Export one file at a time with headless Chrome, for example
   `"$CHROME_PATH" --headless --screenshot=preview/feed-portrait-hook.png --window-size=1080,1350 --virtual-time-budget=20000 templates/feed-portrait-hook.html`
   (use the template's own width × height), or run `python3 render-previews.py` for all five. Post the PNG; the caption goes in the app.

## Where everything is
```
<brand folder>/
  brand-brief.md · brand-brief.json   what we agreed with you (M1)
  directions.md · directions.html     the 3 looks you chose from, and your pick (M2)
  design-system.md                    the full rules, in plain words
  tokens.json · tokens.css            every colour / size / spacing — edit here, not in the templates
  look-sheet.html · preview/          the system on one page, as pictures
  templates/                          the 5 editable HTML files above (feed-portrait-hook · story-reel-type · carousel-case · li-post-black · li-post-hire)
  render-previews.py                  exports all templates to preview/
  prompt-kit.md                       prompts for AI images and captions
  quick-start.md                      this page
  ASSUMPTIONS.md · CHANGELOG.md       what we guessed · what changed and when
  qc/ · PIPELINE.md                   the team's checks (you can ignore these)
```

## Before you post — 10-second check
- [ ] Body text is at least **40 px** on a 1080 canvas (**36 px** on the LinkedIn image); the headline reads at arm's length
- [ ] Only the 5 colours above; lime is never text on white or paper
- [ ] **One orange per post** — none on a lime-flood hiring frame, none if a status badge ("hiring" / "last call" / "closed") is on the frame
- [ ] Wordmark has clear space (the height of its capital M), is not stretched, and is lime-on-black, black-on-lime, ink-on-paper or paper-on-black — nothing else
- [ ] Text on a photo sits on the dark fade or a solid band, never on a face
- [ ] Story / Reel: nothing in the top **220 px**, bottom **420 px** or right **120 px** (feed and carousel: 60 / 72 px all round; LinkedIn 40 px)
- [ ] **@marrowfield** is bottom-left on the post (and on every carousel slide)
- [ ] **No client logo or number without written permission** on file — the stat block stays locked until it is
- [ ] **No "guaranteed results"** or any guarantee wording; no emoji on the image or in the caption
- [ ] AI-generated image? Label it **"Image: AI-generated"**, 28 px, grey `#A3A39C`, bottom-right inside the safe area · same two fonts as yesterday (Anton + Archivo)
