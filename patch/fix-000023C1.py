"""translate-all 2026-12: title and credits of the ending songs, IN.lsb OUT.lsb; idempotent. sh tools/apply_labels.sh 000023C1.lsb ""

000023C1 (idle handler of the navigator clock) draws データベース\\歌詞.tsv while an ending song plays: idx 48 / 50 the title
(曲名), idx 49 / 51 the credits (詞作), each once in white and once as a black shadow, idx 65 / 66 the lyric lines. The table holds
the songwriter's lyrics, so it is neither translated nor shipped; only the four title / credit captions turn their own text into
English when drawn. The songwriter's signed name stays, as in the staff roll. Both copies must read the same."""
import sys

from livemaker.lsb import LMScript
from livemaker.lsb.core import OpeData, OpeDataType, OpeFuncType, Param, ParamType

S, V = ParamType.Str, ParamType.Var
TITLE = [('愛の歌', 'Ai no Uta [Song of Love]')]
CREDIT = [('曲：龍崎一　詞/歌：Mai', 'Music: 龍崎一\r\nLyrics/Vocals: Mai'),
          ('詞・曲：龍崎一　歌：Mai', 'Lyrics and Music: 龍崎一\r\nVocals: Mai'),
          ('詞・曲：龍崎一　歌：SAKI', 'Lyrics and Music: 龍崎一\r\nVocals: SAKI')]
s = LMScript.from_file(sys.argv[1])
for idx, col, pairs in ((48, '曲名', TITLE), (50, '曲名', TITLE), (49, '詞作', CREDIT), (51, '詞作', CREDIT)):
    c = s.commands[idx]
    p = c['PR_TEXT']
    if any(e.name == '____90' for e in p.entries):
        print(f'fix-000023C1: idx {idx} already English')
        continue
    if c.type.name != 'Caption' or str(p) != 'DBGetStr("%s")' % col:
        sys.exit(f'fix-000023C1: idx {idx} is {c}')
    raw = [e.name for e in p.entries if e.type == OpeDataType.Func and e.func == OpeFuncType.DBGetStr]
    prev, ops, n = raw[0], [], 90
    for jp, en in pairs:
        a, b, r = f'____{n}', f'____{n + 1}', f'____{n + 2}'
        n += 3
        ops += [OpeData(type=OpeDataType.To, name=a, operands=[Param(value=jp, type=S)]),
                OpeData(type=OpeDataType.To, name=b, operands=[Param(value=en, type=S)]),
                OpeData(type=OpeDataType.Func, name=r, func=OpeFuncType.StringReplace, operands=[
                    Param(value=prev, type=V), Param(value=a, type=V), Param(value=b, type=V)])]
        prev = r
    last = p.entries[-1]
    if last.type != OpeDataType.To or last.operands[0].value != raw[0]:
        sys.exit(f'fix-000023C1: idx {idx}: unexpected last entry')
    last.operands[0].value = prev
    p.entries[-1:] = ops + [last]
    print(f'fix-000023C1: idx {idx} {col} drawn in English')
open(sys.argv[2], 'wb').write(s.to_lsb())
