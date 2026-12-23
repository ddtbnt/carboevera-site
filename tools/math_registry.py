# -*- coding: utf-8 -*-
"""CarboEvera Mathematics knowledge tree V2.5 registry (2026-12-15).

Source of truth for the tree Thọ supplied (13 chapters 00-12). The expert
file header says 138 topics; counting its own MATH_BRANCHES data gives 143
topics, and the site reports the real count. Adding detail later = update
one topic record here (status/article_url) + write the article; the tree,
hub counts, search and JSON update automatically. L0-L5 is hidden depth
metadata only, never displayed as a ladder.
"""
import json as _json
import os as _os
import re as _re
import unicodedata as _ud

CHAPTERS_VI = [{'code': '00', 'slug': 'lich-su-va-ban-chat-cua-toan-hoc', 'title': '00. LỊCH SỬ VÀ BẢN CHẤT CỦA TOÁN HỌC', 'badgeBg': 'bg-blue-50 text-blue-700 border-blue-200', 'topics': ['Toán học ra đời từ nhu cầu nào?', 'Lịch sử đếm và biểu diễn số', 'Các nền văn minh và sự phát triển toán học', 'Từ kinh nghiệm đến khái niệm trừu tượng', 'Từ trực giác đến định nghĩa và tiên đề', 'Từ phỏng đoán đến chứng minh', 'Toán học thuần túy và toán học ứng dụng']}, {'code': '01', 'slug': 'tu-duy-va-nen-tang-toan-hoc', 'title': '01. TƯ DUY VÀ NỀN TẢNG TOÁN HỌC', 'badgeBg': 'bg-violet-50 text-violet-700 border-violet-200', 'topics': ['Quan sát và nhận diện mẫu hình', 'Phân loại và sắp xếp', 'Quy luật và quan hệ', 'Tư duy logic', 'Suy luận quy nạp', 'Suy luận diễn dịch', 'Chứng minh và phản ví dụ', 'Ước lượng và kiểm tra', 'Tư duy trừu tượng', 'Mô hình hóa toán học']}, {'code': '02', 'slug': 'so-hoc-va-he-thong-so', 'title': '02. SỐ HỌC VÀ HỆ THỐNG SỐ', 'badgeBg': 'bg-emerald-50 text-emerald-700 border-emerald-200', 'topics': ['Đếm và số lượng', 'Số tự nhiên và số 0', 'Hệ ghi số và hệ cơ số', 'Giá trị hàng và vị trí', 'Số nguyên', 'Phân số', 'Số thập phân', 'Tỷ số, tỷ lệ và phần trăm', 'Số hữu tỷ', 'Số vô tỷ', 'Số thực', 'Số phức', 'Số nguyên tố và phân tích thừa số']}, {'code': '03', 'slug': 'cac-phep-toan-va-quan-he', 'title': '03. CÁC PHÉP TOÁN VÀ QUAN HỆ', 'badgeBg': 'bg-amber-50 text-amber-800 border-amber-200', 'topics': ['Phép cộng và phép trừ', 'Phép nhân và phép chia', 'Lũy thừa và căn', 'Thứ tự thực hiện phép toán', 'Tính chất giao hoán', 'Tính chất kết hợp', 'Tính chất phân phối', 'Ước và bội', 'Ước chung và bội chung', 'Tỷ lệ thuận và tỷ lệ nghịch', 'Các phép toán tổng quát']}, {'code': '04', 'slug': 'dai-so-va-cau-truc', 'title': '04. ĐẠI SỐ VÀ CẤU TRÚC', 'badgeBg': 'bg-sky-50 text-sky-700 border-sky-200', 'topics': ['Biến và biểu thức', 'Hằng số và tham số', 'Phương trình', 'Bất phương trình', 'Hệ phương trình', 'Đa thức và phân thức', 'Hàm số và đồ thị', 'Dãy số và chuỗi', 'Đại số tuyến tính', 'Ma trận và định thức', 'Nhóm, vành và trường', 'Cấu trúc đại số trừu tượng']}, {'code': '05', 'slug': 'hinh-hoc-va-khong-gian', 'title': '05. HÌNH HỌC VÀ KHÔNG GIAN', 'badgeBg': 'bg-indigo-50 text-indigo-700 border-indigo-200', 'topics': ['Điểm, đường thẳng và mặt phẳng', 'Góc và quan hệ song song', 'Đa giác và hình phẳng', 'Đường tròn và đường cong', 'Chu vi và diện tích', 'Hình khối và thể tích', 'Đối xứng và phép biến hình', 'Đồng dạng và bằng nhau', 'Định lý Pythagoras', 'Lượng giác', 'Hệ tọa độ và vector', 'Hình học giải tích', 'Hình học vi phân', 'Hình học tô pô', 'Hình học phi Euclid']}, {'code': '06', 'slug': 'do-luong-va-dinh-luong', 'title': '06. ĐO LƯỜNG VÀ ĐỊNH LƯỢNG', 'badgeBg': 'bg-teal-50 text-teal-700 border-teal-200', 'topics': ['Đại lượng và đơn vị', 'Độ dài và khoảng cách', 'Diện tích và thể tích', 'Khối lượng và mật độ', 'Thời gian và tốc độ', 'Nhiệt độ và năng lượng', 'Tỷ lệ và tỷ xích bản đồ', 'Sai số đo', 'Độ chính xác và độ phân giải', 'Phân tích thứ nguyên']}, {'code': '07', 'slug': 'giai-tich-va-toan-hoc-bien-thien', 'title': '07. GIẢI TÍCH VÀ TOÁN HỌC BIẾN THIÊN', 'badgeBg': 'bg-purple-50 text-purple-700 border-purple-200', 'topics': ['Đại lượng biến thiên', 'Giới hạn', 'Liên tục', 'Đạo hàm và tốc độ biến đổi', 'Tích phân và tích lũy', 'Tích phân nhiều biến', 'Chuỗi và khai triển', 'Phương trình vi phân', 'Tối ưu hóa', 'Hệ động lực và hỗn loạn']}, {'code': '08', 'slug': 'xac-suat-thong-ke-va-du-lieu', 'title': '08. XÁC SUẤT, THỐNG KÊ VÀ DỮ LIỆU', 'badgeBg': 'bg-cyan-50 text-cyan-700 border-cyan-200', 'topics': ['Thu thập và phân loại dữ liệu', 'Biểu đồ và trực quan hóa', 'Trung bình, trung vị và mốt', 'Phân tán và phân bố', 'Tổ hợp và đếm', 'Xác suất', 'Biến ngẫu nhiên', 'Thống kê suy luận', 'Tương quan và nhân quả', 'Ước lượng và khoảng tin cậy', 'Kiểm định giả thuyết', 'Mô hình rủi ro']}, {'code': '09', 'slug': 'toan-roi-rac-va-khoa-hoc-tinh-toan', 'title': '09. TOÁN RỜI RẠC VÀ KHOA HỌC TÍNH TOÁN', 'badgeBg': 'bg-fuchsia-50 text-fuchsia-700 border-fuchsia-200', 'topics': ['Logic toán học', 'Tập hợp và quan hệ', 'Tổ hợp', 'Lý thuyết đồ thị', 'Cây và mạng', 'Thuật toán', 'Độ phức tạp tính toán', 'Lý thuyết mã hóa', 'Lý thuyết thông tin', 'Tối ưu tổ hợp']}, {'code': '10', 'slug': 'toan-hoc-chuyen-sau', 'title': '10. TOÁN HỌC CHUYÊN SÂU', 'badgeBg': 'bg-emerald-50 text-emerald-700 border-emerald-200', 'topics': ['Lý thuyết số', 'Toán học rời rạc nâng cao', 'Giải tích thực và phức', 'Đại số trừu tượng', 'Tô pô học', 'Hình học đại số', 'Lý thuyết biểu diễn', 'Lý thuyết xác suất hiện đại', 'Toán tối ưu', 'Toán học tính toán', 'Lý thuyết trò chơi', 'Nền tảng và logic toán học']}, {'code': '11', 'slug': 'toan-hoc-trong-the-gioi-thuc', 'title': '11. TOÁN HỌC TRONG THẾ GIỚI THỰC', 'badgeBg': 'bg-orange-50 text-orange-700 border-orange-200', 'topics': ['Toán học trong vật lý', 'Toán học trong hóa học', 'Toán học trong sinh học', 'Toán học trong địa chất', 'Toán học trong khí hậu', 'Toán học trong thiên văn', 'Toán học trong địa lý và bản đồ', 'Toán học trong kỹ thuật', 'Toán học trong máy tính và AI', 'Toán học trong kinh tế và xã hội', 'Toán học trong đời sống']}, {'code': '12', 'slug': 'bien-gioi-toan-hoc-nhung-dieu-chua-biet', 'title': '12. BIÊN GIỚI TOÁN HỌC — NHỮNG ĐIỀU CHƯA BIẾT', 'badgeBg': 'bg-rose-50 text-rose-700 border-rose-200', 'topics': ['Bài toán mở dành cho người mới khám phá', 'Các phỏng đoán nổi tiếng', 'Những bài toán tồn tại hàng thế kỷ', '23 bài toán của Hilbert', '18 bài toán của Smale', 'Millennium Prize Problems', 'Các bài toán mở của thế kỷ XXI', 'Những bài toán mới xuất hiện từ AI và khoa học dữ liệu', 'Bài toán đã giải: hành trình và người giải', 'Thử thách nghiên cứu dành cho học sinh']}]

# Existing real article pages (old 4-chapter tree) mapped onto V2.5 topics.
# Old URLs stay live unchanged; the tree links to them.
ARTICLE_BY_CODE = {
    "06.02": "measuring-size-distance",
    "02.06": "numbers-fractions-decimals",
    "06.08": "units-measurement-error",
    "05.09": "triangles-pythagoras",
    "05.04": "circles-pi",
    "06.07": "maps-and-scale",
    "04.03": "linear-equations",
    "04.07": "functions-graphs",
    "02.08": "ratios-percentages",
    "08.06": "basic-probability",
    "08.03": "mean-spread-charts",
    "08.09": "judging-evidence-numbers",
}
# Featured sample lessons carried from the V2.5 file (origin/formula/example/quiz).
FEATURED = {"00.01", "05.09"}
# Interdisciplinary links: only pages that really exist on the site.
# Values are (kind, path_template) with {lang} filled per language.
RELATED_BY_CODE = {
    "01.04": [("wiki", "/{lang}/wiki/relative/"), ("wiki", "/{lang}/wiki/absolute/")],
    "01.07": [("wiki", "/{lang}/wiki/relative/")],
    "05.04": [("lab", "/{lang}/learn/wiki/keplers-laws/#kepler-lab")],
    "05.09": [("lab", "/{lang}/learn/wiki/keplers-laws/#kepler-lab")],
    "05.10": [("subject", "/{lang}/learn/astronomy/")],
    "06.01": [("subject", "/{lang}/learn/physics/01-03-units-and-the-si-system/")],
    "06.08": [("subject", "/{lang}/learn/physics/01-04-measurement-and-error/")],
    "06.10": [("subject", "/{lang}/learn/physics/01-10-dimensional-analysis/")],
    "07.04": [("subject", "/{lang}/learn/physics/")],
    "08.06": [("wiki", "/{lang}/wiki/good-luck/"), ("wiki", "/{lang}/wiki/bad-luck/")],
    "08.09": [("wiki", "/{lang}/wiki/good/"), ("wiki", "/{lang}/wiki/bad/")],
    "11.01": [("subject", "/{lang}/learn/physics/")],
    "11.02": [("subject", "/{lang}/learn/chemistry/")],
    "11.03": [("subject", "/{lang}/learn/biology/")],
    "11.04": [("subject", "/{lang}/learn/geography/")],
    "11.05": [("subject", "/{lang}/learn/geography/")],
    "11.06": [("subject", "/{lang}/learn/astronomy/"),
              ("lab", "/{lang}/learn/wiki/keplers-laws/#kepler-lab")],
    "11.07": [("subject", "/{lang}/learn/geography/")],
    "11.09": [("subject", "/{lang}/learn/physics/")],
}
RELATED_SUBJECTS = {
    "00": ["physics"], "01": ["physics"], "02": [], "03": [],
    "04": ["physics"], "05": ["astronomy", "physics"], "06": ["physics", "geography"],
    "07": ["physics", "astronomy"], "08": ["biology", "geography"],
    "09": ["physics"], "10": ["physics"], "11": ["physics", "chemistry", "biology", "geography", "astronomy"],
    "12": ["physics", "astronomy"],
}
_DEPTH = {"00": "L1", "01": "L1", "02": "L1", "03": "L1", "04": "L2", "05": "L2",
          "06": "L2", "07": "L3", "08": "L2", "09": "L3", "10": "L4",
          "11": "L2", "12": "L3"}

def _slugify(text):
    t = _ud.normalize("NFD", text.lower()).replace("đ", "d")
    t = "".join(c for c in t if _ud.category(c) != "Mn")
    return _re.sub(r"[^a-z0-9]+", "-", t).strip("-")

def _titles_i18n():
    path = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "math_titles_i18n.json")
    try:
        return _json.load(open(path, encoding="utf-8"))
    except Exception:
        return {"chapters": {}, "topics": {}}

def make_records():
    i18n = _titles_i18n()
    chapters, topics, n = [], [], 0
    for br in CHAPTERS_VI:
        code = br["code"]
        title_vi = _re.sub(r"^\d+\.\s*", "", br["title"])
        ch_i18n = i18n.get("chapters", {}).get(code, {})
        chapters.append({
            "code": code, "slug": br["slug"],
            "title": {"vi": title_vi, "en": ch_i18n.get("en", title_vi),
                      "fr": ch_i18n.get("fr", title_vi)},
            "topic_count": len(br["topics"]),
            "related_subjects": RELATED_SUBJECTS.get(code, []),
        })
        for i, name_vi in enumerate(br["topics"], 1):
            n += 1
            tcode = f"{code}.{i:02d}"
            t_i18n = i18n.get("topics", {}).get(tcode, {})
            article = ARTICLE_BY_CODE.get(tcode)
            topics.append({
                "id": f"CE-MATH-{n:06d}", "code": tcode, "chapter": code,
                "slug": article or _slugify(name_vi),
                "title": {"vi": t_i18n.get("vi", name_vi), "en": t_i18n.get("en", name_vi),
                          "fr": t_i18n.get("fr", name_vi)},
                "status": "published" if article else "framework",
                "featured": tcode in FEATURED,
                "depth_hidden": _DEPTH.get(code, "L2"),
                "article_url": ({lang: f"/{lang}/learn/math/{article}/"
                                 for lang in ("vi", "en", "fr")} if article else None),
                "related": [{"kind": k, "url": {lang: tpl.format(lang=lang)
                             for lang in ("vi", "en", "fr")}}
                            for k, tpl in RELATED_BY_CODE.get(tcode, [])],
                "related_subjects": RELATED_SUBJECTS.get(code, []),
                "keywords": [name_vi],
            })
    return chapters, topics

def registry_json(lang=None):
    chapters, topics = make_records()
    if lang:
        topics = [{**t, "title": t["title"][lang],
                   "article_url": (t["article_url"] or {}).get(lang),
                   "related": [{"kind": r["kind"], "url": r["url"][lang]}
                               for r in t["related"]]} for t in topics]
        chapters = [{**c, "title": c["title"][lang]} for c in chapters]
    return {"version": "2.5", "subject": "math", "language": lang or "vi+en+fr",
            "chapter_count": len(chapters), "topic_count": len(topics),
            "published_count": sum(1 for t in topics if t["status"] == "published"),
            "chapters": chapters, "topics": topics}
