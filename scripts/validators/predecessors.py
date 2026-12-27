"""Kiểm tra data/units/predecessors.csv: đơn vị cũ hợp thành từng xã, phường, đặc khu."""
from common import PREDECESSORS_CSV, PREDECESSOR_FIELDS, PREDECESSOR_SHARES, read_csv


def check_predecessors(units, srcs, errors):
    """Mỗi dòng: mã xã có trong danh mục, đủ tên và loại đơn vị cũ, share hợp lệ, nguồn đã khai báo.
    Mọi xã trong danh mục phải có ít nhất một dòng; mỗi dòng không trùng."""
    if not PREDECESSORS_CSV.exists():
        return
    rows = read_csv(PREDECESSORS_CSV)
    if rows and list(rows[0]) != PREDECESSOR_FIELDS:
        errors.append(f"predecessors.csv: tiêu đề cột phải là {','.join(PREDECESSOR_FIELDS)}")
        return
    seen, covered = set(), set()
    for i, r in enumerate(rows, start=2):
        where = f"predecessors.csv dòng {i} [{r['unit_code']}]"
        if r["unit_code"] not in units:
            errors.append(f"{where}: không có mã này trong danh mục"); continue
        covered.add(r["unit_code"])
        for f in ("predecessor_name", "predecessor_type"):
            if not r[f].strip():
                errors.append(f"{where}: thiếu {f}")
        if r["share"] not in PREDECESSOR_SHARES:
            errors.append(f"{where}: share '{r['share']}' không hợp lệ")
        if r["source_id"] not in srcs:
            errors.append(f"{where}: source_id '{r['source_id']}' chưa khai báo trong data/sources.csv")
        key = tuple(r[f] for f in PREDECESSOR_FIELDS)
        if key in seen:
            errors.append(f"{where}: trùng dòng")
        seen.add(key)
    if rows:
        missing = sorted(set(units) - covered)
        if missing:
            errors.append(f"predecessors.csv: {len(missing)} xã chưa có dòng nào, ví dụ {', '.join(missing[:5])}")
