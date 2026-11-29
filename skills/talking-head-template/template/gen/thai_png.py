"""thai_png.py — ตัวหนังสือไทยทุกชิ้นของงาน → PNG พื้นใส ด้วย Chrome (กฎทีม 12: ไทย render ผ่าน Chrome/HTML เท่านั้น · AE วางวรรณยุกต์ผิด)
เข้า: list ของ {"id","text","size","weight","color"} · ออก: ae/thai/<id>.png + dict id → {"file","w","h","pad"}
ขอบโปร่ง PAD px รอบตัวหนังสือ (เผื่อ glow/เงาใน AE) · ฟอนต์ Kanit จาก templates/midnight-volt/fonts"""
import base64, os
from playwright.sync_api import sync_playwright
PAD = 24
FONT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "templates", "midnight-volt", "fonts"))
W = {300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 900: "Black"}


def render(items, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    used = sorted({it.get("weight", 700) for it in items})   # ฝังฟอนต์เป็น base64 (หน้า about:blank โหลด file:// ไม่ได้)
    faces = "\n".join('@font-face{font-family:"K";src:url(data:font/ttf;base64,' + base64.b64encode(open(f"{FONT_DIR}/Kanit-{W[w]}.ttf", "rb").read()).decode() + f');font-weight:{w};}}' for w in used)
    res = {}
    exe = os.environ.get("CHROME_PATH")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=exe) if exe and os.path.exists(exe) else p.chromium.launch()
        pg = b.new_page(viewport={"width": 1600, "height": 600}, device_scale_factor=1)
        for it in items:
            html = (f'<html><head><style>{faces} html,body{{margin:0;background:transparent}}'
                    f'#t{{display:inline-block;padding:{PAD}px;font-family:"K";font-weight:{it.get("weight", 700)};font-size:{it["size"]}px;'
                    f'line-height:1.35;color:{it.get("color", "#FFFFFF")};white-space:nowrap}}</style></head><body><span id="t">{it["text"]}</span></body></html>')
            pg.set_content(html); pg.evaluate("document.fonts.ready")
            pg.wait_for_function(f"document.fonts.check('{it.get('weight', 700)} 40px K')")
            f = os.path.join(out_dir, f'{it["id"]}.png')
            el = pg.locator("#t"); el.screenshot(path=f, omit_background=True)
            bb = el.bounding_box()
            res[it["id"]] = {"file": f, "w": round(bb["width"]), "h": round(bb["height"]), "pad": PAD}
        b.close()
    return res
