# QC2 — gate2 delivery re-check · ลมเบา โยคะ (lom-bao-yoga) · tokens v1.0 · QC round 2 · 2026-10-31 · brand-qc

**Verdict: PASS — 0 blocks.** All four QC2-v1 blocks are fixed; nothing new introduced. The folder is cleared for delivery (M4), with the thumbnail exception and open questions 1–5 to be put to the member by the Lead.

Scope: only what fix round 1 touched, plus the contrast table, the version line and the re-rendered story-reel PNG pair. Everything else stands as PASS from `QC2-v1.md` §1–§2.

## Re-check table

| # | QC2-v1 block | Result | Evidence (run by QC) |
|---|---|---|---|
| 1 | Story-reel two accent spots | PASS | `templates/story-reel-tip.html` line 86: `.caption b { font-weight: 500; color: var(--color-text-1); }`; the only `var(--color-accent)` text use left is `.hook em` (line 81). html 16:51:48 → `story-reel-tip.png` 16:51:49, `-guides` 16:51:50 (both 1080×1920, rendered after the edit). Both opened: "50 นาที" now cream text-1, honey only on "ลองท่านี้" → one accent spot; saturated = sage-light + honey = 2. Zoomed crop (900×460): นั่ง · นี้ · ขึ้น · ครั้ง tone marks intact; label, hook, caption, LINE line inside the 220/420/60/120 box (guides twin) |
| 2 | Thumbnail drops "LINE @lombao-yoga" without a labelled exception | PASS | `design-system.md` §9 (line 153): "ข้อยกเว้นเดียว: thumbnail YouTube ไม่ใส่ 'LINE @lombao-yoga' (อ่านไม่ออกที่ ~160 px · LINE ไปอยู่ในคำอธิบายคลิปและคอมเมนต์ปักหมุด · 'อารีย์' ยังต้องมี)". `ASSUMPTIONS.md` Lead table row 4 records the same with status "Lead ตัดสิน (QC2 #2) · ต้องถามสมาชิกตอน M4". Thumbnail PNG unchanged (16:45:27) and still carries อารีย์ |
| 3 | Brief files contradict on price | PASS | `brand-brief.md` line 22: "ระดับราคา (E): กลาง (`mid` — พรีเมียมในความรู้สึก ไม่ใช่ราคา)"; `brand-brief.json` `business.price_level: "mid"` + `assumptions[2].assumed: "mid"` (file unchanged, still VALID against the schema); `ASSUMPTIONS.md` row 3 "กลาง (`mid`)" with the fix noted; open question 5 reworded to "กลาง". grep "กลาง-สูง" across md/json: 0 hits |
| 4 | Stale status line | PASS | `design-system.md` line 3: "สถานะ: Confirmed by member (look sheet) — M3 2026-10-31 สมาชิกตอบ 'ชอบมากค่ะ ไปต่อเลย · น้ำผึ้งโอเค · โลโก้ยังไม่เอา'"; "รอสมาชิกดู look sheet" 0 hits |
| 5 | Contrast table | PASS | `contrast_check.py tokens.json` → 32/32 pass; tokens.json untouched (16:38:19) |
| 6 | Version | PASS | `tokens.meta.version` 1.0 = CHANGELOG last line `v1.0`; `tokens.css` re-emitted to scratch and diffed: identical |
| 7 | No leak / secret in the five touched files | PASS | grep `ref-brand|nomad|flare|#f5620a|#1e89da|#42cfff|api[_-]?key|password` on design-system.md · ASSUMPTIONS.md · brand-brief.md · brand-brief.json · story-reel-tip.html: 0 hits |

## Block list
(none)

## Notes (no block — for the Lead at M4)
- `design-system.md` line 3 now says "Confirmed by member (look sheet)" while `tokens.json › meta.status` is still `Draft`. Both are true today (look sheet approved, full system not yet); flip `meta.status` to "Confirmed by member" and add the M4 quote to both when the member accepts the delivery.
- `design-system.md` §6 LINE-line row (line 137) still reads "ทุกโพสต์ต้องมี" without pointing at the §9 exception; one cross-reference "(ยกเว้น thumbnail — ดู §9)" would keep the two sections in step. Optional.
- Still open from QC2-v1 notes: CHANGELOG line mostly English; quick-start file map omits `render-previews.py` / `PIPELINE.md` / `directions.html` / `qc/`; `type.letter_spacing.label` prose; optional `image.ai_label_style` in tokens.
- Questions for the member at delivery: ASSUMPTIONS.md open questions 1–5 plus the thumbnail LINE exception (row 4). QC does not talk to the member.
