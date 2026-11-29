# QC1 — gate1 foundation · Marrowfield Social · tokens v1.0 · 2026-10-31 · brand-qc

**Verdict: PASS · 0 blocks · 4 notes (no fix required before M3; N1 and N3 are one-line edits the Director should make while the look sheet is with the member)**

Scope: brief · directions · tokens.json · tokens.css · design-system.md · look-sheet.html · preview/look-sheet.png · preview/directions.png · ASSUMPTIONS.md · PIPELINE.md. Member language: English. Checked against M1 "Correct. Add that we also run a monthly newsletter but no template needed for it." and M2 "A. But case-study carousels on B's paper so screenshots read. Keep A's orange, drop the oxblood."

## 1. Contrast — `python3 tools/contrast_check.py tokens.json` (run on a scratch copy; exit 0)

| use | fg | bg | ratio | min | result |
|---|---|---|---|---|---|
| black set · body on black | text-1 | bg | 17.64 | 4.5 | PASS |
| black set · secondary line on black | text-2 | bg | 11.9 | 4.5 | PASS |
| black set · caption / @marrowfield on black | text-3 | bg | 7.8 | 4.5 | PASS |
| black set · body on card | text-1 | surface | 15.21 | 4.5 | PASS |
| black set · secondary line on card | text-2 | surface | 10.25 | 4.5 | PASS |
| black set · caption on card | text-3 | surface | 6.73 | 4.5 | PASS |
| black set · lime headline on black | primary | bg | 16.81 | 3 | PASS |
| black set · lime key word at body size | primary | bg | 16.81 | 4.5 | PASS |
| black set · lime title on card | primary | surface | 14.49 | 3 | PASS |
| black set · button label on lime | on-primary | primary | 16.81 | 4.5 | PASS |
| black set · text on white chip | on-secondary | secondary | 19.8 | 4.5 | PASS |
| black set · orange display word on black | accent | bg | 6.02 | 3 | PASS |
| black set · orange display word on card | accent | surface | 5.19 | 3 | PASS |
| black set · label on orange badge | on-accent | accent | 6.02 | 4.5 | PASS |
| black set · status text hiring / last call / closed | success / warning / danger | bg | 11.98 / 12.54 / 7.13 | 4.5 | PASS |
| black set · label on status badges | #0A0A0A | success / warning / danger | 11.98 / 12.54 / 7.13 | 4.5 | PASS |
| black set · white caption on scrim (worst case) | #FFFFFF | scrim | 8.24 | 4.5 | PASS |
| black set · lime headline on scrim (worst case) | primary | scrim | 7.0 | 3 | PASS |
| paper set · body on paper | dark:text-1 | dark:bg | 16.59 | 4.5 | PASS |
| paper set · secondary line on paper | dark:text-2 | dark:bg | 10.11 | 4.5 | PASS |
| paper set · caption / @marrowfield on paper | dark:text-3 | dark:bg | 6.03 | 4.5 | PASS |
| paper set · body on white screenshot card | dark:text-1 | dark:surface | 18.73 | 4.5 | PASS |
| paper set · caption on white card | dark:text-3 | dark:surface | 6.81 | 4.5 | PASS |
| paper set · ink headline on paper | dark:primary | dark:bg | 16.59 | 3 | PASS |
| paper set · lime label on ink button | dark:on-primary | dark:primary | 15.9 | 4.5 | PASS |
| paper set · ink text in lime block | dark:on-secondary | dark:secondary | 15.9 | 4.5 | PASS |
| paper set · label on orange badge | dark:on-accent | dark:accent | 5.7 | 4.5 | PASS |
| paper set · status text on paper | dark:success / warning / danger | dark:bg | 5.77 / 5.25 / 6.44 | 4.5 | PASS |
| paper set · paper label on status badges | #F4F1E8 | dark:success / warning / danger | 5.77 / 5.25 / 6.44 | 4.5 | PASS |
| paper set · white caption on scrim | #FFFFFF | dark:scrim | 7.53 | 4.5 | PASS |
| cross · ink text on lime block | dark:text-1 | primary | 15.9 | 4.5 | PASS |
| cross · lime wordmark on ink | primary | dark:text-1 | 15.9 | 3 | PASS |

**40/40 pass · 0 FAIL · 0 override.** Forbidden pairs re-measured by QC: lime on white 1.18 · lime on paper 1.04 · #F2F2EE on orange 2.93 · **#FFFFFF on orange 3.29** (see N1) · orange on paper 2.91 · ink on orange 5.70 · black on orange 6.02. `tokens.css` re-emitted to a scratch path and diffed against the delivered file: identical.

## 2. Check table

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | Contrast tool: 0 FAIL without override | PASS | table above, exit 0 |
| 2a | `tokens.json` required keys per `schema/tokens.schema.json` (stdlib walk; `jsonschema` absent) | PASS | 0 missing at every level; `meta.version` "1.0" matches pattern; status "Draft"; pace "fast"; text_unit "word"; every role value matches the colour pattern; every pair has fg/bg/use/min |
| 2b | `brand-brief.json` required keys + `additionalProperties:false` | PASS | 0 missing, 0 extra top-level keys; 3 personality words; brief_version "1.0"; confirmed.quote = M1 verbatim |
| 2c | 11 roles present in `color.roles` | PASS | bg · surface · text-1/2/3 · primary · secondary · accent · success · warning · danger · on-primary (+ on-secondary · on-accent · scrim) |
| 2d | 11 roles present in `color.dark` | PASS | same 15 keys, key sets identical |
| 2e | `color.dark` present (story-reel is watched on dark UI) | PASS with note | present; the brand base `color.roles` is itself the dark set (#0A0A0A); `color.dark` carries the paper set for the carousel — documented in `meta.note`, `roles_use.PAPER SET`, design-system §3 and directions.md "Member's choice" (see N2) |
| 2f | `safe_area` has every format in the brief | PASS | brief formats feed-portrait · story-reel · carousel · li-post; all four present; w/h/top/bottom/left/right equal to PLATFORM-SIZES.md for each (1080×1350 60/60/60/60 · 1080×1920 220/420/60/120 · 1080×1350 72/72/72/72 · 1200×627 40/40/40/40); `space.margin` and `space.grid` cover the same four |
| 2g | `meta.version` set | PASS | "1.0" · `updated` 2026-10-31 · design-system §10 changelog line v1.0 matches |
| 3a | ≤ 2 families + optional mono | PASS | Anton 400 (heading) + Archivo 400/600 (body); no third family (design-system §4 says Archivo 600 for small numbers, Anton for stats) |
| 3b | Licence named and open | PASS | both "OFL" in tokens; verified by QC on google/fonts `ofl/anton/METADATA.pb` (license: "OFL", Vernon Adams) and `ofl/archivo/METADATA.pb` (license: "OFL", Omnibus-Type) |
| 3c | Scripts cover every brief language (en + pt, scripts: latin) | PASS | tokens list latin + latin-ext for both; QC fetched the Google Fonts CSS for Anton and Archivo:wght@400;600 — a `/* latin-ext */` block (U+0100-02BA …) is served for every weight, so ã õ ç é ê á à ó ú í are covered |
| 3d | Script rules for Thai/Lao/Khmer/Devanagari/CJK when used | n/a — PASS | none used; `script_rules.latin` present (Portuguese ~15 % longer, accents kept in caps, no hyphenation) |
| 4 | Traceability of 5 strong choices | PASS | see §3 below |
| 5 | Leak grep | PASS | `grep -riE "ref-brand\|nomad\|flare\|#f5620a\|#1e89da\|#42cfff\|halbrook\|pentagram\|wieden\|droga\|ogilvy\|studio dumbar\|experimental jetset\|thonik"` over the folder: 0 hits. Hex inventory of the folder (excluding directions.*): only system values + #E6E6E1 (look-sheet screenshot placeholder stripe) + #000000 (text explaining why bg is not #000). The "Dutch design studio" is never named. Sample copy ("a Porto food brand … tripled saves") is labelled fictional in ASSUMPTIONS.md |
| 5b | Secrets | PASS | `grep -riE "api[_-]?key\|password\|secret\|sk-"`: 0 hits |
| 6a | directions.md: 2–3 options on ≥ 2 axes | PASS | 3 options; axes row shows A dark/loud/type-only/raw-modern/warm · B light/quieter/photo-led/editorial-classic/warm · C lime-base/loud/graphic/raw-modern/cool — ≥ 4 axes differ; each has name · mood · 5 swatches with roles · font pair + licence · why it fits · best for · watch out; contrast table 22 rows |
| 6b | Member's pick recorded in their words | PASS | directions.md "Member's choice (M2)": "A. But case-study carousels on B's paper so screenshots read. Keep A's orange, drop the oxblood." — verbatim match with the Lead's quote; also in tokens `meta.note`, design-system header + §10, PIPELINE row 3 |
| 6c | `preview/directions.png` opened | PASS | 1080×3200; A / B / C blocks readable, swatch hexes legible, Anton / Oswald / Bebas Neue render as real faces (not fallback), Portuguese accents render (Conteúdo · produção · três · Espanha) |
| 7a | No oxblood value left in tokens | PASS | `#7A1E2E` appears in tokens.json only inside `roles_use.FORBIDDEN` as "dropped by the member at M2"; not a role value in either set; not in tokens.css. Violet `#4A1FA3` only in design-system §3 forbidden table as "not in this system". Oswald / Lora / Bebas / Space Grotesk appear nowhere outside directions.* |
| 7b | Must-avoid rules present | PASS | `voice.must_avoid` = client logos w/o permission · client numbers w/o permission · "guaranteed results" or any guarantee claim; `image.avoid` repeats logos/numbers; design-system §1 and §9 state both; §6 locks the stat component until permission is in the job config |
| 7c | `@marrowfield` in `voice.must_include` | PASS | `["@marrowfield"]`; `handle_placement` set; design-system §6 "Handle line" component; look-sheet shows it on both the black and the paper side |
| 8a | `preview/look-sheet.png` opened — black side | PASS | 1080×1350; wordmark placeholder (labelled), hook in Anton with lime key words, body 40 px, Portuguese line with accents (Conteúdo · dá · foguetão), 5 swatches with hexes, quote card with one orange bar, CASE STUDY badge (black on orange), Book a call button (black on lime), screenshot chip with lime edge, @marrowfield bottom-left — all readable, nothing clipped |
| 8b | `preview/look-sheet.png` — paper side | PASS | paper #F4F1E8 base, ink hook with NOW ONE. inside a lime block (ink text, never lime letters), body, "Slide 2 of 7" caption, 5 swatches, screenshot card inside ink rule, PAID SOCIAL badge (ink on orange — fill only), Read the case (lime on ink), @marrowfield + wordmark footer — readable, nothing clipped, no lime text and no orange text on paper |
| 8c | Real fonts in the PNG | PASS | look-sheet.html loads `css2?family=Anton&family=Archivo:wght@400;600`; the render shows Anton's condensed heavy caps and Archivo's wide grotesk — not a system fallback |
| 9 | Brief ≤ 25 lines, member language, M1 quote inside | PASS | brand-brief.md 23 lines, English, closes with the M1 quote; the newsletter add-on from M1 is folded into `business.offer` and the md Business line |
| 10 | ASSUMPTIONS.md: every skipped question / Director default labelled | PASS | 2 Lead assumptions + 16 Director rows with what/assumed/because/status; 5 open questions for the member |
| 11 | Quality bar spot checks (SKILL §6) | PASS | social-1080 body 40 · label 28 · caption 36 (≥ 40/28/32); li-1200 headline 96 · body 36 · label 24 (≥ 64/32/24); motion enter 260 ms in 0.25–0.4 s, exit 160 < enter, text by word; `max_saturated_per_frame` 2 (stricter than 3); status badges always carry the word; logo clear space + min sizes + mono rule + 4 allowed backgrounds all present |

## 3. Traceability — 5 strong choices → brief line

| Choice | Value | Source in brief / transcript | Labelled? |
|---|---|---|---|
| Primary colour | lime `#C8FF3D` | Round S.1 "acid lime (roughly #C8FF3D)" · S.2 "Keep the wordmark and the lime" · brief `taste.colours_have` | pinned exactly, ASSUMPTIONS "Lime pinned" |
| Base black | `#0A0A0A` | S.1 "black on lime or lime on black"; the 4 % lift off #000 is **labelled assumption** in directions.md, tokens `roles_use.bg`, ASSUMPTIONS | yes |
| Heading font | Anton 400 | B.5 "magazine cover typography" + S.1 wordmark "heavy condensed sans" (Anton chosen as the closest cousin — directions.md assumption 4) · brief `taste.font_feel` "sharp, condensed, editorial" | yes (assumption 4) |
| Mood words | bold · witty · sharp | B.3 verbatim · brief `personality.words` | direct |
| Image style | real team + client screenshots with permission, no stock laptop photos, screenshots on a white chip / ink rule | C.1 "client work screenshots (with permission), our team" · B.5 dislike "stock photos of people laughing at laptops" · chip framing is a **labelled assumption** (directions.md 3, ASSUMPTIONS "Screenshots always on a white chip") | yes |
| must_include | @marrowfield | C.3 "The handle @marrowfield" · brief `rules.must_include` | direct |
| Surprise colour | orange `#FF4F1F` | not in the brief — labelled assumption (directions.md 2) and **confirmed by the member at M2** "Keep A's orange" | yes |

## 4. Block list

None.

## 5. Notes (not blocks — Director to tidy N1/N3 in one line each; N2/N4 carry to QC2)

| # | What | Where | Who |
|---|---|---|---|
| N1 | "white on orange 2.93:1" is mislabelled: pure white `#FFFFFF` on `#FF4F1F` measures **3.29:1**; 2.93 is text-1 `#F2F2EE` on orange (directions.md has it right). Both fail the 4.5 body minimum, so the "black/ink text on orange only" rule stands, but the number should say which white it measured — or state the rule as "no white or off-white text on orange, even at display size" since 3.29 would technically pass display | `tokens.json › color.roles_use.accent` and `.FORBIDDEN` · `design-system.md` §3 forbidden-pairs table row "white on orange" | Director |
| N2 | `color.dark` holds the LIGHT paper set. The checker's `dark:` prefix and `tokens.css › [data-theme="dark"]` therefore switch to paper. Judged acceptable: both sets carry all 11 roles, every pair is measured, and the inversion is stated in 4 places. Risk is at build and hand-over: the carousel template must carry a comment "`data-theme="dark"` = paper set (light)", and quick-start must say it in plain words so the member never applies "dark" expecting black | `tokens.json › meta.note` · `tokens.css` · future `templates/carousel-*.html` · `quick-start.md` | Builder · Writer (QC2 re-checks) |
| N3 | The brief records "Light / dark · both (black and lime flip)" and directions.md A promised "Light flip for feed: background lime, text black". The foundation delivers black + paper only; a lime-base frame is possible within the roles (primary as bg, on-primary text, 16.81:1) but design-system §3/§5 never says so. Add one line stating whether a lime-flood frame is allowed (and where: feed/story) or ask the member at M3 | `design-system.md` §3 or §5 · `ASSUMPTIONS.md` open questions | Director |
| N4 | Look-sheet paper side uses 26 px body / 20 px caption / 16 px label / 13 px swatch text. Fine for a one-page look sheet, but these sizes must not be copied into the carousel template (template minimums: body ≥ 40, label ≥ 28, caption ≥ 32 at 1080 wide) | `look-sheet.html` `.paper .b / .cap / .lbl / .psw` | Builder (QC2 checks the template PNGs) |

## 6. Commands run by QC (for reproduction)
- `python3 -I tools/contrast_check.py <scratch copy of tokens.json> --css <scratch>/tokens-reemit.css` → 40/40 pass, exit 0; `diff` against delivered `tokens.css` → identical
- `python3 -I tools/contrast_check.py "<fg>" "<bg>"` for the 8 forbidden/edge pairs listed in §1
- stdlib walk of `required` keys through both schemas + regex checks for version / status / colour patterns
- `curl` to fonts.googleapis.com css2 (Anton, Archivo 400;600) and raw.githubusercontent.com google/fonts `ofl/anton`, `ofl/archivo` METADATA.pb
- `grep -riE` leak / dropped-value / secrets patterns over the brand folder; hex inventory via `grep -rhoiE "#[0-9a-f]{6}"`
- Read tool on `preview/look-sheet.png` (1080×1350) and `preview/directions.png` (1080×3200)

Nothing in the brand folder was edited except this file. No `rm` used.
