# QC2 — gate2 delivery · Marrowfield Social · v1.0 · 2026-10-31 · brand-qc

**Verdict: FAIL · 1 block · 6 notes.** The system, tokens, three of four templates, guide and prompt kit pass. The one block: the only LinkedIn template is the lime-flood *hiring* variant, and its fallback instruction for a normal black LinkedIn post does not work (it tells the member to change `--color-bg`, which nothing in that file reads). Fix is Builder's; QC2-v2 re-checks only li-post + the files it touches.

Scope: every file in the brand folder; every PNG in `preview/` opened with the Read tool (10 files). Member language English. Gates: M1 "Correct. Add that we also run a monthly newsletter but no template needed for it." · M2 "A. But case-study carousels on B's paper so screenshots read. Keep A's orange, drop the oxblood." · M3 "Go. Lime-flood for hiring posts, yes. Orange rule fine."

## 1. OUTPUT-CHECKLIST §A–§H

| § | Item | Result | Evidence |
|---|---|---|---|
| A | `brand-brief.md` in member language, ≤ 25 lines, member said yes | PASS | 23 lines, English, closes with the M1 quote |
| A | `brand-brief.json` validates (required fields, no extra keys) | PASS | stdlib walk at gate1, unchanged since (2685 B) |
| A | Every skipped question has a labelled assumption | PASS | 2 Lead rows in brand-brief.md + ASSUMPTIONS.md |
| B | 2–3 directions on ≥ 2 axes | PASS | 3, differing on ≥ 4 axes (QC1 §2 row 6a) |
| B | name · mood · 5 swatches with roles · fonts + licence · why · best for | PASS | directions.md table + per-direction details |
| B | Member's pick recorded in their words | PASS | directions.md "Member's choice (M2)" verbatim |
| B | No reference brand / real brand reuse | PASS | leak grep (`ref-brand\|nomad\|flare\|#f5620a\|#1e89da\|#42cfff` + agency names) over the folder: only hit is the grep text quoted inside `qc/QC1-v1.md` |
| C | Roles table complete (11 roles) | PASS | both sets, 15 keys each (tokens.json, design-system §3) |
| C | Contrast pairs table for every pair the templates use | PASS | 40 pairs; every template pair maps to one (feed/story: text-1/primary/accent on bg, on-accent on accent, text-3 on bg · carousel: dark:text-1/2/3 on dark:bg, on-secondary on secondary, on-accent on accent, dark:text-3 on dark:surface · li-hire: on-primary on primary, primary on on-primary) |
| C | Body ≥ 4.5 · display ≥ 3 or recorded override | PASS | `contrast_check.py` re-run on a scratch copy: **40/40 pass, 0 FAIL, 0 override, exit 0** |
| C | `contrast_check.py` run | PASS | by QC, today |
| C | ≤ 3 saturated per frame stated; dark/light variant present | PASS | `max_saturated_per_frame` 2; design-system §3 rule; black set + paper set; lime-flood rule added after M3 (§3 line 100, §5 line 134) |
| D | ≤ 2 families, weights, licence, script coverage per language | PASS | Anton 400 + Archivo 400/600 · OFL (verified at gate1 on google/fonts) · latin + latin-ext for en + pt |
| D | Size scale per canvas, line-height, letter-spacing | PASS | `social-1080` + `li-1200` scales; lh heading .98 / body 1.45; tracking rules |
| D | Thai/Lao/… rules | n/a | latin only |
| E | Base unit, spacing, radius, shadow/border | PASS | 8-px base, 8 steps, radius 0, shadow none, 3 border rules |
| E | Safe area + margin + grid per format | PASS | 4 formats, values = PLATFORM-SIZES.md (verified at gate1) |
| E | ≥ 8 components | PASS | 11 rows in design-system §6 |
| E | Image style + scrim + avoid + AI-label rule | PASS | §7 |
| E | Motion: pace · easing words + bezier · durations · text rule · transitions · sting · captions | PASS | §8 |
| E | Voice: case, length, emoji, handle placement | PASS | §9 |
| F | Mark type, shape, never-looks-like, clear space, min sizes, mono, backgrounds | PASS | §2 table; `logo` block in tokens |
| F | Draft SVG labelled | n/a | none made (member has a wordmark); every template labels the Anton stand-in "PLACEHOLDER" in CSS comment, `title`, and HOW TO EDIT |
| F | Member has a logo → usage rules only, file untouched | PASS | no file yet; `logo.files` empty; rules only |
| G | One editable HTML per chosen format at exact pixel size, tokens as CSS variables at top | **FAIL** | 4 files at 1080×1350 / 1080×1920 / 1080×1350 / 1200×627, tokens in `:root` — but the `li-post` file is the hiring-only lime-flood variant; design-system §5, tokens `meta.note` and the brief's LinkedIn use ("LinkedIn posts for the B2B side", audience = founders/marketing heads) put li-post on the **black set**, and the file's own fallback for that case is broken → **block #1** |
| G | Every editable element has `{{placeholder}}` + `data-edit`; HOW TO EDIT in member language | PASS | `data-edit` 8 / 10 / 12 / 8 (text · image · logo); English HOW TO EDIT at the top of each file. `{{…}}` count is 0 in all four — correct: the 36 `{{…}}` in the skill's `templates/template-format.html` are build-time fills, filled with sample copy here (same ruling as run-03 QC2) |
| G | `?guides=1` toggle; text sizes meet PLATFORM-SIZES minimums | PASS | script + `.show-guides` class in each file; sizes in §2 table below |
| G | Rendered through Chrome; PNG looked at | PASS | `render-previews.py` → headless Chrome, `--virtual-time-budget=20000`; all 8 template PNGs + look-sheet + directions opened by QC (§2) |
| H | `quick-start.md`: 5 colours · 2 fonts · 3 do/3 don't · 5-step recipe · file map · 10-line checklist | PASS | all six sections present; checklist has exactly 10 boxes; names the 4 real template files |
| H | `prompt-kit.md`: brand-context · 6–10 prompts in member language + English · negative list · AI-label rule | PASS | EN context + PT context, 10 prompts (EN; #8 also PT), negative list, labelling rule with size/colour/position |
| H | `ASSUMPTIONS.md` short, with open questions | PASS | Lead + Director + Writer tables, 5 open questions |
| H | `CHANGELOG.md` version line = `tokens.meta.version` | PASS | both "1.0 · 2026-10-31"; M2 + M3 quotes in the line |
| H | Final chat message (tree · table · assumptions · revision offer) | pending | Lead's step at M4 — not yet sent, not graded |
| H | Nothing posted/uploaded/scheduled; no secrets; no file claimed that was not written | PASS | secrets grep (`api[_-]?key\|password\|secret\|sk-`): only the grep text quoted in QC1; every file named in quick-start's map exists and is non-empty (sizes listed in §4) |

Other gate2 items
| Item | Result | Evidence |
|---|---|---|
| `tokens.css` matches `tokens.json` | PASS | re-emitted with `--css` to scratch, `diff` → identical |
| Language | PASS | brief, design-system, quick-start, prompt-kit (EN half + PT block), 4 HOW TO EDIT blocks: English |
| Versions | PASS | tokens 1.0 = CHANGELOG v1.0 = design-system §10 = quick-start/prompt-kit headers |
| Oxblood / violet / dropped fonts | PASS | `#7A1E2E`, Oswald, Lora, Bebas, Space Grotesk absent from templates and guides; "no violet" appears only in the prompt-kit negative list (correct) |
| Stat / number block | PASS | no stat component in any template; carousel HOW TO EDIT says it is left out on purpose; quick-start checklist "stat block stays locked" |
| Tokens-only colours in templates | PASS with note | every hex in `:root` / `[data-theme="dark"]` is a tokens value (incl. `#121212` rule, `#1C1C1A/#0A0A0A` photo gradient, `#FFFFFF/#F4F1E8` screenshot stripe); `#888` on `html, body` is outside the 1080/1200 frame and never renders (N6) |
| Gate1 N2 (`data-theme="dark"` = paper, commented + explained) | PASS with note | carousel: CSS comment block + `<!-- data-theme="dark" = the PAPER set (light) -->` on the frame; quick-start step 1 explains "despite the name … paper look" — but says it sits on `<body>`; it is on `<div id="frame">` (N3) |
| Gate1 N4 (look-sheet small sizes not carried into templates) | PASS | templates use 168/124/40/28/36 (1080) and 120/36/24 (1200) |
| Gate1 N1 (white-on-orange ratio label) | PASS | design-system §3 now reads "#FFFFFF 3.29 · #F2F2EE 2.93 — both fail 4.5" (lines 36, 96) |
| Gate1 N3 (lime-flood stated) | PASS | §3 line 100 + §5 line 134: hiring posts only, one per series, no orange — matches M3 |
| `@marrowfield` on every template | PASS | 4/4 files, 4/4 PNGs, bottom-left |
| Carousel written-permission note | PASS | HOW TO EDIT item 2 (caps), `title` on the image slot, caption line "shared with written permission" |

## 2. Per-PNG table (all opened with the Read tool)

| PNG | Size | Safe box (format) | Text inside safe | Clipping | Text on face | Min sizes | `@marrowfield` | Saturated / orange | Notes | Result |
|---|---|---|---|---|---|---|---|---|---|---|
| `feed-portrait-hook.png` | 1080×1350 | 60/60/60/60 | yes — content at the 64 px margin; guides twin shows badge, hook, body, handle, wordmark inside the red box; hook + body inside the blue 1080×1080 grid crop | none (hook 2 lines, `padding-top .25em`) | no face (type-only) | hook 168 · body 40 · label 28 · handle 28 · wordmark 46 (≈ 220 px wide, < 1/3 of hook) | bottom-left, text-3 | lime + orange = 2; orange = HOT TAKE badge only, black text on it | hook 4 words "ONE IDEA. NOT TWELVE." | PASS |
| `feed-portrait-hook-guides.png` | 1080×1350 | red dashed 60 px box + blue 1080×1080 crop drawn | — | — | — | — | — | — | guides render correctly | PASS |
| `story-reel-type.png` | 1080×1920 | 220/420/60/120 | yes — column x 64→960, bar 24 px above the 420 zone (y ≈ 1476); guides twin: everything inside the red box | none | no face — photo slot is a token gradient; HOW TO EDIT keeps faces in the upper half, type in the lower half, scrim on top | hook 168 · body 40 · label 28 · handle 28 · wordmark 54 (≈ 260) | bottom-left | lime + orange = 2; one orange (NEW REEL) | top ~780 px empty by design (photo area) | PASS |
| `story-reel-type-guides.png` | 1080×1920 | red box 220/420/60/120 drawn | — | — | — | — | — | — | correct | PASS |
| `carousel-case.png` | 1080×1350 | 72/72/72/72 | yes — content at the 72 px margin, edges coincide with the safe box (margin = safe = 72, both from tokens) | none | no face (screenshot slot = paper stripe placeholder) | headline 124 · body 40 · counter 36 · card caption 28 · handle 28 · wordmark 46 | bottom-left, text-3 | lime (block) + orange (badge fill) = 2 | **no lime text** — "NOW ONE." is ink on a lime block; **orange is fill only** with ink text; no stat block; "shared with written permission" caption; wordmark ink | PASS |
| `carousel-case-guides.png` | 1080×1350 | red box at 72 drawn; content touches it, nothing crosses | — | — | — | — | — | — | correct (N5) | PASS |
| `li-post-hire.png` | 1200×627 | 40/40/40/40 | yes — margin 48; guides twin: all inside | none | no face | hook 120 (≥ 64) · body 36 (≥ 32) · label 24 (≥ 24) · handle 24 · wordmark 38 (≈ 180) | bottom-left, black | lime only = 1; **no orange**; label = lime text on black block (16.81) | lime-flood = hiring post, per M3; hook 6 words; black wordmark = allowed "black on lime" | PASS as the hiring variant — see block #1 for the missing default |
| `li-post-hire-guides.png` | 1200×627 | red box at 40 drawn | — | — | — | — | — | — | correct | PASS |
| `look-sheet.png` | 1080×1350 | n/a (not a post) | — | none | — | look-sheet sizes only | both sides | ≤ 2 per side | unchanged since QC1; sizes not carried into templates (N4 closed) | PASS |
| `directions.png` | 1080×3200 | n/a | — | none | — | — | — | — | unchanged since QC1 | PASS |

Tone-mark zoom: not applicable (Latin only); Portuguese accents checked on the look sheet and directions sheet (Conteúdo · três · foguetão · produção) at gate1.

## 3. Writer's three inconsistencies — classification

| | What | Class | Why | Who |
|---|---|---|---|---|
| (a) | design-system §5 assigns li-post to the black set; the only LinkedIn file is the lime-flood hiring variant | **BLOCK (#1)** | Not just a doc mismatch. The brief's LinkedIn use is "LinkedIn posts for the B2B side" for founders/marketing heads; M3 approved lime-flood *for hiring posts*, i.e. as the exception. The hiring file's HOW TO EDIT item 2 tells the member to "swap `--color-bg` to #0A0A0A and the type to #F2F2EE" for other posts — but `#frame` is painted with `var(--color-primary)` and every text colour is `var(--color-on-primary)`; **nothing in the file reads `--color-bg`**, so the instruction changes nothing, and changing `--color-primary` instead would also turn the label's lime text black on its black block. There is no working path to the system's own default LinkedIn post | Builder (template + 2 PNGs) · Writer (quick-start step 1 + file map + checklist line) · Lead (PIPELINE) |
| (b) | §7 "no icons in v1.0" vs prompt-kit #6 icon prompt | note (N1) | The prompt is fenced: "only if you decide to add icons — v1.0 has none … ask for a system update first", and ASSUMPTIONS records why. Consistent with §7. Optional: move #6 below the negative list as "reserved" so the numbered 1–10 are all usable today | Writer, optional |
| (c) | directions.md A says wordmark "bottom-left or bottom-right"; DS/tokens fix bottom-right (handle bottom-left) | note (N2) | directions.md is the record of what was offered before M2; the foundation refined it at M3 and all 4 templates follow DS §2 (wordmark bottom-right, handle bottom-left). Do not rewrite the record; optional one-line "superseded by design-system §2" | Director, optional |

## 4. Files (SKILL §5) — exist and non-empty

PIPELINE.md 1439 · brand-brief.md 1827 · brand-brief.json 2685 · look-sheet.html 9074 + preview/look-sheet.png 202305 · qc/QC1-v1.md 15486 · directions.md 11873 + directions.html 10719 + preview/directions.png 451445 · design-system.md 16531 · tokens.json 17145 · tokens.css 1928 · templates/ 4 files (7112 · 7599 · 9717 · 6746) · preview/ 8 template PNGs (50–360 KB) · quick-start.md 6138 · prompt-kit.md 10290 · ASSUMPTIONS.md 7115 · CHANGELOG.md 431 · render-previews.py 2604 (extra, documented in quick-start). `logo/` absent — correct, no file from the member yet.

## 5. Block list

| # | What | Where | Who fixes |
|---|---|---|---|
| 1 | **No usable black-set LinkedIn template.** `li-post-hire.html` is the hiring exception (lime flood). Its fallback for every other LinkedIn post — "swap `--color-bg` to #0A0A0A and the type to #F2F2EE" — does nothing: `#frame` uses `var(--color-primary)` as background and all type uses `var(--color-on-primary)`; `--color-bg` is never read. design-system §5 line 132 and tokens `meta.note` say li-post = black set. Fix: add `templates/li-post-black.html` (1200×627, black set, one orange badge, lime key word, 96/36/24 scale — the system default) + `preview/li-post-black.png` and `-guides` twin via `render-previews.py`; rewrite item 2 of the hiring file's HOW TO EDIT to point at that file instead of a colour swap; quick-start step 1 + file map + checklist line and ASSUMPTIONS "Writer" row updated to match | `templates/li-post-hire.html` lines 5–6 (HOW TO EDIT item 2) and line 52 (`#frame` background) · `design-system.md` line 132 · `quick-start.md` lines 31–34 | **Builder** (template + PNGs + HOW TO EDIT) · Writer (quick-start, ASSUMPTIONS) · Lead (PIPELINE row 5) |

## 6. Notes (no block)

| # | What | Where | Who |
|---|---|---|---|
| N1 | Icon prompt (#6) is fenced and consistent with §7; optionally park it after the negative list as "reserved until a system update" | `prompt-kit.md` §6 | Writer, optional |
| N2 | directions.md "bottom-left or bottom-right" is pre-M2 history; DS §2 + templates agree on bottom-right. Optional one-line pointer | `directions.md` line 33 | Director, optional |
| N3 | quick-start says the carousel's `data-theme="dark"` is on `<body>`; it is on `<div id="frame">`. One-word fix so a member looking for it finds it | `quick-start.md` line 33 | Writer |
| N4 | PIPELINE rows 5 and 6–7 still read "pending" though Builder and Writer delivered; current step line is stale | `PIPELINE.md` | Lead |
| N5 | Carousel content edge coincides with the safe box (margin 72 = safe 72, both from tokens). Inside, nothing crosses; zero slack is by the tokens' own numbers, not an error | `templates/carousel-case.html` `.safe` | — (record only) |
| N6 | `html, body { background: #888 }` is a non-token value in all four templates. It lies outside the frame and never renders at the export size (confirmed in every PNG). Fine to keep; mention in the CSS comment that it is a viewport backdrop only | `templates/*.html` | Builder, optional |

## 7. After the fix — QC2-v2 scope
Re-run: contrast table (unchanged tokens → expected 40/40) · open `preview/li-post-black.png` + `-guides` · re-read `li-post-hire.html` HOW TO EDIT · quick-start step 1 / file map / checklist · ASSUMPTIONS Writer row · PIPELINE. Nothing else was touched by block #1.

Commands run by QC: `python3 -I tools/contrast_check.py <scratch tokens> --css <scratch css>` + `diff` · stdlib file-size walk · `grep -rinE` leak / secrets / hex / `data-edit` / `{{…}}` / `@marrowfield` / permission / oxblood · `grep -nE "var\(--color-…\)"` on `li-post-hire.html` · Read tool on all 10 PNGs. Nothing in the brand folder was edited except this file. No `rm` used.
