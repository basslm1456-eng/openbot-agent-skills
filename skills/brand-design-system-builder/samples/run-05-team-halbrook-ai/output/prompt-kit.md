# Halbrook AI — AI prompt kit · v1.0 · 2026-10-31 · direction "Ruled Ink"

Paste the **brand context** first, then one prompt. Replace `[...]`. The context is given in English (the working language, and the one image models follow best) and in Japanese for the Japan market. Every hex, font and rule below is copied from `tokens.json` — if you change the system, change the block here too.

**One rule before anything else (from `tokens.json › image.ai_rule`):** AI images are allowed **only** for abstract paper / document textures and diagrams. Never people, never faces, never the Ledgerline interface. Real screenshots and real team photos stay real.

## 0. Brand context — English (paste first, every time)
```
Brand: Halbrook AI — Ledgerline, document-understanding software that reads bills of lading, claims forms and invoices for logistics and insurance teams and turns them into checked data.
Audience: operations leaders and CTOs at mid-size logistics and insurance companies in Southeast Asia, Japan and the EU.
Feel: precise, calm, human. Never: sci-fi, hype, glowing brain.
Colours: background paper #F7F4EE, card #EEEAE1, text ink #161B26, labels slate #5C6670, primary deep ink blue #1C2D4F, accent vermilion #C73E1D (one small marker per image, never a fill). Dark set for YouTube only: background #161B26, text #F7F4EE, labels #9AA3AE, accent #E8745A. Max 2 saturated colours: the ink-blue button and one vermilion marker.
Typography (if text appears): headings IBM Plex Sans 600, body IBM Plex Sans 400, Japanese Noto Sans JP, figure labels IBM Plex Mono. Language on screen: English (or Japanese).
Image style: looks like a figure in a scientific journal — flat paper texture, thin 1 px ink rules, small clear labels, lots of empty space, no decoration. Grade: neutral, whites slightly warm, no colour cast, no vignette, no bloom, no grain.
Avoid: any colour gradient, purple, neon, glow, lens flare, robot faces, brains, neural-net lines, circuit boards, sci-fi, people or faces of any kind, product UI, stock handshake or server-room scenes, drop shadows, 3-D mockups, text.
Composition: leave the [left / top] [40–50] % empty for a headline. One vermilion dot or line at most. Aspect ratio: [1200×627 LinkedIn | 4:5 carousel | 16:9 thumbnail | 1200×630 share].
```

## 0-JA. ブランドコンテキスト — 日本語（毎回、最初に貼り付ける）
```
ブランド：Halbrook AI — 製品名 Ledgerline。船荷証券・保険金請求書・請求書を読み取り、物流・保険チーム向けに検証済みデータへ変換する文書理解ソフトウェア。
対象：東南アジア・日本・EU の中堅物流・保険企業のオペレーション責任者と CTO。
印象：正確、落ち着き、人間的。禁止：SF 風、誇張、光る脳。
色：背景 ペーパー #F7F4EE、カード #EEEAE1、文字 インク #161B26、ラベル スレート #5C6670、プライマリ 濃紺インク #1C2D4F、アクセント 朱 #C73E1D（1 画像に小さなマーカー 1 つだけ、塗りつぶし禁止）。YouTube 用ダークセットのみ：背景 #161B26、文字 #F7F4EE、ラベル #9AA3AE、アクセント #E8745A。彩度の高い色は 2 色まで：濃紺インクのボタンと朱のマーカー 1 つ。
文字（入る場合）：見出し IBM Plex Sans 600、本文 IBM Plex Sans 400、日本語 Noto Sans JP（行間 1.5、字間 0、見出しは 1 行 12 文字以内）、図のラベル IBM Plex Mono。画面上の言語：日本語（または英語）。
画像スタイル：学術誌の図のように — 平らな紙の質感、1 px の細いインク罫線、小さく明確なラベル、広い余白、装飾なし。色調：ニュートラル、白はやや暖かく、色かぶり・周辺減光・ブルーム・粒子なし。
禁止：あらゆるグラデーション、紫、ネオン、発光、レンズフレア、ロボットの顔、脳、ニューラルネットの線、回路基板、SF、人物や顔（すべて）、製品 UI、握手やサーバールームのストック写真、ドロップシャドウ、3D モックアップ、文字。
構図：見出し用に [左 / 上] [40〜50] % を空ける。朱の点か線は最大 1 つ。アスペクト比：[1200×627 LinkedIn | 4:5 カルーセル | 16:9 サムネイル | 1200×630 シェア画像]。
```

## 1. LinkedIn insight image — background (1200×627)
EN: `[brand context] Flat background for a LinkedIn post, 1200×627: warm paper #F7F4EE with a faint abstract texture of a stacked shipping document — thin 1 px ink rules, empty table cells, small tick marks — fading to plain paper on the left 50 % where a headline will go. No readable words, no numbers, no logos, no people. One 12 px vermilion dot on a rule, right side. --ar 1200:627`
JA: `[ブランドコンテキスト] LinkedIn 投稿用の平らな背景、1200×627：ペーパー #F7F4EE に、積み重ねた船積書類の薄い抽象的な質感 — 1 px の細いインク罫線、空の表のセル、小さな目盛り — 左 50 % は見出し用に無地のペーパーのまま。読める文字・数字・ロゴ・人物なし。右側の罫線上に朱の点を 1 つ（12 px）。`

## 2. Carousel cover (4:5, paper or dark)
EN: `[brand context] Cover image for a swipe post about [topic], 1080×1350. A single diagram element — [one horizontal rule with three labelled ticks | one empty table with hairlines | one outlined document shape] — drawn in 1 px ink on paper #F7F4EE, placed in the bottom 40 %; the top 60 % is plain paper for the headline. One vermilion marker only. No text, no people. --ar 4:5` · Dark version: swap paper for `#161B26` and ink for `#F7F4EE`, vermilion becomes `#E8745A`.
JA: `[ブランドコンテキスト] [トピック] のカルーセル表紙、1080×1350。図の要素を 1 つだけ — [ラベル付き目盛り 3 つの横罫線 1 本 | 細線の空の表 1 つ | 輪郭だけの書類の形 1 つ] — ペーパー #F7F4EE に 1 px のインクで描き、下 40 % に配置。上 60 % は見出し用の無地。朱のマーカーは 1 つだけ。文字・人物なし。`

## 3. YouTube thumbnail base (16:9, dark set)
EN: `[brand context] 1280×720 background in the dark set: ink #161B26, one thin paper #F7F4EE rule across the lower third, a faint grid of hairlines #2E3647, nothing else. The right 45 % stays empty — a real photo of the presenter is placed there in editing. No faces, no people, no text, no glow. --ar 16:9`
JA: `[ブランドコンテキスト] 1280×720、ダークセットの背景：インク #161B26、下 3 分の 1 にペーパー #F7F4EE の細い罫線 1 本、ごく薄い細線グリッド #2E3647、それ以外なし。右 45 % は空けておく — 本物の出演者写真を編集で置く。顔・人物・文字・発光なし。`
The presenter is always a real photo. The thumbnail headline (≤ 4 words) is typed in `templates/yt-thumbnail.html`, not generated.

## 4. Product screenshot framing (for an image editor or a layout tool, not for generating UI)
EN: `[brand context] Take the attached real Ledgerline screenshot. Do not redraw, retouch or invent any UI. Crop to the [panel name] only, place it straight-on (no tilt, no 3-D, no device frame) on a card #EEEAE1 with a 1 px #161B26 border and 16 px padding, on a paper #F7F4EE canvas [1200×627]. Add one callout: a 1 px slate #5C6670 line from the [field] ending in a 12 px vermilion #C73E1D dot, with the label "[LABEL ≤ 3 WORDS]" in IBM Plex Mono 24 px slate, upper case. No shadow, no glow, no other colour.`
JA: `[ブランドコンテキスト] 添付の本物の Ledgerline スクリーンショットを使う。UI を描き直したり、修正したり、作り足したりしない。[パネル名] だけに切り抜き、正面（傾き・3D・端末フレームなし）で、カード #EEEAE1（1 px #161B26 の枠、余白 16 px）に置き、ペーパー #F7F4EE のキャンバス [1200×627] に配置。コールアウトを 1 つ：[項目] から 1 px のスレート #5C6670 の線を引き、朱 #C73E1D の点（12 px）で終える。ラベル「[3 語以内]」は IBM Plex Mono 24 px スレート。影・発光・他の色なし。`

## 5. Figure-style diagram
EN: `[brand context] A clean explanatory diagram of [process: document in → fields read → checked / needs review / failed], drawn like a figure in a journal: 1 px ink #161B26 lines and boxes with 2 px corners on paper #F7F4EE, labels in IBM Plex Mono upper case, slate #5C6670, arrows as plain lines with small open heads, status words written out ("CHECKED", "NEEDS REVIEW", "FAILED") next to their icons — green #2E6B3F, amber #8A5A00, dark red #8E1F14 — never colour alone. One vermilion #C73E1D marker on the step that matters. Lots of empty space. No icons of brains or chips, no gradients, no shadows. --ar [16:9 | 4:5]`
JA: `[ブランドコンテキスト] [プロセス：書類の入力 → 項目の読み取り → 確認済み / 要確認 / 失敗] の説明図を、学術誌の図のように描く：ペーパー #F7F4EE に 1 px のインク #161B26 の線と角 2 px の枠、ラベルは IBM Plex Mono 大文字のスレート #5C6670、矢印は小さな開いた矢じりの単純な線。状態は語で書く（「確認済み」「要確認」「失敗」）、アイコン付きで — 緑 #2E6B3F、琥珀 #8A5A00、暗い赤 #8E1F14 — 色だけで示さない。重要なステップに朱 #C73E1D のマーカーを 1 つ。余白を広く。脳やチップのアイコン、グラデーション、影なし。`

## 6. Icon set
EN: `[brand context] Set of 6 line icons for [bill of lading, claim form, invoice, checked, needs review, failed]: 1.5 px stroke, square line ends, no fill, no rounded blob shapes, single colour ink #161B26 on transparent, identical 48 px grid, drawn like symbols in a technical figure. One icon may carry a single vermilion #C73E1D dot. No text, no gradients, no 3-D.`
JA: `[ブランドコンテキスト] 線アイコン 6 個 [船荷証券、保険金請求書、請求書、確認済み、要確認、失敗]：線幅 1.5 px、線端は角、塗りなし、丸いブロブ形なし、インク #161B26 の単色を透明背景に、同一の 48 px グリッド、技術図の記号のように。1 個だけ朱 #C73E1D の点を 1 つ持ってよい。文字・グラデーション・3D なし。`

## 7. Paper / document texture (the one AI image the system allows freely)
EN: `[brand context] Seamless, very low-contrast texture of warm paper #F7F4EE with faint ruled lines and tiny hairline #D9D5CC table cells, flat, slightly warm whites, no grain, no gradients, no readable text, no stamps, no signatures. For use under text, so it must stay quiet. --tile`
JA: `[ブランドコンテキスト] 継ぎ目のない、非常に低コントラストの暖かいペーパー #F7F4EE の質感。薄い罫線と極細線 #D9D5CC の小さな表のセル、平ら、白はやや暖かく、粒子・グラデーション・読める文字・印鑑・署名なし。文字の下に敷くので静かなままに。`

## 8. Video opener (3 s) — for a video tool
EN: `[brand context] 3-second opening: on paper #F7F4EE a 1 px ink rule draws itself left to right over 400 ms with an even ease (cubic-bezier 0.25, 0.1, 0.25, 1), no bounce, no overshoot; then one line of text fades in over 300 ms below it. Camera static. No particles, no glow, no whoosh, no music riser. The wordmark is added in editing (800 ms sting, fade in, hold, cut).`
JA: `[ブランドコンテキスト] 3 秒のオープニング：ペーパー #F7F4EE 上で 1 px のインク罫線が左から右へ 400 ms で引かれる（イージングは均一、cubic-bezier 0.25, 0.1, 0.25, 1、バウンス・オーバーシュートなし）。続いてその下に 1 行の文字が 300 ms でフェードイン。カメラ固定。パーティクル・発光・風切り音・ライザーなし。ワードマークは編集で追加（800 ms、フェードイン、静止、カット）。`

## 9. Caption rewrite in the Halbrook voice
EN: `Rewrite this caption in the voice of Halbrook AI: precise, calm, human — the engineer who explains the hard thing in one sentence and doesn't oversell. Short sentences. Sentence case. No exclamation marks, no emoji, no hype words (revolutionary, game-changing, magic). Never say "100% accurate" or "replaces your team"; if the text makes an accuracy claim, state the measured number and where it fails instead. Keep every fact unchanged. Mention "Ledgerline" only if the post is about the product. End with "Book a demo" or a question, not both. Max [n] words. Text: [paste]`
JA: `次のキャプションを Halbrook AI の声で書き直してください：正確、落ち着き、人間的 — 難しいことを一文で説明し、売り込みすぎないエンジニアの口調。短い文。感嘆符・絵文字・誇張語（革命的、ゲームチェンジャー、魔法）なし。「100% 正確」「チームを置き換える」とは絶対に書かない。精度の主張がある場合は、実測値と失敗する箇所を代わりに書く。事実はすべてそのまま。製品の投稿のときだけ「Ledgerline」に触れる。最後は「デモを予約」か質問のどちらか一つ。最大 [n] 文字。本文：[貼り付け]`

## 10. Check an image against my brand
EN: `Here is my brand context and an image. List what matches and what breaks the system, as a 10-line checklist: colours off the palette (paper #F7F4EE, ink #161B26, slate #5C6670, blue #1C2D4F, vermilion #C73E1D, or the dark set); more than one vermilion marker; any gradient, glow, shadow or 3-D; text under 32 px on a 1200-wide image or under 42 px on 1080; text over a face or a busy area without the solid ink band; wordmark without clear space (height of its lowercase "h"); a headline over 6 words (thumbnail over 4) or with "!"; the words "100% accurate" or "replaces your team"; an AI-generated person or face; an AI texture without the label "AI-generated illustration — not a real document or person". Finish with one sentence: does it feel precise, calm and human — or sci-fi, hype, glowing brain?`
JA: `ブランドコンテキストと画像を添付します。合っている点とルール違反を 10 行のチェックリストで挙げてください：パレット外の色（ペーパー #F7F4EE、インク #161B26、スレート #5C6670、紺 #1C2D4F、朱 #C73E1D、またはダークセット）、朱のマーカーが 2 つ以上、グラデーション・発光・影・3D、1200 幅で 32 px 未満・1080 幅で 42 px 未満の文字、顔や複雑な部分の上に帯なしで置かれた文字、クリアスペース（小文字 h の高さ）のないワードマーク、6 語（サムネイルは 4 語）を超える見出しや「!」、「100% 正確」「チームを置き換える」の語、AI 生成の人物や顔、ラベル「AI-generated illustration — not a real document or person」のない AI 質感。最後に一文で：正確・落ち着き・人間的に見えるか、それとも SF・誇張・光る脳か。`

## Negative list (append to every image prompt)
`no text, no logos, no watermarks, no people, no faces, no hands, no purple, no purple-to-blue gradient, no gradient of any kind, no neon, no glow, no bloom, no lens flare, no brains, no robots, no robot faces, no neural-net lines, no circuit boards, no sci-fi, no holograms, no stock handshake, no server room, no drop shadow, no 3-D mockup, no device frame, no vignette, no film grain, no product UI`

## Labelling rule (from `tokens.json › image.ai_label` and `image.ai_rule`)
Every AI-generated image used in a post is labelled **"AI-generated illustration — not a real document or person"**. Set it at footnote size — 28 px on a 1080 canvas, 24 px on a 1200 canvas, never smaller — in text-3 `#626B77` (`#8089A0` on the dark set) on the footnote line at the bottom-left of the safe area, next to the handle. AI images are only ever abstract paper / document textures or diagrams: never a person, never a face, never the Ledgerline interface. Real screenshots and real team photos are not labelled, because they are real.
