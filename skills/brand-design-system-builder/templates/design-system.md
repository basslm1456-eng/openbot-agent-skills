# {{brand_name}} — Design System v{{version}} · {{date}} · direction "{{direction_name}}"

> Status: {{Draft | Confirmed by member}} · source of truth for values: `tokens.json` (if this document and the tokens disagree, the tokens win) · written for a non-designer

## 1. Principles
{{3–5 sentences in the member's own voice: what every post must do, what it must never do}}

## 2. Logo direction & lockup
| | |
|---|---|
| Mark type | {{wordmark / monogram / symbol + word / existing}} |
| Shape family | {{geometric / rounded / organic / sharp}}, stroke {{thin / medium / heavy}} |
| Built from | {{font family + weight, or "existing file"}} |
| Must never look like | {{3 things}} |
| Clear space | {{height of one letter "{{x}}" on every side}} |
| Minimum size | profile {{110}} px circle · watermark {{48}} px · print {{12}} mm |
| Versions | full colour on {{bg roles}} · mono {{text-1}} on light · mono {{bg}} on dark |
| Never | stretch · rotate · recolour outside the roles · add effects · place on busy photo without scrim |
| Files | {{logo/… or "none yet — draft SVG is AI-generated and not final"}} |

## 3. Colour
| Role | Hex | Use |
|---|---|---|
| bg | {{#}} | {{}} |
| surface | {{#}} | {{}} |
| text-1 / text-2 / text-3 | {{#}} / {{#}} / {{#}} | {{}} |
| primary | {{#}} | {{}} |
| on-primary | {{#}} | text on primary |
| secondary | {{#}} | {{}} |
| accent | {{#}} | {{}} |
| success / warning / danger | {{#}} / {{#}} / {{#}} | {{}} |
| scrim | {{rgba}} | text on photos |

**Contrast pairs (measured)**
| Use | Text | Background | Ratio | Min | Result |
|---|---|---|---|---|---|
| {{body on bg}} | text-1 | bg | {{x.x}} | 4.5 | {{PASS}} |
| {{…}} | | | | | |

Rules: one primary carries the brand · ≤ 2 accents · ≤ 3 saturated colours per frame · colour is never the only carrier of meaning (add icon or label) · {{dark variant note}}

## 4. Typography
| Role | Family | Weights | Scripts | Licence |
|---|---|---|---|---|
| Heading | {{}} | {{}} | {{}} | {{OFL}} |
| Body | {{}} | {{}} | {{}} | {{OFL}} |
| Numbers (optional) | {{}} | {{}} | | |

CSS stack: `{{"Heading", "Body", system-ui, sans-serif}}`

**Size scale (px)**
| Role | 1080-wide social | 1280×720 thumbnail | Document (pt) |
|---|---|---|---|
| hook / display | {{}} | {{}} | {{}} |
| headline | {{}} | {{}} | {{}} |
| title | {{}} | — | {{}} |
| body | {{}} | — | {{}} |
| label / badge | {{}} | {{}} | {{}} |
| caption bar | {{}} | — | — |
| number | {{}} | — | — |

Line-height {{}} · letter-spacing {{}} · case {{}} · {{script rules, e.g. Thai: line-height ≥ 1.4, no letter-spacing, top padding ≥ 0.25 em, render through Chrome/HTML only}}

## 5. Spacing & layout
Base {{8}} px · steps {{8 / 16 / 24 / 32 / 48 / 64 / 96}} · radius {{sm / md / lg / pill}} · shadow {{}} · border {{}}
| Format | Canvas | Margin | Safe area (top / bottom / left / right) | Columns |
|---|---|---|---|---|
| {{story-reel}} | 1080×1920 | {{}} | {{220 / 420 / 60 / 120}} | {{4, gutter 24}} |
| {{feed-portrait}} | 1080×1350 | {{}} | {{}} | {{}} |

## 6. Components
| Component | Size / font | Colour roles | Radius · padding | Notes |
|---|---|---|---|---|
| Headline block | {{}} | {{}} | {{}} | {{}} |
| Body block | | | | |
| Label / badge | | | | |
| Button / CTA | | | | |
| Card | | | | |
| Quote | | | | |
| Number / stat | | | | |
| Caption bar (video) | | | | |
| Logo placement | | | | |
| Handle / hashtag line | | | | |

## 7. Image & photo style
Subject {{}} · framing {{}} · light {{}} · grade in words {{}} · avoid {{}} · text on photos: {{scrim rule}} · illustration / icon style {{}} · AI images: {{label rule + prompt suffix}}

## 8. Motion (video)
Pace {{slow / medium / fast}} · easing "{{in words}}" = `{{cubic-bezier(...)}}` · enter {{}} ms · exit {{}} ms · stagger {{}} ms · text animates by {{word / line}} · transitions allowed {{}} · logo sting {{}} ms · captions {{style}} · music mood {{}}

## 9. Voice on screen
Headlines {{case, max words}} · emoji {{rule}} · handle {{placement}} · every post includes {{must_include}}

## 10. Changelog
- v{{version}} · {{date}} · {{what changed}} · asked by member
