# Phân tích trang Sản phẩm và Chi tiết sản phẩm

Ngày 16/12/2026 · Căn cứ: bản chụp hệ thống ngày 15/12, prototype và tài liệu Kho BK phiên bản 1.4

## 1. Hai trang này để làm gì

**Sản phẩm** là một mẫu hàng, **đơn vị** là một món hàng thật. Ví dụ 3 cây son giống nhau là 1 sản phẩm, 3 đơn vị.

| | Trang Sản phẩm | Trang Chi tiết sản phẩm |
|---|---|---|
| Trả lời câu hỏi | Có những mẫu hàng nào, mỗi mẫu còn mấy món? | Mẫu này gồm những món nào, từng món đang ở đâu? |
| Mỗi dòng là | 1 sản phẩm | 1 thẻ của sản phẩm đó |
| Việc thường làm | Tìm, lọc, xem tồn | Yêu cầu mượn, thêm đơn vị, sửa thông tin, xử lý từng món |
| Vào bằng cách | Menu Sản phẩm | Bấm vào một dòng ở trang Sản phẩm |

### Thẻ chung làm hai trang này đổi gì

**Giao diện chỉ đổi một chỗ:** Danh sách thẻ EPC ở trang Chi tiết sản phẩm có thêm dòng NHÓM. Không thêm cột, nút hay bộ lọc nào.

| Chỗ | Có đổi không |
|---|---|
| Trang Sản phẩm: bảng, bộ lọc, nút | Không. Chỉ số ở cột Số đơn vị và Tồn kho cộng thêm món trong nhóm |
| Chi tiết: ảnh, giá, 3 khối thông tin, lịch sử chỉnh sửa | Không |
| Chi tiết: Số thẻ EPC, Tồn kho | Chỉ con số thay đổi |
| Chi tiết: **Danh sách thẻ EPC** | **Có.** Thêm 1 dòng NHÓM, hiện nhiều trạng thái kèm số món |

## 2. Ba con số dễ nhầm

Cùng một sản phẩm Son dưỡng Dove, hệ thống hiện 3 con số khác nhau. Cả 3 đều đúng, vì mỗi số đếm một thứ.

| Con số | Nằm ở đâu | Đếm gì | Ví dụ |
|---|---|---|---|
| Tồn kho | Cả hai trang | Món đang nằm trong kho | 6 |
| Số đơn vị | Trang Sản phẩm | Món còn theo dõi: trong kho và đang ở ngoài | 7 (6 trong kho, 1 đang cho mượn) |
| Số thẻ EPC | Trang Chi tiết sản phẩm | Mọi mã từng gắn, kể cả món đã rời kho hoặc đã tiêu hủy | 18 |

### Ví dụ 1: thêm một nhóm 16 cây son dùng thẻ chung

Nhóm có 3 phân loại, mỗi phân loại có nhiều món ở nhiều tình trạng khác nhau:

| Phân loại | Đã nhập | Đang trong kho | Đã ra ngoài kho |
|---|---|---|---|
| Son hồng | 8: 5 còn nguyên, 3 đã dùng | 5: 3 còn nguyên, 2 đã dùng | 2 tại studio (1 còn nguyên, 1 đã dùng), 1 đang cho mượn |
| Son đỏ | 5: 4 còn nguyên, 1 đã dùng | 3 còn nguyên | 1 đang vận chuyển trả brand, 1 đã tặng (cây đã dùng) |
| Son cam | 3 còn nguyên | 2 còn nguyên | 1 thất lạc |
| **Cộng** | **16** | **10** | **6** |

Ba con số của sản phẩm thay đổi như sau:

| Con số | Trước | Sau | Vì sao |
|---|---|---|---|
| Tồn kho | 6 | 16 | Cộng 10 món đang trong kho |
| Số đơn vị | 7 | 21 | Cộng 14 món còn theo dõi: 10 trong kho, 4 sẽ quay về hoặc đang giao. Không cộng cây đã tặng và cây thất lạc |
| Số thẻ EPC | 18 | 19 | Cả nhóm chỉ có 1 thẻ |

### Ví dụ 2: mỗi việc làm số nào thay đổi

Bắt đầu từ Tồn kho 16, Số đơn vị 21.

| Việc xảy ra | Tồn kho | Số đơn vị |
|---|---|---|
| Mang 2 Son đỏ ra studio | 16 → 14 | 21, không đổi |
| Mang 2 cây đó về kho | 14 → 16 | 21, không đổi |
| Cho mượn 1 Son cam | 16 → 15 | 21, không đổi |
| Người mượn làm mất cây đó, báo thất lạc | 15, không đổi | 21 → 20 |
| Tặng 1 Son hồng đã dùng | 15 → 14 | 20 → 19 |
| Nhập thêm 5 Son cam vào nhóm | 14 → 19 | 19 → 24 |

### Ví dụ 3: đọc nhanh tình hình từ 2 con số

| Số đơn vị | Tồn kho | Nghĩa là |
|---|---|---|
| 5 | 5 | Hàng còn đủ trong kho |
| 5 | 2 | 3 món đang ở ngoài: studio, cho mượn hoặc vận chuyển |
| 5 | 0 | Vẫn còn 5 món nhưng đang ở ngoài hết, muốn dùng phải chờ mang về |
| 0 | 0 | Chưa nhập món nào, hoặc tất cả đã rời kho |

## 3. Trang Sản phẩm

![Trang Sản phẩm](anh/sp-danh-sach.png)

- **Tìm kiếm:** gõ tên, SKU, mã EPC, ID Shopee, thương hiệu hoặc ngành hàng.
- **7 bộ lọc:** trạng thái, thương hiệu, PIC, ngành hàng, nhãn, thiếu thông tin, hết hạn trong vòng bao nhiêu ngày.
- **Bảng có 18 cột:** Tên, Số đơn vị, Tồn kho nằm ngay bên trái. Các cột Shopee, giá, PIC phải kéo ngang mới thấy.
- **Điểm mạnh:** lọc **Thiếu thông tin** giúp tìm nhanh sản phẩm chưa có ảnh, chưa có ID Shopee hoặc chưa có hạn dùng.
- **Điểm yếu:** không lọc được theo kho, và không thấy hạn dùng gần nhất ngay trên bảng.

**Ví dụ dùng bộ lọc:**

| Cần tìm | Cách lọc |
|---|---|
| Son Dove nào đang ở studio | Thương hiệu: Dove; Trạng thái: Tại studio |
| Hàng sắp hết hạn trong 1 tháng | Hết hạn trong vòng: 30 ngày |
| Sản phẩm chưa có ảnh để bổ sung | Thiếu thông tin: Chưa có ảnh |
| Hàng dùng cho event | Nhãn: Event |

**Thẻ chung thay đổi gì:** không thêm cột nào. Số đơn vị và Tồn kho tự cộng món trong nhóm.

## 4. Trang Chi tiết sản phẩm

![Trang Chi tiết sản phẩm](anh/sp-chi-tiet.png)

| Khối | Có gì |
|---|---|
| Đầu trang | Ảnh, tên, giá deal, giá gốc, PIC chính, số thẻ EPC |
| Định danh | Shop ID, Item ID, mã canonical, tên, thương hiệu |
| Ngành hàng & bán | Ngành, danh mục, tên shop, link, giá |
| Phụ trách, lưu kho & tình trạng | PIC chính, đơn vị tính, ghi chú |
| Danh sách thẻ EPC | Từng món: mã, trạng thái, mục đích, còn nguyên hay đã dùng, lần quét gần nhất, người gán |
| Lịch sử chỉnh sửa | Ai sửa gì, giá trị cũ và mới |

- **Điểm mạnh:** nhìn một trang là biết hết các món của một mẫu hàng, và xử lý được từng món ngay tại dòng.
- **Điểm yếu:** món đã rời kho nằm lẫn với món còn trong kho, nên sản phẩm cũ sẽ có danh sách rất dài. Bảng cũng không có cột hạn dùng, muốn xem phải mở từng món.

**Thẻ chung thay đổi gì:** Danh sách thẻ EPC có thêm **1 dòng cho cả nhóm**, mang nhãn NHÓM. Cột Trạng thái thẻ hiện đủ nhãn của các món bên trong kèm số món, ví dụ Trong kho 10, Tại studio 2, Đang cho mượn 1. Cột Trạng thái sản phẩm hiện Còn nguyên và Đã sử dụng kèm số món. Bấm vào dòng thì mở chi tiết của nhóm.

## 5. Ai làm được gì

| Việc | PIC phụ | PIC chính | Quản kho | Admin |
|---|---|---|---|---|
| Xem, tìm, lọc | Có | Có | Có | Có |
| Yêu cầu mượn, thêm đơn vị | Có | Có | Có | Có |
| Sửa thông tin sản phẩm | Không | Có | Có | Có |
| Đăng ký sản phẩm mới | Không | Không | Không thấy nút ở trang này | Có |

Sản phẩm **phải có sẵn** trong hệ thống thì mới nhập hàng được. Người nhận hàng gặp sản phẩm chưa có thì nhờ Quản kho hoặc Admin tạo trước.

## 6. Điểm cần chốt

| Vấn đề | Đề xuất |
|---|---|
| Quy tắc nói Quản kho cũng tạo được sản phẩm, nhưng trang Sản phẩm của Quản kho không có nút Đăng ký sản phẩm | Thêm nút cho Quản kho, hoặc sửa quy tắc thành chỉ Admin |
| Danh sách thẻ EPC trộn món còn trong kho và món đã rời kho | Xếp món còn theo dõi lên trước |
| Danh sách thẻ EPC không có hạn dùng | Thêm cột HSD; với nhóm thì hiện hạn gần nhất |
| Lịch sử chỉnh sửa hiện chữ máy, ví dụ `MONTH` hoặc `2026-12-15T06:52:00.000Z` | Đổi thành "tháng" và "15/12/2026" |

**Tài liệu liên quan:** [Yêu cầu chức năng FR-15](../chi-tiet/02-yeu-cau-chuc-nang.md) · [Quy tắc BR-11, BR-16, BR-29, BR-33](../chi-tiet/03-quy-tac-nghiep-vu.md) · [Hướng dẫn Sản phẩm](../huong-dan/san-pham.md)
