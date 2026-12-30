# 2. Yêu cầu chức năng

[← Về mục lục](../../README.md)

Mỗi yêu cầu gồm: mô tả, người dùng, mức ưu tiên, màn hình và quy tắc liên quan, và **tiêu chí chấp nhận** viết theo dạng "Khi … thì …". Tester dùng tiêu chí chấp nhận để viết kịch bản kiểm thử; khách hàng dùng để nghiệm thu.

## Bảng tổng hợp

| Mã | Tên yêu cầu | Người dùng | Ưu tiên |
|---|---|---|---|
| FR-01 | Đăng nhập bằng email và mật khẩu | Mọi người dùng nội bộ | Must |
| FR-02 | Chuyển đến đúng trang theo vai trò sau khi đăng nhập | Mọi người dùng nội bộ | Must |
| FR-03 | Quên mật khẩu / đặt lại mật khẩu | Mọi người dùng nội bộ | Must |
| FR-04 | Tạo, sửa, khoá tài khoản; gắn vai trò và kho | Super Admin | Must |
| FR-05 | Tạo, sửa, xoá kho; gắn PIC chính và PIC phụ | Super Admin | Must |
| FR-06 | Khai báo khu nhận hàng và studio | Super Admin | Must |
| FR-07 | Đăng ký máy quét theo kho | Super Admin | Must |
| FR-08 | Quản lý danh mục dùng chung | Super Admin | Must |
| FR-09 | Cấu hình ngưỡng cảnh báo và giới hạn mượn | Super Admin | Must |
| FR-10 | Tải lên file shop + PIC + deal list | Super Admin | Must |
| FR-11 | Xem trước kết quả nhập trước khi ghi | Super Admin | Must |
| FR-12 | Ghi đè dữ liệu trùng, lưu file gốc và lịch sử nhập | Super Admin | Must |
| FR-13 | Gắn file nhập với phiên live | Super Admin | Should |
| FR-14 | Quản lý shop: kho, PIC chính, lọc shop chưa có PIC chính | Super Admin, Quản kho | Must |
| FR-15 | Quản lý sản phẩm: xem, lọc thiếu thông tin, sửa, đánh dấu cần trả brand | Super Admin, Quản kho, PIC | Must |
| FR-16 | Quản lý thương hiệu: tìm kiếm, đổi tên, gộp trùng | Super Admin | Should |
| FR-17 | Nhận mã tem từ máy quét vào danh sách chờ gán | PIC phụ, PIC chính, Quản kho | Must |
| FR-18 | Gán thẻ vào sản phẩm (một hoặc nhiều tem cùng lúc) | PIC phụ, PIC chính, Quản kho | Must |
| FR-19 | Nhập thông tin riêng của từng món hàng | PIC phụ, PIC chính, Quản kho | Must |
| FR-20 | Chụp và lưu ảnh món hàng khi nhận | PIC phụ | Should |
| FR-21 | Tồn kho lưu trữ cho hàng không có trong deal list | PIC phụ, Quản kho | Must |
| FR-22 | Tạo yêu cầu xuất hàng đi live | PIC phụ, Quản kho | Must |
| FR-23 | PIC chính duyệt hoặc từ chối yêu cầu xuất | PIC chính | Must |
| FR-24 | Soạn hàng, quét xuất, chọn mục đích và studio | PIC phụ, Quản kho | Must |
| FR-25 | Nhận lại hàng sau live, ghi tình trạng | PIC phụ, Quản kho | Must |
| FR-26 | Chuyển hàng giữa các studio (Live Daily) | PIC phụ, Quản kho | Must |
| FR-27 | Xuất hàng cho Event / Minigame | PIC phụ, PIC chính | Must |
| FR-28 | Tạo và quản lý link mượn riêng cho từng người mượn | Super Admin, Quản kho, PIC | Must |
| FR-29 | Người mượn gửi yêu cầu mượn qua link | KOL / KOC | Must |
| FR-30 | Duyệt yêu cầu mượn | Mọi người dùng nội bộ | Must |
| FR-31 | Bàn giao hàng cho mượn, ký nhận, ảnh và biên bản | PIC phụ, Quản kho | Must |
| FR-32 | Nhắc hạn trả và cảnh báo quá hạn | Hệ thống | Must |
| FR-33 | Nhận hàng trả từ người mượn | PIC phụ, Quản kho | Must |
| FR-34 | Phiếu vận chuyển (trả brand, event, gửi người mượn, chuyển kho) | PIC phụ, Quản kho | Must |
| FR-35 | Kiểm tra cận date và lưu kho quá hạn mỗi ngày | Hệ thống | Must |
| FR-36 | Thông báo và popup cảnh báo theo phạm vi kho | Hệ thống | Must |
| FR-37 | Xử lý hàng cảnh báo: trả brand hoặc thanh lý | PIC chính; PIC phụ (thanh lý, tiêu hủy) | Must |
| FR-38 | Tra cứu hàng | Mọi người dùng nội bộ | Must |
| FR-39 | Lịch sử (hành trình) của từng món hàng | Mọi người dùng nội bộ | Must |
| FR-40 | Nhật ký chỉnh sửa dữ liệu (cũ → mới) | Super Admin, Quản kho | Must |
| FR-41 | Trang tổng quan | Mọi người dùng nội bộ | Should |
| FR-42 | Báo cáo và xuất Excel | Super Admin, Quản kho, PIC chính | Should |
| FR-43 | Kiểm kê | PIC, Quản kho | Could |
| FR-44 | Trang Tồn kho: số lượng luôn cập nhật, biến động theo kỳ, đối soát, nhật ký ra / vào kho | Quản kho, PIC | Should |
| FR-45 | Báo cáo theo tháng và theo quý | Super Admin, Quản kho, PIC chính | Should |

---

## 2.1. Đăng nhập và tài khoản

### FR-01 · Đăng nhập bằng email và mật khẩu (Must)
**Người dùng:** mọi người dùng nội bộ · **Màn hình:** SCR-01

Người dùng nhập email và mật khẩu để vào hệ thống. Chỉ người được Super Admin tạo hoặc mời mới có tài khoản.

**Tiêu chí chấp nhận:**
- Khi nhập đúng email và mật khẩu của tài khoản đang hoạt động, thì người dùng vào được hệ thống.
- Khi nhập sai email hoặc mật khẩu, thì hệ thống báo "Email hoặc mật khẩu không đúng" và không cho vào.
- Khi tài khoản đã bị khoá, thì hệ thống báo "Tài khoản đã bị khoá" và không cho vào.

### FR-02 · Chuyển đến đúng trang theo vai trò (Must)
**Người dùng:** mọi người dùng nội bộ · **Quy tắc:** BR-01, BR-02

**Tiêu chí chấp nhận:**
- Khi Super Admin đăng nhập, thì hệ thống mở trang ADMIN.
- Khi Quản kho đăng nhập, thì hệ thống mở trang SampleFlow với phần tổng quan của cả 3 kho.
- Khi PIC chính hoặc PIC phụ đăng nhập, thì hệ thống mở trang SampleFlow chỉ với dữ liệu của kho mình.
- Khi người dùng gõ đường dẫn của trang không thuộc quyền mình, thì hệ thống chặn và chuyển về trang của mình.

### FR-03 · Quên mật khẩu, đặt lại mật khẩu (Must)
**Người dùng:** mọi người dùng nội bộ · **Màn hình:** SCR-01

**Tiêu chí chấp nhận:**
- Khi người dùng chọn "Quên mật khẩu" và nhập email đã đăng ký, thì hệ thống gửi link đặt lại mật khẩu tới email đó.
- Khi Super Admin bấm "Gửi lại mật khẩu" cho một tài khoản, thì người đó nhận được link đặt lại.
- Link đặt lại chỉ dùng được một lần và hết hạn sau thời gian cấu hình.

### FR-04 · Tạo, sửa, khoá tài khoản (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A03 · **Quy tắc:** BR-03, BR-04, BR-21

Super Admin tạo tài khoản (hoặc gửi lời mời), chọn vai trò và kho; sửa thông tin; khoá hoặc mở khoá.

**Tiêu chí chấp nhận:**
- Khi tạo tài khoản PIC chính hoặc PIC phụ mà không chọn kho, thì hệ thống không cho lưu và báo "Chọn kho cho tài khoản này".
- Khi gắn PIC chính cho một kho đã có PIC chính, thì hệ thống không cho lưu và báo kho đã có PIC chính.
- Khi đổi vai trò của một người, thì hệ thống hỏi xác nhận trước khi lưu và ghi vào nhật ký.
- Khi khoá một tài khoản, thì người đó không đăng nhập được nữa; dữ liệu và lịch sử của họ vẫn giữ nguyên.
- Danh sách tài khoản có tìm kiếm, lọc theo vai trò và theo kho, hiện trạng thái và lần đăng nhập gần nhất.

## 2.2. Thiết lập kho, danh mục, cấu hình

### FR-05 · Tạo, sửa, xoá kho (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A02 · **Quy tắc:** BR-03, BR-05, BR-06

Mỗi kho gồm: tòa, tầng, tên kho, PIC chính, các PIC phụ. Mã kho do hệ thống tự sinh.

**Tiêu chí chấp nhận:**
- Khi tạo kho thiếu tòa, tầng, tên kho hoặc PIC chính, thì hệ thống không cho lưu.
- Khi tên kho trùng với kho đã có (không phân biệt hoa thường), thì hệ thống báo "Tên kho đã tồn tại".
- Ô PIC chính chỉ liệt kê tài khoản vai trò PIC chính (Thủ kho); ô PIC phụ chỉ liệt kê tài khoản vai trò PIC phụ (Nhân viên kho) và chọn được nhiều người.
- Khi bỏ một PIC phụ khỏi kho, thì người đó không còn thấy shop nào của kho; các shop vẫn do PIC chính và các PIC phụ còn lại quản lý chung (chốt 16/12/2026).
- Khi xoá một kho còn shop, còn người hoặc còn máy quét, thì hệ thống chặn và cho biết còn bao nhiêu shop, người, máy.
- Khi xoá kho đủ điều kiện, thì người dùng phải gõ lại tên kho để xác nhận.
- Bấm vào một kho thì mở trang chi tiết kho: số shop, số sản phẩm, số món trong kho, PIC chính, danh sách PIC phụ, máy quét, danh sách shop có tìm kiếm và phân trang.

### FR-06 · Khai báo khu nhận hàng và studio (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A02 · **Quy tắc:** BR-05

**Tiêu chí chấp nhận:**
- Super Admin khai báo được tầng Trệt là khu nhận hàng.
- Super Admin thêm, sửa, ẩn, xoá được studio (mã, tên, tầng); mặc định có ST2 (Lầu 2), ST3 (Lầu 3), ST5 (Lầu 5).
- Khi xoá studio còn hàng đang ở đó, thì hệ thống chặn.
- Studio đã ẩn không xuất hiện khi chọn studio để xuất hàng.

### FR-07 · Đăng ký máy quét (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A02 · **Quy tắc:** BR-07

**Tiêu chí chấp nhận:**
- Mỗi máy quét được gắn với một kho.
- Super Admin cấp lại token hoặc tạm khoá được một máy.
- Khi máy gửi mã tem lên, hệ thống biết tem được quét ở kho nào và do ai quét.
- Có lịch sử các lượt quét của từng máy: thời điểm, người quét, số tem đọc được, số tem khớp và không xác định.

### FR-08 · Quản lý danh mục dùng chung (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A04

Các danh mục: ngành hàng (ngành, cấp 1, cấp 2), đơn vị tính, mục đích, tình trạng khi nhận, tình trạng khi trả về, lý do rời kho, loại người mượn.

**Tiêu chí chấp nhận:**
- Super Admin thêm, đổi tên, sắp xếp, ẩn được từng giá trị.
- Đổi tên một giá trị thì mọi nơi đang dùng giá trị đó hiển thị tên mới.
- Giá trị đã ẩn không còn được chọn cho dữ liệu mới nhưng dữ liệu cũ vẫn giữ.
- Có thể đánh dấu "bắt buộc ghi chú" cho một tình trạng (ví dụ Hư hỏng, Đã dùng).

### FR-09 · Cấu hình ngưỡng cảnh báo và giới hạn mượn (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A04 · **Quy tắc:** BR-17, BR-18, BR-19

**Tiêu chí chấp nhận:**
- Super Admin sửa được: ngưỡng cận date (ngày), thời gian lưu kho tối đa cho hàng cần trả brand và không cần trả brand (tháng), bật / tắt popup, số món tối đa và số ngày tối đa khi mượn.
- Giá trị phải là số lớn hơn 0; nếu không thì báo lỗi.
- Mọi lần đổi cấu hình được ghi vào nhật ký (cũ → mới).
- Mọi trang dùng ngưỡng cận date đều lấy từ cấu hình này, không dùng số cố định.

## 2.3. Nhập dữ liệu

### FR-10 · Tải lên file shop + PIC + deal list (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A05 · **Quy tắc:** BR-08, BR-09, BR-10

Super Admin tải lên **một file** (.xlsx hoặc .csv) gồm danh sách shop, người phụ trách và sản phẩm (deal list) của phiên live.

**Tiêu chí chấp nhận:**
- Hệ thống nhận file .xlsx và .csv.
- Có nút tải file mẫu, ghi rõ cột bắt buộc: Shop ID, Tên shop, Kho, Item ID, Tên sản phẩm, Thương hiệu. Cột tuỳ chọn: mã canonical, phân loại, Model ID, giá gốc, giá deal, đơn vị tính, ngành và danh mục, link, ảnh, cần trả brand.
- Mọi cột trong file mẫu đều được đọc và lưu (không bỏ qua cột phân loại).
- Chỉ tài khoản Super Admin thấy và dùng được chức năng này.

### FR-11 · Xem trước kết quả nhập (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A05

**Tiêu chí chấp nhận:**
- Sau khi tải file, hệ thống hiện số dòng **Tạo mới / Ghi đè / Không đổi / Lỗi** trước khi ghi.
- Dòng ghi đè hiện rõ trường nào đổi, giá trị cũ → mới.
- Dòng lỗi ghi rõ dòng số mấy, cột nào, lý do (thiếu Shop ID, thiếu Item ID, trùng cả Item ID lẫn mã canonical, kho không tồn tại, sai định dạng).
- Chưa ghi gì vào hệ thống cho đến khi Super Admin bấm xác nhận.
- Khi file có dòng lỗi, hệ thống không cho xác nhận; Super Admin sửa file và tải lại.

### FR-12 · Ghi đè dữ liệu trùng, lưu file gốc và lịch sử nhập (Must)
**Người dùng:** Super Admin · **Màn hình:** SCR-A05 · **Quy tắc:** BR-09, BR-10

**Tiêu chí chấp nhận:**
- Khi một dòng có cùng Item ID và cùng mã canonical với sản phẩm đã có nhưng khác thông tin, thì hệ thống ghi đè bằng dữ liệu của file mới và ghi giá trị cũ vào nhật ký.
- Trùng cả Item ID lẫn mã canonical mới là trùng (chốt lại 28/12/2026). Cùng mã canonical nhưng khác Item ID, hoặc cùng Item ID nhưng khác mã canonical, thì ra 2 sản phẩm, không báo lỗi, không ghi đè nhau.
- Khi một dòng để trống mã canonical, thì vẫn nhập được, không báo lỗi (chốt lại 21/12/2026).
- Khi một dòng để trống mã canonical mà Item ID đã có trên hệ thống, thì cập nhật sản phẩm đó và giữ nguyên mã canonical đang có. Nếu Item ID đang ở nhiều sản phẩm thì báo lỗi dòng đó (chốt 28/12/2026).
- Khi PIC chính của một shop trong file khác với hiện tại, thì hệ thống cập nhật theo file; PIC phụ đi theo PIC chính, không gán riêng từng shop.
- Mọi file gốc đều được lưu; có danh sách lịch sử nhập gồm tên file, người tải, thời gian, số tạo mới / ghi đè / không đổi / lỗi, và nút tải lại file gốc.

### FR-13 · Gắn file nhập với phiên live (Should)
**Người dùng:** Super Admin · **Màn hình:** SCR-A05

**Tiêu chí chấp nhận:**
- Khi tải file, Super Admin chọn phiên live (hoặc tạo phiên mới: tên, loại Mega / Daily, ngày, studio).
- Sản phẩm của file được gắn với phiên live đã chọn; xem được danh sách sản phẩm theo từng phiên.

## 2.4. Shop, sản phẩm, thương hiệu

### FR-14 · Quản lý shop (Must)
**Người dùng:** Super Admin (sửa), Quản kho (xem) · **Màn hình:** SCR-A06 · **Quy tắc:** BR-01, BR-11

**Tiêu chí chấp nhận:**
- Bảng shop có các cột: Shop, Shop ID, Kho, PIC chính, Ngành hàng, Số sản phẩm, Cập nhật lần cuối.
- Lọc được theo kho, theo PIC chính và theo "Chưa có PIC chính"; tìm theo tên shop, Shop ID, PIC.
- Bấm tên shop mở form sửa: kho, PIC chính (tự điền theo kho, chỉ hiển thị), ngành hàng.
- Form thêm shop cho dán nguyên link shop Shopee, hệ thống tự tách lấy Shop ID; báo ngay nếu Shop ID đã tồn tại.
- PIC phụ quản lý chung mọi shop của PIC chính, không gán từng shop cho PIC phụ (chốt 16/12/2026). Thêm hoặc gỡ PIC phụ ở trang Nhân viên thì người đó thấy hoặc mất toàn bộ shop của PIC chính.
- Mọi thay đổi kho và PIC được ghi nhật ký.

### FR-15 · Quản lý sản phẩm (Must)
**Người dùng:** Super Admin, Quản kho, PIC chính, PIC phụ (theo phạm vi kho) · **Màn hình:** SCR-A07, SCR-S05 · **Quy tắc:** BR-12, BR-21

**Tiêu chí chấp nhận:**
- Bảng sản phẩm có: ảnh nhỏ, tên, phân loại, Shop ID, Item ID, thương hiệu, kho, đơn vị tính, giá gốc, giá deal.
- Lọc được theo kho, shop, thương hiệu, ngành, "cần trả brand", "còn thiếu thông tin" (thiếu ảnh, thiếu Item ID, thiếu danh mục).
- Bấm vào một dòng mở trang chi tiết sản phẩm: thông tin, các món hàng thật của sản phẩm, lịch sử chỉnh sửa.
- Form sửa sản phẩm hiện sẵn **đầy đủ** dữ liệu đang có (giá, link, Item ID…); lưu không làm mất dữ liệu ô không sửa.
- Bật / tắt được "Cần trả brand" cho một hoặc nhiều sản phẩm cùng lúc.
- PIC của sản phẩm lấy theo shop; không để trống khi shop đã có PIC.

### FR-16 · Quản lý thương hiệu (Should)
**Người dùng:** Super Admin · **Màn hình:** SCR-A08

**Tiêu chí chấp nhận:**
- Thương hiệu lấy từ cột Thương hiệu của file nhập, không lấy từ tên shop.
- Bảng thương hiệu có: tên, số shop, số sản phẩm, lượt lên sóng theo tháng (có bộ lọc chọn tháng), ô tìm kiếm.
- Có chức năng **gộp**: chọn thương hiệu giữ lại, mọi sản phẩm của thương hiệu bị gộp chuyển sang; ghi nhật ký.
- Khi thêm thương hiệu có tên gần giống thương hiệu đã có, hệ thống gợi ý "Đã có: …".
- Không cho xoá thương hiệu còn sản phẩm.

## 2.5. Nhận hàng và nhập kho

### FR-17 · Nhận mã tem từ máy quét (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S02 · **Quy tắc:** BR-13

**Tiêu chí chấp nhận:**
- Khi máy quét gửi lên tem mới (chưa gắn sản phẩm), tem xuất hiện ở danh sách "Chờ chọn sản phẩm" của kho tương ứng.
- Mỗi dòng hiện: mã EPC, máy quét, người quét, thời gian, ảnh (nếu có).
- Khi tem đã gắn với một món hàng khác, hệ thống không đưa vào danh sách chờ mà báo tem đã được dùng.
- Có thể bỏ qua (không đăng ký) một tem lạ.

### FR-18 · Gán thẻ vào sản phẩm (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S03 · **Quy tắc:** BR-13, BR-14

**Tiêu chí chấp nhận:**
- Chọn một hoặc nhiều tem rồi chọn một sản phẩm; mỗi tem trở thành một món hàng của sản phẩm đó.
- Ô chọn sản phẩm cho tìm theo tên, Item ID, Shop ID; chỉ liệt kê sản phẩm thuộc kho của người dùng (Quản kho thấy cả 3 kho).
- Sau khi chọn sản phẩm, hệ thống tự điền thông tin của mẫu (tên, thương hiệu, shop, giá, ngành, đơn vị tính, PIC) và không cho sửa ở bước này.
- Có thể quét mã vạch để hệ thống tự tìm sản phẩm; nếu sản phẩm chưa có mã vạch, mã vạch vừa quét được lưu cho sản phẩm.
- **Sản phẩm lớn dùng một thẻ chung** (ví dụ một hộp bút chì là một thẻ RFID). Các sản phẩm con bên trong không dán thẻ; mỗi phân loại con có **mã con do hệ thống tự sinh** khi lưu. Hàng nhỏ như son có thể gom thành một nhóm (hộp, túi zip hoặc khay), dán một thẻ cho cả nhóm; các món bên trong quản lý theo số lượng của từng mã con, ví dụ `SP-0301-01`. (BR-29, BR-33)
- **Form Gắn thẻ có 3 lựa chọn ở đầu form** (chốt 22/12/2026):
  - **Thẻ riêng:** 1 món = 1 thẻ. Quét một hoặc nhiều thẻ, các món phải giống nhau.
  - **Thẻ chung:** 1 nhóm (hộp, túi zip, khay) = 1 thẻ. Mỗi nhóm chỉ chứa 1 sản phẩm, nhập nhiều dòng sản phẩm con, mỗi dòng có số lượng, hạn dùng, tình trạng riêng. Quét lại thẻ của nhóm đã có thì thành nhập bổ sung.
  - **Không thẻ:** không dán thẻ, nhập theo số lượng (hàng event, hàng trả brand, hàng không có trong deal list).

### FR-19 · Nhập thông tin riêng của từng món hàng (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S03 · **Quy tắc:** BR-14, BR-15

**Tiêu chí chấp nhận:**
- Form có: phân loại (size / màu), hạn sử dụng (không bắt buộc, chốt 30/12/2026), ngày và **giờ** nhận (bắt buộc, mặc định lúc gán thẻ), mã vận đơn nhận (không bắt buộc), ngày mở bao bì và PAO (khi đã mở), tình trạng khi nhận (mặc định Còn nguyên), ghi chú tình trạng (bắt buộc với tình trạng được đánh dấu), mục đích sử dụng (danh sách theo BR-32).
- **Một form dùng chung cho 3 cách gán thẻ**, chọn bằng 3 nút ở đầu form: *Thẻ riêng* (1 sản phẩm = 1 thẻ), *Thẻ chung* (1 nhóm = 1 thẻ; nhóm là hộp, túi zip hoặc khay), *Không thẻ* (nhập tay, hàng event, hàng trả brand; logic giữ như hiện tại). Đổi nút không làm mất thông tin sản phẩm, nhận hàng, hạn dùng đã nhập.
- Form của **thẻ chung (1 nhóm = 1 thẻ)** giống hệt form thẻ riêng, chỉ khác mục Phân loại: thẻ riêng nhập **một** phân loại; thẻ chung nhập **nhiều** sản phẩm con, mỗi dòng có tên phân loại, số lượng, tình trạng và **ghi chú tình trạng** (bắt buộc khi chọn Đã dùng thử), ít nhất một dòng. Ghi chú tình trạng hiện ở chi tiết nhóm, nhật ký thao tác và file Excel. Vì đã chọn tình trạng ở từng dòng nên form thẻ chung không có mục "Tình trạng nhận". Quét thẻ của nhóm đã có thì thành nhập bổ sung, khu vực lấy theo nhóm. (BR-33)
- Mỗi nhóm chỉ chứa *một sản phẩm*, có thể có nhiều sản phẩm con (màu, size). Quét lại thẻ của nhóm đã có thì form tự điền sản phẩm của nhóm và khóa ô chọn sản phẩm; muốn nhập sản phẩm khác thì dùng nhóm khác, thẻ khác. (BR-33)
- **Thẻ chung và Không thẻ nhập theo dòng.** Mỗi dòng là những món giống hệt nhau, gồm: phân loại, số lượng, HSD (không bắt buộc), tình trạng (chọn được nhiều: Còn nguyên, Đã mở seal, Đã dùng thử, Móp / xước vỏ hộp, Thiếu phụ kiện, Hư hỏng), ghi chú tình trạng (bắt buộc khi có Đã dùng thử), ngày mở bao bì / bóc seal và PAO (không bắt buộc). Cuối mỗi dòng có hàng *Áp dụng cho tất cả* với 2 ô tick: HSD, Ngày mở và PAO; dòng được tick làm gốc, các dòng khác đổi theo, sửa tay ở dòng khác thì ô tick tự bỏ. Đầu mỗi dòng có số thứ tự và mã sản phẩm con; cuối danh sách có tổng *Số lượng* và số *Phân loại*. Tồn kho đếm Còn nguyên và Móp / xước vỏ hộp là nguyên seal, các tình trạng còn lại là đã dùng. Nút *＋ Thêm dòng* ở cuối danh sách mở một dòng trống, chép sẵn HSD và PAO của dòng trước. Khác HSD, tình trạng, ghi chú hoặc ngày mở thì tách dòng, mã sản phẩm con vẫn giữ nguyên. Ví dụ: 3 son đỏ nguyên seal một dòng, 1 son đỏ đã mở một dòng.
- Phần hạn dùng ở mỗi dòng **giữ đúng các trường của form cũ**: Hạn sử dụng; Ngày mở bao bì / bóc seal; Thời hạn sau mở (PAO) nhập số và chọn ngày / tháng / năm. Dòng *Hạn sau mở* tự tính, chỉ hiện khi đã có đủ ngày mở và PAO; nếu HSD tới trước thì lấy HSD. Ví dụ: HSD 24/12/2026, mở 18/12/2026, PAO 2 tháng → Hạn sau mở 24/12/2026. HSD còn từ 90 ngày trở xuống thì hiện cảnh báo số ngày còn lại và nhắc chọn dãy Kho cận date hoặc Kho thanh lý.
- Với hai cách này, mục *Tình trạng nhận* và *Hạn dùng* chung của form được ẩn vì đã nhập ở từng dòng. Không thẻ: đầu form không còn ô *Số lượng*; tổng tự cộng từ các dòng, hiện ở cuối khối Sản phẩm con.
- Ngày giờ nhận, mã vận đơn, khu vực, mục đích sử dụng nhập **một lần cho cả đợt**.
- Danh sách Đơn vị: dòng của nhóm hiện ảnh, *tên sản phẩm* đã chọn lúc gán thẻ, mã EPC, mã nhóm, số sản phẩm con và số món. Nhãn cạnh mã cho biết loại: *EPC* là thẻ riêng, *NHÓM* là thẻ chung, *MÃ TẠO* là không thẻ. Lọc Có thẻ gồm thẻ riêng và nhóm; lọc Không thẻ không có nhóm.
- Bấm dòng của nhóm thì mở thẳng trang chi tiết đơn vị, bố cục như thẻ riêng (định danh, ngành hàng, phụ trách, lịch sử thẻ, các thẻ cùng sản phẩm, khoản mượn, xuất studio, vận chuyển), thêm khối *Sản phẩm con* gồm Đang có và Đợt nhập.
- Trang Đơn vị chỉ có một nút *Gắn thẻ*; nhập hàng không thẻ thì vào form đó rồi chọn *Không thẻ*.
- Đầu form không có tiêu đề *Thẻ từ Web* và câu giới thiệu phiên quét; 3 nút chọn cách gán thẻ nằm trên cùng. Biểu tượng trên dải đen giống biểu tượng của nút đang chọn. Dải đen không có nút *Chọn lại thẻ* và *Quay lại*; muốn thoát thì bấm *Hủy* hoặc mũi tên ở đầu trang.
- Mỗi dòng: trên cùng là mã và chỗ thêm ảnh, dưới là 3 hàng: Phân loại, Số lượng; Tình trạng, Ghi chú tình trạng; HSD, Ngày mở bao bì / bóc seal, PAO.
- Danh sách này tên là *Sản phẩm con*. Mỗi sản phẩm con có chỗ *Thêm ảnh* (không bắt buộc, tối đa 12 ảnh): chụp hoặc chọn nhiều ảnh một lần, bấm ảnh để xem lớn, bấm × để bỏ. Ảnh lưu theo mã sản phẩm con và hiện ở chi tiết nhóm.
- **Album ảnh khi gắn thẻ:** chọn sản phẩm xong, ảnh sản phẩm tự hiện và nằm đầu album. Ảnh người dùng chụp hoặc thêm xếp lần lượt phía sau, xem bằng cách lướt album. Ảnh sản phẩm luôn là ảnh mặc định của đơn vị, ở cả danh sách và trang chi tiết (chốt 29/12/2026).
- Đầu các khối Nhận hàng, Tình trạng nhận, Hạn dùng là biểu tượng, không đánh số.
- Trên điện thoại, Thẻ chung và Không thẻ xếp theo thứ tự: Thông tin sản phẩm, Nhận hàng, Sản phẩm con (kèm Ghi chú). Ô nhập cao 32 đến 36px, chữ 13 đến 13,5px. Có từ 2 dòng sản phẩm con thì mỗi dòng thu thành một dòng tóm tắt (phân loại, số lượng, tình trạng, HSD), bấm vào mới mở; dòng để trống HSD ghi "chưa có HSD". Chọn Không thẻ thì không có dải đen ở đầu form.
- Trên điện thoại, trang chi tiết nhóm có: tên và mã thẻ, số món Trong kho / Ngoài kho, số sản phẩm con; 3 nút Mang ra studio, Cho mượn, Vận chuyển; 4 tab Sản phẩm con, Thông tin, Lịch sử, Phiếu. Đủ chức năng như bản web.
- Trên điện thoại, màn Gắn thẻ dùng menu của app SampleFlow (nền trắng, chia nhóm Kho mẫu, Xuất & mượn, Máy quét, Cài đặt và Công cụ), giống nhau ở web và máy quét. Nhóm Kho mẫu gồm Gắn thẻ, Sản phẩm, Đơn vị, Tra thẻ (chốt 16/12: có Sản phẩm và Đơn vị). Máy quét có đủ 3 nút Thẻ riêng, Thẻ chung, Không thẻ như web (chốt 22/12/2026), xếp thành một hàng rộng bằng nhau ở đầu form. Các trang danh sách trên máy quét: mỗi dòng là một thẻ dọc, bộ lọc nằm trong nút Bộ lọc, thanh thao tác hàng loạt chỉ hiện khi đã chọn. Mọi trang máy quét có thanh điều hướng tối ở đáy gồm 5 mục: Gắn thẻ, Xuất studio, Tra thẻ (nút tròn ở giữa), Khoản mượn, Vận chuyển (chốt 16/12); vì vậy trang Đơn vị trên máy quét không có nút Gắn thẻ riêng.
- Thông tin sản phẩm xếp theo hàng: Tên sản phẩm; Mã canonical, Thương hiệu, Đơn vị tính; Ngành, Danh mục cấp 1, Danh mục cấp 2; Tên shop, Shop ID, Item ID; Vị trí, PIC chính, PIC phụ; Link sản phẩm, Giá gốc, Giá deal.
- Mục đích sử dụng: bấm để chọn, chọn được nhiều, bấm lại để bỏ; nút đang chọn nền đen chữ trắng ở cả 3 cách gán thẻ.
- Ô ngày: gõ tay hoặc bấm vào ô để chọn trên lịch (chuyển tháng, gõ năm, Hôm nay, Xoá ngày). Ngày nhận chọn thêm được giờ, phút.
- Ô chọn (Khu vực, ngày / tháng / năm…) dùng chung một kiểu menu của hệ thống, không dùng menu mặc định của trình duyệt trên máy tính.
- Dòng bật / tắt *Tự lưu* chỉ hiện trên điện thoại; trên máy tính không có dòng này.
- Đang ở *Thẻ riêng* mà quét trúng thẻ của một nhóm đã có thì form tự chuyển sang *Thẻ chung* và nhập bổ sung; khu vực lấy theo nhóm, không sửa được.
- Khi xuất, lấy món hết hạn sớm nhất trước, tính cả hạn sau mở. Khi nhập lại, hàng giữ HSD cũ; món đi nguyên seal mà về đã dùng thì hỏi ngày mở và PAO.
- Hạn sử dụng gõ tay theo dạng ngày / tháng / năm phải được nhận ngay, không cần nhấn Enter hay chọn lịch.
- Khi bấm "Thêm đơn vị" mà còn ô không bắt buộc bị trống, hệ thống nhắc danh sách ô trống và cho chọn "Quay lại điền" hoặc "Vẫn lưu".
- Mọi cách tạo món hàng (kể cả "thêm đơn vị với tem mới" ở trang sản phẩm) đều phải qua đủ các ô bắt buộc trên.
- Sau khi lưu, món hàng có trạng thái **Trong kho** và vị trí là kho của shop.
- Hạn sau mở được tự tính = ngày mở + PAO.

### FR-20 · Chụp và lưu ảnh món hàng (Should)
**Người dùng:** PIC phụ · **Màn hình:** SCR-S03

**Tiêu chí chấp nhận:**
- Chụp hoặc tải lên tối đa 12 ảnh mỗi món (mặt trước, mặt sau, mã vạch, tem); ảnh đầu là ảnh bìa.
- Ảnh từ máy quét (nếu có) tự gắn vào món hàng.

### FR-21 · Tồn kho lưu trữ (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S06 · **Quy tắc:** BR-16

Hàng brand gửi tới nhưng không có trong deal list.

**Tiêu chí chấp nhận:**
- **Sản phẩm phải có sẵn trong hệ thống** (chốt 16/12): người nhập chọn từ danh sách, không gõ tên mới. Chưa có thì Quản kho hoặc Admin tạo sản phẩm trước rồi mới nhập.
- Nhập tay: số lượng, hạn sử dụng, có cần trả brand không, ghi chú.
- Không yêu cầu tem RFID.
- Áp dụng cả cho **hàng trả brand và hàng event**: nhập tay, không dán tem (BR-16).

## 2.6. Xuất hàng đi live

### FR-22 · Tạo yêu cầu xuất hàng đi live (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S07 · **Quy tắc:** BR-20

**Tiêu chí chấp nhận:**
- Yêu cầu gồm: phiên live (hoặc loại Live Mega / Live Daily và ngày), studio dự kiến, danh sách sản phẩm và số lượng.
- Chỉ chọn được sản phẩm của kho mình.
- Yêu cầu mới có trạng thái **Chờ duyệt** và được gửi tới PIC chính của kho.

### FR-23 · PIC chính duyệt hoặc từ chối yêu cầu xuất (Must)
**Người dùng:** PIC chính · **Màn hình:** SCR-S07 · **Quy tắc:** BR-20

**Tiêu chí chấp nhận:**
- PIC chính thấy danh sách yêu cầu chờ duyệt của kho mình, kèm số lượng còn trong kho của từng sản phẩm.
- PIC chính chọn **Duyệt**, **Từ chối** (bắt buộc ghi lý do) hoặc **Yêu cầu sửa**.
- Người tạo yêu cầu không tự duyệt được yêu cầu của mình (trừ khi chính họ là PIC chính).
- Mọi quyết định được ghi lịch sử: ai, lúc nào, lý do.

### FR-24 · Soạn hàng, quét xuất, chọn mục đích và studio (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S08 · **Quy tắc:** BR-13, BR-20

**Tiêu chí chấp nhận:**
- Chỉ xuất được theo yêu cầu đã duyệt.
- Quét tem từng món; hệ thống so với yêu cầu và báo: món không thuộc yêu cầu, món đã quét rồi, món không ở trong kho, món hết hạn.
- Chọn mục đích (Live Mega / Live Daily) và studio (ST2 / ST3 / ST5).
- Quét thẻ của sản phẩm lớn thì hiện **danh sách món con**; người xuất chọn món con và số lượng mang đi. Món con đang ở phiếu khác thì không chọn được.
- Khi xác nhận, vị trí của món hàng chuyển thành studio; hệ thống ghi mục đích, giờ, người xuất.
- Hiện rõ số yêu cầu / số đã quét; nếu quét thiếu thì ghi nhận số thực xuất.

### FR-25 · Nhận lại hàng sau live (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S08

**Tiêu chí chấp nhận:**
- Quét tem các món mang về; ghi tình trạng **Chưa dùng** hoặc **Đã dùng** (Đã dùng bắt buộc ghi chú). Với thẻ chung, ghi tình trạng **từng món con** (ví dụ thỏi cam còn nguyên, thỏi đỏ đã dùng) rồi mới nhập kho.
- Khi nhận về, số lượng tồn được cộng lại ngay và hệ thống báo nếu số lượng mang về khác số lượng đã xuất (BR-30).
- Chọn vị trí nhận lại: kho của shop, hoặc để lại tại studio.
- Món hàng chuyển về trạng thái **Trong kho** (hoặc giữ ở studio), sẵn sàng để xuất tiếp, cho mượn hoặc trả brand.

### FR-26 · Chuyển hàng giữa các studio (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S08 · **Quy tắc:** BR-22

**Tiêu chí chấp nhận:**
- Chuyển một hoặc nhiều món từ studio này sang studio khác mà không cần về kho.
- **Mỗi lần chuyển được ghi thành một dòng lịch sử riêng** (studio cũ → studio mới, giờ, người); không ghi đè lần trước.

## 2.7. Event / Minigame

### FR-27 · Xuất hàng cho Event / Minigame (Must)
**Người dùng:** PIC phụ (soạn, gửi), PIC chính (duyệt) · **Màn hình:** SCR-S07, SCR-S10 · **Quy tắc:** BR-20, BR-23

**Tiêu chí chấp nhận:**
- **Quà minigame không nhập kho BK** (BR-31), nên không đi qua yêu cầu xuất này. Yêu cầu xuất ở đây chỉ dành cho hàng event đã được nhập kho.
- Tạo yêu cầu xuất với mục đích Event; PIC chính duyệt.
- Quét tem khi xuất; **bắt buộc mã vận đơn** khi gửi đi.
- Sau khi gửi, món hàng rời kho (trạng thái "Đã xuất event"), tồn kho tự giảm.

## 2.8. Cho mượn

### FR-28 · Link mượn riêng (Must)
**Người dùng:** Super Admin, Quản kho, PIC · **Màn hình:** SCR-S11 · **Quy tắc:** NFR-04

**Tiêu chí chấp nhận:**
- Mỗi người mượn có một link riêng và mã QR; người dùng nội bộ sao chép hoặc cho quét mã.
- Link có hạn dùng; có nút thu hồi mọi link của một người.
- Mở link không cần tài khoản; trang chào đúng tên người mượn.

### FR-29 · Người mượn gửi yêu cầu (Must)
**Người dùng:** KOL / KOC · **Màn hình:** SCR-K01 · **Quy tắc:** BR-18, BR-24

**Tiêu chí chấp nhận:**
- Trang liệt kê các sản phẩm đang **có thể cho mượn** (còn ít nhất một món trong kho); có tìm kiếm.
- Khi không có sản phẩm nào, trang ghi rõ lý do (ví dụ "Hiện chưa có hàng sẵn sàng cho mượn") thay vì để trống.
- Người mượn chọn sản phẩm, số lượng, mục đích, ngày trả (mặc định theo cấu hình).
- Khi vượt tồn kho hoặc vượt giới hạn số món / số ngày, hệ thống báo và không cho gửi.
- Yêu cầu tự gửi tới kho của shop chứa sản phẩm (BR-24).
- Tab "Phiếu của tôi" hiện các yêu cầu và trạng thái; huỷ được yêu cầu chưa bàn giao.

### FR-30 · Duyệt yêu cầu mượn (Must)
**Người dùng:** mọi người dùng nội bộ (theo phạm vi kho) · **Màn hình:** SCR-S09 · **Quy tắc:** BR-24

**Tiêu chí chấp nhận:**
- **Ai cũng có quyền duyệt phiếu mượn** (chốt ngày 04/12). Mọi tài khoản (Super Admin, Quản kho, PIC chính, PIC phụ) đều duyệt được. Người dùng chỉ thấy và duyệt yêu cầu mượn sản phẩm thuộc kho mình; Super Admin và Quản kho thấy cả 3 kho.
- Duyệt hoặc từ chối (bắt buộc lý do); người mượn thấy kết quả trên link.

### FR-31 · Bàn giao hàng cho mượn (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S09

**Tiêu chí chấp nhận:**
- Quét tem các món bàn giao; người mượn ký nhận trên link.
- Chụp hoặc tải ảnh và biên bản lúc bàn giao.
- Nếu gửi qua vận chuyển thì tạo phiếu gửi, bắt buộc mã vận đơn.
- Món hàng chuyển trạng thái **Đang cho mượn**, ghi hạn trả.

### FR-32 · Nhắc hạn trả và cảnh báo quá hạn (Must)
**Người dùng:** Hệ thống · **Quy tắc:** BR-19

**Tiêu chí chấp nhận:**
- Trước hạn trả (số ngày cấu hình), hệ thống nhắc người mượn qua số điện thoại / Zalo.
- Quá hạn, khoản mượn chuyển **Quá hạn**; PIC chính, PIC phụ của kho và Quản kho nhận thông báo.

### FR-33 · Nhận hàng trả từ người mượn (Must)
**Người dùng:** PIC phụ, PIC chính, Quản kho · **Màn hình:** SCR-S09

**Tiêu chí chấp nhận:**
- Quét tem món trả; ghi tình trạng (Chưa dùng / Đã dùng / Hư hỏng / Mất), ảnh và biên bản lúc trả.
- Món hàng về lại **Trong kho**; khoản mượn chuyển **Đã trả**.
- Trường hợp trả hỏng hoặc mất được ghi vào hồ sơ người mượn.

## 2.9. Gửi hàng và trả brand

### FR-34 · Phiếu vận chuyển (Must)
**Người dùng:** PIC phụ, Quản kho · **Màn hình:** SCR-S10, SCR-S14 · **Quy tắc:** BR-23, BR-25

**Tiêu chí chấp nhận:**
- Phiếu gồm: lý do (Trả brand, Event / Minigame, Gửi người mượn, Thanh lý, Tặng / tiêu hao), người nhận, số điện thoại, địa chỉ, đơn vị vận chuyển, mã vận đơn, phí, ghi chú, danh sách món hàng.
- Lý do "Trả brand" tự điền người nhận là brand của sản phẩm.
- Phiếu mới luôn bắt đầu ở **Chờ duyệt**; người tạo không tự chọn được trạng thái sau.
- Từ trạng thái **Đã gửi** trở đi bắt buộc mã vận đơn.
- Các trạng thái: Chờ duyệt, Đã duyệt, Đã đóng gói, Đã gửi, Đang giao, Đã giao, Thất bại, Hoàn về, Đã huỷ.
- Khi phiếu Đã giao, các món hàng rời kho với lý do tương ứng.
- **Bắt buộc ít nhất 1 ảnh "Hình ảnh gửi shipper"** chụp lúc bàn giao: không chụp khi tạo phiếu; khi shipper tới lấy hàng, người gửi chụp ảnh / quay video lúc đưa hàng ngay trong mục Ảnh & video bàn giao shipper của phiếu (ghi tên, SĐT hoặc biển số shipper nếu muốn), rồi xác nhận thì phiếu mới sang "Đã gửi"; có thể thêm video. Tối đa 20 tệp, ảnh đến 5 MB, video đến 100 MB; tệp được giữ lại sau khi hàng đã đi.
- Thêm món hàng bằng cách quét thẻ, hoặc chọn theo sản phẩm với hàng không có thẻ. Món đang nằm trong phiếu khác chưa kết thúc thì không thêm được.
- Nghiên cứu **tích hợp đơn vị vận chuyển** để liên kết mã vận đơn và tự cập nhật trạng thái giao hàng. Hệ thống thử nghiệm BK HUB đang theo dõi GHN qua API và Viettel Post qua webhook; các hãng khác (GHTK, J&T, Grab Express, Ahamove, Lalamove, tài xế riêng) cập nhật bằng tay. Grab Express và Lalamove cần tọa độ điểm giao để đặt xe.
- Danh sách trạng thái và bước duyệt đang khác giữa tài liệu và hệ thống thử nghiệm, xem ISS-18.

## 2.10. Cận date và lưu kho quá hạn

### FR-35 · Kiểm tra mỗi ngày (Must)
**Người dùng:** Hệ thống · **Quy tắc:** BR-17

**Tiêu chí chấp nhận:**
- Mỗi ngày hệ thống tìm các món hàng: hạn sử dụng còn ≤ ngưỡng cận date; hoặc đã nằm trong kho lâu theo 3 mốc (BR-17): **từ 3 tháng** cần xử lý (màu cam), **từ 9 tháng** cần thanh lý (màu đỏ), **từ 1 năm** tiếp tục cảnh báo cần thanh lý với món chưa được xử lý. Tách riêng hàng cần trả brand và không cần trả brand.
- Kết quả được dùng cho thông báo, popup và danh sách cần xử lý.

### FR-36 · Thông báo và popup theo phạm vi kho (Must)
**Người dùng:** Hệ thống · **Màn hình:** chuông thông báo, popup sau đăng nhập · **Quy tắc:** BR-01

**Tiêu chí chấp nhận:**
- Thông báo được gửi đến **tất cả tài khoản liên quan theo từng nhánh**: PIC chính và PIC phụ chỉ nhận cảnh báo của kho mình; Quản kho nhận của cả 3 kho.
- Khi bật popup, Quản kho và PIC chính thấy danh sách hàng cần xử lý ngay sau khi đăng nhập.
- Bấm vào thông báo mở đúng danh sách đã lọc.

### FR-37 · Xử lý hàng cảnh báo (Must)
**Người dùng:** PIC chính (quyết định), PIC phụ / Quản kho (thực hiện) · **Quy tắc:** BR-12, BR-25

**Tiêu chí chấp nhận:**
- Với mỗi món cảnh báo, chọn **Trả brand** (PIC chính quyết định) hoặc **Thanh lý** (PIC chính hoặc PIC phụ).
- Món "cần trả brand" phải ghi nhận đã liên hệ brand trước khi chọn thanh lý.
- Trả brand đi theo phiếu gửi hàng (FR-34); thanh lý ghi lý do "Thanh lý".
- Có danh sách hàng trả về brand để theo dõi.
- **Tiêu hủy và thanh lý:** PIC chính và PIC phụ đều tự làm được với món thuộc kho mình, không cần duyệt; lịch sử ghi rõ người làm. Tiêu hủy có ô ghi lý do nhưng không bắt buộc (chốt lại 21/12/2026).

## 2.11. Tra cứu, lịch sử, nhật ký

### FR-38 · Tra cứu hàng (Must)
**Người dùng:** mọi người dùng nội bộ (theo phạm vi kho) · **Màn hình:** SCR-A09, SCR-S04

**Tiêu chí chấp nhận:**
- Một ô tìm kiếm duy nhất: dán một hoặc nhiều mã EPC, hoặc gõ tên sản phẩm, Shop ID, Item ID, thương hiệu.
- Lọc theo kho, trạng thái, hạn sử dụng, "lâu chưa quét" (số ngày).
- Cách tìm kiếm thống nhất ở mọi trang (cùng lọc khi gõ hoặc cùng nhấn Enter, có ghi chú).
- Ở trang ADMIN, tra cứu chỉ để xem, không có nút thao tác lên món hàng.

### FR-39 · Lịch sử của từng món hàng (Must)
**Người dùng:** mọi người dùng nội bộ · **Quy tắc:** BR-22

**Tiêu chí chấp nhận:**
- Trang chi tiết món hàng có dòng thời gian: nhận hàng, gán thẻ, xuất live, chuyển studio, nhận lại, cho mượn, trả, gửi đi, thanh lý.
- Mỗi dòng có thời gian, người, vị trí trước và sau, phiếu hoặc yêu cầu liên quan.
- Lịch sử chỉ thêm, không sửa, không xoá.

### FR-40 · Nhật ký chỉnh sửa (Must)
**Người dùng:** Super Admin, Quản kho · **Màn hình:** SCR-A10 · **Quy tắc:** BR-21

**Tiêu chí chấp nhận:**
- Mỗi dòng có: thời gian, người sửa, đối tượng (shop, sản phẩm, món hàng, tài khoản, cấu hình, file nhập), trường bị sửa, giá trị cũ → mới.
- Hiển thị bằng chữ dễ hiểu, không hiện đường dẫn kỹ thuật (API).
- Lọc theo người, loại đối tượng (chọn từ danh sách), khoảng ngày; xuất Excel.

## 2.12. Tổng quan, báo cáo, kiểm kê

### FR-41 · Trang tổng quan (Should)
**Người dùng:** mọi người dùng nội bộ (theo phạm vi kho) · **Màn hình:** SCR-A01, SCR-S01

**Tiêu chí chấp nhận:**
- Lọc theo kho (Quản kho, Super Admin).
- Khung đầu tiên là **Hàng đang quản lý**: tổng số **món** (không đếm theo thẻ), chia thành Thẻ riêng, Thẻ chung, Không thẻ. Ví dụ 80 món thẻ riêng + 40 món trong 4 nhóm + 8 món không thẻ = 128 món. Bấm một dòng thì mở trang Đơn vị đã lọc sẵn đúng kiểu đó (chốt 29/12/2026).
- Mọi con số về hàng đều đếm theo món, kể cả món trong nhóm: Đang mượn, Tồn kho, Mục đích sử dụng, Hàng theo trạng thái (theo BR-33).
- Hiện: số món trong kho, ở studio, đang cho mượn; hàng cận date; hàng lưu quá hạn; khoản mượn quá hạn; yêu cầu chờ duyệt; shop chưa có PIC chính; sản phẩm thiếu thông tin; lần nhập file gần nhất.
- Khối *Sản phẩm theo shop* chỉ liệt kê shop **đã có hàng nhập kho** (ít nhất một món đã gắn thẻ hoặc nhập không thẻ), không liệt kê shop mới chỉ có trong file import (chốt 29/12/2026).
- Trang ADMIN có nút vào nhanh "Nhập file phiên live".
- Có các tab theo dõi **Tồn kho**, **Vận chuyển**, **Đang ở Studio** (chốt ngày 04/12). Tab Tồn kho dẫn sang trang Tồn kho (FR-44).

### FR-42 · Báo cáo và xuất Excel (Should)
**Người dùng:** Super Admin, Quản kho, PIC chính · **Màn hình:** xem tài liệu 07

**Tiêu chí chấp nhận:** xem danh sách báo cáo RPT-01 đến RPT-06 trong [tài liệu 07](07-bao-cao-thong-bao.md). Mỗi báo cáo xuất được ra Excel.

### FR-43 · Kiểm kê (Could)
**Người dùng:** PIC chính, PIC phụ, Quản kho · **Màn hình:** SCR-S12

**Tiêu chí chấp nhận:**
- Mở đợt kiểm kê cho một kho; quét toàn bộ hàng; hệ thống liệt kê món thiếu, món thừa, tem lạ.
- Xử lý chênh lệch bằng phiếu điều chỉnh, có lịch sử.
- Món không quét thấy chỉ được đánh dấu "cần kiểm tra", chưa tự động chuyển "Thất lạc".

### FR-44 · Trang Tồn kho (Should)
**Người dùng:** Quản kho, PIC chính, PIC phụ (theo phạm vi kho) · **Màn hình:** SCR-S13 · **Quy tắc:** BR-30

**Tiêu chí chấp nhận:**
- Số lượng tồn **luôn cập nhật**: xuất thì trừ, nhận về kho thì cộng. Khi hàng về, người dùng biết ngay số lượng có thay đổi so với lúc xuất hay không.
- Lọc theo kho (Quản kho xem từng kho hoặc tất cả) và theo kỳ: Ngày, Tuần, Tháng, Quý, Năm.
- Thẻ số liệu: đang trong kho, đã xuất chưa về (ở studio, đang mượn), thất lạc, tổng đang theo dõi.
- Biểu đồ biến động: cột nhập mới, nhập lại kho, xuất kho, tiêu huỷ theo từng kỳ, kèm đường tồn kho; số trên đỉnh cột không được đè nhau, không đủ chỗ thì cuộn ngang.
- Bảng đối soát của kỳ: tồn đầu kỳ + nhập mới + nhập lại − xuất − tiêu huỷ = tồn cuối kỳ.
- Nhật ký ra / vào kho: tìm theo sản phẩm, mã RFID, nơi đến, người thực hiện; lọc theo nghiệp vụ (có cả **Thất lạc**); xuất Excel.

### FR-45 · Báo cáo theo tháng và theo quý (Should)
**Người dùng:** Super Admin, Quản kho, PIC chính · **Báo cáo:** RPT-07

**Tiêu chí chấp nhận:**
- Chọn tháng hoặc quý, chọn kho; hiện **tổng số lượng sản phẩm nhập, xuất, hoàn trả và tồn kho** của kỳ.
- Xuất được ra Excel.
