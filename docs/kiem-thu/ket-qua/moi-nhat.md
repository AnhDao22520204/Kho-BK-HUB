# Kết quả test staging BK HUB · 14/12/2026 16:01

- Bản build staging: `index-DCCK2sfE.js`
- Chế độ: chỉ xem + có ghi dữ liệu TEST-AUTO
- Thời gian chạy: 595 giây
- Tổng: **56** trường hợp · Đạt **36** · Không đạt **15** · Cần xem **5**

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## So với lần chạy trước

- Lỗi mới: ST-12a / khang, ST-06b / khang
- Đã được sửa: không có

## Admin

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| AD-80 | Số liệu | Tổng quan "Trong kho" khớp Tồn kho "Đang trong kho" | ❌ Không đạt | Tổng quan = 8; Tồn kho = 7 |
| AD-81 | Số liệu | Tổng quan "Đang ở studio" khớp Tồn kho "… ở studio" | ✅ Đạt | Tổng quan = 2; Tồn kho = 2 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 7 + 18 − 18 − 0 = 7; trang ghi Tồn cuối 7 |
| LS-01 | Số liệu | Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39) | ✅ Đạt | 10 dòng mới; thiếu: không |
| ST-06 | Số liệu | Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1" | ⚠️ Cần xem | Không có dòng luân chuyển: chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới |
| LS-02 | Số liệu | Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40) | ✅ Đạt | studio-checkouts: 9 dòng, loans: 5 dòng, shipments: 10 dòng |
| LS-03 | Số liệu | Nhật ký thao tác ghi giá trị cũ → mới khi sửa (FR-40) | ❌ Không đạt | Dòng "update" chỉ ghi tên chức năng và mã, không có giá trị cũ → mới |
| LS-04 | Số liệu | Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40) | ✅ Đạt | Lịch sử chỉnh sửa Admin 16:01 14 thg 12 Mã vận đơn TEST-AUTO-1412-1540 → TEST-AUTO-1412-1601 Admin 15:40 14 thg 12 Mã vận đơn TEST-AUTO-1412-1527 → TEST-AUTO-14 |

## Quản kho (phung)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| QK-03 | Quyền | Quản kho không vào được Cấu hình, Nhân sự, Nhập file, Lý do xuất kho | ❌ Không đạt | Vẫn vào được: /panel/import |
| QK-08 | Số liệu | Tổng quan "Trong kho" khớp Tồn kho "Đang trong kho" | ❌ Không đạt | Tổng quan = 8; Tồn kho = 7 |
| QK-09 | Số liệu | Tổng quan "Đang ở studio" khớp Tồn kho "… ở studio" | ✅ Đạt | Tổng quan = 2; Tồn kho = 2 |
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 7 + 18 − 18 − 0 = 7; trang ghi Tồn cuối 7 |

## PIC chính (lucky)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PC-05 | Quyền | PIC chính không vào được Cấu hình, Nhân sự | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team |
| PC-06 | Quyền | PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận) | ❌ Không đạt | Vẫn vào được: /head |
| PC-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ❌ Không đạt | Thấy 20 dòng, trong đó 18 dòng thuộc kho khác |
| PC-02 | Quyền | Trang Tồn kho (/staff/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PC-56 | Số liệu | Tổng quan "Thẻ RFID đã gán" khớp trang Đơn vị "… thẻ đã gán" | ❌ Không đạt | Tổng quan = 3; Đơn vị = 2 |
| PC-57 | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Đã xuất, chưa về = 0; Trong các lượt xuất = 1 |
| PC-58 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 4 + 14 − 15 − 0 = 3; trang ghi Tồn cuối 3 |

## PIC phụ (khang)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PP-02 | Quyền | PIC phụ không vào được trang Quản kho | ✅ Đạt | Bị chặn đúng ở: /head |
| PP-03 | Quyền | PIC phụ không vào được Cấu hình, Nhân sự, Nhập file | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import |
| PP-07 | Quyền | PIC phụ không tạo được sản phẩm | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new |
| PP-06 | Quyền | PIC phụ không mở được "Nhân viên của tôi" / không có nút Thêm | ❌ Không đạt | Vào được và có nút Thêm |
| PP-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ❌ Không đạt | Thấy 20 dòng, trong đó 18 dòng thuộc kho khác |
| PP-05 | Quyền | Trang Tồn kho (/panel/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PP-24a | Số liệu | Tổng quan "Thẻ RFID đã gán" khớp trang Đơn vị "… thẻ đã gán" | ❌ Không đạt | Tổng quan = 3; Đơn vị = 2 |
| PP-24b | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Đã xuất, chưa về = 0; Trong các lượt xuất = 1 |
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 4 + 14 − 15 − 0 = 3; trang ghi Tồn cuối 3 |
| PP-16a | Đúng | Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 3 → 2; Đã xuất chưa về 0 → 1 |
| PP-16b | Đúng | Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 3, chưa về 0; sau khi mang về: 3, 0 |
| ST-01 | Đúng | Mang 2 món ra Stu 3: cả 2 dòng Đang ở studio, vị trí Stu 3 | ✅ Đạt | 2/2 dòng ở Stu 3; trong kho 3 → 1 |
| ST-02 | Đúng | Chuyển B Stu 3 → Stu 1; A vẫn ở Stu 3 | ✅ Đạt | B: Stu 1; A: Stu 3 |
| ST-03 | Số liệu | Chuyển studio không đổi tồn kho | ✅ Đạt | Trong kho 1 → 1 |
| ST-04 | Số liệu | Ô lọc Vị trí studio đếm đúng: Stu 1 = 1, Stu 3 = 1 món TEST-AUTO trở lên | ✅ Đạt | Stu 1 1 món, Stu 2 0 món, Stu 3 1 món |
| ST-10 | Quyền | Quản kho (Phụng) thấy ngay B ở Stu 1 | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 |
| ST-05 | Đúng | Chuyển tiếp B Stu 1 → Stu 2 và đổi hạn mang về sang ngày mai | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Dove 534600000000000000000013 Stu 2 15:55 14 thg 12 Khang 00:00 15 thg 12  |
| ST-08 | Biên | Lưu lại Stu 2 → Stu 2 không sinh dòng lịch sử thừa | ✅ Đạt | Lịch sử thẻ 10 → 10 dòng |
| ST-09 | Biên | Đặt hạn mang về là hôm qua: B sang tab Quá hạn | ⚠️ Cần xem | Không thấy ở tab Quá hạn: form có thể không nhận ngày đã qua, hoặc tab chưa cập nhật. Cần thử tay |
| ST-12a | Chặn | Quét món đang ở Stu 3 vào phiếu Trả brand: hệ thống nhắc món đang ở studio | ❌ Không đạt | Thêm vào phiếu được; không nhắc gì về studio |
| ST-12b | Đúng | Tạo được phiếu Trả brand cho món đang ở studio | ✅ Đạt | Phiếu PX-0010 |
| ST-12c | Số liệu | Sau khi vào phiếu: món rời danh sách "Đang ở studio" và không bị đếm 2 lần | ✅ Đạt | Còn ở "Đang ở studio": không; trong kho 1 → 2, đã xuất chưa về 2 → 1 |
| ST-12d | Số liệu | Lịch sử thẻ ghi món đi thẳng từ studio vào phiếu vận chuyển | ✅ Đạt | Đưa vào phiếu vận chuyển / Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 3 |
| ST-13 | Đúng | Huỷ phiếu: món quay về đúng chỗ trước đó (Stu 3), không tự về kho | ⚠️ Cần xem | Sau khi huỷ, món ở kho: hệ thống đã tự ghi "mang về kho" lúc quét vào phiếu, dù món vẫn ở studio |
| ST-11 | Số liệu | Mang về B: nhật ký ra / vào kho ghi "Nhập lại kho" từ studio cuối (Stu 2) | ✅ Đạt | 15:59 14 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …00000013 Nhập lại kho Stu 2 → Kho Lucky +1 2 → 3 Khang |
| ST-11b | Số liệu | Nhật ký ra / vào kho có dòng cho các lần chuyển studio (Stu 3 → Stu 1 → Stu 2) | ⚠️ Cần xem | Không có dòng nào cho lần chuyển; chỉ có Đi live studio và Nhập lại kho |
| ST-07 | Chặn | Dòng đã mang về không còn nút sửa vị trí | ✅ Đạt | 0 nút trên dòng |
| ST-06 | Số liệu | Lịch sử thẻ của B có đủ Stu 3 → Stu 1 → Stu 2 → về kho, ghi rõ studio cũ | ⚠️ Cần xem | Có 4/4 chặng; không ghi studio cũ (mỗi chặng ghi như một lần đưa lên mới); 8 dòng mới nhất: Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 2 / Đã đưa lên studio → Stu 1 / Đã đưa lên studio → Stu 3 / Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 3 / Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 2 |
| ST-06b | Số liệu | Hồ sơ xuất studio của B giữ đủ các chặng, không ghi đè vị trí | ❌ Không đạt | Hồ sơ mới nhất ghi: Xuất studio (5) Stu 2 |
| PP-17a | Đúng | Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt | ✅ Đạt | Mã đơn vị 534600000000000000000013; có phiếu của TEST-AUTO Người mượn kiểm thử |
| PP-18 | Quyền | PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được) | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| PP-17b | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| PC-36* | Chặn | Bàn giao chỉ cho chọn đúng đơn vị đã quét lúc tạo yêu cầu | ❌ Không đạt | Yêu cầu quét 534600000000000000000013; ô "Chọn đơn vị" cho chọn 2 đơn vị: có thể bàn giao nhầm món khác mà không cảnh báo |
| PP-17c | Đúng | Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 2 → 3 |
| PP-20a | Đúng | Tạo phiếu vận chuyển Trả brand: phiếu ở trạng thái Đang chuẩn bị | ✅ Đạt | Phiếu PX-0011 |
| BR-ảnh | Chặn | Chưa có ảnh đóng gói thì không giao cho vận chuyển được | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng |
| PP-20b | Đúng | Huỷ phiếu: phiếu Đã huỷ, đơn vị trở lại kho | ✅ Đạt | Tồn trong kho trước 3, sau khi huỷ 3 |

## Dữ liệu đã ghi lên staging trong lần chạy này

| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |
|---|---|---|---|---|
| 15:53:57 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 15:54:10 | khang | Mang về từ studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 15:54:49 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 15:55:29 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 15:56:45 | khang | Sửa dòng xuất studio | Món 000013: vị trí Stu 3 → Stu 1 | Mang về kho ở bước sau |
| 15:57:30 | khang | Sửa dòng xuất studio | Món 000013: vị trí Stu 1 → Stu 2, hạn mang về → 15/12/2026 | Mang về kho ở bước sau |
| 15:57:56 | khang | Sửa dòng xuất studio | Món 000013: vị trí Stu 2 → Stu 2 | Mang về kho ở bước sau |
| 15:58:11 | khang | Sửa dòng xuất studio | Món 000013: hạn mang về → 13/12/2026 | Mang về kho ở bước sau |
| 15:58:31 | khang | Tạo phiếu vận chuyển | PX-0010 Trả brand cho món 000012 đang ở Stu 3 (không về kho) | Huỷ phiếu ở bước sau |
| 15:58:56 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0010 | (đây là bước hoàn tác) |
| 15:59:09 | khang | Mang về từ studio | Món 000013 | (đây là bước hoàn tác) |
| 15:59:34 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 15:59:43 | khang | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15:59:55 | khang | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 16:00:11 | khang | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 16:00:35 | khang | Tạo phiếu vận chuyển | Trả brand, 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), Tài xế riêng | Huỷ phiếu ở bước sau |
| 16:00:39 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0011 | (đây là bước hoàn tác) |
| 16:01:24 | admin | Sửa đơn vị | Mã vận đơn nhận của 534600000000000000000013 → TEST-AUTO-1412-1601 | Giữ lại (chỉ là dữ liệu TEST-AUTO) |

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Harness không xoá, tiêu huỷ hay thanh lý gì.
