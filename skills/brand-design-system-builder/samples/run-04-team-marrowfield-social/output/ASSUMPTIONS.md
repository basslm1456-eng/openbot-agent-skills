# Assumptions + open questions — Marrowfield Social · v1.0 · 2026-10-31

> One place for every stage: Lead (brief M1) · Director (directions + foundation) · Writer (guide + prompt kit). One line per item: what · assumed · because · status. Merged by Writer 2026-10-31; nothing from Lead or Director dropped.

## Lead (brief · M1 "Correct. Add that we also run a monthly newsletter but no template needed for it.")
| What | Assumed | Because | Status |
|---|---|---|---|
| Values / promise (C5 skipped) | "Work that gets talked about" | from "bold · witty" and the case-study carousels | confirmed with the brief |
| Price level | premium boutique | 12-person specialist team, three markets | confirmed with the brief |

## Director (directions + foundation)
| What | Assumed | Because | Status |
|---|---|---|---|
| Black for screens = `#0A0A0A`, not `#000000` | 4 % lift so edges hold in compressed Reels; the wordmark file may stay pure black, the difference is invisible | member said "black", gave no value | not asked · harmless |
| Lime pinned to `#C8FF3D` exactly | the member's own "roughly #C8FF3D", kept as is | lime on black 16.81:1, black on lime 16.81:1 — no reason to move it | pinned; member sees it on the look sheet |
| Surprise colour = signal orange `#FF4F1F` | member asked for "one unexpected colour per piece" but named none | picked far from "blue gradient" and "pastel"; member kept it at M2 ("Keep A's orange") | **confirmed at M2** |
| Orange on the paper set is a fill only, never a word | orange text on paper measures 2.91:1 (display min 3) | member wanted the same orange, not a darker one | **confirmed at M3** "Orange rule fine." |
| Paper set primary = ink `#121212`, lime = highlighter block | on paper lime cannot be text (1.04:1); B's preview the member picked showed a black button with lime label | keeps the button pair readable (15.9:1) | from the M2 pick · check at M3 |
| text-2 values (`#C9C9C2` black set · `#3A3A36` paper set) | not in the brief; secondary lines (Portuguese line, slide counter) need a step below text-1 | measured 11.9 / 10.11 | not asked · harmless |
| Status colours success / warning / danger | `#6FE08A` / `#FFC53D` / `#FF6B6B` (black set) · `#1F6B3A` / `#8A5A00` / `#A8201A` (paper) | for "hiring" / "last call" / "closed" badges — not in the brief | not asked → question 1 |
| Radius 0 everywhere, no shadows | sharp corners = "sharp"; rounded chips read "pastel template-y" | from "bold · witty · sharp" + "never pastel template-y" | not asked · visible on the look sheet |
| Motion: fast · `cubic-bezier(0.16,1,0.3,1)` · enter 260 / exit 160 / stagger 60 ms · colour-flip transition | from "bold" + "black and lime flip"; numbers are a proposal | not in the brief | not asked → question 2 |
| Emoji: none anywhere | from "never growth-hacker with rocket emojis" | brief bans the rocket, not all emoji — Director extended it | not asked → question 3 |
| Photo grade: high contrast, saturation −10, blacks to `#0A0A0A` | from the black base + "no stock photos of people laughing at laptops" | numbers are a proposal; affects editing only, not templates | not asked |
| Lime-flood frame (lime base, black type, 16.81:1) for hiring posts only, one per series | the flip the member described ("black and lime flip") used sparingly so the feed stays black | member asked for it at M3 | **confirmed at M3** "Go. Lime-flood for hiring posts, yes. Orange rule fine." |
| Screenshots always on a white chip (black set) / inside an ink rule (paper) | from "client work screenshots (with permission)"; no framing preference given | the member's own reason for the paper carousel ("so screenshots read") | **implied by M2** |
| Stat / number component locked until permission is noted in the job config | from "never show a client's numbers without written permission" | the template needs a hard stop, not a reminder | Director's rule · Builder implements |
| Wordmark placeholder in templates = "MARROWFIELD" in Anton 400, −0.02 em | no file yet; Lead said a text placeholder in the heading face is fine | labelled placeholder in every template | replace when the file arrives → question 4 |
| Sample copy on the look sheet ("Your feed looks like six agencies", "Twelve posts a month. Now one.", "Porto food brand … tripled saves") | fictional lines to show the look, not real client data | no client may be named or quoted without permission | replace with real copy when used → question 5 |
| Margins 64 (feed/story) · 72 (carousel) · 48 (LinkedIn) | slightly wider than the 60 default so huge type has air; carousel wider for the magazine feel | from "huge type" + "magazine cover typography" | not asked · visible on the look sheet |

## Writer (quick-start + prompt kit)
| What | Assumed | Because | Status |
|---|---|---|---|
| Portuguese brand-context block written by the Writer, not checked by a native speaker | European Portuguese wording; the colour values, fonts and rules are copied from tokens | brief lists pt as the second language; no PT copy exists yet to match | not asked → question 5 |
| Icon prompt included in the kit although `design-system.md` §7 says no icons in v1.0 | marked "only if you decide to add icons", 2 px stroke, sharp corners, single colour | Lead asked for an icons prompt; keeping it avoids an off-system icon style later | harmless · needs a system update before use |
| Export command uses `"$CHROME_PATH"` from the environment, not a fixed path | member sets the variable once (see SETUP.md) | team rule: no hard-coded tool paths in docs | not asked |
| Two LinkedIn templates: `li-post-black.html` (black set, the normal post — matches design-system §5) and `li-post-hire.html` (lime-flood, hiring posts only, the M3 exception) | the quick-start names both with their use | QC gate2 asked Builder for the black-set file so the LinkedIn rule in §5 has a template | resolved at QC2 · Builder adds the file |
| Quick-start folder map shows `render-previews.py` and `templates/` as Builder is making them | file names as given by Lead | Builder works in parallel; names may still change | check at QC2 |

## Open questions to the member (Lead asks at delivery · max 5)
1. Status badges ("hiring" / "last call" / "closed") — will you use them? If not, the three status colours come out of the templates.
2. Video pace: fast cuts, words snap in (0.26 s in, 0.16 s out), black↔lime colour flips as the transition — right, or calmer?
3. No emoji at all (on image, in templates, in captions) — or allowed in captions only?
4. Please send two files: the wordmark (SVG or PNG ≥ 1000 px wide, lime-on-black and black-on-lime if you have them — the templates show an Anton placeholder until then) and one real case study with the client's written permission on file (the stat block and the sample copy stay locked/placeholder until then).
5. Portuguese: do you want a Portuguese second line on the posts themselves (the templates reserve a grey `#C9C9C2` line for it) or Portuguese in captions only — and who on the team checks the Portuguese wording in the prompt kit?
