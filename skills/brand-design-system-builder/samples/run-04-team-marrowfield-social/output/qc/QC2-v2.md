# QC2-v2 — gate2 re-check after fix round 1 · Marrowfield Social · v1.0 · 2026-10-31 · brand-qc

**Verdict: PASS · 0 blocks · 2 notes.** Block #1 from QC2-v1 (no usable black-set LinkedIn template; dead `--color-bg` swap instruction) is closed. Everything the revision touched was re-verified by QC; everything else stands as graded in `qc/QC2-v1.md`.

Scope of this round (per the "after a revision" rule): the files changed since QC2-v1 (`find -newer qc/QC2-v1.md`): `templates/li-post-black.html` (new) · `templates/li-post-hire.html` · `preview/li-post-black.png` + `-guides` (new, the only PNGs re-rendered) · `quick-start.md` · `ASSUMPTIONS.md` · `PIPELINE.md` · `render-previews.py` — plus the contrast table and versions.

## 1. Contrast — `contrast_check.py` on a scratch copy of `tokens.json`
40/40 pass · 0 FAIL · 0 override · exit 0 (tokens unchanged since QC1; full table in `qc/QC1-v1.md` §1). `tokens.css` re-emitted with `--css` and diffed against the delivered file: **identical**.

## 2. Re-check table

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | `templates/li-post-black.html` exists, 1200×627, black set | PASS | `#frame` 1200×627, `background: var(--color-bg)` `#0A0A0A`, `data-set="black"`; `:root` carries the full black-set roles + li-1200 sizes; every hex is a tokens value (`#0A0A0A · #1C1C1A · #F2F2EE · #C9C9C2 · #A3A39C · #C8FF3D · #FF4F1F · #FFFFFF`); `#888` is the viewport backdrop and now carries the comment "never in the export" (QC2-v1 N6 closed for this file) |
| 2 | Sizes 120 / 36 / 24 | PASS | `--size-hook: 120px · --size-body: 36px · --size-label: 24px · --size-handle: 24px · --size-wordmark: 38px` (≈ 180 px wide = `logo.min_px.wordmark_width_li`) — all at or above the 1200×627 minimums (64 / 32 / 24) |
| 3 | Markers | PASS | `data-edit` 8 (text 4 · logo 1 + comment) · English HOW TO EDIT block · `?guides=1` toggle + `.show-guides` · `@marrowfield` ×2 · no `{{…}}` (build-time fills, filled) |
| 4 | HOW TO EDIT cross-reference | PASS | item 2: "Hiring posts use the lime-flood file instead: li-post-hire.html (one per series)"; written-permission line and "No 'guaranteed' anything" present |
| 5 | `li-post-hire.html` item 2 — dead colour-swap text gone | PASS | now reads "For any other LinkedIn post do not recolour this file — use li-post-black.html (the normal post on the black set)"; `grep -nE "color-bg to\|swap --color"` → 0 hits; rest of the file unchanged |
| 6 | `render-previews.py` renders the new file | PASS | `SIZES` has `"li-post-black": (1200, 627)`; both PNGs present, 49 970 B / 52 455 B, 1200×627 |
| 7 | `quick-start.md` names all five files | PASS | step 1 lines 31–35 list feed-portrait-hook · story-reel-type · carousel-case · **li-post-black** ("the normal LinkedIn post") · li-post-hire ("hiring post only — the one exception to the black base"); file map line 51 "the 5 editable HTML files above (… li-post-black · li-post-hire)"; checklist still exactly 10 lines |
| 8 | `quick-start.md` says `data-theme` is on `#frame` | PASS | line 33: "The `<div id="frame">` has `data-theme="dark"` — despite the name, that switch turns on the paper look" (QC2-v1 N3 closed) |
| 9 | `ASSUMPTIONS.md` Writer row updated | PASS | line 38: "Two LinkedIn templates: `li-post-black.html` (black set, the normal post — matches design-system §5) and `li-post-hire.html` (lime-flood, hiring posts only, the M3 exception) … resolved at QC2 · Builder adds the file" — the old "no black-set LinkedIn file in v1.0" row is gone |
| 10 | `PIPELINE.md` row 5 lists five templates | PASS | "templates/ ×5 · feed-portrait-hook · story-reel-type · carousel-case (paper) · li-post-black · li-post-hire (lime-flood, hiring only)"; rows 5 and 6–7 now "fix round 1", QC2 row "running" (QC2-v1 N4 closed) |
| 11 | Version 1.0 | PASS | `tokens.meta.version` "1.0" = CHANGELOG v1.0 line = design-system §10 = template headers "tokens v1.0" (incl. the new file). CHANGELOG correctly has no new line: same version, fix inside v1.0 before delivery |
| 12 | Leak / secrets / dropped values | PASS | `grep -rinE "ref-brand\|nomad\|flare\|#f5620a\|#1e89da\|#42cfff\|api[_-]?key\|password\|secret"` over the folder excluding `qc/`: 0 hits; `7A1E2E\|4A1FA3\|oxblood\|violet` in `templates/`: 0 hits |
| 13 | Design-system §5 ↔ templates now agree | PASS | §5 line 132 li-post = black set → `li-post-black.html`; §3 line 100 / §5 line 134 lime-flood for hiring only → `li-post-hire.html`. Writer's inconsistency (a) closed |

## 3. Per-PNG table (opened with the Read tool this round)

| PNG | Size | Safe box | Text inside safe | Clipping | Text on face | Min sizes | `@marrowfield` | Saturated / orange | Result |
|---|---|---|---|---|---|---|---|---|---|
| `li-post-black.png` | 1200×627 | 40/40/40/40 | yes — content at the 48 px margin; badge top-left, hook 2 lines, body, handle bottom-left, wordmark bottom-right | none (hook "YOUR FEED LOOKS LIKE SIX AGENCIES." 6 words, 2 lines; `padding-top .25em`) | no face (type-only, black base) | hook 120 · body 36 · label 24 · handle 24 · wordmark 38 (< 1/3 of hook) | bottom-left, text-3 | lime (key words "SIX AGENCIES." + wordmark) + orange (POINT OF VIEW badge, black text) = 2; exactly one orange element | PASS |
| `li-post-black-guides.png` | 1200×627 | red dashed 40 px box drawn | all elements inside, nothing touches the box (48 > 40) | — | — | — | — | — | PASS |

Not re-rendered this round (timestamps older than QC2-v1): feed-portrait-hook, story-reel-type, carousel-case, li-post-hire and their -guides twins, look-sheet, directions — graded PASS in QC2-v1 §2, unchanged.

## 4. Block list
None.

## 5. Notes (no block)

| # | What | Where | Who |
|---|---|---|---|
| N1 | Sample body copy on both LinkedIn files runs 11 words on one line ("One voice, one idea a week. That is the whole strategy." / "Paid social lead. Send three posts you wish you had made.") while each file's own HOW TO EDIT says "max 6 words per line" and PLATFORM-SIZES gives 6 for 1200×627. Legible at 36 px and inside the safe box, so not a block, but the sample should obey its own rule (wrap with `max-width` ≈ 620 px or a `<br>`) so the member copies a 2-line body, not a 1-line one | `templates/li-post-black.html` `.body` (max-width 980) · `templates/li-post-hire.html` `.body` (max-width 980) | Builder, next revision or v1.1 |
| N2 | Carried from QC2-v1, still open and still optional: N1 icon prompt placement (Writer) · N2 directions.md "bottom-left or bottom-right" pointer (Director) · N6 `#888` backdrop comment on the three older templates (Builder; done on the new file only) | see `qc/QC2-v1.md` §6 | optional |

## 6. Commands run by QC
`python3 -I tools/contrast_check.py <scratch tokens> --css <scratch css>` + `diff` · `cat` / `sed -n` / `grep -nE` on the 8 changed files · `find . -type f -newer qc/QC2-v1.md` · `file` on the 2 new PNGs · Read tool on `preview/li-post-black.png` and `preview/li-post-black-guides.png`. Nothing in the brand folder was edited except this file. No `rm` used.
