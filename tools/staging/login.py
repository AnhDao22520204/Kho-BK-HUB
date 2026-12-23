# -*- coding: utf-8 -*-
"""
Lưu phiên đăng nhập staging BK HUB cho một tài khoản test.

  python tools/staging/login.py pic_phu      (admin | quan_kho | lucky | pic_phu)
  python tools/staging/login.py hub        Syncore Hub, để harness tự log lỗi thành việc

Script mở một cửa sổ Edge ở trang đăng nhập. NGƯỜI DÙNG tự gõ email và mật khẩu.
Khi đã vào được hệ thống, script lưu phiên (cookie) vào máy rồi tự đóng.
Không có mật khẩu nào nằm trong script hay trên GitHub; file phiên nằm ngoài repo.
"""
import sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).parent))
from che import RIENG

BASE = RIENG['base']
AUTH = Path('D:/Downloads/DLH/Kho BK/.claude/staging-auth')
ACCOUNTS = ('admin', 'quan_kho', 'lucky', 'pic_phu', 'hub')
HUB, WS = RIENG['hub'], RIENG['ws']


def main(name):
    sys.stdout.reconfigure(encoding='utf-8')
    if name not in ACCOUNTS:
        sys.exit(f'Tài khoản phải là một trong: {", ".join(ACCOUNTS)}')
    base, inside = (HUB, (f'/{WS}',)) if name == 'hub' else (BASE, ('/panel', '/head', '/staff'))
    AUTH.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge', headless=False)
        ctx = b.new_context(viewport={'width': 1280, 'height': 860})
        page = ctx.new_page()
        page.goto(f'{base}/?next_path=/{WS}/' if name == 'hub' else f'{base}/login')
        page.wait_for_timeout(2500)
        page.evaluate("""n => { const d=document.createElement('div');
            d.textContent='Đăng nhập tài khoản: '+n+' (cửa sổ tự đóng khi xong)';
            d.style.cssText='position:fixed;top:0;left:0;right:0;z-index:99999;background:#111;color:#fff;font:600 15px sans-serif;padding:10px;text-align:center';
            document.body.appendChild(d); }""", name)
        end = time.time() + 600
        print(f'Đang chờ đăng nhập {name}...', flush=True)
        while time.time() < end:
            urls = [pg.url.replace(base, '') for pg in ctx.pages]
            hit = [u for u in urls if u.startswith(inside)]
            if hit:
                page.wait_for_timeout(2000)
                ctx.storage_state(path=str(AUTH / f'{name}.json'))
                print(f'Đã lưu phiên {name}: vào {hit[0]}', flush=True)
                b.close()
                return
            if int(time.time()) % 10 == 0:
                print('  trang đang mở:', urls, flush=True)
            page.wait_for_timeout(1000)   # phải chờ bằng Playwright để trang cập nhật URL
        b.close()
        sys.exit('Hết 10 phút mà chưa đăng nhập xong.')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '')
