# Báo cáo kiểm định chất lượng, SEO và khả năng được AI tìm thấy

**Ngày:** 2026-12-22 · **Người thực hiện:** Claude Opus 5.6 · **Phạm vi:** 3.663 tệp HTML của carboevera.com

## Tóm tắt

- Các lỗi SEO kỹ thuật đo được trên những trang cho phép lập chỉ mục đã về 0. Mỗi lần xuất bản, máy kiểm tra lại và dừng nếu có lỗi.
- 3.021 trong 3.663 trang là chủ đề Learn mới có tên, chưa có bài. Các trang này vẫn mở được nhưng được ẩn khỏi tìm kiếm theo lựa chọn của tác giả. Còn 554 trang có nội dung được phép lập chỉ mục.
- Lỗi ngôn ngữ trong menu, trang Learn và phần dùng chung đã sửa. Wiki, truyện, chương, bài học và lời thoại trò chơi nay đã được đọc từng câu; các chỗ sửa nằm trong PR 64, 65 và 67, **chưa lên website** tại thời điểm cập nhật (22/12/2026).
- Đã kiểm tra trên website thật sau khi phát hành ngày 22/12/2026: 554 trên 556 URL trong sitemap khi đó trả về 200, đúng canonical, không bị noindex và có một H1. Hai URL còn lại là trang thống kê riêng (`/vi/stats/`, `/fr/stats/`), nay đã bỏ khỏi sitemap. `www` và URL thiếu dấu gạch chéo cuối đều chuyển hướng 301 về đúng địa chỉ; URL không tồn tại trả về 404.
- Chưa xác minh được: việc Google và Bing lập chỉ mục, chuyển hướng từ `http://`, số liệu người dùng thật.
- Trang Học còn các thẻ màu và chữ nhỏ dưới chuẩn tương phản 4,5:1, cùng một số thẻ bấm lồng nhau. Vì vậy kiểm tra "visual" vẫn đỏ ở trang này.

"Trước" là trạng thái trên `main` ngày 2026-12-22 trước khi bắt đầu. "Sau" là bản build của nhánh này, chưa phải website thật.

## A. Ngôn ngữ

| | VI | EN | FR |
|---|---:|---:|---:|
| Số trang | 1.218 | 1.209 | 1.197 |
| Số quy tắc sửa câu | 44 | 48 | 60 |

**Đã kiểm định**

- Những câu dùng lại nhiều nhất trong menu, chân trang, nút và biểu mẫu. Bản VI được rà nhiều hơn bản EN và FR.
- 36 bài Learn có nội dung, đọc hết ở cả ba ngôn ngữ.
- Quét máy trên mọi trang để tìm chữ sai ngôn ngữ và liên kết vỡ trong chú thích.
- Đọc từng câu ở cả ba ngôn ngữ (cập nhật 22/12/2026): 100 bài Wiki, truyện Tản mạn, Saga, Kỷ nguyên, Chương 1 và 2, các bài học, và lời thoại trò chơi. Người đọc là Claude, chưa có người bản ngữ duyệt.

**Đã sửa**

- 60 trang bị vỡ chữ vì chú thích khái niệm chứa một liên kết khác bên trong.
- Menu VI và FR hiện tên thời đại và mốc thời gian bằng tiếng Anh, trên khoảng 1.200 trang mỗi ngôn ngữ.
- Công thức thiên văn ở trang EN và FR còn chữ tiếng Việt ("ngày", "triệu km").
- Trang Learn tiếng Anh lẫn tiếng Việt ("Lộ trình phát triển"); trang VI và FR lẫn tiếng Anh.
- Khoảng mười trang Wiki tiếng Pháp ghi nhầm tên khái niệm hoặc số phiên bản.
- Câu dịch máy và câu sai ý, ví dụ "Nước cong", "Ta đánh số sự không chắc chắn", "L’eau cycle", "How do we number uncertainty?".
- Câu khoa học nói quá: "prove continents were joined" thành "are strong evidence"; cách giải thích thang pH.
- Dấu câu tiếng Pháp: khoảng cách trước `: ; ! ?`, dấu nháy cong.

**Đã sửa, chờ phát hành**

- PR 64: ký hiệu `**` lộ ra ở bài Hiện thực và Chủ thể; khoảng 70 câu tiếng Pháp cụt ở La chance và La malchance.
- PR 65: câu chữ Wiki, truyện và trang giới thiệu; 964 đoạn tiếng Pháp có bảng đối chiếu.
- PR 67: mã nội bộ hiện ra ở trang Khám phá liên môn; câu vỡ ở bài định luật Kepler; thuật ngữ, chữ hoa và tên chủ đề còn tiếng Anh ở trang Học; lời thoại trò chơi; hai trò chơi bị tràn khung trên điện thoại.

**Còn tồn đọng**

- Người có tiếng Pháp bản ngữ chưa duyệt PR 64 và PR 65.
- Trang Learn FR xen kẽ xưng hô *tu* và *vous* ở một số trang.
- Nhật ký phiên bản ở vài bài Wiki nhắc tên riêng của tác giả và mã nội bộ.

**Điểm từng ngôn ngữ: chưa chấm.** Điểm nên do người duyệt độc lập đưa ra; người đã sửa câu chữ không nên tự chấm phần mình sửa.

## B. SEO kỹ thuật

| Hạng mục | Trước | Sau |
|---|---:|---:|
| Tệp HTML đã kiểm tra | 3.663 | 3.663 |
| Trang được lập chỉ mục | 3.582 | 554 |
| Trang `noindex` | 43 | 3.046 |
| Trang thiếu mô tả | 9 | 0 |
| Nhóm tiêu đề trùng | 105 (243 trang) | 0 |
| Nhóm mô tả trùng | 17 | 0 |
| Trang có số H1 khác 1 | 3.294 | 0 |
| Canonical thiếu hoặc không trỏ về chính nó | 22 | 0 |
| hreflang trỏ tới trang ẩn hoặc chuyển hướng | 64 | 0 |
| hreflang không trỏ lại hai chiều | 5 | 0 |
| Trang không có dữ liệu cấu trúc | 3.381 | 0 |
| Dữ liệu cấu trúc sai cú pháp | 3 | 0 |
| Liên kết nội bộ hỏng | 4 đích | 0 |
| Trang không được trang nào liên kết tới | 20 | 0 |
| Nút "Bỏ qua, đến phần nội dung" không có đích | 3.247 | 0 |

Cột "Sau" tính trên các trang được lập chỉ mục. Trang cũ có canonical trỏ sang bản mới (10 mô phỏng, 3 bản góp ý) vẫn trùng tiêu đề, và đó là chủ ý. Dòng cuối tính trên mọi trang dùng khung chung.

- **Sitemap:** trước có một tệp với 3.470 địa chỉ, không có ngày cập nhật, thiếu 112 trang. Nay có tệp chỉ mục và 5 nhóm: Learn 237, truyện 163, Wiki 103, trò chơi 39, trang khác 14. Ngày cập nhật chỉ ghi khi bài có ngày thật.
- **robots.txt:** chia nhóm theo mục đích, giữ nguyên chính sách cho phép và chặn. Thêm Claude-SearchBot vào nhóm tìm kiếm.
- **Ngôn ngữ ở trang gốc:** bỏ việc tra địa chỉ IP qua dịch vụ ngoài, dùng ngôn ngữ trình duyệt.
- **Còn lại:** 222 trang nhảy cấp tiêu đề phụ (H2, H3), phần lớn ở trang Learn và trang Saga. Không chặn lập chỉ mục nhưng nên sửa.

## C. Khả năng được AI tìm và hiểu

| Hạng mục | Trạng thái |
|---|---|
| Crawler tìm kiếm truy cập được | Đạt theo cấu hình; chưa có nhật ký crawler để xác nhận |
| Nội dung có sẵn trong HTML | Đạt với bài viết. Trang chính của Learn và Observatory dựng một phần bằng JavaScript |
| Định danh CarboEvera | Đạt: một `@id` cố định, nối tới mọi trang |
| Đồ thị tri thức | Một phần: khái niệm có mã chung ba ngôn ngữ và liên kết `mentions`. Chưa khai quan hệ cha – con |
| Nguồn dẫn | 70 bài có dữ liệu `Article`; bài thiên văn kèm nguồn dẫn. Chưa mở kiểm tra lại từng nguồn |
| Ngày công bố, tác giả | Một phần: chỉ khai ngày có thật. Không khai tên tác giả vì chưa có quyết định công khai |
| `llms.txt` | Đã viết lại. Google nói không cần tệp này, và không có gì bảo đảm AI dùng nó |
| Thử hỏi AI 6 câu mẫu | Chưa làm; nên thử sau khi phát hành và lập chỉ mục |

## D. Hiệu năng

Đo bằng Lighthouse 12 trên máy thử, mạng mô phỏng, một lần mỗi trang. Đây không phải số liệu người dùng thật.

| Trang | Thiết bị | Điểm trước | Điểm sau | LCP sau | CLS sau |
|---|---|---:|---:|---:|---:|
| Trang chủ EN | Điện thoại | 74 | 84 | 4,5 s | 0 |
| Wiki Hiện thực VI | Điện thoại | 55 | 98 | 2,4 s | 0 |
| Learn VI | Điện thoại | 61 | 65 | 3,3 s | 0 |
| Bài The mole EN | Điện thoại | 90 | 99 | 2,0 s | 0 |
| Observatory VI | Điện thoại | 98 | 98 | 2,1 s | 0,07 |
| Trang chủ EN | Máy tính | – | 99 | 1,0 s | 0 |
| Wiki Hiện thực VI | Máy tính | – | 100 | 0,5 s | 0 |
| Learn VI | Máy tính | – | 99 | 0,7 s | 0 |

- **CLS 0,66 ở bài Wiki** do bản đọc Wiki phát hành sáng nay gây ra trên điện thoại; đã sửa trong nhánh này.
- **Điểm nghẽn còn lại:** trang Learn tải trọn thư viện Tailwind (407 KB) và chạy nó trên máy người đọc, làm trang khựng khoảng 1,3 giây. Trang chủ có LCP 4,5 giây trên điện thoại. Vài ảnh Wiki lớn hơn cỡ hiển thị khoảng 180 KB.
- INP và TTFB cần số liệu người dùng thật, chưa đo được.
- Đã mở 14 trang ở 320, 390, 768 và 1366 px: không tràn ngang, không lỗi script. Chưa thử trên thiết bị thật.

## E. Trạng thái thực hiện

**Hoàn thành:** kiểm kê trang; metadata, canonical, hreflang, sitemap, robots; dữ liệu cấu trúc; bố cục đọc Wiki; 7 tài liệu quy chuẩn; bộ kiểm tra chặn xuất bản; phụ lục hiến chương.

**Hoàn thành một phần:** ngôn ngữ (mục A); đồ thị tri thức; hiệu năng trang Learn và trang chủ; cụm chủ đề. Nhiều lĩnh vực mới có khung, chưa có bài.

**Chưa làm:** kiểm tra lại từng nguồn dẫn; nén và đổi cỡ ảnh; sửa cấp tiêu đề phụ; thử câu hỏi với AI.

**Cần quyền truy cập bên ngoài:** Google Search Console, Bing Webmaster Tools, Rich Results Test, số liệu Core Web Vitals thật; kiểm tra chuyển hướng từ `http://` trên website thật.

**Cần tác giả quyết định**

1. Tên bộ truyện tiếng Việt: "Đứa trẻ của những vì sao" hay "Đứa con của các vì sao".
2. Có dịch tên 30 hồi trong menu VI và FR không.
3. Hydra là hiện thân của nước hay của hydro; các trang đang nói khác nhau.
4. Tên tác giả dùng công khai, để khai trong dữ liệu cấu trúc.
5. Chính sách với crawler huấn luyện: website đang cho phép GPTBot và ClaudeBot, còn tài liệu ở kho gốc ghi là chặn. Nhánh này giữ như website.
6. Trang JA và ZH chưa có bản dịch nên đang được ẩn khỏi tìm kiếm.

## Rủi ro cần biết

Công cụ `tools/export_pages.py` ở kho riêng xóa toàn bộ `site/` rồi chép đè cả quy trình phát hành bằng một bản cũ. Chạy nó sẽ làm mất Wiki, Learn và mọi bước kiểm tra ở đây. Không chạy cho tới khi công cụ đó được cập nhật.

Hoàn thành cấu hình không có nghĩa là đã được Google lập chỉ mục, đạt thứ hạng hoặc được AI trích dẫn.
