---
name: sfx-future-ui-auto
description: >-
  Use when a finished short clip (talking head, motion text, chart/UI, no-VO)
  needs SFX placed automatically with the SFX Pack 02 Future UI (14 moves, 34
  sounds): detect visual events, write cues.csv, then mix with
  tools/auto_sfx.py. Thai triggers "ใส่เสียงคลิปนี้ด้วยแพ็กนี้", "ใส่ SFX
  อัตโนมัติ", "Future UI".
---

> OpenBot note: paths are relative to this skill's folder. Runs with ffmpeg and Python with numpy on this computer; work in a new job folder, never overwrite the source clip. The sounds are NOT licence-cleared (internal testing only): tell the owner before any clip using them is posted and let the owner decide. Owner rules and team rules win over this skill; never post.
# SFX Pack 02 · Future UI — ใส่เสียงเอฟเฟกต์อัตโนมัติ

ไฟล์ในโฟลเดอร์สกิลนี้: `README.md` (รายการท่า/กฎวาง), `AI-AUTO-EDIT.md` (ขั้นตอนเต็มสำหรับ AI — อ่านทุกครั้ง), `placement.json`, `sources.txt`, `tools/auto_sfx.py`, `tools/motion_scan.py`, `00_Demo/*_cues.csv`.

> ⚠ ต้องมีโฟลเดอร์ `Sound/` (ไฟล์ .wav 4 หมวด 01_Transitions / 02_Accents_Text / 03_Impacts / 04_Risers) วางไว้ในโฟลเดอร์นี้หรือโฟลเดอร์แม่ — `auto_sfx.py` หา `Sound/` จากโฟลเดอร์ข้างบนเอง ถ้าไม่มี Sound/ ให้หยุดและขอไฟล์เสียงจากเจ้าของ ห้ามสร้างเสียงแทนเองโดยไม่ได้รับอนุญาต
> ⚠ ต้นฉบับระบุ: ใช้ทดสอบภายในทีม — เสียงยังไม่ได้เคลียร์ลิขสิทธิ์ ก่อนโพสต์จริงให้เจ้าของงานตัดสินใจ

## ขั้นตอน
1. ต้องมี python3 + numpy + ffmpeg
2. ดูคลิปจริง (ffprobe, scene cut, contact sheet) หรืออ่านเวลาจากโค้ดถ้าคลิปทำจาก HTML/Remotion — หรือรัน `tools/motion_scan.py`
3. เขียน `sfx_<ชื่อคลิป>/cues.csv` คอลัมน์ `time_s,move,what` ตามตารางท่าใน `AI-AUTO-EDIT.md`
4. รัน `tools/auto_sfx.py` ให้จัดระยะ สลับไฟล์ และปรับความดัง แล้วได้คลิปพร้อมเสียง
5. แก้ตามคำสั่งเป็นภาษาคน (เช่น "วินาที 0:12 ไม่ต้องมีเสียง") แล้วรันใหม่

## กฎหลัก
- จุดดังสุดของเสียงตรงเฟรมที่ภาพเกิดเหตุ (นำภาพ 1–2 เฟรม) · Type/Count เริ่มพร้อมภาพ · Riser จบตรงจุด
- จังหวะเดียว = เสียงเดียว · เสียงห่าง < 0.8 วิ เก็บตัวสำคัญ · ไฟล์เดิมไม่ซ้ำใน 2.5 วิ
- เสียงเปลี่ยนฉากห่าง ≥ 2.5 วิ · กระแทกห่าง ≥ 1.5 วิ
- คนพูดหน้ากล้อง: เบา ใช้ Ding/Click/Blip ไม่ใช้กระแทก ≈ 1 เสียงต่อ 2–3 วิ · เสียงพูดต้องชัดกว่าเสมอ
- เปิดคลิปด้วย GlitchHit · Drop ใช้จังหวะเฉลยครั้งเดียว · ปิดคลิปด้วย GlitchHit
- ไฟล์เสียงปรับมา ≈ −16 LUFS แล้ว ปรับ master ตามเป้าช่อง
