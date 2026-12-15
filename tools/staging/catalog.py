# -*- coding: utf-8 -*-
"""
Danh mục của Admin: thêm, thêm trùng, sửa, xoá trên mục TEST-AUTO; tự dọn sau khi xong.
  AD-48, AD-49  Thương hiệu       AD-45, AD-46  Shop
  AD-64         Vị trí studio     AD-04         Chưa đăng nhập thì không mở được trang cấu hình
"""
import re
from common import BASE, Result, goto, main_text, TAG
from cases import toast

BRAND, SHOP, STUDIO = f'{TAG} Thương hiệu', f'{TAG} Shop', f'{TAG} Stu'
SHOP_ID = '999999990001'          # mã giả, không trùng shop nào


def _add(p, path, button, fields):
    """Mở hộp thoại thêm, điền, bấm nút. Trả câu báo (rỗng nếu hộp thoại đóng lại, tức là đã lưu)."""
    goto(p, path)
    p.locator('main').get_by_role('button', name=button, exact=True).first.click()
    p.wait_for_timeout(900)
    d = p.locator('[role=dialog]').last
    for label, value in fields.items():
        d.get_by_label(label, exact=True).first.fill(value)
    d.get_by_role('button', name=re.compile('^Thêm')).last.click()
    p.wait_for_timeout(2200)
    still = p.locator('[role=dialog]')
    if not still.count():
        return ''
    text = ' '.join(still.last.inner_text().split())
    return (toast(p) + ' ' + text).strip()[:220]


def _has(p, path, name):
    goto(p, path)
    box = p.locator('main input[type=text], main input[type=search]')
    if box.count() and 'shops' in path:
        box.first.fill(name)
        p.wait_for_timeout(1500)
    return p.locator('main').get_by_text(name, exact=True).count()


def _row(p, name):
    return p.locator('main tr, main li').filter(has=p.get_by_text(name, exact=True)).first


def _delete(p, path, name):
    """Chỉ xoá mục có tên bắt đầu bằng TEST-AUTO."""
    assert name.startswith(TAG)
    if not _has(p, path, name):
        return True
    r = _row(p, name)
    b = r.get_by_role('button', name=re.compile('^(Xoá|Xóa)$'))
    if not b.count():
        r.get_by_role('button').last.click()
        p.wait_for_timeout(600)
        b = p.locator('[role=menuitem]').filter(has_text=re.compile('Xoá|Xóa'))
    b.first.click()
    p.wait_for_timeout(900)
    d = p.locator('[role=alertdialog],[role=dialog]')
    if d.count():
        d.last.get_by_role('button', name=re.compile('Xoá|Xóa')).last.click()
    p.wait_for_timeout(2000)
    return not _has(p, path, name)


def _crud(p, log, out, what, path, button, name, fields, dup, codes):
    """Thêm → thêm trùng → xoá. codes = (mã thêm/xoá, mã trùng)."""
    add, again = codes
    R = lambda *a: out.append(Result(a[0], 'admin', *a[1:]))
    _delete(p, path, name)                                  # dọn phần sót của lần chạy trước
    _delete(p, path, dup[0])
    msg = _add(p, path, button, fields)
    ok = bool(_has(p, path, name))
    if ok:
        log.add('admin', f'Thêm {what}', name, 'Xoá ở bước cuối')
    try:
        if ok and again:
            m2 = _add(p, path, button, dup[1])
            made = dup[0] != name and _has(p, path, dup[0]) or _has(p, path, name) > 1
            if made:
                log.add('admin', f'Thêm {what} trùng', dup[0], 'Xoá ở bước cuối')
            R(again, 'Chặn', f'Thêm {what} trùng ({dup[2]}): bị chặn hoặc cảnh báo', None if made else True,
              f'Hệ thống vẫn tạo thêm "{dup[0]}", không cảnh báo. Cần chốt có chặn không' if made else 'Bị chặn' + (f', báo: {m2[:130]}' if m2 else ', không thấy câu báo'))
    finally:
        gone = _delete(p, path, dup[0]) & _delete(p, path, name)
        if ok:
            log.add('admin', f'Xoá {what}', name, '(đây là bước hoàn tác)' if gone else 'CHƯA xoá được, cần xoá tay')
    R(add, 'Đúng', f'Thêm rồi xoá {what} không có sản phẩm', True if ok and gone else None,
      'Thêm được, xoá được' if ok and gone else f'Thêm: {"được" if ok else "không thấy trong danh sách " + msg[:120]}; xoá: {"được" if gone else "chưa được"}')


def no_login(p):
    ctx = p.context.browser.new_context()                   # cửa sổ mới, không có phiên đăng nhập
    try:
        g, got = ctx.new_page(), []
        for path in ('/panel/config', '/head/stock', '/staff/mine/units'):
            g.goto(BASE + path, wait_until='domcontentloaded')
            g.wait_for_timeout(3500)
            got.append((path, g.url.replace(BASE, '')))
    finally:
        ctx.close()
    bad = [a for a, b in got if not b.startswith('/login')]
    return Result('AD-04', 'admin', 'Quyền', 'Chưa đăng nhập mà dán thẳng link thì về trang đăng nhập', not bad,
                  'Cả 3 link (Cấu hình, Tồn kho, Đơn vị) đều về trang đăng nhập' if not bad else 'Vẫn mở được: ' + ', '.join(bad))


def run(p, log):
    p.set_default_timeout(12000)
    out = []
    jobs = [
        (('AD-48', 'AD-49'), lambda: _crud(p, log, out, 'thương hiệu', '/panel/brands', 'Thêm thương hiệu', BRAND, {'Tên': BRAND},
                                           (BRAND.replace('Thương hiệu', 'thương hiệu'), {'Tên': BRAND.replace('Thương hiệu', 'thương hiệu')}, 'chỉ khác hoa / thường'), ('AD-48', 'AD-49'))),
        (('AD-45', 'AD-46'), lambda: _crud(p, log, out, 'shop', '/panel/shops', 'Thêm shop', SHOP, {'Tên': SHOP, 'Id shop Shopee': SHOP_ID},
                                           (SHOP + ' 2', {'Tên': SHOP + ' 2', 'Id shop Shopee': SHOP_ID}, 'trùng Id shop Shopee'), ('AD-45', 'AD-46'))),
        (('AD-64',), lambda: _crud(p, log, out, 'vị trí studio', '/panel/studios', 'Thêm vị trí studio', STUDIO, {'Tên': STUDIO},
                                   (STUDIO, None, ''), ('AD-64', None))),
        (('AD-04',), lambda: out.append(no_login(p))),
    ]
    for codes, fn in jobs:
        try:
            fn()
        except Exception as e:
            have = {r.tc for r in out}
            for c in codes:
                if c not in have:
                    out.append(Result(c, 'admin', 'Lỗi chạy', 'Script không chạy hết', None, str(e).splitlines()[0][:180]))
    p.set_default_timeout(30000)
    return out
