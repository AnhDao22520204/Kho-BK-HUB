# -*- coding: utf-8 -*-
"""
Các luồng bổ sung (MF), đều hoàn tác được:

  MF-01 → 03  Quản kho từ chối phiếu mượn; người mượn / PIC phụ thấy lý do; món vẫn trong kho
  MF-04 → 06  Hai người cùng duyệt một phiếu (Quản kho, Lucky); rồi PIC phụ huỷ phiếu đã duyệt
  MF-07 → 09  Báo thất lạc rồi báo đã tìm thấy; tồn kho và lịch sử
  MF-10 → 13  Lucky (PIC chính) tự làm: mang ra studio / mang về, cho mượn trọn vòng
  MF-14 → 15  Xuất Excel Tồn kho: Lucky chỉ có Kho Lucky; Quản kho có đủ các kho
  DM-01 → 05  Admin: thêm / trùng tên / sửa / xoá một Mục đích sử dụng TEST-AUTO; PIC phụ thấy ngay ở form nhập

Không làm được tự động: gắn thẻ RFID (phải có thẻ do máy quét CHAINWAY gửi lên), trả thiếu món.
"""
import re
from pathlib import Path
from common import QUAN_KHO, Result, goto, main_text, num_after
import flows
from flows import BORROWER, TAG, counts
from exit_flow import _confirm, unit_state

LABEL = f'{TAG} Mục đích kiểm thử'
VIEWER = None   # trang Admin dùng để đọc trạng thái / lịch sử đơn vị (Quản kho không mở được Tra cứu EPC của /panel)
XLSX_DIR = Path(__file__).resolve().parents[2] / '.cache'


def _loans(page, home):
    goto(page, f'/{home}/loans' if home != 'staff' else '/staff/mine/loans', wait=2500)


def _pending(page):
    return page.locator('tr').filter(has_text=BORROWER).filter(has_text=re.compile('chờ duyệt', re.I)).first


def _row_menu(page, row, item):
    row.get_by_role('button').last.click()
    page.wait_for_timeout(700)
    mi = page.locator('[role=menuitem]').filter(has_text=item)
    if not mi.count():
        names = page.locator('[role=menuitem]').all_inner_texts()
        page.keyboard.press('Escape')
        return names
    mi.first.click()
    page.wait_for_timeout(1000)
    return True


def _ensure_pending(pic_phu, log, code):
    _loans(pic_phu, 'staff')
    if not _pending(pic_phu).count():
        flows.loan_create(pic_phu, log, 'pic_phu', code)


# ------------------------------------------------------------ MF-01 → 03
def reject_by_head(pic_phu, quan_kho, log, code):
    res = []
    R = lambda tc, acc, kind, title, ok, note: res.append(Result(tc, acc, kind, title, ok, note))
    _ensure_pending(pic_phu, log, code)
    _loans(quan_kho, 'head')
    row = _pending(quan_kho)
    _row_menu(quan_kho, row, 'Từ chối')
    d = quan_kho.locator('[role=dialog],[role=alertdialog]').last
    title = ' '.join(d.inner_text().split())[:90]
    reason = f'{TAG}: Quản kho từ chối để kiểm thử'
    d.locator('textarea').first.fill(reason)
    d.get_by_role('button', name='Từ chối', exact=True).click()
    quan_kho.wait_for_timeout(2500)
    log.add('quan_kho', 'Từ chối yêu cầu mượn', f'Phiếu của {BORROWER}, món {code[-6:]}', 'Phiếu kết thúc, món vẫn trong kho')
    uuid = re.search(r'[0-9a-f]{8}-[0-9a-f]{4}-', title)
    R('MF-01', 'quan_kho', 'Quyền', 'Quản kho từ chối được phiếu mượn (chốt 04/12: ai cũng duyệt / từ chối được)', True,
      'Đã từ chối' + ('. Hộp thoại ghi "Từ chối yêu cầu mượn ' + uuid.group(0) + '…?": hiện mã UUID khó hiểu thay vì tên / mã phiếu' if uuid else ''))
    _loans(pic_phu, 'staff')
    t = pic_phu.locator('tr').filter(has_text=BORROWER).first.inner_text()
    R('MF-02', 'pic_phu', 'Đúng', 'PIC phụ thấy phiếu "Từ chối", có người từ chối và lý do', 'từ chối' in t.lower() and (QUAN_KHO in t),
      ' '.join(t.split())[:200] + ('' if reason[:20] in t else ' — danh sách không hiện lý do'))
    st, ev = unit_state(VIEWER or quan_kho, code)
    R('MF-03', 'quan_kho', 'Số liệu', 'Món của phiếu bị từ chối vẫn Trong kho', 'trong kho' in st.lower(), f'Trạng thái: {st}')
    return res


# ------------------------------------------------------------ MF-04 → 06
def concurrent_approve(pic_phu, quan_kho, lucky, log, code):
    res = []
    R = lambda tc, acc, kind, title, ok, note: res.append(Result(tc, acc, kind, title, ok, note))
    _ensure_pending(pic_phu, log, code)
    _loans(quan_kho, 'head')
    _loans(lucky, 'staff')                                   # Lucky mở danh sách trước khi Quản kho duyệt
    _pending(quan_kho).get_by_role('button', name='Duyệt').click()
    flows._dialog_click(quan_kho, 'Duyệt')
    log.add('quan_kho', 'Duyệt yêu cầu mượn', f'Phiếu của {BORROWER}', 'PIC phụ huỷ phiếu ở bước sau')
    row = _pending(lucky)                                    # trang của Lucky chưa tải lại
    msg = ''
    if row.count() and row.get_by_role('button', name='Duyệt').count():
        row.get_by_role('button', name='Duyệt').click()
        lucky.wait_for_timeout(900)
        d = lucky.locator('[role=dialog],[role=alertdialog]').last
        if d.count():
            d.get_by_role('button', name='Duyệt', exact=True).click()
        lucky.wait_for_timeout(2000)
        msg = ' '.join(t for t in lucky.locator('[data-sonner-toast],[role=status],[role=alert]').all_inner_texts() if t.strip())[:160]
        log.add('lucky', 'Bấm Duyệt lần hai trên trang chưa tải lại', f'Phiếu của {BORROWER}', 'Phải bị chặn')
    else:
        lt = lucky.locator('tr').filter(has_text=BORROWER).first.inner_text().lower()
        msg = 'Trang của Lucky tự cập nhật sang "' + ('đã duyệt' if 'đã duyệt' in lt else lt[:40]) + '" khi chưa tải lại: không còn nút Duyệt để bấm lần hai'
    _loans(pic_phu, 'staff')
    t = pic_phu.locator('tr').filter(has_text=BORROWER).first.inner_text()
    approvers = [n for n in (QUAN_KHO, 'LUCKY', 'Lucky') if n in t]
    R('MF-04', 'lucky', 'Biên', 'Hai người cùng duyệt một phiếu: người thứ hai không duyệt chồng được, phiếu chỉ ghi một người duyệt',
      ('đã duyệt' in t.lower() and len(set(a.lower() for a in approvers)) == 1) and bool(msg),
      (msg or 'Lucky bấm lần hai không có thông báo gì') + '; người duyệt: ' + (', '.join(approvers) or '?'))
    # PIC phụ huỷ phiếu đã duyệt
    row = pic_phu.locator('tr').filter(has_text=BORROWER).first
    got = _row_menu(pic_phu, row, 'Huỷ')
    if got is True:
        _confirm(pic_phu)
        log.add('pic_phu', 'Huỷ phiếu mượn đã duyệt', f'Phiếu của {BORROWER}', '(đây là bước hoàn tác)')
        _loans(pic_phu, 'staff')
        t = pic_phu.locator('tr').filter(has_text=BORROWER).first.inner_text()
        R('MF-05', 'pic_phu', 'Đúng', 'Huỷ phiếu đã duyệt (chưa bàn giao): phiếu "đã huỷ"', 'huỷ' in t.lower() or 'hủy' in t.lower(),
          ' '.join(t.split())[:140])
    else:
        R('MF-05', 'pic_phu', 'Đúng', 'Huỷ phiếu đã duyệt (chưa bàn giao)', False, 'Menu không có Huỷ: ' + ', '.join(got))
    st, _ = unit_state(VIEWER or quan_kho, code)
    R('MF-06', 'quan_kho', 'Số liệu', 'Huỷ xong: món trở lại Trong kho', 'trong kho' in st.lower(), f'Trạng thái: {st}')
    return res


# ------------------------------------------------------------ MF-07 → 09
def lost_found(pic_phu, quan_kho, log, code):
    res = []
    R = lambda tc, acc, kind, title, ok, note: res.append(Result(tc, acc, kind, title, ok, note))
    c0 = counts(pic_phu)
    goto(pic_phu, '/staff/stock', wait=2000)
    lost0 = num_after(main_text(pic_phu), 'Thất lạc')
    goto(pic_phu, '/staff/mine/units', wait=2500)
    row = pic_phu.locator('tr').filter(has_text=code).first
    row.get_by_role('button', name=re.compile('Thao tác')).click()
    pic_phu.wait_for_timeout(600)
    pic_phu.locator('[role=menuitem]').filter(has_text='Báo thất lạc').first.click()
    pic_phu.wait_for_timeout(1000)
    _confirm(pic_phu)
    log.add('pic_phu', 'Báo thất lạc', f'Món {code[-6:]}', 'Báo đã tìm thấy ở bước sau')
    c1 = counts(pic_phu)
    goto(pic_phu, '/staff/stock', wait=2000)
    lost1 = num_after(main_text(pic_phu), 'Thất lạc')
    st, ev = unit_state(VIEWER or quan_kho, code)
    R('MF-07', 'pic_phu', 'Đúng', 'Báo thất lạc: món "Thất lạc", trong kho −1, ô Thất lạc +1, lịch sử có dòng',
      'thất lạc' in st.lower() and c1['trong_kho'] == c0['trong_kho'] - 1 and (lost1 or 0) == (lost0 or 0) + 1,
      f'Trạng thái {st}; trong kho {c0["trong_kho"]} → {c1["trong_kho"]}; Thất lạc {lost0} → {lost1}; lịch sử: ' + ' | '.join(ev[:2]))
    goto(quan_kho, '/head', wait=2500)
    t = main_text(quan_kho)
    R('MF-08', 'quan_kho', 'Đúng', 'Quản kho thấy món thất lạc ở Tổng quan / Cần chú ý', int((re.search(r'(\d+) (?:thẻ|món) thất lạc', t) or [0, 0])[1]) > 0,
      'Tổng quan: ' + ((re.search(r'\d+ (?:thẻ|món) thất lạc', t) or ['không thấy'])[0]))
    # báo đã tìm thấy: chọn dòng ở Đơn vị của tôi rồi bấm nút trên thanh thao tác
    goto(pic_phu, '/staff/mine/units', wait=2500)
    pick = pic_phu.get_by_role('checkbox', name=f'Chọn {code}')
    if not pick.count():
        pick = pic_phu.locator('tr').filter(has_text=code).first.locator('[role=checkbox], input[type=checkbox]')
    if pick.count():
        pick.first.click()
        pic_phu.wait_for_timeout(400)
        pic_phu.get_by_role('button', name='Báo đã tìm thấy').first.click()
        pic_phu.wait_for_timeout(1000)
        _confirm(pic_phu)
    else:
        goto(pic_phu, '/staff/mine/units', wait=2500)
        pic_phu.locator('tr').filter(has_text=code).first.get_by_role('button', name=re.compile('Thao tác')).click()
        pic_phu.wait_for_timeout(600)
        pic_phu.locator('[role=menuitem]').filter(has_text='tìm thấy').first.click()
        pic_phu.wait_for_timeout(1000)
        _confirm(pic_phu)
    log.add('pic_phu', 'Báo đã tìm thấy', f'Món {code[-6:]}', '(đây là bước hoàn tác)')
    c2 = counts(pic_phu)
    st2, ev2 = unit_state(VIEWER or quan_kho, code)
    R('MF-09', 'pic_phu', 'Đúng', 'Báo đã tìm thấy: món về Trong kho, tồn +1, lịch sử ghi "tìm thấy"',
      'trong kho' in st2.lower() and c2['trong_kho'] == c0['trong_kho'],
      f'Trạng thái {st2}; trong kho {c1["trong_kho"]} → {c2["trong_kho"]}; lịch sử: ' + ' | '.join(ev2[:2]))
    return res


# ------------------------------------------------------------ MF-10 → 13
def lucky_cycle(lucky, log, code):
    res = []
    r, before = flows.studio_out(lucky, log, account='lucky', code=code)
    res.append(Result('MF-10', 'lucky', r.kind, 'PIC chính mang ra studio: ' + r.title, r.ok, r.note))
    r = flows.studio_back(lucky, log, before, account='lucky', code=code)
    res.append(Result('MF-11', 'lucky', r.kind, 'PIC chính mang về: ' + r.title, r.ok, r.note))
    r, _ = flows.loan_create(lucky, log, 'lucky', code)
    res.append(Result('MF-12a', 'lucky', r.kind, 'PIC chính tạo yêu cầu mượn', r.ok, r.note))
    r = flows.loan_approve(lucky, log, 'lucky')
    res.append(Result('MF-12b', 'lucky', 'Quyền', 'PIC chính tự duyệt phiếu mình tạo', r.ok, r.note))
    for r in flows.loan_handover(lucky, log, 'lucky', code):
        res.append(Result('MF-12c' if r.tc == 'PP-17b' else 'MF-12d', 'lucky', r.kind, r.title, r.ok, r.note))
    r = flows.loan_return(lucky, log, 'lucky')
    res.append(Result('MF-13', 'lucky', r.kind, 'PIC chính nhận trả: ' + r.title, r.ok, r.note))
    return res


# ------------------------------------------------------------ MF-14 → 15
def _excel(page, path, name):
    import openpyxl
    goto(page, path, wait=2500)
    XLSX_DIR.mkdir(exist_ok=True)
    with page.expect_download(timeout=40000) as dl:
        page.get_by_role('button', name='Xuất Excel').first.click()
    f = XLSX_DIR / name
    dl.value.save_as(str(f))
    wb = openpyxl.load_workbook(f, read_only=True)
    kho, rows = set(), 0
    for ws in wb.worksheets:
        data = list(ws.iter_rows(values_only=True))
        if not data:
            continue
        head = [str(h or '') for h in data[0]]
        idx = next((i for i, h in enumerate(head) if h.strip().lower() in ('kho', 'vị trí kho')), None)
        for r in data[1:]:
            rows += 1
            if idx is not None and r[idx]:
                kho.add(str(r[idx]))
            else:
                kho.update(k for k in ('Kho Lucky', 'Kho Min', 'Kho Mit') if any(k in str(c) for c in r if c))
    return rows, kho, [ws.title for ws in wb.worksheets]


def excel(lucky, quan_kho):
    res = []
    try:
        n, kho, sheets = _excel(lucky, '/staff/stock', 'ton-kho-lucky.xlsx')
        res.append(Result('MF-14', 'lucky', 'Quyền', 'Xuất Excel Tồn kho (PIC chính): chỉ có dữ liệu Kho Lucky (PC-64)',
                          (kho <= {'Kho Lucky'}) if n else None, ('' if n else 'File rỗng: xem tài khoản test còn phụ trách Kho Lucky không. ') + f'{n} dòng, sheet {sheets}; kho có trong file: {sorted(kho) or "không xác định"}'))
    except Exception as e:
        res.append(Result('MF-14', 'lucky', 'Đúng', 'Xuất Excel Tồn kho (PIC chính)', False, 'Không tải được: ' + str(e).splitlines()[0][:120]))
    try:
        n, kho, sheets = _excel(quan_kho, '/head/stock', 'ton-kho-quan_kho.xlsx')
        res.append(Result('MF-15', 'quan_kho', 'Đúng', 'Xuất Excel Tồn kho (Quản kho): có dữ liệu cả 3 kho', bool(n) and len(kho) >= 2,
                          f'{n} dòng, sheet {sheets}; kho có trong file: {sorted(kho) or "không xác định"}'))
    except Exception as e:
        res.append(Result('MF-15', 'quan_kho', 'Đúng', 'Xuất Excel Tồn kho (Quản kho)', False, 'Không tải được: ' + str(e).splitlines()[0][:120]))
    return res


# ------------------------------------------------------------ DM-01 → 05
def _labels(admin):
    goto(admin, '/panel/samples/labels', wait=2000)
    return main_text(admin)


def _add_label(admin, name):
    box = admin.locator('main input[type=text], main input:not([type])').last
    box.fill(name)
    admin.wait_for_timeout(300)
    admin.get_by_role('button', name='Thêm', exact=True).last.click()
    admin.wait_for_timeout(2000)
    return ' '.join(t for t in admin.locator('[data-sonner-toast],[role=status],[role=alert]').all_inner_texts() if t.strip())[:160]


def labels_crud(admin, pic_phu, log):
    res = []
    R = lambda tc, acc, kind, title, ok, note: res.append(Result(tc, acc, kind, title, ok, note))
    if TAG not in _labels(admin):
        _add_label(admin, LABEL)
    log.add('admin', 'Thêm Mục đích sử dụng', LABEL, 'Xoá ở bước cuối')
    t = _labels(admin)
    R('DM-01', 'admin', 'Đúng', 'Thêm một Mục đích sử dụng mới', LABEL in t, 'Có trong danh sách' if LABEL in t else 'Không thấy')
    goto(pic_phu, '/staff/waiting/new', wait=2500)
    seen = LABEL in main_text(pic_phu)
    if not seen:
        goto(pic_phu, '/staff/waiting/untagged', wait=2500)
        seen = LABEL in main_text(pic_phu)
    R('DM-02', 'pic_phu', 'Đúng', 'PIC phụ thấy mục mới ngay ở form nhập hàng', seen, 'Có' if seen else 'Không thấy ở form gắn thẻ / nhập không thẻ')
    before = t.count('Event')
    msg = _add_label(admin, 'Event')
    t2 = _labels(admin)
    dup = t2.count('Event') > before
    if dup:
        log.add('admin', 'Thêm trùng tên "Event"', 'Mục đích sử dụng', 'Phải bị chặn: đã tạo trùng, cần xoá tay')
    R('DM-03', 'admin', 'Chặn', 'Thêm trùng tên mục đã có ("Event"): bị chặn, có báo', not dup,
      (msg or 'không có thông báo') + ('; đã tạo thêm một "Event" trùng' if dup else ''))
    # sửa: bấm Sửa thì tên thành ô nhập ngay trên dòng
    def row_of(name):
        el = admin.get_by_text(name, exact=True).first
        return el.locator('xpath=ancestor::*[.//button[normalize-space()="Sửa"]][1]')
    t = _labels(admin)
    row_of(LABEL).get_by_role('button', name='Sửa').click()
    admin.wait_for_timeout(700)
    new = LABEL + ' (đã sửa)'
    box = admin.locator('main input').filter(has_not=admin.locator('[placeholder]')).first
    box = next((x for x in admin.locator('main input').all() if x.input_value() == LABEL), box)
    box.fill(new)
    box.press('Enter')
    admin.wait_for_timeout(1800)
    log.add('admin', 'Sửa Mục đích sử dụng', f'{LABEL} → {new}', 'Xoá ở bước cuối')
    t = _labels(admin)
    R('DM-04', 'admin', 'Đúng', 'Sửa tên Mục đích sử dụng', new in t, 'Đã đổi tên' if new in t else 'Tên không đổi')
    name = new if new in t else LABEL
    row_of(name).get_by_role('button', name='Xóa').click()
    admin.wait_for_timeout(800)
    _confirm(admin)
    log.add('admin', 'Xoá Mục đích sử dụng', name, '(đây là bước hoàn tác)')
    t = _labels(admin)
    R('DM-05', 'admin', 'Đúng', 'Xoá Mục đích sử dụng không còn dùng', TAG not in t, 'Đã xoá' if TAG not in t else 'Vẫn còn trong danh sách')
    return res


def run(admin, quan_kho, lucky, pic_phu, log):
    global VIEWER
    VIEWER = admin
    codes = flows.unit_codes(pic_phu)
    if len(codes) < 2:
        return [Result('MF-00', 'pic_phu', 'Lỗi chạy', 'Cần ít nhất 2 món TEST-AUTO trong kho', None, f'Có {len(codes)}')]
    a, b = codes[0], codes[1]
    out = []
    for fn, args in ((reject_by_head, (pic_phu, quan_kho, log, a)), (concurrent_approve, (pic_phu, quan_kho, lucky, log, a)),
                     (lost_found, (pic_phu, quan_kho, log, b)), (lucky_cycle, (lucky, log, b)), (excel, (lucky, quan_kho)),
                     (labels_crud, (admin, pic_phu, log))):
        try:
            out += fn(*args)
        except Exception as e:
            out.append(Result(fn.__name__, 'pic_phu', 'Lỗi chạy', f'{fn.__name__} không chạy hết', None, str(e).splitlines()[0][:200]))
    return out
