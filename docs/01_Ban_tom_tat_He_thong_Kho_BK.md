# Hệ thống Kho BK – Bản tóm tắt

Hệ thống quản lý kho hàng mẫu SampleFlow · thiết kế hiện tại · phiên bản 1.4 · cập nhật 23/12/2026

- [Giới thiệu](#giới-thiệu)
- [1. Tổng quan hệ thống](#1-tổng-quan-hệ-thống)
- [2. Tổ chức kho và vị trí](#2-tổ-chức-kho-và-vị-trí)
- [3. Vai trò và phân quyền](#3-vai-trò-và-phân-quyền)
- [4. Dữ liệu của hệ thống](#4-dữ-liệu-của-hệ-thống)
- [5. Các quy trình nghiệp vụ](#5-các-quy-trình-nghiệp-vụ)
- [6. Trạng thái, cảnh báo và lịch sử](#6-trạng-thái-cảnh-báo-và-lịch-sử)
- [7. Các điểm còn chờ chốt](#7-các-điểm-còn-chờ-chốt)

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

# 1. Tổng quan hệ thống


## 1.1. Hệ thống dùng để làm gì

Kho BK là kho chứa **hàng mẫu (sample)** mà các brand gửi cho BK để phục vụ các hoạt động bán hàng và truyền thông. Hàng mẫu được dùng cho:

- **Livestream:** gồm Live Mega (các ngày đôi như 11.11, 12.12, ngày đầu tháng, cuối tháng và ngày 15) và Live Daily (live hằng ngày).
- **Sự kiện (Event) và Minigame:** quà tặng, gift box cho các chương trình của team Event.
- **Cho KOL / KOC mượn:** để quay video, review sản phẩm.
- **Lưu kho:** hàng chưa dùng hoặc đã dùng một phần được giữ lại, sau đó trả brand hoặc thanh lý khi gần hết hạn hay lưu quá lâu.

Hệ thống SampleFlow giúp trả lời được bốn câu hỏi cho **từng món hàng**:

1. Món hàng này là gì, của shop nào, brand nào, thuộc kho nào?
2. Món hàng đang nằm ở đâu: trong kho, ở phòng live, đang cho mượn hay đang được gửi đi?
3. Ai đang phụ trách hoặc đang giữ món hàng, và đang dùng nó cho việc gì?
4. Món hàng còn hạn sử dụng đến khi nào, đã được mở dùng chưa, đã nằm trong kho bao lâu?

## 1.2. Cách nhận diện từng món hàng

Mỗi món hàng thật (mỗi chai, mỗi hộp, mỗi thỏi son) được dán **một tem RFID riêng**. Mỗi tem chứa một mã gọi là **EPC**, không trùng với bất kỳ tem nào khác. Nhờ vậy:

- Nếu brand gửi 3 thỏi son giống hệt nhau, hệ thống vẫn biết đó là 3 món khác nhau, mỗi món có lịch sử riêng.
- Nhân viên dùng **máy quét RFID cầm tay** để quét một lần được nhiều tem cùng lúc, không cần quét từng mã vạch.
- Mỗi lần món hàng được nhận vào, mang ra studio, cho mượn hay gửi trả brand, hệ thống đều ghi lại để có thể truy vết sau này.

Hệ thống phân biệt hai khái niệm:

- **Mẫu sản phẩm:** là một loại hàng, ví dụ "Son MOOD BLUR BALM STICK – màu 09 HIP BROWN" của shop Clio. Một mẫu có thông tin chung như tên, thương hiệu, giá, link Shopee.
- **Đơn vị hàng:** là một món hàng thật của mẫu đó, gắn với một tem RFID. Một mẫu có thể có nhiều đơn vị. Thông tin riêng của từng đơn vị gồm hạn sử dụng, tình trạng, ngày mở bao bì, vị trí hiện tại.

## 1.3. Các thành phần của hệ thống

Hệ thống gồm ba nơi sử dụng, cùng dùng chung một máy chủ và một cơ sở dữ liệu:

| Thành phần | Ai dùng | Dùng để làm gì |
|---|---|---|
| **Trang ADMIN** | Super Admin | Thiết lập kho, studio, tài khoản, danh mục, cấu hình; nhập file danh sách shop, người phụ trách và deal list cho từng phiên live; sửa dữ liệu khi cần |
| **Trang SampleFlow** | Quản kho, PIC chính, PIC phụ | Làm việc hằng ngày của kho: nhận hàng, dán tem, nhập thông tin, xuất hàng đi live, duyệt và bàn giao hàng cho mượn, trả brand, xử lý hàng cận date |
| **Link mượn riêng** | KOL, KOC, host, team social | Mở trên điện thoại, không cần tài khoản; xem hàng có thể mượn, gửi yêu cầu mượn, xem phiếu mượn và hạn trả, ký nhận khi được bàn giao |

Ngoài ra, mỗi kho có **một máy quét RFID cầm tay**. Máy gửi các mã tem đã quét lên hệ thống; nhờ mỗi máy gắn với một kho, hệ thống biết tem được quét ở kho nào.

## 1.4. Vòng đời của một món hàng

![Quy trình tổng quan kho BK](../diagrams/flow/0-tong-quan.png)

Một món hàng đi qua các bước chính sau:

1. **Super Admin nhập danh sách** shop, người phụ trách và deal list của phiên live vào hệ thống.
2. **Brand giao hàng** về tầng Trệt.
3. **PIC phụ nhận hàng**, dán tem RFID lên từng món, quét tem, chọn đúng sản phẩm trong danh sách và nhập các thông tin còn thiếu như phân loại (size, màu), hạn sử dụng, tình trạng. Món hàng được đưa lên kho của mình (Lầu 6 hoặc Lầu G).
4. **Hàng được xuất ra** để dùng cho một mục đích: Live Mega, Live Daily, Event / Minigame, hoặc cho KOL mượn. Việc xuất kho cần PIC chính duyệt; riêng phiếu mượn thì tài khoản nào cũng duyệt được. Khi hàng rời kho, nhân viên quét tem để hệ thống ghi lại.
5. **Sau khi dùng**, hàng được quét nhận lại (ghi rõ đã dùng hay chưa dùng) và đưa về kho hoặc để lại ở studio, hoặc được **gửi trả brand**.
6. **Khi gần hết hạn hoặc lưu quá lâu**, hệ thống cảnh báo để xử lý: PIC chính quyết định **trả brand**, PIC chính hoặc PIC phụ **thanh lý**.

Mỗi bước trên đều được ghi vào lịch sử của món hàng, gồm thời gian, người thực hiện và vị trí.


---

# 2. Tổ chức kho và vị trí


## 2.1. Sơ đồ vị trí hiện tại

Hàng mẫu nằm trong một tòa nhà, được chia theo **tầng (lầu)**. Mỗi tầng có một vai trò riêng:

| Tầng | Vai trò | Ghi chú |
|---|---|---|
| **Trệt** | Khu nhận hàng | Brand giao hàng về đây trước. Hàng chưa được tính vào kho nào cho đến khi PIC nhận và dán tem |
| **Lầu 6 (L6)** | Kho **LUCKY** và kho **MIN** | Hai kho chung một tầng nhưng quản lý tách biệt, mỗi kho có người phụ trách riêng |
| **Lầu G** | Kho **MIT** | |
| **Lầu 2** | Studio **ST2** | Phòng livestream |
| **Lầu 3** | Studio **ST3** | Phòng livestream |
| **Lầu 5** | Studio **ST5** | Phòng livestream |

Quy định về vị trí:

- **Một kho tương ứng với một khu trên một tầng.** Hệ thống chỉ cần ghi hàng đang ở kho nào hoặc studio nào; chưa cần quản lý chi tiết đến từng kệ.
- **Studio được chọn ngay lúc quét xuất hàng đi live.** Ví dụ khi xuất hàng cho phiên live ở phòng ST3, nhân viên chọn ST3 khi quét.
- **Live Daily** thường diễn ra ở ST2 và ST3. Hàng của Live Daily có thể được chuyển qua lại giữa các phòng live; mỗi lần chuyển đều phải cập nhật vị trí.
- **Hàng trả về sau live** (cả hàng đã dùng và chưa dùng) có thể được để chung tại studio, không cần chia vị trí chi tiết. Khi đưa về kho thì quét để cập nhật lại vị trí.

## 2.2. Ba kho và phạm vi phụ trách

Mỗi kho phụ trách một nhóm shop. Theo danh sách shop hiện tại (file mm_shop_info_PIC, đồng bộ ngày 10/11/2026, 1.068 shop):

| Kho | Tầng | Số shop | Nhóm ngành chủ yếu |
|---|---|---|---|
| **MIN** | Lầu 6 | 438 | Thời trang (Fashion) và Sức khỏe & Sắc đẹp (HB) |
| **MIT** | Lầu G | 409 | Sức khỏe & Sắc đẹp (HB) và Điện tử, điện gia dụng (ELHA) |
| **LUCKY** | Lầu 6 | 157 | Tiêu dùng nhanh (FMCG) và Mẹ & Bé (MKB) |
| *Chưa gán kho* | | 64 | Cần bổ sung kho trước khi đưa vào sử dụng |

Mỗi kho có:

- **1 PIC chính** (người phụ trách chính của kho): Lucky, Min, Mít.
- **Nhiều PIC phụ**, không giới hạn số lượng. PIC phụ cùng PIC chính quản lý chung mọi shop của PIC chính, không chia shop riêng cho từng người (chốt 16/12/2026).
- **1 máy quét RFID cầm tay.**

## 2.3. Mở rộng sau này

Hệ thống được thiết kế để thêm được tòa, tầng, kho và studio mới mà không phải thay đổi cách làm:

- **Super Admin** tạo kho mới trên trang ADMIN bằng cách nhập: tòa, tầng, tên kho, PIC chính và các PIC phụ.
- Studio mới được thêm theo tầng.
- Không cho xoá một kho khi kho đó vẫn còn shop, còn người phụ trách hoặc còn máy quét. Phải chuyển shop và gỡ người, máy quét trước.


---

# 3. Vai trò và phân quyền


## 3.1. Nguyên tắc phân quyền

- **Phân quyền theo Shop ID, không theo brand.** Mỗi shop Shopee (xác định bằng Shop ID) thuộc về một kho. Người của kho nào thì làm việc với các shop của kho đó. Brand gửi hàng trực tiếp cho PIC của shop.
- **Mỗi kho chỉ xem được dữ liệu của kho mình.** PIC chính và PIC phụ của kho LUCKY không thấy hàng của kho MIN hay MIT.
- **Super Admin và Quản kho xem được cả 3 kho.**
- **Tài khoản nào cũng duyệt được phiếu mượn** (Super Admin, Quản kho, PIC chính, PIC phụ), trong phạm vi kho mình xem được.
- **Shop ID cho biết ngành hàng.** Từ Shop ID, hệ thống tra ra kho, ngành hàng và người phụ trách của shop.
- **Mọi thay đổi dữ liệu đều được ghi lịch sử**, gồm: thời gian, người sửa, trường được sửa, giá trị cũ và giá trị mới.

## 3.2. Các vai trò

### Super Admin

- Làm việc trên **trang ADMIN**, là trang riêng, tách khỏi trang SampleFlow của kho.
- Là **người duy nhất được nhập file** danh sách shop, người phụ trách (PIC) và deal list. PIC chính và PIC phụ không nhập file.
- Tạo mới mọi thứ: kho, studio, tài khoản, danh mục (ngành hàng, đơn vị tính, mục đích, tình trạng…), cấu hình cảnh báo và giới hạn mượn.
- Được sửa tay dữ liệu shop, người phụ trách và sản phẩm khi cần.

### Quản kho

- Theo dõi tồn kho của **cả 3 kho**.
- Kiểm tra hàng cận date và hàng lưu kho quá hạn, sau đó **báo cho PIC chính** của kho tương ứng để xử lý.
- Giám sát việc sử dụng phần mềm.
- Được xem, nhập, sửa, xoá dữ liệu để hỗ trợ các kho khi cần. Có thể trực tiếp nhận hàng hoặc nhận hàng trả về.

### PIC chính (Lucky, Min, Mít)

- Mỗi kho có **đúng 1 PIC chính**, phụ trách toàn bộ shop của kho mình.
- **Duyệt xuất kho** (xuất đi live, xuất cho event) đối với các shop thuộc kho mình.
- **Duyệt yêu cầu mượn** của KOL (quyền này mọi tài khoản đều có).
- Nhận cảnh báo hàng cận date, hàng lưu kho quá hạn; **quyết định** liên hệ brand để trả hoặc thanh lý.
- Được xem, nhập, sửa, xoá dữ liệu của kho mình.

### PIC phụ

- Mỗi kho có **nhiều PIC phụ, không giới hạn số lượng**. Các PIC phụ trong cùng kho có **quyền ngang nhau**.
- Là người **nhận hàng chính**: nhận hàng brand giao, dán tem RFID, quét, nhập thông tin sản phẩm.
- Soạn hàng, quét xuất hàng đi live, giao hàng cho người mượn, nhận hàng trả về.
- **Duyệt yêu cầu mượn** của kho mình.
- **Tự quyết định thanh lý** hàng không cần trả brand của kho mình (chốt 15/12/2026). Trả brand vẫn do PIC chính quyết định.
- **Quản lý chung mọi shop của PIC chính** (chốt 16/12/2026): không chia shop riêng cho từng PIC phụ, ai trong nhóm cũng nhập và sửa được. Mọi lần sửa đều được lưu lịch sử (thời gian, ai sửa, sửa trường nào, giá trị cũ → mới).
- Ví dụ: PIC chính phụ trách 100 shop và có 2 PIC phụ thì cả 3 người cùng thấy và cùng làm với đủ 100 shop. Ở kho LUCKY, PIC phụ của team Sample và team BD có quyền ngang nhau.

### KOL (và KOC, host, team social)

- **Không có tài khoản đăng nhập** vào SampleFlow.
- Dùng **đường link riêng** do kho gửi (qua Zalo hoặc mã QR) để mở trang mượn hàng trên điện thoại.
- Chỉ được: xem hàng đang có thể mượn, gửi yêu cầu mượn, xem phiếu mượn và hạn trả, ký nhận khi được bàn giao.

## 3.3. Bảng tổng hợp quyền

| Việc | Super Admin | Quản kho | PIC chính | PIC phụ | KOL |
|---|---|---|---|---|---|
| Vào trang ADMIN, thiết lập kho, tài khoản, danh mục, cấu hình | Có | Không | Không | Không | Không |
| Nhập file shop, PIC và deal list | Có | Không | Không | Không | Không |
| Phạm vi xem dữ liệu | Cả 3 kho | Cả 3 kho | Kho mình | Kho mình | Chỉ hàng có thể mượn |
| Nhận hàng, dán tem, nhập thông tin | Không | Có | Có | Có | Không |
| Sửa thông tin sản phẩm, món hàng (có lưu lịch sử) | Có | Có | Có | Có | Không |
| Duyệt xuất kho | Không | Không | Có | Không | Không |
| Duyệt yêu cầu mượn | Có (cả 3 kho) | Có (cả 3 kho) | Có (kho mình) | Có (kho mình) | Không |
| Soạn hàng, quét xuất, nhận hàng trả về | Không | Có | Có | Có | Không |
| Nhận cảnh báo cận date, lưu kho quá hạn | Không | Có (cả 3 kho) | Có (kho mình) | Có (kho mình) | Không |
| Quyết định trả brand | Không | Không | Có | Không | Không |
| Quyết định thanh lý hàng **không** cần trả brand (chốt 15/12/2026) | Không | Không | Có | Có | Không |
| Gửi yêu cầu mượn qua link riêng | Không | Không | Không | Không | Có |
| Xem nhật ký thao tác | Có | Có | Không | Không | Không |


---

# 4. Dữ liệu của hệ thống


Hệ thống quản lý bốn nhóm dữ liệu chính: **Shop**, **Mẫu sản phẩm**, **Đơn vị hàng** (từng món có tem RFID) và **Danh mục**. Ngoài ra còn có dữ liệu về phiên live, yêu cầu mượn, phiếu vận chuyển và lịch sử.

## 4.1. Shop

Shop là một gian hàng trên Shopee, được xác định bằng **Shop ID**. Shop là đơn vị để phân quyền.

| Trường | Ý nghĩa |
|---|---|
| Shop ID | Mã shop trên Shopee, không trùng |
| Tên shop | Tên hiển thị của shop |
| Ngành hàng | Ngành theo danh mục chung (HB, Fashion, ELHA, FMCG, MKB, Lifestyle) |
| Kho | Kho phụ trách shop: LUCKY, MIN hoặc MIT |
| PIC chính | Lấy theo kho (mỗi kho có 1 PIC chính) |
| PIC phụ | Các PIC phụ của PIC chính, cùng quản lý chung shop; không gán riêng từng shop |
| Link shop | Đường dẫn đến shop trên Shopee |

Nguồn dữ liệu là file danh sách shop do Super Admin nhập. Khi file có thay đổi về kho hoặc PIC, nhập lại file thì hệ thống tự cập nhật.

**Lưu ý về file shop hiện tại (mm_shop_info_PIC):** cột có tên "PIC" thực chất chứa **tên kho** (LUCKY / MIN / MIT), còn cột "PIC phụ" mới là tên người. Khi nhập file cần hiểu đúng hai cột này.

## 4.2. Mẫu sản phẩm

Mẫu là một **loại hàng**, ví dụ "Kem chống nắng Sunplay Skin Aqua 150g". Thông tin của mẫu dùng chung cho mọi món hàng thật của mẫu đó.

| Trường | Ý nghĩa và nguồn |
|---|---|
| Mã BK | Mã nội bộ do hệ thống tự sinh |
| Mã sản phẩm gốc (canonical) | Lấy từ `canonical_product_uid` của file dữ liệu Shopee đã chuẩn hoá; dùng để biết các Item ID nào là cùng một sản phẩm gốc. Một mã canonical có thể có nhiều Item ID |
| Shop ID, Item ID, Model ID | Định danh sản phẩm trên Shopee. Model ID là mã của từng biến thể (màu, size) |
| Phân loại (màu / size) | Ví dụ "09 HIP BROWN", "150g" |
| Tên sản phẩm | Tên gốc và tên đã chuẩn hoá |
| Thương hiệu | Lấy theo thứ tự ưu tiên: brand đã tách từ dữ liệu, tên brand trong deal list, thương hiệu nhập tay |
| Loại, mã model nhà sản xuất, dung tích, số lượng mỗi gói | Thông tin tách từ tên sản phẩm |
| Ngành, danh mục cấp 1, danh mục cấp 2 | Theo cây danh mục Shopee VN 6 ngành |
| Độ tin cậy phân loại, ghi chú rà soát | Cao / Trung bình / Cần rà soát, khi hệ thống tự xếp danh mục |
| Tên shop, link sản phẩm, ảnh | Thông tin hiển thị |
| Giá gốc, giá deal | Lấy từ deal list (chỉ lấy giá và model) |
| Đơn vị tính | Chai, lọ, tuýp, hũ, thỏi, hộp, gói, bộ, cái… |
| PIC chính, PIC phụ | PIC chính tra theo Shop ID từ danh sách shop; PIC phụ là người trong nhóm của PIC chính đó |
| Cần trả brand | Có / Không. Quyết định cách xử lý khi hàng cận date hoặc lưu quá hạn |
| Mã vạch (GTIN) | Nhập khi gắn thẻ cho món hàng đầu tiên của mẫu, rồi lưu lại cho mẫu |
| Đợt nhập, ngày cập nhật, người tạo | Thông tin quản trị |

Đề xuất đang áp dụng: **1 mẫu tương ứng với 1 Model ID**; với sản phẩm không có biến thể thì dùng Item ID.

## 4.3. Đơn vị hàng (từng món có tem RFID)

Đơn vị là **một món hàng thật** đang nằm trong hệ thống, gắn với **một mã EPC** duy nhất.

| Trường | Ý nghĩa |
|---|---|
| Mã EPC | Mã của tem RFID dán trên món hàng; mỗi món một mã, không trùng |
| Thuộc mẫu | Mẫu sản phẩm của món hàng; PIC chọn khi gán thẻ, hoặc quét mã vạch để hệ thống tự nhận |
| Ảnh thực tế | Ảnh chụp lúc nhận hàng: mặt trước, mặt sau, mã vạch, tem; dùng làm bằng chứng tình trạng |
| Hạn sử dụng (HSD) | Nhập tay, hoặc đọc từ ảnh |
| Tình trạng | Mới (mặc định), Đã dùng, hoặc khác (Đã mở seal, Móp / xước vỏ hộp, Thiếu phụ kiện, Hư hỏng…) kèm ghi chú |
| Ngày mở bao bì / bóc seal | Chỉ nhập khi món hàng đã được mở |
| Thời hạn sau mở (PAO) | Ví dụ 12 tháng |
| Hạn sau mở | Hệ thống tự tính = ngày mở + PAO |
| Mã vận đơn nhận | Mã vận đơn brand gửi hàng tới; không bắt buộc |
| Ngày nhận | Mặc định là ngày gắn thẻ |
| Kho / vị trí | Kho LUCKY, MIN, MIT hoặc studio ST2, ST3, ST5 |
| Mục đích | Live Mega, Live Daily, Event / Minigame, KOL mượn… PIC nhập sau khi nhận |
| Trạng thái, người đang giữ | Hệ thống tự cập nhật theo các lần quét |
| Người gắn thẻ, thời điểm gắn | Hệ thống tự ghi |
| Ghi chú | Ghi chú tự do |

## 4.4. Danh mục dùng chung

Super Admin thiết lập sẵn các danh sách để mọi người **chọn** thay vì gõ tay, giữ dữ liệu thống nhất:

| Danh mục | Giá trị |
|---|---|
| Ngành hàng | 6 ngành theo Shopee VN: Sức khỏe & Sắc đẹp (HB), Thời trang (Fashion), Điện tử & Điện gia dụng (ELHA), Tiêu dùng nhanh (FMCG), Mẹ & Bé (MKB), Đời sống (Lifestyle); mỗi ngành có danh mục cấp 1 và cấp 2 (tổng 28 danh mục cấp 1, 288 danh mục cấp 2) |
| Đơn vị tính | Chai, Lọ, Tuýp, Hũ, Thỏi, Hộp, Gói, Bộ, Cái, Đôi, Miếng |
| Mục đích sử dụng | Live Mega, Live Daily, Event / Minigame, KOL mượn |
| Tình trạng khi nhận | Còn nguyên, Đã mở seal, Đã dùng thử, Móp / xước vỏ hộp, Thiếu phụ kiện, Hư hỏng |
| Tình trạng khi trả về | Chưa dùng, Đã dùng (bắt buộc ghi chú) |
| Lý do hàng rời kho | Trả brand, Thanh lý, Event / Minigame, Tặng / tiêu hao |
| Loại người mượn | KOL, KOC, Host, Team social |

## 4.5. Nguồn dữ liệu đầu vào

| Nguồn | Lấy gì | Bỏ gì |
|---|---|---|
| **File dữ liệu sản phẩm Shopee đã chuẩn hoá** (bq-results / Cấu trúc quản lý kho) | Mã canonical, tên, thương hiệu, loại, dung tích, ngành và danh mục | Các cột kỹ thuật như source, matching_result |
| **Deal list của phiên live** (dạng file 2026_10_09_deal-list) | **Chỉ lấy giá** (giá gốc, giá deal) và **model** (Model ID, tên phân loại) | Thông tin quà tặng kèm, voucher, hoa hồng (cms), review / ATC, giảm giá sau voucher |
| **Danh sách shop và PIC** (mm_shop_info_PIC) | Shop ID, tên shop, kho, PIC phụ, ngành hàng | |
| **Cây danh mục Shopee VN** (PDF 6 ngành) | Ngành, danh mục cấp 1, cấp 2 | |

## 4.6. Quy tắc nhập file

- **Chỉ Super Admin được nhập file.** Mỗi phiên live, Super Admin nhập **một file gồm danh sách shop, người phụ trách và deal list**.
- **Nhập được nhiều file, nhiều lần.** Mọi file gốc đều được lưu lại để xem lại về sau.
- **Trùng dòng thì ghi đè bằng dữ liệu mới:** nếu một dòng trong file mới có cùng **cả Item ID lẫn mã canonical** với sản phẩm đã có nhưng khác thông tin (ví dụ tên sản phẩm khác), hệ thống lấy theo file mới. Giá trị cũ được ghi vào lịch sử. Chỉ trùng một trong hai mã thì là 2 sản phẩm khác nhau, không ghi đè nhau (chốt lại 28/12/2026). Ví dụ: cùng một cây son, shop 1 bán ở Item ID 111, shop 2 bán ở Item ID 222, nhập vào là 2 sản phẩm. **Dòng để trống mã canonical vẫn nhập được**, không báo lỗi (chốt lại 21/12/2026). Dòng trống mã mà Item ID đã có trên hệ thống thì cập nhật sản phẩm cũ, giữ nguyên mã canonical đang có; Item ID đó đang ở nhiều sản phẩm thì báo lỗi (chốt 28/12/2026).
- **Người phụ trách thay đổi trong file thì tự cập nhật** vào shop.
- **Kiểm tra trước khi ghi:** hệ thống cho xem trước kết quả (bao nhiêu dòng tạo mới, ghi đè, không đổi, lỗi) và chỉ ghi khi Super Admin xác nhận.
- **Sửa tay vẫn được phép:** sau khi nhập, Super Admin sửa được từng shop, từng sản phẩm.
- **Sản phẩm không có trong file** mà brand vẫn gửi tới thì vẫn được lưu vào kho. Sản phẩm phải có sẵn trong hệ thống: chưa có thì nhờ Quản kho tạo trước, rồi PIC nhập vào mục **Tồn kho lưu trữ**.


---

# 5. Các quy trình nghiệp vụ


Mỗi quy trình dưới đây ghi rõ: ai thực hiện, các bước theo thứ tự, và hệ thống ghi lại những gì.

Sơ đồ chi tiết từng quy trình: [BPMN Kho BK](../diagrams/bpmn/README.md).

---

## 5.1. Thiết lập ban đầu

**Người thực hiện:** Super Admin, trên trang ADMIN. Làm một lần khi bắt đầu, sau đó chỉ sửa khi có thay đổi.

Các bước:

1. **Tạo kho và vị trí:** khai báo tòa, tầng, tên kho; gắn PIC chính và các PIC phụ cho từng kho. Khai báo khu nhận hàng ở tầng Trệt và các studio ST2, ST3, ST5.
2. **Tạo tài khoản:** tài khoản cho Quản kho, PIC chính, PIC phụ, mỗi người gắn với vai trò và kho của mình.
3. **Đăng ký máy quét:** mỗi kho một máy quét RFID cầm tay.
4. **Thiết lập danh mục:** ngành hàng, đơn vị tính, mục đích, tình trạng, lý do rời kho, loại người mượn.
5. **Cấu hình quy tắc:** ngưỡng cảnh báo cận date, số tháng lưu kho tối đa, bật / tắt thông báo, giới hạn số món và số ngày KOL được mượn.

Thứ tự này là bắt buộc: phải có kho thì mới gắn được người; phải có người thì file nhập mới ghép được tên PIC; phải có danh mục thì file nhập mới ghép được ngành, đơn vị tính.

---

## 5.2. Nhập danh sách shop, PIC và deal list cho phiên live

**Người thực hiện:** Super Admin, trên trang ADMIN.

1. Chuẩn bị **một file** gồm danh sách shop, người phụ trách và deal list (sản phẩm, giá) của phiên live.
2. Tải file lên trang ADMIN. Hệ thống **lưu file gốc** và đọc từng dòng.
3. Hệ thống kiểm tra và cho xem trước kết quả:
   - **Tạo mới:** shop hoặc sản phẩm chưa có.
   - **Ghi đè:** sản phẩm có cùng Item ID và cùng mã canonical nhưng khác dữ liệu, lấy theo file mới.
   - **Không đổi:** trùng hoàn toàn với dữ liệu đã có.
   - **Lỗi:** thiếu Shop ID hoặc Item ID, sai định dạng, kho không tồn tại. Để trống mã canonical thì vẫn nhập được; Item ID đã có thì cập nhật sản phẩm cũ.
4. Nếu có dòng lỗi, Super Admin sửa file rồi tải lại.
5. Super Admin xác nhận. Hệ thống ghi dữ liệu, gắn PIC theo Shop ID và ghi các thay đổi vào nhật ký.
6. Sau khi nhập, Super Admin kiểm tra lại danh sách shop (shop nào chưa có PIC chính) và danh sách sản phẩm (sản phẩm nào thiếu thông tin), đánh dấu **sản phẩm cần trả brand**.

Kết quả: shop và sản phẩm hiện ra trên SampleFlow, đúng kho phụ trách. Lúc này **chưa có món hàng nào** trong kho, vì hàng thật chưa được nhận và dán tem.

---

## 5.3. Nhận hàng từ brand và nhập kho

![Flow 1: nhận hàng và nhập kho](../diagrams/flow/1-nhap-kho.png)

**Người thực hiện:** PIC phụ (hoặc PIC chính, Quản kho) của kho phụ trách shop.

1. **Brand giao hàng** về tầng Trệt theo danh sách của phiên live.
2. Người nhận kiểm tra: sản phẩm này có trong danh sách (deal list) không?

**Trường hợp sản phẩm có trong danh sách:**

3. **Dán tem RFID** lên từng món hàng: mỗi món một tem. Sản phẩm lớn (ví dụ hộp bút chì) chỉ dán **một thẻ chung**; các món con bên trong không dán thẻ, mã con do hệ thống tự sinh. Hàng nhỏ như son gom thành một nhóm (hộp, túi zip hoặc khay), dán một thẻ cho cả nhóm. Trên form Gắn thẻ, người nhận chọn 1 trong 3 cách: **Thẻ riêng**, **Thẻ chung** hoặc **Không thẻ** (chốt 22/12/2026).
4. **Quét tem** bằng máy cầm tay và chụp ảnh món hàng. Mã tem hiện trên SampleFlow ở mục "Chờ chọn sản phẩm".
5. **Gán thẻ:** chọn sản phẩm tương ứng trong danh sách. Hệ thống tự điền các thông tin có sẵn của mẫu (tên, thương hiệu, shop, giá, ngành, đơn vị tính, PIC).
6. **Nhập thêm thông tin riêng của món hàng:** phân loại (size / màu), hạn sử dụng, ngày mở bao bì và thời hạn sau mở (nếu đã mở), tình trạng khi nhận, mã vận đơn nhận (không bắt buộc), ngày và giờ nhận, mục đích sử dụng (Daily, SBE, Mega, Minigame, Trả brand, Event). Có thể chọn nhiều tem cùng lúc để gán vào cùng một sản phẩm.
7. **Xác nhận nhập kho.** Món hàng chuyển sang trạng thái **Trong kho**, vị trí là kho của shop (Lầu 6 hoặc Lầu G).

**Trường hợp sản phẩm không có trong danh sách:**

3. Không dán tem. **Hàng trả brand và hàng event** cũng làm như vậy: nhập tay, không dán tem, để tiết kiệm tem.
4. Sản phẩm chưa có trong hệ thống thì nhờ Quản kho **tạo sản phẩm trước**. Sau đó người nhận chọn sản phẩm và nhập vào mục **Tồn kho lưu trữ** (số lượng, hạn sử dụng, có cần trả brand không).

Hệ thống ghi lại: người nhận, thời gian, ảnh, các thông tin đã nhập, và một dòng "nhận hàng, gắn thẻ" trong lịch sử của món hàng.

---

## 5.4. Xuất hàng đi Live Mega

![Flow 2: xuất live và nhận lại](../diagrams/flow/2-xuat-live.png)

**Live Mega** là các phiên live lớn vào các ngày đôi (11.11, 12.12…), ngày đầu tháng, cuối tháng và ngày 15.

**Người thực hiện:** PIC chính duyệt; PIC phụ hoặc Quản kho soạn và xuất hàng.

1. Có **yêu cầu xuất hàng** theo danh sách sản phẩm của phiên live.
2. **PIC chính duyệt** yêu cầu. Nếu không đồng ý thì từ chối hoặc yêu cầu sửa.
3. **PIC phụ soạn hàng** theo yêu cầu đã duyệt.
4. **Quét tem** từng món khi hàng rời kho; chọn **mục đích** (Live Mega) và chọn **studio** sẽ dùng (ST2, ST3 hoặc ST5).
5. **Xác nhận xuất.** Vị trí của món hàng chuyển thành studio đã chọn; hệ thống ghi mục đích, giờ, người xuất.

Quy định:

- **Mỗi phiên live có 3 người của 3 kho.** Kho nào chỉ xuất hàng của kho đó.
- Brand có thể **nghiệm thu** sau live, ví dụ xác nhận sản phẩm "đã được review trên live".

**Sau khi live xong**, có hai hướng:

- **Trả về kho:** mang hàng về, quét tem, nhập tình trạng (đã dùng hay chưa dùng, có ghi chú nếu đã dùng) và vị trí; xác nhận nhập lại kho.
- **Trả brand ngay:** với hàng brand muốn nhận lại ngay sau live (đầu, giữa hoặc cuối phiên), gửi trả brand theo quy trình 5.8. *Cách làm chi tiết của hướng này đang chờ chốt (xem mục 7).*

---

## 5.5. Xuất hàng đi Live Daily

Sơ đồ chung với Live Mega, xem mục 5.4.

**Live Daily** là các phiên live hằng ngày, thường ở ST2 và ST3.

**Người thực hiện:** PIC chính duyệt; PIC phụ hoặc Quản kho soạn, xuất và chuyển hàng.

1. Xuất hàng **giống Live Mega**: có yêu cầu, PIC chính duyệt, PIC phụ soạn hàng, quét tem, chọn mục đích Live Daily và studio, xác nhận xuất.
2. Sau mỗi phiên live, có hai hướng:
   - **Chuyển thẳng sang studio khác** để live tiếp, không bắt buộc phải về kho. **Mỗi lần chuyển đều quét tem** để cập nhật vị trí và ghi vào lịch sử.
   - **Trả về kho:** quét tem, nhập tình trạng và vị trí, xác nhận nhập kho.

---

## 5.6. Xuất hàng cho Event / Minigame

Hàng cho event và minigame chủ yếu là **gift box** và **quà minigame** của team Event.

**Quà minigame không nhập kho BK** (chốt ngày 04/12). Quy trình dưới đây áp dụng cho hàng event đã nhập kho.

**Người thực hiện:** PIC chính duyệt; PIC phụ hoặc Quản kho soạn và gửi hàng.

1. Hàng event **được nhận và nhập kho trước** theo quy trình 5.3 (nhập tay, không dán tem).
2. Có **yêu cầu xuất** cho event / minigame.
3. **PIC chính duyệt.**
4. PIC phụ **soạn hàng, quét tem** khi xuất.
5. **Bắt buộc nhập mã vận đơn** của đơn vị vận chuyển.
6. Hàng được gửi sang team Event và **rời khỏi kho**: hệ thống tự trừ tồn và lưu lịch sử.


---

## 5.7. Cho KOL mượn hàng

![Flow 3: cho KOL mượn hàng](../diagrams/flow/3-cho-muon.png)

**Người thực hiện:** KOL (tạo yêu cầu); người của kho chứa sản phẩm, vai trò nào cũng được (duyệt); PIC phụ hoặc Quản kho (soạn, giao, nhận lại, đòi hàng).

1. **KOL mở đường link mượn riêng** trên điện thoại. Link do kho gửi qua Zalo hoặc mã QR; không cần tài khoản.
2. KOL **chọn sản phẩm, số lượng, mục đích** (ví dụ quay video TikTok) và **ngày trả**.
3. Hệ thống **kiểm tra**: sản phẩm còn đủ trong kho không, có vượt giới hạn không (số món tối đa một người được giữ cùng lúc, số ngày mượn tối đa). Nếu vượt thì cảnh báo, không cho gửi.
4. Yêu cầu **tự gửi tới kho của shop** chứa sản phẩm.
5. **Người của kho duyệt** hoặc từ chối: ai cũng có quyền duyệt phiếu mượn.
6. PIC phụ **soạn hàng, quét tem, bàn giao** cho KOL. KOL ký nhận trên link. Có thể chụp ảnh và biên bản lúc bàn giao. Nếu gửi hàng qua đơn vị vận chuyển thì **bắt buộc nhập mã vận đơn**.
7. Hệ thống **nhắc hạn trả** qua số điện thoại hoặc Zalo. **Quá hạn** thì cảnh báo để kho đòi hàng.
8. **KOL trả hàng:** báo cho PIC, PIC phụ hoặc Quản kho. Người nhận quét tem, ghi tình trạng (chưa dùng / đã dùng), chụp ảnh và biên bản lúc trả, nhập lại kho.

---

## 5.8. Trả hàng về brand

Sơ đồ chung với hàng cận date, xem mục 5.9.

**Người thực hiện:** PIC chính quyết định; PIC phụ hoặc Quản kho soạn và gửi.

1. Có lý do trả brand: brand yêu cầu nhận lại sau live, hoặc hàng cận date / lưu quá hạn mà sản phẩm được đánh dấu **cần trả brand** (xem 5.9).
2. Tạo **phiếu vận chuyển** với lý do "Trả brand". Người nhận là brand của sản phẩm.
3. Quét tem các món hàng cần trả, hoặc chọn theo sản phẩm với hàng không có thẻ.
4. **Bắt buộc chụp ít nhất 1 ảnh gửi shipper** (có thể thêm video) và **nhập mã vận đơn** khi gửi đi.
5. Hàng **rời khỏi kho**, trạng thái chuyển thành "Đã trả brand"; lịch sử được lưu lại.

---

## 5.9. Xử lý hàng cận date và hàng lưu kho quá hạn

![Flow 4: hàng cận date và trả brand](../diagrams/flow/4-can-date-tra-brand.png)

**Người thực hiện:** Hệ thống (cảnh báo); Quản kho (báo PIC chính); PIC chính (quyết định).

1. **Hệ thống kiểm tra mỗi ngày.**
2. Món hàng bị cảnh báo khi:
   - **Cận date:** hạn sử dụng còn **90 ngày trở xuống**; hoặc
   - **Lưu kho lâu:** từ **3 tháng** cần xử lý (cam), từ **9 tháng** cần thanh lý (đỏ), từ **1 năm** tiếp tục nhắc thanh lý với món chưa xử lý.
3. Hệ thống gửi **thông báo / popup** cho Quản kho, PIC chính và PIC phụ. PIC chỉ thấy cảnh báo của kho mình; Quản kho thấy cả 3 kho.
4. **Quản kho báo PIC chính** của kho tương ứng.
5. PIC chính xem sản phẩm có **cần trả brand** không:
   - **Cần trả brand:** PIC chính **liên hệ brand** để quyết định trả lại hay thanh lý.
   - **Không cần trả brand:** PIC chính hoặc PIC phụ **tự quyết định** thanh lý (chốt 15/12/2026).
6. Thực hiện:
   - **Trả brand:** theo quy trình 5.8, bắt buộc mã vận đơn.
   - **Thanh lý:** ghi nhận lý do "Thanh lý", món hàng rời kho.
7. Hệ thống cập nhật trạng thái và lưu lịch sử. Có **danh sách hàng trả về brand** để theo dõi.

---

## 5.10. Kiểm kê (tham khảo)

**Người thực hiện:** PIC chính, PIC phụ, Quản kho.

*Quy trình này chưa có trong danh sách công việc chính thức, được giữ lại để tham khảo.*

1. Mở một đợt kiểm kê cho một kho hoặc một tầng.
2. Quét toàn bộ hàng trên tầng bằng máy cầm tay.
3. Hệ thống so sánh với dữ liệu: món nào **thiếu** (có trong hệ thống nhưng không quét thấy), món nào **thừa**, tem nào **lạ**.
4. Nếu có chênh lệch thì xử lý từng trường hợp và ghi phiếu điều chỉnh; mọi điều chỉnh đều có lịch sử.

Lưu ý: một tem không quét thấy chưa chắc là món hàng đã mất (có thể do bị che hoặc đặt sai chỗ), cần kiểm tra lại trước khi báo thất lạc.


---

# 6. Trạng thái, cảnh báo và lịch sử


## 6.1. Trạng thái của một món hàng

Trạng thái của món hàng do **hệ thống tự cập nhật** theo các lần quét và thao tác, người dùng không chọn tay.

| Trạng thái | Khi nào |
|---|---|
| **Chưa gán** | Tem đã được quét nhưng chưa gắn vào sản phẩm nào |
| **Trong kho** | Đã gán thẻ và xác nhận nhập kho, hoặc đã được quét nhận lại về kho |
| **Chờ xuất kho** | Đã có yêu cầu xuất được duyệt, đang chờ soạn và quét |
| **Tại studio / Đang live** | Đã quét xuất ra studio cho Live Mega hoặc Live Daily |
| **Đang cho mượn** | Đã bàn giao cho KOL |
| **Quá hạn trả** | Đang cho mượn nhưng đã qua ngày trả |
| **Đang vận chuyển** | Đã có phiếu gửi đi (trả brand, event) và đang trên đường |
| **Đã trả brand** | Đã gửi trả brand, ra khỏi kho |
| **Đã thanh lý / Đã xuất event** | Ra khỏi kho vì thanh lý hoặc đã gửi cho event / minigame |
| **Thất lạc** | Không tìm thấy sau khi kiểm tra |

Một món hàng **chỉ được nhập kho một lần**. Mỗi lần trạng thái thay đổi đều được ghi thành một dòng trong lịch sử của món hàng.

## 6.2. Ngưỡng cảnh báo và cấu hình

Các con số dưới đây do **Super Admin cấu hình** trên trang ADMIN, giá trị hiện tại như sau:

| Cấu hình | Giá trị hiện tại | Ý nghĩa |
|---|---|---|
| Ngưỡng cận date | **90 ngày** | Cảnh báo khi hạn sử dụng còn 90 ngày trở xuống |
| Cảnh báo lưu kho mốc 1 | **3 tháng** | Cần xử lý, màu cam. Hàng cần trả brand: PIC chính liên hệ brand; hàng không cần trả brand: PIC chính hoặc PIC phụ tự quyết |
| Cảnh báo lưu kho mốc 2 | **9 tháng** | Cần thanh lý, màu đỏ |
| Cảnh báo lưu kho mốc 3 | **1 năm** | Tiếp tục cảnh báo cần thanh lý với món chưa được xử lý |
| Hiện popup khi đăng nhập | Bật | Quản kho và PIC chính thấy danh sách hàng cần xử lý ngay khi đăng nhập |
| Số món tối đa KOL giữ cùng lúc | Super Admin đặt | Vượt thì KOL không gửi được yêu cầu |
| Số ngày mượn tối đa | Super Admin đặt | Quá hạn thì cảnh báo đòi hàng |

**Ai nhận cảnh báo:**

- **PIC chính và PIC phụ:** chỉ cảnh báo của kho mình.
- **Quản kho:** cảnh báo của cả 3 kho.
- Thông báo gửi đến **tất cả tài khoản liên quan theo từng nhánh**.

**Các loại thông báo:**

- Hàng cận date.
- Hàng cần trả brand lưu quá hạn.
- Hàng không cần trả brand lưu quá hạn.
- Yêu cầu mượn đang chờ duyệt (ai cũng duyệt được).
- Hàng về kho khác số lượng đã xuất.
- KOL quá hạn trả hàng.

## 6.3. Lịch sử và nhật ký

Hệ thống lưu hai loại lịch sử:

**Lịch sử của từng món hàng:** mỗi lần món hàng thay đổi đều thêm một dòng mới, không sửa và không xoá dòng cũ. Các sự kiện được ghi gồm:

- Gán thẻ, nhập kho.
- Xuất đi live, chuyển giữa các studio, nhận lại về kho.
- Cho mượn, trả lại.
- Trả brand, thanh lý, gửi cho event.

Mỗi dòng ghi thời gian, người thực hiện, vị trí trước và sau, và phiếu hoặc yêu cầu liên quan (nếu có).

**Nhật ký chỉnh sửa dữ liệu:** ghi lại mọi lần sửa shop, sản phẩm, món hàng và phân quyền. Mỗi dòng gồm:

- **Thời gian** sửa.
- **Người** sửa.
- **Đối tượng** bị sửa (shop nào, sản phẩm nào).
- **Trường** bị sửa.
- **Giá trị cũ → giá trị mới.**

Nhật ký này đặc biệt cần thiết vì **nhiều PIC phụ cùng quản lý chung shop**: khi có sai sót, Quản kho và Super Admin xem được ai đã sửa gì.


---

# 7. Các điểm còn chờ chốt


Các câu hỏi dưới đây là một phần của hệ thống hiện tại nhưng **chưa có câu trả lời cuối cùng**. Cần chốt trước khi hoàn thiện các quy trình liên quan.

## 7.1. Về nhập dữ liệu

1. **Khoá dùng để nhận ra sản phẩm trùng khi nhập file:** **đã chốt lại 28/12/2026, phải trùng cả Item ID lẫn mã canonical**, vì một mã canonical có thể có nhiều Item ID. Dòng để trống mã canonical vẫn nhập được (chốt 21/12/2026); Item ID đã có thì cập nhật sản phẩm cũ (chốt 28/12/2026).
2. **Một mẫu sản phẩm tương ứng với Item ID hay Model ID:** đề xuất 1 mẫu = 1 Model ID (mỗi màu, mỗi size là một mẫu), sản phẩm không có biến thể thì dùng Item ID.
3. **Số lô:** có cần quản lý số lô thật không, hay chỉ cần hạn sử dụng?
4. **Hàng cũ trên KiotViet:** có chuyển sang hệ thống mới không? Nếu chuyển thì mỗi món phải được dán tem và nhập như hàng mới.
5. **Dữ liệu shop chưa đầy đủ:** 64 shop chưa có kho; một số tên người viết khác nhau (cùng một tên nhưng viết hoa, viết thường khác nhau); một số người làm ở 2 kho. Cần làm sạch trước khi nhập.

## 7.2. Về xuất kho và live

6. **Trả brand ngay sau Live Mega:** cách làm cụ thể đang chờ Super Admin chốt. Ví dụ: có cho gửi trả thẳng từ studio không, hay phải đưa về kho rồi mới gửi.
7. **Thời điểm trừ tồn:** coi món hàng đã rời kho từ lúc quét xuất, hay từ lúc bàn giao xong?
8. **Duyệt một phần:** nếu yêu cầu xuất 10 món nhưng kho chỉ còn 8, PIC chính có được duyệt 8 không?
9. **Tháo tem khi xuất:** có tháo tem RFID khi hàng rời kho và dán tem mới khi nhập lại không? Nếu tháo tem thì hệ thống mất khả năng theo dõi một món hàng xuyên suốt. Cũng cần chốt cách dán tem để không ảnh hưởng thẩm mỹ sản phẩm khi lên live.

## 7.3. Về event, minigame và cho mượn

10. **Kho của team Event (đã chốt 04/12):** quà minigame **không nhập kho BK**. Câu hỏi ban đầu: team Event có kho riêng trên ứng dụng của mình (một kho hàng tự mua như giấy gói quà, một kho hàng brand mang tới), trong khi quà minigame lại được BK bốc và trừ tồn ở kho BK. Cần chốt ranh giới: hàng nào nằm ở kho BK, hàng nào nằm ở kho team Event.
11. **Tài khoản cho người mượn và người ngoài kho:** team Event và người mượn có cần tài khoản riêng không, hay chỉ dùng link?
12. **Hạn trả và xử lý khi mất / hỏng hàng mượn:** mặc định mượn bao nhiêu ngày, xử lý thế nào khi trả trễ, mất hoặc hỏng.

## 7.4. Về quyền và cấu hình

13. **Phạm vi sửa sản phẩm của PIC phụ:** PIC phụ được sửa những trường nào của sản phẩm.
14. **Quy tắc lưu kho (đã chốt 04/12):** cảnh báo từ 3 tháng (cần xử lý, cam), 9 tháng (cần thanh lý, đỏ), 1 năm (tiếp tục nhắc). PIC chính quyết định trả brand; thanh lý thì PIC phụ cũng làm được (chốt 15/12/2026).
15. **Ngưỡng cận date:** ghi chú gốc có chỗ viết "quá 90 ngày", có chỗ viết "còn 90 ngày trở xuống". Báo cáo này dùng cách hiểu **còn 90 ngày trở xuống thì cảnh báo**; cần xác nhận lại.
16. **Tần suất kiểm kê** và cách xử lý hàng thất lạc.

## 7.5. Phát sinh sau buổi demo 04/12

17. **Trạng thái phiếu vận chuyển:** tài liệu có bước Chờ duyệt, Đã duyệt, Đã đóng gói; hệ thống thử nghiệm BK HUB không có bước duyệt và có thêm trạng thái Thất lạc. Cần chốt dùng bộ trạng thái nào (ISS-18).
18. **Lý do "Chuyển kho":** có trong bộ lọc danh sách vận chuyển của BK HUB nhưng không có ở form tạo phiếu (ISS-19).
19. **Minigame trong mục đích sử dụng:** form nhập kho vẫn cho chọn Minigame, trong khi quà minigame không nhập kho BK (ISS-20).
20. **Tích hợp đơn vị vận chuyển:** hãng nào tích hợp trước, ai giữ API token / Shop ID của từng hãng (ISS-21).
