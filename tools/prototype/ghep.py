# -*- coding: utf-8 -*-
"""Ghép bản thô do lay.py lấy thành prototype: bk-hub.html, bk-hub.css, bk-hub-<vai>.js trong thư mục prototype.

Che tên người, email, số điện thoại, địa chỉ mạng, mã nội bộ. Còn sót thì dừng, không ghi file.
"""
import base64, gzip, hashlib, json, pathlib, re, sys, shutil
sys.stdout.reconfigure(encoding='utf-8')
DAY = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(DAY.parent / 'staging'))
from che import RIENG                                  # tên thật và địa chỉ: .claude/rieng.json, không lên GitHub
SRC = DAY.parents[2] / 'Kho BK'
RAW = SRC / '.claude' / 'proto-raw'
VAI = {'admin': 'admin', 'quan-kho': 'quan_kho', 'pic-chinh': 'lucky', 'pic-phu': 'pic_phu'}
THAY = [(r'TEST-AUTO Sản phẩm kiểm thử harness', 'Son dưỡng Dove (hàng mẫu)'), (r'TEST-AUTO Người mượn kiểm thử', 'Người mượn A'),
        *[(rf'(?<=>)\s*{re.escape(a)}\s*(?=<)', b) for a, b in RIENG['ten_nguyen_o']], (r'TEST-AUTO Người nhận kiểm thử', 'Kho brand Dove'), (r'TEST-AUTO: kiểm thử luồng cho mượn', 'Quay review'),
        (r'TEST-AUTO: mang ra studio bởi harness test', 'Live tối'), (r'Dữ liệu do harness test tự động tạo\. Không dùng cho hàng thật\.', 'Hàng mẫu'),
        (r'TEST-AUTO Mục đích kiểm thử', 'Tết 2027'), (r'TEST-AUTO: [^<"\n]*', 'Ghi chú mẫu'), (r'TEST-AUTO-VD-', 'VD-'), (r'TEST-AUTO-(\d+)-(\d+)', r'VD\1\2'),
        (r'(?i)test-auto(-\d+)?\.(csv|xlsx|png|jpg)', r'mau\1.\2'), (r'(?i)TEST-AUTO[ \-:]*', 'Mẫu '), (r'[\w.+-]+@[\w-]+(\.[\w-]+)+', 'ten@congty.vn'), (r'(?<![\d.])(?:\+84|0)\d{2,3}[ .]?\d{3}[ .]?\d{3,4}(?![\d.])', '09xx xxx xxx'),
        *[(rf'\b{re.escape(a)}\b', b) for a, b in RIENG['ten']],
        (r'\b[0-9a-f]{1,4}(:[0-9a-f]{0,4}){4,}', '(địa chỉ mạng)'), (r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', '(địa chỉ mạng)'), (r'\bharness\b', 'mẫu'),
        (r'\bTầng G\b', 'Kho tầng 6')]      # staging khai kho Lucky ở Tầng G là sai, thực tế lầu 6 (chốt 16/12/2026)
THAY = [(re.compile(a), b) for a, b in THAY]
CAM = re.compile(r'TEST-AUTO|@sampleflow|' + '|'.join(rf'\b{re.escape(a)}\b' for a, _ in RIENG['ten']) + r'|eyJ[\w-]{10}|[?&](token|key|signature)=', re.I)
UUID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')
def ma(m):                                              # mã giả cùng dạng, cùng mã thật thì ra cùng mã giả
    x = hashlib.md5(b'bk' + m.group().encode()).hexdigest()
    return f'{x[:8]}-{x[8:12]}-{x[12:16]}-{x[16:20]}-{x[20:]}'
ANH_TRONG = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' fill='%23EDEBE6'/%3E%3C/svg%3E"


def che(h):
    h = re.sub(r'(src|srcset)="(?:https://sampleflow[^"]*|/api/[^"]*|blob:[^"]*)"', rf'\1="{ANH_TRONG}"', h)
    h = re.sub(re.escape(RIENG['base']) + r'[^"<\s]*', 'https://…', h)
    h = UUID.sub(ma, h)
    h = re.sub(r'(?<=/team/)[A-Za-z0-9]{32}|(?<=[">])[A-Za-z0-9]{32}(?=["<])', ma, h)      # mã tài khoản
    h = re.sub(r'Tự lưu đã dừng:[^<]*', '', h)
    def thay(t):
        for a, b in THAY: t = a.sub(b, t)
        return t
    return ''.join(x if i % 2 else thay(x) for i, x in enumerate(re.split(r'((?:\sd|\sstyle|\spoints|\sclass)="[^"]*")', h)))     # chừa nét vẽ và kiểu chữ


class Kho:
    """Bảng thẻ HTML dùng chung của một vai: mỗi trang chỉ còn là dãy số, trạng thái phụ chỉ lưu phần khác trang gốc."""
    def __init__(self): self.t, self.i, self.d, self.di = [], {}, [], {}
    def so(self, h):
        o = []
        for x in re.split(r'(<[^>]+>)', h):
            if x:
                if x not in self.i: self.i[x] = len(self.t); self.t.append(x)
                o.append(self.i[x])
        return o
    def luu(self, h, goc=None):
        v = self.so(che(h))
        if goc is not None:
            g = self.d[goc]; n = min(len(g), len(v)); a = b = 0
            while a < n and g[a] == v[a]: a += 1
            while b < n - a and g[-1-b] == v[-1-b]: b += 1
            v = [-1, goc, a, b] + v[a:len(v)-b]
        k = json.dumps(v)
        if k not in self.di: self.di[k] = len(self.d); self.d.append(v)
        return self.di[k]


def vai(ten, acc, db):
    raw = json.loads((RAW / f'{acc}.json').read_text(encoding='utf-8'))
    K, R = Kho(), {'khung': {}, 'trang': {}}
    if acc == 'lucky':   # PIC chính và PIC phụ dùng chung giao diện: trang nào chưa chụp thì lấy bản của PIC phụ
        phu = json.loads((RAW / 'pic_phu.json').read_text(encoding='utf-8'))['trang']
        mau = lambda u: UUID.sub('*', re.sub(r'SP-\d+|[0-9A-F]{24}|\d{6,}', '*', u))
        co = {mau(u) for u in raw['trang']}
        thieu = {u: t for u, t in phu.items() if mau(u) not in co}
        print('  pic-chinh lấy tạm từ pic-phu:', list(thieu)); raw['trang'].update(thieu)
    # phiếu xuất studio: mới chụp 1 phiếu đang ở studio (lucky) và 1 phiếu đã mang về (pic_phu), vai nào cũng dùng chung
    goc = {'admin': '/panel/', 'quan_kho': '/head/'}.get(acc, '/staff/')
    for f2 in ('lucky', 'pic_phu'):
        for u, t in json.loads((RAW / f'{f2}.json').read_text(encoding='utf-8'))['trang'].items():
            if re.search(r'/studio-checkouts/[0-9a-f-]{36}$', u):
                raw['trang'].setdefault(u.replace('/staff/', goc), json.loads(json.dumps(t, ensure_ascii=False).replace('/staff/mine/', goc).replace('/staff/', goc)))
    for k, h in raw['khung'].items(): R['khung'][k] = K.luu(h)
    if acc == 'admin' and 'mb_admin' in db: R['menuMobile'] = K.luu(db['mb_admin']['ov'])
    for u, t in raw['trang'].items():
        g = K.luu(t['main']); A = {}
        for k, a in t['act'].items():
            k = che(k)
            if a['t'] == 'di': A[k] = ['di', che(a['u'])]
            elif a['t'] == 'doi': A[k] = ['doi', K.luu(a['h'], g)]
            else:
                i = K.luu(a['h']); A[k] = [a['t'], i]
                if 'Chọn ngày' in k and '>' not in k: R['lich'] = i
        u2 = che(u)
        for n, sp, ds in (('/waiting/new', 'gan_sp', 'gan_ds'), ('/tags/new', 'gan_sp', 'gan_ds'), ('/waiting/untagged', 'nt_sp', 'gan_ds'), ('/tags/untagged', 'nt_sp', 'gan_ds')):
            if u.endswith(n) and sp in db: A['@sp'], A['@ds'] = ['doi', K.luu(db[sp], g)], ['noi', K.luu(db[ds])]
        R['trang'][u2] = {'m': g, 'a': A, 't': re.sub(r'^\(\S+\) ', '', t['title']), 'c': t['mcls']}
    R['T'], R['D'] = K.t, K.d
    s = json.dumps(R, ensure_ascii=False, separators=(',', ':'))
    sot = sorted({s[max(0, m.start()-40):m.end()+30] for m in CAM.finditer(s)})
    assert not sot, f'{ten}: còn lộ {len(sot)} chỗ: {sot[:5]}'
    b = base64.b64encode(gzip.compress(s.encode('utf-8'), 9, mtime=0)).decode()
    (SRC / f'bk-hub-{ten}.js').write_text(f'(window.BK=window.BK||{{}})["{ten}"]="{b}";\n', encoding='utf-8', newline='\n')
    print(f'{ten}: {len(R["trang"])} trang, {sum(len(x["a"]) for x in R["trang"].values())} thao tác, {len(s)//1024} KB → {len(b)//1024} KB')



def dang_nhap():
    """Trang đăng nhập giống hệ thống, nhưng không cho gõ mật khẩu (link công khai): chọn vai rồi bấm Đăng nhập."""
    h = (RAW / 'dang-nhap.txt').read_text(encoding='utf-8')
    anh = 'data:image/webp;base64,' + base64.b64encode((RAW / 'login.webp').read_bytes()).decode()
    h = re.sub(r'src="/assets/login-warehouse[^"]*"', f'src="{anh}"', h)
    o = re.search(r'<select.*?</select>', h, re.S).group()
    vai_o = re.sub(r'<option.*</option>', ''.join(f'<option value="{v}">{t}</option>' for v, t in
                   (('admin', 'Admin'), ('quan-kho', 'Quản kho'), ('pic-chinh', 'PIC chính'), ('pic-phu', 'PIC phụ / nhân viên'))), o, flags=re.S)
    vai_o = vai_o.replace('aria-label="Ngôn ngữ"', 'aria-label="Xem với vai" id="vai" style="width:100%"')
    h = re.sub(r'(type="email"[^>]*?)value=""', r'\1value="ten@congty.vn" disabled', h)
    h = re.sub(r'(type="password"[^>]*?)value=""', r'\1value="********" disabled', h)
    h = h.replace('<form ', '<form id="f" ', 1) if '<form ' in h else h.replace('<form>', '<form id="f">', 1)
    i = h.index('type="submit"'); i = h.rindex('<button', 0, i)
    h = h[:i] + '<div style="display:grid;gap:6px"><label for="vai" class="text-sm font-medium">Xem prototype với vai</label>' + vai_o + '</div>' + h[i:]
    (SRC / 'dang-nhap.html').write_text('<!DOCTYPE html>\n<html lang="vi"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>Đăng nhập – BK HUB Prototype</title><link rel="stylesheet" href="bk-hub.css"></head><body><div id="root">' + h + '</div><script>'
        "document.getElementById('f').onsubmit=e=>{e.preventDefault();location.href='bk-hub.html#/'+document.getElementById('vai').value}</script></body></html>\n", encoding='utf-8', newline='\n')


if __name__ == '__main__':
    f = RAW / 'dac-biet.json'
    db = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}
    font = base64.b64encode((RAW / 'roboto.woff2').read_bytes()).decode()
    css = (RAW / 'bk.css').read_text(encoding='utf-8').replace('url(/assets/Roboto-latin-vietnamese-FR64-Cxe.woff2)', f'url(data:font/woff2;base64,{font})')
    assert '/assets/' not in css
    (SRC / 'bk-hub.css').write_text(css, encoding='utf-8', newline='\n')
    shutil.copyfile(DAY / 'bk-hub-ro.js', SRC / 'bk-hub-ro.js')
    dang_nhap()
    for ten, acc in VAI.items():
        if (RAW / f'{acc}.json').exists(): vai(ten, acc, db)
    # số phiên bản để trình duyệt không dùng dữ liệu cũ đã nhớ
    v = hashlib.md5(b''.join(f.read_bytes() for f in sorted(SRC.glob('bk-hub*')) if f.suffix in ('.js', '.css'))).hexdigest()[:8]
    (SRC / 'bk-hub.html').write_text((DAY / 'bk-hub.tpl.html').read_text(encoding='utf-8').replace('__V__', v), encoding='utf-8', newline='\n')
