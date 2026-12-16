# 6. Trạng thái, cảnh báo và lịch sử

[← Về mục lục](../../README.md)

## 6.1. Trạng thái của một món hàng

Trạng thái của món hàng do **hệ thống tự cập nhật** theo các lần quét và thao tác, người dùng không chọn tay.

| Trạng thái | Khi nào |
|---|---|
| **Chưa gán** | Tem đã được quét nhưng chưa gắn vào sản phẩm nào |
| **Trong kho** | Đã gán thẻ và xác nhận nhập kho, hoặc đã được quét nhận lại về kho |
| **Chờ xuất kho** | Đã có yêu cầu xuất được duyệt, đang chờ soạn và quét |
| **Tại studio / Đang live** | Đã quét xuất ra studio cho Live Mega hoặc Live Daily |
| **Đang cho mượn** | Đã bàn giao cho KOL |
| **Quá hạn trả** | Đang cho mượn nhưng đã qua ngày trả |
| **Đang vận chuyển** | Đã có phiếu gửi đi (trả brand, event) và đang trên đường |
| **Đã trả brand** | Đã gửi trả brand, ra khỏi kho |
| **Đã thanh lý / Đã xuất event** | Ra khỏi kho vì thanh lý hoặc đã gửi cho event / minigame |
| **Thất lạc** | Không tìm thấy sau khi kiểm tra |

Một món hàng **chỉ được nhập kho một lần**. Mỗi lần trạng thái thay đổi đều được ghi thành một dòng trong lịch sử của món hàng.

## 6.2. Ngưỡng cảnh báo và cấu hình

Các con số dưới đây do **Super Admin cấu hình** trên trang ADMIN, giá trị hiện tại như sau:

| Cấu hình | Giá trị hiện tại | Ý nghĩa |
|---|---|---|
| Ngưỡng cận date | **90 ngày** | Cảnh báo khi hạn sử dụng còn 90 ngày trở xuống |
| Cảnh báo lưu kho mốc 1 | **3 tháng** | Cần xử lý, màu cam. Hàng cần trả brand: PIC chính liên hệ brand; hàng không cần trả brand: PIC chính hoặc PIC phụ tự quyết |
| Cảnh báo lưu kho mốc 2 | **9 tháng** | Cần thanh lý, màu đỏ |
| Cảnh báo lưu kho mốc 3 | **1 năm** | Tiếp tục cảnh báo cần thanh lý với món chưa được xử lý |
| Hiện popup khi đăng nhập | Bật | Quản kho và PIC chính thấy danh sách hàng cần xử lý ngay khi đăng nhập |
| Số món tối đa KOL giữ cùng lúc | Super Admin đặt | Vượt thì KOL không gửi được yêu cầu |
| Số ngày mượn tối đa | Super Admin đặt | Quá hạn thì cảnh báo đòi hàng |

**Ai nhận cảnh báo:**

- **PIC chính và PIC phụ:** chỉ cảnh báo của kho mình.
- **Quản kho:** cảnh báo của cả 3 kho.
- Thông báo gửi đến **tất cả tài khoản liên quan theo từng nhánh**.

**Các loại thông báo:**

- Hàng cận date.
- Hàng cần trả brand lưu quá hạn.
- Hàng không cần trả brand lưu quá hạn.
- Yêu cầu mượn đang chờ duyệt (ai cũng duyệt được).
- Hàng về kho khác số lượng đã xuất.
- KOL quá hạn trả hàng.

## 6.3. Lịch sử và nhật ký

Hệ thống lưu hai loại lịch sử:

**Lịch sử của từng món hàng:** mỗi lần món hàng thay đổi đều thêm một dòng mới, không sửa và không xoá dòng cũ. Các sự kiện được ghi gồm:

- Gán thẻ, nhập kho.
- Xuất đi live, chuyển giữa các studio, nhận lại về kho.
- Cho mượn, trả lại.
- Trả brand, thanh lý, gửi cho event.

Mỗi dòng ghi thời gian, người thực hiện, vị trí trước và sau, và phiếu hoặc yêu cầu liên quan (nếu có).

**Nhật ký chỉnh sửa dữ liệu:** ghi lại mọi lần sửa shop, sản phẩm, món hàng và phân quyền. Mỗi dòng gồm:

- **Thời gian** sửa.
- **Người** sửa.
- **Đối tượng** bị sửa (shop nào, sản phẩm nào).
- **Trường** bị sửa.
- **Giá trị cũ → giá trị mới.**

Nhật ký này đặc biệt cần thiết vì **PIC phụ được sửa dữ liệu shop của nhau**: khi có sai sót, Quản kho và Super Admin xem được ai đã sửa gì.
