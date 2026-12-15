# Đơn vị

**Dùng khi nào:** đây là tab dùng nhiều nhất. Nhập hàng vào kho, tìm từng món, báo mất, xuất kho, tiêu hủy đều làm ở đây.

> **Đơn vị** là một món hàng thật. Ví dụ: 3 cây son giống nhau là 1 sản phẩm, 3 đơn vị.
>
> **EPC** là mã của món hàng. Nhãn **EPC** là mã đọc từ thẻ thật. Nhãn **MÃ TẠO** là mã hệ thống tự cấp cho món chưa có thẻ.

**Ai dùng được:** cả 4 vai.

| Vai | Thấy hàng nào |
|---|---|
| PIC phụ, PIC chính | Hàng của kho mình |
| Quản kho, Admin | Hàng của cả 3 kho, có thêm ô lọc **Tất cả PIC** |

**Mở ở đâu:** menu bên trái, bấm **Đơn vị**.

## 1. Màn hình có gì

![Màn hình Đơn vị](anh/don-vi-1.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Nhập hàng không thẻ** | Nhập hàng không dán thẻ RFID (mục 2) |
| 2 | **Gắn thẻ** | Nhập hàng có thẻ RFID (mục 3) |
| 3 | **Ô tìm kiếm** | Quét, dán EPC hoặc gõ tên sản phẩm |
| 4 | **Tất cả, Có thẻ, Không thẻ** | Chỉ xem món có thẻ hoặc không có thẻ |
| 5 | **Các ô lọc** | Trạng thái, tình trạng sử dụng, thương hiệu, kho, vị trí studio, ngành hàng, nhãn |
| 6 | **Hết hạn trong vòng** | Gõ số ngày, ví dụ 30 |
| 7 | **Chưa quét trong** | Tìm món lâu không ai quét. Gõ số ngày |
| 8 | **Thêm từ ngày, Đến ngày** | Lọc theo ngày nhập kho |
| 9 | **Gỡ** | Bỏ món nhập nhầm (mục 9) |
| 10 | **Báo thất lạc** | Báo mất (mục 6) |
| 11 | **Tiêu hủy** | Hủy hẳn hàng hết hạn, hỏng (mục 8) |
| 12 | **Báo đã tìm thấy** | Tìm lại được món đã báo mất (mục 6) |
| 13 | **Xuất** | Đưa hàng ra khỏi kho (mục 5) |
| 14 | **Trả về kho** | Đưa món đang ở studio về kho |

Các nút từ 9 đến 14 chỉ sáng khi bạn đã **đánh dấu ô vuông** ở đầu dòng. Số cạnh nút là số món làm được việc đó. Bấm **Bỏ chọn** để bỏ đánh dấu tất cả.

**Các cột của bảng** (kéo ngang để xem hết, cột có mũi tên thì bấm vào để sắp xếp):

| Cột | Ý nghĩa |
|---|---|
| Sản phẩm / Mã EPC | Tên hàng và mã của món này |
| Mục đích sử dụng | Món để làm gì, ví dụ Event, Trả brand |
| Kho, PIC chính, PIC phụ | Đang thuộc kho nào, ai phụ trách |
| Mã vận đơn | Mã của gói hàng lúc nhận |
| Tên shop, Shop ID, Item ID | Shop và mã trên Shopee |
| Phân loại (màu/size) | Ví dụ 30ml, Đỏ 03 |
| Thương hiệu, Ngành, Danh mục cấp 1, cấp 2 | Phân loại hàng |
| Link sản phẩm, Link hình sản phẩm, Giá gốc, Giá deal | Thông tin bán trên Shopee |
| Đơn vị | Đơn vị tính: chai, hộp |
| HSD, Ngày mở bao bì, Thời hạn sau mở | Để biết còn dùng được tới khi nào |
| Tình trạng sử dụng, Ghi chú sử dụng | Đã dùng chưa, dùng bao nhiêu |
| Ghi chú tình trạng sản phẩm | Móp ở đâu, thiếu gì lúc nhận |
| Người gán | Người đã nhập món này |
| Thao tác | Nút ba chấm: Báo thất lạc, Tiêu hủy, Xuất kho riêng món đó |

**Trạng thái của món:**

| Trạng thái | Nghĩa | Tính vào tồn kho |
|---|---|---|
| Trong kho | Đang trên kệ | Có |
| Chờ xuất kho | Đã nằm trong một phiếu vận chuyển, chưa giao | Có, vì hàng vẫn còn trên kệ |
| Tại studio | Đang đi live | Không |
| Đang cho mượn | Người mượn đang giữ | Không |
| Đang live | Đã ra studio cho buổi live, giống Tại studio | Không |
| Đã yêu cầu | Có trong ô lọc nhưng chưa thấy món nào ở trạng thái này. Nghĩa chính xác đang **chờ chốt** | Chờ chốt |
| Đang vận chuyển | Đã giao cho bên vận chuyển | Không |
| Thất lạc | Đã báo mất | Không |
| Đã tiêu hủy | Đã hủy hẳn | Không |
| Đã rời kho | Đi luôn: trả brand, tặng, thanh lý | Không |

## 2. Nhập hàng không thẻ

Dùng khi hàng không dán thẻ RFID. Mẫu hàng phải có sẵn trong hệ thống. Chưa có thì nhờ Quản kho [tạo sản phẩm](tao-san-pham.md).

1. Bấm **Nhập hàng không thẻ**.
2. Điền form:

![Form Nhập hàng không thẻ](anh/don-vi-3-nhap-khong-the.png)

| Số | Làm gì | Bắt buộc |
|---|---|---|
| 1 | **Số lượng** món giống nhau | Có |
| 2 | **Chọn từ danh sách** sản phẩm. Thông tin sản phẩm tự hiện ra | Có |
| 3 | **Chụp ảnh** hoặc Thêm ảnh, tối đa 12 ảnh. Dán link cũng được, rồi bấm Thêm vào album | Không |
| 4 | **Phân loại** size, màu. Ngay dưới là ô Ghi chú | Không |
| 5 | **Ngày nhận.** Điền sẵn giờ hiện tại, nhận hôm khác thì sửa | Có |
| 6 | **Mã vận đơn nhận** | Không |
| 7 | **Khu vực** cất hàng | Có |
| 8 | **Mục đích sử dụng,** ví dụ Event | Không |
| 9 | **Tình trạng nhận.** Mục có hình bút chì thì phải viết thêm ghi chú | Không |
| 10 | **Hạn sử dụng** | Có |
| 11 | **Ngày mở bao bì,** nếu hàng đã mở | Không |
| 12 | **Thời hạn sau mở (PAO):** số ngày, tháng hoặc năm dùng được sau khi mở | Không |
| 13 | Bấm **Thêm đơn vị** | |

**Làm đúng thì thấy:** các món mới ở đầu danh sách, trạng thái **Trong kho**.

**Ví dụ:** nhận 4 cây son giống nhau, gõ Số lượng là 4. Tồn kho tăng 4.

> **Hết hạn tính theo ngày nào đến trước.** Ví dụ hộp kem hạn 31/12/2027, mở ngày 01/12/2026, PAO 6 tháng. Vậy chỉ dùng được đến 01/06/2027.

**Mũi tên cạnh nút Thêm đơn vị** có 2 lựa chọn khác:

| Tên | Để làm gì |
|---|---|
| Lưu nháp | Cất form lại để làm tiếp sau, chưa nhập món nào |
| Làm đơn vị cho sản phẩm đã chọn | Nhập món vào sản phẩm đã chọn, không tạo mẫu mới |

## 3. Gắn thẻ: nhập hàng có thẻ RFID

1. Dán thẻ lên món hàng.
2. Quét thẻ bằng máy cầm tay.
3. Trên máy tính, bấm **Gắn thẻ**. Thẻ vừa quét hiện sẵn:

![Form Gắn thẻ](anh/don-vi-8-gan-the.png)

| Số | Làm gì |
|---|---|
| 1 | **Tự lưu** đang bật thì form tự lưu nháp. Tắt đi thì phải tự bấm Lưu nháp |
| 2 | Xem đúng mã thẻ chưa. Sai thì bấm **Chọn lại thẻ**, hoặc bấm **×** cạnh mã để bỏ thẻ đó |
| 3 | Chọn sản phẩm |

4. Phần còn lại điền như mục 2, rồi bấm nút lưu ở góc dưới bên phải.

Các thẻ trong cùng một lần gắn phải là **cùng một sản phẩm**.

> Ảnh chụp cách cầm máy quét sẽ bổ sung sau. Cách gắn thẻ cho món **đã nhập không thẻ** đang **chờ chốt** với đội phát triển.

## 4. Xem và sửa một món

Bấm vào tên món trong danh sách.

![Chi tiết một món](anh/don-vi-4-chi-tiet.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Sửa thông tin** | Mở form sửa. Nút ba chấm bên cạnh có thêm Báo thất lạc, Tiêu hủy, Xuất kho |
| 2 | **Định danh** | Mã, shop, thương hiệu |
| 3 | **Ngành hàng & bán** | Ngành, link, giá |
| 4 | **Phụ trách, lưu kho & tình trạng** | PIC, chỗ cất, hạn dùng. Bút chì ở dòng Tình trạng sử dụng để sửa nhanh |
| 5 | **Lịch sử thẻ** | Món đã đi đâu, ai làm, lúc nào |
| 6 | **Các thẻ cùng sản phẩm** | Những món khác cùng mẫu |

Kéo xuống còn có **Lịch sử chỉnh sửa**, **Khoản mượn**, **Xuất studio**, **Vận chuyển** của riêng món này.

**Sửa thông tin:**

![Form sửa một món](anh/don-vi-9-sua.png)

Sửa được ảnh, phân loại, ngày nhận, mã vận đơn, mục đích, khu vực, tình trạng, hạn dùng. Sửa xong bấm **Lưu**. Thông tin sản phẩm (tên, thương hiệu, shop) không sửa ở đây.

**Ngày mở bao bì** đã lưu thì chỉ đổi được sang ngày khác, không xóa được. Nhập cẩn thận.

## 5. Xuất hàng ra khỏi kho

1. Đánh dấu món cần xuất.
2. Bấm **Xuất**, chọn một trong 4 cách:

![Menu Xuất](anh/don-vi-2-xuat.png)

| Số | Cách | Khi nào dùng | Hàng có về lại không |
|---|---|---|---|
| 1 | **Phiếu vận chuyển** | Gửi hàng đi qua bên vận chuyển, ví dụ trả brand. Xem bài [Vận chuyển](van-chuyen.md) | Không |
| 2 | **Mang ra studio** | Đi live. Xem bài [Xuất studio](xuat-studio.md) | Có |
| 3 | **Cho mượn** | KOC, host mượn. Xem bài [Khoản mượn](khoan-muon.md) | Có |
| 4 | **Xuất kho** | Hàng đi luôn, không cần giao vận: tặng, thanh lý | **Không** |

**Nếu chọn Xuất kho:**

![Form Xuất kho](anh/don-vi-5-xuat-kho.png)

| Số | Làm gì |
|---|---|
| 1 | Chọn **Lý do**: Trả brand, Tặng / tiêu hao, Thanh lý, hoặc Xuất kho (lý do khác) |
| 2 | Viết **Ghi chú**. Có lý do bắt buộc phải ghi |
| 3 | Đọc lại danh sách món rồi bấm **Xuất** |

**Xuất kho không hoàn tác được.** Bấm nhầm thì không lấy lại được. Món đi live hay cho mượn thì đừng chọn cách này.

## 6. Báo thất lạc và báo đã tìm thấy

**Báo mất:**

1. Đánh dấu món, bấm **Báo thất lạc**.
2. Đọc lại rồi bấm **Xác nhận**.

![Hộp Báo thất lạc](anh/don-vi-7-that-lac.png)

**Làm đúng thì thấy:** trạng thái thành **Thất lạc**, tồn kho giảm 1.

**Tìm lại được:**

1. Ở ô lọc trạng thái, chọn **Thất lạc**.
2. Đánh dấu món, bấm **Báo đã tìm thấy** rồi **Xác nhận**.

**Làm đúng thì thấy:** món về **Trong kho**, tồn kho tăng 1.

## 7. Trả về kho

Dùng khi món đang ở studio đã được mang về. Đánh dấu món rồi bấm **Trả về kho**. Kết quả giống nút **Mang về** ở tab [Xuất studio](xuat-studio.md).

## 8. Tiêu hủy

Dùng cho hàng hết hạn, vỡ, hỏng không dùng được nữa. Cả 4 vai làm được, không cần ai duyệt.

1. Đánh dấu món, bấm **Tiêu hủy**.
2. Viết lý do. Không viết thì nút Xác nhận bị mờ.
3. Bấm **Xác nhận**.

![Hộp Tiêu hủy](anh/don-vi-6-tieu-huy.png)

**Tiêu hủy không hoàn tác được.** Kiểm lại mã món trước khi bấm.

## 9. Gỡ món nhập nhầm

Dùng khi quét nhầm thẻ, hoặc thẻ bị hỏng. Chỉ gỡ được món đang **Trong kho**.

1. Đánh dấu món, bấm **Gỡ**.
2. Đọc lại rồi bấm **Gỡ**. Bấm **Hủy** nếu đổi ý.

Món rời khỏi kho, mã thẻ dùng lại được cho món khác.

**Chọn đúng nút:**

| Chuyện xảy ra | Bấm nút |
|---|---|
| Nhập nhầm, thẻ hỏng | **Gỡ** |
| Tìm không ra | **Báo thất lạc** |
| Hết hạn, vỡ, hỏng | **Tiêu hủy** |
| Tặng, thanh lý | **Xuất › Xuất kho** |

## 10. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Đầu dòng không có ô vuông | Món đã rời kho hoặc đã tiêu hủy | Không làm gì được nữa, chỉ xem lịch sử |
| Nút bị mờ dù đã chọn món | Món không làm được việc đó | Xem trạng thái. Ví dụ món ở studio thì không tiêu hủy được, phải mang về trước |
| Thêm đơn vị mà không lưu | Thiếu ô có dấu * | Điền Sản phẩm, Ngày nhận, Khu vực, Hạn sử dụng |
| Không thấy sản phẩm cần nhập | Mẫu chưa có, hoặc của shop khác | Hỏi Quản kho |
| Không tìm thấy món | Đang bật bộ lọc | Đưa các ô lọc về "Mọi…", xóa ngày |

> **Lưu ý tạm thời (15/12/2026):** khi nhận lại món trên kệ, hệ thống có thể chưa ghi đủ tên kho trong **Lịch sử thẻ**. Cần chắc thì xem nhật ký ở tab [Tồn kho](ton-kho.md). Lỗi đã báo đội phát triển (QUNLKHOBK-19).
