# -*- coding: utf-8 -*-
"""
Các luồng có GHI DỮ LIỆU lên staging. Mọi dữ liệu đều mang tiền tố TEST-AUTO và
được ghi vào WriteLog để người dùng xem lại. Không có luồng nào xoá, tiêu huỷ hay thanh lý.
"""
import re
from common import PIC_PHU, TAG, goto, main_text, num_after, Result

PRODUCT = f'{TAG} Sản phẩm kiểm thử harness'
BORROWER = f'{TAG} Người mượn kiểm thử'
BORROWER_PHONE = '0900000009'
SHOP = 'dove_store'          # shop thuộc Kho Lucky, PIC chính Lucky, PIC phụ PIC phụ


def _pick(page, button, option):
    """Bấm một nút mở danh sách rồi chọn mục có chữ `option`."""
    button.click(force=True)
    page.wait_for_timeout(500)
    page.locator('[role=option], [role=menuitem], [role=menuitemradio], [cmdk-item]') \
        .filter(has_text=option).first.click()
    page.wait_for_timeout(400)


def _confirm_missing(page):
    """Hộp thoại "N trường còn trống" (không bắt buộc): bấm Vẫn lưu."""
    page.wait_for_timeout(800)
    btn = page.get_by_role('button', name='Vẫn lưu')
    if btn.count():
        btn.first.click()


# --------------------------------------------------------------- chuẩn bị (Admin)
def ensure_borrower(page, log):
    goto(page, '/panel/borrowers')
    if BORROWER in main_text(page):
        return 'có sẵn'
    page.get_by_text('Thêm người mượn', exact=True).first.click()
    d = page.locator('[role=dialog]').last
    d.get_by_label('Tên').fill(BORROWER)
    d.get_by_label('Loại').select_option(label='KOC')
    d.get_by_label('Số điện thoại').fill(BORROWER_PHONE)
    d.get_by_role('button', name='Thêm người mượn').click()
    page.wait_for_timeout(1500)
    log.add('admin', 'Thêm người mượn', f'{BORROWER} (KOC, {BORROWER_PHONE})', 'Giữ lại để test các lần sau')
    return 'đã tạo'


def product_exists(page):
    goto(page, '/panel/samples')
    page.get_by_label('Tìm sản phẩm').fill(TAG)
    page.wait_for_timeout(1800)
    return PRODUCT in main_text(page)


def ensure_product(page, log):
    if product_exists(page):
        return 'có sẵn'
    goto(page, '/panel/samples/new')
    page.get_by_label('Tên sản phẩm').fill(PRODUCT)
    page.keyboard.press('Escape')
    _pick(page, page.get_by_text('Chọn thương hiệu…', exact=True).first, 'Dove')
    _pick(page, page.locator('button', has_text='Không có').first, 'Chai')
    _pick(page, page.locator('button[aria-label="Ngành hàng"]'), 'Sức khỏe & Sắc đẹp')
    _pick(page, page.get_by_text('Chọn shop', exact=True).first, SHOP)
    page.get_by_label('Ghi chú').fill('Dữ liệu do harness test tự động tạo. Không dùng cho hàng thật.')
    page.get_by_role('button', name='Tạo sản phẩm mới').last.click()
    _confirm_missing(page)
    page.wait_for_timeout(2500)
    log.add('admin', 'Tạo sản phẩm', f'{PRODUCT} (Dove, Chai, shop {SHOP})', 'Giữ lại để test các lần sau')
    return 'đã tạo'


# --------------------------------------------------------------- số liệu dùng để so trước / sau
def counts(page, role='staff'):
    """Đọc số; trang chưa tải kịp thì đọc lại, tối đa 3 lần."""
    for _ in range(3):
        c = _counts(page, role)
        if None not in c.values():
            break
        page.wait_for_timeout(4000)
    return c


def _counts(page, role='staff'):
    """Đếm nhanh: hàng không thẻ, thẻ đã gán (trang Đơn vị) và tồn trong kho (trang Tồn kho)."""
    c = {}
    if role == 'staff':
        goto(page, '/staff/mine/units')
        t = main_text(page)
        m = re.search(r'(\d+) thẻ đã gán · (\d+) hàng không thẻ', t)
        c['the'], c['khong_the'] = (int(m.group(1)), int(m.group(2))) if m else (None, None)
    goto(page, f'/{role}/stock')
    t = main_text(page)
    c['trong_kho'] = num_after(t, 'Đang trong kho')
    c['o_studio'] = num_after(t, 'Đã xuất, chưa về')
    return c


# --------------------------------------------------------------- nhập kho (PIC phụ)
def import_untagged(page, log, account='pic_phu'):
    """Nhập 1 món TEST-AUTO không gắn thẻ. Trả về Result."""
    before = counts(page)
    if before['trong_kho'] is None or before['khong_the'] is None:    # trang chưa tải kịp: đọc lại một lần
        page.wait_for_timeout(3000)
        before = counts(page)
    doc_duoc = before['trong_kho'] is not None and before['khong_the'] is not None
    goto(page, '/staff/waiting/untagged')
    page.get_by_text('Chọn từ danh sách', exact=True).first.click()
    page.wait_for_timeout(700)
    page.locator('[role=dialog]').last.get_by_text(PRODUCT, exact=True).first.click()
    page.wait_for_timeout(800)
    area = page.get_by_label('Khu vực')
    area.select_option(index=1)
    page.get_by_text('Event', exact=True).first.click()
    page.get_by_text('Còn nguyên', exact=True).first.click()
    exp = page.get_by_label('Hạn sử dụng')
    exp.fill('31/12/2027')
    page.keyboard.press('Escape')
    page.get_by_label('Ghi chú', exact=True).fill(f'{TAG}: món nhập bởi harness test')
    page.get_by_role('button', name='Thêm đơn vị').last.click()
    _confirm_missing(page)
    page.wait_for_timeout(2500)
    after_url = page.url
    log.add(account, 'Nhập hàng không thẻ', f'1 món {PRODUCT} (Event, Còn nguyên, HSD 31/12/2027)',
            'Giữ lại, dùng cho các luồng sau')
    after = counts(page)
    ok = after['khong_the'] == (before['khong_the'] or 0) + 1 and after['trong_kho'] == (before['trong_kho'] or 0) + 1
    note = (f"Hàng không thẻ {before['khong_the']} → {after['khong_the']}; "
            f"Tồn trong kho {before['trong_kho']} → {after['trong_kho']}")
    return Result('PP-10*', account, 'Đúng', 'Nhập 1 món không thẻ: Đơn vị và Tồn kho cùng tăng 1', ok if doc_duoc else None, note)


# --------------------------------------------------------------- xuất studio (PIC phụ)
def _pick_product_unit(page, code=None, search_label='Tìm theo tên, SKU hoặc thương hiệu…', search_ph='Serum, Mộc Lan…'):
    page.get_by_text(search_label, exact=True).first.click()
    page.wait_for_timeout(500)
    page.get_by_placeholder(search_ph).fill(TAG)
    page.wait_for_timeout(1500)
    page.locator('[role=option]').filter(has_text=PRODUCT).first.click()
    page.wait_for_timeout(1000)
    unit = page.get_by_text('Chọn đơn vị…', exact=True)
    if unit.count():                              # form có ô "Đơn vị trên kệ": chọn đơn vị đầu tiên
        unit.first.click(force=True)
        page.wait_for_timeout(600)
        opts = page.locator('[role=option]')
        (opts.filter(has_text=code).first if code and opts.filter(has_text=code).count() else opts.first).click()
        page.wait_for_timeout(800)


def studio_out(page, log, account='pic_phu', code=None):
    before = counts(page)
    goto(page, '/staff/studio-checkouts/new')
    _pick(page, page.get_by_text('Chọn vị trí studio', exact=True).first, 'Stu 3')
    _pick_product_unit(page, code)
    page.get_by_label('Ghi chú', exact=True).fill(f'{TAG}: mang ra studio bởi harness test')
    page.get_by_role('button', name=re.compile(r'^Mang ra 1 đơn vị')).click()
    _confirm_missing(page)
    page.wait_for_timeout(2500)
    if '/studio-checkouts/new' in page.url:            # form chưa đóng: hệ thống không nhận, ví dụ món đang giữ cho phiếu mượn
        why = ' '.join(x.strip() for x in page.locator('[data-sonner-toast], [role=alert]').all_inner_texts())[:160]
        return Result('PP-16a', account, 'Đúng', 'Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1', None,
                      f'Hệ thống không cho mang món {(code or "")[-6:]} ra: {why or "không có câu báo"}. Xem món có đang giữ cho phiếu mượn không'), before
    log.add(account, 'Mang ra studio', f'Món {code[-6:] if code else PRODUCT} → Stu 3', 'Mang về ngay ở bước sau')
    after = counts(page)
    ok = after['trong_kho'] == before['trong_kho'] - 1 and after['o_studio'] == before['o_studio'] + 1
    return Result('PP-16a', account, 'Đúng', 'Mang 1 món ra studio: tồn trong kho −1, "Đã xuất, chưa về" +1', ok,
                  f"Trong kho {before['trong_kho']} → {after['trong_kho']}; Đã xuất chưa về {before['o_studio']} → {after['o_studio']}"), before


def studio_back(page, log, before_out, account='pic_phu', code=None):
    """Mang món TEST-AUTO đang ở studio về kho; so với số liệu trước khi mang ra."""
    goto(page, '/staff/mine/studio-checkouts', wait=2500)
    row = page.locator('tbody tr').filter(has_text=code or PRODUCT).first     # có code thì chỉ lấy đúng món đó
    row.locator('input[type=checkbox], button[role=checkbox]').first.click()
    page.wait_for_timeout(500)
    page.get_by_role('button', name=re.compile(r'Mang về 1 đơn vị')).click()
    page.wait_for_timeout(800)
    page.locator('[role=dialog]').last.get_by_role('button', name='Mang về', exact=True).click()
    page.wait_for_timeout(2500)
    log.add(account, 'Mang về từ studio', f'Món {code[-6:] if code else PRODUCT}', '(đây là bước hoàn tác)')
    after = counts(page)
    ok = after['trong_kho'] == before_out['trong_kho'] and after['o_studio'] == before_out['o_studio']
    return Result('PP-16b', account, 'Đúng', 'Mang về: tồn kho và "Đã xuất, chưa về" trở lại như trước khi mang ra', ok,
                  f"Trước khi mang ra: trong kho {before_out['trong_kho']}, chưa về {before_out['o_studio']}; "
                  f"sau khi mang về: {after['trong_kho']}, {after['o_studio']}")


# --------------------------------------------------------------- cho mượn
def unit_code(page):
    """Mã đơn vị (EPC hệ thống tự cấp) của món TEST-AUTO đầu tiên còn "Trong kho"."""
    c = unit_codes(page)
    return c[0] if c else None


def unit_codes(page, status='Trong kho'):
    """Mã các món TEST-AUTO ở trang Đơn vị có trạng thái `status` (mặc định chỉ món còn trong kho:
    bỏ qua món đã rời kho, đã tiêu hủy, đang ở studio)."""
    goto(page, '/staff/mine/units')
    out = []
    for t in page.locator('tr').filter(has_text=PRODUCT).all_inner_texts():
        m = re.search(r'\b(\d{20,24}|[0-9A-F]{24})\b', t)
        if m and m.group(1) not in out and (status is None or re.search(r'(^|\n|\t)\s*' + status + r'\s*($|\n|\t)', t)):
            out.append(m.group(1))
    return out


def loan_create(page, log, account='pic_phu', code=None):
    import datetime
    code = code or unit_code(page)
    goto(page, '/staff/loans/new')
    _pick(page, page.get_by_text('Tìm theo tên hoặc số điện thoại…', exact=True).first, BORROWER)
    page.get_by_label('Mục đích').fill(f'{TAG}: kiểm thử luồng cho mượn')
    due = (datetime.date.today() + datetime.timedelta(days=7)).strftime('%d/%m/%Y')
    page.get_by_label('Hạn trả').fill(due)
    page.keyboard.press('Escape')
    box = page.get_by_label('Quét hoặc gõ thẻ')
    box.fill(code)
    box.press('Enter')
    page.wait_for_timeout(1500)
    page.get_by_role('button', name=re.compile(r'^Gửi yêu cầu 1 đơn vị')).click()
    _confirm_missing(page)
    page.wait_for_timeout(2500)
    log.add(account, 'Tạo yêu cầu mượn', f'{BORROWER} mượn 1 món {PRODUCT} (mã {code}), hạn trả {due}',
            'Duyệt → bàn giao → nhận trả ở các bước sau')
    goto(page, '/staff/mine/loans')
    t = main_text(page)
    ok = BORROWER in t
    return Result('PP-17a', account, 'Đúng', 'Tạo yêu cầu mượn: phiếu hiện trong Khoản mượn, trạng thái Chờ duyệt', ok,
                  f'Mã đơn vị {code}; ' + ('có phiếu của ' + BORROWER if ok else 'không thấy phiếu')), code


def _loan_row(page):
    goto(page, '/staff/mine/loans')
    return page.locator('tr').filter(has_text=BORROWER).first


def _dialog_click(page, name):
    page.wait_for_timeout(900)
    page.locator('[role=dialog],[role=alertdialog]').last.get_by_role('button', name=name, exact=True).click()
    page.wait_for_timeout(2000)


def loan_approve(page, log, account='pic_phu'):
    row = _loan_row(page)
    row.get_by_role('button', name='Duyệt').click()
    _dialog_click(page, 'Duyệt')
    log.add(account, 'Duyệt yêu cầu mượn', f'Phiếu của {BORROWER}', 'Bàn giao rồi nhận trả ở bước sau')
    st = _loan_row(page).inner_text()
    ok = 'đã duyệt' in st.lower()
    return Result('PP-18', account, 'Quyền', 'PIC phụ duyệt được phiếu mượn (chốt 04/12: ai cũng duyệt được)', ok,
                  'Trạng thái sau khi duyệt: ' + ('đã duyệt' if ok else ' '.join(st.split())[:100]))


def loan_handover(page, log, account='pic_phu', code=None):
    row = _loan_row(page)
    row.get_by_role('button', name='Bàn giao').click()
    page.wait_for_timeout(1200)
    d = page.locator('[role=dialog]').last
    d.get_by_text('Chọn đơn vị…', exact=True).first.click(force=True)
    page.wait_for_timeout(600)
    opts = page.locator('[role=option]')
    names = [o.strip() for o in opts.all_inner_texts()]
    # ô chọn có thể hiện mã rút gọn ("…00000019"): so theo 6 số cuối
    match = opts.filter(has_text=code[-6:]) if code else None
    chosen = match.first if match is not None and match.count() else opts.first
    chosen_txt = ' '.join(chosen.inner_text().split())
    chosen.click()
    page.wait_for_timeout(600)
    d.get_by_role('button', name='Bàn giao đơn vị').click()
    page.wait_for_timeout(2500)
    log.add(account, 'Bàn giao (không chữ ký)', f'1 món {PRODUCT} ({chosen_txt[:40]}) cho {BORROWER}', 'Nhận trả ở bước sau')
    st = _loan_row(page).inner_text().lower()
    ok = 'đang mượn' in st
    res = [Result('PP-17b', account, 'Đúng', 'Bàn giao: phiếu chuyển sang Đang mượn', ok,
                  'Trạng thái: ' + ('đang mượn' if ok else st[:120].replace('\n', ' ')))]
    if code:
        # Thiết kế: yêu cầu mượn theo sản phẩm, bàn giao mới chọn thẻ. Kiểm: chỉ có thẻ của đúng sản phẩm TEST-AUTO
        # (so theo tên sản phẩm, vì thẻ thử có nhiều đầu mã: 5346…, 7E57A0…), và đã chọn đúng thẻ đã quét.
        foreign = [n for n in names if PRODUCT not in n]
        res.append(Result('PC-36*', account, 'Đúng', 'Bàn giao: ô "Chọn đơn vị" chỉ có thẻ của đúng sản phẩm trong yêu cầu', not foreign,
                          f'{len(names)} thẻ để chọn' + (f'; có thẻ lạ: {foreign[:2]}' if foreign else ', đều của sản phẩm TEST-AUTO') +
                          f'; đã chọn thẻ …{(re.findall(r"[0-9A-F]{6}(?![0-9A-F])", chosen_txt) or ["?"])[-1]} (thẻ quét lúc yêu cầu …{code[-6:]}). Góp ý G3: nên chọn sẵn thẻ đã quét'))
    return res


def loan_return(page, log, account='pic_phu'):
    before_stock = counts(page)['trong_kho']
    row = _loan_row(page)
    btn = row.get_by_role('button', name=re.compile('Ghi nhận trả|Nhận trả'))
    if btn.count():
        btn.first.click()
    else:
        row.locator('input[type=checkbox], button[role=checkbox]').first.click()
        page.wait_for_timeout(400)
        page.get_by_role('button', name=re.compile('Ghi nhận trả')).first.click()
    page.wait_for_timeout(1200)
    d = page.locator('[role=dialog],[role=alertdialog]').last
    names = [b.inner_text().strip() for b in d.locator('button').all()]
    confirm = next((n for n in names if n.startswith(('Ghi nhận', 'Nhận trả', 'Xác nhận'))), None)
    if not confirm:
        raise RuntimeError('Không thấy nút xác nhận trả trong hộp thoại: ' + ' | '.join(names))
    d.get_by_role('button', name=confirm, exact=True).click()
    page.wait_for_timeout(2500)
    log.add(account, 'Ghi nhận trả', f'{BORROWER} trả 1 món {PRODUCT}', '(đây là bước hoàn tác)')
    st = _loan_row(page).inner_text().lower()
    after_stock = counts(page)['trong_kho']
    ok = 'đã trả' in st and after_stock == before_stock + 1
    return Result('PP-17c', account, 'Đúng', 'Nhận trả: phiếu Đã trả, tồn trong kho +1', ok,
                  f"Trạng thái: {'đã trả' if 'đã trả' in st else st[:80]}; tồn trong kho {before_stock} → {after_stock}")


# --------------------------------------------------------------- vận chuyển
def shipment_create_cancel(page, log, account='pic_phu', code=None):
    """Tạo phiếu Trả brand (Tài xế riêng), thử giao khi chưa có ảnh, rồi huỷ phiếu. Trả về 3 Result."""
    res = []
    code = code or unit_code(page)
    in_stock = code in unit_codes(page)               # món ở studio mà vào phiếu rồi huỷ thì tồn +1 (lỗi G12)
    before = counts(page)
    goto(page, '/staff/shipments/new')
    box = page.get_by_placeholder('Quét hoặc gõ EPC…')
    box.fill(code)
    box.press('Enter')
    page.wait_for_timeout(1500)
    page.get_by_role('button', name='Tạo phiếu vận chuyển').first.click()
    page.wait_for_timeout(1200)
    d = page.locator('[role=dialog]').last
    d.locator('select', has=page.locator('option', has_text='Trả brand')).first.select_option(label='Trả brand')
    d.get_by_label('Tên người nhận').fill(f'{TAG} Người nhận kiểm thử')
    d.locator('select', has=page.locator('option', has_text='Tài xế riêng')).first.select_option(label='Tài xế riêng')
    d.get_by_label('Ghi chú', exact=True).fill(f'{TAG}: phiếu kiểm thử, sẽ huỷ ngay')
    d.get_by_role('button', name=re.compile(r'^Tạo phiếu')).click()
    page.wait_for_timeout(3000)
    url = page.url
    log.add(account, 'Tạo phiếu vận chuyển', f'Trả brand, 1 món {PRODUCT} (mã {code}), Tài xế riêng', 'Huỷ phiếu ở bước sau')
    t = main_text(page)
    m = re.search(r'PX-\d+', t)
    px = m.group(0) if m else '?'
    res.append(Result('PP-20a', account, 'Đúng', 'Tạo phiếu vận chuyển Trả brand: phiếu ở trạng thái Đang chuẩn bị', 'Đang chuẩn bị' in t,
                      f'Phiếu {px}'))
    give = page.get_by_role('button', name='Giao cho vận chuyển')
    blocked = give.count() == 0 or give.first.is_disabled()
    if not blocked:                                   # nút bấm được: thử bấm, phải bị chặn vì chưa có ảnh
        give.first.click()
        page.wait_for_timeout(1500)
        t2 = main_text(page)
        blocked = 'Đang chuẩn bị' in t2 and 'Đã gửi' not in t2.split('Lịch sử')[0]
        if not blocked:
            log.add(account, 'Giao cho vận chuyển (KHÔNG mong đợi)', f'Phiếu {px}', 'Huỷ phiếu ở bước sau')
    res.append(Result('BR-ảnh', account, 'Chặn', 'Chưa có ảnh đóng gói thì không giao cho vận chuyển được', blocked,
                      'Nút "Giao cho vận chuyển" bị khoá hoặc bấm không có tác dụng' if blocked else 'Giao được khi chưa có ảnh'))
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
    t3 = main_text(page)
    after = counts(page)
    ok = 'Đã huỷ' in t3 or 'Đã hủy' in t3
    res.append(Result('PP-20b', account, 'Đúng', 'Huỷ phiếu: phiếu Đã huỷ, đơn vị trở lại kho', ok and after['trong_kho'] == before['trong_kho'],
                      f"Món …{code[-6:]} trước khi tạo phiếu: {'trong kho' if in_stock else 'KHÔNG ở trong kho, nên số tăng 1 do lỗi G12'}; "
                      f"tồn trong kho trước {before['trong_kho']}, sau khi huỷ {after['trong_kho']}"))
    return res


def studio_move(page, log, src='Stu 3', dst='Stu 1', account='pic_phu'):
    """Luân chuyển món đang ở studio sang studio khác (sửa vị trí). Món vẫn tính là ngoài kho."""
    before = counts(page)
    goto(page, '/staff/mine/studio-checkouts')
    row = page.locator('tr').filter(has_text=PRODUCT).first
    row.locator('button').last.click()
    page.wait_for_timeout(900)
    d = page.locator('[role=dialog]').last
    d.locator('button', has_text=src).first.click(force=True)
    page.wait_for_timeout(500)
    page.locator('[role=option]').filter(has_text=dst).first.click()
    page.wait_for_timeout(500)
    d.get_by_role('button', name='Lưu', exact=True).click()
    page.wait_for_timeout(2000)
    log.add(account, 'Luân chuyển studio', f'1 món {PRODUCT}: {src} → {dst}', 'Mang về kho ở bước sau')
    goto(page, '/staff/mine/studio-checkouts')
    row_txt = page.locator('tr').filter(has_text=PRODUCT).first.inner_text()
    after = counts(page)
    res = [Result('ST-02', account, 'Đúng', f'Luân chuyển {src} → {dst}: dòng xuất studio hiện vị trí mới', dst in row_txt and src not in row_txt,
                  'Dòng ghi: ' + ' '.join(row_txt.split())[:120]),
           Result('ST-03', account, 'Số liệu', 'Luân chuyển không làm đổi tồn kho và số "Đã xuất, chưa về"',
                  after['trong_kho'] == before['trong_kho'] and after['o_studio'] == before['o_studio'],
                  f"Trong kho {before['trong_kho']} → {after['trong_kho']}; chưa về {before['o_studio']} → {after['o_studio']}")]
    return res


# --------------------------------------------------------------- lịch sử và nhật ký (Admin xem)
TIME = re.compile(r'(\d{1,2}):(\d{2}) (\d{1,2}) thg (\d{1,2})')


def _after(txt, start):
    """True nếu mốc 'HH:MM dd thg mm' trong txt không sớm hơn start (time.struct_time)."""
    m = TIME.search(txt)
    if not m:
        return False
    h, mi, d, mo = map(int, m.groups())
    return (mo, d, h, mi) >= (start.tm_mon, start.tm_mday, start.tm_hour, start.tm_min)


def open_unit(page, code):
    goto(page, '/panel/tags/search', wait=2000)
    box = page.locator('main textarea, main input').first
    try:
        box.wait_for(timeout=10000)
    except Exception:
        goto(page, '/panel/tags/search', wait=3000)
    box.fill(code)
    box.press('Enter')
    page.wait_for_timeout(2000)
    page.get_by_text('Xem đơn vị', exact=True).first.click()
    page.wait_for_timeout(2500)


def unit_history(page, code, start):
    """Các dòng LỊCH SỬ THẺ (sự kiện, người, giờ) từ lúc start."""
    open_unit(page, code)
    t = main_text(page)
    sec = t[t.find('LỊCH SỬ THẺ') + len('LỊCH SỬ THẺ'):t.find('Trang ', t.find('LỊCH SỬ THẺ'))]
    lines = [l.strip() for l in sec.split('\n') if l.strip()]
    ev = [(lines[i], lines[i + 1], lines[i + 2]) for i in range(0, len(lines) - 2, 3)]
    return [e for e in ev if _after(e[2], start)]


def history_checks(page, log, code, start, actor=PIC_PHU):
    res = []
    ev = unit_history(page, code, start)
    expect = [('Đưa lên studio', 'Đã đưa lên studio'), ('Mang về từ studio', 'Đã mang về từ studio'),
              ('Cho mượn', f'Đã cho mượn → {BORROWER}'), ('Nhận trả', 'Người mượn đã trả'),
              ('Đưa vào phiếu vận chuyển', 'Đưa vào phiếu vận chuyển'), ('Huỷ phiếu (bỏ khỏi phiếu)', 'Bỏ khỏi phiếu vận chuyển')]
    made = any('Tạo phiếu vận chuyển' in str(r) and f'mã {code}' in str(r) for r in log.rows)
    if not made:                                      # bước tạo phiếu không chạy được thì không đòi lịch sử có nó
        expect = expect[:4]
    missing = [name for name, key in expect if not any(e[0].startswith(key) and e[1] == actor for e in ev)]
    res.append(Result('LS-01', 'admin', 'Số liệu', 'Lịch sử thẻ ghi đủ mọi bước vừa làm, đúng người, đúng giờ (FR-39)',
                      not missing, f'Món {code[-6:]}: {len(ev)} dòng mới; thiếu: ' + (', '.join(missing) or 'không') +
                      ('. Yêu cầu mượn theo sản phẩm; lúc bàn giao đã chọn một thẻ khác của cùng sản phẩm (xem PC-36*), '
                       'nên dòng cho mượn nằm ở thẻ kia' if 'Cho mượn' in missing else '')))
    move = [e for e in ev if 'Stu 3' in e[0] and 'Stu 1' in e[0]]
    res.append(Result('ST-06', 'admin', 'Số liệu', 'Lịch sử ghi rõ lần luân chuyển "từ Stu 3 → Stu 1"', bool(move),
                      'Có dòng luân chuyển' if move else
                      'Không có dòng luân chuyển: chỉ ghi "Đã đưa lên studio → Stu 1" như một lần đưa lên mới'))
    # nhật ký thao tác
    goto(page, '/panel/audit', wait=2500)
    seen, missing = {}, []
    for obj in ('studio-checkouts', 'loans', 'shipments'):
        page.get_by_label('Đối tượng').fill(obj)
        page.wait_for_timeout(2000)
        page.keyboard.press('Enter')
        page.wait_for_timeout(1500)
        rows = [r for r in page.locator('tbody tr').all_inner_texts() if actor in r and obj in r and _after(r, start)]
        seen[obj] = len(rows)
        if not rows:
            missing.append(obj)
    res.append(Result('LS-02', 'admin', 'Số liệu', 'Nhật ký thao tác có dòng cho xuất studio, cho mượn, vận chuyển (FR-40)',
                      not missing, ', '.join(f'{k}: {v} dòng' for k, v in seen.items())))
    # sửa 1 trường của đơn vị TEST-AUTO rồi xem "Lịch sử chỉnh sửa"
    open_unit(page, code)
    page.get_by_role('link', name='Sửa thông tin').first.click()
    page.wait_for_timeout(2000)
    val = f'{TAG}-{time_mark()}'
    page.get_by_label('Mã vận đơn nhận').fill(val)
    page.get_by_role('button', name='Lưu', exact=True).last.click()
    _confirm_missing(page)
    page.wait_for_timeout(2500)
    log.add('admin', 'Sửa đơn vị', f'Mã vận đơn nhận của {code} → {val}', 'Giữ lại (chỉ là dữ liệu TEST-AUTO)')
    open_unit(page, code)
    t = main_text(page)
    sec = t[t.find('Lịch sử chỉnh sửa'):t.find('Khoản mượn', t.find('Lịch sử chỉnh sửa'))]
    ok = val in sec
    # người dùng chốt 15/12/2026: xem được cũ → mới ở từng món là đạt, không đòi trang Nhật ký thao tác chung phải hiện
    res.append(Result('LS-03', 'admin', 'Số liệu', 'Sửa dữ liệu thì xem lại được giá trị cũ → mới (FR-40)', ok and '→' in sec,
                      'Xem ở mục Lịch sử chỉnh sửa của từng món' if ok and '→' in sec else 'Lịch sử chỉnh sửa không ghi cũ → mới'))
    res.append(Result('LS-04', 'admin', 'Số liệu', 'Sửa thông tin đơn vị: "Lịch sử chỉnh sửa" ghi trường, giá trị cũ → mới, người sửa (FR-40)',
                      ok, ' '.join(sec.split())[:160] if sec else 'Không thấy mục Lịch sử chỉnh sửa'))
    return res


def time_mark():
    import time as _t
    return _t.strftime('%d%m-%H%M')
