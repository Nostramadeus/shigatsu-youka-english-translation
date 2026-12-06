"""Fail-closed check of the built data tables (game/en/データベース by default): every table decodes as CP932, and no
cell holds a run of UTF-8 bytes read as CP932 (mojibake) EXCEPT the six People cells below, which must hold exactly
the original game's garbled bytes.
    uv run tools/verify_db_tables.py                 # checks game/en/データベース
    uv run tools/verify_db_tables.py --base <dir>    # checks another copy of the データベース folder
Exit 1 on any problem.

Owner ruling 2026-12-06 ("do A", notes/v2/DECISIONS.md): in the Japanese game these six People entries turn into
unreadable characters partway through, probably on purpose. The English shows the same: a translation of the readable
Japanese start, then the ORIGINAL garbled bytes, byte for byte. DO NOT "FIX" THEM. Their decoded English lives in
README.md ("Not sure: encyclopedia entries that turn unreadable") and patch/README-UNGARBLED-ENCYCLOPEDIA-TEXT.txt.
Patches up to 2026-12-04 showed clean English there; that was reverted on purpose.
Promoted from work/bugs-2026-12-04/verify.py (2026-12-06), which had no allowlist and was not tracked.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = 'データベース'
TXT = 9   # People tables: テキスト column
# A run of at least 6 three-byte UTF-8 sequences (a lost last byte shows as '?'). 6 finds all six People cells (the
# shortest, Natsumi 24, matches 7 groups) and nothing else; the deliberate date cells of シナリオデータベース rows 204-210
# col 4 match 3 to 5 groups and stay as the original shows them (Q20-3).
# BLIND SPOTS: a run of 5 or fewer groups; UTF-8 with 2-byte lead bytes (C2-DF, e.g. Latin accents) or 3-byte leads
# outside E3-E9 (e.g. EF = full-width forms); a lost byte in the middle of a sequence. STRAY below covers single bytes.
U8_RUN = re.compile(rb'(?:[\xe3-\xe9][\x80-\xbf][\x80-\xbf?]){6,}')
# Python's cp932 decodes the stray bytes 0x80, 0xA0, 0xFD, 0xFE, 0xFF (no character in Shift_JIS) as U+0080 and
# U+F8F0-U+F8F3 instead of failing; outside the allowlisted cells any of them is an error.
STRAY = re.compile('[\u0080\uf8f0-\uf8f3]')
# (table under データベース, row ID, byte offset of the garbled run in the orig cell, native clean bytes after the run in
#  orig, their English in the built cell)
ALLOW = [
    ('人物/新村栄一郎.tsv', '3', 184, b'', b''),
    ('人物/五島絵梨奈.tsv', '7', 44, b'\x81\x42', b'.'),     # orig ends with 。 after the run
    ('人物/古郡なつみ.tsv', '24', 234, b'', b''),
    ('人物/新村春花.tsv', '18', 60, b'', b''),
    ('人物/新村サクラ.tsv', '2', 0, b'', b''),                 # whole cell garbled
    ('人物/五島絵梨奈.tsv', '52', 56, b'', b''),
]


def rows(b):
    return b.split(b'\r\n') if b'\r\n' in b else b.split(b'\n')


def cell(b, rid):
    for r in rows(b):
        f = r.split(b'\t')
        if f[0] == rid.encode():
            return f[TXT]
    return None


def main(argv):
    base = Path(argv[argv.index('--base') + 1]) if '--base' in argv else ROOT / 'game' / 'en' / DB
    allowed = {(t, rid) for t, rid, *_ in ALLOW}
    bad = 0
    for p in sorted(base.rglob('*.tsv')):
        rel = p.relative_to(base).as_posix()
        b = p.read_bytes()
        try:
            b.decode('cp932')
        except UnicodeDecodeError as e:
            print('NOT CP932', rel, e); bad += 1
        for n, r in enumerate(rows(b)):
            for c, v in enumerate(r.split(b'\t')):
                if (rel, r.split(b'\t')[0].decode('cp932', 'replace')) in allowed and c == TXT:
                    continue   # checked byte for byte below
                if U8_RUN.search(v):
                    print(f'BROKEN UTF8 RUN (not allowlisted) {rel} row {n} col {c}'); bad += 1
                if STRAY.search(v.decode('cp932', 'replace')):
                    print(f'STRAY BYTE 0x80/0xA0/0xFD-0xFF (not allowlisted) {rel} row {n} col {c}'); bad += 1
    for t, rid, gs, jp_suf, en_suf in ALLOW:
        o = cell((ROOT / 'orig' / DB / t).read_bytes(), rid)
        p = base / t
        e = cell(p.read_bytes(), rid) if p.exists() else None
        if o is None or e is None:
            print(f'ALLOWLISTED CELL MISSING {t} ID {rid}'); bad += 1; continue
        run = o[gs:len(o) - len(jp_suf)]
        start = e[:len(e) - len(run) - len(en_suf)] if len(e) >= len(run) + len(en_suf) else None
        ok = (o.endswith(jp_suf) and start is not None and e == start + run + en_suf
              and all(0x20 <= ch < 0x7f for ch in start) and (gs == 0) == (start == b''))
        if not ok:
            print(f'ALLOWLISTED CELL CHANGED {t} ID {rid}: must be English start + the original garbled bytes '
                  f'({len(run)} bytes) + {en_suf!r}; see this file\'s docstring'); bad += 1
        else:
            print(f'kept garbled as in the original: {t} ID {rid} ({len(run)} bytes)')
    print('problems:', bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
