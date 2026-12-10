"""Build step for ノベルシステム/シナリオ回想/初期化.lsb, the Text Log screen (run by tools/apply_labels.sh after the label
map and patch/props-初期化.tsv; IN.lsb OUT.lsb; idempotent). Wheel-down at the bottom closes the log (2026-12-11, FIX1-Q3).

NOTE the basename 初期化 is shared with ノベルシステム/システムメニュー/初期化.lsb (see patch/props-初期化.tsv): the shape
checks below refuse any other file.

The log's scrollbar idle handler (label アイドル時, idx 79) scrolls 3 font heights per wheel notch. New: a wheel-down
while the scrollbar already sits at its maximum (PR_VALUE, prop 125 >= PR_MAX, prop 124: the newest line is at the
bottom) runs the same three commands as the log's own Esc key (label キーダウン, idx 75-77): delete 履歴用シネマ (the
Wait in ■シナリオ回想.lsb ends and the caller continues), show the system menu again, restore its title label. Opened
from the story by wheel-up or by the right-click menu, that is the way back to where it was opened from.

    idx 83  Elseif @WheelDown                    ->  Elseif @WheelDown & GetProp(bar, 125) >= GetProp(bar, 124)
  + idx 84    ObjDel 履歴用シネマ                    (copy of idx 75)
  + idx 85    SetProp システムメニュー 47 = 1        (copy of idx 76)
  + idx 86    SetProp タイトルラベル 50 = ...        (copy of idx 77)
  + idx 87  Elseif @WheelDown                    (the old scroll-down branch, idx 84-85 -> 88-89)
These are the last commands of the file; handlers reach labels by NAME (初期化.lsc:アイドル時), callers use :0 only."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from lsb_append import condition  # noqa: E402
from livemaker.lsb import LMScript  # noqa: E402

BAR = '履歴用スクロールバー'
AT_BOTTOM = '@WheelDown & GetProp("%s", 125) >= GetProp("%s", 124)' % (BAR, BAR)

src, dst = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
s = LMScript.from_lsb(raw)
c = s.commands
if len(c) == 90 and str(c[83].args.get('Calc')) == str(condition(AT_BOTTOM)):
    open(dst, 'wb').write(raw)
    print('fix-初期化: already applied')
    sys.exit(0)
assert len(c) == 86, 'command count %d (want 86: ノベルシステム/シナリオ回想/初期化.lsb, not システムメニュー/初期化)' % len(c)
assert c[73].type.name == 'Label' and str(c[73].args['Name']) == 'キーダウン', 'idx 73 label キーダウン'
assert c[74].type.name == 'If' and str(c[74].args['Calc']) == '@KeyClick[27]', 'idx 74 Esc'
assert c[75].type.name == 'ObjDel' and '履歴用シネマ' in str(c[75].args['Name']), 'idx 75 ObjDel 履歴用シネマ'
assert c[76].type.name == 'SetProp' and c[77].type.name == 'SetProp', 'idx 76-77 SetProp'
assert c[79].type.name == 'Label' and str(c[79].args['Name']) == 'アイドル時', 'idx 79 label アイドル時'
assert c[80].type.name == 'If' and str(c[80].args['Calc']) == '@WheelUp', 'idx 80 wheel up'
assert c[83].type.name == 'Elseif' and str(c[83].args['Calc']) == '@WheelDown', 'idx 83 wheel down'
assert c[84].type.name == 'SetProp' and c[85].type.name == 'CallHist', 'idx 84-85 scroll down'

down = copy.deepcopy(c[83])
c[83].args['Calc'] = condition(AT_BOTTOM)
close = [copy.deepcopy(c[i]) for i in (75, 76, 77)]
for x in close:
    x.Indent = c[84].Indent
c[84:84] = close + [down]
data = s.to_lsb()

chk = LMScript.from_lsb(data).commands
assert len(chk) == 90
assert str(chk[83].args['Calc']) == str(condition(AT_BOTTOM)) and chk[83].type.name == 'Elseif'
for k, i in zip((84, 85, 86), (75, 76, 77)):
    assert str(chk[k]) == str(chk[i]) and chk[k].Indent == chk[i].Indent, 'close copy idx %d' % k
assert chk[87].type.name == 'Elseif' and str(chk[87].args['Calc']) == '@WheelDown' and chk[87].Indent == chk[83].Indent
assert chk[88].type.name == 'SetProp' and chk[89].type.name == 'CallHist'
open(dst, 'wb').write(data)
print('fix-初期化: wheel-down at the bottom of the Text Log closes it like Esc (idx 83-87)')
