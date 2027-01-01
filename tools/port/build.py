"""MK Trilogy: move the installed rc2 Korean patch (variant ke) onto rc3."""
import os, pickle, struct, zipfile
exec(open('a4.py').read().split("for a, b in BLK[:3]:")[0])
u16 = lambda P, o: struct.unpack('<H', P[o:o+2])[0]
u32 = lambda P, o: struct.unpack('<I', P[o:o+4])[0]
OFF = lambda v: (v - 0xFF000000) // 8
ADR = lambda o: 0xFF000000 + 8 * o
isrom = lambda v: 0xFF000000 <= v < 0xFFFF0000 and v % 8 == 0
BLOCKS = [(0xca000, 0xcf5e8, 0xe0000), (0xcf802, 0xcfd38, 0xe5802),
          (0xf0000, 0xf0e48, 0xe8000), (0x1f0000, 0x1f5d04, 0x1f2000)]

ext = {}
for i in range(3): ext.update(pickle.load(open(f'res{i}.pkl', 'rb')))
ext.update({0x1000f4: 0x100152, 0x1f8168: 0x1f83cc, 0x13d946: 0x13da12, 0x13e802: 0x13e8fa,
            0x13e88a: 0x13e9ae, 0x13dd5c: 0x13de28, 0x13f5c2: 0x13f712, 0x13f2f2: 0x13f442,
            0x13cae6: 0x13cbb2, 0x13ca5a: 0x13cb26, 0x13ca02: 0x13cace, 0x13b55c: 0x13b628,
            0x783b8: 0x7c700, 0x8014a: 0x849be, 0x8025e: 0x84ae4})
assert ext[OFF(0xff9b5cc0)] == OFF(0xff9b6220)

def moved(t):
    for a, b, n in BLOCKS:
        if a <= t <= b: return n + t - a

def remap(v):
    t = OFF(v)
    m = moved(t)
    if m is None: m = ext.get(t)
    return None if m is None else ADR(m)

P = bytearray(P3)
# 1) relocated blocks
for a, b, n in BLOCKS:
    assert all(c == 0xff for c in P3[n:n+b-a]), hex(n)
    d = bytearray(K2[a:b]); o = 0; done = 0
    while o <= len(d) - 4:
        v = u32(d, o)
        if isrom(v) and (r := remap(v)) is not None:
            d[o:o+4] = struct.pack('<I', r); o += 4; done += 1
        else:
            o += 2
    P[n:n+len(d)] = d
    print(f'block {a:06x} -> {n:06x} len {len(d)} pointers {done}')

# 1b) CMPI operands are stored bit-inverted, so the pointer pass above cannot see them
for o, old, new in ((0xca000, 0x9e5b0, ext[0x9e5b0]),        # start of the English string range
                    (0xca078, 0x1706c2, 0x170926),           # from rc3's own CMPI at the hooked sites
                    (0xca080, 0x1f0000, moved(0x1f0000))):   # "already Korean" lower bound
    assert u32(K2, o+2) ^ 0xffffffff == ADR(old), hex(o)
    P[o-0xca000+0xe0000+2:o-0xca000+0xe0000+6] = struct.pack('<I', ADR(new) ^ 0xffffffff)
assert u32(P3, 0x171cee+2) ^ 0xffffffff == ADR(0x170926)

# 2) hooks in original code
hooks = 0
for a, b in regions(P2, K2, 8):
    if any(x <= a < y for x, y, _ in BLOCKS) or 0xa0d00 <= a < 0xa2900: continue
    h = locate(a); assert h is not None, hex(a)
    P[h:h+b-a] = K2[a:b]
    for o in range((a - 4) & ~1, b, 2):
        v = u32(K2, o)
        if v != u32(P2, o) and isrom(v) and moved(OFF(v)) is not None:
            P[h+o-a:h+o-a+4] = struct.pack('<I', remap(v))
    hooks += 1
print('hooks', hooks)

# 3) profile / ending string tables
slots = 0
for s in range(0xa26e6, 0xa28fa, 4):
    if 0xa2806 <= s < 0xa2866: continue
    if u32(P2, s) == u32(K2, s): continue
    d = 0x87ca if s < 0xa2866 else 0x87d0
    v = u32(K2, s); assert moved(OFF(v)) is not None, hex(s)
    P[s+d:s+d+4] = struct.pack('<I', remap(v)); slots += 1
assert slots >= 40, slots
assert u32(P3, 0xab036) >> 24 == 0xff
P[0xaafd4:0xaaff4] = bytes(0x20)
print('string slots', slots)

# 4) story line images
def group(Z, patch=None):
    a = []
    for i in (2, 3, 4, 5):
        n = 'mk3trlgy.u10%d' % i; buf = bytearray(Z.read(n))
        if patch:
            for o, d in recs(patch[n]): buf[o:o+len(d)] = d
        a.append(np.frombuffer(bytes(buf), np.uint8))
    out = np.empty(len(a[0]) * 4, np.uint8)
    for k in range(4): out[k::4] = a[3-k]
    return out
GK = group(A, g['variants']['ke']); G3 = group(B); GB = 0x0E000000
BITS = np.unpackbits(G3, bitorder='little'); KBITS = np.unpackbits(GK, bitorder='little')

def header(Pr, o):
    w, h, xo, yo, ga, c = struct.unpack('<HHHHIH', Pr[o:o+14]); return w, h, xo, yo, ga, c, u32(Pr, o+14)

def bitlen(bits, start, w, h, ctrl):
    bpp = (ctrl >> 12) & 7 or 8; p = start
    for _ in range(h):
        n = w
        if ctrl & 0x80:
            c = sum(int(bits[p+i]) << i for i in range(8)); p += 8
            n = max(0, w - ((c & 15) << ((ctrl >> 8) & 3)) - ((c >> 4) << ((ctrl >> 10) & 3)))
        p += n * bpp
    return p - start

kh = [header(K2, 0xa0e68 + 18*i) for i in range(27)] + [header(K2, 0xa1106 + 18*i) for i in range(22)]
kx = [u16(K2, 0xa0d88 + 8*i + 4) for i in range(27)] + [u16(K2, 0xa104e + 8*i + 4) for i in range(22)]
REG0, REG1 = 0x0FA233E0, 0x0FAC07E0      # rc3 English images of pages 1 and 2
pos = REG0; place = []
for w, h, xo, yo, ga, c, pal in kh:
    n = bitlen(KBITS, ga - GB, w, h, c)
    BITS[pos-GB:pos-GB+n] = KBITS[ga-GB:ga-GB+n]; place.append(pos); pos += n
blank = pos; BITS[pos-GB:pos-GB+4*12*4] = 0; pos += 4*12*4
print(f'images {pos-REG0} bits of {REG1-REG0}'); assert pos <= REG1

HT = 0xa7d46
mine = {HT + 18*i for i in list(range(50)) + list(range(89, 96))}
others = [o for o in range(8, len(P3)-4, 2) if REG0 <= u32(P3, o) < REG1 and o - 8 not in mine and 0 < u16(P3, o-8) < 420 and 0 < u16(P3, o-6) < 260]
assert not others, [hex(o) for o in others[:8]]

line = lambda j: None if j == 14 else (j if j < 14 else j - 1)   # header slot -> Korean line
for j in range(50):
    o = HT + 18*j; pal = u32(P3, o+14); k = line(j)
    if k is None: w, h, xo, yo, ga, c = 4, 12, 0, 0, blank, 0x4000
    else: w, h, xo, yo, _, c, _ = kh[k]; ga = place[k]
    P[o:o+18] = struct.pack('<HHHHIHI', w, h, xo, yo, ga, c, pal)
def setrow(at, slot_hdr, x):
    P[at:at+6] = struct.pack('<IH', ADR(slot_hdr), x)
for j in range(21):                       # page 1
    at = 0xa78e2 + 8*j; assert u32(P3, at) == ADR(HT + 18*j)
    setrow(at, HT + 18*j, 200 if j == 14 else kx[line(j)])
for i in range(29):                       # page 2 and its second layout
    j = 21 + i
    at = 0xa799e + 8*i; assert u32(P3, at) == ADR(HT + 18*j)
    setrow(at, HT + 18*j, kx[line(j)])
    setrow(0xa7c2a + 8*i, HT + 18*j, kx[line(j)])

G = np.packbits(BITS, bitorder='little')
out = {'mk3trlgy.u54': bytes(P[0::2]), 'mk3trlgy.u63': bytes(P[1::2])}
for j in range(4): out['mk3trlgy.u10%d' % (2+j)] = G[(3-j)::4].tobytes()
# 5) Korean font, same free area as rc2
for n in ('umk-u110.bin', 'umk-u111.bin', 'umk-u112.bin', 'umk-u113.bin'):
    a, b = A.read(n), bytearray(B.read(n))
    for o, d in recs(g['variants']['ke'][n]):
        assert b[o:o+len(d)] == a[o:o+len(d)], (n, 'font area is used in rc3')
        b[o:o+len(d)] = d
    out[n] = bytes(b)

os.makedirs('out_port', exist_ok=True)
with zipfile.ZipFile('out_port/mk3trlgy.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n in B.namelist():
        data = out.get(n, B.read(n)); assert len(data) == len(B.read(n)), n
        z.writestr(n, data)
print('built', sorted(out))
