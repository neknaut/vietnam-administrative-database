"""Sinh data/units/predecessors.csv: xã, phường, đặc khu mới và các đơn vị cũ hợp thành.

Nguồn: 34 Nghị quyết của Ủy ban Thường vụ Quốc hội (số 1654 đến 1687/NQ-UBTVQH15, ngày 16/6/2025)
về sắp xếp đơn vị hành chính cấp xã năm 2025. Bản chép Điều 1 của từng nghị quyết nằm ở
data/raw/00-ca-nuoc/nq-sap-xep-xa-2025/<số>.txt (toàn văn đọc trên xaydungchinhsach.chinhphu.vn).

    python scripts/importers/predecessors.py

Mỗi khoản của Điều 1 có dạng "Sắp xếp toàn bộ diện tích tự nhiên, quy mô dân số của <danh sách>,
một phần ... của <danh sách>, phần còn lại của <danh sách> thành xã mới có tên gọi là xã X". Mỗi đơn vị
cũ thành một dòng, cột share ghi phần của đơn vị cũ nhập vào đơn vị mới:
whole (toàn bộ), part (một phần), remainder (phần còn lại sau các khoản trước), unchanged (không sắp xếp), renamed (chỉ đổi tên).
Tên đơn vị mới được khớp với data/units/communes.csv trong cùng tỉnh; khớp không được thì dừng, không đoán.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common import ROOT, UNITS_CSV, PROVINCES_CSV, PREDECESSORS_CSV, PREDECESSOR_FIELDS, read_csv, write_csv
from vn_text import nfc, norm_name


def squash(name):
    """Khoá so khớp bỏ dấu cách và dấu nháy: bản đăng có chỗ tách chữ ("Đại Xuyê n")."""
    return re.sub(r"[\s'’‘`]+", "", norm_name(name))

RAW_DIR = ROOT / "data" / "raw" / "00-ca-nuoc" / "nq-sap-xep-xa-2025"
TYPES = ("đặc khu", "thị trấn", "thị xã", "thành phố", "phường", "huyện", "quận", "xã")
TYPE_RE = re.compile(r"^(?:các\s*)?(" + "|".join(TYPES) + r")\s*(.+)$", re.I)
SHARE_RE = re.compile(  # "toàn bộ diện tích tự nhiên, quy mô dân số của", "phần còn lại của"... (văn bản có chỗ viết tắt, thiếu dấu cách)
    r"(toàn bộ|bộ|một phần|phần còn lại|phần(?=\s+quy mô dân số còn lại))\s*(?:diện tích(?:\s+tự nhiên)?)?\s*(?:,|và)?\s*"
    r"(?:quy mô dân(?:\s+số)?)?\s*(?:còn\s+lại)?\s*(?:của(?:\s+của)?)?\s*")
SHARE_OF = {"toàn bộ": "whole", "bộ": "whole", "một phần": "part", "phần còn lại": "remainder", "phần": "remainder"}
AFTER_RE = re.compile(r"\s*sau\s+khi\s+(?:thực\s+hiện\s+)?sắp\s+xếp\s+theo\s+quy\s+định\s+tại\s*(?:các\s+)?khoản\s*\d+(?:\s*(?:,|và)\s*(?:khoản\s*)?\d+)*(?:\s*(?:của\s+)?Điều\s*này)?", re.I)
TARGET_RE = re.compile(r"thành\s*(xã|phường|đặc khu)\b")
NEW_PREFIX_RE = re.compile(r"^\s*(?:mới\s+)?(?:có\s+tên\s+gọi\s+là\s*)?(?:(?:xã|phường|đặc khu)\s*)?", re.I)
RENAME_RE = re.compile(r"^\d+\s*\.\s*Đổi\s+tên\s+(xã|phường|thị trấn)\s+(.+?)\s+thành\s+(xã|phường|đặc khu)\s+(.+?)\s*\.?\s*$")
GLUE_FIXES = (  # bản đăng thiếu dấu cách giữa từ nối và tên: "Sìn Hồvà các xã", "vàcácxã", "xãNậm Manh"
    (re.compile(r"(?<=[a-zà-ỹ\)])và(?=\s|các|xã|phường|thị trấn|[A-ZĐ])"), " và"),
    (re.compile(r"\bvà(?=(?:các|xã|phường|thị trấn|huyện|phần|một phần|toàn bộ|[A-ZĐ]))"), "và "),
    (re.compile(r"\bcác(?=(?:xã|phường|thị trấn))"), "các "),
    (re.compile(r"\b(xã|phường|thị trấn|huyện)(?=[A-ZĐ])"), r"\1 "),
    (re.compile(r"\bx\s+ã\b"), "xã"),
)
UNCHANGED_RE = re.compile(r"không\s+thực\s+hiện\s+sắp\s+xếp(?:\s+là)?\s+(.+?)\.?\s*$")
TOTAL_RE = re.compile(r"Sau khi sắp xếp, .*? có (\d+) đơn vị hành chính cấp xã")


def parse_names(text):
    """Danh sách "các phường A, B và xã C (huyện D)" -> [(loại, tên, huyện)]."""
    text = re.sub(r"(?:\s+và)?\s*$", "", AFTER_RE.sub("", text))
    notes = []

    def keep(m):
        notes.append(m.group(1).strip())
        return f"\u27e6{len(notes) - 1}\u27e7"

    text = re.sub(r"\(([^)]*)\)", keep, text)  # chữ trong ngoặc có thể chứa dấu phẩy
    text = re.sub(r"(?<=\S)(?<!các)(?<!và)(?<!,)(?<!xã)(?<!phường)(?<!trấn)\s+(?=(?:xã|phường|thị trấn)\s+[A-ZĐ0-9])", ", ", text)  # thiếu dấu phẩy giữa hai đơn vị
    out, cur = [], None
    for tok in re.split(r",|\s+và\s+", text):
        tok = tok.strip(" .")
        if not tok:
            continue
        district = ""
        m = re.search(r"\s*\u27e6(\d+)\u27e7", tok)
        if m:
            district = notes[int(m.group(1))]
            tok = (tok[:m.start()] + tok[m.end():]).strip()
        m = re.search(r"\s+thuộc\s+((?:huyện|thành phố|thị xã|quận)\s+.+)$", tok)
        if m:
            district = m.group(1).strip()
            tok = tok[:m.start()].strip()
        m = TYPE_RE.match(tok)
        while m:  # có chỗ ghi lặp loại: "xã xã Đông Hưng"
            cur, tok = m.group(1).lower(), m.group(2).strip()
            m = TYPE_RE.match(tok) if re.match(r"(?:xã|phường|thị trấn)\s+\S", tok) else None
        # Chỗ duy nhất không ghi loại: "toàn bộ diện tích tự nhiên của Trường bắn TB1" (Nghị quyết 1658)
        out.append((cur or "khu vực", tok, district))
    return out


def parse_item(text):
    """Một khoản -> (loại, tên đơn vị mới, [(loại, tên, huyện, share)]) hoặc None nếu không phải khoản sắp xếp."""
    for pattern, repl in GLUE_FIXES:
        text = pattern.sub(repl, text)
    rename = RENAME_RE.match(text)
    if rename:
        return rename.group(3), NEW_PREFIX_RE.sub("", rename.group(4)).strip(" ."), [(rename.group(1).lower(), rename.group(2).strip(), "", "renamed")]
    found = list(TARGET_RE.finditer(text))
    if not found:
        return None
    m = found[-1]
    new_type, new_name = m.group(1), NEW_PREFIX_RE.sub("", text[m.end():]).strip(" .")
    head = text[:m.start()]
    head = re.sub(r"^\d+\s*\.\s*(?:Sắp\s*xếp|Nhập)\s*", "", head)
    parts = SHARE_RE.split(head)
    rows = []
    for k in range(1, len(parts) - 1, 2):
        share = SHARE_OF[parts[k]]
        for typ, name, district in parse_names(parts[k + 1]):
            rows.append((typ, name, district, share))
    if not rows:
        raise ValueError(f"Khoản không có đơn vị cũ: {text[:120]!r}")
    return new_type, new_name, rows


def province_of(header, provinces):
    m = re.search(r"cấp xã của (?:tỉnh|thành phố)\s+(.+?)\s*$", header, re.I)
    key = norm_name(m.group(1))
    found = [p for p in provinces if norm_name(p["province_name"]) == key]
    if len(found) != 1:
        raise ValueError(f"Không khớp tỉnh: {header!r}")
    return found[0]["province_code"]


def build():
    """Đọc 34 bản chép, trả về (các dòng, các vấn đề cần xem)."""
    provinces = read_csv(PROVINCES_CSV)
    units = read_csv(UNITS_CSV)
    by_name = {(u["province_code"], squash(u["unit_name"])): u["unit_code"] for u in units}
    per_prov = {}
    for u in units:
        per_prov.setdefault(u["province_code"], []).append(u["unit_code"])
    rows, problems = [], []
    for path in sorted(RAW_DIR.glob("*.txt")):
        number = path.stem
        source_id = f"nq-{number}-2025-ubtvqh15"
        lines = nfc(path.read_text(encoding="utf-8")).splitlines()
        prov = province_of(lines[0], provinces)
        covered, total = set(), None
        for line in lines[1:]:
            line = line.strip()
            m = TOTAL_RE.search(line)
            if m:
                total = int(m.group(1))
                u = UNCHANGED_RE.search(line)
                if u:
                    for typ, name, district in parse_names(u.group(1)):
                        code = by_name.get((prov, squash(name)))
                        if not code:
                            problems.append(f"{number}: không thấy {name} (không sắp xếp)")
                            continue
                        covered.add(code)
                        rows.append(dict(unit_code=code, predecessor_name=name, predecessor_type=typ.capitalize(),
                                         predecessor_district="", share="unchanged", source_id=source_id))
                continue
            if not re.match(r"^\d+\s*\.\s*(?:Sắp\s*xếp|Nhập|Đổi\s+tên)", line):
                continue
            try:
                item = parse_item(line)
            except ValueError as e:
                problems.append(f"{number}: {e}")
                continue
            if item is None:
                problems.append(f"{number}: khoản không đọc được: {line[:100]}")
                continue
            new_type, new_name, olds = item
            code = by_name.get((prov, squash(new_name)))
            if not code:
                problems.append(f"{number}: đơn vị mới không có trong danh mục: {new_name}")
                continue
            covered.add(code)
            for typ, name, district, share in olds:
                rows.append(dict(unit_code=code, predecessor_name=name, predecessor_type=typ.capitalize(),
                                 predecessor_district=district, share=share, source_id=source_id))
        missing = set(per_prov[prov]) - covered
        if missing:
            problems.append(f"{number}: {len(missing)} đơn vị trong danh mục chưa có dòng nào: " + ", ".join(sorted(u["unit_name"] for u in units if u["unit_code"] in missing)))
        if total is not None and total != len(covered):
            problems.append(f"{number}: nghị quyết ghi {total} đơn vị, đọc được {len(covered)}")
    rows.sort(key=lambda r: (r["unit_code"], r["share"] != "whole", r["predecessor_name"]))
    return rows, problems


def main():
    rows, problems = build()
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    write_csv(PREDECESSORS_CSV, rows, PREDECESSOR_FIELDS)
    print(f"{len(rows)} dòng, {len({r['unit_code'] for r in rows})} đơn vị mới")


if __name__ == "__main__":
    main()
