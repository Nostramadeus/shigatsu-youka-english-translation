"""Build step for ノベルシステム/メッセージボックス/アイドル時.lsb (run by tools/apply_labels.sh after copying orig/; IN.lsb
OUT.lsb; idempotent). Up arrow opens the Text Log; mouse wheel-up opens the original quick log (2026-12-17).

This file is the story message box's idle handler (PR_ONIDLE of all 13 boxes in メッセージボックス作成.lsb). Its branch
idx 110 `Elseif (@KeyClick[38] & @ActiveCompo == "") | (1 & @KeyClick[257])` (Up arrow OR wheel-up) opens the engine
quick log: プレビューメニュー処理.lsb:200 makes a MesNew over the story box and CallHist fills it.

History: 2026-12-11 both inputs posted "textlog" (Text Log screen). 2026-12-17 (player report "the backlog keeps
cutting off", Fable decision tempscratch/shigatsu-backlog-2026-12-17/FABLE-DECISION.md): the wheel does the original
thing again, in place; the Up arrow keeps the full Text Log. Same split as commit ec5a462, with the posts swapped:
  + idx 110  Elseif @KeyClick[38] & @ActiveCompo == ""                  Up arrow only
  + idx 111    If GetHistoryCount(メッセージボックス名) > 0 & Not(選択実行中)   (copy of the old guard)
  + idx 112      Calc __ユーザーイベント = "textlog"                       (like the right-click's "rclick", idx 22)
  + idx 113      Exit 1                                                 (idx 23)
    idx 114  Elseif 1 & @KeyClick[257]                                  wheel-up only; body idx 115-118 = original
The story's wait loop (終了待ち.lsb, patch/fix-終了待ち.py) handles "textlog" by calling ノベルシステム\\■シナリオ回想.lsb:0,
the Text Log screen the right-click menu opens. Inserting is safe: the file is only reached as a handler (.lsc, no
label) and has no Jump, While or Call into itself (scan 2026-12-11)."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from lsb_append import assignment, condition  # noqa: E402
from livemaker.lsb import LMScript  # noqa: E402

EVENT = 'textlog'
WHEEL = '1 & @KeyClick[257]'
UPKEY = '@KeyClick[38] & @ActiveCompo == ""'

src, dst = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
s = LMScript.from_lsb(raw)
c = s.commands
if len(c) == 131 and c[112].type.name == 'Calc' and EVENT in str(c[112].args['Calc']) \
        and str(c[110].args['Calc']) == '(%s)' % UPKEY:
    open(dst, 'wb').write(raw)
    print('fix-アイドル時: already applied')
    sys.exit(0)
assert len(c) == 127, 'command count %d (want 127: orig アイドル時.lsb)' % len(c)
assert c[110].type.name == 'Elseif' and str(c[110].args['Calc']) == \
    '((@KeyClick[38] & @ActiveCompo == "") | (1 & @KeyClick[257]))', 'idx 110 Up/wheel branch: %s' % c[110].args['Calc']
assert c[111].type.name == 'If' and 'GetHistoryCount' in str(c[111].args['Calc']), 'idx 111 history guard'
assert c[112].type.name == 'Call' and c[112].args['Page'].Label == 200, 'idx 112 quick log call'
assert c[113].type.name == 'CallHist', 'idx 113 CallHist'
assert c[22].type.name == 'Calc' and str(c[22].args['Calc']) == '__ユーザーイベント = "rclick"', 'idx 22 rclick event'
assert c[23].type.name == 'Exit', 'idx 23 Exit'
assert not any(x.type.name in ('Jump', 'Call', 'While') and 'アイドル時' in str(getattr(x.args.get('Page'), 'Page', ''))
               for x in c)

up = copy.deepcopy(c[110])
up.args['Calc'] = condition(UPKEY)
guard = copy.deepcopy(c[111])
ev = copy.deepcopy(c[22])
ev.args['Calc'] = assignment('__ユーザーイベント = "%s"' % EVENT)
ex = copy.deepcopy(c[23])
for x, ind in ((up, c[110].Indent), (guard, c[111].Indent), (ev, c[112].Indent), (ex, c[112].Indent)):
    x.Indent, x.LineNo = ind, c[110].LineNo
c[110].args['Calc'] = condition(WHEEL)
c[110:110] = [up, guard, ev, ex]
data = s.to_lsb()

chk = LMScript.from_lsb(data).commands
o = LMScript.from_lsb(raw).commands
assert len(chk) == 131
assert str(chk[110].args['Calc']) == '(%s)' % UPKEY and chk[110].type.name == 'Elseif' and chk[110].Indent == 1
assert str(chk[111]) == str(o[111]) and chk[111].Indent == 2
assert str(chk[112].args['Calc']) == '__ユーザーイベント = "%s"' % EVENT and chk[112].Indent == 3
assert chk[113].type.name == 'Exit' and str(chk[113].args['Calc']) == str(o[23].args['Calc']) and chk[113].Indent == 3
assert str(chk[114].args['Calc']) == '(%s)' % WHEEL and chk[114].Indent == 1
for k in range(111, 127):   # wheel body (original quick log) and everything after: unchanged
    assert str(chk[k + 4]) == str(o[k]) and chk[k + 4].Indent == o[k].Indent, 'idx %d moved to %d changed' % (k, k + 4)
for k in range(110):
    assert str(chk[k]) == str(o[k]), 'idx %d changed' % k
open(dst, 'wb').write(data)
print('fix-アイドル時: Up arrow posts user event "%s" (new idx 110-113); wheel-up keeps the quick log (idx 114-118)' % EVENT)
