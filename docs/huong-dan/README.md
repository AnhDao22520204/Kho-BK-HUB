# Hướng dẫn sử dụng BK HUB

Muốn đọc theo việc cần làm, từ đầu đến cuối, xem [Hướng dẫn theo flow](so-tay-flow.md).

Mỗi tab một bài, có ảnh đánh số. Cần file để gửi Zalo hoặc in thì dùng bản PDF của [Hướng dẫn theo flow](so-tay-flow.pdf).

## Tab nhiều vai cùng dùng

| Tab | Dùng khi nào | Ai dùng |
|---|---|---|
| [Tổng quan](tong-quan.md) | Đầu ngày xem kho có gì cần xử lý | 4 vai |
| [Tồn kho](ton-kho.md) | Kiểm số, xem nhật ký, xuất Excel | 4 vai |
| [Tra cứu](tra-cuu.md) | Quét thẻ để biết món gì, của ai | 4 vai |
| [Sản phẩm](san-pham.md) | Tìm mẫu hàng, xem còn mấy món | 4 vai |
| [Tạo sản phẩm](tao-san-pham.md) | Có mẫu hàng mới | Quản kho, Admin |
| [Đơn vị](don-vi.md) | Nhập hàng, báo mất, xuất kho, tiêu hủy | 4 vai |
| [Xuất studio](xuat-studio.md) | Mang hàng đi live và mang về | 4 vai |
| [Khoản mượn](khoan-muon.md) | Cho KOC, host mượn và nhận trả | 4 vai |
| [Vận chuyển](van-chuyen.md) | Gửi hàng đi, trả brand | 4 vai |
| [Người mượn](nguoi-muon.md) | Xem ai đang giữ hàng | 4 vai. Thêm, sửa: Quản kho, Admin |
| [Shop](shop.md) | Xem, đổi người phụ trách shop | 4 vai. Thêm, sửa: Quản kho, Admin |
| [Thương hiệu](thuong-hieu.md) | Thêm thương hiệu mới | 4 vai. Thêm, sửa: Quản kho, Admin |
| [Nhân viên](nhan-vien.md) | Thêm, gỡ PIC phụ | PIC chính |

## Tab chỉ Admin dùng

| Tab | Dùng để làm gì |
|---|---|
| [Nhập dữ liệu](nhap-du-lieu.md) | Đưa nhiều dữ liệu vào bằng file CSV |
| [Ngành hàng](nganh-hang.md) | Sửa cây danh mục sản phẩm |
| [Đơn vị tính](don-vi-tinh.md) | Chai, Hộp, Tuýp… |
| [Mục đích sử dụng](muc-dich-su-dung.md) | Nhãn Event, Mega, Trả brand… |
| [Tình trạng nhập hàng](tinh-trang-nhap-hang.md) | Tình trạng hàng lúc nhận |
| [Tình trạng sử dụng](tinh-trang-su-dung.md) | Tình trạng hàng lúc mang về |
| [Lý do xuất kho](ly-do-xuat-kho.md) | Vì sao hàng rời kho hẳn |
| [Đơn vị vận chuyển](don-vi-van-chuyen.md) | Danh sách hãng giao hàng |
| [Danh sách địa chỉ](danh-sach-dia-chi.md) | Tỉnh, phường/xã |
| [Vị trí kho](vi-tri-kho.md) | Thêm kho, đổi người phụ trách |
| [Vị trí studio](vi-tri-studio.md) | Thêm studio |
| [Nhân sự](nhan-su.md) | Mời người, đổi vai, khóa tài khoản |
| [Nhật ký thao tác](nhat-ky-thao-tac.md) | Xem ai đã sửa gì |
| [Cấu hình](cau-hinh.md) | Mốc cảnh báo, giới hạn mượn, đặt xe |
| [Yêu cầu mượn](yeu-cau-muon.md) | Xin mượn nhiều món một lần |
| [Phiên live](phien-live.md) | Ghi lịch live |
| [Thẻ RFID](the-rfid.md) | Thẻ đã quét, chưa gắn sản phẩm |
| [Lượt quét máy cầm tay](luot-quet.md) | Xem lại các lượt quét |

## Thao tác giống nhau ở mọi tab

| Muốn | Cách làm |
|---|---|
| Chọn ngày | Gõ ngày/tháng/năm, hoặc bấm hình cuốn lịch |
| Chọn nhiều dòng | Đánh dấu ô vuông ở đầu từng dòng |
| Chọn tất cả trong trang | Đánh dấu ô vuông ở dòng tiêu đề của bảng |
| Sang trang | Bấm **Trước**, **Sau** hoặc mũi tên ở cuối bảng |
| Sắp xếp | Bấm vào tên cột có mũi tên |
| Xem cột bị khuất | Kéo ngang bảng |
| Bỏ một bộ lọc | Đưa ô lọc về "Mọi…" hoặc "Tất cả…" |

## Chưa viết

- Hướng dẫn theo việc hằng ngày: nhận hàng, đi live, cho mượn, trả brand, thanh lý, tìm hàng thất lạc.
- Trang chung: đăng nhập, bảng quyền từng vai, ý nghĩa các trạng thái, câu hỏi thường gặp.

Giao diện đổi thì chụp lại ảnh bằng `python tools/huong-dan/chup.py`, dựng lại PDF cuốn theo flow bằng `python tools/huong-dan/pdf.py docs/huong-dan/so-tay-flow.md`.
