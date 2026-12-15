# Tổng quan

**Dùng khi nào:** đầu ngày mở ra xem kho còn bao nhiêu món, món nào sắp hết hạn, món nào ra ngoài lâu chưa về. Trang này chỉ để xem, không sửa gì ở đây.

**Ai dùng được:** cả 4 vai.

| Vai | Thấy số của kho nào |
|---|---|
| PIC phụ, PIC chính | Kho mình |
| Quản kho, Admin | Cả 3 kho, chọn xem từng kho được |

**Mở ở đâu:** menu bên trái, bấm **Tổng quan**. Đăng nhập xong là vào thẳng trang này.

## 1. Màn hình có gì

![Màn hình Tổng quan](anh/tong-quan-1.png)

| Số | Tên | Cho biết gì |
|---|---|---|
| 1 | **Thẻ RFID đã gán** | Số món đang theo dõi. Bấm vào để sang tab **Đơn vị** |
| 2 | **Sản phẩm** | Số mẫu hàng. Bấm vào để sang tab **Sản phẩm** |
| 3 | **Sắp hết hạn ≤ 90 ngày** | Số món còn 90 ngày trở xuống là hết hạn |
| 4 | **Thẻ đang mượn** | Số món người khác đang mượn. Dòng nhỏ bên dưới là số món thất lạc |
| 5 | **Tồn kho** | Biểu đồ hàng vào, ra theo thời gian (mục 2) |
| 6 | **Mục đích sử dụng** | Bao nhiêu món để đi Event, Minigame, Trả brand… Bấm **…** để xem đủ |
| 7 | **Sản phẩm theo shop** | Mỗi shop có mấy sản phẩm. Bấm **Xem tất cả** để sang tab **Shop** |
| 8 | **Thẻ theo trạng thái** | Món đang ở đâu: trong kho, studio, đang mượn, thất lạc, đang vận chuyển |
| 9 | **Cần chú ý** | Danh sách món cần xử lý (mục 3) |
| 10 | **Hoạt động gần đây** | Việc vừa làm: ai, món nào, bao lâu trước. Bấm **Xem tất cả** để xem thêm |

## 2. Đọc biểu đồ Tồn kho

1. Chọn cách gom số: **Ngày**, **Tuần**, **Tháng**, **Quý** hoặc **Năm**.
2. Nhìn màu để biết loại:

| Màu | Nghĩa |
|---|---|
| Đen | **Nhập mới:** hàng lần đầu vào kho |
| Xám | **Nhập lại kho:** hàng đi ra rồi quay về |
| Vàng | **Xuất kho:** hàng đi studio, cho mượn, gửi đi |
| Đỏ | **Tiêu hủy** |
| Đường xanh | Số món còn trong kho |

3. Cần số chi tiết thì bấm **Xem chi tiết** để sang tab **Tồn kho**.

## 3. Xem danh sách Cần chú ý

![Khung Cần chú ý](anh/tong-quan-3-chu-y.png)

| Số | Tab | Cho biết gì | Lọc được theo |
|---|---|---|---|
| 1 | **Sắp hết hạn** | Món gần hết hạn dùng | Còn bao nhiêu ngày, từ ngày đến ngày, chỉ sản phẩm đã mở bao bì |
| 2 | **Lưu kho lâu** | Món nằm trên kệ lâu không ai dùng | Số ngày không di chuyển, lên kệ từ ngày nào |
| 3 | **Đang ở studio** | Món đang đi live và đã ra bao lâu | Không có |
| 4 | **Vận chuyển** | Phiếu đang giao, đã giao | Không có |
| 5 | **Đang mượn / thất lạc** | Món ra khỏi kho chưa về | Số ngày đã ra, từ ngày đến ngày |

Cột **Còn lại** là số ngày tới **Hạn sử dụng**. Cột **Đã lưu** là số ngày nằm trên kệ. Cột **Đã ra** là số ngày ở ngoài kho.

Bảng dài thì bấm **Trước**, **Sau** ở cuối để sang trang.

**Ví dụ:** muốn biết món nào hết hạn trong 30 ngày tới thì ở tab **Sắp hết hạn**, gõ **30** vào ô **Hết hạn trong**.

## 4. Chọn xem từng kho (Quản kho, Admin)

![Nút chọn kho](anh/tong-quan-2-quan-kho.png)

Bấm **Toàn kho** để xem chung, hoặc bấm tên PIC để xem riêng kho của người đó.

Trang của Quản kho và Admin còn có 3 ô **Kho Lucky**, **Kho Min**, **Kho Mit**. Bấm **Xem sản phẩm** để mở danh sách món của kho đó.

## 5. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Số không đổi sau khi vừa làm xong một việc | Trang đang giữ số cũ | Tải lại trang. Giờ cập nhật ghi ngay dưới chữ Tổng quan |
| Số của bạn khác số của Quản kho | PIC chỉ thấy kho mình, Quản kho thấy cả 3 kho | Nhờ Quản kho bấm vào tên PIC của bạn rồi so lại |
| Ô "Sắp hết hạn" bằng 0 | Không có món nào còn 90 ngày trở xuống | Muốn xem xa hơn thì gõ số ngày lớn hơn ở khung Cần chú ý |
