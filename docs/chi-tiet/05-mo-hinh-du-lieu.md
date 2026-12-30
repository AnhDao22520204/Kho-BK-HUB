# 5. Mô hình dữ liệu

[← Về mục lục](../../README.md)

## 5.1. Sơ đồ quan hệ chính

Sơ đồ dưới đây chỉ thể hiện các bảng chính và quan hệ giữa chúng. ERD đầy đủ 37 bảng nằm trong [diagrams/ERD_Kho_BK.drawio](../../diagrams/ERD_Kho_BK.drawio) (mở bằng diagrams.net); từ điển dữ liệu dạng Word nằm trong [diagrams/Tu_dien_du_lieu_ERD_Kho_BK.docx](../../diagrams/Tu_dien_du_lieu_ERD_Kho_BK.docx).

```mermaid
erDiagram
  TEAMS ||--o{ SHOPS : "phụ trách"
  TEAMS ||--o{ USER_TEAMS : "có người"
  USERS ||--o{ USER_TEAMS : "thuộc kho"
  SHOPS ||--o{ SHOP_STAFF : "có PIC phụ"
  USERS ||--o{ SHOP_STAFF : "phụ trách shop"
  SHOPS ||--o{ PRODUCTS : "bán"
  BRANDS ||--o{ PRODUCTS : "của"
  PRODUCTS ||--o{ INVENTORY_ITEMS : "có món hàng"
  RFID_TAGS ||--o| INVENTORY_ITEMS : "thẻ riêng"
  LOCATIONS ||--o{ INVENTORY_ITEMS : "đang ở"
  RFID_TAGS ||--o| TAG_GROUPS : "thẻ chung"
  PRODUCTS ||--o{ TAG_GROUPS : "một nhóm một sản phẩm"
  PRODUCTS ||--o{ PRODUCT_VARIANTS : "có sản phẩm con"
  TAG_GROUPS ||--o{ GROUP_LOTS : "gồm dòng hàng"
  PRODUCT_VARIANTS ||--o{ GROUP_LOTS : "phân loại"
  GROUP_LOTS ||--o{ GROUP_STOCK : "số món đang ở đâu"
  GROUP_LOTS ||--o{ STOCK_DOCUMENT_ITEMS : "nằm trong phiếu"
  GROUP_LOTS ||--o{ ITEM_EVENTS : "lịch sử"
  TEAMS ||--o{ DEVICES : "có máy quét"
  INVENTORY_ITEMS ||--o{ ITEM_EVENTS : "lịch sử"
  STOCK_DOCUMENTS ||--o{ STOCK_DOCUMENT_LINES : "gồm"
  STOCK_DOCUMENT_LINES ||--o{ STOCK_DOCUMENT_ITEMS : "quét"
  INVENTORY_ITEMS ||--o{ STOCK_DOCUMENT_ITEMS : "nằm trong phiếu"
  LOAN_REQUESTS ||--o| STOCK_DOCUMENTS : "sinh phiếu mượn"
  LIVE_SESSIONS ||--o{ STOCK_DOCUMENTS : "xuất cho phiên"
  IMPORT_BATCHES ||--o{ IMPORT_ROWS : "gồm dòng"
  USERS ||--o{ AUDIT_LOGS : "đã sửa"
```

## 5.2. Các nhóm dữ liệu

| Nhóm | Bảng | Mục đích |
|---|---|---|
| Phân quyền | users, roles, permissions, role_permissions, teams (kho), user_teams | Ai được vào, vai trò gì, thuộc kho nào |
| Cấu hình | locations, categories, units, purposes, devices, system_settings | Vị trí, danh mục, máy quét, ngưỡng cảnh báo |
| Shop và sản phẩm | shops, shop_staff, brands, products, product_images, import_batches, import_rows | Dữ liệu nhập từ file và sửa tay |
| Tồn kho / RFID | rfid_tags, inventory_items, item_photos, product_variants, tag_groups, group_lots, group_stock, storage_stock | Thẻ riêng: từng món có tem. Thẻ chung: một nhóm một tem, đếm theo số lượng. Hàng lưu trữ: không tem |
| Phiếu / mượn | loan_requests, live_sessions, stock_documents, stock_document_lines, stock_document_items | Xuất, nhận lại, cho mượn, gửi đi |
| Thông báo / lịch sử | notifications, item_events, audit_logs, stocktakes, stocktake_scans | Cảnh báo, hành trình món hàng, nhật ký, kiểm kê |

**Lưu ý khi đọc ERD:**

- Bảng `teams` là **kho** (LUCKY, MIN, MIT).
- Vai trò KOL trong bảng `roles` được giữ để tương thích; theo thiết kế hiện tại, người mượn dùng **link riêng** và được lưu trong danh sách người mượn, không đăng nhập (xem ISS-11).
- Từ điển dưới đây khớp với file ERD. Sửa bảng thì sửa cả 4 nơi: chương này, ERD_Kho_BK.drawio, trang ERD trong User_flow_Kho_BK.drawio và từ điển Word.
- Bốn bảng `product_variants`, `tag_groups`, `group_lots`, `group_stock` thêm ngày 23/12/2026 cho **thẻ chung** (BR-29, BR-33). Quy tắc nghiệp vụ đã chốt; cách chia bảng là **đề xuất**, đội dev xem lại trước khi làm.

**Ví dụ thẻ chung:** một hộp son dán 1 thẻ, bên trong có 5 cây Đỏ cam. Đang mang 1 cây ra ST2 và 1 cây ra ST3.

| Bảng | Lưu gì | Số dòng |
|---|---|---|
| rfid_tags | Mã thẻ dán ngoài hộp | 1 |
| tag_groups | Hộp son, thuộc sản phẩm nào, để ở đâu | 1 |
| product_variants | Đỏ cam, mã SP-0301-01 | 1 |
| group_lots | 5 cây Đỏ cam, cùng hạn sử dụng, còn nguyên | 1 |
| group_stock | 3 cây trong kho; 1 cây ở ST2; 1 cây ở ST3 | 3 |

Nếu cây ở ST3 mang về đã dùng thử, hệ thống tách nó thành một dòng `group_lots` mới, giữ ngày nhận gốc.

## 5.3. Từ điển dữ liệu

### Nhóm 1. Phân quyền


#### `users` · Người dùng

Mỗi tài khoản đăng nhập: Super Admin, Quản kho, các PIC chính, các PIC phụ.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã người dùng, hệ thống tự sinh. |
| full_name | varchar(120) |  | Có | Họ tên hiển thị. |
| email | varchar(150) | UQ | Có | Email đăng nhập, không trùng. |
| password_hash | varchar(255) |  | Có | Mật khẩu đã mã hoá. |
| status | varchar(20) |  | Có | active (đang dùng) / locked (đã khoá). |
| created_at | timestamp |  | Có | Thời điểm tạo tài khoản. |

#### `roles` · Vai trò

Danh sách vai trò, từ cao xuống thấp: SUPER_ADMIN, WAREHOUSE_MANAGER (Quản kho), LEADER (PIC chính), PIC (PIC phụ), KOL (chỉ tạo yêu cầu mượn). Chỉ vai trò ngang quyền hoặc cao hơn được sửa dữ liệu.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã vai trò. |
| code | varchar(40) | UQ | Có | Mã dùng trong code: SUPER_ADMIN, WAREHOUSE_MANAGER, LEADER, PIC, KOL. |
| level | smallint |  | Có | Cấp quyền, số lớn hơn là cao hơn. Dùng để kiểm tra "chỉ ngang quyền hoặc cao hơn được sửa". |
| name | varchar(80) |  | Có | Tên hiển thị: Super Admin, Quản kho, PIC chính, PIC phụ, KOL. |

#### `permissions` · Quyền

Từng thao tác có thể cấp quyền, ví dụ shop.import, item.assign, loan.approve, liquidation.manage.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã quyền. |
| code | varchar(60) | UQ | Có | Mã quyền. |
| description | varchar(255) |  | Không | Mô tả bằng tiếng Việt. |

#### `role_permissions` · Quyền của vai trò

Vai trò nào có những quyền nào. Ví dụ chỉ Super Admin có shop.import; chỉ PIC chính có stock_out.approve (duyệt xuất kho); KOL chỉ có loan.request.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| role_id | bigint | PK, FK | Có | Tham chiếu roles.id. |
| permission_id | bigint | PK, FK | Có | Tham chiếu permissions.id. |

#### `teams` · Kho

Kho (nhánh): ban đầu LUCKY, MIN (Lầu 6), MIT (G). Super Admin tạo được kho mới trên trang ADMIN (Toà – Tầng – Tên kho – PIC chính, PIC phụ). Mỗi kho có 1 PIC chính và các PIC phụ (không giới hạn số lượng). Người dùng chỉ thấy dữ liệu của kho mình (trừ Super Admin, Quản kho).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã kho. |
| code | varchar(20) | UQ | Có | LUCKY, MIN, MIT. |
| name | varchar(80) |  | Có | Tên hiển thị. |
| location_id | bigint | FK | Có | Lầu đặt kho, tham chiếu locations.id (L6 hoặc G). |
| leader_user_id | bigint | FK | Không | PIC chính của kho, tham chiếu users.id. |

#### `user_teams` · Người dùng thuộc kho

Mỗi người thuộc kho nào, vai trò gì ở kho đó. Leader và PIC phụ chỉ có 1 dòng (1 kho); Super Admin và Quản kho áp dụng cho cả 3 kho.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| user_id | bigint | PK, FK | Có | Tham chiếu users.id. |
| team_id | bigint | PK, FK | Có | Tham chiếu teams.id. |
| role_id | bigint | FK | Có | Vai trò tại kho này, tham chiếu roles.id. |

### Nhóm 2. Cấu hình


#### `locations` · Vị trí

Chỉ chia theo lầu: Tầng trệt (hàng về), Lầu 6 (kho LUCKY, MIN), G (kho MIT), 3 phòng live ST2, ST3, ST5 (lầu 2, 3, 5), chọn ngay lúc quét xuất live. Hàng trả về sau live để chung kệ ở lầu kho, không cần vị trí chi tiết. Super Admin thêm được vị trí mới khi tạo kho mới.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã vị trí. |
| code | varchar(20) | UQ | Có | TRET, L6, G, ST2, ST3, ST5. |
| building | varchar(40) |  | Không | Toà (khi tạo kho mới). |
| floor | varchar(20) |  | Không | Tầng, ví dụ 6, G, 2. |
| name | varchar(120) |  | Có | Tên hiển thị, ví dụ "Lầu 6", "Studio 2". |
| type | varchar(20) |  | Có | receiving (tầng trệt) / warehouse (lầu kho) / studio. |

#### `categories` · Ngành và danh mục

Ngành → Danh mục cấp 1 → cấp 2. Ngành của shop lấy từ danh sách shop; danh mục của sản phẩm lấy từ deal list.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã danh mục. |
| parent_id | bigint | FK | Không | Danh mục cha, tham chiếu categories.id. |
| name | varchar(120) |  | Có | Tên, ví dụ HB, Sắc Đẹp, Trang điểm. |
| level | smallint |  | Có | 1 = Ngành, 2 = Danh mục cấp 1, 3 = Danh mục cấp 2. |

#### `units` · Đơn vị

Đơn vị tính: Chai, Lọ, Tuýp, Hũ, Thỏi, Hộp, Gói, Bộ, Cái, Đôi.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã đơn vị. |
| name | varchar(40) | UQ | Có | Tên đơn vị. |

#### `purposes` · Loại hàng / mục đích

Mục đích xuất / sử dụng: Live Mega, Live Daily, Event / Minigame (team Event), KOL mượn.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã mục đích. |
| code | varchar(30) | UQ | Có | LIVE_MEGA, LIVE_DAILY, EVENT_MINIGAME, KOL_LOAN. |
| name | varchar(60) |  | Có | Tên hiển thị. |

#### `devices` · Máy quét RFID

Mỗi kho có 1 máy quét cầm tay. Máy dùng token riêng để gửi EPC lên hệ thống, nhờ đó biết thẻ được quét ở kho nào.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã máy. |
| code | varchar(20) | UQ | Có | Ví dụ HH-LUCKY. |
| team_id | bigint | FK | Có | Kho sở hữu máy, tham chiếu teams.id. |
| api_token | varchar(255) |  | Có | Token đã mã hoá. |
| status | varchar(20) |  | Có | active / disabled. |

#### `system_settings` · Cấu hình hệ thống

Các thông số Super Admin cấu hình trên trang ADMIN: ngưỡng cảnh báo và giới hạn mượn. Dạng khoá – giá trị để thêm thông số mới không phải sửa bảng.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| key | varchar(60) | PK | Có | near_expiry_days (vd 90), storage_months_return_brand (vd 3), storage_months_no_return (vd 3), loan_max_qty, loan_max_days. |
| value | varchar(255) |  | Có | Giá trị cấu hình. |
| updated_by | bigint | FK | Có | Super Admin sửa gần nhất, tham chiếu users.id. |
| updated_at | timestamp |  | Có | Thời điểm sửa. |

### Nhóm 3. Shop và sản phẩm


#### `shops` · Shop

Danh sách shop do Super Admin tải CSV lên hoặc tạo thủ công trên trang ADMIN (PIC chính, PIC phụ chỉ xem). Mỗi shop thuộc một kho (PIC của kho đó phụ trách) và có ngành hàng. Tải lại file thì kho / PIC thay đổi được cập nhật tự động.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| shop_id | varchar(20) | PK | Có | Shop ID trên Shopee, ví dụ 462006215. |
| shop_name | varchar(150) |  | Có | Tên shop. |
| team_id | bigint | FK | Có | Kho phụ trách, tham chiếu teams.id. |
| industry_id | bigint | FK | Không | Ngành hàng, tham chiếu categories.id (cấp 1). |
| status | varchar(20) |  | Có | active / inactive. |
| import_batch_id | bigint | FK | Không | Đợt tải danh sách shop, tham chiếu import_batches.id. |
| created_at | timestamp |  | Có | Thời điểm tạo. |

#### `shop_staff` · PIC phụ của shop

> **Không còn dùng (chốt 16/12/2026):** PIC phụ quản lý chung mọi shop của PIC chính, nên không cần lưu ai phụ trách shop nào. PIC phụ thấy shop nào là suy ra từ PIC chính của mình. Bảng còn trong sơ đồ ERD chỉ để tham khảo, không cần làm.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| shop_id | varchar(20) | PK, FK | Có | Tham chiếu shops.shop_id. |
| user_id | bigint | PK, FK | Có | PIC phụ, tham chiếu users.id. |

#### `brands` · Thương hiệu

Tên Brand (CLIO, Dove…) để hiển thị và tìm kiếm. Không dùng để phân quyền; quyền đi theo shop.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã Brand. |
| name | varchar(120) | UQ | Có | Tên Brand, viết hoa chuẩn. |

#### `products` · Mẫu sản phẩm

Mỗi loại sản phẩm (chưa phải từng món), gắn với một shop. Nguồn: deal list Super Admin upload CSV, hoặc Super Admin tạo thủ công. Super Admin đánh dấu sản phẩm nào cần trả lại Brand.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã nội bộ. |
| bk_code | varchar(30) | UQ | Có | Mã BK tự sinh. |
| shop_id | varchar(20) | FK | Có | Shop, tham chiếu shops.shop_id. Quyết định kho và PIC phụ trách. |
| item_id | varchar(20) |  | Không | Item ID trên Shopee. Ghép với canonical_uid để xét trùng khi import; được phép trùng nếu khác mã canonical. |
| model_id | varchar(20) |  | Không | Model ID (biến thể). Cần chốt: 1 mẫu = 1 Item hay 1 Model. |
| canonical_uid | varchar(64) | UQ (item_id, canonical_uid) | Không | Mã gốc canonical. Một mã có thể có nhiều Item ID, nên không đặt duy nhất cho riêng cột này; trùng cả hai cột mới là trùng (chốt lại 28/12/2026). Được để trống, cả khi nhập bằng file lẫn tạo tay (chốt lại 21/12/2026). |
| name | varchar(500) |  | Có | Tên sản phẩm. |
| brand_id | bigint | FK | Không | Brand, tham chiếu brands.id. |
| category_id | bigint | FK | Không | Danh mục cấp 2, tham chiếu categories.id. |
| unit_id | bigint | FK | Không | Đơn vị, tham chiếu units.id. |
| product_url | text |  | Không | Link sản phẩm. |
| image_url | text |  | Không | Ảnh đại diện. |
| list_price | numeric(12,0) |  | Không | Giá gốc. Tự map từ deal list hoặc nhập tay. |
| deal_price | numeric(12,0) |  | Không | Giá deal. Tự map từ deal list hoặc nhập tay. |
| source | varchar(20) |  | Có | deal_list (import CSV) / manual (Super Admin tạo tay). |
| must_return_brand | boolean |  | Có | Cần trả lại Brand hay không. Quyết định nhánh xử lý khi cận date / lưu quá hạn. |
| import_batch_id | bigint | FK | Không | File gần nhất đã tạo / ghi đè sản phẩm này, tham chiếu import_batches.id. |
| created_by | bigint | FK | Có | Người tạo, tham chiếu users.id. |

#### `product_images` · Album ảnh sản phẩm

Nhiều ảnh cho mỗi mẫu sản phẩm; ảnh có sort nhỏ nhất là ảnh bìa.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã ảnh. |
| product_id | bigint | FK | Có | Tham chiếu products.id. |
| url | text |  | Có | Đường dẫn ảnh. |
| sort | smallint |  | Có | Thứ tự, 0 = ảnh bìa. |
| variant_id | bigint | FK | Không | Ảnh riêng của sản phẩm con, tham chiếu product_variants.id. Trống là ảnh chung của sản phẩm. |

#### `import_batches` · Đợt import

Mỗi file Super Admin tải lên (shop + PIC + deal list). Tải nhiều file, nhiều lần đều lưu lại file gốc, kể cả khi file mới ghi đè dữ liệu của file cũ. PIC không import.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã đợt. |
| kind | varchar(20) |  | Có | shops_dealist (shop + PIC + deal list) / shops (chỉ shop) / products (chỉ deal list). |
| file_name | varchar(255) |  | Có | Tên file. |
| file_url | text |  | Có | Đường dẫn file gốc đã lưu, để tải lại / đối chiếu sau này. |
| created_by | bigint | FK | Có | Người tải, tham chiếu users.id. |
| status | varchar(20) |  | Có | validating / confirmed / cancelled. |
| created_at | timestamp |  | Có | Thời điểm tải lên. |

#### `import_rows` · Dòng import

Từng dòng của mỗi file và kết quả xử lý: tạo mới, ghi đè (dữ liệu khác file trước), không đổi, hoặc lỗi.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| batch_id | bigint | FK | Có | Tham chiếu import_batches.id. |
| row_no | int |  | Có | Số dòng trong file. |
| raw_json | jsonb |  | Có | Dữ liệu gốc. |
| product_id | bigint | FK | Không | Sản phẩm được tạo / ghi đè, tham chiếu products.id. |
| action | varchar(20) |  | Có | created (tạo mới) / overwritten (ghi đè) / unchanged (không đổi) / error (lỗi). |
| errors | jsonb |  | Không | Lỗi: thiếu shop_id, thiếu item_id, trùng cả item_id lẫn canonical_uid, sai định dạng… |

### Nhóm 4. Tồn kho và RFID


#### `rfid_tags` · Thẻ RFID

Mỗi mã EPC đã được quét. Một thẻ gắn cho một món (thẻ riêng) hoặc cho một nhóm (thẻ chung). Danh sách "Thẻ vừa quét" là các thẻ chưa gán của kho mình.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| epc | varchar(32) | PK | Có | Mã EPC trên tem. |
| device_id | bigint | FK | Có | Máy quét, tham chiếu devices.id. Suy ra kho đã quét. |
| scanned_by | bigint | FK | Không | Người quét, tham chiếu users.id. |
| scanned_at | timestamp |  | Có | Thời điểm quét lần đầu. |
| status | varchar(20) |  | Có | unassigned (chưa gán) / assigned (đã gán) / removed (đã tháo tem). |

#### `inventory_items` · Món hàng thật

Mỗi món hàng dùng thẻ riêng, gắn một EPC (hàng dùng thẻ chung nằm ở tag_groups và group_lots): thuộc shop nào, đang ở đâu, tình trạng, ai giữ, nhận ngày nào (để tính mốc 3 tháng thanh lý).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã món hàng. |
| epc | varchar(32) | FK, UQ | Có | Tham chiếu rfid_tags.epc. |
| product_id | bigint | FK | Có | Mẫu sản phẩm, tham chiếu products.id. |
| team_id | bigint | FK | Có | Kho, lấy theo shop của sản phẩm, tham chiếu teams.id. |
| location_id | bigint | FK | Có | Vị trí hiện tại: L6 / G / ST2 / ST3 / ST5, tham chiếu locations.id. |
| purpose_id | bigint | FK | Không | Mục đích sử dụng hiện tại (Live Mega / Live Daily / Event / KOL mượn), tham chiếu purposes.id. |
| variant | varchar(200) |  | Không | Phân loại size / màu, PIC nhập lúc dán tem. |
| expiry_date | date |  | Không | Hạn sử dụng. Cảnh báo cận date theo near_expiry_days trong system_settings. |
| condition | varchar(20) |  | Có | unused (chưa dùng) / used (đã dùng) / damaged (hỏng). |
| received_at | date |  | Có | Ngày nhận vào kho. Quá mốc lưu kho (system_settings) thì cảnh báo. |
| disposition | varchar(20) |  | Không | Hướng xử lý khi cận date / quá hạn: liquidate (thanh lý) / return_brand (trả Brand). |
| received_tracking_no | varchar(40) |  | Không | Mã vận đơn nhận (không bắt buộc). |
| status | varchar(20) |  | Có | Trạng thái hiện tại (xem Phụ lục A). |
| holder_user_id | bigint | FK | Không | KOL đang mượn, tham chiếu users.id. |
| assigned_by | bigint | FK | Có | Người nhận hàng và gán thẻ (PIC phụ / PIC chính / Quản kho), tham chiếu users.id. |
| assigned_at | timestamp |  | Có | Thời điểm gán thẻ. |
| note | text |  | Không | Ghi chú tình trạng. |

#### `item_photos` · Ảnh thực tế của món hàng

Ảnh chụp lúc nhận và gán thẻ, làm bằng chứng tình trạng.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã ảnh. |
| item_id | bigint | FK | Có | Tham chiếu inventory_items.id. |
| url | text |  | Có | Đường dẫn ảnh. |

#### `product_variants` · Sản phẩm con (phân loại)

Mỗi phân loại (màu, size) của một sản phẩm dùng thẻ chung. Mã con do hệ thống tự sinh; cùng sản phẩm, cùng phân loại thì dùng chung một mã ở mọi nhóm.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã sản phẩm con. |
| product_id | bigint | FK | Có | Mẫu sản phẩm, tham chiếu products.id. |
| code | varchar(30) | UQ | Có | Mã con = mã sản phẩm + số thứ tự phân loại, ví dụ SP-0301-01. |
| name | varchar(200) |  | Có | Tên phân loại, ví dụ Đỏ cam, Size 38. Không trùng trong cùng một sản phẩm. |
| created_at | timestamp |  | Có | Thời điểm tạo. |

#### `tag_groups` · Nhóm dùng thẻ chung

Mỗi hộp, túi zip hoặc khay dán một thẻ chung. Nhóm chỉ chứa một sản phẩm. Hết hàng thì nhóm vẫn giữ thẻ để nhập bổ sung; còn món thì không được gỡ thẻ, tính cả món đang ở ngoài.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã nội bộ của nhóm. |
| epc | varchar(32) | FK, UQ | Có | Thẻ dán ngoài nhóm, tham chiếu rfid_tags.epc. Thẻ luôn ở lại nhóm, không đi theo món. |
| code | varchar(20) | UQ | Có | Mã nhóm hiện trên màn hình. |
| kind | varchar(10) |  | Có | box (hộp) / zip (túi zip) / tray (khay). |
| product_id | bigint | FK | Có | Sản phẩm duy nhất của nhóm, tham chiếu products.id. |
| team_id | bigint | FK | Có | Kho, tham chiếu teams.id. |
| location_id | bigint | FK | Có | Nơi để nhóm, tham chiếu locations.id. |
| status | varchar(20) |  | Có | active (đang dùng, kể cả khi hết hàng) / removed (đã gỡ thẻ). |
| created_by | bigint | FK | Có | Người gắn thẻ, tham chiếu users.id. |
| created_at | timestamp |  | Có | Thời điểm gắn thẻ. |

#### `group_lots` · Dòng hàng trong nhóm

Mỗi dòng là những món giống hệt nhau: cùng phân loại, hạn sử dụng, tình trạng, ngày mở và cùng đợt nhập. Khác một trong các điểm đó thì tách dòng. Khi xuất, lấy dòng hết hạn sớm nhất trước, tính cả hạn sau mở.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng hàng. |
| group_id | bigint | FK | Có | Tham chiếu tag_groups.id. |
| variant_id | bigint | FK | Có | Sản phẩm con, tham chiếu product_variants.id. Phải thuộc đúng sản phẩm của nhóm. |
| qty_received | int |  | Có | Số món lúc nhập (dòng tách: số món được tách sang). |
| expiry_date | date |  | Không | Hạn sử dụng (BR-15). |
| conditions | jsonb |  | Có | Tình trạng, chọn được nhiều: Còn nguyên, Đã mở seal, Đã dùng thử, Móp / xước vỏ hộp, Thiếu phụ kiện, Hư hỏng. |
| condition_note | text |  | Không | Ghi chú tình trạng; bắt buộc khi có Đã dùng thử. |
| opened_at | date |  | Không | Ngày mở bao bì / bóc seal. |
| pao_value | smallint |  | Không | Thời hạn sau mở (PAO), phần số. |
| pao_unit | varchar(10) |  | Không | day / month / year. Hạn sau mở = opened_at + PAO, hệ thống tự tính. |
| received_at | timestamp |  | Có | Ngày giờ nhận của đợt nhập. Dùng tính mốc lưu kho; hàng trả về giữ ngày gốc. |
| received_tracking_no | varchar(40) |  | Không | Mã vận đơn nhận (không bắt buộc). |
| split_from_id | bigint | FK | Không | Dòng gốc khi tách, tham chiếu group_lots.id. |
| created_by | bigint | FK | Có | Người nhập, tham chiếu users.id. |

#### `group_stock` · Số món đang ở đâu

Mỗi dòng hàng có bao nhiêu món đang ở trạng thái nào, tại đâu, theo phiếu nào. Tồn kho của nhóm = tổng qty có trạng thái Trong kho. Ví dụ: 5 cây son thì 3 cây trong kho, 1 cây ở ST2, 1 cây ở ST3 là 3 dòng.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| lot_id | bigint | FK | Có | Tham chiếu group_lots.id. |
| status | varchar(20) |  | Có | Dùng chung bộ trạng thái của inventory_items.status (Phụ lục A). |
| location_id | bigint | FK | Không | Đang ở đâu, tham chiếu locations.id. Trống khi hàng đã giao ra ngoài. |
| document_id | bigint | FK | Không | Phiếu đang giữ số món này, tham chiếu stock_documents.id. Trống khi trong kho. |
| qty | int |  | Có | Số món, không âm. Không trùng bộ (lot_id, status, location_id, document_id). |

#### `storage_stock` · Tồn kho lưu trữ

Hàng không có trong file deal list: không dán tem RFID, PIC hoặc Quản kho nhập tay, quản lý theo số lượng. Sản phẩm phải có sẵn trong hệ thống (BR-16).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| team_id | bigint | FK | Có | Kho, tham chiếu teams.id. |
| shop_id | varchar(20) | FK | Không | Shop (nếu biết), tham chiếu shops.shop_id. |
| product_name | varchar(500) |  | Có | Tên sản phẩm, lấy từ sản phẩm có sẵn đã chọn, không gõ tự do. |
| qty | int |  | Có | Số lượng. |
| expiry_date | date |  | Không | Hạn sử dụng. |
| must_return_brand | boolean |  | Có | Cần trả lại Brand hay không. |
| received_at | date |  | Có | Ngày nhận. |
| status | varchar(20) |  | Có | in_stock / liquidated / returned_brand. |
| note | text |  | Không | Ghi chú. |
| created_by | bigint | FK | Có | Người nhập, tham chiếu users.id. |

### Nhóm 5. Phiếu xuất – nhập và yêu cầu mượn


#### `live_sessions` · Phiên livestream

Phiên live (Live Mega: ngày đôi, đầu tháng, cuối tháng, ngày 15; Live Daily) và phòng live (ST2 / ST3 / ST5). Mỗi phiên có danh sách shop / sản phẩm riêng do Super Admin tải lên. Mỗi phiên có 3 người của 3 kho, kho nào xuất hàng của kho đó. Không bắt buộc: phiếu xuất live chỉ cần chọn phòng live.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã phiên. |
| name | varchar(150) |  | Có | Tên phiên. |
| live_type | varchar(10) |  | Có | mega / daily. |
| start_at | timestamp |  | Có | Thời điểm bắt đầu. |
| studio_location_id | bigint | FK | Có | Studio ST2 / ST3 / ST5, tham chiếu locations.id. |

#### `stock_documents` · Phiếu

Một lần hàng ra hoặc vào kho, của đúng một kho. Phiếu xuất phải được PIC chính duyệt rồi PIC phụ mới soạn và xuất. Lưu loại phiếu, mục đích, người, giờ, vị trí đi – đến, mã vận đơn chuyển (bắt buộc khi ship đi).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã nội bộ. |
| code | varchar(20) | UQ | Có | Mã phiếu, ví dụ PX-LUCKY-0001. |
| type | varchar(30) |  | Có | Loại phiếu (xem Phụ lục B). |
| status | varchar(20) |  | Có | Trạng thái (xem Phụ lục B). |
| team_id | bigint | FK | Có | Kho của phiếu, tham chiếu teams.id. |
| purpose_id | bigint | FK | Không | Mục đích, tham chiếu purposes.id. |
| from_location_id | bigint | FK | Không | Vị trí đi, tham chiếu locations.id. |
| to_location_id | bigint | FK | Không | Vị trí đến, tham chiếu locations.id. Phiếu xuất live: phòng live ST2 / ST3 / ST5 chọn lúc xuất. |
| live_session_id | bigint | FK | Không | Phiên live, tham chiếu live_sessions.id. |
| created_by | bigint | FK | Có | Người tạo / quét, tham chiếu users.id. |
| approved_by | bigint | FK | Không | PIC chính duyệt xuất kho, tham chiếu users.id. |
| loan_request_id | bigint | FK | Không | Yêu cầu mượn của KOL (nếu có), tham chiếu loan_requests.id. |
| shipping_tracking_no | varchar(40) |  | Không | Mã vận đơn chuyển: bắt buộc khi ship (Event cho team Event, KOL ở ngoài, trả Brand). |
| created_at | timestamp |  | Có | Thời điểm tạo. |

#### `stock_document_lines` · Dòng sản phẩm trong phiếu

Phiếu gồm những sản phẩm nào, số lượng bao nhiêu (dùng cho phiếu mượn, Event, trả Brand).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| document_id | bigint | FK | Có | Tham chiếu stock_documents.id. |
| product_id | bigint | FK | Có | Tham chiếu products.id. |
| qty | int |  | Có | Số lượng dự kiến. |

#### `stock_document_items` · EPC đã quét cho phiếu

Từng món (thẻ riêng) hoặc số món của từng dòng hàng (thẻ chung) trong phiếu, kèm tình trạng khi nhận lại (đã dùng / chưa dùng).

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| line_id | bigint | FK | Có | Tham chiếu stock_document_lines.id. |
| item_id | bigint | FK | Không | Món dùng thẻ riêng, tham chiếu inventory_items.id. Trống khi là hàng của nhóm (dùng lot_id). |
| lot_id | bigint | FK | Không | Dòng hàng của nhóm (thẻ chung), tham chiếu group_lots.id. Mỗi dòng có đúng một trong hai: item_id hoặc lot_id. |
| qty | int |  | Có | Số món. Thẻ riêng luôn là 1; thẻ chung là số món lấy ra hoặc nhận lại. Nhận lại khác tình trạng thì tách nhiều dòng. |
| scanned_by | bigint | FK | Có | Người quét, tham chiếu users.id. |
| scanned_at | timestamp |  | Có | Thời điểm quét. |
| condition_after | varchar(20) |  | Không | Tình trạng khi nhận lại: unused / used / damaged. |

#### `loan_requests` · Yêu cầu mượn của KOL

KOL nội bộ tạo yêu cầu mượn trên link riêng. Yêu cầu tự gửi tới kho của shop chứa sản phẩm; tài khoản nào của kho cũng duyệt được. Có cảnh báo khi số lượng vượt tồn kho hoặc vượt giới hạn cấu hình.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã yêu cầu. |
| kol_user_id | bigint | FK | Có | KOL tạo yêu cầu, tham chiếu users.id. |
| shop_id | varchar(20) | FK | Có | Shop của sản phẩm, tham chiếu shops.shop_id. |
| product_id | bigint | FK | Có | Sản phẩm muốn mượn, tham chiếu products.id. |
| qty | int |  | Có | Số lượng muốn mượn (≤ loan_max_qty). |
| due_at | date |  | Có | Hạn trả (≤ loan_max_days). |
| status | varchar(20) |  | Có | pending / approved / rejected / on_loan / overdue / returned. |
| approver_id | bigint | FK | Không | PIC chính duyệt, tham chiếu users.id. |
| ship_needed | boolean |  | Có | Có ship ra ngoài không (nếu có thì bắt buộc mã vận đơn). |
| created_at | timestamp |  | Có | Thời điểm tạo. |

### Nhóm 6. Thông báo, lịch sử và kiểm kê


#### `notifications` · Thông báo

Thông báo / popup trong app theo ngưỡng Super Admin cấu hình: hàng cận date, hàng cần trả Brand lưu quá hạn, hàng không cần trả Brand lưu quá hạn, yêu cầu mượn chờ duyệt, KOL quá hạn trả.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã thông báo. |
| user_id | bigint | FK | Có | Người nhận, tham chiếu users.id. |
| type | varchar(30) |  | Có | near_expiry / overdue_return_brand / overdue_no_return / loan_request / loan_overdue. |
| entity | varchar(40) |  | Có | Bảng liên quan, ví dụ inventory_items, products. |
| entity_id | varchar(40) |  | Có | Mã dòng liên quan. |
| message | varchar(255) |  | Có | Nội dung hiển thị. |
| read_at | timestamp |  | Không | Thời điểm đã đọc. |
| created_at | timestamp |  | Có | Thời điểm tạo. |

#### `item_events` · Lịch sử từng món hàng

Mỗi lần món hàng hoặc dòng hàng của nhóm thay đổi (gán thẻ, xuất live, nhận lại, chuyển lầu Daily, cho mượn, trả Brand, thanh lý) thêm một dòng. Chỉ thêm, không sửa, không xoá.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã sự kiện. |
| item_id | bigint | FK | Không | Món dùng thẻ riêng, tham chiếu inventory_items.id. Trống khi là hàng của nhóm (dùng lot_id). |
| lot_id | bigint | FK | Không | Dòng hàng của nhóm (thẻ chung), tham chiếu group_lots.id. Mỗi dòng có đúng một trong hai: item_id hoặc lot_id. |
| qty | int |  | Có | Số món của lần thay đổi. Thẻ riêng luôn là 1. |
| event_type | varchar(30) |  | Có | Loại sự kiện (xem Phụ lục C). |
| from_location_id | bigint | FK | Không | Vị trí trước, tham chiếu locations.id. |
| to_location_id | bigint | FK | Không | Vị trí sau, tham chiếu locations.id. |
| document_id | bigint | FK | Không | Phiếu liên quan, tham chiếu stock_documents.id. |
| user_id | bigint | FK | Có | Người thực hiện, tham chiếu users.id. |
| created_at | timestamp |  | Có | Thời điểm. |

#### `audit_logs` · Nhật ký chỉnh sửa

Ai sửa shop, sản phẩm, món hàng, phân quyền; sửa gì, lúc nào. Dùng để xem lịch sử khi nhiều PIC phụ cùng sửa sản phẩm, món hàng của shop chung.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| user_id | bigint | FK | Có | Người sửa, tham chiếu users.id. |
| entity | varchar(40) |  | Có | Bảng bị sửa. |
| entity_id | varchar(40) |  | Có | Mã dòng bị sửa. |
| action | varchar(20) |  | Có | create / update / delete. |
| changes | jsonb |  | Không | Từng trường đã sửa kèm giá trị cũ và mới, vd {"deal_price": [274890, 259000]}. |
| created_at | timestamp |  | Có | Thời điểm sửa. |

#### `stocktakes` · Đợt kiểm kê

Một lần kiểm kê một lầu của một kho bằng máy quét.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã đợt. |
| team_id | bigint | FK | Có | Tham chiếu teams.id. |
| location_id | bigint | FK | Có | Lầu kiểm kê, tham chiếu locations.id. |
| status | varchar(20) |  | Có | scanning / closed. |
| created_by | bigint | FK | Có | Tham chiếu users.id. |
| created_at | timestamp |  | Có | Thời điểm bắt đầu. |

#### `stocktake_scans` · Kết quả quét kiểm kê

Mỗi EPC quét được (hoặc lẽ ra phải có) và kết quả so sánh. Thẻ chung chỉ cho biết nhóm có mặt; cách đếm số món bên trong chưa chốt.

| Trường | Kiểu | Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|---|---|
| id | bigint | PK | Có | Mã dòng. |
| stocktake_id | bigint | FK | Có | Tham chiếu stocktakes.id. |
| epc | varchar(32) |  | Có | Mã EPC. |
| item_id | bigint | FK | Không | Tham chiếu inventory_items.id. |
| result | varchar(20) |  | Có | matched / missing / extra / unknown. |
| group_id | bigint | FK | Không | Nhóm của thẻ vừa quét, tham chiếu tag_groups.id. Có giá trị thì item_id trống. |
