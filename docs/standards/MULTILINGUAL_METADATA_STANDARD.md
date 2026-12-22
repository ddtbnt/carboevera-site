# Chuẩn metadata đa ngôn ngữ

## Tiêu đề và mô tả

| Trường | Quy tắc |
|---|---|
| `<title>` | Tên bài, thêm ngữ cảnh nếu tên quá chung, kết thúc bằng tên website. Không trùng trang khác. |
| `description` | Một hoặc hai câu nói trang trả lời điều gì. Viết riêng cho từng ngôn ngữ, không trùng trang khác. |
| Độ dài | Không ép cứng. Đặt điều quan trọng ở đầu vì phần cuối có thể bị cắt. |
| Open Graph, X Card | Cùng nội dung với tiêu đề và mô tả, ảnh phải tồn tại. |

Ví dụ:

- Chưa đạt: "Orbit" / "Learn about orbit."
- Đạt: "Orbit" với mô tả "The curved path a body follows around another body under gravity. An orbit is a continual fall that keeps missing the ground."

## Canonical

- Mỗi trang trỏ về chính nó, cùng ngôn ngữ.
- Không trỏ bản VI hoặc FR về bản EN.
- Trang cũ có bản thay thế thì trỏ thẳng tới địa chỉ cuối cùng, không qua trang chuyển hướng.

## hreflang

- Mã dùng: `en`, `vi`, `fr`. `x-default` trỏ tới bản EN khi có.
- Chỉ khai báo bản dịch đang tồn tại và được lập chỉ mục.
- Khai báo cả chính nó, và các bản phải trỏ lại lẫn nhau. Cùng danh sách trong HTML và sitemap.
- Thiếu một bản dịch thì bỏ mã đó ra, không trỏ tạm về trang chủ.

## Ngôn ngữ của trang

- `<html lang>` đúng ngôn ngữ nội dung.
- Không tự chuyển trang theo địa chỉ IP. Trang gốc `/` gợi ý theo ngôn ngữ trình duyệt, và người đọc luôn đổi được.
- Tiêu đề, mô tả, nhãn trình đọc màn hình và chú thích hình phải cùng ngôn ngữ với trang.

## Cách thực hiện

Người soạn viết tiêu đề, mô tả và H1. `tools/apply_seo.py` lo phần còn lại. Bộ kiểm tra dừng xuất bản khi thiếu, trùng, sai ngôn ngữ hoặc hreflang không khớp hai chiều.
