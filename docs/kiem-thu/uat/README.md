# UAT · Nghiệm thu người dùng hệ thống BK HUB

[← Về bộ kịch bản kiểm thử](../README.md)

UAT (User Acceptance Testing, nghiệm thu người dùng) là bước **người làm kho thật** dùng thử hệ thống theo đúng một ngày làm việc, rồi ký xác nhận "dùng được" hoặc "chưa dùng được". Phần này khác với [kịch bản kiểm thử](../README.md):

| | Kịch bản kiểm thử (AD, QK, PC, PP) | UAT (UAT-…) |
|---|---|---|
| Hỏi gì | Từng nút, từng ô có chạy đúng không | Cả một việc từ đầu đến cuối có làm xong được không |
| Ai làm | Người test (hoặc harness tự động) | Người dùng thật của từng vai: Admin, Quản kho A, Lucky, PIC phụ A |
| Một dòng là | Một thao tác nhỏ | Một nghiệp vụ trọn vẹn (nhiều bước, nhiều người) |
| Kết quả | Đạt / Không đạt | Chấp nhận / Chấp nhận có điều kiện / Không chấp nhận, có chữ ký |

Môi trường: staging (link staging nội bộ). Mật khẩu không ghi trong tài liệu.

## 1. Bộ UAT theo tài khoản

| # | Tài khoản | Vai | Trang | Số kịch bản | Trọng tâm |
|---|---|---|---|---|---|
| 1 | [Admin](01-admin.md) | Admin | `/panel` | 7 | Dựng hệ thống trước khi dùng: kho, người, danh mục, cấu hình, nhập file; truy vết |
| 2 | [Quản kho](02-quan-kho.md) | Quản kho (Quản kho A) | `/head` | 7 | Nhìn toàn cảnh 3 kho, duyệt, xử lý cảnh báo, báo cáo cuối kỳ |
| 3 | [PIC chính](03-pic-chinh.md) | PIC chính (Lucky) | `/staff` | 10 | Trọn vòng đời một món hàng ở Kho Lucky: nhận, live, luân chuyển studio, mượn, gửi đi, rời kho |
| 4 | [PIC phụ](04-pic-phu.md) | PIC phụ | `/staff` | 7 | Việc tay chân hằng ngày nhanh, đúng, và không làm được việc ngoài quyền |

Kết quả tự động trên staging: [ket-qua/moi-nhat.md](../ket-qua/moi-nhat.md). Kịch bản UAT nào có bước harness đã tự chạy thì ghi mã ở cột "Tự động".

## 2. Lịch sử: lưu ở đâu, hiển thị ở đâu

Mỗi kịch bản UAT có cột **Lịch sử phải thấy**: sau khi làm xong, người nghiệm thu mở đúng các chỗ dưới đây để kiểm tra hệ thống đã ghi lại đủ, đúng người, đúng giờ. Bản đồ này viết theo những gì thấy thật trên staging ngày 14/12/2026.

```mermaid
flowchart LR
    A[Một thao tác<br/>vd: mang ra studio] --> B[(Lịch sử thẻ<br/>của đơn vị)]
    A --> C[(Nhật ký ra / vào kho<br/>trang Tồn kho)]
    A --> D[(Nhật ký thao tác<br/>/panel/audit)]
    A --> E[(Hồ sơ nghiệp vụ<br/>phiếu mượn, xuất studio,<br/>phiếu vận chuyển)]
    F[Sửa thông tin đơn vị] --> G[(Lịch sử chỉnh sửa<br/>của đơn vị)]
    F --> D
```

| # | Nơi lưu | Mở ở đâu | Ghi gì | Ai xem được | Ghi chú khi khảo sát |
|---|---|---|---|---|---|
| H1 | **Lịch sử thẻ** của từng đơn vị | Tra cứu EPC (`/panel/tags/search`) → **Xem đơn vị** → mục "LỊCH SỬ THẺ" | Mỗi lần món hàng đổi chỗ: Đã thêm đơn vị, Đã đưa lên studio → Stu N, Đã mang về từ studio → kho, Đã cho mượn → người mượn, Người mượn đã trả → kho, Đưa vào / Bỏ khỏi phiếu vận chuyển. Kèm người làm và giờ | Admin, Quản kho, PIC (kho mình) | Đủ các bước. Luân chuyển studio chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới, không ghi "từ Stu 3". 10 dòng một trang, không lọc được theo loại |
| H2 | **Lịch sử chỉnh sửa** của đơn vị | Cùng trang đơn vị, mục "Lịch sử chỉnh sửa" | Trường nào đổi, giá trị cũ → mới, ai sửa, lúc nào | Như H1 | Đạt: sửa Mã vận đơn hiện "– → TEST-AUTO-…", người Admin, giờ |
| H3 | **Nhật ký ra / vào kho** | Trang **Tồn kho** (`/staff/stock`, `/head/stock`) → "Nhật ký ra / vào kho" | Mỗi lần tồn kho đổi: nghiệp vụ (Nhập mới, Nhập lại kho, Đi live studio, Cho mượn, Gửi vận chuyển, Tiêu hủy, Thất lạc…), từ → đến, +/−, tồn trước → sau, người làm. Lọc theo nghiệp vụ | Theo phạm vi kho | Đạt cho nhập, studio, mượn. Luân chuyển giữa 2 studio không có dòng nào (đúng vì tồn không đổi, nhưng mất dấu "đã chuyển") |
| H4 | **Nhật ký thao tác** | `/panel/audit` (Admin; Quản kho qua menu `/panel` rút gọn) | Mọi lệnh gửi lên máy chủ: giờ, người + địa chỉ IP, đối tượng · hành động (vd `loans · approve`), mã bản ghi, lệnh `POST/PATCH …`. Lọc theo người, đối tượng, ngày | Admin, Quản kho | Có đủ dòng, nhưng **không ghi giá trị cũ → mới** (FR-40) và ghi cả thao tác chỉ đọc (`samples · lookup`) nên rất nhiễu; người không biết kỹ thuật khó đọc |
| H5 | **Hồ sơ phiếu mượn** | Khoản mượn → mở phiếu → mục "Lịch sử" và "Thông tin khoản mượn" | Yêu cầu mượn, Đã duyệt, Đã giao (kèm mã đơn vị), Đã trả; ai làm từng bước; SĐT lúc mượn; ảnh và biên bản lúc giao / lúc trả | Theo phạm vi kho | Đạt. Bàn giao không ảnh, không biên bản vẫn qua được |
| H6 | **Hồ sơ xuất studio** | Xuất studio → dòng của đơn vị; trên trang đơn vị: mục "Xuất studio (n)" | Vị trí, ra lúc, về lúc, người mang, hạn, ghi chú | Theo phạm vi kho | Khi luân chuyển, vị trí trên hồ sơ bị **ghi đè** (Stu 3 → Stu 1), không giữ lại chặng cũ |
| H7 | **Hồ sơ phiếu vận chuyển** | Vận chuyển → mở phiếu → "Lịch sử thao tác"; trên trang đơn vị: "Vận chuyển (n)" | Tạo phiếu, thêm ảnh, thêm đơn vị, giao, đang giao, đã giao / huỷ; người làm | Theo phạm vi kho | Đạt (phiếu PX-0006, PX-0007 đã huỷ vẫn còn trong lịch sử) |
| H8 | **Lượt quét máy cầm tay** | `/panel/scans` | Mỗi lần máy quét đọc thẻ | Admin | Tài khoản PIC phụ cũng mở được trang này: cần xác nhận có đúng không |
| H9 | **Thông báo** | Biểu tượng chuông | Cận date, lưu kho lâu, quá hạn mượn / studio, yêu cầu mượn mới | Theo người nhận | Chưa kiểm được tự động (cần chờ đến 8 giờ sáng) |

**Một thao tác phải để lại dấu ở đâu** (dùng để tích ở cột "Lịch sử phải thấy"):

| Thao tác | H1 Lịch sử thẻ | H3 Ra / vào kho | H4 Nhật ký thao tác | Hồ sơ nghiệp vụ |
|---|---|---|---|---|
| Nhập hàng (có thẻ / không thẻ) | Đã thêm đơn vị | Nhập mới +1 | `units · create` | — |
| Nhập Thẻ chung N món | Dòng thêm món trên lịch sử của nhóm | Nhập mới, tổng +N | có | — |
| Mang ra studio | Đã đưa lên studio → Stu N | Đi live studio −1 | `studio-checkouts · checkout` | H6 |
| Luân chuyển sang studio khác | **Phải có**: từ Stu A → Stu B | Không đổi tồn, nên có dòng "Luân chuyển" số lượng 0 | `studio-checkouts · update` | H6 giữ cả 2 chặng |
| Mang về từ studio | Đã mang về từ studio → kho | Nhập lại kho +1 | `studio-checkouts · return` | H6 |
| Cho mượn (yêu cầu → duyệt → giao → trả) | Đã cho mượn → …; Người mượn đã trả | Cho mượn −1; Nhập lại kho +1 | `loans · …` từng bước | H5 |
| Trả brand thẳng từ studio | Stu N → phiếu vận chuyển (không qua kho) | Không có "Nhập lại kho"; khi giao: Gửi vận chuyển −1 từ studio | `shipments · …` | H6 đóng, H7 |
| Tạo / huỷ phiếu vận chuyển | Đưa vào / Bỏ khỏi phiếu | Chỉ khi giao thật: Gửi vận chuyển −1 | `shipments · …` | H7 |
| Sửa thông tin đơn vị | — | — | `units · update` | H2 |
| Báo thất lạc / tìm thấy | Thất lạc / Đã tìm thấy | Thất lạc −1 / +1 | có | H6 |

## 3. Điều kiện bắt đầu và kết thúc UAT

**Bắt đầu khi:**
- Staging đã có bản build cần nghiệm thu, harness tự động chạy xong và không còn lỗi mức Cao chưa có hướng xử lý ([ket-qua/moi-nhat.md](../ket-qua/moi-nhat.md)).
- Đủ 4 tài khoản, mỗi người dùng thật đăng nhập được.
- Có dữ liệu thử: ít nhất 1 sản phẩm `TEST`, 1 người mượn `TEST`, 3 vị trí studio (Stu 1, 2, 3).
- Các vấn đề mở liên quan (ISS-18 → ISS-21) đã có câu trả lời hoặc được ghi là "ngoài phạm vi lần này".

**Kết thúc khi:**
- Mọi kịch bản UAT có kết quả. Kịch bản mức **Bắt buộc** phải "Chấp nhận" hoặc "Chấp nhận có điều kiện" có hạn sửa.
- Mọi lỗi tìm được đã ghi vào bảng lỗi (mục 5) kèm mức độ.
- Đại diện mỗi vai ký mục 6.

## 4. Cách ghi kết quả

| Kết quả | Khi nào |
|---|---|
| **Chấp nhận** | Làm xong việc, đúng số liệu, lịch sử đủ |
| **Chấp nhận có điều kiện** | Làm xong được nhưng còn điểm cần sửa không chặn việc (ghi rõ điều kiện và hạn) |
| **Không chấp nhận** | Không làm xong việc, sai số liệu, hoặc mất lịch sử |
| **Chưa làm** | Thiếu điều kiện (ghi lý do) |

Mức ưu tiên của kịch bản: **Bắt buộc** (không có thì không vận hành được) · **Nên có** (vận hành được nhưng vất vả) · **Tuỳ chọn**.

## 5. Bảng lỗi và góp ý ghi nhận khi khảo sát (14/12/2026)

Chi tiết từng điểm ở mục "Góp ý" cuối mỗi file UAT. Tổng hợp:

| # | Mức | Nội dung | Kịch bản |
|---|---|---|---|
| G1 | Cao | PIC chính, PIC phụ mở `/panel/samples` thấy sản phẩm của Kho Min, Kho Mit | UAT-PC-01, UAT-PP-05 |
| G2 | Cao | Số liệu lệch: Tổng quan › khung Thẻ theo trạng thái › "Trong kho 8" khác Tổng quan › ô Tồn kho "7 thẻ đang có trong kho" và trang Tồn kho › "Đang trong kho 7" (**đã sửa ở bản 17:15 14/12**) | UAT-QK-01 |
| G3 | Góp ý | Yêu cầu mượn theo **sản phẩm**, lúc bàn giao mới chọn thẻ nào của sản phẩm đó: **đúng thiết kế** (ô "Chọn đơn vị" chỉ có thẻ cùng sản phẩm đang trong kho). Góp ý: nếu lúc tạo yêu cầu đã quét một thẻ cụ thể thì nên **chọn sẵn** thẻ đó, vì dễ chọn dòng đầu (14/12: yêu cầu quét …019 / …013, đều giao …012; lịch sử cho mượn vì thế nằm ở …012) | UAT-PC-05 |
| G4 | Trung bình | Luân chuyển studio không để lại dấu "từ Stu A → Stu B": lịch sử thẻ ghi như một lần đưa lên mới, hồ sơ xuất studio bị ghi đè vị trí, nhật ký ra / vào kho không có dòng | UAT-PC-03 |
| G12 | Cao | **Đã sửa, thử lại đạt 29/12/2026.** **Món đang ở studio, cho vào phiếu vận chuyển rồi huỷ phiếu thì bị đếm là trong kho.** **Ví dụ:** trong kho 3 món, ở studio 1 món. Cho món ở studio vào phiếu rồi huỷ: đúng ra trong kho vẫn là 3, hệ thống lại đếm thành 4. (Món đang trong kho thì tạo phiếu rồi huỷ vẫn đúng: 4 → 4). **Cần sửa:** huỷ phiếu thì món vẫn ở đúng studio cũ; Lịch sử thẻ không tự ghi "Đã mang về từ studio". Không cần nhắc lúc quét (chốt 15/12/2026) | UAT-PC-03 |
| G5 | Nhẹ | Trang Nhật ký thao tác chung không ghi giá trị cũ → mới (từng món đã có ở Lịch sử chỉnh sửa, chốt 15/12/2026 là đạt), ghi cả lượt tra cứu, hiển thị dạng lệnh kỹ thuật | UAT-AD-07 |
| G6 | Trung bình | Phân quyền rộng hơn thiết kế: Lucky vào `/head`; PIC phụ A gõ thẳng link `/staff/mine/staff` thì mở được "Nhân viên của tôi" (chốt 15/12/2026: chấp nhận, vì menu không có), mở được `/panel/scans`; Quản kho A vào được `/panel/import` | UAT-AD-02, UAT-PP-05 |
| G7 | Trung bình | Bàn giao không chữ ký, không ảnh, không biên bản vẫn qua được | UAT-PC-05 |
| G8 | Thấp | Hạn trả hiển thị "00:00 21 thg 12": dễ hiểu nhầm là hết hạn từ đầu ngày 21 | UAT-PC-05 |
| G9 | Thấp | SĐT lúc mượn hiển thị "84900000009" thay vì "0900 000 009" | UAT-PC-05 |
| G10 | Thấp | Lịch sử thẻ 10 dòng một trang, không lọc theo loại việc; món đi lại nhiều lần khó đọc | UAT-QK-06 |
| G13 | Trung bình | Lịch sử thẻ ghi sai cách rời kho: xuất thẳng tại kho lý do Tặng / tiêu hao lại ghi "(giao qua vận chuyển)"; Thanh lý chỉ ghi "Đã xuất kho (khác)" | UAT-PC-07 |
| G14 | Đã chốt | PIC phụ tiêu hủy, thanh lý được hàng: **chấp nhận** (chốt 15/12/2026), không phải lỗi | UAT-PP-05, UAT-PC-07 |
| G15 | Cao | **Xuất nhầm thì không đưa về kho được**: món "Đã rời kho" không có ô chọn, không có "Trả về kho", trong khi màn xuất ghi "Không thể hoàn tác" (**đã sửa ở bản 15/12/2026**: có Hoàn về kho) | UAT-PC-07 |
| G16 | Trung bình | Giao phiếu vận chuyển đòi **mã vận đơn**, kể cả "Tài xế riêng"; nút Giao không báo trước, chỉ hiện lỗi sau khi bấm | UAT-PC-06 |
| G17 | Trung bình | **Lưu kho lâu đếm theo lần cuối món về kệ**, không theo Ngày nhận: hàng nhận 3 tháng nhưng mới đi live về không bị cảnh báo. Cần nhóm chốt cách tính | UAT-QK-04 |
| G18 | Trung bình | **Không xoá được Ngày mở bao bì**: bấm "Xoá ngày" rồi Lưu, ngày cũ vẫn còn (**đã sửa ở bản 15/12/2026**). Ngày mở ở tương lai bị chặn nhưng không có thông báo | UAT-PC-07 |
| G19 | Thấp | Hộp thoại Từ chối phiếu mượn ghi mã UUID ("5dd192a3-…") thay vì tên sản phẩm / mã phiếu | UAT-QK-02 |
| G20 | Thấp | Nút "Xuất Excel" ở trang Tồn kho xuất **nhật ký ra / vào kho**, không phải danh sách tồn hiện tại; cần ghi rõ tên nút hoặc thêm bản xuất danh sách tồn | UAT-QK-06, UAT-PC-08 |
| G21 | Thấp | Thông báo lỗi lẫn tiếng Anh và mã kỹ thuật (ví dụ "SAMPLE_LABEL_NAME_TAKEN") | UAT-AD-04 |
| G22 | Góp ý | Ô **"Thẻ RFID đã gán"** ở Tổng quan đếm món chưa rời kho, gồm cả hàng không thẻ; dòng "… thẻ đã gán" ở Đơn vị chỉ đếm món có thẻ thật, gồm cả món đã rời kho. Cùng chữ nhưng khác nghĩa (15/12: 5 và 2). Nên đổi tên ô, ví dụ "Món đang quản lý". **Đã chốt 29/12:** đổi thành "Hàng đang quản lý", chia 3 kiểu gắn thẻ (việc 82) | UAT-PC-08 |
| G23 | Chốt bỏ | Trang Tồn kho: bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" (chốt 15/12/2026). "Chưa về" ở dòng này tính cả món đã xuất hẳn nên lệch với ô "Đã xuất, chưa về". PC-57 / PP-24b kiểm dòng này đã gỡ trên staging chưa | UAT-PC-08 |
| G11 | — | Còn các điểm mở: Minigame vẫn có trong mục đích sử dụng (ISS-20), chưa có lý do "Chuyển kho" (ISS-19), chưa có mốc cảnh báo 1 năm | UAT-AD-04 |

## 6. Ký nghiệm thu

| Vai | Người đại diện | Kết luận | Điều kiện kèm theo | Ngày | Ký |
|---|---|---|---|---|---|
| Admin | | | | | |
| Quản kho | Quản kho A | | | | |
| PIC chính | Lucky | | | | |
| PIC phụ | PIC phụ A | | | | |
| Đội phát triển | | | | | |
