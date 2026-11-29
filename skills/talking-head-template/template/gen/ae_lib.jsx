// ae_lib.jsx — helper ของ S87 Pearl Portal (AE) · ถูกต่อเข้า build_s87.jsx โดย gen/build_ae.py · ห้ามแก้ไฟล์ที่ build แล้ว
var FPS = 30, F = 1 / 30;
function hex(h) { h = h.replace("#", ""); return [parseInt(h.substr(0, 2), 16) / 255, parseInt(h.substr(2, 2), 16) / 255, parseInt(h.substr(4, 2), 16) / 255]; }
function tr(L, name) { return L.property("ADBE Transform Group").property(name); }
function P(L) { return tr(L, "ADBE Position"); }
function S(L) { return tr(L, "ADBE Scale"); }
function O(L) { return tr(L, "ADBE Opacity"); }
function fx(L, match) { return L.property("ADBE Effect Parade").addProperty(match); }
function dimsOf(p) {
    var t = p.propertyValueType;
    if (t == PropertyValueType.TwoD) return 2;
    if (t == PropertyValueType.ThreeD) return 3;
    return 1;
}
// keys: [[t, v], ...] · ease: "out" | "in" | "inout" | "linear" | "hold"
function anim(p, keys, ease) {
    for (var i = 0; i < keys.length; i++) p.setValueAtTime(keys[i][0], keys[i][1]);
    var n = dimsOf(p);
    function E(inf) { var a = []; for (var d = 0; d < n; d++) a.push(new KeyframeEase(0, inf)); return a; }
    for (var i = 0; i < keys.length; i++) {
        var k = p.nearestKeyIndex(keys[i][0]);
        if (ease == "hold") { p.setInterpolationTypeAtKey(k, KeyframeInterpolationType.HOLD, KeyframeInterpolationType.HOLD); continue; }
        if (ease == "linear") { p.setInterpolationTypeAtKey(k, KeyframeInterpolationType.LINEAR, KeyframeInterpolationType.LINEAR); continue; }
        var inInf = 33, outInf = 33;
        if (ease == "out") { inInf = 88; outInf = 8; }
        if (ease == "in") { inInf = 8; outInf = 88; }
        if (ease == "inout") { inInf = 66; outInf = 66; }
        try { p.setTemporalEaseAtKey(k, E(inInf), E(outInf)); } catch (e) {}
    }
}
function hold(p, keys) { anim(p, keys, "hold"); }
function solid(comp, col, name, w, h) { return comp.layers.addSolid(hex(col), name, w || comp.width, h || comp.height, 1, comp.duration); }
function span(L, a, b) { L.inPoint = Math.max(a, 0); L.outPoint = b; }
// shape helpers -------------------------------------------------------------
function shapeLayer(comp, name) { var L = comp.layers.addShape(); L.name = name; return L; }
function grp(L) { var g = L.property("ADBE Root Vectors Group").addProperty("ADBE Vector Group"); return g; }
function rect(L, w, h, r, fill, stroke, sw, x, y) {
    var g = grp(L); var v = g.property("ADBE Vectors Group");
    var rc = v.addProperty("ADBE Vector Shape - Rect");
    rc.property("ADBE Vector Rect Size").setValue([w, h]); rc.property("ADBE Vector Rect Roundness").setValue(r);
    if (fill) { var f = v.addProperty("ADBE Vector Graphic - Fill"); f.property("ADBE Vector Fill Color").setValue(hex(fill)); }
    if (stroke) { var s = v.addProperty("ADBE Vector Graphic - Stroke"); s.property("ADBE Vector Stroke Color").setValue(hex(stroke)); s.property("ADBE Vector Stroke Width").setValue(sw || 2); }
    g.property("ADBE Vector Transform Group").property("ADBE Vector Position").setValue([x || 0, y || 0]);
    return g;
}
function ellipse(L, d, fill, stroke, sw, x, y) {
    var g = grp(L); var v = g.property("ADBE Vectors Group");
    var e = v.addProperty("ADBE Vector Shape - Ellipse"); e.property("ADBE Vector Ellipse Size").setValue([d, d]);
    if (fill) { var f = v.addProperty("ADBE Vector Graphic - Fill"); f.property("ADBE Vector Fill Color").setValue(hex(fill)); }
    if (stroke) { var s = v.addProperty("ADBE Vector Graphic - Stroke"); s.property("ADBE Vector Stroke Color").setValue(hex(stroke)); s.property("ADBE Vector Stroke Width").setValue(sw || 2); }
    g.property("ADBE Vector Transform Group").property("ADBE Vector Position").setValue([x || 0, y || 0]);
    return g;
}
function path(L, pts, closed, fill, stroke, sw, ins, outs) {
    var g = grp(L); var v = g.property("ADBE Vectors Group");
    var pg = v.addProperty("ADBE Vector Shape - Group");
    var sh = new Shape(); sh.vertices = pts; sh.closed = closed;
    if (ins) sh.inTangents = ins; if (outs) sh.outTangents = outs;
    pg.property("ADBE Vector Shape").setValue(sh);
    if (fill) { var f = v.addProperty("ADBE Vector Graphic - Fill"); f.property("ADBE Vector Fill Color").setValue(hex(fill)); }
    if (stroke) { var s = v.addProperty("ADBE Vector Graphic - Stroke"); s.property("ADBE Vector Stroke Color").setValue(hex(stroke)); s.property("ADBE Vector Stroke Width").setValue(sw || 2);
        try { s.property("ADBE Vector Stroke Line Cap").setValue(2); s.property("ADBE Vector Stroke Line Join").setValue(2); } catch (e) {} }
    return g;
}
// text ----------------------------------------------------------------------
function txt(comp, str, font, size, col, x, y, opt) {
    opt = opt || {};
    var L = comp.layers.addText(str); L.name = opt.name || str;
    var sp = L.property("ADBE Text Properties").property("ADBE Text Document"); var td = sp.value;
    td.resetCharStyle(); td.font = font; td.fontSize = size; td.fillColor = hex(col); td.applyFill = true; td.applyStroke = false;
    if (opt.tracking !== undefined) td.tracking = opt.tracking;
    td.justification = ParagraphJustification.CENTER_JUSTIFY;
    sp.setValue(td);
    var r = L.sourceRectAtTime(0, false);
    tr(L, "ADBE Anchor Point").setValue([r.left + r.width / 2, r.top + r.height / 2]);
    P(L).setValue([x, y]);
    return L;
}
function textWidth(L) { return L.sourceRectAtTime(0, false).width; }
function glow(L, radius, intensity, thr) {
    var g = fx(L, "ADBE Glo2");
    try { g.property("ADBE Glo2-0002").setValue(thr === undefined ? 45 : thr); g.property("ADBE Glo2-0003").setValue(radius || 30); g.property("ADBE Glo2-0004").setValue(intensity || 0.8); } catch (e) {}
    return g;
}
function blurFx(L) { var b = fx(L, "ADBE Gaussian Blur 2"); try { b.property("ADBE Gaussian Blur 2-0003").setValue(true); } catch (e) {} return b.property("ADBE Gaussian Blur 2-0001"); }
function shadow(L, op, dist, soft) {
    var d = fx(L, "ADBE Drop Shadow");
    try { d.property("ADBE Drop Shadow-0002").setValue(op || 60); d.property("ADBE Drop Shadow-0004").setValue(dist || 18); d.property("ADBE Drop Shadow-0005").setValue(soft || 40); } catch (e) {}
}
// ไล่สีบน→ล่าง ด้วย Gradient Ramp บน solid ที่ใช้ shape/text เป็น alpha matte (วางคู่กัน: matte อยู่บน)
function rampSolid(comp, name, x, y, w, h, c1, c2) {
    var s = solid(comp, "#ffffff", name, comp.width, comp.height);
    var r = fx(s, "ADBE Ramp");
    r.property("ADBE Ramp-0001").setValue([x, y - h / 2]); r.property("ADBE Ramp-0002").setValue(hex(c1));
    r.property("ADBE Ramp-0003").setValue([x, y + h / 2]); r.property("ADBE Ramp-0004").setValue(hex(c2));
    return s;
}
function matte(layer, matteLayer, type) {
    matteLayer.moveBefore(layer);
    layer.setTrackMatte(matteLayer, type || TrackMatteType.ALPHA);
    matteLayer.enabled = false;
}
function imp(proj, p) { return proj.importFile(new ImportOptions(new File(p))); }
// pop เข้า: scale from→100 + opacity + blur (n เฟรม)
function popIn(L, t, from, n, blurFrom) {
    anim(S(L), [[t, [from, from]], [t + n * F, [100, 100]]], "out");
    hold(O(L), [[0, 0], [t, 100]]);
    if (blurFrom) anim(blurFx(L), [[t, blurFrom], [t + n * F, 0]], "out");
}

// PNG ตัวหนังสือไทยจาก Chrome → เลเยอร์ (anchor กลางภาพ)
function pngL(proj, comp, png, x, y, name) {
    var it = imp(proj, png.file); var L = comp.layers.add(it); L.name = name; P(L).setValue([x, y]); return L;
}
