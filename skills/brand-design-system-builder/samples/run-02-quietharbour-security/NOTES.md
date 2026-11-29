# Notes — sample run 02 · Quietharbour Security (fictional)

1. Proves the skill is not tied to one style: cool palette, quiet editorial tone, type-led (no photography), **dark + light sets from one tokens file**, an existing wordmark kept untouched, bilingual EN/DE, B2B LinkedIn + YouTube — the opposite of a warm Thai consumer brand.
2. Short path (Round S) used because a wordmark exists; only gap questions followed; the member skipped price and print → 4 labelled assumptions.
3. Three directions differed on light/dark, warm/cool, quiet/loud and serif/sans; the member picked one and tweaked the accent before build (amber → teal).
4. Revision v1.1 changed one thing (carousel to light) with a version bump and one changelog line.
5. Contrast: 21/21 pairs pass ≥ 4.5:1 (`python3 tools/contrast_check.py output/tokens.json`).
6. Templates rendered through headless Chrome and inspected by eye: nothing outside the safe boxes, no clipping; profile monogram sits inside the inner 70 % circle.
7. Found while rendering (skill-level, fix outside this folder): in `templates/template-format.html` the rule `.guides { display:none }` also matches `<body class="guides">`, so switching guides on hides the whole page. Rename the overlay class (here: `.safe-guides`). Also, headless Chrome on this Mac returned a blank screenshot for any `file://` URL carrying `?query` or `#hash`, so previews are rendered from temp copies (`output/render-previews.py`) instead of URL switches.
8. Fonts are loaded from Google Fonts in the templates; offline the system fallback renders, which is what the previews here show if the network was blocked — sizes and layout are unaffected.
9. Brief JSON checked against `schema/brand-brief.schema.json` for required keys with the standard library (jsonschema is not installed).
10. Not done: no real wordmark file (member has not exported it; templates carry a text placeholder marked `data-edit="logo"`); no German template variants rendered (same template, different text).

## Output checklist result
| Section | Result | Note |
|---|---|---|
| §A Brief | PASS | brief v1.1 confirmed in the member's words; JSON required keys present; 4 assumptions |
| §B Directions | PASS | 3 directions, ≥ 2 axes apart; pick + tweak recorded; no real brand values reused |
| §C Colour | PASS | roles complete for both sets; 21 pairs measured, all PASS; max 2 saturated per frame |
| §D Typography | PASS | 2 families + mono; weights, OFL, Latin-ext for German; scale per canvas; German rules |
| §E Layout / components / image / motion / voice | PASS | 11 components; safe areas per format; motion tuned for talking-head + screen |
| §F Logo | PASS | existing wordmark rules only; no draft SVG made; monogram use defined |
| §G Templates | PASS | 4 HTML at exact size, tokens at top, data-edit + HOW TO EDIT; rendered and looked at |
| §H Guide / prompt kit / housekeeping | PASS | quick-start, prompt kit EN+DE, ASSUMPTIONS, CHANGELOG v1.0 + v1.1, tokens version 1.1 |
