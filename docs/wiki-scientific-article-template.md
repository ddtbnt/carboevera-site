# CarboEvera Scientific Wiki — Article Template & Checklist

Áp dụng **CarboEvera Scientific Knowledge Standard v1.0.0** (`docs/wiki-scientific-standard.md`, Thọ chốt 2026-12-17) cho bài Wiki khoa học **mới hoặc sửa sau này**. Không viết lại hàng loạt bài cũ.

## Governance metadata (lưu riêng, ngoài prose — §12.2)

```yaml
concept_id: "CE-<DOMAIN>-NNNNNN"
canonical_term: ""
aliases: []
language: "vi|en|fr"
domain: {primary: "", secondary: []}
concept_type: ""            # entity/material/structure/process/event/region/time-unit/system (§11.1)
epistemic_status: ""        # ESTABLISHED|WELL_SUPPORTED|SUPPORTED|PROVISIONAL|PROPOSED|DEBATED|HYPOTHESIS|SPECULATIVE|UNRESOLVED|REFUTED_OR_REJECTED (§4.1)
editorial_status: "draft"   # draft|researching|scientific-review|editorial-review|published|needs-update|archived (§4.2)
version: "1.0.0"
created_date: "YYYY-MM-DD"
last_reviewed_date: null
next_review_date: null
author: ""
scientific_reviewer: ""
source_snapshot: ""         # dataset/chart version + ngày xác minh
change_history: []
claim_evidence_ledger: []   # xem dưới
controversies: []           # xem dưới
```

Registry: `wiki_registry.py` xuất các trường này trong `governance{}` của mỗi record + `scientific_standard`, `article_components`, `governance_fields`, `claim_ledger_fields`, `controversy_fields` ở cấp JSON.

## 15 thành phần nội dung bắt buộc (§12.1)

1. **Original Definition** — định nghĩa CarboEvera độc lập, có phạm vi + giới hạn, phân biệt khái niệm kề.
2. **In Simple Words** — giải thích dễ hiểu, không bóp méo.
3. **Concept Analysis** — đặc tính bản chất, cấu trúc, tính chất, phân biệt.
4. **Scientific Perspective** — bằng chứng, phương pháp, cơ chế, mô hình được chấp nhận.
5. **Established Definitions** — định nghĩa chính thức/chuyên ngành liên quan.
6. **Historical Development** — phát hiện, thuật ngữ, tiến trình hiểu biết.
7. **Reality-Based Analysis** — điều kiện, quan hệ, vận động, biến đổi (khi liên quan; không thay cơ chế khoa học, §2.3).
8. **Philosophical & Cultural Perspectives** — tách rõ khỏi kết quả thực nghiệm.
9. **Synthesis & Critical Review** — so sánh giải thích, bằng chứng, giới hạn, phản biện.
10. **Examples & Counterexamples** — ví dụ đúng, nhầm lẫn thường gặp, giới hạn áp dụng.
11. **Open Questions** — chưa biết/yếu/tranh luận + bằng chứng nào sẽ giải quyết.
12. **Related Knowledge** — link khái niệm/domain/timeline/bài Wiki khác (quan hệ có kiểu, §13.2).
13. **References & Further Reading** — nguồn sơ cấp/chính thức/học thuật truy vết được.
14. **Discussion** — câu hỏi cụ thể, mời đóng góp dựa trên bằng chứng.
15. **Definition History** — thay đổi định nghĩa CarboEvera + lý do.

## Claim–evidence ledger (làm trước khi viết prose — §8)

| Claim ID | Claim | Evidence | Source | Limitations | Epistemic status |
|---|---|---|---|---|---|
| CLM-001 |  | observation/measurement/experiment/model… | nguồn chính xác | uncertainty + scope |  |

Mọi khẳng định quan trọng phải truy vết về ≥1 dòng ledger. Số liệu kèm value/unit/uncertainty/method/scope/source/version (§10.1).

## Controversy record (khi có tranh luận khoa học thật — §9.2)

```yaml
controversy_id: CE-DISC-000001
title: ""
topic_id: ""
question: ""                # chính xác điều gì còn tranh luận
scope: {geographic: "", temporal: ""}
positions:
  - {position_id: A, summary: "", proponents_or_sources: [], supporting_evidence: [], assumptions: [], limitations: []}
  - {position_id: B, summary: "", proponents_or_sources: [], supporting_evidence: [], assumptions: [], limitations: []}
current_assessment: {status: DEBATED, best_supported_interpretation: null, reason: "", confidence_or_uncertainty: ""}
resolution_requirements: [] # bằng chứng nào phân biệt được các diễn giải
last_reviewed: "YYYY-MM-DD"
```

Không tạo cân bằng giả; không giấu tranh luận thật; nêu diễn giải được hỗ trợ tốt nhất nếu có (§9.3).

## Nguồn quốc tế + khu vực (§6–§7)

- Chuẩn quốc tế cho danh pháp/phân loại chính thức (ICS/IUGS địa tầng, IAU thiên văn, WMO/IPCC khí hậu…).
- Viện/khảo sát khu vực cho bằng chứng địa phương (bản đồ, mặt cắt, mẫu, quan trắc) — gồm Trung Quốc, Nga, Ấn Độ, Brazil/Nam Mỹ, Nhật, Hàn, Đông Nam Á, châu Phi, Úc/NZ.
- Không độc tôn một nguồn/quốc gia; tìm hội tụ bằng chứng độc lập cho claim quan trọng.
- Wikipedia chỉ để khám phá thuật ngữ/nguồn, không bao giờ là bằng chứng duy nhất.
- Mỗi nguồn kiểm tra source fitness: chuyên môn, sơ cấp/tổng quan, phương pháp, ngày/version, scope, uncertainty, có thật sự đỡ câu văn không.

## AI authoring rules (§14)

Trước khi viết: đọc chuẩn này + bài Reality + chuẩn domain, kiểm tra bài hiện có/trùng lặp, tìm nguồn quốc tế + khu vực, dựng ledger.
Khi viết: thuật ngữ định nghĩa lần đầu, tách fact/diễn giải/giả thuyết/văn hóa, gắn nguồn đúng claim, nêu uncertainty/scope.
Cấm: bịa nguồn/DOI/URL/trích dẫn/số liệu; trình bày giá trị chưa xác minh như chính xác; cân bằng giả; giấu uncertainty; nhầm tương quan/thứ tự thời gian với nhân quả; nhầm mô hình/bản đồ/mô phỏng/minh họa với đối tượng; bịa cấp phân loại/ngày tháng; coi diễn giải triết học/văn hóa/tôn giáo là bằng chứng thực nghiệm.
Khi sửa bài: giữ bản cũ, ghi claim nào đổi + vì sao, cập nhật bài phụ thuộc, không lặng lẽ viết lại định nghĩa đã xác lập.

## Checklist trước khi publish (§15)

- [ ] Chủ thể rõ; định nghĩa gốc có bản chất + phạm vi; phân biệt khái niệm kề; không nhầm đối tượng với mô hình/phân loại; domain + concept type đúng.
- [ ] Claim quan trọng có nguồn truy vết; nguồn fit claim; fact ≠ diễn giải/giả thuyết; phương pháp/cơ chế đúng; uncertainty/giới hạn công bố; tranh luận công bằng, không cân bằng giả; số/đơn vị/ngày đã kiểm.
- [ ] Không trộn hệ phân loại; đơn vị thời gian ≠ đơn vị đá ≠ tuổi mẫu đo; formal/informal đúng; ranh giới địa lý nêu tiêu chí; bản đồ/ảnh có metadata; đã xét bằng chứng khu vực.
- [ ] URL nguồn mở được đúng tài liệu; tác giả/viện rõ; ngày/version ghi; nguồn đỡ đúng câu; kết luận quan trọng không dựa một nguồn thứ cấp.
- [ ] Đủ 15 thành phần; ngôn ngữ chính xác dễ hiểu; link bài liên quan; câu hỏi thảo luận cụ thể; version/review metadata đầy đủ.
- [ ] Tách đoạn/SEO (§21): không đoạn >450 ký tự, liệt kê thành list/table thật, 1 h1 đầu trang, h2 sec-1..15 + h3 có id, robots index,follow, description/og/twitter khớp bài, canonical + hreflang đủ, đã chạy wiki_seo_fix.py và kiểm DOM live; mọi mục `<li>` viết hoa chữ đầu (trừ pH/mRNA/e.g./i.e.); tên nước/tổ chức quốc tế lần đầu xuất hiện link Wikipedia tiếng Anh, mỗi thực thể 1 link/trang (wiki_entity_links.py).

Check tới hạn thất bại phải xử lý hoặc ghi rõ trước khi publish.

## Trình bày, tách đoạn và SEO (§21 — chốt 2026-12-17)

- Đoạn `<p>` ≤ ~330–450 ký tự; liệt kê ≥3 mục ngăn chấm phẩy → `<ul><li>` thật; so sánh/phân loại → `<table>` có `<th scope>`; cấm `<br>` giả đoạn, cấm đoạn dính cục.
- Đúng 1 `<h1>` và là heading đầu tiên; 15 thành phần `<h2 id="sec-1..15">`, mục con `<h3 id="slug">`; menu/drawer/lightbox không dùng heading giả.
- `robots index,follow`; meta description riêng 110–158 ký tự khớp og/twitter description; og:title/url/type/locale + twitter đồng bộ bài; og:image là ảnh đầu bài verified; canonical tự thân + hreflang vi/en/fr/x-default; JSON-LD khớp mã/tên/description.
- Sau generate chạy `tools/wiki_seo_fix.py`, kiểm DOM live rồi mới báo xong.
