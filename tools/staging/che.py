# -*- coding: utf-8 -*-
"""Ẩn thông tin nhạy cảm: email đăng nhập, link nội bộ, mã bản ghi, tên người.

  python tools/staging/che.py docs/kiem-thu/*.md      ẩn ngay trong các file .md đã có

Giá trị thật (địa chỉ, tên, mã project) nằm trong .claude/rieng.json ở thư mục làm việc, KHÔNG lên GitHub.
run.py, hub.py, uat_bang.py, uat.py, notes.py gọi che() trước khi ghi, nên báo cáo mới cũng đã ẩn sẵn.
"""
import json, re, sys
from pathlib import Path

F = Path('D:/Downloads/DLH/Kho BK/.claude/rieng.json')
if not F.exists():
    sys.exit(f'Thiếu {F}: file cấu hình riêng (địa chỉ staging, Hub, tên tài khoản) chỉ có trên máy, không có trên GitHub.')
RIENG = json.loads(F.read_text(encoding='utf-8'))
PIC_PHU, QUAN_KHO = RIENG['ten_that']['pic_phu'], RIENG['ten_that']['quan_kho']      # tên hiện trên staging, để so chữ trên trang
_e = re.escape
_ST, _HUB = _e(RIENG['base'].split('//')[1]), _e(RIENG['hub'].split('//')[1])
_KT = '[^\\s)|<"`]'
THAY = [(re.compile(a), b) for a, b in [
    (r'\[([^\]\n]+)\]\(https?://' + _HUB + r'[^)\s]*\)', r'\1'),
    (r'https?://' + _HUB + _KT + '*', '(link Hub nội bộ)'),
    (r'(?:https?://)?' + _ST + '(/' + _KT + '*)', r'\1'),
    (r'(?:https?://)?' + _ST, '(link staging nội bộ)'),
    (r'\b(' + '|'.join(RIENG['email']) + r')@sampleflow\.local', lambda m: 'tài khoản ' + RIENG['email'][m[1]]),
    (r'@sampleflow\.local', '@example.com'),
    (r'\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b', '(mã)'),
    (r'\(?\[ảnh\]\(anh/loi-[^)]*\)\)?', '(ảnh lỗi lưu trên máy)'),
] + [x for that, gia in RIENG['ten'] for x in (
    [(r'(PIC phụ|Quản kho|PIC chính) \(' + _e(that) + r'\)', gia), (r'\b' + _e(that) + r' \((?:PIC phụ|Quản kho)\)', gia)]
    + [(r'(?:\b[Cc]hị )?\b' + _e(that) + r'\b', gia)])]]


def che(t):
    for a, b in THAY:
        t = a.sub(b, t)
    return t


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for f in map(Path, sys.argv[1:]):
        old = f.read_bytes().decode('utf-8'); new = che(old)
        if new != old:
            f.write_bytes(new.encode('utf-8')); print('đã ẩn', f)
