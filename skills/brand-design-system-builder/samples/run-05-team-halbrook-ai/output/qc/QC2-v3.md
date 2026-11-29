# QC2 — gate2 delivery · Halbrook AI · v1.0 · re-check N=3 (Builder revision after QC2-v2 PASS) · 2026-10-31 · brand-qc

**Verdict: PASS — 0 blocks.** Scope: braces removed from template markup, thumbnail wordmark + photo note lifted 24 px, all 10 template PNGs re-rendered. Everything re-verified by QC on the files and by opening every re-rendered PNG. QC2-v1 §1 (§A–§H) and QC2-v2 §1 (tokens/doc fixes) stand unchanged — no token, colour, size or doc touched in this round (tokens.json/css, design-system, quick-start, prompt-kit, CHANGELOG all still 20:20).

## 1 · Template files

| Template | `grep -c '{{'` | Where | `data-edit` | Foreign hex | HOW TO EDIT · guides | "Ledgerline" · banned claims |
|---|---|---|---|---|---|---|
| li-post-insight.html | 1 | comment line 13 "Placeholders (the data-edit elements, in order): {{label}} · {{headline}} …" | 8 (unchanged) | none | EN · `?guides=1` + class fallback | 2 · none |
| carousel-slide.html | 1 | comment line 16 | 16 (unchanged) | none | EN · yes | 1 · none |
| yt-thumbnail.html | 1 | comment line 16 | 6 (unchanged) | none | EN · yes | 1 · none |
| web-og.html | 1 | comment line 15 | 7 (unchanged) | none | EN · yes | 1 · none |

Thumbnail lift verified in CSS: `.bar { … padding-bottom: var(--space-4) }` (line 90) and `.photo .note { bottom: calc(var(--safe-bottom) + var(--space-4)) }` (line 79) → both 24 px above the 120 px bottom safe line. No `gradient` in any template outside the "no gradient" comment.

## 2 · Freshness (PNG newer than its HTML)

| HTML (mtime) | PNGs (mtime) | Result |
|---|---|---|
| li-post-insight.html 20:22:23 | li-post-insight.png 20:22:27 · -guides 20:22:28 | PASS |
| carousel-slide.html 20:22:23 | carousel-slide.png 20:22:29 · -guides 20:22:30 · -dark 20:22:31 · -dark-guides 20:22:32 | PASS |
| web-og.html 20:22:23 | web-og.png 20:22:35 · -guides 20:22:36 | PASS |
| yt-thumbnail.html 20:23:02 | yt-thumbnail.png 20:23:02 (same second) · -guides 20:23:03 | PASS — the render shows the lifted wordmark/note (below), so it is from the revised file |

Dimensions unchanged: 1200×627 · 1080×1350 ×4 · 1280×720 ×2 · 1200×630 ×2. Foundation PNGs (look-sheet 18:00, logo-draft 20:11, directions 17:48) untouched and not in scope.

## 3 · Per-PNG (all 10 opened with the Read tool)

| PNG | Braces | Safe box (guides twin) | Headline lines | Vermilion count | Wordmark | Other |
|---|---|---|---|---|---|---|
| li-post-insight.png | none | all text inside the 40 px box; nothing on a line | 2 ("Where the model still / fails") | 1 — stat "4.2%" | outlined Plex, 192 px, inside top-left | label, body, unit, footnotes legible; "Ledgerline" in label + source |
| li-post-insight-guides.png | none | dashed box clear of every glyph | 2 | 1 | same | PASS |
| carousel-slide.png | none | inside 72 px box | 2 ("Three fields we check / twice") | 1 — `<em>` "check twice" | 240 px ink | JP 数字は二度確認します Noto Sans JP, lh 1.5; table dot slate |
| carousel-slide-guides.png | none | clear | 2 | 1 | same | PASS |
| carousel-slide-dark.png | none | inside | 2 | 1 — dark accent | 240 px paper SVG | PASS |
| carousel-slide-dark-guides.png | none | clear | 2 | 1 | same | PASS |
| yt-thumbnail.png | none | wordmark now at ≈ y 548–576, 24 px above the bottom safe line (was on it); "SET --PHOTO" note ≈ y 530–565, inside | 2 ("Where it still / fails", 4 words) | 1 — `<em>` "still fails" | 216 px paper SVG, Plex letterforms | no face, no photo text |
| yt-thumbnail-guides.png | none | dashed box (40 / 600 / 40 / 1240) clear of wordmark and note — the QC2-v1 note 4 is resolved | 2 | 1 | same | PASS |
| web-og.png | none | inside 40 px box | 2 ("Documents in. Checked data / out." — widow unchanged, cosmetic) | 1 — dot before label; primary button = the allowed 2nd saturated colour | 192 px ink | "Book a demo" 26 px = token |
| web-og-guides.png | none | clear | 2 | 1 | same | PASS |

## 4 · Block list

(none)

## 5 · Remaining optional notes (unchanged, not blocks)

- `look-sheet.html/.png` still render the wordmark as live Plex text rather than the SVG (same letterforms).
- `web-og` headline widow "out." — cosmetic; HOW TO EDIT tells the member to shorten words.
- ASSUMPTIONS.md has no line recording that font_feel "humanist" was superseded by the M2 pick — harmless.

Gate2 clear for M4 delivery.
