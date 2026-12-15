# Cấu hình

**Dùng khi nào:** chỉnh cài đặt chung cho cả hệ thống: mốc cảnh báo, giới hạn mượn, đặt xe giao hàng.

**Ai dùng được:** chỉ Admin.

**Mở ở đâu:** menu bên trái, bấm **Cấu hình**.

> **Mọi thay đổi ở đây áp dụng cho tất cả mọi người.** Hỏi người quản lý trước khi đổi. Mỗi phần có nút **Lưu** riêng.

## 1. Màn hình có gì

![Màn hình Cấu hình](anh/cau-hinh-1.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Tra mã vạch** | Quét mã vạch của hàng mới thì hệ thống tự hỏi tên sản phẩm từ 4 nguồn: truyxuatnguongoc.gov.vn, Open Beauty Facts, Open Food Facts, UPCitemdb. Đánh dấu để bật, kéo để đổi nguồn nào hỏi trước |
| 2 | **Mượn qua link** | **Số mẫu cùng lúc** và **Số ngày** tối đa khi một người xin mượn bằng link riêng. Đang là 5 mẫu, 30 ngày. Nhân viên cho mượn không bị giới hạn này |
| 3 | **Cần chú ý: cận date và tồn kho** | Các mốc ngày để cảnh báo (mục 2) |
| 4 | **Lưu** | Nút sáng khi bạn đã đổi gì đó |

Cột bên trái: bấm **Đặt xe vận chuyển** hoặc **Bản đồ** để nhảy tới phần dưới.

## 2. Mốc cảnh báo

| Ô | Đang đặt | Nghĩa |
|---|---|---|
| Cận date | 90 ngày | Còn dưới 90 ngày là báo sắp hết hạn |
| Tồn kho, cần xử lý (cam) | 90 ngày | Nằm trên kệ từ 90 ngày |
| Cần thanh lý (đỏ) | 270 ngày | Nằm trên kệ từ 270 ngày |

Các mốc này dùng cho khung **Cần chú ý** ở [Tổng quan](tong-quan.md) và thông báo 8 giờ sáng mỗi ngày. **Ví dụ:** đổi Cận date từ 90 thành 60 thì món còn 75 ngày sẽ không được báo nữa.

## 3. Đặt xe vận chuyển

> **Hiện tại (15/12/2026) chưa đặt xe được từ hệ thống.** Trang đang báo máy chủ chưa cài khóa APP_SECRET. Trong lúc chờ, đặt xe trên app của hãng rồi nhập mã vận đơn vào phiếu.

![Điểm lấy hàng](anh/cau-hinh-2-dat-xe.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Điểm lấy hàng (kho)** | Tên và số điện thoại người giao hàng cho tài xế |
| 2 | **Địa chỉ** | Tỉnh / thành phố, phường, số nhà của kho |
| 3 | **Tọa độ** | Bấm vào bản đồ. Hoặc bấm **Mở Google Maps**, nhấp chuột phải vào kho, chép dòng số rồi bấm **Dán tọa độ**. Cũng có thể gõ địa chỉ rồi bấm **Tìm** |

**Tài khoản của từng hãng:** bấm tên hãng (Ahamove, Lalamove, Grab Express, Viettel Post, GHN, GHTK).

![Tài khoản đặt xe](anh/cau-hinh-3-api.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Tài khoản cho đơn mới** | **Sandbox** là chạy thử, **Production** là đặt xe thật, tốn tiền thật. Chữ **đang dùng** cho biết tài khoản nào đang bật |
| 2 | **API key** | Khóa do hãng cấp |
| 3 | **SĐT tài khoản** | Số đã đăng ký với hãng |
| 4 | **Khóa webhook** | Khóa để hãng báo trạng thái về |
| 5 | **URL webhook** | Bấm **Sao chép** rồi gửi cho hãng |

**Mã dịch vụ**, **Thanh toán**: để mặc định nếu không chắc. Nút **Hỏi hãng vận chuyển ngay** để lấy trạng thái đơn mới nhất.

Phần khóa nên để đội phát triển cài. **Không gửi khóa qua nhóm chat.**

## 4. Bản đồ

Chọn loại bản đồ hiện khi nhập địa chỉ. **OpenStreetMap (không cần khoá)** dùng được ngay. **Google Maps** cần **Khoá Google Maps API**, hỏi đội phát triển.

## 5. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Đổi số xong mà không có tác dụng | Chưa bấm **Lưu** của phần đó | Bấm Lưu từng phần |
| "Chưa lưu được khóa" | Máy chủ chưa cài APP_SECRET | Báo đội phát triển |
