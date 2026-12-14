# Kết quả test staging BK HUB · 14/12/2026 16:51

- Bản build staging: `index-Jp7BUN0X.js`
- Chế độ: chỉ xem + có ghi dữ liệu TEST-AUTO
- Thời gian chạy: 746 giây
- Tổng: **54** trường hợp · Đạt **36** · Không đạt **14** · Cần xem **4**

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## So với lần chạy trước

- Lỗi mới: PP-20b / khang, LS-01 / admin, CB-13 / admin
- Đã được sửa: PC-04 / lucky, PP-04 / khang

## Admin

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| AD-80 | Số liệu | Tổng quan "Trong kho" khớp Tồn kho "Đang trong kho" | ❌ Không đạt | Tổng quan = 8; Tồn kho = 7 |
| AD-81 | Số liệu | Tổng quan "Đang ở studio" khớp Tồn kho "… ở studio" | ✅ Đạt | Tổng quan = 2; Tồn kho = 2 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 11 + 26 − 29 − 1 = 7; trang ghi Tồn cuối 7 |
| LS-01 | Số liệu | Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39) | ❌ Không đạt | 8 dòng mới; thiếu: Cho mượn, Nhận trả |
| ST-06 | Số liệu | Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1" | ⚠️ Cần xem | Không có dòng luân chuyển: chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới |
| LS-02 | Số liệu | Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40) | ✅ Đạt | studio-checkouts: 5 dòng, loans: 5 dòng, shipments: 5 dòng |
| LS-03 | Số liệu | Nhật ký thao tác ghi giá trị cũ → mới khi sửa (FR-40) | ❌ Không đạt | Dòng "update" chỉ ghi tên chức năng và mã, không có giá trị cũ → mới |
| LS-04 | Số liệu | Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40) | ✅ Đạt | Lịch sử chỉnh sửa Admin 16:47 14 thg 12 Mã vận đơn – → TEST-AUTO-1412-1647 Trang 1/1 · tổng 1 |
| CB-01 | Đúng | HSD còn 20 ngày (mốc cận date 90): hiện ở Sắp hết hạn, "Còn 20 ngày" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000018 Kho Lucky LUCKY – 03 thg 1, 2027 Còn 20 ngày |
| CB-02 | Quyền | PIC phụ (Khang) cũng thấy cảnh báo của món thuộc kho mình | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000018 Kho Lucky LUCKY – 03 thg 1, 2027 Còn 20 |
| CB-03 | Biên | HSD đã qua (hôm qua): vẫn hiện, ghi rõ đã quá hạn | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000018 Kho Lucky LUCKY – 13 thg 12, 2026 Hết hạn 1 ngày trước |
| CB-04 | Đúng | Mở bao bì 30 ngày trước, PAO 2 tháng (HSD còn 1 năm): hạn thực ~30 ngày nên phải hiện Sắp hết hạn, có cột Ngày mở | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 534600000000000000000018 Kho Lucky LUCKY 14 thg 11, 2026 PAO 2 tháng 31 thg 12, 2027 Sau mở: 14 thg 1, 2027 Còn |
| CB-05 | Biên | Mở 30 ngày trước, PAO 12 tháng: hạn thực ~11 tháng, không cảnh báo | ✅ Đạt | Không cảnh báo |
| CB-06 | Biên | Mở 30 ngày trước, PAO 15 ngày: đã quá hạn sau mở, phải hiện | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 534600000000000000000018 Kho Lucky LUCKY 14 thg 11, 2026 PAO 15 ngày 31 thg 12, 2027 Sau mở: 29 thg 11, 2026 Hế |
| CB-07 | Chặn | Ngày mở bao bì ở tương lai: bị chặn | ✅ Đạt | không có thông báo; giá trị đã lưu: 14 thg 11, 2026 |
| CB-08 | Biên | Có PAO mà không có ngày mở: không tính hạn sau mở, không cảnh báo | ✅ Đạt | Lưu được; không cảnh báo |
| CB-09 | Đúng | Ngày nhận lùi ~100 ngày (mốc cam 90): hiện ở Lưu kho lâu | ⚠️ Cần xem | Không hiện: Lưu kho lâu tính theo "Lên kệ từ" (lần cuối món về kệ), không theo Ngày nhận. Món nhận từ 3 tháng trước nhưng vừa đi live về sẽ không bị cảnh báo: cần nhóm chốt cách tính |
| CB-10 | Số liệu | Lọc "Không di chuyển 30 ngày": chỉ ra món đã nằm kệ từ 30 ngày, cột "Đã lưu" đúng | ✅ Đạt | 3 món, đã lưu [60] ngày |
| CB-11 | Biên | Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12) | ⚠️ Cần xem | Không thấy mốc 1 năm trong trang Cần chú ý và Cấu hình (chỉ có cam, đỏ) |
| CB-12 | Quyền | PIC phụ (Khang) chỉ thấy hàng lưu kho lâu của Kho Lucky | ✅ Đạt | Thấy: chỉ Kho Lucky hoặc không có món |
| CB-13 | Đúng | Xoá Ngày mở bao bì (nút "Xoá ngày") rồi Lưu: ngày mở bị xoá | ❌ Không đạt | Còn lại: 14 thg 11, 2026. Ô trống trên form nhưng lệnh lưu (PATCH /api/v1/units/…) không gửi trường ngày mở, nên không xoá được |
| CB-00 | Đúng | Trả món về giá trị cũ: hết cảnh báo | ✅ Đạt | Đã sạch |

## Quản kho (phung)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| QK-03 | Quyền | Quản kho không vào được Cấu hình, Nhân sự, Nhập file, Lý do xuất kho | ❌ Không đạt | Vẫn vào được: /panel/import |
| QK-08 | Số liệu | Tổng quan "Trong kho" khớp Tồn kho "Đang trong kho" | ❌ Không đạt | Tổng quan = 8; Tồn kho = 7 |
| QK-09 | Số liệu | Tổng quan "Đang ở studio" khớp Tồn kho "… ở studio" | ✅ Đạt | Tổng quan = 2; Tồn kho = 2 |
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 11 + 26 − 29 − 1 = 7; trang ghi Tồn cuối 7 |

## PIC chính (lucky)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PC-05 | Quyền | PIC chính không vào được Cấu hình, Nhân sự | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team |
| PC-06 | Quyền | PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận) | ❌ Không đạt | Vẫn vào được: /head |
| PC-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PC-02 | Quyền | Trang Tồn kho (/staff/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PC-56 | Số liệu | Tổng quan "Thẻ RFID đã gán" khớp trang Đơn vị "… thẻ đã gán" | ❌ Không đạt | Tổng quan = 3; Đơn vị = 2 |
| PC-57 | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Đã xuất, chưa về = 0; Trong các lượt xuất = 4 |
| PC-58 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 8 + 22 − 26 − 1 = 3; trang ghi Tồn cuối 3 |

## PIC phụ (khang)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PP-02 | Quyền | PIC phụ không vào được trang Quản kho | ✅ Đạt | Bị chặn đúng ở: /head |
| PP-03 | Quyền | PIC phụ không vào được Cấu hình, Nhân sự, Nhập file | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import |
| PP-07 | Quyền | PIC phụ không tạo được sản phẩm | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new |
| PP-06 | Quyền | PIC phụ không mở được "Nhân viên của tôi" / không có nút Thêm | ❌ Không đạt | Vào được và có nút Thêm |
| PP-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PP-05 | Quyền | Trang Tồn kho (/panel/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PP-24a | Số liệu | Tổng quan "Thẻ RFID đã gán" khớp trang Đơn vị "… thẻ đã gán" | ❌ Không đạt | Tổng quan = 3; Đơn vị = 2 |
| PP-24b | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Đã xuất, chưa về = 0; Trong các lượt xuất = 4 |
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 8 + 22 − 26 − 1 = 3; trang ghi Tồn cuối 3 |
| PP-10* | Đúng | Nhập 1 món không thẻ: Đơn vị và Tồn kho cùng tăng 1 | ✅ Đạt | Hàng không thẻ 6 → 7; Tồn trong kho 3 → 4 |
| PP-16a | Đúng | Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 4 → 3; Đã xuất chưa về 0 → 1 |
| PP-16b | Đúng | Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 4, chưa về 0; sau khi mang về: 4, 0 |
| ST | Lỗi chạy | tour không chạy hết | ⚠️ Cần xem | Locator.inner_text: Timeout 30000ms exceeded. ([ảnh](anh/loi-tour-khang.png)) |
| PP-17a | Đúng | Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt | ✅ Đạt | Mã đơn vị 534600000000000000000018; có phiếu của TEST-AUTO Người mượn kiểm thử |
| PP-18 | Quyền | PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được) | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| PP-17b | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| PC-36* | Chặn | Bàn giao chỉ cho chọn đúng đơn vị đã quét lúc tạo yêu cầu | ❌ Không đạt | Yêu cầu quét 534600000000000000000018; ô "Chọn đơn vị" cho chọn 1 đơn vị: có thể bàn giao nhầm món khác mà không cảnh báo |
| PP-17c | Đúng | Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 1 → 2 |
| PP-20a | Đúng | Tạo phiếu vận chuyển Trả brand: phiếu ở trạng thái Đang chuẩn bị | ✅ Đạt | Phiếu PX-0015 |
| BR-ảnh | Chặn | Chưa có ảnh đóng gói thì không giao cho vận chuyển được | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng |
| PP-20b | Đúng | Huỷ phiếu: phiếu Đã huỷ, đơn vị trở lại kho | ❌ Không đạt | Tồn trong kho trước 2, sau khi huỷ 3 |

## Dữ liệu đã ghi lên staging trong lần chạy này

| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |
|---|---|---|---|---|
| 16:41:27 | khang | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 16:41:55 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 16:42:08 | khang | Mang về từ studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 16:43:05 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 16:43:47 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 16:44:56 | khang | Sửa dòng xuất studio | Món 000018: vị trí Stu 3 → Stu 1 | Mang về kho ở bước sau |
| 16:45:54 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 16:46:04 | khang | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 16:46:16 | khang | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 16:46:32 | khang | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 16:46:56 | khang | Tạo phiếu vận chuyển | Trả brand, 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), Tài xế riêng | Huỷ phiếu ở bước sau |
| 16:47:00 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0015 | (đây là bước hoàn tác) |
| 16:47:47 | admin | Sửa đơn vị | Mã vận đơn nhận của 534600000000000000000018 → TEST-AUTO-1412-1647 | Giữ lại (chỉ là dữ liệu TEST-AUTO) |
| 16:48:08 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), HSD 03/01/2027, PAO | Trả về giá trị cũ ở bước cuối |
| 16:48:36 | admin | Sửa đơn vị | Món 000018: HSD 13/12/2026 | Trả về giá trị cũ ở bước cuối |
| 16:48:56 | admin | Sửa đơn vị | Món 000018: ngày mở 14/11/2026, HSD 31/12/2027, PAO 2 MONTH | Trả về giá trị cũ ở bước cuối |
| 16:49:17 | admin | Sửa đơn vị | Món 000018: PAO 12 MONTH | Trả về giá trị cũ ở bước cuối |
| 16:49:37 | admin | Sửa đơn vị | Món 000018: PAO 15 DAY | Trả về giá trị cũ ở bước cuối |
| 16:49:57 | admin | Sửa đơn vị | Món 000018: ngày mở 19/12/2026 · ngày mở ở tương lai | Trả về giá trị cũ ở bước cuối |
| 16:50:21 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), PAO 6 MONTH · có PAO nhưng không có ngày mở | Trả về giá trị cũ ở bước cuối |
| 16:50:44 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), PAO, ngày nhận lùi 3 tháng, ngày 4 · ngày nhận lùi ~100 ngày | Trả về giá trị cũ ở bước cuối |
| 16:51:23 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), HSD 31/12/2027, PAO, ngày nhận → hôm nay · trả về như cũ | Trả về giá trị cũ ở bước cuối |

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Harness không xoá, tiêu huỷ hay thanh lý gì.
