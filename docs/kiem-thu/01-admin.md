# Kịch bản kiểm thử 1 · Admin

[← Về bộ kịch bản](README.md)

| | |
|---|---|
| Tài khoản | tài khoản Admin (vai trò Admin) |
| Trang | /panel |
| Trọng tâm | Cấu hình đúng; đổi cấu hình thì trang của Quản kho, PIC chính, PIC phụ thay đổi theo; danh mục; nhân sự và phân quyền; nhập file; truy vết |
| Khảo sát | 14/12/2026 (chỉ xem, chưa thao tác) |
| Tài liệu liên quan | FR-04 → FR-16, FR-35, FR-36, FR-39, FR-40 · BR-03 → BR-11, BR-17, BR-31, BR-32 · ISS-14, ISS-15, ISS-19, ISS-20, ISS-21 |

Admin có đủ các mục nghiệp vụ (sản phẩm, thẻ RFID, xuất studio, mượn, vận chuyển) giống các vai khác, nhưng các nghiệp vụ đó được test ở kịch bản PIC chính và PIC phụ. Kịch bản này chỉ test phần riêng của Admin.

## 0. Chuẩn bị

| Bước | Việc cần làm |
|---|---|
| 0.1 | Mở **Cấu hình**, chụp lại giá trị hiện tại để đặt lại sau khi test. Giá trị ngày 14/12/2026: cận date **90** ngày · tồn kho cần xử lý (cam) **90** ngày · cần thanh lý (đỏ) **270** ngày · mượn qua link tối đa **5** mẫu cùng lúc, **30** ngày |
| 0.2 | Mở thêm một cửa sổ ẩn danh (hoặc trình duyệt khác) để đăng nhập tài khoản Lucky / PIC phụ A, kiểm tra cấu hình đổi xong có áp dụng cho các vai khác không |
| 0.3 | Ghi nhận dữ liệu mẫu đang có: món **Lotion Cân Bằng Ẩm Snowy Region 160ml** (Kho Mit) hạn dùng 31/12/2026, còn khoảng 17 ngày; hiện **chưa có món nào** nằm kho từ 90 ngày |

## 1. Đăng nhập và tài khoản

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-01 | Đúng | Đăng nhập bằng tài khoản Admin | Vào được `/panel`, menu có đủ nhóm Cấu hình và nghiệp vụ | |
| AD-02 | Chặn | Đăng nhập sai mật khẩu 1 lần, rồi nhiều lần liên tiếp | Báo sai thông tin, không nói rõ sai email hay sai mật khẩu; nhiều lần sai thì có tạm khoá hoặc chậm lại (ghi nhận hệ thống xử lý thế nào) | |
| AD-03 | Chặn | Đăng nhập bằng email chưa được mời | Không vào được. Trang báo "chỉ dành cho người được mời" | |
| AD-04 | Quyền | Đăng xuất, rồi dán thẳng link `/panel/config` | Bị chuyển về trang đăng nhập; đăng nhập xong quay lại đúng trang vừa mở | |
| AD-05 | Đúng | Đổi ngôn ngữ Tiếng Việt / English ở trang đăng nhập | Toàn bộ giao diện đổi theo, không còn chữ lẫn hai thứ tiếng | |

## 2. Nhân sự và vai trò

Hiện có 9 tài khoản. Vai trò: Quản kho = **Quản kho**, lucky / min / mit = **PIC chính**, PIC phụ = **PIC phụ**. Hệ thống không có vai trò "Nhân viên" riêng.

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-06 | Đúng | Mời thành viên mới với email `test.xxx@example.com`, vai trò PIC phụ | Tài khoản xuất hiện trong danh sách; người được mời nhận link để tự đặt mật khẩu | |
| AD-07 | Chặn | Mời lại đúng email đã có tài khoản | Bị chặn, báo email đã tồn tại | |
| AD-08 | Chặn | Mời với email sai định dạng hoặc để trống | Bị chặn ngay ở form | |
| AD-09 | Quyền | Đổi vai trò tài khoản test từ PIC phụ sang PIC chính, rồi đăng nhập tài khoản đó | Menu và phạm vi dữ liệu đổi theo vai trò mới, không cần tạo lại tài khoản | |
| AD-10 | Quyền | Bấm **Khoá** tài khoản test | Tài khoản không đăng nhập được nữa; nếu đang đăng nhập thì bị đẩy ra ở thao tác tiếp theo | |
| AD-11 | Đúng | Mở khoá lại tài khoản test | Đăng nhập lại bình thường, dữ liệu cũ còn nguyên | |
| AD-12 | Đúng | Bấm **Đặt lại mật khẩu** cho tài khoản test | Có link đặt lại; mật khẩu cũ hết hiệu lực sau khi đặt mật khẩu mới | |
| AD-13 | Biên | Thử khoá chính tài khoản Admin đang đăng nhập, hoặc hạ vai trò của chính mình | Hệ thống phải chặn, để không mất quyền quản trị | |
| AD-14 | Quyền | Đăng nhập Lucky, dán link `/panel/team` hoặc `/panel/config` | Bị chặn hoặc chuyển về trang của vai mình, không xem được cấu hình | |

## 3. Cấu hình

### 3.1. Cận date

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-15 | Đúng | Với mốc 90 ngày, mở Tổng quan → Cần chú ý → **Sắp hết hạn** | Món Lotion Snowy Region (còn ~17 ngày) có trong danh sách; thẻ số liệu "Sắp hết hạn ≤ 90 ngày" đếm đúng | |
| AD-16 | Biên | Đổi mốc cận date xuống **10** ngày, lưu | Món Lotion biến mất khỏi danh sách và khỏi thẻ số liệu | |
| AD-17 | Biên | Đổi mốc cận date đúng bằng số ngày còn lại của món Lotion (ví dụ 17) | Ghi nhận món có được tính là cận date hay không (đúng mốc tính "còn dưới" hay "còn từ … trở xuống"), đối chiếu với BR-17 | |
| AD-18 | Số liệu | Đăng nhập Lucky và PIC phụ A (Kho Lucky) | Không thấy món Lotion vì món thuộc Kho Mit; đăng nhập Quản kho A thì thấy | |
| AD-19 | Chặn | Nhập mốc âm, bằng 0, có chữ, để trống, rồi bấm Lưu | Bị chặn, báo lỗi rõ; giá trị cũ giữ nguyên | |
| AD-20 | Đúng | Tạo một đơn vị `TEST` có hạn dùng **đã qua** (hôm qua) | Đơn vị được tính vào cảnh báo dù mốc cận date là bao nhiêu (trang Cấu hình ghi "đơn vị đã quá date luôn được tính") | |
| AD-21 | Đúng | Tạo một đơn vị `TEST` có ngày mở bao bì và thời hạn sau mở (PAO) | Hạn sau mở được tự tính; lọc "Chỉ sản phẩm đã mở bao bì" ra đúng đơn vị này | |
| AD-22 | Số liệu | Sáng hôm sau, lúc 8 giờ | Thông báo cận date gửi đúng tài khoản theo nhánh: Quản kho nhận cả kho, PIC chỉ nhận kho mình | |

Đặt lại mốc cận date về **90** sau khi test.

### 3.2. Lưu kho lâu

Dữ liệu hiện tại chưa có món nào nằm kho đủ 90 ngày, nên phải hạ mốc tạm thời để test.

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-23 | Đúng | Với mốc hiện tại (cam 90, đỏ 270), mở Cần chú ý → **Lưu kho lâu** | Danh sách trống, báo "Không có sản phẩm nào tồn kho từ 90 ngày trở lên" | |
| AD-24 | Biên | Tạm đổi mốc cam = **30**, đỏ = **50**, lưu | Các món nhập trước đây 30 ngày hiện màu **cam** (cần xử lý), trước đây 50 ngày hiện màu **đỏ** (cần thanh lý) | |
| AD-25 | Chặn | Đặt mốc đỏ **nhỏ hơn** mốc cam (ví dụ cam 90, đỏ 30) | Bị chặn, vì mốc thanh lý phải lớn hơn mốc cần xử lý | |
| AD-26 | Biên | Một món được mang ra studio rồi mang về | Ghi nhận "nằm trên kệ từ" tính lại từ lúc mang về hay vẫn tính từ ngày nhập đầu tiên; đối chiếu với BR-17 và hỏi lại người chốt nếu chưa rõ | |
| AD-27 | Số liệu | Đăng nhập Lucky và PIC phụ A | Chỉ thấy các món của Kho Lucky trong danh sách lưu kho lâu | |
| AD-28 | Đúng | Dùng bộ lọc "Không di chuyển … ngày" và "Lên kệ từ ngày … đến ngày" | Danh sách lọc đúng theo điều kiện | |
| AD-29 | Chặn | Tìm ô cấu hình cho mốc **1 năm** (recap 04/12: từ 1 năm tiếp tục cảnh báo cần thanh lý) | Ngày 14/12/2026 trang Cấu hình chỉ có 2 mốc (cam, đỏ). Nếu vẫn chưa có thì ghi **Không đạt** | |

Đặt lại mốc về cam **90**, đỏ **270** sau khi test.

### 3.3. Mượn qua link

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-30 | Đúng | Xem giá trị: tối đa 5 mẫu cùng lúc, 30 ngày | Đúng như cấu hình đã chốt | |
| AD-31 | Biên | Một người mượn đang giữ 5 mẫu, xin thêm mẫu thứ 6 qua link | Bị chặn, báo đã đạt giới hạn | |
| AD-32 | Biên | Xin mượn qua link với hạn trả 31 ngày | Bị chặn hoặc tự giới hạn về 30 ngày | |
| AD-33 | Đúng | Nhân viên tạo yêu cầu mượn cho người đó với 6 mẫu (không qua link) | Không bị giới hạn (trang Cấu hình ghi "nhân viên cho mượn không bị giới hạn bởi mục này") | |
| AD-34 | Chặn | Nhập số mẫu hoặc số ngày bằng 0, âm, có chữ | Bị chặn | |

### 3.4. Tra mã vạch

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-35 | Đúng | Ở form tạo sản phẩm, nhập một mã vạch có thật mà chưa sản phẩm nào có | Tên, thương hiệu, dung tích được điền sẵn từ nguồn đầu tiên trong danh sách có sản phẩm | |
| AD-36 | Đúng | Kéo đổi thứ tự nguồn (ví dụ đưa Open Beauty Facts lên đầu), lưu, thử lại | Hệ thống hỏi theo thứ tự mới | |
| AD-37 | Biên | Tắt tra mã vạch bên ngoài, nhập mã vạch mới | Không điền sẵn gì, người dùng tự nhập | |
| AD-38 | Biên | Nhập mã vạch mà không nguồn nào có | Không treo form, báo không tìm thấy, cho nhập tay | |

### 3.5. Đặt xe và đơn vị vận chuyển

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-39 | Chặn | Mở phần Đặt xe vận chuyển | Ngày 14/12/2026 trang báo máy chủ chưa đặt khoá cài đặt, chưa đặt xe Grab / Ahamove / Lalamove được. Ghi **Bị chặn** cho tới khi đội phát triển cài xong | |
| AD-40 | Đúng | Nhập điểm lấy hàng: tên, số điện thoại, tỉnh / thành, số nhà; lấy tọa độ bằng Google Maps → Dán tọa độ, hoặc bấm trên bản đồ | Lưu được; ghim trên bản đồ đúng vị trí kho | |
| AD-41 | Chặn | Số điện thoại sai định dạng; tọa độ dán sai định dạng | Bị chặn, báo rõ | |
| AD-42 | Đúng | Chuyển tài khoản Sandbox / Production cho một hãng, lưu | Đơn mới dùng tài khoản mới; đơn đã đặt vẫn giữ tài khoản lúc đặt | |
| AD-43 | Đúng | Ở **Đơn vị vận chuyển**, tắt một hãng (ví dụ J&T) | Form tạo phiếu vận chuyển không còn hãng này; phiếu cũ dùng J&T vẫn hiện đúng. Bật lại sau khi test | |
| AD-44 | Chặn | Xoá một hãng đã có phiếu dùng | Bị chặn, hoặc chỉ cho tắt | |

## 4. Danh mục

Chỉ thêm / sửa / xoá trên mục `TEST` tự tạo.

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-45 | Đúng | **Shop:** thêm shop `TEST`, gán PIC, nhập Id shop Shopee | Shop hiện trong danh sách; sản phẩm mới của shop tự nhận PIC này | |
| AD-46 | Chặn | Thêm shop trùng Id shop Shopee với shop đã có | Bị chặn, báo trùng | |
| AD-47 | Chặn | Xoá shop đang có sản phẩm hoặc đơn vị | Bị chặn, hoặc cảnh báo rõ hậu quả trước khi xoá | |
| AD-48 | Đúng | **Thương hiệu:** thêm, sửa tên, xoá thương hiệu `TEST` không có sản phẩm | Làm được | |
| AD-49 | Chặn | Thêm thương hiệu trùng tên (khác hoa / thường, ví dụ `clio` và `Clio`) | Bị chặn hoặc cảnh báo trùng | |
| AD-50 | Đúng | **Ngành hàng:** ẩn một danh mục cấp 2 | Không chọn được cho sản phẩm mới; sản phẩm đã xếp vào vẫn giữ. Bỏ ẩn sau khi test | |
| AD-51 | Số liệu | **Đơn vị tính:** đổi tên `TEST` | Trang ghi rõ đổi tên sẽ đổi ở mọi sản phẩm: kiểm tra sản phẩm dùng đơn vị đó hiện tên mới | |
| AD-52 | Đúng | **Mục đích sử dụng:** xem danh sách | Đối chiếu BR-32: Daily (Mass Live, Icon, Uppor), SBE, Mega (đầu, giữa, cuối tháng), Event, Minigame, Trả brand | |
| AD-53 | Chặn | Kiểm tra **Minigame** trong danh sách mục đích sử dụng | Recap 04/12 chốt quà minigame không nhập kho BK (BR-31), nên Minigame không nên có ở form nhập kho. Còn thì ghi **Cần xem** vì ISS-20 chưa chốt | |
| AD-54 | Đúng | Kéo đổi thứ tự mục đích sử dụng | Form gắn thẻ hiện theo thứ tự mới | |
| AD-55 | Đúng | **Tình trạng nhập hàng:** tick "Bắt buộc ghi chú" cho **Hư hỏng** | Ở form gắn thẻ, chọn Hư hỏng mà không ghi chú thì không lưu được | |
| AD-56 | Số liệu | Đổi tên hoặc xoá một tình trạng nhập hàng `TEST` đã dùng | Sản phẩm đã chọn tình trạng đó vẫn giữ tên cũ (trang ghi rõ như vậy) | |
| AD-57 | Đúng | **Tình trạng sử dụng:** thêm `TEST đã dùng 1 lần`, tick bắt buộc ghi chú | Khi mang hàng về kho, chọn tình trạng này mà không ghi chú thì bị chặn | |
| AD-58 | Đúng | **Lý do xuất kho:** xem danh sách | Hiện có: Trả brand, Tặng / tiêu hao, Thanh lý, Từ thiện. Không còn "Xuất kho (lý do khác)" (xem 21/12/2026) | |
| AD-59 | Chặn | Tìm lý do **Chuyển kho** | Chưa có (bộ lọc ở danh sách vận chuyển lại có). Ghi **Cần xem** vì ISS-19 chưa chốt | |
| AD-60 | Đúng | Tắt một lý do xuất kho `TEST` | Không còn được đề xuất ở phiếu mới; phiếu và đơn vị đã dùng vẫn giữ | |
| AD-61 | Chặn | **Danh sách địa chỉ:** xoá một tỉnh / phường đang có đơn vận chuyển dùng | Bị chặn | |
| AD-62 | Đúng | **Vị trí kho:** xem 3 kho Lucky, Min, Mit với tòa, tầng, người phụ trách | Đúng thực tế; người phụ trách là PIC chính của kho | |
| AD-63 | Chặn | Xoá một vị trí kho đang có đơn vị | Bị chặn | |
| AD-64 | Đúng | **Vị trí studio:** thêm `TEST Stu`, xem số món | Hiện trong danh sách chọn khi mang ra studio; số món đếm đúng | |
| AD-86 | Đúng | Studio từng có hàng, nay trống: mở nút ba chấm, bấm **Ngừng dùng** | Studio không còn hiện khi mang hàng ra; lịch sử cũ giữ nguyên | **Không đạt** (28/12/2026): chưa có nút này, [việc 31](kiem-lai-viec-hub.md) |
| AD-87 | Quyền | Đổi PIC của một shop `TEST` từ Lucky sang Mit | Lucky không còn thấy hàng của shop đó, Mit thấy | **Đạt** (30/12/2026): PIC phụ của Lucky thấy sản phẩm khi shop thuộc Lucky, hết thấy khi đổi sang Mit. Chưa xem bằng tài khoản Mit |

## 5. Nhập dữ liệu từ file

Nhập theo thứ tự: **Người dùng → Vị trí → Thương hiệu → Sản phẩm**. Dùng file mẫu tải từ trang, sửa thành dữ liệu `TEST`.

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-65 | Đúng | Nhập file người dùng 2 dòng: 1 dòng có mật khẩu (≥ 8 ký tự), 1 dòng không | Bấm Kiểm tra file thì xem trước được; xác nhận xong: dòng có mật khẩu tạo tài khoản ngay, dòng không có nhận link mời | |
| AD-66 | Chặn | File có 1 dòng lỗi (sai vai trò, email sai định dạng, mật khẩu < 8 ký tự) | Báo đúng dòng lỗi; **cả file không ghi dòng nào** | |
| AD-67 | Biên | File có email đã có tài khoản | Dòng đó được bỏ qua, các dòng khác vẫn ghi | |
| AD-68 | Biên | File người dùng 501 dòng | Bị chặn vì vượt 500 dòng | |
| AD-69 | Chặn | Nhập file sản phẩm **trước** file thương hiệu, có thương hiệu chưa tồn tại | Báo lỗi không tìm thấy thương hiệu / PIC theo tên | |
| AD-70 | Biên | File sản phẩm có dòng trùng cả Item ID lẫn mã canonical với sản phẩm đã có | Ghi đè theo file mới, không ra sản phẩm thứ 2. Chỉ trùng Item ID, hoặc chỉ trùng mã canonical, thì ra sản phẩm mới là đúng. Dòng để trống mã canonical vẫn nhập được, không báo lỗi; Item ID đã có thì cập nhật sản phẩm cũ, giữ mã canonical (BR-09, chốt lại 28/12/2026) | |
| AD-88 | Đúng | Dòng trùng **cả** Item ID lẫn mã canonical | Cập nhật sản phẩm cũ, không ra sản phẩm thứ 2 | **Đạt** (30/12/2026): bật ô "Cập nhật sản phẩm trùng cả Item ID lẫn mã canonical" thì sửa sản phẩm cũ. Không bật thì báo lỗi và nhắc bật |
| AD-89 | Đúng | Dòng chỉ trùng mã canonical, khác Item ID | Ra sản phẩm mới (một mã canonical có nhiều Item ID) | **Đạt** (28/12/2026) |
| AD-90 | Biên | Dòng chỉ trùng Item ID, khác mã canonical | Ra sản phẩm mới | **Đạt** (30/12/2026): bật hay không bật ô Cập nhật đều ra sản phẩm mới |
| AD-91 | Biên | Dòng để trống mã canonical, Item ID **đã có** trên web | Cập nhật sản phẩm cũ, giữ mã canonical cũ | **Đạt** (30/12/2026): đổi tên sản phẩm cũ, mã canonical cũ còn nguyên (có bật ô Cập nhật) |
| AD-92 | Chặn | Dòng để trống mã canonical, Item ID đang có ở **nhiều** sản phẩm | Báo lỗi dòng đó, vì không biết cập nhật sản phẩm nào | **Đạt** (30/12/2026): báo Item ID đang có ở 2 sản phẩm, liệt kê cả hai, nhắc điền mã canonical |
| AD-93 | Chặn | File có 2 dòng giống hệt nhau | Báo trùng trong file | **Đạt** (30/12/2026): chặn và chỉ rõ dòng. Hai dòng đều trống mã canonical thì chỉ cảnh báo "sẽ nhập hai lần" |
| AD-71 | Biên | File có dấu tiếng Việt, dấu phẩy trong tên sản phẩm, giá có dấu chấm ngăn cách | Đọc đúng, không lỗi font, không tách sai cột | |
| AD-72 | Chặn | Tải lên file không phải CSV (xlsx, ảnh) | Bị chặn ngay | |
| AD-73 | Số liệu | Sau khi nhập xong | Số sản phẩm ở trang Sản phẩm, số shop, số thương hiệu tăng đúng bằng số dòng đã ghi; Nhật ký thao tác có dòng ghi nhận | |

## 6. Phiên live, máy quét

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-74 | Đúng | **Phiên live:** lên lịch một phiên `TEST`, loại Hằng ngày / Mega | Phiên hiện trong danh sách với nền tảng, bàn live, host, giờ bắt đầu | |
| AD-75 | Chặn | Lên lịch phiên với giờ kết thúc trước giờ bắt đầu, hoặc thiếu nền tảng | Bị chặn | |
| AD-76 | Đúng | **Lượt quét máy cầm tay:** quét thử bằng máy Chainway, bấm Dừng | Lượt quét được ghi lại với người quét, số thẻ, số khớp / không xác định | |
| AD-77 | Đúng | **Thẻ RFID → Đang chờ từ máy quét:** có thẻ chưa gắn sản phẩm (ví dụ thẻ do PIC phụ A quét từ 10 ngày trước) | Bấm Đăng ký thì mở form gắn thẻ cho thẻ đó; bấm Không đăng ký thì thẻ rời khỏi danh sách chờ | |

## 7. Truy vết và số liệu tổng

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| AD-78 | Số liệu | Sau mỗi phần ở trên, mở **Nhật ký thao tác**, lọc theo người thực hiện = Admin | Mọi thay đổi đều có dòng ghi: thời gian, người, đối tượng, nội dung. Không có mật khẩu hay mã bí mật nào trong nhật ký | |
| AD-79 | Đúng | Lọc nhật ký theo đối tượng (ví dụ `loans`, `team`) và theo khoảng ngày | Lọc đúng | |
| AD-80 | Số liệu | So số món đang trong kho ở 3 chỗ: (1) **Tổng quan › ô Tồn kho** ("… thẻ đang có trong kho", cột giữa bên trái); (2) **Tổng quan › khung Thẻ theo trạng thái › Trong kho** (cột phải, dưới "Sản phẩm theo shop"); (3) **trang Tồn kho › ô Đang trong kho** | Ba số bằng nhau. Tên ô sẽ đổi theo [việc 82](kiem-lai-viec-hub.md): "món đang có trong kho" và "Hàng theo trạng thái" | 14/12 15:27–16:51: **Không đạt** ((2) lớn hơn (1), (3) đúng 1 món). 17:37 sau bản mới `index-C7eGKNbO.js`: **Đạt** (8 = 8 = 8) |
| AD-81 | Số liệu | So **Tổng quan** với **Xuất studio** | Ngày 14/12/2026 lệch: Tổng quan ghi Đang ở studio **2**, trang Xuất studio không có đơn vị nào. Tìm nguyên nhân và ghi lại | |
| AD-82 | Số liệu | Trang Tồn kho → Đối soát tồn trong kỳ | Tồn đầu kỳ + Nhập mới + Nhập lại kho − Xuất kho − Tiêu huỷ = Tồn cuối kỳ (ngày 14/12/2026: 0 + 5 + 8 − 8 − 0 = 5) | |
| AD-83 | Đúng | Trang Tồn kho → Xuất Excel | File mở được, số liệu khớp màn hình, tiếng Việt không lỗi font | |
| AD-84 | Quyền | Đổi bộ lọc kho trên Tổng quan: Toàn kho / Lucky / Min / Mit | Số liệu mỗi kho cộng lại bằng Toàn kho | |
| AD-85 | Số liệu | Ô **Hàng đang quản lý**: đổi bộ lọc Lucky / Min / Mit, xem 3 dòng Thẻ riêng, Thẻ chung, Không thẻ | Mỗi dòng cộng 3 kho bằng Toàn kho; nhóm của Lucky không bị tính vào Min, Mit | Chờ [việc 82](kiem-lai-viec-hub.md) |

## Chạy tự động trên staging (`more_flows.py`, danh mục)

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả (14/12/2026, tự động) |
|---|---|---|---|---|
| DM-01 | Đúng | Thêm Mục đích sử dụng "TEST-AUTO Mục đích kiểm thử" | Có trong danh sách | **Đạt** |
| DM-02 | Đúng | PIC phụ A mở form nhập hàng | Thấy mục mới ngay | **Đạt** |
| DM-03 | Chặn | Thêm trùng tên "Event" | Bị chặn, báo rõ | **Đạt**, nhưng thông báo lẫn tiếng Anh và mã lỗi: "(A label named Event already exists) SAMPLE_LABEL_NAME_TAKEN" (G21) |
| DM-04 | Đúng | Sửa tên mục vừa thêm | Đổi tên | **Đạt** |
| DM-05 | Đúng | Xoá mục vừa thêm | Không còn trong danh sách | **Đạt** (đã dọn sạch) |

## 8. Lỗi và điểm lệch đã thấy khi khảo sát (14/12/2026)

| Mã TC | Nội dung | Liên quan |
|---|---|---|
| AD-29 | Chưa có mốc cảnh báo 1 năm | BR-17, recap 04/12 |
| AD-53 | Minigame còn trong mục đích sử dụng khi nhập kho | BR-31, ISS-20 |
| AD-59 | Lý do xuất kho chưa có Chuyển kho | ISS-19 |
| AD-39 | Chưa đặt xe được: máy chủ thiếu khoá cài đặt; GHN chưa cài đặt | ISS-21 |
| AD-80 | Số "trong kho" ở Tổng quan (6) lệch trang Tồn kho (5) | FR-41, FR-44 |
| AD-81 | Tổng quan báo 2 món ở studio, trang Xuất studio trống | FR-41 |
| — | Trang Khoản mượn ghi "Mỗi khoản mượn đều do Lead Sample duyệt", trong khi recap chốt ai cũng duyệt được (test ở kịch bản Quản kho, PIC chính, PIC phụ) | BR-24, FR-30 |
