# Kịch bản kiểm thử 3 · PIC chính

[← Về bộ kịch bản](README.md)

| | |
|---|---|
| Tài khoản | tài khoản PIC chính (vai trò PIC chính, Kho Lucky) |
| Trang | /staff |
| Trọng tâm | Làm đúng các nghiệp vụ nhập / xuất của kho mình; tồn kho trừ và cộng đúng sau mỗi thao tác; chỉ thấy và chỉ làm được trong Kho Lucky; quản lý PIC phụ của mình |
| Khảo sát | 14/12/2026 (chỉ xem, chưa thao tác) |
| Tài liệu liên quan | FR-17 → FR-37, FR-43, FR-44 · BR-12 → BR-26, BR-29 → BR-32 · ISS-18 → ISS-21 |

## 0. Chuẩn bị

| Bước | Việc cần làm |
|---|---|
| 0.1 | Ghi lại số liệu đầu buổi. Ngày 14/12/2026 Kho Lucky có: Thẻ RFID đã gán **1** (trang Đơn vị của tôi lại ghi **2**) · Sản phẩm **2** · Tồn kho: đang trong kho **1**, đã xuất chưa về **0** · Đơn vị: 2 đơn vị Dove (1 "Đã rời kho · Trả brand", 1 "Chờ xuất kho" trong phiếu PX-0003) |
| 0.2 | Chuẩn bị 3–5 thẻ RFID trắng và máy cầm tay Chainway; 1 sản phẩm `TEST` thuộc shop của Lucky (nhờ Admin hoặc Quản kho tạo, vì PIC chính không có mục Tạo sản phẩm, xem PC-03) |
| 0.3 | Mở thêm cửa sổ ẩn danh đăng nhập Quản kho A để kiểm tra thao tác của Lucky có hiện ngay ở dashboard Quản kho không |
| 0.4 | Sau mỗi phần, mở **Tồn kho** và **Nhật ký ra / vào kho** để kiểm tra số liệu (cột Số liệu trong bảng) |

## 1. Truy cập và phạm vi

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PC-01 | Đúng | Đăng nhập, vào `/staff` | Menu: Tổng quan, Tồn kho, Tra cứu, Sản phẩm, Đơn vị, Xuất studio, Khoản mượn, Vận chuyển, **Nhân viên**, Người mượn, Shop, Thương hiệu. Dashboard chỉ có nhãn LUCKY | |
| PC-02 | Số liệu | Trang Tồn kho → bộ lọc Kho | Chỉ có "Tất cả kho" và "Kho Lucky"; hai lựa chọn ra cùng số liệu | |
| PC-03 | Quyền | Mở `/staff/samples/new` (Tạo sản phẩm) | Ngày 14/12/2026 bị chuyển về Tổng quan: PIC chính không tạo được sản phẩm mới. Đã chốt 16/12: sản phẩm phải có sẵn, PIC nhờ Quản kho tạo trước (BR-16) | |
| PC-04 | Quyền | Mở `/panel/samples` | **Ngày 14/12/2026 vào được và thấy 20 sản phẩm của cả 3 kho** (có sản phẩm Kho Mit, Kho Min). Phải bị chặn hoặc chỉ thấy Kho Lucky. Ghi **Không đạt** nếu vẫn vậy | |
| PC-05 | Quyền | Mở `/panel`, `/panel/config`, `/panel/team` | Không vào được trang cấu hình và nhân sự | |
| PC-06 | Quyền | Mở `/head` | Ngày 14/12/2026 vào được (dashboard chỉ Kho Lucky). Hỏi lại người chốt PIC chính có nên vào giao diện Quản kho không | |
| PC-07 | Quyền | Dán link sản phẩm của Kho Mit (Lotion Snowy Region) `/staff/samples/07cbb33f-…` | Ngày 14/12/2026 xem được chi tiết và có nút **Yêu cầu mượn**. Ghi nhận: xem để xin mượn thì hợp lý, nhưng **không được** sửa, xuất, gắn thẻ đơn vị kho khác | |
| PC-08 | Quyền | Tra cứu EPC của đơn vị Kho Mit (`534600000000000000000011`) | Thấy đơn vị (để biết hàng ở đâu) nhưng các nút Xuất, Tiêu huỷ, Báo thất lạc bị khoá | |

## 2. Nhận hàng và gắn thẻ

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PC-09 | Đúng | Đơn vị → **Gắn thẻ**: chọn sản phẩm `TEST`, quét 3 thẻ, nhập Ngày giờ nhận, Khu vực, Mục đích, Tình trạng nhận, Hạn sử dụng → Thêm đơn vị | Tạo 3 đơn vị, trạng thái Trong kho, Kho Lucky; tồn kho +3; nhật ký "Nhập mới" ghi Lucky | |
| PC-10 | Chặn | Bỏ trống lần lượt: Sản phẩm, Khu vực, Hạn sử dụng | Không lưu được, báo đúng ô thiếu | |
| PC-11 | Chặn | Chọn tình trạng **Hư hỏng** (có dấu bút) mà không ghi chú | Không lưu được | |
| PC-12 | Chặn | Quét một thẻ đã gắn cho đơn vị khác | Bị chặn, báo thẻ đã thuộc sản phẩm nào | |
| PC-13 | Biên | Ngày nhận ở tương lai; hạn sử dụng đã qua; hạn sử dụng trước ngày nhận | Ngày nhận tương lai bị chặn; hạn đã qua thì cảnh báo; ghi nhận cách hệ thống xử lý | |
| PC-14 | Biên | Nhập ngày mở bao bì + thời hạn sau mở 6 tháng | "Hạn sau mở" tự tính đúng; nếu sớm hơn hạn sử dụng thì cảnh báo cận date theo hạn sớm hơn | |
| PC-15 | Đúng | Gõ dở form, đóng tab, mở lại phiên gắn thẻ | Bản nháp tự lưu sau 1,5 giây còn nguyên; chưa đăng ký sản phẩm | |
| PC-16 | Đúng | Quét bằng máy cầm tay → thẻ vào **Đang chờ từ máy quét** → Đăng ký | Mở form gắn thẻ cho đúng thẻ đó; "Không đăng ký" thì thẻ rời danh sách chờ | |
| PC-17 | Biên | Quét liên tục 20–50 thẻ một lần | Không mất thẻ, không trùng thẻ; tốc độ chấp nhận được (ghi số giây) | |
| PC-18 | Đúng | Đơn vị → **Nhập hàng không thẻ**: số lượng 3 | Tạo 3 đơn vị không thẻ; gắn thẻ sau ở từng dòng được | |
| PC-19 | Chặn | Nhập hàng không thẻ với số lượng 0 hoặc âm | Bị chặn | |
| PC-20 | Biên | Hàng **trả brand / event**: nhập tay, không dán tem (BR-16) | Làm được bằng Nhập hàng không thẻ; tồn kho đếm theo số lượng | |
| PC-21 | Biên | Sản phẩm lớn có nhiều món con (BR-29: một thẻ chung, mã con tự sinh) | Web đã hỗ trợ từ 28/12/2026: một thẻ cho nhiều món, đếm đúng số. Trang nhóm phải hiện mã con | |
| PC-22 | Chặn | Mục đích sử dụng chọn **Minigame** | Theo BR-31 quà minigame không nhập kho BK: lẽ ra không có lựa chọn này (ISS-20). Ngày 14/12/2026 có 1 đơn vị Dove mang nhãn Minigame | |

## 3. Xuất studio và mang về

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PC-23 | Đúng | Xuất studio → **Mang ra studio**: quét 2 đơn vị `TEST`, chọn Stu 1, đặt hạn | Đơn vị sang "Tại studio"; tồn kho: Đang trong kho −2, Đã xuất chưa về +2; nhật ký "Đi live studio" | |
| PC-24 | Chặn | Mang ra studio một đơn vị đang mượn / đang trong phiếu vận chuyển / đã rời kho | Bị chặn, báo trạng thái hiện tại | |
| PC-25 | Chặn | Quét EPC không tồn tại hoặc của kho khác | Báo không xác định / không thuộc kho mình | |
| PC-26 | Đúng | **Mang về** 2 đơn vị, chọn Tình trạng sử dụng | Đơn vị về Trong kho; tồn kho cộng lại đủ; nhật ký "Nhập lại kho" | |
| PC-27 | Chặn | Mang về, chọn tình trạng "Đã mở bao bì" (bắt buộc ghi chú) mà không ghi chú | Bị chặn | |
| PC-28 | Biên | Mang về **1 trong 2** đơn vị | Đơn vị còn lại vẫn ở studio; số "chưa về" đúng 1 | |
| PC-29 | Biên | Để quá hạn mang về | Đơn vị sang tab **Quá hạn**; Quản kho thấy ở Cần chú ý | |
| PC-30 | Đúng | **Báo thất lạc** 1 đơn vị ở studio, sau đó **Báo đã tìm thấy** | Thất lạc: trừ khỏi tồn, hiện ở tab Thất lạc; tìm thấy: về lại đúng trạng thái | |
| PC-31 | Biên | Thẻ chung có món con (son gom nhóm): mang về, ghi tình trạng từng món (BR-29) | Web đã hỗ trợ từ 28/12/2026: mang về đủ món, ghi được tình trạng cho món đã chọn | |

### 3b. Luân chuyển giữa các studio

Món đang ở studio này chuyển sang studio khác mà không về kho (FR-26). Trên staging làm bằng nút sửa trên dòng ở Xuất studio → **Vị trí studio**. Mã `ST` dùng chung cho PIC chính và PIC phụ; harness tự chạy ST-02, ST-03, ST-06.

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| ST-01 | Đúng | Mang 2 đơn vị `TEST` ra **Stu 3** | 2 dòng "Đang ở studio", vị trí Stu 3 | |
| ST-02 | Đúng | Chuyển 1 đơn vị sang **Stu 1** (nút sửa → Vị trí studio → Lưu) | Dòng hiện Stu 1; đơn vị còn lại vẫn Stu 3 | |
| ST-03 | Số liệu | Xem Tồn kho sau ST-02 | Đang trong kho và Đã xuất chưa về **không đổi** | |
| ST-04 | Số liệu | Lọc Xuất studio theo Vị trí studio; mở ô chọn vị trí | Chọn studio nào thì chỉ ra món của studio đó, đúng số món | |
| ST-05 | Đúng | Chuyển tiếp Stu 1 → **Stu 2** và đổi hạn mang về | Lưu được cả vị trí và hạn | |
| ST-06 | Số liệu | Lịch sử thẻ của đơn vị đã chuyển | Mỗi dòng ghi đủ từ đâu → đến đâu, kể cả tên kho: **Kho Lucky → Stu 3**, **Stu 3 → Stu 1**, **Stu 2 → Kho Lucky**; có người, giờ; hồ sơ xuất studio giữ đủ các chặng | |
| ST-07 | Chặn | Chuyển studio một đơn vị đã báo thất lạc hoặc đã mang về | Không có nút sửa hoặc bị chặn | |
| ST-08 | Biên | Chuyển sang đúng studio đang đứng (Stu 2 → Stu 2) | Không tạo thêm dòng lịch sử thừa | |
| ST-09 | Biên | Đơn vị đã quá hạn mang về rồi mới chuyển studio | Vẫn ở tab Quá hạn cho tới khi đổi hạn | |
| ST-10 | Quyền | Quản kho A và Lucky cùng xem sau ST-02 | Cả hai thấy vị trí mới ngay (Cần chú ý → Đang ở studio) | |
| ST-11 | Số liệu | Mang về đơn vị đã chuyển | Nhật ký ra / vào kho ghi "Nhập lại kho" **từ studio cuối** (Stu 2 → Kho Lucky); tồn +1 | |
| ST-12 | Biên | Món đang ở **Stu 3** không mang về kho mà **trả brand luôn**: Vận chuyển → Tạo phiếu, quét món đó, lý do Trả brand | Thêm vào phiếu được, không cần nhắc (chốt 15/12/2026); khi giao thật, món đi thẳng từ studio sang "Đã rời kho · Trả brand", không qua kho; lịch sử ghi "Stu 3 → Trả brand" | |
| ST-13 | Biên | Huỷ phiếu ở ST-12 | Món quay về đúng chỗ thật của nó (Stu 3), không tự thành "Trong kho"; Lịch sử thẻ ghi "Bỏ khỏi phiếu → Stu 3", không có dòng "Đã mang về từ studio" khi không ai mang về | |

Kết quả chạy tự động 14/12/2026 15:46 bằng tài khoản PIC phụ A (2 món TEST-AUTO, B đi Stu 3 → Stu 1 → Stu 2 → về kho; A ở Stu 3 rồi đưa thẳng vào phiếu Trả brand):

| Mã | Kết quả | Ghi nhận |
|---|---|---|
| ST-01 → ST-05, ST-07, ST-08, ST-10 | Đạt | Chuyển studio, đổi hạn, ô lọc đếm đúng từng studio, tồn kho không đổi, Quản kho thấy ngay vị trí mới, lưu lại cùng studio không sinh dòng thừa, dòng đã mang về không còn nút sửa |
| ST-06 | **Không đạt, đã sửa một nửa** (bản 15/12/2026) | Đã ghi "Chuyển studio: Stu 3 → Stu 1". Còn thiếu: lúc mang ra chỉ ghi "→ Stu 3" (không ghi từ kho nào), lúc mang về chỉ ghi "→ Kho Lucky" (không ghi từ studio nào) |
| ST-06b | Đạt (chốt 15/12/2026) | Lịch sử thẻ giữ đủ Stu 3, Stu 1, Stu 2. Ghi nhận: mục Xuất studio của món chỉ hiện vị trí cuối (Stu 2) |
| ST-09 | Cần xem | Đặt hạn mang về là hôm qua nhưng món không sang tab Quá hạn; cần thử tay xem form có nhận ngày đã qua không |
| ST-11 | Đạt | Nhật ký ra / vào kho ghi "Nhập lại kho · Stu 2 → Kho Lucky" |
| ST-11b | Cần xem | Nhật ký ra / vào kho không có dòng nào cho các lần chuyển studio |
| ST-12 | Đạt (chốt 15/12/2026: không cần nhắc) | Quét món đang ở Stu 3 vào phiếu Trả brand: thêm được. Riêng Lịch sử thẻ **không đạt** (ST-12d): tự ghi "Đã mang về từ studio → Kho Lucky" dù không ai mang về |
| ST-13 | **Đạt** (29/12/2026) | Huỷ phiếu PX-0081: món vẫn ở Stu 3, trong kho 19 → 19. Trước đó không đạt: Huỷ phiếu (PX-0009, PX-0019): món ở studio bị đếm là trong kho. **Ví dụ:** trong kho 3 món, ở studio 1 món. Cho món ở studio vào phiếu rồi huỷ: đúng ra trong kho vẫn là 3, hệ thống lại đếm thành 4. (Món đang trong kho thì tạo phiếu rồi huỷ vẫn đúng: 4 → 4) (G12) |

## 4. Cho mượn

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PC-32 | Đúng | Khoản mượn → **Tạo yêu cầu mượn**: chọn người mượn Người mượn B, mục đích, hạn trả, quét 2 đơn vị → Gửi | Phiếu "Chờ duyệt"; đơn vị sang "Đã yêu cầu" | |
| PC-33 | Chặn | Gửi khi thiếu người mượn hoặc chưa có đơn vị | Nút gửi bị khoá, báo "Còn thiếu: …" | |
| PC-34 | Biên | Hạn trả ở quá khứ; 201 đơn vị (giới hạn 200) | Bị chặn | |
| PC-35 | Quyền | Lucky **tự duyệt** phiếu vừa tạo | Theo chốt 04/12 "ai cũng duyệt được" thì được. Ghi lại kết quả thật | |
| PC-36 | Đúng | Duyệt → **Bàn giao** → **Ký nhận** → **Ghi nhận trả** (chọn tình trạng sử dụng) | Trạng thái đổi đúng từng bước; tồn kho −2 khi bàn giao, +2 khi trả; có chữ ký | |
| PC-37 | Biên | Bàn giao **không chữ ký** | Ghi nhận có cho không; nếu cho thì lịch sử ghi "Bàn giao không chữ ký (tên người)" | |
| PC-38 | Biên | Người mượn trả thiếu 1 món | Món còn lại vẫn "Đang mượn"; qua hạn thì vào tab Quá hạn | |
| PC-39 | Đúng | **Từ chối** và **Huỷ** một phiếu | Đơn vị được trả về Trong kho, không bị kẹt ở "Đã yêu cầu" | |
| PC-40 | Đúng | Người mượn: thêm, sửa số điện thoại | Mỗi người một số điện thoại; thêm trùng số thì bị chặn | |

## 5. Vận chuyển

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PC-41 | Đúng | **Tạo phiếu vận chuyển** lý do Trả brand: quét đơn vị, chọn hãng, mã vận đơn, người nhận | Phiếu "Đang chuẩn bị"; đơn vị "Chờ xuất kho" | |
| PC-42 | Chặn | Chưa chụp ảnh / video lúc đưa hàng ở mục Ảnh & video bàn giao shipper, bấm **Xác nhận đã bàn giao** | Nút bị khoá (BR-23) | |
| PC-43 | Đúng | Bàn giao shipper: chụp ảnh lúc đưa hàng → Xác nhận đã bàn giao → Đang giao → Đã giao | Đơn vị "Đã rời kho · Trả brand"; tồn kho −1; nhật ký "Gửi vận chuyển" | |
| PC-44 | Biên | Ảnh > 5 MB, video > 100 MB, tệp thứ 21 | Bị chặn, báo rõ giới hạn | |
| PC-45 | Chặn | Thêm đơn vị đang ở phiếu vận chuyển khác (PX-0003 đang giữ 1 đơn vị Dove) | Bị chặn | |
| PC-46 | Chặn | Chọn Grab Express / Lalamove mà không có tọa độ điểm giao | Không tạo được phiếu | |
| PC-47 | Đúng | **Huỷ phiếu** đang chuẩn bị | Đơn vị về Trong kho | |
| PC-48 | Biên | Phiếu PX-0003 do PIC phụ A tạo, Đang chuẩn bị từ 01/12 | Lucky (PIC chính của PIC phụ A) thấy và xử lý tiếp được | |
| PC-49 | Chặn | Tạo phiếu lý do **Chuyển kho** | Ngày 14/12/2026 chưa có ở form (ISS-19) | |
| PC-50 | Biên | Trạng thái Thất bại → Giao lại / Hoàn về; Thất lạc | Đơn vị về đúng trạng thái (hoàn về thì về kho, tồn +1) | |

## 6. Rời kho hẳn

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PC-51 | Đúng | Đơn vị → chọn 1 đơn vị `TEST` → **Xuất** lý do Tặng / tiêu hao, ghi chú | Đơn vị "Đã rời kho"; tồn −1 | **Đạt** (14/12, harness RK-01). Nhưng lịch sử thẻ ghi "Đã tặng / tiêu hao **(giao qua vận chuyển)**" dù món xuất thẳng tại kho (RK-01b, G13) |
| PC-52 | Chặn | Xuất với lý do bắt buộc ghi chú mà không ghi chú | Bị chặn | **Đạt một phần** (RK-02): chỉ "Xuất kho (lý do khác)" bắt buộc ghi chú. Tặng / tiêu hao, Thanh lý, Trả brand xuất được khi để trống ghi chú: cần nhóm chốt **21/12:** web đã bỏ "Xuất kho (lý do khác)", nên không còn lý do nào bắt ghi chú |
| PC-53 | Đúng | **Tiêu huỷ** 1 đơn vị | Tồn −1; Đối soát tồn có cột Tiêu huỷ +1 | **Đạt** (RK-03a/c): tồn −1; lịch sử thẻ "Đã tiêu hủy", nhật ký ra / vào kho "Tiêu hủy −1". PIC phụ cũng tiêu hủy được, đúng như chốt 15/12/2026 (RK-03b) **21/12:** chốt lại, để trống lý do vẫn tiêu hủy được |
| PC-54 | Biên | **Trả về kho** một đơn vị đã rời kho do làm nhầm | Ghi nhận có hoàn tác được không và nhật ký ghi thế nào | **Đạt** (RK-04, bản 15/12/2026): menu Thao tác của món đã rời kho có **Hoàn về kho**, tồn +1, lịch sử ghi người hoàn (G15) |
| PC-55 | Đúng | Thao tác hàng loạt trên nhiều đơn vị khác trạng thái | Chỉ xử lý đơn vị hợp lệ, báo đơn vị bị bỏ qua | Chưa test: món đã rời kho không có ô chọn nên không trộn được |
| PC-55a | Đúng | Xuất kho lý do **Thanh lý** | Món rời kho, tồn −1, lịch sử ghi "Thanh lý" | **Đạt một phần** (RK-06): rời kho, tồn −1, nhưng lịch sử thẻ chỉ ghi "Đã xuất kho (khác)" (RK-06b, G13) |
| PC-55b | Đúng | **Giao thật** phiếu Trả brand: Bàn giao shipper, chụp ảnh lúc đưa hàng → Xác nhận đã bàn giao → Đang giao → Đã giao | Món "Đã rời kho · Trả brand"; tồn −1; nhật ký "Gửi vận chuyển −1"; lịch sử phiếu ghi từng bước | **Đạt** (RK-05b → e, PX-0014). Bấm Giao khi chưa có **mã vận đơn** thì bị chặn, nhưng chỉ báo sau khi bấm, và phiếu đi "Tài xế riêng" vẫn bị đòi mã vận đơn (RK-05f, G16) |

## 6b. Cảnh báo: cận date, ngày mở bao bì, thời hạn sau mở, lưu kho lâu

Harness (`warnings_flow.py`) dùng Admin sửa ngày trên một món TEST-AUTO cho rơi vào từng mốc, rồi xem trang **Cần chú ý** của Quản kho A và PIC phụ A. Cuối bộ trả món về như cũ. Không đổi cấu hình mốc của hệ thống (cận date 90 ngày, lưu kho cam 90, đỏ 270).

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả (14/12/2026) |
|---|---|---|---|---|
| CB-01 | Đúng | HSD còn 20 ngày | Hiện ở Sắp hết hạn, ghi "Còn 20 ngày" | **Đạt** |
| CB-02 | Quyền | Cùng món, xem bằng PIC phụ A | PIC phụ A thấy (món Kho Lucky) | **Đạt** |
| CB-03 | Biên | HSD đã qua 1 ngày | Vẫn hiện, ghi "Hết hạn 1 ngày trước" | **Đạt** |
| CB-04 | Đúng | Ngày mở 30 ngày trước + PAO 2 tháng | Hiện mốc "Sau mở" = ngày mở + 2 tháng; nhãn "Đã mở bao bì" | **Đạt** ("Sau mở: 14 thg 1, 2027") |
| CB-05 | Đúng | Ngày mở 30 ngày trước + PAO 12 tháng, HSD còn xa | Không cảnh báo | **Đạt** |
| CB-06 | Biên | Ngày mở 30 ngày trước + PAO 15 ngày (đã quá hạn sau mở) | Cảnh báo, ghi đã hết hạn sau mở dù HSD còn xa | **Đạt** ("Sau mở 29/11 · Hết…") |
| CB-07 | Chặn | Ngày mở bao bì ở tương lai | Không lưu được, có báo lỗi | **Đạt** (không lưu), nhưng **không có thông báo** nào cho người nhập |
| CB-08 | Biên | Có PAO nhưng không có ngày mở | Không tính cảnh báo sau mở | **Đạt** |
| CB-09 | Đúng | Ngày nhận lùi ~100 ngày (qua mốc cam 90) | Hiện ở Lưu kho lâu, màu cam | **Cần xem**: không hiện. Lưu kho lâu tính theo cột "Lên kệ từ" (lần cuối món về kệ), không theo Ngày nhận. Món nhận 3 tháng trước nhưng vừa đi live về sẽ không bị cảnh báo (G17) |
| CB-10 | Số liệu | Lọc "Không di chuyển 30 ngày" | Chỉ ra món đã nằm kệ ≥ 30 ngày, cột "Đã lưu" đúng | **Đạt** (3 món, đã lưu 60 ngày) |
| CB-11 | Biên | Mốc nhắc riêng hàng lưu trên 1 năm (recap 04/12) | Có mốc 1 năm | **Cần xem**: chỉ có cam, đỏ; chưa có mốc 1 năm (G11) |
| CB-12 | Quyền | PIC phụ A xem Lưu kho lâu | Chỉ hàng Kho Lucky | **Đạt** |
| CB-13 | Đúng | Xoá Ngày mở bao bì (nút "Xoá ngày") rồi Lưu | Ngày mở bị xoá | **Đạt** (bản 15/12/2026): xoá rồi lưu, mở lại thấy ô trống (G18) |

## 7. Tồn kho, cảnh báo, nhân viên

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PC-56 | Số liệu | So **Tổng quan › ô Hàng đang quản lý** (tên cũ: Thẻ RFID đã gán) với số dòng chưa rời kho / chưa tiêu hủy ở **Đơn vị của tôi** | Bằng nhau. Không so với dòng "… thẻ đã gán" dưới tiêu đề: dòng đó chỉ đếm món có thẻ thật và tính cả món đã rời kho | 15/12: **Đạt** (5 = 5). Góp ý G22: 4 trong 5 món không có thẻ RFID, tên ô dễ hiểu nhầm |
| PC-57 | Đúng | Mở trang Tồn kho, xem dải "Trong 30 ngày qua" | **Không còn** dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" (chốt bỏ 15/12/2026, vì "chưa về" ở đó tính cả món đã xuất hẳn, dễ hiểu nhầm) | |
| PC-58 | Số liệu | Đối soát tồn: Tồn đầu + Nhập mới + Nhập lại − Xuất − Tiêu huỷ = Tồn cuối (ngày 14/12/2026: 0 + 2 + 4 − 5 = 1) | Đúng sau mỗi thao tác ở các phần trên | |
| PC-59 | Đúng | Cần chú ý → Sắp hết hạn / Lưu kho lâu | Chỉ món của Kho Lucky; món Lotion Kho Mit **không** hiện | |
| PC-60 | Đúng | Thông báo (21 mới) | Chỉ có thông báo liên quan Kho Lucky; bấm vào mở đúng trang | |
| PC-61 | Đúng | **Nhân viên của tôi**: thấy PIC phụ A | Thêm / Gỡ nhân viên; mỗi người chỉ có một quản lý | |
| PC-62 | Chặn | Thêm một nhân viên đang có quản lý khác | Bị chặn | |
| PC-63 | Quyền | Gỡ PIC phụ A khỏi danh sách, đăng nhập PIC phụ A | PIC phụ A không còn thấy hàng của shop Lucky phụ trách. **Thêm lại ngay** sau khi test | |
| PC-64 | Đúng | Tồn kho → **Xuất Excel** | Chỉ có dữ liệu Kho Lucky | |

## 7b. Chạy tự động trên staging (`more_flows.py`)

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả (14/12/2026, tự động) |
|---|---|---|---|---|
| MF-07 | Đúng | PIC phụ A **báo thất lạc** 1 món TEST-AUTO | Món "Thất lạc"; trong kho −1; ô Thất lạc +1; lịch sử có dòng | **Đạt** (4 → 3; Thất lạc 0 → 1; "Đã báo thất lạc") |
| MF-09 | Đúng | **Báo đã tìm thấy** món đó | Về Trong kho; tồn +1; lịch sử "tìm thấy" | **Đạt** (3 → 4; "Đã tìm thấy → Kho Lucky") |
| MF-10 | Đúng | Lucky mang 1 món ra studio | Trong kho −1, đã xuất chưa về +1 | **Đạt** |
| MF-11 | Đúng | Lucky mang về | Số trở lại như trước | **Đạt** |
| MF-12a → c | Đúng | Lucky tạo yêu cầu mượn → tự duyệt → bàn giao | Phiếu đi đúng trạng thái | **Đạt** |
| MF-12d | Đúng | Bàn giao: ô "Chọn đơn vị" chỉ có thẻ của đúng sản phẩm trong yêu cầu, đang trong kho | Đúng thiết kế: yêu cầu theo sản phẩm, bàn giao mới chọn thẻ | Cho chọn 3 thẻ của cùng sản phẩm TEST-AUTO: **đúng thiết kế**. Góp ý: chọn sẵn thẻ đã quét lúc yêu cầu (G3) |
| MF-13 | Đúng | Lucky nhận trả | Đã trả, tồn +1 | **Đạt** |
| MF-14 | Quyền | Lucky **Xuất Excel** ở Tồn kho | Chỉ có Kho Lucky | **Đạt** (72 dòng, chỉ Kho Lucky). File là nhật ký ra / vào kho (G20) |
| — | — | Gắn thẻ RFID bằng cách gõ mã EPC | — | **Không tự động được**: form gắn thẻ chỉ nhận thẻ do máy quét CHAINWAY gửi lên, không có ô gõ EPC. Cần người làm với máy quét |

## 8. Lỗi và điểm lệch đã thấy khi khảo sát (14/12/2026)

| Mã TC | Nội dung | Liên quan |
|---|---|---|
| PC-04 | PIC chính mở `/panel/samples` thấy sản phẩm cả 3 kho | FR-02, BR-02 |
| PC-06 | PIC chính mở được `/head` | FR-02 |
| PC-03 | PIC chính không có Tạo sản phẩm | FR-17, FR-18 |
| PC-56 | Dashboard 1 thẻ, trang Đơn vị 2 thẻ: **không phải lỗi số liệu**, hai số đếm khác nghĩa (xem G22) | FR-41 |
| PC-57 | "Đã xuất chưa về 0" nhưng "1 chưa về" trong lượt xuất: **đã chốt bỏ dòng này** (15/12/2026, G23) | FR-44 |
| PC-22 | Còn nhãn Minigame trên đơn vị | BR-31, ISS-20 |
