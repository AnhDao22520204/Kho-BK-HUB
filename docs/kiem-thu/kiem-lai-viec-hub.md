# Kiểm lại các việc trên Hub

[← Về bộ kịch bản kiểm thử](README.md)

Dev sửa xong việc nào thì thử lại trên web thử nghiệm (staging) và ghi ở đây. Đạt mới chuyển Done.

## 31/12/2026: kiểm lại 7 việc trên bản web mới

**Đạt, đã chuyển Done**

- **Việc 90, HSD không bắt buộc.** Để trống HSD, lưu thật cả Thẻ riêng, Thẻ chung và Không thẻ đều được. Form Sửa thông tin cũng lưu được. HSD hiện dấu gạch, món không vào danh sách Sắp hết hạn.
- **Việc 86, ảnh từ app vào nhóm.** App gửi thẻ kèm 1 ảnh, web nhập Thẻ chung 2 món. Trang nhóm có mục "Ảnh của nhóm (1)", không báo lỗi ảnh.

**Chưa đạt, để nguyên In Progress**

- **Việc 87.** App gửi thẻ mới, không chọn sản phẩm. Mở thẻ đó trên web vẫn thấy điền sẵn sản phẩm và giờ nhận của nhóm lưu trước đó.
- **Việc 84, 85, 89.** App vẫn là bản 0.0.10 ngày 29/12, chưa có bản mới. Tiêu hủy vẫn bắt ghi chú, Xuất kho của nhóm vẫn ghi (0), thẻ của nhóm vẫn không gửi được.
- **Việc 63.** Web vẫn còn 35 sản phẩm cũ.

**Cần xem thêm:** mở form nhập bổ sung bằng đường dẫn có sẵn mã thẻ nhóm thì lưu xong, thẻ nhóm vẫn nằm trong danh sách chờ. Khi đó không lưu được nhóm tiếp theo, web báo "Thẻ chung chỉ dùng 1 thẻ cho cả nhóm". Chưa thấy nút nào trên web dẫn tới đường này nên chưa ghi thành lỗi.

**Đã ghi lên web thử nghiệm, đều là TEST-AUTO:** thẻ riêng …D1 và …F2, nhóm …C2 (3 món) và …F1 (2 món), 2 món Không thẻ, nhập thêm 2 hồng vào nhóm …C1. Kho Lucky từ 35 lên 46 món.

## 31/12/2026: kiểm lại việc 84 và 63

- **Việc 84, tiêu hủy trên app: chưa đạt.** App 0.0.10 vẫn ghi "Ghi chú (bắt buộc)". Để trống rồi bấm Tiêu hủy thì báo "Hãy nhập ghi chú trước.", cả món thẻ riêng và món của nhóm. Không món nào bị tiêu hủy.
- **Việc 63, xoá sản phẩm test và sản phẩm cũ: chưa xong.** Web vẫn còn 35 sản phẩm, đều tạo từ 15/10 đến 14/12, gồm đủ 4 sản phẩm test.

## 30/12/2026: Hạn sử dụng không bắt buộc

- **Chốt lại:** ô Hạn sử dụng để trống được, ở cả Thẻ riêng, Thẻ chung và Không thẻ. Món không có hạn thì không cảnh báo cận date.
- **Bản mẫu đã sửa.** Bấm lưu thử một nhóm để trống hết hạn thì lưu được.
- **Web thật chưa sửa (việc 90, mới):** cả 3 cách đều báo thiếu và không lưu. Chỉ thử bấm, không ghi gì.

## 30/12/2026: chạy các trường hợp mới bổ sung

- **Việc 77, đạt, đã chuyển Done.** Nhập file thật: trùng cả Item ID lẫn mã canonical thì sửa sản phẩm cũ, chỉ trùng Item ID thì ra sản phẩm mới. Phải bật ô "Cập nhật sản phẩm trùng cả Item ID lẫn mã canonical", không bật thì web báo lỗi và nhắc bật.
- **Không đạt, 3 lỗi mới:** việc 87 (thẻ đang chờ bị điền sẵn sản phẩm của nhóm vừa lưu), việc 88 (báo lỗi tiếng Anh khi món của nhóm vừa bị lấy), việc 89 (app không gửi lại được thẻ của nhóm đang có).
- **Web, đạt:** AD-87, AD-88, AD-90 đến AD-93, QK-55 đến QK-57, PC-65, PC-66, PC-70, TN-15, TN-17, TN-22, TN-23.
- **App, đạt:** APP-42, APP-43.
- **Đã ghi lên web thử nghiệm, đều là TEST-AUTO:**
  - Shop "TEST-AUTO Shop 3012" (PIC Mit) và 4 sản phẩm của shop này. Đã xoá hẳn 30/12/2026.
  - Nhóm 7E57A01230000000000000C1: tạo 2 món, tiêu hủy cả 2, gỡ thẻ, tạo lại, nay có 4 hồng.
  - Nhóm …B1: 2 hồng đã trả brand theo phiếu PX-0082, còn 5 món.
  - Món …03 và …08: gỡ rồi gắn lại. Món …02: mang ra Stu 3 rồi mang về.
  - Người mượn thử: tắt rồi bật lại.

## 29/12/2026: nhập thẻ nhóm trên web mới

- **Tạo nhóm mới, đạt.** 1 thẻ cho 5 món (3 hồng còn nguyên, 2 đỏ đã dùng thử), tồn kho 20 lên 25.
- **Nhập bổ sung, đạt.** Mở lại đúng nhóm, thêm 2 hồng: nhóm 5 lên 7, tồn kho 25 lên 27. Đếm đúng 5 còn nguyên, 2 đã dùng thử.
- **Để trống ô bắt buộc, đạt.** Báo thiếu sản phẩm, tên phân loại, HSD; không lưu gì.
- **Thẻ đang gắn món lẻ, đạt.** Không tạo được nhóm trên thẻ đó, món cũ giữ nguyên.
- **Vẫn còn việc 71:** nhập bổ sung vẫn phải chọn lại khu vực.
- **App gửi thẻ, web nhập nhóm, đạt.** Đúng luồng đã chốt 29/12/2026: app chỉ quét và gửi, món trong nhóm nhập trên web. Thử 2 thẻ, mỗi thẻ 3 món, tồn kho 27 lên 33.
- **Không đạt (việc 86, mới):** ảnh gửi kèm từ app có trong form nhưng lưu xong không vào nhóm, web báo "1 ảnh chưa tải lên được". Lặp lại 2 trên 2 lần.
- **Ghi nhận, không log:** mở form bằng đường link tự ghép với thẻ đã gắn món khác thì bị chặn mà không có câu báo, form tự chuyển sang thẻ khác đang chờ. Người dùng không có chỗ gõ mã thẻ vào form này nên không gặp.
- **Đã ghi lên web thử nghiệm:** 3 nhóm TEST-AUTO trong Kho Lucky: 7E57A01229000000000000B1 (7 món), …B2 (3 món), 7E57A0122900000000000009 (3 món).

## 29/12/2026: chạy lại xuất, hoàn, trả brand trên web mới

- **Đạt cả 7:** xuất kho (tặng), hoàn về kho, thanh lý, tiêu hủy, trả brand từ kho, trả brand thẳng từ studio, huỷ phiếu của món đang ở studio.
- **Lỗi cũ G12 đã hết.** Món ở Stu 3 cho vào phiếu thì vẫn là đang ở studio, tồn kho không tăng khống. Huỷ phiếu thì món vẫn ở Stu 3.
- **App, thẻ chung của nhóm:** cho mượn, trả, vận chuyển, hoàn về kho đều đạt. Tiêu hủy còn bắt ghi chú (**việc 84**, mới). Chưa Xuất kho được món của nhóm (**việc 85**, mới, chốt là app cần có).

## 29/12/2026: app bản 0.0.10 (việc 51)

- **Việc 51, đạt trên app, đã chuyển Done.** Món đang giữ cho phiếu mượn không còn mang ra studio được.
- **Việc 83, đã xoá theo yêu cầu.** Đổi sang thẻ khác thì món mới không kèm ảnh của bản nháp cũ: đúng logic hiện tại, không log lại.
- Đủ các bước: [kết quả test app 29/12](app/ket-qua-2026-12-29.md).

## 29/12/2026: web bản mới, thử lại các việc đang mở

- **Việc 78, đạt, đã chuyển Done.** Tra cứu mã thẻ chung thì hiện nhóm, "Còn 13 món trong kho" và link Xem nhóm.
- **Việc 81, đạt, đã chuyển Done.** Khối này đổi tên thành "Đơn vị theo shop", chỉ còn 3 shop có hàng nhập kho và đếm theo món.
- **Vẫn còn:** việc 60 (Lý do chưa có Khác), 61 (Mục đích sử dụng chưa có Khác), 65 (chưa có Studio 5), 71 (nhập bổ sung vẫn bắt chọn khu vực), 80 (đơn vị cũ vẫn hiện ảnh chụp), 82 (chưa chia 3 kiểu gắn thẻ).
- **Chưa thử lại lần này:** việc 31, 63, 64, 77.

## 29/12/2026: Tổng quan, đếm theo món và chia 3 kiểu gắn thẻ (việc 82)

**Chưa làm.** Web vẫn có một ô "Thẻ RFID đã gán" ghi 21. Số này thật ra là số món: riêng Kho Lucky có 13 món nằm chung một nhóm, chỉ dán 1 thẻ.

- **Đúng ra:** ô "Hàng đang quản lý" ghi tổng số món, chia Thẻ riêng, Thẻ chung, Không thẻ; bấm dòng nào thì mở trang Đơn vị lọc theo dòng đó.
- **Thiết kế:** [Quản kho](https://claude.ai/artifact/CYww8QimdoLhdzDwQvEkiC#qtq), [điện thoại](https://claude.ai/artifact/CYww8QimdoLhdzDwQvEkiC#qtq-1).
- **Thử lại bằng:** QK-07, QK-50 đến QK-54, AD-85, PP-27.

## 29/12/2026: Tổng quan, Sản phẩm theo shop (việc 81)

**Đã sửa, thử lại đạt trên bản web mới cùng ngày.** Trước đó: Khối này tính cả 15 shop trong file import và hiện 4 shop chưa có món nào trong kho.

- **Đúng ra:** chỉ liệt kê shop đã có hàng nhập kho.

## 29/12/2026: ảnh đơn vị khác ảnh sản phẩm (việc 80)

**Còn lỗi.** Gắn thẻ có kèm ảnh chụp thì web lấy ảnh chụp làm ảnh chính của đơn vị, ở cả danh sách Đơn vị và trang của đơn vị. Đã thấy ở 2 đơn vị; các đơn vị khác đều thuộc sản phẩm chưa có ảnh nên không so được.

- **Đúng ra:** ảnh chính của đơn vị giống ảnh sản phẩm.
- **Đã chốt:** ảnh sản phẩm nằm đầu album và luôn là ảnh mặc định; ảnh chụp hoặc thêm xếp lần lượt phía sau.
- Việc 79 trùng nội dung, đã xoá theo yêu cầu, chỉ còn việc 80.

## Ưu tiên sửa trước: quy trình nhập kho (28/12/2026)

Đã ghi chú vào từng việc trên Hub, theo thứ tự:

1. **Việc 77:** nhập file, dòng trùng cả hai mã vẫn ra sản phẩm mới.
2. **Việc 63:** xoá sản phẩm test và sản phẩm nhập đợt cũ.
3. **Việc 64:** nhập file 83 sản phẩm, làm sau việc 77 và 63.
4. ~~Việc 69~~: đã xoá 29/12/2026, không phải lỗi.
5. **Việc 71:** nhập bổ sung vào nhóm cũ vẫn phải chọn lại khu vực.
6. **Việc 61:** thêm lựa chọn "Khác" ở Mục đích sử dụng.

Không thuộc nhập kho: việc 31, 65 (studio), 51 (mượn và studio, trên app), 60 (vận chuyển).

## 28/12/2026 (15 giờ): thử lại sau khi dev cập nhật web

**Đạt, đã chuyển Done**

- **Việc 68:** 5 món không thẻ nằm đúng ô Không thẻ, bấm vào thấy đủ.
- **Việc 70:** trang nhóm ghi 3 Đã dùng thử, 11 Còn nguyên, đúng với lúc nhập.
- **Việc 72:** tiêu hủy 1 món đỏ của nhóm, phần Khoản mượn và Xuất studio vẫn ghi Đã trả, chưa trả 0.
- **Việc 73:** lấy 2 hồng và 1 đỏ, đầu trang ghi 3 đơn vị · 1 sản phẩm.
- **Việc 74:** tiêu hủy món trong nhóm, để trống ghi chú vẫn xác nhận được.

**Còn lỗi, đã thêm ảnh vào việc**

- **Việc 69: ❎ đã xoá 29/12/2026.** Đổi sang Không thẻ thì xoá phần đang nhập: chấp nhận được, không log lại.
- **Việc 71:** nhập bổ sung vào nhóm cũ, ô Khu vực vẫn trống.
- **Việc 31:** menu của studio chỉ có Sửa và Xóa, chưa có Ngừng dùng.
- **Việc 77 (mới):** nhập file, dòng trùng cả Item ID lẫn mã canonical vẫn ra sản phẩm mới. Bật ô Cập nhật thì web chỉ nhìn Item ID, khác mã canonical vẫn ghi đè. Phần đã đúng: cùng mã canonical, khác Item ID thì ra 2 sản phẩm; để trống mã canonical vẫn nhập được.

**Chưa làm:** việc 60 và 61 (chưa có lựa chọn "Khác", đã xem cả 3 kiểu thẻ), 63 (còn 35 sản phẩm), 64, 65 (vẫn Stu 1, 2, 3). Việc 51 chờ app mới. Việc 9 để mở tới khi xong 71.

**Việc 76, quản kho vào được Cấu hình: báo nhầm, đã xoá.** Mở lại thì cả 4 trang Cấu hình, Nhân sự, Nhập file, Lý do xuất kho đều đẩy quản kho về trang của mình. Đã chốt: chỉ Admin được cấu hình. Bộ test giờ mở lại lần hai trước khi kết luận.

**Đã ghi lên web thử nghiệm:** tiêu hủy 1 món TEST-AUTO đỏ của nhóm thẻ …00A1 lúc 15:15. Nhóm từ 14 còn 13 món.

## 28/12/2026 (chiều): xem lại 8 việc đang mở và việc 75

- **Việc 9, ba hình thức quản lý tem: chạy được,** còn các lỗi 68 đến 74. Thử thêm: 2 đỏ của nhóm ra Stu 2, chuyển 1 sang Stu 3, tồn kho không đổi, mang về đủ.
- **Việc 31, xoá studio từng có hàng: sửa một phần.** Câu báo trong web đã là tiếng Việt, khuyên đổi tên thay vì xoá. Vẫn chưa có nút Ngừng dùng. Chưa bấm xoá thật.
- **Việc 51, món đang giữ trên app: chưa thử,** app điện thoại chưa có bản mới.
- **Việc 60, lý do "Khác" ở phiếu vận chuyển: chưa có.** Đang có Trả brand, Tặng / tiêu hao, Thanh lý, Từ thiện.
- **Việc 61, mục đích "Khác" ở form gắn thẻ: chưa có** (xem ở kiểu Không thẻ).
- **Việc 63, xoá sản phẩm test và sản phẩm cũ: chưa xoá.** Web còn 35 sản phẩm, đều tạo từ 15/10 đến 14/12, gồm 4 sản phẩm test.
- **Việc 64, import file sản phẩm: chưa import.** File có 83 sản phẩm, trên web chưa có sản phẩm nào trong số đó.
- **Việc 65, Studio 5: chưa làm.** Web vẫn là Stu 1, Stu 2, Stu 3.
- **Việc 75: bộ test chấm sai, web đúng.** Bộ test bỏ sót 13 món nằm trong thẻ chung. Tính đủ là 16, khớp với Tổng quan. Đã sửa câu chấm và xoá việc này trên Hub.

**Đã ghi lên web thử nghiệm:** 2 món đỏ của nhóm thẻ …00A1 ra Stu 2, 1 món chuyển sang Stu 3, rồi mang về cả hai. Tồn kho trước và sau đều là 16.

## 28/12/2026: flow gắn thẻ theo nhóm (thẻ chung) và chạy lại flow cũ

Thử trên web thử nghiệm, tài khoản PIC phụ A. App điện thoại chưa có bản mới nên không thử.

**Kết luận: flow gắn thẻ theo nhóm chạy được từ đầu tới cuối, tồn kho cộng trừ đúng, nhưng có 6 lỗi.**

### Phần đạt

- **Gắn thẻ nhóm:** 1 thẻ cho 10 món (7 hồng, 3 đỏ), tồn kho từ 5 lên 15. Báo thiếu sản phẩm, tên phân loại, HSD; Đã dùng thử bắt ghi chú.
- **Nhập bổ sung:** quét lại thẻ thì vào đúng nhóm, khoá sẵn sản phẩm. Thêm 4 hồng, nhóm thành 14 món.
- **Mang ra studio, mang về:** chọn được số lượng từng loại, không lấy quá số đang còn, lấy món HSD gần nhất trước. Mang về ghi Đã dùng thì đếm đúng.
- **Mượn:** yêu cầu, duyệt, bàn giao, nhận trả đều đúng. Món đang giữ không còn tính là lấy được.
- **Vận chuyển:** tạo phiếu từ nhóm rồi huỷ, món về lại nhóm đủ.
- **Trong menu nhóm:** báo thất lạc, tìm thấy, xuất kho, hoàn về kho, tiêu hủy từng món đều đúng số.
- **Phải bị chặn:** gỡ thẻ khi nhóm còn món; xuất kho mà chưa chọn lý do.
- **Flow cũ với món lẻ:** nhập không thẻ, studio, mượn, vận chuyển, trả brand tới Đã giao, tặng, thanh lý, hoàn về kho, tiêu hủy đều đúng số.

### Lỗi đã ghi lên Hub, nhãn web

- **Việc 68:** hàng không thẻ bị đếm vào ô Thẻ riêng.
- **Việc 69:** đang nhập Thẻ chung, bấm sang Không thẻ rồi quay lại thì mất dòng đã nhập. Đã xoá 29/12/2026, không coi là lỗi.
- **Việc 70:** món Đã dùng thử bị đếm là nguyên seal.
- **Việc 71:** nhập bổ sung vẫn bắt chọn lại khu vực.
- **Việc 72:** món đã trả rồi mới tiêu hủy thì trang nhóm ghi chưa trả 1.
- **Việc 73:** tạo phiếu vận chuyển từ nhóm, đầu trang ghi 0 sản phẩm.
- **Việc 74:** tiêu hủy món trong nhóm vẫn bắt ghi lý do. Chốt 28/12: không cần, giống món lẻ.

### Cần chốt, chưa ghi lên Hub

- Trang nhóm không hiện mã con (dạng SP-0301-01).
- Lịch sử thẻ ghi mỗi món một dòng giống hệt nhau, không nói loại nào.
- Lưu nhóm trên web khi máy quét đang có phiên chưa gửi xong: thông tin nhập dở của phiên đó bị ghi đè. Mới gặp 1 lần, cần thử lại.

### Chưa thử

Tài khoản PIC chính (phiên đăng nhập đã hết hạn), app điện thoại, và quét thẻ thật bằng máy.

### Đã ghi lên web thử nghiệm (Kho Lucky, đều là món TEST-AUTO)

- Nhóm thẻ 7E57A01228000000000000A1: nhập 14 món, tiêu hủy 1, còn 13 món trong kho.
- Từ nhóm: 4 món ra Stu 3 rồi về; 3 món cho mượn rồi trả; phiếu PX-0076 đã huỷ; 1 món báo thất lạc rồi tìm thấy, xuất tặng rồi hoàn về, sau đó tiêu hủy.
- Món …039 (không thẻ): phiếu PX-0077 trả brand, đã giao.
- Món …03A (không thẻ): ra Stu 3 rồi về, cho mượn rồi trả, phiếu PX-0075 đã huỷ, xuất tặng và thanh lý rồi hoàn về, cuối cùng tiêu hủy.
- Tồn kho từ 3 thành 16.

## 24/12/2026: việc 56, món đang giữ cho phiếu mượn

**Việc 56 (web): món đang giữ cho người mượn vẫn mang ra studio được. ✅ Đạt trên web, đã chuyển Done.**
Thử bằng tài khoản PIC phụ A, mang món 34 (đang giữ cho phiếu mượn thử) cùng món 36 ra Stu 3.

- Gõ mã món 34: web hiện ngay "Đang giữ cho phiếu mượn của …", trước khi bấm gửi.
- Bấm gửi: chỉ món 36 đi. Web báo "Đã mang 1 đơn vị ra studio. 1 đơn vị đang giữ cho phiếu mượn ở lại kho."
- Chọn theo sản phẩm: món đang giữ không hiện trong danh sách.
- Điểm nhỏ: dòng đếm vẫn ghi "2 đơn vị sẽ mang ra" dù chỉ 1 món đi. Nút bấm thì ghi đúng 1.

Việc con 51 (app điện thoại) chưa thử lại.

### Đã ghi lên web thử nghiệm

Món 36 mang ra Stu 3 rồi mang về ngay. Tồn kho trước và sau đều là 5. Không tạo hay huỷ phiếu mượn nào.

## 21/12/2026: chạy lại nhóm xuất kho và cấu hình mượn qua link

Hai phần này trước đó dừng giữa chừng vì bộ test tìm chữ cũ, web không hỏng. Đã sửa bộ test và chạy lại.

- **Cấu hình mượn qua link (AD-30): ✅ Đạt.** Đang đặt 5 đơn vị, 30 ngày. Web đã đổi tên ô thành "Số đơn vị cùng lúc".
- **Nhóm xuất kho (RK): 15 đạt, 1 cần chốt.** Trả brand, tặng, thanh lý, hoàn về kho đều đúng.
- **Việc 59: ❎ Đã xoá, vì đổi quy tắc.** Tiêu hủy mà để trống lý do vẫn được, đúng như chốt lại 21/12/2026.
- **⚠️ Cần chốt:** web đã bỏ lý do "Xuất kho (lý do khác)". Ba lý do còn lại đều không bắt ghi chú.

### Đã ghi lên web thử nghiệm (đều là món TEST-AUTO)

- 13:09 đến 13:10: món 2A, phiếu PX-0064 trả brand, đã giao.
- 13:11 đến 13:12: món 2D xuất tặng, hoàn về kho, rồi xuất lại.
- 13:12: món 2C tiêu hủy. 13:13: món 2B thanh lý.
- Sau đó: món 28 tiêu hủy, để trống lý do, để kiểm lại bước này.

Tồn kho từ 22 còn 17. Các món này không đưa lại kho.

## 21/12/2026: app điện thoại bản mới

File app: `BKHUB_v0.0.9-dev (1).apk`, nhận 21/12 lúc 11:08. Thử trên điện thoại ảo, tài khoản PIC phụ A, đối chiếu với web thử nghiệm. App vẫn ghi số bản 0.0.9-dev như file cũ.

**Việc 48: nhập hàng thẳng trên app không lưu được. ✅ Đạt, đã chuyển Done.**
Nhập 2 thẻ, bấm Thêm đơn vị rồi Gán. App báo "Đã gắn 2 thẻ", web tăng từ 14 lên 16 món trong kho, giờ nhận đúng 11:33.

**Việc 50: gửi thẻ lên web thì phải chọn lại sản phẩm và khu vực. ✅ Đạt, đã chuyển Done.**
Chọn sản phẩm trên app (khu vực app để sẵn Kho Lucky) rồi bấm Gửi. Mở form trên web đã điền sẵn đúng cả hai.

**Việc 52: danh sách Khoản mượn ghi hạn trả sớm 1 ngày. ✅ Đạt, đã chuyển Done.**
Phiếu của món 7E57…04: app ghi hạn 25/12, web cũng ghi 25/12. Chỉ xem phiếu có sẵn, không tạo phiếu mới.

**Việc 54: món đã ở studio thì báo lỗi bằng tiếng Anh. ✅ Đạt, đã chuyển Done.**
App báo "Món …000024 đang ở Stu 3 rồi. Chưa món nào được gửi."

**Việc 44: ❎ Đã xoá, vì đổi quy tắc.**
Nhập file sản phẩm mà để trống mã canonical thì vẫn cho nhập. Chỉ cần cảnh báo khi trùng mã, và web đã làm đúng phần này.

**Việc 57 và 58: ❎ Đã xoá, vì bộ test chấm nhầm chứ web không lỗi.**
Bộ test chỉ nhận ra thẻ thử có mã đầu 5346, nên báo "thẻ lạ" với các thẻ thử đầu 7E57A0. Các thẻ này đúng là của sản phẩm TEST-AUTO. Bộ test đã sửa để so theo tên sản phẩm. Thử lại lúc 12:13: 20 thẻ để chọn, đều đúng sản phẩm.

### Đã ghi lên web thử nghiệm

- 11:23 đến 11:27: món 24 mang ra Stu 3 rồi mang về, làm 2 lần. Món đã về kho.
- 11:31: gỡ 2 thẻ thật (…4321 và …A893) khỏi màn Gắn thẻ, đã hỏi trước. Hai thẻ này quét bằng máy Chainway chiều 18/12, chưa gắn với hàng nào. Sau lần bấm Gửi lúc 11:35 chúng không còn trong danh sách chờ trên web, cần dùng thì quét lại.
- 11:33: gắn 2 thẻ thử 7E57A01221…01 và …02, để lại trong kho.
- 11:36: đăng ký 2 thẻ thử 7E57A01221…03 và …04, để lại trong kho.

Tồn kho từ 14 thành 18, đúng bằng 4 thẻ thử vừa thêm.

- 12:13 đến 12:14: cho mượn thử món 7E57A01218…05 để kiểm lại câu chấm của việc 57, 58. Món đã trả, tồn kho giữ nguyên 22.

## 18/12/2026

Bản web: `index-DpXuC596.js`. Tài khoản: Lucky, PIC chính. Trang Chi tiết tồn kho xem thêm bằng Admin.

**Việc 26: tặng hàng tại kho, lịch sử ghi nhầm là giao qua vận chuyển. ✅ Đạt, đã chuyển Done.**
Xuất món 28 với lý do Tặng / tiêu hao. Lịch sử thẻ ghi "Đã tặng / tiêu hao tại kho". Tồn kho 15 còn 14.

**Việc 30: bỏ dòng "Trong 30 ngày qua" ở Chi tiết tồn kho. ✅ Đạt, đã chuyển Done.**
Admin và Lucky mở trang đều không còn dòng này. Biểu đồ và bảng đối soát bên dưới vẫn đủ.

**Việc 35: báo thất lạc bị mất lý do. ⚠️ Đạt một phần. Trên Hub đã được chuyển Done.**
- Đã đổi: nút Báo thất lạc không còn nằm trong hộp sửa, nên không còn chuyện gõ lý do rồi bị mất.
- Còn thiếu: hộp "Báo 1 đơn vị thất lạc?" không có ô để ghi lý do.
- Cách đang dùng được: bấm sửa, gõ "quên ở bàn live", bấm Lưu, rồi mới báo thất lạc. Tab Thất lạc hiện đúng câu đó, nhưng trang của món thì không.

**Việc 27: thanh lý hàng, lịch sử chỉ ghi "khác". ✅ Đạt, đã chuyển Done.**
Lịch sử giờ ghi "Đã xuất kho: Thanh lý".

**Việc 13: huỷ phiếu trả brand thì món ở studio bị tính nhầm là đã về kho. ✅ Đạt, đã chuyển Done.**
Theo lần test tự động 14:39 cùng ngày: huỷ phiếu xong, món quay về đúng Stu 3.

**Việc 19: lịch sử không ghi món đi từ studio nào sang studio nào. ✅ Đạt, đã chuyển Done.**
Lịch sử giờ ghi rõ "Chuyển studio: Stu 3 → Stu 1".

**Việc 46 và 47: ❎ Đã xoá, vì bộ test chấm nhầm chứ web không lỗi.**
- 46: ô lọc vị trí studio không còn ghi sẵn số món, nhưng chọn studio nào vẫn ra đúng món của studio đó.
- 47: tạo phiếu trả brand mà chưa giao thì món vẫn nằm ở studio là đúng. Bộ test đã sửa lại theo cách này.

### Đã ghi lên web thử nghiệm

- 17:06 đến 17:09: món 27 mang ra Stu 3 và báo thất lạc, làm 2 lần. Cả hai lần đã báo tìm thấy, món về kho.
- 17:10: xuất món 28 lý do Tặng. 17:11 hoàn về kho.
- 17:13: xuất món 28 lý do Thanh lý. 17:14 hoàn về kho.
- 17:30: thử lại câu chấm của việc 47. Món 27 mang ra Stu 3, tạo phiếu PX-0054 rồi huỷ, 17:31 mang món về.

Tồn kho trước và sau khi thử đều là 15.
