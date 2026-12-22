# Dựng các trang phân tích cho prototype từ file md (ảnh nhúng sẵn, mỗi bài 1 file).
# Sửa file trong docs/phan-tich/ rồi chạy lại file này (build_reports.py cũng tự gọi).
import base64
import io
import re
from pathlib import Path

import sys

import markdown
from PIL import Image

GOC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(GOC / 'tools' / 'huong-dan'))
import muc_luc  # noqa: E402
MD = GOC / 'docs' / 'phan-tich'
BAI = [('../huong-dan/so-tay-flow.md', 'huong-dan-flow.html', 'Hướng dẫn sử dụng BK HUB theo flow'),
       ('gan-the-3-truong-hop.md', 'bao-cao-gan-the.html', 'Phân tích trang Gắn thẻ'),
       ('san-pham.md', 'phan-tich-san-pham.html', 'Phân tích trang Sản phẩm và Chi tiết sản phẩm'),
       ('don-vi.md', 'phan-tich-don-vi.html', 'Phân tích trang Đơn vị và Chi tiết đơn vị'),
       ('lay-hang-tu-nhom.md', 'phan-tich-lay-hang.html', 'Phân tích lấy hàng từ nhóm')]
SRC = GOC.parent / 'Kho BK'


def anh(m):
    i = Image.open(anh.goc / m.group(2)).convert('RGB')
    b = io.BytesIO()
    i.save(b, 'JPEG', quality=82, optimize=True)
    d = base64.b64encode(b.getvalue()).decode()
    return f'<figure><img src="data:image/jpeg;base64,{d}" alt="{m.group(1)}" width="{i.width}" height="{i.height}"><figcaption>{m.group(1)}</figcaption></figure>'


def dung(md, ra, ten):
    anh.goc = (MD / md).parent
    s = (MD / md).read_text(encoding='utf-8')
    s = re.sub(r'\n\*\*Tài liệu liên quan:\*\*.*', '', s)                      # link tới repo riêng, người xem ngoài không mở được
    s = re.sub(r'(?<!!)\[([^\]]+)\]\((?!https?:|#)[^)]+\)', r'\1', s)
    s = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', anh, s)
    h = markdown.markdown(s, extensions=['tables', 'sane_lists'])
    h = muc_luc.dung(h)
    h = h.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
    h = re.sub(r'<p>(<figure>.*?</figure>)</p>', r'\1', h, flags=re.S)
    h = re.sub(r'(</h1>\s*)<p>', r'\1<p class="by">', h, count=1)
    css = re.search(r'<style>.*?</style>', (SRC / 'bao-cao-phan-tich.html').read_text(encoding='utf-8'), re.S).group(0)
    css = css.replace('</style>', 'h3{font-size:15.5px;margin:24px 0 8px}figure{padding:8px}figure img{max-width:100%;width:auto;height:auto;display:block;margin:0 auto;border-radius:10px}'
                      'table{min-width:620px}td:first-child{font-weight:500}html{scroll-behavior:smooth}[id]{scroll-margin-top:16px}a[href^="#"]{color:#9a6b00}' + muc_luc.CSS + '\n</style>')
    (SRC / ra).write_text('<!DOCTYPE html>\n<html lang="vi"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>\n'
                  f'<title>{ten}</title>\n'
                  '<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet"/>\n'
                  f'{css}</head><body><div class="wrap"><article class="doc">\n{h}\n</article></div></body></html>\n', encoding='utf-8', newline='\n')
    print('Đã dựng', ra, (SRC / ra).stat().st_size // 1024, 'KB')


if __name__ == '__main__':
    for b in BAI:
        dung(*b)
