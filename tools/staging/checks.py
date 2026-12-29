# -*- coding: utf-8 -*-
"""
Các tool kiểm tra CHỈ XEM (không ghi dữ liệu) trên staging.
Mỗi tool nhận (page) đã đăng nhập đúng tài khoản và trả về danh sách Result.
"""
import re
from common import goto, main_text, num_after, tong_mon, Result

# ------------------------------------------------------------------ 1. quyền vào trang
# (mã TC, tài khoản, đường dẫn, mong đợi, nội dung). mong đợi: 'chan' = phải bị chuyển đi nơi khác
ACCESS = [
    ('PP-02', 'pic_phu', ['/head'], 'chan', 'PIC phụ không vào được trang Quản kho'),
    ('PP-03', 'pic_phu', ['/panel/config', '/panel/team', '/panel/import'], 'chan', 'PIC phụ không vào được Cấu hình, Nhân sự, Nhập file'),
    ('PP-07', 'pic_phu', ['/staff/samples/new'], 'chan', 'PIC phụ không tạo được sản phẩm'),
    ('PC-05', 'lucky', ['/panel/config', '/panel/team'], 'chan', 'PIC chính không vào được Cấu hình, Nhân sự'),
    ('PC-06', 'lucky', ['/head'], 'chan', 'PIC chính không vào giao diện Quản kho (chờ người chốt xác nhận)'),
    ('QK-03', 'quan_kho', ['/panel/config', '/panel/team', '/panel/import', '/panel/samples/exit-reasons'], 'chan',
     'Quản kho không vào được Cấu hình, Nhân sự, Nhập file, Lý do xuất kho'),
]


def access(page, account):
    out = []
    for tc, acc, paths, expect, title in ACCESS:
        if acc != account:
            continue
        leaked = []
        for p in paths:
            final = goto(page, p, wait=1200)
            if final.rstrip('/') == p.rstrip('/'):      # web tải chậm thì chưa kịp đẩy đi: mở lại, chờ lâu hơn rồi mới kết luận (28/12: việc 76 báo nhầm)
                final = goto(page, p, wait=4000)
            if final.rstrip('/') == p.rstrip('/'):
                leaked.append(p)
        ok = not leaked
        if leaked and leaked[0] != paths[-1]:
            goto(page, leaked[0], wait=1200)               # để ảnh chụp đúng trang bị lọt
        out.append(Result(tc, account, 'Quyền', title, ok,
                          'Bị chặn đúng ở: ' + ', '.join(paths) if ok else 'Vẫn vào được: ' + ', '.join(leaked)))
    if account == 'pic_phu':                     # chốt 15/12/2026: menu không có mục Nhân viên là đạt; gõ thẳng link chỉ ghi nhận
        goto(page, '/staff', wait=1500)
        menu = page.locator('a[href="/staff/mine/staff"]').count()
        opens = goto(page, '/staff/mine/staff', wait=1200) == '/staff/mine/staff'
        out.append(Result('PP-06', account, 'Quyền', 'Menu của PIC phụ không có mục Nhân viên', not menu,
                          ('Menu có mục Nhân viên' if menu else 'Menu không có mục Nhân viên') + ('. Ghi nhận: gõ thẳng link thì trang vẫn mở' if opens else '')))
    return out


# ------------------------------------------------------------------ 2. phạm vi kho
OTHER = re.compile(r'\b(MIN|MIT|Kho Min|Kho Mit)\b')


def scope(page, account):
    if account not in ('lucky', 'pic_phu'):
        return []
    out = []
    tc = {'lucky': 'PC-04', 'pic_phu': 'PP-04'}[account]
    final = goto(page, '/panel/samples', wait=2000)
    rows = page.locator('tbody tr')
    n = rows.count()
    leak = [r for r in (rows.nth(i).inner_text() for i in range(n)) if OTHER.search(r)]
    ok = final != '/panel/samples' or not leak
    out.append(Result(tc, account, 'Quyền', 'Trang /panel/samples không lộ sản phẩm của Kho Min, Kho Mit', ok,
                      f'Thấy {n} dòng, trong đó {len(leak)} dòng thuộc kho khác' if not ok else
                      ('Bị chặn' if final != '/panel/samples' else f'{n} dòng, đều thuộc Kho Lucky')))
    stock = '/staff/stock' if account == 'lucky' else '/panel/stock'
    tc2 = {'lucky': 'PC-02', 'pic_phu': 'PP-05'}[account]
    final = goto(page, stock)
    t = main_text(page)
    ok = final != stock or not re.search(r'Kho Min|Kho Mit', t)
    out.append(Result(tc2, account, 'Quyền', f'Trang Tồn kho ({stock}) chỉ có Kho Lucky trong bộ lọc kho', ok,
                      'Chỉ có Kho Lucky' if ok else 'Bộ lọc có Kho Min / Kho Mit'))
    return out


# ------------------------------------------------------------------ 3. số liệu khớp nhau
def _group_live(t):
    """Số món chưa rời kho / tiêu hủy trong một dòng NHÓM, ví dụ "Đã tiêu hủy 1 Trong kho 13" là 13."""
    states = 'Trong kho|Tại studio|Đang live|Đang cho mượn|Thất lạc|Đang vận chuyển|Chờ xuất kho|Đang giữ cho phiếu mượn|Đã yêu cầu'
    return sum(int(n) for n in re.findall(rf'(?:{states})\s+(\d+)\b', t))


def _cmp(tc, account, title, a_name, a, b_name, b, *more):
    """So 2 (hoặc nhiều) con số cùng ý nghĩa. Tên mỗi số ghi rõ trang › khung › ô để người đọc tìm được."""
    pairs = [(a_name, a), (b_name, b)] + [(more[i], more[i + 1]) for i in range(0, len(more), 2)]
    vals = [v for _, v in pairs]
    ok = None if None in vals else len(set(vals)) == 1
    return Result(tc, account, 'Số liệu', title, ok, '; '.join(f'{n} = {v}' for n, v in pairs))


def reconcile(t):
    """Đối soát tồn: Tồn đầu + Nhập mới + Nhập lại − Xuất − Tiêu huỷ = Tồn cuối."""
    sec = t[t.find('Đối soát tồn'):]
    def v(label):
        m = re.search(re.escape(label) + r'\s*\n?\s*([+−-]?\s*\d+)', sec)
        if not m:
            return None
        n = int(re.sub(r'\D', '', m.group(1)))
        return -n if label.startswith('Tồn') and re.match('[−-]', m.group(1)) else n      # tồn có thể âm; dấu ở Xuất / Tiêu hủy chỉ để hiển thị
    vals = [v('Tồn đầu kỳ'), v('Nhập mới'), v('Nhập lại kho'), v('Xuất kho'), v('Tiêu hủy'), v('Tồn cuối kỳ (trong kho)')]
    if None in vals:
        return None, 'Không đọc được bảng đối soát'
    d, n, r, x, h, c = vals
    return d + n + r - x - h == c, f'{d} + {n} + {r} − {x} − {h} = {d + n + r - x - h}; trang ghi Tồn cuối {c}'


def numbers(page, account):
    out = []
    if account in ('quan_kho', 'admin'):
        home = {'quan_kho': '/head', 'admin': '/panel'}[account]
        pre = {'quan_kho': 'QK', 'admin': 'AD'}[account]
        goto(page, home, wait=2500)
        d = main_text(page)
        goto(page, home + '/stock', wait=2500)
        s = main_text(page)
        studio_stock = (lambda m: int(m.group(1)) if m else None)(re.search(r'(\d+) ở studio', s))
        chart = (lambda m: int(m.group(1)) if m else None)(re.search(r'(\d+)\s*\n?\s*(?:thẻ|món)\s*\n?\s*đang có trong kho', d))
        by_state = d[max(d.find('Thẻ theo trạng thái'), d.find('Hàng theo trạng thái')):]
        out.append(_cmp(f'{pre}-08' if pre == 'QK' else 'AD-80', account,
                        'Số món đang trong kho khớp nhau ở 3 chỗ: Tổng quan (ô Tồn kho và khung Thẻ theo trạng thái) và trang Tồn kho',
                        'Tổng quan › ô Tồn kho "… thẻ đang có trong kho"', chart,
                        'Tổng quan › khung Thẻ theo trạng thái › Trong kho', num_after(by_state, 'Trong kho'),
                        'Tồn kho › ô Đang trong kho', num_after(s, 'Đang trong kho')))
        out.append(_cmp(f'{pre}-09' if pre == 'QK' else 'AD-81', account, 'Số món đang ở studio khớp giữa Tổng quan và Tồn kho',
                        'Tổng quan › khung Thẻ theo trạng thái › Đang ở studio', num_after(by_state, 'Đang ở studio'),
                        'Tồn kho › ô Đã xuất, chưa về › "… ở studio"', studio_stock))
        ok, note = reconcile(s)
        out.append(Result('QK-38' if pre == 'QK' else 'AD-82', account, 'Số liệu', 'Đối soát tồn cộng trừ ra đúng Tồn cuối', ok, note))
    if account in ('lucky', 'pic_phu'):
        goto(page, '/staff', wait=2500)
        d = main_text(page)
        goto(page, '/staff/mine/units')
        u = main_text(page)
        # Ô "Thẻ RFID đã gán" đếm món CHƯA rời kho / tiêu hủy, gồm cả hàng không thẻ; dòng "… thẻ đã gán" ở trang
        # Đơn vị chỉ đếm món có thẻ thật, gồm cả món đã rời kho. Hai số khác nghĩa, nên đếm từng dòng để so.
        page.wait_for_timeout(1000)
        rows = [t for t in page.locator('tbody tr').all_inner_texts() if re.search(r'\b[0-9A-F]{24}\b', t)]
        groups = [t for t in rows if re.search(r'\bNHÓM\b', t)]           # một thẻ chung = một dòng nhưng nhiều món
        live = [t for t in rows if t not in groups and 'Đã rời kho' not in t and 'Đã tiêu hủy' not in t]
        in_group = sum(_group_live(t) for t in groups)
        tagless = sum('MÃ TẠO' in t for t in live)
        one_page = 'Trang 1/1' in u
        r = _cmp('PC-56' if account == 'lucky' else 'PP-24a', account,
                 'Tổng quan "Thẻ RFID đã gán" bằng số món chưa rời kho ở trang Đơn vị',
                 'Tổng quan › ô Thẻ RFID đã gán', tong_mon(d),
                 'Đơn vị của tôi › số món chưa rời kho / tiêu hủy', len(live) + in_group if one_page else None)
        r.note += f' (trong đó {in_group} món trong thẻ chung, {tagless} món không có thẻ RFID)'
        out.append(r)
        goto(page, '/staff/stock', wait=2500)
        s = main_text(page)
        # 15/12/2026: chốt bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc" khỏi trang Tồn kho
        gone = 'Trong các lượt xuất' not in s
        out.append(Result('PC-57' if account == 'lucky' else 'PP-24b', account, 'Đúng',
                          'Tồn kho: đã bỏ dòng "Trong các lượt xuất: … đã về · … chưa về · … thất lạc"', gone or None,
                          'Không còn dòng này' if gone else 'Dòng này vẫn còn trên staging, chờ bản có gỡ'))
        ok, note = reconcile(s)
        out.append(Result('PC-58' if account == 'lucky' else 'PP-24c', account, 'Số liệu', 'Đối soát tồn cộng trừ ra đúng Tồn cuối', ok, note))
    return out


TOOLS = [access, scope, numbers]          # harness lặp qua danh sách này cho từng tài khoản
