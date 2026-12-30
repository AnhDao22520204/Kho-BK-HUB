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
from common import RIENG, PIC_PHU, QUAN_KHO, che, AUTH, BASE, TAG, WriteLog, goto, main_text, num_after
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
    c = flows.unit_codes(P['pic_phu'])
    if len(c) < n:
        raise RuntimeError(f'cần {n} món TEST-AUTO trong kho, có {len(c)}')
    return c


def new_unit():
    old = set(flows.unit_codes(P['pic_phu'], status=None))
    flows.import_untagged(P['pic_phu'], LOG)
    return next(c for c in flows.unit_codes(P['pic_phu']) if c not in old)


def to_studio(acc, code, studio):
    """Mang một món ra studio bằng cách gõ mã. Trả câu báo nếu không mang được."""
    p = P[acc]
    goto(p, '/staff/studio-checkouts/new', wait=2000)
    flows._pick(p, p.get_by_text('Chọn vị trí studio', exact=True).first, studio)
    box = p.locator('main input').first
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
    tang = re.search(r'Kho Lucky[\s\S]{0,40}?([Tt]ầng \w+)', t)                     # thực tế Lucky ở lầu 6 (chốt 16/12/2026)
    du, dung = all(f'Kho {k}' in t for k in ('Lucky', 'Min', 'Mit')), bool(tang) and tang[1].lower() == 'tầng 6'
    R('AD-01.1', du and dung, ('Đủ 3 kho Lucky, Min, Mit' if du else 'Thiếu kho') + ('' if dung else f'; Kho Lucky đang khai {tang[1] if tang else "không rõ tầng"}, đúng phải là tầng 6'))
    goto(a, '/panel/studios'); t = main_text(a)
    R('AD-01.2', all(re.search(rf'Stu {i}\b[\s\S]{{0,12}}?\d+ món', t) for i in (1, 2, 3)), 'Có Stu 1, Stu 2, Stu 3, mỗi studio ghi số món đang ở đó')
    goto(a, '/panel/studios')
    old = re.findall(rf'{TAG} Stu 9[^\n\t]*', main_text(a))      # studio đã có lịch sử thì không xoá được: dùng lại, không tạo thêm
    if old:
        name, name2 = old[0].strip(), f'{TAG} Stu 9 ({time.strftime("%H%M")})'
    else:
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
    err = to_studio('pic_phu', code, cur)
    cnt = msg = ''
    blocked = None
    if not err:
        goto(a, '/panel/studios')
        cnt = one(catalog._row(a, cur).inner_text(), 60)
        catalog._row(a, cur).get_by_role('button').last.click(); a.wait_for_timeout(500)
        a.locator('[role=menuitem]').filter(has_text=re.compile('Xoá|Xóa')).first.click(); a.wait_for_timeout(900)
        text = one(dlg(a).inner_text())
        b = dlg(a).get_by_role('button', name=re.compile('Xoá|Xóa'))
        if b.count() and b.last.is_enabled():          # còn món thì nút Xóa bị khoá sẵn
            b.last.click(); a.wait_for_timeout(1800)
        msg = toast(a) or (one(dlg(a).inner_text()) if a.locator('[role=dialog],[role=alertdialog]').count() else '') or text
        blocked = bool(catalog._has(a, '/panel/studios', cur))
        st.back(P['pic_phu'], LOG, code)
    gone = catalog._delete(a, '/panel/studios', cur); why = toast(a)
    LOG.add('admin', 'Xoá vị trí studio', cur, '(đây là bước hoàn tác)' if gone else 'CHƯA xoá được vì đã có lịch sử, còn trong danh sách')
    R('AD-01.3', (renamed and blocked and gone) if not err else None,
      err or f'Đổi tên {"được" if renamed else "KHÔNG được"}; còn món ({cnt}) thì {"không xoá được" if blocked else "VẪN xoá được"}, báo: {msg}; hết món thì {"xoá được" if gone else "vẫn không xoá được" + (", báo: " + why if why else "")}')


def people():
    """AD-02 bước 1."""
    a = P['admin']
    goto(a, '/panel/team', wait=2500)
    got = {}
    for r in a.locator('main tr').all():
        t = r.inner_text()
        for n in (QUAN_KHO, 'LUCKY', PIC_PHU):
            if re.search(rf'(^|\n|\t)\s*{n}\b', t):
                s = r.locator('select')
                got[n] = s.first.evaluate('e=>e.selectedOptions[0].text') if s.count() else one(t, 80)
    want = {QUAN_KHO: 'Quản kho', 'LUCKY': 'PIC chính', PIC_PHU: 'PIC phụ'}
    R('AD-02.1', all(want[k] in got.get(k, '') for k in want), '; '.join(f'{k}: {v}' for k, v in got.items()))


def lists():
    """AD-03 bước 1 → 3, PC-02 bước 5."""
    a, k = P['admin'], P['pic_phu']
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
        LOG.add('pic_phu', 'Nhập hàng không thẻ', '1 món TEST-AUTO (form không chặn thiếu ghi chú)', 'Giữ lại')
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
    _unit_label(a, code, lab)                          # chọn thêm nhãn, vẫn giữ Event
    more_flows._labels(a)
    _row_btn(a, lab, 'Sửa').click(); a.wait_for_timeout(700)
    box = next(x for x in a.locator('main input').all() if x.input_value() == lab)
    box.fill(new); box.press('Enter'); a.wait_for_timeout(1800)
    LOG.add('admin', 'Đổi tên Mục đích sử dụng đang có món dùng', f'{lab} → {new}', 'Xoá ở bước cuối')
    flows.open_unit(a, code); t = main_text(a)
    shows = new if new in t else lab if lab in t else 'không thấy nhãn'
    if shows in (new, lab):
        _unit_label(a, code, shows)                    # bấm lần nữa để bỏ nhãn
    for n in (new, lab):
        if n in more_flows._labels(a):
            _row_btn(a, n, 'Xóa').click(); a.wait_for_timeout(800)
            if dlg(a).get_by_role('checkbox').count():
                dlg(a).get_by_role('checkbox').first.click()
            exit_flow._confirm(a)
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
    LOG.add('admin', 'Sửa đơn vị', f'Món {code[-6:]}: bật hoặc tắt nhãn {label}', 'Bỏ nhãn ở bước sau')


def thresholds():
    """AD-04 bước 1, 2: mốc 90 / 90 / 270; tạm hạ 30 / 50 rồi trả lại ngay."""
    a, f = P['admin'], P['quan_kho']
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
        LOG.add('admin', 'Cấu hình: đổi mốc lưu kho', 'cam 90 → 30, đỏ 270 → 50 rồi 70', 'Trả về 90 / 270 ngay sau khi xem')
        mid, v1 = read(), view()
        save((30, 70)); v2 = view()                   # món 61 ngày: đỏ khi mốc đỏ 50, phải thành cam khi mốc đỏ 70
    finally:
        save((90, 270))
        back = read()
        LOG.add('admin', 'Cấu hình: trả lại mốc lưu kho', f'cam {back[1]}, đỏ {back[2]}', '(đây là bước hoàn tác)')
        print('MỐC SAU KHI TRẢ LẠI:', back)
    red = lambda v: [d for d, c in v if 'crit' in c]; amber = lambda v: [d for d, c in v if 'warn' in c or 'amber' in c or 'orange' in c]
    n0 = len([1 for d, c in v0 if 'pill' in c])
    print('30/50', v1, '\n30/70', v2)
    ok = mid[1:] == ['30', '50'] and len(v1) > n0 and all(d >= 50 for d in red(v1)) and amber(v2) and not [d for d in red(v2) if d < 70]
    R('AD-04.2', bool(ok), f'Mốc 90 / 270: {n0} món. Hạ 30 / 50: {len(v1)} món, đỏ {red(v1)} ngày, cam {amber(v1)} ngày. Đổi 30 / 70: đỏ {red(v2)}, cam {amber(v2)}. Đã trả lại {back[1]} / {back[2]}')


# ------------------------------------------------------------------ PIC
def lost():
    """PC-04 bước 1 → 4, PC-03 bước 7: báo thất lạc khi món đang ở Stu 2."""
    l, f, a = P['lucky'], P['quan_kho'], P['admin']
    code = in_stock()[0]
    err = to_studio('lucky', code, 'Stu 2')
    R('PC-04.1', not err, err or f'Món …{code[-6:]} ở Stu 2')
    if err:
        return
    c0 = flows.counts(l); goto(l, '/staff/stock', wait=2000); lost0 = num_after(main_text(l), 'Thất lạc')
    where = 'nút Báo thất lạc trong hộp sửa của dòng (Xuất studio)'
    st._row(l, code).first.locator('button').last.click(); l.wait_for_timeout(900)
    dlg(l).get_by_role('button', name='Báo thất lạc').first.click()
    l.wait_for_timeout(1000)
    form = one(dlg(l).inner_text()); has_reason = dlg(l).get_by_label('Ghi chú', exact=True).count() > 0
    box = dlg(l).get_by_label('Ghi chú', exact=True)
    if box.count():
        box.first.fill(f'{TAG}: lý do báo mất')
    dlg(l).get_by_role('button', name='Xác nhận thất lạc').click(); l.wait_for_timeout(2500)
    LOG.add('lucky', 'Báo thất lạc', f'Món {code[-6:]} đang ở Stu 2', 'Báo đã tìm thấy ở bước sau')
    c1 = flows.counts(l); goto(l, '/staff/stock', wait=2000); lost1 = num_after(main_text(l), 'Thất lạc')
    tab = st._row(l, code, tab=re.compile('^Thất lạc'))
    kept = tab.count() and 'lý do báo mất' in tab.first.inner_text()
    n_tab = tab.count(); edit_btn = tab.first.locator('button:not([role=checkbox])').count() if n_tab else -1
    R('PC-04.2', bool(n_tab) and lost1 == lost0 + 1 and c1['o_studio'] == c0['o_studio'] - 1 and bool(kept),
      f'Báo bằng {where}; tab Thất lạc: {"có" if n_tab else "KHÔNG có"} món; ô Thất lạc {lost0} → {lost1}; chưa về {c0["o_studio"]} → {c1["o_studio"]}; ' + ('lý do gõ ở ô Ghi chú ' + ('có lưu' if kept else 'KHÔNG được lưu') if has_reason else 'form KHÔNG có ô ghi lý do'))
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
    pg = main_text(a); print('LÝ DO Ở TRANG MÓN:', 'lý do báo mất' in pg, one(pg[pg.find('Xuất studio ('):], 400))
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
    flows._loan_row(p)
    row = p.locator('tr').filter(has_text=flows.BORROWER).filter(has_text=re.compile('đang mượn')).first
    row.get_by_role('button', name=re.compile('Ghi nhận trả|Nhận trả')).first.click(); p.wait_for_timeout(1500)
    if photo:
        print('HỘP NHẬN TRẢ:', one(dlg(p).inner_text(), 500), '| ô ảnh:', dlg(p).locator('input[type=file]').count())
    d, did = dlg(p), []
    if photo:
        s = d.locator('select')
        if s.count():
            s.first.select_option(index=1); did.append('chọn tình trạng ' + s.first.evaluate('e=>e.selectedOptions[0].text'))
        elif d.get_by_text('Không đặt', exact=True).count():
            d.get_by_text('Không đặt', exact=True).first.click(force=True); p.wait_for_timeout(700)
            o = p.locator('[role=option]').filter(has_not_text='Không đặt'); print('TÌNH TRẠNG CHỌN ĐƯỢC:', o.all_inner_texts())
            did.append('chọn tình trạng ' + one(o.first.inner_text(), 40)); o.first.click(); p.wait_for_timeout(500)
            d.locator('textarea').first.fill(f'{TAG}: ghi chú lúc trả')
        f = d.locator('input[type=file]')
        if f.count():
            f.first.set_input_files(str(PHOTO)); p.wait_for_timeout(3500); did.append('thêm ảnh lúc trả')
    d.get_by_role('button', name=re.compile('^(Ghi nhận trả|Nhận trả)')).last.click(); p.wait_for_timeout(2500)
    LOG.add(acc, 'Ghi nhận trả', f'{flows.BORROWER} trả 1 món' + (' (' + ', '.join(did) + ')' if did else ''), '(đây là bước hoàn tác)')
    return flows._loan_row(p).inner_text(), did


def loan():
    """PC-05 bước 1, 4 → 6; PC-06 bước 4; PP-03 bước 4; PP-04 bước 3."""
    l, k, a = P['lucky'], P['pic_phu'], P['admin']
    code = in_stock()[0]
    err = _request(code)
    if err:
        return R('PC-05.1', False, err)
    e1 = to_studio('pic_phu', code, 'Stu 1')
    if not e1:
        st.back(k, LOG, code)
    r = flows.loan_approve(l, LOG, 'lucky')
    s1, _ = exit_flow.unit_state(a, code)
    e2 = to_studio('pic_phu', code, 'Stu 1')
    if not e2:
        st.back(k, LOG, code)
    R('PC-05.1', True if e1 else (None if e2 else False), ('' if e1 else 'Hệ thống chỉ giữ chỗ món sau khi duyệt; tài liệu UAT ghi giữ từ lúc gửi yêu cầu. Cần chốt. ') + f'Phiếu Chờ duyệt. Chưa duyệt: mang món ra studio thì {"bị chặn, " + e1 if e1 else "VẪN mang ra được (món chưa được giữ chỗ)"}. Sau khi duyệt: trạng thái "{s1}", mang ra thì {"bị chặn, " + e2 if e2 else "VẪN mang ra được"}')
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
    e3 = to_studio('pic_phu', code, 'Stu 1')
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


def photo():
    """PC-05 bước 4, 6: ảnh lúc giao có được giữ không (bấm thẳng Bàn giao / bấm Lưu thay đổi trước); nhận trả có tình trạng và ảnh."""
    l, kept = P['lucky'], {}
    for save in (False, True):
        code = in_stock()[0]
        err = _request(code)
        if err:
            raise RuntimeError(err)
        flows.loan_approve(l, LOG, 'lucky')
        c0 = flows.counts(l)
        flows._loan_row(l).get_by_role('button', name='Bàn giao').click(); l.wait_for_timeout(1500)
        d = dlg(l)
        d.get_by_text('Chọn đơn vị…', exact=True).first.click(force=True); l.wait_for_timeout(600)
        l.locator('[role=option]').filter(has_text=code[-6:]).first.click(); l.wait_for_timeout(600)
        d.locator('input[type=file]').first.set_input_files(str(PHOTO)); l.wait_for_timeout(3000)
        if save:
            d.get_by_role('button', name='Lưu thay đổi').click(); l.wait_for_timeout(4000)
        d.get_by_role('button', name=re.compile('^Bàn giao đơn vị')).click(); l.wait_for_timeout(3000)
        asked = l.locator('[role=alertdialog]').count() > 0
        LOG.add('lucky', 'Bàn giao kèm ảnh' + (', có bấm Lưu thay đổi' if save else ''), f'Món {code[-6:]} cho {flows.BORROWER}', 'Nhận trả ở bước sau')
        rec = one(_record(), 3000); i = rec.find('Lúc bàn giao'); part = rec[i:rec.find('Biên bản', i)]
        kept[save] = 'Chưa có ảnh' not in part
        print('LƯU' if save else 'KHÔNG LƯU', '| hỏi lại:', asked, '|', part)
        txt, did = _return(photo=True); c2 = flows.counts(l)
    rec = one(_record(), 3000); i = rec.find('Lúc trả'); part = rec[i:rec.find('Biên bản', i)]
    R('PC-05.4', kept[True], 'Ảnh lúc giao: bấm Lưu thay đổi trước rồi Bàn giao đơn vị thì ' + ('ảnh còn (đúng cách dùng, chốt 16/12/2026)' if kept[True] else 'ảnh vẫn mất'))
    R('PC-05.6', 'đã trả' in txt.lower() and c2['trong_kho'] == c0['trong_kho'] and len(did) == 2 and 'Chưa có ảnh' not in part, f'{", ".join(did)}; phiếu Đã trả; tồn trở lại {c2["trong_kho"]}; hồ sơ {"có" if "Chưa có ảnh" not in part else "KHÔNG có"} ảnh lúc trả')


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


def _shipment(code, acc='pic_phu', why='sẽ huỷ ngay'):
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


def _cancel(px, acc='pic_phu'):
    p = P[acc]; p.goto(px[1], wait_until='domcontentloaded'); p.wait_for_timeout(3000)
    p.locator('main').get_by_role('button', name=re.compile('^(Huỷ|Hủy) phiếu')).first.click(); p.wait_for_timeout(900)
    dlg(p).get_by_role('button', name=re.compile('^(Huỷ|Hủy) phiếu|^Xác nhận')).last.click(); p.wait_for_timeout(2500)
    LOG.add(acc, 'Huỷ phiếu vận chuyển', px[0], '(đây là bước hoàn tác)')


def nosign():
    """PC-05 bước 5: bàn giao không chữ ký. (Bước 7 quá hạn: không tạo, vì hệ thống nhắc qua Zalo tới số điện thoại trong hồ sơ.)"""
    l = P['lucky']
    code = in_stock()[0]
    err = _request(code)
    if err:
        return R('PC-05.5', None, err)
    flows.loan_approve(l, LOG, 'lucky'); flows.loan_handover(l, LOG, 'lucky', code)
    row = flows._loan_row(l).inner_text()
    says = next((x.strip() for x in row.split('\n') if 'chữ ký' in x.lower()), '')
    R('PC-05.5', bool(says), 'Bàn giao không chữ ký, không ảnh vẫn qua (không bắt buộc); ' + (f'danh sách phiếu ghi rõ "{says}"' if says else 'danh sách KHÔNG ghi gì về việc thiếu chữ ký (G7)'))
    _return()


def brand():
    """PC-03 bước 11 → 14, PP-03 bước 6: trả brand thẳng từ Stu 3, giao thật trên món nhập riêng."""
    k, a = P['pic_phu'], P['admin']
    code = new_unit()
    err = to_studio('pic_phu', code, 'Stu 3')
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
        LOG.add('pic_phu', f'Phiếu {px[0]}: {n}', f'Món {code[-6:]}', 'KHÔNG hoàn tác, món nhập riêng để thử')
    s2, e2 = exit_flow.unit_state(a, code)
    R('PC-03.13', 'rời kho' in s2.lower() and not fake and any('Stu 3' in x and 'trả' in x.lower() for x in e2),
      f'Giao xong: "{s2}"; lịch sử: {" | ".join(e2)}' + ('. Đúng ra phải thấy món đi từ Stu 3, không phải từ kho' if fake else ''))
    R('PP-03.6', not fake, 'Không nhắc là đúng (chốt 15/12/2026)' + ('; nhưng lịch sử ghi khống "Đã mang về từ studio → Kho Lucky" dù món chưa về kho' if fake else '; không ghi "Nhập lại kho" khống'))


def _tracking(p, px):
    b = p.locator('main').get_by_role('button', name=re.compile('^Sửa')).first
    b.click(); p.wait_for_timeout(1000)
    d = dlg(p); d.get_by_label(re.compile('Mã vận đơn')).first.fill(f'{TAG}-VD-{px}')
    d.get_by_role('button', name='Lưu').last.click(); p.wait_for_timeout(2000)
    LOG.add('pic_phu', 'Sửa phiếu vận chuyển', f'{px}: mã vận đơn', '—')


def overdue():
    """PC-03 bước 9, QK-02 bước 4: món ở Stu 2 qua hạn mang về."""
    k, f = P['pic_phu'], P['quan_kho']
    code = in_stock()[0]
    err = to_studio('pic_phu', code, 'Stu 2')
    if err:
        return R('PC-03.9', None, err)
    tried = []
    for n in (-1, 0):                                  # hôm qua; nếu form không nhận thì hôm nay (hạn tính từ 00:00)
        d = TODAY + datetime.timedelta(days=n)
        st.edit(k, LOG, code, due=d.strftime('%d/%m/%Y'))
        said = toast(k) or (one(dlg(k).inner_text(), 250) if k.locator('[role=dialog]').count() else '')
        k.keyboard.press('Escape'); k.wait_for_timeout(500)
        r = st._row(k, code, tab='Quá hạn'); on = r.count() > 0
        row = one(r.first.inner_text(), 170) if on else one(st._row(k, code).first.inner_text(), 170)
        tried.append(f'hạn {d:%d/%m}: {"có" if on else "KHÔNG"} ở tab Quá hạn ({row}{"; báo: " + said if said else ""})')
        if on:
            break
    goto(f, '/head', wait=2800); f.locator('main button', has_text=re.compile('Đang ở studio')).last.click(); f.wait_for_timeout(2200)
    q = f.locator('tbody tr').filter(has_text=code[-6:]); t = one(q.first.inner_text(), 220) if q.count() else ''
    R('PC-03.9', bool(on and t), ('Đặt hạn mang về là hôm nay hoặc ngày đã qua: hệ thống báo "Đã lưu" nhưng không lưu, hạn giữ như cũ. Đặt ngày mai thì lưu được. Vì vậy chưa tạo được món quá hạn. ' if not on else '') + '; '.join(tried))
    goto(f, '/head/studio-checkouts', wait=2200); f.locator('main button', has_text='Quá hạn').first.click(); f.wait_for_timeout(1800)
    q = f.locator('tbody tr').filter(has_text=code); t2 = one(q.first.inner_text(), 220) if q.count() else ''
    R('QK-02.4', bool(t2) and PIC_PHU in t2 and 'Stu 2' in t2 if on else None, f'Quản kho mở tab Quá hạn: {t2}' if on else 'Chưa thử được vì không đặt được hạn đã qua (xem UAT-PC-03 bước 9). Đặt hạn ngày mai rồi xem lại vào hôm sau')
    st.back(k, LOG, code)


# ------------------------------------------------------------------ Mượn qua link, truy vết, quyền
def link():
    """AD-04 bước 3, QK-03 bước 1: mở link mượn của người mượn TEST-AUTO như một KOC thật."""
    a, f = P['admin'], P['quan_kho']
    goto(a, '/panel/borrowers', wait=2500)
    a.locator('main').get_by_text(flows.BORROWER, exact=True).first.click(); a.wait_for_timeout(2500)
    prof = a.url
    a.get_by_role('button', name='Gửi link').click(); a.wait_for_timeout(3000)
    h = dlg(a).evaluate("e=>[...e.querySelectorAll('input,a')].map(x=>x.value||x.href||'').join(' ')+' '+e.innerText")
    url = re.search(r'https://\S+', h).group(0)
    LOG.add('admin', 'Tạo link mượn', flows.BORROWER + ' (không gửi cho ai)', 'Thu hồi link ở bước cuối')
    try:
        g = a.context.browser.new_context(viewport={'width': 390, 'height': 900}, has_touch=True).new_page()
        g.set_default_timeout(15000)
        body = lambda: g.evaluate('document.body.innerText')
        g.goto(url, wait_until='domcontentloaded'); g.wait_for_timeout(4000)
        due = lambda n: (TODAY + datetime.timedelta(days=n)).strftime('%d/%m/%Y')

        def set_due(n):
            b = g.get_by_label('Hạn trả'); b.fill(due(n)); b.press('Tab'); g.wait_for_timeout(700)

        def pick(i):
            g.locator('button', has_text='Chọn sản phẩm').first.click(); g.wait_for_timeout(1200)
            o = g.locator('[role=option]')
            if i == 0 and o.filter(has_text=TAG).count():
                o.filter(has_text=TAG).first.click()
            elif o.count() > i:
                o.nth(i).click()
            else:
                g.keyboard.press('Escape')
                return False
            g.wait_for_timeout(900)
            return True
        send = lambda: g.get_by_role('button', name=re.compile('^Gửi yêu cầu'))
        pick(0)
        g.get_by_label('Mục đích').fill(f'{TAG}: thử mượn qua link')
        set_due(31)
        bad = send().is_disabled()
        said = next((x.strip() for x in body().split('\n') if '30 ngày' in x), '')
        if not bad:                                    # nút vẫn sáng: bấm thử, máy chủ phải chặn
            send().click(); g.wait_for_timeout(2500)
            said = said or toast(g); bad = 'Gửi yêu cầu' in body() and bool(said)
        day31 = (bad, said)
        set_due(7)
        more = g.get_by_role('button', name='Thêm một').first
        cnt = lambda: int((re.search(r'Gửi yêu cầu (\d+)', send().inner_text()) or [0, 0])[1])
        for _ in range(5):                             # tăng số lượng từng món tới 6
            if more.is_disabled():
                break
            more.click(); g.wait_for_timeout(500)
        n = cnt(); line = lambda: next((x.strip() for x in body().split('\n') if re.search(r'[Tt]ối đa|quá \d|nhiều nhất|chỉ còn|mỗi người', x)), '')
        six = line()
        print('LINK 6 MẪU:', n, 'nút Thêm khoá:', more.is_disabled(), '| nút gửi khoá:', send().is_disabled(), '|', six, '|', one(body()[-330:], 330))
        block6, sent6 = more.is_disabled() or send().is_disabled(), ''
        if n >= 6 and not block6:                      # form vẫn cho: gửi thử, máy chủ phải chặn
            send().click(); g.wait_for_timeout(3500); six = toast(g) or line(); sent6 = one(body(), 300); block6 = 'Gửi yêu cầu' in sent6 and bool(six)
            print('GỬI 6:', six, '|', sent6)
            if not block6:
                LOG.add('người mượn TEST-AUTO', 'Gửi yêu cầu mượn 6 món qua link', 'TEST-AUTO', 'Quản kho từ chối ở bước sau')
        # bỏ bớt, chỉ giữ món TEST-AUTO rồi gửi thật để xem Quản kho có được báo không
        g.reload(); g.wait_for_timeout(3500)
        for _ in range(12):
            x = g.get_by_role('button', name=re.compile('^(Bỏ|Xoá|Xóa|Gỡ)'))
            if not x.count():
                break
            x.first.click(); g.wait_for_timeout(300)
        pick(0); g.get_by_label('Mục đích').fill(f'{TAG}: thử mượn qua link'); set_due(7)
        m = re.search(r'Gửi yêu cầu (\d+)', send().inner_text())
        sent = ''
        if TAG in body() and m and m.group(1) == '1':
            send().click(); g.wait_for_timeout(3500); sent = one(toast(g) or body(), 160)
            LOG.add('người mượn TEST-AUTO', 'Gửi yêu cầu mượn qua link', '1 món TEST-AUTO', 'Quản kho từ chối ở bước sau')
        R('AD-04.3', day31[0] and block6, f'31 ngày: {"bị chặn" if day31[0] else "VẪN gửi được"} ({day31[1] or "không có câu báo"}); tăng lên mẫu thứ 6: {f"bị chặn ở {n}" if block6 else "VẪN gửi được"} ({six or "không có câu báo"})')
        goto(f, '/head', wait=2500)
        f.get_by_role('button', name=re.compile('thông báo', re.I)).first.click(); f.wait_for_timeout(2500)
        t = f.evaluate('document.body.innerText'); hit = next((one(x, 160) for x in t.split('\n') if flows.BORROWER in x), '')
        f.keyboard.press('Escape')
        goto(f, '/head/loans', wait=2500)
        row = f.locator('tr').filter(has_text=f'{TAG}: thử mượn qua link').filter(has_text=re.compile('chờ duyệt', re.I))
        got = row.count()
        R('QK-03.1', bool(got and hit) if sent else None, f'Gửi yêu cầu qua link: {"được" if sent else "không gửi được"}; Quản kho {"thấy phiếu Chờ duyệt" if got else "KHÔNG thấy phiếu"}; chuông: {hit or "không thấy thông báo"}')
        if got:
            _reject()
    finally:
        a.goto(prof, wait_until='domcontentloaded'); a.wait_for_timeout(2500)
        a.get_by_role('button', name='Gửi link').click(); a.wait_for_timeout(2500)
        dlg(a).get_by_role('button', name='Thu hồi mọi link').click(); a.wait_for_timeout(1500)
        dlg(a).get_by_role('button', name=re.compile('^Thu hồi: ')).click(); a.wait_for_timeout(2000)
        LOG.add('admin', 'Thu hồi mọi link mượn', flows.BORROWER, '(đây là bước hoàn tác)')
        g2 = a.context.browser.new_context().new_page(); g2.goto(url, wait_until='domcontentloaded'); g2.wait_for_timeout(3000)
        print('SAU KHI THU HỒI, MỞ LINK:', one(g2.evaluate('document.body.innerText'), 160))


def _reject():
    """Quản kho từ chối mọi yêu cầu TEST-AUTO gửi qua link còn chờ duyệt."""
    f = P['quan_kho']
    for _ in range(4):
        goto(f, '/head/loans', wait=2500)
        row = f.locator('tr').filter(has_text=f'{TAG}: thử mượn qua link').filter(has_text=re.compile('chờ duyệt', re.I))
        if not row.count():
            return
        row.first.get_by_role('checkbox').first.click(); f.wait_for_timeout(500)
        f.locator('main').get_by_role('button', name=re.compile('^Từ chối( 1)?$')).first.click(); f.wait_for_timeout(1000)
        d = dlg(f)
        if d.locator('textarea, input[type=text]').count():
            d.locator('textarea, input[type=text]').first.fill(f'{TAG}: kết thúc lượt thử')
        d.get_by_role('button', name=re.compile('^Từ chối')).last.click(); f.wait_for_timeout(2500)
        LOG.add('quan_kho', 'Từ chối yêu cầu mượn', 'Phiếu gửi qua link của ' + flows.BORROWER, '(đây là bước hoàn tác)')


def files():
    """AD-05 bước 1, 3."""
    import csv, tempfile
    a = P['admin']
    tmp = Path(tempfile.mkdtemp())                     # giữ file tới khi nhập xong: trình duyệt đọc lại file lúc bấm Nhập

    def check(tab, data):
        goto(a, '/panel/import'); a.locator('main [role=tab]').nth(tab).click(); a.wait_for_timeout(700)
        f = tmp / f'test-auto-{tab}.csv'
        with f.open('w', encoding='utf-8-sig', newline='') as h:
            csv.writer(h).writerows(data)
        a.locator('input[type=file]').first.set_input_files(str(f)); a.wait_for_timeout(700)
        a.get_by_role('button', name=re.compile('^Kiểm tra (file|tệp)')).click(); a.wait_for_timeout(3000)
        return main_text(a)
    goto(a, '/panel/import'); t = main_text(a)
    order = [t.find(x) for x in ('1. Người dùng', '2. Vị trí', '3. Thương hiệu', '4. Sản phẩm')]
    br = f'{TAG} Thương hiệu nhập file'
    t = check(2, [['name'], [br]])
    b = a.get_by_role('button', name=re.compile(r'^Nhập \d+'))
    pv = one(t[-260:]); before = br in t and b.count() > 0
    goto_has = lambda: bool(catalog._has(a, '/panel/brands', br))
    b2 = a.context.new_page(); b2.set_default_timeout(15000)
    none_yet = not catalog._has(b2, '/panel/brands', br); b2.close()
    wrote = False
    if b.count() and b.first.is_enabled():
        print('NÚT NHẬP:', b.first.inner_text())
        b.first.click(); a.wait_for_timeout(1500)
        print('SAU KHI BẤM:', toast(a), '|', one(dlg(a).inner_text()) if a.locator('[role=dialog],[role=alertdialog]').count() else one(main_text(a)[-300:]))
        if a.locator('[role=dialog],[role=alertdialog]').count():
            dlg(a).get_by_role('button', name=re.compile('^(Nhập|Xác nhận|Tiếp tục)')).last.click()
        a.wait_for_timeout(2000); wrote = goto_has()
        LOG.add('admin', 'Nhập file thương hiệu', br, 'Xoá ngay')
        if wrote:
            gone = catalog._delete(a, '/panel/brands', br); LOG.add('admin', 'Xoá thương hiệu', br, '(đây là bước hoàn tác)' if gone else 'CHƯA xoá được')
    R('AD-05.1', order == sorted(order) and -1 not in order and before and none_yet and wrote, f'Đúng thứ tự 4 file; kiểm tra file xong hiện bản xem trước, chưa ghi ({"đúng" if none_yet else "SAI, đã ghi"}); bấm Nhập mới ghi ({"được" if wrote else "không thấy ghi"}). Trang: {pv}')
    canon()


def canon():
    """AD-05 bước 3: trùng cả Item ID lẫn mã canonical mới là trùng, để trống mã vẫn nhập được (chốt lại 28/12/2026). Chỉ bấm Kiểm tra tệp (dryRun), không ghi gì."""
    import csv, tempfile, uuid
    a, tmp = P['admin'], Path(tempfile.mkdtemp())
    a.route('**/api/v1/samples/import', lambda r: r.continue_() if re.search(r'name="dryRun"\s+true', r.request.post_data or '') else r.abort())
    goto(a, '/panel/samples')
    ds = a.evaluate("async()=>{let o=[];for(let k=1;k<30;k++){const d=await (await fetch('/api/v1/samples?page='+k,{credentials:'include'})).json();o=o.concat(d.data);if(k>=d.totalPages)break}return o}")
    cu = next(i for i in ds if i['shopeeItemId'] and i['canonicalId'] and i['brand'] and i['shopName'])      # sản phẩm đang có đủ hai mã
    iid, iid2, co = '99900000077', '99900000078', cu['canonicalId']

    def check(rows, tick=False):
        goto(a, '/panel/import'); a.locator('main [role=tab]').nth(3).click(); a.wait_for_timeout(700)
        f = tmp / f'{uuid.uuid4().hex}.csv'
        with f.open('w', encoding='utf-8-sig', newline='') as h:
            csv.writer(h).writerows([['brand', 'name', 'shop_name', 'item_id', 'canonical_id']] + [[cu['brand']['name'], f'{TAG} SP file {n}', cu['shopName'], i, c] for n, (i, c) in enumerate(rows, 1)])
        if tick:
            a.get_by_text(re.compile('Cập nhật sản phẩm (trùng cả Item ID|đã có (Item ID|canonical id) của dòng)')).last.click(); a.wait_for_timeout(400)
        a.locator('input[type=file]').first.set_input_files(str(f)); a.wait_for_timeout(700)
        a.get_by_role('button', name=re.compile('^Kiểm tra (file|tệp)')).click(); a.wait_for_timeout(3500)
        b, t = a.get_by_role('button', name=re.compile(r'^Nhập \d+')), one(main_text(a), 6000)
        t = t[t.find('Tạo shop chưa có trong danh sách', t.find('Tệp CSV')) + 33:]
        return b.count() > 0 and b.first.is_enabled(), t
    x, y = str(uuid.uuid4()), str(uuid.uuid4())
    iid0 = cu['shopeeItemId']
    lan = {                                              # tên: (các dòng, bật ô Cập nhật, phải ra)
        'cùng Item ID, khác canonical': ([(iid, x), (iid, y)], False, 'mới'),
        'cùng canonical, khác Item ID (trong file)': ([(iid, x), (iid2, x)], False, 'mới'),
        'cùng canonical, khác Item ID (với sản phẩm đã có)': ([(iid, co)], False, 'mới'),
        'cùng Item ID với sản phẩm đã có, khác canonical, bật ô Cập nhật': ([(iid0, x)], True, 'mới'),
        'trùng cả hai trong file': ([(iid, x), (iid, x)], False, 'chặn'),
        'trùng cả hai với sản phẩm đã có, không bật ô Cập nhật': ([(iid0, co)], False, 'chặn'),
        'trùng cả hai, bật ô Cập nhật': ([(iid0, co)], True, 'cập nhật'),
        'để trống mã, Item ID mới': ([(iid, '')], False, 'mới'),
        'để trống mã, Item ID đã có, bật ô Cập nhật': ([(iid0, '')], True, 'cập nhật')}
    sai = []
    for k, (rows, tick, want) in lan.items():
        on, t = check(rows, tick)
        got = 'chặn' if not on else 'cập nhật' if 'sẽ được cập nhật' in t else 'mới'
        print('CANON', k, '| phải ra:', want, '| web:', got, '|', t[:160])
        if got != want:
            sai.append(f'{k}: phải ra {want}, web ra {got}')
    a.unroute('**/api/v1/samples/import')
    R('AD-05.3', not sai, 'Trùng cả Item ID lẫn mã canonical mới là trùng (chốt lại 28/12/2026). '
      + (f'Đúng cả {len(lan)} trường hợp' if not sai else f'Đúng {len(lan) - len(sai)}/{len(lan)}. ' + '; '.join(sai)))


def trace():
    """AD-06, QK-05, QK-06 bước 3, PC-08 bước 3: lần theo một món đã đi lại nhiều."""
    a, f, l = P['admin'], P['quan_kho'], P['lucky']
    goto(a, '/panel/scans'); n = a.locator('tbody tr').count()
    last = one(a.locator('tbody tr').first.inner_text(), 90) if n else ''
    R('AD-06.1', None, f'Trang mở được, có {n} lượt quét cũ, mới nhất: {last}. Chưa có lượt quét của buổi nghiệm thu vì bước đó cần máy cầm tay')
    goto(a, '/panel/live-sessions'); t1 = 'Phiên live' in main_text(a); goto(a, '/panel/tags/waiting'); t2 = main_text(a)
    R('AD-06.2', None, f'Trang Phiên live {"mở được" if t1 else "KHÔNG mở được"}; Thẻ RFID ghi: {"không có thẻ nào đang chờ" if "Không có thẻ nào đang chờ" in t2 else one(t2, 120)}. Cần máy quét gửi thẻ thật mới thử được')
    code = flows.unit_codes(P['pic_phu'], status=None)[-1]
    goto(f, '/head/search', wait=2000)
    b = f.locator('main textarea, main input').first; b.fill(code); b.press('Enter'); f.wait_for_timeout(2500)
    t = main_text(f); s = re.search('Trong kho|Tại studio|Đã rời kho|Đang cho mượn|Chờ xuất kho|Thất lạc|Đã tiêu hủy', t)
    f.get_by_text('Xem đơn vị', exact=True).first.click(); f.wait_for_timeout(3000)
    t = main_text(f)
    R('QK-05.1', bool(s) and 'Kho Lucky' in t, f'Tra món …{code[-6:]}: trạng thái "{s.group(0) if s else "?"}", {"có" if "Kho Lucky" in t else "KHÔNG có"} nơi cất')
    i = t.upper().find('LỊCH SỬ THẺ'); sec = t[i:i + 2500]
    rows = re.findall(r'Đã [^\n]{5,90}', sec); who = re.findall(rf'\b({PIC_PHU}|LUCKY|{QUAN_KHO}|Admin)\b', sec); when = re.findall(r'\d+ thg \d+|\d+ (?:phút|giờ|ngày) trước', sec)
    R('QK-05.2', bool(rows and who and when), f'Lịch sử thẻ mới nhất: {one(sec[11:], 200)}')
    pg = re.search(r'Trang \d+/(\d+)', sec) or re.search(r'(\d+) sự kiện', sec)
    R('QK-06.3', None, f'Đọc được từng dòng, nhưng món đi lại nhiều thì phải lật trang ({pg.group(0) if pg else "không thấy số trang"}) và không có ô lọc (G10)')
    goto(f, '/head/stock', wait=2500)
    f.get_by_placeholder(re.compile('Tìm sản phẩm, mã thẻ')).fill(code); f.wait_for_timeout(2500)
    tb = f.locator('table').last.locator('tbody tr').all_inner_texts()
    R('QK-05.3', bool(tb) and all(code[-8:] in x or code[-6:] in x for x in tb), f'Lọc theo mã ra {len(tb)} dòng, đều của món này; mới nhất: {one(tb[0], 190) if tb else "trống"}')
    goto(f, '/panel/audit', wait=2500)
    blocked = '/head' in f.url
    R('QK-05.4', None if blocked else True, 'Mở được Nhật ký thao tác' if not blocked else 'Quản kho mở /panel/audit thì bị đưa về Tổng quan; menu cũng không có mục này, nên không đối chiếu được theo người')
    R('QK-07.2', None if blocked else True, 'Xem được' if not blocked else 'Bị đưa về Tổng quan, không xem được nhật ký thao tác')
    f.goto(BASE + '/head/search'); f.wait_for_timeout(1500)
    b = f.locator('main textarea, main input').first; b.fill(code); b.press('Enter'); f.wait_for_timeout(2500)
    f.get_by_text('Xem đơn vị', exact=True).first.click(); f.wait_for_timeout(3000); t = main_text(f)
    secs = [x for x in ('Khoản mượn', 'Xuất studio', 'Vận chuyển') if re.search(x + r'\s*\(?\d*', t)]
    R('QK-05.5', None if len(secs) < 3 else True, f'Trang món có các mục {", ".join(secs)}; ảnh và chữ ký của phiếu mượn xem ở UAT-PC-05 bước 4')


def rights():
    """PC-01 bước 3, PC-09 bước 2, PP-05 bước 5 và 7, PP-06 bước 1."""
    a, l, k = P['admin'], P['lucky'], P['pic_phu']
    l.goto(BASE + '/staff/samples/' + RIENG['mau_san_pham'] + ''); l.wait_for_timeout(3500); t = main_text(l)
    edit = [x for x in l.locator('main button, main a').all_inner_texts() if re.match('Sửa|Xoá|Xóa', x.strip())]
    sees = 'Snowy Region' in t
    R('PC-01.3', True if not sees else None, 'Bị chặn' if not sees else f'Vẫn xem được trang sản phẩm Kho Mit, {"có nút " + ", ".join(edit) if edit else "không có nút sửa, xoá"}. Tài liệu UAT ghi phải bị chặn; cần chốt chỉ xem có được không')
    goto(a, '/panel/shops', wait=2500); a.locator('main').get_by_role('button', name='Sửa').first.click(); a.wait_for_timeout(1200)
    d = dlg(a); d.locator('button').filter(has_text=re.compile(r'^\s*(MIN|MIT|LUCKY)\s*$')).first.click(force=True); a.wait_for_timeout(900)
    opts = [re.sub(r'\S+@\S+', '', one(x, 40)).strip() for x in a.locator('[role=option]').all_inner_texts()]; a.keyboard.press('Escape'); a.keyboard.press('Escape')
    goto(l, '/staff/mine/staff'); l.get_by_role('button', name=f'Thao tác cho {PIC_PHU}').click(); l.wait_for_timeout(600)
    menu = [x.strip() for x in l.locator('[role=menuitem]').all_inner_texts()]; l.keyboard.press('Escape')
    can = any('shop' in x.lower() for x in menu)
    R('PC-09.2', True, 'Không cần gán từng shop: PIC chính và PIC phụ quản lý chung mọi shop của PIC chính (chốt 16/12/2026)')
    goto(k, '/staff/mine/loans'); r = k.locator('tr').filter(has_text=flows.BORROWER)
    for i in (0, 1):
        r.nth(i).locator('[role=checkbox]').first.click()
    k.wait_for_timeout(500)
    x = k.locator('main').get_by_role('button', name=re.compile('^Xoá')); on = x.count() > 0 and x.first.is_enabled()
    R('PP-05.5', None if on else True, 'Chọn 2 phiếu thì nút Xoá ' + ('SÁNG, PIC phụ bấm được (không bấm thử). Tài liệu UAT ghi không có nút Xoá; cần chốt PIC phụ có được xoá phiếu không (PP-19)' if on else 'không bấm được'))
    goto(k, '/panel/scans'); out = '/panel/scans' not in k.url
    R('PP-05.7', True if out else None, 'Bị đưa về trang của mình, không xem được lượt quét' if out else 'Vẫn mở được; cần chốt PIC phụ có được xem không')
    goto(k, '/staff/stock', wait=2500); k.get_by_placeholder(re.compile('Tìm sản phẩm, mã thẻ')).fill(PIC_PHU); k.wait_for_timeout(2500)
    tb = k.locator('table').last.locator('tbody tr').all_inner_texts()
    R('PP-06.1', bool(tb) and all(PIC_PHU in x for x in tb), f'Gõ "PIC phụ" vào ô tìm: {len(tb)} dòng trang đầu, {"đều do PIC phụ làm" if all(PIC_PHU in x for x in tb) else "LẪN người khác"}; mới nhất: {one(tb[0], 160) if tb else "trống"}')


def tidy():
    """PP-06 bước 3: trả mọi món TEST-AUTO còn ở studio, thất lạc, đang mượn về kho (chỉ dòng ghi chú của harness)."""
    k, a = P['pic_phu'], P['admin']
    for code in flows.unit_codes(k, status='Thất lạc'):
        goto(k, '/staff/mine/units'); k.locator('tr').filter(has_text=code).first.locator('[role=checkbox]').first.click(); k.wait_for_timeout(500)
        k.get_by_role('button', name=re.compile('Báo đã tìm thấy')).first.click(); k.wait_for_timeout(1000); exit_flow._confirm(k)
        LOG.add('pic_phu', 'Báo đã tìm thấy', f'Món {code[-6:]}', '(đây là bước hoàn tác)')
    _reject()
    for _ in range(6):
        flows._loan_row(k)
        if not k.locator('tr').filter(has_text=flows.BORROWER).filter(has_text=re.compile('đang mượn')).count():
            break
        _return('pic_phu')
    for _ in range(8):
        st._tab(k, 'Đang ở studio')
        left = [m.group(0) for x in k.locator('tbody tr').filter(has_text=flows.PRODUCT).all_inner_texts() if (m := re.search(r'5346\d{16,}[0-9A-F]*', x))]
        if not left:
            break
        st.back(k, LOG, left[0])
    goto(a, '/panel/samples', wait=2500); a.locator('main input').first.fill(f'{TAG} SP file'); a.wait_for_timeout(2500)   # sản phẩm do bước nhập file tạo
    x = a.locator('main tbody tr').filter(has_text=f'{TAG} SP file')
    if x.count():
        for i in range(x.count()):
            x.nth(i).get_by_role('checkbox').first.click()
        a.wait_for_timeout(500)
        b = a.locator('main').get_by_role('button', name=re.compile(r'^(Xoá|Xóa)'))
        print('NÚT TRANG SẢN PHẨM:', [one(t, 30) for t in a.locator('main button').all_inner_texts() if t.strip()][:14])
        if b.count() and b.first.is_enabled():
            b.first.click(); a.wait_for_timeout(1200); print('HỘP XOÁ SP:', one(dlg(a).inner_text()))
            if dlg(a).get_by_role('checkbox').count():
                dlg(a).get_by_role('checkbox').first.click()
            dlg(a).get_by_role('button', name=re.compile('^(Xoá|Xóa)')).last.click(); a.wait_for_timeout(2500)
            LOG.add('admin', 'Xoá sản phẩm', f'Các {TAG} SP file', '(đây là bước hoàn tác)')
    st._tab(k, 'Đang ở studio'); n = k.locator('tbody tr').filter(has_text=re.compile('5346|RFID|EPC|Stu')).count()
    c = flows.counts(k)
    R('PP-06.3', n == 0 and c['o_studio'] is not None, f'Tab Đang ở studio còn {n} món của kho mình sau khi trả hết; Tồn kho: trong kho {c["trong_kho"]}, chưa về {c["o_studio"]}')
    print('TRẠNG THÁI CÒN LẠI:', {s: len(flows.unit_codes(k, status=s)) for s in ('Trong kho', 'Tại studio', 'Thất lạc', 'Đang cho mượn', 'Chờ xuất kho')})


ALL = dict(tidy=tidy, studio=studio, people=people, lists=lists, thresholds=thresholds, lost=lost, loan=loan, nosign=nosign, photo=photo, canon=canon, overdue=overdue, brand=brand, link=link, files=files, trace=trace, rights=rights)


def main(names):
    lock = AUTH.parent / 'staging.lock'
    if lock.exists() and time.time() - lock.stat().st_mtime < 3600:
        sys.exit('Đang có một lượt test staging khác chạy.')
    lock.write_text(str(os.getpid()))
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch(channel='msedge')
            for acc in ('admin', 'quan_kho', 'lucky', 'pic_phu'):
                P[acc] = b.new_context(storage_state=str(AUTH / f'{acc}.json'), viewport={'width': 1440, 'height': 1100}, accept_downloads=True).new_page()
                P[acc].set_default_timeout(15000)
            more_flows.VIEWER = P['admin']
            for n in names or [*ALL, 'tidy']:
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
        OUT.write_text(che(json.dumps(old, ensure_ascii=False, indent=1)), encoding='utf-8')
        for r in LOG.rows:
            print('GHI', r)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(sys.argv[1:])
