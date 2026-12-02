# Kho BK HUB

Tài liệu mô tả **hệ thống quản lý kho hàng mẫu Kho BK** (ứng dụng **SampleFlow**) theo thiết kế đang được chốt hiện tại.

Bộ tài liệu này chỉ mô tả hệ thống **như hiện tại**. Các phương án cũ đã được thay thế không được đưa vào đây.

## Nguồn tổng hợp

Nội dung được tổng hợp từ các tài liệu trong thư mục dự án Kho BK, lấy bản mới nhất làm chuẩn:

- **note câu hỏi.docx** (20/11/2026): bộ câu hỏi phỏng vấn và các câu trả lời đã chốt về phân quyền, vị trí, nhập kho, xuất kho, hạn sử dụng.
- **kho BK.docx** (18/11/2026): nguồn dữ liệu và danh sách trường của Mẫu sản phẩm và Đơn vị hàng.
- **Cấu trúc quản lý kho.xlsx** và **mm_shop_info_PIC.csv** (18/11/2026): cấu trúc dữ liệu sản phẩm và danh sách shop gắn với kho, người phụ trách.
- **Shopee_VN_6_nganh_cap1_cap2.pdf**: cây danh mục ngành hàng dùng chung.
- **DL.docx** (19/11/2026): ghi chú về luồng Event và Minigame của team Diệp Lê.
- Các quyết định được chốt thêm khi thiết kế ERD và user flow (ERD_Kho_BK.drawio, User_flow_Kho_BK.drawio, Tu_dien_du_lieu_ERD_Kho_BK.docx).

## Mục lục

| # | Tài liệu | Nội dung |
|---|---|---|
| 1 | [Tổng quan hệ thống](docs/01-tong-quan.md) | Hệ thống dùng để làm gì, gồm những phần nào, ai sử dụng |
| 2 | [Tổ chức kho và vị trí](docs/02-kho-va-vi-tri.md) | Tòa, tầng, 3 kho, studio live, khu nhận hàng |
| 3 | [Vai trò và phân quyền](docs/03-vai-tro-va-phan-quyen.md) | Super Admin, Quản kho, PIC chính, PIC phụ, KOL; phân quyền theo Shop ID |
| 4 | [Dữ liệu của hệ thống](docs/04-du-lieu.md) | Shop, Mẫu sản phẩm, Đơn vị hàng, danh mục, nguồn dữ liệu và quy tắc nhập |
| 5 | [Các quy trình nghiệp vụ](docs/05-quy-trinh.md) | Thiết lập, nhập dữ liệu, nhận hàng, xuất live, event, cho mượn, trả brand, cận date, kiểm kê |
| 6 | [Trạng thái, cảnh báo và lịch sử](docs/06-trang-thai-canh-bao-lich-su.md) | Trạng thái của món hàng, ngưỡng cảnh báo, nhật ký thay đổi |
| 7 | [Các điểm còn chờ chốt](docs/07-diem-can-chot.md) | Những câu hỏi nghiệp vụ chưa có câu trả lời cuối cùng |

Bản Word của toàn bộ báo cáo nằm trong thư mục [bao-cao](bao-cao/).

## Tóm tắt nhanh

Kho BK là kho **hàng mẫu (sample)** do các brand gửi để phục vụ livestream, sự kiện, minigame và cho KOL mượn. Mỗi món hàng thật được dán **một tem RFID riêng** để hệ thống biết chính xác món đó đang ở đâu, ai đang giữ, đang được dùng cho việc gì và còn hạn sử dụng bao lâu.

- Có **3 kho**: LUCKY và MIN ở Lầu 6, MIT ở Lầu G. Hàng từ brand về tầng Trệt trước. Có **3 phòng live** là ST2, ST3, ST5.
- **Phân quyền theo Shop ID**: mỗi shop thuộc một kho; người của kho nào chỉ thấy dữ liệu của kho đó.
- **Super Admin** nhập danh sách shop, người phụ trách và deal list cho từng phiên live. **PIC phụ** nhận hàng, dán tem, nhập thông tin. **PIC chính** duyệt xuất kho và duyệt cho mượn. **Quản kho** theo dõi cả 3 kho. **KOL** tự gửi yêu cầu mượn qua một đường link riêng.
- Hệ thống tự **cảnh báo** hàng sắp hết hạn (còn 90 ngày trở xuống) và hàng lưu kho quá 3 tháng, để PIC chính quyết định trả brand hoặc thanh lý.
