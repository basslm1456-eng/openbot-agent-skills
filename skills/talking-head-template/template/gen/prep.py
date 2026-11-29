#!/usr/bin/env python3
"""prep.py <job> — ฟุตคนพูด → work/master.mp4 + work/voice.wav ตาม config.prep (S87 Pearl Portal · AE)
config.prep = {"src":"src/raw.mp4", "keep":[[a,b],...] (CUT-14 · เวลาไฟล์ต้นฉบับ), "canvas":[W,H],
               "crop":[cw,ch,x0,y0] (ครอปจากต้นฉบับ · ไม่ใส่ = ทั้งภาพ), "fit":[vw,vh,x,y] (ขนาด/ตำแหน่งภาพในเฟรม · ไม่ใส่ = เต็มเฟรม),
               "feather":0 (ขอบภาพไล่เข้าแถบมืด px · 0 = เต็มเฟรมคม), "band":"#0A0B0D" (สีพื้นนอกภาพ), "extend_bottom":false (ต่อขอบล่างด้วยแถวล่างสุดเบลอ · 9:16)}
ไม่แก้ฟุตต้นฉบับ · ออก work/ ของงาน"""
import json, os, subprocess, sys
import numpy as np, cv2
FF = os.environ.get("FFMPEG") or ("/opt/homebrew/bin/ffmpeg" if os.path.exists("/opt/homebrew/bin/ffmpeg") else "ffmpeg")
JOB = os.path.abspath(sys.argv[1]); os.chdir(JOB)
c = json.load(open("config.json")); P = c["prep"]
W, H = P.get("canvas", c.get("canvas", [1920, 1080]))
VW, VH, X, Y = P.get("fit", [W, H, 0, 0]); FE = int(P.get("feather", 0))
hx = P.get("band", "#0A0B0D").lstrip("#"); BAND = np.array([int(hx[4:6], 16), int(hx[2:4], 16), int(hx[0:2], 16)], np.float32)
ry = np.ones(VH, np.float32); rx = np.ones(VW, np.float32)
if FE:
    e = np.linspace(0, 1, FE) ** 1.6
    if Y > 0: ry[:FE] = e
    if Y + VH < H: ry[-FE:] = np.minimum(ry[-FE:], e[::-1])
    if X > 0: rx[:FE] = e
    if X + VW < W: rx[-FE:] = e[::-1]
ramp = (ry[:, None] * rx[None, :])[:, :, None]
crop = P.get("crop"); vf = "fps=30," + (f"crop={crop[0]}:{crop[1]}:{crop[2]}:{crop[3]}," if crop else "") + f"scale={VW}:{VH}:flags=lanczos"
os.makedirs("work", exist_ok=True); os.makedirs("plan", exist_ok=True)
enc = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
                        "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "work/master.mp4"], stdin=subprocess.PIPE)
FS = VW * VH * 3; n = 0; BOT = H - Y - VH
for a, b in P["keep"]:
    dec = subprocess.Popen([FF, "-v", "error", "-ss", f"{a}", "-i", P["src"], "-t", f"{b - a}", "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while True:
        buf = dec.stdout.read(FS)
        if len(buf) < FS: break
        fr = np.frombuffer(buf, np.uint8).reshape(VH, VW, 3).astype(np.float32)
        out = np.empty((H, W, 3), np.float32); out[:] = BAND
        out[Y:Y + VH, X:X + VW] = fr * ramp + BAND * (1 - ramp)
        if P.get("extend_bottom") and BOT > 0:   # 9:16: ต่อขอบล่างด้วยแถวล่าง (เสื้อ) เบลอแนวนอน + ไล่มืด
            edge = cv2.GaussianBlur(fr[-24:].mean(0, keepdims=True), (0, 0), sigmaX=90, sigmaY=1)
            fade = (np.linspace(1.0, 0.0, BOT, dtype=np.float32) ** 1.8)[:, None, None] * 0.8
            ext = np.repeat(edge, BOT, 0) * fade + BAND * (1 - fade); k = 60; m = np.linspace(0, 1, k, dtype=np.float32)[:, None, None]
            out[Y + VH:, X:X + VW] = ext; out[Y + VH - k:Y + VH, X:X + VW] = fr[-k:] * (1 - m) + ext[:1] * m
        enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes()); n += 1
    dec.wait()
enc.stdin.close(); enc.wait()
K = P["keep"]
flt = "".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(K)) + "".join(f"[a{i}]" for i in range(len(K))) + f"concat=n={len(K)}:v=0:a=1[o]"
subprocess.run([FF, "-v", "error", "-y", "-i", P["src"], "-filter_complex", flt, "-map", "[o]", "-ac", "1", "-ar", "48000", "work/voice.wav"], check=True)
json.dump({"keep": K, "frames": n, "dur": round(n / 30, 3)}, open("plan/recut.json", "w"), indent=1)
print("frames", n, "dur", round(n / 30, 3))
