"""rc3 에만 있는 카멜레온 소개와, rc2 번역에 없던 캐멀레온 소개를 한글로 추가한다.

apply(prog, gfx): rc3 에 rc2 번역을 옮긴 프로그램/그래픽을 제자리에서 고친다.
  prog - u54/u63 를 엮은 2 MiB bytearray
  gfx  - u113,u112,u111,u110 을 바이트 단위로 엮은 bytearray
게임의 소개 글 조회 표(5칸 레코드: 본문 주소, 한글 글, 글자 표, y·플래그, 이어갈 주소)에
레코드 2개를 덧붙이고 개수를 늘린다. 없는 음절 4개는 기존 글자의 획을 조합해 만든다.
"""
import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLE, COUNT_AT, COUNT = 0xE2870, 0xE001C, 582
# 한글 훅의 끝: 글 출력 방식(A1)을 고르고 게임의 출력 루틴으로 돌아간다
HOOK_TAIL = struct.pack('<6H', 0x09E1, 0xDA20, 0xFFB8, 0xC080, 0xD510, 0xFFB8)
MODE_KO, MODE_CENTER, RESUME = 0xFFB8DA20, 0xFFB8D600, 0xFFB8D510
DATA, DATA_END = 0x1F7E00, 0x1FF000                     # 프로그램 빈 곳(FF). 글자 표가 0x1F2000 뒤에 있어야 글자가 흰색이다
GFX_BASE, GFX_AT = 0x0A000000, 0x1FBB00                 # 그래픽 빈 곳(FF), 바이트 위치
STRUCTS = {'khameleon': (0xA74F2, 42), 'chameleon': (0xA6EE6, 49)}  # 영어 본문 주소, 첫 줄 y


def adr(off):
    return 0xFF000000 + 8 * off


def off(a):
    return (a - 0xFF000000) // 8


def _header(prog, h):
    w, ht = struct.unpack_from('<HH', prog, h)
    ptr, ctrl = struct.unpack_from('<IH', prog, h + 8)
    assert (ctrl >> 12) & 7 == 1 and not ctrl & 0x80, 'not a 1bpp glyph'
    return w, ht, ptr, ctrl


def _bitmap(prog, gfx, h):
    w, ht, ptr, _ = _header(prog, h)
    p = ptr - GFX_BASE
    return [[(gfx[(p + y * w + x) >> 3] >> ((p + y * w + x) & 7)) & 1 for x in range(w)] for y in range(ht)]


def _rows(*lines):
    return [[int(c == '#') for c in s] for s in lines]


def _compose(art):
    """art: 음절 -> 10x11 비트맵(기존 글자). 캐·테·멀·멜 을 만든다."""
    ke, ae, de, del_, meo, myeol = (art[c] for c in '케애데델머멸')
    # ㅋ(케) + ㅐ(애)
    kae = [ke[y][:5] + [0] + ae[y][6:] for y in range(11)]
    # ㅌ: 데의 ㄷ에 가운데 획을 더한다
    te = [row[:] for row in de]
    te[4] = [1] * 7 + [0, 1, 1]
    te[5] = te[4][:]
    # ㅁ+ㅓ (다섯 줄) + ㄹ 받침(멸/델의 아래 여섯 줄)
    meol = _rows('######..##', '##..##..##', '##..######', '##..##..##', '######..##') + myeol[5:]
    mel = _rows('#####.#.##', '##.##.#.##', '##.####.##', '##.##.#.##', '#####.#.##') + del_[5:]
    return {'캐': kae, '테': te, '멀': meol, '멜': mel}


def _keep_color_cycle(prog, put, text_adr):
    """카멜레온 초상화의 색 바꾸기를 살린다.

    번역판의 출력 방식(MODE_KO)은 글을 찍으면서 초상화에 덧그린 색 조각 객체를 지운다.
    그 자리를 글자가 차지해 두 글자의 색이 대신 바뀐다. 카멜레온 글일 때만 가운데 정렬뿐인
    방식(MODE_CENTER)을 쓴다. 다른 글의 동작은 그대로다.
    """
    at = prog.find(HOOK_TAIL, 0xE0000, 0xE0200)
    assert at >= 0, 'hook tail not found'
    inv = ~text_adr & 0xFFFFFFFF
    code = struct.pack('<3H', 0x09E1, MODE_KO & 0xFFFF, MODE_KO >> 16)          # MOVI MODE_KO,A1
    code += struct.pack('<3H', 0x0B68, inv & 0xFFFF, inv >> 16)                 # CMPI text_adr,A8
    code += struct.pack('<H', 0xCB03)                                          # JRNE +3
    code += struct.pack('<3H', 0x09E1, MODE_CENTER & 0xFFFF, MODE_CENTER >> 16)  # MOVI MODE_CENTER,A1
    code += struct.pack('<3H', 0xC080, RESUME & 0xFFFF, RESUME >> 16)           # JUMP RESUME
    t = adr(put(code))
    prog[at:at + 6] = struct.pack('<3H', 0xC080, t & 0xFFFF, t >> 16)


def apply(prog, gfx):
    texts = {}
    for line in (ROOT / 'translation' / 'profiles.jsonl').read_text(encoding='utf-8').splitlines():
        r = json.loads(line)
        texts[r['id']] = r['tgt']
    glyphs = json.loads((ROOT / 'meta' / 'glyphmap.json').read_text(encoding='utf-8'))  # 음절 -> 글자 머리 위치

    n = struct.unpack_from('<I', prog, COUNT_AT)[0]
    assert n == COUNT, f'record count {n}'
    end = TABLE + 20 * n
    assert set(prog[end:end + 40]) == {0xFF}, 'table tail is not free'
    assert set(prog[DATA:DATA_END]) == {0xFF}, 'program free area is in use'

    cur = DATA

    def put(data):
        nonlocal cur
        at = cur
        assert at + len(data) <= DATA_END
        prog[at:at + len(data)] = data
        cur = (at + len(data) + 1) & ~1
        return at

    # 조합 글자
    need = {c for t in texts.values() for c in t if c not in ' \n'}
    base = {c: _bitmap(prog, gfx, glyphs[c]) for c in '케애데델머멸'}
    gcur = GFX_AT
    ctrl = _header(prog, glyphs['케'])[3]
    for ch, bm in _compose(base).items():
        bits = [b for row in bm for b in row]
        raw = bytearray((len(bits) + 7) // 8)
        for i, b in enumerate(bits):
            raw[i >> 3] |= b << (i & 7)
        assert set(gfx[gcur:gcur + len(raw)]) == {0xFF}, 'gfx free area is in use'
        gfx[gcur:gcur + len(raw)] = raw
        glyphs[ch] = put(struct.pack('<HHHHIH', len(bm[0]), len(bm), 0, 0, GFX_BASE + 8 * gcur, ctrl))
        gcur += len(raw)
    missing = need - set(glyphs)
    assert not missing, f'no glyph for {missing}'

    # 첫 소개 글(케이노)의 글자 표를 틀로 삼는다: 0번(공백)은 그대로 둔다
    proto = off(struct.unpack_from('<I', prog, TABLE + 8)[0])
    rec_at = end
    for key, (src, y) in STRUCTS.items():
        text = texts[key]
        assert prog[src:prog.index(0, src)].strip().startswith(f'- {key.upper()} -'.encode()), f'{key}: wrong address'
        chars = sorted(set(text) - {' ', '\n'})
        assert len(chars) <= 0x7E - 0x22 + 1, f'{key}: too many glyphs'
        code = {c: 0x22 + i for i, c in enumerate(chars)}
        tab = bytearray(prog[proto:proto + 94 * 4])
        for c, k in code.items():
            struct.pack_into('<I', tab, 4 * (k - 0x21), adr(glyphs[c]))
        code.update({' ': 0x21, '\n': 0x0D})
        text_at = put(bytes(code[c] for c in text) + b'\0')
        tab_at = put(bytes(tab))
        resume = (prog.index(0, src) + 2) & ~1
        if key == 'chameleon':
            _keep_color_cycle(prog, put, adr(text_at))
        struct.pack_into('<5I', prog, rec_at, adr(src), adr(text_at), adr(tab_at), (y << 16) | 0x0100, adr(resume))
        rec_at += 20
    struct.pack_into('<I', prog, COUNT_AT, n + len(STRUCTS))
