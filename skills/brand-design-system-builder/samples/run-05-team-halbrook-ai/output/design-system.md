# Halbrook AI — Design System v1.0 · 2026-10-31 · direction "Ruled Ink"

> Status: Confirmed by member — M4 2026-10-31 "Accepted. No vermilion in the wordmark, keep it ink only." · values live in tokens.json (tokens win over prose)

## 1. Principles
Every post looks like a figure from a paper you trust: warm paper, ink text, one thin rule, a clear label, numbers that line up. We explain the hard thing in one sentence and stop. One vermilion marker per frame shows where to look — never more, never as decoration. We show where Ledgerline is not sure as plainly as where it is right; a "flagged" number is content, not a confession. Nothing glows, nothing fades from purple to blue, nothing has a brain in it.

## 2. Logo direction & lockup
| | |
|---|---|
| Mark type | wordmark — lowercase "halbrook ai", no symbol |
| Shape family | geometric-humanist (IBM Plex Sans letterforms), stroke medium, square terminals |
| Built from | IBM Plex Sans Medium 500 · letter-spacing 0 · one em of empty space between "halbrook" and "ai" (the space is the mark) · ink `#161B26` |
| Must never look like | a tech monogram in a rounded square · an "AI" badge with a spark or a brain · a gradient or outlined word |
| Clear space | height of the lowercase "h" on every side |
| Minimum size | profile 110 px circle (set the mark at ≥ 70 % of the circle width) · watermark 48 px wide · li-post 160 px · carousel 200 px · yt-thumbnail 180 px (no print use — brief) |
| Versions | ink `#161B26` on paper and surface · paper `#F7F4EE` on ink `#161B26` and dark surface · no other colour, never vermilion, never primary blue |
| Never | stretch · rotate · recolour · add effects · close the gap between the words · put it on a photo without the scrim |
| Files | `logo/draft-wordmark.svg` (ink) · `logo/draft-wordmark-dark.svg` (paper) — text outlined to paths from IBM Plex Sans Medium 500 with fontTools, self-contained (works in `<img>`, CSS mask, background-image; no font loading), viewBox tight to the glyphs, scale by width only · `preview/logo-draft.png` — **draft, AI-generated, not a final logo**; the member asked for "a draft wordmark to react to" |

## 3. Colour
| Role | Hex | Use |
|---|---|---|
| bg | `#F7F4EE` | paper — every light post, carousel slide, LinkedIn and share image |
| surface | `#EEEAE1` | card, screenshot mat, caption band on light |
| text-1 / text-2 / text-3 | `#161B26` / `#5C6670` / `#626B77` | body + headlines / labels, ticks, captions / footnotes, handle line |
| primary | `#1C2D4F` | deep ink blue — buttons, link text, 2 px underline, one filled block per frame |
| on-primary | `#F7F4EE` | text on primary |
| secondary | `#5C6670` | slate — the rule and label colour of the figure style (same hex as text-2 on purpose) |
| accent | `#C73E1D` | vermilion marker — one per frame: a dot, an underline, a number, a callout; never a paragraph |
| on-accent | `#F7F4EE` | text on a vermilion badge |
| success / warning / danger | `#2E6B3F` / `#8A5A00` / `#8E1F14` | checked / needs review / failed — always with an icon or word, never colour alone |
| rule / hairline | `#161B26` 1 px / `#D9D5CC` 1 px | the only decoration allowed / table lines |
| scrim | `rgba(22,27,38,0.72)` | solid translucent ink band for text on team photos — never a gradient fade |

**Dark set** (YouTube thumbnails always; carousel optional; never for li-post, x-post or web-og — the brief says light is the main look)
| Role | Hex | Role | Hex |
|---|---|---|---|
| bg | `#161B26` | surface | `#212838` |
| text-1 / text-2 / text-3 | `#F7F4EE` / `#9AA3AE` / `#8089A0` | primary / on-primary | `#F7F4EE` / `#161B26` (paper button on ink) |
| accent / on-accent | `#E8745A` / `#161B26` | success / warning / danger | `#6FBF8A` / `#E0B04A` / `#F08A7A` |
| rule / hairline | `#F7F4EE` / `#2E3647` | scrim | `rgba(22,27,38,0.72)` |

**Contrast pairs (measured, `tools/contrast_check.py`, 2026-10-31 — 27/27 pass)**
| Use | Text | Background | Ratio | Min | Result |
|---|---|---|---|---|---|
| body on paper | text-1 | bg | 15.69 | 4.5 | PASS |
| labels, captions on paper | text-2 | bg | 5.33 | 4.5 | PASS |
| footnote, handle line on paper | text-3 | bg | 4.92 | 4.5 | PASS |
| body on card | text-1 | surface | 14.35 | 4.5 | PASS |
| label on card | text-2 | surface | 4.87 | 4.5 | PASS |
| button text | on-primary | primary | 12.44 | 4.5 | PASS |
| link / underlined text on paper | primary | bg | 12.44 | 4.5 | PASS |
| vermilion label or number on paper | accent | bg | 4.63 | 4.5 | PASS |
| vermilion marker on card (marker only, not label text) | accent | surface | 4.23 | 3 | PASS |
| text on vermilion badge | on-accent | accent | 4.63 | 4.5 | PASS |
| "checked" label | success | bg | 5.81 | 4.5 | PASS |
| "needs review" label | warning | bg | 5.40 | 4.5 | PASS |
| "failed" label | danger | bg | 8.12 | 4.5 | PASS |
| paper text on solid ink band over a photo (worst case: band over white) | on-primary | scrim | 6.22 | 4.5 | PASS |
| thumbnail headline on ink | dark:text-1 | dark:bg | 15.69 | 3 | PASS |
| body on ink (carousel dark) | dark:text-1 | dark:bg | 15.69 | 4.5 | PASS |
| label on ink | dark:text-2 | dark:bg | 6.75 | 4.5 | PASS |
| footnote on ink | dark:text-3 | dark:bg | 4.93 | 4.5 | PASS |
| body on dark card | dark:text-1 | dark:surface | 13.42 | 4.5 | PASS |
| label on dark card | dark:text-2 | dark:surface | 5.77 | 4.5 | PASS |
| button text (paper button on ink) | dark:on-primary | dark:primary | 15.69 | 4.5 | PASS |
| vermilion word on ink | dark:accent | dark:bg | 5.81 | 4.5 | PASS |
| vermilion label on dark card | dark:accent | dark:surface | 4.97 | 4.5 | PASS |
| text on vermilion badge (dark) | dark:on-accent | dark:accent | 5.81 | 4.5 | PASS |
| "checked" label (dark) | dark:success | dark:bg | 7.79 | 4.5 | PASS |
| "needs review" label (dark) | dark:warning | dark:bg | 8.60 | 4.5 | PASS |
| "failed" label (dark) | dark:danger | dark:bg | 7.07 | 4.5 | PASS |

Rules: one primary carries the brand (deep ink blue, used sparingly — most frames are ink on paper with no blue at all) · one accent (vermilion), one marker per frame · `max_saturated_per_frame` = 2: primary (ink blue, buttons only) + accent (one vermilion marker) · colour is never the only carrier of meaning (status colours always carry a word or icon) · vermilion text on a card is a marker (dot, underline, big number ≥ 56 px), not label text (4.23:1) · no gradients anywhere — including the photo scrim, which is a solid translucent ink band, not a fade · no purple, no neon.

## 4. Typography
| Role | Family | Weights | Scripts | Licence |
|---|---|---|---|---|
| Heading | IBM Plex Sans | 500, 600 | Latin | OFL |
| Body | IBM Plex Sans | 400, 500 | Latin | OFL |
| Japanese (heading + body) | Noto Sans JP | 400, 500, 700 | Japanese + Latin | OFL |
| Numbers / figure labels (optional) | IBM Plex Mono | 400, 500 | Latin | OFL |

CSS stacks: heading + body `"IBM Plex Sans", "Noto Sans JP", system-ui, -apple-system, "Segoe UI", sans-serif` · Japanese post `"Noto Sans JP", "IBM Plex Sans", system-ui, sans-serif` (JP family first when the post is Japanese) · mono `"IBM Plex Mono", "Noto Sans JP", ui-monospace, Menlo, monospace`. All verified on Google Fonts 2026-10-31. Numbers everywhere: `font-variant-numeric: tabular-nums` (Plex Sans has them; the mono is for the figure-caption feel only).

**Size scale (px)**
| Role | 1080-wide (carousel 1080×1350) | 1200-wide (li-post · web-og · x-post) | 1280×720 thumbnail | Document (pt) |
|---|---|---|---|---|
| hook / display | 104 | 80 | — | — |
| headline | 80 | 64 | 110 (≤ 4 words) | 24 |
| title | 60 | 48 | — | 16 |
| body | 42 | 32 | avoid | 11 |
| label / badge | 28 | 24 | 40 | 9 |
| caption bar | 34 (video 44) | — | — | — |
| button | 32 | 26 | — | — |
| number / stat | 144 | 96 | — | — |
| footnote / handle line | 28 | 24 | — | — |

Line-height: heading 1.15 · body 1.5 · caption 1.4 · numbers 1.0 · **Japanese ≥ 1.5, no exceptions** · letter-spacing: heading −0.01 em · body 0 · labels +0.06 em (Latin caps only, ≤ 3 words) · Japanese 0 · case: sentence-case headlines, no exclamation marks; labels upper (Latin) or as written (Japanese) · Japanese headlines ≤ 12 characters per line at 1080 wide · all text rendered through Chrome/HTML, never PIL.

## 5. Spacing & layout
Base 8 px · steps 4 / 8 / 16 / 24 / 32 / 48 / 64 / 96 / 120 · radius sm 2 · md 4 · lg 8 · pill 999 (badges only) · shadow none · borders: rule `1px solid #161B26` · hairline `1px solid #D9D5CC` · card and screenshot frame `1px solid #161B26`
| Format | Canvas | Margin | Safe area (top / bottom / left / right) | Columns |
|---|---|---|---|---|
| li-post | 1200×627 | 48 | 40 / 40 / 40 / 40 | 12, gutter 24 |
| carousel (LinkedIn PDF) | 1080×1350 | 96 | 72 / 72 / 72 / 72 | 6, gutter 24 |
| yt-thumbnail | 1280×720 | 48 | 40 / 120 / 40 / 40 (duration badge bottom-right) | 12, gutter 24 |
| web-og | 1200×630 | 48 | 40 / 40 / 40 / 40 | 12, gutter 24 |
| x-post | 1200×630 — reuses the web-og file | 48 | 40 / 40 / 40 / 40 | 12, gutter 24 |

Figure-style layout rules: one 1 px rule at the top of the content block and one at the bottom; at most one divider between; everything left-aligned to the margin; a slate label (`FIG. 1 · BILL OF LADING`) above the headline; numbers right-aligned in tables with hairlines; empty space is content — never fill it.

## 6. Components
| Component | Size / font | Colour roles | Radius · padding | Notes |
|---|---|---|---|---|
| Headline block | Plex Sans 600 · 80 (1080) / 64 (1200) / 110 (thumb) · lh 1.15 | text-1 on bg | 0 · 0 | ≤ 6 words (thumbnail ≤ 4); one word may be accent |
| Body block | Plex Sans 400 · 42 / 32 · lh 1.5 · max 7 words per line | text-1 on bg or surface | 0 · 0 | one paragraph max per frame |
| Label / badge | Plex Mono 500 or Plex Sans 500 · 28 / 24 · caps +0.06 em | text-2 on bg · badge: on-accent on accent | 2 · 8×14 | the vermilion badge counts as the frame's one marker |
| Button / CTA | Plex Sans 500 · `button` 32 / 26 | on-primary on primary | 2 · 14×24 | "Book a demo" — the only filled primary block per frame; it may share the frame with the one vermilion marker (2 saturated colours max) |
| Card | surface + 1 px rule border | text-1 / text-2 on surface | 2 · 24×28 | no shadow; a figure label top-left |
| Quote | Plex Sans 500 · 60 / 48 · lh 1.3 | text-1 on bg, 2 px primary rule on the left | 0 · 0 0 0 24 | attribution in text-2, Plex Mono 28 / 24 |
| Number / stat | Plex Sans 600 · 144 / 96 · tabular · lh 1.0 | text-1 (or accent for the one number that matters) | 0 · 0 | unit in text-2 at label size; 1 px rule above |
| Caption bar (video) | Plex Sans 500 · 44 · lh 1.4 | text-1 on surface band (dark: text-1 on dark surface) | 0 · 16×24 | 1 px rule above the band; square corners |
| Logo placement | wordmark 160 (li) / 200 (carousel) / 180 (thumb) wide | ink on light · paper on dark | clear space = "h" height | top-left of the content block, or bottom-right on carousel last slide |
| Handle / hashtag line | Plex Mono 400 · 28 / 24 (never smaller) | text-3 on bg | 0 · 0 | bottom-left footnote; date or figure number on the right; no hashtags in the image |
| Screenshot mat | product screenshot inside `1px solid #161B26` frame on surface | — | 2 · 16 | callout: 1 px slate rule ending in a 12 px vermilion dot + slate label |

## 7. Image & photo style
Subject: product screenshots (the real Ledgerline UI, never a mock), and team photos in the office. Framing: screenshots straight-on, cropped to the relevant panel, on a paper mat with a 1 px ink frame; people at eye level, at work, not posing at the camera, with empty wall or desk around them. Light: office daylight. Grade in words: neutral, whites slightly warm, no colour cast, no vignette, no bloom, no grain. Avoid: purple-to-blue or any colour gradient (the photo scrim is a solid band, not a fade) · neon, glow, lens flare · robot faces, brains, neural-net lines, circuit boards, sci-fi · AI-generated faces or people · stock handshake / server-room photos · text on busy areas or faces · drop shadows and 3-D mockups. Text on photos: always on a solid translucent ink band `rgba(22,27,38,0.72)` behind the text block only (full width, no fade, 1 px paper rule on its top edge, 32 px padding) or on a solid surface band — paper text on the ink band measures 6.22:1 at the worst case. The band looks like a figure caption strip, which is the point. Illustration / icon style: 1.5 px stroke line icons in ink, square ends, no fill, no colour except one vermilion dot. AI images: only abstract document / diagram textures, never people, never product UI; label every one "AI-generated illustration — not a real document or person"; prompt suffix: `flat, paper texture, thin ink lines, no gradient, no glow, no people, no text`.

## 8. Motion (video)
Pace medium · easing "even, no bounce, no overshoot" = `cubic-bezier(0.25, 0.1, 0.25, 1)` · enter 300 ms · exit 200 ms · stagger 80 ms · text animates by line (a figure appears label → rule → headline → body) · transitions allowed: cut · fade 200 ms · rule-draw 400 ms (a 1 px rule draws left to right, then the text fades in) · logo sting 800 ms (wordmark fades in, the 1 em gap stays empty, hold, cut) · captions: Plex Sans 500 at 44 px, ink on a paper band (paper on ink band in dark), bottom, square corners, 1 px rule above, no key-word colour · music mood: quiet, steady pulse, low-mid, no risers, acoustic or soft electronic.

## 9. Voice on screen
Headlines in sentence case, ≤ 6 words (thumbnails ≤ 4), no exclamation marks, no hype words (revolutionary, game-changing, magic) · emoji: none · handle at bottom-left in Plex Mono, text-3, with the date or figure number on the right · "Ledgerline" appears on product posts only (assumption from the brief, not on every post) · never: "100% accurate" or any absolute accuracy claim · "replaces your team" or any replace-people claim · AI-generated faces · Japanese posts follow the same rules with Noto Sans JP first in the stack and line-height ≥ 1.5.

## 10. Changelog
- v1.0 · 2026-10-31 · foundation built from direction A "Ruled Ink" with the member's M2 pick (lowercase wordmark set in IBM Plex Sans) · asked by member
