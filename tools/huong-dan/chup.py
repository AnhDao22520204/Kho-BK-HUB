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
from common import AUTH, HUB, RIENG, TAG, WriteLog, goto
import flows

ANH = HUB / 'docs' / 'huong-dan' / 'anh'
LOCK = AUTH.parent / 'staging.lock'
UNIT = '534600000000000000000018'
DUNG = '534600000000000000000012'                        # món TEST-AUTO luôn nằm trong kho, để mở hộp thoại mà không lưu
CLEAN = r'''()=>{const R=[[/TEST-AUTO hồng/g,'Son hồng'],[/TEST-AUTO đỏ/g,'Son đỏ'],[/TEST-AUTO Sản phẩm kiểm thử harness/g,'Son dưỡng Dove (hàng mẫu)'],[/TEST-AUTO Người mượn kiểm thử/g,'Người mượn A'],
__TEN__,[/TEST-AUTO Người nhận kiểm thử/g,'Kho brand Dove'],[/TEST-AUTO: kiểm thử luồng cho mượn/g,'Quay review'],
[/TEST-AUTO: mang ra studio bởi harness test/g,'Live tối'],[/Dữ liệu do harness test tự động tạo\. Không dùng cho hàng thật\./g,'Hàng mẫu'],[/TEST-AUTO: [^\n]*/g,'Ghi chú mẫu'],
[/TEST-AUTO-VD-/g,'VD-'],[/TEST-AUTO-(\d+)-(\d+)/g,'VD$1$2'],[/[\w.]+@sampleflow\.local/g,'ten@congty.vn'],[/\b0\d{3}[ .]?\d{3}[ .]?\d{3}\b/g,'09xx xxx xxx'],
[/TEST-AUTO Mục đích kiểm thử/g,'Tết 2027'],[/\b[0-9a-f]{1,4}(:[0-9a-f]{0,4}){4,}/g,'(địa chỉ mạng)'],[/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f-]{20,}/g,'(mã)'],[/https:\/\/[\w.]+\/api\/[^\s]+/g,'https://…']];
const f=t=>{for(const[a,b]of R)t=t.replace(a,b);return t};const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const t=f(n.nodeValue);if(t!==n.nodeValue)n.nodeValue=t}
document.querySelectorAll('input,textarea').forEach(e=>{const t=f(e.value||'');if(t!==e.value)e.value=t})}'''
CLEAN = CLEAN.replace('__TEN__', ','.join([f"[/{a}/g,'{b}']" for a, b in RIENG['ten']] + [rf"[/^\s*{a}\s*$/g,'{b}']" for a, b in RIENG['ten_nguyen_o']]))   # tên thật ở .claude/rieng.json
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


def the_moi(k, *epcs):
    """Giả lập thẻ máy quét vừa gửi lên: chỉ sửa câu trả lời trong trình duyệt này, không ghi gì lên web."""
    def sua(r):
        if r.request.method != 'GET' or '/files/' in r.request.url:
            return r.fallback()
        x = r.fetch(); d = x.json()
        for s in d['data'] if isinstance(d['data'], list) else [d['data']]:
            s['info'] = {**s.get('info', {}), 'name': '', 'sampleId': None, 'brandId': None, 'categoryId': None, 'details': {}}; s['files'] = []
            m = s['members'][0]
            s['members'] = [{**m, 'id': m['id'][:-1] + str(i), 'epc': e, 'status': 'waiting', 'sample': None} for i, e in enumerate(epcs)]
        r.fulfill(response=x, json=d)
    k.p.route('**/api/v1/tag-registration-sessions**', sua)


# ------------------------------------------------------------ các bài chỉ xem
NHOM = '7E57A01228000000000000A1'                       # thẻ chung TEST-AUTO: 2 đỏ, 11 hồng


def _form_gan_the(B, cach, cao, *epcs):
    k = B('pic_phu', cao); the_moi(k, *epcs); k.mo('/staff/waiting/new', 3500)
    k.chu(cach).click(); k.p.wait_for_timeout(1500)
    return k


def nhap_kho(B):
    """Ba cách gắn thẻ (từ 28/12/2026)."""
    k = B('pic_phu', 900); k.mo('/staff/mine/units', 3000)
    k.p.locator('main').evaluate("()=>document.querySelectorAll('main tbody tr').forEach(r=>{if(!r.textContent.includes('TEST-AUTO'))r.remove()})")
    k.chup('don-vi-1', [k.chu('Gắn thẻ'), k.p.get_by_placeholder(re.compile('Dán hoặc nhập EPC')), k.nut(re.compile('^Thẻ riêng')), k.nut(re.compile('^Thẻ chung')), k.nut(re.compile('^Không thẻ')),
                        k.chu('Mọi trạng thái'), k.chu('NHÓM')], cao=800)
    k.mo('/staff/mine/units', 3000)                          # menu Xuất: đánh dấu một món riêng đang trong kho, nằm ngoài khung ảnh
    k.p.locator('main tbody tr').filter(has_text='Trong kho').filter(has_not_text='NHÓM').first.locator('[role=checkbox], input[type=checkbox]').first.click(); k.p.wait_for_timeout(400)
    k.p.evaluate('scrollTo(0,0)'); k.nut('Xuất').click(); k.p.wait_for_timeout(700); m = k.p.locator('[role=menu]').last
    k.chup('don-vi-2-xuat', [m.get_by_role('menuitem', name=t) for t in ('Phiếu vận chuyển', 'Mang ra studio', 'Cho mượn', 'Xuất kho')], cat='main', cao=620)
    k = _form_gan_the(B, 'Thẻ riêng', 900, 'E28068940000501234567801', 'E28068940000501234567802')
    k.chup('don-vi-8-gan-the', [k.chu('Thẻ riêng'), k.chu('Thẻ chung'), k.chu('Không thẻ'), k.chu('Đang gán thông tin cho 2 thẻ'), k.nut('Chọn lại thẻ'), k.chu('Chọn từ danh sách')], cat='main', cao=560)
    k = _form_gan_the(B, 'Không thẻ', 1340)
    k.p.set_viewport_size({'width': 1360, 'height': 1340}); c = k.chu
    k.chup('don-vi-3-nhap-khong-the', [c('Số lượng'), k.chu('Chọn từ danh sách'), k.nut('Chụp ảnh'), c('Phân loại size, màu...'), c('Ngày nhận'), c('Mã vận đơn nhận'),
                                       c('Khu vực'), c('Mục đích sử dụng'), c('Tình trạng nhận'), c('Hạn sử dụng'), c('Ngày mở bao bì / bóc seal'), c('Thời hạn sau mở (PAO)'), k.nut('Thêm đơn vị')], cat='main', cao=1330)
    c('Số lượng').locator('xpath=following::input[1]').fill('4')
    k.chup('don-vi-9-khong-the', [c('Không thẻ'), c('Số lượng'), c('Chọn từ danh sách'), c('Khu vực')], cat='main', cao=590)


def nhom(B):
    """Thẻ chung: gắn, nhập bổ sung, trang nhóm, lấy món. Chỉ mở form, không lưu."""
    k = _form_gan_the(B, 'Thẻ chung', 2520, 'E28068940000501234567801'); p = k.p; c = k.chu
    c('Chọn từ danh sách').click(); p.wait_for_timeout(700); p.keyboard.type('TEST-AUTO'); p.wait_for_timeout(1800)
    p.locator('[role=option]').filter(has_text='TEST-AUTO').first.click(); p.wait_for_timeout(1200)
    k.nut('Thêm dòng').click(); p.wait_for_timeout(500)
    for i, (ten, sl) in enumerate((('Son hồng', '7'), ('Son đỏ', '3'))):
        o = p.get_by_placeholder('vd: Son hồng').nth(i); o.fill(ten)
        o.locator('xpath=following::input[1]').fill(sl)
    p.wait_for_timeout(500)
    k.chup('nhom-1-gan-the', [c('Thẻ chung'), c('Đang gán thông tin cho 1 nhóm mới'), c('Chọn sản phẩm của nhóm'), c('Tên phân loại'), c('Số lượng'), c('Tình trạng nhập hàng'), c('Hạn sử dụng'),
                              k.nut('Thêm dòng'), c('Phân loại'), c('Khu vực')], cat='main', cao=2515)
    from PIL import Image                                       # form dài: tách phần đầu và phần Sản phẩm con
    f = ANH / 'nhom-1-gan-the.png'; i = Image.open(f)
    i.crop((0, 0, i.width, 830)).save(ANH / 'nhom-1a-gan-the.png'); i.crop((0, 1118, 660, i.height)).save(ANH / 'nhom-1b-san-pham-con.png'); i.close(); f.unlink()
    k = _form_gan_the(B, 'Thẻ chung', 900, NHOM)
    k.chup('nhom-2-bo-sung', [k.p.locator('main').get_by_text(re.compile('^Nhập bổ sung vào')).first], cat='main', cao=520)
    k = B('pic_phu', 1260); p = k.p; k.mo('/staff/mine/units'); p.locator('tr').filter(has_text=NHOM).first.get_by_text(NHOM).first.click(); p.wait_for_timeout(3000)
    k.chup('nhom-3-chi-tiet', [k.chu('Sửa thông tin'), k.nut('Thao tác'), k.chu('Đang trong kho'), k.chu('Đã ra ngoài kho'), k.chu('HSD lấy trước'), k.chu('SẢN PHẨM CON'), k.chu('Đợt nhập')], cat='main', cao=1255)
    k.nut('Thao tác').click(); p.wait_for_timeout(500); p.get_by_role('menuitem', name='Tiêu hủy', exact=True).click(); p.wait_for_timeout(1200)
    k.chup('nhom-5-tieu-huy', [], cat='hop')
    k = B('pic_phu', 1000); k.mo('/staff/mine/studio-checkouts'); k.p.locator('main').get_by_text(re.compile('^Mang ra')).first.click(); k.p.wait_for_timeout(2000)
    x = k.p.locator('main textarea, main input').first; x.fill(NHOM); x.press('Enter'); k.p.wait_for_timeout(2000)
    k.nut(re.compile('Thêm 1 .*hồng')).click(); k.nut(re.compile('Thêm 1 .*hồng')).click(); k.p.wait_for_timeout(500)
    k.chup('nhom-4-lay-mon', [k.chu('Vị trí studio'), x, k.nut(re.compile('Thêm 1 .*hồng')), k.nut(re.compile('^Mang ra'))], cat='main', cao=980)


def tong_quan(B):
    k = B('pic_phu', 1080); k.mo('/staff', 4000)
    c = k.chu
    k.chup('tong-quan-1', [c('Thẻ RFID đã gán'), c('Sản phẩm'), c('Sắp hết hạn ≤ 90 ngày'), c('Thẻ đang mượn'), c('Tồn kho'), c('Mục đích sử dụng'),
                           c('Sản phẩm theo shop'), c('Thẻ theo trạng thái'), c('Cần chú ý'), c('Hoạt động gần đây')], cao=1060)
    h = B('quan_kho', 1080); h.mo('/head', 4000)
    h.chup('tong-quan-2-quan-kho', [h.nut('Toàn kho')], cat='main', cao=260)
    k.p.get_by_role('tab', name='Đang mượn / thất lạc').click(); k.p.wait_for_timeout(1500)
    k.chup('tong-quan-3-chu-y', [k.p.get_by_role('tab', name=t) for t in ('Sắp hết hạn', 'Lưu kho lâu', 'Đang ở studio', 'Vận chuyển', 'Đang mượn / thất lạc')], cat='main', cao=1060)


def ton_kho(B):
    k = B('pic_phu', 1060); k.mo('/staff/stock', 4000); c = k.chu
    k.chup('ton-kho-1', [k.p.locator('main select').first, k.p.get_by_role('tab', name='Ngày').or_(k.nut('Ngày')).first, k.p.locator('main input').first, k.nut('Xuất Excel'), c('Đang trong kho'), c('Đã xuất, chưa về'), c('Thất lạc'),
                         c('Tổng đang theo dõi'), c('Trong 30 ngày qua'), c('Biến động tồn kho'), c('Đối soát tồn trong kỳ'), c('Nhật ký ra / vào kho')], cao=1050)
    k.p.get_by_text('Nhật ký ra / vào kho', exact=True).scroll_into_view_if_needed()
    k.p.evaluate("()=>{const e=[...document.querySelectorAll('main *')].find(x=>x.children.length==0&&x.textContent.trim()=='Nhật ký ra / vào kho');window.scrollBy(0,e.getBoundingClientRect().top-70)}")
    k.p.wait_for_timeout(500)
    k.chup('ton-kho-2-nhat-ky', [k.p.locator('main select', has=k.p.locator('option', has_text='Mọi nghiệp vụ')).last, k.p.get_by_placeholder(re.compile('Tìm sản phẩm, mã thẻ')), c('Nghiệp vụ'), c('Từ → Đến'), c('Thay đổi'), c('Tồn trước → sau'), c('Người thực hiện')], cat='main', cao=560)


def tra_cuu(B):
    k = B('pic_phu', 900); k.mo('/staff/search')
    k.p.locator('main textarea, main input').first.fill(UNIT); k.p.keyboard.press('Enter'); k.p.wait_for_timeout(2500)
    k.chup('tra-cuu-1', [k.p.locator('main textarea, main input').first, k.nut('Thêm EPC'), k.nut('Nhập nhiều EPC'), k.nut('Xoá'), k.chu('Xem đơn vị'),
                         k.p.get_by_role('tab').first, k.nut('Bỏ chọn'), k.p.locator('main tbody tr').first], cao=840)


def san_pham(B):
    h = B('quan_kho', 900); h.mo('/head/samples')
    h.o('Tìm theo SKU, tên, EPC, ID Shopee, thương hiệu, ngành hàng…').fill('Dove'); h.p.wait_for_timeout(2000)
    s = h.p.locator('main select')
    h.chup('san-pham-1', [h.o('Tìm theo SKU, tên, EPC, ID Shopee, thương hiệu, ngành hàng…'), s.first, h.chu('Mọi thương hiệu'), h.chu('Tất cả PIC'), h.chu('Mọi ngành hàng'), h.chu('Mọi nhãn'),
                          s.nth(1), h.p.get_by_placeholder(re.compile('Hết hạn trong')), h.p.locator('main thead th').nth(1), h.chu('Số đơn vị'), h.chu('Tồn kho')], cao=700)
    k = B('pic_phu', 1300); k.mo('/staff/samples/5dd192a3-9468-406a-99b6-bd33f27b95d8', 3500)
    k.chup('san-pham-2-chi-tiet', [k.chu('Yêu cầu mượn'), k.chu('Thêm đơn vị'), k.chu('ĐỊNH DANH'), k.chu('NGÀNH HÀNG & BÁN'), k.chu('PHỤ TRÁCH, LƯU KHO & TÌNH TRẠNG'), k.chu('Danh sách thẻ EPC'),
                                   (k.p.locator('main tbody tr').first.locator('button').last, 'trai')], cat='main', cao=1080)


def tao_san_pham(B):
    h = B('quan_kho', 1260); h.mo('/head/samples/new'); c = h.chu
    h.chup('tao-san-pham-1', [h.nut('Mã vạch'), h.nut('Gợi ý AI'), h.nut('Chụp ảnh'), c('Tải lên'), c('Link ảnh sản phẩm'), h.o('Nhập hoặc chọn gợi ý'), c('Mã canonical'), h.chu('Chọn thương hiệu…'),
                              c('Đơn vị tính'), h.o('Thông tin khác cho người dùng hàng…'), h.chu('Chọn shop'), c('Giá niêm yết'), c('Giá deal'), c('Link Shopee'), c('Shopee Item ID'), h.p.get_by_role('button', name='Tạo sản phẩm mới').last], cat='main', cao=1250)


def don_vi(B):
    k = B('pic_phu', 900); k.mo('/staff/mine/units')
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
    k = B('pic_phu', 900); k.mo('/staff/mine/loans'); s = k.p.locator('main select')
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
    k = B('pic_phu', 900); k.mo('/staff/mine/shipments')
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
    h = B('quan_kho', 900); h.mo('/head/borrowers')
    h.chup('nguoi-muon-1', [h.nut('Thêm người mượn'), h.p.locator('main input').first, h.p.locator('main select').first, h.nut('Xoá'), h.chu('Đang mượn'), h.chu('Trạng thái'), h.nut('Sửa')], cao=480)
    h.nut('Thêm người mượn').click(); h.p.wait_for_timeout(900); d = h.hop()
    h.chup('nguoi-muon-2-them', [d.get_by_text('Tên', exact=True), d.get_by_text('Loại', exact=True), d.get_by_text('Số điện thoại', exact=True), d.get_by_role('button', name='Thêm người mượn')], cat='hop')
    h.p.keyboard.press('Escape'); h.mo('/head/borrowers')
    h.p.get_by_text('TEST-AUTO Người mượn kiểm thử').first.click(); h.p.wait_for_timeout(2500)
    h.chup('nguoi-muon-3-ho-so', [h.chu('lượt đang mượn'), h.chu('lần trễ hạn'), h.chu('lượt mượn tổng cộng'), h.chu('Đang mượn'), h.chu('Ghi chú hư hỏng'), h.chu('Lượt mượn trước')], cat='main', cao=880)


def shop(B):
    h = B('quan_kho', 900); h.mo('/head/shops')
    r = h.p.locator('main tbody tr').first
    h.chup('shop-1', [h.nut('Thêm shop'), h.p.locator('main input').first, h.chu('Tất cả PIC'), h.nut('Xóa'), h.nut(re.compile('^Chọn tất cả')), h.nut('Gán PIC'), r.get_by_text(re.compile('^Sản phẩm')),
                      r.get_by_text(re.compile('^Đơn vị')), r.get_by_role('button', name='Sửa'), r.get_by_role('button', name='Xoá')], cao=560)
    h.nut('Thêm shop').click(); h.p.wait_for_timeout(900); d = h.hop(); x = lambda t: d.get_by_text(t, exact=True)
    h.chup('shop-2-them', [x('Tên'), x('Id shop Shopee'), x('Ngành hàng'), x('Người phụ trách (PIC)'), d.get_by_role('button', name='Thêm shop')], cat='hop')


def thuong_hieu(B):
    h = B('quan_kho', 900); h.mo('/head/brands'); r = h.p.locator('main tbody tr').first
    h.chup('thuong-hieu-1', [h.nut('Thêm thương hiệu'), h.p.locator('main input:not([type=checkbox])').first, h.nut('Xóa'), h.nut(re.compile('^Chọn tất cả')), r.get_by_text(re.compile('^Sản phẩm')), r.get_by_text(re.compile('^Đơn vị')),
                             r.get_by_role('button', name='Sửa'), r.get_by_role('button', name='Xóa')], cao=480)


def nhan_vien(B):
    l = B('lucky', 900); l.mo('/staff/mine/staff')
    l.chup('nhan-vien-1', [l.nut('Thêm'), l.nut(re.compile('^Gỡ')), l.chu('Tên'), l.chu('Vai trò'), l.chu('Shop'), l.nut('Thao tác cho')], cao=300)
    l.nut('Thêm').click(); l.p.wait_for_timeout(900)
    l.chup('nhan-vien-2-them', [], cat='hop')


# ------------------------------------------------------------ tab chỉ Admin
def _ad(B, duong, h=900):
    k = B('admin', h); k.mo('/panel/' + duong, 3000); return k


def _mo(k, loc, cho=1100):
    loc.first.click(); k.p.wait_for_timeout(cho)


def _tab(k, t):
    return k.p.get_by_role('tab', name=t, exact=True)


def nhap_du_lieu(B):
    k = _ad(B, 'import'); p = k.p
    k.chup('nhap-du-lieu-1', [_tab(k, t) for t in ('1. Người dùng', '2. Vị trí', '3. Thương hiệu', '4. Sản phẩm')] + [k.nut('Tải file mẫu'), p.locator('main input[type=file]').first, k.nut('Kiểm tra file')], cao=420)
    _mo(k, _tab(k, '4. Sản phẩm')); p.set_viewport_size({'width': 1360, 'height': 1250}); p.wait_for_timeout(500)
    print('  ', ' / '.join(x.strip() for x in p.locator('main').last.inner_text().split('\n') if x.strip())[1900:5000])
    k.chup('nhap-du-lieu-2-san-pham', [], cao=660)


def nganh_hang(B):
    k = _ad(B, 'categories'); m = re.compile('^Thao tác cho')
    k.chup('nganh-hang-1', [k.nut('Thêm ngành'), k.o('Tìm theo tên hoặc mã Shopee…'), k.nut(re.compile('^Mở ')), (k.p.locator('main a', has_text='sản phẩm').first, 'phai'), k.nut(m)], cao=560)
    _mo(k, k.nut(re.compile('^Mở Sức khỏe'))); _mo(k, k.nut(m, i=2))
    k.chup('nganh-hang-2-menu', [k.p.get_by_role('menuitem', name=t) for t in ('Thêm danh mục con', 'Sửa', 'Chuyển sang…', 'Lên trên', 'Xuống dưới', 'Ẩn', 'Xóa')], cao=640)
    k.p.keyboard.press('Escape'); k.p.wait_for_timeout(500); _mo(k, k.nut('Thêm ngành')); d = k.hop()
    k.chup('nganh-hang-3-them', [k.chu(t, d) for t in ('Tên tiếng Việt', 'Tên tiếng Anh', 'Mã', 'Màu')] + [d.get_by_role('button', name='Thêm', exact=True)], cat='hop')


def _danh_muc(B, duong, ten, nuts, o, them, cao):
    k = _ad(B, duong)
    k.chup(ten + '-1', [k.nut(re.compile('^Kéo để di chuyển'))] + nuts(k) + [k.o(o), k.nut(them)], cao=cao)
    return k


def don_vi_tinh(B):
    k = _danh_muc(B, 'samples/measure-units', 'don-vi-tinh', lambda k: [k.nut('Đổi tên'), k.nut('Xoá')], 'Đơn vị tính mới, ví dụ Chai', 'Thêm đơn vị tính', 600)
    _mo(k, k.nut('Đổi tên')); k.chup('don-vi-tinh-2-doi-ten', [k.p.locator('main').last.get_by_role('textbox').first, k.nut('Lưu'), k.nut('Huỷ')], cao=300)


def muc_dich_su_dung(B):
    k = _danh_muc(B, 'samples/labels', 'muc-dich-su-dung', lambda k: [k.nut('Sửa'), k.nut('Xóa'), k.nut('Biểu tượng')], 'Nhãn mới, ví dụ Hot deal', re.compile('^Thêm$'), 610)
    _mo(k, k.nut('Xóa')); k.chup('muc-dich-su-dung-2-xoa', [], cat='hop')


def tinh_trang_nhap_hang(B):
    _danh_muc(B, 'samples/conditions', 'tinh-trang-nhap-hang', lambda k: [k.nut('Biểu tượng'), k.p.get_by_role('checkbox'), k.nut('Đổi tên'), k.nut('Xoá')], 'Tình trạng mới, ví dụ Còn nguyên', 'Thêm tình trạng', 440)


def tinh_trang_su_dung(B):
    _danh_muc(B, 'samples/usage-statuses', 'tinh-trang-su-dung', lambda k: [k.nut('Biểu tượng'), k.p.get_by_role('checkbox').nth(0), k.p.get_by_role('checkbox').nth(1), k.nut('Đổi tên'), k.nut('Xoá')], 'Tình trạng mới, ví dụ Chưa dùng', 'Thêm tình trạng', 340)


def ly_do_xuat_kho(B):
    k = _danh_muc(B, 'samples/exit-reasons', 'ly-do-xuat-kho', lambda k: [k.p.get_by_role('checkbox'), k.nut('Sửa'), k.nut('Xoá')], 'Lý do mới, ví dụ Hư hỏng', 'Thêm lý do', 400)
    _mo(k, k.nut('Sửa')); k.chup('ly-do-xuat-kho-2-sua', [k.nut('Lưu'), k.nut('Huỷ')], cao=400)


def don_vi_van_chuyen(B):
    _danh_muc(B, 'carriers', 'don-vi-van-chuyen', lambda k: [k.nut('Sửa'), k.nut('Tắt'), k.nut('Xóa')], 'Đơn vị mới, ví dụ Ahamove', 'Thêm đơn vị', 540)


def danh_sach_dia_chi(B):
    k = _ad(B, 'address-regions'); m = k.p.locator('main').last; x = lambda t: m.locator('tbody tr').first.get_by_text(t, exact=True)
    k.chup('danh-sach-dia-chi-1', [k.nut('Thêm quốc gia'), k.o('Tìm theo mã hoặc tên'), x('Mở'), x('Sửa'), x('Xoá')], cao=400)
    _mo(k, x('Mở'), 1800); k.chup('danh-sach-dia-chi-2-tinh', [k.nut('Thêm tỉnh'), x('Mở')], cao=560)
    _mo(k, x('Mở'), 1800); k.chup('danh-sach-dia-chi-3-xa', [k.nut('Thêm phường/xã'), (m.get_by_text('Việt Nam', exact=True).first, 'phai')], cao=560)
    _mo(k, k.nut('Thêm phường/xã')); print('   hộp', ' / '.join(k.hop().inner_text().split('\n'))); k.chup('danh-sach-dia-chi-4-them', [], cat='hop')


def vi_tri_kho(B):
    k = _ad(B, 'locations')
    k.chup('vi-tri-kho-1', [k.nut('Thêm vị trí'), k.nut(re.compile('^Thao tác cho'))], cao=360)
    _mo(k, k.nut('Thêm vị trí')); d = k.hop()
    k.chup('vi-tri-kho-2-them', [k.chu(t, d) for t in ('Tên', 'Tòa', 'Tầng', 'Địa chỉ', 'Người phụ trách (PIC)', 'Ghi chú')] + [d.get_by_role('button', name='Thêm vị trí')], cat='hop')


def vi_tri_studio(B):
    k = _ad(B, 'studios')
    k.chup('vi-tri-studio-1', [k.nut('Thêm vị trí studio'), k.chu('Số món'), k.nut(re.compile('^Thao tác cho'))], cao=360)
    _mo(k, k.nut('Thêm vị trí studio')); d = k.hop(); k.chup('vi-tri-studio-2-them', [k.chu('Tên', d), k.chu('Địa chỉ', d), d.get_by_role('button', name='Thêm', exact=True)], cat='hop')


def nhan_su(B):
    k = _ad(B, 'team'); p = k.p; m = p.locator('main').last; menu = lambda t: p.locator('[data-sidebar=menu-sub] a', has_text=t)
    k.chup('nhan-su-1', [k.nut('Mời thành viên'), menu('Lời mời'), menu('Vai trò'), menu('Quản lý'), m.locator('tbody a').nth(1), m.get_by_role('combobox').or_(m.locator('tbody select')).first, k.nut('Đặt lại mật khẩu'), k.nut('Khóa'), k.nut('Sửa', i=1)], cao=800)
    _mo(k, k.nut('Mời thành viên')); d = k.hop(); k.chup('nhan-su-2-moi', [k.chu('Email', d), k.chu('Vai trò', d), d.get_by_role('button', name='Tạo liên kết mời')], cat='hop')
    k.mo('/panel/team'); _mo(k, k.nut('Đặt lại mật khẩu')); k.chup('nhan-su-3-mat-khau', [], cat='hop')
    k.mo('/panel/team/invitations'); k.chup('nhan-su-4-loi-moi', [k.nut('Mời thành viên'), k.chu('Trạng thái')], cao=520)
    k.mo('/panel/team/roles'); k.chup('nhan-su-5-vai-tro', [k.nut('Vai trò mới'), k.chu('Ai được làm gì')], cao=900)
    m.locator('table').first.evaluate("e=>{let x=e;while(x&&x.scrollWidth<=x.clientWidth)x=x.parentElement;if(x)x.scrollLeft=9999}"); p.wait_for_timeout(500)
    k.chup('nhan-su-5b-vai-tro', [k.nut('Sửa'), k.nut('Khôi phục')], cao=610)
    _mo(k, k.nut('Sửa')); k.chup('nhan-su-5c-sua-quyen', [], cat='hop')
    k.mo('/panel/team/managers'); k.chup('nhan-su-6-quan-ly', [k.chu('Nhân viên'), m.get_by_text(re.compile('chưa có quản lý')).first], cao=760)
    k.mo('/panel/team'); _mo(k, m.locator('tbody a', has_text='LUCKY'), 2500); k.chup('nhan-su-7-chi-tiet', [k.nut('Đặt lại mật khẩu'), k.nut('Khóa')], cao=520)


def nhat_ky_thao_tac(B):
    k = _ad(B, 'audit'); c = k.chu; th = lambda t: k.p.locator('main th', has_text=t)
    k.chup('nhat-ky-thao-tac-1', [c('Người thực hiện'), c('Đối tượng'), c('Từ ngày'), c('Đến ngày'), th('Thời gian'), th('Người thực hiện'), th('Nội dung'), th('Yêu cầu')], cao=640)


def cau_hinh(B):
    k = _ad(B, 'config', 1250); p = k.p; m = p.locator('main').last; c = k.chu
    k.chup('cau-hinh-1', [m.get_by_text(t, exact=True).last for t in ('Tra mã vạch', 'Mượn qua link', 'Cần chú ý: cận date và tồn kho')] + [k.nut('Lưu')], cao=1150)
    for t, ten, so in (('Điểm lấy hàng (kho)', 'cau-hinh-2-dat-xe', ['Điểm lấy hàng (kho)', 'Địa chỉ', 'Tọa độ']), ('Tài khoản cho đơn mới', 'cau-hinh-3-api', ['Tài khoản cho đơn mới', 'API key', 'SĐT tài khoản', 'Khóa webhook', 'URL webhook'])):
        l = m.get_by_text(t, exact=True).first; l.evaluate("e=>{window.scrollTo(0,0);window.scrollBy(0,e.getBoundingClientRect().top-" + ("170" if 'api' in ten else "90") + ")}"); p.wait_for_timeout(900)
        k.chup(ten, [m.get_by_text(x, exact=True).first for x in so], cao=1000)


def yeu_cau_muon(B):
    k = _ad(B, 'requests/new'); c = k.chu
    k.chup('yeu-cau-muon-1-tao', [c('Người mượn'), c('Mục đích'), c('Hạn trả'), c('Quét hoặc gõ thẻ'), c('Hoặc chọn theo sản phẩm'), k.nut('Huỷ'), k.nut(re.compile('^Gửi yêu cầu'))], cao=900)
    k.mo('/panel/requests', 3000); k.chup('yeu-cau-muon-2-cua-toi', [k.p.get_by_role('link', name='Tạo yêu cầu').or_(k.nut('Tạo yêu cầu')), k.o('Người mượn, tên sản phẩm, EPC'), _tab(k, 'Chờ duyệt'), k.nut('Huỷ')], cao=520)


def phien_live(B):
    k = _ad(B, 'live-sessions'); k.chup('phien-live-1', [k.nut('Lên lịch live')], cao=420)
    _mo(k, k.nut('Lên lịch live')); d = k.hop()
    k.chup('phien-live-2-len-lich', [k.chu(t, d) for t in ('Mã phiên', 'Loại', 'Tiêu đề', 'Nền tảng', 'Bàn live', 'Host', 'Bắt đầu lúc')] + [d.get_by_role('button', name='Lên lịch')], cat='hop')


def the_rfid(B):
    k = _ad(B, 'tags/waiting'); m = k.p.locator('main').last
    if not m.get_by_role('button', name=re.compile('^Không đăng ký$')).count():
        print('   không có thẻ nào đang chờ: giữ ảnh cũ'); return
    k.chup('the-rfid-1', [k.nut('Trang riêng'), k.nut('Gắn thẻ'), k.nut('Mở ở tab này'), (k.chu('Chỉ trên trang này'), 'phai'), k.nut(re.compile('^Không đăng ký$')), k.p.get_by_role('link', name='Đăng ký')], cao=480)


def luot_quet(B):
    k = _ad(B, 'scans'); th = lambda t: k.p.locator('main th', has_text=t)
    k.chup('luot-quet-1', [k.p.locator('main input').first] + [th(t) for t in ('Thời điểm quét', 'Người quét', 'Lượt quét', 'Thẻ', 'Lần đọc')], cao=620)


BAI = {f.__name__.replace('_', '-'): f for f in (nhap_kho, nhom, tong_quan, ton_kho, tra_cuu, san_pham, tao_san_pham, don_vi, khoan_muon, van_chuyen, nguoi_muon, shop, thuong_hieu, nhan_vien,
       nhap_du_lieu, nganh_hang, don_vi_tinh, muc_dich_su_dung, tinh_trang_nhap_hang, tinh_trang_su_dung, ly_do_xuat_kho, don_vi_van_chuyen, danh_sach_dia_chi, vi_tri_kho,
       vi_tri_studio, nhan_su, nhat_ky_thao_tac, cau_hinh, yeu_cau_muon, phien_live, the_rfid, luot_quet)}


# ------------------------------------------------------------ ảnh cần ghi dữ liệu thật: món TEST-AUTO, xong là trả về như cũ
def ghi(b):
    log = WriteLog()
    k = May(b, 'pic_phu'); p = k.p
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
    log.add('pic_phu', 'Tạo phiếu vận chuyển', f'Trả brand, 1 món (mã {DUNG})', 'Huỷ ở bước sau')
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
    log.add('pic_phu', 'Huỷ phiếu vận chuyển', url[-12:], '(đây là bước hoàn tác)')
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
