# 4. Ca sử dụng (quy trình chi tiết kèm luồng ngoại lệ)

[← Về mục lục](../../README.md)

Mỗi ca sử dụng mô tả một quy trình từ đầu đến cuối, gồm:

- **Tác nhân:** ai tham gia.
- **Điều kiện trước:** điều phải có trước khi bắt đầu.
- **Luồng chính:** các bước khi mọi thứ diễn ra bình thường.
- **Luồng thay thế (A):** cách làm khác nhưng vẫn đạt kết quả.
- **Luồng ngoại lệ (E):** khi có lỗi hoặc tình huống bất thường, hệ thống và người dùng phải xử lý thế nào.
- **Điều kiện sau:** trạng thái của hệ thống khi kết thúc.

Sơ đồ dưới mỗi ca sử dụng được vẽ bằng Mermaid, hiển thị trực tiếp trên GitHub. Sơ đồ đầy đủ theo từng vai trò nằm trong [diagrams/User_flow_Kho_BK.drawio](../../diagrams/User_flow_Kho_BK.drawio) (mở bằng diagrams.net).

![Quy trình tổng quan kho BK](../../diagrams/flow/0-tong-quan.png)

| Mã | Ca sử dụng | Tác nhân chính |
|---|---|---|
| UC-01 | Thiết lập ban đầu | Super Admin |
| UC-02 | Nhập file shop + PIC + deal list | Super Admin |
| UC-03 | Nhận hàng và nhập kho | PIC phụ |
| UC-04 | Xuất hàng đi Live Mega và xử lý sau live | PIC chính, PIC phụ |
| UC-05 | Xuất hàng đi Live Daily và chuyển studio | PIC chính, PIC phụ |
| UC-06 | Xuất hàng cho Event / Minigame | PIC chính, PIC phụ |
| UC-07 | Cho KOL mượn hàng | KOL, Super Admin, Quản kho, PIC chính, PIC phụ |
| UC-08 | Trả hàng về brand | PIC chính, PIC phụ |
| UC-09 | Xử lý hàng cận date và lưu kho quá hạn | Hệ thống, Quản kho, PIC chính |
| UC-10 | Kiểm kê | PIC, Quản kho |

---

## UC-01 · Thiết lập ban đầu

**Tác nhân:** Super Admin · **Yêu cầu liên quan:** FR-04 → FR-09 · **Quy tắc:** BR-03 → BR-07, BR-17 → BR-19, BR-21, BR-27

**Điều kiện trước:** Super Admin đã có tài khoản và đăng nhập trang ADMIN.

**Luồng chính:**
1. Super Admin tạo kho: tòa, tầng, tên kho; chưa gắn người.
2. Super Admin khai báo khu nhận hàng (Trệt) và các studio ST2, ST3, ST5.
3. Super Admin tạo tài khoản Quản kho, PIC chính (gắn kho), PIC phụ (gắn kho).
4. Super Admin gắn PIC chính và PIC phụ cho từng kho.
5. Super Admin đăng ký máy quét cho từng kho.
6. Super Admin kiểm tra và bổ sung danh mục (ngành, đơn vị tính, mục đích, tình trạng, lý do rời kho, loại người mượn).
7. Super Admin đặt cấu hình: ngưỡng cận date, thời gian lưu kho tối đa, popup, giới hạn mượn.

**Luồng ngoại lệ:**
- **E1 – Gắn PIC chính cho kho đã có PIC chính:** hệ thống từ chối, yêu cầu gỡ PIC chính cũ trước.
- **E2 – Tạo PIC phụ không chọn kho:** hệ thống không cho lưu.
- **E3 – Nhập cấu hình không hợp lệ (số ≤ 0):** hệ thống báo lỗi, không lưu.

**Điều kiện sau:** có đủ kho, studio, tài khoản, máy quét, danh mục và cấu hình để bắt đầu nhập dữ liệu.

---

## UC-02 · Nhập file shop + PIC + deal list

**Tác nhân:** Super Admin · **Yêu cầu liên quan:** FR-10 → FR-16 · **Quy tắc:** BR-01, BR-04, BR-08 → BR-12, BR-21, BR-27, BR-28

**Điều kiện trước:** đã hoàn tất UC-01; có file của phiên live theo mẫu.

**Luồng chính:**
1. Super Admin mở trang Nhập file, chọn phiên live (hoặc tạo phiên mới).
2. Super Admin tải lên file .xlsx / .csv.
3. Hệ thống lưu file gốc, đọc và kiểm tra từng dòng.
4. Hệ thống hiện kết quả xem trước: tạo mới / ghi đè (kèm cũ → mới) / không đổi / lỗi.
5. Super Admin kiểm tra và bấm **Xác nhận**.
6. Hệ thống ghi shop, sản phẩm, PIC; ghi nhật ký; thêm một dòng vào lịch sử nhập.
7. Super Admin vào trang Shop, lọc "Chưa có PIC chính" và gắn người còn thiếu.
8. Super Admin vào trang Sản phẩm, lọc "Còn thiếu thông tin", bổ sung, và đánh dấu "Cần trả brand".

**Luồng thay thế:**
- **A1 – Tạo tay:** thay vì nhập file, Super Admin tạo từng shop / sản phẩm bằng form.

**Luồng ngoại lệ:**
- **E1 – File sai định dạng hoặc thiếu cột bắt buộc:** hệ thống báo lỗi ngay, không đọc tiếp.
- **E2 – Có dòng lỗi** (thiếu Shop ID / Item ID, trùng cả Item ID lẫn mã canonical, kho không tồn tại): hệ thống liệt kê dòng lỗi, không cho xác nhận; Super Admin sửa file và tải lại.
- **E3 – PIC chính trong file chưa có tài khoản:** hệ thống đánh dấu dòng đó, đề nghị tạo tài khoản hoặc bỏ trống. PIC phụ không cần có trong file vì quản lý chung shop của PIC chính.
- **E4 – Shop trong file chưa có kho:** dòng bị báo lỗi; Super Admin bổ sung kho trong file.
- **E5 – Danh mục / đơn vị tính không khớp danh mục:** dòng vẫn được nhập, ô đó để trống kèm cảnh báo để bổ sung sau.

**Điều kiện sau:** shop và sản phẩm hiện trên SampleFlow đúng kho; chưa có món hàng nào trong kho.

```mermaid
flowchart TD
  A[Super Admin tải file] --> B[Hệ thống lưu file gốc, kiểm tra]
  B --> C{Có dòng lỗi?}
  C -- Có --> D[Liệt kê lỗi] --> E[Sửa file, tải lại] --> B
  C -- Không --> F[Xem trước: tạo mới / ghi đè / không đổi]
  F --> G[Super Admin xác nhận]
  G --> H[Ghi dữ liệu, ghi nhật ký, lưu lịch sử nhập]
  H --> I[Kiểm tra shop chưa có PIC chính, sản phẩm thiếu thông tin]
```

---

## UC-03 · Nhận hàng và nhập kho

![Flow 1: nhận hàng và nhập kho](../../diagrams/flow/1-nhap-kho.png)

**Tác nhân:** PIC phụ (hoặc PIC chính, Quản kho), máy quét · **Yêu cầu liên quan:** FR-17 → FR-21 · **Quy tắc:** BR-07, BR-13 → BR-16, BR-29, BR-32, BR-33

**Điều kiện trước:** sản phẩm của phiên live đã được nhập (UC-02); kho có máy quét.

**Luồng chính:**
1. Brand giao hàng về tầng Trệt.
2. PIC phụ đối chiếu hàng với danh sách sản phẩm của shop.
3. PIC phụ dán một tem RFID lên mỗi món.
4. PIC phụ quét tem bằng máy cầm tay (có thể chụp ảnh). Các tem hiện ở "Chờ chọn sản phẩm".
5. PIC phụ chọn một hoặc nhiều tem, chọn sản phẩm; hệ thống tự điền thông tin mẫu.
6. PIC phụ nhập phân loại, hạn sử dụng, ngày nhận, tình trạng, mã vận đơn nhận (nếu có), ngày mở và PAO (nếu đã mở), nhãn mục đích.
7. PIC phụ bấm **Thêm đơn vị / Xác nhận nhập kho**. Nếu còn ô không bắt buộc trống, hệ thống nhắc; PIC phụ chọn quay lại điền hoặc vẫn lưu.
8. Hệ thống tạo các món hàng ở trạng thái **Trong kho**, vị trí là kho của shop; ghi lịch sử.

**Luồng thay thế:**
- **A1 – Quét mã vạch để tìm sản phẩm:** ở bước 5, PIC phụ quét mã vạch; hệ thống tự chọn sản phẩm có mã đó.
- **A2 – Thẻ trắng:** nếu dùng thẻ chưa có mã, hệ thống tạo mã EPC mới để ghi vào thẻ, sau đó tiếp tục từ bước 5.

**Luồng ngoại lệ:**
- **E1 – Sản phẩm không có trong danh sách:** không dán tem. Sản phẩm chưa có trong hệ thống thì PIC phụ nhờ Quản kho tạo trước, rồi mới nhập vào **Tồn kho lưu trữ**.
- **E2 – Tem đã được dùng cho món khác:** hệ thống báo tem đã gắn với món nào; PIC phụ dùng tem khác.
- **E3 – Tem không đọc được:** PIC phụ quét lại hoặc thay tem; có thể gõ tay mã EPC.
- **E4 – Thiếu hạn sử dụng hoặc ngày nhận:** hệ thống không cho lưu.
- **E5 – Số hàng thực nhận khác số trong danh sách:** PIC phụ chỉ gán đúng số món thực nhận; ghi chú chênh lệch để báo brand.
- **E6 – Hàng nhận về bị hỏng:** chọn tình trạng tương ứng (Móp / xước, Thiếu phụ kiện, Hư hỏng); bắt buộc ghi chú và nên chụp ảnh làm bằng chứng.

**Điều kiện sau:** mỗi món hàng thực nhận có một EPC, có đủ thông tin bắt buộc, trạng thái Trong kho.

```mermaid
flowchart TD
  A[Brand giao hàng về Trệt] --> B{Có trong danh sách?}
  B -- Không --> C[Chưa có sản phẩm thì Quản kho tạo trước] --> D[Nhập Tồn kho lưu trữ]
  B -- Có --> E[Dán tem từng món] --> F[Quét tem, chụp ảnh]
  F --> G[Chọn tem, chọn sản phẩm, tự điền]
  G --> H[Nhập phân loại, HSD, tình trạng...]
  H --> I{Đủ ô bắt buộc?}
  I -- Không --> H
  I -- Có --> J[Xác nhận nhập kho: Trong kho, ghi lịch sử]
```

---

## UC-04 · Xuất hàng đi Live Mega và xử lý sau live

![Flow 2: xuất live và nhận lại](../../diagrams/flow/2-xuat-live.png)

**Tác nhân:** PIC phụ (tạo, soạn, xuất, nhận lại), PIC chính (duyệt) · **Yêu cầu liên quan:** FR-22 → FR-25, FR-34 · **Quy tắc:** BR-05, BR-13, BR-20, BR-22, BR-23, BR-26, BR-29, BR-30, BR-33

**Điều kiện trước:** hàng của phiên live đã ở trạng thái Trong kho.

**Luồng chính:**
1. PIC phụ tạo yêu cầu xuất: phiên Live Mega, studio, sản phẩm và số lượng (chỉ hàng của kho mình).
2. PIC chính nhận thông báo, xem yêu cầu kèm số tồn và **duyệt**.
3. PIC phụ soạn hàng, quét tem từng món; hệ thống đối chiếu với yêu cầu.
4. PIC phụ chọn mục đích Live Mega, chọn studio, bấm **Xác nhận xuất**.
5. Hệ thống chuyển vị trí các món sang studio, ghi mục đích, giờ, người.
6. Sau live, PIC phụ quét nhận lại từng món, ghi Chưa dùng / Đã dùng (Đã dùng bắt buộc ghi chú), chọn để lại studio hoặc về kho.
7. Hệ thống cập nhật trạng thái và vị trí; ghi lịch sử.

**Luồng thay thế:**
- **A1 – Trả brand ngay sau live:** ở bước 6, với món brand muốn nhận lại, PIC phụ tạo phiếu gửi lý do "Trả brand" (UC-08). *Cách làm cụ thể chờ chốt (ISS-06): gửi thẳng từ studio hay phải nhận về kho trước.*
- **A2 – Brand nghiệm thu:** brand xác nhận sản phẩm đã được review trên live; PIC ghi nhận vào ghi chú của phiên.

**Luồng ngoại lệ:**
- **E1 – PIC chính từ chối:** yêu cầu chuyển "Từ chối" kèm lý do; PIC phụ sửa và gửi lại.
- **E2 – Không đủ hàng:** khi số tồn ít hơn số yêu cầu, hệ thống cảnh báo khi duyệt. *Duyệt một phần chờ chốt (ISS-08).*
- **E3 – Quét nhầm món không thuộc yêu cầu / không ở trong kho / hết hạn:** hệ thống báo và không đưa món đó vào phiếu.
- **E4 – Quét thiếu so với yêu cầu:** hệ thống hiện số yêu cầu / số đã quét; xác nhận xuất theo số thực quét, phần thiếu được ghi lại.
- **E5 – Món mang ra không quay về sau live:** món vẫn ở trạng thái Tại studio; sau thời hạn cấu hình, hệ thống đưa vào danh sách "cần kiểm tra" (chưa coi là thất lạc).

**Điều kiện sau:** mọi món của phiên đều có trạng thái và vị trí rõ ràng: trong kho, tại studio, hoặc đang gửi trả brand.

```mermaid
flowchart TD
  A[PIC phụ tạo yêu cầu xuất] --> B{PIC chính duyệt?}
  B -- Từ chối --> A
  B -- Duyệt --> C[Soạn hàng, quét tem]
  C --> D[Chọn mục đích + studio, xác nhận xuất]
  D --> E[Live]
  E --> F{Sau live}
  F -- Trả về kho --> G[Quét nhận lại, ghi tình trạng] --> H[Trong kho]
  F -- Trả brand ngay --> I[Phiếu gửi Trả brand, mã vận đơn] --> J[Đã trả brand]
```

---

## UC-05 · Xuất hàng đi Live Daily và chuyển studio

Sơ đồ chung với Live Mega, xem UC-04.

**Tác nhân:** PIC phụ, PIC chính · **Yêu cầu liên quan:** FR-22 → FR-26 · **Quy tắc:** BR-05, BR-13, BR-20, BR-22

**Luồng chính:** bước 1–5 giống UC-04, mục đích là Live Daily (thường ở ST2, ST3).

6. Sau phiên live, nếu live tiếp ở studio khác, PIC phụ chọn các món và **chuyển sang studio mới**; mỗi lần chuyển quét tem và ghi một dòng lịch sử.
7. Khi không live tiếp, PIC phụ quét nhận lại về kho như bước 6 của UC-04.

**Luồng ngoại lệ:**
- **E1 – Chuyển nhầm studio:** chuyển lại sang đúng studio; cả hai lần đều có trong lịch sử.
- Các ngoại lệ E1–E5 của UC-04 cũng áp dụng.

**Điều kiện sau:** lịch sử thể hiện đầy đủ đường đi của món hàng qua các studio.

---

## UC-06 · Xuất hàng cho Event / Minigame

**Tác nhân:** PIC phụ, PIC chính, team Event (nhận) · **Yêu cầu liên quan:** FR-27, FR-34 · **Quy tắc:** BR-20, BR-23, BR-25, BR-31

**Điều kiện trước:** hàng event / minigame (gift box, quà) đã được nhận và nhập kho theo UC-03.

**Luồng chính:**
1. PIC phụ tạo yêu cầu xuất mục đích Event / Minigame.
2. PIC chính duyệt.
3. PIC phụ soạn hàng, quét tem.
4. PIC phụ tạo phiếu gửi, nhập **mã vận đơn** (bắt buộc), gửi sang team Event.
5. Hệ thống ghi các món rời kho với lý do Event / Minigame, trừ tồn, lưu lịch sử.

**Luồng thay thế:**
- **A1 – Minigame bốc quà khi có người trúng:** brand gửi số lượng quà; khi có người trúng, BK lấy quà và gửi; hệ thống trừ tồn sau khi xuất.

**Luồng ngoại lệ:**
- **E1 – Thiếu mã vận đơn:** không cho chuyển phiếu sang "Đã gửi".
- **E2 – Giao thất bại / hoàn về:** phiếu chuyển "Thất bại" hoặc "Hoàn về"; khi nhận lại, quét tem để món về Trong kho.

**Điều kiện sau:** món hàng rời kho, có mã vận đơn và lịch sử. Quà minigame không nhập kho BK (BR-31, chốt ISS-10 ngày 04/12/2026).

---

## UC-07 · Cho KOL mượn hàng

![Flow 3: cho KOL mượn hàng](../../diagrams/flow/3-cho-muon.png)

**Tác nhân:** người mượn (KOL / KOC / host / team social), bất kỳ tài khoản nội bộ nào duyệt (Super Admin, Quản kho, PIC chính, PIC phụ) · **Yêu cầu liên quan:** FR-28 → FR-33 · **Quy tắc:** BR-02, BR-18, BR-19, BR-23, BR-24

**Điều kiện trước:** người mượn đã có trong danh sách người mượn và nhận được link riêng.

**Luồng chính:**
1. Người mượn mở link trên điện thoại.
2. Người mượn chọn sản phẩm (chỉ hàng đang có trong kho), số lượng, mục đích, ngày trả.
3. Hệ thống kiểm tra tồn và giới hạn; gửi yêu cầu tới kho của shop chứa sản phẩm.
4. Một tài khoản nội bộ xem được kho đó duyệt: Super Admin, Quản kho, PIC chính hoặc PIC phụ (BR-24).
5. PIC phụ soạn hàng, quét tem, bàn giao; người mượn ký nhận trên link; chụp ảnh / biên bản.
6. Hệ thống ghi khoản mượn "Đang mượn", hạn trả; nhắc trước hạn qua điện thoại / Zalo.
7. Người mượn trả hàng; PIC phụ quét tem, ghi tình trạng, ảnh / biên bản lúc trả.
8. Món hàng về Trong kho; khoản mượn "Đã trả".

**Luồng thay thế:**
- **A1 – Người mượn ở xa:** ở bước 5, PIC phụ tạo phiếu gửi, nhập mã vận đơn (bắt buộc).
- **A2 – Kho tạo yêu cầu thay người mượn:** người dùng nội bộ tạo yêu cầu từ trang người mượn; các bước sau giống luồng chính.

**Luồng ngoại lệ:**
- **E1 – Vượt tồn kho hoặc vượt giới hạn:** hệ thống báo, không cho gửi yêu cầu.
- **E2 – Không có hàng nào có thể mượn:** trang ghi rõ "Hiện chưa có hàng sẵn sàng cho mượn".
- **E3 – Người duyệt từ chối:** người mượn thấy trạng thái Từ chối và lý do.
- **E4 – Người mượn huỷ trước khi bàn giao:** yêu cầu chuyển "Đã huỷ".
- **E5 – Quá hạn trả:** khoản mượn chuyển "Quá hạn"; PIC và Quản kho nhận cảnh báo để đòi hàng.
- **E6 – Trả hỏng hoặc mất:** ghi tình trạng tương ứng, ghi vào hồ sơ người mượn; món hỏng / mất không về Trong kho. *Cách xử lý (bồi thường, khoá người mượn) chờ chốt (ISS-12).*
- **E7 – Link bị lộ:** người dùng nội bộ thu hồi mọi link của người mượn và tạo link mới.

**Điều kiện sau:** mỗi món cho mượn đều biết ai giữ, hạn trả, tình trạng khi giao và khi trả.

```mermaid
flowchart TD
  A[KOL mở link] --> B[Chọn sản phẩm, số lượng, ngày trả]
  B --> C{Trong tồn kho và giới hạn?}
  C -- Không --> B
  C -- Có --> D[Gửi tới kho của shop]
  D --> E{Duyệt?}
  E -- Từ chối --> F[KOL thấy lý do]
  E -- Duyệt --> G[Soạn, quét, bàn giao, ký nhận]
  G --> H{Đến hạn}
  H -- Quá hạn --> I[Cảnh báo đòi hàng] --> J
  H -- Trả đúng hạn --> J[Quét nhận lại, ghi tình trạng] --> K[Trong kho]
```

---

## UC-08 · Trả hàng về brand

Sơ đồ chung với hàng cận date, xem UC-09.

**Tác nhân:** PIC chính (quyết định), PIC phụ hoặc Quản kho (thực hiện) · **Yêu cầu liên quan:** FR-34, FR-37 · **Quy tắc:** BR-12, BR-23, BR-25

**Luồng chính:**
1. Có lý do trả brand: brand yêu cầu sau live, hoặc hàng cảnh báo có cờ "Cần trả brand".
2. PIC phụ tạo phiếu gửi lý do "Trả brand"; hệ thống tự điền người nhận là brand.
3. PIC phụ quét tem các món.
4. Phiếu được duyệt, đóng gói, nhập mã vận đơn (bắt buộc), chuyển "Đã gửi".
5. Khi phiếu "Đã giao", các món chuyển "Đã trả brand", rời kho; ghi lịch sử.

**Luồng ngoại lệ:**
- **E1 – Món không ở trong kho** (đang ở studio, đang cho mượn): hệ thống báo trạng thái hiện tại của món. *Có cho trả thẳng từ studio không chờ chốt (ISS-06).*
- **E2 – Thiếu mã vận đơn:** không cho chuyển "Đã gửi".
- **E3 – Giao thất bại / hoàn về:** món quay về Trong kho khi quét nhận lại.

---

## UC-09 · Xử lý hàng cận date và lưu kho quá hạn

![Flow 4: hàng cận date và trả brand](../../diagrams/flow/4-can-date-tra-brand.png)

**Tác nhân:** Hệ thống, Quản kho, PIC chính, PIC phụ · **Yêu cầu liên quan:** FR-35 → FR-37 · **Quy tắc:** BR-01, BR-12, BR-17

**Luồng chính:**
1. Mỗi ngày, hệ thống tìm hàng cận date (HSD còn ≤ 90 ngày) và hàng lưu kho quá 3 tháng.
2. Hệ thống gửi thông báo và popup: PIC chính, PIC phụ thấy kho mình; Quản kho thấy cả 3 kho.
3. Quản kho báo PIC chính của kho tương ứng.
4. PIC chính xem cờ "Cần trả brand":
   - Có: PIC chính liên hệ brand, ghi kết quả (brand nhận lại / brand đồng ý thanh lý).
   - Không: PIC chính hoặc PIC phụ tự quyết thanh lý.
5. Thực hiện trả brand (UC-08) hoặc thanh lý (ghi lý do Thanh lý, món rời kho).
6. Hệ thống cập nhật trạng thái, lưu lịch sử, cập nhật danh sách hàng trả về brand.

**Luồng ngoại lệ:**
- **E1 – Brand không phản hồi:** PIC chính ghi chú ngày liên hệ; món vẫn trong danh sách cảnh báo đến khi có quyết định.
- **E2 – Món đang cho mượn hoặc ở studio:** món vẫn được cảnh báo; chỉ xử lý được sau khi về kho.

---

## UC-10 · Kiểm kê (Could)

**Tác nhân:** PIC chính, PIC phụ, Quản kho · **Yêu cầu liên quan:** FR-43 · **Quy tắc:** BR-22

**Luồng chính:**
1. Mở đợt kiểm kê cho một kho.
2. Quét toàn bộ hàng trong kho.
3. Hệ thống so sánh: món thiếu, món thừa, tem lạ.
4. Xử lý từng chênh lệch, ghi phiếu điều chỉnh có lịch sử.
5. Chốt đợt kiểm kê.

**Luồng ngoại lệ:**
- **E1 – Món không quét thấy:** đánh dấu "cần kiểm tra"; chỉ chuyển "Thất lạc" sau khi kiểm tra lại không tìm thấy.
- **E2 – Tem lạ (không thuộc hệ thống):** đưa vào danh sách "Chờ chọn sản phẩm" hoặc bỏ qua.
