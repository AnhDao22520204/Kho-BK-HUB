# Phân tích lấy hàng từ nhóm: xuất studio, chuyển và trả, mượn, vận chuyển, xuất kho

Ngày 17/12/2026 · Căn cứ: prototype phần Thẻ chung và tài liệu Kho BK phiên bản 1.4

## 1. Tóm tắt

Bài này chỉ nói phần **thêm hoặc đổi** khi lấy hàng từ một nhóm dùng thẻ chung. Phần không nhắc tới là giữ nguyên.

Điểm khác lớn nhất: với thẻ riêng, quét thẻ là biết ngay món nào. Với thẻ chung, quét thẻ chỉ biết **nhóm nào**, nên phải chọn thêm **món nào, mấy món**.

| Việc | Kho bị trừ khi nào | Hàng có về lại không |
|---|---|---|
| Xuất studio | Ngay khi bấm Mang ra | Có, bấm Mang về kho ở phiếu |
| Chuyển studio | Không trừ, chỉ đổi chỗ | Có, vẫn ở phiếu cũ |
| Cho mượn | Khi bấm Duyệt và bàn giao | Có, bấm Nhập lại kho ở phiếu |
| Vận chuyển | Ngay khi tạo phiếu | Có thể, bấm Nhập lại kho ở phiếu |
| Xuất kho | Ngay khi bấm Xuất | Không có phiếu để trả |

Ở cả 5 việc, **thẻ luôn ở lại nhóm**. Người lấy hàng chỉ cầm món đi.

## 2. Xuất studio từ nhóm

![Bảng chọn món sau khi quét thẻ nhóm](anh/xs-chon-mon.png)

**Cách làm:** quét thẻ nhóm, nhập số ở cột Lấy ra, chọn vị trí studio, bấm Mang ra.

**Phần thêm so với thẻ riêng:** bảng chọn món. Mỗi phân loại một tên, mỗi tình trạng một dòng, vì lấy cây nguyên seal khác với lấy cây đã dùng thử.

**Ví dụ:** nhóm còn 17 cây. Lấy 2 Son hồng nguyên seal và 1 Son hồng đã dùng thử.

| | Trước | Lấy ra | Sau |
|---|---|---|---|
| Son hồng, nguyên seal | 5 | 2 | 3 |
| Son hồng, đã dùng thử | 2 | 1 | 1 |
| Các dòng khác | 10 | 0 | 10 |
| **Cả nhóm** | **17** | **3** | **14** |

**Quy tắc:**

- Không nhập được quá số đang còn.
- Cùng loại, cùng tình trạng mà khác hạn dùng thì hệ thống trừ đợt **hết hạn sớm nhất trước**.

**Cần lưu ý:** bảng chưa hiện hạn dùng. Ví dụ hệ thống trừ đợt hạn 30/06/2027, nhưng người lấy có thể cầm nhầm cây hạn 31/12/2027 mà không biết.

## 3. Phiếu xuất: chuyển và trả

Mỗi lần mang ra có một phiếu. Phiếu trả lời: còn mấy món ở ngoài, đang ở studio nào.

### 3.1. Ví dụ từ lúc xuất đến lúc trả

Nhóm có 10 cây son, mang 2 Son đỏ nguyên seal ra Stu 2.

| Bước | Trong kho | Stu 2 | Stu 3 |
|---|---|---|---|
| Ban đầu | 10 | 0 | 0 |
| Mang 2 cây ra Stu 2 | 8 | 2 | 0 |
| Chuyển 1 cây sang Stu 3 | 8 | 1 | 1 |
| Trả đủ 2 cây | 10 | 0 | 0 |

Trả xong vẫn là 10 cây, nhưng giờ là **9 nguyên seal và 1 đã dùng**.

### 3.2. Ba nút trên phiếu

| Nút | Dùng khi | Kho thay đổi |
|---|---|---|
| Sửa | Chuyển một phần hoặc tất cả sang studio khác | Không |
| Mang về kho | Hàng về, đủ hoặc thiếu đều được | Cộng đúng số món về |
| Báo thất lạc | Mất món ở studio, phải ghi lý do | Không cộng lại, món mất được trừ khỏi phiếu |

### 3.3. Khi trả hàng

![Hộp Mang về kho](anh/px-mang-ve.png)

- Đếm riêng **Nguyên seal** và **Đã dùng** cho từng loại, từng studio.
- **Phải quét lại thẻ nhóm** mới bấm được Mang về, để không bỏ nhầm sang hộp khác.
- Món mang đi còn nguyên, về đã dùng thì hiện thêm ô **Ngày mở** và **PAO** để tính hạn mới.
- Về thiếu thì phiếu chưa đóng. Ví dụ mang 2 về 1, phiếu vẫn giữ 1 cây chưa về.

**Cần lưu ý:** lúc xuất có 6 tình trạng, lúc trả chỉ có 2 (nguyên seal, đã dùng). Cây về bị gãy hoặc mất nắp phải ghi vào ô Ghi chú, chưa chọn được Hư hỏng hay Thiếu phụ kiện.

## 4. Mượn, vận chuyển, xuất kho

Cả ba dùng **cùng bảng chọn món** như Xuất studio. Khác nhau ở thông tin phải điền và lúc trừ kho.

| | Khoản mượn | Vận chuyển | Xuất kho |
|---|---|---|---|
| Dùng khi | Cho KOC, KOL, host mượn | Gửi hàng qua bên giao | Hàng rời kho ngay, không cần giao |
| Phải điền | Người mượn | Lý do, tên người nhận | Lý do |
| Bước duyệt | Có | Không | Không |
| Có phiếu theo dõi | Có | Có | Không, chỉ có trong lịch sử nhóm |

### 4.1. Khoản mượn

![Phiếu mượn đang chờ duyệt](anh/muon-cho-duyet.png)

Gửi yêu cầu thì kho **chưa trừ**. Bấm Duyệt và bàn giao mới trừ.

**Ví dụ:** nhóm còn 10 cây, KOC xin mượn 2 cây.

| Bước | Trong kho |
|---|---|
| Gửi yêu cầu | 10 |
| Duyệt và bàn giao | 8 |
| Trả đủ | 10 |

**Cần lưu ý:** yêu cầu chờ duyệt không giữ chỗ. Nhóm còn 3 Son đỏ, hai người cùng xin 2 cây thì cả hai đều gửi được. Duyệt người thứ nhất xong còn 1 cây, duyệt người thứ hai hệ thống báo "Không đủ Son đỏ trong nhóm".

### 4.2. Vận chuyển

Tạo phiếu xong, món chuyển sang **Đang giao** và kho trừ ngay. Nếu hàng quay về thì bấm Nhập lại kho ở phiếu.

**Cần lưu ý:** chỗ này đang khác hệ thống. Phiếu của thẻ riêng đi qua bước **Đang chuẩn bị**, chụp ảnh gửi shipper rồi mới bấm Giao cho vận chuyển. Phiếu của nhóm trong prototype đang bỏ qua bước này.

### 4.3. Xuất kho

Dùng khi hàng đi luôn. Có 4 lý do: Trả brand, Tặng / tiêu hao, Thanh lý, Xuất kho (lý do khác).

Không có phiếu để trả hàng. Nếu hàng quay về hoặc bấm nhầm, vào chi tiết nhóm, bấm nút ⋯ rồi chọn **Hoàn về kho**.

**Cần lưu ý:** màn Xuất kho đang ghi "Không thể hoàn tác", dễ hiểu nhầm là không có cách nào đưa hàng về.

## 5. Các điểm cần chốt

| # | Câu hỏi | Đề xuất |
|---|---|---|
| 1 | Có hiện hạn dùng ở bảng chọn món không? | Có, để cầm đúng cây mà hệ thống trừ |
| 2 | Lúc trả có cho chọn đủ 6 tình trạng không? | Có, để cây hư hỏng không lẫn với cây đã dùng |
| 3 | Yêu cầu mượn chờ duyệt có giữ chỗ không? | Chưa cần, nhưng nên báo "còn 3, đang chờ duyệt 2" |
| 4 | Vận chuyển từ nhóm có qua bước Đang chuẩn bị không? | Có, giống thẻ riêng, vì ảnh gửi shipper là bắt buộc |

**Tài liệu liên quan:** [Yêu cầu chức năng FR-24 đến FR-34](../chi-tiet/02-yeu-cau-chuc-nang.md) · [Quy tắc BR-23, BR-29, BR-30, BR-33](../chi-tiet/03-quy-tac-nghiep-vu.md) · [Phân tích trang Gắn thẻ](gan-the-3-truong-hop.md) · [Phân tích trang Đơn vị](don-vi.md)
