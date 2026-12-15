# Xuất studio

**Dùng khi nào:** lấy hàng trong kho đi live, đổi hàng sang studio khác, mang hàng về kho, hoặc báo mất hàng ở studio.

**Ai dùng được:** cả 4 vai.

| Vai | Thấy hàng nào |
|---|---|
| PIC phụ, PIC chính | Hàng của kho mình |
| Quản kho, Admin | Hàng của cả 3 kho |

**Mở ở đâu:** menu bên trái, bấm **Xuất studio**.

> **Đơn vị** là một món hàng thật. Ví dụ: 3 cây son giống nhau là 1 sản phẩm, 3 đơn vị.
>
> **EPC** là mã của món hàng, in trên thẻ hoặc do hệ thống tự cấp.

## 1. Màn hình có gì

![Màn hình Xuất studio](anh/xuat-studio-1-man-hinh.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Mang ra studio** | Mở form đưa hàng từ kho ra studio (mục 2) |
| 2 | **Ô tìm kiếm** | Gõ tên sản phẩm, mã đơn vị hoặc EPC |
| 3 | **Mọi vị trí studio** | Lọc theo studio. Bấm vào sẽ thấy mỗi studio đang có mấy món |
| 4 | **Gửi từ ngày, Đến ngày** | Lọc theo ngày mang hàng ra. Gõ ngày, hoặc bấm hình cuốn lịch để chọn |
| 5 | **Mang về** | Đưa các món đã chọn về kho (mục 4). Chưa chọn món nào thì nút bị mờ |
| 6 | **Báo thất lạc** | Báo mất các món đã chọn (mục 5). Chưa chọn món nào thì nút bị mờ |
| 7 | **Các tab** | Chia hàng theo tình trạng, xem bảng dưới |
| 8 | **Ô vuông đầu dòng** | Chọn món. Ô trên cùng là chọn tất cả món trong trang |
| 9 | **Nút bút chì** | Sửa studio, hạn mang về, ghi chú (mục 3) |
| 10 | **Mũi tên cuối bảng** | Sang trang trước, trang sau |

**Các tab (số 7):**

| Tab | Có những món nào |
|---|---|
| Tất cả | Mọi lượt mang ra, cả cũ lẫn mới |
| Đang ở studio | Món chưa mang về. Mở trang là thấy tab này trước |
| Quá hạn | Món đã qua Hạn mang về mà chưa về |
| Đã mang về | Món đã về kho, có giờ về và người mang về |
| Thất lạc | Món bị báo mất ở studio |

**Các cột:**

| Cột | Ý nghĩa |
|---|---|
| Sản phẩm | Tên và thương hiệu |
| Đơn vị | Mã của món hàng |
| Vị trí | Studio đang giữ món |
| Ra từ | Giờ mang ra và người mang ra |
| Hạn | Ngày phải mang về. "Không hạn" là lúc mang ra không đặt ngày |
| Mang về lúc | Chỉ có ở tab Đã mang về |
| Báo thất lạc lúc | Chỉ có ở tab Thất lạc |
| Ghi chú | Ghi chú lúc mang ra |

## 2. Mang hàng ra studio

1. Bấm **Mang ra studio** ở góc trên bên phải.
2. Điền form theo số trong ảnh:

![Form Mang ra studio](anh/xuat-studio-2-mang-ra.png)

| Số | Làm gì |
|---|---|
| 1 | Chọn **Vị trí studio**, ví dụ Stu 3. Bắt buộc |
| 2 | Bấm vào ô **EPC** rồi quét thẻ. Nếu gõ tay thì gõ mã rồi nhấn **Enter** hoặc bấm **Thêm** |
| 3 | Có nhiều mã thì bấm **Nhập nhiều** rồi dán cả loạt, mỗi dòng một mã |
| 4 | Không có thẻ để quét thì chọn ở ô **Hoặc chọn theo sản phẩm** |
| 5 | Xem lại danh sách. Thêm nhầm thì bấm **×** để bỏ |
| 6 | Đặt **Hạn mang về** nếu cần. Không bắt buộc |
| 7 | Viết **Ghi chú**, ví dụ "Live tối". Không bắt buộc |
| 8 | Bấm **Mang ra**. Số trên nút phải đúng số món bạn cầm |

**Làm đúng thì thấy:** thông báo "Đã mang 2 đơn vị ra studio", 2 món nằm ở tab **Đang ở studio**.

**Ví dụ:** trong kho có 4 món, mang 2 món ra Stu 3 thì trong kho còn 2.

## 3. Đổi studio, đổi hạn, sửa ghi chú

Dùng khi món đang ở Stu 3 được đưa sang Stu 1. Không cần mang về kho rồi mang ra lại.

1. Ở tab **Đang ở studio**, tìm món cần đổi.
2. Bấm **nút bút chì** ở cuối dòng.
3. Sửa trong hộp hiện ra:

![Hộp sửa vị trí, hạn và ghi chú](anh/xuat-studio-3-sua.png)

| Số | Làm gì |
|---|---|
| 1 | Chọn studio mới |
| 2 | Đổi hạn mang về |
| 3 | Sửa ghi chú |
| 4 | **Báo thất lạc** riêng món này (mục 5) |
| 5 | Bấm **Lưu**. Bấm **Huỷ** nếu không muốn đổi |

**Làm đúng thì thấy:** cột **Vị trí** đổi từ Stu 3 sang Stu 1. Số món trong kho không đổi, vì món vẫn ở ngoài kho.

## 4. Mang hàng về kho

1. Ở tab **Đang ở studio**, đánh dấu ô vuông ở các món mang về.
2. Bấm **Mang về**. Số trên nút là số món đã chọn.
3. Điền hộp hiện ra:

![Hộp Mang về](anh/xuat-studio-4-mang-ve.png)

| Số | Làm gì |
|---|---|
| 1 | Chọn **Tình trạng sử dụng** nếu món đã dùng. Bỏ qua được |
| 2 | Ghi đã dùng bao nhiêu, ví dụ "còn nửa cây". Bỏ qua được |
| 3 | Bấm **Mang về** |

**Làm đúng thì thấy:** thông báo "Đã mang 1 đơn vị về từ studio", món chuyển sang tab **Đã mang về**.

**Ví dụ:** trong kho đang còn 2 món, mang 1 món về thì trong kho thành 3.

## 5. Báo thất lạc

Dùng khi đã tìm mà không thấy món ở studio.

1. Đánh dấu ô vuông ở món bị mất.
2. Bấm **Báo thất lạc**.
3. Đọc lại câu hỏi rồi bấm **Xác nhận thất lạc**:

![Hộp xác nhận thất lạc](anh/xuat-studio-5-that-lac.png)

**Làm đúng thì thấy:** món nằm ở tab **Thất lạc** và không còn tính vào tồn kho.

**Tìm thấy lại thì làm sao?** Vào tab **Đơn vị**, đánh dấu món đó, bấm **Báo đã tìm thấy** rồi **Xác nhận**. Món quay về **kho**, không quay về studio.

## 6. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Hiện "Thẻ không xác định" | Hệ thống không có mã này: gõ sai, hoặc thẻ chưa gắn sản phẩm | Bấm **×** bỏ mã đó, quét lại. Vẫn bị thì vào **Đơn vị › Gắn thẻ** |
| Nút Mang ra bị mờ | Còn thiếu thông tin | Đọc dòng "Còn thiếu: …" cạnh nút, ví dụ thiếu vị trí studio |
| Quét một món 2 lần | Hệ thống chỉ tính 1 lần | Không cần làm gì |
| Nút Mang về, Báo thất lạc bị mờ | Chưa chọn món nào | Đánh dấu ô vuông đầu dòng |
| Đặt hạn mà vẫn ghi "Không hạn" | Gõ ngày đã qua thì hệ thống không nhận và không báo | Chọn lại ngày từ hôm nay trở đi |
| Món đã về kho mà không có nút bút chì | Lượt đã xong thì không sửa được nữa | Cần đi live tiếp thì mang ra lại như mục 2 |

![Thẻ không xác định](anh/xuat-studio-6-the-la.png)

> **Lưu ý tạm thời (15/12/2026):** món đang ở studio mà cần trả brand thì **mang về trước** (mục 4), rồi mới tạo phiếu vận chuyển. Nếu quét thẳng vào phiếu, hệ thống sẽ tự ghi là món đã về kho. Lỗi đã báo đội phát triển (QUNLKHOBK-13).
