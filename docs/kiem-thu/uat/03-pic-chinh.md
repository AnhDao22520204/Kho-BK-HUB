# UAT 3 · PIC chính (Lucky, Kho Lucky)

[← Về UAT](README.md)

| | |
|---|---|
| Người nghiệm thu | Lucky (PIC chính Kho Lucky) |
| Trang | /staff |
| Mục tiêu | Đi trọn vòng đời một món hàng ở Kho Lucky: nhận → gắn thẻ → đi live → luân chuyển giữa các studio → mang về → cho mượn → gửi đi → rời kho. Mỗi bước tồn kho đúng và lịch sử ghi đủ |
| Chuẩn bị | 3 món `TEST` (2 có thẻ RFID, 1 không thẻ) thuộc shop của Lucky; người mượn `TEST`; 3 studio Stu 1, Stu 2, Stu 3; một cửa sổ đăng nhập Quản kho A để xem chéo |
| Ký hiệu lịch sử | H1 → H9 xem [bản đồ lịch sử](README.md#2-lịch-sử-lưu-ở-đâu-hiển-thị-ở-đâu) |

---

## UAT-PC-01 · Chỉ thấy và chỉ làm trong Kho Lucky

| Mức | Bắt buộc · Tự động: PC-02, PC-04, PC-05, PC-06 |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Đăng nhập, xem menu | Có Tổng quan, Tồn kho, Tra cứu, Sản phẩm, Đơn vị, Xuất studio, Khoản mượn, Vận chuyển, Nhân viên. Không có Cấu hình, Nhân sự |
| 2 | Mở Sản phẩm, Đơn vị, Tồn kho | Chỉ có hàng Kho Lucky; bộ lọc kho chỉ có Kho Lucky |
| 3 | Dán link chi tiết một sản phẩm của Kho Mit (xin Quản kho A gửi) | Bị chặn, báo không có quyền |
| 4 | Mở `/panel/samples`, `/head`, `/panel/config` | Bị chặn hoặc chỉ thấy hàng kho mình |

**Lịch sử phải thấy:** H4 có dòng các lần bị chặn (nếu hệ thống ghi).
**Kết quả 14/12/2026 (tự động):** Không đạt. `/panel/samples` hiện 18 dòng của kho khác (G1); Lucky vào được `/head` (G6).

---

## UAT-PC-02 · Nhận hàng về kho, gắn thẻ và nhập hàng không thẻ

| Mức | Bắt buộc · Tự động: PP-10* (hàng không thẻ) |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Ghi lại số đầu buổi: Tồn kho "Đang trong kho", Đơn vị "N thẻ đã gán · M hàng không thẻ" | — |
| 2 | Gắn thẻ 2 món `TEST`: quét thẻ, chọn sản phẩm, khu vực, mục đích **Daily**, tình trạng **Còn nguyên**, HSD | Lưu được; Đơn vị +2 thẻ; Tồn kho +2 |
| 3 | Quét lại một thẻ vừa gắn | Báo thẻ đã gắn, không cho gắn trùng |
| 4 | Nhập 1 món **không thẻ** (Gắn thẻ → Không thẻ → chọn sản phẩm), mục đích **Event** | Đơn vị "hàng không thẻ" +1; Tồn kho +1; hệ thống cấp mã đơn vị 24 số |
| 5 | Chọn tình trạng **Hư hỏng** mà không ghi chú | Bị chặn nếu Admin đã bật "bắt buộc ghi chú" |
| 6 | Mở danh sách Mục đích sử dụng | Theo chốt 04/12 không còn **Minigame** (ISS-20) |

**Lịch sử phải thấy:** H1 mỗi món có dòng "Đã thêm đơn vị", người Lucky · H3 có dòng **Nhập mới** +1 cho từng món, tồn trước → sau đúng · H4 có dòng tạo đơn vị.
**Kết quả 14/12/2026 (tự động):** Đạt cho hàng không thẻ (tồn 2 → 3, H1 và H3 có dòng). Minigame vẫn còn (G11).

---

## UAT-PC-03 · Đi live: mang ra studio, **luân chuyển giữa các studio**, mang về

| Mức | Bắt buộc · Tự động: PP-16a, PP-16b, ST-01 → ST-13 |
|---|---|

Tình huống thật: món hàng ra Stu 3 cho phiên live sáng, buổi chiều chuyển sang Stu 1 cho phiên Mega, tối mới mang về kho (FR-26).

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Xuất studio → **Mang ra studio**: quét 2 món `TEST`, chọn **Stu 3**, đặt hạn mang về hôm nay 18:00 | 2 món ở tab "Đang ở studio", vị trí Stu 3. Tồn kho: Đang trong kho −2, Đã xuất chưa về +2 |
| 2 | Mở cửa sổ Quản kho A: Tổng quan, Cần chú ý → Đang ở studio | Thấy đúng 2 món, Stu 3, người mang Lucky |
| 3 | **Luân chuyển 1 món sang Stu 1**: dòng của món → biểu tượng sửa → Vị trí studio **Stu 1** → Lưu | Dòng hiện Stu 1; món còn lại vẫn Stu 3 |
| 4 | Lọc Xuất studio theo Vị trí studio Stu 1, rồi Stu 3 | Mỗi studio đúng 1 món |
| 5 | Xem Tồn kho sau khi luân chuyển | Không đổi so với sau bước 1 (luân chuyển không phải nhập / xuất kho) |
| 6 | Luân chuyển tiếp món đó sang **Stu 2**, rồi đổi **hạn mang về** sang ngày mai | Lưu được; hạn mới hiện ở dòng |
| 7 | Luân chuyển một món **đã báo thất lạc** hoặc **đã mang về** | Không có nút sửa, hoặc bị chặn |
| 8 | **Mang về** món ở Stu 3, chọn tình trạng sử dụng "Còn nguyên" | Món về Trong kho; Tồn kho +1; Đã xuất chưa về −1 |
| 9 | Để món ở Stu 2 qua hạn | Sang tab **Quá hạn**; Quản kho A thấy ở Cần chú ý |
| 10 | Mang về món còn lại | Tồn kho về đúng số đầu buổi |

**Lịch sử phải thấy:**
- H1 món luân chuyển: Đã đưa lên studio → Stu 3 · **một dòng ghi rõ chuyển Stu 3 → Stu 1** · Stu 1 → Stu 2 · Đã mang về từ studio → Kho Lucky; mỗi dòng có người và giờ.
- H6 hồ sơ xuất studio giữ đủ các chặng (Stu 3, Stu 1, Stu 2), không chỉ vị trí cuối.
- H3: Đi live studio −1 (Kho Lucky → Stu 3), Nhập lại kho +1 (Stu 2 → Kho Lucky). Luân chuyển không đổi tồn nhưng nên có dòng ghi nhận.
- H4: `studio-checkouts · checkout`, `· update` cho mỗi lần luân chuyển, `· return`.

**Biến thể "trả brand luôn từ studio" (ST-12, ST-13):** sau phiên live, brand muốn lấy lại món đang ở Stu 3 ngay, không đưa về kho.

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 11 | Vận chuyển → Tạo phiếu, quét món đang ở Stu 3, lý do **Trả brand** | Thêm vào phiếu được, không cần nhắc (chốt 15/12/2026) |
| 12 | Tạo phiếu | Món rời "Đang ở studio", sang "Chờ xuất kho"; tồn kho **không** cộng lại (món chưa về kho) |
| 13 | Bàn giao shipper: chụp ảnh lúc đưa hàng → Xác nhận → Đã giao | Món "Đã rời kho · Trả brand"; lịch sử ghi "Stu 3 → Trả brand" |
| 14 | (Phiếu khác) Tạo rồi huỷ phiếu | Món về lại Stu 3, không tự thành "Trong kho" |

**Kết quả chạy tự động 14/12/2026 15:46 (2 món, Stu 3 → Stu 1 → Stu 2 → về kho, và trả brand từ Stu 3):** chuyển studio, đổi hạn, ô lọc từng studio, Quản kho xem chéo: đạt. Lịch sử chỉ ghi điểm đến của mỗi chặng; hồ sơ xuất studio chỉ còn Stu 2 (G4). **Trả brand từ studio** (G12): hệ thống không nhắc, tự ghi "Đã mang về từ studio → Kho Lucky" và "Nhập lại kho · Stu 3 → Kho Lucky +1" lúc quét vào phiếu dù món vẫn ở studio; huỷ phiếu thì món thành "Trong kho". Bước 13 (giao thật) chưa chạy vì không hoàn tác được.

**Kết quả 14/12/2026 lượt đầu (tự động, 1 món, Stu 3 → Stu 1):** Bước 1, 3, 5, 8 đạt; tồn kho đúng. **Lịch sử chưa đủ** (G4):
- H1 ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới, không ghi "từ Stu 3", không phân biệt luân chuyển với xuất mới.
- H6 hồ sơ xuất studio chỉ còn "Stu 1", chặng Stu 3 bị ghi đè.
- H3 không có dòng nào cho lần luân chuyển; dòng mang về ghi "Stu 1 → Kho Lucky".

---

## UAT-PC-04 · Báo thất lạc ở studio và tìm thấy lại

| Mức | Nên có |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Mang 1 món `TEST` ra Stu 2 | — |
| 2 | Dòng của món → **Báo thất lạc**, ghi lý do | Món sang tab Thất lạc; Tồn kho: trừ khỏi "chưa về", cộng vào Thất lạc |
| 3 | Quản kho A xem Cần chú ý | Thấy món thất lạc, vị trí cuối Stu 2, người báo |
| 4 | Tra cứu EPC món đó → **Báo đã tìm thấy** | Món về Trong kho (hoặc về lại studio tuỳ quy định: cần chốt) |

**Lịch sử phải thấy:** H1 "Thất lạc" và "Đã tìm thấy" kèm người · H3 dòng Thất lạc −1 và dòng nhập lại · H6 trạng thái Thất lạc.

---

## UAT-PC-05 · Cho mượn trọn vòng: yêu cầu → duyệt → bàn giao → trả

| Mức | Bắt buộc · Tự động: PP-17a, PP-18, PP-17b, PC-36*, PP-17c, LS-01 |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Khoản mượn → **Tạo yêu cầu mượn**: người mượn `TEST`, mục đích, hạn trả +7 ngày, quét **món A** | Phiếu "Chờ duyệt"; món A giữ chỗ, không mang ra studio được |
| 2 | Lucky **tự duyệt** phiếu | Được (chốt 04/12: ai cũng duyệt được) |
| 3 | **Bàn giao**: ô "Chọn đơn vị" | Chỉ có **món A** đã quét lúc yêu cầu, hoặc cảnh báo khi chọn món khác |
| 4 | Bàn giao kèm chữ ký người mượn, ảnh lúc giao | Phiếu "Đang mượn"; Tồn kho −1 |
| 5 | Bàn giao **không chữ ký, không ảnh** (phiếu thứ hai) | Theo quy định: bắt buộc hoặc ghi rõ "Bàn giao không chữ ký" |
| 6 | Người mượn trả: **Ghi nhận trả**, chọn tình trạng, chụp ảnh lúc trả | Phiếu "Đã trả"; Tồn kho +1 |
| 7 | Để một phiếu quá hạn trả | Sang Quá hạn; người mượn và PIC nhận nhắc (H9) |

**Lịch sử phải thấy:** H5 phiếu có đủ Yêu cầu mượn / Đã duyệt / Đã giao (đúng **mã món A**) / Đã trả, mỗi bước có người · H1 món A: Đã cho mượn → người mượn; Người mượn đã trả → Kho Lucky · H3 Cho mượn −1, Nhập lại kho +1 · H4 các dòng `loans · …`.

**Kết quả 14/12/2026 (tự động):** Luồng chạy hết, tồn kho đúng (2 → 3 sau khi trả). Bước 3 đúng thiết kế: yêu cầu mượn theo **sản phẩm**, lúc bàn giao mới chọn thẻ nào của sản phẩm đó; ô "Chọn đơn vị" chỉ có các thẻ cùng sản phẩm đang trong kho. Góp ý (G3): khi lúc tạo yêu cầu đã quét một thẻ cụ thể thì nên chọn sẵn thẻ đó, vì harness (và người dùng) dễ chọn dòng đầu: yêu cầu quét …013 nhưng giao …012, lịch sử nằm ở …012. Bàn giao không chữ ký vẫn qua (G7). Hạn trả hiện "00:00 21 thg 12" (G8), SĐT "84900000009" (G9).

---

## UAT-PC-06 · Gửi vận chuyển trả brand

| Mức | Bắt buộc · Tự động: PP-20a, BR-ảnh, PP-20b |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Vận chuyển → Tạo phiếu: quét 1 món `TEST`, lý do **Trả brand**, hãng **Tài xế riêng**, người nhận, mã vận đơn | Phiếu "Đang chuẩn bị"; món "Chờ xuất kho" |
| 2 | Chưa chụp ảnh lúc đưa hàng ở mục Ảnh & video bàn giao shipper, bấm **Xác nhận đã bàn giao** | Bị khoá (BR-23) |
| 3 | Bàn giao shipper: chụp ảnh lúc đưa hàng → Xác nhận → Đang giao → Đã giao | Món "Đã rời kho · Trả brand"; Tồn kho −1 |
| 4 | Thêm vào phiếu một món đang ở phiếu khác hoặc đang mượn | Bị chặn |
| 5 | Phiếu thứ hai: tạo rồi **Huỷ phiếu** | Món trở lại Trong kho |
| 6 | Tìm lý do **Chuyển kho** | Theo FR-34 phải có (ISS-19) |

**Lịch sử phải thấy:** H7 phiếu có đủ từng bước, người làm · H1 Đưa vào phiếu vận chuyển / Bỏ khỏi phiếu (khi huỷ) · H3 chỉ có dòng Gửi vận chuyển −1 khi giao thật.
**Kết quả 14/12/2026 (tự động, bước 1, 2, 5):** Đạt (PX-0006, PX-0007 tạo rồi huỷ, tồn không đổi). Chưa có Chuyển kho (G11).
**Bước 3, giao thật (RK-05, PX-0014):** Đạt: Giao cho vận chuyển → Đã gửi → Đang giao → Đã giao; món "Đã rời kho · Trả brand"; tồn 6 → 5; nhật ký "Gửi vận chuyển −1"; lịch sử phiếu có từng bước và người làm. Không giao được khi chưa có mã vận đơn, kể cả Tài xế riêng, và chỉ báo sau khi bấm (G16).

---

## UAT-PC-07 · Rời kho hẳn: trả brand, thanh lý, tiêu hủy

| Mức | Bắt buộc · Tự động khi staging có bản mới hoặc `run.py --exit` (RK-01 → RK-07): mỗi lần dùng 4 món TEST-AUTO mới |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn 1 món `TEST` sắp hết hạn → **Tiêu hủy**, lý do ghi hay để trống đều được | Hỏi xác nhận; món "Đã tiêu hủy"; Tồn kho −1 |
| 2 | PIC phụ thử tiêu hủy | Làm được, không cần duyệt (chốt 15/12/2026) |
| 3 | Tìm lại món đã tiêu hủy | Vẫn tra cứu được, không dùng lại được |
| 4 | **Xuất kho** lý do Tặng / tiêu hao, rồi lý do Thanh lý | Món "Đã rời kho" đúng lý do; tồn −1; lịch sử ghi đúng lý do |
| 5 | Xuất với lý do cần ghi chú mà để trống | Bị chặn. Hiện không lý do nào bắt ghi chú: cần chốt |
| 6 | Món xuất nhầm: **Hoàn về kho** | Đưa về được, lịch sử ghi rõ |

**Kết quả 14/12/2026 (tự động):** Bước 1 đạt (tồn −1; lịch sử, nhật ký đủ). Bước 2 đạt: PIC phụ A tiêu hủy được, đúng như chốt 15/12/2026. Bước 3 đạt. Bước 4 đạt một phần: lịch sử ghi sai cách rời kho (G13). Bước 5: chỉ "lý do khác" bắt buộc ghi chú. Bước 6 **đạt** từ bản 15/12/2026: có Hoàn về kho (G15).

**Lịch sử phải thấy:** H1 "Tiêu hủy" kèm người (và lý do nếu có ghi) · H3 Tiêu hủy −1 · H4 có dòng.

---

## UAT-PC-08 · Tồn kho, cảnh báo, kiểm kê cuối ngày

| Mức | Bắt buộc · Tự động: PC-56, PC-57, PC-58 |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | So Tổng quan với Tồn kho và Đơn vị sau khi làm xong UAT-PC-02 → 06 | Các số khớp nhau |
| 2 | Đối soát tồn: Tồn đầu + Nhập − Xuất = Tồn cuối | Khớp |
| 3 | Nhật ký ra / vào kho, lọc từng nghiệp vụ | Mỗi việc trong ngày có đúng 1 dòng |
| 4 | Cần chú ý: Sắp hết hạn, Lưu kho lâu | Đúng mốc Admin cấu hình (90 / 270 ngày) |

**Kết quả 14/12/2026 (tự động):** Bước 2 đạt. Bước 1: "Đã xuất, chưa về 0" và "1 chưa về" không mâu thuẫn, 1 món kia đã trả brand hẳn. Dòng "… chưa về" đã chốt bỏ 15/12 (G23).

---

## UAT-PC-09 · Quản lý PIC phụ của mình

| Mức | Nên có |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Nhân viên → xem PIC phụ A | Thấy đúng PIC phụ của Kho Lucky |
| 2 | Mở trang Shop bằng Lucky, rồi bằng PIC phụ A | Hai người thấy cùng danh sách shop (quản lý chung, không gán từng shop) |

**Lịch sử phải thấy:** không có, phần này chỉ xem.

---

## UAT-PC-10 · Hộp dán thẻ chung: nhận, lấy lẻ, cất lại

| Mức | Bắt buộc · Chi tiết từng ô: TN-01 → TN-27 |
|---|---|

Tình huống thật: brand gửi một hộp son 7 hồng, 3 đỏ. Chỉ dán 1 thẻ lên hộp, rồi mỗi lần live lấy vài cây ra.

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Quét thẻ trên hộp, web chọn **Thẻ chung**, nhập 7 hồng và 3 đỏ | Thêm 1 dòng NHÓM; tồn kho +10 |
| 2 | Brand gửi thêm 4 hồng: quét lại thẻ đó, nhập 4 | Nhóm thành 14; sản phẩm và khu vực điền sẵn |
| 3 | Lấy 2 hồng ra Stu 3, mang về 1 cây còn nguyên, 1 cây đã dùng | Nhóm −2 rồi đủ lại; đếm riêng cây đã dùng |
| 4 | Cho mượn 2 cây, bàn giao, nhận trả | Chỉ trừ lúc bàn giao; trả xong đủ lại |
| 5 | Trả brand 2 cây, giao tới Đã giao | Nhóm −2, thẻ hộp vẫn dùng tiếp |
| 6 | Báo thất lạc 1 đỏ, rồi báo đã tìm thấy | Nhóm −1 rồi đủ lại |
| 7 | Xuất tặng 1 cây rồi Hoàn về kho; tiêu hủy 1 cây đỏ gãy | Hoàn về thì đủ lại; tiêu hủy thì −1, không bắt ghi lý do |
| 8 | Gỡ thẻ khi hộp còn hàng | Bị chặn |
| 9 | Đếm cây trong hộp, so với trang nhóm, Tra cứu, Tồn kho | Bốn số bằng nhau |

**Lịch sử phải thấy:** H1 của nhóm có đủ các lần lấy ra, cất lại, kèm người · H3 mỗi cây một dòng +1 hoặc −1 · H5, H6, H7 như món lẻ.

---

## Góp ý cải thiện từ vai PIC chính

1. **Chọn sẵn thẻ khi bàn giao** (G3): yêu cầu mượn theo sản phẩm là đúng, nhưng nếu lúc tạo yêu cầu đã quét một thẻ cụ thể thì ô "Chọn đơn vị" nên chọn sẵn thẻ đó; đổi sang thẻ khác vẫn được.
2. **Trả brand thẳng từ studio** (G12): huỷ phiếu thì món vẫn ở đúng studio cũ, không thành "Trong kho". Không cần nhắc lúc quét (chốt 15/12/2026).
3. **Luân chuyển studio là một thao tác riêng** (G4): nút "Chuyển studio" trên dòng, ghi lịch sử "Stu 3 → Stu 1", hồ sơ xuất studio giữ từng chặng. Hiện phải vào nút sửa chung với hạn và ghi chú.
4. **Bắt buộc chữ ký hoặc ảnh khi bàn giao** (G7), hoặc ít nhất ghi rõ "Bàn giao không chữ ký" trong lịch sử phiếu.
5. **Hạn trả tính đến cuối ngày** (G8): hiển thị "21/12/2026" hoặc "23:59 21/12".
6. **Thiếu lý do Chuyển kho** trong phiếu vận chuyển (ISS-19).
