# -*- coding: utf-8 -*-
"""
Ghép các chương trong docs/ thành 2 file đọc liền mạch, đặt ngay trong docs/.

  python tools/build_reports.py [đường dẫn repo]

- docs/01_Ban_tom_tat_He_thong_Kho_BK.md  ← docs/tom-tat/*.md
- docs/02_Ban_chi_tiet_He_thong_Kho_BK.md ← docs/chi-tiet/*.md + issues/van-de-mo.md

Không sửa tay 2 file gộp: sửa chương gốc trong docs/ rồi chạy lại script
(harness tools/sync.py tự chạy khi tài liệu đổi).
"""
import os, re, sys
from pathlib import Path

REPO = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
OUT_DIR = REPO / 'docs'
VERSION = 'phiên bản 1.4 · cập nhật 17/12/2026'

REPORTS = [
    ('01_Ban_tom_tat_He_thong_Kho_BK.md', 'Hệ thống Kho BK – Bản tóm tắt',
     ['docs/tom-tat/' + f for f in ['01-tong-quan.md', '02-kho-va-vi-tri.md', '03-vai-tro-va-phan-quyen.md',
                                    '04-du-lieu.md', '05-quy-trinh.md', '06-trang-thai-canh-bao-lich-su.md',
                                    '07-diem-can-chot.md']]),
    ('02_Ban_chi_tiet_He_thong_Kho_BK.md', 'Hệ thống Kho BK – Bản chi tiết',
     ['docs/chi-tiet/' + f for f in ['01-gioi-thieu-va-pham-vi.md', '02-yeu-cau-chuc-nang.md',
                                     '03-quy-tac-nghiep-vu.md', '04-ca-su-dung.md', '05-mo-hinh-du-lieu.md',
                                     '06-man-hinh.md', '07-bao-cao-thong-bao.md', '08-phi-chuc-nang.md',
                                     '09-ma-tran-truy-vet.md']] + ['issues/van-de-mo.md']),
]

LINK = re.compile(r'(!?\[[^\]]*\])\(([^)\s]+)\)')


def slug(text):
    """Anchor kiểu GitHub cho một tiêu đề."""
    t = re.sub(r'[`*_]|<[^>]+>', '', text).strip().lower()
    t = re.sub(r'[^\w\- ]', '', t, flags=re.UNICODE)
    return t.replace(' ', '-')


def first_heading(md):
    m = re.search(r'^#\s+(.+)$', md, re.M)
    return m.group(1).strip() if m else ''


def rewrite_links(text, src_file, chapter_anchor):
    """Link tương đối trong chương gốc -> link đúng khi nằm trong bao-cao/."""
    def fix(m):
        label, url = m.group(1), m.group(2)
        if re.match(r'^(https?:|mailto:|#)', url):
            return m.group(0)
        path, _, frag = url.partition('#')
        target = (src_file.parent / path).resolve()
        rel = target.relative_to(REPO.resolve()).as_posix() if target.is_relative_to(REPO.resolve()) else None
        if rel in chapter_anchor:                       # chương nằm ngay trong báo cáo này
            return f'{label}(#{frag or chapter_anchor[rel]})'
        return f'{label}({os.path.relpath(target, OUT_DIR).replace(os.sep, "/")}{"#" + frag if frag else ""})'
    return LINK.sub(fix, text)


def chapter_body(md, src_file, chapter_anchor):
    out, fence = [], False
    for line in md.splitlines():
        s = line.strip()
        if s.startswith('```'):
            fence = not fence
        if not fence:
            if s.startswith('[← '):                     # link "Về mục lục" của từng chương
                continue
            line = rewrite_links(line, src_file, chapter_anchor)
        out.append(line)
    return '\n'.join(out).strip() + '\n'


def build(name, title, files):
    readme = (REPO / 'README.md').read_text(encoding='utf-8')
    chapters = [(f, (REPO / f).read_text(encoding='utf-8')) for f in files]
    chapter_anchor = {f: slug(first_heading(md)) for f, md in chapters}

    parts = [f'# {title}', '',
             f'Hệ thống quản lý kho hàng mẫu SampleFlow · thiết kế hiện tại · {VERSION}', '',
             '- [Giới thiệu](#giới-thiệu)']
    if 'tom-tat' in name:
        parts.append('- [Tóm tắt nhanh](#tóm-tắt-nhanh)')
    parts += [f'- [{first_heading(md)}](#{chapter_anchor[f]})' for f, md in chapters]

    # README có ảnh bìa và nhãn nên chỉ lấy phần Kiểm soát tài liệu, phần mở đầu viết sẵn ở đây
    control = readme.split('## Kiểm soát tài liệu')[1].split('\n## ')[0]
    intro = ('Tài liệu mô tả **hệ thống quản lý kho hàng mẫu Kho BK** (ứng dụng **SampleFlow**) theo thiết kế đang được '
             'chốt hiện tại. Các phương án cũ đã được thay thế không được đưa vào đây.\n\n## Kiểm soát tài liệu' + control)
    intro = re.sub(r'^## ', '### ', intro, flags=re.M)
    parts += ['', '# Giới thiệu', '', rewrite_links(intro.strip(), REPO / 'README.md', chapter_anchor)]
    if 'tom-tat' in name:
        quick = readme.split('## Tóm tắt nhanh')[1].split('\n## ')[0]
        parts += ['', '## Tóm tắt nhanh', '', rewrite_links(quick.strip(), REPO / 'README.md', chapter_anchor)]
    else:
        parts += ['', 'Bản này dành cho đội phát triển, kiểm thử và người duyệt nghiệp vụ. Người mới nên đọc '
                      '**Bản tóm tắt** ([01_Ban_tom_tat_He_thong_Kho_BK.md](01_Ban_tom_tat_He_thong_Kho_BK.md)) trước.']
    for f, md in chapters:
        parts += ['', '---', '', chapter_body(md, REPO / f, chapter_anchor)]

    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / name).write_text('\n'.join(parts).rstrip() + '\n', encoding='utf-8', newline='\n')
    return name


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for n, t, fs in REPORTS:
        print('Đã dựng', build(n, t, fs))
    # trang báo cáo Gắn thẻ trong prototype lấy nội dung từ docs/phan-tich
    import runpy
    runpy.run_path(str(REPO / 'tools' / 'prototype' / 'bao_cao.py'), run_name='__main__')
