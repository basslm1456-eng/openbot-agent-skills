#!/usr/bin/env python3
"""build_ae.py — config.json + plan/words.json → ae/build_s87.jsx (สร้างโปรเจกต์ AE ทั้งไฟล์ · ค่าทุกตัวฝังในสคริปต์) + comp/events.json (จุด SFX ให้ mix.py)
รัน AE: osascript -e 'tell application "Adobe After Effects 2027" to DoScriptFile "<abs>/ae/build_s87.jsx"' → ae/s87.aep
render: aerender -project ae/s87.aep -comp MAIN -output work/video/<v>.mov -OMtemplate "High Quality"
แก้ที่ config/generator แล้ว build ใหม่ (กฎ 8) · ห้ามแก้ .aep มือ"""
import json, os, sys
JOB = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
cfg = json.load(open(f"{JOB}/config.json"))
W = json.load(open(f"{JOB}/plan/words.json"))
# รวมคำที่ตัดคำแตก
fixed = []
for w in W:
    if fixed and fixed[-1]["w"] in ("บอ", "หรอ") and w["w"] == "กว่า": fixed[-1] = {"w": fixed[-1]["w"] + "กว่า", "s": fixed[-1]["s"], "e": w["e"]}; continue
    fixed.append(dict(w))
W = fixed
def cue(spec):
    if isinstance(spec, (int, float)): return float(spec)
    t, n = spec[0], (spec[1] if len(spec) > 1 else 0)
    hits = [w for w in W if w["w"] == t]
    if len(hits) <= n: raise SystemExit(f"cue not found {spec}")
    return float(hits[n]["s"])
def deep(x):   # แทน cue ใน config ด้วยวินาที
    if isinstance(x, dict): return {k: (cue(v) if k in ("cue", "t") and isinstance(v, (list, int, float)) else deep(v)) for k, v in x.items()}
    if isinstance(x, list): return [deep(v) for v in x]
    return x
C = deep(cfg)
events = []
def ev(t, role, g=0.0): events.append({"t": round(max(t, 0), 3), "s": role, "g": g})

# ---------------- captions (บทกลับหาคนพูด) ----------------
cap = C["captions"]; caps = []
FILL = set(cap.get("drop", []))
RANGES = cap.get("ranges") or [[cap["from"], cap["to"]]]
def rng(t): return next((r for r in RANGES if r[0] <= t < r[1]), None)
ws = [w for w in W if rng(w["s"]) and w["w"] not in FILL]
cur = []
def glen(s): return len([c for c in s if c not in "ัิีึืฺุู็่้๊๋์ํ๎"])
def flush():
    if cur: caps.append({"text": "".join(x["w"] for x in cur), "t": cur[0]["s"], "e": cur[-1]["e"], "words": [x["w"] for x in cur]})
for w in ws:
    if cur and (rng(w["s"]) != rng(cur[0]["s"]) or len(cur) >= cap.get("max_words", 2) or glen("".join(x["w"] for x in cur) + w["w"]) > cap.get("max_chars", 12)
                or w["s"] - cur[-1]["e"] > 0.25 or w["w"] in cap["emph"] or any(x["w"] in cap["emph"] for x in cur)):
        flush(); cur = []
    cur.append(w)
flush()
for k, c in enumerate(caps):
    nxt = min(caps[k + 1]["t"] if k + 1 < len(caps) else 1e9, rng(c["t"])[1])
    c["end"] = round(min(nxt, max(c["e"] + 0.25, c["t"] + 0.55), c["t"] + 1.6), 3)
    c["color"] = next((cap["emph"][x] for x in c["words"] if x in cap["emph"]), "#FFFFFF")
    if c["color"] != "#FFFFFF": ev(c["t"] - 0.02, "text-hit", -2)

# ---------------- SFX events ตามบท ----------------
H = C["hook"]; PR = C["proof"]; ST = C["statement"]; PS = C["stage"]; BK = C["back"]
ev(0.0, "open-hit"); ev(H["word_in"] - 0.03, "swoosh", -3); ev(H["streak"] - 0.02, "swoosh", -4)
for s in H["stack"]: ev(s["t"] - 0.02, "text-hit", -6)
ev(PR["start"] - 0.03, "swoosh", -4)
for c in PR["cards"]: ev(c["t"] - 0.02, "select-glow", -3)
ev(ST["start"] - 0.02, "text-hit", 0)
ev(PS["start"] - 0.05, "swoosh", 1); ev(PS["start"] + PS["portal"] - 0.12, "reveal", -5)
for t in PS["clicks"]: ev(t - 0.02, "ui-tick", 0)
ev(BK["start"] - 0.03, "swoosh", -4)

# ---------------- ไทย → PNG ด้วย Chrome (กฎ 12) ----------------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thai_png import render
items = []
for i, s_ in enumerate(H["stack"]): items.append({"id": f"stack_{i}", "text": s_["text"], "size": H.get("stack_big", 128) if s_["size"] == "big" else H.get("stack_small", 50), "weight": 700 if s_["size"] == "big" else 500})
for k, ln in enumerate(ST["lines"]):
    for j, tk in enumerate(ln["tokens"]): items.append({"id": f"st_{k}_{j}", "text": tk["text"], "size": ST["size"], "weight": 700})
for i, c in enumerate(caps): items.append({"id": f"cap_{i}", "text": c["text"], "size": C["captions"]["size"], "weight": 700, "color": c["color"]})
PNG = render(items, f"{JOB}/ae/thai")
for i, s_ in enumerate(H["stack"]): s_["png"] = PNG[f"stack_{i}"]
for k, ln in enumerate(ST["lines"]):
    for j, tk in enumerate(ln["tokens"]): tk["png"] = PNG[f"st_{k}_{j}"]
for i, c in enumerate(caps): c["png"] = PNG[f"cap_{i}"]
data = {"C": C, "caps": caps, "job": JOB}
lib = open(os.path.join(os.path.dirname(__file__), "ae_lib.jsx")).read()
body = r'''
var D = __DATA__;
var C = D.C, JOB = D.job;
var CWv = (C.canvas || [1080, 1920])[0], CHv = (C.canvas || [1080, 1920])[1], CXv = CWv / 2, CYv = CHv / 2, RY = (C.stage.ring_y || 845);
function build() {
    // ---- ความปลอดภัย: ไม่ปิดงานที่ยังไม่เซฟของคนอื่น ----
    if (app.project && app.project.numItems > 0 && !app.project.file) {   // งานที่ยังไม่เซฟของคนอื่น → เซฟเก็บก่อน ไม่ทิ้ง
        app.project.save(new File(JOB + "/ae/rescued_open_project_" + (new Date().getTime()) + ".aep"));   // ไม่สร้างโฟลเดอร์ (AE ปิดสิทธิ์เขียนไฟล์ของสคริปต์ · save โปรเจกต์ทำได้)
    }
    if (app.project && app.project.file) app.project.close(CloseOptions.SAVE_CHANGES);
    app.newProject();
    var proj = app.project;
    try { proj.expressionEngine = "javascript-1.0"; } catch (e) {}
    var DUR = C.duration;
    var master = imp(proj, JOB + "/work/master.mp4");
    var mat = imp(proj, JOB + "/" + C.matte);
    var comp = proj.items.addComp("MAIN", CWv, CHv, 1, DUR, FPS);
    comp.motionBlur = true; comp.shutterAngle = 180; comp.shutterPhase = -90;

    // ---------- 1 BG ----------
    var bg = comp.layers.add(master); bg.name = "BG"; bg.motionBlur = true;
    blurFx(bg); fx(bg, "ADBE Tint"); fx(bg, "ADBE Brightness & Contrast 2");
    var EP = function () { return bg.property("ADBE Effect Parade"); };   // ดึงใหม่ทุกครั้ง (ref เก่าเสียเมื่อเพิ่ม effect)
    var bgBlur = EP().property("ADBE Gaussian Blur 2").property("ADBE Gaussian Blur 2-0001");
    var tintAmt = EP().property("ADBE Tint").property("ADBE Tint-0003");
    var con = EP().property("ADBE Brightness & Contrast 2").property("ADBE Brightness & Contrast 2-0002");
    var H = C.hook, PR = C.proof, ST = C.statement, PS = C.stage, BK = C.back;
    var tSt = PS.start + PS.portal;                       // เวทีเริ่มเห็น
    var t1 = PS.start + 0.13, t3 = tSt - 0.12;
    // rack-focus ตอนการ์ด + portal + rack กลับ
    var cardSharp = Math.max(PR.cards[0].t + 0.12, PR.start + 4 * F);
    anim(bgBlur, [[0, 0], [PR.start, 0], [PR.start + 4 * F, 18], [cardSharp, 18], [cardSharp + 4 * F, 0]], "out");
    anim(bgBlur, [[t1, 0], [t3, 16]], "in");
    anim(bgBlur, [[BK.start, 24], [BK.start + 4 * F, 0]], "out");
    hold(tintAmt, [[0, 0], [ST.start, 100], [BK.start, 0]]);
    hold(con, [[0, 0], [ST.start, 22], [BK.start, 0]]);
    anim(S(bg), [[ST.start, [100, 100]], [PS.start, [104, 104]]], "in");
    anim(S(bg), [[t1, [104, 104]], [t3, [118, 118]]], "in");
    hold(S(bg), [[tSt, [100, 100]]]);
    hold(O(bg), [[0, 100], [tSt, 0], [BK.start, 100]]);

    // ---------- 2 คำหลังหัว (precomp: ข้อความ = alpha matte ของ gradient) ----------
    var wc = proj.items.addComp("WORD", CWv, CHv, 1, DUR, FPS);
    var wt = txt(wc, H.word, H.word_font, H.word_size, "#FFFFFF", (H.word_x || CXv), H.word_y, {tracking: H.word_tracking || 0});
    var wg = rampSolid(wc, "WORD_RAMP", (H.word_x || CXv), H.word_y, H.word_size * 1.1, H.word_size, H.colors[0], H.colors[1]);
    matte(wg, wt, TrackMatteType.ALPHA);
    var word = comp.layers.add(wc); word.name = "BEHIND_WORD"; word.motionBlur = true;
    glow(word, 34, 0.45, 60);
    var wb = blurFx(word);
    anim(P(word), [[H.word_in, [CXv + 267, CYv]], [H.word_in + 9 * F, [CXv, CYv]]], "out");
    anim(wb, [[H.word_in, 16], [H.word_in + 9 * F, 0], [H.word_out, 0], [H.word_out + 7 * F, 20]], "out");
    anim(O(word), [[0, 0], [H.word_in, 0], [H.word_in + 6 * F, 100], [H.word_out, 100], [H.word_out + 7 * F, 0]], "inout");
    span(word, 0, H.end + 0.1);

    // ---------- 3 ตัวคน (ฟุตเดิม + luma matte) ทับคำ ----------
    var subj = comp.layers.add(master); subj.name = "SUBJECT";
    var mt = comp.layers.add(mat); mt.name = "SUBJECT_MATTE";
    matte(subj, mt, TrackMatteType.LUMA);
    span(subj, 0, H.end); span(mt, 0, H.end);

    // ---------- 4 stack คำพูด + เส้นแสง ----------
    for (var i = 0; i < H.stack.length; i++) {
        var s = H.stack[i];
        var L = pngL(proj, comp, s.png, s.x, s.y, "STACK_" + i);
        glow(L, 26, 0.85, 50); shadow(L, 70, 6, 24); L.motionBlur = true;
        popIn(L, s.t, 128, 3, 10);
        span(L, Math.max(s.t - 0.05, 0), H.end);
    }
    var ACC = H.accent || "streak", WX = (H.word_x || CXv), WY = H.word_y;
    if (ACC == "streak") {
        var sk = shapeLayer(comp, "STREAK"); tr(sk, "ADBE Anchor Point").setValue([0, 0]); P(sk).setValue([0, 0]);
        var sg = path(sk, H.streak_pts, false, null, "#7FE3FF", 7, H.streak_in, H.streak_out);
        var trim = sg.property("ADBE Vectors Group").addProperty("ADBE Vector Filter - Trim");
        anim(trim.property("ADBE Vector Trim End"), [[H.streak, 0], [H.streak + 0.5, 100]], "inout");
        anim(trim.property("ADBE Vector Trim Start"), [[H.streak + 0.1, 0], [H.streak + 0.6, 100]], "inout");
        glow(sk, 24, 1.4, 20); span(sk, H.streak, H.streak + 0.62);
    } else if (ACC == "sweep") {      // A: แสงนุ่มกวาดเฉียงทั้งเฟรม (light leak)
        var sw_ = shapeLayer(comp, "SWEEP"); rect(sw_, 240, CHv * 1.8, 0, "#FFE9DC"); tr(sw_, "ADBE Rotate Z").setValue(22);
        sw_.blendingMode = BlendingMode.ADD; O(sw_).setValue(38);
        var swb = blurFx(sw_); swb.setValue(90);
        anim(P(sw_), [[H.streak, [-400, CYv]], [H.streak + 0.9, [CWv + 400, CYv]]], "inout");
        span(sw_, H.streak, H.streak + 0.95);
    } else if (ACC == "sparks") {     // B: จุดแสงวิบวับรอบคำ
        var SP = [[-1.05, -0.55], [-0.6, 0.62], [-0.15, -0.7], [0.35, 0.66], [0.8, -0.6], [1.08, 0.3], [-1.15, 0.2], [0.55, -0.15]];
        var half = H.word_size * 1.75;
        for (var q = 0; q < SP.length; q++) {
            var sp_ = shapeLayer(comp, "SPARK_" + q); ellipse(sp_, 9 + (q % 3) * 4, "#FFFFFF");
            path(sp_, [[-16, 0], [16, 0]], false, null, "#FFFFFF", 2); path(sp_, [[0, -16], [0, 16]], false, null, "#FFFFFF", 2);
            P(sp_).setValue([WX + SP[q][0] * half, WY + SP[q][1] * H.word_size * 0.75]);
            glow(sp_, 18, 2.0, 10);
            var ts = H.streak + q * 0.11;
            anim(S(sp_), [[ts, [0, 0]], [ts + 0.16, [120, 120]], [ts + 0.45, [0, 0]]], "inout");
            anim(tr(sp_, "ADBE Rotate Z"), [[ts, 0], [ts + 0.45, 45]], "linear");
            span(sp_, ts, ts + 0.47);
        }
    } else if (ACC == "shine") {      // C: แถบแสงวิ่งผ่านตัวอักษร (matte = คำ)
        var sh_ = shapeLayer(comp, "SHINE"); rect(sh_, 130, H.word_size * 2.2, 0, "#FFFFFF"); tr(sh_, "ADBE Rotate Z").setValue(20);
        var shb = blurFx(sh_); shb.setValue(10);
        var hw = H.word_size * 2.1;
        anim(P(sh_), [[H.streak, [WX - hw, CYv - CYv + WY]], [H.streak + 0.7, [WX + hw, WY]]], "inout");
        var wdup = comp.layers.add(wc); wdup.name = "SHINE_MATTE";
        matte(sh_, wdup, TrackMatteType.ALPHA);
        span(sh_, H.streak, H.streak + 0.75); span(wdup, H.streak, H.streak + 0.75);
        var sha = comp.layers.add(wc); sha.name = "SHINE_DARK"; O(sha).setValue(0);   // ระหว่างแสงวิ่ง กดคำให้เข้มขึ้นเล็กน้อย แสงขาวจะเด่น
        var shf = fx(sha, "ADBE Fill"); try { shf.property("ADBE Fill-0002").setValue(hex("#C2412A")); } catch (e) {}
        anim(O(sha), [[H.streak - 0.1, 0], [H.streak, 55], [H.streak + 0.7, 55], [H.streak + 0.85, 0]], "inout");
        span(sha, H.streak - 0.1, H.streak + 0.85); sha.moveBefore(word); sh_.moveBefore(sha); wdup.moveBefore(sh_);
        glow(sh_, 30, 1.5, 30);
    }

    // ---------- 5 การ์ด proof ----------
    var cw = PR.w, ch = Math.round(PR.w * 16 / 9), n = PR.cards.length, gap = PR.gap;
    var x0 = (PR.cx || CXv) - (n * cw + (n - 1) * gap) / 2;
    for (var i = 0; i < n; i++) {
        var c = PR.cards[i];
        var cc = proj.items.addComp("CARD_" + i, cw, ch, 1, PR.end - c.t + 0.2, FPS);
        var med = imp(proj, JOB + "/" + c.media);
        var mv = cc.layers.add(med); var sc = Math.max(cw / med.width, ch / med.height) * 100; S(mv).setValue([sc, sc]);
        var rm = shapeLayer(cc, "R"); rect(rm, cw, ch, 22, "#FFFFFF"); P(rm).setValue([cw / 2, ch / 2]);
        matte(mv, rm, TrackMatteType.ALPHA);
        var bd = shapeLayer(cc, "BORDER"); rect(bd, cw - 3, ch - 3, 21, null, "#FFFFFF", 3); P(bd).setValue([cw / 2, ch / 2]); O(bd).setValue(30);
        var fl = solid(cc, "#FFFFFF", "FLASH", cw, ch); anim(O(fl), [[0, 100], [7 * F, 0]], "in");
        var fm = shapeLayer(cc, "R2"); rect(fm, cw, ch, 22, "#FFFFFF"); P(fm).setValue([cw / 2, ch / 2]); matte(fl, fm, TrackMatteType.ALPHA);
        var L = comp.layers.add(cc); L.name = "CARD_" + i; L.startTime = c.t; L.motionBlur = true;
        var cx = x0 + i * (cw + gap) + cw / 2, cy = PR.y + ch / 2;
        anim(P(L), [[c.t, [cx, cy + 70]], [c.t + 6 * F, [cx, cy]]], "out");
        anim(S(L), [[c.t, [82, 82]], [c.t + 6 * F, [100, 100]], [PR.end - 4 * F, [100, 100]], [PR.end, [94, 94]]], "out");
        anim(O(L), [[c.t, 0], [c.t + 4 * F, 100], [PR.end - 4 * F, 100], [PR.end, 0]], "out");
        var cb = blurFx(L); anim(cb, [[c.t, 6], [c.t + 6 * F, 0], [PR.end - 4 * F, 0], [PR.end, 14]], "out");
        shadow(L, 65, 22, 50); glow(L, 22, 0.25, 70);
        span(L, c.t, PR.end);
        if (c.count) {
            var CS = PR.count_size || 40, ES = CS / 40; var ct = txt(comp, "000.0K", "AvenirNext-Bold", CS, "#FFFFFF", cx + 24 * ES, PR.y + ch + 44 * ES, {name: "COUNT_" + i});
            ct.property("ADBE Text Properties").property("ADBE Text Document").expression =
                "var v=linear(time," + (c.t + 0.1) + "," + (PR.end - 0.2) + "," + c.count[0] + "," + c.count[1] + "); v.toFixed(1)+'" + (c.unit || "K") + "';";
            var eye = shapeLayer(comp, "EYE_" + i);
            path(eye, [[-20, 0], [20, 0]], true, null, "#FFFFFF", 3.4, [[14, 12], [-14, -12]], [[14, -12], [-14, 12]]);
            ellipse(eye, 14, "#FFFFFF");
            P(eye).setValue([cx - 62 * ES, PR.y + ch + 44 * ES]); S(eye).setValue([100 * ES, 100 * ES]);
            var grpL = [ct, eye];
            for (var g = 0; g < 2; g++) {
                anim(O(grpL[g]), [[c.t + 0.1, 0], [c.t + 0.1 + 5 * F, 100], [PR.end - 4 * F, 100], [PR.end, 0]], "out");
                shadow(grpL[g], 70, 4, 14); span(grpL[g], c.t, PR.end);
            }
        }
    }

    // ---------- 6 flash → ขาวดำ + ข้อความกลางจอ ----------
    var fl2 = solid(comp, "#FFFFFF", "FLASH_BW"); anim(O(fl2), [[ST.start, 95], [ST.start + 7 * F, 0]], "in"); span(fl2, ST.start, ST.start + 0.3);
    for (var k = 0; k < ST.lines.length; k++) {
        var ln = ST.lines[k], toks = ln.tokens;
        var tEnd = (k + 1 < ST.lines.length) ? ST.lines[k + 1].tokens[0].t - 0.02 : ST.end;
        var Ls = [], wsum = 0, sp = ST.size * 0.12;
        for (var j = 0; j < toks.length; j++) { var T = pngL(proj, comp, toks[j].png, CXv, ST.y, "ST" + k + "_" + j); Ls.push(T); wsum += toks[j].png.w - 2 * toks[j].png.pad; }
        wsum += sp * (toks.length - 1); var xx = CXv - wsum / 2;
        for (var j = 0; j < toks.length; j++) {
            var T = Ls[j], wd = toks[j].png.w - 2 * toks[j].png.pad; P(T).setValue([xx + wd / 2, ST.y]); xx += wd + sp;
            shadow(T, 75, 4, 26);
            anim(P(T), [[toks[j].t - 0.01, [P(T).value[0], ST.y + 10]], [toks[j].t + 3 * F, [P(T).value[0], ST.y]]], "out");
            var outK = (ln.out == "slide") ? [[tEnd - 5 * F, 100], [tEnd, 0]] : [[tEnd - 4 * F, 100], [tEnd, 0]];
            anim(O(T), [[0, 0], [toks[j].t - 0.01, 0], [toks[j].t + 3 * F, 100]].concat(outK), "out");
            var tb = blurFx(T); anim(tb, [[tEnd - 5 * F, 0], [tEnd, 12]], "in");
            span(T, toks[j].t - 0.05, tEnd + 0.02);
        }
    }

    // ---------- 7 ประตูแสง ----------
    var box = shapeLayer(comp, "PORTAL_BOX"); rect(box, 56, 56, 10, "#FFFFFF"); glow(box, 60, 2.2, 10); box.motionBlur = true;
    var bx0 = PS.box_from, bx1 = PS.box_to;
    anim(P(box), [[PS.start, bx0], [t1, [(bx0[0] + bx1[0]) / 2, (bx0[1] + bx1[1]) / 2 - 40]], [PS.start + 0.27, bx1]], "inout");
    anim(S(box), [[PS.start, [70, 70]], [t1, [150, 150]], [PS.start + 0.27, [340, 340]], [t3, [4600, 4600]]], "in");
    anim(O(box), [[PS.start, 0], [PS.start + 2 * F, 100]], "out");
    span(box, PS.start, tSt);
    var wh = solid(comp, "#FFFFFF", "PORTAL_WHITE");
    anim(O(wh), [[t3 - 2 * F, 0], [t3 + F, 100], [tSt, 100], [tSt + 5 * F, 0]], "inout"); span(wh, t3 - 3 * F, tSt + 6 * F);

    // ---------- 8 เวทีผลงาน (precomp) ----------
    var SD = PS.end - tSt;
    var sc = proj.items.addComp("STAGE", CWv, CHv, 1, SD, FPS); sc.motionBlur = true; sc.shutterAngle = 180;
    var sbg = solid(sc, "#F1EFED", "BG"); var rr = fx(sbg, "ADBE Ramp");
    rr.property("ADBE Ramp-0001").setValue([CXv, RY]); rr.property("ADBE Ramp-0002").setValue(hex("#F8F6F3"));
    rr.property("ADBE Ramp-0003").setValue([CXv + 1050, RY]); rr.property("ADBE Ramp-0004").setValue(hex("#E1DCD6"));
    try { rr.property("ADBE Ramp-0005").setValue(2); } catch (e) {}
    var rings = shapeLayer(sc, "RINGS"); for (var q = 1; q <= 3; q++) ellipse(rings, 470 * q, null, "#000000", 5); P(rings).setValue([CXv, RY]); O(rings).setValue(2.5);
    var track = sc.layers.addNull(SD); track.name = "TRACK"; P(track).setValue([0, 0]); tr(track, "ADBE Anchor Point").setValue([0, 0]);
    var PH = PS.phone, LC = PS.label;
    for (var i = 0; i < PS.items.length; i++) {
        var it = PS.items[i], ox = i * CWv;
        var body = shapeLayer(sc, "PHONE_" + i); rect(body, PH.w, PH.h, 46, "#ECEAE7", "#FFFFFF", 1.5); P(body).setValue([ox + CXv, PH.top + PH.h / 2]); body.parent = track; shadow(body, 28, 26, 70);
        var med = imp(proj, JOB + "/" + it.media);
        var v = sc.layers.add(med); v.name = "SCREEN_" + i;
        var sw = PH.w - 20, shh = PH.h - 20;
        var s2 = (it.fit == "contain") ? Math.min(sw / med.width, shh / med.height) * 100 : Math.max(sw / med.width, shh / med.height) * 100;
        S(v).setValue([s2, s2]); P(v).setValue([ox + CXv, PH.top + PH.h / 2]); v.parent = track;
        var scrBg = shapeLayer(sc, "SCREEN_BG_" + i); rect(scrBg, sw, shh, 37, "#0C0C0E"); P(scrBg).setValue([ox + CXv, PH.top + PH.h / 2]); scrBg.parent = track; scrBg.moveAfter(v);
        var sm = shapeLayer(sc, "SCREEN_M_" + i); rect(sm, sw, shh, 37, "#FFFFFF"); P(sm).setValue([ox + CXv, PH.top + PH.h / 2]); sm.parent = track;
        matte(v, sm, TrackMatteType.ALPHA);
        var stl = PS.styles[it.style || "violet"];
        var lcy = LC.top + LC.h / 2;
        var lr = rampSolid(sc, "LABEL_" + i, CXv, lcy, LC.w, LC.h, stl[0], stl[1]);
        var lm = shapeLayer(sc, "LABEL_M_" + i); rect(lm, LC.w, LC.h, 30, "#FFFFFF"); P(lm).setValue([CXv, lcy]);
        // ramp solid เต็มจอ → ย้ายด้วย anchor ไม่ได้ จึงใช้ matte ที่ parent กับ track แล้วให้ ramp ตามด้วย parent
        P(lr).setValue([ox + CXv, CYv]); lr.parent = track; P(lm).setValue([ox + CXv, lcy]); lm.parent = track;
        matte(lr, lm, TrackMatteType.ALPHA); shadow(lr, 22, 22, 50);
        var dot = shapeLayer(sc, "DOT_" + i); rect(dot, 44, 12, 6, "#FFFFFF"); P(dot).setValue([ox + CXv, LC.top + 28]); O(dot).setValue(55); dot.parent = track;
        var tl = txt(sc, it.title, "AvenirNext-Bold", 62, stl[2], ox + CXv, lcy, {name: "TITLE_" + i}); tl.parent = track;
    }
    var btn = shapeLayer(sc, "BTN"); ellipse(btn, 68, "#FFFFFF"); path(btn, [[-5, -9], [4, 0], [-5, 9]], false, null, "#1A1A1E", 3.6); P(btn).setValue([PS.btn[0], PS.btn[1]]); shadow(btn, 25, 8, 22);
    var ring = shapeLayer(sc, "BTN_RING"); ellipse(ring, 100, null, "#3C5AC8", 3); P(ring).setValue([PS.btn[0], PS.btn[1]]); O(ring).setValue(0);
    var cur = shapeLayer(sc, "CURSOR"); path(cur, [[0, 0], [0, 43], [11, 32], [19, 50], [27, 46], [19, 29], [35, 29]], true, "#111111", "#FFFFFF", 3);
    tr(cur, "ADBE Anchor Point").setValue([0, 0]); cur.motionBlur = true;
    var cx0 = [PS.btn[0] + 70, PS.btn[1] + 120];
    var curKeys = [[0, cx0]], ringK = [], btnK = [];
    anim(O(cur), [[0.12, 0], [0.12 + 4 * F, 100]], "out");
    for (var k = 0; k < PS.clicks.length; k++) {
        var tc = PS.clicks[k] - tSt;
        anim(P(cur), [[tc - 0.28, cx0], [tc - 0.04, [PS.btn[0] - 4, PS.btn[1] - 2]], [tc + 0.12, [PS.btn[0] - 4, PS.btn[1] - 2]], [tc + 0.42, [cx0[0] - 20, cx0[1] - 30]]], "inout");
        anim(S(btn), [[tc, [86, 86]], [tc + 5 * F, [100, 100]]], "out");
        anim(O(ring), [[tc, 90], [tc + 0.32, 0]], "out"); anim(S(ring), [[tc, [50, 50]], [tc + 0.32, [130, 130]]], "out");
        var xf = -k * CWv, xt = -(k + 1) * CWv;
        anim(P(track), [[tc + F, [xf, 0]], [tc + 3 * F, [(xf + xt) / 2, 0]], [tc + 5 * F, [xt, 0]]], "inout");
    }
    for (var q = 1; q <= sc.numLayers; q++) { try { sc.layer(q).motionBlur = true; } catch (e) {} }
    var stg = comp.layers.add(sc); stg.name = "STAGE"; stg.startTime = tSt;
    var sb = blurFx(stg); anim(sb, [[tSt, 14], [tSt + 6 * F, 0]], "out");
    anim(S(stg), [[tSt, [106, 106]], [tSt + 6 * F, [100, 100]]], "out");
    span(stg, tSt, PS.end);

    // ---------- 9 ซับ (บทกลับหาคนพูด) ----------
    for (var i = 0; i < D.caps.length; i++) {
        var c = D.caps[i];
        var L = pngL(proj, comp, c.png, CXv, C.captions.y, "CAP_" + i);
        glow(L, 20, 0.4, 65); shadow(L, 80, 5, 18); L.motionBlur = true;
        anim(S(L), [[c.t - 0.01, [116, 116]], [c.t + 3 * F, [100, 100]]], "out");
        var cb = blurFx(L); anim(cb, [[c.t - 0.01, 8], [c.t + 3 * F, 0]], "out");
        span(L, c.t - 0.01, c.end);
    }

    // ---------- 10 vignette ----------
    var vg = solid(comp, "#000000", "VIGNETTE"); var vr = fx(vg, "ADBE Ramp");
    vr.property("ADBE Ramp-0001").setValue([CXv, CYv * 0.94]); vr.property("ADBE Ramp-0002").setValue([1, 1, 1]);
    vr.property("ADBE Ramp-0003").setValue([CXv + Math.max(CWv, CHv) * 0.6, CYv * 0.94]); vr.property("ADBE Ramp-0004").setValue([0, 0, 0]);
    try { vr.property("ADBE Ramp-0005").setValue(2); } catch (e) {}
    var VGA = (C.vignette === undefined) ? 55 : C.vignette;
    vg.blendingMode = BlendingMode.MULTIPLY; O(vg).setValue(VGA);
    hold(O(vg), [[0, VGA], [tSt, 0], [BK.start, VGA]]);
    vg.moveBefore(comp.layer("SUBJECT_MATTE"));
    // จัดลำดับ: ข้อความทั้งหมดอยู่บนสุด (เก็บ ref ก่อนแล้วค่อยย้าย)
    var top = [];
    for (var q = 1; q <= comp.numLayers; q++) { var nm = comp.layer(q).name; if (/^(CAP_|ST\d|STACK_|COUNT_|EYE_)/.test(nm)) top.push(comp.layer(q)); }
    for (var q = top.length - 1; q >= 0; q--) top[q].moveToBeginning();
    comp.layer("FLASH_BW").moveToBeginning(); comp.layer("PORTAL_WHITE").moveToBeginning(); comp.layer("PORTAL_BOX").moveToBeginning();

    // ---------- 11 outro: fade ดำแบบ cinematic + ตัวหนังสือ ----------
    if (C.outro) {
        var OU = C.outro;
        var bk = solid(comp, "#000000", "OUTRO_BLACK"); anim(O(bk), [[OU.start, 0], [OU.start + OU.fade, 100]], "inout"); span(bk, OU.start, DUR);
        var ot = txt(comp, OU.text, OU.font, OU.size, "#FFFFFF", CXv, CYv, {name: "OUTRO_TEXT", tracking: OU.tracking || 0});
        var t0 = OU.start + OU.fade * 0.6;
        anim(O(ot), [[t0, 0], [t0 + 1.0, 100], [DUR - 0.7, 100], [DUR - 0.05, 0]], "inout");
        anim(S(ot), [[t0, [108, 108]], [DUR, [100, 100]]], "out");
        var ob = blurFx(ot); anim(ob, [[t0, 24], [t0 + 1.0, 0]], "out");
        glow(ot, 30, 0.35, 70); span(ot, t0, DUR);
        bk.moveToBeginning(); ot.moveToBeginning();
    }
    var out = new File(JOB + "/ae/s87.aep"); proj.save(out);
    return "OK layers=" + comp.numLayers + " dur=" + DUR;
}
var __r;
app.beginSuppressDialogs();
try { __r = build(); } catch (e) {
    __r = "ERROR " + e.toString() + " line " + e.line;
    try { app.newProject(); var ec = app.project.items.addComp("ERR", 100, 100, 1, 1, 30); ec.comment = __r; app.project.save(new File(JOB + "/ae/error.aepx")); } catch (e2) {}
}
app.endSuppressDialogs(false);
__r;
'''
os.makedirs(f"{JOB}/ae", exist_ok=True); os.makedirs(f"{JOB}/comp", exist_ok=True)
js = lib + body.replace("__DATA__", json.dumps(data, ensure_ascii=False))
open(f"{JOB}/ae/build_s87.jsx", "w", encoding="utf-8-sig").write(js)   # BOM: ExtendScript อ่านไทยเป็น UTF-8
json.dump(sorted(events, key=lambda e: e["t"]), open(f"{JOB}/comp/events.json", "w"), indent=0)
json.dump({"dur": C["duration"], "engine": "s87-ae", "voice_end": C["voice"]["end"]}, open(f"{JOB}/comp/meta.json", "w"))
print(f"ae/build_s87.jsx · caps {len(caps)} · sfx {len(events)}")
