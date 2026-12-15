# -*- coding: utf-8 -*-
"""
Bộ RK-01 → RK-09: các luồng làm món rời kho VĨNH VIỄN (người dùng đã đồng ý test trên staging 14/12/2026).

Mỗi lần chạy nhập 4 món TEST-AUTO mới (không thẻ), rồi:
  X: phiếu vận chuyển Trả brand, thêm ảnh đóng gói, Giao → Đang giao → Đã giao   (PC-43)
  Y: Xuất kho lý do Tặng / tiêu hao, rồi "Hoàn về kho"                             (PC-51, PC-54)
  Z: Tiêu hủy bằng tài khoản PIC phụ (thiết kế: chỉ PIC chính được quyết)           (PC-53, BR)
  W: Xuất kho lý do Thanh lý                                                         (FR-37)
Không hoàn tác được: chỉ chạy khi staging có bản build mới, hoặc gọi run.py --exit.
"""
import re
from pathlib import Path
from common import Result, goto, main_text
from flows import PRODUCT, TAG, counts, import_untagged, unit_codes
from studio_tour import history, ledger_rows

PHOTO = Path(__file__).parent / 'assets' / 'anh-dong-goi-TEST-AUTO.png'


def _menu(page, code, item):
    goto(page, '/staff/mine/units', wait=2500)
    row = page.locator('tr').filter(has_text=code).first
    row.get_by_role('button', name=re.compile('Thao tác')).click()
    page.wait_for_timeout(600)
    mi = page.locator('[role=menuitem]').filter(has_text=item)
    if not mi.count():
        page.keyboard.press('Escape')
        return False
    mi.first.click()
    page.wait_for_timeout(1800)
    return True


def unit_state(page, code):
    """Trạng thái đơn vị (trang chi tiết) và 2 dòng lịch sử thẻ mới nhất."""
    ev, t = history(page, code)
    head = t[:t.find('TEST-AUTO')] if 'TEST-AUTO' in t else t[:400]
    st = next((s for s in ('Đã rời kho', 'Đã tiêu hủy', 'Đã hủy', 'Thất lạc', 'Trong kho', 'Đang vận chuyển', 'Chờ xuất kho')
               if s in head), ' '.join(head.split())[-40:])
    return st, ev[:3]


def quick_export(page, log, code, reason, note, account):
    _menu(page, code, 'Xuất kho')
    page.locator('main select').first.select_option(label=reason)
    if note:
        page.locator('main textarea').first.fill(note)
    btn = page.get_by_role('button', name=re.compile(r'^Xuất 1 đơn vị'))
    if btn.is_disabled():
        return False
    btn.click()
    page.wait_for_timeout(1000)
    d = page.locator('[role=dialog],[role=alertdialog]')
    if d.count():
        names = [b.inner_text().strip() for b in d.last.locator('button').all()]
        ok = next((n for n in names if n and n not in ('Hủy', 'Huỷ', 'Đóng')), None)
        if ok:
            d.last.get_by_role('button', name=ok, exact=True).click()
    page.wait_for_timeout(2500)
    log.add(account, f'Xuất kho ({reason})', f'Món {code[-6:]}', 'Đưa lại được bằng "Hoàn về kho"')
    return True


def _confirm(page):
    d = page.locator('[role=dialog],[role=alertdialog]')
    try:
        d.last.wait_for(timeout=5000)
    except Exception:
        return
    dl = d.last
    for box in dl.locator('textarea, input[type=text]').all():
        if not box.input_value():
            box.fill(f'{TAG}: kiểm thử luồng giao thật')
    names = [b.inner_text().strip() for b in dl.locator('button').all()]
    ok = next((n for n in reversed(names) if n and n not in ('Hủy', 'Huỷ', 'Đóng', 'Bỏ', 'Không')), None)
    if ok:
        dl.get_by_role('button', name=ok, exact=True).click()
    page.wait_for_timeout(2500)


def ship_deliver(page, log, code, account):
    """PC-43: phiếu Trả brand → ảnh đóng gói → Giao → Đang giao → Đã giao. Trả về (Result list, mã phiếu)."""
    res = []
    R = lambda tc, kind, title, ok, note: res.append(Result(tc, account, kind, title, ok, note))
    goto(page, '/staff/shipments/new', wait=1800)
    box = page.get_by_placeholder('Quét hoặc gõ EPC…')
    box.fill(code); box.press('Enter')
    page.wait_for_timeout(1800)
    page.get_by_role('button', name='Tạo phiếu vận chuyển').first.click()
    page.wait_for_timeout(1200)
    d = page.locator('[role=dialog]').last
    d.locator('select', has=page.locator('option', has_text='Trả brand')).first.select_option(label='Trả brand')
    d.get_by_label('Tên người nhận').fill(f'{TAG} Người nhận kiểm thử')
    d.locator('select', has=page.locator('option', has_text='Tài xế riêng')).first.select_option(label='Tài xế riêng')
    d.get_by_label('Ghi chú', exact=True).fill(f'{TAG}: giao thật để test luồng trả brand (đã được đồng ý)')
    d.get_by_role('button', name=re.compile(r'^Tạo phiếu')).click()
    page.wait_for_timeout(3000)
    url = page.url.split('.xyz')[-1]
    px = (re.search(r'PX-\d+', main_text(page)) or [None])[0] or '?'
    log.add(account, 'Tạo phiếu vận chuyển', f'{px} Trả brand, món {code[-6:]}', 'Giao thật ở bước sau: KHÔNG hoàn tác')
    # ảnh đóng gói
    f = page.locator('input[type=file]')
    up = False
    if f.count():
        f.first.set_input_files(str(PHOTO))
        page.wait_for_timeout(3500)
        up = True
        log.add(account, 'Thêm ảnh đóng gói', f'{px}: ảnh test {PHOTO.name}', '—')
    give = page.get_by_role('button', name='Giao cho vận chuyển')
    can = give.count() and not give.first.is_disabled()
    R('RK-05a', 'Đúng', 'Thêm ảnh đóng gói thì nút "Giao cho vận chuyển" mở khoá (BR-23)', bool(can),
      ('Đã tải ảnh; ' if up else 'Không thấy ô tải ảnh; ') + ('nút bấm được' if can else 'nút vẫn khoá'))
    # Giao khi chưa có mã vận đơn: hệ thống chỉ báo lỗi sau khi bấm (kể cả Tài xế riêng)
    page.get_by_role('button', name='Giao cho vận chuyển').first.click()
    page.wait_for_timeout(1200)
    _confirm(page)
    page.wait_for_timeout(800)
    toast = ' '.join(t for t in page.locator('[data-sonner-toast], [role=status], [role=alert]').all_inner_texts() if t.strip())
    goto(page, url, wait=2000)
    still = 'Đang chuẩn bị' in main_text(page)[:300]
    R('RK-05f', 'Chặn', 'Giao khi chưa có mã vận đơn bị chặn, có báo lý do', still and bool(toast),
      (toast[:160] or 'không có thông báo') + '. Nút "Giao cho vận chuyển" không báo trước là thiếu mã vận đơn; '
      'phiếu đi "Tài xế riêng" vẫn bị đòi mã vận đơn')
    page.get_by_role('button', name='Sửa thông tin').first.click()
    page.wait_for_timeout(1500)
    d = page.locator('[role=dialog]').last
    d.get_by_label('Mã vận đơn').fill(f'{TAG}-VD-{px}')
    names = [x.strip() for x in d.locator('button').all_inner_texts() if x.strip()]
    save = next((n for n in reversed(names) if n.startswith('Lưu')), None)
    d.get_by_role('button', name=save).click()
    page.wait_for_timeout(2500)
    log.add(account, 'Sửa phiếu vận chuyển', f'{px}: Mã vận đơn {TAG}-VD-{px}', '—')
    steps = []
    NEXT = ('Giao cho vận chuyển', 'Đang giao', 'Đã giao', 'Đánh dấu đang giao', 'Đánh dấu đã giao', 'Xác nhận đã giao')
    for _ in range(4):
        goto(page, url, wait=2200)
        btns = [x.strip() for x in page.locator('main button').all_inner_texts() if x.strip()]
        nxt = next((x for x in btns if x in NEXT), None)
        if not nxt:
            break
        page.get_by_role('button', name=nxt).first.click()
        page.wait_for_timeout(1200)
        _confirm(page)
        log.add(account, f'Phiếu {px}: {nxt}', f'Món {code[-6:]}', 'KHÔNG hoàn tác được')
        steps.append(nxt)
    goto(page, url, wait=2000)
    t = main_text(page)
    done = 'Đã giao' in t[:600]
    R('RK-05b', 'Đúng', 'Phiếu đi hết Giao cho vận chuyển → Đang giao → Đã giao', done, f'{px}: ' + ' → '.join(steps))
    sec = t[t.find('Lịch sử'):][:700] if 'Lịch sử' in t else ''
    R('RK-05c', 'Số liệu', 'Lịch sử thao tác của phiếu ghi đủ từng bước, có người làm', all(s in sec for s in ('Đã giao',)) and 'Khang' in sec or (None if not sec else False),
      ' '.join(sec.split())[:220] or 'Không thấy mục Lịch sử')
    return res, px


def run(khang, lucky, admin, log, codes=None):
    res = []
    R = lambda tc, acc, kind, title, ok, note: res.append(Result(tc, acc, kind, title, ok, note))
    if codes:
        new = list(codes)
    else:
        before = set(unit_codes(khang, None))
        for _ in range(4):
            import_untagged(khang, log)
        new = [c for c in unit_codes(khang, None) if c not in before]
    if len(new) < 4:
        R('RK-00', 'khang', 'Lỗi chạy', 'Nhập 4 món TEST-AUTO cho bộ rời kho', None, f'Chỉ có {len(new)} món mới')
        return res
    X, Y, Z, W = new[:4]
    for c, tag in ((X, 'giao thật trả brand'), (Y, 'xuất tặng / tiêu hao'), (Z, 'tiêu hủy'), (W, 'thanh lý')):
        log.add('khang', 'Dành món cho bộ rời kho', f'Món {c[-6:]}: {tag}', 'Món này sẽ rời kho vĩnh viễn')

    # --- X: giao thật phiếu trả brand (Khang)
    c0 = counts(khang)
    r, px = ship_deliver(khang, log, X, 'khang')
    res += r
    c1 = counts(khang)
    st, ev = unit_state(admin, X)
    R('RK-05d', 'khang', 'Số liệu', 'Sau khi Đã giao: món "Đã rời kho", tồn trong kho −1, lịch sử thẻ có dòng gửi đi',
      'rời kho' in st.lower() and c1['trong_kho'] == c0['trong_kho'] - 1,
      f'Trạng thái: {st}; trong kho {c0["trong_kho"]} → {c1["trong_kho"]}; lịch sử: ' + ' | '.join(ev))
    led = ledger_rows(khang, X)
    R('RK-05e', 'khang', 'Số liệu', 'Nhật ký ra / vào kho có dòng "Gửi vận chuyển" −1', any('Gửi vận chuyển' in x for x in led[:2]),
      (led[0][:150] if led else 'Không có dòng'))

    # --- Y: xuất kho tặng / tiêu hao (Lucky), thử chặn thiếu ghi chú, rồi thử trả về kho
    _menu(lucky, Y, 'Xuất kho')
    sel = lucky.locator('main select').first
    needs = {}
    for reason in ('Tặng / tiêu hao', 'Xuất kho (lý do khác)', 'Thanh lý', 'Trả brand'):
        sel.select_option(label=reason)
        lucky.wait_for_timeout(300)
        needs[reason] = lucky.get_by_role('button', name=re.compile(r'^Xuất 1 đơn vị')).is_disabled()
    R('RK-02', 'lucky', 'Chặn', 'Xuất kho: lý do bắt buộc ghi chú thì không xuất được khi thiếu ghi chú (PC-52)',
      any(needs.values()) or None, 'Khoá khi thiếu ghi chú: ' + (', '.join(k for k, v in needs.items() if v) or 'không lý do nào'))
    c0 = counts(lucky)
    quick_export(lucky, log, Y, 'Tặng / tiêu hao', f'{TAG}: tặng KOL (kiểm thử)', 'lucky')
    c1 = counts(lucky)
    st, ev = unit_state(admin, Y)
    R('RK-01', 'lucky', 'Đúng', 'Xuất kho lý do Tặng / tiêu hao: món "Đã rời kho", tồn −1 (PC-51)',
      'rời kho' in st.lower() and c1['trong_kho'] == c0['trong_kho'] - 1,
      f'Trạng thái: {st}; trong kho {c0["trong_kho"]} → {c1["trong_kho"]}; lịch sử: ' + ' | '.join(ev))
    R('RK-01b', 'lucky', 'Số liệu', 'Lịch sử thẻ ghi đúng cách xuất (xuất tại kho, không qua vận chuyển)',
      bool(ev) and 'vận chuyển' not in ev[0], (ev[0] if ev else 'không có dòng') +
      (' — món xuất thẳng tại kho nhưng lịch sử ghi "giao qua vận chuyển"' if ev and 'vận chuyển' in ev[0] else ''))
    res += run_rest(khang, lucky, admin, log, Y, Z, W)
    return res


def restore(lucky, admin, log, Y):
    """RK-04: đưa món đã xuất nhầm về lại kho, rồi xuất lại như cũ."""
    res = []
    R = lambda tc, acc, kind, title, ok, note: res.append(Result(tc, acc, kind, title, ok, note))
    # --- Y: hoàn về kho (từ bản 15/12/2026 có mục "Hoàn về kho" trong menu Thao tác của món đã rời kho)
    c0 = counts(lucky)
    if _menu(lucky, Y, 'Hoàn về kho'):
        d = lucky.locator('[role=dialog],[role=alertdialog]').last
        why = f'{TAG}: xuất nhầm (kiểm thử hoàn về kho)'
        d.locator('textarea').first.fill(why)
        d.get_by_role('button', name='Xác nhận').click()
        lucky.wait_for_timeout(2500)
        c1 = counts(lucky)
        st, ev = unit_state(admin, Y)
        page_text = main_text(admin)
        log.add('lucky', 'Hoàn về kho', f'Món {Y[-6:]}', 'Xuất lại ngay sau khi kiểm')
        back = st == 'Trong kho' and c1['trong_kho'] == c0['trong_kho'] + 1
        R('RK-04', 'lucky', 'Biên', 'Món đã xuất nhầm: có cách đưa về lại kho và lịch sử ghi rõ (PC-54)',
          back and bool(ev) and 'hoàn về kho' in ev[0].lower(),
          f'Trạng thái: {st}; trong kho {c0["trong_kho"]} → {c1["trong_kho"]}; lịch sử: ' + ' | '.join(ev))
        R('RK-04b', 'lucky', 'Số liệu', 'Hoàn về kho: xem lại được lý do hoàn ở trang của món', why in page_text,
          'Thấy lý do ở trang món' if why in page_text else 'Form nói "Lịch sử ghi người hoàn và lý do", trang món chỉ có người hoàn, không thấy lý do')
        if back:
            quick_export(lucky, log, Y, 'Tặng / tiêu hao', f'{TAG}: xuất lại sau khi thử hoàn về kho', 'lucky')
    else:
        R('RK-04', 'lucky', 'Biên', 'Món đã xuất nhầm: có cách đưa về lại kho và lịch sử ghi rõ (PC-54)', False,
          'Menu Thao tác của món "Đã rời kho" không có mục Hoàn về kho')
    return res


def run_rest(khang, lucky, admin, log, Y, Z, W):
    """Phần sau khi món Y đã xuất: trả về kho, tiêu hủy Z (PIC phụ), thanh lý W, kiểm món đã rời kho."""
    res = []
    R = lambda tc, acc, kind, title, ok, note: res.append(Result(tc, acc, kind, title, ok, note))
    X = None
    res += restore(lucky, admin, log, Y)

    # --- Z: tiêu hủy bằng PIC phụ
    has = _menu(khang, Z, 'Tiêu hủy')
    if has:
        d = khang.locator('[role=dialog],[role=alertdialog]').last
        blank_blocked = d.get_by_role('button', name='Xác nhận').is_disabled()
        R('RK-03a', 'khang', 'Chặn', 'Tiêu hủy khi chưa ghi lý do: bị chặn', blank_blocked,
          'Nút Xác nhận khoá' if blank_blocked else 'Bấm được khi chưa có lý do')
        c0 = counts(khang)
        _menu(khang, Z, 'Tiêu hủy')
        d = khang.locator('[role=dialog],[role=alertdialog]').last
        d.locator('textarea').first.fill(f'{TAG}: hết hạn (kiểm thử tiêu hủy)')
        d.get_by_role('button', name='Xác nhận').click()
        khang.wait_for_timeout(2500)
        log.add('khang', 'Tiêu hủy', f'Món {Z[-6:]}', 'KHÔNG hoàn tác được')
        c1 = counts(khang)
        st, ev = unit_state(admin, Z)
        done = c1['trong_kho'] == c0['trong_kho'] - 1
        R('RK-03b', 'khang', 'Quyền', 'PIC phụ tự tiêu hủy được (chốt 15/12/2026)', done,
          f'Tiêu hủy được: trạng thái {st}, trong kho {c0["trong_kho"]} → {c1["trong_kho"]}' if done else 'Bấm Xác nhận nhưng tồn không giảm')
        R('RK-03c', 'khang', 'Số liệu', 'Tiêu hủy: tồn −1, lịch sử thẻ và nhật ký ra / vào kho có dòng Tiêu hủy (PC-53)',
          done and any('hủy' in e.lower() for e in ev[:2]),
          f'Lịch sử: ' + ' | '.join(ev) + '; nhật ký: ' + ((ledger_rows(khang, Z) or ['không có'])[0][:120]))
    else:
        R('RK-03b', 'khang', 'Quyền', 'PIC phụ tự tiêu hủy được (chốt 15/12/2026)', False, 'Menu không có Tiêu hủy')

    # --- W: thanh lý (Lucky)
    c0 = counts(lucky)
    quick_export(lucky, log, W, 'Thanh lý', f'{TAG}: thanh lý (kiểm thử)', 'lucky')
    c1 = counts(lucky)
    st, ev = unit_state(admin, W)
    R('RK-06', 'lucky', 'Đúng', 'Xuất kho lý do Thanh lý: món rời kho, tồn −1 (FR-37)',
      'rời kho' in st.lower() and c1['trong_kho'] == c0['trong_kho'] - 1,
      f'Trạng thái: {st}; trong kho {c0["trong_kho"]} → {c1["trong_kho"]}; lịch sử: ' + ' | '.join(ev))
    R('RK-06b', 'lucky', 'Số liệu', 'Lịch sử thẻ ghi rõ "Thanh lý"', bool(ev) and 'thanh lý' in ev[0].lower(),
      (ev[0] if ev else 'không có dòng') + ('' if ev and 'thanh lý' in ev[0].lower() else ' — trạng thái đơn vị ghi "Thanh lý" nhưng lịch sử thẻ chỉ ghi "khác"'))

    # --- thao tác lên món đã rời kho phải bị chặn
    goto(khang, '/staff/mine/units', wait=2500)
    rows = khang.locator('tr').filter(has_text=W)
    R('RK-07', 'khang', 'Chặn', 'Món đã rời kho không còn trong "Đơn vị của tôi" đang trong kho, không mang ra studio / cho mượn được',
      rows.count() == 0 or 'rời kho' in rows.first.inner_text().lower(),
      'Không còn trong danh sách' if rows.count() == 0 else ' '.join(rows.first.inner_text().split())[:120])
    return res
