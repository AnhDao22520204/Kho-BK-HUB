# -*- coding: utf-8 -*-
"""
Lời văn dễ hiểu cho việc trên Syncore Hub. hub.py dùng khi tạo việc mới.

  python tools/staging/viec_hub.py 31 32      cập nhật lại tiêu đề và mô tả các việc này theo VIEC
  python tools/staging/viec_hub.py --xem 31   chỉ in ra

Cách viết: như kể cho người chưa biết gì về hệ thống. Không dùng mã quy tắc (FR, BR, G…), không dùng đường dẫn
làm tiêu đề. Luôn có ví dụ bằng tình huống thật. Một việc chỉ nói một lỗi.
"""
import html, re, sys

PHAN = ('Vấn đề', 'Ví dụ', 'Vì sao cần sửa', 'Nên sửa thế nào', 'Cách thử lại')

# mã test: (tiêu đề, Vấn đề, Ví dụ, Vì sao cần sửa, Nên sửa thế nào, Cách thử lại). Danh sách = các bước đánh số.
VIEC = {
    'PC-71': ('Form gắn thẻ: Hạn sử dụng không bắt buộc nữa',
        'Form gắn thẻ trên web đang bắt buộc ô Hạn sử dụng. Để trống thì không lưu được, cả 3 cách Thẻ riêng, Thẻ chung và Không thẻ. Ngày 30/12/2026 đã chốt: ô này không bắt buộc.',
        'Nhận 1 đôi giày Skechers. Giày không có hạn sử dụng, nhưng form vẫn đòi nhập nên nhân viên phải gõ đại một ngày.',
        'Nhiều món không in hạn, như giày, phụ kiện. Bắt nhập thì ra ngày giả, cảnh báo sắp hết hạn bị sai theo.',
        ['Bỏ dấu * và bỏ chặn ở ô Hạn sử dụng, cho cả 3 cách gắn thẻ và form Sửa thông tin.', 'Thẻ chung: từng dòng cũng được để trống hạn.',
         'Máy chủ cũng phải nhận món không có hạn, không chỉ sửa ở giao diện.', 'Món không có hạn thì ghi dấu gạch ở cột HSD và không đưa vào Sắp hết hạn. Nếu có ngày mở và thời hạn sau mở thì vẫn cảnh báo theo hạn sau mở.'],
        ['Vào Đơn vị, bấm Gắn thẻ, chọn Thẻ riêng, chọn sản phẩm TEST-AUTO và khu vực, để trống Hạn sử dụng rồi lưu: phải lưu được.',
         'Làm lại với Không thẻ.', 'Chọn Thẻ chung, nhập 2 dòng, 1 dòng có hạn, 1 dòng để trống: phải lưu được cả nhóm.', 'Mở trang Sắp hết hạn: không có món để trống hạn.']),
    'TN-26': ('Gắn thẻ trên web: thẻ đang chờ bị điền sẵn sản phẩm của nhóm vừa lưu',
        'App gửi một thẻ mới lên web, thẻ đó đang chờ nhập thông tin. Trong lúc đó, trên web nhập và lưu một nhóm khác. Mở lại thẻ đang chờ thì form đã điền sẵn sản phẩm, ngày giờ nhận của nhóm vừa lưu, và ghi là thông tin nhập trên máy quét. Đã gặp 2 lần, ngày 28/12 và 30/12.',
        'Nhân viên quét thẻ của một chai dầu gội rồi bấm Gửi. Trước khi nhập chai đó, họ lên web nhập thêm 2 cây son vào hộp son cũ. Quay lại thẻ của chai dầu gội thì form ghi sẵn là son.',
        'Nhân viên tưởng máy quét đã điền đúng nên bấm lưu luôn. Chai dầu gội bị ghi thành son, tồn kho sai cả hai sản phẩm.',
        ['Lưu nhóm hoặc món này trên web không được đổi thông tin của thẻ khác đang chờ.', 'Thẻ đang chờ chỉ điền sẵn những gì người quét đã nhập cho chính thẻ đó, không có thì để trống.'],
        ['Mở app, vào Gắn thẻ, nhập 1 mã thẻ mới rồi bấm Gửi, không chọn sản phẩm.', 'Trên web, nhập bổ sung 2 món vào một nhóm TEST-AUTO đang có rồi lưu.',
         'Vào Đơn vị, bấm Gắn thẻ để mở thẻ đang chờ: ô sản phẩm phải để trống, không phải sản phẩm của nhóm vừa lưu.']),
    'TN-25': ('Thẻ chung: món vừa bị người khác lấy mất thì báo lỗi tiếng Anh khó hiểu',
        'Hai người cùng mở form mang món cuối cùng của một loại ra studio. Người bấm trước lấy được, tồn kho đúng. Người bấm sau bị chặn, như vậy là đúng. Nhưng dòng món đó biến mất khỏi form và câu báo là "Yêu cầu không hợp lệ. (Scan at least one unit) VALIDATION_ERROR". Nút vẫn ghi "Mang ra 1 món".',
        'Hộp son còn 1 cây đỏ. Hai nhân viên cùng chọn cây đỏ, người thứ nhất bấm trước. Người thứ hai bấm thì chỉ thấy câu tiếng Anh, không biết cây đỏ đã có người lấy.',
        'Người bấm sau không hiểu vì sao bị chặn, bấm lại nhiều lần hoặc tưởng web hỏng.',
        ['Báo bằng tiếng Việt, nói rõ món nào vừa hết. Ví dụ: "Son đỏ vừa được người khác lấy, nhóm còn 1 son hồng".', 'Nút tính lại đúng số món còn chọn, bằng 0 thì mờ đi.',
         'Món thẻ riêng đã báo rõ khi gặp trường hợp này, làm giống vậy cho món của nhóm.'],
        ['Tạo nhóm thử có 1 hồng và 1 đỏ.', 'Mở form Mang ra studio bằng 2 tài khoản, cả hai cùng chọn 1 đỏ.',
         'Người thứ nhất bấm Mang ra, khoảng 2 giây sau người thứ hai bấm: phải thấy câu tiếng Việt nói son đỏ đã hết.']),
    'APP-44': ('App điện thoại: quét lại thẻ của nhóm đang có thì không gửi lên web để nhập thêm được',
        'Hộp hàng đã có thẻ chung, nay nhận thêm hàng cho hộp đó. Quét lại thẻ của hộp ở màn Gắn thẻ trên app thì thẻ hiện màu đỏ "Đã gắn với… sẽ không được lưu", nút là Gửi (0). Bấm vào dòng đó thì app mở trang sản phẩm, không có chỗ nhập bổ sung. Trên web thì nhập bổ sung vào nhóm cũ được.',
        'Hộp son có 5 cây, brand gửi thêm 2 cây. Nhân viên quét thẻ trên hộp rồi bấm Gửi nhưng không gửi được, phải ra máy tính tìm đúng nhóm để nhập.',
        'Quy trình đã chốt là app quét rồi gửi, web nhập món. Với nhóm đã có thì bước đầu bị chặn. Nhân viên dễ dán thêm thẻ mới, một hộp thành hai nhóm.',
        ['Thẻ đang là thẻ chung của một nhóm thì cho gửi lên web, ghi rõ "Nhập bổ sung vào nhóm…".', 'Web mở thẻ đó ra đúng form nhập bổ sung của nhóm cũ.', 'Thẻ đang gắn cho một món thẻ riêng thì vẫn chặn như hiện nay.'],
        ['Mở app, vào Gắn thẻ, nhập mã thẻ của một nhóm TEST-AUTO đang có: nút phải là Gửi (1).', 'Bấm Gửi, sang web bấm Gắn thẻ: phải thấy form Nhập bổ sung của đúng nhóm đó.', 'Nhập thêm 2 món rồi lưu: nhóm tăng 2.']),
    'TC-11': ('Thẻ chung: ảnh chụp trên app không lưu vào nhóm khi nhập thông tin trên web',
        'App quét thẻ, chụp ảnh rồi gửi lên web. Trên web mở thẻ đó, chọn Thẻ chung, ảnh có sẵn trong form. Nhưng lưu xong thì nhóm không có ảnh. Web báo "1 ảnh chưa tải lên được; thêm lại ở đơn vị." Thử 2 lần với 2 thẻ, cả hai đều mất ảnh.',
        'Nhân viên quét thẻ dán trên hộp son, chụp 1 ảnh rồi bấm Gửi. Lên web nhập 2 cây hồng, 1 cây đỏ và lưu. Nhóm có đủ 3 cây, nhưng ô ảnh của nhóm trống.',
        'Ảnh chụp ở kho bị bỏ, nhân viên phải chụp và tải lại. Câu báo nằm lẫn giữa các câu báo thành công nên dễ bỏ qua.',
        ['Ảnh gửi từ app được lưu vào nhóm khi lưu Thẻ chung.', 'Trang nhóm hiện các ảnh đó.',
         'Nếu vẫn có ảnh không lưu được thì nói rõ lý do và cho thử lại ngay.'],
        ['Mở app, vào Gắn thẻ, nhập 1 mã thẻ mới, thêm 1 ảnh rồi bấm Gửi.', 'Trên web, vào Đơn vị, bấm Gắn thẻ, chọn Thẻ chung: phải thấy ảnh vừa gửi.',
         'Chọn sản phẩm TEST-AUTO, nhập 2 món rồi lưu.', 'Mở trang nhóm: phải có ảnh, và không có câu báo ảnh chưa tải lên được.']),
    'APP-40': ('App điện thoại: chưa Xuất kho được món của nhóm, trên web thì được',
        'Trên app, chọn một nhóm (thẻ chung) rồi mở menu thì mục Xuất kho ghi (0) và không dùng được, dù nhóm còn hàng trong kho. Ba cách xuất còn lại (Phiếu vận chuyển, Mang ra studio, Cho mượn) đều dùng được với nhóm. Trên web, trang nhóm có Xuất kho.',
        'Nhóm có 13 món trong kho. Menu trên app ghi Phiếu vận chuyển (13), Mang ra studio (13), Cho mượn (13), nhưng Xuất kho (0). Muốn tặng 1 cây son trong nhóm thì phải mở máy tính làm trên web.',
        'Nhân viên cầm máy quét đứng ở kho không ghi được món tặng hay thanh lý ngay, dễ quên và lệch tồn kho.',
        ['Cho Xuất kho món của nhóm trên app, chọn số lượng theo từng loại như form Cho mượn.',
         'Chọn lý do như khi xuất món thẻ riêng: Trả brand, Tặng / tiêu hao, Thanh lý, Từ thiện.',
         'Số trong ngoặc ở menu là số món của nhóm đang trong kho.'],
        ['Mở app, vào Tra thẻ, gõ mã một nhóm thử, chọn nhóm rồi mở menu ba chấm: Xuất kho phải ghi đúng số món trong kho.',
         'Bấm Xuất kho, chọn 1 món, lý do Tặng / tiêu hao, xác nhận: nhóm giảm 1 món, web khớp.',
         'Bấm vào nhóm, chọn Thao tác món trong nhóm, Hoàn về kho: nhóm đủ lại như cũ.']),
    'APP-35': ('App điện thoại: tiêu hủy vẫn bắt nhập ghi chú, trong khi trên web thì không',
        'Trên app, form Tiêu hủy có ô "Ghi chú (bắt buộc)". Để trống rồi bấm Tiêu hủy thì app báo "Hãy nhập ghi chú trước." và không làm gì. Món thẻ riêng và món của nhóm đều có ô bắt buộc này. Trên web để trống vẫn tiêu hủy được. Đã chốt là tiêu hủy không cần lý do.',
        'Nhóm son có 1 cây đỏ hết hạn. Trên web: chọn Tiêu hủy, nhập 1, bấm xác nhận là xong. Trên app: cũng nhập 1 nhưng bị chặn, phải gõ thêm ghi chú.',
        'Cùng một việc mà app và web làm khác nhau. Nhân viên đứng ở kho, gõ chữ trên máy quét rất chậm.',
        ['Ô Ghi chú khi tiêu hủy trên app là không bắt buộc, để trống vẫn bấm Tiêu hủy được.',
         'Sửa cho cả món thẻ riêng và món của nhóm.', 'Ai muốn ghi thì vẫn ghi được.'],
        ['Mở app, vào Tra thẻ, gõ mã một nhóm thử, bấm vào nhóm, chọn Thao tác món trong nhóm, Tiêu hủy.',
         'Nhập số lượng 1, để trống Ghi chú, bấm Tiêu hủy: phải xong ngay, nhóm giảm 1 món.', 'Làm lại với một món thẻ riêng.']),
    'PP-10b': ('Hàng không thẻ bị đếm nhầm vào ô Thẻ riêng',
        'Ở trang Đơn vị, hàng nhập theo cách Không thẻ lại nằm trong ô Thẻ riêng. Ô Không thẻ luôn là 0. Trước khi có flow gắn thẻ theo nhóm, chỗ này đếm đúng.',
        'Nhập 2 chai không dán thẻ. Hai chai có nhãn MÃ TẠO, tồn kho tăng đúng 2. Nhưng ô Thẻ riêng tăng từ 4 lên 6, ô Không thẻ vẫn là 0, bấm vào thì trống.',
        'Nhân viên tưởng món nào cũng có thẻ để quét, và không lọc ra được hàng không thẻ để đếm tay.',
        ['Món nhãn MÃ TẠO tính vào ô Không thẻ, món nhãn EPC tính vào ô Thẻ riêng.',
         'Dòng đầu trang "N thẻ đã gán · M hàng không thẻ" cũng đếm theo cách này.',
         'Sửa cả những món không thẻ đã nhập trước đó.'],
        ['Trang Đơn vị, nhớ số ở ô Thẻ riêng và Không thẻ.', 'Bấm Gắn thẻ, chọn Không thẻ, nhập 1 món rồi lưu.',
         'Quay lại trang Đơn vị: ô Không thẻ phải tăng 1, ô Thẻ riêng giữ nguyên.', 'Bấm ô Không thẻ: phải thấy món vừa nhập.']),
    'TC-10': ('Đếm theo món và chia 3 kiểu gắn thẻ',
        'Hệ thống có 3 cách gắn thẻ: Thẻ riêng, Thẻ chung, Không thẻ. Trang Tổng quan vẫn chỉ có một ô "Thẻ RFID đã gán" và gọi mọi món là "thẻ", nên không biết có bao nhiêu món thuộc mỗi kiểu.',
        'Ngày 29/12 ô này ghi 21 thẻ, trong đó Kho Lucky 16. Nhưng 13 trong 16 món đó nằm chung một nhóm, cả nhóm chỉ dán 1 thẻ. Số 21 là số món, không phải số thẻ.',
        'Người xem tưởng kho đã dán 21 thẻ. Kiểm kê bằng máy quét sẽ thấy ít thẻ hơn và tưởng mất hàng.',
        ['Đổi ô "Thẻ RFID đã gán" thành "Hàng đang quản lý", ghi tổng số món.',
         'Trong ô đó chia 3 dòng: Thẻ riêng, Thẻ chung (kèm số nhóm), Không thẻ. Cộng 3 dòng phải bằng tổng.',
         'Bấm một dòng thì mở trang Đơn vị đã lọc sẵn đúng kiểu gắn thẻ đó.',
         'Đổi chữ "thẻ" thành "món" ở các ô: Đang mượn, Tồn kho, Mục đích sử dụng, Hàng theo trạng thái, khung từng kho.',
         'Đổi bộ lọc kho thì cả 3 dòng đổi theo. Làm cho cả 4 vai, trên máy tính và điện thoại.'],
        ['Mở Tổng quan: thấy ô Hàng đang quản lý, cộng 3 dòng bằng tổng số món.', 'Nhập một nhóm Thẻ chung 10 món: dòng Thẻ chung tăng 10 món và 1 nhóm, tổng tăng 10.', 'Nhập 2 món Không thẻ: dòng Không thẻ tăng 2.', 'Bấm từng dòng: trang Đơn vị mở ra, lọc đúng kiểu đó.', 'Mở bằng điện thoại: chữ không đè nhau, không phải kéo ngang.']),
    'TC-09': ('Sản phẩm theo shop liệt kê cả shop chưa có hàng nhập kho',
        'Ở trang Tổng quan, khối Sản phẩm theo shop đang tính tất cả shop có trong file import. Khối này chỉ nên liệt kê shop đã có hàng nhập kho, tức là có ít nhất một món đã gắn thẻ hoặc nhập không thẻ.',
        'File import có 15 shop, nhưng chỉ vài shop đã nhập hàng, như dove_store, vanish_official, Chando Himalaya. Khối này lại hiện Clio 4, Rohto 4, Skechers 3, Sunplay 2 và ghi "Xem tất cả 15 shop". Bốn shop đó chưa có món nào trong kho.',
        'Người xem tưởng kho đang có hàng của Clio, Rohto. Shop có hàng thật thì lại không thấy.',
        ['Chỉ liệt kê shop đã có ít nhất một món nhập kho.',
         'Số bên cạnh tên shop chỉ đếm sản phẩm đã có hàng, không đếm sản phẩm mới có trong file import.',
         'Số trong câu "Xem tất cả ... shop" đếm đúng các shop đó.'],
        ['Nhập file có một shop mới, chưa gắn thẻ món nào của shop đó.', 'Mở Tổng quan: không được thấy shop mới trong Sản phẩm theo shop.', 'Gắn thẻ một món của shop đó rồi mở lại Tổng quan.', 'Lúc này phải thấy shop, với số sản phẩm là 1.']),
    'TC-08': ('Ảnh của đơn vị khác ảnh sản phẩm sau khi gắn thẻ',
        'Ảnh mặc định của đơn vị phải là ảnh sản phẩm. Nhưng nếu lúc gắn thẻ có kèm ảnh chụp thì web lấy ảnh chụp đó làm ảnh chính, thay cho ảnh sản phẩm. Lỗi hiện ở danh sách Đơn vị và trang chi tiết đơn vị.',
        'Sản phẩm bột tẩy Vanish có ảnh hộp màu hồng. Gắn thẻ kèm ảnh chụp cuộn tem trên bàn. Mở trang sản phẩm thấy hộp Vanish, mở đơn vị thì thấy cuộn tem. Đúng ra album của đơn vị là: ảnh 1 hộp Vanish (mặc định), ảnh 2 cuộn tem.',
        'Người kho nhìn ảnh để nhận ra hàng. Ảnh sai thì dễ lấy nhầm món, hoặc tưởng gắn thẻ nhầm sản phẩm.',
        ['Ở form Gắn thẻ, chọn sản phẩm xong thì ảnh sản phẩm tự hiện và nằm ở vị trí đầu tiên của album Ảnh sản phẩm.',
         'Người dùng chụp ảnh hoặc thêm ảnh thì các ảnh đó xếp lần lượt phía sau, xem được bằng cách lướt album (carousel).',
         'Ảnh sản phẩm luôn là ảnh mặc định, dù có thêm bao nhiêu ảnh. Danh sách Đơn vị và trang chi tiết đơn vị đều hiện ảnh này.',
         'Đơn vị đã gắn trước đây cũng cần hiện lại đúng ảnh. Máy chủ đang trả thumbnailUrl của đơn vị là ảnh chụp, trong khi imageUrl vẫn là ảnh sản phẩm.'],
        ['Mở Gắn thẻ, chọn một sản phẩm có ảnh: ảnh sản phẩm phải nằm đầu album.', 'Chụp hoặc thêm 2 ảnh khác: 2 ảnh này nằm vị trí thứ 2 và thứ 3.', 'Lưu, rồi mở danh sách Đơn vị và trang của đơn vị: ảnh chính phải là ảnh sản phẩm, lướt album thấy đủ 3 ảnh.', 'Mở lại một đơn vị đã gắn từ trước, ảnh chính cũng phải đúng.']),
    'TC-07': ('Tra cứu không tìm ra thẻ chung của nhóm',
        'Ở trang Tra cứu, nhập mã thẻ chung của một nhóm đang có hàng thì trang báo Tìm thấy 0/1, Không đơn vị nào mang thẻ này. Tìm cùng mã đó ở trang Đơn vị thì ra đúng nhóm.',
        'Hộp son dán thẻ chung, trong kho còn 13 cây. Quét thẻ trên hộp ở trang Tra cứu thì thấy báo không có gì.',
        'Người cầm hộp tưởng thẻ chưa gắn hoặc hàng chưa nhập, dễ đi nhập lại lần nữa.',
        ['Tra cứu thẻ chung thì hiện tên sản phẩm, còn mấy món trong kho và link mở trang nhóm.',
         'Dữ liệu máy chủ gửi về đã có nhóm này, chỉ phần hiển thị chưa đọc tới.'],
        ['Mở một nhóm ở trang Đơn vị, chép mã thẻ.', 'Vào Tra cứu, dán mã đó rồi tìm.', 'Phải thấy nhóm, tên sản phẩm và số món còn lại.']),
    'TC-02': ('Thẻ chung: món đã dùng thử vẫn bị đếm là nguyên seal',
        'Khi nhập nhóm, món chọn tình trạng Đã dùng thử lại nằm ở cột Nguyên seal của trang nhóm. Cột Đã dùng vẫn là 0. Tab Đợt nhập thì ghi đúng là Đã dùng thử.',
        'Nhập 7 son hồng còn nguyên và 3 son đỏ đã dùng thử. Trang nhóm ghi 10 nguyên seal, 0 đã dùng. Đúng ra là 7 nguyên seal, 3 đã dùng.',
        'Nhân viên tưởng còn 10 cây mới, lấy đi tặng hoặc trả brand thì đưa nhầm hàng đã mở.',
        ['Món Đã dùng thử tính vào cột Đã dùng.', 'Dòng tổng của nhóm cũng đếm theo cách này.',
         'Sửa cả những nhóm đã nhập trước đó.'],
        ['Gắn thẻ chung cho nhóm có 2 món còn nguyên và 1 món Đã dùng thử, có ghi chú.',
         'Mở trang nhóm, tab Đang có: phải thấy 2 nguyên seal, 1 đã dùng.']),
    'TC-03': ('Thẻ chung: nhập bổ sung vào nhóm cũ vẫn bắt chọn lại khu vực',
        'Quét lại thẻ của nhóm đã có để nhập thêm món, web biết đúng nhóm và khoá sẵn sản phẩm. Nhưng ô Khu vực lại trống và bắt chọn lại mới lưu được.',
        'Nhóm son đang để ở Kho Lucky. Quét thẻ để thêm 4 cây hồng, ô Khu vực ghi Chưa chọn khu vực. Lỡ chọn sang kho khác thì 4 cây mới bị ghi khác chỗ với cả nhóm.',
        'Một nhóm chỉ có một thẻ và nằm một chỗ. Bắt chọn lại vừa mất công vừa dễ ghi sai chỗ.',
        ['Khi nhập bổ sung, tự lấy khu vực của nhóm và khoá ô này lại, giống ô sản phẩm.'],
        ['Quét lại thẻ của một nhóm đang có hàng.', 'Màn Nhập bổ sung phải hiện sẵn khu vực của nhóm, không sửa được.',
         'Thêm 1 món rồi lưu, không phải chọn khu vực.']),
    'TC-04': ('Trang nhóm: món đã trả rồi mới tiêu hủy lại hiện là chưa trả',
        'Món trong nhóm đã cho mượn và đã trả đủ. Sau đó món này bị tiêu hủy ở kho, thì phần Khoản mượn của trang nhóm đổi từ Đã trả thành Đã tiêu hủy, chưa trả 1. Phần Xuất studio cũng bị như vậy.',
        'Chị Lan mượn 1 son đỏ, hôm sau trả lại. Tuần sau kho tiêu hủy cây son này vì hết hạn. Mở trang nhóm thấy ghi chị Lan còn 1 món chưa trả.',
        'Nhìn vào tưởng người mượn còn nợ hàng, đi đòi nhầm người.',
        ['Lần mượn hoặc lần ra studio đã trả xong thì giữ nguyên Đã trả, chưa trả 0, dù sau này món bị tiêu hủy hay xuất kho.'],
        ['Lấy 1 món từ nhóm cho mượn, bàn giao, rồi nhận trả.', 'Mở trang nhóm, menu ba chấm, tiêu hủy đúng món đó.',
         'Phần Khoản mượn phải vẫn ghi Đã trả, chưa trả 0.']),
    'TC-05': ('Tạo phiếu vận chuyển từ thẻ nhóm: đầu trang ghi 0 sản phẩm',
        'Ở màn Tạo phiếu vận chuyển, lấy món từ thẻ nhóm thì dòng đầu trang đếm đúng số món nhưng số sản phẩm vẫn là 0.',
        'Quét thẻ nhóm son, lấy 2 hồng và 1 đỏ. Đầu trang ghi 3 đơn vị · 0 sản phẩm. Đúng ra là 3 đơn vị · 1 sản phẩm.',
        'Lỗi nhỏ, phiếu vẫn tạo đúng. Nhưng người làm phiếu nhìn số 0 dễ tưởng chưa thêm được hàng.',
        ['Đếm cả sản phẩm của thẻ nhóm vào số sản phẩm.'],
        ['Vào Vận chuyển, Tạo phiếu vận chuyển, quét một thẻ nhóm.', 'Nhập số lấy ra là 3. Đầu trang phải ghi 3 đơn vị · 1 sản phẩm.']),
    'TC-06': ('Tiêu hủy món trong nhóm vẫn bắt ghi lý do, trong khi món lẻ thì không',
        'Ở trang nhóm, chọn Tiêu hủy thì ô Lý do là bắt buộc, để trống thì nút Xác nhận bị khoá. Tiêu hủy món lẻ thì không hỏi lý do. Đã chốt là tiêu hủy không cần lý do.',
        'Nhóm son có 1 cây đỏ hết hạn. Chọn Tiêu hủy, nhập số lượng 1: chưa bấm được Xác nhận, phải gõ thêm lý do. Cây son lẻ hết hạn thì bấm Xác nhận là xong.',
        'Cùng một việc mà hai chỗ làm khác nhau, nhân viên phải gõ thêm cho có.',
        ['Ô Lý do khi tiêu hủy món trong nhóm là không bắt buộc, để trống vẫn bấm Xác nhận được.',
         'Ai muốn ghi thì vẫn ghi được, và lý do hiện trong lịch sử thẻ.'],
        ['Mở trang một nhóm thử, menu ba chấm, chọn Tiêu hủy.', 'Nhập số lượng 1, để trống Lý do.',
         'Nút Xác nhận phải bấm được, nhóm giảm 1 món.']),
    'UAT-AD-05.3c': ('Nhập file sản phẩm: dòng trùng cả Item ID lẫn mã canonical vẫn ra sản phẩm thứ hai',
        'Đã chốt: giống cả Item ID lẫn mã canonical là cùng một sản phẩm, phải cập nhật sản phẩm cũ. Nhưng khi không bật ô "Cập nhật sản phẩm đã có Item ID của dòng", web báo sẵn sàng nhập thành sản phẩm mới. Khi bật ô này thì web chỉ nhìn Item ID, nên dòng khác mã canonical cũng ghi đè sản phẩm cũ.',
        'Son A đã có trên web, Item ID 111, mã canonical X. Nhập file có dòng 111, X: web tạo thêm một son A nữa. Bật ô Cập nhật rồi nhập dòng 111, Y (sản phẩm khác): web ghi đè son A.',
        'Nhập lại cùng một file là cả danh sách bị nhân đôi, tồn kho chia ra hai chỗ. Còn bật ô Cập nhật thì có thể mất dữ liệu của sản phẩm khác.',
        ['Trùng cả Item ID lẫn mã canonical: cập nhật sản phẩm đã có, không tạo mới.',
         'Chỉ trùng một trong hai mã: tạo sản phẩm mới, kể cả khi bật ô Cập nhật.',
         'Hai dòng giống cả hai mã trong cùng một file: báo dòng nào bị trùng.',
         'Dòng để trống mã canonical, Item ID đã có trên web: cập nhật sản phẩm cũ, giữ nguyên mã canonical đang có. Item ID đó đang ở nhiều sản phẩm thì báo lỗi.'],
        ['Vào Nhập dữ liệu, tab Sản phẩm, chọn file có 1 dòng giống cả hai mã với sản phẩm đã có.', 'Bấm Kiểm tra tệp: phải báo cập nhật 1 sản phẩm, không phải tạo mới.',
         'Đổi mã canonical của dòng đó rồi kiểm tra lại: phải báo tạo 1 sản phẩm mới.',
         'Bỏ trống mã canonical, giữ Item ID rồi kiểm tra lại: phải báo cập nhật 1 sản phẩm.']),
    'ST-13': ('Huỷ phiếu trả brand thì món ở studio bị tính nhầm là đã về kho',
        'Món đang ở studio, vừa cho vào phiếu vận chuyển là hệ thống tự ghi "Đã mang về từ studio → Kho Lucky", dù không ai mang về. Huỷ phiếu xong, món vẫn bị tính là đang trong kho.',
        'Trên kệ có 3 món, món A đang ở Stu 3. Cho A vào phiếu trả brand rồi huỷ phiếu. A vẫn nằm ở Stu 3, nhưng hệ thống đếm trong kho là 4 món.',
        'Số tồn kho sai so với kệ thật. Tìm A trong kho sẽ không thấy.',
        ['Cho vào phiếu: chỉ ghi 1 dòng "Đưa vào phiếu vận chuyển: Stu 3 → phiếu PX-0027".',
         'Huỷ phiếu: món quay lại đúng Stu 3, ghi "Bỏ khỏi phiếu vận chuyển: phiếu PX-0027 → Stu 3". Trong kho vẫn là 3.',
         'Giao thẳng cho brand từ studio: lịch sử ghi món đi từ Stu 3, không có dòng "mang về kho".'],
        ['Mang 1 món ra Stu 3, nhớ số ở ô Đang trong kho (trang Tồn kho).',
         'Vận chuyển › Tạo phiếu, quét món đó, lý do Trả brand.',
         'Huỷ phiếu, không bấm Giao cho vận chuyển.',
         'Xem lại ô Đang trong kho (phải như bước 1) và Lịch sử thẻ của món.']),
    'ST-06': ('Lịch sử thẻ không ghi món đi từ studio nào sang studio nào',
        'Chuyển món từ studio này sang studio khác, lịch sử chỉ ghi nơi đến, không ghi nơi đi.',
        'Chuyển món từ Stu 3 sang Stu 1. Lịch sử ghi "Đã đưa lên studio → Stu 1", đọc vào tưởng món vừa từ kho ra.',
        'Khi món bị mất, không lần ra được món đã đi qua những đâu.',
        ['Chuyển studio: ghi "Chuyển studio: Stu 3 → Stu 1".',
         'Mang từ kho ra: ghi "Đưa lên studio: Kho Lucky → Stu 3".',
         'Mang về: ghi "Mang về kho: Stu 2 → Kho Lucky".'],
        ['Mang 1 món ra Stu 3.', 'Xuất studio, bấm nút sửa, đổi sang Stu 1, rồi đổi tiếp sang Stu 2.',
         'Mở món đó, xem Lịch sử thẻ: mỗi dòng phải có đủ nơi đi và nơi đến.']),
    'RK-01b': ('Tặng hàng tại kho nhưng lịch sử ghi là giao qua vận chuyển',
        'Xuất món ngay tại kho với lý do Tặng / tiêu hao, lịch sử lại ghi "giao qua vận chuyển".',
        'Đưa tận tay khách 1 chai sữa tắm ngay tại kho. Lịch sử ghi "Đã tặng / tiêu hao (giao qua vận chuyển)", dù không có phiếu vận chuyển nào.',
        'Người xem sau sẽ đi tìm một phiếu giao hàng không hề có.',
        'Xuất tại kho thì ghi "Đã tặng / tiêu hao tại kho". Chỉ ghi "giao qua vận chuyển" khi có phiếu thật.',
        ['Trang Đơn vị, chọn 1 món đang trong kho.', 'Bấm Xuất, chọn lý do Tặng / tiêu hao.', 'Mở món đó, xem Lịch sử thẻ.']),
    'RK-06b': ('Thanh lý hàng nhưng lịch sử chỉ ghi "khác"',
        'Xuất món với lý do Thanh lý, lịch sử lại ghi "Đã xuất kho (khác)".',
        'Bán thanh lý 1 hộp kem cận date. Trạng thái món ghi "Thanh lý" là đúng, nhưng mở Lịch sử thẻ chỉ thấy "khác".',
        'Sau này đọc lịch sử không biết món đã bán thanh lý hay đi đâu.',
        'Lịch sử ghi đúng lý do đã chọn: "Đã thanh lý".',
        ['Trang Đơn vị, chọn 1 món đang trong kho.', 'Bấm Xuất, chọn lý do Thanh lý.', 'Mở món đó, xem Lịch sử thẻ.']),
    'UAT-AD-01.3': ('Studio từng có hàng thì không xoá được nữa, dù đã trống',
        'Ở trang Vị trí studio của Admin, studio nào đã từng có hàng thì không xoá được, kể cả khi đang trống. Cũng không có nút Ngừng dùng.',
        'Công ty trả mặt bằng Stu 9. Admin mang hết hàng về kho, Stu 9 còn 0 món. Bấm Xóa vẫn không được, hiện câu tiếng Anh "A linked record changed meanwhile, try again". Bấm lại cũng vậy.',
        'Stu 9 vẫn nằm trong danh sách, nhân viên có thể chọn nhầm khi mang hàng ra studio.',
        ['Thêm nút Ngừng dùng: Stu 9 không hiện ở ô chọn studio nữa, lịch sử cũ vẫn giữ.',
         'Đổi câu báo sang tiếng Việt, ví dụ "Studio này đã có lịch sử nên không xoá được, hãy chọn Ngừng dùng".'],
        ['Admin vào Vị trí studio, thêm "TEST Stu 9".', 'Mang 1 món ra TEST Stu 9, rồi mang về kho.',
         'Quay lại Vị trí studio, bấm nút ba chấm ở dòng TEST Stu 9.', 'Chọn Ngừng dùng (hoặc Xóa), rồi thử mang hàng ra studio: không còn thấy TEST Stu 9.']),
    'UAT-PC-03.9': ('Không đặt được hạn mang về là hôm nay',
        'Ở form sửa của trang Xuất studio, ô hôm nay trên lịch bị mờ, không bấm được, sớm nhất là ngày mai. Nếu gõ tay ngày hôm nay rồi bấm Lưu thì hệ thống báo "Đã lưu", nhưng hạn không được lưu.',
        'Sáng 16/12 mang 1 món ra Stu 2 để live, chiều phải trả. Mở lịch thì số 16 bị mờ. Gõ tay 16/12/2026, thấy "Đã lưu", nhưng dòng đó vẫn ghi "Không hạn".',
        'Nhân viên tưởng đã đặt hạn, nên món không mang về đúng ngày cũng không ai được nhắc.',
        ['Cho chọn hôm nay trên lịch, vì live trong ngày là chuyện thường.',
         'Gõ ngày đã qua thì báo rõ "Hạn mang về không được ở quá khứ", không báo "Đã lưu".'],
        ['Mang 1 món ra Stu 2.', 'Xuất studio, bấm nút sửa ở dòng món đó, mở lịch ở ô Hạn mang về: ô hôm nay phải bấm được.',
         'Chọn hôm nay, bấm Lưu, xem lại dòng đó: phải hiện đúng ngày hôm nay.']),
    'UAT-PC-04.2': ('Báo thất lạc có ghi lý do, nhưng lý do bị mất',
        'Khi báo thất lạc, lý do gõ ở ô Ghi chú không được lưu. Phần còn lại vẫn đúng: món sang tab Thất lạc, số đếm đúng.',
        'Gõ "quên ở bàn live" rồi bấm Báo thất lạc. Mở lại tab Thất lạc và trang của món, không thấy câu đó ở đâu.',
        'Người đi tìm không có manh mối, phải hỏi lại người báo.',
        'Lưu lý do, và hiện ở tab Thất lạc cùng trang của món.',
        ['Mang 1 món ra Stu 2.', 'Xuất studio, bấm nút sửa ở món đó, gõ "quên ở bàn live" vào ô Ghi chú.',
         'Bấm Báo thất lạc, rồi Xác nhận thất lạc.', 'Mở tab Thất lạc: phải thấy "quên ở bàn live".']),
    'UAT-PC-04.3': ('Món thất lạc không ghi mất ở đâu, ai báo',
        'Quản kho thấy món thất lạc ở khung Cần chú ý, nhưng dòng đó không ghi nơi cuối cùng có món và người báo.',
        'Món mất ở Stu 2, PIC phụ là người báo. Quản kho chỉ thấy chữ "Thất lạc", phải mở món ra, đọc Lịch sử thẻ mới biết.',
        'Có nhiều món thất lạc thì phải mở từng món để biết đi tìm ở đâu, hỏi ai.',
        'Ghi ngay trên dòng, ví dụ: "Thất lạc · lần cuối ở Stu 2 · PIC phụ báo 15/12".',
        ['Dùng tài khoản PIC, báo thất lạc 1 món đang ở Stu 2.', 'Đăng nhập Quản kho, vào Tổng quan › Cần chú ý › Đang mượn / thất lạc.',
         'Dòng của món phải có Stu 2 và tên người báo.']),
}
# Luồng nghiệp vụ, ghi ngay sau mã test ở tiêu đề. Lỗi mới thì thêm mã vào đây.
LUONG = {luong: ma.split() for luong, ma in {
    'Nhập kho': 'PC-71 TN-26 APP-44 TC-11 TC-08 TC-02 TC-03 UAT-AD-05.3c',
    'Xuất studio': 'TN-25 ST-06 UAT-PC-03.9',
    'Xuất kho': 'APP-40 APP-35 TC-06 RK-01b RK-06b',
    'Trả brand': 'TC-04 ST-13',
    'Vận chuyển': 'TC-05',
    'Thất lạc': 'UAT-PC-04.2 UAT-PC-04.3',
    'Tổng quan': 'TC-10 TC-09',
    'Tồn kho': 'PP-10b',
    'Tra cứu': 'TC-07',
    'Cấu hình': 'UAT-AD-01.3',
}.items()}


def tieu_de(tc, mac_dinh=''):
    """Tiêu đề việc: [Test <mã>] <luồng> · <nội dung>. Mã chưa có trong LUONG thì bỏ phần luồng."""
    luong = next((k + ' · ' for k, v in LUONG.items() if tc in v), '')
    return f'[Test {tc}] {luong}{VIEC[tc][0] if tc in VIEC else mac_dinh}'


TAI_KHOAN = {'ST-13': 'pic_phu', 'ST-06': 'pic_phu', 'UAT-AD-01.3': 'admin'}

MAU = 'https://claude.ai/artifact/CYww8QimdoLhdzDwQvEkiC'       # bản thiết kế công khai; #mã-màn mở thẳng đúng trang
THIET_KE = {'TC-10': [('Quản kho, máy tính', '#qtq'), ('Quản kho, điện thoại', '#qtq-1'), ('Admin', '#atq'), ('PIC chính', '#ctq'), ('PIC phụ', '#ptq')]}


def _p(v):
    if isinstance(v, str):
        return f'<p>{html.escape(v, quote=False)}</p>'
    return '<ol>' + ''.join(f'<li><p>{html.escape(x, quote=False)}</p></li>' for x in v) + '</ol>'


def than(tc, tai_khoan='', anh=''):
    """Mô tả HTML của một việc có trong VIEC. anh: khối ảnh người dùng đã chèn, giữ nguyên."""
    out = ''
    for ten, v in zip(PHAN, VIEC[tc][1:]):
        out += f'<p><strong>{ten}</strong></p>' + _p(v) + (anh if ten == 'Ví dụ' else '')
        if ten == 'Nên sửa thế nào' and tc in THIET_KE:
            out += '<p><strong>Link thiết kế</strong></p><ul>' + ''.join(
                f'<li><p><a target="_blank" rel="noopener noreferrer nofollow" href="{MAU}{h}">{t}</a></p></li>' for t, h in THIET_KE[tc]) + '</ul>'
    return out + (f'<p>Thử bằng tài khoản: {html.escape(tai_khoan)} · Mã bước test: {tc}</p>' if tai_khoan else '')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    import hub
    from playwright.sync_api import sync_playwright
    xem, so = '--xem' in sys.argv, {int(a) for a in sys.argv[1:] if a.isdigit()}
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        page = b.new_context(storage_state=str(hub.AUTH / 'hub.json')).new_page()
        page.goto(hub.HUB + '/', wait_until='domcontentloaded')
        for i in hub._issues(page):
            m = hub.CODE.match(i['name'])
            if i['sequence_id'] not in so or not m or m[1] not in VIEC:
                continue
            tc, url = m[1], f"{hub.API}issues/{i['id']}/"
            cu = hub._call(page, 'GET', url)['description_html'] or ''
            anh = ''.join(re.findall(r'<image-component.*?</image-component>', cu, re.S))
            moi = {'name': tieu_de(tc), 'description_html': than(tc, hub.NAMES[TAI_KHOAN.get(tc, 'lucky')], anh)}
            if not xem:
                hub._call(page, 'PATCH', url, moi)
                lai = hub._call(page, 'GET', url)
                assert lai['name'] == moi['name'] and VIEC[tc][1][:30] in html.unescape(lai['description_html']), i['sequence_id']
                assert lai['description_html'].count('<image-component') == cu.count('<image-component'), 'mất ảnh'
            print(i['sequence_id'], moi['name'], f'· {cu.count("<image-component")} ảnh', '(chỉ xem)' if xem else '· đã cập nhật')
        b.close()


if __name__ == '__main__':
    main()
