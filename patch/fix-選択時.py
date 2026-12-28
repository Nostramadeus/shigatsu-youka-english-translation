"""System menu, last item during a replay (2026-12-28): the click handler accepts the English AND the Japanese word.

システムメニュー/初期化.lsb idx 29 draws the item as "End Replay"; a menu that was drawn before the patch (held in an old save)
still says 回想終了. idx 1 is the only place that sees the drawn word, so only idx 1 changes:
    @ParamStr[0] == "回想終了"   ->   (@ParamStr[0] == "回想終了" | @ParamStr[0] == "End Replay")
idx 2 and 99 are an internal name (val) and stay as in the original: labels-選択時.tsv has no row for the word.
IN.lsb OUT.lsb; idempotent; stops if idx 1 is anything else."""
import sys

from livemaker.lsb import LMScript
from livemaker.lsb.core import OpeData, OpeDataType, Param, ParamType

JP, EN = '回想終了', 'End Replay'
OLD = '@ParamStr[0] == "%s"' % JP
NEW = '(%s | @ParamStr[0] == "%s")' % (OLD, EN)
s = LMScript.from_file(sys.argv[1])
cmd = s.commands[1]
if cmd.type.name != 'If' or str(cmd['Calc']) not in (OLD, NEW):
    sys.exit('fix-選択時: idx 1 is %s' % cmd)
if str(cmd['Calc']) == OLD:
    e = cmd['Calc'].entries          # ____0 = JP; ____d_1 = @ParamStr[0]; ____2 = equal; ____arg = ____2
    V = ParamType.Var
    e[3:] = [
        OpeData(type=OpeDataType.To, name='____3', operands=[Param(value=EN, type=ParamType.Str)]),
        OpeData(type=OpeDataType.Equal, name='____4', operands=[Param(value='____d_1', type=V), Param(value='____3', type=V)]),
        OpeData(type=OpeDataType.Or, name='____5', operands=[Param(value='____2', type=V), Param(value='____4', type=V)]),
        OpeData(type=OpeDataType.To, name='____arg', operands=[Param(value='____5', type=V)])]
if str(cmd['Calc']) != NEW or [str(s.commands[i]['Calc']) for i in (2, 99)] != ['val = "%s"' % JP, 'val == "%s"' % JP]:
    sys.exit('fix-選択時: result is %s' % cmd)
open(sys.argv[2], 'wb').write(s.to_lsb())
print('fix-選択時: idx 1 accepts both words')
