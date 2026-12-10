"""Build step for ノベルシステム/メッセージボックス/終了待ち.lsb (run by tools/apply_labels.sh after copying orig/; IN.lsb OUT.lsb;
idempotent). Wheel-up opens the Text Log (2026-12-11, FIX1-Q3).

The message box's idle handler (アイドル時.lsb, see patch/fix-アイドル時.py) no longer opens the engine quick log on
wheel-up; it posts the user event "textlog" the way a right-click posts "rclick". This wait loop is where the story
script handles those events: one new branch next to "rclick" / "link" calls the same script the right-click menu's
Text Log item calls (00001923.lsb idx 43), inside the same wrapper (message box input off, ■選択実行 :157 / :202).

    idx 13  Elseif __ユーザーイベント == "link"
    idx 14    Call 00001FE4.lsb:0
  + idx 15  Elseif __ユーザーイベント == "textlog"
  + idx 16    Call ノベルシステム\\■シナリオ回想.lsb:0
    idx 17  Elseif __ユーザーイベント == "mesctrl"      (was 15)

Inserting is safe here: every caller in orig/ (1106 Calls, scan 2026-12-11) enters at :0, no Jump targets this file,
and the only internal index is the While's End (idx 1), which moves from 30 to 32."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'tools'))
from lsb_append import condition  # noqa: E402
from livemaker.lsb import LMScript  # noqa: E402

EVENT = 'textlog'
LOG = 'ノベルシステム\\■シナリオ回想.lsb'

src, dst = sys.argv[1], sys.argv[2]
raw = open(src, 'rb').read()
s = LMScript.from_lsb(raw)
c = s.commands
if len(c) == 36 and EVENT in str(c[15].args.get('Calc')):
    open(dst, 'wb').write(raw)
    print('fix-終了待ち: already applied')
    sys.exit(0)
assert len(c) == 34, 'command count %d (want 34: orig 終了待ち.lsb)' % len(c)
assert c[1].type.name == 'While' and c[1].args['End'] == 30, 'idx 1 While End=30'
assert c[29].type.name == 'WhileLoop' and c[29].args['Start'] == 1, 'idx 29 WhileLoop Start=1'
assert c[13].type.name == 'Elseif' and str(c[13].args['Calc']) == '__ユーザーイベント == "link"', 'idx 13 link branch'
assert c[14].type.name == 'Call' and c[14].args['Page'].Page == '00001FE4.lsb', 'idx 14 link call'
assert c[15].type.name == 'Elseif' and str(c[15].args['Calc']) == '__ユーザーイベント == "mesctrl"', 'idx 15 mesctrl'
assert not any(x.type.name in ('Jump', 'Call') and getattr(x.args.get('Page'), 'Page', '') == '終了待ち.lsb' for x in c)

br = copy.deepcopy(c[13])
br.args['Calc'] = condition('__ユーザーイベント == "%s"' % EVENT)
call = copy.deepcopy(c[14])
call.args['Page'].Page, call.args['Page'].Label = LOG, 0
c[15:15] = [br, call]
c[1].args['End'] = 32
data = s.to_lsb()

chk = LMScript.from_lsb(data).commands
assert len(chk) == 36 and chk[1].args['End'] == 32 and chk[31].type.name == 'WhileLoop' and chk[32].type.name == 'Exit'
assert str(chk[15].args['Calc']) == '__ユーザーイベント == "%s"' % EVENT and chk[15].Indent == chk[13].Indent
assert chk[16].args['Page'].Page == LOG and chk[16].args['Page'].Label == 0 and chk[16].Indent == chk[14].Indent
assert chk[17].type.name == 'Elseif' and 'mesctrl' in str(chk[17].args['Calc'])
open(dst, 'wb').write(data)
print('fix-終了待ち: "%s" branch at idx 15-16 -> Call %s:0; While End 30 -> 32' % (EVENT, LOG))
