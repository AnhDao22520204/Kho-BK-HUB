# Kết quả test staging BK HUB · 14/12/2026 15:40

- Bản build staging: `index-DCCK2sfE.js`
- Chế độ: chỉ xem + có ghi dữ liệu TEST-AUTO
- Thời gian chạy: 312 giây
- Tổng: **40** trường hợp · Đạt **26** · Không đạt **13** · Cần xem **1**

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## So với lần chạy trước

- Lỗi mới: PC-56 / lucky, PP-24a / khang, PC-36* / khang
- Đã được sửa: LS-01 / admin

## Admin

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| AD-80 | Số liệu | Tổng quan "Trong kho" khớp Tồn kho "Đang trong kho" | ❌ Không đạt | Tổng quan = 8; Tồn kho = 7 |
| AD-81 | Số liệu | Tổng quan "Đang ở studio" khớp Tồn kho "… ở studio" | ✅ Đạt | Tổng quan = 2; Tồn kho = 2 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 7 + 14 − 14 − 0 = 7; trang ghi Tồn cuối 7 |
| LS-01 | Số liệu | Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39) | ✅ Đạt | 7 dòng mới; thiếu: không |
| ST-06 | Số liệu | Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1" | ⚠️ Cần xem | Không có dòng luân chuyển: chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới |
| LS-02 | Số liệu | Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40) | ✅ Đạt | studio-checkouts: 3 dòng, loans: 5 dòng, shipments: 3 dòng |
| LS-03 | Số liệu | Nhật ký thao tác ghi giá trị cũ → mới khi sửa (FR-40) | ❌ Không đạt | Dòng "update" chỉ ghi tên chức năng và mã, không có giá trị cũ → mới |
| LS-04 | Số liệu | Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40) | ✅ Đạt | Lịch sử chỉnh sửa Admin 15:40 14 thg 12 Mã vận đơn TEST-AUTO-1412-1527 → TEST-AUTO-1412-1540 Admin 15:27 14 thg 12 Mã vận đơn – → TEST-AUTO-1412-1527 Trang 1/1  |

## Quản kho (phung)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| QK-03 | Quyền | Quản kho không vào được Cấu hình, Nhân sự, Nhập file, Lý do xuất kho | ❌ Không đạt | Vẫn vào được: /panel/import |
| QK-08 | Số liệu | Tổng quan "Trong kho" khớp Tồn kho "Đang trong kho" | ❌ Không đạt | Tổng quan = 8; Tồn kho = 7 |
| QK-09 | Số liệu | Tổng quan "Đang ở studio" khớp Tồn kho "… ở studio" | ✅ Đạt | Tổng quan = 2; Tồn kho = 2 |
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 7 + 14 − 14 − 0 = 7; trang ghi Tồn cuối 7 |

## PIC chính (lucky)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PC-05 | Quyền | PIC chính không vào được Cấu hình, Nhân sự | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team |
| PC-06 | Quyền | PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận) | ❌ Không đạt | Vẫn vào được: /head |
| PC-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ❌ Không đạt | Thấy 20 dòng, trong đó 18 dòng thuộc kho khác |
| PC-02 | Quyền | Trang Tồn kho (/staff/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PC-56 | Số liệu | Tổng quan "Thẻ RFID đã gán" khớp trang Đơn vị "… thẻ đã gán" | ❌ Không đạt | Tổng quan = 3; Đơn vị = 2 |
| PC-57 | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Đã xuất, chưa về = 0; Trong các lượt xuất = 1 |
| PC-58 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 4 + 10 − 11 − 0 = 3; trang ghi Tồn cuối 3 |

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
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 4 + 10 − 11 − 0 = 3; trang ghi Tồn cuối 3 |
| PP-16a | Đúng | Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 3 → 2; Đã xuất chưa về 0 → 1 |
| ST-02 | Đúng | Luân chuyển Stu 3 → Stu 1: dòng xuất studio hiện vị trí mới | ✅ Đạt | Dòng ghi: TEST-AUTO Sản phẩm kiểm thử harness Dove 534600000000000000000013 Stu 1 15:37 14 thg 12 Khang Không hạn TEST-AUTO: mang  |
| ST-03 | Số liệu | Luân chuyển không làm đổi tồn kho và số "Đã xuất, chưa về" | ✅ Đạt | Trong kho 2 → 2; chưa về 1 → 1 |
| PP-16b | Đúng | Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 3, chưa về 0; sau khi mang về: 3, 0 |
| PP-17a | Đúng | Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt | ✅ Đạt | Mã đơn vị 534600000000000000000013; có phiếu của TEST-AUTO Người mượn kiểm thử |
| PP-18 | Quyền | PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được) | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| PP-17b | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| PC-36* | Chặn | Bàn giao chỉ cho chọn đúng đơn vị đã quét lúc tạo yêu cầu | ❌ Không đạt | Yêu cầu quét 534600000000000000000013; ô "Chọn đơn vị" cho chọn 2 đơn vị: có thể bàn giao nhầm món khác mà không cảnh báo |
| PP-17c | Đúng | Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 2 → 3 |
| PP-20a | Đúng | Tạo phiếu vận chuyển Trả brand: phiếu ở trạng thái Đang chuẩn bị | ✅ Đạt | Phiếu PX-0008 |
| BR-ảnh | Chặn | Chưa có ảnh đóng gói thì không giao cho vận chuyển được | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng |
| PP-20b | Đúng | Huỷ phiếu: phiếu Đã huỷ, đơn vị trở lại kho | ✅ Đạt | Tồn trong kho trước 3, sau khi huỷ 3 |

## Dữ liệu đã ghi lên staging trong lần chạy này

| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |
|---|---|---|---|---|
| 15:37:23 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 15:37:42 | khang | Luân chuyển studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness: Stu 3 → Stu 1 | Mang về kho ở bước sau |
| 15:37:59 | khang | Mang về từ studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 15:38:14 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 15:38:23 | khang | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15:38:34 | khang | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15:38:50 | khang | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 15:39:14 | khang | Tạo phiếu vận chuyển | Trả brand, 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), Tài xế riêng | Huỷ phiếu ở bước sau |
| 15:39:18 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0008 | (đây là bước hoàn tác) |
| 15:40:05 | admin | Sửa đơn vị | Mã vận đơn nhận của 534600000000000000000013 → TEST-AUTO-1412-1540 | Giữ lại (chỉ là dữ liệu TEST-AUTO) |

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Harness không xoá, tiêu huỷ hay thanh lý gì.
