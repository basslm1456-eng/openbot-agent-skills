# NOTES — smoke test ของทีม 4 agent · ลมเบา โยคะ (สมมติ) · 2026-10-31

**สิ่งที่ทดสอบ:** Brand Lead (main thread) ส่งงานให้ `brand-director` · `brand-template-builder` · `brand-writer` · `brand-qc` ตาม SKILL.md §4 "Team mode" ครบทุกด่าน M1–M4 โดยคำตอบของสมาชิกเขียนไว้ล่วงหน้า (scripted) · สมาชิกสมมติ: สตูดิโอโยคะ ภาษาไทย ลุคสว่าง-สงบ + ชุดมืดสำหรับ Reel (ต่างจาก run-01 ร้านก๋วยเตี๋ยว อุ่น-ขี้เล่น และ run-02 security มืด-เย็น)

## ผล: เดินครบ ส่งมอบได้ · QC จับบั๊กจริงทั้ง 2 ด่าน · วนแก้ด่านละ 1 รอบ

| ขั้น | agent | ผล | รอบแก้ |
|---|---|---|---|
| 3 directions | Director | 3 ทิศทาง (A แสงหน้าต่าง · B หมึกเซจ · C ก่อนฟ้าสาง) ต่าง ≥ 2 แกน · contrast 16/16 · `directions.png` 1080×2560 | — |
| M2 | สมาชิก (scripted) | เลือกผสม: A + ชุดมืดของ C สำหรับ Reel · ฟอนต์ A | — |
| 4 foundation | Director | tokens 14+14 roles · 32 คู่ contrast ผ่าน · design-system 10 หมวด · look sheet | — |
| QC gate1 | QC | **FAIL 2** → line-height หัวข้อไทย 1.3 (ต่ำกว่าเกณฑ์ 1.4) · ตัวเลข contrast ในคำอธิบายผิด (เขียน 2.6:1 วัดจริง 3.27:1) | 1 → PASS |
| M3 | สมาชิก | "ชอบมากค่ะ ไปต่อเลย" · น้ำผึ้งโอเค · ไม่เอาโลโก้ร่าง | — |
| 5 ‖ 6–7 | Builder ‖ Writer (ขนาน) | เทมเพลต 3 + PNG 6 ‖ quick-start · prompt kit 9 · ASSUMPTIONS · CHANGELOG · Writer รายงานความไม่ตรง 5 จุด | — |
| QC gate2 | QC | **FAIL 4** → สีเน้น 2 จุดใน Reel (Builder) · thumbnail ไม่มี LINE ไม่ได้ประกาศข้อยกเว้น (Lead) · ระดับราคา 2 ไฟล์ไม่ตรง (Lead) · หัว design-system ค้างสถานะเก่า (Director) | 1 → PASS |
| M4 | สมาชิก | "รับงานค่ะ thumbnail ไม่ต้องมี LINE ก็ได้" → status Confirmed by member v1.0 | — |

ค่าใช้จ่ายโดยประมาณ (token ของ subagent รวม ตัวเลขจาก usage ของแต่ละ agent ตอนจบ): Director ≈ 136k (3 รอบ) · QC ≈ 205k (4 รอบ) · Builder ≈ 104k (2 รอบ) · Writer ≈ 90k (1 รอบ) ≈ **535k** · เวลาเดินจริง ≈ 40 นาที (รวมรอ Chrome เรนเดอร์) · Lead (main) เขียน brief/PIPELINE/transcript + route บล็อก

## สิ่งที่ workflow พิสูจน์
- สมาชิกเห็นแค่ 4 จุดตัดสินใจ มีของดูจริงทุกจุด (brief · directions.png · look-sheet.png · โฟลเดอร์ + PNG) · ไม่เคยเห็นขั้นหลังบ้าน
- QC อิสระคุ้มค่า: ทั้ง 6 บล็อกเป็นของจริง (กฎตัวไทย · ตัวเลขผิด · กฎ one-accent · กฎ must_include · สถานะค้าง · ข้อมูลไม่ตรง) และไม่มีบล็อกไหนเป็นเรื่องรสนิยม
- การส่งบล็อกกลับ "เจ้าของงาน" ด้วย SendMessage ไปยัง agent เดิมประหยัดกว่าเปิดใหม่ (agent จำ context ของตัวเอง) · Builder/Writer ขนานกันได้จริง
- Writer ที่รายงานความไม่ตรงแต่ไม่แก้ = ช่วย QC จับ 2 บล็อกที่ Lead เป็นคนผิดเอง

## ช่องโหว่ที่เจอและแก้ในไฟล์ skill/agent แล้ว (2026-10-31)
1. Google Fonts ไม่โหลดใน headless Chrome ถ้าไม่ใส่ `--virtual-time-budget=20000` → เพิ่มใน SKILL.md §7 · brand-director · brand-template-builder
2. ใครเปลี่ยน `tokens.meta.status` เป็น "Confirmed by member" ตอน M4 ไม่ได้เขียนไว้ → กำหนดให้ Lead ทำ (SKILL §4 Team mode แถว M4)
3. Lead ลืมประกาศข้อยกเว้น must_include ตอนสั่ง Builder (thumbnail) → เพิ่มกฎ: Lead ที่สั่งข้อยกเว้นต้องเขียนลง ASSUMPTIONS ก่อนสั่ง (brand-template-builder + SKILL Team mode)
4. สคริปต์เรนเดอร์ guides ที่แทน `<body` ตัวแรกไปโดนคอมเมนต์ HOW TO EDIT → builder ใช้ `</head>\n<body>` (บันทึกใน agent)

## ที่ยังไม่ได้ทดสอบ
- สมาชิกจริงตอบสด (ที่นี่ scripted) · revision หลัง M4 (Stage 8) · host ที่ไม่มี subagent (single-agent path ของ SKILL) · ภาษาอื่นนอกจากไทย/อังกฤษในโหมดทีม
- ทุกอย่างสมมติ ไม่มีแบรนด์/บุคคล/บัญชีจริง · ไม่ได้โพสต์ ไม่ได้ใช้เครดิต
