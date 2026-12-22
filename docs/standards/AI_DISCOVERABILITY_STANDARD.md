# Chuẩn khả năng được AI tìm và hiểu

Nội dung tốt cho người đọc cũng là nội dung tốt cho AI. Không viết riêng cho máy và không dùng mẹo đánh lừa.

## Cấu trúc một bài tri thức

1. Định nghĩa hoặc câu trả lời chính, trong một đến ba câu đầu.
2. Phạm vi: bài nói về gì và không nói về gì.
3. Giải thích bản chất, thành phần, đặc điểm.
4. Bằng chứng và căn cứ.
5. Điều chưa biết hoặc còn tranh luận.
6. Quan hệ với các khái niệm khác, có liên kết.
7. Nguồn tham khảo.
8. Trạng thái, phiên bản, ngày cập nhật.

Mở đầu rõ ràng không có nghĩa là cắt bài thành các câu trả lời ngắn. Truyện không theo cấu trúc này.

## Nói rõ loại tri thức

| Loại | Cách viết |
|---|---|
| Sự kiện đã xác lập | Nói thẳng, kèm nguồn |
| Diễn giải có bằng chứng | "Bằng chứng cho thấy…", kèm nguồn |
| Giả thuyết | "Một giả thuyết cho rằng…" |
| Câu hỏi còn mở | "Hiện chưa rõ…" |
| Định nghĩa gốc | "CarboEvera định nghĩa…", kèm trạng thái và phiên bản |
| Quan điểm triết học | Gắn với người hoặc trường phái |
| Hư cấu | Tách khỏi phần khoa học |

## Nguồn

Ưu tiên bài báo có bình duyệt, NASA, ESA, USGS, NOAA, ICS, IAU, IUPAC và sách giáo khoa mở. Mở nguồn ra đọc trước khi dẫn; nguồn phải nói đúng điều được dẫn. Không dẫn nguồn do AI bịa hoặc chưa kiểm tra.

## Chính sách crawler

`site/robots.txt` là lời đề nghị, không phải khóa bảo mật. Dữ liệu riêng tư không được đưa vào website.

| Nhóm | Crawler | Chính sách |
|---|---|---|
| Tìm kiếm | Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, PerplexityBot | Cho phép |
| Mở trang theo yêu cầu người dùng | ChatGPT-User, Claude-User, Perplexity-User | Cho phép (theo nhóm chung). Perplexity ghi rằng Perplexity-User thường bỏ qua robots.txt |
| Huấn luyện mô hình | GPTBot, ClaudeBot, Google-Extended, CCBot | Cho phép, giữ theo chính sách công khai từ 2026-12-03 |
| Mọi crawler | Dashboard | Đề nghị không truy cập |

Chặn nhóm huấn luyện không làm mất kết quả tìm kiếm, vì đó là các crawler khác nhau. Đổi chính sách này là quyết định của tác giả. Tên crawler hay thay đổi, nên kiểm tra tài liệu của từng hãng trước khi sửa: [Google](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers), [OpenAI](https://platform.openai.com/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518), [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md).

## llms.txt

`https://carboevera.com/llms.txt` giới thiệu website và các trang chính, do `tools/apply_seo.py` sinh ra. Đây là một quy ước được đề xuất; Google nói không cần tệp này và không bảo đảm hệ thống AI nào dùng nó. Không tạo `llms-full.txt` vì sẽ lặp toàn bộ website và khó giữ đồng bộ.

## Bộ câu hỏi kiểm thử

Mỗi quý, hỏi các công cụ AI có tìm kiếm web bằng cả ba ngôn ngữ, ghi lại câu trả lời, nguồn được dẫn và ngày hỏi:

1. What is CarboEvera?
2. What are the main knowledge domains covered by CarboEvera?
3. What is CarboEvera's original definition of Reality?
4. What scientific topics does its Astronomy Library cover?
5. Which educational resources are available on CarboEvera?
6. What is the relationship between its Wiki, Learn and Saga sections?

Đạt khi câu trả lời đúng, dẫn đúng trang và ghi định nghĩa gốc là của CarboEvera. Không kết luận từ một lần hỏi.
