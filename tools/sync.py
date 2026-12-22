# -*- coding: utf-8 -*-
"""
Harness đồng bộ Kho BK: tìm file đã đổi -> test tự động -> đạt thì đẩy GitHub.

Cách chạy:
  python sync.py            chạy tay, in báo cáo dễ đọc
  python sync.py --check    chỉ tìm thay đổi và test, KHÔNG commit/push
  python sync.py --hook     chế độ hook cuối lượt của Claude Code (đọc JSON từ stdin)

Xem giải thích đầy đủ ở docs/harness/README.md.
"""
import argparse, datetime, functools, http.server, json, os, re, shutil
import socket, subprocess, sys, threading, time
from pathlib import Path

# ----------------------------------------------------------------- cấu hình
HUB = Path(__file__).resolve().parent.parent                       # repo Kho-BK-HUB (tài liệu + prototype)
HD = HUB / 'docs' / 'huong-dan'                                     # hướng dẫn sử dụng (bài .md là bản gốc, PDF dựng từ bài)
PROTO = HUB / 'prototype'                                           # nơi lưu prototype trong repo
SRC = Path(os.environ.get('KHOBK_SRC', r'D:/Downloads/DLH/Kho BK'))  # thư mục đang sửa prototype
HD_SRC = SRC / 'Huong-dan-su-dung'                                  # bản PDF để gửi Zalo / in, đặt cạnh prototype
PDF_BAI = {'so-tay-flow.md'}                                        # chỉ cuốn theo flow có PDF (bỏ PDF từng tab ngày 22/12/2026)
TRAILER = 'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'
# Menu trái bản desktop phải có đủ các mục này (trang nào có mục Tồn kho thì là menu desktop)
MENU_CORE = ['brand.html', 'san-pham-chi-tiet.html', 'the-rfid-chi-tiet.html',
             'ton-kho.html', 'van-chuyen.html', 'xuat-studio.html']
LOG = SRC / '.claude' / 'sync-last.txt'

for s in (sys.stdout, sys.stderr):
    try: s.reconfigure(encoding='utf-8')
    except Exception: pass


def run(cmd, cwd=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if check and r.returncode:
        raise RuntimeError(f"{' '.join(map(str, cmd))}\n{r.stdout}{r.stderr}")
    return r.stdout


def git_changed(repo):
    """Các file đã đổi / mới trong repo (chưa commit)."""
    # So nội dung với commit gần nhất (bỏ qua khác biệt xuống dòng CRLF/LF) + file mới chưa theo dõi
    q = ['git', '-c', 'core.quotepath=off']
    run(q + ['update-index', '-q', '--refresh'], cwd=repo, check=False)
    out = run(q + ['diff', '--name-only', 'HEAD'], cwd=repo) + run(q + ['ls-files', '--others', '--exclude-standard'], cwd=repo)
    return sorted(set(l.strip() for l in out.splitlines() if l.strip()))


# ------------------------------------------------------- bước 1: tìm thay đổi
def proto_files():
    return sorted(list(SRC.glob('*.html')) + list(SRC.glob('bk-hub*.js')) + [SRC / 'bk-hub.css', SRC / 'xlsx-mini.js'])


def same_text(a, b):
    return a.read_bytes().replace(b'\r\n', b'\n') == b.read_bytes().replace(b'\r\n', b'\n')


def copy_prototype():
    """Chép file prototype nào khác bản trong repo. Trả về danh sách tên file đã chép."""
    copied = set()
    for f in proto_files():
        dst = PROTO / f.name
        if not dst.exists() or same_text(f, dst) is False:
            shutil.copy2(f, dst); copied.add(f.name)
    return sorted(copied)


def sync_guides():
    """Hướng dẫn sử dụng: bài .md hoặc ảnh đổi thì dựng lại PDF; hai thư mục PDF luôn giống nhau.
    PDF mới hoặc được sửa sau trong Huong-dan-su-dung thì chép vào repo. Không xoá file nào."""
    if not HD_SRC.exists():
        return
    changed = git_changed(HUB)
    anh = [f.rsplit('/', 1)[1] for f in changed if f.startswith('docs/huong-dan/anh/')]
    bai = [m for m in sorted(HD.glob('*.md')) if m.name in PDF_BAI and (
           f'docs/huong-dan/{m.name}' in changed or any(a in m.read_text(encoding='utf-8') for a in anh))]
    dung = [m for m in bai if not m.with_suffix('.pdf').exists() or m.with_suffix('.pdf').stat().st_mtime < m.stat().st_mtime
            or any((HD / 'anh' / a).exists() and (HD / 'anh' / a).stat().st_mtime > m.with_suffix('.pdf').stat().st_mtime
                   and a in m.read_text(encoding='utf-8') for a in anh)]
    if dung:
        run([sys.executable, str(HUB / 'tools' / 'huong-dan' / 'pdf.py'), *map(str, dung)])
    vua_dung = {m.stem + '.pdf' for m in dung}
    for f in sorted(HD_SRC.glob('*.pdf')):
        dst = HD / f.name
        if f.name in vua_dung or (dst.exists() and f.read_bytes() == dst.read_bytes()):
            continue
        if not dst.exists() or f.stat().st_mtime > dst.stat().st_mtime:
            shutil.copy2(f, dst)
    for f in sorted(HD.glob('*.pdf')):
        if f.name in vua_dung or not (HD_SRC / f.name).exists():
            shutil.copy2(f, HD_SRC / f.name)


# ----------------------------------------------------- bước 2: các bài test
REF_RE = re.compile(r'(?<![\w./-])([a-z0-9-]+\.html)')


def test_links(page, text):
    """Mọi tên trang .html được nhắc tới trong trang phải tồn tại."""
    errs = []
    for ref in sorted(set(REF_RE.findall(text))):
        if not (SRC / ref).exists():
            errs.append(f'{page}: nhắc tới trang không tồn tại "{ref}"')
    for js in re.findall(r'<script[^>]+src="([^":]+)"', text):
        if not (SRC / js.split('?')[0]).exists():
            errs.append(f'{page}: thiếu file script "{js}"')
    return errs


def test_menu(page, text):
    m = re.search(r'<aside.*?</aside>', text, re.S)
    if not m or 'ton-kho.html' not in m.group(0):
        return []                      # không phải menu desktop
    missing = [h for h in MENU_CORE if h not in m.group(0)]
    return [f'{page}: menu trái thiếu mục {", ".join(missing)}'] if missing else []


def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p


def test_browser(pages):
    """Mở từng trang bằng trình duyệt chạy ngầm; bắt lỗi JavaScript, lỗi tải file."""
    from playwright.sync_api import sync_playwright
    port = free_port()
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=str(SRC))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f'http://127.0.0.1:{port}/'
    errs = []
    try:
        with sync_playwright() as p:
            try:
                b = p.chromium.launch(channel='msedge')
            except Exception:
                b = p.chromium.launch()
            for page_name in pages:
                pg = b.new_page(viewport={'width': 1440, 'height': 900})
                found = []
                pg.route('**/favicon.ico', lambda r: r.fulfill(status=204, body=''))
                pg.on('pageerror', lambda e: found.append(f'lỗi JavaScript: {e}'))
                pg.on('console', lambda m: m.type == 'error' and found.append(f'console: {m.text}'))
                pg.on('requestfailed', lambda r: r.url.startswith(base) and found.append(f'không tải được {r.url[len(base):]}'))
                pg.on('response', lambda r: r.url.startswith(base) and r.status >= 400 and found.append(f'HTTP {r.status} {r.url[len(base):]}'))
                try:
                    resp = pg.goto(base + page_name, wait_until='load', timeout=30000)
                    if not resp or resp.status >= 400:
                        found.append(f'trang không mở được (HTTP {resp.status if resp else "?"})')
                    pg.wait_for_timeout(1200)
                    if not pg.evaluate('document.body && document.body.innerText.trim().length > 0'):
                        found.append('trang trắng, không có nội dung')
                except Exception as e:
                    found.append(f'không mở được: {str(e).splitlines()[0]}')
                errs += [f'{page_name}: {x}' for x in dict.fromkeys(found)]
                pg.close()
            b.close()
    finally:
        srv.shutdown()
    return errs


MD_LINK = re.compile(r'\]\(([^)\s]+)\)')


def test_markdown(md_paths):
    errs = []
    for rel in md_paths:
        f = HUB / rel
        if not f.exists():
            continue
        for link in MD_LINK.findall(f.read_text(encoding='utf-8')):
            if re.match(r'^(https?:|mailto:|#)', link):
                continue
            target = (f.parent / link.split('#')[0]).resolve()
            if not target.exists():
                errs.append(f'{rel}: link gãy "{link}"')
    return errs


# ------------------------------------------ ghép bản tài liệu gộp (docs/0*_He_thong_Kho_BK.md)
REPORT_SOURCES = ('docs/tom-tat/', 'docs/chi-tiet/', 'issues/', 'README.md')


def rebuild_reports(hub_changed):
    """Chương nguồn đổi thì ghép lại 2 bản gộp. Trả về True nếu đã ghép."""
    if not any(f.startswith(REPORT_SOURCES) for f in hub_changed if not f.endswith('_He_thong_Kho_BK.md')):
        return False
    run([sys.executable, str(HUB / 'tools' / 'build_reports.py'), str(HUB)])
    return True


# ------------------------------------------------- bước 4: commit và đẩy
def chua_day(repo):
    """Số commit đã có trên máy nhưng chưa lên GitHub (lần trước mất mạng giữa chừng)."""
    return int(run(['git', 'rev-list', '--count', 'origin/main..HEAD'], cwd=repo).strip() or 0)


def push(repo):
    # mạng đứng quá 30 giây thì git tự báo lỗi, không treo mãi
    q = ['git', '-c', 'http.lowSpeedLimit=1', '-c', 'http.lowSpeedTime=30']
    run(q + ['pull', '-q', '--rebase', 'origin', 'main'], cwd=repo)
    run(q + ['push', '-q', 'origin', 'main'], cwd=repo)
    return run(['git', 'log', '--oneline', '-1'], cwd=repo).strip()


def commit_push(repo, files):
    if not git_changed(repo):
        return None
    run(['git', 'add', '-A'], cwd=repo)
    short = ', '.join(files[:6]) + (f' và {len(files) - 6} file khác' if len(files) > 6 else '')
    msg = f'Tự đồng bộ: {short}\n\nHarness tools/sync.py đã test đạt trước khi đẩy.\n\n{TRAILER}'
    run(['git', 'commit', '-q', '-m', msg], cwd=repo)
    return push(repo)


# ------------------------------------------------------------- điều phối
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--hook', action='store_true')
    ap.add_argument('--check', action='store_true', help='chỉ test, không đẩy')
    ap.add_argument('--no-pages', action='store_true', help=argparse.SUPPRESS)   # cờ cũ, staging/run.py còn truyền; không làm gì
    ap.add_argument('--no-staging', action='store_true', help='không gọi harness test staging sau khi đẩy')
    a = ap.parse_args()

    hook_input = {}
    if a.hook:
        try: hook_input = json.loads(sys.stdin.read() or '{}')
        except Exception: pass

    lock = LOG.parent / 'sync.lock'
    lock.parent.mkdir(exist_ok=True)
    if lock.exists() and time.time() - lock.stat().st_mtime < 900:
        return finish(a, hook_input, 'skip', 'Đang có một lần đồng bộ khác chạy, bỏ qua lượt này.')
    lock.write_text(str(os.getpid()))
    try:
        code = work(a, hook_input)
        if not a.check and not a.no_staging:
            start_staging()
        return code
    except Exception as e:
        return finish(a, hook_input, 'fail', f'Harness gặp lỗi khi chạy:\n{e}')
    finally:
        lock.unlink(missing_ok=True)


def work(a, hook_input):
    t0 = time.time()
    copy_prototype()
    sync_guides()
    hub_changed = git_changed(HUB)
    if rebuild_reports(hub_changed):           # ghép trước khi test để kiểm cả link trong bản gộp
        hub_changed = git_changed(HUB)
    proto_changed = [f[len('prototype/'):] for f in hub_changed if f.startswith('prototype/')]
    doc_changed = [f for f in hub_changed if not f.startswith('prototype/')]
    md_changed = [f for f in hub_changed if f.endswith('.md')]
    if not hub_changed and not a.check and chua_day(HUB):
        return finish(a, hook_input, 'ok', f'Đẩy nốt lần trước còn dở: Kho-BK-HUB {push(HUB)}')
    if not hub_changed:
        return finish(a, hook_input, 'clean', 'Không có thay đổi nào cần đồng bộ.')

    # Chỉ test trang đã đổi. Nếu file dùng chung (xlsx-mini.js) đổi thì test các trang dùng nó.
    pages = [f for f in proto_changed if f.endswith('.html')]
    if any(f.startswith('bk-hub') for f in proto_changed) and 'bk-hub.html' not in pages:
        pages.append('bk-hub.html')
    if 'xlsx-mini.js' in proto_changed:
        pages += [p.name for p in SRC.glob('*.html') if 'xlsx-mini.js' in p.read_text(encoding='utf-8')]
    if pages and 'index.html' not in pages:
        pages.append('index.html')     # mục lục luôn được kiểm lại khi có trang đổi
    pages = sorted(set(p for p in pages if (SRC / p).exists()))

    errs = []
    for p in pages:
        text = (SRC / p).read_text(encoding='utf-8')
        errs += test_links(p, text) + test_menu(p, text)
    if pages:
        errs += test_browser(pages)
    errs += test_markdown(md_changed)

    report = [f'Đã đổi trong prototype: {", ".join(proto_changed) or "không"}',
              f'Đã đổi trong tài liệu: {", ".join(doc_changed) or "không"}',
              f'Đã test {len(pages)} trang: {", ".join(pages) or "không có"}'
              + (f'; {len(md_changed)} file tài liệu' if md_changed else '')]
    if errs:
        report += ['', f'KHÔNG ĐẠT - {len(errs)} lỗi, chưa đẩy gì lên GitHub:'] + [f'  - {e}' for e in errs]
        return finish(a, hook_input, 'fail', '\n'.join(report))
    if a.check:
        report.append('ĐẠT. Chế độ --check nên không đẩy.')
        return finish(a, hook_input, 'ok', '\n'.join(report))

    report.append(f'Đã đẩy: Kho-BK-HUB {commit_push(HUB, proto_changed + doc_changed)}')

    if proto_changed:
        build = SRC / 'artifact-build' / 'build_artifact.py'
        if build.exists():
            run([sys.executable, str(build), str(SRC)], check=False)
            report.append('Đã dựng lại bản Artifact trên máy (bản công khai chưa cập nhật: Claude đăng luôn, không cần hỏi).')
    report.append(f'Xong trong {time.time() - t0:.0f} giây.')
    return finish(a, hook_input, 'ok', '\n'.join(report))


def start_staging():
    """Gọi harness test staging chạy nền (không bắt lượt này phải đợi 5–6 phút).
    run.py --auto tự quyết: chỉ xem mỗi lần; luồng ghi dữ liệu chỉ khi staging có bản mới
    hoặc chính harness / kịch bản kiểm thử vừa đổi."""
    runner = HUB / 'tools' / 'staging' / 'run.py'
    if not runner.exists():
        return
    out = open(LOG.parent / 'staging-last.log', 'w', encoding='utf-8')
    flags = 0x00000008 | 0x00000200 if os.name == 'nt' else 0      # DETACHED_PROCESS | NEW_PROCESS_GROUP
    subprocess.Popen([sys.executable, str(runner), '--auto'], cwd=str(HUB), stdout=out, stderr=out,
                     stdin=subprocess.DEVNULL, creationflags=flags)


def finish(a, hook_input, status, text):
    stamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    try:
        LOG.parent.mkdir(exist_ok=True); LOG.write_text(f'[{stamp}] {status}\n{text}\n', encoding='utf-8')
    except Exception:
        pass
    if not a.hook:
        print(text)
        return 1 if status == 'fail' else 0
    if status in ('clean', 'skip'):
        return 0
    if status == 'fail' and not hook_input.get('stop_hook_active'):
        # exit 2: Claude Code chặn việc kết thúc lượt và đưa lỗi cho Claude sửa
        print('Harness đồng bộ GitHub báo lỗi, hãy sửa rồi kết thúc lượt lại:\n' + text, file=sys.stderr)
        return 2
    head = 'Đồng bộ GitHub: ĐẠT' if status == 'ok' else 'Đồng bộ GitHub: KHÔNG ĐẠT (đã báo một lần, không chặn tiếp)'
    print(json.dumps({'systemMessage': f'{head}\n{text}'}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
