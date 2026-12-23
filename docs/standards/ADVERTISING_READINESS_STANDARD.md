# Chuẩn nội dung sẵn sàng cho quảng cáo

Tài liệu này giúp website đủ điều kiện xin AdSense sau này. **Quảng cáo đang tắt.** Bật quảng cáo là một quyết định riêng của tác giả, sau khi hoàn thành phần "Trước khi nộp đơn". Đạt chuẩn này không bảo đảm Google sẽ duyệt.

Quy định của Google dưới đây được đọc ngày 2026-12-23 và có thể thay đổi. Đọc lại trang gốc trước khi nộp đơn.

## Áp dụng ngay cho mọi bài mới

| Tiêu chí | Căn cứ |
|---|---|
| Nội dung nguyên bản, liên quan tới người đọc. Không chép, không xào lại bài của trang khác bằng cách thay từ. | [Kiểm tra trước khi đăng ký](https://support.google.com/adsense/answer/7299563?hl=en-GB), [Nội dung sao chép](https://support.google.com/publisherpolicies/answer/11190248?hl=en) |
| Bài có AI hỗ trợ phải được người đọc, kiểm chứng và sửa trước khi đăng. Ghi tên người duyệt trong pull request. | [Trang không có nội dung của nhà xuất bản](https://support.google.com/publisherpolicies/answer/11112688), [Dùng AI tạo sinh](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content?authuser=5) |
| Không tạo hàng loạt trang ít giá trị. Mỗi bài có phần giải thích, ví dụ hoặc góc nhìn mà bài khác trên website chưa có. | Như trên |
| Mỗi bài học và bài Wiki có ít nhất 300 từ tiếng Anh hoặc Pháp, 400 tiếng tiếng Việt. Không viết kéo dài cho đủ số. | Mức riêng của CarboEvera. Google không công bố con số |
| Trang "sắp có", đang xây hoặc chỉ có một câu mẫu: để `noindex`, không bao giờ đặt quảng cáo. | [Trang không có nội dung của nhà xuất bản](https://support.google.com/publisherpolicies/answer/11112688) |
| Hình, nhạc, video và chữ trích dẫn phải có quyền sử dụng, kể cả quyền dùng cho mục đích thương mại. Ghi nguồn và giấy phép. | Trang có quảng cáo có thể bị coi là sử dụng thương mại |
| Truyện và bài học hợp với trẻ em: không bạo lực rùng rợn, không nội dung người lớn, không chỉ dẫn nguy hiểm. | Website viết cho gia đình |
| Không kêu gọi bấm quảng cáo, kể cả "hãy ủng hộ chúng tôi". Không tự bấm, không thưởng cho việc bấm, không mua lượt truy cập. | [Chính sách chương trình AdSense](https://support.google.com/adsense/answer/48182?hl=en) |
| Bài mới viết bằng tiếng Việt, Anh hoặc Pháp. Ba ngôn ngữ này AdSense đều hỗ trợ. Thêm ngôn ngữ khác thì kiểm tra danh sách trước. | [Ngôn ngữ được hỗ trợ](https://support.google.com/adsense/answer/9727?hl=en) |

## Trang nào có thể có quảng cáo

| Loại trang | Quảng cáo sau này |
|---|---|
| Bài Wiki, bài Observatory, bài học đủ dài | Có thể, sau khi tác giả duyệt |
| Chương truyện trên web | Chỉ ở cuối chương, không chen giữa truyện |
| Sách, bản tải về | Không, theo Hiến chương doanh thu |
| Trang chủ, danh mục, mục lục quyển và Saga | Không, vì chủ yếu để điều hướng |
| Trò chơi | Không ở giai đoạn đầu, vì ít chữ và dễ bấm nhầm |
| Trang tải app, góp ý, cảm ơn, báo lỗi, thống kê | Không |
| Trang `noindex` | Không |

Chạy `python3 tools/ad_readiness.py --list` sau khi dựng website để xem trang nào còn quá ngắn và trang nào đang hứa không quảng cáo.

## Khi đặt quảng cáo

Căn cứ: [Vị trí đặt quảng cáo](https://support.google.com/adsense/answer/1346295?hl=en).

- Ghi nhãn "Quảng cáo", "Advertisements" hoặc "Publicités". Không đặt dưới tiêu đề như "Liên kết hữu ích".
- Tách rõ khỏi nút tải, nút chơi, menu, mục lục và nút chuyển trang. Không trang trí nội dung cho giống quảng cáo.
- Nếu sau này đặt gần khung trò chơi, cách ít nhất 150 điểm ảnh, xa hơn với trò chơi bấm nhanh.
- Không tự làm mới quảng cáo, không bắt xem trước khi đọc, chơi hoặc tải.
- Không hiện trong chế độ tập trung.
- Giữ sẵn chỗ để trang không nhảy khi quảng cáo tải. CLS vẫn phải ≤ 0,1.
- Nội dung luôn nhiều hơn quảng cáo trên mỗi trang.

## Trẻ em và quyền riêng tư

- Website viết cho gia đình có trẻ em, nên gắn thẻ xử lý dành cho trẻ em cho toàn bộ website, không chỉ từng bài. Khi đó Google tắt quảng cáo dựa trên sở thích. Google nói rõ công cụ này [không thay thế nghĩa vụ pháp lý](https://support.google.com/adsense/answer/3248194?hl=en) của chủ website.
- Hiến chương doanh thu cấm quảng cáo cá nhân hóa nhắm tới trẻ em. Quy định này đứng trên mọi tối ưu doanh thu.
- Trang quyền riêng tư phải nói rõ bên thứ ba, gồm cả Google, dùng cookie để phân phối quảng cáo, và cách người đọc từ chối. Xem [Nội dung bắt buộc](https://support.google.com/adsense/answer/1348695?hl=en-GB).
- Người đọc ở châu Âu, Anh và Thụy Sĩ: muốn chạy quảng cáo cá nhân hóa phải dùng [công cụ xin đồng ý được Google chứng nhận](https://support.google.com/adsense/answer/13554116?hl=en). CarboEvera không cá nhân hóa, nhưng vẫn phải kiểm tra yêu cầu về cookie ở từng nước.

## Trước khi nộp đơn

- [ ] Các bài học đang mở cho Google đã đủ dài, hoặc tạm để `noindex`.
- [ ] Có trang Quyền riêng tư, Điều khoản và Liên hệ ở cả ba ngôn ngữ, có liên kết ở chân trang.
- [ ] Tác giả đã quyết định về lời hứa "không quảng cáo" trên website. Sửa lời hứa và báo cho người đọc trước, rồi mới bật quảng cáo.
- [ ] Quyền sử dụng hình nhân vật và hình minh họa đã được ghi nhận.
- [ ] Có mã nhà xuất bản thật và tệp `ads.txt` ở tên miền gốc. Không tạo mã giả.
- [ ] Đã cài thẻ dành cho trẻ em và kiểm tra trên trang thật.
- [ ] Đã rà soát pháp lý về trẻ em, cookie và thuế ở các thị trường chính.
- [ ] Đo lại tốc độ và độ ổn định của trang khi có quảng cáo.
- [ ] Tác giả phê duyệt bằng văn bản.
