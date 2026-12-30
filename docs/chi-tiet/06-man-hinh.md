# 6. Đặc tả màn hình

[← Về mục lục](../../README.md)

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
