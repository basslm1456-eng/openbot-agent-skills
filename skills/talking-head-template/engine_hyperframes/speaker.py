"""speaker — คนพูดเต็มจอ (โทนมืดของ template) · ซับนีออน M2 ทำงานทั้งช่วง · ตัวเลือก: punch (ซูมกระแทกตรงคำ)
config: {"module":"speaker","start":..,"end":..,"speaker":"full","punch":[{"cue":["คำ",0],"scale":1.12}]}"""
NAME = "speaker"
F = 1 / 30

def build(E, ch):
    d = E.d; a, b = ch["start"], ch["end"]
    if "speaker" not in ch: E.speaker("full", a)
    d.set("#cam", {"scale": 1, "x": 0, "y": 0}, a)
    for p in ch.get("punch", []):   # ซูมกระแทก 3 f แล้วค้างจนจบช่วง (ต้นแบบ: punch-in บนคำเน้น)
        t = d.cue(p["cue"]); s = p.get("scale", 1.12)
        d.fromto("#cam", {"scale": 1}, {"scale": s}, t - 0.02, 3 * F, "power2.out")
        d.set("#cam", {"scale": 1}, p.get("until", b) if not isinstance(p.get("until"), list) else d.cue(p["until"]))
    if ch.get("rack_in"):   # S87: เข้าบทด้วย rack-focus (ภาพเบลอ → คม 4 f) แบบตัดกลับจากเวทีผลงาน · ค่า = จำนวนเฟรม (true = 4)
        g = getattr(E, "cur_grade", "none"); n = 4 if ch["rack_in"] is True else int(ch["rack_in"])
        d.fromto("#base", {"filter": f"{g} blur(22px)"}, {"filter": f"{g} blur(0px)"}, a, n * F, "power1.out"); d.ev(a - 0.03, "swoosh", -4)
    if ch.get("push"):   # กล้องดันเข้าช้า ๆ ทั้งช่วง
        d.fromto("#cam", {"scale": 1.0}, {"scale": ch["push"]}, a, b - a, "none"); d.set("#cam", {"scale": 1}, b)
    return None
