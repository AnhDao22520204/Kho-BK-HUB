# Kịch bản kiểm thử BK HUB

[← Về mục lục](../../README.md)

Bộ kịch bản kiểm thử hệ thống thử nghiệm **BK HUB** ((link staging nội bộ)). Mỗi tài khoản có một kịch bản riêng, viết theo đúng việc vai đó làm hằng ngày.

| # | Kịch bản | Tài khoản | Vai trò trong hệ thống | Trang | Trọng tâm |
|---|---|---|---|---|---|
| 1 | [Admin](01-admin.md) | tài khoản Admin | Admin | `/panel` | Cấu hình, danh mục, nhân sự, nhập file, truy vết |
| 2 | [Quản kho](02-quan-kho.md) | tài khoản Quản kho | Quản kho | `/head` | Dashboard cả 3 kho, duyệt, cảnh báo, báo cáo |
| 3 | [PIC chính](03-pic-chinh.md) | tài khoản PIC chính | PIC chính · Kho Lucky | `/staff` | Nhập kho, xuất studio, cho mượn, vận chuyển, rời kho |
| 4 | [PIC phụ](04-pic-phu.md) | tài khoản PIC phụ | PIC phụ · Kho Lucky | `/staff` | Thao tác hằng ngày, các trường hợp bị chặn vì không đủ quyền |

Mật khẩu tài khoản test không ghi trong tài liệu: hỏi người phụ trách môi trường thử nghiệm.

**Thêm:**
- [UAT · nghiệm thu người dùng](uat/README.md): kịch bản nghiệp vụ trọn vẹn cho 4 tài khoản, có bản đồ **lịch sử lưu ở đâu, hiển thị ở đâu** và bảng ký nghiệm thu.
- [UAT cho app trên điện thoại](app/README.md): 45 bước riêng cho app. [Kết quả 29/12/2026, bản 0.0.10](app/ket-qua-2026-12-29.md): chạy thêm 30/12, tổng 29 đạt, 4 không đạt, 1 cần xem lại, 11 bước chờ máy Chainway.
- [Kiểm lại các việc trên Hub](kiem-lai-viec-hub.md): dev sửa xong thì thử lại, đạt mới chuyển Done.
- [Kết quả test tự động mới nhất](ket-qua/moi-nhat.md): do harness `tools/staging/run.py` chạy trên staging ([cách hoạt động](../harness/staging.md)).
- Thẻ chung, một thẻ cho cả nhóm: mục [2b trong kịch bản PIC chính](03-pic-chinh.md#2b-thẻ-chung-một-thẻ-cho-cả-nhóm) (TN-01 → TN-27).
- Luân chuyển giữa các studio: mục [3b trong kịch bản PIC chính](03-pic-chinh.md#3b-luân-chuyển-giữa-các-studio) (ST-01 → ST-13).

## Lỗi còn mở (30/12/2026)

| Lỗi | Trường hợp | Việc |
|---|---|---|
| Form gắn thẻ còn bắt nhập Hạn sử dụng | PC-71, TN-28 | 90 |
| Thẻ đang chờ bị điền sẵn sản phẩm của nhóm vừa lưu | TN-26 | 87 |
| App: quét lại thẻ của nhóm đang có thì không gửi được | APP-44 | 89 |
| Món của nhóm vừa bị người khác lấy: báo lỗi tiếng Anh | TN-25 | 88 |
| Thẻ chung: ảnh gửi từ app không vào nhóm | TN-06, APP-41 | 86 |
| App: chưa Xuất kho được món của nhóm | APP-40 | 85 |
| App: tiêu hủy vẫn bắt nhập ghi chú | APP-35 | 84 |
| Nhập bổ sung vào nhóm vẫn phải chọn lại khu vực | TN-05 | 71 |
| Tổng quan chưa chia 3 kiểu gắn thẻ | QK-07, AD-85, PP-27 | 82 |
| Ảnh đơn vị khác ảnh sản phẩm | PC-68 | 80 |
| Chưa có lựa chọn "Khác" | PC-69 | 60, 61 |
| Studio chưa có nút Ngừng dùng | AD-86 | 31 |

**Chờ nhóm chốt:** mốc cảnh báo 1 năm (AD-29), Minigame (AD-53), lý do Chuyển kho (AD-59), khoá đặt xe (AD-39), PIC phụ có được xoá phiếu mượn không (PP-19), phiếu quá hạn trả vẫn duyệt được (QK-26).

**Đã sửa từ đợt khảo sát 14/12:** PIC thấy hàng kho khác (PC-04, PP-04), số liệu lệch giữa các trang (AD-80, AD-81), huỷ phiếu làm món ở studio thành trong kho (ST-13), chuyển studio không ghi từ đâu (ST-06).

## Cách viết và cách ghi kết quả

Mỗi trường hợp thuộc một trong 5 loại:

| Loại | Kiểm tra gì |
|---|---|
| **Đúng** | Làm đủ bước theo luồng chuẩn, hệ thống ghi nhận đúng |
| **Chặn** | Thiếu dữ liệu, sai thứ tự, dữ liệu không hợp lệ thì hệ thống phải chặn và báo rõ lý do |
| **Biên** | Giới hạn số lượng, đúng mốc ngày, quá hạn, bấm trùng, nhiều người cùng thao tác |
| **Quyền** | Chỉ thấy và chỉ làm được trong phạm vi của vai mình |
| **Số liệu** | Tồn kho, dashboard, nhật ký khớp nhau sau thao tác |

Cột **Kết quả** ghi một trong: `Đạt` · `Không đạt` · `Chưa test` · `Bị chặn` (chưa test được vì thiếu điều kiện). Khi `Không đạt`, ghi thêm mô tả, ảnh chụp màn hình và mã đơn vị / mã phiếu liên quan.

## Nguyên tắc chung khi test

- Môi trường này cả nhóm dùng chung. Dữ liệu tự tạo đặt tên bắt đầu bằng `TEST` (ví dụ `TEST Kem chống nắng`), để dễ lọc và dọn.
- Không xoá, không đổi tên dữ liệu không phải của mình. Chỉ thử xoá / đổi tên trên mục `TEST` vừa tạo.
- Cấu hình nào đổi để test thì ghi lại giá trị cũ và **đặt lại ngay** sau khi test xong.
- Mỗi lỗi tìm được: đối chiếu với tài liệu (FR, BR) và danh sách vấn đề mở ([van-de-mo.md](../../issues/van-de-mo.md)) để biết đó là lỗi hay là điểm chưa chốt.
