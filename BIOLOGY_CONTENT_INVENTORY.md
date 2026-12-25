# BIOLOGY_CONTENT_INVENTORY.md

Ngày kiểm kê: 2026-12-25. Phạm vi: `site/{vi,en,fr}/learn/biology/` trên `origin/main` (3dac3c0).

## Hiện trạng

- vi: 347 trang chủ đề + 1 trang tổng quan; nhóm cũ 00–18: 00=15, 01=15, 02=16, 03=21, 04=21, 05=16, 06=19, 07=20, 08=22, 09=19, 10=15, 11=22, 12=21, 13=17, 14=20, 15=16, 16=19, 17=14, 18=19.
- en: 347 trang chủ đề + 1 trang tổng quan; nhóm cũ 00–18: 00=15, 01=15, 02=16, 03=21, 04=21, 05=16, 06=19, 07=20, 08=22, 09=19, 10=15, 11=22, 12=21, 13=17, 14=20, 15=16, 16=19, 17=14, 18=19.
- fr: 347 trang chủ đề + 1 trang tổng quan; nhóm cũ 00–18: 00=15, 01=15, 02=16, 03=21, 04=21, 05=16, 06=19, 07=20, 08=22, 09=19, 10=15, 11=22, 12=21, 13=17, 14=20, 15=16, 16=19, 17=14, 18=19.

- Ba ngôn ngữ có cùng 347 slug chủ đề; không phát hiện slug lệch giữa VI/EN/FR trong kiểm kê này.
- Trang tổng quan cũ gộp học tập + cây sự sống, ghi “19 chương / 347 chủ đề”, chưa có `/learning/`, `/lessons/`, `/tree-of-life/` riêng.
- Nội dung chủ đề cũ được GIỮ NGUYÊN URL và nội dung; đợt này không xóa, không đổi slug, không redirect chủ đề nào.

## Mapping 19 nhóm cũ → 18 chương mục tiêu

| Chương | Nhóm cũ | Chủ đề | URL chương mới |
|---|---|---:|---|
| BIO01 Bản chất, lịch sử và phương pháp sinh học | 00, 01 | 30 | `/vi/learn/biology/lessons/bio01/` |
| BIO02 Hóa sinh học | 02 | 16 | `/vi/learn/biology/lessons/bio02/` |
| BIO03 Sinh học tế bào | 03 | 21 | `/vi/learn/biology/lessons/bio03/` |
| BIO04 Di truyền học, sinh học phân tử và hệ gene | 04 | 21 | `/vi/learn/biology/lessons/bio04/` |
| BIO05 Sinh học phát triển và sinh sản | 05 | 16 | `/vi/learn/biology/lessons/bio05/` |
| BIO06 Giải phẫu học và sinh lý học | 06 | 19 | `/vi/learn/biology/lessons/bio06/` |
| BIO07 Sinh học thực vật | 07 | 20 | `/vi/learn/biology/lessons/bio07/` |
| BIO08 Sinh học động vật | 08 | 22 | `/vi/learn/biology/lessons/bio08/` |
| BIO09 Vi sinh vật học và sinh học virus | 09 | 19 | `/vi/learn/biology/lessons/bio09/` |
| BIO10 Nấm học | 10 | 15 | `/vi/learn/biology/lessons/bio10/` |
| BIO11 Sinh học tiến hóa và phát sinh chủng loại | 11 | 22 | `/vi/learn/biology/lessons/bio11/` |
| BIO12 Sinh thái học, đa dạng sinh học và bảo tồn | 12 | 21 | `/vi/learn/biology/lessons/bio12/` |
| BIO13 Sinh học biển và sinh học môi trường | 15 | 16 | `/vi/learn/biology/lessons/bio13/` |
| BIO14 Sinh học con người và sức khỏe | 13 | 17 | `/vi/learn/biology/lessons/bio14/` |
| BIO15 Công nghệ sinh học, tin sinh học và sinh học tổng hợp | 14 | 20 | `/vi/learn/biology/lessons/bio15/` |
| BIO16 Cổ sinh vật học và lịch sử sự sống | 16 | 19 | `/vi/learn/biology/lessons/bio16/` |
| BIO17 Nguồn gốc sự sống và sinh học vũ trụ | 17 | 14 | `/vi/learn/biology/lessons/bio17/` |
| BIO18 Biên giới sinh học và những câu hỏi chưa có lời giải | 18 | 19 | `/vi/learn/biology/lessons/bio18/` |

Ghi chú mapping không thẳng hàng: BIO13 (biển/môi trường) ← nhóm cũ 15; BIO14 (con người/sức khỏe) ← nhóm cũ 13; BIO15 (công nghệ sinh học) ← nhóm cũ 14. BIO01 gộp nhóm cũ 00 (lịch sử/bản chất) + 01 (nền tảng/phương pháp) — không xóa chương thứ 19, chỉ hợp nhất hai nhóm thành một chương theo brief.

## URL giữ / mới / redirect

- Giữ: `/vi|en|fr/learn/biology/` và toàn bộ 347×3 URL chủ đề `…/biology/{slug}/`.
- Mới: `…/biology/learning/`, `…/biology/lessons/`, `…/biology/lessons/bio01…bio18/`, `…/biology/tree-of-life/`, `…/tree-of-life/{bacteria,archaea,eukaryota}/`, trang taxon và 3 trang loài mẫu.
- Redirect: không cần ở đợt này vì không URL cũ nào bị đổi.

## Nội dung giữ / chuyển / biên tập / bổ sung

- Giữ nguyên: 347 chủ đề × 3 ngôn ngữ (nội dung, URL).
- Chuyển tổ chức: trang tổng quan cũ → Biology Home hai không gian; danh sách chương cũ → thư viện 18 chương.
- Cần biên tập tiếp: mô tả từng taxon (hiện nhiều taxon chỉ có mô tả khung + trạng thái), ảnh taxon/loài có giấy phép, nguồn ID từng taxon (NCBI/LPSN/GTDB) và phiên bản cây phát sinh đã ghim.
- Cần bổ sung: hồ sơ loài đầy đủ, taxon sâu hơn (họ/chi/loài), branch length/support value từ cây nguồn có phiên bản, tìm kiếm phía máy chủ khi dữ liệu lớn.

## Vấn đề cần xác nhận

- Vị trí nhiều nhóm Bacteria/Archaea/Eukaryota còn provisional/disputed trong dữ liệu; giao diện phải ghi rõ, không trình bày như kết luận chắc chắn.
- Ba thẻ Bacteria/Archaea/Eukaryota là lối vào điều hướng, không phải ba nhánh chị em ngang hàng; Eukaryota liên quan sâu với dòng Archaea (mô hình hai miền).
- Chưa có người bản ngữ duyệt EN/FR cho phần mới; chưa verify từng source_taxon_id.
