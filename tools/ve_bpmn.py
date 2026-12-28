"""Dựng diagrams/BPMN_Kho_BK.drawio và ảnh diagrams/bpmn/*.png từ nội dung trong bpmn_noi_dung.py.

Chạy:  python -X utf8 tools/ve_bpmn.py          (cả file và ảnh)
       python -X utf8 tools/ve_bpmn.py --khong-anh
Sửa quy trình thì sửa bpmn_noi_dung.py rồi chạy lại, không sửa tay file .drawio.
"""
import heapq, html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from bpmn_noi_dung import TRANG, CHU_GIAI

GOC = Path(__file__).resolve().parent.parent / 'diagrams'
G, CW, RH = 10, 180, 130          # lưới, bề rộng cột, chiều cao hàng
X0 = 40
DICH = (-9, -9, 0, 0)
F = 'fontFamily=Arial;fontSize=12;fontColor=#1E2433;'
VIEN = {'S': '#2E7D32', 'E': '#C62828', 'I': '#B26A00'}
MARK = {'U': 'user', 'M': 'manual', 'V': 'service', 'SD': 'send', 'RC': 'receive'}
MAU = {'U': '#E8F1FF', 'M': '#FFF6E0', 'V': '#EEF0F4', 'SD': '#E8F1FF', 'RC': '#E8F1FF', 'C': '#E6F6EC'}
SK = {'S': ('standard', 'general', 'S'), 'SM': ('standard', 'message', 'S'), 'ST': ('standard', 'timer', 'S'),
      'E': ('end', 'general', 'E'), 'IT': ('catching', 'timer', 'I'), 'IM': ('catching', 'message', 'I')}
e = lambda s: html.escape(s, quote=True)


def kich(t):
    if t in SK or t in ('X', 'P', 'EG'): return 40, 40
    return (150, 80) if t == 'N' else (140, 80)


def kieu(t):
    if t in SK:
        o, s, m = SK[t]
        return ('shape=mxgraph.bpmn.event;html=1;verticalLabelPosition=bottom;verticalAlign=top;align=center;'
                f'perimeter=ellipsePerimeter;outlineConnect=0;aspect=fixed;outline={o};symbol={s};labelBackgroundColor=#FFFFFF;'
                f'fillColor=#FFFFFF;strokeColor={VIEN[m]};' + F)
    if t in ('X', 'P', 'EG'):
        g = {'X': 'outline=none;symbol=none;gwType=exclusive;', 'P': 'outline=none;symbol=none;gwType=parallel;',
             'EG': 'outline=eventInt;symbol=multiple;'}[t]
        return ('shape=mxgraph.bpmn.gateway2;html=1;verticalLabelPosition=top;verticalAlign=bottom;align=center;'
                f'perimeter=rhombusPerimeter;outlineConnect=0;{g}labelBackgroundColor=#FFFFFF;fillColor=#FFFBEA;strokeColor=#B26A00;' + F)
    if t == 'N':
        return 'shape=partialRectangle;right=0;html=1;whiteSpace=wrap;align=left;verticalAlign=middle;spacingLeft=8;fillColor=#FAFBFC;strokeColor=#7A8194;' + F.replace('12', '11').replace('#1E2433', '#4A5163')
    s = 'shape=mxgraph.bpmn.task2;html=1;whiteSpace=wrap;rectStyle=rounded;size=10;spacing=6;' + F + f'fillColor={MAU[t]};strokeColor=#3B5B92;'
    if t == 'C': return s.replace('#3B5B92', '#2E7D32') + 'bpmnShapeType=call;isLoopSub=1;spacingBottom=14;'
    return s + f'taskMarker={MARK[t]};spacingTop=12;'


def rong(s, c=6.4): return max(len(x) for x in re.split(r'<br>', s)) * c


def gay(s, n):
    """Ngắt nhãn sự kiện, cổng thành dòng ngắn."""
    ra, d = [], ''
    for w in s.split():
        if d and len(d) + len(w) + 1 > n: ra.append(d); d = w
        else: d = (d + ' ' + w).strip()
    return '<br>'.join(ra + [d])


class Trang:
    def __init__(t, spec):
        t.sp = spec; t.n = {}; t.lan = {}; y = 40; t.pool = []; cot = max(v[2] for v in spec['nut'].values()) + 1
        t.W = int(60 + cot * CW + 10)
        for ten, lans in spec['be']:
            p0 = y
            for ma, nhan, hang in lans:
                h = int(hang * RH + 10); t.lan[ma] = (y, h, len(t.pool), nhan); y += h
            t.pool.append((ten, p0, y - p0, [l[0] for l in lans])); y += 40
        t.H = y
        for ma, v in spec['nut'].items():
            ty, lan, cot, hang, chu = v
            w, h = kich(ty); ly, lh, pi, _ = t.lan[lan]
            cx = X0 + 60 + round((cot + .5) * CW / G) * G; cy = ly + 5 + round((hang + .5) * RH / G) * G
            cy = round(cy / G) * G
            if ty in SK or ty in ('X', 'P', 'EG'): chu = gay(chu, 20)
            t.n[ma] = dict(t=ty, l=lan, p=pi, cx=cx, cy=cy, w=w, h=h, c=chu)
        t.di()

    def cong(t, n, s):
        dx, dy = {'R': (1, 0), 'L': (-1, 0), 'T': (0, -1), 'B': (0, 1)}[s]
        return n['cx'] + dx * n['w'] // 2, n['cy'] + dy * n['h'] // 2, dx, dy

    def di(t):
        chan, mem = set(), {}
        for n in t.n.values():
            for x in range((n['cx'] - n['w'] // 2) // G, (n['cx'] + n['w'] // 2) // G + 1):
                for y in range((n['cy'] - n['h'] // 2) // G, (n['cy'] + n['h'] // 2) // G + 1): chan.add((x, y))
            if n['w'] == 40 and n['c']:      # chữ của sự kiện, cổng
                dg = n['c'].count('<br>') + 1; w = rong(n['c']) / 2; cy = n['cy'] + (28 + dg * 8) * (1 if n['t'] in SK else -1)
                for x in range(int((n['cx'] - w) // G), int((n['cx'] + w) // G) + 1):
                    for y in range(int((cy - dg * 8) // G), int((cy + dg * 8) // G) + 1): mem[x, y] = 9
        vien = {ly // G for ly, *_ in t.lan.values()}
        dung, ra, vao = {}, {}, {}; t.canh = []
        ds = []
        for i, c in enumerate(t.sp['noi']):
            a, b = c[0], c[1]; nh = c[2] if len(c) > 2 else ''; ep = c[3] if len(c) > 3 else ''
            A, B = t.n[a], t.n[b]
            k = 'N' if 'N' in (A['t'], B['t']) else 'M' if A['p'] != B['p'] else 'S'
            ds.append((k == 'N', k == 'M', abs(A['cx'] - B['cx']) + abs(A['cy'] - B['cy']), i, a, b, nh, k, ep))
        for *_, i, a, b, nh, k, ep in sorted(ds, key=lambda d: d[:4]):
            A, B = t.n[a], t.n[b]
            if k == 'S': gr = dict(zip('RTBL', (0, 2, 2, 60) if A['w'] == 40 else (0, 9, 9, 60))); gv = dict(zip('LTBR', (0, 7, 7, 60)))
            else: gr = dict(zip('RTBL', (30, 0, 0, 30))); gv = dict(zip('LTBR', (30, 0, 0, 30)))
            if ep: gr = {ep[0]: 0}; gv = {ep[1]: 0} if len(ep) > 1 else gv
            q, best, truoc = [], {}, {}
            for s, c in gr.items():
                x, y, dx, dy = t.cong(A, s)
                c += 45 * vao.get((a, s), 0) + 35 * ra.get((a, s), 0)
                st = (x // G + dx, y // G + dy, dx, dy); best[st] = c; truoc[st] = (None, s); heapq.heappush(q, (c, c, st))
            dich = {}
            for s, c in gv.items():
                x, y, dx, dy = t.cong(B, s); dich[x // G + dx, y // G + dy, -dx, -dy] = (c + 45 * ra.get((b, s), 0), s)
            tx, ty = B['cx'] // G, B['cy'] // G
            _, p0, ph, _ = t.pool[A['p']]
            y1, y2 = (p0 // G + 1, (p0 + ph) // G - 1) if k == 'S' else (1, t.H // G)
            xong = None
            while q:
                f, c, st = heapq.heappop(q)
                if st == DICH: xong = truoc[DICH]; break
                if c > best.get(st, 1e9): continue
                if st in dich:
                    cc = c + dich[st][0]
                    if cc < best.get(DICH, 1e9): best[DICH] = cc; truoc[DICH] = st; heapq.heappush(q, (cc, cc, DICH))
                x, y, dx, dy = st
                for ex, ey in ((dx, dy), (dy, dx), (-dy, -dx)):
                    nx, ny = x + ex, y + ey
                    if (nx, ny) in chan or not (X0 + 60) // G < nx < (X0 + t.W) // G or not y1 <= ny <= y2: continue
                    cc = c + 1 + (6 if (ex, ey) != (dx, dy) else 0) + mem.get((nx, ny), 0)
                    if any((nx + u, ny + v) in chan for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1))): cc += 3
                    if ex and ny in vien: cc += 3
                    for (g, h), o in dung.get((nx, ny), ()):
                        chung = g == a or h == b
                        cc += (.2 if chung else 40) if o == bool(ex) else (0 if chung else 5)
                    s2 = (nx, ny, ex, ey)
                    if cc < best.get(s2, 1e9): best[s2] = cc; truoc[s2] = (st, None); heapq.heappush(q, (cc + abs(nx - tx) + abs(ny - ty) - 12, cc, s2))
            assert xong, (t.sp['ten'], a, b)
            sv = dich[xong][1]; du = []; st = xong
            while st is not None: du.append(st); st, sr = truoc[st]
            du.reverse(); ra[a, sr] = ra.get((a, sr), 0) + 1; vao[b, sv] = vao.get((b, sv), 0) + 1
            for x, y, dx, dy in du:
                dung.setdefault((x, y), []).append(((a, b), bool(dx)))
            P = [t.cong(A, sr)[:2]] + [(x * G, y * G) for x, y, *_ in du] + [t.cong(B, sv)[:2]]
            Q = [P[0]]
            for j in range(1, len(P) - 1):
                if not ((P[j - 1][0] == P[j][0] == P[j + 1][0]) or (P[j - 1][1] == P[j][1] == P[j + 1][1])): Q.append(P[j])
            Q.append(P[-1]); t.canh.append((i, a, b, nh, k, sr, sv, Q))

    def kiem(t):
        loi = []; ds = list(t.n.items())
        for i, (m, a) in enumerate(ds):
            for k, b in ds[i + 1:]:
                if abs(a['cx'] - b['cx']) < (a['w'] + b['w']) / 2 + 10 and abs(a['cy'] - b['cy']) < (a['h'] + b['h']) / 2 + 10: loi.append(f'ô đè nhau {m} {k}')
        for m, a in ds:
            if a['t'] == 'N': continue
            co_ra = any(c[1] == m and c[4] == 'S' for c in t.canh); co_vao = any(c[2] == m and c[4] == 'S' for c in t.canh)
            if not co_ra and a['t'] != 'E': loi.append(f'{m} không có đường ra')
            if not co_vao and a['t'] not in ('S', 'SM', 'ST'): loi.append(f'{m} không có đường vào')
            if a['t'] == 'X' and sum(c[1] == m for c in t.canh) > 1 and any(c[1] == m and c[4] == 'S' and not c[3] for c in t.canh): loi.append(f'{m} cổng thiếu nhãn')
        D = [(c, p, q) for c in t.canh for p, q in zip(c[7], c[7][1:])]
        for i, (c, p, q) in enumerate(D):
            for d, r, s in D[i + 1:]:
                if c[1] == d[1] or c[2] == d[2]: continue
                for u in (0, 1):
                    if p[u] == q[u] == r[u] == s[u]:
                        v = 1 - u; tr = min(max(p[v], q[v]), max(r[v], s[v])) - max(min(p[v], q[v]), min(r[v], s[v]))
                        if tr > 0: loi.append(f'đường trùng {c[1]}>{c[2]} với {d[1]}>{d[2]} {tr}px')
        return loi

    def xml(t, i):
        o = []; pre = f'p{i}_'
        def v(ma, chu, st, cha, x, y, w, h): o.append(f'<mxCell id="{ma}" value="{e(chu)}" style="{st}" vertex="1" parent="{cha}"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        v(pre + 'td', f'<b>{t.sp["ten"]}</b>', 'text;html=1;align=left;verticalAlign=middle;fontFamily=Arial;fontSize=18;fontColor=#1E2433;', '1', X0, 0, t.W, 34)
        for j, (ten, y, h, lans) in enumerate(t.pool):
            v(f'{pre}be_{j}', ten, 'swimlane;html=1;childLayout=stackLayout;resizeParent=1;resizeParentMax=0;horizontal=0;startSize=30;horizontalStack=0;collapsible=0;fontStyle=1;fillColor=#DCE6F5;strokeColor=#5B6B88;swimlaneFillColor=#FFFFFF;' + F, '1', X0, y, t.W, h)
            for l in lans: v(f'{pre}l_{l}', t.lan[l][3] if len(lans) > 1 else '', f'swimlane;html=1;startSize={30 if len(lans) > 1 else 0};horizontal=0;collapsible=0;fontStyle=0;fillColor=#F3F6FB;strokeColor=#5B6B88;swimlaneFillColor=#FFFFFF;whiteSpace=wrap;' + F, f'{pre}be_{j}', 30, t.lan[l][0] - y, t.W - 30, t.lan[l][1])
        canh = {}
        for _, a, b, nh, k, sr, sv, Q in t.canh: canh.setdefault(a, []).append(sr); canh.setdefault(b, []).append(sv); canh.setdefault(a, []).append('r' + sr)
        for ma, n in t.n.items():
            st = kieu(n['t'])
            if n['t'] == 'X' and 'T' in canh[ma] and 'rL' in canh[ma] and 'B' not in canh[ma]:
                st = st.replace('verticalLabelPosition=top;verticalAlign=bottom;', 'verticalLabelPosition=bottom;verticalAlign=top;')
            elif n['t'] in ('X', 'P', 'EG') and 'T' in canh[ma]:
                n['c'] = gay(n['c'].replace('<br>', ' '), 13); st = st.replace('align=center;', 'labelPosition=left;align=right;')
            if n['t'] in SK and 'B' in canh[ma]: st = st.replace('verticalLabelPosition=bottom;verticalAlign=top;', 'verticalLabelPosition=top;verticalAlign=bottom;')
            v(pre + ma, n['c'], st, f'{pre}l_{n["l"]}', n['cx'] - n['w'] // 2 - X0 - 30, n['cy'] - n['h'] // 2 - t.lan[n['l']][0], n['w'], n['h'])
        ST = {'S': 'endArrow=block;endFill=1;strokeColor=#1E2433;', 'M': 'dashed=1;dashPattern=8 4;endArrow=block;endFill=0;startArrow=oval;startFill=0;startSize=7;strokeColor=#5B6B88;', 'N': 'dashed=1;dashPattern=1 3;endArrow=none;strokeColor=#7A8194;'}
        PT = {'R': (1, .5), 'L': (0, .5), 'T': (.5, 0), 'B': (.5, 1)}
        for j, a, b, nh, k, sr, sv, Q in t.canh:
            (ax, ay), (bx, by) = PT[sr], PT[sv]
            L = sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(Q, Q[1:])); w = rong(nh, 6)
            if k == 'M': d, ox, oy = L / 2, 0, 0
            elif sr in 'RL': d, ox, oy = w / 2 + 6, 0, -9
            else: d, ox, oy = 14, w / 2 + 6, 0
            if k == 'S' and sum(c[1] == a and c[5] == sr for c in t.canh) > 1 and Q[-1][1] == Q[-2][1] and abs(Q[-1][0] - Q[-2][0]) > w + 20: d, ox, oy = L - 16 - w / 2, 0, -9
            st = (f'html=1;edgeStyle=orthogonalEdgeStyle;rounded=1;jumpStyle=arc;jumpSize=8;exitX={ax};exitY={ay};exitDx=0;exitDy=0;entryX={bx};entryY={by};entryDx=0;entryDy=0;labelBackgroundColor=#FFFFFF;fontFamily=Arial;fontSize=11;fontColor=#1E2433;' + ST[k])
            pts = ''.join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in Q[1:-1])
            o.append(f'<mxCell id="{pre}noi_{j}" value="{e(nh)}" style="{st}" edge="1" parent="1" source="{pre}{a}" target="{pre}{b}"><mxGeometry x="{-1 + 2 * d / L:.3f}" relative="1" as="geometry"><mxPoint x="{ox:.0f}" y="{oy}" as="offset"/>' + (f'<Array as="points">{pts}</Array>' if pts else '') + '</mxGeometry></mxCell>')
        return boc(t.sp['ma'], t.sp['ten'], o)


def boc(ma, ten, o):
    return (f'<diagram id="bpmn-{ma}" name="{e(ten)}"><mxGraphModel dx="1400" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>' + ''.join(o) + '</root></mxGraphModel></diagram>')


def chu_giai():
    o = ['<mxCell id="cg" value="&lt;b&gt;Chú giải ký hiệu&lt;/b&gt;" style="text;html=1;align=left;verticalAlign=middle;fontFamily=Arial;fontSize=18;fontColor=#1E2433;" vertex="1" parent="1"><mxGeometry x="40" width="500" height="34" as="geometry"/></mxCell>']
    for i, (ty, ten, y) in enumerate(CHU_GIAI):
        cx, cy = 130 + (i % 2) * 560, 100 + (i // 2) * 100
        if ty in ('->', '-->'):
            st = 'endArrow=block;endFill=1;strokeColor=#1E2433;' if ty == '->' else 'dashed=1;dashPattern=8 4;endArrow=block;endFill=0;startArrow=oval;startFill=0;strokeColor=#5B6B88;'
            o.append(f'<mxCell id="cg{i}" style="html=1;{st}" edge="1" parent="1"><mxGeometry relative="1" as="geometry"><mxPoint x="{cx - 60}" y="{cy}" as="sourcePoint"/><mxPoint x="{cx + 60}" y="{cy}" as="targetPoint"/></mxGeometry></mxCell>')
        else:
            w, h = kich(ty); o.append(f'<mxCell id="cg{i}" value="" style="{kieu(ty)}" vertex="1" parent="1"><mxGeometry x="{cx - w // 2}" y="{cy - h // 2}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        o.append(f'<mxCell id="cgt{i}" value="{e(f"<b>{ten}</b><br>{y}")}" style="text;html=1;whiteSpace=wrap;align=left;verticalAlign=middle;{F}" vertex="1" parent="1"><mxGeometry x="{cx + 90}" y="{cy - 35}" width="350" height="70" as="geometry"/></mxCell>')
    return boc('chu-giai', 'Chú giải ký hiệu', o)


def mot_anh(v):
    """Nhờ trình xem của draw.io vẽ một trang rồi chụp lại (cần mạng)."""
    from playwright.sync_api import sync_playwright
    xml = (GOC / 'BPMN_Kho_BK.drawio').read_text(encoding='utf-8')
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        for i, m in v:
            P = b.new_page(viewport={'width': 3600, 'height': 2000}, device_scale_factor=1.5)
            cfg = json.dumps({'xml': xml, 'page': i, 'nav': False, 'toolbar': '', 'resize': True, 'border': 20, 'auto-fit': False, 'lightbox': False})
            P.set_content('<body style="margin:0;background:#fff"><div class="mxgraph" data-mxgraph="%s"></div><script src="https://viewer.diagrams.net/js/viewer-static.min.js"></script>' % html.escape(cfg, quote=True))
            P.wait_for_selector('.mxgraph svg', timeout=60000); P.wait_for_timeout(1200)
            P.locator('.mxgraph svg').first.screenshot(path=str(GOC / 'bpmn' / f'{m}.png')); P.close()
        b.close()


def anh(ma):
    from concurrent.futures import ThreadPoolExecutor
    v = list(enumerate(ma)); (GOC / 'bpmn').mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as x: list(x.map(mot_anh, [v[i::4] for i in range(4)]))


if __name__ == '__main__':
    T = [Trang(s) for s in TRANG]; loi = 0
    for t in T:
        for l in t.kiem(): print(t.sp['ma'], '·', l); loi += 1
    x = '<mxfile host="app.diagrams.net">' + T[0].xml(0) + chu_giai() + ''.join(t.xml(i) for i, t in enumerate(T[1:], 1)) + '</mxfile>'
    (GOC / 'BPMN_Kho_BK.drawio').write_text(x, encoding='utf-8', newline='\n')
    print(len(T) + 1, 'trang,', loi, 'chỗ cần xem')
    if '--khong-anh' not in sys.argv: anh([T[0].sp['ma'], 'chu-giai'] + [t.sp['ma'] for t in T[1:]])
