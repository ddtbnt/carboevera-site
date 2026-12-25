# Biology QA Report — 2026-12-25

## Phạm vi đã triển khai
- Biology Home hai không gian; Learning overview; thư viện 18 chương (4 nhóm, tìm kiếm chương/chủ đề, lọc nhóm + L0–L5); 18 trang chương với danh sách chủ đề cũ, prev/next, liên kết Tree of Life.
- Tree of Life overview; Bacteria/Archaea/Eukaryota dùng chung template; sơ đồ cây hiển thị có zoom/reset; tìm kiếm tên khoa học/phổ thông/đồng nghĩa; 71 trang taxon; 3 trang loài mẫu (Escherichia coli, Sulfolobus acidocaldarius, Homo sapiens).
- Dữ liệu tách riêng: `publishing/biology/chapters.json`, `taxonomy.json`, `phylogeny.json`; bản public tại `/{vi,en,fr}/learn/biology/data/`.
- VI/EN/FR cùng cấu trúc; header/footer/theme hiện tại giữ nguyên (chỉ thay `<main>` + title/meta/canonical/hreflang).

## Kiểm tra đã chạy
- `python3 tools/apply_biology.py` (chạy 2 lần, idempotent): 18 chương, 71 taxa, 3 ngôn ngữ.
- `python3 tools/test_biology.py`: PASS — đúng 18 chương, mapping đủ 19 nhóm cũ, 347 chủ đề cũ × 3 ngôn ngữ giữ nguyên, route taxon/tree đủ, link nội bộ Biology resolve, mỗi trang mới 1 H1 + canonical đúng.
- Downstream pipeline thử local: `apply_design_v3.py` + `test_design_v3.py` PASS; `apply_seo.py` chạy được, sitemap learn cập nhật. `test_seo.py` còn 1 lỗi link ngoài phạm vi Biology (`/knowledge-review.css`, astronomy-library) do chưa chạy bước knowledge-review của pipeline đầy đủ; lỗi title taxon trùng 3 ngôn ngữ đã sửa bằng title kèm tên miền bản địa hóa.
- Ảnh kiểm tra desktop 1366 + mobile 390 (Chromium headless, bản local): Biology Home, thư viện 18 chương, Eukaryota.

## Giới hạn / chưa verify (trung thực)
- `source_taxon_id` từng taxon chưa verify với NCBI/LPSN/GTDB; nhiều taxon mới có mô tả khung + trạng thái, chưa có đặc điểm nhận diện/đại diện/ảnh có giấy phép.
- Cây hiển thị là topology trình bày: chưa có branch length/support value, chưa ghim phiên bản cây nguồn; polytomy = chưa giải quyết.
- Vị trí nhiều nhóm là provisional/disputed (ghi rõ trên trang), chưa phải kết luận khoa học chốt.
- Trang loài mới là mẫu registry, chưa có phân bố/hình thái/sinh thái đầy đủ.
- EN/FR chưa có người bản ngữ duyệt phần mới.
- Tìm kiếm hiện là client-side trên index nhúng (đủ cho 71 taxon/347 chủ đề); dữ liệu lớn hơn cần truy vấn phía máy chủ/lazy-load theo miền.
- Chưa kiểm tra trực tiếp trên production sau deploy trong báo cáo này (xem báo cáo bàn giao kèm URL/commit).
