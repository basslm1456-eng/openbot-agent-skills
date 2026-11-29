---
name: Story Beats
description: "Plan and script a short video (15-90 s) on one of 13 story structures: pick the structure from the clip's goal, scale beat times to the real length, write one line per beat, and check timing against the 12 principles. Use before footage is cut or voice is recorded. Thai triggers: วางโครงคลิป, เขียนบทคลิปสั้น, เลือกโครงเล่าเรื่อง, beat sheet."
---

> OpenBot note: paths in this skill (knowledge/, templates/, tools/) are relative to this skill's folder. Keep the owner's prefs and files in your OpenBot memory and on this computer. Your own profile and the team rules file win over this skill: never post, send, delete or pay without the owner's exact command; production tools are not connected unless the owner connects them.
>
> Brand: no brand ships with this skill. On first use, ask the owner of this install for their own brand (name, what they sell, audience, voice, colours, fonts, logo yes/no, platforms) or their brand design system, keep it in memory, and use only that. Never use any other brand's name, colours, fonts, logo or voice.


# Story Beats

ข้อมูลทั้งหมดอยู่ใน `knowledge/story-structures/structures.json` (13 โครง) ในโฟลเดอร์นี้ และ helper อยู่ที่ `tools/beats.py` (Python 3 ไม่มี dependency) อ่านจากไฟล์เสมอ ห้ามจำเวลาเอาเอง

## 5 หน้าที่ของ beat

| role | หน้าที่ | คนดูได้อะไร |
| --- | --- | --- |
| `hook` | ดึงความสนใจ | หยุดดู และรู้ว่าจะได้อะไร |
| `value` | ให้คุณค่า | ได้ความรู้/ข้อมูลที่ใช้ได้จริง |
| `tension` | คำถามค้าง / จุดหักมุม | อยากดูต่อ หรือความเชื่อเดิมถูกท้าทาย |
| `proof` | หลักฐาน / ขอบเขต | เชื่อ และรู้ว่าใช้ได้แค่ไหน |
| `close` | ปิด | รู้ว่าทำอะไรต่อ |

## ขั้นตอน

1. **เลือกโครงจากเป้าหมาย** ของคลิป ดูรายการด้วย `python3 <skill-dir>/tools/beats.py list` แล้วเทียบ `goal_th` ของแต่ละโครงกับสิ่งที่เจ้าของงานอยากให้คลิปทำ ถ้าไม่ชัดให้เสนอ 1–2 โครงพร้อมเหตุผลบรรทัดเดียว
   - ขายสินค้า/บริการ → `origin-arc-7` หรือ `split-demo` แล้วปิดด้วยการชวนซื้อ
   - ทำเป็นซีรีส์ → `series-wrap` ครอบโครงอื่น (beat "เนื้อหาหลัก" ใส่โครงที่สองโดยย่อเวลาให้พอดีช่วงนั้น)
2. **ปรับเวลาให้ตรงความยาวจริง**: `beats.py get <id> --duration <วินาที>` (เพิ่ม `--json` ถ้าจะส่งต่อให้โปรแกรม) ห้ามคำนวณเอง
3. **เขียนบททีละ beat**: ทุกบรรทัดต้องทำให้ "เป้าหมาย" ของ beat นั้นเกิดขึ้น ตัวอย่างประโยคใน JSON เป็นแนวทาง ห้ามลอก ภาษาพูดไทย สั้น กระชับ ระบุภาพ/ข้อความบนจอของแต่ละ beat ด้วย (พูดอะไร โชว์สิ่งนั้น)
   - ถ้าต้องส่งให้ AI ตัวอื่นเขียน ใช้ `beats.py prompt <id> --topic "..." --duration <วินาที>`
4. **ตรวจเวลา**: เขียนบทเป็น JSON ตามรูปแบบใน `examples/script.example.json` แล้วรัน `beats.py check <file>` แก้จนไม่มี FAIL ส่วน WARN ให้แก้หรือบอกเหตุผลที่คงไว้
5. **ส่งงาน** เป็นตาราง `# | Beat | หน้าที่ | เวลา | บทพูด | ภาพ/ข้อความบนจอ` ตามด้วยผล check

## หลักการ 12 ข้อ (แนวทาง ไม่ใช่ข้อห้าม)

อยู่ใน `structures.json` → `principles` แต่ละข้อมีคำถาม `self_check_th` ให้อ่านบทเทียบก่อนส่ง ข้อที่ `check` วัดจากเวลาได้: 1 (คุณค่าก่อน 10 วิ) · 4 (คำถามค้างต้องมีคำตอบ) · 10 (ปิดด้วยการชวน 1 อย่าง) · 11 (ภาพหรือข้อความเปลี่ยนทุก 2–4 วิ) ข้อที่เหลือต้องอ่านบทเอง

## ใช้กับงานตัดต่อ

- เวลาของ beat เป็น **เป้า** ไม่ใช่จุดตัด ถ้าโปรเจ็คมีกฎจังหวะของตัวเอง (เช่น element ขึ้นตรงคำจาก word timestamps หรือคลิปเพลงที่ตัดตามจังหวะเพลง) ให้ยึดกฎของโปรเจ็ค แล้วใช้ beat เพื่อคุมลำดับและสัดส่วนของเรื่อง
- หลังมีเสียงจริง ให้ปรับ `start_s`/`end_s` ใน script JSON ให้ตรงเสียง แล้วรัน `check` อีกครั้ง
