# Thẻ RFID

**Dùng khi nào:** xử lý các thẻ mà máy cầm tay đã quét và gửi lên, nhưng chưa gắn với sản phẩm nào.

**Ai dùng được:** chỉ Admin.

**Mở ở đâu:** menu bên trái, bấm **Thẻ RFID**.

PIC và Quản kho gắn thẻ bằng nút **Gắn thẻ** ở tab [Đơn vị](don-vi.md).

## 1. Màn hình có gì

![Đang chờ từ máy quét](anh/the-rfid-1.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Mở form** | **Trang riêng** hoặc **Popup**: form gắn thẻ hiện ra kiểu nào |
| 2 | **Gắn thẻ** | Mở form gắn thẻ |
| 3 | **Khi máy cầm tay gửi thẻ** | Web làm gì khi có thẻ mới: **Chỉ báo**, **Mở popup**, **Mở ở tab này**, hoặc **Báo, mở tab mới** |
| 4 | **Chỉ trên trang này** | Chỉ áp dụng khi bạn đang mở trang này |
| 5 | **Không đăng ký … sản phẩm** | Bỏ qua các thẻ đã đánh dấu |
| 6 | **Không đăng ký** | Bỏ qua thẻ này |
| 7 | **Đăng ký** | Gắn thẻ này với sản phẩm (mục 2) |

Mỗi dòng ghi tên máy, người quét, quét khi nào, bao nhiêu thẻ. **Chọn tất cả** để đánh dấu hết.

> **Không đăng ký chạy ngay, không hỏi lại.** Thẻ biến mất khỏi danh sách, muốn có lại phải quét lại bằng máy. Đọc kỹ mã thẻ trước khi bấm.

## 2. Gắn thẻ vào sản phẩm

1. Trên máy cầm tay: quét thẻ, chọn **Đăng ký trên web**, bấm **Gửi**.
2. Trên web: thẻ hiện ở trang này. Bấm **Đăng ký**.
3. Ở ô tên, chọn sản phẩm có sẵn để thêm món cho nó. Hàng chưa từng có thì điền như bài [Tạo sản phẩm](tao-san-pham.md).
4. Điền thông tin nhận hàng như bài [Đơn vị](don-vi.md), rồi lưu.

**Làm đúng thì thấy:** thẻ biến mất khỏi danh sách chờ, món mới có ở tab Đơn vị.

Ảnh cách cầm và bấm máy quét sẽ bổ sung sau.

## 3. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| "Không có thẻ nào đang chờ" | Chưa ai gửi thẻ, hoặc thẻ đã gắn xong | Quét rồi bấm **Gửi** trên máy |
| Quét rồi mà không thấy | Máy chưa có mạng hoặc chưa bấm Gửi | Kiểm mạng của máy, gửi lại |
