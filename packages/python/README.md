# vietadmindata

Tra cứu đơn vị hành chính Việt Nam sau sáp nhập 1/7/2025 (34 tỉnh, 3.321 xã, phường, đặc khu) từ CSV đóng gói sẵn. Chỉ dùng thư viện chuẩn, không cần mạng.

```python
import vietadmindata as v

v.find_province("Hà Nội")                    # tỉnh theo tên hoặc mã
v.find_commune("Ba Đình", province="Hà Nội") # xã, phường theo tên hoặc mã 5 chữ số
v.old_to_new("Hàng Bạc")                     # tên cũ -> đơn vị mới (Phường Hoàn Kiếm), kèm share
v.offices(unit_code="00004", office_type="hcc")   # cơ quan của một xã
```

Mã `province_code`, `unit_code` là chuỗi, giữ số 0 đầu. `old_to_new` dùng 34 Nghị quyết UBTVQH15 ngày 16/6/2025; `share` là `whole` (toàn bộ), `part` (một phần), `remainder` (phần còn lại), `unchanged` hoặc `renamed`.

Dữ liệu từng dòng có nguồn, giấy phép CC BY 4.0 (xem `DATA-LICENSE.md`); mã giấy phép MIT. Kho dữ liệu: https://github.com/neknaut/vietnam-administrative-database

## Đóng gói từ kho dữ liệu

```bash
python scripts/build.py                      # sinh dist/offices.csv
python scripts/exporters/pypackage.py        # chép CSV vào gói, đồng bộ phiên bản với CITATION.cff
cd packages/python && pip install build && python -m build
```

Gói chưa đăng lên PyPI; người duy trì cần tài khoản PyPI để đăng.
