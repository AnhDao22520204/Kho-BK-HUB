"""Nội dung các sơ đồ BPMN của Kho BK. Vẽ bằng ve_bpmn.py.

be  : [(tên bể, [(mã làn, tên làn, số hàng)])]
nut : mã: (loại, làn, cột, hàng, chữ)
      S/SM/ST bắt đầu (thường, tin nhắn, hẹn giờ) · E kết thúc · IT/IM chờ giờ, chờ tin
      U người làm trên máy · M làm bằng tay · V hệ thống tự làm · SD gửi tin · C gọi quy trình khác
      X rẽ nhánh · EG chờ xem tin nào tới trước · N ghi chú
noi : (từ, tới, nhãn, cạnh ra + cạnh vào nếu muốn ép: R L T B)
"""
KHO = 'Kho BK'
PP = 'PIC phụ hoặc Quản kho'
HT = 'Hệ thống'

CHU_GIAI = [
    ('S', 'Bắt đầu', 'Vòng tròn viền mảnh.'), ('E', 'Kết thúc', 'Vòng tròn viền đậm.'),
    ('SM', 'Bắt đầu khi có tin', 'Ví dụ brand giao hàng tới.'), ('ST', 'Bắt đầu theo giờ', 'Ví dụ mỗi ngày một lần.'),
    ('U', 'Việc làm trên máy', 'Người dùng bấm, nhập, quét trên web hoặc máy quét.'), ('M', 'Việc làm bằng tay', 'Dán tem, soạn hàng, đóng gói.'),
    ('V', 'Hệ thống tự làm', 'Không ai phải bấm.'), ('SD', 'Gửi tin', 'Báo cho người ở bể khác.'),
    ('C', 'Gọi quy trình khác', 'Làm tiếp ở trang có số tương ứng.'), ('N', 'Ghi chú', 'Quy tắc, hoặc chỗ còn chờ chốt.'),
    ('X', 'Rẽ nhánh', 'Chỉ đi một đường, theo câu trả lời.'), ('EG', 'Chờ tin', 'Tin nào tới trước thì đi đường đó.'),
    ('->', 'Bước tiếp theo', 'Trong cùng một bể.'), ('-->', 'Tin nhắn hoặc hàng đưa qua bể khác', 'Ví dụ kho gửi hàng cho brand.'),
]

TRANG = [
 dict(ma='00-tong-quan', ten='0. Tổng quan các quy trình', be=[
    (KHO, [('a', 'Chuẩn bị', 1), ('b', 'Dùng hàng', 4), ('c', 'Theo dõi', 2)])],
  nut=dict(
    s=('S', 'a', 0, 0, 'Bắt đầu dùng hệ thống'), c1=('C', 'a', 1, 0, '1. Thiết lập ban đầu'), c2=('C', 'a', 2, 0, '2. Nhập file shop, PIC, deal list'),
    c3=('C', 'a', 3, 0, '3. Nhận hàng và nhập kho'),
    x=('X', 'b', 3, 1.5, 'Hàng dùng vào việc gì?'),
    c4=('C', 'b', 4.4, 0, '4. Xuất hàng đi live'), c5=('C', 'b', 5.6, 0, '5. Sau live: chuyển studio, về kho'),
    c7=('C', 'b', 4.4, 1, '7. Cho KOL mượn'), c6=('C', 'b', 4.4, 2, '6. Xuất cho Event'), c8=('C', 'b', 4.4, 3, '8. Trả hàng về brand'),
    e1=('E', 'b', 7, .5, 'Hàng về lại kho'), e2=('E', 'b', 7, 2.5, 'Hàng rời kho'),
    t=('ST', 'c', 0, 0, 'Mỗi ngày'), c9=('C', 'c', 1, 0, '9. Hàng cận date, lưu kho lâu'), x9=('X', 'c', 2, 0, 'Trả brand hay thanh lý?'), e9=('E', 'c', 3.2, 0, 'Đã thanh lý'),
    s10=('S', 'c', 0, 1, 'Đến đợt kiểm kê'), c10=('C', 'c', 1, 1, '10. Kiểm kê'), x10=('X', 'c', 2, 1, 'Có món mất, hỏng?'), c11=('C', 'c', 3.2, 1, '11. Xử lý món có vấn đề'), e11=('E', 'c', 4.4, 1, 'Xong')),
  noi=[('s','c1'),('c1','c2'),('c2','c3'),('c3','x'),('x','c4','Đi live','TL'),('x','c7','Cho mượn','RL'),('x','c6','Event','RL'),('x','c8','Trả brand','BL'),('c4','c5'),
    ('c5','e1'),('c7','e1'),('c6','e2'),('c8','e2'),('t','c9'),('c9','x9'),('x9','e9','Thanh lý'),('x9','c8','Trả brand','TB'),
    ('s10','c10'),('c10','x10'),('x10','c11','Có'),('c11','e11'),('x10','e11','Không','BB')]),

 dict(ma='01-thiet-lap', ten='1. Thiết lập ban đầu', be=[(KHO, [('a', 'Super Admin', 2), ('h', HT, 2)])],
  nut=dict(
    s=('S','a',0,0,'Bắt đầu dùng hệ thống'), a1=('U','a',1,0,'Tạo kho: tòa, tầng, tên kho'), a2=('U','a',2,0,'Khai báo khu nhận hàng ở Trệt và studio ST2, ST3, ST5'),
    a3=('U','a',3,0,'Tạo tài khoản: Quản kho, PIC chính, PIC phụ'), a4=('U','a',4,0,'Gắn PIC chính và PIC phụ cho từng kho'),
    x1=('X','h',4,.5,'Kho đã có PIC chính?'), h1=('V','h',3,.5,'Từ chối, báo kho đã có PIC chính'), a5=('U','a',3,1,'Gỡ PIC chính cũ'),
    a6=('U','a',5,0,'Đăng ký máy quét cho từng kho'), a7=('U','a',6,0,'Điền danh mục: ngành, đơn vị tính, mục đích, tình trạng, lý do'),
    a8=('U','a',7,0,'Đặt cấu hình: cận date, lưu kho, giới hạn mượn'), x2=('X','h',7,.5,'Số nhập lớn hơn 0?'), h2=('V','h',6,.5,'Báo lỗi, không lưu'),
    h3=('V','h',8,.5,'Lưu cấu hình, ghi nhật ký'), z=('E','h',9,.5,'Sẵn sàng nhập dữ liệu'),
    n1=('N','a',1,1,'Phải có kho trước thì mới gắn được người.'), n2=('N','a',5,1,'Mỗi kho đúng 1 PIC chính, nhiều PIC phụ, 1 máy quét.')),
  noi=[('s','a1'),('a1','a2'),('a2','a3'),('a3','a4'),('a4','x1','','BT'),('x1','h1','Có','LR'),('h1','a5','','TB'),('a5','a4','','RL'),('x1','a6','Không'),('a6','a7'),('a7','a8'),('a8','x2','','BT'),
    ('x2','h2','Không','LR'),('h2','a8','','TL'),('x2','h3','Có'),('h3','z'),('a1','n1'),('a6','n2')]),

 dict(ma='02-nhap-file', ten='2. Nhập file shop, PIC và deal list', be=[(KHO, [('a', 'Super Admin', 2), ('h', HT, 2)])],
  nut=dict(
    s=('S','a',0,0,'Có file cho phiên live'), a1=('U','a',1,0,'Chọn phiên live, tải file .xlsx hoặc .csv'), h1=('V','h',1,0,'Lưu file gốc, kiểm tra các cột'),
    x1=('X','h',2,0,'File đúng mẫu?'), h2=('V','h',2,1,'Báo lỗi ngay, không đọc tiếp'), h3=('V','h',3,0,'Đọc và kiểm tra từng dòng'),
    x2=('X','h',4,0,'Có dòng lỗi?'), h4=('V','h',4,1,'Liệt kê dòng lỗi, chưa cho xác nhận'), a2=('U','a',3,1,'Sửa file'),
    h5=('V','h',5,0,'Xem trước: tạo mới, ghi đè, không đổi'), a3=('U','a',5,0,'Kiểm tra kết quả'), x3=('X','a',6,0,'Đồng ý?'), z1=('E','a',6,1,'Bỏ, không ghi gì'),
    h6=('V','h',7,0,'Ghi shop, sản phẩm, PIC; ghi nhật ký'), a4=('U','a',7,0,'Gắn PIC chính cho shop còn thiếu'), a5=('U','a',8,0,'Bổ sung sản phẩm, đánh dấu Cần trả brand'), z=('E','a',9,0,'Đã có shop và sản phẩm'),
    n1=('N','h',5.6,1,'Trùng mã canonical thì ghi đè. Để trống mã vẫn nhập được.'), n2=('N','a',9,1,'Lúc này kho chưa có món hàng nào.')),
  noi=[('s','a1'),('a1','h1','','BT'),('h1','x1'),('x1','h2','Không','BT'),('x1','h3','Có'),('h3','x2'),('x2','h4','Có','BT'),('x2','h5','Không'),('h2','a2','','RB'),('h4','a2','','LB'),('a2','a1','','LB'),
    ('h5','a3','','TB'),('a3','x3'),('x3','z1','Không','BT'),('x3','h6','Có'),('h6','a4','','TB'),('a4','a5'),('a5','z'),('h5','n1'),('z','n2')]),

 dict(ma='03-nhap-kho', ten='3. Nhận hàng và nhập kho', be=[
    ('Brand', [('br', 'Brand', 1)]), (KHO, [('a', 'Người nhận hàng (PIC phụ, PIC chính, Quản kho)', 3), ('q', 'Quản kho', 1), ('h', HT, 1)])],
  nut=dict(
    bs=('S','br',0,0,'Có phiên live'), b1=('M','br',1,0,'Giao hàng về tầng Trệt'), bz=('E','br',2,0,'Đã giao'),
    s=('SM','a',1,0,'Hàng tới'), a1=('M','a',2,0,'Đối chiếu hàng với deal list'), x1=('X','a',3,0,'Có trong deal list?'),
    x2=('X','a',3,2,'Hệ thống đã có sản phẩm?'), q1=('U','q',3,0,'Tạo sản phẩm mới'),
    x3=('X','a',4,0,'Chọn cách gắn thẻ'), a2=('M','a',5,0,'Thẻ riêng: dán mỗi món một tem'), a3=('M','a',5,1,'Thẻ chung: gom thành nhóm, dán một thẻ'), a4=('U','a',5,2,'Không thẻ: chọn sản phẩm, nhập số lượng'),
    a5=('U','a',6,0,'Quét tem, chụp ảnh'), h1=('V','h',6,0,'Kiểm tra tem'), x4=('X','h',7,0,'Tem dùng được?'), a6=('M','a',7,1,'Đổi tem khác'),
    a7=('U','a',8,0,'Chọn sản phẩm, hệ thống tự điền thông tin mẫu'), a8=('U','a',9,0,'Nhập hạn dùng, giờ nhận, tình trạng, mục đích'),
    x5=('X','h',9,0,'Đủ ô bắt buộc?'), h2=('V','h',10,0,'Tạo món Trong kho, cộng tồn, ghi lịch sử'), z=('E','h',11,0,'Đã nhập kho'),
    n1=('N','a',1,2,'Hàng event và hàng trả brand cũng đi đường Không thẻ.'), n2=('N','a',10,0,'Bắt buộc: hạn dùng, ngày giờ nhận. Hàng hỏng phải ghi chú.'), n3=('N','a',8,1,'Thẻ chung: nhập thêm phân loại và số lượng trong nhóm.')),
  noi=[('bs','b1'),('b1','bz'),('b1','s','Hàng','BT'),('s','a1'),('a1','x1'),('x1','x3','Có'),('x1','x2','Không'),('x2','a4','Có'),('x2','q1','Chưa','BT'),('q1','a4','','RB'),
    ('x3','a2','Riêng'),('x3','a3','Chung','BL'),('x3','a4','Không thẻ','BL'),('a2','a5'),('a3','a5'),('a5','h1','','BT'),('h1','x4'),('x4','a6','Không','TB'),('a6','a5'),('x4','a7','Có'),
    ('a7','a8'),('a8','x5','','BT'),('a4','a8'),('x5','a8','Chưa','LB'),('x5','h2','Đủ'),('h2','z'),('x2','n1'),('a8','n2'),('a7','n3')]),

 dict(ma='04-xuat-live', ten='4. Xuất hàng đi live (Mega và Daily)', be=[(KHO, [('c', 'PIC chính', 2), ('a', PP, 2), ('h', HT, 1)])],
  nut=dict(
    s=('S','a',0,0,'Có lịch live'), a1=('U','a',1,0,'Tạo yêu cầu: phiên live, studio, sản phẩm, số lượng'), h1=('V','h',2,0,'Báo PIC chính, kèm số đang còn trong kho'),
    c1=('U','c',2,0,'Xem yêu cầu'), x1=('X','c',3,0,'Duyệt?'), c2=('U','c',3,1,'Từ chối, ghi lý do'), a2=('U','a',3,0,'Sửa yêu cầu'),
    a3=('M','a',4,0,'Soạn hàng theo yêu cầu'), a4=('U','a',5,0,'Quét tem từng món, hoặc quét thẻ nhóm rồi chọn món'), h2=('V','h',5,0,'Đối chiếu với yêu cầu'),
    x2=('X','h',6,0,'Món hợp lệ?'), a5=('M','a',6,1,'Bỏ món đó ra, lấy món khác'), x3=('X','a',7,0,'Đã quét hết?'), a6=('U','a',8,0,'Chọn mục đích và studio, xác nhận xuất'),
    h3=('V','h',8,0,'Đổi vị trí sang studio, trừ tồn, ghi lịch sử'), z=('E','h',9,0,'Hàng ở studio'),
    n1=('N','c',4.2,1,'Bản đang chạy chưa có bước duyệt này: bấm Mang ra là xuất luôn.'), n2=('N','c',1,1,'Thiếu hàng thì cảnh báo. Duyệt một phần: chờ chốt (ISS-08).'),
    n3=('N','a',9,0,'Quét thiếu thì xuất theo số đã quét, ghi lại phần thiếu.'), n4=('N','c',7,1,'Không hợp lệ: ngoài yêu cầu, không ở trong kho, hết hạn.')),
  noi=[('s','a1'),('a1','h1','','BL'),('h1','c1','','TB'),('c1','x1'),('x1','c2','Từ chối','BT'),('c2','a2','','BT'),('a2','h1','','BR'),('x1','a3','Duyệt','RT'),('a3','a4'),('a4','h2','','BT'),('h2','x2'),
    ('x2','a5','Không','TB'),('a5','a4','','LB'),('x2','x3','Có','RB'),('x3','a4','Chưa','TT'),('x3','a6','Rồi'),('a6','h3','','BT'),('h3','z'),('x1','n1','','RT'),('c1','n2'),('a6','n3'),('a5','n4')]),

 dict(ma='05-sau-live', ten='5. Sau live: chuyển studio, về kho, trả brand', be=[(KHO, [('a', PP, 3), ('h', HT, 2)])],
  nut=dict(
    s=('S','a',0,1,'Live xong'), x1=('X','a',1,1,'Hàng đi đâu tiếp?'),
    a1=('U','a',2,0,'Quét tem, chọn studio mới'), h1=('V','h',2,0,'Đổi vị trí, thêm một dòng lịch sử'), z1=('E','h',3,0,'Ở studio mới'),
    a2=('M','a',3,1,'Mang hàng về kho'), a3=('U','a',4,1,'Quét tem nhận lại'), x2=('X','a',5,1,'Món đã dùng?'), a4=('U','a',6,0,'Ghi chú đã dùng, ngày mở, thời hạn sau mở'),
    a5=('U','a',7,1,'Chọn tình trạng, xác nhận nhập lại kho'), h2=('V','h',7,0,'Cộng tồn, vị trí về kho, ghi lịch sử'), x3=('X','h',8,0,'Về đủ số đã mang đi?'), z2=('E','h',9,0,'Đã về kho đủ'),
    h3=('V','h',8,1,'Giữ món thiếu ở Tại studio, đưa vào danh sách cần kiểm tra'), c2=('C','h',9,1,'11. Xử lý món có vấn đề'), z3=('E','h',10,1,'Đã xử lý'),
    c1=('C','a',3,2,'8. Trả hàng về brand'), z4=('E','a',4,2,'Đã trả brand'),
    n1=('N','a',5.4,2,'Gửi thẳng từ studio: chờ chốt (ISS-06). Hiện phải mang về kho trước.'), n2=('N','a',3.4,0,'Chuyển studio không cần về kho, tồn kho không đổi.')),
  noi=[('s','x1'),('x1','a1','Live tiếp chỗ khác','TL'),('x1','a2','Về kho'),('x1','c1','Trả brand','BL'),('a1','h1','','BT'),('h1','z1'),('a2','a3'),('a3','x2'),('x2','a4','Đã dùng','TL'),('x2','a5','Chưa'),('a4','a5'),
    ('a5','h2','','BT'),('h2','x3'),('x3','z2','Đủ'),('x3','h3','Thiếu','BT'),('h3','c2'),('c2','z3'),('c1','z4'),('c1','n1','','BB'),('a1','n2','','RL')]),

 dict(ma='06-event', ten='6. Xuất hàng cho Event', be=[
    (KHO, [('c', 'PIC chính', 1), ('a', PP, 2), ('h', HT, 1)]), ('Team Event', [('t', 'Team Event', 1)])],
  nut=dict(
    s=('S','a',0,0,'Event cần hàng'), a1=('U','a',1,0,'Tạo yêu cầu xuất cho Event'), c1=('U','c',2,0,'Xem yêu cầu'), x1=('X','c',3,0,'Duyệt?'), a2=('U','a',2,1,'Sửa theo lý do từ chối'),
    a3=('M','a',4,0,'Soạn hàng'), a4=('U','a',5,0,'Quét tem, hoặc chọn theo sản phẩm nếu không thẻ'), a5=('U','a',6,0,'Tạo phiếu gửi, chụp ảnh gói hàng, nhập mã vận đơn'),
    x2=('X','h',6,0,'Đủ ảnh và mã vận đơn?'), a6=('M','a',7,0,'Đưa hàng cho bên vận chuyển'), h1=('V','h',8,0,'Trừ tồn, ghi lý do Event'), x3=('X','h',9,0,'Giao được không?'), z1=('E','h',10,0,'Hàng rời kho'),
    a7=('U','a',9,0,'Quét nhận lại hàng quay về'), h2=('V','a',10,0,'Đưa món về Trong kho'), z2=('E','a',11,0,'Hàng về kho'),
    ts=('SM','t',7,0,'Hàng tới'), t1=('M','t',8,0,'Nhận hàng, dùng cho Event'), tz=('E','t',9,0,'Xong'),
    n1=('N','c',0.6,0,'Hàng Event đã nhập kho trước (quy trình 3). Quà minigame không nhập kho BK.'), n2=('N','a',4.5,1,'Bản đang chạy chưa bắt buộc mã vận đơn, chỉ bắt buộc ảnh.')),
  noi=[('s','a1'),('a1','c1','','TL'),('c1','x1'),('x1','a2','Từ chối','BR'),('a2','c1','','TB'),('x1','a3','Duyệt','RT'),('a3','a4'),('a4','a5'),('a5','x2','','BT'),('x2','a5','Chưa','LL'),('x2','a6','Đủ'),
    ('a6','h1'),('h1','x3'),('x3','z1','Được'),('x3','a7','Không, hoàn về','TB'),('a7','h2'),('h2','z2'),('a6','ts','Hàng','BT'),('ts','t1'),('t1','tz'),('a1','n1','','TB'),('a5','n2','','LR')]),

 dict(ma='07-cho-muon', ten='7. Cho KOL mượn hàng', be=[
    ('Người mượn', [('k', 'KOL, KOC, host, team social', 2)]), (KHO, [('d', 'Người duyệt (vai nào của kho cũng được)', 1), ('a', PP, 2), ('h', HT, 2)])],
  nut=dict(
    ks=('S','k',0,0,'Cần mượn hàng'), k1=('U','k',1,0,'Mở link mượn riêng'), k2=('U','k',2,0,'Chọn sản phẩm, số lượng, mục đích, ngày trả'), k3=('SD','k',3,0,'Gửi yêu cầu'), kg=('EG','k',4,0,'Chờ kho trả lời'),
    ki=('IM','k',5,1,'Không mượn được'), kz1=('E','k',6,1,'Không mượn'), km=('IM','k',7,0,'Hàng tới tay'), k4=('U','k',8,0,'Ký nhận trên link'), kt=('IT','k',9,0,'Tới ngày trả'), k5=('M','k',10,0,'Trả hàng cho kho'), kz=('E','k',11,0,'Đã trả'),
    s=('SM','h',2,0,'Có yêu cầu'), h1=('V','h',3,0,'Kiểm tra tồn kho và giới hạn mượn'), x1=('X','h',4,0,'Hợp lệ?'), h2=('SD','h',4,1,'Báo lý do, không nhận yêu cầu'), z1=('E','h',5,1,'Không tạo phiếu'),
    d1=('U','d',4,0,'Xem yêu cầu'), x2=('X','d',5,0,'Duyệt?'), d2=('SD','d',6,0,'Từ chối, ghi lý do'), z2=('E','d',7,0,'Từ chối'),
    a1=('M','a',5,0,'Soạn hàng, quét tem'), x3=('X','a',6,0,'Người mượn ở xa?'), a2=('U','a',7,0,'Bàn giao tận tay, chụp ảnh món'), a3=('U','a',7,1,'Gửi hàng: ảnh gói hàng, mã vận đơn'),
    h3=('V','h',8,0,'Phiếu sang Đang mượn, trừ tồn, nhắc trước hạn'), x4=('X','h',9,0,'Quá hạn chưa trả?'), h4=('V','h',9,1,'Cảnh báo PIC và Quản kho'), a4=('M','a',9,1,'Liên hệ đòi hàng'),
    a5=('U','a',10,0,'Quét nhận lại, ghi tình trạng, chụp ảnh'), x5=('X','a',11,0,'Hàng còn dùng được?'), h5=('V','h',11,0,'Cộng tồn, phiếu sang Đã trả'), z3=('E','h',12,0,'Hàng về kho'),
    a6=('U','a',12,0,'Ghi hỏng hoặc mất vào hồ sơ người mượn'), z4=('E','a',13,0,'Không về kho'),
    n1=('N','h',6.2,1,'Giới hạn: số món giữ cùng lúc và số ngày mượn tối đa.'), n2=('N','a',12,1,'Bồi thường khi mất, hỏng: chờ chốt (ISS-12).'), n3=('N','k',1,1,'Link chưa có hàng thì kho tạo yêu cầu giúp trong Khoản mượn.')),
  noi=[('ks','k1'),('k1','k2'),('k2','k3'),('k3','kg'),('kg','ki','','BL'),('ki','kz1'),('kg','km'),('km','k4'),('k4','kt'),('kt','k5'),('k5','kz'),
    ('k3','s','Yêu cầu','BT'),('s','h1'),('h1','x1'),('x1','h2','Không','BT'),('h2','z1'),('x1','d1','Có','TB'),('d1','x2'),('x2','d2','Không'),('d2','z2'),('x2','a1','Duyệt','BT'),
    ('a1','x3'),('x3','a2','Không'),('x3','a3','Có','BL'),('a2','h3'),('a3','h3'),('h3','x4'),('x4','h4','Rồi','BT'),('h4','a4','','LL'),('a4','a5','','RB'),('x4','a5','Chưa, đã trả'),('a5','x5'),('x5','h5','Có','BT'),('h5','z3'),
    ('x5','a6','Không'),('a6','z4'),('d2','ki','Lý do','TB'),('a2','km','Hàng','TB'),('k5','a5','Hàng','BT'),('x1','n1','','BT'),('a6','n2'),('k1','n3')]),

 dict(ma='08-tra-brand', ten='8. Trả hàng về brand', be=[
    (KHO, [('c', 'PIC chính', 1), ('a', PP, 2), ('h', HT, 1)]), ('Brand', [('t', 'Brand', 1)])],
  nut=dict(
    s=('S','c',0,0,'Brand cần nhận lại hàng'), c1=('U','c',1,0,'Quyết định trả món nào'), x1=('X','a',1,0,'Món đang ở trong kho?'), c5=('C','a',1,1,'5. Mang hàng về kho'),
    a1=('U','a',2,0,'Tạo phiếu vận chuyển, lý do Trả brand'), a2=('U','a',3,0,'Quét tem, hoặc chọn theo sản phẩm nếu không thẻ'), h1=('V','h',3,0,'Phiếu Đang chuẩn bị, món Chờ xuất kho'),
    a3=('M','a',4,0,'Đóng gói, chụp ảnh gói hàng'), a4=('U','a',5,0,'Nhập mã vận đơn, bấm Giao cho vận chuyển'), x2=('X','h',5,0,'Đủ ảnh và mã vận đơn?'),
    h2=('V','h',6,0,'Phiếu Đã gửi, trừ tồn'), a5=('M','a',6,0,'Đưa hàng cho bên vận chuyển'), x3=('X','a',7,0,'Giao được không?'), h3=('V','h',8,0,'Phiếu Đã giao, món Đã trả brand'), z=('E','h',9,0,'Hàng rời kho'),
    a6=('U','a',8,1,'Quét nhận lại hàng quay về'), h4=('V','a',9,1,'Món về Trong kho'), z2=('E','a',10,1,'Hàng về kho'),
    ts=('SM','t',6,0,'Hàng tới'), t1=('M','t',7,0,'Nhận hàng, ký nhận'), tz=('E','t',8,0,'Xong'),
    n1=('N','c',5,0,'Tối thiểu 1 ảnh gửi shipper. Bản đang chạy chưa bắt buộc mã vận đơn.'), n2=('N','a',3,1,'Đang chuẩn bị thì huỷ được. Đã gửi rồi thì không huỷ được.')),
  noi=[('s','c1'),('c1','x1','','BT'),('x1','c5','Không','BT'),('c5','a1','','RB'),('x1','a1','Có'),('a1','a2'),('a2','h1','','BT'),('h1','a3'),('a3','a4'),('a4','x2','','BT'),('x2','a4','Chưa','LL'),('x2','h2','Đủ'),('h2','a5','','TB'),
    ('a5','x3'),('x3','h3','Được','RT'),('h3','z'),('x3','a6','Không','BL'),('a6','h4'),('h4','z2'),('a5','ts','Hàng'),('ts','t1'),('t1','tz'),('a4','n1','','TB'),('a2','n2','','BT')]),

 dict(ma='09-can-date', ten='9. Hàng cận date và lưu kho lâu', be=[
    (KHO, [('h', HT, 1), ('q', 'Quản kho', 1), ('c', 'PIC chính (thanh lý: PIC phụ cũng quyết được)', 2)]), ('Brand', [('t', 'Brand', 1)])],
  nut=dict(
    s=('ST','h',0,0,'Mỗi ngày'), h1=('V','h',1,0,'Tìm hàng cận date và hàng lưu kho lâu'), x1=('X','h',2,0,'Có món nào không?'), z0=('E','h',2.9,0,'Không có gì'),
    h2=('V','q',2,0,'Gửi thông báo cho PIC và Quản kho'), q1=('U','q',3,0,'Báo PIC chính của kho có hàng'), c1=('U','c',3,0,'Xem món bị cảnh báo'), x2=('X','c',4,0,'Sản phẩm cần trả brand?'),
    c2=('SD','c',4,1,'Liên hệ brand'), im=('IM','c',5,1,'Brand trả lời'), x3=('X','c',6,1,'Brand muốn gì?'), c8=('C','c',7,1,'8. Trả hàng về brand'), z1=('E','c',8,1,'Đã trả brand'),
    c3=('U','c',6,0,'Quyết định thanh lý'), h3=('V','h',7,0,'Ghi lý do Thanh lý, trừ tồn, ghi lịch sử'), z2=('E','h',8,0,'Hàng rời kho'),
    ts=('SM','t',4,0,'Kho hỏi'), t1=('U','t',4.7,0,'Xem xét'), t2=('SD','t',5.6,0,'Trả lời kho'), tz=('E','t',6.5,0,'Xong'),
    n1=('N','h',4.2,0,'Cận date: còn 90 ngày trở xuống.'), n2=('N','q',0.8,0,'Lưu kho: 3 tháng cam, 9 tháng đỏ, 1 năm nhắc lại.'), n3=('N','c',2,1,'Brand chưa trả lời: ghi ngày liên hệ, món vẫn nằm trong cảnh báo.')),
  noi=[('s','h1'),('h1','x1'),('x1','z0','Không'),('x1','h2','Có','BT'),('h2','q1'),('q1','c1','','BT'),('c1','x2'),('x2','c3','Không'),('x2','c2','Có','BT'),('c2','im'),('im','x3'),('x3','c8','Nhận lại'),('c8','z1'),('x3','c3','Thanh lý','TB'),
    ('c3','h3'),('h3','z2'),('c2','ts','Câu hỏi','BT'),('ts','t1'),('t1','t2'),('t2','tz'),('t2','im','Trả lời','TB'),('h1','n2','','BT'),('q1','n1'),('c2','n3','','LR')]),

 dict(ma='10-kiem-ke', ten='10. Kiểm kê (tham khảo, chưa chốt tần suất)', be=[(KHO, [('a', 'Người kiểm: PIC chính, PIC phụ, Quản kho', 3), ('h', HT, 1)])],
  nut=dict(
    s=('S','a',0,0,'Đến đợt kiểm kê'), a1=('U','a',1,0,'Mở đợt kiểm kê cho một kho'), a2=('U','a',2,0,'Quét toàn bộ hàng trong kho'), h1=('V','h',2,0,'So với dữ liệu: thiếu, thừa, tem lạ'), x1=('X','h',3,0,'Có chênh lệch?'),
    x2=('X','a',4,1,'Chênh lệch gì?'), a3=('M','a',5,0,'Món thiếu: tìm lại tận nơi'), x3=('X','a',6,0,'Tìm thấy?'), a4=('U','a',7,0,'Báo thất lạc'),
    a5=('U','a',6,1,'Món thừa: sửa lại vị trí, trạng thái'), a6=('U','a',6,2,'Tem lạ: gắn vào sản phẩm hoặc bỏ qua'),
    h2=('V','h',8,0,'Ghi phiếu điều chỉnh, ghi lịch sử'), x4=('X','h',9,0,'Còn chênh lệch?'), a7=('U','a',10,0,'Chốt đợt kiểm kê'), z=('E','a',11,0,'Xong'),
    n1=('N','a',8.6,0,'Không quét thấy chưa chắc là mất: có thể bị che hoặc để sai chỗ.')),
  noi=[('s','a1'),('a1','a2'),('a2','h1','','BT'),('h1','x1'),('x1','x2','Có','TL'),('x1','a7','Không','BR'),('x2','a3','Thiếu','TL'),('x2','a5','Thừa'),('x2','a6','Tem lạ','BL'),('a3','x3'),('x3','a4','Không'),('x3','h2','Có','BT'),
    ('a4','h2','','BT'),('a5','h2'),('a6','h2','','RL'),('h2','x4'),('x4','x2','Còn','BB'),('x4','a7','Hết','RB'),('a7','z'),('a4','n1')]),

 dict(ma='11-mon-co-van-de', ten='11. Xử lý món có vấn đề', be=[(KHO, [('a', 'Người dùng kho (cả 4 vai)', 4), ('h', HT, 1)])],
  nut=dict(
    s=('S','a',0,1.5,'Món bị mất, hỏng hoặc nhập nhầm'), a0=('U','a',1,1.5,'Tìm món ở Đơn vị hoặc Tra cứu'), x=('X','a',2,1.5,'Chuyện gì xảy ra?'),
    a1=('U','a',3.4,0,'Bấm Báo thất lạc'), h1=('V','a',4.4,0,'Món thành Thất lạc, không tính tồn'), x1=('X','a',5.4,0,'Sau đó tìm thấy?'), a2=('U','a',6.6,0,'Bấm Báo đã tìm thấy'), z1=('E','a',5.4,1,'Vẫn thất lạc'),
    x2=('X','a',3.4,1,'Đang ở trong kho?'), c5=('C','a',4.4,1,'5. Mang hàng về kho'), a3=('U','a',4.4,2,'Bấm Tiêu hủy, ghi lý do nếu muốn'),
    a4=('U','a',3.4,3,'Bấm Gỡ'), a5=('U','a',2,3,'Bấm Trả về kho'),
    h3=('V','h',5.4,0,'Trừ tồn, món Đã tiêu hủy'), z3=('E','h',6.6,0,'Không lấy lại được'), h4=('V','h',3.4,0,'Bỏ món, mã thẻ dùng lại được'), z4=('E','h',4.4,0,'Như chưa nhập'),
    h5=('V','h',7.8,0,'Món về Trong kho, cộng tồn'), z5=('E','h',8.8,0,'Trong kho'),
    n1=('N','a',6.6,1.6,'Tiêu hủy không cần ai duyệt, lý do không bắt buộc.'), n2=('N','a',0.6,3,'Gỡ: coi như chưa nhập. Tiêu hủy: có nhập rồi bỏ đi.')),
  noi=[('s','a0'),('a0','x'),('x','a1','Không tìm thấy','TL'),('x','x2','Hỏng, hết hạn'),('x','a4','Nhập nhầm','BL'),('x','a5','Về rồi, quên ghi','BT'),('a1','h1'),('h1','x1'),('x1','a2','Có'),('x1','z1','Không','BT'),('a2','h5'),
    ('x2','c5','Không'),('c5','a3','','BT'),('x2','a3','Có','BL'),('a3','h3'),('h3','z3'),('a4','h4','','BT'),('h4','z4'),('a5','h5','','BB'),('h5','z5'),('a3','n1'),('a5','n2','','LR')]),
]
