# Open-licence font families — reference for pairing (verify on the foundry / Google Fonts page before quoting)

Only families under OFL (SIL Open Font License), Apache 2.0 or UFL are listed. Always name the licence in the design system. A member may bring a commercial font they own; then write "member-owned licence, not redistributed" and give an open fallback. If you are not sure a family exists or covers a script, say "verify" instead of asserting.

## Thai + Latin (all cover Latin too)

| Family | Feel | Weights | Good for | Licence |
|---|---|---|---|---|
| Kanit | modern, geometric, slightly condensed, confident | 100–900 | headlines, numbers, bold brands | OFL |
| Prompt | geometric, friendly, rounded ends | 100–900 | headlines, youthful / tech | OFL |
| Noto Sans Thai | neutral, clean, very legible | 100–900 | body, UI, serious | OFL |
| IBM Plex Sans Thai | editorial, slightly technical, calm | 100–700 | body, finance, education | OFL |
| Sarabun | government-standard, formal, legible small | 100–800 | body, documents, trust | OFL |
| Bai Jamjuree | square, modern, tech | 200–700 | headlines, tech, sport | OFL |
| Mitr | rounded, soft, warm | 200–700 | friendly, food, kids, local | OFL |
| Athiti | light, airy, elegant | 200–700 | lifestyle, beauty, calm | OFL |
| Chakra Petch | squared, futuristic | 300–700 | gaming, tech, auto | OFL |
| K2D | rounded, playful | 100–800 | casual, young | OFL |
| Pridi | serif-like Thai, classic, literary | 200–700 | premium, heritage, editorial | OFL |
| Taviraj | Thai serif, formal, elegant | 100–900 | luxury, hotels, legal | OFL |
| Charm · Charmonman | script-like, handwritten | 400/700 | accents only, never body | OFL |
| Sriracha | brushy handwritten | 400 | accent word, food, street | OFL |
| Itim | marker handwriting, cute | 400 | kids, café, accents | OFL |
| Niramit · Krub · Kodchasan | compact, rounded, friendly UI | 200–700 | body in small spaces | OFL |

## Latin headline / body (pair one with a Thai family above when the brand is bilingual; the Thai family carries Thai glyphs via fallback)

| Family | Feel | Pairs well with (Thai) | Licence |
|---|---|---|---|
| Inter | neutral, UI, numbers | Noto Sans Thai · IBM Plex Sans Thai · Kanit | OFL |
| Manrope | modern, geometric, soft | Prompt · Kanit | OFL |
| Space Grotesk | techy, quirky | Bai Jamjuree · Chakra Petch | OFL |
| DM Sans · DM Serif Display | clean / elegant display | Athiti · Pridi | OFL |
| Playfair Display | luxury serif | Taviraj · Pridi | OFL |
| Fraunces | warm, expressive serif | Mitr · Athiti | OFL |
| Lora · Merriweather | readable text serif | Sarabun · IBM Plex Sans Thai | OFL |
| Archivo · Archivo Black | loud, poster, condensed options | Kanit · Bai Jamjuree | OFL |
| Anton · Bebas Neue · Oswald | condensed impact (Latin only, caps) | Kanit 800 for Thai | OFL |
| Nunito · Quicksand | rounded, friendly | Mitr · K2D | OFL |
| Caveat · Kalam · Patrick Hand | handwritten accents | Sriracha · Itim | OFL |
| JetBrains Mono · IBM Plex Mono · Roboto Mono | numbers, code, tabular | any | OFL / Apache |

## Other scripts (starting points; verify coverage)
- Japanese: Noto Sans JP · Noto Serif JP · Zen Kaku Gothic New · M PLUS 1p · Shippori Mincho (OFL)
- Chinese: Noto Sans SC/TC · Noto Serif SC/TC (OFL)
- Korean: Noto Sans KR · Nanum Gothic · Gowun Dodum (OFL)
- Vietnamese: most Latin families above include Vietnamese; check diacritics (Be Vietnam Pro is designed for it)
- Arabic: Noto Sans Arabic · Cairo · Tajawal · Almarai (OFL)
- Devanagari: Noto Sans Devanagari · Poppins (covers Devanagari) · Hind · Mukta (OFL)
- Lao / Khmer / Myanmar: Noto Sans Lao · Noto Sans Khmer · Noto Sans Myanmar (OFL)

## Pairing rules (good practice)
- Two families: one with personality (headline), one quiet (body). Or one family, two weights far apart (300 vs 800).
- Match x-height and width between the Latin and Thai families so mixed lines look even; Inter + Noto Sans Thai, Manrope + Prompt, DM Serif + Pridi are safe matches.
- Numbers in finance / data brands: use a face with tabular figures (Inter, IBM Plex, JetBrains Mono).
- Handwritten and script faces: one word per frame, never body text, never for Thai body.
- Put the Latin family first in the CSS stack when the main language is Latin; put the Thai family first when the main language is Thai (Thai glyphs then render from the intended face; Latin falls to the Thai family's Latin glyphs, which is acceptable only if they look right — check a sample).
- Always ship the stack with a system fallback: `system-ui, -apple-system, "Segoe UI", sans-serif`.
