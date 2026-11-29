# Platform sizes, safe areas and minimum text — reference (2026-10)

Platforms change their UI; treat the safe areas as conservative good practice and say so when a member asks. Sizes are pixels. `id` is what `brand-brief.json › platforms[].formats` and `tokens.json › safe_area` use.

## Canvas sizes

| id | Where | Size | Ratio | Notes |
|---|---|---|---|---|
| `feed-square` | Instagram · Facebook · LinkedIn · X | 1080×1080 | 1:1 | Shows full in most feeds |
| `feed-portrait` | Instagram · Facebook · Threads | 1080×1350 | 4:5 | Largest feed footprint; crops to 1:1 on profile grid (keep centre 1080×1080 meaningful) |
| `story-reel` | IG Story/Reel · TikTok · YouTube Shorts · FB Story · LINE VOOM | 1080×1920 | 9:16 | UI overlays top and bottom; see safe area |
| `carousel` | Instagram · LinkedIn (PDF) | 1080×1350 (IG) · 1080×1350 or 1080×1080 (LI) | 4:5 / 1:1 | Same size on every slide; first slide is the hook |
| `yt-thumbnail` | YouTube | 1280×720 | 16:9 | Seen at ~160 px wide in lists; ≤ 4 words |
| `yt-banner` | YouTube channel art | 2560×1440 | 16:9 | Only the centre 1546×423 is safe on every device |
| `li-post` | LinkedIn link/image post | 1200×627 | ~1.91:1 | Also used by Facebook link previews (1200×630) |
| `x-post` | X image post | 1600×900 | 16:9 | 1080×1080 also fine |
| `profile` | Every platform | 1000×1000 (export 400–800) | 1:1 | Shown as a circle: keep the mark inside the inner 70 % circle |
| `cover-fb` | Facebook page cover | 1640×624 (shows 820×312) | ~2.63:1 | Mobile crops the sides: keep content inside the centre 1200×624 |
| `cover-li` | LinkedIn page/profile banner | 1584×396 | 4:1 | Profile picture overlaps bottom-left on personal profiles |
| `line-rich` | LINE OA rich message | 1040×1040 | 1:1 | Also 1040×520 half |
| `line-card` | LINE card message | 1024×1024 or 1024×768 | 1:1 / 4:3 | |
| `web-og` | Website share image | 1200×630 | 1.91:1 | |
| `print-a4` | Menu, flyer | 2480×3508 @300 dpi | A4 | Needs CMYK-safe colour note; 3 mm bleed |
| `print-card` | Name card | 1063×650 @300 dpi (90×55 mm) | | 3 mm bleed |

## Safe areas (keep text, logo, CTA inside)

| id | Top | Bottom | Left | Right | Why |
|---|---|---|---|---|---|
| `story-reel` 1080×1920 | 220 | 420 | 60 | 120 | Username/progress bar on top; caption, music, buttons on bottom; like/share column on the right |
| `feed-square` 1080×1080 | 60 | 60 | 60 | 60 | Breathing room; nothing overlays |
| `feed-portrait` 1080×1350 | 60 | 60 | 60 | 60 | Keep the central 1080×1080 self-explaining (profile grid crop) |
| `carousel` | 72 | 72 | 72 | 72 | Dots/arrows sit outside the image on most apps; extra margin keeps slides calm |
| `yt-thumbnail` 1280×720 | 40 | 120 | 40 | 40 | Duration badge bottom-right; "watched" bar bottom |
| `yt-banner` 2560×1440 | centre 1546×423 only | | | | TV shows all; phone shows the centre strip |
| `li-post` 1200×627 | 40 | 40 | 40 | 40 | |
| `profile` 1000×1000 | circle, inner 70 % | | | | Corners are cut |
| `cover-fb` 1640×624 | 40 | 40 | 220 | 220 | Mobile side crop |

## Minimum text sizes (readable on a phone held at arm's length)

| Canvas | Headline | Body | Label / badge | Caption bar | Max words per line |
|---|---|---|---|---|---|
| 1080-wide (feed, story, carousel) | 72–120 | ≥ 40 | ≥ 28 | ≥ 32 | 5–6 Thai words / 6–7 Latin |
| 1280×720 thumbnail | ≥ 90, ≤ 4 words | avoid | ≥ 36 | — | 2–3 |
| 1200×627 LinkedIn | ≥ 64 | ≥ 32 | ≥ 24 | — | 6 |
| 2560×1440 banner (centre strip) | ≥ 110 | ≥ 48 | — | — | 5 |
| Print A4 (pt) | ≥ 24 | ≥ 10 | ≥ 8 | — | 10–12 |

Rules of thumb
- Thai, Lao, Khmer, Devanagari and similar scripts: line-height ≥ 1.4 (tone marks and stacked vowels), no letter-spacing, keep ≥ 0.25 em top padding in every text box (clipping cuts marks), never use `overflow:hidden` tight on a text box.
- CJK: line-height ≥ 1.5, headline ≤ 12 characters per line at 1080 wide.
- Arabic / Hebrew: right-to-left layout mirror; align logo and CTA accordingly.
- All caps only for Latin labels ≤ 3 words; never for Thai (no case) or long sentences.
- Contrast: body ≥ 4.5:1 · large display (≥ 72 px at 1080 or bold ≥ 56 px) ≥ 3:1 · UI chrome ≥ 3:1.
- Text on photos: always on a scrim (gradient 0 → 55–70 % black or brand-dark) or a solid band; never on faces or busy texture.
- A post is read for ~1.7 s in a feed: one message per frame, one colour accent per frame.
