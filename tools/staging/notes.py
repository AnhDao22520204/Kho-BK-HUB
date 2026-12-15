# -*- coding: utf-8 -*-
"""
Ghi chi tiết ngay trong cột Ghi chú của báo cáo: cách test tay và đúng ra phải thế nào.
Chỉ thêm cho dòng Không đạt / Cần xem, để báo cáo không quá dài.

run.py tự dùng khi viết báo cáo. Thêm vào báo cáo đã có: python tools/staging/notes.py <file.md> …
"""
import pathlib, re, sys

# mã: (cách test tay, đúng ra phải thế nào / cách hiểu)
NOTES = {
    'AD-39': ('Admin mở Cấu hình, xem phần đặt xe.', 'Đội phát triển cài khoá trên máy chủ. Chưa cài thì chưa thử đặt xe được.'),
    'AD-53': ('Admin mở Mục đích sử dụng, tìm Minigame.',
              'Cần nhóm chốt (ISS-20 còn mở): recap 04/12 nói quà minigame không nhập kho BK, nhưng danh sách mục đích vẫn có Minigame. **Ví dụ:** PIC chọn nhầm Minigame là quà bị đếm vào tồn kho.'),
    'AD-58': ('Admin mở Lý do xuất kho, xem công tắc Bắt buộc ghi chú.', 'Cần nhóm chốt lý do nào phải ghi chú, rồi bật trên trang này.'),
    'AD-59': ('Admin mở Lý do xuất kho, tìm Chuyển kho. Mở Vận chuyển, xem ô lọc Lý do.',
              'Cần nhóm chốt (ISS-19 còn mở). Hai nơi phải giống nhau. **Ví dụ:** chuyển 1 món từ Kho Lucky sang Kho Min thì hiện không có lý do nào đúng để chọn.'),
    'AD-68': ('Nhập dữ liệu › Người dùng, chọn file 501 dòng, bấm Kiểm tra file.',
              'Lỗi nhẹ: chặn đúng, chỉ sai câu chữ. Nên báo "File có 501 dòng, tối đa 500 dòng. Hãy tách thành 2 file".'),
    'AD-84': ('Tổng quan, bấm lần lượt Toàn kho, LUCKY, MIN, MIT và cộng lại.', 'Cộng 3 kho bằng Toàn kho. Món chưa xếp kho nào cần có chỗ xem riêng, nếu không sẽ bị quên.'),
    'QK-06': ('Đơn vị, đổi ô lọc kho lần lượt 3 kho rồi cộng lại.', 'Bằng Mọi kho. Hiện có các món cũ chưa gán kho nào (ví dụ "4 piece skincare gift set"): cần gán kho hoặc xoá.'),
    'QK-10': ('Tổng quan, bấm lần lượt Toàn kho, LUCKY, MIN, MIT và cộng lại.', 'Cộng 3 kho bằng Toàn kho. Phần lệch là món chưa xếp kho.'),
    'QK-20': ('So Cần chú ý › Đang ở studio với trang Xuất studio.', 'Hai nơi cùng một danh sách. Hiện có món ghi "Tại studio" mà không có phiếu xuất nào, nên không ai bấm Mang về được.'),
    'QK-21': ('So Cần chú ý › Vận chuyển với trang Vận chuyển.', 'Cần chốt: phiếu Đang chuẩn bị có cần hiện ở Cần chú ý không.'),
    'QK-22': ('Vận chuyển › Đang chuẩn bị, xem phiếu tạo từ 01/12.', 'Nên có nhắc khi phiếu để quá lâu, ví dụ quá 3 ngày. Cần chốt số ngày.'),
    'QK-26': ('Khoản mượn › Chờ duyệt, tìm phiếu có hạn trả đã qua.', 'Hạn trả đã qua thì duyệt xong là quá hạn ngay. Cần chốt: tự huỷ, hay bắt đổi hạn trước khi duyệt.'),
    'QK-39': ('Tồn kho, đổi ô lọc kho lần lượt 3 kho rồi cộng lại.', 'Bằng Tất cả kho. Phần lệch là món chưa xếp kho.'),
    'QK-43': ('Tồn kho, bấm Tháng, xem Đối soát tồn.', 'Tồn đầu kỳ nhỏ nhất là 0. **Ví dụ:** đầu năm kho chưa có gì thì phải ghi 0, không thể ghi −4 món.'),
    'PC-03': ('Lucky dán link /staff/samples/new.', 'Cần chốt PIC có được tạo sản phẩm mới không. Nếu không thì cần ghi rõ nhờ ai.'),
    'PC-10': ('Nhập hàng không thẻ, để trống hết rồi bấm Thêm đơn vị.', 'Mỗi ô bắt buộc còn trống đều có dòng báo ngay dưới ô, kể cả Khu vực.'),
    'PC-25': ('Lucky mở Mang ra studio, quét một món của Kho Mit.', 'Phải báo "món này thuộc Kho Mit". Nếu không chặn, Lucky có thể mang nhầm hàng của kho khác.'),
    'PC-40': ('Lucky mở Người mượn, tìm nút Thêm người mượn.', 'Cần chốt PIC có được thêm người mượn không.'),
    'PP-20b': ('(1) Tồn kho: ghi số ở ô Đang trong kho. (2) Vận chuyển → Tạo phiếu, quét món **đang trong kho**, lý do Trả brand, Tài xế riêng, bấm Tạo phiếu. '
               '(3) Bấm Huỷ phiếu, không bấm Giao cho vận chuyển. (4) Xem lại ô Đang trong kho.',
               'Phiếu ghi "Đã huỷ", số ở bước 4 bằng bước 1. Nếu món đang ở studio trước khi tạo phiếu thì số tăng 1 do lỗi G12 (xem ST-13).'),
    'ST-12a': ('(1) Mang món ra Stu 3. (2) Vận chuyển → Tạo phiếu, quét món đó.',
               'Hệ thống nhắc "món đang ở Stu 3" và hỏi có giao thẳng từ studio không. Hiện không nhắc, còn tự ghi "Đã mang về từ studio → Kho Lucky" dù không ai bấm Mang về (G12, mức Cao).'),
    'ST-13': ('(1) Mang món ra Stu 3, ghi số ở ô Đang trong kho. (2) Tạo phiếu Trả brand cho món đó. (3) Bấm Huỷ phiếu, không bấm Giao. (4) Xem trạng thái món và ô Đang trong kho.',
              'Huỷ phiếu là coi như chưa làm gì. **Ví dụ:** 3 món trên kệ, 1 món ở studio, hệ thống đếm trong kho = **3**. Cho món ở studio vào phiếu rồi huỷ: món đó vẫn ở studio, trong kho vẫn phải là **3**. '
              'Hệ thống lại coi món đó đã về kho, đếm thành **4**, trong khi trên kệ thật chỉ có 3 món (G12, mức Cao).'),
    'ST-11b': ('Chuyển món Stu 3 → Stu 1 → Stu 2 → về kho, rồi xem Tồn kho › Nhật ký ra / vào kho.',
               'Cần chốt: có ghi dòng cho lần chuyển giữa các studio không. Hiện chỉ có dòng ra studio và dòng về kho.'),
    'ST-06': ('Chuyển món Stu 3 → Stu 1 (nút sửa ở trang Xuất studio), rồi xem Lịch sử thẻ của món.',
              'Có dòng ghi rõ "Stu 3 → Stu 1". Hiện chỉ ghi "Đã đưa lên studio → Stu 1", không biết chuyển từ đâu (G4).'),
    'ST-06b': ('Chuyển món qua Stu 3 → Stu 1 → Stu 2, xem đơn vị › mục Xuất studio.',
               'Giữ đủ các chặng. **Ví dụ:** món đã qua Stu 3, Stu 1, Stu 2 nhưng hồ sơ chỉ còn ghi Stu 2. Mất đồ thì không biết món từng ở Stu 3 và Stu 1 nếu chỉ xem hồ sơ này (G4).'),
    'ST-09': ('Sửa dòng xuất studio, đặt hạn mang về là hôm qua, xem tab Quá hạn.',
              'Món hiện ở tab Quá hạn, hoặc form báo không nhận ngày đã qua. Cần thử tay để biết là trường hợp nào.'),
    'PC-57': ('Mở trang Tồn kho, xem dải "Trong 30 ngày qua".',
              'Không còn dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" (chốt bỏ 15/12). "Chưa về" ở đó tính cả món đã xuất hẳn nên lệch với ô "Đã xuất, chưa về" (G23).'),
    'MF-12d': ('(1) Khoản mượn → tạo yêu cầu, quét một thẻ, Gửi yêu cầu. (2) Duyệt. (3) Bàn giao, mở ô "Chọn đơn vị…".',
               'Danh sách chỉ có thẻ của đúng sản phẩm trong yêu cầu. Có nhiều thẻ cùng sản phẩm là **đúng thiết kế**: yêu cầu theo sản phẩm, bàn giao mới chọn thẻ. Góp ý G3: chọn sẵn thẻ đã quét.'),
    'PC-56': ('So Tổng quan › ô Thẻ RFID đã gán với số món chưa rời kho, chưa tiêu hủy ở trang Đơn vị.',
              'Hai số bằng nhau. Không so với dòng "… thẻ đã gán" dưới tiêu đề trang Đơn vị: dòng đó chỉ đếm món có thẻ thật, gồm cả món đã rời kho (G22).'),
    'LS-01': ('Làm đủ ra studio, về kho, cho mượn, nhận trả, vào phiếu rồi huỷ với cùng một món; xem Lịch sử thẻ của món đó.',
              'Mỗi bước một dòng, có người và giờ. Nếu lúc bàn giao chọn thẻ khác của cùng sản phẩm thì dòng cho mượn nằm ở thẻ kia, đó là đúng.'),
    'LS-03': ('Sửa một trường của đơn vị, rồi xem trang Nhật ký thao tác (Admin).',
              'Không phải lỗi mất dữ liệu: mở từng món, mục Lịch sử chỉnh sửa đã ghi "28/02/2027 → 10/02/2027" và người sửa. **Cần chốt:** trang Nhật ký thao tác chung có cần hiện luôn cũ → mới không (FR-40 đang ghi là có), hay xem ở từng món là đủ.'),
    'CB-09': ('Admin sửa Ngày nhận của món lùi 100 ngày, xem Cần chú ý › Lưu kho lâu.',
              'Cần nhóm chốt: tính từ Ngày nhận hay từ lần cuối món về kệ. Hiện tính theo lần cuối về kệ (G17).'),
    'CB-11': ('Admin xem Cấu hình cảnh báo và trang Cần chú ý.', 'Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12). Hiện chỉ có mốc cam và đỏ.'),
    'CB-13': ('Admin mở sửa đơn vị có Ngày mở bao bì, bấm "Xoá ngày", Lưu, mở lại.', 'Ngày mở trống. **Ví dụ:** lỡ điền ngày mở 15/11 cho hộp chưa mở, bấm xoá rồi Lưu, mở lại vẫn thấy 15/11 (G18).'),
    'PP-06': ('(1) Đăng nhập Khang: menu không có tab Nhân viên, phần này **đúng**. (2) Dán link `sampleflow.trysyncore.xyz/staff/mine/staff` vào thanh địa chỉ, Enter.',
              'Bị đưa về Tổng quan, giống khi Khang mở `/head`. Hiện trang vẫn mở, bấm Thêm còn hiện danh sách người để chọn. Chưa bấm xác nhận nên chưa biết hệ thống có cho thêm thật không. Lỗi nhẹ: dùng bình thường không gặp, chỉ gặp khi biết link (G6).'),
    'PP-18': ('Đăng nhập Khang, tạo yêu cầu mượn, bấm Duyệt ở phiếu đó.', 'Phiếu chuyển sang Đã duyệt (chốt 04/12: ai cũng duyệt được).'),
}
NOTES['PP-24b'], NOTES['PP-24a'], NOTES['PC-36*'] = NOTES['PC-57'], NOTES['PC-56'], NOTES['MF-12d']
MARK = '**Cách test:**'


def detail(tc, mark, note):
    """Ghi chú kèm chi tiết, dùng được trong ô bảng markdown."""
    if 'Đạt' == mark.split(' ', 1)[-1] or tc not in NOTES or MARK in note:
        return note
    how, want = NOTES[tc]
    return f'{note}<br>{MARK} {how}<br>**Đúng ra:** {want}'


def annotate(text, extra=None):
    """Thêm chi tiết vào báo cáo đã viết. extra: {mã: nguyên nhân riêng của lần chạy đó}."""
    out = []
    for l in text.split('\n'):
        c = l.split(' | ')
        if l.startswith('| ') and len(c) == 5 and ('Không đạt' in c[3] or 'Cần xem' in c[3]):
            tc, note = c[0][2:].strip(), c[4].rstrip().removesuffix('|').rstrip()
            if extra and tc in extra and extra[tc] not in note:
                note += f'<br>**Vì sao lần này:** {extra[tc]}'
            c[4] = detail(tc, c[3], note) + ' |'
            l = ' | '.join(c)
        out.append(l)
    return '\n'.join(out)


if __name__ == '__main__':
    for f in map(pathlib.Path, sys.argv[1:]):
        f.write_text(annotate(f.read_text(encoding='utf-8')), encoding='utf-8')
