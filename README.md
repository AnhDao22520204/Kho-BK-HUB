# Kho BK HUB

<p align="center">
  <a href="https://claude.ai/artifact/CYww8QimdoLhdzDwQvEkiC"><img src="docs/readme-anh/bia.png" alt="Kho BK HUB: trang Tổng quan trên máy tính và trang Gắn thẻ trên điện thoại" width="900"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Phi%C3%AAn%20b%E1%BA%A3n-1.4-F5C400?style=flat" alt="Phiên bản: 1.4">
  <img src="https://img.shields.io/badge/Y%C3%AAu%20c%E1%BA%A7u%20ch%E1%BB%A9c%20n%C4%83ng-45-3A3A3D?style=flat" alt="Yêu cầu chức năng: 45">
  <img src="https://img.shields.io/badge/Quy%20t%E1%BA%AFc%20nghi%E1%BB%87p%20v%E1%BB%A5-33-3A3A3D?style=flat" alt="Quy tắc nghiệp vụ: 33">
  <img src="https://img.shields.io/badge/B%C3%A0i%20h%C6%B0%E1%BB%9Bng%20d%E1%BA%ABn-31-3A3A3D?style=flat" alt="Bài hướng dẫn: 31">
  <img src="https://img.shields.io/badge/Tr%E1%BA%A1ng%20th%C3%A1i-Nh%C3%A1p%20ch%E1%BB%9D%20duy%E1%BB%87t-8A6D00?style=flat" alt="Trạng thái: Nháp chờ duyệt">
</p>

<p align="center">
  <b>Tài liệu, prototype và bộ kiểm thử của hệ thống quản lý kho hàng mẫu Kho BK (ứng dụng SampleFlow).</b>
  <br>
  Hệ thống cho biết từng món hàng mẫu đang ở đâu, ai đang giữ, dùng cho việc gì và còn hạn đến khi nào.
</p>

<p align="center">
  <a href="https://claude.ai/artifact/CYww8QimdoLhdzDwQvEkiC"><b>Xem prototype</b></a> &nbsp;&middot;&nbsp;
  <a href="docs/01_Ban_tom_tat_He_thong_Kho_BK.md"><b>Bản tóm tắt</b></a> &nbsp;&middot;&nbsp;
  <a href="docs/02_Ban_chi_tiet_He_thong_Kho_BK.md"><b>Bản chi tiết</b></a> &nbsp;&middot;&nbsp;
  <a href="docs/huong-dan/so-tay-flow.md"><b>Hướng dẫn sử dụng</b></a> &nbsp;&middot;&nbsp;
  <a href="docs/kiem-thu/README.md"><b>Kiểm thử</b></a>
</p>

---

Brand gửi hàng mẫu về để livestream, làm sự kiện và cho KOL mượn. Hàng ra vào liên tục nên rất dễ thất lạc hoặc để quá hạn. Hệ thống giải quyết bằng ba cách:

- **Mỗi món có mã riêng.** Dán tem RFID lên món hàng, quét là biết món nào. Ba thỏi son giống hệt nhau vẫn là ba món khác nhau.
- **Đi đâu cũng có dấu vết.** Mang ra phòng live, cho mượn hay gửi đi đều được ghi lại: ai làm, lúc nào, từ đâu đến đâu.
- **Tự nhắc khi cần xử lý.** Hàng còn 90 ngày là hết hạn, lưu kho quá lâu hoặc mượn quá hạn thì hệ thống cảnh báo.

Repo này chỉ mô tả hệ thống **theo thiết kế hiện tại**. Các phương án cũ đã thay thế không được đưa vào đây.

## Hành trình của một món hàng

<p align="center">
  <img src="docs/readme-anh/hanh-trinh.svg" alt="Brand gửi hàng, nhận hàng và dán tem, vào kho, đi phòng live hoặc cho KOL mượn rồi quay về, hoặc rời kho hẳn" width="860">
</p>

Ví dụ với một thỏi son:

1. Brand giao về tầng Trệt. PIC phụ dán tem, quét và nhập hạn sử dụng. Thỏi son vào **kho phụ trách shop đó**.
2. Có phiên live, PIC chính duyệt. PIC phụ quét thỏi son và chọn phòng **ST3**. Giờ ai tra cũng thấy nó đang ở ST3.
3. Live xong, quét lại để nhập về kho và ghi tình trạng "đã dùng".
4. Gần hết hạn, hệ thống báo. PIC chính liên hệ brand để trả lại hay thanh lý.

Đọc kỹ hơn: [Các quy trình nghiệp vụ](docs/tom-tat/05-quy-trinh.md).

## Giao diện

Ảnh chụp từ prototype, số liệu là dữ liệu mẫu. Muốn bấm thử thì mở [bản prototype trực tuyến](https://claude.ai/artifact/CYww8QimdoLhdzDwQvEkiC), không cần đăng nhập. Hoặc tải repo về máy rồi mở [prototype/index.html](prototype/index.html) bằng trình duyệt.

**Tổng quan.** Mở đầu ngày để xem kho có bao nhiêu món, món nào sắp hết hạn, món nào đang cho mượn.

<p align="center"><img src="docs/readme-anh/tong-quan.png" alt="Trang Tổng quan" width="860"></p>

**Gắn thẻ.** Quét tem, chọn sản phẩm, hệ thống tự điền tên, thương hiệu, shop và giá. Người nhận chỉ nhập phần riêng của món đó.

<p align="center"><img src="docs/readme-anh/gan-the.png" alt="Trang Gắn thẻ" width="860"></p>

**Xuất studio.** Mỗi phiếu cho biết đã mang ra mấy món, về mấy món, còn thiếu món nào.

<p align="center"><img src="docs/readme-anh/xuat-studio.png" alt="Trang Xuất studio" width="860"></p>

**Trên điện thoại.** Dùng cùng máy quét cầm tay để gắn thẻ, gửi mã vào trang web và tra một món đang ở đâu.

<p align="center"><img src="docs/readme-anh/dien-thoai.png" alt="Ba màn trên điện thoại: Gắn thẻ, Quét vào trang web, Tra thẻ" width="860"></p>

## Bạn cần gì, đọc ở đâu

| Bạn là | Bắt đầu từ |
|---|---|
| Người mới, muốn hiểu hệ thống | [Bản tóm tắt](docs/01_Ban_tom_tat_He_thong_Kho_BK.md), đọc khoảng 20 phút |
| Người dùng hằng ngày ở kho | [Hướng dẫn theo flow](docs/huong-dan/so-tay-flow.md), một cuốn đi từ thiết lập đến theo dõi. |
| Lập trình viên, người duyệt nghiệp vụ | [Bản chi tiết](docs/02_Ban_chi_tiet_He_thong_Kho_BK.md), mỗi yêu cầu có mã và tiêu chí nghiệm thu |
| Người kiểm thử | [Kịch bản kiểm thử](docs/kiem-thu/README.md) và [kết quả mới nhất](docs/kiem-thu/ket-qua/moi-nhat.md) |
| Người chốt nghiệp vụ | [Danh sách vấn đề mở](issues/van-de-mo.md) |

## Tóm tắt nhanh

Kho BK là kho **hàng mẫu (sample)** do các brand gửi để phục vụ livestream, sự kiện, minigame và cho KOL mượn. Mỗi món hàng thật được dán **một tem RFID riêng** (sản phẩm lớn hoặc nhóm hàng nhỏ dùng **một thẻ chung**, các món con bên trong có mã con do hệ thống tự sinh) để hệ thống biết chính xác món đó đang ở đâu, ai đang giữ, đang được dùng cho việc gì và còn hạn sử dụng bao lâu.

- Có **3 kho**: LUCKY và MIN ở Lầu 6, MIT ở Lầu G. Hàng từ brand về tầng Trệt trước. Có **3 phòng live** là ST2, ST3, ST5.
- **Phân quyền theo Shop ID**: mỗi shop thuộc một kho; người của kho nào chỉ thấy dữ liệu của kho đó.
- **Super Admin** nhập danh sách shop, người phụ trách và deal list cho từng phiên live. **PIC phụ** nhận hàng, dán tem, nhập thông tin. **PIC chính** duyệt xuất kho. **Phiếu mượn thì tài khoản nào cũng duyệt được.** **Quản kho** theo dõi cả 3 kho. **KOL** tự gửi yêu cầu mượn qua một đường link riêng.
- Hệ thống tự **cảnh báo** hàng sắp hết hạn (còn 90 ngày trở xuống) và hàng lưu kho lâu: từ 3 tháng cần xử lý (cam), từ 9 tháng cần thanh lý (đỏ), từ 1 năm tiếp tục nhắc thanh lý, để PIC chính quyết định trả brand; hàng không cần trả brand thì PIC chính hoặc PIC phụ tự quyết thanh lý.
- **Quà minigame không nhập kho BK.** Hàng trả brand và hàng event nhập tay, không dán tem, để tiết kiệm tem.

## Cách đọc bộ tài liệu

Mỗi bản có nhiều chương nhỏ, và một file gộp để đọc liền một mạch. File gộp do `tools/build_reports.py` ghép tự động, không sửa tay.

<details>
<summary><b>Bản tóm tắt: 7 chương</b></summary>

<br>

| # | Tài liệu | Nội dung |
|---|---|---|
| 1 | [Tổng quan hệ thống](docs/tom-tat/01-tong-quan.md) | Hệ thống dùng để làm gì, gồm những phần nào, ai sử dụng |
| 2 | [Tổ chức kho và vị trí](docs/tom-tat/02-kho-va-vi-tri.md) | Tòa, tầng, 3 kho, studio live, khu nhận hàng |
| 3 | [Vai trò và phân quyền](docs/tom-tat/03-vai-tro-va-phan-quyen.md) | Super Admin, Quản kho, PIC chính, PIC phụ, KOL; phân quyền theo Shop ID |
| 4 | [Dữ liệu của hệ thống](docs/tom-tat/04-du-lieu.md) | Shop, Mẫu sản phẩm, Đơn vị hàng, danh mục, nguồn dữ liệu và quy tắc nhập |
| 5 | [Các quy trình nghiệp vụ](docs/tom-tat/05-quy-trinh.md) | Thiết lập, nhập dữ liệu, nhận hàng, xuất live, event, cho mượn, trả brand, cận date, kiểm kê |
| 6 | [Trạng thái, cảnh báo và lịch sử](docs/tom-tat/06-trang-thai-canh-bao-lich-su.md) | Trạng thái của món hàng, ngưỡng cảnh báo, nhật ký thay đổi |
| 7 | [Các điểm còn chờ chốt](docs/tom-tat/07-diem-can-chot.md) | Những câu hỏi nghiệp vụ chưa có câu trả lời cuối cùng |

</details>

<details>
<summary><b>Bản chi tiết: 9 chương và danh sách vấn đề mở</b></summary>

<br>

| # | Tài liệu | Nội dung |
|---|---|---|
| 1 | [Giới thiệu và phạm vi](docs/chi-tiet/01-gioi-thieu-va-pham-vi.md) | Mục đích, quy ước mã, phạm vi, các bên liên quan, giả định, ràng buộc, thuật ngữ |
| 2 | [Yêu cầu chức năng](docs/chi-tiet/02-yeu-cau-chuc-nang.md) | FR-01 → FR-45, mức ưu tiên, tiêu chí nghiệm thu |
| 3 | [Quy tắc nghiệp vụ](docs/chi-tiet/03-quy-tac-nghiep-vu.md) | BR-01 → BR-33 |
| 4 | [Ca sử dụng](docs/chi-tiet/04-ca-su-dung.md) | UC-01 → UC-10, luồng chính, luồng thay thế, luồng ngoại lệ, sơ đồ |
| 5 | [Mô hình dữ liệu](docs/chi-tiet/05-mo-hinh-du-lieu.md) | Sơ đồ quan hệ, nhóm bảng, từ điển dữ liệu 37 bảng |
| 6 | [Đặc tả màn hình](docs/chi-tiet/06-man-hinh.md) | Màn hình trang ADMIN, SampleFlow, link mượn; trường và kiểm tra dữ liệu |
| 7 | [Báo cáo và thông báo](docs/chi-tiet/07-bao-cao-thong-bao.md) | RPT-01 → RPT-07, NOTI-01 → NOTI-11 |
| 8 | [Yêu cầu phi chức năng](docs/chi-tiet/08-phi-chuc-nang.md) | Bảo mật, toàn vẹn, hiệu năng, thiết bị, sao lưu |
| 9 | [Ma trận truy vết](docs/chi-tiet/09-ma-tran-truy-vet.md) | UC ↔ FR ↔ BR ↔ màn hình ↔ vấn đề mở |
| 10 | [Danh sách vấn đề mở](issues/van-de-mo.md) | ISS-01 → ISS-21, người chốt, hạn, trạng thái |

</details>

<details>
<summary><b>Báo cáo phân tích từng trang</b></summary>

<br>

- [Trang Gắn thẻ: Thẻ riêng, Thẻ chung, Không thẻ](docs/phan-tich/gan-the-3-truong-hop.md) (16/12/2026)
- [Trang Sản phẩm và Chi tiết sản phẩm](docs/phan-tich/san-pham.md) (16/12/2026)
- [Trang Đơn vị và Chi tiết đơn vị](docs/phan-tich/don-vi.md) (16/12/2026)
- [Lấy hàng từ nhóm: xuất studio, chuyển và trả, mượn, vận chuyển, xuất kho](docs/phan-tich/lay-hang-tu-nhom.md) (17/12/2026)

</details>

## Sơ đồ

<p align="center"><img src="diagrams/flow/0-tong-quan.png" alt="Quy trình tổng quan kho BK: nhập kho, đi live, cho mượn, rời kho" width="720"></p>

- [ERD_Kho_BK.drawio](diagrams/ERD_Kho_BK.drawio): sơ đồ quan hệ dữ liệu đầy đủ (mở bằng diagrams.net).
- **[Sơ đồ BPMN 11 quy trình](diagrams/bpmn/README.md)**: ai làm bước nào, rẽ nhánh ra sao. File sửa được: [BPMN_Kho_BK.drawio](diagrams/BPMN_Kho_BK.drawio).
- [User_flow_Kho_BK.drawio](diagrams/User_flow_Kho_BK.drawio): luồng người dùng.
- Ảnh quy trình dễ đọc, gửi được ngay: [Tổng quan](diagrams/flow/0-tong-quan.png) · [Nhập kho](diagrams/flow/1-nhap-kho.png) · [Xuất live và nhận lại](diagrams/flow/2-xuat-live.png) · [Cho KOL mượn](diagrams/flow/3-cho-muon.png) · [Cận date và trả brand](diagrams/flow/4-can-date-tra-brand.png).
- [Tu_dien_du_lieu_ERD_Kho_BK.docx](diagrams/Tu_dien_du_lieu_ERD_Kho_BK.docx): từ điển dữ liệu dạng Word.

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

## Harness tự động

Harness ở đây là các script Python chạy trên máy, không gọi AI:

- **Đồng bộ:** khi prototype hoặc tài liệu thay đổi, `tools/sync.py` test các file đã đổi, đạt thì mới đẩy lên GitHub. Xem [docs/harness/README.md](docs/harness/README.md).
- **Test staging:** khi hệ thống thử nghiệm có bản mới, `tools/staging/` tự bấm thử các luồng và ghi kết quả. Xem [docs/harness/staging.md](docs/harness/staging.md).

## Trong repo có gì

```text
Kho-BK-HUB/
├── docs/
│   ├── tom-tat/       7 chương bản tóm tắt
│   ├── chi-tiet/      9 chương bản chi tiết
│   ├── huong-dan/     hướng dẫn sử dụng theo flow, có ảnh và PDF
│   ├── kiem-thu/      kịch bản test, UAT và kết quả
│   ├── phan-tich/     báo cáo phân tích từng trang
│   └── harness/       giải thích các script tự động
├── issues/            các vấn đề còn chờ chốt
├── diagrams/          ERD, BPMN, user flow, từ điển dữ liệu
├── prototype/         prototype HTML, mở index.html để xem
└── tools/             script ghép tài liệu, đồng bộ, test staging
```

## Kiểm soát tài liệu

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
