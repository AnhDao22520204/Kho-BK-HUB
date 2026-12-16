# Phân tích trang Gắn thẻ: Thẻ riêng, Thẻ chung, Không thẻ

Ngày 16/12/2026 · Căn cứ: prototype trang Gắn thẻ và tài liệu Kho BK phiên bản 1.4

## 1. Kết luận

- **Gộp 3 cách vào một form là hợp lý.** Cả 3 đều dùng chung phần chọn sản phẩm và nhận hàng. Khác nhau ở chỗ dán mấy thẻ và nhập thông tin theo món hay theo dòng.
- **Cách chọn:** cần biết đích danh từng món thì dùng Thẻ riêng. Nhiều món nhỏ để chung một hộp thì dùng Thẻ chung. Hàng event, hàng trả brand thì dùng Không thẻ.
- **Chưa nên đưa cho dev làm ngay.** Còn 4 điểm cần chốt trước (mục 6), quan trọng nhất là: một nhóm có được chứa nhiều sản phẩm khác nhau không, và hàng chưa có trong hệ thống thì nhập ở đâu.

## 2. Ba cách khác nhau thế nào

| | Thẻ riêng | Thẻ chung | Không thẻ |
|---|---|---|---|
| Nghĩa là | 1 món = 1 thẻ | 1 nhóm (hộp, túi zip, khay) = 1 thẻ | Không dán thẻ, nhập tay |
| Hợp với | Món cần theo dõi từng cái | Nhiều món nhỏ như son, mi; sản phẩm lớn có món con | Hàng event, hàng trả brand |
| Một lần lưu được | Nhiều thẻ, nhưng các món phải giống nhau | 1 nhóm, nhiều dòng khác nhau | Nhiều dòng khác nhau |
| Hạn dùng, tình trạng | Nhập 1 lần cho mọi thẻ đang quét | Nhập ở từng dòng | Nhập ở từng dòng |
| Bắt buộc nhập | Thẻ, sản phẩm, khu vực, hạn dùng | Thẻ, sản phẩm, khu vực; mỗi dòng: tên phân loại, hạn dùng | Sản phẩm, khu vực; mỗi dòng: hạn dùng |
| Nhãn ở danh sách Đơn vị | EPC | NHÓM | MÃ TẠO |
| Tồn kho đếm theo | Món | Món bên trong, không đếm theo thẻ | Món |
| Biết đích danh từng món | Có | Không, chỉ biết còn mấy món mỗi loại | Có mã, nhưng không quét được |
| Nếu mất thẻ | Ảnh hưởng 1 món | Ảnh hưởng cả nhóm | Không có thẻ để mất |

Ngày nhận cũng bắt buộc ở cả 3 cách, nhưng đã điền sẵn.

## 3. Ví dụ: nhận 20 cặp mi giả

Lô hàng gồm 10 cặp 2mm, 6 cặp 6mm, 3 cặp 8mm và 1 cặp 8mm đã mở hộp. Vậy là 4 loại thông tin khác nhau.

| | Thẻ riêng | Thẻ chung | Không thẻ |
|---|---|---|---|
| Số thẻ phải dán | 20 | 1 | 0 |
| Số lần điền form | 4 | 1 (4 dòng) | 1 (4 dòng) |
| Tồn kho tăng | 20 | 20 | 20 |
| Khi mang 2 cặp ra studio | Quét 2 thẻ | Quét 1 thẻ, chọn loại, nhập số 2 | Chọn tay trong danh sách |

Với lô này, Thẻ chung bớt được 19 thẻ và 3 lần điền form. Đổi lại, người lấy hàng phải **tự nhập đúng loại và số lượng**. Nhập sai thì sổ lệch với hộp mà máy quét không phát hiện được.

## 4. Từng trường hợp

### 4.1. Thẻ riêng

![Form Gắn thẻ, cách Thẻ riêng](anh/rieng-may-tinh.png)

- **Cách làm:** quét một hoặc nhiều thẻ, chọn sản phẩm, điền nhận hàng, tình trạng và hạn dùng, rồi bấm Thêm đơn vị. Quét 3 thẻ thì thành 3 món.
- **Điểm mạnh:** biết rõ món nào đang ở đâu, ai mượn. Xuất và trả chỉ cần quét.
- **Điểm yếu:** tốn thẻ và công dán. Lô có nhiều phân loại hoặc nhiều hạn dùng thì phải chia ra nhiều lần lưu.
- **Trường hợp đặc biệt:** nếu quét trúng thẻ của một nhóm đã có, form tự chuyển sang Thẻ chung để nhập bổ sung.

### 4.2. Thẻ chung

![Form Gắn thẻ, cách Thẻ chung](anh/chung-may-tinh.png)

- **Cách làm:** quét 1 thẻ của nhóm, chọn sản phẩm, thêm từng dòng sản phẩm con, rồi lưu. Quét lại thẻ cũ thì thành nhập bổ sung vào nhóm đó.
- **Mã sản phẩm con** do hệ thống tự sinh. Cùng phân loại thì dùng chung mã: 3 cặp 8mm còn nguyên và 1 cặp 8mm đã mở là 2 dòng, nhưng cùng mã `SP-0302-03`.
- **Điểm mạnh:** ít thẻ, nhập nhanh lô nhiều loại, vẫn giữ được hạn dùng riêng của từng dòng.
- **Điểm yếu:** số trong nhóm chỉ đúng khi mọi người nhập đúng lúc lấy và trả. Nên đếm lại hộp định kỳ.
- **Trên điện thoại** form này dài nhất: với 4 dòng phải cuộn khoảng 4 màn hình, Thẻ riêng khoảng 3 màn hình.

### 4.3. Không thẻ

![Form Gắn thẻ, cách Không thẻ](anh/khong-may-tinh.png)

- **Cách làm:** chọn sản phẩm, nhập các dòng và số lượng, rồi lưu. Tổng số lượng tự cộng từ các dòng.
- **Điểm mạnh:** không tốn thẻ, không cần máy quét.
- **Điểm yếu:** không quét được, nên khi xuất, trả hay kiểm kho đều phải tìm và đếm bằng tay.
- Tên phân loại **không bắt buộc**, khác với Thẻ chung.

## 5. Kết quả chạy thử trên prototype

| Thử | Kết quả | Đánh giá |
|---|---|---|
| Bấm lưu khi còn thiếu ô bắt buộc | Không lưu, báo đúng ô thiếu ở cả 3 cách | Đạt |
| Số lượng 0 hoặc âm (Thẻ chung) | Tự đổi thành 1 | Đạt |
| Ngày không có thật: 31/02/2027 (Thẻ chung) | Không cho lưu | Đạt |
| Đổi qua lại giữa 3 cách | Giữ sản phẩm, khu vực, hạn dùng; **thẻ đã quét bị bỏ**, phải quét lại | Cần biết |
| Hạn dùng đã qua: 01/01/2025 | Thẻ chung hiện cảnh báo, vẫn cho lưu. **Thẻ riêng không cảnh báo gì** | Cần sửa |
| Ngày mở bao bì ở tương lai: 31/12/2028 (Thẻ chung) | Vẫn lưu, không báo | Cần sửa |
| Bỏ trống ô không bắt buộc rồi lưu | Lưu luôn. Tài liệu yêu cầu phải nhắc "Quay lại điền / Vẫn lưu" | Chưa làm |
| Nhập bổ sung một sản phẩm khác vào nhóm son | Vẫn lưu, nhưng danh sách Đơn vị chỉ hiện tên son | Cần chốt |
| Lưu ở Thẻ riêng | Trước đó báo nhầm "Đã nhập 0 món không thẻ" | Đã sửa |

Phần chạy thử này **chỉ làm trên prototype**. Thẻ chung chưa có kết quả test trên hệ thống staging. Việc quét bằng máy thật cũng chưa thử. Trong prototype, Thẻ riêng và Không thẻ chỉ báo đã lưu chứ chưa thêm dòng vào danh sách.

## 6. Cần chốt

| # | Câu hỏi | Vì sao cần chốt | Đề xuất |
|---|---|---|---|
| 1 | Một nhóm có được chứa nhiều **sản phẩm khác nhau** không? | Hiện vẫn nhập được, nhưng danh sách chỉ hiện tên sản phẩm đầu tiên. Người xem không biết trong hộp có món khác | Mỗi nhóm chỉ một sản phẩm; quét nhóm cũ thì khóa ô chọn sản phẩm |
| 2 | Hàng **chưa có trong hệ thống** nhập ở đâu? | Form bắt buộc chọn sản phẩm có sẵn. Tài liệu (BR-16, FR-21) lại cho brand gửi hàng ngoài deal list và nhập tay tên | Trong Không thẻ, cho gõ tên mới và báo Quản kho "sản phẩm chưa rõ" |
| 3 | **Mục đích sử dụng** có bắt buộc không, chọn một hay nhiều? | Tài liệu màn hình ghi bắt buộc, chọn một. Form đang cho bỏ trống và chọn nhiều | Cho chọn nhiều, bắt buộc ít nhất một; sửa lại tài liệu |
| 4 | Món Không thẻ sau này muốn **dán thẻ** thì làm sao? | Hướng dẫn sử dụng đang ghi "chờ chốt" | Thêm nút Gắn thẻ ở dòng của món, giữ nguyên lịch sử |

Nút **Minigame** vẫn còn trong Mục đích sử dụng, dù quà minigame không nhập kho. Điểm này đã ghi ở [ISS-20](../../issues/van-de-mo.md).

## 7. Nên làm gì tiếp

1. Chốt 4 câu ở mục 6.
2. Sửa 2 chỗ kiểm tra ngày: Thẻ riêng cũng phải cảnh báo hàng hết hạn; không cho ngày mở bao bì sau hôm nay.
3. Hỏi trước khi đổi cách gán nếu đã quét thẻ, để người dùng không mất công quét lại.
4. Thử với người dùng thật ở kho: cùng nhập một lô 20 món bằng Thẻ riêng và Thẻ chung, bấm giờ và đếm lỗi. Số lần điền form ở mục 3 là tính theo cách form hoạt động, chưa phải thời gian đo thực tế.

**Tài liệu liên quan:** [Yêu cầu chức năng FR-18 đến FR-21](../chi-tiet/02-yeu-cau-chuc-nang.md) · [Quy tắc BR-13, BR-16, BR-29, BR-33](../chi-tiet/03-quy-tac-nghiep-vu.md) · [Đặc tả màn hình SCR-S03](../chi-tiet/06-man-hinh.md)
