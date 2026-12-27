# scripts/

Mã Python chỉ dùng thư viện chuẩn (trừ `requirements-export.txt` cho bản xuất Parquet). Chạy từ gốc repo, ví dụ `python scripts/validate.py`.

## Lệnh hay dùng

| Lệnh | Việc |
|---|---|
| `validate.py` | Kiểm tra toàn bộ `data/` (mã, nguồn, địa chỉ sau sáp nhập) |
| `build.py` | Sinh `dist/` và `COVERAGE.md` từ `data/` |
| `build_api.py <thư mục>` | Sinh API JSON tĩnh |
| `build_boundaries.py` | Sinh ranh giới GeoJSON |
| `apply_changes.py` | Áp `data/units/changes.csv` lên danh mục xã, phường |
| `check_package.py` | Kiểm tra `datapackage.json` khớp tệp và schema |
| `lookup.py`, `serve.py`, `export_domain.py` | Tra cứu, xem trang trên máy, xuất một nhóm dữ liệu |
| `new_province.py <mã tỉnh>` | Tạo tệp mẫu cho một tỉnh |

Thứ tự trước khi commit: `validate.py` → `python -m unittest discover -s tests` → `build.py`.
`dist/` được commit có chủ ý: CI so với bản sinh lại (`validate.yml`), và README, trang web, API đọc thẳng `dist/offices.*`.

## Thư viện dùng chung (ở gốc `scripts/`)

`common.py` (đường dẫn, đọc/ghi CSV, nạp danh mục), `offices.py` (quy tắc cơ quan), `vn_text.py` (chuẩn hóa tên, kiểm tra địa chỉ), `province_history.py`.

## Thư mục con

| Thư mục | Nội dung |
|---|---|
| `importers/` | Nạp bảng đã chép vào `data/`: `office_table.py` (bảng theo tỉnh, khai báo trong `TABLES`), `thue.py`, `chan_trang.py`, `units_pdf.py`, `postal.py`, `islands.py` (tải đảo từ OSM). Các script này in ra dòng bị bỏ |
| `validators/`, `reports/`, `audits/` | Quy tắc kiểm tra, báo cáo chất lượng, đối chiếu (`audits/villages.py`, `audits/sources.py`) |
| `exporters/` | Xuất Excel, SQL, Parquet, gói phát hành; `pypackage.py` đóng gói `packages/python/` (thư viện `vietadmindata`) |
| `api/`, `domains/`, `core/` | Danh mục endpoint, gói theo nhóm dữ liệu, tiện ích ngày |

Mỗi script trong `importers/` và `audits/` tự thêm `scripts/` vào `sys.path`, nên chạy được trực tiếp bằng `python scripts/importers/<tên>.py`.
