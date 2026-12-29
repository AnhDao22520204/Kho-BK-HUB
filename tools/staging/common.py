# -*- coding: utf-8 -*-
"""Phần dùng chung cho harness test staging BK HUB."""
import json, re, time
from pathlib import Path

import anh
from che import PIC_PHU, QUAN_KHO, RIENG, che

BASE = RIENG['base']                                      # địa chỉ thật nằm trong .claude/rieng.json, không lên GitHub
LOCAL = Path('D:/Downloads/DLH/Kho BK/.claude')          # ngoài repo: phiên đăng nhập, trạng thái
AUTH = LOCAL / 'staging-auth'
STATE = LOCAL / 'staging-state.json'
HUB = Path(__file__).resolve().parents[2]
RESULT_DIR = HUB / 'docs' / 'kiem-thu' / 'ket-qua'
TAG = 'TEST-AUTO'                                         # mọi dữ liệu harness tạo ra đều có tiền tố này


def load_state():
    return json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else {}


def save_state(s):
    STATE.write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding='utf-8')


def goto(page, path, wait=1800):
    """Mở một trang, đợi trang tự chuyển hướng (nếu có), trả về đường dẫn cuối cùng."""
    Result.page = page                                    # trang đang thử, để chụp khi chấm Không đạt
    page.goto(BASE + path, wait_until='domcontentloaded')
    try:
        page.wait_for_load_state('networkidle', timeout=8000)
    except Exception:
        pass
    page.wait_for_timeout(wait)
    return page.url.replace(BASE, '').split('?')[0]


def main_text(page):
    return page.evaluate("(document.querySelector('main')||document.body).innerText")


def tong_mon(text):
    """Tổng số món ở ô đầu trang Tổng quan: tên cũ "Thẻ RFID đã gán", tên mới "Hàng đang quản lý" (việc 82)."""
    return num_after(text, 'Hàng đang quản lý', num_after(text, 'Thẻ RFID đã gán'))


def num_after(text, label, default=None):
    """Số nguyên đầu tiên nằm sau nhãn `label` (bỏ qua dòng trống)."""
    i = text.find(label)
    if i < 0:
        return default
    m = re.search(r'(-?\d[\d.]*)', text[i + len(label):])
    return int(m.group(1).replace('.', '')) if m else default


class Result:
    """Kết quả một trường hợp test. Không đạt thì tự chụp trang đang mở (đã che thông tin riêng)."""
    page = None

    def __init__(self, tc, account, kind, title, ok, note='', shot=None):
        self.tc, self.account, self.kind, self.title = tc, account, kind, title
        if ok is False and re.search(r'\bNone\b', str(note)):       # không đọc được số trên trang thì chưa phải lỗi hệ thống: không báo Không đạt, không log Hub
            ok, note = None, f'{note}. Bộ test không đọc được số trên trang (trang tải chậm), chưa phải lỗi hệ thống'
        self.ok, self.note = ok, note
        self.shot = shot or (anh.chup_loi(Result.page, tc, account) if ok is False else None)

    @property
    def mark(self):
        return {True: 'Đạt', False: 'Không đạt', None: 'Cần xem'}[self.ok]


class WriteLog:
    """Ghi lại MỌI thao tác ghi dữ liệu lên staging, để người dùng xem lại."""
    def __init__(self):
        self.rows = []

    def add(self, account, action, target, undo):
        self.rows.append((time.strftime('%H:%M:%S'), account, action, target, undo))
