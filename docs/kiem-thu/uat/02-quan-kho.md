# UAT 2 · Quản kho (Quản kho A, cả 3 kho)

[← Về UAT](README.md)

| | |
|---|---|
| Người nghiệm thu | Quản kho A (Quản kho) |
| Trang | /head |
| Mục tiêu | Mỗi sáng nhìn một màn là biết cả 3 kho đang ra sao; duyệt yêu cầu; xử lý cảnh báo; truy ra ai làm gì khi có chênh lệch; ra báo cáo cuối tháng |
| Chuẩn bị | Lucky và PIC phụ A làm song song UAT-PC-03, UAT-PC-05 để Quản kho A xem chéo |
| Ký hiệu lịch sử | H1 → H9 xem [bản đồ lịch sử](README.md#2-lịch-sử-lưu-ở-đâu-hiển-thị-ở-đâu) |

---

## UAT-QK-01 · Đầu ngày: số liệu 3 kho đúng và khớp nhau

| Mức | Bắt buộc · Tự động: QK-08, QK-09, QK-38 |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Tổng quan: ghi Hàng đang quản lý (Thẻ riêng, Thẻ chung, Không thẻ), Trong kho, Đang ở studio, Đang mượn, Đang vận chuyển, Sắp hết hạn, Lưu kho lâu | — |
| 2 | So từng số với trang Tồn kho, Xuất studio, Khoản mượn, Vận chuyển | Bằng nhau |
| 3 | Lọc theo từng kho (Lucky, Min, Mit) | Tổng 3 kho bằng số "tất cả" |
| 4 | Đối soát tồn | Tồn đầu + Nhập − Xuất = Tồn cuối |

**Kết quả 14/12/2026 (tự động):** Bước 4 đạt. Bước 2 không đạt: Trong kho 7 ≠ 6 (G2).

---

## UAT-QK-02 · Theo dõi hàng ra studio và luân chuyển giữa các studio

| Mức | Bắt buộc |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Khi Lucky mang 2 món ra Stu 3 (UAT-PC-03 bước 1) | Quản kho A thấy ngay ở Cần chú ý → Đang ở studio và Xuất studio |
| 2 | Khi Lucky chuyển 1 món sang Stu 1 | Quản kho A thấy vị trí mới; lọc theo Stu 1 ra đúng món |
| 3 | Hỏi "món này đã qua những studio nào hôm nay?" | Trả lời được từ lịch sử món, không phải hỏi Lucky |
| 4 | Món quá hạn mang về | Hiện ở Quá hạn, có người mang và vị trí cuối |

**Lịch sử phải thấy:** H1 đủ từng chặng · H6 không bị ghi đè.
**Ghi nhận 14/12/2026:** bước 3 chưa làm được trọn: lịch sử không ghi "từ studio nào" và hồ sơ xuất studio chỉ còn vị trí cuối (G4).

---

## UAT-QK-03 · Duyệt yêu cầu mượn

| Mức | Bắt buộc |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Người mượn gửi yêu cầu qua link | Quản kho A nhận thông báo (H9) |
| 2 | Duyệt một phiếu, từ chối một phiếu (ghi lý do) | Trạng thái đổi; món của phiếu bị từ chối được thả ra |
| 3 | Quản kho A và Lucky cùng bấm duyệt một phiếu | Chỉ một lần duyệt có hiệu lực |
| 4 | Phiếu đã quá hạn trả mà vẫn chờ duyệt | Hệ thống cảnh báo hoặc chặn |

**Lịch sử phải thấy:** H5 "Đã duyệt / Từ chối bởi Quản kho A" · H4 `loans · approve`.

---

## UAT-QK-04 · Xử lý cảnh báo cận date và lưu kho lâu

| Mức | Bắt buộc |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Cần chú ý → Sắp hết hạn | Đúng các món trong mốc cận date |
| 2 | Lưu kho lâu: màu cam (3 tháng), đỏ (9 tháng), nhắc 1 năm | Đúng mốc |
| 3 | Giao PIC chính quyết trả brand; PIC chính hoặc PIC phụ thanh lý | Theo FR-37 |
| 4 | Thông báo 8 giờ sáng | Nhận một lần mỗi món, không lặp mỗi ngày (G thấp: hiện lặp) |
| 5 | Món đã mở bao bì có thời hạn sau mở (PAO) | Cảnh báo theo ngày mở + PAO, kể cả khi HSD còn xa |

**Kết quả 14/12/2026 (tự động, CB-01 → CB-13 trong [kịch bản PIC chính](../03-pic-chinh.md#6b-cảnh-báo-cận-date-ngày-mở-bao-bì-thời-hạn-sau-mở-lưu-kho-lâu)):** Bước 1 và 5 đạt (còn 20 ngày, hết hạn 1 ngày trước, sau mở + PAO đều cảnh báo đúng). Bước 2 cần xem: Lưu kho lâu đếm theo lần cuối món về kệ, không theo ngày nhận (G17); chưa có mốc 1 năm (G11). Không xoá được ngày mở bao bì (G18).

---

## UAT-QK-05 · Khi có chênh lệch: truy ra ai làm gì

| Mức | Bắt buộc |
|---|---|

Tình huống: kiểm kê thấy thiếu 1 món `TEST`.

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Tra cứu EPC món đó | Thấy trạng thái và vị trí cuối |
| 2 | Đọc Lịch sử thẻ (H1) | Biết lần cuối ai động vào, làm gì, lúc nào |
| 3 | Tồn kho → Nhật ký ra / vào kho (H3), lọc theo sản phẩm | Thấy lần xuất cuối, từ → đến, người làm |
| 4 | Nhật ký thao tác (H4), lọc theo người | Đối chiếu được |
| 5 | Mở phiếu liên quan (mượn H5 / studio H6 / vận chuyển H7) | Có ảnh, chữ ký nếu đã chụp |

**Kết quả mong đợi tổng:** trả lời được "món đang ở đâu, ai giữ" trong dưới 2 phút, không phải hỏi ai.

---

## UAT-QK-06 · Báo cáo tháng / quý

| Mức | Nên có |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Tồn kho → biểu đồ theo Tháng, Quý | Số mỗi kỳ khớp nhật ký ra / vào kho |
| 2 | Xuất Excel | File mở được, đủ cột, đúng số |
| 3 | Lịch sử thẻ của món đi lại nhiều lần | Đọc được (hiện 10 dòng / trang, không lọc: G10) |

---

## UAT-QK-07 · Phạm vi quyền của Quản kho

| Mức | Bắt buộc · Tự động: QK-03 |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Mở `/panel/config`, `/panel/team`, `/panel/import` | Bị chặn (việc của Admin) |
| 2 | Mở `/panel/audit` | Xem được nhật ký thao tác |

**Kết quả 14/12/2026 (tự động):** vào được `/panel/import` (G6).

---

## Góp ý cải thiện từ vai Quản kho

1. **Trang "Hành trình" của một món** gom H1, H3, H5, H6, H7 thành một dòng thời gian, lọc theo loại việc (G10).
2. **Nhật ký thao tác viết bằng lời** ("PIC phụ A chuyển 1 món từ Stu 3 sang Stu 1") thay cho `PATCH /api/v1/...`, và bỏ các lượt tra cứu (G5).
3. Thông báo cận date chỉ gửi một lần cho mỗi món, sau đó gom thành bản tóm tắt.
