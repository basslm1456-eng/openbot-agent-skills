"""P2 proof-trio (S87 Pearl Portal) — คนพูด rack-focus เบลอ → การ์ดผลงานแนวตั้ง 3 ใบเด้งเข้า ซ้าย→ขวา (เหลื่อมกัน) พร้อม glow flash ขาวตอนเข้า
→ ฟุตกลับคม · ใต้การ์ดมีไอคอนตา + ยอด (นับขึ้นแบบ linear ตลอดบท) · คนพูดยังอยู่หลังการ์ด (การ์ดอยู่ระดับอก ไม่บังหน้า)
ยอดบนการ์ดต้องเป็นยอดจริงของสมาชิก (มีหลักฐาน) · ไม่มี = ไม่ใส่ "count" (ไม่มีแถวตัวนับ) · งานเดโมใส่ "demo": true ใน config ของงานเพื่อบันทึกว่าเป็นค่าตัวอย่าง
config: {"module":"proof_trio","start":..,"end":..,"captions":false,
  "rack":true (เบลอฟุต 4 f ตอนเริ่ม → คมหลังการ์ดใบแรก 4 f), "y":860 (ขอบบนการ์ด), "w":250 (กว้างการ์ด · สูง = 16:9 แนวตั้ง),
  "cards":[{"media":"media/a.mp4","media_start":0,"pos":"50% 50%","cue":["คำ",0]|วินาที,"count":[12.4,12.9],"unit":"K","dp":1}, ...] (≤ 3 ใบ · ไม่ใส่ cue = เหลื่อม 0.17 s ต่อใบ)}
ค่าจากคลิปอ้างอิง: การ์ดกว้าง ≈ 18–26 % ของจอ · เข้าใบละ ~0.2 s เหลื่อม ~0.13–0.2 s · power1.out ขึ้นบน · flash ขาวบนการ์ด · ตัวนับ +7 ใน ~1 s · rack-focus 8 f"""
NAME = "proof_trio"
import os
import mv
F = 1 / 30
VIDEO_EXT = (".mp4", ".mov", ".webm", ".m4v")

CSS = """
.p2-card { position:absolute; border-radius:22px; overflow:hidden; background:#0E0F12; border:3px solid rgba(255,255,255,.28);
  box-shadow:0 26px 60px rgba(0,0,0,.6), 0 0 26px rgba(160,220,255,.18); transform-origin:50% 60%; }
.p2-card video, .p2-card img { position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover; }
.p2-flash { position:absolute; inset:0; background:#fff; }
.p2-cnt { position:absolute; height:56px; white-space:nowrap; font:800 40px/56px "Kanit"; color:#fff; letter-spacing:.01em;
  text-shadow:0 0 10px rgba(255,255,255,.5), 0 3px 10px rgba(0,0,0,.8); }
.p2-eye { display:inline-block; width:44px; height:44px; margin:0 12px -8px 0; }
"""
EYE = ('<svg class="p2-eye" viewBox="0 0 44 44"><path d="M3 22 C 10 10, 34 10, 41 22 C 34 34, 10 34, 3 22 Z" fill="none" stroke="#fff" stroke-width="3.4"/>'
       '<circle cx="22" cy="22" r="7.5" fill="#fff"/></svg>')


def _media(E, c, a, b):
    d = E.d; m = c.get("media")
    if not m: return '<div class="ui-dots" style="position:absolute;inset:0;background-color:#17181D"></div>'
    ext = os.path.splitext(m)[1].lower(); src = d.asset(m, f"p2_{d.uid('a')}{ext}"); pos = c.get("pos", "50% 50%")
    if ext in VIDEO_EXT:
        return (f'<video id="{d.uid("p2v")}" src="{src}" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-media-start="{float(c.get("media_start", 0)):.3f}" '
                f'data-track-index="{d.track()}" muted playsinline style="object-position:{pos}"></video>')
    return f'<img src="{src}" alt="" style="object-position:{pos}">'


def build(E, ch):
    d = E.d; a, b = ch["start"], ch["end"]
    cards = (ch.get("cards") or [])[:3]
    if not cards: raise SystemExit("proof_trio: ต้องมี cards อย่างน้อย 1 ใบ")
    if not getattr(E, "_css_p2", False): d.style(CSS); E._css_p2 = True
    E.speaker("full", a); g = E.cur_grade
    n = len(cards); w = int(ch.get("w", 250)); h = round(w * 16 / 9); gap = int(ch.get("gap", 22)); top = int(ch.get("y", 860))
    x0 = 540 - (n * w + (n - 1) * gap) / 2
    html = []; plan = []
    for k, c in enumerate(cards):
        cid, fid, nid = d.uid("p2c"), d.uid("p2f"), d.uid("p2n"); x = x0 + k * (w + gap)
        t = d.cue(c.get("cue")) if c.get("cue") is not None else a + 0.12 + 0.17 * k
        html.append(f'<div id="{cid}" class="p2-card hide" style="left:{x:.0f}px;top:{top}px;width:{w}px;height:{h}px">{_media(E, c, a, b)}<div id="{fid}" class="p2-flash"></div></div>')
        if c.get("count"):
            dp = int(c.get("dp", 1)); v0 = float(c["count"][0])
            html.append(f'<div id="{nid}w" class="p2-cnt hide" style="left:{x:.0f}px;top:{top + h + 18}px;width:{w}px;text-align:center">{EYE}'
                        f'<span id="{nid}">{v0:.{dp}f}</span>{mv.esc(c.get("unit", "K"))}</div>')
        plan.append((cid, fid, nid, t, c))
    lay = E.layer("".join(html))
    if ch.get("rack", True):   # rack-focus: ฟุตเบลอระหว่างการ์ดเข้า แล้วกลับคม
        t_sharp = plan[0][3] + 0.12
        d.fromto("#base", {"filter": f"{g} blur(0px)"}, {"filter": f"{g} blur(18px)"}, a, 4 * F, "power1.out")
        d.fromto("#base", {"filter": f"{g} blur(18px)"}, {"filter": f"{g} blur(0px)"}, max(t_sharp, a + 4 * F), 4 * F, "power1.in")
        d.ev(a - 0.03, "swoosh", -4)
    for cid, fid, nid, t, c in plan:
        d.fromto(f"#{cid}", {"autoAlpha": 0, "y": 70, "scale": 0.82, "filter": "blur(6px)"}, {"autoAlpha": 1, "y": 0, "scale": 1, "filter": "blur(0px)"}, t, 6 * F, "power1.out")
        d.fromto(f"#{fid}", {"opacity": 1}, {"opacity": 0}, t, 7 * F, "power1.in")
        d.ev(t - 0.02, "select-glow", -3)
        if c.get("count"):
            dp = int(c.get("dp", 1)); v0, v1 = float(c["count"][0]), float(c["count"][1])
            d.fromto(f"#{nid}w", {"autoAlpha": 0, "y": 16}, {"autoAlpha": 1, "y": 0}, t + 0.1, 5 * F, "power1.out")
            d.fromto(f"#{nid}", {"innerText": v0}, {"innerText": v1, "snap": {"innerText": 1 if dp == 0 else 0.1}}, t + 0.1, max(b - t - 0.3, 0.5), "none")
    # ออก: การ์ด + ตัวนับ จาง/เบลอ 4 f ก่อนจบบท
    for cid, fid, nid, t, c in plan:
        d.to(f"#{cid}", {"autoAlpha": 0, "filter": "blur(14px)", "scale": 0.94}, b - 4 * F, 4 * F, "power1.in")
        if c.get("count"): d.to(f"#{nid}w", {"autoAlpha": 0}, b - 4 * F, 4 * F, "power1.in")
    return lay
