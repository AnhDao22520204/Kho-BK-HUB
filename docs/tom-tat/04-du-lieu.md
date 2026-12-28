# 4. Dữ liệu của hệ thống

[← Về mục lục](../../README.md)

Hệ thống quản lý bốn nhóm dữ liệu chính: **Shop**, **Mẫu sản phẩm**, **Đơn vị hàng** (từng món có tem RFID) và **Danh mục**. Ngoài ra còn có dữ liệu về phiên live, yêu cầu mượn, phiếu vận chuyển và lịch sử.

## 4.1. Shop

Shop là một gian hàng trên Shopee, được xác định bằng **Shop ID**. Shop là đơn vị để phân quyền.

| Trường | Ý nghĩa |
|---|---|
| Shop ID | Mã shop trên Shopee, không trùng |
| Tên shop | Tên hiển thị của shop |
| Ngành hàng | Ngành theo danh mục chung (HB, Fashion, ELHA, FMCG, MKB, Lifestyle) |
| Kho | Kho phụ trách shop: LUCKY, MIN hoặc MIT |
| PIC chính | Lấy theo kho (mỗi kho có 1 PIC chính) |
| PIC phụ | Các PIC phụ của PIC chính, cùng quản lý chung shop; không gán riêng từng shop |
| Link shop | Đường dẫn đến shop trên Shopee |

Nguồn dữ liệu là file danh sách shop do Super Admin nhập. Khi file có thay đổi về kho hoặc PIC, nhập lại file thì hệ thống tự cập nhật.

**Lưu ý về file shop hiện tại (mm_shop_info_PIC):** cột có tên "PIC" thực chất chứa **tên kho** (LUCKY / MIN / MIT), còn cột "PIC phụ" mới là tên người. Khi nhập file cần hiểu đúng hai cột này.

## 4.2. Mẫu sản phẩm

Mẫu là một **loại hàng**, ví dụ "Kem chống nắng Sunplay Skin Aqua 150g". Thông tin của mẫu dùng chung cho mọi món hàng thật của mẫu đó.

| Trường | Ý nghĩa và nguồn |
|---|---|
| Mã BK | Mã nội bộ do hệ thống tự sinh |
| Mã sản phẩm gốc (canonical) | Lấy từ `canonical_product_uid` của file dữ liệu Shopee đã chuẩn hoá; dùng để biết các Item ID nào là cùng một sản phẩm gốc. Một mã canonical có thể có nhiều Item ID |
| Shop ID, Item ID, Model ID | Định danh sản phẩm trên Shopee. Model ID là mã của từng biến thể (màu, size) |
| Phân loại (màu / size) | Ví dụ "09 HIP BROWN", "150g" |
| Tên sản phẩm | Tên gốc và tên đã chuẩn hoá |
| Thương hiệu | Lấy theo thứ tự ưu tiên: brand đã tách từ dữ liệu, tên brand trong deal list, thương hiệu nhập tay |
| Loại, mã model nhà sản xuất, dung tích, số lượng mỗi gói | Thông tin tách từ tên sản phẩm |
| Ngành, danh mục cấp 1, danh mục cấp 2 | Theo cây danh mục Shopee VN 6 ngành |
| Độ tin cậy phân loại, ghi chú rà soát | Cao / Trung bình / Cần rà soát, khi hệ thống tự xếp danh mục |
| Tên shop, link sản phẩm, ảnh | Thông tin hiển thị |
| Giá gốc, giá deal | Lấy từ deal list (chỉ lấy giá và model) |
| Đơn vị tính | Chai, lọ, tuýp, hũ, thỏi, hộp, gói, bộ, cái… |
| PIC chính, PIC phụ | PIC chính tra theo Shop ID từ danh sách shop; PIC phụ là người trong nhóm của PIC chính đó |
| Cần trả brand | Có / Không. Quyết định cách xử lý khi hàng cận date hoặc lưu quá hạn |
| Mã vạch (GTIN) | Nhập khi gắn thẻ cho món hàng đầu tiên của mẫu, rồi lưu lại cho mẫu |
| Đợt nhập, ngày cập nhật, người tạo | Thông tin quản trị |

Đề xuất đang áp dụng: **1 mẫu tương ứng với 1 Model ID**; với sản phẩm không có biến thể thì dùng Item ID.

## 4.3. Đơn vị hàng (từng món có tem RFID)

Đơn vị là **một món hàng thật** đang nằm trong hệ thống, gắn với **một mã EPC** duy nhất.

| Trường | Ý nghĩa |
|---|---|
| Mã EPC | Mã của tem RFID dán trên món hàng; mỗi món một mã, không trùng |
| Thuộc mẫu | Mẫu sản phẩm của món hàng; PIC chọn khi gán thẻ, hoặc quét mã vạch để hệ thống tự nhận |
| Ảnh thực tế | Ảnh chụp lúc nhận hàng: mặt trước, mặt sau, mã vạch, tem; dùng làm bằng chứng tình trạng |
| Hạn sử dụng (HSD) | Nhập tay, hoặc đọc từ ảnh |
| Tình trạng | Mới (mặc định), Đã dùng, hoặc khác (Đã mở seal, Móp / xước vỏ hộp, Thiếu phụ kiện, Hư hỏng…) kèm ghi chú |
| Ngày mở bao bì / bóc seal | Chỉ nhập khi món hàng đã được mở |
| Thời hạn sau mở (PAO) | Ví dụ 12 tháng |
| Hạn sau mở | Hệ thống tự tính = ngày mở + PAO |
| Mã vận đơn nhận | Mã vận đơn brand gửi hàng tới; không bắt buộc |
| Ngày nhận | Mặc định là ngày gắn thẻ |
| Kho / vị trí | Kho LUCKY, MIN, MIT hoặc studio ST2, ST3, ST5 |
| Mục đích | Live Mega, Live Daily, Event / Minigame, KOL mượn… PIC nhập sau khi nhận |
| Trạng thái, người đang giữ | Hệ thống tự cập nhật theo các lần quét |
| Người gắn thẻ, thời điểm gắn | Hệ thống tự ghi |
| Ghi chú | Ghi chú tự do |

## 4.4. Danh mục dùng chung

Super Admin thiết lập sẵn các danh sách để mọi người **chọn** thay vì gõ tay, giữ dữ liệu thống nhất:

| Danh mục | Giá trị |
|---|---|
| Ngành hàng | 6 ngành theo Shopee VN: Sức khỏe & Sắc đẹp (HB), Thời trang (Fashion), Điện tử & Điện gia dụng (ELHA), Tiêu dùng nhanh (FMCG), Mẹ & Bé (MKB), Đời sống (Lifestyle); mỗi ngành có danh mục cấp 1 và cấp 2 (tổng 28 danh mục cấp 1, 288 danh mục cấp 2) |
| Đơn vị tính | Chai, Lọ, Tuýp, Hũ, Thỏi, Hộp, Gói, Bộ, Cái, Đôi, Miếng |
| Mục đích sử dụng | Live Mega, Live Daily, Event / Minigame, KOL mượn |
| Tình trạng khi nhận | Còn nguyên, Đã mở seal, Đã dùng thử, Móp / xước vỏ hộp, Thiếu phụ kiện, Hư hỏng |
| Tình trạng khi trả về | Chưa dùng, Đã dùng (bắt buộc ghi chú) |
| Lý do hàng rời kho | Trả brand, Thanh lý, Event / Minigame, Tặng / tiêu hao |
| Loại người mượn | KOL, KOC, Host, Team social |

## 4.5. Nguồn dữ liệu đầu vào

| Nguồn | Lấy gì | Bỏ gì |
|---|---|---|
| **File dữ liệu sản phẩm Shopee đã chuẩn hoá** (bq-results / Cấu trúc quản lý kho) | Mã canonical, tên, thương hiệu, loại, dung tích, ngành và danh mục | Các cột kỹ thuật như source, matching_result |
| **Deal list của phiên live** (dạng file 2026_10_09_deal-list) | **Chỉ lấy giá** (giá gốc, giá deal) và **model** (Model ID, tên phân loại) | Thông tin quà tặng kèm, voucher, hoa hồng (cms), review / ATC, giảm giá sau voucher |
| **Danh sách shop và PIC** (mm_shop_info_PIC) | Shop ID, tên shop, kho, PIC phụ, ngành hàng | |
| **Cây danh mục Shopee VN** (PDF 6 ngành) | Ngành, danh mục cấp 1, cấp 2 | |

## 4.6. Quy tắc nhập file

- **Chỉ Super Admin được nhập file.** Mỗi phiên live, Super Admin nhập **một file gồm danh sách shop, người phụ trách và deal list**.
- **Nhập được nhiều file, nhiều lần.** Mọi file gốc đều được lưu lại để xem lại về sau.
- **Trùng dòng thì ghi đè bằng dữ liệu mới:** nếu một dòng trong file mới có cùng **cả Item ID lẫn mã canonical** với sản phẩm đã có nhưng khác thông tin (ví dụ tên sản phẩm khác), hệ thống lấy theo file mới. Giá trị cũ được ghi vào lịch sử. Chỉ trùng một trong hai mã thì là 2 sản phẩm khác nhau, không ghi đè nhau (chốt lại 28/12/2026). Ví dụ: cùng một cây son, shop 1 bán ở Item ID 111, shop 2 bán ở Item ID 222, nhập vào là 2 sản phẩm. **Dòng để trống mã canonical vẫn nhập được**, không báo lỗi (chốt lại 21/12/2026). Dòng trống mã mà Item ID đã có trên hệ thống thì cập nhật sản phẩm cũ, giữ nguyên mã canonical đang có; Item ID đó đang ở nhiều sản phẩm thì báo lỗi (chốt 28/12/2026).
- **Người phụ trách thay đổi trong file thì tự cập nhật** vào shop.
- **Kiểm tra trước khi ghi:** hệ thống cho xem trước kết quả (bao nhiêu dòng tạo mới, ghi đè, không đổi, lỗi) và chỉ ghi khi Super Admin xác nhận.
- **Sửa tay vẫn được phép:** sau khi nhập, Super Admin sửa được từng shop, từng sản phẩm.
- **Sản phẩm không có trong file** mà brand vẫn gửi tới thì vẫn được lưu vào kho. Sản phẩm phải có sẵn trong hệ thống: chưa có thì nhờ Quản kho tạo trước, rồi PIC nhập vào mục **Tồn kho lưu trữ**.
