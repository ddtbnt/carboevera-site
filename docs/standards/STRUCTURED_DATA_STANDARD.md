# Chuẩn dữ liệu cấu trúc

Mỗi trang có đúng một khối JSON-LD với một `@graph`. Chỉ khai báo điều người đọc cũng thấy trên trang.

## Định danh cố định

| Thực thể | `@id` |
|---|---|
| CarboEvera | `https://carboevera.com/#organization` |
| Website | `https://carboevera.com/#website` |
| Một trang | địa chỉ trang + `#webpage` |
| Đường dẫn điều hướng | địa chỉ trang + `#breadcrumb` |
| Khái niệm | địa chỉ trang + mã khái niệm, ví dụ `#CE-CON-000007` |
| Bài viết, sách, trò chơi | địa chỉ trang + `#article`, `#book`, `#game` |

Không đổi các `@id` này. Mã khái niệm giống nhau ở ba ngôn ngữ.

## Chọn loại nào

| Trang | Loại |
|---|---|
| Mọi trang | `WebPage` (hoặc `CollectionPage`, `AboutPage`), `BreadcrumbList` |
| Định nghĩa Wiki | `DefinedTerm`, và `Article` khi là bài dài |
| Bài khoa học | `Article` với `citation` lấy từ nguồn dẫn trong bài |
| Bài Learn có nội dung | `LearningResource` |
| Trang Tập | `Book` trong `BookSeries` |
| Trò chơi | `VideoGame` |

`Course` chỉ dùng khi có khóa học thật, `VideoObject` khi có video thật, `Person` khi tác giả đồng ý công khai tên.

## Quan hệ

`isPartOf`, `breadcrumb`, `mainEntity`, `mentions` nối trang với website, chủ đề và các khái niệm liên quan. `mentions` lấy từ liên kết có thật trong bài. Quan hệ cha – con giữa các khái niệm chỉ khai khi bài viết nói rõ quan hệ đó.

## Không khai báo khi không có dữ liệu

`aggregateRating`, `review`, `author` là người, `datePublished`, `dateModified`, giải thưởng, địa chỉ hoặc tư cách pháp nhân, hồ sơ mạng xã hội. Định nghĩa của CarboEvera ghi là đề xuất của CarboEvera, không ghi là đồng thuận khoa học.

## Kiểm tra

`tools/test_seo.py` kiểm tra JSON hợp lệ, một khối mỗi trang, `@id` không trùng, breadcrumb trỏ tới trang có thật và không có đánh giá giả. Sau khi xuất bản, thử vài trang bằng Rich Results Test của Google và validator.schema.org.
