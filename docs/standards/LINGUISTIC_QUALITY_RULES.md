# Quy tắc chất lượng ngôn ngữ

## Quy tắc chung

1. Viết cho người đọc của ngôn ngữ đó. Dịch ý, không dịch cấu trúc câu.
2. Mỗi câu nói một ý chính. Câu đọc thành tiếng phải trôi.
3. Không để sót ngôn ngữ khác trong giao diện, công thức, chú thích hình hoặc nhãn cho trình đọc màn hình. Trích dẫn tục ngữ và bảng đối chiếu thuật ngữ được phép giữ nguyên bản.
4. Không để lộ ghi chú nội bộ như "bản gốc", "registry", "original của chuyên gia".
5. Không dùng từ quảng cáo rỗng, không lặp ý để kéo dài bài.
6. Ba bản phải khớp về sự kiện, con số, đơn vị, mức độ chắc chắn và nguồn. Câu chữ có thể khác nhau.
7. Không làm mạnh lên một tuyên bố khoa học khi dịch. "Bằng chứng cho thấy" không trở thành "chứng minh".
8. Một thuật ngữ dùng một cách gọi. Xem [TERMINOLOGY_GLOSSARY](TERMINOLOGY_GLOSSARY.md).

## Văn phong theo loại trang

| Loại trang | Giọng văn |
|---|---|
| Wiki | Chính xác, trung tính, định nghĩa trước rồi giải thích |
| Learn | Rõ ràng, thân thiện, câu ngắn, có việc để làm thử |
| Truyện, Lời tựa | Kể chuyện; để hành động nói thay lời giảng |
| Giao diện | Ngắn nhất có thể, bắt đầu bằng động từ khi là nút bấm |

## Tiếng Việt

- Dùng câu tiếng Việt tự nhiên, tránh bê nguyên cấu trúc như "một trong những", "được … bởi" khi có thể nói chủ động.
- Số thập phân dùng dấu phẩy (9,8), hàng nghìn dùng dấu chấm (10.000).
- Không viết hoa từng chữ trong tiêu đề.
- Tên sách dùng **Tập**, phần trong tập dùng **hồi**, đơn vị nhỏ hơn dùng **chương**.
- "Hư cấu" dùng cho nội dung sáng tác; "giả thuyết" dùng cho đề xuất khoa học chờ kiểm chứng.

## English

- American spelling: *meter, catalog, labeled, harbor*.
- Contractions are fine in Learn and stories, rare in Wiki articles.
- Sentence case for headings.
- Prefer a plain verb over a noun phrase: "keeps apart", not "ensures the separation of".
- Say what the evidence shows, not that it "proves", unless it is a mathematical proof.

## Français

- Phrases idiomatiques ; ne pas calquer l’anglais (*« borné »* pour *bounded*, *« l’eau cycle »* pour *water cycles*).
- Espace insécable avant `:` et espace fine insécable avant `;`, `!`, `?` ; guillemets « … » ; apostrophe courbe. `tools/apply_language.py` s’en charge.
- **Tu** dans les leçons pour enfants ; **vous** dans l’interface, le Wiki et les formulaires. Ne pas mélanger sur une même page, hors dialogue.
- Virgule décimale (9,8) et espace des milliers (10 000).
- Majuscule au premier mot des titres seulement.

## Sửa một câu sai ở đâu

- Câu nằm trong `site/`, `publishing/` hoặc một công cụ trong `tools/`: sửa ngay tại nguồn đó.
- Câu do kho riêng sinh ra hoặc lặp lại trên nhiều trang: thêm vào `publishing/language/corrections.json`, bên trái là câu cũ, bên phải là câu thay thế. Công cụ báo quy tắc nào không còn khớp để dọn đi.

## Mức độ lỗi

- **Nghiêm trọng:** sai nghĩa, sai khoa học, sai ngôn ngữ. Không được xuất bản.
- **Quan trọng:** câu dịch máy, thuật ngữ không nhất quán, thiếu đoạn so với bản kia. Sửa trước khi xuất bản.
- **Nhỏ:** nhịp câu, dấu câu. Sửa khi có dịp.
