# QC2 — gate2 delivery · ลมเบา โยคะ (lom-bao-yoga) · tokens v1.0 · 2026-10-31 · brand-qc

**Verdict: FAIL — 4 blocks (1 Builder · 2 Lead · 1 Director), all small; no re-render needed except story-reel.** Templates render correctly through Chrome with the real fonts, every PNG was opened and zoomed, contrast 32/32, no leaks, no secrets. The most important block is the story-reel frame carrying two honey accent spots against the brand's own "one accent per frame" rule.

Member language th · M1 "ใช่ค่ะ เพิ่มว่าออนไลน์มีคลาสเช้า 6:30 ด้วย" · M2 "ชอบ A ที่สุดค่ะ อุ่นดี แต่ Reel ขอเป็นแบบมืดของ C นะ ฟอนต์ใช้ของ A" · M3 "ชอบมากค่ะ ไปต่อเลย · น้ำผึ้งโอเค · โลโก้ยังไม่เอา". Every number below was run by QC.

## 1. OUTPUT-CHECKLIST §A–§H

| § | Item | Result | Evidence |
|---|---|---|---|
| A | brand-brief.md Thai · ≤ 25 lines · member "yes" quoted | PASS | 24 lines · quote M1 in md + json `confirmed.quote` |
| A | brand-brief.json validates against schema | PASS | stdlib validator (QC1) VALID; file unchanged since (mtime 16:2x, 3938 B) |
| A | Every skipped question has one labelled assumption | PASS / block #3 | 3 assumptions (B5 · C4 · price) in md + json. **But** price: md line 22 "กลาง-สูง", json `assumptions[2].assumed: "mid"` + `price_level: "mid"` — the two brief files contradict → block #3 |
| B | 2–3 directions on ≥ 2 axes · fields complete · pick in member's words · no real-brand reuse | PASS | QC1 §2 rows 6a–6c; leak grep re-run on the whole folder incl. new files: 0 hits |
| C | Roles table complete (11 roles) | PASS | design-system §3 light + dark tables; tokens roles 14 keys |
| C | Contrast pairs table with measured ratios | PASS | 32 pairs in §3 = tool output |
| C | Body ≥ 4.5 · display ≥ 3 or override recorded | PASS | 32/32, no override. Extra template pairs QC computed: honey on dark secondary (caption "50 นาที" 36 px) 5.25 · text-2 body 44 px on bg 5.97 · primary em 88 px on bg 4.79 · accent em 120 px on bg 4.23 · cream logo on photo top 9.17 |
| C | contrast_check.py run | PASS | `32/32 pass` (re-run at gate2) |
| C | ≤ 3 saturated per frame rule stated · dark variant present | PASS | `max_saturated_per_frame: 2`; dark set used by story-reel |
| D | ≤ 2 families · weights · licence · script coverage | PASS | Athiti 500/600 + Noto Sans Thai 400/500 · OFL · thai + latin |
| D | Size scale per canvas · line-height · letter-spacing | PASS | social-1080 / thumb-1280 / doc-pt; heading 1.4 · body 1.5 (fixed in QC1-v2) |
| D | Thai rules: lh ≥ 1.4 · no letter-spacing · top pad ≥ 0.25 em · Chrome note | PASS | tokens `script_rules.thai`; every template text box has `padding-top: 0.25em`, `letter-spacing: 0`, lh 1.4/1.5 |
| E | Base unit · steps · radius · shadow/border | PASS | §5: 8 px · 8 steps · sm/md/lg/pill · shadow + 3 borders |
| E | Safe area + margin + grid per format | PASS | §5 table: feed-portrait · story-reel · yt-thumbnail = PLATFORM-SIZES |
| E | ≥ 8 components | PASS | §6: 10 rows with size · role · radius · padding |
| E | Image style · scrim · avoid · AI-label rule | PASS | §7 + tokens `image.*` · label text in `image.ai_label`; size/position (28 px · text-3 · bottom-right) only in §7 → note (c) |
| E | Motion: pace · easing words + bezier · durations · text unit · transitions · sting · captions | PASS | §8 + tokens `motion` (slow · cubic-bezier(0.33,0,0.2,1) · 400/260 · word · 3 allowed + 5 banned · 1200 ms) |
| E | Voice on screen | PASS | §9 + tokens `voice` |
| F | Logo: type · never-looks-like · clear space · min sizes · mono · backgrounds | PASS | §2 table; `logo.files: []` · `draft_ai_generated: false`; member M3 "โลโก้ยังไม่เอา" → no SVG, correctly |
| G | One editable HTML per chosen format at exact px · tokens as CSS vars on top | PASS | `templates/feed-portrait-class.html` 1080×1350 · `story-reel-tip.html` 1080×1920 (`data-theme="dark"`) · `yt-thumbnail.html` 1280×720; every 6-digit hex in the three files is a tokens.json value (QC script: "not-in-tokens: none"); only `#888` as page bg outside the frame |
| G | `data-edit` on every editable element · HOW TO EDIT in Thai | PASS | data-edit 9 / 8 / 7 (text 5/4/3 · image 2 · logo 2 per file); Thai "วิธีแก้ไข" block at top of each. No `{{…}}` left — correct: the skeleton's `{{…}}` are build-time fills and the member edits words between `data-edit` tags |
| G | `?guides=1` toggle · text sizes meet PLATFORM-SIZES | PASS | script toggles `show-guides` on `?guides=1`; sizes: feed hook 88 · body 44 · label/handle 30 · CTA 36 · logo 40; reel hook 88 · caption 36 · label 30 · handle 36; thumb headline 120 (3 words) · label 40 · place 40 |
| G | Rendered to PNG through Chrome · PNG looked at | PASS | `render-previews.py` = headless Chrome per file, `--virtual-time-budget=20000`, temp copy with `class="show-guides"`; 6 template PNGs + look-sheet + directions all opened by QC (table §2) |
| H | quick-start.md: 5 colours · 2 fonts · 3 do/3 don't · 5 steps · file map · 10-line checklist | PASS | all present; 10 checklist lines counted; names the 3 real template files (exist) |
| H | prompt-kit.md: context block · 6–10 prompts TH + EN · negative list · AI-label rule | PASS | context TH+EN · 9 prompts (1–9) each TH + EN · negative list · label rule quoting `image.ai_label` |
| H | ASSUMPTIONS.md short, with open questions | PASS | Lead/Director/Writer tables + 5 open questions (≤ 5) |
| H | CHANGELOG version line = tokens.meta.version | PASS | last line `v1.0` = `"version": "1.0"` |
| H | Final chat message (tree · table · assumptions · revision offer) | N/A | Lead's step after this gate |
| H | Nothing posted/uploaded/scheduled · no secrets · no file claimed that is not written | PASS | secrets grep: only the word "token" in template comments; every file named in quick-start file map exists |
| — | tokens.css matches tokens.json | PASS | re-emitted via `contrast_check.py --write --css` to scratch, `diff` identical |
| — | Language: brief · design-system · quick-start · prompt-kit TH half · HOW TO EDIT all Thai; EN only in prompt-kit EN half | PASS (note) | CHANGELOG line is mostly English ("first system · direction … formats …") — housekeeping file, note only |
| — | Leak grep `ref-brand|nomad|flare|#f5620a|#1e89da|#42cfff` whole folder | PASS | 0 hits |
| — | must_avoid words (รักษา · หายขาด) as content in templates | PASS | none outside the HOW TO EDIT prohibition line |

## 2. Per-PNG table (all opened with Read; crops zoomed on stacked-mark words)

| PNG | Size | Rendered after HTML | Safe box (PLATFORM-SIZES) | Tone marks | Text on photo/face | Min sizes | must_include | Saturated / accent | Result |
|---|---|---|---|---|---|---|---|---|---|
| `feed-portrait-class.png` | 1080×1350 | 16:45:23 > html 16:45:09 | 60/60/60/60: logo, photo, pill, hook, body, LINE bar all inside the red box (guides twin); hook + body + pill inside the blue 1080×1080 crop; wordmark row and LINE/CTA bar outside the crop by design (centre still self-explaining) | เริ่ม · ที่ · ได้ intact (crop 900×360) | none — text below the photo block, photo is a token-gradient placeholder | hook 88 · body 44 (text-2, 5.97) · pill 30 · handle 30 · CTA 36 ≥ mins | "LINE @lombao-yoga · อารีย์" bottom-left + อารีย์ in body | sage + terracotta = 2; accent = terracotta pill only | PASS |
| `feed-portrait-class-guides.png` | 1080×1350 | 16:45:24 | red box at 60 px, blue 1:1 box at 135 px visible; no text crosses red | same | — | — | — | — | PASS |
| `story-reel-tip.png` | 1080×1920 | 16:45:25 > html 16:45:22 | 220/420/60/120: logo top at ≈ 240, LINE line bottom at ≈ 1490 (< 1500), caption right edge ≈ 870 (< 960) — all inside | นั่ง · นี้ · ขึ้น · ครั้ง intact (crop 900×460) | text sits in the lower 45 % on the scrim; upper 55 % left empty for the member's photo (face area) by design | hook 88 · caption 36 (≥ 32) · label 30 · handle 36 | "LINE @lombao-yoga · อารีย์" | sage-light + honey = 2; **accent used twice: "ลองท่านี้" (hook em) and "50 นาที" (caption b)** | **FAIL → block #1** |
| `story-reel-tip-guides.png` | 1080×1920 | 16:45:26 | red box 220/420/60/120 visible; all text inside | same | — | — | — | — | PASS (apart from #1) |
| `yt-thumbnail.png` | 1280×720 | 16:45:27 > html 16:45:09 | 40/120/40/40: label, headline, logo row inside; sage top bar is decoration at y 0–16 (no text) | เช้า · ที intact (crop 820×420) | photo column is the left 440 px; text starts at 464 px — no overlap | headline 120 (3 words ≤ 4) · label 40 · place 40 ≥ 36 | อารีย์ present; **"LINE @lombao-yoga" absent** (Lead briefed อารีย์-only, not labelled anywhere) | sage + terracotta = 2; accent = "10 นาที" only | PASS on render · **block #2 on must_include labelling** |
| `yt-thumbnail-guides.png` | 1280×720 | 16:45:28 | red box visible; all text inside | same | — | — | — | — | PASS |
| `look-sheet.png` | 1080×1350 | 16:38:42 (QC1-v2 render) | n/a (approval sheet) | เริ่ม · ที่ · ตื่น intact (QC1-v2 crops) | none | hook 88 · body 40 (look sheet, not a template) | both present | 2 saturated; one accent per card | PASS |
| `directions.png` | 1080×2560 | 16:24:53 | n/a | readable in all 3 panels | none | n/a | n/a | n/a | PASS |

Fonts: Athiti headlines and Noto Sans Thai body are visibly the real families in all six template PNGs (loaded from Google Fonts during render).

## 3. Writer's five inconsistencies — classification

| | Item | Class | Owner | Why |
|---|---|---|---|---|
| (a) | brand-brief.md "กลาง-สูง" vs brand-brief.json `price_level: "mid"` (+ ASSUMPTIONS "mid") | **block #3** | Lead | The confirmed brief (what the member said "ใช่ค่ะ" to) and its JSON twin contradict each other in a delivered file. One line to fix: pick one value, make md · json · ASSUMPTIONS agree, keep open question 5 if the Lead wants the member to settle it |
| (b) | design-system.md header "รอสมาชิกดู look sheet ที่เกต M3" though M3 passed | **block #4** | Director | False status in the member-facing document; replace with the M3 quote ("ชอบมากค่ะ ไปต่อเลย") and status "Draft · ผ่าน M3" |
| (c) | AI-label 28 px / text-3 / bottom-right lives only in design-system §7 | note | Director (optional) | tokens.schema has no field for it; §7 is a legitimate home. Optional: add `image.ai_label_style` so prompt-kit/quick-start can cite tokens |
| (d) | directions.md §A still lists A's own dark bg `#2E3630` | note | — | directions.md is the record of what was offered; the "สมาชิกเลือก" section already states the dark set comes from C and points to tokens. Do not rewrite history; optionally add "(ไม่ได้ใช้ — ชุดมืดใช้ของ C)" after that line |
| (e) | `type.letter_spacing.label` Thai prose in value | note | Director (optional) | already noted in QC1-v2; not emitted to tokens.css; templates use `letter-spacing: 0` |

Builder's by-design notes: feed-portrait wordmark row + LINE/CTA bar outside the central 1:1 crop with the message block inside — PASS (PLATFORM-SIZES only requires the centre to be self-explaining). Reel upper 55 % empty for the member's photo — PASS; text region is on the scrim at the bottom, so a face in the upper area is never covered.

## 4. Block list

| # | What | Where | Who fixes |
|---|---|---|---|
| 1 | **Two accent spots in one frame.** The story-reel template colours both the hook word "ลองท่านี้" (`.hook em`) and the caption number "50 นาที" (`.caption b`) in honey `#D9B37C`. The system says one accent spot per frame (design-system §1 rule 5 and §3 "จุดเดียวต่อเฟรม", tokens `roles_use.accent`, quick-start checklist line 3). Fix: make `.caption b` `color: var(--color-text-1)` (or drop the em on the hook), re-run `render-previews.py story-reel-tip`, re-check the two PNGs | `templates/story-reel-tip.html` line `.caption b { … color: var(--color-accent) }` · `preview/story-reel-tip.png` · `preview/story-reel-tip-guides.png` | Builder |
| 2 | **Thumbnail drops "LINE @lombao-yoga" without a labelled exception.** Brief `rules.must_include` = ["LINE @lombao-yoga", "อารีย์"] "ต้องมีทุกโพสต์"; design-system §6 and §9 say the LINE line is on every post. The Lead briefed the thumbnail with อารีย์ only (sensible at 160 px display), but no file records that exception. Fix (either): Lead adds one assumption line in ASSUMPTIONS.md + an exception note in design-system §9 ("thumbnail: อารีย์ only, handle goes in the video/description"), or Builder adds the handle to `.place` ("โยคะ · อารีย์ · LINE @lombao-yoga", 40 px fits inside the safe box) and re-renders | `ASSUMPTIONS.md` · `design-system.md §9` · (or) `templates/yt-thumbnail.html` `.place` | Lead (decide + label) — Builder only if the handle is added |
| 3 | **Brief files contradict on price.** `brand-brief.md` line 22 "ระดับราคา (E): กลาง-สูง" vs `brand-brief.json` `business.price_level: "mid"` and `assumptions[2].assumed: "mid"`; ASSUMPTIONS.md Lead table says "กลาง (mid)". Make the three agree (open question 5 can stay as the member's chance to change it) | `brand-brief.md` line 22 · `brand-brief.json` business.price_level + assumptions[2] · `ASSUMPTIONS.md` Lead row 3 | Lead |
| 4 | **Stale status line.** `design-system.md` line 3 still says "สถานะ: Draft (รอสมาชิกดู look sheet ที่เกต M3)" after M3 passed with "ชอบมากค่ะ ไปต่อเลย". Replace with the M3 quote | `design-system.md` line 3 | Director |

## 5. Notes (no block)
- CHANGELOG v1.0 line is mostly English; the member reads this folder in Thai. Writer may translate the descriptive part when the next line is added.
- quick-start file map omits `render-previews.py`, `PIPELINE.md`, `directions.html`, `qc/` — harmless; the Lead's final tree should list them.
- Templates load fonts from Google Fonts; an offline export falls back to the system Thai font. `render-previews.py` waits 20 s virtual time, which worked here. quick-start step 5 already warns to wait for fonts.
- Light-set templates use `#A3B59F` (dark:primary) inside the placeholder photo gradient — it is a token value and disappears when the member sets `--photo` to a real image.

## 6. After the fix round
Re-check needed: story-reel PNG pair (block #1), the three edited text files (#2–#4), contrast table, `tokens.css` diff if tokens change (it should not). Write `QC2-v2.md`.
