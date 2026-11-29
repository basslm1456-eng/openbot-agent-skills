# Quietharbour Security — Design System v1.1 · 2026-10-31 · direction "Harbour Ledger"

> Status: Confirmed by member · source of truth for values: `tokens.json` (if this document and the tokens disagree, the tokens win) · written for a two-person team with no designer

## 1. Principles
Every post is a ledger entry, not a billboard: one claim, one piece of evidence, one line of mono text that proves we read the logs. We never use fear as a colour — no red glows, no padlocks, no hoods. White space is the brand's confidence; if a slide feels empty, it is probably right. Plain English first, German when the audience is German, jokes dry and short. The wordmark is the only logo we have and it never changes.

## 2. Logo direction & lockup (existing wordmark — usage rules only)
| | |
|---|---|
| Mark type | existing wordmark "quietharbour", lower case, geometric sans, single colour — not redrawn, not restyled |
| Monogram | the lower-case "q" from the wordmark, used alone only as the profile picture, with one sea-glass dot as its full stop |
| Must never look like | a shield · a padlock · a glitchy "hacker" treatment · a gradient fill |
| Clear space | the height of the "q" on every side |
| Minimum size | profile 110 px circle · watermark 48 px wide · LinkedIn post 140 px wide · thumbnail 36 px cap-height inside a scrim pill |
| Versions | ink `text-1 #101828` on light backgrounds · `dark:text-1 #EEF2F7` on dark backgrounds — nothing else, ever |
| Never | stretch · rotate · recolour (not even in the primary blue) · drop shadow · place on a photo without the scrim pill |
| Files | none supplied yet — templates carry a text placeholder marked `data-edit="logo"`; drop in `logo-wordmark.svg` when exported from the member's source file |

## 3. Colour
Two sets. **Light** is the LinkedIn feed and documents. **Dark** is YouTube thumbnails, video, and any carousel the member marks `data-theme="dark"` (v1.1: the LinkedIn carousel uses light).

| Role | Light | Dark | Use |
|---|---|---|---|
| bg | `#F6F4EF` paper | `#0B1220` ink | the page |
| surface | `#FFFFFF` | `#161F31` | cards, evidence blocks |
| text-1 / text-2 / text-3 | `#101828` / `#3F4B5E` / `#5B6675` | `#EEF2F7` / `#B6C2D3` / `#8B99AE` | headline+body / secondary / labels, dates |
| primary | `#1F4E99` harbour blue | `#8DB0F2` | **the** brand colour: headline emphasis, big numbers, buttons, top rule |
| on-primary | `#FFFFFF` | `#0B1220` | text on primary |
| secondary | `#D9E2F2` | `#22304A` | pale bands behind evidence, table stripes |
| accent | `#19776A` sea-glass teal | `#5FD0BD` | one small thing per post: a tag, an underline, the "evidence" word |
| on-accent | `#FFFFFF` | `#0B1220` | text on teal tags |
| success / warning / danger | `#1F7A4D` / `#8A5A00` / `#B42318` | `#5FCB92` / `#E9BC5E` / `#F07C82` | finding severity **inside evidence tables only** — never decoration |
| scrim | `rgba(16,24,40,.72)` | `rgba(11,18,32,.72)` | behind text that sits on the founder's photo |

**Contrast pairs (measured with tools/contrast_check.py, 21/21 pass)**
| Use | Text | Background | Ratio | Min |
|---|---|---|---|---|
| light · body on paper | text-1 | bg | 16.15 | 4.5 |
| light · secondary on paper | text-2 | bg | 8.03 | 4.5 |
| light · label on paper | text-3 | bg | 5.30 | 4.5 |
| light · body on card | text-1 | surface | 17.75 | 4.5 |
| light · body on pale band | text-1 | secondary | 13.62 | 4.5 |
| light · button label | on-primary | primary | 8.05 | 4.5 |
| light · primary as headline emphasis | primary | bg | 7.33 | 4.5 |
| light · accent as tag text | accent | bg | 4.91 | 4.5 |
| light · text on teal tag | on-accent | accent | 5.40 | 4.5 |
| light · critical finding on card | danger | surface | 6.57 | 4.5 |
| dark · body on ink | text-1 | bg | 16.65 | 4.5 |
| dark · secondary on ink | text-2 | bg | 10.38 | 4.5 |
| dark · label on ink | text-3 | bg | 6.48 | 4.5 |
| dark · body on card | text-1 | surface | 14.66 | 4.5 |
| dark · body on band | text-1 | secondary | 11.75 | 4.5 |
| dark · button label | on-primary | primary | 8.58 | 4.5 |
| dark · primary as headline emphasis | primary | bg | 8.58 | 4.5 |
| dark · accent as tag text | accent | bg | 10.02 | 4.5 |
| dark · text on teal tag | on-accent | accent | 10.02 | 4.5 |
| dark · critical finding on card | danger | surface | 6.21 | 4.5 |
| light text on photo scrim | `#EEF2F7` | scrim over mid-grey | 10.94 | 4.5 |

Rules: primary carries the brand · accent appears once per post · **max 2 saturated colours per frame** (primary + accent) · severity colours never leave the evidence table · colour is never the only signal — a finding also gets a word ("critical") · the teal was the member's tweak: amber "reads like a warning light in our world".

## 4. Typography
| Role | Family | Weights | Scripts | Licence |
|---|---|---|---|---|
| Heading | Manrope | 700, 800 | Latin, Latin-ext (ä ö ü ß) | OFL |
| Body | Inter | 400, 500, 600 | Latin, Latin-ext | OFL |
| Mono (labels, evidence, numbers in tables) | IBM Plex Mono | 500 | Latin, Latin-ext | OFL |

CSS stacks: heading `"Manrope", "Inter", system-ui, sans-serif` · body `"Inter", system-ui, sans-serif` · mono `"IBM Plex Mono", ui-monospace, Menlo, monospace`

**Size scale (px)**
| Role | 1080-wide (carousel) | 1200×627 LinkedIn | 1280×720 thumbnail | Document (pt) |
|---|---|---|---|---|
| hook / display | 104 | — | 120 (≤ 4 words) | 26 |
| headline | 80 | 72 | — | 18 |
| title | 60 | 48 | — | 14 |
| body | 44 | 36 | — | 11 |
| label / badge (mono) | 30 | 26 | 40 | 9 |
| caption bar (video) | 40 | — | — | — |
| number | 150 | — | — | — |

Line-height: heading 1.1 · body 1.45 · mono 1.4. Letter-spacing: headings −0.02 em · mono labels +0.08 em upper case, ≤ 3 words · body 0. Case: headlines sentence case, no full stop, digits for numbers. German: never hyphenate a headline; allow one more word per line for compound nouns; check that ß and umlauts load (they do in all three families).

## 5. Spacing & layout
Base 8 px · steps 8 / 16 / 24 / 32 / 48 / 64 / 96 · radius sm 4 · md 8 · lg 12 · pill 999 · shadows none (flat, editorial) · card border 1 px at 12 % (light) / 14 % (dark) · section rule 2 px in text-3.

| Format | Canvas | Margin | Safe area top / bottom / left / right | Columns |
|---|---|---|---|---|
| li-post | 1200×627 | 64 | 40 / 40 / 40 / 40 | 12, gutter 24 |
| yt-thumbnail | 1280×720 | 64 | 40 / 120 / 40 / 40 (duration badge bottom-right) | 12, gutter 24 |
| carousel | 1080×1350 | 96 | 72 / 72 / 72 / 72 | 6, gutter 24 |
| profile | 1000×1000 | 150 | circle crop: keep inside the inner 70 % circle | — |

Layout order on every post: mono label (series · topic) → headline (or big number) → body → evidence card → footer rule → "Not legal advice." left, wordmark right.

## 6. Components
| Component | Size / font | Colour roles | Radius · padding | Notes |
|---|---|---|---|---|
| Headline block | Manrope 800, headline size, line-height 1.1 | text-1, emphasis word in primary | — · top padding 0.2 em | ≤ 7 words; one emphasised phrase max |
| Body block | Inter 400, body size, 1.45 | text-2 | — | ≤ 3 sentences; max-width 92 % |
| Label / badge | Plex Mono 500, label size, upper, +0.08 em | text-3; first words in accent · or on-accent on accent pill | pill · 6×22 | series name + topic, or "EXPLAINER · 9 MIN" |
| Button / CTA | Inter 600, body size | on-primary on primary | md · 16×32 | one per post, verb first ("Book 30 minutes") |
| Card (evidence) | Plex Mono 500, label size, 1.5 | text-2 on surface, keyword in accent | lg · 24×32 | starts with the word "evidence"; numbers real, sourced |
| Quote | Manrope 700, title size | text-1, open-quote glyph in primary | — | founder quotes only; name in mono label below |
| Number / stat | Manrope 800, number size, −0.04 em | primary | — | one per slide, unit in the same size ("4 h 20 m") |
| Caption bar (video) | Inter 500, 44 px | text-1 on dark:surface band | sm · 12×24 | one line, bottom of safe area, no karaoke colour |
| Logo placement | wordmark 140 px (post) · 36 px cap in scrim pill (thumbnail) | text-1 | — | bottom-right on posts, bottom-left on thumbnails |
| Handle / legal line | Plex Mono 500, 22–26 px | text-3 | — | "Not legal advice." bottom-left on compliance posts; handle only in the caption, not on the image |
| Top rule | 8 px full width | primary | — | light posts only; marks the brand without the logo |

## 7. Image & photo style
Subject: the founder at a desk or whiteboard, hands and screen allowed, no other people (member rule). Framing: left third for the person, right two thirds for type. Light: soft daylight, slightly cool. Grade in words: desaturated 15 %, blacks lifted into the ink blue, no teal-orange look. Screen recordings: real tools, cursor visible, no fake dashboards. Avoid: neon green, padlocks, shields, hooded figures, binary rain, handshake stock, red alert glows. Text on photos always on the scrim `linear-gradient(180deg, rgba(11,18,32,0) 30%, rgba(11,18,32,.78) 100%)` or inside a scrim pill. Illustration: none; if a diagram is needed, draw it with 2 px lines in text-3 and one primary highlight. AI images: only abstract textures, labelled "AI-generated illustration" in mono label size, bottom-left; never a generated person.

## 8. Motion (talking-head + screen-recording video)
Pace slow · easing "settles like a ledger line: no bounce, no overshoot" = `cubic-bezier(0.22, 0.61, 0.36, 1)` · enter 360 ms · exit 220 ms · stagger 80 ms · text animates by line (never by letter) · transitions: cut, crossfade 240 ms, and a screen push-in from 1.00 to 1.06 over 6 s on screen recordings so static screens breathe · lower-thirds: mono label slides up 24 px on enter · logo sting 800 ms (wordmark fades in, the sea-glass dot lands last) · captions as in §6 · music: low, warm, unobtrusive, no drops; voice always on top.

## 9. Voice on screen
Headlines: sentence case, ≤ 7 words, no full stop, digits for numbers, one dry aside allowed per carousel (never in the headline). Emoji: none. Handle: in the caption text only; the image carries the wordmark instead. Every post includes the wordmark; every compliance post includes "Not legal advice." in mono, text-3. German posts follow the same sizes; use "Sie".

## 10. Changelog
- v1.0 · 2026-10-31 · Harbour Ledger built; amber accent replaced by sea-glass teal at the member's request before build
- v1.1 · 2026-10-31 · LinkedIn carousel switched to the light set (`data-theme="light"`); dark stays for thumbnails and video · asked by member
