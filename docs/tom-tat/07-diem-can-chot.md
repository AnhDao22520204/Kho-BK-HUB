# 7. Các điểm còn chờ chốt

[← Về mục lục](../../README.md)

Các câu hỏi dưới đây là một phần của hệ thống hiện tại nhưng **chưa có câu trả lời cuối cùng**. Cần chốt trước khi hoàn thiện các quy trình liên quan.

## 7.1. Về nhập dữ liệu

1. **Khoá dùng để nhận ra sản phẩm trùng khi nhập file:** **đã chốt lại 28/12/2026, phải trùng cả Item ID lẫn mã canonical**, vì một mã canonical có thể có nhiều Item ID. Dòng để trống mã canonical vẫn nhập được (chốt 21/12/2026); Item ID đã có thì cập nhật sản phẩm cũ (chốt 28/12/2026).
2. **Một mẫu sản phẩm tương ứng với Item ID hay Model ID:** đề xuất 1 mẫu = 1 Model ID (mỗi màu, mỗi size là một mẫu), sản phẩm không có biến thể thì dùng Item ID.
3. **Số lô:** có cần quản lý số lô thật không, hay chỉ cần hạn sử dụng?
4. **Hàng cũ trên KiotViet:** có chuyển sang hệ thống mới không? Nếu chuyển thì mỗi món phải được dán tem và nhập như hàng mới.
5. **Dữ liệu shop chưa đầy đủ:** 64 shop chưa có kho; một số tên người viết khác nhau (cùng một tên nhưng viết hoa, viết thường khác nhau); một số người làm ở 2 kho. Cần làm sạch trước khi nhập.

## 7.2. Về xuất kho và live

6. **Trả brand ngay sau Live Mega:** cách làm cụ thể đang chờ Super Admin chốt. Ví dụ: có cho gửi trả thẳng từ studio không, hay phải đưa về kho rồi mới gửi.
7. **Thời điểm trừ tồn:** coi món hàng đã rời kho từ lúc quét xuất, hay từ lúc bàn giao xong?
8. **Duyệt một phần:** nếu yêu cầu xuất 10 món nhưng kho chỉ còn 8, PIC chính có được duyệt 8 không?
9. **Tháo tem khi xuất:** có tháo tem RFID khi hàng rời kho và dán tem mới khi nhập lại không? Nếu tháo tem thì hệ thống mất khả năng theo dõi một món hàng xuyên suốt. Cũng cần chốt cách dán tem để không ảnh hưởng thẩm mỹ sản phẩm khi lên live.

## 7.3. Về event, minigame và cho mượn

10. **Kho của team Event (đã chốt 04/12):** quà minigame **không nhập kho BK**. Câu hỏi ban đầu: team Event có kho riêng trên ứng dụng của mình (một kho hàng tự mua như giấy gói quà, một kho hàng brand mang tới), trong khi quà minigame lại được BK bốc và trừ tồn ở kho BK. Cần chốt ranh giới: hàng nào nằm ở kho BK, hàng nào nằm ở kho team Event.
11. **Tài khoản cho người mượn và người ngoài kho:** team Event và người mượn có cần tài khoản riêng không, hay chỉ dùng link?
12. **Hạn trả và xử lý khi mất / hỏng hàng mượn:** mặc định mượn bao nhiêu ngày, xử lý thế nào khi trả trễ, mất hoặc hỏng.

## 7.4. Về quyền và cấu hình

13. **Phạm vi sửa sản phẩm của PIC phụ:** PIC phụ được sửa những trường nào của sản phẩm.
14. **Quy tắc lưu kho (đã chốt 04/12):** cảnh báo từ 3 tháng (cần xử lý, cam), 9 tháng (cần thanh lý, đỏ), 1 năm (tiếp tục nhắc). PIC chính quyết định trả brand; thanh lý thì PIC phụ cũng làm được (chốt 15/12/2026).
15. **Ngưỡng cận date:** ghi chú gốc có chỗ viết "quá 90 ngày", có chỗ viết "còn 90 ngày trở xuống". Báo cáo này dùng cách hiểu **còn 90 ngày trở xuống thì cảnh báo**; cần xác nhận lại.
16. **Tần suất kiểm kê** và cách xử lý hàng thất lạc.

## 7.5. Phát sinh sau buổi demo 04/12

17. **Trạng thái phiếu vận chuyển:** tài liệu có bước Chờ duyệt, Đã duyệt, Đã đóng gói; hệ thống thử nghiệm BK HUB không có bước duyệt và có thêm trạng thái Thất lạc. Cần chốt dùng bộ trạng thái nào (ISS-18).
18. **Lý do "Chuyển kho":** có trong bộ lọc danh sách vận chuyển của BK HUB nhưng không có ở form tạo phiếu (ISS-19).
19. **Minigame trong mục đích sử dụng:** form nhập kho vẫn cho chọn Minigame, trong khi quà minigame không nhập kho BK (ISS-20).
20. **Tích hợp đơn vị vận chuyển:** hãng nào tích hợp trước, ai giữ API token / Shop ID của từng hãng (ISS-21).
