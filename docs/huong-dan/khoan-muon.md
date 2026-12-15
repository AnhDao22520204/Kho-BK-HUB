# Khoản mượn

**Dùng khi nào:** cho KOC, KOL, host, team social mượn hàng, và nhận hàng khi họ trả.

**Ai dùng được:** cả 4 vai. Vai nào cũng duyệt được.

| Vai | Thấy phiếu nào |
|---|---|
| PIC phụ, PIC chính | Phiếu có hàng của shop mình phụ trách |
| Quản kho, Admin | Mọi phiếu |

**Mở ở đâu:** menu bên trái, bấm **Khoản mượn**.

**Một lượt mượn đi qua 4 bước:**

| Bước | Làm gì | Trạng thái | Trong kho |
|---|---|---|---|
| 1 | Tạo yêu cầu mượn | Chờ duyệt | Chưa đổi |
| 2 | Duyệt | Đã duyệt | Hệ thống giữ chỗ 1 món |
| 3 | Bàn giao | Đang mượn | Giảm 1 |
| 4 | Ghi nhận trả | Đã trả | Tăng lại 1 |

## 1. Màn hình có gì

![Màn hình Khoản mượn](anh/khoan-muon-1.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Tạo yêu cầu mượn** | Mở form cho mượn (mục 2) |
| 2 | **Ô tìm kiếm** | Gõ tên người mượn, tên sản phẩm hoặc EPC |
| 3 | **Sắp xếp** | Theo trạng thái, hạn trả, ngày yêu cầu, ngày giao, tên người mượn hoặc tên sản phẩm |
| 4 | **Mọi hạn trả** | Xem phiếu đến hạn hôm nay hoặc quá hạn, hoặc đến hạn trong 7 ngày |
| 5 | **Tất cả loại** | Host, KOC, KOL, Social, Studio |
| 6 | **Mọi thương hiệu** | Lọc theo thương hiệu |
| 7 | **Xoá** | Đưa phiếu đã chọn sang tab **Đã xóa** |
| 8 | **Duyệt** | Đồng ý cho mượn (mục 3) |
| 9 | **Từ chối** | Không cho mượn (mục 3) |
| 10 | **Huỷ** | Bỏ phiếu khi chưa bàn giao (mục 3) |
| 11 | **Bàn giao** | Giao hàng cho người mượn (mục 4) |
| 12 | **Ký nhận** | Cho người mượn ký xác nhận |
| 13 | **Ghi nhận trả** | Nhận hàng về (mục 5) |
| 14 | **Các tab** | Chia phiếu theo tình trạng, xem bảng dưới |

Các nút từ 7 đến 13 chỉ sáng khi bạn đánh dấu phiếu ở đầu dòng và phiếu làm được việc đó. Ví dụ phiếu đã trả thì không bàn giao được nữa. Bấm **Bỏ chọn** để bỏ đánh dấu.

Cuối mỗi dòng có sẵn nút cho bước kế tiếp. Nút ba chấm bên cạnh có **Xem** để mở chi tiết.

**Các tab (số 14):**

| Tab | Có những phiếu nào |
|---|---|
| Tất cả | Mọi phiếu |
| Chờ duyệt | Mới tạo, chưa ai duyệt |
| Đã duyệt | Được duyệt, chưa giao hàng |
| Đang mượn | Người mượn đang giữ hàng |
| Quá hạn | Qua hạn trả mà chưa trả |
| Đã trả | Đã nhận hàng về |
| Từ chối hoặc đã huỷ | Không cho mượn, hoặc bỏ giữa chừng |
| Thất lạc | Người mượn làm mất |
| Đã xóa | Phiếu đã bấm Xoá |

**Các cột:** Sản phẩm, Trạng thái, Người mượn (kèm mục đích), Tạo lúc, Hạn trả, Người duyệt (kèm lý do từ chối nếu có), Thao tác.

## 2. Tạo yêu cầu mượn

1. Bấm **Tạo yêu cầu mượn**.
2. Điền form:

![Form Tạo lượt mượn](anh/khoan-muon-2-tao.png)

| Số | Làm gì |
|---|---|
| 1 | Chọn **Người mượn**. Bắt buộc. Chưa có tên thì nhờ Quản kho thêm ở tab [Người mượn](nguoi-muon.md) |
| 2 | Ghi **Mục đích**, ví dụ "Quay review" |
| 3 | Chọn **Hạn trả**. Hệ thống điền sẵn 3 ngày sau |
| 4 | **Quét thẻ** món cho mượn. Gõ tay thì gõ mã rồi nhấn **Enter** |
| 5 | Không có thẻ để quét thì **chọn theo sản phẩm** |
| 6 | Xem lại danh sách, tối đa 200 món. Bấm **×** để bỏ món thêm nhầm |
| 7 | Bấm **Gửi yêu cầu** |

**Làm đúng thì thấy:** phiếu mới ở tab **Chờ duyệt**. Lúc này hàng vẫn còn trong kho.

## 3. Duyệt, từ chối, huỷ

![Phiếu chờ duyệt](anh/khoan-muon-3-cho-duyet.png)

1. Vào tab **Chờ duyệt**, đánh dấu phiếu (số 1). Chọn nhiều phiếu một lúc được.
2. Bấm một trong 3 nút:

| Số | Nút | Khi nào dùng |
|---|---|---|
| 2 | **Duyệt** | Đồng ý cho mượn |
| 3 | **Từ chối** | Không cho mượn |
| 4 | **Huỷ** | Người mượn đổi ý, hoặc tạo nhầm. Phiếu đã duyệt mà chưa giao cũng huỷ được |

**Duyệt:** đọc lại rồi bấm **Duyệt**. Hệ thống giữ chỗ một món trên kệ tới khi bàn giao.

![Hộp Duyệt](anh/khoan-muon-4-duyet.png)

**Từ chối:** ghi lý do nếu cần rồi bấm **Từ chối**. Người mượn sẽ đọc được lý do này.

![Hộp Từ chối](anh/khoan-muon-5-tu-choi.png)

**Huỷ:** đọc lại rồi bấm **Huỷ**. Món đang giữ chỗ được trả lại.

![Hộp Huỷ](anh/khoan-muon-8-huy.png)

Ở cả 3 hộp, bấm **Giữ lại** nếu đổi ý.

## 4. Bàn giao hàng

Làm khi người mượn tới lấy hàng.

1. Ở tab **Đã duyệt**, bấm **Bàn giao** ở cuối dòng.
2. Điền hộp hiện ra:

![Hộp Bàn giao](anh/khoan-muon-6-ban-giao.png)

| Số | Làm gì | Bắt buộc |
|---|---|---|
| 1 | **Chọn đơn vị**: đúng món bạn đang cầm đưa cho họ | Có |
| 2 | Hoặc **quét thẻ** của món, khỏi cần chọn ở số 1 | |
| 3 | **Chụp ảnh** món lúc giao, để sau này so khi trả | Không |
| 4 | **Biên bản bàn giao**, nếu có giấy | Không |
| 5 | Đưa người mượn quét **mã QR** để ký, hoặc bấm **Sao chép** rồi gửi link qua Zalo | Không |
| 6 | Mã chỉ dùng được 15 phút. Hết giờ thì bấm **Tạo mã mới** | |
| 7 | Bấm **Bàn giao đơn vị** | |

Mã QR và link trong ảnh đã được làm mờ.

**Làm đúng thì thấy:** phiếu sang tab **Đang mượn**, tồn kho giảm 1.

**Ví dụ:** trong kho có 5 món, giao 1 món cho KOC thì trong kho còn 4.

> Dù đã quét thẻ lúc tạo yêu cầu, lúc bàn giao **vẫn phải chọn lại món**. Nhìn đúng mã trên thẻ rồi mới chọn.

## 5. Nhận hàng trả

1. Ở tab **Đang mượn** hoặc **Quá hạn**, đánh dấu phiếu rồi bấm **Ghi nhận trả**.
2. Điền hộp hiện ra:

![Hộp Nhận trả](anh/khoan-muon-7-nhan-tra.png)

- **Tình trạng sử dụng:** chưa dùng hay đã dùng. Bỏ qua được.
- **Ghi chú sử dụng:** đã dùng bao nhiêu, hỏng chỗ nào. Hàng hỏng thì nên ghi và **Chụp ảnh**.
- Bấm **Ghi nhận trả**.

**Làm đúng thì thấy:** phiếu sang tab **Đã trả**, tồn kho tăng lại 1.

## 6. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Nút Gửi yêu cầu bị mờ | Còn thiếu thông tin | Đọc dòng "Còn thiếu: …" cạnh nút |
| Không tìm thấy người mượn | Chưa có trong danh sách | Nhờ Quản kho thêm |
| Không bấm được Bàn giao | Phiếu chưa duyệt | Duyệt trước (mục 3) |
| Người mượn quét mã mà không mở được | Mã quá 15 phút | Bấm **Tạo mã mới** |
| Từ chối hoặc huỷ nhiều phiếu mà không phiếu nào được | Một phiếu bị lỗi thì cả nhóm dừng | Bỏ đánh dấu phiếu lỗi, hoặc làm từng phiếu |
