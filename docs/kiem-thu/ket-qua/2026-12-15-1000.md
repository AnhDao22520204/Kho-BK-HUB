# Kết quả test staging BK HUB · 15/12/2026 10:00

- Bản build staging: `index-C7eGKNbO.js`
- Chế độ: chỉ xem + có ghi dữ liệu TEST-AUTO
- Thời gian chạy: 1022 giây
- Tổng: **75** trường hợp · Đạt **61** · Không đạt **8** · Cần xem **6**

> **Lưu ý:** lượt này chạy trùng lúc thử script bằng cùng tài khoản Khang, nên số liệu chỉ để tham khảo.

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## So với lần chạy trước

- Lỗi mới: PP-18 / khang, LS-03 / admin
- Đã được sửa: PC-56 / lucky, PP-24a / khang, MF-12d / lucky

## Admin

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| AD-80 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 6; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 6; Tồn kho › ô Đang trong kho = 6 |
| AD-81 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 4; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 4 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 17 + 45 − 54 − 2 = 6; trang ghi Tồn cuối 6 |
| LS-01 | Số liệu | Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39) | ❌ Không đạt | Món 000013: 4 dòng mới; thiếu: Cho mượn, Nhận trả. Yêu cầu mượn theo sản phẩm; lúc bàn giao đã chọn một thẻ khác của cùng sản phẩm (xem PC-36*), nên dòng cho mượn nằm ở thẻ kia<br>**Cách test:** Làm đủ ra studio, về kho, cho mượn, nhận trả, vào phiếu rồi huỷ với cùng một món; xem Lịch sử thẻ của món đó.<br>**Đúng ra:** Mỗi bước một dòng, có người và giờ. Nếu lúc bàn giao chọn thẻ khác của cùng sản phẩm thì dòng cho mượn nằm ở thẻ kia, đó là đúng. |
| ST-06 | Số liệu | Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1" | ⚠️ Cần xem | Không có dòng luân chuyển: chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới<br>**Cách test:** Chuyển món Stu 3 → Stu 1 (nút sửa ở trang Xuất studio), rồi xem Lịch sử thẻ của món.<br>**Đúng ra:** Có dòng ghi rõ "Stu 3 → Stu 1". Hiện chỉ ghi "Đã đưa lên studio → Stu 1", không biết chuyển từ đâu (G4). |
| LS-02 | Số liệu | Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40) | ✅ Đạt | studio-checkouts: 10 dòng, loans: 1 dòng, shipments: 13 dòng |
| LS-03 | Số liệu | Nhật ký thao tác ghi giá trị cũ → mới khi sửa (FR-40) | ❌ Không đạt | Dòng "update" chỉ ghi tên chức năng và mã, không có giá trị cũ → mới<br>**Cách test:** Sửa một trường của đơn vị, rồi xem Nhật ký thao tác (Admin).<br>**Đúng ra:** Dòng sửa ghi giá trị cũ → mới. Hiện trang này chỉ có tên chức năng và mã; giá trị cũ → mới chỉ xem được ở mục Lịch sử chỉnh sửa của từng đơn vị (G5). |
| LS-04 | Số liệu | Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40) | ✅ Đạt | Lịch sử chỉnh sửa Admin 09:51 15 thg 12 Mã vận đơn TEST-AUTO-1412-1612 → TEST-AUTO-1512-0951 Admin 16:21 14 thg 12 Ngày nhận 2026-09-04T08:23:00.000Z → 2026-12- |
| CB-01 | Đúng | HSD còn 20 ngày (mốc cận date 90): hiện ở Sắp hết hạn, "Còn 20 ngày" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000013 Kho Lucky LUCKY 14 thg 11, 2026 04 thg 1, 2027 Còn 20 ngày |
| CB-02 | Quyền | PIC phụ (Khang) cũng thấy cảnh báo của món thuộc kho mình | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000013 Kho Lucky LUCKY 14 thg 11, 2026 04 thg  |
| CB-03 | Biên | HSD đã qua (hôm qua): vẫn hiện, ghi rõ đã quá hạn | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000013 Kho Lucky LUCKY 14 thg 11, 2026 14 thg 12, 2026 Hết hạn 1 ngày trước |
| CB-04 | Đúng | Mở bao bì 30 ngày trước, PAO 2 tháng (HSD còn 1 năm): hạn thực ~30 ngày nên phải hiện Sắp hết hạn, có cột Ngày mở | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 534600000000000000000013 Kho Lucky LUCKY 15 thg 11, 2026 PAO 2 tháng 31 thg 12, 2027 Sau mở: 15 thg 1, 2027 Còn |
| CB-05 | Biên | Mở 30 ngày trước, PAO 12 tháng: hạn thực ~11 tháng, không cảnh báo | ✅ Đạt | Không cảnh báo |
| CB-06 | Biên | Mở 30 ngày trước, PAO 15 ngày: đã quá hạn sau mở, phải hiện | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 534600000000000000000013 Kho Lucky LUCKY 15 thg 11, 2026 PAO 15 ngày 31 thg 12, 2027 Sau mở: 30 thg 11, 2026 Hế |
| CB-07 | Chặn | Ngày mở bao bì ở tương lai: bị chặn | ✅ Đạt | không có thông báo; giá trị đã lưu: 15 thg 11, 2026 |
| CB-08 | Biên | Có PAO mà không có ngày mở: không tính hạn sau mở, không cảnh báo | ✅ Đạt | Lưu được; không cảnh báo |
| CB-09 | Đúng | Ngày nhận lùi ~100 ngày (mốc cam 90): hiện ở Lưu kho lâu | ⚠️ Cần xem | Không hiện: Lưu kho lâu tính theo "Lên kệ từ" (lần cuối món về kệ), không theo Ngày nhận. Món nhận từ 3 tháng trước nhưng vừa đi live về sẽ không bị cảnh báo: cần nhóm chốt cách tính<br>**Cách test:** Admin sửa Ngày nhận của món lùi 100 ngày, xem Cần chú ý › Lưu kho lâu.<br>**Đúng ra:** Cần nhóm chốt: tính từ Ngày nhận hay từ lần cuối món về kệ. Hiện tính theo lần cuối về kệ (G17). |
| CB-10 | Số liệu | Lọc "Không di chuyển 30 ngày": chỉ ra món đã nằm kệ từ 30 ngày, cột "Đã lưu" đúng | ✅ Đạt | 3 món, đã lưu [61] ngày |
| CB-11 | Biên | Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12) | ⚠️ Cần xem | Không thấy mốc 1 năm trong trang Cần chú ý và Cấu hình (chỉ có cam, đỏ)<br>**Cách test:** Admin xem Cấu hình cảnh báo và trang Cần chú ý.<br>**Đúng ra:** Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12). Hiện chỉ có mốc cam và đỏ. |
| CB-12 | Quyền | PIC phụ (Khang) chỉ thấy hàng lưu kho lâu của Kho Lucky | ✅ Đạt | Thấy: chỉ Kho Lucky hoặc không có món |
| CB-13 | Đúng | Xoá Ngày mở bao bì (nút "Xoá ngày") rồi Lưu: ngày mở bị xoá | ❌ Không đạt | Còn lại: 15 thg 11, 2026. Ô trống trên form nhưng lệnh lưu (PATCH /api/v1/units/…) không gửi trường ngày mở, nên không xoá được<br>**Cách test:** Admin mở sửa đơn vị có Ngày mở bao bì, bấm "Xoá ngày", Lưu, mở lại.<br>**Đúng ra:** Ngày mở trống. Hiện ngày cũ vẫn còn (G18). |
| CB-00 | Đúng | Trả món về giá trị cũ: hết cảnh báo | ✅ Đạt | Đã sạch |
| DM-01 | Đúng | Thêm một Mục đích sử dụng mới | ✅ Đạt | Có trong danh sách |
| DM-03 | Chặn | Thêm trùng tên mục đã có ("Event"): bị chặn, có báo | ✅ Đạt | Đã có nhãn khác trùng tên. (A label named Event already exists)SAMPLE_LABEL_NAME_TAKEN |
| DM-04 | Đúng | Sửa tên Mục đích sử dụng | ✅ Đạt | Đã đổi tên |
| DM-05 | Đúng | Xoá Mục đích sử dụng không còn dùng | ✅ Đạt | Đã xoá |

## Quản kho (phung)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| QK-03 | Quyền | Quản kho không vào được Cấu hình, Nhân sự, Nhập file, Lý do xuất kho | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import, /panel/samples/exit-reasons |
| QK-08 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 6; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 6; Tồn kho › ô Đang trong kho = 6 |
| QK-09 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 4; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 4 |
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 17 + 45 − 54 − 2 = 6; trang ghi Tồn cuối 6 |
| MF-01 | Quyền | Quản kho từ chối được phiếu mượn (chốt 04/12: ai cũng duyệt / từ chối được) | ✅ Đạt | Đã từ chối. Hộp thoại ghi "Từ chối yêu cầu mượn 5dd192a3-9468-…?": hiện mã UUID khó hiểu thay vì tên / mã phiếu |
| MF-03 | Số liệu | Món của phiếu bị từ chối vẫn Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-06 | Số liệu | Huỷ xong: món trở lại Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-08 | Đúng | Quản kho thấy món thất lạc ở Tổng quan / Cần chú ý | ✅ Đạt | Tổng quan: 1 thẻ thất lạc |
| MF-15 | Đúng | Xuất Excel Tồn kho (Quản kho): có dữ liệu cả 3 kho | ✅ Đạt | 132 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky', 'Kho Mit'] |

## PIC chính (lucky)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PC-05 | Quyền | PIC chính không vào được Cấu hình, Nhân sự | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team |
| PC-06 | Quyền | PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận) | ✅ Đạt | Bị chặn đúng ở: /head |
| PC-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PC-02 | Quyền | Trang Tồn kho (/staff/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PC-56 | Số liệu | Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 5; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 5 (trong đó 4 món không có thẻ RFID) |
| PC-57 | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Tồn kho › ô Đã xuất, chưa về = 3; Tồn kho › dòng "Trong các lượt xuất: … chưa về" = 10<br>**Vì sao lần này:** lượt này còn dùng phép so cũ, hai số khác nghĩa nên chấm nhầm.<br>**Cách test:** Mở trang Tồn kho, xem dải "Trong 30 ngày qua".<br>**Đúng ra:** Không còn dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" (chốt bỏ 15/12). "Chưa về" ở đó tính cả món đã xuất hẳn nên lệch với ô "Đã xuất, chưa về" (G23). |
| PC-58 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 14 + 41 − 51 − 2 = 2; trang ghi Tồn cuối 2 |
| MF-04 | Biên | Hai người cùng duyệt một phiếu: người thứ hai không duyệt chồng được, phiếu chỉ ghi một người duyệt | ✅ Đạt | Trang của Lucky tự cập nhật sang "đã duyệt" khi chưa tải lại: không còn nút Duyệt để bấm lần hai; người duyệt: Phung |
| MF-10 | Đúng | PIC chính mang ra studio: Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 4 → 3; Đã xuất chưa về 1 → 2 |
| MF-11 | Đúng | PIC chính mang về: Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 4, chưa về 1; sau khi mang về: 4, 1 |
| MF-12a | Đúng | PIC chính tạo yêu cầu mượn | ✅ Đạt | Mã đơn vị 534600000000000000000013; có phiếu của TEST-AUTO Người mượn kiểm thử |
| MF-12b | Quyền | PIC chính tự duyệt phiếu mình tạo | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| MF-12c | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| MF-12d | Đúng | Bàn giao: ô "Chọn đơn vị" chỉ có thẻ của đúng sản phẩm trong yêu cầu | ✅ Đạt | 3 thẻ để chọn, đều của sản phẩm TEST-AUTO; đã chọn TEST-AUTO Sản phẩm kiểm thử ha (thẻ quét lúc yêu cầu …000013). Góp ý G3: nên chọn sẵn thẻ đã quét |
| MF-13 | Đúng | PIC chính nhận trả: Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 3 → 4 |
| MF-14 | Quyền | Xuất Excel Tồn kho (PIC chính): chỉ có dữ liệu Kho Lucky (PC-64) | ✅ Đạt | 122 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky'] |

## PIC phụ (khang)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PP-02 | Quyền | PIC phụ không vào được trang Quản kho | ✅ Đạt | Bị chặn đúng ở: /head |
| PP-03 | Quyền | PIC phụ không vào được Cấu hình, Nhân sự, Nhập file | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import |
| PP-07 | Quyền | PIC phụ không tạo được sản phẩm | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new |
| PP-06 | Quyền | PIC phụ không mở được "Nhân viên của tôi" / không có nút Thêm | ❌ Không đạt | Vào được và có nút Thêm<br>**Cách test:** Đăng nhập Khang, mở trang Nhân viên của tôi.<br>**Đúng ra:** PIC phụ không vào được hoặc không có nút Thêm. Hiện vào được và có nút Thêm (G6). |
| PP-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PP-05 | Quyền | Trang Tồn kho (/panel/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PP-24a | Số liệu | Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 5; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 5 (trong đó 4 món không có thẻ RFID) |
| PP-24b | Số liệu | Tồn kho: "Đã xuất, chưa về" khớp "Trong các lượt xuất: … chưa về" | ❌ Không đạt | Tồn kho › ô Đã xuất, chưa về = 3; Tồn kho › dòng "Trong các lượt xuất: … chưa về" = 10<br>**Vì sao lần này:** lượt này còn dùng phép so cũ, hai số khác nghĩa nên chấm nhầm.<br>**Cách test:** Mở trang Tồn kho, xem dải "Trong 30 ngày qua".<br>**Đúng ra:** Không còn dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" (chốt bỏ 15/12). "Chưa về" ở đó tính cả món đã xuất hẳn nên lệch với ô "Đã xuất, chưa về" (G23). |
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 14 + 41 − 51 − 2 = 2; trang ghi Tồn cuối 2 |
| PP-16a | Đúng | Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 2 → 1; Đã xuất chưa về 3 → 4 |
| PP-16b | Đúng | Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 2, chưa về 3; sau khi mang về: 2, 3 |
| ST | Lỗi chạy | tour không chạy hết | ⚠️ Cần xem | Locator.click: Timeout 30000ms exceeded. ([ảnh](anh/loi-tour-khang.png))<br>**Vì sao lần này:** script tự dừng, không phải lỗi hệ thống. Đã sửa, chạy riêng 15/12 thì hết cả bộ. |
| PP-17a | Đúng | Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt | ✅ Đạt | Mã đơn vị 534600000000000000000013; có phiếu của TEST-AUTO Người mượn kiểm thử |
| PP-18 | Quyền | PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được) | ❌ Không đạt | Trạng thái sau khi duyệt: TEST-AUTO Sản phẩm kiểm thử harness · Dove chờ duyệt TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO:<br>**Cách test:** Đăng nhập Khang, tạo yêu cầu mượn, bấm Duyệt ở phiếu đó.<br>**Đúng ra:** Phiếu chuyển sang Đã duyệt (chốt 04/12: ai cũng duyệt được). |
| PP-17b | Lỗi chạy | loan_handover không chạy hết | ⚠️ Cần xem | Locator.click: Timeout 30000ms exceeded. ([ảnh](anh/loi-loan_handover-khang.png)) |
| PP-17c | Lỗi chạy | loan_return không chạy hết | ⚠️ Cần xem | Locator.click: Timeout 30000ms exceeded. ([ảnh](anh/loi-loan_return-khang.png)) |
| PP-20a | Đúng | Tạo phiếu vận chuyển Trả brand: phiếu ở trạng thái Đang chuẩn bị | ✅ Đạt | Phiếu PX-0020 |
| BR-ảnh | Chặn | Chưa có ảnh đóng gói thì không giao cho vận chuyển được | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng |
| PP-20b | Đúng | Huỷ phiếu: phiếu Đã huỷ, đơn vị trở lại kho | ❌ Không đạt | Tồn trong kho trước 3, sau khi huỷ 4<br>**Ví dụ dễ hiểu:** có 4 món, 3 món **trên kệ** trong kho và 1 món (…013) **đang ở studio**. Hệ thống đếm "Đang trong kho" = **3**, đúng.<br>• **Đã làm gì:** lấy món …013 đang ở studio, cho vào phiếu vận chuyển, rồi **huỷ phiếu**.<br>• **Đúng ra:** huỷ phiếu là coi như chưa làm gì. Món …013 vẫn ở studio, trong kho vẫn là **3**.<br>• **Hệ thống lại làm:** huỷ xong, coi món …013 đã về kho, đếm thành **4**. Trên kệ thật vẫn chỉ có 3 món.<br>**Kết luận:** có 2 trường hợp.<br>• Món đang **trong kho**, tạo phiếu rồi huỷ: số không đổi (4 → 4). Hệ thống **đúng** ✅<br>• Món đang **ở studio**, tạo phiếu rồi huỷ: số tăng sai (3 → 4). Hệ thống **sai** ❌, dev cần sửa. Lỗi này ghi ở dòng ST-13.<br>**Cách test:** (1) Tồn kho: ghi số ở ô Đang trong kho. (2) Vận chuyển → Tạo phiếu, quét món **đang trong kho**, lý do Trả brand, Tài xế riêng, bấm Tạo phiếu. (3) Bấm Huỷ phiếu, không bấm Giao cho vận chuyển. (4) Xem lại ô Đang trong kho.<br>**Đúng ra:** Phiếu ghi "Đã huỷ", số ở bước 4 bằng bước 1. Nếu món đang ở studio trước khi tạo phiếu thì số tăng 1 do lỗi G12 (xem ST-13). |
| MF-02 | Đúng | PIC phụ thấy phiếu "Từ chối", có người từ chối và lý do | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove bị từ chối TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 09:47 15 thg 12 00:00 22 thg 12 Phung 09:55 15 thg 12 Từ chối: TEST-AUTO: Q |
| MF-05 | Đúng | Huỷ phiếu đã duyệt (chưa bàn giao): phiếu "đã huỷ" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove đã huỷ TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 09:56 15 thg 12 00: |
| MF-07 | Đúng | Báo thất lạc: món "Thất lạc", trong kho −1, ô Thất lạc +1, lịch sử có dòng | ✅ Đạt | Trạng thái Thất lạc; trong kho 4 → 3; Thất lạc 0 → 1; lịch sử: Đã báo thất lạc / Bỏ khỏi phiếu vận chuyển → Kho Lucky |
| MF-09 | Đúng | Báo đã tìm thấy: món về Trong kho, tồn +1, lịch sử ghi "tìm thấy" | ✅ Đạt | Trạng thái Trong kho; trong kho 3 → 4; lịch sử: Đã tìm thấy → Kho Lucky / Đã báo thất lạc |
| DM-02 | Đúng | PIC phụ thấy mục mới ngay ở form nhập hàng | ✅ Đạt | Có |

## Dữ liệu đã ghi lên staging trong lần chạy này

| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |
|---|---|---|---|---|
| 09:45:30 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 09:45:43 | khang | Mang về từ studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 09:46:22 | khang | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 09:47:53 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 09:48:06 | khang | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 09:49:52 | khang | Tạo phiếu vận chuyển | Trả brand, 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), Tài xế riêng | Huỷ phiếu ở bước sau |
| 09:49:56 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0020 | (đây là bước hoàn tác) |
| 09:51:07 | admin | Sửa đơn vị | Mã vận đơn nhận của 534600000000000000000013 → TEST-AUTO-1512-0951 | Giữ lại (chỉ là dữ liệu TEST-AUTO) |
| 09:51:33 | admin | Sửa đơn vị | Món 000013: ngày mở (xoá), HSD 04/01/2027, PAO | Trả về giá trị cũ ở bước cuối |
| 09:52:19 | admin | Sửa đơn vị | Món 000013: HSD 14/12/2026 | Trả về giá trị cũ ở bước cuối |
| 09:52:40 | admin | Sửa đơn vị | Món 000013: ngày mở 15/11/2026, HSD 31/12/2027, PAO 2 MONTH | Trả về giá trị cũ ở bước cuối |
| 09:53:01 | admin | Sửa đơn vị | Món 000013: PAO 12 MONTH | Trả về giá trị cũ ở bước cuối |
| 09:53:20 | admin | Sửa đơn vị | Món 000013: PAO 15 DAY | Trả về giá trị cũ ở bước cuối |
| 09:53:41 | admin | Sửa đơn vị | Món 000013: ngày mở 20/12/2026 · ngày mở ở tương lai | Trả về giá trị cũ ở bước cuối |
| 09:54:03 | admin | Sửa đơn vị | Món 000013: ngày mở (xoá), PAO 6 MONTH · có PAO nhưng không có ngày mở | Trả về giá trị cũ ở bước cuối |
| 09:54:27 | admin | Sửa đơn vị | Món 000013: ngày mở (xoá), PAO, ngày nhận lùi 3 tháng, ngày 4 · ngày nhận lùi ~100 ngày | Trả về giá trị cũ ở bước cuối |
| 09:55:06 | admin | Sửa đơn vị | Món 000013: ngày mở (xoá), HSD 31/12/2027, PAO, ngày nhận → hôm nay · trả về như cũ | Trả về giá trị cũ ở bước cuối |
| 09:55:45 | phung | Từ chối yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử, món 000018 | Phiếu kết thúc, món vẫn trong kho |
| 09:56:08 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 09:56:23 | phung | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Khang huỷ phiếu ở bước sau |
| 09:56:31 | khang | Huỷ phiếu mượn đã duyệt | Phiếu của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 09:57:01 | khang | Báo thất lạc | Món 000013 | Báo đã tìm thấy ở bước sau |
| 09:57:31 | khang | Báo đã tìm thấy | Món 000013 | (đây là bước hoàn tác) |
| 09:58:05 | lucky | Mang ra studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness → Stu 3 | Mang về ngay ở bước sau |
| 09:58:19 | lucky | Mang về từ studio | 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 09:58:35 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 09:58:44 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 09:58:56 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 09:59:12 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 09:59:38 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử | Xoá ở bước cuối |
| 09:59:58 | admin | Sửa Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử → TEST-AUTO Mục đích kiểm thử (đã sửa) | Xoá ở bước cuối |
| 10:00:05 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử (đã sửa) | (đây là bước hoàn tác) |

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Harness không xoá, tiêu huỷ hay thanh lý gì.
