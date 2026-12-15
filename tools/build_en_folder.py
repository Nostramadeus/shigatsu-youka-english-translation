"""Assemble the playable English game folder and (optionally) the patch zip for friends.

    uv run tools/build_en_folder.py            # sync game/en (the English play folder) from work/ per tools/ship-list.txt
    uv run tools/build_en_folder.py --zip      # also write patch/shigatsu-youka-en-patch-YYYY-MM-DD.zip

Set SY_PATCH_DIR to place the ZIP in a different build-output directory.

The EN folder holds a HARD LINK of the 1 GB exe (same bytes as the original folder, zero extra disk),
live.dll, Readme.txt, and the translated loose files. LiveMaker loads loose files next to the exe in their
archive-relative path and they override the archive, so nothing is patched into the exe (see tools/harness/README).
The folder keeps its own save.dat, separate from the Japanese install.

Safety: never copies the harness skip files (0000001C.lsb, or a 000000F2.lsb identical to the harness skip build);
never touches the exe, live.dll, Readme.txt, save.dat, SS/. Stale .lsb / .tsv files that are no longer in the
ship list are removed from the EN folder so it always equals work/ + ship-list.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / 'work'
EN_DIR = Path(os.environ.get('SY_EN_DIR', str(Path(__file__).resolve().parent.parent / 'game' / 'en')))  # the English play folder (exe hard-linked from game/jp)
JP_DIR = Path(__file__).resolve().parent.parent / 'game' / 'jp'   # the untouched Japanese install (v2.0.0.4)
SHIP_LIST = ROOT / 'tools' / 'ship-list.txt'
SKIP_F2 = ROOT / 'tools' / 'harness' / 'work' / 'loose' / '000000F2.lsb'
SKIP_1C = ROOT / 'tools' / 'harness' / 'work' / 'loose' / '0000001C.lsb'
NEVER = set()  # the harness skip builds are refused by HASH (below), so a translated 0000001C / 000000F2 can ship
KEEP = {'live.dll', 'Readme.txt', 'save.dat', 'SS', 'README-EN.txt'}
# loose files from patch/ added to the zip root; a missing README-*.txt refuses packaging
EXTRAS = ('README-EN.txt', 'README-BEFORE-PLAYING.txt', 'README-ABOUT-JUMPSCARES.txt',
          'README-UNGARBLED-ENCYCLOPEDIA-TEXT.txt', 'Play (fullscreen).cmd')

# 2026-12-16 (owner): optional add-on folder in the zip, "Japanese points pace". Points = characters read x the arc's
# whole-number multiplier (column ポイント倍率100 of 編.tsv, patch/pointmul.py); English text has ~2.35x the characters,
# so English players earn ~2x the points. The add-on is the shipped 編.tsv with lower multipliers: per arc
# old x (Japanese arc income / English arc income) for a player who reads everything (Fable estimate 2026-12-16,
# AI-HANDOFF.md). Only these 8 cells differ; the integer formula is unchanged and every value is smaller, so the
# overflow bound of patch/pointmul.py still holds. Built from the shipped table at zip time, so it always matches.
PACE_DIR = 'OPTIONAL - Japanese points pace'
PACE_README = 'README-OPTIONAL-JAPANESE-POINTS-PACE.txt'
PACE_OLD = {'0': '175', '1': '200', '2': '200', '3': '250', '4': '250', '5': '500', '6': '5000', '7': '500'}
PACE_NEW = {'0': '100', '1': '105', '2': '110', '3': '132', '4': '129', '5': '227', '6': '3237', '7': '240'}


def pace_table(raw):
    """The add-on 編.tsv bytes: raw (CP932) with column ポイント倍率100 swapped from PACE_OLD to PACE_NEW per ID.
    Refuses if the shipped values are not exactly PACE_OLD or any other byte would change."""
    text = raw.decode('cp932')
    nl = '\r\n' if '\r\n' in text else '\n'
    lines = text.split(nl)
    if nl.join(lines).encode('cp932') != raw:
        sys.exit('REFUSING: 編.tsv does not round-trip through CP932')
    head = lines[0].split('\t')
    idc, col = head.index('ID'), head.index('ポイント倍率100')
    seen = set()
    for i in range(1, len(lines)):
        if not lines[i]:
            continue
        cells = lines[i].split('\t')
        key = cells[idc]
        if PACE_OLD.get(key) != cells[col] or key in seen:
            sys.exit(f'REFUSING: 編.tsv row {i} (ID {key!r}, ポイント倍率100 {cells[col]!r}) is not the expected value; update PACE_OLD/PACE_NEW')
        seen.add(key)
        cells[col] = PACE_NEW[key]
        lines[i] = '\t'.join(cells)
    if seen != set(PACE_OLD):
        sys.exit(f'REFUSING: 編.tsv has IDs {sorted(seen)}, expected {sorted(PACE_OLD)}')
    return nl.join(lines).encode('cp932')


def md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


def ship_entries():
    out = []
    for line in SHIP_LIST.read_text(encoding='utf-8').splitlines():
        line = line.split('#')[0].strip()
        if line:
            out.append(line.replace('\\', '/'))
    return out


def zip_entry(archive, source, name, data=None):
    entry = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    entry.compress_type = zipfile.ZIP_DEFLATED
    archive.writestr(entry, source.read_bytes() if data is None else data)


def main(argv):
    exes = sorted(EN_DIR.glob('*.exe'))
    if not exes:
        sys.exit(f'{EN_DIR} has no exe. Create it once with: cd {EN_DIR} && ln "<JP exe>" . (hard link)')
    skip_hashes = {p.name: md5(p) for p in (SKIP_F2, SKIP_1C) if p.exists()}
    shipped, pending = [], []
    for rel in ship_entries():
        name = Path(rel).name
        if name in NEVER:
            sys.exit(f'REFUSING to ship harness skip file {rel}')
        src = WORK / rel
        if not src.exists():
            pending.append(rel)
            continue
        if name in skip_hashes and md5(src) == skip_hashes[name]:
            sys.exit(f'REFUSING: work/{name} is the harness skip build (notices/navigator bypassed). Recompile it from lns-en.')
        dst = EN_DIR / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists() or md5(dst) != md5(src):
            shutil.copyfile(src, dst)
            print('updated ', rel)
        shipped.append(rel)
    # remove stale loose files
    want = set(shipped)
    for p in list(EN_DIR.rglob('*.lsb')) + list(EN_DIR.rglob('*.tsv')):
        rel = p.relative_to(EN_DIR).as_posix()
        if rel not in want:
            p.unlink()
            print('removed stale', rel)
    readme = ROOT / 'patch' / 'README-EN.txt'
    if readme.exists():
        shutil.copyfile(readme, EN_DIR / 'README-EN.txt')
    print(f'EN folder: {len(shipped)} files shipped, {len(pending)} pending: {pending}')
    if '--zip' in argv:
        if pending:
            sys.exit('REFUSING to package: ship-list files are missing')
        # 2026-12-06: a missing player README is an error, not a silent skip
        missing = [e for e in EXTRAS + (PACE_README,) if e.startswith('README-') and not (ROOT / 'patch' / e).exists()]
        if missing:
            sys.exit(f'REFUSING to package: patch/ is missing {missing}')
        # 2026-12-06: the built tables must pass the mojibake check (six People cells stay garbled as in the original)
        if subprocess.run([sys.executable, str(ROOT / 'tools' / 'verify_db_tables.py'),
                           '--base', str(EN_DIR / 'データベース')]).returncode:
            sys.exit('REFUSING to package: tools/verify_db_tables.py failed')
        out = Path(os.environ.get('SY_PATCH_DIR', str(ROOT / 'patch'))) / f'shigatsu-youka-en-patch-{datetime.now(timezone.utc).date().isoformat()}.zip'
        out.parent.mkdir(exist_ok=True)
        with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
            for rel in shipped:
                zip_entry(z, WORK / rel, rel)
            for extra in EXTRAS:
                f = ROOT / 'patch' / extra
                if f.exists():
                    zip_entry(z, f, extra)
            hen = WORK / 'データベース' / '編.tsv'
            zip_entry(z, hen, f'{PACE_DIR}/データベース/編.tsv', pace_table(hen.read_bytes()))
            zip_entry(z, ROOT / 'patch' / PACE_README, f'{PACE_DIR}/{PACE_README}')
        print('zip:', out, out.stat().st_size, 'bytes')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
