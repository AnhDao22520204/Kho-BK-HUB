# 2. Tổ chức kho và vị trí

[← Về mục lục](../../README.md)

## 2.1. Sơ đồ vị trí hiện tại

Hàng mẫu nằm trong một tòa nhà, được chia theo **tầng (lầu)**. Mỗi tầng có một vai trò riêng:

| Tầng | Vai trò | Ghi chú |
|---|---|---|
| **Trệt** | Khu nhận hàng | Brand giao hàng về đây trước. Hàng chưa được tính vào kho nào cho đến khi PIC nhận và dán tem |
| **Lầu 6 (L6)** | Kho **LUCKY** và kho **MIN** | Hai kho chung một tầng nhưng quản lý tách biệt, mỗi kho có người phụ trách riêng |
| **Lầu G** | Kho **MIT** | |
| **Lầu 2** | Studio **ST2** | Phòng livestream |
| **Lầu 3** | Studio **ST3** | Phòng livestream |
| **Lầu 5** | Studio **ST5** | Phòng livestream |

Quy định về vị trí:

- **Một kho tương ứng với một khu trên một tầng.** Hệ thống chỉ cần ghi hàng đang ở kho nào hoặc studio nào; chưa cần quản lý chi tiết đến từng kệ.
- **Studio được chọn ngay lúc quét xuất hàng đi live.** Ví dụ khi xuất hàng cho phiên live ở phòng ST3, nhân viên chọn ST3 khi quét.
- **Live Daily** thường diễn ra ở ST2 và ST3. Hàng của Live Daily có thể được chuyển qua lại giữa các phòng live; mỗi lần chuyển đều phải cập nhật vị trí.
- **Hàng trả về sau live** (cả hàng đã dùng và chưa dùng) có thể được để chung tại studio, không cần chia vị trí chi tiết. Khi đưa về kho thì quét để cập nhật lại vị trí.

## 2.2. Ba kho và phạm vi phụ trách

Mỗi kho phụ trách một nhóm shop. Theo danh sách shop hiện tại (file mm_shop_info_PIC, đồng bộ ngày 10/11/2026, 1.068 shop):

| Kho | Tầng | Số shop | Nhóm ngành chủ yếu |
|---|---|---|---|
| **MIN** | Lầu 6 | 438 | Thời trang (Fashion) và Sức khỏe & Sắc đẹp (HB) |
| **MIT** | Lầu G | 409 | Sức khỏe & Sắc đẹp (HB) và Điện tử, điện gia dụng (ELHA) |
| **LUCKY** | Lầu 6 | 157 | Tiêu dùng nhanh (FMCG) và Mẹ & Bé (MKB) |
| *Chưa gán kho* | | 64 | Cần bổ sung kho trước khi đưa vào sử dụng |

Mỗi kho có:

- **1 PIC chính** (người phụ trách chính của kho): Lucky, Min, Mít.
- **Nhiều PIC phụ**, không giới hạn số lượng. PIC phụ cùng PIC chính quản lý chung mọi shop của PIC chính, không chia shop riêng cho từng người (chốt 16/12/2026).
- **1 máy quét RFID cầm tay.**

## 2.3. Mở rộng sau này

Hệ thống được thiết kế để thêm được tòa, tầng, kho và studio mới mà không phải thay đổi cách làm:

- **Super Admin** tạo kho mới trên trang ADMIN bằng cách nhập: tòa, tầng, tên kho, PIC chính và các PIC phụ.
- Studio mới được thêm theo tầng.
- Không cho xoá một kho khi kho đó vẫn còn shop, còn người phụ trách hoặc còn máy quét. Phải chuyển shop và gỡ người, máy quét trước.
