"""English item names for the engine's own system menu (translate-all 2026-12).

The menu's item names live in the array システムメニュー項目名 (scope 0 = stored inside every save slot), filled once at game
start by ノベルシステム/■初期化.lsb idx 69. Changing that one literal would (a) ship ■初期化, which the scroll-back logs forbid
(tools/check_log_boxes.py), and (b) leave the Japanese names in every existing save slot. So ■初期化 stays the original and the
scripts that DRAW the names fill the array themselves, right before they read it: works for a new game and for any old slot.
Safe because the names are only drawn and looked up by position in the same array (IndexOfStr -> システムメニュー項目値[n]);
the values (項目値, the real keys, also stored in slots) stay Japanese. Same count, same order, no comma, all different.

    fill(script, idx, prop, tag)   put StringToArray(names, システムメニュー項目名, ",") in front of command idx's expression
"""
import sys

from livemaker.lsb.core import OpeData, OpeDataType, OpeFuncType, Param, ParamType

NAMES = ['Hide Text', 'Scenario Log', 'Skip Read Text', 'Auto Text Advance', 'Save', 'Load', 'Options', 'Skip Read Text Automatically', 'Text Speed...', 'Auto Text Advance Time Settings...', 'Select Font...', 'Play Sound', 'Adjust Volume...', 'BGM', 'Ambient Sound', 'Sound Effects', 'Select MIDI Output Port...', 'Full Screen', 'Display Mode...', 'Break Off Scenario', 'Break Off the Scenario', 'Exit']
ARR = 'システムメニュー項目名'
JP_COUNT = 22


def fill(s, idx, prop, tag, expect):
    if len(NAMES) != JP_COUNT or len(set(NAMES)) != JP_COUNT or any(',' in n for n in NAMES):
        sys.exit(f'{tag}: bad name list')
    cmd = s.commands[idx]
    ents = cmd[prop].entries
    if any(e.name == '____90' for e in ents):
        print(f'{tag}: idx {idx} already fills the English item names')
        return
    if str(cmd[prop]) != expect:
        sys.exit(f'{tag}: idx {idx} {prop} is {cmd[prop]}, expected {expect!r}')
    S, V = ParamType.Str, ParamType.Var
    cmd[prop].entries = [
        OpeData(type=OpeDataType.To, name='____90', operands=[Param(value=','.join(NAMES), type=S)]),
        OpeData(type=OpeDataType.To, name='____91', operands=[Param(value=',', type=S)]),
        OpeData(type=OpeDataType.Func, name='____92', func=OpeFuncType.StringToArray, operands=[
            Param(value='____90', type=V), Param(value=ARR, type=V), Param(value='____91', type=V)]),
    ] + list(ents)
    print(f'{tag}: idx {idx} {prop} fills the English item names first')
