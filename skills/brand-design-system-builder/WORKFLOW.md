# Design System Team — workflow ของทีม agent ที่ทำงานกับสมาชิก

สถานะ **Approved v1.2** · อนุมัติโดยเจ้าของ 2026-11-01 (Draft 2026-10-31) · agent 4 ตัวเขียนแล้วและ **ทดสอบรันจริงครบ M1–M4** กับสมาชิกสมมติ (`samples/run-03-team-smoke-lom-bao-yoga/NOTES.md`: QC จับ 6 บล็อกจริง วนแก้ด่านละ 1 รอบ ≈ 535k subagent tokens ≈ 40 นาที) · ปลายทาง = GitHub repo ที่ทีมต่อยอดเอง (ไม่ผูก MCP · ไม่ผูก Notion)
ตัวอย่างคุณภาพที่ยึดโครงตาม (ไม่ยึดค่า): ระบบแบรนด์อ้างอิง (`reference-design-system`)

## 1. หลักการของทีม
- **สมาชิกคุยกับคนเดียว** คือ Brand Lead (main thread = skill `brand-design-system-builder`) · subagent 4 ตัวทำงานหลังบ้าน สมาชิกไม่เห็นและไม่ต้องรู้จัก
- **สมาชิกตัดสินใจ 4 ครั้ง** (M1–M4) ไม่มากกว่านั้น · ทุกครั้งมีของให้ดูจริง (brief · 3 ทิศทาง · look sheet · ไฟล์ครบ) ไม่ถามลอย ๆ
- **ผู้ตรวจไม่ใช่ผู้ทำ** Brand QC อ่านอย่างเดียว เขียน PASS/FAIL + รายการบล็อก · ของที่ FAIL กลับไปที่ agent เจ้าของงาน ไม่ใช่ QC แก้เอง (แบบเดียวกับ `vdo-motion-qc`)
- **ไฟล์คือผลงาน แชตคือคำอธิบาย** ทุกอย่างอยู่ใน `brand/<slug>/` · สถานะงานอยู่ใน `brand/<slug>/PIPELINE.md` (แบบเดียวกับ `jobs/<งาน>/PIPELINE.md`)
- **ไม่เดาแบรนด์** ค่าทุกค่ามาจากคำตอบสมาชิก · ข้อที่ข้ามเป็น assumption ติดป้าย · ตัวอย่างอ้างอิงใช้เทียบโครงกับคุณภาพเท่านั้น
- ภาษาตอบ = ภาษาสมาชิก · ถาม ≤ 5 ข้อต่อข้อความ · ไม่โพสต์ ไม่อัปโหลด ไม่เก็บ key · ทุกไฟล์เป็น Draft จนสมาชิกยืนยัน ("Confirmed by member" ไม่ใช่ Approved)

## 2. ทีม 1 skill + 4 agent

| # | บทบาท | ไฟล์ | ทำอะไร | อ่าน | เขียน | ไม่ทำ |
|---|---|---|---|---|---|---|
| 0 | **Brand Lead** (main thread) | `SKILL.md` | คุยกับสมาชิกทั้งหมด: intake · brief · เสนอทิศทาง · จัดงานให้ agent · รวมผล · ส่งมอบ · รับ revision | ทุกไฟล์ | `brand-brief.*` · `PIPELINE.md` · ข้อความส่งมอบ | ออกแบบเอง (ส่งให้ Director) · แก้ของที่ QC บล็อกเอง |
| 1 | **Brand Director** (art director) | `.claude/agents/brand-director.md` | จาก brief → 3 ทิศทางที่ต่างกัน ≥ 2 แกน · หลังเลือก → foundation ทั้งหมด: สี + คู่ contrast (รัน `contrast_check.py`) · ตัวอักษร · ระยะ/กริด · โลโก้ (direction) · ภาพ · motion · voice · look sheet 1 หน้า | brief · `reference/*` · `templates/design-system.md` `tokens.json` | `directions.md/.html` · `tokens.json` + `tokens.css` · `design-system.md` §1–9 · `look-sheet.html` | เทมเพลต · คุยกับสมาชิก · เปลี่ยน brief |
| 2 | **Template Builder** | `.claude/agents/brand-template-builder.md` | จาก tokens → HTML เทมเพลต 1 ไฟล์ต่อ format (ขนาดจริง · token ใน `:root` · `{{placeholder}}` + `data-edit` · HOW TO EDIT ภาษาสมาชิก · safe guides) · เรนเดอร์ PNG ผ่าน Chrome · ดูภาพเอง แก้บรรทัดล้นด้วยการย่อคำ ไม่ย่อฟอนต์ | tokens · `reference/PLATFORM-SIZES.md` · `templates/template-format.html` | `templates/*.html` · `preview/*.png` · `render-previews.py` | แก้สี/ฟอนต์ (ถ้าไม่พอดีส่งกลับ Director) |
| 3 | **Brand Writer** | `.claude/agents/brand-writer.md` | quick-start 1 หน้า + checklist 10 ข้อ · prompt kit (ภาษาสมาชิก + EN) · ASSUMPTIONS · CHANGELOG · เขียนให้คนไม่ใช่ดีไซเนอร์อ่านรู้เรื่อง | brief · tokens · design-system | `quick-start.md` · `prompt-kit.md` · `ASSUMPTIONS.md` · `CHANGELOG.md` | แต่งค่าสี/ฟอนต์ใหม่ |
| 4 | **Brand QC** (อิสระ · อ่านอย่างเดียว) | `.claude/agents/brand-qc.md` | gate1 (foundation): roles ครบ · contrast ทุกคู่ ≥ min · ฟอนต์ open-licence + ครอบคลุม script · ไม่มีค่าของแบรนด์จริงหลุดมา · gate2 (ส่งมอบ): `OUTPUT-CHECKLIST.md` §A–H · เปิดดู PNG ทุกใบ (safe area · ตัวไทยไม่ถูกตัด · ไม่ทับหน้า) · ไฟล์ครบตาม §5 ของ SKILL · ภาษาตรงสมาชิก | ทุกไฟล์ใน `brand/<slug>/` | `qc/QC1-vN.md` · `qc/QC2-vN.md` (PASS/FAIL + บล็อกชี้ไฟล์/คีย์) | แก้ไฟล์ใด ๆ |

## 3. ลำดับงาน + ด่าน

```mermaid
flowchart TD
  M([สมาชิก]) -->|"ทำแบรนด์ / ขอสีกับฟอนต์"| L0
  subgraph LEAD[Brand Lead · main thread]
    L0[Stage 0–1 · hello + intake ≤5 ข้อ/รอบ] --> L1[Stage 2 · brief + assumptions]
  end
  L1 --> M1{M1 สมาชิกยืนยัน brief}
  M1 -->|แก้| L1
  M1 -->|ใช่| D1
  subgraph DIR[Brand Director]
    D1[Stage 3 · 3 ทิศทาง ต่าง ≥2 แกน] 
    D2[Stage 4 · foundation: tokens · contrast · type · grid · logo dir · image · motion · voice · look sheet]
  end
  D1 --> M2{M2 สมาชิกเลือก / ผสม / ขอเพิ่ม}
  M2 -->|ขอเพิ่ม| D1
  M2 -->|เลือกแล้ว| D2
  D2 --> Q1[Brand QC · gate1 foundation]
  Q1 -->|FAIL → บล็อกกลับ Director| D2
  Q1 -->|PASS| M3{M3 สมาชิกดู look sheet · ไปต่อเทมเพลต?}
  M3 -->|ปรับ| D2
  M3 -->|ไปต่อ| PAR
  subgraph PAR[ขนาน]
    T1[Template Builder · Stage 5 · HTML ต่อ format + PNG preview]
    W1[Brand Writer · Stage 6–7 · quick-start · prompt kit · assumptions · changelog]
  end
  PAR --> Q2[Brand QC · gate2 · OUTPUT-CHECKLIST §A–H + ดู PNG ทุกใบ]
  Q2 -->|FAIL → บล็อกกลับเจ้าของงาน ≤2 รอบ| PAR
  Q2 -->|PASS| DLV[Brand Lead · ส่งมอบ: โฟลเดอร์ + ตาราง QC + assumptions]
  DLV --> M4{M4 สมาชิกรับงาน / ขอแก้}
  M4 -->|แก้สี·ฟอนต์| D2
  M4 -->|แก้เทมเพลต| T1
  M4 -->|แก้ถ้อยคำ| W1
  M4 -->|เปลี่ยนทิศทาง| D1
  M4 -->|รับ| END([brand/slug/ v1.0 · Confirmed by member])
```

| ขั้น | ใคร | ทำอะไร | ผ่านเมื่อ | สมาชิกเห็นอะไร |
|---|---|---|---|---|
| 0–1 Intake | Lead | hello 1 ข้อความ + Round A–D (หรือ Round S ถ้ามีแบรนด์แล้ว) ≤ 5 ข้อ/รอบ รอคำตอบก่อนรอบถัดไป | ได้ชุดขั้นต่ำ (ใคร/ขายอะไร/ให้ใคร · platform+format · ภาษา · 3 คำบุคลิก · ชอบ 1 ไม่ชอบ 1) | คำถามสั้น ๆ 3–5 รอบ |
| 2 Brief | Lead | `brand-brief.md` ≤ 25 บรรทัด + `.json` + assumptions ติดป้าย | **M1** สมาชิกตอบ "ใช่" หรือแก้แล้วตอบ "ใช่" | brief 1 หน้า + คำถามเดียว "ถูกไหม" |
| 3 Directions | Director → Lead นำเสนอ | 3 ทิศทาง (ชื่อ · mood · 5 สี hex · คู่ฟอนต์+licence · เหตุผลจากคำตอบสมาชิก · เหมาะกับ platform ไหน) + `directions.html` ถ้าเรนเดอร์ได้ | **M2** สมาชิกเลือก / ผสม / ขอเพิ่ม (วนได้) | การ์ด 3 ใบ + คำถามเดียว |
| 4 Foundation | Director | `tokens.json` + `tokens.css` + `design-system.md` §1–9 + `look-sheet.html` 1 หน้า (สี · ฟอนต์ · ตัวอย่างการ์ด 2 ใบ) | **QC gate1 PASS** → **M3** สมาชิกดู look sheet แล้วบอก "ไปต่อ" | look sheet 1 ภาพ + คำถามเดียว "ทำเทมเพลตตามนี้เลยไหม" |
| 5 Templates ‖ 6–7 Guide + Prompt kit | Builder ‖ Writer (ขนานกัน) | HTML ต่อ format + PNG ที่ดูแล้ว ‖ quick-start · prompt-kit · ASSUMPTIONS · CHANGELOG | **QC gate2 PASS** (วนแก้ ≤ 2 รอบ ถ้ายังไม่ผ่านแจ้งสมาชิกตรงจุดที่ค้าง) | ไม่เห็นอะไรจนกว่าจะส่งมอบ (Lead บอก 1 บรรทัดว่ากำลังทำ) |
| ส่งมอบ | Lead | โครงโฟลเดอร์ · ตาราง QC · assumptions · 1 บรรทัดเสนอ revision | **M4** สมาชิกรับ หรือขอแก้ | ไฟล์ครบ + PNG ตัวอย่าง + ตารางสั้น |
| 8 Revision | Lead จัดเส้นทาง | สี/ฟอนต์ → Director (gate1 + gate2 ย่อ) · เทมเพลต → Builder (gate2) · ถ้อยคำ → Writer · เปลี่ยนทิศทาง → กลับ Stage 3 · ทุกครั้ง version +0.1 + 1 บรรทัดใน CHANGELOG | QC ผ่านส่วนที่แตะ | ของที่แก้ + บรรทัด changelog |

## 4. ไฟล์ใน `brand/<slug>/` (ผลงานของสมาชิก)

```
brand/<slug>/
  PIPELINE.md                      สถานะขั้น · ใครทำ · ด่านไหนผ่าน/ค้าง · version (Lead เขียน)
  brand-brief.md · brand-brief.json
  directions.md (+ directions.html)
  look-sheet.html (+ look-sheet.png)
  design-system.md                 §1 principles … §9 voice · §10 changelog
  tokens.json · tokens.css         แหล่งความจริงเดียว (ถ้า doc ขัด tokens ชนะ)
  templates/<format>-<variant>.html
  preview/*.png                    เรนเดอร์ผ่าน Chrome · ดูแล้ว
  quick-start.md · prompt-kit.md · ASSUMPTIONS.md · CHANGELOG.md
  qc/QC1-vN.md · qc/QC2-vN.md      รายงาน QC อิสระ
  logo/                            (ถ้าสมาชิกขอ draft) SVG ติดป้าย draft · AI-generated
```

## 5. ด่านของ QC (สรุป — รายละเอียดใน OUTPUT-CHECKLIST.md)

| gate | ตรวจ | บล็อกเมื่อ |
|---|---|---|
| gate1 foundation | roles ครบ 11 · `contrast_check.py` ทุกคู่ ≥ min (หรือมี override ที่สมาชิกสั่ง) · ≤ 2 family + mono · licence เปิด · script ครอบคลุมทุกภาษาใน brief · กฎตัวไทย (lh ≥ 1.4 · ไม่ tracking · padding บน ≥ 0.25 em) · ไม่มีค่า/ชื่อของ reference brand หรือแบรนด์จริงใด ๆ · ทุก assumption มีป้าย | ข้อใดข้อหนึ่งไม่ผ่าน |
| gate2 delivery | §A–H ของ checklist · เปิด PNG ทุกใบ: ในกรอบ safe · ไม่มีตัวอักษรถูกตัด · ไม่มีตัวหนังสือบนหน้าคน · ขนาดตัวหนังสือ ≥ ขั้นต่ำต่อ canvas · ไฟล์ครบตาม §4 · ภาษาตรงสมาชิก · `tokens.meta.version` = CHANGELOG | ข้อใดข้อหนึ่งไม่ผ่าน · ส่งกลับเจ้าของงานพร้อมชี้ไฟล์/คีย์ |

## 6. ขอบเขตที่ตั้งใจไม่ทำ (ให้ทีมต่อยอด)
- โลโก้ artwork จริง (ให้ direction + draft wordmark ติดป้ายเท่านั้น) · gen ภาพด้วยเครดิต (ต่อเมื่อสมาชิกสั่งและยืนยันค่าใช้จ่าย) · โพสต์/อัปโหลด · ต่อ MCP (ทีมทำเอง · โน้ตเดิมเก็บไว้ที่ `MCP-NOTE.md` เป็นข้อมูลอ้างอิง) · ผูก `tokens.json` เข้ากับ kit วิดีโอ / advisor-profile (งานแยก)

## 7. รันในเครื่องวันนี้ (Claude Code)
1. เปิด repo → พิมพ์ "ทำแบรนด์ให้ร้าน…" หรือเรียก `/brand-design-system-builder` → Lead เริ่ม Stage 0
2. Lead เรียก subagent ตามตาราง §2 ด้วย Agent tool (ตาราง dispatch อยู่ใน `SKILL.md` §4 "Team mode") · agent 4 ตัวอยู่ที่ `.claude/agents/brand-*.md` ของ repo นี้ (Claude Code โหลดจากที่นั่นเท่านั้น) · ตอนแยกเป็น repo ของตัวเองให้ก๊อป `.claude/skills/brand-design-system-builder/` + `.claude/agents/brand-*.md` ไปทั้งคู่
3. ตัวอย่างผลลัพธ์ 3 ชุด: `samples/run-01-*` (ไทย ร้านก๋วยเตี๋ยว) และ `run-02-*` (อังกฤษ security) ทำแบบ single-agent · `run-03-team-smoke-*` (ไทย โยคะ) ทำด้วยทีม 4 agent จริงตาม flow นี้ ดู `TRANSCRIPT.md` + `output/PIPELINE.md` + `output/qc/`

## 8. ที่ยังต้องตัดสินใจก่อน commit
1. ทีม 1+4 ตามนี้ หรือรวม Writer เข้ากับ Lead (เหลือ 1+3) — 1+4 ให้ Builder กับ Writer วิ่งขนานได้
2. ด่าน M3 (look sheet ก่อนทำเทมเพลต) เก็บไว้ หรือตัดเพื่อให้สมาชิกตัดสินใจแค่ 3 ครั้ง — ผมแนะนำเก็บ เพราะแก้สีก่อนทำเทมเพลตถูกกว่าแก้หลัง
3. รอบแก้ของ QC สูงสุด 2 รอบแล้วแจ้งสมาชิก พอไหม
4. ชื่อ repo / org ปลายทาง และจะเอา PNG preview ของ sample (2.8 MB) ไปด้วยไหม
