# QC2 — gate2 delivery · Halbrook AI · v1.0 · re-check N=2 · 2026-10-31 · brand-qc

**Verdict: PASS — 0 blocks.** All three QC2-v1 blocks are fixed and verified by QC on the files (not from handoff). No template or preview PNG was re-rendered (templates 20:12:44, previews 20:12:49–59, fixes 20:20:04–13); no visual value changed, so the per-PNG table in `qc/QC2-v1.md` stands. Untouched §A–§H items carry over from QC2-v1.

## 1 · Re-verified items (fix round 1)

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | `max_saturated_per_frame` = 2 with primary + accent note | PASS | `tokens.json:259-260` `"max_saturated_per_frame": 2`, `"max_saturated_note": "primary (ink blue, buttons only) + accent (one vermilion marker)"` · design-system §3 Rules "`max_saturated_per_frame` = 2: primary (ink blue, buttons only) + accent (one vermilion marker)" · §6 Button row "it may share the frame with the one vermilion marker (2 saturated colours max)" · `preview/web-og.png` (dot + blue button) now complies |
| 2 | prompt-kit §0 EN + JA say max 2 | PASS | line 12 "Max 2 saturated colours: the ink-blue button and one vermilion marker." · line 24 "彩度の高い色は 2 色まで：濃紺インクのボタンと朱のマーカー 1 つ。" |
| 3 | `type.scale` has `button` 32 / 26 | PASS | `social-1080.button: 32` · `li-1200.button: 26` · design-system §6 "Plex Sans 500 · `button` 32 / 26" |
| 4 | tokens.css carries both sizes; re-emit = file | PASS | `--size-social-1080-button: 32px` (line 30) · `--size-li-1200-button: 26px` (line 38) · re-emitted from a scratch copy with `--css` → diff empty (CSS IDENTICAL) |
| 5 | `templates/web-og.html` `--size-button: 26px` matches the token | PASS | line 48 `--size-button: 26px` = `li-1200.button` 26; template untouched (20:12:44), so `preview/web-og.png` is still valid |
| 6 | `line_height.caption` 1.4 | PASS | tokens `line_height: {heading 1.15, body 1.5, number 1.0, cjk_min 1.5, caption 1.4}` · §6 Caption bar "lh 1.4" now has a source |
| 7 | "print 12 mm" gone from §2 | PASS | §2 Minimum size row ends "yt-thumbnail 180 px (no print use — brief)"; `grep "12 mm"` → 0 |
| 8 | quick-start file map names both logo SVGs | PASS | lines 51–52: `logo/draft-wordmark.svg` (ink) · `logo/draft-wordmark-dark.svg` (paper, "both are outlined paths: no font needed") |
| 9 | quick-start `data-theme` on `<html>` | PASS | line 33 "set `data-theme="dark"` on the `<html>` tag" — now matches the template's HOW TO EDIT |
| 10 | CHANGELOG v1.0 records both SVGs + outlined-path fix | PASS | names `logo/draft-wordmark.svg` (ink) and `logo/draft-wordmark-dark.svg` (paper); item "(3) both wordmark SVGs converted from live text to outlined IBM Plex Sans paths … templates switched to `<img data-edit="logo">`"; `tokens.meta.version` = 1.0 stated |
| 11 | Contrast | PASS | `tools/contrast_check.py tokens.json` → 27/27 pass |
| 12 | Version | PASS | `meta.version` "1.0" = CHANGELOG v1.0; `meta.updated` 2026-10-31 |
| 13 | Gradient still absent | PASS | `grep -c linear-gradient` → 0 in tokens.json, tokens.css, design-system.md |

## 2 · Block list

(none)

## 3 · Notes carried from QC2-v1 §5 (optional, not blocks)

- Thumbnail wordmark baseline sits exactly on the bottom safe line (inside the box; 24 px padding on `.bar` would lift it) — Builder, optional, 2 PNGs.
- `look-sheet.html/.png` still use the live-text wordmark (same letterforms); optional swap to the SVG.
- Preview PNGs show `{{…}}` braces by design — worth one line at M4.
- `web-og.png` headline widow "out." — cosmetic; HOW TO EDIT already covers it.
- Writer's optional record line for font_feel "humanist" → M2 pick A was not added to ASSUMPTIONS.md; harmless.

Gate2 clear for M4 delivery.
