"""translate-all 2026-12: the engine volume panel draws its three row names from the same array. See patch/sysmenu.py. IN.lsb OUT.lsb; idempotent."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from livemaker.lsb import LMScript
import sysmenu

s = LMScript.from_file(sys.argv[1])
sysmenu.fill(s, 25, 'Calc', 'fix-■オプション_音量調節', 'StringToArray("BGM\\r\\n効果音\\r\\nセリフ", __items)')
open(sys.argv[2], 'wb').write(s.to_lsb())
