# -*- coding: utf-8 -*-
"""Vẽ bộ sơ đồ quy trình Kho BK ra diagrams/flow/*.png:  python tools/flow/ve_flow.py
Nội dung theo docs/chi-tiet/04-ca-su-dung.md và 03-quy-tac-nghiep-vu.md. Quy trình đổi thì sửa các hàm f0, f1... rồi chạy lại."""
import math, pathlib, sys
from playwright.sync_api import sync_playwright
from bieu_tuong import ICON, O, at, c, hop, p

OUT = pathlib.Path(__file__).resolve().parents[2] / 'diagrams' / 'flow'
NAU = dict(nut=('#f3f9ff', '#e2f0ff', '#a9cffa'), hoi=('#f4faff', '#eaf4ff', '#8fbdf2'), xong=('#f2fcf5', '#e0f6e7', '#9ad9ae'))
MAU = dict(xanh=('#cbe3ff', '#1a51b8'), do=('#fddcda', '#c1271d'), la=('#d5f2db', '#128043'))
STYLE = '''.t{font-size:19px;font-weight:600;fill:#14459f;text-anchor:middle}.s{font-size:14.5px;font-weight:500;fill:#5673a3;text-anchor:middle}
.n{font-size:17.5px;font-weight:700;text-anchor:middle}.d{fill:none;stroke:#66707f;stroke-width:2}'''
FONT = 'https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@500;600;700;800&display=block'


class Ve:
    def __init__(s, ten, w, h): s.ten, s.w, s.h, s.day, s.hop, s.n = ten, w, h, [], [], {}

    def nut(s, id, x, y, w, h, icon, chu, phu='', kieu='nut'):
        """Một ô: biểu tượng bên trái, chữ chính và dòng phụ bên phải. kieu: nut / hoi (câu hỏi) / xong (kết thúc)."""
        vien = 'stroke-dasharray="6 5"' if kieu == 'hoi' else 'filter="url(#bong)"'
        g = f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="18" fill="url(#{kieu})" stroke="{NAU[kieu][2]}" stroke-width="1.6" {vien}/>'
        t = min(.94, (h-18)/80); trai = x-w/2+20+100*t+8; cx = (trai + x+w/2-16)/2
        g += at(x-w/2+20, y-40*t, t, ICON[icon]())
        chinh, dong = chu.split('\n'), phu.split('\n') if phu else []
        ty = y - (len(chinh)*27 + len(dong)*21 + (3 if dong else 0))/2 + 20
        for l in chinh: g += f'<text class="t" x="{cx}" y="{ty}">{l}</text>'; ty += 27
        for l in dong: g += f'<text class="s" x="{cx}" y="{ty-1}">{l}</text>'; ty += 21
        s.hop.append((id, x+w/2-16-trai, g)); s.n[id] = (x, y, w, h)

    def nhan(s, id, x, y, chu, mau='xanh'):
        w = 44 + len(chu)*10.2; nen, ch = MAU[mau]
        s.hop.append((id, w-20, f'<rect x="{x-w/2}" y="{y-20}" width="{w}" height="40" rx="20" fill="{nen}"/><text class="n" x="{x}" y="{y+6.5}" fill="{ch}">{chu}</text>'))
        s.n[id] = (x, y, w, 40)

    def diem(s, a):
        """'id.b' giữa cạnh dưới, '.t' trên, '.l' trái, '.r' phải; '.b+80' lệch dọc theo cạnh."""
        if not isinstance(a, str): return a
        i, k = a.rsplit('.', 1); lech = float(k[1:] or 0); x, y, w, h = s.n[i]
        return {'b': (x+lech, y+h/2), 't': (x+lech, y-h/2), 'l': (x-w/2, y+lech), 'r': (x+w/2, y+lech)}[k[0]]

    def noi(s, *a, mui=True):
        P = [s.diem(z) for z in a]; d = f'M{P[0][0]} {P[0][1]}'
        if mui:
            (px, py), (ex, ey) = P[-2:]; dai = math.hypot(ex-px, ey-py)
            P[-1] = (ex-(ex-px)/dai*3, ey-(ey-py)/dai*3)
        for (x0, y0), (x1, y1), (x2, y2) in zip(P, P[1:], P[2:]):
            l1, l2 = math.hypot(x1-x0, y1-y0), math.hypot(x2-x1, y2-y1); q = min(14, l1/2, l2/2)
            d += f'L{x1-(x1-x0)/l1*q} {y1-(y1-y0)/l1*q}Q{x1} {y1} {x1+(x2-x1)/l2*q} {y1+(y2-y1)/l2*q}'
        s.day.append(f'<path d="{d}L{P[-1][0]} {P[-1][1]}" class="d"' + (' marker-end="url(#mui)"' if mui else '') + '/>')

    def doc(s, *ids):
        for a, b in zip(ids, ids[1:]): s.noi(a+'.b', b+'.t')

    def svg(s):
        m = s.w/2; tw = min(s.w-230, 130+len(s.ten)*18.5); x0 = m-tw/2
        mau = ''.join(f'<linearGradient id="{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>' for k, (a, b, _) in NAU.items())
        cham = ''.join(c(x0+tw+24+i*16, 42+j*14, 3, '#b9cdf3') for i in range(4) for j in range(2))
        tia = p(f'M{x0-32} 56l13 4M{x0-25} 76l11 -4M{x0-24} 34l10 9', st=O, w=3.4)
        than = ''.join(f'<g class="o" data-id="{i}" data-rong="{w}">{g}</g>' for i, w, g in s.hop)
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" font-family="'Be Vietnam Pro','Segoe UI',Arial,sans-serif">
<defs>{mau}<linearGradient id="dau" x1="0" x2="1" y2=".4"><stop offset="0" stop-color="#1c55bd"/><stop offset="1" stop-color="#2f78e2"/></linearGradient>
<filter id="bong" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#3b74c4" flood-opacity=".16"/></filter>
<marker id="mui" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="13" markerHeight="13" markerUnits="userSpaceOnUse" orient="auto"><path d="M2 1.5L10 6L2 10.5" fill="none" stroke="#66707f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<style>{STYLE}</style><rect width="{s.w}" height="{s.h}" fill="#f5f8fd"/>
<rect x="{x0}" y="16" width="{tw}" height="68" rx="16" fill="url(#dau)"/>{hop(x0+22, 8, 1.28)}{tia}{cham}
<text x="{m+42}" y="60" font-size="27" font-weight="800" fill="#fff" text-anchor="middle">{s.ten}</text>{"".join(s.day)}{than}</svg>'''


# ---------------------------------------------------------------------------- các quy trình
def f0():
    v = Ve('QUY TRÌNH TỔNG QUAN KHO BK', 1180, 1245)
    v.nut('a', 590, 155, 450, 90, 'brand', 'Brand giao hàng mẫu\nvề tầng Trệt')
    v.nut('b', 590, 280, 450, 90, 'tem', 'PIC phụ dán tem RFID,\nquét và nhập thông tin')
    v.nut('k', 590, 410, 450, 100, 'kho', 'Hàng ở trạng thái\nTrong kho')
    v.nut('q', 590, 540, 450, 78, 'hoi', 'Hàng dùng vào việc gì?', kieu='hoi')
    v.nhan('p1', 230, 640, 'Đi live'); v.nhan('p2', 590, 640, 'Cho mượn'); v.nhan('p3', 950, 640, 'Rời kho hẳn', 'do')
    v.nut('l1', 230, 740, 330, 96, 'nam', 'PIC chính duyệt\nphiếu xuất')
    v.nut('l2', 230, 870, 330, 96, 'live', 'Quét tem,\nmang ra studio')
    v.nut('m1', 590, 740, 330, 96, 'nu_dt', 'KOL gửi yêu cầu,\nkho duyệt')
    v.nut('m2', 590, 870, 330, 96, 'nam_hop', 'Bàn giao, ký nhận,\ntheo dõi hạn trả')
    v.nut('r1', 950, 740, 330, 96, 'phieu', 'Chọn lý do', 'Trả brand, Event,\nThanh lý…')
    v.nut('r2', 950, 870, 330, 96, 'xe', 'Nếu gửi vận chuyển', 'Bắt buộc có ảnh\nvà mã vận đơn')
    v.nut('n', 410, 1030, 470, 96, 've', 'Quét nhận lại,\nghi tình trạng hàng')
    v.nut('q2', 410, 1160, 400, 78, 'hoi', 'Hàng còn dùng được?', kieu='hoi')
    v.nhan('c', 120, 1160, 'Còn', 'la'); v.nhan('kh', 745, 1160, 'Không', 'do')
    v.nut('x', 950, 1030, 330, 96, 'xong', 'Trừ tồn kho,\nlưu lịch sử', kieu='xong')
    v.doc('a', 'b', 'k', 'q', 'p2', 'm1', 'm2'); v.doc('p1', 'l1', 'l2'); v.doc('p3', 'r1', 'r2', 'x'); v.doc('n', 'q2')
    v.noi('q.b-110', (480, 600), (230, 600), 'p1.t'); v.noi('q.b+110', (700, 600), (950, 600), 'p3.t')
    v.noi('l2.b', (230, 948), (410, 948), 'n.t'); v.noi('m2.b', (590, 948), (410, 948), 'n.t')
    v.noi('q2.l', 'c.r'); v.noi('c.l', (34, 1160), (34, 410), 'k.l')
    v.noi('q2.r', 'kh.l'); v.noi('kh.r', (1148, 1160), (1148, 740), 'r1.r')
    return v


def f1():
    v = Ve('FLOW 1 – NHẬN HÀNG VÀ NHẬP KHO', 1086, 1385)
    v.nut('a', 543, 150, 450, 86, 'brand', 'Brand giao hàng\nvề tầng Trệt')
    v.nut('b', 543, 270, 450, 90, 'nu_to', 'PIC phụ đối chiếu với\ndanh sách sản phẩm')
    v.nut('q', 543, 388, 420, 74, 'hoi', 'Có trong danh sách?', kieu='hoi')
    v.nhan('k', 250, 482, 'Không', 'do'); v.nhan('c', 780, 482, 'Có', 'la')
    v.nut('k1', 250, 582, 390, 100, 'phieu_bao', 'Chưa có trong hệ thống\nthì Quản kho tạo trước')
    v.nut('k2', 250, 712, 390, 100, 'kho', 'Nhập Tồn kho lưu trữ', 'Không dán tem,\nquản lý theo số lượng', 'xong')
    v.nut('c1', 780, 582, 430, 100, 'tem', 'Dán tem RFID', 'Mỗi món một tem, hàng nhỏ\ngom nhóm dùng tem chung')
    v.nut('c2', 780, 712, 430, 90, 'may', 'Quét tem bằng\nmáy cầm tay')
    v.nut('c3', 780, 836, 430, 90, 'csdl', 'Chọn sản phẩm, hệ thống\ntự điền thông tin mẫu')
    v.nut('c4', 780, 966, 430, 100, 'lich', 'Nhập thông tin từng món', 'Hạn sử dụng, ngày giờ nhận,\ntình trạng, mục đích')
    v.nut('q2', 780, 1096, 430, 74, 'to', 'Đủ ô bắt buộc?', kieu='hoi')
    v.nhan('t', 330, 1190, 'Chưa', 'do'); v.nhan('d', 820, 1190, 'Đủ', 'la')
    v.nut('t1', 310, 1295, 390, 96, 'phieu_bao', 'Báo ô còn thiếu\nđể nhập bổ sung')
    v.nut('d1', 820, 1295, 430, 100, 'kho_ok', 'Xác nhận nhập kho', 'Trạng thái Trong kho,\nghi lịch sử', 'xong')
    v.doc('a', 'b', 'q'); v.doc('k', 'k1', 'k2'); v.doc('c', 'c1', 'c2', 'c3', 'c4', 'q2')
    v.noi('q.b-80', (463, 444), (250, 444), 'k.t'); v.noi('q.b+80', (623, 444), (780, 444), 'c.t')
    v.noi('q2.b-100', (680, 1152), (330, 1152), 't.t'); v.noi('q2.b+40', 'd.t'); v.noi('t.b', 't1.t+20'); v.noi('d.b', 'd1.t')
    v.noi('t1.l', (60, 1295), (60, 966), 'c4.l')
    return v


def f2():
    v = Ve('FLOW 2 – XUẤT LIVE VÀ NHẬN LẠI', 1086, 1285)
    v.nut('a', 543, 155, 470, 100, 'nu_to', 'PIC phụ tạo yêu cầu xuất', 'Phiên live, studio,\nsản phẩm, số lượng')
    v.nut('q', 543, 280, 420, 78, 'nam', 'PIC chính duyệt?', kieu='hoi')
    v.nhan('t', 270, 376, 'Từ chối', 'do'); v.nhan('d', 760, 376, 'Duyệt', 'la')
    v.nut('t1', 270, 476, 360, 96, 'phieu_bao', 'PIC phụ xem lý do,\nsửa và gửi lại')
    v.nut('d1', 760, 476, 430, 96, 'may', 'Soạn hàng,\nquét tem từng món')
    v.nut('d2', 760, 606, 430, 100, 'to_ok', 'Chọn mục đích, studio,\nxác nhận xuất', 'Hệ thống trừ tồn')
    v.nut('l', 760, 738, 430, 100, 'live', 'Hàng ở studio,\nlên live')
    v.nut('q2', 760, 868, 430, 74, 'hoi', 'Sau live, hàng đi đâu?', kieu='hoi')
    v.nhan('s', 300, 964, 'Live tiếp nơi khác'); v.nhan('v', 820, 964, 'Về kho', 'la')
    v.nut('s1', 300, 1064, 390, 96, 'hop', 'Quét tem, chuyển\nsang studio mới')
    v.nut('v1', 820, 1064, 430, 96, 've', 'Quét nhận lại từng món', 'Ghi Chưa dùng hoặc Đã dùng')
    v.nut('v2', 820, 1196, 430, 100, 'kho_ok', 'Hàng về Trong kho', 'Cộng lại tồn, báo nếu số lượng\nlệch so với lúc xuất', 'xong')
    v.doc('a', 'q'); v.doc('t', 't1'); v.doc('d', 'd1', 'd2', 'l', 'q2'); v.doc('s', 's1'); v.doc('v', 'v1', 'v2')
    v.noi('q.b-80', (463, 338), (270, 338), 't.t'); v.noi('q.b+80', (623, 338), (760, 338), 'd.t'); v.noi('t1.l', (46, 476), (46, 155), 'a.l')
    v.noi('q2.b-100', (660, 924), (300, 924), 's.t'); v.noi('q2.b+60', 'v.t'); v.noi('s1.l', (60, 1064), (60, 738), 'l.l')
    return v


def f3():
    v = Ve('FLOW 3 – CHO KOL MƯỢN HÀNG', 1086, 1602)
    v.nut('a', 543, 155, 480, 100, 'nu_dt', 'Người mượn mở link riêng', 'Chọn sản phẩm, số lượng,\nngày trả')
    v.nut('q', 543, 284, 460, 82, 'csdl', 'Còn hàng và trong\ngiới hạn mượn?', kieu='hoi')
    v.nhan('k', 250, 384, 'Không', 'do'); v.nhan('c', 780, 384, 'Có', 'la')
    v.nut('k1', 250, 484, 350, 96, 'phieu_bao', 'Báo lý do,\nngười mượn chọn lại')
    v.nut('c1', 780, 484, 430, 96, 'chuong0', 'Gửi yêu cầu tới\nkho của shop')
    v.nut('q2', 780, 610, 430, 96, 'nam', 'Kho duyệt?', 'Tài khoản nội bộ nào của kho\ncũng duyệt được', 'hoi')
    v.nhan('t', 310, 708, 'Từ chối', 'do'); v.nhan('d', 820, 708, 'Duyệt', 'la')
    v.nut('t1', 310, 808, 390, 96, 'nu_dt', 'Người mượn thấy\nlý do từ chối')
    v.nut('d1', 820, 808, 430, 96, 'may', 'PIC phụ soạn hàng,\nquét tem')
    v.nut('d2', 820, 938, 430, 100, 'nu_hop', 'Bàn giao, ký nhận', 'Chụp ảnh; người ở xa thì gửi\nkèm mã vận đơn')
    v.nut('d3', 820, 1066, 430, 94, 'lich', 'Đang mượn,\nnhắc trước hạn trả')
    v.nut('q3', 820, 1186, 430, 74, 'hoi', 'Đến hạn, đã trả chưa?', kieu='hoi')
    v.nhan('h', 310, 1282, 'Quá hạn', 'do'); v.nhan('r', 860, 1282, 'Đã trả', 'la')
    v.nut('h1', 310, 1382, 410, 96, 'chuong', 'Cảnh báo PIC và\nQuản kho để đòi hàng')
    v.nut('r1', 820, 1382, 430, 96, 've', 'Quét nhận lại,\nghi tình trạng, chụp ảnh')
    v.nut('r2', 820, 1512, 430, 100, 'kho_ok', 'Hàng về Trong kho', 'Món hỏng, mất thì không về kho,\nghi vào hồ sơ người mượn', 'xong')
    v.doc('a', 'q'); v.doc('k', 'k1'); v.doc('c', 'c1', 'q2'); v.doc('t', 't1'); v.doc('d', 'd1', 'd2', 'd3', 'q3'); v.doc('h', 'h1'); v.doc('r1', 'r2')
    v.noi('q.b-80', (463, 346), (250, 346), 'k.t'); v.noi('q.b+80', (623, 346), (780, 346), 'c.t'); v.noi('k1.l', (36, 484), (36, 155), 'a.l')
    v.noi('q2.b-100', (680, 674), (310, 674), 't.t'); v.noi('q2.b+40', 'd.t')
    v.noi('q3.b-100', (720, 1242), (310, 1242), 'h.t'); v.noi('q3.b+40', 'r.t'); v.noi('r.b', 'r1.t+40'); v.noi('h1.l', (60, 1382), (60, 1186), 'q3.l')
    return v


def f4():
    v = Ve('FLOW 4 – HÀNG CẬN DATE VÀ TRẢ BRAND', 1086, 1598)
    v.nut('a', 543, 155, 480, 100, 'lich', 'Hệ thống kiểm tra mỗi ngày', 'Hạn dùng còn ≤ 90 ngày\nhoặc lưu kho từ 3 tháng')
    v.nut('b', 543, 282, 480, 92, 'chuong', 'Cảnh báo PIC chính,\nPIC phụ và Quản kho')
    v.nut('q', 543, 400, 420, 74, 'hoi', 'Cần trả brand?', kieu='hoi')
    v.nhan('k', 250, 496, 'Không'); v.nhan('c', 780, 496, 'Có')
    v.nut('k1', 250, 612, 400, 100, 'nhom', 'PIC chính hoặc\nPIC phụ quyết định\nthanh lý')
    v.nut('c1', 780, 612, 430, 100, 'nam', 'PIC chính liên hệ brand', 'Brand chưa trả lời thì món\nvẫn nằm trong cảnh báo')
    v.nut('q2', 780, 742, 430, 78, 'brand', 'Brand trả lời sao?', kieu='hoi')
    v.nhan('tl', 410, 742, 'Cho thanh lý'); v.nhan('nl', 780, 838, 'Nhận lại', 'la')
    v.nut('k2', 250, 880, 400, 100, 'xong', 'Rời kho: Thanh lý', 'Ghi lý do, trừ tồn,\nlưu lịch sử', 'xong')
    v.nut('n1', 780, 938, 430, 96, 'tem', 'Tạo phiếu Trả brand,\nquét tem từng món')
    v.nut('n2', 780, 1068, 430, 100, 'phieu_ok', 'Chụp ảnh gửi shipper,\nnhập mã vận đơn', 'Thiếu thì chưa gửi được')
    v.nut('n3', 780, 1194, 430, 90, 'xe', 'Giao cho vận chuyển')
    v.nut('q3', 780, 1312, 430, 74, 'hoi', 'Giao thành công?', kieu='hoi')
    v.nhan('h', 300, 1408, 'Thất bại, hoàn về', 'do'); v.nhan('g', 820, 1408, 'Đã giao', 'la')
    v.nut('h1', 300, 1508, 400, 96, 've', 'Quét nhận lại,\nhàng về Trong kho')
    v.nut('g1', 820, 1508, 430, 100, 'xong', 'Rời kho: Đã trả brand', 'Trừ tồn, lưu lịch sử', 'xong')
    v.doc('a', 'b', 'q'); v.doc('k', 'k1', 'k2'); v.doc('c', 'c1', 'q2', 'nl', 'n1', 'n2', 'n3', 'q3'); v.doc('h', 'h1'); v.doc('g', 'g1')
    v.noi('q.b-80', (463, 456), (250, 456), 'k.t'); v.noi('q.b+80', (623, 456), (780, 456), 'c.t')
    v.noi('q2.l', 'tl.r'); v.noi('tl.l', (251, 742))
    v.noi('q3.b-100', (680, 1368), (300, 1368), 'h.t'); v.noi('q3.b+40', 'g.t')
    return v


FLOW = {'0-tong-quan': f0, '1-nhap-kho': f1, '2-xuat-live': f2, '3-cho-muon': f3, '4-can-date-tra-brand': f4}
KIEM = '''()=>{const o=[];document.querySelectorAll('g.o').forEach(g=>g.querySelectorAll(':scope>text').forEach(t=>{const w=t.getComputedTextLength();
if(w>+g.dataset.rong+4)o.push(g.dataset.id+': "'+t.textContent+'" rộng '+Math.round(w)+' / '+Math.round(g.dataset.rong))}));
if(!document.fonts.check('600 19px "Be Vietnam Pro"'))o.push('chưa tải được font Be Vietnam Pro');return o}'''

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel='msedge')
        for ten, f in FLOW.items():
            v = f(); pg = b.new_page(viewport={'width': v.w, 'height': v.h}, device_scale_factor=2)
            pg.set_content(f'<link rel="stylesheet" href="{FONT}"><style>body{{margin:0}}svg{{display:block}}</style>{v.svg()}', wait_until='networkidle')
            pg.evaluate('document.fonts.ready.then(()=>1)')
            for e in pg.evaluate(KIEM): print('LỖI', ten, e)
            pg.screenshot(path=str(OUT / f'{ten}.png')); pg.close(); print('Đã vẽ', ten)
        b.close()
