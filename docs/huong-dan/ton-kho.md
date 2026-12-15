# Tồn kho

**Dùng khi nào:** kiểm xem kho còn bao nhiêu, hàng ra vào lúc nào, ai làm, và xuất ra file Excel.

**Ai dùng được:** cả 4 vai. PIC thấy kho mình. Quản kho, Admin thấy cả 3 kho. Trang này chỉ để xem.

**Mở ở đâu:** menu bên trái, bấm **Tồn kho**.

## 1. Màn hình có gì

![Màn hình Tồn kho](anh/ton-kho-1.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Kho** | Chọn xem một kho |
| 2 | **Hiển thị theo** | Gom số theo Ngày, Tuần, Tháng, Quý, Năm |
| 3 | **Từ ngày, đến ngày** | Chỉ xem trong khoảng này. Để trống thì xem 30 ngày gần nhất |
| 4 | **Xuất Excel** | Tải nhật ký ra vào kho về máy (mục 4) |
| 5 | **Đang trong kho** | Số món đang nằm trên kệ |
| 6 | **Đã xuất, chưa về** | Số món đang ở studio, đang cho mượn hoặc đang giao |
| 7 | **Thất lạc** | Số món đã báo mất, chưa tìm thấy |
| 8 | **Tổng đang theo dõi** | Ba ô trên cộng lại |
| 9 | **Trong 30 ngày qua** | Đếm số lượt xuất, nhập lại, nhập mới, tiêu hủy |
| 10 | **Biến động tồn kho** | Biểu đồ hàng vào ra theo từng mốc |
| 11 | **Đối soát tồn trong kỳ** | Phép cộng trừ để kiểm số (mục 2) |
| 12 | **Nhật ký ra / vào kho** | Từng lượt hàng ra vào (mục 3) |

Các ô 5, 6, 7, 8 và các nút ở số 9 đều bấm được. Bấm vào thì nhật ký ở dưới chỉ còn loại đó.

## 2. Kiểm số bằng Đối soát

Đọc từ trên xuống:

**Tồn đầu kỳ + Nhập mới + Nhập lại kho − Xuất kho − Tiêu hủy = Tồn cuối kỳ**

**Ví dụ:** đầu kỳ có 0 món, nhập mới 15, nhập lại 80, xuất 90, tiêu hủy 2. Vậy còn 0 + 15 + 80 − 90 − 2 = **3 món**. Số này phải bằng ô **Đang trong kho**.

Đếm trên kệ mà khác số này thì xem nhật ký ở mục 3 để tìm lượt bị sót.

## 3. Xem nhật ký ra vào kho

![Nhật ký ra vào kho](anh/ton-kho-2-nhat-ky.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Mọi nghiệp vụ** | Chọn xem một loại việc |
| 2 | **Ô tìm kiếm** | Gõ tên sản phẩm, mã thẻ, item ID hoặc tên người làm |
| 3 | **Nghiệp vụ** | Việc đã làm |
| 4 | **Từ → Đến** | Món đi từ đâu tới đâu |
| 5 | **Thay đổi** | +1 là vào kho, −1 là ra kho, 0 là không đổi |
| 6 | **Tồn trước → sau** | Trong kho có mấy món trước và sau lượt này |
| 7 | **Người thực hiện** | Tài khoản đã làm |

**Các loại nghiệp vụ:**

| Tên | Nghĩa |
|---|---|
| Nhập mới | Hàng lần đầu vào kho |
| Nhập lại kho | Hàng từ studio, từ người mượn quay về, hoặc món thất lạc đã tìm thấy |
| Xuất kho tất cả | Gộp mọi lượt ra kho |
| Đi live studio | Mang ra studio |
| Cho mượn | Đã bàn giao cho người mượn |
| Gửi vận chuyển | Đã giao cho bên vận chuyển |
| Tiêu hủy | Hủy hẳn |
| Thất lạc | Báo mất |
| Hàng đã xuất, chưa về | Món ra rồi mà chưa quay lại |
| Hàng đang trong kho | Món đang trên kệ |

Bấm vào mã thẻ để mở trang chi tiết của món đó.

**Ví dụ:** muốn biết ai mang cây son ra studio hôm qua thì chọn **Đi live studio**, gõ tên son vào ô tìm kiếm, rồi xem cột **Người thực hiện**.

## 4. Xuất Excel

1. Chọn kho và khoảng ngày cần lấy.
2. Bấm **Xuất Excel**.
3. Mở file trong thư mục Tải xuống.

File có một trang tên "Nhật ký ra vào kho". PIC chỉ lấy được dữ liệu kho mình.

## 5. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Báo thất lạc mà cột Thay đổi ghi 0 | Món đang ở studio, vốn đã ra khỏi kho rồi | Không cần làm gì |
| Từ và Đến đều là tên kho | Món thất lạc đã được tìm thấy | Không cần làm gì |
| Không thấy lượt vừa làm | Đang lọc, hoặc trang giữ số cũ | Chọn lại **Mọi nghiệp vụ**, xóa khoảng ngày, tải lại trang |

> **Lưu ý tạm thời (15/12/2026):** khi xem cả kho theo **Tháng** hoặc **Quý**, ô Tồn đầu kỳ có thể hiện số âm. Các số khác vẫn cộng đúng. Điểm này đang chờ kiểm lại.
