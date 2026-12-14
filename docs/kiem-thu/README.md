# Kịch bản kiểm thử BK HUB

[← Về mục lục](../../README.md)

Bộ kịch bản kiểm thử hệ thống thử nghiệm **BK HUB** (https://sampleflow.trysyncore.xyz). Mỗi tài khoản có một kịch bản riêng, viết theo đúng việc vai đó làm hằng ngày.

| # | Kịch bản | Tài khoản | Vai trò trong hệ thống | Trang | Trọng tâm |
|---|---|---|---|---|---|
| 1 | [Admin](01-admin.md) | admin@sampleflow.local | Admin | `/panel` | Cấu hình, danh mục, nhân sự, nhập file, truy vết |
| 2 | [Quản kho](02-quan-kho.md) | phung@sampleflow.local | Quản kho | `/head` | Dashboard cả 3 kho, duyệt, cảnh báo, báo cáo |
| 3 | [PIC chính](03-pic-chinh.md) | lucky@sampleflow.local | PIC chính · Kho Lucky | `/staff` | Nhập kho, xuất studio, cho mượn, vận chuyển, rời kho |
| 4 | PIC phụ *(đang viết)* | khang@sampleflow.local | PIC phụ · Kho Lucky | `/staff` | Thao tác hằng ngày, các trường hợp bị chặn vì không đủ quyền |

Mật khẩu tài khoản test không ghi trong tài liệu: hỏi người phụ trách môi trường thử nghiệm.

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
