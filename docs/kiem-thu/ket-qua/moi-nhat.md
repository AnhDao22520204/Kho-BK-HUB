# Kết quả test staging BK HUB · 30/12/2026 14:38

- Bản build staging: `index-B5AdTzw5.js`
- Chế độ: chỉ xem
- Thời gian chạy: 544 giây
- Tổng: **71** trường hợp · Đạt **51** · Không đạt **2** · Cần xem **18**

Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong [docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.

## Kết quả UAT

Đã rà hết **146** bước trong [docs/kiem-thu/uat](../uat/README.md): Đạt **102** · Không đạt **9** · Cần xem **24** · Chưa làm **11**.

Đây là phần máy chạy thử trước. Người nghiệm thu của từng vai vẫn phải tự làm và ký. "Cần xem" là chỗ cần nhóm chốt hoặc cần người xem bằng mắt. "Chưa làm" có ghi lý do.

| Vai | Số bước | Đạt | Không đạt | Cần xem | Chưa làm |
|---|---|---|---|---|---|
| Admin | 26 | 14 | 4 | 6 | 2 |
| Quản kho | 27 | 18 | 0 | 8 | 1 |
| PIC chính | 62 | 46 | 4 | 9 | 3 |
| PIC phụ | 31 | 24 | 1 | 1 | 5 |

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
| AD-02.4 | Đối chiếu bảng phân quyền trong [docs/tom-tat/03](../../tom-tat/03-vai-tro-va-phan-quyen.md) với kết quả tự động | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import, /panel/samples/exit-reasons | QK-03, PC-04, PC-05, PC-06, PP-02, PP-03, PP-04, PP-05, PP-07 (30/12 14:38) |
| **[AD-03](../uat/01-admin.md)** | **Danh mục dùng chung** | | | |
| AD-03.1 | Thương hiệu, Shop, Mục đích sử dụng, Tình trạng nhập hàng, Lý do xuất kho | ⚠️ Cần xem | Đủ mục ở cả 5 danh mục, chỉ thiếu lý do xuất "Chuyển kho", đang chờ chốt (ISS-19) | UAT 15/12 16:22 |
| AD-03.2 | Bật "Bắt buộc ghi chú" cho tình trạng Hư hỏng | ✅ Đạt | Thử bằng mục "TEST-AUTO Tình trạng" bật Bắt buộc ghi chú: thiếu ghi chú thì không lưu được, báo: «TEST-AUTO Tình trạng» cần ghi chú | UAT 15/12 16:22 |
| AD-03.3 | Đổi tên một mục `TEST` đang được dùng | ✅ Đạt | Món đang dùng mục này, sau khi đổi tên hiện: "TEST-AUTO Mục đích đổi tên" | UAT 15/12 16:24 |
| **[AD-04](../uat/01-admin.md)** | **Cấu hình cảnh báo, mượn qua link, vận chuyển** | | | |
| AD-04.1 | Mốc cận date 90 ngày; lưu kho cam 90, đỏ 270 | ⚠️ Cần xem | Cận date 90, cam 90, đỏ 270 ngày: đúng recap 04/12. Chưa có mốc nhắc riêng 1 năm, cần chốt có làm không | UAT 15/12 15:48 |
| AD-04.2 | Tạm hạ mốc lưu kho xuống 30 / 50 ngày | ✅ Đạt | Mốc 90 / 270: 0 món. Hạ 30 / 50: 3 món, đỏ [61, 61, 61] ngày, cam [] ngày. Đổi 30 / 70: đỏ [], cam [61, 61, 61]. Đã trả lại 90 / 270 | UAT 15/12 15:49 |
| AD-04.3 | Mượn qua link: tối đa 5 mẫu, 30 ngày | ✅ Đạt | 31 ngày bị chặn, báo "Mượn tối đa 30 ngày". Tăng số lượng tới 5 thì nút "Thêm một" khoá, không lên 6 được. Góp ý: nên có câu báo vì sao dừng ở 5 | UAT 15/12 16:18 |
| AD-04.4 | Vận chuyển: cài GHN / Viettel Post, khoá cài đặt máy chủ | ⚠️ Cần xem | Trang báo máy chủ chưa đặt khoá (APP_SECRET) nên chưa đặt xe được. Chờ đội phát triển cài | AD-39 (30/12 14:38) |
| AD-04.5 | Mục đích sử dụng còn Minigame? Lý do xuất có Chuyển kho? | ⚠️ Cần xem | Minigame vẫn còn trong danh sách Mục đích sử dụng (ISS-20); Chưa có, trong khi bộ lọc ở trang Vận chuyển lại có (ISS-19) | AD-53, AD-59 (30/12 14:38) |
| **[AD-05](../uat/01-admin.md)** | **Nhập dữ liệu shop, PIC, sản phẩm bằng file** | | | |
| AD-05.1 | Nhập theo thứ tự Người dùng → Vị trí → Thương hiệu → Sản phẩm | ✅ Đạt | Đúng thứ tự 4 file. Kiểm tra file xong hiện bản xem trước, chưa ghi gì; bấm Nhập mới ghi (thử 1 thương hiệu TEST-AUTO, đã xoá) | UAT 15/12 15:51 |
| AD-05.2 | File có 1 dòng lỗi | ✅ Đạt | Báo dòng 2 sai vai trò, dòng 3 sai email, "chưa nhập gì"; Nhân sự không có thêm ai | AD-66, AD-69 (30/12 14:38) |
| AD-05.3 | Sản phẩm trùng cả Item ID lẫn mã canonical, chỉ trùng mã canonical, thiếu mã canonical, thiếu PIC | ❌ Không đạt | Trùng cả Item ID lẫn mã canonical vẫn ra sản phẩm thứ 2 (việc 77). Phần đúng: chỉ trùng mã canonical thì ra sản phẩm mới; để trống mã canonical vẫn nhập được | UAT 28/12 |
| **[AD-06](../uat/01-admin.md)** | **Theo dõi máy quét** | | | |
| AD-06.1 | Lượt quét máy cầm tay (`/panel/scans`) | ⚠️ Cần xem | Trang mở được, có các lượt quét cũ (mới nhất 20/10). Chưa có lượt quét của buổi nghiệm thu vì bước đó cần máy cầm tay | UAT 15/12 15:44 |
| AD-06.2 | Phiên live: thẻ chờ từ máy quét | ⚠️ Cần xem | Trang Phiên live mở được; Thẻ RFID ghi: không có thẻ nào đang chờ. Cần máy quét gửi thẻ thật mới thử được | UAT 15/12 15:44 |
| **[AD-07](../uat/01-admin.md)** | **Truy vết: lịch sử đủ, đúng, đọc được** | | | |
| AD-07.1 | Tra cứu EPC một món `TEST` → Lịch sử thẻ (H1) | ❌ Không đạt | Món 000037: 8 dòng mới; thiếu: Cho mượn, Nhận trả. Yêu cầu mượn theo sản phẩm; lúc bàn giao đã chọn một thẻ khác của cùng sản phẩm (xem PC-36*), nên dòng cho mượn nằm ở t | LS-01 (23/12 13:35) |
| AD-07.2 | Sửa một trường của đơn vị (vd Mã vận đơn nhận) → Lịch sử chỉnh sửa (H2) | ✅ Đạt | Lịch sử chỉnh sửa Admin 13:26 23 thg 12 Mã vận đơn – → TEST-AUTO-2312-1326 Trang 1/1 · tổng 1 | LS-04 (23/12 13:35) |
| AD-07.3 | Nhật ký thao tác (H4): lọc người PIC phụ A, đối tượng `studio-checkouts`, `loans`, `shipments` | ✅ Đạt | studio-checkouts: 10 dòng, loans: 3 dòng, shipments: 10 dòng | LS-02, AD-78, AD-79 (30/12 14:38) |
| AD-07.4 | Mở một dòng "update" trong nhật ký | ✅ Đạt | Xem ở mục Lịch sử chỉnh sửa của từng món | LS-03 (23/12 13:35) |
| AD-07.5 | So H1, H3, H4 cho cùng một việc | ❌ Không đạt | Món 000037: 8 dòng mới; thiếu: Cho mượn, Nhận trả. Yêu cầu mượn theo sản phẩm; lúc bàn giao đã chọn một thẻ khác của cùng sản phẩm (xem PC-36*), nên dòng cho mượn nằm ở t | LS-01, LS-02 (23/12 13:35) |
| AD-07.6 | Hỏi "ai đã chuyển món này sang Stu 1, từ studio nào?" | ✅ Đạt | Có dòng luân chuyển | ST-06 (23/12 13:35) |

### UAT Quản kho

| Bước | Việc | Kết quả | Thấy gì | Nguồn |
|---|---|---|---|---|
| **[QK-01](../uat/02-quan-kho.md)** | **Đầu ngày: số liệu 3 kho đúng và khớp nhau** | | | |
| QK-01.1 | Tổng quan: ghi Hàng đang quản lý (Thẻ riêng, Thẻ chung, Không thẻ), Trong kho, Đang ở studio, Đang mượn, Đang vận chuyển, Sắp hết hạn, Lưu kho lâu | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 35; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 35; Tồn kho › ô Đang trong kho = 35 | QK-08, QK-09 (30/12 14:38) |
| QK-01.2 | So từng số với trang Tồn kho, Xuất studio, Khoản mượn, Vận chuyển | ⚠️ Cần xem | Cần chú ý 2 món; Xuất studio 0 món. Chỉ có ở Cần chú ý: …000121, …000142 (có thể là dữ liệu mẫu không có phiếu xuất) | QK-08, QK-09, QK-20, QK-23 (30/12 14:38) |
| QK-01.3 | Lọc theo từng kho (Lucky, Min, Mit) | ⚠️ Cần xem | Thẻ RFID đã gán: Toàn kho 6, Lucky + Min + Mit = 1 + 0 + 1 = 2; Đang mượn: Toàn kho 0, Lucky + Min + Mit = 0 + 0 + 0 = 0; Trong kho: Toàn kho 3, Lucky + Min + Mit = 1 + 0; Trong kho 35 (cộng 3 kho 34); đã xuất chưa về 3 (cộng 0); thất lạc 0 (cộng 0). Phần lệch là món không thuộc kho nào, cần đối chiếu | QK-10, QK-39 (30/12 14:38) |
| QK-01.4 | Đối soát tồn | ✅ Đạt | 1 + 42 + 36 − 39 − 5 = 35; trang ghi Tồn cuối 35 | QK-38 (30/12 14:38) |
| **[QK-02](../uat/02-quan-kho.md)** | **Theo dõi hàng ra studio và luân chuyển giữa các studio** | | | |
| QK-02.1 | Khi Lucky mang 2 món ra Stu 3 (UAT-PC-03 bước 1) | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 | ST-10 (23/12 13:35) |
| QK-02.2 | Khi Lucky chuyển 1 món sang Stu 1 | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 | ST-10, ST-04 (23/12 13:35) |
| QK-02.3 | Hỏi "món này đã qua những studio nào hôm nay?" | ✅ Đạt | Lịch sử thẻ có 4/4 chặng. Ghi nhận: mục Xuất studio chỉ hiện vị trí cuối: Xuất studio (2) Stu 2 | ST-06b (23/12 13:35) |
| QK-02.4 | Món quá hạn mang về | ⚠️ Cần xem | Chưa thử được vì không đặt được hạn đã qua (xem UAT-PC-03 bước 9). Đặt hạn ngày mai rồi xem lại vào hôm sau | UAT 15/12 16:27 |
| **[QK-03](../uat/02-quan-kho.md)** | **Duyệt yêu cầu mượn** | | | |
| QK-03.1 | Người mượn gửi yêu cầu qua link | ✅ Đạt | Gửi yêu cầu từ link được; Quản kho thấy phiếu Chờ duyệt và có thông báo ở chuông. Thu hồi link xong thì link báo không hợp lệ | UAT 15/12 16:18 |
| QK-03.2 | Duyệt một phiếu, từ chối một phiếu (ghi lý do) | ✅ Đạt | Đã từ chối. Hộp thoại ghi "Từ chối yêu cầu mượn 5dd192a3-9468-…?": hiện mã UUID khó hiểu thay vì tên / mã phiếu | MF-01, MF-02, MF-03 (23/12 13:35) |
| QK-03.3 | Quản kho A và Lucky cùng bấm duyệt một phiếu | ✅ Đạt | Trang của Lucky tự cập nhật sang "đã duyệt" khi chưa tải lại: không còn nút Duyệt để bấm lần hai; người duyệt: Quản kho A | MF-04 (22/12 16:35) |
| QK-03.4 | Phiếu đã quá hạn trả mà vẫn chờ duyệt | ⚠️ Cần xem | 2 phiếu đã qua hạn trả vẫn chờ duyệt, vẫn có nút Duyệt: Lotion Cân Bằng Ẩm & Hỗ Trợ Làm Dịu Da Snowy Region 160ml · . Đề xuất: không cho duyệt khi hạn trả đã qua | QK-26 (30/12 14:38) |
| **[QK-04](../uat/02-quan-kho.md)** | **Xử lý cảnh báo cận date và lưu kho lâu** | | | |
| QK-04.1 | Cần chú ý → Sắp hết hạn | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000037 Kho Lucky Lucky – 12 thg 1, 2027 Còn 20 ngày | CB-01, CB-03, QK-16 (30/12 14:38) |
| QK-04.2 | Lưu kho lâu: màu cam (3 tháng), đỏ (9 tháng), nhắc 1 năm | ⚠️ Cần xem | Không hiện: Lưu kho lâu tính theo "Lên kệ từ" (lần cuối món về kệ), không theo Ngày nhận. Món nhận từ 3 tháng trước nhưng vừa đi live về sẽ không bị cảnh báo: cần nhóm ch; Không thấy mốc 1 năm trong trang Cần chú ý và Cấu hình (chỉ có cam, đỏ) | CB-09, CB-10, CB-11 (23/12 13:35) |
| QK-04.3 | Giao PIC chính quyết trả brand; PIC chính hoặc PIC phụ thanh lý | ✅ Đạt | Trạng thái: Đã rời kho; trong kho 19 → 18; lịch sử: Đã xuất kho: Thanh lý / Đã thêm đơn vị | RK-06, RK-03b (22/12 16:35) |
| QK-04.4 | Thông báo 8 giờ sáng | ⏳ Chưa làm | Phải chờ tới 8 giờ sáng, xem chuông 2 ngày liền |  |
| QK-04.5 | Món đã mở bao bì có thời hạn sau mở (PAO) | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Đã mở bao bì 534600000000000000000037 Kho Lucky Lucky 23 thg 11, 2026 PAO 2 tháng 31 thg 12, 2027 Sau mở: 23 thg 1, 2027 Còn | CB-04, CB-05, CB-06 (23/12 13:35) |
| **[QK-05](../uat/02-quan-kho.md)** | **Khi có chênh lệch: truy ra ai làm gì** | | | |
| QK-05.1 | Tra cứu EPC món đó | ✅ Đạt | Tra món …000012: trạng thái "Trong kho", có nơi cất | UAT 15/12 15:45 |
| QK-05.2 | Đọc Lịch sử thẻ (H1) | ✅ Đạt | Lịch sử thẻ mới nhất: Đã mang về từ studio → Kho Lucky PIC phụ A 15:31 15 thg 12 Đã đưa lên studio → Stu 3 LUCKY 14:59 15 thg 12 Người mượn đã trả → Kho Lucky PIC phụ A 14:52 15 thg 12 Đã cho mượn → TEST-AUTO Người mượn kiểm thử K | UAT 15/12 15:45 |
| QK-05.3 | Tồn kho → Nhật ký ra / vào kho (H3), lọc theo sản phẩm | ✅ Đạt | Lọc theo mã ra 25 dòng, đều của món này; mới nhất: 15:31 15 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …00000012 Nhập lại kho Stu 3 → Kho Lucky +1 10 → 11 PIC phụ A | UAT 15/12 15:45 |
| QK-05.4 | Nhật ký thao tác (H4), lọc theo người | ⚠️ Cần xem | Quản kho không mở được Nhật ký thao tác nên chưa đối chiếu được theo người. Chờ chốt như UAT-QK-07 bước 2 | UAT 15/12 15:45 |
| QK-05.5 | Mở phiếu liên quan (mượn H5 / studio H6 / vận chuyển H7) | ✅ Đạt | Trang món có các mục Khoản mượn, Xuất studio, Vận chuyển; ảnh và chữ ký của phiếu mượn xem ở UAT-PC-05 bước 4 | UAT 15/12 15:45 |
| **[QK-06](../uat/02-quan-kho.md)** | **Báo cáo tháng / quý** | | | |
| QK-06.1 | Tồn kho → biểu đồ theo Tháng, Quý | ✅ Đạt | 5/5 kỳ ra biểu đồ khác nhau | QK-12, QK-38 (30/12 14:38) |
| QK-06.2 | Xuất Excel | ✅ Đạt | 23 dòng, sheet ['Nhật ký ra vào kho']; kho có trong file: ['Kho Lucky', 'Kho Mit'] | MF-15 (23/12 13:35) |
| QK-06.3 | Lịch sử thẻ của món đi lại nhiều lần | ⚠️ Cần xem | Đọc được từng dòng, nhưng món đi lại nhiều thì phải lật trang (Trang 1/5) và không có ô lọc (G10) | UAT 15/12 15:45 |
| **[QK-07](../uat/02-quan-kho.md)** | **Phạm vi quyền của Quản kho** | | | |
| QK-07.1 | Mở `/panel/config`, `/panel/team`, `/panel/import` | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import, /panel/samples/exit-reasons | QK-03 (30/12 14:38) |
| QK-07.2 | Mở `/panel/audit` | ⚠️ Cần xem | Quản kho không mở được Nhật ký thao tác, bị đưa về Tổng quan. Việc trên Hub đã gỡ theo yêu cầu 16/12/2026; cần chốt Quản kho có cần xem trang này không | UAT 15/12 15:45 |

### UAT PIC chính

| Bước | Việc | Kết quả | Thấy gì | Nguồn |
|---|---|---|---|---|
| **[PC-01](../uat/03-pic-chinh.md)** | **Chỉ thấy và chỉ làm trong Kho Lucky** | | | |
| PC-01.1 | Đăng nhập, xem menu | ✅ Đạt | Đủ 12 mục | PC-01, PC-05 (23/12 13:47) |
| PC-01.2 | Mở Sản phẩm, Đơn vị, Tồn kho | ✅ Đạt | Bị chặn | PC-04, PC-02 (23/12 13:47) |
| PC-01.3 | Dán link chi tiết một sản phẩm của Kho Mit (xin Quản kho A gửi) | ⚠️ Cần xem | Vẫn xem được trang sản phẩm Kho Mit, không có nút sửa, xoá. Tài liệu UAT ghi phải bị chặn; cần chốt chỉ xem có được không | UAT 15/12 16:25 |
| PC-01.4 | Mở `/panel/samples`, `/head`, `/panel/config` | ✅ Đạt | Bị chặn | PC-04, PC-05, PC-06 (23/12 13:47) |
| **[PC-02](../uat/03-pic-chinh.md)** | **Nhận hàng về kho, gắn thẻ và nhập hàng không thẻ** | | | |
| PC-02.1 | Ghi lại số đầu buổi: Tồn kho "Đang trong kho", Đơn vị "N thẻ đã gán · M hàng không thẻ" | ✅ Đạt | Hàng không thẻ 0 → 1; Tồn trong kho 1 → 2 | PP-10* (23/12 11:36) |
| PC-02.2 | Gắn thẻ 2 món `TEST`: quét thẻ, chọn sản phẩm, khu vực, mục đích **Daily**, tình trạng **Còn nguyên**, HSD | ⏳ Chưa làm | Form Gắn thẻ chỉ nhận thẻ quét từ máy cầm tay, không gõ mã được |  |
| PC-02.3 | Quét lại một thẻ vừa gắn | ⏳ Chưa làm | Như bước 2: cần máy cầm tay |  |
| PC-02.4 | Nhập 1 món **không thẻ** (Gắn thẻ → Không thẻ → chọn sản phẩm), mục đích **Event** | ✅ Đạt | Hàng không thẻ 0 → 1; Tồn trong kho 1 → 2 | PP-10* (23/12 11:36) |
| PC-02.5 | Chọn tình trạng **Hư hỏng** mà không ghi chú | ✅ Đạt | Như UAT-AD-03 bước 2: tình trạng bật Bắt buộc ghi chú mà để trống thì không lưu | UAT 15/12 16:22 |
| PC-02.6 | Mở danh sách Mục đích sử dụng | ⚠️ Cần xem | Minigame vẫn còn trong danh sách Mục đích sử dụng (ISS-20) | AD-53 (30/12 14:38) |
| **[PC-03](../uat/03-pic-chinh.md)** | **Đi live: mang ra studio, **luân chuyển giữa các studio**, mang về** | | | |
| PC-03.1 | Xuất studio → **Mang ra studio**: quét 2 món `TEST`, chọn **Stu 3**, đặt hạn mang về hôm nay 18:00 | ✅ Đạt | 2/2 dòng ở Stu 3; trong kho 5 → 3 | ST-01, MF-10 (23/12 13:35) |
| PC-03.2 | Mở cửa sổ Quản kho A: Tổng quan, Cần chú ý → Đang ở studio | ✅ Đạt | Trang /head/studio-checkouts: thấy Stu 1 | ST-10 (23/12 13:35) |
| PC-03.3 | **Luân chuyển 1 món sang Stu 1**: dòng của món → biểu tượng sửa → Vị trí studio **Stu 1** → Lưu | ✅ Đạt | B: Stu 1; A: Stu 3 | ST-02 (23/12 13:35) |
| PC-03.4 | Lọc Xuất studio theo Vị trí studio Stu 1, rồi Stu 3 | ✅ Đạt | Stu 1 1 món, Stu 2 0 món, Stu 3 1 món | ST-04 (23/12 13:35) |
| PC-03.5 | Xem Tồn kho sau khi luân chuyển | ✅ Đạt | Trong kho 3 → 3 | ST-03 (23/12 13:35) |
| PC-03.6 | Luân chuyển tiếp món đó sang **Stu 2**, rồi đổi **hạn mang về** sang ngày mai | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness Dove 534600000000000000000037 Stu 2 13:20 23 thg 12 PIC phụ A 00:00 24 thg 12 | ST-05 (23/12 13:35) |
| PC-03.7 | Luân chuyển một món **đã báo thất lạc** hoặc **đã mang về** | ✅ Đạt | Dòng đã báo thất lạc có 0 nút sửa; dòng đã mang về không có nút sửa (ST-07) | UAT 15/12 15:52 |
| PC-03.8 | **Mang về** món ở Stu 3, chọn tình trạng sử dụng "Còn nguyên" | ✅ Đạt | Trước khi mang ra: trong kho 5, chưa về 0; sau khi mang về: 5, 0 | PP-16b, MF-11 (23/12 13:35) |
| PC-03.9 | Để món ở Stu 2 qua hạn | ❌ Không đạt | Ô hôm nay trên lịch bị mờ, không bấm được. Gõ tay ngày hôm nay rồi bấm Lưu thì báo "Đã lưu" nhưng hạn không được lưu. Đặt ngày mai thì lưu được. Vì vậy chưa tạo được món quá hạn để xem tab Quá hạn<br>**Cách test:** Xuất studio, bấm biểu tượng sửa ở một món đang ở studio. Chọn Hạn mang về là hôm nay rồi bấm Lưu. Xem lại dòng đó.<br>**Đúng ra:** Lưu được hạn hôm nay (đi live trong ngày là chuyện thường). Ngày không hợp lệ thì phải báo lỗi, không báo "Đã lưu". | UAT 15/12 16:27 |
| PC-03.10 | Mang về món còn lại | ✅ Đạt | Trước khi mang ra: trong kho 5, chưa về 0; sau khi mang về: 5, 0 | PP-16b, ST-11 (23/12 13:35) |
| PC-03.11 | Vận chuyển → Tạo phiếu, quét món đang ở Stu 3, lý do **Trả brand** | ✅ Đạt | Quét món ở Stu 3 vào phiếu Trả brand được; không cần nhắc (chốt 15/12/2026) | UAT 15/12 16:07 |
| PC-03.12 | Tạo phiếu | ✅ Đạt | Tạo phiếu xong món vẫn ghi đang ở Stu 3, được giữ cho phiếu; tồn kho không tăng khống, lịch sử không có dòng mang về khống | UAT 29/12 16:54 |
| PC-03.13 | Bàn giao shipper: chụp ảnh lúc đưa hàng → Xác nhận → Đã giao | ✅ Đạt | Giao xong món Đã rời kho (Trả brand); lịch sử đi thẳng từ Stu 3 sang phiếu, không có dòng mang về kho khống | UAT 29/12 16:55 |
| PC-03.14 | (Phiếu khác) Tạo rồi huỷ phiếu | ✅ Đạt | Sau khi huỷ, món ở studio | ST-13 (23/12 13:35) |
| **[PC-04](../uat/03-pic-chinh.md)** | **Báo thất lạc ở studio và tìm thấy lại** | | | |
| PC-04.1 | Mang 1 món `TEST` ra Stu 2 | ✅ Đạt | Món …00001E ở Stu 2 | UAT 15/12 15:51 |
| PC-04.2 | Dòng của món → **Báo thất lạc**, ghi lý do | ❌ Không đạt | Nút Báo thất lạc đã ra khỏi hộp sửa, hộp xác nhận mới không có ô ghi lý do. Muốn có lý do phải sửa Ghi chú, bấm Lưu rồi mới báo: khi đó tab Thất lạc hiện đúng ghi chú, nhưng trang của món vẫn không có<br>**Cách test:** Xuất studio, bấm sửa ở món đang ở Stu 2, gõ lý do vào ô Ghi chú, bấm Báo thất lạc › Xác nhận thất lạc. Mở tab Thất lạc và trang của món.<br>**Đúng ra:** Lý do được lưu và xem lại được. **Ví dụ:** gõ "quên ở bàn live" thì dòng Thất lạc phải hiện câu đó. | UAT 18/12 17:09 |
| PC-04.3 | Quản kho A xem Cần chú ý | ❌ Không đạt | Quản kho thấy món ở Cần chú ý, trạng thái Thất lạc. Nhưng dòng đó không ghi vị trí cuối Stu 2, không ghi ai báo; phải mở món ra xem Lịch sử thẻ mới biết<br>**Cách test:** Báo thất lạc một món đang ở Stu 2. Quản kho mở Cần chú ý › Đang mượn / thất lạc.<br>**Đúng ra:** Dòng đó ghi vị trí cuối là Stu 2 và tên người báo, để biết đi tìm ở đâu, hỏi ai. | UAT 15/12 15:52 |
| PC-04.4 | Tra cứu EPC món đó → **Báo đã tìm thấy** | ✅ Đạt | Tìm thấy xong món ở trạng thái "Trong kho"; lịch sử: Đã tìm thấy → Kho Lucky / Đã báo thất lạc → Stu 2. Cần chốt: về kho hay về lại studio | UAT 15/12 15:53 |
| **[PC-05](../uat/03-pic-chinh.md)** | **Cho mượn trọn vòng: yêu cầu → duyệt → bàn giao → trả** | | | |
| PC-05.1 | Khoản mượn → **Tạo yêu cầu mượn**: người mượn `TEST`, mục đích, hạn trả +7 ngày, quét **món A** | ⚠️ Cần xem | Chỉ giữ chỗ món sau khi duyệt: phiếu Chờ duyệt thì vẫn mang món đó ra studio được, duyệt rồi thì bị chặn. Tài liệu UAT ghi giữ từ lúc gửi yêu cầu. Cần chốt | UAT 15/12 15:59 |
| PC-05.2 | Lucky **tự duyệt** phiếu | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt | MF-12b (22/12 16:35) |
| PC-05.3 | **Bàn giao**: ô "Chọn đơn vị" | ✅ Đạt | 4 thẻ để chọn, đều của sản phẩm TEST-AUTO; đã chọn thẻ …000037 (thẻ quét lúc yêu cầu …000037). Góp ý G3: nên chọn sẵn thẻ đã quét | PC-36*, MF-12d (23/12 13:35) |
| PC-05.4 | Bàn giao kèm chữ ký người mượn, ảnh lúc giao | ✅ Đạt | Chữ ký lưu được, phiếu Đang mượn, tồn −1. Ảnh lúc giao: bấm Lưu thay đổi trước rồi Bàn giao đơn vị thì ảnh còn (đúng cách dùng, chốt 16/12/2026) | UAT 15/12 16:15 |
| PC-05.5 | Bàn giao **không chữ ký, không ảnh** (phiếu thứ hai) | ✅ Đạt | Bàn giao không chữ ký, không ảnh vẫn qua (không bắt buộc); danh sách phiếu ghi rõ "Bàn giao không chữ ký (LUCKY)" | UAT 15/12 16:02 |
| PC-05.6 | Người mượn trả: **Ghi nhận trả**, chọn tình trạng, chụp ảnh lúc trả | ✅ Đạt | chọn tình trạng Đã dùng cần ghi chú, thêm ảnh lúc trả; phiếu Đã trả; tồn trở lại 7; hồ sơ có ảnh lúc trả | UAT 15/12 16:15 |
| PC-05.7 | Để một phiếu quá hạn trả | ⏳ Chưa làm | Không tạo phiếu quá hạn: hệ thống nhắc qua Zalo tới số điện thoại trong hồ sơ người mượn. Cần một số thật của nhóm để thử |  |
| **[PC-06](../uat/03-pic-chinh.md)** | **Gửi vận chuyển trả brand** | | | |
| PC-06.1 | Vận chuyển → Tạo phiếu: quét 1 món `TEST`, lý do **Trả brand**, hãng **Tài xế riêng**, người nhận, mã vận đơn | ✅ Đạt | Phiếu PX-0074 | PP-20a (23/12 13:35) |
| PC-06.2 | Chưa chụp ảnh lúc đưa hàng ở mục Ảnh & video bàn giao shipper, bấm **Xác nhận đã bàn giao** | ✅ Đạt | Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng | BR-ảnh (23/12 13:35) |
| PC-06.3 | Bàn giao shipper: chụp ảnh lúc đưa hàng → Xác nhận → Đang giao → Đã giao | ✅ Đạt | PX-0070: Giao cho vận chuyển → Đang giao → Đã giao | RK-05b, RK-05d (22/12 16:35) |
| PC-06.4 | Thêm vào phiếu một món đang ở phiếu khác hoặc đang mượn | ✅ Đạt | Món đang mượn: bị chặn (Đơn vị không ở trên kệ); món ở phiếu khác: bị chặn (Đơn vị không ở trên kệ) | UAT 15/12 16:01 |
| PC-06.5 | Phiếu thứ hai: tạo rồi **Huỷ phiếu** | ✅ Đạt | Món …000037 trước khi tạo phiếu: trong kho; tồn trong kho trước 5, sau khi huỷ 5 | PP-20b (23/12 13:35) |
| PC-06.6 | Tìm lý do **Chuyển kho** | ⚠️ Cần xem | Chưa có, trong khi bộ lọc ở trang Vận chuyển lại có (ISS-19) | AD-59 (30/12 14:38) |
| **[PC-07](../uat/03-pic-chinh.md)** | **Rời kho hẳn: trả brand, thanh lý, tiêu hủy** | | | |
| PC-07.1 | Chọn 1 món `TEST` sắp hết hạn → **Tiêu hủy**, lý do ghi hay để trống đều được | ✅ Đạt | Tiêu hủy đúng: tồn −1, lịch sử và nhật ký có dòng Tiêu hủy. Để trống lý do vẫn được: đúng (chốt lại 21/12/2026) | UAT 21/12 13:20 |
| PC-07.2 | PIC phụ thử tiêu hủy | ✅ Đạt | Tiêu hủy được: trạng thái Đã tiêu hủy, trong kho 20 → 19 | RK-03b (22/12 16:35) |
| PC-07.3 | Tìm lại món đã tiêu hủy | ⚠️ Cần xem | Không có món TEST-AUTO đã rời kho để xem | RK-07, RK-08 (23/12 13:47) |
| PC-07.4 | **Xuất kho** lý do Tặng / tiêu hao, rồi lý do Thanh lý | ✅ Đạt | Tặng: lịch sử ghi "Đã tặng / tiêu hao tại kho". Thanh lý: ghi "Đã xuất kho: Thanh lý". Cả hai lần tồn kho giảm 1, món rời kho | UAT 18/12 17:13 |
| PC-07.5 | Xuất với lý do cần ghi chú mà để trống | ⚠️ Cần xem | Web đã bỏ lý do "Xuất kho (lý do khác)". Ba lý do còn lại (Trả brand, Tặng / tiêu hao, Thanh lý) đều không bắt ghi chú. Cần chốt có lý do nào phải ghi chú không | UAT 21/12 13:20 |
| PC-07.6 | Món xuất nhầm: **Hoàn về kho** | ✅ Đạt | Trạng thái: Trong kho; trong kho 20 → 21; lịch sử: Hoàn về kho → Kho Lucky / Đã tặng / tiêu hao tại kho / Đã thêm đơn vị | RK-04 (22/12 16:35) |
| **[PC-08](../uat/03-pic-chinh.md)** | **Tồn kho, cảnh báo, kiểm kê cuối ngày** | | | |
| PC-08.1 | So Tổng quan với Tồn kho và Đơn vị sau khi làm xong UAT-PC-02 → 06 | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 0; Đơn vị của tôi › số dòng chưa rời kho / tiêu hủy = 0 (trong đó 0 món không có thẻ RFID) | PC-56 (23/12 13:47) |
| PC-08.2 | Đối soát tồn: Tồn đầu + Nhập − Xuất = Tồn cuối | ✅ Đạt | 0 + 0 + 0 − 0 − 0 = 0; trang ghi Tồn cuối 0 | PC-58 (23/12 13:47) |
| PC-08.3 | Nhật ký ra / vào kho, lọc từng nghiệp vụ | ✅ Đạt | Nhập mới 25; Nhập lại kho 25; Đi live studio 18; Cho mượn 8; Gửi vận chuyển 5; Tiêu hủy 5; Thất lạc 2 dòng ở trang đầu | QK-41, RK-05e (30/12 14:38) |
| PC-08.4 | Cần chú ý: Sắp hết hạn, Lưu kho lâu | ✅ Đạt | TEST-AUTO Sản phẩm kiểm thử harness 534600000000000000000037 Kho Lucky Lucky – 12 thg 1, 2027 Còn 20 ngày | CB-01, CB-10, CB-12 (23/12 13:35) |
| **[PC-09](../uat/03-pic-chinh.md)** | **Quản lý PIC phụ của mình** | | | |
| PC-09.1 | Nhân viên → xem PIC phụ A | ⚠️ Cần xem | Nhân viên của tôi Những người bạn quản lý. Mỗi người chỉ có một quản lý. Thêm Đã chọn 0 Bỏ chọn Gỡ 0 Tên Điện thoại Vai trò Shop Ngày tạo Bạn chưa có | PC-61 (23/12 13:47) |
| PC-09.2 | Mở trang Shop bằng Lucky, rồi bằng PIC phụ A | ✅ Đạt | Không cần gán từng shop: PIC chính và PIC phụ quản lý chung mọi shop của PIC chính (chốt 16/12/2026). PIC phụ A và Lucky thấy cùng 2 shop: dove_store, vanish_official | UAT 16/12 xem lại |
| **[PC-10](../uat/03-pic-chinh.md)** | **Hộp dán thẻ chung: nhận, lấy lẻ, cất lại** | | | |
| PC-10.1 | Quét thẻ trên hộp, web chọn **Thẻ chung**, nhập 7 hồng và 3 đỏ | ✅ Đạt | 1 thẻ cho 10 món (7 hồng, 3 đỏ), tồn kho 5 lên 15 | UAT 28/12 |
| PC-10.2 | Brand gửi thêm 4 hồng: quét lại thẻ đó, nhập 4 | ❌ Không đạt | Nhập thêm 4 hồng, nhóm thành 14 món, sản phẩm khoá sẵn. Nhưng ô Khu vực vẫn trống, phải chọn lại (việc 71) | UAT 29/12 |
| PC-10.3 | Lấy 2 hồng ra Stu 3, mang về 1 cây còn nguyên, 1 cây đã dùng | ✅ Đạt | Mang ra Stu 3 rồi mang về, món đã dùng đếm riêng đúng | UAT 28/12 |
| PC-10.4 | Cho mượn 2 cây, bàn giao, nhận trả | ✅ Đạt | Yêu cầu, duyệt, bàn giao, nhận trả đều đúng số | UAT 28/12 |
| PC-10.5 | Trả brand 2 cây, giao tới Đã giao | ⚠️ Cần xem | Trên web mới thử tạo phiếu rồi huỷ (đạt). Giao tới Đã giao thì mới thử trên app: PX-0080, nhóm giảm đúng 2 | UAT 29/12 |
| PC-10.6 | Báo thất lạc 1 đỏ, rồi báo đã tìm thấy | ✅ Đạt | Số món giảm 1 rồi tăng lại 1 | UAT 28/12 |
| PC-10.7 | Xuất tặng 1 cây rồi Hoàn về kho; tiêu hủy 1 cây đỏ gãy | ✅ Đạt | Xuất tặng rồi hoàn về đủ số; tiêu hủy để trống ghi chú được | UAT 28/12 |
| PC-10.8 | Gỡ thẻ khi hộp còn hàng | ✅ Đạt | Nhóm còn món thì bị chặn | UAT 28/12 |
| PC-10.9 | Đếm cây trong hộp, so với trang nhóm, Tra cứu, Tồn kho | ⚠️ Cần xem | Trang nhóm, Tra cứu và Tồn kho khớp nhau. Còn thiếu bước người thật đếm cây trong hộp | UAT 29/12 |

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
| PP-02.1 | Gắn thẻ → Không thẻ → chọn sản phẩm `TEST`, mục đích **Event**, khu vực, HSD | ✅ Đạt | Hàng không thẻ 0 → 1; Tồn trong kho 1 → 2 | PP-10* (23/12 11:36) |
| PP-02.2 | Tra cứu bằng mã đơn vị vừa cấp | ✅ Đạt | Tìm thấy 1/2; mã lạ báo không xác định | PP-25 (30/12 14:38) |
| **[PP-03](../uat/04-pic-phu.md)** | **Soạn hàng đi live, chuyển studio giữa phiên, nhận về** | | | |
| PP-03.1 | Mang 1 món `TEST` ra **Stu 3** | ✅ Đạt | Trong kho 5 → 4; Đã xuất chưa về 0 → 1 | PP-16a (23/12 13:35) |
| PP-03.2 | Giữa phiên, chuyển món sang **Stu 1** (nút sửa trên dòng → Vị trí studio) | ✅ Đạt | B: Stu 1; A: Stu 3 | ST-02, ST-03 (23/12 13:35) |
| PP-03.3 | Mang về, chọn tình trạng sử dụng | ✅ Đạt | Trước khi mang ra: trong kho 5, chưa về 0; sau khi mang về: 5, 0 | PP-16b (23/12 13:35) |
| PP-03.4 | Mang ra studio một món đang cho mượn hoặc đang trong phiếu vận chuyển | ✅ Đạt | Món đang mượn: form ghi "Đang cho mượn", bấm Mang ra thì không cho. Món ở phiếu vận chuyển: ghi "Chờ xuất kho", cũng không cho | UAT 15/12 16:01 |
| PP-03.5 | Chuyển tiếp sang **Stu 2** rồi mới mang về (đi đủ 3 studio) | ✅ Đạt | 13:23 23 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …00000037 Nhập lại kho Stu 2 → Kho Lucky +1 4 → 5 PIC phụ A | ST-11 (23/12 13:35) |
| PP-03.6 | Một món khác đang ở Stu 3: brand lấy luôn, tạo phiếu Trả brand từ studio | ✅ Đạt | Không nhắc là đúng (chốt 15/12/2026); lịch sử không còn dòng mang về kho khống | UAT 29/12 16:55 |
| **[PP-04](../uat/04-pic-phu.md)** | **Giao hàng cho người mượn và nhận trả** | | | |
| PP-04.1 | Tạo yêu cầu mượn, quét món A | ✅ Đạt | Mã đơn vị 534600000000000000000037; có phiếu của TEST-AUTO Người mượn kiểm thử | PP-17a (23/12 13:35) |
| PP-04.2 | PIC phụ A **duyệt** phiếu | ✅ Đạt | Trạng thái sau khi duyệt: đã duyệt | PP-18 (23/12 13:35) |
| PP-04.3 | Bàn giao: chỉ chọn được món A; người mượn ký | ✅ Đạt | Ô Chọn đơn vị phải tự chọn; chỉ có món cùng sản phẩm (đúng thiết kế, PC-36*); người mượn ký qua link: được | UAT 15/12 16:00 |
| PP-04.4 | Nhận trả | ✅ Đạt | Trạng thái: đã trả; tồn trong kho 1 → 2 | PP-17c (23/12 11:36) |
| **[PP-05](../uat/04-pic-phu.md)** | **Không làm được việc ngoài quyền** | | | |
| PP-05.1 | Mở `/head`, `/panel/config`, `/panel/team`, `/panel/import` | ✅ Đạt | Bị chặn đúng ở: /head | PP-02, PP-03 (30/12 14:38) |
| PP-05.2 | Mở `/staff/samples/new` (tạo sản phẩm) | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new | PP-07 (30/12 14:38) |
| PP-05.3 | Mở `/panel/samples`, dán link món của Kho Mit | ✅ Đạt | Bị chặn | PP-04, PP-08 (30/12 14:38) |
| PP-05.4 | Mở "Nhân viên của tôi" (`/staff/mine/staff`) | ✅ Đạt | Menu không có mục Nhân viên. Ghi nhận: gõ thẳng link thì trang vẫn mở | PP-06 (30/12 14:38) |
| PP-05.5 | Khoản mượn: chọn nhiều phiếu | ⚠️ Cần xem | Chọn 2 phiếu thì nút Xoá SÁNG, PIC phụ bấm được (không bấm thử). Tài liệu UAT ghi không có nút Xoá; cần chốt PIC phụ có được xoá phiếu không (PP-19) | UAT 15/12 16:25 |
| PP-05.6 | Tiêu hủy một món, thanh lý một món thuộc kho mình | ✅ Đạt | PIC phụ tiêu hủy, PIC chính thanh lý đều được. Tiêu hủy không bắt ghi lý do: đúng (chốt lại 21/12/2026) | UAT 21/12 13:20 |
| PP-05.7 | Mở `/panel/scans` | ✅ Đạt | Bị đưa về trang của mình, không xem được lượt quét | UAT 15/12 16:25 |
| **[PP-06](../uat/04-pic-phu.md)** | **Cuối ca: kiểm lại hàng mình đã động vào** | | | |
| PP-06.1 | Tồn kho → Nhật ký ra / vào kho, lọc người PIC phụ A, hôm nay | ✅ Đạt | Gõ "PIC phụ A" vào ô tìm: 25 dòng trang đầu, đều do PIC phụ A làm; mới nhất: 16:22 15 thg 12 Kho Lucky TEST-AUTO Sản phẩm kiểm thử harness …0000001F Nhập lại kho TEST-AUTO Stu 9 (1621) → Kho Lucky +1 6 → 7 PIC phụ A | UAT 15/12 16:25 |
| PP-06.2 | So Tổng quan với trang Đơn vị và Tồn kho | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 33; Đơn vị của tôi › số món chưa rời kho / tiêu hủy = 33 (trong đó 26 món trong thẻ chung, 2 món không có thẻ RFID) | PP-24a, PP-24c (30/12 14:38) |
| PP-06.3 | Xuất studio → tab Đang ở studio | ✅ Đạt | Tab Đang ở studio còn 0 món của kho mình sau khi trả hết; Tồn kho: trong kho 7, chưa về 1 | UAT 15/12 16:24 |
| **[PP-07](../uat/04-pic-phu.md)** | **Nhận hộp dán thẻ chung bằng app rồi nhập trên web** | | | |
| PP-07.1 | App: quét thẻ trên hộp, chụp 1 ảnh, bấm **Gửi** | ✅ Đạt | Web nhận đúng thẻ và ảnh (thử trên điện thoại ảo, gõ mã thay cho quét) | UAT 29/12 |
| PP-07.2 | Web: mở thẻ đó, chọn **Thẻ chung**, nhập 2 hồng và 1 đỏ, lưu | ✅ Đạt | Thử 2 thẻ, mỗi thẻ 3 món, tồn kho 27 lên 33 | UAT 29/12 |
| PP-07.3 | Mở trang nhóm, xem ảnh | ❌ Không đạt | Ảnh có trong form nhưng lưu xong không vào nhóm, web báo 1 ảnh chưa tải lên được (việc 86) | UAT 29/12 |
| PP-07.4 | Lấy ra nhiều hơn số đang còn | ✅ Đạt | Không chọn được quá số đang còn | UAT 28/12 |

### Dữ liệu bộ UAT đã ghi lên staging

Toàn bộ trên dữ liệu TEST-AUTO. Cột cuối cho biết đã trả lại chưa.

| Giờ | Tài khoản | Việc | Trên cái gì | Trả lại |
|---|---|---|---|---|
| 15/12 15:31:23 | pic_phu | Báo đã tìm thấy | Món 00001D | (đây là bước hoàn tác) |
| 15/12 15:31:36 | pic_phu | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:31:50 | pic_phu | Mang về từ studio | Món 000012 | (đây là bước hoàn tác) |
| 15/12 15:32:41 | admin | Thêm vị trí studio | TEST-AUTO Stu 9 | Xoá ở bước cuối |
| 15/12 15:32:47 | admin | Đổi tên vị trí studio | TEST-AUTO Stu 9 → TEST-AUTO Stu 9 (đã sửa) | Xoá ở bước cuối |
| 15/12 15:33:43 | admin | Thêm vị trí studio | TEST-AUTO Stu 9 | Xoá ở bước cuối |
| 15/12 15:33:50 | admin | Đổi tên vị trí studio | TEST-AUTO Stu 9 → TEST-AUTO Stu 9 (đã sửa) | Xoá ở bước cuối |
| 15/12 15:34:03 | pic_phu | Mang ra studio | Món 00001F → TEST-AUTO Stu 9 (đã sửa) | Mang về ở bước sau |
| 15/12 15:34:45 | admin | Thêm Tình trạng nhập hàng (bắt buộc ghi chú) | TEST-AUTO Tình trạng | Xoá ở bước cuối |
| 15/12 15:35:17 | admin | Xoá Tình trạng nhập hàng | TEST-AUTO Tình trạng | (đây là bước hoàn tác) |
| 15/12 15:35:23 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích đang dùng | Xoá ở bước cuối |
| 15/12 15:35:40 | admin | Sửa đơn vị | Món 00001E: Mục đích sử dụng → TEST-AUTO Mục đích đang dùng | Trả về Event ở bước sau |
| 15/12 15:35:46 | admin | Đổi tên Mục đích sử dụng đang có món dùng | TEST-AUTO Mục đích đang dùng → TEST-AUTO Mục đích đổi tên | Xoá ở bước cuối |
| 15/12 15:36:07 | admin | Sửa đơn vị | Món 00001E: Mục đích sử dụng → Event | Trả về Event ở bước sau |
| 15/12 15:36:39 | lucky | Mang ra studio | Món 00001E → Stu 2 | Mang về ở bước sau |
| 15/12 15:36:58 | lucky | Báo thất lạc | Món 00001E đang ở Stu 2 | Báo đã tìm thấy ở bước sau |
| 15/12 15:37:39 | pic_phu | Mang ra studio | Món 00001D → Stu 2 | Mang về ở bước sau |
| 15/12 15:37:47 | pic_phu | Sửa dòng xuất studio | Món 00001D: hạn mang về → 14/12/2026 | Mang về kho ở bước sau |
| 15/12 15:38:04 | pic_phu | Sửa dòng xuất studio | Món 00001D: hạn mang về → 15/12/2026 | Mang về kho ở bước sau |
| 15/12 15:38:44 | pic_phu | Mang về từ studio | Món 00001D | (đây là bước hoàn tác) |
| 15/12 15:39:24 | pic_phu | Báo đã tìm thấy | Món 00001E | (đây là bước hoàn tác) |
| 15/12 15:39:37 | pic_phu | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:40:19 | admin | Xoá vị trí studio | TEST-AUTO Stu 9 (đã sửa) | (đây là bước hoàn tác) |
| 15/12 15:40:29 | admin | Xoá vị trí studio | TEST-AUTO Stu 9 | (đây là bước hoàn tác) |
| 15/12 15:40:39 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích đổi tên | (đây là bước hoàn tác) |
| 15/12 15:41:03 | admin | Sửa đơn vị | Món 00001E: bật hoặc tắt nhãn Event | Bỏ nhãn ở bước sau |
| 15/12 15:41:15 | pic_phu | Mang ra studio | Món 00001F → Stu 2 | Mang về ở bước sau |
| 15/12 15:42:03 | pic_phu | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:42:03 | pic_phu | Sửa hạn mang về 3 lần | 00001F | Đã mang về |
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
| 15/12 15:53:23 | pic_phu | Mang ra studio | Món 00001E → Stu 1 | Mang về ở bước sau |
| 15/12 15:53:32 | pic_phu | Mang về từ studio | Món 00001E | (đây là bước hoàn tác) |
| 15/12 15:53:38 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 15:54:32 | lucky | Bàn giao kèm ảnh và chữ ký | Món 00001E cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 15:55:37 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001D, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 15:55:44 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 15:55:56 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 15:57:12 | pic_phu | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
| 15/12 15:57:26 | pic_phu | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
| 15/12 15:57:46 | pic_phu | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:58:28 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 15:58:37 | pic_phu | Mang ra studio | Món 00001F → Stu 1 | Mang về ở bước sau |
| 15/12 15:58:46 | pic_phu | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 15:58:53 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:00:04 | lucky | Bàn giao kèm ảnh và chữ ký | Món 00001F cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:00:59 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món (thêm ảnh lúc trả) | (đây là bước hoàn tác) |
| 15/12 16:01:29 | pic_phu | Tạo phiếu vận chuyển | PX-0038 Trả brand, món 00001F | sẽ huỷ ngay |
| 15/12 16:01:49 | pic_phu | Huỷ phiếu vận chuyển | PX-0038 | (đây là bước hoàn tác) |
| 15/12 16:02:01 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 16:02:07 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:02:19 | lucky | Bàn giao (không chữ ký) | 1 món TEST-AUTO Sản phẩm kiểm thử harness (TEST-AUTO Sản phẩm kiểm thử harness Dove) cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:02:32 | lucky | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
| 15/12 16:03:13 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 16:03:19 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:03:42 | lucky | Bàn giao kèm ảnh | Món 00001F cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:04:29 | pic_phu | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
| 15/12 16:05:27 | admin | Tạo link mượn | TEST-AUTO Người mượn kiểm thử (không gửi cho ai) | Thu hồi link ở bước cuối |
| 15/12 16:05:55 | admin | Thu hồi mọi link mượn | TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:06:20 | pic_phu | Nhập hàng không thẻ | 1 món TEST-AUTO Sản phẩm kiểm thử harness (Event, Còn nguyên, HSD 31/12/2027) | Giữ lại, dùng cho các luồng sau |
| 15/12 16:06:39 | pic_phu | Mang ra studio | Món 000024 → Stu 3 | Mang về ở bước sau |
| 15/12 16:06:55 | pic_phu | Tạo phiếu vận chuyển | PX-0039 Trả brand, món 000024 | giao thật từ studio, món nhập riêng, KHÔNG hoàn tác |
| 15/12 16:07:19 | pic_phu | Sửa phiếu vận chuyển | PX-0039: mã vận đơn | — |
| 15/12 16:07:24 | pic_phu | Phiếu PX-0039: Giao cho vận chuyển | Món 000024 | KHÔNG hoàn tác, món nhập riêng để thử |
| 15/12 16:07:29 | pic_phu | Phiếu PX-0039: Đang giao | Món 000024 | KHÔNG hoàn tác, món nhập riêng để thử |
| 15/12 16:07:35 | pic_phu | Phiếu PX-0039: Đã giao | Món 000024 | KHÔNG hoàn tác, món nhập riêng để thử |
| 15/12 16:09:34 | lucky | Tạo yêu cầu mượn | TEST-AUTO Người mượn kiểm thử, món 00001F, hạn trả 22/12/2026 | Nhận trả ở bước sau |
| 15/12 16:09:40 | lucky | Duyệt yêu cầu mượn | Phiếu của TEST-AUTO Người mượn kiểm thử | Bàn giao rồi nhận trả ở bước sau |
| 15/12 16:10:03 | lucky | Bàn giao kèm ảnh | Món 00001F cho TEST-AUTO Người mượn kiểm thử | Nhận trả ở bước sau |
| 15/12 16:10:40 | admin | Tạo link mượn | TEST-AUTO Người mượn kiểm thử (không gửi cho ai) | Thu hồi link ở bước cuối |
| 15/12 16:11:06 | người mượn TEST-AUTO | Gửi yêu cầu mượn qua link | 1 món TEST-AUTO | Quản kho từ chối ở bước sau |
| 15/12 16:11:42 | admin | Thu hồi mọi link mượn | TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:12:02 | pic_phu | Ghi nhận trả | TEST-AUTO Người mượn kiểm thử trả 1 món | (đây là bước hoàn tác) |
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
| 15/12 16:16:32 | quan_kho | Từ chối yêu cầu mượn | Phiếu gửi qua link của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:16:40 | quan_kho | Từ chối yêu cầu mượn | Phiếu gửi qua link của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:16:52 | admin | Thu hồi mọi link mượn | TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:18:12 | admin | Tạo link mượn | TEST-AUTO Người mượn kiểm thử (không gửi cho ai) | Thu hồi link ở bước cuối |
| 15/12 16:18:37 | người mượn TEST-AUTO | Gửi yêu cầu mượn qua link | 1 món TEST-AUTO | Quản kho từ chối ở bước sau |
| 15/12 16:18:56 | quan_kho | Từ chối yêu cầu mượn | Phiếu gửi qua link của TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:19:09 | admin | Thu hồi mọi link mượn | TEST-AUTO Người mượn kiểm thử | (đây là bước hoàn tác) |
| 15/12 16:21:26 | admin | Thêm vị trí studio | TEST-AUTO Stu 9 | Xoá ở bước cuối |
| 15/12 16:21:32 | admin | Đổi tên vị trí studio | TEST-AUTO Stu 9 → TEST-AUTO Stu 9 (1621) | Xoá ở bước cuối |
| 15/12 16:21:46 | pic_phu | Mang ra studio | Món 00001F → TEST-AUTO Stu 9 (1621) | Mang về ở bước sau |
| 15/12 16:22:02 | pic_phu | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
| 15/12 16:22:12 | admin | Xoá vị trí studio | TEST-AUTO Stu 9 (1621) | CHƯA xoá được vì đã có lịch sử, còn trong danh sách |
| 15/12 16:22:34 | admin | Thêm Tình trạng nhập hàng (bắt buộc ghi chú) | TEST-AUTO Tình trạng | Xoá ở bước cuối |
| 15/12 16:23:06 | admin | Xoá Tình trạng nhập hàng | TEST-AUTO Tình trạng | (đây là bước hoàn tác) |
| 15/12 16:23:11 | admin | Thêm Mục đích sử dụng | TEST-AUTO Mục đích đang dùng | Xoá ở bước cuối |
| 15/12 16:23:29 | admin | Sửa đơn vị | Món 00001F: bật hoặc tắt nhãn TEST-AUTO Mục đích đang dùng | Bỏ nhãn ở bước sau |
| 15/12 16:23:35 | admin | Đổi tên Mục đích sử dụng đang có món dùng | TEST-AUTO Mục đích đang dùng → TEST-AUTO Mục đích đổi tên | Xoá ở bước cuối |
| 15/12 16:23:56 | admin | Sửa đơn vị | Món 00001F: bật hoặc tắt nhãn TEST-AUTO Mục đích đổi tên | Bỏ nhãn ở bước sau |
| 15/12 16:24:10 | admin | Xoá Mục đích sử dụng | TEST-AUTO Mục đích đổi tên | (đây là bước hoàn tác) |
| 15/12 16:26:49 | pic_phu | Mang ra studio | Món 00001F → Stu 2 | Mang về ở bước sau |
| 15/12 16:26:58 | pic_phu | Sửa dòng xuất studio | Món 00001F: hạn mang về → 14/12/2026 | Mang về kho ở bước sau |
| 15/12 16:27:15 | pic_phu | Sửa dòng xuất studio | Món 00001F: hạn mang về → 15/12/2026 | Mang về kho ở bước sau |
| 15/12 16:27:46 | pic_phu | Mang về từ studio | Món 00001F | (đây là bước hoàn tác) |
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
| AD-80 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 35; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 35; Tồn kho › ô Đang trong kho = 35 |
| AD-81 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 2; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 2 |
| AD-82 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 1 + 42 + 36 − 39 − 5 = 35; trang ghi Tồn cuối 35 |
| AD-01 | Đúng | Admin thấy đủ menu cấu hình và nghiệp vụ | ✅ Đạt | Đủ 17 mục |
| AD-08 | Chặn | Mời thành viên với email sai định dạng: form không nhận | ✅ Đạt | Ô Email báo sai định dạng khi gõ "khong-phai-email" |
| AD-15 | Đúng | Sắp hết hạn: số ở ô Tổng quan bằng số dòng trong danh sách Cần chú ý | ✅ Đạt | Ô Tổng quan = 2; danh sách = 2 |
| AD-23 | Đúng | Lưu kho lâu: chỉ có món từ mốc 90 ngày trở lên | ✅ Đạt | Danh sách trống, có câu báo không có món nào |
| AD-28 | Đúng | Lưu kho lâu: đổi "Không di chuyển … ngày" thì danh sách lọc theo | ✅ Đạt | 1 ngày: 38 món; 30 ngày: 4 món; 3650 ngày: 0 món |
| AD-30 | Đúng | Cấu hình mượn qua link: tối đa 5 mẫu, 30 ngày | ✅ Đạt | Đang đặt 5 đơn vị, 30 ngày |
| AD-39 | Chặn | Đặt xe vận chuyển: máy chủ đã có khoá cài đặt | ⚠️ Cần xem | Trang báo máy chủ chưa đặt khoá (APP_SECRET) nên chưa đặt xe được. Chờ đội phát triển cài<br>**Cách test:** Admin mở Cấu hình, xem phần đặt xe.<br>**Đúng ra:** Đội phát triển cài khoá trên máy chủ. Chưa cài thì chưa thử đặt xe được. |
| AD-52 | Đúng | Mục đích sử dụng có đủ nhãn theo BR-32 | ✅ Đạt | Đủ 9 nhãn |
| AD-53 | Chặn | Không còn nhãn Minigame khi nhập kho (BR-31: quà minigame không nhập kho BK) | ⚠️ Cần xem | Minigame vẫn còn trong danh sách Mục đích sử dụng (ISS-20)<br>**Cách test:** Admin mở Mục đích sử dụng, tìm Minigame.<br>**Đúng ra:** Cần nhóm chốt (ISS-20 còn mở): recap 04/12 nói quà minigame không nhập kho BK, nhưng danh sách mục đích vẫn có Minigame. **Ví dụ:** PIC chọn nhầm Minigame là quà bị đếm vào tồn kho. |
| AD-58 | Đúng | Lý do xuất kho: đủ 4 lý do, đều bắt buộc ghi chú | ⚠️ Cần xem | Không có trong danh sách: Xuất kho (lý do khác). Admin có thể đã tự xoá (xem Nhật ký thao tác, exit-reasons)<br>**Cách test:** Admin mở Lý do xuất kho, xem công tắc Bắt buộc ghi chú.<br>**Đúng ra:** Cần nhóm chốt lý do nào phải ghi chú, rồi bật trên trang này. |
| AD-59 | Chặn | Lý do xuất kho có "Chuyển kho" | ⚠️ Cần xem | Chưa có, trong khi bộ lọc ở trang Vận chuyển lại có (ISS-19)<br>**Cách test:** Admin mở Lý do xuất kho, tìm Chuyển kho. Mở Vận chuyển, xem ô lọc Lý do.<br>**Đúng ra:** Cần nhóm chốt (ISS-19 còn mở). Hai nơi phải giống nhau. **Ví dụ:** chuyển 1 món từ Kho Lucky sang Kho Min thì hiện không có lý do nào đúng để chọn. |
| AD-62 | Đúng | Vị trí kho: 3 kho, mỗi kho đúng PIC chính | ⚠️ Cần xem | Kho Lucky Tòa chính Tầng 6 — Lucky; Kho Min Tòa chính Tầng 6 — MIN; Kho Mit Tòa chính Tầng G — MIT |
| AD-66 | Chặn | Nhập file người dùng có dòng sai: báo đúng dòng, không ghi dòng nào | ✅ Đạt | Báo dòng 2 sai vai trò, dòng 3 sai email, "chưa nhập gì"; Nhân sự không có thêm ai |
| AD-68 | Biên | Nhập file người dùng 501 dòng: bị chặn vì quá 500, báo bằng tiếng Việt | ❌ Không đạt | Bị chặn đúng, nhưng câu báo là tiếng Anh lẫn mã kỹ thuật: "A user sheet can have at most 500 rows USER_IMPORT_TOO_LARGE" (ảnh lỗi lưu trên máy: AD-68-admin.png)<br>**Cách test:** Nhập dữ liệu › Người dùng, chọn file 501 dòng, bấm Kiểm tra file.<br>**Đúng ra:** Lỗi nhẹ: chặn đúng, chỉ sai câu chữ. Nên báo "File có 501 dòng, tối đa 500 dòng. Hãy tách thành 2 file". |
| AD-69 | Chặn | Nhập file sản phẩm có thương hiệu chưa tồn tại: báo lỗi, không ghi | ✅ Đạt | Báo "1 thương hiệu chưa có trong danh mục", nút Nhập bị khoá nên không ghi gì |
| AD-72 | Chặn | Tải lên file không phải CSV: ô chọn file chỉ nhận .csv | ✅ Đạt | Ô chọn file chỉ nhận: .csv,text/csv |
| AD-78 | Số liệu | Nhật ký thao tác: lọc theo người ra đúng người, không lộ mật khẩu | ✅ Đạt | 50 dòng, đều của Admin; không thấy mật khẩu |
| AD-79 | Đúng | Nhật ký thao tác: lọc theo đối tượng "loans" | ✅ Đạt | 50 dòng, 0 dòng không phải loans |
| AD-84 | Số liệu | Tổng quan Admin: cộng 3 kho bằng Toàn kho | ⚠️ Cần xem | Script không chạy hết: Locator.click: Timeout 12000ms exceeded.<br>**Cách test:** Tổng quan, bấm lần lượt Toàn kho, LUCKY, MIN, MIT và cộng lại.<br>**Đúng ra:** Cộng 3 kho bằng Toàn kho. Món chưa xếp kho nào cần có chỗ xem riêng, nếu không sẽ bị quên. |

## Quản kho

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| QK-03 | Quyền | Quản kho không vào được Cấu hình, Nhân sự, Nhập file, Lý do xuất kho | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import, /panel/samples/exit-reasons |
| QK-08 | Số liệu | Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho | ✅ Đạt | Tổng quan › ô Tồn kho "… thẻ đang có trong kho" = 35; Tổng quan › khung Thẻ theo trạng thái › Trong kho = 35; Tồn kho › ô Đang trong kho = 35 |
| QK-09 | Số liệu | Số món đang ở studio khớp giữa Tổng quan và Tồn kho | ✅ Đạt | Tổng quan › khung Thẻ theo trạng thái › Đang ở studio = 2; Tồn kho › ô Đã xuất, chưa về › "… ở studio" = 2 |
| QK-38 | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 1 + 42 + 36 − 39 − 5 = 35; trang ghi Tồn cuối 35 |
| QK-01 | Đúng | Quản kho thấy đủ menu | ✅ Đạt | Đủ 11 mục |
| QK-02 | Quyền | Quản kho gõ link /panel thì về giao diện của mình | ✅ Đạt | Được đưa về /head |
| QK-05 | Quyền | Quản kho không có nút Xoá sản phẩm | ⚠️ Cần xem | Thấy nút Xoá |
| QK-06 | Số liệu | Đơn vị: cộng 3 kho bằng "Mọi kho" | ⚠️ Cần xem | Mọi kho = 23; Lucky 18 + Min 0 + Mit 1 = 19. 4 món không thuộc kho nào, cần xem là dữ liệu mẫu hay đếm sót<br>**Cách test:** Đơn vị, đổi ô lọc kho lần lượt 3 kho rồi cộng lại.<br>**Đúng ra:** Bằng Mọi kho. Hiện có các món cũ chưa gán kho nào (ví dụ "4 piece skincare gift set"): cần gán kho hoặc xoá. |
| QK-10 | Số liệu | Tổng quan Quản kho: cộng 3 kho bằng Toàn kho | ⚠️ Cần xem | Script không chạy hết: Locator.click: Timeout 12000ms exceeded.<br>**Cách test:** Tổng quan, bấm lần lượt Toàn kho, LUCKY, MIN, MIT và cộng lại.<br>**Đúng ra:** Cộng 3 kho bằng Toàn kho. Phần lệch là món chưa xếp kho. |
| TC-10 | Số liệu | Tổng quan chia 3 kiểu gắn thẻ, cộng lại bằng tổng số món | ❌ Không đạt | Chưa có ô Hàng đang quản lý, vẫn là một ô "Thẻ RFID đã gán" = 38 (ảnh lỗi lưu trên máy: TC-10-quan_kho.png)<br>**Cách test:** Mở Tổng quan, xem ô đầu tiên.<br>**Đúng ra:** Ô tên Hàng đang quản lý, đếm theo món, chia Thẻ riêng, Thẻ chung, Không thẻ; cộng 3 dòng bằng tổng (chốt 29/12, việc 82). |
| QK-11 | Số liệu | Thẻ từng kho ghi đúng PIC: Lucky / PIC phụ, MIN, MIT | ⚠️ Cần xem | Kho Lucky: Lucky / PIC phụ A; Kho Min: MIN / —; Kho Mit: MIT / — |
| QK-12 | Đúng | Biểu đồ Tồn kho đổi theo Ngày / Tuần / Tháng / Quý / Năm | ✅ Đạt | 5/5 kỳ ra biểu đồ khác nhau |
| QK-13 | Số liệu | Mục đích sử dụng: cộng các nhãn bằng tổng thẻ có nhãn | ✅ Đạt | Tổng 25; cộng các nhãn đang hiện = 25 |
| QK-14 | Đúng | Sản phẩm theo shop › Xem tất cả: mở trang Shop, số shop khớp | ⚠️ Cần xem | Tổng quan ghi 3 shop; trang Shop có 15 |
| QK-16 | Đúng | Sắp hết hạn: số ngày còn lại tính đúng từ hôm nay | ✅ Đạt | 1 món, số ngày đúng hết |
| QK-17 | Biên | Sắp hết hạn: đổi "Hết hạn trong … ngày" thì danh sách lọc theo | ✅ Đạt | 1 ngày: 1 món; 30 ngày: 2 món; 365 ngày: 6 món |
| QK-20 | Đúng | Cần chú ý › Đang ở studio khớp trang Xuất studio | ⚠️ Cần xem | Cần chú ý 2 món; Xuất studio 0 món. Chỉ có ở Cần chú ý: …000121, …000142 (có thể là dữ liệu mẫu không có phiếu xuất)<br>**Cách test:** So Cần chú ý › Đang ở studio với trang Xuất studio.<br>**Đúng ra:** Hai nơi cùng một danh sách. Hiện có món ghi "Tại studio" mà không có phiếu xuất nào, nên không ai bấm Mang về được. |
| QK-21 | Đúng | Cần chú ý › Vận chuyển có cả phiếu Đang chuẩn bị | ✅ Đạt | Trang Vận chuyển có 0 phiếu Đang chuẩn bị; Cần chú ý hiện 0 phiếu (chỉ liệt kê phiếu đang giao, đã giao). Cần chốt có hiện phiếu đang chuẩn bị không |
| QK-22 | Biên | Phiếu vận chuyển để Đang chuẩn bị quá lâu thì có cảnh báo | ✅ Đạt | PX-0002, PX-0003 không còn treo |
| QK-23 | Đúng | Cần chú ý › Đang mượn / thất lạc: số món khớp Tổng quan | ✅ Đạt | Tổng quan: đang mượn + thất lạc = 0; danh sách = 0 |
| QK-26 | Biên | Yêu cầu mượn đã qua hạn trả thì không còn chờ duyệt | ⚠️ Cần xem | 2 phiếu đã qua hạn trả vẫn chờ duyệt, vẫn có nút Duyệt: Lotion Cân Bằng Ẩm & Hỗ Trợ Làm Dịu Da Snowy Region 160ml · . Đề xuất: không cho duyệt khi hạn trả đã qua<br>**Cách test:** Khoản mượn › Chờ duyệt, tìm phiếu có hạn trả đã qua.<br>**Đúng ra:** Hạn trả đã qua thì duyệt xong là quá hạn ngay. Cần chốt: tự huỷ, hay bắt đổi hạn trước khi duyệt. |
| QK-31 | Số liệu | Khoản mượn: lọc theo Loại ra đúng loại | ✅ Đạt | Host 0; KOC 50; KOL 0; Social 0; Studio 0; không dòng nào sai loại |
| QK-35 | Số liệu | Vận chuyển: cộng các tab trạng thái bằng "Tất cả" | ✅ Đạt | Tất cả 78; cộng các tab = 78 (Đã giao 14, Đã huỷ 64) |
| QK-36 | Đúng | Vận chuyển: bộ lọc Lý do lọc đúng | ✅ Đạt | Chuyển kho: 0; Trả brand: 50; Tặng / tiêu hao: 0; Thanh lý: 0; Từ thiện: 0 |
| QK-39 | Số liệu | Tồn kho: cộng 3 kho bằng Tất cả kho | ⚠️ Cần xem | Trong kho 35 (cộng 3 kho 34); đã xuất chưa về 3 (cộng 0); thất lạc 0 (cộng 0). Phần lệch là món không thuộc kho nào, cần đối chiếu<br>**Cách test:** Tồn kho, đổi ô lọc kho lần lượt 3 kho rồi cộng lại.<br>**Đúng ra:** Bằng Tất cả kho. Phần lệch là món chưa xếp kho. |
| QK-41 | Đúng | Nhật ký ra / vào kho: mỗi bộ lọc ra đúng nghiệp vụ | ✅ Đạt | Nhập mới 25; Nhập lại kho 25; Đi live studio 18; Cho mượn 8; Gửi vận chuyển 5; Tiêu hủy 5; Thất lạc 2 dòng ở trang đầu |
| QK-43 | Chặn | Xem tổng nhập / xuất / tồn theo Tháng và Quý, có Xuất Excel (FR-45) | ⚠️ Cần xem | Tháng: -4 + 46 + 37 − 39 − 5 = 35; trang ghi Tồn cuối 35; Quý: -4 + 46 + 37 − 39 − 5 = 35; trang ghi Tồn cuối 35. Phép cộng đúng nhưng Tồn đầu kỳ bị âm, vô lý; có nút Xuất Excel<br>**Cách test:** Tồn kho, bấm Tháng, xem Đối soát tồn.<br>**Đúng ra:** Tồn đầu kỳ nhỏ nhất là 0. **Ví dụ:** đầu năm kho chưa có gì thì phải ghi 0, không thể ghi −4 món. |
| QK-44 | Đúng | Chuông thông báo có yêu cầu mượn mới và nhắc cận date | ✅ Đạt | 27 thông báo đang hiện: 13 về yêu cầu mượn, 7 về cận date |
| QK-45 | Đúng | Bấm một thông báo thì mở đúng trang | ✅ Đạt | Bấm thông báo mượn TEST-AUTO, mở ra /head/loans/(mã) |

## PIC chính

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| Đăng nhập | Lỗi chạy | Phiên đăng nhập hết hạn hoặc chưa có | ⚠️ Cần xem | Chạy: python tools/staging/login.py lucky |

## PIC phụ

| Mã | Loại | Nội dung | Kết quả | Ghi chú |
|---|---|---|---|---|
| PP-02 | Quyền | PIC phụ không vào được trang Quản kho | ✅ Đạt | Bị chặn đúng ở: /head |
| PP-03 | Quyền | PIC phụ không vào được Cấu hình, Nhân sự, Nhập file | ✅ Đạt | Bị chặn đúng ở: /panel/config, /panel/team, /panel/import |
| PP-07 | Quyền | PIC phụ không tạo được sản phẩm | ✅ Đạt | Bị chặn đúng ở: /staff/samples/new |
| PP-06 | Quyền | Menu của PIC phụ không có mục Nhân viên | ✅ Đạt | Menu không có mục Nhân viên. Ghi nhận: gõ thẳng link thì trang vẫn mở |
| PP-04 | Quyền | Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit | ✅ Đạt | Bị chặn |
| PP-05 | Quyền | Trang Tồn kho (/panel/stock) chỉ có Kho Lucky trong bộ lọc kho | ✅ Đạt | Chỉ có Kho Lucky |
| PP-24a | Số liệu | Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị | ✅ Đạt | Tổng quan › ô Thẻ RFID đã gán = 33; Đơn vị của tôi › số món chưa rời kho / tiêu hủy = 33 (trong đó 26 món trong thẻ chung, 2 món không có thẻ RFID) |
| PP-24b | Đúng | Tồn kho: đã bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" | ✅ Đạt | Không còn dòng này |
| PP-24c | Số liệu | Đối soát tồn cộng trừ ra đúng Tồn cuối | ✅ Đạt | 0 + 41 + 36 − 39 − 5 = 33; trang ghi Tồn cuối 33 |
| PP-01 | Đúng | PIC phụ thấy đủ menu, không có mục Nhân viên | ✅ Đạt | Đủ 11 mục |
| PP-08 | Quyền | Món của Kho Mit: PIC phụ xem được nhưng không sửa, xuất, tiêu hủy được | ✅ Đạt | Tra EPC thấy món ở Kho Mit; trang sản phẩm không có nút sửa, xuất; không chọn được món để thao tác |
| PP-15 | Chặn | PIC phụ nhập hàng bỏ trống ô bắt buộc: không lưu | ✅ Đạt | Không lưu, báo chọn sản phẩm. Phần quét thẻ đã gắn cần máy quét nên chưa thử |
| PP-22 | Chặn | PIC phụ mang ra studio một món đã rời kho: bị chặn | ✅ Đạt | Quét …000006: form không ghi trạng thái, nút Mang ra bị khoá |
| PP-21 | Biên | PIC phụ làm tiếp được phiếu mình để dở từ 01/12 | ⚠️ Cần xem | Không thấy PX-0003 ở tab Đang chuẩn bị (đã xử lý xong hoặc không được xem) |
| AD-18 | Số liệu | Cần chú ý của PIC phụ không có món kho khác | ✅ Đạt | 1 dòng ở 4 tab, không có món Kho Min, Kho Mit |
| PP-23 | Đúng | Thông báo của PIC phụ chỉ về hàng mình phụ trách | ✅ Đạt | 23 thông báo đang hiện, không có sản phẩm kho khác |
| PP-24 | Số liệu | Tổng quan của PIC phụ giống PIC chính | ⚠️ Cần xem | Món đang quản lý: Lucky None, PIC phụ 33; Đang mượn: Lucky None, PIC phụ 0; Trong kho: Lucky None, PIC phụ 33 |
| PP-25 | Đúng | Tra cứu 2 mã một lần: mã đúng ra món, mã lạ báo không xác định | ✅ Đạt | Tìm thấy 1/2; mã lạ báo không xác định |
| PP-13 | Biên | Màn hình điện thoại (rộng 390): form không phải cuộn ngang, thấy nút Lưu | ✅ Đạt | 3 form (nhập hàng, ra studio, mượn) vừa màn hình |

## Dữ liệu đã ghi lên staging trong lần chạy này

Không ghi gì.

Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Chỉ bộ RK (chạy khi staging có bản mới) cho rời kho hẳn, và chỉ trên món TEST-AUTO nhập riêng cho bộ đó.

## Việc đã log lên Syncore Hub

Mỗi trường hợp Không đạt là một việc giao cho người phụ trách. Đã có việc cùng mã thì không tạo trùng.

| Mã test | Việc | Tình trạng |
|---|---|---|
| AD-68 | QUNLKHOBK-23 | đã bị xoá trên Hub, không tạo lại |
| TC-10 | QUNLKHOBK-82 | đã có (Todo) |

## Chưa test

4 kịch bản có **291** trường hợp. Lần này máy kiểm **67**, còn **224** chưa kiểm.

| Kịch bản | Đã kiểm | Tổng |
|---|---|---|
| Admin | 23 | 93 |
| Quản kho | 29 | 58 |
| PIC chính | 0 | 112 |
| PIC phụ | 15 | 28 |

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
| AD-70 | File sản phẩm có dòng trùng cả Item ID lẫn mã canonical với sản phẩm đã có |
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
| PP-10 | Gắn thẻ 3 đơn vị `TEST` bằng máy cầm tay |
| PP-11 | Gắn thẻ một lô **20 món cùng sản phẩm** |
| PP-12 | Mất mạng giữa chừng khi đang gắn thẻ (tắt wifi vài giây) |

</details>

<details><summary><b>Máy làm được, chưa viết script</b> (87)</summary>

| Mã | Trường hợp |
|---|---|
| AD-04 | Đăng xuất, rồi dán thẳng link `/panel/config` |
| AD-35 | Ở form tạo sản phẩm, nhập một mã vạch có thật mà chưa sản phẩm nào có |
| AD-38 | Nhập mã vạch mà không nguồn nào có |
| AD-45 | **Shop:** thêm shop `TEST`, gán PIC, nhập Id shop Shopee |
| AD-46 | Thêm shop trùng Id shop Shopee với shop đã có |
| AD-48 | **Thương hiệu:** thêm, sửa tên, xoá thương hiệu `TEST` không có sản phẩm |
| AD-49 | Thêm thương hiệu trùng tên (khác hoa / thường, ví dụ `clio` và `Clio`) |
| AD-51 | **Đơn vị tính:** đổi tên `TEST` |
| AD-64 | **Vị trí studio:** thêm `TEST Stu`, xem số món |
| AD-87 | Đổi PIC của một shop `TEST` từ Lucky sang Mit |
| AD-91 | Dòng để trống mã canonical, Item ID **đã có** trên web |
| AD-92 | Dòng để trống mã canonical, Item ID đang có ở **nhiều** sản phẩm |
| AD-93 | File có 2 dòng giống hệt nhau |
| AD-74 | **Phiên live:** lên lịch một phiên `TEST`, loại Hằng ngày / Mega |
| AD-75 | Lên lịch phiên với giờ kết thúc trước giờ bắt đầu, hoặc thiếu nền tảng |
| AD-85 | Ô **Hàng đang quản lý**: đổi bộ lọc Lucky / Min / Mit, xem 3 dòng Thẻ riêng, Thẻ chung, Không thẻ |
| QK-50 | Bấm lần lượt dòng Thẻ riêng, Thẻ chung, Không thẻ ở ô Hàng đang quản lý |
| QK-51 | Nhập một nhóm Thẻ chung 10 món, xem lại Tổng quan |
| QK-52 | Nhập 2 món Không thẻ, xem lại Tổng quan |
| QK-53 | Lấy 3 món từ nhóm cho mượn, xem lại Tổng quan |
| QK-54 | Mở Tổng quan trên điện thoại |
| QK-15 | Khung **Hoạt động gần đây** sau khi Lucky làm 1 thao tác ở cửa sổ khác |
| QK-55 | **Tạo sản phẩm** `TEST`: điền Tên, Thương hiệu, Đơn vị tính, Ngành hàng, Shop |
| QK-56 | Tạo sản phẩm thiếu ô có dấu *, hoặc gõ tên đã có |
| QK-57 | Người mượn `TEST`: Sửa, tắt **Đang hoạt động**, rồi tạo yêu cầu mượn |
| QK-30 | Chọn nhiều phiếu, dùng thao tác hàng loạt Duyệt / Từ chối |
| QK-32 | Duyệt phiếu có món đang ở studio hoặc đang trong phiếu vận chuyển |
| QK-33 | Trang **Xuất studio**, các tab Đang ở studio / Quá hạn / Đã mang về / Thất lạc |
| PC-01 | Đăng nhập, vào `/staff` |
| PC-02 | Trang Tồn kho → bộ lọc Kho |
| PC-03 | Mở `/staff/samples/new` (Tạo sản phẩm) |
| PC-04 | Mở `/panel/samples` |
| PC-05 | Mở `/panel`, `/panel/config`, `/panel/team` |
| PC-06 | Mở `/head` |
| PC-07 | Dán link sản phẩm của Kho Mit (Lotion Snowy Region) `/staff/samples/07cbb33f-…` |
| PC-10 | Bỏ trống lần lượt: Sản phẩm, Khu vực, Hạn sử dụng |
| PC-11 | Chọn tình trạng **Hư hỏng** (có dấu bút) mà không ghi chú |
| PC-13 | Ngày nhận ở tương lai; hạn sử dụng đã qua; hạn sử dụng trước ngày nhận |
| PC-14 | Nhập ngày mở bao bì + thời hạn sau mở 6 tháng |
| PC-15 | Gõ dở form, đóng tab, mở lại phiên gắn thẻ |
| PC-19 | Gắn thẻ → Không thẻ, số lượng 0 hoặc âm |
| PC-22 | Mục đích sử dụng chọn **Minigame** |
| PC-65 | Nhập nhầm 1 món đang trong kho: Đơn vị → đánh dấu → **Gỡ** |
| PC-66 | **Gỡ** hoặc **Tiêu hủy** món đang ở studio, đang cho mượn |
| TN-15 | Một yêu cầu mượn, quét thẻ của 2 nhóm |
| TN-17 | Phiếu Trả brand 2 món của nhóm, giao tới Đã giao |
| TN-22 | Gỡ thẻ khi nhóm đã hết món, rồi dùng thẻ đó cho hộp khác |
| TN-23 | **Sửa thông tin** nhóm: đổi hạn dùng, khu vực |
| TN-25 | Hai người cùng lấy món **cuối cùng** của một loại |
| TN-26 | Lưu nhóm trên web khi máy quét đang có phiên nhập dở |
| TN-27 | Mở Lịch sử thẻ của nhóm sau khi lấy 2 hồng, 1 đỏ |
| PC-24 | Mang ra studio một đơn vị đang mượn / đang trong phiếu vận chuyển / đã rời kho |
| PC-70 | Hai người cùng mở form, cùng mang **một món** ra studio |
| PC-25 | Quét EPC không tồn tại hoặc của kho khác |
| PC-27 | Mang về, chọn tình trạng "Đã mở bao bì" (bắt buộc ghi chú) mà không ghi chú |
| PC-28 | Mang về **1 trong 2** đơn vị |
| ST-01 | Mang 2 đơn vị `TEST` ra **Stu 3** |
| ST-02 | Chuyển 1 đơn vị sang **Stu 1** (nút sửa → Vị trí studio → Lưu) |
| ST-03 | Xem Tồn kho sau ST-02 |
| ST-04 | Lọc Xuất studio theo Vị trí studio; mở ô chọn vị trí |
| ST-05 | Chuyển tiếp Stu 1 → **Stu 2** và đổi hạn mang về |
| ST-06 | Lịch sử thẻ của đơn vị đã chuyển |
| ST-07 | Chuyển studio một đơn vị đã báo thất lạc hoặc đã mang về |
| ST-08 | Chuyển sang đúng studio đang đứng (Stu 2 → Stu 2) |
| ST-09 | Đơn vị đã quá hạn mang về rồi mới chuyển studio |
| ST-10 | Quản kho A và Lucky cùng xem sau ST-02 |
| ST-11 | Mang về đơn vị đã chuyển |
| ST-13 | Huỷ phiếu ở ST-12 |
| PC-33 | Gửi khi thiếu người mượn hoặc chưa có đơn vị |
| PC-34 | Hạn trả ở quá khứ; 201 đơn vị (giới hạn 200) |
| PC-37 | Bàn giao **không chữ ký** |
| PC-40 | Người mượn: thêm, sửa số điện thoại |
| PC-44 | Ảnh > 5 MB, video > 100 MB, tệp thứ 21 |
| PC-45 | Thêm đơn vị đang ở phiếu vận chuyển khác (PX-0003 đang giữ 1 đơn vị Dove) |
| PC-46 | Chọn Grab Express / Lalamove mà không có tọa độ điểm giao |
| PC-48 | Phiếu PX-0003 do PIC phụ A tạo, Đang chuẩn bị từ 01/12 |
| PC-49 | Tạo phiếu lý do **Chuyển kho** |
| PC-50 | Trạng thái Thất bại → Giao lại / Hoàn về; Thất lạc |
| PC-56 | So **Tổng quan › ô Hàng đang quản lý** (tên cũ: Thẻ RFID đã gán) với số dòng chưa rời kho / chưa tiêu hủy ở **Đơn vị của tôi** |
| PC-57 | Mở trang Tồn kho, xem dải "Trong 30 ngày qua" |
| PC-58 | Đối soát tồn: Tồn đầu + Nhập mới + Nhập lại − Xuất − Tiêu huỷ = Tồn cuối (ngày 14/12/2026: 0 + 2 + 4 − 5 = 1) |
| PC-59 | Cần chú ý → Sắp hết hạn / Lưu kho lâu |
| PC-60 | Thông báo (21 mới) |
| PC-61 | **Nhân viên của tôi**: thấy PIC phụ A |
| PP-14 | Gắn thẻ cho sản phẩm thuộc shop không do Lucky phụ trách |
| PP-18 | PIC phụ A **duyệt** phiếu mượn (bulk bar ngày 14/12/2026 có nút Duyệt) |
| PP-27 | Tổng quan, ô **Hàng đang quản lý** |

</details>

<details><summary><b>Đã có script, chỉ chạy khi staging có bản mới (món thử rời kho hẳn, không hoàn tác được)</b> (7)</summary>

| Mã | Trường hợp |
|---|---|
| PC-43 | Bàn giao shipper: chụp ảnh lúc đưa hàng → Xác nhận đã bàn giao → Đang giao → Đã giao |
| PC-51 | Đơn vị → chọn 1 đơn vị `TEST` → **Xuất** lý do Tặng / tiêu hao, ghi chú |
| PC-52 | Xuất với lý do bắt buộc ghi chú mà không ghi chú |
| PC-53 | **Tiêu huỷ** 1 đơn vị |
| PC-54 | **Hoàn về kho** một đơn vị đã rời kho do làm nhầm |
| PC-55a | Xuất kho lý do **Thanh lý** |
| PC-55b | **Giao thật** phiếu Trả brand: Bàn giao shipper, chụp ảnh lúc đưa hàng → Xác nhận đã bàn giao → Đang giao → Đã giao |

</details>

<details><summary><b>Đã có script, lần này không chạy tới</b> (37)</summary>

| Mã | Trường hợp |
|---|---|
| AD-14 | Đăng nhập Lucky, dán link `/panel/team` hoặc `/panel/config` |
| AD-20 | Tạo một đơn vị `TEST` có hạn dùng **đã qua** (hôm qua) |
| AD-21 | Tạo một đơn vị `TEST` có ngày mở bao bì và thời hạn sau mở (PAO) |
| AD-26 | Một món được mang ra studio rồi mang về |
| AD-27 | Đăng nhập Lucky và PIC phụ A |
| AD-29 | Tìm ô cấu hình cho mốc **1 năm** (recap 04/12: từ 1 năm tiếp tục cảnh báo cần thanh lý) |
| AD-83 | Trang Tồn kho → Xuất Excel |
| QK-18 | Món đã quá hạn dùng |
| QK-24 | Tab **Chờ duyệt**, bấm **Duyệt** phiếu Lotion Snowy Region |
| QK-25 | Tạo một phiếu `TEST` khác rồi **Từ chối**, nhập lý do |
| QK-27 | Hai người (Quản kho A và Lucky) cùng bấm Duyệt một phiếu gần như cùng lúc |
| QK-28 | Duyệt xong → **Bàn giao** → **Ký nhận** → **Ghi nhận trả** |
| QK-34 | Lucky mang 1 món `TEST` ra studio (cửa sổ khác) |
| QK-34s | Lucky chuyển món đó từ Stu 3 sang Stu 1 (ST-02) |
| QK-40 | Sau QK-34 (mang 1 món ra studio) |
| QK-42 | **Xuất Excel** ở trang Tồn kho |
| QK-49 | Quản kho nhận cảnh báo của **cả 3 kho**; Lucky chỉ nhận của Kho Lucky |
| PC-08 | Tra cứu EPC của đơn vị Kho Mit (`534600000000000000000011`) |
| PC-18 | Đơn vị → **Gắn thẻ** → **Không thẻ**: số lượng 3 |
| PC-23 | Xuất studio → **Mang ra studio**: quét 2 đơn vị `TEST`, chọn Stu 1, đặt hạn |
| PC-26 | **Mang về** 2 đơn vị, chọn Tình trạng sử dụng |
| PC-29 | Để quá hạn mang về |
| PC-30 | **Báo thất lạc** 1 đơn vị ở studio, sau đó **Báo đã tìm thấy** |
| ST-12 | Món đang ở **Stu 3** không mang về kho mà **trả brand luôn**: Vận chuyển → Tạo phiếu, quét món đó, lý do Trả brand |
| PC-32 | Khoản mượn → **Tạo yêu cầu mượn**: chọn người mượn Người mượn B, mục đích, hạn trả, quét 2 đơn vị → Gửi |
| PC-35 | Lucky **tự duyệt** phiếu vừa tạo |
| PC-36 | Duyệt → **Bàn giao** → **Ký nhận** → **Ghi nhận trả** (chọn tình trạng sử dụng) |
| PC-39 | **Từ chối** và **Huỷ** một phiếu |
| PC-41 | **Tạo phiếu vận chuyển** lý do Trả brand: quét đơn vị, chọn hãng, mã vận đơn, người nhận |
| PC-42 | Chưa chụp ảnh / video lúc đưa hàng ở mục Ảnh & video bàn giao shipper, bấm **Xác nhận đã bàn giao** |
| PC-47 | **Huỷ phiếu** đang chuẩn bị |
| PC-64 | Tồn kho → **Xuất Excel** |
| PP-16 | Mang 2 đơn vị ra studio, rồi mang về (chọn tình trạng sử dụng) |
| PP-16s | Giữa phiên chuyển 1 đơn vị từ Stu 3 sang Stu 1, rồi mang về. Chạy đủ bộ **ST-01 → ST-11** trong kịch bản PIC chính bằng tài khoản PIC phụ A |
| PP-17 | Tạo yêu cầu mượn cho người mượn, bàn giao, ghi nhận trả |
| PP-20 | Tạo phiếu vận chuyển trả brand; khi shipper tới, chụp ảnh lúc đưa hàng bằng điện thoại ngay trong mục Ảnh & video bàn giao shipper, xác nhận đã bàn giao |
| PP-26 | Sau mỗi thao tác ở phần 2, 3 |

</details>

<details><summary><b>Đã thử riêng, kết quả ghi ở cột cuối của kịch bản (bộ tự động không chạy lại)</b> (27)</summary>

| Mã | Trường hợp |
|---|---|
| AD-86 | Studio từng có hàng, nay trống: mở nút ba chấm, bấm **Ngừng dùng** |
| AD-88 | Dòng trùng **cả** Item ID lẫn mã canonical |
| AD-89 | Dòng chỉ trùng mã canonical, khác Item ID |
| AD-90 | Dòng chỉ trùng Item ID, khác mã canonical |
| PC-68 | Gắn thẻ có kèm 1 ảnh chụp, cho sản phẩm đã có ảnh |
| PC-69 | Mở Mục đích sử dụng ở form Gắn thẻ, và Lý do ở phiếu vận chuyển |
| TN-01 | Quét 1 thẻ, Gắn thẻ → **Thẻ chung**, nhập 7 hồng và 3 đỏ |
| TN-02 | Bỏ trống sản phẩm, tên phân loại, hạn sử dụng |
| TN-03 | Dùng thẻ đang gắn cho một món lẻ để làm thẻ nhóm |
| TN-04 | **Nhập bổ sung:** quét lại thẻ của nhóm, nhập 4 hồng |
| TN-05 | Như TN-04, xem ô Khu vực |
| TN-06 | App quét thẻ, chụp ảnh, bấm Gửi; web chọn Thẻ chung rồi nhập món |
| TN-07 | Cùng màu, khác hạn: nhập 2 dòng hồng, hạn 12/2027 và 06/2027, rồi lấy 1 hồng ra |
| TN-08 | Đang nhập Thẻ chung, bấm sang Không thẻ rồi quay lại |
| TN-09 | Lấy 2 hồng ra Stu 3, rồi mang về |
| TN-10 | Lấy ra nhiều hơn số đang còn |
| TN-11 | Lấy 2 đỏ ra Stu 2, chuyển 1 đỏ sang Stu 3, mang về cả hai |
| TN-12 | Mang về 1 món, chọn tình trạng Đã dùng |
| TN-13 | Cho mượn món của nhóm: yêu cầu, duyệt, bàn giao, nhận trả |
| TN-14 | Nhóm còn 2 đỏ, 1 đỏ đang giữ cho phiếu mượn. Lấy 2 đỏ ra studio |
| TN-16 | Tạo phiếu vận chuyển từ nhóm, rồi **huỷ phiếu** |
| TN-18 | Trang nhóm → ⋯ → **Xuất kho** 1 món, rồi **Hoàn về kho** |
| TN-19 | Trang nhóm → ⋯ → **Báo thất lạc** 1 đỏ, rồi **Báo đã tìm thấy** |
| TN-20 | Trang nhóm → ⋯ → **Tiêu hủy** 1 đỏ, để trống ghi chú |
| TN-21 | **Gỡ thẻ** khi nhóm còn món |
| TN-24 | **Tra cứu** mã thẻ chung |
| PC-67 | Mang ra studio 2 món, trong đó 1 món **đang giữ cho phiếu mượn đã duyệt** |

</details>
