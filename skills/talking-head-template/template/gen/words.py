"""words.py (รันในโฟลเดอร์งาน) — plan/text.txt (ข้อความที่แก้แล้ว) + เวลาระดับตัวอักษรจาก whisper → plan/words.json [{w,s,e}] (เวลาของไฟล์ที่ตัดแล้ว)"""
import json, difflib
from pythainlp.tokenize import word_tokenize
from pythainlp.corpus.common import thai_words
from pythainlp.util import dict_trie
TEXT = open("plan/text.txt", encoding="utf-8").read().strip()   # ข้อความที่แก้แล้ว (คำพูดจริงของงาน)
chars = json.load(open('plan/chars.json'))
wt = ''.join(c[0] for c in chars)
sm = difflib.SequenceMatcher(None, wt, TEXT, autojunk=False)
tmap = [None] * len(TEXT)
for blk in sm.get_matching_blocks():
    for k in range(blk.size): tmap[blk.b + k] = (chars[blk.a + k][1], chars[blk.a + k][2])
# เติมช่องที่ไม่แมตช์ด้วยการ interpolate
idx = [i for i, v in enumerate(tmap) if v]
for i in range(len(TEXT)):
    if tmap[i] is None:
        p = max([j for j in idx if j < i], default=idx[0]); n = min([j for j in idx if j > i], default=idx[-1])
        if p == n: tmap[i] = tmap[p]; continue
        f = (i - p) / (n - p); s = tmap[p][1] + f * (tmap[n][0] - tmap[p][1]); tmap[i] = (s, s)
trie = dict_trie(set(thai_words()) | set(open("plan/extra_words.txt", encoding="utf-8").read().split() if __import__("os").path.exists("plan/extra_words.txt") else []))
out = []; pos = 0
for tok in word_tokenize(TEXT, custom_dict=trie, keep_whitespace=True):
    a, b = pos, pos + len(tok); pos = b
    if not tok.strip(): continue
    out.append({"w": tok, "s": round(tmap[a][0], 3), "e": round(max(tmap[b - 1][1], tmap[a][0] + 0.05), 3)})
for k in range(len(out) - 1):   # เวลาเริ่มไม่ถอยหลัง
    if out[k + 1]["s"] < out[k]["s"]: out[k + 1]["s"] = out[k]["s"]
json.dump(out, open('plan/words.json', 'w'), ensure_ascii=False, indent=0)
print(' | '.join(f"{w['s']:.2f} {w['w']}" for w in out))
