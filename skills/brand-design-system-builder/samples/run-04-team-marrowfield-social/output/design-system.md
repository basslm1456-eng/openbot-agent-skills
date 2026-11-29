# Marrowfield Social — Design System v1.0 · 2026-10-31 · direction "Acid Blackout" + paper set for the carousel

> Status: Confirmed by member — M4 2026-10-31 "Accepted. No emoji ever." · values live in tokens.json (tokens win over prose)

## 1. Principles
Every post is one loud line of type on black, with lime doing the shouting and the wordmark signing off. One surprise per piece — one orange sticker, badge or word — and never more. Nothing corporate, nothing pastel, no rocket emojis: if it could be a blue-gradient agency slide, it is wrong. Case studies move to warm paper so client screenshots read like a magazine spread, but the type, the lime and the orange stay the same, so it is still obviously us. Every post carries @marrowfield; nothing shows a client's logo or numbers without written permission, and nothing promises guaranteed results.

## 2. Logo direction & lockup — the existing wordmark
| | |
|---|---|
| Mark type | existing wordmark MARROWFIELD — heavy condensed sans, all caps, tight tracking. **Kept exactly as it is.** No file yet; the member supplies it |
| Shape family | sharp, condensed, heavy stroke — the only "tight-tracked" element in the system (headlines are tracked at 0 to +0.5 %) |
| Built from | the member's own file. Until it arrives, templates use a placeholder: "MARROWFIELD" in Anton 400, letter-spacing −0.02 em, labelled placeholder in the template comment |
| Must never look like | a rounded/soft logo · an outlined or stroked version · a lime word on white |
| Clear space | height of the capital M on every side |
| Minimum size | profile 110 px (inside the inner 70 % circle) · watermark 48 px tall · wordmark width: feed 220 px · story 260 px · LinkedIn 180 px |
| Versions | lime `#C8FF3D` on black `#0A0A0A` · black on lime · ink `#121212` on paper `#F4F1E8` (carousel) · paper on black — these four only |
| Never | stretch · rotate · recolour (no orange, no white, no grey wordmark) · add shadow, glow or outline · re-track · place on a photo without the scrim · place lime on white/paper (1.18:1 / 1.04:1) |
| Placement | bottom-right of every canvas inside the safe area; on story-reel above the 420 px bottom zone; always smaller than the headline (max 1/3 of the hook height) — the headline is the voice, the wordmark is the signature |
| Files | none yet — `logo/` stays empty until the member sends the wordmark; no AI draft was made (the member has a mark) |

## 3. Colour
Two sets. The **black set** (`color.roles`) is the brand: feed-portrait, story-reel, li-post. The **paper set** (`color.dark`) is the light variant for the case-study carousel only — it lives under the key `dark` so the checker's `dark:` prefix and the generated `[data-theme="dark"]` CSS work; read "dark" as "the second set", it is the LIGHT one.

**Black set — `color.roles` (feed-portrait · story-reel · li-post)**
| Role | Hex | Use |
|---|---|---|
| bg | `#0A0A0A` | base of every post (not #000 — edges hold in compressed Reels) |
| surface | `#1C1C1A` | card on black: quote card, caption band, stat block |
| text-1 / text-2 / text-3 | `#F2F2EE` / `#C9C9C2` / `#A3A39C` | body + non-lime headlines / secondary line, Portuguese line, slide counter / captions, @marrowfield, credits |
| primary | `#C8FF3D` | **lime, fixed.** Headline words, key words, button fill, underline bars, wordmark on black |
| on-primary | `#0A0A0A` | text on lime |
| secondary | `#FFFFFF` | white chip behind client screenshots, white card |
| on-secondary | `#0A0A0A` | text on the white chip |
| accent | `#FF4F1F` | **signal orange, the one surprise per piece**: one sticker, badge or word — max one per frame |
| on-accent | `#0A0A0A` | text on orange (never white: #FFFFFF 3.29:1, text-1 #F2F2EE 2.93:1 — both fail 4.5) |
| success / warning / danger | `#6FE08A` / `#FFC53D` / `#FF6B6B` | status labels "hiring" / "last call" / "closed" — always with the word, never colour alone |
| scrim | `rgba(10,10,10,0.72)` | over team photos under text |

**Paper set — `color.dark` (carousel only)**
| Role | Hex | Use |
|---|---|---|
| bg | `#F4F1E8` | warm paper page |
| surface | `#FFFFFF` | white screenshot card inside a 2 px ink rule |
| text-1 / text-2 / text-3 | `#121212` / `#3A3A36` / `#5C5B55` | body + headlines / secondary line / captions, @marrowfield, slide counter |
| primary | `#121212` | ink: headlines, the black button, bars, wordmark on paper |
| on-primary | `#C8FF3D` | lime label on the ink button |
| secondary | `#C8FF3D` | lime highlighter block behind one word or a stat |
| on-secondary | `#121212` | ink text inside the lime block |
| accent | `#FF4F1F` | orange badge fill — **fill only on paper, never a word** (2.91:1 as text) |
| on-accent | `#121212` | text on the orange badge |
| success / warning / danger | `#1F6B3A` / `#8A5A00` / `#A8201A` | status labels on paper, paper-coloured text on the badge |
| scrim | `rgba(18,18,18,0.72)` | over photos on the paper set |

**Contrast pairs (measured — `contrast_check.py` 2026-10-31 · 40/40 pass)**
| Use | Text | Background | Ratio | Min | Result |
|---|---|---|---|---|---|
| black set · body on black | text-1 `#F2F2EE` | bg `#0A0A0A` | 17.64 | 4.5 | PASS |
| black set · secondary line on black | text-2 `#C9C9C2` | bg | 11.90 | 4.5 | PASS |
| black set · caption / @marrowfield on black | text-3 `#A3A39C` | bg | 7.80 | 4.5 | PASS |
| black set · body on card | text-1 | surface `#1C1C1A` | 15.21 | 4.5 | PASS |
| black set · secondary line on card | text-2 | surface | 10.25 | 4.5 | PASS |
| black set · caption on card | text-3 | surface | 6.73 | 4.5 | PASS |
| black set · lime headline on black | primary `#C8FF3D` | bg | 16.81 | 3 | PASS |
| black set · lime key word at body size | primary | bg | 16.81 | 4.5 | PASS |
| black set · lime title on card | primary | surface | 14.49 | 3 | PASS |
| black set · button label on lime | on-primary `#0A0A0A` | primary | 16.81 | 4.5 | PASS |
| black set · text on white chip | on-secondary | secondary `#FFFFFF` | 19.80 | 4.5 | PASS |
| black set · orange display word on black | accent `#FF4F1F` | bg | 6.02 | 3 | PASS |
| black set · orange display word on card | accent | surface | 5.19 | 3 | PASS |
| black set · label on orange badge | on-accent | accent | 6.02 | 4.5 | PASS |
| black set · status text on black | success / warning / danger | bg | 11.98 / 12.54 / 7.13 | 4.5 | PASS |
| black set · label on status badge | `#0A0A0A` | success / warning / danger | 11.98 / 12.54 / 7.13 | 4.5 | PASS |
| black set · white caption on photo scrim (worst case, scrim over white) | `#FFFFFF` | scrim | 8.24 | 4.5 | PASS |
| black set · lime headline on photo scrim (worst case) | primary | scrim | 7.00 | 3 | PASS |
| paper set · body on paper | text-1 `#121212` | bg `#F4F1E8` | 16.59 | 4.5 | PASS |
| paper set · secondary line on paper | text-2 `#3A3A36` | bg | 10.11 | 4.5 | PASS |
| paper set · caption / @marrowfield on paper | text-3 `#5C5B55` | bg | 6.03 | 4.5 | PASS |
| paper set · body on white screenshot card | text-1 | surface `#FFFFFF` | 18.73 | 4.5 | PASS |
| paper set · caption on white card | text-3 | surface | 6.81 | 4.5 | PASS |
| paper set · ink headline on paper | primary `#121212` | bg | 16.59 | 3 | PASS |
| paper set · lime label on ink button | on-primary `#C8FF3D` | primary | 15.90 | 4.5 | PASS |
| paper set · ink text inside lime block | on-secondary | secondary `#C8FF3D` | 15.90 | 4.5 | PASS |
| paper set · label on orange badge | on-accent `#121212` | accent `#FF4F1F` | 5.70 | 4.5 | PASS |
| paper set · status text on paper | success / warning / danger | bg | 5.77 / 5.25 / 6.44 | 4.5 | PASS |
| paper set · paper label on status badge | `#F4F1E8` | success / warning / danger | 5.77 / 5.25 / 6.44 | 4.5 | PASS |
| paper set · white caption on photo scrim | `#FFFFFF` | scrim | 7.53 | 4.5 | PASS |
| cross · ink text on a lime block | `#121212` | `#C8FF3D` | 15.90 | 4.5 | PASS |
| cross · lime wordmark on ink | `#C8FF3D` | `#121212` | 15.90 | 3 | PASS |

**Forbidden pairs (measured, so nobody tries them)**
| Pair | Ratio | Rule |
|---|---|---|
| lime `#C8FF3D` on white `#FFFFFF` | 1.18 | lime is never text on a light base — it is text on black, or a block carrying black text |
| lime on paper `#F4F1E8` | 1.04 | same rule; on the carousel lime is the highlighter block only |
| white on orange `#FF4F1F` | 3.29 (`#FFFFFF`) · 2.93 (`#F2F2EE`) | text on orange is always black/ink |
| orange as text on paper | 2.91 | on the carousel orange is a badge fill only |
| violet `#4A1FA3` on black | 1.90 | violet is not in this system (it belonged to Direction C) |

Rules: lime is the one primary and carries the brand · one orange element per frame · ≤ 2 saturated colours per frame (lime + orange — the status colours count, so a frame with a status badge has no orange) · colour is never the only carrier of meaning (status badges always carry the word) · oxblood `#7A1E2E` is out: dropped by the member at M2 · **lime-flood frame** (bg `#C8FF3D`, black `#0A0A0A` type, 16.81:1) is allowed for **hiring posts only, one per series** — member at M3: "Lime-flood for hiring posts, yes."

## 4. Typography
| Role | Family | Weights | Scripts | Licence |
|---|---|---|---|---|
| Heading | Anton | 400 (single weight) | Latin + Latin-ext (Portuguese accents confirmed on the Google Fonts CSS) | OFL |
| Body | Archivo | 400, 600 | Latin + Latin-ext | OFL |
| Numbers | Anton for big stats, Archivo 600 for small numbers (Archivo's figures line up well enough at ≤ 60 px; no third family) | | | |

CSS stack: heading `"Anton", "Archivo", system-ui, -apple-system, "Segoe UI", sans-serif` · body `"Archivo", system-ui, -apple-system, "Segoe UI", sans-serif` · Google Fonts: `family=Anton&family=Archivo:wght@400;600`

**Size scale (px)**
| Role | 1080-wide social (feed · story · carousel) | 1200×627 LinkedIn |
|---|---|---|
| hook / display | 168 | 120 |
| headline | 124 | 96 |
| title | 76 | 60 |
| body | 40 | 36 |
| label / badge | 28 | 24 |
| caption bar | 36 | 32 |
| number / stat | 200 | 140 |
| handle | 28 | 24 |

Line-height: heading 0.98 (Anton caps stack tight by design) · title 1.05 · body 1.45 · caption 1.3 · letter-spacing: heading +0.005 em (never tight — tight tracking is the wordmark's job), labels +0.06 em, body 0 · case: hook / headline / title / label UPPER, body and captions Sentence, handle lower · Portuguese: same scale, lines run ~15 % longer so hook ≤ 4 words and headline ≤ 6, caps keep their accents (NÃO, AÇÃO), no hyphenation · all text renders through Chrome/HTML in the templates.

## 5. Spacing & layout
Base 8 px · steps 8 / 16 / 24 / 32 / 48 / 64 / 96 / 128 · radius 0 on everything (sharp corners, no pills — a rounded chip reads "pastel template-y") · shadow none (flat poster) · borders: card on black 2 px lime, screenshot card on paper 2 px ink, white chip on black 2 px lime
| Format | Canvas | Set | Margin | Safe area (top / bottom / left / right) | Columns |
|---|---|---|---|---|---|
| feed-portrait | 1080×1350 | black | 64 | 60 / 60 / 60 / 60 · keep the centre 1080×1080 self-explaining (grid crop) | 6, gutter 24 |
| story-reel | 1080×1920 | black | 64 | 220 / 420 / 60 / 120 | 4, gutter 24 |
| carousel | 1080×1350 | paper | 72 | 72 / 72 / 72 / 72 · same size every slide · slide 1 is the hook | 6, gutter 24 |
| li-post | 1200×627 | black | 48 | 40 / 40 / 40 / 40 | 12, gutter 24 |

Layout habits: type starts at the left margin and runs big; one message per frame; empty black is allowed (≥ 25 % of the frame stays empty); the orange element never touches the wordmark; a lime-flood frame (lime base, black type, black wordmark) is allowed for hiring posts only, one per series — no orange on that frame.

## 6. Components
| Component | Size / font | Colour roles | Radius · padding | Notes |
|---|---|---|---|---|
| Hook block | Anton 168 / 124, UPPER, ≤ 4 / 6 words | text-1 on bg; one or two words in primary (lime) | 0 · none | paper set: text-1 (ink), one word inside a secondary (lime) block |
| Body block | Archivo 400 · 40 · lh 1.45 · max 7 words/line | text-1 on bg or surface | 0 · 0 | Portuguese second line in text-2 |
| Label / badge | Archivo 600 · 28 · UPPER · +0.06 em | on-accent on accent (orange) — one per frame; status: `#0A0A0A` on success/warning/danger with the word | 0 · 8 × 16 | paper set: on-accent `#121212` on accent; paper text on status fills |
| Button / CTA | Archivo 600 · 36 · Sentence | on-primary on primary (black on lime) | 0 · 20 × 36 | paper set: lime label on ink button |
| Screenshot chip | image inside chip | secondary (white) with 2 px primary border on black | 0 · 16 | paper set: surface (white) inside 2 px ink rule, 72 px paper margin |
| Card | Archivo 400 · 36 | text-1 on surface, 6 px left bar in accent (max one) | 0 · 28 × 32 | paper set: surface with ink rule |
| Quote | Anton 76 UPPER + Archivo 400 32 attribution | text-1 on surface; the one key word in primary | 0 · 32 | attribution in text-2 |
| Number / stat | Anton 200 + Archivo 600 28 label | primary (lime) on bg | 0 · 0 | paper: ink number on a secondary (lime) block · only with written permission (§9) |
| Caption bar (video) | Archivo 600 · 36 · lh 1.3 | text-1 on surface band, key word in primary | 0 · 12 × 20 | sits above the 420 px bottom zone |
| Wordmark placement | width 220 (feed) · 260 (story) · 180 (LI) | primary on bg · ink on paper | clear space = cap M height | bottom-right; max 1/3 of the hook height |
| Handle line | Archivo 600 · 28 · "@marrowfield" | text-3 on bg / text-3 on paper | 0 | bottom-left on every canvas, every slide |

## 7. Image & photo style
Subject: the real team at work and client work screenshots (with written permission) · framing: tight, off-centre, one subject per frame; screenshots always on the white chip (black set) or inside the ink rule (paper set), never bleeding to the edge · light: hard daylight or direct flash, no soft glow · grade in words: high contrast, blacks crushed to `#0A0A0A`, saturation −10, no colour cast, no lime tint on photos (lime is type and blocks only) · avoid: stock photos of people laughing at laptops, blue gradients, pastels, bokeh, any emoji on image · text on photos: always on the scrim `linear-gradient(180deg, rgba(10,10,10,0) 30%, rgba(10,10,10,0.78) 100%)` or on a solid surface band, never on faces · illustration / icons: none in v1.0 — type and blocks only · AI images: not expected (brief: own team + client work); if one is ever used, label "Image: AI-generated" in text-3 at 28 px bottom-right, and the prompt suffix is "hard flash light, high contrast, black background, no people laughing, no gradients".

## 8. Motion (video)
Pace fast · easing "hard snap in, no bounce, no overshoot" = `cubic-bezier(0.16, 1, 0.3, 1)` · enter 260 ms · exit 160 ms · stagger 60 ms · text animates by word · transitions allowed: cut, colour flip black↔lime 120 ms, hard wipe left 200 ms, push-up 260 ms (no zoom-punch, no glitch, no flash, no blur) · logo sting 700 ms: wordmark cuts in lime on black, holds, cuts out · captions: Archivo 600 36 px, text-1 on a solid surface band, key word in lime, no stroke, no shadow · music mood: dry drums, no synth pads, spoken-word tempo 95–110 bpm, no risers or whooshes (team SFX gate: centroid < 300 Hz).

## 9. Voice on screen
Headlines UPPER, max 6 words (hook max 4; Portuguese counts the same) · witty beats clever: one idea, one punch, no exclamation marks · emoji: none — on image, in templates, in captions · handle: "@marrowfield" bottom-left of every canvas and every carousel slide, Archivo 600 28 px, text-3 · **every post includes @marrowfield** · **never**: a client's logo, a client's numbers (followers, revenue, ROAS, any stat) without written permission on file — the stat component is locked until permission is noted in the job config · "guaranteed results" or any guarantee wording ("will double", "100 % growth") · corporate phrasing ("leverage", "synergy") · rocket, fire or chart emojis.

## 10. Changelog
- v1.0 · 2026-10-31 · foundation from direction "Acid Blackout" + paper set for the carousel (member's M2 pick: "A. But case-study carousels on B's paper so screenshots read. Keep A's orange, drop the oxblood.") · asked by member
