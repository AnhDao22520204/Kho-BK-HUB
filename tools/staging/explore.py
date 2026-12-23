# -*- coding: utf-8 -*-
"""
Công cụ phụ khi viết test: in chữ trên trang (và danh sách nút) bằng phiên đã lưu.

  python tools/staging/explore.py pic_phu /staff /staff/stock
"""
import sys
from playwright.sync_api import sync_playwright
from common import AUTH, goto, main_text


def main(account, paths):
    sys.stdout.reconfigure(encoding='utf-8')
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        ctx = b.new_context(storage_state=str(AUTH / f'{account}.json'), viewport={'width': 1440, 'height': 900})
        page = ctx.new_page()
        for path in paths:
            final = goto(page, path)
            print(f'=== {path} -> {final}')
            print(main_text(page)[:4000])
            btns = page.evaluate("""[...new Set([...document.querySelectorAll('main button, main a[href]')]
                .map(e=>(e.innerText||e.getAttribute('aria-label')||'').trim().replace(/\\s+/g,' ').slice(0,40)
                + (e.getAttribute('href') ? ' -> '+e.getAttribute('href') : '')).filter(Boolean))].join(' | ')""")
            print('--- nút:', btns[:1500])
        b.close()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
