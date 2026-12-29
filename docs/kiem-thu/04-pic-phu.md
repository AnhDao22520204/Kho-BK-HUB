# Kịch bản kiểm thử 4 · PIC phụ

[← Về bộ kịch bản](README.md)

| | |
|---|---|
| Tài khoản | tài khoản PIC phụ (vai trò PIC phụ, Kho Lucky, quản lý là Lucky) |
| Trang | /staff |
| Trọng tâm | Người làm hằng ngày ở kho: quét nhanh, ít bước, không nhầm; các thao tác **không được** làm thì phải bị chặn; mọi việc đều ghi tên PIC phụ A trong nhật ký để Lucky và Quản kho theo dõi |
| Khảo sát | 14/12/2026 (chỉ xem, chưa thao tác) |
| Tài liệu liên quan | FR-02, FR-17 → FR-34 · BR-02, BR-13 → BR-26 |

Các nghiệp vụ nhập / xuất giống PIC chính đã viết chi tiết ở [kịch bản 3](03-pic-chinh.md). Kịch bản này **chạy lại các luồng chính bằng tài khoản PIC phụ A** và tập trung vào hai việc: làm hằng ngày có nhanh và đúng không, và PIC phụ A có bị chặn đúng chỗ không.

## 0. Chuẩn bị

| Bước | Việc cần làm |
|---|---|
| 0.1 | Ghi lại số liệu đầu buổi. Ngày 14/12/2026 PIC phụ A thấy giống Lucky: Thẻ RFID đã gán 1 · Sản phẩm 2 · đang trong kho 1 · 2 đơn vị Dove (PIC phụ = PIC phụ A) · 10 thông báo mới |
| 0.2 | Dùng máy cầm tay Chainway và điện thoại (PIC phụ A thường quét ở kho, không ngồi máy tính) |
| 0.3 | Mở thêm cửa sổ ẩn danh đăng nhập Lucky để kiểm tra Lucky thấy ngay việc PIC phụ A làm |

## 1. Phạm vi và quyền

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PP-01 | Đúng | Đăng nhập, xem menu | Giống PIC chính nhưng **không có** mục Nhân viên. Ngày 14/12/2026: đúng | |
| PP-02 | Quyền | Mở `/head` | Bị chuyển về `/staff`. Ngày 14/12/2026: đúng (khác Lucky, Lucky vào được) | |
| PP-03 | Quyền | Mở `/panel/config`, `/panel/team`, `/panel/import` | Bị chặn. Ngày 14/12/2026: bị chuyển về `/panel/samples` | |
| PP-04 | Quyền | Mở `/panel/samples` | **Ngày 14/12/2026 vào được và thấy 20 sản phẩm của cả 3 kho.** Phải bị chặn hoặc chỉ thấy Kho Lucky. Ghi **Không đạt** nếu vẫn vậy (cùng lỗi với PC-04) | |
| PP-05 | Quyền | Mở `/panel/stock` | Ngày 14/12/2026 vào được, số liệu chỉ Kho Lucky (đúng phạm vi). Ghi nhận PIC phụ có nên vào giao diện `/panel` không | |
| PP-06 | Quyền | Đăng nhập PIC phụ, xem menu | Menu không có mục Nhân viên. Chốt 15/12/2026: **Đạt** (gõ thẳng link `/staff/mine/staff` thì trang vẫn mở, chỉ ghi nhận) | |
| PP-07 | Quyền | Mở `/staff/samples/new` | Bị chặn như PIC chính | |
| PP-08 | Quyền | Dán link sản phẩm / tra EPC đơn vị của Kho Mit | Xem được để biết hàng ở đâu, nhưng mọi nút thao tác đều khoá | |
| PP-09 | Quyền | Đăng nhập Lucky gỡ PIC phụ A khỏi "Nhân viên của tôi", rồi quay lại tài khoản PIC phụ A | PIC phụ A không còn thấy hàng của shop Lucky. Thêm lại ngay sau khi test | |

## 2. Việc hằng ngày: nhận hàng, gắn thẻ

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PP-10 | Đúng | Gắn thẻ 3 đơn vị `TEST` bằng máy cầm tay | Đơn vị có Người gán = PIC phụ A, PIC phụ = PIC phụ A; tồn kho +3; Lucky thấy ngay | |
| PP-11 | Biên | Gắn thẻ một lô **20 món cùng sản phẩm** | Chỉ nhập thông tin một lần cho cả lô; ghi lại thời gian làm xong (để biết có đủ nhanh cho kho không) | |
| PP-12 | Biên | Mất mạng giữa chừng khi đang gắn thẻ (tắt wifi vài giây) | Không mất dữ liệu đã nhập; bật lại mạng thì lưu tiếp hoặc báo rõ chưa lưu | |
| PP-13 | Biên | Dùng trên **điện thoại** (màn hẹp) | Form đọc được, nút bấm được bằng ngón tay, không phải cuộn ngang để thấy nút Lưu | |
| PP-14 | Chặn | Gắn thẻ cho sản phẩm thuộc shop không do Lucky phụ trách | Bị chặn hoặc không tìm thấy sản phẩm | |
| PP-15 | Chặn | Quét thẻ đã gắn; bỏ trống ô bắt buộc | Bị chặn như PC-10, PC-12 | |

## 3. Việc hằng ngày: xuất, mượn, vận chuyển

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PP-16 | Đúng | Mang 2 đơn vị ra studio, rồi mang về (chọn tình trạng sử dụng) | Tồn kho trừ rồi cộng lại; nhật ký ghi PIC phụ A | |
| PP-16s | Đúng | Giữa phiên chuyển 1 đơn vị từ Stu 3 sang Stu 1, rồi mang về. Chạy đủ bộ **ST-01 → ST-11** trong [kịch bản PIC chính](03-pic-chinh.md#3b-luân-chuyển-giữa-các-studio) bằng tài khoản PIC phụ A | Tồn không đổi khi chuyển; lịch sử ghi PIC phụ A và ghi rõ studio cũ → mới | |
| PP-17 | Đúng | Tạo yêu cầu mượn cho người mượn, bàn giao, ghi nhận trả | Đúng như PC-32 → PC-36 | |
| PP-18 | Quyền | PIC phụ A **duyệt** phiếu mượn (bulk bar ngày 14/12/2026 có nút Duyệt) | Theo chốt 04/12 "ai cũng duyệt được": được. Ghi lại kết quả thật | |
| PP-19 | Quyền | PIC phụ A **Xoá** phiếu mượn (bulk bar ngày 14/12/2026 có nút Xoá) | Ghi nhận PIC phụ có nên xoá phiếu không. Đề xuất: chỉ Huỷ, không Xoá; nếu xoá được thì hỏi lại người chốt | |
| PP-20 | Đúng | Tạo phiếu vận chuyển trả brand; khi shipper tới, chụp ảnh lúc đưa hàng bằng điện thoại ngay trong mục Ảnh & video bàn giao shipper, xác nhận đã bàn giao | Ảnh tải lên từ điện thoại được; phiếu đi đúng các bước | |
| PP-21 | Biên | Phiếu PX-0003 PIC phụ A tạo từ 01/12 vẫn "Đang chuẩn bị" | PIC phụ A tiếp tục được hoặc huỷ được; nhắc việc còn dở (nếu có) | |
| PP-22 | Chặn | Mang ra studio / cho mượn đơn vị đang trong phiếu vận chuyển (đơn vị Dove "Chờ xuất kho") | Bị chặn | |

## 4. Theo dõi và thông báo

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| PP-23 | Đúng | Thông báo (10 mới) | Chỉ có thông báo liên quan hàng PIC phụ A phụ trách | |
| PP-24 | Số liệu | Dashboard PIC phụ A so với dashboard Lucky | Giống nhau nếu PIC phụ A phụ trách toàn bộ shop của Lucky; khác nhau thì giải thích được | |
| PP-27 | Số liệu | Tổng quan, ô **Hàng đang quản lý** | Chỉ đếm món của shop mình phụ trách, chia Thẻ riêng, Thẻ chung, Không thẻ; giống số của Lucky | Chờ [việc 82](kiem-lai-viec-hub.md) |
| PP-25 | Đúng | **Tra cứu**: dán nhiều EPC (mỗi dòng một mã) | Hiện đúng từng đơn vị; mã không tồn tại báo "không xác định" | |
| PP-26 | Số liệu | Sau mỗi thao tác ở phần 2, 3 | Nhật ký ra / vào kho ghi đúng tên PIC phụ A; Lucky và Quản kho A thấy cùng số | |

## 5. Lỗi và điểm lệch đã thấy khi khảo sát (14/12/2026)

| Mã TC | Nội dung | Liên quan |
|---|---|---|
| PP-04 | PIC phụ mở `/panel/samples` thấy sản phẩm cả 3 kho | FR-02, BR-02 |
| PP-19 | PIC phụ có nút Xoá phiếu mượn | FR-30 |
