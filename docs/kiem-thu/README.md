# Kịch bản kiểm thử BK HUB

[← Về mục lục](../../README.md)

Bộ kịch bản kiểm thử hệ thống thử nghiệm **BK HUB** (https://sampleflow.trysyncore.xyz). Mỗi tài khoản có một kịch bản riêng, viết theo đúng việc vai đó làm hằng ngày.

| # | Kịch bản | Tài khoản | Vai trò trong hệ thống | Trang | Trọng tâm |
|---|---|---|---|---|---|
| 1 | [Admin](01-admin.md) | admin@sampleflow.local | Admin | `/panel` | Cấu hình, danh mục, nhân sự, nhập file, truy vết |
| 2 | [Quản kho](02-quan-kho.md) | phung@sampleflow.local | Quản kho | `/head` | Dashboard cả 3 kho, duyệt, cảnh báo, báo cáo |
| 3 | [PIC chính](03-pic-chinh.md) | lucky@sampleflow.local | PIC chính · Kho Lucky | `/staff` | Nhập kho, xuất studio, cho mượn, vận chuyển, rời kho |
| 4 | [PIC phụ](04-pic-phu.md) | khang@sampleflow.local | PIC phụ · Kho Lucky | `/staff` | Thao tác hằng ngày, các trường hợp bị chặn vì không đủ quyền |

Mật khẩu tài khoản test không ghi trong tài liệu: hỏi người phụ trách môi trường thử nghiệm.

**Thêm:**
- [UAT · nghiệm thu người dùng](uat/README.md): kịch bản nghiệp vụ trọn vẹn cho 4 tài khoản, có bản đồ **lịch sử lưu ở đâu, hiển thị ở đâu** và bảng ký nghiệm thu.
- [Kết quả test tự động mới nhất](ket-qua/moi-nhat.md): do harness `tools/staging/run.py` chạy trên staging ([cách hoạt động](../harness/staging.md)).
- [Chi tiết kết quả: lỗi thật và phần chấm nhầm](chi-tiet-ket-qua.md): cách test, bằng chứng và kết quả đúng của từng lỗi cần giải thích.
- Luân chuyển giữa các studio: mục [3b trong kịch bản PIC chính](03-pic-chinh.md#3b-luân-chuyển-giữa-các-studio) (ST-01 → ST-11).

## Lỗi nặng nhất tìm được khi khảo sát (14/12/2026)

| Mức | Nội dung | Kịch bản |
|---|---|---|
| Cao | PIC chính và PIC phụ mở `/panel/samples` thấy sản phẩm của cả 3 kho | PC-04, PP-04 |
| Cao | Số liệu lệch giữa các trang: Tổng quan "Trong kho 6" và Tồn kho "5"; Tổng quan "Đang ở studio 2" nhưng trang Xuất studio trống | AD-80, AD-81, QK-08, QK-09 |
| Cao | Đưa món đang ở studio vào phiếu vận chuyển: hệ thống tự ghi đã về kho; huỷ phiếu thì món thành "Trong kho" dù vẫn ở studio ([chi tiết](chi-tiet-ket-qua.md)) | ST-12, ST-13 |
| Trung bình | Luân chuyển giữa các studio không để lại dấu "từ studio nào"; nhật ký thao tác không ghi giá trị cũ → mới | ST-06, LS-03 |
| Trung bình | PIC chính mở được `/head`; PIC phụ mở được trang Nhân viên của tôi và có nút Xoá phiếu mượn | PC-06, PP-06, PP-19 |
| Trung bình | Chưa có mốc cảnh báo 1 năm; còn Minigame trong mục đích sử dụng; chưa có lý do Chuyển kho; chưa đặt xe được | AD-29, AD-53, AD-59, AD-39 |
| Thấp | Phiếu mượn quá hạn trả vẫn chờ duyệt; phiếu vận chuyển để 13 ngày không cảnh báo; thông báo cận date lặp mỗi ngày | QK-26, QK-22, QK-47 |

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
