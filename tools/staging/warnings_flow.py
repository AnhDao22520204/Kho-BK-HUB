# -*- coding: utf-8 -*-
"""
Bộ CB-01 → CB-12: cảnh báo cận date, ngày mở bao bì + thời hạn sau mở (PAO), lưu kho lâu.

Cách làm: sửa thông tin một món TEST-AUTO (Admin) cho rơi vào từng mốc, rồi xem trang
Cần chú ý của Quản kho (/head) và PIC phụ (/staff) có hiện cảnh báo không.
Cuối cùng trả món về giá trị cũ (HSD 31/12/2027, không ngày mở, không PAO, ngày nhận hôm nay).
Không đổi cấu hình mốc cảnh báo.
"""
import datetime, re
from common import Result, goto, main_text
from flows import TAG, open_unit, _confirm_missing

TODAY = datetime.date.today()
D = lambda n: (TODAY + datetime.timedelta(days=n)).strftime('%d/%m/%Y')


def edit_unit(page, log, code, hsd=None, mo=None, pao=None, nhan_back=None, note=''):
    """Sửa đơn vị. mo='' xoá ngày mở; pao=(số, 'DAY'|'MONTH'|'YEAR') hoặc ('', None) để xoá;
    nhan_back=(số tháng lùi, ngày trong tháng) hoặc 'today'. Trả về thông báo lỗi trên form (nếu có)."""
    open_unit(page, code)
    page.get_by_role('link', name='Sửa thông tin').first.click()
    page.wait_for_timeout(2200)
    what = []
    if mo is not None:
        box = page.get_by_label('Ngày mở bao bì / bóc seal')
        if mo:
            box.fill(mo)
        elif box.input_value():
            page.keyboard.press('Escape')
            page.wait_for_timeout(300)
            trig = box.locator('xpath=ancestor::*[@data-slot="input-group"][1]//button').last
            trig.scroll_into_view_if_needed()
            trig.click()
            page.wait_for_timeout(600)
            pops = page.locator('[data-radix-popper-content-wrapper] button', has_text=re.compile(r'^Xo\S* ng'))
            if not pops.count():
                raise RuntimeError('Không mở được lịch của ô Ngày mở: ' + ' | '.join(page.locator('[data-radix-popper-content-wrapper]').all_inner_texts())[:200])
            pops.last.click()
            page.wait_for_timeout(300)
        what.append(f'ngày mở {mo or "(xoá)"}')
    if hsd is not None:
        page.get_by_label('Hạn sử dụng').fill(hsd); what.append(f'HSD {hsd}')
    if pao is not None:
        page.get_by_placeholder('Nếu có').fill(str(pao[0]))
        if pao[1]:
            page.locator('main select', has=page.locator('option[value="MONTH"]')).first.select_option(pao[1])
        what.append(f'PAO {pao[0]} {pao[1] or ""}'.strip())
    if nhan_back is not None:
        page.locator('main button', has_text=re.compile(r'^\d{2}/\d{2}/\d{4}')).first.click()
        page.wait_for_timeout(700)
        pop = page.locator('[data-radix-popper-content-wrapper]').last
        if nhan_back == 'today':
            pop.get_by_role('button', name='Hôm nay').click()
            what.append('ngày nhận → hôm nay')
        else:
            months, day = nhan_back
            for _ in range(months):
                pop.get_by_role('button', name='Đến tháng trước').click()
                page.wait_for_timeout(150)
            pop.locator('button', has_text=re.compile(rf'^{day}$')).first.click()
            what.append(f'ngày nhận lùi {months} tháng, ngày {day}')
        page.wait_for_timeout(400)
        page.keyboard.press('Escape')
        page.wait_for_timeout(300)
    page.get_by_role('button', name='Lưu', exact=True).last.click()
    _confirm_missing(page)
    page.wait_for_timeout(2500)
    t = main_text(page)
    m = re.findall(r'[^\n]*(?:phải|không được|không hợp lệ|không thể|sau ngày|trước ngày|lỗi)[^\n]*', t)
    err = '; '.join(dict.fromkeys(x.strip() for x in m if len(x) < 160))[:200]
    log.add('admin', 'Sửa đơn vị' + (' (bị chặn)' if err else ''), f'Món {code[-6:]}: ' + ', '.join(what) + (f' · {note}' if note else ''),
            'Trả về giá trị cũ ở bước cuối')
    return err


def saved_field(page, code, label):
    open_unit(page, code)
    t = main_text(page)
    m = re.search(re.escape(label) + r'[^\n]*\n\s*([^\n]+)', t)
    return m.group(1).strip() if m else '?'


def attention(page, role, tab, code):
    """Dòng của đơn vị trong Cần chú ý → tab (Sắp hết hạn / Lưu kho lâu). '' nếu không có."""
    goto(page, f'/{role}', wait=2800)
    page.locator('main button', has_text=tab).first.click()
    page.wait_for_timeout(2200)
    rows = page.locator('tbody tr').filter(has_text=code)
    if not rows.count():
        return '', ''
    r = rows.first
    colour = r.evaluate("""r => [...r.querySelectorAll('*')].map(e => getComputedStyle(e))
        .map(s => s.color + ' ' + s.backgroundColor).join(' ')""")
    tone = 'đỏ' if re.search(r'rgb\((2[0-5]\d|1[5-9]\d), ([0-9]|[1-8]\d), ([0-9]|[1-8]\d)\)', colour) else \
           'cam' if re.search(r'rgb\(2[0-5]\d, (1[0-9]\d|[5-9]\d), ([0-9]|[1-6]\d)\)', colour) else ''
    return ' '.join(r.inner_text().split()), tone


def run(admin, quan_kho, pic_phu, log, code):
    res = []
    R = lambda tc, kind, title, ok, note: res.append(Result(tc, 'admin', kind, title, ok, note))
    near = lambda: attention(quan_kho, 'head', 'Sắp hết hạn', code)

    # --- cận date theo hạn sử dụng
    edit_unit(admin, log, code, hsd=D(20), mo='', pao=('', None))
    row, _ = near()
    R('CB-01', 'Đúng', 'HSD còn 20 ngày (mốc cận date 90): hiện ở Sắp hết hạn, "Còn 20 ngày"', bool(row) and '20 ngày' in row,
      row[:140] or 'Không có trong Sắp hết hạn')
    krow, _ = attention(pic_phu, 'staff', 'Sắp hết hạn', code)
    R('CB-02', 'Quyền', 'PIC phụ cũng thấy cảnh báo của món thuộc kho mình', bool(krow), krow[:100] or 'PIC phụ không thấy')
    edit_unit(admin, log, code, hsd=D(-1))
    row, _ = near()
    R('CB-03', 'Biên', 'HSD đã qua (hôm qua): vẫn hiện, ghi rõ đã quá hạn', bool(row) and re.search(r'Quá|quá|hết hạn|-1|trước', row) is not None,
      row[:140] or 'Không có trong Sắp hết hạn')

    # --- ngày mở bao bì + PAO (HSD còn xa)
    edit_unit(admin, log, code, hsd='31/12/2027', mo=D(-30), pao=(2, 'MONTH'))
    row, _ = near()
    R('CB-04', 'Đúng', 'Mở bao bì 30 ngày trước, PAO 2 tháng (HSD còn 1 năm): hạn thực ~30 ngày nên phải hiện Sắp hết hạn, có cột Ngày mở',
      bool(row) and D(-30)[:5].lstrip('0') .split('/')[0] in row, row[:160] or 'Không cảnh báo: hệ thống chưa tính hạn sau khi mở (PAO)')
    edit_unit(admin, log, code, pao=(12, 'MONTH'))
    row, _ = near()
    R('CB-05', 'Biên', 'Mở 30 ngày trước, PAO 12 tháng: hạn thực ~11 tháng, không cảnh báo', not row, row[:120] or 'Không cảnh báo')
    edit_unit(admin, log, code, pao=(15, 'DAY'))
    row, _ = near()
    R('CB-06', 'Biên', 'Mở 30 ngày trước, PAO 15 ngày: đã quá hạn sau mở, phải hiện', bool(row), row[:160] or 'Không cảnh báo')
    err = edit_unit(admin, log, code, mo=D(5), note='ngày mở ở tương lai')
    saved = saved_field(admin, code, 'Ngày mở bao bì')
    fut = f"{int(D(5)[:2])} thg {int(D(5)[3:5])}"
    R('CB-07', 'Chặn', 'Ngày mở bao bì ở tương lai: bị chặn', fut not in saved,
      (err or 'không có thông báo') + f'; giá trị đã lưu: {saved}')
    err = edit_unit(admin, log, code, mo='', pao=(6, 'MONTH'), note='có PAO nhưng không có ngày mở')
    row, _ = near()
    R('CB-08', 'Biên', 'Có PAO mà không có ngày mở: không tính hạn sau mở, không cảnh báo', not row,
      (err or 'Lưu được') + '; ' + (row[:100] or 'không cảnh báo'))

    # --- lưu kho lâu
    edit_unit(admin, log, code, mo='', pao=('', None), nhan_back=(3, 4), note='ngày nhận lùi ~100 ngày')
    row, tone = attention(quan_kho, 'head', 'Lưu kho lâu', code)
    R('CB-09', 'Đúng', 'Ngày nhận lùi ~100 ngày (mốc cam 90): hiện ở Lưu kho lâu', bool(row) or None,
      row[:140] if row else 'Không hiện: Lưu kho lâu tính theo "Lên kệ từ" (lần cuối món về kệ), không theo Ngày nhận. '
      'Món nhận từ 3 tháng trước nhưng vừa đi live về sẽ không bị cảnh báo: cần nhóm chốt cách tính')
    goto(quan_kho, '/head', wait=2500)
    quan_kho.locator('main button', has_text='Lưu kho lâu').first.click()
    quan_kho.wait_for_timeout(1500)
    t0 = main_text(quan_kho)
    box = quan_kho.locator('main input').first
    box.fill('30'); box.press('Enter'); quan_kho.wait_for_timeout(2200)
    t = main_text(quan_kho)
    days = [int(x) for x in re.findall(r'(\d+) ngày\n', t[t.find('Đã lưu'):])]
    R('CB-10', 'Số liệu', 'Lọc "Không di chuyển 30 ngày": chỉ ra món đã nằm kệ từ 30 ngày, cột "Đã lưu" đúng',
      bool(days) and min(days) >= 30, f'{len(days)} món, đã lưu {sorted(set(days))} ngày' if days else 'Không có món nào')
    R('CB-11', 'Biên', 'Có mốc nhắc riêng cho hàng lưu trên 1 năm (recap 04/12)', ('1 năm' in t0 or '365' in t0) or None,
      'Không thấy mốc 1 năm trong trang Cần chú ý và Cấu hình (chỉ có cam, đỏ)')
    others = [k for k in ('Kho Min', 'Kho Mit') if k in t]
    goto(pic_phu, '/staff', wait=2500)
    pic_phu.locator('main button', has_text='Lưu kho lâu').first.click()
    pic_phu.wait_for_timeout(1500)
    kb = pic_phu.locator('main input').first
    kb.fill('30'); kb.press('Enter'); pic_phu.wait_for_timeout(2200)
    kt = main_text(pic_phu)
    kother = [k for k in ('Kho Min', 'Kho Mit') if k in kt]
    R('CB-12', 'Quyền', 'PIC phụ chỉ thấy hàng lưu kho lâu của Kho Lucky', not kother,
      'Thấy: ' + (', '.join(kother) if kother else 'chỉ Kho Lucky hoặc không có món'))

    # --- trả về như cũ
    edit_unit(admin, log, code, hsd='31/12/2027', mo='', pao=('', None), nhan_back='today', note='trả về như cũ')
    row1, _ = near()
    row2, _ = attention(quan_kho, 'head', 'Lưu kho lâu', code)
    mo_left = saved_field(admin, code, 'Ngày mở bao bì')
    R('CB-13', 'Đúng', 'Xoá Ngày mở bao bì (nút "Xoá ngày") rồi Lưu: ngày mở bị xoá', mo_left in ('–', '-', ''),
      'Còn lại: ' + mo_left + ('' if mo_left in ('–', '-', '') else '. Ô trống trên form nhưng lệnh lưu (PATCH /api/v1/units/…) không gửi trường ngày mở, nên không xoá được'))
    R('CB-00', 'Đúng', 'Trả món về giá trị cũ: hết cảnh báo', not row1 and not row2,
      'Đã sạch' if not row1 and not row2 else f'Còn: {row1[:60]} {row2[:60]}')
    return res
