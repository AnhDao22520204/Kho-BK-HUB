# -*- coding: utf-8 -*-
"""
Chụp màn hình lúc test Không đạt và gắn ảnh vào việc trên Hub.

  python tools/staging/anh.py 71=loi.png,loi2.png     gắn thêm ảnh vào mô tả của việc 71 (giữ nguyên chữ cũ)

Tự động: Result (common.py) gọi chup_loi() khi chấm Không đạt, hub.py gọi gan() khi tạo việc MỚI. Không đụng việc đã có.
Trước khi chụp, dán ô xám lên tên người, số điện thoại, email, IP, link mượn, mã QR; chụp xong gỡ ra, trang không đổi gì.
Ảnh chỉ nằm trên máy (.claude/anh-loi) và trên Hub, không lên GitHub.
"""
import base64, re, struct, sys, uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from che import RIENG

SHOT_DIR = Path('D:/Downloads/DLH/Kho BK/.claude/anh-loi')
_OVERLAY = r"""([names, cols]) => {
  document.getElementById('che-anh')?.remove();
  const box = document.createElement('div'); box.id = 'che-anh';
  box.style.cssText = 'position:fixed;inset:0;z-index:2147483647;pointer-events:none';
  let n = 0;
  const put = r => { if (r.width < 2 || r.height < 2 || r.bottom < 0 || r.top > innerHeight) return; n++;
    const d = document.createElement('div');
    d.style.cssText = `position:absolute;left:${r.left - 2}px;top:${r.top - 1}px;width:${r.width + 4}px;height:${r.height + 2}px;background:#9CA3AF;border-radius:3px`; box.append(d); };
  for (const e of document.querySelectorAll('dt,th,span,div,p')) {     // tên ghi cạnh nhãn "Người mượn" thì che ở mọi chỗ trong trang
    if (e.childElementCount || e.closest('thead,nav,aside') || !/^người (mượn|nhận)$/iu.test(e.textContent.trim())) continue;
    const v = e.nextElementSibling?.innerText?.trim(); if (v && v.length > 1 && v.length < 60 && !v.includes('TEST-AUTO') && !v.includes('\n')) names = [v, ...names]; }
  const B = '(?<![\\p{L}\\p{N}])', E = '(?![\\p{L}\\p{N}])';
  const re = new RegExp([...names.map(x => B + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + E),
    '[\\w.+-]+@[\\w-]+\\.[\\w.]+', B + '(?:\\+?84|0)[ .]?\\d(?:[ .-]?\\d){8}' + E, B + '(?:\\d{1,3}\\.){3}\\d{1,3}' + E, 'https?://\\S+'].join('|'), 'giu');
  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let t; t = w.nextNode();) for (const m of t.nodeValue.matchAll(re)) {
    const g = document.createRange(); g.setStart(t, m.index); g.setEnd(t, m.index + m[0].length); [...g.getClientRects()].forEach(put); }
  for (const i of document.querySelectorAll('input,textarea,select')) {
    const v = i.tagName === 'SELECT' ? (i.selectedOptions[0]?.text || '') : i.value; re.lastIndex = 0; if (v && re.test(v)) put(i.getBoundingClientRect()); }
  const col = new RegExp(cols, 'iu');                       // cột chứa tên người: che cả ô, trừ dữ liệu thử
  for (const tb of document.querySelectorAll('table')) {
    const ten = [...tb.querySelectorAll('thead th')].map(x => x.innerText.trim());
    const nguoi = ten.some(x => /điện thoại|vai trò/iu.test(x));       // bảng người: cột "Tên" cũng là tên người
    const h = ten.map(x => col.test(x) || (nguoi && /^(họ )?tên$/iu.test(x)));
    for (const r of tb.querySelectorAll('tbody tr')) [...r.cells].forEach((c, k) => {
      if (h[k] && r.cells.length === h.length && /\p{L}/u.test(c.innerText) && !c.innerText.includes('TEST-AUTO')) put(c.getBoundingClientRect()); }); }
  for (const e of document.querySelectorAll('dt,th,label,span,div,p')) {  // "Người mượn" rồi tới tên, ở trang chi tiết và form
    if (e.childElementCount || e.closest('thead,nav,aside') || !/^(người (mượn|nhận|duyệt|gán|tạo|gửi|bàn giao|nhận trả)|họ tên)\s*[*:]?$/iu.test(e.textContent.trim())) continue;
    const v = e.nextElementSibling; if (v && v.innerText && v.innerText.length < 80 && !v.innerText.includes('TEST-AUTO')) put(v.getBoundingClientRect()); }
  if (/\/borrowers\/[^/]+/.test(location.pathname)) document.querySelectorAll('h1,h2,[aria-current="page"]').forEach(e => e.innerText.includes('TEST-AUTO') || put(e.getBoundingClientRect()));
  document.querySelectorAll('canvas,img[src^="data:"],img[src^="blob:"],img[alt*="QR" i],svg[class*="qr" i]').forEach(e => put(e.getBoundingClientRect()));
  document.body.append(box); return n; }"""
_COLS = r'^(người|pic|khách|chủ|host|email|điện thoại|sđt|số điện thoại|liên hệ|thao tác bởi|tài khoản)'


def _names():
    out = [t for t, _ in RIENG['ten']] + list(RIENG['ten_that'].values())
    return sorted({x for x in out if x}, key=len, reverse=True)


def chup(page, path, locs=()):
    """Chụp khung đang thấy, đã che. locs: các chỗ cần khoanh đỏ."""
    for l in locs:
        l.scroll_into_view_if_needed()
        l.evaluate("e => { e.dataset.anhcu = e.style.outline; e.style.outline = '3px solid #E02424' }")
    page.evaluate(_OVERLAY, [_names(), _COLS])            # che hỏng thì ném lỗi và KHÔNG chụp
    try:
        page.screenshot(path=str(path), timeout=8000)
    finally:
        page.evaluate("document.getElementById('che-anh')?.remove()")
        for l in locs:
            l.evaluate("e => { e.style.outline = e.dataset.anhcu; delete e.dataset.anhcu }")
    return path


def chup_loi(page, tc, account):
    """Chụp lúc Không đạt. Hỏng thì trả None, không làm hỏng lượt test."""
    try:
        if page is None or page.is_closed():
            return None
        SHOT_DIR.mkdir(parents=True, exist_ok=True)
        name = re.sub(r'[^\w.-]+', '_', f'{tc}-{account}') + '.png'
        (SHOT_DIR / name).unlink(missing_ok=True)         # không để ảnh lượt trước bị gắn nhầm
        chup(page, SHOT_DIR / name)
        return name
    except Exception as e:
        print('  không chụp được ảnh lỗi:', tc, str(e).splitlines()[0][:120])
        return None


def gan(page, call, issue_id, files):
    """Tải ảnh lên Hub rồi chèn vào mô tả, trước phần "Vì sao cần sửa" nếu có. Trả về số ảnh trong mô tả."""
    ws, prj = RIENG['ws'], RIENG['project']
    url = f'/api/workspaces/{ws}/projects/{prj}/issues/{issue_id}/'
    base = f'/api/assets/v2/workspaces/{ws}/projects/{prj}/'
    old, block = call(page, 'GET', url)['description_html'] or '', ''
    for f in map(Path, files):
        raw = f.read_bytes()
        w, h = struct.unpack('>II', raw[16:24])           # kích thước ghi ở đầu file PNG
        r = call(page, 'POST', base, {'entity_identifier': issue_id, 'entity_type': 'ISSUE_DESCRIPTION', 'name': f.name, 'type': 'image/png', 'size': len(raw)})
        st = page.evaluate("""async ([d, b]) => { const f = new FormData(); for (const k in d.fields) f.append(k, d.fields[k]);
            f.append('file', new Blob([Uint8Array.from(atob(b), c => c.charCodeAt(0))], {type: 'image/png'}));
            return (await fetch(d.url, {method: 'POST', body: f})).status }""", [r['upload_data'], base64.b64encode(raw).decode()])
        if st not in (200, 201, 204):
            raise RuntimeError(f'tải ảnh lên Hub lỗi {st}')
        call(page, 'PATCH', f"{base}{r['asset_id']}/", {})
        k, ww = uuid.uuid4(), min(w, 760)
        block += (f'<image-component data-id="{k}" src="{r["asset_id"]}" width="{ww}px" height="{round(h * ww / w)}px" id="{k}" '
                  f'aspectratio="{w / h}" alignment="left" status="uploaded"></image-component>')
    m = re.search(r'<p[^>]*>\s*<strong>Vì sao cần sửa', old)
    call(page, 'PATCH', url, {'description_html': old[:m.start()] + block + old[m.start():] if m else old + block})
    return call(page, 'GET', url)['description_html'].count('<image-component')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    import hub
    from playwright.sync_api import sync_playwright
    viec = {int(a.split('=')[0]): a.split('=')[1].split(',') for a in sys.argv[1:]}
    with sync_playwright() as p:
        g = p.chromium.launch(channel='msedge').new_context(storage_state=str(hub.AUTH / 'hub.json')).new_page()
        g.goto(hub.HUB + '/', wait_until='domcontentloaded')
        for i in hub._issues(g):
            if i['sequence_id'] in viec:
                print(i['sequence_id'], 'có', gan(g, hub._call, i['id'], viec[i['sequence_id']]), 'ảnh')
