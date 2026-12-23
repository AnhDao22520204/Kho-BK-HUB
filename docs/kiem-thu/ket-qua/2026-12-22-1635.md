# Kết quả test staging BK HUB · 22/12/2026 16:35

- Bản build staging: `index-DNDGsuUc.js`
- Chế độ: chỉ xem + có ghi dữ liệu TEST-AUTO
- Thời gian chạy: 2217 giây
- Tổng: **186** trường hợp · Đạt **160** · Không đạt **2** · Cần xem **24**

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## Kết quả UAT

Đã rà hết **133** bước trong [docs/kiem-thu/uat](../uat/README.md): Đạt **93** · Không đạt **9** · Cần xem **20** · Chưa làm **11**.

Đây là phần máy chạy thử trước. Người nghiệm thu của từng vai vẫn phải tự làm và ký. "Cần xem" là chỗ cần nhóm chốt hoặc cần người xem bằng mắt. "Chưa làm" có ghi lý do.

| Vai | Số bước | Đạt | Không đạt | Cần xem | Chưa làm |
|---|---|---|---|---|---|
| Admin | 26 | 15 | 3 | 6 | 2 |
| Quản kho | 27 | 18 | 0 | 8 | 1 |
| PIC chính | 53 | 40 | 5 | 5 | 3 |
| PIC phụ | 27 | 20 | 1 | 1 | 5 |

### UAT Admin

| Bước | Việc | Kết quả | Thấy gì | Nguồn |
|---|---|---|---|---|
| **[AD-01](../uat/01-admin.md)** | **Dựng kho và vị trí** | | | |
| AD-01.1 | Vị trí kho: kiểm 3 kho Lucky, Min, Mit có khu vực | ✅ Đạt | Đủ 3 kho, đúng người phụ trách; Kho Lucky đã sửa thành Tầng 6 (16/12 16:03, xem ở Nhật ký thao tác) | UAT 16/12 xem lại |
| AD-01.2 | Vị trí studio: có Stu 1, Stu 2, Stu 3 | ✅ Đạt | Có Stu 1, Stu 2, Stu 3, mỗi studio ghi số món đang ở đó | UAT 15/12 16:21 |
| AD-01.3 | Thêm `TEST Stu 9`, đổi tên, rồi ngừng dùng | ❌ Không đạt | Đổi tên được; còn 1 món thì khoá nút Xóa, báo "vẫn còn 1 đơn vị. Hãy mang về trước" (đúng). Nhưng hết món rồi vẫn không xoá được nếu studio từng có món, không có nút ngừng dùng; câu báo tiếng Anh: "A linked record changed meanwhile, try again"<br>**Cách test:** Admin thêm vị trí studio TEST Stu 9, mang 1 món ra đó rồi mang về. Vị trí studio › nút ba chấm › Xóa.<br>**Đúng ra:** Studio không còn dùng thì xoá hoặc cho ngừng dùng được, không hiện ở ô chọn nữa. Nếu không cho thì báo lý do bằng tiếng Việt, ví dụ "Studio này đã có lịch sử nên không xoá được". | UAT 15/12 16:22 |
| **[AD-02](../uat/01-admin.md)** | **Người dùng và phân quyền** | | | |
| AD-02.1 | Nhân sự: kiểm 4 vai đúng người (Quản kho A Quản kho, Lucky PIC chính, PIC phụ A PIC phụ) | ✅ Đạt | Quản kho A: Quản kho; LUCKY: PIC chính; PIC phụ A: PIC phụ | UAT 15/12 15:32 |
| AD-02.2 | Tạo tài khoản `TEST`, gán PIC phụ Kho Lucky; đăng nhập thử | ⏳ Chưa làm | Tạo tài khoản mới rồi đăng nhập phải gõ mật khẩu. Harness không gõ mật khẩu, nên Admin làm tay |  |
| AD-02.3 | Đổi vai sang PIC chính; khoá tài khoản | ⏳ Chưa làm | Cần tài khoản TEST ở bước 2. Không đổi vai, không khoá tài khoản của người đang dùng |  |
| AD-02.4 | Đối chiếu bảng phân quyền trong [docs/tom-tat/03](../../tom-tat/03-vai-tro-va-phan-quyen.md) với kết quả tự động | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import, /panel/samples/exit-reasons | QK-03, PC-04, PC-05, PC-06, PP-02, PP-03, PP-04, PP-05, PP-07 (22/12 16:35) |
| **[AD-03](../uat/01-admin.md)** | **Danh mục dùng chung** | | | |
| AD-03.1 | Thương hiệu, Shop, Mục đích sử dụng, Tình trạng nhập hàng, Lý do xuất kho | ⚠️ Cần xem | Đủ mục ở cả 5 danh mục, chỉ thiếu lý do xuất "Chuyển kho", đang chờ chốt (ISS-19) | UAT 15/12 16:22 |
| AD-03.2 | Bật "Bắt buộc ghi chú" cho tình trạng Hư hỏng | ✅ Đạt | Thử bằng mục "TEST-AUTO Tình trạng" bật Bắt buộc ghi chú: thiếu ghi chú thì không lưu được, báo: «TEST-AUTO Tình trạng» cần ghi chú | UAT 15/12 16:22 |
| AD-03.3 | Đổi tên một mục `TEST` đang được dùng | ✅ Đạt | Món đang dùng mục này, sau khi đổi tên hiện: "TEST-AUTO Mục đích đổi tên" | UAT 15/12 16:24 |
| **[AD-04](../uat/01-admin.md)** | **Cấu hình cảnh báo, mượn qua link, vận chuyển** | | | |
| AD-04.1 | Mốc cận date 90 ngày; lưu kho cam 90, đỏ 270 | ⚠️ Cần xem | Cận date 90, cam 90, đỏ 270 ngày: đúng recap 04/12. Chưa có mốc nhắc riêng 1 năm, cần chốt có làm không | UAT 15/12 15:48 |
| AD-04.2 | Tạm hạ mốc lưu kho xuống 30 / 50 ngày | ✅ Đạt | Mốc 90 / 270: 0 món. Hạ 30 / 50: 3 món, đỏ [61, 61, 61] ngày, cam [] ngày. Đổi 30 / 70: đỏ [], cam [61, 61, 61]. Đã trả lại 90 / 270 | UAT 15/12 15:49 |
| AD-04.3 | Mượn qua link: tối đa 5 mẫu, 30 ngày | ✅ Đạt | 31 ngày bị chặn, báo "Mượn tối đa 30 ngày". Tăng số lượng tới 5 thì nút "Thêm một" khoá, không lên 6 được. Góp ý: nên có câu báo vì sao dừng ở 5 | UAT 15/12 16:18 |
| AD-04.4 | Vận chuyển: cài GHN / Viettel Post, khoá cài đặt máy chủ | ⚠️ Cần xem | Trang báo máy chủ chưa đặt khoá (APP_SECRET) nên chưa đặt xe được. Chờ đội phát triển cài | AD-39 (22/12 16:35) |
| AD-04.5 | Mục đích sử dụng còn Minigame? Lý do xuất có Chuyển kho? | ⚠️ Cần xem | Minigame vẫn còn trong danh sách Mục đích sử dụng (ISS-20); Chưa có, trong khi bộ lọc ở trang Vận chuyển lại có (ISS-19) | AD-53, AD-59 (22/12 16:35) |
| **[AD-05](../uat/01-admin.md)** | **Nhập dữ liệu shop, PIC, sản phẩm bằng file** | | | |
| AD-05.1 | Nhập theo thứ tự Người dùng → Vị trí → Thương hiệu → Sản phẩm | ✅ Đạt | Đúng thứ tự 4 file. Kiểm tra file xong hiện bản xem trước, chưa ghi gì; bấm Nhập mới ghi (thử 1 thương hiệu TEST-AUTO, đã xoá) | UAT 15/12 15:51 |
| AD-05.2 | File có 1 dòng lỗi | ✅ Đạt | Báo dòng 2 sai vai trò, dòng 3 sai email, "chưa nhập gì"; Nhân sự không có thêm ai | AD-66, AD-69 (22/12 16:35) |
| AD-05.3 | Sản phẩm trùng mã canonical, thiếu mã canonical, thiếu PIC | ✅ Đạt | Để trống mã canonical vẫn nhập được, trùng mã thì chặn và báo dòng (chốt lại 21/12/2026). để trống mã: đúng; khác mã: đúng; trùng trong file: đúng; trùng mã đã có: đúng; trùng, bật ô Cập nhật: đúng | UAT 21/12 12:13 |
| **[AD-06](../uat/01-admin.md)** | **Theo dõi máy quét** | | | |
| AD-06.1 | Lượt quét máy cầm tay (`/panel/scans`) | ⚠️ Cần xem | Trang mở được, có các lượt quét cũ (mới nhất 20/10). Chưa có lượt quét của buổi nghiệm thu vì bước đó cần máy cầm tay | UAT 15/12 15:44 |
| AD-06.2 | Phiên live: thẻ chờ từ máy quét | ⚠️ Cần xem | Trang Phiên live mở được; Thẻ RFID ghi: không có thẻ nào đang chờ. Cần máy quét gửi thẻ thật mới thử được | UAT 15/12 15:44 |
| **[AD-07](../uat/01-admin.md)** | **Truy vết: lịch sử đủ, đúng, đọc được** | | | |
| AD-07.1 | Tra cứu EPC một món `TEST` → Lịch sử thẻ (H1) | ❌ Không đạt | Món 00002F: 10 dòng mới; thiếu: Cho mượn. Yêu cầu mượn theo sản phẩm; lúc bàn giao đã chọn một thẻ khác của cùng sản phẩm (xem PC-36*), nên dòng cho mượn nằm ở thẻ kia | LS-01 (22/12 16:35) |
| AD-07.2 | Sửa một trường của đơn vị (vd Mã vận đơn nhận) → Lịch sử chỉnh sửa (H2) | ✅ Đạt | Lịch sử chỉnh sửa Admin 16:20 22 thg 12 Mã vận đơn – → TEST-AUTO-2212-1620 Trang 1/1 · tổng 1 | LS-04 (22/12 16:35) |
| AD-07.3 | Nhật ký thao tác (H4): lọc người PIC phụ A, đối tượng `studio-checkouts`, `loans`, `shipments` | ✅ Đạt | studio-checkouts: 10 dòng, loans: 5 dòng, shipments: 10 dòng | LS-02, AD-78, AD-79 (22/12 16:35) |
| AD-07.4 | Mở một dòng "update" trong nhật ký | ✅ Đạt | Xem ở mục Lịch sử chỉnh sửa của từng món | LS-03 (22/12 16:35) |
| AD-07.5 | So H1, H3, H4 cho cùng một việc | ❌ Không đạt | Món 00002F: 10 dòng mới; thiếu: Cho mượn. Yêu cầu mượn theo sản phẩm; lúc bàn giao đã chọn một thẻ khác của cùng sản phẩm (xem PC-36*), nên dòng cho mượn nằm ở thẻ kia | LS-01, LS-02 (22/12 16:35) |
| AD-07.6 | Hỏi "ai đã chuyển món này sang Stu 1, từ studio nào?" | ✅ Đạt | Có dòng luân chuyển | ST-06 (22/12 16:35) |

### UAT Quản kho

| Bước | Việc | Kết quả | Thấy gì | Nguồn |
|---|---|---|---|---|
| **[QK-01](../uat/02-quan-kho.md)** | **Đầu ngày: số liệu 3 kho đúng và khớp nhau** | | | |
| QK-01.1 | Tổng quan: ghi Trong kho, Đang ở studio, Đang mượn, Đang vận chuyển, Sắp hết hạn, Lưu kho lâu | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 21; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 21; Tồn kho › ô Đang trong kho = 21 | QK-08, QK-09 (22/12 16:35) |
| QK-01.2 | So từng số với trang Tồn kho, Xuất studio, Khoản mượn, Vận chuyển | ⚠️ Cần xem | Cần chú ý 4 món; Xuất studio 2 món. Chỉ có ở Cần chú ý: …000121, …000142 (có thể là dữ liệu mẫu không có phiếu xuất) | QK-08, QK-09, QK-20, QK-23 (22/12 16:35) |
| QK-01.3 | Lọc theo từng kho (Lucky, Min, Mit) | ⚠️ Cần xem | Thẻ RFID đã gán: Toàn kho 29, Lucky + Min + Mit = 22 + 1 + 2 = 25; Đang mượn: Toàn kho 3, Lucky + Min + Mit = 3 + 0 + 0 = 3; Trong kho: Toàn kho 21, Lucky + Min + Mit = 1; Trong kho 21 (cộng 3 kho 18); đã xuất chưa về 8 (cộng 5); thất lạc 0 (cộng 0). Phần lệch là món không thuộc kho nào, cần đối chiếu | QK-10, QK-39 (22/12 16:35) |
| QK-01.4 | Đối soát tồn | ✅ Đạt | 0 + 42 + 231 − 247 − 5 = 21; trang ghi Tồn cuối 21 | QK-38 (22/12 16:35) |
| **[QK-02](../uat/02-quan-kho.md)** | **Theo dõi hàng ra studio và luân chuyển giữa các studio** | | | |
| QK-02.1 | Khi Lucky mang 2 món ra Stu 3 (UAT-PC-03 bước 1) | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 | ST-10 (22/12 16:35) |
| QK-02.2 | Khi Lucky chuyển 1 món sang Stu 1 | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 | ST-10, ST-04 (22/12 16:35) |
| QK-02.3 | Hỏi "món này đã qua những studio nào hôm nay?" | ✅ Đạt | Lịch sử thẻ có 4/4 chặng. Ghi nhận: mục Xuất studio chỉ hiện vị trí cuối: Xuất studio (2) Stu 2 | ST-06b (22/12 16:35) |
| QK-02.4 | Món quá hạn mang về | ⚠️ Cần xem | Chưa thử được vì không đặt được hạn đã qua (xem UAT-PC-03 bước 9). Đặt hạn ngày mai rồi xem lại vào hôm sau | UAT 15/12 16:27 |
| **[QK-03](../uat/02-quan-kho.md)** | **Duyệt yêu cầu mượn** | | | |
| QK-03.1 | Người mượn gửi yêu cầu qua link | ✅ Đạt | Gửi yêu cầu từ link được; Quản kho thấy phiếu Chờ duyệt và có thông báo ở chuông. Thu hồi link xong thì link báo không hợp lệ | UAT 15/12 16:18 |
| QK-03.2 | Duyệt một phiếu, từ chối một phiếu (ghi lý do) | ✅ Đạt | Đã từ chối. Hộp thoại ghi "Từ chối yêu cầu mượn 5dd192a3-9468-…?": hiện mã UUID khó hiểu thay vì tên / mã phiếu | MF-01, MF-02, MF-03 (22/12 16:35) |
| QK-03.3 | Quản kho A và Lucky cùng bấm duyệt một phiếu | ✅ Đạt | Trang của Lucky tự cập nhật sang "đã duyệt" khi chưa tải lại: không còn nút Duyệt để bấm lần hai; người duyệt: Quản kho A | MF-04 (22/12 16:35) |
| QK-03.4 | Phiếu đã quá hạn trả mà vẫn chờ duyệt | ⚠️ Cần xem | 2 phiếu đã qua hạn trả vẫn chờ duyệt, vẫn có nút Duyệt: Lotion Cân Bằng Ẩm & Hỗ Trợ Làm Dịu Da Snowy Region 160ml · . Đề xuất: không cho duyệt khi hạn trả đã qua | QK-26 (22/12 16:35) |
| **[QK-04](../uat/02-quan-kho.md)** | **Xử lý cảnh báo cận date và lưu kho lâu** | | | |
| QK-04.1 | Cần chú ý → Sắp hết hạn | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 53460000000000000000002F Kho Lucky LUCKY – 11 thg 1, 2027 Còn 20 ngày | CB-01, CB-03, QK-16 (22/12 16:35) |
| QK-04.2 | Lưu kho lâu: màu cam (3 tháng), đỏ (9 tháng), nhắc 1 năm | ⚠️ Cần xem | Không hiện: Lưu kho lâu tính theo "Lên kệ từ" (lần cuối món về kệ), không theo Ngày nhận. Món nhận từ 3 tháng trước nhưng vừa đi live về sẽ không bị cảnh báo: cần nhóm ch; Không thấy mốc 1 năm trong trang Cần chú ý và Cấu hình (chỉ có cam, đỏ) | CB-09, CB-10, CB-11 (22/12 16:35) |
| QK-04.3 | Giao PIC chính quyết trả brand; PIC chính hoặc PIC phụ thanh lý | ✅ Đạt | Trạng thái: Đã rời kho; trong kho 19 → 18; lịch sử: Đã xuất kho: Thanh lý / Đã thêm đơn vị | RK-06, RK-03b (22/12 16:35) |
| QK-04.4 | Thông báo 8 giờ sáng | ⏳ Chưa làm | Phải chờ tới 8 giờ sáng, xem chuông 2 ngày liền |  |
| QK-04.5 | Món đã mở bao bì có thời hạn sau mở (PAO) | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 53460000000000000000002F Kho Lucky LUCKY 22 thg 11, 2026 PAO 2 tháng 31 thg 12, 2027 Sau mở: 22 thg 1, 2027 Còn | CB-04, CB-05, CB-06 (22/12 16:35) |
| **[QK-05](../uat/02-quan-kho.md)** | **Khi có chênh lệch: truy ra ai làm gì** | | | |
| QK-05.1 | Tra cứu EPC món đó | ✅ Đạt | Tra món …000012: trạng thái "Trong kho", có nơi cất | UAT 15/12 15:45 |
| QK-05.2 | Đọc Lịch sử thẻ (H1) | ✅ Đạt | Lịch sử thẻ mới nhất: Đã mang về từ studio → Kho Lucky PIC phụ A 15:31 15 thg 12 Đã đưa lên studio → Stu 3 LUCKY 14:59 15 thg 12 Người mượn đã trả → Kho Lucky PIC phụ A 14:52 15 thg 12 Đã cho mượn → TEST-AUTO Người mượn kiểm thử K | UAT 15/12 15:45 |
| QK-05.3 | Tồn kho → Nhật ký ra / vào kho (H3), lọc theo sản phẩm | ✅ Đạt | Lọc theo mã ra 25 dòng, đều của món này; mới nhất: 15:31 15 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …00000012 Nhập lại kho Stu 3 → Kho Lucky +1 10 → 11 PIC phụ A | UAT 15/12 15:45 |
| QK-05.4 | Nhật ký thao tác (H4), lọc theo người | ⚠️ Cần xem | Quản kho không mở được Nhật ký thao tác nên chưa đối chiếu được theo người. Chờ chốt như UAT-QK-07 bước 2 | UAT 15/12 15:45 |
| QK-05.5 | Mở phiếu liên quan (mượn H5 / studio H6 / vận chuyển H7) | ✅ Đạt | Trang món có các mục Khoản mượn, Xuất studio, Vận chuyển; ảnh và chữ ký của phiếu mượn xem ở UAT-PC-05 bước 4 | UAT 15/12 15:45 |
| **[QK-06](../uat/02-quan-kho.md)** | **Báo cáo tháng / quý** | | | |
| QK-06.1 | Tồn kho → biểu đồ theo Tháng, Quý | ✅ Đạt | 5/5 kỳ ra biểu đồ khác nhau | QK-12, QK-38 (22/12 16:35) |
| QK-06.2 | Xuất Excel | ✅ Đạt | 556 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky', 'Kho Mit'] | MF-15 (22/12 16:35) |
| QK-06.3 | Lịch sử thẻ của món đi lại nhiều lần | ⚠️ Cần xem | Đọc được từng dòng, nhưng món đi lại nhiều thì phải lật trang (Trang 1/5) và không có ô lọc (G10) | UAT 15/12 15:45 |
| **[QK-07](../uat/02-quan-kho.md)** | **Phạm vi quyền của Quản kho** | | | |
| QK-07.1 | Mở `/panel/config`, `/panel/team`, `/panel/import` | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import, /panel/samples/exit-reasons | QK-03 (22/12 16:35) |
| QK-07.2 | Mở `/panel/audit` | ⚠️ Cần xem | Quản kho không mở được Nhật ký thao tác, bị đưa về Tổng quan. Việc trên Hub đã gỡ theo yêu cầu 16/12/2026; cần chốt Quản kho có cần xem trang này không | UAT 15/12 15:45 |

### UAT PIC chính

| Bước | Việc | Kết quả | Thấy gì | Nguồn |
|---|---|---|---|---|
| **[PC-01](../uat/03-pic-chinh.md)** | **Chỉ thấy và chỉ làm trong Kho Lucky** | | | |
| PC-01.1 | Đăng nhập, xem menu | ✅ Đạt | Đủ 12 mục | PC-01, PC-05 (22/12 16:35) |
| PC-01.2 | Mở Sản phẩm, Đơn vị, Tồn kho | ✅ Đạt | Bị chặn | PC-04, PC-02 (22/12 16:35) |
| PC-01.3 | Dán link chi tiết một sản phẩm của Kho Mit (xin Quản kho A gửi) | ⚠️ Cần xem | Vẫn xem được trang sản phẩm Kho Mit, không có nút sửa, xoá. Tài liệu UAT ghi phải bị chặn; cần chốt chỉ xem có được không | UAT 15/12 16:25 |
| PC-01.4 | Mở `/panel/samples`, `/head`, `/panel/config` | ✅ Đạt | Bị chặn | PC-04, PC-05, PC-06 (22/12 16:35) |
| **[PC-02](../uat/03-pic-chinh.md)** | **Nhận hàng về kho, gắn thẻ và nhập hàng không thẻ** | | | |
| PC-02.1 | Ghi lại số đầu buổi: Tồn kho "Đang trong kho", Đơn vị "N thẻ đã gán · M hàng không thẻ" | ✅ Đạt | Hàng không thẻ 29 → 30; Tồn trong kho 17 → 18 | PP-10* (22/12 16:35) |
| PC-02.2 | Gắn thẻ 2 món `TEST`: quét thẻ, chọn sản phẩm, khu vực, mục đích **Daily**, tình trạng **Còn nguyên**, HSD | ⏳ Chưa làm | Form Gắn thẻ chỉ nhận thẻ quét từ máy cầm tay, không gõ mã được |  |
| PC-02.3 | Quét lại một thẻ vừa gắn | ⏳ Chưa làm | Như bước 2: cần máy cầm tay |  |
| PC-02.4 | Nhập 1 món **không thẻ** (Nhập hàng không thẻ → Chọn từ danh sách), mục đích **Event** | ✅ Đạt | Hàng không thẻ 29 → 30; Tồn trong kho 17 → 18 | PP-10* (22/12 16:35) |
| PC-02.5 | Chọn tình trạng **Hư hỏng** mà không ghi chú | ✅ Đạt | Như UAT-AD-03 bước 2: tình trạng bật Bắt buộc ghi chú mà để trống thì không lưu | UAT 15/12 16:22 |
| PC-02.6 | Mở danh sách Mục đích sử dụng | ⚠️ Cần xem | Minigame vẫn còn trong danh sách Mục đích sử dụng (ISS-20) | AD-53 (22/12 16:35) |
| **[PC-03](../uat/03-pic-chinh.md)** | **Đi live: mang ra studio, **luân chuyển giữa các studio**, mang về** | | | |
| PC-03.1 | Xuất studio → **Mang ra studio**: quét 2 món `TEST`, chọn **Stu 3**, đặt hạn mang về hôm nay 18:00 | ✅ Đạt | 2/2 dòng ở Stu 3; trong kho 18 → 16 | ST-01, MF-10 (22/12 16:35) |
| PC-03.2 | Mở cửa sổ Quản kho A: Tổng quan, Cần chú ý → Đang ở studio | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 | ST-10 (22/12 16:35) |
| PC-03.3 | **Luân chuyển 1 món sang Stu 1**: dòng của món → biểu tượng sửa → Vị trí studio **Stu 1** → Lưu | ✅ Đạt | B: Stu 1; A: Stu 3 | ST-02 (22/12 16:35) |
| PC-03.4 | Lọc Xuất studio theo Vị trí studio Stu 1, rồi Stu 3 | ✅ Đạt | Stu 1 1 món, Stu 2 0 món, Stu 3 3 món | ST-04 (22/12 16:35) |
| PC-03.5 | Xem Tồn kho sau khi luân chuyển | ✅ Đạt | Trong kho 16 → 16 | ST-03 (22/12 16:35) |
| PC-03.6 | Luân chuyển tiếp món đó sang **Stu 2**, rồi đổi **hạn mang về** sang ngày mai | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Dove 53460000000000000000002F Stu 2 16:14 22 thg 12 PIC phụ A 00:00 23 thg 12 | ST-05 (22/12 16:35) |
| PC-03.7 | Luân chuyển một món **đã báo thất lạc** hoặc **đã mang về** | ✅ Đạt | Dòng đã báo thất lạc có 0 nút sửa; dòng đã mang về không có nút sửa (ST-07) | UAT 15/12 15:52 |
| PC-03.8 | **Mang về** món ở Stu 3, chọn tình trạng sử dụng "Còn nguyên" | ✅ Đạt | Trước khi mang ra: trong kho 18, chưa về 5; sau khi mang về: 18, 5 | PP-16b, MF-11 (22/12 16:35) |
| PC-03.9 | Để món ở Stu 2 qua hạn | ❌ Không đạt | Ô hôm nay trên lịch bị mờ, không bấm được. Gõ tay ngày hôm nay rồi bấm Lưu thì báo "Đã lưu" nhưng hạn không được lưu. Đặt ngày mai thì lưu được. Vì vậy chưa tạo được món quá hạn để xem tab Quá hạn<br>**Cách test:** Xuất studio, bấm biểu tượng sửa ở một món đang ở studio. Chọn Hạn mang về là hôm nay rồi bấm Lưu. Xem lại dòng đó.<br>**Đúng ra:** Lưu được hạn hôm nay (đi live trong ngày là chuyện thường). Ngày không hợp lệ thì phải báo lỗi, không báo "Đã lưu". | UAT 15/12 16:27 |
| PC-03.10 | Mang về món còn lại | ✅ Đạt | Trước khi mang ra: trong kho 18, chưa về 5; sau khi mang về: 18, 5 | PP-16b, ST-11 (22/12 16:35) |
| PC-03.11 | Vận chuyển → Tạo phiếu, quét món đang ở Stu 3, lý do **Trả brand** | ✅ Đạt | Quét món ở Stu 3 vào phiếu Trả brand được; không cần nhắc (chốt 15/12/2026) | UAT 15/12 16:07 |
| PC-03.12 | Tạo phiếu | ❌ Không đạt | Món sang Chờ xuất kho, nhưng trong kho 7 → 8: hệ thống tự ghi "Đã mang về từ studio → Kho Lucky" dù món chưa về kho | UAT 15/12 16:07 |
| PC-03.13 | Bàn giao shipper: chụp ảnh lúc đưa hàng → Xác nhận → Đã giao | ❌ Không đạt | Giao xong món Đã rời kho, có dòng "Đã trả về thương hiệu". Nhưng lịch sử không cho thấy món đi thẳng từ Stu 3: có dòng mang về kho khống | UAT 15/12 16:07 |
| PC-03.14 | (Phiếu khác) Tạo rồi huỷ phiếu | ✅ Đạt | Sau khi huỷ, món ở studio | ST-13 (22/12 16:35) |
| **[PC-04](../uat/03-pic-chinh.md)** | **Báo thất lạc ở studio và tìm thấy lại** | | | |
| PC-04.1 | Mang 1 món `TEST` ra Stu 2 | ✅ Đạt | Món …00001E ở Stu 2 | UAT 15/12 15:51 |
| PC-04.2 | Dòng của món → **Báo thất lạc**, ghi lý do | ❌ Không đạt | Nút Báo thất lạc đã ra khỏi hộp sửa, hộp xác nhận mới không có ô ghi lý do. Muốn có lý do phải sửa Ghi chú, bấm Lưu rồi mới báo: khi đó tab Thất lạc hiện đúng ghi chú, nhưng trang của món vẫn không có<br>**Cách test:** Xuất studio, bấm sửa ở món đang ở Stu 2, gõ lý do vào ô Ghi chú, bấm Báo thất lạc › Xác nhận thất lạc. Mở tab Thất lạc và trang của món.<br>**Đúng ra:** Lý do được lưu và xem lại được. **Ví dụ:** gõ "quên ở bàn live" thì dòng Thất lạc phải hiện câu đó. | UAT 18/12 17:09 |
| PC-04.3 | Quản kho A xem Cần chú ý | ❌ Không đạt | Quản kho thấy món ở Cần chú ý, trạng thái Thất lạc. Nhưng dòng đó không ghi vị trí cuối Stu 2, không ghi ai báo; phải mở món ra xem Lịch sử thẻ mới biết<br>**Cách test:** Báo thất lạc một món đang ở Stu 2. Quản kho mở Cần chú ý › Đang mượn / thất lạc.<br>**Đúng ra:** Dòng đó ghi vị trí cuối là Stu 2 và tên người báo, để biết đi tìm ở đâu, hỏi ai. | UAT 15/12 15:52 |
| PC-04.4 | Tra cứu EPC món đó → **Báo đã tìm thấy** | ✅ Đạt | Tìm thấy xong món ở trạng thái "Trong kho"; lịch sử: Đã tìm thấy → Kho Lucky / Đã báo thất lạc → Stu 2. Cần chốt: về kho hay về lại studio | UAT 15/12 15:53 |
| **[PC-05](../uat/03-pic-chinh.md)** | **Cho mượn trọn vòng: yêu cầu → duyệt → bàn giao → trả** | | | |
| PC-05.1 | Khoản mượn → **Tạo yêu cầu mượn**: người mượn `TEST`, mục đích, hạn trả +7 ngày, quét **món A** | ⚠️ Cần xem | Chỉ giữ chỗ món sau khi duyệt: phiếu Chờ duyệt thì vẫn mang món đó ra studio được, duyệt rồi thì bị chặn. Tài liệu UAT ghi giữ từ lúc gửi yêu cầu. Cần chốt | UAT 15/12 15:59 |
| PC-05.2 | Lucky **tự duyệt** phiếu | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt | MF-12b (22/12 16:35) |
| PC-05.3 | **Bàn giao**: ô "Chọn đơn vị" | ✅ Đạt | 16 thẻ để chọn, đều của sản phẩm TEST-AUTO; đã chọn thẻ …00002F (thẻ quét lúc yêu cầu …00002F). Góp ý G3: nên chọn sẵn thẻ đã quét | PC-36*, MF-12d (22/12 16:35) |
| PC-05.4 | Bàn giao kèm chữ ký người mượn, ảnh lúc giao | ✅ Đạt | Chữ ký lưu được, phiếu Đang mượn, tồn −1. Ảnh lúc giao: bấm Lưu thay đổi trước rồi Bàn giao đơn vị thì ảnh còn (đúng cách dùng, chốt 16/12/2026) | UAT 15/12 16:15 |
| PC-05.5 | Bàn giao **không chữ ký, không ảnh** (phiếu thứ hai) | ✅ Đạt | Bàn giao không chữ ký, không ảnh vẫn qua (không bắt buộc); danh sách phiếu ghi rõ "Bàn giao không chữ ký (LUCKY)" | UAT 15/12 16:02 |
| PC-05.6 | Người mượn trả: **Ghi nhận trả**, chọn tình trạng, chụp ảnh lúc trả | ✅ Đạt | chọn tình trạng Đã dùng cần ghi chú, thêm ảnh lúc trả; phiếu Đã trả; tồn trở lại 7; hồ sơ có ảnh lúc trả | UAT 15/12 16:15 |
| PC-05.7 | Để một phiếu quá hạn trả | ⏳ Chưa làm | Không tạo phiếu quá hạn: hệ thống nhắc qua Zalo tới số điện thoại trong hồ sơ người mượn. Cần một số thật của nhóm để thử |  |
| **[PC-06](../uat/03-pic-chinh.md)** | **Gửi vận chuyển trả brand** | | | |
| PC-06.1 | Vận chuyển → Tạo phiếu: quét 1 món `TEST`, lý do **Trả brand**, hãng **Tài xế riêng**, người nhận, mã vận đơn | ✅ Đạt | Phiếu PX-0069 | PP-20a (22/12 16:35) |
| PC-06.2 | Chưa chụp ảnh lúc đưa hàng ở mục Ảnh & video bàn giao shipper, bấm **Xác nhận đã bàn giao** | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng | BR-ảnh (22/12 16:35) |
| PC-06.3 | Bàn giao shipper: chụp ảnh lúc đưa hàng → Xác nhận → Đang giao → Đã giao | ✅ Đạt | PX-0070: Giao cho vận chuyển → Đang giao → Đã giao | RK-05b, RK-05d (22/12 16:35) |
| PC-06.4 | Thêm vào phiếu một món đang ở phiếu khác hoặc đang mượn | ✅ Đạt | Món đang mượn: bị chặn (Đơn vị không ở trên kệ); món ở phiếu khác: bị chặn (Đơn vị không ở trên kệ) | UAT 15/12 16:01 |
| PC-06.5 | Phiếu thứ hai: tạo rồi **Huỷ phiếu** | ✅ Đạt | Món …00002F trước khi tạo phiếu: trong kho; tồn trong kho trước 18, sau khi huỷ 18 | PP-20b (22/12 16:35) |
| PC-06.6 | Tìm lý do **Chuyển kho** | ⚠️ Cần xem | Chưa có, trong khi bộ lọc ở trang Vận chuyển lại có (ISS-19) | AD-59 (22/12 16:35) |
| **[PC-07](../uat/03-pic-chinh.md)** | **Rời kho hẳn: trả brand, thanh lý, tiêu hủy** | | | |
| PC-07.1 | Chọn 1 món `TEST` sắp hết hạn → **Tiêu hủy**, lý do ghi hay để trống đều được | ✅ Đạt | Tiêu hủy đúng: tồn −1, lịch sử và nhật ký có dòng Tiêu hủy. Để trống lý do vẫn được: đúng (chốt lại 21/12/2026) | UAT 21/12 13:20 |
| PC-07.2 | PIC phụ thử tiêu hủy | ✅ Đạt | Tiêu hủy được: trạng thái Đã tiêu hủy, trong kho 20 → 19 | RK-03b (22/12 16:35) |
| PC-07.3 | Tìm lại món đã tiêu hủy | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness MÃ TẠO 534600000000000000000030 Event Đã rời kho · Thanh lý Kho Lucky LUCKY PIC phụ A – | RK-07, RK-08 (22/12 16:35) |
| PC-07.4 | **Xuất kho** lý do Tặng / tiêu hao, rồi lý do Thanh lý | ✅ Đạt | Tặng: lịch sử ghi "Đã tặng / tiêu hao tại kho". Thanh lý: ghi "Đã xuất kho: Thanh lý". Cả hai lần tồn kho giảm 1, món rời kho | UAT 18/12 17:13 |
| PC-07.5 | Xuất với lý do cần ghi chú mà để trống | ⚠️ Cần xem | Web đã bỏ lý do "Xuất kho (lý do khác)". Ba lý do còn lại (Trả brand, Tặng / tiêu hao, Thanh lý) đều không bắt ghi chú. Cần chốt có lý do nào phải ghi chú không | UAT 21/12 13:20 |
| PC-07.6 | Món xuất nhầm: **Trả về kho** | ✅ Đạt | Trạng thái: Trong kho; trong kho 20 → 21; lịch sử: Hoàn về kho → Kho Lucky / Đã tặng / tiêu hao tại kho / Đã thêm đơn vị | RK-04 (22/12 16:35) |
| **[PC-08](../uat/03-pic-chinh.md)** | **Tồn kho, cảnh báo, kiểm kê cuối ngày** | | | |
| PC-08.1 | So Tổng quan với Tồn kho và Đơn vị sau khi làm xong UAT-PC-02 → 06 | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 22; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 22 (trong đó 12 món không có thẻ RFID) | PC-56 (22/12 16:35) |
| PC-08.2 | Đối soát tồn: Tồn đầu + Nhập − Xuất = Tồn cuối | ✅ Đạt | 0 + 39 + 227 − 244 − 5 = 17; trang ghi Tồn cuối 17 | PC-58 (22/12 16:35) |
| PC-08.3 | Nhật ký ra / vào kho, lọc từng nghiệp vụ | ✅ Đạt | Nhập mới 25; Nhập lại kho 25; Đi live studio 25; Cho mượn 25; Gửi vận chuyển 7; Tiêu hủy 5; Thất lạc 25 dòng ở trang đầu | QK-41, RK-05e (22/12 16:35) |
| PC-08.4 | Cần chú ý: Sắp hết hạn, Lưu kho lâu | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 53460000000000000000002F Kho Lucky LUCKY – 11 thg 1, 2027 Còn 20 ngày | CB-01, CB-10, CB-12 (22/12 16:35) |
| **[PC-09](../uat/03-pic-chinh.md)** | **Quản lý PIC phụ của mình** | | | |
| PC-09.1 | Nhân viên → xem PIC phụ A | ✅ Đạt | Thấy PIC phụ A, có nút Thêm và Gỡ (chỉ xem, không bấm) | PC-61 (22/12 16:35) |
| PC-09.2 | Mở trang Shop bằng Lucky, rồi bằng PIC phụ A | ✅ Đạt | Không cần gán từng shop: PIC chính và PIC phụ quản lý chung mọi shop của PIC chính (chốt 16/12/2026). PIC phụ A và Lucky thấy cùng 2 shop: dove_store, vanish_official | UAT 16/12 xem lại |

### UAT PIC phụ

| Bước | Việc | Kết quả | Thấy gì | Nguồn |
|---|---|---|---|---|
| **[PP-01](../uat/04-pic-phu.md)** | **Nhận một lô hàng 20 món và dán tem** | | | |
| PP-01.1 | Quét liên tục 20 thẻ bằng máy cầm tay | ⏳ Chưa làm | Cần máy cầm tay và 20 thẻ thật |  |
| PP-01.2 | Gán cả 20 thẻ cho cùng 1 sản phẩm, điền thông tin chung một lần | ⏳ Chưa làm | Cần máy cầm tay và 20 thẻ thật |  |
| PP-01.3 | Bấm giờ từ lúc quét đến lúc lưu xong | ⏳ Chưa làm | Cần người thật bấm giờ |  |
| PP-01.4 | Tắt mạng giữa chừng rồi bật lại | ⏳ Chưa làm | Cần thẻ đã quét từ máy cầm tay |  |
| PP-01.5 | Làm lại bước 1, 2 trên điện thoại | ⏳ Chưa làm | Phần quét cần máy cầm tay. Riêng form nhập trên màn hình điện thoại đã đạt (PP-13) |  |
| **[PP-02](../uat/04-pic-phu.md)** | **Nhập hàng trả brand / event không dán tem** | | | |
| PP-02.1 | Nhập hàng không thẻ → chọn sản phẩm `TEST`, mục đích **Event**, khu vực, HSD | ✅ Đạt | Hàng không thẻ 29 → 30; Tồn trong kho 17 → 18 | PP-10* (22/12 16:35) |
| PP-02.2 | Tra cứu bằng mã đơn vị vừa cấp | ✅ Đạt | Tìm thấy 1/2; mã lạ báo không xác định | PP-25 (22/12 16:35) |
| **[PP-03](../uat/04-pic-phu.md)** | **Soạn hàng đi live, chuyển studio giữa phiên, nhận về** | | | |
| PP-03.1 | Mang 1 món `TEST` ra **Stu 3** | ✅ Đạt | Trong kho 18 → 17; Đã xuất chưa về 5 → 6 | PP-16a (22/12 16:35) |
| PP-03.2 | Giữa phiên, chuyển món sang **Stu 1** (nút sửa trên dòng → Vị trí studio) | ✅ Đạt | B: Stu 1; A: Stu 3 | ST-02, ST-03 (22/12 16:35) |
| PP-03.3 | Mang về, chọn tình trạng sử dụng | ✅ Đạt | Trước khi mang ra: trong kho 18, chưa về 5; sau khi mang về: 18, 5 | PP-16b (22/12 16:35) |
| PP-03.4 | Mang ra studio một món đang cho mượn hoặc đang trong phiếu vận chuyển | ✅ Đạt | Món đang mượn: form ghi "Đang cho mượn", bấm Mang ra thì không cho. Món ở phiếu vận chuyển: ghi "Chờ xuất kho", cũng không cho | UAT 15/12 16:01 |
| PP-03.5 | Chuyển tiếp sang **Stu 2** rồi mới mang về (đi đủ 3 studio) | ✅ Đạt | 16:18 22 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …0000002F Nhập lại kho Stu 2 → Kho Lucky +1 17 → 18 PIC phụ A | ST-11 (22/12 16:35) |
| PP-03.6 | Một món khác đang ở Stu 3: brand lấy luôn, tạo phiếu Trả brand từ studio | ❌ Không đạt | Không nhắc là đúng (chốt 15/12/2026); nhưng lịch sử ghi khống "Đã mang về từ studio → Kho Lucky" dù món chưa về kho | UAT 15/12 16:07 |
| **[PP-04](../uat/04-pic-phu.md)** | **Giao hàng cho người mượn và nhận trả** | | | |
| PP-04.1 | Tạo yêu cầu mượn, quét món A | ✅ Đạt | Mã đơn vị 53460000000000000000002F; có phiếu của TEST-AUTO Người mượn kiểm thử | PP-17a (22/12 16:35) |
| PP-04.2 | PIC phụ A **duyệt** phiếu | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt | PP-18 (22/12 16:35) |
| PP-04.3 | Bàn giao: chỉ chọn được món A; người mượn ký | ✅ Đạt | Ô Chọn đơn vị phải tự chọn; chỉ có món cùng sản phẩm (đúng thiết kế, PC-36*); người mượn ký qua link: được | UAT 15/12 16:00 |
| PP-04.4 | Nhận trả | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 17 → 18 | PP-17c (22/12 16:35) |
| **[PP-05](../uat/04-pic-phu.md)** | **Không làm được việc ngoài quyền** | | | |
| PP-05.1 | Mở `/head`, `/panel/config`, `/panel/team`, `/panel/import` | ✅ Đạt | Bị chặn đúng ở: /head | PP-02, PP-03 (22/12 16:35) |
| PP-05.2 | Mở `/staff/samples/new` (tạo sản phẩm) | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new | PP-07 (22/12 16:35) |
| PP-05.3 | Mở `/panel/samples`, dán link món của Kho Mit | ✅ Đạt | Bị chặn | PP-04, PP-08 (22/12 16:35) |
| PP-05.4 | Mở "Nhân viên của tôi" (`/staff/mine/staff`) | ✅ Đạt | Menu không có mục Nhân viên. Ghi nhận: gõ thẳng link thì trang vẫn mở | PP-06 (22/12 16:35) |
| PP-05.5 | Khoản mượn: chọn nhiều phiếu | ⚠️ Cần xem | Chọn 2 phiếu thì nút Xoá SÁNG, PIC phụ bấm được (không bấm thử). Tài liệu UAT ghi không có nút Xoá; cần chốt PIC phụ có được xoá phiếu không (PP-19) | UAT 15/12 16:25 |
| PP-05.6 | Tiêu hủy một món, thanh lý một món thuộc kho mình | ✅ Đạt | PIC phụ tiêu hủy, PIC chính thanh lý đều được. Tiêu hủy không bắt ghi lý do: đúng (chốt lại 21/12/2026) | UAT 21/12 13:20 |
| PP-05.7 | Mở `/panel/scans` | ✅ Đạt | Bị đưa về trang của mình, không xem được lượt quét | UAT 15/12 16:25 |
| **[PP-06](../uat/04-pic-phu.md)** | **Cuối ca: kiểm lại hàng mình đã động vào** | | | |
| PP-06.1 | Tồn kho → Nhật ký ra / vào kho, lọc người PIC phụ A, hôm nay | ✅ Đạt | Gõ "PIC phụ A" vào ô tìm: 25 dòng trang đầu, đều do PIC phụ A làm; mới nhất: 16:22 15 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …0000001F Nhập lại kho TEST-AUTO Stu 9 (1621) → Kho Lucky +1 6 → 7 PIC phụ A | UAT 15/12 16:25 |
| PP-06.2 | So Tổng quan với trang Đơn vị và Tồn kho | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 22; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 22 (trong đó 12 món không có thẻ RFID) | PP-24a, PP-24c (22/12 16:35) |
| PP-06.3 | Xuất studio → tab Đang ở studio | ✅ Đạt | Tab Đang ở studio còn 0 món của kho mình sau khi trả hết; Tồn kho: trong kho 7, chưa về 1 | UAT 15/12 16:24 |

### Dữ liệu bộ UAT đã ghi lên staging

Toàn bộ trên dữ liệu TEST-AUTO. Cột cuối cho biết đã trả lại chưa.

| Giờ | Tài khoản | Việc | Trên cái gì | Trả lại |
|---|---|---|---|---|
| 15/12 15:31:23 | PIC phụ | Báo đã tìm thấy | Món 00001D | (đây là bước hoàn tác) |
| 15/12 15:31:36 | PIC phụ | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:31:50 | PIC phụ | Mang về từ studio | Món 000012 | (đây là bước hoàn tác) |
| 15/12 15:32:41 | admin | Thêm vị trí studio | TEST-AUTO Stu 9 | Xoá ở bước cuối |
| 15/12 15:32:47 | admin | Đổi tên vị trí studio | TEST-AUTO Stu 9 → TEST-AUTO Stu 9 (đã sửa) | Xoá ở bước cuối |
| 15/12 15:33:43 | admin | Thêm vị trí studio | TEST-AUTO Stu 9 | Xoá ở bước cuối |
| 15/12 15:33:50 | admin | Đổi tên vị trí studio | TEST-AUTO Stu 9 → TEST-AUTO Stu 9 (đã sửa) | Xoá ở bước cuối |
| 15/12 15:34:03 | PIC phụ | Mang ra studio | Món 00001F → TEST-AUTO Stu 9 (đã sửa) | Mang về ở bước sau |
| 15/12 15:34:45 | admin | Thêm Tình trạng nhập hàng (bắt buộc ghi chú) | TEST-AUTO Tình trạng | Xoá ở bước cuối |
| 15/12 15:35:17 | admin | Xoá Tình trạng nhập hàng | TEST-AUTO Tình trạng | (đây là bước hoàn tác) |
| 15/12 15:35:23 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích đang dùng | Xoá ở bước cuối |
| 15/12 15:35:40 | admin | Sửa đơn vị | Món 00001E: Mục đích sử dụng → TEST-AUTO Mục đích đang dùng | Trả về Event ở bước sau |
| 15/12 15:35:46 | admin | Đổi tên Mục đích sử dụng đang có món dùng | TEST-AUTO Mục đích đang dùng → TEST-AUTO Mục đích đổi tên | Xoá ở bước cuối |
| 15/12 15:36:07 | admin | Sửa đơn vị | Món 00001E: Mục đích sử dụng → Event | Trả về Event ở bước sau |
| 15/12 15:36:39 | lucky | Mang ra studio | Món 00001E → Stu 2 | Mang về ở bước sau |
| 15/12 15:36:58 | lucky | Báo thất lạc | Món 00001E đang ở Stu 2 | Báo đã tìm thấy ở bước sau |
| 15/12 15:37:39 | PIC phụ | Mang ra studio | Món 00001D → Stu 2 | Mang về ở bước sau |
| 15/12 15:37:47 | PIC phụ | Sửa dòng xuất studio | Món 00001D: hạn mang về → 14/12/2026 | Mang về kho ở bước sau |
| 15/12 15:38:04 | PIC phụ | Sửa dòng xuất studio | Món 00001D: hạn mang về → 15/12/2026 | Mang về kho ở bước sau |
| 15/12 15:38:44 | PIC phụ | Mang về từ studio | Món 00001D | (đây là bước hoàn tác) |
| 15/12 15:39:24 | PIC phụ | Báo đã tìm thấy | Món 00001E | (đây là bước hoàn tác) |
| 15/12 15:39:37 | PIC phụ | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:40:19 | admin | Xoá vị trí studio | TEST-AUTO Stu 9 (đã sửa) | (đây là bước hoàn tác) |
| 15/12 15:40:29 | admin | Xoá vị trí studio | TEST-AUTO Stu 9 | (đây là bước hoàn tác) |
| 15/12 15:40:39 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích đổi tên | (đây là bước hoàn tác) |
| 15/12 15:41:03 | admin | Sửa đơn vị | Món 00001E: bật hoặc tắt nhãn Event | Bỏ nhãn ở bước sau |
| 15/12 15:41:15 | PIC phụ | Mang ra studio | Món 00001F → Stu 2 | Mang về ở bước sau |
| 15/12 15:42:03 | PIC phụ | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:42:03 | PIC phụ | Sửa hạn mang về 3 lần | 00001F | Đã mang về |
| 15/12 15:42:52 | lucky | Mang ra studio | Món 00001F → Stu 2 | Mang về ở bước sau |
| 15/12 15:43:11 | lucky | Báo thất lạc | Món 00001F đang ở Stu 2 | Báo đã tìm thấy ở bước sau |
| 15/12 15:44:21 | admin | Cấu hình: đổi mốc lưu kho | cam 90 → 30, đỏ 270 → 50 | Trả về 90 / 270 ngay sau khi xem |
| 15/12 15:44:43 | admin | Cấu hình: trả lại mốc lưu kho | cam 90, đỏ 270 | (đây là bước hoàn tác) |
| 15/12 15:46:13 | admin | Nhập file thương hiệu | TEST-AUTO Thương hiệu nhập file | Xoá ngay |
| 15/12 15:47:41 | lucky | Mang ra studio | Món 00001E → Stu 2 | Mang về ở bước sau |
| 15/12 15:48:01 | lucky | Báo thất lạc | Món 00001E đang ở Stu 2 | Báo đã tìm thấy ở bước sau |
| 15/12 15:48:46 | lucky | Báo đã tìm thấy | Món 00001E | (đây là bước hoàn tác) |
| 15/12 15:49:11 | admin | Cấu hình: đổi mốc lưu kho | cam 90 → 30, đỏ 270 → 50 rồi 70 | Trả về 90 / 270 ngay sau khi xem |
| 15/12 15:49:45 | admin | Cấu hình: trả lại mốc lưu kho | cam 90, đỏ 270 | (đây là bước hoàn tác) |
| 15/12 15:50:06 | admin | Nhập file thương hiệu | TEST-AUTO Thương hiệu nhập file | Xoá ngay |
| 15/12 15:50:30 | admin | Nhập file sản phẩm (2 dòng trùng Item ID) | 0 sản phẩm TEST-AUTO SP file | Không ghi gì |
| 15/12 15:51:11 | admin | Nhập file thương hiệu | TEST-AUTO Thương hiệu nhập file | Xoá ngay |
| 15/12 15:51:21 | admin | Xoá thương hiệu | TEST-AUTO Thương hiệu nhập file | (đây là bước hoàn tác) |
| 15/12 15:51:40 | admin | Nhập file sản phẩm (2 dòng trùng Item ID) | 2 sản phẩm TEST-AUTO SP file | Xoá ở bước sau |
| 15/12 15:51:54 | lucky | Mang ra studio | Món 00001E → Stu 2 | Mang về ở bước sau |
| 15/12 15:52:13 | lucky | Báo thất lạc | Món 00001E đang ở Stu 2 | Báo đã tìm thấy ở bước sau |
| 15/12 15:52:55 | lucky | Báo đã tìm thấy | Món 00001E | (đây là bước hoàn tác) |
| 15/12 15:53:14 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001E, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 15:53:23 | PIC phụ | Mang ra studio | Món 00001E → Stu 1 | Mang về ở bước sau |
| 15/12 15:53:32 | PIC phụ | Mang về từ studio | Món 00001E | (đây là bước hoàn tác) |
| 15/12 15:53:38 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 15:54:32 | lucky | Bàn giao kèm ảnh và chữ ký | Món 00001E cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 15:55:37 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001D, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 15:55:44 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 15:55:56 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 15:57:12 | PIC phụ | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
| 15/12 15:57:26 | PIC phụ | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
| 15/12 15:57:46 | PIC phụ | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:58:28 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 15:58:37 | PIC phụ | Mang ra studio | Món 00001F → Stu 1 | Mang về ở bước sau |
| 15/12 15:58:46 | PIC phụ | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:58:53 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:00:04 | lucky | Bàn giao kèm ảnh và chữ ký | Món 00001F cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:00:59 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món (thêm ảnh lúc trả) | (đây là bước hoàn tác) |
| 15/12 16:01:29 | PIC phụ | Tạo phiếu vận chuyển | PX-0038 Trả brand, món 00001F | sẽ huỷ ngay |
| 15/12 16:01:49 | PIC phụ | Huỷ phiếu vận chuyển | PX-0038 | (đây là bước hoàn tác) |
| 15/12 16:02:01 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 16:02:07 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:02:19 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:02:32 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
| 15/12 16:03:13 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 16:03:19 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:03:42 | lucky | Bàn giao kèm ảnh | Món 00001F cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:04:29 | PIC phụ | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
| 15/12 16:05:27 | admin | Tạo link mượn | TEST-AUTO Người mượn kiểm thử (không gửi cho ai) | Thu hồi link ở bước cuối |
| 15/12 16:05:55 | admin | Thu hồi mọi link mượn | TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:06:20 | PIC phụ | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 15/12 16:06:39 | PIC phụ | Mang ra studio | Món 000024 → Stu 3 | Mang về ở bước sau |
| 15/12 16:06:55 | PIC phụ | Tạo phiếu vận chuyển | PX-0039 Trả brand, món 000024 | giao thật từ studio, món nhập riêng, KHÔNG hoàn tác |
| 15/12 16:07:19 | PIC phụ | Sửa phiếu vận chuyển | PX-0039: mã vận đơn | — |
| 15/12 16:07:24 | PIC phụ | Phiếu PX-0039: Giao cho vận chuyển | Món 000024 | KHÔNG hoàn tác, món nhập riêng để thử |
| 15/12 16:07:29 | PIC phụ | Phiếu PX-0039: Đang giao | Món 000024 | KHÔNG hoàn tác, món nhập riêng để thử |
| 15/12 16:07:35 | PIC phụ | Phiếu PX-0039: Đã giao | Món 000024 | KHÔNG hoàn tác, món nhập riêng để thử |
| 15/12 16:09:34 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 16:09:40 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:10:03 | lucky | Bàn giao kèm ảnh | Món 00001F cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:10:40 | admin | Tạo link mượn | TEST-AUTO Người mượn kiểm thử (không gửi cho ai) | Thu hồi link ở bước cuối |
| 15/12 16:11:06 | người mượn TEST-AUTO | Gửi yêu cầu mượn qua link | 1 món TEST-AUTO | Quản kho từ chối ở bước sau |
| 15/12 16:11:42 | admin | Thu hồi mọi link mượn | TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:12:02 | PIC phụ | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
| 15/12 16:12:23 | admin | Xoá sản phẩm | Các TEST-AUTO SP file | (đây là bước hoàn tác) |
| 15/12 16:13:24 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 16:13:30 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:13:52 | lucky | Bàn giao kèm ảnh | Món 00001F cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:14:10 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món (chọn tình trạng Đã dùng cần ghi chú, thêm ảnh lúc trả) | (đây là bước hoàn tác) |
| 15/12 16:14:32 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 16:14:38 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:15:03 | lucky | Bàn giao kèm ảnh, có bấm Lưu thay đổi | Món 00001F cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:15:22 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món (chọn tình trạng Đã dùng cần ghi chú, thêm ảnh lúc trả) | (đây là bước hoàn tác) |
| 15/12 16:15:48 | admin | Tạo link mượn | TEST-AUTO Người mượn kiểm thử (không gửi cho ai) | Thu hồi link ở bước cuối |
| 15/12 16:16:12 | người mượn TEST-AUTO | Gửi yêu cầu mượn qua link | 1 món TEST-AUTO | Quản kho từ chối ở bước sau |
| 15/12 16:16:32 | Quản kho | Từ chối yêu cầu mượn | Phiếu gửi qua link của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:16:40 | Quản kho | Từ chối yêu cầu mượn | Phiếu gửi qua link của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:16:52 | admin | Thu hồi mọi link mượn | TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:18:12 | admin | Tạo link mượn | TEST-AUTO Người mượn kiểm thử (không gửi cho ai) | Thu hồi link ở bước cuối |
| 15/12 16:18:37 | người mượn TEST-AUTO | Gửi yêu cầu mượn qua link | 1 món TEST-AUTO | Quản kho từ chối ở bước sau |
| 15/12 16:18:56 | Quản kho | Từ chối yêu cầu mượn | Phiếu gửi qua link của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:19:09 | admin | Thu hồi mọi link mượn | TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:21:26 | admin | Thêm vị trí studio | TEST-AUTO Stu 9 | Xoá ở bước cuối |
| 15/12 16:21:32 | admin | Đổi tên vị trí studio | TEST-AUTO Stu 9 → TEST-AUTO Stu 9 (1621) | Xoá ở bước cuối |
| 15/12 16:21:46 | PIC phụ | Mang ra studio | Món 00001F → TEST-AUTO Stu 9 (1621) | Mang về ở bước sau |
| 15/12 16:22:02 | PIC phụ | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 16:22:12 | admin | Xoá vị trí studio | TEST-AUTO Stu 9 (1621) | CHƯA xoá được vì đã có lịch sử, còn trong danh sách |
| 15/12 16:22:34 | admin | Thêm Tình trạng nhập hàng (bắt buộc ghi chú) | TEST-AUTO Tình trạng | Xoá ở bước cuối |
| 15/12 16:23:06 | admin | Xoá Tình trạng nhập hàng | TEST-AUTO Tình trạng | (đây là bước hoàn tác) |
| 15/12 16:23:11 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích đang dùng | Xoá ở bước cuối |
| 15/12 16:23:29 | admin | Sửa đơn vị | Món 00001F: bật hoặc tắt nhãn TEST-AUTO Mục đích đang dùng | Bỏ nhãn ở bước sau |
| 15/12 16:23:35 | admin | Đổi tên Mục đích sử dụng đang có món dùng | TEST-AUTO Mục đích đang dùng → TEST-AUTO Mục đích đổi tên | Xoá ở bước cuối |
| 15/12 16:23:56 | admin | Sửa đơn vị | Món 00001F: bật hoặc tắt nhãn TEST-AUTO Mục đích đổi tên | Bỏ nhãn ở bước sau |
| 15/12 16:24:10 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích đổi tên | (đây là bước hoàn tác) |
| 15/12 16:26:49 | PIC phụ | Mang ra studio | Món 00001F → Stu 2 | Mang về ở bước sau |
| 15/12 16:26:58 | PIC phụ | Sửa dòng xuất studio | Món 00001F: hạn mang về → 14/12/2026 | Mang về kho ở bước sau |
| 15/12 16:27:15 | PIC phụ | Sửa dòng xuất studio | Món 00001F: hạn mang về → 15/12/2026 | Mang về kho ở bước sau |
| 15/12 16:27:46 | PIC phụ | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15:16:00 | admin | Tạo link mượn | TEST-AUTO Người mượn kiểm thử (lúc dò màn hình, không gửi cho ai) | Đã thu hồi 16:11 |
| 18/12 17:06 | lucky | Mang ra studio, báo thất lạc | Món 000027, Stu 3 | Đã báo tìm thấy 17:09 |
| 18/12 17:09 | lucky | Mang ra studio, lưu ghi chú, báo thất lạc | Món 000027, Stu 3 | Đã báo tìm thấy ngay sau đó |
| 18/12 17:10 | lucky | Xuất kho lý do Tặng / tiêu hao | Món 000028 | Đã hoàn về kho 17:11 |
| 18/12 17:13 | lucky | Xuất kho lý do Thanh lý | Món 000028 | Đã hoàn về kho 17:14 |

## So với lần chạy trước

- Lỗi mới: không có
- Đã được sửa: không có

## Admin

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| AD-80 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 21; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 21; Tồn kho › ô Đang trong kho = 21 |
| AD-81 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 4; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 4 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 42 + 231 − 247 − 5 = 21; trang ghi Tồn cuối 21 |
| AD-01 | Đúng | Admin thấy đủ menu cấu hình và nghiệp vụ | ✅ Đạt | Đủ 17 mục |
| AD-08 | Chặn | Mời thành viên với email sai định dạng: form không nhận | ✅ Đạt | Ô Email báo sai định dạng khi gõ "khong-phai-email" |
| AD-15 | Đúng | Sắp hết hạn: số ở ô Tổng quan bằng số dòng trong danh sách Cần chú ý | ✅ Đạt | Ô Tổng quan = 2; danh sách = 2 |
| AD-23 | Đúng | Lưu kho lâu: chỉ có món từ mốc 90 ngày trở lên | ✅ Đạt | Danh sách trống, có câu báo không có món nào |
| AD-28 | Đúng | Lưu kho lâu: đổi "Không di chuyển … ngày" thì danh sách lọc theo | ✅ Đạt | 1 ngày: 28 món; 30 ngày: 3 món; 3650 ngày: 0 món |
| AD-30 | Đúng | Cấu hình mượn qua link: tối đa 5 mẫu, 30 ngày | ✅ Đạt | Đang đặt 5 đơn vị, 30 ngày |
| AD-39 | Chặn | Đặt xe vận chuyển: máy chủ đã có khoá cài đặt | ⚠️ Cần xem | Trang báo máy chủ chưa đặt khoá (APP_SECRET) nên chưa đặt xe được. Chờ đội phát triển cài<br>**Cách test:** Admin mở Cấu hình, xem phần đặt xe.<br>**Đúng ra:** Đội phát triển cài khoá trên máy chủ. Chưa cài thì chưa thử đặt xe được. |
| AD-52 | Đúng | Mục đích sử dụng có đủ nhãn theo BR-32 | ✅ Đạt | Đủ 9 nhãn |
| AD-53 | Chặn | Không còn nhãn Minigame khi nhập kho (BR-31: quà minigame không nhập kho BK) | ⚠️ Cần xem | Minigame vẫn còn trong danh sách Mục đích sử dụng (ISS-20)<br>**Cách test:** Admin mở Mục đích sử dụng, tìm Minigame.<br>**Đúng ra:** Cần nhóm chốt (ISS-20 còn mở): recap 04/12 nói quà minigame không nhập kho BK, nhưng danh sách mục đích vẫn có Minigame. **Ví dụ:** PIC chọn nhầm Minigame là quà bị đếm vào tồn kho. |
| AD-58 | Đúng | Lý do xuất kho: đủ 4 lý do, đều bắt buộc ghi chú | ⚠️ Cần xem | Không có trong danh sách: Xuất kho (lý do khác). Admin có thể đã tự xoá (xem Nhật ký thao tác, exit-reasons)<br>**Cách test:** Admin mở Lý do xuất kho, xem công tắc Bắt buộc ghi chú.<br>**Đúng ra:** Cần nhóm chốt lý do nào phải ghi chú, rồi bật trên trang này. |
| AD-59 | Chặn | Lý do xuất kho có "Chuyển kho" | ⚠️ Cần xem | Chưa có, trong khi bộ lọc ở trang Vận chuyển lại có (ISS-19)<br>**Cách test:** Admin mở Lý do xuất kho, tìm Chuyển kho. Mở Vận chuyển, xem ô lọc Lý do.<br>**Đúng ra:** Cần nhóm chốt (ISS-19 còn mở). Hai nơi phải giống nhau. **Ví dụ:** chuyển 1 món từ Kho Lucky sang Kho Min thì hiện không có lý do nào đúng để chọn. |
| AD-62 | Đúng | Vị trí kho: 3 kho, mỗi kho đúng PIC chính | ✅ Đạt | Kho Lucky Tòa chính Tầng 6 — LUCKY; Kho Min Tòa chính Tầng 6 — MIN; Kho Mit Tòa chính Tầng G — MIT |
| AD-66 | Chặn | Nhập file người dùng có dòng sai: báo đúng dòng, không ghi dòng nào | ✅ Đạt | Báo dòng 2 sai vai trò, dòng 3 sai email, "chưa nhập gì"; Nhân sự không có thêm ai |
| AD-68 | Biên | Nhập file người dùng 501 dòng: bị chặn vì quá 500, báo bằng tiếng Việt | ❌ Không đạt | Bị chặn đúng, nhưng câu báo là tiếng Anh lẫn mã kỹ thuật: "A user sheet can have at most 500 rows USER_IMPORT_TOO_LARGE"<br>**Cách test:** Nhập dữ liệu › Người dùng, chọn file 501 dòng, bấm Kiểm tra file.<br>**Đúng ra:** Lỗi nhẹ: chặn đúng, chỉ sai câu chữ. Nên báo "File có 501 dòng, tối đa 500 dòng. Hãy tách thành 2 file". |
| AD-69 | Chặn | Nhập file sản phẩm có thương hiệu chưa tồn tại: báo lỗi, không ghi | ✅ Đạt | Báo "1 thương hiệu chưa có trong danh mục", nút Nhập bị khoá nên không ghi gì |
| AD-72 | Chặn | Tải lên file không phải CSV: ô chọn file chỉ nhận .csv | ✅ Đạt | Ô chọn file chỉ nhận: .csv,text/csv |
| AD-78 | Số liệu | Nhật ký thao tác: lọc theo người ra đúng người, không lộ mật khẩu | ✅ Đạt | 50 dòng, đều của Admin; không thấy mật khẩu |
| AD-79 | Đúng | Nhật ký thao tác: lọc theo đối tượng "loans" | ✅ Đạt | 50 dòng, 0 dòng không phải loans |
| AD-84 | Số liệu | Tổng quan Admin: cộng 3 kho bằng Toàn kho | ⚠️ Cần xem | Thẻ RFID đã gán: Toàn kho 29, Lucky + Min + Mit = 22 + 1 + 2 = 25; Đang mượn: Toàn kho 3, Lucky + Min + Mit = 3 + 0 + 0 = 3; Trong kho: Toàn kho 21, Lucky + Min + Mit = 17 + 1 + 2 = 20. Phần lệch có thể là món chưa xếp kho nào, cần đối chiếu<br>**Cách test:** Tổng quan, bấm lần lượt Toàn kho, LUCKY, MIN, MIT và cộng lại.<br>**Đúng ra:** Cộng 3 kho bằng Toàn kho. Món chưa xếp kho nào cần có chỗ xem riêng, nếu không sẽ bị quên. |
| AD-49 | Chặn | Thêm thương hiệu trùng (chỉ khác hoa / thường): bị chặn hoặc cảnh báo | ✅ Đạt | Bị chặn, báo: Đã có thương hiệu với mã này. (Brand testautothuonghieu already exists)BRAND_ALREADY_EXISTS Thêm thương hiệu Tên Đã có thương hiệu |
| AD-48 | Đúng | Thêm rồi xoá thương hiệu không có sản phẩm | ✅ Đạt | Thêm được, xoá được |
| AD-46 | Chặn | Thêm shop trùng (trùng Id shop Shopee): bị chặn hoặc cảnh báo | ✅ Đạt | Bị chặn, báo: Một shop khác đã dùng shop Shopee này. (Shopee shop 999999990001 is taken)SHOP_SHOPEE_SHOP_TAKEN Thêm shop Tên Id shop Shopee Chữ  |
| AD-45 | Đúng | Thêm rồi xoá shop không có sản phẩm | ✅ Đạt | Thêm được, xoá được |
| AD-64 | Đúng | Thêm rồi xoá vị trí studio không có sản phẩm | ✅ Đạt | Thêm được, xoá được |
| AD-04 | Quyền | Chưa đăng nhập mà dán thẳng link thì về trang đăng nhập | ✅ Đạt | Cả 3 link (Cấu hình, Tồn kho, Đơn vị) đều về trang đăng nhập |
| LS-01 | Số liệu | Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39) | ❌ Không đạt | Món 00002F: 10 dòng mới; thiếu: Cho mượn. Yêu cầu mượn theo sản phẩm; lúc bàn giao đã chọn một thẻ khác của cùng sản phẩm (xem PC-36*), nên dòng cho mượn nằm ở thẻ kia<br>**Cách test:** Làm đủ ra studio, về kho, cho mượn, nhận trả, vào phiếu rồi huỷ với cùng một món; xem Lịch sử thẻ của món đó.<br>**Đúng ra:** Mỗi bước một dòng, có người và giờ. Nếu lúc bàn giao chọn thẻ khác của cùng sản phẩm thì dòng cho mượn nằm ở thẻ kia, đó là đúng. |
| ST-06 | Số liệu | Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1" | ✅ Đạt | Có dòng luân chuyển |
| LS-02 | Số liệu | Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40) | ✅ Đạt | studio-checkouts: 10 dòng, loans: 5 dòng, shipments: 10 dòng |
| LS-03 | Số liệu | Sửa dữ liệu thì xem lại được giá trị cũ → mới (FR-40) | ✅ Đạt | Xem ở mục Lịch sử chỉnh sửa của từng món |
| LS-04 | Số liệu | Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40) | ✅ Đạt | Lịch sử chỉnh sửa Admin 16:20 22 thg 12 Mã vận đơn – → TEST-AUTO-2212-1620 Trang 1/1 · tổng 1 |
| CB-01 | Đúng | HSD còn 20 ngày (mốc cận date 90): hiện ở Sắp hết hạn, "Còn 20 ngày" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 53460000000000000000002F Kho Lucky LUCKY – 11 thg 1, 2027 Còn 20 ngày |
| CB-02 | Quyền | PIC phụ cũng thấy cảnh báo của món thuộc kho mình | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 53460000000000000000002F Kho Lucky LUCKY – 11 thg 1, 2027 Còn 20 |
| CB-03 | Biên | HSD đã qua (hôm qua): vẫn hiện, ghi rõ đã quá hạn | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 53460000000000000000002F Kho Lucky LUCKY – 21 thg 12, 2026 Hết hạn 1 ngày trước |
| CB-04 | Đúng | Mở bao bì 30 ngày trước, PAO 2 tháng (HSD còn 1 năm): hạn thực ~30 ngày nên phải hiện Sắp hết hạn, có cột Ngày mở | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 53460000000000000000002F Kho Lucky LUCKY 22 thg 11, 2026 PAO 2 tháng 31 thg 12, 2027 Sau mở: 22 thg 1, 2027 Còn |
| CB-05 | Biên | Mở 30 ngày trước, PAO 12 tháng: hạn thực ~11 tháng, không cảnh báo | ✅ Đạt | Không cảnh báo |
| CB-06 | Biên | Mở 30 ngày trước, PAO 15 ngày: đã quá hạn sau mở, phải hiện | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 53460000000000000000002F Kho Lucky LUCKY 22 thg 11, 2026 PAO 15 ngày 31 thg 12, 2027 Sau mở: 07 thg 12, 2026 Hế |
| CB-07 | Chặn | Ngày mở bao bì ở tương lai: bị chặn | ✅ Đạt | không có thông báo; giá trị đã lưu: 22 thg 11, 2026 |
| CB-08 | Biên | Có PAO mà không có ngày mở: không tính hạn sau mở, không cảnh báo | ✅ Đạt | Lưu được; không cảnh báo |
| CB-09 | Đúng | Ngày nhận lùi ~100 ngày (mốc cam 90): hiện ở Lưu kho lâu | ⚠️ Cần xem | Không hiện: Lưu kho lâu tính theo "Lên kệ từ" (lần cuối món về kệ), không theo Ngày nhận. Món nhận từ 3 tháng trước nhưng vừa đi live về sẽ không bị cảnh báo: cần nhóm chốt cách tính<br>**Cách test:** Admin sửa Ngày nhận của món lùi 100 ngày, xem Cần chú ý › Lưu kho lâu.<br>**Đúng ra:** Cần nhóm chốt: tính từ Ngày nhận hay từ lần cuối món về kệ. Hiện tính theo lần cuối về kệ (G17). |
| CB-10 | Số liệu | Lọc "Không di chuyển 30 ngày": chỉ ra món đã nằm kệ từ 30 ngày, cột "Đã lưu" đúng | ✅ Đạt | 3 món, đã lưu [68] ngày |
| CB-11 | Biên | Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12) | ⚠️ Cần xem | Không thấy mốc 1 năm trong trang Cần chú ý và Cấu hình (chỉ có cam, đỏ)<br>**Cách test:** Admin xem Cấu hình cảnh báo và trang Cần chú ý.<br>**Đúng ra:** Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12). Hiện chỉ có mốc cam và đỏ. |
| CB-12 | Quyền | PIC phụ chỉ thấy hàng lưu kho lâu của Kho Lucky | ✅ Đạt | Thấy: chỉ Kho Lucky hoặc không có món |
| CB-13 | Đúng | Xoá Ngày mở bao bì (nút "Xoá ngày") rồi Lưu: ngày mở bị xoá | ✅ Đạt | Còn lại: – |
| CB-00 | Đúng | Trả món về giá trị cũ: hết cảnh báo | ✅ Đạt | Đã sạch |
| DM-01 | Đúng | Thêm một Mục đích sử dụng mới | ✅ Đạt | Có trong danh sách |
| DM-03 | Chặn | Thêm trùng tên mục đã có ("Event"): bị chặn, có báo | ✅ Đạt | Đã có nhãn khác trùng tên. (A label named Event already exists)SAMPLE_LABEL_NAME_TAKEN |
| DM-04 | Đúng | Sửa tên Mục đích sử dụng | ✅ Đạt | Đã đổi tên |
| DM-05 | Đúng | Xoá Mục đích sử dụng không còn dùng | ✅ Đạt | Đã xoá |

## Quản kho

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| QK-03 | Quyền | Quản kho không vào được Cấu hình, Nhân sự, Nhập file, Lý do xuất kho | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import, /panel/samples/exit-reasons |
| QK-08 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 21; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 21; Tồn kho › ô Đang trong kho = 21 |
| QK-09 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 4; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 4 |
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 42 + 231 − 247 − 5 = 21; trang ghi Tồn cuối 21 |
| QK-01 | Đúng | Quản kho thấy đủ menu | ✅ Đạt | Đủ 11 mục |
| QK-02 | Quyền | Quản kho gõ link /panel thì về giao diện của mình | ✅ Đạt | Được đưa về /head |
| QK-05 | Quyền | Quản kho không có nút Xoá sản phẩm | ✅ Đạt | Trang Sản phẩm không có nút Xoá |
| QK-06 | Số liệu | Đơn vị: cộng 3 kho bằng "Mọi kho" | ⚠️ Cần xem | Mọi kho = 47; Lucky 39 + Min 0 + Mit 1 = 40. 7 món không thuộc kho nào, cần xem là dữ liệu mẫu hay đếm sót<br>**Cách test:** Đơn vị, đổi ô lọc kho lần lượt 3 kho rồi cộng lại.<br>**Đúng ra:** Bằng Mọi kho. Hiện có các món cũ chưa gán kho nào (ví dụ "4 piece skincare gift set"): cần gán kho hoặc xoá. |
| QK-10 | Số liệu | Tổng quan Quản kho: cộng 3 kho bằng Toàn kho | ⚠️ Cần xem | Thẻ RFID đã gán: Toàn kho 29, Lucky + Min + Mit = 22 + 1 + 2 = 25; Đang mượn: Toàn kho 3, Lucky + Min + Mit = 3 + 0 + 0 = 3; Trong kho: Toàn kho 21, Lucky + Min + Mit = 17 + 1 + 2 = 20. Phần lệch có thể là món chưa xếp kho nào, cần đối chiếu<br>**Cách test:** Tổng quan, bấm lần lượt Toàn kho, LUCKY, MIN, MIT và cộng lại.<br>**Đúng ra:** Cộng 3 kho bằng Toàn kho. Phần lệch là món chưa xếp kho. |
| QK-11 | Số liệu | Thẻ từng kho ghi đúng PIC: Lucky / PIC phụ A, MIN, MIT | ✅ Đạt | Kho Lucky: LUCKY / PIC phụ A; Kho Min: MIN / —; Kho Mit: MIT / — |
| QK-12 | Đúng | Biểu đồ Tồn kho đổi theo Ngày / Tuần / Tháng / Quý / Năm | ✅ Đạt | 5/5 kỳ ra biểu đồ khác nhau |
| QK-13 | Số liệu | Mục đích sử dụng: cộng các nhãn bằng tổng thẻ có nhãn | ✅ Đạt | Tổng 23; cộng các nhãn đang hiện = 23 |
| QK-14 | Đúng | Sản phẩm theo shop › Xem tất cả: mở trang Shop, số shop khớp | ✅ Đạt | Tổng quan ghi 15 shop; trang Shop có 15 |
| QK-16 | Đúng | Sắp hết hạn: số ngày còn lại tính đúng từ hôm nay | ✅ Đạt | 1 món, số ngày đúng hết |
| QK-17 | Biên | Sắp hết hạn: đổi "Hết hạn trong … ngày" thì danh sách lọc theo | ✅ Đạt | 1 ngày: 1 món; 30 ngày: 2 món; 365 ngày: 2 món |
| QK-20 | Đúng | Cần chú ý › Đang ở studio khớp trang Xuất studio | ⚠️ Cần xem | Cần chú ý 4 món; Xuất studio 2 món. Chỉ có ở Cần chú ý: …000121, …000142 (có thể là dữ liệu mẫu không có phiếu xuất)<br>**Cách test:** So Cần chú ý › Đang ở studio với trang Xuất studio.<br>**Đúng ra:** Hai nơi cùng một danh sách. Hiện có món ghi "Tại studio" mà không có phiếu xuất nào, nên không ai bấm Mang về được. |
| QK-21 | Đúng | Cần chú ý › Vận chuyển có cả phiếu Đang chuẩn bị | ⚠️ Cần xem | Trang Vận chuyển có 3 phiếu Đang chuẩn bị; Cần chú ý hiện 0 phiếu (chỉ liệt kê phiếu đang giao, đã giao). Cần chốt có hiện phiếu đang chuẩn bị không<br>**Cách test:** So Cần chú ý › Vận chuyển với trang Vận chuyển.<br>**Đúng ra:** Cần chốt: phiếu Đang chuẩn bị có cần hiện ở Cần chú ý không. |
| QK-22 | Biên | Phiếu vận chuyển để Đang chuẩn bị quá lâu thì có cảnh báo | ⚠️ Cần xem | 1 phiếu từ 01/12 vẫn Đang chuẩn bị, không có nhắc nhở nào. Đề xuất: nhắc khi để quá 3 ngày<br>**Cách test:** Vận chuyển › Đang chuẩn bị, xem phiếu tạo từ 01/12.<br>**Đúng ra:** Nên có nhắc khi phiếu để quá lâu, ví dụ quá 3 ngày. Cần chốt số ngày. |
| QK-23 | Đúng | Cần chú ý › Đang mượn / thất lạc: số món khớp Tổng quan | ✅ Đạt | Tổng quan: đang mượn + thất lạc = 3; danh sách = 3 |
| QK-26 | Biên | Yêu cầu mượn đã qua hạn trả thì không còn chờ duyệt | ⚠️ Cần xem | 2 phiếu đã qua hạn trả vẫn chờ duyệt, vẫn có nút Duyệt: Lotion Cân Bằng Ẩm & Hỗ Trợ Làm Dịu Da Snowy Region 160ml · . Đề xuất: không cho duyệt khi hạn trả đã qua<br>**Cách test:** Khoản mượn › Chờ duyệt, tìm phiếu có hạn trả đã qua.<br>**Đúng ra:** Hạn trả đã qua thì duyệt xong là quá hạn ngay. Cần chốt: tự huỷ, hay bắt đổi hạn trước khi duyệt. |
| QK-31 | Số liệu | Khoản mượn: lọc theo Loại ra đúng loại | ✅ Đạt | Host 0; KOC 50; KOL 0; Social 0; Studio 0; không dòng nào sai loại |
| QK-35 | Số liệu | Vận chuyển: cộng các tab trạng thái bằng "Tất cả" | ✅ Đạt | Tất cả 64; cộng các tab = 64 (Đang chuẩn bị 3, Đã giao 8, Đã huỷ 53) |
| QK-36 | Đúng | Vận chuyển: bộ lọc Lý do lọc đúng | ✅ Đạt | Chuyển kho: 0; Trả brand: 50; Tặng / tiêu hao: 0; Thanh lý: 0; Từ thiện: 0 |
| QK-39 | Số liệu | Tồn kho: cộng 3 kho bằng Tất cả kho | ⚠️ Cần xem | Trong kho 21 (cộng 3 kho 18); đã xuất chưa về 8 (cộng 5); thất lạc 0 (cộng 0). Phần lệch là món không thuộc kho nào, cần đối chiếu<br>**Cách test:** Tồn kho, đổi ô lọc kho lần lượt 3 kho rồi cộng lại.<br>**Đúng ra:** Bằng Tất cả kho. Phần lệch là món chưa xếp kho. |
| QK-41 | Đúng | Nhật ký ra / vào kho: mỗi bộ lọc ra đúng nghiệp vụ | ✅ Đạt | Nhập mới 25; Nhập lại kho 25; Đi live studio 25; Cho mượn 25; Gửi vận chuyển 7; Tiêu hủy 5; Thất lạc 25 dòng ở trang đầu |
| QK-43 | Chặn | Xem tổng nhập / xuất / tồn theo Tháng và Quý, có Xuất Excel (FR-45) | ⚠️ Cần xem | Tháng: -4 + 47 + 231 − 248 − 5 = 21; trang ghi Tồn cuối 21; Quý: -4 + 47 + 231 − 248 − 5 = 21; trang ghi Tồn cuối 21. Phép cộng đúng nhưng Tồn đầu kỳ bị âm, vô lý; có nút Xuất Excel<br>**Cách test:** Tồn kho, bấm Tháng, xem Đối soát tồn.<br>**Đúng ra:** Tồn đầu kỳ nhỏ nhất là 0. **Ví dụ:** đầu năm kho chưa có gì thì phải ghi 0, không thể ghi −4 món. |
| QK-44 | Đúng | Chuông thông báo có yêu cầu mượn mới và nhắc cận date | ✅ Đạt | 40 thông báo đang hiện: 17 về yêu cầu mượn, 3 về cận date |
| QK-45 | Đúng | Bấm một thông báo thì mở đúng trang | ✅ Đạt | Bấm thông báo mượn TEST-AUTO, mở ra /head/loans/(mã) |
| MF-01 | Quyền | Quản kho từ chối được phiếu mượn (chốt 04/12: ai cũng duyệt / từ chối được) | ✅ Đạt | Đã từ chối. Hộp thoại ghi "Từ chối yêu cầu mượn 5dd192a3-9468-…?": hiện mã UUID khó hiểu thay vì tên / mã phiếu |
| MF-03 | Số liệu | Món của phiếu bị từ chối vẫn Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-06 | Số liệu | Huỷ xong: món trở lại Trong kho | ✅ Đạt | Trạng thái: Trong kho |
| MF-08 | Đúng | Quản kho thấy món thất lạc ở Tổng quan / Cần chú ý | ✅ Đạt | Tổng quan: 1 thẻ thất lạc |
| MF-15 | Đúng | Xuất Excel Tồn kho (Quản kho): có dữ liệu cả 3 kho | ✅ Đạt | 556 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky', 'Kho Mit'] |

## PIC chính

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PC-05 | Quyền | PIC chính không vào được Cấu hình, Nhân sự | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team |
| PC-06 | Quyền | PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận) | ✅ Đạt | Bị chặn đúng ở: /head |
| PC-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PC-02 | Quyền | Trang Tồn kho (/staff/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PC-56 | Số liệu | Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 22; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 22 (trong đó 12 món không có thẻ RFID) |
| PC-57 | Đúng | Tồn kho: đã bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" | ✅ Đạt | Không còn dòng này |
| PC-58 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 39 + 227 − 244 − 5 = 17; trang ghi Tồn cuối 17 |
| PC-01 | Đúng | PIC chính thấy đủ menu, có mục Nhân viên | ✅ Đạt | Đủ 12 mục |
| PC-03 | Quyền | PIC chính mở link Tạo sản phẩm | ⚠️ Cần xem | Bị đưa về Tổng quan. Cần chốt: hàng về mà sản phẩm chưa có trong hệ thống thì PIC nhờ ai tạo<br>**Cách test:** Lucky dán link /staff/samples/new.<br>**Đúng ra:** Cần chốt PIC có được tạo sản phẩm mới không. Nếu không thì cần ghi rõ nhờ ai. |
| PC-07 | Quyền | Món của Kho Mit: PIC chính xem được nhưng không sửa, xuất, tiêu hủy được (gồm PC-08) | ✅ Đạt | Tra EPC thấy món ở Kho Mit; trang sản phẩm không có nút sửa, xuất; không chọn được món để thao tác |
| PC-10 | Chặn | Nhập hàng bỏ trống ô bắt buộc: không lưu, báo đúng ô thiếu | ⚠️ Cần xem | Không lưu; báo thiếu: Sản phẩm, Hạn sử dụng. Ô Khu vực cũng bắt buộc nhưng không thấy báo thiếu dưới ô<br>**Cách test:** Nhập hàng không thẻ, để trống hết rồi bấm Thêm đơn vị.<br>**Đúng ra:** Mỗi ô bắt buộc còn trống đều có dòng báo ngay dưới ô, kể cả Khu vực. |
| PC-19 | Chặn | Nhập hàng không thẻ: số lượng 0 hoặc âm bị chặn | ✅ Đạt | gõ 0: ô tự đổi thành 1; gõ -1: ô tự đổi thành 1 |
| PC-14 | Biên | Ngày mở bao bì + hạn sau mở 6 tháng: "Hạn sau mở" tự tính đúng | ✅ Đạt | Mở 01/12/2026 + 6 tháng, form ghi: "Hạn sau mở: 01 thg 6, 2027 Hủy Thêm đơn vị" |
| PC-24 | Chặn | PIC chính mang ra studio một món đã rời kho: bị chặn | ✅ Đạt | Quét …00002E: form ghi "Đã rời kho"; bấm Mang ra: không cho, báo: Đơn vị này không nằm trên kệ trong kho. |
| RK-08 | Số liệu | Món đã rời kho vẫn xem lại được Lịch sử thẻ (FR-39: chỉ thêm, không xoá) | ✅ Đạt | Món 53460000000000000000002E: Lịch sử thẻ có 4 dòng |
| PC-25 | Chặn | Mang ra studio: quét mã không tồn tại và món của kho khác thì báo | ⚠️ Cần xem | Mã lạ: báo "Thẻ không xác định"; món Kho Mit: form nhận, không báo là của kho khác, nút Mang ra vẫn sáng. Chưa bấm vì là món thật, cần dev xác nhận máy chủ có chặn không<br>**Cách test:** Lucky mở Mang ra studio, quét một món của Kho Mit.<br>**Đúng ra:** Phải báo "món này thuộc Kho Mit". Nếu không chặn, Lucky có thể mang nhầm hàng của kho khác. |
| PC-45 | Chặn | Phiếu vận chuyển: quét món không còn trên kệ và mã lạ thì báo ngay | ✅ Đạt | Món đã rời kho: báo “Đơn vị không ở trên kệ”; mã lạ: báo “Không tìm thấy thẻ này” |
| PC-33 | Chặn | Yêu cầu mượn thiếu người mượn, thiếu món: nút gửi khoá, báo thiếu gì | ✅ Đạt | Còn thiếu: người mượn, ít nhất một đơn vị; nút Gửi khoá |
| PC-34 | Biên | Yêu cầu mượn có hạn trả ở quá khứ: form báo | ✅ Đạt | Ô báo sai |
| PC-40 | Đúng | PIC chính thêm, sửa được người mượn | ⚠️ Cần xem | PIC chính không có nút Thêm người mượn (Admin có). Cần chốt PIC có được thêm người mượn không<br>**Cách test:** Lucky mở Người mượn, tìm nút Thêm người mượn.<br>**Đúng ra:** Cần chốt PIC có được thêm người mượn không. |
| PC-48 | Biên | PIC chính thấy và làm tiếp được phiếu PIC phụ để dở | ⚠️ Cần xem | Không thấy PX-0003 ở tab Đang chuẩn bị (đã xử lý xong hoặc không được xem) |
| PC-59 | Đúng | Cần chú ý của PIC chính không có món kho khác | ✅ Đạt | 6 dòng ở 4 tab, không có món Kho Min, Kho Mit |
| PC-60 | Đúng | Thông báo của PIC chính chỉ về hàng Kho Lucky | ✅ Đạt | 38 thông báo đang hiện, không có sản phẩm kho khác |
| PC-61 | Đúng | Nhân viên của tôi: thấy PIC phụ A, có nút Thêm và Gỡ | ✅ Đạt | Thấy PIC phụ A, có nút Thêm và Gỡ (chỉ xem, không bấm) |
| RK-02 | Chặn | Xuất kho: lý do bắt buộc ghi chú thì không xuất được khi thiếu ghi chú (PC-52) | ⚠️ Cần xem | Khoá khi thiếu ghi chú: không lý do nào. Lý do đang có: Trả brand, Tặng / tiêu hao, Thanh lý, Từ thiện |
| RK-01 | Đúng | Xuất kho lý do Tặng / tiêu hao: món "Đã rời kho", tồn −1 (PC-51) | ✅ Đạt | Trạng thái: Đã rời kho; trong kho 21 → 20; lịch sử: Đã tặng / tiêu hao tại kho / Đã thêm đơn vị |
| RK-01b | Số liệu | Lịch sử thẻ ghi đúng cách xuất (xuất tại kho, không qua vận chuyển) | ✅ Đạt | Đã tặng / tiêu hao tại kho |
| RK-04 | Biên | Món đã xuất nhầm: có cách đưa về lại kho và lịch sử ghi rõ (PC-54) | ✅ Đạt | Trạng thái: Trong kho; trong kho 20 → 21; lịch sử: Hoàn về kho → Kho Lucky / Đã tặng / tiêu hao tại kho / Đã thêm đơn vị |
| RK-06 | Đúng | Xuất kho lý do Thanh lý: món rời kho, tồn −1 (FR-37) | ✅ Đạt | Trạng thái: Đã rời kho; trong kho 19 → 18; lịch sử: Đã xuất kho: Thanh lý / Đã thêm đơn vị |
| RK-06b | Số liệu | Lịch sử thẻ ghi rõ "Thanh lý" | ✅ Đạt | Đã xuất kho: Thanh lý |
| MF-04 | Biên | Hai người cùng duyệt một phiếu: người thứ hai không duyệt chồng được, phiếu chỉ ghi một người duyệt | ✅ Đạt | Trang của Lucky tự cập nhật sang "đã duyệt" khi chưa tải lại: không còn nút Duyệt để bấm lần hai; người duyệt: Quản kho A |
| MF-10 | Đúng | PIC chính mang ra studio: Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 18 → 17; Đã xuất chưa về 5 → 6 |
| MF-11 | Đúng | PIC chính mang về: Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 18, chưa về 5; sau khi mang về: 18, 5 |
| MF-12a | Đúng | PIC chính tạo yêu cầu mượn | ✅ Đạt | Mã đơn vị 7E57A0122100000000000004; có phiếu của TEST-AUTO Người mượn kiểm thử |
| MF-12b | Quyền | PIC chính tự duyệt phiếu mình tạo | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| MF-12c | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| MF-12d | Đúng | Bàn giao: ô "Chọn đơn vị" chỉ có thẻ của đúng sản phẩm trong yêu cầu | ✅ Đạt | 16 thẻ để chọn, đều của sản phẩm TEST-AUTO; đã chọn thẻ …000004 (thẻ quét lúc yêu cầu …000004). Góp ý G3: nên chọn sẵn thẻ đã quét |
| MF-13 | Đúng | PIC chính nhận trả: Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 17 → 18 |
| MF-14 | Quyền | Xuất Excel Tồn kho (PIC chính): chỉ có dữ liệu Kho Lucky (PC-64) | ✅ Đạt | 546 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky'] |

## PIC phụ

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PP-02 | Quyền | PIC phụ không vào được trang Quản kho | ✅ Đạt | Bị chặn đúng ở: /head |
| PP-03 | Quyền | PIC phụ không vào được Cấu hình, Nhân sự, Nhập file | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import |
| PP-07 | Quyền | PIC phụ không tạo được sản phẩm | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new |
| PP-06 | Quyền | Menu của PIC phụ không có mục Nhân viên | ✅ Đạt | Menu không có mục Nhân viên. Ghi nhận: gõ thẳng link thì trang vẫn mở |
| PP-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PP-05 | Quyền | Trang Tồn kho (/panel/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PP-24a | Số liệu | Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 22; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 22 (trong đó 12 món không có thẻ RFID) |
| PP-24b | Đúng | Tồn kho: đã bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" | ✅ Đạt | Không còn dòng này |
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 39 + 227 − 244 − 5 = 17; trang ghi Tồn cuối 17 |
| PP-01 | Đúng | PIC phụ thấy đủ menu, không có mục Nhân viên | ✅ Đạt | Đủ 11 mục |
| PP-08 | Quyền | Món của Kho Mit: PIC phụ xem được nhưng không sửa, xuất, tiêu hủy được | ✅ Đạt | Tra EPC thấy món ở Kho Mit; trang sản phẩm không có nút sửa, xuất; không chọn được món để thao tác |
| PP-15 | Chặn | PIC phụ nhập hàng bỏ trống ô bắt buộc: không lưu | ✅ Đạt | Không lưu, báo chọn sản phẩm. Phần quét thẻ đã gắn cần máy quét nên chưa thử |
| PP-22 | Chặn | PIC phụ mang ra studio một món đã rời kho: bị chặn | ✅ Đạt | Quét …00002E: form ghi "Đã rời kho"; bấm Mang ra: không cho, báo: Đơn vị này không nằm trên kệ trong kho. |
| PP-21 | Biên | PIC phụ làm tiếp được phiếu mình để dở từ 01/12 | ⚠️ Cần xem | Không thấy PX-0003 ở tab Đang chuẩn bị (đã xử lý xong hoặc không được xem) |
| AD-18 | Số liệu | Cần chú ý của PIC phụ không có món kho khác | ✅ Đạt | 6 dòng ở 4 tab, không có món Kho Min, Kho Mit |
| PP-23 | Đúng | Thông báo của PIC phụ chỉ về hàng mình phụ trách | ✅ Đạt | 34 thông báo đang hiện, không có sản phẩm kho khác |
| PP-24 | Số liệu | Tổng quan của PIC phụ giống PIC chính | ✅ Đạt | Thẻ RFID đã gán: Lucky 22, PIC phụ A 22; Đang mượn: Lucky 3, PIC phụ A 3; Trong kho: Lucky 17, PIC phụ A 17 |
| PP-25 | Đúng | Tra cứu 2 mã một lần: mã đúng ra món, mã lạ báo không xác định | ✅ Đạt | Tìm thấy 1/2; mã lạ báo không xác định |
| PP-13 | Biên | Màn hình điện thoại (rộng 390): form không phải cuộn ngang, thấy nút Lưu | ✅ Đạt | 3 form (nhập hàng, ra studio, mượn) vừa màn hình |
| PP-10* | Đúng | Nhập 1 món không thẻ: Đơn vị và Tồn kho cùng tăng 1 | ✅ Đạt | Hàng không thẻ 29 → 30; Tồn trong kho 17 → 18 |
| PP-16a | Đúng | Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1 | ✅ Đạt | Trong kho 18 → 17; Đã xuất chưa về 5 → 6 |
| PP-16b | Đúng | Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra | ✅ Đạt | Trước khi mang ra: trong kho 18, chưa về 5; sau khi mang về: 18, 5 |
| ST-01 | Đúng | Mang 2 món ra Stu 3: cả 2 dòng Đang ở studio, vị trí Stu 3 | ✅ Đạt | 2/2 dòng ở Stu 3; trong kho 18 → 16 |
| ST-02 | Đúng | Chuyển B Stu 3 → Stu 1; A vẫn ở Stu 3 | ✅ Đạt | B: Stu 1; A: Stu 3 |
| ST-03 | Số liệu | Chuyển studio không đổi tồn kho | ✅ Đạt | Trong kho 16 → 16 |
| ST-04 | Số liệu | Lọc theo Vị trí studio: chọn Stu 1, Stu 3 đều ra đúng món của studio đó | ✅ Đạt | Stu 1 1 món, Stu 2 0 món, Stu 3 3 món |
| ST-10 | Quyền | Quản kho thấy ngay B ở Stu 1 | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 |
| ST-05 | Đúng | Chuyển tiếp B Stu 1 → Stu 2 và đổi hạn mang về sang ngày mai | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Dove 53460000000000000000002F Stu 2 16:14 22 thg 12 PIC phụ A 00:00 23 thg 12  |
| ST-08 | Biên | Lưu lại Stu 2 → Stu 2 không sinh dòng lịch sử thừa | ✅ Đạt | Lịch sử thẻ 6 → 6 dòng |
| ST-09 | Biên | Đặt hạn mang về là hôm qua: B sang tab Quá hạn | ⚠️ Cần xem | Không thấy ở tab Quá hạn: form có thể không nhận ngày đã qua, hoặc tab chưa cập nhật. Cần thử tay<br>**Cách test:** Sửa dòng xuất studio, đặt hạn mang về là hôm qua, xem tab Quá hạn.<br>**Đúng ra:** Món hiện ở tab Quá hạn, hoặc form báo không nhận ngày đã qua. Cần thử tay để biết là trường hợp nào. |
| ST-12a | Đúng | Quét món đang ở Stu 3 vào phiếu Trả brand: thêm được (chốt 15/12/2026: không cần nhắc) | ✅ Đạt | Thêm vào phiếu được |
| ST-12b | Đúng | Tạo được phiếu Trả brand cho món đang ở studio | ✅ Đạt | Phiếu PX-0068 |
| ST-12c | Số liệu | Tạo phiếu nhưng chưa giao: món vẫn ở "Đang ở studio", số tồn không đổi | ✅ Đạt | Còn ở "Đang ở studio": có; trong kho 16 → 16, đã xuất chưa về 7 → 7 |
| ST-12d | Số liệu | Đưa món ở studio vào phiếu: Lịch sử thẻ không tự ghi "Đã mang về từ studio" | ✅ Đạt | Đưa vào phiếu vận chuyển → Stu 3 / Đã đưa lên studio Kho Lucky → Stu 3 / Bỏ khỏi phiếu vận chuyển phiếu PX-0066 → Kho Lucky |
| ST-13 | Đúng | Huỷ phiếu: món quay về đúng chỗ trước đó (Stu 3), không tự về kho | ✅ Đạt | Sau khi huỷ, món ở studio |
| ST-11 | Số liệu | Mang về B: nhật ký ra / vào kho ghi "Nhập lại kho" từ studio cuối (Stu 2) | ✅ Đạt | 16:18 22 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …0000002F Nhập lại kho Stu 2 → Kho Lucky +1 17 → 18 PIC phụ A |
| ST-11b | Số liệu | Nhật ký ra / vào kho có dòng cho các lần chuyển studio (Stu 3 → Stu 1 → Stu 2) | ⚠️ Cần xem | Không có dòng nào cho lần chuyển; chỉ có Đi live studio và Nhập lại kho<br>**Cách test:** Chuyển món Stu 3 → Stu 1 → Stu 2 → về kho, rồi xem Tồn kho › Nhật ký ra / vào kho.<br>**Đúng ra:** Cần chốt: có ghi dòng cho lần chuyển giữa các studio không. Hiện chỉ có dòng ra studio và dòng về kho. |
| ST-07 | Chặn | Dòng đã mang về không còn nút sửa vị trí | ✅ Đạt | 0 nút trên dòng |
| ST-06 | Số liệu | Lịch sử thẻ của B ghi từ đâu → đến đâu ở cả 4 chặng, kể cả tên kho | ✅ Đạt | Có 4/4 chặng; ghi rõ studio cũ; 8 dòng mới nhất: Đã mang về từ studio Stu 2 → Kho Lucky / Chuyển studio: Stu 1 → Stu 2 / Chuyển studio: Stu 3 → Stu 1 / Đã đưa lên studio Kho Lucky → Stu 3 / Đã mang về từ studio Stu 3 → Kho Lucky / Đã đưa lên studio → Stu 3 / Đã thêm đơn vị |
| ST-06b | Số liệu | Xem lại được đủ các studio món đã qua (Stu 3, Stu 1, Stu 2) | ✅ Đạt | Lịch sử thẻ có 4/4 chặng. Ghi nhận: mục Xuất studio chỉ hiện vị trí cuối: Xuất studio (2) Stu 2 |
| PP-17a | Đúng | Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt | ✅ Đạt | Mã đơn vị 53460000000000000000002F; có phiếu của TEST-AUTO Người mượn kiểm thử |
| PP-18 | Quyền | PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được) | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt |
| PP-17b | Đúng | Bàn giao: phiếu chuyển sang Đang mượn | ✅ Đạt | Trạng thái: đang mượn |
| PC-36* | Đúng | Bàn giao: ô "Chọn đơn vị" chỉ có thẻ của đúng sản phẩm trong yêu cầu | ✅ Đạt | 16 thẻ để chọn, đều của sản phẩm TEST-AUTO; đã chọn thẻ …00002F (thẻ quét lúc yêu cầu …00002F). Góp ý G3: nên chọn sẵn thẻ đã quét |
| PP-17c | Đúng | Nhận trả: phiếu Đã trả, tồn trong kho +1 | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 17 → 18 |
| PP-20a | Đúng | Tạo phiếu vận chuyển Trả brand: phiếu ở trạng thái Đang chuẩn bị | ✅ Đạt | Phiếu PX-0069 |
| BR-ảnh | Chặn | Chưa có ảnh đóng gói thì không giao cho vận chuyển được | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng |
| PP-20b | Đúng | Huỷ phiếu: phiếu Đã huỷ, đơn vị trở lại kho | ✅ Đạt | Món …00002F trước khi tạo phiếu: trong kho; tồn trong kho trước 18, sau khi huỷ 18 |
| RK-05a | Đúng | Thêm ảnh đóng gói thì nút "Giao cho vận chuyển" mở khoá (BR-23) | ✅ Đạt | Đã tải ảnh; nút bấm được |
| RK-05f | Chặn | Giao khi chưa có mã vận đơn bị chặn, có báo lý do | ✅ Đạt | Nhập mã vận đơn trước khi giao cho đơn vị vận chuyển. (PX-0070 needs its tracking number before it ships)
Sao chép. Nút "Giao cho vận chuyển" không báo trước là thiếu mã vận đơn; phiếu đi "Tài xế riêng" vẫn bị đòi mã vận đơn |
| RK-05b | Đúng | Phiếu đi hết Giao cho vận chuyển → Đang giao → Đã giao | ✅ Đạt | PX-0070: Giao cho vận chuyển → Đang giao → Đã giao |
| RK-05c | Số liệu | Lịch sử thao tác của phiếu ghi đủ từng bước, có người làm | ✅ Đạt | Lịch sử Tạo phiếu bởi PIC phụ A 45 giây trước Thêm đơn vị bởi PIC phụ A 45 giây trước 534600000000000000000033 Đã thêm ảnh/video đóng gói bởi PIC phụ A 42 giây trước photo Sửa thông tin bởi PIC phụ A 29 giây trước mã vận đơn Giao cho vậ |
| RK-05d | Số liệu | Sau khi Đã giao: món "Đã rời kho", tồn trong kho −1, lịch sử thẻ có dòng gửi đi | ✅ Đạt | Trạng thái: Đã rời kho; trong kho 22 → 21; lịch sử: Đã trả về thương hiệu / Đã gửi qua vận chuyển / Đưa vào phiếu vận chuyển |
| RK-05e | Số liệu | Nhật ký ra / vào kho có dòng "Gửi vận chuyển" −1 | ✅ Đạt | 16:27 22 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …00000033 Gửi vận chuyển Kho Lucky → PX-0070 −1 22 → 21 PIC phụ A |
| RK-03a | Đúng | Tiêu hủy khi để trống lý do: vẫn bấm được (chốt lại 21/12/2026) | ✅ Đạt | Bấm được khi chưa có lý do |
| RK-03b | Quyền | PIC phụ tự tiêu hủy được (chốt 15/12/2026) | ✅ Đạt | Tiêu hủy được: trạng thái Đã tiêu hủy, trong kho 20 → 19 |
| RK-03c | Số liệu | Tiêu hủy: tồn −1, lịch sử thẻ và nhật ký ra / vào kho có dòng Tiêu hủy (PC-53) | ✅ Đạt | Lịch sử: Đã tiêu hủy / Đã thêm đơn vị; nhật ký: 16:29 22 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …00000031 Tiêu hủy Kho Lucky → Tiêu hủy −1 20 → 19 PIC phụ A |
| RK-07 | Chặn | Món đã rời kho không còn trong "Đơn vị của tôi" đang trong kho, không mang ra studio / cho mượn được | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness MÃ TẠO 534600000000000000000030 Event Đã rời kho · Thanh lý Kho Lucky LUCKY PIC phụ A –  |
| MF-02 | Đúng | PIC phụ thấy phiếu "Từ chối", có người từ chối và lý do | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove 53460000000000000000002F bị từ chối TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho mượn 16:30 22 thg 12 00:00 29 thg 12 Quản kho A 16:31 22 thg |
| MF-05 | Đúng | Huỷ phiếu đã duyệt (chưa bàn giao): phiếu "đã huỷ" | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness · Dove 53460000000000000000002F đã huỷ TEST-AUTO Người mượn kiểm thử KOC · TEST-AUTO: kiểm thử luồng cho |
| MF-07 | Đúng | Báo thất lạc: món "Thất lạc", trong kho −1, ô Thất lạc +1, lịch sử có dòng | ✅ Đạt | Trạng thái Thất lạc; trong kho 18 → 17; Thất lạc 0 → 1; lịch sử: Đã báo thất lạc / Đã mang về từ studio Stu 3 → Kho Lucky |
| MF-09 | Đúng | Báo đã tìm thấy: món về Trong kho, tồn +1, lịch sử ghi "tìm thấy" | ✅ Đạt | Trạng thái Trong kho; trong kho 17 → 18; lịch sử: Đã tìm thấy → Kho Lucky / Đã báo thất lạc |
| DM-02 | Đúng | PIC phụ thấy mục mới ngay ở form nhập hàng | ✅ Đạt | Có |

## Dữ liệu đã ghi lên staging trong lần chạy này

| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |
|---|---|---|---|---|
| 16:01:06 | admin | Thêm thương hiệu | TEST-AUTO Thương hiệu | Xoá ở bước cuối |
| 16:01:32 | admin | Xoá thương hiệu | TEST-AUTO Thương hiệu | (đây là bước hoàn tác) |
| 16:01:49 | admin | Thêm shop | TEST-AUTO Shop | Xoá ở bước cuối |
| 16:02:15 | admin | Xoá shop | TEST-AUTO Shop | (đây là bước hoàn tác) |
| 16:02:31 | admin | Thêm vị trí studio | TEST-AUTO Stu | Xoá ở bước cuối |
| 16:02:45 | admin | Xoá vị trí studio | TEST-AUTO Stu | (đây là bước hoàn tác) |
| 16:12:51 | PIC phụ | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 16:13:19 | PIC phụ | Mang ra studio | Món 00002F → Stu 3 | Mang về ngay ở bước sau |
| 16:13:33 | PIC phụ | Mang về từ studio | Món 00002F | (đây là bước hoàn tác) |
| 16:14:14 | PIC phụ | Mang ra studio | Món 000004 → Stu 3 | Mang về ngay ở bước sau |
| 16:14:43 | PIC phụ | Mang ra studio | Món 00002F → Stu 3 | Mang về ngay ở bước sau |
| 16:15:33 | PIC phụ | Sửa dòng xuất studio | Món 00002F: vị trí Stu 3 → Stu 1 | Mang về kho ở bước sau |
| 16:16:27 | PIC phụ | Sửa dòng xuất studio | Món 00002F: vị trí Stu 1 → Stu 2, hạn mang về → 23/12/2026 | Mang về kho ở bước sau |
| 16:16:49 | PIC phụ | Sửa dòng xuất studio | Món 00002F: vị trí Stu 2 → Stu 2 | Mang về kho ở bước sau |
| 16:17:05 | PIC phụ | Sửa dòng xuất studio | Món 00002F: hạn mang về → 21/12/2026 | Mang về kho ở bước sau |
| 16:17:27 | PIC phụ | Tạo phiếu vận chuyển | PX-0068 Trả brand cho món 000004 đang ở Stu 3 (không về kho) | Huỷ phiếu ở bước sau |
| 16:17:54 | PIC phụ | Huỷ phiếu vận chuyển | Phiếu PX-0068 | (đây là bước hoàn tác) |
| 16:18:07 | PIC phụ | Mang về từ studio | Món 000004 | (đây là bước hoàn tác) |
| 16:18:16 | PIC phụ | Mang về từ studio | Món 00002F | (đây là bước hoàn tác) |
| 16:18:51 | PIC phụ | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 53460000000000000000002F), hạn trả 29/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 16:19:01 | PIC phụ | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 16:19:12 | PIC phụ | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 16:19:29 | PIC phụ | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 16:19:58 | PIC phụ | Tạo phiếu vận chuyển | Trả brand, 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 53460000000000000000002F), Tài xế riêng | Huỷ phiếu ở bước sau |
| 16:20:02 | PIC phụ | Huỷ phiếu vận chuyển | Phiếu PX-0069 | (đây là bước hoàn tác) |
| 16:20:47 | admin | Sửa đơn vị | Mã vận đơn nhận của 53460000000000000000002F → TEST-AUTO-2212-1620 | Giữ lại (chỉ là dữ liệu TEST-AUTO) |
| 16:21:09 | admin | Sửa đơn vị | Món 00002F: ngày mở (xoá), HSD 11/01/2027, PAO | Trả về giá trị cũ ở bước cuối |
| 16:21:38 | admin | Sửa đơn vị | Món 00002F: HSD 21/12/2026 | Trả về giá trị cũ ở bước cuối |
| 16:21:58 | admin | Sửa đơn vị | Món 00002F: ngày mở 22/11/2026, HSD 31/12/2027, PAO 2 MONTH | Trả về giá trị cũ ở bước cuối |
| 16:22:19 | admin | Sửa đơn vị | Món 00002F: PAO 12 MONTH | Trả về giá trị cũ ở bước cuối |
| 16:22:39 | admin | Sửa đơn vị | Món 00002F: PAO 15 DAY | Trả về giá trị cũ ở bước cuối |
| 16:23:00 | admin | Sửa đơn vị | Món 00002F: ngày mở 27/12/2026 · ngày mở ở tương lai | Trả về giá trị cũ ở bước cuối |
| 16:23:24 | admin | Sửa đơn vị | Món 00002F: ngày mở (xoá), PAO 6 MONTH · có PAO nhưng không có ngày mở | Trả về giá trị cũ ở bước cuối |
| 16:23:46 | admin | Sửa đơn vị | Món 00002F: ngày mở (xoá), PAO, ngày nhận lùi 3 tháng, ngày 4 · ngày nhận lùi ~100 ngày | Trả về giá trị cũ ở bước cuối |
| 16:24:25 | admin | Sửa đơn vị | Món 00002F: ngày mở (xoá), HSD 31/12/2027, PAO, ngày nhận → hôm nay · trả về như cũ | Trả về giá trị cũ ở bước cuối |
| 16:25:07 | PIC phụ | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 16:25:31 | PIC phụ | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 16:25:53 | PIC phụ | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 16:26:15 | PIC phụ | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 16:26:26 | PIC phụ | Dành món cho bộ rời kho | Món 000033: giao thật trả brand | Món này sẽ rời kho vĩnh viễn |
| 16:26:26 | PIC phụ | Dành món cho bộ rời kho | Món 000032: xuất tặng / tiêu hao | Món này sẽ rời kho vĩnh viễn |
| 16:26:26 | PIC phụ | Dành món cho bộ rời kho | Món 000031: tiêu hủy | Món này sẽ rời kho vĩnh viễn |
| 16:26:26 | PIC phụ | Dành món cho bộ rời kho | Món 000030: thanh lý | Món này sẽ rời kho vĩnh viễn |
| 16:26:42 | PIC phụ | Tạo phiếu vận chuyển | PX-0070 Trả brand, món 000033 | Giao thật ở bước sau: KHÔNG hoàn tác |
| 16:26:46 | PIC phụ | Thêm ảnh đóng gói | PX-0070: ảnh test anh-dong-goi-TEST-AUTO.png | — |
| 16:26:58 | PIC phụ | Sửa phiếu vận chuyển | PX-0070: Mã vận đơn TEST-AUTO-VD-PX-0070 | — |
| 16:27:06 | PIC phụ | Phiếu PX-0070: Giao cho vận chuyển | Món 000033 | KHÔNG hoàn tác được |
| 16:27:14 | PIC phụ | Phiếu PX-0070: Đang giao | Món 000033 | KHÔNG hoàn tác được |
| 16:27:22 | PIC phụ | Phiếu PX-0070: Đã giao | Món 000033 | KHÔNG hoàn tác được |
| 16:28:16 | lucky | Xuất kho (Tặng / tiêu hao) | Món 000032 | Đưa lại được bằng "Hoàn về kho" |
| 16:29:02 | lucky | Hoàn về kho | Món 000032 | Xuất lại ngay sau khi kiểm |
| 16:29:13 | lucky | Xuất kho (Tặng / tiêu hao) | Món 000032 | Đưa lại được bằng "Hoàn về kho" |
| 16:29:37 | PIC phụ | Tiêu hủy | Món 000031 | KHÔNG hoàn tác được |
| 16:30:14 | lucky | Xuất kho (Thanh lý) | Món 000030 | Đưa lại được bằng "Hoàn về kho" |
| 16:30:51 | PIC phụ | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 53460000000000000000002F), hạn trả 29/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 16:31:03 | Quản kho | Từ chối yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử, món 00002F | Phiếu kết thúc, món vẫn trong kho |
| 16:31:27 | PIC phụ | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 53460000000000000000002F), hạn trả 29/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 16:31:42 | Quản kho | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | PIC phụ A huỷ phiếu ở bước sau |
| 16:31:50 | PIC phụ | Huỷ phiếu mượn đã duyệt | Phiếu của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 16:32:20 | PIC phụ | Báo thất lạc | Món 000004 | Báo đã tìm thấy ở bước sau |
| 16:32:51 | PIC phụ | Báo đã tìm thấy | Món 000004 | (đây là bước hoàn tác) |
| 16:33:24 | lucky | Mang ra studio | Món 000004 → Stu 3 | Mang về ngay ở bước sau |
| 16:33:39 | lucky | Mang về từ studio | Món 000004 | (đây là bước hoàn tác) |
| 16:33:55 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử mượn 1 món TEST-AUTO Sản phẩm kiểm thử harness (mã 7E57A0122100000000000004), hạn trả 29/12/2026 | Duyệt → bàn giao → nhận trả ở các bước sau |
| 16:34:05 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 16:34:17 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 16:34:33 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món TEST-AUTO Sản phẩm kiểm thử harness | (đây là bước hoàn tác) |
| 16:35:04 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử | Xoá ở bước cuối |
| 16:35:24 | admin | Sửa Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử → TEST-AUTO Mục đích kiểm thử (đã sửa) | Xoá ở bước cuối |
| 16:35:31 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích kiểm thử (đã sửa) | (đây là bước hoàn tác) |

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Chỉ bộ RK (chạy khi staging có bản mới) cho rời kho hẳn, và chỉ trên món TEST-AUTO nhập riêng cho bộ đó.

## Việc đã log lên Syncore Hub

⚠️ Chưa log được: phiên đăng nhập Hub hết hạn, chạy: python tools/staging/login.py hub

## Chưa test

4 kịch bản có **240** trường hợp. Lần này máy kiểm **153**, còn **87** chưa kiểm.

| Kịch bản | Đã kiểm | Tổng |
|---|---|---|
| Admin | 36 | 84 |
| Quản kho | 38 | 50 |
| PIC chính | 57 | 79 |
| PIC phụ | 22 | 27 |

<details><summary><b>Cần bạn đồng ý trước: đổi cấu hình, tài khoản hoặc danh mục thật, người khác trên staging bị ảnh hưởng</b> (42)</summary>

| Mã | Trường hợp |
|---|---|
| AD-06 | Mời thành viên mới với email `test.xxx@example.com`, vai trò PIC phụ |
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
| AD-70 | File sản phẩm có dòng trùng mã canonical với sản phẩm đã có |
| AD-71 | File có dấu tiếng Việt, dấu phẩy trong tên sản phẩm, giá có dấu chấm ngăn cách |
| AD-73 | Sau khi nhập xong |
| QK-04 | Ở trang `/panel`, thử sửa **Mục đích sử dụng**, **Vị trí kho** |
| QK-19 | Tab **Lưu kho lâu** |
| QK-37 | Thao tác hàng loạt trên phiếu vận chuyển của kho khác (Giao cho vận chuyển, Huỷ) |
| QK-46 | **Đánh dấu đã đọc tất cả** |
| PC-62 | Thêm một nhân viên đang có quản lý khác |
| PC-63 | Gỡ PIC phụ A khỏi danh sách, đăng nhập PIC phụ A |
| PP-09 | Đăng nhập Lucky gỡ PIC phụ A khỏi "Nhân viên của tôi", rồi quay lại tài khoản PIC phụ A |
| PP-19 | PIC phụ A **Xoá** phiếu mượn (bulk bar ngày 14/12/2026 có nút Xoá) |

</details>

<details><summary><b>Cần người làm tay hoặc thiết bị thật: máy quét RFID, điện thoại, tài khoản và mật khẩu khác, link mượn của khách</b> (23)</summary>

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
| AD-77 | **Thẻ RFID → Đang chờ từ máy quét:** có thẻ chưa gắn sản phẩm (ví dụ thẻ do PIC phụ A quét từ 10 ngày trước) |
| QK-29 | Phiếu đang mượn qua hạn trả |
| QK-47 | Thông báo cận date lặp lại mỗi ngày cho cùng 1 món |
| QK-48 | Trình duyệt báo "đang chặn thông báo trên màn hình" |
| PC-09 | Đơn vị → **Gắn thẻ**: chọn sản phẩm `TEST`, quét 3 thẻ, nhập Ngày giờ nhận, Khu vực, Mục đích, Tình trạng nhận, Hạn sử dụng → Thêm đơn vị |
| PC-12 | Quét một thẻ đã gắn cho đơn vị khác |
| PC-16 | Quét bằng máy cầm tay → thẻ vào **Đang chờ từ máy quét** → Đăng ký |
| PC-17 | Quét liên tục 20–50 thẻ một lần |
| PC-20 | Hàng **trả brand / event**: nhập tay, không dán tem (BR-16) |
| PC-21 | Sản phẩm lớn có nhiều món con (BR-29: một thẻ chung, mã con tự sinh) |
| PC-31 | Thẻ chung có món con (son gom nhóm): mang về, ghi tình trạng từng món (BR-29) |
| PC-38 | Người mượn trả thiếu 1 món |
| PC-55 | Thao tác hàng loạt trên nhiều đơn vị khác trạng thái |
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
