# Harness test staging BK HUB

[← Về harness đồng bộ GitHub](README.md)

Dự án có **hai harness**. Tài liệu này nói về harness thứ hai.

| | Harness 1 · Đồng bộ GitHub | Harness 2 · Test staging (tài liệu này) |
|---|---|---|
| Test cái gì | Prototype HTML của mình (`D:\Downloads\DLH\Kho BK`) và tài liệu `.md` | Hệ thống thật đội dev làm: (link staging nội bộ) |
| Có mã nguồn không | Có (chính file mình làm) | Không. Test như người dùng thật: mở trang, bấm, đọc chữ trên màn hình |
| File chính | `tools/sync.py` | `tools/staging/run.py` |
| Kết quả | Đạt thì đẩy GitHub | Báo cáo Đạt / Không đạt theo mã kịch bản, đẩy lên GitHub |

## 1. Harness này làm gì

Nó là một **người test tự động**. Mỗi lần chạy, nó:

1. Đăng nhập lần lượt 4 tài khoản (Admin, Quản kho A, Lucky, PIC phụ A) bằng phiên đăng nhập đã lưu.
2. Với mỗi tài khoản, chạy các **tool chỉ xem**: kiểm quyền vào trang, kiểm phạm vi kho, kiểm số liệu giữa các trang có khớp nhau không.
3. Dùng tài khoản PIC phụ A chạy các **luồng có ghi dữ liệu**: nhập hàng không thẻ, mang ra studio, **chuyển studio**, mang về, cho mượn trọn vòng, tạo rồi huỷ phiếu vận chuyển. Mọi dữ liệu tên bắt đầu bằng `TEST-AUTO`, và luồng nào cũng tự hoàn tác.
4. Dùng tài khoản Admin **kiểm lịch sử**: lịch sử thẻ của món vừa làm có đủ bước không, nhật ký thao tác có dòng không, sửa một trường thì "Lịch sử chỉnh sửa" có ghi cũ → mới không.
5. Viết báo cáo vào `docs/kiem-thu/ket-qua/`, so với lần trước (lỗi nào mới, lỗi nào đã được sửa), rồi đẩy lên GitHub.
6. **Log lỗi lên Syncore Hub** (từ 15/12/2026): mỗi trường hợp **Không đạt** thành một việc trong project "Quản lí kho BK", trạng thái Todo, giao cho người phụ trách. Tên việc bắt đầu bằng `[Test <mã>] <luồng> ·`; đã có việc cùng mã thì không tạo trùng, việc người đã xoá trên Hub thì không tạo lại. "Cần xem" không log. Harness chỉ tạo việc mới, không sửa, không đóng việc nào. Cần đăng nhập một lần bằng `python tools/staging/login.py hub`; hết phiên thì báo cáo ghi "Chưa log được". Việc mới có kèm ảnh chụp trang lúc Không đạt (từ 28/12/2026). Tên người, số điện thoại, email, link và mã QR được che trước khi chụp. Việc đã có thì không tự thêm ảnh.

## 2. Sơ đồ

```mermaid
flowchart TD
    T[Khi nào chạy?] --> A{Staging có bản mới?<br/>hoặc harness / kịch bản vừa đổi?}
    A -- Không --> Z[Dừng, không tốn gì]
    A -- Có --> L[Mở phiên đăng nhập đã lưu<br/>admin · Quản kho · lucky · PIC phụ]
    L --> R[Mỗi tài khoản: chạy các tool chỉ xem<br/>access · scope · numbers]
    R --> W[PIC phụ A: các luồng có ghi dữ liệu TEST-AUTO<br/>nhập · studio · chuyển studio · mượn · vận chuyển]
    W --> H[Admin: kiểm lịch sử<br/>lịch sử thẻ · nhật ký thao tác · lịch sử chỉnh sửa]
    H --> B[Viết báo cáo<br/>docs/kiem-thu/ket-qua/]
    B --> U[Log lỗi Không đạt lên Syncore Hub<br/>giao cho người phụ trách, không tạo trùng]
    B --> G[Đẩy lên GitHub<br/>bằng tools/sync.py]
```

## 3. Khi nào nó chạy

| Cách | Khi nào | Chạy gì |
|---|---|---|
| **Tự động sau mỗi lượt sửa** | Hook cuối lượt gọi `tools/sync.py`; sync xong thì gọi `run.py --auto` chạy nền | Chỉ chạy khi **staging có bản mới** (tên file `index-XXXX.js` đổi) **hoặc** harness / kịch bản kiểm thử / UAT vừa đổi. Không thì dừng sau 1 giây |
| Chạy tay | `python tools/staging/run.py --force` | Chạy hết, dù không có gì đổi |
| Chỉ xem | `python tools/staging/run.py --force --read-only` | Không ghi gì lên staging |

"Staging có bản mới" được nhận ra bằng **dấu vân tay bản build**: tên file chương trình trong trang đăng nhập, ví dụ `index-DCCK2sfE.js`. Đội dev đưa bản mới lên thì tên này đổi.

Chạy nền nên lượt làm việc với Claude không phải đợi 5–6 phút. Kết quả hiện ở [ket-qua/moi-nhat.md](../kiem-thu/ket-qua/moi-nhat.md) và trong lần đẩy GitHub tiếp theo.

## 4. Các tool

| Tool | File | Chạy cho | Kiểm gì | Mã kịch bản |
|---|---|---|---|---|
| `access` | `checks.py` | 4 tài khoản | Mở các trang không được phép, phải bị chặn | PP-02, PP-03, PP-06, PP-07, PC-05, PC-06, QK-03 |
| `scope` | `checks.py` | Lucky, PIC phụ A | Không thấy hàng Kho Min, Kho Mit; bộ lọc kho chỉ có Kho Lucky | PC-02, PC-04, PP-04, PP-05 |
| `numbers` | `checks.py` | 4 tài khoản | Số trên Tổng quan khớp Tồn kho, Đơn vị; đối soát tồn cộng trừ đúng | AD-80 → 82, QK-08/09/38, PC-56 → 58, PP-24 |
| `import_untagged` | `flows.py` | PIC phụ A | Nhập 1 món không thẻ: đơn vị và tồn kho cùng +1 | PP-10* |
| `studio_out` / `studio_move` / `studio_back` | `flows.py` | PIC phụ A | Mang ra Stu 3 → chuyển Stu 1 → mang về; tồn kho đúng từng bước | PP-16a, ST-02, ST-03, PP-16b |
| `tour` | `studio_tour.py` | PIC phụ A (+ Quản kho A xem chéo) | 2 món đi Stu 3 → Stu 1 → Stu 2 → về kho; đổi hạn, quá hạn; một món trả brand thẳng từ studio rồi huỷ phiếu | ST-01 → ST-13 |
| `loan_create` / `approve` / `handover` / `return` | `flows.py` | PIC phụ A | Yêu cầu → duyệt → bàn giao (đúng món đã quét) → trả | PP-17a, PP-18, PP-17b, PC-36*, PP-17c |
| `shipment_create_cancel` | `flows.py` | PIC phụ A | Tạo phiếu trả brand, không giao được khi chưa có ảnh, huỷ phiếu | PP-20a, BR-ảnh, PP-20b |
| `warnings_flow.run` | `warnings_flow.py` | Admin sửa, Quản kho A + PIC phụ A xem | Cận date, ngày mở bao bì + PAO, lưu kho lâu; trả món về như cũ | CB-00 → CB-13 |
| `exit_flow.run` | `exit_flow.py` | PIC phụ A, Lucky | **Không hoàn tác được**, chỉ chạy khi staging có bản mới hoặc `--exit`: nhập 4 món mới rồi giao thật phiếu trả brand, xuất tặng / tiêu hao, tiêu hủy (bằng PIC phụ), thanh lý | RK-01 → RK-07 |
| `more_flows.run` | `more_flows.py` | 4 tài khoản | Quản kho A từ chối / duyệt; 2 người cùng duyệt; huỷ phiếu đã duyệt; báo thất lạc → tìm thấy; Lucky tự làm studio + cho mượn; Xuất Excel; Admin thêm / sửa / xoá Mục đích sử dụng TEST-AUTO | MF-01 → MF-15, DM-01 → DM-05 |
| `history_checks` | `flows.py` | Admin | Lịch sử thẻ đủ bước; luân chuyển ghi rõ studio cũ; nhật ký thao tác có dòng và có cũ → mới; lịch sử chỉnh sửa | LS-01 → LS-04, ST-06 |

Mã có dấu `*` là biến thể tự động của trường hợp cùng số trong kịch bản. `ST`, `LS` là nhóm mới: luân chuyển studio và lịch sử.

## 5. Gồm những file nào

| File | Để làm gì |
|---|---|
| `tools/staging/run.py` | Khung chạy: dấu vân tay, lặp qua tài khoản và tool, viết báo cáo, đẩy GitHub |
| `tools/staging/anh.py` | Chụp trang lúc Không đạt, che thông tin riêng, gắn ảnh vào việc mới. Gắn tay: `python tools/staging/anh.py 71=loi.png`. Ảnh chỉ ở trên máy và trên Hub, không lên GitHub |
| `tools/staging/checks.py` | Các tool chỉ xem |
| `tools/staging/flows.py` | Các luồng có ghi dữ liệu và kiểm lịch sử |
| `tools/staging/studio_tour.py` | Bộ luân chuyển studio ST-01 → ST-13 |
| `tools/staging/common.py` | Đồ dùng chung: địa chỉ staging, thư mục, cách ghi kết quả, sổ ghi thao tác |
| `tools/staging/login.py` | Lưu phiên đăng nhập: mở trình duyệt để **người dùng tự đăng nhập**, harness không bao giờ gõ mật khẩu |
| `tools/staging/explore.py`, `probe.py` | Công cụ dò trang khi viết tool mới |
| `docs/kiem-thu/ket-qua/YYYY-MM-DD-HHMM.md` | Báo cáo từng lần chạy |
| `docs/kiem-thu/ket-qua/moi-nhat.md` | Bản sao báo cáo mới nhất |
| `D:\Downloads\DLH\Kho BK\.claude\staging-auth\*.json` | Phiên đăng nhập (cookie) của 4 tài khoản. **Chỉ ở trên máy, không lên GitHub** |
| `D:\Downloads\DLH\Kho BK\.claude\staging-state.json` | Bản build và kết quả lần trước, để so sánh |

## 6. An toàn khi ghi dữ liệu lên staging

- **Từ 23/12/2026 đang tạm tắt phần ghi dữ liệu**, vì Kho Lucky đã giao cho người dùng thật. Bộ test chỉ chạy phần xem. Khi có shop test riêng thì bật lại: đổi `tam_tat_ghi` thành `false` trong `.claude/rieng.json` (file chỉ có trên máy).
- Mọi thứ harness tạo ra có tên bắt đầu bằng **`TEST-AUTO`**: sản phẩm "TEST-AUTO Sản phẩm kiểm thử harness", người mượn "TEST-AUTO Người mượn kiểm thử", người nhận "TEST-AUTO Người nhận kiểm thử".
- Mỗi luồng tự hoàn tác: mang ra thì mang về, cho mượn thì nhận trả, phiếu vận chuyển thì huỷ.
- Chỉ nhập thêm 1 món mới khi staging có bản mới (để dữ liệu không phình ra mỗi lần chạy).
- **Không bao giờ tự làm** việc không hoàn tác được: xoá, tiêu huỷ, thanh lý, trả brand thật, đổi cấu hình.
- Cuối mỗi báo cáo có bảng **"Dữ liệu đã ghi lên staging"**: giờ, tài khoản, thao tác, đối tượng, cách hoàn tác.

## 7. Khi có sự cố

| Thấy gì | Làm gì |
|---|---|
| Báo cáo có dòng "Phiên đăng nhập hết hạn hoặc chưa có" | Chạy `python tools/staging/login.py pic_phu` (thay tên tài khoản), tự đăng nhập trong cửa sổ Edge mở ra |
| Dòng "Lỗi chạy" kèm ảnh | Trang staging đổi giao diện (tên nút, nhãn ô). Nhờ Claude sửa tool tương ứng |
| Lỗi 403 khi lấy dấu vân tay | Cloudflare chặn; harness đã gửi kèm tên trình duyệt, nếu vẫn lỗi thì thử lại sau |
| Muốn tắt tự động | Xoá dòng `start_staging()` trong `tools/sync.py`, hoặc chạy sync với `--no-staging` |

## 8. Không làm được gì

- Không quét thẻ RFID bằng máy thật, không thử trên điện thoại thật, không chờ thông báo 8 giờ sáng.
- Không đánh giá giao diện đẹp xấu, dễ dùng hay không: đó là việc của [UAT](../kiem-thu/uat/README.md).
- Chỉ bao được một phần kịch bản (khoảng 45 trường hợp). Phần còn lại vẫn là người test bấm tay.
