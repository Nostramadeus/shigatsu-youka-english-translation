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


def md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


def ship_entries():
    out = []
    for line in SHIP_LIST.read_text(encoding='utf-8').splitlines():
        line = line.split('#')[0].strip()
        if line:
            out.append(line.replace('\\', '/'))
    return out


def zip_entry(archive, source, name):
    entry = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    entry.compress_type = zipfile.ZIP_DEFLATED
    archive.writestr(entry, source.read_bytes())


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
        missing = [e for e in EXTRAS if e.startswith('README-') and not (ROOT / 'patch' / e).exists()]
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
        print('zip:', out, out.stat().st_size, 'bytes')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
