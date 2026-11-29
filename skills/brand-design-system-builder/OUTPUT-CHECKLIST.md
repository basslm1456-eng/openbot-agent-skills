# Output checklist — run before saying "done" (and after Stage 4, 5, 7)

Paste the result in chat as a short table: section · PASS/FAIL · what is missing. A FAIL is fixed before delivery, not reported as a to-do.

## §A Brief
- [ ] `brand-brief.md` exists, in the member's language, ≤ 25 lines, member said "yes" (quote the message)
- [ ] `brand-brief.json` validates against `schema/brand-brief.schema.json` (required fields present)
- [ ] Every skipped question has one labelled assumption line

## §B Directions
- [ ] 2 or 3 directions were offered, differing on ≥ 2 axes (light/dark · warm/cool · loud/quiet · classic/modern · photo/graphic)
- [ ] Each had name · mood · 5 hex swatches with roles · font pairing with licence · why it fits · best for
- [ ] The member's pick (or mix) is recorded in `directions.md` with their words
- [ ] No reference brand or any real brand's colours, fonts, names or logo reused

## §C Colour
- [ ] Roles table complete: background · surface · text-1/2/3 · primary · secondary · accent · success · warning · danger · on-primary
- [ ] Contrast pairs table with measured ratios for every text/background pair the templates use
- [ ] Body pairs ≥ 4.5:1, display pairs ≥ 3:1 — or the member's override is recorded with the ratio and the reason
- [ ] `python3 tools/contrast_check.py tokens.json` run (or "not machine-checked" stated)
- [ ] ≤ 3 saturated colours per frame rule stated; dark/light variant present if the platforms need one

## §D Typography
- [ ] ≤ 2 families (+1 mono/tabular only if needed), weights listed, licence named, script coverage named for every language in the brief
- [ ] Size scale per canvas the member uses (1080-wide social · thumbnail · document), line-height, letter-spacing rule
- [ ] Thai/Lao/Khmer/Devanagari etc.: line-height ≥ 1.4, no letter-spacing, top padding ≥ 0.25 em, Chrome/HTML rendering note

## §E Layout, components, image, motion, voice
- [ ] Base unit, spacing steps, radius scale, shadow/border rule
- [ ] Safe area + margin + column grid per chosen format
- [ ] ≥ 8 components with size · colour role · radius · padding
- [ ] Image style in words + overlay/scrim rule + what to avoid + AI-image label rule
- [ ] Motion: pace · easing (words + cubic-bezier) · enter/exit durations · text animation rule · transitions · logo sting · caption style
- [ ] Voice on screen: headline case, length, emoji rule, handle/hashtag placement

## §F Logo
- [ ] Mark type, shape family, never-looks-like, clear space, minimum sizes, mono rule, background rules
- [ ] If a draft SVG was made: labelled "draft · AI-generated · not a final logo" in the file and the doc
- [ ] If the member has a logo: usage rules only, file untouched

## §G Templates
- [ ] One editable HTML per chosen format at the exact pixel size, tokens as CSS variables at the top
- [ ] Every editable element has `{{placeholder}}` + `data-edit`; a `<!-- HOW TO EDIT -->` block in the member's language
- [ ] Safe-area guides toggle (`?guides=1`) present; text sizes meet the minimums in `reference/PLATFORM-SIZES.md`
- [ ] Rendered to PNG through Chrome when the host can (never PIL/libass for Thai); PNG looked at, not assumed

## §H Guide, prompt kit, housekeeping
- [ ] `quick-start.md`: 5 colours · 2 fonts · 3 do / 3 don't · 5-step post recipe · file map · 10-line pre-post checklist
- [ ] `prompt-kit.md`: brand-context block · 6–10 prompts in member language + English · negative list · AI-label rule
- [ ] `ASSUMPTIONS.md`: assumptions + open questions, short
- [ ] `CHANGELOG.md` has the version line; `tokens.json › meta.version` matches
- [ ] Final chat message: folder tree · this table · assumptions · one line offering revisions
- [ ] Nothing posted, uploaded, scheduled; no secrets asked for or stored; no file claimed that was not written
