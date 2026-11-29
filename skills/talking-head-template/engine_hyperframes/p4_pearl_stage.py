"""P4 pearl-stage (S87 Pearl Portal) — ประตูแสง (glow portal) จากโลกคนพูด → เวทีขาวครีมโชว์ผลงานในมือถือ + การ์ดชื่อหมวด · เคอร์เซอร์กด › แล้วเลื่อนชิ้นถัดไป
ช่วง portal [start, start+portal]: กล่องแสงขาวโผล่บนฟุต → ลอยเข้าหากลางอกพร้อมขยาย + bloom → กล้องดันเข้า + ฟุตเบลอ → ขาวเต็มจอ → เวทีขาวคมขึ้นจากขาว
ช่วงเวที: ชิ้นงานละ 1 จอ (มือถือแนวตั้ง 9:16 เล่นคลิปจริง + การ์ดหมวดใต้) · กด › ที่เวลาใน "clicks" → แถบเลื่อนซ้าย 1 จอใน 4 f (power1.in → power1.out) + motion blur · ปุ่มกระเพื่อม + click
กลับหาคนพูด: บทถัดไปเป็น speaker ใส่ "rack_in": true (ตัดชนแล้ว rack-focus เข้า 4 f แบบคลิปอ้างอิง)
config: {"module":"pearl_stage","start":..,"end":..,"captions":false,
  "portal":0.45 (ความยาวช่วงประตูแสง s), "box_from":[300,430] (จุดเริ่มกล่องแสงบนฟุต · ห้ามทับตา), "box_to":[540,900],
  "items":[{"media":"media/a.mp4","media_start":0,"pos":"50% 50%","fit":"cover"|"contain","title":"Chart Education","style":"violet"|"sky"|"ink"}, ...],
  "clicks":[วินาที|cue, ...] (≤ len(items) − 1 · ไม่ใส่ = กระจายเท่ากันทั้งเวที), "bg":"#F1EFED"}
ผลงานต้องเป็นของสมาชิกหรือได้รับอนุญาต · ภาพในมือถือไม่ใส่ตัวหนังสือเพิ่ม (ชื่ออยู่บนการ์ดหมวด)
ค่าจากคลิปอ้างอิง: portal 14 + 17 f · พื้นครีม #F1EFED vignette · มือถือ ≈ 420×770 px กลางบน · การ์ดหมวด ≈ 650×300 px · กด › ทุก ~0.6 s · เลื่อน 3–4 f peak 122–188 % กว้าง/s · power1.in/out · blur ตอนเลื่อน"""
NAME = "pearl_stage"
import os
import mv
F = 1 / 30
VIDEO_EXT = (".mp4", ".mov", ".webm", ".m4v")
PH_W, PH_H, PH_TOP = 420, 760, 300          # มือถือ (รวมขอบ) · จอใน 400×740
LC_W, LC_H, LC_TOP = 640, 270, 1110         # การ์ดหมวด · ขอบล่าง 1380 < safe 1440
BTN_X, BTN_Y = 880, PH_TOP + PH_H // 2       # ปุ่ม › อยู่ใน safe ขวา 940
STYLES = {
    "violet": ("linear-gradient(180deg,#120E1E 0%,#1E1638 48%,#4B33B8 100%)", "#FFFFFF", "0 0 40px rgba(110,80,255,.35)"),
    "sky": ("linear-gradient(180deg,#FFFFFF 0%,#E4EFFF 46%,#86B7F6 100%)", "#0E1B33", "0 0 40px rgba(90,150,240,.30)"),
    "ink": ("linear-gradient(180deg,#0F1012 0%,#1A1C21 60%,#2B2F38 100%)", "#FFFFFF", "0 0 34px rgba(0,0,0,.25)"),
}
CSS = f"""
.p4-stage {{ position:absolute; inset:0; overflow:hidden; }}
.p4-bg {{ position:absolute; inset:0; }}
.p4-rings {{ position:absolute; inset:0; background:repeating-radial-gradient(circle at 50% 44%, rgba(0,0,0,0) 0 230px, rgba(0,0,0,.018) 231px 236px, rgba(0,0,0,0) 237px 470px); }}
.p4-track {{ position:absolute; left:0; top:0; height:1920px; }}
.p4-item {{ position:absolute; top:0; width:1080px; height:1920px; }}
.p4-phone {{ position:absolute; left:{540 - PH_W // 2}px; top:{PH_TOP}px; width:{PH_W}px; height:{PH_H}px; border-radius:46px; background:#ECEAE7; padding:10px;
  box-shadow:0 34px 70px rgba(40,30,20,.20), 0 6px 18px rgba(40,30,20,.12), inset 0 0 0 1.5px rgba(255,255,255,.9); }}
.p4-screen {{ position:relative; width:100%; height:100%; border-radius:37px; overflow:hidden; background:#0C0C0E; }}
.p4-screen video, .p4-screen img {{ position:absolute; left:0; top:0; width:100%; height:100%; }}
.p4-lc {{ position:absolute; left:{540 - LC_W // 2}px; top:{LC_TOP}px; width:{LC_W}px; height:{LC_H}px; border-radius:30px; overflow:hidden;
  border:1.5px solid rgba(255,255,255,.35); }}
.p4-lct {{ position:absolute; left:0; top:0; width:100%; height:100%; display:flex; align-items:center; justify-content:center; text-align:center;
  font:800 62px/1.08 "Kanit"; letter-spacing:-.005em; padding:0 60px; }}
.p4-dot {{ position:absolute; left:{LC_W // 2 - 22}px; top:22px; width:44px; height:12px; border-radius:6px; background:rgba(255,255,255,.55); }}
.p4-btn {{ position:absolute; left:{BTN_X - 34}px; top:{BTN_Y - 34}px; width:68px; height:68px; border-radius:50%; background:#fff;
  box-shadow:0 8px 22px rgba(40,30,20,.18), 0 0 0 1.5px rgba(0,0,0,.06); }}
.p4-btn svg {{ position:absolute; left:20px; top:20px; }}
.p4-ring {{ position:absolute; left:{BTN_X - 50}px; top:{BTN_Y - 50}px; width:100px; height:100px; border-radius:50%; border:3px solid rgba(60,90,200,.6); }}
.p4-cur {{ position:absolute; left:0; top:0; width:44px; height:58px; }}
.p4-box {{ position:absolute; left:0; top:0; width:56px; height:56px; margin:-28px 0 0 -28px; border-radius:10px; background:#fff;
  box-shadow:0 0 18px #fff, 0 0 46px rgba(255,255,255,.9), 0 0 110px rgba(255,255,255,.6); }}
.p4-white {{ position:absolute; inset:0; background:#fff; }}
"""
CHEV = '<svg width="28" height="28" viewBox="0 0 28 28"><path d="M10 5 L19 14 L10 23" fill="none" stroke="#1A1A1E" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CURSOR = ('<svg class="p4-cur" viewBox="0 0 44 58"><path d="M4 3 L4 46 L15 35 L23 53 L31 49 L23 32 L39 32 Z" fill="#111" stroke="#fff" stroke-width="3" stroke-linejoin="round"/></svg>')


def _media(E, it, a, b):
    d = E.d; m = it.get("media")
    if not m: return '<div class="ui-dots" style="position:absolute;inset:0;background-color:#17181D"></div>'
    ext = os.path.splitext(m)[1].lower(); src = d.asset(m, f"p4_{d.uid('a')}{ext}")
    fit = it.get("fit", "cover"); st = f"object-fit:{fit};object-position:{it.get('pos', '50% 50%')}"
    if ext in VIDEO_EXT:
        return (f'<video id="{d.uid("p4v")}" src="{src}" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-media-start="{float(it.get("media_start", 0)):.3f}" '
                f'data-track-index="{d.track()}" muted playsinline style="{st}"></video>')
    return f'<img src="{src}" alt="" style="{st}">'


def build(E, ch):
    d = E.d; a, b = ch["start"], ch["end"]
    items = ch.get("items") or []
    if len(items) < 2: raise SystemExit("pearl_stage: ต้องมี items อย่างน้อย 2 ชิ้น")
    if not getattr(E, "_css_p4", False): d.style(CSS); E._css_p4 = True
    P = float(ch.get("portal", 0.45)); t_st = a + P   # เวทีเริ่มเห็น
    # ---------------- เวที ----------------
    sid, tid, bid, rid, cid, xid, wid = (d.uid("p4") for _ in range(7))
    bg = ch.get("bg", "#F1EFED")
    its = []
    for k, it in enumerate(items):
        bgc, ink, glow = STYLES.get(it.get("style", "violet"), STYLES["violet"])
        its.append(f'<div class="p4-item" data-layout-allow-overflow style="left:{k * 1080}px">'
                   f'<div class="p4-phone"><div class="p4-screen">{_media(E, it, a, b)}</div></div>'
                   f'<div class="p4-lc" style="background:{bgc};box-shadow:0 24px 50px rgba(40,30,20,.20), {glow}"><div class="p4-dot"></div>'
                   f'<div class="p4-lct" data-layout-allow-overflow style="color:{ink}">{mv.esc(it.get("title", ""))}</div></div></div>')
    stage = (f'<div id="{sid}" class="p4-stage" style="opacity:0">'
             f'<div class="p4-bg" style="background:radial-gradient(ellipse 78% 62% at 50% 44%, #F8F6F3 0%, {bg} 58%, #E1DCD6 100%)"></div><div class="p4-rings"></div>'
             f'<div id="{tid}" class="p4-track" data-layout-allow-overflow style="width:{len(items) * 1080}px">{"".join(its)}</div>'
             f'<div id="{bid}" class="p4-btn">{CHEV}</div><div id="{rid}" class="p4-ring" style="opacity:0"></div>'
             f'<div id="{cid}" style="position:absolute;left:0;top:0;opacity:0">{CURSOR}</div></div>')
    # ---------------- portal ----------------
    portal = f'<div id="{xid}" class="p4-box" style="opacity:0"></div><div id="{wid}" class="p4-white" style="opacity:0"></div>'
    lay = E.layer(stage + portal)
    bx0, by0 = ch.get("box_from", [300, 430]); bx1, by1 = ch.get("box_to", [540, 900])
    t1, t2, t3 = a + 0.13, a + 0.27, a + P - 0.12
    d.fromto(f"#{xid}", {"opacity": 0, "x": bx0, "y": by0, "scale": 0.7}, {"opacity": 1, "x": (bx0 + bx1) / 2, "y": (by0 + by1) / 2 - 40, "scale": 1.5}, a, t1 - a, "power1.inOut")
    d.to(f"#{xid}", {"x": bx1, "y": by1, "scale": 3.4}, t1, t2 - t1, "power2.in")
    d.to(f"#{xid}", {"scale": 46, "borderRadius": "2px"}, t2, t3 - t2, "power3.in")
    g = getattr(E, "cur_grade", "none")
    d.fromto("#cam", {"scale": 1.0}, {"scale": 1.14}, t1, t3 - t1, "power2.in")
    d.fromto("#base", {"filter": f"{g} blur(0px)"}, {"filter": f"{g} blur(16px)"}, t1, t3 - t1, "power2.in")
    d.fromto(f"#{wid}", {"opacity": 0}, {"opacity": 1}, t3 - 2 * F, 3 * F, "power1.in")
    d.ev(a - 0.05, "swoosh", 1); d.ev(t3, "reveal", -5)
    # สลับเป็นเวที: ซ่อนฟุต · คืนกล้อง · เวทีคมขึ้นจากขาว
    E.speaker("none", t_st); d.set("#cam", {"scale": 1}, t_st); d.set("#base", {"filter": g}, t_st)
    d.set(f"#{xid}", {"opacity": 0}, t_st)
    d.set(f"#{sid}", {"opacity": 1}, t_st)
    d.fromto(f"#{sid}", {"filter": "blur(14px)", "scale": 1.06}, {"filter": "blur(0px)", "scale": 1}, t_st, 6 * F, "power2.out")
    d.fromto(f"#{wid}", {"opacity": 1}, {"opacity": 0}, t_st, 5 * F, "power1.out")
    # ---------------- คลิก › ----------------
    n = len(items)
    clicks = [d.cue(c) for c in ch.get("clicks", [])] or [t_st + (b - t_st) * (k + 1) / n for k in range(n - 1)]
    clicks = clicks[: n - 1]
    cx0, cy0 = BTN_X + 70, BTN_Y + 120
    d.set(f"#{cid}", {"x": cx0, "y": cy0}, t_st)
    d.fromto(f"#{cid}", {"opacity": 0}, {"opacity": 1}, t_st + 0.12, 4 * F, "power1.out")
    for k, tc in enumerate(clicks):
        d.to(f"#{cid}", {"x": BTN_X - 4, "y": BTN_Y - 2}, tc - 0.28, 0.24, "power2.inOut")
        d.fromto(f"#{bid}", {"scale": 0.86}, {"scale": 1}, tc, 5 * F, "back.out(3)")
        d.fromto(f"#{rid}", {"opacity": 0.9, "scale": 0.5}, {"opacity": 0, "scale": 1.3}, tc, 0.32, "power2.out")
        d.ev(tc - 0.02, "ui-tick", 0)
        x_from, x_to = -k * 1080, -(k + 1) * 1080
        d.fromto(f"#{tid}", {"x": x_from}, {"x": (x_from + x_to) / 2}, tc + F, 2 * F, "power1.in")
        d.to(f"#{tid}", {"x": x_to}, tc + 3 * F, 2 * F, "power1.out")
        d.fromto(f"#{tid}", {"filter": "blur(0px)"}, {"filter": "blur(18px)"}, tc + F, 2 * F, "power1.in")
        d.to(f"#{tid}", {"filter": "blur(0px)"}, tc + 3 * F, 3 * F, "power1.out")
        d.to(f"#{cid}", {"x": cx0 - 20, "y": cy0 - 30}, tc + 0.12, 0.3, "power2.out")
    return lay
