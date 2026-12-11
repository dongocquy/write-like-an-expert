# Viết như chuyên gia · Vietnamese Executive Writing Skill

Skill cho Claude Code, Cursor, Gemini CLI, OpenCode, Codex, Antigravity CLI: viết tiếng Việt cho người phải ra quyết định — báo cáo C-level, đề xuất dự án, phân tích thị trường, bài thought-leadership, kịch bản podcast, email đối tác.

Khác với skill humanizer thuần tuý: skill này **dựng khung lập luận trước, rồi mới làm sạch câu**. Một bài đọc lên tự nhiên mà không dẫn tới quyết định nào thì vẫn là bài hỏng.

Kế thừa và mở rộng từ [`anhnx000/viet-nhu-nguoi`](https://github.com/anhnx000/viet-nhu-nguoi) (MIT). Bản gốc xử lý tầng câu; bản này thêm tầng khung, tầng thẩm quyền và tầng khóa dữ kiện.

---

## Vấn đề

Văn bản AI trong môi trường điều hành hỏng theo hai kiểu, và sửa một kiểu không cứu được kiểu kia:

| Kiểu hỏng | Triệu chứng | Sửa bằng gì |
| --- | --- | --- |
| Hỏng câu | "Trong bối cảnh hiện nay…", "Điều đáng chú ý là…", bullet `**Nhãn**: …` | Tầng vi mô: danh mục dấu hiệu + `scan_ai_voice.py` |
| Hỏng khung | Câu nào cũng sạch nhưng đọc xong không biết phải quyết gì | Tầng vĩ mô: 7 khung + `check_framework.py` |
| Hỏng dữ kiện | Câu chữ hay lên nhưng số bị làm tròn, mất chữ "chưa" | Tầng khóa: `verify_facts.py` |

Ba tầng, ba script. Không tầng nào thay được tầng nào.

---

## Cài đặt

### Cách 1 · Dán câu lệnh cho agent

Mở Claude Code, Codex, Cursor, Gemini CLI hoặc Antigravity, dán:

```
Cài giúp tôi skill viet-nhu-chuyen-gia từ <đường-dẫn-hoặc-URL-repo-này>
```

### Cách 2 · Chép thủ công

```bash
git clone <URL-repo> ~/viet-nhu-chuyen-gia
cp -r ~/viet-nhu-chuyen-gia ~/.claude/skills/viet-nhu-chuyen-gia   # Claude Code
# Cursor / Codex / Antigravity: ~/.codex/skills/ hoặc thư mục skills của agent
# Gemini CLI: ~/.gemini/skills/
```

Kiểm tra: phải có `SKILL.md` trong thư mục đích. Mở cuộc trò chuyện mới rồi thử.

### Cách 3 · Chỉ dùng script

Ba script chạy độc lập, không cần agent. Chỉ cần Python 3, không cài thêm gì:

```bash
python3 scripts/scan_ai_voice.py baocao.md
python3 scripts/verify_facts.py ghi-chu.md ban-viet.md
python3 scripts/check_framework.py baocao.md --framework SCQA
```

---

## Dùng thế nào

Cứ nói như nhờ một đồng nghiệp viết tốt. Skill tự chọn khung.

| Gõ thế này | Skill làm gì |
| --- | --- |
| "Viết báo cáo quý gửi ban điều hành về sự cố 12/03" | Chọn SCQA, hỏi ai quyết gì, viết theo đúng luồng, chạy 2 script kiểm |
| "Đề xuất với sếp hoãn nâng cấp cổng thanh toán" | Chọn PREP, kết luận ở câu 1, cần số thì hỏi hoặc để placeholder |
| "Viết email cho khách ngân hàng về giải pháp đối soát" | Chọn PAS, giọng *chúng tôi – Quý công ty* |
| "Bài LinkedIn về chuyện đề xuất 40 trang không ai đọc" | Chọn Story–Lesson–Application, hỏi chuyện thật trước khi viết |
| "Cập nhật tuần này cho sếp, ngắn thôi" | Chọn What–So What–Now What, Now What có người và hạn |
| "Kịch bản podcast 8 phút về dự án thất bại" | Chọn SLA, câu ngắn đọc được thành tiếng |
| "Soi giúp đoạn này chỗ nào giọng AI" | Chỉ ra từng chỗ kèm số dòng, không tự sửa |

Gõ `/viet-nhu-chuyen-gia` để bật cho cả cuộc trò chuyện.

---

## Bảng chọn khung

Hỏi ba câu theo thứ tự: người đọc phải **làm gì** → trong tay mình có **gì mạnh nhất** → văn bản **đứng tên ai**.

| Ý định | Khung | Câu 1 | Trọng tâm | Câu cuối |
| --- | --- | --- | --- | --- |
| Bảo vệ quan điểm, chọn phương án | **PREP** | Kết luận | Bằng chứng số | Việc cần làm + mốc |
| Bán thay đổi, cảnh báo rủi ro | **PAS** | Vấn đề | Chi phí không hành động | Giải pháp có phạm vi |
| Báo cáo chiến lược, đề xuất C-level | **SCQA** | Bối cảnh | Nút thắt | Một hướng chiến lược |
| Cập nhật tiến độ, phân tích xu hướng | **What–So What–Now What** | Dữ kiện | Tác động kinh doanh | Việc làm ngay |
| Case study, post-mortem | **STAR** | Bối cảnh | Cách làm | Kết quả trước/sau |
| Chuyển tư duy, đào tạo | **BAB** | Hiện trạng | Trạng thái đích | Phương pháp |
| Blog, podcast, thought-leadership | **Story–Lesson–Application** | Chuyện thật | Nguyên tắc | Cách áp dụng |

Ba tình huống dễ chọn sai:

- **Báo cáo quý** không mặc định là SCQA. Tin xấu cần sếp quyết ngay thì PAS mạnh hơn.
- **Bài blog** không mặc định là kể chuyện. Dạy một quy trình thì BAB gọn hơn.
- **Post-mortem** không mặc định là STAR. Cần chứng minh "chúng tôi đã đúng khi đổi hướng" thì PREP mạnh hơn.

Chi tiết từng khung, mẫu câu, lỗi thường gặp: [`references/01-thinking-frameworks.md`](references/01-thinking-frameworks.md).

---

## Cấu trúc repo

```
viet-nhu-chuyen-gia/
├── SKILL.md                          # Orchestrator: quy trình 5 bước + router khung
├── README.md                         # File này
├── LICENSE                           # MIT, giữ nguyên bản quyền anhnx000
├── references/
│   ├── 01-thinking-frameworks.md     # 7 khung + mẫu tiếng Việt + lỗi từng khung
│   ├── 02-anti-ai-patterns.md        # Danh mục sâu: sáo mở/kết, dẫn dắt, tic đối lập
│   ├── 03-register-and-pronouns.md   # Ma trận xưng hô theo vai vế và kênh
│   └── 04-fact-preservation.md       # Khóa số, mốc, tên riêng, phủ định
├── templates/
│   ├── voice-profile.template.md     # Hồ sơ giọng viết của bạn
│   └── pronoun-matrix.template.md    # Khối chèn vào CLAUDE.md / AGENTS.md
├── scripts/
│   ├── scan_ai_voice.py              # Điểm mùi AI 0-100 (đạt < 15)
│   ├── verify_facts.py               # PASS / MISMATCH dữ kiện
│   ├── check_framework.py            # Điểm cấu trúc theo khung (đạt ≥ 75)
│   └── selftest.py                   # Hồi quy: 7 ca dương + 7 ca âm
└── benchmarks/
    ├── cases.json                    # 39 đề thật, 9 nhóm, đủ 7 khung
    └── examples/
        ├── before-ai-slop.md         # Bản nháp đầy sáo
        └── after-expert-prep.md      # Bản qua skill, khung PREP
```

---

## Ba script kiểm

Cả ba chỉ dùng thư viện chuẩn Python 3, không gọi mạng, không ghi file.

### `scan_ai_voice.py` — điểm mùi AI

```bash
$ python3 scripts/scan_ai_voice.py benchmarks/examples/before-ai-slop.md
File: benchmarks/examples/before-ai-slop.md
Từ: 446 · Câu: 26

Điểm AI: 88.2/100  [##########################....]  CHƯA ĐẠT  (ngưỡng < 15)

Phân bố điểm theo nhóm:
  cliche        68.2
  hype          20.0
```

```bash
$ python3 scripts/scan_ai_voice.py benchmarks/examples/after-expert-prep.md
Điểm AI: 0.0/100  [..............................]  ĐẠT  (ngưỡng < 15)
Không phát hiện dấu hiệu nào trong 6 nhóm.
```

Sáu nhóm dấu hiệu: sáo mở/kết, hype, tic đối lập, lặp cấu trúc, dấu câu, dữ kiện mơ hồ. Mỗi phát hiện kèm số dòng và cụm vi phạm.

```bash
python3 scripts/scan_ai_voice.py file.md --json        # máy đọc
python3 scripts/scan_ai_voice.py file.md --quiet       # chỉ điểm + phát hiện
python3 scripts/scan_ai_voice.py file.md --fail-under 10   # ngưỡng chặt hơn
```

### `verify_facts.py` — khóa dữ kiện

```bash
$ python3 scripts/verify_facts.py benchmarks/examples/before-ai-slop.md \
                                   benchmarks/examples/after-expert-prep.md
Nguồn     : benchmarks/examples/before-ai-slop.md
Bản viết  : benchmarks/examples/after-expert-prep.md

Trích xuất  ngày 4/4 · số 8/8 · tên riêng 1/1 · phủ định 4/5

KẾT QUẢ: PASS — không mất dữ kiện, không thêm số.
```

So bốn nhóm: số liệu, ngày tháng, tên riêng, phủ định/giới hạn. Hai loại lỗi:

- `MISSING` — có trong nguồn, mất ở bản viết.
- `INVENTED` — có ở bản viết, không có trong nguồn (số tự chế).

Thứ tự sửa: `INVENTED` trước, rồi `LOST_NEGATION`, cuối cùng `MISSING`.

### `check_framework.py` — cấu trúc

```bash
$ python3 scripts/check_framework.py benchmarks/examples/after-expert-prep.md --framework PREP
File     : benchmarks/examples/after-expert-prep.md
Khung    : PREP — Point · Reason · Example · Point
Đoạn/câu : 5 đoạn, 10 câu

Điểm khung: 100.0/100  [ĐẠT]  (ngưỡng >= 75)

  [x] 20đ  Câu 1 là kết luận khẳng định
         "Dừng gói nâng cấp hạ tầng và dồn 3 kỹ sư xử lý lỗi timeout, ước tính 6..." (19 từ)
  [x] 15đ  Câu 1 có động từ hành động/chọn lựa
         tìm thấy động từ kết luận
  [x] 15đ  Phần giữa có bằng chứng số
         12 số liệu
  [x] 10đ  Bằng chứng đủ dày (>= 2 số liệu)
         12 số liệu
  [x] 10đ  Có phần lý do tách khỏi bằng chứng
         có từ nối lý do
  [x] 15đ  Chốt có việc cần làm
         có động từ hành động
  [x] 10đ  Chốt có mốc hoặc người chịu trách nhiệm
         có mốc thời gian
  [x]  5đ  Không in nhãn cấu trúc
         sạch
  [x] 10đ  Không mở bài bằng sáo ngữ
         câu 1 vào thẳng vấn đề
```

Bỏ `--framework` thì script chấm cả 7 khung và in 3 khung khớp nhất.

```bash
python3 scripts/check_framework.py file.md                        # tự nhận diện
python3 scripts/check_framework.py file.md --framework SCQA --json
python3 scripts/check_framework.py --list                         # liệt kê 7 khung
```

Script nhận cả `WSW` lẫn cách viết `WSNW` / `WHAT-SO-WHAT-NOW-WHAT`.

Mọi khung đều qua **cổng chung**: mở bài bằng sáo ngữ ("Trong bối cảnh hiện nay…") là FAIL,
kể cả khi đủ bước — vì bản đã sáo thì chưa phải bản để trình.

Riêng PAS còn một cửa riêng: phải nêu **cái giá của việc không làm**. Chỉ mô tả hiện trạng
rồi nêu việc cần làm là báo cáo (WSW), không phải PAS — nếu không chặn, PAS và WSW sẽ
chấm giống nhau và khung mất tác dụng.

### `selftest.py` — hồi quy

```bash
$ python3 scripts/selftest.py
...
TẤT CẢ QUA.
```

Chạy 7 ca dương (mỗi khung một mẫu đúng, phải ĐẠT), 7 ca âm (bản sáo phải TRƯỢT ở mọi khung),
cộng các ca biên: tiêu đề markdown không được tính là câu 1, alias khung, tự nhận diện,
`verify_facts` tự so phải PASS, và mọi `framework` trong `cases.json` phải resolve được.
Sửa script xong thì chạy cái này trước khi tin kết quả.

---

## Quy trình 5 bước

```
1. Chốt ngữ cảnh     ai đọc · họ quyết gì · xưng hô nào · thiếu số gì
2. Định tuyến khung  chọn 1 trong 7, nêu tên khung
3. Viết lượt 1       đúng luồng khung + luật chống AI + dữ kiện đã khóa
4. Tự kiểm           scan_ai_voice + verify_facts; trượt thì viết lại lượt 2
5. Trả bản sạch      chỉ nội dung cuối, không mô tả quy trình
```

Điều kiện dừng: điểm AI < 15, dữ kiện PASS, cấu trúc ≥ 75. Trượt thì sửa, không xin phép.

---

## Khóa dữ kiện

Không đổi: số, phần trăm, đơn vị, mốc thời gian, tên riêng, tên hệ thống, chức danh, số hiệu văn bản, trích dẫn.

Không bỏ: **chưa**, không, chẳng, trừ, ngoại trừ, không bao gồm, **chỉ**, tối đa, tối thiểu, ít nhất, không quá, duy nhất.

Không nâng mức chắc chắn: *có thể* ≠ *sẽ*; *dự kiến* ≠ *đã*; *đề xuất* ≠ *quyết định*.

Thiếu số cho mục Example (PREP) hoặc Result (STAR): hỏi, hoặc để `[Điền số liệu thực tế]`. Không suy ra, không làm tròn, không tự chế.

---

## Tùy biến giọng

Chép `templates/voice-profile.template.md` thành `voice-profile.md` ở gốc dự án rồi điền. Agent đọc trước khi hỏi bất cứ điều gì.

Muốn xưng hô cố định cho mọi phiên: chép khối trong `templates/pronoun-matrix.template.md` vào `CLAUDE.md` / `AGENTS.md` / `GEMINI.md`.

Skill cũng học từ chỗ người dùng sửa: mỗi lần bị sửa, ghi một dòng luật (`trước → sau`, phạm vi). Ba lần cùng hướng thì đề nghị nâng vào `voice-profile.md`.

---

## Benchmark

`benchmarks/cases.json` có 39 đề thật chia 9 nhóm, phủ đủ 7 khung:

| Nhóm | Số đề | Nhóm | Số đề |
| --- | --- | --- | --- |
| Báo cáo C-level | 5 | Blog | 5 |
| Đề xuất dự án | 5 | Podcast | 3 |
| Bán hàng B2B | 5 | Đào tạo | 4 |
| Email nội bộ | 5 | Đàm phán | 2 |
| Post-mortem | 5 | | |

Phân bố khung: PREP 10 · PAS 7 · BAB 5 · SLA 5 · SCQA 4 · STAR 4 · WSNW 4.

Tiêu chí đạt cho mỗi đề: điểm AI < 15 **và** `verify_facts` PASS **và** điểm cấu trúc ≥ 75.

Kết quả trên cặp ví dụ mẫu:

| | Trước | Sau |
| --- | --- | --- |
| Từ | 446 | 161 |
| Điểm AI | **88,2/100** | **0,0/100** |
| Dữ kiện | — | PASS (ngày 4/4 · số 8/8 · tên riêng 1/1 · phủ định 4/5) |
| Cấu trúc PREP | 63,6/100 — CHƯA ĐẠT | 100/100 — ĐẠT |

---

## Giới hạn

- Điểm AI đo **dấu hiệu bề mặt**, không phán ai viết. Người viết thật cũng có lúc mở bài bằng bối cảnh; một dấu hiệu đứng riêng chưa phải lỗi, chỉ sửa khi nó lặp hoặc đi cùng dấu hiệu khác.
- `check_framework.py` kiểm **thứ tự và sự hiện diện** của các bước, không phán lập luận đúng hay sai. Một bài PREP đủ 4 bước vẫn có thể kết luận tồi.
- `verify_facts.py` bắt số, ngày, tên riêng, phủ định. Nó **không** bắt được câu bị đổi nghĩa mà không đổi từ nào.
- Không dùng để viết hộ bài nộp học thuật. Người học nhờ viết hộ thì hỏi một hai câu để họ tự kể, rồi dừng; đã có nháp thì góp ý.

---

## Giấy phép

MIT. Bản quyền gốc của [`anhnx000/viet-nhu-nguoi`](https://github.com/anhnx000/viet-nhu-nguoi) được giữ nguyên trong [`LICENSE`](LICENSE) theo yêu cầu của giấy phép MIT.

Phần kế thừa từ bản gốc: danh mục dấu hiệu văn AI tiếng Việt, cách tiếp cận quét bề mặt, nguyên tắc khóa dữ kiện, quy tắc giữ giọng người viết.

Phần thêm của bản này: 7 khung lập luận, ma trận thẩm quyền, ba script QA, bộ benchmark 39 đề.
