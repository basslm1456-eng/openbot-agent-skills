# Sample run 02 — Quietharbour Security (English · Short path · dark + light)

Fictional member. Everything below is invented to exercise the skill. **AI** = the skill, **Member** = the fictional founder. Files referenced live in `output/`.

---

### Stage 0 · Hello + Round S

**Member:** We're a two-person security consultancy in Berlin. We have a wordmark we like but our LinkedIn looks like three different companies. Can you build us a proper brand system?

**AI:** Yes. Here is how this works: I ask a few short questions in rounds, you can skip any ("skip" is fine), then I show you three different looks to choose from, and build the full system, templates and a prompt kit from the one you pick. Since you already have a wordmark, we take the short path.

1. Paste or describe what you have: the wordmark, any colours or fonts you use, a couple of recent posts.
2. What must stay exactly as it is, and what are you open to changing?
3. Which platforms and formats do you want templates for? (for example LinkedIn image post, carousel, YouTube thumbnail, banner, profile picture)
4. What bothers you about the current look?
5. Which language(s) do you post in?

**Member:**
1. Wordmark: "quietharbour" in lower case, a geometric sans, always one colour. No file handy right now, I can export an SVG later. No fixed colours — we've used blue, black and a green at various times. Fonts: whatever LinkedIn gives us. Posts: text-only mostly.
2. Keep the wordmark exactly. Everything else can change.
3. LinkedIn image posts, LinkedIn carousels, YouTube thumbnails and a YouTube banner. Profile picture too, I suppose.
4. It looks like three companies. And the one time we used an image it was a stock padlock. Never again.
5. English. Some posts in German.

### Stage 1 · Gap questions (Round B/C/D only where the assets leave a gap)

**AI:** Clear. Five more and we are done asking.

1. Pick 3–4 words for how the brand should feel (warm · bold · calm · playful · premium · trustworthy · precise · friendly · serious · minimal…).
2. What should a CTO feel 2 seconds after seeing a post — and what should it never feel like?
3. Name 1–2 looks you like (any industry) and 1–2 you don't, with a few words why.
4. Dark look, light look, or both? Stories and video are watched on dark UI; the LinkedIn feed is light.
5. Anything that must appear on every post, or that you must avoid for legal or personal reasons?

**Member:**
1. Calm, precise, trustworthy. And a little dry humour — we're not a bank.
2. "These people know, and they're not trying to scare me." Never alarmist, never hacker-cliché, never corporate-glossy.
3. Like: a Swiss-style editorial newsletter look — grid, white space, one typeface doing the work. And engineering blogs with monospaced accents; feels like it was written by someone who reads logs. Dislike: neon green on black (hacker theatre), padlock and shield icons (say nothing), stock photos of hooded figures.
4. Both. We prefer dark — our YouTube explainers are watched on dark — but LinkedIn is light, so we need both.
5. The wordmark on everything. On compliance posts a line "Not legal advice." Avoid: images of real people other than me (the founder). No red alarm glows. No guarantees like "100 % secure".

**AI:** Two quick ones, skip if you like: who is the audience exactly, and what do you want them to do after a post? Also: price level and whether anything gets printed?

**Member:** CTOs and heads of engineering at 50–500-person SaaS companies — Germany, the Netherlands, the UK. We want them to book a call, I guess. Skip the price and print questions.

### Stage 2 · Brief → confirm

**AI:** Here is the brief. Four items you skipped are marked as assumptions. → `output/brand-brief.md`

*(brief as in the file: business · audience · languages · platforms and formats incl. YouTube banner · content type · personality · feel/never · values · likes/dislikes · existing wordmark kept · must include / must avoid · light/dark both · assumptions: premium, book a 30-minute call, founder makes posts, no print)*

Correct, or change anything?

**Member:** Yes — one change: swap "YouTube banner" for "profile picture", we don't need a banner yet. Otherwise correct.

**AI:** Done: formats are now LinkedIn post, carousel, profile picture and YouTube thumbnail. Brief v1.1 confirmed. → `output/brand-brief.json`

### Stage 3 · Three directions

**AI:** Three clearly different looks. All keep your wordmark untouched. Full table in `output/directions.md`.

**1 · Harbour Ledger** — a well-set audit report. Paper `#F6F4EF` · ink `#101828` · harbour blue `#1F4E99` · pale blue `#D9E2F2` · amber `#B8730A` as the one accent. Dark set: ink `#0B1220` with `#8DB0F2` blue. Fonts: Manrope 800 headings, Inter body, IBM Plex Mono labels (all OFL, cover German). Why: your two likes in one — the Swiss grid gives calm, the mono labels give "reads logs" credibility. Best for carousels and link posts; dark set carries thumbnails.

**2 · Cold Press** — warm, literary, light-first. Cream `#FBF7F0` · `#1C1A17` · terracotta `#B5472B` · stone `#E7DFD2` · olive `#5F6B3A`. Fonts: Fraunces headings, Inter body, JetBrains Mono numbers (OFL). Why: your dry humour lands well in a serif, and warmth separates you from every blue-grey vendor. Trade-off: light only; weakest on thumbnails.

**3 · Signal Grid** — louder, type-led, dark. Ink `#0A0D14` · `#F2F4F8` · cobalt `#2F6BFF` · slate `#1C2433` · off-white `#E8E3D6`. Fonts: Space Grotesk headings, IBM Plex Mono body (OFL). Why: "show the evidence" made literal. Trade-off: closest to the hacker edge you want to avoid; mono body reads slowly on LinkedIn.

Pick one, mix two, or want a different angle?

**Member:** Harbour Ledger. Keep the wordmark as it is. One tweak: amber reads like a warning light in our world — can the accent be something cooler?

**AI:** Yes. Accent becomes sea-glass teal: `#19776A` on light (4.91:1 on paper), `#5FD0BD` on dark (10.02:1 on ink). Teal stays "one small thing per post" — the word "evidence", a tag, an underline. Building now.

### Stage 4 · System

**AI:** The system is built. → `output/design-system.md` (10 sections) · `output/tokens.json` + `tokens.css`
- Two colour sets: light for the LinkedIn feed and documents, dark for thumbnails and video. 21 text/background pairs measured, all ≥ 4.5:1 (table in §3).
- Type: Manrope 800 / Inter / IBM Plex Mono, with a size scale per canvas and a German rule (no hyphenated headlines).
- Max 2 saturated colours per frame; severity colours only inside evidence tables.
- Logo: usage rules for your existing wordmark; the "q" alone is the profile monogram with one teal dot.
- Motion for talking-head and screen recordings: slow, no overshoot, 360 ms in / 220 ms out, text by line, 6-second push-in on static screens.

### Stage 5 · Templates

**AI:** Four editable templates, exact sizes, tokens at the top, every editable thing marked `data-edit`: → `output/templates/`
- `li-post-insight.html` 1200×627, light
- `yt-thumbnail.html` 1280×720, dark, founder photo slot on the left third
- `carousel-slide.html` 1080×1350, dark by default, light with `data-theme="light"`
- `profile.html` 1000×1000, monogram inside the circle crop
Rendered previews with safe-area guides are in `output/preview/`; `render-previews.py` exports all of them in one command.

### Stage 6 · Guide + checklist

**AI:** → `output/quick-start.md` — the 5 colours, the fonts, 3 do / 3 don't, a 5-step post recipe and a 10-second pre-post check.

### Stage 7 · Prompt kit

**AI:** → `output/prompt-kit.md` — brand context in English and German, 10 prompts, a negative list, and the AI-image label rule (never a generated person).

Folder tree, checklist result and assumptions: see `NOTES.md` and `output/ASSUMPTIONS.md`. Want any element changed?

### Stage 8 · Revision

**Member:** One thing. The carousel on LinkedIn sits in a light feed and the dark slides look like a different company again. Make the carousel light; keep thumbnails dark.

**AI:** Done. The carousel uses the light set; thumbnails and video stay dark. Nothing else changed. Version 1.0 → 1.1, one line in `output/CHANGELOG.md`, `tokens.json › meta.version` = 1.1, light preview re-rendered (`preview/carousel-slide-light.png`). Contrast unchanged (the light pairs were already in the table).

**Member:** Good. That's it for now.
