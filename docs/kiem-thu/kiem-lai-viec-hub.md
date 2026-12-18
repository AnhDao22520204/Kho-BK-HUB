# Kiểm lại các việc trên Hub

[← Về bộ kịch bản kiểm thử](README.md)

Dev sửa xong việc nào thì thử lại trên web thử nghiệm (staging) và ghi ở đây. Đạt mới chuyển Done.

## 18/12/2026

Bản web: `index-DpXuC596.js`. Tài khoản: Lucky, PIC chính. Trang Chi tiết tồn kho xem thêm bằng Admin.

**[Việc 26](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-26/): tặng hàng tại kho, lịch sử ghi nhầm là giao qua vận chuyển. ✅ Đạt, đã chuyển Done.**
Xuất món 28 với lý do Tặng / tiêu hao. Lịch sử thẻ ghi "Đã tặng / tiêu hao tại kho". Tồn kho 15 còn 14.

**[Việc 30](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-30/): bỏ dòng "Trong 30 ngày qua" ở Chi tiết tồn kho. ✅ Đạt, đã chuyển Done.**
Admin và Lucky mở trang đều không còn dòng này. Biểu đồ và bảng đối soát bên dưới vẫn đủ.

**[Việc 35](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-35/): báo thất lạc bị mất lý do. ⚠️ Đạt một phần. Trên Hub đã được chuyển Done.**
- Đã đổi: nút Báo thất lạc không còn nằm trong hộp sửa, nên không còn chuyện gõ lý do rồi bị mất.
- Còn thiếu: hộp "Báo 1 đơn vị thất lạc?" không có ô để ghi lý do.
- Cách đang dùng được: bấm sửa, gõ "quên ở bàn live", bấm Lưu, rồi mới báo thất lạc. Tab Thất lạc hiện đúng câu đó, nhưng trang của món thì không.

**[Việc 27](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-27/): thanh lý hàng, lịch sử chỉ ghi "khác". ✅ Đạt, đã chuyển Done.**
Lịch sử giờ ghi "Đã xuất kho: Thanh lý".

**[Việc 13](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-13/): huỷ phiếu trả brand thì món ở studio bị tính nhầm là đã về kho. ✅ Đạt, đã chuyển Done.**
Theo lần test tự động 14:39 cùng ngày: huỷ phiếu xong, món quay về đúng Stu 3.

**[Việc 19](https://hub.trysyncore.xyz/syncore-team/browse/QUNLKHOBK-19/): lịch sử không ghi món đi từ studio nào sang studio nào. ✅ Đạt, đã chuyển Done.**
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
