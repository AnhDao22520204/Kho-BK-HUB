# 3. Vai trò và phân quyền

[← Về mục lục](../../README.md)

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
