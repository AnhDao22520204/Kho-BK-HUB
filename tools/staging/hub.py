# -*- coding: utf-8 -*-
"""
Tự log các trường hợp Không đạt lên Syncore Hub, project "Quản lí kho BK", giao cho người phụ trách.

  python tools/staging/hub.py                       log từ báo cáo mới nhất
  python tools/staging/hub.py <báo cáo.md>          log từ một báo cáo khác
  python tools/staging/hub.py --dry-run             chỉ in ra, không tạo việc

run.py tự gọi sau mỗi lần test. Quy tắc:
  - Chỉ log kết quả "Không đạt". "Cần xem" là chờ người chốt hoặc lỗi kỹ thuật của script nên không log.
  - Mỗi mã test một việc, tên bắt đầu bằng "[Test <mã>]". Đã có việc cùng mã (kể cả đã Done) thì KHÔNG tạo thêm.
  - Việc từng log mà người đã xoá trên Hub thì KHÔNG tạo lại (nhớ trong .claude/hub-da-log.json).
  - Lời văn dễ hiểu nằm ở viec_hub.py. Lỗi mới chưa có ở đó thì viết thêm rồi chạy viec_hub.py <số việc>.
  - Việc mới có kèm ảnh chụp lúc Không đạt (anh.py), đã che tên người, số điện thoại, email, link, QR.
  - Không sửa, không đóng, không xoá việc nào đã có trên Hub: chỉ tạo mới.
Phiên đăng nhập do người dùng tự đăng nhập: python tools/staging/login.py hub
"""
import html, json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).parent))
from common import AUTH, RESULT_DIR, RIENG, che
import anh
import notes
import viec_hub

HUB = RIENG['hub']                       # địa chỉ, project, người nhận: trong .claude/rieng.json, không lên GitHub
WS, PROJECT, MA = RIENG['ws'], RIENG['project'], RIENG['ma_viec']
ASSIGNEE = RIENG['nguoi_nhan']           # tên hiển thị trên Hub
STATE = 'Todo'
REPORT_URL = 'https://github.com/AnhDao22520204/Kho-BK-HUB/blob/main/docs/kiem-thu/ket-qua/moi-nhat.md'
API = f'/api/workspaces/{WS}/projects/{PROJECT}/'
NAMES = {'admin': 'Admin', 'quan_kho': 'Quản kho', 'lucky': 'PIC chính (Lucky)', 'pic_phu': 'PIC phụ'}
MERGED = {'ST-12d': 'ST-13', 'UAT-PC-03.12': 'ST-13', 'UAT-PC-03.13': 'ST-13', 'UAT-PP-03.6': 'ST-13',
          'UAT-QK-05.4': 'UAT-QK-07.2', 'UAT-PC-10.2': 'TC-03', 'UAT-PP-07.3': 'TC-11', 'UAT-AD-05.3': 'UAT-AD-05.3c'}  # mã nằm chung việc với mã khác
LOGGED = AUTH.parent / 'hub-da-log.json'   # {mã test: số việc} đã từng tạo
CODE = re.compile(r'^\[Test ([^\]]+)\]')


class HubError(Exception):
    pass


def _call(page, method, path, body=None):
    r = page.evaluate("""async ([m, u, b]) => {
        const h = {'Content-Type': 'application/json'};
        if (m !== 'GET') h['X-CSRFTOKEN'] = (await (await fetch('/auth/get-csrf-token/', {credentials: 'include'})).json()).csrf_token;
        const r = await fetch(u, {method: m, headers: h, credentials: 'include', body: b ? JSON.stringify(b) : undefined});
        const t = await r.text(); let d = null; try { d = JSON.parse(t) } catch (e) {}
        return {s: r.status, d, t: t.slice(0, 200)}; }""", [method, path, body])
    if r['s'] == 401:
        raise HubError('phiên đăng nhập Hub hết hạn, chạy: python tools/staging/login.py hub')
    if r['s'] == 204:          # PATCH thành công, không có nội dung trả về
        return None
    if r['s'] >= 300 or r['d'] is None:
        raise HubError(f'{method} {path} lỗi {r["s"]}: {r["t"]}')
    return r['d']


def _issues(page):
    out, cursor = [], '100:0:0'
    for _ in range(50):
        d = _call(page, 'GET', f'{API}issues/?per_page=100&cursor={cursor}')
        if isinstance(d, list):
            return d
        out += d['results']
        if not d.get('next_page_results'):
            return out
        cursor = d['next_cursor']
    raise HubError('danh sách việc quá dài, không dám tạo vì có thể trùng')


def _body(f, build):
    strip = lambda s: re.sub(r'`([^`]*)`', r'<code>\1</code>', re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html.escape(s)))
    who = NAMES.get(f['account'], f['account'])
    if f['tc'] in viec_hub.VIEC:                       # đã có lời văn dễ hiểu
        return viec_hub.than(f['tc'], who)
    how, want = notes.NOTES.get(f['tc'], ('', ''))
    p = [('Đang thử', f['title']), ('Vấn đề', f['note']), ('Nên thế nào', want), ('Cách thử lại', how), ('Thử bằng tài khoản', who)]
    rows = ''.join(f'<p><strong>{k}:</strong> {strip(v)}</p>' for k, v in p if v)
    return rows + f'<p><a href="{REPORT_URL}">Báo cáo test mới nhất trên GitHub</a></p>'


def _priority(f):
    t = f['note'] + ' '.join(notes.NOTES.get(f['tc'], ()))
    return 'high' if 'mức Cao' in t else 'low' if 'Lỗi nhẹ' in t else 'medium'


def log(fails, build='', dry=False):
    """fails: [{tc, account, title, note}]. Trả về [(tc, số việc, link, 'mới' | 'đã có' | 'đã có (Done)…')]."""
    auth = AUTH / 'hub.json'
    uniq = list({f['tc']: f for f in reversed(fails)}.values())[::-1]
    if not uniq:
        return []
    if not auth.exists():
        raise HubError('chưa đăng nhập Hub cho harness, chạy: python tools/staging/login.py hub')
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        try:
            ctx = b.new_context(storage_state=str(auth))
            page = ctx.new_page()
            page.goto(HUB + '/', wait_until='domcontentloaded')
            states = _call(page, 'GET', API + 'states/')
            who = [m['member']['id'] for m in _call(page, 'GET', f'/api/workspaces/{WS}/members/')
                   if m['member']['display_name'] == ASSIGNEE]
            if len(who) != 1:
                raise HubError(f'không tìm thấy đúng 1 người tên {ASSIGNEE}')
            state = next(s['id'] for s in states if s['name'] == STATE)
            names = {s['id']: s['name'] for s in states}
            have = {m.group(1): i for i in _issues(page) if (m := CODE.match(i['name']))}
            done = json.loads(LOGGED.read_text(encoding='utf-8')) if LOGGED.exists() else {}
            done |= {tc: i['sequence_id'] for tc, i in have.items()}
            out = []
            for f in uniq:
                key = MERGED.get(f['tc'], f['tc'])
                i, kind = have.get(key), 'đã có'
                if i:
                    kind += f' ({names.get(i.get("state_id"), "?")})'
                elif key in done:
                    out.append((f['tc'], done[key], '', 'đã bị xoá trên Hub, không tạo lại'))
                    continue
                elif dry:
                    out.append((f['tc'], '?', '', 'sẽ tạo'))
                    continue
                else:
                    i = _call(page, 'POST', API + 'issues/', {
                        'name': f'[Test {f["tc"]}] {viec_hub.VIEC[f["tc"]][0] if f["tc"] in viec_hub.VIEC else f["title"]}'[:250], 'description_html': _body(f, build),
                        'priority': _priority(f), 'state_id': state, 'assignee_ids': who, 'project_id': PROJECT})
                    kind = 'mới'
                    done[f['tc']] = i['sequence_id']
                    LOGGED.write_text(json.dumps(done, ensure_ascii=False), encoding='utf-8')
                    if f.get('shot'):                      # ảnh hỏng thì việc vẫn có, chỉ ghi lại
                        try:
                            anh.gan(page, _call, i['id'], [anh.SHOT_DIR / f['shot']])
                            kind = 'mới, có ảnh'
                        except Exception as e:
                            kind = f'mới, chưa gắn được ảnh: {str(e).splitlines()[0][:80]}'
                n = i['sequence_id']
                out.append((f['tc'], n, f'{HUB}/{WS}/browse/{MA}-{n}/', kind))
            LOGGED.write_text(json.dumps(done, ensure_ascii=False), encoding='utf-8')
            ctx.storage_state(path=str(auth))            # gia hạn phiên
            return out
        finally:
            b.close()


def section(rows=None, error=None):
    """Phần "Việc trên Hub" của báo cáo."""
    L = ['## Việc đã log lên Syncore Hub', '']
    if error:
        return L + [f'⚠️ Chưa log được: {error}', '']
    if not rows:
        return L + ['Không có trường hợp Không đạt nào để log.', '']
    L += ['Mỗi trường hợp Không đạt là một việc giao cho người phụ trách. Đã có việc cùng mã thì không tạo trùng.', '',
          '| Mã test | Việc | Tình trạng |', '|---|---|---|']
    return L + [f'| {tc} | ' + (f'[QUNLKHOBK-{n}]({u})' if u else f'QUNLKHOBK-{n}') + f' | {k} |' for tc, n, u, k in rows] + ['']


def from_report(text):
    """Đọc lại các dòng Không đạt từ báo cáo md."""
    acc, out = None, []
    heads = {'## Admin': 'admin', '## Quản kho': 'quan_kho', '## PIC chính': 'lucky', '## PIC phụ': 'pic_phu'}
    for l in text.split('\n'):
        if l.startswith('## '):
            acc = next((v for k, v in heads.items() if l.startswith(k)), None)
        c = l.split(' | ')
        if acc and len(c) == 5 and c[3].strip() == '❌ Không đạt':
            note = c[4].rstrip().removesuffix('|').split('<br>' + notes.MARK)[0].strip()
            out.append({'tc': c[0][2:].strip(), 'account': acc, 'title': c[2].strip(), 'note': note})
    return out


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    files = [a for a in sys.argv[1:] if not a.startswith('--')]
    f = Path(files[0]) if files else RESULT_DIR / 'moi-nhat.md'
    text = f.read_text(encoding='utf-8')
    build = (re.search(r'Bản build staging: `([^`]+)`', text) or [0, ''])[1]
    try:
        rows = log(from_report(text), build, '--dry-run' in sys.argv)
    except HubError as e:
        sys.exit(f'Chưa log được: {e}')
    for r in rows:
        print(*r, sep=' · ')
    if '--dry-run' not in sys.argv and rows:
        base = re.sub(r'\n## Việc đã log lên Syncore Hub\n.*?(?=\n## |\Z)', '', text, flags=re.S).rstrip()
        new = che(base + '\n\n' + '\n'.join(section(rows)))
        for g in RESULT_DIR.glob('*.md'):                  # moi-nhat.md và bản có ngày giờ giống hệt nhau
            if g == f or g.read_text(encoding='utf-8') == text:
                g.write_text(new, encoding='utf-8')
