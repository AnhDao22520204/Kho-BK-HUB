# UAT 1 · Admin

[← Về UAT](README.md)

| | |
|---|---|
| Người nghiệm thu | Admin hệ thống |
| Trang | /panel |
| Mục tiêu | Dựng đủ mọi thứ để 3 kho bắt đầu dùng được: kho, người, quyền, danh mục, cấu hình, dữ liệu shop; khi có sự cố thì truy vết được |
| Chuẩn bị | File mẫu Người dùng, Vị trí, Thương hiệu, Sản phẩm; mọi mục tự tạo đặt tên `TEST`; ghi lại cấu hình cũ trước khi đổi |
| Ký hiệu lịch sử | H1 → H9 xem [bản đồ lịch sử](README.md#2-lịch-sử-lưu-ở-đâu-hiển-thị-ở-đâu) |

---

## UAT-AD-01 · Dựng kho và vị trí

| Mức | Bắt buộc |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Vị trí kho: kiểm 3 kho Lucky, Min, Mit có khu vực | Đủ, đúng tên |
| 2 | Vị trí studio: có Stu 1, Stu 2, Stu 3 | Đủ; mỗi studio hiện số món đang ở đó |
| 3 | Thêm `TEST Stu 9`, đổi tên, rồi ngừng dùng | Không xoá được khi còn món đang ở đó |

**Lịch sử phải thấy:** H4 có dòng tạo / sửa vị trí.

---

## UAT-AD-02 · Người dùng và phân quyền

| Mức | Bắt buộc · Tự động: PC-05, PC-06, PP-02 → PP-07, QK-03 |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Nhân sự: kiểm 4 vai đúng người (Quản kho A Quản kho, Lucky PIC chính, PIC phụ A PIC phụ) | Đúng |
| 2 | Tạo tài khoản `TEST`, gán PIC phụ Kho Lucky; đăng nhập thử | Menu đúng vai, chỉ thấy Kho Lucky |
| 3 | Đổi vai sang PIC chính; khoá tài khoản | Menu đổi; khoá thì không đăng nhập được |
| 4 | Đối chiếu bảng phân quyền trong [docs/tom-tat/03](../../tom-tat/03-vai-tro-va-phan-quyen.md) với kết quả tự động | Khớp |

**Lịch sử phải thấy:** H4 `team · invite`, `· update` kèm người Admin.
**Kết quả 14/12/2026 (tự động):** phân quyền rộng hơn thiết kế ở 4 chỗ (G1, G6).

---

## UAT-AD-03 · Danh mục dùng chung

| Mức | Bắt buộc |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Thương hiệu, Shop, Mục đích sử dụng, Tình trạng nhập hàng, Lý do xuất kho | Đủ mục theo tài liệu |
| 2 | Bật "Bắt buộc ghi chú" cho tình trạng Hư hỏng | Form gắn thẻ chặn khi thiếu ghi chú |
| 3 | Đổi tên một mục `TEST` đang được dùng | Món đã dùng mục đó vẫn hiện đúng |

---

## UAT-AD-04 · Cấu hình cảnh báo, mượn qua link, vận chuyển

| Mức | Bắt buộc |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Mốc cận date 90 ngày; lưu kho cam 90, đỏ 270 | Đúng recap 04/12; có thêm mốc nhắc 1 năm |
| 2 | Tạm hạ mốc lưu kho xuống 30 / 50 ngày | Cần chú ý hiện món đúng màu; đặt lại 90 / 270 sau khi thử |
| 3 | Mượn qua link: tối đa 5 mẫu, 30 ngày | Người xin mẫu thứ 6, hoặc 31 ngày, bị chặn |
| 4 | Vận chuyển: cài GHN / Viettel Post, khoá cài đặt máy chủ | Đặt được xe Grab / Ahamove / Lalamove |
| 5 | Mục đích sử dụng còn Minigame? Lý do xuất có Chuyển kho? | Theo chốt: không Minigame (ISS-20), có Chuyển kho (ISS-19) |

**Lịch sử phải thấy:** H4 `settings · update` có **giá trị cũ → mới** (để biết ai đổi mốc từ bao nhiêu sang bao nhiêu).

---

## UAT-AD-05 · Nhập dữ liệu shop, PIC, sản phẩm bằng file

| Mức | Bắt buộc |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập theo thứ tự Người dùng → Vị trí → Thương hiệu → Sản phẩm | Xem trước rồi mới ghi |
| 2 | File có 1 dòng lỗi | Không ghi dòng nào, báo rõ dòng lỗi |
| 3 | Sản phẩm trùng cả Item ID lẫn mã canonical, chỉ trùng mã canonical, thiếu mã canonical, thiếu PIC | Trùng cả hai: ghi đè theo FR-12, không ra sản phẩm thứ 2. Chỉ trùng mã canonical: ra sản phẩm mới. Để trống mã: vẫn nhập được, Item ID đã có thì cập nhật sản phẩm cũ. Thiếu PIC: lấy PIC của shop |

**Lịch sử phải thấy:** lịch sử nhập file (FR-12): file gốc, người nhập, số dòng.

---

## UAT-AD-06 · Theo dõi máy quét

| Mức | Nên có |
|---|---|

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Lượt quét máy cầm tay (`/panel/scans`) | Có lượt quét của buổi UAT-PP-01 |
| 2 | Phiên live: thẻ chờ từ máy quét | Đúng |

---

## UAT-AD-07 · Truy vết: lịch sử đủ, đúng, đọc được

| Mức | Bắt buộc · Tự động: LS-01 → LS-04, ST-06 |
|---|---|

Sau khi PIC chính, PIC phụ làm xong UAT của họ, Admin kiểm toàn bộ dấu vết.

| Bước | Thao tác | Kết quả mong đợi |
|---|---|---|
| 1 | Tra cứu EPC một món `TEST` → Lịch sử thẻ (H1) | Đủ mọi bước người khác vừa làm, đúng người, đúng giờ |
| 2 | Sửa một trường của đơn vị (vd Mã vận đơn nhận) → Lịch sử chỉnh sửa (H2) | Ghi trường, cũ → mới, người, giờ |
| 3 | Nhật ký thao tác (H4): lọc người PIC phụ A, đối tượng `studio-checkouts`, `loans`, `shipments` | Mỗi việc có dòng |
| 4 | Mở một dòng "update" trong nhật ký | Thấy được đã đổi gì (cũ → mới) |
| 5 | So H1, H3, H4 cho cùng một việc | Cùng giờ, cùng người, không mâu thuẫn |
| 6 | Hỏi "ai đã chuyển món này sang Stu 1, từ studio nào?" | Trả lời được |

**Kết quả 14/12/2026 (tự động):**
- Bước 1: đạt cho các món làm đúng luồng. Yêu cầu mượn theo sản phẩm, lúc bàn giao mới chọn thẻ cụ thể, nên lịch sử cho mượn nằm ở thẻ được chọn lúc bàn giao (có thể khác thẻ đã quét lúc tạo yêu cầu, G3).
- Bước 2: đạt ("– → TEST-AUTO-1412-1527 · Admin").
- Bước 3: đạt (có dòng cho cả 3 đối tượng).
- Bước 4: **đạt** (chốt 15/12/2026: xem cũ → mới ở Lịch sử chỉnh sửa của từng món là đủ). Ghi nhận thêm (G5), trang Nhật ký thao tác chung: dòng chỉ có `studio-checkouts · update` và lệnh `PATCH /api/v1/studio-checkouts/…`, không có cũ → mới.
- Bước 6: **không đạt** (G4).

---

## Góp ý cải thiện từ vai Admin

1. (Nên có, không bắt buộc) Trang Nhật ký thao tác chung hiện luôn **cũ → mới**. Từng món đã có ở Lịch sử chỉnh sửa, chốt 15/12/2026 là đạt (G5).
2. Bỏ các lượt **tra cứu** (`samples · lookup`) khỏi nhật ký thao tác, hoặc tách sang bộ lọc riêng.
3. Kiểm phân quyền ở **máy chủ**, không chỉ ở menu (G1, G6).
