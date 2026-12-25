"""translate-all 2026-12: the engine system menu draws English item names, also from an old save slot. See patch/sysmenu.py. IN.lsb OUT.lsb; idempotent."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livemaker.lsb import LMScript
import sysmenu

s = LMScript.from_file(sys.argv[1])
sysmenu.fill(s, 4, 'InitVal', 'fix-システムメニュー_初期化', 'Exists(メッセージボックス)')
open(sys.argv[2], 'wb').write(s.to_lsb())
