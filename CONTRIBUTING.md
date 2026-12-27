# Hướng dẫn đóng góp

[English](CONTRIBUTING.en.md)

Ba cách, từ dễ đến khó:

1. **Mở issue**, không cần biết code: [báo sai](../../issues/new?template=bao-sai.yml),
   [thêm cơ quan](../../issues/new?template=them-co-quan.yml),
   [báo nguồn mới](../../issues/new?template=them-nguon.yml).
2. **Sửa trên GitHub:** mở tệp CSV, bấm bút chì (Edit), sửa, rồi **Propose changes → Create pull
   request**. Kiểm tra tự động sẽ chạy; báo lỗi thì bấm **Details** xem dòng nào sai.
3. **Sửa trên máy** (Python 3.12, bản CI dùng; không cần cài thêm gì. Node.js chỉ cần khi sửa trang xem), xem bên dưới.

Muốn bắt đầu từ đâu: [docs/nguon-da-biet.md](docs/nguon-da-biet.md) liệt kê nguồn đã tìm thấy,
chưa chép.

## Quy tắc

1. **Chỉ chép, không đoán.** Nguồn không ghi thì để trống.
2. **Chỉ theo địa giới sau 1/7/2025.** Địa chỉ dạng `<số nhà, đường, thôn/tổ>, <xã/phường/đặc khu>`.
   Không nhận địa chỉ còn quận, huyện, thị xã, thị trấn, thành phố trực thuộc tỉnh, tên xã cũ,
   hay kiểu "Trụ sở xã X (cũ)". Không tự đổi địa chỉ cũ sang mới.
3. **Ưu tiên nguồn nhà nước:** văn bản, trang `.gov.vn`, trang mạng xã hội chính thức của cơ quan,
   báo đăng lại có số hiệu văn bản, hoặc bạn xác nhận trực tiếp. Chưa có các nguồn đó thì dùng tin
   của báo có giấy phép (`news`). Nguồn lệch nhau thì giữ nguồn nhà nước, mới nhất. Không chép bộ
   dữ liệu của bên thứ ba, đoạn trích Google hay Google Maps. Được dùng Google để tìm, nhưng `url`
   phải trỏ tới chính trang bạn chép. Trang tổng hợp luật (thuvienphapluat, luatvietnam...), blog và
   trang công ty không dùng làm nguồn.
4. **Dòng nào cũng có nguồn:** khai một lần trong `data/sources.csv`, mỗi dòng trỏ tới bằng
   `source_id`, kèm `checked_date` là ngày bạn đối chiếu.
5. **Không có thông tin cá nhân:** chỉ số máy cơ quan, đường dây nóng, trực ban.
6. **Mỗi pull request một tỉnh, một nguồn** khi có thể.

## Tệp nào được sửa

| Sửa được | Không sửa tay (sinh tự động hoặc cố định) |
|---|---|
| `data/sources.csv`, `data/offices/*.csv`, `data/units/changes.csv`, `data/raw/` | `data/units/provinces.csv`, `communes.csv`, `data/units/base/`, `docs/lich-su-thay-doi.md`, `boundaries/` |

`dist/` và `COVERAGE.md` do `build.py` sinh, không gõ tay. Sửa trên máy thì chạy `python scripts/build.py`
rồi commit cả hai cùng thay đổi; sửa trên web thì bỏ qua, người duyệt sẽ sinh lại.

## Bạn đang ở địa phương

Người sống hay làm việc ở xã, thôn biết địa chỉ thật hơn mọi văn bản, và nguồn này được nhận
(`kind=field_check`). Hai cách, chọn cách quen hơn:

- **Mở issue** [thêm cơ quan](../../issues/new?template=them-co-quan.yml): chọn "tôi ở địa phương" hoặc "tôi đã
  đến/gọi điện", ghi ngày xác nhận. Người duy trì sẽ nhập giúp.
- **Mở pull request**: sửa `data/offices/<mã>-<tên>.csv`, thêm một dòng vào `data/sources.csv` với
  `kind=field_check`, `url` để trống, `notes` ghi cách biết ("tôi sống tại thôn X, đến ngày ..."), rồi trỏ
  `source_id` của dòng cơ quan vào đó và đặt `checked_date` là ngày xác nhận.

Dù cách nào: địa chỉ phải có số nhà, đường, thôn hoặc tổ theo địa giới sau 1/7/2025; không ghi tên,
số di động của cán bộ. Nếu có văn bản hay trang `.gov.vn` xác nhận cùng thông tin, ghi thêm để người
duyệt đối chiếu.

## Sửa lỗi

Lỗi chính tả, dữ liệu sai rõ ràng, lỗi trong `scripts/`, `tests/`, `site/` hay tài liệu: mở pull
request thẳng, không cần mở issue trước. Mô tả lỗi gặp thế nào, sửa ra sao. Sửa mã thì chạy
`python scripts/check.py --full` và thêm test cho trường hợp lỗi nếu làm được. Không tự sửa file
sinh tự động; sửa nguồn của nó (`changes.csv`, bảng trong `data/raw/`, script) rồi chạy lại.

## Cập nhật thông tin đã có

1. Tìm dòng trong `data/offices/<mã>-<tên>.csv` (theo `office_id`, ví dụ `00004-hcc-1`). Xem `source_id`
   của dòng đó trong `data/sources.csv`.
2. Có nguồn mới hơn hoặc ưu tiên cao hơn: thêm dòng mới cùng `office_id` với nguồn mới, đổi dòng cũ sang
   `verification=stale_suspected` (xem phần Quy ước dữ liệu). Chỉ xác nhận lại đúng: đổi `verification`
   sang `checked` và cập nhật `checked_date`.
3. Nếu dòng cũ nạp từ một bảng trong `data/raw/` (nguồn của dòng có tệp ở đó), sửa cả tệp raw. Script
   import chạy lại sẽ ghi lại các dòng của nguồn đó và đè lên chỗ bạn sửa tay.
4. Địa chỉ cũ hay sai thì không xóa lặng lẽ: đổi sang `stale_suspected`, ghi lý do ở `notes`.
Ranh giới sai thì sửa trên OpenStreetMap rồi tạo lại ([boundaries/README.md](boundaries/README.md)).
Địa giới đổi theo nghị quyết mới thì ghi vào `changes.csv` ([data/units/README.md](data/units/README.md)).

## Sửa trên máy

```bash
git clone https://github.com/<tài-khoản>/vietnam-administrative-database
cd vietnam-administrative-database && git checkout -b them-nghe-an
# sửa data/, rồi:
python scripts/check.py          # nhanh, vài giây: kiểm tra dữ liệu và gói
python scripts/check.py --full   # trước khi gửi PR: thêm test và build.py (khoảng 2 phút)
git add -A && git commit -m "Nghệ An: trung tâm HCC theo Thông báo 513/TB-UBND"
```

**Thêm vài cơ quan:** sửa thẳng `data/offices/<mã>-<tên>.csv`; `python scripts/new_province.py 40 hcc`
tạo tệp mẫu cho một tỉnh.

**Chép cả một danh sách (một văn bản, nhiều xã):**

1. Chép nguyên văn vào `data/raw/<mã>-<tên>/<tệp>.csv`, cột: `stt, ten_don_vi, tru_so_ubnd,
   trung_tam_hcc, cong_an, dien_thoai, ghi_chu`. Cột văn bản không có thì bỏ. Dòng cấp tỉnh ghi
   `ten_don_vi = cấp tỉnh`.
2. Khai nguồn trong `data/sources.csv`.
3. Thêm một dòng vào `TABLES` trong `scripts/importers/office_table.py`, rồi chạy
   `python scripts/importers/office_table.py <mã tỉnh>`. Script tự khớp tên xã với danh mục, bỏ các
   dòng còn địa chỉ cũ và in chúng ra.

## Khai báo nguồn (`data/sources.csv`)

| Cột | Ví dụ |
|---|---|
| `source_id` | `na-513-2025` (chữ thường không dấu, số, gạch ngang) |
| `kind` | `official_document`, `government_page`, `news_reprint`, `news`, `official_social`, `field_check`, `map` |
| `issuer`, `doc_number`, `issued_date` | `UBND tỉnh Nghệ An`, `513/TB-UBND`, `2025-06-27` |
| `title`, `url`, `accessed_date` | Trích yếu, nơi đọc được (https), ngày bạn đọc |
| `notes` | Đã chép phần nào, đối chiếu thế nào |

`field_check` (gọi điện, đến tận nơi): ghi cách xác nhận ở `notes`, để trống `url`.

## Quy ước dữ liệu cơ quan

- `office_id` = `<mã xã hoặc tỉnh>-<loại>-<số>`; nhiều điểm cùng loại trong một xã thì tăng số.
- `thue` chỉ ở cấp tỉnh: Thuế tỉnh là `<mã>-thue-1`, Thuế cơ sở N là `<mã>-thue-<100N + thứ tự địa điểm>`.
  `khac` phải có `name`.
- Cơ quan cấp xã để trống `name` (tên suy ra từ loại và xã); cấp tỉnh ghi tên đầy đủ.
- Nguồn thứ hai cho cơ quan đã có: thêm dòng cùng `office_id`, chỉ điền cột mới; `build.py` gộp
  và giữ nguồn của từng cột.
- Thông tin đổi: có nguồn mới thì thêm dòng mới và đổi dòng cũ sang `verification=stale_suspected`;
  đối chiếu lại thấy đúng thì đổi sang `checked` và cập nhật `checked_date`.

## Cấu trúc mã

| Đường dẫn | Vai trò |
|---|---|
| `scripts/validate.py`, `build.py`, `apply_changes.py`, `build_api.py` | Kiểm tra dữ liệu; dựng `dist/` và `COVERAGE.md`; sinh danh mục hiện hành; dựng API tĩnh |
| `scripts/common.py`, `offices.py`, `vn_text.py` | Hằng số, đọc và gộp dữ liệu cơ quan, chuẩn hóa tiếng Việt |
| `scripts/importers/` | Nạp bảng đã chép vào `data/`; in ra các dòng bị bỏ |
| `scripts/lookup.py`, `serve.py`, `new_province.py` | Tra cứu, xem trang trên máy, tạo tệp mẫu một tỉnh |
| `scripts/api/`, `domains/`, `exporters/`, `reports/`, `validators/`, `audits/` | Tài nguyên API bổ sung, xử lý theo nhóm, đóng gói, báo cáo, kiểm tra thôn, kiểm tra đường dẫn nguồn |
| `site/` | Trang tra cứu tĩnh (không cần bước dựng) |
| `tests/` | `test_*.py` chạy bằng `unittest`; `tests/js/` chạy bằng `node --test`; `check_*.py` chạy tay trên bản dựng |

Giữ tên và vị trí các lệnh ở gốc `scripts/` vì tài liệu và CI gọi trực tiếp. Mã mới đặt trong thư mục con phù hợp.

## Kiểm tra tự động

Mỗi pull request chạy test, `validate.py` (cột, mã, nguồn, địa chỉ 2 cấp, định dạng liên hệ,
mâu thuẫn giữa nguồn), `apply_changes.py`, `build.py` cùng JSON Schema, và `check_package.py`
(`datapackage.json`, `boundaries/`, `CITATION.cff`). Người duyệt xem nguồn có thật, đúng nội
dung và không có thông tin cá nhân.

## Phát hành (người duy trì)

Thêm mục mới vào [CHANGELOG.md](CHANGELOG.md), sửa `version` (`YYYY.MM.DD`) và `date-released` trong `CITATION.cff`, commit lên `main`, rồi chạy
**Actions → Phát hành → Run workflow** với phiên bản đó (hoặc đẩy tag `vYYYY.MM.DD`). Quy trình
kiểm tra lại, đóng gói `.zip` kèm `SHA256SUMS.txt` và tạo bản phát hành; dừng nếu phiên bản không
khớp `CITATION.cff`.
