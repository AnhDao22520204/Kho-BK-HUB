# Hướng dẫn sử dụng BK HUB

Mỗi tab một bài, có ảnh đánh số. Mỗi bài có thêm file PDF cùng tên để gửi Zalo hoặc in.

## Tab nhiều vai cùng dùng

| Tab | Dùng khi nào | Ai dùng | PDF |
|---|---|---|---|
| [Tổng quan](tong-quan.md) | Đầu ngày xem kho có gì cần xử lý | 4 vai | [PDF](tong-quan.pdf) |
| [Tồn kho](ton-kho.md) | Kiểm số, xem nhật ký, xuất Excel | 4 vai | [PDF](ton-kho.pdf) |
| [Tra cứu](tra-cuu.md) | Quét thẻ để biết món gì, của ai | 4 vai | [PDF](tra-cuu.pdf) |
| [Sản phẩm](san-pham.md) | Tìm mẫu hàng, xem còn mấy món | 4 vai | [PDF](san-pham.pdf) |
| [Tạo sản phẩm](tao-san-pham.md) | Có mẫu hàng mới | Quản kho, Admin | [PDF](tao-san-pham.pdf) |
| [Đơn vị](don-vi.md) | Nhập hàng, báo mất, xuất kho, tiêu hủy | 4 vai | [PDF](don-vi.pdf) |
| [Xuất studio](xuat-studio.md) | Mang hàng đi live và mang về | 4 vai | [PDF](xuat-studio.pdf) |
| [Khoản mượn](khoan-muon.md) | Cho KOC, host mượn và nhận trả | 4 vai | [PDF](khoan-muon.pdf) |
| [Vận chuyển](van-chuyen.md) | Gửi hàng đi, trả brand | 4 vai | [PDF](van-chuyen.pdf) |
| [Người mượn](nguoi-muon.md) | Xem ai đang giữ hàng | 4 vai. Thêm, sửa: Quản kho, Admin | [PDF](nguoi-muon.pdf) |
| [Shop](shop.md) | Xem, đổi người phụ trách shop | 4 vai. Thêm, sửa: Quản kho, Admin | [PDF](shop.pdf) |
| [Thương hiệu](thuong-hieu.md) | Thêm thương hiệu mới | 4 vai. Thêm, sửa: Quản kho, Admin | [PDF](thuong-hieu.pdf) |
| [Nhân viên](nhan-vien.md) | Thêm, gỡ PIC phụ | PIC chính | [PDF](nhan-vien.pdf) |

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

- 18 tab chỉ Admin dùng: nhập dữ liệu, danh mục, nhân sự, cấu hình, thẻ RFID và các tab còn lại.
- Hướng dẫn theo việc hằng ngày: nhận hàng, đi live, cho mượn, trả brand, thanh lý, tìm hàng thất lạc.
- Trang chung: đăng nhập, bảng quyền từng vai, ý nghĩa các trạng thái, câu hỏi thường gặp.

Giao diện đổi thì chụp lại ảnh bằng `python tools/huong-dan/chup.py`, dựng lại PDF bằng `python tools/huong-dan/pdf.py docs/huong-dan/*.md`.
