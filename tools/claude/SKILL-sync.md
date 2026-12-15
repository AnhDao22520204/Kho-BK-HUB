---
name: sync
description: Test các trang prototype và tài liệu Kho BK vừa sửa, đạt thì đẩy lên GitHub (2 repo kho-bk-prototype và Kho-BK-HUB). Dùng khi người dùng gõ /sync, nhờ "đẩy lên GitHub", "đồng bộ", hoặc muốn xem lần đồng bộ gần nhất ra sao.
---

# /sync – chạy harness đồng bộ bằng tay

Harness nằm ở `D:/Downloads/DLH/Kho-BK-HUB/tools/sync.py`. Bình thường hook `Stop` trong
`.claude/settings.json` tự chạy nó cuối mỗi lượt; skill này để chạy tay.

## Cách chạy

1. Chỉ test, chưa đẩy: `python "D:/Downloads/DLH/Kho-BK-HUB/tools/sync.py" --check`
2. Test rồi đẩy: `python "D:/Downloads/DLH/Kho-BK-HUB/tools/sync.py"`
   (thêm `--no-pages` nếu không cần đợi GitHub Pages).
3. Xem kết quả lần chạy gần nhất: `D:/Downloads/DLH/Kho BK/.claude/sync-last.txt`.

Chạy lệnh trong nền nếu có thể quá 2 phút (nhiều trang đổi cùng lúc).

## Đọc kết quả

- `Không có thay đổi nào cần đồng bộ.` → không làm gì.
- `ĐẠT` + `Đã đẩy: ...` → báo người dùng commit nào, repo nào; nếu prototype đổi thì đăng luôn
  bản Artifact công khai và cập nhật Syncore Hub, không cần hỏi (người dùng đã đồng ý từ 15/12/2026).
  Xoá, đóng hoặc huỷ việc trên Hub thì vẫn hỏi.
- `KHÔNG ĐẠT` → chưa có gì lên GitHub. Mỗi dòng lỗi có dạng `trang: lỗi`:
  - `nhắc tới trang không tồn tại "x.html"` → sửa link hoặc thêm trang.
  - `lỗi JavaScript: ...` → mở trang trong preview, xem console, sửa code.
  - `menu trái thiếu mục ...` → thêm lại mục menu desktop.
  - `link gãy` trong file .md → sửa đường dẫn tương đối.
  Sửa xong chạy lại; không tự ý bỏ qua test.
- `GitHub Pages chưa cập nhật sau 3 phút` → chỉ là cảnh báo, Pages thường lên sau ít phút.

Không ghi mật khẩu hay thông tin đăng nhập vào file nào được đẩy lên.

## Test staging BK HUB

Sau khi đồng bộ, `sync.py` tự gọi `tools/staging/run.py --auto` chạy nền (log: `Kho BK/.claude/staging-last.log`). Nó chỉ chạy khi staging có bản build mới hoặc harness / kịch bản / UAT vừa đổi. Kết quả: `docs/kiem-thu/ket-qua/moi-nhat.md`. Chạy tay: `python tools/staging/run.py --force` (thêm `--read-only` để không ghi dữ liệu). Phiên đăng nhập hết hạn thì nhờ người dùng chạy `python tools/staging/login.py <tài khoản>` và tự đăng nhập. Chi tiết: `docs/harness/staging.md`.
