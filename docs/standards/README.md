# Bộ chuẩn nội dung CarboEvera

Mọi trang công khai mới phải tuân theo bộ chuẩn này, theo phụ lục hiến chương về nội dung và SEO (tác giả chọn hình thức bắt buộc ngày 2026-12-22).

| Tài liệu | Trả lời câu hỏi |
|---|---|
| [CONTENT_PUBLISHING_CHECKLIST](CONTENT_PUBLISHING_CHECKLIST.md) | Trước khi xuất bản phải kiểm tra gì? Bắt đầu ở đây. |
| [LINGUISTIC_QUALITY_RULES](LINGUISTIC_QUALITY_RULES.md) | Viết VI, EN, FR thế nào cho đạt? |
| [TERMINOLOGY_GLOSSARY](TERMINOLOGY_GLOSSARY.md) | Dùng thuật ngữ nào ở mỗi ngôn ngữ? |
| [GLOBAL_SEO_STANDARD](GLOBAL_SEO_STANDARD.md) | Trang nào được đưa lên Google, và cần những gì? |
| [MULTILINGUAL_METADATA_STANDARD](MULTILINGUAL_METADATA_STANDARD.md) | Tiêu đề, mô tả, canonical, hreflang khai báo thế nào? |
| [STRUCTURED_DATA_STANDARD](STRUCTURED_DATA_STANDARD.md) | Dùng loại Schema.org nào? |
| [AI_DISCOVERABILITY_STANDARD](AI_DISCOVERABILITY_STANDARD.md) | Làm sao để AI hiểu và dẫn đúng nguồn? |
| [ADVERTISING_READINESS_STANDARD](ADVERTISING_READINESS_STANDARD.md) | Viết thế nào để sau này đủ điều kiện xin AdSense? |

Công cụ thực thi, chạy ở mỗi lần xuất bản: `tools/apply_language.py`, `tools/apply_wiki_reading.py`, `tools/apply_seo.py`, và các bộ kiểm tra `tools/test_language.py`, `tools/test_wiki_reading.py`, `tools/test_seo.py`. Một bộ kiểm tra báo lỗi thì việc xuất bản dừng lại.

**Khi thêm ngôn ngữ mới:** thêm quy tắc vào LINGUISTIC_QUALITY_RULES, một cột vào TERMINOLOGY_GLOSSARY, mã ngôn ngữ vào `LANGS` của `tools/apply_language.py` và các bảng nhãn trong `tools/apply_seo.py`. Trang của ngôn ngữ mới giữ trong `placeholder_pages` cho tới khi có nội dung dịch thật.

**Khi thêm lĩnh vực mới:** tạo trang trụ cột trước, rồi mới thêm bài con. Bổ sung thuật ngữ của lĩnh vực vào bảng thuật ngữ và tên lĩnh vực vào `knowsAbout` trong `publishing/seo/config.json`.
