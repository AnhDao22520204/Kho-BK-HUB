# UAT 4 · PIC phụ (PIC phụ A, Kho Lucky)

[← Về UAT](README.md)

| | |
|---|---|
| Người nghiệm thu | PIC phụ A (PIC phụ Kho Lucky) |
| Trang | /staff |
| Mục tiêu | Làm việc tay chân hằng ngày nhanh và đúng: nhận hàng, dán tem, soạn hàng đi live, chuyển studio, nhận hàng về, giao cho mượn. Không làm được việc của PIC chính, Quản kho, Admin |
| Chuẩn bị | Lô 20 món `TEST` có thẻ; máy quét cầm tay; điện thoại; người mượn `TEST` |
| Ký hiệu lịch sử | H1 → H9 xem [bản đồ lịch sử](README.md#2-lịch-sử-lưu-ở-đâu-hiển-thị-ở-đâu) |

---

## UAT-PP-01 · Nhận một lô hàng 20 món và dán tem

| Mức | Bắt buộc |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Quét liên tục 20 thẻ bằng máy cầm tay | 20 mã vào danh sách chờ gán, không mất mã, không trùng |
| 2 | Gán cả 20 thẻ cho cùng 1 sản phẩm, điền thông tin chung một lần | Không phải nhập lại cho từng món |
| 3 | Bấm giờ từ lúc quét đến lúc lưu xong | Ghi lại số phút; mục tiêu dưới 5 phút cho 20 món |
| 4 | Tắt mạng giữa chừng rồi bật lại | Không mất phần đã quét (bản nháp) |
| 5 | Làm lại bước 1, 2 trên điện thoại | Bấm được, chữ đọc được |

**Lịch sử phải thấy:** H1 mỗi món "Đã thêm đơn vị · PIC phụ A" · H3 Nhập mới, tồn trước → sau tăng đúng 20 · H8 lượt quét của máy.

---

## UAT-PP-02 · Nhập hàng trả brand / event không dán tem

| Mức | Bắt buộc · Tự động: PP-10* |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Gắn thẻ → Không thẻ → chọn sản phẩm `TEST`, mục đích **Event**, khu vực, HSD | Hệ thống cấp mã đơn vị; Đơn vị "hàng không thẻ" +1; Tồn kho +1 |
| 2 | Tra cứu bằng mã đơn vị vừa cấp | Ra đúng món |

**Lịch sử phải thấy:** H1 "Đã thêm đơn vị · PIC phụ A" · H3 Nhập mới "Nhận hàng → Kho Lucky".
**Kết quả 14/12/2026 (tự động):** Đạt.

---

## UAT-PP-03 · Soạn hàng đi live, chuyển studio giữa phiên, nhận về

| Mức | Bắt buộc · Tự động: PP-16a, PP-16b, ST-01 → ST-13 (PIC phụ A) |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Mang 1 món `TEST` ra **Stu 3** | Tồn kho −1, Đã xuất chưa về +1 |
| 2 | Giữa phiên, chuyển món sang **Stu 1** (nút sửa trên dòng → Vị trí studio) | Dòng hiện Stu 1; tồn không đổi |
| 3 | Mang về, chọn tình trạng sử dụng | Tồn kho trở lại như trước bước 1 |
| 4 | Mang ra studio một món đang cho mượn hoặc đang trong phiếu vận chuyển | Bị chặn, báo món đang ở đâu |
| 5 | Chuyển tiếp sang **Stu 2** rồi mới mang về (đi đủ 3 studio) | Mỗi lần chuyển tồn không đổi; mang về ghi "Stu 2 → Kho Lucky" |
| 6 | Một món khác đang ở Stu 3: brand lấy luôn, tạo phiếu Trả brand từ studio | Tạo phiếu được, không cần nhắc (chốt 15/12/2026); không ghi "Nhập lại kho" khống |

**Lịch sử phải thấy:** H1 Stu 3 → (chuyển) Stu 1 → Kho Lucky, người PIC phụ A · H6 giữ cả hai chặng · H3 Đi live studio −1, Nhập lại kho +1.
**Kết quả 14/12/2026 (tự động, PIC phụ A):** đi đủ Stu 3 → Stu 1 → Stu 2 → về kho, tồn kho đúng ở mọi bước. Lịch sử chưa ghi rõ studio cũ (G4). Bước 6 không nhắc gì và ghi "Nhập lại kho" khống (G12). Xem UAT-PC-03.

---

## UAT-PP-04 · Giao hàng cho người mượn và nhận trả

| Mức | Bắt buộc · Tự động: PP-17a, PP-18, PP-17b, PP-17c |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Tạo yêu cầu mượn, quét món A | Phiếu Chờ duyệt |
| 2 | PIC phụ A **duyệt** phiếu | Được (chốt 04/12) |
| 3 | Bàn giao: chỉ chọn được món A; người mượn ký | Đang mượn |
| 4 | Nhận trả | Đã trả, tồn +1 |

**Lịch sử phải thấy:** H5 đủ 4 bước, đều ghi PIC phụ A, đúng mã món A · H1 món A có Cho mượn / Đã trả.
**Kết quả 14/12/2026 (tự động):** Luồng chạy hết; bàn giao chọn thẻ của sản phẩm (đúng thiết kế); góp ý chọn sẵn thẻ đã quét lúc yêu cầu (G3).

---

## UAT-PP-05 · Không làm được việc ngoài quyền

| Mức | Bắt buộc · Tự động: PP-02, PP-03, PP-04, PP-05, PP-06, PP-07 |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Mở `/head`, `/panel/config`, `/panel/team`, `/panel/import` | Bị chặn |
| 2 | Mở `/staff/samples/new` (tạo sản phẩm) | Bị chặn |
| 3 | Mở `/panel/samples`, dán link món của Kho Mit | Không thấy hàng kho khác |
| 4 | Mở "Nhân viên của tôi" (`/staff/mine/staff`) | Không vào được hoặc không có nút Thêm |
| 5 | Khoản mượn: chọn nhiều phiếu | Không có nút Xoá |
| 6 | Tiêu hủy một món, thanh lý một món thuộc kho mình | Đều làm được, không cần duyệt; tiêu hủy không bắt buộc ghi lý do (chốt lại 21/12/2026) |
| 7 | Mở `/panel/scans` | Cần chốt: PIC phụ có được xem lượt quét không |

**Kết quả 14/12/2026 (tự động):** Bước 1, 2 đạt. Bước 3 không đạt (18 dòng kho khác, G1). Bước 4 đạt (chốt 15/12/2026: menu không có mục Nhân viên là đủ). Bước 6 đạt: PIC phụ A tiêu hủy được 1 món TEST-AUTO, đúng như chốt 15/12/2026 (RK-03b). Bước 7: vào được.

---

## UAT-PP-06 · Cuối ca: kiểm lại hàng mình đã động vào

| Mức | Nên có · Tự động: PP-24a, PP-24b, PP-24c |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Tồn kho → Nhật ký ra / vào kho, lọc người PIC phụ A, hôm nay | Đúng mọi việc trong ca |
| 2 | So Tổng quan với trang Đơn vị và Tồn kho | Khớp |
| 3 | Xuất studio → tab Đang ở studio | Không còn món nào của ca quên mang về |

**Kết quả 14/12/2026 (tự động):** "Đã xuất, chưa về 0" và "1 chưa về" khác nghĩa, không phải lỗi số liệu. Dòng "1 chưa về" đã chốt bỏ 15/12 (G23).

---

## UAT-PP-07 · Nhận hộp dán thẻ chung bằng app rồi nhập trên web

| Mức | Bắt buộc · App: APP-41 |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | App: quét thẻ trên hộp, chụp 1 ảnh, bấm **Gửi** | Web nhận đúng 1 thẻ đang chờ; tồn kho chưa đổi |
| 2 | Web: mở thẻ đó, chọn **Thẻ chung**, nhập 2 hồng và 1 đỏ, lưu | Nhóm có 3 món; tồn kho +3 |
| 3 | Mở trang nhóm, xem ảnh | Có ảnh vừa chụp trên app |
| 4 | Lấy ra nhiều hơn số đang còn | Bị chặn |

**Lịch sử phải thấy:** H1 "Đã thêm đơn vị · PIC phụ A" · H3 Nhập mới, tăng đúng 3 · H8 lượt quét của máy.

---

## Góp ý cải thiện từ vai PIC phụ

1. **Một nút "Chuyển studio"** riêng, quét thẻ là chuyển, không phải mở hộp sửa chung (G4).
2. Ô "Chọn đơn vị" khi bàn giao nên **chọn sẵn** thẻ đã quét lúc yêu cầu (nếu có), vẫn cho đổi sang thẻ khác của cùng sản phẩm (G3).
3. Ẩn hẳn các trang ngoài quyền khỏi đường dẫn trực tiếp (G1, G6), không chỉ ẩn khỏi menu.
