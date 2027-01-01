exec(open('lib.py').read())
import re
BASE = 0xFF000000
def rx(a, b):
    out, i = [], a
    while i < b:
        v = struct.unpack('<I', P2[i:i+4])[0] if i + 4 <= len(P2) else 0
        if (v >= 0xFF000000 and v < 0xFFFF0000) or 0x01000000 <= v < 0x01400000: out.append(b'....'); i += 4
        else: out.append(re.escape(P2[i:i+2])); i += 2
    return re.compile(b''.join(out), re.S), sum(x != b'....' for x in out) * 2
def locate(t):
    for before, after in ((0, 48), (32, 32), (48, 0), (0, 24), (24, 0), (16, 16), (0, 14)):
        r, fixed = rx(t - before, t + after)
        if fixed < 10: continue
        h = []
        for m in r.finditer(P3):
            if m.start() % 2 == 0: h.append(m.start() + before)
            if len(h) > 1: break
        if len(h) == 1: return h[0]
    return None
BLK = [(0xca000, 0xcf5e8), (0xcf802, 0xcfd38), (0xf0000, 0xf0e48), (0x1f0000, 0x1f5d04)]
inb = lambda o: any(a <= o < b for a, b in BLK)
for a, b in BLK[:3]:
    refs = sorted({(v - BASE) // 8 for o in range(a, b - 3, 2) for v in [struct.unpack('<I', K2[o:o+4])[0]] if 0xFF000000 <= v < 0xFFFF0000 and v % 8 == 0 and not inb((v - BASE) // 8)})
    got = {t: locate(t) for t in refs}
    miss = [t for t, h in got.items() if h is None]
    print(f'block {a:06x}: {len(refs) - len(miss)} of {len(refs)} located; missing', [hex(t) for t in miss][:14])
print('hooks:')
for a, b in regions(P2, K2):
    if inb(a): continue
    h = locate(a & ~1); print(f'  {a:06x} {b - a:5} -> {h if h is None else hex(h)}')
