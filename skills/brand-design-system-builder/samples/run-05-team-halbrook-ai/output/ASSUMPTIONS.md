# Assumptions + open questions — Halbrook AI · v1.0 · 2026-10-31

> One place for every stage: Lead (brief M1) · Director (directions + foundation) · Writer (guide + prompt kit). One line per item: what · assumed · because · status. Merged by Writer 2026-10-31; nothing from Lead or Director dropped. M3 answers folded in.

## Lead (brief · M1 "Yes. One edit: our product is called Ledgerline, mention it.")
| What | Assumed | Because | Status |
|---|---|---|---|
| Must include on every post (D4 skipped) | nothing mandatory on every post; "Ledgerline" on product posts only | member skipped D4; product name added by the member's M1 edit | in brief, tokens `voice.must_include`, design-system §9, quick-start |
| Price level | premium / enterprise | 40 people, three regions, CTO audience | confirmed with the brief |

## Director (directions + foundation v1.0)
| # | What | Assumed | Because | Status |
|---|---|---|---|---|
| 1 | Surface colour `#EEEAE1` | card / screenshot mat one step deeper than the paper | brief names "warm white" only; a screenshot frame needs to read on paper | not asked · visible on the look sheet · pairs re-measured 14.35 / 4.87 / 4.23 |
| 2 | Primary = deep ink blue `#1C2D4F` | blue-black, hue 219° (not purple) | brief says "one deep ink-like colour"; member picked A's cool ink at M2 | **confirmed at M2** "A, Ruled Ink" |
| 3 | Status colours success `#2E6B3F` · warning `#8A5A00` · danger `#8E1F14` | needed for "checked / needs review / failed" product graphics; danger darker than vermilion so a marker is never read as an error | not in the brief | not asked → question 2 |
| 4 | Text-3 `#626B77` and the mono face (IBM Plex Mono) for figure labels, tables, handle line | "figure style" extrapolated from "thin rules, clear labels, tabular numbers" | brief gives the feel, not a face | not asked · harmless (mono is optional) |
| 5 | Radius 2 / 4 / 8 px, no shadows | from "nothing decorative" | member never said "square" | not asked · visible on the look sheet |
| 6 | Motion values (enter 300 / exit 200 / stagger 80 ms, line-by-line, rule-draw transition, 800 ms sting) and music mood | derived from "calm, precise, doesn't oversell" | no video brief beyond YouTube talking-head | not asked → question 4 |
| 7 | Carousel 1080×1350 (LinkedIn allows 1:1 too) · x-post reuses web-og 1200×630 (PLATFORM-SIZES lists X at 1600×900) | member gave no sizes | **X part confirmed at M3** "X reusing the share image is fine." · carousel size not asked, visible in the template |
| 8 | Draft wordmark has no vermilion detail | "keep the vermilion marker" read as a layout rule, not a logo rule; a vermilion full stop is a one-line change | **accepted at M3** as a starting point for a designer: "The wordmark draft is a good start." → question 1 |
| 9 | Japanese: Noto Sans JP 700/500 headings, 400 body; same px scale as English, line-height 1.5, ≤ 12 characters per headline line | member did not say how much Japanese content there will be | no separate JP size scale | not asked → question 3 |
| 10 | AI images allowed only for abstract document / diagram textures, each labelled | the brief bans AI faces, it does not mention other AI imagery | tokens `image.ai_rule` | not asked → question 5 |

## Writer (quick-start + prompt kit)
| What | Assumed | Because | Status |
|---|---|---|---|
| AI-label placement and size: footnote line, bottom-left of the safe area, 28 px on 1080 / 24 px on 1200, text-3 | tokens give the label text (`image.ai_label`) but no position or size; footnote is the smallest text the system allows and the handle line is already bottom-left | not asked · Director may move it |
| Japanese brand-context block and JA prompts written by the Writer, not checked by a native speaker | hex, fonts and rules are copied from tokens; the wording is the Writer's | brief lists ja as the second language; no JP copy exists yet | not asked → question 3 |
| Template file names in quick-start (`li-post-insight` · `carousel-slide` · `yt-thumbnail` · `web-og`) and `render-previews.py` | names as given by Lead; Builder works in parallel | names may still change | check at QC2 |
| Export command uses `"$CHROME_PATH"` from the environment, not a fixed path | team rule: no hard-coded tool paths in docs | member sets the variable once (see SETUP.md) | not asked |
| LinkedIn carousel is uploaded as a PDF, so the slide PNGs are combined into one PDF by the member | design-system §5 calls the format "carousel (LinkedIn PDF)"; the kit exports PNGs one slide at a time | no PDF step in the kit | not asked · a one-line note in quick-start step 1 |
| Thumbnail presenter photo is always a real photo; AI generates the dark background only | tokens `image.ai_rule` "never people" + brief must-avoid "AI-generated faces" | the brief says talking-head for YouTube | follows the rules · stated in prompt 3 |

## Open questions for the member (Lead asks at delivery · max 5)
1. Wordmark: keep it ink-only, or add one vermilion detail (for example a full stop after "ai")? And who is the designer who takes `logo/draft-wordmark.svg` further — the file is a draft, not a final logo.
2. Status colours ("checked" green `#2E6B3F` · "needs review" amber `#8A5A00` · "failed" dark red `#8E1F14`): will product graphics show these three states? If not, they come out of the templates.
3. Japanese: roughly how much of the content will be Japanese (full posts, or captions only), and who on your side checks the Japanese wording in `prompt-kit.md` before it is used?
4. Video: beyond YouTube talking-heads, will there be product or explainer video? The motion values (300 ms in, 200 ms out, a 1 px rule that draws itself, 0.8 s wordmark sting, quiet music, no risers) are a proposal.
5. AI images: the system allows AI-generated paper / diagram textures with a visible label and bans AI people. Keep that, or no AI imagery at all?
