"""P3 statement (S87 Pearl Portal) — ประโยคหลักของคลิป: flash ขาว → ฟุตขาวดำ · ข้อความกลางจอขึ้นทีละคำตรงเสียง · บรรทัดถัดไปแทนที่บรรทัดเดิม
config: {"module":"statement","start":..,"end":..,"captions":false,
  "flash":true (flash ขาว 7 f ตอนเริ่ม + text-hit), "grade":"bw" | "color", "push":1.04 (กล้องดันเข้าช้าทั้งบท · null = นิ่ง),
  "y":1120 (กึ่งกลางบรรทัด), "size":78,
  "lines":[{"tokens":[{"t":"อีก","cue":["อีก",0]}, {"t":"70%","cue":["70",0]}, ...], "out":"blur"|"slide"}, ...]}
ข้อความ: ขาว หนา เงานุ่ม (ไม่เรืองแบบนีออน) · คำขึ้น 3 f (จาง + ขยับขึ้น 10 px) · บรรทัดจบที่บรรทัดถัดไปเริ่ม (บรรทัดสุดท้ายจบที่ end) · ออก blur 4 f หรือ slide ขวา 2 % + blur
ค่าจากคลิปอ้างอิง: flash 1 f + fade 6 f → ขาวดำ · word-by-word 100 ms/คำ · ตรงคำ +100…+120 ms · บรรทัดท้าย slide ขวา 2.2 % + เบลอออก · กล้อง tilt ลง power1.in"""
NAME = "statement"
import mv
F = 1 / 30
BW = "grayscale(1) brightness(0.9) contrast(1.24)"
CSS = """
.p3-line { position:absolute; left:0; width:1080px; text-align:center; white-space:nowrap; color:#fff; font-family:"Kanit"; font-weight:800; line-height:1.2;
  text-shadow:0 2px 18px rgba(0,0,0,.65), 0 0 2px rgba(0,0,0,.4); }
.p3-tok { display:inline-block; margin:0 .14em; }
"""


def build(E, ch):
    d = E.d; a, b = ch["start"], ch["end"]
    if not getattr(E, "_css_p3", False): d.style(CSS); E._css_p3 = True
    E.speaker("full", a)
    if ch.get("grade", "bw") == "bw":
        d.set("#base", {"filter": BW}, a); E.cur_grade = BW
    if ch.get("flash", True):
        E.flash(a, peak=0.95, frames=7); d.ev(a - 0.02, "text-hit", 0)
    if ch.get("push", 1.04):
        d.fromto("#cam", {"scale": 1.0, "y": 0}, {"scale": float(ch.get("push", 1.04)), "y": -18}, a, b - a, "power1.in"); d.set("#cam", {"scale": 1, "y": 0}, b)
    y = float(ch.get("y", 1120)); size = int(ch.get("size", 78))
    lines = ch.get("lines", []); html = []; plan = []
    for k, ln in enumerate(lines):
        lid = d.uid("p3l"); toks = []
        for tk in ln["tokens"]:
            tid = d.uid("p3t"); toks.append((tid, d.cue(tk["cue"])))
        inner = "".join(f'<span id="{tid}" class="p3-tok hide">{mv.esc(tk["t"])}</span>' for (tid, _), tk in zip(toks, ln["tokens"]))
        html.append(f'<div id="{lid}" class="p3-line" style="display:none;top:{y - size * 0.6:.0f}px;font-size:{size}px">{inner}</div>')
        plan.append((lid, toks, ln.get("out", "blur")))
    lay = E.layer("".join(html))
    for k, (lid, toks, out) in enumerate(plan):
        t_end = plan[k + 1][1][0][1] - 0.02 if k + 1 < len(plan) else b
        d.set(f"#{lid}", {"display": "block"}, toks[0][1] - 0.06); d.set(f"#{lid}", {"display": "none"}, t_end + 0.01)
        for tid, t in toks:
            d.fromto(f"#{tid}", {"autoAlpha": 0, "y": 10}, {"autoAlpha": 1, "y": 0}, t - 0.01, 3 * F, "power1.out")
        if out == "slide":
            d.to(f"#{lid}", {"x": 24, "autoAlpha": 0, "filter": "blur(12px)"}, t_end - 5 * F, 5 * F, "power1.in")
        else:
            d.to(f"#{lid}", {"autoAlpha": 0, "filter": "blur(12px)"}, t_end - 4 * F, 4 * F, "power1.in")
    return lay
