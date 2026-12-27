# Nhật ký phát hành

Mỗi bản phát hành ghi phiên bản `YYYY.MM.DD` khớp `CITATION.cff` và tag `vYYYY.MM.DD` trên
[Releases](https://github.com/neknaut/vietnam-administrative-database/releases). Thay đổi địa giới từng
nghị quyết: [docs/lich-su-thay-doi.md](docs/lich-su-thay-doi.md). Chi tiết từng thay đổi: lịch sử commit.

## 2026.12.27

**Dữ liệu**
- Thêm `data/units/predecessors.csv`: xã, phường, thị trấn cũ hợp thành từng xã, phường, đặc khu mới
  (10.568 dòng, đủ 3.321 đơn vị), từ 34 Nghị quyết UBTVQH15 ngày 16/6/2025. Tra bằng
  `python scripts/lookup.py "Hàng Bạc" --cu`.
- Cơ quan: 6.859 dòng ở 34 tỉnh. Nạp thêm trụ sở UBND, Trung tâm Phục vụ hành chính công và công an xã
  của nhiều tỉnh, thành phố (Gia Lai, Lào Cai, Tuyên Quang, Khánh Hòa, An Giang, Ninh Bình, Quảng Ninh,
  Hải Phòng, Cần Thơ, TP Hồ Chí Minh...) và 43 Thuế cơ sở. Độ phủ còn thiếu:
  [docs/nguon-da-biet.md](docs/nguon-da-biet.md).
- Năm nguồn từng đọc qua trang tổng hợp luật nay trỏ về trang `.gov.vn`.

**Công cụ và tài liệu**
- Gom script nạp vào `scripts/importers/`; thêm `scripts/check.py`, `scripts/README.md`.
- Hướng dẫn đóng góp: người ở địa phương, cập nhật dòng có sẵn, sửa lỗi; mẫu issue và PR hỏi cách biết
  thông tin. Console Windows in được tiếng Việt.
- Thêm `.gitattributes` (LF).
- Bản phát hành này đính kèm tám gói tải sẵn (Excel, SQLite, PostgreSQL, MySQL, SQL Server, MongoDB,
  Parquet, PostGIS).

## 2026.12.23

Bản đầu tiên: danh mục 34 tỉnh, 3.321 xã, mã bưu chính, tên thôn, cơ quan nhà nước, ranh giới, API tĩnh.
