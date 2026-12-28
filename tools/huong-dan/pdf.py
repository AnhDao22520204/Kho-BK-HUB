# -*- coding: utf-8 -*-
"""Dựng PDF từ bài hướng dẫn: python tools/huong-dan/pdf.py docs/huong-dan/so-tay-flow.md"""
import pathlib, re, sys
import markdown
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import muc_luc  # noqa: E402
from playwright.sync_api import sync_playwright

CSS = '''body{font:11pt/1.5 "Segoe UI",Arial,sans-serif;color:#1d1d1f}h1{font-size:22pt;border-bottom:4px solid #f5c400;padding-bottom:6px}
h2{font-size:15pt;margin-top:22px;break-after:avoid}h3{break-after:avoid}table{border-collapse:collapse;width:100%;margin:8px 0}th,td{border:1px solid #ddd;padding:5px 8px;text-align:left;vertical-align:top}
th{background:#faf3d3}tr,img,blockquote{break-inside:avoid}img{max-width:100%;max-height:150mm;zoom:.72;border:1px solid #ddd;border-radius:6px}
p:has(+table),p:has(+ol),p:has(+p>img),ol:has(+p>img){break-after:avoid}ol{break-inside:avoid}blockquote{margin:10px 0;padding:6px 12px;background:#f6f5f1;border-left:4px solid #f5c400}'''


def in_pdf(tmp, out):
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        page = b.new_page()
        page.goto(tmp.as_uri(), wait_until='networkidle')
        page.pdf(path=str(out), format='A4', print_background=True,
                 margin={k: '16mm' for k in ('top', 'bottom', 'left', 'right')}, display_header_footer=True, header_template='<span></span>',
                 footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#888"><span class="pageNumber"></span>/<span class="totalPages"></span></div>')
        b.close()


for arg in sys.argv[1:]:
    src = pathlib.Path(arg).resolve()
    body = markdown.markdown(re.sub(r'\[([^\]]+)\]\([\w-]+\.md\)', r'\1', src.read_text(encoding='utf-8')),   # link sang bài khác không dùng được trong PDF
                              extensions=['tables', 'sane_lists'])
    body = re.sub(r'(?:<p>)?<a id="([\w-]+)"></a>(?:</p>)?\s*<h(\d)>', r'<h\2 id="\1">', body)   # mốc rỗng dễ nằm cuối trang trước: gắn id vào tiêu đề
    tmp = src.with_suffix('.tmp.html')                       # để cạnh file md cho đúng đường dẫn ảnh
    out = src.with_suffix('.pdf')
    co_ml = '<!-- toc -->' in body
    trang = {}
    try:
        for lan in range(2 if co_ml else 1):                 # có mục lục: dựng 1 lần để biết số trang, lần 2 điền số trang
            tmp.write_text(f'<!doctype html><html lang="vi"><meta charset="utf-8"><style>{CSS}{muc_luc.CSS}</style>{muc_luc.dung(body, trang)}</html>', encoding='utf-8')
            in_pdf(tmp, out)
            if co_ml and lan == 0:
                import fitz
                with fitz.open(out) as d:
                    trang = {k: v['page'] + 1 for k, v in d.resolve_names().items()}
    finally:
        tmp.unlink(missing_ok=True)
