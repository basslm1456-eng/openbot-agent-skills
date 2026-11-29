# Marrowfield Social — AI prompt kit · v1.0 · 2026-10-31

Paste the **brand context** first, then one prompt. Your posting language is English, so the prompts are in English (image models follow English best); a Portuguese brand-context block is included for Portuguese-speaking tools and teammates. Replace everything in `[...]`. Every value comes from `tokens.json`.

Most of your posts are type-only, team photos or client screenshots — so you will use the **text prompts** (1, 8, 9) far more than the image ones. The system expects no AI images in normal use; when you do use one, follow the labelling rule at the end.

## 0. Brand context — English (paste first, every time)
```
Brand: Marrowfield Social — 12-person social media agency in Lisbon: strategy, content and paid social for DTC fashion and food brands in Portugal, Spain and the UK.
Audience: founders and marketing heads at DTC fashion and food brands; people we want to hire.
Feel: bold, witty, sharp. Never: corporate, growth-hacker with rocket emojis, pastel template-y.
Colours: background black #0A0A0A, text off-white #F2F2EE, primary acid lime #C8FF3D, secondary white #FFFFFF, accent signal orange #FF4F1F. Max 2 saturated colours per image (lime + orange). Lime is never text on a light background. Orange appears once per piece, as one small element.
Paper set (case-study carousel only): background warm paper #F4F1E8, text ink #121212, lime only as a highlighter block, orange only as a badge fill.
Typography (if text appears): headings Anton 400, ALL CAPS, max 6 words; body Archivo 400/600, sentence case. Language on screen: English (sometimes Portuguese). No emoji.
Image style: real team at work, tight off-centre crops, one subject, hard daylight or direct flash, high contrast, blacks crushed to #0A0A0A, saturation slightly down, no colour cast, no lime tint on photos. Avoid: stock photos of people laughing at laptops, blue gradients, pastels, bokeh or dreamy blur, soft glow, client logos, emojis.
Composition: leave the [left half / bottom 40 %] clear for huge type. Sharp corners only, no rounded shapes, no shadows. Aspect ratio: [4:5 | 9:16 | 16:9 (1200×627)].
```

## 0-PT. Contexto de marca — Português (colar primeiro)
```
Marca: Marrowfield Social — agência de redes sociais de 12 pessoas em Lisboa: estratégia, conteúdo e paid social para marcas DTC de moda e alimentação em Portugal, Espanha e Reino Unido.
Público: fundadores e responsáveis de marketing de marcas DTC de moda e alimentação; pessoas que queremos contratar.
Sensação: ousada, com humor, afiada. Nunca: corporativa, "growth-hacker" com emojis de foguetão, pastel de template.
Cores: fundo preto #0A0A0A, texto branco-sujo #F2F2EE, principal lima ácido #C8FF3D, secundária branco #FFFFFF, destaque laranja sinal #FF4F1F. Máximo 2 cores saturadas por imagem (lima + laranja). O lima nunca é texto sobre fundo claro. O laranja aparece uma vez por peça, como um elemento pequeno.
Conjunto papel (só no carrossel de casos de estudo): fundo papel quente #F4F1E8, texto tinta #121212, lima só como bloco marcador, laranja só como preenchimento de etiqueta.
Tipografia (se houver texto): títulos Anton 400, TUDO EM MAIÚSCULAS, máximo 6 palavras; corpo Archivo 400/600, em frase. Língua no ecrã: inglês (às vezes português). Sem emojis.
Estilo de imagem: equipa real a trabalhar, enquadramentos apertados e descentrados, um só sujeito, luz do dia dura ou flash direto, alto contraste, pretos fechados em #0A0A0A, saturação ligeiramente reduzida, sem dominante de cor, sem tom lima nas fotos. Evitar: fotos de banco de imagens com pessoas a rir para o portátil, gradientes azuis, pastéis, bokeh ou desfoque de sonho, brilho suave, logótipos de clientes, emojis.
Composição: deixar [a metade esquerda / os 40 % inferiores] livres para tipografia enorme. Só cantos vivos, sem formas arredondadas, sem sombras. Proporção: [4:5 | 9:16 | 16:9 (1200×627)].
```

## 1. Type-only hook — headline options (text model)
Most feed posts are words on black. Ask for the words, not a picture.
EN: `[brand context] Write 10 headline options for a type-only Instagram post about [topic]. Rules: ALL CAPS, max 6 words (max 4 if it is the hook), one idea and one punch each, witty beats clever, no exclamation marks, no emoji, no corporate words (leverage, synergy, scale), no guarantee wording (will double, 100 % growth). Mark the one or two words I should set in lime. Then give a 1-line body (max 14 words, sentence case) for each.`

## 2. Reel / Story cover background (9:16)
EN: `[brand context] Vertical 9:16 background for a Reel cover: [the team's desk / a Lisbon street / a black studio wall], hard flash light, high contrast, black background, almost no detail in the top 220 px and bottom 420 px so the headline and caption stay readable, nothing in the right 120 px. No text, no logos, no people laughing. --ar 9:16`

## 3. Case-study carousel background (paper set, 4:5)
EN: `[brand context, paper set] 4:5 page background that looks like warm uncoated paper #F4F1E8, very flat, faint paper grain only, no gradients, no vignette, no objects — a client screenshot will be placed on a white card with a thin ink border in the centre, so keep the whole surface plain. No text. --ar 4:5`

## 4. Team photo direction (for a photographer or an image model)
EN: `[brand context] Photo brief: one person from a small Lisbon agency at work — [typing / on a call / pinning a printout], shot tight and off-centre, from [slightly below / straight on], direct on-camera flash or hard window light, high contrast, blacks fully black, background plain and dark or a plain wall, no lime light, no laptop smiles, no posed laughing, no latte. Leave the bottom 40 % plain for a dark fade and a headline. Real person, real desk. --ar 4:5`

## 5. Pattern / texture for black backgrounds
EN: `[brand context] Seamless subtle texture for a black background: [fly-poster paper grain / matte concrete / torn paper edge], two values only, black #0A0A0A and #1C1C1A, very low contrast so lime type stays readable on top, completely flat, no gradients, no lime, no orange, no shapes. --tile`

## 6. Icon set (only if you decide to add icons — v1.0 has none)
The system is type and blocks only; `design-system.md` §7 says no icons in v1.0. If you ever add them, keep them to this and ask for a system update first.
EN: `[brand context] Set of 6 simple icons for [strategy, content, paid, reporting, hiring, contact], one style: line, 2 px stroke, sharp corners (no rounded corners, no circles as frames), single colour lime #C8FF3D on transparent (ink #121212 for the paper set), same size, same optical weight. No text.`

## 7. LinkedIn hiring image base (lime-flood, 1200×627)
EN: `[brand context] 1200×627 flat image: the entire frame is acid lime #C8FF3D, nothing else — no texture, no gradient, no objects. Black type will be added on top. (Hiring posts are the only place the lime floods the frame; never add orange here.) --ar 1200:627`

## 8. Caption rewrite in the Marrowfield voice (text model)
EN: `Rewrite this caption in the voice of Marrowfield Social: bold, witty, sharp — one idea, one punch. Short sentences. Sentence case. No emoji at all. No exclamation marks. No corporate words (leverage, synergy, unlock, scale). No guarantees or promised results. Never name a client or quote a client's number unless the text I paste already marks it "permission on file". Keep every fact unchanged. Max [n] words. End with [book a call / apply / read the case study]. Then give the same caption in European Portuguese, same rules, accents kept in caps (NÃO, AÇÃO). Text: [paste]`
PT (se o original for em português): `Reescreve esta legenda na voz da Marrowfield Social: ousada, com humor, afiada — uma ideia, um golpe. Frases curtas. Sem emojis. Sem pontos de exclamação. Sem palavras corporativas. Sem garantias de resultados. Nunca nomeies um cliente nem cites números de um cliente sem a marca "autorização arquivada" no texto. Mantém todos os factos. Máximo [n] palavras. Termina com [marcar uma chamada / candidatar-se]. Texto: [colar]`

## 9. Check this image against my brand
EN: `Here is my brand context and an image. Answer as a 10-line checklist, pass or fail each: 1) only black #0A0A0A, off-white #F2F2EE, lime #C8FF3D, white #FFFFFF, orange #FF4F1F (or the paper set on a carousel); 2) lime is not text on a white or paper background; 3) exactly one orange element, or none; 4) headline is ALL CAPS, max 6 words, body at least 40 px on 1080 (36 px on 1200×627); 5) the fonts are Anton and Archivo only; 6) @marrowfield is bottom-left; 7) the wordmark is bottom-right with clear space, in one of its four colour versions, not stretched; 8) no client logo or number visible, no "guaranteed results" wording, no emoji; 9) text is not on a face and nothing sits in the Story top 220 px / bottom 420 px; 10) nothing feels corporate, rocket-emoji growth-hacker, or pastel template-y. List what to change.`

## 10. Video opener (3 s) — for a video tool
EN: `[brand context] 3-second opening: black #0A0A0A frame, one word in acid lime Anton caps snaps in word by word (0.26 s in, hard snap, no bounce, no overshoot), then the whole frame flips black-to-lime in 0.12 s with black type. Cuts only — no zoom punch, no glitch, no flash, no blur. No music ramp, no riser, no whoosh. The wordmark is added in editing.`

## Negative list (append to every image prompt)
`no text, no logos, no watermarks, no blue gradients, no gradients at all, no rockets, no rocket emojis, no emoji, no pastel colours, no stock photo of people laughing at a laptop, no posed smiles, no bokeh, no dreamy blur, no soft glow, no lime tint on photos, no violet, no neon other than #C8FF3D, no rounded corners, no drop shadows, no extra fingers, no distorted faces, no client logos`

## Labelling rule
Every AI-generated image used in a post is labelled **"Image: AI-generated"** at **28 px** in grey `#A3A39C` (text-3; on the paper set `#5C5B55`), **bottom-right inside the safe area**, and never shows a real person's likeness without consent. The only prompt suffix the system allows for AI images: `hard flash light, high contrast, black background, no people laughing, no gradients`.
