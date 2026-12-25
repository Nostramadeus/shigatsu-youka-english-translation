"""Lane 1 2026-11-03 (keyaudit2), break-off save/load panel. Run by tools/apply_labels.sh (IN.lsb OUT.lsb); idempotent.

U4: idx 192 (after a save) and idx 266 (slot list) do セーブ内容[スロット-1][0] = StringReplace(<it>, " ", "", 1, 1)
    before printing the slot date. The Japanese date only loses a cosmetic half-width space; the English one becomes
    "Shiyo800-04-0819:10" and a True-arc slot "Section3/7". The replacement "" becomes " ", so the call leaves the
    text as it is (the save itself already stores ナビ日時 unchanged apart from full-width spaces, idx 151/152).
C2: idx 203 / 275 DBLocate("名前", セーブ内容[スロット-1][6]) with the English person name of the slot -> mapped back to
    the 人物名簿 key first (dispcol.key_at_dblocate), so DBGetStr("色") at 204 / 276 reads the located person's colour
    as in Japanese. Names that are no 表示名 ("Natsumi Kogori/Erina Goto", "the Prince", ...) fail as before."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livemaker.lsb import LMScript
from dispcol import key_at_dblocate

src, dst = sys.argv[1], sys.argv[2]
s = LMScript.from_file(src)
for idx in (192, 266):
    p = s.commands[idx]['Calc']
    cur = str(p)
    if 'StringReplace(セーブ内容[スロット - 1][0], " ", " ", 1, 1)' in cur:
        print(f'fix-0000227A: idx {idx} date space strip already off')
        continue
    if 'StringReplace(セーブ内容[スロット - 1][0], " ", "", 1, 1)' not in cur:
        sys.exit(f'fix-0000227A: idx {idx} unexpected {cur}')
    empties = [o for e in p.entries for o in e.operands if o.type.name == 'Str' and o.value == '']
    if len(empties) != 1:
        sys.exit(f'fix-0000227A: idx {idx}: {len(empties)} empty literals')
    empties[0].value = ' '
    print(f'fix-0000227A: idx {idx} date keeps its spaces: {p}')
key_at_dblocate([(203, 'Calc'), (275, 'Calc')], 'fix-0000227A')(s)
open(dst, 'wb').write(s.to_lsb())

# translate-all 2026-12: the slot description セーブ内容 (scope 3, kept in save.dat) of a slot written by an older patch or by the
# Japanese game holds "自責(新ルート)" and "7189/11243字(63.94%)". New slots are written in English (labels idx 155 / 159); old ones are
# turned into English at the four draw sites, so the saved text itself is never touched and an English text passes unchanged.
from livemaker.lsb.core import OpeData, OpeDataType, OpeFuncType, Param, ParamType  # noqa: E402

s = LMScript.from_file(dst)
OLD = {2: ('(新ルート)', ' (New Route)'), 4: ('字(', ' characters\r\n(')}   # two lines: one line is 270-290 px, the slot has 225
S, V = ParamType.Str, ParamType.Var
for idx, name, col in ((195, 'タイトル名', 2), (269, 'タイトル名', 2), (197, '読了率', 4), (271, '読了率', 4)):
    p = s.commands[idx]['Calc']
    if any(e.name == '____90' for e in p.entries):
        print(f'fix-0000227A: idx {idx} already reads old slots')
        continue
    want = 'SetProp("%s" ++ スロット, 50, セーブ内容[スロット - 1][%d])' % (name, col)
    if str(p) != want:
        sys.exit(f'fix-0000227A: idx {idx} is {p}, expected {want}')
    k = [i for i, e in enumerate(p.entries) if e.type.name == 'To' and e.name == '____4']
    if len(k) != 1:
        sys.exit(f'fix-0000227A: idx {idx}: no single value entry')
    jp, en = OLD[col]
    src_op = p.entries[k[0]].operands[0].value            # ____d_5 = the array cell
    p.entries[k[0]:k[0] + 1] = [
        OpeData(type=OpeDataType.To, name='____90', operands=[Param(value=jp, type=S)]),
        OpeData(type=OpeDataType.To, name='____91', operands=[Param(value=en, type=S)]),
        OpeData(type=OpeDataType.Func, name='____92', func=OpeFuncType.StringReplace, operands=[
            Param(value=src_op, type=V), Param(value='____90', type=V), Param(value='____91', type=V)]),
        OpeData(type=OpeDataType.To, name='____4', operands=[Param(value='____92', type=V)])]
    print(f'fix-0000227A: idx {idx} draws old slots in English')
open(dst, 'wb').write(s.to_lsb())
