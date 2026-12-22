# Phân tích trang Đơn vị và Chi tiết đơn vị

Ngày 16/12/2026 · Căn cứ: bản chụp hệ thống ngày 15/12 và prototype

## 1. Tóm tắt

Bài này chỉ nói phần **thêm hoặc đổi** khi dùng thẻ chung. Phần không nhắc tới là giữ nguyên.

| Trang | Thêm / đổi |
|---|---|
| Đơn vị | Thêm dòng NHÓM |
| Đơn vị | Bộ lọc từ 3 tab thành 4 tab |
| Đơn vị | Bỏ nút Nhập hàng không thẻ, vì form Gắn thẻ đã có lựa chọn Không thẻ |
| Chi tiết đơn vị | Hiện nhiều trạng thái kèm số món |
| Chi tiết đơn vị | Thêm khối Sản phẩm con |
| Chi tiết đơn vị | Nút ⋯ cho chọn món nào, mấy món |
| Chi tiết đơn vị | Nút Sửa thông tin: tình trạng và hạn sửa theo từng sản phẩm con |
| Đơn vị | Nhóm còn món thì không cho gỡ thẻ |

## 2. Trang Đơn vị

![Trang Đơn vị có thêm dòng NHÓM và 4 tab](anh/dv-danh-sach.png)

**Dòng NHÓM:** cả nhóm là 1 dòng. Cột Trạng thái hiện đủ nhãn của các món bên trong, kèm số món.

**Bộ lọc:** tên tab giống 3 nút ở form Gắn thẻ.

| Trước | Sau |
|---|---|
| Tất cả, Có thẻ, Không thẻ | Tất cả, **Thẻ riêng**, **Thẻ chung**, Không thẻ |

## 3. Trang Chi tiết đơn vị

### 3.1. Khối Sản phẩm con

![Khối Sản phẩm con](anh/dv-san-pham-con.png)

Khối này cho biết mỗi loại còn mấy món, nguyên seal hay đã dùng, món nào đang ở ngoài và ai giữ.

**Ví dụ:** nhóm đã nhập 16 cây son.

| Phân loại | Đã nhập | Đang trong kho | Đã ra ngoài kho |
|---|---|---|---|
| Son hồng | 8: 5 nguyên seal, 3 đã dùng | 5: 3 nguyên seal, 2 đã dùng | 2 tại studio, 1 đang cho mượn |
| Son đỏ | 5: 4 nguyên seal, 1 đã dùng | 3 nguyên seal | 1 đang vận chuyển, 1 đã tặng |
| Son cam | 3 nguyên seal | 2 nguyên seal | 1 thất lạc |
| **Cộng** | **16** | **10** | **6** |

Món chỉ móp hoặc xước vỏ hộp vẫn tính là nguyên seal, vì chưa bóc.

Tab **Đợt nhập** tách cùng một loại theo hạn dùng và tình trạng. Ví dụ 8 cây Son hồng thành 5 dòng:

| Tình trạng | Đã nhập | Dùng được đến | Còn trong kho |
|---|---|---|---|
| Nguyên seal | 2 | 30/06/2027 | 0 |
| Nguyên seal | 2 | 31/12/2027 | 2 |
| Móp / xước vỏ hộp | 1 | 31/12/2027 | 1 |
| Đã dùng thử, mở ngày 01/12/2026, dùng trong 6 tháng | 2 | 01/06/2027 | 1 |
| Đã mở seal, mở ngày 01/12/2026, dùng trong 6 tháng | 1 | 01/06/2027 | 1 |

### 3.2. Nút ⋯ để thao tác

Muốn xử lý món trong nhóm thì bấm vào dòng NHÓM, rồi bấm nút **⋯** ở góc trên. Tên thao tác giống hệ thống. Điểm khác là hệ thống hỏi **món nào, mấy món**, vì nhóm có nhiều món ở nhiều trạng thái.

![Báo thất lạc 1 cây trong nhóm](anh/dv-thao-tac.png)

| Thao tác | Áp dụng cho món đang |
|---|---|
| Nhận trả về kho | Tại studio, Đang live, Đang cho mượn |
| Báo thất lạc | Trong kho, Tại studio, Đang live, Đang cho mượn |
| Báo đã tìm thấy | Thất lạc |
| Tiêu hủy, Xuất kho | Trong kho |
| Hoàn về kho | Đã rời kho |

Không có món phù hợp thì thao tác đó không hiện.

**Ví dụ:** mất 1 cây Son hồng ở Stu 2. Bấm ⋯, chọn Báo thất lạc, nhập 1 ở dòng Son hồng đang ở Stu 2.

| | Trước | Sau |
|---|---|---|
| Trong kho | 10 | 10 |
| Tại studio | 2 | 1 |
| Thất lạc | 1 | 2 |

### 3.3. Nút Sửa thông tin

Nút nằm cạnh nút ⋯, mở form Sửa giống hệ thống. Điểm khác là Tình trạng và Hạn dùng nằm ở **từng dòng Sản phẩm con**, vì mỗi loại một khác.

| Phần | Sửa được |
|---|---|
| Chung cả nhóm | Ngày nhận, mã vận đơn, mục đích sử dụng, khu vực, ghi chú |
| Từng sản phẩm con | Tên phân loại, ảnh, tình trạng, ghi chú tình trạng, HSD, ngày mở, PAO |
| Không sửa ở đây | Số lượng: chỉ đổi khi nhập, xuất, báo thất lạc, tiêu hủy |

Form chỉ liệt kê món đang trong kho. Nhóm nhập nhiều đợt thì không sửa Ngày nhận, vì mỗi đợt một ngày.

**Ví dụ:** nhập nhầm hạn của 2 cây Son hồng nguyên seal. Bấm Sửa thông tin, đổi HSD từ 31/12/2027 thành 31/01/2028 rồi Lưu. Lịch sử thẻ ghi lại hạn cũ và hạn mới.

### 3.4. Gỡ thẻ của nhóm

Đã chốt 16/12: **nhóm còn món thì không cho gỡ thẻ**, vì gỡ xong thì các món bên trong không còn mã nào để quét hay tìm lại.

**Ví dụ:** nhóm còn 10 cây trong kho và 4 cây ở ngoài. Bấm Gỡ thì hệ thống báo nhóm còn 14 món và không gỡ. Phải xử lý hết 14 cây trước.

## 4. Điểm cần chốt

| Vấn đề | Đề xuất |
|---|---|
| Lọc theo trạng thái thì nhóm hiện khi nào | Hiện nếu có ít nhất 1 món ở trạng thái đó |
| Dòng có 3 cây mà chỉ 1 cây bị móp thì sửa thế nào | Cho tách dòng: 2 cây còn nguyên, 1 cây móp, tổng vẫn 3. Hiện form chỉ sửa được cả dòng |

**Tài liệu liên quan:** [Quy tắc BR-13, BR-29, BR-33](../chi-tiet/03-quy-tac-nghiep-vu.md) · [Hướng dẫn nhập kho](../huong-dan/so-tay-flow.md#phan-2)
