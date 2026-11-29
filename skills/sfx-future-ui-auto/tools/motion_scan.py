"""motion_scan.py — สแกนการขยับทุกเฟรมของคลิป (ใช้กับคลิปไม่มีเสียงพูด: motion text / UI / กราฟิก)

  python3 tools/motion_scan.py <คลิป.mp4> [--out <โฟลเดอร์>]

ได้ (ใน <out> ค่าเริ่มต้น = motion_<ชื่อคลิป>/):
  bursts.csv  = ทุกช่วงที่ภาพขยับ: t_start (เฟรมแรกที่เริ่มขยับ) · t_peak (ขยับแรงสุด) · t_end · strength · area (สัดส่วนจอที่ขยับ 0–1)
                · y (ตำแหน่งแนวตั้ง 0 บน – 1 ล่าง) · kind (เดาแบบหยาบ: flash/scene = เต็มจอ · move = กลาง · small = เล็ก)
  sheet_NN.jpg = แผ่นภาพทุก 0.2 วิ (6×5 = 30 ช่อง = 6 วิต่อแผ่น · ช่องที่ k ของแผ่น NN = วินาที (NN−1)×6 + k×0.2)
ใช้คู่กัน: ดูแผ่นภาพว่า "อะไร" ขยับ → เอาเวลาจาก bursts.csv (แม่นระดับเฟรม) ไปเขียน cues.csv
ไม่ใช่ตัวเลือกเสียง — แค่บอกเวลาและขนาดของการขยับ AI ต้องดูภาพเองทุกจุด
ต้องมี: python3 + numpy · ffmpeg
"""
import argparse, csv, subprocess, sys
from pathlib import Path
import numpy as np
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass
ap = argparse.ArgumentParser(); ap.add_argument("clip"); ap.add_argument("--out"); a = ap.parse_args()
CLIP = Path(a.clip); OUT = Path(a.out) if a.out else CLIP.with_name("motion_" + CLIP.stem); OUT.mkdir(parents=True, exist_ok=True)
fps = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", str(CLIP)], capture_output=True, text=True).stdout.strip()
fps = fps.strip(",").split(",")[0]; n_, d_ = (fps.split("/") + ["1"])[:2]; FPS = float(n_) / float(d_ or 1)
w, h = 135, 240
r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(CLIP), "-vf", f"scale={w}:{h}", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True)
F = np.frombuffer(r.stdout, np.uint8).reshape(-1, h, w).astype(np.float32)
D = np.abs(np.diff(F, axis=0)); en = D.mean(axis=(1, 2)); area = (D > 12).mean(axis=(1, 2))
ys = np.mgrid[0:h, 0:w][0]
cy = np.array([float((Di * ys).sum() / Di.sum()) / h if Di.sum() > 0 else 0.5 for Di in D])
base = np.percentile(en, 30); thr = max(base * 2.5, 0.35); act = en > thr
rows, i, n = [], 0, len(en)
le = np.log(en + 0.15)
while i < n:
    if not act[i]: i += 1; continue
    j = i
    while j + 1 < n and (act[j + 1] or (j + 2 < n and act[j + 2])): j += 1
    s = i                                              # ถอยหาเฟรมแรกที่เริ่มขยับจริง
    while s > 0 and le[s - 1] < le[s] - 0.05 and en[s - 1] > base * 1.2: s -= 1
    seg = en[i:j + 1]; pk = i + int(seg.argmax()); ar = float(area[i:j + 1].max())
    kind = "flash/scene" if ar > 0.6 else "move" if ar > 0.12 else "small"
    rows.append(dict(t_start=f"{(s + 1) / FPS:.3f}", t_peak=f"{(pk + 1) / FPS:.3f}", t_end=f"{(j + 1) / FPS:.3f}", strength=f"{float(seg.max()):.2f}",
                     area=f"{ar:.3f}", y=f"{cy[pk]:.2f}", kind=kind))
    i = j + 1
with open(OUT / "bursts.csv", "w", encoding="utf-8-sig", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["t_start"]); wr.writeheader(); wr.writerows(rows)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CLIP), "-vf", "fps=5,scale=240:-1,tile=6x5", "-q:v", "3", str(OUT / "sheet_%02d.jpg")], check=True)
print(f"{len(rows)} ช่วงขยับ · {len(F) / FPS:.1f} วิ · {FPS:g} fps → {OUT}")
