# เตี๋ยวเรือลุงต้อม — ชุด prompt สำหรับ AI · v1.1

วาง **บริบทแบรนด์** ก่อนทุกครั้ง แล้วค่อยวาง prompt 1 ข้อ · มีทั้งไทยและอังกฤษ (โมเดลสร้างรูปตามอังกฤษแม่นกว่า) · แทนที่ `[...]`
**กฎสำคัญ:** รูปอาหารของร้านต้องเป็นรูปถ่ายจริงเสมอ — prompt รูปในนี้ใช้ทำ *พื้นหลัง ลวดลาย ไอคอน ภาพประกอบ* เท่านั้น และต้องติดป้าย "ภาพประกอบสร้างด้วย AI"

## 0. บริบทแบรนด์ (วางก่อนเสมอ)
```
Brand: เตี๋ยวเรือลุงต้อม (Lung Tom boat noodles) — a 20-year-old boat-noodle shop in Nonthaburi, Thailand, broth made every morning, 15 baht a bowl.
Audience: neighbours, nearby office workers at lunch, young people who found it on TikTok. Feel: warm, playful, local and real. Never: big chain, expensive, delivery-app style.
Colours: cream #FBF3E4 background, dark brown #2B1A14 text, sign red #9B1C1C primary, banana-leaf green #3F6B3A, chili-oil orange #B5481A accent (one spot only). Max 3 saturated colours.
Typography (if text appears): Mitr 700 headings, Sarabun body, Sriracha for one hand-written word. Language on screen: Thai.
Image style: real phone photos, warm film look, morning daylight, steam, close-ups of bowls and hands. Avoid: stock photos, neon, HDR, chain-restaurant polish, AI food.
Composition: leave the bottom third clear for text. Aspect ratio: [9:16 | 1:1 | 2.63:1].
```

## 1. พื้นหลังโพสต์ฟีด (1:1) — ไม่ใช่รูปอาหาร
TH: พื้นหลังสี่เหลี่ยมโทนครีมอุ่น ลายผ้าขาวม้าจาง ๆ สีแดงป้าย ไม่มีตัวหนังสือ เว้นกลางโล่ง
EN: `[brand context] Square background: warm cream linen texture with a very faint red-and-cream checked cloth pattern at the edges, centre left empty for a photo, soft morning light, no text, no logos. --ar 1:1`

## 2. พื้นหลัง TikTok (9:16)
EN: `[brand context] Vertical background: close-up of rising steam over dark red broth, bokeh of market lights, low detail in the centre so Thai captions stay readable, warm film grade, no text. --ar 9:16`

## 3. ปกเพจครึ่งขวา (ภาพประกอบ)
EN: `[brand context] Wide warm illustration of a wooden noodle boat with a steaming pot, hand-painted sign style, flat colours from the palette, left half fades to cream for text, no text in image. --ar 2.63:1`

## 4. ป้ายไม้ / ตราป้ายร้าน (ภาพประกอบ)
EN: `[brand context] Hand-painted wooden shop sign, sign red #9B1C1C with cream border, slightly worn paint, empty centre for Thai lettering, straight-on view, cream background. --ar 1:1`

## 5. ลายพื้นหลังต่อเนื่อง
EN: `[brand context] Seamless subtle pattern of tiny line-drawn bowls, spoons and chili flakes, two colours only: cream #FBF3E4 and a lighter cream #FFFBF3, very low contrast, flat, no gradients. --tile`

## 6. ชุดไอคอน 6 ตัว
EN: `[brand context] Set of 6 simple icons: bowl with steam, boat, chili, spoon, LINE chat bubble, clock. One style: single-line, 6 px stroke at 1080, rounded ends, sign red #9B1C1C on transparent, same size. No text.`

## 7. ปกคารูเซล / รูปแรกชุดเมนู
EN: `[brand context] Bold square cover: a hand-painted red sign shape on cream with 40 % clear area for a Thai headline, small line-drawn boat in the corner, feels warm and playful. --ar 1:1`

## 8. ช็อตเปิดคลิป 3 วินาที (เครื่องมือวิดีโอ)
EN: `[brand context] 3-second opening shot: ladle lifting noodles from a steaming pot, slow push-in, warm morning light, shallow focus, film grade. Medium pace. No text; shop name added in editing.`

## 9. เขียนแคปชันเสียงลุงต้อม
TH: `เขียนแคปชันใหม่ด้วยน้ำเสียงลุงต้อม: สั้น ตรง มีมุกนิดหน่อย เหมือนลุงใจดีตะโกนทักลูกค้า ไม่มีคำโฆษณาแบบเชน อีโมจิไม่เกิน 1 ตัว ลงท้ายด้วย "สั่งกลับบ้าน LINE @lungtom-boat" ข้อเท็จจริงห้ามเปลี่ยน ไม่เกิน 40 คำ ข้อความ: [วาง]`
EN: `Rewrite this caption in the voice of Lung Tom: short, direct, a little funny, like a kind uncle greeting regulars; no chain-style ad words; max 1 emoji; end with "สั่งกลับบ้าน LINE @lungtom-boat". Keep facts unchanged. Max 40 words. Text: [paste]`

## 10. ตรวจรูปว่าตรงแบรนด์ไหม
TH: `นี่คือบริบทแบรนด์กับรูป 1 รูป บอกว่าอะไรตรงและอะไรผิดระบบ: สีนอกพาเลตต์ · ตัวหนังสือเล็กเกินสำหรับมือถือ · ชื่อร้านไม่มีที่ว่าง · ตัวหนังสือทับหน้าคน · ป้ายส้มเกิน 1 ใบ · ดูเหมือนเชน/แอปส่งอาหาร ตอบเป็นเช็กลิสต์ 6 บรรทัด`
EN: `Here is my brand context and an image. List what matches and what breaks the system: off-palette colours, text too small for a phone, shop name without clear space, text over a face, more than one orange badge, anything that looks like a chain or a delivery app. Answer as a 6-line checklist.`

## รายการห้าม (ต่อท้าย prompt รูปทุกครั้ง)
`no text, no logos, no watermarks, no extra fingers, no distorted faces, no neon colours, no glossy delivery-app style, no stock-photo smiles, no fake food, no chain-restaurant polish`

## กฎติดป้าย
ภาพประกอบที่สร้างด้วย AI ทุกรูปที่ใช้ในโพสต์ ติดป้าย "ภาพประกอบสร้างด้วย AI" มุมล่างขวา ≥ 28 px · ห้ามใช้ AI สร้างรูปอาหารของร้านหรือรูปคนจริง
