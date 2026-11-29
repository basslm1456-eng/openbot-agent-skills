# NOTES — team run 04 · Marrowfield Social (fictional social media agency, Lisbon) · 2026-10-31

**What this run proves:** an international, loud, type-led brand with an *existing* wordmark and a fixed colour pair (acid lime + black) still gets three genuinely different directions, a measured system and five editable templates; the short-path intake (Round S) works; a light "paper" second set can live under `color.dark` for one format only; a member-approved exception (lime-flood for hiring posts) flows from M3 into the system, the template and the assumptions. English main, Portuguese context block in the prompt kit. Member answers were scripted by the repo owner; everything is fictional.

## Result: delivered v1.0 · Confirmed by member · QC caught one real gap at gate2 (the Lead's)

| Step | Agent | Result | Fix rounds |
|---|---|---|---|
| 3 directions | Director | A Acid Blackout (dark, type-only, orange) · B Paper Masthead (light, editorial, oxblood) · C Lime Flood (lime base, violet) — all keep lime + black; contrast 14/14; lime-on-light forbidden pairs stated | — |
| M2 | member (scripted) | A, with B's paper for case-study carousels, keep orange, drop oxblood | — |
| 4 foundation | Director | tokens 2 sets × 11 roles, 40 pairs pass, forbidden pairs documented; wordmark usage rules (no file); look sheet black + paper side | — |
| QC gate1 | QC | **PASS 0 blocks**, 4 notes (one wrong ratio label, lime-flood rule missing) | notes fixed by Director |
| M3 | member | "Go. Lime-flood for hiring posts, yes. Orange rule fine." | — |
| 5 ‖ 6–7 | Builder ‖ Writer | 4 templates + 8 PNGs ‖ quick-start, prompt kit EN+PT, assumptions, changelog · Writer reported 3 inconsistencies | — |
| QC gate2 | QC | **FAIL 1 block**: no black-set LinkedIn template — the Lead's Builder brief only asked for the lime-flood hiring variant → Builder added `li-post-black.html`, Writer updated the guide | 1 → PASS |
| M4 | member | "Accepted. No emoji ever." → status Confirmed by member v1.0 | — |

Both agents that were cut off by a usage limit mid-run (Builder, Writer) resumed from their saved transcripts with one message each; nothing was redone.

## What the run adds to the method
- A fixed brand core does not stop the directions stage: the Director varied base, second colour, photo/type and classic/modern around it, which is what the skill asks for (≥ 2 axes).
- "Never lime as text on a light base" is a rule the checker made measurable (1.18:1 on white, 1.04:1 on paper); it went into `roles_use`, §3 and the quick-start.
- The gate2 block was caused by the Lead's own dispatch, not by an agent: the brief said "LinkedIn post", the Lead asked only for the hiring variant. QC caught it because design-system §5 and the brief disagreed with the template list. Lesson written into SKILL.md Team mode: the Builder brief lists one template per format in the brief *plus* any approved exception, never the exception alone.
- Keeping a *light* set under the `color.dark` key worked technically (checker `dark:` prefix) but confused three agents in turn; a later skill version should allow a named second set (`color.sets.paper`).

## Not done / limits
- Fictional member, no real photos or screenshots; placeholders are CSS gradients.
- The existing wordmark is a text placeholder in Anton until the member sends the file (open question 4).
- Portuguese block not native-checked (recorded in ASSUMPTIONS).
- Open notes carried: 11-word sample body lines on the LinkedIn files, icon prompt fenced "after a system update".
