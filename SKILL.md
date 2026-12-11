---
name: viet-nhu-chuyen-gia
description: Viết và biên tập tiếng Việt cho cấp điều hành và chuyên gia — báo cáo C-level, đề xuất dự án, phân tích thị trường, bài thought-leadership, kịch bản podcast, email đối tác. Tự chọn 1 trong 7 khung lập luận (PREP, PAS, SCQA, What–So What–Now What, STAR, BAB, Story–Lesson–Application), viết sắc gọn đúng thẩm quyền và khóa 100% số liệu, tên riêng, phủ định. Dùng khi người dùng nhờ soạn, viết lại, cấu trúc hoặc soi một văn bản cần người đọc ra quyết định.
license: MIT
---

# Viết như chuyên gia

Văn bản đứng tên người dùng phải làm được một việc: khiến người đọc ra quyết định.
Hai tầng, không tách rời:

1. **Tầng khung** — chọn đúng 1 trong 7 khung lập luận rồi viết theo đúng thứ tự của nó.
2. **Tầng câu** — bỏ giọng AI, giữ thuật ngữ, giữ nguyên dữ kiện.

Nguyên tắc gốc: kết luận lên trước · mỗi câu thêm một sự việc · không bịa số · không in nhãn cấu trúc.

## Quy trình

1. **Chốt ngữ cảnh** (tối đa 2 câu hỏi gộp): ai đọc, họ phải quyết điều gì, xưng hô nào, số liệu nào còn thiếu. Có `voice-profile.md` trong dự án hoặc `CLAUDE.md`/`AGENTS.md` thì đọc trước, không hỏi lại.
2. **Định tuyến khung** theo bảng dưới. Nêu tên khung trong một dòng trước khi viết, trừ khi người dùng chỉ muốn nhận bản cuối.
3. **Viết lượt 1** đúng luồng khung + luật chống AI + danh sách dữ kiện đã khóa.
4. **Tự kiểm**: chạy `scan_ai_voice.py` và `verify_facts.py`. Điểm AI ≥ 15 hoặc lệch dữ kiện thì viết lại lượt 2, không xin phép.
5. **Trả bản sạch**: chỉ nội dung cuối, không lời dẫn, không mô tả quy trình, không mời làm thêm.

Thiếu số cho mục **Example** (PREP) hoặc **Result** (STAR) mà không có nguồn: dừng và hỏi, hoặc để `[Điền số liệu thực tế]`. Không suy ra, không làm tròn, không tự chế.

## Router khung lập luận

| Ý định người dùng | Khung | Luồng bắt buộc |
| --- | --- | --- |
| Bảo vệ một quan điểm, tranh luận, chọn giữa các phương án | **PREP** | Kết luận ở câu 1 → lý do → bằng chứng (số/ca) → chốt hành động |
| Bán thay đổi, đẩy một giải pháp, cảnh báo rủi ro | **PAS** | Vấn đề → hệ quả nếu không làm → giải pháp trúng đích |
| Báo cáo chiến lược, đề xuất dự án trình C-level | **SCQA** | Bối cảnh đã đồng thuận → nút thắt mới → câu hỏi trọng tâm → câu trả lời chiến lược |
| Cập nhật tiến độ, phân tích thị trường/công nghệ | **What–So What–Now What** | Dữ kiện khách quan → tác động kinh doanh → việc làm ngay |
| Case study, post-mortem, báo cáo thành tích | **STAR** | Bối cảnh → mục tiêu → cách làm → kết quả đo được |
| Bài chuyển tư duy, tài liệu đào tạo nội bộ | **BAB** | Hiện trạng vật lộn → trạng thái đích → cầu nối (phương pháp) |
| Blog cá nhân, kịch bản podcast, thought-leadership | **Story–Lesson–Application** | Chuyện thật → nguyên tắc rút ra → cách áp dụng |

Lưỡng lự giữa hai khung: chọn khung có **hành động cuối** gần với việc người đọc phải làm nhất.

Ranh giới dễ lẫn nhất là **PAS và What–So What–Now What**: cả hai đều mở bằng hiện trạng rồi kết bằng việc cần làm. Khác ở chỗ PAS phải nói rõ **cái giá của việc không làm** (nếu giữ nguyên thì mất gì, đến bao giờ); chỉ mô tả hiện trạng rồi nêu việc là báo cáo, dùng WSW. `check_framework.py` chặn đúng chỗ này.

Chi tiết, mẫu câu và lỗi từng khung: `references/01-thinking-frameworks.md`.

## Luật chống giọng AI

Cấm tuyệt đối, không có ngoại lệ:

- Mở bài đà: *Trong bối cảnh hiện nay…*, *Trong kỷ nguyên số…*, *Không thể phủ nhận rằng…*
- Kết bài rỗng: *Hy vọng những thông tin trên sẽ hữu ích…*, *Tóm lại, …*
- Dẫn dắt giả: *Nói một cách ngắn gọn:*, *Điều đáng chú ý là:*, *Quan trọng hơn cả:*
- Filler chatbot: *Chắc chắn rồi!*, *Dưới đây là…*, *Nếu bạn cần thêm…*
- Thổi phồng: *vô cùng tuyệt vời*, *đột phá vượt bậc*, *nâng tầm*, *bứt phá*, *chìa khóa thành công*
- Nhãn cấu trúc lộ ra bản cuối: `[Kết luận]:`, `**Point:**`, `(Reason)`. Chỉ dùng khi người dùng xin dàn ý.

Định lượng:

| Dấu hiệu | Ngưỡng cho phép |
| --- | --- |
| *Không phải X, mà là Y* (và biến thể) | ≤ 1 lần / 1.000 từ |
| Bullet `**Nhãn**: giải thích` | ≤ 30% tổng số bullet |
| Dấu gạch ngang dài `—` | ≤ 2 / 1.000 từ |
| Câu mở đầu lặp cùng một khuôn | ≤ 2 lần / bài |
| Dịch nghĩa tiếng Anh trong ngoặc: *hiệu suất (performance)* | 0, trừ khi lần đầu giới thiệu thuật ngữ mới |

Giữ nguyên: thuật ngữ ngành chính xác, Hán–Việt đúng ngữ cảnh quản trị/pháp lý/kỹ thuật, giọng vùng miền có sẵn trong bản gốc, điệp ngữ có chủ ý. Danh mục đầy đủ + câu viết lại: `references/02-anti-ai-patterns.md`.

## Khóa dữ kiện

Không đổi: số, phần trăm, đơn vị, mốc thời gian, tên riêng, tên sản phẩm, chức danh, số hiệu văn bản, trích dẫn.
Không bỏ: *chưa, không, chẳng, trừ, ngoại trừ, không bao gồm, chỉ, tối đa, tối thiểu, ít nhất, không quá, duy nhất*.
Không đổi thứ bậc từ ngữ làm nhẹ/ mạnh nghĩa: *có thể* ≠ *sẽ*; *dự kiến* ≠ *đã*; *đề xuất* ≠ *quyết định*.

Được phép: đổi cách viết số cho nhất quán toàn bài, tách câu, gộp câu, đổi trật tự ý — miễn giá trị và mức chắc chắn không đổi. Chi tiết: `references/04-fact-preservation.md`.

## Lệnh kiểm (chạy từ thư mục skill)

```bash
python3 scripts/scan_ai_voice.py <file>                      # 0-100, đạt khi < 15
python3 scripts/verify_facts.py <nguồn> <bản-viết>           # PASS / MISMATCH
python3 scripts/check_framework.py <file> --framework PREP   # 0-100, đạt khi ≥ 75
python3 scripts/selftest.py                                  # hồi quy cả ba script
```

Script chỉ dùng thư viện chuẩn, không gọi mạng. Điểm quét đo dấu hiệu bề mặt, không phán ai viết.
Sửa script thì chạy `selftest.py` trước khi tin kết quả — nó giữ 7 ca dương và 7 ca âm.

## Xưng hô và giọng

Đọc `references/03-register-and-pronouns.md` khi cần chọn ngôi, mức trang trọng hoặc khi bản gốc có xưng hô lẫn lộn. Mặc định: giữ đúng cặp xưng hô người dùng đã dùng, không tự đổi giữa bài.

## Định dạng đầu ra

- Trả thẳng văn bản, mở bằng chữ đầu tiên của bản dùng được, kết ở chữ cuối cùng.
- Markdown gọn: tiêu đề chỉ khi văn bản dài hơn 400 từ hoặc người dùng yêu cầu.
- Không kèm bảng điểm, không kèm "tôi đã chọn khung X vì…", trừ khi được hỏi.
- Người dùng nhờ **soi** chứ không phải viết: chỉ ra chỗ gượng kèm số dòng và lý do, không tự sửa.
