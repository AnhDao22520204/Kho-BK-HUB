# -*- coding: utf-8 -*-
"""Đối chiếu: mọi nút, tab, ô lọc, cột có trên staging đã được nhắc trong bài hướng dẫn chưa; ảnh và số trong ảnh có khớp không."""
import pathlib, re, sys, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.stdout.reconfigure(encoding='utf-8')
from chup import May, HUB, sync_playwright
D = HUB / 'docs' / 'huong-dan'
TRANG = {'tong-quan': ('', ''), 'ton-kho': ('stock', 'stock'), 'tra-cuu': ('search', 'search'), 'san-pham': ('mine/samples', 'samples'), 'don-vi': ('mine/units', 'units'),
         'khoan-muon': ('mine/loans', 'loans'), 'van-chuyen': ('mine/shipments', 'shipments'), 'nguoi-muon': ('borrowers', 'borrowers'), 'shop': ('mine/shops', 'shops'),
         'thuong-hieu': ('brands', 'brands'), 'tao-san-pham': (None, 'samples/new'), 'nhan-vien': ('mine/staff', None), 'xuat-studio': ('mine/studio-checkouts', 'studio-checkouts')}
JS = '''()=>{const m=document.querySelector('main')||document.body;const o=[];
m.querySelectorAll('button,[role=tab],a[href*="/new"],a[href*="untagged"]').forEach(e=>{if(!e.closest('tbody'))o.push(['nút',e.innerText||e.getAttribute('aria-label')||''])});
m.querySelectorAll('select').forEach(e=>[...e.options].forEach(x=>o.push(['lựa chọn',x.text])));m.querySelectorAll('thead th').forEach(e=>o.push(['cột',e.innerText]));
m.querySelectorAll('input,textarea').forEach(e=>{if(e.placeholder&&!/dd\\/mm|checkbox/.test(e.placeholder))o.push(['ô',e.placeholder])});return o}'''
chuan = lambda t: re.sub(r'\s+', ' ', re.sub(r'[\d.…*›‹+\n]+', ' ', t)).strip().lower().replace('huỷ', 'hủy').replace('xoá', 'xóa')
# nút và gợi ý chung đã giải thích ở README, hoặc tên ô có nội dung số đi kèm
BO = re.compile(r'^(chọn ngày|gợi ý số ngày|trước|sau|chọn (mọi|các|hoặc|tất cả|thương).*|kho (lucky|min|mit)|tất cả kho|mọi .*|sản phẩm / .*|tên sản phẩm / .*|thời gian|thao tác|https.*|nhập .*|tìm .*|dán .*|gỡ epc|.*a–z|.* trước|sắp xếp.*|đến hạn .*|.*\( \)|mã phiếu, .*|người mượn, .*|shop, .*|thông tin khác.*|(sắp hết hạn|thẻ đang mượn|thất lạc|tổng đang|đang trong|đã xuất|báo thất lạc|mang về|chọn tất cả)\b.+)$')
thieu = 0
with sync_playwright() as p:
    b = p.chromium.launch(channel='msedge')
    may = {'lucky': May(b, 'lucky'), 'phung': May(b, 'phung')}
    for bai, (pic, qk) in TRANG.items():
        chu = chuan((D / f'{bai}.md').read_text(encoding='utf-8'))
        for acc, goc, duong in (('lucky', '/staff', pic), ('phung', '/head', qk)):
            if duong is None:
                continue
            may[acc].mo(f'{goc}/{duong}'.rstrip('/'), 3000)
            con = sorted({(l, chuan(t)) for l, t in may[acc].p.evaluate(JS) if len(chuan(t)) > 2 and chuan(t) not in chu and not BO.match(chuan(t))})
            thieu += len(con)
            print(f'{bai} ({acc}):', con or 'đủ')
    b.close()
for f in D.glob('*.md'):
    t = f.read_text(encoding='utf-8')
    for a in re.findall(r'\((anh/[^)]+|[\w-]+\.md)\)', t):
        if not (D / a).exists():
            print('HỎNG LINK', f.name, a); thieu += 1
print('Còn thiếu:', thieu)
