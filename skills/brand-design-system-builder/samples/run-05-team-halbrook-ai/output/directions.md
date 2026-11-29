# Directions — Halbrook AI · 2026-10-31 · Director

> Every value below comes from `brand-brief.md` as confirmed at M1 ("Yes. One edit: our product is called Ledgerline, mention it."). Anything not in the brief is marked *(assumption)*. All fonts are OFL (free, commercial use allowed) and were checked on Google Fonts today. Every text/background pair was measured with `tools/contrast_check.py` (table at the end). Nothing here is a real company's colour, font or mark.

**What your answers push on:** light main look (dark only for YouTube thumbnails) · quiet, never hype ("doesn't oversell", "never sci-fi, never a glowing brain") · graphic-led (screenshots + simple graphics) · warm white + one deep ink-like colour · humanist type, readable small, tabular numbers · "thin rules, clear labels" (journal figures) and "white space, one accent, thin lines" (architecture site).
So all three directions are **light, quiet, ink-on-warm-white, no gradient, no purple, no neon** — that part is not negotiable. They separate on **warm/cool ink · serif/sans · figure-like/architectural · classic/modern · how loud the headline is**.

| | A · Ruled Ink | B · Quiet Margin | C · Bold Folio |
|---|---|---|---|
| **Axes** | **cool** ink · **grotesk sans** · **figure-like** (rules, labels, ticks) · modern · quiet-technical | **warm** ink · **humanist sans** · **architectural** (white space, one accent) · modern · quietest | **green** ink · **editorial serif** · type-led · **classic** · louder headline, still calm |
| **Mood** | A journal figure that became a brand: thin axis lines, small clear labels, one red marker where it matters | A quiet studio website: huge margins, warm paper, one line of text, one moss accent, photos breathe | A well-edited quarterly: one bold serif sentence, a bottle-green ink, oxblood for the one word that counts |
| **Background** | paper `#F7F4EE` — every post, warm white | warm white `#F8F5EF` — page, margin, air | cream `#FAF7F2` — page, type sits on it |
| **Text** | ink `#161B26` — body, headlines, axes | umber ink `#26201C` — body, headlines | green-black `#1E2A26` — body, headlines |
| **Primary** | deep ink blue `#1C2D4F` — buttons, rules, wordmark | deep umber `#4A3B32` — buttons, wordmark, bands | bottle green `#173F36` — buttons, wordmark, pull quotes |
| **Secondary** | slate `#5C6670` — labels, ticks, captions | stone `#E6DFD3` — cards, hairlines, caption band | sage `#5F6E68` — subheads, captions, rules |
| **Accent** | vermilion `#C73E1D` — one marker per frame | moss `#4F6640` — one accent per frame | oxblood `#8A2E2B` — one word or number per frame |
| **Fonts** | **IBM Plex Sans** 400/500/600 (Latin, tabular figures) + **Noto Sans JP** 400/500/700 (Japanese) · optional **IBM Plex Mono** 500 for figure-style labels · all OFL | **Fira Sans** 400/500/600 (Latin, humanist, tabular figures) + **Zen Kaku Gothic New** 400/500/700 (Japanese) · OFL | **Fraunces** 600/700 headings + **Inter** 400/500 body (Latin, tabular figures) + **Shippori Mincho** 400/600/700 (Japanese, serif) · OFL |
| **Why it fits** | Your first like, literally: "thin rules, clear labels, nothing decorative". Plex is the engineer's typeface — "explains the hard thing in one sentence". Cool ink reads precise to CTOs in all three markets | Your second like, literally: "white space, one accent, thin lines". Warm umber on warm paper is the most "human" of the three — the team-photo direction. Nothing could be mistaken for an AI-gradient brand | "Precise · calm · human" with a classic voice: a serif says "we have been here a while, we don't shout". Fits "show the model's limits honestly" — it reads like a published note, not a pitch |
| **Best for** | LinkedIn carousel (figure-like slides), X post images, product screenshots with callouts | LinkedIn post images with team photos, website share images | LinkedIn carousel covers, YouTube thumbnails (serif holds at 1280×720 when ≥ 96 px), website share images |
| **Watch out** | Can drift into "dashboard" if you add more than one rule weight — keep 1 px only | Quietest of the three: thumbnails need the dark set + a 2-word headline to stand out in a YouTube list | Serif at body size on X image posts gets small — body stays Inter, the serif is for headlines only |
| **Draft wordmark** *(SVG comes in foundation)* | "Halbrook AI" in IBM Plex Sans Medium 500, sentence case, no tracking; a 1 px ink rule runs under "Halbrook" only and stops — "AI" sits past the end of the rule like a figure label | "halbrook ai" all lowercase, Fira Sans Regular 400, +0.02 em tracking; a full em of empty space between the two words — the margin is the mark; single ink colour, no symbol | "Halbrook AI." in Fraunces SemiBold 600, title case, with a full stop in oxblood — one sentence, nothing after it; "AI" at the same size, same face |

## A · Ruled Ink
- **Mood:** the figure in a paper you trust — you read the label, you believe the line.
- **Layout:** 1 px ink rules as the only decoration (top rule, bottom rule, one divider). Small slate labels in all caps ≤ 3 words (`FIG. 1 · BILL OF LADING`). Headline left-aligned, body in one column, number blocks with tabular digits.
- **Type sizes (1080 canvas):** headline IBM Plex Sans 600 at 80 px · body 400 at 42 px · labels 500 at 28 px, all caps, +0.06 em. LinkedIn 1200×627: headline 64 px, body 32 px. Thumbnail 1280×720: 110 px, ≤ 4 words. Japanese: Noto Sans JP, line-height 1.5, ≤ 12 characters per line, no letter-spacing.
- **Accent rule:** vermilion is a marker, not a colour scheme — one dot, one underline or one number per frame. Vermilion text on paper is 4.63:1, so it may carry a 28 px label; never a paragraph.
- **Dark set (YouTube thumbnails):** background ink `#161B26` · text paper `#F7F4EE` · rules paper at 1 px · labels `#9AA3AE` · accent `#E8745A`.
- **Screenshots:** on paper with a 1 px ink border, no drop shadow, callouts in vermilion with a slate label.
- *(assumption)* Mono labels are optional; Plex Sans already has tabular figures via `font-variant-numeric: tabular-nums`, so the mono face is only for the "figure caption" feel.

## B · Quiet Margin
- **Mood:** a room with one window and one chair.
- **Layout:** margins ≥ 120 px on a 1080 canvas (≥ 72 px on 1200×627). One headline, one short body, nothing else. Photos as a rectangle inside the margin, never full-bleed; hairline `#E6DFD3` between photo and text. Caption band in stone when text must sit on a photo.
- **Type sizes (1080 canvas):** headline Fira Sans 500 at 76 px · body 400 at 42 px · captions `#73685D` 400 at 32 px (4.99:1, passes body). LinkedIn 1200×627: headline 60 px, body 32 px. Thumbnail 1280×720: 110 px, 2–3 words, dark set. Japanese: Zen Kaku Gothic New, line-height 1.5, ≤ 12 characters per line.
- **Accent rule:** moss appears once per frame — a 2 px underline, a small label, or the product name "Ledgerline" on product posts. Moss on stone cards is 4.8:1, fine for labels.
- **Dark set (YouTube thumbnails):** background umber ink `#26201C` · text `#F8F5EF` · cards `#3A322C` · accent `#9DB07E`.
- **Photos:** team photos in the office as they are — no colour grade beyond a gentle warm lift; no AI faces (brief: must avoid).
- *(assumption)* The warmest direction; if you want the ink colder, pick A's ink inside B's layout (a legitimate mix).

## C · Bold Folio
- **Mood:** the editor's note on page one — one sentence, set large, signed.
- **Layout:** one Fraunces headline at the top third, a sage 1 px rule, Inter body below, generous bottom margin. Pull quotes in bottle green. Numbers in Inter with tabular digits, never in the serif.
- **Type sizes (1080 canvas):** headline Fraunces 700 at 88 px (optical size at display, `font-optical-sizing: auto`) · body Inter 400 at 42 px · subheads sage 500 at 32 px. LinkedIn 1200×627: headline 68 px. Thumbnail 1280×720: 120 px, ≤ 3 words, dark set. Japanese: Shippori Mincho 700 for headings, 400 for body, line-height 1.6, ≤ 12 characters per line.
- **Accent rule:** oxblood for one word, one number, or the full stop of the wordmark. 7.84:1 on cream, so it can also carry a 28 px label.
- **Dark set (YouTube thumbnails):** background green-black `#1E2A26` · text cream `#FAF7F2` · subheads `#A9B5AF` · accent `#F2A49E`.
- **Screenshots:** inset on cream with a sage 1 px frame; the serif headline above, never over the screenshot.
- *(assumption)* Classic is a deliberate contrast to the other two; it is the only direction that would not look at home next to the journal figures you like, and the only one with real headline weight for thumbnails.

## Contrast check (contrast_check.py · 2026-10-31)

| Dir | Pair | Use | Min | Measured | Result |
|---|---|---|---|---|---|
| A | `#161B26` on `#F7F4EE` | body, headline | 4.5 | 15.69 | pass |
| A | `#1C2D4F` on `#F7F4EE` | primary text, wordmark | 4.5 | 12.44 | pass |
| A | `#5C6670` on `#F7F4EE` | labels, captions | 4.5 | 5.33 | pass |
| A | `#C73E1D` on `#F7F4EE` | accent label | 4.5 | 4.63 | pass |
| A | `#F7F4EE` on `#1C2D4F` | button text | 4.5 | 12.44 | pass |
| A | `#F7F4EE` on `#C73E1D` | text on accent badge | 4.5 | 4.63 | pass |
| A | `#161B26` on `#E9E5DC` | text on card | 4.5 | 13.71 | pass |
| A dark | `#F7F4EE` on `#161B26` | thumbnail headline | 3.0 | 15.69 | pass |
| A dark | `#9AA3AE` on `#161B26` | thumbnail label | 4.5 | 6.75 | pass |
| A dark | `#E8745A` on `#161B26` | thumbnail accent | 4.5 | 5.81 | pass |
| B | `#26201C` on `#F8F5EF` | body, headline | 4.5 | 14.78 | pass |
| B | `#4A3B32` on `#F8F5EF` | primary text, wordmark | 4.5 | 9.83 | pass |
| B | `#73685D` on `#F8F5EF` | captions | 4.5 | 4.99 | pass |
| B | `#4F6640` on `#F8F5EF` | accent label | 4.5 | 5.84 | pass |
| B | `#26201C` on `#E6DFD3` | text on stone card | 4.5 | 12.15 | pass |
| B | `#4F6640` on `#E6DFD3` | accent on card | 4.5 | 4.80 | pass |
| B | `#F8F5EF` on `#4F6640` | text on moss button | 4.5 | 5.84 | pass |
| B | `#F8F5EF` on `#4A3B32` | text on umber button | 4.5 | 9.83 | pass |
| B dark | `#F8F5EF` on `#26201C` | thumbnail headline | 3.0 | 14.78 | pass |
| B dark | `#9DB07E` on `#26201C` | thumbnail accent | 4.5 | 6.85 | pass |
| C | `#1E2A26` on `#FAF7F2` | body, headline | 4.5 | 13.89 | pass |
| C | `#173F36` on `#FAF7F2` | primary text, pull quote | 4.5 | 10.91 | pass |
| C | `#5F6E68` on `#FAF7F2` | subheads, captions | 4.5 | 5.02 | pass |
| C | `#8A2E2B` on `#FAF7F2` | accent word | 4.5 | 7.84 | pass |
| C | `#FAF7F2` on `#173F36` | button text | 4.5 | 10.91 | pass |
| C | `#FAF7F2` on `#8A2E2B` | text on oxblood badge | 4.5 | 7.84 | pass |
| C | `#1E2A26` on `#E4E8E3` | text on sage card | 4.5 | 11.98 | pass |
| C dark | `#FAF7F2` on `#1E2A26` | thumbnail headline | 3.0 | 13.89 | pass |
| C dark | `#A9B5AF` on `#1E2A26` | thumbnail subhead | 4.5 | 7.01 | pass |
| C dark | `#F2A49E` on `#1E2A26` | thumbnail accent | 4.5 | 7.48 | pass |

30/30 pass. Rejected while checking: B caption `#7A6F64` (4.50, too close) → `#73685D` · C brass accent `#B5892E` (2.99) → oxblood `#8A2E2B` · C sage `#7C8A84` (3.37) → `#5F6E68`.

## Preview
`directions.html` (1080 wide, real fonts from Google Fonts, Japanese sample line on each row) → `preview/directions.png`.

## Decision (M2)
Pick one, mix two (for example "B layout with A's ink"), or want a different angle?
> Member (M2, 2026-10-31): **"A, Ruled Ink. Keep the vermilion marker. Wordmark: B's lowercase idea, set in A's face."**

**Result = Ruled Ink v1.0** — A's palette, type and figure-style layout unchanged; the draft wordmark is lowercase "halbrook ai" with one em of space between the words (B's idea) set in IBM Plex Sans Medium (A's face), ink only. Built in `tokens.json` · `design-system.md` · `look-sheet.html` · `logo/draft-wordmark.svg`.
