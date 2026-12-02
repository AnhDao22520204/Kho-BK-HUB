# 8. Yêu cầu phi chức năng

[← Về mục lục](../../README.md)

Các con số dưới đây là **mức đề xuất** để khách hàng và đội phát triển thống nhất; cần xác nhận trước khi nghiệm thu.

| Mã | Nhóm | Yêu cầu | Ưu tiên |
|---|---|---|---|
| NFR-01 | Bảo mật – đăng nhập | Mật khẩu lưu dạng mã hoá; khoá tạm sau nhiều lần nhập sai liên tiếp; phiên đăng nhập tự hết hạn khi không dùng trong thời gian cấu hình | Must |
| NFR-02 | Bảo mật – phân quyền | Kiểm tra quyền ở máy chủ cho mọi thao tác, không chỉ ẩn nút trên giao diện. Người dùng gõ thẳng đường dẫn của trang không thuộc quyền thì bị chặn | Must |
| NFR-03 | Bảo mật – phạm vi kho | Mọi truy vấn dữ liệu đều lọc theo kho của người dùng (trừ Super Admin, Quản kho) | Must |
| NFR-04 | Bảo mật – link mượn | Link mượn chứa mã khó đoán, có hạn dùng, thu hồi được; mở link chỉ xem được thông tin của chính người mượn đó và danh sách hàng có thể mượn (không lộ giá deal, thông tin nội bộ) | Must |
| NFR-05 | Toàn vẹn dữ liệu | Gắn EPC và tăng tồn cùng thành công hoặc cùng không thực hiện; một EPC không thể thuộc hai món hàng; nhập file có dòng lỗi thì không ghi gì | Must |
| NFR-06 | Truy vết | Lịch sử món hàng và nhật ký chỉnh sửa chỉ thêm, không sửa, không xoá; lưu tối thiểu 2 năm | Must |
| NFR-07 | Hiệu năng | Danh sách có phân trang; mở trang danh sách và tìm kiếm phản hồi trong khoảng 2 giây với 50.000 sản phẩm và 100.000 món hàng; nhập file 10.000 dòng hoàn tất trong vài phút, có thanh tiến trình | Should |
| NFR-08 | Máy quét | Nhận dữ liệu từ máy quét RFID cầm tay (đang dùng CHAINWAY C5); một lượt quét gửi được hàng trăm tem; lượt quét chỉ ghi khi người dùng bấm Dừng | Must |
| NFR-09 | Mất mạng | Khi máy quét mất kết nối, lượt quét được giữ trong hàng đợi trên máy và tự gửi lại khi có mạng; giao diện báo rõ còn bao nhiêu lượt chờ gửi | Should |
| NFR-10 | Thiết bị và trình duyệt | Trang ADMIN và SampleFlow dùng tốt trên Chrome, Edge bản mới, màn hình từ 1280px; SampleFlow dùng được trên máy tính bảng; link mượn tối ưu cho điện thoại (màn hình 375px) | Must |
| NFR-11 | Ngôn ngữ | Toàn bộ giao diện, thông báo lỗi, mô tả vai trò và quyền bằng tiếng Việt | Must |
| NFR-12 | Sẵn sàng và sao lưu | Sao lưu dữ liệu hằng ngày; khôi phục được dữ liệu của ngày trước đó; hệ thống sẵn sàng trong giờ làm việc và các phiên live | Should |
| NFR-13 | Dễ dùng | Thao tác nhận hàng một món (từ quét đến lưu) không quá khoảng 1 phút; gán được nhiều tem cùng lúc; ô ngày nhận gõ tay; thông báo lỗi nói rõ phải sửa gì | Should |
| NFR-14 | Tin nhắn | Tin nhắc hạn trả gửi qua Zalo OA / ZNS hoặc SMS; có ghi nhận đã gửi / gửi lỗi | Should |
