# Nhân sự

**Dùng khi nào:** cho người mới vào hệ thống, đổi vai trò, đặt lại mật khẩu, khóa tài khoản người nghỉ.

**Ai dùng được:** chỉ Admin.

**Mở ở đâu:** menu bên trái, bấm **Nhân sự**.

## 1. Màn hình có gì

![Màn hình Nhân sự](anh/nhan-su-1.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Mời thành viên** | Cho người mới vào (mục 2) |
| 2 | **Lời mời** | Xem các lời mời đã gửi (mục 3) |
| 3 | **Vai trò** | Xem, sửa quyền của từng vai (mục 5) |
| 4 | **Quản lý** | Xem ai quản lý ai (mục 6) |
| 5 | **Tên người** | Mở trang riêng của người đó |
| 6 | **Ô vai trò** | Đổi vai trò của người này |
| 7 | **Đặt lại mật khẩu** | Khi người đó quên mật khẩu (mục 4) |
| 8 | **Khóa** | Chặn đăng nhập (mục 4) |
| 9 | **Sửa** | Đổi **Tên** và **Số điện thoại** |

> **Ô vai trò (số 6) phải cẩn thận.** Đổi vai là đổi những gì người đó thấy và làm được. Đừng bấm thử.

## 2. Mời người mới

![Hộp Mời thành viên](anh/nhan-su-2-moi.png)

1. Gõ **Email**.
2. Chọn **Vai trò**. **Ô này để sẵn Admin, nhớ đổi lại cho đúng**, ví dụ PIC phụ.
3. Bấm **Tạo liên kết mời**.
4. Chép liên kết, gửi riêng cho người đó qua Zalo hoặc Lark. Họ mở ra và tự đặt mật khẩu.

Đừng gửi liên kết vào nhóm chung.

## 3. Xem lời mời

![Danh sách lời mời](anh/nhan-su-4-loi-moi.png)

Cột **Trạng thái** (2) cho biết lời mời tới đâu:

| Trạng thái | Nghĩa |
|---|---|
| Đã chấp nhận | Người đó đã vào hệ thống |
| Đã hết hạn | Quá hạn mà chưa dùng. Mời lại |
| Đã thu hồi | Admin đã hủy liên kết |

Liên kết chưa dùng thì thu hồi được ở cột **Thao tác**. Các cột khác: Vai trò, Người mời, Hết hạn / chấp nhận.

## 4. Quên mật khẩu, nghỉ việc

![Hộp Đặt lại mật khẩu](anh/nhan-su-3-mat-khau.png)

**Quên mật khẩu:** bấm **Đặt lại mật khẩu**, rồi **Tạo liên kết đặt lại**. Gửi liên kết cho đúng người đó. Liên kết dùng một lần, liên kết cũ hết hiệu lực. Admin không cần biết mật khẩu của ai.

**Nghỉ việc:** chuyển shop của họ cho người khác ở tab [Shop](shop.md), rồi bấm **Khóa**.

![Trang riêng của một người](anh/nhan-su-7-chi-tiet.png)

Trang riêng có **Tổng quan** (email, điện thoại, vai trò, ngày tham gia, người quản lý) và **Nhân viên** (các PIC phụ của họ). Hai nút 1, 2 giống ở danh sách.

## 5. Vai trò và quyền

![Trang Vai trò](anh/nhan-su-5-vai-tro.png)

Số 1 **Vai trò mới**: tạo thêm vai. Số 2 **Ai được làm gì**: bảng so quyền của từng vai. Dấu tích là được phép, ổ khóa là quyền cố định không bỏ được, gạch ngang là không được phép.

Kéo bảng trên sang phải để thấy cột **Quyền**, cột **Số người** đang có vai đó, và hai nút:

![Nút Sửa và Khôi phục](anh/nhan-su-5b-vai-tro.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Sửa** | Bật, tắt từng quyền rồi bấm **Lưu vai trò** |
| 2 | **Khôi phục** | Đưa quyền của vai về mặc định |

> **Khôi phục chạy ngay, không hỏi lại.** Các quyền bạn từng chỉnh cho vai đó sẽ mất. Chụp lại bảng quyền trước khi đổi.

![Hộp sửa quyền](anh/nhan-su-5c-sua-quyen.png)

Tên quyền đang ghi tiếng Anh. Không chắc quyền nào thì hỏi đội phát triển, đừng tự bật. Đổi quyền ảnh hưởng **mọi người** có vai đó. Vai Admin không sửa được.

## 6. Ai quản lý ai

![Trang Quản lý](anh/nhan-su-6-quan-ly.png)

Số 1: mỗi PIC chính và các PIC phụ của họ, kèm vai trò, điện thoại, số shop, từ ngày nào. Số 2: những người chưa có quản lý. Trang này chỉ để xem, có ô tìm theo tên hoặc email. PIC chính tự thêm, bớt PIC phụ ở tab [Nhân viên](nhan-vien.md).

## 7. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Người mới không vào được | Liên kết đã hết hạn | Mời lại |
| PIC phụ không thấy hàng nào | Chưa có PIC chính quản lý | PIC chính thêm họ ở tab [Nhân viên](nhan-vien.md) |
| Dòng của mình không có nút Khóa | Admin không tự khóa mình | Nhờ Admin khác |
