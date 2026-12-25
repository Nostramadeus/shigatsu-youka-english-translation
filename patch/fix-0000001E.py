"""R1 2026-09-26: encyclopedia names are printed from the display column 表示名, the key column stays Japanese.
See patch/dispcol.py. Run by tools/compile_en.sh (or directly: IN.lsb OUT.lsb; idempotent).

Game follow-up r2 2026-10-30 (same write, patch/exprfix.py checks): the length bar of a scenario-type reference
(idx 372/373, the "start this reference?" panel) was scaled for Japanese reference lengths:
    width  選択文字数バー 5      = 50000 / (200000 / リファレンス文字数)    (500 px at 2,000 characters)
    alpha  選択文字数バーアルファ 11 = 255 * リファレンス文字数 / 2000
English references run about 2.3x the Japanese length, so both get x2.5: 200000 -> 500000, 2000 -> 5000.
Each site must hold its original expression with the constant either the original or the fixed value."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dispcol import run, key_at_dblocate, wrap_result
import exprfix as xf

SITES = [
    (2420, 'PR_TEXT', '出来事名', '表示名'),
    (2520, 'PR_TEXT', '出来事名', '表示名'),
]
BAR = [(5, '____1', None, [xf.I(200000), xf.V('リファレンス文字数')]), (4, '____3', None, [xf.I(500), xf.I(100)]),
       (5, '____4', None, [xf.V('____3'), xf.V('____1')]), (1, '____arg', None, [xf.V('____4')])]
ALPHA = [(4, '____0', None, [xf.I(255), xf.V('リファレンス文字数')]), (5, '____1', None, [xf.V('____0'), xf.I(2000)]),
         (1, '____arg', None, [xf.V('____1')])]
R2 = [
    (372, 'PropMotion', None, BAR, xf.const_fixed(BAR, {('____1', 0): (200000, 500000)}),
     xf.obj_is('"選択文字数バー"', '5')),
    (373, 'PropMotion', None, ALPHA, xf.const_fixed(ALPHA, {('____1', 1): (2000, 5000)}),
     xf.obj_is('"選択文字数バーアルファ"', '11')),
]


def r2(script):
    done, already = xf.apply_sites(script, R2, 'fix-0000001E')
    print('fix-0000001E: r2 reference length bar x2.5 at idx 372/373 (%d rewritten, %d already fixed)' % (done, already))
    # Lane 1 2026-11-03 (keyaudit2): C1 the reference viewer name (English, from リファレンスデータベース 閲覧人物) is
    # mapped back to the 人物名簿 key before DBLocate, so the viewer-name colour is found again (idx 609/610 detail
    # panel, 1567/1568 partial comment). C3 the "people unlocked" banner (idx 2437 DBGetActive(), idx 2531
    # データベース名 = the person table name, a key) prints the 人物名簿 表示名.
    key_at_dblocate([(609, 'Calc'), (610, 'Calc'), (1567, 'Calc'), (1568, 'Calc')], 'fix-0000001E')(script)
    wrap_result([(2437, 'PR_TEXT'), (2531, 'PR_TEXT')], 'fix-0000001E')(script)
    # Lane X4 2026-11-13 (Fix 1, patch/pointmul.py): the 8 reward sites read the whole-number column ポイント倍率100
    # instead of DBGetFloat("ポイント倍率"): 1000 * x -> 10 * DBGetInt(..), 500 * x -> 5 * DBGetInt(..).
    pointmul.apply(script, POINT_SITES, 'fix-0000001E')
    gimmick_names(script)
    # Lane X5 2026-11-13 (coordinator follow-up): idx 4484 SetProp @Sender 50 joined 呪日 and 呪時間 with nothing
    # between them ("January 112:34"); one " " literal goes between them (patch/exprfix.py date_space).
    done, already = xf.date_space(script, [(4484, 'SetProp', 'Value')], 'fix-0000001E')
    print('fix-0000001E: X5 space between day and hour at idx 4484 (%d rewritten, %d already fixed)' % (done, already))


def gimmick_names(s):
    """translate-all 2026-12: the report header drew the raw gimmick value (リバース, ターン ...). That value is a key: icon file name
    (idx 48/51/54), compares (idx 37, 63-77), array index. It stays; only the six SetProp texts look the name up in the
    system text table, whose 使用場所 column already holds it in English (システムテキスト.tsv rows リバース ... ファントム):
        DBGetStr("特殊N") -> DBDirectGetStr("システムテキスト", "項目", DBGetStr("特殊N"), 0, 0, "使用場所", DBGetStr("特殊N"))
    No row = the value itself, as before."""
    from livemaker.lsb.core import OpeData, OpeDataType, OpeFuncType, Param, ParamType
    S, V, F = ParamType.Str, ParamType.Var, ParamType.Flag
    for idx, col in ((49, '特殊1'), (52, '特殊2'), (55, '特殊3'), (4948, '特殊1'), (4951, '特殊2'), (4954, '特殊3')):
        p = s.commands[idx]['Value']
        if any(e.name == '____93' for e in p.entries):
            print('fix-0000001E: idx %d gimmick name already English' % idx)
            continue
        k = [i for i, e in enumerate(p.entries) if e.type == OpeDataType.Func and e.func == OpeFuncType.DBGetStr]
        if s.commands[idx].type.name != 'SetProp' or len(k) != 1 or 'DBGetStr("%s")' % col not in str(p):
            sys.exit('fix-0000001E: idx %d is %s' % (idx, p))
        raw = p.entries[k[0]].name
        for e in p.entries[k[0] + 1:]:
            for o in e.operands:
                if o.type == V and o.value == raw:
                    o.value = '____93'
        p.entries[k[0] + 1:k[0] + 1] = [
            OpeData(type=OpeDataType.To, name='____90', operands=[Param(value='システムテキスト', type=S)]),
            OpeData(type=OpeDataType.To, name='____91', operands=[Param(value='項目', type=S)]),
            OpeData(type=OpeDataType.To, name='____92', operands=[Param(value='使用場所', type=S)]),
            OpeData(type=OpeDataType.Func, name='____93', func=OpeFuncType.DBDirectGetStr, operands=[
                Param(value='____90', type=V), Param(value='____91', type=V), Param(value=raw, type=V),
                Param(value=0, type=F), Param(value=0, type=F), Param(value='____92', type=V), Param(value=raw, type=V)])]
        print('fix-0000001E: idx %d gimmick name -> %s' % (idx, p))


import pointmul  # noqa: E402
P1, P2 = '書簡残ポイント', 'シナリオ前ポイント'
POINT_SITES = [(320, xf.I(1000), P1), (321, xf.I(1000), P2), (2556, xf.I(500), P1), (2557, xf.I(500), P2),
               (2567, xf.I(1000), P1), (2568, xf.I(1000), P2), (5213, xf.I(1000), P1), (5214, xf.I(1000), P2)]

run(SITES, 'fix-0000001E', extra=r2)
