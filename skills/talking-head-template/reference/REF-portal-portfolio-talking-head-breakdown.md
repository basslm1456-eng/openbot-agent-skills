# REF — portal-portfolio-talking-head (breakdown)

## 0. หัว
| | |
|---|---|
| แหล่ง | https://www.instagram.com/reel/Dfw5D0usSis/ · โพสต์ 2026-11-15 · คนโพสต์: บรรณาธิการวิดีโอรับงาน (ชื่ออยู่ใน meta.txt เท่านั้น) · caption: โฆษณาตัวเองว่า "high-retention editing" ชวนคอมเมนต์ "WORK" |
| ไฟล์ | 1080×1920 · 30 fps · 9.0 s · vp9 · ไฟล์ IG ถูกตัดที่ 9 s (ประโยคยังพูดไม่จบ = teaser) |
| วิธีวัด | fetch.py → measure / motion / text / sfx / library match / motion_spec (VDO-Analysis-Skills main 9ab4439) + เปิด sheet 2 fps และ burst 7 จุดด้วยตา |
| หมายเหตุเครื่อง | measure.py segfault ใน `librosa.beat_track` (numba gufunc) · แก้ด้วย `NUMBA_CACHE_DIR=<โฟลเดอร์ใหม่>` · ผลวัดเหมือนเดิม |
| **ฟอร์แมต** | **talking head นั่งพูดหน้ากล้อง (podcast mic) · VO-timed** · คนพูดคนเดียว · แทรกการ์ด proof + พอร์ตโฟลิโอบนเวทีขาว |

## 1. Measured
| ค่า | วัดได้ |
|---|---|
| รอยตัด (diff>18) | 16 จุด · ช็อตเฉลี่ย 0.53 s (0.10–2.03) · t = 0.70 · 0.80 · 1.17 · 1.33 · 2.43 · 2.53 · 4.57 · 4.70 · 4.83 · 5.00 · 5.47 · 5.57 · 6.13 · 6.27 · 6.97 · 8.10 |
| soft / flash | soft 1.80 · 7.20 · flash 2.43 · 4.87 |
| พาเลตต์ | `#F1EFED` 38 % (เวทีขาว) · `#070909` 35 % · `#2E2A32` 12 % · `#746169` 6 % · `#AAA5BD` 6 % · `#23677D` 3 % (teal ห้อง) |
| คนในเฟรม | 66.7 % ของวินาที (ช่วง 4.9–8.1 s ไม่มีคน = เวทีพอร์ต) |
| ความดัง | −14.1 LUFS · LRA 2.9 · TP −0.1 dBFS |
| จังหวะเพลง | 123 BPM · บาร์ 1.95 s · cut ตรง beat ±80 ms 31 % → **ไม่ล็อก beat** |
| เสียงพูด | 35 คำ · 236 wpm · en · 0.00–8.88 s · ไม่มีช่องเงียบ ≥ 0.25 s (ช่องยาวสุด 4.74→4.86 = 0.12 s) |
| ชั้นเสียง (demucs RMS dBFS) | vocals −18.2 (ช่วงคำ −18.1) · drums −23.5 · other −34.4 · bass −39.6 |

## 2. Constant grammar (≤ 5)
1. **ทุก 0.5–2 s มีอะไรเปลี่ยนตรงคำ** (ช็อตเฉลี่ย 0.53 s) แต่หน้าคนยังเป็นแกน — ไม่มีช่วงไหนนิ่งเกิน 2.03 s
2. **ฉากคนพูด 2 เกรด:** สีจริง (teal ห้อง + เสื้อแดง) ↔ **ขาวดำ** ตอนประโยคสำคัญ ("comes down to one thing") · เปลี่ยนผ่าน flash ขาว
3. **ตัวหนังสือขาว sans หนา + glow** อยู่ระดับอก/ไมค์ · คำหลักใหญ่ คำเชื่อมเล็ก (stack ขนาดต่าง) · คำ hook คำแรกอยู่ **หลังหัว**
4. **ทุกการเปลี่ยนฉากใหญ่มีแสง:** glow flash บนการ์ด · กล่องแสงขาวลอยเข้า → zoom ทะลุ · rack-focus blur เข้า-ออก
5. **proof จริง:** การ์ดงานจริง 3 ใบ + ยอดวิวที่วิ่งขึ้น · พอร์ตบนเวทีขาวพร้อม cursor คลิก "ถัดไป"

## 3. Scene timeline
| t (s) | ฉาก | เห็นอะไร | motion | รอยต่อออก |
|---|---|---|---|---|
| 0.00–1.20 | A1 Hook | คนพูดสีจริง · "REASON" ฟ้าใหญ่**หลังหัว** · "you STILL can't" stack ขาวข้างไมค์ · เส้นแสง cyan โค้งรอบตัว | camera push ขึ้นเล็กน้อย 0.17–0.67 · คำ pop ทีละคำ | rack-focus blur 1.17 (8 f) |
| 1.20–2.43 | A2 Proof cards | หลังเบลอ → การ์ดแนวตั้ง 3 ใบ (thumbnail งาน) โผล่ซ้าย→ขวา แต่ละใบ glow flash ตอนเข้า · ยอดวิวใต้การ์ด วิ่ง 381K→388K / 364K→369K / 391K→398K | การ์ด pop + flash · ตัวเลขนับขึ้น · หลังกลับคม | flash ขาว 2.43 (fade ขาว ~3 f) |
| 2.53–4.55 | A3 B&W statement | คนพูด **ขาวดำ** · ซับกลาง "to one thing" ทีละคำ · "and one thing only" | camera tilt ลง 2.60–3.13 (power1.in) · มือชี้ | glow-portal 4.57 |
| 4.57–4.95 | T1 Glow portal | กล่องแสงขาวสี่เหลี่ยมลอยจากซ้ายบน → ขยายกลางอก → คนเบลอ motion → กล่องขาวเต็มจอ | ui-reflow 14 f + scale-through 17 f + blur | ขาว → เวทีขาว |
| 4.95–8.10 | B Portfolio stage | เวทีขาวครีม vignette · มือถือแนวตั้ง (คลิปงาน) + การ์ดชื่อหมวดใต้ ("Cinematic Short-Film" · "Minimal Animations" · "SAAS Animations" · "Viral Talking Head") · ปุ่ม › กับ cursor คลิก | กด › → ชุดเลื่อนซ้าย 3–4 f power1.in/out 122–188 % กว้าง/s + motion blur · 5 หมวดใน 3.1 s | rack-focus blur-cut 8.10 |
| 8.10–9.00 | A4 Back to speaker | คนพูดสีจริง เบลอ → คมใน ~4 f | pan ลงเล็กน้อย | (จบ teaser) |

## 4. Motion effect
| ท่า | duration | ease | overshoot | ระยะ/scale | blur | การ์ดคลัง |
|---|---|---|---|---|---|---|
| Hook word behind head | ขึ้น 0.2 s · ค้างถึง ~1.3 | slide ซ้าย 24.7 % (OCR) | 0 | สูง 11.4 % ของจอ | เบลอ/จางออก | ใหม่: **text-behind-subject** (ต้อง cutout) |
| Word stack pop ("you STILL can't") | ต่อคำ ≈ 0.1–0.2 s | cut-in + glow | 0 | คำหลัก 7–11 % · คำเล็ก ~2.5 % | glow ขาว | FX-0014 / 2D-01 |
| Light streak รอบตัว | ~0.5 s (0.2–0.7) | — (เห็นใน burst 0.70) | — | โค้งรอบลำตัว cyan | glow | ใหม่ |
| Proof card pop + glow flash | ใบละ ~0.2 s · เหลื่อม ~0.13 s | power1.out (move 0.93–1.13) | 0 | กว้างการ์ด ≈ 18 % จอ | flash ขาวตอนเข้า | ใกล้ S84 `card_trio` |
| View counter tick | 1.4 → 2.4 s · +7 ทุกใบ | linear | — | — | — | ใหม่: counter |
| Camera push / tilt | 0.5 s | power1.in | 0 | ≤ 2 % | — | punch-in |
| Glow-portal zoom-through | 14 + 17 f (≈ 1.0 s) | expo-ish (ขยายเร่ง) | — | กล่องแสง → เต็มจอ (zoom −2.0 %) | motion blur คน | FX-0001 + ใหม่ (light box) |
| Carousel slide (คลิก ›) | 3–4 f ต่อครั้ง (≈ 0.1–0.13 s) | power1.in → power1.out | 0 | เลื่อนซ้าย 1 ช่อง · peak 122–188 % กว้าง/s | motion blur ตอนเลื่อน | ใหม่: **portfolio stage carousel** |
| Rack focus in | 1–4 f | — | — | — | blur → คม | FX-0004 |

## 5. Transition
| t | ชนิด (ยืนยันจาก burst) | ทิศ | เฟรม | seam | SFX ที่ประกบ |
|---|---|---|---|---|---|
| 0.70 / 0.80 | slide คำ + light streak (ไม่ใช่เปลี่ยนฉาก) | ขวา | 3–4 | nudge | — |
| 1.17 | rack-focus blur out (ฉากเดิม) | — | 8 | seam 5 | — |
| 1.33 | card pop + glow flash | — | 1 | swap/element | (กลองในเพลง) |
| 2.43 → 2.53 | **flash ขาว → B&W** | — | 1 + 6 | flash | (กลองในเพลง) |
| 4.57–5.00 | **glow-portal zoom-through** (กล่องแสง → ขาวเต็มจอ → เวทีขาว) | เข้าหากล้อง | 14–17 | seam 1 + ขาว | (กลองในเพลง) |
| 5.47 · 5.57 · 6.13 · 6.27 · 6.97 · 7.20 | carousel slide + blur (คลิก ›) | ซ้าย | 7–9 | push slide | (คลิก — ไม่ดังพ้นเพลง) |
| 8.10 | hard cut → rack-focus in | — | 1 + 4 | seam 5 | — |

## 6. Text effect + typography
| ข้อความ | ท่าเข้า/ออก | ตรงคำ (OCR, คร่าว ±1–3 f) | ท่าในคลัง |
|---|---|---|---|
| "REASON" ฟ้า gradient หนา condensed หลังหัว | slide ซ้าย → เบลอออก ~1.3 s | "reason" +20 ms | 2D-01 + text-behind-subject |
| "you" ใหญ่ · "STILL" ตัวเล็ก caps · "can't" ใหญ่ (stack) | pop ทีละคำ + glow | you +200 · can't +20 | 2D-09 Word Accumulate |
| ป้ายบนการ์ด ("CLIENTS", "EDITOR OR AI?", "$1,200") | อยู่ใน thumbnail งานจริง | — | (เป็นภาพ ไม่ใช่ text layer) |
| ยอดวิว 381K… ใต้การ์ด + ไอคอนตา | cut-in · นับขึ้น | — | ใหม่: counter |
| "to one thing" (B&W) | word-by-word 100 ms/คำ | to +100 | 2D-09 |
| "and one thing only" | slide ขวา 2.2 % · เบลอออก | and +120 | 2D-01 |
| ป้ายหมวดบนเวทีขาว | slide ไปกับการ์ด | ไม่ตรงคำ (ตามคลิก) | 2D-02 |

Typography: sans หนา (Inter/SF-ish) ขาว + glow บนฉากมืด · คำ hook condensed หนา gradient ฟ้า · ป้ายเวทีขาว: sans หนาบนการ์ดม่วงเข้ม/ฟ้าอ่อน · ซับ y ≈ 55–62 % ของจอ (ระดับอก)

## 7. Audio + SFX
| ชั้น | วัดได้ |
|---|---|
| ชั้นเสียง | VO นำ (−18.1 dBFS ช่วงคำ) · เพลง beat electronic 123 BPM (drums −23.5) ≈ 5 dB RMS ใต้เสียงพูด (ไม่ใช่ LU; ทีมใช้ −20 LU ตามกฎ 3) |
| lock | ตามคำพูด (cut ตรง beat 31 %) |
| SFX | sfx.py เจอ 2 จุดที่ดังพ้นเพลง: 3.17 (+4.5 dB, centroid 4654 Hz, impact) · 3.60 (+12.4 dB, impact, −7.6 dB เทียบเสียงพูด) · 5 จุดตรง beat ถูกนับเป็นกลอง |
| แทนด้วยคลังเจ้าของงาน | whoosh ตอน glow-portal · hit/impact ตอน flash B&W · tick/click ทุกคลิก › · pop/shimmer ตอนการ์ด proof · เลือกด้วย `sfx-goviral-1` (ฟังยืนยันก่อน) |
| R2 เพลง | แทร็ก ref มีเสียงพูดคนอื่นทับ → **ใช้แทร็ก ref ไม่ได้** · ใช้ไฟล์เพลงจริง (electronic ~120–125 BPM ไม่มีร้อง) จากคลังเจ้าของงาน |

## 8. Template mapping
| ของใน ref | มีแล้วในทีม | ต้องทำใหม่ |
|---|---|---|
| คนพูด 9:16 + ซับขาว glow ระดับอก ตรงคำ | S84 Midnight Volt (M2 caption, vignette speaker) | — |
| ตัวคน cutout | S84 (Apple Vision segmentation → `cutout.webm`) | — |
| การ์ด 3 ใบเข้าทีละใบ | S84 `card_trio` | glow flash ตอนเข้า + **ตัวนับยอดวิว** |
| rack-focus blur / zoom-through | FX-0004 / FX-0001 (S84 transitions) | กล่องแสงลอยเข้า (**glow portal**) |
| คำ hook หลังหัว | — | **text-behind-subject** (ใช้ cutout เดียวกัน) |
| B&W statement + flash | — | **grade switch** ตรงคำ (`bw: true` ต่อ chapter) |
| เวทีขาว + มือถือ + การ์ดหมวด + cursor คลิก › | — (S84 เป็น UI มืด) | **portfolio stage carousel** |
| word stack ขนาดต่าง (you STILL can't) | 2D-09 | ขนาดต่อคำใน caption |

**คำตัดสิน:** ฟอร์แมต + จังหวะตรง S84 · ท่าตรง ~50 % · ของใหม่ 5 อย่าง (text-behind-subject · grade switch · glow portal · portfolio stage carousel · view counter) → **ทำใหม่ (S87) บน engine ของ S84** เป็นค่าเริ่มต้น · ทางเลือก B = ขยาย S84 ด้วย 5 โมดูล

**3 สิ่งต้องเก็บ:** (1) คำ hook หลังหัวใน 0.2 s แรก (2) flash ขาว → ขาวดำ ตรงประโยคหลัก (3) glow portal → เวทีขาวโชว์งานจริง คลิก › ทุก ~0.6 s แล้ว rack-focus กลับหาคน

**ต้องเปลี่ยนตามกฎทีม:** ยอดวิว/ราคาบนการ์ด = ของจริงของสมาชิกเท่านั้น (ห้ามแต่ง) · เพลงใต้เสียงพูด −20 LU วัดจริง · Short ตัดเงียบ CUT-14 · ไม่ใช้ภาพ/เสียงพูด/ข้อความของ ref ในงาน

**คำถามเจ้าของงาน (ratio ก่อน):** 1) ratio = 9:16 ตาม ref (R6) ใช่ไหม 2) ฟุตเดโม: นั่งพูดหน้ากล้องในห้อง (R5) — มีเทคไหน 3) การ์ด proof + เวทีพอร์ต: ใช้คลิปงานจริง + ยอดวิวจริงชุดไหน
