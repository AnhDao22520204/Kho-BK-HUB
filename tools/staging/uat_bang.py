# -*- coding: utf-8 -*-
"""Bảng "Kết quả UAT" trong ket-qua/moi-nhat.md: ghép mỗi bước UAT với kết quả đã có.

Nguồn: (1) uat_ket_qua.json do uat.py ghi; (2) mã harness trong các báo cáo ket-qua/<ngày>-<giờ>.md, lấy lần chạy được gần nhất.
run.py gọi section() mỗi lần viết báo cáo nên bảng không mất. Chạy tay: python tools/staging/uat_bang.py (ghi lại vào moi-nhat.md).
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
KT = HERE.parent.parent / 'docs' / 'kiem-thu'
VAI = {'AD': ('Admin', '01-admin.md'), 'QK': ('Quản kho', '02-quan-kho.md'), 'PC': ('PIC chính', '03-pic-chinh.md'), 'PP': ('PIC phụ', '04-pic-phu.md')}
sys.path.insert(0, str(HERE))
import notes
from che import che

MARK = {'dat': '✅ Đạt', 'loi': '❌ Không đạt', 'xem': '⚠️ Cần xem', 'chua': '⏳ Chưa làm'}

# bước → mã harness (bước nào có trong uat_ket_qua.json thì ưu tiên kết quả ở đó)
MA = {
    'AD-02.4': 'QK-03 PC-04 PC-05 PC-06 PP-02 PP-03 PP-04 PP-05 PP-07', 'AD-04.4': 'AD-39', 'AD-04.5': 'AD-53 AD-59', 'AD-05.2': 'AD-66 AD-69',
    'AD-07.1': 'LS-01', 'AD-07.2': 'LS-04', 'AD-07.3': 'LS-02 AD-78 AD-79', 'AD-07.4': 'LS-03', 'AD-07.5': 'LS-01 LS-02', 'AD-07.6': 'ST-06/admin',
    'QK-01.1': 'QK-08 QK-09', 'QK-01.2': 'QK-08 QK-09 QK-20 QK-23', 'QK-01.3': 'QK-10 QK-39', 'QK-01.4': 'QK-38',
    'QK-02.1': 'ST-10', 'QK-02.2': 'ST-10 ST-04', 'QK-02.3': 'ST-06b', 'QK-02.4': 'ST-09',
    'QK-03.2': 'MF-01 MF-02 MF-03', 'QK-03.3': 'MF-04', 'QK-03.4': 'QK-26', 'QK-04.1': 'CB-01 CB-03 QK-16', 'QK-04.2': 'CB-09 CB-10 CB-11', 'QK-04.3': 'RK-06 RK-03b',
    'QK-04.5': 'CB-04 CB-05 CB-06', 'QK-06.1': 'QK-12 QK-38', 'QK-06.2': 'MF-15', 'QK-07.1': 'QK-03',
    'PC-01.1': 'PC-01 PC-05', 'PC-01.2': 'PC-04 PC-02', 'PC-01.4': 'PC-04 PC-05 PC-06', 'PC-02.1': 'PP-10*', 'PC-02.4': 'PP-10*', 'PC-02.6': 'AD-53',
    'PC-03.1': 'ST-01 MF-10', 'PC-03.2': 'ST-10', 'PC-03.3': 'ST-02', 'PC-03.4': 'ST-04', 'PC-03.5': 'ST-03', 'PC-03.6': 'ST-05', 'PC-03.8': 'PP-16b MF-11', 'PC-03.9': 'ST-09', 'PC-03.10': 'PP-16b ST-11', 'PC-03.14': 'ST-13',
    'PC-05.2': 'MF-12b', 'PC-05.3': 'PC-36* MF-12d', 'PC-06.1': 'PP-20a', 'PC-06.2': 'BR-ảnh', 'PC-06.3': 'RK-05b RK-05d', 'PC-06.5': 'PP-20b', 'PC-06.6': 'AD-59',
    'PC-07.1': 'RK-03a RK-03c', 'PC-07.2': 'RK-03b', 'PC-07.3': 'RK-07 RK-08', 'PC-07.4': 'RK-01 RK-01b RK-06 RK-06b', 'PC-07.5': 'RK-02', 'PC-07.6': 'RK-04',
    'PC-08.1': 'PC-56', 'PC-08.2': 'PC-58', 'PC-08.3': 'QK-41 RK-05e', 'PC-08.4': 'CB-01 CB-10 CB-12', 'PC-09.1': 'PC-61',
    'PP-02.1': 'PP-10*', 'PP-02.2': 'PP-25', 'PP-03.1': 'PP-16a', 'PP-03.2': 'ST-02 ST-03', 'PP-03.3': 'PP-16b', 'PP-03.5': 'ST-11',
    'PP-04.1': 'PP-17a', 'PP-04.2': 'PP-18', 'PP-04.4': 'PP-17c', 'PP-05.1': 'PP-02 PP-03', 'PP-05.2': 'PP-07', 'PP-05.3': 'PP-04 PP-08', 'PP-05.4': 'PP-06', 'PP-05.6': 'RK-03a RK-03b', 'PP-06.2': 'PP-24a PP-24c',
}
CHUA = {
    'AD-02.2': 'Tạo tài khoản mới rồi đăng nhập phải gõ mật khẩu. Harness không gõ mật khẩu, nên Admin làm tay',
    'AD-02.3': 'Cần tài khoản TEST ở bước 2. Không đổi vai, không khoá tài khoản của người đang dùng',
    'QK-04.4': 'Phải chờ tới 8 giờ sáng, xem chuông 2 ngày liền',
    'PC-02.2': 'Form Gắn thẻ chỉ nhận thẻ quét từ máy cầm tay, không gõ mã được',
    'PC-02.3': 'Như bước 2: cần máy cầm tay',
    'PC-05.7': 'Không tạo phiếu quá hạn: hệ thống nhắc qua Zalo tới số điện thoại trong hồ sơ người mượn. Cần một số thật của nhóm để thử',
    'PP-01.1': 'Cần máy cầm tay và 20 thẻ thật', 'PP-01.2': 'Cần máy cầm tay và 20 thẻ thật', 'PP-01.3': 'Cần người thật bấm giờ',
    'PP-01.4': 'Cần thẻ đã quét từ máy cầm tay', 'PP-01.5': 'Phần quét cần máy cầm tay. Riêng form nhập trên màn hình điện thoại đã đạt (PP-13)',
}


def steps():
    """[(mã kịch bản, tên, số bước, việc cần làm)] đọc thẳng từ tài liệu UAT."""
    out = []
    for _, f in VAI.values():
        uc = ten = None
        for l in (KT / 'uat' / f).read_text(encoding='utf-8').split('\n'):
            if m := re.match(r'## UAT-(\w\w-\d\d) · (.+)', l):
                uc, ten = m.groups()
            elif uc and (m := re.match(r'\| *(\d+) *\| *(.+?) *\|', l)):
                out.append((uc, ten, int(m.group(1)), m.group(2)))
    return out


def codes():
    """{mã hoặc mã/tài khoản: (trạng thái, ghi chú, ngày giờ)}: lần chạy được gần nhất của từng mã."""
    acc_of = {'Admin': 'admin', 'Quản kho': 'quan_kho', 'PIC chính': 'lucky', 'PIC phụ': 'pic_phu'}
    got = {}
    for f in sorted((KT / 'ket-qua').glob('20*.md'), reverse=True):
        acc, when = '', f'{f.stem[8:10]}/{f.stem[5:7]} {f.stem[11:13]}:{f.stem[13:15]}'
        for l in f.read_text(encoding='utf-8').split('\n'):
            if l.startswith('## '):
                acc = next((v for k, v in acc_of.items() if l[3:].startswith(k)), '')
            c = l.split(' | ')
            if not acc or len(c) != 5:
                continue
            k = next((k for k, v in MARK.items() if c[3].strip() == v), None)
            note = c[4].rstrip().removesuffix('|').split('<br>')[0].strip()
            if not k or re.search(r'không chạy hết|Script không|Timeout|\bNone\b|không đọc được số', note):
                continue
            tc = c[0][2:].strip()
            for key in (tc, f'{tc}/{acc}'):
                got.setdefault(key, (k, note, when))
    return got


def table():
    own = json.loads((HERE / 'uat_ket_qua.json').read_text(encoding='utf-8')) if (HERE / 'uat_ket_qua.json').exists() else {'buoc': {}, 'ghi': []}
    got, out = codes(), []
    for uc, ten, n, viec in steps():
        key = f'{uc}.{n}'
        if o := own['buoc'].get(key):
            st, src = {True: 'dat', False: 'loi', None: 'xem'}[o['ok']], f'UAT {o["luc"]}'
            note = o['note']
        elif key in MA:
            r = [(c, got.get(c)) for c in MA[key].split()]
            miss = [c for c, v in r if not v]
            have = [(c, v) for c, v in r if v]
            st = next((s for s in ('loi', 'xem') if any(v[0] == s for _, v in have)), 'dat' if have and not miss else 'xem')
            worst = [(c, v) for c, v in have if v[0] == st] or have
            note = '; '.join(f'{v[1][:170]}' for _, v in (worst if st != 'dat' else worst[:1])) + (f'. Chưa có kết quả mã {", ".join(miss)}' if miss else '')
            src = ', '.join(c.split('/')[0] for c, _ in r) + (f' ({max(v[2] for _, v in have)})' if have else '')
        else:
            st, note, src = 'chua', CHUA.get(key, 'Chưa có bước tự động'), ''
        out.append((uc, ten, n, viec, st, note.replace('|', '/'), src))
    return out, own


def section():
    rows, own = table()
    cnt = lambda rs: {k: sum(r[4] == k for r in rs) for k in MARK}
    c = cnt(rows)
    L = ['## Kết quả UAT', '',
         f'Đã rà hết **{len(rows)}** bước trong [docs/kiem-thu/uat](../uat/README.md): Đạt **{c["dat"]}** · Không đạt **{c["loi"]}** · Cần xem **{c["xem"]}** · Chưa làm **{c["chua"]}**.', '',
         'Đây là phần máy chạy thử trước. Người nghiệm thu của từng vai vẫn phải tự làm và ký. "Cần xem" là chỗ cần nhóm chốt hoặc cần người xem bằng mắt. "Chưa làm" có ghi lý do.', '',
         '| Vai | Số bước | Đạt | Không đạt | Cần xem | Chưa làm |', '|---|---|---|---|---|---|']
    for k, (vai, _) in VAI.items():
        rs = [r for r in rows if r[0].startswith(k)]; x = cnt(rs)
        L.append(f'| {vai} | {len(rs)} | {x["dat"]} | {x["loi"]} | {x["xem"]} | {x["chua"]} |')
    for k, (vai, f) in VAI.items():
        L += ['', f'### UAT {vai}', '', '| Bước | Việc | Kết quả | Thấy gì | Nguồn |', '|---|---|---|---|---|']
        last = ''
        for uc, ten, n, viec, st, note, src in rows:
            if uc.startswith(k):
                if uc != last:
                    L.append(f'| **[{uc}](../uat/{f})** | **{ten}** | | | |'); last = uc
                note = notes.detail(f'UAT-{uc}.{n}', MARK[st], note) if st == 'loi' else note
                L.append(f'| {uc}.{n} | {viec} | {MARK[st]} | {note} | {src} |')
    if own['ghi']:
        L += ['', '### Dữ liệu bộ UAT đã ghi lên staging', '', 'Toàn bộ trên dữ liệu TEST-AUTO. Cột cuối cho biết đã trả lại chưa.', '',
              '| Giờ | Tài khoản | Việc | Trên cái gì | Trả lại |', '|---|---|---|---|---|'] + ['| ' + ' | '.join(str(x).replace('|', '/') for x in r) + ' |' for r in own['ghi']]
    return L + ['']


def fails():
    """Bước Không đạt do uat.py tự tìm ra (bước ghép từ mã harness đã được log theo mã đó)."""
    acc = {'AD': 'admin', 'QK': 'quan_kho', 'PC': 'lucky', 'PP': 'pic_phu'}
    rows, own = table()
    return [{'tc': f'UAT-{uc}.{n}', 'account': acc[uc[:2]], 'title': re.sub(r'[*`]', '', viec), 'note': note}
            for uc, ten, n, viec, st, note, _ in rows if st == 'loi' and f'{uc}.{n}' in own['buoc']]


def put(text):
    """Chèn (hoặc thay) phần UAT vào báo cáo, ngay trước "## So với lần chạy trước"."""
    text = re.sub(r'\n## Kết quả UAT\n.*?(?=\n## |\Z)', '', text, flags=re.S)
    sec = '\n'.join(section())
    i = text.find('\n## So với lần chạy trước')
    return text[:i] + '\n' + sec + text[i:] if i >= 0 else text.rstrip() + '\n\n' + sec


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    f = KT / 'ket-qua' / 'moi-nhat.md'
    old = f.read_text(encoding='utf-8'); new = che(put(old))
    if '--xem' in sys.argv:
        print('\n'.join(section()))
    else:
        for g in (KT / 'ket-qua').glob('*.md'):
            if g == f or g.read_text(encoding='utf-8') == old:
                g.write_text(new, encoding='utf-8')
        print('\n'.join(section()[:12]))
