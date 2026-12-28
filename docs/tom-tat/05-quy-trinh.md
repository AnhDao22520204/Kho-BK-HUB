# 5. Các quy trình nghiệp vụ

[← Về mục lục](../../README.md)

Mỗi quy trình dưới đây ghi rõ: ai thực hiện, các bước theo thứ tự, và hệ thống ghi lại những gì.

Sơ đồ chi tiết từng quy trình: [BPMN Kho BK](../../diagrams/bpmn/README.md).

---

## 5.1. Thiết lập ban đầu

**Người thực hiện:** Super Admin, trên trang ADMIN. Làm một lần khi bắt đầu, sau đó chỉ sửa khi có thay đổi.

Các bước:

1. **Tạo kho và vị trí:** khai báo tòa, tầng, tên kho; gắn PIC chính và các PIC phụ cho từng kho. Khai báo khu nhận hàng ở tầng Trệt và các studio ST2, ST3, ST5.
2. **Tạo tài khoản:** tài khoản cho Quản kho, PIC chính, PIC phụ, mỗi người gắn với vai trò và kho của mình.
3. **Đăng ký máy quét:** mỗi kho một máy quét RFID cầm tay.
4. **Thiết lập danh mục:** ngành hàng, đơn vị tính, mục đích, tình trạng, lý do rời kho, loại người mượn.
5. **Cấu hình quy tắc:** ngưỡng cảnh báo cận date, số tháng lưu kho tối đa, bật / tắt thông báo, giới hạn số món và số ngày KOL được mượn.

Thứ tự này là bắt buộc: phải có kho thì mới gắn được người; phải có người thì file nhập mới ghép được tên PIC; phải có danh mục thì file nhập mới ghép được ngành, đơn vị tính.

---

## 5.2. Nhập danh sách shop, PIC và deal list cho phiên live

**Người thực hiện:** Super Admin, trên trang ADMIN.

1. Chuẩn bị **một file** gồm danh sách shop, người phụ trách và deal list (sản phẩm, giá) của phiên live.
2. Tải file lên trang ADMIN. Hệ thống **lưu file gốc** và đọc từng dòng.
3. Hệ thống kiểm tra và cho xem trước kết quả:
   - **Tạo mới:** shop hoặc sản phẩm chưa có.
   - **Ghi đè:** sản phẩm có cùng mã canonical nhưng khác dữ liệu, lấy theo file mới.
   - **Không đổi:** trùng hoàn toàn với dữ liệu đã có.
   - **Lỗi:** thiếu Shop ID hoặc Item ID, sai định dạng, kho không tồn tại. Để trống mã canonical thì vẫn nhập được.
4. Nếu có dòng lỗi, Super Admin sửa file rồi tải lại.
5. Super Admin xác nhận. Hệ thống ghi dữ liệu, gắn PIC theo Shop ID và ghi các thay đổi vào nhật ký.
6. Sau khi nhập, Super Admin kiểm tra lại danh sách shop (shop nào chưa có PIC chính) và danh sách sản phẩm (sản phẩm nào thiếu thông tin), đánh dấu **sản phẩm cần trả brand**.

Kết quả: shop và sản phẩm hiện ra trên SampleFlow, đúng kho phụ trách. Lúc này **chưa có món hàng nào** trong kho, vì hàng thật chưa được nhận và dán tem.

---

## 5.3. Nhận hàng từ brand và nhập kho

![Flow 1: nhận hàng và nhập kho](../../diagrams/flow/1-nhap-kho.png)

**Người thực hiện:** PIC phụ (hoặc PIC chính, Quản kho) của kho phụ trách shop.

1. **Brand giao hàng** về tầng Trệt theo danh sách của phiên live.
2. Người nhận kiểm tra: sản phẩm này có trong danh sách (deal list) không?

**Trường hợp sản phẩm có trong danh sách:**

3. **Dán tem RFID** lên từng món hàng: mỗi món một tem. Sản phẩm lớn (ví dụ hộp bút chì) chỉ dán **một thẻ chung**; các món con bên trong không dán thẻ, mã con do hệ thống tự sinh. Hàng nhỏ như son gom thành một nhóm (hộp, túi zip hoặc khay), dán một thẻ cho cả nhóm. Trên form Gắn thẻ, người nhận chọn 1 trong 3 cách: **Thẻ riêng**, **Thẻ chung** hoặc **Không thẻ** (chốt 22/12/2026).
4. **Quét tem** bằng máy cầm tay và chụp ảnh món hàng. Mã tem hiện trên SampleFlow ở mục "Chờ chọn sản phẩm".
5. **Gán thẻ:** chọn sản phẩm tương ứng trong danh sách. Hệ thống tự điền các thông tin có sẵn của mẫu (tên, thương hiệu, shop, giá, ngành, đơn vị tính, PIC).
6. **Nhập thêm thông tin riêng của món hàng:** phân loại (size / màu), hạn sử dụng, ngày mở bao bì và thời hạn sau mở (nếu đã mở), tình trạng khi nhận, mã vận đơn nhận (không bắt buộc), ngày và giờ nhận, mục đích sử dụng (Daily, SBE, Mega, Minigame, Trả brand, Event). Có thể chọn nhiều tem cùng lúc để gán vào cùng một sản phẩm.
7. **Xác nhận nhập kho.** Món hàng chuyển sang trạng thái **Trong kho**, vị trí là kho của shop (Lầu 6 hoặc Lầu G).

**Trường hợp sản phẩm không có trong danh sách:**

3. Không dán tem. **Hàng trả brand và hàng event** cũng làm như vậy: nhập tay, không dán tem, để tiết kiệm tem.
4. Sản phẩm chưa có trong hệ thống thì nhờ Quản kho **tạo sản phẩm trước**. Sau đó người nhận chọn sản phẩm và nhập vào mục **Tồn kho lưu trữ** (số lượng, hạn sử dụng, có cần trả brand không).

Hệ thống ghi lại: người nhận, thời gian, ảnh, các thông tin đã nhập, và một dòng "nhận hàng, gắn thẻ" trong lịch sử của món hàng.

---

## 5.4. Xuất hàng đi Live Mega

![Flow 2: xuất live và nhận lại](../../diagrams/flow/2-xuat-live.png)

**Live Mega** là các phiên live lớn vào các ngày đôi (11.11, 12.12…), ngày đầu tháng, cuối tháng và ngày 15.

**Người thực hiện:** PIC chính duyệt; PIC phụ hoặc Quản kho soạn và xuất hàng.

1. Có **yêu cầu xuất hàng** theo danh sách sản phẩm của phiên live.
2. **PIC chính duyệt** yêu cầu. Nếu không đồng ý thì từ chối hoặc yêu cầu sửa.
3. **PIC phụ soạn hàng** theo yêu cầu đã duyệt.
4. **Quét tem** từng món khi hàng rời kho; chọn **mục đích** (Live Mega) và chọn **studio** sẽ dùng (ST2, ST3 hoặc ST5).
5. **Xác nhận xuất.** Vị trí của món hàng chuyển thành studio đã chọn; hệ thống ghi mục đích, giờ, người xuất.

Quy định:

- **Mỗi phiên live có 3 người của 3 kho.** Kho nào chỉ xuất hàng của kho đó.
- Brand có thể **nghiệm thu** sau live, ví dụ xác nhận sản phẩm "đã được review trên live".

**Sau khi live xong**, có hai hướng:

- **Trả về kho:** mang hàng về, quét tem, nhập tình trạng (đã dùng hay chưa dùng, có ghi chú nếu đã dùng) và vị trí; xác nhận nhập lại kho.
- **Trả brand ngay:** với hàng brand muốn nhận lại ngay sau live (đầu, giữa hoặc cuối phiên), gửi trả brand theo quy trình 5.8. *Cách làm chi tiết của hướng này đang chờ chốt (xem mục 7).*

---

## 5.5. Xuất hàng đi Live Daily

Sơ đồ chung với Live Mega, xem mục 5.4.

**Live Daily** là các phiên live hằng ngày, thường ở ST2 và ST3.

**Người thực hiện:** PIC chính duyệt; PIC phụ hoặc Quản kho soạn, xuất và chuyển hàng.

1. Xuất hàng **giống Live Mega**: có yêu cầu, PIC chính duyệt, PIC phụ soạn hàng, quét tem, chọn mục đích Live Daily và studio, xác nhận xuất.
2. Sau mỗi phiên live, có hai hướng:
   - **Chuyển thẳng sang studio khác** để live tiếp, không bắt buộc phải về kho. **Mỗi lần chuyển đều quét tem** để cập nhật vị trí và ghi vào lịch sử.
   - **Trả về kho:** quét tem, nhập tình trạng và vị trí, xác nhận nhập kho.

---

## 5.6. Xuất hàng cho Event / Minigame (team Diệp Lê)

Hàng cho event và minigame chủ yếu là **gift box** và **quà minigame** của team Diệp Lê.

**Quà minigame không nhập kho BK** (chốt ngày 04/12). Quy trình dưới đây áp dụng cho hàng event đã nhập kho.

**Người thực hiện:** PIC chính duyệt; PIC phụ hoặc Quản kho soạn và gửi hàng.

1. Hàng event **được nhận và nhập kho trước** theo quy trình 5.3 (nhập tay, không dán tem).
2. Có **yêu cầu xuất** cho event / minigame.
3. **PIC chính duyệt.**
4. PIC phụ **soạn hàng, quét tem** khi xuất.
5. **Bắt buộc nhập mã vận đơn** của đơn vị vận chuyển.
6. Hàng được gửi sang team Diệp Lê và **rời khỏi kho**: hệ thống tự trừ tồn và lưu lịch sử.


---

## 5.7. Cho KOL mượn hàng

![Flow 3: cho KOL mượn hàng](../../diagrams/flow/3-cho-muon.png)

**Người thực hiện:** KOL (tạo yêu cầu); người của kho chứa sản phẩm, vai trò nào cũng được (duyệt); PIC phụ hoặc Quản kho (soạn, giao, nhận lại, đòi hàng).

1. **KOL mở đường link mượn riêng** trên điện thoại. Link do kho gửi qua Zalo hoặc mã QR; không cần tài khoản.
2. KOL **chọn sản phẩm, số lượng, mục đích** (ví dụ quay video TikTok) và **ngày trả**.
3. Hệ thống **kiểm tra**: sản phẩm còn đủ trong kho không, có vượt giới hạn không (số món tối đa một người được giữ cùng lúc, số ngày mượn tối đa). Nếu vượt thì cảnh báo, không cho gửi.
4. Yêu cầu **tự gửi tới kho của shop** chứa sản phẩm.
5. **Người của kho duyệt** hoặc từ chối: ai cũng có quyền duyệt phiếu mượn.
6. PIC phụ **soạn hàng, quét tem, bàn giao** cho KOL. KOL ký nhận trên link. Có thể chụp ảnh và biên bản lúc bàn giao. Nếu gửi hàng qua đơn vị vận chuyển thì **bắt buộc nhập mã vận đơn**.
7. Hệ thống **nhắc hạn trả** qua số điện thoại hoặc Zalo. **Quá hạn** thì cảnh báo để kho đòi hàng.
8. **KOL trả hàng:** báo cho PIC, PIC phụ hoặc Quản kho. Người nhận quét tem, ghi tình trạng (chưa dùng / đã dùng), chụp ảnh và biên bản lúc trả, nhập lại kho.

---

## 5.8. Trả hàng về brand

Sơ đồ chung với hàng cận date, xem mục 5.9.

**Người thực hiện:** PIC chính quyết định; PIC phụ hoặc Quản kho soạn và gửi.

1. Có lý do trả brand: brand yêu cầu nhận lại sau live, hoặc hàng cận date / lưu quá hạn mà sản phẩm được đánh dấu **cần trả brand** (xem 5.9).
2. Tạo **phiếu vận chuyển** với lý do "Trả brand". Người nhận là brand của sản phẩm.
3. Quét tem các món hàng cần trả, hoặc chọn theo sản phẩm với hàng không có thẻ.
4. **Bắt buộc chụp ít nhất 1 ảnh gửi shipper** (có thể thêm video) và **nhập mã vận đơn** khi gửi đi.
5. Hàng **rời khỏi kho**, trạng thái chuyển thành "Đã trả brand"; lịch sử được lưu lại.

---

## 5.9. Xử lý hàng cận date và hàng lưu kho quá hạn

![Flow 4: hàng cận date và trả brand](../../diagrams/flow/4-can-date-tra-brand.png)

**Người thực hiện:** Hệ thống (cảnh báo); Quản kho (báo PIC chính); PIC chính (quyết định).

1. **Hệ thống kiểm tra mỗi ngày.**
2. Món hàng bị cảnh báo khi:
   - **Cận date:** hạn sử dụng còn **90 ngày trở xuống**; hoặc
   - **Lưu kho lâu:** từ **3 tháng** cần xử lý (cam), từ **9 tháng** cần thanh lý (đỏ), từ **1 năm** tiếp tục nhắc thanh lý với món chưa xử lý.
3. Hệ thống gửi **thông báo / popup** cho Quản kho, PIC chính và PIC phụ. PIC chỉ thấy cảnh báo của kho mình; Quản kho thấy cả 3 kho.
4. **Quản kho báo PIC chính** của kho tương ứng.
5. PIC chính xem sản phẩm có **cần trả brand** không:
   - **Cần trả brand:** PIC chính **liên hệ brand** để quyết định trả lại hay thanh lý.
   - **Không cần trả brand:** PIC chính hoặc PIC phụ **tự quyết định** thanh lý (chốt 15/12/2026).
6. Thực hiện:
   - **Trả brand:** theo quy trình 5.8, bắt buộc mã vận đơn.
   - **Thanh lý:** ghi nhận lý do "Thanh lý", món hàng rời kho.
7. Hệ thống cập nhật trạng thái và lưu lịch sử. Có **danh sách hàng trả về brand** để theo dõi.

---

## 5.10. Kiểm kê (tham khảo)

**Người thực hiện:** PIC chính, PIC phụ, Quản kho.

*Quy trình này chưa có trong danh sách công việc chính thức, được giữ lại để tham khảo.*

1. Mở một đợt kiểm kê cho một kho hoặc một tầng.
2. Quét toàn bộ hàng trên tầng bằng máy cầm tay.
3. Hệ thống so sánh với dữ liệu: món nào **thiếu** (có trong hệ thống nhưng không quét thấy), món nào **thừa**, tem nào **lạ**.
4. Nếu có chênh lệch thì xử lý từng trường hợp và ghi phiếu điều chỉnh; mọi điều chỉnh đều có lịch sử.

Lưu ý: một tem không quét thấy chưa chắc là món hàng đã mất (có thể do bị che hoặc đặt sai chỗ), cần kiểm tra lại trước khi báo thất lạc.
