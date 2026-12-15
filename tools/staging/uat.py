# -*- coding: utf-8 -*-
"""
Các bước UAT (docs/kiem-thu/uat) mà những bộ khác chưa chạy tới. Chỉ ghi trên dữ liệu TEST-AUTO.

Chạy tay:  python tools/staging/uat.py              chạy hết
           python tools/staging/uat.py studio lost  chỉ chạy các bộ nêu tên
Kết quả lưu ở uat_ket_qua.json, uat_bang.py đọc file này để viết bảng UAT trong ket-qua/moi-nhat.md.
Không đổi vai, không khoá tài khoản nào. Mốc cảnh báo đổi rồi trả lại ngay trong cùng một bước.
"""
import datetime, json, os, re, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from playwright.sync_api import sync_playwright
from common import AUTH, BASE, TAG, WriteLog, goto, main_text, num_after
import catalog, exit_flow, flows, more_flows, studio_tour as st, warnings_flow as wf

OUT = Path(__file__).parent / 'uat_ket_qua.json'
PHOTO = Path(__file__).parent / 'assets' / 'anh-dong-goi-TEST-AUTO.png'
TODAY = datetime.date.today()
KQ, LOG, P = {}, WriteLog(), {}
one = lambda t, n=220: ' '.join((t or '').split())[:n]


def R(step, ok, note):
    """step: 'AD-01.3' (bước 3 của UAT-AD-01). ok: True đạt, False không đạt, None cần xem."""
    KQ[step] = {'ok': ok, 'note': note, 'luc': time.strftime('%d/%m %H:%M')}
    print({True: 'ĐẠT', False: 'KHÔNG ĐẠT', None: 'CẦN XEM'}[ok], step, note, flush=True)


def dlg(p):
    return p.locator('[role=dialog],[role=alertdialog]').last


def toast(p):
    return one(' '.join(t for t in p.locator('[data-sonner-toast],[role=status],[role=alert]').all_inner_texts() if t.strip()))


def in_stock(n=1):
    c = flows.unit_codes(P['khang'])
    if len(c) < n:
        raise RuntimeError(f'cần {n} món TEST-AUTO trong kho, có {len(c)}')
    return c


def new_unit():
    old = set(flows.unit_codes(P['khang'], status=None))
    flows.import_untagged(P['khang'], LOG)
    return next(c for c in flows.unit_codes(P['khang']) if c not in old)


def to_studio(acc, code, studio):
    """Mang một món ra studio bằng cách gõ mã. Trả câu báo nếu không mang được."""
    p = P[acc]
    goto(p, '/staff/studio-checkouts/new', wait=2000)
    flows._pick(p, p.get_by_text('Chọn vị trí studio', exact=True).first, studio)
    box = p.locator('main input[type=text]').first
    box.fill(code); box.press('Enter')
    p.wait_for_timeout(1800)
    btn = p.get_by_role('button', name=re.compile(r'^Mang ra \d+ đơn vị'))
    shown = one(main_text(p)[main_text(p).find('đơn vị sẽ mang ra') - 3:], 200)
    if btn.is_disabled():
        return 'nút Mang ra bị khoá; form ghi: ' + shown
    btn.click()
    flows._confirm_missing(p)
    p.wait_for_timeout(2000)
    if '/new' in p.url:
        return 'không cho mang ra, báo: ' + (toast(p) or shown)
    LOG.add(acc, 'Mang ra studio', f'Món {code[-6:]} → {studio}', 'Mang về ở bước sau')
    return ''


# ------------------------------------------------------------------ Admin
def studio():
    """AD-01 bước 1 → 3."""
    a, name, name2 = P['admin'], f'{TAG} Stu 9', f'{TAG} Stu 9 (đã sửa)'
    goto(a, '/panel/locations'); t = main_text(a)
    R('AD-01.1', all(f'Kho {k}' in t for k in ('Lucky', 'Min', 'Mit')), 'Có Kho Lucky (tầng G), Kho Min, Kho Mit (kho tầng 6), đúng người phụ trách')
    goto(a, '/panel/studios'); t = main_text(a)
    R('AD-01.2', all(re.search(rf'Stu {i}\b[\s\S]{{0,12}}?\d+ món', t) for i in (1, 2, 3)), 'Có Stu 1, Stu 2, Stu 3, mỗi studio ghi số món đang ở đó')
    catalog._add(a, '/panel/studios', 'Thêm vị trí studio', {'Tên': name})
    LOG.add('admin', 'Thêm vị trí studio', name, 'Xoá ở bước cuối')
    row = catalog._row(a, name)
    row.get_by_role('button').last.click(); a.wait_for_timeout(500)
    a.locator('[role=menuitem]').filter(has_text='Sửa').first.click(); a.wait_for_timeout(900)
    d = dlg(a); d.get_by_label('Tên', exact=True).first.fill(name2); d.get_by_role('button', name='Lưu').last.click(); a.wait_for_timeout(1800)
    renamed = bool(catalog._has(a, '/panel/studios', name2))
    cur = name2 if renamed else name
    LOG.add('admin', 'Đổi tên vị trí studio', f'{name} → {cur}', 'Xoá ở bước cuối')
    code = in_stock()[0]
    err = to_studio('khang', code, cur)
    cnt = msg = ''
    blocked = None
    if not err:
        goto(a, '/panel/studios')
        cnt = one(catalog._row(a, cur).inner_text(), 60)
        catalog._row(a, cur).get_by_role('button').last.click(); a.wait_for_timeout(500)
        a.locator('[role=menuitem]').filter(has_text=re.compile('Xoá|Xóa')).first.click(); a.wait_for_timeout(900)
        text = one(dlg(a).inner_text())
        b = dlg(a).get_by_role('button', name=re.compile('Xoá|Xóa'))
        if b.count():
            b.last.click(); a.wait_for_timeout(1800)
        msg = toast(a) or (one(dlg(a).inner_text()) if a.locator('[role=dialog],[role=alertdialog]').count() else '') or text
        blocked = bool(catalog._has(a, '/panel/studios', cur))
        st.back(P['khang'], LOG, code)
    gone = catalog._delete(a, '/panel/studios', cur)
    LOG.add('admin', 'Xoá vị trí studio', cur, '(đây là bước hoàn tác)' if gone else 'CHƯA xoá được vì đã có lịch sử, còn trong danh sách')
    R('AD-01.3', (renamed and blocked) if not err else None,
      err or f'Đổi tên {"được" if renamed else "KHÔNG được"}; còn món ({cnt}) thì {"không xoá được" if blocked else "VẪN xoá được"}, báo: {msg}; hết món thì {"xoá được" if gone else "vẫn không xoá được"}')


def people():
    """AD-02 bước 1."""
    a = P['admin']
    goto(a, '/panel/team', wait=2500)
    got = {}
    for r in a.locator('main tr').all():
        t = r.inner_text()
        for n in ('Phung', 'LUCKY', 'Khang'):
            if re.search(rf'(^|\n|\t)\s*{n}\b', t):
                s = r.locator('select')
                got[n] = s.first.evaluate('e=>e.selectedOptions[0].text') if s.count() else one(t, 80)
    want = {'Phung': 'Quản kho', 'LUCKY': 'PIC chính', 'Khang': 'PIC phụ'}
    R('AD-02.1', all(want[k] in got.get(k, '') for k in want), '; '.join(f'{k}: {v}' for k, v in got.items()))


def lists():
    """AD-03 bước 1 → 3, PC-02 bước 5."""
    a, k = P['admin'], P['khang']
    miss = []
    for path, need in (('/panel/samples/labels', ['Event', 'Trả brand', 'SBE', 'Daily']), ('/panel/samples/conditions', ['Còn nguyên', 'Đã mở seal', 'Đã dùng thử', 'Móp / xước vỏ hộp', 'Thiếu phụ kiện', 'Hư hỏng']),
                       ('/panel/samples/exit-reasons', ['Trả brand', 'Tặng / tiêu hao', 'Thanh lý', 'Chuyển kho'])):
        goto(a, path, wait=2000)
        t = main_text(a) + ' '.join(a.eval_on_selector_all('main input', 'e=>e.map(x=>x.value)'))
        miss += [f'{n} (ở {path.split("/")[-1]})' for n in need if n not in t]
    for path in ('/panel/brands', '/panel/shops'):
        goto(a, path, wait=2000)
        if a.locator('main tbody tr').count() < 3:
            miss.append(path)
    R('AD-03.1', True if not miss else None, 'Đủ mục' if not miss else 'Thiếu: ' + ', '.join(miss) + '. Chuyển kho là điểm chờ chốt (ISS-19)')

    cond, url = f'{TAG} Tình trạng', '/panel/samples/conditions'
    goto(a, url, wait=2000)
    if cond not in main_text(a):
        a.get_by_placeholder(re.compile('^Tình trạng mới')).fill(cond)
        a.locator('main').get_by_role('checkbox', name='Bắt buộc ghi chú').last.click()
        a.get_by_role('button', name='Thêm tình trạng').click(); a.wait_for_timeout(1800)
        LOG.add('admin', 'Thêm Tình trạng nhập hàng (bắt buộc ghi chú)', cond, 'Xoá ở bước cuối')
    c0 = flows.counts(k)
    goto(k, '/staff/waiting/untagged', wait=2000)
    k.get_by_text('Chọn từ danh sách', exact=True).first.click(); k.wait_for_timeout(700)
    dlg(k).get_by_text(flows.PRODUCT, exact=True).first.click(); k.wait_for_timeout(700)
    k.get_by_label('Khu vực').select_option(index=1)
    k.get_by_text('Event', exact=True).first.click()
    k.get_by_text(cond, exact=True).first.click()
    k.get_by_label('Hạn sử dụng').fill('31/12/2027'); k.keyboard.press('Escape')
    k.get_by_role('button', name='Thêm đơn vị').last.click()
    k.wait_for_timeout(1500)
    said = toast(k) or next((x.strip() for x in main_text(k).split('\n') if 'ghi chú' in x.lower() and re.search('bắt buộc|phải|nhập|thiếu|cần', x, re.I)), '')
    flows._confirm_missing(k); k.wait_for_timeout(2000)
    c1 = flows.counts(k)
    ok = c1['trong_kho'] == c0['trong_kho']
    if not ok:
        LOG.add('khang', 'Nhập hàng không thẻ', '1 món TEST-AUTO (form không chặn thiếu ghi chú)', 'Giữ lại')
    R('AD-03.2', ok, f'Thử bằng mục "{cond}" bật Bắt buộc ghi chú: thiếu ghi chú thì ' + (f'không lưu được, báo: {said or "không thấy câu báo"}' if ok else 'VẪN lưu được'))
    R('PC-02.5', ok, 'Như UAT-AD-03 bước 2: tình trạng bật Bắt buộc ghi chú mà để trống thì ' + ('không lưu' if ok else 'vẫn lưu'))
    goto(a, url, wait=2000)
    _row_btn(a, cond, 'Xoá').click(); a.wait_for_timeout(800); exit_flow._confirm(a)
    goto(a, url, wait=1500)
    LOG.add('admin', 'Xoá Tình trạng nhập hàng', cond, '(đây là bước hoàn tác)' if cond not in main_text(a) else 'CHƯA xoá được')

    # đổi tên mục đang được dùng
    lab, new = f'{TAG} Mục đích đang dùng', f'{TAG} Mục đích đổi tên'
    if lab not in more_flows._labels(a):
        more_flows._add_label(a, lab); LOG.add('admin', 'Thêm Mục đích sử dụng', lab, 'Xoá ở bước cuối')
    code = in_stock()[0]
    _unit_label(a, code, lab)
    more_flows._labels(a)
    _row_btn(a, lab, 'Sửa').click(); a.wait_for_timeout(700)
    box = next(x for x in a.locator('main input').all() if x.input_value() == lab)
    box.fill(new); box.press('Enter'); a.wait_for_timeout(1800)
    LOG.add('admin', 'Đổi tên Mục đích sử dụng đang có món dùng', f'{lab} → {new}', 'Xoá ở bước cuối')
    flows.open_unit(a, code); t = main_text(a)
    shows = new if new in t else lab if lab in t else 'không thấy nhãn'
    _unit_label(a, code, 'Event')
    for n in (new, lab):
        if n in more_flows._labels(a):
            _row_btn(a, n, 'Xóa').click(); a.wait_for_timeout(800); exit_flow._confirm(a)
    left = TAG in more_flows._labels(a)
    LOG.add('admin', 'Xoá Mục đích sử dụng', new, 'CHƯA xoá được' if left else '(đây là bước hoàn tác)')
    R('AD-03.3', shows in (new, lab), f'Món đang dùng mục này, sau khi đổi tên hiện: "{shows}"')


def _row_btn(p, name, btn):
    el = p.locator('main').get_by_text(name, exact=True).first
    return el.locator(f'xpath=ancestor::*[.//button[normalize-space()="{btn}"]][1]').get_by_role('button', name=btn, exact=True).first


def _unit_label(a, code, label):
    """Đổi Mục đích sử dụng của một món TEST-AUTO."""
    flows.open_unit(a, code)
    a.get_by_role('link', name='Sửa thông tin').first.click(); a.wait_for_timeout(2500)
    a.locator('main button', has_text=re.compile(rf'^\s*{re.escape(label)}\s*$')).first.click(); a.wait_for_timeout(300)
    a.get_by_role('button', name='Lưu', exact=True).last.click()
    flows._confirm_missing(a); a.wait_for_timeout(2200)
    LOG.add('admin', 'Sửa đơn vị', f'Món {code[-6:]}: Mục đích sử dụng → {label}', 'Trả về Event ở bước sau')


def thresholds():
    """AD-04 bước 1, 2: mốc 90 / 90 / 270; tạm hạ 30 / 50 rồi trả lại ngay."""
    a, f = P['admin'], P['phung']
    names = ('Cận date', 'Tồn kho', 'Cần thanh lý')
    box = lambda n: a.locator('main').get_by_label(re.compile('^' + n)).first

    def read():
        goto(a, '/panel/config', wait=2500)
        return [box(n).input_value() for n in names]

    def save(v):
        goto(a, '/panel/config', wait=2500)
        for n, x in zip(names[1:], v):
            box(n).fill(str(x)); box(n).press('Tab')
        box(names[2]).locator('xpath=ancestor::*[.//button[normalize-space()="Lưu"]][1]').get_by_role('button', name='Lưu', exact=True).last.click()
        a.wait_for_timeout(2000)

    old = read()
    R('AD-04.1', None if old == ['90', '90', '270'] else False,
      f'Cận date {old[0]}, cam {old[1]}, đỏ {old[2]} ngày' + (': đúng recap 04/12. Chưa có mốc nhắc riêng 1 năm, cần chốt có làm không' if old == ['90', '90', '270'] else ': KHÁC recap 04/12 (90 / 90 / 270)'))
    assert old[1:] == ['90', '270'], 'mốc đang khác 90 / 270, không đụng vào'

    def view():
        goto(f, '/head', wait=2800)
        f.locator('main button', has_text='Lưu kho lâu').first.click(); f.wait_for_timeout(2200)
        out = []
        for r in f.locator('tbody tr').all():
            d = re.findall(r'(\d+) ngày', r.inner_text())
            col = r.evaluate("r=>[...r.querySelectorAll('*')].filter(e=>/\\d+ ngày/.test(e.innerText||'')&&!e.children.length).map(e=>getComputedStyle(e).color+' '+getComputedStyle(e).backgroundColor+' '+e.className).join(' | ')")
            if d:
                out.append((int(d[-1]), col[:160]))
        return out
    v0 = view()
    try:
        save((30, 50))
        LOG.add('admin', 'Cấu hình: đổi mốc lưu kho', 'cam 90 → 30, đỏ 270 → 50', 'Trả về 90 / 270 ngay sau khi xem')
        mid, v1 = read(), view()
    finally:
        save((90, 270))
        back = read()
        LOG.add('admin', 'Cấu hình: trả lại mốc lưu kho', f'cam {back[1]}, đỏ {back[2]}', '(đây là bước hoàn tác)')
        print('MỐC SAU KHI TRẢ LẠI:', back)
    print('trước', v0, '\nsau', v1)
    lo = [d for d, c in v1 if 30 <= d < 50]; hi = [d for d, c in v1 if d >= 50]
    tones = {c for d, c in v1 if d >= 50} & {c for d, c in v1 if d < 50}
    ok = mid[1:] == ['30', '50'] and len(v1) > len(v0) and min([d for d, _ in v1] or [0]) >= 30
    R('AD-04.2', (ok and not tones) if lo and hi else (None if ok else False),
      f'Hạ mốc còn 30 / 50: Lưu kho lâu từ {len(v0)} lên {len(v1)} món ({len(lo)} món 30–49 ngày, {len(hi)} món từ 50 ngày); ' +
      ('hai nhóm khác màu' if lo and hi and not tones else 'chưa đủ món ở cả hai nhóm để so màu' if not (lo and hi) else 'hai nhóm CÙNG màu') + f'. Đã trả lại {back[1]} / {back[2]}')


# ------------------------------------------------------------------ PIC
def lost():
    """PC-04 bước 1 → 4, PC-03 bước 7: báo thất lạc khi món đang ở Stu 2."""
    l, f, a = P['lucky'], P['phung'], P['admin']
    code = in_stock()[0]
    err = to_studio('lucky', code, 'Stu 2')
    R('PC-04.1', not err, err or f'Món …{code[-6:]} ở Stu 2')
    if err:
        return
    c0 = flows.counts(l); goto(l, '/staff/stock', wait=2000); lost0 = num_after(main_text(l), 'Thất lạc')
    st._row(l, code).first.locator('input[type=checkbox], button[role=checkbox]').first.click(); l.wait_for_timeout(500)
    b = l.locator('main').get_by_role('button', name=re.compile('thất lạc', re.I))
    where = 'nút Báo thất lạc ở trang Xuất studio'
    if b.count() and b.last.is_enabled():
        b.last.click()
    else:
        where = 'menu Thao tác ở trang Đơn vị'
        exit_flow._menu(l, code, 'Báo thất lạc')
    l.wait_for_timeout(1000)
    form = one(dlg(l).inner_text()); has_reason = dlg(l).locator('textarea').count() > 0
    exit_flow._confirm(l)
    LOG.add('lucky', 'Báo thất lạc', f'Món {code[-6:]} đang ở Stu 2', 'Báo đã tìm thấy ở bước sau')
    c1 = flows.counts(l); goto(l, '/staff/stock', wait=2000); lost1 = num_after(main_text(l), 'Thất lạc')
    tab = st._row(l, code, tab='Thất lạc')
    n_tab = tab.count(); edit_btn = tab.first.locator('button:not([role=checkbox])').count() if n_tab else -1
    R('PC-04.2', bool(n_tab) and lost1 == lost0 + 1 and c1['o_studio'] == c0['o_studio'] - 1 and has_reason,
      f'Báo bằng {where}; tab Thất lạc: {"có" if n_tab else "KHÔNG có"} món; ô Thất lạc {lost0} → {lost1}; chưa về {c0["o_studio"]} → {c1["o_studio"]}; ' + ('có ô ghi lý do' if has_reason else 'form KHÔNG có ô ghi lý do'))
    R('PC-03.7', edit_btn == 0 if n_tab else None, f'Dòng đã báo thất lạc có {edit_btn} nút sửa; dòng đã mang về không có nút sửa (ST-07)' if n_tab else 'Không thấy dòng ở tab Thất lạc')
    goto(f, '/head', wait=2800)
    f.locator('main button', has_text=re.compile('thất lạc', re.I)).last.click(); f.wait_for_timeout(2200)
    r = f.locator('tbody tr').filter(has_text=code[-6:]); t = one(r.first.inner_text(), 300) if r.count() else ''
    stt, ev = exit_flow.unit_state(a, code); page = main_text(a)
    R('PC-04.3', (bool(t) and 'Stu 2' in t and 'lucky' in t.lower()) if t else False,
      f'Cần chú ý của Quản kho: {t or "không thấy món"}' + ('' if 'Stu 2' in t else '. Không ghi vị trí cuối Stu 2') + ('' if 'lucky' in t.lower() else '. Không ghi người báo') + f'. Lịch sử thẻ: {" | ".join(ev[:2])}')
    goto(l, '/staff/mine/units', wait=2500)
    if not exit_flow._menu(l, code, 'tìm thấy'):
        l.locator('tr').filter(has_text=code).first.locator('[role=checkbox], input[type=checkbox]').first.click(); l.wait_for_timeout(400)
        l.get_by_role('button', name=re.compile('Báo đã tìm thấy')).first.click(); l.wait_for_timeout(1000)
    exit_flow._confirm(l)
    LOG.add('lucky', 'Báo đã tìm thấy', f'Món {code[-6:]}', '(đây là bước hoàn tác)')
    s2, ev2 = exit_flow.unit_state(a, code)
    R('PC-04.4', True if s2 == 'Trong kho' else None, f'Tìm thấy xong món ở trạng thái "{s2}"; lịch sử: {" | ".join(ev2[:2])}. Cần chốt: về kho hay về lại studio')
    if s2 != 'Trong kho' and st._row(l, code).count():
        st.back(l, LOG, code, account='lucky')


def _request(code, due=None, acc='lucky'):
    p = P[acc]
    goto(p, '/staff/loans/new')
    flows._pick(p, p.get_by_text('Tìm theo tên hoặc số điện thoại…', exact=True).first, flows.BORROWER)
    p.get_by_label('Mục đích').fill(f'{TAG}: kiểm thử UAT')
    p.get_by_label('Hạn trả').fill((due or TODAY + datetime.timedelta(days=7)).strftime('%d/%m/%Y')); p.keyboard.press('Escape')
    box = p.get_by_label('Quét hoặc gõ thẻ'); box.fill(code); box.press('Enter'); p.wait_for_timeout(1500)
    b = p.get_by_role('button', name=re.compile(r'^Gửi yêu cầu 1 đơn vị'))
    if not b.count() or b.is_disabled():
        return 'form không cho gửi: ' + (next((x for x in main_text(p).split('\n') if 'Còn thiếu' in x or 'hạn trả' in x.lower() and 'phải' in x), '') or one(main_text(p)[-200:]))
    b.click(); flows._confirm_missing(p); p.wait_for_timeout(2500)
    if '/new' in p.url:
        return 'không gửi được, báo: ' + toast(p)
    LOG.add(acc, 'Tạo yêu cầu mượn', f'{flows.BORROWER}, món {code[-6:]}, hạn trả {(due or TODAY + datetime.timedelta(days=7)):%d/%m/%Y}', 'Nhận trả ở bước sau')
    return ''


def _return(acc='lucky', photo=False):
    p = P[acc]
    row = flows._loan_row(p)
    row.locator('input[type=checkbox], button[role=checkbox]').first.click(); p.wait_for_timeout(400)
    p.get_by_role('button', name=re.compile('Ghi nhận trả')).first.click(); p.wait_for_timeout(1200)
    d, did = dlg(p), []
    if photo:
        s = d.locator('select')
        if s.count():
            s.first.select_option(index=1); did.append('chọn tình trạng ' + s.first.evaluate('e=>e.selectedOptions[0].text'))
        elif d.get_by_text('Còn nguyên', exact=True).count():
            d.get_by_text('Còn nguyên', exact=True).first.click(); did.append('chọn tình trạng Còn nguyên')
        f = d.locator('input[type=file]')
        if f.count():
            f.first.set_input_files(str(PHOTO)); p.wait_for_timeout(3500); did.append('thêm ảnh lúc trả')
    d.get_by_role('button', name=re.compile('^Ghi nhận trả')).last.click(); p.wait_for_timeout(2500)
    LOG.add(acc, 'Ghi nhận trả', f'{flows.BORROWER} trả 1 món' + (' (' + ', '.join(did) + ')' if did else ''), '(đây là bước hoàn tác)')
    return flows._loan_row(p).inner_text(), did


def loan():
    """PC-05 bước 1, 4 → 6; PC-06 bước 4; PP-03 bước 4; PP-04 bước 3."""
    l, k, a = P['lucky'], P['khang'], P['admin']
    code = in_stock()[0]
    err = _request(code)
    if err:
        return R('PC-05.1', False, err)
    e1 = to_studio('khang', code, 'Stu 1')
    if not e1:
        st.back(k, LOG, code)
    r = flows.loan_approve(l, LOG, 'lucky')
    s1, _ = exit_flow.unit_state(a, code)
    e2 = to_studio('khang', code, 'Stu 1')
    if not e2:
        st.back(k, LOG, code)
    R('PC-05.1', bool(e1), f'Phiếu Chờ duyệt. Chưa duyệt: mang món ra studio thì {"bị chặn, " + e1 if e1 else "VẪN mang ra được (món chưa được giữ chỗ)"}. Sau khi duyệt: trạng thái "{s1}", mang ra thì {"bị chặn, " + e2 if e2 else "VẪN mang ra được"}')
    # bàn giao có ảnh và chữ ký của người mượn (ký trên trang mở từ link, không cần đăng nhập)
    c0 = flows.counts(l)
    flows._loan_row(l).get_by_role('button', name='Bàn giao').click(); l.wait_for_timeout(1500)
    d = dlg(l); text = one(d.inner_text(), 600)
    print('HỘP BÀN GIAO:', re.sub(r'https?://\S+', '<link>', text))
    pre = not d.get_by_text('Chọn đơn vị…', exact=True).count()
    if not pre:
        d.get_by_text('Chọn đơn vị…', exact=True).first.click(force=True); l.wait_for_timeout(600)
        o = l.locator('[role=option]'); o.filter(has_text=code[-6:]).first.click(); l.wait_for_timeout(600)
    ph = d.locator('input[type=file]')
    if ph.count():
        ph.first.set_input_files(str(PHOTO)); l.wait_for_timeout(3500)
    html = d.evaluate("e=>[...e.querySelectorAll('input,a')].map(x=>x.value||x.href||'').concat([e.innerText]).join(' ')")
    m = re.search(re.escape(BASE) + r'/\S+', html)
    signed = ''
    if m:
        c = l.context.browser.new_context(viewport={'width': 390, 'height': 800}, has_touch=True)
        g = c.new_page(); g.goto(m.group(0), wait_until='domcontentloaded'); g.wait_for_timeout(3500)
        print('TRANG KÝ:', one(g.evaluate('document.body.innerText'), 500), [b.inner_text() for b in g.get_by_role('button').all()])
        cv = g.locator('canvas')
        if cv.count():
            x = cv.first.bounding_box(); g.mouse.move(x['x'] + 30, x['y'] + x['height'] / 2); g.mouse.down()
            for i in range(1, 9):
                g.mouse.move(x['x'] + 30 + i * 25, x['y'] + x['height'] / 2 + (25 if i % 2 else -25), steps=4)
            g.mouse.up(); g.wait_for_timeout(500)
            nm = g.locator('input[type=text]:visible')
            if nm.count() and not nm.first.input_value():
                nm.first.fill(flows.BORROWER)
            for cb in g.locator('[role=checkbox], input[type=checkbox]').all():
                cb.click()
            b = g.get_by_role('button', name=re.compile('Ký|Gửi|Xác nhận', re.I))
            if b.count() and b.last.is_enabled():
                b.last.click(); g.wait_for_timeout(3000)
            signed = one(g.evaluate('document.body.innerText'), 200)
            g.screenshot(path=str(AUTH.parent / 'uat-ky.png'))
        c.close()
    l.wait_for_timeout(4000)
    after = one(dlg(l).inner_text(), 600)
    dlg(l).get_by_role('button', name=re.compile('^Bàn giao đơn vị')).click(); l.wait_for_timeout(3000)
    LOG.add('lucky', 'Bàn giao kèm ảnh' + (' và chữ ký' if signed else ''), f'Món {code[-6:]} cho {flows.BORROWER}', 'Nhận trả ở bước sau')
    row = flows._loan_row(l).inner_text(); c1 = flows.counts(l)
    rec = _record()
    has_sig = bool(re.search(r'chữ ký|đã ký|ký nhận', rec, re.I)) and not re.search('chưa ký|không có chữ ký', rec, re.I)
    R('PC-05.4', 'đang mượn' in row.lower() and c1['trong_kho'] == c0['trong_kho'] - 1 and bool(signed) and has_sig,
      f'Trong kho {c0["trong_kho"]} → {c1["trong_kho"]}; trang ký: {signed or "không ký được"}; hồ sơ phiếu: ' + ('có chữ ký' if has_sig else 'KHÔNG thấy chữ ký'))
    R('PP-04.3', bool(signed) and 'đang mượn' in row.lower(), f'Ô Chọn đơn vị {"đã chọn sẵn" if pre else "phải tự chọn"}; chỉ có món cùng sản phẩm (đúng thiết kế, PC-36*); người mượn ký qua link: {"được" if signed else "không được"}')
    # món đang mượn: không cho vào phiếu vận chuyển, không cho ra studio
    e3 = to_studio('khang', code, 'Stu 1')
    goto(k, '/staff/shipments/new'); b = k.get_by_placeholder('Quét hoặc gõ EPC…'); b.fill(code); b.press('Enter'); k.wait_for_timeout(1800)
    t = main_text(k); blk = 'không ở trên kệ' in t or bool(k.get_by_role('button', name='Tạo phiếu vận chuyển').first.is_disabled())
    ship_note = next((x for x in t.split('\n') if 'kệ' in x or 'mượn' in x), '')
    txt, did = _return(photo=True); c2 = flows.counts(l)
    rec2 = _record()
    R('PC-05.6', 'đã trả' in txt.lower() and c2['trong_kho'] == c0['trong_kho'] and len(did) == 2, f'{", ".join(did) or "không có ô tình trạng, ảnh"}; phiếu Đã trả; trong kho {c1["trong_kho"]} → {c2["trong_kho"]}')
    print('HỒ SƠ SAU TRẢ:', one(rec2, 900))
    # món đang ở phiếu vận chuyển khác
    two = in_stock()[0]
    px = _shipment(two)
    e4 = to_studio('lucky', two, 'Stu 1')
    goto(k, '/staff/shipments/new'); b = k.get_by_placeholder('Quét hoặc gõ EPC…'); b.fill(two); b.press('Enter'); k.wait_for_timeout(1800)
    t2 = main_text(k); blk2 = bool(k.get_by_role('button', name='Tạo phiếu vận chuyển').first.is_disabled()) or 'không ở trên kệ' in t2
    n2 = next((x for x in t2.split('\n') if 'kệ' in x or 'phiếu khác' in x), '')
    _cancel(px)
    R('PC-06.4', blk and blk2, f'Món đang mượn: {"bị chặn" if blk else "VẪN thêm được"} ({ship_note or "không có câu báo"}); món ở phiếu khác: {"bị chặn" if blk2 else "VẪN thêm được"} ({n2 or "không có câu báo"})')
    R('PP-03.4', bool(e3 and e4), f'Món đang mượn: {e3 or "VẪN mang ra được"}. Món ở phiếu vận chuyển: {e4 or "VẪN mang ra được"}')


def _record():
    """Chữ ở trang chi tiết phiếu mượn mới nhất của người mượn TEST-AUTO (Lucky xem)."""
    l = P['lucky']
    row = flows._loan_row(l)
    row.get_by_role('button').last.click(); l.wait_for_timeout(600)
    mi = l.locator('[role=menuitem]').filter(has_text=re.compile('^Xem'))
    if mi.count():
        mi.first.click()
    else:
        l.keyboard.press('Escape'); row.get_by_role('link').first.click()
    l.wait_for_timeout(3000)
    t = (dlg(l).inner_text() if l.locator('[role=dialog]').count() else main_text(l))
    l.keyboard.press('Escape')
    return t


def _shipment(code, acc='khang', why='sẽ huỷ ngay'):
    p = P[acc]
    goto(p, '/staff/shipments/new'); b = p.get_by_placeholder('Quét hoặc gõ EPC…'); b.fill(code); b.press('Enter'); p.wait_for_timeout(1800)
    p.get_by_role('button', name='Tạo phiếu vận chuyển').first.click(); p.wait_for_timeout(1200)
    d = dlg(p)
    d.locator('select', has=p.locator('option', has_text='Trả brand')).first.select_option(label='Trả brand')
    d.get_by_label('Tên người nhận').fill(f'{TAG} Người nhận kiểm thử')
    d.locator('select', has=p.locator('option', has_text='Tài xế riêng')).first.select_option(label='Tài xế riêng')
    d.get_by_label('Ghi chú', exact=True).fill(f'{TAG}: phiếu kiểm thử UAT, {why}')
    d.get_by_role('button', name=re.compile('^Tạo phiếu')).click(); p.wait_for_timeout(3000)
    px = (re.search(r'PX-\d+', main_text(p)) or ['?'])[0]
    LOG.add(acc, 'Tạo phiếu vận chuyển', f'{px} Trả brand, món {code[-6:]}', why)
    return px, p.url


def _cancel(px, acc='khang'):
    p = P[acc]; p.goto(px[1], wait_until='domcontentloaded'); p.wait_for_timeout(3000)
    p.locator('main').get_by_role('button', name=re.compile('^(Huỷ|Hủy) phiếu')).first.click(); p.wait_for_timeout(900)
    dlg(p).get_by_role('button', name=re.compile('^(Huỷ|Hủy) phiếu|^Xác nhận')).last.click(); p.wait_for_timeout(2500)
    LOG.add(acc, 'Huỷ phiếu vận chuyển', px[0], '(đây là bước hoàn tác)')


def nosign():
    """PC-05 bước 5, 7: bàn giao không chữ ký; phiếu hạn trả hôm nay có sang Quá hạn không."""
    l, f = P['lucky'], P['phung']
    code = in_stock()[0]
    err = _request(code, due=TODAY)
    late = ''
    if err:
        late = 'Form không nhận hạn trả là hôm nay: ' + err
        err = _request(code)
    if err:
        return R('PC-05.5', None, err)
    flows.loan_approve(l, LOG, 'lucky'); flows.loan_handover(l, LOG, 'lucky', code)
    rec = _record()
    says = next((x.strip() for x in rec.split('\n') if 'chữ ký' in x.lower() or 'chưa ký' in x.lower()), '')
    R('PC-05.5', True if re.search('không chữ ký|chưa ký|không có chữ ký', rec, re.I) else False,
      'Bàn giao không chữ ký, không ảnh vẫn qua; hồ sơ phiếu ' + (f'ghi "{says}"' if says else 'KHÔNG ghi gì về việc thiếu chữ ký (G7)'))
    print('HỒ SƠ KHÔNG KÝ:', one(rec, 900))
    if not late:
        goto(l, '/staff/mine/loans'); l.locator('main button', has_text=re.compile('^Quá hạn')).first.click(); l.wait_for_timeout(1800)
        on = l.locator('tr').filter(has_text=flows.BORROWER).count() > 0
        late = f'Phiếu hạn trả hôm nay (hiện là 00:00 {TODAY:%d/%m}): ' + ('đã nằm ở tab Quá hạn ngay trong ngày' if on else 'chưa ở tab Quá hạn')
        goto(f, '/head', wait=2500); t = one(main_text(f), 6000); m = re.search(r'[^.]{0,30}quá hạn[^.]{0,40}', t, re.I)
        R('PC-05.7', True if on else None, late + f'. Tổng quan Quản kho: {m.group(0) if m else "không nhắc"}. Nhắc tự động qua chuông, SĐT phải chờ tới giờ gửi nên chưa thấy')
    else:
        R('PC-05.7', None, late + '. Không tạo được phiếu quá hạn để thử')
    _return()


def brand():
    """PC-03 bước 11 → 14, PP-03 bước 6: trả brand thẳng từ Stu 3, giao thật trên món nhập riêng."""
    k, a = P['khang'], P['admin']
    code = new_unit()
    err = to_studio('khang', code, 'Stu 3')
    if err:
        return R('PC-03.13', None, err)
    c0 = flows.counts(k)
    px = _shipment(code, why='giao thật từ studio, món nhập riêng, KHÔNG hoàn tác')
    s1, e1 = exit_flow.unit_state(a, code); c1 = flows.counts(k)
    fake = any('Đã mang về từ studio' in x for x in e1)
    R('PC-03.11', True, 'Quét món ở Stu 3 vào phiếu Trả brand được; không cần nhắc (chốt 15/12/2026)')
    R('PC-03.12', s1 == 'Chờ xuất kho' and c1['trong_kho'] == c0['trong_kho'], f'Trạng thái "{s1}"; trong kho {c0["trong_kho"]} → {c1["trong_kho"]} (đúng ra không cộng lại vì món chưa về kho); lịch sử: {" | ".join(e1)}')
    k.goto(px[1], wait_until='domcontentloaded'); k.wait_for_timeout(3000)
    k.locator('input[type=file]').first.set_input_files(str(PHOTO)); k.wait_for_timeout(3500)
    _tracking(k, px[0])
    for n in ('Giao cho vận chuyển', 'Đang giao', 'Đã giao'):
        b = k.locator('main').get_by_role('button', name=re.compile(n)).first
        b.click(); exit_flow._confirm(k); k.wait_for_timeout(2500)
        LOG.add('khang', f'Phiếu {px[0]}: {n}', f'Món {code[-6:]}', 'KHÔNG hoàn tác, món nhập riêng để thử')
    s2, e2 = exit_flow.unit_state(a, code)
    R('PC-03.13', 'rời kho' in s2.lower() and not fake and any('Stu 3' in x and 'trả' in x.lower() for x in e2),
      f'Giao xong: "{s2}"; lịch sử: {" | ".join(e2)}' + ('. Đúng ra phải thấy món đi từ Stu 3, không phải từ kho' if fake else ''))
    R('PP-03.6', not fake, 'Không nhắc là đúng (chốt 15/12/2026)' + ('; nhưng lịch sử ghi khống "Đã mang về từ studio → Kho Lucky" dù món chưa về kho' if fake else '; không ghi "Nhập lại kho" khống'))


def _tracking(p, px):
    b = p.locator('main').get_by_role('button', name=re.compile('^Sửa')).first
    b.click(); p.wait_for_timeout(1000)
    d = dlg(p); d.get_by_label(re.compile('Mã vận đơn')).first.fill(f'{TAG}-VD-{px}')
    d.get_by_role('button', name='Lưu').last.click(); p.wait_for_timeout(2000)
    LOG.add('khang', 'Sửa phiếu vận chuyển', f'{px}: mã vận đơn', '—')


ALL = dict(studio=studio, people=people, lists=lists, thresholds=thresholds, lost=lost, loan=loan, nosign=nosign, brand=brand)


def main(names):
    lock = AUTH.parent / 'staging.lock'
    if lock.exists() and time.time() - lock.stat().st_mtime < 3600:
        sys.exit('Đang có một lượt test staging khác chạy.')
    lock.write_text(str(os.getpid()))
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(channel='msedge')
            for acc in ('admin', 'phung', 'lucky', 'khang'):
                P[acc] = b.new_context(storage_state=str(AUTH / f'{acc}.json'), viewport={'width': 1440, 'height': 1100}, accept_downloads=True).new_page()
                P[acc].set_default_timeout(15000)
            more_flows.VIEWER = P['admin']
            for n in names or ALL:
                print('---', n, flush=True)
                try:
                    ALL[n]()
                except Exception as e:
                    print('LỖI CHẠY', n, str(e)[:400], flush=True)
                    for acc, p in P.items():
                        p.screenshot(path=str(AUTH.parent / f'uat-loi-{n}-{acc}.png'))
            b.close()
    finally:
        lock.unlink(missing_ok=True)
        old = json.loads(OUT.read_text(encoding='utf-8')) if OUT.exists() else {'buoc': {}, 'ghi': []}
        old['buoc'] |= KQ
        old['ghi'] += [[time.strftime('%d/%m ') + r[0], *r[1:]] for r in LOG.rows]
        OUT.write_text(json.dumps(old, ensure_ascii=False, indent=1), encoding='utf-8')
        for r in LOG.rows:
            print('GHI', r)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(sys.argv[1:])
