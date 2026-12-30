# Hướng dẫn sử dụng BK HUB theo flow

Cập nhật 28/12/2026 · Căn cứ: hệ thống thật trên staging, ảnh chụp ngày 15/12 và 28/12/2026

Cuốn này hướng dẫn **theo việc cần làm**, từ đầu đến cuối. Muốn tới một phần cụ thể thì bấm vào mục lục bên dưới.

Cuốn này chỉ tả **những gì hệ thống đang có**.

**Mới từ 28/12/2026:** gắn thẻ theo nhóm (**Thẻ chung**: 1 thẻ cho nhiều món). Xem [cách gắn](#2-2), [cách lấy món ra](#3-5) và [cách xử lý món trong nhóm](#4-6).

<a id="muc-luc"></a>

## Mục lục

<!-- toc -->

1. [Thiết lập và nhập dữ liệu](#phan-1): tạo kho, danh mục, người dùng, shop, sản phẩm, người mượn, cấu hình.
    - [1.0 Thứ tự làm](#1-0) · [1.1 Kho và studio](#1-1) · [1.2 Danh mục](#1-2) · [1.3 Người dùng](#1-3) · [1.4 Shop, thương hiệu](#1-4) · [1.5 Sản phẩm](#1-5) · [1.6 Người mượn](#1-6) · [1.7 Cấu hình](#1-7) · [1.8 Hay gặp](#1-8)
2. [Nhập kho](#phan-2): thẻ riêng, thẻ chung, không thẻ, sửa món nhập nhầm.
    - [2.0 Chọn cách nhập](#2-0) · [2.1 Thẻ riêng](#2-1) · [2.2 Thẻ chung](#2-2) · [2.3 Không thẻ](#2-3) · [2.4 Các ô cần điền](#2-4) · [2.5 Hạn dùng](#2-5) · [2.6 Kiểm lại, sửa](#2-6) · [2.7 Trang nhóm](#2-7) · [2.8 Hay gặp](#2-8)
3. [Xuất và nhập lại](#phan-3): xuất studio, cho mượn, vận chuyển, xuất kho.
    - [3.0 Chọn cách xuất](#3-0) · [3.1 Xuất studio](#3-1) · [3.2 Cho mượn](#3-2) · [3.3 Vận chuyển](#3-3) · [3.4 Xuất kho](#3-4) · [3.5 Lấy món từ nhóm](#3-5) · [3.6 Hay gặp](#3-6)
4. [Xử lý món có vấn đề](#phan-4): thất lạc, tìm thấy, tiêu hủy, gỡ, trả về kho.
    - [4.0 Chọn đúng nút](#4-0) · [4.1 Thất lạc](#4-1) · [4.2 Tìm thấy](#4-2) · [4.3 Tiêu hủy](#4-3) · [4.4 Gỡ](#4-4) · [4.5 Trả về kho](#4-5) · [4.6 Món trong nhóm](#4-6) · [4.7 Hay gặp](#4-7)
5. [Theo dõi](#phan-5): tổng quan, cảnh báo, tồn kho, tra cứu, nhật ký.
    - [5.1 Tổng quan](#5-1) · [5.2 Cảnh báo](#5-2) · [5.3 Tồn kho](#5-3) · [5.4 Tra cứu](#5-4) · [5.5 Nhật ký](#5-5) · [5.6 Hay gặp](#5-6)
6. [Máy quét cầm tay](#phan-6): app trên máy Chainway, gắn thẻ, tra thẻ, xuất studio, quét vào trang web.
    - [6.0 Mở app, đọc thẻ](#6-0) · [6.1 Gắn thẻ](#6-1) · [6.2 Tra thẻ](#6-2) · [6.3 Studio](#6-3) · [6.4 Cho mượn](#6-4) · [6.5 Vận chuyển](#6-5) · [6.6 Mất, hỏng, xuất kho](#6-6) · [6.7 Quét vào web](#6-7) · [6.8 Tìm món, cài đặt](#6-8) · [6.9 Hay gặp](#6-9)

<!-- /toc -->

**Bốn vai trong hệ thống**

| Vai | Làm gì |
|---|---|
| Admin | Thiết lập toàn hệ thống, thấy cả 3 kho |
| Quản kho | Quản lý hàng cả 3 kho, tạo sản phẩm, shop, người mượn |
| PIC chính | Phụ trách một kho (Lucky, Min hoặc Mit), thêm PIC phụ của mình |
| PIC phụ | Làm việc hằng ngày trong kho của PIC chính |

---

<a id="phan-1"></a>

## 1. Thiết lập và nhập dữ liệu

Phần này làm **một lần lúc bắt đầu**, sau đó chỉ làm lại khi có thay đổi: thêm kho, thêm người, có shop hay mẫu hàng mới.

<a id="1-0"></a>

### 1.0. Thứ tự làm

Làm **đúng thứ tự** dưới đây. Bước sau cần dữ liệu của bước trước. Ví dụ tạo sản phẩm phải chọn shop, nên shop phải có trước.

| Bước | Việc | Ai làm | Màn hình |
|---|---|---|---|
| 1 | [Tạo kho và studio](#1-1) | Admin | Vị trí kho, Vị trí studio |
| 2 | [Điền các danh mục dùng chung](#1-2) | Admin | Ngành hàng, Đơn vị tính… (8 màn) |
| 3 | [Cho người dùng vào hệ thống](#1-3) | Admin, PIC chính | Nhân sự, Nhân viên |
| 4 | [Thêm shop và thương hiệu](#1-4) | Admin, Quản kho | Shop, Thương hiệu |
| 5 | [Đưa sản phẩm vào](#1-5) | Admin, Quản kho | Nhập dữ liệu, Tạo sản phẩm |
| 6 | [Thêm người mượn](#1-6) | Admin, Quản kho | Người mượn |
| 7 | [Chỉnh cấu hình](#1-7) | Admin | Cấu hình |

Xong 7 bước, hệ thống đã có **tên** sản phẩm nhưng **kho vẫn chưa có món nào**. Món thật được nhập ở [Phần 2](#phan-2).

**Ví dụ:** kho mới nhận một shop son tên "Dove Official", do PIC chính Lucky phụ trách.

1. Kho Lucky đã có (bước 1), danh mục đã có (bước 2).
2. Lucky đã có tài khoản (bước 3).
3. Quản kho thêm shop "Dove Official", chọn PIC là Lucky (bước 4).
4. Quản kho tạo sản phẩm "Son dưỡng Dove", chọn shop "Dove Official" (bước 5).
5. Lucky và PIC phụ của Lucky giờ thấy sản phẩm này, sẵn sàng nhập hàng.

<a id="1-1"></a>

### 1.1. Tạo kho và studio

**Ai làm:** Admin. **Menu:** Vị trí kho, Vị trí studio.

**Tạo kho:**

![Hộp Thêm vị trí kho](anh/vi-tri-kho-2-them.png)

1. Vào **Vị trí kho**, bấm **Thêm vị trí**.
2. Điền **Tên** (1), **Tòa** (2), **Tầng** (3), **Địa chỉ** (4).
3. Chọn **Người phụ trách** (5). Ghi chú (6) nếu cần, ví dụ hàng dễ vỡ.
4. Bấm **Thêm vị trí** (7).

**Tạo studio:** để chọn nơi mang hàng ra khi đi live.

![Hộp Thêm vị trí studio](anh/vi-tri-studio-2-them.png)

1. Vào **Vị trí studio**, bấm **Thêm vị trí studio**.
2. Gõ **Tên** (1), ví dụ Tầng 5 · Studio. Gõ **Địa chỉ** (2) nếu studio ở tòa khác.
3. Bấm **Thêm** (3).

**Cần nhớ:**

- **Xóa kho hay studio là mất hẳn.** Chỉ xóa khi không còn món nào ở đó.
- Đổi người phụ trách kho **không** làm họ thấy hàng. Ai thấy hàng là do PIC của **shop** ([bước 4](#1-4)).

<a id="1-2"></a>

### 1.2. Điền các danh mục dùng chung

**Ai làm:** Admin. Đây là các danh sách để mọi người **chọn**, thay vì gõ tay. Hệ thống đã có sẵn, chỉ thêm khi thiếu.

| Danh mục | Dùng ở đâu | Ví dụ |
|---|---|---|
| Ngành hàng | Tạo sản phẩm, có 3 cấp: ngành, cấp 1, cấp 2 | Sức khỏe & Sắc đẹp › Sắc Đẹp |
| Đơn vị tính | Tạo sản phẩm | Chai, Hộp, Tuýp |
| Mục đích sử dụng | Nhập hàng | Event, Trả brand, Mega đầu tháng |
| Tình trạng nhập hàng | Lúc nhận hàng | Còn nguyên, Móp / xước vỏ hộp |
| Tình trạng sử dụng | Lúc mang hàng về kho | Đã dùng |
| Lý do xuất kho | Xuất kho, vận chuyển | Trả brand, Thanh lý |
| Đơn vị vận chuyển | Phiếu vận chuyển | GHN, Grab Express |
| Danh sách địa chỉ | Địa chỉ giao hàng | Có sẵn 34 tỉnh thành, không cần sửa |

**Cách thêm:** hầu hết các màn này giống nhau. Gõ tên vào ô cuối danh sách rồi bấm nút **Thêm…** ngay bên cạnh.

![Màn hình Tình trạng nhập hàng](anh/tinh-trang-nhap-hang-1.png)

Ví dụ ở màn Tình trạng nhập hàng: gõ tên mới (6), bấm **Thêm tình trạng** (7). Đánh dấu **Bắt buộc ghi chú** (3) nếu người nhập phải ghi thêm, ví dụ Đã dùng thử thì ghi đã dùng bao nhiêu. Giữ và kéo hai gạch ngang (1) để đổi thứ tự trong danh sách chọn.

**Riêng Ngành hàng** có nhiều cấp: bấm **Thêm ngành** để thêm ngành lớn, bấm nút ba chấm ở một ngành rồi chọn **Thêm danh mục con** để thêm cấp nhỏ hơn.

**Cần nhớ:**

- **Đổi tên Đơn vị tính là đổi ở mọi sản phẩm.** Đổi Chai thành Lọ thì mọi sản phẩm ghi Chai đều thành Lọ.
- **Xóa Mục đích sử dụng là gỡ nhãn đó khỏi mọi món** đang gắn. Chỉ muốn đổi chữ thì bấm Sửa.
- Mục nào đã có hàng hay phiếu dùng thì không xóa được. Ngành hàng thì bấm **Ẩn**, đơn vị vận chuyển thì bấm **Tắt**.

<a id="1-3"></a>

### 1.3. Cho người dùng vào hệ thống

Gồm 2 việc: Admin **tạo tài khoản**, rồi PIC chính **nhận PIC phụ** về nhóm mình. Thiếu việc thứ hai thì PIC phụ đăng nhập được nhưng không thấy hàng nào.

**Việc 1: Admin mời người mới**

![Hộp Mời thành viên](anh/nhan-su-2-moi.png)

1. Vào **Nhân sự**, bấm **Mời thành viên**.
2. Gõ **Email** (1).
3. Chọn **Vai trò** (2). **Ô này để sẵn Admin, nhớ đổi lại cho đúng**, ví dụ PIC phụ.
4. Bấm **Tạo liên kết mời** (3).
5. Chép liên kết, gửi riêng cho người đó qua Zalo hoặc Lark. Người đó mở ra và tự đặt mật khẩu.

Muốn biết họ đã vào chưa, bấm **Lời mời**. Cột Trạng thái ghi **Đã chấp nhận** là xong; ghi **Đã hết hạn** thì mời lại.

Nhiều người một lúc thì dùng file, xem [mục 1.5](#1-5), file số 1.

**Việc 2: PIC chính nhận PIC phụ**

![Hộp Thêm nhân viên](anh/nhan-vien-2-them.png)

1. PIC chính vào **Nhân viên**, bấm **Thêm**.
2. Gõ tên hoặc email để tìm, đánh dấu người cần thêm. Chọn nhiều người được.
3. Bấm **Thêm … người**.

Hộp này chỉ hiện người **đã có tài khoản** và **chưa thuộc nhóm nào**. Mỗi người chỉ có một PIC chính.

**Khi có người nghỉ việc:**

1. Chuyển shop của họ cho người khác ở **Shop**, nút **Gán PIC** ([mục 1.4](#1-4)).
2. Admin vào **Nhân sự**, bấm **Khóa** ở dòng của họ.

**Quên mật khẩu:** Admin vào **Nhân sự**, bấm **Đặt lại mật khẩu**, rồi **Tạo liên kết đặt lại** và gửi cho đúng người đó. Admin không cần biết mật khẩu của ai.

**Cần nhớ:** đổi ô vai trò ở Nhân sự là đổi những gì người đó thấy và làm được. Sửa quyền của một vai thì **mọi người có vai đó** bị ảnh hưởng. Đừng bấm thử.

<a id="1-4"></a>

### 1.4. Thêm shop và thương hiệu

**Ai làm:** Admin, Quản kho. PIC chỉ xem được.

**PIC của shop quyết định ai thấy hàng.** Shop do Lucky phụ trách thì Lucky và các PIC phụ của Lucky thấy mọi sản phẩm của shop đó.

**Thêm thương hiệu:** vào **Thương hiệu**, gõ tên vào ô tìm để chắc là chưa có, rồi bấm **Thêm thương hiệu**, gõ **Tên** và lưu. Viết hoa hay thường đều tính là trùng.

**Thêm shop:**

![Hộp Thêm shop](anh/shop-2-them.png)

1. Vào **Shop**, bấm **Thêm shop**.
2. Gõ **Tên** shop (1) và **Id shop Shopee** (2): dãy số trong link shopee.vn/shop/….
3. Chọn **Ngành hàng** (3) và **Người phụ trách** (4).
4. Bấm **Thêm shop** (5).

**Đổi PIC cho nhiều shop một lúc:** đánh dấu các shop, bấm **Gán PIC**, chọn người mới. **Ví dụ:** Min nghỉ, Mit nhận thay 3 shop. Lọc PIC là Min, đánh dấu 3 shop, bấm Gán PIC, chọn Mit. Đổi xong, Min không còn thấy hàng của 3 shop đó, Mit sẽ thấy.

**Cần nhớ:**

- Hai shop không được trùng Id Shopee.
- Xóa shop là mất hẳn. Thương hiệu còn sản phẩm thì không xóa được.

<a id="1-5"></a>

### 1.5. Đưa sản phẩm vào

Có 2 cách. Cả hai chỉ tạo **tên mẫu hàng**, chưa có món nào trong kho.

| | Nhập bằng file | Tạo tay |
|---|---|---|
| Dùng khi | Nhiều sản phẩm, ví dụ cả deal list | Vài mẫu mới lẻ tẻ |
| Ai làm | Admin | Quản kho, Admin |
| Màn hình | Nhập dữ liệu | Sản phẩm › Tạo sản phẩm |

**Cách 1: Nhập bằng file**

![Màn hình Nhập dữ liệu](anh/nhap-du-lieu-1.png)

Màn hình có 4 tab, **nhập đúng thứ tự** vì file sau tìm người phụ trách và thương hiệu theo tên ở file trước:

| Tab | Nhập gì | Cột bắt buộc |
|---|---|---|
| 1. Người dùng (1) | Tài khoản nhân viên | email, role |
| 2. Vị trí (2) | Kho, tòa, tầng | name |
| 3. Thương hiệu (3) | Danh sách shop Shopee | Tên shop, PIC |
| 4. Sản phẩm (4) | Mẫu hàng | brand, name, shop |

1. Bấm tab cần nhập, bấm **Tải file mẫu** (5).
2. Mở bằng Excel, điền vào, lưu dạng **CSV**. Không đổi tên cột.
3. Bấm **Chọn file** (6), rồi **Kiểm tra file** (7). Bước này chỉ xem trước, chưa ghi gì.
4. Đọc kết quả. Có dòng lỗi thì sửa trong Excel và kiểm tra lại.
5. Hết lỗi thì xác nhận để nhập.

**Chỉ một dòng lỗi là cả file không vào.** Ví dụ file 100 sản phẩm có 1 dòng thiếu thương hiệu thì không dòng nào được nhập.

Tab Sản phẩm có thêm các ô đánh dấu:

![Các ô đánh dấu ở tab Sản phẩm](anh/nhap-du-lieu-2-san-pham.png)

| Ô đánh dấu | Bật khi |
|---|---|
| Nhập cả dòng không có thương hiệu | File còn thiếu thương hiệu |
| Cập nhật sản phẩm trùng cả Item ID lẫn mã canonical | Muốn sửa sản phẩm cũ. Chỉ ghi đè các ô có dữ liệu. Không bật mà gặp dòng trùng thì web báo lỗi |
| Tạo thương hiệu chưa có trong danh mục | File có thương hiệu mới |
| Tạo shop chưa có trong danh sách | File có shop mới. Nhớ gán PIC sau |

**Cách 2: Tạo tay từng sản phẩm**

Trước khi tạo, vào **Sản phẩm** gõ tên để chắc là mẫu này chưa có.

![Form Tạo sản phẩm](anh/tao-san-pham-1.png)

1. Thêm ảnh: **Chụp ảnh** (3), **Tải lên** (4) hoặc dán **Link ảnh** (5). Có thể quét **Mã vạch** (1) để hệ thống tự tìm thông tin.
2. Gõ **Tên sản phẩm** (6). Nếu hiện gợi ý trùng thì mẫu này đã có, **không tạo nữa**.
3. Chọn **Thương hiệu** (8), **Đơn vị tính** (9), **Ngành hàng** và **Shop** (11).
4. Các ô khác không bắt buộc: Mã canonical (7), giá (12, 13), link và Item ID Shopee (14, 15).
5. Bấm **Tạo sản phẩm mới** (16).

**Cần nhớ:**

- **Chọn shop nào thì PIC của shop đó phụ trách sản phẩm.** Chọn sai shop thì PIC đúng không thấy hàng.
- Không thấy thương hiệu, shop để chọn thì quay lại [mục 1.4](#1-4). Không thấy ngành hay đơn vị tính thì nhờ Admin thêm ([mục 1.2](#1-2)).

<a id="1-6"></a>

### 1.6. Thêm người mượn

**Ai làm:** Quản kho, Admin. Đây là danh sách KOC, KOL, host được mượn hàng. Phải có trong danh sách thì mới chọn được khi cho mượn.

![Hộp Thêm người mượn](anh/nguoi-muon-2-them.png)

1. Vào **Người mượn**, tìm số điện thoại trước để chắc là chưa có.
2. Bấm **Thêm người mượn**.
3. Gõ **Tên** (1), chọn **Loại** (2): Host, KOC, KOL, Social hoặc Studio.
4. Gõ **Số điện thoại** (3). Tin nhắc hạn trả gửi đến số này, nên phải đúng.
5. Bấm **Thêm người mượn** (4).

**Không cho một người mượn nữa:** bấm **Sửa**, tắt **Đang hoạt động**. Đừng xóa, vì người đã có phiếu mượn thì không xóa được.

<a id="1-7"></a>

### 1.7. Chỉnh cấu hình

**Ai làm:** Admin. **Đổi ở đây là đổi cho tất cả mọi người**, nên hỏi người quản lý trước. Mỗi phần có nút **Lưu** riêng.

![Màn hình Cấu hình](anh/cau-hinh-1.png)

| Phần | Đang đặt | Nghĩa |
|---|---|---|
| Mượn qua link (2) | 5 mẫu, 30 ngày | Một người tự xin mượn qua link được giữ tối đa 5 mẫu, 30 ngày |
| Cận date (3) | 90 ngày | Còn dưới 90 ngày là báo sắp hết hạn |
| Tồn kho cần xử lý, màu cam (3) | 90 ngày | Nằm trên kệ từ 90 ngày |
| Cần thanh lý, màu đỏ (3) | 270 ngày | Nằm trên kệ từ 270 ngày |

**Ví dụ:** đổi Cận date từ 90 thành 60 thì món còn 75 ngày sẽ không bị báo nữa.

Các mốc này dùng cho khung Cần chú ý và thông báo 8 giờ sáng, xem [Phần 5](#phan-5).

**Đặt xe vận chuyển:** chưa dùng được, trang báo máy chủ chưa cài khóa. Trong lúc chờ, đặt xe trên app của hãng rồi nhập mã vận đơn vào phiếu.

<a id="1-8"></a>

### 1.8. Hay gặp ở phần thiết lập

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| PIC phụ đăng nhập mà không thấy hàng nào | Chưa thuộc nhóm của PIC chính nào | PIC chính thêm ở **Nhân viên** ([1.3](#1-3)) |
| PIC chính không thấy hàng của một shop | Shop chưa gán PIC hoặc gán người khác | Sửa PIC của shop ([1.4](#1-4)) |
| Người mới không vào được | Liên kết mời đã hết hạn | Mời lại ([1.3](#1-3)) |
| File nhập không vào dòng nào | Còn ít nhất 1 dòng lỗi | Sửa dòng lỗi, kiểm tra lại ([1.5](#1-5)) |
| Sản phẩm vào nhưng trống ngành hoặc đơn vị tính | Tên trong file không có trong danh mục | Thêm vào danh mục ([1.2](#1-2)) rồi sửa sản phẩm |
| Tạo sản phẩm bấm lưu không được | Thiếu ô có dấu * | Điền đủ Tên, Thương hiệu, Đơn vị tính, Ngành hàng, Shop |
| Mang hàng ra studio không thấy tên studio | Chưa tạo studio | Admin thêm ([1.1](#1-1)) |
| Đổi số ở Cấu hình mà không có tác dụng | Chưa bấm Lưu của phần đó | Bấm Lưu từng phần ([1.7](#1-7)) |

[↑ Về mục lục](#muc-luc)

---

<a id="phan-2"></a>

## 2. Nhập kho

Phần này làm **mỗi khi nhận hàng** từ brand. Nhập xong, mỗi món hàng thật thành một **đơn vị** trong kho.

> **Sản phẩm** là mẫu hàng, **đơn vị** là một món thật. Ví dụ: nhận 3 cây son giống nhau là 1 sản phẩm, 3 đơn vị.

<a id="2-0"></a>

### 2.0. Chọn cách nhập

Vào menu **Đơn vị**, bấm **Gắn thẻ** (1) ở góc trên bên phải.

![Trang Đơn vị](anh/don-vi-1.png)

Hệ thống cho chọn 1 trong 3 cách:

| | Thẻ riêng | Thẻ chung | Không thẻ |
|---|---|---|---|
| Nghĩa là | 1 món = 1 thẻ | 1 nhóm nhiều món = 1 thẻ | Không dán thẻ |
| Dùng khi | Cần theo dõi từng món, ví dụ giày, máy sấy | Nhiều món nhỏ cùng sản phẩm để chung hộp, ví dụ hộp 10 cây son | Hàng event, hàng trả brand, hàng lẻ |
| Cần máy quét | Có | Có | Không |
| Nhãn ở trang Đơn vị | **EPC** | **NHÓM** | **MÃ TẠO** |
| Khi xuất | Quét thẻ của món | Quét thẻ nhóm rồi chọn lấy mấy món | Tìm và chọn tay |

**Ví dụ:** nhận 10 cây son cùng một sản phẩm, 7 hồng và 3 đỏ.

- **Thẻ riêng:** dán 10 thẻ, mỗi cây một thẻ.
- **Thẻ chung:** bỏ cả 10 cây vào hộp, dán 1 thẻ lên hộp. Hệ thống vẫn đếm đủ 10 món.
- **Không thẻ:** nhập 2 lần, lần đầu 7 cây hồng, lần sau 3 cây đỏ.

Ở trang Đơn vị, bấm **Thẻ riêng** (3), **Thẻ chung** (4) hoặc **Không thẻ** (5) để chỉ xem loại đó. Một nhóm chỉ chiếm **một dòng** (7), cột Trạng thái ghi còn bao nhiêu món.

**Các bước chung:**

1. Nhận hàng, kiểm xem mẫu hàng **đã có trong hệ thống** chưa: vào **Sản phẩm**, gõ tên.
2. Chưa có thì nhờ Quản kho tạo trước ([mục 1.5](#1-5)). Không tạo sản phẩm mới ngay trong form nhập hàng.
3. Làm theo cách đã chọn: [Thẻ riêng](#2-1), [Thẻ chung](#2-2) hoặc [Không thẻ](#2-3).
4. Kiểm lại món vừa nhập ([mục 2.6](#2-6), nhóm thì xem [mục 2.7](#2-7)).

<a id="2-1"></a>

### 2.1. Thẻ riêng: mỗi món một thẻ

**Ai làm:** PIC phụ, PIC chính, Quản kho, Admin.

Làm theo 3 bước: **quét trên máy cầm tay → gửi lên web → điền thông tin trên web**.

**Bước 1. Quét trên máy cầm tay**

1. Dán thẻ lên từng món hàng.
2. Trên máy, mở app, bấm **☰**, chọn **Gắn thẻ**.
3. Bấm **Đọc thẻ** (1), hướng máy về phía hàng. Thẻ không đọc được thì bấm **bút chì** (2) để gõ mã.
4. Xem dòng **Thẻ RFID — đã đọc** (3): số thẻ phải đúng số món vừa dán. Dính thẻ của món khác thì bấm **×** (4) bỏ mã đó.

![Quét thẻ rồi gửi lên web, trên máy cầm tay](anh/app-0-quet-gui.png)

**Bước 2. Gửi lên web**

1. Bấm **Gửi** (5). Số trong ngoặc là số thẻ sẽ gửi, ví dụ Gửi (2).
2. Chờ app báo **"Đã gửi lên web: 2 thẻ chờ đăng ký"** (6).

Lúc này thẻ **mới nằm chờ trên web, chưa tính vào tồn kho**. Các ô khác trên máy không cần điền. Lỡ chọn sản phẩm, khu vực trên máy rồi thì web tự điền theo.

**Bước 3. Nhập trên web**

1. Vào **Đơn vị**, bấm **Gắn thẻ**, chọn **Thẻ riêng** (1). Thẻ vừa quét hiện sẵn ở đầu form.

![Form Gắn thẻ, cách Thẻ riêng](anh/don-vi-8-gan-the.png)

2. Xem mã thẻ (4) có đúng không. Sai thì bấm **Chọn lại thẻ** (5), hoặc bấm **×** cạnh mã để bỏ thẻ đó.
3. Chọn sản phẩm ở ô **Sản phẩm đã có trong hệ thống?** (6). Tên, thương hiệu, shop, giá, PIC tự điền.
4. Điền thông tin nhận hàng, tình trạng và hạn dùng. Các ô giống hệt [mục 2.4](#2-4).
5. Bấm **Thêm đơn vị** ở góc dưới bên phải.

**Làm đúng thì thấy:** món mới ở đầu danh sách Đơn vị, nhãn **EPC**, trạng thái **Trong kho**.

**Cần nhớ:**

- Quét nhiều thẻ một lần được, nhưng **các thẻ phải cùng một sản phẩm** và cùng thông tin. Ví dụ 3 cây son cùng màu, cùng hạn thì gắn chung một lần. Khác màu hoặc khác hạn thì gắn riêng từng lần.
- Mũi tên cạnh nút **Thêm đơn vị** có **Lưu nháp**: cất form để làm tiếp sau.

**Admin còn có trang Thẻ RFID.** Trang này hiện mọi thẻ máy quét đã gửi lên mà chưa ai gắn.

![Trang Thẻ RFID: thẻ đang chờ từ máy quét](anh/the-rfid-1.png)

- Bấm **Đăng ký** (7) để gắn thẻ đó vào sản phẩm, điền như trên.
- Bấm **Không đăng ký** (6) để bỏ qua thẻ. **Nút này chạy ngay, không hỏi lại.** Thẻ biến mất, muốn có lại phải quét lại.

<a id="2-2"></a>

### 2.2. Thẻ chung: một thẻ cho cả nhóm

**Ai làm:** PIC phụ, PIC chính, Quản kho, Admin.

Dùng khi nhiều món nhỏ **cùng một sản phẩm** để chung một hộp. Trong hộp có thể khác màu, khác size, khác hạn dùng.

Cũng 3 bước như thẻ riêng, khác ở chỗ **cả hộp chỉ quét 1 thẻ**.

**Bước 1. Quét trên máy cầm tay**

1. Bỏ hàng vào hộp, dán **1 thẻ** lên hộp.
2. Trên máy, mở **Gắn thẻ**, bấm **Đọc thẻ**, quét thẻ trên hộp.
3. Dòng **Thẻ RFID — đã đọc** phải ghi **1**. Nhiều hơn 1 là máy đọc dính thẻ khác, bấm **×** bỏ bớt.

**Bước 2. Gửi lên web**

Bấm **Gửi (1)**, chờ app báo "Đã gửi lên web: 1 thẻ chờ đăng ký". Màn hình giống ảnh ở [mục 2.1](#2-1), chỉ khác số thẻ.

**Trên máy không cần nhập số lượng hay màu.** Phần đó điền trên web ở bước 3.

**Bước 3. Nhập trên web**

1. Vào **Đơn vị**, bấm **Gắn thẻ**, chọn **Thẻ chung** (1).

![Đầu form Thẻ chung](anh/nhom-1a-gan-the.png)

2. Xem dòng **Đang gán thông tin cho 1 nhóm mới** (2) có đúng mã thẻ vừa dán không. Mỗi nhóm chỉ dùng **1 thẻ**.
3. Chọn **sản phẩm của nhóm** (3).
4. Kéo xuống **Sản phẩm con**. Mỗi loại trong hộp là một dòng:

![Phần Sản phẩm con](anh/nhom-1b-san-pham-con.png)

| Số | Ô | Bắt buộc | Ghi chú |
|---|---|---|---|
| 4 | **Tên phân loại** | Có | Màu, size, ví dụ Son hồng |
| 5 | **Số lượng** | Có | Số món của loại này trong hộp |
| 6 | **Tình trạng nhập hàng** | Không | Chọn sẵn Còn nguyên. Mục có hình bút chì thì phải viết ghi chú |
| 7 | **Hạn sử dụng** | Không | Hạn của riêng loại này. Đã chốt 30/12/2026 là không bắt buộc, web đang chờ sửa nên tạm thời vẫn phải điền |
| | **Ngày mở, PAO** | Không | Chỉ điền nếu hàng đã mở |

5. Còn loại khác thì bấm **Thêm dòng** (8). Các loại cùng hạn thì đánh dấu **Áp dụng cho tất cả: HSD** ở dòng đầu, khỏi gõ lại.
6. Xem dòng tổng (9). Ví dụ "Số lượng 10, Phân loại 2" phải khớp với số món trong hộp.
7. Chọn **Khu vực** (10), điền ngày nhận, mục đích như [mục 2.4](#2-4).
8. Bấm **Thêm đơn vị** ở góc dưới bên phải.

**Làm đúng thì thấy:** trang Đơn vị có thêm **một dòng** nhãn **NHÓM**, ghi "Trong kho 10". Tồn kho tăng **10**, không phải 1.

**Cùng màu nhưng khác hạn thì tách dòng.** Ví dụ hộp có 7 son hồng, 4 cây hạn 12/2027 và 3 cây hạn 06/2027:

| Dòng | Tên phân loại | Số lượng | Hạn sử dụng |
|---|---|---|---|
| 01 | Son hồng | 4 | 31/12/2027 |
| 02 | Son hồng | 3 | 30/06/2027 |
| 03 | Son đỏ | 3 | 31/12/2027 |

Sau này lấy son hồng ra, hệ thống tự lấy cây **hạn gần nhất trước**.

**Cần nhớ:**

- **Mỗi nhóm chỉ chứa 1 sản phẩm.** Hộp có son và kem dưỡng thì tách thành 2 hộp, 2 thẻ.
- Đang nhập Thẻ chung thì **đừng bấm sang Không thẻ**: quay lại thì các dòng đã nhập bị xoá, phải gõ lại.

<a id="2-3"></a>

### 2.3. Không thẻ: nhập hàng không dán thẻ

**Ai làm:** PIC phụ, PIC chính, Quản kho, Admin.

Không cần máy quét, làm hết trên web.

1. Vào **Đơn vị**, bấm **Gắn thẻ**, chọn **Không thẻ** (1).

![Form nhập, cách Không thẻ](anh/don-vi-9-khong-the.png)

2. Gõ **Số lượng** (2): số món **giống hệt nhau**.
3. Chọn sản phẩm ở ô **Sản phẩm đã có trong hệ thống?** (3).
4. Điền ngày nhận, **Khu vực** (4), tình trạng, hạn dùng như [mục 2.4](#2-4).
5. Bấm **Thêm đơn vị** ở góc dưới bên phải.

**Làm đúng thì thấy:** các món mới ở đầu danh sách, nhãn **MÃ TẠO**, trạng thái **Trong kho**.

**Ví dụ:** nhận 6 cây son, 4 cây màu Đỏ 03 còn nguyên, 2 cây màu Hồng 01 móp hộp.

| Lần nhập | Số lượng | Phân loại | Tình trạng | Tồn kho tăng |
|---|---|---|---|---|
| 1 | 4 | Đỏ 03 | Còn nguyên | 4 |
| 2 | 2 | Hồng 01 | Móp / xước vỏ hộp, ghi "móp góc hộp" | 2 |

Món khác phân loại, tình trạng hoặc hạn dùng thì nhập **lần riêng**.

**Mũi tên cạnh nút Thêm đơn vị** có thêm **Lưu nháp**: cất form để làm tiếp sau, chưa nhập món nào.

<a id="2-4"></a>

### 2.4. Các ô cần điền khi nhập

Thẻ riêng và Không thẻ dùng cùng các ô này. Ảnh dưới là cả form của cách **Không thẻ**, số trên ảnh khớp với bảng.

Thẻ chung cũng có các ô này, chỉ khác là phân loại, tình trạng và hạn dùng điền **theo từng dòng sản phẩm con** ([mục 2.2](#2-2)).

![Cả form nhập, cách Không thẻ](anh/don-vi-3-nhap-khong-the.png)

| Số | Ô | Bắt buộc | Ghi chú |
|---|---|---|---|
| 1 | **Số lượng** | Có | Chỉ có ở cách Không thẻ |
| 2 | **Sản phẩm** | Có | Chọn từ danh sách. Thông tin bên trái tự hiện |
| 3 | **Ảnh** | Không | Chụp, tải lên hoặc dán link. Tối đa 12 ảnh |
| 4 | **Phân loại** | Không | Size, màu, ví dụ 30ml, Đỏ 03 |
| 5 | **Ngày nhận** | Có | Điền sẵn giờ hiện tại. Nhận hôm khác thì sửa |
| 6 | **Mã vận đơn nhận** | Không | Mã của gói hàng brand gửi |
| 7 | **Khu vực** | Có | Chỗ cất hàng |
| 8 | **Mục đích sử dụng** | Không | Ví dụ Event, Mega đầu tháng, Trả brand. Chọn nhiều được |
| 9 | **Tình trạng nhận** | Không | Ví dụ Còn nguyên, Móp / xước vỏ hộp. Mục có hình bút chì thì phải viết ghi chú |
| 10 | **Hạn sử dụng** | Không | Đã chốt 30/12/2026 là không bắt buộc, web đang chờ sửa nên tạm thời vẫn phải điền |
| 11 | **Ngày mở bao bì** | Không | Chỉ điền nếu hàng đã mở |
| 12 | **Thời hạn sau mở (PAO)** | Không | Số ngày, tháng hoặc năm dùng được sau khi mở |
| 13 | **Thêm đơn vị** | | Lưu |

<a id="2-5"></a>

### 2.5. Hạn dùng được tính thế nào

Hàng có 2 loại hạn: hạn in trên bao bì, và hạn sau khi mở (ngày mở + PAO). **Hệ thống lấy hạn nào đến trước.**

**Ví dụ:** hộp kem hạn in là 31/12/2027. Đã mở ngày 01/12/2026, PAO 6 tháng.

| | Ngày |
|---|---|
| Hạn in trên bao bì | 31/12/2027 |
| Hạn sau mở: 01/12/2026 + 6 tháng | 01/06/2027 |
| **Hệ thống dùng** | **01/06/2027** |

Hạn này dùng để cảnh báo cận date, xem [Phần 5](#phan-5).

<a id="2-6"></a>

### 2.6. Kiểm lại và sửa món vừa nhập

**Xem một món:** vào **Đơn vị**, bấm vào tên món.

![Trang chi tiết một món](anh/don-vi-4-chi-tiet.png)

| Số | Phần | Xem gì |
|---|---|---|
| 1 | **Sửa thông tin** | Mở form sửa |
| 2 | Định danh | Mã, shop, thương hiệu, phân loại |
| 3 | Ngành hàng & bán | Ngành, link, giá |
| 4 | Phụ trách, lưu kho & tình trạng | PIC, khu vực, hạn dùng, tình trạng |
| 5 | Lịch sử thẻ | Món đã đi đâu, ai làm, lúc nào |
| 6 | Các thẻ cùng sản phẩm | Những món khác cùng mẫu |

**Nhập sai thông tin:** bấm **Sửa thông tin** (1). Sửa được ảnh, phân loại, ngày nhận, mã vận đơn, mục đích, khu vực, tình trạng, hạn dùng. Bấm **Lưu**. Tên, thương hiệu, shop là thông tin của sản phẩm, không sửa ở đây.

**Ngày mở bao bì đã lưu thì không xóa được**, chỉ đổi sang ngày khác. Nhập cẩn thận.

**Nhập nhầm món, hoặc thẻ hỏng:** dùng nút **Gỡ**.

1. Ở trang Đơn vị, đánh dấu ô vuông đầu dòng món đó.
2. Bấm **Gỡ**, đọc lại rồi bấm **Gỡ**.

Món rời khỏi kho, mã thẻ dùng lại được. Chỉ gỡ được món đang **Trong kho**.

| Chuyện xảy ra | Dùng nút |
|---|---|
| Gõ sai hạn, sai khu vực | **Sửa thông tin** |
| Quét nhầm thẻ, thẻ hỏng, nhập nhầm món | **Gỡ** |
| Tìm không ra món | **Báo thất lạc**, xem [Phần 4](#phan-4) |
| Hàng hỏng, hết hạn | **Tiêu hủy**, xem [Phần 4](#phan-4) |

**Admin xem lại các lượt quét:** menu **Lượt quét máy cầm tay**. Mỗi dòng cho biết ai quét, máy nào, đọc được bao nhiêu thẻ, bao nhiêu thẻ hệ thống nhận ra. Ví dụ "3 thẻ: 1 khớp, 2 không xác định" là có 2 thẻ chưa gắn với món nào.

<a id="2-7"></a>

### 2.7. Trang nhóm: xem, nhập thêm, sửa

**Xem một nhóm:** vào **Đơn vị**, bấm **Thẻ chung**, rồi bấm vào dòng của nhóm.

![Trang chi tiết một nhóm](anh/nhom-3-chi-tiet.png)

| Số | Phần | Xem gì |
|---|---|---|
| 1 | **Sửa thông tin** | Sửa phân loại, tình trạng, hạn dùng, khu vực |
| 2 | **⋯** | Báo thất lạc, tiêu hủy, xuất kho, gỡ thẻ ([mục 4.6](#4-6)) |
| 3 | Đang trong kho | Số món còn trong hộp |
| 4 | Đã ra ngoài kho | Số món đang ở studio, cho mượn, đang giao |
| 5 | HSD lấy trước | Hạn gần nhất trong nhóm |
| 6 | Sản phẩm con | Có mấy loại. Bảng bên dưới ghi từng loại còn mấy món |
| 7 | **Đợt nhập** | Mỗi lần nhập một dòng, xem được từng hạn dùng |

Kéo xuống dưới có **Lịch sử thẻ**, và các lượt mượn, xuất studio, vận chuyển của nhóm.

**Nhận thêm hàng cho nhóm cũ (nhập bổ sung):** không cần dán thẻ mới.

1. Quét lại **thẻ đang dán trên hộp**, bấm **Gửi**.
2. Trên web vào **Đơn vị**, bấm **Gắn thẻ**, chọn **Thẻ chung**. Đầu form ghi **Nhập bổ sung vào…** (1) và khoá sẵn sản phẩm.

![Form nhập bổ sung vào nhóm cũ](anh/nhom-2-bo-sung.png)

3. Chỉ nhập **số hàng mới nhận**, không gõ lại số cũ.
4. Chọn lại **Khu vực**. Hiện ô này chưa tự điền theo nhóm cũ (QUNLKHOBK-71, đã báo).
5. Bấm **Thêm đơn vị**.

**Ví dụ:** hộp đang có 10 cây, nhận thêm 4 cây hồng. Nhập một dòng Son hồng, số lượng **4**. Nhóm thành 14 món.

**Sửa nhóm:** bấm **Sửa thông tin** (1). Chỉ sửa được các món **đang trong kho**. **Số lượng không sửa ở đây**, nó chỉ đổi khi nhập, xuất, báo thất lạc hoặc tiêu hủy.

<a id="2-8"></a>

### 2.8. Hay gặp khi nhập kho

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Không thấy sản phẩm cần chọn | Mẫu chưa có, hoặc thuộc shop của PIC khác | Nhờ Quản kho tạo hoặc kiểm PIC của shop ([1.4](#1-4), [1.5](#1-5)) |
| Bấm Thêm đơn vị mà không lưu | Thiếu ô có dấu * | Điền Sản phẩm, Ngày nhận, Khu vực, Hạn sử dụng |
| Không lưu được dù đã điền đủ | Chọn tình trạng có bút chì mà chưa ghi chú | Viết ghi chú tình trạng |
| Bấm Gắn thẻ mà không có thẻ nào | Máy chưa gửi, hoặc máy mất mạng | Trên máy bấm **Gửi** lại, kiểm mạng |
| Quét nhiều thẻ nhưng các món khác màu | Cách Thẻ riêng mỗi lần chỉ một loại thông tin | Bỏ bớt thẻ (bấm ×), gắn thành nhiều lần |
| Chọn Thẻ chung mà không lưu được | Thiếu tên phân loại, số lượng hoặc hạn dùng ở một dòng | Kéo lên xem dòng nào còn trống, điền đủ hoặc bấm × xoá dòng thừa |
| Form ghi "Nhập bổ sung vào…" dù muốn tạo nhóm mới | Thẻ này đã dán cho một nhóm rồi | Lấy thẻ khác, quét lại |
| Đang nhập Thẻ chung thì mất hết các dòng | Đã bấm sang Không thẻ | Nhập lại. Web chạy như vậy, đừng đổi kiểu thẻ khi đang nhập |
| Ảnh chụp trên máy không có trong nhóm sau khi lưu | Lỗi đã báo (QUNLKHOBK-86) | Mở trang nhóm xem lại, tạm giữ ảnh trên máy |
| Không tìm thấy nút Nhập hàng không thẻ | Nút này đã bỏ | Bấm **Gắn thẻ**, chọn **Không thẻ** |
| Món đã nhập không thẻ, giờ muốn dán thẻ | Hệ thống chưa có cách chuyển | Đang chờ đội phát triển chốt |

[↑ Về mục lục](#muc-luc)

<a id="phan-3"></a>

## 3. Xuất và nhập lại

Phần này làm **mỗi khi hàng rời kệ**. Có 4 cách. Cách đầu tiên cần nhớ: hàng có **quay về kho** không.

<a id="3-0"></a>

### 3.0. Chọn cách xuất

| Cách | Dùng khi | Menu | Hàng có về không | Tồn kho giảm lúc nào |
|---|---|---|---|---|
| **Xuất studio** | Đi live | Xuất studio | Có | Ngay khi bấm Mang ra |
| **Cho mượn** | KOC, KOL, host, team social mượn | Khoản mượn | Có | Khi bàn giao, không phải khi duyệt |
| **Vận chuyển** | Gửi qua người giao: trả brand, tặng, thanh lý | Vận chuyển | Không | Khi giao cho bên vận chuyển |
| **Xuất kho** | Hàng đi luôn, không cần giao: tặng tại chỗ, thanh lý | Đơn vị › Xuất › Xuất kho | Không | Ngay khi bấm Xuất |

Cả 4 cách cũng mở được từ trang **Đơn vị**: đánh dấu món, bấm **Xuất**, chọn cách. Riêng món trong **nhóm** thì không đánh dấu ở đây được, xem [mục 3.5](#3-5).

![Menu Xuất ở trang Đơn vị](anh/don-vi-2-xuat.png)

**Ví dụ:** kho có 10 cây son.

| Việc | Còn trong kho |
|---|---|
| Mang 2 cây đi live | 8 |
| Duyệt cho KOC mượn 1 cây (chưa giao) | 8 |
| Bàn giao cây đó cho KOC | 7 |
| 2 cây live mang về | 9 |
| Tạo phiếu trả brand 1 cây, đang chuẩn bị | 9 |
| Giao phiếu đó cho bên vận chuyển | 8 |

<a id="3-1"></a>

### 3.1. Xuất studio: mang hàng đi live

**Ai làm:** cả 4 vai.

**Mang ra:**

1. Vào **Xuất studio**, bấm **Mang ra studio**.

![Form Mang ra studio](anh/xuat-studio-2-mang-ra.png)

2. Chọn **Vị trí studio** (1), ví dụ Stu 3.
3. Bấm vào ô **EPC** (2) rồi quét thẻ từng món. Món không thẻ thì chọn ở ô **Hoặc chọn theo sản phẩm** (4). Hộp dán thẻ chung thì xem [mục 3.5](#3-5).
4. Xem lại danh sách (5). Thêm nhầm thì bấm **×**.
5. Đặt **Hạn mang về** (6) và **Ghi chú** (7) nếu cần, ví dụ "Live tối".
6. Bấm **Mang ra** (8). Số trên nút phải đúng số món bạn cầm.

**Làm đúng thì thấy:** món nằm ở tab **Đang ở studio**, tồn kho giảm.

**Đổi sang studio khác:** ở tab Đang ở studio, bấm **bút chì** cuối dòng, chọn studio mới, bấm **Lưu**. Không cần mang về rồi mang ra lại. Tồn kho không đổi.

**Mang về:**

1. Ở tab **Đang ở studio**, đánh dấu các món mang về.
2. Bấm **Mang về**.
3. Chọn **Tình trạng sử dụng** và ghi đã dùng bao nhiêu nếu cần, ví dụ "còn nửa cây".
4. Bấm **Mang về**.

![Hộp Mang về](anh/xuat-studio-4-mang-ve.png)

**Làm đúng thì thấy:** món sang tab **Đã mang về**, tồn kho tăng lại.

**Các tab:** Đang ở studio, **Quá hạn** (qua hạn mang về mà chưa về), Đã mang về, Thất lạc.

<a id="3-2"></a>

### 3.2. Cho mượn

**Ai làm:** cả 4 vai. Vai nào cũng duyệt được.

**Một lượt mượn đi qua 4 bước:**

| Bước | Làm gì | Trạng thái | Trong kho |
|---|---|---|---|
| 1 | Tạo yêu cầu | Chờ duyệt | Chưa đổi |
| 2 | Duyệt | Đã duyệt | Chưa đổi, hệ thống giữ chỗ món đó |
| 3 | Bàn giao | Đang mượn | Giảm |
| 4 | Ghi nhận trả | Đã trả | Tăng lại |

**Có 3 chỗ tạo yêu cầu:**

| Chỗ tạo | Ai tạo | Ghi chú |
|---|---|---|
| **Khoản mượn › Tạo yêu cầu mượn** | Cả 4 vai | Cách hay dùng nhất |
| **Yêu cầu mượn** | Chỉ Admin | Xin nhiều món một lần cho một người. Xem lại ở **Yêu cầu của tôi** |
| **Link mượn riêng** | Người mượn tự gửi, không cần tài khoản | Hiện chưa dùng được: trang link báo không có sản phẩm nào cho mượn |

Người mượn phải có tên trong danh sách trước, xem [mục 1.6](#1-6).

**Bước 1. Tạo yêu cầu**

1. Vào **Khoản mượn**, bấm **Tạo yêu cầu mượn**.

![Form tạo yêu cầu mượn](anh/khoan-muon-2-tao.png)

2. Chọn **Người mượn** (1), ghi **Mục đích** (2), xem lại **Hạn trả** (3). Hệ thống điền sẵn 3 ngày sau.
3. Quét thẻ (4) hoặc chọn theo sản phẩm (5). Tối đa 200 món.
4. Bấm **Gửi yêu cầu** (7).

**Bước 2. Duyệt**

1. Vào tab **Chờ duyệt**, đánh dấu phiếu.
2. Bấm **Duyệt**. Không cho mượn thì bấm **Từ chối** và ghi lý do, người mượn đọc được lý do này. Người mượn đổi ý thì bấm **Huỷ**.

**Bước 3. Bàn giao** (khi người mượn tới lấy)

1. Ở tab **Đã duyệt**, bấm **Bàn giao** cuối dòng.

![Hộp Bàn giao](anh/khoan-muon-6-ban-giao.png)

2. **Chọn đơn vị** (1) hoặc quét thẻ (2): đúng món bạn đang cầm. **Dù đã quét lúc tạo yêu cầu, vẫn phải chọn lại ở đây.**
3. Chụp ảnh món lúc giao (3) để sau so khi trả.
4. Cho người mượn ký: quét **mã QR** (5) hoặc gửi link qua Zalo. Mã dùng được 15 phút, hết giờ bấm **Tạo mã mới**.
5. Bấm **Bàn giao đơn vị** (7).

**Bước 4. Nhận trả**

1. Ở tab **Đang mượn** hoặc **Quá hạn**, đánh dấu phiếu, bấm **Ghi nhận trả**.
2. Chọn tình trạng, ghi đã dùng bao nhiêu. Hàng hỏng thì chụp ảnh.
3. Bấm **Ghi nhận trả**.

**Làm đúng thì thấy:** phiếu sang tab **Đã trả**, tồn kho tăng lại.

<a id="3-3"></a>

### 3.3. Vận chuyển: gửi hàng qua người giao

**Ai làm:** cả 4 vai. **Trả brand thì PIC chính quyết định trả món nào.**

**Một phiếu đi qua 4 bước:**

| Bước | Trạng thái | Hàng ở đâu | Món ghi là |
|---|---|---|---|
| 1 | Đang chuẩn bị | Vẫn trong kho, đang đóng gói | Chờ xuất kho, vẫn tính tồn |
| 2 | Đã gửi | Đã đưa cho bên vận chuyển | Hết tính tồn |
| 3 | Đang giao | Trên đường | |
| 4 | Đã giao | Người nhận đã có hàng | Đã rời kho |

**Tạo phiếu:**

1. Vào **Vận chuyển**, bấm **Tạo phiếu vận chuyển**.
2. Quét thẻ từng món, hoặc **Chọn theo sản phẩm**. Bấm **Tạo phiếu vận chuyển**.

![Trang quét hàng vào phiếu](anh/van-chuyen-2-quet.png)

3. Điền hộp hiện ra:

| Ô | Bắt buộc | Ghi chú |
|---|---|---|
| **Lý do** | Có | Hệ thống chọn sẵn, nhớ xem lại: Trả brand, Tặng / tiêu hao, Thanh lý, Chuyển kho… |
| **Người gửi** | Không | Bấm **Dùng tài khoản của tôi** để điền nhanh |
| **Tên người nhận** | Có | Thêm số điện thoại, địa chỉ |
| **Kiện hàng** | Không | Khối lượng, giá trị, kích thước |
| **Đơn vị vận chuyển, Dịch vụ, Phí** | Không | GHN, GHTK, Viettel Post, J&T, Grab, Ahamove, Lalamove, Tài xế riêng |
| **Mã vận đơn, Link theo dõi** | Không | Link Ahamove, Lalamove tự cập nhật trạng thái |

4. Bấm **Tạo phiếu**. Phiếu ở trạng thái **Đang chuẩn bị**.

**Giao hàng:**

1. Mở phiếu, **chụp ảnh gói hàng**. Phải có ít nhất 1 ảnh hoặc video thì mới bấm được bước sau.
2. Bấm **Giao cho vận chuyển** khi đưa hàng cho người giao.
3. Bấm **Đang giao**, rồi **Đã giao** khi người nhận có hàng.

![Trang chi tiết phiếu vận chuyển](anh/van-chuyen-4-chi-tiet.png)

**Giao rồi thì không huỷ được.** Đếm lại số món trước khi bấm Giao cho vận chuyển. Còn **Đang chuẩn bị** thì bấm **Huỷ phiếu**, món về lại Trong kho.

**Món đang ở studio mà cần trả brand:** quét thẳng vào phiếu, không cần mang về kho trước. Huỷ phiếu thì món vẫn ở studio cũ.

<a id="3-4"></a>

### 3.4. Xuất kho: hàng đi luôn, không giao

Dùng khi hàng rời kho ngay tại chỗ, không cần người giao. Ví dụ tặng khách tới văn phòng, thanh lý.

1. Vào **Đơn vị**, đánh dấu các món.
2. Bấm **Xuất**, chọn **Xuất kho**.

![Form Xuất kho](anh/don-vi-5-xuat-kho.png)

3. Chọn **Lý do** (1): Trả brand, Tặng / tiêu hao, Thanh lý, hoặc Từ thiện.
4. Viết **Ghi chú** (2). Có lý do bắt buộc phải ghi.
5. Đọc lại danh sách, bấm **Xuất** (3).

**Làm đúng thì thấy:** món thành **Đã rời kho · Thanh lý**, tồn kho giảm.

**Xuất nhầm thì sửa thế nào:** ở trang Đơn vị, đánh dấu món đó, bấm **Hoàn về kho**. Món về lại Trong kho, tồn kho tăng lại. Món đi live hay cho mượn thì đừng chọn cách Xuất kho.

<a id="3-5"></a>

### 3.5. Lấy món từ nhóm (thẻ chung)

Thẻ dán trên hộp **ở lại kho**, chỉ mang món đi. Cách chọn giống nhau ở **Xuất studio**, **Khoản mượn** và **Vận chuyển**.

1. Mở form như bình thường ([3.1](#3-1), [3.2](#3-2), [3.3](#3-3)).
2. Quét **thẻ trên hộp** vào ô EPC (2). Hệ thống hiện danh sách các loại trong hộp.

![Chọn món từ nhóm khi mang ra studio](anh/nhom-4-lay-mon.png)

3. Ở cột **Lấy ra**, bấm **+** (3) cho đúng số món bạn cầm. Không lấy được quá số ở cột **Còn**.
4. Điền các ô còn lại, bấm nút gửi (4). Số trên nút phải đúng số món bạn cầm.

**Ví dụ:** hộp còn 11 hồng, 2 đỏ. Lấy 2 hồng đi live:

| | Hồng | Đỏ | Tồn kho của nhóm |
|---|---|---|---|
| Trước khi lấy | 11 | 2 | 13 |
| Mang 2 hồng ra Stu 3 | 9 | 2 | 11 |
| Mang về cả 2 | 11 | 2 | 13 |

**Hệ thống tự chọn món hạn gần nhất trước.** Nhớ lấy đúng cây hạn gần nhất trong hộp để số trên web khớp với hàng thật.

**Sau khi lấy ra, mỗi món thành một dòng riêng** ở trang Xuất studio và Khoản mượn, với mã do hệ thống tạo. Mang 2 cây thì thấy 2 dòng.

**Khi món về:**

- **Từ studio:** vào **Xuất studio**, tab **Đang ở studio**, đánh dấu đủ số dòng, bấm **Mang về**, chọn tình trạng ([3.1](#3-1)). Cây còn nguyên và cây đã dùng thì mang về thành 2 lượt để ghi đúng tình trạng.
- **Từ người mượn:** ghi nhận trả như thường ([3.2](#3-2)).
- **Cất món lại đúng hộp cũ.** Món tự cộng lại vào nhóm, không cần gắn thẻ lại.

**Cho mượn từ nhóm:** mỗi yêu cầu chỉ chọn món từ **1 nhóm**. Cần món ở 2 hộp thì tạo 2 yêu cầu. Gửi yêu cầu thì kho chưa trừ, đến lúc bàn giao mới trừ.

**Xuất kho từ nhóm** (tặng tại chỗ, thanh lý): mở trang nhóm, bấm **⋯**, chọn **Xuất kho**. Đang ở sẵn form Xuất kho ([3.4](#3-4)) thì quét thẻ hộp vào ô **Thẻ của nhóm**, chọn số lượng, bấm **Thêm các món đã chọn**. Xuất nhầm thì bấm **⋯**, chọn **Hoàn về kho**.

<a id="3-6"></a>

### 3.6. Hay gặp khi xuất

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Hiện "Thẻ không xác định" | Mã gõ sai, hoặc thẻ chưa gắn sản phẩm | Bấm × bỏ mã, quét lại. Vẫn bị thì gắn thẻ trước ([2.1](#2-1)) |
| Nút Mang ra, Gửi yêu cầu bị mờ | Còn thiếu thông tin | Đọc dòng "Còn thiếu: …" cạnh nút |
| Không bấm được Bàn giao | Phiếu chưa duyệt | Duyệt trước |
| Quét thẻ nhóm mà form báo "Phiếu đang chọn món trong nhóm" | Yêu cầu mượn chỉ nhận 1 nhóm | Gửi yêu cầu này trước, rồi tạo yêu cầu khác. Hoặc bấm × bỏ nhóm đang chọn |
| Nút Mang ra ghi "0 món" dù đã quét thẻ nhóm | Chưa chọn số lượng | Bấm + ở cột Lấy ra |
| Hiện "Đang giữ cho phiếu mượn của …" | Món đã duyệt cho người khác mượn | Lấy món khác, hoặc huỷ phiếu mượn đó trước |
| Người mượn quét QR không mở được | Mã quá 15 phút | Bấm **Tạo mã mới** |
| Nút Giao cho vận chuyển bị mờ | Chưa có ảnh đóng gói | Thêm ít nhất 1 ảnh hoặc video |
| Món ghi "Chờ xuất kho" mãi | Món nằm trong phiếu chưa giao | Giao tiếp, hoặc huỷ phiếu |
| Đặt hạn mang về mà vẫn ghi "Không hạn" | Gõ ngày đã qua, hệ thống bỏ qua không báo | Chọn ngày từ hôm nay trở đi |

[↑ Về mục lục](#muc-luc)

---

<a id="phan-4"></a>

## 4. Xử lý món có vấn đề

Phần này làm khi món **bị mất, hỏng, hết hạn**, hoặc **bấm nhầm**.

<a id="4-0"></a>

### 4.0. Chọn đúng nút

| Chuyện xảy ra | Bấm nút | Làm ở đâu | Có lấy lại được không |
|---|---|---|---|
| Tìm không ra món | **Báo thất lạc** | Đơn vị, Xuất studio, Tra cứu | Có, bấm Báo đã tìm thấy |
| Tìm lại được món đã báo mất | **Báo đã tìm thấy** | Đơn vị, Tra cứu | |
| Hàng hết hạn, vỡ, hỏng | **Tiêu hủy** | Đơn vị, Tra cứu | **Không** |
| Nhập nhầm, thẻ hỏng | **Gỡ** | Đơn vị, Tra cứu | Mã thẻ dùng lại được |
| Món ở studio đã về mà chưa ghi | **Trả về kho** | Đơn vị, Tra cứu | |
| Xuất kho nhầm | **Hoàn về kho** | Đơn vị, trang nhóm | |
| Phiếu vận chuyển giao không được, hàng quay về | Trạng thái **Hoàn về** của phiếu | Vận chuyển | |

Mọi nút ở trang **Đơn vị** chỉ sáng khi bạn đã **đánh dấu ô vuông** đầu dòng. Số cạnh nút là số món làm được việc đó. Dòng **NHÓM** không có ô vuông, làm theo [mục 4.6](#4-6).

<a id="4-1"></a>

### 4.1. Báo thất lạc

**Ai làm:** cả 4 vai.

1. Vào **Đơn vị**, đánh dấu món, bấm **Báo thất lạc**.
2. Đọc lại rồi bấm **Xác nhận**.

![Hộp Báo thất lạc](anh/don-vi-7-that-lac.png)

**Làm đúng thì thấy:** trạng thái thành **Thất lạc**, món không còn tính vào tồn kho.

Món mất **ở studio** thì báo ngay ở trang **Xuất studio**: đánh dấu món, bấm **Báo thất lạc**, rồi **Xác nhận thất lạc**. Món này vốn đã ra khỏi kho, nên ở Tồn kho cột Thay đổi ghi 0.

<a id="4-2"></a>

### 4.2. Báo đã tìm thấy

1. Vào **Đơn vị**, ở ô lọc trạng thái chọn **Thất lạc**.
2. Đánh dấu món, bấm **Báo đã tìm thấy**, rồi **Xác nhận**.

**Làm đúng thì thấy:** món về **Trong kho**, tồn kho tăng 1. Món mất ở studio cũng về **kho**, không về studio.

<a id="4-3"></a>

### 4.3. Tiêu hủy

Dùng cho hàng hết hạn, vỡ, hỏng không dùng được nữa. Cả 4 vai làm được, không cần ai duyệt.

1. Vào **Đơn vị**, đánh dấu món, bấm **Tiêu hủy**.
2. Viết lý do nếu muốn, ví dụ "hết hạn 12/2026". **Không bắt buộc** (chốt 21/12/2026).
3. Bấm **Xác nhận**.

![Hộp Tiêu hủy](anh/don-vi-6-tieu-huy.png)

**Tiêu hủy không hoàn tác được.** Kiểm lại mã món trước khi bấm. Món đang ở studio hay đang cho mượn thì không tiêu hủy được, phải mang về trước.

**Ví dụ:** khung Cần chú ý báo 3 cây son đã quá hạn. Tìm 3 cây đó trong **Đơn vị** (lọc **Hết hạn trong vòng** 0 ngày), đánh dấu cả 3, bấm Tiêu hủy. Tồn kho giảm 3.

<a id="4-4"></a>

### 4.4. Gỡ món nhập nhầm

Dùng khi quét nhầm thẻ hoặc thẻ hỏng. Chỉ gỡ được món đang **Trong kho**.

1. Vào **Đơn vị**, đánh dấu món, bấm **Gỡ**.
2. Đọc lại rồi bấm **Gỡ**.

Món rời khỏi kho, mã thẻ dùng lại được cho món khác. Khác với Tiêu hủy: Gỡ là "coi như chưa từng nhập", Tiêu hủy là "có nhập, rồi bỏ đi".

<a id="4-5"></a>

### 4.5. Trả về kho, hoàn về

**Trả về kho:** món đang ở studio đã mang về mà người làm quên bấm Mang về. Vào **Đơn vị**, đánh dấu món, bấm **Trả về kho**. Kết quả giống nút Mang về ở trang Xuất studio ([3.1](#3-1)).

**Hoàn về kho:** món đã bấm **Xuất kho** nhầm. Đánh dấu món, bấm **Hoàn về kho**.

**Hàng vận chuyển quay về:** phiếu vận chuyển có tab **Thất bại** (giao không được), **Hoàn về** (hàng quay lại kho), **Thất lạc** (mất trên đường). Mở phiếu để xem trạng thái và lịch sử.

<a id="4-6"></a>

### 4.6. Món trong nhóm bị mất, hỏng

1. Vào **Đơn vị**, bấm **Thẻ chung**, bấm vào nhóm để **mở trang nhóm**.
2. Bấm **⋯** ở góc trên bên phải, chọn việc cần làm.
3. Gõ **số lượng** ở đúng loại bị mất, hỏng. Các loại khác để 0.

![Hộp Tiêu hủy của một nhóm](anh/nhom-5-tieu-huy.png)

4. Bấm **Xác nhận**.

**Ví dụ:** hộp còn 13 cây, 1 cây đỏ bị gãy. Chọn **Tiêu hủy**, gõ **1** ở dòng Son đỏ. Nhóm còn 12 món, thẻ vẫn dùng tiếp.

| Việc trong ⋯ | Cần ghi | Ghi chú |
|---|---|---|
| **Báo thất lạc** | Lý do, bắt buộc | Tìm lại được thì bấm **Báo đã tìm thấy** |
| **Tiêu hủy** | Ghi chú, không bắt buộc | Không lấy lại được |
| **Xuất kho** | Lý do, bắt buộc | Nhầm thì bấm **Hoàn về kho** |
| **Gỡ thẻ** | | Chỉ gỡ được khi nhóm **không còn món nào** |

**Cẩn thận 2 chỗ:**

- **Luôn mở trang nhóm rồi mới bấm ⋯.** Nút ⋯ ở cuối dòng trong danh sách Đơn vị chỉ làm với **1 món do hệ thống tự chọn**, bạn không chọn được loại nào.
- **Gỡ thẻ chạy ngay, không hỏi lại.** Nhóm còn món thì hệ thống chặn. Nhóm đã hết món thì thẻ được gỡ luôn.

<a id="4-7"></a>

### 4.7. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Đầu dòng không có ô vuông | Dòng đó là **NHÓM** | Mở trang nhóm, dùng nút ⋯ ([4.6](#4-6)) |
| Đầu dòng không có ô vuông, trạng thái Đang giữ cho phiếu mượn | Món đang chờ giao cho người mượn | Bàn giao, hoặc huỷ phiếu mượn trước |
| Nút Tiêu hủy, Gỡ bị mờ | Món không ở trong kho | Mang về trước, rồi làm lại |
| Nút Báo đã tìm thấy luôn mờ | Món không ở trạng thái Thất lạc | Lọc trạng thái Thất lạc trước |
| Báo thất lạc mà Tồn kho không giảm | Món đang ở studio, vốn đã ra khỏi kho rồi | Không cần làm gì |

[↑ Về mục lục](#muc-luc)

---

<a id="phan-5"></a>

## 5. Theo dõi

Phần này để **xem**, không sửa gì. Dùng hằng ngày để biết kho còn bao nhiêu, món nào cần xử lý, ai đã làm gì.

| Muốn biết | Mở trang | Ai xem được |
|---|---|---|
| Hôm nay có gì cần làm | **Tổng quan** | Cả 4 vai |
| Kho còn bao nhiêu, ra vào lúc nào | **Tồn kho** | Cả 4 vai |
| Món đang cầm trên tay là món gì | **Tra cứu** | Cả 4 vai |
| Ai đã sửa, xoá, tạo gì | **Nhật ký thao tác** | Chỉ Admin |

PIC chính, PIC phụ chỉ thấy số của **kho mình**. Quản kho, Admin thấy cả 3 kho.

<a id="5-1"></a>

### 5.1. Tổng quan: đầu ngày mở ra xem

Đăng nhập xong là vào thẳng trang này.

![Trang Tổng quan](anh/tong-quan-1.png)

| Số | Khung | Cho biết |
|---|---|---|
| 1 | Thẻ RFID đã gán | Số món đang theo dõi |
| 2 | Sản phẩm | Số mẫu hàng |
| 3 | Sắp hết hạn ≤ 90 ngày | Số món còn 90 ngày trở xuống là hết hạn |
| 4 | Thẻ đang mượn | Số món người khác đang mượn, kèm số thất lạc |
| 5 | Tồn kho | Biểu đồ hàng vào, ra |
| 6, 7, 8 | Mục đích, Sản phẩm theo shop, Thẻ theo trạng thái | Hàng chia theo từng nhóm |
| 9 | **Cần chú ý** | Danh sách món cần xử lý ([5.2](#5-2)) |
| 10 | Hoạt động gần đây | Ai vừa làm gì |

**Quản kho, Admin:** bấm **Toàn kho** để xem chung, hoặc bấm tên PIC để xem riêng kho đó.

<a id="5-2"></a>

### 5.2. Cảnh báo: khung Cần chú ý

![Khung Cần chú ý](anh/tong-quan-3-chu-y.png)

| Tab | Cho biết | Nên làm gì |
|---|---|---|
| **Sắp hết hạn** | Món gần hết hạn dùng (cột Còn lại) | Ưu tiên đem đi live, cho mượn. Quá hạn thì tiêu hủy ([4.3](#4-3)) |
| **Lưu kho lâu** | Món nằm trên kệ lâu không ai dùng (cột Đã lưu) | Đề xuất dùng, hoặc trả brand, thanh lý |
| **Đang ở studio** | Món đi live đã ra bao lâu | Nhắc mang về |
| **Vận chuyển** | Phiếu đang giao, đã giao | Theo dõi tới khi giao xong |
| **Đang mượn / thất lạc** | Món ra khỏi kho chưa về (cột Đã ra) | Nhắc người mượn trả |

**Các mốc cảnh báo** đặt ở Cấu hình ([1.7](#1-7)):

| Mốc | Hiện nay | Nghĩa |
|---|---|---|
| Cận date | 90 ngày | Còn 90 ngày trở xuống tới hạn dùng |
| Lưu kho, màu cam | 90 ngày | Nằm trên kệ từ 3 tháng |
| Lưu kho, màu đỏ | 270 ngày | Nằm trên kệ từ 9 tháng, nên thanh lý |

Mỗi ngày **8 giờ sáng**, hệ thống gửi thông báo về các món này cho từng người theo kho của họ. Xem ở **chuông** góc trên bên phải.

**Ví dụ:** muốn biết món nào hết hạn trong 30 ngày tới, ở tab **Sắp hết hạn** gõ **30** vào ô **Hết hạn trong**.

<a id="5-3"></a>

### 5.3. Tồn kho: kiểm số, xuất Excel

![Trang Tồn kho](anh/ton-kho-1.png)

| Số | Ô | Nghĩa |
|---|---|---|
| 5 | **Đang trong kho** | Món đang nằm trên kệ |
| 6 | **Đã xuất, chưa về** | Đang ở studio, cho mượn, đang giao |
| 7 | **Thất lạc** | Đã báo mất, chưa tìm thấy |
| 8 | **Tổng đang theo dõi** | Ba ô trên cộng lại |
| 11 | **Đối soát tồn trong kỳ** | Phép cộng trừ để kiểm số |
| 12 | **Nhật ký ra / vào kho** | Từng lượt hàng ra vào |

**Kiểm số bằng Đối soát:**

**Tồn đầu kỳ + Nhập mới + Nhập lại kho − Xuất kho − Tiêu hủy = Tồn cuối kỳ**

Món trong nhóm được đếm **từng món**: nhập hộp 10 cây son thì Nhập mới tăng 10.

**Ví dụ:** đầu kỳ 0, nhập mới 15, nhập lại 80, xuất 90, tiêu hủy 2. Còn 0 + 15 + 80 − 90 − 2 = **3 món**. Số này phải bằng ô Đang trong kho. Đếm trên kệ mà khác thì xem nhật ký để tìm lượt bị sót.

**Tìm ai đã làm gì:** ở Nhật ký ra / vào kho, chọn loại việc (ví dụ **Đi live studio**), gõ tên sản phẩm, xem cột **Người thực hiện**. Cột **Thay đổi**: +1 là vào kho, −1 là ra kho.

**Xuất Excel:** chọn kho và khoảng ngày, bấm **Xuất Excel**, mở file trong thư mục Tải xuống.

**Lưu ý:** xem cả kho theo Tháng hoặc Quý, ô Tồn đầu kỳ có thể hiện số âm. Các số khác vẫn đúng. Điểm này đang chờ kiểm lại.

<a id="5-4"></a>

### 5.4. Tra cứu: quét là biết món gì

Dùng khi cầm một món mà không biết của ai, đang ghi là ở đâu.

![Trang Tra cứu](anh/tra-cuu-1.png)

1. Vào **Tra cứu**, bấm vào ô **EPC** (1).
2. Quét thẻ, hoặc gõ mã rồi nhấn **Enter**. Quét nhiều món thì quét liên tục, hoặc bấm **Nhập nhiều EPC** (3) rồi dán cả loạt, tối đa 500 mã.
3. Xem dòng **Tìm thấy**. Ví dụ "Tìm thấy 3/4" là có 1 món hệ thống không biết.
4. Bấm **Xem đơn vị** (5) để mở chi tiết, hoặc đánh dấu món rồi dùng các nút (7) giống trang Đơn vị.

**Thẻ của nhóm chưa tra được ở đây.** Quét thẻ chung thì trang này báo "Không đơn vị nào mang thẻ này", dù nhóm vẫn có trong kho. Tạm thời dán mã vào ô tìm ở trang **Đơn vị**.

**Xem món đã đi đâu:** mở chi tiết món, xem khung **Lịch sử thẻ** ([2.6](#2-6)).

<a id="5-5"></a>

### 5.5. Nhật ký thao tác (Admin)

Ghi mọi việc sửa, xoá, tạo trong hệ thống. Dùng khi cần biết **ai đổi gì, lúc nào**.

1. Vào **Nhật ký thao tác**.
2. Chọn **Người thực hiện**, **Từ ngày**, **Đến ngày**.
3. Gõ loại việc vào ô **Đối tượng**:

| Gõ | Để xem |
|---|---|
| loans | Cho mượn |
| units | Món hàng |
| samples | Sản phẩm |
| studio-checkouts | Mang ra, mang về studio |
| brands | Thương hiệu |
| team | Nhân sự, vai trò |

**Ví dụ:** muốn biết hôm qua ai đổi vai trò, chọn ngày hôm qua, gõ **team**.

Muốn biết một món đã đi đâu thì đừng tìm ở đây, xem **Lịch sử thẻ** của món đó dễ hơn. Mật khẩu không bao giờ được lưu trong nhật ký.

**Admin còn có:** **Lượt quét máy cầm tay** ([2.6](#2-6)) và **Phiên live** (chỉ ghi lịch buổi live, chưa lấy số từ TikTok, Shopee).

<a id="5-6"></a>

### 5.6. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Số không đổi sau khi vừa làm xong | Trang đang giữ số cũ | Tải lại trang |
| Số của bạn khác số của Quản kho | PIC chỉ thấy kho mình | Nhờ Quản kho bấm tên PIC của bạn rồi so |
| Tra cứu báo không có thẻ, dù hộp đang nằm trong kho | Đó là thẻ của nhóm | Tìm ở trang Đơn vị ([5.4](#5-4)) |
| Số "thẻ đã gán" ít hơn số món | Một nhóm nhiều món chỉ có 1 thẻ | Xem Tồn kho để biết số món |
| Quét ở Tra cứu không phản ứng | Con trỏ chưa nằm trong ô EPC | Bấm vào ô EPC rồi quét lại |
| Không thấy lượt vừa làm ở Tồn kho | Đang lọc | Chọn lại Mọi nghiệp vụ, xoá khoảng ngày |

[↑ Về mục lục](#muc-luc)

---

<a id="phan-6"></a>

## 6. Máy quét cầm tay

Máy quét Chainway có cài app **BK HUB** (trong app ghi tên SampleFlow). App nối thẳng vào hệ thống, nên việc làm trên máy hiện ngay trên web và ngược lại.

> **Ảnh trong phần này chụp từ app bản 0.0.9**, ngày 18/12 và 21/12/2026, trên điện thoại thử. Hiện app **bắt cập nhật lên bản 0.0.10** mới dùng tiếp được, nên vài chỗ trên máy của bạn có thể hơi khác. Các bước cần đầu đọc thật (quét 20 thẻ một lượt, dò món trong kệ) **chưa thử bằng máy Chainway thật**.

<a id="6-0"></a>

### 6.0. Mở app, đọc thẻ

**Lần đầu:** mở app, gõ **Email** và **Mật khẩu**, bấm **Đăng nhập**. Dùng đúng tài khoản đang dùng trên web. Mỗi người một tài khoản, vì hệ thống ghi tên người quét.

**App hiện "Cập nhật ứng dụng":** bấm **Cập nhật**. Chưa cập nhật thì không dùng tiếp được.

Bấm **☰** ở góc trên bên trái để mở menu.

![Menu, chỗ đọc thẻ và hộp gõ mã tay](anh/app-1-bat-dau.png)

| Số | Màn | Dùng để |
|---|---|---|
| 1 | **Gắn thẻ** | Nhập hàng có thẻ ([6.1](#6-1)) |
| | **Sản phẩm** | Xem danh sách sản phẩm |
| 2 | **Tra thẻ** | Quét để biết món gì, đang ở đâu. **Mang ra studio, cho mượn, vận chuyển, báo mất cũng bắt đầu từ đây** ([6.2](#6-2)) |
| 3 | **Xuất studio, Khoản mượn, Vận chuyển** | Xem các món đang ở ngoài và các phiếu ([6.3](#6-3), [6.4](#6-4), [6.5](#6-5)) |
| 4 | **Quét vào trang web, Bàn phím Bluetooth** | Dùng máy quét để điền mã vào máy tính ([6.7](#6-7)) |

**Cách đọc thẻ** giống nhau ở mọi màn:

1. Chọn kiểu đọc (5): **Liên tục** đọc nhiều thẻ một lượt, **Từng thẻ** đọc từng cái.
2. Bấm **Đọc thẻ** (6). Hướng máy về phía hàng.
3. Thẻ không đọc được thì bấm **bút chì** (7), gõ mã vào ô **EPC** (9), mỗi dòng một mã, rồi bấm **Tiếp tục** (10).
4. Muốn bỏ hết các mã vừa đọc thì bấm nút **xoá** (8).

Quét một thẻ 2 lần, app chỉ tính 1 lần.

> **Thẻ chung (thẻ của nhóm) trên app:** bản 0.0.10 tra được nhóm, lấy món ra studio, cho mượn, vận chuyển, báo mất, tiêu hủy theo số lượng. Hai việc làm trên web: tạo nhóm (máy **quét rồi Gửi**, điền tiếp ở [2.2](#2-2)) và Xuất kho món của nhóm (QUNLKHOBK-85, đã báo).

<a id="6-1"></a>

### 6.1. Gắn thẻ trên máy

Có 2 cách. Bước quét giống nhau, chỉ khác lúc lưu.

| Cách | Bấm | Khi nào dùng |
|---|---|---|
| **A. Gửi lên web** | **Gửi** | Muốn điền tiếp trên máy tính cho nhanh. Thẻ chung thì dùng cách này |
| **B. Làm hết trên máy** | **Thêm đơn vị** | Không có máy tính ở gần, và gắn thẻ riêng |

**Quét thẻ (cả hai cách)**

1. Dán thẻ lên món hàng.
2. Mở **Gắn thẻ**, bấm **Đọc thẻ**. Các mã đọc được hiện ở khung **Thẻ RFID — đã đọc** (1).
3. Đếm lại: số thẻ phải bằng số món. Bấm **×** (2) để bỏ mã thừa.

![Quét thẻ, chọn sản phẩm, điền thông tin nhận hàng](anh/app-2-gan-the.png)

**Cách A. Gửi lên web**

1. Bấm **Gửi** (1).
2. Chờ app báo "Đã gửi lên web: 2 thẻ chờ đăng ký" (2).
3. Sang máy tính làm tiếp [bước 3 của mục 2.1](#2-1), hoặc [mục 2.2](#2-2) nếu là thẻ chung.

![Gửi lên web, và khi quét trúng thẻ đã gắn](anh/app-4-gui.png)

**Thẻ hiện màu đỏ** (3) là thẻ đã gắn cho món khác, app ghi rõ tên món. Thẻ đó **sẽ không được lưu**, bấm **×** để bỏ.

**Cách B. Làm hết trên máy**

Vuốt lên để điền từ trên xuống. Số 3 đến 6 ở ảnh quét thẻ phía trên, số 7 đến 11 ở ảnh dưới đây.

| Số | Ô | Bắt buộc | Ghi chú |
|---|---|---|---|
| 3 | **Sản phẩm** | Có | Chọn xong thì thương hiệu, PIC, shop tự hiện |
| 4 | **Ngày nhận** | Có | Điền sẵn hôm nay |
| 5 | **Khu vực** | Có | Chỗ cất hàng |
| 6 | **Mục đích sử dụng** | Không | Chọn nhiều được |
| 7 | **Tình trạng nhận** | Không | Mục có hình bút chì thì phải viết ghi chú |
| 8 | **Hạn sử dụng** | Có | Bấm vào để chọn ngày |

![Điền hạn dùng, xác nhận và báo đã gắn](anh/app-3-luu.png)

1. Bấm **Thêm đơn vị** (9).
2. App hỏi lại "Gắn 2 thẻ vào…". Đúng thì bấm **Gán** (10).

**Làm đúng thì thấy:** app báo "Đã gắn 2 thẻ vào…" (11). Trên web, trang Đơn vị có thêm đúng 2 món Trong kho.

**Cần nhớ:**

- Các thẻ gắn chung một lần phải **cùng sản phẩm, cùng màu, cùng hạn**. Khác thì chia thành nhiều lần.
- **Tự lưu nháp** chỉ giữ phần đang nhập khi chuyển màn. **Tắt hẳn app thì mất** phần đang nhập. Gửi hoặc lưu trước khi tắt.

<a id="6-2"></a>

### 6.2. Tra thẻ

1. Mở **Tra thẻ**, bấm **Đọc thẻ**.
2. Mỗi món (2) hiện tên, trạng thái, thương hiệu, giá, PIC, shop, vị trí.
3. Bấm tab (1) để lọc: **Tất cả**, **Đang mượn**, **Studio**.

![Kết quả tra thẻ, menu của một món, menu của thẻ lạ](anh/app-5-tra-the.png)

Dòng "Tìm thấy 2/3" nghĩa là quét 3 thẻ, 2 thẻ có trong hệ thống.

**Làm việc với một món:** bấm **⋮** (4) cạnh món đó.

| Số | Chọn | Để làm gì |
|---|---|---|
| 5 | **Mở đơn vị** | Xem chi tiết, lịch sử của món |
| 6 | **Sửa đơn vị** | Sửa hạn dùng, khu vực, ghi chú |
| | **Mở phiếu mượn, Mở phiếu xuất studio** | Xem phiếu, chỉ bấm được khi món đang ở ngoài |
| | **Báo thất lạc, Tiêu hủy, Xuất kho, Gỡ** | Xem [6.6](#6-6) |

Dòng chữ mờ là việc không làm được với món đó lúc này.

**Thẻ lạ** (3) ghi "Chưa gắn với sản phẩm nào". Bấm **⋮** cạnh nó, chọn **Gắn vào sản phẩm** (7) để gắn luôn.

**Làm việc với nhiều món cùng lúc:** nhấn giữ vào một món để bắt đầu chọn, xem [6.3](#6-3).

<a id="6-3"></a>

### 6.3. Mang ra studio, đổi studio, mang về

**Mang ra**

1. Mở **Tra thẻ**, đọc thẻ các món cần mang đi.
2. **Nhấn giữ** một món (1) để bắt đầu chọn, rồi chạm thêm các món khác. Món đã chọn có viền vàng.
3. Xem số ở trên cùng (2): phải đúng số món bạn cầm.
4. Bấm **⋮** (3), chọn **Xuất · Mang ra studio** (4).
5. Chọn **Vị trí studio** (5), bắt buộc. Chọn **Hạn** (6) và viết ghi chú nếu cần.
6. Bấm **Gửi ra studio** (7).

![Chọn món, chọn Mang ra studio, điền vị trí](anh/app-6-mang-ra.png)

**Số trong ngoặc ở menu** là số món làm được việc đó. Ví dụ chọn 3 món mà ghi "Xuất · Mang ra studio (2)" thì có 1 món không mang ra được.

**Làm đúng thì thấy:** món hiện ở màn **Xuất studio**, tab **Đang ở studio** (2 ở ảnh dưới). Trên web cũng thấy ngay, tồn kho giảm đúng số món.

![Màn Xuất studio, đổi vị trí, và Trả về kho](anh/app-7-mang-ve.png)

**Xem món nào đang ở studio:** mở **Xuất studio**. Chọn một studio ở ô (1) để chỉ xem studio đó.

**Đổi studio:** bấm **⋮** cạnh món, chọn **Sửa vị trí, hạn và ghi chú**. Chọn studio mới (3), bấm **Lưu** (4). Tồn kho không đổi.

**Mang về kho**

1. Mở **Tra thẻ**, đọc thẻ các món vừa mang về.
2. Nhấn giữ để chọn các món.
3. Bấm **⋮**, chọn **Trả về kho** (5).
4. Món đã dùng thì chọn **Đã dùng** và viết ghi chú. Món còn nguyên thì bỏ qua.
5. Bấm **Trả về kho**.

**Ví dụ:** mang 2 cây son ra Stu 3 thì tồn kho giảm 2. Chuyển 1 cây sang Stu 1, tồn kho giữ nguyên. Trả cả 2 về thì tồn kho tăng lại 2.

Món đã ở studio mà mang ra lần nữa thì app báo, ví dụ "Món …000024 đang ở Stu 3 rồi", và không ghi 2 lần.

<a id="6-4"></a>

### 6.4. Cho mượn, nhận trả

**Tạo yêu cầu mượn**

1. Mở **Khoản mượn**, bấm **+** ở góc trên bên phải.
2. Bấm **Người mượn** (1), tìm theo tên hoặc số điện thoại, chọn người (5).
3. Chọn **Hạn trả** (2). Viết **Mục đích** (3) nếu cần.
4. Bấm **Đọc thẻ** (4), quét các món cho mượn.
5. **Vuốt lên** tới cuối, bấm **Gửi yêu cầu** (6). Nút này nằm khuất phía dưới.

![Tạo lượt mượn: điền thông tin, chọn người, gửi yêu cầu](anh/app-8-tao-muon.png)

Cách khác: ở **Tra thẻ**, chọn món rồi bấm **⋮ › Xuất · Cho mượn**.

**Làm đúng thì thấy:** phiếu ở trạng thái **Chờ duyệt**. Lúc này kho **chưa trừ**.

**Duyệt, bàn giao, nhận trả:** ở màn **Khoản mượn**, bấm vào phiếu để mở menu.

![Menu của phiếu mượn, bàn giao, nhận trả](anh/app-9-duyet-tra.png)

| Việc | Cách làm | Tồn kho |
|---|---|---|
| **Duyệt** (1) | Bấm Duyệt, rồi OK | Chưa đổi |
| **Bàn giao** (2) | Quét thẻ của món, hoặc chọn ở ô **Đơn vị** (4), bấm **Bàn giao** (5) | Giảm |
| **Nhận trả** (3) | Món đã dùng thì chọn **Đã dùng** (6), viết ghi chú (7), rồi bấm **Nhận trả** (8) | Tăng lại |

Dòng **Bàn giao** chỉ bấm được sau khi duyệt. **Nhận trả** chỉ bấm được sau khi bàn giao.

Quy định cho mượn giống trên web, xem [3.2](#3-2).

<a id="6-5"></a>

### 6.5. Vận chuyển

1. Mở **Tra thẻ**, đọc thẻ các món cần gửi, nhấn giữ để chọn.
2. Bấm **⋮**, chọn **Xuất · Phiếu vận chuyển** (1).
3. Điền phiếu: các ô giống trên web, xem [3.3](#3-3).

![Chọn Phiếu vận chuyển, và danh sách phiếu](anh/app-10-van-chuyen.png)

**Xem phiếu:** mở **Vận chuyển**. Bấm tab (2) để lọc theo trạng thái, bấm vào phiếu (3) để xem chi tiết. Tìm được theo mã phiếu, người nhận, số điện thoại, mã vận đơn.

Trước khi giao, app đòi **ảnh gói hàng** và **mã vận đơn**. Thiếu một trong hai thì app báo và không cho giao.

<a id="6-6"></a>

### 6.6. Báo mất, tiêu hủy, xuất kho trên máy

1. Mở **Tra thẻ**, đọc thẻ hoặc gõ mã món cần làm.
2. Bấm **⋮** cạnh món. Nhiều món thì nhấn giữ để chọn, rồi bấm **⋮** ở góc trên.
3. Chọn việc:

| Chọn | Khi nào | Xem thêm |
|---|---|---|
| **Báo thất lạc** | Tìm không ra món | [4.1](#4-1) |
| **Báo đã tìm thấy** | Tìm lại được món đã báo mất | [4.2](#4-2) |
| **Tiêu hủy** | Hàng hỏng, hết hạn, đã bỏ | [4.3](#4-3) |
| **Gỡ** | Nhập nhầm, muốn lấy lại thẻ | [4.4](#4-4) |
| **Xuất · Xuất kho** | Hàng đi luôn, không cần giao | [3.4](#3-4) |
| **Hoàn về kho** | Lỡ xuất kho nhầm | [3.4](#3-4) |

Món bị mất thì không có thẻ để quét: bấm **bút chì** gõ mã, hoặc làm trên web cho nhanh.

**Tiêu hủy trên app** hiện vẫn bắt ghi chú (QUNLKHOBK-84, đã báo). Trên web thì để trống được.

<a id="6-7"></a>

### 6.7. Quét vào trang web

Dùng khi đang làm trên máy tính mà muốn quét thẻ thay vì gõ mã. Ví dụ đang tạo phiếu vận chuyển trên web, cần thêm 5 món.

1. Trên máy tính, **bấm vào ô** cần điền, ví dụ ô EPC.
2. Trên máy quét, mở **Quét vào trang web**, bấm **Bắt đầu** (1).
3. Quét thẻ. Mã hiện vào đúng ô trên máy tính.

![Màn Quét vào trang web và Bàn phím Bluetooth](anh/app-11-quet-web.png)

| Số | Công tắc | Bật thì |
|---|---|---|
| 2 | **Nhấn Enter để gửi** | Phím Enter trên máy quét gửi nội dung đi |
| 3 | **Nhấn Enter trên máy tính** | Sau mỗi mã, máy tính tự nhấn Enter, sang ô kế tiếp |
| 4 | **Kiểm tra trước khi gửi** | Mã vào ô **Nội dung gửi** (5) để xem, sửa, rồi bấm **Gửi** (6). Tắt thì gửi ngay khi quét được |

**Bàn phím Bluetooth** là cách khác, gõ được vào mọi chương trình trên máy tính, ví dụ Excel.

1. Chọn **Bật bàn phím** (7).
2. Lần đầu: bấm nút **sóng** (8) để máy tính tìm thấy máy quét, rồi thêm thiết bị Bluetooth trên máy tính.
3. Bấm vào ô cần điền trên máy tính, rồi quét. Đang bật kiểm tra trước khi gửi thì bấm **Gõ** (9).

Cách này chỉ gõ được chữ không dấu, số và ký hiệu.

<a id="6-8"></a>

### 6.8. Tìm món, cài đặt

![Màn Tìm, Cài đặt và Công cụ](anh/app-12-tim-cai-dat.png)

**Tìm một món trong kệ:** dùng khi hệ thống ghi còn trong kho mà nhìn không thấy.

1. Mở màn **Tìm**.
2. Bấm **Chọn sản phẩm** (1), hoặc **Nhập EPC** (2) nếu biết mã.
3. Bấm **Bắt đầu tìm** (3), cầm máy đi quanh kệ. **Càng lại gần, tín hiệu càng cao, tiếng bíp càng mạnh.**

**Cài đặt:** xem đang đăng nhập tài khoản nào, đổi ngôn ngữ, đăng xuất. Dòng **"đã gửi tất cả lần quét"** (4) nghĩa là mọi lượt quét đã lên web. Chưa gửi hết thì bấm **Gửi ngay** (5) khi có mạng.

**Công cụ: đừng bấm nếu không rành.**

- **Vô hiệu hóa thẻ** (6) làm hỏng thẻ vĩnh viễn, không lấy lại được.
- **Khóa, Khóa vĩnh viễn khối, Đọc và ghi, Ghi theo khối** thay đổi bộ nhớ của thẻ. Việc kho hằng ngày không cần tới.
- Đừng tự đổi các thông số đầu đọc (công suất, tần số, Session…) ở Cài đặt.

<a id="6-9"></a>

### 6.9. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| App hiện "Cập nhật ứng dụng", không cho làm gì | Bản app đang dùng đã cũ | Bấm **Cập nhật** |
| App báo "Chưa kết nối đầu đọc" | Điện thoại thường không có đầu đọc thẻ, hoặc máy quét chưa nhận | Dùng đúng máy Chainway, bấm **Thử lại**. Cần gấp thì gõ mã bằng bút chì |
| App báo không kết nối được | Máy mất Wi-Fi | Kiểm tra Wi-Fi. Mã đã đọc vẫn còn, có mạng thì bấm Gửi lại. Bấm 2 lần cũng không bị nhập gấp đôi |
| Đã bấm Gửi mà tồn kho không tăng | Gửi mới là đưa thẻ lên chờ | Lên web làm tiếp bước 3 ở [2.1](#2-1) |
| Thẻ hiện màu đỏ ở Gắn thẻ | Thẻ đã gắn cho món khác | Bấm × bỏ, lấy thẻ mới |
| Bấm Gửi ra studio mà không gửi | Chưa chọn vị trí studio | Chọn Vị trí rồi bấm lại |
| Không thấy nút Gửi yêu cầu khi cho mượn | Nút nằm cuối form | Vuốt lên |
| Mở lại app thì mất phần đang nhập | Đã tắt hẳn app | Gửi hoặc lưu trước khi tắt |
| Món đang giữ cho phiếu mượn vẫn mang ra studio được | Chỉ còn ở bản 0.0.9, bản 0.0.10 đã chặn | Xem số bản ở menu app |
| Không thấy lượt vừa quét ở trang Lượt quét trên web | Chưa bấm Dừng, hoặc máy mất mạng | Bấm Dừng, kiểm tra mạng |

[↑ Về mục lục](#muc-luc)
