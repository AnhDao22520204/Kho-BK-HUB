# Nhập dữ liệu

**Dùng khi nào:** đưa nhiều người dùng, vị trí, shop hoặc sản phẩm vào hệ thống một lần bằng file CSV (lưu từ Excel). Chỉ thêm vài cái thì làm tay ở từng tab nhanh hơn.

**Ai dùng được:** chỉ Admin.

**Mở ở đâu:** menu bên trái, bấm **Nhập dữ liệu**.

> **Nhập đúng thứ tự 1, 2, 3, 4.** File sau tìm người phụ trách và thương hiệu theo tên, nên file trước phải vào rồi.

## 1. Màn hình có gì

![Màn hình Nhập dữ liệu](anh/nhap-du-lieu-1.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **1. Người dùng** | Tài khoản nhân viên, tối đa 500 dòng |
| 2 | **2. Vị trí** | Kho, tòa, tầng, tối đa 2000 dòng |
| 3 | **3. Thương hiệu** | Danh sách shop Shopee, tối đa 10000 dòng |
| 4 | **4. Sản phẩm** | Mẫu hàng, tối đa 50000 dòng, file không quá 10 MB |
| 5 | **Tải file mẫu** | Lấy file có sẵn tên cột để điền |
| 6 | **Chọn file** | Chọn file CSV trên máy bạn |
| 7 | **Kiểm tra file** | Xem trước từng dòng. Bước này chưa ghi gì |

## 2. Cách làm

1. Bấm tab cần nhập, bấm **Tải file mẫu**.
2. Mở file bằng Excel, điền vào, lưu dạng **CSV**. Không đổi tên cột.
3. Chọn file rồi bấm **Kiểm tra file** (tab Sản phẩm ghi là **Kiểm tra tệp**).
4. Đọc kết quả từng dòng. Có dòng lỗi thì sửa trong Excel rồi kiểm tra lại.
5. Hết lỗi thì xác nhận để nhập.

**Chỉ một dòng lỗi là cả file không được nhập.** Ví dụ file 100 sản phẩm có 1 dòng thiếu thương hiệu thì không dòng nào vào.

## 3. Cột của từng file

| File | Cột bắt buộc | Cột thêm nếu có |
|---|---|---|
| Người dùng | email, role | name, password, phone |
| Vị trí | name | building, floor, address, pic, note |
| Thương hiệu | Tên shop, PIC | Username (dùng thay khi thiếu Tên shop) |
| Sản phẩm | brand, name và shop | Bấm **Xem các cột** trên màn hình |

**Người dùng:** dòng có mật khẩu từ 8 ký tự thì có tài khoản ngay. Không có mật khẩu thì người đó nhận link mời để tự đặt. Nên để trống mật khẩu, vì ai mở file CSV cũng đọc được.

## 4. Các ô đánh dấu thêm

![Tab Sản phẩm](anh/nhap-du-lieu-2-san-pham.png)

| Tab | Ô đánh dấu | Khi nào bật |
|---|---|---|
| Vị trí | Cập nhật cả vị trí trùng tòa, tầng và tên | Muốn sửa vị trí đã có. Không bật thì bỏ qua |
| Thương hiệu | Cho phép dòng không có Tên shop | Lấy Username làm tên |
| Thương hiệu | Cập nhật cả các thương hiệu đã có | Muốn đổi PIC hàng loạt |
| Sản phẩm | Nhập cả dòng không có thương hiệu | File còn thiếu thương hiệu |
| Sản phẩm | Cập nhật sản phẩm đã có canonical id của dòng | Muốn sửa sản phẩm cũ. Chỉ ghi các ô có dữ liệu |
| Sản phẩm | Tạo thương hiệu chưa có trong danh mục | Có thương hiệu mới |
| Sản phẩm | Tạo shop chưa có trong danh sách | Có shop mới. Nhớ gán PIC sau |

Nhập sản phẩm chỉ tạo tên mẫu, **chưa có món nào trong kho**. Nhập món thật xem bài [Đơn vị](don-vi.md).

## 5. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| File không nhập được | Còn dòng lỗi | Xem dòng báo lỗi, sửa, kiểm tra lại |
| Sản phẩm vào nhưng trống ngành hoặc đơn vị tính | Tên trong file không có trong danh mục | Thêm ở tab [Ngành hàng](nganh-hang.md), [Đơn vị tính](don-vi-tinh.md), rồi sửa sản phẩm |
| Email không được thêm | Email đã có tài khoản | Không cần làm gì |
