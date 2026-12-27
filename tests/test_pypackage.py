import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "packages" / "python" / "src"))
from exporters import pypackage  # noqa: E402

pypackage.sync()
import vietadmindata as v  # noqa: E402


class PackageTest(unittest.TestCase):
    def test_version_matches_citation(self):
        self.assertEqual(v.__version__, pypackage.version())

    def test_counts(self):
        self.assertEqual((len(v.provinces()), len(v.communes())), (34, 3321))
        self.assertTrue(all(len(c["unit_code"]) == 5 for c in v.communes()))

    def test_find(self):
        self.assertEqual(v.find_province("ha noi"), [])  # không bỏ dấu tiếng Việt
        self.assertEqual(v.find_province("Thành phố Hà Nội")[0]["province_code"], "01")
        self.assertEqual(v.find_commune("Ba Đình", province="Hà Nội")[0]["unit_code"], "00004")
        self.assertEqual(v.find_commune("00004")[0]["unit_full_name"], "Phường Ba Đình")

    def test_old_to_new(self):
        hit = v.old_to_new("Hàng Bạc")[0]
        self.assertEqual((hit["unit_full_name"], hit["share"]), ("Phường Hoàn Kiếm", "whole"))

    def test_offices(self):
        rows = v.offices(unit_code="00004", office_type="hcc")
        self.assertTrue(rows and all(r["unit_code"] == "00004" for r in rows))


if __name__ == "__main__":
    unittest.main()
