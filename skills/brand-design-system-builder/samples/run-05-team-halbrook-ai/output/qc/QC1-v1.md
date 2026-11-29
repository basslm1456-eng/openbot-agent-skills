# QC1 — gate1 foundation · Halbrook AI · v1.0 · 2026-10-31 · brand-qc

**Verdict: FAIL — 2 blocks (both Director, both one-line fixes).** Everything else on the gate1 list passes with evidence below. Brand folder: `samples/run-05-team-halbrook-ai/output/`. Member language: English. Checked against M1 "Yes. One edit: our product is called Ledgerline, mention it." and M2 "A, Ruled Ink. Keep the vermilion marker. Wordmark: B's lowercase idea, set in A's face."

## 1 · Contrast (`tools/contrast_check.py tokens.json`, run by QC)

| use | fg | bg | ratio | min | result |
|---|---|---|---|---|---|
| body on paper | text-1 | bg | 15.69 | 4.5 | PASS |
| labels, captions on paper | text-2 | bg | 5.33 | 4.5 | PASS |
| footnote, handle line on paper | text-3 | bg | 4.92 | 4.5 | PASS |
| body on card | text-1 | surface | 14.35 | 4.5 | PASS |
| label on card | text-2 | surface | 4.87 | 4.5 | PASS |
| button text | on-primary | primary | 12.44 | 4.5 | PASS |
| link / underlined text on paper | primary | bg | 12.44 | 4.5 | PASS |
| vermilion label or number on paper | accent | bg | 4.63 | 4.5 | PASS |
| vermilion marker on card (marker only) | accent | surface | 4.23 | 3 | PASS |
| text on vermilion badge | on-accent | accent | 4.63 | 4.5 | PASS |
| 'checked' label | success | bg | 5.81 | 4.5 | PASS |
| 'needs review' label | warning | bg | 5.40 | 4.5 | PASS |
| 'failed' label | danger | bg | 8.12 | 4.5 | PASS |
| paper text on ink scrim (over white = worst case) | on-primary | scrim | 6.22 | 4.5 | PASS |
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
| 'checked' label (dark) | dark:success | dark:bg | 7.79 | 4.5 | PASS |
| 'needs review' label (dark) | dark:warning | dark:bg | 8.60 | 4.5 | PASS |
| 'failed' label (dark) | dark:danger | dark:bg | 7.07 | 4.5 | PASS |

27/27 pass, exit 0. Independent WCAG recompute by QC (own Python, no tool) matches every stored ratio within 0.01; scrim worst case over white = `#575b63`, 6.21:1. No `override` needed. `tokens.css` re-emitted from a scratch copy with `--css` → identical to the shipped file; `--write` changes nothing in the JSON (ratios already filled).

## 2 · Check table

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Contrast table, no FAIL without override | PASS | table above, 27/27 |
| 2a | `tokens.json` required keys per `schema/tokens.schema.json` (stdlib check, `jsonschema` absent) | PASS | top: meta·color·type·space·radius·motion·safe_area · meta: brand·version·status·updated · color: roles·pairs · roles required 7/7 · every pair has fg·bg·use·min · families heading·body + name·weights·licence·scripts on all 4 · space base·steps · motion pace·ease·enter_ms·exit_ms · every safe_area has w·h·top·bottom·left·right · enums ok (pace medium, text_unit line, status Draft, logo.type wordmark) · every role/dark value matches the hex/rgba pattern |
| 2b | 12 roles (bg·surface·text-1/2/3·primary·secondary·accent·success·warning·danger·on-primary) | PASS | all present in `color.roles` and `color.dark`, plus on-accent·rule·hairline·scrim |
| 2c | `color.dark` present (yt-thumbnail watched on dark UI) | PASS | `color.dark` 16 keys · `dark_use` names yt-thumbnail |
| 2d | `safe_area` has every brief format | PASS | brief formats li-post·carousel·x-post·yt-thumbnail·web-og — all in `safe_area`, `space.margin`, `space.grid`; values match PLATFORM-SIZES (li 40, carousel 72, yt 40/120/40/40) |
| 2e | `meta.version` set | PASS | `"1.0"`, matches pattern; status Draft |
| 2f | `brand-brief.json` validates (stdlib) | PASS | required 8/8, no extra top-level keys (`additionalProperties:false`), meta 3/3, confirmed by_member+quote, personality 3 words, enums ok |
| 3a | ≤ 2 families + optional mono | PASS | IBM Plex Sans + Noto Sans JP; IBM Plex Mono labelled "figure labels and tables only" |
| 3b | Licence named and open | PASS | all four `licence: "OFL"`, source Google Fonts verified 2026-10-31 (QC confirms all three are on Google Fonts under OFL) |
| 3c | Scripts cover brief `language.scripts` latin + cjk | PASS | Plex Sans latin · Noto Sans JP cjk+latin · uncovered = none · JP stack puts Noto Sans JP first |
| 3d | CJK rule (line-height ≥ 1.5) | PASS | `line_height.cjk_min 1.5` · `script_rules.cjk` ≥ 1.5, no letter-spacing, ≤ 12 chars/line, Chrome only · design-system §4 "Japanese ≥ 1.5, no exceptions" |
| 4 | Traceability of 5 strong choices | PASS | see §3 below |
| 5 | Leak grep `ref-brand\|nomad\|flare\|#f5620a\|#1e89da\|#42cfff` | PASS | 2 hits, both the phrase "lens flare" inside the image **avoid** list (`tokens.json:527`, `design-system.md:128`) — false positive, not a leak. Real-company name grep (AI/doc-AI vendors, big tech) → 0 hits. No reference brand / Nomad / Flare hex, font or name anywhere |
| 6a | `directions.md`: 3 options on ≥ 2 axes | PASS | A cool/grotesk/figure-like/modern · B warm/humanist/architectural/modern · C green/serif/classic — differ on warm/cool, serif/sans, classic/modern, loud/quiet |
| 6b | Each has name·mood·5 swatches w/ roles·fonts w/ licence·why·best for | PASS | table rows Mood·Background·Text·Primary·Secondary·Accent·Fonts (OFL)·Why it fits·Best for, for A/B/C; 30/30 directions contrast table |
| 6c | Member's pick recorded in their words | PASS | "A, Ruled Ink. Keep the vermilion marker. Wordmark: B's lowercase idea, set in A's face." under "Decision (M2)" + result paragraph |
| 7a | `preview/look-sheet.png` opened | PASS | 1080×1350 · 5 swatches with hex + role readable · headline EN 2 lines · JP line in a real gothic JP font (Noto Sans JP, weight 500) · body · FIG. 1 card with tabular numbers · dark set card with JP · logo-direction note · nothing clipped, "draft" in the header label |
| 7b | `preview/logo-draft.png` opened | PASS | 1080×760 · top line "DRAFT · AI-GENERATED · NOT A FINAL LOGO" · mark on paper with clear-space box · paper on ink · three min sizes · nothing clipped |
| 7c | `preview/directions.png` opened | PASS | 1080×2560 · three rows, 5 swatches each, EN + JP sample, dark set each, wordmark idea each |
| 8a | `logo/draft-wordmark.svg` draft comment | PASS | line 2 `<!-- draft · AI-generated · not a final logo -->`; real text, IBM Plex Sans 500, `dx="1em"` |
| 8b | `logo.draft_ai_generated` true | PASS | `tokens.json › logo.draft_ai_generated: true`; design-system §2 "draft, AI-generated, not a final logo" |
| 9 | Must-avoid words absent as claims | PASS | "100% accurate" / "replaces your team" appear only inside avoid lists (brief, tokens.voice.must_avoid, design-system §9) |
| 10 | purple / neon / gradient / brain / robot only in avoid lists | **FAIL** | `tokens.json:534 image.scrim = linear-gradient(...)` and design-system §7 prescribe a gradient scrim while design-system §3 says "no gradients anywhere" and `image.avoid` says "purple-to-blue or any gradient" → block #1. purple/neon/brain/robot/glow/sci-fi: avoid lists only |
| 11 | Text sizes vs PLATFORM-SIZES minimums | **FAIL** | design-system §6 "Handle / hashtag line · Plex Mono 400 · 24 / 20" → 20 px on the 1200-wide canvas is below the 24 px label minimum and contradicts `tokens.json roles_use.text-3` "never under 24 px" → block #2. All other scale values meet minimums (1080: body 42, label 28, caption 34 · 1200: headline 64, body 32, label 24 · thumb: 110 ≤ 4 words, label 40) |
| 12 | Brief ≤ 25 lines, member language, confirmed quote | PASS | 24 lines, English, M1 quote on the last line |
| 13 | Secrets / posting | PASS | `api[_-]?key\|password\|secret` → 0 hits; nothing posted or uploaded |
| 14 | ASSUMPTIONS.md labels every non-brief choice | PASS | 10 Director assumptions + 2 Lead; each hex/decision not in the brief has a line |

## 3 · Traceability (5 strong choices → brief line)

| Choice | Value | Source |
|---|---|---|
| Primary colour | deep ink blue `#1C2D4F` | brief `taste.colours_have` "one deep ink-like colour (not fixed)" + M2 "A, Ruled Ink" (A = cool ink) · hue 220° (not purple) · ASSUMPTIONS #2 labels the blue-black choice |
| Accent | vermilion `#C73E1D`, one per frame | M2 "Keep the vermilion marker" · brief like #2 "one accent" |
| Heading/body font | IBM Plex Sans 400/500/600 (OFL) | brief `font_feel` "readable small, tabular numbers" + like #1 "thin rules, clear labels" + M2 pick A. Note: brief also says "humanist"; directions labelled A "grotesk sans" and B "humanist sans", member chose A knowingly — traceable, not a block |
| Mood words / principles | "precise · calm · human", "explain the hard thing in one sentence and stop" | brief `personality.words` and `person_at_party` verbatim |
| Image style + avoid | real screenshots on 1 px ink mat, office team photos, no AI faces, no gradient/glow/robot | brief `assets.photos`, `taste.dislikes`, `personality.never_feel`, `rules.must_avoid` |
| must_include | "Ledgerline on product posts" | M1 edit "our product is called Ledgerline, mention it" + labelled assumption (D4 skipped) in brief, tokens.voice, design-system §9 |
| Wordmark | lowercase "halbrook ai", 1 em gap, Plex Sans Medium | M2 "B's lowercase idea, set in A's face" |

## 4 · Block list

| # | What | Where | Who fixes |
|---|---|---|---|
| 1 | Gradient contradiction: "no gradients anywhere" / avoid "any gradient" vs. the prescribed `linear-gradient` ink scrim. Builder cannot follow both. Fix: reword the rule ("no colour gradients; the one exception is the transparent ink scrim fade on photos") or make the scrim a solid band — Director's call, one line in `tokens.json › image.avoid` + design-system §3 and §7 | `tokens.json:526` + `:534` · `design-system.md` §3 (Rules line) + §7 | Director |
| 2 | Handle / hashtag line 20 px on the 1200-wide canvas (li-post · web-og · x-post) is under the 24 px label minimum in PLATFORM-SIZES and under the tokens' own "text-3 never under 24 px". Fix: 24 on 1200 (and keep 24 on 1080, or raise to 28) | `design-system.md` §6 row "Handle / hashtag line" · `tokens.json roles_use.text-3` | Director |

## 5 · Notes (not blocks — for Director / Builder awareness)

- `x-post` canvas 1200×630 reuses web-og; PLATFORM-SIZES lists X at 1600×900 (1080×1080 also fine). Labelled in ASSUMPTIONS #7, so not a block — confirm with the member at M3 or at least state the deviation in quick-start.
- Look sheet FIG. 1 card shows four vermilion items (FLAGGED dot, 0.6 %, LEDGERLINE badge, "out." in the headline) and a blue button in the same frame, while the rule is one marker per frame and `max_saturated_per_frame: 1`. Acceptable on a specimen sheet; Builder must not copy that card density into templates — gate2 will check one accent per PNG.
- `directions.md` A card surface `#E9E5DC` became `#EEEAE1` in tokens (ASSUMPTIONS #1) — fine, pairs re-measured (14.35 / 4.87 / 4.23).
- `secondary` = `text-2` hex on purpose (stated in roles_use).
- `CHANGELOG.md` does not exist yet (Writer stage) — gate2 item, not gate1.
