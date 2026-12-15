# Vận chuyển

**Dùng khi nào:** gửi hàng ra khỏi kho qua người giao: trả brand, tặng, thanh lý.

**Ai dùng được:** cả 4 vai.

| Vai | Thấy phiếu nào |
|---|---|
| PIC phụ, PIC chính | Phiếu có hàng của shop mình phụ trách |
| Quản kho, Admin | Mọi phiếu |

**Trả brand thì PIC chính quyết định trả món nào.**

**Mở ở đâu:** menu bên trái, bấm **Vận chuyển**.

**Một phiếu đi qua 4 bước:**

| Bước | Trạng thái | Hàng đang ở đâu |
|---|---|---|
| 1 | Đang chuẩn bị | Vẫn trong kho, đang đóng gói |
| 2 | Đã gửi | Đã đưa cho bên vận chuyển |
| 3 | Đang giao | Trên đường |
| 4 | Đã giao | Người nhận đã có hàng |

## 1. Màn hình có gì

![Màn hình Vận chuyển](anh/van-chuyen-1.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Tạo phiếu vận chuyển** | Tạo phiếu mới (mục 2) |
| 2 | **Ô tìm kiếm** | Gõ mã phiếu, người nhận, số điện thoại hoặc mã vận đơn |
| 3 | **Mọi lý do** | Chuyển kho, Trả brand, Tặng / tiêu hao, Thanh lý, Xuất kho (lý do khác) |
| 4 | **Giao cho vận chuyển** | Đánh dấu đã đưa hàng cho bên giao |
| 5 | **Đang giao** | Đánh dấu hàng đang trên đường |
| 6 | **Đã giao** | Đánh dấu người nhận đã có hàng |
| 7 | **Huỷ phiếu** | Bỏ phiếu (mục 5) |
| 8 | **Các tab** | Chia phiếu theo trạng thái |
| 9 | **Mã** | Bấm vào mã phiếu, ví dụ PX-0028, để mở chi tiết |

Các nút từ 4 đến 7 chỉ sáng khi đã đánh dấu phiếu ở đầu dòng và phiếu đang đúng bước. Bấm **Bỏ chọn** để bỏ đánh dấu.

**Các tab (số 8):**

| Tab | Có những phiếu nào |
|---|---|
| Tất cả | Mọi phiếu |
| Đang chuẩn bị | Chưa giao cho bên vận chuyển |
| Đã gửi, Đang giao, Đã giao | Theo bước ở bảng trên |
| Thất bại | Giao không được |
| Hoàn về | Hàng quay lại kho |
| Đã huỷ | Phiếu đã bỏ |
| Thất lạc | Mất trên đường |

**Các cột:** Mã, Lý do, Người nhận, Đơn vị (số món), Vận chuyển (bên giao và mã vận đơn), Trạng thái, Tạo lúc (kèm người tạo), Thao tác.

## 2. Tạo phiếu

1. Bấm **Tạo phiếu vận chuyển**.
2. Đưa hàng vào phiếu:

![Trang quét hàng vào phiếu](anh/van-chuyen-2-quet.png)

| Số | Làm gì |
|---|---|
| 1 | **Quét thẻ** từng món, hoặc gõ mã rồi nhấn **Enter** |
| 2 | Gõ tay xong bấm **Thêm** cũng được |
| 3 | Không có thẻ thì bấm **Chọn theo sản phẩm** |
| 4 | Xem lại danh sách. Bấm **×** để bỏ món thêm nhầm |
| 5 | Bấm **Tạo phiếu vận chuyển** |

3. Điền hộp hiện ra. Trong ảnh đã ẩn 2 bản đồ cho gọn.

**Nửa trên: gửi ai**

![Hộp Phiếu vận chuyển, nửa trên](anh/van-chuyen-3a-nguoi-nhan.png)

**Nửa dưới: gói hàng và bên giao**

![Hộp Phiếu vận chuyển, nửa dưới](anh/van-chuyen-3b-kien-hang.png)

| Số | Làm gì | Bắt buộc |
|---|---|---|
| 1 | Chọn **Lý do** | Nên xem lại, vì hệ thống chọn sẵn |
| 2 | **Người gửi & lấy hàng.** Bấm **Dùng tài khoản của tôi** để điền nhanh. Để trống thì lấy địa chỉ kho trong Cài đặt | Không |
| 3 | **Tên người nhận.** Thêm số điện thoại, địa chỉ để bên giao tìm được | Có tên |
| 4 | **Kiện hàng:** khối lượng, giá trị, kích thước | Không |
| 5 | **Đơn vị vận chuyển:** GHN, GHTK, Viettel Post, J&T, Grab, Ahamove, Lalamove, hoặc Tài xế riêng. Chọn xong mới chọn được Dịch vụ. Bên dưới là Phí vận chuyển | Không |
| 6 | **Mã vận đơn** | Không |
| 7 | **Link theo dõi.** Link Ahamove, Lalamove tự điền mã vận đơn và tự cập nhật trạng thái | Không |
| 8 | **Ghi chú** | Không |
| 9 | Bấm **Tạo phiếu** | |

**Tọa độ** chỉ cần khi đi Grab hoặc Lalamove. Mở Google Maps, bấm chuột phải vào điểm giao, bấm vào dãy số để chép, rồi quay lại bấm **Dán tọa độ**. Cũng có thể gõ địa chỉ rồi bấm **Tìm**, hoặc bấm thẳng lên bản đồ.

**Làm đúng thì thấy:** trang chi tiết phiếu mở ra, trạng thái **Đang chuẩn bị**. Món hàng ghi là **Chờ xuất kho** và tồn kho chưa giảm.

## 3. Trang chi tiết phiếu

![Chi tiết phiếu](anh/van-chuyen-4-chi-tiet.png)

| Số | Tên | Để làm gì |
|---|---|---|
| 1 | **Thao tác** | Nút cho bước kế tiếp, nút **Huỷ phiếu**, nút **Sửa thông tin** |
| 2 | **Thông tin** | Lý do, người nhận, bên vận chuyển |
| 3 | **Ảnh & video đóng gói** | Chụp ảnh, quay video hoặc chọn tệp. Tối đa 20 tệp, ảnh 5 MB, video 100 MB |
| 4 | **Đơn vị** | Các món trong phiếu. Còn **Đang chuẩn bị** thì thêm được món, bấm thùng rác để bỏ món |
| 5 | **Lịch sử** | Ai làm gì, lúc nào |

## 4. Giao hàng

1. Mở phiếu, **chụp ảnh gói hàng** ở khung số 3. Phải có ít nhất 1 ảnh hoặc video.
2. Bấm **Giao cho vận chuyển** khi đưa hàng cho người giao.
3. Bấm **Đang giao** khi hàng lên đường.
4. Bấm **Đã giao** khi người nhận xác nhận đã có hàng.

**Giao rồi thì không lấy lại được bằng nút Huỷ.** Đếm lại số món trước khi bấm.

**Ví dụ:** trong kho có 5 món, giao 1 món trả brand thì trong kho còn 4. Món đó thành **Đã rời kho · Trả brand**.

## 5. Huỷ phiếu

Dùng khi tạo nhầm hoặc brand đổi ý, lúc phiếu còn **Đang chuẩn bị**.

1. Bấm **Huỷ phiếu**.
2. Ghi lý do nếu cần, bấm **Huỷ phiếu**. Bấm **Không** nếu đổi ý.

![Hộp Huỷ phiếu](anh/van-chuyen-5-huy.png)

**Làm đúng thì thấy:** phiếu sang tab **Đã huỷ**, món về lại **Trong kho**.

## 6. Hay gặp

| Bạn thấy | Vì sao | Cách làm |
|---|---|---|
| Nút Giao cho vận chuyển bị mờ | Chưa có ảnh đóng gói | Thêm ít nhất 1 ảnh hoặc video |
| Nút Tạo phiếu bị mờ | Chưa có tên người nhận | Điền tên người nhận |
| Không chọn được Dịch vụ | Chưa chọn đơn vị vận chuyển | Chọn đơn vị vận chuyển trước |
| Món ghi "Chờ xuất kho" mãi | Món nằm trong phiếu chưa giao | Giao tiếp, hoặc huỷ phiếu đó |

> **Lưu ý tạm thời (15/12/2026):** món đang ở studio mà cần trả brand thì **mang về kho trước** ở tab [Xuất studio](xuat-studio.md), rồi mới tạo phiếu. Nếu quét thẳng vào phiếu, hệ thống sẽ tự ghi là món đã về kho. Lỗi đã báo đội phát triển (QUNLKHOBK-13).
