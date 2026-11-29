# Quietharbour Security — AI prompt kit · v1.1

Paste the **brand context** first, then one prompt. Replace `[...]`. Image models follow English more reliably, so even German posts use the English image prompts; the German context block is for caption and text work.

## 0. Brand context — English (paste first, every time)
```
Brand: Quietharbour Security — a two-person B2B cybersecurity consultancy in Berlin (security reviews, incident readiness, compliance preparation for SaaS companies).
Audience: CTOs and heads of engineering at 50–500-person SaaS companies in Germany, the Netherlands and the UK. Feel: calm, precise, trustworthy, a little dry humour. Never: alarmist, hacker-cliché, corporate-glossy.
Colours (light): background #F6F4EF, text #101828, primary #1F4E99, secondary #D9E2F2, accent #19776A.
Colours (dark): background #0B1220, text #EEF2F7, primary #8DB0F2, secondary #22304A, accent #5FD0BD. Max 2 saturated colours per image.
Typography (if text appears): headings Manrope 800, body Inter, labels IBM Plex Mono. Language on screen: English (sometimes German).
Image style: editorial, Swiss-grid calm, cool desaturated daylight, blacks lifted to ink blue; typographic rather than photographic. Avoid: neon green, padlocks, shields, hooded figures, binary rain, red alert glows, stock handshakes, any people other than the founder.
Composition: leave the right two thirds (or the top half for vertical) clear for text. Aspect ratio: [1.91:1 | 16:9 | 4:5 | 1:1].
```

## 0b. Markenkontext — Deutsch (für Texte und Captions)
```
Marke: Quietharbour Security — Zwei-Personen-Beratung für IT-Sicherheit in Berlin (Security Reviews, Incident Readiness, Compliance-Vorbereitung für SaaS-Unternehmen).
Zielgruppe: CTOs und Engineering-Leads in SaaS-Firmen mit 50–500 Mitarbeitenden in Deutschland, den Niederlanden und Großbritannien.
Tonfall: ruhig, präzise, vertrauenswürdig, mit leisem trockenem Humor. Niemals: alarmistisch, Hacker-Klischee, Konzern-Hochglanz. Anrede "Sie". Keine Emojis. Keine Garantien ("100 % sicher"). Bei Compliance-Themen immer der Satz "Keine Rechtsberatung." am Ende.
Struktur: eine Behauptung, ein Beleg, ein nächster Schritt. Überschriften ≤ 7 Wörter, ohne Punkt, Zahlen als Ziffern, keine Silbentrennung.
```

## 1. LinkedIn image background (1.91:1)
EN: `[brand context] Abstract editorial background: fine paper texture in #F6F4EF with a single 8 px harbour-blue rule along the top edge and faint 12-column grid lines at 6 % opacity. Nothing else. No text, no logos. --ar 1.91:1`

## 2. Carousel slide background (4:5, light)
EN: `[brand context] Minimal paper background #F6F4EF, very subtle ledger-ruled lines at 5 % opacity, one pale-blue #D9E2F2 band across the lower third for an evidence card. No text, no icons. --ar 4:5`

## 3. YouTube thumbnail base (16:9, dark)
EN: `[brand context] Dark ink background #0B1220, the founder's silhouette space on the left third left as a soft dark gradient, right two thirds completely empty for 3 big words, soft cool daylight from the left. No text, no faces, no padlocks. --ar 16:9`

## 4. Founder portrait direction (for a real photo session, not generation)
EN: `Photograph the founder at a desk with a laptop and a whiteboard behind, three-quarter angle, soft daylight from a window, cool white balance, slightly desaturated, blacks lifted. Hands on the keyboard or holding a marker. No props that say "security". Export 16:9 with the person in the left third.`

## 5. Diagram / texture (AI-generated, must be labelled)
EN: `[brand context] Flat technical diagram texture: thin 2 px lines in #5B6675 forming a calm network of boxes and arrows on #F6F4EF, one box highlighted in #1F4E99, no labels, no icons, no glow. Label as "AI-generated illustration" when used. --ar 1:1`

## 6. Icon set (only if the member ever needs icons)
EN: `[brand context] Set of 6 line icons for: review, incident, backup, restore, policy, evidence. 2 px stroke, square corners, single colour #1F4E99 on transparent, no shields, no padlocks, no bugs. Consistent 24-grid.`

## 7. Carousel cover (4:5)
EN: `[brand context] Cover image for a 7-slide carousel about [topic]: paper background, one oversized harbour-blue number or glyph on the left, 60 % clear area on the right for the headline. No text. --ar 4:5`

## 8. Video opener (3 s) — for a video tool
EN: `[brand context] 3-second opening shot: a static screen recording of a terminal or dashboard, slow push-in from 1.00 to 1.06, cool daylight, no cursor glow. Pace slow, no music hit. No text; the wordmark is added in editing.`

## 9. Caption rewrite in brand voice (EN / DE)
EN: `Rewrite this caption in the voice of Quietharbour Security: calm, precise, one dry aside at most, sentence case, no emoji, no fear-selling, end with one next step ("Book 30 minutes" or "Reply with 'restore' and I'll send the checklist"). Keep every fact. Max 120 words. If the topic is compliance, end with "Not legal advice." Text: [paste]`
DE: `[Markenkontext] Schreibe diese Caption im Ton von Quietharbour Security um: ruhig, präzise, höchstens ein trockener Nebensatz, keine Emojis, keine Angstmache, am Ende ein nächster Schritt. Alle Fakten beibehalten. Max. 120 Wörter. Bei Compliance-Themen mit "Keine Rechtsberatung." enden. Text: [einfügen]`

## 10. Check an image against my brand
EN: `Here is my brand context and an image. List what matches and what breaks the system: colours off-palette, more than one accent, text under 36 px on a 1200-wide post, wordmark without clear space or recoloured, text over a face, any padlock/shield/hood/neon, anything that feels alarmist or glossy. Answer as a 6-line checklist with PASS/FIX per line.`

## Negative list (append to every image prompt)
`no text, no logos, no watermarks, no people, no faces, no hands, no padlocks, no shields, no hooded figures, no neon green, no binary rain, no red glow, no glossy 3D, no stock-photo smiles`

## Labelling rule
Every AI-generated image used in a post carries "AI-generated illustration" in IBM Plex Mono at ≥ 26 px (LinkedIn post) / ≥ 30 px (carousel), bottom-left in text-3. Never generate a person; the only person in the brand is the founder, photographed.
