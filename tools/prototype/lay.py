# -*- coding: utf-8 -*-
"""Lấy giao diện staging cho prototype: đi qua mọi trang của một vai, mở thử tab / menu / hộp thoại, lưu HTML thô.

python tools/prototype/lay.py admin|quan_kho|lucky|pic_phu [đường-dẫn…]
Chỉ xem: mọi lệnh ghi (POST, PATCH, PUT, DELETE) bị chặn ngay ở trình duyệt. Bản thô nằm ngoài repo (.claude/proto-raw)
vì còn tên người thật; ghep.py che tên rồi mới đưa vào prototype.
"""
import json, pathlib, re, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'staging'))
sys.stdout.reconfigure(encoding='utf-8')
from playwright.sync_api import sync_playwright
from common import AUTH, BASE

RAW = AUTH.parent / 'proto-raw'
GOC = {'admin': '/panel', 'quan_kho': '/head', 'lucky': '/staff', 'pic_phu': '/staff'}
ID = re.compile(r'/(?:[0-9a-f]{8}-[0-9a-f-]{27}|[0-9A-F]{24}|[0-9a-f]{24}|\d{6,})(?=/|$|\?)')
mau = lambda u: ID.sub('/:id', u.split('?')[0].split('#')[0])
CAM = re.compile(r'đăng xuất|sign out|log ?out|tải lại trang|sắp xếp theo|chọn ngày~|trang (trước|sau)|^button\|(trước|sau)(~|$)|^button\|#(~|$)|xuất excel|tải (file|về)', re.I)

# đánh dấu nút bằng data-k, ghi giá trị ô nhập ra HTML, rồi trả về HTML của vùng chính và các lớp nổi
JS = r'''()=>{
const ST=['Trong kho','Đang ở studio','Đang cho mượn','Đã rời kho','Đã tiêu hủy','Thất lạc','Chờ xuất kho','Chờ duyệt','Đã duyệt','Đang mượn','Đã trả','Từ chối','Đã huỷ','Đang chuẩn bị','Đã gửi','Đang giao','Đã giao','Đã mang về','Quá hạn'];
const main=[...document.querySelectorAll('main')].pop();
const ov=[...document.body.children].filter(e=>e.id!='root'&&!['SCRIPT','STYLE'].includes(e.tagName)&&!e.matches('[data-sonner-toaster],section[aria-label*=otif]')&&e.innerHTML.trim());
const n=s=>(s||'').trim().replace(/[0-9A-F]{24}/g,'#').replace(/\d+/g,'#').replace(/\s+/g,' ').slice(0,70);
const mark=(r,p)=>{const seen={};r.querySelectorAll('button,[role=tab],[role=combobox],[role=menuitem],[role=option],[role=switch],[role=checkbox],a[href],tr[class*=cursor-pointer]').forEach(e=>{
 if(e.tagName=='A'){return}
 const tr=e.closest('tbody tr');let k=p+(e.getAttribute('role')||e.tagName.toLowerCase())+'|'+n(e.getAttribute('aria-label')||(e.tagName=='TR'?'dong':e.innerText)||e.title);
 if(tr){const t=tr.innerText;k+='|'+(ST.filter(s=>t.includes(s))[0]||'')}
 else{seen[k]=(seen[k]||0)+1;if(seen[k]>1)k+='~'+seen[k]}
 e.setAttribute('data-k',k)})};
mark(main,'');const root=document.getElementById('root');
root.querySelectorAll('button').forEach(e=>{if(!main.contains(e))e.setAttribute('data-k','KHUNG|'+n(e.getAttribute('aria-label')||e.innerText))});
ov.forEach(o=>mark(o,'*'));
document.querySelectorAll('input').forEach(i=>{if(i.type=='checkbox'||i.type=='radio'){i.checked?i.setAttribute('checked',''):i.removeAttribute('checked')}else if(i.type!='file')i.setAttribute('value',i.value)});
document.querySelectorAll('textarea').forEach(t=>{t.textContent=t.value});
document.querySelectorAll('select').forEach(s=>[...s.options].forEach((o,i)=>i==s.selectedIndex?o.setAttribute('selected',''):o.removeAttribute('selected')));
let khung=root.cloneNode(true);[...khung.querySelectorAll('main')].pop().innerHTML='';
return {main:main.innerHTML,mcls:main.className,ov:ov.map(o=>o.outerHTML).join(''),
 loai:ov.some(o=>o.matches('[role=dialog],[role=alertdialog]')||(o.querySelector('[role=dialog],[role=alertdialog]')&&!o.matches('[data-radix-popper-content-wrapper]')))?'hop':'noi',
 khung:khung.innerHTML,url:location.pathname+location.search,title:document.title,
 keys:[...main.querySelectorAll('[data-k]')].filter(e=>e.offsetParent&&!e.disabled&&!e.closest('[inert]')).map(e=>e.getAttribute('data-k')),
 ovkeys:ov.flatMap(o=>[...o.querySelectorAll('[role=menuitem]')]).filter(e=>!e.hasAttribute('data-disabled')).map(e=>e.getAttribute('data-k')),
 khungkeys:[...root.querySelectorAll('[data-k^=KHUNG]')].filter(e=>e.offsetParent).map(e=>e.getAttribute('data-k')),
 links:[...document.querySelectorAll('#root a[href]')].map(a=>a.getAttribute('href')).filter(h=>h.startsWith('/'))}}'''
gon = lambda h: re.sub(r'radix-[^"\s]+|data-k="[^"]*"|\d+ (giây|phút) trước|style="[^"]*"', '', h)


class Lay:
    def __init__(self, b, acc):
        self.acc, self.goc = acc, GOC[acc]
        c = b.new_context(storage_state=str(AUTH / f'{acc}.json'), viewport={'width': 1440, 'height': 1000})
        c.route('**/api/**', lambda r: r.continue_() if r.request.method in ('GET', 'HEAD', 'OPTIONS') or r.request.url.endswith('/samples/lookup') else r.abort())
        self.p = c.new_page()
        self.p.set_default_timeout(6000); self.p.set_default_navigation_timeout(60000)
        self.f = RAW / f'{acc}.json'
        self.d = json.loads(self.f.read_text(encoding='utf-8')) if self.f.exists() else {'khung': {}, 'trang': {}}

    def mo(self, u):
        for i in range(3):
            try:
                self.p.goto(BASE + u, wait_until='domcontentloaded')
                try: self.p.wait_for_load_state('networkidle', timeout=9000)
                except Exception: pass
                self.p.wait_for_timeout(1300)
                s = self.p.evaluate(JS)
                if '/login' not in s['url'] and len(s['main']) > 200:
                    return s
            except Exception as e:
                print('   mở lại', u, str(e)[:80], flush=True)
            self.p.wait_for_timeout(3000)
        raise RuntimeError('không mở được ' + u)

    def bam(self, k):
        self.p.locator(f'[data-k={json.dumps(k, ensure_ascii=False)}]:visible').first.click(timeout=3500)
        self.p.wait_for_timeout(750)
        return self.p.evaluate(JS)

    def trang(self, u):
        t0, s = time.time(), self.mo(u)
        T = {'url': s['url'], 'title': s['title'], 'main': s['main'], 'mcls': s['mcls'], 'act': {}}
        kh = 'shop' if '/shops' in s['url'] else 'team' if '/team' in s['url'] else 'chung'
        self.d['khung'].setdefault(kh, s['khung'])
        ks = [k for k in dict.fromkeys(s['keys']) if not CAM.search(k)]
        if u == self.goc:
            ks += [k for k in dict.fromkeys(s['khungkeys']) if not CAM.search(k)]
        dem, ks2 = {}, []
        for k in ks:                                      # "Xoá A", "Xoá B"…: mỗi loại thao tác lấy 2 dòng là đủ
            m = re.match(r'(?:button|switch|checkbox)\|(Đổi|Xoá|Xóa|Kéo|Sửa|Ẩn|Hiện|Thao tác|Di chuyển|Lên|Xuống|Mở|Bật|Tắt|Chọn|Khóa|Khoá|Đặt|Thêm)\b', k)
            if m:
                dem[m.group()] = dem.get(m.group(), 0) + 1
                if dem[m.group()] > 2: continue
            ks2.append(k)
        ks = ks2
        links, goc = list(s['links']), gon(s['main'])
        for k in ks[:60]:
            if 'Chọn ngày' in k:                          # lịch chọn ngày giống nhau ở mọi trang: lấy một lần
                if self.d.get('lich'): continue
                self.d['lich'] = 1
            try:
                r = self.bam(k)
            except Exception:
                if self.p.evaluate(JS)['ov']: self.p.keyboard.press('Escape')
                continue
            if mau(r['url']) != mau(s['url']):
                T['act'][k] = {'t': 'di', 'u': r['url']}; links.append(r['url']); s = self.mo(u)
            elif r['ov']:
                T['act'][k] = {'t': r['loai'], 'h': r['ov']}
                for m in dict.fromkeys(r['ovkeys']):
                    if CAM.search(m): continue
                    try:
                        if not self.p.evaluate(JS)['ov']: self.bam(k)
                        x = self.bam(m)
                        if mau(x['url']) != mau(s['url']):
                            T['act'][k + '>' + m] = {'t': 'di', 'u': x['url']}; links.append(x['url']); s = self.mo(u)
                        elif x['ov'] and gon(x['ov']) != gon(r['ov']):
                            T['act'][k + '>' + m] = {'t': x['loai'], 'h': x['ov']}; s = self.mo(u)
                        else: s = self.mo(u)
                    except Exception: s = self.mo(u)
                self.p.keyboard.press('Escape'); self.p.wait_for_timeout(250)
                x = self.p.evaluate(JS)
                if x['ov'] or gon(x['main']) != goc: s = self.mo(u)
            elif gon(r['main']) != goc:
                T['act'][k] = {'t': 'doi', 'h': r['main']}; links += r['links']; s = self.mo(u)
        self.d['trang'][u] = T
        self.f.write_text(json.dumps(self.d, ensure_ascii=False), encoding='utf-8')
        print(f"{self.acc} {u} · {len(ks)} nút, lưu {len(T['act'])} · {len(s['main'])//1024} KB · {time.time()-t0:.0f}s", flush=True)
        return links

    def di(self, ds=None):
        cho, da = list(ds or [self.goc]), set() if ds else {mau(u) for u in self.d['trang']}
        if not ds and self.goc in self.d['trang']:
            cho = re.findall(r'href="(/[^"]+)"', ''.join(self.d['khung'].values()) + ''.join(t['main'] for t in self.d['trang'].values()))
        while cho:
            u = cho.pop(0).replace('&amp;', '&')
            m = mau(u)
            if m in da or not m.startswith(self.goc): continue
            da.add(m)
            try:
                x = self.trang(u if '?' not in u or ds else u.split('?')[0])
                if not ds: cho += x
            except Exception as e:
                print('LỖI', self.acc, u, str(e)[:160], flush=True)


if __name__ == '__main__':
    RAW.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        Lay(b, sys.argv[1]).di(sys.argv[2:])
        b.close()
    print('XONG', sys.argv[1], flush=True)
