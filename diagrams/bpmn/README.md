# Sơ đồ BPMN các quy trình Kho BK

[← Về trang chính](../../README.md)

File gốc để sửa: [BPMN_Kho_BK.drawio](../BPMN_Kho_BK.drawio), mở bằng [draw.io](https://app.diagrams.net). Mỗi quy trình là một trang trong file. Các hình dưới đây là bản xem nhanh.

Mỗi hàng ngang là việc của một người. Đọc từ trái sang phải, theo mũi tên.

| Quy trình | Ai tham gia |
|---|---|
| [0. Tổng quan](#q0) | Các quy trình nối với nhau thế nào |
| [1. Thiết lập ban đầu](#q1) | Super Admin |
| [2. Nhập file shop, PIC và deal list](#q2) | Super Admin |
| [3. Nhận hàng và nhập kho](#q3) | PIC phụ, PIC chính, Quản kho, Brand |
| [4. Xuất hàng đi live](#q4) | PIC phụ hoặc Quản kho, PIC chính |
| [5. Sau live: chuyển studio, về kho, trả brand](#q5) | PIC phụ hoặc Quản kho |
| [6. Xuất hàng cho Event](#q6) | PIC phụ hoặc Quản kho, PIC chính, Team Event |
| [7. Cho KOL mượn hàng](#q7) | Người mượn, người duyệt, PIC phụ hoặc Quản kho |
| [8. Trả hàng về brand](#q8) | PIC chính, PIC phụ hoặc Quản kho, Brand |
| [9. Hàng cận date và lưu kho lâu](#q9) | Quản kho, PIC chính, Brand |
| [10. Kiểm kê (tham khảo)](#q10) | PIC chính, PIC phụ, Quản kho |
| [11. Xử lý món có vấn đề](#q11) | Cả 4 vai |

## Chỗ sơ đồ khác bản đang chạy

Sơ đồ vẽ theo quy trình đã chốt trong tài liệu. Vài chỗ hệ thống thử nghiệm chưa làm theo, đối chiếu theo [sổ tay sử dụng](../../docs/huong-dan/so-tay-flow.md):

| Quy trình | Sơ đồ (đã chốt) | Bản đang chạy |
|---|---|---|
| 4. Xuất hàng đi live | PIC chính duyệt rồi mới xuất | Bấm Mang ra là xuất luôn |
| 6 và 8. Gửi hàng | Bắt buộc ảnh và mã vận đơn | Chỉ bắt buộc ảnh |
| 7. Cho mượn | Người mượn tự gửi qua link | Link chưa có hàng, kho tạo yêu cầu giúp |
| 3. Nhập kho | Có Thẻ chung | Chưa có Thẻ chung |

Chỗ còn chờ chốt được ghi mã ISS ngay trên hình, xem [danh sách vấn đề mở](../../issues/van-de-mo.md).

## Chú giải ký hiệu

![Chú giải ký hiệu](chu-giai.png)

<a id="q0"></a>

## 0. Tổng quan

![0. Tổng quan](00-tong-quan.png)

<a id="q1"></a>

## 1. Thiết lập ban đầu

![1. Thiết lập ban đầu](01-thiet-lap.png)

<a id="q2"></a>

## 2. Nhập file shop, PIC và deal list

![2. Nhập file shop, PIC và deal list](02-nhap-file.png)

<a id="q3"></a>

## 3. Nhận hàng và nhập kho

![3. Nhận hàng và nhập kho](03-nhap-kho.png)

<a id="q4"></a>

## 4. Xuất hàng đi live

![4. Xuất hàng đi live](04-xuat-live.png)

<a id="q5"></a>

## 5. Sau live: chuyển studio, về kho, trả brand

![5. Sau live: chuyển studio, về kho, trả brand](05-sau-live.png)

<a id="q6"></a>

## 6. Xuất hàng cho Event

![6. Xuất hàng cho Event](06-event.png)

<a id="q7"></a>

## 7. Cho KOL mượn hàng

![7. Cho KOL mượn hàng](07-cho-muon.png)

<a id="q8"></a>

## 8. Trả hàng về brand

![8. Trả hàng về brand](08-tra-brand.png)

<a id="q9"></a>

## 9. Hàng cận date và lưu kho lâu

![9. Hàng cận date và lưu kho lâu](09-can-date.png)

<a id="q10"></a>

## 10. Kiểm kê (tham khảo)

![10. Kiểm kê (tham khảo)](10-kiem-ke.png)

<a id="q11"></a>

## 11. Xử lý món có vấn đề

![11. Xử lý món có vấn đề](11-mon-co-van-de.png)

## Muốn sửa sơ đồ

Sửa nội dung trong [tools/bpmn_noi_dung.py](../../tools/bpmn_noi_dung.py) rồi chạy `python -X utf8 tools/ve_bpmn.py`. Script dựng lại cả file draw.io và các hình. Nếu sửa tay trong draw.io thì lần chạy sau sẽ ghi đè.
