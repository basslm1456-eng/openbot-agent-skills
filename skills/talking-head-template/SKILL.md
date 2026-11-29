---
name: talking-head-template
description: 'Turn a member''s seated talking-head take into a fast portfolio/showcase Short (20–60 s, VO-timed) — a big hook word placed behind the speaker''s head, size-contrast glowing word stacks at chest level, a proof-card trio that pops in with a glow flash and real view counts ticking up, a white flash into a black-and-white grade on the key sentence, then a glowing light box that flies in and zooms through to a cream "pearl" stage where the member''s real work plays in phone mockups with category cards, a cursor clicking › every ~0.6 s, and a rack-focus cut back to the speaker. Use when a member (editor, designer, coach, any service) wants to show real work and results while talking to camera. Thai triggers "โชว์ผลงาน", "พอร์ตโฟลิโอคนพูด", "คำหลังหัว", "เวทีขาวโชว์งาน", "Pearl Portal". Approved v1 (owner, 2026-11-16) — After Effects build templates/pearl-portal-ae (16:9 approved clip; 9:16 runs too); HyperFrames modules on templates/midnight-volt stay Draft.'
---

> OpenBot note (checked 2026-11-27): NOT ready to run on this computer. The repo copy does not include the base engine `templates/midnight-volt/` or the helper tools it calls, After Effects was not found, the AE steps are written for macOS, and 'Approved v1' was given on the old setup, not here. Use it as a design reference, or report [BLOCKED] with what is missing; do not claim the template was used. Owner rules and team rules win; never post.
# Pearl Portal — คนนั่งพูด + คำหลังหัว + ประตูแสงเข้าเวทีขาวโชว์ผลงาน

> **Approved v1 (owner "approve final" 2026-11-16) — AE build `templates/pearl-portal-ae` · HyperFrames path = Draft** ·  · Short 20–60 s · talking head นั่งพูด · VO-timed · OPC: Awareness → Conversion (โชว์งาน/รับงาน) · Wave DEV · ฐานโค้ด: engine `templates/midnight-volt/` (S84) + โมดูล P1–P4 · preset `presets/pearl-portal.example.json` · 9:16 · เดโม 20.45 s ผ่าน GATE 2 รอผู้อนุมัติ
> ที่มา: แกะจากคลิปอ้างอิง 1 คลิป (breakdown `REF-portal-portfolio-talking-head-breakdown.md` ใน repo VDO-Analysis-Skills · ค่าวัด `portal-portfolio-talking-head-MOTION-SPEC.json`) · ref เป็นของศึกษา ภาพ/เสียงพูด/ข้อความของ ref ห้ามเข้า template หรือเดโม

## 1. คืออะไร
คลิปคนนั่งพูดหน้ากล้อง (ห้องจริง + ไมค์) ที่ **มีอะไรเปลี่ยนตรงคำทุก 0.5–2 s** (ref วัดได้ช็อตเฉลี่ย 0.53 s · ยาวสุด 2.03 s) แบ่ง 2 โลก:
- **โลกคนพูด (มืด สีจริง):** คำ hook ใหญ่ **หลังหัว** · คำพูดเป็น stack ขนาดต่าง (คำหลักใหญ่ คำเชื่อมเล็ก caps) ขาว + glow ระดับอก · เส้นแสงโค้งรอบตัว · การ์ดผลงาน 3 ใบเด้งเข้าพร้อม glow flash และ **ยอดวิวจริงนับขึ้น** · ประโยคหลัก = flash ขาว → **ขาวดำ**
- **โลกผลงาน (เวทีขาวครีม "pearl"):** เข้าทาง **กล่องแสงลอยเข้า → zoom ทะลุ → ขาวเต็มจอ** · มือถือแนวตั้งเล่นคลิปงานจริง + การ์ดชื่อหมวดใต้ · เคอร์เซอร์กด › แล้วเลื่อนซ้าย 3–4 f มี motion blur · กลับหาคนพูดด้วย rack-focus

## 2. ใช้เมื่อไหร่ / ไม่เหมาะกับ
- สมาชิกที่มีผลงานจริงให้โชว์ (คลิปที่ตัด · งานออกแบบ · หน้าแอป · ผลลัพธ์ลูกค้า) แล้วอยากพูดชวนรับงาน/เรียน/ติดต่อ
- ไม่เหมาะกับ: ไม่มีผลงานหรือยอดจริง (ห้ามแต่ง proof) · ไวรัล music-only (S11/S21–S25/S71–S83) · เดินพูดกลางแจ้ง (ใช้ L03/S10) · ลุคนีออนเทคล้วน (ใช้ S84)

## 3. ฟุตเทจที่ต้องมี + fallback
| ของ | ใช้ทำอะไร | fallback |
|---|---|---|
| ฟุตนั่งพูด 9:16 1 เทค (หรือ 4K แนวนอนครอป) + `words.json` | ทั้งคลิป | — |
| cutout ตัวคนพื้นใส `cutout.webm` (วิธีเดียวกับ S84 README "ตัวคนตัดพื้น") | คำ hook หลังหัว | ไม่มี cutout → คำ hook ไว้บนหัวเหนือผม (headroom ≥ 15 %) ไม่ทับหน้า |
| ผลงานจริง 3–6 ชิ้น (คลิป 9:16 หรือภาพ) + ชื่อหมวด 1–3 คำต่อชิ้น | การ์ด proof + เวทีขาว | มีน้อยกว่า 3 → เวทีขาวอย่างเดียว ไม่ทำการ์ด trio |
| ยอดวิว/ยอดผลลัพธ์จริง + หลักฐาน (screenshot) | ตัวนับใต้การ์ด | ไม่มีหลักฐาน → ปิดตัวนับ (`counter: false`) |
| เพลงมีสิทธิ์ใช้ electronic ~115–128 BPM ไม่มีร้อง (ref 123 BPM) | เพลงพื้น −20 LU | — |

## 4. Intake (≤ 3 ข้อ)
1. **ratio** — ทำได้ 9:16 (ตาม engine S84) · ratio อื่น = ต้องต่อ engine ก่อน
2. ฟุตนั่งพูด + ช่วงที่ใช้ + ประโยคไหนเป็น "ประโยคหลัก" (ขึ้นขาวดำ)
3. ผลงานจริงที่จะโชว์ + ยอดจริง + เพลง + คำ CTA

## 5. โครงคลิป (ค่าเริ่มต้นจาก ref ยืดตามบท)
| ช่วง | เวลา (ref) | ภาพ | ตัวหนังสือ | เสียง |
|---|---|---|---|---|
| Hook | 0–1.2 s | คนพูดสีจริง · push-in ≤ 2 % · เส้นแสงโค้งรอบตัว ~0.5 s | คำ hook ใหญ่ gradient **หลังหัว** ขึ้นใน 0.2 s · stack "คำ เล็ก คำ" ขาว glow ตรงคำ | open-hit เฟรม 0 · whoosh เส้นแสง |
| Proof | 1.2–2.4 s | rack-focus เบลอ 8 f → การ์ด 3 ใบเด้ง ซ้าย→ขวา เหลื่อม ~0.13 s glow flash ขาวตอนเข้า · ยอดวิวจริงนับขึ้นใต้การ์ด ~1.0 s | ยอด + ไอคอน | pop/shimmer ต่อใบ · tick ตัวนับ |
| Statement | 2.4–4.5 s | flash ขาว 1 f → fade 6 f → **ขาวดำ** · tilt ลงช้า (power1.in) | ซับกลางจอ word-by-word 100 ms/คำ | hit ตอน flash |
| Portal | 4.5–5.0 s | กล่องแสงขาวลอยจากมุมบน → ขยายกลางอก → คนเบลอ motion → ขาวเต็มจอ (14 + 17 f) | — | whoosh ยาว → soft impact |
| Pearl stage | 5.0–8.1 s (ยืดได้) | เวทีครีม `#F1EFED` vignette · มือถือ + การ์ดหมวด · เคอร์เซอร์กด › ทุก ~0.6 s · เลื่อนซ้าย 3–4 f power1.in/out + motion blur | ชื่อหมวดบนการ์ด (เลื่อนไปด้วย ไม่ตรงคำ) | click ต่อการกด |
| Back + CTA | 8.1 s → จบ | hard cut → rack-focus เข้า 4 f · คนพูดสีจริง · ปิดด้วย CTA ของ S84 (`cta_comment`) หรือคำพูดตรง | ซับ M2 · CTA | เพลงยก · text-hit |

## 6. สูตร 6 หมวด
| หมวด | ฐาน | ใช้ยังไงใน pattern นี้ |
|---|---|---|
| ตัด | CUT-14 (`template-skills/_library/CUT-skill-editor.md`) | เงียบ ≥ 0.25 s เหลือ 0.12 s · ref ไม่มีช่องเงียบ ≥ 0.25 s เลย (236 wpm) |
| transition | S84 `in` + `pearl_stage` portal (0.45 s) · `speaker.rack_in` 4 f · `proof_trio.rack` 4+4 f | power1.out เป็นหลัก · ทุกเปลี่ยนฉากใหญ่มีแสง |
| ตัวหนังสือ | M2 neon caption (S84) เฉพาะบท speaker · `behind_word.stack` ขนาดต่อคำ · `statement.lines` ทีละคำ · 2D-09 Word Accumulate | ขาว + glow · คำเล็ก caps ≈ 1/3 ของคำหลัก · ไทย render ผ่าน Chrome เท่านั้น |
| สี | สีจริงของฟุต + accent 1 สีจาก config (ref ใช้ฟ้า gradient) · เวทีขาวครีม | ขาวดำเฉพาะประโยคหลัก 1 ช่วงต่อคลิป |
| motion | ค่าจาก MOTION-SPEC: carousel peak 122–188 % กว้าง/s · ease power1.in/out · overshoot 0 % | ไม่มีเด้ง (overshoot 0) ทั้งคลิป |
| เสียง | SFX จาก `SFX from senior` ด้วย `sfx-goviral-1` · เพลง −20 LU วัดจริง | ทุกการกด › = click · ทุก flash/portal = whoosh/hit |

## 7. ขั้นตอนสร้าง
1. เปิด `jobs/<งาน>/` · `src/` symlink ฟุต · master 9:16 · voice · words (ตรวจคำถอดผิด) · cutout · `music/bed.wav` · ก๊อป `templates/midnight-volt/presets/pearl-portal.example.json` → `config.json`
2. `recut.py` → `pause_qc.py` ต้อง PASS (CUT-14)
3. วางบทใน `chapters[]` ตามสัดส่วน ref (hook ~11 % · proof ~16 % · statement ~20 % · pearl_stage ~43 % · กลับหาคนพูด ~10 %): `behind_word` → `proof_trio` → `statement` → `pearl_stage` (items[] = ผลงานจริง + ชื่อหมวด · กด › ทุก ~1.2 s) → `speaker` (`rack_in: true`) [→ `cta_comment` ถ้าต้องการ]
4. `build.py` → `npx hyperframes@0.8.82 lint . && npx hyperframes@0.8.82 check .` 0 error → snapshot ≥ 30 จุด `--describe false` (ถี่ช่วง portal + ทุกการกด ›)
5. GATE 1 (vdo-motion-qc) → `mix.py` (`SFX_GOVIRAL_DIR`) → `render.sh <job> vN` → GATE 2 (`tools/pipeline/gate2.py`)
6. เดโม/งานจากแกะ ref: `compare_ref.py <ref> <demo> <out>` + เปิด `compare.jpg` ดูทุกคู่ (กฎ R7) ก่อนรายงาน

## 8. แตกย่อย
- hook: คำหลังหัว 1 คำ (ค่าเริ่ม) · 2 คำซ้อน · ไม่มี cutout → คำเหนือหัว
- proof: การ์ด 3 ใบ + ยอดวิว · การ์ด 3 ใบไม่มีตัวนับ · ข้าม proof
- pearl stage: 3–6 ชิ้น · skin ครีม (ค่าเริ่ม) / เทาอ่อน · การ์ดหมวดม่วงเข้ม/ฟ้าอ่อนตาม accent
- ยาว: 20 s (1 รอบ) · 45–60 s (2 รอบ portal เข้า-ออก)
- ล็อก: overshoot 0 · ขาวดำ 1 ช่วง · ทุกตัวเลขบนจอเป็นของจริง

## 9. กติกา + compliance
- ยอดวิว/ราคา/ผลลัพธ์บนการ์ด = ของจริงของสมาชิก มีหลักฐาน · ห้ามแต่ง · ไม่มีหลักฐาน = ปิดตัวนับ
- ผลงานบนเวทีต้องเป็นของสมาชิก หรือได้รับอนุญาตจากลูกค้า (ถามก่อนใส่)
- ไม่มีคำเตือนความเสี่ยงบนจอ · ไม่เบลอหน้าคนเว้นแต่สั่ง · ข้อมูลลับจริง (รหัส/login) ต้องปิด
- คำ hook หลังหัวห้ามทับตา/หน้า (cutout คมกว่าเสมอ) · กราฟิกห้ามบังหัว
- ห้ามโพสต์/อัปโหลดแทนสมาชิก

## 10. QC checklist
- [ ] `lint` + `check` 0 error · ratio ตามที่สั่ง
- [ ] `pause_qc.py` ไม่มีเงียบ > 0.30 s นอกจังหวะที่ประกาศ
- [ ] คำ hook อยู่หลังหัวจริง (ขอบผมคม ไม่มีขอบเขียว/halo) ใน still 3 จุดแรก
- [ ] การ์ด proof ไม่ตกขอบ · ยอดตรงหลักฐาน
- [ ] flash → ขาวดำ ตรงคำแรกของประโยคหลัก ±60 ms
- [ ] portal: กล่องแสงไม่ทับตา · ขาวเต็มจอ ≤ 3 f ก่อนเวทีขาว
- [ ] เวทีขาว: ทุกการกด › มี click · ชิ้นงานไม่ตกขอบ · ข้อความอ่านได้
- [ ] cue ทุกตัว ±60 ms · SFX ไฟล์มีครบ (`shared/sfx/sfx_gate.py`)
- [ ] เพลง −20 LU ใต้เสียงพูด (ebur128) · master −14 LUFS ±1 · TP ≤ −1 dBTP
- [ ] งานจาก ref: `compare_ref.py` + ตารางเทียบทุกฉาก (R7)

## 11. ฐานโค้ด + งานที่ต้องสร้าง
| สิ่งที่ใช้ | สถานะ | Wave |
|---|---|---|
| engine `templates/midnight-volt/` (layers `#base` `#behind` `#cut` · M2 · `card_trio` · `cta_comment` · flash fx · mix/render) | มีแล้ว (S84 Approved v2) | — |
| `behind_word` (P1) — คำ hook ใน `#behind` ระหว่างพื้นกับ cutout + stack ใหญ่/เล็ก + เส้นแสง | มีแล้ว `modules/p1_behind_word.py` | DEV |
| `proof_trio` (P2) — rack-focus + การ์ด 3 ใบ flash ขาว + ตัวนับยอด | มีแล้ว `modules/p2_proof_trio.py` | DEV |
| `statement` (P3) — flash → ขาวดำ + ข้อความทีละคำกลางจอ | มีแล้ว `modules/p3_statement.py` | DEV |
| `pearl_stage` (P4) — ประตูแสง + เวทีครีม มือถือ + การ์ดหมวด + เคอร์เซอร์ › | มีแล้ว `modules/p4_pearl_stage.py` | DEV |
| `speaker` `rack_in` | มีแล้ว (ต่อยอด `speaker.py`) | DEV |
| preset `pearl-portal.example.json` + เดโม | มีแล้ว · เดโม `jobs/<งาน demo S87>` (ฟุตนั่งพูดของทีม · ผลงาน = render ของทีม · ยอดบนการ์ด = ค่าตัวอย่าง) | DEV |
| 16:9 / 4:5 | ยังไม่มี (ผังเป็นพิกเซล 9:16) | ถัดไป |
| เพลงแบบ ref | ยังไม่มี — แทร็ก ref มีเสียงพูดทับ ใช้ไม่ได้ (R2) · เดโมใช้เพลงพื้นของทีม | รอไฟล์เพลง |

## 12. ต่อในวง OPC
มาจาก: L01/L04 (ตัด Short จาก Long ที่มีช่วงพูดถึงผลงาน) · ป้อนให้: P01/P08 (คารูเซลผลงาน) · A05 Navy Call (แอดชวนติดต่อ)

## 13. Changelog
- **v1 Draft (2026-11-16)** — สเปคจากการแกะคลิปอ้างอิง 1 คลิป (9 s · 16 cuts · 123 BPM · −14.1 LUFS) → สร้างโมดูล P1–P4 + rack_in บน engine S84 · เดโม 20.45 s (ฟุตนั่งพูดของทีม · ผลงาน demo 7 ชิ้น) · GATE 2 PASS −14.2 LUFS / −1.8 dBTP · compare_ref ภาพใกล้ 10/10 · เพลง BLOCK (ยังไม่ได้เพลงเดียวกับ ref)

- **Approved v1 (2026-11-16)** — ผู้อนุมัติสั่ง "approve final" หลังคลิป 16:9 v6 (After Effects · Shine · จอผลงานแนวนอน · fade + outro text · ไม่มีเพลง · การ์ดใช้ฟุตเจ้าของงานเท่านั้น) · วิธีทำ: `templates/pearl-portal-ae/README.md`

## Local setup

Use your team's brand guide, approved voice and review process.
