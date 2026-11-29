# NOTES — sample run 01 · เตี๋ยวเรือลุงต้อม (fictional) · 2026-10-31

**What this run proves:** a Thai-only, non-designer member (a 50-something noodle-shop owner's daughter posting from a phone) gets a light, warm, photo-led, hand-painted-sign look with a dark TikTok variant — the opposite end of the range from sample 02. Member skipped 4 questions (B2 · B5 · C4 · D2) and the assumptions mechanism carried them, labelled, into the brief and ASSUMPTIONS.md; the member confirmed one assumption and added a shop line. Three directions differed on ≥ 2 axes; the member mixed 1 × 2. One Stage 8 revision (accent yellow → chili-oil orange) bumped v1.0 → v1.1, re-ran contrast (18/18 PASS) and touched every dependent file. All text is Thai; fonts Mitr · Sarabun · Sriracha (OFL); no real brand, chain, café, person or account referenced.

**Rendered previews** (headless Chrome, looked at by eye, fixed twice: a 3-line hook and an overflowing feed bar were shortened, never shrunk): `output/preview/story-reel-tip.png` 1080×1920 · `feed-square-menu.png` 1080×1080 · `cover-fb.png` 1640×624.

## OUTPUT-CHECKLIST result
| § | Result | Note |
|---|---|---|
| A Brief | PASS | brief.md ≤ 25 lines · brand-brief.json passes required-key check against the schema (jsonschema module absent, stdlib check used) · 5 assumptions listed |
| B Directions | PASS | 3 directions · axes differ · pick recorded in the member's words · no real-brand values |
| C Colour | PASS | roles complete · 18 pairs measured by `tools/contrast_check.py` · all ≥ min · dark set present |
| D Typography | PASS | 2 families + 1 accent face · OFL · Thai rules (lh ≥ 1.4, no tracking, 0.25 em top padding, Chrome only) |
| E Layout / components / image / motion / voice | PASS | 10 components · safe areas for 3 formats · scrim rule · easing + ms · voice rules |
| F Logo | PASS | direction only, no file; draft-SVG rule stated; member did not ask for a draft |
| G Templates | PASS | 3 editable HTML at exact size · tokens in :root · data-edit + HOW TO EDIT (Thai) · ?guides=1 · rendered and inspected |
| H Guide / prompt kit / housekeeping | PASS | quick-start with 10-line check · prompt-kit TH+EN ×10 · ASSUMPTIONS · CHANGELOG v1.0 + v1.1 matches tokens.meta.version |

## Not done / limits
- Fictional member, so no real photos were viewed; template photos are CSS gradients (`--photo`), to be replaced by the member.
- Sign red `#9B1C1C` is a guess from "แดงเข้มเหมือนน้ำตก"; the real sign should be sampled (open question 1).
- No profile picture or LINE rich-message template (not in the chosen formats).
- Nothing posted, uploaded or generated with paid tools.
