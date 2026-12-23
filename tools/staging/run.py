# -*- coding: utf-8 -*-
"""
Harness test staging BK HUB.

  python tools/staging/run.py              chạy nếu staging có bản mới, rồi đẩy báo cáo lên GitHub
  python tools/staging/run.py --force      chạy dù staging chưa đổi
  python tools/staging/run.py --read-only  chỉ chạy các tool chỉ xem, không ghi dữ liệu
  python tools/staging/run.py --no-push    không đẩy GitHub
  python tools/staging/run.py --auto       chế độ hook (do tools/sync.py gọi chạy nền): chỉ chạy khi staging
                                           có bản mới, hoặc harness / kịch bản kiểm thử vừa đổi

Quy trình:
  1. Lấy "dấu vân tay" bản build staging (tên file index-XXXX.js). Không đổi → dừng.
  2. Mỗi tài khoản (phiên đã lưu bằng login.py): lặp qua các tool chỉ xem trong checks.TOOLS.
  3. Chạy các luồng có ghi dữ liệu TEST-AUTO trong flows.py (tự hoàn tác sau mỗi luồng).
  4. Viết báo cáo docs/kiem-thu/ket-qua/, so với lần trước, đẩy GitHub bằng tools/sync.py.
"""
import hashlib, os, re, subprocess, sys, time, traceback, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).parent))
from common import LOCAL, RIENG, che, AUTH, BASE, HUB, RESULT_DIR, Result, WriteLog, load_state, save_state
import checks, flows, studio_tour, warnings_flow, exit_flow, more_flows, notes, hub, cases, catalog, coverage

ACCOUNTS = ['admin', 'quan_kho', 'lucky', 'pic_phu']
SHOT_DIR = LOCAL / 'anh-loi'          # ảnh lỗi chụp màn hình thật (có thể có QR, link ký): chỉ ở trên máy


def fingerprint():
    req = urllib.request.Request(BASE + '/login', headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Edg/130.0'})
    html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
    m = re.search(r'/assets/(index-[\w-]+\.js)', html)
    return m.group(1) if m else 'không rõ'


WATCH = ['tools/staging/*.py', 'docs/kiem-thu/0*.md', 'docs/kiem-thu/uat/*.md']


def watch_hash():
    """Dấu vân tay của harness + kịch bản: đổi thì chạy lại dù staging chưa có bản mới."""
    h = hashlib.sha1()
    for pat in WATCH:
        for f in sorted(HUB.glob(pat)):
            h.update(f.name.encode() + f.read_bytes().replace(b'\r\n', b'\n'))
    return h.hexdigest()[:12]


def logged_in(page):
    page.goto(BASE + '/', wait_until='domcontentloaded')
    page.wait_for_timeout(2500)
    return '/login' not in page.url


EXIT = False   # --exit: chạy bộ rời kho vĩnh viễn (RK) dù không có bản build mới


def safe(results, fn, *args, tc='?', account='?', page=None):
    """Chạy một tool/luồng; lỗi kỹ thuật thành một dòng 'Cần xem' kèm ảnh, không làm dừng cả lượt."""
    try:
        r = fn(*args)
        if isinstance(r, tuple):
            r = r[0]
        results.extend(r if isinstance(r, list) else [r])
        return r
    except Exception as e:
        shot = None
        if page is not None:
            SHOT_DIR.mkdir(parents=True, exist_ok=True)
            shot = f'loi-{fn.__name__}-{account}.png'
            try:
                page.screenshot(path=str(SHOT_DIR / shot))
            except Exception:
                shot = None
        results.append(Result(tc, account, 'Lỗi chạy', f'{fn.__name__} không chạy hết',
                              None, str(e).splitlines()[0][:200], shot))
        return None


def write_flows(page, log, results, fresh):
    """Các luồng ghi dữ liệu, chạy bằng tài khoản PIC phụ. Mỗi luồng tự hoàn tác.
    Chỉ nhập thêm 1 món mới khi staging có bản mới (fresh) hoặc chưa có món TEST-AUTO nào,
    để dữ liệu test không phình ra mỗi lần chạy."""
    a = 'pic_phu'
    if fresh or not flows.unit_code(page):
        safe(results, flows.import_untagged, page, log, tc='PP-10*', account=a, page=page)
    code = flows.unit_code(page)               # mọi luồng sau dùng cùng một đơn vị TEST-AUTO
    out = None
    try:
        out_res, before = flows.studio_out(page, log, code=code)
        results.append(out_res)
        out = before
    except Exception as e:
        results.append(Result('PP-16a', a, 'Lỗi chạy', 'studio_out không chạy hết', None, str(e).splitlines()[0][:200]))
    if out is not None:
        safe(results, flows.studio_back, page, log, out, a, code, tc='PP-16b', account=a, page=page)
    # ST-01 → ST-12: 2 món đi qua cả 3 studio, trả brand thẳng từ studio; Quản kho xem chéo
    codes = flows.unit_codes(page)
    if len(codes) >= 2 and (AUTH / 'quan_kho.json').exists() and (AUTH / 'admin.json').exists():
        pctx = page.context.browser.new_context(storage_state=str(AUTH / 'quan_kho.json'), viewport={'width': 1440, 'height': 1100})
        actx = page.context.browser.new_context(storage_state=str(AUTH / 'admin.json'), viewport={'width': 1440, 'height': 1100})
        safe(results, studio_tour.tour, page, pctx.new_page(), actx.new_page(), log, codes[1], codes[0], tc='ST', account=a, page=page)
        pctx.close(); actx.close()
    safe(results, flows.loan_create, page, log, a, code, tc='PP-17a', account=a, page=page)
    safe(results, flows.loan_approve, page, log, tc='PP-18', account=a, page=page)
    safe(results, flows.loan_handover, page, log, a, code, tc='PP-17b', account=a, page=page)
    safe(results, flows.loan_return, page, log, tc='PP-17c', account=a, page=page)
    safe(results, flows.shipment_create_cancel, page, log, a, code, tc='PP-20', account=a, page=page)
    return code


def report(build, results, log, prev, started, read_only, extra=()):
    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime('%Y-%m-%d-%H%M')
    cnt = {m: sum(1 for r in results if r.mark == m) for m in ('Đạt', 'Không đạt', 'Cần xem')}
    cur = {f'{r.tc}|{r.account}': r.mark for r in results}
    new_fail = [k for k, v in cur.items() if v == 'Không đạt' and prev.get(k) != 'Không đạt']
    fixed = [k for k, v in cur.items() if v == 'Đạt' and prev.get(k) == 'Không đạt']
    L = [f'# Kết quả test staging BK HUB · {time.strftime("%d/%m/%Y %H:%M")}', '',
         f'- Bản build staging: `{build}`',
         f'- Chế độ: {"chỉ xem" if read_only else "chỉ xem + có ghi dữ liệu TEST-AUTO"}',
         f'- Thời gian chạy: {int(time.time() - started)} giây',
         f'- Tổng: **{len(results)}** trường hợp · Đạt **{cnt["Đạt"]}** · Không đạt **{cnt["Không đạt"]}** · Cần xem **{cnt["Cần xem"]}**',
         '', 'Báo cáo do `tools/staging/run.py` tự viết. Mã trường hợp (AD, QK, PC, PP, ST) khớp các file kịch bản trong '
         '[docs/kiem-thu](../README.md); mã có dấu `*` là biến thể tự động của trường hợp cùng số.', '']
    if prev:
        L += ['## So với lần chạy trước', '',
              '- Lỗi mới: ' + (', '.join(k.replace('|', ' / ') for k in new_fail) or 'không có'),
              '- Đã được sửa: ' + (', '.join(k.replace('|', ' / ') for k in fixed) or 'không có'), '']
    names = {'admin': 'Admin', 'quan_kho': 'Quản kho', 'lucky': 'PIC chính', 'pic_phu': 'PIC phụ'}
    for acc in ACCOUNTS:
        rows = [r for r in results if r.account == acc]
        if not rows:
            continue
        L += [f'## {names[acc]}', '', '| Mã | Loại | Nội dung | Kết quả | Ghi chú |', '|---|---|---|---|---|']
        for r in rows:
            mark = {'Đạt': '✅ Đạt', 'Không đạt': '❌ Không đạt', 'Cần xem': '⚠️ Cần xem'}[r.mark]
            note = notes.detail(r.tc, r.mark, r.note.replace('|', '/') + (f' (ảnh lỗi lưu trên máy: {r.shot})' if r.shot else ''))
            L.append(f'| {r.tc} | {r.kind} | {r.title} | {mark} | {note} |')
        L.append('')
    L += ['## Dữ liệu đã ghi lên staging trong lần chạy này', '']
    if log.rows:
        L += ['| Giờ | Tài khoản | Thao tác | Đối tượng | Hoàn tác |', '|---|---|---|---|---|']
        L += [f'| {t} | {a} | {act} | {tg} | {u} |' for t, a, act, tg, u in log.rows]
    else:
        L.append('Không ghi gì.')
    L += ['', 'Mọi dữ liệu do harness tạo có tên bắt đầu bằng `TEST-AUTO`. Chỉ bộ RK (chạy khi staging có bản mới) cho rời kho hẳn, và chỉ trên món TEST-AUTO nhập riêng cho bộ đó.', '']
    L += extra
    L += coverage.section({r.tc for r in results if r.kind != 'Lỗi chạy'})
    text = che('\n'.join(L))
    (RESULT_DIR / f'{stamp}.md').write_text(text, encoding='utf-8')
    try:                                                   # bảng UAT đọc cả báo cáo vừa ghi ở trên, nên chèn sau
        import uat_bang
        text = che(uat_bang.put(text))
        (RESULT_DIR / f'{stamp}.md').write_text(text, encoding='utf-8')
    except Exception as e:
        print('Chưa ghép được bảng UAT:', str(e)[:200])
    (RESULT_DIR / 'moi-nhat.md').write_text(text, encoding='utf-8')
    return cur, cnt, stamp


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    force, read_only, no_push = '--force' in sys.argv, '--read-only' in sys.argv, '--no-push' in sys.argv
    auto = '--auto' in sys.argv
    if RIENG.get('tam_tat_ghi') and not read_only:          # công tắc trong .claude/rieng.json, xem docs/harness/staging.md
        print('Đang tạm tắt phần ghi dữ liệu TEST-AUTO: chỉ chạy các tool chỉ xem.')
        read_only = True
    global EXIT
    EXIT = '--exit' in sys.argv
    started = time.time()
    state = load_state()
    build, wh = fingerprint(), watch_hash()
    fresh = build != state.get('build')
    if not force and not fresh and (not auto or wh == state.get('watch')):
        print(f'Staging chưa có bản mới ({build}), harness và kịch bản không đổi. Không chạy.')
        return 0
    lock = AUTH.parent / 'staging.lock'
    if lock.exists() and time.time() - lock.stat().st_mtime < 3600:
        print('Đang có một lượt test staging khác chạy. Bỏ qua.')
        return 0
    lock.write_text(str(os.getpid()))
    try:
        return go(build, wh, fresh, state, started, read_only, no_push)
    finally:
        lock.unlink(missing_ok=True)


def go(build, wh, fresh, state, started, read_only, no_push):
    print(f'Bản build staging: {build}' + (' (mới)' if fresh else ''))
    results, log, expired, code, write_start = [], WriteLog(), [], None, None
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        for acc in ACCOUNTS:
            f = AUTH / f'{acc}.json'
            if not f.exists():
                expired.append(acc)
                continue
            ctx = b.new_context(storage_state=str(f), viewport={'width': 1440, 'height': 1100})
            page = ctx.new_page()
            if not logged_in(page):
                expired.append(acc)
                ctx.close()
                continue
            for tool in checks.TOOLS + [cases.run]:
                print(f'  {acc}: {tool.__name__}')
                safe(results, tool, page, acc, tc=tool.__name__, account=acc, page=page)
            if acc == 'admin' and not read_only:
                for fn in (flows.ensure_borrower, flows.ensure_product):
                    try:
                        if fn(page, log) == 'đã tạo':
                            print(f'  admin: {fn.__name__} đã tạo')
                    except Exception as e:
                        results.append(Result('Chuẩn bị', acc, 'Lỗi chạy', fn.__name__, None, str(e).splitlines()[0][:200]))
            if acc == 'admin' and not read_only:
                print('  admin: danh mục TEST-AUTO')
                safe(results, catalog.run, page, log, tc='DM2', account='admin', page=page)
            if acc == 'pic_phu' and not read_only:
                print('  pic_phu: các luồng ghi dữ liệu')
                write_start = time.localtime()
                code = write_flows(page, log, results, fresh)
            ctx.storage_state(path=str(f))          # gia hạn phiên
            ctx.close()
        if not read_only and code and 'admin' not in expired:
            print('  admin: kiểm tra lịch sử và nhật ký')
            ctx = b.new_context(storage_state=str(AUTH / 'admin.json'), viewport={'width': 1440, 'height': 1100})
            page = ctx.new_page()
            safe(results, flows.history_checks, page, log, code, write_start, tc='LS', account='admin', page=page)
            if not any(x in expired for x in ('quan_kho', 'pic_phu')):
                print('  admin + quan_kho + pic_phu: cảnh báo cận date, ngày mở, PAO, lưu kho lâu')
                cp = b.new_context(storage_state=str(AUTH / 'quan_kho.json'), viewport={'width': 1440, 'height': 1100})
                ck = b.new_context(storage_state=str(AUTH / 'pic_phu.json'), viewport={'width': 1440, 'height': 1100})
                safe(results, warnings_flow.run, page, cp.new_page(), ck.new_page(), log, code, tc='CB', account='admin', page=page)
                cp.close(); ck.close()
            if (fresh or EXIT) and not any(x in expired for x in ('lucky', 'pic_phu')):
                print('  pic_phu + lucky: rời kho vĩnh viễn (giao thật trả brand, xuất, tiêu hủy, thanh lý) trên 4 món TEST-AUTO mới')
                ck = b.new_context(storage_state=str(AUTH / 'pic_phu.json'), viewport={'width': 1440, 'height': 1100})
                cl = b.new_context(storage_state=str(AUTH / 'lucky.json'), viewport={'width': 1440, 'height': 1100})
                kp = ck.new_page()
                safe(results, exit_flow.run, kp, cl.new_page(), page, log, tc='RK', account='pic_phu', page=kp)
                ck.close(); cl.close()
            if not any(x in expired for x in ('quan_kho', 'lucky', 'pic_phu')):
                print('  4 tài khoản: từ chối / duyệt chồng / huỷ phiếu mượn, thất lạc, Lucky tự làm, Excel, danh mục')
                cs = {k: b.new_context(storage_state=str(AUTH / f'{k}.json'), viewport={'width': 1440, 'height': 1100},
                                       accept_downloads=True) for k in ('quan_kho', 'lucky', 'pic_phu')}
                ps = {k: c.new_page() for k, c in cs.items()}
                safe(results, more_flows.run, page, ps['quan_kho'], ps['lucky'], ps['pic_phu'], log, tc='MF', account='pic_phu', page=ps['pic_phu'])
                for c in cs.values():
                    c.close()
            ctx.close()
        b.close()
    for acc in expired:
        results.append(Result('Đăng nhập', acc, 'Lỗi chạy', 'Phiên đăng nhập hết hạn hoặc chưa có', None,
                              f'Chạy: python tools/staging/login.py {acc}'))
    fails = [dict(tc=r.tc, account=r.account, title=r.title, note=r.note) for r in results if r.ok is False]
    try:                                                   # log lỗi lên Hub; hỏng thì vẫn viết báo cáo
        extra = hub.section(hub.log(fails, build))
    except Exception as e:
        extra = hub.section(error=str(e).splitlines()[0][:200])
    cur, cnt, stamp = report(build, results, log, state.get('results', {}), started, read_only, extra)
    save_state({'build': build, 'watch': wh, 'results': cur, 'last_run': stamp})
    print(f'Đạt {cnt["Đạt"]} · Không đạt {cnt["Không đạt"]} · Cần xem {cnt["Cần xem"]}. '
          f'Báo cáo: docs/kiem-thu/ket-qua/{stamp}.md. Ghi {len(log.rows)} thao tác lên staging.')
    if not no_push:
        subprocess.run([sys.executable, str(HUB / 'tools' / 'sync.py'), '--no-pages', '--no-staging'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
