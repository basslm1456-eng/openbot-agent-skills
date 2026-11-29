# QC1 — gate1 foundation · ลมเบา โยคะ (lom-bao-yoga) · v1.0 · 2026-10-31 · brand-qc

**Verdict: FAIL — 2 blocks (both Director, both small)** · everything else passes. Foundation is sound; fix the two items, re-run QC1 on the touched parts, then show the look sheet at M3.

Inputs checked against: member brief quote (M1) "ใช่ค่ะ เพิ่มว่าออนไลน์มีคลาสเช้า 6:30 ด้วย" · pick (M2) "ชอบ A ที่สุดค่ะ อุ่นดี แต่ Reel ขอเป็นแบบมืดของ C นะ ฟอนต์ใช้ของ A" · member language th.
Every number below was run by QC (contrast tool, stdlib schema validator, independent WCAG recompute, PNG opened and zoomed).

## 1. Contrast — `python3 tools/contrast_check.py output/tokens.json`

| use | fg | bg | ratio | min | result |
|---|---|---|---|---|---|
| เนื้อหาบนพื้นครีม | text-1 | bg | 11.07 | 4.5 | PASS |
| ตัวรอง / ชื่อท่าอังกฤษ / บรรทัด LINE บนครีม | text-2 | bg | 5.97 | 4.5 | PASS |
| ป้ายเล็ก วันที่ บนครีม | text-3 | bg | 4.79 | 4.5 | PASS |
| เนื้อหาบนการ์ดขาวนวล | text-1 | surface | 11.85 | 4.5 | PASS |
| ตัวบนการ์ดทราย / แถบแคปชัน | text-1 | secondary | 8.91 | 4.5 | PASS |
| บรรทัด LINE บนแถบแคปชันทราย | text-2 | secondary | 4.81 | 4.5 | PASS |
| ตัวบนปุ่ม LINE / แถบเซจ thumbnail | on-primary | primary | 5.39 | 4.5 | PASS |
| ชื่อแบรนด์ / บรรทัด LINE สีเซจ (ตัวเล็ก) | primary | bg | 4.79 | 4.5 | PASS |
| หัวข้อเซจบนการ์ดทราย (display) | primary | secondary | 3.86 | 3 | PASS |
| ดินเผาเป็นตัวใหญ่ / คำเดียว (display) | accent | bg | 4.23 | 3 | PASS |
| ดินเผาเป็นตัวใหญ่บนการ์ดทราย (display) | accent | secondary | 3.41 | 3 | PASS |
| ตัวขาวบนป้ายดินเผา 06:30 | on-accent | accent | 4.76 | 4.5 | PASS |
| ป้าย ว่าง / เปิดรับ | success | bg | 5.47 | 4.5 | PASS |
| ป้าย เหลือ 1 ที่ | warning | bg | 4.76 | 4.5 | PASS |
| ป้าย เต็มแล้ว | danger | bg | 6.20 | 4.5 | PASS |
| ตัวขาวบนรูป + scrim (บนพื้นขาว = แย่สุด) | #FFFFFF | scrim | 5.19 | 4.5 | PASS |
| ชุดมืด: เนื้อหาบนเขียวค่ำ | dark:text-1 | dark:bg | 13.24 | 4.5 | PASS |
| ชุดมืด: ตัวรอง / ชื่อท่าอังกฤษ | dark:text-2 | dark:bg | 9.80 | 4.5 | PASS |
| ชุดมืด: ป้ายเล็ก | dark:text-3 | dark:bg | 6.36 | 4.5 | PASS |
| ชุดมืด: ตัวบนการ์ดเขียวหมอก | dark:text-1 | dark:surface | 10.13 | 4.5 | PASS |
| ชุดมืด: ตัวบนแถบแคปชัน | dark:text-1 | dark:secondary | 8.76 | 4.5 | PASS |
| ชุดมืด: บรรทัด LINE บนแถบแคปชัน | dark:text-2 | dark:secondary | 6.49 | 4.5 | PASS |
| ชุดมืด: ตัวบนปุ่มเซจอ่อน | dark:on-primary | dark:primary | 7.18 | 4.5 | PASS |
| ชุดมืด: ชื่อแบรนด์ / บรรทัด LINE สีเซจอ่อน | dark:primary | dark:bg | 7.18 | 4.5 | PASS |
| ชุดมืด: หัวข้อเซจอ่อนบนการ์ด (display) | dark:primary | dark:surface | 5.49 | 3 | PASS |
| ชุดมืด: น้ำผึ้งเป็นเวลา 06:30 / คำเดียว | dark:accent | dark:bg | 7.94 | 4.5 | PASS |
| ชุดมืด: น้ำผึ้งบนการ์ด (display) | dark:accent | dark:surface | 6.07 | 3 | PASS |
| ชุดมืด: ตัวเข้มบนป้ายน้ำผึ้ง | dark:on-accent | dark:accent | 7.94 | 4.5 | PASS |
| ชุดมืด: ป้าย ว่าง | dark:success | dark:bg | 8.05 | 4.5 | PASS |
| ชุดมืด: ป้าย เหลือ 1 ที่ | dark:warning | dark:bg | 8.96 | 4.5 | PASS |
| ชุดมืด: ป้าย เต็มแล้ว | dark:danger | dark:bg | 6.71 | 4.5 | PASS |
| ชุดมืด: ตัวขาวบนรูป + scrim | #FFFFFF | dark:scrim | 6.20 | 4.5 | PASS |

**32/32 PASS · no override needed.** Independent recompute by QC (WCAG formula, stdlib): text-1/bg 11.07 · primary/bg 4.79 · accent/secondary 3.41 · text-2/secondary 4.81 · on-accent/accent 4.76 · dark text-3/bg 6.36 · white on scrim composited on white (#696E6A) 5.20 — matches the tool.

## 2. Check table

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Contrast tool, no FAIL without override | PASS | table above, 32/32, exit 0 |
| 2a | `tokens.json` required keys per `schema/tokens.schema.json` (stdlib validator) | PASS | meta · color(roles, pairs) · type(families, scale) · space · radius · motion · safe_area all present; patterns/enums valid |
| 2b | 11 roles present | PASS | bg · surface · text-1/2/3 · primary · secondary · accent · success · warning · danger · on-primary (+ on-accent, scrim) |
| 2c | `color.dark` present (story-reel is watched on dark UI) | PASS | 14 keys, same key set as `roles`; `dark_use` names story-reel |
| 2d | `safe_area` covers every format in the brief | PASS | brief formats feed-portrait · story-reel · yt-thumbnail = safe_area keys; values equal PLATFORM-SIZES (60/60/60/60 · 220/420/60/120 · 40/120/40/40) |
| 2e | `meta.version` set | PASS | `"1.0"` · status Draft · updated 2026-10-31 |
| 2f | Size scale meets PLATFORM-SIZES minimums | PASS | social-1080 body 44 ≥ 40 · label 30 ≥ 28 · caption 36 ≥ 32 · thumb headline 120 ≥ 90 · thumb label 40 ≥ 36 |
| 2g | `brand-brief.json` validates against `schema/brand-brief.schema.json` | PASS | stdlib validator: VALID (additionalProperties false respected) |
| 3a | ≤ 2 families + optional mono | PASS | Athiti (500/600) + Noto Sans Thai (400/500); no mono (stated why) |
| 3b | Licence named and open | PASS | both OFL; both listed OFL in `reference/FONT-SOURCES.md` lines 11, 16; "verify on the family page" noted |
| 3c | Scripts cover brief languages (th + en → thai, latin) | PASS | both families `scripts: ["thai","latin"]` |
| 3d | Thai script rules present | PASS (with block #1) | `type.script_rules.thai`: no letter-spacing · top padding ≥ 0.25em · no overflow:hidden · Chrome-only render. **But** `type.line_height.heading = 1.3` is below the 1.4 Thai floor → block #1 |
| 4 | Traceability of 5 strong choices | PASS | see §3 below |
| 5 | Leak grep `ref-brand|nomad|flare|#f5620a|#1e89da|#42cfff` + hex inventory | PASS | grep: 0 matches (exit 1). All 32 distinct hex values in the folder belong to directions A/B/C or the final tokens; `#ECEAE4` / `#5A6B62` are directions.html page chrome only. No real-brand hex, font or name recognised |
| 6a | directions.md: 3 options on ≥ 2 axes | PASS | A light·warm·photo·modern-soft / B light·cool·graphic·classic / C dark·warm·photo+graphic·modern. Set spans 4 axes; A–B differ on 3, B–C on 4, A–C on light/dark + image-use (note: A–C is the thinnest pair) |
| 6b | Each has name · mood · 5 swatches with roles · font pairing + licence · why · best for | PASS | all six fields present for A, B, C in the comparison table |
| 6c | Member's pick recorded in their words | PASS | "## สมาชิกเลือก" quotes M2 verbatim + the build summary (A base, C dark set, A fonts) |
| 7a | `preview/look-sheet.png` opened | PASS | 1080×1350; 5 swatches with hex readable; Athiti headline + Noto Sans Thai body render (web fonts loaded, not fallback); card, badges, LINE button, dark Reel card, logo direction, LINE line all visible; nothing clipped at edges |
| 7b | Tone marks (zoomed crops) | PASS | เริ่ม · ที่อารีย์ · ที่บ้าน · ตื่น all show full stacked marks in the 700×360 and 420×260 crops |
| 7c | One accent per frame / ≤ 3 saturated | PASS | light card: terracotta 06:30 only; dark card: honey 06:30 only; sage + terracotta = 2 saturated |
| 8 | `preview/directions.png` opened | PASS | 1080×2560; three panels A/B/C with swatches + hex, headline sample, LINE pill, badge, card, font line each; readable, nothing clipped |
| 9 | Brief: Thai, ≤ 25 lines, yes-quote, assumptions labelled | PASS | 24 lines; quote "ใช่ค่ะ เพิ่มว่าออนไลน์มีคลาสเช้า 6:30 ด้วย"; 3 assumptions (B5 · C4 · price) in md + json |
| 10 | Secrets / posting | PASS | `grep -riE "api[_-]?key|password|token"` hits only the word "tokens" (file name); nothing posted/uploaded/scheduled |
| 11 | Numbers quoted in docs are correct | FAIL | tokens.json `color.dark_use` and ASSUMPTIONS.md say terracotta `#A8603F` on dark bg `#1B2622` = "2.6:1"; QC measures **3.27:1** → block #2 |

## 3. Traceability (5 strong choices → brief line)

| Choice | Value | Source in brief (`brand-brief.json` / `.md`) | Label |
|---|---|---|---|
| Primary colour | sage `#58705E` (+ bg cream `#F6F1E8`) | `taste.colours_have: ["เขียวเซจ", "ขาวนวล"]` · md "สี: ชอบเขียวเซจ + ขาวนวล" | direct |
| Heading font | Athiti 600 | C4 skipped → assumption `taste.font_feel` "นุ่มคม อ่านง่าย ไม่ใช้ลายมือ (assumption)" labelled in brief; member then chose "ฟอนต์ใช้ของ A" (M2) | assumption → confirmed by pick |
| Mood words (principles §1) | "หายใจออกยาว ๆ" · "ขาวเยอะ ตัวหนังสือน้อย" · "พรีเมียมแต่ไม่แพงจนไม่กล้าเข้า" | `personality.feel_after_2s` · `taste.likes[1].why` · `personality.words[1]` + `never_feel[1]` | direct |
| Image style | phone photos, side window morning light, basic poses, no stock acrobatics | `assets.photos` "รูปสตูดิโอและครู ถ่ายมือถือตอนเช้า แสงเข้าหน้าต่าง" · `taste.dislikes[1]` "รูปสต็อกท่าโยคะผาดโผน" | direct |
| must_include | "LINE @lombao-yoga" · "อารีย์" | `rules.must_include` (same two strings) · md "ต้องมีทุกโพสต์" | direct |
| Accent terracotta `#A8603F` / dark honey `#D9B37C` | not in brief | labelled: directions.md "สมมติฐานในขั้นนี้ #2", ASSUMPTIONS.md rows 2–3, open question 1 | assumption, labelled |
| Status colours, motion numbers, margins 80 px, no emoji | not in brief | ASSUMPTIONS.md rows marked "ยังไม่ได้ถาม" | assumption, labelled |

No unlabelled choice found.

## 4. Block list

| # | What | Where | Who fixes |
|---|---|---|---|
| 1 | Thai heading line-height is 1.3, below the 1.4 floor (OUTPUT-CHECKLIST §D, PLATFORM-SIZES "line-height ≥ 1.4"). The token's own exception ("1.3 only for single-line Athiti without stacked marks") is already broken by the Director's look sheet: `h1` and `.reel .t` use `line-height:1.3` on two-line headlines containing เริ่ม and ตื่น (stacked vowel + tone mark). Marks are not clipped today, but the rule as written pushes a per-headline judgement onto the Builder and templates. Fix: `type.line_height.heading` → 1.4 (drop the exception), update design-system.md §4 + §6 headline row, look-sheet.html `h1` / `.card .t` / `.reel .t`, re-render look-sheet.png | `tokens.json › type.line_height.heading` · `design-system.md §4` · `look-sheet.html` lines h1 / .card .t / .reel .t · `preview/look-sheet.png` | Director |
| 2 | Wrong measured number: "ดินเผาของ A บนพื้นมืดอ่านไม่ออก 2.6:1" — QC measures `#A8603F` on `#1B2622` = **3.27:1** (passes 3:1 display, fails 4.5 body). Keeping honey for the dark set is still justified (fails body), but the quoted ratio and the word "อ่านไม่ออก" must match the measurement; this line will be read by the member at open question 1 | `tokens.json › color.dark_use` · `ASSUMPTIONS.md` Director table row 3 · `design-system.md §3` dark accent row ("อ่านไม่ออก") | Director |

## 5. Notes (not blocks — fix when convenient, or Builder/Writer will hit them at gate2)

- `tokens.css` line `--shadow-none: none (ค่าเริ่มต้น — เงาใช้เฉพาะการ์ดที่ลอยบนรูป);` — the Thai note is inside the CSS value; `var(--shadow-none)` would be invalid. Same pattern in `tokens.json › type.stack.number` (prose inside a font-family stack) and `type.letter_spacing.label`. Keep notes in `roles_use`-style fields, not in values. Will be checked at gate2 §G/tokens.css diff.
- `look-sheet.html` loads fonts from Google Fonts (network). Rendered fine here; if the Builder's templates do the same, an offline render will fall back to system Thai — note for gate2.
- directions.md pair A–C differs clearly on one axis (light/dark) plus image-use; the set as a whole spans 4 axes, so §B passes. Mentioned only so the Lead knows the member's "A + dark of C" mix was the two most similar options.
- `ASSUMPTIONS.md` open questions 1–3 are good and should go to the member with the look sheet at M3 (QC does not talk to the member).

## 6. Not checked at gate1 (gate2 scope)
templates/ · quick-start.md · prompt-kit.md · CHANGELOG.md · per-template PNGs — not present yet, as expected before M3.
