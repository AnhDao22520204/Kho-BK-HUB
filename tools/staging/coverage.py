# -*- coding: utf-8 -*-
"""
Phần "Chưa test" của báo cáo: lấy mọi mã trong 4 file kịch bản, trừ các mã đã có kết quả, nêu lý do.
Xem nhanh: python tools/staging/coverage.py
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import HUB, RESULT_DIR

SCRIPTS = [('Admin', '01-admin.md', 'AD'), ('Quản kho', '02-quan-kho.md', 'QK'),
           ('PIC chính', '03-pic-chinh.md', 'PC|ST|TN'), ('PIC phụ', '04-pic-phu.md', 'PP')]

# mã trong kịch bản: (các) mã trong báo cáo đã kiểm đúng việc đó
COVERED = {
    'AD-14': 'PC-05', 'AD-20': 'CB-03', 'AD-21': 'CB-04', 'AD-26': 'CB-09', 'AD-27': 'CB-12', 'AD-29': 'CB-11', 'AD-83': 'MF-15',
    'QK-07': 'TC-10', 'QK-18': 'CB-03', 'QK-24': 'MF-04', 'QK-25': 'MF-01', 'QK-27': 'MF-04', 'QK-28': 'MF-13', 'QK-34': 'PP-16a', 'QK-34s': 'ST-10',
    'QK-40': 'PP-16a', 'QK-42': 'MF-15', 'QK-49': 'PC-60',
    'PC-08': 'PC-07', 'PC-18': 'PP-10*', 'PC-23': 'MF-10', 'PC-26': 'MF-11', 'PC-29': 'ST-09', 'PC-30': 'MF-09', 'PC-32': 'MF-12a',
    'PC-35': 'MF-12b', 'PC-36': 'MF-13', 'PC-39': 'MF-01', 'PC-41': 'PP-20a', 'PC-42': 'BR-ảnh', 'PC-43': 'RK-05b', 'PC-47': 'PP-20b',
    'PC-51': 'RK-01', 'PC-52': 'RK-02', 'PC-53': 'RK-03c', 'PC-54': 'RK-04', 'PC-55a': 'RK-06', 'PC-55b': 'RK-05b', 'PC-64': 'MF-14',
    'PP-16': 'PP-16b', 'PP-16s': 'ST-02', 'PP-17': 'PP-17c', 'PP-20': 'PP-20b', 'PP-26': 'LS-01', 'ST-12': 'ST-12a',
}
ASK = 'Cần bạn đồng ý trước: đổi cấu hình, tài khoản hoặc danh mục thật, người khác trên staging bị ảnh hưởng'
HAND = 'Cần người làm tay hoặc thiết bị thật: máy quét RFID, điện thoại, tài khoản và mật khẩu khác, link mượn của khách'
TODO = 'Máy làm được, chưa viết script'
RARE = 'Đã có script, chỉ chạy khi staging có bản mới (món thử rời kho hẳn, không hoàn tác được)'
EMPTY = 'Đã có script, lần này không chạy tới'
TAY = 'Đã thử riêng, kết quả ghi ở cột cuối của kịch bản (bộ tự động không chạy lại)'


def _codes(prefix, *nums):
    return [f'{prefix}-{n:02d}' for n in nums]


REASON = {c: ASK for c in
          _codes('AD', 6, 7, 9, 10, 11, 12, 13, 16, 17, 19, 24, 25, 34, 36, 37, 40, 41, 42, 43, 44, 47, 50, 54, 55, 56, 57, 60, 61, 63, 65, 67, 70, 71, 73)
          + _codes('QK', 4, 19, 37, 46) + _codes('PC', 62, 63) + _codes('PP', 9, 19)}
REASON |= {c: HAND for c in
           _codes('AD', 2, 3, 5, 22, 31, 32, 33, 76, 77) + _codes('QK', 29, 47, 48) + _codes('PC', 9, 12, 16, 17, 20, 21, 31, 38, 55) + _codes('PP', 10, 11, 12)}


def all_cases():
    """[(vai, mã, nội dung)] lấy từ các bảng kịch bản (bảng có cột Loại)."""
    out = []
    for role, f, pre in SCRIPTS:
        seen = set()
        for l in (HUB / 'docs' / 'kiem-thu' / f).read_text(encoding='utf-8').split('\n'):
            m = re.match(rf'^\| ((?:{pre})-\d+[a-z]?) \| (Đúng|Chặn|Biên|Quyền|Số liệu) \| (.*?) \| ', l)
            if m and m.group(1) not in seen:
                seen.add(m.group(1))
                out.append((role, m.group(1), re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', m.group(3))))      # bỏ link, vì báo cáo nằm ở thư mục khác
    return out


def da_thu():
    """Mã đã có kết quả kèm ngày ở cột cuối: **Đạt** (29/12/2026) …"""
    t = '\n'.join((HUB / 'docs' / 'kiem-thu' / f).read_text(encoding='utf-8') for _, f, _ in SCRIPTS)
    return set(re.findall(r'^\| (\w\w-\d+[a-z]?) \| (?:Đúng|Chặn|Biên|Quyền|Số liệu) \|.*\| \*\*(?:Đạt|Không đạt)\*\* \(\d\d/\d\d/2026\)[^|]*\|$', t, re.M))


def split(done):
    """done: tập mã có trong báo cáo. Trả (số đã test theo vai, {lý do: [(mã, nội dung)]})."""
    base = {re.sub(r'\*$', '', d) for d in done} | set(done)
    tested, left, tay = {}, {}, da_thu()
    for role, c, text in all_cases():
        t = tested.setdefault(role, [0, 0])
        t[1] += 1
        via = COVERED.get(c)
        if c in base or via in base:
            t[0] += 1
            continue
        why = RARE if via and via.startswith('RK') else EMPTY if via else TAY if c in tay else REASON.get(c, TODO)
        left.setdefault(why, []).append((c, text))
    return tested, left


def section(done):
    tested, left = split(done)
    a, b = sum(t[0] for t in tested.values()), sum(t[1] for t in tested.values())
    L = ['## Chưa test', '', f'4 kịch bản có **{b}** trường hợp. Lần này máy kiểm **{a}**, còn **{b - a}** chưa kiểm.', '',
         '| Kịch bản | Đã kiểm | Tổng |', '|---|---|---|'] + [f'| {r} | {x} | {y} |' for r, (x, y) in tested.items()] + ['']
    for why in (ASK, HAND, TODO, RARE, EMPTY, TAY):
        if left.get(why):
            L += [f'<details><summary><b>{why}</b> ({len(left[why])})</summary>', '', '| Mã | Trường hợp |', '|---|---|']
            L += [f'| {c} | {t} |' for c, t in left[why]] + ['', '</details>', '']
    return L


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    t = (RESULT_DIR / 'moi-nhat.md').read_text(encoding='utf-8')
    print('\n'.join(section(set(re.findall(r'^\| (\S+) \| [^|]+ \| [^|]+ \| (?:✅|❌|⚠️)', t, re.M)))))
