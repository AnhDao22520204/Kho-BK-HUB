# Kết quả test staging BK HUB · 15/12/2026 10:21

- Bản build staging: `index-C7eGKNbO.js`
- Chế độ: chỉ xem + có ghi dữ liệu TEST-AUTO
- Thời gian chạy: 1179 giây
- Tổng: **93** trường hợp · Đạt **79** · Không đạt **6** · Cần xem **8**

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## So với lần chạy trước

- Lỗi mới: không có. ST-12a, ST-13, ST-06b là lỗi đã biết từ 14/12; các lượt trước không chấm được vì bộ ST dừng giữa chừng
- Đã được sửa: PP-18 / khang, PP-20b / khang, LS-01 / admin

## Admin

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| AD-80 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 8; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 8; Tồn kho › ô Đang trong kho = 8 |
| AD-81 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 2; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 2 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 17 + 53 − 60 − 2 = 8; trang ghi Tồn cuối 8 |
| LS-01 | Số liệu | Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39) | ✅ Đạt | Món 000018: 10 dòng mới; thiếu: không |
| ST-06 | Số liệu | Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1" | ⚠️ Cần xem | Không có dòng luân chuyển: chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới<br>**Cách test:** Chuyển món Stu 3 → Stu 1 (nút sửa ở trang Xuất studio), rồi xem Lịch sử thẻ của món.<br>**Đúng ra:** Có dòng ghi rõ "Stu 3 → Stu 1". Hiện chỉ ghi "Đã đưa lên studio → Stu 1", không biết chuyển từ đâu (G4). |
| LS-02 | Số liệu | Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40) | ✅ Đạt | studio-checkouts: 9 dòng, loans: 5 dòng, shipments: 10 dòng |
| LS-03 | Số liệu | Nhật ký thao tác ghi giá trị cũ → mới khi sửa (FR-40) | ❌ Không đạt | Dòng "update" chỉ ghi tên chức năng và mã, không có giá trị cũ → mới<br>**Cách test:** Sửa một trường của đơn vị, rồi xem Nhật ký thao tác (Admin).<br>**Đúng ra:** Nhìn vào là biết ai sửa gì. **Ví dụ:** Admin đổi hạn sử dụng từ 31/12/2027 thành 04/01/2027 thì nhật ký phải ghi "31/12/2027 → 04/01/2027". Hiện chỉ ghi có người sửa và mã kỹ thuật; muốn biết sửa gì phải mở từng món, xem Lịch sử chỉnh sửa (G5). |
| LS-04 | Số liệu | Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40) | ✅ Đạt | Lịch sử chỉnh sửa Admin 10:12 15 thg 12 Mã vận đơn TEST-AUTO-1412-1647 → TEST-AUTO-1512-1012 Admin 16:51 14 thg 12 Ngày nhận 2026-09-04T09:41:00.000Z → 2026-12- |
| CB-01 | Đúng | HSD còn 20 ngày (mốc cận date 90): hiện ở Sắp hết hạn, "Còn 20 ngày" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000018 Kho Lucky LUCKY 14 thg 11, 2026 04 thg 1, 2027 Còn 20 ngày |
| CB-02 | Quyền | PIC phụ (Khang) cũng thấy cảnh báo của món thuộc kho mình | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000018 Kho Lucky LUCKY 14 thg 11, 2026 04 thg  |
| CB-03 | Biên | HSD đã qua (hôm qua): vẫn hiện, ghi rõ đã quá hạn | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000018 Kho Lucky LUCKY 14 thg 11, 2026 14 thg 12, 2026 Hết hạn 1 ngày trước |
| CB-04 | Đúng | Mở bao bì 30 ngày trước, PAO 2 tháng (HSD còn 1 năm): hạn thực ~30 ngày nên phải hiện Sắp hết hạn, có cột Ngày mở | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 534600000000000000000018 Kho Lucky LUCKY 15 thg 11, 2026 PAO 2 tháng 31 thg 12, 2027 Sau mở: 15 thg 1, 2027 Còn |
| CB-05 | Biên | Mở 30 ngày trước, PAO 12 tháng: hạn thực ~11 tháng, không cảnh báo | ✅ Đạt | Không cảnh báo |
| CB-06 | Biên | Mở 30 ngày trước, PAO 15 ngày: đã quá hạn sau mở, phải hiện | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 534600000000000000000018 Kho Lucky LUCKY 15 thg 11, 2026 PAO 15 ngày 31 thg 12, 2027 Sau mở: 30 thg 11, 2026 Hế |
| CB-07 | Chặn | Ngày mở bao bì ở tương lai: bị chặn | ✅ Đạt | không có thông báo; giá trị đã lưu: 15 thg 11, 2026 |
| CB-08 | Biên | Có PAO mà không có ngày mở: không tính hạn sau mở, không cảnh báo | ✅ Đạt | Lưu được; không cảnh báo |
| CB-09 | Đúng | Ngày nhận lùi ~100 ngày (mốc cam 90): hiện ở Lưu kho lâu | ⚠️ Cần xem | Không hiện: Lưu kho lâu tính theo "Lên kệ từ" (lần cuối món về kệ), không theo Ngày nhận. Món nhận từ 3 tháng trước nhưng vừa đi live về sẽ không bị cảnh báo: cần nhóm chốt cách tính<br>**Cách test:** Admin sửa Ngày nhận của món lùi 100 ngày, xem Cần chú ý › Lưu kho lâu.<br>**Đúng ra:** Cần nhóm chốt: tính từ Ngày nhận hay từ lần cuối món về kệ. Hiện tính theo lần cuối về kệ (G17). |
| CB-10 | Số liệu | Lọc "Không di chuyển 30 ngày": chỉ ra món đã nằm kệ từ 30 ngày, cột "Đã lưu" đúng | ✅ Đạt | 3 món, đã lưu [61] ngày |
| CB-11 | Biên | Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12) | ⚠️ Cần xem | Không thấy mốc 1 năm trong trang Cần chú ý và Cấu hình (chỉ có cam, đỏ)<br>**Cách test:** Admin xem Cấu hình cảnh báo và trang Cần chú ý.<br>**Đúng ra:** Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12). Hiện chỉ có mốc cam và đỏ. |
| CB-12 | Quyền | PIC phụ (Khang) chỉ thấy hàng lưu kho lâu của Kho Lucky | ✅ Đạt | Thấy: chỉ Kho Lucky hoặc không có món |
| CB-13 | Đúng | Xoá Ngày mở bao bì (nút "Xoá ngày") rồi Lưu: ngày mở bị xoá | ❌ Không đạt | Còn lại: 15 thg 11, 2026. Ô trống trên form nhưng lệnh lưu (PATCH /api/v1/units/…) không gửi trường ngày mở, nên không xoá được<br>**Cách test:** Admin mở sửa đơn vị có Ngày mở bao bì, bấm "Xoá ngày", Lưu, mở lại.<br>**Đúng ra:** Ngày mở trống. **Ví dụ:** lỡ điền ngày mở 15/11 cho hộp chưa mở, bấm xoá rồi Lưu, mở lại vẫn thấy 15/11 (G18). |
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
| QK-09 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 2; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 2 |
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 17 + 53 − 60 − 2 = 8; trang ghi Tồn cuối 8 |
| MF-01 | Quyền | Quản kho từ chối được phiếu mượn (chốt 04/12: ai cũng duyệt / từ chối được) | ✅ Đạt | Đã từ chối. Hộp thoại ghi "Từ chối yêu cầu mượn 5dd192a3-9468-…?": hiện mã UUID khó hiểu thay vì tên / mã phiếu |
| MF-03 | Số liệu | Món của phiếu bị từ chối vẫn Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-06 | Số liệu | Huỷ xong: món trở lại Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-08 | Đúng | Quản kho thấy món thất lạc ở Tổng quan / Cần chú ý | ✅ Đạt | Tổng quan: 1 thẻ thất lạc |
| MF-15 | Đúng | Xuất Excel Tồn kho (Quản kho): có dữ liệu cả 3 kho | ✅ Đạt | 146 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky', 'Kho Mit'] |

## PIC chính (lucky)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PC-05 | Quyền | PIC chính không vào được Cấu hình, Nhân sự | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team |
| PC-06 | Quyền | PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận) | ✅ Đạt | Bị chặn đúng ở: /head |
| PC-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PC-02 | Quyền | Trang Tồn kho (/staff/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PC-56 | Số liệu | Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 5; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 5 (trong đó 4 món không có thẻ RFID) |
| PC-57 | Đúng | Tồn kho: đã bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" | ⚠️ Cần xem | Dòng này vẫn còn trên staging, chờ bản có gỡ<br>**Cách test:** Mở trang Tồn kho, xem dải "Trong 30 ngày qua".<br>**Đúng ra:** Không còn dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" (chốt bỏ 15/12). "Chưa về" ở đó tính cả món đã xuất hẳn nên lệch với ô "Đã xuất, chưa về" (G23). |
| PC-58 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 14 + 49 − 57 − 2 = 4; trang ghi Tồn cuối 4 |
| MF-04 | Biên | Hai người cùng duyệt một phiếu: người thứ hai không duyệt chồng được, phiếu chỉ ghi một người duyệt | ✅ Đạt | Trang của Lucky tự cập nhật sang "đã duyệt" khi chưa tải lại: không còn nút Duyệt để bấm lần hai; người duyệt: Phung |
| MF-10 | Đúng | PIC chính mang ra studio: Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 4 → 3; Đã xuất chưa về 1 → 2 |
| MF-11 | Đúng | PIC chính mang về: Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 4, chưa về 1; sau khi mang về: 4, 1 |
| MF-12a | Đúng | PIC chính tạo yêu cầu mượn | ✅ Đạt | Mã đơn vị 534600000000000000000013; có phiếu của TEST-AUTO Người mượn kiểm thử |
| MF-12b | Quyền | PIC chính tự duyệt phiếu mình tạo | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| MF-12c | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| MF-12d | Đúng | Bàn giao: ô "Chọn đơn vị" chỉ có thẻ của đúng sản phẩm trong yêu cầu | ✅ Đạt | 3 thẻ để chọn, đều của sản phẩm TEST-AUTO; đã chọn TEST-AUTO Sản phẩm kiểm thử ha (thẻ quét lúc yêu cầu …000013). Góp ý G3: nên chọn sẵn thẻ đã quét |
| MF-13 | Đúng | PIC chính nhận trả: Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 3 → 4 |
| MF-14 | Quyền | Xuất Excel Tồn kho (PIC chính): chỉ có dữ liệu Kho Lucky (PC-64) | ✅ Đạt | 136 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky'] |

## PIC phụ (khang)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PP-02 | Quyền | PIC phụ không vào được trang Quản kho | ✅ Đạt | Bị chặn đúng ở: /head |
| PP-03 | Quyền | PIC phụ không vào được Cấu hình, Nhân sự, Nhập file | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import |
| PP-07 | Quyền | PIC phụ không tạo được sản phẩm | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new |
| PP-06 | Quyền | PIC phụ gõ thẳng link trang Nhân viên của tôi thì phải bị chặn (menu không có tab này là đúng) | ❌ Không đạt | Menu: không có tab Nhân viên (đúng). Gõ thẳng link: vẫn vào được và có nút Thêm<br>**Cách test:** (1) Đăng nhập Khang: menu không có tab Nhân viên, phần này **đúng**. (2) Dán link `sampleflow.trysyncore.xyz/staff/mine/staff` vào thanh địa chỉ, Enter.<br>**Đúng ra:** Bị đưa về Tổng quan, giống khi Khang mở `/head`. Hiện trang vẫn mở, bấm Thêm còn hiện danh sách người để chọn. Chưa bấm xác nhận nên chưa biết hệ thống có cho thêm thật không. Lỗi nhẹ: dùng bình thường không gặp, chỉ gặp khi biết link (G6). |
| PP-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PP-05 | Quyền | Trang Tồn kho (/panel/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PP-24a | Số liệu | Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 5; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 5 (trong đó 4 món không có thẻ RFID) |
| PP-24b | Đúng | Tồn kho: đã bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" | ⚠️ Cần xem | Dòng này vẫn còn trên staging, chờ bản có gỡ<br>**Cách test:** Mở trang Tồn kho, xem dải "Trong 30 ngày qua".<br>**Đúng ra:** Không còn dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" (chốt bỏ 15/12). "Chưa về" ở đó tính cả món đã xuất hẳn nên lệch với ô "Đã xuất, chưa về" (G23). |
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 14 + 49 − 57 − 2 = 4; trang ghi Tồn cuối 4 |
| PP-16a | Đúng | Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 4 → 3; Đã xuất chưa về 1 → 2 |
| PP-16b | Đúng | Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 4, chưa về 1; sau khi mang về: 4, 1 |
| ST-01 | Đúng | Mang 2 món ra Stu 3: cả 2 dòng Đang ở studio, vị trí Stu 3 | ✅ Đạt | 2/2 dòng ở Stu 3; trong kho 4 → 2 |
| ST-02 | Đúng | Chuyển B Stu 3 → Stu 1; A vẫn ở Stu 3 | ✅ Đạt | B: Stu 1; A: Stu 3 |
| ST-03 | Số liệu | Chuyển studio không đổi tồn kho | ✅ Đạt | Trong kho 2 → 2 |
| ST-04 | Số liệu | Ô lọc Vị trí studio đếm đúng: Stu 1 = 1, Stu 3 = 1 món TEST-AUTO trở lên | ✅ Đạt | Stu 1 1 món, Stu 2 0 món, Stu 3 1 món |
| ST-10 | Quyền | Quản kho (Phụng) thấy ngay B ở Stu 1 | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 |
| ST-05 | Đúng | Chuyển tiếp B Stu 1 → Stu 2 và đổi hạn mang về sang ngày mai | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Dove 534600000000000000000018 Stu 2 10:06 15 thg 12 Khang 00:00 16 thg 12  |
| ST-08 | Biên | Lưu lại Stu 2 → Stu 2 không sinh dòng lịch sử thừa | ✅ Đạt | Lịch sử thẻ 10 → 10 dòng |
| ST-09 | Biên | Đặt hạn mang về là hôm qua: B sang tab Quá hạn | ⚠️ Cần xem | Không thấy ở tab Quá hạn: form có thể không nhận ngày đã qua, hoặc tab chưa cập nhật. Cần thử tay<br>**Cách test:** Sửa dòng xuất studio, đặt hạn mang về là hôm qua, xem tab Quá hạn.<br>**Đúng ra:** Món hiện ở tab Quá hạn, hoặc form báo không nhận ngày đã qua. Cần thử tay để biết là trường hợp nào. |
| ST-12a | Chặn | Quét món đang ở Stu 3 vào phiếu Trả brand: hệ thống nhắc món đang ở studio | ❌ Không đạt | Thêm vào phiếu được; không nhắc gì về studio<br>**Cách test:** (1) Mang món ra Stu 3. (2) Vận chuyển → Tạo phiếu, quét món đó.<br>**Đúng ra:** Hệ thống nhắc "món đang ở Stu 3" và hỏi có giao thẳng từ studio không. Hiện không nhắc, còn tự ghi "Đã mang về từ studio → Kho Lucky" dù không ai bấm Mang về (G12, mức Cao). |
| ST-12b | Đúng | Tạo được phiếu Trả brand cho món đang ở studio | ✅ Đạt | Phiếu PX-0022 |
| ST-12c | Số liệu | Sau khi vào phiếu: món rời danh sách "Đang ở studio" và không bị đếm 2 lần | ✅ Đạt | Còn ở "Đang ở studio": không; trong kho 2 → 3, đã xuất chưa về 3 → 2 |
| ST-12d | Số liệu | Lịch sử thẻ ghi món đi thẳng từ studio vào phiếu vận chuyển | ✅ Đạt | Đưa vào phiếu vận chuyển / Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 3 |
| ST-13 | Đúng | Huỷ phiếu: món quay về đúng chỗ trước đó (Stu 3), không tự về kho | ❌ Không đạt | Sau khi huỷ, món ở kho: hệ thống đã tự ghi "mang về kho" lúc quét vào phiếu, dù món vẫn ở studio<br>**Cách test:** (1) Mang món ra Stu 3, ghi số ở ô Đang trong kho. (2) Tạo phiếu Trả brand cho món đó. (3) Bấm Huỷ phiếu, không bấm Giao. (4) Xem trạng thái món và ô Đang trong kho.<br>**Đúng ra:** Huỷ phiếu là coi như chưa làm gì. **Ví dụ:** 3 món trên kệ, 1 món ở studio, hệ thống đếm trong kho = **3**. Cho món ở studio vào phiếu rồi huỷ: món đó vẫn ở studio, trong kho vẫn phải là **3**. Hệ thống lại coi món đó đã về kho, đếm thành **4**, trong khi trên kệ thật chỉ có 3 món (G12, mức Cao). |
| ST-11 | Số liệu | Mang về B: nhật ký ra / vào kho ghi "Nhập lại kho" từ studio cuối (Stu 2) | ✅ Đạt | 10:09 15 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …00000018 Nhập lại kho Stu 2 → Kho Lucky +1 3 → 4 Khang |
| ST-11b | Số liệu | Nhật ký ra / vào kho có dòng cho các lần chuyển studio (Stu 3 → Stu 1 → Stu 2) | ⚠️ Cần xem | Không có dòng nào cho lần chuyển; chỉ có Đi live studio và Nhập lại kho<br>**Cách test:** Chuyển món Stu 3 → Stu 1 → Stu 2 → về kho, rồi xem Tồn kho › Nhật ký ra / vào kho.<br>**Đúng ra:** Cần chốt: có ghi dòng cho lần chuyển giữa các studio không. Hiện chỉ có dòng ra studio và dòng về kho. |
| ST-07 | Chặn | Dòng đã mang về không còn nút sửa vị trí | ✅ Đạt | 0 nút trên dòng |
| ST-06 | Số liệu | Lịch sử thẻ của B có đủ Stu 3 → Stu 1 → Stu 2 → về kho, ghi rõ studio cũ | ⚠️ Cần xem | Có 4/4 chặng; không ghi studio cũ (mỗi chặng ghi như một lần đưa lên mới); 8 dòng mới nhất: Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 2 / Đã đưa lên studio → Stu 1 / Đã đưa lên studio → Stu 3 / Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 3 / Bỏ khỏi phiếu vận chuyển → Kho Lucky / Đưa vào phiếu vận chuyển<br>**Cách test:** Chuyển món Stu 3 → Stu 1 (nút sửa ở trang Xuất studio), rồi xem Lịch sử thẻ của món.<br>**Đúng ra:** Có dòng ghi rõ "Stu 3 → Stu 1". Hiện chỉ ghi "Đã đưa lên studio → Stu 1", không biết chuyển từ đâu (G4). |
| ST-06b | Số liệu | Hồ sơ xuất studio của B giữ đủ các chặng, không ghi đè vị trí | ❌ Không đạt | Hồ sơ mới nhất ghi: Xuất studio (7) Stu 2<br>**Cách test:** Chuyển món qua Stu 3 → Stu 1 → Stu 2, xem đơn vị › mục Xuất studio.<br>**Đúng ra:** Giữ đủ các chặng. **Ví dụ:** món đã qua Stu 3, Stu 1, Stu 2 nhưng hồ sơ chỉ còn ghi Stu 2. Mất đồ thì không biết món từng ở Stu 3 và Stu 1 nếu chỉ xem hồ sơ này (G4). |
| PP-17a | Đúng | Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt | ✅ Đạt | Mã đơn vị 534600000000000000000018; có phiếu của TEST-AUTO Người mượn kiểm thử |
| PP-18 | Quyền | PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được) | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| PP-17b | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| PC-36* | Đúng | Bàn giao: ô "Chọn đơn vị" chỉ có thẻ của đúng sản phẩm trong yêu cầu | ✅ Đạt | 3 thẻ để chọn, đều của sản phẩm TEST-AUTO; đã chọn TEST-AUTO Sản phẩm kiểm thử ha (thẻ quét lúc yêu cầu …000018). Góp ý G3: nên chọn sẵn thẻ đã quét |
| PP-17c | Đúng | Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 3 → 4 |
| PP-20a | Đúng | Tạo phiếu vận chuyển Trả brand: phiếu ở trạng thái Đang chuẩn bị | ✅ Đạt | Phiếu PX-0023 |
| BR-ảnh | Chặn | Chưa có ảnh đóng gói thì không giao cho vận chuyển được | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng |
| PP-20b | Đúng | Huỷ phiếu: phiếu Đã huỷ, đơn vị trở lại kho | ✅ Đạt | Tồn trong kho trước 4, sau khi huỷ 4 |
| MF-02 | Đúng | PIC phụ thấy phiếu "Từ chối", có người từ chối và lý do | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove bị từ chối TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 10:16 15 thg 12 00:00 22 thg 12 Phung 10:16 15 thg 12 Từ chối: TEST-AUTO: Q |
| MF-05 | Đúng | Huỷ phiếu đã duyệt (chưa bàn giao): phiếu "đã huỷ" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove đã huỷ TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 10:17 15 thg 12 00: |
| MF-07 | Đúng | Báo thất lạc: món "Thất lạc", trong kho −1, ô Thất lạc +1, lịch sử có dòng | ✅ Đạt | Trạng thái Thất lạc; trong kho 4 → 3; Thất lạc 0 → 1; lịch sử: Đã báo thất lạc / Bỏ khỏi phiếu vận chuyển → Kho Lucky |
| MF-09 | Đúng | Báo đã tìm thấy: món về Trong kho, tồn +1, lịch sử ghi "tìm thấy" | ✅ Đạt | Trạng thái Trong kho; trong kho 3 → 4; lịch sử: Đã tìm thấy → Kho Lucky / Đã báo thất lạc |
| DM-02 | Đúng | PIC phụ thấy mục mới ngay ở form nhập hàng | ✅ Đạt | Có |

## Dữ liệu đã ghi lên staging trong lần chạy này

| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |
|---|---|---|---|---|
| 10:05:21 | khang | Mang ra studio | Món 000018 → Stu 3 | Mang về ngay ở bước sau |
| 10:05:36 | khang | Mang về từ studio | Món 000018 | (đây là bước hoàn tác) |
| 10:06:17 | khang | Mang ra studio | Món 000013 → Stu 3 | Mang về ngay ở bước sau |
| 10:06:47 | khang | Mang ra studio | Món 000018 → Stu 3 | Mang về ngay ở bước sau |
| 10:07:39 | khang | Sửa dòng xuất studio | Món 000018: vị trí Stu 3 → Stu 1 | Mang về kho ở bước sau |
| 10:08:14 | khang | Sửa dòng xuất studio | Món 000018: vị trí Stu 1 → Stu 2, hạn mang về → 16/12/2026 | Mang về kho ở bước sau |
| 10:08:35 | khang | Sửa dòng xuất studio | Món 000018: vị trí Stu 2 → Stu 2 | Mang về kho ở bước sau |
| 10:08:51 | khang | Sửa dòng xuất studio | Món 000018: hạn mang về → 14/12/2026 | Mang về kho ở bước sau |
| 10:09:12 | khang | Tạo phiếu vận chuyển | PX-0022 Trả brand cho món 000013 đang ở Stu 3 (không về kho) | Huỷ phiếu ở bước sau |
| 10:09:37 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0022 | (đây là bước hoàn tác) |
| 10:09:50 | khang | Mang về từ studio | Món 000018 | (đây là bước hoàn tác) |
| 10:10:25 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 10:10:34 | khang | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 10:10:46 | khang | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 10:11:02 | khang | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 10:11:27 | khang | Tạo phiếu vận chuyển | Trả brand, 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), Tài xế riêng | Huỷ phiếu ở bước sau |
| 10:11:30 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0023 | (đây là bước hoàn tác) |
| 10:12:16 | admin | Sửa đơn vị | Mã vận đơn nhận của 534600000000000000000018 → TEST-AUTO-1512-1012 | Giữ lại (chỉ là dữ liệu TEST-AUTO) |
| 10:12:39 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), HSD 04/01/2027, PAO | Trả về giá trị cũ ở bước cuối |
| 10:13:08 | admin | Sửa đơn vị | Món 000018: HSD 14/12/2026 | Trả về giá trị cũ ở bước cuối |
| 10:13:28 | admin | Sửa đơn vị | Món 000018: ngày mở 15/11/2026, HSD 31/12/2027, PAO 2 MONTH | Trả về giá trị cũ ở bước cuối |
| 10:13:48 | admin | Sửa đơn vị | Món 000018: PAO 12 MONTH | Trả về giá trị cũ ở bước cuối |
| 10:14:09 | admin | Sửa đơn vị | Món 000018: PAO 15 DAY | Trả về giá trị cũ ở bước cuối |
| 10:14:29 | admin | Sửa đơn vị | Món 000018: ngày mở 20/12/2026 · ngày mở ở tương lai | Trả về giá trị cũ ở bước cuối |
| 10:14:53 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), PAO 6 MONTH · có PAO nhưng không có ngày mở | Trả về giá trị cũ ở bước cuối |
| 10:15:17 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), PAO, ngày nhận lùi 3 tháng, ngày 4 · ngày nhận lùi ~100 ngày | Trả về giá trị cũ ở bước cuối |
| 10:15:56 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), HSD 31/12/2027, PAO, ngày nhận → hôm nay · trả về như cũ | Trả về giá trị cũ ở bước cuối |
| 10:16:36 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 10:16:49 | phung | Từ chối yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử, món 000018 | Phiếu kết thúc, món vẫn trong kho |
| 10:17:13 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 10:17:27 | phung | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Khang huỷ phiếu ở bước sau |
| 10:17:36 | khang | Huỷ phiếu mượn đã duyệt | Phiếu của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 10:18:04 | khang | Báo thất lạc | Món 000013 | Báo đã tìm thấy ở bước sau |
| 10:18:34 | khang | Báo đã tìm thấy | Món 000013 | (đây là bước hoàn tác) |
| 10:19:07 | lucky | Mang ra studio | Món 000013 → Stu 3 | Mang về ngay ở bước sau |
| 10:19:22 | lucky | Mang về từ studio | Món 000013 | (đây là bước hoàn tác) |
| 10:19:38 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 10:19:47 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 10:19:58 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 10:20:14 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 10:21:12 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử | Xoá ở bước cuối |
| 10:21:33 | admin | Sửa Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử → TEST-AUTO Mục đích kiểm thử (đã sửa) | Xoá ở bước cuối |
| 10:21:41 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử (đã sửa) | (đây là bước hoàn tác) |

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Harness không xoá, tiêu huỷ hay thanh lý gì.

## Việc đã log lên Syncore Hub

Mỗi trường hợp Không đạt là một việc giao cho Anh Dao. Đã có việc cùng mã thì không tạo trùng.

| Mã test | Việc | Tình trạng |
|---|---|---|
| LS-03 | [QUNLKHOBK-14](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-14/) | mới |
| CB-13 | [QUNLKHOBK-15](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-15/) | mới |
| PP-06 | [QUNLKHOBK-16](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-16/) | mới |
| ST-12a | [QUNLKHOBK-17](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-17/) | mới |
| ST-13 | [QUNLKHOBK-13](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-13/) | đã có (Todo) |
| ST-06b | [QUNLKHOBK-18](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-18/) | mới |
