"""Build step for ノベルシステム/メッセージボックス/アイドル時.lsb (run by tools/apply_labels.sh after copying orig/; IN.lsb
OUT.lsb; idempotent). Wheel-up and the Up arrow open the Text Log (2026-12-11, FIX1-Q3).

This file is the story message box's idle handler (PR_ONIDLE of all 13 boxes in メッセージボックス作成.lsb). Its branch
idx 110 `Elseif (@KeyClick[38] & @ActiveCompo == "") | (1 & @KeyClick[257])` (Up arrow OR wheel-up) opened the engine
quick log: プレビューメニュー処理.lsb:200 makes a MesNew over the story box and CallHist fills it. English in that box
is drawn on a full-width advance.

Now the branch posts the user event "textlog" and returns, exactly like the right-click branch (idx 22-23 post
"rclick"). The story's wait loop (終了待ち.lsb, patch/fix-終了待ち.py) then calls ノベルシステム\\■シナリオ回想.lsb:0,
the Text Log screen the right-click menu opens. Same guard as before: only when there is history and no choice menu.
Owner ruling 2026-12-11: the Up arrow does the same as wheel-up (the branch stays shared).

    idx 111  If GetHistoryCount(メッセージボックス名) > 0 & Not(選択実行中)
    idx 112    Call プレビューメニュー処理.lsb:200   ->  Calc __ユーザーイベント = "textlog"
    idx 113    CallHist 履歴用メッセージボックス     ->  Exit 1
    idx 114    Call プレビューメニュー処理.lsb:115   (kept, no longer reached)
The command count stays 127, so every index in the notes stays valid."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from lsb_append import assignment  # noqa: E402
from livemaker.lsb import LMScript  # noqa: E402

EVENT = 'textlog'

src, dst = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
s = LMScript.from_lsb(raw)
c = s.commands
assert len(c) == 127, 'command count %d (want 127: orig アイドル時.lsb)' % len(c)
if c[112].type.name == 'Calc' and EVENT in str(c[112].args['Calc']):
    open(dst, 'wb').write(raw)
    print('fix-アイドル時: already applied')
    sys.exit(0)
assert c[110].type.name == 'Elseif' and str(c[110].args['Calc']) == \
    '((@KeyClick[38] & @ActiveCompo == "") | (1 & @KeyClick[257]))', 'idx 110 Up/wheel branch: %s' % c[110].args['Calc']
assert c[111].type.name == 'If' and 'GetHistoryCount' in str(c[111].args['Calc']), 'idx 111 history guard'
assert c[112].type.name == 'Call' and c[112].args['Page'].Label == 200, 'idx 112 quick log call'
assert c[113].type.name == 'CallHist', 'idx 113 CallHist'
assert c[22].type.name == 'Calc' and str(c[22].args['Calc']) == '__ユーザーイベント = "rclick"', 'idx 22 rclick event'
assert c[23].type.name == 'Exit', 'idx 23 Exit'

ev = copy.deepcopy(c[22])
ev.args['Calc'] = assignment('__ユーザーイベント = "%s"' % EVENT)
ex = copy.deepcopy(c[23])
for new, old in ((ev, c[112]), (ex, c[113])):
    new.Indent, new.LineNo = old.Indent, old.LineNo
c[112], c[113] = ev, ex
data = s.to_lsb()

chk = LMScript.from_lsb(data).commands
o = LMScript.from_lsb(raw).commands
assert len(chk) == 127
assert str(chk[112].args['Calc']) == '__ユーザーイベント = "%s"' % EVENT and chk[112].Indent == 3
assert chk[113].type.name == 'Exit' and str(chk[113].args['Calc']) == str(o[23].args['Calc']) and chk[113].Indent == 3
for k in list(range(112)) + list(range(114, 127)):
    assert str(chk[k]) == str(o[k]) and chk[k].Indent == o[k].Indent, 'idx %d changed' % k
open(dst, 'wb').write(data)
print('fix-アイドル時: wheel-up and Up arrow now post user event "%s" (idx 112-113)' % EVENT)
