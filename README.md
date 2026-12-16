# Kho BK HUB

Tài liệu mô tả **hệ thống quản lý kho hàng mẫu Kho BK** (ứng dụng **SampleFlow**) theo thiết kế đang được chốt hiện tại.

Bộ tài liệu này chỉ mô tả hệ thống **như hiện tại**. Các phương án cũ đã được thay thế không được đưa vào đây.


## Kiểm soát tài liệu

| Mục | Nội dung |
|---|---|
| Tên tài liệu | Đặc tả hệ thống Kho BK (SampleFlow) |
| Phiên bản | 1.4 |
| Ngày cập nhật | 15/12/2026 |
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
| 1.4 | 15/12/2026 | Chốt quy tắc RFID chung (1 nhóm = 1 thẻ): hết hạn sớm xuất trước, nhóm hết hàng vẫn giữ thẻ, mã món con dạng `SP-0301-01`. Thêm BR-33 |

## Cách đọc bộ tài liệu

- **Người mới** đọc **Bản tóm tắt** để hiểu hệ thống trong khoảng 20 phút.
- **Đội phát triển, kiểm thử, người duyệt nghiệp vụ** đọc **Bản chi tiết**: mỗi yêu cầu có mã, mức ưu tiên và tiêu chí nghiệm thu.
- Muốn đọc liền một mạch, mỗi bản có một file gộp tất cả các chương (ghép tự động bằng `tools/build_reports.py`, không sửa tay):
  - [01_Ban_tom_tat_He_thong_Kho_BK.md](docs/01_Ban_tom_tat_He_thong_Kho_BK.md)
  - [02_Ban_chi_tiet_He_thong_Kho_BK.md](docs/02_Ban_chi_tiet_He_thong_Kho_BK.md)

## Bản tóm tắt

| # | Tài liệu | Nội dung |
|---|---|---|
| 1 | [Tổng quan hệ thống](docs/tom-tat/01-tong-quan.md) | Hệ thống dùng để làm gì, gồm những phần nào, ai sử dụng |
| 2 | [Tổ chức kho và vị trí](docs/tom-tat/02-kho-va-vi-tri.md) | Tòa, tầng, 3 kho, studio live, khu nhận hàng |
| 3 | [Vai trò và phân quyền](docs/tom-tat/03-vai-tro-va-phan-quyen.md) | Super Admin, Quản kho, PIC chính, PIC phụ, KOL; phân quyền theo Shop ID |
| 4 | [Dữ liệu của hệ thống](docs/tom-tat/04-du-lieu.md) | Shop, Mẫu sản phẩm, Đơn vị hàng, danh mục, nguồn dữ liệu và quy tắc nhập |
| 5 | [Các quy trình nghiệp vụ](docs/tom-tat/05-quy-trinh.md) | Thiết lập, nhập dữ liệu, nhận hàng, xuất live, event, cho mượn, trả brand, cận date, kiểm kê |
| 6 | [Trạng thái, cảnh báo và lịch sử](docs/tom-tat/06-trang-thai-canh-bao-lich-su.md) | Trạng thái của món hàng, ngưỡng cảnh báo, nhật ký thay đổi |
| 7 | [Các điểm còn chờ chốt](docs/tom-tat/07-diem-can-chot.md) | Những câu hỏi nghiệp vụ chưa có câu trả lời cuối cùng |

## Bản chi tiết

| # | Tài liệu | Nội dung |
|---|---|---|
| 1 | [Giới thiệu và phạm vi](docs/chi-tiet/01-gioi-thieu-va-pham-vi.md) | Mục đích, quy ước mã, phạm vi, các bên liên quan, giả định, ràng buộc, thuật ngữ |
| 2 | [Yêu cầu chức năng](docs/chi-tiet/02-yeu-cau-chuc-nang.md) | FR-01 → FR-45, mức ưu tiên, tiêu chí nghiệm thu |
| 3 | [Quy tắc nghiệp vụ](docs/chi-tiet/03-quy-tac-nghiep-vu.md) | BR-01 → BR-33 |
| 4 | [Ca sử dụng](docs/chi-tiet/04-ca-su-dung.md) | UC-01 → UC-10, luồng chính, luồng thay thế, luồng ngoại lệ, sơ đồ |
| 5 | [Mô hình dữ liệu](docs/chi-tiet/05-mo-hinh-du-lieu.md) | Sơ đồ quan hệ, nhóm bảng, từ điển dữ liệu 33 bảng |
| 6 | [Đặc tả màn hình](docs/chi-tiet/06-man-hinh.md) | Màn hình trang ADMIN, SampleFlow, link mượn; trường và kiểm tra dữ liệu |
| 7 | [Báo cáo và thông báo](docs/chi-tiet/07-bao-cao-thong-bao.md) | RPT-01 → RPT-07, NOTI-01 → NOTI-11 |
| 8 | [Yêu cầu phi chức năng](docs/chi-tiet/08-phi-chuc-nang.md) | Bảo mật, toàn vẹn, hiệu năng, thiết bị, sao lưu |
| 9 | [Ma trận truy vết](docs/chi-tiet/09-ma-tran-truy-vet.md) | UC ↔ FR ↔ BR ↔ màn hình ↔ vấn đề mở |
| 10 | [Danh sách vấn đề mở](issues/van-de-mo.md) | ISS-01 → ISS-21, người chốt, hạn, trạng thái |

## Báo cáo phân tích

- [Trang Gắn thẻ: Thẻ riêng, Thẻ chung, Không thẻ](docs/phan-tich/gan-the-3-truong-hop.md) (16/12/2026)
- [Trang Sản phẩm và Chi tiết sản phẩm](docs/phan-tich/san-pham.md) (16/12/2026)
- [Trang Đơn vị và Chi tiết đơn vị](docs/phan-tich/don-vi.md) (16/12/2026)

## Kịch bản kiểm thử

Kịch bản test hệ thống thử nghiệm BK HUB, mỗi tài khoản một kịch bản: [docs/kiem-thu](docs/kiem-thu/README.md).

| # | Kịch bản | Trọng tâm |
|---|---|---|
| 1 | [Admin](docs/kiem-thu/01-admin.md) | Cấu hình, danh mục, nhân sự, nhập file, truy vết |
| 2 | [Quản kho](docs/kiem-thu/02-quan-kho.md) | Dashboard cả 3 kho, duyệt, cảnh báo, báo cáo |
| 3 | [PIC chính](docs/kiem-thu/03-pic-chinh.md) | Nhập kho, xuất studio, cho mượn, vận chuyển, rời kho |
| 4 | [PIC phụ](docs/kiem-thu/04-pic-phu.md) | Thao tác hằng ngày, các trường hợp bị chặn vì không đủ quyền |

- **UAT · nghiệm thu người dùng** cho 4 tài khoản, có bản đồ lịch sử lưu ở đâu / hiển thị ở đâu: [docs/kiem-thu/uat](docs/kiem-thu/uat/README.md).
- **Kết quả test tự động trên staging** (mới nhất): [docs/kiem-thu/ket-qua/moi-nhat.md](docs/kiem-thu/ket-qua/moi-nhat.md).

## Harness tự động đồng bộ

Mỗi khi prototype hoặc tài liệu thay đổi, `tools/sync.py` tự tìm file đã đổi, test tự động (chỉ file đã đổi) và đạt thì mới đẩy lên GitHub.
Giải thích chi tiết cho người mới, kèm sơ đồ: [docs/harness/README.md](docs/harness/README.md).

Harness thứ hai test tự động hệ thống staging BK HUB (`tools/staging/`): [docs/harness/staging.md](docs/harness/staging.md).

## Sơ đồ

- [ERD_Kho_BK.drawio](diagrams/ERD_Kho_BK.drawio): sơ đồ quan hệ dữ liệu đầy đủ (mở bằng diagrams.net).
- [User_flow_Kho_BK.drawio](diagrams/User_flow_Kho_BK.drawio): luồng người dùng.
- [Tu_dien_du_lieu_ERD_Kho_BK.docx](diagrams/Tu_dien_du_lieu_ERD_Kho_BK.docx): từ điển dữ liệu dạng Word.

## Prototype

- **Xem trực tiếp:** https://anhdao22520204.github.io/kho-bk-prototype/ (bản prototype SampleFlow dạng HTML bấm được, gồm đăng nhập, tổng quan (toàn bộ và theo từng kho), sản phẩm, brand, thẻ RFID, gắn thẻ bản web và bản mobile, tra thẻ mobile, tồn kho, xuất studio, vận chuyển, báo cáo phân tích, trang admin). Mở `index.html` để xem mục lục đầy đủ các màn và trạng thái.
- Mã nguồn của trang trên nằm ở repo công khai [kho-bk-prototype](https://github.com/AnhDao22520204/kho-bk-prototype). Bản sao trong repo này: [prototype/index.html](prototype/index.html), tải về máy rồi mở bằng trình duyệt.
- Dữ liệu trong prototype là dữ liệu mẫu để minh họa.

## Tóm tắt nhanh

Kho BK là kho **hàng mẫu (sample)** do các brand gửi để phục vụ livestream, sự kiện, minigame và cho KOL mượn. Mỗi món hàng thật được dán **một tem RFID riêng** (sản phẩm lớn hoặc nhóm hàng nhỏ dùng **một thẻ chung**, các món con bên trong có mã con do hệ thống tự sinh) để hệ thống biết chính xác món đó đang ở đâu, ai đang giữ, đang được dùng cho việc gì và còn hạn sử dụng bao lâu.

- Có **3 kho**: LUCKY và MIN ở Lầu 6, MIT ở Lầu G. Hàng từ brand về tầng Trệt trước. Có **3 phòng live** là ST2, ST3, ST5.
- **Phân quyền theo Shop ID**: mỗi shop thuộc một kho; người của kho nào chỉ thấy dữ liệu của kho đó.
- **Super Admin** nhập danh sách shop, người phụ trách và deal list cho từng phiên live. **PIC phụ** nhận hàng, dán tem, nhập thông tin. **PIC chính** duyệt xuất kho. **Phiếu mượn thì tài khoản nào cũng duyệt được.** **Quản kho** theo dõi cả 3 kho. **KOL** tự gửi yêu cầu mượn qua một đường link riêng.
- Hệ thống tự **cảnh báo** hàng sắp hết hạn (còn 90 ngày trở xuống) và hàng lưu kho lâu: từ 3 tháng cần xử lý (cam), từ 9 tháng cần thanh lý (đỏ), từ 1 năm tiếp tục nhắc thanh lý, để PIC chính quyết định trả brand; hàng không cần trả brand thì PIC chính hoặc PIC phụ tự quyết thanh lý.
- **Quà minigame không nhập kho BK.** Hàng trả brand và hàng event nhập tay, không dán tem, để tiết kiệm tem.
