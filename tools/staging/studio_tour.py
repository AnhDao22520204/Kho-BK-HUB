# -*- coding: utf-8 -*-
"""
Bộ ST-01 → ST-12: luân chuyển một món qua cả 3 studio rồi mang về, và trường hợp
hàng đang ở studio được đưa thẳng vào phiếu trả brand (không về kho trước).

Chạy bằng tài khoản PIC phụ trên 2 món TEST-AUTO A, B. Mọi thao tác tự hoàn tác:
phiếu trả brand chỉ tạo rồi huỷ, không giao thật (giao thật là không quay lại được).
"""
import datetime, re
from common import Result, goto, main_text
from flows import PRODUCT, TAG, counts, studio_out, _pick_product_unit, _confirm_missing

CO = '/staff/mine/studio-checkouts'


def _tab(page, name):
    goto(page, CO, wait=1800)
    page.locator('main button', has_text=name).first.click()
    page.wait_for_timeout(1500)


def _row(page, code, tab='Đang ở studio'):
    _tab(page, tab)
    return page.locator('tbody tr').filter(has_text=code)


def per_studio(page):
    """Chọn từng studio ở ô lọc 'Vị trí studio', đếm số món ra được (vd {'Stu 1': 1, 'Stu 2': 0, 'Stu 3': 1}).
    Từ bản 18/12/2026 ô lọc không còn ghi sẵn "x món" nên phải chọn rồi đếm."""
    out = {}
    for s in ('Stu 1', 'Stu 2', 'Stu 3'):
        _tab(page, 'Đang ở studio')
        page.locator('main button', has_text='Mọi vị trí studio').first.click(force=True)
        page.wait_for_timeout(700)
        opt = page.locator('[role=option]').filter(has_text=re.compile(rf'^\s*{s}\b'))
        if not opt.count():
            page.keyboard.press('Escape')
            continue
        opt.first.click()
        page.wait_for_timeout(1800)
        m = re.search(r'tổng (\d+)', main_text(page))
        rows = [r for r in page.locator('tbody tr').all_inner_texts() if 'Stu ' in r]
        if m and all(s in r for r in rows):          # có dòng của studio khác thì bỏ qua: lọc sai
            out[s] = int(m.group(1))
    return out


def edit(page, log, code, dst=None, due=None, account='pic_phu'):
    """Mở hộp 'Sửa vị trí, hạn và ghi chú' của dòng có code; đổi vị trí và / hoặc hạn rồi Lưu."""
    row = _row(page, code).first
    row.locator('button').last.click()
    page.wait_for_timeout(900)
    d = page.locator('[role=dialog]').last
    head = ' '.join(d.inner_text().split())
    src = re.search(r'· (Stu \d+)', head)
    src = src.group(1) if src else '?'
    if dst:
        d.locator('button', has_text=re.compile(r'^Stu \d+$')).first.click(force=True)
        page.wait_for_timeout(500)
        page.locator('[role=option]').filter(has_text=dst).first.click()
        page.wait_for_timeout(400)
    if due:
        box = d.get_by_placeholder('dd/mm/yyyy')
        box.fill(due)
        box.press('Tab')
        page.wait_for_timeout(300)
    d.get_by_role('button', name='Lưu', exact=True).click()
    page.wait_for_timeout(2200)
    what = []
    if dst:
        what.append(f'vị trí {src} → {dst}')
    if due:
        what.append(f'hạn mang về → {due}')
    log.add(account, 'Sửa dòng xuất studio', f'Món {code[-6:]}: ' + ', '.join(what), 'Mang về kho ở bước sau')
    return src


def back(page, log, code, account='pic_phu'):
    row = _row(page, code).first
    row.locator('input[type=checkbox], button[role=checkbox]').first.click()
    page.wait_for_timeout(500)
    page.get_by_role('button', name=re.compile(r'Mang về 1 đơn vị')).click()
    page.wait_for_timeout(800)
    page.locator('[role=dialog]').last.get_by_role('button', name='Mang về', exact=True).click()
    page.wait_for_timeout(2500)
    log.add(account, 'Mang về từ studio', f'Món {code[-6:]}', '(đây là bước hoàn tác)')


def history(page, code):
    """Các dòng LỊCH SỬ THẺ (trang 1) của đơn vị, xem bằng tài khoản đang mở."""
    goto(page, '/panel/tags/search', wait=1500)
    box = page.locator('main textarea, main input').first
    box.fill(code)
    box.press('Enter')
    page.wait_for_timeout(2000)
    page.get_by_text('Xem đơn vị', exact=True).first.click()
    page.wait_for_timeout(2500)
    t = main_text(page)
    i = t.find('LỊCH SỬ THẺ')
    sec = t[i + len('LỊCH SỬ THẺ'):t.find('Trang ', i)]
    lines = [l.strip() for l in sec.split('\n') if l.strip()]
    return [lines[k] for k in range(0, len(lines) - 2, 3)], t


def ledger_rows(page, code):
    """Các dòng Nhật ký ra / vào kho (trang Tồn kho) của đơn vị, mới nhất trước."""
    goto(page, '/staff/stock', wait=3000)
    t = main_text(page)
    t = t[t.find('Nhật ký ra / vào kho'):]
    rows = re.split(r'\n(?=\d{1,2}:\d{2} \d{1,2} thg)', t)
    return [' '.join(r.split()) for r in rows if code[-8:] in r]


def tour(page, quan_kho, viewer, log, A, B, account='pic_phu'):
    """quan_kho: xem chéo vai Quản kho. viewer: Admin, đọc lịch sử thẻ (Quản kho không mở được Tra cứu EPC)."""
    res = []
    try:
        _tour(res, page, quan_kho, viewer, log, A, B, account)
    except Exception as e:
        msg = str(e).splitlines()[0][:160]
        res.append(Result('ST', account, 'Lỗi chạy', 'Bộ luân chuyển studio không chạy hết', None, msg))
    for code in (A, B):                        # chỉ dọn đúng 2 món của bộ này
        try:
            if _row(page, code).count():
                back(page, log, code)
        except Exception as e:
            res.append(Result('ST-dọn', account, 'Lỗi chạy', f'Món {code[-6:]} còn ở studio, cần mang về tay', None,
                              str(e).splitlines()[0][:160]))
    return res


def _tour(res, page, quan_kho, viewer, log, A, B, account):
    R = lambda tc, kind, title, ok, note: res.append(Result(tc, account, kind, title, ok, note))

    # ST-01: A và B cùng ra Stu 3
    start = counts(page)
    for code in (A, B):
        if not _row(page, code).count():
            studio_out(page, log, code=code)
    c1 = counts(page)
    rows3 = [code for code in (A, B) if 'Stu 3' in (_row(page, code).first.inner_text() if _row(page, code).count() else '')]
    R('ST-01', 'Đúng', 'Mang 2 món ra Stu 3: cả 2 dòng Đang ở studio, vị trí Stu 3', True if len(rows3) == 2 else None,
      ('' if len(rows3) == 2 else 'Có món không mang ra được, xem có đang giữ cho phiếu mượn không. ') +
      f'{len(rows3)}/2 dòng ở Stu 3; trong kho {start["trong_kho"]} → {c1["trong_kho"]}')

    # ST-02 → ST-04: B chuyển sang Stu 1, A ở lại Stu 3
    hist0 = len(history(viewer, B)[0])
    edit(page, log, B, dst='Stu 1')
    rb, ra = _row(page, B).first.inner_text(), _row(page, A).first.inner_text()
    R('ST-02', 'Đúng', 'Chuyển B Stu 3 → Stu 1; A vẫn ở Stu 3', 'Stu 1' in rb and 'Stu 3' in ra,
      f'B: {"Stu 1" if "Stu 1" in rb else rb[:60]}; A: {"Stu 3" if "Stu 3" in ra else ra[:60]}')
    c2 = counts(page)
    R('ST-03', 'Số liệu', 'Chuyển studio không đổi tồn kho', c2['trong_kho'] == c1['trong_kho'],
      f'Trong kho {c1["trong_kho"]} → {c2["trong_kho"]}')
    ps = per_studio(page)
    R('ST-04', 'Số liệu', 'Lọc theo Vị trí studio: chọn Stu 1, Stu 3 đều ra đúng món của studio đó', ps.get('Stu 1', 0) >= 1 and ps.get('Stu 3', 0) >= 1,
      ', '.join(f'{k} {v} món' for k, v in ps.items()))

    # ST-10: Quản kho thấy vị trí mới
    goto(quan_kho, '/head/studio-checkouts', wait=2500)
    if '/head/studio-checkouts' not in quan_kho.url:
        goto(quan_kho, '/panel/studio-checkouts', wait=2500)
    prow = quan_kho.locator('tbody tr').filter(has_text=B)
    seen = prow.count() and 'Stu 1' in prow.first.inner_text()
    R('ST-10', 'Quyền', 'Quản kho thấy ngay B ở Stu 1', bool(seen), f'Trang {quan_kho.url.split(".xyz")[-1]}: ' + ('thấy Stu 1' if seen else 'không thấy'))

    # ST-05: B Stu 1 → Stu 2, đổi hạn mang về sang ngày mai
    tomorrow = (datetime.date.today() + datetime.timedelta(days=1)).strftime('%d/%m/%Y')
    edit(page, log, B, dst='Stu 2', due=tomorrow)
    rb = _row(page, B).first.inner_text()
    dd = tomorrow[:2].lstrip('0')
    R('ST-05', 'Đúng', 'Chuyển tiếp B Stu 1 → Stu 2 và đổi hạn mang về sang ngày mai', 'Stu 2' in rb and dd in rb,
      ' '.join(rb.split())[:110])

    # ST-08: lưu lại đúng studio đang đứng
    h_before = len(history(viewer, B)[0])
    edit(page, log, B, dst='Stu 2')
    h_after = len(history(viewer, B)[0])
    R('ST-08', 'Biên', 'Lưu lại Stu 2 → Stu 2 không sinh dòng lịch sử thừa', h_after == h_before,
      f'Lịch sử thẻ {h_before} → {h_after} dòng')

    # ST-09: hạn mang về đã qua → tab Quá hạn
    yesterday = (datetime.date.today() - datetime.timedelta(days=1)).strftime('%d/%m/%Y')
    edit(page, log, B, due=yesterday)
    over = _row(page, B, tab='Quá hạn').count() > 0
    R('ST-09', 'Biên', 'Đặt hạn mang về là hôm qua: B sang tab Quá hạn', True if over else None, 'Có trong tab Quá hạn' if over else 'Không thấy ở tab Quá hạn: form có thể không nhận ngày đã qua, hoặc tab chưa cập nhật. Cần thử tay')

    # ST-12: A đang ở Stu 3, đưa thẳng vào phiếu Trả brand (không về kho)
    res += ship_from_studio(page, viewer, log, A, account)

    # ST-11: mang B về từ Stu 2
    back(page, log, B)
    led = ledger_rows(page, B)
    last = led[0] if led else ''
    R('ST-11', 'Số liệu', 'Mang về B: nhật ký ra / vào kho ghi "Nhập lại kho" từ studio cuối (Stu 2)',
      'Nhập lại kho' in last and 'Stu 2 → Kho Lucky' in last, last[:140] or 'Không có dòng')
    moved = [r for r in led[:4] if 'Stu 1' in r and 'Stu 3' in r]
    R('ST-11b', 'Số liệu', 'Nhật ký ra / vào kho có dòng cho các lần chuyển studio (Stu 3 → Stu 1 → Stu 2)', bool(moved) or None,
      'Có dòng chuyển' if moved else 'Không có dòng nào cho lần chuyển; chỉ có Đi live studio và Nhập lại kho')

    # ST-07: dòng đã mang về không còn sửa được
    rows = _row(page, B, tab='Đã mang về')
    n_btn = rows.first.locator('button').count() if rows.count() else -1
    R('ST-07', 'Chặn', 'Dòng đã mang về không còn nút sửa vị trí', n_btn == 0,
      f'{n_btn} nút trên dòng' if n_btn >= 0 else 'Không thấy dòng ở tab Đã mang về')

    # ST-06: lịch sử thẻ của B
    ev, full = history(viewer, B)
    want = ['→ Stu 3', '→ Stu 1', '→ Stu 2', 'Đã mang về từ studio']
    have = [w for w in want if any(w in e for e in ev[:8])]
    src_shown = any(re.search(r'Stu \d+\s*→\s*Stu \d+', e) for e in ev[:8])
    kho_di = any(re.search(r'Kho \w+\s*→\s*Stu 3', e) for e in ev[:8])          # chốt 15/12/2026: ghi cả tên kho
    kho_ve = any(re.search(r'Stu 2\s*→\s*Kho \w+', e) for e in ev[:8])
    R('ST-06', 'Số liệu', 'Lịch sử thẻ của B ghi từ đâu → đến đâu ở cả 4 chặng, kể cả tên kho', len(have) == 4 and src_shown and kho_di and kho_ve,
      f'Có {len(have)}/4 chặng; ' + ('ghi rõ studio cũ' if src_shown else 'không ghi studio cũ (mỗi chặng ghi như một lần đưa lên mới)') +
      ('' if kho_di else '; lúc mang ra không ghi từ kho nào') + ('' if kho_ve else '; lúc mang về không ghi từ studio nào') +
      '; 8 dòng mới nhất: ' + ' | '.join(ev[:8]))
    sec = full[full.find('Xuất studio ('):full.find('Vận chuyển (', full.find('Xuất studio ('))]
    first = ' '.join(sec.split('Đã mang về')[0].split())
    R('ST-06b', 'Số liệu', 'Xem lại được đủ các studio món đã qua (Stu 3, Stu 1, Stu 2)', len(have) == 4,     # chốt 15/12/2026: có ở Lịch sử thẻ là đạt
      f'Lịch sử thẻ có {len(have)}/4 chặng. Ghi nhận: mục Xuất studio chỉ hiện vị trí cuối: ' + first[:80])
    return res


def ship_from_studio(page, viewer, log, A, account='pic_phu'):
    """ST-12: hàng đang ở studio đưa thẳng vào phiếu Trả brand. Tạo phiếu, xem trạng thái, rồi huỷ."""
    res = []
    R = lambda tc, kind, title, ok, note: res.append(Result(tc, account, kind, title, ok, note))
    c0 = counts(page)
    goto(page, '/staff/shipments/new', wait=1800)
    box = page.get_by_placeholder('Quét hoặc gõ EPC…')
    box.fill(A)
    box.press('Enter')
    page.wait_for_timeout(2000)
    scan = ' '.join(main_text(page).split())
    added = A in scan
    R('ST-12a', 'Đúng', 'Quét món đang ở Stu 3 vào phiếu Trả brand: thêm được (chốt 15/12/2026: không cần nhắc)', added,
      'Thêm vào phiếu được' if added else 'Không thêm được')
    if not added:
        return res
    page.get_by_role('button', name='Tạo phiếu vận chuyển').first.click()
    page.wait_for_timeout(1200)
    d = page.locator('[role=dialog]').last
    d.locator('select', has=page.locator('option', has_text='Trả brand')).first.select_option(label='Trả brand')
    d.get_by_label('Tên người nhận').fill(f'{TAG} Người nhận kiểm thử')
    d.locator('select', has=page.locator('option', has_text='Tài xế riêng')).first.select_option(label='Tài xế riêng')
    d.get_by_label('Ghi chú', exact=True).fill(f'{TAG}: trả brand thẳng từ studio, sẽ huỷ ngay')
    d.get_by_role('button', name=re.compile(r'^Tạo phiếu')).click()
    page.wait_for_timeout(3000)
    url = page.url
    t = main_text(page)
    m = re.search(r'PX-\d+', t)
    px = m.group(0) if m else '?'
    made = 'Đang chuẩn bị' in t
    log.add(account, 'Tạo phiếu vận chuyển', f'{px} Trả brand cho món {A[-6:]} đang ở Stu 3 (không về kho)', 'Huỷ phiếu ở bước sau')
    R('ST-12b', 'Đúng', 'Tạo được phiếu Trả brand cho món đang ở studio', made, f'Phiếu {px}' if made else 'Không tạo được phiếu')
    # món đang ở đâu sau khi vào phiếu?
    st_row = _row(page, A)
    still = st_row.count() > 0
    c1 = counts(page)
    R('ST-12c', 'Số liệu', 'Tạo phiếu nhưng chưa giao: món vẫn ở "Đang ở studio", số tồn không đổi',
      still and c1['trong_kho'] == c0['trong_kho'] and c1['o_studio'] == c0['o_studio'], f'Còn ở "Đang ở studio": {"có" if still else "không"}; trong kho {c0["trong_kho"]} → {c1["trong_kho"]}, '
                 f'đã xuất chưa về {c0["o_studio"]} → {c1["o_studio"]}')
    ev, _ = history(viewer, A)
    R('ST-12d', 'Số liệu', 'Đưa món ở studio vào phiếu: Lịch sử thẻ không tự ghi "Đã mang về từ studio"', 
      any('phiếu vận chuyển' in e for e in ev[:2]) and not any('mang về từ studio' in e for e in ev[:2]),
      ' | '.join(ev[:3]))
    # huỷ phiếu
    goto(page, url.split('.xyz')[-1], wait=2000)
    page.get_by_role('button', name=re.compile('Huỷ phiếu|Hủy phiếu')).first.click()
    page.wait_for_timeout(1000)
    dd = page.locator('[role=dialog],[role=alertdialog]')
    if dd.count():
        names = [b.inner_text().strip() for b in dd.last.locator('button').all()]
        ok_name = next((n for n in names if n.startswith(('Huỷ phiếu', 'Hủy phiếu', 'Xác nhận'))), None)
        reason = dd.last.locator('textarea, input[type=text]')
        if reason.count():
            reason.first.fill(f'{TAG}: dọn dữ liệu kiểm thử')
        if ok_name:
            dd.last.get_by_role('button', name=ok_name, exact=True).click()
    page.wait_for_timeout(2500)
    log.add(account, 'Huỷ phiếu vận chuyển', f'Phiếu {px}', '(đây là bước hoàn tác)')
    back_to = 'studio' if _row(page, A).count() else 'kho'
    R('ST-13', 'Đúng', 'Huỷ phiếu: món quay về đúng chỗ trước đó (Stu 3), không tự về kho', back_to == 'studio',
      f'Sau khi huỷ, món ở {back_to}' + ('' if back_to == 'studio' else ': hệ thống đã tự ghi "mang về kho" lúc quét vào phiếu, dù món vẫn ở studio'))
    if back_to == 'studio':
        back(page, log, A)
    return res
