# Phân tích trang Đơn vị và Chi tiết đơn vị

Ngày 16/12/2026 · Căn cứ: bản chụp hệ thống ngày 15/12, prototype và tài liệu Kho BK phiên bản 1.4

## 1. Hai trang này để làm gì

| | Trang Đơn vị | Trang Chi tiết đơn vị |
|---|---|---|
| Trả lời câu hỏi | Kho đang theo dõi những món nào, ở trạng thái gì? | Món này là gì, đang ở đâu, đã đi qua những đâu? |
| Mỗi dòng là | 1 món, hoặc 1 nhóm nếu dùng thẻ chung | Không phải bảng, cả trang nói về 1 món hoặc 1 nhóm |
| Việc thường làm | Tìm, lọc, chọn nhiều dòng để xử lý một lượt | Xem lịch sử, sửa thông tin, xử lý riêng món đó |
| Vào bằng cách | Menu Đơn vị | Bấm vào một dòng, hoặc quét thẻ |

## 2. Ba loại dòng

Bộ lọc đầu trang dùng đúng 3 tên của form Gắn thẻ: **Tất cả, Thẻ riêng, Thẻ chung, Không thẻ**. Mỗi dòng chỉ thuộc một tab, nên cộng 3 tab lại bằng Tất cả.

| | Thẻ riêng | Thẻ chung | Không thẻ |
|---|---|---|---|
| Nhãn trên dòng | EPC | NHÓM | MÃ TẠO |
| 1 dòng là | 1 món | 1 nhóm, gồm nhiều món | 1 món |
| Trạng thái | 1 nhãn | Đủ nhãn của các món bên trong, kèm số món | 1 nhãn |
| Quét được bằng máy | Có | Có, quét ra nhóm rồi chọn món | Không |
| Số dòng trong bản mẫu | 2 | 1 | 18 |

### Ví dụ 1: cùng 16 cây son, 3 cách gắn thẻ ra 3 kiểu danh sách

| | Thẻ riêng | Thẻ chung | Không thẻ |
|---|---|---|---|
| Số dòng ở trang Đơn vị | 16 | 1 | 16 |
| Số thẻ dùng | 16 | 1 | 0 |
| Tồn kho | 16 | 16 | 16 |
| Muốn biết cây nào đang ở studio | Xem đúng dòng của cây đó | Mở nhóm, xem loại nào, mấy cây | Xem dòng có mã tạo |

## 3. Trang Đơn vị

![Trang Đơn vị](anh/dv-danh-sach.png)

- **Tìm kiếm:** dán mã EPC hoặc gõ tên sản phẩm.
- **Bộ lọc:** trạng thái, tình trạng sử dụng, thương hiệu, kho, vị trí studio, ngành hàng, nhãn, hạn dùng, lâu chưa quét, ngày thêm.
- **Làm nhiều dòng một lượt:** tick các dòng rồi bấm Gỡ, Báo thất lạc, Tiêu hủy, Báo đã tìm thấy, Hoàn về kho, Xuất hoặc Trả về kho.
- **Điểm mạnh:** có ô lọc **Chưa quét trong … ngày** để tìm món có thể đã thất lạc.
- **Điểm yếu:** bảng có 30 cột nên phải kéo ngang nhiều, hạn dùng nằm ở cột thứ 21. Cột PIC chính xuất hiện 2 lần.

### 12 trạng thái của một món

| Nhóm nghĩa | Trạng thái | Có tính vào tồn kho |
|---|---|---|
| Ở trong kho | Trong kho, Chờ xuất kho | Có |
| Ở ngoài, sẽ quay về | Đang vận chuyển, Tại studio, Đang live, Đang cho mượn | Không |
| Không còn nữa | Thất lạc, Đã tiêu hủy | Không |
| Rời hẳn | Đã rời kho; kèm lý do Trả brand, Tặng / tiêu hao, Thanh lý | Không |

### Ví dụ 2: một nhóm có nhiều món, nhiều tình trạng

Nhóm son trong bản mẫu đã nhập 16 cây:

| Phân loại | Đã nhập | Đang trong kho | Đã ra ngoài kho |
|---|---|---|---|
| Son hồng | 8: 5 còn nguyên, 3 đã dùng | 5: 3 còn nguyên, 2 đã dùng | 2 tại studio (1 còn nguyên, 1 đã dùng), 1 đang cho mượn |
| Son đỏ | 5: 4 còn nguyên, 1 đã dùng | 3 còn nguyên | 1 đang vận chuyển trả brand, 1 đã tặng (cây đã dùng) |
| Son cam | 3 còn nguyên | 2 còn nguyên | 1 thất lạc |
| **Cộng** | **16** | **10** | **6** |

Nên dòng của nhóm ở trang Đơn vị hiện 6 nhãn: Trong kho 10, Đang vận chuyển 1, Tại studio 2, Đang cho mượn 1, Thất lạc 1, Đã rời kho · Tặng / tiêu hao 1. Cộng lại vừa đủ 16.

### Ví dụ 3: đi theo một cây Son hồng

| Bước | Việc xảy ra | Trạng thái | Tồn kho của nhóm |
|---|---|---|---|
| 1 | Nhập kho 16 cây | Trong kho | 16 |
| 2 | Mang cây này ra Stu 2 | Tại studio | 15 |
| 3 | Lên live | Đang live | 15 |
| 4 | Mang về, đã mở ra dùng | Trong kho, chuyển từ còn nguyên sang đã dùng | 16 |
| 5 | Tặng cho người xem | Đã rời kho · Tặng / tiêu hao | 15 |

## 4. Trang Chi tiết đơn vị

### 4.1. Một món (thẻ riêng hoặc không thẻ)

![Chi tiết một món](anh/dv-chi-tiet-mon.png)

Từ trên xuống: khối đen có mã EPC và trạng thái, tên và hạn dùng, 3 khối thông tin, lịch sử thẻ, các thẻ cùng sản phẩm, rồi tới phiếu mượn, studio và vận chuyển.

Nút thao tác thay đổi theo trạng thái:

| Món đang | Làm được |
|---|---|
| Trong kho | Báo thất lạc, Tiêu hủy, Xuất kho |
| Đang cho mượn | Nhận trả về kho, Báo thất lạc |
| Đã rời kho | Hoàn về kho |
| Đã tiêu hủy | PIC không còn thao tác nào |

### 4.2. Một nhóm (thẻ chung)

![Chi tiết một nhóm](anh/dv-chi-tiet-nhom.png)

Cùng bố cục với một món, chỉ thêm khối **Sản phẩm con**:

- **Đang có:** mỗi loại còn mấy món, nguyên seal hay đã dùng, bao nhiêu món ngoài kho và ai đang giữ.
- **Đợt nhập:** hạn dùng và số còn lại, tách theo từng hạn dùng và tình trạng.

![Khối Sản phẩm con, tab Đang có](anh/dv-san-pham-con.png)

**Cách đọc dòng Son hồng:** trong kho còn 5 cây, gồm 3 nguyên seal và 2 đã dùng. Ngoài kho có 3 cây: 2 ở Stu 2, 1 do Người mượn A giữ. Cột Nguyên seal và Đã dùng chỉ đếm hàng **đang trong kho**.

### Ví dụ 4: cùng một phân loại nhưng khác hạn dùng

8 cây Son hồng có 3 kiểu khác nhau, nên tab Đợt nhập tách thành 3 dòng:

| Kiểu | Đã nhập | Hạn dùng | Còn trong kho |
|---|---|---|---|
| Nguyên seal | 2 | 30/06/2027 | 0 |
| Nguyên seal | 3 | 31/12/2027 | 3 |
| Đã dùng thử, mở ngày 01/12/2026, dùng được 6 tháng sau mở | 3 | 01/06/2027 | 2 |

- Khi cần lấy 2 cây nguyên seal, hệ thống lấy 2 cây **hết hạn sớm nhất** (30/06/2027) trước. Vì vậy dòng đầu còn 0.
- Cây đã mở ghi hạn gốc 31/12/2027, nhưng chỉ dùng được tới 01/06/2027 vì tính theo ngày mở cộng 6 tháng.

![Khối Sản phẩm con, tab Đợt nhập](anh/dv-dot-nhap.png)

### Ví dụ 5: mang về thiếu

Mang 2 cây ra Stu 2, hôm sau chỉ mang về 1 cây đã dùng.

| | Trước khi mang về | Sau khi mang về 1 cây |
|---|---|---|
| Trong kho | 10 | 11 |
| Tại studio | 2 | 1 |
| Phiếu xuất studio | Đang ở studio | Đã trả một phần |

Cây còn lại vẫn nằm ở phiếu. Nếu tìm không ra thì bấm Báo thất lạc ngay trong phiếu, hệ thống chỉ trừ đúng 1 cây.

### Ví dụ 6: cùng một loại nhưng nhiều tình trạng

Hộp son còn 17 cây, có cây nguyên seal, cây móp hộp, cây đã mở, cây đã thử. Khi tạo phiếu xuất, mỗi tình trạng là **một dòng riêng**, kèm ghi chú, để chọn đúng cây cần lấy.

![Chọn món theo từng tình trạng khi tạo phiếu xuất](anh/dv-chon-tinh-trang.png)

| Cần gì | Chọn dòng nào |
|---|---|
| Lên live, cần hàng đẹp | Son hồng, Nguyên seal |
| Thoa thử màu trên da | Son hồng, Đã dùng thử (Đã thử màu) |
| Tặng cho nhân viên | Son hồng, Móp / xước vỏ hộp (Móp góc hộp) |
| Thanh lý | Son cam, Hư hỏng (Gãy thân son) |

Một cây có thể có nhiều tình trạng cùng lúc, ví dụ Son đỏ vừa Đã dùng thử vừa Thiếu phụ kiện (Mất nắp). Các tình trạng đó nằm chung trên một dòng.

### Một món và một nhóm khác nhau chỗ nào

| | Một món | Một nhóm |
|---|---|---|
| Hạn dùng | 1 ngày | Hạn gần nhất; xem đủ ở từng sản phẩm con |
| Ngày mở bao bì, hạn sau mở | 1 giá trị | Theo từng sản phẩm con |
| Biết đích danh món nào đang ở ngoài | Có | Không, chỉ biết loại nào, mấy món |
| Số có thể lệch với thực tế | Ít, vì quét từng món | Dễ hơn, vì người lấy tự nhập số |

## 5. Ai làm được gì

| Việc | PIC phụ | PIC chính | Quản kho | Admin |
|---|---|---|---|---|
| Xem, tìm, lọc | Có | Có | Có | Có |
| Gắn thẻ | Có | Có | Có | Có |
| Báo thất lạc, tiêu hủy, xuất kho | Có | Có | Có | Có |
| Gỡ đơn vị (trong menu ba chấm) | Không | Không | Có | Có |

## 6. Điểm cần chốt

| Vấn đề | Đề xuất |
|---|---|
| Tick một nhóm rồi bấm Báo thất lạc hoặc Tiêu hủy thì áp dụng cho cả nhóm hay vài món? | Mở hộp hỏi sản phẩm con nào, mấy món. Không áp dụng cả nhóm ngay |
| Lọc theo trạng thái thì nhóm hiện khi nào? | Hiện nhóm nếu có ít nhất 1 món ở trạng thái đó |
| Ở vai trò PIC, địa chỉ danh sách chung vẫn hiện món của kho khác, trong khi quy tắc chỉ cho PIC xem kho mình | Dev kiểm tra lại quyền xem |
| Bảng có 30 cột, PIC chính bị lặp | Bỏ cột lặp, đưa HSD lên gần cột Trạng thái |
| Nhóm dễ lệch số so với thực tế | Đếm lại nhóm định kỳ |

**Tài liệu liên quan:** [Yêu cầu chức năng FR-17 đến FR-21](../chi-tiet/02-yeu-cau-chuc-nang.md) · [Quy tắc BR-01, BR-13, BR-22, BR-29, BR-33](../chi-tiet/03-quy-tac-nghiep-vu.md) · [Hướng dẫn Đơn vị](../huong-dan/don-vi.md)
