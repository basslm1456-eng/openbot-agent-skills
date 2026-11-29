"""auto_sfx.py — ใส่เสียงเอฟเฟกต์จากแพ็กลงคลิปอัตโนมัติ (เก็บเสียงพูดเดิมไว้)

ใช้คู่กับแพ็กที่มี placement.json แบบ "move" (SFX-Pack_NN_<ชื่อ>/placement.json)
สคริปต์นี้ถูกคัดลอกไปไว้ในแพ็กที่ <แพ็ก>/tools/auto_sfx.py · ต้นฉบับอยู่ที่ SFX_BRAIN/tools/auto_sfx.py

  python3 tools/auto_sfx.py --clip <คลิป.mp4> --cues <cues.csv> [--out <ผลลัพธ์.mp4>] [--review]

cues.csv (UTF-8) คอลัมน์:
  time_s   = วินาทีที่ภาพเกิดเหตุ (เฟรมที่คำลงจอ / ภาพเปลี่ยน / ไอคอนเด้ง)  [บังคับ]
  move     = ชื่อท่าในแพ็ก เช่น Swipe, PopIn, TXT_PopIn                    [บังคับ]
  what     = เกิดอะไรบนจอ (ไว้ให้คนอ่าน)                                      [ไม่บังคับ]
  file_n   = บังคับใช้ไฟล์ที่ n ของครอบครัว (1, 2, 3 …)                       [ไม่บังคับ]
  gain_db  = ปรับความดังจุดนี้ +/− dB                                         [ไม่บังคับ]
  keep     = 1 = ไม่ให้ตัวจัดระยะตัดจุดนี้                                      [ไม่บังคับ]

โหมด (--mode auto ค่าเริ่มต้น = ดูเองว่าคลิปมีเสียงพูดไหม):
  voice   = คลิปคนพูด: ตัวจัดระยะห่าง ≥ 0.8 วิ · ไม่จมเสียงพูด · −14 LUFS
  novoice = คลิปไม่มีเสียงพูด (motion text / UI / กราฟิกล้วน · ผ่านการเทส 70 คลิป 20 พ.ย.):
            วางถี่ได้ห่าง 0.15 วิ · ต่างชนิด (วูช + ป๊อป / วูช + กระแทก) ซ้อนได้ถ้าไม่ตรงจุดเดียวกัน (< 0.12 วิ)
            · เสียงไต่จบตรงจุดเฉลยได้และไม่ถูกตัด · ยกทั้งก้อนเท่ากันเป็น −16 LUFS (เหลือที่ใส่เพลง) · peak ≤ −1.5 dB
ได้: <out>.mp4 (เสียงพูด + เอฟเฟกต์ · −14 LUFS คนพูด / −16 LUFS ไม่มีเสียงพูด · peak ≤ −1.5 dB) · <out>_placed.csv (จุดที่ใส่จริง) · <out>_dropped.csv (จุดที่ตัดออกเพราะชิด/ซ้อน)
     --review เพิ่ม <out>_review.mp4 มีป้ายชื่อเสียงบนจอ ไว้ตรวจ
กฎที่ใช้ (ผ่านการฟังกับคลิปจริงแล้ว): ตัวจัดระยะ (จังหวะเดียว = เสียงเดียว · ห่าง < 0.8 วิ เก็บตัวสำคัญ (คนพูด) / 0.15 วิ (ไม่มีเสียงพูด) · แนวเดียวกันห่างตามกลุ่ม)
· ครอบครัวสลับวน ไม่ใช้ไฟล์เดิมซ้ำภายใน 2.5 วิ · เสียงนำภาพ 0.05 วิ · ไม่จมเสียงพูด (เบากว่าเสียงพูดเกิน 5 dB ยกให้ ≤ +16 dB)
ต้องมี: python3 + numpy · ffmpeg
"""
import argparse, csv, json, subprocess, sys
from pathlib import Path
import numpy as np

for _s in (sys.stdout, sys.stderr):          # Windows: ข้อความไทยไม่พังเวลาโปรแกรมอื่นอ่านผล (cp1252)
    try: _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception: pass

SR = 48000
LEAD = 0.05
FAMILY_GAP = 2.5
VOICE_FLOOR = -5        # เสียงเอฟเฟกต์ต้องเบากว่าเสียงพูดไม่เกิน 5 dB (20 พ.ย.: −12 เบาไป ถูกเสียงพูดกลบ)
SAME, NEAR = 0.30, 0.80          # คลิปคนพูด
GROUP_GAP = {"whoosh": 2.5, "hit": 1.5, "boom": 6.0, "build": 4.0, "ui": 0.8, "micro": 0.1}
NV_SAME, NV_NEAR = 0.12, 0.15    # คลิปไม่มีเสียงพูด (เทส 20 พ.ย.: ระยะแบบคนพูดตัดจุด UI ทิ้งเกินครึ่ง)
NV_GROUP_GAP = {"whoosh": 1.0, "hit": 1.0, "boom": 3.0, "build": 3.0, "ui": 0.15, "micro": 0.1}
CLS = {"whoosh": "w", "ui": "u", "micro": "u", "hit": "h", "boom": "h", "build": "b"}
TARGET_NOVOICE = -16.0           # ไม่มีเสียงพูด: ยกทั้งก้อนเท่ากัน (ไม่บีบ) เหลือที่ให้ใส่เพลงทีหลัง

ap = argparse.ArgumentParser()
ap.add_argument("--clip", required=True)
ap.add_argument("--cues", required=True)
ap.add_argument("--out")
ap.add_argument("--pack", help="โฟลเดอร์แพ็ก (ค่าเริ่มต้น: โฟลเดอร์แม่ของ tools/)")
ap.add_argument("--review", action="store_true")
ap.add_argument("--no-referee", action="store_true", help="ไม่ใช้ตัวจัดระยะ (ใส่ทุกจุดตามที่เขียน)")
ap.add_argument("--mode", choices=["auto", "voice", "novoice"], default="auto", help="auto = ดูเองว่ามีเสียงพูดไหม")
a = ap.parse_args()

PACK = Path(a.pack) if a.pack else Path(__file__).resolve().parents[1]
SOUND = next((d / "Sound" for d in [PACK, *PACK.parents] if (d / "Sound").is_dir()), PACK)   # ฉบับส่ง: เสียงอยู่ใน Sound/ ข้างโฟลเดอร์งาน
P = json.loads((PACK / "placement.json").read_text(encoding="utf-8"))
MOVES = P["roles"]
ALIAS = {k.lower(): k for k in MOVES}
for k, m in MOVES.items():
    ALIAS[m.get("code", "").lower() + "_" + k.lower()] = k
for std, k in P.get("std_roles", {}).items():
    ALIAS.setdefault(std.lower(), k)
CLIP = Path(a.clip)
OUT = Path(a.out) if a.out else CLIP.with_name(CLIP.stem + "_sfx.mp4")


def dec(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(np.float64)


def duration(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    return float(r.stdout.strip())


def move_of(name):
    k = ALIAS.get(name.strip().lower())
    if not k:
        sys.exit(f'ไม่รู้จักท่า "{name}" · ท่าในแพ็กนี้: {", ".join(MOVES)}')
    return k


# ---------- เสียงพูด (ดูก่อน เพื่อเลือกโหมด) ----------
dur = duration(CLIP)
voice = dec(CLIP)
if len(voice) == 0:
    voice = np.zeros((int(dur * SR), 2))
VW = int(0.05 * SR)
vrms = lambda y: 20 * np.log10(np.sqrt(np.convolve((y ** 2).mean(1), np.ones(VW) / VW, "valid")).max() + 1e-9) if len(y) > VW else -99
_e = np.sqrt(np.convolve((voice ** 2).mean(1), np.ones(VW) / VW, "same")); _g = int(0.05 * SR)
_m = np.array([_e[i:i + _g].max() for i in range(0, len(_e), _g)]) if len(_e) else np.zeros(1)
LEV = [20 * np.log10(_m[max(0, k - 5):k + 8].max() + 1e-9) for k in range(len(_m))]
vlev = lambda t: LEV[min(len(LEV) - 1, max(0, int(round(t / 0.05))))]
has_voice = {"voice": True, "novoice": False}.get(a.mode, max(LEV) > -50)
NOVOICE = not has_voice
if NOVOICE:
    SAME, NEAR, GROUP_GAP = NV_SAME, NV_NEAR, NV_GROUP_GAP
print("โหมด:", "คลิปไม่มีเสียงพูด (วางถี่ · −16 LUFS)" if NOVOICE else "คลิปคนพูด (−14 LUFS)")

# ---------- อ่าน cue ----------
cues = []
for r in csv.DictReader(open(a.cues, encoding="utf-8-sig")):
    if not (r.get("time_s") or "").strip():
        continue
    k = move_of(r["move"]); m = MOVES[k]
    cues.append(dict(t=float(r["time_s"]), key=k, what=r.get("what", ""), n=int(r["file_n"]) if (r.get("file_n") or "").strip() else 0,
                     pg=float(r["gain_db"]) if (r.get("gain_db") or "").strip() else 0.0, keep=(r.get("keep") or "").strip() == "1",
                     group=m["group"], pri=m["priority"] + (100 if (r.get("keep") or "").strip() == "1" else 0)))
    if NOVOICE and m["group"] == "build": cues[-1]["keep"] = True; cues[-1]["pri"] += 100   # เสียงไต่ไม่ถูกตัด
CACHE = {}
def snd(f):
    if f not in CACHE: CACHE[f] = dec(SOUND / f)
    return CACHE[f]
for c in cues:   # เสียงไต่ "กินเวลา" ก่อนจุด
    m = MOVES[c["key"]]
    c["span"] = len(snd(m["files"][0])) / SR if m["align"] == "end" and (not NOVOICE or m["group"] == "build") else 0.0   # ไม่มีเสียงพูด: หดเข้า (วูช) ไม่กินช่วงก่อนจุด


# ---------- ตัวจัดระยะ ----------
def gap(x, y):
    a0, a1 = x["t"] - x["span"], x["t"]; b0, b1 = y["t"] - y["span"], y["t"]
    return max(0.0, max(a0, b0) - min(a1, b1))

pair_ok = {frozenset(p) for p in P.get("pair_ok", [])}
keep, dropped = [], []
for c in sorted(cues, key=lambda c: (-c["pri"], c["t"])):
    why = None
    if not a.no_referee and not c["keep"]:
        for k in keep:
            d = gap(c, k)
            if frozenset((c["key"], k["key"])) in pair_ok and abs(c["t"] - k["t"]) < SAME: continue
            if NOVOICE:
                if (c["group"] == "build") != (k["group"] == "build"): continue   # เสียงไต่จบตรงจุดเฉลย = ตั้งใจซ้อน
                if CLS.get(c["group"]) != CLS.get(k["group"]):   # คนละชนิดซ้อนกันได้ถ้าไม่ตรงจุดเดียวกัน
                    if d < SAME and frozenset((c["key"], k["key"])) not in pair_ok: why = f"ซ้อนกับ {k['key']} @{k['t']:.2f}"; break
                    continue
            if d < SAME: why = f"ซ้อนกับ {k['key']} @{k['t']:.2f}"
            elif d < NEAR: why = f"ชิดกับ {k['key']} @{k['t']:.2f}"
            elif c["group"] == k["group"] and d < GROUP_GAP.get(c["group"], 0): why = f"แนวเสียงเดียวกับ {k['key']} @{k['t']:.2f}"
            if why: break
    (dropped if why else keep).append(dict(c, why=why))
keep.sort(key=lambda c: c["t"]); dropped.sort(key=lambda c: c["t"])


# ---------- วางเสียง ----------
sfx = np.zeros_like(voice); rows = []; turn, last = {}, {}
for c in keep:
    k, t = c["key"], c["t"]; m = MOVES[k]; fam = m["files"]
    if c["n"]:
        f = fam[(c["n"] - 1) % len(fam)]
    else:
        i = turn.get(k, 0)
        for j in range(len(fam)):
            if t - last.get(fam[(i + j) % len(fam)], -99) >= FAMILY_GAP: i += j; break
        f = fam[i % len(fam)]; turn[k] = i + 1
    last[f] = t
    x = snd(f) * 10 ** (m["gain_db"] / 20)
    auto = 0.0
    if has_voice and m["align"] != "end":
        auto = float(np.clip(VOICE_FLOOR - (vrms(x) - vlev(t)), 0, 16))
    x = x * 10 ** ((auto + c["pg"]) / 20)
    e = np.sqrt(np.convolve((x ** 2).mean(1), np.ones(200) / 200, "same")); pk = int(np.argmax(e)) / SR
    al, off = m["align"], m.get("align_offset", 0.0)
    if al == "end": start = t - len(x) / SR + off
    elif al == "start": start = t + off
    elif al == "peak_at": start = t + off - pk
    else: start = t - pk - LEAD
    s0 = int(round(start * SR)); s = max(0, -s0); s0 = max(0, s0)
    n = min(len(x) - s, len(sfx) - s0)
    if n > 0: sfx[s0:s0 + n] += x[s:s + n]
    rows.append(dict(time_s=f"{t:.3f}", timecode=f"{int(t // 60):02d}:{t % 60:06.3f}", move=k, file=f, what=c["what"],
                     sound_starts=f"{start:.3f}", gain_db=f"{m['gain_db'] + auto + c['pg']:+.1f}", auto_lift_db=f"{auto:.1f}",
                     vs_voice_db=f"{vrms(x) - vlev(t):.1f}" if has_voice else ""))

tmp = OUT.with_name(OUT.stem + "_mix.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", str(tmp)],
               input=(voice + sfx).astype(np.float32).tobytes(), check=True)
AF = "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false,aresample=48000"
if NOVOICE:   # ยกทั้งก้อนเท่ากัน + ลิมิตเตอร์ (ทำที่ 192k กันพีคระหว่างแซมเปิล) วนปรับจนได้ TARGET_NOVOICE · พีคจริงหลังบีบ AAC ≤ −1.5
    import re
    def meas(f):
        e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]), float(re.findall(r"Peak:\s+(-?[\d.inf]+) dBFS", e)[-1])
    lim = OUT.with_name(OUT.stem + "_lim.wav"); g = TARGET_NOVOICE - meas(tmp)[0]; ceil = 0.72
    for _ in range(4):
        for _ in range(5):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-af",
                            f"volume={g:.2f}dB,aresample=192000,alimiter=limit={ceil:.3f}:attack=1:release=50:level=false,aresample=48000",
                            "-c:a", "pcm_f32le", str(lim)], check=True)
            d_ = TARGET_NOVOICE - meas(lim)[0]
            if abs(d_) < 0.2: break
            g += d_
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CLIP), "-i", str(lim), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "256k", "-shortest", str(OUT)], check=True)
        tp = meas(OUT)[1]
        if tp <= -1.5: break
        ceil *= 10 ** ((-1.6 - tp) / 20)
    lim.unlink()
else:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CLIP), "-i", str(tmp), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", AF, "-c:a", "aac", "-b:a", "256k", "-shortest", str(OUT)], check=True)

if a.review:
    font = next((p for p in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
                             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] if Path(p).exists()), None)
    col = {"01": "0x7FD3FF", "02": "0xFFD24A", "03": "0xFF6B5A", "04": "0xC59BFF", "05": "0x6BE39A"}
    vf = []
    for i, r in enumerate(rows):
        t = float(r["time_s"]); end = min(t + 1.2, float(rows[i + 1]["time_s"]) - 0.05) if i + 1 < len(rows) else t + 1.2
        fo = f"fontfile='{font.replace(':', chr(92) + ':')}':" if font else ""
        lab = Path(r["file"]).stem
        vf.append(f"drawtext={fo}text='{lab}':x=(w-text_w)/2:y=150:fontsize=54:fontcolor=black:box=1:"
                  f"boxcolor={col.get(MOVES[r['move']]['category'][:2], '0xFFFFFF')}@0.92:boxborderw=18:enable='between(t,{t - 0.08:.3f},{end:.3f})'")
    lab_f = OUT.with_name(OUT.stem + "_labels.txt"); lab_f.write_text(",\n".join(vf) or "null", encoding="utf-8")
    # ffmpeg ≥ 7 อ่านฟิลเตอร์จากไฟล์ด้วย -/vf · รุ่นเก่าใช้ -filter_script:v
    new_ff = subprocess.run(["ffmpeg", "-hide_banner", "-h", "full"], capture_output=True, text=True).stdout.find("filter_script") < 0
    fopt = ["-/vf", str(lab_f)] if new_ff else ["-filter_script:v", str(lab_f)]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CLIP), "-i", str(tmp), *fopt, "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-af", AF, "-c:a", "aac", "-b:a", "256k",
                    "-shortest", str(OUT.with_name(OUT.stem + "_review.mp4"))], check=True)
    lab_f.unlink()
tmp.unlink()

def wcsv(p, rs, fields):
    with open(p, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(rs)
wcsv(OUT.with_name(OUT.stem + "_placed.csv"), rows, ["time_s", "timecode", "move", "file", "what", "sound_starts", "gain_db", "auto_lift_db", "vs_voice_db"])
wcsv(OUT.with_name(OUT.stem + "_dropped.csv"), [dict(time_s=f"{c['t']:.3f}", move=c["key"], what=c["what"], why=c["why"]) for c in dropped],
     ["time_s", "move", "what", "why"])
from collections import Counter
print(f"ใส่ {len(rows)} จุด · ตัด {len(dropped)} จุด · {dict(Counter(r['move'] for r in rows))}")
print("→", OUT)
