# Kịch bản kiểm thử 2 · Quản kho

[← Về bộ kịch bản](README.md)

| | |
|---|---|
| Tài khoản | tài khoản Quản kho (vai trò Quản kho, "Trưởng kho") |
| Trang | /head · tài khoản này cũng mở được `/panel` với menu rút gọn |
| Trọng tâm | Số liệu cả 3 kho đúng và khớp nhau; duyệt phiếu mượn; cảnh báo và thông báo; theo dõi hàng ngoài kho (studio, mượn, vận chuyển); báo cáo |
| Khảo sát | 14/12/2026 (chỉ xem, chưa thao tác) |
| Tài liệu liên quan | FR-30, FR-35, FR-36, FR-39 → FR-45 · BR-17, BR-24, BR-30 · RPT-01 → RPT-07 · NOTI-01 → NOTI-11 · ISS-18, ISS-19 |

## 0. Chuẩn bị

| Bước | Việc cần làm |
|---|---|
| 0.1 | Đăng nhập lần đầu có thể bật hộp thoại **Chọn mục đích sử dụng mặc định** (cài đặt riêng của tài khoản). Bấm **Để sau** nếu chưa muốn đặt |
| 0.2 | Ghi lại số liệu đầu buổi để so sánh sau mỗi thao tác. Ngày 14/12/2026: Thẻ RFID đã gán **8** · Sản phẩm **56** · Sắp hết hạn **1** · Đang mượn **0** · Tồn kho: đang trong kho **5**, đã xuất chưa về **3** (2 ở studio, 0 đang mượn, 1 đang giao) · Đơn vị: **10** (8 có thẻ, 2 không thẻ) |
| 0.3 | Phiếu mượn đang chờ duyệt: Lotion Snowy Region (Người mượn B, tạo 14/12, hạn trả 17/12) và TEST Flow1 Son Clio (tạo 01/12, hạn trả 01/12 đã qua) |
| 0.4 | Mở thêm cửa sổ ẩn danh đăng nhập Lucky hoặc PIC phụ A, để làm thao tác ở kho rồi quay lại xem Quản kho có thấy ngay không |

## 1. Truy cập và phạm vi

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| QK-01 | Đúng | Đăng nhập, vào `/head` | Menu có: Tổng quan, Tồn kho, Tra cứu, Sản phẩm, Tạo sản phẩm, Đơn vị, Xuất studio, Khoản mượn, Vận chuyển, Người mượn, Shop, Thương hiệu | |
| QK-02 | Quyền | Mở `/panel` | Ngày 14/12/2026 vào được, menu rút gọn (Shop, Thương hiệu, Mục đích sử dụng, Vị trí kho, Vị trí studio, Nhật ký thao tác và các mục nghiệp vụ). Hỏi lại người chốt: Quản kho có nên dùng cả 2 giao diện không | |
| QK-03 | Quyền | Mở `/panel/config`, `/panel/team`, `/panel/import`, `/panel/samples/exit-reasons` | Không vào được, bị đẩy về trang của Quản kho. Chỉ Admin được cấu hình (chốt 28/12/2026). Ngày 28/12/2026: cả 4 trang đều bị đẩy về `/head` | |
| QK-04 | Quyền | Ở trang `/panel`, thử sửa **Mục đích sử dụng**, **Vị trí kho** | Ghi nhận Quản kho có sửa / xoá được danh mục không, và việc đó có đúng ý không | |
| QK-05 | Quyền | Trang Sản phẩm của `/head`: chọn một sản phẩm | Không có nút **Xoá** sản phẩm (Admin mới có). Ngày 14/12/2026: đúng là không có | |
| QK-06 | Số liệu | Trang Đơn vị, lọc Kho: Lucky / Min / Mit / Mọi kho | Thấy đơn vị của cả 3 kho; tổng 3 kho bằng "Mọi kho" | |

## 2. Dashboard Tổng quan

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| QK-07 | Số liệu | Tổng quan, xem ô đầu tiên **Hàng đang quản lý** (tên cũ: Thẻ RFID đã gán) | Đếm theo món. Có 3 dòng Thẻ riêng, Thẻ chung (kèm số nhóm), Không thẻ; cộng 3 dòng bằng tổng. Ví dụ 6 + 15 + 9 = 30 món | 29/12: **Không đạt**, web chưa làm (việc 82) |
| QK-50 | Đúng | Bấm lần lượt dòng Thẻ riêng, Thẻ chung, Không thẻ ở ô Hàng đang quản lý | Mở trang Đơn vị, đã lọc sẵn đúng kiểu gắn thẻ đó | Chờ việc 82 |
| QK-51 | Số liệu | Nhập một nhóm Thẻ chung 10 món, xem lại Tổng quan | Thẻ chung tăng 10 món và 1 nhóm; tổng tăng 10, không phải tăng 1 | Chờ việc 82 |
| QK-52 | Số liệu | Nhập 2 món Không thẻ, xem lại Tổng quan | Không thẻ tăng 2 món; Thẻ riêng không đổi | Chờ việc 82 |
| QK-53 | Số liệu | Lấy 3 món từ nhóm cho mượn, xem lại Tổng quan | Đang mượn tăng 3 món; Tồn kho giảm 3; tổng Hàng đang quản lý không đổi | Chờ việc 82 |
| QK-54 | Đúng | Mở Tổng quan trên điện thoại | Ô Hàng đang quản lý chiếm cả hàng, chữ không đè nhau, không phải kéo ngang | Chờ việc 82 |
| QK-08 | Số liệu | So số món đang trong kho ở 3 chỗ: (1) **Tổng quan › ô Tồn kho** ("… thẻ đang có trong kho"); (2) **Tổng quan › khung Thẻ theo trạng thái › Trong kho** (cột phải, dưới "Sản phẩm theo shop"); (3) **trang Tồn kho › ô Đang trong kho** | Ba số bằng nhau. Tên ô sẽ đổi theo [việc 82](kiem-lai-viec-hub.md): "món đang có trong kho" và "Hàng theo trạng thái" | 14/12 trước 17:15: **Không đạt** ((1) = 7, (2) = 8, (3) = 7). 17:37 sau bản mới: **Đạt** (8 = 8 = 8) |
| QK-09 | Số liệu | So **Đang ở studio 2** (Tổng quan) với trang Xuất studio | Phải bằng nhau. Ngày 14/12/2026 trang Xuất studio trống: ghi lại | |
| QK-10 | Số liệu | Bấm lần lượt Toàn kho / LUCKY / MIN / MIT | Mọi thẻ số liệu, biểu đồ, danh sách Cần chú ý đổi theo kho; cộng 3 kho = Toàn kho | |
| QK-11 | Số liệu | Thẻ từng kho (Kho Lucky, Min, Mit): % trong kho, sản phẩm, thẻ, đang mượn, sắp hết hạn, PIC chính, PIC phụ | Đúng với dữ liệu thật; PIC đúng người (Lucky: LUCKY / PIC phụ A; Min: MIN; Mit: MIT) | |
| QK-12 | Đúng | Biểu đồ Tồn kho: đổi Ngày / Tuần / Tháng / Quý / Năm | Cột và đường tồn đổi đúng kỳ; di chuột vào cột thấy số; số không đè nhau | |
| QK-13 | Số liệu | Khung **Mục đích sử dụng** | Tổng số thẻ có nhãn và % mỗi nhãn đúng; đơn vị không nhãn không bị tính | |
| QK-14 | Đúng | Khung **Đơn vị theo shop** (tên cũ: Sản phẩm theo shop) | Chỉ có shop đã có hàng nhập kho, đếm theo món | **Đạt** (29/12/2026), việc 81 |
| QK-15 | Số liệu | Khung **Hoạt động gần đây** sau khi Lucky làm 1 thao tác ở cửa sổ khác | Thao tác hiện ngay (hoặc sau khi tải lại), đúng tên người làm | |
| QK-55 | Đúng | **Tạo sản phẩm** `TEST`: điền Tên, Thương hiệu, Đơn vị tính, Ngành hàng, Shop | Tạo được; PIC của shop đó thấy ngay khi Gắn thẻ | **Đạt** (30/12/2026) |
| QK-56 | Chặn | Tạo sản phẩm thiếu ô có dấu *, hoặc gõ tên đã có | Thiếu ô thì không lưu; trùng tên thì hiện gợi ý sản phẩm cũ | **Đạt** (30/12/2026): báo 5 ô bắt buộc; gõ tên cũ thì hiện sản phẩm đã đăng ký |
| QK-57 | Chặn | Người mượn `TEST`: Sửa, tắt **Đang hoạt động**, rồi tạo yêu cầu mượn | Không chọn được người này nữa; phiếu cũ vẫn xem được | **Đạt** (30/12/2026); đã bật lại |

## 3. Cần chú ý (cảnh báo)

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| QK-16 | Đúng | Tab **Sắp hết hạn** | Có món Lotion Snowy Region, Kho Mit, còn ~17 ngày; số ngày còn lại giảm mỗi ngày | |
| QK-17 | Biên | Đổi ô "Hết hạn trong … ngày" (ví dụ 7, 30, 365) và khoảng hạn dùng | Danh sách lọc đúng; ô "Chỉ sản phẩm đã mở bao bì" chỉ giữ món có ngày mở | |
| QK-18 | Biên | Món đã quá hạn dùng | Vẫn hiện, ghi rõ "đã quá hạn" thay vì số ngày âm | |
| QK-19 | Đúng | Tab **Lưu kho lâu** | Ngày 14/12/2026 trống (chưa món nào từ 90 ngày). Khi Admin tạm hạ mốc (kịch bản Admin, AD-24) thì món hiện ra với màu cam / đỏ đúng mốc | |
| QK-20 | Đúng | Tab **Đang ở studio** | Liệt kê đúng món đang ở studio, vị trí, người mang, hạn mang về; khớp trang Xuất studio | |
| QK-21 | Đúng | Tab **Vận chuyển** | Liệt kê phiếu chưa xong (Đang chuẩn bị, Đã gửi, Đang giao, Thất bại) | |
| QK-22 | Biên | Phiếu PX-0002 và PX-0003 nằm **Đang chuẩn bị** từ 01/12 (13 ngày) | Ghi nhận có cảnh báo phiếu để quá lâu không. Nếu không có thì ghi đề xuất | |
| QK-23 | Đúng | Tab **Đang mượn / thất lạc** | Liệt kê món đang mượn, quá hạn trả, thất lạc | |

## 4. Duyệt phiếu mượn

Recap 04/12 chốt **ai cũng duyệt được phiếu mượn** (BR-24), nhưng trang Khoản mượn vẫn ghi "Mỗi khoản mượn đều do Lead Sample duyệt".

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| QK-24 | Đúng | Tab **Chờ duyệt**, bấm **Duyệt** phiếu Lotion Snowy Region | Phiếu sang Đã duyệt, cột Người duyệt = Quản kho A kèm giờ; người mượn nhận được thông báo | |
| QK-25 | Đúng | Tạo một phiếu `TEST` khác rồi **Từ chối**, nhập lý do | Phiếu sang "Từ chối hoặc đã huỷ", có lý do; món không bị giữ | |
| QK-26 | Biên | Phiếu TEST Son Clio: hạn trả 01/12 đã qua nhưng vẫn "chờ duyệt" | Ghi nhận hệ thống xử lý thế nào: cho duyệt với hạn đã qua, tự huỷ, hay bắt đổi hạn. Đề xuất: không cho duyệt khi hạn trả đã qua | |
| QK-27 | Biên | Hai người (Quản kho A và Lucky) cùng bấm Duyệt một phiếu gần như cùng lúc | Chỉ một lần duyệt được ghi; người sau thấy phiếu đã được duyệt | |
| QK-28 | Đúng | Duyệt xong → **Bàn giao** → **Ký nhận** → **Ghi nhận trả** | Mỗi bước đổi trạng thái đúng; tồn kho trừ khi bàn giao, cộng lại khi trả | |
| QK-29 | Biên | Phiếu đang mượn qua hạn trả | Chuyển tab **Quá hạn**; có cảnh báo cho người phụ trách | |
| QK-30 | Đúng | Chọn nhiều phiếu, dùng thao tác hàng loạt Duyệt / Từ chối | Chỉ xử lý phiếu đúng trạng thái, báo phiếu bị bỏ qua | |
| QK-31 | Số liệu | Lọc theo Loại (Host, KOC, KOL, Social, Studio), Thương hiệu, Hạn trả; sắp xếp | Kết quả lọc đúng | |
| QK-32 | Chặn | Duyệt phiếu có món đang ở studio hoặc đang trong phiếu vận chuyển | Bị chặn, báo món không sẵn sàng | |

### 4b. Chạy tự động trên staging (`more_flows.py`)

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả (14/12/2026, tự động) |
|---|---|---|---|---|
| MF-01 | Quyền | Quản kho A **từ chối** phiếu mượn của PIC phụ A, ghi lý do | Từ chối được | **Đạt**. Hộp thoại ghi "Từ chối yêu cầu mượn 5dd192a3-…?": hiện mã UUID thay vì tên / mã phiếu (G19) |
| MF-02 | Đúng | PIC phụ A xem lại phiếu | Thấy "bị từ chối", người từ chối, lý do | **Đạt** |
| MF-03 | Số liệu | Món của phiếu bị từ chối | Vẫn Trong kho | **Đạt** |
| MF-04 | Biên | Quản kho A và Lucky cùng mở phiếu chờ duyệt; Quản kho A duyệt trước | Lucky không duyệt chồng được; phiếu chỉ ghi một người duyệt | **Đạt**: trang của Lucky tự cập nhật sang "đã duyệt", người duyệt chỉ có Quản kho A |
| MF-05 | Đúng | PIC phụ A **huỷ** phiếu đã duyệt (chưa bàn giao) | Phiếu "đã huỷ" | **Đạt** |
| MF-06 | Số liệu | Món sau khi huỷ | Trở lại Trong kho | **Đạt** |
| MF-08 | Đúng | PIC phụ A báo thất lạc 1 món; Quản kho A mở Tổng quan | Thấy số thẻ thất lạc tăng | **Đạt** |
| MF-15 | Đúng | Quản kho A **Xuất Excel** ở Tồn kho | File có dữ liệu các kho | **Đạt**, nhưng file là "Nhật ký ra vào kho" chứ không phải danh sách tồn hiện tại (G20) |

## 5. Theo dõi hàng ngoài kho

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| QK-33 | Số liệu | Trang **Xuất studio**, các tab Đang ở studio / Quá hạn / Đã mang về / Thất lạc | Số món khớp Tổng quan và Tồn kho | |
| QK-34 | Đúng | Lucky mang 1 món `TEST` ra studio (cửa sổ khác) | Quản kho A thấy ngay ở Xuất studio, Tổng quan (Đang ở studio +1), Tồn kho (Đã xuất chưa về +1) | |
| QK-34s | Số liệu | Lucky chuyển món đó từ Stu 3 sang Stu 1 (ST-02) | Quản kho A thấy vị trí mới ở Xuất studio và Cần chú ý; lọc theo Stu 1 ra đúng món; lịch sử món cho biết đã qua Stu 3 rồi Stu 1 | |
| QK-35 | Số liệu | Trang **Vận chuyển**: đếm theo tab trạng thái | Ngày 14/12/2026: Tất cả 4, Đang chuẩn bị 2, Đã giao 1, Đã huỷ 1. Trang Tồn kho lại ghi "1 đang giao": đối chiếu xem món nào được tính "đang giao" | |
| QK-36 | Đúng | Bộ lọc Lý do ở Vận chuyển | Có Chuyển kho, Trả brand, Tặng / tiêu hao, Xuất kho (lý do khác), Thanh lý. Chuyển kho có ở bộ lọc nhưng chưa tạo phiếu được (ISS-19) | |
| QK-37 | Quyền | Thao tác hàng loạt trên phiếu vận chuyển của kho khác (Giao cho vận chuyển, Huỷ) | Ghi nhận Quản kho có được làm thay PIC không, và có ghi nhật ký người làm không | |

## 6. Tồn kho và báo cáo

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| QK-38 | Số liệu | Trang **Tồn kho** → Đối soát tồn trong kỳ | Tồn đầu + Nhập mới + Nhập lại − Xuất − Tiêu huỷ = Tồn cuối | |
| QK-39 | Số liệu | Đổi kho và kỳ (Ngày, Tuần, Tháng, Quý, Năm, khoảng ngày tự chọn) | Thẻ số liệu, biểu đồ, đối soát, nhật ký đổi cùng nhau, không lệch | |
| QK-40 | Số liệu | Sau QK-34 (mang 1 món ra studio) | Nhật ký ra / vào kho có dòng "Đi live studio", tồn trước → sau giảm 1, đúng người làm | |
| QK-41 | Đúng | Nhật ký ra / vào kho: lọc theo từng nghiệp vụ (Nhập mới, Nhập lại kho, Xuất kho tất cả, Đi live studio, Cho mượn, Gửi vận chuyển, Tiêu huỷ, Thất lạc, Hàng đã xuất chưa về, Hàng đang trong kho) | Mỗi bộ lọc ra đúng loại dòng | |
| QK-42 | Đúng | **Xuất Excel** ở trang Tồn kho | File khớp màn hình, đúng bộ lọc đang chọn, tiếng Việt không lỗi | |
| QK-43 | Chặn | Tìm báo cáo **theo tháng / quý**: tổng nhập, xuất, hoàn trả, tồn (FR-45, RPT-07) | Nếu chưa có trang hoặc chưa xuất được thì ghi **Không đạt** | |

## 7. Thông báo

| Mã | Loại | Bước thực hiện | Kết quả mong đợi | Kết quả |
|---|---|---|---|---|
| QK-44 | Đúng | Mở chuông **Thông báo** | Ngày 14/12/2026 có: yêu cầu mượn mới, "Bạn đang có 1 sản phẩm cận date" mỗi ngày, yêu cầu mượn đã huỷ | |
| QK-45 | Đúng | Bấm vào một thông báo | Mở đúng trang của nội dung đó (phiếu mượn, danh sách cận date) và đánh dấu đã đọc | |
| QK-46 | Đúng | **Đánh dấu đã đọc tất cả** | Số trên chuông về 0 | |
| QK-47 | Biên | Thông báo cận date lặp lại mỗi ngày cho cùng 1 món | Ghi nhận có gom lại hay lặp mãi. Lặp mỗi ngày dễ khiến người dùng bỏ qua: ghi đề xuất | |
| QK-48 | Đúng | Trình duyệt báo "đang chặn thông báo trên màn hình" | Cho phép thông báo của trình duyệt thì nhận được thông báo khi đang mở tab khác | |
| QK-49 | Số liệu | Quản kho nhận cảnh báo của **cả 3 kho**; Lucky chỉ nhận của Kho Lucky | Đúng nhánh (so với kịch bản PIC chính) | |

## 8. Lỗi và điểm lệch đã thấy khi khảo sát (14/12/2026)

| Mã TC | Nội dung | Liên quan |
|---|---|---|
| QK-02 | Quản kho mở được `/panel` (menu rút gọn) ngoài `/head`: cần chốt dùng giao diện nào | FR-01 → FR-04 |
| QK-08 | Tổng quan "Trong kho 6" lệch Tồn kho "Đang trong kho 5" | FR-41, FR-44 |
| QK-09 | Tổng quan "Đang ở studio 2", trang Xuất studio trống | FR-41 |
| QK-22 | Phiếu vận chuyển để Đang chuẩn bị 13 ngày, không thấy cảnh báo | FR-34 |
| QK-26 | Phiếu mượn đã quá hạn trả vẫn ở trạng thái chờ duyệt | FR-30 |
| QK-35 | Tồn kho ghi "1 đang giao" nhưng danh sách vận chuyển không có phiếu nào Đang giao / Đã gửi | FR-34, FR-44 |
| — | Trang Khoản mượn ghi "do Lead Sample duyệt", trái với chốt "ai cũng duyệt được" | BR-24, FR-30 |
