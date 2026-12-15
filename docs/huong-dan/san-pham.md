# Sản phẩm

**Dùng khi nào:** tìm một mẫu hàng, xem còn mấy món, món nào đang ở đâu.

> **Sản phẩm** là mẫu hàng. **Đơn vị** là một món hàng thật. Ví dụ: 3 cây son giống nhau là 1 sản phẩm, 3 đơn vị.

**Ai dùng được:**

| Vai | Làm được gì |
|---|---|
| PIC phụ, PIC chính | Xem sản phẩm của shop mình phụ trách, yêu cầu mượn, thêm đơn vị |
| Quản kho, Admin | Xem tất cả, thêm: tạo sản phẩm, sửa thông tin sản phẩm |

**Mở ở đâu:** menu bên trái, bấm **Sản phẩm**.

## 1. Màn hình có gì

![Màn hình Sản phẩm](anh/san-pham-1.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Ô tìm kiếm** | Gõ tên, SKU, EPC, ID Shopee, thương hiệu hoặc ngành hàng |
| 2 | **Mọi trạng thái** | Lọc sản phẩm có món ở trạng thái đó, ví dụ Tại studio |
| 3 | **Mọi thương hiệu** | Lọc theo thương hiệu |
| 4 | **Tất cả PIC** | Lọc theo người phụ trách. Chỉ Quản kho, Admin có ô này |
| 5 | **Mọi ngành hàng** | Lọc theo ngành |
| 6 | **Mọi nhãn** | Lọc theo mục đích sử dụng, ví dụ Event |
| 7 | **Thiếu thông tin…** | Tìm sản phẩm chưa có ảnh, chưa có ID Shopee hoặc chưa có hạn dùng |
| 8 | **Hết hạn trong vòng** | Gõ số ngày, ví dụ 30 |
| 9 | **Tên cột** | Cột có mũi tên thì bấm vào để sắp xếp |
| 10 | **Số đơn vị** | Số món còn theo dõi, gồm cả món đang ở ngoài |
| 11 | **Tồn kho** | Số món đang nằm trong kho |

**Ví dụ:** Số đơn vị là 5, Tồn kho là 3. Nghĩa là có 5 món, trong đó 2 món đang ở studio hoặc cho mượn.

**Các cột khác** (kéo ngang bảng để xem):

| Cột | Ý nghĩa |
|---|---|
| Shop ID, Item ID | Mã shop và mã sản phẩm trên Shopee |
| Thương hiệu, Ngành, Danh mục cấp 1, cấp 2 | Phân loại hàng |
| Tên shop | Shop bán sản phẩm |
| Link sản phẩm, Link hình sản phẩm | Bấm để mở trang Shopee hoặc ảnh |
| Giá gốc, Giá deal | Giá niêm yết và giá khuyến mãi |
| PIC chính, Đơn vị, Ngày tạo, Ghi chú | Người phụ trách, đơn vị tính, ngày thêm vào hệ thống |

**Các trạng thái ở ô số 2:** Trong kho, Chờ xuất kho, Đã yêu cầu, Đang vận chuyển, Tại studio, Đang live, Đang cho mượn, Thất lạc, Đã tiêu hủy, Đã rời kho. Nghĩa từng cái xem bài [Đơn vị](don-vi.md).

Quản kho, Admin có ô vuông đầu dòng để chọn sản phẩm và nút **Bỏ chọn**. Hiện chưa có việc nào làm hàng loạt ở tab này.

## 2. Xem chi tiết một sản phẩm

Bấm vào tên sản phẩm.

![Chi tiết sản phẩm](anh/san-pham-2-chi-tiet.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Yêu cầu mượn** | Tạo lượt mượn cho sản phẩm này, xem bài [Khoản mượn](khoan-muon.md) |
| 2 | **Thêm đơn vị** | Nhập thêm món của sản phẩm này, xem bài [Đơn vị](don-vi.md) |
| 3 | **Định danh** | Shop ID, Item ID, mã, thương hiệu |
| 4 | **Ngành hàng & bán** | Ngành, shop, link, giá |
| 5 | **Phụ trách, lưu kho & tình trạng** | PIC, đơn vị tính, ghi chú |
| 6 | **Danh sách thẻ EPC** | Từng món: đang ở đâu, dùng cho việc gì, quét lần cuối khi nào |
| 7 | **Nút ba chấm** | Báo thất lạc, Tiêu hủy hoặc Xuất kho riêng món đó |

Cuối trang có **Lịch sử chỉnh sửa**: ai sửa gì, số cũ và số mới.

## 3. Sửa thông tin sản phẩm (Quản kho, Admin)

1. Mở chi tiết sản phẩm.
2. Bấm **Sửa thông tin** ở góc trên bên phải.
3. Sửa rồi bấm **Lưu**.

PIC không có nút này. Cần sửa thì nhờ Quản kho.

## 4. Tìm sản phẩm thiếu thông tin

1. Bấm ô **Thiếu thông tin…**.
2. Chọn **Chưa có ảnh**, **Chưa có ID Shopee** hoặc **Chưa có hạn dùng**.
3. Mở từng sản phẩm để bổ sung.

## 5. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Không tìm thấy sản phẩm | Đang bật bộ lọc, hoặc sản phẩm của shop khác | Đưa các ô lọc về "Mọi…". Vẫn không có thì hỏi Quản kho |
| Tồn kho là 0 mà vẫn có sản phẩm | Mọi món đang ở ngoài hoặc đã rời kho | Mở chi tiết, xem cột Trạng thái thẻ |
| Trong danh sách thẻ có món "Đã rời kho" | Hệ thống giữ lại để xem lịch sử | Không cần làm gì, món này không tính vào tồn |
