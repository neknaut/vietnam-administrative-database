"""Tra cứu đơn vị hành chính Việt Nam sau sáp nhập 1/7/2025 (34 tỉnh, 3.321 xã) từ CSV đóng gói sẵn.

    >>> import vietadmindata as v
    >>> v.find_commune("Ba Đình")[0]["unit_full_name"]
    'Phường Ba Đình'
    >>> v.old_to_new("Hàng Bạc")[0]["unit_full_name"]
    'Phường Hoàn Kiếm'

Mã `province_code` (2 chữ số) và `unit_code` (5 chữ số) là chuỗi, giữ số 0 đầu. Dữ liệu có nguồn
từng dòng và giấy phép CC BY 4.0: https://github.com/neknaut/vietnam-administrative-database
"""
import csv
import re
import unicodedata
from functools import lru_cache
from importlib import resources

__version__ = "2026.12.27"
__all__ = ["provinces", "communes", "find_province", "find_commune", "old_to_new", "offices"]

_TONE = {"oà": "òa", "oá": "óa", "oả": "ỏa", "oã": "õa", "oạ": "ọa", "oè": "òe", "oé": "óe", "oẻ": "ỏe",
         "oẽ": "õe", "oẹ": "ọe", "uỳ": "ùy", "uý": "úy", "uỷ": "ủy", "uỹ": "ũy", "uỵ": "ụy"}
_PREFIXES = ("đặc khu ", "phường ", "thị trấn ", "xã ", "tỉnh ", "thành phố ")


def _key(text):
    """Khóa so khớp: bỏ tiền tố loại, không phân biệt hoa thường và kiểu bỏ dấu (Hoà/Hòa)."""
    s = re.sub(r"\s+", " ", unicodedata.normalize("NFC", text or "").strip().lower())
    for p in _PREFIXES:
        if s.startswith(p):
            s = s[len(p):]
            break
    for old, new in _TONE.items():
        s = s.replace(old, new)
    return s


@lru_cache(maxsize=None)
def _read(name):
    with resources.files(__package__).joinpath("data", name).open(encoding="utf-8", newline="") as f:
        return tuple(csv.DictReader(f))


def provinces():
    """34 tỉnh, thành phố hiện hành (province_code, province_name, province_full_name...)."""
    return [dict(r) for r in _read("provinces.csv")]


def communes(province_code=None):
    """Xã, phường, đặc khu hiện hành; lọc theo mã tỉnh nếu có."""
    return [dict(r) for r in _read("communes.csv") if province_code in (None, r["province_code"])]


def find_province(query):
    """Tìm tỉnh theo mã hoặc tên ('Hà Nội', 'Thành phố Hà Nội')."""
    k = _key(query)
    return [dict(r) for r in _read("provinces.csv") if r["province_code"] == query or _key(r["province_name"]) == k]


def find_commune(query, province=None):
    """Tìm xã, phường, đặc khu theo mã hoặc tên; `province` là mã hoặc tên tỉnh để loại các xã trùng tên."""
    k = _key(query)
    codes = None if province is None else {p["province_code"] for p in find_province(province)}
    return [dict(r) for r in _read("communes.csv")
            if (r["unit_code"] == query or _key(r["unit_name"]) == k) and (codes is None or r["province_code"] in codes)]


def old_to_new(name):
    """Tên xã, phường, thị trấn cũ nay thuộc đơn vị nào. Mỗi kết quả là một đơn vị mới kèm `share`
    (whole toàn bộ, part một phần, remainder phần còn lại, unchanged không sắp xếp, renamed đổi tên)
    và `predecessor_district` khi nghị quyết ghi huyện cũ."""
    k = _key(name)
    units = {r["unit_code"]: r for r in _read("communes.csv")}
    out = []
    for r in _read("predecessors.csv"):
        if _key(r["predecessor_name"]) == k:
            out.append({**units[r["unit_code"]], "share": r["share"], "predecessor_type": r["predecessor_type"],
                        "predecessor_district": r["predecessor_district"]})
    return out


def offices(unit_code=None, province_code=None, office_type=None):
    """Cơ quan nhà nước (UBND, trung tâm hành chính công, công an, thuế...) theo xã hoặc tỉnh.
    `office_type`: ubnd, hcc, diem_tiep_nhan, cong_an, thue, khac."""
    return [dict(r) for r in _read("offices.csv")
            if unit_code in (None, r["unit_code"]) and province_code in (None, r["province_code"])
            and office_type in (None, r["office_type"])]
