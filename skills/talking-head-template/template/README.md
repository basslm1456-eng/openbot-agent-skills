# Pearl Portal · After Effects build (S87) — Approved v1 (2026-11-16)

talking head แบบโชว์ผลงาน ทำ motion และ text ทั้งหมดใน After Effects ด้วยสคริปต์ (ไม่แก้ .aep มือ · กฎ 8)
ลำดับฉาก: คำ hook ภาษาอังกฤษหลังหัว + Shine → stack คำไทย → การ์ดผลงาน 3 ใบ + ตัวนับ → flash แล้วขาวดำ + ข้อความกลางจอ → กล่องแสง zoom ทะลุ → เวทีผลงาน (จอ 16:9 + การ์ดหมวด + เคอร์เซอร์ ›) → rack-focus กลับหาคนพูด + ซับ → fade ดำ + ตัวหนังสือ outro

## ขั้นตอน (รันในโฟลเดอร์งาน jobs/<งาน>/)
| ขั้น | คำสั่ง | ได้ |
|---|---|---|
| 1 ตัด + เฟรม | `python3 templates/pearl-portal-ae/gen/prep.py jobs/<งาน>` (config.prep) | work/master.mp4 · work/voice.wav |
| 2 ตรวจเงียบ | `python3 tools/motion-qc/pause_qc.py work/voice.wav` → ปรับ prep.keep จนผ่าน | CUT-14 PASS |
| 3 matte | `python3 tools/cutout/cutout.py jobs/<งาน>` แล้วทำ `work/matte_s87.mp4` (gblur 2.2 · ปิดแถบบนที่ไม่มีคน) | ตัวคนสำหรับคำหลังหัว |
| 4 คำพูด | whisper-cli `-ml 1 -ojf` → `gen/chars.py` → แก้ข้อความใน `plan/text.txt` → `gen/words.py` | plan/words.json |
| 5 สร้างสคริปต์ AE | `python3 templates/pearl-portal-ae/gen/build_ae.py jobs/<งาน>` | ae/build_s87.jsx · comp/events.json · ไทยเป็น PNG (ae/thai/) |
| 6 เสียง | `templates/midnight-volt/mix.py jobs/<งาน>` (SFX_GOVIRAL_DIR · ไม่มีเพลง = music_lu 200) | audio/mix.wav |
| 7 build ใน AE | `osascript -e 'tell application "Adobe After Effects 2027" to DoScriptFile "<abs>/ae/build_s87.jsx"'` | ae/s87.aep |
| 8 render | `aerender -project ae/s87.aep -comp MAIN -output work/video/vN.mov -OMtemplate "High Quality"` → mux mix.wav | renders/ |
| 9 QC | `tools/pipeline/gate2.py <mp4> --ratio 16:9 --allow-black <ช่วง outro>` + เปิดภาพทุกฉาก | GATE 2 |

## สิ่งที่ต้องรู้ (เจอจริงตอนทำ)
- DoScript ไม่ส่งค่ากลับ → สคริปต์เซฟ `ae/error.aepx` (comment = สาเหตุ) เมื่อพัง · AE ปิดสิทธิ์สคริปต์เขียนไฟล์ (Folder.create ไม่ได้) แต่ `project.save` ได้
- เพิ่ม effect ตัวใหม่แล้ว ref ของ effect ตัวก่อนใช้ไม่ได้ → ดึง property ใหม่ทุกครั้ง · หมุน shape = `ADBE Rotate Z`
- ไทยทุกคำ = PNG จาก Chrome (`gen/thai_png.py`, Kanit) · AE วางวรรณยุกต์ผิด และไม่เห็นฟอนต์ที่ลงหลังเปิดแอป (กฎ 12) · อังกฤษใช้ text ของ AE (AvenirNextCondensed-Heavy / AvenirNext)
- การ์ด/เวที = ฟุตของเจ้าของงานเท่านั้น (ห้ามคนอื่น) · 16:9 ใช้จอแนวนอนเห็นคนเต็มเฟรม · เต็มเฟรม ไม่ใส่ vignette (`"vignette": 0`)
- `hook.accent`: `shine` (อนุมัติ) · `sweep` · `sparks` · `streak` (เจ้าของงานไม่ชอบ)
- ถ้า AE มีโปรเจกต์ที่ยังไม่เซฟเปิดอยู่ สคริปต์เซฟเก็บเป็น `ae/rescued_open_project_*.aep` ก่อนเสมอ
