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
    'PP-10b': ('Hàng không thẻ bị đếm nhầm vào ô Thẻ riêng',
        'Ở trang Đơn vị, hàng nhập theo cách Không thẻ lại nằm trong ô Thẻ riêng. Ô Không thẻ luôn là 0. Trước khi có flow gắn thẻ theo nhóm, chỗ này đếm đúng.',
        'Nhập 2 chai không dán thẻ. Hai chai có nhãn MÃ TẠO, tồn kho tăng đúng 2. Nhưng ô Thẻ riêng tăng từ 4 lên 6, ô Không thẻ vẫn là 0, bấm vào thì trống.',
        'Nhân viên tưởng món nào cũng có thẻ để quét, và không lọc ra được hàng không thẻ để đếm tay.',
        ['Món nhãn MÃ TẠO tính vào ô Không thẻ, món nhãn EPC tính vào ô Thẻ riêng.',
         'Dòng đầu trang "N thẻ đã gán · M hàng không thẻ" cũng đếm theo cách này.',
         'Sửa cả những món không thẻ đã nhập trước đó.'],
        ['Trang Đơn vị, nhớ số ở ô Thẻ riêng và Không thẻ.', 'Bấm Gắn thẻ, chọn Không thẻ, nhập 1 món rồi lưu.',
         'Quay lại trang Đơn vị: ô Không thẻ phải tăng 1, ô Thẻ riêng giữ nguyên.', 'Bấm ô Không thẻ: phải thấy món vừa nhập.']),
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
TAI_KHOAN = {'ST-13': 'pic_phu', 'ST-06': 'pic_phu', 'UAT-AD-01.3': 'admin'}


def _p(v):
    if isinstance(v, str):
        return f'<p>{html.escape(v, quote=False)}</p>'
    return '<ol>' + ''.join(f'<li><p>{html.escape(x, quote=False)}</p></li>' for x in v) + '</ol>'


def than(tc, tai_khoan='', anh=''):
    """Mô tả HTML của một việc có trong VIEC. anh: khối ảnh người dùng đã chèn, giữ nguyên."""
    out = ''
    for ten, v in zip(PHAN, VIEC[tc][1:]):
        out += f'<p><strong>{ten}</strong></p>' + _p(v) + (anh if ten == 'Ví dụ' else '')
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
            moi = {'name': f'[Test {tc}] {VIEC[tc][0]}', 'description_html': than(tc, hub.NAMES[TAI_KHOAN.get(tc, 'lucky')], anh)}
            if not xem:
                hub._call(page, 'PATCH', url, moi)
                lai = hub._call(page, 'GET', url)
                assert lai['name'] == moi['name'] and VIEC[tc][1][:30] in html.unescape(lai['description_html']), i['sequence_id']
                assert lai['description_html'].count('<image-component') == cu.count('<image-component'), 'mất ảnh'
            print(i['sequence_id'], moi['name'], f'· {cu.count("<image-component")} ảnh', '(chỉ xem)' if xem else '· đã cập nhật')
        b.close()


if __name__ == '__main__':
    main()
