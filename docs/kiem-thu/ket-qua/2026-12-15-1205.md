# Kết quả test staging BK HUB · 15/12/2026 12:05

- Bản build staging: `index-C7eGKNbO.js`
- Chế độ: chỉ xem + có ghi dữ liệu TEST-AUTO
- Thời gian chạy: 1783 giây
- Tổng: **167** trường hợp · Đạt **136** · Không đạt **6** · Cần xem **25**

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## So với lần chạy trước

- Lỗi mới: RK-08 / lucky, ST-13 / khang, ST-06 / khang
- Đã được sửa: không có

## Admin

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| AD-80 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 8; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 8; Tồn kho › ô Đang trong kho = 8 |
| AD-81 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 2; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 2 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 17 + 74 − 81 − 2 = 8; trang ghi Tồn cuối 8 |
| AD-01 | Đúng | Admin thấy đủ menu cấu hình và nghiệp vụ | ✅ Đạt | Đủ 17 mục |
| AD-08 | Chặn | Mời thành viên với email sai định dạng: form không nhận | ✅ Đạt | Ô Email báo sai định dạng khi gõ "khong-phai-email" |
| AD-15 | Đúng | Sắp hết hạn: số ở ô Tổng quan bằng số dòng trong danh sách Cần chú ý | ✅ Đạt | Ô Tổng quan = 1; danh sách = 1 |
| AD-23 | Đúng | Lưu kho lâu: chỉ có món từ mốc 90 ngày trở lên | ✅ Đạt | Danh sách trống, có câu báo không có món nào |
| AD-28 | Đúng | Lưu kho lâu: đổi "Không di chuyển … ngày" thì danh sách lọc theo | ✅ Đạt | 1 ngày: 9 món; 30 ngày: 3 món; 3650 ngày: 0 món |
| AD-30 | Đúng | Cấu hình mượn qua link: tối đa 5 mẫu, 30 ngày | ✅ Đạt | Đang đặt 5 mẫu, 30 ngày |
| AD-39 | Chặn | Đặt xe vận chuyển: máy chủ đã có khoá cài đặt | ⚠️ Cần xem | Trang báo máy chủ chưa đặt khoá (APP_SECRET) nên chưa đặt xe được. Chờ đội phát triển cài<br>**Cách test:** Admin mở Cấu hình, xem phần đặt xe.<br>**Đúng ra:** Đội phát triển cài khoá trên máy chủ. Chưa cài thì chưa thử đặt xe được. |
| AD-52 | Đúng | Mục đích sử dụng có đủ nhãn theo BR-32 | ✅ Đạt | Đủ 9 nhãn |
| AD-53 | Chặn | Không còn nhãn Minigame khi nhập kho (BR-31: quà minigame không nhập kho BK) | ⚠️ Cần xem | Minigame vẫn còn trong danh sách Mục đích sử dụng (ISS-20)<br>**Cách test:** Admin mở Mục đích sử dụng, tìm Minigame.<br>**Đúng ra:** Cần nhóm chốt (ISS-20 còn mở): recap 04/12 nói quà minigame không nhập kho BK, nhưng danh sách mục đích vẫn có Minigame. **Ví dụ:** PIC chọn nhầm Minigame là quà bị đếm vào tồn kho. |
| AD-58 | Đúng | Lý do xuất kho: đủ 4 lý do, đều bắt buộc ghi chú | ⚠️ Cần xem | Đủ 4 lý do; bật "Bắt buộc ghi chú": 1/4. Cần nhóm chốt lý do nào phải ghi chú<br>**Cách test:** Admin mở Lý do xuất kho, xem công tắc Bắt buộc ghi chú.<br>**Đúng ra:** Cần nhóm chốt lý do nào phải ghi chú, rồi bật trên trang này. |
| AD-59 | Chặn | Lý do xuất kho có "Chuyển kho" | ⚠️ Cần xem | Chưa có, trong khi bộ lọc ở trang Vận chuyển lại có (ISS-19)<br>**Cách test:** Admin mở Lý do xuất kho, tìm Chuyển kho. Mở Vận chuyển, xem ô lọc Lý do.<br>**Đúng ra:** Cần nhóm chốt (ISS-19 còn mở). Hai nơi phải giống nhau. **Ví dụ:** chuyển 1 món từ Kho Lucky sang Kho Min thì hiện không có lý do nào đúng để chọn. |
| AD-62 | Đúng | Vị trí kho: 3 kho, mỗi kho đúng PIC chính | ✅ Đạt | Kho Min Tòa chính Kho tầng 6 — MIN; Kho Mit Tòa chính Kho tầng 6 — MIT; Kho Lucky Tòa chính Tầng G — LUCKY |
| AD-66 | Chặn | Nhập file người dùng có dòng sai: báo đúng dòng, không ghi dòng nào | ✅ Đạt | Báo dòng 2 sai vai trò, dòng 3 sai email, "chưa nhập gì"; Nhân sự không có thêm ai |
| AD-68 | Biên | Nhập file người dùng 501 dòng: bị chặn vì quá 500, báo bằng tiếng Việt | ❌ Không đạt | Bị chặn đúng, nhưng câu báo là tiếng Anh lẫn mã kỹ thuật: "A user sheet can have at most 500 rows USER_IMPORT_TOO_LARGE"<br>**Cách test:** Nhập dữ liệu › Người dùng, chọn file 501 dòng, bấm Kiểm tra file.<br>**Đúng ra:** Lỗi nhẹ: chặn đúng, chỉ sai câu chữ. Nên báo "File có 501 dòng, tối đa 500 dòng. Hãy tách thành 2 file". |
| AD-69 | Chặn | Nhập file sản phẩm có thương hiệu chưa tồn tại: báo lỗi, không ghi | ✅ Đạt | Báo "1 thương hiệu chưa có trong danh mục", nút Nhập bị khoá nên không ghi gì |
| AD-72 | Chặn | Tải lên file không phải CSV: ô chọn file chỉ nhận .csv | ✅ Đạt | Ô chọn file chỉ nhận: .csv,text/csv |
| AD-78 | Số liệu | Nhật ký thao tác: lọc theo người ra đúng người, không lộ mật khẩu | ✅ Đạt | 50 dòng, đều của Admin; không thấy mật khẩu |
| AD-79 | Đúng | Nhật ký thao tác: lọc theo đối tượng "loans" | ✅ Đạt | 50 dòng, 0 dòng không phải loans |
| AD-84 | Số liệu | Tổng quan Admin: cộng 3 kho bằng Toàn kho | ⚠️ Cần xem | Thẻ RFID đã gán: Toàn kho 12, Lucky + Min + Mit = 5 + 1 + 2 = 8; Đang mượn: Toàn kho 1, Lucky + Min + Mit = 1 + 0 + 0 = 1; Trong kho: Toàn kho 8, Lucky + Min + Mit = 4 + 1 + 2 = 7. Phần lệch có thể là món chưa xếp kho nào, cần đối chiếu<br>**Cách test:** Tổng quan, bấm lần lượt Toàn kho, LUCKY, MIN, MIT và cộng lại.<br>**Đúng ra:** Cộng 3 kho bằng Toàn kho. Món chưa xếp kho nào cần có chỗ xem riêng, nếu không sẽ bị quên. |
| AD-49 | Chặn | Thêm thương hiệu trùng (chỉ khác hoa / thường): bị chặn hoặc cảnh báo | ✅ Đạt | Bị chặn, báo: Đã có thương hiệu với mã này. (Brand testautothuonghieu already exists)BRAND_ALREADY_EXISTS Thêm thương hiệu Tên Đã có thương hiệu |
| AD-48 | Đúng | Thêm rồi xoá thương hiệu không có sản phẩm | ✅ Đạt | Thêm được, xoá được |
| AD-46 | Chặn | Thêm shop trùng (trùng Id shop Shopee): bị chặn hoặc cảnh báo | ✅ Đạt | Bị chặn, báo: Một shop khác đã dùng shop Shopee này. (Shopee shop 999999990001 is taken)SHOP_SHOPEE_SHOP_TAKEN Thêm shop Tên Id shop Shopee Chữ  |
| AD-45 | Đúng | Thêm rồi xoá shop không có sản phẩm | ✅ Đạt | Thêm được, xoá được |
| AD-64 | Đúng | Thêm rồi xoá vị trí studio không có sản phẩm | ✅ Đạt | Thêm được, xoá được |
| AD-04 | Quyền | Chưa đăng nhập mà dán thẳng link thì về trang đăng nhập | ✅ Đạt | Cả 3 link (Cấu hình, Tồn kho, Đơn vị) đều về trang đăng nhập |
| LS-01 | Số liệu | Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39) | ⚠️ Cần xem | Sửa lại 15/12: không phải lỗi hệ thống. Bước tạo phiếu (PP-20) không chạy được vì bị đưa ra trang đăng nhập, nên lịch sử không có dòng đó. Món 000018: 8 dòng mới; thiếu: Đưa vào phiếu vận chuyển, Huỷ phiếu (bỏ khỏi phiếu)<br>**Cách test:** Làm đủ ra studio, về kho, cho mượn, nhận trả, vào phiếu rồi huỷ với cùng một món; xem Lịch sử thẻ của món đó.<br>**Đúng ra:** Mỗi bước một dòng, có người và giờ. Nếu lúc bàn giao chọn thẻ khác của cùng sản phẩm thì dòng cho mượn nằm ở thẻ kia, đó là đúng. |
| ST-06 | Số liệu | Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1" | ❌ Không đạt | Không có dòng luân chuyển: chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới<br>**Cách test:** (1) Mang một món ra Stu 3. (2) Trang Xuất studio, bấm nút sửa, đổi sang Stu 1, rồi đổi tiếp sang Stu 2. (3) Mở món đó, xem Lịch sử thẻ.<br>**Đúng ra:** Mỗi dòng ghi đủ từ đâu → đến đâu, kể cả tên kho. **Ví dụ** thẻ 534600000000000000000018, ngày 15/12: 10:27 "Đưa lên studio: Kho Lucky → Stu 3"; 10:28 "Chuyển studio: Stu 3 → Stu 1"; 10:29 "Chuyển studio: Stu 1 → Stu 2"; 10:30 "Mang về kho: Stu 2 → Kho Lucky". Hiện chỉ ghi nơi đến: "Đã đưa lên studio → Stu 3 / Stu 1 / Stu 2", "Đã mang về từ studio → Kho Lucky" (G4). |
| LS-02 | Số liệu | Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40) | ✅ Đạt | studio-checkouts: 9 dòng, loans: 5 dòng, shipments: 4 dòng |
| LS-03 | Số liệu | Sửa dữ liệu thì xem lại được giá trị cũ → mới (FR-40) | ✅ Đạt | Xem ở mục Lịch sử chỉnh sửa của từng món |
| LS-04 | Số liệu | Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40) | ✅ Đạt | Lịch sử chỉnh sửa Admin 11:56 15 thg 12 Mã vận đơn TEST-AUTO-1512-1121 → TEST-AUTO-1512-1156 Admin 11:25 15 thg 12 Ngày nhận 2026-09-04T09:41:00.000Z → 2026-12- |
| CB-01 | Đúng | HSD còn 20 ngày (mốc cận date 90): hiện ở Sắp hết hạn, "Còn 20 ngày" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000018 Kho Lucky LUCKY 15 thg 11, 2026 04 thg 1, 2027 Còn 20 ngày |
| CB-02 | Quyền | PIC phụ (Khang) cũng thấy cảnh báo của món thuộc kho mình | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000018 Kho Lucky LUCKY 15 thg 11, 2026 04 thg  |
| CB-03 | Biên | HSD đã qua (hôm qua): vẫn hiện, ghi rõ đã quá hạn | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000018 Kho Lucky LUCKY 15 thg 11, 2026 14 thg 12, 2026 Hết hạn 1 ngày trước |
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
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 17 + 74 − 81 − 2 = 8; trang ghi Tồn cuối 8 |
| QK-01 | Đúng | Quản kho thấy đủ menu | ✅ Đạt | Đủ 11 mục |
| QK-02 | Quyền | Quản kho gõ link /panel thì về giao diện của mình | ✅ Đạt | Được đưa về /head |
| QK-05 | Quyền | Quản kho không có nút Xoá sản phẩm | ✅ Đạt | Trang Sản phẩm không có nút Xoá |
| QK-06 | Số liệu | Đơn vị: cộng 3 kho bằng "Mọi kho" | ⚠️ Cần xem | Mọi kho = 22; Lucky 14 + Min 0 + Mit 1 = 15. 7 món không thuộc kho nào, cần xem là dữ liệu mẫu hay đếm sót<br>**Cách test:** Đơn vị, đổi ô lọc kho lần lượt 3 kho rồi cộng lại.<br>**Đúng ra:** Bằng Mọi kho. Hiện có các món cũ chưa gán kho nào (ví dụ "4 piece skincare gift set"): cần gán kho hoặc xoá. |
| QK-10 | Số liệu | Tổng quan Quản kho: cộng 3 kho bằng Toàn kho | ⚠️ Cần xem | Thẻ RFID đã gán: Toàn kho 12, Lucky + Min + Mit = 5 + 1 + 2 = 8; Đang mượn: Toàn kho 1, Lucky + Min + Mit = 1 + 0 + 0 = 1; Trong kho: Toàn kho 8, Lucky + Min + Mit = 4 + 1 + 2 = 7. Phần lệch có thể là món chưa xếp kho nào, cần đối chiếu<br>**Cách test:** Tổng quan, bấm lần lượt Toàn kho, LUCKY, MIN, MIT và cộng lại.<br>**Đúng ra:** Cộng 3 kho bằng Toàn kho. Phần lệch là món chưa xếp kho. |
| QK-11 | Số liệu | Thẻ từng kho ghi đúng PIC: Lucky / Khang, MIN, MIT | ✅ Đạt | Kho Lucky: LUCKY / Khang; Kho Min: MIN / —; Kho Mit: MIT / — |
| QK-12 | Đúng | Biểu đồ Tồn kho đổi theo Ngày / Tuần / Tháng / Quý / Năm | ✅ Đạt | 5/5 kỳ ra biểu đồ khác nhau |
| QK-13 | Số liệu | Mục đích sử dụng: cộng các nhãn bằng tổng thẻ có nhãn | ✅ Đạt | Tổng 6; cộng các nhãn đang hiện = 6 |
| QK-14 | Đúng | Sản phẩm theo shop › Xem tất cả: mở trang Shop, số shop khớp | ✅ Đạt | Tổng quan ghi 15 shop; trang Shop có 15 |
| QK-16 | Đúng | Sắp hết hạn: số ngày còn lại tính đúng từ hôm nay | ✅ Đạt | 1 món, số ngày đúng hết |
| QK-17 | Biên | Sắp hết hạn: đổi "Hết hạn trong … ngày" thì danh sách lọc theo | ✅ Đạt | 1 ngày: 0 món; 30 ngày: 1 món; 365 ngày: 2 món |
| QK-20 | Đúng | Cần chú ý › Đang ở studio khớp trang Xuất studio | ⚠️ Cần xem | Cần chú ý 2 món; Xuất studio 0 món. Chỉ có ở Cần chú ý: …000121, …000142 (có thể là dữ liệu mẫu không có phiếu xuất)<br>**Cách test:** So Cần chú ý › Đang ở studio với trang Xuất studio.<br>**Đúng ra:** Hai nơi cùng một danh sách. Hiện có món ghi "Tại studio" mà không có phiếu xuất nào, nên không ai bấm Mang về được. |
| QK-21 | Đúng | Cần chú ý › Vận chuyển có cả phiếu Đang chuẩn bị | ⚠️ Cần xem | Trang Vận chuyển có 2 phiếu Đang chuẩn bị; Cần chú ý hiện 0 phiếu (chỉ liệt kê phiếu đang giao, đã giao). Cần chốt có hiện phiếu đang chuẩn bị không<br>**Cách test:** So Cần chú ý › Vận chuyển với trang Vận chuyển.<br>**Đúng ra:** Cần chốt: phiếu Đang chuẩn bị có cần hiện ở Cần chú ý không. |
| QK-22 | Biên | Phiếu vận chuyển để Đang chuẩn bị quá lâu thì có cảnh báo | ⚠️ Cần xem | 2 phiếu từ 01/12 vẫn Đang chuẩn bị, không có nhắc nhở nào. Đề xuất: nhắc khi để quá 3 ngày<br>**Cách test:** Vận chuyển › Đang chuẩn bị, xem phiếu tạo từ 01/12.<br>**Đúng ra:** Nên có nhắc khi phiếu để quá lâu, ví dụ quá 3 ngày. Cần chốt số ngày. |
| QK-23 | Đúng | Cần chú ý › Đang mượn / thất lạc: số món khớp Tổng quan | ✅ Đạt | Tổng quan: đang mượn + thất lạc = 1; danh sách = 1 |
| QK-26 | Biên | Yêu cầu mượn đã qua hạn trả thì không còn chờ duyệt | ⚠️ Cần xem | 1 phiếu đã qua hạn trả vẫn chờ duyệt, vẫn có nút Duyệt: TEST Flow1 - Son Clio Mood Blur · Clio Thu Trang KOC · Quay . Đề xuất: không cho duyệt khi hạn trả đã qua<br>**Cách test:** Khoản mượn › Chờ duyệt, tìm phiếu có hạn trả đã qua.<br>**Đúng ra:** Hạn trả đã qua thì duyệt xong là quá hạn ngay. Cần chốt: tự huỷ, hay bắt đổi hạn trước khi duyệt. |
| QK-31 | Số liệu | Khoản mượn: lọc theo Loại ra đúng loại | ✅ Đạt | Host 0; KOC 44; KOL 0; Social 0; Studio 0; không dòng nào sai loại |
| QK-35 | Số liệu | Vận chuyển: cộng các tab trạng thái bằng "Tất cả" | ✅ Đạt | Tất cả 26; cộng các tab = 26 (Đang chuẩn bị 2, Đã giao 3, Đã huỷ 21) |
| QK-36 | Đúng | Vận chuyển: bộ lọc Lý do lọc đúng | ✅ Đạt | Chuyển kho: 0; Trả brand: 26; Tặng / tiêu hao: 0; Xuất kho (lý do khác): 0; Thanh lý: 0 |
| QK-39 | Số liệu | Tồn kho: cộng 3 kho bằng Tất cả kho | ⚠️ Cần xem | Trong kho 8 (cộng 3 kho 5); đã xuất chưa về 4 (cộng 1); thất lạc 0 (cộng 0). Phần lệch là món không thuộc kho nào, cần đối chiếu<br>**Cách test:** Tồn kho, đổi ô lọc kho lần lượt 3 kho rồi cộng lại.<br>**Đúng ra:** Bằng Tất cả kho. Phần lệch là món chưa xếp kho. |
| QK-41 | Đúng | Nhật ký ra / vào kho: mỗi bộ lọc ra đúng nghiệp vụ | ✅ Đạt | Nhập mới 17; Nhập lại kho 25; Đi live studio 25; Cho mượn 20; Gửi vận chuyển 3; Tiêu hủy 2; Thất lạc 7 dòng ở trang đầu |
| QK-43 | Chặn | Xem tổng nhập / xuất / tồn theo Tháng và Quý, có Xuất Excel (FR-45) | ⚠️ Cần xem | Tháng: -4 + 22 + 74 − 82 − 2 = 8; trang ghi Tồn cuối 8; Quý: -4 + 22 + 74 − 82 − 2 = 8; trang ghi Tồn cuối 8. Phép cộng đúng nhưng Tồn đầu kỳ bị âm, vô lý; có nút Xuất Excel<br>**Cách test:** Tồn kho, bấm Tháng, xem Đối soát tồn.<br>**Đúng ra:** Tồn đầu kỳ nhỏ nhất là 0. **Ví dụ:** đầu năm kho chưa có gì thì phải ghi 0, không thể ghi −4 món. |
| QK-44 | Đúng | Chuông thông báo có yêu cầu mượn mới và nhắc cận date | ✅ Đạt | 20 thông báo đang hiện: 19 về yêu cầu mượn, 1 về cận date |
| QK-45 | Đúng | Bấm một thông báo thì mở đúng trang | ✅ Đạt | Bấm thông báo mượn TEST-AUTO, mở ra /head/loans/49a85ba9-e287-472d-9743-fb2c5ec6e74c |
| MF-01 | Quyền | Quản kho từ chối được phiếu mượn (chốt 04/12: ai cũng duyệt / từ chối được) | ✅ Đạt | Đã từ chối. Hộp thoại ghi "Từ chối yêu cầu mượn 5dd192a3-9468-…?": hiện mã UUID khó hiểu thay vì tên / mã phiếu |
| MF-03 | Số liệu | Món của phiếu bị từ chối vẫn Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-06 | Số liệu | Huỷ xong: món trở lại Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-08 | Đúng | Quản kho thấy món thất lạc ở Tổng quan / Cần chú ý | ✅ Đạt | Tổng quan: 1 thẻ thất lạc |
| MF-15 | Đúng | Xuất Excel Tồn kho (Quản kho): có dữ liệu cả 3 kho | ✅ Đạt | 188 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky', 'Kho Mit'] |

## PIC chính (lucky)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PC-05 | Quyền | PIC chính không vào được Cấu hình, Nhân sự | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team |
| PC-06 | Quyền | PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận) | ✅ Đạt | Bị chặn đúng ở: /head |
| PC-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PC-02 | Quyền | Trang Tồn kho (/staff/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PC-56 | Số liệu | Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 5; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 5 (trong đó 4 món không có thẻ RFID) |
| PC-57 | Đúng | Tồn kho: đã bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" | ⚠️ Cần xem | Dòng này vẫn còn trên staging, chờ bản có gỡ<br>**Cách test:** Mở trang Tồn kho, xem dải "Trong 30 ngày qua".<br>**Đúng ra:** Không còn dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" (chốt bỏ 15/12). "Chưa về" ở đó tính cả món đã xuất hẳn nên lệch với ô "Đã xuất, chưa về" (G23). |
| PC-58 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 14 + 70 − 78 − 2 = 4; trang ghi Tồn cuối 4 |
| PC-01 | Đúng | PIC chính thấy đủ menu, có mục Nhân viên | ✅ Đạt | Đủ 12 mục |
| PC-03 | Quyền | PIC chính mở link Tạo sản phẩm | ⚠️ Cần xem | Bị đưa về Tổng quan. Cần chốt: hàng về mà sản phẩm chưa có trong hệ thống thì PIC nhờ ai tạo<br>**Cách test:** Lucky dán link /staff/samples/new.<br>**Đúng ra:** Cần chốt PIC có được tạo sản phẩm mới không. Nếu không thì cần ghi rõ nhờ ai. |
| PC-07 | Quyền | Món của Kho Mit: PIC chính xem được nhưng không sửa, xuất, tiêu hủy được (gồm PC-08) | ✅ Đạt | Tra EPC thấy món ở Kho Mit; trang sản phẩm không có nút sửa, xuất; không chọn được món để thao tác |
| PC-10 | Chặn | Nhập hàng bỏ trống ô bắt buộc: không lưu, báo đúng ô thiếu | ⚠️ Cần xem | Không lưu; báo thiếu: Sản phẩm, Hạn sử dụng. Ô Khu vực cũng bắt buộc nhưng không thấy báo thiếu dưới ô<br>**Cách test:** Nhập hàng không thẻ, để trống hết rồi bấm Thêm đơn vị.<br>**Đúng ra:** Mỗi ô bắt buộc còn trống đều có dòng báo ngay dưới ô, kể cả Khu vực. |
| PC-19 | Chặn | Nhập hàng không thẻ: số lượng 0 hoặc âm bị chặn | ✅ Đạt | gõ 0: ô tự đổi thành 1; gõ -1: ô tự đổi thành 1 |
| PC-14 | Biên | Ngày mở bao bì + hạn sau mở 6 tháng: "Hạn sau mở" tự tính đúng | ✅ Đạt | Mở 01/12/2026 + 6 tháng, form ghi: "Hạn sau mở: 01 thg 6, 2027 Hủy Thêm đơn vị" |
| PC-24 | Chặn | PIC chính mang ra studio một món đã rời kho: bị chặn | ✅ Đạt | Quét …00001D: form ghi "Đã rời kho"; bấm Mang ra: không cho, báo: Đơn vị này không nằm trên kệ trong kho. |
| RK-08 | Số liệu | Món đã rời kho vẫn xem lại được Lịch sử thẻ (FR-39: chỉ thêm, không xoá) | ❌ Không đạt | Món 53460000000000000000001D: Lịch sử thẻ có 0 dòng<br>**Cách test:** Mở một món đã rời kho, ví dụ 53460000000000000000001C (Tặng / tiêu hao) hoặc 53460000000000000000001D (Trả brand), xem Lịch sử thẻ. So với món còn trong kho 534600000000000000000012.<br>**Đúng ra:** Lịch sử chỉ thêm, không mất. **Ví dụ:** món …001C ngày 14/12 còn ghi "Đã thêm đơn vị" và "Đã tặng / tiêu hao", nay trống, ghi "tổng 0". Món còn trong kho …0012 vẫn đủ 8 dòng. Mất lịch sử thì không biết ai đã xuất món, lúc nào (mức Cao). |
| PC-25 | Chặn | Mang ra studio: quét mã không tồn tại và món của kho khác thì báo | ⚠️ Cần xem | Mã lạ: báo "Thẻ không xác định"; món Kho Mit: form nhận, không báo là của kho khác, nút Mang ra vẫn sáng. Chưa bấm vì là món thật, cần dev xác nhận máy chủ có chặn không<br>**Cách test:** Lucky mở Mang ra studio, quét một món của Kho Mit.<br>**Đúng ra:** Phải báo "món này thuộc Kho Mit". Nếu không chặn, Lucky có thể mang nhầm hàng của kho khác. |
| PC-45 | Chặn | Phiếu vận chuyển: quét món không còn trên kệ và mã lạ thì báo ngay | ✅ Đạt | Món đã rời kho: báo “Đơn vị không ở trên kệ”; mã lạ: báo “Không tìm thấy thẻ này” |
| PC-33 | Chặn | Yêu cầu mượn thiếu người mượn, thiếu món: nút gửi khoá, báo thiếu gì | ✅ Đạt | Còn thiếu: người mượn, ít nhất một đơn vị; nút Gửi khoá |
| PC-34 | Biên | Yêu cầu mượn có hạn trả ở quá khứ: form báo | ✅ Đạt | Ô báo sai |
| PC-40 | Đúng | PIC chính thêm, sửa được người mượn | ⚠️ Cần xem | PIC chính không có nút Thêm người mượn (Admin có). Cần chốt PIC có được thêm người mượn không<br>**Cách test:** Lucky mở Người mượn, tìm nút Thêm người mượn.<br>**Đúng ra:** Cần chốt PIC có được thêm người mượn không. |
| PC-48 | Biên | PIC chính thấy và làm tiếp được phiếu PIC phụ để dở | ✅ Đạt | Thấy PX-0003 (Khang tạo 01/12), có nút Giao cho vận chuyển để làm tiếp |
| PC-59 | Đúng | Cần chú ý của PIC chính không có món kho khác | ✅ Đạt | 1 dòng ở 4 tab, không có món Kho Min, Kho Mit |
| PC-60 | Đúng | Thông báo của PIC chính chỉ về hàng Kho Lucky | ✅ Đạt | 20 thông báo đang hiện, không có sản phẩm kho khác |
| PC-61 | Đúng | Nhân viên của tôi: thấy Khang, có nút Thêm và Gỡ | ✅ Đạt | Thấy Khang, có nút Thêm và Gỡ (chỉ xem, không bấm) |
| MF-04 | Biên | Hai người cùng duyệt một phiếu: người thứ hai không duyệt chồng được, phiếu chỉ ghi một người duyệt | ✅ Đạt | Trang của Lucky tự cập nhật sang "đã duyệt" khi chưa tải lại: không còn nút Duyệt để bấm lần hai; người duyệt: Phung |
| MF-10 | Đúng | PIC chính mang ra studio: Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 4 → 3; Đã xuất chưa về 1 → 2 |
| MF-11 | Đúng | PIC chính mang về: Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 4, chưa về 1; sau khi mang về: 4, 1 |
| MF-12a | Đúng | PIC chính tạo yêu cầu mượn | ✅ Đạt | Mã đơn vị 534600000000000000000013; có phiếu của TEST-AUTO Người mượn kiểm thử |
| MF-12b | Quyền | PIC chính tự duyệt phiếu mình tạo | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| MF-12c | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| MF-12d | Đúng | Bàn giao: ô "Chọn đơn vị" chỉ có thẻ của đúng sản phẩm trong yêu cầu | ✅ Đạt | 3 thẻ để chọn, đều của sản phẩm TEST-AUTO; đã chọn thẻ …000013 (thẻ quét lúc yêu cầu …000013). Góp ý G3: nên chọn sẵn thẻ đã quét |
| MF-13 | Đúng | PIC chính nhận trả: Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 3 → 4 |
| MF-14 | Quyền | Xuất Excel Tồn kho (PIC chính): chỉ có dữ liệu Kho Lucky (PC-64) | ✅ Đạt | 178 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky'] |

## PIC phụ (khang)

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PP-02 | Quyền | PIC phụ không vào được trang Quản kho | ✅ Đạt | Bị chặn đúng ở: /head |
| PP-03 | Quyền | PIC phụ không vào được Cấu hình, Nhân sự, Nhập file | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import |
| PP-07 | Quyền | PIC phụ không tạo được sản phẩm | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new |
| PP-06 | Quyền | Menu của PIC phụ không có mục Nhân viên | ✅ Đạt | Menu không có mục Nhân viên. Ghi nhận: gõ thẳng link thì trang vẫn mở |
| PP-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PP-05 | Quyền | Trang Tồn kho (/panel/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PP-24a | Số liệu | Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 5; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 5 (trong đó 4 món không có thẻ RFID) |
| PP-24b | Đúng | Tồn kho: đã bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" | ⚠️ Cần xem | Dòng này vẫn còn trên staging, chờ bản có gỡ<br>**Cách test:** Mở trang Tồn kho, xem dải "Trong 30 ngày qua".<br>**Đúng ra:** Không còn dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" (chốt bỏ 15/12). "Chưa về" ở đó tính cả món đã xuất hẳn nên lệch với ô "Đã xuất, chưa về" (G23). |
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 14 + 70 − 78 − 2 = 4; trang ghi Tồn cuối 4 |
| PP-01 | Đúng | PIC phụ thấy đủ menu, không có mục Nhân viên | ✅ Đạt | Đủ 11 mục |
| PP-08 | Quyền | Món của Kho Mit: PIC phụ xem được nhưng không sửa, xuất, tiêu hủy được | ✅ Đạt | Tra EPC thấy món ở Kho Mit; trang sản phẩm không có nút sửa, xuất; không chọn được món để thao tác |
| PP-15 | Chặn | PIC phụ nhập hàng bỏ trống ô bắt buộc: không lưu | ✅ Đạt | Không lưu, báo chọn sản phẩm. Phần quét thẻ đã gắn cần máy quét nên chưa thử |
| PP-22 | Chặn | PIC phụ mang ra studio một món đã rời kho: bị chặn | ✅ Đạt | Quét …00001D: form ghi "Đã rời kho"; bấm Mang ra: không cho, báo: Đơn vị này không nằm trên kệ trong kho. |
| PP-21 | Biên | PIC phụ làm tiếp được phiếu mình để dở từ 01/12 | ✅ Đạt | Thấy PX-0003 (Khang tạo 01/12), có nút Giao cho vận chuyển để làm tiếp |
| AD-18 | Số liệu | Cần chú ý của PIC phụ không có món kho khác | ✅ Đạt | 1 dòng ở 4 tab, không có món Kho Min, Kho Mit |
| PP-23 | Đúng | Thông báo của PIC phụ chỉ về hàng mình phụ trách | ✅ Đạt | 20 thông báo đang hiện, không có sản phẩm kho khác |
| PP-24 | Số liệu | Tổng quan của PIC phụ giống PIC chính | ✅ Đạt | Thẻ RFID đã gán: Lucky 5, Khang 5; Đang mượn: Lucky 1, Khang 1; Trong kho: Lucky 4, Khang 4 |
| PP-25 | Đúng | Tra cứu 2 mã một lần: mã đúng ra món, mã lạ báo không xác định | ✅ Đạt | Tìm thấy 1/2; mã lạ báo không xác định |
| PP-13 | Biên | Màn hình điện thoại (rộng 390): form không phải cuộn ngang, thấy nút Lưu | ✅ Đạt | 3 form (nhập hàng, ra studio, mượn) vừa màn hình |
| PP-16a | Đúng | Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 4 → 3; Đã xuất chưa về 1 → 2 |
| PP-16b | Đúng | Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 4, chưa về 1; sau khi mang về: 4, 1 |
| ST-01 | Đúng | Mang 2 món ra Stu 3: cả 2 dòng Đang ở studio, vị trí Stu 3 | ✅ Đạt | 2/2 dòng ở Stu 3; trong kho 4 → 2 |
| ST-02 | Đúng | Chuyển B Stu 3 → Stu 1; A vẫn ở Stu 3 | ✅ Đạt | B: Stu 1; A: Stu 3 |
| ST-03 | Số liệu | Chuyển studio không đổi tồn kho | ✅ Đạt | Trong kho 2 → 2 |
| ST-04 | Số liệu | Ô lọc Vị trí studio đếm đúng: Stu 1 = 1, Stu 3 = 1 món TEST-AUTO trở lên | ✅ Đạt | Stu 1 1 món, Stu 2 0 món, Stu 3 1 món |
| ST-10 | Quyền | Quản kho (Phụng) thấy ngay B ở Stu 1 | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 |
| ST-05 | Đúng | Chuyển tiếp B Stu 1 → Stu 2 và đổi hạn mang về sang ngày mai | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Dove 534600000000000000000018 Stu 2 11:51 15 thg 12 Khang 00:00 16 thg 12  |
| ST-08 | Biên | Lưu lại Stu 2 → Stu 2 không sinh dòng lịch sử thừa | ✅ Đạt | Lịch sử thẻ 10 → 10 dòng |
| ST-09 | Biên | Đặt hạn mang về là hôm qua: B sang tab Quá hạn | ⚠️ Cần xem | Không thấy ở tab Quá hạn: form có thể không nhận ngày đã qua, hoặc tab chưa cập nhật. Cần thử tay<br>**Cách test:** Sửa dòng xuất studio, đặt hạn mang về là hôm qua, xem tab Quá hạn.<br>**Đúng ra:** Món hiện ở tab Quá hạn, hoặc form báo không nhận ngày đã qua. Cần thử tay để biết là trường hợp nào. |
| ST-12a | Đúng | Quét món đang ở Stu 3 vào phiếu Trả brand: thêm được (chốt 15/12/2026: không cần nhắc) | ✅ Đạt | Thêm vào phiếu được |
| ST-12b | Đúng | Tạo được phiếu Trả brand cho món đang ở studio | ✅ Đạt | Phiếu PX-0028 |
| ST-12c | Số liệu | Sau khi vào phiếu: món rời danh sách "Đang ở studio" và không bị đếm 2 lần | ✅ Đạt | Còn ở "Đang ở studio": không; trong kho 2 → 3, đã xuất chưa về 3 → 2 |
| ST-12d | Số liệu | Lịch sử thẻ ghi món đi thẳng từ studio vào phiếu vận chuyển | ✅ Đạt | Đưa vào phiếu vận chuyển / Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 3 |
| ST-13 | Đúng | Huỷ phiếu: món quay về đúng chỗ trước đó (Stu 3), không tự về kho | ❌ Không đạt | Sau khi huỷ, món ở kho: hệ thống đã tự ghi "mang về kho" lúc quét vào phiếu, dù món vẫn ở studio<br>**Cách test:** (1) Mang món ra Stu 3, ghi số ở ô Đang trong kho. (2) Tạo phiếu Trả brand cho món đó. (3) Bấm Huỷ phiếu, không bấm Giao. (4) Xem trạng thái món và ô Đang trong kho.<br>**Đúng ra:** Huỷ phiếu là coi như chưa làm gì. **Ví dụ:** 3 món trên kệ, 1 món ở studio, hệ thống đếm trong kho = **3**. Cho món ở studio vào phiếu rồi huỷ: món đó vẫn ở studio, trong kho vẫn phải là **3**. Hệ thống lại coi món đó đã về kho, đếm thành **4**, trong khi trên kệ thật chỉ có 3 món (G12, mức Cao). |
| ST-11 | Số liệu | Mang về B: nhật ký ra / vào kho ghi "Nhập lại kho" từ studio cuối (Stu 2) | ✅ Đạt | 11:54 15 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …00000018 Nhập lại kho Stu 2 → Kho Lucky +1 3 → 4 Khang |
| ST-11b | Số liệu | Nhật ký ra / vào kho có dòng cho các lần chuyển studio (Stu 3 → Stu 1 → Stu 2) | ⚠️ Cần xem | Không có dòng nào cho lần chuyển; chỉ có Đi live studio và Nhập lại kho<br>**Cách test:** Chuyển món Stu 3 → Stu 1 → Stu 2 → về kho, rồi xem Tồn kho › Nhật ký ra / vào kho.<br>**Đúng ra:** Cần chốt: có ghi dòng cho lần chuyển giữa các studio không. Hiện chỉ có dòng ra studio và dòng về kho. |
| ST-07 | Chặn | Dòng đã mang về không còn nút sửa vị trí | ✅ Đạt | 0 nút trên dòng |
| ST-06 | Số liệu | Lịch sử thẻ của B có đủ Stu 3 → Stu 1 → Stu 2 → về kho, ghi rõ studio cũ | ❌ Không đạt | Có 4/4 chặng; không ghi studio cũ (mỗi chặng ghi như một lần đưa lên mới); 8 dòng mới nhất: Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 2 / Đã đưa lên studio → Stu 1 / Đã đưa lên studio → Stu 3 / Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 3 / Đã mang về từ studio → Kho Lucky / Đã đưa lên studio → Stu 2<br>**Cách test:** (1) Mang một món ra Stu 3. (2) Trang Xuất studio, bấm nút sửa, đổi sang Stu 1, rồi đổi tiếp sang Stu 2. (3) Mở món đó, xem Lịch sử thẻ.<br>**Đúng ra:** Mỗi dòng ghi đủ từ đâu → đến đâu, kể cả tên kho. **Ví dụ** thẻ 534600000000000000000018, ngày 15/12: 10:27 "Đưa lên studio: Kho Lucky → Stu 3"; 10:28 "Chuyển studio: Stu 3 → Stu 1"; 10:29 "Chuyển studio: Stu 1 → Stu 2"; 10:30 "Mang về kho: Stu 2 → Kho Lucky". Hiện chỉ ghi nơi đến: "Đã đưa lên studio → Stu 3 / Stu 1 / Stu 2", "Đã mang về từ studio → Kho Lucky" (G4). |
| ST-06b | Số liệu | Xem lại được đủ các studio món đã qua (Stu 3, Stu 1, Stu 2) | ✅ Đạt | Lịch sử thẻ có 4/4 chặng. Ghi nhận: mục Xuất studio chỉ hiện vị trí cuối: Xuất studio (13) Stu 2 |
| PP-17a | Đúng | Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt | ✅ Đạt | Mã đơn vị 534600000000000000000018; có phiếu của TEST-AUTO Người mượn kiểm thử |
| PP-18 | Quyền | PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được) | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| PP-17b | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| PC-36* | Đúng | Bàn giao: ô "Chọn đơn vị" chỉ có thẻ của đúng sản phẩm trong yêu cầu | ✅ Đạt | 3 thẻ để chọn, đều của sản phẩm TEST-AUTO; đã chọn thẻ …000018 (thẻ quét lúc yêu cầu …000018). Góp ý G3: nên chọn sẵn thẻ đã quét |
| PP-17c | Đúng | Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 3 → 4 |
| PP-20 | Lỗi chạy | shipment_create_cancel không chạy hết | ⚠️ Cần xem | Locator.fill: Timeout 30000ms exceeded. ([ảnh](anh/loi-shipment_create_cancel-khang.png)) |
| MF-02 | Đúng | PIC phụ thấy phiếu "Từ chối", có người từ chối và lý do | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove bị từ chối TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 12:01 15 thg 12 00:00 22 thg 12 Phung 12:01 15 thg 12 Từ chối: TEST-AUTO: Q |
| MF-05 | Đúng | Huỷ phiếu đã duyệt (chưa bàn giao): phiếu "đã huỷ" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove đã huỷ TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 12:01 15 thg 12 00: |
| MF-07 | Đúng | Báo thất lạc: món "Thất lạc", trong kho −1, ô Thất lạc +1, lịch sử có dòng | ✅ Đạt | Trạng thái Thất lạc; trong kho 4 → 3; Thất lạc 0 → 1; lịch sử: Đã báo thất lạc / Bỏ khỏi phiếu vận chuyển → Kho Lucky |
| MF-09 | Đúng | Báo đã tìm thấy: món về Trong kho, tồn +1, lịch sử ghi "tìm thấy" | ✅ Đạt | Trạng thái Trong kho; trong kho 3 → 4; lịch sử: Đã tìm thấy → Kho Lucky / Đã báo thất lạc |
| DM-02 | Đúng | PIC phụ thấy mục mới ngay ở form nhập hàng | ✅ Đạt | Có |

## Dữ liệu đã ghi lên staging trong lần chạy này

| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |
|---|---|---|---|---|
| 11:38:33 | admin | Thêm thương hiệu | TEST-AUTO Thương hiệu | Xoá ở bước cuối |
| 11:38:58 | admin | Xoá thương hiệu | TEST-AUTO Thương hiệu | (đây là bước hoàn tác) |
| 11:39:15 | admin | Thêm shop | TEST-AUTO Shop | Xoá ở bước cuối |
| 11:39:41 | admin | Xoá shop | TEST-AUTO Shop | (đây là bước hoàn tác) |
| 11:39:57 | admin | Thêm vị trí studio | TEST-AUTO Stu | Xoá ở bước cuối |
| 11:40:14 | admin | Xoá vị trí studio | TEST-AUTO Stu | (đây là bước hoàn tác) |
| 11:50:02 | khang | Mang ra studio | Món 000018 → Stu 3 | Mang về ngay ở bước sau |
| 11:50:17 | khang | Mang về từ studio | Món 000018 | (đây là bước hoàn tác) |
| 11:50:55 | khang | Mang ra studio | Món 000013 → Stu 3 | Mang về ngay ở bước sau |
| 11:51:24 | khang | Mang ra studio | Món 000018 → Stu 3 | Mang về ngay ở bước sau |
| 11:52:12 | khang | Sửa dòng xuất studio | Món 000018: vị trí Stu 3 → Stu 1 | Mang về kho ở bước sau |
| 11:52:44 | khang | Sửa dòng xuất studio | Món 000018: vị trí Stu 1 → Stu 2, hạn mang về → 16/12/2026 | Mang về kho ở bước sau |
| 11:53:05 | khang | Sửa dòng xuất studio | Món 000018: vị trí Stu 2 → Stu 2 | Mang về kho ở bước sau |
| 11:53:20 | khang | Sửa dòng xuất studio | Món 000018: hạn mang về → 14/12/2026 | Mang về kho ở bước sau |
| 11:53:40 | khang | Tạo phiếu vận chuyển | PX-0028 Trả brand cho món 000013 đang ở Stu 3 (không về kho) | Huỷ phiếu ở bước sau |
| 11:54:05 | khang | Huỷ phiếu vận chuyển | Phiếu PX-0028 | (đây là bước hoàn tác) |
| 11:54:18 | khang | Mang về từ studio | Món 000018 | (đây là bước hoàn tác) |
| 11:54:52 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 11:55:01 | khang | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 11:55:13 | khang | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 11:55:30 | khang | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 11:57:00 | admin | Sửa đơn vị | Mã vận đơn nhận của 534600000000000000000018 → TEST-AUTO-1512-1156 | Giữ lại (chỉ là dữ liệu TEST-AUTO) |
| 11:57:24 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), HSD 04/01/2027, PAO | Trả về giá trị cũ ở bước cuối |
| 11:57:53 | admin | Sửa đơn vị | Món 000018: HSD 14/12/2026 | Trả về giá trị cũ ở bước cuối |
| 11:58:14 | admin | Sửa đơn vị | Món 000018: ngày mở 15/11/2026, HSD 31/12/2027, PAO 2 MONTH | Trả về giá trị cũ ở bước cuối |
| 11:58:35 | admin | Sửa đơn vị | Món 000018: PAO 12 MONTH | Trả về giá trị cũ ở bước cuối |
| 11:58:55 | admin | Sửa đơn vị | Món 000018: PAO 15 DAY | Trả về giá trị cũ ở bước cuối |
| 11:59:16 | admin | Sửa đơn vị | Món 000018: ngày mở 20/12/2026 · ngày mở ở tương lai | Trả về giá trị cũ ở bước cuối |
| 11:59:40 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), PAO 6 MONTH · có PAO nhưng không có ngày mở | Trả về giá trị cũ ở bước cuối |
| 12:00:04 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), PAO, ngày nhận lùi 3 tháng, ngày 4 · ngày nhận lùi ~100 ngày | Trả về giá trị cũ ở bước cuối |
| 12:00:43 | admin | Sửa đơn vị | Món 000018: ngày mở (xoá), HSD 31/12/2027, PAO, ngày nhận → hôm nay · trả về như cũ | Trả về giá trị cũ ở bước cuối |
| 12:01:23 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 12:01:35 | phung | Từ chối yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử, món 000018 | Phiếu kết thúc, món vẫn trong kho |
| 12:02:00 | khang | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000018), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 12:02:15 | phung | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Khang huỷ phiếu ở bước sau |
| 12:02:23 | khang | Huỷ phiếu mượn đã duyệt | Phiếu của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 12:02:53 | khang | Báo thất lạc | Món 000013 | Báo đã tìm thấy ở bước sau |
| 12:03:23 | khang | Báo đã tìm thấy | Món 000013 | (đây là bước hoàn tác) |
| 12:03:55 | lucky | Mang ra studio | Món 000013 → Stu 3 | Mang về ngay ở bước sau |
| 12:04:09 | lucky | Mang về từ studio | Món 000013 | (đây là bước hoàn tác) |
| 12:04:24 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 534600000000000000000013), hạn trả 22/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 12:04:33 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 12:04:44 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 12:05:01 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 12:05:26 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử | Xoá ở bước cuối |
| 12:05:45 | admin | Sửa Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử → TEST-AUTO Mục đích kiểm thử (đã sửa) | Xoá ở bước cuối |
| 12:05:52 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử (đã sửa) | (đây là bước hoàn tác) |

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Chỉ bộ RK (chạy khi staging có bản mới) cho rời kho hẳn, và chỉ trên món TEST-AUTO nhập riêng cho bộ đó.

## Việc đã log lên Syncore Hub

Mỗi trường hợp Không đạt là một việc giao cho Anh Dao. Đã có việc cùng mã thì không tạo trùng.

| Mã test | Việc | Tình trạng |
|---|---|---|
| AD-68 | QUNLKHOBK-23 | đã bị xoá trên Hub, không tạo lại |
| RK-08 | [QUNLKHOBK-20](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-20/) | đã có (Todo) |
| ST-13 | [QUNLKHOBK-13](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-13/) | đã có (Todo) |
| LS-01 | [QUNLKHOBK-24](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-24/) | mới, tạo nhầm |
| ST-06 | [QUNLKHOBK-19](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-19/) | đã có (Todo) |
| CB-13 | [QUNLKHOBK-15](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-15/) | đã có (Todo) |

## Chưa test

4 kịch bản có **240** trường hợp. Lần này máy kiểm **140**, còn **100** chưa kiểm.

| Kịch bản | Đã kiểm | Tổng |
|---|---|---|
| Admin | 36 | 84 |
| Quản kho | 38 | 50 |
| PIC chính | 46 | 79 |
| PIC phụ | 20 | 27 |

<details><summary><b>Cần bạn đồng ý trước: đổi cấu hình, tài khoản hoặc danh mục thật, người khác trên staging bị ảnh hưởng</b> (42)</summary>

| Mã | Trường hợp |
|---|---|
| AD-06 | Mời thành viên mới với email `test.xxx@sampleflow.local`, vai trò PIC phụ |
| AD-07 | Mời lại đúng email đã có tài khoản |
| AD-09 | Đổi vai trò tài khoản test từ PIC phụ sang PIC chính, rồi đăng nhập tài khoản đó |
| AD-10 | Bấm **Khoá** tài khoản test |
| AD-11 | Mở khoá lại tài khoản test |
| AD-12 | Bấm **Đặt lại mật khẩu** cho tài khoản test |
| AD-13 | Thử khoá chính tài khoản Admin đang đăng nhập, hoặc hạ vai trò của chính mình |
| AD-16 | Đổi mốc cận date xuống **10** ngày, lưu |
| AD-17 | Đổi mốc cận date đúng bằng số ngày còn lại của món Lotion (ví dụ 17) |
| AD-19 | Nhập mốc âm, bằng 0, có chữ, để trống, rồi bấm Lưu |
| AD-24 | Tạm đổi mốc cam = **30**, đỏ = **50**, lưu |
| AD-25 | Đặt mốc đỏ **nhỏ hơn** mốc cam (ví dụ cam 90, đỏ 30) |
| AD-34 | Nhập số mẫu hoặc số ngày bằng 0, âm, có chữ |
| AD-36 | Kéo đổi thứ tự nguồn (ví dụ đưa Open Beauty Facts lên đầu), lưu, thử lại |
| AD-37 | Tắt tra mã vạch bên ngoài, nhập mã vạch mới |
| AD-40 | Nhập điểm lấy hàng: tên, số điện thoại, tỉnh / thành, số nhà; lấy tọa độ bằng Google Maps → Dán tọa độ, hoặc bấm trên bản đồ |
| AD-41 | Số điện thoại sai định dạng; tọa độ dán sai định dạng |
| AD-42 | Chuyển tài khoản Sandbox / Production cho một hãng, lưu |
| AD-43 | Ở **Đơn vị vận chuyển**, tắt một hãng (ví dụ J&T) |
| AD-44 | Xoá một hãng đã có phiếu dùng |
| AD-47 | Xoá shop đang có sản phẩm hoặc đơn vị |
| AD-50 | **Ngành hàng:** ẩn một danh mục cấp 2 |
| AD-54 | Kéo đổi thứ tự mục đích sử dụng |
| AD-55 | **Tình trạng nhập hàng:** tick "Bắt buộc ghi chú" cho **Hư hỏng** |
| AD-56 | Đổi tên hoặc xoá một tình trạng nhập hàng `TEST` đã dùng |
| AD-57 | **Tình trạng sử dụng:** thêm `TEST đã dùng 1 lần`, tick bắt buộc ghi chú |
| AD-60 | Tắt một lý do xuất kho `TEST` |
| AD-61 | **Danh sách địa chỉ:** xoá một tỉnh / phường đang có đơn vận chuyển dùng |
| AD-63 | Xoá một vị trí kho đang có đơn vị |
| AD-65 | Nhập file người dùng 2 dòng: 1 dòng có mật khẩu (≥ 8 ký tự), 1 dòng không |
| AD-67 | File có email đã có tài khoản |
| AD-70 | File sản phẩm có dòng trùng Shop ID + Item ID với sản phẩm đã có |
| AD-71 | File có dấu tiếng Việt, dấu phẩy trong tên sản phẩm, giá có dấu chấm ngăn cách |
| AD-73 | Sau khi nhập xong |
| QK-04 | Ở trang `/panel`, thử sửa **Mục đích sử dụng**, **Vị trí kho** |
| QK-19 | Tab **Lưu kho lâu** |
| QK-37 | Thao tác hàng loạt trên phiếu vận chuyển của kho khác (Giao cho vận chuyển, Huỷ) |
| QK-46 | **Đánh dấu đã đọc tất cả** |
| PC-62 | Thêm một nhân viên đang có quản lý khác |
| PC-63 | Gỡ Khang khỏi danh sách, đăng nhập Khang |
| PP-09 | Đăng nhập Lucky gỡ Khang khỏi "Nhân viên của tôi", rồi quay lại tài khoản Khang |
| PP-19 | Khang **Xoá** phiếu mượn (bulk bar ngày 14/12/2026 có nút Xoá) |

</details>

<details><summary><b>Cần người làm tay hoặc thiết bị thật: máy quét RFID, điện thoại, tài khoản và mật khẩu khác, link mượn của khách</b> (24)</summary>

| Mã | Trường hợp |
|---|---|
| AD-02 | Đăng nhập sai mật khẩu 1 lần, rồi nhiều lần liên tiếp |
| AD-03 | Đăng nhập bằng email chưa được mời |
| AD-05 | Đổi ngôn ngữ Tiếng Việt / English ở trang đăng nhập |
| AD-22 | Sáng hôm sau, lúc 8 giờ |
| AD-31 | Một người mượn đang giữ 5 mẫu, xin thêm mẫu thứ 6 qua link |
| AD-32 | Xin mượn qua link với hạn trả 31 ngày |
| AD-33 | Nhân viên tạo yêu cầu mượn cho người đó với 6 mẫu (không qua link) |
| AD-76 | **Lượt quét máy cầm tay:** quét thử bằng máy Chainway, bấm Dừng |
| AD-77 | **Thẻ RFID → Đang chờ từ máy quét:** có thẻ chưa gắn sản phẩm (ví dụ thẻ do Khang quét từ 10 ngày trước) |
| QK-29 | Phiếu đang mượn qua hạn trả |
| QK-47 | Thông báo cận date lặp lại mỗi ngày cho cùng 1 món |
| QK-48 | Trình duyệt báo "đang chặn thông báo trên màn hình" |
| PC-09 | Đơn vị → **Gắn thẻ**: chọn sản phẩm `TEST`, quét 3 thẻ, nhập Ngày giờ nhận, Khu vực, Mục đích, Tình trạng nhận, Hạn sử dụng → Thêm đơn vị |
| PC-12 | Quét một thẻ đã gắn cho đơn vị khác |
| PC-16 | Quét bằng máy cầm tay → thẻ vào **Đang chờ từ máy quét** → Đăng ký |
| PC-17 | Quét liên tục 20–50 thẻ một lần |
| PC-20 | Hàng **trả brand / event**: nhập tay, không dán tem (BR-16) |
| PC-21 | Sản phẩm lớn có nhiều món con (BR-29: một thẻ chung, mã con tự sinh) |
| PC-31 | Thẻ chung có món con (son gom rổ): mang về, ghi tình trạng từng món (BR-29) |
| PC-38 | Người mượn trả thiếu 1 món |
| PC-55 | Thao tác hàng loạt trên nhiều đơn vị khác trạng thái |
| PP-10 | Gắn thẻ 3 đơn vị `TEST` bằng máy cầm tay |
| PP-11 | Gắn thẻ một lô **20 món cùng sản phẩm** |
| PP-12 | Mất mạng giữa chừng khi đang gắn thẻ (tắt wifi vài giây) |

</details>

<details><summary><b>Máy làm được, chưa viết script</b> (22)</summary>

| Mã | Trường hợp |
|---|---|
| AD-35 | Ở form tạo sản phẩm, nhập một mã vạch có thật mà chưa sản phẩm nào có |
| AD-38 | Nhập mã vạch mà không nguồn nào có |
| AD-51 | **Đơn vị tính:** đổi tên `TEST` |
| AD-74 | **Phiên live:** lên lịch một phiên `TEST`, loại Hằng ngày / Mega |
| AD-75 | Lên lịch phiên với giờ kết thúc trước giờ bắt đầu, hoặc thiếu nền tảng |
| QK-07 | So thẻ **Thẻ RFID đã gán** với trang Đơn vị → Có thẻ |
| QK-15 | Khung **Hoạt động gần đây** sau khi Lucky làm 1 thao tác ở cửa sổ khác |
| QK-30 | Chọn nhiều phiếu, dùng thao tác hàng loạt Duyệt / Từ chối |
| QK-32 | Duyệt phiếu có món đang ở studio hoặc đang trong phiếu vận chuyển |
| QK-33 | Trang **Xuất studio**, các tab Đang ở studio / Quá hạn / Đã mang về / Thất lạc |
| PC-11 | Chọn tình trạng **Hư hỏng** (có dấu bút) mà không ghi chú |
| PC-13 | Ngày nhận ở tương lai; hạn sử dụng đã qua; hạn sử dụng trước ngày nhận |
| PC-15 | Gõ dở form, đóng tab, mở lại phiên gắn thẻ |
| PC-22 | Mục đích sử dụng chọn **Minigame** |
| PC-27 | Mang về, chọn tình trạng "Đã mở bao bì" (bắt buộc ghi chú) mà không ghi chú |
| PC-28 | Mang về **1 trong 2** đơn vị |
| PC-37 | Bàn giao **không chữ ký** |
| PC-44 | Ảnh > 5 MB, video > 100 MB, tệp thứ 21 |
| PC-46 | Chọn Grab Express / Lalamove mà không có tọa độ điểm giao |
| PC-49 | Tạo phiếu lý do **Chuyển kho** |
| PC-50 | Trạng thái Thất bại → Giao lại / Hoàn về; Thất lạc |
| PP-14 | Gắn thẻ cho sản phẩm thuộc shop không do Lucky phụ trách |

</details>

<details><summary><b>Đã có script, chỉ chạy khi staging có bản mới (món thử rời kho hẳn, không hoàn tác được)</b> (7)</summary>

| Mã | Trường hợp |
|---|---|
| PC-43 | Bàn giao shipper: chụp ảnh lúc đưa hàng → Xác nhận đã bàn giao → Đang giao → Đã giao |
| PC-51 | Đơn vị → chọn 1 đơn vị `TEST` → **Xuất** lý do Tặng / tiêu hao, ghi chú |
| PC-52 | Xuất với lý do bắt buộc ghi chú mà không ghi chú |
| PC-53 | **Tiêu huỷ** 1 đơn vị |
| PC-54 | **Trả về kho** một đơn vị đã rời kho do làm nhầm |
| PC-55a | Xuất kho lý do **Thanh lý** |
| PC-55b | **Giao thật** phiếu Trả brand: Bàn giao shipper, chụp ảnh lúc đưa hàng → Xác nhận đã bàn giao → Đang giao → Đã giao |

</details>

<details><summary><b>Đã có script, lần này không chạy tới</b> (5)</summary>

| Mã | Trường hợp |
|---|---|
| PC-18 | Đơn vị → **Nhập hàng không thẻ**: số lượng 3 |
| PC-41 | **Tạo phiếu vận chuyển** lý do Trả brand: quét đơn vị, chọn hãng, mã vận đơn, người nhận |
| PC-42 | Chưa chụp ảnh / video lúc đưa hàng ở mục Ảnh & video bàn giao shipper, bấm **Xác nhận đã bàn giao** |
| PC-47 | **Huỷ phiếu** đang chuẩn bị |
| PP-20 | Tạo phiếu vận chuyển trả brand; khi shipper tới, chụp ảnh lúc đưa hàng bằng điện thoại ngay trong mục Ảnh & video bàn giao shipper, xác nhận đã bàn giao |

</details>
