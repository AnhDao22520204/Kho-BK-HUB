# Phân tích trang Gắn thẻ: Thẻ riêng, Thẻ chung, Không thẻ

Ngày 16/12/2026 · Căn cứ: prototype trang Gắn thẻ và tài liệu Kho BK phiên bản 1.4

## 1. Ba cách khác nhau thế nào

| | Thẻ riêng | Thẻ chung | Không thẻ |
|---|---|---|---|
| Nghĩa là | 1 món = 1 thẻ | 1 nhóm (hộp, túi zip, khay) = 1 thẻ | Không dán thẻ, nhập tay |
| Hợp với | Món cần theo dõi từng cái | Nhiều món nhỏ như son, mi; sản phẩm lớn có món con | Hàng event, hàng trả brand |
| Một lần lưu được | Nhiều thẻ, nhưng các món phải giống nhau | 1 nhóm của 1 sản phẩm, nhiều dòng khác nhau | Nhiều dòng khác nhau |
| Hạn dùng, tình trạng | Nhập 1 lần cho mọi thẻ đang quét | Nhập ở từng dòng | Nhập ở từng dòng |
| Bắt buộc nhập | Thẻ, sản phẩm, khu vực, hạn dùng | Thẻ, sản phẩm, khu vực; mỗi dòng: tên phân loại, hạn dùng | Sản phẩm, khu vực; mỗi dòng: hạn dùng |
| Nhãn ở danh sách Đơn vị | EPC | NHÓM | MÃ TẠO |
| Tồn kho đếm theo | Món | Món bên trong, không đếm theo thẻ | Món |
| Biết đích danh từng món | Có | Không, chỉ biết còn mấy món mỗi loại | Có mã, nhưng không quét được |
| Nếu mất thẻ | Ảnh hưởng 1 món | Ảnh hưởng cả nhóm | Không có thẻ để mất |

Ngày nhận cũng bắt buộc ở cả 3 cách, nhưng đã điền sẵn.

## 2. Ví dụ: nhận 20 cặp mi giả

Lô hàng gồm 10 cặp 2mm, 6 cặp 6mm, 3 cặp 8mm và 1 cặp 8mm đã mở hộp. Vậy là 4 loại thông tin khác nhau.

| | Thẻ riêng | Thẻ chung | Không thẻ |
|---|---|---|---|
| Số thẻ phải dán | 20 | 1 | 0 |
| Số lần điền form | 4 | 1 (4 dòng) | 1 (4 dòng) |
| Tồn kho tăng | 20 | 20 | 20 |
| Khi mang 2 cặp ra studio | Quét 2 thẻ | Quét 1 thẻ, chọn loại, nhập số 2 | Chọn tay trong danh sách |

Với lô này, Thẻ chung bớt được 19 thẻ và 3 lần điền form. Đổi lại, người lấy hàng phải **tự nhập đúng loại và số lượng**. Nhập sai thì sổ lệch với hộp mà máy quét không phát hiện được.

## 3. Từng trường hợp

### 3.1. Thẻ riêng

![Form Gắn thẻ, cách Thẻ riêng](anh/rieng-may-tinh.png)

- **Cách làm:** quét một hoặc nhiều thẻ, chọn sản phẩm, điền nhận hàng, tình trạng và hạn dùng, rồi bấm Thêm đơn vị. Quét 3 thẻ thì thành 3 món.
- **Điểm mạnh:** biết rõ món nào đang ở đâu, ai mượn. Xuất và trả chỉ cần quét.
- **Điểm yếu:** tốn thẻ và công dán. Lô có nhiều phân loại hoặc nhiều hạn dùng thì phải chia ra nhiều lần lưu.
- **Trường hợp đặc biệt:** nếu quét trúng thẻ của một nhóm đã có, form tự chuyển sang Thẻ chung để nhập bổ sung.

### 3.2. Thẻ chung

![Form Gắn thẻ, cách Thẻ chung](anh/chung-may-tinh.png)

- **Cách làm:** quét 1 thẻ của nhóm, chọn sản phẩm, thêm từng dòng sản phẩm con, rồi lưu. Quét lại thẻ cũ thì thành nhập bổ sung vào nhóm đó.
- **Mỗi nhóm chỉ chứa một sản phẩm**, ví dụ một hộp chỉ để Son dưỡng Dove, bên trong có nhiều màu. Khi nhập bổ sung, form tự điền sản phẩm của nhóm và khóa ô chọn. Sản phẩm khác phải để hộp khác, thẻ khác.
- **Mã sản phẩm con** do hệ thống tự sinh. Cùng phân loại thì dùng chung mã: 3 cặp 8mm còn nguyên và 1 cặp 8mm đã mở là 2 dòng, nhưng cùng mã `SP-0302-03`.
- **Điểm mạnh:** ít thẻ, nhập nhanh lô nhiều loại, vẫn giữ được hạn dùng riêng của từng dòng.
- **Điểm yếu:** số trong nhóm chỉ đúng khi mọi người nhập đúng lúc lấy và trả. Nên đếm lại hộp định kỳ.
- **Trên điện thoại** form này dài nhất: với 4 dòng phải cuộn khoảng 4 màn hình, Thẻ riêng khoảng 3 màn hình.

### 3.3. Không thẻ

![Form Gắn thẻ, cách Không thẻ](anh/khong-may-tinh.png)

- **Cách làm:** chọn sản phẩm, nhập các dòng và số lượng, rồi lưu. Tổng số lượng tự cộng từ các dòng.
- **Điểm mạnh:** không tốn thẻ, không cần máy quét.
- **Điểm yếu:** không quét được, nên khi xuất, trả hay kiểm kho đều phải tìm và đếm bằng tay.
- Tên phân loại **không bắt buộc**, khác với Thẻ chung.

**Tài liệu liên quan:** [Yêu cầu chức năng FR-18 đến FR-21](../chi-tiet/02-yeu-cau-chuc-nang.md) · [Quy tắc BR-13, BR-16, BR-29, BR-33](../chi-tiet/03-quy-tac-nghiep-vu.md) · [Đặc tả màn hình SCR-S03](../chi-tiet/06-man-hinh.md)
