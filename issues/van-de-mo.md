# Danh sách vấn đề mở (ISS)

[← Về mục lục](../README.md)

Các điểm chưa có câu trả lời cuối cùng. Mỗi điểm cần một người chốt và một hạn chốt. Cột **Người chốt** và **Hạn** để trống là chưa giao; người quản lý dự án điền khi họp.

**Trạng thái:** Mở · Đang bàn · Đã chốt (ghi quyết định vào cột Quyết định và cập nhật tài liệu liên quan).

| Mã | Vấn đề | Ảnh hưởng tới | Đề xuất hiện tại | Người chốt | Hạn | Trạng thái | Quyết định |
|---|---|---|---|---|---|---|---|
| ISS-01 | Khoá nhận ra sản phẩm trùng khi nhập file: Shop ID + Item ID hay mã canonical | BR-09, FR-12, UC-02 | Dùng Shop ID + Item ID (+ Model ID khi có) để ghi đè; mã canonical chỉ để gộp hiển thị | | 28/12/2026 | Đã chốt | Trùng cả Item ID lẫn mã canonical mới là trùng, vì một mã canonical có thể có nhiều Item ID (BR-09, chốt lại 28/12/2026, thay chốt 16/12). Dòng để trống mã vẫn nhập được (chốt lại 21/12/2026); Item ID đã có thì cập nhật sản phẩm cũ (chốt 28/12/2026) |
| ISS-02 | Một mẫu sản phẩm = Item ID hay Model ID | FR-15, UC-02, dữ liệu products | 1 mẫu = 1 Model ID; không có biến thể thì dùng Item ID | | | Mở | |
| ISS-03 | Có quản lý số lô thật không | FR-19, SCR-S03 | Chỉ quản lý hạn sử dụng; số lô là trường tuỳ chọn | | | Mở | |
| ISS-04 | Hàng cũ trên KiotViet có chuyển sang không | UC-03, kế hoạch triển khai | Chuyển dần: mỗi món dán tem và nhập như hàng mới | | | Mở | |
| ISS-05 | Làm sạch dữ liệu shop (64 shop chưa có kho, tên viết khác nhau, người làm 2 kho) | UC-02, BR-01 | Làm sạch file trước lần nhập đầu; dùng lọc "Chưa có PIC chính" để theo dõi | | | Mở | |
| ISS-06 | Trả brand ngay sau Live Mega: gửi thẳng từ studio hay về kho rồi gửi | UC-04, UC-08, FR-34 | Chờ Super Admin chốt. Hệ thống thử nghiệm hiện chặn gửi thẳng từ studio | Super Admin | | Mở | |
| ISS-07 | Thời điểm trừ tồn: lúc quét xuất hay lúc bàn giao xong | FR-24, RPT-01 | Trừ tồn khi quét xuất | | | Mở | |
| ISS-08 | Có duyệt một phần không (xin 10, còn 8) | FR-23, UC-04, UC-05 | Cho PIC chính duyệt số lượng thực có, ghi lý do | | | Mở | |
| ISS-09 | Có tháo tem khi hàng rời kho không; cách dán tem không ảnh hưởng thẩm mỹ khi live | BR-13, BR-22 | Không tháo tem để giữ hành trình; thống nhất vị trí dán | | | Mở | |
| ISS-10 | Ranh giới kho BK và kho team Event (quà minigame, hàng tự mua, hàng brand mang tới) | UC-06, FR-27 | Quà minigame bốc từ kho BK thì trừ tồn kho BK; hàng của team Event không vào hệ thống | | 04/12/2026 | Đã chốt | Quà minigame không nhập kho BK (BR-31) |
| ISS-11 | Người mượn và người ngoài kho có cần tài khoản không | UC-07, FR-28, roles | Chỉ dùng link riêng, không tài khoản | | | Mở | |
| ISS-12 | Hạn mượn mặc định; xử lý trả trễ, mất, hỏng | BR-18, BR-19, FR-32, FR-33 | Hạn mặc định theo cấu hình; mất / hỏng ghi biên bản và báo PIC chính | | | Mở | |
| ISS-13 | PIC phụ được sửa những trường nào của sản phẩm | FR-15, quyền | Chỉ trường mô tả và ảnh; không sửa giá, Shop ID, Item ID | | | Mở | |
| ISS-14 | Số tháng lưu kho tối đa và người quyết định cuối | BR-17, FR-09, UC-09 | 3 tháng, PIC chính quyết | | 04/12/2026 | Đã chốt | Cảnh báo 3 tháng (cam), 9 tháng (đỏ, cần thanh lý), 1 năm (nhắc lại); PIC chính quyết (BR-17) |
| ISS-15 | Ngưỡng cận date: "quá 90 ngày" hay "còn ≤ 90 ngày" | BR-17, NOTI-01 | Còn ≤ 90 ngày thì cảnh báo | | | Mở | |
| ISS-16 | Tần suất kiểm kê và xử lý hàng thất lạc | FR-43, UC-10 | Kiểm kê theo tháng; hàng thất lạc ghi lý do rời kho | | | Mở | |
| ISS-18 | Bộ trạng thái phiếu vận chuyển: tài liệu (Chờ duyệt → Đã duyệt → Đã đóng gói → Đã gửi → …) khác hệ thống thử nghiệm (Đang chuẩn bị → Đã gửi → Đang giao → Đã giao; Thất bại, Hoàn về, Đã huỷ, Thất lạc; không có bước duyệt) | FR-34, SCR-S10, SCR-S14 | Theo hệ thống thử nghiệm; nếu cần duyệt thì thêm bước trước Đang chuẩn bị | | | Mở | |
| ISS-19 | Lý do "Chuyển kho" có trong bộ lọc nhưng không có ở form tạo phiếu vận chuyển | FR-34, SCR-S14 | Thêm "Chuyển kho" vào form, người nhận là kho đích | | | Mở | |
| ISS-20 | Minigame còn trong danh sách mục đích sử dụng khi nhập kho, trong khi quà minigame không nhập kho BK | BR-31, BR-32, FR-19 | Bỏ Minigame khỏi form nhập kho; chỉ giữ ở lý do rời kho | | | Mở | |
| ISS-21 | Tích hợp đơn vị vận chuyển: hãng nào trước, ai cấp API token / Shop ID | FR-34 | GHN (API) và Viettel Post (webhook) trước, theo hệ thống thử nghiệm | | | Mở | |
| ISS-17 | Link mượn hiện không hiển thị sản phẩm ("Chưa có sản phẩm nào cho mượn") trên hệ thống thử nghiệm | FR-29, SCR-K01 | Làm rõ điều kiện để hàng xuất hiện trên link (trạng thái, cờ cho mượn, kho) | | | Mở | |
