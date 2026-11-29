# QC1 — gate1 foundation · Halbrook AI · v1.0 · re-check N=2 · 2026-10-31 · brand-qc

**Verdict: PASS — 0 blocks.** Both QC1-v1 blocks are fixed and verified by QC on the files themselves (not from the Director's handoff). Untouched items carry over from `qc/QC1-v1.md` (schema · roles · safe areas · fonts · traceability · leak grep · directions · logo draft label).

## 1 · Re-verified items (Director fix round 1)

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | `linear-gradient` = 0 in tokens.json / tokens.css / design-system.md | PASS | `grep -c linear-gradient` → 0 · 0 · 0 (look-sheet.html also 0) |
| 2 | Scrim is a solid band | PASS | `color.roles.scrim` · `color.dark.scrim` · `image.scrim` all `rgba(22,27,38,0.72)` (solid) · new `image.scrim_rule`: "solid translucent ink band behind the text block only (no fade, no gradient), full width, 1 px paper rule on its top edge, 32 px padding; or a solid surface band on light" · `roles_use.scrim` "never a gradient fade" |
| 3 | Avoid rule consistent with the scrim | PASS | `image.avoid[0]` "purple-to-blue or any colour gradient (the photo scrim is a solid band, not a fade)" · design-system §3 Rules "no gradients anywhere — including the photo scrim, which is a solid translucent ink band, not a fade" · §7 same wording · pair row renamed "paper text on solid ink band over a photo", 6.22:1 |
| 4 | Footnote / handle size 28 on 1080, 24 on 1200 | PASS | `type.scale.social-1080.footnote: 28` · `type.scale.li-1200.footnote: 24` · `roles_use.text-3` "28 px on 1080, 24 px on 1200, never smaller" · design-system §4 table row "footnote / handle line · 28 · 24" · §6 "Handle / hashtag line · Plex Mono 400 · 28 / 24 (never smaller)" — meets PLATFORM-SIZES label minimums (28 @1080, 24 @1200) |
| 5 | `preview/look-sheet.png` re-rendered, newer than the HTML | PASS | look-sheet.html 18:00:18 → look-sheet.png 18:00:19; tokens.json/css 18:00:05, design-system.md 17:59:56 (all before the render) · 1080×1350 |
| 6 | Look sheet opened: one vermilion marker on the light frame | PASS | Light FIG. 1 card: FLAGGED dot removed, "0.6 %" now ink, headline "out." now ink; the only vermilion element in the light frame is the LEDGERLINE badge (the frame's one marker). Dark YouTube frame keeps "fails" in dark accent — a separate frame. Swatch strip shows vermilion as a swatch, not a marker |
| 7 | Look sheet: nothing clipped, JP line in a real JP font, draft label | PASS | 書類を、確認済みのデータに。 and 失敗する場所 render in Noto Sans JP gothic, full width, no tofu · header "DESIGN SYSTEM V1.0 · RULED INK · DRAFT" · footer "one marker per frame · v1.0" · all swatch hex + roles legible |
| 8 | Contrast | PASS | `tools/contrast_check.py tokens.json` → 27/27 pass, exit 0; `tokens.css` re-emitted from a scratch copy = identical |
| 9 | `meta.version` | PASS | `"1.0"`, status Draft, updated 2026-10-31 |

## 2 · Block list

(none)

## 3 · Notes (not blocks — carry to gate2)

- Look-sheet `.badge` is 22 px (`look-sheet.html:31`); on a specimen sheet this is readable, but **templates must set badges/labels at ≥ 28 px on 1080 and ≥ 24 px on 1200** per tokens `label` scale — gate2 will measure this on every PNG. Builder.
- design-system §10 changelog still has only the v1.0 line; the gradient/footnote fix is not listed. Version stays 1.0 (pre-M3), fine — Writer should record "v1.0 · QC1 fixes: solid scrim, footnote 28/24" in `CHANGELOG.md` at gate2.
- Carry-over notes from QC1-v1: x-post 1200×630 vs PLATFORM-SIZES 1600×900 (labelled assumption #7 — confirm with member at M3); `max_saturated_per_frame: 1` while the look-sheet card shows a blue button next to the vermilion badge (primary is dark, value 0.31 — reads as ink, acceptable).
