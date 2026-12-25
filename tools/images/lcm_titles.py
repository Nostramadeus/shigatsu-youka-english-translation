"""lcm_titles.py - the two full-screen title words the 2026-11-03 scan missed (translate-all, 2026-12-25).

lcm_captions.caption_offsets only accepts font sizes up to 200, so the giant words (280-600 px) of these two played files were
never listed: システム/裏ルート決定.lcm (000015E3 idx 1685, start of every hidden route) and イラスト/実況/実況演出.lcm
(000015E3 idx 1866, start of commentary mode). Record layout: see lcm_captions2.py (position 4 x i32 at caption - 127, font
size u32 after the font name). Sources = the exe archive's files in work/images/gal/ (the mini PC copy has the archive).

    PYTHONUTF8=1 uv run --no-project --python 3.12 python tools/images/lcm_titles.py [SRC_ROOT]
"""
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'work/images/gal'
# (caption, its position x0 y0 x1 y1, size) -> (English, position, size). ＭＳ 明朝 Latin = half the size per letter.
FILES = {
    'グラフィック/システム/裏ルート決定.lcm': [
        (('裏', (325, -43, 325, -43), 600), ('Hidden', (325, 157, 325, 157), 200)),          # 600 px wide like 裏, same centre
        (('裏', (-61, -166, -61, 200), 600), ('Hidden', (20, 34, 20, 400), 200)),              # x 20: at -61 the H was cut (seen in the game)
        (('ルート', (325, -200, -300, -200), 600), ('Route', (630, -40, 5, -40), 380)),        # 600 px showed only "Rou" with its top cut;
                                                                                              # 380 = 950 px, whole word on screen when the slide ends, same travel
        (('ルート', (-878, -66, -300, -66), 600), ('Route', (-573, 44, 5, 44), 380)),
        (('裏ルート', (-22, 113, -22, 113), 280), ('Hidden Route', (27, 173, 27, 173), 160)),  # the resting title: 906 px, centred
    ],
    'グラフィック/イラスト/実況/実況演出.lcm': [
        (('実況モード', (960, 150, -1500, 150), 300), ('Commentary Mode', (960, 150, -2250, 150), 300)),  # leaves the screen fully
    ],
}


def field(t):
    raw = t.encode('cp932')
    return struct.pack('<I', len(raw)) + raw


def swap(data, a, b):
    """replace the one text layer a = (text, pos, size) by b; exactly one record must match."""
    (ta, pa, sa), (tb, pb, sb) = a, b
    fa, hits, o = field(ta), [], -1
    while (o := data.find(fa, o + 1)) >= 0:
        q = o + len(fa) + 1
        m = struct.unpack_from('<I', data, q)[0]
        if m <= 40 and struct.unpack_from('<I', data, q + 4 + m)[0] == sa and struct.unpack_from('<4i', data, o - 127) == pa:
            hits.append((o, q + 4 + m))
    if len(hits) != 1:
        sys.exit('%s %s: %d records' % (ta, pa, len(hits)))
    o, z = hits[0]
    out = bytearray(data)
    struct.pack_into('<I', out, z, sb)
    struct.pack_into('<4i', out, o - 127, *pb)
    out[o:o + len(fa)] = field(tb)
    return bytes(out)


for rel, jobs in FILES.items():
    src = (SRC / rel).read_bytes()
    new = src
    for a, b in jobs:
        new = swap(new, a, b)
    back = new
    for a, b in reversed(jobs):
        back = swap(back, b, a)
    if back != src:
        sys.exit(rel + ': round trip differs')
    dst = ROOT / 'work' / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(new)
    print('%s: %d layers, %d -> %d bytes, round trip ok' % (rel, len(jobs), len(src), len(new)))
