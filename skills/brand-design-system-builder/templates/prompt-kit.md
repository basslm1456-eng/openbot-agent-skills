# {{brand_name}} — AI prompt kit · v{{version}}

Paste the **brand context** first, then one prompt. Prompts are given in {{member_language}} and in English (image models follow English more reliably). Replace `[...]`.

## 0. Brand context (paste first, every time)
```
Brand: {{brand_name}} — {{one-line business}}.
Audience: {{who}}. Feel: {{word_1}}, {{word_2}}, {{word_3}}. Never: {{never_feel}}.
Colours: background {{#}}, text {{#}}, primary {{#}}, secondary {{#}}, accent {{#}}. Max 3 saturated colours per image.
Typography (if text appears): headings {{heading font}} {{weight}}, body {{body font}}. Language on screen: {{language}}.
Image style: {{subject · framing · light · grade in words}}. Avoid: {{avoid list}}.
Composition: leave the {{top/bottom/left}} {{%}} clear for text. Aspect ratio: [9:16 | 4:5 | 1:1 | 16:9].
```

## 1. Feed image (4:5)
{{member_language}}: {{...}}
EN: `[brand context] A [subject] photographed [framing], [light], [grade]. Negative space on the [side] for a headline. No text, no logos, no watermarks. --ar 4:5`

## 2. Story / Reel background (9:16)
EN: `[brand context] Vertical background for a short video: [subject or abstract texture], soft focus, low detail in the centre third so captions stay readable, colours only from the brand palette. No text. --ar 9:16`

## 3. YouTube thumbnail base (16:9)
EN: `[brand context] 16:9 scene, one clear subject on the [left/right] third, strong [light] contrast, empty [other] side for 3 big words. No text. --ar 16:9`

## 4. Product / service shot
EN: `[brand context] [product] on [surface], [light], [props ≤ 2], background in {{bg hex}}, shallow depth of field, hero angle. --ar 1:1`

## 5. Pattern / texture for backgrounds
EN: `[brand context] Seamless subtle pattern made of [motif], two colours only: {{bg}} and {{surface}}, very low contrast so text on top stays readable, flat, no gradients. --tile`

## 6. Icon set
EN: `[brand context] Set of 6 simple icons for [topics], one style: [line / filled], {{stroke}} px stroke, rounded corners {{yes/no}}, single colour {{primary}} on transparent, consistent size. No text.`

## 7. Carousel cover
EN: `[brand context] Bold cover image for a swipe post about [topic], subject on the [side], 40 % clear area for a headline, colours from palette, feels {{word_1}}. --ar 4:5`

## 8. Video opener (3 s) — for a video tool
EN: `[brand context] 3-second opening shot: [subject] [action], camera [push-in slow], [light], grade [words]. Pace {{pace}}. No text; logo is added in editing.`

## 9. Caption rewrite in brand voice
{{member_language}}: {{...}}
EN: `Rewrite this caption in the voice of {{brand_name}}: {{voice words}}, {{sentence length}}, emoji rule: {{rule}}, always end with [CTA]. Keep facts unchanged. Max [n] words. Text: [paste]`

## 10. Check an image against my brand
EN: `Here is my brand context and an image. List what matches and what breaks the system: colours off-palette, text too small for a phone, logo without clear space, text over a face, more than one accent, anything that feels {{never_feel}}. Answer as a 6-line checklist.`

## Negative list (append to every image prompt)
`no text, no logos, no watermarks, no extra fingers, no distorted faces, no {{avoid_1}}, no {{avoid_2}}, no neon unless brand palette, no stock-photo smiles`

## Labelling rule
Every AI-generated image used in a post is labelled "{{ai_label}}" in {{position}} at ≥ {{28}} px, and never shows a real person's likeness without consent.
