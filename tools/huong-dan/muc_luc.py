# -*- coding: utf-8 -*-
"""Mục lục kiểu khóa luận: Phần 1. TÊN PHẦN ......... 3, mục con thụt vào.
Trong file md, đặt danh sách mục lục giữa <!-- toc --> và <!-- /toc -->: GitHub vẫn hiện danh sách đó,
còn trang web và PDF thay bằng mục lục dựng từ các tiêu đề có <a id="...">."""
import re

CSS = ('.toc{margin:6px 0 22px}.toc a{display:flex;align-items:baseline;gap:0;color:inherit!important;text-decoration:none;padding:4px 0;line-height:1.45}'
       '.toc a:hover .ten{text-decoration:underline}.toc .so{flex:none;width:4.2em}.toc .t1{font-weight:700;margin-top:6px}.toc .t1 .so{width:4.2em}'
       '.toc .t1 .ten{text-transform:uppercase}.toc .t2{padding-left:1.6em}.toc .t2 .so{width:2.8em}'
       '.toc .ten{flex:none;max-width:78%}.toc .ch{flex:1;border-bottom:1.5px dotted #9a9a9a;margin:0 6px;min-width:12px;transform:translateY(-4px)}'
       '.toc .pg{flex:none;min-width:1.6em;text-align:right}.toc .ch:empty+.pg:empty{display:none}.toc.web .ch{visibility:hidden}h2.ml{text-align:center;letter-spacing:.5px}')

TIEU_DE = re.compile(r'(?:<p>)?<a id="([\w-]+)"></a>(?:</p>)?\s*<h([23])>(.*?)</h\2>|<h([23]) id="([\w-]+)">(.*?)</h\4>', re.S)


def muc(html):
    """Các tiêu đề có mốc: [(id, cấp, số, tên)]."""
    ra = []
    for m in TIEU_DE.finditer(html):
        i, cap, chu = (m.group(1), m.group(2), m.group(3)) if m.group(1) else (m.group(5), m.group(4), m.group(6))
        chu = re.sub(r'<[^>]+>', '', chu).strip()
        so, _, ten = chu.partition(' ')
        if not re.fullmatch(r'[\d.]+', so):
            continue
        ra.append((i, int(cap) - 1, so.rstrip('.') + '.', ten))
    return ra


def dung(html, trang=None):
    """Thay khối <!-- toc --> ... <!-- /toc --> bằng mục lục. trang: {id: số trang} cho PDF; None thì là bản web."""
    if '<!-- toc -->' not in html:
        return html
    dong = []
    for i, cap, so, ten in muc(html):
        so = f'Phần {so}' if cap == 1 else so
        pg = '' if trang is None else str(trang.get(i, ''))
        dong.append(f'<a class="t{cap}" href="#{i}"><span class="so">{so}</span><span class="ten">{ten}</span><span class="ch"></span><span class="pg">{pg}</span></a>')
    nav = f'<nav class="toc{" web" if trang is None else ""}">' + ''.join(dong) + '</nav>'
    html = html.replace('<h2>Mục lục</h2>', '<h2 class="ml">MỤC LỤC</h2>', 1)
    return re.sub(r'<!-- toc -->.*?<!-- /toc -->', lambda _: nav, html, flags=re.S)
