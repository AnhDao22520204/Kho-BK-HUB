# -*- coding: utf-8 -*-
"""Biểu tượng phẳng dùng trong sơ đồ quy trình, mỗi cái vẽ trong khung 100 x 80."""
B, D, L, O, R, G, K, S, W = '#2f74e0', '#1d4fb5', '#8cc0fb', '#fdb933', '#e5402f', '#34a853', '#13264d', '#fbc9a6', '#ffffff'


def r(x, y, w, h, f, rx=0, e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {e}/>'
def c(x, y, q, f, e=''): return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{f}" {e}/>'
def p(d, f='none', st='', w=3):
    net = f' stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if st else ''
    return f'<path d="{d}" fill="{f}"{net}/>'
def at(x, y, s, g): return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


VIEN = 'stroke="#fff" stroke-width="2.5"'
def ok(x=82, y=60, q=14): return c(x, y, q, G, VIEN) + p(f'M{x-q*.42} {y+q*.03}l{q*.3} {q*.32}l{q*.56} {-q*.62}', st=W, w=q*.24)
def bao(x=82, y=60, q=14): return c(x, y, q, R, VIEN) + p(f'M{x} {y-q*.48}v{q*.5}', st=W, w=q*.25) + c(x, y+q*.48, q*.15, W)


def nguoi(ao=B, toc='dai', x=50):
    g = ''
    if toc == 'dai': g += p(f'M{x-21} 58C{x-27} 40 {x-24} 3 {x} 3S{x+27} 40 {x+21} 58Z', K)
    g += p(f'M{x-29} 80C{x-29} 62 {x-18} 56 {x} 56S{x+29} 62 {x+29} 80Z', ao) + r(x-6, 44, 12, 16, '#f2b48c', 5)
    g += p(f'M{x-7} 56Q{x} 65 {x+7} 56Z', '#f2b48c') + c(x-16, 31, 4, S) + c(x+16, 31, 4, S) + r(x-15.5, 12, 31, 37, S, 15)
    if toc == 'dai':
        g += p(f'M{x-18} 30C{x-18} 8 {x-6} 5 {x} 5S{x+18} 8 {x+18} 30C{x+10} 27 {x+3} 22 {x-2} 15C{x-6} 23 {x-12} 28 {x-18} 30Z', K)
    else:
        g += p(f'M{x-18} 27C{x-21} 8 {x-8} 2 {x+2} 4C{x+16} 2 {x+21} 13 {x+18} 27C{x+14} 24 {x+13} 20 {x+12} 17C{x+2} 21 {x-8} 20 {x-13} 17C{x-13} 21 {x-15} 25 {x-18} 27Z', K)
    return g + c(x-6, 32, 1.8, K) + c(x+6, 32, 1.8, K) + p(f'M{x-4.5} 39Q{x} 43 {x+4.5} 39', st='#c9523f', w=1.8)


def hop(x=22, y=14, s=1.0):
    return at(x, y, s, p('M0 14L28 24V58L0 46Z', '#d99a5b') + p('M28 24L58 12V45L28 58Z', '#c07f43')
              + p('M0 14L30 3L58 12L28 24Z', '#efbd85') + p('M14 8.8L43 18V30L50 27V15.2L22 6Z', '#a9692f'))


def bang(x=26, y=6, dau=''):
    g = r(x, y+5, 46, 62, D, 6) + r(x+5, y+11, 36, 51, W, 3) + r(x+12, y, 22, 12, B, 4) + c(x+23, y+4, 2.5, W)
    for i in range(3): g += p(f'M{x+10} {y+22+i*12}l2.5 3l5 -6', st=G, w=2.6) + r(x+22, y+20.5+i*12, 14, 3.6, L, 2)
    return g + dau


def kho():
    return (p('M8 34L50 8L92 34V76H8Z', B) + p('M3 35L50 5L97 35', st=D, w=6) + r(22, 40, 56, 36, '#dcecff', 2)
            + hop(25, 48, .46) + hop(50, 48, .46) + r(2, 75, 96, 4, D, 2))


def toa():
    g = p('M28 18L68 6V74H28Z', B) + p('M24 18L72 3V11L24 26Z', D) + r(10, 34, 20, 40, '#5b9bf3')
    g += ''.join(r(35+i*11, 30+j*11, 6, 7, '#dcecff', 1) for i in range(3) for j in range(3))
    g += ''.join(r(15, 40+j*11, 9, 5, '#dcecff', 1) for j in range(3))
    return g + r(45, 63, 9, 11, W) + r(4, 73, 90, 4, D, 2) + hop(62, 42, .56)


def tem():
    g = p('M14 26L34 14H78Q84 14 84 20V58Q84 64 78 64H34L14 52Z', B) + c(27, 39, 5, W) + r(46, 28, 24, 22, '#dcecff', 3) + r(53, 34, 10, 10, D, 2)
    g += ''.join(r(49+i*6, y, 2.4, 5, '#dcecff') for i in range(4) for y in (22, 51))
    return g + p('M90 24q7 15 0 30', st=O, w=3.4) + p('M96 17q10 22 0 44', st=O, w=3.4)


def may():
    g = p('M34 40L52 36L60 74Q61 79 56 79H47Q43 79 42 75Z', D) + r(16, 10, 48, 32, B, 7) + r(22, 16, 30, 19, '#dcecff', 3)
    g += p('M26 26h6l3 -5l4 10l3 -5h4', st=G, w=2.4) + r(62, 16, 9, 20, K, 3)
    return g + ''.join(p(f'M{78+i*7} {19-i*5}q{5+i*2} {7+i*5} 0 {14+i*10}', st=O, w=3.2) for i in range(3))


def dt():
    return (r(28, 3, 42, 74, K, 8) + r(32, 10, 34, 58, W, 3) + r(32, 10, 34, 13, B, 3) + hop(39, 27, .34)
            + r(37, 52, 24, 4, L, 2) + r(37, 59, 24, 6, G, 3) + c(49, 72.5, 2, W))


def xe():
    g = r(26, 16, 42, 42, B, 4) + p('M68 28H82L94 43V58H68Z', D) + p('M73 33H80L87 43H73Z', '#dcecff') + r(24, 56, 71, 5, D, 2)
    g += ''.join(c(x, 62, 9, K) + c(x, 62, 4, '#c9d8ee') for x in (42, 80))
    return g + p('M4 26H20', st=O, w=3.6) + p('M10 37H20', st=L, w=3.6) + p('M2 48H20', st=O, w=3.6)


def chuong(d=True):
    return (r(45, 4, 10, 12, '#e09a13', 5) + p('M50 10C33 10 29 24 29 38C29 50 22 54 22 61H78C78 54 71 50 71 38C71 24 67 10 50 10Z', O)
            + r(19, 59, 62, 7, '#e09a13', 3.5) + p('M41 68a9 8 0 0 0 18 0Z', '#e09a13') + (bao(75, 55, 16) if d else ''))


def lich():
    g = r(18, 12, 64, 60, W, 7, f'stroke="{D}" stroke-width="3"') + p('M18 30V19Q18 12 25 12H75Q82 12 82 19V30Z', B)
    g += ''.join(r(x, 5, 6, 14, D, 3) for x in (31, 63))
    return g + ''.join(r(27+i*12, 37+j*11, 8, 7, O if (i, j) == (2, 1) else '#cfe2fb', 2) for i in range(4) for j in range(3))


def quay():
    return (c(34, 30, 24, 'none', f'stroke="{O}" stroke-width="6"') + r(26, 14, 17, 32, K, 4) + r(29, 18, 11, 22, '#dcecff', 2)
            + p('M34 54V66M34 64L20 78M34 64L48 78', st=K, w=4) + r(58, 38, 28, 24, B, 5) + p('M86 46L98 39V61L86 54Z', D) + c(71, 50, 6, '#dcecff')
            + r(58, 18, 38, 15, R, 4) + '<text x="77" y="29.3" font-size="10.5" font-weight="800" fill="#fff" text-anchor="middle">LIVE</text>')


def phieu(dau=''):
    return r(24, 4, 48, 72, B, 6) + r(29, 9, 38, 62, W, 3) + ''.join(r(35, 18+i*10, w, 4, L, 2) for i, w in enumerate((26, 18, 26, 14))) + dau


def csdl():
    g = ''
    for i in (2, 1, 0):
        y = 14 + i*18
        g += p(f'M14 {y}V{y+16}C14 {y+28} 66 {y+28} 66 {y+16}V{y}Z', (D, B, D)[i]) + f'<ellipse cx="40" cy="{y}" rx="26" ry="9" fill="{(L, "#5b9bf3", "#5b9bf3")[i]}"/>'
    return g + at(46, 26, .68, phieu())


def ve():
    return hop(34, 16, .98) + p('M22 62C2 46 6 14 36 10', st=B, w=5) + p('M28 1L38 9.5L30 20', st=B, w=5)


def nhom():
    return at(-6, 18, .74, nguoi(B, 'ngan')) + at(32, 18, .74, nguoi('#f6a93b')) + at(9, 2, .82, nguoi('#5b9bf3', 'ngan'))


ICON = dict(
    brand=toa, kho=kho, hop=hop, tem=tem, may=may, dt=dt, xe=xe, chuong=chuong, lich=lich, live=quay, phieu=phieu, csdl=csdl, ve=ve, nhom=nhom, to=bang,
    chuong0=lambda: chuong(False), to_ok=lambda: bang(dau=ok(74, 62)), phieu_ok=lambda: phieu(ok(72, 62)), phieu_bao=lambda: phieu(bao(72, 62)),
    kho_ok=lambda: kho() + ok(86, 62, 15),
    xong=lambda: c(50, 40, 34, G) + p('M34 41l11 11l21 -23', st=W, w=8),
    hoi=lambda: c(50, 40, 30, B) + '<text x="50" y="54" font-size="41" font-weight="800" fill="#fff" text-anchor="middle">?</text>',
    nu=nguoi, nam=lambda: nguoi(D, 'ngan'),
    nu_to=lambda: nguoi(x=32) + at(48, 22, .74, bang(8, 0)), nam_hop=lambda: nguoi(D, 'ngan', 34) + hop(54, 40, .72),
    nu_hop=lambda: nguoi('#f6a93b', x=34) + hop(54, 40, .72), nu_dt=lambda: nguoi('#f6a93b', x=32) + at(44, 22, .74, dt()),
)
