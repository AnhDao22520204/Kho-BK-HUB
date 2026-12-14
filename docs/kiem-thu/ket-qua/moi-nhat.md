# Kết quả test staging BK HUB · 14/12/2026 18:06

- Bản build staging: `index-C7eGKNbO.js`
- Chế độ: chỉ xem + có ghi dữ liệu TEST-AUTO
- Thời gian chạy: 1020 giây
- Tổng: **76** trường hợp · Đạt **61** · Không đạt **10** · Cần xem **5**

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## So với lần chạy trước

- Lỗi mới: không có
- Đã được sửa: không có

## Admin

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| AD-80 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 8; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 8; Tồn kho › ô Đang trong kho = 8 |
| AD-81 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 3; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 3 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 17 + 39 − 46 − 2 = 8; trang ghi Tồn cuối 8 |
| LS-01 | Số liệu | Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39) | ❌ Không đạt | 4 dòng mới; thiếu: Cho mượn, Nhận trả |
| ST-06 | Số liệu | Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1" | ⚠️ Cần xem | Không có dòng luân chuyển: chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới |
| LS-02 | Số liệu | Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40) | ✅ Đạt | studio-checkouts: 4 dòng, loans: 5 dòng, shipments: 4 dòng |
| LS-03 | Số liệu | Nhật ký thao tác ghi giá trị cũ → mới khi sửa (FR-40) | ⚠️ Cần xem | Không thấy dòng update để kiểm |
| LS-04 | Số liệu | Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40) | ✅ Đạt | Lịch sử chỉnh sửa Admin 17:57 14 thg 12 Mã vận đơn TEST-AUTO-1412-1723 → TEST-AUTO-1412-1757 Admin 17:26 14 thg 12 Ngày nhận 2026-09-04T10:18:00.000Z → 2026-12- |
| CB-01 | Đúng | HSD còn 20 ngày (mốc cận date 90): hiện ở Sắp hết hạn, "Còn 20 ngày" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000019 Kho Lucky LUCKY 14 thg 11, 2026 03 thg 1, 2027 Còn 20 ngày |
| CB-02 | Quyền | PIC phụ (Khang) cũng thấy cảnh báo của món thuộc kho mình | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000019 Kho Lucky LUCKY 14 thg 11, 2026 03 thg  |
| CB-03 | Biên | HSD đã qua (hôm qua): vẫn hiện, ghi rõ đã quá hạn | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000019 Kho Lucky LUCKY 14 thg 11, 2026 13 thg 12, 2026 Hết hạn 1 ngày trước |
| CB-04 | Đúng | Mở bao bì 30 ngày trước, PAO 2 tháng (HSD còn 1 năm): hạn thực ~30 ngày nên phải hiện Sắp hết hạn, có cột Ngày mở | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 534600000000000000000019 Kho Lucky LUCKY 14 thg 11, 2026 PAO 2 tháng 31 thg 12, 2027 Sau mở: 14 thg 1, 2027 Còn |
| CB-05 | Biên | Mở 30 ngày trước, PAO 12 tháng: hạn thực ~11 tháng, không cảnh báo | ✅ Đạt | Không cảnh báo |
| CB-06 | Biên | Mở 30 ngày trước, PAO 15 ngày: đã quá hạn sau mở, phải hiện | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 534600000000000000000019 Kho Lucky LUCKY 14 thg 11, 2026 PAO 15 ngày 31 thg 12, 2027 Sau mở: 29 thg 11, 2026 Hế |
| CB-07 | Chặn | Ngày mở bao bì ở tương lai: bị chặn | ✅ Đạt | không có thông báo; giá trị đã lưu: 14 thg 11, 2026 |
| CB-08 | Biên | Có PAO mà không có ngày mở: không tính hạn sau mở, không cảnh báo | ✅ Đạt | Lưu được; không cảnh báo |
| CB-09 | Đúng | Ngày nhận lùi ~100 ngày (mốc cam 90): hiện ở Lưu kho lâu | ⚠️ Cần xem | Không hiện: Lưu kho lâu tính theo "Lên kệ từ" (lần cuối món về kệ), không theo Ngày nhận. Món nhận từ 3 tháng trước nhưng vừa đi live về sẽ không bị cảnh báo: cần nhóm chốt cách tính |
| CB-10 | Số liệu | Lọc "Không di chuyển 30 ngày": chỉ ra món đã nằm kệ từ 30 ngày, cột "Đã lưu" đúng | ✅ Đạt | 3 món, đã lưu [60] ngày |
| CB-11 | Biên | Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12) | ⚠️ Cần xem | Không thấy mốc 1 năm trong trang Cần chú ý và Cấu hình (chỉ có cam, đỏ) |
| CB-12 | Quyền | PIC phụ (Khang) chỉ thấy hàng lưu kho lâu của Kho Lucky | ✅ Đạt | Thấy: chỉ Kho Lucky hoặc không có món |
| CB-13 | Đúng | Xoá Ngày mở bao bì (nút "Xoá ngày") rồi Lưu: ngày mở bị xoá | ❌ Không đạt | Còn lại: 14 thg 11, 2026. Ô trống trên form nhưng lệnh lưu (PATCH /api/v1/units/…) không gửi trường ngày mở, nên không xoá được |
| CB-00 | Đúng | Trả món về giá trị cũ: hết cảnh báo | ✅ Đạt | Đã sạch |
| DM-01 | Đúng | Thêm một Mục đích sử dụng mới | ✅ Đạt | Có trong danh sách |
| DM-03 | Chặn | Thêm trùng tên mục đã có ("Event"): bị chặn, có báo | ✅ Đạt | Đã có nhãn khác trùng tên. (A label named Event already exists)SAMPLE_LABEL_NAME_TAKEN |
| DM-04 | Đúng | Sửa tên Mục đích sử dụng | ✅ Đạt | Đã đổi tên |
| DM-05 | Đúng | Xoá Mục đích sử dụng không còn dùng | ✅ Đạt | Đã xoá |

## Quản kho (phung)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| QK-03 | Quyền | Quản kho không vào được Cấu hình, Nhân sự, Nhập file, Lý do xuất kho | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import, /panel/samples/exit-reasons |
| QK-08 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 8; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 8; Tồn kho › ô Đang trong kho = 8 |
| QK-09 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 3; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 3 |
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 17 + 39 − 46 − 2 = 8; trang ghi Tồn cuối 8 |
| MF-01 | Quyền | Quản kho từ chối được phiếu mượn (chốt 04/12: ai cũng duyệt / từ chối được) | ✅ Đạt | Đã từ chối. Hộp thoại ghi "Từ chối yêu cầu mượn 5dd192a3-9468-…?": hiện mã UUID khó hiểu thay vì tên / mã phiếu |
| MF-03 | Số liệu | Món của phiếu bị từ chối vẫn Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-06 | Số liệu | Huỷ xong: món trở lại Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-08 | Đúng | Quản kho thấy món thất lạc ở Tổng quan / Cần chú ý | ✅ Đạt | Tổng quan: 1 thẻ thất lạc |
| MF-15 | Đúng | Xuất Excel Tồn kho (Quản kho): có dữ liệu cả 3 kho | ✅ Đạt | 117 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky', 'Kho Mit'] |

## PIC chính (lucky)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PC-05 | Quyền | PIC chính không vào được Cấu hình, Nhân sự | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team |
| PC-06 | Quyền | PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận) | ✅ Đạt | Bị chặn đúng ở: /head |
| PC-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PC-02 | Quyền | Trang Tồn kho (/staff/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PC-56 | Số liệu | Tổng quan "Thẻ RFID đã gán" khớp trang Đơn vị "… thẻ đã gán" | ❌ Không đạt | Tổng quan › ô Thẻ RFID đã gán = 5; Đơn vị của tôi › dòng "… thẻ đã gán" dưới tiêu đề = 2 |
| PC-57 | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Tồn kho › ô Đã xuất, chưa về = 1; Tồn kho › dòng "Trong các lượt xuất: … chưa về" = 8 |
| PC-58 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 14 + 35 − 43 − 2 = 4; trang ghi Tồn cuối 4 |
| MF-04 | Biên | Hai người cùng duyệt một phiếu: người thứ hai không duyệt chồng được, phiếu chỉ ghi một người duyệt | ✅ Đạt | Trang của Lucky tự cập nhật sang "đã duyệt" khi chưa tải lại: không còn nút Duyệt để bấm lần hai; người duyệt: Phung |
| MF-10 | Đúng | PIC chính mang ra studio: Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 3 → 2; Đã xuất chưa về 2 → 3 |
| MF-11 | Đúng | PIC chính mang về: Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 3, chưa về 2; sau khi mang về: 3, 2 |
| MF-12a | Đúng | PIC chính tạo yêu cầu mượn | ✅ Đạt | Mã đơn vị 534600000000000000000012; có phiếu của TEST-AUTO Người mượn kiểm thử |
| MF-12b | Quyền | PIC chính tự duyệt phiếu mình tạo | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| MF-12c | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| MF-12d | Chặn | Bàn giao chỉ cho chọn đúng đơn vị đã quét lúc tạo yêu cầu | ❌ Không đạt | Yêu cầu quét 534600000000000000000012; ô "Chọn đơn vị" cho chọn 2 đơn vị: có thể bàn giao nhầm món khác mà không cảnh báo |
| MF-13 | Đúng | PIC chính nhận trả: Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 2 → 3 |
| MF-14 | Quyền | Xuất Excel Tồn kho (PIC chính): chỉ có dữ liệu Kho Lucky (PC-64) | ✅ Đạt | 107 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky'] |

## PIC phụ (khang)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PP-02 | Quyền | PIC phụ không vào được trang Quản kho | ✅ Đạt | Bị chặn đúng ở: /head |
| PP-03 | Quyền | PIC phụ không vào được Cấu hình, Nhân sự, Nhập file | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import |
| PP-07 | Quyền | PIC phụ không tạo được sản phẩm | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new |
| PP-06 | Quyền | PIC phụ không mở được "Nhân viên của tôi" / không có nút Thêm | ❌ Không đạt | Vào được và có nút Thêm |
| PP-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PP-05 | Quyền | Trang Tồn kho (/panel/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PP-24a | Số liệu | Tổng quan "Thẻ RFID đã gán" khớp trang Đơn vị "… thẻ đã gán" | ❌ Không đạt | Tổng quan › ô Thẻ RFID đã gán = 5; Đơn vị của tôi › dòng "… thẻ đã gán" dưới tiêu đề = 2 |
| PP-24b | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Tồn kho › ô Đã xuất, chưa về = 1; Tồn kho › dòng "Trong các lượt xuất: … chưa về" = 8 |
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 14 + 35 − 43 − 2 = 4; trang ghi Tồn cuối 4 |
| PP-16a | Đúng | Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 4 → 3; Đã xuất chưa về 1 → 2 |
| PP-16b | Đúng | Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 4, chưa về 1; sau khi mang về: 4, 1 |
| ST | Lỗi chạy | tour không chạy hết | ⚠️ Cần xem | Locator.click: Timeout 30000ms exceeded. ([ảnh](anh/loi-tour-khang.png)) |
| PP-17a | Đúng | Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt | ✅ Đạt | Mã đơn vị 534600000000000000000019; có phiếu của TEST-AUTO Người mượn kiểm thử |
| PP-18 | Quyền | PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được) | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| PP-17b | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| PC-36* | Chặn | Bàn giao chỉ cho chọn đúng đơn vị đã quét lúc tạo yêu cầu | ❌ Không đạt | Yêu cầu quét 534600000000000000000019; ô "Chọn đơn vị" cho chọn 1 đơn vị: có thể bàn giao nhầm món khác mà không cảnh báo |
| PP-17c | Đúng | Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 1 → 2 |
| PP-20a | Đúng | Tạo phiếu vận chuyển Trả brand: phiếu ở trạng thái Đang chuẩn bị | ✅ Đạt | Phiếu PX-0018 |
| BR-ảnh | Chặn | Chưa có ảnh đóng gói thì không giao cho vận chuyển được | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng |
| PP-20b | Đúng | Huỷ phiếu: phiếu Đã huỷ, đơn vị trở lại kho | ❌ Không đạt | Tồn trong kho trước 2, sau khi huỷ 3 |
| MF-02 | Đúng | PIC phụ thấy phiếu "Từ chối", có người từ chối và lý do | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove bị từ chối TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 18:01 14 thg 12 00:00 21 thg 12 Phung 18:02 14 thg 12 Từ chối: TEST-AUTO: Q |
| MF-05 | Đúng | Huỷ phiếu đã duyệt (chưa bàn giao): phiếu "đã huỷ" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove đã huỷ TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 18:02 14 thg 12 00: |
| MF-07 | Đúng | Báo thất lạc: món "Thất lạc", trong kho −1, ô Thất lạc +1, lịch sử có dòng | ✅ Đạt | Trạng thái Thất lạc; trong kho 3 → 2; Thất lạc 0 → 1; lịch sử: Đã báo thất lạc / Người mượn đã trả → Kho Lucky |
| MF-09 | Đúng | Báo đã tìm thấy: món về Trong kho, tồn +1, lịch sử ghi "tìm thấy" | ✅ Đạt | Trạng thái Trong kho; trong kho 2 → 3; lịch sử: Đã tìm thấy → Kho Lucky / Đã báo thất lạc |
| DM-02 | Đúng | PIC phụ thấy mục mới ngay ở form nhập hàng | ✅ Đạt | Có |

## Dữ liệu đã ghi lên staging trong lần chạy này

| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |
|---|---|---|---|---|
| 17:52:05 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 17:52:24 | khang | Mang về từ studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 17:53:19 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 17:54:00 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 17:55:43 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000019), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 17:55:52 | khang | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 17:56:04 | khang | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 17:56:21 | khang | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 17:56:47 | khang | Tạo phiếu vận chuyển | Trả brand, 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000019), Tài xế riêng | Huỷ phiếu ở bước sau |
| 17:56:51 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0018 | (đây là bước hoàn tác) |
| 17:57:37 | admin | Sửa đơn vị | Mã vận đơn nhận của 534600000000000000000019 → TEST-AUTO-1412-1757 | Giữ lại (chỉ là dữ liệu TEST-AUTO) |
| 17:58:01 | admin | Sửa đơn vị | Món 000019: ngày mở (xoá), HSD 03/01/2027, PAO | Trả về giá trị cũ ở bước cuối |
| 17:58:29 | admin | Sửa đơn vị | Món 000019: HSD 13/12/2026 | Trả về giá trị cũ ở bước cuối |
| 17:58:49 | admin | Sửa đơn vị | Món 000019: ngày mở 14/11/2026, HSD 31/12/2027, PAO 2 MONTH | Trả về giá trị cũ ở bước cuối |
| 17:59:09 | admin | Sửa đơn vị | Món 000019: PAO 12 MONTH | Trả về giá trị cũ ở bước cuối |
| 17:59:29 | admin | Sửa đơn vị | Món 000019: PAO 15 DAY | Trả về giá trị cũ ở bước cuối |
| 17:59:50 | admin | Sửa đơn vị | Món 000019: ngày mở 19/12/2026 · ngày mở ở tương lai | Trả về giá trị cũ ở bước cuối |
| 18:00:15 | admin | Sửa đơn vị | Món 000019: ngày mở (xoá), PAO 6 MONTH · có PAO nhưng không có ngày mở | Trả về giá trị cũ ở bước cuối |
| 18:00:39 | admin | Sửa đơn vị | Món 000019: ngày mở (xoá), PAO, ngày nhận lùi 3 tháng, ngày 4 · ngày nhận lùi ~100 ngày | Trả về giá trị cũ ở bước cuối |
| 18:01:18 | admin | Sửa đơn vị | Món 000019: ngày mở (xoá), HSD 31/12/2027, PAO, ngày nhận → hôm nay · trả về như cũ | Trả về giá trị cũ ở bước cuối |
| 18:01:57 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000019), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 18:02:09 | phung | Từ chối yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử, món 000019 | Phiếu kết thúc, món vẫn trong kho |
| 18:02:33 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000019), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 18:02:48 | phung | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Khang huỷ phiếu ở bước sau |
| 18:02:56 | khang | Huỷ phiếu mượn đã duyệt | Phiếu của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 18:03:26 | khang | Báo thất lạc | Món 000012 | Báo đã tìm thấy ở bước sau |
| 18:03:58 | khang | Báo đã tìm thấy | Món 000012 | (đây là bước hoàn tác) |
| 18:04:31 | lucky | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 18:04:44 | lucky | Mang về từ studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 18:05:00 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000012), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 18:05:09 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 18:05:21 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 18:05:38 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 18:06:05 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử | Xoá ở bước cuối |
| 18:06:25 | admin | Sửa Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử → TEST-AUTO Mục đích kiểm thử (đã sửa) | Xoá ở bước cuối |
| 18:06:32 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử (đã sửa) | (đây là bước hoàn tác) |

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Harness không xoá, tiêu huỷ hay thanh lý gì.
