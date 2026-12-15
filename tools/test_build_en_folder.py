import os
from pathlib import Path
import tempfile
import unittest
import zipfile

from build_en_folder import PACE_NEW, PACE_OLD, pace_table, zip_entry

ROOT = Path(__file__).resolve().parent.parent


class JapanesePaceTests(unittest.TestCase):
    def test_only_the_eight_multipliers_change(self):
        raw = (ROOT / "work" / "データベース" / "編.tsv").read_bytes()
        new = pace_table(raw)
        old_rows = raw.decode("cp932").split("\r\n")
        new_rows = new.decode("cp932").split("\r\n")
        self.assertEqual(len(old_rows), len(new_rows))
        changed = []
        for old, now in zip(old_rows, new_rows):
            for column, (a, b) in enumerate(zip(old.split("\t"), now.split("\t"))):
                if a != b:
                    changed.append((old.split("\t")[0], column, a, b))
        self.assertEqual(changed, [(k, 3, PACE_OLD[k], PACE_NEW[k]) for k in sorted(PACE_OLD)])
        self.assertTrue(all(int(PACE_NEW[k]) < int(PACE_OLD[k]) for k in PACE_OLD))

    def test_refuses_unexpected_table(self):
        raw = (ROOT / "work" / "データベース" / "編.tsv").read_bytes()
        with self.assertRaises(SystemExit):
            pace_table(pace_table(raw))


class PatchArchiveTests(unittest.TestCase):
    def test_source_timestamps_do_not_enter_archive(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source.txt"
            source.write_bytes(b"English document\n")
            archives = []
            for number, timestamp in enumerate((1000000000, 1700000000)):
                os.utime(source, (timestamp, timestamp))
                destination = root / f"patch-{number}.zip"
                with zipfile.ZipFile(destination, "w") as archive:
                    zip_entry(archive, source, "documents/translation.txt")
                archives.append(destination.read_bytes())
            self.assertEqual(archives[0], archives[1])
            with zipfile.ZipFile(root / "patch-0.zip") as archive:
                entry = archive.infolist()[0]
                self.assertEqual(entry.date_time, (1980, 1, 1, 0, 0, 0))
                self.assertEqual(entry.extra, b"")
                self.assertEqual(archive.read(entry), source.read_bytes())
                self.assertEqual(entry.external_attr >> 16, 0o100644)


if __name__ == "__main__":
    unittest.main()
