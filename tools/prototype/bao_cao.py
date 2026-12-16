# Dựng trang báo cáo phân tích Gắn thẻ cho prototype từ file md (ảnh nhúng sẵn, 1 file duy nhất).
# Sửa docs/phan-tich/gan-the-3-truong-hop.md rồi chạy lại file này (build_reports.py cũng tự gọi).
import base64
import io
import re
from pathlib import Path

import markdown
from PIL import Image

GOC = Path(__file__).resolve().parents[2]
MD = GOC / 'docs' / 'phan-tich' / 'gan-the-3-truong-hop.md'
SRC = GOC.parent / 'Kho BK'
RA = SRC / 'bao-cao-gan-the.html'


def anh(m):
    i = Image.open(MD.parent / m.group(2)).convert('RGB')
    b = io.BytesIO()
    i.save(b, 'JPEG', quality=82, optimize=True)
    d = base64.b64encode(b.getvalue()).decode()
    return f'<figure><img src="data:image/jpeg;base64,{d}" alt="{m.group(1)}" width="{i.width}" height="{i.height}"><figcaption>{m.group(1)}</figcaption></figure>'


def dung():
    s = MD.read_text(encoding='utf-8')
    s = re.sub(r'\n\*\*Tài liệu liên quan:\*\*.*', '', s)                      # link tới repo riêng, người xem ngoài không mở được
    s = re.sub(r'(?<!!)\[([^\]]+)\]\((?!https?:)[^)]+\)', r'\1', s)
    s = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', anh, s)
    h = markdown.markdown(s, extensions=['tables', 'sane_lists'])
    h = h.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
    h = re.sub(r'<p>(<figure>.*?</figure>)</p>', r'\1', h, flags=re.S)
    h = re.sub(r'(</h1>\s*)<p>', r'\1<p class="by">', h, count=1)
    css = re.search(r'<style>.*?</style>', (SRC / 'bao-cao-phan-tich.html').read_text(encoding='utf-8'), re.S).group(0)
    css = css.replace('</style>', 'h3{font-size:15.5px;margin:24px 0 8px}figure{padding:8px}figure img{width:100%;height:auto;display:block;border-radius:10px}'
                      'table{min-width:620px}td:first-child{font-weight:500}\n</style>')
    RA.write_text('<!DOCTYPE html>\n<html lang="vi"><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/>\n'
                  '<title>Báo cáo phân tích trang Gắn thẻ</title>\n'
                  '<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet"/>\n'
                  f'{css}</head><body><div class="wrap"><article class="doc">\n{h}\n</article></div></body></html>\n', encoding='utf-8', newline='\n')
    print('Đã dựng', RA.name, RA.stat().st_size // 1024, 'KB')


if __name__ == '__main__':
    dung()
