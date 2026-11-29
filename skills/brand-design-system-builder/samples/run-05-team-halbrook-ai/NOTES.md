# NOTES — team run 05 · Halbrook AI (fictional B2B AI company, Singapore) · 2026-10-31

**What this run proves:** an international AI company that explicitly rejects the AI clichés (purple-blue gradients, brains, robots, glow) gets a quiet "scientific figure" system — warm paper, one deep ink, one vermilion marker, thin rules, tabular numbers — in two scripts (Latin + Japanese) with a light main set and a dark set for YouTube; the **draft-wordmark path** works end to end (member had no logo → direction line per option → outlined SVG in ink and paper, labelled draft); X reuses the website share image by member decision. English main, Japanese brand-context block in the prompt kit. Member answers were scripted by the repo owner; everything is fictional.

## Result: delivered v1.0 · Confirmed by member · 5 real blocks across two gates + one Lead revision

| Step | Agent | Result | Fix rounds |
|---|---|---|---|
| 3 directions | Director | A Ruled Ink (journal figure, cool ink, vermilion) · B Quiet Margin (warm umber, moss, architecture site) · C Bold Folio (editorial serif, bottle green, oxblood) — each with a JP family and a wordmark line; contrast 30/30 | — |
| M2 | member (scripted) | A, keep the vermilion, wordmark = B's lowercase idea in A's face | — |
| 4 foundation | Director | tokens light + dark, 27 pairs pass; draft wordmark SVG; look sheet with a JP line | — |
| QC gate1 | QC | **FAIL 2**: gradient scrim contradicting "no gradients" · handle line 20 px under the 24 px minimum | 1 → PASS |
| M3 | member | "Yes, build. X reusing the share image is fine. The wordmark draft is a good start." | — |
| 5 ‖ 6–7 | Builder ‖ Writer | 4 templates + 10 PNGs ‖ guide, prompt kit EN+JA, assumptions, changelog · Builder found the SVG wordmark fell back to a system font inside `<img>` → Director outlined the glyphs with fontTools (ink + paper files) → Builder switched to `<img>` | — |
| QC gate2 | QC | **FAIL 3**: `max_saturated_per_frame` 1 vs ink-blue button + marker · no button size token · logo files missing from guide/changelog → Director + Writer fixed | 1 → PASS |
| Lead revision | Builder | literal `{{ }}` braces removed from sample copy; thumbnail wordmark lifted 24 px off the safe line | QC round 3 |
| M4 | member | "Accepted. No vermilion in the wordmark, keep it ink only." → Confirmed by member v1.0 | — |

Four agents were cut off by a usage limit during the parallel stage of run 04 (not this run); all resumed from saved transcripts.

## What the run adds to the method
- **SVG logos must be outlined paths.** A Google-Fonts `@import` inside an SVG never loads under `<img>` or a CSS mask, so the wordmark silently rendered in a system sans. The fix (fontTools outline, ink + paper variants) is now the rule in `brand-director.md`.
- **"No gradients" needs its scrim decided**: the skill's default photo scrim is a gradient; a brand that bans gradients must switch to a solid band. QC caught the contradiction between `image.avoid` and `image.scrim`.
- **Saturation limit must count the primary**: a deep ink-blue button is saturated; the limit is "primary (buttons) + one accent marker" = 2, written as a note next to the number.
- **Braces are a convention, not content**: previews must show finished sample copy; the placeholder key lives in the HOW TO EDIT comment (SKILL.md Team mode updated).
- Japanese: the JP family rides in the stack behind Plex; line-height 1.5 on JP lines; the JA prompt-kit block is Writer-written and needs a native check (ASSUMPTIONS).

## Not done / limits
- Fictional member, no real screenshots or team photos; thumbnail photo column is a solid placeholder.
- Wordmark is a labelled AI draft for a designer to finish (member M4: ink only).
- Thumbnail headline is 110 px (token; PLATFORM-SIZES minimum 90) — the Lead's "≥ 120" ask was stricter than the reference and was dropped.
- Look sheet still shows the earlier live-text wordmark (same letterforms); web-og headline has a widow.
