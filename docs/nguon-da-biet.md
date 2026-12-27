# Nguồn đã biết, chưa chép

Đầu mối cho người đóng góp. Chép xong một nguồn thì khai trong `data/sources.csv` và xoá dòng ở đây.
Chỉ nhận địa chỉ theo địa giới sau 1/7/2025 (xem [CONTRIBUTING.md](../CONTRIBUTING.md#quy-tắc)).

## Độ phủ còn thiếu (rà 26/12/2026 UTC)

Chưa đủ. Trên 3.321 xã, phường, đặc khu: UBND 2.338, Trung tâm Phục vụ hành chính công (TTPVHCC) 2.191, công an xã 1.963. Số liệu từng tỉnh ở [COVERAGE.md](../COVERAGE.md). Các ô thiếu nhiều nhất và lý do chưa nạp:

| Loại | Tỉnh thiếu nhiều | Lý do chính |
|---|---|---|
| UBND | TP Hồ Chí Minh (109), Nghệ An (42), Phú Thọ (95), Thanh Hóa (83), Tuyên Quang (79), Lâm Đồng (63), Hải Phòng (62), Quảng Ngãi (60) | Danh sách báo chỉ tả tòa nhà cũ hoặc là ảnh; trang xã chỉ ghi tên xã, hoặc không mở được |
| TTPVHCC | TP Hồ Chí Minh (102), Đắk Lắk (99), Bắc Ninh (98), Ninh Bình (128), Hưng Yên (103), Hà Tĩnh (69), Cao Bằng (55), Điện Biên (45), An Giang (81), Gia Lai (76), Quảng Trị (62) | HCM: Phụ lục II Thông báo 243 chỉ có trên `svhtt` (không mở được từ máy làm việc). Quảng Trị: văn bản chính thức chỉ ghi "Trụ sở UBND xã X" cho phần lớn xã. Các tỉnh khác chưa thấy danh sách toàn tỉnh trên trang nhà nước |
| Công an xã | Gia Lai (134), Lâm Đồng (123), Phú Thọ (128), Quảng Trị (78), Quảng Ngãi (96), Đà Nẵng (94), Lào Cai (98), Thái Nguyên (91), Cao Bằng (55), Điện Biên (44), An Giang (85) | Chỉ thấy trang công ty luật, trang tổng hợp (không dùng); danh sách điểm căn cước không nói là trụ sở Công an |

Ba điểm có thể mở khóa nhanh nhất: (1) bản PDF Phụ lục II Thông báo 243/TB-UBND từ mạng Việt Nam (khoảng 100 TTPVHCC HCM); (2) danh sách TTPVHCC xã của Bắc Ninh, Hưng Yên, Ninh Bình, Hà Tĩnh nếu trang tỉnh mở lại; (3) văn bản trụ sở Công an cấp xã do Công an tỉnh ký.

## Tọa độ và giờ làm việc (rà 27/12/2026 UTC)

Chưa nạp được dòng nào. Cột `latitude`, `longitude` còn trống; `working_hours` chỉ có 3 dòng.

| Thông tin | Nguồn đã thấy | Vì sao chưa nạp |
|---|---|---|
| Tọa độ | Cổng dữ liệu mở Sơn La, bộ "Dữ liệu xã phường" (`data.sonla.gov.vn/iframe/detail_data/du-lieu-xa-phuong`), 75 bản ghi có vĩ độ, kinh độ | Ghi tọa độ đại diện của xã, chưa chắc là trụ sở UBND; trang trả lỗi 500 ngày 27/12/2026 |
| Tọa độ | Cổng dữ liệu mở Thanh Hóa (`opendata.thanhhoa.gov.vn`), mục từng xã (ví dụ UBND xã Ngọc Trạo) | Tọa độ của điểm Trung tâm Phục vụ hành chính công, không phải trụ sở UBND; chưa rà đủ 166 xã. Có thể nạp riêng cho `hcc` nếu rà đủ |
| Tọa độ | Google Maps, OpenStreetMap | Không dùng theo quy tắc nguồn của repo |
| Giờ làm việc | Thông báo làm việc sáng thứ Bảy của từng Trung tâm: Thuận Lợi (Đồng Nai), Hòa Xuân (Đà Nẵng), Bình Gia, Quý Hòa, Tam Thanh, Lương Văn Tri (Lạng Sơn), Nghi Dương (Hải Phòng) | Thông báo lẻ năm 2025, chưa có danh sách theo tỉnh; có thể đã đổi, nên cần đối chiếu từng trang xã |

## Đầu mối cụ thể

| Tỉnh | Văn bản | Nội dung | Ghi chú |
|---|---|---|---|
| Cả nước | Nghị quyết điều chỉnh địa giới sau 1/7/2025 chưa có trong `data/units/changes.csv` | Thay đổi tỉnh, xã | Đã ghi 4 nghị quyết năm 2026 |
| Hà Nội | Thông báo 729/TB-UBND ngày 25/6/2025 | Trụ sở UBND 126 xã, phường | Còn thiếu STT 86–126 |
| Hà Tĩnh | Thông báo 354/TB-UBND năm 2025, phụ lục | Trụ sở Đảng ủy, UBND 69 xã, phường | Cổng hatinh.gov.vn báo "tạm thời gián đoạn" (12/2026); chỉ thấy bản chép trên trang luật, không dùng được |
| Cao Bằng | Công văn 1826/UBND-KT ngày 20/6/2025 (Báo Cao Bằng đưa tin) | Trụ sở làm việc các xã, phường mới | Cần xem địa chỉ có theo địa giới mới không |
| Tuyên Quang | Văn bản của tỉnh về các xã thuộc tỉnh Hà Giang cũ | Trung tâm phục vụ hành chính công | Thông báo 78/TB-UBND chỉ có 51 xã của Tuyên Quang cũ. Đã có Thông báo 08/TB-UBND (10/7/2025) thay thế, đủ 124 xã, phường (xem dòng Tuyên Quang TTPVHCC xã) |
| Cả nước | Cổng TTĐT Chính phủ, trang Thông tin tỉnh thành (`chinhphu.vn/thong-tin-tinh-thanh?city=<mã>`) | Trụ sở UBND tỉnh | Đã chép 30/34 tỉnh; Đồng Nai chép từ Công văn 1262/UBND-TH ngày 21/5/2026. Chưa đạt: Hà Nội ("Hoàn Kiếm", không ghi phường), Cao Bằng (còn "phường Đề Thám, thành phố Cao Bằng"), Quảng Ninh ("Phường Hồng Hà, Thành phố Hạ Long"). Rà 25/12/2026: Kế hoạch 287/KH-UBND (10/2025) của Hà Nội được trích là ghi "số 12 Lê Lai, phường Hoàn Kiếm" nhưng tệp trên `datafiles.hanoi.gov.vn` lỗi 503; Cao Bằng "Số 011 Hoàng Đình Giong" chỉ thấy trên trang công ty luật; cổng `caobang.gov.vn` chặn, `hanoi.gov.vn`, `quangninh.gov.vn` lỗi 503 |
| Nhiều tỉnh | Trang `congan.<tỉnh>.gov.vn` | Trụ sở Công an tỉnh | Chưa có: Hà Nội, Huế, Đà Nẵng, Đồng Tháp (chân trang không ghi hoặc trang lỗi); Gia Lai đã chép 25/12/2026; Phú Thọ (chỉ có địa chỉ Phòng Tham mưu); Nghệ An, Quảng Trị (không ghi phường); Khánh Hòa đã chép từ thông báo đấu giá trên cổng Công an tỉnh; TP Hồ Chí Minh (còn ghi quận) |
| Nhiều tỉnh | Trang thông tin điện tử của từng xã (`<xã>.<tỉnh>.gov.vn`) | Trụ sở UBND xã | Đã chép 1.707 xã có địa chỉ đủ chi tiết, từ chân trang hoặc trang giới thiệu, liên hệ; bỏ các trang chỉ ghi tên xã (Quảng Ninh qua `quangninh.gov.vn/donvi/<xã>`). Còn ít hoặc chưa có: Thái Nguyên 0/92 (trang xã không ghi trụ sở), Quảng Ninh 33/54, TP Hồ Chí Minh 10/168 (trang phường có ở `<xã>.hochiminhcity.gov.vn` hoặc `phuong<xã>.gov.vn`, phần lớn chưa truy cập được); An Giang 68/102 (25 trang chỉ ghi tên xã hoặc để "..."), Gia Lai 16/135, Phú Thọ 18/148, Điện Biên 10/45 (trang xã chỉ ghi tên xã hoặc địa giới cũ); Tuyên Quang 44/124 |
| Ninh Bình, Nghệ An, Gia Lai, Hải Phòng, Phú Thọ và các tỉnh còn trống | Thông báo địa chỉ trụ sở Công an cấp xã | Trụ sở Công an xã | Báo có tin Công an Ninh Bình công bố 129 trụ sở nhưng cổng `congan.ninhbinh.gov.vn` không đăng danh sách; các tỉnh khác chưa thấy văn bản trên trang nhà nước. Danh sách trên trang công ty luật, trang tổng hợp không dùng |
| Hà Tĩnh | Quyết định 1923/QĐ-UBND ngày 29/7/2026 | Tên thôn, tổ dân phố | Đã đối chiếu 41 tên còn lại tại Xuân Lộc, Việt Xuyên, Sông Trí. STT 167 ghi thôn Đồng Bình. Tiếp tục tìm nghị quyết gốc về các thôn cũ hợp thành. |
| Lào Cai | Danh sách đầy đủ 1.609 thôn, tổ dân phố (1.377 thôn, 232 tổ dân phố) sau sắp xếp; QĐ 3453/QĐ-UBND ngày 24/9/2026 (1.408 thôn vùng DTTS và miền núi) | Tên thôn còn thiếu | Bảng tổng hợp có 1.572 dòng (233 tổ dân phố, 1.339 thôn, bản): thiếu khoảng 38 thôn ở các xã, chưa biết xã nào. Bảng lấy từ danh sách thôn vùng DTTS (QĐ 871/QĐ-BDTTG), có thể sót thôn không thuộc vùng này. Chưa tìm thấy phụ lục trên laocai.gov.vn (tìm 23/12/2026) |
| Phú Thọ | Công báo Phú Thọ (`congbao.phutho.gov.vn`, văn bản bảng tổng hợp ghi); Phương án 228/PA-UBND ngày 10/6/2026 | Tên thôn còn thiếu | Bảng tổng hợp có 3.052 dòng; con số chốt là 3.071 (báo Nhân Dân 21/12/2026, kỳ họp HĐND tỉnh cuối năm; trước đó 3.082 theo phương án 10/6/2026, 3.070 theo sơ kết tháng 8/2026): thiếu 19, chưa biết xã nào. Trang công báo không kết nối được từ máy chạy (23/12/2026) |
| Cả nước | Nghị quyết HĐND xã, quyết định UBND tỉnh và phụ lục sau sắp xếp | Tên thôn, tổ dân phố | Còn 29.780 dòng tạm ở 31 tỉnh, thành. Xem [kết quả ngày 24/12](doi-chieu-thon-2026-12-24.md) và [bảng đối chiếu](../data/villages/audit.csv). Ghi chú các nguồn `gs-thon-*` phản ánh lần nhập ban đầu, không phải số còn chờ. Ở Lai Châu còn 5 tên khác phụ lục. Rà Ia Mơ và tiếp tục tìm nguồn Hà Nội theo từng xã do liên kết của bảng ban đầu dẫn tới Cao Bằng. |
| Vĩnh Long | [Phụ lục Quyết định 4834/QĐ-UBND](https://cdn.thuvienphapluat.vn/uploads/laodongtienluong/20230301/NPKP/03082026/PL-QD-4834.pdf) và văn bản tổng kết sắp xếp | Tổng ấp, khóm, khu phố trước và sau sắp xếp | Đã đếm 1.496 dòng tại 124 xã, phường, còn 3 tên tạm. Cần nguồn tổng kết cấp tỉnh để ghi tổng trước và sau cùng trạng thái hoàn thành. |
| Thuế (nhiều tỉnh) | Trang "Địa chỉ cơ quan Thuế" trên `<tỉnh>.gdt.gov.vn` | Thuế cơ sở | 171/350 chưa có: trang còn ghi Chi cục Thuế (tổ chức cũ), địa chỉ cũ hoặc để trống. Lạng Sơn để trống cả Thuế tỉnh |

## Nguồn còn đọc qua bản đăng lại (rà 27/12/2026 UTC)

Quy tắc không dùng trang tổng hợp luật. Năm nguồn đã chuyển sang trang `.gov.vn` (`nq-36-2026-qh16`, `nq-39-2026-qh16`, `nq-237-2026`, `bnv-10996-2025`, `hn-729-2025`). Còn lại:

| Nguồn | Đang dùng | Việc cần làm |
|---|---|---|
| `vl-4834-2026` (Quyết định 4834/QĐ-UBND ngày 3/8/2026 của UBND tỉnh Vĩnh Long, phụ lục số Tổ bảo vệ an ninh, trật tự; 1.493 dòng tên thôn) | PDF trên `cdn.thuvienphapluat.vn` | Chưa thấy bản trên `qppl.vinhlong.gov.vn` hay `congbao.vinhlong.gov.vn`; thay khi tìm được |
| `hn-729-2025` (Thông báo 729/TB-UBND của UBND TP Hà Nội) | Trang văn bản `vanban.hanoi.gov.vn`; bảng phụ lục chép từ bản đăng lại | Trang gốc nạp phụ lục bằng script, cần mở trong trình duyệt để đối chiếu 85 dòng |

Nguồn đã xem nhưng không dùng được, kèm lý do: [nguon-da-xem.md](nguon-da-xem.md).
