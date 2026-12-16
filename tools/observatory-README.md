# Tản mạn / Observatory — Chuẩn kiến trúc & biên tập (2026-12-15)

Nguồn chuẩn: README-TAN-MAN-CARBOEVERA.md của Thọ + giao diện tham khảo
carboevera-observatory-vi.html, map vào kiến trúc site hiện hành
(3 theme Classic Blue/White/Dark, Inter, body 20.8px, khung 68%, VI/EN/FR).

## Vai trò
Kể chuyện để mở câu hỏi. Tản mạn không chứng minh khái niệm; Wiki định nghĩa,
Learn/Lab kiểm chứng. Duy vật biện chứng là phương pháp, không phải công thức
giải thích sẵn. Bốn lớp mọi bài: Quan sát → Diễn giải → Giải thích → Giới hạn.

## Kiến trúc registry (mở rộng nghìn–chục nghìn truyện)
- Source: `observatory_registry.py` (record + taxonomy + validate + shard)
  và `observatory_hub.py` (sinh hub + trang truyện) trong carboevera-build;
  bản sao chạy trong repo site tại `tools/observatory_registry.py`,
  `tools/observatory_hub.py`, áp cuối trong `tools/apply_knowledge_review.py`
  qua `publishing/observatory/` để workflow không ghi đè.
- Mỗi truyện 1 record: `id` OBS-000001 ổn định (không đổi khi sửa title/slug),
  `slug` story-001 (URL cũ giữ nguyên), `primary_domain` 1 trong 6
  (PERCEPTION/RELATIONSHIPS/CHANGE/VALUES/SYSTEMS/ACTION), `related_domains[]`,
  `themes[]`, `wiki_concepts[]` (ID CE-... thật), `planned_concepts[]`
  (chưa có bài Wiki — hiển thị ghi rõ, không link giả), `content_type`,
  `status` published/review/draft, `published`, `updated`, `reading_minutes`,
  `featured`, `i18n{lang:{title,summary,question,keywords,url}}`.
  Đa lĩnh vực bằng related_domains, không nhân bản nội dung.
- Public JSON: `/observatory/registry/manifest.json` + shard theo ngôn ngữ.
  Ngưỡng shard: ≤500 truyện 1 shard/ngôn ngữ; >500 chia theo domain;
  >5.000 chia domain thành chunk 1.000 record. Hub tải manifest trước,
  chỉ tải shard cần, render dần 12 card/lần (progressive loading),
  search không dấu trên trường `search` đã chuẩn hóa trong shard,
  filter domain/theme/concept, sort featured/newest/title, trạng thái trên URL.
- Fixture 10.000 record (local, không deploy): build+validate+shard 1,08s;
  VI 11 shard, shard lớn nhất 856KB, tổng 8,0MB — hub không tải toàn bộ
  một lần khi vượt ngưỡng domain.

## Thêm một truyện (từng bước)
1. Thêm 1 record vào `observatory_registry.py` (ID OBS tiếp theo, slug mới,
   domain chính + liên quan, themes, wiki_concepts thật, câu hỏi trung tâm).
2. Viết bài theo template 6 phần: Story → Question → Look Deeper (4 lớp) →
   Ideas & Evidence (link Wiki/Learn thật) → Boundary → Explore Further.
   Bài ngắn có thể rút gọn nhưng giữ Story + Question + Boundary.
3. Dịch VI/EN/FR tương đương, không trộn ngôn ngữ; thiếu bản dịch thì
   không khai báo i18n cho ngôn ngữ đó (hub hiện đúng số thật).
4. Chạy validate (unique ID/slug, domain/concept hợp lệ), sinh lại hub +
   trang + registry JSON + sitemap, kiểm link 0 hỏng, visual 3 theme + mobile.
5. Deploy vào `site/` + `publishing/observatory/`, kiểm live URL thật.

## Biên tập (tóm tắt README)
- Câu chuyện là điểm khởi đầu, không phải bằng chứng; không khái quát từ mẫu nhỏ,
  không biến tương quan thành nhân quả.
- Hài hước từ tình huống, không hời hợt, không chế giễu nhóm người/niềm tin.
- Không áp đặt đạo đức; xét điều kiện, nguồn lực, quyền lực, trách nhiệm.
- Lăng kính triết học/tôn giáo trình bày đúng bối cảnh, không đồng nhất
  truyền thống, không dùng tôn giáo/thành ngữ chứng minh mệnh đề khoa học.
- Hoàn thành khi: chuyện rõ, câu hỏi đáng nghĩ, phân tích theo điều kiện/
  mối liên hệ/quá trình, khẳng định có căn cứ, phân biệt sự kiện/diễn giải/
  giả thuyết/hư cấu, kết luận không rộng hơn bằng chứng.

## Hiện trạng migrate 2026-12-15
Registry hiện 8 truyện (2026-12-16): loạt May mắn – Xui xẻo bài 01
story-001 (Họa vô đơn chí), bài 02 story-002 (Tái ông thất mã, bác Viễn),
bài 03 an-unexpected-victory OBS-000026 (Chó ngáp phải ruồi); loạt
Tương đối – Tuyệt đối 5 bài OBS-000021–025. Thọ chốt xóa 18 truyện cũ
story-003–020 của chủ đề may mắn (2026-12-16) — không tái sinh:
build_records chỉ lấy story-001/002, apply_knowledge_review cắt
D["stories"][:2] (JSON giữ làm archive). Bài 04 May hơn khôn, bài 05
Ở hiền gặp lành viết tiếp sau.

## Hub shell dùng chung với Wiki (2026-12-15)
Hub theo đúng pattern Wiki: hero+popular → search & filters trên cùng
(gợi ý, domain/theme/concept/type/status, sort, reset, count, URL
state, `/` focus, không dấu) → grid card kiểu Wiki progressive 12 →
explore 6 domains click-to-filter → pathways truyện→Wiki→Learn →
recently updated. CSS/JS ở `hub_shell.py` dùng chung Wiki/Observatory.

## Story / explanation boundary + print PDF (2026-12-15)
Every article: Part I The Story (label + framed section, end-of-story
mark) -> clear divider -> Part II Explanation & Exploration below.
Explanation stays concise (core ideas only, roughly <=1.5-2x story
length excluding references). Common "Print / Download story PDF"
button on every story: print stylesheet prints Part I only (title,
story, end mark, CarboEvera source + URL + date), VI/EN/FR.

### MANDATORY RULE for every new Observatory story (Tho, 2026-12-15)
No exceptions. A new story missing any item is NOT up to standard and
must not publish:
1. Part I Story / Part II Explanation split with labels, framed story,
   end-of-story mark and a clear divider; never mix explanation into
   the story.
2. Concise explanation below: core ideas only, no rambling, at most
   ~1.5-2x the story length (references excluded).
3. Print / Download story-only PDF button with print stylesheet
   printing Part I only, in every language the story has.
Pre-publish checklist (all required): boundary visible on
desktop/mobile/3 themes; explanation length measured within limit,
Wiki/source links intact, 0 broken; test print/PDF contains story +
title + CarboEvera source/URL/date only, no overflow, diacritics OK.

## Cover image standard (2026-12-15)
A story may carry a cover image via the registry `image` field:
`{src, thumb, og, width, height, alt{vi,en,fr}, caption{vi,en,fr}}`,
files under `/observatory/assets/` (source in
`publishing/observatory/assets/`, applied last by the workflow).
Optimized WebP (~1024px wide) + 640px thumb + JPG for og:image.
Placement rule (Tho, 2026-12-15): the illustration sits INSIDE Part I
at the climax/turning point it depicts — put `[[OBS-IMAGE]]` on its
own line in the story markdown at that paragraph (generator renders
the figure with caption there, lazy-loaded; no marker = opening of
Part I as fallback). The same image is the hub/featured card cover
thumbnail, og:image/twitter card and Article schema image, and it
prints in place inside the story-only print/PDF. Alt text and
caption are required in every language the story has (validate
enforces this).
