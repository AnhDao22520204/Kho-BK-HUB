# 7. Báo cáo và thông báo

[← Về mục lục](../../README.md)

## 7.1. Báo cáo

Mọi báo cáo lọc được theo kho và khoảng thời gian, và xuất được ra Excel (FR-42). PIC chỉ xem được dữ liệu của kho mình.

| Mã | Báo cáo | Nội dung | Người xem | Ưu tiên |
|---|---|---|---|---|
| RPT-01 | Tồn kho theo kho | Số món theo trạng thái (trong kho, studio, cho mượn, đang gửi), theo shop, theo ngành | Super Admin, Quản kho, PIC chính | Must |
| RPT-02 | Hàng cận date và lưu kho quá hạn | Danh sách món kèm HSD, số ngày còn lại, số ngày đã lưu, cờ cần trả brand, kho, shop | Quản kho, PIC chính | Must |
| RPT-03 | Hàng trả về brand | Món đã / đang trả brand: brand, ngày gửi, mã vận đơn, trạng thái phiếu | Quản kho, PIC chính | Must |
| RPT-04 | Cho mượn | Khoản mượn theo người mượn: đang mượn, quá hạn, đã trả, trả hỏng / mất | Quản kho, PIC chính | Should |
| RPT-05 | Lượt lên sóng theo brand (báo cáo quyền lợi) | Số phiên live có sản phẩm deal của brand được xuất ra studio, theo tháng; dùng làm bằng chứng gửi brand | Super Admin | Should |
| RPT-06 | Xuất nhập theo phiên live | Theo từng phiên: số món xuất, số món nhận lại, số món trả brand, chênh lệch | Super Admin, Quản kho | Should |
| RPT-07 | Báo cáo tháng / quý | Tổng số lượng sản phẩm nhập, xuất, hoàn trả, tồn kho theo tháng và theo quý | Super Admin, Quản kho, PIC chính | Should |

## 7.2. Thông báo

| Mã | Thông báo | Khi nào gửi | Người nhận | Kênh |
|---|---|---|---|---|
| NOTI-01 | Hàng cận date | Kiểm tra mỗi ngày: HSD còn ≤ ngưỡng | PIC chính, PIC phụ (kho mình), Quản kho (cả 3 kho) | Chuông thông báo, popup sau đăng nhập |
| NOTI-02 | Hàng cần trả brand lưu quá hạn | Lưu kho từ 3 tháng (cam), 9 tháng (đỏ), 1 năm (nhắc lại) | Như NOTI-01 | Chuông, popup |
| NOTI-03 | Hàng không cần trả brand lưu quá hạn | Lưu kho từ 3 tháng (cam), 9 tháng (đỏ), 1 năm (nhắc lại) | Như NOTI-01 | Chuông, popup |
| NOTI-04 | Yêu cầu xuất chờ duyệt | Khi có yêu cầu xuất mới | PIC chính của kho | Chuông |
| NOTI-05 | Yêu cầu mượn chờ duyệt | Khi người mượn gửi yêu cầu | Mọi người dùng nội bộ của kho chứa sản phẩm (ai cũng duyệt được) | Chuông |
| NOTI-06 | Kết quả duyệt | Khi có người duyệt / từ chối | Người tạo yêu cầu; người mượn (trên link) | Chuông; trang link |
| NOTI-07 | Nhắc hạn trả | Trước hạn trả theo số ngày cấu hình | Người mượn | Tin nhắn điện thoại / Zalo |
| NOTI-08 | Quá hạn trả | Ngày đầu tiên quá hạn | PIC chính, PIC phụ của kho, Quản kho | Chuông |
| NOTI-09 | Sản phẩm chưa rõ | **Không còn dùng** (chốt 16/12): sản phẩm phải có sẵn mới nhập được | – | – |
| NOTI-10 | Kết quả nhập file | Khi nhập file xong | Super Admin | Trên trang Nhập file |
| NOTI-11 | Hàng về khác số lượng đã xuất | Khi nhận hàng về kho mà số lượng khác lúc xuất | PIC chính, PIC phụ của kho, Quản kho | Chuông |

Nội dung mỗi thông báo gồm: loại, số món / tên sản phẩm, kho, và một nút mở thẳng danh sách đã lọc.
