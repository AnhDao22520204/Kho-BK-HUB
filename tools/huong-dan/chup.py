# -*- coding: utf-8 -*-
"""Chụp ảnh staging cho bài hướng dẫn: tự đánh số, thay tên người và hàng test, che số điện thoại.

python tools/huong-dan/chup.py                 chụp mọi ảnh chỉ-xem
python tools/huong-dan/chup.py tong-quan shop   chụp riêng vài bài
python tools/huong-dan/chup.py --ghi            ảnh cần thao tác thật (món TEST-AUTO, tự hoàn tác); cần staging rảnh
"""
import os, pathlib, re, sys, traceback
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'staging'))
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
from common import AUTH, HUB, TAG, WriteLog, goto
import flows

ANH = HUB / 'docs' / 'huong-dan' / 'anh'
LOCK = AUTH.parent / 'staging.lock'
UNIT = '534600000000000000000018'
DUNG = '534600000000000000000012'                        # món TEST-AUTO luôn nằm trong kho, để mở hộp thoại mà không lưu
CLEAN = r'''()=>{const R=[[/TEST-AUTO Sản phẩm kiểm thử harness/g,'Son dưỡng Dove (hàng mẫu)'],[/TEST-AUTO Người mượn kiểm thử/g,'Người mượn A'],
[/Thu Trang/g,'Người mượn B'],[/^\s*tú\s*$/g,'Người mượn C'],[/TEST-AUTO Người nhận kiểm thử/g,'Kho brand Dove'],[/TEST-AUTO: kiểm thử luồng cho mượn/g,'Quay review'],
[/TEST-AUTO: mang ra studio bởi harness test/g,'Live tối'],[/Dữ liệu do harness test tự động tạo\. Không dùng cho hàng thật\./g,'Hàng mẫu'],[/TEST-AUTO: [^\n]*/g,'Ghi chú mẫu'],
[/TEST-AUTO-VD-/g,'VD-'],[/TEST-AUTO-(\d+)-(\d+)/g,'VD$1$2'],[/[\w.]+@sampleflow\.local/g,'ten@congty.vn'],[/\b0\d{3}[ .]?\d{3}[ .]?\d{3}\b/g,'09xx xxx xxx'],
[/\bKhang\b/g,'PIC phụ A'],[/\bPhung\b/g,'Quản kho A'],[/\bKoc test\b/g,'Người mượn D']];
const f=t=>{for(const[a,b]of R)t=t.replace(a,b);return t};const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const t=f(n.nodeValue);if(t!==n.nodeValue)n.nodeValue=t}
document.querySelectorAll('input,textarea').forEach(e=>{const t=f(e.value||'');if(t!==e.value)e.value=t})}'''
BADGE = '''a=>{document.querySelectorAll('.hd-so').forEach(e=>e.remove());for(const[n,x,y]of a){const d=document.createElement('div');d.className='hd-so';d.textContent=n;
d.style.cssText=`position:absolute;left:${x-12}px;top:${y-12}px;width:24px;height:24px;border-radius:50%;background:#d7263d;color:#fff;font:700 14px/22px Segoe UI,sans-serif;text-align:center;border:1.5px solid #fff;z-index:2147483647;box-sizing:border-box;pointer-events:none`;document.body.appendChild(d)}}'''


class May:
    """Một cửa sổ đăng nhập sẵn bằng tài khoản `acc`."""
    def __init__(self, browser, acc, h=900):
        self.p = browser.new_context(storage_state=str(AUTH / f'{acc}.json'), viewport={'width': 1360, 'height': h}).new_page()
        self.p.set_default_timeout(9000)
        if '--ghi' not in sys.argv:                      # chỉ xem: có nút chạy ngay không hỏi lại (Khôi phục vai trò, Không đăng ký thẻ) nên chặn mọi lệnh ghi
            self.p.context.route('**/api/**', lambda r: r.continue_() if r.request.method in ('GET', 'HEAD', 'OPTIONS') or r.request.url.endswith('/samples/lookup')
                                 else (print('ĐÃ CHẶN', r.request.method, r.request.url[-70:], flush=True), r.abort()))

    def mo(self, path, wait=2500):
        goto(self.p, path, wait=wait)
        if '/login' in self.p.url:                       # staging thỉnh thoảng đá ra trang đăng nhập: thử lại một lần
            self.p.wait_for_timeout(4000)
            goto(self.p, path, wait=wait)
        assert '/login' not in self.p.url, 'bị đưa ra trang đăng nhập'

    def hop(self):
        return self.p.locator('[role=dialog],[role=alertdialog]').last

    def chu(self, t, trong=None, i=0):
        return (trong or self.p.locator('main')).get_by_text(re.compile(rf'^\s*{re.escape(t)}\s*\*?\s*$', re.I)).nth(i)      # không phân biệt hoa thường, bỏ dấu * bắt buộc

    def o(self, ph):
        return self.p.get_by_placeholder(ph).first

    def nut(self, t, trong=None, i=0):
        return (trong or self.p.locator('main')).get_by_role('button', name=t).nth(i)

    def chup(self, ten, so=(), cat=None, cao=None):
        """so: danh sách locator, đánh số 1, 2, 3… ; mỗi phần tử là locator hoặc (locator, 'phai').
        cat: None = cả màn hình; 'hop' = chỉ hộp thoại; 'main' = bỏ menu trái. cao: cắt bớt chiều cao."""
        p = self.p
        p.evaluate(CLEAN)
        p.mouse.move(5, 895)
        pts = []
        for n, m in enumerate(so, 1):
            loc, pos = m if isinstance(m, tuple) else (m, 'trai')
            try:
                b = loc.first.bounding_box(timeout=3000)
            except Exception:
                b = None
            assert b, f'{ten}: không thấy số {n}'
            nhan = loc.first.evaluate("e=>!e.closest('button,a,input,select,textarea,[role=tab],[role=menuitem]')||(e.tagName=='SPAN'&&!!e.closest('[role=combobox]'))")
            if nhan and pos == 'trai':                   # nhãn chữ: đặt số bên trái, không che chữ
                pts.append([n, max(13, b['x'] - 12), b['y'] + b['height'] / 2])
                continue
            x = b['x'] + b['width'] + 4 if pos == 'phai' else b['x'] + b['width'] - 40 if pos == 'trong' else b['x'] - 2
            y = b['y'] + (b['height'] / 2 if pos in ('phai', 'trong') else 0)
            pts.append([n, max(13, min(x, 1346)), max(13, y)])
        sy = p.evaluate('scrollY')
        p.evaluate(BADGE, [[n, x, y + sy] for n, x, y in pts])
        v = p.viewport_size
        clip = {'x': 0, 'y': 0, 'width': v['width'], 'height': min(cao or v['height'], v['height'])}
        if cat == 'main':
            clip = {'x': 224, 'y': 0, 'width': v['width'] - 224, 'height': clip['height']}
        if cat == 'hop':
            b = self.hop().bounding_box()
            x, y = max(0, b['x'] - 22), max(0, b['y'] - 22)
            clip = {'x': x, 'y': y, 'width': min(v['width'] - x, b['width'] + 44), 'height': min(v['height'] - y, b['height'] + 44)}
        p.screenshot(path=str(ANH / f'{ten}.png'), clip=clip)
        p.evaluate(BADGE, [])
        print('ảnh', ten, flush=True)


# ------------------------------------------------------------ các bài chỉ xem
def tong_quan(B):
    k = B('khang', 1080); k.mo('/staff', 4000)
    c = k.chu
    k.chup('tong-quan-1', [c('Thẻ RFID đã gán'), c('Sản phẩm'), c('Sắp hết hạn ≤ 90 ngày'), c('Thẻ đang mượn'), c('Tồn kho'), c('Mục đích sử dụng'),
                           c('Sản phẩm theo shop'), c('Thẻ theo trạng thái'), c('Cần chú ý'), c('Hoạt động gần đây')], cao=1060)
    h = B('phung', 1080); h.mo('/head', 4000)
    h.chup('tong-quan-2-quan-kho', [h.nut('Toàn kho')], cat='main', cao=260)
    k.p.get_by_role('tab', name='Đang mượn / thất lạc').click(); k.p.wait_for_timeout(1500)
    k.chup('tong-quan-3-chu-y', [k.p.get_by_role('tab', name=t) for t in ('Sắp hết hạn', 'Lưu kho lâu', 'Đang ở studio', 'Vận chuyển', 'Đang mượn / thất lạc')], cat='main', cao=1060)


def ton_kho(B):
    k = B('khang', 1060); k.mo('/staff/stock', 4000); c = k.chu
    k.chup('ton-kho-1', [k.p.locator('main select').first, k.p.get_by_role('tab', name='Ngày').or_(k.nut('Ngày')).first, k.p.locator('main input').first, k.nut('Xuất Excel'), c('Đang trong kho'), c('Đã xuất, chưa về'), c('Thất lạc'),
                         c('Tổng đang theo dõi'), c('Trong 30 ngày qua'), c('Biến động tồn kho'), c('Đối soát tồn trong kỳ'), c('Nhật ký ra / vào kho')], cao=1050)
    k.p.get_by_text('Nhật ký ra / vào kho', exact=True).scroll_into_view_if_needed()
    k.p.evaluate("()=>{const e=[...document.querySelectorAll('main *')].find(x=>x.children.length==0&&x.textContent.trim()=='Nhật ký ra / vào kho');window.scrollBy(0,e.getBoundingClientRect().top-70)}")
    k.p.wait_for_timeout(500)
    k.chup('ton-kho-2-nhat-ky', [k.p.locator('main select', has=k.p.locator('option', has_text='Mọi nghiệp vụ')).last, k.p.get_by_placeholder(re.compile('Tìm sản phẩm, mã thẻ')), c('Nghiệp vụ'), c('Từ → Đến'), c('Thay đổi'), c('Tồn trước → sau'), c('Người thực hiện')], cat='main', cao=560)


def tra_cuu(B):
    k = B('khang', 900); k.mo('/staff/search')
    k.p.locator('main textarea, main input').first.fill(UNIT); k.p.keyboard.press('Enter'); k.p.wait_for_timeout(2500)
    k.chup('tra-cuu-1', [k.p.locator('main textarea, main input').first, k.nut('Thêm EPC'), k.nut('Nhập nhiều EPC'), k.nut('Xoá'), k.chu('Xem đơn vị'),
                         k.p.get_by_role('tab').first, k.nut('Bỏ chọn'), k.p.locator('main tbody tr').first], cao=840)


def san_pham(B):
    h = B('phung', 900); h.mo('/head/samples')
    h.o('Tìm theo SKU, tên, EPC, ID Shopee, thương hiệu, ngành hàng…').fill('Dove'); h.p.wait_for_timeout(2000)
    s = h.p.locator('main select')
    h.chup('san-pham-1', [h.o('Tìm theo SKU, tên, EPC, ID Shopee, thương hiệu, ngành hàng…'), s.first, h.chu('Mọi thương hiệu'), h.chu('Tất cả PIC'), h.chu('Mọi ngành hàng'), h.chu('Mọi nhãn'),
                          s.nth(1), h.p.get_by_placeholder(re.compile('Hết hạn trong')), h.p.locator('main thead th').nth(1), h.chu('Số đơn vị'), h.chu('Tồn kho')], cao=700)
    k = B('khang', 1300); k.mo('/staff/samples/5dd192a3-9468-406a-99b6-bd33f27b95d8', 3500)
    k.chup('san-pham-2-chi-tiet', [k.chu('Yêu cầu mượn'), k.chu('Thêm đơn vị'), k.chu('ĐỊNH DANH'), k.chu('NGÀNH HÀNG & BÁN'), k.chu('PHỤ TRÁCH, LƯU KHO & TÌNH TRẠNG'), k.chu('Danh sách thẻ EPC'),
                                   (k.p.locator('main tbody tr').first.locator('button').last, 'trai')], cat='main', cao=1080)


def tao_san_pham(B):
    h = B('phung', 1260); h.mo('/head/samples/new'); c = h.chu
    h.chup('tao-san-pham-1', [h.nut('Mã vạch'), h.nut('Gợi ý AI'), h.nut('Chụp ảnh'), c('Tải lên'), c('Link ảnh sản phẩm'), h.o('Nhập hoặc chọn gợi ý'), c('Mã canonical'), h.chu('Chọn thương hiệu…'),
                              c('Đơn vị tính'), h.o('Thông tin khác cho người dùng hàng…'), h.chu('Chọn shop'), c('Giá niêm yết'), c('Giá deal'), c('Link Shopee'), c('Shopee Item ID'), h.p.get_by_role('button', name='Tạo sản phẩm mới').last], cat='main', cao=1250)


def don_vi(B):
    k = B('khang', 900); k.mo('/staff/mine/units')
    k.p.locator('tr').filter(has_text=DUNG).locator('[role=checkbox], input[type=checkbox]').first.click(); k.p.wait_for_timeout(500); k.p.evaluate('scrollTo(0,0)')
    c = k.chu
    k.chup('don-vi-1', [k.chu('Nhập hàng không thẻ'), k.chu('Gắn thẻ'), k.p.get_by_placeholder(re.compile('Dán hoặc nhập EPC')), (k.nut(re.compile('^Không thẻ')), 'phai'), c('Mọi trạng thái'),
                        k.p.get_by_placeholder(re.compile('Hết hạn trong')), k.p.get_by_placeholder(re.compile('Chưa quét trong')), c('Thêm từ ngày'), k.nut('Gỡ'), k.nut('Báo thất lạc'), k.nut('Tiêu hủy'),
                        k.nut('Báo đã tìm thấy'), k.nut('Xuất'), k.nut('Trả về kho')], cao=800)
    k.nut('Xuất').click(); k.p.wait_for_timeout(700)
    m = k.p.locator('[role=menu]').last
    k.chup('don-vi-2-xuat', [m.get_by_role('menuitem', name=t) for t in ('Phiếu vận chuyển', 'Mang ra studio', 'Cho mượn', 'Xuất kho')], cat='main', cao=620)
    k.p.keyboard.press('Escape'); k.p.wait_for_timeout(400)
    k.nut('Xuất').click(); k.p.wait_for_timeout(500); k.p.locator('[role=menu]').last.get_by_role('menuitem', name='Xuất kho').click(); k.p.wait_for_timeout(1200)
    c = k.chu
    k.chup('don-vi-5-xuat-kho', [k.p.locator('main select').first, k.p.locator('main textarea').first, k.nut(re.compile('^Xuất 1'))], cat='main', cao=540)
    k.mo('/staff/mine/units'); r = k.p.locator('tr').filter(has_text=DUNG).first
    for viec, ten in (('Tiêu hủy', 'don-vi-6-tieu-huy'), ('Báo thất lạc', 'don-vi-7-that-lac')):
        r.get_by_role('button', name=re.compile('Thao tác')).click(); k.p.wait_for_timeout(500)
        k.p.locator('[role=menuitem]').filter(has_text=viec).first.click(); k.p.wait_for_timeout(1000)
        print('   hộp', viec, ':', ' / '.join(k.hop().inner_text().split('\n')))
        k.chup(ten, [], cat='hop'); k.p.keyboard.press('Escape'); k.p.wait_for_timeout(500)
    k.mo('/staff/waiting/new', 3500); k.p.evaluate('scrollTo(0,0)')
    k.chup('don-vi-8-gan-the', [k.chu('Tự lưu'), k.nut('Chọn lại thẻ'), k.chu('Chọn từ danh sách')], cat='main', cao=620)
    k.mo(f'/staff/samples/5dd192a3-9468-406a-99b6-bd33f27b95d8/units/{DUNG}/edit', 4000)
    k.chup('don-vi-9-sua', [], cat='main')
    k.mo('/staff/waiting/untagged')
    k.p.set_viewport_size({'width': 1360, 'height': 1340}); k.p.wait_for_timeout(600)
    k.chup('don-vi-3-nhap-khong-the', [c('Số lượng'), k.chu('Chọn từ danh sách'), k.nut('Chụp ảnh'), c('Phân loại size, màu...'), c('Ngày nhận'), c('Mã vận đơn nhận'),
                                       c('Khu vực'), c('Mục đích sử dụng'), c('Tình trạng nhận'), c('Hạn sử dụng'), c('Ngày mở bao bì / bóc seal'), c('Thời hạn sau mở (PAO)'), k.nut('Thêm đơn vị')], cat='main', cao=1330)
    k.p.set_viewport_size({'width': 1360, 'height': 1500})
    k.mo(f'/staff/samples/5dd192a3-9468-406a-99b6-bd33f27b95d8/units/{UNIT}', 5000)
    k.chup('don-vi-4-chi-tiet', [k.chu('Sửa thông tin'), k.chu('ĐỊNH DANH'), k.chu('NGÀNH HÀNG & BÁN'), k.chu('PHỤ TRÁCH, LƯU KHO & TÌNH TRẠNG'), k.chu('LỊCH SỬ THẺ'),
                                 k.p.locator('main').get_by_text(re.compile('CÁC THẺ CÙNG SẢN PHẨM', re.I)).first], cat='main', cao=1490)


def khoan_muon(B):
    k = B('khang', 900); k.mo('/staff/mine/loans'); s = k.p.locator('main select')
    k.p.locator('main tbody tr').first.locator('[role=checkbox], input[type=checkbox]').first.click(); k.p.wait_for_timeout(400)
    k.chup('khoan-muon-1', [k.chu('Tạo yêu cầu mượn'), k.p.get_by_placeholder(re.compile('Người mượn, tên')), s.nth(0), s.nth(1), s.nth(2), k.chu('Mọi thương hiệu'), k.nut('Xoá'), k.nut('Duyệt'),
                            k.nut('Từ chối'), k.nut('Huỷ'), k.nut('Bàn giao'), k.nut('Ký nhận'), k.nut('Ghi nhận trả'), k.p.get_by_role('tab').first], cao=620)
    k.mo('/staff/loans/new')
    flows._pick(k.p, k.p.get_by_text('Tìm theo tên hoặc số điện thoại…', exact=True).first, flows.BORROWER)
    k.p.get_by_label('Mục đích').fill('Quay review')
    x = k.p.get_by_label('Quét hoặc gõ thẻ'); x.fill(DUNG); x.press('Enter'); k.p.wait_for_timeout(1500)
    k.chup('khoan-muon-2-tao', [k.chu('Người mượn'), k.chu('Mục đích'), k.chu('Hạn trả'), k.chu('Quét hoặc gõ thẻ'), k.chu('Hoặc chọn theo sản phẩm'),
                                k.p.locator('main').get_by_text(re.compile('^1 sản phẩm')).first, k.nut(re.compile('^Gửi yêu cầu'))], cat='main', cao=860)


def van_chuyen(B):
    k = B('khang', 900); k.mo('/staff/mine/shipments')
    k.p.locator('main tbody tr').first.locator('[role=checkbox], input[type=checkbox]').first.click(); k.p.wait_for_timeout(400)
    k.chup('van-chuyen-1', [k.chu('Tạo phiếu vận chuyển'), k.p.get_by_placeholder(re.compile('Mã phiếu')), k.p.locator('main select').first, k.nut('Giao cho vận chuyển'), k.nut('Đang giao'), k.nut('Đã giao'),
                            k.nut('Huỷ phiếu'), k.p.get_by_role('tab').first, k.chu('Mã')], cao=560)
    k.mo('/staff/shipments/new'); x = k.o('Quét hoặc gõ EPC…'); x.fill(DUNG); x.press('Enter'); k.p.wait_for_timeout(1500)
    k.chup('van-chuyen-2-quet', [x, k.nut('Thêm'), k.chu('Không có thẻ? Chọn theo sản phẩm'), k.p.locator('main').get_by_text(re.compile('^Đã quét')).first, k.nut('Tạo phiếu vận chuyển')], cat='main', cao=520)
    k.p.set_viewport_size({'width': 1360, 'height': 2300})
    k.nut('Tạo phiếu vận chuyển').click(); k.p.wait_for_timeout(2500); d = k.hop()
    d.locator('select', has=k.p.locator('option', has_text='Trả brand')).first.select_option(label='Trả brand'); k.p.wait_for_timeout(400)
    d.get_by_label('Tên người nhận').fill('Kho brand Dove')
    p_css = '.leaflet-container{display:none!important}[role=dialog]{max-height:none!important}[role=dialog] *{max-height:none!important}'
    k.p.add_style_tag(content=p_css); k.p.wait_for_timeout(500)      # ẩn bản đồ, bung hết chiều dài hộp
    k.chup('van-chuyen-3-tao', [k.chu('Lý do', d), k.chu('Người gửi & lấy hàng', d), k.chu('Tên người nhận', d), k.chu('Kiện hàng', d), k.chu('Đơn vị vận chuyển', d), k.chu('Mã vận đơn', d), k.chu('Link theo dõi', d), k.chu('Ghi chú', d), d.get_by_role('button', name=re.compile('^Tạo phiếu'))], cat='hop')
    from PIL import Image                                       # hộp quá dài: cắt đôi ngay trên mục Kiện hàng cho dễ đọc
    f = ANH / 'van-chuyen-3-tao.png'; i = Image.open(f); moc = int(k.chu('Kiện hàng', d).bounding_box()['y'] - d.bounding_box()['y'] + 22 - 24)
    i.crop((0, 0, i.width, moc)).save(ANH / 'van-chuyen-3a-nguoi-nhan.png'); i.crop((0, moc, i.width, i.height)).save(ANH / 'van-chuyen-3b-kien-hang.png'); i.close(); f.unlink()


def nguoi_muon(B):
    h = B('phung', 900); h.mo('/head/borrowers')
    h.chup('nguoi-muon-1', [h.nut('Thêm người mượn'), h.p.locator('main input').first, h.p.locator('main select').first, h.nut('Xoá'), h.chu('Đang mượn'), h.chu('Trạng thái'), h.nut('Sửa')], cao=480)
    h.nut('Thêm người mượn').click(); h.p.wait_for_timeout(900); d = h.hop()
    h.chup('nguoi-muon-2-them', [d.get_by_text('Tên', exact=True), d.get_by_text('Loại', exact=True), d.get_by_text('Số điện thoại', exact=True), d.get_by_role('button', name='Thêm người mượn')], cat='hop')
    h.p.keyboard.press('Escape'); h.mo('/head/borrowers')
    h.p.get_by_text('TEST-AUTO Người mượn kiểm thử').first.click(); h.p.wait_for_timeout(2500)
    h.chup('nguoi-muon-3-ho-so', [h.chu('lượt đang mượn'), h.chu('lần trễ hạn'), h.chu('lượt mượn tổng cộng'), h.chu('Đang mượn'), h.chu('Ghi chú hư hỏng'), h.chu('Lượt mượn trước')], cat='main', cao=880)


def shop(B):
    h = B('phung', 900); h.mo('/head/shops')
    r = h.p.locator('main tbody tr').first
    h.chup('shop-1', [h.nut('Thêm shop'), h.p.locator('main input').first, h.chu('Tất cả PIC'), h.nut('Xóa'), h.nut(re.compile('^Chọn tất cả')), h.nut('Gán PIC'), r.get_by_text(re.compile('^Sản phẩm')),
                      r.get_by_text(re.compile('^Đơn vị')), r.get_by_role('button', name='Sửa'), r.get_by_role('button', name='Xoá')], cao=560)
    h.nut('Thêm shop').click(); h.p.wait_for_timeout(900); d = h.hop(); x = lambda t: d.get_by_text(t, exact=True)
    h.chup('shop-2-them', [x('Tên'), x('Id shop Shopee'), x('Ngành hàng'), x('Người phụ trách (PIC)'), d.get_by_role('button', name='Thêm shop')], cat='hop')


def thuong_hieu(B):
    h = B('phung', 900); h.mo('/head/brands'); r = h.p.locator('main tbody tr').first
    h.chup('thuong-hieu-1', [h.nut('Thêm thương hiệu'), h.p.locator('main input:not([type=checkbox])').first, h.nut('Xóa'), h.nut(re.compile('^Chọn tất cả')), r.get_by_text(re.compile('^Sản phẩm')), r.get_by_text(re.compile('^Đơn vị')),
                             r.get_by_role('button', name='Sửa'), r.get_by_role('button', name='Xóa')], cao=480)


def nhan_vien(B):
    l = B('lucky', 900); l.mo('/staff/mine/staff')
    l.chup('nhan-vien-1', [l.nut('Thêm'), l.nut(re.compile('^Gỡ')), l.chu('Tên'), l.chu('Vai trò'), l.chu('Shop'), l.nut('Thao tác cho')], cao=300)
    l.nut('Thêm').click(); l.p.wait_for_timeout(900)
    l.chup('nhan-vien-2-them', [], cat='hop')


BAI = {f.__name__.replace('_', '-'): f for f in (tong_quan, ton_kho, tra_cuu, san_pham, tao_san_pham, don_vi, khoan_muon, van_chuyen, nguoi_muon, shop, thuong_hieu, nhan_vien)}


# ------------------------------------------------------------ ảnh cần ghi dữ liệu thật: món TEST-AUTO, xong là trả về như cũ
def ghi(b):
    log = WriteLog()
    k = May(b, 'khang'); p = k.p
    p.set_default_timeout(15000)

    def dong():
        return flows._loan_row(p)

    def hop_cho_muon(nut, ten, so=lambda d: []):
        dong().get_by_role('button', name=nut).first.click(); p.wait_for_timeout(1300)
        print('   hộp', ten, ':', ' / '.join(k.hop().inner_text().split('\n')), flush=True)
        if 'ban-giao' in ten:                                  # hộp Bàn giao có mã QR và link ký: làm mờ, không đưa vào tài liệu
            p.evaluate("()=>{const d=[...document.querySelectorAll('[role=dialog]')].pop();d.querySelectorAll('canvas,img,svg,input').forEach(e=>{if(e.getBoundingClientRect().width>100&&(e.tagName!='INPUT'||/^http/.test(e.value)))e.style.filter='blur(9px)'})}")
        k.chup(ten, so(k.hop()), cat='hop')
        p.keyboard.press('Escape'); p.wait_for_timeout(600)

    if 'chờ duyệt' not in dong().inner_text().lower():           # chạy dở lần trước thì làm tiếp phiếu đó
        r, _ = flows.loan_create(p, log, code=DUNG); print(r.ok, r.note)
    k.mo('/staff/mine/loans'); k.p.get_by_role('tab', name='Chờ duyệt').click(); p.wait_for_timeout(1500)
    o = p.locator('main tbody tr').filter(has_text=flows.BORROWER).first
    print('   nút trên dòng:', [x.inner_text() or x.get_attribute('aria-label') for x in o.get_by_role('button').all()])
    o.locator('[role=checkbox], input[type=checkbox]').first.click(); p.wait_for_timeout(500)
    k.chup('khoan-muon-3-cho-duyet', [p.locator('main tbody tr [role=checkbox], main tbody tr input[type=checkbox]').first, k.nut('Duyệt'), k.nut('Từ chối'), k.nut('Huỷ')], cat='main', cao=480)
    for nut, ten in (('Từ chối', 'khoan-muon-5-tu-choi'), ('Huỷ', 'khoan-muon-8-huy')):
        k.nut(nut).click(); p.wait_for_timeout(1200)
        print('   hộp', ten, ':', ' / '.join(k.hop().inner_text().split('\n')), flush=True)
        k.chup(ten, [], cat='hop'); p.keyboard.press('Escape'); p.wait_for_timeout(600)
    hop_cho_muon('Duyệt', 'khoan-muon-4-duyet')
    print(flows.loan_approve(p, log).note)
    hop_cho_muon('Bàn giao', 'khoan-muon-6-ban-giao', lambda d: [k.chu(x, d) for x in ('Đơn vị', 'Hoặc quét / gõ EPC', 'Lúc bàn giao', 'Biên bản bàn giao', 'Chữ ký người mượn (không bắt buộc)')]
                 + [d.get_by_role('button', name=x) for x in ('Tạo mã mới', 'Bàn giao đơn vị')])
    print([x.note for x in flows.loan_handover(p, log, code=DUNG)])
    hop_cho_muon(re.compile('Ghi nhận trả|Nhận trả'), 'khoan-muon-7-nhan-tra')
    print(flows.loan_return(p, log).note)
    # phiếu vận chuyển: tạo, xem trang chi tiết, mở hộp huỷ, huỷ
    k.mo('/staff/shipments/new'); x = k.o('Quét hoặc gõ EPC…'); x.fill(DUNG); x.press('Enter'); p.wait_for_timeout(1500)
    k.nut('Tạo phiếu vận chuyển').click(); p.wait_for_timeout(1500); d = k.hop()
    d.locator('select', has=p.locator('option', has_text='Trả brand')).first.select_option(label='Trả brand')
    d.get_by_label('Tên người nhận').fill(f'{TAG} Người nhận kiểm thử')
    d.locator('select', has=p.locator('option', has_text='Tài xế riêng')).first.select_option(label='Tài xế riêng')
    d.get_by_label('Ghi chú', exact=True).fill(f'{TAG}: chụp ảnh hướng dẫn, sẽ huỷ ngay')
    d.get_by_role('button', name=re.compile(r'^Tạo phiếu')).click(); p.wait_for_timeout(3000)
    log.add('khang', 'Tạo phiếu vận chuyển', f'Trả brand, 1 món (mã {DUNG})', 'Huỷ ở bước sau')
    url = p.url
    print('   phiếu:', url, [n.inner_text() for n in p.locator('main').get_by_role('button').all()])
    k.chup('van-chuyen-4-chi-tiet', [k.chu('Thao tác'), k.chu('Thông tin'), p.locator('main').get_by_text(re.compile('^Ảnh & video')).first, p.locator('main').get_by_text(re.compile(r'^Đơn vị \(')).first, k.chu('Lịch sử')], cat='main', cao=880)
    print('   khi phiếu đang chuẩn bị:', flows.counts(p), [' '.join(t.split())[:160] for t in p.context.pages[0].locator('tr').filter(has_text=DUNG).all_inner_texts()])
    k.mo('/staff/mine/units'); print('   dòng:', ' '.join(p.locator('tr').filter(has_text=DUNG).first.inner_text().split())[:160])
    p.goto(url); p.wait_for_timeout(2500)
    k.nut(re.compile('Huỷ phiếu')).click(); p.wait_for_timeout(1200); d = k.hop()
    print('   hộp huỷ:', ' / '.join(d.inner_text().split('\n')))
    k.chup('van-chuyen-5-huy', [], cat='hop')
    t = d.locator('textarea, input[type=text]')
    if t.count():
        t.first.fill(f'{TAG}: dọn dữ liệu kiểm thử')
    d.get_by_role('button', name=re.compile('^(Huỷ phiếu|Xác nhận)')).last.click(); p.wait_for_timeout(2500)
    log.add('khang', 'Huỷ phiếu vận chuyển', url[-12:], '(đây là bước hoàn tác)')
    print('Cuối cùng trong kho:', flows.unit_codes(p))
    for r in log.rows:
        print('GHI', r)


def main():
    ANH.mkdir(parents=True, exist_ok=True)
    chon = [a for a in sys.argv[1:] if not a.startswith('--')] or list(BAI)
    hong = 0
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        if '--ghi' in sys.argv:
            if LOCK.exists():
                sys.exit('Đang có lượt test chạy trên staging, chờ xong rồi chụp.')
            LOCK.write_text(str(os.getpid()))
            try:
                ghi(b)
            finally:
                LOCK.unlink(missing_ok=True)
            return 0
        for ten in chon:
            mo = []
            def B(acc, h=900):
                m = May(b, acc, h); mo.append(m); return m
            try:
                BAI[ten](B)
            except Exception as e:
                hong += 1
                print('LỖI', ten, str(e).splitlines()[0][:200], flush=True)
                tb = traceback.extract_tb(e.__traceback__); print('   dòng', [x.lineno for x in tb if x.filename.endswith('chup.py')])
            for m in mo:
                m.p.context.close()
        b.close()
    return hong


if __name__ == '__main__':
    sys.exit(main())
