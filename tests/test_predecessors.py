import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from common import PREDECESSORS_CSV, PREDECESSOR_FIELDS, read_csv
from importers.predecessors import build, parse_item, parse_names


class ParseTest(unittest.TestCase):
    def test_whole_and_part(self):
        line = ("1. Sắp xếp toàn bộ diện tích tự nhiên, quy mô dân số của các phường Hàng Bạc, Hàng Bồ và "
                "một phần diện tích tự nhiên, quy mô dân số của phường Cửa Đông thành phường mới có tên gọi là phường Hoàn Kiếm .")
        typ, name, olds = parse_item(line)
        self.assertEqual((typ, name), ("phường", "Hoàn Kiếm"))
        self.assertEqual(olds, [("phường", "Hàng Bạc", "", "whole"), ("phường", "Hàng Bồ", "", "whole"),
                                ("phường", "Cửa Đông", "", "part")])

    def test_district_and_mixed_types(self):
        names = parse_names("xã Chi Lăng (huyện Tràng Định), xã Chí Minh và thị trấn Thất Khê")
        self.assertEqual(names, [("xã", "Chi Lăng", "huyện Tràng Định"), ("xã", "Chí Minh", ""), ("thị trấn", "Thất Khê", "")])

    def test_remainder_drops_cross_reference(self):
        line = ("2. Sắp xếp toàn bộ diện tích tự nhiên, quy mô dân số của phường A và phần còn lại của phường B "
                "sau khi sắp xếp theo quy định tại khoản 1 Điều này thành phường mới có tên gọi là phường C .")
        self.assertEqual(parse_item(line)[2][-1], ("phường", "B", "", "remainder"))

    def test_glued_text_from_source(self):
        line = "7. Sắp xếp toàn bộ diện tích tự nhiên, quy mô dân số củathị trấn Tân Uyênvàcácxã Trung Đồng, Nậm Cầnthành xã mới có tên gọi là xã Tân Uyên ."
        names = [(t, n) for t, n, _, _ in parse_item(line)[2]]
        self.assertEqual(names, [("thị trấn", "Tân Uyên"), ("xã", "Trung Đồng"), ("xã", "Nậm Cần")])

    def test_rename(self):
        self.assertEqual(parse_item("96. Đổi tên xã Krông Na thành xã Buôn Đôn .")[2], [("xã", "Krông Na", "", "renamed")])


class DataTest(unittest.TestCase):
    def test_committed_file_matches_raw_texts(self):
        rows, problems = build()
        self.assertEqual(problems, [])
        self.assertEqual(read_csv(PREDECESSORS_CSV), [{k: r[k] for k in PREDECESSOR_FIELDS} for r in rows],
                         "Chạy python scripts/importers/predecessors.py")


if __name__ == "__main__":
    unittest.main()
