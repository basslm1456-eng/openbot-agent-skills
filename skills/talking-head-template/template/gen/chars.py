"""whisper-cli -ml 1 -ojf → เวลาระดับตัวอักษร (token ตัด UTF-8 กลางตัว → ต่อ byte ก่อนแล้วค่อย decode)"""
import json
raw = open('plan/wr.json', 'rb').read().decode('utf-8', 'surrogateescape')
d = json.loads(raw)
bs = bytearray(); bt = []
for seg in d['transcription']:
    for tk in seg.get('tokens', []):
        tx = tk['text']
        if tx.startswith('[_'): continue
        b = tx.encode('utf-8', 'surrogateescape'); s = tk['offsets']['from'] / 1000; e = tk['offsets']['to'] / 1000
        for i in range(len(b)): bt.append((s, e))
        bs += b
txt = bs.decode('utf-8', 'replace')
# char → เวลา (byte แรกของ char)
chars = []; i = 0
for ch in txt:
    n = len(ch.encode('utf-8')); chars.append((ch, bt[i][0], bt[i + n - 1][1])); i += n
json.dump(chars, open('plan/chars.json', 'w'), ensure_ascii=False)
print(txt)
