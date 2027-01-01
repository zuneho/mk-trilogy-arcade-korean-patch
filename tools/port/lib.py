import json, base64, zlib, struct, zipfile
import numpy as np
s = open(r'G:\sharedWorkspace\workspace\mortal-kombat-classic\src\template.html', encoding='utf-8').read()
i = s.index('id="data">') + len('id="data">'); D = json.loads(s[i:s.index('</script>', i)])
g = [x for x in D if x['set'] == 'mk3trlgy'][0]; blob = zlib.decompress(base64.b64decode(g['data']))
def recs(p):
    q = p[1]; out = []
    while q < p[1] + p[2]:
        off, n = struct.unpack('>II', blob[q:q+8]); out.append((off, blob[q+8:q+8+n])); q += 8 + n
    return out
A = zipfile.ZipFile('out_rc2/fbneo/mk3trlgy.zip'); B = zipfile.ZipFile('out_rc3/fbneo/mk3trlgy.zip')
def prog(Z, patch=None):
    lo, hi = bytearray(Z.read('mk3trlgy.u54')), bytearray(Z.read('mk3trlgy.u63'))
    if patch:
        for name, buf in (('mk3trlgy.u54', lo), ('mk3trlgy.u63', hi)):
            if name in patch:
                for off, d in recs(patch[name]): buf[off:off+len(d)] = d
    out = bytearray(len(lo) * 2); out[0::2] = lo; out[1::2] = hi
    return bytes(out)
BASE = 0xFF800000
P2 = prog(A); K2 = prog(A, g['variants']['ke']); P3 = prog(B)
def regions(a, b, gap=16):
    d = np.flatnonzero(np.frombuffer(a, np.uint8) != np.frombuffer(b, np.uint8))
    return [(int(c[0]), int(c[-1]) + 1) for c in np.split(d, np.flatnonzero(np.diff(d) > gap) + 1)]
