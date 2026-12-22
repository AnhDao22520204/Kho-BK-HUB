# Hướng dẫn sử dụng BK HUB theo flow

Cập nhật 22/12/2026 · Căn cứ: hệ thống thật trên staging, ảnh chụp ngày 15/12/2026

Cuốn này hướng dẫn **theo việc cần làm**, từ đầu đến cuối. Muốn tra một màn hình cụ thể thì xem [bài hướng dẫn từng tab](README.md).

Cuốn này chỉ tả **những gì hệ thống đang có**. Thẻ chung (1 nhóm = 1 thẻ) đã chốt nhưng hệ thống chưa làm, nên chưa có ở đây.

<a id="muc-luc"></a>

## Mục lục

1. [Thiết lập và nhập dữ liệu](#phan-1): tạo kho, danh mục, người dùng, shop, sản phẩm, người mượn, cấu hình. **Đã viết.**
    - [1.0 Thứ tự làm](#1-0) · [1.1 Kho và studio](#1-1) · [1.2 Danh mục](#1-2) · [1.3 Người dùng](#1-3) · [1.4 Shop, thương hiệu](#1-4) · [1.5 Sản phẩm](#1-5) · [1.6 Người mượn](#1-6) · [1.7 Cấu hình](#1-7) · [1.8 Hay gặp](#1-8)
2. [Nhập kho](#phan-2): gắn thẻ, nhập hàng không thẻ. *Đang viết.*
3. [Xuất và nhập lại](#phan-3): xuất studio, cho mượn, vận chuyển, xuất kho. *Đang viết.*
4. [Xử lý món có vấn đề](#phan-4): thất lạc, tìm thấy, tiêu hủy, hoàn về kho. *Đang viết.*
5. [Theo dõi](#phan-5): tổng quan, cảnh báo, tồn kho, tra cứu, nhật ký. *Đang viết.*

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
| Cập nhật sản phẩm đã có canonical id của dòng | Muốn sửa sản phẩm cũ. Chỉ ghi đè các ô có dữ liệu |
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

*Đang viết.* Gồm: gắn thẻ RFID cho món có thẻ riêng, nhập hàng không thẻ theo số lượng.

[↑ Về mục lục](#muc-luc)

<a id="phan-3"></a>

## 3. Xuất và nhập lại

*Đang viết.* Gồm: xuất studio và mang về, cho mượn (link mượn, yêu cầu mượn, khoản mượn), vận chuyển, xuất kho.

[↑ Về mục lục](#muc-luc)

<a id="phan-4"></a>

## 4. Xử lý món có vấn đề

*Đang viết.* Gồm: báo thất lạc, báo đã tìm thấy, tiêu hủy, hoàn về kho.

[↑ Về mục lục](#muc-luc)

<a id="phan-5"></a>

## 5. Theo dõi

*Đang viết.* Gồm: Tổng quan và cảnh báo, Tồn kho, Tra cứu, Nhật ký thao tác.

[↑ Về mục lục](#muc-luc)
