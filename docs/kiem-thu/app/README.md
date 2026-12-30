# UAT cho app BK HUB trên điện thoại

[← Về bộ kịch bản kiểm thử](../README.md)

**Trạng thái:** ngày 29/12/2026 đã chạy 31 bước máy ảo trên bản 0.0.10: 27 đạt, 3 không đạt, 1 cần xem lại. Còn 14 bước chưa làm: 11 bước cần máy Chainway, 3 bước mới thêm 30/12 (APP-42 đến APP-44). Xem [kết quả chi tiết](ket-qua-2026-12-29.md). Lần trước: [18/12/2026](ket-qua-2026-12-18.md).

**App thử:** bản 0.0.10-dev, nối vào web thử nghiệm (staging).
**Người dùng:** PIC phụ A, PIC phụ Kho Lucky.

## Vì sao không dùng luôn UAT của web

Kết quả mong đợi thì giống, nên phần nghiệp vụ lấy lại từ web. Nhưng app có những chuyện mà web không có: quét nhiều thẻ một lúc, kho yếu sóng, tắt app giữa chừng. Vì vậy app có bộ riêng, ngắn hơn: 45 bước thay vì 133.

## Ai test bước nào

- **[Máy ảo]**: Claude tự làm trên điện thoại ảo, gõ mã thẻ bằng tay thay cho quét.
- **[Chainway]**: cần người cầm máy quét thật, vì điện thoại ảo không có đầu đọc thẻ.

Có 34 bước máy ảo và 11 bước cần máy Chainway.

## Các màn đã xem

Ngày 18/12 đã mở các màn chính bằng tài khoản PIC phụ A, chỉ xem, chưa lưu gì. App không bị thoát lần nào.

![Sáu màn: Gắn thẻ, Tra thẻ, Xuất studio, Khoản mượn, Vận chuyển, Quét vào trang web](anh/cac-man.png)

Đường đi để xuất studio trên app: **Tra thẻ → nhập hoặc quét mã → nhấn giữ để chọn món → ⋮ → Xuất · Mang ra studio**.

![Form mang ra studio](anh/form-mang-ra-studio.png)

---

## Phần A. Việc kho hằng ngày (lấy lại từ UAT web)

### A1. Nhận hàng, gắn thẻ

**APP-01 [Máy ảo]** Vào Gắn thẻ, gõ 2 mã thẻ mới, chọn sản phẩm thử, bấm Gửi.
Phải thấy: danh sách đủ 2 mã. Đăng ký xong, tồn kho tăng đúng 2.

**APP-02 [Máy ảo]** Gõ một mã đã gắn cho món khác.
Phải thấy: app báo thẻ này đã gắn với món nào, và không lưu đè.

**APP-03 [Máy ảo]** Không chọn sản phẩm, xem app xử lý ra sao.
Phải thấy: app nói rõ các thẻ đang chờ và cần làm gì tiếp, không báo là đã nhập kho.

### A2. Tra thẻ

**APP-04 [Máy ảo]** Gõ 1 mã đang trong kho và 1 mã lạ.
Phải thấy: món trong kho hiện tên, trạng thái, PIC, shop. Mã lạ báo "Chưa gắn với sản phẩm nào".

**APP-05 [Máy ảo]** Gõ mã của một món thuộc kho khác.
Phải thấy: PIC phụ A không thao tác được trên món đó.

### A3. Mang ra studio và mang về

**APP-06 [Máy ảo]** Chọn 2 món, mang ra Stu 3.
Phải thấy: tồn kho giảm 2, hai món nằm ở tab "Đang ở studio".

**APP-07 [Máy ảo]** Không chọn vị trí studio mà bấm "Gửi ra studio".
Phải thấy: app bắt chọn vị trí, không gửi.

**APP-08 [Máy ảo]** Chọn 2 món, trong đó 1 món đang giữ cho phiếu mượn.
Phải thấy: app chỉ rõ món nào bị giữ **trước khi** bấm gửi. Món còn lại vẫn gửi được.
(Trên web, một món bị giữ làm cả lượt không gửi được, và bấm gửi xong mới báo.)

**APP-09 [Máy ảo]** Chuyển 1 món từ Stu 3 sang Stu 1.
Phải thấy: món hiện ở Stu 1, tồn kho không đổi.

**APP-10 [Máy ảo]** Mang cả 2 món về kho.
Phải thấy: tồn kho trở lại như trước APP-06.

### A4. Cho mượn và nhận trả

**APP-11 [Máy ảo]** Tạo lượt mượn cho người mượn thử, 1 món, hạn trả 3 ngày sau.
Phải thấy: phiếu "Chờ duyệt".

**APP-12 [Máy ảo]** PIC phụ A duyệt rồi bàn giao đúng món đó.
Phải thấy: phiếu "Đang mượn", tồn kho giảm 1.

**APP-13 [Máy ảo]** Nhận trả.
Phải thấy: phiếu "Đã trả", tồn kho tăng lại 1.

---

## Phần B. Chuyện chỉ app mới có

### B1. Quét thẻ thật

**APP-14 [Chainway]** Để 20 món có thẻ lên bàn, quét liên tục một lượt.
Phải thấy: đủ 20 mã. Thiếu 1 mã cũng là không đạt.

**APP-15 [Chainway]** Quét lại đúng 20 món đó lần nữa.
Phải thấy: vẫn 20 thẻ, không thành 40. Chỉ số "Lần đọc" tăng.

**APP-16 [Chainway]** Để thêm 5 món khác cách khoảng 2 mét rồi quét 20 món trên bàn.
Phải thấy: biết được máy có đọc nhầm món ở xa không, và người dùng bỏ món nhầm ra dễ không.

**APP-17 [Chainway]** Dùng màn Tìm để tìm 1 món giấu trong kệ.
Phải thấy: càng lại gần tín hiệu càng mạnh, tìm ra món.

**APP-18 [Chainway]** Quét 1 thẻ lạ lẫn trong 10 món của kho.
Phải thấy: thẻ lạ hiện riêng, 10 món kia vẫn dùng được bình thường.

**APP-19 [Chainway]** Từ màn Xuất kho trên web, dùng "Quét vào trang web" để quét 5 món.
Phải thấy: đủ 5 mã hiện trên web, đúng ô, không mất ký tự.

### B2. Mất mạng và tắt app

**APP-20 [Máy ảo]** Nhập 3 mã ở Gắn thẻ, tắt mạng, bấm Gửi.
Phải thấy: app báo chưa gửi được. 3 mã vẫn còn.

**APP-21 [Máy ảo]** Bật mạng lại.
Phải thấy: gửi được đủ 3 mã, không bị gửi hai lần.

**APP-22 [Máy ảo]** Đang nhập dở ở Gắn thẻ thì tắt hẳn app rồi mở lại.
Phải thấy: vẫn đăng nhập. Thẻ chưa bấm Gửi thì mất, đúng như đã chốt 18/12/2026. Chỉ đổi màn hoặc ra màn hình chính thì thẻ phải còn.

**APP-23 [Chainway]** Quét ở góc kho sóng yếu nhất, rồi đi về chỗ có sóng.
Phải thấy: các lần quét tự gửi lên, màn Quét báo "đã gửi tất cả lần quét".

### B3. Tốc độ

**APP-24 [Chainway]** Bấm giờ: lấy 10 món, quét, mang ra studio xong.
Phải thấy: dưới 1 phút. Đây là mức đề xuất, cần bạn chốt.

**APP-25 [Chainway]** Bấm giờ: quét và nhận về 10 món từ studio.
Phải thấy: dưới 1 phút. Đây là mức đề xuất, cần bạn chốt.

**APP-26 [Chainway]** Cho PIC phụ A dùng lần đầu, không ai chỉ, nhờ mang 3 món ra studio.
Phải thấy: PIC phụ A tự làm được, không phải hỏi. Ghi lại chỗ bị khựng.

---

## Phần C. App và web phải khớp nhau

**APP-27 [Máy ảo]** Sau APP-06, mở web xem tồn kho và trang Xuất studio.
Phải thấy: web cũng giảm 2 và hiện đúng 2 món ở Stu 3.

**APP-28 [Máy ảo]** Mở lịch sử của một món vừa mang ra bằng app.
Phải thấy: ghi đúng người PIC phụ A, đúng giờ, đúng vị trí.

**APP-29 [Máy ảo]** Mang 1 món về bằng web, rồi bấm tải lại trên app.
Phải thấy: app không còn hiện món đó ở studio.

**APP-30 [Máy ảo]** Trên app đang mở sẵn một món "Trong kho". Web mang món đó ra studio trước. App bấm mang ra tiếp.
Phải thấy: app báo món đã ở studio, không ghi hai lần.

---

## Phần D. Ảnh và thẻ chung (có từ bản 0.0.10)

**APP-31 [Máy ảo]** Chụp ảnh, nhập thẻ A, bấm Gửi. Tắt app, mở lại, đổi sang thẻ B rồi bấm Thêm đơn vị.
Phải thấy: món B lưu được, không kèm ảnh của bản nháp cũ (chốt 29/12/2026). Muốn món B có ảnh thì chụp hoặc tải ảnh mới.

**APP-32 [Máy ảo]** Gõ mã thẻ chung của một nhóm ở Tra thẻ.
Phải thấy: app ghi NHÓM, tên sản phẩm và số món còn trong kho.

**APP-33 [Máy ảo]** Chọn nhóm đó, mang 2 món ra studio rồi mang về.
Phải thấy: app cho chọn số món theo từng loại. Nhóm giảm 2 rồi trở lại như cũ, web khớp.

**APP-34 [Máy ảo]** Báo thất lạc 1 món của nhóm, rồi báo đã tìm thấy. Thử nhập quá số đang có.
Phải thấy: số món giảm 1 rồi tăng lại 1. Nhập quá số thì app chặn và nói tối đa bao nhiêu.

**APP-35 [Máy ảo]** Tiêu hủy 1 món của nhóm, để trống ghi chú. Làm lại với một món thẻ riêng.
Phải thấy: tiêu hủy được ngay, tồn kho giảm 1. Không bắt ghi chú, giống trên web.

**APP-36 [Máy ảo]** Hoàn về kho món của nhóm vừa tiêu hủy hoặc vừa trả brand.
Phải thấy: app liệt kê đúng các món đã rời kho. Hoàn xong nhóm đủ số như cũ.

**APP-37 [Máy ảo]** Cho mượn 2 món của nhóm, duyệt, bàn giao, rồi nhận trả.
Phải thấy: tạo 2 lượt mượn, mỗi lượt giữ đúng 1 món. Nhóm giảm 2, trả xong tăng lại 2.

**APP-38 [Máy ảo]** Tạo phiếu Trả brand với 2 món của nhóm. Bấm giao khi chưa có ảnh, rồi khi chưa có mã vận đơn. Bổ sung đủ rồi đi tới Đã giao.
Phải thấy: thiếu ảnh hoặc mã vận đơn thì app chặn và nói rõ thiếu gì. Giao xong nhóm giảm đúng 2.

**APP-39 [Máy ảo]** Xuất kho một món thẻ riêng với lý do Tặng / tiêu hao, rồi Hoàn về kho.
Phải thấy: tồn kho giảm 1 rồi tăng lại 1, lịch sử ghi đủ hai bước.

**APP-40 [Máy ảo]** Chọn một nhóm, mở menu, Xuất kho 1 món với lý do Tặng / tiêu hao, rồi Hoàn về kho.
Phải thấy: menu ghi đúng số món đang trong kho. Xuất xong nhóm giảm 1, hoàn về thì đủ như cũ (chốt 29/12/2026: app cần làm được như web).

**APP-41 [Máy ảo]** App nhập 1 thẻ mới, thêm 1 ảnh, bấm Gửi. Trên web mở thẻ đó, chọn Thẻ chung, nhập các món rồi lưu.
Phải thấy: nhóm đủ số món, tồn kho tăng đúng, ảnh gửi từ app nằm trong nhóm. App không cần chỗ chọn Thẻ chung (chốt 29/12/2026).

---

**APP-42 [Máy ảo]** Gỡ một món thẻ riêng đang trong kho, rồi gắn lại đúng mã thẻ đó cho món khác.
Phải thấy: tồn kho giảm 1, mã thẻ gắn lại được. Món đang ở studio thì không gỡ được.

**APP-43 [Máy ảo]** Báo thất lạc một món thẻ riêng, rồi báo đã tìm thấy.
Phải thấy: tồn kho giảm 1 rồi tăng lại 1, web khớp.

**APP-44 [Máy ảo]** Gửi lại mã thẻ của một nhóm đang có, rồi nhập thêm 2 món trên web.
Phải thấy: app không báo thẻ bị trùng. Web mở đúng nhóm cũ, nhóm tăng 2.

**APP-45 [Chainway]** Bật Bàn phím Bluetooth, quét 5 thẻ vào Excel trên máy tính.
Phải thấy: đủ 5 mã, mỗi mã một dòng, không mất ký tự.

## Chỗ cần bạn cho ý kiến

1. **PIC phụ có nên thấy mục "Vô hiệu hóa thẻ" không?** Mục này ở màn Công cụ, làm hỏng thẻ vĩnh viễn. PIC phụ A đang thấy nó. Chưa bấm vào nên chưa biết app có chặn theo quyền không. Bộ UAT này không test mục đó.
2. **Mức 1 phút cho 10 món** ở APP-24 và APP-25 đã hợp lý chưa?
3. **Tên app đang có hai kiểu:** biểu tượng ghi "BK HUB", menu và màn đăng nhập ghi "SampleFlow". Nên dùng một tên.

## Dữ liệu sẽ ghi lên web thử nghiệm khi chạy

- Chỉ dùng hàng và người mượn có tên bắt đầu bằng `TEST-AUTO`.
- APP-01, APP-21 và APP-31 tạo thêm vài món thử, sẽ còn lại trên web.
- Món mang ra studio hoặc cho mượn đều được mang về, trả lại.
- Không gửi link cho người mượn, không tạo phiếu quá hạn.
- APP-35 đến APP-40 có tiêu hủy, trả brand, xuất kho. Làm xong thì hoàn về kho.
- Chạy xong có danh sách mọi thứ đã ghi để bạn xem lại.
