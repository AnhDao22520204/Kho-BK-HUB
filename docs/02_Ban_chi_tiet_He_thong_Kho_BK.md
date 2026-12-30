# Hệ thống Kho BK – Bản chi tiết

Hệ thống quản lý kho hàng mẫu SampleFlow · thiết kế hiện tại · phiên bản 1.4 · cập nhật 23/12/2026

- [Giới thiệu](#giới-thiệu)
- [1. Giới thiệu và phạm vi](#1-giới-thiệu-và-phạm-vi)
- [2. Yêu cầu chức năng](#2-yêu-cầu-chức-năng)
- [3. Quy tắc nghiệp vụ](#3-quy-tắc-nghiệp-vụ)
- [4. Ca sử dụng (quy trình chi tiết kèm luồng ngoại lệ)](#4-ca-sử-dụng-quy-trình-chi-tiết-kèm-luồng-ngoại-lệ)
- [5. Mô hình dữ liệu](#5-mô-hình-dữ-liệu)
- [6. Đặc tả màn hình](#6-đặc-tả-màn-hình)
- [7. Báo cáo và thông báo](#7-báo-cáo-và-thông-báo)
- [8. Yêu cầu phi chức năng](#8-yêu-cầu-phi-chức-năng)
- [9. Ma trận truy vết](#9-ma-trận-truy-vết)
- [Danh sách vấn đề mở (ISS)](#danh-sách-vấn-đề-mở-iss)

# Giới thiệu

Tài liệu mô tả **hệ thống quản lý kho hàng mẫu Kho BK** (ứng dụng **SampleFlow**) theo thiết kế đang được chốt hiện tại. Các phương án cũ đã được thay thế không được đưa vào đây.

### Kiểm soát tài liệu

| Mục | Nội dung |
|---|---|
| Tên tài liệu | Đặc tả hệ thống Kho BK (SampleFlow) |
| Phiên bản | 1.4 |
| Ngày cập nhật | 23/12/2026 |
| Người soạn | BA dự án Kho BK |
| Người duyệt | (chờ điền) |
| Trạng thái | Bản nháp chờ duyệt |

**Lịch sử thay đổi**

| Phiên bản | Ngày | Thay đổi |
|---|---|---|
| 1.0 | 01/12/2026 | Bản tóm tắt 7 trang, tổng hợp từ tài liệu dự án |
| 1.1 | 02/12/2026 | Thêm bản chi tiết: phạm vi, yêu cầu chức năng có tiêu chí nghiệm thu, quy tắc nghiệp vụ, ca sử dụng, mô hình dữ liệu, màn hình, báo cáo và thông báo, phi chức năng, ma trận truy vết, danh sách vấn đề mở |
| 1.2 | 14/12/2026 | Cập nhật theo buổi demo 04/12 (đã chốt): thẻ chung cho sản phẩm lớn và mã con tự sinh, lưu giờ nhập, hàng trả brand / event nhập tay không dán tem, quà minigame không nhập kho BK, ai cũng duyệt được phiếu mượn, ảnh gửi shipper bắt buộc, cảnh báo lưu kho 3 / 9 / 12 tháng, báo cáo tháng và quý, tab Tồn kho · Vận chuyển · Đang ở Studio trên Tổng quan, danh sách mục đích sử dụng. Thêm FR-44, FR-45, BR-29 → BR-32, RPT-07, SCR-S13, SCR-S14, ISS-18 → ISS-21. Hai bản gộp đã dựng lại theo bản này (từ 14/12 là file Markdown trong `docs/`, bỏ thư mục `bao-cao/` và file Word). Thêm bộ kịch bản kiểm thử BK HUB theo từng tài khoản (bắt đầu với Admin) |
| 1.3 | 14/12/2026 | Quyền duyệt phiếu mượn: **mọi tài khoản** (Super Admin, Quản kho, PIC chính, PIC phụ) đều duyệt được, trong phạm vi kho mình xem được. Sửa bảng phân quyền, vai trò, ca sử dụng, thông báo và prototype trang Admin cho khớp |
| 1.4 | 15/12/2026 | Chốt quy tắc RFID chung (1 nhóm = 1 thẻ): hết hạn sớm xuất trước, nhóm hết hàng vẫn giữ thẻ, mã món con dạng `SP-0301-01`. Thêm BR-33. Ngày 16/12 chốt thêm: xét trùng sản phẩm chỉ theo mã canonical, dòng thiếu mã thì báo lỗi (21/12 đổi: để trống mã vẫn nhập được); PIC phụ quản lý chung mọi shop của PIC chính. Ngày 17/12 rà lại ma trận truy vết và ca sử dụng cho khớp các quy tắc đã chốt. Ngày 22/12 chốt form Gắn thẻ có 3 lựa chọn: Thẻ riêng, Thẻ chung, Không thẻ (FR-18). Ngày 23/12 cập nhật giao diện điện thoại của form Gắn thẻ và chi tiết nhóm (FR-19); thêm 4 bảng cho thẻ chung vào mô hình dữ liệu và ERD. Ngày 28/12 chốt lại: trùng sản phẩm là trùng cả Item ID lẫn mã canonical, vì một mã canonical có thể có nhiều Item ID (BR-09) |

Bản này dành cho đội phát triển, kiểm thử và người duyệt nghiệp vụ. Người mới nên đọc **Bản tóm tắt** ([01_Ban_tom_tat_He_thong_Kho_BK.md](01_Ban_tom_tat_He_thong_Kho_BK.md)) trước.

---

# 1. Giới thiệu và phạm vi


## 1.1. Mục đích tài liệu

Tài liệu này là **bản đặc tả yêu cầu chi tiết** của hệ thống quản lý kho hàng mẫu Kho BK (ứng dụng SampleFlow). Tài liệu dùng để:

- **Đội phát triển (dev)** biết chính xác hệ thống phải làm gì, dữ liệu gồm những gì và các quy tắc phải tuân theo.
- **Đội kiểm thử (tester)** viết kịch bản kiểm thử dựa trên các tiêu chí chấp nhận.
- **Khách hàng (BK)** đối chiếu, duyệt và nghiệm thu.

Người mới muốn hiểu nhanh hệ thống nên đọc **bản tóm tắt** trước ([docs/tom-tat](tom-tat/01-tong-quan.md)).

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

BK nhận **hàng mẫu (sample)** từ các brand để phục vụ livestream bán hàng trên Shopee và TikTok, các sự kiện và minigame của team Event, và cho KOL / KOC mượn để làm nội dung. Trước đây hàng được quản lý bằng KiotViet và các file Excel thủ công, gây ra các vấn đề:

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
| 1 | Kho riêng của team Event (hàng tự mua như giấy gói quà) trên ứng dụng của team Event | Thuộc hệ thống khác; ranh giới đang chờ chốt (ISS-10) |
| 2 | Đối chiếu tự động với dữ liệu TikTok / Shopee qua API | Giai đoạn sau, nếu có quyền truy cập API đối tác |
| 3 | Luồng event trong ứng dụng riêng của team Event (đăng ký, AI duyệt, quay thưởng) | Thuộc dự án khác, không thuộc kho |
| 4 | Chuyển dữ liệu hàng cũ từ KiotViet | Chờ chốt (ISS-04) |
| 5 | Kiểm kê định kỳ | Giữ để tham khảo, mức ưu tiên Could |

## 1.6. Các bên liên quan

| Bên liên quan | Vai trò trong dự án | Quan tâm chính |
|---|---|---|
| Super Admin | Người dùng chính trang ADMIN, người ra quyết định nghiệp vụ | Dữ liệu shop, PIC, deal list đúng; cấu hình đúng |
| Quản kho | Giám sát cả 3 kho | Thấy tồn cả 3 kho, cảnh báo cận date |
| PIC chính | Phụ trách mỗi kho | Duyệt xuất, quyết định trả brand / thanh lý |
| PIC phụ | Người dùng hằng ngày | Nhận hàng nhanh, dán tem, nhập liệu ít thao tác |
| Người mượn | Mượn hàng | Gửi yêu cầu dễ, biết hạn trả |
| Team Event | Nhận hàng event / minigame | Nhận đúng quà, có mã vận đơn |
| Brand | Gửi hàng, nhận lại hàng | Hàng được dùng đúng, trả đúng hạn, có báo cáo quyền lợi |
| Đội phát triển | Xây dựng hệ thống | Yêu cầu rõ ràng, có tiêu chí chấp nhận |
| BA | Viết và duy trì tài liệu | |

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
| Mã canonical | Mã sản phẩm gốc sau khi chuẩn hoá dữ liệu Shopee; nhiều Item ID có thể cùng một mã canonical. Không phải khoá riêng của từng Item ID: khi nhập file, trùng cả Item ID lẫn mã canonical mới là trùng sản phẩm |
| Deal list | Danh sách sản phẩm và giá của một phiên live |
| PIC | Người phụ trách (Person In Charge) |
| PIC chính | Người phụ trách chính của một kho |
| PIC phụ | Người trong nhóm của PIC chính, quản lý chung mọi shop của PIC chính, nhận hàng chính |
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


---

# 2. Yêu cầu chức năng


Mỗi yêu cầu gồm: mô tả, người dùng, mức ưu tiên, màn hình và quy tắc liên quan, và **tiêu chí chấp nhận** viết theo dạng "Khi … thì …". Tester dùng tiêu chí chấp nhận để viết kịch bản kiểm thử; khách hàng dùng để nghiệm thu.

## Bảng tổng hợp

| Mã | Tên yêu cầu | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-01 | Đăng nhập bằng email và mật khẩu | Mọi người dùng nội bộ | Must |
| FR-02 | Chuyển đến đúng trang theo vai trò sau khi đăng nhập | Mọi người dùng nội bộ | Must |
| FR-03 | Quên mật khẩu / đặt lại mật khẩu | Mọi người dùng nội bộ | Must |
| FR-04 | Tạo, sửa, khoá tài khoản; gắn vai trò và kho | Super Admin | Must |
| FR-05 | Tạo, sửa, xoá kho; gắn PIC chính và PIC phụ | Super Admin | Must |
| FR-06 | Khai báo khu nhận hàng và studio | Super Admin | Must |
| FR-07 | Đăng ký máy quét theo kho | Super Admin | Must |
| FR-08 | Quản lý danh mục dùng chung | Super Admin | Must |
| FR-09 | Cấu hình ngưỡng cảnh báo và giới hạn mượn | Super Admin | Must |
| FR-10 | Tải lên file shop + PIC + deal list | Super Admin | Must |
| FR-11 | Xem trước kết quả nhập trước khi ghi | Super Admin | Must |
| FR-12 | Ghi đè dữ liệu trùng, lưu file gốc và lịch sử nhập | Super Admin | Must |
| FR-13 | Gắn file nhập với phiên live | Super Admin | Should |
| FR-14 | Quản lý shop: kho, PIC chính, lọc shop chưa có PIC chính | Super Admin, Quản kho | Must |
| FR-15 | Quản lý sản phẩm: xem, lọc thiếu thông tin, sửa, đánh dấu cần trả brand | Super Admin, Quản kho, PIC | Must |
| FR-16 | Quản lý thương hiệu: tìm kiếm, đổi tên, gộp trùng | Super Admin | Should |
| FR-17 | Nhận mã tem từ máy quét vào danh sách chờ gán | PIC phụ, PIC chính, Quản kho | Must |
| FR-18 | Gán thẻ vào sản phẩm (một hoặc nhiều tem cùng lúc) | PIC phụ, PIC chính, Quản kho | Must |
| FR-19 | Nhập thông tin riêng của từng món hàng | PIC phụ, PIC chính, Quản kho | Must |
| FR-20 | Chụp và lưu ảnh món hàng khi nhận | PIC phụ | Should |
| FR-21 | Tồn kho lưu trữ cho hàng không có trong deal list | PIC phụ, Quản kho | Must |
| FR-22 | Tạo yêu cầu xuất hàng đi live | PIC phụ, Quản kho | Must |
| FR-23 | PIC chính duyệt hoặc từ chối yêu cầu xuất | PIC chính | Must |
| FR-24 | Soạn hàng, quét xuất, chọn mục đích và studio | PIC phụ, Quản kho | Must |
| FR-25 | Nhận lại hàng sau live, ghi tình trạng | PIC phụ, Quản kho | Must |
| FR-26 | Chuyển hàng giữa các studio (Live Daily) | PIC phụ, Quản kho | Must |
| FR-27 | Xuất hàng cho Event / Minigame | PIC phụ, PIC chính | Must |
| FR-28 | Tạo và quản lý link mượn riêng cho từng người mượn | Super Admin, Quản kho, PIC | Must |
| FR-29 | Người mượn gửi yêu cầu mượn qua link | KOL / KOC | Must |
| FR-30 | Duyệt yêu cầu mượn | Mọi người dùng nội bộ | Must |
| FR-31 | Bàn giao hàng cho mượn, ký nhận, ảnh và biên bản | PIC phụ, Quản kho | Must |
| FR-32 | Nhắc hạn trả và cảnh báo quá hạn | Hệ thống | Must |
| FR-33 | Nhận hàng trả từ người mượn | PIC phụ, Quản kho | Must |
| FR-34 | Phiếu vận chuyển (trả brand, event, gửi người mượn, chuyển kho) | PIC phụ, Quản kho | Must |
| FR-35 | Kiểm tra cận date và lưu kho quá hạn mỗi ngày | Hệ thống | Must |
| FR-36 | Thông báo và popup cảnh báo theo phạm vi kho | Hệ thống | Must |
| FR-37 | Xử lý hàng cảnh báo: trả brand hoặc thanh lý | PIC chính; PIC phụ (thanh lý, tiêu hủy) | Must |
| FR-38 | Tra cứu hàng | Mọi người dùng nội bộ | Must |
| FR-39 | Lịch sử (hành trình) của từng món hàng | Mọi người dùng nội bộ | Must |
| FR-40 | Nhật ký chỉnh sửa dữ liệu (cũ → mới) | Super Admin, Quản kho | Must |
| FR-41 | Trang tổng quan | Mọi người dùng nội bộ | Should |
| FR-42 | Báo cáo và xuất Excel | Super Admin, Quản kho, PIC chính | Should |
| FR-43 | Kiểm kê | PIC, Quản kho | Could |
| FR-44 | Trang Tồn kho: số lượng luôn cập nhật, biến động theo kỳ, đối soát, nhật ký ra / vào kho | Quản kho, PIC | Should |
| FR-45 | Báo cáo theo tháng và theo quý | Super Admin, Quản kho, PIC chính | Should |

---

## 2.1. Đăng nhập và tài khoản

### FR-01 · Đăng nhập bằng email và mật khẩu (Must)
**Người dùng:** mọi người dùng nội bộ · **Màn hình:** SCR-01

Người dùng nhập email và mật khẩu để vào hệ thống. Chỉ người được Super Admin tạo hoặc mời mới có tài khoản.

**Tiêu chí chấp nhận:**
- Khi nhập đúng email và mật khẩu của tài khoản đang hoạt động, thì người dùng vào được hệ thống.
- Khi nhập sai email hoặc mật khẩu, thì hệ thống báo "Email hoặc mật khẩu không đúng" và không cho vào.
- Khi tài khoản đã bị khoá, thì hệ thống báo "Tài khoản đã bị khoá" và không cho vào.

### FR-02 · Chuyển đến đúng trang theo vai trò (Must)
**Người dùng:** mọi người dùng nội bộ · **Quy tắc:** BR-01, BR-02

**Tiêu chí chấp nhận:**
- Khi Super Admin đăng nhập, thì hệ thống mở trang ADMIN.
- Khi Quản kho đăng nhập, thì hệ thống mở trang SampleFlow với phần tổng quan của cả 3 kho.
- Khi PIC chính hoặc PIC phụ đăng nhập, thì hệ thống mở trang SampleFlow chỉ với dữ liệu của kho mình.
- Khi người dùng gõ đường dẫn của trang không thuộc quyền mình, thì hệ thống chặn và chuyển về trang của mình.

### FR-03 · Quên mật khẩu, đặt lại mật khẩu (Must)
**Người dùng:** mọi người dùng nội bộ · **Màn hình:** SCR-01

**Tiêu chí chấp nhận:**
- Khi người dùng chọn "Quên mật khẩu" và nhập email đã đăng ký, thì hệ thống gửi link đặt lại mật khẩu tới email đó.
- Khi Super Admin bấm "Gửi lại mật khẩu" cho một tài khoản, thì người đó nhận được link đặt lại.
- Link đặt lại chỉ dùng được một lần và hết hạn sau thời gian cấu hình.

### FR-04 · Tạo, sửa, khoá tài khoản (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A03 · **Quy tắc:** BR-03, BR-04, BR-21

Super Admin tạo tài khoản (hoặc gửi lời mời), chọn vai trò và kho; sửa thông tin; khoá hoặc mở khoá.

**Tiêu chí chấp nhận:**
- Khi tạo tài khoản PIC chính hoặc PIC phụ mà không chọn kho, thì hệ thống không cho lưu và báo "Chọn kho cho tài khoản này".
- Khi gắn PIC chính cho một kho đã có PIC chính, thì hệ thống không cho lưu và báo kho đã có PIC chính.
- Khi đổi vai trò của một người, thì hệ thống hỏi xác nhận trước khi lưu và ghi vào nhật ký.
- Khi khoá một tài khoản, thì người đó không đăng nhập được nữa; dữ liệu và lịch sử của họ vẫn giữ nguyên.
- Danh sách tài khoản có tìm kiếm, lọc theo vai trò và theo kho, hiện trạng thái và lần đăng nhập gần nhất.

## 2.2. Thiết lập kho, danh mục, cấu hình

### FR-05 · Tạo, sửa, xoá kho (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A02 · **Quy tắc:** BR-03, BR-05, BR-06

Mỗi kho gồm: tòa, tầng, tên kho, PIC chính, các PIC phụ. Mã kho do hệ thống tự sinh.

**Tiêu chí chấp nhận:**
- Khi tạo kho thiếu tòa, tầng, tên kho hoặc PIC chính, thì hệ thống không cho lưu.
- Khi tên kho trùng với kho đã có (không phân biệt hoa thường), thì hệ thống báo "Tên kho đã tồn tại".
- Ô PIC chính chỉ liệt kê tài khoản vai trò PIC chính (Thủ kho); ô PIC phụ chỉ liệt kê tài khoản vai trò PIC phụ (Nhân viên kho) và chọn được nhiều người.
- Khi bỏ một PIC phụ khỏi kho, thì người đó không còn thấy shop nào của kho; các shop vẫn do PIC chính và các PIC phụ còn lại quản lý chung (chốt 16/12/2026).
- Khi xoá một kho còn shop, còn người hoặc còn máy quét, thì hệ thống chặn và cho biết còn bao nhiêu shop, người, máy.
- Khi xoá kho đủ điều kiện, thì người dùng phải gõ lại tên kho để xác nhận.
- Bấm vào một kho thì mở trang chi tiết kho: số shop, số sản phẩm, số món trong kho, PIC chính, danh sách PIC phụ, máy quét, danh sách shop có tìm kiếm và phân trang.

### FR-06 · Khai báo khu nhận hàng và studio (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A02 · **Quy tắc:** BR-05

**Tiêu chí chấp nhận:**
- Super Admin khai báo được tầng Trệt là khu nhận hàng.
- Super Admin thêm, sửa, ẩn, xoá được studio (mã, tên, tầng); mặc định có ST2 (Lầu 2), ST3 (Lầu 3), ST5 (Lầu 5).
- Khi xoá studio còn hàng đang ở đó, thì hệ thống chặn.
- Studio đã ẩn không xuất hiện khi chọn studio để xuất hàng.

### FR-07 · Đăng ký máy quét (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A02 · **Quy tắc:** BR-07

**Tiêu chí chấp nhận:**
- Mỗi máy quét được gắn với một kho.
- Super Admin cấp lại token hoặc tạm khoá được một máy.
- Khi máy gửi mã tem lên, hệ thống biết tem được quét ở kho nào và do ai quét.
- Có lịch sử các lượt quét của từng máy: thời điểm, người quét, số tem đọc được, số tem khớp và không xác định.

### FR-08 · Quản lý danh mục dùng chung (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A04

Các danh mục: ngành hàng (ngành, cấp 1, cấp 2), đơn vị tính, mục đích, tình trạng khi nhận, tình trạng khi trả về, lý do rời kho, loại người mượn.

**Tiêu chí chấp nhận:**
- Super Admin thêm, đổi tên, sắp xếp, ẩn được từng giá trị.
- Đổi tên một giá trị thì mọi nơi đang dùng giá trị đó hiển thị tên mới.
- Giá trị đã ẩn không còn được chọn cho dữ liệu mới nhưng dữ liệu cũ vẫn giữ.
- Có thể đánh dấu "bắt buộc ghi chú" cho một tình trạng (ví dụ Hư hỏng, Đã dùng).

### FR-09 · Cấu hình ngưỡng cảnh báo và giới hạn mượn (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A04 · **Quy tắc:** BR-17, BR-18, BR-19

**Tiêu chí chấp nhận:**
- Super Admin sửa được: ngưỡng cận date (ngày), thời gian lưu kho tối đa cho hàng cần trả brand và không cần trả brand (tháng), bật / tắt popup, số món tối đa và số ngày tối đa khi mượn.
- Giá trị phải là số lớn hơn 0; nếu không thì báo lỗi.
- Mọi lần đổi cấu hình được ghi vào nhật ký (cũ → mới).
- Mọi trang dùng ngưỡng cận date đều lấy từ cấu hình này, không dùng số cố định.

## 2.3. Nhập dữ liệu

### FR-10 · Tải lên file shop + PIC + deal list (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A05 · **Quy tắc:** BR-08, BR-09, BR-10

Super Admin tải lên **một file** (.xlsx hoặc .csv) gồm danh sách shop, người phụ trách và sản phẩm (deal list) của phiên live.

**Tiêu chí chấp nhận:**
- Hệ thống nhận file .xlsx và .csv.
- Có nút tải file mẫu, ghi rõ cột bắt buộc: Shop ID, Tên shop, Kho, Item ID, Tên sản phẩm, Thương hiệu. Cột tuỳ chọn: mã canonical, phân loại, Model ID, giá gốc, giá deal, đơn vị tính, ngành và danh mục, link, ảnh, cần trả brand.
- Mọi cột trong file mẫu đều được đọc và lưu (không bỏ qua cột phân loại).
- Chỉ tài khoản Super Admin thấy và dùng được chức năng này.

### FR-11 · Xem trước kết quả nhập (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A05

**Tiêu chí chấp nhận:**
- Sau khi tải file, hệ thống hiện số dòng **Tạo mới / Ghi đè / Không đổi / Lỗi** trước khi ghi.
- Dòng ghi đè hiện rõ trường nào đổi, giá trị cũ → mới.
- Dòng lỗi ghi rõ dòng số mấy, cột nào, lý do (thiếu Shop ID, thiếu Item ID, trùng cả Item ID lẫn mã canonical, kho không tồn tại, sai định dạng).
- Chưa ghi gì vào hệ thống cho đến khi Super Admin bấm xác nhận.
- Khi file có dòng lỗi, hệ thống không cho xác nhận; Super Admin sửa file và tải lại.

### FR-12 · Ghi đè dữ liệu trùng, lưu file gốc và lịch sử nhập (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A05 · **Quy tắc:** BR-09, BR-10

**Tiêu chí chấp nhận:**
- Khi một dòng có cùng Item ID và cùng mã canonical với sản phẩm đã có nhưng khác thông tin, thì hệ thống ghi đè bằng dữ liệu của file mới và ghi giá trị cũ vào nhật ký.
- Trùng cả Item ID lẫn mã canonical mới là trùng (chốt lại 28/12/2026). Cùng mã canonical nhưng khác Item ID, hoặc cùng Item ID nhưng khác mã canonical, thì ra 2 sản phẩm, không báo lỗi, không ghi đè nhau.
- Khi một dòng để trống mã canonical, thì vẫn nhập được, không báo lỗi (chốt lại 21/12/2026).
- Khi một dòng để trống mã canonical mà Item ID đã có trên hệ thống, thì cập nhật sản phẩm đó và giữ nguyên mã canonical đang có. Nếu Item ID đang ở nhiều sản phẩm thì báo lỗi dòng đó (chốt 28/12/2026).
- Khi PIC chính của một shop trong file khác với hiện tại, thì hệ thống cập nhật theo file; PIC phụ đi theo PIC chính, không gán riêng từng shop.
- Mọi file gốc đều được lưu; có danh sách lịch sử nhập gồm tên file, người tải, thời gian, số tạo mới / ghi đè / không đổi / lỗi, và nút tải lại file gốc.

### FR-13 · Gắn file nhập với phiên live (Should)
**Người dùng:** Super Admin · **Màn hình:** SCR-A05

**Tiêu chí chấp nhận:**
- Khi tải file, Super Admin chọn phiên live (hoặc tạo phiên mới: tên, loại Mega / Daily, ngày, studio).
- Sản phẩm của file được gắn với phiên live đã chọn; xem được danh sách sản phẩm theo từng phiên.

## 2.4. Shop, sản phẩm, thương hiệu

### FR-14 · Quản lý shop (Must)
**Người dùng:** Super Admin (sửa), Quản kho (xem) · **Màn hình:** SCR-A06 · **Quy tắc:** BR-01, BR-11

**Tiêu chí chấp nhận:**
- Bảng shop có các cột: Shop, Shop ID, Kho, PIC chính, Ngành hàng, Số sản phẩm, Cập nhật lần cuối.
- Lọc được theo kho, theo PIC chính và theo "Chưa có PIC chính"; tìm theo tên shop, Shop ID, PIC.
- Bấm tên shop mở form sửa: kho, PIC chính (tự điền theo kho, chỉ hiển thị), ngành hàng.
- Form thêm shop cho dán nguyên link shop Shopee, hệ thống tự tách lấy Shop ID; báo ngay nếu Shop ID đã tồn tại.
- PIC phụ quản lý chung mọi shop của PIC chính, không gán từng shop cho PIC phụ (chốt 16/12/2026). Thêm hoặc gỡ PIC phụ ở trang Nhân viên thì người đó thấy hoặc mất toàn bộ shop của PIC chính.
- Mọi thay đổi kho và PIC được ghi nhật ký.

### FR-15 · Quản lý sản phẩm (Must)
**Người dùng:** Super Admin, Quản kho, PIC chính, PIC phụ (theo phạm vi kho) · **Màn hình:** SCR-A07, SCR-S05 · **Quy tắc:** BR-12, BR-21

**Tiêu chí chấp nhận:**
- Bảng sản phẩm có: ảnh nhỏ, tên, phân loại, Shop ID, Item ID, thương hiệu, kho, đơn vị tính, giá gốc, giá deal.
- Lọc được theo kho, shop, thương hiệu, ngành, "cần trả brand", "còn thiếu thông tin" (thiếu ảnh, thiếu Item ID, thiếu danh mục).
- Bấm vào một dòng mở trang chi tiết sản phẩm: thông tin, các món hàng thật của sản phẩm, lịch sử chỉnh sửa.
- Form sửa sản phẩm hiện sẵn **đầy đủ** dữ liệu đang có (giá, link, Item ID…); lưu không làm mất dữ liệu ô không sửa.
- Bật / tắt được "Cần trả brand" cho một hoặc nhiều sản phẩm cùng lúc.
- PIC của sản phẩm lấy theo shop; không để trống khi shop đã có PIC.

### FR-16 · Quản lý thương hiệu (Should)
**Người dùng:** Super Admin · **Màn hình:** SCR-A08

**Tiêu chí chấp nhận:**
- Thương hiệu lấy từ cột Thương hiệu của file nhập, không lấy từ tên shop.
- Bảng thương hiệu có: tên, số shop, số sản phẩm, lượt lên sóng theo tháng (có bộ lọc chọn tháng), ô tìm kiếm.
- Có chức năng **gộp**: chọn thương hiệu giữ lại, mọi sản phẩm của thương hiệu bị gộp chuyển sang; ghi nhật ký.
- Khi thêm thương hiệu có tên gần giống thương hiệu đã có, hệ thống gợi ý "Đã có: …".
- Không cho xoá thương hiệu còn sản phẩm.

## 2.5. Nhận hàng và nhập kho

### FR-17 · Nhận mã tem từ máy quét (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S02 · **Quy tắc:** BR-13

**Tiêu chí chấp nhận:**
- Khi máy quét gửi lên tem mới (chưa gắn sản phẩm), tem xuất hiện ở danh sách "Chờ chọn sản phẩm" của kho tương ứng.
- Mỗi dòng hiện: mã EPC, máy quét, người quét, thời gian, ảnh (nếu có).
- Khi tem đã gắn với một món hàng khác, hệ thống không đưa vào danh sách chờ mà báo tem đã được dùng.
- Có thể bỏ qua (không đăng ký) một tem lạ.

### FR-18 · Gán thẻ vào sản phẩm (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S03 · **Quy tắc:** BR-13, BR-14

**Tiêu chí chấp nhận:**
- Chọn một hoặc nhiều tem rồi chọn một sản phẩm; mỗi tem trở thành một món hàng của sản phẩm đó.
- Ô chọn sản phẩm cho tìm theo tên, Item ID, Shop ID; chỉ liệt kê sản phẩm thuộc kho của người dùng (Quản kho thấy cả 3 kho).
- Sau khi chọn sản phẩm, hệ thống tự điền thông tin của mẫu (tên, thương hiệu, shop, giá, ngành, đơn vị tính, PIC) và không cho sửa ở bước này.
- Có thể quét mã vạch để hệ thống tự tìm sản phẩm; nếu sản phẩm chưa có mã vạch, mã vạch vừa quét được lưu cho sản phẩm.
- **Sản phẩm lớn dùng một thẻ chung** (ví dụ một hộp bút chì là một thẻ RFID). Các sản phẩm con bên trong không dán thẻ; mỗi phân loại con có **mã con do hệ thống tự sinh** khi lưu. Hàng nhỏ như son có thể gom thành một nhóm (hộp, túi zip hoặc khay), dán một thẻ cho cả nhóm; các món bên trong quản lý theo số lượng của từng mã con, ví dụ `SP-0301-01`. (BR-29, BR-33)
- **Form Gắn thẻ có 3 lựa chọn ở đầu form** (chốt 22/12/2026):
  - **Thẻ riêng:** 1 món = 1 thẻ. Quét một hoặc nhiều thẻ, các món phải giống nhau.
  - **Thẻ chung:** 1 nhóm (hộp, túi zip, khay) = 1 thẻ. Mỗi nhóm chỉ chứa 1 sản phẩm, nhập nhiều dòng sản phẩm con, mỗi dòng có số lượng, hạn dùng, tình trạng riêng. Quét lại thẻ của nhóm đã có thì thành nhập bổ sung.
  - **Không thẻ:** không dán thẻ, nhập theo số lượng (hàng event, hàng trả brand, hàng không có trong deal list).

### FR-19 · Nhập thông tin riêng của từng món hàng (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S03 · **Quy tắc:** BR-14, BR-15

**Tiêu chí chấp nhận:**
- Form có: phân loại (size / màu), hạn sử dụng (không bắt buộc, chốt 30/12/2026), ngày và **giờ** nhận (bắt buộc, mặc định lúc gán thẻ), mã vận đơn nhận (không bắt buộc), ngày mở bao bì và PAO (khi đã mở), tình trạng khi nhận (mặc định Còn nguyên), ghi chú tình trạng (bắt buộc với tình trạng được đánh dấu), mục đích sử dụng (danh sách theo BR-32).
- **Một form dùng chung cho 3 cách gán thẻ**, chọn bằng 3 nút ở đầu form: *Thẻ riêng* (1 sản phẩm = 1 thẻ), *Thẻ chung* (1 nhóm = 1 thẻ; nhóm là hộp, túi zip hoặc khay), *Không thẻ* (nhập tay, hàng event, hàng trả brand; logic giữ như hiện tại). Đổi nút không làm mất thông tin sản phẩm, nhận hàng, hạn dùng đã nhập.
- Form của **thẻ chung (1 nhóm = 1 thẻ)** giống hệt form thẻ riêng, chỉ khác mục Phân loại: thẻ riêng nhập **một** phân loại; thẻ chung nhập **nhiều** sản phẩm con, mỗi dòng có tên phân loại, số lượng, tình trạng và **ghi chú tình trạng** (bắt buộc khi chọn Đã dùng thử), ít nhất một dòng. Ghi chú tình trạng hiện ở chi tiết nhóm, nhật ký thao tác và file Excel. Vì đã chọn tình trạng ở từng dòng nên form thẻ chung không có mục "Tình trạng nhận". Quét thẻ của nhóm đã có thì thành nhập bổ sung, khu vực lấy theo nhóm. (BR-33)
- Mỗi nhóm chỉ chứa *một sản phẩm*, có thể có nhiều sản phẩm con (màu, size). Quét lại thẻ của nhóm đã có thì form tự điền sản phẩm của nhóm và khóa ô chọn sản phẩm; muốn nhập sản phẩm khác thì dùng nhóm khác, thẻ khác. (BR-33)
- **Thẻ chung và Không thẻ nhập theo dòng.** Mỗi dòng là những món giống hệt nhau, gồm: phân loại, số lượng, HSD (không bắt buộc), tình trạng (chọn được nhiều: Còn nguyên, Đã mở seal, Đã dùng thử, Móp / xước vỏ hộp, Thiếu phụ kiện, Hư hỏng), ghi chú tình trạng (bắt buộc khi có Đã dùng thử), ngày mở bao bì / bóc seal và PAO (không bắt buộc). Cuối mỗi dòng có hàng *Áp dụng cho tất cả* với 2 ô tick: HSD, Ngày mở và PAO; dòng được tick làm gốc, các dòng khác đổi theo, sửa tay ở dòng khác thì ô tick tự bỏ. Đầu mỗi dòng có số thứ tự và mã sản phẩm con; cuối danh sách có tổng *Số lượng* và số *Phân loại*. Tồn kho đếm Còn nguyên và Móp / xước vỏ hộp là nguyên seal, các tình trạng còn lại là đã dùng. Nút *＋ Thêm dòng* ở cuối danh sách mở một dòng trống, chép sẵn HSD và PAO của dòng trước. Khác HSD, tình trạng, ghi chú hoặc ngày mở thì tách dòng, mã sản phẩm con vẫn giữ nguyên. Ví dụ: 3 son đỏ nguyên seal một dòng, 1 son đỏ đã mở một dòng.
- Phần hạn dùng ở mỗi dòng **giữ đúng các trường của form cũ**: Hạn sử dụng; Ngày mở bao bì / bóc seal; Thời hạn sau mở (PAO) nhập số và chọn ngày / tháng / năm. Dòng *Hạn sau mở* tự tính, chỉ hiện khi đã có đủ ngày mở và PAO; nếu HSD tới trước thì lấy HSD. Ví dụ: HSD 24/12/2026, mở 18/12/2026, PAO 2 tháng → Hạn sau mở 24/12/2026. HSD còn từ 90 ngày trở xuống thì hiện cảnh báo số ngày còn lại và nhắc chọn dãy Kho cận date hoặc Kho thanh lý.
- Với hai cách này, mục *Tình trạng nhận* và *Hạn dùng* chung của form được ẩn vì đã nhập ở từng dòng. Không thẻ: đầu form không còn ô *Số lượng*; tổng tự cộng từ các dòng, hiện ở cuối khối Sản phẩm con.
- Ngày giờ nhận, mã vận đơn, khu vực, mục đích sử dụng nhập **một lần cho cả đợt**.
- Danh sách Đơn vị: dòng của nhóm hiện ảnh, *tên sản phẩm* đã chọn lúc gán thẻ, mã EPC, mã nhóm, số sản phẩm con và số món. Nhãn cạnh mã cho biết loại: *EPC* là thẻ riêng, *NHÓM* là thẻ chung, *MÃ TẠO* là không thẻ. Lọc Có thẻ gồm thẻ riêng và nhóm; lọc Không thẻ không có nhóm.
- Bấm dòng của nhóm thì mở thẳng trang chi tiết đơn vị, bố cục như thẻ riêng (định danh, ngành hàng, phụ trách, lịch sử thẻ, các thẻ cùng sản phẩm, khoản mượn, xuất studio, vận chuyển), thêm khối *Sản phẩm con* gồm Đang có và Đợt nhập.
- Trang Đơn vị chỉ có một nút *Gắn thẻ*; nhập hàng không thẻ thì vào form đó rồi chọn *Không thẻ*.
- Đầu form không có tiêu đề *Thẻ từ Web* và câu giới thiệu phiên quét; 3 nút chọn cách gán thẻ nằm trên cùng. Biểu tượng trên dải đen giống biểu tượng của nút đang chọn. Dải đen không có nút *Chọn lại thẻ* và *Quay lại*; muốn thoát thì bấm *Hủy* hoặc mũi tên ở đầu trang.
- Mỗi dòng: trên cùng là mã và chỗ thêm ảnh, dưới là 3 hàng: Phân loại, Số lượng; Tình trạng, Ghi chú tình trạng; HSD, Ngày mở bao bì / bóc seal, PAO.
- Danh sách này tên là *Sản phẩm con*. Mỗi sản phẩm con có chỗ *Thêm ảnh* (không bắt buộc, tối đa 12 ảnh): chụp hoặc chọn nhiều ảnh một lần, bấm ảnh để xem lớn, bấm × để bỏ. Ảnh lưu theo mã sản phẩm con và hiện ở chi tiết nhóm.
- **Album ảnh khi gắn thẻ:** chọn sản phẩm xong, ảnh sản phẩm tự hiện và nằm đầu album. Ảnh người dùng chụp hoặc thêm xếp lần lượt phía sau, xem bằng cách lướt album. Ảnh sản phẩm luôn là ảnh mặc định của đơn vị, ở cả danh sách và trang chi tiết (chốt 29/12/2026).
- Đầu các khối Nhận hàng, Tình trạng nhận, Hạn dùng là biểu tượng, không đánh số.
- Trên điện thoại, Thẻ chung và Không thẻ xếp theo thứ tự: Thông tin sản phẩm, Nhận hàng, Sản phẩm con (kèm Ghi chú). Ô nhập cao 32 đến 36px, chữ 13 đến 13,5px. Có từ 2 dòng sản phẩm con thì mỗi dòng thu thành một dòng tóm tắt (phân loại, số lượng, tình trạng, HSD), bấm vào mới mở; dòng để trống HSD ghi "chưa có HSD". Chọn Không thẻ thì không có dải đen ở đầu form.
- Trên điện thoại, trang chi tiết nhóm có: tên và mã thẻ, số món Trong kho / Ngoài kho, số sản phẩm con; 3 nút Mang ra studio, Cho mượn, Vận chuyển; 4 tab Sản phẩm con, Thông tin, Lịch sử, Phiếu. Đủ chức năng như bản web.
- Trên điện thoại, màn Gắn thẻ dùng menu của app SampleFlow (nền trắng, chia nhóm Kho mẫu, Xuất & mượn, Máy quét, Cài đặt và Công cụ), giống nhau ở web và máy quét. Nhóm Kho mẫu gồm Gắn thẻ, Sản phẩm, Đơn vị, Tra thẻ (chốt 16/12: có Sản phẩm và Đơn vị). Máy quét có đủ 3 nút Thẻ riêng, Thẻ chung, Không thẻ như web (chốt 22/12/2026), xếp thành một hàng rộng bằng nhau ở đầu form. Các trang danh sách trên máy quét: mỗi dòng là một thẻ dọc, bộ lọc nằm trong nút Bộ lọc, thanh thao tác hàng loạt chỉ hiện khi đã chọn. Mọi trang máy quét có thanh điều hướng tối ở đáy gồm 5 mục: Gắn thẻ, Xuất studio, Tra thẻ (nút tròn ở giữa), Khoản mượn, Vận chuyển (chốt 16/12); vì vậy trang Đơn vị trên máy quét không có nút Gắn thẻ riêng.
- Thông tin sản phẩm xếp theo hàng: Tên sản phẩm; Mã canonical, Thương hiệu, Đơn vị tính; Ngành, Danh mục cấp 1, Danh mục cấp 2; Tên shop, Shop ID, Item ID; Vị trí, PIC chính, PIC phụ; Link sản phẩm, Giá gốc, Giá deal.
- Mục đích sử dụng: bấm để chọn, chọn được nhiều, bấm lại để bỏ; nút đang chọn nền đen chữ trắng ở cả 3 cách gán thẻ.
- Ô ngày: gõ tay hoặc bấm vào ô để chọn trên lịch (chuyển tháng, gõ năm, Hôm nay, Xoá ngày). Ngày nhận chọn thêm được giờ, phút.
- Ô chọn (Khu vực, ngày / tháng / năm…) dùng chung một kiểu menu của hệ thống, không dùng menu mặc định của trình duyệt trên máy tính.
- Dòng bật / tắt *Tự lưu* chỉ hiện trên điện thoại; trên máy tính không có dòng này.
- Đang ở *Thẻ riêng* mà quét trúng thẻ của một nhóm đã có thì form tự chuyển sang *Thẻ chung* và nhập bổ sung; khu vực lấy theo nhóm, không sửa được.
- Khi xuất, lấy món hết hạn sớm nhất trước, tính cả hạn sau mở. Khi nhập lại, hàng giữ HSD cũ; món đi nguyên seal mà về đã dùng thì hỏi ngày mở và PAO.
- Hạn sử dụng gõ tay theo dạng ngày / tháng / năm phải được nhận ngay, không cần nhấn Enter hay chọn lịch.
- Khi bấm "Thêm đơn vị" mà còn ô không bắt buộc bị trống, hệ thống nhắc danh sách ô trống và cho chọn "Quay lại điền" hoặc "Vẫn lưu".
- Mọi cách tạo món hàng (kể cả "thêm đơn vị với tem mới" ở trang sản phẩm) đều phải qua đủ các ô bắt buộc trên.
- Sau khi lưu, món hàng có trạng thái **Trong kho** và vị trí là kho của shop.
- Hạn sau mở được tự tính = ngày mở + PAO.

### FR-20 · Chụp và lưu ảnh món hàng (Should)
**Người dùng:** PIC phụ · **Màn hình:** SCR-S03

**Tiêu chí chấp nhận:**
- Chụp hoặc tải lên tối đa 12 ảnh mỗi món (mặt trước, mặt sau, mã vạch, tem); ảnh đầu là ảnh bìa.
- Ảnh từ máy quét (nếu có) tự gắn vào món hàng.

### FR-21 · Tồn kho lưu trữ (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S06 · **Quy tắc:** BR-16

Hàng brand gửi tới nhưng không có trong deal list.

**Tiêu chí chấp nhận:**
- **Sản phẩm phải có sẵn trong hệ thống** (chốt 16/12): người nhập chọn từ danh sách, không gõ tên mới. Chưa có thì Quản kho hoặc Admin tạo sản phẩm trước rồi mới nhập.
- Nhập tay: số lượng, hạn sử dụng, có cần trả brand không, ghi chú.
- Không yêu cầu tem RFID.
- Áp dụng cả cho **hàng trả brand và hàng event**: nhập tay, không dán tem (BR-16).

## 2.6. Xuất hàng đi live

### FR-22 · Tạo yêu cầu xuất hàng đi live (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S07 · **Quy tắc:** BR-20

**Tiêu chí chấp nhận:**
- Yêu cầu gồm: phiên live (hoặc loại Live Mega / Live Daily và ngày), studio dự kiến, danh sách sản phẩm và số lượng.
- Chỉ chọn được sản phẩm của kho mình.
- Yêu cầu mới có trạng thái **Chờ duyệt** và được gửi tới PIC chính của kho.

### FR-23 · PIC chính duyệt hoặc từ chối yêu cầu xuất (Must)
**Người dùng:** PIC chính · **Màn hình:** SCR-S07 · **Quy tắc:** BR-20

**Tiêu chí chấp nhận:**
- PIC chính thấy danh sách yêu cầu chờ duyệt của kho mình, kèm số lượng còn trong kho của từng sản phẩm.
- PIC chính chọn **Duyệt**, **Từ chối** (bắt buộc ghi lý do) hoặc **Yêu cầu sửa**.
- Người tạo yêu cầu không tự duyệt được yêu cầu của mình (trừ khi chính họ là PIC chính).
- Mọi quyết định được ghi lịch sử: ai, lúc nào, lý do.

### FR-24 · Soạn hàng, quét xuất, chọn mục đích và studio (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S08 · **Quy tắc:** BR-13, BR-20

**Tiêu chí chấp nhận:**
- Chỉ xuất được theo yêu cầu đã duyệt.
- Quét tem từng món; hệ thống so với yêu cầu và báo: món không thuộc yêu cầu, món đã quét rồi, món không ở trong kho, món hết hạn.
- Chọn mục đích (Live Mega / Live Daily) và studio (ST2 / ST3 / ST5).
- Quét thẻ của sản phẩm lớn thì hiện **danh sách món con**; người xuất chọn món con và số lượng mang đi. Món con đang ở phiếu khác thì không chọn được.
- Khi xác nhận, vị trí của món hàng chuyển thành studio; hệ thống ghi mục đích, giờ, người xuất.
- Hiện rõ số yêu cầu / số đã quét; nếu quét thiếu thì ghi nhận số thực xuất.

### FR-25 · Nhận lại hàng sau live (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S08

**Tiêu chí chấp nhận:**
- Quét tem các món mang về; ghi tình trạng **Chưa dùng** hoặc **Đã dùng** (Đã dùng bắt buộc ghi chú). Với thẻ chung, ghi tình trạng **từng món con** (ví dụ thỏi cam còn nguyên, thỏi đỏ đã dùng) rồi mới nhập kho.
- Khi nhận về, số lượng tồn được cộng lại ngay và hệ thống báo nếu số lượng mang về khác số lượng đã xuất (BR-30).
- Chọn vị trí nhận lại: kho của shop, hoặc để lại tại studio.
- Món hàng chuyển về trạng thái **Trong kho** (hoặc giữ ở studio), sẵn sàng để xuất tiếp, cho mượn hoặc trả brand.

### FR-26 · Chuyển hàng giữa các studio (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S08 · **Quy tắc:** BR-22

**Tiêu chí chấp nhận:**
- Chuyển một hoặc nhiều món từ studio này sang studio khác mà không cần về kho.
- **Mỗi lần chuyển được ghi thành một dòng lịch sử riêng** (studio cũ → studio mới, giờ, người); không ghi đè lần trước.

## 2.7. Event / Minigame

### FR-27 · Xuất hàng cho Event / Minigame (Must)
**Người dùng:** PIC phụ (soạn, gửi), PIC chính (duyệt) · **Màn hình:** SCR-S07, SCR-S10 · **Quy tắc:** BR-20, BR-23

**Tiêu chí chấp nhận:**
- **Quà minigame không nhập kho BK** (BR-31), nên không đi qua yêu cầu xuất này. Yêu cầu xuất ở đây chỉ dành cho hàng event đã được nhập kho.
- Tạo yêu cầu xuất với mục đích Event; PIC chính duyệt.
- Quét tem khi xuất; **bắt buộc mã vận đơn** khi gửi đi.
- Sau khi gửi, món hàng rời kho (trạng thái "Đã xuất event"), tồn kho tự giảm.

## 2.8. Cho mượn

### FR-28 · Link mượn riêng (Must)
**Người dùng:** Super Admin, Quản kho, PIC · **Màn hình:** SCR-S11 · **Quy tắc:** NFR-04

**Tiêu chí chấp nhận:**
- Mỗi người mượn có một link riêng và mã QR; người dùng nội bộ sao chép hoặc cho quét mã.
- Link có hạn dùng; có nút thu hồi mọi link của một người.
- Mở link không cần tài khoản; trang chào đúng tên người mượn.

### FR-29 · Người mượn gửi yêu cầu (Must)
**Người dùng:** KOL / KOC · **Màn hình:** SCR-K01 · **Quy tắc:** BR-18, BR-24

**Tiêu chí chấp nhận:**
- Trang liệt kê các sản phẩm đang **có thể cho mượn** (còn ít nhất một món trong kho); có tìm kiếm.
- Khi không có sản phẩm nào, trang ghi rõ lý do (ví dụ "Hiện chưa có hàng sẵn sàng cho mượn") thay vì để trống.
- Người mượn chọn sản phẩm, số lượng, mục đích, ngày trả (mặc định theo cấu hình).
- Khi vượt tồn kho hoặc vượt giới hạn số món / số ngày, hệ thống báo và không cho gửi.
- Yêu cầu tự gửi tới kho của shop chứa sản phẩm (BR-24).
- Tab "Phiếu của tôi" hiện các yêu cầu và trạng thái; huỷ được yêu cầu chưa bàn giao.

### FR-30 · Duyệt yêu cầu mượn (Must)
**Người dùng:** mọi người dùng nội bộ (theo phạm vi kho) · **Màn hình:** SCR-S09 · **Quy tắc:** BR-24

**Tiêu chí chấp nhận:**
- **Ai cũng có quyền duyệt phiếu mượn** (chốt ngày 04/12). Mọi tài khoản (Super Admin, Quản kho, PIC chính, PIC phụ) đều duyệt được. Người dùng chỉ thấy và duyệt yêu cầu mượn sản phẩm thuộc kho mình; Super Admin và Quản kho thấy cả 3 kho.
- Duyệt hoặc từ chối (bắt buộc lý do); người mượn thấy kết quả trên link.

### FR-31 · Bàn giao hàng cho mượn (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S09

**Tiêu chí chấp nhận:**
- Quét tem các món bàn giao; người mượn ký nhận trên link.
- Chụp hoặc tải ảnh và biên bản lúc bàn giao.
- Nếu gửi qua vận chuyển thì tạo phiếu gửi, bắt buộc mã vận đơn.
- Món hàng chuyển trạng thái **Đang cho mượn**, ghi hạn trả.

### FR-32 · Nhắc hạn trả và cảnh báo quá hạn (Must)
**Người dùng:** Hệ thống · **Quy tắc:** BR-19

**Tiêu chí chấp nhận:**
- Trước hạn trả (số ngày cấu hình), hệ thống nhắc người mượn qua số điện thoại / Zalo.
- Quá hạn, khoản mượn chuyển **Quá hạn**; PIC chính, PIC phụ của kho và Quản kho nhận thông báo.

### FR-33 · Nhận hàng trả từ người mượn (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S09

**Tiêu chí chấp nhận:**
- Quét tem món trả; ghi tình trạng (Chưa dùng / Đã dùng / Hư hỏng / Mất), ảnh và biên bản lúc trả.
- Món hàng về lại **Trong kho**; khoản mượn chuyển **Đã trả**.
- Trường hợp trả hỏng hoặc mất được ghi vào hồ sơ người mượn.

## 2.9. Gửi hàng và trả brand

### FR-34 · Phiếu vận chuyển (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S10, SCR-S14 · **Quy tắc:** BR-23, BR-25

**Tiêu chí chấp nhận:**
- Phiếu gồm: lý do (Trả brand, Event / Minigame, Gửi người mượn, Thanh lý, Tặng / tiêu hao), người nhận, số điện thoại, địa chỉ, đơn vị vận chuyển, mã vận đơn, phí, ghi chú, danh sách món hàng.
- Lý do "Trả brand" tự điền người nhận là brand của sản phẩm.
- Phiếu mới luôn bắt đầu ở **Chờ duyệt**; người tạo không tự chọn được trạng thái sau.
- Từ trạng thái **Đã gửi** trở đi bắt buộc mã vận đơn.
- Các trạng thái: Chờ duyệt, Đã duyệt, Đã đóng gói, Đã gửi, Đang giao, Đã giao, Thất bại, Hoàn về, Đã huỷ.
- Khi phiếu Đã giao, các món hàng rời kho với lý do tương ứng.
- **Bắt buộc ít nhất 1 ảnh "Hình ảnh gửi shipper"** chụp lúc bàn giao: không chụp khi tạo phiếu; khi shipper tới lấy hàng, người gửi chụp ảnh / quay video lúc đưa hàng ngay trong mục Ảnh & video bàn giao shipper của phiếu (ghi tên, SĐT hoặc biển số shipper nếu muốn), rồi xác nhận thì phiếu mới sang "Đã gửi"; có thể thêm video. Tối đa 20 tệp, ảnh đến 5 MB, video đến 100 MB; tệp được giữ lại sau khi hàng đã đi.
- Thêm món hàng bằng cách quét thẻ, hoặc chọn theo sản phẩm với hàng không có thẻ. Món đang nằm trong phiếu khác chưa kết thúc thì không thêm được.
- Nghiên cứu **tích hợp đơn vị vận chuyển** để liên kết mã vận đơn và tự cập nhật trạng thái giao hàng. Hệ thống thử nghiệm BK HUB đang theo dõi GHN qua API và Viettel Post qua webhook; các hãng khác (GHTK, J&T, Grab Express, Ahamove, Lalamove, tài xế riêng) cập nhật bằng tay. Grab Express và Lalamove cần tọa độ điểm giao để đặt xe.
- Danh sách trạng thái và bước duyệt đang khác giữa tài liệu và hệ thống thử nghiệm, xem ISS-18.

## 2.10. Cận date và lưu kho quá hạn

### FR-35 · Kiểm tra mỗi ngày (Must)
**Người dùng:** Hệ thống · **Quy tắc:** BR-17

**Tiêu chí chấp nhận:**
- Mỗi ngày hệ thống tìm các món hàng: hạn sử dụng còn ≤ ngưỡng cận date; hoặc đã nằm trong kho lâu theo 3 mốc (BR-17): **từ 3 tháng** cần xử lý (màu cam), **từ 9 tháng** cần thanh lý (màu đỏ), **từ 1 năm** tiếp tục cảnh báo cần thanh lý với món chưa được xử lý. Tách riêng hàng cần trả brand và không cần trả brand.
- Kết quả được dùng cho thông báo, popup và danh sách cần xử lý.

### FR-36 · Thông báo và popup theo phạm vi kho (Must)
**Người dùng:** Hệ thống · **Màn hình:** chuông thông báo, popup sau đăng nhập · **Quy tắc:** BR-01

**Tiêu chí chấp nhận:**
- Thông báo được gửi đến **tất cả tài khoản liên quan theo từng nhánh**: PIC chính và PIC phụ chỉ nhận cảnh báo của kho mình; Quản kho nhận của cả 3 kho.
- Khi bật popup, Quản kho và PIC chính thấy danh sách hàng cần xử lý ngay sau khi đăng nhập.
- Bấm vào thông báo mở đúng danh sách đã lọc.

### FR-37 · Xử lý hàng cảnh báo (Must)
**Người dùng:** PIC chính (quyết định), PIC phụ / Quản kho (thực hiện) · **Quy tắc:** BR-12, BR-25

**Tiêu chí chấp nhận:**
- Với mỗi món cảnh báo, chọn **Trả brand** (PIC chính quyết định) hoặc **Thanh lý** (PIC chính hoặc PIC phụ).
- Món "cần trả brand" phải ghi nhận đã liên hệ brand trước khi chọn thanh lý.
- Trả brand đi theo phiếu gửi hàng (FR-34); thanh lý ghi lý do "Thanh lý".
- Có danh sách hàng trả về brand để theo dõi.
- **Tiêu hủy và thanh lý:** PIC chính và PIC phụ đều tự làm được với món thuộc kho mình, không cần duyệt; lịch sử ghi rõ người làm. Tiêu hủy có ô ghi lý do nhưng không bắt buộc (chốt lại 21/12/2026).

## 2.11. Tra cứu, lịch sử, nhật ký

### FR-38 · Tra cứu hàng (Must)
**Người dùng:** mọi người dùng nội bộ (theo phạm vi kho) · **Màn hình:** SCR-A09, SCR-S04

**Tiêu chí chấp nhận:**
- Một ô tìm kiếm duy nhất: dán một hoặc nhiều mã EPC, hoặc gõ tên sản phẩm, Shop ID, Item ID, thương hiệu.
- Lọc theo kho, trạng thái, hạn sử dụng, "lâu chưa quét" (số ngày).
- Cách tìm kiếm thống nhất ở mọi trang (cùng lọc khi gõ hoặc cùng nhấn Enter, có ghi chú).
- Ở trang ADMIN, tra cứu chỉ để xem, không có nút thao tác lên món hàng.

### FR-39 · Lịch sử của từng món hàng (Must)
**Người dùng:** mọi người dùng nội bộ · **Quy tắc:** BR-22

**Tiêu chí chấp nhận:**
- Trang chi tiết món hàng có dòng thời gian: nhận hàng, gán thẻ, xuất live, chuyển studio, nhận lại, cho mượn, trả, gửi đi, thanh lý.
- Mỗi dòng có thời gian, người, vị trí trước và sau, phiếu hoặc yêu cầu liên quan.
- Lịch sử chỉ thêm, không sửa, không xoá.

### FR-40 · Nhật ký chỉnh sửa (Must)
**Người dùng:** Super Admin, Quản kho · **Màn hình:** SCR-A10 · **Quy tắc:** BR-21

**Tiêu chí chấp nhận:**
- Mỗi dòng có: thời gian, người sửa, đối tượng (shop, sản phẩm, món hàng, tài khoản, cấu hình, file nhập), trường bị sửa, giá trị cũ → mới.
- Hiển thị bằng chữ dễ hiểu, không hiện đường dẫn kỹ thuật (API).
- Lọc theo người, loại đối tượng (chọn từ danh sách), khoảng ngày; xuất Excel.

## 2.12. Tổng quan, báo cáo, kiểm kê

### FR-41 · Trang tổng quan (Should)
**Người dùng:** mọi người dùng nội bộ (theo phạm vi kho) · **Màn hình:** SCR-A01, SCR-S01

**Tiêu chí chấp nhận:**
- Lọc theo kho (Quản kho, Super Admin).
- Khung đầu tiên là **Hàng đang quản lý**: tổng số **món** (không đếm theo thẻ), chia thành Thẻ riêng, Thẻ chung, Không thẻ. Ví dụ 80 món thẻ riêng + 40 món trong 4 nhóm + 8 món không thẻ = 128 món. Bấm một dòng thì mở trang Đơn vị đã lọc sẵn đúng kiểu đó (chốt 29/12/2026).
- Mọi con số về hàng đều đếm theo món, kể cả món trong nhóm: Đang mượn, Tồn kho, Mục đích sử dụng, Hàng theo trạng thái (theo BR-33).
- Hiện: số món trong kho, ở studio, đang cho mượn; hàng cận date; hàng lưu quá hạn; khoản mượn quá hạn; yêu cầu chờ duyệt; shop chưa có PIC chính; sản phẩm thiếu thông tin; lần nhập file gần nhất.
- Khối *Sản phẩm theo shop* chỉ liệt kê shop **đã có hàng nhập kho** (ít nhất một món đã gắn thẻ hoặc nhập không thẻ), không liệt kê shop mới chỉ có trong file import (chốt 29/12/2026).
- Trang ADMIN có nút vào nhanh "Nhập file phiên live".
- Có các tab theo dõi **Tồn kho**, **Vận chuyển**, **Đang ở Studio** (chốt ngày 04/12). Tab Tồn kho dẫn sang trang Tồn kho (FR-44).

### FR-42 · Báo cáo và xuất Excel (Should)
**Người dùng:** Super Admin, Quản kho, PIC chính · **Màn hình:** xem tài liệu 07

**Tiêu chí chấp nhận:** xem danh sách báo cáo RPT-01 đến RPT-06 trong [tài liệu 07](#7-báo-cáo-và-thông-báo). Mỗi báo cáo xuất được ra Excel.

### FR-43 · Kiểm kê (Could)
**Người dùng:** PIC chính, PIC phụ, Quản kho · **Màn hình:** SCR-S12

**Tiêu chí chấp nhận:**
- Mở đợt kiểm kê cho một kho; quét toàn bộ hàng; hệ thống liệt kê món thiếu, món thừa, tem lạ.
- Xử lý chênh lệch bằng phiếu điều chỉnh, có lịch sử.
- Món không quét thấy chỉ được đánh dấu "cần kiểm tra", chưa tự động chuyển "Thất lạc".

### FR-44 · Trang Tồn kho (Should)
**Người dùng:** Quản kho, PIC chính, PIC phụ (theo phạm vi kho) · **Màn hình:** SCR-S13 · **Quy tắc:** BR-30

**Tiêu chí chấp nhận:**
- Số lượng tồn **luôn cập nhật**: xuất thì trừ, nhận về kho thì cộng. Khi hàng về, người dùng biết ngay số lượng có thay đổi so với lúc xuất hay không.
- Lọc theo kho (Quản kho xem từng kho hoặc tất cả) và theo kỳ: Ngày, Tuần, Tháng, Quý, Năm.
- Thẻ số liệu: đang trong kho, đã xuất chưa về (ở studio, đang mượn), thất lạc, tổng đang theo dõi.
- Biểu đồ biến động: cột nhập mới, nhập lại kho, xuất kho, tiêu huỷ theo từng kỳ, kèm đường tồn kho; số trên đỉnh cột không được đè nhau, không đủ chỗ thì cuộn ngang.
- Bảng đối soát của kỳ: tồn đầu kỳ + nhập mới + nhập lại − xuất − tiêu huỷ = tồn cuối kỳ.
- Nhật ký ra / vào kho: tìm theo sản phẩm, mã RFID, nơi đến, người thực hiện; lọc theo nghiệp vụ (có cả **Thất lạc**); xuất Excel.

### FR-45 · Báo cáo theo tháng và theo quý (Should)
**Người dùng:** Super Admin, Quản kho, PIC chính · **Báo cáo:** RPT-07

**Tiêu chí chấp nhận:**
- Chọn tháng hoặc quý, chọn kho; hiện **tổng số lượng sản phẩm nhập, xuất, hoàn trả và tồn kho** của kỳ.
- Xuất được ra Excel.


---

# 3. Quy tắc nghiệp vụ


Quy tắc nghiệp vụ là những điều **luôn phải đúng**, áp dụng cho mọi chức năng có liên quan. Cột "Nguồn" cho biết quy tắc được chốt ở đâu, để khi cần có căn cứ đối chiếu.

| Mã | Quy tắc | Áp dụng cho | Nguồn |
|---|---|---|---|
| **BR-01** | Phân quyền theo **Shop ID**. Mỗi shop thuộc đúng một kho. PIC chính và PIC phụ chỉ xem và thao tác trên dữ liệu (shop, sản phẩm, món hàng, yêu cầu, cảnh báo) của **kho mình**. Super Admin và Quản kho xem được cả 3 kho. | Mọi chức năng | note câu hỏi (20/11) |
| **BR-02** | Super Admin làm việc trên trang **ADMIN**; Quản kho, PIC chính, PIC phụ làm việc trên trang **SampleFlow**; người mượn dùng **link riêng**, không có tài khoản. Ba nơi dùng chung một cơ sở dữ liệu. | FR-02, FR-28 | Chốt khi làm user flow (24/11) |
| **BR-03** | Mỗi kho có **đúng một PIC chính**. Một người chỉ làm PIC chính của **một** kho. | FR-04, FR-05 | note câu hỏi |
| **BR-04** | Mỗi kho có **nhiều PIC phụ, không giới hạn số lượng**. Các PIC phụ trong cùng kho có quyền ngang nhau. | FR-04, FR-05, FR-14 | Chốt với BA (26/11) |
| **BR-05** | Vị trí được quản lý theo **tầng**: Trệt là khu nhận hàng; Lầu 6 là kho LUCKY và MIN; Lầu G là kho MIT; studio ST2, ST3, ST5 ở Lầu 2, 3, 5. Chưa cần quản lý đến từng kệ. | FR-05, FR-06, FR-24 | note câu hỏi |
| **BR-06** | Không được xoá kho còn shop, còn người hoặc còn máy quét; không được xoá tầng còn kho / studio; không được xoá studio còn hàng. | FR-05, FR-06 | Chốt khi làm bản mẫu admin |
| **BR-07** | Mỗi kho có **một máy quét RFID cầm tay**; máy được gắn với kho để biết tem được quét ở đâu. | FR-07, FR-17 | note câu hỏi, kho BK.docx |
| **BR-08** | **Chỉ Super Admin** được nhập file shop + PIC + deal list. PIC chính và PIC phụ không nhập file. Deal list được nhập cùng lúc với danh sách shop và PIC. | FR-10 | Chốt với BA (24/11) |
| **BR-09** | Khi nhập file, dòng có cùng **cả Item ID lẫn mã canonical** với sản phẩm đã có nhưng khác thông tin thì **ghi đè bằng dữ liệu file mới**; giá trị cũ ghi vào nhật ký. Mọi file gốc đều được lưu. Một mã canonical có thể có nhiều Item ID, nên chỉ trùng một trong hai mã thì là 2 sản phẩm. **Dòng để trống mã canonical vẫn nhập được**; Item ID đã có thì cập nhật sản phẩm cũ, giữ nguyên mã canonical đang có *(chốt 16/12/2026, chốt lại 21/12 và 28/12/2026, ISS-01)*. | FR-12 | Chốt với BA (24/11); note câu hỏi "giữ cả 2, ưu tiên cái mới" |
| **BR-10** | Khi file nhập có thay đổi kho hoặc PIC của shop, hệ thống tự cập nhật theo file. Super Admin vẫn được sửa tay sau khi nhập. | FR-12, FR-14 | Chốt với BA (24/11) |
| **BR-11** | PIC chính của sản phẩm **lấy theo shop** (tra theo Shop ID), không nhập riêng cho từng sản phẩm. **PIC phụ quản lý chung mọi shop của PIC chính**, không gán riêng từng shop (chốt 16/12/2026). | FR-14, FR-15 | kho BK.docx |
| **BR-12** | Mỗi sản phẩm có cờ **"Cần trả brand"** (Có / Không). Cờ này quyết định cách xử lý khi hàng cận date hoặc lưu quá hạn: Có thì PIC chính phải liên hệ brand; Không thì PIC chính hoặc PIC phụ tự quyết thanh lý (chốt 15/12/2026). | FR-15, FR-37 | note câu hỏi |
| **BR-13** | **Một món hàng gắn đúng một mã EPC**, một EPC chỉ thuộc một món hàng (ngoại lệ: sản phẩm lớn hoặc nhóm hàng nhỏ dùng thẻ chung, xem BR-29). Một món hàng chỉ được **nhập kho một lần**; việc gắn EPC và tăng tồn phải cùng thành công hoặc cùng không thực hiện. | FR-17, FR-18, FR-24 | Ảnh luồng nhập kho, kho BK.docx |
| **BR-14** | Khi gán thẻ, thông tin của mẫu (tên, thương hiệu, shop, giá, ngành, đơn vị tính, PIC) được **tự điền**; người nhận chỉ nhập thông tin riêng của món hàng. | FR-18, FR-19 | kho BK.docx |
| **BR-15** | Ngày **giờ** nhận là **bắt buộc** khi nhập món hàng (lưu cả giờ nhập, chốt 04/12). Hạn sử dụng **không bắt buộc** (chốt lại 30/12/2026); món không có hạn thì không cảnh báo cận date. Hạn sau mở = ngày mở bao bì + PAO, do hệ thống tự tính. Mã vận đơn nhận không bắt buộc. | FR-19 | kho BK.docx, note câu hỏi |
| **BR-16** | Hàng brand gửi tới nhưng **không có trong deal list** vẫn được lưu: không dán tem, nhập vào Tồn kho lưu trữ theo số lượng. **Sản phẩm phải có sẵn trong hệ thống** (chốt 16/12): chưa có thì nhờ Quản kho hoặc Admin tạo trước, không gõ tên mới khi nhập hàng. **Hàng trả brand và hàng event** cũng nhập tay, không dán tem, để tiết kiệm tem. | FR-21 | note câu hỏi; recap demo 04/12 |
| **BR-17** | Hàng **cận date** khi hạn sử dụng còn **≤ 90 ngày** (cấu hình được). Cảnh báo **thời gian lưu kho** theo 3 mốc: **từ 3 tháng** cần xử lý (màu cam), **từ 9 tháng** cần thanh lý (màu đỏ), **từ 1 năm** tiếp tục cảnh báo cần thanh lý với món chưa xử lý (cấu hình được, tách riêng hàng cần trả brand và không cần trả brand). Hệ thống kiểm tra mỗi ngày và gửi thông báo đến tất cả tài khoản liên quan theo từng nhánh. | FR-09, FR-35, FR-36 | note câu hỏi; recap demo 04/12 *(ngưỡng cận date cần xác nhận, ISS-15)* |
| **BR-18** | Người mượn **không được giữ quá số món tối đa** và **không được mượn quá số ngày tối đa** theo cấu hình; chỉ mượn được hàng **đang có trong kho**. | FR-09, FR-29 | Syncore task QUNLKHOBK |
| **BR-19** | Quá hạn trả thì hệ thống cảnh báo PIC chính, PIC phụ của kho và Quản kho để đòi hàng. | FR-32 | user flow 9 |
| **BR-20** | **Xuất kho phải được PIC chính duyệt** trước khi PIC phụ soạn và xuất (áp dụng cho Live Mega, Live Daily, Event / Minigame). Người tạo yêu cầu không tự duyệt được. | FR-22, FR-23, FR-24, FR-27 | user flow 6, 7, 8 |
| **BR-21** | **Mọi thay đổi dữ liệu đều ghi nhật ký**: thời gian, người sửa, đối tượng, trường, giá trị cũ → mới. Đặc biệt bắt buộc vì nhiều PIC phụ cùng sửa dữ liệu của chung một shop. | FR-04, FR-15, FR-40 | Chốt với BA (24/11), note câu hỏi |
| **BR-22** | Lịch sử từng món hàng **chỉ thêm, không sửa, không xoá**. Mỗi lần di chuyển (kể cả chuyển giữa studio) là một dòng riêng. | FR-26, FR-39 | user flow 7 |
| **BR-23** | **Hàng gửi đi qua vận chuyển bắt buộc có mã vận đơn** (trả brand, event, gửi người mượn) và **bắt buộc ít nhất 1 ảnh "Hình ảnh gửi shipper"** trước khi giao cho vận chuyển; có thể thêm video. | FR-27, FR-31, FR-34 | note câu hỏi; recap demo 04/12 |
| **BR-24** | Yêu cầu mượn tự gửi tới kho của shop chứa sản phẩm; **ai cũng có quyền duyệt phiếu mượn**: Super Admin, Quản kho, PIC chính, PIC phụ (trong phạm vi kho mình xem được). | FR-29, FR-30 | recap demo 04/12 (thay quy tắc cũ "chỉ PIC chính duyệt") |
| **BR-25** | Món hàng rời kho hẳn (trả brand, thanh lý, event, tặng) phải có **lý do** chọn từ danh mục lý do rời kho. | FR-34, FR-37 | Bản test SampleFlow, user flow 10 |
| **BR-26** | **Mỗi phiên live có 3 người của 3 kho**; kho nào chỉ xuất hàng của kho đó. | FR-22, FR-24 | note câu hỏi |
| **BR-27** | Ngành hàng được chuẩn hoá theo **6 ngành của Shopee VN** (HB, Fashion, ELHA, FMCG, MKB, Lifestyle) với danh mục cấp 1 và cấp 2. | FR-08, FR-15 | PDF danh mục Shopee, Cấu trúc quản lý kho |
| **BR-29** | **Sản phẩm lớn dùng một thẻ RFID chung**; các sản phẩm con bên trong không dán thẻ, mã con do hệ thống tự sinh. Hàng nhỏ (ví dụ son) gom thành một nhóm (hộp, túi zip hoặc khay), dán một thẻ cho cả nhóm; các món bên trong quản lý theo số lượng, xem BR-33. Khi xuất: quét thẻ → hiện danh sách món con → chọn món cần xuất. Khi nhập lại: ghi tình trạng từng món con rồi mới nhập kho. | FR-18, FR-24, FR-25 | recap demo 04/12 |
| **BR-30** | Số lượng tồn kho **luôn cập nhật**: xuất thì trừ 1, nhận về kho thì cộng 1. Khi hàng về, hệ thống cho biết ngay số lượng có thay đổi so với lúc xuất hay không. | FR-25, FR-44 | recap demo 04/12 |
| **BR-31** | **Quà minigame không nhập kho BK.** | FR-27 | recap demo 04/12 (chốt ISS-10) |
| **BR-32** | Danh sách **mục đích sử dụng** khi nhập: Daily (Mass Live, Icon, Uppor) · SBE (phiên live độc quyền) · Mega (đầu, giữa, cuối tháng) · Minigame (xuất quà) · Trả brand · Event. *(Minigame đang mâu thuẫn với BR-31, xem ISS-20.)* | FR-19 | recap demo 04/12 |
| **BR-33** | **Thẻ chung (1 nhóm = 1 thẻ) quản lý theo số lượng.** Thẻ luôn ở lại nhóm; tồn kho đếm theo món, không đếm theo thẻ. (1) Khi xuất, lấy **đợt hết hạn sớm nhất trước**; hàng trả về giữ ngày nhập gốc. (2) **Nhóm hết hàng vẫn giữ thẻ**, số lượng về 0, để nhập bổ sung. (3) Mã món con = **mã sản phẩm + số thứ tự phân loại**, ví dụ `SP-0301-01`; cùng sản phẩm, cùng phân loại thì dùng chung mã. (4) **Mỗi nhóm chỉ chứa một sản phẩm** (chốt 16/12); nhập bổ sung phải đúng sản phẩm của nhóm. (5) **Nhóm còn món thì không được gỡ thẻ** (chốt 16/12), tính cả món trong kho và món đang ở ngoài (studio, cho mượn, vận chuyển). | FR-18, FR-24, FR-25, FR-44 | Chốt với BA (15/12) |
| **BR-28** | Từ deal list **chỉ lấy giá và model** (giá gốc, giá deal, Model ID, tên phân loại); không lấy thông tin quà tặng kèm, voucher, hoa hồng, review / ATC. | FR-10 | kho BK.docx |


---

# 4. Ca sử dụng (quy trình chi tiết kèm luồng ngoại lệ)


Mỗi ca sử dụng mô tả một quy trình từ đầu đến cuối, gồm:

- **Tác nhân:** ai tham gia.
- **Điều kiện trước:** điều phải có trước khi bắt đầu.
- **Luồng chính:** các bước khi mọi thứ diễn ra bình thường.
- **Luồng thay thế (A):** cách làm khác nhưng vẫn đạt kết quả.
- **Luồng ngoại lệ (E):** khi có lỗi hoặc tình huống bất thường, hệ thống và người dùng phải xử lý thế nào.
- **Điều kiện sau:** trạng thái của hệ thống khi kết thúc.

Sơ đồ dưới mỗi ca sử dụng được vẽ bằng Mermaid, hiển thị trực tiếp trên GitHub. Sơ đồ đầy đủ theo từng vai trò nằm trong [diagrams/User_flow_Kho_BK.drawio](../diagrams/User_flow_Kho_BK.drawio) (mở bằng diagrams.net).

![Quy trình tổng quan kho BK](../diagrams/flow/0-tong-quan.png)

| Mã | Ca sử dụng | Tác nhân chính |
|---|---|---|
| UC-01 | Thiết lập ban đầu | Super Admin |
| UC-02 | Nhập file shop + PIC + deal list | Super Admin |
| UC-03 | Nhận hàng và nhập kho | PIC phụ |
| UC-04 | Xuất hàng đi Live Mega và xử lý sau live | PIC chính, PIC phụ |
| UC-05 | Xuất hàng đi Live Daily và chuyển studio | PIC chính, PIC phụ |
| UC-06 | Xuất hàng cho Event / Minigame | PIC chính, PIC phụ |
| UC-07 | Cho KOL mượn hàng | KOL, Super Admin, Quản kho, PIC chính, PIC phụ |
| UC-08 | Trả hàng về brand | PIC chính, PIC phụ |
| UC-09 | Xử lý hàng cận date và lưu kho quá hạn | Hệ thống, Quản kho, PIC chính |
| UC-10 | Kiểm kê | PIC, Quản kho |

---

## UC-01 · Thiết lập ban đầu

**Tác nhân:** Super Admin · **Yêu cầu liên quan:** FR-04 → FR-09 · **Quy tắc:** BR-03 → BR-07, BR-17 → BR-19, BR-21, BR-27

**Điều kiện trước:** Super Admin đã có tài khoản và đăng nhập trang ADMIN.

**Luồng chính:**
1. Super Admin tạo kho: tòa, tầng, tên kho; chưa gắn người.
2. Super Admin khai báo khu nhận hàng (Trệt) và các studio ST2, ST3, ST5.
3. Super Admin tạo tài khoản Quản kho, PIC chính (gắn kho), PIC phụ (gắn kho).
4. Super Admin gắn PIC chính và PIC phụ cho từng kho.
5. Super Admin đăng ký máy quét cho từng kho.
6. Super Admin kiểm tra và bổ sung danh mục (ngành, đơn vị tính, mục đích, tình trạng, lý do rời kho, loại người mượn).
7. Super Admin đặt cấu hình: ngưỡng cận date, thời gian lưu kho tối đa, popup, giới hạn mượn.

**Luồng ngoại lệ:**
- **E1 – Gắn PIC chính cho kho đã có PIC chính:** hệ thống từ chối, yêu cầu gỡ PIC chính cũ trước.
- **E2 – Tạo PIC phụ không chọn kho:** hệ thống không cho lưu.
- **E3 – Nhập cấu hình không hợp lệ (số ≤ 0):** hệ thống báo lỗi, không lưu.

**Điều kiện sau:** có đủ kho, studio, tài khoản, máy quét, danh mục và cấu hình để bắt đầu nhập dữ liệu.

---

## UC-02 · Nhập file shop + PIC + deal list

**Tác nhân:** Super Admin · **Yêu cầu liên quan:** FR-10 → FR-16 · **Quy tắc:** BR-01, BR-04, BR-08 → BR-12, BR-21, BR-27, BR-28

**Điều kiện trước:** đã hoàn tất UC-01; có file của phiên live theo mẫu.

**Luồng chính:**
1. Super Admin mở trang Nhập file, chọn phiên live (hoặc tạo phiên mới).
2. Super Admin tải lên file .xlsx / .csv.
3. Hệ thống lưu file gốc, đọc và kiểm tra từng dòng.
4. Hệ thống hiện kết quả xem trước: tạo mới / ghi đè (kèm cũ → mới) / không đổi / lỗi.
5. Super Admin kiểm tra và bấm **Xác nhận**.
6. Hệ thống ghi shop, sản phẩm, PIC; ghi nhật ký; thêm một dòng vào lịch sử nhập.
7. Super Admin vào trang Shop, lọc "Chưa có PIC chính" và gắn người còn thiếu.
8. Super Admin vào trang Sản phẩm, lọc "Còn thiếu thông tin", bổ sung, và đánh dấu "Cần trả brand".

**Luồng thay thế:**
- **A1 – Tạo tay:** thay vì nhập file, Super Admin tạo từng shop / sản phẩm bằng form.

**Luồng ngoại lệ:**
- **E1 – File sai định dạng hoặc thiếu cột bắt buộc:** hệ thống báo lỗi ngay, không đọc tiếp.
- **E2 – Có dòng lỗi** (thiếu Shop ID / Item ID, trùng cả Item ID lẫn mã canonical, kho không tồn tại): hệ thống liệt kê dòng lỗi, không cho xác nhận; Super Admin sửa file và tải lại.
- **E3 – PIC chính trong file chưa có tài khoản:** hệ thống đánh dấu dòng đó, đề nghị tạo tài khoản hoặc bỏ trống. PIC phụ không cần có trong file vì quản lý chung shop của PIC chính.
- **E4 – Shop trong file chưa có kho:** dòng bị báo lỗi; Super Admin bổ sung kho trong file.
- **E5 – Danh mục / đơn vị tính không khớp danh mục:** dòng vẫn được nhập, ô đó để trống kèm cảnh báo để bổ sung sau.

**Điều kiện sau:** shop và sản phẩm hiện trên SampleFlow đúng kho; chưa có món hàng nào trong kho.

```mermaid
flowchart TD
  A[Super Admin tải file] --> B[Hệ thống lưu file gốc, kiểm tra]
  B --> C{Có dòng lỗi?}
  C -- Có --> D[Liệt kê lỗi] --> E[Sửa file, tải lại] --> B
  C -- Không --> F[Xem trước: tạo mới / ghi đè / không đổi]
  F --> G[Super Admin xác nhận]
  G --> H[Ghi dữ liệu, ghi nhật ký, lưu lịch sử nhập]
  H --> I[Kiểm tra shop chưa có PIC chính, sản phẩm thiếu thông tin]
```

---

## UC-03 · Nhận hàng và nhập kho

![Flow 1: nhận hàng và nhập kho](../diagrams/flow/1-nhap-kho.png)

**Tác nhân:** PIC phụ (hoặc PIC chính, Quản kho), máy quét · **Yêu cầu liên quan:** FR-17 → FR-21 · **Quy tắc:** BR-07, BR-13 → BR-16, BR-29, BR-32, BR-33

**Điều kiện trước:** sản phẩm của phiên live đã được nhập (UC-02); kho có máy quét.

**Luồng chính:**
1. Brand giao hàng về tầng Trệt.
2. PIC phụ đối chiếu hàng với danh sách sản phẩm của shop.
3. PIC phụ dán một tem RFID lên mỗi món.
4. PIC phụ quét tem bằng máy cầm tay (có thể chụp ảnh). Các tem hiện ở "Chờ chọn sản phẩm".
5. PIC phụ chọn một hoặc nhiều tem, chọn sản phẩm; hệ thống tự điền thông tin mẫu.
6. PIC phụ nhập phân loại, hạn sử dụng, ngày nhận, tình trạng, mã vận đơn nhận (nếu có), ngày mở và PAO (nếu đã mở), nhãn mục đích.
7. PIC phụ bấm **Thêm đơn vị / Xác nhận nhập kho**. Nếu còn ô không bắt buộc trống, hệ thống nhắc; PIC phụ chọn quay lại điền hoặc vẫn lưu.
8. Hệ thống tạo các món hàng ở trạng thái **Trong kho**, vị trí là kho của shop; ghi lịch sử.

**Luồng thay thế:**
- **A1 – Quét mã vạch để tìm sản phẩm:** ở bước 5, PIC phụ quét mã vạch; hệ thống tự chọn sản phẩm có mã đó.
- **A2 – Thẻ trắng:** nếu dùng thẻ chưa có mã, hệ thống tạo mã EPC mới để ghi vào thẻ, sau đó tiếp tục từ bước 5.

**Luồng ngoại lệ:**
- **E1 – Sản phẩm không có trong danh sách:** không dán tem. Sản phẩm chưa có trong hệ thống thì PIC phụ nhờ Quản kho tạo trước, rồi mới nhập vào **Tồn kho lưu trữ**.
- **E2 – Tem đã được dùng cho món khác:** hệ thống báo tem đã gắn với món nào; PIC phụ dùng tem khác.
- **E3 – Tem không đọc được:** PIC phụ quét lại hoặc thay tem; có thể gõ tay mã EPC.
- **E4 – Thiếu ngày nhận:** hệ thống không cho lưu.
- **E5 – Số hàng thực nhận khác số trong danh sách:** PIC phụ chỉ gán đúng số món thực nhận; ghi chú chênh lệch để báo brand.
- **E6 – Hàng nhận về bị hỏng:** chọn tình trạng tương ứng (Móp / xước, Thiếu phụ kiện, Hư hỏng); bắt buộc ghi chú và nên chụp ảnh làm bằng chứng.

**Điều kiện sau:** mỗi món hàng thực nhận có một EPC, có đủ thông tin bắt buộc, trạng thái Trong kho.

```mermaid
flowchart TD
  A[Brand giao hàng về Trệt] --> B{Có trong danh sách?}
  B -- Không --> C[Chưa có sản phẩm thì Quản kho tạo trước] --> D[Nhập Tồn kho lưu trữ]
  B -- Có --> E[Dán tem từng món] --> F[Quét tem, chụp ảnh]
  F --> G[Chọn tem, chọn sản phẩm, tự điền]
  G --> H[Nhập phân loại, HSD, tình trạng...]
  H --> I{Đủ ô bắt buộc?}
  I -- Không --> H
  I -- Có --> J[Xác nhận nhập kho: Trong kho, ghi lịch sử]
```

---

## UC-04 · Xuất hàng đi Live Mega và xử lý sau live

![Flow 2: xuất live và nhận lại](../diagrams/flow/2-xuat-live.png)

**Tác nhân:** PIC phụ (tạo, soạn, xuất, nhận lại), PIC chính (duyệt) · **Yêu cầu liên quan:** FR-22 → FR-25, FR-34 · **Quy tắc:** BR-05, BR-13, BR-20, BR-22, BR-23, BR-26, BR-29, BR-30, BR-33

**Điều kiện trước:** hàng của phiên live đã ở trạng thái Trong kho.

**Luồng chính:**
1. PIC phụ tạo yêu cầu xuất: phiên Live Mega, studio, sản phẩm và số lượng (chỉ hàng của kho mình).
2. PIC chính nhận thông báo, xem yêu cầu kèm số tồn và **duyệt**.
3. PIC phụ soạn hàng, quét tem từng món; hệ thống đối chiếu với yêu cầu.
4. PIC phụ chọn mục đích Live Mega, chọn studio, bấm **Xác nhận xuất**.
5. Hệ thống chuyển vị trí các món sang studio, ghi mục đích, giờ, người.
6. Sau live, PIC phụ quét nhận lại từng món, ghi Chưa dùng / Đã dùng (Đã dùng bắt buộc ghi chú), chọn để lại studio hoặc về kho.
7. Hệ thống cập nhật trạng thái và vị trí; ghi lịch sử.

**Luồng thay thế:**
- **A1 – Trả brand ngay sau live:** ở bước 6, với món brand muốn nhận lại, PIC phụ tạo phiếu gửi lý do "Trả brand" (UC-08). *Cách làm cụ thể chờ chốt (ISS-06): gửi thẳng từ studio hay phải nhận về kho trước.*
- **A2 – Brand nghiệm thu:** brand xác nhận sản phẩm đã được review trên live; PIC ghi nhận vào ghi chú của phiên.

**Luồng ngoại lệ:**
- **E1 – PIC chính từ chối:** yêu cầu chuyển "Từ chối" kèm lý do; PIC phụ sửa và gửi lại.
- **E2 – Không đủ hàng:** khi số tồn ít hơn số yêu cầu, hệ thống cảnh báo khi duyệt. *Duyệt một phần chờ chốt (ISS-08).*
- **E3 – Quét nhầm món không thuộc yêu cầu / không ở trong kho / hết hạn:** hệ thống báo và không đưa món đó vào phiếu.
- **E4 – Quét thiếu so với yêu cầu:** hệ thống hiện số yêu cầu / số đã quét; xác nhận xuất theo số thực quét, phần thiếu được ghi lại.
- **E5 – Món mang ra không quay về sau live:** món vẫn ở trạng thái Tại studio; sau thời hạn cấu hình, hệ thống đưa vào danh sách "cần kiểm tra" (chưa coi là thất lạc).

**Điều kiện sau:** mọi món của phiên đều có trạng thái và vị trí rõ ràng: trong kho, tại studio, hoặc đang gửi trả brand.

```mermaid
flowchart TD
  A[PIC phụ tạo yêu cầu xuất] --> B{PIC chính duyệt?}
  B -- Từ chối --> A
  B -- Duyệt --> C[Soạn hàng, quét tem]
  C --> D[Chọn mục đích + studio, xác nhận xuất]
  D --> E[Live]
  E --> F{Sau live}
  F -- Trả về kho --> G[Quét nhận lại, ghi tình trạng] --> H[Trong kho]
  F -- Trả brand ngay --> I[Phiếu gửi Trả brand, mã vận đơn] --> J[Đã trả brand]
```

---

## UC-05 · Xuất hàng đi Live Daily và chuyển studio

Sơ đồ chung với Live Mega, xem UC-04.

**Tác nhân:** PIC phụ, PIC chính · **Yêu cầu liên quan:** FR-22 → FR-26 · **Quy tắc:** BR-05, BR-13, BR-20, BR-22

**Luồng chính:** bước 1–5 giống UC-04, mục đích là Live Daily (thường ở ST2, ST3).

6. Sau phiên live, nếu live tiếp ở studio khác, PIC phụ chọn các món và **chuyển sang studio mới**; mỗi lần chuyển quét tem và ghi một dòng lịch sử.
7. Khi không live tiếp, PIC phụ quét nhận lại về kho như bước 6 của UC-04.

**Luồng ngoại lệ:**
- **E1 – Chuyển nhầm studio:** chuyển lại sang đúng studio; cả hai lần đều có trong lịch sử.
- Các ngoại lệ E1–E5 của UC-04 cũng áp dụng.

**Điều kiện sau:** lịch sử thể hiện đầy đủ đường đi của món hàng qua các studio.

---

## UC-06 · Xuất hàng cho Event / Minigame

**Tác nhân:** PIC phụ, PIC chính, team Event (nhận) · **Yêu cầu liên quan:** FR-27, FR-34 · **Quy tắc:** BR-20, BR-23, BR-25, BR-31

**Điều kiện trước:** hàng event / minigame (gift box, quà) đã được nhận và nhập kho theo UC-03.

**Luồng chính:**
1. PIC phụ tạo yêu cầu xuất mục đích Event / Minigame.
2. PIC chính duyệt.
3. PIC phụ soạn hàng, quét tem.
4. PIC phụ tạo phiếu gửi, nhập **mã vận đơn** (bắt buộc), gửi sang team Event.
5. Hệ thống ghi các món rời kho với lý do Event / Minigame, trừ tồn, lưu lịch sử.

**Luồng thay thế:**
- **A1 – Minigame bốc quà khi có người trúng:** brand gửi số lượng quà; khi có người trúng, BK lấy quà và gửi; hệ thống trừ tồn sau khi xuất.

**Luồng ngoại lệ:**
- **E1 – Thiếu mã vận đơn:** không cho chuyển phiếu sang "Đã gửi".
- **E2 – Giao thất bại / hoàn về:** phiếu chuyển "Thất bại" hoặc "Hoàn về"; khi nhận lại, quét tem để món về Trong kho.

**Điều kiện sau:** món hàng rời kho, có mã vận đơn và lịch sử. Quà minigame không nhập kho BK (BR-31, chốt ISS-10 ngày 04/12/2026).

---

## UC-07 · Cho KOL mượn hàng

![Flow 3: cho KOL mượn hàng](../diagrams/flow/3-cho-muon.png)

**Tác nhân:** người mượn (KOL / KOC / host / team social), bất kỳ tài khoản nội bộ nào duyệt (Super Admin, Quản kho, PIC chính, PIC phụ) · **Yêu cầu liên quan:** FR-28 → FR-33 · **Quy tắc:** BR-02, BR-18, BR-19, BR-23, BR-24

**Điều kiện trước:** người mượn đã có trong danh sách người mượn và nhận được link riêng.

**Luồng chính:**
1. Người mượn mở link trên điện thoại.
2. Người mượn chọn sản phẩm (chỉ hàng đang có trong kho), số lượng, mục đích, ngày trả.
3. Hệ thống kiểm tra tồn và giới hạn; gửi yêu cầu tới kho của shop chứa sản phẩm.
4. Một tài khoản nội bộ xem được kho đó duyệt: Super Admin, Quản kho, PIC chính hoặc PIC phụ (BR-24).
5. PIC phụ soạn hàng, quét tem, bàn giao; người mượn ký nhận trên link; chụp ảnh / biên bản.
6. Hệ thống ghi khoản mượn "Đang mượn", hạn trả; nhắc trước hạn qua điện thoại / Zalo.
7. Người mượn trả hàng; PIC phụ quét tem, ghi tình trạng, ảnh / biên bản lúc trả.
8. Món hàng về Trong kho; khoản mượn "Đã trả".

**Luồng thay thế:**
- **A1 – Người mượn ở xa:** ở bước 5, PIC phụ tạo phiếu gửi, nhập mã vận đơn (bắt buộc).
- **A2 – Kho tạo yêu cầu thay người mượn:** người dùng nội bộ tạo yêu cầu từ trang người mượn; các bước sau giống luồng chính.

**Luồng ngoại lệ:**
- **E1 – Vượt tồn kho hoặc vượt giới hạn:** hệ thống báo, không cho gửi yêu cầu.
- **E2 – Không có hàng nào có thể mượn:** trang ghi rõ "Hiện chưa có hàng sẵn sàng cho mượn".
- **E3 – Người duyệt từ chối:** người mượn thấy trạng thái Từ chối và lý do.
- **E4 – Người mượn huỷ trước khi bàn giao:** yêu cầu chuyển "Đã huỷ".
- **E5 – Quá hạn trả:** khoản mượn chuyển "Quá hạn"; PIC và Quản kho nhận cảnh báo để đòi hàng.
- **E6 – Trả hỏng hoặc mất:** ghi tình trạng tương ứng, ghi vào hồ sơ người mượn; món hỏng / mất không về Trong kho. *Cách xử lý (bồi thường, khoá người mượn) chờ chốt (ISS-12).*
- **E7 – Link bị lộ:** người dùng nội bộ thu hồi mọi link của người mượn và tạo link mới.

**Điều kiện sau:** mỗi món cho mượn đều biết ai giữ, hạn trả, tình trạng khi giao và khi trả.

```mermaid
flowchart TD
  A[KOL mở link] --> B[Chọn sản phẩm, số lượng, ngày trả]
  B --> C{Trong tồn kho và giới hạn?}
  C -- Không --> B
  C -- Có --> D[Gửi tới kho của shop]
  D --> E{Duyệt?}
  E -- Từ chối --> F[KOL thấy lý do]
  E -- Duyệt --> G[Soạn, quét, bàn giao, ký nhận]
  G --> H{Đến hạn}
  H -- Quá hạn --> I[Cảnh báo đòi hàng] --> J
  H -- Trả đúng hạn --> J[Quét nhận lại, ghi tình trạng] --> K[Trong kho]
```

---

## UC-08 · Trả hàng về brand

Sơ đồ chung với hàng cận date, xem UC-09.

**Tác nhân:** PIC chính (quyết định), PIC phụ hoặc Quản kho (thực hiện) · **Yêu cầu liên quan:** FR-34, FR-37 · **Quy tắc:** BR-12, BR-23, BR-25

**Luồng chính:**
1. Có lý do trả brand: brand yêu cầu sau live, hoặc hàng cảnh báo có cờ "Cần trả brand".
2. PIC phụ tạo phiếu gửi lý do "Trả brand"; hệ thống tự điền người nhận là brand.
3. PIC phụ quét tem các món.
4. Phiếu được duyệt, đóng gói, nhập mã vận đơn (bắt buộc), chuyển "Đã gửi".
5. Khi phiếu "Đã giao", các món chuyển "Đã trả brand", rời kho; ghi lịch sử.

**Luồng ngoại lệ:**
- **E1 – Món không ở trong kho** (đang ở studio, đang cho mượn): hệ thống báo trạng thái hiện tại của món. *Có cho trả thẳng từ studio không chờ chốt (ISS-06).*
- **E2 – Thiếu mã vận đơn:** không cho chuyển "Đã gửi".
- **E3 – Giao thất bại / hoàn về:** món quay về Trong kho khi quét nhận lại.

---

## UC-09 · Xử lý hàng cận date và lưu kho quá hạn

![Flow 4: hàng cận date và trả brand](../diagrams/flow/4-can-date-tra-brand.png)

**Tác nhân:** Hệ thống, Quản kho, PIC chính, PIC phụ · **Yêu cầu liên quan:** FR-35 → FR-37 · **Quy tắc:** BR-01, BR-12, BR-17

**Luồng chính:**
1. Mỗi ngày, hệ thống tìm hàng cận date (HSD còn ≤ 90 ngày) và hàng lưu kho quá 3 tháng.
2. Hệ thống gửi thông báo và popup: PIC chính, PIC phụ thấy kho mình; Quản kho thấy cả 3 kho.
3. Quản kho báo PIC chính của kho tương ứng.
4. PIC chính xem cờ "Cần trả brand":
   - Có: PIC chính liên hệ brand, ghi kết quả (brand nhận lại / brand đồng ý thanh lý).
   - Không: PIC chính hoặc PIC phụ tự quyết thanh lý.
5. Thực hiện trả brand (UC-08) hoặc thanh lý (ghi lý do Thanh lý, món rời kho).
6. Hệ thống cập nhật trạng thái, lưu lịch sử, cập nhật danh sách hàng trả về brand.

**Luồng ngoại lệ:**
- **E1 – Brand không phản hồi:** PIC chính ghi chú ngày liên hệ; món vẫn trong danh sách cảnh báo đến khi có quyết định.
- **E2 – Món đang cho mượn hoặc ở studio:** món vẫn được cảnh báo; chỉ xử lý được sau khi về kho.

---

## UC-10 · Kiểm kê (Could)

**Tác nhân:** PIC chính, PIC phụ, Quản kho · **Yêu cầu liên quan:** FR-43 · **Quy tắc:** BR-22

**Luồng chính:**
1. Mở đợt kiểm kê cho một kho.
2. Quét toàn bộ hàng trong kho.
3. Hệ thống so sánh: món thiếu, món thừa, tem lạ.
4. Xử lý từng chênh lệch, ghi phiếu điều chỉnh có lịch sử.
5. Chốt đợt kiểm kê.

**Luồng ngoại lệ:**
- **E1 – Món không quét thấy:** đánh dấu "cần kiểm tra"; chỉ chuyển "Thất lạc" sau khi kiểm tra lại không tìm thấy.
- **E2 – Tem lạ (không thuộc hệ thống):** đưa vào danh sách "Chờ chọn sản phẩm" hoặc bỏ qua.


---

# 5. Mô hình dữ liệu


## 5.1. Sơ đồ quan hệ chính

Sơ đồ dưới đây chỉ thể hiện các bảng chính và quan hệ giữa chúng. ERD đầy đủ 37 bảng nằm trong [diagrams/ERD_Kho_BK.drawio](../diagrams/ERD_Kho_BK.drawio) (mở bằng diagrams.net); từ điển dữ liệu dạng Word nằm trong [diagrams/Tu_dien_du_lieu_ERD_Kho_BK.docx](../diagrams/Tu_dien_du_lieu_ERD_Kho_BK.docx).

```mermaid
erDiagram
  TEAMS ||--o{ SHOPS : "phụ trách"
  TEAMS ||--o{ USER_TEAMS : "có người"
  USERS ||--o{ USER_TEAMS : "thuộc kho"
  SHOPS ||--o{ SHOP_STAFF : "có PIC phụ"
  USERS ||--o{ SHOP_STAFF : "phụ trách shop"
  SHOPS ||--o{ PRODUCTS : "bán"
  BRANDS ||--o{ PRODUCTS : "của"
  PRODUCTS ||--o{ INVENTORY_ITEMS : "có món hàng"
  RFID_TAGS ||--o| INVENTORY_ITEMS : "thẻ riêng"
  LOCATIONS ||--o{ INVENTORY_ITEMS : "đang ở"
  RFID_TAGS ||--o| TAG_GROUPS : "thẻ chung"
  PRODUCTS ||--o{ TAG_GROUPS : "một nhóm một sản phẩm"
  PRODUCTS ||--o{ PRODUCT_VARIANTS : "có sản phẩm con"
  TAG_GROUPS ||--o{ GROUP_LOTS : "gồm dòng hàng"
  PRODUCT_VARIANTS ||--o{ GROUP_LOTS : "phân loại"
  GROUP_LOTS ||--o{ GROUP_STOCK : "số món đang ở đâu"
  GROUP_LOTS ||--o{ STOCK_DOCUMENT_ITEMS : "nằm trong phiếu"
  GROUP_LOTS ||--o{ ITEM_EVENTS : "lịch sử"
  TEAMS ||--o{ DEVICES : "có máy quét"
  INVENTORY_ITEMS ||--o{ ITEM_EVENTS : "lịch sử"
  STOCK_DOCUMENTS ||--o{ STOCK_DOCUMENT_LINES : "gồm"
  STOCK_DOCUMENT_LINES ||--o{ STOCK_DOCUMENT_ITEMS : "quét"
  INVENTORY_ITEMS ||--o{ STOCK_DOCUMENT_ITEMS : "nằm trong phiếu"
  LOAN_REQUESTS ||--o| STOCK_DOCUMENTS : "sinh phiếu mượn"
  LIVE_SESSIONS ||--o{ STOCK_DOCUMENTS : "xuất cho phiên"
  IMPORT_BATCHES ||--o{ IMPORT_ROWS : "gồm dòng"
  USERS ||--o{ AUDIT_LOGS : "đã sửa"
```

## 5.2. Các nhóm dữ liệu

| Nhóm | Bảng | Mục đích |
|---|---|---|
| Phân quyền | users, roles, permissions, role_permissions, teams (kho), user_teams | Ai được vào, vai trò gì, thuộc kho nào |
| Cấu hình | locations, categories, units, purposes, devices, system_settings | Vị trí, danh mục, máy quét, ngưỡng cảnh báo |
| Shop và sản phẩm | shops, shop_staff, brands, products, product_images, import_batches, import_rows | Dữ liệu nhập từ file và sửa tay |
| Tồn kho / RFID | rfid_tags, inventory_items, item_photos, product_variants, tag_groups, group_lots, group_stock, storage_stock | Thẻ riêng: từng món có tem. Thẻ chung: một nhóm một tem, đếm theo số lượng. Hàng lưu trữ: không tem |
| Phiếu / mượn | loan_requests, live_sessions, stock_documents, stock_document_lines, stock_document_items | Xuất, nhận lại, cho mượn, gửi đi |
| Thông báo / lịch sử | notifications, item_events, audit_logs, stocktakes, stocktake_scans | Cảnh báo, hành trình món hàng, nhật ký, kiểm kê |

**Lưu ý khi đọc ERD:**

- Bảng `teams` là **kho** (LUCKY, MIN, MIT).
- Vai trò KOL trong bảng `roles` được giữ để tương thích; theo thiết kế hiện tại, người mượn dùng **link riêng** và được lưu trong danh sách người mượn, không đăng nhập (xem ISS-11).
- Từ điển dưới đây khớp với file ERD. Sửa bảng thì sửa cả 4 nơi: chương này, ERD_Kho_BK.drawio, trang ERD trong User_flow_Kho_BK.drawio và từ điển Word.
- Bốn bảng `product_variants`, `tag_groups`, `group_lots`, `group_stock` thêm ngày 23/12/2026 cho **thẻ chung** (BR-29, BR-33). Quy tắc nghiệp vụ đã chốt; cách chia bảng là **đề xuất**, đội dev xem lại trước khi làm.

**Ví dụ thẻ chung:** một hộp son dán 1 thẻ, bên trong có 5 cây Đỏ cam. Đang mang 1 cây ra ST2 và 1 cây ra ST3.

| Bảng | Lưu gì | Số dòng |
|---|---|---|
| rfid_tags | Mã thẻ dán ngoài hộp | 1 |
| tag_groups | Hộp son, thuộc sản phẩm nào, để ở đâu | 1 |
| product_variants | Đỏ cam, mã SP-0301-01 | 1 |
| group_lots | 5 cây Đỏ cam, cùng hạn sử dụng, còn nguyên | 1 |
| group_stock | 3 cây trong kho; 1 cây ở ST2; 1 cây ở ST3 | 3 |

Nếu cây ở ST3 mang về đã dùng thử, hệ thống tách nó thành một dòng `group_lots` mới, giữ ngày nhận gốc.

## 5.3. Từ điển dữ liệu

### Nhóm 1. Phân quyền


#### `users` · Người dùng

Mỗi tài khoản đăng nhập: Super Admin, Quản kho, các PIC chính, các PIC phụ.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã người dùng, hệ thống tự sinh. |
| full_name | varchar(120) |  | Có | Họ tên hiển thị. |
| email | varchar(150) | UQ | Có | Email đăng nhập, không trùng. |
| password_hash | varchar(255) |  | Có | Mật khẩu đã mã hoá. |
| status | varchar(20) |  | Có | active (đang dùng) / locked (đã khoá). |
| created_at | timestamp |  | Có | Thời điểm tạo tài khoản. |

#### `roles` · Vai trò

Danh sách vai trò, từ cao xuống thấp: SUPER_ADMIN, WAREHOUSE_MANAGER (Quản kho), LEADER (PIC chính), PIC (PIC phụ), KOL (chỉ tạo yêu cầu mượn). Chỉ vai trò ngang quyền hoặc cao hơn được sửa dữ liệu.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã vai trò. |
| code | varchar(40) | UQ | Có | Mã dùng trong code: SUPER_ADMIN, WAREHOUSE_MANAGER, LEADER, PIC, KOL. |
| level | smallint |  | Có | Cấp quyền, số lớn hơn là cao hơn. Dùng để kiểm tra "chỉ ngang quyền hoặc cao hơn được sửa". |
| name | varchar(80) |  | Có | Tên hiển thị: Super Admin, Quản kho, PIC chính, PIC phụ, KOL. |

#### `permissions` · Quyền

Từng thao tác có thể cấp quyền, ví dụ shop.import, item.assign, loan.approve, liquidation.manage.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã quyền. |
| code | varchar(60) | UQ | Có | Mã quyền. |
| description | varchar(255) |  | Không | Mô tả bằng tiếng Việt. |

#### `role_permissions` · Quyền của vai trò

Vai trò nào có những quyền nào. Ví dụ chỉ Super Admin có shop.import; chỉ PIC chính có stock_out.approve (duyệt xuất kho); KOL chỉ có loan.request.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| role_id | bigint | PK, FK | Có | Tham chiếu roles.id. |
| permission_id | bigint | PK, FK | Có | Tham chiếu permissions.id. |

#### `teams` · Kho

Kho (nhánh): ban đầu LUCKY, MIN (Lầu 6), MIT (G). Super Admin tạo được kho mới trên trang ADMIN (Toà – Tầng – Tên kho – PIC chính, PIC phụ). Mỗi kho có 1 PIC chính và các PIC phụ (không giới hạn số lượng). Người dùng chỉ thấy dữ liệu của kho mình (trừ Super Admin, Quản kho).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã kho. |
| code | varchar(20) | UQ | Có | LUCKY, MIN, MIT. |
| name | varchar(80) |  | Có | Tên hiển thị. |
| location_id | bigint | FK | Có | Lầu đặt kho, tham chiếu locations.id (L6 hoặc G). |
| leader_user_id | bigint | FK | Không | PIC chính của kho, tham chiếu users.id. |

#### `user_teams` · Người dùng thuộc kho

Mỗi người thuộc kho nào, vai trò gì ở kho đó. Leader và PIC phụ chỉ có 1 dòng (1 kho); Super Admin và Quản kho áp dụng cho cả 3 kho.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| user_id | bigint | PK, FK | Có | Tham chiếu users.id. |
| team_id | bigint | PK, FK | Có | Tham chiếu teams.id. |
| role_id | bigint | FK | Có | Vai trò tại kho này, tham chiếu roles.id. |

### Nhóm 2. Cấu hình


#### `locations` · Vị trí

Chỉ chia theo lầu: Tầng trệt (hàng về), Lầu 6 (kho LUCKY, MIN), G (kho MIT), 3 phòng live ST2, ST3, ST5 (lầu 2, 3, 5), chọn ngay lúc quét xuất live. Hàng trả về sau live để chung kệ ở lầu kho, không cần vị trí chi tiết. Super Admin thêm được vị trí mới khi tạo kho mới.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã vị trí. |
| code | varchar(20) | UQ | Có | TRET, L6, G, ST2, ST3, ST5. |
| building | varchar(40) |  | Không | Toà (khi tạo kho mới). |
| floor | varchar(20) |  | Không | Tầng, ví dụ 6, G, 2. |
| name | varchar(120) |  | Có | Tên hiển thị, ví dụ "Lầu 6", "Studio 2". |
| type | varchar(20) |  | Có | receiving (tầng trệt) / warehouse (lầu kho) / studio. |

#### `categories` · Ngành và danh mục

Ngành → Danh mục cấp 1 → cấp 2. Ngành của shop lấy từ danh sách shop; danh mục của sản phẩm lấy từ deal list.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã danh mục. |
| parent_id | bigint | FK | Không | Danh mục cha, tham chiếu categories.id. |
| name | varchar(120) |  | Có | Tên, ví dụ HB, Sắc Đẹp, Trang điểm. |
| level | smallint |  | Có | 1 = Ngành, 2 = Danh mục cấp 1, 3 = Danh mục cấp 2. |

#### `units` · Đơn vị

Đơn vị tính: Chai, Lọ, Tuýp, Hũ, Thỏi, Hộp, Gói, Bộ, Cái, Đôi.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã đơn vị. |
| name | varchar(40) | UQ | Có | Tên đơn vị. |

#### `purposes` · Loại hàng / mục đích

Mục đích xuất / sử dụng: Live Mega, Live Daily, Event / Minigame (team Event), KOL mượn.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã mục đích. |
| code | varchar(30) | UQ | Có | LIVE_MEGA, LIVE_DAILY, EVENT_MINIGAME, KOL_LOAN. |
| name | varchar(60) |  | Có | Tên hiển thị. |

#### `devices` · Máy quét RFID

Mỗi kho có 1 máy quét cầm tay. Máy dùng token riêng để gửi EPC lên hệ thống, nhờ đó biết thẻ được quét ở kho nào.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã máy. |
| code | varchar(20) | UQ | Có | Ví dụ HH-LUCKY. |
| team_id | bigint | FK | Có | Kho sở hữu máy, tham chiếu teams.id. |
| api_token | varchar(255) |  | Có | Token đã mã hoá. |
| status | varchar(20) |  | Có | active / disabled. |

#### `system_settings` · Cấu hình hệ thống

Các thông số Super Admin cấu hình trên trang ADMIN: ngưỡng cảnh báo và giới hạn mượn. Dạng khoá – giá trị để thêm thông số mới không phải sửa bảng.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| key | varchar(60) | PK | Có | near_expiry_days (vd 90), storage_months_return_brand (vd 3), storage_months_no_return (vd 3), loan_max_qty, loan_max_days. |
| value | varchar(255) |  | Có | Giá trị cấu hình. |
| updated_by | bigint | FK | Có | Super Admin sửa gần nhất, tham chiếu users.id. |
| updated_at | timestamp |  | Có | Thời điểm sửa. |

### Nhóm 3. Shop và sản phẩm


#### `shops` · Shop

Danh sách shop do Super Admin tải CSV lên hoặc tạo thủ công trên trang ADMIN (PIC chính, PIC phụ chỉ xem). Mỗi shop thuộc một kho (PIC của kho đó phụ trách) và có ngành hàng. Tải lại file thì kho / PIC thay đổi được cập nhật tự động.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| shop_id | varchar(20) | PK | Có | Shop ID trên Shopee, ví dụ 462006215. |
| shop_name | varchar(150) |  | Có | Tên shop. |
| team_id | bigint | FK | Có | Kho phụ trách, tham chiếu teams.id. |
| industry_id | bigint | FK | Không | Ngành hàng, tham chiếu categories.id (cấp 1). |
| status | varchar(20) |  | Có | active / inactive. |
| import_batch_id | bigint | FK | Không | Đợt tải danh sách shop, tham chiếu import_batches.id. |
| created_at | timestamp |  | Có | Thời điểm tạo. |

#### `shop_staff` · PIC phụ của shop

> **Không còn dùng (chốt 16/12/2026):** PIC phụ quản lý chung mọi shop của PIC chính, nên không cần lưu ai phụ trách shop nào. PIC phụ thấy shop nào là suy ra từ PIC chính của mình. Bảng còn trong sơ đồ ERD chỉ để tham khảo, không cần làm.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| shop_id | varchar(20) | PK, FK | Có | Tham chiếu shops.shop_id. |
| user_id | bigint | PK, FK | Có | PIC phụ, tham chiếu users.id. |

#### `brands` · Thương hiệu

Tên Brand (CLIO, Dove…) để hiển thị và tìm kiếm. Không dùng để phân quyền; quyền đi theo shop.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã Brand. |
| name | varchar(120) | UQ | Có | Tên Brand, viết hoa chuẩn. |

#### `products` · Mẫu sản phẩm

Mỗi loại sản phẩm (chưa phải từng món), gắn với một shop. Nguồn: deal list Super Admin upload CSV, hoặc Super Admin tạo thủ công. Super Admin đánh dấu sản phẩm nào cần trả lại Brand.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã nội bộ. |
| bk_code | varchar(30) | UQ | Có | Mã BK tự sinh. |
| shop_id | varchar(20) | FK | Có | Shop, tham chiếu shops.shop_id. Quyết định kho và PIC phụ trách. |
| item_id | varchar(20) |  | Không | Item ID trên Shopee. Ghép với canonical_uid để xét trùng khi import; được phép trùng nếu khác mã canonical. |
| model_id | varchar(20) |  | Không | Model ID (biến thể). Cần chốt: 1 mẫu = 1 Item hay 1 Model. |
| canonical_uid | varchar(64) | UQ (item_id, canonical_uid) | Không | Mã gốc canonical. Một mã có thể có nhiều Item ID, nên không đặt duy nhất cho riêng cột này; trùng cả hai cột mới là trùng (chốt lại 28/12/2026). Được để trống, cả khi nhập bằng file lẫn tạo tay (chốt lại 21/12/2026). |
| name | varchar(500) |  | Có | Tên sản phẩm. |
| brand_id | bigint | FK | Không | Brand, tham chiếu brands.id. |
| category_id | bigint | FK | Không | Danh mục cấp 2, tham chiếu categories.id. |
| unit_id | bigint | FK | Không | Đơn vị, tham chiếu units.id. |
| product_url | text |  | Không | Link sản phẩm. |
| image_url | text |  | Không | Ảnh đại diện. |
| list_price | numeric(12,0) |  | Không | Giá gốc. Tự map từ deal list hoặc nhập tay. |
| deal_price | numeric(12,0) |  | Không | Giá deal. Tự map từ deal list hoặc nhập tay. |
| source | varchar(20) |  | Có | deal_list (import CSV) / manual (Super Admin tạo tay). |
| must_return_brand | boolean |  | Có | Cần trả lại Brand hay không. Quyết định nhánh xử lý khi cận date / lưu quá hạn. |
| import_batch_id | bigint | FK | Không | File gần nhất đã tạo / ghi đè sản phẩm này, tham chiếu import_batches.id. |
| created_by | bigint | FK | Có | Người tạo, tham chiếu users.id. |

#### `product_images` · Album ảnh sản phẩm

Nhiều ảnh cho mỗi mẫu sản phẩm; ảnh có sort nhỏ nhất là ảnh bìa.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã ảnh. |
| product_id | bigint | FK | Có | Tham chiếu products.id. |
| url | text |  | Có | Đường dẫn ảnh. |
| sort | smallint |  | Có | Thứ tự, 0 = ảnh bìa. |
| variant_id | bigint | FK | Không | Ảnh riêng của sản phẩm con, tham chiếu product_variants.id. Trống là ảnh chung của sản phẩm. |

#### `import_batches` · Đợt import

Mỗi file Super Admin tải lên (shop + PIC + deal list). Tải nhiều file, nhiều lần đều lưu lại file gốc, kể cả khi file mới ghi đè dữ liệu của file cũ. PIC không import.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã đợt. |
| kind | varchar(20) |  | Có | shops_dealist (shop + PIC + deal list) / shops (chỉ shop) / products (chỉ deal list). |
| file_name | varchar(255) |  | Có | Tên file. |
| file_url | text |  | Có | Đường dẫn file gốc đã lưu, để tải lại / đối chiếu sau này. |
| created_by | bigint | FK | Có | Người tải, tham chiếu users.id. |
| status | varchar(20) |  | Có | validating / confirmed / cancelled. |
| created_at | timestamp |  | Có | Thời điểm tải lên. |

#### `import_rows` · Dòng import

Từng dòng của mỗi file và kết quả xử lý: tạo mới, ghi đè (dữ liệu khác file trước), không đổi, hoặc lỗi.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| batch_id | bigint | FK | Có | Tham chiếu import_batches.id. |
| row_no | int |  | Có | Số dòng trong file. |
| raw_json | jsonb |  | Có | Dữ liệu gốc. |
| product_id | bigint | FK | Không | Sản phẩm được tạo / ghi đè, tham chiếu products.id. |
| action | varchar(20) |  | Có | created (tạo mới) / overwritten (ghi đè) / unchanged (không đổi) / error (lỗi). |
| errors | jsonb |  | Không | Lỗi: thiếu shop_id, thiếu item_id, trùng cả item_id lẫn canonical_uid, sai định dạng… |

### Nhóm 4. Tồn kho và RFID


#### `rfid_tags` · Thẻ RFID

Mỗi mã EPC đã được quét. Một thẻ gắn cho một món (thẻ riêng) hoặc cho một nhóm (thẻ chung). Danh sách "Thẻ vừa quét" là các thẻ chưa gán của kho mình.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| epc | varchar(32) | PK | Có | Mã EPC trên tem. |
| device_id | bigint | FK | Có | Máy quét, tham chiếu devices.id. Suy ra kho đã quét. |
| scanned_by | bigint | FK | Không | Người quét, tham chiếu users.id. |
| scanned_at | timestamp |  | Có | Thời điểm quét lần đầu. |
| status | varchar(20) |  | Có | unassigned (chưa gán) / assigned (đã gán) / removed (đã tháo tem). |

#### `inventory_items` · Món hàng thật

Mỗi món hàng dùng thẻ riêng, gắn một EPC (hàng dùng thẻ chung nằm ở tag_groups và group_lots): thuộc shop nào, đang ở đâu, tình trạng, ai giữ, nhận ngày nào (để tính mốc 3 tháng thanh lý).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã món hàng. |
| epc | varchar(32) | FK, UQ | Có | Tham chiếu rfid_tags.epc. |
| product_id | bigint | FK | Có | Mẫu sản phẩm, tham chiếu products.id. |
| team_id | bigint | FK | Có | Kho, lấy theo shop của sản phẩm, tham chiếu teams.id. |
| location_id | bigint | FK | Có | Vị trí hiện tại: L6 / G / ST2 / ST3 / ST5, tham chiếu locations.id. |
| purpose_id | bigint | FK | Không | Mục đích sử dụng hiện tại (Live Mega / Live Daily / Event / KOL mượn), tham chiếu purposes.id. |
| variant | varchar(200) |  | Không | Phân loại size / màu, PIC nhập lúc dán tem. |
| expiry_date | date |  | Không | Hạn sử dụng. Cảnh báo cận date theo near_expiry_days trong system_settings. |
| condition | varchar(20) |  | Có | unused (chưa dùng) / used (đã dùng) / damaged (hỏng). |
| received_at | date |  | Có | Ngày nhận vào kho. Quá mốc lưu kho (system_settings) thì cảnh báo. |
| disposition | varchar(20) |  | Không | Hướng xử lý khi cận date / quá hạn: liquidate (thanh lý) / return_brand (trả Brand). |
| received_tracking_no | varchar(40) |  | Không | Mã vận đơn nhận (không bắt buộc). |
| status | varchar(20) |  | Có | Trạng thái hiện tại (xem Phụ lục A). |
| holder_user_id | bigint | FK | Không | KOL đang mượn, tham chiếu users.id. |
| assigned_by | bigint | FK | Có | Người nhận hàng và gán thẻ (PIC phụ / PIC chính / Quản kho), tham chiếu users.id. |
| assigned_at | timestamp |  | Có | Thời điểm gán thẻ. |
| note | text |  | Không | Ghi chú tình trạng. |

#### `item_photos` · Ảnh thực tế của món hàng

Ảnh chụp lúc nhận và gán thẻ, làm bằng chứng tình trạng.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã ảnh. |
| item_id | bigint | FK | Có | Tham chiếu inventory_items.id. |
| url | text |  | Có | Đường dẫn ảnh. |

#### `product_variants` · Sản phẩm con (phân loại)

Mỗi phân loại (màu, size) của một sản phẩm dùng thẻ chung. Mã con do hệ thống tự sinh; cùng sản phẩm, cùng phân loại thì dùng chung một mã ở mọi nhóm.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã sản phẩm con. |
| product_id | bigint | FK | Có | Mẫu sản phẩm, tham chiếu products.id. |
| code | varchar(30) | UQ | Có | Mã con = mã sản phẩm + số thứ tự phân loại, ví dụ SP-0301-01. |
| name | varchar(200) |  | Có | Tên phân loại, ví dụ Đỏ cam, Size 38. Không trùng trong cùng một sản phẩm. |
| created_at | timestamp |  | Có | Thời điểm tạo. |

#### `tag_groups` · Nhóm dùng thẻ chung

Mỗi hộp, túi zip hoặc khay dán một thẻ chung. Nhóm chỉ chứa một sản phẩm. Hết hàng thì nhóm vẫn giữ thẻ để nhập bổ sung; còn món thì không được gỡ thẻ, tính cả món đang ở ngoài.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã nội bộ của nhóm. |
| epc | varchar(32) | FK, UQ | Có | Thẻ dán ngoài nhóm, tham chiếu rfid_tags.epc. Thẻ luôn ở lại nhóm, không đi theo món. |
| code | varchar(20) | UQ | Có | Mã nhóm hiện trên màn hình. |
| kind | varchar(10) |  | Có | box (hộp) / zip (túi zip) / tray (khay). |
| product_id | bigint | FK | Có | Sản phẩm duy nhất của nhóm, tham chiếu products.id. |
| team_id | bigint | FK | Có | Kho, tham chiếu teams.id. |
| location_id | bigint | FK | Có | Nơi để nhóm, tham chiếu locations.id. |
| status | varchar(20) |  | Có | active (đang dùng, kể cả khi hết hàng) / removed (đã gỡ thẻ). |
| created_by | bigint | FK | Có | Người gắn thẻ, tham chiếu users.id. |
| created_at | timestamp |  | Có | Thời điểm gắn thẻ. |

#### `group_lots` · Dòng hàng trong nhóm

Mỗi dòng là những món giống hệt nhau: cùng phân loại, hạn sử dụng, tình trạng, ngày mở và cùng đợt nhập. Khác một trong các điểm đó thì tách dòng. Khi xuất, lấy dòng hết hạn sớm nhất trước, tính cả hạn sau mở.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng hàng. |
| group_id | bigint | FK | Có | Tham chiếu tag_groups.id. |
| variant_id | bigint | FK | Có | Sản phẩm con, tham chiếu product_variants.id. Phải thuộc đúng sản phẩm của nhóm. |
| qty_received | int |  | Có | Số món lúc nhập (dòng tách: số món được tách sang). |
| expiry_date | date |  | Không | Hạn sử dụng (BR-15). |
| conditions | jsonb |  | Có | Tình trạng, chọn được nhiều: Còn nguyên, Đã mở seal, Đã dùng thử, Móp / xước vỏ hộp, Thiếu phụ kiện, Hư hỏng. |
| condition_note | text |  | Không | Ghi chú tình trạng; bắt buộc khi có Đã dùng thử. |
| opened_at | date |  | Không | Ngày mở bao bì / bóc seal. |
| pao_value | smallint |  | Không | Thời hạn sau mở (PAO), phần số. |
| pao_unit | varchar(10) |  | Không | day / month / year. Hạn sau mở = opened_at + PAO, hệ thống tự tính. |
| received_at | timestamp |  | Có | Ngày giờ nhận của đợt nhập. Dùng tính mốc lưu kho; hàng trả về giữ ngày gốc. |
| received_tracking_no | varchar(40) |  | Không | Mã vận đơn nhận (không bắt buộc). |
| split_from_id | bigint | FK | Không | Dòng gốc khi tách, tham chiếu group_lots.id. |
| created_by | bigint | FK | Có | Người nhập, tham chiếu users.id. |

#### `group_stock` · Số món đang ở đâu

Mỗi dòng hàng có bao nhiêu món đang ở trạng thái nào, tại đâu, theo phiếu nào. Tồn kho của nhóm = tổng qty có trạng thái Trong kho. Ví dụ: 5 cây son thì 3 cây trong kho, 1 cây ở ST2, 1 cây ở ST3 là 3 dòng.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| lot_id | bigint | FK | Có | Tham chiếu group_lots.id. |
| status | varchar(20) |  | Có | Dùng chung bộ trạng thái của inventory_items.status (Phụ lục A). |
| location_id | bigint | FK | Không | Đang ở đâu, tham chiếu locations.id. Trống khi hàng đã giao ra ngoài. |
| document_id | bigint | FK | Không | Phiếu đang giữ số món này, tham chiếu stock_documents.id. Trống khi trong kho. |
| qty | int |  | Có | Số món, không âm. Không trùng bộ (lot_id, status, location_id, document_id). |

#### `storage_stock` · Tồn kho lưu trữ

Hàng không có trong file deal list: không dán tem RFID, PIC hoặc Quản kho nhập tay, quản lý theo số lượng. Sản phẩm phải có sẵn trong hệ thống (BR-16).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| team_id | bigint | FK | Có | Kho, tham chiếu teams.id. |
| shop_id | varchar(20) | FK | Không | Shop (nếu biết), tham chiếu shops.shop_id. |
| product_name | varchar(500) |  | Có | Tên sản phẩm, lấy từ sản phẩm có sẵn đã chọn, không gõ tự do. |
| qty | int |  | Có | Số lượng. |
| expiry_date | date |  | Không | Hạn sử dụng. |
| must_return_brand | boolean |  | Có | Cần trả lại Brand hay không. |
| received_at | date |  | Có | Ngày nhận. |
| status | varchar(20) |  | Có | in_stock / liquidated / returned_brand. |
| note | text |  | Không | Ghi chú. |
| created_by | bigint | FK | Có | Người nhập, tham chiếu users.id. |

### Nhóm 5. Phiếu xuất – nhập và yêu cầu mượn


#### `live_sessions` · Phiên livestream

Phiên live (Live Mega: ngày đôi, đầu tháng, cuối tháng, ngày 15; Live Daily) và phòng live (ST2 / ST3 / ST5). Mỗi phiên có danh sách shop / sản phẩm riêng do Super Admin tải lên. Mỗi phiên có 3 người của 3 kho, kho nào xuất hàng của kho đó. Không bắt buộc: phiếu xuất live chỉ cần chọn phòng live.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã phiên. |
| name | varchar(150) |  | Có | Tên phiên. |
| live_type | varchar(10) |  | Có | mega / daily. |
| start_at | timestamp |  | Có | Thời điểm bắt đầu. |
| studio_location_id | bigint | FK | Có | Studio ST2 / ST3 / ST5, tham chiếu locations.id. |

#### `stock_documents` · Phiếu

Một lần hàng ra hoặc vào kho, của đúng một kho. Phiếu xuất phải được PIC chính duyệt rồi PIC phụ mới soạn và xuất. Lưu loại phiếu, mục đích, người, giờ, vị trí đi – đến, mã vận đơn chuyển (bắt buộc khi ship đi).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã nội bộ. |
| code | varchar(20) | UQ | Có | Mã phiếu, ví dụ PX-LUCKY-0001. |
| type | varchar(30) |  | Có | Loại phiếu (xem Phụ lục B). |
| status | varchar(20) |  | Có | Trạng thái (xem Phụ lục B). |
| team_id | bigint | FK | Có | Kho của phiếu, tham chiếu teams.id. |
| purpose_id | bigint | FK | Không | Mục đích, tham chiếu purposes.id. |
| from_location_id | bigint | FK | Không | Vị trí đi, tham chiếu locations.id. |
| to_location_id | bigint | FK | Không | Vị trí đến, tham chiếu locations.id. Phiếu xuất live: phòng live ST2 / ST3 / ST5 chọn lúc xuất. |
| live_session_id | bigint | FK | Không | Phiên live, tham chiếu live_sessions.id. |
| created_by | bigint | FK | Có | Người tạo / quét, tham chiếu users.id. |
| approved_by | bigint | FK | Không | PIC chính duyệt xuất kho, tham chiếu users.id. |
| loan_request_id | bigint | FK | Không | Yêu cầu mượn của KOL (nếu có), tham chiếu loan_requests.id. |
| shipping_tracking_no | varchar(40) |  | Không | Mã vận đơn chuyển: bắt buộc khi ship (Event cho team Event, KOL ở ngoài, trả Brand). |
| created_at | timestamp |  | Có | Thời điểm tạo. |

#### `stock_document_lines` · Dòng sản phẩm trong phiếu

Phiếu gồm những sản phẩm nào, số lượng bao nhiêu (dùng cho phiếu mượn, Event, trả Brand).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| document_id | bigint | FK | Có | Tham chiếu stock_documents.id. |
| product_id | bigint | FK | Có | Tham chiếu products.id. |
| qty | int |  | Có | Số lượng dự kiến. |

#### `stock_document_items` · EPC đã quét cho phiếu

Từng món (thẻ riêng) hoặc số món của từng dòng hàng (thẻ chung) trong phiếu, kèm tình trạng khi nhận lại (đã dùng / chưa dùng).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| line_id | bigint | FK | Có | Tham chiếu stock_document_lines.id. |
| item_id | bigint | FK | Không | Món dùng thẻ riêng, tham chiếu inventory_items.id. Trống khi là hàng của nhóm (dùng lot_id). |
| lot_id | bigint | FK | Không | Dòng hàng của nhóm (thẻ chung), tham chiếu group_lots.id. Mỗi dòng có đúng một trong hai: item_id hoặc lot_id. |
| qty | int |  | Có | Số món. Thẻ riêng luôn là 1; thẻ chung là số món lấy ra hoặc nhận lại. Nhận lại khác tình trạng thì tách nhiều dòng. |
| scanned_by | bigint | FK | Có | Người quét, tham chiếu users.id. |
| scanned_at | timestamp |  | Có | Thời điểm quét. |
| condition_after | varchar(20) |  | Không | Tình trạng khi nhận lại: unused / used / damaged. |

#### `loan_requests` · Yêu cầu mượn của KOL

KOL nội bộ tạo yêu cầu mượn trên link riêng. Yêu cầu tự gửi tới kho của shop chứa sản phẩm; tài khoản nào của kho cũng duyệt được. Có cảnh báo khi số lượng vượt tồn kho hoặc vượt giới hạn cấu hình.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã yêu cầu. |
| kol_user_id | bigint | FK | Có | KOL tạo yêu cầu, tham chiếu users.id. |
| shop_id | varchar(20) | FK | Có | Shop của sản phẩm, tham chiếu shops.shop_id. |
| product_id | bigint | FK | Có | Sản phẩm muốn mượn, tham chiếu products.id. |
| qty | int |  | Có | Số lượng muốn mượn (≤ loan_max_qty). |
| due_at | date |  | Có | Hạn trả (≤ loan_max_days). |
| status | varchar(20) |  | Có | pending / approved / rejected / on_loan / overdue / returned. |
| approver_id | bigint | FK | Không | PIC chính duyệt, tham chiếu users.id. |
| ship_needed | boolean |  | Có | Có ship ra ngoài không (nếu có thì bắt buộc mã vận đơn). |
| created_at | timestamp |  | Có | Thời điểm tạo. |

### Nhóm 6. Thông báo, lịch sử và kiểm kê


#### `notifications` · Thông báo

Thông báo / popup trong app theo ngưỡng Super Admin cấu hình: hàng cận date, hàng cần trả Brand lưu quá hạn, hàng không cần trả Brand lưu quá hạn, yêu cầu mượn chờ duyệt, KOL quá hạn trả.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã thông báo. |
| user_id | bigint | FK | Có | Người nhận, tham chiếu users.id. |
| type | varchar(30) |  | Có | near_expiry / overdue_return_brand / overdue_no_return / loan_request / loan_overdue. |
| entity | varchar(40) |  | Có | Bảng liên quan, ví dụ inventory_items, products. |
| entity_id | varchar(40) |  | Có | Mã dòng liên quan. |
| message | varchar(255) |  | Có | Nội dung hiển thị. |
| read_at | timestamp |  | Không | Thời điểm đã đọc. |
| created_at | timestamp |  | Có | Thời điểm tạo. |

#### `item_events` · Lịch sử từng món hàng

Mỗi lần món hàng hoặc dòng hàng của nhóm thay đổi (gán thẻ, xuất live, nhận lại, chuyển lầu Daily, cho mượn, trả Brand, thanh lý) thêm một dòng. Chỉ thêm, không sửa, không xoá.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã sự kiện. |
| item_id | bigint | FK | Không | Món dùng thẻ riêng, tham chiếu inventory_items.id. Trống khi là hàng của nhóm (dùng lot_id). |
| lot_id | bigint | FK | Không | Dòng hàng của nhóm (thẻ chung), tham chiếu group_lots.id. Mỗi dòng có đúng một trong hai: item_id hoặc lot_id. |
| qty | int |  | Có | Số món của lần thay đổi. Thẻ riêng luôn là 1. |
| event_type | varchar(30) |  | Có | Loại sự kiện (xem Phụ lục C). |
| from_location_id | bigint | FK | Không | Vị trí trước, tham chiếu locations.id. |
| to_location_id | bigint | FK | Không | Vị trí sau, tham chiếu locations.id. |
| document_id | bigint | FK | Không | Phiếu liên quan, tham chiếu stock_documents.id. |
| user_id | bigint | FK | Có | Người thực hiện, tham chiếu users.id. |
| created_at | timestamp |  | Có | Thời điểm. |

#### `audit_logs` · Nhật ký chỉnh sửa

Ai sửa shop, sản phẩm, món hàng, phân quyền; sửa gì, lúc nào. Dùng để xem lịch sử khi nhiều PIC phụ cùng sửa sản phẩm, món hàng của shop chung.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| user_id | bigint | FK | Có | Người sửa, tham chiếu users.id. |
| entity | varchar(40) |  | Có | Bảng bị sửa. |
| entity_id | varchar(40) |  | Có | Mã dòng bị sửa. |
| action | varchar(20) |  | Có | create / update / delete. |
| changes | jsonb |  | Không | Từng trường đã sửa kèm giá trị cũ và mới, vd {"deal_price": [274890, 259000]}. |
| created_at | timestamp |  | Có | Thời điểm sửa. |

#### `stocktakes` · Đợt kiểm kê

Một lần kiểm kê một lầu của một kho bằng máy quét.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã đợt. |
| team_id | bigint | FK | Có | Tham chiếu teams.id. |
| location_id | bigint | FK | Có | Lầu kiểm kê, tham chiếu locations.id. |
| status | varchar(20) |  | Có | scanning / closed. |
| created_by | bigint | FK | Có | Tham chiếu users.id. |
| created_at | timestamp |  | Có | Thời điểm bắt đầu. |

#### `stocktake_scans` · Kết quả quét kiểm kê

Mỗi EPC quét được (hoặc lẽ ra phải có) và kết quả so sánh. Thẻ chung chỉ cho biết nhóm có mặt; cách đếm số món bên trong chưa chốt.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| stocktake_id | bigint | FK | Có | Tham chiếu stocktakes.id. |
| epc | varchar(32) |  | Có | Mã EPC. |
| item_id | bigint | FK | Không | Tham chiếu inventory_items.id. |
| result | varchar(20) |  | Có | matched / missing / extra / unknown. |
| group_id | bigint | FK | Không | Nhóm của thẻ vừa quét, tham chiếu tag_groups.id. Có giá trị thì item_id trống. |


---

# 6. Đặc tả màn hình


Danh sách màn hình của ba nơi sử dụng. Mỗi màn hình ghi: mục đích, các thành phần chính, các trường và kiểm tra dữ liệu, và yêu cầu liên quan. Bản mẫu giao diện trang ADMIN tham khảo: `admin.html` trong thư mục dự án Kho BK.

## 6.1. Dùng chung

### SCR-01 · Đăng nhập
**Yêu cầu:** FR-01, FR-02, FR-03

| Thành phần | Mô tả / kiểm tra |
|---|---|
| Email | Bắt buộc, đúng định dạng email |
| Mật khẩu | Bắt buộc; có nút hiện / ẩn mật khẩu |
| Nút Đăng nhập | Sai thông tin: "Email hoặc mật khẩu không đúng". Tài khoản khoá: "Tài khoản đã bị khoá" |
| Quên mật khẩu | Nhập email để nhận link đặt lại |
| Sau khi đăng nhập | Chuyển tới trang theo vai trò (FR-02) |

## 6.2. Trang ADMIN (Super Admin)

Menu được xếp theo thứ tự công việc:

| Nhóm menu | Màn hình |
|---|---|
| (đầu menu) | SCR-A01 Tổng quan |
| Dữ liệu (làm mỗi phiên live) | SCR-A05 Nhập file · SCR-A06 Shop & PIC · SCR-A07 Sản phẩm · SCR-A08 Thương hiệu |
| Thiết lập (làm một lần) | SCR-A02 Kho & studio · SCR-A03 Tài khoản · SCR-A04 Danh mục và Cấu hình |
| Theo dõi (chỉ xem) | SCR-A09 Tra cứu hàng · SCR-A10 Nhật ký |

### SCR-A01 · Tổng quan
**Yêu cầu:** FR-41

- Bộ lọc kho (chọn nhóm theo tòa / tầng).
- Khung **Hàng đang quản lý**: tổng số món, chia thành Thẻ riêng, Thẻ chung (kèm số nhóm), Không thẻ; bấm dòng nào mở trang Đơn vị lọc theo dòng đó.
- Thẻ số liệu: số shop, sản phẩm, món trong kho, ở studio, đang cho mượn. Đếm theo món, không đếm theo thẻ.
- Danh sách "Cần chú ý": hàng cận date, lưu kho quá hạn, khoản mượn quá hạn, yêu cầu chờ duyệt lâu, shop chưa có PIC chính, sản phẩm thiếu thông tin.
- Sản phẩm theo shop: chỉ gồm shop đã có hàng nhập kho.
- Lần nhập file gần nhất và kết quả.
- Nút vào nhanh **Nhập file phiên live**.

### SCR-A02 · Kho & studio
**Yêu cầu:** FR-05, FR-06, FR-07

| Thành phần | Mô tả / kiểm tra |
|---|---|
| Thẻ kho | Tòa, tầng, PIC chính, số PIC phụ, số shop, máy quét; nút Sửa, Xem kho, Xoá |
| Form Tạo / Sửa kho | Tòa \* · Tầng \* · Tên kho \* (không trùng) · PIC chính \* (chỉ tài khoản PIC chính, 1 người) · PIC phụ (chỉ tài khoản PIC phụ, chọn nhiều). Không có ô mã kho (tự sinh) |
| Xem kho (trang chi tiết) | Số liệu, danh sách PIC phụ, máy quét, danh sách shop có tìm kiếm, phân trang (20 / 50 / 100) |
| Studio live | Bảng ST2, ST3, ST5 (mã, tên, tầng); thêm, sửa, ẩn, xoá |
| Máy quét | Mã máy, kho, lần gửi gần nhất, trạng thái; đăng ký, cấp lại token, khoá; lịch sử lượt quét |
| Xoá | Chặn khi còn shop / người / máy (kho) hoặc còn hàng (studio); xác nhận bằng cách gõ lại tên |

### SCR-A03 · Tài khoản
**Yêu cầu:** FR-04

| Thành phần | Mô tả / kiểm tra |
|---|---|
| Bảng tài khoản | Tên, email, vai trò, kho, trạng thái, lần đăng nhập gần nhất; tìm kiếm, lọc vai trò, lọc kho |
| Form Tạo / Sửa | Họ tên \*, email \* (đúng định dạng, không trùng), vai trò \*, kho (bắt buộc với PIC chính và PIC phụ) |
| Đổi vai trò | Chỉ trong form, có hỏi xác nhận; không đổi trực tiếp trên bảng |
| Trang chi tiết | Thông tin; PIC chính của mình (PIC phụ); kho phụ trách (PIC chính); lịch sử thao tác; nút Sửa, Gửi lại mật khẩu, Khoá / Mở khoá |
| Bảng quyền theo vai trò | Chỉ xem, liệt kê việc nào vai trò nào được làm |

### SCR-A04 · Danh mục và Cấu hình
**Yêu cầu:** FR-08, FR-09

- Danh mục: ngành hàng (cây 3 cấp), đơn vị tính, mục đích, tình trạng khi nhận, tình trạng khi trả về, lý do rời kho, loại người mượn, người mượn (kèm link riêng, khoá).
- Cấu hình: ngưỡng cận date (ngày) · lưu kho tối đa hàng cần trả brand (tháng) · lưu kho tối đa hàng không cần trả brand (tháng) · popup khi đăng nhập (bật / tắt) · số món tối đa khi mượn · số ngày mượn tối đa. Mọi ô là số > 0.

### SCR-A05 · Nhập file
**Yêu cầu:** FR-10 → FR-13

| Thành phần | Mô tả / kiểm tra |
|---|---|
| Chọn phiên live | Chọn phiên có sẵn hoặc tạo mới |
| Tải file mẫu | Ghi rõ cột bắt buộc và tuỳ chọn |
| Ô tải file | Nhận .xlsx, .csv; kéo thả hoặc chọn |
| Kết quả xem trước | Số Tạo mới / Ghi đè / Không đổi / Lỗi; bảng từng dòng; ghi đè hiện cũ → mới; lỗi ghi dòng, cột, lý do |
| Nút Xác nhận | Chỉ bấm được khi không còn dòng lỗi |
| Lịch sử nhập | Tên file, người tải, thời gian, các con số kết quả, tải lại file gốc |
| Báo trước | Khi chưa có kho hoặc tài khoản: "Cần tạo kho và tài khoản trước" kèm link |

### SCR-A06 · Shop & PIC
**Yêu cầu:** FR-14

| Thành phần | Mô tả / kiểm tra |
|---|---|
| Bảng shop | Shop, Shop ID (link Shopee), Kho, PIC chính, Ngành hàng, Số sản phẩm, Cập nhật lần cuối |
| Bộ lọc | Tìm kiếm; lọc kho (chọn nhóm); lọc PIC chính; lọc "Chưa có PIC chính"; phân trang |
| Form Thêm / Sửa shop | Shop ID \* (cho dán link shop, tự tách số; báo trùng) · Tên shop \* · Ngành hàng · Kho \* · PIC chính (tự điền theo kho) |
| PIC phụ | Không gán ở đây: PIC phụ quản lý chung mọi shop của PIC chính (chốt 16/12/2026) |

### SCR-A07 · Sản phẩm
**Yêu cầu:** FR-15

| Thành phần | Mô tả / kiểm tra |
|---|---|
| Bảng sản phẩm | Ảnh nhỏ, tên, phân loại, Shop ID, Item ID, thương hiệu, kho, đơn vị tính, giá gốc, giá deal, cần trả brand (bật / tắt) |
| Bộ lọc | Tìm kiếm; lọc kho, shop, thương hiệu, ngành, cần trả brand, còn thiếu thông tin; phân trang |
| Trang chi tiết | Thông tin mẫu; các món hàng; lịch sử chỉnh sửa |
| Form Thêm / Sửa | Tên \*, thương hiệu \*, shop \*, Item ID \*, Model ID, phân loại, ngành và danh mục, đơn vị tính \*, giá gốc, giá deal, link, ảnh, cần trả brand, ghi chú. Form sửa phải điền sẵn đủ dữ liệu hiện có |

### SCR-A08 · Thương hiệu
**Yêu cầu:** FR-16

- Bảng: thương hiệu, số shop, số sản phẩm, lượt lên sóng (chọn tháng).
- Ô tìm kiếm; gợi ý nhóm tên có thể trùng.
- Thao tác: thêm (chỉ ô Tên, báo nếu gần trùng), đổi tên, gộp vào thương hiệu khác, xoá (chỉ khi 0 sản phẩm).

### SCR-A09 · Tra cứu hàng
**Yêu cầu:** FR-38, FR-39

- Một ô tìm kiếm: dán nhiều EPC hoặc gõ tên, Shop ID, Item ID, thương hiệu.
- Ô số liệu theo trạng thái (bấm để lọc); lọc kho, trạng thái, hạn dùng, lâu chưa quét.
- Bảng: EPC, sản phẩm, Shop ID, kho, trạng thái, đang ở, HSD. Bấm dòng mở hành trình món hàng.
- Chỉ xem; không có nút gỡ tem, tiêu huỷ, xuất.

### SCR-A10 · Nhật ký
**Yêu cầu:** FR-40

- Bảng: thời gian, người, đối tượng, nội dung (trường: cũ → mới).
- Lọc người, loại đối tượng (danh sách chọn), khoảng ngày; xuất Excel.

## 6.3. Trang SampleFlow (Quản kho, PIC chính, PIC phụ)

Menu theo thứ tự công việc của kho. Mọi dữ liệu chỉ thuộc kho của người dùng (Quản kho có thêm bộ lọc kho).

| Mã | Màn hình | Mục đích | Yêu cầu |
|---|---|---|---|
| SCR-S01 | Tổng quan | Việc cần làm hôm nay, cảnh báo của kho | FR-41, FR-36 |
| SCR-S02 | Chờ chọn sản phẩm | Danh sách tem vừa quét chưa gán | FR-17 |
| SCR-S03 | Nhận hàng & gắn thẻ | Gán tem vào sản phẩm, nhập thông tin món hàng | FR-18 → FR-20 |
| SCR-S04 | Hàng trong kho (tra cứu) | Xem từng món: trạng thái, vị trí, hạn dùng; hành trình | FR-38, FR-39 |
| SCR-S05 | Shop & sản phẩm của kho | Xem shop, sản phẩm; sửa sản phẩm (có lịch sử) | FR-15 |
| SCR-S06 | Tồn kho lưu trữ | Hàng không có trong deal list | FR-21 |
| SCR-S07 | Yêu cầu xuất | Tạo yêu cầu (PIC phụ); duyệt / từ chối (PIC chính) | FR-22, FR-23, FR-27 |
| SCR-S08 | Xuất live & nhận lại | Quét xuất, chọn mục đích và studio; nhận lại; chuyển studio | FR-24 → FR-26 |
| SCR-S09 | Cho mượn | Yêu cầu mượn, duyệt, bàn giao, nhận trả, quá hạn | FR-30 → FR-33 |
| SCR-S10 | Vận chuyển · danh sách | Phiếu vận chuyển: trả brand, tặng / tiêu hao, xuất kho khác, chuyển kho; lọc theo lý do và 8 trạng thái; thao tác hàng loạt | FR-34 |
| SCR-S11 | Người mượn | Danh sách người mượn, link riêng, mã QR, thu hồi | FR-28 |
| SCR-S12 | Kiểm kê | Đợt kiểm kê, chênh lệch | FR-43 |
| SCR-S13 | Tồn kho | Lọc kho và kỳ; thẻ số liệu; biểu đồ biến động; đối soát; nhật ký ra / vào kho | FR-44 |
| SCR-S14 | Vận chuyển · tạo và chi tiết phiếu | Quét thẻ hoặc chọn theo sản phẩm; người gửi, người nhận, tọa độ; ảnh / video chụp lúc bàn giao shipper (không chụp khi tạo phiếu); thanh tiến trình và thao tác theo trạng thái; lịch sử phiếu | FR-34 |

**Kiểm tra dữ liệu chính trên SCR-S03 (Nhận hàng & gắn thẻ):**

| Trường | Bắt buộc | Kiểm tra |
|---|---|---|
| Tem (EPC) | Có | Chưa gắn với món khác |
| Sản phẩm | Có | Thuộc kho của người dùng |
| Phân loại | Không | |
| Hạn sử dụng | Không | Dạng ngày / tháng / năm; nhận khi gõ tay; cảnh báo nếu đã hết hạn |
| Ngày và giờ nhận | Có | Mặc định lúc gán thẻ; không sau thời điểm hiện tại |
| Mã vận đơn nhận | Không | |
| Ngày mở bao bì | Không | Không trước ngày sản xuất / không sau hôm nay |
| PAO | Không | Số + đơn vị (ngày / tháng / năm) |
| Tình trạng khi nhận | Có | Mặc định Còn nguyên |
| Ghi chú tình trạng | Có với tình trạng được đánh dấu | |
| Mục đích sử dụng | Có | Chọn một trong danh sách BR-32 |

## 6.4. Link mượn (người mượn, trên điện thoại)

| Mã | Màn hình | Thành phần |
|---|---|---|
| SCR-K01 | Mượn sản phẩm | Lời chào theo tên; chọn sản phẩm (chỉ hàng có thể mượn, có tìm kiếm); số lượng; mục đích; ngày trả (mặc định theo cấu hình, trả trước 18:00); nút Gửi yêu cầu; thông báo lý do khi không có hàng |
| SCR-K02 | Phiếu của tôi | Các yêu cầu và trạng thái (chờ duyệt, đã duyệt, đang mượn, quá hạn, đã trả, từ chối); hạn trả; huỷ yêu cầu chưa giao; ký nhận khi bàn giao |


---

# 7. Báo cáo và thông báo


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


---

# 8. Yêu cầu phi chức năng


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


---

# 9. Ma trận truy vết


Ma trận giúp kiểm tra: mỗi ca sử dụng được hiện thực bằng yêu cầu nào, chịu quy tắc nào, làm trên màn hình nào, và còn vướng điểm chờ chốt nào. Khi một yêu cầu thay đổi, tra ngược bảng này để biết phải sửa những phần nào.

## 9.1. Ca sử dụng → Yêu cầu → Quy tắc → Màn hình

| Ca sử dụng | Yêu cầu chức năng | Quy tắc nghiệp vụ | Màn hình | Điểm chờ chốt |
|---|---|---|---|---|
| UC-01 Thiết lập ban đầu | FR-04, FR-05, FR-06, FR-07, FR-08, FR-09 | BR-03, BR-04, BR-05, BR-06, BR-07, BR-17, BR-18, BR-19, BR-21, BR-27 | SCR-A02, SCR-A03, SCR-A04 | ISS-14 (đã chốt) |
| UC-02 Nhập file shop + PIC + deal list | FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-16 | BR-01, BR-04, BR-08, BR-09, BR-10, BR-11, BR-12, BR-21, BR-27, BR-28 | SCR-A05, SCR-A06, SCR-A07, SCR-A08, SCR-S05 | ISS-01 (đã chốt), ISS-02, ISS-05 |
| UC-03 Nhận hàng và nhập kho | FR-17, FR-18, FR-19, FR-20, FR-21 | BR-07, BR-13, BR-14, BR-15, BR-16, BR-29, BR-32, BR-33 | SCR-S02, SCR-S03, SCR-S06 | ISS-03, ISS-04, ISS-20 |
| UC-04 Xuất đi Live Mega, xử lý sau live | FR-22, FR-23, FR-24, FR-25, FR-34 | BR-05, BR-13, BR-20, BR-22, BR-23, BR-26, BR-29, BR-30, BR-33 | SCR-S07, SCR-S08, SCR-S10, SCR-S14 | ISS-06, ISS-07, ISS-08, ISS-09 |
| UC-05 Xuất đi Live Daily, chuyển studio | FR-22, FR-23, FR-24, FR-25, FR-26 | BR-05, BR-13, BR-20, BR-22 | SCR-S07, SCR-S08 | ISS-07, ISS-08 |
| UC-06 Xuất cho Event / Minigame | FR-27, FR-34 | BR-20, BR-23, BR-25, BR-31 | SCR-S07, SCR-S10, SCR-S14 | ISS-10 (đã chốt), ISS-18 |
| UC-07 Cho KOL mượn hàng | FR-28, FR-29, FR-30, FR-31, FR-32, FR-33 | BR-02, BR-18, BR-19, BR-23, BR-24 | SCR-S09, SCR-S11, SCR-K01, SCR-K02 | ISS-11, ISS-12, ISS-17 |
| UC-08 Trả hàng về brand | FR-34, FR-37 | BR-12, BR-23, BR-25 | SCR-S10, SCR-S14 | ISS-06, ISS-18, ISS-19, ISS-21 |
| UC-09 Hàng cận date, lưu kho quá hạn | FR-35, FR-36, FR-37 | BR-01, BR-12, BR-17 | SCR-S01, SCR-A01 | ISS-14 (đã chốt), ISS-15 |
| UC-10 Kiểm kê | FR-43 | BR-22 | SCR-S12 | ISS-16 |
| Dùng chung (mọi ca) | FR-01, FR-02, FR-03, FR-38, FR-39, FR-40, FR-41, FR-42, FR-44, FR-45 | BR-01, BR-02, BR-21, BR-22, BR-30, BR-33 | SCR-01, SCR-A01, SCR-A09, SCR-A10, SCR-S01, SCR-S04, SCR-S13 | ISS-13 |

## 9.2. Yêu cầu → Báo cáo, thông báo, phi chức năng

| Yêu cầu | Báo cáo | Thông báo | Phi chức năng |
|---|---|---|---|
| FR-01 → FR-04 (đăng nhập, tài khoản) | | | NFR-01, NFR-02, NFR-03 |
| FR-10 → FR-13 (nhập file) | RPT-06 | NOTI-10 | NFR-05, NFR-07 |
| FR-17 → FR-19 (gán thẻ, nhận hàng) | RPT-01 | | NFR-05, NFR-08, NFR-09, NFR-13 |
| FR-21 (tồn kho lưu trữ) | RPT-01 | | |
| FR-22 → FR-26 (xuất live) | RPT-05, RPT-06 | NOTI-04, NOTI-06, NOTI-11 | NFR-08 |
| FR-28 → FR-33 (cho mượn) | RPT-04 | NOTI-05, NOTI-06, NOTI-07, NOTI-08 | NFR-04, NFR-10, NFR-14 |
| FR-34, FR-37 (gửi hàng, trả brand) | RPT-03 | | |
| FR-35, FR-36 (cảnh báo) | RPT-02 | NOTI-01, NOTI-02, NOTI-03 | |
| FR-39, FR-40 (lịch sử, nhật ký) | | | NFR-06 |
| FR-42 (báo cáo) | RPT-01 → RPT-06 | | NFR-07 |
| FR-44 (trang Tồn kho) | RPT-01 | NOTI-11 | NFR-07 |
| FR-45 (báo cáo tháng / quý) | RPT-07 | | NFR-07 |

## 9.3. Kiểm tra độ phủ

- 45 / 45 yêu cầu chức năng có ít nhất một ca sử dụng hoặc nhóm "Dùng chung".
- 33 / 33 quy tắc nghiệp vụ được gắn với ít nhất một ca sử dụng.
- Mọi màn hình trong mục 6 đều xuất hiện trong ma trận.


---

# Danh sách vấn đề mở (ISS)


Các điểm chưa có câu trả lời cuối cùng. Mỗi điểm cần một người chốt và một hạn chốt. Cột **Người chốt** và **Hạn** để trống là chưa giao; người quản lý dự án điền khi họp.

**Trạng thái:** Mở · Đang bàn · Đã chốt (ghi quyết định vào cột Quyết định và cập nhật tài liệu liên quan).

| Mã | Vấn đề | Ảnh hưởng tới | Đề xuất hiện tại | Người chốt | Hạn | Trạng thái | Quyết định |
|---|---|---|---|---|---|---|---|
| ISS-01 | Khoá nhận ra sản phẩm trùng khi nhập file: Shop ID + Item ID hay mã canonical | BR-09, FR-12, UC-02 | Dùng Shop ID + Item ID (+ Model ID khi có) để ghi đè; mã canonical chỉ để gộp hiển thị | | 28/12/2026 | Đã chốt | Trùng cả Item ID lẫn mã canonical mới là trùng, vì một mã canonical có thể có nhiều Item ID (BR-09, chốt lại 28/12/2026, thay chốt 16/12). Dòng để trống mã vẫn nhập được (chốt lại 21/12/2026); Item ID đã có thì cập nhật sản phẩm cũ (chốt 28/12/2026) |
| ISS-02 | Một mẫu sản phẩm = Item ID hay Model ID | FR-15, UC-02, dữ liệu products | 1 mẫu = 1 Model ID; không có biến thể thì dùng Item ID | | | Mở | |
| ISS-03 | Có quản lý số lô thật không | FR-19, SCR-S03 | Chỉ quản lý hạn sử dụng; số lô là trường tuỳ chọn | | | Mở | |
| ISS-04 | Hàng cũ trên KiotViet có chuyển sang không | UC-03, kế hoạch triển khai | Chuyển dần: mỗi món dán tem và nhập như hàng mới | | | Mở | |
| ISS-05 | Làm sạch dữ liệu shop (64 shop chưa có kho, tên viết khác nhau, người làm 2 kho) | UC-02, BR-01 | Làm sạch file trước lần nhập đầu; dùng lọc "Chưa có PIC chính" để theo dõi | | | Mở | |
| ISS-06 | Trả brand ngay sau Live Mega: gửi thẳng từ studio hay về kho rồi gửi | UC-04, UC-08, FR-34 | Chờ Super Admin chốt. Hệ thống thử nghiệm hiện chặn gửi thẳng từ studio | Super Admin | | Mở | |
| ISS-07 | Thời điểm trừ tồn: lúc quét xuất hay lúc bàn giao xong | FR-24, RPT-01 | Trừ tồn khi quét xuất | | | Mở | |
| ISS-08 | Có duyệt một phần không (xin 10, còn 8) | FR-23, UC-04, UC-05 | Cho PIC chính duyệt số lượng thực có, ghi lý do | | | Mở | |
| ISS-09 | Có tháo tem khi hàng rời kho không; cách dán tem không ảnh hưởng thẩm mỹ khi live | BR-13, BR-22 | Không tháo tem để giữ hành trình; thống nhất vị trí dán | | | Mở | |
| ISS-10 | Ranh giới kho BK và kho team Event (quà minigame, hàng tự mua, hàng brand mang tới) | UC-06, FR-27 | Quà minigame bốc từ kho BK thì trừ tồn kho BK; hàng của team Event không vào hệ thống | | 04/12/2026 | Đã chốt | Quà minigame không nhập kho BK (BR-31) |
| ISS-11 | Người mượn và người ngoài kho có cần tài khoản không | UC-07, FR-28, roles | Chỉ dùng link riêng, không tài khoản | | | Mở | |
| ISS-12 | Hạn mượn mặc định; xử lý trả trễ, mất, hỏng | BR-18, BR-19, FR-32, FR-33 | Hạn mặc định theo cấu hình; mất / hỏng ghi biên bản và báo PIC chính | | | Mở | |
| ISS-13 | PIC phụ được sửa những trường nào của sản phẩm | FR-15, quyền | Chỉ trường mô tả và ảnh; không sửa giá, Shop ID, Item ID | | | Mở | |
| ISS-14 | Số tháng lưu kho tối đa và người quyết định cuối | BR-17, FR-09, UC-09 | 3 tháng, PIC chính quyết | | 04/12/2026 | Đã chốt | Cảnh báo 3 tháng (cam), 9 tháng (đỏ, cần thanh lý), 1 năm (nhắc lại); PIC chính quyết (BR-17) |
| ISS-15 | Ngưỡng cận date: "quá 90 ngày" hay "còn ≤ 90 ngày" | BR-17, NOTI-01 | Còn ≤ 90 ngày thì cảnh báo | | | Mở | |
| ISS-16 | Tần suất kiểm kê và xử lý hàng thất lạc | FR-43, UC-10 | Kiểm kê theo tháng; hàng thất lạc ghi lý do rời kho | | | Mở | |
| ISS-18 | Bộ trạng thái phiếu vận chuyển: tài liệu (Chờ duyệt → Đã duyệt → Đã đóng gói → Đã gửi → …) khác hệ thống thử nghiệm (Đang chuẩn bị → Đã gửi → Đang giao → Đã giao; Thất bại, Hoàn về, Đã huỷ, Thất lạc; không có bước duyệt) | FR-34, SCR-S10, SCR-S14 | Theo hệ thống thử nghiệm; nếu cần duyệt thì thêm bước trước Đang chuẩn bị | | | Mở | |
| ISS-19 | Lý do "Chuyển kho" có trong bộ lọc nhưng không có ở form tạo phiếu vận chuyển | FR-34, SCR-S14 | Thêm "Chuyển kho" vào form, người nhận là kho đích | | | Mở | |
| ISS-20 | Minigame còn trong danh sách mục đích sử dụng khi nhập kho, trong khi quà minigame không nhập kho BK | BR-31, BR-32, FR-19 | Bỏ Minigame khỏi form nhập kho; chỉ giữ ở lý do rời kho | | | Mở | |
| ISS-21 | Tích hợp đơn vị vận chuyển: hãng nào trước, ai cấp API token / Shop ID | FR-34 | GHN (API) và Viettel Post (webhook) trước, theo hệ thống thử nghiệm | | | Mở | |
| ISS-17 | Link mượn hiện không hiển thị sản phẩm ("Chưa có sản phẩm nào cho mượn") trên hệ thống thử nghiệm | FR-29, SCR-K01 | Làm rõ điều kiện để hàng xuất hiện trên link (trạng thái, cờ cho mượn, kho) | | | Mở | |
