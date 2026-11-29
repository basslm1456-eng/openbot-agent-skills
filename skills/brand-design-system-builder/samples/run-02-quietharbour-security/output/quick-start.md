# Quietharbour Security — Quick start (one page) · v1.1

## Your 5 colours (light set — LinkedIn feed)
| | Hex | Use it for |
|---|---|---|
| Background | `#F6F4EF` | the paper every light post sits on |
| Text | `#101828` | headlines and body |
| Primary | `#1F4E99` | the one colour that says "us": the emphasised phrase, big numbers, the top rule |
| Secondary | `#D9E2F2` | the pale band behind evidence |
| Accent | `#19776A` | one small thing per post: the word "evidence", a tag |

Dark set (thumbnails, video): background `#0B1220` · text `#EEF2F7` · primary `#8DB0F2` · secondary `#22304A` · accent `#5FD0BD`

## Your 2 fonts (+ 1 mono)
- Headlines: **Manrope** 800 — Google Fonts, OFL licence (free, commercial use fine)
- Body: **Inter** 400 / 500
- Labels and evidence lines: **IBM Plex Mono** 500

## 3 do · 3 don't
| Do | Don't |
|---|---|
| One claim + one piece of evidence per post | Put three stats on one slide |
| Leave white space; it reads as confidence | Fill gaps with icons |
| Emphasise one phrase in harbour blue | Use red, padlocks, shields or hoods — ever |

## Make a post in 5 steps
1. Open `templates/li-post-insight.html` (or `carousel-slide.html`, `yt-thumbnail.html`) in Chrome.
2. Change the words marked `data-edit="text"`. Headline ≤ 7 words, sentence case, no full stop.
3. Replace the wordmark placeholder with `logo-wordmark.svg` once; the file remembers it.
4. Add `#guides` to the address and check nothing crosses the dashed box. Remove it before export.
5. Export with `python3 render-previews.py` (writes every PNG into `preview/`) or a 100 % screenshot. Post. Caption and handle go in the LinkedIn text, not on the image.

## Where everything is
```
brand/quietharbour-security/
  brand-brief.md · brand-brief.json   what we agreed
  directions.md                       the three looks and why Harbour Ledger
  design-system.md                    the full rules
  tokens.json · tokens.css            every colour / size / spacing (edit here, not in templates)
  templates/                          li-post-insight · yt-thumbnail · carousel-slide (dark + light) · profile
  preview/                            rendered PNGs, with and without guides
  render-previews.py                  one command to export all templates
  prompt-kit.md                       prompts for AI images and captions (EN + DE)
  quick-start.md                      this page
  ASSUMPTIONS.md · CHANGELOG.md
```

## Before you post — 10-second check
- [ ] Headline ≤ 7 words and readable at phone size (body ≥ 36 px on the LinkedIn post, ≥ 44 px on a carousel)
- [ ] Colours come from the 5 above (or the dark 5), nothing new
- [ ] One accent per post — the teal appears once
- [ ] Wordmark has its clear space (one "q" high) and is one colour
- [ ] Nothing in the thumbnail's bottom 120 px (duration badge) · nothing outside the carousel's 72 px margin
- [ ] Compliance topic? "Not legal advice." is on the image
- [ ] German post? ß and umlauts render; no hyphenated headline
- [ ] Photo? Only the founder; text sits on the scrim, not on the face
- [ ] AI texture? Labelled "AI-generated illustration"
- [ ] Same fonts as yesterday (consistency is the brand)
