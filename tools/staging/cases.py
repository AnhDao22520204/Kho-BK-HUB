# -*- coding: utf-8 -*-
"""
Các trường hợp CHỈ XEM hoặc THỬ CHẶN của 4 kịch bản (không để lại dữ liệu).
Mỗi hàm một trường hợp: trả (ok, ghi chú). ok = True đạt / False lỗi chắc chắn / None cần người xem.
False sẽ tự thành một việc trên Hub (hub.py), nên chỉ dùng False khi chắc chắn là lỗi.
"""
import csv
import datetime as dt
import re
import tempfile
from pathlib import Path
from common import PIC_PHU, QUAN_KHO, Result, goto, main_text, num_after, tong_mon, TAG

CASES = []                                     # (mã, tài khoản, loại, nội dung, hàm)
MIT_EPC = '534600000000000000000011'           # món thật của Kho Mit: chỉ xem, không bấm nút ghi dữ liệu
MIT_SAMPLE = '/staff/samples/07cbb33f-1949-4ef8-8a59-f3fd3a26d84f'
NO_EPC = 'F' * 24                              # mã không tồn tại
STORES = ('LUCKY', 'MIN', 'MIT')
EPC = re.compile(r'\b[0-9A-F]{24}\b')
_memo = {}


def case(tc, account, kind, title):
    def deco(fn):
        CASES.append((tc, account, kind, title, fn))
        return fn
    return deco


def run(page, account):
    out = []
    page.set_default_timeout(12000)
    for tc, acc, kind, title, fn in CASES:
        if acc != account:
            continue
        try:
            ok, note = fn(page)
        except Exception as e:
            ok, note = None, 'Script không chạy hết: ' + str(e).splitlines()[0][:160]
        out.append(Result(tc, account, kind, title, ok, note))
    page.set_default_timeout(30000)            # trả lại mặc định cho các bộ chạy sau
    return out


# ---------------------------------------------------------------- dùng chung
def lines(t):
    return [x.strip() for x in t.split('\n') if x.strip()]


def need_menu(page, home, want, ban=()):
    goto(page, home)
    m = page.evaluate("""[...document.querySelectorAll('a[href^="/"]')].filter(a => !a.closest('main table'))
        .map(a => a.innerText.trim()).filter(Boolean)""")
    miss, extra = [w for w in want if w not in m], [w for w in ban if w in m]
    note = f'Đủ {len(want)} mục' if not miss else 'Thiếu: ' + ', '.join(miss)
    if extra:
        note += '; không được có nhưng thấy: ' + ', '.join(extra)
    return not miss and not extra, note


def tab_of(page, name):
    m = page.locator('main')
    return m.locator('button, [role=tab]').filter(has_text=re.compile(rf'^\s*{name.replace("/", ".")}\s*\d*\s*$'))


def pick_tab(page, name, last=True):
    t = tab_of(page, name)
    (t.last if last else t.first).click()
    page.wait_for_timeout(1500)


def rows(page):
    return [' '.join(r.split()) for r in page.locator('tbody tr').all_inner_texts() if len(r.split()) > 3]


def attention(page, home, tab):
    goto(page, home, 2200)
    pick_tab(page, tab)
    t = main_text(page)
    return t[t.rfind('Cần chú ý'):]


def total(text):
    m = re.search(r'tổng (\d+)', text)
    return int(m.group(1)) if m else None


def toast(page):
    return ' '.join(x.strip() for x in page.locator('[data-sonner-toast],[role=alert]').all_inner_texts() if x.strip())[:160]


def dash(page, home, store=None):
    if store is None:
        goto(page, home, 2200)
    else:
        pick_tab(page, store, last=False)
        page.wait_for_timeout(800)
    t = main_text(page)
    m = re.search(r'(\d+)\s*(?:thẻ|món)\s*đang có trong kho', t)
    return {'Món đang quản lý': tong_mon(t), 'Đang mượn': num_after(t, 'Thẻ đang mượn', num_after(t, 'Đang mượn')),
            'Trong kho': int(m.group(1)) if m else None}


def store_sum(page, home):
    """Cộng 3 kho so với Toàn kho."""
    whole = dash(page, home)
    parts = [dash(page, home, s) for s in STORES]
    note, diff = [], False
    for k, v in whole.items():
        s = [p[k] for p in parts]
        if v is None or None in s:
            return None, f'Không đọc được ô {k}'
        note.append(f'{k}: Toàn kho {v}, Lucky + Min + Mit = {" + ".join(map(str, s))} = {sum(s)}')
        diff |= v != sum(s)
    return (None if diff else True), '; '.join(note) + ('. Phần lệch có thể là món chưa xếp kho nào, cần đối chiếu' if diff else '')


def notif(page, home):
    goto(page, home, 2000)
    page.locator('button[aria-label*="Thông báo"]:visible').first.click()
    page.wait_for_timeout(1500)
    d = page.locator('[role=dialog]').last
    skip = ('Thông báo', 'Đánh dấu đã đọc tất cả', 'Bật thông báo trên màn hình')
    return d, [x for x in lines(d.inner_text()) if x not in skip and not re.search(r'trước$|^vừa xong', x)]


# ================================================================ ADMIN
@case('AD-01', 'admin', 'Đúng', 'Admin thấy đủ menu cấu hình và nghiệp vụ')
def _(p):
    return need_menu(p, '/panel', ['Nhập dữ liệu', 'Shop', 'Thương hiệu', 'Ngành hàng', 'Mục đích sử dụng', 'Lý do xuất kho',
                                   'Đơn vị vận chuyển', 'Vị trí kho', 'Vị trí studio', 'Nhân sự', 'Nhật ký thao tác', 'Cấu hình',
                                   'Sản phẩm', 'Tồn kho', 'Xuất studio', 'Khoản mượn', 'Vận chuyển'])


@case('AD-08', 'admin', 'Chặn', 'Mời thành viên với email sai định dạng: form không nhận')
def _(p):
    goto(p, '/panel/team')
    p.get_by_text('Mời thành viên').first.click()
    p.wait_for_timeout(800)
    box = p.locator('[role=dialog]').last.get_by_label('Email')
    box.fill('khong-phai-email')               # không bấm Tạo, tránh sinh lời mời thật
    bad = box.evaluate('e => e.type === "email" && !e.checkValidity()')
    return (True if bad else None), 'Ô Email báo sai định dạng khi gõ "khong-phai-email"' if bad else 'Ô Email không tự báo sai, cần thử tay'


@case('AD-15', 'admin', 'Đúng', 'Sắp hết hạn: số ở ô Tổng quan bằng số dòng trong danh sách Cần chú ý')
def _(p):
    b = total(attention(p, '/panel', 'Sắp hết hạn'))
    m = re.search(r'Sắp hết hạn ≤ \d+ ngày\s*(\d+)', main_text(p))
    a = int(m.group(1)) if m else None
    return (None if None in (a, b) else a == b), f'Ô Tổng quan = {a}; danh sách = {b}'


@case('AD-23', 'admin', 'Đúng', 'Lưu kho lâu: chỉ có món từ mốc 90 ngày trở lên')
def _(p):
    if 'Không có sản phẩm nào' in attention(p, '/panel', 'Lưu kho lâu'):
        return True, 'Danh sách trống, có câu báo không có món nào'
    d = [int(x) for r in rows(p) for x in re.findall(r'(\d+) ngày$', r)]
    return (True if d and min(d) >= 90 else None), f'Số ngày đã lưu: {d[:10]}'


@case('AD-28', 'admin', 'Đúng', 'Lưu kho lâu: đổi "Không di chuyển … ngày" thì danh sách lọc theo')
def _(p):
    attention(p, '/panel', 'Lưu kho lâu')
    return filter_days(p, 'Không di chuyển', ('1', '30', '3650'), -1)


def filter_days(p, label, days, order):
    box, n = p.locator('main').get_by_label(label), []
    for d in days:
        box.fill(d)
        box.press('Enter')
        p.wait_for_timeout(1800)
        t = main_text(p)
        n.append(total(t[t.rfind('Cần chú ý'):]))
    note = '; '.join(f'{d} ngày: {x} món' for d, x in zip(days, n))
    return (None if None in n else n == sorted(n, reverse=order < 0)), note


@case('AD-30', 'admin', 'Đúng', 'Cấu hình mượn qua link: tối đa 5 mẫu, 30 ngày')
def _(p):
    goto(p, '/panel/config')
    a, b = p.get_by_label(re.compile('Số (mẫu|đơn vị) cùng lúc')).input_value(), p.get_by_label('Số ngày').first.input_value()
    return (True if (a, b) == ('5', '30') else None), f'Đang đặt {a} đơn vị, {b} ngày'


@case('AD-39', 'admin', 'Chặn', 'Đặt xe vận chuyển: máy chủ đã có khoá cài đặt')
def _(p):
    goto(p, '/panel/config')
    miss = 'APP_SECRET' in main_text(p)
    return (None if miss else True), 'Trang báo máy chủ chưa đặt khoá (APP_SECRET) nên chưa đặt xe được. Chờ đội phát triển cài' if miss else 'Không còn báo thiếu khoá'


@case('AD-52', 'admin', 'Đúng', 'Mục đích sử dụng có đủ nhãn theo BR-32')
def _(p):
    goto(p, '/panel/samples/labels')
    have = lines(main_text(p))
    want = ['Daily - Mass Live', 'Daily - Icon', 'Daily - Uppor', 'SBE', 'Mega đầu tháng', 'Mega giữa tháng', 'Mega cuối tháng', 'Event', 'Trả brand']
    miss = [w for w in want if w not in have]
    return not miss, 'Đủ 9 nhãn' if not miss else 'Thiếu: ' + ', '.join(miss)


@case('AD-53', 'admin', 'Chặn', 'Không còn nhãn Minigame khi nhập kho (BR-31: quà minigame không nhập kho BK)')
def _(p):
    goto(p, '/panel/samples/labels')
    bad = 'Minigame' in lines(main_text(p))
    return (None if bad else True), 'Minigame vẫn còn trong danh sách Mục đích sử dụng (ISS-20)' if bad else 'Không còn Minigame'


@case('AD-58', 'admin', 'Đúng', 'Lý do xuất kho: đủ 4 lý do, đều bắt buộc ghi chú')
def _(p):
    goto(p, '/panel/samples/exit-reasons')
    have = lines(main_text(p))
    miss = [w for w in ('Trả brand', 'Tặng / tiêu hao', 'Xuất kho (lý do khác)', 'Thanh lý') if w not in have]
    on = p.evaluate("""[...document.querySelectorAll('main [role=checkbox], main [role=switch], main input[type=checkbox]')]
        .map(e => e.getAttribute('aria-checked') || String(e.checked))""")
    if miss:
        return None, 'Không có trong danh sách: ' + ', '.join(miss) + '. Admin có thể đã tự xoá (xem Nhật ký thao tác, exit-reasons)'
    every = len(on) >= 4 and on.count('true') == len(on)
    return (True if every else None), f'Đủ 4 lý do; bật "Bắt buộc ghi chú": {on.count("true")}/{len(on)}' + ('' if every else '. Cần nhóm chốt lý do nào phải ghi chú')


@case('AD-59', 'admin', 'Chặn', 'Lý do xuất kho có "Chuyển kho"')
def _(p):
    goto(p, '/panel/samples/exit-reasons')
    ok = 'Chuyển kho' in lines(main_text(p))
    return (True if ok else None), 'Có' if ok else 'Chưa có, trong khi bộ lọc ở trang Vận chuyển lại có (ISS-19)'


@case('AD-62', 'admin', 'Đúng', 'Vị trí kho: 3 kho, mỗi kho đúng PIC chính')
def _(p):
    goto(p, '/panel/locations')
    r = rows(p)
    bad = [k for k in STORES if not any(x.upper().startswith(f'KHO {k} ') and x.endswith(k) for x in r)]
    return (None if bad else True), '; '.join(r)[:220]


def import_check(p, tab, data):
    """Chỉ bấm "Kiểm tra file" (xem trước). Không bao giờ bấm xác nhận nhập."""
    goto(p, '/panel/import')
    if tab:
        p.locator('main [role=tab]').nth(tab).click()
        p.wait_for_timeout(700)
    f = Path(tempfile.gettempdir()) / f'test-auto-{tab}.csv'
    with f.open('w', encoding='utf-8-sig', newline='') as h:
        csv.writer(h).writerows(data)
    p.locator('input[type=file]').first.set_input_files(str(f))
    p.wait_for_timeout(700)
    p.get_by_role('button', name=re.compile('^Kiểm tra (file|tệp)')).click()
    p.wait_for_timeout(3000)
    f.unlink(missing_ok=True)
    return main_text(p)


@case('AD-66', 'admin', 'Chặn', 'Nhập file người dùng có dòng sai: báo đúng dòng, không ghi dòng nào')
def _(p):
    t = import_check(p, 0, [['email', 'role', 'name'], ['test-auto-a@example.com', 'vai-tro-sai', f'{TAG} A'],
                            ['khong-phai-email', 'warehouse-staff', f'{TAG} B']])
    goto(p, '/panel/team')
    ok = 'chưa nhập gì' in t and 'vai-tro-sai' in t and 'khong-phai-email' in t and TAG not in main_text(p)
    return ok, 'Báo dòng 2 sai vai trò, dòng 3 sai email, "chưa nhập gì"; Nhân sự không có thêm ai' if ok else ' '.join(t.split())[-220:]


@case('AD-68', 'admin', 'Biên', 'Nhập file người dùng 501 dòng: bị chặn vì quá 500, báo bằng tiếng Việt')
def _(p):
    t = import_check(p, 0, [['email', 'role', 'name']] + [[f'khong-phai-email-{i}', 'vai-tro-sai', f'{TAG} {i}'] for i in range(501)])
    tail = t[t.find('phone.'):]
    eng, blocked = 'can have at most' in tail, '500' in tail
    if eng:
        return False, 'Bị chặn đúng, nhưng câu báo là tiếng Anh lẫn mã kỹ thuật: "A user sheet can have at most 500 rows USER_IMPORT_TOO_LARGE"'
    return (True if blocked else None), ' '.join(tail.split())[:200]


@case('AD-69', 'admin', 'Chặn', 'Nhập file sản phẩm có thương hiệu chưa tồn tại: báo lỗi, không ghi')
def _(p):
    t = import_check(p, 3, [['brand', 'name', 'shop_name'], [f'{TAG} Thương hiệu không có', f'{TAG} Sản phẩm nhập file', 'dove_store']])
    s = ' '.join(t.split())
    b = p.get_by_role('button', name=re.compile(r'^Nhập \d+ sản phẩm'))
    ok = 'thương hiệu chưa có trong danh mục' in s and (not b.count() or b.first.is_disabled())
    return (True if ok else None), 'Báo "1 thương hiệu chưa có trong danh mục", nút Nhập bị khoá nên không ghi gì' if ok else s[-260:]


@case('AD-72', 'admin', 'Chặn', 'Tải lên file không phải CSV: ô chọn file chỉ nhận .csv')
def _(p):
    goto(p, '/panel/import')
    a = p.locator('input[type=file]').first.get_attribute('accept') or ''
    return (True if '.csv' in a else None), f'Ô chọn file chỉ nhận: {a or "mọi loại file"}'


@case('AD-78', 'admin', 'Số liệu', 'Nhật ký thao tác: lọc theo người ra đúng người, không lộ mật khẩu')
def _(p):
    goto(p, '/panel/audit')
    p.get_by_label('Người thực hiện').select_option(label='Admin')
    p.wait_for_timeout(2000)
    r = rows(p)
    other = [x for x in r if re.search(rf'(trước|qua|thg \d+) ({PIC_PHU}|LUCKY|{QUAN_KHO}|MIN|MIT)\b', x)]
    leak = re.search(r'(password|mat_khau)"?\s*[:=]\s*"?(?![\[*•]|redacted|null)[^\s",}]{4,}', ' '.join(r), re.I)
    note = f'{len(r)} dòng, ' + (f'{len(other)} dòng của người khác' if other else 'đều của Admin') + ('; có dòng nghi chứa mật khẩu' if leak else '; không thấy mật khẩu')
    return (True if r and not other and not leak else None), note


@case('AD-79', 'admin', 'Đúng', 'Nhật ký thao tác: lọc theo đối tượng "loans"')
def _(p):
    goto(p, '/panel/audit')
    b = p.get_by_label('Đối tượng')
    b.fill('loans')
    b.press('Tab')                            # ô này chỉ lọc khi rời ô, bấm Enter không ăn
    p.wait_for_timeout(2500)
    r = rows(p)
    bad = [x for x in r if 'loan' not in x.lower()]
    return (None if not r or bad else True), f'{len(r)} dòng, {len(bad)} dòng không phải loans' + (f', ví dụ: {bad[0][:90]}' if bad else '')


@case('AD-84', 'admin', 'Số liệu', 'Tổng quan Admin: cộng 3 kho bằng Toàn kho')
def _(p):
    return store_sum(p, '/panel')


# ================================================================ QUẢN KHO
@case('QK-01', 'quan_kho', 'Đúng', 'Quản kho thấy đủ menu')
def _(p):
    return need_menu(p, '/head', ['Tổng quan', 'Tồn kho', 'Tra cứu', 'Sản phẩm', 'Đơn vị', 'Xuất studio', 'Khoản mượn', 'Vận chuyển',
                                  'Người mượn', 'Shop', 'Thương hiệu'], ban=['Cấu hình', 'Nhân sự'])


@case('QK-02', 'quan_kho', 'Quyền', 'Quản kho gõ link /panel thì về giao diện của mình')
def _(p):
    f = goto(p, '/panel')
    ok = f.startswith('/head')
    return (True if ok else None), f'Được đưa về {f}' if ok else f'Vẫn vào được {f}: cần chốt Quản kho có dùng giao diện này không'


@case('QK-05', 'quan_kho', 'Quyền', 'Quản kho không có nút Xoá sản phẩm')
def _(p):
    goto(p, '/head/samples')
    c = p.locator('main tbody [role=checkbox]')
    if c.count():
        c.first.click()
        p.wait_for_timeout(700)
    has = [x.strip() for x in p.locator('main button:visible').all_inner_texts() if re.match(r'^\s*(Xoá|Xóa)\b', x)]
    return (None if has else True), 'Thấy nút ' + ', '.join(has) if has else 'Trang Sản phẩm không có nút Xoá'


@case('QK-06', 'quan_kho', 'Số liệu', 'Đơn vị: cộng 3 kho bằng "Mọi kho"')
def _(p):
    goto(p, '/head/units')
    sel, n = p.locator('main select').filter(has=p.locator('option', has_text='Mọi kho')).first, {}
    for k in ('Mọi kho', 'Kho Lucky', 'Kho Min', 'Kho Mit'):
        sel.select_option(label=k)
        p.wait_for_timeout(2000)
        n[k] = total(main_text(p))
    if None in n.values():
        return None, f'Không đọc được số dòng: {n}'
    a, s = n['Mọi kho'], n['Kho Lucky'] + n['Kho Min'] + n['Kho Mit']
    note = f'Mọi kho = {a}; Lucky {n["Kho Lucky"]} + Min {n["Kho Min"]} + Mit {n["Kho Mit"]} = {s}'
    return (True if s == a else None), note + ('' if s == a else f'. {a - s} món không thuộc kho nào, cần xem là dữ liệu mẫu hay đếm sót')


@case('QK-10', 'quan_kho', 'Số liệu', 'Tổng quan Quản kho: cộng 3 kho bằng Toàn kho')
def _(p):
    return store_sum(p, '/head')


@case('TC-10', 'quan_kho', 'Số liệu', 'Tổng quan chia 3 kiểu gắn thẻ, cộng lại bằng tổng số món')
def _(p):
    goto(p, '/head', 2200)
    t = main_text(p)
    if 'Hàng đang quản lý' not in t:
        return False, f'Chưa có ô Hàng đang quản lý, vẫn là một ô "Thẻ RFID đã gán" = {num_after(t, "Thẻ RFID đã gán")}'
    o = t[t.find('Hàng đang quản lý'):]
    n = {}
    for k in ('Thẻ riêng', 'Thẻ chung', 'Không thẻ'):
        m = re.search(re.escape(k) + r'.*?(\d+)\s*món', o, re.S)
        n[k] = int(m.group(1)) if m else None
    if None in n.values():
        return False, f'Thiếu dòng: {n}'
    return sum(n.values()) == tong_mon(t), ' + '.join(f'{k} {v}' for k, v in n.items()) + f' = {sum(n.values())}; tổng ghi {tong_mon(t)}'


@case('QK-11', 'quan_kho', 'Số liệu', 'Thẻ từng kho ghi đúng PIC: Lucky / PIC phụ, MIN, MIT')
def _(p):
    goto(p, '/head', 2200)
    t = ' '.join(main_text(p).split())
    got = re.findall(r'Kho (Lucky|Min|Mit) Xem sản phẩm.*?PIC chính (\S+) PIC phụ (\S+)', t)
    ok = got == [('Lucky', 'LUCKY', PIC_PHU), ('Min', 'MIN', '—'), ('Mit', 'MIT', '—')]
    return (True if ok else None), '; '.join(f'Kho {a}: {b} / {c}' for a, b, c in got)


@case('QK-12', 'quan_kho', 'Đúng', 'Biểu đồ Tồn kho đổi theo Ngày / Tuần / Tháng / Quý / Năm')
def _(p):
    goto(p, '/head', 2200)
    seen = {}
    for k in ('Ngày', 'Tuần', 'Tháng', 'Quý', 'Năm'):
        pick_tab(p, k, last=False)
        t = main_text(p)
        seen[k] = ' '.join(t[t.find('Tiêu hủy'):t.find('Mục đích sử dụng')].split())
    n = len(set(seen.values()))
    return (True if n == 5 else None), f'{n}/5 kỳ ra biểu đồ khác nhau'


@case('QK-13', 'quan_kho', 'Số liệu', 'Mục đích sử dụng: cộng các nhãn bằng tổng thẻ có nhãn')
def _(p):
    goto(p, '/head', 2200)
    t = main_text(p)
    s = ' '.join(t[t.find('Mục đích sử dụng'):t.find('Sản phẩm theo shop')].split())
    whole, parts = num_after(s, 'Mục đích sử dụng'), [int(a) for a in re.findall(r' (\d+) \d+%', s)]
    ok = whole == sum(parts)
    return (True if ok else None), f'Tổng {whole}; cộng các nhãn đang hiện = {sum(parts)}' + ('' if ok else ' (phần còn lại có thể nằm sau dấu "…")')


@case('QK-14', 'quan_kho', 'Đúng', 'Sản phẩm theo shop › Xem tất cả: mở trang Shop, số shop khớp')
def _(p):
    goto(p, '/head', 2200)
    a = p.locator('main a').filter(has_text=re.compile(r'Xem tất cả \d+ shop')).first
    n = int(re.search(r'\d+', a.inner_text()).group())
    a.click()
    p.wait_for_timeout(2500)
    m = re.search(r'Chọn tất cả (\d+)', main_text(p))
    got = int(m.group(1)) if m else len(rows(p))
    return (True if '/shops' in p.url and got == n else None), f'Tổng quan ghi {n} shop; trang Shop có {got}'


@case('QK-16', 'quan_kho', 'Đúng', 'Sắp hết hạn: số ngày còn lại tính đúng từ hôm nay')
def _(p):
    attention(p, '/head', 'Sắp hết hạn')
    chk, bad = 0, []
    for x in rows(p):
        m = re.search(r'(\d+) thg (\d+), (\d{4}) Còn (\d+) ngày', x)
        if m:
            d, mo, y, left = map(int, m.groups())
            chk += 1
            if (dt.date(y, mo, d) - dt.date.today()).days != left:
                bad.append(x[-60:])
    return (None if not chk else not bad), f'{chk} món, số ngày ' + ('đúng hết' if not bad else 'sai: ' + '; '.join(bad))


@case('QK-17', 'quan_kho', 'Biên', 'Sắp hết hạn: đổi "Hết hạn trong … ngày" thì danh sách lọc theo')
def _(p):
    attention(p, '/head', 'Sắp hết hạn')
    return filter_days(p, 'Hết hạn trong', ('1', '30', '365'), 1)


@case('QK-20', 'quan_kho', 'Đúng', 'Cần chú ý › Đang ở studio khớp trang Xuất studio')
def _(p):
    a = set(EPC.findall(attention(p, '/head', 'Đang ở studio')))
    goto(p, '/head/studio-checkouts')
    pick_tab(p, 'Đang ở studio')
    b = set(EPC.findall(main_text(p)))
    only = sorted(a - b)
    return (True if a == b else None), f'Cần chú ý {len(a)} món; Xuất studio {len(b)} món' \
        + (f'. Chỉ có ở Cần chú ý: …{", …".join(x[-6:] for x in only)} (có thể là dữ liệu mẫu không có phiếu xuất)' if only else '')


@case('QK-21', 'quan_kho', 'Đúng', 'Cần chú ý › Vận chuyển có cả phiếu Đang chuẩn bị')
def _(p):
    shown = len(set(re.findall(r'PX-\d+', attention(p, '/head', 'Vận chuyển'))))
    goto(p, '/head/shipments')
    pick_tab(p, 'Đang chuẩn bị')
    n = sum('PX-' in x for x in rows(p))
    return (True if shown >= n else None), f'Trang Vận chuyển có {n} phiếu Đang chuẩn bị; Cần chú ý hiện {shown} phiếu (chỉ liệt kê phiếu đang giao, đã giao). Cần chốt có hiện phiếu đang chuẩn bị không'


@case('QK-22', 'quan_kho', 'Biên', 'Phiếu vận chuyển để Đang chuẩn bị quá lâu thì có cảnh báo')
def _(p):
    goto(p, '/head/shipments')
    pick_tab(p, 'Đang chuẩn bị')
    r = [x for x in rows(p) if 'PX-0002' in x or 'PX-0003' in x]
    if not r:
        return True, 'PX-0002, PX-0003 không còn treo'
    warn = any(re.search(r'quá lâu|quá hạn|\d+ ngày', x) for x in r)
    return (True if warn else None), f'{len(r)} phiếu từ 01/12 vẫn Đang chuẩn bị, ' + ('có cảnh báo' if warn else 'không có nhắc nhở nào. Đề xuất: nhắc khi để quá 3 ngày')


@case('QK-23', 'quan_kho', 'Đúng', 'Cần chú ý › Đang mượn / thất lạc: số món khớp Tổng quan')
def _(p):
    b = total(attention(p, '/head', 'Đang mượn / thất lạc'))
    d = main_text(p)
    a = (num_after(d, 'Thẻ đang mượn', num_after(d, 'Đang mượn')) or 0) + int((re.search(r'(\d+) (?:thẻ|món) thất lạc', d) or [0, 0])[1])
    return (None if b is None else a == b), f'Tổng quan: đang mượn + thất lạc = {a}; danh sách = {b}'


@case('QK-26', 'quan_kho', 'Biên', 'Yêu cầu mượn đã qua hạn trả thì không còn chờ duyệt')
def _(p):
    goto(p, '/head/loans')
    pick_tab(p, 'Chờ duyệt')
    old = []
    for x in rows(p):
        d = re.findall(r'\d{2}:\d{2} (\d{2}) thg (\d{1,2})', x)
        if len(d) >= 2 and dt.date(dt.date.today().year, int(d[1][1]), int(d[1][0])) < dt.date.today():
            old.append(x[:60])
    return (None if old else True), f'{len(old)} phiếu đã qua hạn trả vẫn chờ duyệt, vẫn có nút Duyệt: {old[0]}. Đề xuất: không cho duyệt khi hạn trả đã qua' if old else 'Không có phiếu nào như vậy'


@case('QK-31', 'quan_kho', 'Số liệu', 'Khoản mượn: lọc theo Loại ra đúng loại')
def _(p):
    goto(p, '/head/loans')
    sel, bad, n = p.get_by_label('Loại', exact=True), 0, {}
    for k in ('Host', 'KOC', 'KOL', 'Social', 'Studio'):
        sel.select_option(label=k)
        p.wait_for_timeout(1600)
        r = [x for x in p.locator('tbody tr').all_inner_texts() if re.search(r'\d thg \d', x)]
        n[k] = len(r)
        bad += sum(not re.search(rf'(^|\n)\s*{k}\b', x) for x in r)
    return (None if bad else True), '; '.join(f'{k} {v}' for k, v in n.items()) + (f'; {bad} dòng sai loại' if bad else '; không dòng nào sai loại')


@case('QK-35', 'quan_kho', 'Số liệu', 'Vận chuyển: cộng các tab trạng thái bằng "Tất cả"')
def _(p):
    goto(p, '/head/shipments')
    t = main_text(p)
    w = lines(t[t.rfind('Tất cả\n'):])
    names = ['Tất cả', 'Đang chuẩn bị', 'Đã gửi', 'Đang giao', 'Đã giao', 'Thất bại', 'Hoàn về', 'Đã huỷ', 'Thất lạc']
    n = {x: int(w[w.index(x) + 1]) if x in w[:-1] and w[w.index(x) + 1].isdigit() else 0 for x in names}
    s = sum(v for k, v in n.items() if k != 'Tất cả')
    return n['Tất cả'] == s, f'Tất cả {n["Tất cả"]}; cộng các tab = {s} (' + ', '.join(f'{k} {v}' for k, v in n.items() if v and k != 'Tất cả') + ')'


@case('QK-36', 'quan_kho', 'Đúng', 'Vận chuyển: bộ lọc Lý do lọc đúng')
def _(p):
    goto(p, '/head/shipments')
    sel, n, bad = p.locator('main select').filter(has=p.locator('option', has_text='Mọi lý do')).first, {}, 0
    opts = [o.strip() for o in sel.locator('option').all_inner_texts() if 'Mọi lý do' not in o]
    for o in opts:
        sel.select_option(label=o)
        p.wait_for_timeout(1500)
        r = [x for x in rows(p) if 'PX-' in x]
        n[o] = len(r)
        bad += sum(o not in x for x in r)
    return (None if bad or len(opts) < 5 else True), '; '.join(f'{k}: {v}' for k, v in n.items()) + (f'; {bad} dòng sai lý do' if bad else '')


@case('QK-39', 'quan_kho', 'Số liệu', 'Tồn kho: cộng 3 kho bằng Tất cả kho')
def _(p):
    goto(p, '/head/stock', 2200)
    sel, res = p.locator('main select').filter(has=p.locator('option', has_text='Tất cả kho')).first, {}
    for k in ('Tất cả kho', 'Kho Lucky', 'Kho Min', 'Kho Mit'):
        sel.select_option(label=k)
        p.wait_for_timeout(2200)
        t = main_text(p)
        res[k] = [num_after(t, 'Đang trong kho'), num_after(t, 'Đã xuất, chưa về'), num_after(t, 'Thất lạc')]
    v = list(res.values())
    if any(None in x for x in v):
        return None, f'Không đọc được số: {res}'
    s = [sum(x[i] for x in v[1:]) for i in range(3)]
    same = s == v[0]
    return (True if same else None), f'Trong kho {v[0][0]} (cộng 3 kho {s[0]}); đã xuất chưa về {v[0][1]} (cộng {s[1]}); thất lạc {v[0][2]} (cộng {s[2]})' \
        + ('' if same else '. Phần lệch là món không thuộc kho nào, cần đối chiếu')


@case('QK-41', 'quan_kho', 'Đúng', 'Nhật ký ra / vào kho: mỗi bộ lọc ra đúng nghiệp vụ')
def _(p):
    goto(p, '/head/stock', 2200)
    sel, bad, n = p.locator('main select').filter(has=p.locator('option', has_text='Mọi nghiệp vụ')).first, [], {}
    for k in ('Nhập mới', 'Nhập lại kho', 'Đi live studio', 'Cho mượn', 'Gửi vận chuyển', 'Tiêu hủy', 'Thất lạc'):
        sel.select_option(label=k)
        p.wait_for_timeout(1800)
        r = [x for x in rows(p) if re.match(r'\d{2}:\d{2} \d+ thg', x)]
        n[k] = len(r)
        bad += [f'{k}: {x[:80]}' for x in r if k.lower() not in x.lower()]
    return (None if bad or not any(n.values()) else True), '; '.join(f'{k} {v}' for k, v in n.items()) + (f'. Sai: {bad[0]}' if bad else ' dòng ở trang đầu')


@case('QK-43', 'quan_kho', 'Chặn', 'Xem tổng nhập / xuất / tồn theo Tháng và Quý, có Xuất Excel (FR-45)')
def _(p):
    from checks import reconcile
    goto(p, '/head/stock', 2200)
    res = []
    for k in ('Tháng', 'Quý'):
        pick_tab(p, k, last=False)
        res.append((k, *reconcile(main_text(p))))
    xl = p.get_by_role('button', name='Xuất Excel').count() > 0
    neg = any(n.startswith('-') for _, _, n in res)
    return (True if all(r[1] for r in res) and xl and not neg else None), '; '.join(f'{k}: {n}' for k, _, n in res) + ('. Phép cộng đúng nhưng Tồn đầu kỳ bị âm, vô lý' if neg else '') + ('; có nút Xuất Excel' if xl else '; không có Xuất Excel')


@case('QK-44', 'quan_kho', 'Đúng', 'Chuông thông báo có yêu cầu mượn mới và nhắc cận date')
def _(p):
    _d, n = notif(p, '/head')
    a, b = sum('Yêu cầu mượn' in x for x in n), sum('cận date' in x for x in n)
    return (True if a and b else None), f'{len(n)} thông báo đang hiện: {a} về yêu cầu mượn, {b} về cận date'


@case('QK-45', 'quan_kho', 'Đúng', 'Bấm một thông báo thì mở đúng trang')
def _(p):
    d, _n = notif(p, '/head')
    x = d.get_by_text(TAG)
    if not x.count():
        return None, 'Không có thông báo TEST-AUTO để bấm thử'
    x.first.click()
    p.wait_for_timeout(2500)
    ok = '/loans' in p.url and TAG in main_text(p)
    return (True if ok else None), 'Bấm thông báo mượn TEST-AUTO, mở ra ' + p.url.split('.xyz')[-1][:60]


# ================================================================ PIC CHÍNH / PIC PHỤ
STAFF_MENU = ['Tổng quan', 'Tồn kho', 'Tra cứu', 'Sản phẩm', 'Đơn vị', 'Xuất studio', 'Khoản mượn', 'Vận chuyển', 'Người mượn', 'Shop', 'Thương hiệu']


@case('PC-01', 'lucky', 'Đúng', 'PIC chính thấy đủ menu, có mục Nhân viên')
def _(p):
    return need_menu(p, '/staff', STAFF_MENU + ['Nhân viên'])


@case('PP-01', 'pic_phu', 'Đúng', 'PIC phụ thấy đủ menu, không có mục Nhân viên')
def _(p):
    return need_menu(p, '/staff', STAFF_MENU, ban=['Nhân viên'])


@case('PC-03', 'lucky', 'Quyền', 'PIC chính mở link Tạo sản phẩm')
def _(p):
    back = goto(p, '/staff/samples/new') != '/staff/samples/new'
    return None, 'Bị đưa về Tổng quan. Cần chốt: hàng về mà sản phẩm chưa có trong hệ thống thì PIC nhờ ai tạo' if back else 'Mở được form. Cần chốt PIC chính có được tạo sản phẩm không'


def other_store(p):
    goto(p, MIT_SAMPLE, 2000)
    b = [x.strip() for x in p.locator('main button:visible, main a:visible').all_inner_texts()]
    bad = [x for x in b if re.match(r'(Sửa|Xoá|Xóa|Xuất|Gắn thẻ|Tiêu hủy|Báo thất lạc)', x)]
    goto(p, '/staff/search')
    i = p.locator('main input').first
    i.fill(MIT_EPC)
    i.press('Enter')
    p.wait_for_timeout(2500)
    found = 'Kho Mit' in main_text(p)
    pick = p.locator('tbody [role=checkbox]:not([disabled]), tbody input[type=checkbox]:not([disabled])').count()
    note = ['Tra EPC thấy món ở Kho Mit' if found else 'Tra EPC không thấy món',
            f'trang sản phẩm có nút {bad}' if bad else 'trang sản phẩm không có nút sửa, xuất',
            'CHỌN được món của kho khác để thao tác' if pick else 'không chọn được món để thao tác']
    return (True if found and not bad and not pick else None), '; '.join(note)


@case('PC-07', 'lucky', 'Quyền', 'Món của Kho Mit: PIC chính xem được nhưng không sửa, xuất, tiêu hủy được (gồm PC-08)')
def _(p):
    return other_store(p)


@case('PP-08', 'pic_phu', 'Quyền', 'Món của Kho Mit: PIC phụ xem được nhưng không sửa, xuất, tiêu hủy được')
def _(p):
    return other_store(p)


@case('PC-10', 'lucky', 'Chặn', 'Nhập hàng bỏ trống ô bắt buộc: không lưu, báo đúng ô thiếu')
def _(p):
    goto(p, '/staff/waiting/untagged')
    p.get_by_role('button', name='Thêm đơn vị').last.click()
    p.wait_for_timeout(1500)
    if '/waiting/untagged' not in p.url:
        return False, 'Form vẫn lưu khi để trống'
    t = main_text(p)
    msg = [k for k, v in (('Sản phẩm', 'Chọn một sản phẩm'), ('Hạn sử dụng', 'Bắt buộc\n')) if v in t]
    area = bool(re.search(r'Kho Lucky\s+(Bắt buộc\n|Chọn)', t))
    return (True if len(msg) == 2 and area else None), 'Không lưu; báo thiếu: ' + (', '.join(msg + ['Khu vực'] * area) or 'không có') \
        + ('' if area else '. Ô Khu vực cũng bắt buộc nhưng không thấy báo thiếu dưới ô')


@case('PP-15', 'pic_phu', 'Chặn', 'PIC phụ nhập hàng bỏ trống ô bắt buộc: không lưu')
def _(p):
    goto(p, '/staff/waiting/untagged')
    p.get_by_role('button', name='Thêm đơn vị').last.click()
    p.wait_for_timeout(1500)
    ok = '/waiting/untagged' in p.url and 'Chọn một sản phẩm' in main_text(p)
    return ok, 'Không lưu, báo chọn sản phẩm. Phần quét thẻ đã gắn cần máy quét nên chưa thử' if ok else 'Form không báo thiếu'


@case('PC-19', 'lucky', 'Chặn', 'Nhập hàng không thẻ: số lượng 0 hoặc âm bị chặn')
def _(p):
    res, ok = [], True
    for q in ('0', '-1'):
        goto(p, '/staff/waiting/untagged')      # các ô bắt buộc để trống nên chắc chắn không tạo món nào
        b = p.get_by_label('Số lượng')
        b.fill(q)
        b.press('Tab')
        p.wait_for_timeout(500)
        v, valid = b.input_value(), b.evaluate('e => e.checkValidity()')
        ok &= v != q or not valid
        res.append(f'gõ {q}: ' + (f'ô tự đổi thành {v or "trống"}' if v != q else 'ô báo sai' if not valid else 'ô nhận, không báo gì'))
    return (True if ok else None), '; '.join(res)


@case('PC-14', 'lucky', 'Biên', 'Ngày mở bao bì + hạn sau mở 6 tháng: "Hạn sau mở" tự tính đúng')
def _(p):
    goto(p, '/staff/waiting/untagged')
    p.get_by_label('Ngày mở bao bì').fill('01/12/2026')
    p.keyboard.press('Escape')
    p.get_by_placeholder('Nếu có').fill('6')
    p.keyboard.press('Tab')
    p.wait_for_timeout(1000)
    t = main_text(p)
    s = ' '.join(t[t.find('Hạn sau mở'):].split())[:70]
    return (True if re.search(r'0?1/0?6/2027|0?1 thg 6, 2027', s) else None), f'Mở 01/12/2026 + 6 tháng, form ghi: "{s}"'


def scan_studio(p, epc, studio=False):
    goto(p, '/staff/studio-checkouts/new')
    i = p.locator('main input').first
    i.fill(epc)
    i.press('Enter')
    p.wait_for_timeout(1500)
    if studio:
        p.get_by_text('Chọn vị trí studio', exact=True).first.click(force=True)
        p.wait_for_timeout(500)
        p.locator('[role=option], [role=menuitem], [role=menuitemradio], [cmdk-item]').filter(has_text='Stu 3').first.click()
        p.wait_for_timeout(600)
    return main_text(p), p.get_by_role('button', name=re.compile('^Mang ra')).last


def test_unit(p, status):
    """EPC của một món TEST-AUTO đang ở trạng thái `status`."""
    goto(p, '/staff/mine/units')
    for x in p.locator('tbody tr').all_inner_texts():
        if TAG in x and status in x:
            return EPC.search(x).group()
    return None


def blocked_out(p):
    code = test_unit(p, 'Đã rời kho')
    if not code:
        return None, 'Không có món TEST-AUTO đã rời kho để thử'
    t, b = scan_studio(p, code, studio=True)
    warn = 'form ghi "Đã rời kho"' if 'Đã rời kho' in t else 'form không ghi trạng thái'
    if b.is_disabled():
        return True, f'Quét …{code[-6:]}: {warn}, nút Mang ra bị khoá'
    b.click()
    p.wait_for_timeout(2500)
    stay = '/studio-checkouts/new' in p.url
    msg = toast(p) or next((x for x in lines(main_text(p)) if re.search(r'không (thể|nằm|còn|đi được)|lỗi', x, re.I)), '')
    return stay, f'Quét …{code[-6:]}: {warn}; bấm Mang ra: ' + (f'không cho{", báo: " + msg[:110] if msg else ", nhưng không báo lý do"}' if stay else 'VẪN mang ra được')


@case('PC-24', 'lucky', 'Chặn', 'PIC chính mang ra studio một món đã rời kho: bị chặn')
def _(p):
    return blocked_out(p)


@case('PP-22', 'pic_phu', 'Chặn', 'PIC phụ mang ra studio một món đã rời kho: bị chặn')
def _(p):
    return blocked_out(p)


@case('RK-08', 'lucky', 'Số liệu', 'Món đã rời kho vẫn xem lại được Lịch sử thẻ (FR-39: chỉ thêm, không xoá)')
def _(p):
    goto(p, '/staff/mine/units')
    r = p.locator('tbody tr').filter(has_text=TAG).filter(has_text='Đã rời kho')
    if not r.count():
        return None, 'Không có món TEST-AUTO đã rời kho để xem'
    code = EPC.search(r.first.inner_text()).group()
    goto(p, '/staff/search')
    i = p.locator('main input').last
    i.fill(code)
    i.press('Enter')
    p.wait_for_timeout(2500)
    p.get_by_text('Xem đơn vị', exact=True).first.click()
    p.wait_for_timeout(5000)
    t = main_text(p)
    m = re.search(r'Trang \d+/\d+ · tổng (\d+)', t[t.find('LỊCH SỬ THẺ'):]) if 'LỊCH SỬ THẺ' in t else None
    if not m:
        return None, 'Không đọc được mục Lịch sử thẻ'
    return int(m.group(1)) > 0, f'Món {code}: Lịch sử thẻ có {m.group(1)} dòng'


@case('PC-25', 'lucky', 'Chặn', 'Mang ra studio: quét mã không tồn tại và món của kho khác thì báo')
def _(p):
    unk = 'không xác định' in scan_studio(p, NO_EPC)[0]
    t, b = scan_studio(p, MIT_EPC, studio=True)   # chỉ nhìn nút, KHÔNG bấm: đây là món thật của Kho Mit
    s = t[t.find('sẽ mang ra'):]
    warn = bool(re.search(r'kho khác|không thuộc|Kho Mit', s)) or b.is_disabled()
    return (False if not unk else True if warn else None), ('Mã lạ: báo "Thẻ không xác định"' if unk else 'Mã lạ: không báo') \
        + ('; món Kho Mit: có báo hoặc khoá nút' if warn else '; món Kho Mit: form nhận, không báo là của kho khác, nút Mang ra vẫn sáng. Chưa bấm vì là món thật, cần dev xác nhận máy chủ có chặn không')


@case('PC-45', 'lucky', 'Chặn', 'Phiếu vận chuyển: quét món không còn trên kệ và mã lạ thì báo ngay')
def _(p):
    code, out = test_unit(p, 'Đã rời kho'), []
    for e, want in ((code or '', 'không ở trên kệ'), (NO_EPC, 'Không tìm thấy thẻ')):
        goto(p, '/staff/shipments/new')
        i = p.locator('main input').first
        i.fill(e)
        i.press('Enter')
        p.wait_for_timeout(1800)
        out.append(want in main_text(p))
    return (None if not code else all(out)), f'Món đã rời kho: {"báo “Đơn vị không ở trên kệ”" if out[0] else "không báo"}; mã lạ: {"báo “Không tìm thấy thẻ này”" if out[1] else "không báo"}'


@case('PC-33', 'lucky', 'Chặn', 'Yêu cầu mượn thiếu người mượn, thiếu món: nút gửi khoá, báo thiếu gì')
def _(p):
    goto(p, '/staff/loans/new')
    off = p.get_by_role('button', name=re.compile('^Gửi yêu cầu')).is_disabled()
    m = re.search(r'Còn thiếu: .*', main_text(p))
    return off and bool(m), (m.group() if m else 'Không báo thiếu gì') + ('; nút Gửi khoá' if off else '; nút Gửi vẫn bấm được')


@case('PC-34', 'lucky', 'Biên', 'Yêu cầu mượn có hạn trả ở quá khứ: form báo')
def _(p):
    goto(p, '/staff/loans/new')
    b = p.get_by_label('Hạn trả')
    b.fill('01/12/2026')
    b.press('Tab')
    p.wait_for_timeout(1000)
    v, s = b.input_value(), [x for x in lines(main_text(p)) if re.search(r'quá khứ|đã qua|sau hôm nay|không hợp lệ', x)]
    inv = b.get_attribute('aria-invalid') == 'true'
    return (True if s or inv or v != '01/12/2026' else None), s[0] if s else 'Ô báo sai' if inv else f'Ô tự đổi thành {v or "trống"}' if v != '01/12/2026' \
        else 'Gõ 01/12/2026: ô nhận, không báo gì. Chưa gửi nên chưa biết lúc gửi có chặn không'


@case('PC-40', 'lucky', 'Đúng', 'PIC chính thêm, sửa được người mượn')
def _(p):
    goto(p, '/staff/borrowers')
    has = p.get_by_text('Thêm người mượn', exact=True).count()
    return None, 'Có nút Thêm người mượn, cần thử tay phần trùng số điện thoại' if has else 'PIC chính không có nút Thêm người mượn (Admin có). Cần chốt PIC có được thêm người mượn không'


def px3(p):
    goto(p, '/staff/mine/shipments')
    pick_tab(p, 'Đang chuẩn bị')
    r = p.locator('tr').filter(has_text='PX-0003')
    if not r.count():
        return None, 'Không thấy PX-0003 ở tab Đang chuẩn bị (đã xử lý xong hoặc không được xem)'
    ok = 'Giao cho vận chuyển' in r.first.inner_text()
    return (True if ok else None), 'Thấy PX-0003 (PIC phụ tạo 01/12), ' + ('có nút Giao cho vận chuyển để làm tiếp' if ok else 'không thấy nút làm tiếp ngay trên dòng')


@case('PC-48', 'lucky', 'Biên', 'PIC chính thấy và làm tiếp được phiếu PIC phụ để dở')
def _(p):
    return px3(p)


@case('PP-21', 'pic_phu', 'Biên', 'PIC phụ làm tiếp được phiếu mình để dở từ 01/12')
def _(p):
    return px3(p)


def own_alerts(p):
    leak, n = [], 0
    for tab in ('Sắp hết hạn', 'Lưu kho lâu', 'Đang ở studio', 'Đang mượn / thất lạc'):
        attention(p, '/staff', tab)
        r = [x for x in rows(p) if EPC.search(x)]
        n += len(r)
        leak += [x[:80] for x in r if re.search(r'Kho (Min|Mit)\b', x)]
    return not leak, f'{n} dòng ở 4 tab, ' + ('không có món Kho Min, Kho Mit' if not leak else 'có món kho khác: ' + leak[0])


@case('PC-59', 'lucky', 'Đúng', 'Cần chú ý của PIC chính không có món kho khác')
def _(p):
    return own_alerts(p)


@case('AD-18', 'pic_phu', 'Số liệu', 'Cần chú ý của PIC phụ không có món kho khác')
def _(p):
    return own_alerts(p)


def own_notif(p):
    _d, n = notif(p, '/staff')
    bad = [x for x in n if re.search(r'Lotion|Snowy|Clio|Skechers', x, re.I)]
    return (None if bad else True), f'{len(n)} thông báo đang hiện, ' + ('có của kho khác: ' + bad[0] if bad else 'không có sản phẩm kho khác')


@case('PC-60', 'lucky', 'Đúng', 'Thông báo của PIC chính chỉ về hàng Kho Lucky')
def _(p):
    return own_notif(p)


@case('PP-23', 'pic_phu', 'Đúng', 'Thông báo của PIC phụ chỉ về hàng mình phụ trách')
def _(p):
    return own_notif(p)


@case('PC-61', 'lucky', 'Đúng', 'Nhân viên của tôi: thấy PIC phụ, có nút Thêm và Gỡ')
def _(p):
    goto(p, '/staff/mine/staff')
    t = main_text(p)
    ok = all(x in t for x in (PIC_PHU, 'Thêm', 'Gỡ'))
    return (True if ok else None), 'Thấy PIC phụ, có nút Thêm và Gỡ (chỉ xem, không bấm)' if ok else ' '.join(t.split())[:150]


@case('PP-24', 'pic_phu', 'Số liệu', 'Tổng quan của PIC phụ giống PIC chính')
def _(p):
    b = dash(p, '/staff')
    from common import AUTH
    ctx = p.context.browser.new_context(storage_state=str(AUTH / 'lucky.json'), viewport={'width': 1440, 'height': 1100})
    try:
        a = dash(ctx.new_page(), '/staff')
    finally:
        ctx.close()
    return (True if a == b and None not in a.values() else None), '; '.join(f'{k}: Lucky {a[k]}, PIC phụ {b[k]}' for k in a)


@case('PP-25', 'pic_phu', 'Đúng', 'Tra cứu 2 mã một lần: mã đúng ra món, mã lạ báo không xác định')
def _(p):
    goto(p, '/staff/search')
    for e in (MIT_EPC, NO_EPC):
        i = p.locator('main input').last
        i.fill(e)
        i.press('Enter')
        p.wait_for_timeout(1500)
    t = main_text(p)
    m = re.search(r'Tìm thấy (\d+)/(\d+)', t)
    unk = bool(re.search(r'không xác định|không tìm thấy|Không đơn vị nào mang thẻ này', t, re.I))
    return (True if m and m.groups() == ('1', '2') and unk else None), (m.group() if m else 'Không thấy dòng "Tìm thấy"') + ('; mã lạ báo không xác định' if unk else '; mã lạ không có báo')


@case('PP-13', 'pic_phu', 'Biên', 'Màn hình điện thoại (rộng 390): form không phải cuộn ngang, thấy nút Lưu')
def _(p):
    size, bad = p.viewport_size, []
    try:
        p.set_viewport_size({'width': 390, 'height': 844})
        for path, btn in (('/staff/waiting/untagged', 'Thêm đơn vị'), ('/staff/studio-checkouts/new', 'Mang ra'), ('/staff/loans/new', 'Gửi yêu cầu')):
            goto(p, path)
            w = p.evaluate('document.documentElement.scrollWidth')
            box = p.get_by_role('button', name=re.compile(btn)).last.bounding_box()
            if w > 392 or not box or box['x'] < 0 or box['x'] + box['width'] > 392:
                bad.append(f'{path} rộng {w}')
    finally:
        p.set_viewport_size(size)
    return (True if not bad else None), '3 form (nhập hàng, ra studio, mượn) vừa màn hình' if not bad else 'Tràn ngang: ' + '; '.join(bad)
