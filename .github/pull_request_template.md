## Thay đổi

- Tỉnh/thành phố:
- Loại: cơ quan (ubnd / hcc / diem_tiep_nhan / cong_an / thue / khac) · cập nhật dòng đã có · nguồn mới · thay đổi địa giới
- Nguồn (số hiệu văn bản + đường dẫn, hoặc cách xác nhận trực tiếp):
- Ngày bạn đối chiếu nguồn:
- Cách bạn biết: văn bản / trang `.gov.vn` / tôi ở địa phương / tôi đã đến hoặc gọi điện
- Thêm mới hay cập nhật dòng đã có (nêu `office_id`):

## Tự kiểm tra

- [ ] Chép đúng như nguồn, không đoán giá trị còn thiếu
- [ ] Nguồn đã khai báo trong `data/sources.csv`; mỗi dòng có `source_id` và `checked_date`
- [ ] Địa chỉ theo địa chính 2 cấp (không còn quận, huyện, thị xã, thị trấn)
- [ ] Không có tên hay số điện thoại riêng của cán bộ
- [ ] Không sửa tay file sinh tự động (`data/units/provinces.csv`, `communes.csv`); `dist/` và `COVERAGE.md` chỉ do `build.py` sinh
- [ ] Sửa trên máy: đã chạy `python scripts/check.py --full` và commit `dist/`, `COVERAGE.md` nếu đổi. Sửa trên web: bỏ qua
