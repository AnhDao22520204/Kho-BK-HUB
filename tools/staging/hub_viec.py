# -*- coding: utf-8 -*-
"""
Tạo việc "thay đổi thiết kế đã chốt" trên Syncore Hub, giao cho người phụ trách. Lỗi test thì dùng hub.py.

  python tools/staging/hub_viec.py --list              liệt kê việc đang có (chỉ đọc)
  python tools/staging/hub_viec.py <việc.json>         tạo việc: {"ten": "...", "mo_ta": "<p>html</p>", "uu_tien": "medium"}

Trùng tên thì không tạo thêm. Không sửa, đóng hay xoá việc nào.
"""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).parent))
from common import AUTH
from hub import API, ASSIGNEE, MA, HUB, STATE, WS, HubError, PROJECT, _call, _issues


def main(arg):
    auth = AUTH / 'hub.json'
    if not auth.exists():
        raise HubError('chưa đăng nhập Hub, chạy: python tools/staging/login.py hub')
    with sync_playwright() as p:
        b = p.chromium.launch(channel='msedge')
        try:
            ctx = b.new_context(storage_state=str(auth)); page = ctx.new_page()
            page.goto(HUB + '/', wait_until='domcontentloaded')
            states = _call(page, 'GET', API + 'states/')
            names = {s['id']: s['name'] for s in states}
            co = _issues(page)
            if arg == '--list':
                for i in sorted(co, key=lambda i: i['sequence_id']):
                    print(i['sequence_id'], names.get(i.get('state_id'), '?'), i['name'], sep=' · ')
                return
            v = json.loads(Path(arg).read_text(encoding='utf-8'))
            cu = next((i for i in co if i['name'] == v['ten']), None)
            if not cu:
                who = [m['member']['id'] for m in _call(page, 'GET', f'/api/workspaces/{WS}/members/') if m['member']['display_name'] == ASSIGNEE]
                if len(who) != 1:
                    raise HubError(f'không tìm thấy đúng 1 người tên {ASSIGNEE}')
                cu = _call(page, 'POST', API + 'issues/', {
                    'name': v['ten'][:250], 'description_html': v['mo_ta'], 'priority': v.get('uu_tien', 'medium'),
                    'state_id': next(s['id'] for s in states if s['name'] == STATE), 'assignee_ids': who, 'project_id': PROJECT})
                print('mới', end=' · ')
            else:
                print('đã có', end=' · ')
            print(f'{HUB}/{WS}/browse/{MA}-{cu["sequence_id"]}/')
            ctx.storage_state(path=str(auth))
        finally:
            b.close()


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    try:
        main(sys.argv[1])
    except HubError as e:
        sys.exit(f'Chưa làm được: {e}')
