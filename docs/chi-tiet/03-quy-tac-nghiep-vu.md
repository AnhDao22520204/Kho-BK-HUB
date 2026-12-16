# 3. Quy tắc nghiệp vụ

[← Về mục lục](../../README.md)

Quy tắc nghiệp vụ là những điều **luôn phải đúng**, áp dụng cho mọi chức năng có liên quan. Cột "Nguồn" cho biết quy tắc được chốt ở đâu, để khi cần có căn cứ đối chiếu.

| Mã | Quy tắc | Áp dụng cho | Nguồn |
|---|---|---|---|
| **BR-01** | Phân quyền theo **Shop ID**. Mỗi shop thuộc đúng một kho. PIC chính và PIC phụ chỉ xem và thao tác trên dữ liệu (shop, sản phẩm, món hàng, yêu cầu, cảnh báo) của **kho mình**. Super Admin và Quản kho xem được cả 3 kho. | Mọi chức năng | note câu hỏi (20/11) |
| **BR-02** | Super Admin làm việc trên trang **ADMIN**; Quản kho, PIC chính, PIC phụ làm việc trên trang **SampleFlow**; người mượn dùng **link riêng**, không có tài khoản. Ba nơi dùng chung một cơ sở dữ liệu. | FR-02, FR-28 | Chốt khi làm user flow (24/11) |
| **BR-03** | Mỗi kho có **đúng một PIC chính**. Một người chỉ làm PIC chính của **một** kho. | FR-04, FR-05 | note câu hỏi |
| **BR-04** | Mỗi kho có **nhiều PIC phụ, không giới hạn số lượng**. Các PIC phụ trong cùng kho có quyền ngang nhau. | FR-04, FR-05, FR-14 | Chốt với BA (26/11) |
| **BR-05** | Vị trí được quản lý theo **tầng**: Trệt là khu nhận hàng; Lầu 6 là kho LUCKY và MIN; Lầu G là kho MIT; studio ST2, ST3, ST5 ở Lầu 2, 3, 5. Chưa cần quản lý đến từng kệ. | FR-05, FR-06, FR-24 | note câu hỏi |
| **BR-06** | Không được xoá kho còn shop, còn người hoặc còn máy quét; không được xoá tầng còn kho / studio; không được xoá studio còn hàng. | FR-05, FR-06 | Chốt khi làm bản mẫu admin |
| **BR-07** | Mỗi kho có **một máy quét RFID cầm tay**; máy được gắn với kho để biết tem được quét ở đâu. | FR-07, FR-17 | note câu hỏi, kho BK.docx |
| **BR-08** | **Chỉ Super Admin** được nhập file shop + PIC + deal list. PIC chính và PIC phụ không nhập file. Deal list được nhập cùng lúc với danh sách shop và PIC. | FR-10 | Chốt với BA (24/11) |
| **BR-09** | Khi nhập file, dòng có cùng **Shop ID + Item ID** với dữ liệu đã có nhưng khác thông tin thì **ghi đè bằng dữ liệu file mới**; giá trị cũ ghi vào nhật ký. Mọi file gốc đều được lưu. *(Khoá chống trùng còn chờ chốt, xem ISS-01b.)* | FR-12 | Chốt với BA (24/11); note câu hỏi "giữ cả 2, ưu tiên cái mới" |
| **BR-10** | Khi file nhập có thay đổi kho hoặc PIC của shop, hệ thống tự cập nhật theo file. Super Admin vẫn được sửa tay sau khi nhập. | FR-12, FR-14 | Chốt với BA (24/11) |
| **BR-11** | PIC chính và PIC phụ của sản phẩm **lấy theo shop** (tra theo Shop ID), không nhập riêng cho từng sản phẩm. | FR-14, FR-15 | kho BK.docx |
| **BR-12** | Mỗi sản phẩm có cờ **"Cần trả brand"** (Có / Không). Cờ này quyết định cách xử lý khi hàng cận date hoặc lưu quá hạn: Có thì PIC chính phải liên hệ brand; Không thì PIC chính hoặc PIC phụ tự quyết thanh lý (chốt 15/12/2026). | FR-15, FR-37 | note câu hỏi |
| **BR-13** | **Một món hàng gắn đúng một mã EPC**, một EPC chỉ thuộc một món hàng (ngoại lệ: sản phẩm lớn hoặc nhóm hàng nhỏ dùng thẻ chung, xem BR-29). Một món hàng chỉ được **nhập kho một lần**; việc gắn EPC và tăng tồn phải cùng thành công hoặc cùng không thực hiện. | FR-17, FR-18, FR-24 | Ảnh luồng nhập kho, kho BK.docx |
| **BR-14** | Khi gán thẻ, thông tin của mẫu (tên, thương hiệu, shop, giá, ngành, đơn vị tính, PIC) được **tự điền**; người nhận chỉ nhập thông tin riêng của món hàng. | FR-18, FR-19 | kho BK.docx |
| **BR-15** | Hạn sử dụng và ngày **giờ** nhận là **bắt buộc** khi nhập món hàng (lưu cả giờ nhập, chốt 04/12). Hạn sau mở = ngày mở bao bì + PAO, do hệ thống tự tính. Mã vận đơn nhận không bắt buộc. | FR-19 | kho BK.docx, note câu hỏi |
| **BR-16** | Hàng brand gửi tới nhưng **không có trong deal list** vẫn được lưu: không dán tem, nhập tay vào Tồn kho lưu trữ theo số lượng, và báo Quản kho là "sản phẩm chưa rõ". **Hàng trả brand và hàng event** cũng nhập tay, không dán tem, để tiết kiệm tem. | FR-21 | note câu hỏi; recap demo 04/12 |
| **BR-17** | Hàng **cận date** khi hạn sử dụng còn **≤ 90 ngày** (cấu hình được). Cảnh báo **thời gian lưu kho** theo 3 mốc: **từ 3 tháng** cần xử lý (màu cam), **từ 9 tháng** cần thanh lý (màu đỏ), **từ 1 năm** tiếp tục cảnh báo cần thanh lý với món chưa xử lý (cấu hình được, tách riêng hàng cần trả brand và không cần trả brand). Hệ thống kiểm tra mỗi ngày và gửi thông báo đến tất cả tài khoản liên quan theo từng nhánh. | FR-09, FR-35, FR-36 | note câu hỏi; recap demo 04/12 *(ngưỡng cận date cần xác nhận, ISS-15)* |
| **BR-18** | Người mượn **không được giữ quá số món tối đa** và **không được mượn quá số ngày tối đa** theo cấu hình; chỉ mượn được hàng **đang có trong kho**. | FR-09, FR-29 | Syncore task QUNLKHOBK |
| **BR-19** | Quá hạn trả thì hệ thống cảnh báo PIC chính, PIC phụ của kho và Quản kho để đòi hàng. | FR-32 | user flow 9 |
| **BR-20** | **Xuất kho phải được PIC chính duyệt** trước khi PIC phụ soạn và xuất (áp dụng cho Live Mega, Live Daily, Event / Minigame). Người tạo yêu cầu không tự duyệt được. | FR-22, FR-23, FR-24, FR-27 | user flow 6, 7, 8 |
| **BR-21** | **Mọi thay đổi dữ liệu đều ghi nhật ký**: thời gian, người sửa, đối tượng, trường, giá trị cũ → mới. Đặc biệt bắt buộc khi PIC phụ sửa dữ liệu shop của PIC phụ khác. | FR-04, FR-15, FR-40 | Chốt với BA (24/11), note câu hỏi |
| **BR-22** | Lịch sử từng món hàng **chỉ thêm, không sửa, không xoá**. Mỗi lần di chuyển (kể cả chuyển giữa studio) là một dòng riêng. | FR-26, FR-39 | user flow 7 |
| **BR-23** | **Hàng gửi đi qua vận chuyển bắt buộc có mã vận đơn** (trả brand, event, gửi người mượn) và **bắt buộc ít nhất 1 ảnh "Hình ảnh gửi shipper"** trước khi giao cho vận chuyển; có thể thêm video. | FR-27, FR-31, FR-34 | note câu hỏi; recap demo 04/12 |
| **BR-24** | Yêu cầu mượn tự gửi tới kho của shop chứa sản phẩm; **ai cũng có quyền duyệt phiếu mượn**: Super Admin, Quản kho, PIC chính, PIC phụ (trong phạm vi kho mình xem được). | FR-29, FR-30 | recap demo 04/12 (thay quy tắc cũ "chỉ PIC chính duyệt") |
| **BR-25** | Món hàng rời kho hẳn (trả brand, thanh lý, event, tặng) phải có **lý do** chọn từ danh mục lý do rời kho. | FR-34, FR-37 | Bản test SampleFlow, user flow 10 |
| **BR-26** | **Mỗi phiên live có 3 người của 3 kho**; kho nào chỉ xuất hàng của kho đó. | FR-22, FR-24 | note câu hỏi |
| **BR-27** | Ngành hàng được chuẩn hoá theo **6 ngành của Shopee VN** (HB, Fashion, ELHA, FMCG, MKB, Lifestyle) với danh mục cấp 1 và cấp 2. | FR-08, FR-15 | PDF danh mục Shopee, Cấu trúc quản lý kho |
| **BR-29** | **Sản phẩm lớn dùng một thẻ RFID chung**; các sản phẩm con bên trong không dán thẻ, mã con do hệ thống tự sinh. Hàng nhỏ (ví dụ son) gom thành một nhóm (hộp, túi zip hoặc khay), dán một thẻ cho cả nhóm; các món bên trong quản lý theo số lượng, xem BR-33. Khi xuất: quét thẻ → hiện danh sách món con → chọn món cần xuất. Khi nhập lại: ghi tình trạng từng món con rồi mới nhập kho. | FR-18, FR-24, FR-25 | recap demo 04/12 |
| **BR-30** | Số lượng tồn kho **luôn cập nhật**: xuất thì trừ 1, nhận về kho thì cộng 1. Khi hàng về, hệ thống cho biết ngay số lượng có thay đổi so với lúc xuất hay không. | FR-25, FR-44 | recap demo 04/12 |
| **BR-31** | **Quà minigame không nhập kho BK.** | FR-27 | recap demo 04/12 (chốt ISS-10) |
| **BR-32** | Danh sách **mục đích sử dụng** khi nhập: Daily (Mass Live, Icon, Uppor) · SBE (phiên live độc quyền) · Mega (đầu, giữa, cuối tháng) · Minigame (xuất quà) · Trả brand · Event. *(Minigame đang mâu thuẫn với BR-31, xem ISS-20.)* | FR-19 | recap demo 04/12 |
| **BR-33** | **Thẻ chung (1 nhóm = 1 thẻ) quản lý theo số lượng.** Thẻ luôn ở lại nhóm; tồn kho đếm theo món, không đếm theo thẻ. (1) Khi xuất, lấy **đợt hết hạn sớm nhất trước**; hàng trả về giữ ngày nhập gốc. (2) **Nhóm hết hàng vẫn giữ thẻ**, số lượng về 0, để nhập bổ sung. (3) Mã món con = **mã sản phẩm + số thứ tự phân loại**, ví dụ `SP-0301-01`; cùng sản phẩm, cùng phân loại thì dùng chung mã. (4) **Mỗi nhóm chỉ chứa một sản phẩm** (chốt 16/12); nhập bổ sung phải đúng sản phẩm của nhóm. | FR-18, FR-24, FR-25, FR-44 | Chốt với BA (15/12) |
| **BR-28** | Từ deal list **chỉ lấy giá và model** (giá gốc, giá deal, Model ID, tên phân loại); không lấy thông tin quà tặng kèm, voucher, hoa hồng, review / ATC. | FR-10 | kho BK.docx |
