# 1. Tổng quan hệ thống

[← Về mục lục](../../README.md)

## 1.1. Hệ thống dùng để làm gì

Kho BK là kho chứa **hàng mẫu (sample)** mà các brand gửi cho BK để phục vụ các hoạt động bán hàng và truyền thông. Hàng mẫu được dùng cho:

- **Livestream:** gồm Live Mega (các ngày đôi như 11.11, 12.12, ngày đầu tháng, cuối tháng và ngày 15) và Live Daily (live hằng ngày).
- **Sự kiện (Event) và Minigame:** quà tặng, gift box cho các chương trình của team Diệp Lê.
- **Cho KOL / KOC mượn:** để quay video, review sản phẩm.
- **Lưu kho:** hàng chưa dùng hoặc đã dùng một phần được giữ lại, sau đó trả brand hoặc thanh lý khi gần hết hạn hay lưu quá lâu.

Hệ thống SampleFlow giúp trả lời được bốn câu hỏi cho **từng món hàng**:

1. Món hàng này là gì, của shop nào, brand nào, thuộc kho nào?
2. Món hàng đang nằm ở đâu: trong kho, ở phòng live, đang cho mượn hay đang được gửi đi?
3. Ai đang phụ trách hoặc đang giữ món hàng, và đang dùng nó cho việc gì?
4. Món hàng còn hạn sử dụng đến khi nào, đã được mở dùng chưa, đã nằm trong kho bao lâu?

## 1.2. Cách nhận diện từng món hàng

Mỗi món hàng thật (mỗi chai, mỗi hộp, mỗi thỏi son) được dán **một tem RFID riêng**. Mỗi tem chứa một mã gọi là **EPC**, không trùng với bất kỳ tem nào khác. Nhờ vậy:

- Nếu brand gửi 3 thỏi son giống hệt nhau, hệ thống vẫn biết đó là 3 món khác nhau, mỗi món có lịch sử riêng.
- Nhân viên dùng **máy quét RFID cầm tay** để quét một lần được nhiều tem cùng lúc, không cần quét từng mã vạch.
- Mỗi lần món hàng được nhận vào, mang ra studio, cho mượn hay gửi trả brand, hệ thống đều ghi lại để có thể truy vết sau này.

Hệ thống phân biệt hai khái niệm:

- **Mẫu sản phẩm:** là một loại hàng, ví dụ "Son MOOD BLUR BALM STICK – màu 09 HIP BROWN" của shop Clio. Một mẫu có thông tin chung như tên, thương hiệu, giá, link Shopee.
- **Đơn vị hàng:** là một món hàng thật của mẫu đó, gắn với một tem RFID. Một mẫu có thể có nhiều đơn vị. Thông tin riêng của từng đơn vị gồm hạn sử dụng, tình trạng, ngày mở bao bì, vị trí hiện tại.

## 1.3. Các thành phần của hệ thống

Hệ thống gồm ba nơi sử dụng, cùng dùng chung một máy chủ và một cơ sở dữ liệu:

| Thành phần | Ai dùng | Dùng để làm gì |
|---|---|---|
| **Trang ADMIN** | Super Admin | Thiết lập kho, studio, tài khoản, danh mục, cấu hình; nhập file danh sách shop, người phụ trách và deal list cho từng phiên live; sửa dữ liệu khi cần |
| **Trang SampleFlow** | Quản kho, PIC chính, PIC phụ | Làm việc hằng ngày của kho: nhận hàng, dán tem, nhập thông tin, xuất hàng đi live, duyệt và bàn giao hàng cho mượn, trả brand, xử lý hàng cận date |
| **Link mượn riêng** | KOL, KOC, host, team social | Mở trên điện thoại, không cần tài khoản; xem hàng có thể mượn, gửi yêu cầu mượn, xem phiếu mượn và hạn trả, ký nhận khi được bàn giao |

Ngoài ra, mỗi kho có **một máy quét RFID cầm tay**. Máy gửi các mã tem đã quét lên hệ thống; nhờ mỗi máy gắn với một kho, hệ thống biết tem được quét ở kho nào.

## 1.4. Vòng đời của một món hàng

![Quy trình tổng quan kho BK](../../diagrams/flow/0-tong-quan.png)

Một món hàng đi qua các bước chính sau:

1. **Super Admin nhập danh sách** shop, người phụ trách và deal list của phiên live vào hệ thống.
2. **Brand giao hàng** về tầng Trệt.
3. **PIC phụ nhận hàng**, dán tem RFID lên từng món, quét tem, chọn đúng sản phẩm trong danh sách và nhập các thông tin còn thiếu như phân loại (size, màu), hạn sử dụng, tình trạng. Món hàng được đưa lên kho của mình (Lầu 6 hoặc Lầu G).
4. **Hàng được xuất ra** để dùng cho một mục đích: Live Mega, Live Daily, Event / Minigame, hoặc cho KOL mượn. Việc xuất kho cần PIC chính duyệt; riêng phiếu mượn thì tài khoản nào cũng duyệt được. Khi hàng rời kho, nhân viên quét tem để hệ thống ghi lại.
5. **Sau khi dùng**, hàng được quét nhận lại (ghi rõ đã dùng hay chưa dùng) và đưa về kho hoặc để lại ở studio, hoặc được **gửi trả brand**.
6. **Khi gần hết hạn hoặc lưu quá lâu**, hệ thống cảnh báo để xử lý: PIC chính quyết định **trả brand**, PIC chính hoặc PIC phụ **thanh lý**.

Mỗi bước trên đều được ghi vào lịch sử của món hàng, gồm thời gian, người thực hiện và vị trí.
