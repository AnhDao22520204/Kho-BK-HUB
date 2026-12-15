# Chi tiết kết quả test: lỗi thật và phần chấm nhầm

[← Về kịch bản kiểm thử](README.md) · [Kết quả tự động mới nhất](ket-qua/moi-nhat.md) · [Danh sách góp ý G1 → G23](uat/README.md)

Ghi ngày 15/12/2026, staging bản `index-C7eGKNbO.js`. File này giải thích những dòng cần nói rõ hơn báo cáo tự động: cách test, số liệu thấy được, đúng ra phải thế nào.

| Mã | Kết luận |
|---|---|
| [ST-12, ST-13](#1-st-12-st-13-món-đang-ở-studio-đưa-vào-phiếu-vận-chuyển-g12) | ❌ **Lỗi hệ thống, mức Cao** (G12) |
| [PP-20b](#2-pp-20b-huỷ-phiếu-vận-chuyển) | ✅ Đạt khi món đang trong kho. Các lần Không đạt trước đó là do món test đang ở studio |
| [MF-12d, PC-36*](#3-mf-12d-pc-36-chọn-thẻ-khi-bàn-giao-cho-mượn) | ✅ Đúng thiết kế, trước đây chấm nhầm. Còn góp ý G3 |
| [PC-56, PP-24a](#4-pc-56-pp-24a-ô-thẻ-rfid-đã-gán) | ✅ Đạt, trước đây so nhầm hai số khác nghĩa. Còn góp ý G22 |
| [PC-57, PP-24b](#5-pc-57-pp-24b-dòng-trong-các-lượt-xuất) | Chốt bỏ dòng này khỏi giao diện (G23) |

## 1. ST-12, ST-13: món đang ở studio đưa vào phiếu vận chuyển (G12)

**Kết luận: Không đạt, mức Cao.** Món ở studio là đang **ngoài kho**. Huỷ phiếu xong, hệ thống lại báo "Trong kho".

**Cách test** (tài khoản Khang, một món TEST-AUTO):
1. Mang món ra Stu 3. Ghi lại số ở Tồn kho › ô **Đang trong kho**.
2. Vận chuyển → Tạo phiếu: quét món đó, lý do Trả brand, Tài xế riêng, bấm Tạo phiếu.
3. Xem Lịch sử thẻ của món và Xuất studio › tab Đang ở studio.
4. Bấm **Huỷ phiếu**. Không bấm "Giao cho vận chuyển": giao rồi không quay lại được.
5. Xem lại trạng thái món và ô Đang trong kho.

| Bước | Món thật ở đâu | Hệ thống ghi | Đúng ra phải ghi |
|---|---|---|---|
| Đang quay live | Stu 3 | Ở Stu 3 | Ở Stu 3 |
| Quét món vào phiếu | Stu 3 | Không nhắc gì. Tự ghi "Đã mang về từ studio → Kho Lucky", rồi "Đưa vào phiếu vận chuyển" | Nhắc món đang ở Stu 3; vào phiếu **từ Stu 3** |
| Huỷ phiếu | Stu 3 | **Trong kho**, tồn dư 1 | **Ở Stu 3**, tồn không đổi |

**Bằng chứng:**
- Món …012, phiếu **PX-0019**, 15/12 lúc 09:48 → 09:49: vào phiếu là mất khỏi "Đang ở studio"; huỷ phiếu xong món ở kho.
- Món …013, phiếu **PX-0020**, 15/12 lúc 09:49. Lịch sử thẻ ghi liên tiếp: "Đã mang về từ studio → Kho Lucky", "Đưa vào phiếu vận chuyển", "Bỏ khỏi phiếu vận chuyển → Kho Lucky". Không ai bấm "Mang về".
- Lần đầu thấy: phiếu PX-0009, 14/12.

**Hậu quả:** tồn kho dư món không có trên kệ; danh sách "Đang ở studio" mất món đó nên không ai nhớ mang về.

**Đề xuất cho dev:**
- Quét món đang ở studio vào phiếu thì hỏi: "Món đang ở Stu 3, giao thẳng từ studio?".
- Không tự ghi "Đã mang về từ studio" và "Nhập lại kho +1".
- Huỷ phiếu thì trả món về đúng chỗ trước đó.

## 2. PP-20b: huỷ phiếu vận chuyển

**Kết luận: Đạt** khi món đang trong kho.

**Cách test:** như mục 1 nhưng bắt đầu với món **đang trong kho**. Đạt nếu phiếu ghi "Đã huỷ" và ô Đang trong kho bằng số ban đầu.

| Lần chạy | Món trước khi tạo phiếu | Tồn trước → sau khi huỷ | Kết quả |
|---|---|---|---|
| 15/12 09:50, chạy riêng (PX-0021) | Trong kho | 4 → 4 | Đạt |
| Báo cáo 15/12 10:00 (PX-0020) | Ở studio | 3 → 4 | Bị chấm Không đạt |

Dòng thứ hai ra 3 → 4 vì script luân chuyển studio dừng giữa chừng, bỏ món …013 lại ở studio. Món đó không nằm trong số 3, vào phiếu rồi huỷ thì thành "trong kho" do lỗi G12. Script đã sửa để luôn đưa món về kho trước bước này.

## 3. MF-12d, PC-36*: chọn thẻ khi bàn giao cho mượn

**Kết luận: đúng thiết kế.** Yêu cầu mượn tạo theo **sản phẩm**; lúc bàn giao mới chọn thẻ nào của sản phẩm đó.

**Cách test** (tài khoản Lucky):
1. Khoản mượn → tạo yêu cầu: chọn người mượn, quét một thẻ, Gửi yêu cầu.
2. Bấm Duyệt, rồi Bàn giao, mở ô **"Chọn đơn vị…"**.
3. **Đạt** nếu danh sách chỉ có thẻ của đúng sản phẩm trong yêu cầu. **Không đạt** nếu lẫn thẻ của sản phẩm khác.
4. Bàn giao một thẻ rồi Ghi nhận trả để món về kho.

Trước đây script đòi danh sách chỉ có đúng thẻ đã quét, nên chấm nhầm. **Góp ý G3:** chọn sẵn thẻ đã quét, vẫn cho đổi.

## 4. PC-56, PP-24a: ô "Thẻ RFID đã gán"

**Kết luận: Đạt, 5 = 5.** Trước đây so ô ở Tổng quan (5) với dòng "… thẻ đã gán" ở trang Đơn vị (2), là hai số khác nghĩa. Đếm từng dòng sáng 15/12, có 14 món:

| Loại | Số món | Tổng quan (5) | Đơn vị (2) |
|---|---|---|---|
| Có thẻ, chưa rời kho | 1 | Có tính | Có tính |
| Có thẻ, đã rời kho | 1 | Không | Có tính |
| Không có thẻ, chưa rời kho | 4 | Có tính | Không |
| Không có thẻ, đã rời kho hoặc tiêu hủy | 8 | Không | Không |

**Cách test:** so ô này với số món chưa rời kho, chưa tiêu hủy ở trang Đơn vị. **Góp ý G22:** đổi tên ô, ví dụ "Món đang quản lý".

## 5. PC-57, PP-24b: dòng "Trong các lượt xuất"

**Chốt 15/12/2026: bỏ dòng này.** "… chưa về" ở đây tính cả món đã xuất hẳn (trả brand, tặng, thanh lý), nên lệch với ô "Đã xuất, chưa về": sáng 15/12 là 8 và 1, trong đó 7 món đã rời kho hẳn.

Prototype đã gỡ. **Cách test mới:** mở trang Tồn kho trên staging, không còn dòng này là Đạt; còn thì ghi Cần xem, chờ bản có gỡ.
