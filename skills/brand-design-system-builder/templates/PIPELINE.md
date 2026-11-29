# PIPELINE — {{brand_name}} ({{slug}}) · started {{date}} · member language {{lang}}

Owner of this file: Brand Lead. One line per stage; update the status column as gates pass. Statuses: `pending` · `running` · `waiting member` · `PASS` · `FAIL (n blocks)` · `done`.

| # | Stage | Who | Status | Gate | Output | Note |
|---|---|---|---|---|---|---|
| 0–1 | Intake | Lead | {{}} | — | chat rounds {{n}} | skipped: {{fields}} |
| 2 | Brief | Lead | {{}} | **M1** member confirmed: "{{quote}}" ({{date}}) | brand-brief.md · .json | assumptions {{n}} |
| 3 | Directions | Director | {{}} | **M2** member picked: "{{quote}}" | directions.md (+ .html) | 3 options · axes {{}} |
| 4 | Foundation | Director | {{}} | QC1-v{{N}} {{PASS/FAIL}} → **M3** member: "{{quote}}" | tokens.json · tokens.css · design-system.md · look-sheet.html | contrast {{n/n}} |
| 5 | Templates | Builder | {{}} | — | templates/ · preview/ | formats {{list}} |
| 6–7 | Guide + prompt kit | Writer | {{}} | — | quick-start.md · prompt-kit.md · ASSUMPTIONS.md · CHANGELOG.md | |
| QC2 | Delivery check | QC | {{}} | QC2-v{{N}} {{PASS/FAIL}} | qc/QC2-v{{N}}.md | fix rounds {{0–2}} |
| 8 | Delivery | Lead | {{}} | **M4** member: "{{quote}}" | folder tree + QC table in chat | version {{1.0}} |
| R | Revisions | Lead routes | {{}} | QC on touched parts | CHANGELOG line per change | v{{1.1}} … |

## Current step
{{what is happening now, who is on it, what the member is being asked}}

## Blocks open
- {{#n · what · where · owner}}
