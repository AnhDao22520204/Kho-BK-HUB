# Phân tích trang Sản phẩm và Chi tiết sản phẩm

Ngày 16/12/2026 · Căn cứ: bản chụp hệ thống ngày 15/12 và prototype

## 1. Tóm tắt

Khi dùng thẻ chung, **hai trang này gần như không đổi**. Bố cục, nút, bộ lọc và các cột giữ nguyên. Chỉ có 2 thay đổi:

| Thay đổi | Ở đâu |
|---|---|
| Danh sách thẻ EPC có thêm **1 dòng NHÓM** | Chi tiết sản phẩm |
| Các con số **cộng thêm món trong nhóm** | Cả hai trang |

## 2. Thêm 1 dòng NHÓM

![Danh sách thẻ EPC có thêm dòng NHÓM](anh/sp-dong-nhom.png)

| | Dòng thẻ riêng | Dòng NHÓM |
|---|---|---|
| 1 dòng là | 1 món | Nhiều món dùng chung 1 thẻ |
| Trạng thái thẻ | 1 nhãn | Nhiều nhãn, kèm số món |
| Trạng thái sản phẩm | Còn nguyên hoặc Đã sử dụng | Cả hai, kèm số món |
| Bấm vào dòng | Mở chi tiết món đó | Mở chi tiết nhóm |

## 3. Con số cộng thêm món trong nhóm

Ví dụ: sản phẩm có thêm 1 nhóm 16 cây son. 10 cây trong kho, 4 cây đang ở ngoài, 1 cây đã tặng, 1 cây thất lạc.

| Con số | Trước | Sau | Vì sao |
|---|---|---|---|
| Tồn kho | 6 | 16 | Thêm 10 cây trong kho |
| Số đơn vị | 7 | 21 | Thêm 14 cây: 10 trong kho, 4 ở ngoài |
| Số thẻ EPC | 18 | 19 | Cả nhóm chỉ có 1 thẻ |

**Tài liệu liên quan:** [Quy tắc BR-29, BR-33](../chi-tiet/03-quy-tac-nghiep-vu.md) · [Hướng dẫn đưa sản phẩm vào](../huong-dan/so-tay-flow.md#1-5)
