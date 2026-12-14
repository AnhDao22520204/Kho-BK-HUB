# Kết quả test staging BK HUB · 14/12/2026 17:37

- Bản build staging: `index-C7eGKNbO.js`
- Chế độ: chỉ xem + có ghi dữ liệu TEST-AUTO
- Thời gian chạy: 1320 giây
- Tổng: **93** trường hợp · Đạt **74** · Không đạt **14** · Cần xem **5**

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## So với lần chạy trước

- Lỗi mới: RK-01b / lucky, RK-04 / admin, RK-03b / khang, RK-06b / lucky, MF-12d / lucky
- Đã được sửa: AD-80 / admin, QK-03 / phung, QK-08 / phung, PC-06 / lucky

## Admin

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| AD-80 | Số liệu | Tổng quan "Trong kho" khớp Tồn kho "Đang trong kho" | ✅ Đạt | Tổng quan = 8; Tồn kho = 8 |
| AD-81 | Số liệu | Tổng quan "Đang ở studio" khớp Tồn kho "… ở studio" | ✅ Đạt | Tổng quan = 2; Tồn kho = 2 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 12 + 33 − 36 − 1 = 8; trang ghi Tồn cuối 8 |
| LS-01 | Số liệu | Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39) | ❌ Không đạt | 7 dòng mới; thiếu: Cho mượn, Nhận trả |
| ST-06 | Số liệu | Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1" | ⚠️ Cần xem | Không có dòng luân chuyển: chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới |
| LS-02 | Số liệu | Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40) | ✅ Đạt | studio-checkouts: 4 dòng, loans: 5 dòng, shipments: 5 dòng |
| LS-03 | Số liệu | Nhật ký thao tác ghi giá trị cũ → mới khi sửa (FR-40) | ⚠️ Cần xem | Không thấy dòng update để kiểm |
| LS-04 | Số liệu | Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40) | ✅ Đạt | Lịch sử chỉnh sửa Admin 17:23 14 thg 12 Mã vận đơn – → TEST-AUTO-1412-1723 Trang 1/1 · tổng 1 |
| CB-01 | Đúng | HSD còn 20 ngày (mốc cận date 90): hiện ở Sắp hết hạn, "Còn 20 ngày" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000019 Kho Lucky LUCKY – 03 thg 1, 2027 Còn 20 ngày |
| CB-02 | Quyền | PIC phụ (Khang) cũng thấy cảnh báo của món thuộc kho mình | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000019 Kho Lucky LUCKY – 03 thg 1, 2027 Còn 20 |
| CB-03 | Biên | HSD đã qua (hôm qua): vẫn hiện, ghi rõ đã quá hạn | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000019 Kho Lucky LUCKY – 13 thg 12, 2026 Hết hạn 1 ngày trước |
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
| RK-04 | Biên | Món đã xuất nhầm: có cách đưa về lại kho ("Trả về kho") và lịch sử ghi rõ (PC-54) | ❌ Không đạt | Món "Đã rời kho" không có ô chọn ở Tra cứu EPC, menu Thao tác của dòng trống, trang đơn vị chỉ có "Sửa thông tin": xuất nhầm thì không đưa về kho được. Nút "Trả về kho" ở thanh thao tác hàng loạt không dùng được cho món đã rời kho |
| DM-01 | Đúng | Thêm một Mục đích sử dụng mới | ✅ Đạt | Có trong danh sách |
| DM-03 | Chặn | Thêm trùng tên mục đã có ("Event"): bị chặn, có báo | ✅ Đạt | Đã có nhãn khác trùng tên. (A label named Event already exists)SAMPLE_LABEL_NAME_TAKEN |
| DM-04 | Đúng | Sửa tên Mục đích sử dụng | ✅ Đạt | Đã đổi tên |
| DM-05 | Đúng | Xoá Mục đích sử dụng không còn dùng | ✅ Đạt | Đã xoá |

## Quản kho (phung)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| QK-03 | Quyền | Quản kho không vào được Cấu hình, Nhân sự, Nhập file, Lý do xuất kho | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import, /panel/samples/exit-reasons |
| QK-08 | Số liệu | Tổng quan "Trong kho" khớp Tồn kho "Đang trong kho" | ✅ Đạt | Tổng quan = 8; Tồn kho = 8 |
| QK-09 | Số liệu | Tổng quan "Đang ở studio" khớp Tồn kho "… ở studio" | ✅ Đạt | Tổng quan = 2; Tồn kho = 2 |
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 12 + 33 − 36 − 1 = 8; trang ghi Tồn cuối 8 |
| MF-01 | Quyền | Quản kho từ chối được phiếu mượn (chốt 04/12: ai cũng duyệt / từ chối được) | ✅ Đạt | Đã từ chối. Hộp thoại ghi "Từ chối yêu cầu mượn 5dd192a3-9468-…?": hiện mã UUID khó hiểu thay vì tên / mã phiếu |
| MF-03 | Số liệu | Món của phiếu bị từ chối vẫn Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-06 | Số liệu | Huỷ xong: món trở lại Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-08 | Đúng | Quản kho thấy món thất lạc ở Tổng quan / Cần chú ý | ✅ Đạt | Tổng quan: 1 thẻ thất lạc |
| MF-15 | Đúng | Xuất Excel Tồn kho (Quản kho): có dữ liệu cả 3 kho | ✅ Đạt | 104 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky', 'Kho Mit'] |

## PIC chính (lucky)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PC-05 | Quyền | PIC chính không vào được Cấu hình, Nhân sự | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team |
| PC-06 | Quyền | PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận) | ✅ Đạt | Bị chặn đúng ở: /head |
| PC-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PC-02 | Quyền | Trang Tồn kho (/staff/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PC-56 | Số liệu | Tổng quan "Thẻ RFID đã gán" khớp trang Đơn vị "… thẻ đã gán" | ❌ Không đạt | Tổng quan = 4; Đơn vị = 2 |
| PC-57 | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Đã xuất, chưa về = 0; Trong các lượt xuất = 4 |
| PC-58 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 9 + 29 − 33 − 1 = 4; trang ghi Tồn cuối 4 |
| RK-02 | Chặn | Xuất kho: lý do bắt buộc ghi chú thì không xuất được khi thiếu ghi chú (PC-52) | ✅ Đạt | Khoá khi thiếu ghi chú: Xuất kho (lý do khác) |
| RK-01 | Đúng | Xuất kho lý do Tặng / tiêu hao: món "Đã rời kho", tồn −1 (PC-51) | ✅ Đạt | Trạng thái: Đã rời kho; trong kho 7 → 6; lịch sử: Đã tặng / tiêu hao (giao qua vận chuyển) / Đã thêm đơn vị |
| RK-01b | Số liệu | Lịch sử thẻ ghi đúng cách xuất (xuất tại kho, không qua vận chuyển) | ❌ Không đạt | Đã tặng / tiêu hao (giao qua vận chuyển) — món xuất thẳng tại kho nhưng lịch sử ghi "giao qua vận chuyển" |
| RK-06 | Đúng | Xuất kho lý do Thanh lý: món rời kho, tồn −1 (FR-37) | ✅ Đạt | Trạng thái: Đã rời kho; trong kho 5 → 4; lịch sử: Đã xuất kho (khác) / Đã thêm đơn vị |
| RK-06b | Số liệu | Lịch sử thẻ ghi rõ "Thanh lý" | ❌ Không đạt | Đã xuất kho (khác) — trạng thái đơn vị ghi "Thanh lý" nhưng lịch sử thẻ chỉ ghi "khác" |
| MF-04 | Biên | Hai người cùng duyệt một phiếu: người thứ hai không duyệt chồng được, phiếu chỉ ghi một người duyệt | ✅ Đạt | Trang của Lucky tự cập nhật sang "đã duyệt" khi chưa tải lại: không còn nút Duyệt để bấm lần hai; người duyệt: Phung |
| MF-10 | Đúng | PIC chính mang ra studio: Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 4 → 3; Đã xuất chưa về 1 → 2 |
| MF-11 | Đúng | PIC chính mang về: Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 4, chưa về 1; sau khi mang về: 4, 1 |
| MF-12a | Đúng | PIC chính tạo yêu cầu mượn | ✅ Đạt | Mã đơn vị 534600000000000000000013; có phiếu của TEST-AUTO Người mượn kiểm thử |
| MF-12b | Quyền | PIC chính tự duyệt phiếu mình tạo | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| MF-12c | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| MF-12d | Chặn | Bàn giao chỉ cho chọn đúng đơn vị đã quét lúc tạo yêu cầu | ❌ Không đạt | Yêu cầu quét 534600000000000000000013; ô "Chọn đơn vị" cho chọn 3 đơn vị: có thể bàn giao nhầm món khác mà không cảnh báo |
| MF-13 | Đúng | PIC chính nhận trả: Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 3 → 4 |
| MF-14 | Quyền | Xuất Excel Tồn kho (PIC chính): chỉ có dữ liệu Kho Lucky (PC-64) | ✅ Đạt | 94 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky'] |

## PIC phụ (khang)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PP-02 | Quyền | PIC phụ không vào được trang Quản kho | ✅ Đạt | Bị chặn đúng ở: /head |
| PP-03 | Quyền | PIC phụ không vào được Cấu hình, Nhân sự, Nhập file | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import |
| PP-07 | Quyền | PIC phụ không tạo được sản phẩm | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new |
| PP-06 | Quyền | PIC phụ không mở được "Nhân viên của tôi" / không có nút Thêm | ❌ Không đạt | Vào được và có nút Thêm |
| PP-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PP-05 | Quyền | Trang Tồn kho (/panel/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PP-24a | Số liệu | Tổng quan "Thẻ RFID đã gán" khớp trang Đơn vị "… thẻ đã gán" | ❌ Không đạt | Tổng quan = 4; Đơn vị = 2 |
| PP-24b | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Đã xuất, chưa về = 0; Trong các lượt xuất = 4 |
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 9 + 29 − 33 − 1 = 4; trang ghi Tồn cuối 4 |
| PP-10* | Đúng | Nhập 1 món không thẻ: Đơn vị và Tồn kho cùng tăng 1 | ✅ Đạt | Hàng không thẻ 7 → 8; Tồn trong kho 4 → 5 |
| PP-16a | Đúng | Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 5 → 4; Đã xuất chưa về 0 → 1 |
| PP-16b | Đúng | Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 5, chưa về 0; sau khi mang về: 5, 0 |
| ST | Lỗi chạy | tour không chạy hết | ⚠️ Cần xem | Locator.click: Timeout 30000ms exceeded. ([ảnh](anh/loi-tour-khang.png)) |
| PP-17a | Đúng | Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt | ✅ Đạt | Mã đơn vị 534600000000000000000019; có phiếu của TEST-AUTO Người mượn kiểm thử |
| PP-18 | Quyền | PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được) | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| PP-17b | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| PC-36* | Chặn | Bàn giao chỉ cho chọn đúng đơn vị đã quét lúc tạo yêu cầu | ❌ Không đạt | Yêu cầu quét 534600000000000000000019; ô "Chọn đơn vị" cho chọn 2 đơn vị: có thể bàn giao nhầm món khác mà không cảnh báo |
| PP-17c | Đúng | Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 2 → 3 |
| PP-20a | Đúng | Tạo phiếu vận chuyển Trả brand: phiếu ở trạng thái Đang chuẩn bị | ✅ Đạt | Phiếu PX-0016 |
| BR-ảnh | Chặn | Chưa có ảnh đóng gói thì không giao cho vận chuyển được | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng |
| PP-20b | Đúng | Huỷ phiếu: phiếu Đã huỷ, đơn vị trở lại kho | ❌ Không đạt | Tồn trong kho trước 3, sau khi huỷ 4 |
| RK-05a | Đúng | Thêm ảnh đóng gói thì nút "Giao cho vận chuyển" mở khoá (BR-23) | ✅ Đạt | Đã tải ảnh; nút bấm được |
| RK-05f | Chặn | Giao khi chưa có mã vận đơn bị chặn, có báo lý do | ✅ Đạt | Nhập mã vận đơn trước khi giao cho đơn vị vận chuyển. (PX-0017 needs its tracking number before it ships)
Sao chép. Nút "Giao cho vận chuyển" không báo trước là thiếu mã vận đơn; phiếu đi "Tài xế riêng" vẫn bị đòi mã vận đơn |
| RK-05b | Đúng | Phiếu đi hết Giao cho vận chuyển → Đang giao → Đã giao | ✅ Đạt | PX-0017: Giao cho vận chuyển → Đang giao → Đã giao |
| RK-05c | Số liệu | Lịch sử thao tác của phiếu ghi đủ từng bước, có người làm | ✅ Đạt | Lịch sử Thêm đơn vị bởi Khang 42 giây trước 53460000000000000000001D Tạo phiếu bởi Khang 42 giây trước Đã thêm ảnh/video đóng gói bởi Khang 39 giây trước photo Sửa thông tin bởi Khang 26 giây trước mã vận đơn Giao cho vậ |
| RK-05d | Số liệu | Sau khi Đã giao: món "Đã rời kho", tồn trong kho −1, lịch sử thẻ có dòng gửi đi | ✅ Đạt | Trạng thái: Đã rời kho; trong kho 8 → 7; lịch sử: Đã trả về thương hiệu / Đã gửi qua vận chuyển / Đưa vào phiếu vận chuyển |
| RK-05e | Số liệu | Nhật ký ra / vào kho có dòng "Gửi vận chuyển" −1 | ✅ Đạt | 17:29 14 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …0000001D Gửi vận chuyển Kho Lucky → PX-0017 −1 8 → 7 Khang |
| RK-03a | Chặn | Tiêu hủy khi chưa ghi lý do: bị chặn | ✅ Đạt | Nút Xác nhận khoá |
| RK-03b | Quyền | PIC phụ không tự tiêu hủy được (quyết định trả brand / thanh lý / hủy là của PIC chính) | ❌ Không đạt | PIC phụ tiêu hủy được: trạng thái Đã tiêu hủy, trong kho 6 → 5 |
| RK-03c | Số liệu | Tiêu hủy: tồn −1, lịch sử thẻ và nhật ký ra / vào kho có dòng Tiêu hủy (PC-53) | ✅ Đạt | Lịch sử: Đã tiêu hủy / Đã thêm đơn vị; nhật ký: 17:31 14 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …0000001B Tiêu hủy Kho Lucky → Tiêu hủy −1 6 → 5 Khang |
| RK-07 | Chặn | Món đã rời kho không còn trong "Đơn vị của tôi" đang trong kho, không mang ra studio / cho mượn được | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness MÃ TẠO 53460000000000000000001A Event Đã rời kho · Thanh lý Kho Lucky LUCKY Khang –  |
| MF-02 | Đúng | PIC phụ thấy phiếu "Từ chối", có người từ chối và lý do | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove bị từ chối TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 17:32 14 thg 12 00:00 21 thg 12 Phung 17:32 14 thg 12 Từ chối: TEST-AUTO: Q |
| MF-05 | Đúng | Huỷ phiếu đã duyệt (chưa bàn giao): phiếu "đã huỷ" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove đã huỷ TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 17:33 14 thg 12 00: |
| MF-07 | Đúng | Báo thất lạc: món "Thất lạc", trong kho −1, ô Thất lạc +1, lịch sử có dòng | ✅ Đạt | Trạng thái Thất lạc; trong kho 4 → 3; Thất lạc 0 → 1; lịch sử: Đã báo thất lạc / Người mượn đã trả → Kho Lucky |
| MF-09 | Đúng | Báo đã tìm thấy: món về Trong kho, tồn +1, lịch sử ghi "tìm thấy" | ✅ Đạt | Trạng thái Trong kho; trong kho 3 → 4; lịch sử: Đã tìm thấy → Kho Lucky / Đã báo thất lạc |
| DM-02 | Đúng | PIC phụ thấy mục mới ngay ở form nhập hàng | ✅ Đạt | Có |

## Dữ liệu đã ghi lên staging trong lần chạy này

| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |
|---|---|---|---|---|
| 17:18:10 | khang | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 17:18:39 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 17:18:52 | khang | Mang về từ studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 17:19:32 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 17:20:01 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 17:21:18 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000019), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 17:21:28 | khang | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 17:21:40 | khang | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 17:21:57 | khang | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 17:22:23 | khang | Tạo phiếu vận chuyển | Trả brand, 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000019), Tài xế riêng | Huỷ phiếu ở bước sau |
| 17:22:27 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0016 | (đây là bước hoàn tác) |
| 17:23:13 | admin | Sửa đơn vị | Mã vận đơn nhận của 534600000000000000000019 → TEST-AUTO-1412-1723 | Giữ lại (chỉ là dữ liệu TEST-AUTO) |
| 17:23:35 | admin | Sửa đơn vị | Món 000019: ngày mở (xoá), HSD 03/01/2027, PAO | Trả về giá trị cũ ở bước cuối |
| 17:24:03 | admin | Sửa đơn vị | Món 000019: HSD 13/12/2026 | Trả về giá trị cũ ở bước cuối |
| 17:24:23 | admin | Sửa đơn vị | Món 000019: ngày mở 14/11/2026, HSD 31/12/2027, PAO 2 MONTH | Trả về giá trị cũ ở bước cuối |
| 17:24:44 | admin | Sửa đơn vị | Món 000019: PAO 12 MONTH | Trả về giá trị cũ ở bước cuối |
| 17:25:05 | admin | Sửa đơn vị | Món 000019: PAO 15 DAY | Trả về giá trị cũ ở bước cuối |
| 17:25:25 | admin | Sửa đơn vị | Món 000019: ngày mở 19/12/2026 · ngày mở ở tương lai | Trả về giá trị cũ ở bước cuối |
| 17:25:49 | admin | Sửa đơn vị | Món 000019: ngày mở (xoá), PAO 6 MONTH · có PAO nhưng không có ngày mở | Trả về giá trị cũ ở bước cuối |
| 17:26:14 | admin | Sửa đơn vị | Món 000019: ngày mở (xoá), PAO, ngày nhận lùi 3 tháng, ngày 4 · ngày nhận lùi ~100 ngày | Trả về giá trị cũ ở bước cuối |
| 17:26:52 | admin | Sửa đơn vị | Món 000019: ngày mở (xoá), HSD 31/12/2027, PAO, ngày nhận → hôm nay · trả về như cũ | Trả về giá trị cũ ở bước cuối |
| 17:27:33 | khang | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 17:27:54 | khang | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 17:28:15 | khang | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 17:28:36 | khang | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 17:28:45 | khang | Dành món cho bộ rời kho | Món 00001D: giao thật trả brand | Món này sẽ rời kho vĩnh viễn |
| 17:28:45 | khang | Dành món cho bộ rời kho | Món 00001C: xuất tặng / tiêu hao | Món này sẽ rời kho vĩnh viễn |
| 17:28:45 | khang | Dành món cho bộ rời kho | Món 00001B: tiêu hủy | Món này sẽ rời kho vĩnh viễn |
| 17:28:45 | khang | Dành món cho bộ rời kho | Món 00001A: thanh lý | Món này sẽ rời kho vĩnh viễn |
| 17:29:01 | khang | Tạo phiếu vận chuyển | PX-0017 Trả brand, món 00001D | Giao thật ở bước sau: KHÔNG hoàn tác |
| 17:29:05 | khang | Thêm ảnh đóng gói | PX-0017: ảnh test anh-dong-goi-TEST-AUTO.png | — |
| 17:29:17 | khang | Sửa phiếu vận chuyển | PX-0017: Mã vận đơn TEST-AUTO-VD-PX-0017 | — |
| 17:29:25 | khang | Phiếu PX-0017: Giao cho vận chuyển | Món 00001D | KHÔNG hoàn tác được |
| 17:29:32 | khang | Phiếu PX-0017: Đang giao | Món 00001D | KHÔNG hoàn tác được |
| 17:29:40 | khang | Phiếu PX-0017: Đã giao | Món 00001D | KHÔNG hoàn tác được |
| 17:30:32 | lucky | Xuất kho (Tặng / tiêu hao) | Món 00001C | KHÔNG hoàn tác được (thử "Trả về kho" ở RK-04) |
| 17:31:17 | khang | Tiêu hủy | Món 00001B | KHÔNG hoàn tác được |
| 17:31:53 | lucky | Xuất kho (Thanh lý) | Món 00001A | KHÔNG hoàn tác được (thử "Trả về kho" ở RK-04) |
| 17:32:30 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000019), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 17:32:43 | phung | Từ chối yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử, món 000019 | Phiếu kết thúc, món vẫn trong kho |
| 17:33:07 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000019), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 17:33:22 | phung | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Khang huỷ phiếu ở bước sau |
| 17:33:31 | khang | Huỷ phiếu mượn đã duyệt | Phiếu của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 17:34:01 | khang | Báo thất lạc | Món 000013 | Báo đã tìm thấy ở bước sau |
| 17:34:31 | khang | Báo đã tìm thấy | Món 000013 | (đây là bước hoàn tác) |
| 17:35:05 | lucky | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 17:35:20 | lucky | Mang về từ studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 17:35:42 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), hạn trả 21/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 17:35:55 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 17:36:11 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 17:36:36 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 17:37:16 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử | Xoá ở bước cuối |
| 17:37:44 | admin | Sửa Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử → TEST-AUTO Mục đích kiểm thử (đã sửa) | Xoá ở bước cuối |
| 17:37:51 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử (đã sửa) | (đây là bước hoàn tác) |

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Harness không xoá, tiêu huỷ hay thanh lý gì.
