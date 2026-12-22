# Chuẩn SEO toàn website

Mục tiêu là giúp người cần nội dung tìm thấy đúng trang. Tuân thủ chuẩn này không bảo đảm thứ hạng.

## Trang nào được lập chỉ mục

| Loại trang | Lập chỉ mục | Lý do |
|---|---|---|
| Bài đã có nội dung | Có | |
| Chủ đề Learn mới có tên, chưa có bài | Không (`noindex`), vẫn mở được | Hàng nghìn trang mỏng làm giảm uy tín cả website |
| 8 định nghĩa gốc và Chương 1 đang chờ phản biện | Có | Tác giả chọn ngày 2026-12-22; trang ghi rõ trạng thái đề xuất |
| Trang ngôn ngữ chưa dịch (JA, ZH) | Không | Chưa có nội dung |
| Dashboard, trang thống kê | Không | Không phải nội dung cho người đọc |
| Trang chuyển hướng | Không | |

Các lựa chọn nằm ở `publishing/seo/config.json`. Khi một chủ đề Learn có bài thật, trang đó tự được lập chỉ mục ở lần xuất bản kế tiếp.

## Mỗi trang phải có

1. Một `<h1>` duy nhất, nói đúng chủ đề. `h2`, `h3` theo thứ bậc nội dung, không dùng để trang trí.
2. Tiêu đề và mô tả riêng, xem [MULTILINGUAL_METADATA_STANDARD](MULTILINGUAL_METADATA_STANDARD.md).
3. Nội dung chính có sẵn trong HTML, đọc được khi tắt JavaScript.
4. Liên kết `<a href>` thật tới trang liên quan, với chữ mô tả đích đến. Không dùng "xem tại đây" hoặc địa chỉ làm chữ liên kết.
5. Ít nhất một liên kết trỏ tới nó từ trang cùng chủ đề.
6. Hình có `alt` mô tả nội dung hình; hình trang trí dùng `alt=""`. Khai báo `width` và `height` để trang không bị nhảy.

## Địa chỉ

- Tên miền chính: `https://carboevera.com/`. Địa chỉ kết thúc bằng `/`.
- Địa chỉ dùng tiếng Anh, chữ thường, gạch nối, giống nhau ở ba ngôn ngữ.
- Không đổi địa chỉ đã công bố. Nếu buộc phải đổi: ghi lại lý do, giữ trang cũ làm trang chuyển hướng, cập nhật mọi liên kết nội bộ.
- Giữ nguyên `/{lang}/ages/vol-XXX/` và `/{lang}/sagas/saga-XXX/`.

## Sitemap

`tools/apply_seo.py` sinh `sitemap.xml` và các sitemap con (`pages`, `wiki`, `learn`, `stories`, `games`). Không sửa bằng tay. Sitemap chỉ chứa trang được lập chỉ mục. `lastmod` chỉ có khi bài ghi ngày cập nhật thật.

## Cấu trúc chủ đề

Mỗi lĩnh vực có một trang trụ cột, các bài định nghĩa, các bài giải thích và lộ trình học, liên kết qua lại. Trước khi thêm trang, tìm xem khái niệm đã có trang chưa; nếu có thì mở rộng trang đó.

## Hiệu năng

| Chỉ số | Mục tiêu |
|---|---|
| LCP | ≤ 2,5 giây |
| INP | ≤ 200 ms |
| CLS | ≤ 0,1 |

Mục tiêu áp dụng cho 75% lượt truy cập thật. Đo thử bằng Lighthouse chỉ để tìm lỗi. Ảnh dùng WebP, cỡ gần với cỡ hiển thị; ảnh dưới màn hình đầu dùng `loading="lazy"`. Không để script chặn chữ hiện ra.

## Không làm

Nhồi từ khóa, tạo trang chỉ để bắt từ khóa, tiêu đề giật gân, chữ ẩn, trang trùng nội dung, mua liên kết.

## Theo dõi

Mỗi tháng xem Google Search Console và Bing Webmaster Tools: trang bị loại, canonical Google chọn, lỗi thu thập, Core Web Vitals. Chỉ kết luận "đã lập chỉ mục" khi các công cụ này xác nhận.
