# QC2 — gate2 delivery · Halbrook AI · v1.0 · 2026-10-31 · brand-qc

**Verdict: FAIL — 3 blocks (2 Director, 1 Writer; each a one-line fix, no re-render of templates needed unless the Director changes the button size token).** Every PNG opened by QC; every number re-run by QC; the member's export recipe from quick-start was executed by QC and reproduces the Builder's render. Brand folder: `samples/run-05-team-halbrook-ai/output/`. Member language English. Gate quotes checked: M1 "Yes. One edit: our product is called Ledgerline, mention it." · M2 "A, Ruled Ink. Keep the vermilion marker. Wordmark: B's lowercase idea, set in A's face." · M3 "Yes, build. X reusing the share image is fine. The wordmark draft is a good start."

## 1 · OUTPUT-CHECKLIST §A–§H

| § | Item | Result | Evidence |
|---|---|---|---|
| A | `brand-brief.md` EN, ≤ 25 lines, member yes quoted | PASS | 24 lines · M1 quote last line |
| A | `brand-brief.json` validates | PASS | stdlib check QC1-v1: required 8/8, no extra keys, enums ok |
| A | Skipped question → labelled assumption | PASS | must_include (D4) + price level, in brief + ASSUMPTIONS.md › Lead |
| B | 2–3 directions on ≥ 2 axes · name/mood/5 hex/fonts+licence/why/best for · pick in member's words · no real-brand reuse | PASS | carried from QC1-v1 (unchanged files: directions.md 11.9 KB, preview/directions.png 1080×2560 opened again) |
| C | Roles table complete (12 roles) | PASS | tokens `color.roles` + `color.dark`; design-system §3 |
| C | Contrast pairs with measured ratios | PASS | 27 pairs, `tools/contrast_check.py` run by QC → 27/27 pass, exit 0 |
| C | Body ≥ 4.5 · display ≥ 3 or override | PASS | lowest body pair 4.63 (accent on bg) · lowest display 4.23 (accent on surface, min 3) |
| C | ≤ 3 saturated rule stated · dark variant present | **FAIL** | rule is stated but as `max_saturated_per_frame: 1`, which design-system §6 (primary button "the only filled primary block per frame" + one vermilion marker), the delivered `preview/web-og.png` (vermilion dot + blue button) and prompt-kit §0 "Max 1 saturated colour per image" contradict → block #1. Dark set present (yt-thumbnail, carousel dark) |
| D | ≤ 2 families + mono · weights · licence · scripts per language | PASS | IBM Plex Sans + Noto Sans JP + Plex Mono (figure labels only), all OFL, latin + cjk covered |
| D | Size scale per canvas · line-height · letter-spacing | PASS with block | social-1080 / li-1200 / thumb-1280 / doc-pt present · **no `button` size in the scale** while §6 specifies "32 / 26" and `templates/web-og.html` hard-codes `--size-button: 26px` → block #2 |
| D | CJK rule (Thai n/a) | PASS | `line_height.cjk_min 1.5`, `script_rules.cjk`, templates `.jp { line-height: 1.5; letter-spacing: 0 }` |
| E | Base unit · spacing · radius · shadow/border | PASS | 8 · 4–120 · 2/4/8/999 · shadow none · 1 px rules |
| E | Safe area + margin + grid per format | PASS | 5 formats incl. x-post (M3 confirmed reuse of web-og) |
| E | ≥ 8 components | PASS | 11 rows in §6 |
| E | Image style · scrim · avoid · AI-label rule | PASS | §7; scrim solid band `rgba(22,27,38,0.72)`; `grep -c linear-gradient` = 0 in tokens.json · tokens.css · design-system.md · all 4 templates · look-sheet.html · both SVGs |
| E | Motion: pace · easing words + bezier · enter/exit · text rule · transitions · sting · captions | PASS | §8 / tokens.motion. Note: caption bar lh 1.4 has no token (tokens `line_height` has heading/body/number/cjk only) — see notes |
| E | Voice on screen | PASS | §9 / tokens.voice; must_avoid list incl. hype words, no "!" |
| F | Mark type · shape · never-looks-like · clear space · min sizes · mono · backgrounds | PASS | §2 + tokens.logo. Note: "print 12 mm" in §2 while brief `rules.print = false` and `logo.min_px` has no print key — see notes |
| F | Draft SVG labelled in file and doc | PASS | `logo/draft-wordmark.svg` and `logo/draft-wordmark-dark.svg` line 2 `<!-- draft · AI-generated · not a final logo -->` · 1 `<path>` each, 0 `<text>`, 0 `@import` (self-contained) · fills `#161B26` / `#F7F4EE` only · viewBox 549.50×72.58 = 7.571:1 · tokens `logo.draft_ai_generated: true`, `logo.files` lists both SVGs + PNG · §2 "draft, AI-generated, not a final logo" · every template `<img>` carries an HTML comment saying the same |
| G | One HTML per chosen format at exact px, tokens as CSS vars at top | PASS | li-post 1200×627 · carousel 1080×1350 (light + dark via `data-theme`) · yt-thumbnail 1280×720 · web-og 1200×630 (= x-post, M3) · `:root` block "from tokens.css v1.0"; hex values in templates ⊆ tokens roles/dark (QC script: 0 foreign hex per file) |
| G | `{{placeholder}}` + `data-edit` on every editable element · HOW TO EDIT in member language | PASS | data-edit counts 8 / 16 / 6 / 7 · placeholders 8 / 15 / 4 / 6 (images use `data-edit="logo"` / `"image"` without braces) · `<!-- HOW TO EDIT … -->` English, first thing in each file |
| G | `?guides=1` toggle · text sizes ≥ PLATFORM-SIZES | PASS | script `location.search.includes('guides=1')` + `body.show-guides` fallback for headless file:// (documented in render-previews.py) · sizes per PNG table below |
| G | Rendered through Chrome, PNG looked at | PASS | `render-previews.py` (headless Chrome, `--virtual-time-budget=20000`) · 10 template PNGs + 3 foundation PNGs opened by QC · QC also ran the quick-start step-5 command from the brand folder → 1200×627, 76.8 KB, identical to the Builder's render, Plex/Plex Mono loaded |
| H | `quick-start.md`: 5 colours · 2 fonts · 3 do/3 don't · 5-step recipe · file map · 10-line checklist | **FAIL** | all six parts present (checklist = 10 boxes) but the file map names only `logo/draft-wordmark.svg`; `logo/draft-wordmark-dark.svg` (used by carousel + thumbnail templates) is absent → block #3 |
| H | `prompt-kit.md`: context block · 6–10 prompts EN + member language · negative list · AI-label rule | PASS | §0 EN + §0-JA · 10 prompts, each EN + JA · negative list · labelling rule with size/position. JA is the brief's second language; English is the member's language |
| H | `ASSUMPTIONS.md` short, assumptions + open questions | PASS | Lead 2 · Director 10 · Writer 6 · 5 open questions, M3 answers folded in |
| H | `CHANGELOG.md` version line = `tokens.meta.version` · revision changes listed | **FAIL** (part of block #3) | v1.0 = tokens 1.0 ✓ · QC1 fixes listed ✓ · the Director's later change (wordmark text → outlined paths, new `logo/draft-wordmark-dark.svg`, 20:11) is not listed; CHANGELOG was written 20:07 |
| H | Final chat message | n/a | Lead's M4 step, after QC2 |
| H | Nothing posted/uploaded/scheduled · no secrets · no file claimed that was not written | PASS | `api[_-]?key\|password\|secret\|bearer` → 0 · every path named in quick-start, prompt-kit, design-system §2, tokens.logo.files exists and is non-empty |
| — | Leak grep `ref-brand\|nomad\|flare\|#f5620a\|#1e89da\|#42cfff` | PASS | 0 hits outside "lens flare" in avoid lists. Real-company grep: only "IBM" inside "IBM Plex" (OFL font name) and "Google" in the standard Chrome app path fallback in render-previews.py (`CHROME_PATH` env wins) |
| — | Forbidden claims as claims | PASS | "100% accurate" / "replaces your team" / hype words appear only in avoid lists, HOW TO EDIT warnings and prompt instructions |
| — | `tokens.css` = `tokens.json` | PASS | re-emitted with `--css` from a scratch copy → identical (diff empty); tokens.json change since QC1-v2 is `logo.files` + `logo.format` only |
| — | Language | PASS | brief, design-system, quick-start, templates' HOW TO EDIT, ASSUMPTIONS, CHANGELOG in English; prompt-kit EN + JA |

## 2 · Per-PNG table (all opened with the Read tool; sizes are the template CSS values confirmed in the render)

| PNG | Size | Safe box (PLATFORM-SIZES) | Inside? | Clipping | Sizes vs minimum | Vermilion count | Logo | Must-include / claims | Result |
|---|---|---|---|---|---|---|---|---|---|
| li-post-insight.png | 1200×627 | 40/40/40/40 | yes — content inset 48 (guides twin: dashed box clear of all text) | none; braces of placeholders render but nothing cut | headline 64 ≥ 64 · body 32 ≥ 32 · label 24 ≥ 24 · footnote 24 · stat 96 | 1 (stat number) | outlined Plex wordmark 192 px wide (≥ 160), 7.57:1 not stretched, 24 px rule gap ≥ "h" height (≈ 18 px) | "Ledgerline" in label + source line · no banned words | PASS |
| li-post-insight-guides.png | 1200×627 | dashed box at 40 px | yes | none | same | 1 | same | same | PASS |
| carousel-slide.png | 1080×1350 | 72/72/72/72 | yes — inset 96 | none; JP line 数字は二度確認します in Noto Sans JP 60 px, lh 1.5, 10 chars ≤ 12 | headline 80 · JP 60 · body 42 ≥ 40 · label 28 ≥ 28 · table 34 · footnote 28 | 1 (`<em>` "check twice"); table dot slate | 240 px (≥ 200), ink SVG | "Ledgerline" in label · no banned words; "99.1 %" is a measured number, not an absolute claim | PASS |
| carousel-slide-guides.png | 1080×1350 | dashed at 72 | yes | none | same | 1 | same | same | PASS |
| carousel-slide-dark.png | 1080×1350 | 72 | yes | none; JP renders paper on ink | same | 1 (dark accent `#E8745A`) | paper SVG `draft-wordmark-dark.svg` 240 px | same | PASS |
| carousel-slide-dark-guides.png | 1080×1350 | dashed at 72 | yes | none | same | 1 | same | same | PASS |
| yt-thumbnail.png | 1280×720 | 40/120/40/40 | yes — but the wordmark baseline sits exactly on the bottom safe line (y = 600; `.text{bottom:120px}` + `.bar{margin-top:auto}`) — see note 4 | none | headline 110 ≥ 90, 4 words · label 40 ≥ 36 | 1 (`<em>` "still fails") | 216 px (≥ 180) paper SVG; 48 px to the photo column ≥ "h" | "Ledgerline · ep. 12" · talking-head column is a solid surface placeholder, no AI face, text never on the photo | PASS (note 4) |
| yt-thumbnail-guides.png | 1280×720 | dashed box top 40 · bottom 600 · sides 40 | yes (logo touches the line) | none | same | 1 | same | same | PASS (note 4) |
| web-og.png | 1200×630 | 40 | yes — inset 48 | none; headline wraps "out." alone on line 2 (cosmetic) | headline 64 · body 32 · label 24 · button 26 (≥ 24 label min; size not in tokens → block #2) · footnote 24 | 1 (dot before label) + the primary-blue button → counts as 2 saturated under the "1" rule → block #1 | 192 px ink SVG | "Ledgerline" in label · "with every limit published" ok | PASS for sizes/safe; feeds blocks #1 #2 |
| web-og-guides.png | 1200×630 | dashed at 40 | yes | none | same | as above | same | same | same |
| logo-draft.png | 1080×720 | — | — | none | — | 0 | outlined paths loaded as `<img>` with no web font → Plex letterforms (double-storey a, Plex k/b terminals) prove self-containment; ink on paper, paper on ink, 160/110/48 px rows | header "DRAFT · AI-GENERATED · NOT A FINAL LOGO" | PASS |
| look-sheet.png | 1080×1350 | — | — | none | — | 1 on the light frame (LEDGERLINE badge); dark frame "fails" | header wordmark is live HTML text (file predates the SVG swap, 18:00 vs 20:11) — same letterforms, see note 5 | "Ledgerline" · "DRAFT" | PASS |
| directions.png | 1080×2560 | — | — | none | — | per direction | — | — | PASS (unchanged since M2) |

## 3 · Block list

| # | What | Where | Who fixes |
|---|---|---|---|
| 1 | **Saturated-colour rule contradicts the delivered system.** `max_saturated_per_frame: 1`, but §6 defines a primary-blue button as "the only filled primary block per frame" next to one vermilion marker, `preview/web-og.png` ships with both (dot + button), and prompt-kit §0 / §0-JA tell AI tools "Max 1 saturated colour per image". Fix (one decision, three lines): either set `max_saturated_per_frame: 2` with `roles_use.primary` saying "primary + accent are the two; nothing else saturated", or state that the deep ink blue (value 0.31) counts as ink and is not a saturated colour — then mirror the wording in design-system §3 Rules and prompt-kit §0 / §0-JA | `tokens.json › color.max_saturated_per_frame` · `design-system.md` §3 Rules + §6 Button row · `prompt-kit.md` §0 line "Max 1 saturated colour per image" and §0-JA "彩度の高い色は 1 画像に 1 色まで" · `preview/web-og.png` | Director (tokens + design-system) · Writer mirrors prompt-kit |
| 2 | **Button size has no token.** §6 "Button / CTA · Plex Sans 500 · 32 / 26" — 26 (and 32 as a button size) are not in `type.scale`; `templates/web-og.html:46` hard-codes `--size-button: 26px` under a comment that says "do not invent new colours here" / HOW TO EDIT "do not add new ones". Tokens are the declared source of truth ("if this document and the tokens disagree, the tokens win"), so today the button has no size. Fix: add `button: 32` to `social-1080` and `button: 26` to `li-1200` (both ≥ label minimum), re-emit tokens.css (`--size-` vars are emitted), Builder re-points the template comment to the token | `tokens.json › type.scale` · `tokens.css` · `design-system.md` §6 · `templates/web-og.html:46` | Director (tokens + css) · Builder (template comment; no visual change) |
| 3 | **Dark logo file and the outlined-path change are not in the member's docs.** `quick-start.md` "Where everything is" lists `logo/draft-wordmark.svg` only; `CHANGELOG.md` names `logo/draft-wordmark.svg` only and does not record the 20:11 change (text SVG → outlined paths, new `logo/draft-wordmark-dark.svg`, templates switched to `<img data-edit="logo">`). Both docs were written 20:05–20:07, before the Director's change. Fix: one line each | `quick-start.md` file map · `CHANGELOG.md` v1.0 line (or a new line, same version) | Writer |

**Most important block: #1** — it is the rule the member will use to check every post, and the system currently fails its own rule on a delivered template.

## 4 · Writer's reported inconsistencies — classification

| Reported | Classification | Reason |
|---|---|---|
| §6 button "32 / 26", 26 not in scale, no button token | **Block #2 (Director)** | tokens are the source of truth and lack the value a template needs |
| §6 caption bar lh 1.4 vs `line_height.body` 1.5 | Note (Director, optional) | caption bar is a separate video component; tokens simply have no caption line-height. Add `line_height.caption: 1.4` to tokens (and `motion.caption_style` text) so the doc value has a source — no contradiction with body text |
| §2 logo "print 12 mm" while `rules.print = false` and `logo.min_px` has no print key | Note (Director, optional) | harmless extra guidance outside the brief's scope; either delete or add `min_px.print_mm: 12` so doc and tokens agree. Not a readability or brief violation |
| `max_saturated_per_frame: 1` vs §6 primary button + vermilion | **Block #1 (Director; Writer mirrors)** | contradiction is visible on a delivered PNG and in the prompt kit |
| brief font_feel "humanist" vs directions calling Plex "grotesk" | Not a block, no change needed | directions.md labelled A "grotesk sans" and B "humanist sans" side by side; the member picked A knowingly at M2 ("A, Ruled Ink"). Traceability holds via M2. Suggest ASSUMPTIONS.md gets one line "font_feel 'humanist' superseded by the M2 pick" for the record (Writer, optional) |

## 5 · Notes (not blocks)

1. Preview PNGs show the `{{…}}` braces (they are template renders, as the skill specifies). For M4 the Lead may want to say so in one line so the member does not read the braces as a bug.
2. `quick-start.md` step 1 says set `data-theme="dark"` "on `<body>`"; the template's HOW TO EDIT says on the `<html>` tag. Both work (`[data-theme="dark"]` is an attribute selector on any ancestor), but the two instructions should match — Writer, one word.
3. `web-og.png` headline wraps with "out." alone on line 2 — cosmetic; the HOW TO EDIT already tells the member to shorten words rather than the font.
4. `yt-thumbnail`: the wordmark's baseline lies exactly on the bottom safe line (y = 600). It is inside the box and bottom-left is not where YouTube draws the duration badge, but the guides twin shows the dashed line cutting through the letters, which a member will read as "touching". Builder: `.bar { padding-bottom: var(--space-4) }` (24 px ≥ clear space) lifts it off the line — optional, re-render two PNGs.
5. `look-sheet.html` / `.png` predate the logo swap (18:00 vs 20:11): the header wordmark is live Plex text, not the SVG. Letterforms are the same; nothing on the sheet contradicts the tokens. Optional: swap to `<img src="logo/draft-wordmark.svg">` and re-render so every surface uses the same file.
6. `render-previews.py` falls back to the standard macOS Chrome app path when `CHROME_PATH` is unset — a standard install path, not a personal one; env override is honoured (team rule satisfied in spirit; the Lead may prefer "exit with a message" instead of a default).
7. SVG `width="550" height="73"` round the viewBox (7.534 vs 7.571); default `preserveAspectRatio` (meet) means no stretch — verified visually in logo-draft.png and the four templates.
8. Look-sheet FIG. 1 badge is 22 px (specimen only; templates use 24/28 — verified above).
9. QC1-v2 carry-over: x-post 1200×630 vs PLATFORM-SIZES 1600×900 — now confirmed by the member at M3, closed.
