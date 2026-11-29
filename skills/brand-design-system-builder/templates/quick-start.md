# {{brand_name}} — Quick start (one page) · v{{version}}

## Your 5 colours
| | Hex | Use it for |
|---|---|---|
| Background | {{#}} | {{}} |
| Text | {{#}} | {{}} |
| Primary | {{#}} | {{the one colour that says "us"}} |
| Secondary | {{#}} | {{}} |
| Accent | {{#}} | {{one small thing per post}} |

## Your 2 fonts
- Headlines: **{{heading font}}** {{weight}} — {{where to download, licence}}
- Body: **{{body font}}** {{weight}}

## 3 do · 3 don't
| Do | Don't |
|---|---|
| {{}} | {{}} |
| {{}} | {{}} |
| {{}} | {{}} |

## Make a post in 5 steps
1. Open `templates/{{format}}-{{variant}}.html` in Chrome.
2. Change the words marked `data-edit="text"` (keep the headline ≤ {{n}} words).
3. Swap the photo URL in `--photo` (or drop the photo and keep the colour background).
4. Add `?guides=1` to the address and check nothing crosses the dashed box.
5. Export at 100 % (screenshot or headless Chrome) and post. Caption goes in the app.

## Where everything is
```
brand/{{slug}}/
  brand-brief.md · brand-brief.json   what we agreed
  design-system.md                    the full rules
  tokens.json · tokens.css            every colour / size / spacing (edit here, not in templates)
  templates/                          one editable HTML per format
  prompt-kit.md                       prompts for AI images and captions
  quick-start.md                      this page
  ASSUMPTIONS.md · CHANGELOG.md
```

## Before you post — 10-second check
- [ ] Headline readable when the phone is at arm's length (≥ {{body px}} px body on 1080)
- [ ] Colours come from the 5 above, nothing new
- [ ] One accent per post, not three
- [ ] Logo has clear space and is not stretched
- [ ] Text sits on a scrim or a solid band, never on a face
- [ ] Nothing in the top {{}} px / bottom {{}} px of a Story or Reel
- [ ] {{must_include}} is on the post
- [ ] Thai text: nothing clipped at the top (tone marks visible)
- [ ] AI-generated image? Label it as the system says
- [ ] Same font as yesterday (consistency is the brand)
