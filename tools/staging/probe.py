# -*- coding: utf-8 -*-
"""
Công cụ phụ khi viết test: chạy một chuỗi thao tác ngắn rồi in kết quả.

  python tools/staging/probe.py admin /panel/borrowers "click:Thêm người mượn" dump

Thao tác:
  click:CHỮ            bấm phần tử có đúng chữ đó (nút, link, mục chọn)
  clickrole:ROLE:CHỮ   bấm theo vai trò (option, button, menuitem...)
  fill:NHÃN|GỢI Ý=GIÁ TRỊ   gõ vào ô có nhãn hoặc placeholder đó
  press:PHÍM           nhấn phím (Enter, Escape...)
  wait:MS              chờ
  dump                 in chữ của trang
  dialog               in chữ của hộp thoại đang mở
  opts                 in các lựa chọn đang hiện (role=option / listbox)
  inputs               in các ô nhập đang hiện
  shot:TÊN             chụp màn hình vào scratchpad
Thao tác GHI DỮ LIỆU (bấm Lưu, Tạo...) chỉ được dùng khi đã định ghi.
"""
import sys
from playwright.sync_api import sync_playwright
from common import AUTH, goto, main_text

SHOT = 'C:/Users/DELL/AppData/Local/Temp/claude/s/108657929550/scratchpad/'


def run(page, step):
    kind, _, arg = step.partition(':')
    if kind == 'click':
        page.get_by_text(arg, exact=True).first.click()
    elif kind == 'clickrole':
        role, _, name = arg.partition(':')
        page.get_by_role(role, name=name).first.click()
    elif kind == 'fill':
        label, _, value = arg.partition('=')
        loc = page.get_by_label(label)
        if loc.count() == 0:
            loc = page.get_by_placeholder(label)
        loc.first.fill(value)
    elif kind == 'press':
        page.keyboard.press(arg)
    elif kind == 'wait':
        page.wait_for_timeout(int(arg))
    elif kind == 'dump':
        print(main_text(page)[:3500])
    elif kind == 'dialog':
        d = page.locator('[role=dialog]')
        print(d.last.inner_text()[:3000] if d.count() else '(không có hộp thoại)')
    elif kind == 'opts':
        print(page.evaluate("""[...document.querySelectorAll('[role=option],[role=menuitem],[cmdk-item]')]
            .map(o=>o.innerText.trim().replace(/\\s+/g,' ')).slice(0,60).join(' | ')"""))
    elif kind == 'inputs':
        print(page.evaluate("""[...document.querySelectorAll('input,textarea,select,[role=combobox]')]
            .filter(e=>e.offsetParent).map(e=>e.tagName+'['+(e.type||e.getAttribute('role')||'')+'] id='+e.id
            +' ph='+(e.placeholder||'')+' aria='+(e.getAttribute('aria-label')||'')
            +' label='+((e.labels&&e.labels[0]&&e.labels[0].innerText)||'')).join('\\n')"""))
    elif kind == 'shot':
        page.screenshot(path=SHOT + arg + '.png')
    page.wait_for_timeout(500)


def main(account, path, steps):
    sys.stdout.reconfigure(encoding='utf-8')
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        ctx = b.new_context(storage_state=str(AUTH / f'{account}.json'), viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        print('->', goto(page, path))
        for s in steps:
            print(f'## {s}')
            try:
                run(page, s)
            except Exception as e:
                print('LỖI:', str(e).splitlines()[0])
                break
        b.close()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
