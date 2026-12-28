# -*- coding: utf-8 -*-
"""Dựng ảnh phần 6 (Máy quét cầm tay) từ ảnh chụp app: ghép nhiều màn, che tên thật, đánh số.
Ảnh gốc nằm ở Kho BK/.claude/anh-app, không lên GitHub vì còn tên người.   python -X utf8 tools/huong-dan/anh_app.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

GOC = Path(__file__).resolve().parents[3] / 'Kho BK/.claude/anh-app'
RA = Path(__file__).resolve().parents[2] / 'docs/huong-dan/anh'


def chu(co, dam=False):
    return ImageFont.truetype(f'C:/Windows/Fonts/{"segoeuib" if dam else "segoeui"}.ttf', co)


def mo(ten):
    """Vài ảnh bị lớp nháy vàng phủ lên (màu mới = 0,4 × màu gốc + hằng số): tính ngược lại màu gốc."""
    a = np.asarray(Image.open(GOC / f'{ten}.png').convert('RGB')).astype(float)
    c = np.array([153.4, 142., 106.8]); phu = ((a >= c - 3) & (a <= c + 105)).all(axis=2)
    nen = a.reshape(-1, 3)[phu.ravel()]
    if phu.mean() > .6 and np.median(nen, axis=0)[0] > 245:                    # hộp thoại làm mờ nền thì giữ nguyên
        a[phu] = np.clip((a[phu] - c) / .4, 0, 255)
    return Image.fromarray(a.round().astype('uint8'))


def ve(ten, so=(), che=()):
    """so: [(số, x, y)]; che: [(x trái, y giữa dòng, x phải, chữ thay, cỡ, đậm)] theo ảnh gốc 720 × 1280."""
    i = mo(ten); d = ImageDraw.Draw(i)
    for x0, yc, x1, t, co, dam in che:
        o = i.crop((x0, yc - round(co * .8), x1, yc + round(co * .8))); p = np.asarray(o).reshape(-1, 3).astype(int)
        v, n = np.unique(p, axis=0, return_counts=True); nen = v[n.argmax()]           # nền là màu nhiều nhất, chữ là màu xa nền nhất
        muc = p[np.abs(p - nen).sum(axis=1).argmax()]; o.paste(tuple(map(int, nen)), (0, 0, *o.size))
        ImageDraw.Draw(o).text((0, o.height / 2), t, font=chu(co, dam), fill=tuple(map(int, muc)), anchor='lm'); i.paste(o, (x0, yc - round(co * .8)))
    for n, x, y in so:
        d.ellipse((x - 23, y - 23, x + 23, y + 23), fill=(217, 38, 62), outline='white', width=3)
        d.text((x, y), str(n), font=chu(26, True), fill='white', anchor='mm')
    return i


def ghep(ten, *man, cao=1280):
    W, g = 720, 40
    c = Image.new('RGB', (W * len(man) + g * (len(man) - 1), cao), 'white')
    for k, i in enumerate(man):
        c.paste(i.crop((0, 0, W, cao)), (k * (W + g), 0))
    c = c.resize((round(c.width * .7), round(c.height * .7)), Image.LANCZOS)
    c.quantize(256, dither=Image.Dither.NONE).save(RA / f'{ten}.png', optimize=True); print('ảnh', ten, c.size)


SP = 'Son dưỡng Dove (hàng mẫu)'
KM = 'KOC mẫu A'
sp = lambda *y: [(141, v, 608, SP, 25, False) for v in y]      # dòng tên sản phẩm trong danh sách
CHON = [(141, 647, 308, SP, 25, False), (141, 945, 608, SP, 25, False)]


def tat_ca():
    ghep('app-0-quet-gui',                                                        # mục 2.1, 2.2: quét rồi gửi lên web
         ve('s-gan', [(1, 60, 389), (2, 582, 268)]),
         ve('h8', [(3, 420, 488), (4, 605, 576), (5, 385, 389)]),
         ve('y1', [(6, 30, 1125)]))
    ghep('app-1-bat-dau',
         ve('m-menu', [(1, 300, 415), (2, 290, 558), (3, 330, 720), (4, 440, 1026)],
            [(58, 214, 88, 'P', 30, True), (137, 199, 560, 'PIC phụ A', 30, True), (137, 238, 560, 'tài khoản của bạn', 25, False), (31, 1192, 560, 'v0.0.9-dev', 25, False)]),
         ve('s-gan', [(5, 440, 309), (6, 60, 389), (7, 582, 268), (8, 663, 268)]),
         ve('t-epc', [(9, 98, 528), (10, 475, 745)]))
    ghep('app-2-gan-the',
         ve('h8', [(1, 420, 488), (2, 605, 576)]),
         ve('y0', [(3, 210, 601)], [(53, 669, 625, SP, 31, False)]),
         ve('r41', [(4, 235, 78), (5, 225, 366), (6, 320, 510)]))
    ghep('app-3-luu',
         ve('e0', [(7, 285, 143), (8, 250, 795), (9, 215, 1181)]),
         ve('z2', [(10, 490, 752)], [(113, 600, 575, 'Gắn 2 thẻ vào Son dưỡng Dove', 27, False), (113, 647, 575, '(hàng mẫu)?', 27, False)]),
         ve('e1', [(11, 30, 1070)], [(49, 1117, 660, 'Đã gắn 2 thẻ vào Son dưỡng Dove', 27, False), (49, 1166, 400, '(hàng mẫu)', 27, False)]))
    ghep('app-4-gui',
         ve('y1', [(1, 385, 389), (2, 30, 1125)]),
         ve('m2', [(3, 30, 545)], [(54, 607, 600, 'Đã gắn với Son dưỡng Dove (hàng mẫu)', 24, False)]))
    ghep('app-5-tra-the',
         ve('t-tra1', [(1, 22, 338), (2, 120, 612), (3, 120, 478), (4, 640, 660)], sp(647, 945)),
         ve('t-18', [(5, 320, 311), (6, 330, 455)]),
         ve('t-tra2', [(7, 420, 597)], sp(945)))
    ghep('app-6-mang-ra',
         ve('t-giu', [(1, 120, 905), (2, 210, 97), (3, 652, 66)], sp(647, 945)),
         ve('t-chon', [(4, 318, 590)], CHON),
         ve('p5', [(5, 460, 690), (6, 300, 872), (7, 455, 1172)]))
    ghep('app-7-mang-ve',
         ve('s-studio', [(1, 440, 210), (2, 178, 378)], [(141, y, 608, SP, 25, False) for y in (611, 876)] + [(141, y, 660, 'Live tối', 25, False) for y in (744, 1009)]),
         ve('q5', [(3, 250, 690), (4, 565, 1172)], [(88, 543, 562, SP + ' ·', 25, False), (64, 1053, 300, 'Live tối', 29, False)]),
         ve('t-chon', [(5, 318, 302)], CHON))
    ghep('app-8-tao-muon',
         ve('u4', [(1, 24, 215), (2, 24, 395), (3, 24, 533), (4, 24, 693)], [(112, 199, 600, 'Người mượn: ' + KM, 30, False), (112, 243, 600, '', 28, False)] + sp(865)),
         ve('u2', [(5, 640, 345)], [(124, y, 600, t, c, False) for y, t, c in ((333, KM, 28), (371, 'KOC · 0900 000 001', 24), (464, 'KOC mẫu B', 28), (499, 'KOC · 0900 000 002', 24), (594, 'KOC mẫu C', 28), (631, 'KOC · 0900 000 003', 24))]),
         ve('u8', [(6, 140, 1144)], sp(166)))
    ghep('app-9-duyet-tra',
         ve('v1', [(1, 262, 525), (2, 300, 670), (3, 300, 742)], [(99, 395, 600, KM, 27, True), (141, 946, 600, KM, 18, False), (141, 1042, 660, SP, 25, False), (141, 1108, 600, KM, 25, False), (141, 1206, 660, SP, 25, False)]),
         ve('v5', [(4, 215, 666), (5, 250, 1190)], [(31, 358, 660, SP, 28, True), (31, 397, 660, KM + ' nhận, hạn trả', 25, False), (164, 808, 690, SP, 28, True)]),
         ve('v9', [(6, 300, 873), (7, 270, 988), (8, 510, 1172)], [(141, 417, 660, SP, 25, False), (141, 483, 660, KM, 25, False), (141, 581, 660, SP, 25, False), (141, 645, 660, KM, 19, False)]))
    ghep('app-10-van-chuyen',
         ve('t-chon', [(1, 318, 518)], CHON),
         ve('s-vc', [(2, 22, 290), (3, 120, 455)], [x for a, b, c, h in ((521, 618, 653, '14:32'), (786, None, 918, '14:25'), (1051, None, 1183, '14:23'))
                                                      for x in [(141, a, 600, 'Người nhận mẫu', 25, False), (141, c, 600, f'18/12/2026 {h} · PIC phụ A', 25, False)] + ([(141, b, 640, 'Tài xế riêng', 25, False)] if b else [])]))
    ghep('app-11-quet-web',
         ve('s-web', [(1, 460, 200), (2, 24, 235), (3, 24, 388), (4, 24, 586), (5, 250, 782), (6, 520, 938)]),
         ve('s-bt', [(7, 460, 198), (8, 700, 165), (9, 500, 1119)]))
    ghep('app-12-tim-cai-dat',
         ve('t-nav_find', [(1, 40, 345), (2, 500, 345), (3, 40, 1025)]),
         ve('t-nav_settings', [(4, 24, 400), (5, 45, 567)], [(36, 278, 690, 'Đã đăng nhập với PIC phụ A', 34, True), (36, 327, 690, '', 27, False), (36, 375, 690, '', 27, False),
                                                            (36, 430, 690, 'Đã ghi nhật ký · đã gửi tất cả lần quét', 27, False), (36, 477, 690, '', 27, False)]),
         ve('t-nav_tools', [(6, 425, 850)]))


if __name__ == '__main__':
    tat_ca()
