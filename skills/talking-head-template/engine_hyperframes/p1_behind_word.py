"""P1 behind-word (S87 Pearl Portal) — คำ hook ใหญ่อยู่ "หลังหัว" คนพูด + คำพูดเป็น stack ขนาดต่าง (ใหญ่/เล็ก) ระดับอก + เส้นแสงโค้งรอบตัว
ชั้น: คำ hook อยู่ใน #behind (ระหว่างฟุตจริง #base กับตัวคนตัดพื้น #cut) → หัว/ผมของคนพูดบังตัวอักษรจริง ไม่ใช่ mask ปลอม · ต้องมี footage.cutout
#cut ใช้โทนเดียวกับ #base ตลอดบท (ขอบตัวคนไม่เห็นรอย) แล้วคืนค่าเมื่อจบบท
config: {"module":"behind_word","start":0,"end":1.2,"captions":false,
  "word":"TECHNICAL", "y":470 (กึ่งกลางคำ px · วางให้ขอบบนหัวทับกลางคำ), "size":190, "cue":0.05 (คำขึ้น · slide ซ้าย 0.3 s + blur), "out":null (= end−0.25 · blur/จางออก),
  "colors":["#C9F4FF","#3FA9D6"] (gradient บน→ล่าง · ค่าเริ่ม = accent ฟ้า),
  "stack":[{"text":"คำ","cue":["คำ",0],"size":"big"|"small","x":330,"y":1170}, ...] (x = กึ่งกลาง · small = ตัวเล็ก ยกขึ้นข้างคำใหญ่),
  "streak":0.3 (เวลาเส้นแสงวิ่ง · null = ไม่มี) , "streak_color":"#7FE3FF"}
ค่าจากคลิปอ้างอิง (MOTION-SPEC): คำ hook สูง 11.4 % ของจอ · เข้า slide ซ้าย 24.7 % ของกว้าง · ออกเบลอ/จาง · stack ขึ้นตรงคำ ±20–200 ms · เส้นแสง ~0.5 s"""
NAME = "behind_word"
import mv
F = 1 / 30

CSS = """
.p1-word { position:absolute; left:0; width:1080px; text-align:center; white-space:nowrap; font-family:"MonaC"; font-weight:600; letter-spacing:-.01em; line-height:1;
  -webkit-background-clip:text; background-clip:text; color:transparent; }
.p1-glow { position:absolute; left:0; width:1080px; text-align:center; white-space:nowrap; font-family:"MonaC"; font-weight:600; letter-spacing:-.01em; line-height:1; filter:blur(18px); opacity:.55; }
.p1-st { position:absolute; white-space:nowrap; color:#fff; line-height:1; transform-origin:50% 60%;
  text-shadow:0 0 12px rgba(255,255,255,.65), 0 0 36px rgba(255,255,255,.32), 0 4px 16px rgba(0,0,0,.7); }
.p1-big { font:900 124px/1 "Kanit"; }
.p1-small { font:600 46px/1 "Kanit"; letter-spacing:.06em; text-transform:uppercase; }
"""


def build(E, ch):
    d = E.d; a, b = ch["start"], ch["end"]
    if not E.has_cut: raise SystemExit("behind_word: ต้องมี footage.cutout (ตัวคนตัดพื้น) — ไม่มี cutout ให้ใช้ statement/speaker แทน")
    if not getattr(E, "_css_p1", False): d.style(CSS); E._css_p1 = True
    E.speaker("full", a)
    g = E.cur_grade
    d.set("#cut", {"autoAlpha": 1, "filter": g}, a)   # ตัวคนคมทับคำ (โทนเดียวกับฟุต)
    d.set("#cut", {"filter": "none"}, b)
    # ---- คำ hook ใน #behind ----
    word = mv.esc(ch.get("word", "")); size = int(ch.get("size", 190)); y = float(ch.get("y", 470))
    c1, c2 = (ch.get("colors") or ["#C9F4FF", "#3FA9D6"])[:2]
    wid = d.uid("p1w")
    top = y - size * 0.5
    d.add(f'<div id="{wid}" class="abs" style="display:none">'
          f'<div class="p1-glow" data-layout-allow-occlusion style="top:{top:.0f}px;font-size:{size}px;color:{c2}">{word}</div>'
          f'<div class="p1-word" data-layout-allow-occlusion style="top:{top:.0f}px;font-size:{size}px;background-image:linear-gradient(180deg,{c1} 8%,{c2} 92%)">{word}</div></div>')
    d.j(f'document.getElementById("behind").appendChild(document.getElementById("{wid}"));')
    t_in = d.cue(ch.get("cue", a + 0.05)); t_out = d.cue(ch.get("out")) if ch.get("out") is not None else b - 0.25
    d.set(f"#{wid}", {"display": "block"}, max(a - 0.3, 0)); d.set(f"#{wid}", {"display": "none"}, b + 0.05)
    d.fromto(f"#{wid}", {"autoAlpha": 0, "x": 267, "filter": "blur(16px)"}, {"autoAlpha": 1, "x": 0, "filter": "blur(0px)"}, t_in, 9 * F, "power2.out")
    d.to(f"#{wid}", {"autoAlpha": 0, "filter": "blur(20px)", "scale": 1.04}, t_out, 7 * F, "power1.in")
    d.ev(t_in - 0.03, "swoosh", -3)
    # ---- stack คำพูด (ชั้น mods ของบทนี้) ----
    html = []; anims = []
    for k, s in enumerate(ch.get("stack", [])):
        sid = d.uid("p1s"); cls = "p1-big" if s.get("size", "big") == "big" else "p1-small"
        html.append(f'<div style="position:absolute;left:{s["x"]}px;top:{s["y"]}px;transform:translateX(-50%)"><div id="{sid}" class="p1-st {cls} hide" style="position:relative">{mv.esc(s["text"])}</div></div>')
        anims.append((sid, d.cue(s["cue"])))
    # ---- เส้นแสงโค้งรอบตัว ----
    st = ch.get("streak", 0.3)
    if st is not None:
        col = ch.get("streak_color", "#7FE3FF"); pid = d.uid("p1p")
        path = ch.get("streak_path", "M 120 1500 C 60 1050, 240 560, 540 430 C 820 330, 1010 640, 1000 1080")
        html.append(f'<svg class="abs" viewBox="0 0 1080 1920" style="overflow:visible"><path id="{pid}" d="{path}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" '
                    f'style="filter:drop-shadow(0 0 10px {col}) drop-shadow(0 0 26px {col});opacity:0" pathLength="1000" stroke-dasharray="210 1000" stroke-dashoffset="210"/></svg>')
        t_s = d.cue(st)
        d.set(f"#{pid}", {"opacity": 1}, t_s)
        d.fromto(f"#{pid}", {"attr": {"stroke-dashoffset": 210}}, {"attr": {"stroke-dashoffset": -1000}}, t_s, 0.5, "power1.inOut")
        d.set(f"#{pid}", {"opacity": 0}, t_s + 0.5)
        d.ev(t_s - 0.02, "swoosh", -4)
    lay = E.layer("".join(html))
    for sid, t in anims:
        d.fromto(f"#{sid}", {"autoAlpha": 0, "scale": 1.28, "filter": "blur(10px)"}, {"autoAlpha": 1, "scale": 1, "filter": "blur(0px)"}, t - 0.01, 3 * F, "power2.out")
        d.ev(t - 0.02, "text-hit", -6)
    return lay
