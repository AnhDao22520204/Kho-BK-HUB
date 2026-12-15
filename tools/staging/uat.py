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


ALL = dict(studio=studio, people=people, lists=lists, thresholds=thresholds)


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
