# 1. Giới thiệu và phạm vi

[← Về mục lục](../../README.md)

## 1.1. Mục đích tài liệu

Tài liệu này là **bản đặc tả yêu cầu chi tiết** của hệ thống quản lý kho hàng mẫu Kho BK (ứng dụng SampleFlow). Tài liệu dùng để:

- **Đội phát triển (dev)** biết chính xác hệ thống phải làm gì, dữ liệu gồm những gì và các quy tắc phải tuân theo.
- **Đội kiểm thử (tester)** viết kịch bản kiểm thử dựa trên các tiêu chí chấp nhận.
- **Khách hàng (BK)** đối chiếu, duyệt và nghiệm thu.

Người mới muốn hiểu nhanh hệ thống nên đọc **bản tóm tắt** trước ([docs/tom-tat](../tom-tat/01-tong-quan.md)).

## 1.2. Cách đọc mã trong tài liệu

| Tiền tố | Ý nghĩa | Ví dụ |
|---|---|---|
| **FR-xx** | Yêu cầu chức năng: hệ thống phải làm được gì | FR-15: Super Admin tải lên một file shop + PIC + deal list |
| **BR-xx** | Quy tắc nghiệp vụ: điều luôn phải đúng, bất kể chức năng nào | BR-03: mỗi kho có đúng một PIC chính |
| **UC-xx** | Ca sử dụng: một quy trình từ đầu đến cuối, gồm luồng chính và các luồng ngoại lệ | UC-03: Nhận hàng và nhập kho |
| **NFR-xx** | Yêu cầu phi chức năng: tốc độ, bảo mật, thiết bị, độ tin cậy | NFR-04: link mượn có hạn dùng và thu hồi được |
| **SCR-xx** | Màn hình | SCR-A05: trang Nhập file (ADMIN) |
| **RPT-xx / NOTI-xx** | Báo cáo / thông báo | NOTI-01: cảnh báo hàng cận date |
| **ISS-xx** | Vấn đề còn mở cần khách hàng chốt | ISS-06: cách trả brand ngay sau Live Mega |

**Mức ưu tiên** dùng phương pháp MoSCoW:

- **Must (Bắt buộc):** phải có trong bản đầu tiên, thiếu thì hệ thống không dùng được.
- **Should (Nên có):** quan trọng, nên có trong bản đầu nếu kịp; nếu chưa kịp thì có cách làm tạm.
- **Could (Có thể có):** có thì tốt, làm ở giai đoạn sau.
- **Won't (Chưa làm lần này):** đã được nhắc tới nhưng không làm trong giai đoạn này.

## 1.3. Bối cảnh

BK nhận **hàng mẫu (sample)** từ các brand để phục vụ livestream bán hàng trên Shopee và TikTok, các sự kiện và minigame của team Diệp Lê, và cho KOL / KOC mượn để làm nội dung. Trước đây hàng được quản lý bằng KiotViet và các file Excel thủ công, gây ra các vấn đề:

- Nhập hàng bằng tay nên sai, thiếu.
- Không biết món hàng đang nằm ở đâu, ai đang giữ.
- Khó đối chiếu số hàng lấy đi live và số hàng trả về.
- Không theo dõi được hàng cho mượn và hạn trả.
- Không biết hàng nào sắp hết hạn, hàng nào nằm kho quá lâu.

Hệ thống mới quản lý **từng món hàng bằng tem RFID**, phân quyền theo shop và kho, ghi lịch sử mọi thay đổi và tự cảnh báo khi cần xử lý.

## 1.4. Phạm vi (trong phạm vi)

| # | Nhóm chức năng | Ghi chú |
|---|---|---|
| 1 | Đăng nhập, tài khoản, phân quyền theo vai trò và kho | |
| 2 | Thiết lập kho, tầng, studio, máy quét, danh mục, cấu hình | Trên trang ADMIN |
| 3 | Nhập file shop + PIC + deal list | Chỉ Super Admin |
| 4 | Quản lý shop, sản phẩm, thương hiệu | |
| 5 | Nhận hàng, dán tem, gán thẻ, nhập thông tin từng món | Trên SampleFlow |
| 6 | Tồn kho lưu trữ cho hàng không có trong deal list | Không dán tem, quản lý theo số lượng |
| 7 | Xuất hàng đi Live Mega, Live Daily, nhận lại sau live, luân chuyển giữa các studio | |
| 8 | Xuất hàng cho Event / Minigame | |
| 9 | Cho KOL / KOC mượn qua link riêng | |
| 10 | Phiếu gửi hàng (trả brand, event, cho mượn ở xa) | |
| 11 | Cảnh báo cận date, lưu kho quá hạn; trả brand hoặc thanh lý | |
| 12 | Tra cứu hàng, lịch sử từng món, nhật ký chỉnh sửa | |
| 13 | Trang tổng quan, báo cáo cơ bản, xuất Excel | |

## 1.5. Ngoài phạm vi (chưa làm lần này)

| # | Nội dung | Lý do |
|---|---|---|
| 1 | Kho riêng của team Diệp Lê (hàng tự mua như giấy gói quà) trên ứng dụng của Diệp Lê | Thuộc hệ thống khác; ranh giới đang chờ chốt (ISS-10) |
| 2 | Đối chiếu tự động với dữ liệu TikTok / Shopee qua API | Giai đoạn sau, nếu có quyền truy cập API đối tác |
| 3 | Luồng event của ứng dụng Diệp Lê (đăng ký, AI duyệt, quay thưởng) | Thuộc dự án ứng dụng Diệp Lê, không thuộc kho |
| 4 | Chuyển dữ liệu hàng cũ từ KiotViet | Chờ chốt (ISS-04) |
| 5 | Kiểm kê định kỳ | Giữ để tham khảo, mức ưu tiên Could |

## 1.6. Các bên liên quan

| Bên liên quan | Người | Vai trò trong dự án | Quan tâm chính |
|---|---|---|---|
| Super Admin | Anh Minh | Người dùng chính trang ADMIN, người ra quyết định nghiệp vụ | Dữ liệu shop, PIC, deal list đúng; cấu hình đúng |
| Quản kho | Chị Phụng | Giám sát cả 3 kho | Thấy tồn cả 3 kho, cảnh báo cận date |
| PIC chính | Lucky, Min, Mít | Phụ trách mỗi kho | Duyệt xuất, quyết định trả brand / thanh lý |
| PIC phụ | Nhân viên các kho (Thảo, Ngân, Hân, Thy, Đức, Uyên, Lê Duy, Trang, Trân, Khang…) | Người dùng hằng ngày | Nhận hàng nhanh, dán tem, nhập liệu ít thao tác |
| Người mượn | KOL, KOC, host, team social | Mượn hàng | Gửi yêu cầu dễ, biết hạn trả |
| Team Diệp Lê | | Nhận hàng event / minigame | Nhận đúng quà, có mã vận đơn |
| Brand | | Gửi hàng, nhận lại hàng | Hàng được dùng đúng, trả đúng hạn, có báo cáo quyền lợi |
| Đội phát triển | | Xây dựng hệ thống | Yêu cầu rõ ràng, có tiêu chí chấp nhận |
| BA | | Viết và duy trì tài liệu | |

## 1.7. Giả định

- Mỗi món hàng thật được dán đúng **một tem RFID**; tem không bị dùng lại cho món khác.
- Mỗi kho có **một máy quét RFID cầm tay** kết nối được với hệ thống.
- Người dùng nội bộ có máy tính hoặc điện thoại có trình duyệt và internet.
- Người mượn có điện thoại và Zalo để nhận link và tin nhắc hạn.
- Dữ liệu sản phẩm gốc được cung cấp dưới dạng file đã chuẩn hoá từ dữ liệu Shopee (có mã canonical).
- Danh sách shop và PIC được BK cập nhật và gửi theo định kỳ.

## 1.8. Ràng buộc

- Chỉ **Super Admin** được nhập file; PIC chính và PIC phụ không nhập file.
- Phân quyền **theo Shop ID**, không theo brand.
- Dùng chung **một máy chủ, một cơ sở dữ liệu** cho trang ADMIN, SampleFlow và link mượn.
- Giao diện bằng **tiếng Việt**.

## 1.9. Phụ thuộc

- File dữ liệu sản phẩm Shopee đã chuẩn hoá (có `canonical_product_uid`).
- File danh sách shop và PIC (dạng mm_shop_info_PIC).
- Deal list của từng phiên live.
- Thiết bị máy quét RFID (đang dùng CHAINWAY C5) và phần mềm trên máy gửi được dữ liệu lên hệ thống.
- Kênh gửi tin nhắn (Zalo OA / ZNS) cho chức năng nhắc hạn trả.

## 1.10. Thuật ngữ

| Thuật ngữ | Giải thích |
|---|---|
| Sample / hàng mẫu | Sản phẩm brand gửi cho BK để dùng trong live, event, cho mượn; không bán |
| RFID | Công nghệ nhận diện bằng sóng radio; máy quét đọc được nhiều tem cùng lúc từ khoảng cách gần |
| Tem RFID | Nhãn dán trên món hàng, chứa chip RFID |
| EPC | Mã duy nhất ghi trong tem RFID, dùng làm định danh của một món hàng |
| Mẫu sản phẩm | Một loại hàng (ví dụ một màu son cụ thể); có thể có nhiều món hàng thật |
| Đơn vị hàng | Một món hàng thật, gắn với một EPC |
| Gán thẻ | Gắn một EPC vào một mẫu sản phẩm và nhập thông tin riêng của món hàng |
| Shop ID / Item ID / Model ID | Mã shop, mã sản phẩm và mã biến thể trên Shopee |
| Mã canonical | Mã sản phẩm gốc sau khi chuẩn hoá dữ liệu Shopee; nhiều Item ID có thể cùng một mã canonical |
| Deal list | Danh sách sản phẩm và giá của một phiên live |
| PIC | Người phụ trách (Person In Charge) |
| PIC chính | Người phụ trách chính của một kho |
| PIC phụ | Người phụ trách một nhóm shop trong kho, nhận hàng chính |
| Live Mega | Phiên live lớn vào ngày đôi, đầu tháng, cuối tháng, ngày 15 |
| Live Daily | Phiên live hằng ngày |
| Studio | Phòng livestream (ST2, ST3, ST5) |
| HSD | Hạn sử dụng |
| PAO | Thời hạn dùng sau khi mở (Period After Opening) |
| Cận date | Hàng sắp hết hạn sử dụng |
| Thanh lý | Xử lý hàng không dùng nữa, đưa ra khỏi kho |
| Tồn kho lưu trữ | Hàng không có trong deal list, không dán tem, quản lý theo số lượng |
| Link mượn | Đường link riêng cho từng người mượn, không cần tài khoản |
| Mã vận đơn | Mã đơn của đơn vị vận chuyển khi gửi hàng |
