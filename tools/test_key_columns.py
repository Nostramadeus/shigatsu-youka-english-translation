"""Guard: no table cell that the game uses as a KEY gets translated without a review (2026-12-28, FABLE-KEY-RISK.md test T1).

The game looks rows up by text, builds variable, object and file names from table cells and compares cells with fixed words. A
translated key breaks an unlock or a screen without any error message. This test reads every compiled script (orig/ and the
shipped one, tools/ship-list.txt), lists each use of a table column as a key, and checks every cell that differs from orig/.

    uv run --no-project --with pylivemaker python tools/test_key_columns.py [--root REPO] [--tables DIR] [--lock] [--uses COLUMN]
    needs the complete orig/ (mini PC copy); about 5 minutes the first time, seconds later (cache: work/key-columns-cache.json)

Uses that count as a key: search column or search value (DBLocate, DBDirect..., DBCopyTable), compare (= and <>), variable name (AssignTemp,
VarExists), array index, object name or parent, file path, any function that is not a plain text function. A cell copied into a
variable or array is followed inside the same script. The comma file ナビデータ.txt (= シナリオデータベース.tsv) is read by
position: array 二元配列[row][position]. Not followed: a variable that one script fills and another one compares.

A changed cell of a key column passes when one of these holds:
  marker  the column is only compared with fixed words, and "cell = word" is true for the same rows as in the original
          (the word may have changed in the script together with the cell);
  a row in patch/key-columns.tsv (table, column, rule, value, note):
    other-table   the column name is a key of another table; checked: every use has another table active
    ref T.C       the cell names a row of table T by its column C; checked: it is the English of the same row
    locked N:SHA  reviewed state: exactly these N changed cells. One more or one other changed cell fails.
--lock prints the locked rows for everything that fails. Print them only after a review of each use (--uses COLUMN)."""
import argparse
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

NAVI, NAVI_ARRAY, NAVI_TSV = 'NAVI', '二元配列', 'シナリオデータベース.tsv'
COUNT = set('Length JLength Pos JPos GetArraySize IsDelimiter Not Random'.split())      # the result is a number, not the cell
TEXT = set('Copy JCopy Delete JDelete Insert JInsert Trim JTrim StringReplace IntToStr StrToIntDef StrToFloatDef Int Float '
           'Abs Fabs Max Min Fmax Fmin AddDelimiter ArrayToString TrimArray SetArray HanToZen ZenToHan LowerCase UpperCase'.split())
NAMES = {'Name', 'ObjName', 'PR_PARENT', 'PR_SOURCE', 'PR_TAG', 'Source', 'Target', 'File', 'Page'}
FILE = re.compile(r'\\(?![rn])|\.(gal|ogg|wmv|lcm|lsb|lsc|tsv|txt|png)$', re.I)


def scan(path):
    """-> {'n': command count, 'uses': [[idx, column pattern, role, word, table]], 'files': [[table, path pattern]]}"""
    from livemaker.lsb import LMScript
    from livemaker.lsb.core import LiveParser, OpeDataType as T, ParamType as PT
    cmds = LMScript.from_file(str(path)).commands
    taint, uses, files = collections.defaultdict(set), [], []

    def pat(n):
        if 'lit' in n: return re.escape(n['lit'])
        return ''.join(re.escape(p) if p is not None else '.*' for p in n.get('parts', [None]))

    def merge(*ns):
        return {'src': set().union(*[n.get('src', set()) for n in ns])}

    for last in (False, True):
        active = ''
        for i, c in enumerate(cmds):
            for key, val in c.args.items():
                for p in ([val] if isinstance(val, LiveParser) else getattr(val, 'parsers', None) or []):
                    env = {}

                    def node(o):
                        if o.type != PT.Var: return {'lit': str(o.value)}
                        if o.value in env: return env[o.value]
                        return {'var': o.value, 'src': set(taint.get(o.value, ()))}

                    def use(n, role, word=''):
                        if last:
                            for col, tab in sorted(n.get('src', ())): uses.append([i, col, role, word, tab])

                    for e in p.entries:
                        a = [node(o) for o in e.operands]; r = merge(*a); fn = e.func.name if e.type == T.Func and e.func is not None else ''
                        if e.type == T.To:
                            r = a[0]
                            if not e.name.startswith('____'): taint[e.name] |= r.get('src', set())
                            elif env.get(e.name, {}).get('arr'): taint[env[e.name]['arr']] |= r.get('src', set())
                        elif e.type == T.ComboStr:
                            r['parts'] = sum([n['parts'] if 'parts' in n else [n.get('lit')] for n in a], [])
                            if any(x and FILE.search(x) for x in r['parts']): use(r, 'file')
                        elif e.type in (T.Equal, T.NEqual) and len(a) == 2:
                            for x, y in (a, a[::-1]):
                                if x.get('src'): use(x, *(('marker', y['lit']) if 'lit' in y and 'parts' not in x else ('compare',)))
                        elif e.type in (T.Big, T.Small, T.EBig, T.ESmall) or fn in COUNT: r = {}
                        elif fn in ('SetProp', 'GetProp'): use(a[0], 'name'); r = {}
                        elif e.type == T.DimTo:
                            for n in a[1:]: use(n, 'index')
                            arr = a[0].get('var', ''); at = arr + '[%s]' % ','.join(n.get('lit', '?') for n in a[1:])      # one fixed place of an array = its own variable
                            r = {'arr': arr if '?' in at else at, 'src': set(a[0].get('src', ())) | (set() if '?' in at else set(taint.get(at, ())))}
                            if '?' in at: r['src'] |= set().union(*[x for k, x in taint.items() if k.startswith(arr + '[')])
                            if arr == NAVI_ARRAY and len(a) > 2 and 'lit' in a[-1]: r['src'] = {('#' + a[-1]['lit'], NAVI)}
                        elif fn in ('DBSetActive', 'DBCreateTable'): active = a[0].get('lit', '')
                        elif fn == 'DBLoadTsvFile': files.append([active, pat(a[0])])
                        elif fn.startswith('DBGet') and fn[5:] in ('Str', 'Int', 'Float', 'Bool'): r = {'src': {(pat(a[0]), active)}}
                        elif fn == 'DBLocate':
                            use({'src': {(pat(a[0]), active)}}, 'search'); use(a[1], 'search value')
                        elif fn.startswith('DBDirect'):
                            tab = a[0].get('lit', ''); use({'src': {(pat(a[1]), tab)}}, 'search'); use(a[2], 'search value')
                            r = {'src': {(pat(a[5]), tab)} | (a[6].get('src', set()) if len(a) > 6 else set())}
                        elif fn == 'DBCopyTable':
                            use({'src': {(pat(a[1]), active)}}, 'search'); use(a[2], 'search value')
                        elif fn in ('AddArray', 'StringToArray', 'CopyArray', 'InsertArray'):
                            to, frm = (a[1], a[0]) if fn == 'StringToArray' else (a[0], merge(*a[1:]))
                            taint[to.get('var', '')] |= frm.get('src', set())
                        elif fn and fn not in TEXT: use(r, fn)
                        env[e.name] = r
                    if key in NAMES and env: use(list(env.values())[-1], 'name')
    seen = []
    for u in uses:
        if u not in seen: seen.append(u)
    return {'n': len(cmds), 'uses': seen, 'files': files}


def scan_all(root):
    cache_file = root / 'work/key-columns-cache.json'; me = hashlib.sha1(Path(__file__).read_bytes().split(b'def scan_all')[0]).hexdigest()
    cache = json.loads(cache_file.read_text(encoding='utf-8')) if cache_file.exists() else {}
    if cache.get('scanner') != me: cache = {'scanner': me}
    ship = {l.split('#')[0].strip().replace('\\', '/') for l in (root / 'tools/ship-list.txt').read_text(encoding='utf-8').splitlines()}
    out = []
    for p in sorted((root / 'orig').rglob('*.lsb')):
        rel = p.relative_to(root / 'orig').as_posix(); pair = []
        for q in (p, root / 'work' / rel if rel in ship else p):
            h = hashlib.sha1(q.read_bytes()).hexdigest()
            if h not in cache: cache[h] = scan(q)
            pair.append(cache[h])
        out.append((rel, *pair))
    if len(out) < 500: sys.exit('test_key_columns: orig/ is not complete here (%d scripts); run it in the mini PC copy' % len(out))
    cache_file.write_text(json.dumps(cache, ensure_ascii=False), encoding='utf-8')
    return out


def table(path, enc):
    return [l.split('\t') for l in path.read_bytes().decode(enc, 'replace').lstrip('\ufeff').replace('\r', '').split('\n') if l]


class Checker:
    def __init__(self, root, tables):
        self.root, self.tables, self.scripts = root, tables, scan_all(root)
        self.load = collections.defaultdict(set)        # table name -> path patterns
        self.uses = []                                  # (script, idx, column, role, table, original word, present word)
        for rel, o, n in self.scripts:
            for t, f in o['files'] + n['files']: self.load[t].add(f)
            words = collections.defaultdict(list)       # same command, column and table = the same test, before and now
            for u in o['uses'] if o['n'] == n['n'] else []:
                if u[2] == 'marker': words[(u[0], u[1], u[4])].append(u[3])
            now = collections.Counter((u[0], u[1], u[4]) for u in n['uses'] if u[2] == 'marker')
            for u in n['uses']:
                if u[2] != 'marker': continue
                k = (u[0], u[1], u[4]); fits = len(words[k]) == now[k] or now[k] == 0
                self.uses.append((rel, *u[:2], 'marker', u[4], words[k].pop(0), u[3]) if fits and words[k] else (rel, *u[:2], 'compare', u[4], None, None))
                now[k] -= 1 if fits else 0
            self.uses += [(rel, u[0], u[1], u[2], u[4], None, None) for u in n['uses'] if u[2] != 'marker']
        self.load[NAVI].add(re.escape(NAVI_TSV))
        self.lock = {}
        f = root / 'patch/key-columns.tsv'
        for r in (table(f, 'utf-8') if f.exists() else []):
            if not r[0].startswith('#'): self.lock[(r[0], r[1])] = (r[2], r[3] if len(r) > 3 else '')

    def loads(self, name, rel):
        """can the active table `name` be the file rel? unknown name = yes"""
        if name not in self.load: return True
        return any(re.search('(^|' + re.escape('\\') + ')' + f.rsplit(re.escape('\\'), 1)[-1] + '$', rel.rsplit('/', 1)[-1]) for f in self.load[name])

    def pair(self, rel):
        o, n = table(self.root / 'orig/データベース' / rel, 'cp932'), table(self.tables / rel, 'utf-8')
        w = len(o[0])                                    # a table may have extra English columns at its right end
        if len(o) != len(n) or any(len(b) < len(a) for a, b in zip(o, n)): raise ValueError('row or column count differs from orig')
        o = [r + [''] * (w - len(r)) for r in o]; return o, [r + [''] * (w - len(r)) for r in n]

    def run(self):
        """-> list of (table, column, status, text)"""
        out = []
        for p in sorted(self.tables.rglob('*.tsv')):
            rel = p.relative_to(self.tables).as_posix()
            if not (self.root / 'orig/データベース' / rel).exists(): continue
            try: o, n = self.pair(rel)
            except ValueError as e: out.append((rel, '*', 'FAIL', str(e))); continue
            for c, head in enumerate(o[0]):
                name = head.split(' ')[0]                # "NAME type size": the size may grow, the name is what the scripts ask for
                diff = [r for r in range(len(o)) if o[r][c] != n[r][c] and (r or n[0][c].split(' ')[0] != name)]
                if not diff: continue
                hit = [u for u in self.uses if (u[2] == '#%d' % c if u[4] == NAVI else re.fullmatch(u[2], name)) and (u[4] != NAVI or rel == NAVI_TSV)]
                if 0 in diff: out.append((rel, name, 'FAIL', 'the column NAME is changed'))
                elif hit: out.append((rel, name) + self.judge(rel, name, c, o, n, diff, hit))
        return out

    @staticmethod
    def sha(diff, n, c):
        return '%d:%s' % (len(diff), hashlib.sha1('\n'.join('%d\t%s' % (r, n[r][c]) for r in diff).encode()).hexdigest()[:12])

    def judge(self, rel, name, c, o, n, diff, hit):
        rule, val = self.lock.get((rel, name), ('', ''))
        own = [u for u in hit if self.loads(u[4], rel)]
        sha = self.sha(diff, n, c); own.sort(key=lambda u: u[3] == 'marker')
        where = '; '.join('%s idx %d %s' % (u[0], u[1], u[3]) for u in own[:3]) + (' ... %d uses' % len(own) if len(own) > 3 else '')
        if rule == 'locked': return ('ok', 'locked ' + sha) if val == sha else ('FAIL', 'key column: now %s changed cells, reviewed %s | %s' % (sha, val, where))
        if rule == 'ref':
            t, k = val.rsplit('.tsv.', 1); a, b = self.pair(t + '.tsv'); k = a[0].index(k); en = {x[k]: y[k] for x, y in zip(a, b)}
            bad = [r for r in diff if en.get(o[r][c]) != n[r][c]]
            return ('FAIL', 'row %d does not name the English of %s' % (bad[0] + 1, val)) if bad else ('ok', 'ref %s, %d cells' % (val, len(diff)))
        if rule == 'other-table' and not own: return ('ok', 'key only in another table (%d uses)' % len(hit))
        if own and all(u[3] == 'marker' for u in own):
            for u in own:
                for r in range(1, len(o)):
                    if (o[r][c] == u[5]) != (n[r][c] == u[6]):
                        return ('FAIL', 'row %d: the script tests this cell for a fixed word (%s idx %d), cell and word no longer fit' % (r + 1, u[0], u[1]))
            return ('ok', 'marker words fit, %d cells' % len(diff))
        return ('FAIL', '%d changed cells [%s] | %s' % (len(diff), sha, where or 'same name is a key of another table (%d uses): needs a row other-table' % len(hit)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument('--tables', type=Path, help='default: ROOT/tsv-en')
    ap.add_argument('--lock', action='store_true'); ap.add_argument('--uses')
    a = ap.parse_args()
    k = Checker(a.root, a.tables or a.root / 'tsv-en')
    if a.uses:
        for u in k.uses:
            if u[2] == a.uses or (u[4] != NAVI and re.fullmatch(u[2], a.uses)): print('\t'.join(str(x) for x in u))
        return 0
    rows = k.run(); bad = [r for r in rows if r[2] != 'ok']
    for r in rows if not a.lock else []: print('\t'.join(r))
    for r in bad if a.lock else []:
        m = re.search(r'\[(\d+:\w+)\] \| (.*)', r[3])
        if m: print('\t'.join((r[0], r[1], 'other-table' if m[2].startswith('same name') else 'locked', '' if m[2].startswith('same name') else m[1], '')))
    print('test_key_columns: %d changed columns are read as a key, %d fail' % (len(rows), len(bad)), file=sys.stderr)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
