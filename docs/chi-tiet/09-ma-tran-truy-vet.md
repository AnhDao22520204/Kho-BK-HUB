# 9. Ma trận truy vết

[← Về mục lục](../../README.md)

Ma trận giúp kiểm tra: mỗi ca sử dụng được hiện thực bằng yêu cầu nào, chịu quy tắc nào, làm trên màn hình nào, và còn vướng điểm chờ chốt nào. Khi một yêu cầu thay đổi, tra ngược bảng này để biết phải sửa những phần nào.

## 9.1. Ca sử dụng → Yêu cầu → Quy tắc → Màn hình

| Ca sử dụng | Yêu cầu chức năng | Quy tắc nghiệp vụ | Màn hình | Điểm chờ chốt |
|---|---|---|---|---|
| UC-01 Thiết lập ban đầu | FR-04, FR-05, FR-06, FR-07, FR-08, FR-09 | BR-03, BR-04, BR-05, BR-06, BR-07, BR-17, BR-18, BR-19, BR-21, BR-27 | SCR-A02, SCR-A03, SCR-A04 | ISS-14 (đã chốt) |
| UC-02 Nhập file shop + PIC + deal list | FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-16 | BR-01, BR-04, BR-08, BR-09, BR-10, BR-11, BR-12, BR-21, BR-27, BR-28 | SCR-A05, SCR-A06, SCR-A07, SCR-A08, SCR-S05 | ISS-01 (đã chốt), ISS-02, ISS-05 |
| UC-03 Nhận hàng và nhập kho | FR-17, FR-18, FR-19, FR-20, FR-21 | BR-07, BR-13, BR-14, BR-15, BR-16, BR-29, BR-32, BR-33 | SCR-S02, SCR-S03, SCR-S06 | ISS-03, ISS-04, ISS-20 |
| UC-04 Xuất đi Live Mega, xử lý sau live | FR-22, FR-23, FR-24, FR-25, FR-34 | BR-05, BR-13, BR-20, BR-22, BR-23, BR-26, BR-29, BR-30, BR-33 | SCR-S07, SCR-S08, SCR-S10, SCR-S14 | ISS-06, ISS-07, ISS-08, ISS-09 |
| UC-05 Xuất đi Live Daily, chuyển studio | FR-22, FR-23, FR-24, FR-25, FR-26 | BR-05, BR-13, BR-20, BR-22 | SCR-S07, SCR-S08 | ISS-07, ISS-08 |
| UC-06 Xuất cho Event / Minigame | FR-27, FR-34 | BR-20, BR-23, BR-25, BR-31 | SCR-S07, SCR-S10, SCR-S14 | ISS-10 (đã chốt), ISS-18 |
| UC-07 Cho KOL mượn hàng | FR-28, FR-29, FR-30, FR-31, FR-32, FR-33 | BR-02, BR-18, BR-19, BR-23, BR-24 | SCR-S09, SCR-S11, SCR-K01, SCR-K02 | ISS-11, ISS-12, ISS-17 |
| UC-08 Trả hàng về brand | FR-34, FR-37 | BR-12, BR-23, BR-25 | SCR-S10, SCR-S14 | ISS-06, ISS-18, ISS-19, ISS-21 |
| UC-09 Hàng cận date, lưu kho quá hạn | FR-35, FR-36, FR-37 | BR-01, BR-12, BR-17 | SCR-S01, SCR-A01 | ISS-14 (đã chốt), ISS-15 |
| UC-10 Kiểm kê | FR-43 | BR-22 | SCR-S12 | ISS-16 |
| Dùng chung (mọi ca) | FR-01, FR-02, FR-03, FR-38, FR-39, FR-40, FR-41, FR-42, FR-44, FR-45 | BR-01, BR-02, BR-21, BR-22, BR-30, BR-33 | SCR-01, SCR-A01, SCR-A09, SCR-A10, SCR-S01, SCR-S04, SCR-S13 | ISS-13 |

## 9.2. Yêu cầu → Báo cáo, thông báo, phi chức năng

| Yêu cầu | Báo cáo | Thông báo | Phi chức năng |
|---|---|---|---|
| FR-01 → FR-04 (đăng nhập, tài khoản) | | | NFR-01, NFR-02, NFR-03 |
| FR-10 → FR-13 (nhập file) | RPT-06 | NOTI-10 | NFR-05, NFR-07 |
| FR-17 → FR-19 (gán thẻ, nhận hàng) | RPT-01 | | NFR-05, NFR-08, NFR-09, NFR-13 |
| FR-21 (tồn kho lưu trữ) | RPT-01 | | |
| FR-22 → FR-26 (xuất live) | RPT-05, RPT-06 | NOTI-04, NOTI-06, NOTI-11 | NFR-08 |
| FR-28 → FR-33 (cho mượn) | RPT-04 | NOTI-05, NOTI-06, NOTI-07, NOTI-08 | NFR-04, NFR-10, NFR-14 |
| FR-34, FR-37 (gửi hàng, trả brand) | RPT-03 | | |
| FR-35, FR-36 (cảnh báo) | RPT-02 | NOTI-01, NOTI-02, NOTI-03 | |
| FR-39, FR-40 (lịch sử, nhật ký) | | | NFR-06 |
| FR-42 (báo cáo) | RPT-01 → RPT-06 | | NFR-07 |
| FR-44 (trang Tồn kho) | RPT-01 | NOTI-11 | NFR-07 |
| FR-45 (báo cáo tháng / quý) | RPT-07 | | NFR-07 |

## 9.3. Kiểm tra độ phủ

- 45 / 45 yêu cầu chức năng có ít nhất một ca sử dụng hoặc nhóm "Dùng chung".
- 33 / 33 quy tắc nghiệp vụ được gắn với ít nhất một ca sử dụng.
- Mọi màn hình trong mục 6 đều xuất hiện trong ma trận.
