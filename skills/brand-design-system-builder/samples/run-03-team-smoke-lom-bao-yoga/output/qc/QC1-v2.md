# QC1 — gate1 foundation re-check · ลมเบา โยคะ (lom-bao-yoga) · tokens v1.0 · QC round 2 · 2026-10-31 · brand-qc

**Verdict: PASS — 0 blocks.** Both QC1-v1 blocks are fixed; nothing new introduced. Foundation may go to the member (M3 look sheet).

Scope: only the parts the Director's fix round touched, plus the contrast table and the re-rendered PNG (per the gate rule). Everything not listed stands as PASS from `QC1-v1.md`.

## Re-check table

| # | Item (from QC1-v1) | Result | Evidence (run by QC) |
|---|---|---|---|
| 1 | `type.line_height.heading` = 1.4, no Thai exception | PASS | `tokens.json`: `line_height {heading 1.4, body 1.5, thai_min 1.4}` · `script_rules.thai` now "line-height ≥ 1.4 ทุกตัว (หัวข้อ 1.4 · เนื้อหา 1.5)" · grep for `1.3` line-height remnants outside qc/: 0 hits |
| 1b | design-system.md updated | PASS | §4 line 112 "หัวข้อ 1.4 · เนื้อหา 1.5 (ภาษาไทยขั้นต่ำ 1.4 ทุกตัว ไม่มีข้อยกเว้น)" · line 113 "line-height ≥ 1.4 ทุกกล่องข้อความ" · §6 line 128 headline row "line-height 1.4" |
| 1c | look-sheet.html heading boxes at 1.4 | PASS | `.logo` · `h1` · `.card .t` · `.reel .t` · `.reel .num` all `line-height:1.4` (lines 22, 25, 33, 42, 43); html mtime 16:38:41, png 16:38:42 → PNG rendered after the edit |
| 1d | `preview/look-sheet.png` re-rendered, opened, zoomed | PASS | 1080×1350 · Athiti/Noto Sans Thai loaded (not fallback) · crops 720×380 (h1 + body) and 420×300 (reel card): เริ่ม · ที่อารีย์ · ที่บ้าน · ตื่น show full stacked vowel + tone marks, no clipping · headline now sits lower (2 lines at 1.4) and the layout still fits: footer + "LINE @lombao-yoga · อารีย์" fully visible above the bottom edge, nothing cut · one accent per frame unchanged |
| 2 | Clay-on-dark figure corrected to 3.27:1 everywhere outside qc/ | PASS | `grep -rn "2\.6"` outside qc/: 0 hits · "3.27" present in `tokens.json › color.dark_use`, `ASSUMPTIONS.md` row 3, `design-system.md` §3 dark accent row · wording now "ผ่านเฉพาะตัวใหญ่ (≥ 3) ไม่ผ่านเกณฑ์ตัวเนื้อหา (4.5) จึงใช้น้ำผึ้ง 7.94:1" — matches QC's own measurement (3.27 · 7.94) · "อ่านไม่ออก" removed (0 hits) |
| 3 | `tokens.css` has no Thai prose in CSS values | PASS | grep for Thai code points in `tokens.css`: 0 hits · `--shadow-none: none` · `type.stack.number` cleaned to `"Noto Sans Thai", system-ui, sans-serif` |
| 3b | `tokens.css` matches `tokens.json` | PASS | re-emitted via `contrast_check.py --write --css` to a scratch path and `diff`ed: identical |
| 4 | Contrast tool | PASS | `python3 tools/contrast_check.py tokens.json` → **32/32 pass**, no override; values unchanged from QC1-v1 table |
| 5 | `meta.version` still 1.0 | PASS | `"version": "1.0"`, updated 2026-10-31, status Draft (pre-M3 fixes do not bump the version) |
| 6 | No new leak / secret introduced by the edit | PASS | files touched: tokens.json · tokens.css · design-system.md · ASSUMPTIONS.md · look-sheet.html · preview/look-sheet.png; leak grep (`ref-brand|nomad|flare|#f5620a|#1e89da|#42cfff`) still 0 hits across the folder |

## Block list
(none)

## Notes (not blocks)
- `tokens.json › type.letter_spacing.label` still reads `"0.06em (ละตินตัวพิมพ์ใหญ่เท่านั้น เช่น LINE)"` — prose inside a value. It is not emitted to tokens.css, so gate1 is unaffected; the Builder should read the number only. Clean when convenient (move the note to `script_rules.latin`).
- `look-sheet.html` loads fonts from Google Fonts over the network (rendered correctly here). If templates do the same, an offline render falls back to system Thai — gate2 will check each template PNG.
- Open questions 1–3 in `ASSUMPTIONS.md` (dark accent honey vs lighter clay · draft SVG logo or not · booking status badges used or not) are ready for the Lead to ask alongside the look sheet at M3.
