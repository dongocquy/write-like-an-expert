# Pronoun matrix — chèn vào `CLAUDE.md` / `AGENTS.md`

Chép khối dưới vào đầu tệp `CLAUDE.md` (Claude Code), `AGENTS.md` (Codex, Cursor, Antigravity) hoặc `GEMINI.md` (Gemini CLI) ở gốc dự án. Agent sẽ đọc trước khi viết bất cứ văn bản nào, và không phải hỏi lại về xưng hô.

Giữ khối ngắn. Tệp ngữ cảnh dài làm agent bỏ sót luật quan trọng.

---

## Khối chèn

```markdown
## Xưng hô và giọng văn bản (bắt buộc)

Người viết: <tên>, <chức danh>, <đơn vị>.

| Đối tượng nhận | Tự xưng | Gọi họ | Mức trang trọng |
| --- | --- | --- | --- |
| Hội đồng quản trị, Ban điều hành | chúng tôi | Quý vị / Hội đồng | cao nhất, Hán–Việt đầy đủ |
| Cấp trên trực tiếp | tôi | anh/chị + chức danh | cao |
| Đối tác, khách hàng B2B | chúng tôi | Quý công ty | cao |
| Đồng nghiệp cùng cấp | mình | tên riêng | trung bình |
| Đội kỹ thuật | mình | tên riêng, không chức danh | thấp, thuật ngữ gốc Anh |
| Độc giả công khai | tôi | bạn | thấp, câu ngắn |
| Cơ quan quản lý | chúng tôi | Quý cơ quan | cao nhất, đúng thể thức |

Luật cứng:

1. Một cặp xưng hô duy nhất trong toàn văn bản. Không đổi giữa bài.
2. Không tự nâng mức trang trọng. Bản gốc xưng "em–anh" thì giữ "em–anh".
3. Không dùng "quý vị", "quý công ty" trong văn bản nội bộ.
4. Không dùng "bạn" trong văn bản gửi hội đồng hoặc cơ quan quản lý.
5. Chức danh và tên tổ chức: viết đủ lần đầu, viết tắt các lần sau.
6. Không kèm ngoặc dịch nghĩa tiếng Anh, trừ lần đầu giới thiệu thuật ngữ mới.

Ba nhóm từ cấm tuyệt đối:

- Mở bài đà: "Trong bối cảnh hiện nay", "Trong kỷ nguyên số", "Như chúng ta đã biết".
- Dẫn dắt giả: "Nói một cách ngắn gọn:", "Điều đáng chú ý là:", "Quan trọng hơn cả:".
- Filler chatbot: "Chắc chắn rồi!", "Dưới đây là", "Hy vọng bài viết hữu ích", "Nếu bạn cần thêm".

Khi người dùng sửa xưng hô, ghi ngay vào `voice-profile.md` mục "Cấm", kèm ngày.
```

---

## Điền nhanh

Thay ba chỗ:

1. `<tên>, <chức danh>, <đơn vị>` — danh tính người đứng tên văn bản.
2. Xoá dòng nào không dùng tới trong bảng (ví dụ dự án không có khách B2B).
3. Thêm dòng cho đối tượng đặc thù của dự án (nhà đầu tư, cơ quan thuế, hiệp hội ngành).

## Kiểm tra sau khi chèn

Chạy một lượt thử: nhờ agent viết một email gửi hội đồng và một tin nhắn cho đồng nghiệp. Nếu hai bản dùng cùng một cặp xưng hô, khối chưa có tác dụng — kiểm lại xem tệp có được đọc ở gốc dự án không, và khối có nằm trong 200 dòng đầu không.
