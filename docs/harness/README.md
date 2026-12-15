# Harness tự động đồng bộ GitHub

Tài liệu này dành cho người mới, chưa từng nghe tới "harness". Đọc từ trên xuống là đủ hiểu:
harness là gì, nó làm gì cho dự án Kho BK, chạy theo quy trình nào, gồm những file gì và
đọc kết quả ra sao.

| Mục | Nội dung |
|---|---|
| 1 | [Harness là gì](#1-harness-là-gì) |
| 2 | [Vì sao dự án cần harness](#2-vì-sao-dự-án-cần-harness) |
| 3 | [Sơ đồ tổng thể](#3-sơ-đồ-tổng-thể) |
| 4 | [Quy trình từng bước](#4-quy-trình-từng-bước) |
| 5 | [Test những gì, gồm những tool nào](#5-test-những-gì) |
| 6 | [Vì sao không tốn token](#6-vì-sao-không-tốn-token) |
| 7 | [Gồm những file nào](#7-gồm-những-file-nào) |
| 8 | [Kết quả trông như thế nào](#8-kết-quả-trông-như-thế-nào) |
| 9 | [Cách dùng hằng ngày](#9-cách-dùng-hằng-ngày) |
| 10 | [Harness không làm được gì](#10-harness-không-làm-được-gì) |
| 11 | [Khi có sự cố](#11-khi-có-sự-cố) |
| 12 | [Thuật ngữ](#12-thuật-ngữ) |

**Harness thứ hai:** [test tự động trên staging BK HUB](staging.md). Harness này test hệ thống thật của đội dev, không phải prototype, và được gọi chạy nền sau mỗi lần đồng bộ.

---

## 1. Harness là gì

**Harness** (tiếng Anh: "bộ yên cương", "bộ khung") là một **bộ khung tự động chạy trọn một
quy trình** mỗi khi có thay đổi, để con người không phải tự nhớ và tự làm từng bước.

Ví dụ gần với kho BK: trước khi hàng rời kho, thủ kho phải
1. xem món nào sắp xuất,
2. kiểm tra từng món (đúng thẻ, không hỏng),
3. đạt thì cho xuất, không đạt thì giữ lại và ghi lý do.

Harness làm đúng 3 bước đó, nhưng với **file của dự án** thay vì hàng hoá:

| Kho BK | Harness |
|---|---|
| Món hàng sắp xuất | Trang prototype hoặc tài liệu vừa sửa |
| Kiểm tra từng món | Script tự mở trang, tìm lỗi |
| Cho xuất | Đẩy lên GitHub |
| Giữ lại, ghi lý do | Không đẩy, báo lỗi ở trang nào |
| Phiếu xuất kho | Commit trên GitHub (ghi rõ file nào, lúc nào) |

Điểm quan trọng: harness **không phải AI**. Nó là một chương trình Python chạy trên máy, làm
giống hệt nhau mỗi lần, không cần ai nhắc.

## 2. Vì sao dự án cần harness

Trước khi có harness, mỗi lần sửa prototype hoặc tài liệu, phải làm tay 5 việc:

1. Chép file đã sửa sang 2 repo GitHub (`kho-bk-prototype` và `Kho-BK-HUB`).
2. Mở từng trang xem có hỏng không.
3. Ghép lại 2 bản tài liệu gộp nếu tài liệu đổi.
4. Commit và push.
5. Mở GitHub Pages xem bản mới đã lên chưa.

Làm tay thì dễ quên bước (đã từng có lúc GitHub chậm 5 ngày so với bản đang sửa), dễ đẩy nhầm
trang lỗi, và nếu nhờ Claude tự mở từng trang ra xem thì **tốn nhiều token**.

Harness giải quyết cả 3 vấn đề:

| Vấn đề | Harness xử lý thế nào |
|---|---|
| Quên đẩy | Tự chạy cuối mỗi lượt làm việc của Claude |
| Đẩy nhầm trang lỗi | Test trước, lỗi thì không đẩy |
| Tốn token | Script tự test trên máy; chỉ test file đã đổi |

## 3. Sơ đồ tổng thể

```mermaid
flowchart TD
    A[Claude sửa xong một lượt<br/>hoặc bạn gõ /sync] --> B[Hook Stop gọi tools/sync.py]
    B --> C[Bước 1: Tìm file đã đổi<br/>so với lần đẩy gần nhất]
    C --> D{Có gì đổi không?}
    D -- Không --> Z[Kết thúc, không làm gì<br/>khoảng 3 giây]
    D -- Có --> E[Bước 2: Test<br/>chỉ những file đã đổi]
    E --> F{Đạt hết?}
    F -- Không --> G[KHÔNG đẩy<br/>báo trang nào lỗi, lỗi gì]
    G --> H[Claude đọc lỗi, sửa,<br/>rồi harness chạy lại]
    H --> C
    F -- Có --> I[Bước 3: Ghép lại bản gộp<br/>nếu tài liệu đổi]
    I --> J[Bước 4: Commit + push<br/>2 repo GitHub]
    J --> K[Bước 5: Đợi GitHub Pages<br/>có bản mới]
    K --> L[Dựng lại Artifact trên máy<br/>bản công khai: Claude đăng luôn]
    L --> M[Báo kết quả ĐẠT]
```

Ba nơi chứa file và đường đi của chúng:

```mermaid
flowchart LR
    SRC["Thư mục làm việc<br/>D:/Downloads/DLH/Kho BK<br/>(nơi Claude sửa prototype)"]
    PROTO["Repo kho-bk-prototype<br/>(công khai, có GitHub Pages)"]
    HUB["Repo Kho-BK-HUB<br/>(tài liệu + bản sao prototype<br/>+ chính harness)"]
    GH[(GitHub)]
    PAGES["GitHub Pages<br/>anhdao22520204.github.io/kho-bk-prototype"]
    SRC -- "chép file .html, .js đã đổi" --> PROTO
    SRC -- "chép vào thư mục prototype/" --> HUB
    PROTO -- push --> GH
    HUB -- push --> GH
    GH --> PAGES
```

## 4. Quy trình từng bước

### Bước 0. Cái gì kích hoạt harness

Có 2 cách:

- **Tự động:** Claude Code có tính năng **hook**, tức "khi sự kiện X xảy ra thì chạy lệnh Y".
  Dự án dùng hook **Stop**: mỗi khi Claude làm xong một lượt trả lời, Claude Code tự chạy
  `tools/sync.py --hook`. Bạn không cần nhắc gì.
- **Bằng tay:** gõ `/sync` trong khung chat, hoặc chạy lệnh trong mục [9](#9-cách-dùng-hằng-ngày).

```mermaid
sequenceDiagram
    actor Ban as Bạn
    participant C as Claude
    participant CC as Claude Code
    participant H as tools/sync.py
    participant G as GitHub
    Ban->>C: "Sửa nút ở trang Vận chuyển"
    C->>C: Sửa van-chuyen.html
    C->>CC: Xong lượt
    CC->>H: Hook Stop: chạy sync.py --hook
    H->>H: Tìm file đổi, test
    alt Test đạt
        H->>G: Commit + push 2 repo
        H-->>CC: Thông báo "ĐẠT" (hiện cho bạn)
    else Test lỗi
        H-->>CC: Mã thoát 2 + danh sách lỗi
        CC->>C: Không cho kết thúc lượt, đưa lỗi cho Claude
        C->>C: Sửa lỗi
        C->>CC: Xong lượt (lần 2)
        CC->>H: Chạy lại
    end
```

### Bước 1. Tìm file đã đổi

- Script so từng file `.html` và `xlsx-mini.js` trong thư mục làm việc với bản trong 2 repo.
  File nào khác thì chép sang.
- Sau đó hỏi git: "so với commit gần nhất, file nào thật sự khác nội dung?". Khác biệt chỉ do
  kiểu xuống dòng (Windows CRLF và LF) bị bỏ qua, nên không có "thay đổi giả".
- Tài liệu (`.md`) sửa trực tiếp trong repo `Kho-BK-HUB` cũng được git phát hiện như vậy.
- Không có gì đổi thì dừng ngay, mất khoảng 3 giây.

### Bước 2. Test (chi tiết ở [mục 5](#5-test-những-gì))

Chỉ test file đã đổi, cộng thêm `index.html` (mục lục) vì nó trỏ tới mọi trang. Riêng
`xlsx-mini.js` là file dùng chung: nếu nó đổi thì mọi trang dùng nó đều được test lại.

### Bước 3. Ghép lại bản gộp

Hai file `docs/01_Ban_tom_tat_He_thong_Kho_BK.md` và `docs/02_Ban_chi_tiet_He_thong_Kho_BK.md` là các chương trong `docs/tom-tat/`,
`docs/chi-tiet/` và `issues/van-de-mo.md` ghép lại thành một file đọc liền mạch, có mục lục. Khi chương
nào (hoặc `README.md`) đổi, harness chạy `tools/build_reports.py` để ghép lại **trước** khi test, nên
link trong bản gộp cũng được kiểm. Không sửa tay 2 file gộp: lần ghép sau sẽ ghi đè.

### Bước 4. Commit và push

Mỗi repo có thay đổi được commit với lời nhắn `Tự đồng bộ: <danh sách file>` rồi push lên nhánh
`main`. Trước khi push, script lấy bản mới nhất từ GitHub về (`pull --rebase`) để không đè lên
thay đổi của người khác.

### Bước 5. Kiểm tra GitHub Pages và Artifact

- Script tải lại từng trang vừa đẩy từ GitHub Pages, so với bản trên máy, đợi tối đa 3 phút.
  Pages chậm hơn thì chỉ cảnh báo, không tính là lỗi.
- Bản Artifact trên máy được dựng lại. Sau đó Claude đăng luôn lên **bản Artifact công khai**
  và cập nhật Syncore Hub, không hỏi lại (bạn đã đồng ý từ 15/12/2026). Xoá, đóng hoặc huỷ việc trên Hub thì vẫn hỏi.

## 5. Test những gì

| Bài test | Kiểm tra gì | Bắt được lỗi kiểu |
|---|---|---|
| Link giữa các trang | Mọi tên trang `.html` nhắc tới trong trang đều có thật | Đổi tên trang mà quên sửa link; mục lục trỏ tới trang đã xoá |
| File script | Mọi `<script src="...">` có thật | Quên chép `xlsx-mini.js` |
| Menu trái | Trang desktop có đủ 6 mục menu chính (Brand, Sản phẩm, Thẻ RFID, Tồn kho, Xuất studio, Vận chuyển) | Sửa menu ở một trang làm mất mục |
| Mở trang thật | Mở trang trong trình duyệt Edge chạy ngầm (không hiện cửa sổ) qua máy chủ nội bộ | Trang không mở được, trang trắng |
| Lỗi JavaScript | Bắt mọi lỗi JavaScript và lỗi console khi trang chạy | Nút bấm không chạy, dữ liệu không hiện |
| Tải file | Mọi file trang cần (ảnh, script) tải được | File thiếu, đường dẫn sai |
| Link trong tài liệu | Link tương đối trong file `.md` trỏ tới file có thật | Đổi tên file tài liệu mà quên sửa link |

Một trang chỉ **đạt** khi qua hết các bài test áp dụng cho nó.

### Các tool trong harness

Mỗi bài test ở trên do một **tool** làm. Tool là một hàm Python làm đúng một việc kiểm tra:
nhận vào một trang (hoặc một file tài liệu), trả về danh sách lỗi; danh sách rỗng nghĩa là đạt.
Hiện cả 4 tool nằm chung trong `tools/sync.py`.

| Tool (tên hàm) | Làm bài test nào | Chạy cho file nào | Ví dụ lỗi nó báo |
|---|---|---|---|
| `test_links` | Link giữa các trang, File script | Mọi trang `.html` đã đổi + `index.html` | `tong-quan.html: nhắc tới trang không tồn tại "ton-kho-cu.html"` |
| `test_menu` | Menu trái | Trang `.html` đã đổi có menu desktop | `van-chuyen.html: menu trái thiếu mục ton-kho.html` |
| `test_browser` | Mở trang thật, Lỗi JavaScript, Tải file | Mọi trang `.html` đã đổi + `index.html` | `van-chuyen.html: lỗi JavaScript: khongTonTai is not defined` |
| `test_markdown` | Link trong tài liệu | File `.md` đã đổi trong repo Kho-BK-HUB | `docs/harness/README.md: link gãy "../abc.md"` |

Harness lặp qua các tool như sau:

```mermaid
flowchart TD
    A[Danh sách trang đã đổi<br/>+ index.html] --> B{Còn trang nào<br/>chưa kiểm?}
    B -- Còn --> C[Lấy 1 trang]
    C --> T1[test_links] --> T2[test_menu]
    T2 --> B
    B -- Hết --> T3[test_browser<br/>mở lần lượt từng trang<br/>trong 1 trình duyệt chạy ngầm]
    T3 --> D[Danh sách file .md đã đổi] --> T4[test_markdown]
    T4 --> E[Gom lỗi của mọi tool]
    E --> F{Có lỗi?}
    F -- Có --> G[Không đẩy, báo lỗi]
    F -- Không --> H[Đẩy GitHub]
```

**Thêm tool mới:** viết một hàm nhận trang, trả về danh sách lỗi, rồi gọi nó trong vòng lặp
(hàm `work` trong `sync.py`). Phần còn lại (tìm thay đổi, gom lỗi, đẩy GitHub) giữ nguyên. Khi
số tool nhiều lên (ví dụ thêm các tool kiểm thử trang staging BK HUB), dự kiến tách mỗi tool ra
một file riêng trong `tools/checks/`.

## 6. Vì sao không tốn token

**Token** là đơn vị tính chi phí khi Claude đọc và viết. Claude tự mở trang ra xem thì mỗi trang
tốn nhiều token (đọc nội dung trang, chụp màn hình).

Harness tiết kiệm bằng 2 cách:

1. **Script tự test, không cần Claude.** Chạy Python trên máy thì không tốn token. Claude chỉ
   đọc vài dòng kết quả, và chỉ đọc nhiều hơn khi có lỗi.
2. **Chỉ test cái đã đổi.** Ví dụ:

| Bạn sửa | Harness test | Bỏ qua |
|---|---|---|
| `van-chuyen.html` | `van-chuyen.html`, `index.html` | 17 trang còn lại |
| Menu trái ở cả 13 trang desktop | 13 trang đó + `index.html` | 5 trang không đổi |
| `xlsx-mini.js` | Mọi trang có dùng `xlsx-mini.js` + `index.html` | Trang không dùng |
| Một file trong `docs/chi-tiet/` | Ghép lại 2 bản gộp; kiểm link trong file đó và trong bản gộp | Toàn bộ prototype |
| Không sửa gì | Không test gì (khoảng 3 giây) | Tất cả |

Đo thực tế: test 1 trang mất khoảng 5 đến 8 giây; test cả 17 trang khoảng 2 phút.

## 7. Gồm những file nào

```text
Kho-BK-HUB/                          (repo GitHub, có lưu phiên bản)
├── tools/
│   ├── sync.py                      ← CHÍNH LÀ HARNESS: khung chạy + 4 tool kiểm tra
│   ├── build_reports.py             ← ghép các chương thành 2 bản gộp trong docs/ (harness gọi tới)
│   └── claude/
│       ├── settings.json            ← bản lưu cấu hình hook (để cài lại khi cần)
│       └── SKILL-sync.md            ← bản lưu skill /sync
└── docs/harness/README.md           ← tài liệu bạn đang đọc

D:/Downloads/DLH/Kho BK/             (thư mục làm việc, không phải repo)
└── .claude/
    ├── settings.json                ← hook Stop: báo Claude Code chạy sync.py cuối mỗi lượt
    ├── skills/sync/SKILL.md         ← skill /sync: hướng dẫn Claude chạy tay và đọc kết quả
    ├── sync-last.txt                ← kết quả lần chạy gần nhất (tự sinh)
    └── sync.lock                    ← khoá chống chạy 2 lần cùng lúc (tự sinh, tự xoá)
```

| File | Để làm gì | Ai dùng |
|---|---|---|
| `tools/sync.py` | Làm toàn bộ quy trình ở mục 4; chứa 4 tool kiểm tra ở [mục 5](#các-tool-trong-harness) | Hook, skill `/sync`, hoặc bạn chạy tay |
| `.claude/settings.json` | Khai báo hook **Stop**: "Claude làm xong lượt thì chạy `sync.py --hook`" | Claude Code đọc khi mở dự án |
| `.claude/skills/sync/SKILL.md` | Dạy Claude cách chạy tay và cách đọc từng loại lỗi | Claude, khi bạn gõ `/sync` |
| `tools/build_reports.py` | Ghép các chương thành `docs/01_Ban_tom_tat_He_thong_Kho_BK.md` và `docs/02_Ban_chi_tiet_He_thong_Kho_BK.md` | `sync.py` gọi khi tài liệu đổi |
| `.claude/sync-last.txt` | Xem lại lần chạy gần nhất ra sao | Bạn hoặc Claude |
| `tools/claude/*` | Bản lưu trên GitHub của hook và skill, phòng khi máy mất cấu hình | Người cài lại |

**Script (`sync.py`), hook và skill khác nhau thế nào:**

```mermaid
flowchart LR
    HOOK["Hook Stop<br/>(cái chuông: báo lúc nào chạy)"] --> SCRIPT["sync.py<br/>(người làm: làm hết mọi bước)"]
    SKILL["Skill /sync<br/>(sổ tay: dạy Claude chạy tay,<br/>đọc lỗi)"] --> SCRIPT
    SCRIPT --> KQ["Kết quả<br/>ĐẠT / KHÔNG ĐẠT"]
```

## 8. Kết quả trông như thế nào

Có 3 trường hợp. Các ví dụ dưới đây lấy từ lần chạy thử thật.

**a) Không có gì đổi** – harness im lặng, không hiện gì.

**b) Đạt** – bạn thấy một thông báo như:

```text
Đồng bộ GitHub: ĐẠT
Đã đổi trong prototype: van-chuyen.html
Đã test 2 trang: index.html, van-chuyen.html
Đã đẩy: kho-bk-prototype 1a2b3c4 Tự đồng bộ: van-chuyen.html; Kho-BK-HUB 5d6e7f8 ...
Đã dựng lại bản Artifact trên máy (bản công khai chưa cập nhật: Claude đăng luôn, không cần hỏi).
GitHub Pages đã có bản mới.
```

**c) Không đạt** – không có gì lên GitHub. Claude nhận danh sách lỗi và phải sửa trước khi kết
thúc lượt. Lần chạy thử cố ý làm hỏng 2 trang cho kết quả:

```text
KHÔNG ĐẠT - 3 lỗi, chưa đẩy gì lên GitHub:
  - tong-quan.html: nhắc tới trang không tồn tại "ton-kho-cu.html"
  - van-chuyen.html: lỗi JavaScript: khongTonTai is not defined
  - van-chuyen.html: lỗi JavaScript: D is not defined
```

Để không lặp vô hạn, harness chỉ chặn **một lần** mỗi lượt. Nếu Claude sửa chưa xong, lần thứ
hai harness chỉ báo "KHÔNG ĐẠT" cho bạn thấy và vẫn không đẩy gì.

## 9. Cách dùng hằng ngày

Bình thường **bạn không cần làm gì**: cứ nhờ Claude sửa, harness tự chạy cuối lượt.

Khi muốn chạy tay (ví dụ bạn tự sửa file bằng tay), gõ `/sync` trong chat, hoặc chạy trong
PowerShell:

```powershell
python "D:/Downloads/DLH/Kho-BK-HUB/tools/sync.py" --check
```

| Lệnh | Làm gì |
|---|---|
| `sync.py --check` | Chỉ tìm thay đổi và test, **không đẩy** |
| `sync.py` | Test, đạt thì đẩy, đợi GitHub Pages |
| `sync.py --no-pages` | Như trên nhưng không đợi GitHub Pages |
| `sync.py --hook` | Chế độ dành cho hook, bạn không cần dùng |

Muốn **tạm tắt** tự đồng bộ: mở `D:/Downloads/DLH/Kho BK/.claude/settings.json`, xoá khối
`"Stop"` (hoặc nhờ Claude làm). Muốn bật lại: chép lại từ `tools/claude/settings.json`.

## 10. Harness không làm được gì

| Không làm được | Vì sao | Ai làm |
|---|---|---|
| Đánh giá giao diện đẹp hay xấu, lệch bố cục | Script chỉ biết trang chạy được hay không | Bạn nhìn, hoặc nhờ Claude mở trang xem |
| Kiểm tra luồng nghiệp vụ đúng ý | Script không biết nghiệp vụ kho | Bạn, theo kịch bản trong `docs/kiem-thu/` |
| Cập nhật bản Artifact công khai | Máy không tự đăng được, phải qua Claude | Claude, đăng ngay sau khi đẩy GitHub (bạn đã đồng ý từ 15/12/2026) |
| Test trang không đổi | Cố ý bỏ qua để tiết kiệm | Chạy `sync.py --check` sau khi xoá bản trong repo nếu muốn test lại hết |
| Chạy khi máy tắt | Harness chạy trên máy của bạn | – |

Một điểm cần biết: **một trang lỗi chặn cả lượt đẩy**, kể cả các trang khác đều đạt. Như vậy
GitHub không bao giờ có nửa bản tốt nửa bản lỗi.

## 11. Khi có sự cố

| Hiện tượng | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| Báo "Đang có một lần đồng bộ khác chạy" | Lần trước bị dừng giữa chừng để lại khoá | Đợi 15 phút khoá tự hết hạn, hoặc xoá `.claude/sync.lock` |
| Lỗi `push` bị từ chối | Mất mạng, hoặc hết phiên đăng nhập GitHub | Kiểm tra mạng; đăng nhập lại GitHub trên máy |
| Lỗi mở trình duyệt | Thiếu Microsoft Edge hoặc thư viện Playwright | `pip install playwright` |
| Hook không chạy | Claude Code chưa nạp cấu hình mới | Mở một phiên Claude Code mới trong thư mục dự án |
| GitHub Pages "chưa cập nhật sau 3 phút" | GitHub Pages đôi khi chậm | Chỉ là cảnh báo, đợi thêm vài phút |

## 12. Thuật ngữ

| Từ | Nghĩa |
|---|---|
| Harness | Bộ khung tự động chạy trọn một quy trình khi có thay đổi |
| Hook | Quy tắc "khi X xảy ra thì chạy Y" của Claude Code |
| Hook Stop | Hook chạy khi Claude làm xong một lượt trả lời |
| Skill | File hướng dẫn giúp Claude làm một việc theo cách cố định, gọi bằng `/tên` |
| Script | Chương trình nhỏ (ở đây viết bằng Python) |
| Repo | Kho lưu mã nguồn trên GitHub, có lưu lịch sử mọi thay đổi |
| Commit | Một lần lưu thay đổi vào repo, kèm lời nhắn |
| Push | Gửi các commit từ máy lên GitHub |
| GitHub Pages | Dịch vụ của GitHub biến repo thành trang web xem được |
| Headless browser | Trình duyệt chạy ngầm, không hiện cửa sổ, do script điều khiển |
| Token | Đơn vị tính chi phí khi Claude đọc, viết |
| Artifact | Trang web do Claude đăng trên claude.ai để chia sẻ |
