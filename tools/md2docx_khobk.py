import sys, re, os
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

REPO = sys.argv[2] if len(sys.argv) > 2 else r'D:/Downloads/DLH/Kho-BK-HUB'
MODE = sys.argv[1] if len(sys.argv) > 1 else 'tom-tat'
if MODE == 'tom-tat':
    OUT = os.path.join(REPO, 'bao-cao', '01_Ban_tom_tat_He_thong_Kho_BK.docx')
    TITLE = 'Hệ thống Kho BK – Bản tóm tắt'
    FILES = ['docs/tom-tat/' + f for f in ['01-tong-quan.md', '02-kho-va-vi-tri.md', '03-vai-tro-va-phan-quyen.md', '04-du-lieu.md',
             '05-quy-trinh.md', '06-trang-thai-canh-bao-lich-su.md', '07-diem-can-chot.md']]
else:
    OUT = os.path.join(REPO, 'bao-cao', '02_Ban_chi_tiet_He_thong_Kho_BK.docx')
    TITLE = 'Hệ thống Kho BK – Bản chi tiết'
    FILES = ['docs/chi-tiet/' + f for f in ['01-gioi-thieu-va-pham-vi.md', '02-yeu-cau-chuc-nang.md', '03-quy-tac-nghiep-vu.md',
             '04-ca-su-dung.md', '05-mo-hinh-du-lieu.md', '06-man-hinh.md', '07-bao-cao-thong-bao.md', '08-phi-chuc-nang.md',
             '09-ma-tran-truy-vet.md']] + ['issues/van-de-mo.md']
FONT = 'Arial'; DARK = '1C1D21'; GREY = RGBColor(0x6B, 0x72, 0x80)

doc = Document(); sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7); sec.left_margin = sec.right_margin = Cm(2.2); sec.top_margin = sec.bottom_margin = Cm(2)
def set_font(st, size, bold=None, color=None):
    st.font.name = FONT; st.font.size = Pt(size); rf = st.element.rPr.rFonts; rf.set(qn('w:eastAsia'), FONT)
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    if bold is not None: st.font.bold = bold
    if color: st.font.color.rgb = color
set_font(doc.styles['Normal'], 11); doc.styles['Normal'].paragraph_format.space_after = Pt(5); doc.styles['Normal'].paragraph_format.line_spacing = 1.15
for n, s, b, a in [('Title', 22, 0, 4), ('Heading 1', 16, 6, 8), ('Heading 2', 13, 16, 5), ('Heading 3', 11.5, 12, 4)]:
    st = doc.styles[n]; set_font(st, s, True, RGBColor(0x1C, 0x1D, 0x21)); st.paragraph_format.space_before = Pt(b); st.paragraph_format.space_after = Pt(a); st.paragraph_format.keep_with_next = True
for n in ('List Bullet', 'List Bullet 2', 'List Number'): set_font(doc.styles[n], 11)

def shade(c, hx):
    p = c._tc.get_or_add_tcPr(); s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hx); p.append(s)
def borders(t):
    b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:' + e); el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '4'); el.set(qn('w:color'), 'D9D9D9'); b.append(el)
    t._tbl.tblPr.append(b)

INL = re.compile(r'(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[[^\]]+\]\([^)]+\))')
def add_inline(p, text, size=None, bold_all=False, color=None):
    for part in INL.split(text):
        if not part: continue
        b = i = code = False
        if part.startswith('**'): part, b = part[2:-2], True
        elif part.startswith('`'): part, code = part[1:-1], True
        elif part.startswith('['): part = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', part)
        elif part.startswith('*') and part.endswith('*') and len(part) > 2: part, i = part[1:-1], True
        r = p.add_run(part); r.bold = b or bold_all; r.italic = i
        if code: r.font.name = 'Consolas'
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color

def table(rows):
    hdr, body = rows[0], rows[1:]
    n = len(hdr); t = doc.add_table(rows=1, cols=n); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False; borders(t)
    for i, h in enumerate(hdr):
        c = t.rows[0].cells[i]; c.text = ''; pp = c.paragraphs[0]; pp.paragraph_format.space_after = Pt(0)
        add_inline(pp, h, 10, True, RGBColor(0xFF, 0xFF, 0xFF)); shade(c, DARK)
    tr = t.rows[0]._tr.get_or_add_trPr(); hh = OxmlElement('w:tblHeader'); hh.set(qn('w:val'), 'true'); tr.append(hh)
    for r in body:
        cs = t.add_row().cells
        for i in range(n):
            v = r[i] if i < len(r) else ''
            cs[i].text = ''; pp = cs[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(0); add_inline(pp, v, 10, i == 0 and n > 2)
    total = 16.6; lens = [max(len(re.sub(r'\*|\[|\]\([^)]*\)', '', (r[i] if i < len(r) else ''))) for r in rows) for i in range(n)]
    mins = [max([1.6] + [0.21 * len(x) + 0.4 for r in rows for x in re.split(r'[ /]', (r[i] if i < len(r) else '').replace('*', '').replace('`', ''))]) for i in range(n)]
    mins = [min(m, 5.0) for m in mins]
    w = [max(mins[i], total * lens[i] / sum(lens)) for i in range(n)]; s = sum(w); w = [x * total / s for x in w]
    for row in t.rows:
        for i in range(n): row.cells[i].width = Cm(w[i])
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

def render(md, top_level=False):
    lines = md.split('\n'); i = 0
    while i < len(lines):
        ln = lines[i].rstrip(); s = ln.strip()
        if not s or s == '---' or s.startswith('[← '): i += 1; continue
        if s.startswith('```'):
            lang = s[3:].strip(); i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'): i += 1
            i += 1
            if lang == 'mermaid':
                p = doc.add_paragraph(); add_inline(p, '[Sơ đồ: xem bản trên GitHub, thư mục docs/chi-tiet]', 10, color=GREY)
            continue
        if s.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', c) for c in cells): rows.append(cells)
                i += 1
            table(rows); continue
        m = re.match(r'(#{1,4})\s+(.*)', s)
        if m:
            lvl = len(m.group(1)); txt = m.group(2).replace('`', '').replace('**', '')
            if lvl == 1: doc.add_heading(txt, 1)
            elif lvl == 2: doc.add_heading(txt, 2)
            else: doc.add_heading(txt, 3)
            i += 1; continue
        indent = len(ln) - len(ln.lstrip())
        m = re.match(r'[-*]\s+(.*)', s)
        if m:
            p = doc.add_paragraph(style='List Bullet 2' if indent >= 2 else 'List Bullet'); p.paragraph_format.space_after = Pt(2); add_inline(p, m.group(1)); i += 1; continue
        m = re.match(r'(\d+)\.\s+(.*)', s)
        if m:
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.9 if indent < 2 else 1.6); p.paragraph_format.first_line_indent = Cm(-0.6); p.paragraph_format.space_after = Pt(2)
            r = p.add_run(m.group(1) + '.  '); r.bold = True; add_inline(p, m.group(2)); i += 1; continue
        p = doc.add_paragraph(); add_inline(p, s); i += 1

# ---- trang bìa
readme = open(os.path.join(REPO, 'README.md'), encoding='utf-8').read()
doc.add_paragraph(TITLE, style='Title')
p = doc.add_paragraph(); r = p.add_run('Hệ thống quản lý kho hàng mẫu SampleFlow · thiết kế hiện tại · phiên bản 1.2 · cập nhật 14/12/2026'); r.font.color.rgb = GREY
p = doc.add_paragraph()
for kind, txt in (('begin', None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ('separate', None), (None, None), ('end', None)):
    r = p.add_run()
    if kind: f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), kind); r._r.append(f)
    elif txt: it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; r._r.append(it)
    else: r.text = 'Mục lục sẽ hiện khi mở file trong Word.'
doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
intro = readme.split('## Cách đọc bộ tài liệu')[0].split(chr(10), 1)[1].replace('## Nguồn tổng hợp', '### Nguồn tổng hợp').replace('## Kiểm soát tài liệu', '### Kiểm soát tài liệu')
doc.add_heading('Giới thiệu', 1)
render(intro)
if MODE == 'tom-tat':
    doc.add_heading('Tóm tắt nhanh', 2)
    render(readme.split('## Tóm tắt nhanh')[1])
else:
    p = doc.add_paragraph(); add_inline(p, 'Bản này dành cho đội phát triển, kiểm thử và người duyệt nghiệp vụ. Người mới nên đọc **Bản tóm tắt** (01_Ban_tom_tat_He_thong_Kho_BK.docx) trước.')
for f in FILES:
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    render(open(os.path.join(REPO, f), encoding='utf-8').read())
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for kind, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
    r = fp.add_run(); r.font.size = Pt(9)
    if kind: f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), kind); r._r.append(f)
    else: it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; r._r.append(it)
os.makedirs(os.path.dirname(OUT), exist_ok=True); doc.save(OUT); print('saved', OUT)
