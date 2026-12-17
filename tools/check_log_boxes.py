"""Build check for the two scroll-back logs (2026-12-17, FABLE-DECISION.md ruling "the three boxes match, else fail").

A LiveMaker log stores its rows in the layout of a history-format box and draws them in another box. Drawn narrow
(PR_FONTCHANGEABLED 0) while the stored layout is wide, English shows a few rows, then blank space (Text Log, 2026-12-17)
or holes on long scrolls (quick log, 2026-11-16 and 2026-12-17). The stored layouts could not be made narrow (hidden
tests 2026-12-17), so both logs ship their ORIGINAL drawn boxes (wide letters, every row present) = rung 3:

  stored  ノベルシステム/■初期化.lsb idx 94             default format (Text Log): NOT shipped (original in the exe)
  drawn   ノベルシステム/シナリオ回想/初期化.lsb idx 59   Text Log box: face literal ＭＳ 明朝 (idx 58), flag unset
  drawn   ノベルシステム/メッセージボックス/プレビューメニュー処理.lsb   quick log: byte-identical to orig/

    uv run --no-project --with pylivemaker python tools/check_log_boxes.py [ROOT]
ROOT = repo root (default: this repo). Exit 0 = rung 3 state; exit 1 lists every mismatch."""
import sys
from pathlib import Path

from livemaker.lsb import LMScript

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
bad = []


def need(what, got, want):
    if got != want:
        bad.append('%s: %r, want %r' % (what, got, want))


ship = [ln.split('#')[0].strip() for ln in (root / 'tools/ship-list.txt').read_text(encoding='utf-8').splitlines()]
need('■初期化 in ship-list', 'ノベルシステム/■初期化.lsb' in ship, False)
for rel in ('ノベルシステム/シナリオ回想/初期化.lsb', 'ノベルシステム/メッセージボックス/プレビューメニュー処理.lsb'):
    need('%s in ship-list' % rel, rel in ship, True)

c = LMScript.from_file(str(root / 'work/ノベルシステム/シナリオ回想/初期化.lsb')).commands
need('Text Log idx 55 branch', str(c[55].args['Calc']), '0')
need('Text Log idx 58 face', str(c[58].args['Calc']), '__fontname = "ＭＳ 明朝"')
need('Text Log idx 59 face', str(c[59]['PR_FONTNAME']), '__fontname')
need('Text Log idx 59 PR_FONTCHANGEABLED', str(c[59]['PR_FONTCHANGEABLED']).strip(), '')

rel = 'ノベルシステム/メッセージボックス/プレビューメニュー処理.lsb'
need('quick log work == orig', (root / 'work' / rel).read_bytes() == (root / 'orig' / rel).read_bytes(), True)

for b in bad:
    print('MISMATCH', b)
print('check_log_boxes: %s (%s)' % ('FAIL %d' % len(bad) if bad else 'OK', root))
sys.exit(1 if bad else 0)
