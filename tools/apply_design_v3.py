#!/usr/bin/env python3
"""CarboEvera Global Design System & Learning Academy Transformation V3.0.

Deploy-stage transform, in the same pattern as apply_library.py and
apply_learning_hub.py: site/ is generated, so V3 is applied to the generated
pages in the Pages workflow instead of editing thousands of HTML files.

What it does, and only this:
  * copies publishing/design-v3/{design-v3.css,design-v3.js} to
    site/design-v3/ and links them on every page that has the global header;
  * exactly two themes, Light and Dark (legacy blue -> Dark, white -> Light;
    reader fields and all progress keys are preserved);
  * replaces the global header + mobile drawer with exactly three primary
    categories (Read / Learn / Discovery) and full-width mega-menus driven
    by publishing/design-v3/navigation.json; About/Community live in the
    footer; creates the localized Simulations landing pages from real
    published simulations;
  * reconstructs the three homepages and the three Academy pages
    (/{en,fr,vi}/learn/) around their existing content, which is kept
    verbatim below / inside the new structure — nothing is compressed away;
  * generates a per-language search index from real page titles/descriptions.

URLs, game logic, reading/learning progress, statistics, analytics and
canonical/hreflang metadata are not touched. Idempotent: a second run
rebuilds the same pages from the marked V3 regions.
"""
from __future__ import annotations

import argparse
import json
import re
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "vi", "fr")
ASSETS = ROOT / "publishing" / "design-v3"

# Centralized navigation configuration (owner spec 2026-12-25): exactly
# three primary categories, mega-menu intro + three columns, footer groups
# and the Simulations landing page. No menu URLs live elsewhere.
NAVCFG = json.loads((ASSETS / "navigation.json").read_text(encoding="utf-8"))
ICONS = {
    "book": '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l3 3M15 15l3 3M18 6l-3 3M9 15l-3 3"/><circle cx="12" cy="12" r="2.5"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15 9-2 5-4 1 2-5z"/>',
    "path": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8 16c5-1 3-7 8-8"/>',
    "ladder": '<path d="M7 3v18M17 3v18M7 8h10M7 13h10M7 18h10"/>',
    "sprout": '<path d="M12 21v-8"/><path d="M12 13C12 9 9 6 5 6c0 4 3 7 7 7zM12 11c0-4 3-7 7-7 0 4-3 7-7 7z"/>',
    "sigma": '<path d="M18 5H8l6 7-6 7h10"/>',
    "atom": '<circle cx="12" cy="12" r="1.6"/><ellipse cx="12" cy="12" rx="9" ry="4"/><ellipse cx="12" cy="12" rx="9" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="4" transform="rotate(120 12 12)"/>',
    "flask": '<path d="M10 3h4M11 3v6l-5 9a2 2 0 0 0 2 3h8a2 2 0 0 0 2-3l-5-9V3"/><path d="M8 15h8"/>',
    "orbit": '<circle cx="12" cy="12" r="3"/><ellipse cx="12" cy="12" rx="10" ry="4.5" transform="rotate(-18 12 12)"/><circle cx="20" cy="8" r="1.4"/>',
    "leaf": '<path d="M5 19C5 10 11 4 20 4c0 9-6 15-15 15z"/><path d="M5 19c3-6 7-10 12-12"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
    "code": '<path d="m8 7-5 5 5 5M16 7l5 5-5 5"/>',
    "language": '<path d="M4 6h9M8 4v2c0 4-2 7-5 9M6 9c1 3 4 6 7 7"/><path d="m13 20 4-9 4 9M14.5 16h5"/>',
    "network": '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="8" r="2.5"/><circle cx="10" cy="18" r="2.5"/><path d="M8 7l7.5.7M7 8.5l2 7M16 10l-4 6"/>',
    "sliders": '<path d="M5 7h9M18 7h1M5 12h3M12 12h7M5 17h11M20 17h-1"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="17" r="2"/>',
    "game": '<path d="M7 8h10a5 5 0 0 1 5 5c0 2-1.5 3.5-3.5 3.5-1.2 0-2-.6-2.8-1.5H8.3C7.5 15.9 6.7 16.5 5.5 16.5 3.5 16.5 2 15 2 13a5 5 0 0 1 5-5z"/><path d="M7 11v4M5 13h4"/><circle cx="16.5" cy="11.5" r=".8"/><circle cx="19" cy="14" r=".8"/>',
    "grid": '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    "nodes": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M10.5 7 6.5 16M13.5 7l4 9M7.5 18h9"/>',
    "feather": '<path d="M20 4c-6 0-12 5-13 12l-2 4 4-2C16 17 20 11 20 4z"/><path d="M7 17c3-5 7-9 11-11"/>',
    "shield": '<path d="M12 3 5 6v5c0 5 3 8 7 10 4-2 7-5 7-10V6z"/><path d="m9 12 2 2 4-4"/>',
}
ACTIVE_PREFIX = {
    "read": ("read/", "ages/", "sagas/", "preface/"),
    "learn": ("learn/",),
    "discovery": ("simulations/", "adventure/", "apps/", "wiki/", "observatory/"),
}

COPY = {
    "en": {
        "groups": {"read": "Read", "learn": "Learn", "discovery": "Discovery"},
        "home": "Home", "home_d": "Start with Carbo and the Child of Stars",
        "preface": "Preface", "preface_d": "A small story in an infinite universe — read first",
        "about": "About CarboEvera", "about_d": "The vision, the philosophy and the people",
        "journey": "My Journey", "journey_d": "Your reading and learning progress on this device",
        "read": "Reading room", "read_d": "Scroll, book and comic modes, resume where you left off",
        "book1": "Book 1 · Before Earth", "book1_d": "The first book of the ten-book library",
        "academy": "Learning Academy", "academy_d": "Paths, subjects and laboratories for every age",
        "paths": "Learning paths", "paths_d": "Six stages from age 3 to research",
        "roadmap": "Roadmaps L0–L7", "roadmap_d": "Depth ladders from first contact to inquiry",
        "little": "Little Explorers", "little_d": "Touch, listen and play with a parent",
        "languages": "Languages", "languages_d": "Words, symbols and clear concepts",
        "wiki": "Encyclopedia", "wiki_d": "Connected knowledge, concept by concept",
        "observatory": "Observatory", "observatory_d": "Short stories to think with",
        "explore_subjects": "Explore across subjects", "explore_subjects_d": "Big questions, many disciplines",
        "directory": "Subject directory", "directory_d": "Every subject, its status and page count",
        "play": "Play & Discover", "play_d": "Eleven science games through the ages of Earth",
        "apps": "Apps", "apps_d": "CarboEvera, Games and EveraOffice editions",
        "feedback": "Reader feedback", "feedback_d": "Tell us what to build next",
        "search": "Search", "search_label": "Search CarboEvera", "search_hint": "Type to search titles and descriptions.",
        "search_empty": "No matching page yet. Try another word.", "results": "result(s)",
        "theme": "Theme", "light": "Light", "dark": "Dark", "language": "Language",
        "menu": "Menu", "open_menu": "Open menu", "close": "Close", "main_nav": "Main",
        "home_eyebrow": "CarboEvera · The Child of Stars",
        "home_h1": "One story. A whole universe to understand.",
        "home_lead": "Follow Carbo through 4.54 billion years of Earth history, then keep going: "
                     "science you can explore, games you can play, and knowledge that connects.",
        "home_cta_read": "Start reading", "home_cta_learn": "Enter the Academy",
        "stats": [("10", "books · 30 sagas"), ("4.54", "billion years of Earth"),
                  ("11", "science games"), ("3", "languages · EN · VI · FR")],
        "ways_h": "Choose your way in",
        "ways_lead": "Every door leads to the same universe. Pick the one that fits today — "
                     "your progress is kept on this device.",
        "ways": [("read", "Read the story", "Ten books from before Earth to humanity and beyond, "
                  "with a reading room that remembers your place.", "{l}/read/", "Open the reading room"),
                 ("learn", "Learn with Carbo", "Six age-guided stages, subject trees and laboratories "
                  "from first questions to research depth (L0–L7).", "{l}/learn/", "Open the Academy"),
                 ("discovery", "Play & Discover", "Eleven gentle science games: fly, drop, sling, defend "
                  "and build through the ages of Earth.", "{l}/adventure/", "Play the games"),
                 ("discovery", "Explore knowledge", "The encyclopedia and the observatory connect "
                  "concepts, stories and evidence across subjects.", "{l}/wiki/", "Open the encyclopedia")],
        "legacy_home": "Everything that was here before is still here, unchanged, below.",
        "academy_eyebrow": "CarboEvera Learning Academy",
        "academy_h1": "From curiosity to discovery",
        "academy_lead": "Explore the world. Build knowledge. Learn to think. Create the future. "
                        "Age is guidance, never a lock — depth runs from L0 to L7 at your own pace.",
        "academy_cta_paths": "See the learning paths", "academy_cta_dir": "Browse subjects",
        "s1_h": "Learning Journeys", "s1_lead": "Six stages from first questions to independent research. "
                "Age is guidance, never a lock; depth runs from L0 to L7 at your own pace.",
        "journey_progress": "Journey progress", "journey_reset": "Reset", "journey_done": "Mark stage complete",
        "age": "Ages", "levels": "Depth", "start_here": "Start here", "themes": "Themes", "outcomes": "Outcomes",
        "s2_h": "Explore Subjects", "s2_lead": "Every subject in the registry with its real status "
                "and published page count. Search or filter — planned subjects are labelled, never disguised.",
        "circle_center": "Learn", "circle_hint": "Hover, tap or focus a circle — click to open its pathway.",
        "s3_h": "3 · Subject Directory", "s3_lead": "Every subject in the registry with its real status "
                "and published page count. Search or filter — planned subjects are labelled, never disguised.",
        "dir_search": "Search subjects", "dir_status": "Status", "all": "All",
        "active": "Active", "framework": "Framework", "planned": "Planned",
        "pages": "published pages", "open_subject": "Open subject", "related": "Connects with",
        "s4_h": "4 · How Learning Works", "s4_lead": "Every topic, at every depth from L0 to L7, moves "
                "through the same honest cycle.",
        "method": [("Understand", "Meet the idea in plain words first: what it is, why it matters, "
                    "and what is fact, model, hypothesis or story."),
                   ("Explore", "Touch it: a laboratory, a game, a map or an observation you can repeat "
                    "and vary one thing at a time."),
                   ("Connect", "Link it to other subjects and to Carbo's story, so one idea lights up many."),
                   ("Apply", "Use it: answer a wonder question, build a model, or explain it to someone else.")],
        "ladder_h": "Depth ladder L0–L7",
        "s5_h": "5 · Start Your Journey", "s5_lead": "Pick an age, a subject or a question — the first "
                "step is small on purpose. Your recent learning is remembered on this device.",
        "start_cards": [("Ages 3–8, with a parent", "Touch-and-listen play, colours, counting and first "
                         "thinking games. No reading needed.", "{l}/learn/little/", "Little Explorers"),
                        ("A subject you love", "Mathematics, physics, chemistry, astronomy, biology, "
                         "geography, computer science and languages.", "{l}/learn/#subject-directory", "Subject directory"),
                        ("The long road L0–L7", "See the whole ladder before you climb: roadmaps for "
                         "mathematics, language and computer science.", "{l}/learn/roadmap/", "Learning roadmaps")],
    },
    "vi": {
        "groups": {"read": "Đọc", "learn": "Học", "discovery": "Khám phá"},
        "home": "Trang chủ", "home_d": "Bắt đầu cùng Carbo và Đứa trẻ của những vì sao",
        "preface": "Lời tựa", "preface_d": "Một câu chuyện nhỏ trong vũ trụ vô hạn — đọc trước tiên",
        "about": "Về CarboEvera", "about_d": "Tầm nhìn, triết lý và con người",
        "journey": "Hành trình của tôi", "journey_d": "Tiến trình đọc và học trên thiết bị này",
        "read": "Phòng đọc", "read_d": "Chế độ cuộn, sách và truyện tranh, đọc tiếp chỗ đang dở",
        "book1": "Quyển 1 · Trước Trái Đất", "book1_d": "Quyển đầu tiên trong thư viện mười quyển",
        "academy": "Học viện", "academy_d": "Lộ trình, môn học và phòng thí nghiệm cho mọi lứa tuổi",
        "paths": "Lộ trình học", "paths_d": "Sáu giai đoạn từ 3 tuổi tới nghiên cứu",
        "roadmap": "Lộ trình L0–L7", "roadmap_d": "Bậc thang độ sâu từ tiếp xúc đầu tiên tới tìm tòi",
        "little": "Bé khám phá", "little_d": "Chạm, nghe và chơi cùng bố mẹ",
        "languages": "Ngôn ngữ", "languages_d": "Từ ngữ, ký hiệu và khái niệm rõ ràng",
        "wiki": "Bách khoa", "wiki_d": "Tri thức liên kết, từng khái niệm một",
        "observatory": "Đài quan sát", "observatory_d": "Những câu chuyện ngắn để suy ngẫm",
        "explore_subjects": "Khám phá liên môn", "explore_subjects_d": "Câu hỏi lớn, nhiều ngành khoa học",
        "directory": "Danh mục môn học", "directory_d": "Mọi môn học, trạng thái và số trang thật",
        "play": "Chơi & Khám phá", "play_d": "Mười một trò chơi khoa học qua các thời đại Trái Đất",
        "apps": "Ứng dụng", "apps_d": "Các bản CarboEvera, Games và EveraOffice",
        "feedback": "Góp ý độc giả", "feedback_d": "Hãy cho chúng tôi biết nên làm gì tiếp",
        "search": "Tìm kiếm", "search_label": "Tìm trong CarboEvera", "search_hint": "Gõ để tìm theo tiêu đề và mô tả.",
        "search_empty": "Chưa có trang phù hợp. Hãy thử từ khác.", "results": "kết quả",
        "theme": "Giao diện", "light": "Sáng", "dark": "Tối", "language": "Ngôn ngữ",
        "menu": "Menu", "open_menu": "Mở menu", "close": "Đóng", "main_nav": "Chính",
        "home_eyebrow": "CarboEvera · Đứa trẻ của những vì sao",
        "home_h1": "Một câu chuyện. Cả vũ trụ để hiểu.",
        "home_lead": "Theo Carbo qua 4,54 tỷ năm lịch sử Trái Đất, rồi đi tiếp: khoa học để khám phá, "
                     "trò chơi để trải nghiệm, và tri thức nối liền nhau.",
        "home_cta_read": "Bắt đầu đọc", "home_cta_learn": "Vào Học viện",
        "stats": [("10", "quyển · 30 hồi"), ("4,54", "tỷ năm Trái Đất"),
                  ("11", "trò chơi khoa học"), ("3", "ngôn ngữ · EN · VI · FR")],
        "ways_h": "Chọn lối vào của bạn",
        "ways_lead": "Mọi cánh cửa đều dẫn tới cùng một vũ trụ. Chọn cánh cửa hợp với hôm nay — "
                     "tiến trình được giữ trên thiết bị này.",
        "ways": [("read", "Đọc câu chuyện", "Mười quyển từ trước Trái Đất tới nhân loại và xa hơn, "
                  "với phòng đọc nhớ chỗ bạn đang đọc.", "{l}/read/", "Mở phòng đọc"),
                 ("learn", "Học cùng Carbo", "Sáu giai đoạn theo tuổi, cây môn học và phòng thí nghiệm "
                  "từ câu hỏi đầu tiên tới độ sâu nghiên cứu (L0–L7).", "{l}/learn/", "Mở Học viện"),
                 ("discovery", "Chơi & Khám phá", "Mười một trò chơi khoa học nhẹ nhàng: bay, rơi, ném, "
                  "phòng thủ và xây dựng qua các thời đại.", "{l}/adventure/", "Chơi ngay"),
                 ("discovery", "Khám phá tri thức", "Bách khoa và đài quan sát nối khái niệm, câu chuyện "
                  "và bằng chứng giữa các môn.", "{l}/wiki/", "Mở bách khoa")],
        "legacy_home": "Mọi nội dung trước đây vẫn còn nguyên, không đổi, ở phía dưới.",
        "academy_eyebrow": "Học viện CarboEvera",
        "academy_h1": "Từ tò mò tới khám phá",
        "academy_lead": "Khám phá thế giới. Xây dựng tri thức. Học cách tư duy. Kiến tạo tương lai. "
                        "Tuổi là gợi ý, không phải giới hạn — độ sâu L0 tới L7 theo nhịp của bạn.",
        "academy_cta_paths": "Xem lộ trình học", "academy_cta_dir": "Xem môn học",
        "s1_h": "Hành trình học tập", "s1_lead": "Sáu giai đoạn từ câu hỏi đầu tiên tới nghiên cứu độc lập. "
                "Tuổi là gợi ý, không phải giới hạn; độ sâu L0 tới L7 theo nhịp của bạn.",
        "journey_progress": "Tiến trình hành trình", "journey_reset": "Đặt lại", "journey_done": "Đánh dấu hoàn thành giai đoạn",
        "age": "Tuổi", "levels": "Độ sâu", "start_here": "Bắt đầu tại đây", "themes": "Chủ đề", "outcomes": "Kết quả",
        "s2_h": "Khám phá môn học", "s2_lead": "Mọi môn trong sổ đăng ký với trạng thái và số trang "
                "đã xuất bản thật. Tìm hoặc lọc — môn đang lên kế hoạch được ghi rõ, không che giấu.",
        "circle_center": "Học tập", "circle_hint": "Di chuột, chạm hoặc chọn một vòng tròn — bấm để mở lộ trình môn học.",
        "s3_h": "3 · Danh mục môn học", "s3_lead": "Mọi môn trong sổ đăng ký với trạng thái và số trang "
                "đã xuất bản thật. Tìm hoặc lọc — môn đang lên kế hoạch được ghi rõ, không che giấu.",
        "dir_search": "Tìm môn học", "dir_status": "Trạng thái", "all": "Tất cả",
        "active": "Đang hoạt động", "framework": "Khung", "planned": "Đang lên kế hoạch",
        "pages": "trang đã xuất bản", "open_subject": "Mở môn học", "related": "Liên kết với",
        "s4_h": "4 · Cách học vận hành", "s4_lead": "Mọi chủ đề, ở mọi độ sâu từ L0 tới L7, đều đi qua "
                "cùng một vòng trung thực.",
        "method": [("Hiểu", "Gặp ý tưởng bằng lời giản dị trước: nó là gì, vì sao quan trọng, và đâu là "
                    "sự kiện, mô hình, giả thuyết hay câu chuyện."),
                   ("Khám phá", "Chạm vào nó: một phòng thí nghiệm, trò chơi, bản đồ hay quan sát bạn có "
                    "thể lặp lại và thay đổi từng yếu tố."),
                   ("Kết nối", "Nối nó với môn khác và với câu chuyện của Carbo, để một ý tưởng thắp sáng nhiều ý."),
                   ("Vận dụng", "Dùng nó: trả lời câu hỏi tò mò, xây mô hình, hoặc giải thích cho người khác.")],
        "ladder_h": "Bậc thang độ sâu L0–L7",
        "s5_h": "5 · Bắt đầu hành trình", "s5_lead": "Chọn một độ tuổi, một môn học hay một câu hỏi — "
                "bước đầu tiên cố ý thật nhỏ. Việc học gần đây được nhớ trên thiết bị này.",
        "start_cards": [("3–8 tuổi, cùng bố mẹ", "Chạm-nghe-chơi, màu sắc, đếm số và trò tư duy đầu tiên. "
                         "Không cần biết đọc.", "{l}/learn/little/", "Bé khám phá"),
                        ("Một môn bạn yêu thích", "Toán, vật lý, hóa học, thiên văn, sinh học, địa lý, "
                         "khoa học máy tính và ngôn ngữ.", "{l}/learn/#subject-directory", "Danh mục môn học"),
                        ("Con đường dài L0–L7", "Nhìn toàn bộ bậc thang trước khi leo: lộ trình toán, "
                         "ngôn ngữ và khoa học máy tính.", "{l}/learn/roadmap/", "Lộ trình học")],
    },
    "fr": {
        "groups": {"read": "Lire", "learn": "Apprendre", "discovery": "Découverte"},
        "home": "Accueil", "home_d": "Commencer avec Carbo et l'Enfant des étoiles",
        "preface": "Préface", "preface_d": "Une petite histoire dans un univers infini — à lire d'abord",
        "about": "À propos de CarboEvera", "about_d": "La vision, la philosophie et les personnes",
        "journey": "Mon parcours", "journey_d": "Votre progression de lecture et d'apprentissage sur cet appareil",
        "read": "Salle de lecture", "read_d": "Modes défilement, livre et bande dessinée, reprise où vous étiez",
        "book1": "Livre 1 · Avant la Terre", "book1_d": "Le premier livre de la bibliothèque en dix livres",
        "academy": "Académie", "academy_d": "Parcours, matières et laboratoires pour tous les âges",
        "paths": "Parcours d'apprentissage", "paths_d": "Six étapes de 3 ans à la recherche",
        "roadmap": "Feuilles de route L0–L7", "roadmap_d": "Échelles de profondeur, du premier contact à l'enquête",
        "little": "Petits explorateurs", "little_d": "Toucher, écouter et jouer avec un parent",
        "languages": "Langues", "languages_d": "Mots, symboles et notions claires",
        "wiki": "Encyclopédie", "wiki_d": "Des savoirs reliés, notion par notion",
        "observatory": "Observatoire", "observatory_d": "De courtes histoires pour réfléchir",
        "explore_subjects": "Explorer entre matières", "explore_subjects_d": "De grandes questions, plusieurs disciplines",
        "directory": "Annuaire des matières", "directory_d": "Chaque matière, son statut et son nombre de pages",
        "play": "Jouer et découvrir", "play_d": "Onze jeux de science à travers les âges de la Terre",
        "apps": "Applications", "apps_d": "Les éditions CarboEvera, Games et EveraOffice",
        "feedback": "Avis des lecteurs", "feedback_d": "Dites-nous quoi construire ensuite",
        "search": "Rechercher", "search_label": "Rechercher dans CarboEvera",
        "search_hint": "Tapez pour chercher dans les titres et descriptions.",
        "search_empty": "Aucune page correspondante. Essayez un autre mot.", "results": "résultat(s)",
        "theme": "Thème", "light": "Clair", "dark": "Sombre", "language": "Langue",
        "menu": "Menu", "open_menu": "Ouvrir le menu", "close": "Fermer", "main_nav": "Principal",
        "home_eyebrow": "CarboEvera · L'Enfant des étoiles",
        "home_h1": "Une histoire. Tout un univers à comprendre.",
        "home_lead": "Suivez Carbo à travers 4,54 milliards d'années d'histoire de la Terre, puis "
                     "continuez : une science à explorer, des jeux à jouer, des savoirs reliés.",
        "home_cta_read": "Commencer à lire", "home_cta_learn": "Entrer dans l'Académie",
        "stats": [("10", "livres · 30 sagas"), ("4,54", "milliards d'années de Terre"),
                  ("11", "jeux de science"), ("3", "langues · EN · VI · FR")],
        "ways_h": "Choisissez votre entrée",
        "ways_lead": "Chaque porte mène au même univers. Choisissez celle d'aujourd'hui — "
                     "votre progression reste sur cet appareil.",
        "ways": [("read", "Lire l'histoire", "Dix livres d'avant la Terre à l'humanité et au-delà, "
                  "avec une salle de lecture qui retient votre place.", "{l}/read/", "Ouvrir la salle de lecture"),
                 ("learn", "Apprendre avec Carbo", "Six étapes guidées par l'âge, des arbres de matières "
                  "et des laboratoires, des premières questions à la recherche (L0–L7).", "{l}/learn/", "Ouvrir l'Académie"),
                 ("discovery", "Jouer et découvrir", "Onze jeux de science doux : voler, tomber, lancer, "
                  "défendre et construire à travers les âges.", "{l}/adventure/", "Jouer"),
                 ("discovery", "Explorer les savoirs", "L'encyclopédie et l'observatoire relient notions, "
                  "histoires et preuves entre matières.", "{l}/wiki/", "Ouvrir l'encyclopédie")],
        "legacy_home": "Tout ce qui était ici avant y est toujours, inchangé, ci-dessous.",
        "academy_eyebrow": "Académie CarboEvera",
        "academy_h1": "De la curiosité à la découverte",
        "academy_lead": "Explorer le monde. Construire des savoirs. Apprendre à penser. Créer l'avenir. "
                        "L'âge guide, il ne limite pas — la profondeur va de L0 à L7 à votre rythme.",
        "academy_cta_paths": "Voir les parcours", "academy_cta_dir": "Parcourir les matières",
        "s1_h": "Parcours d’apprentissage", "s1_lead": "Six étapes, des premières questions à la recherche autonome. "
                "L’âge guide, il ne limite pas ; la profondeur va de L0 à L7 à votre rythme.",
        "journey_progress": "Progression du parcours", "journey_reset": "Réinitialiser", "journey_done": "Marquer l’étape comme terminée",
        "age": "Âges", "levels": "Profondeur", "start_here": "Commencer ici", "themes": "Thèmes", "outcomes": "Résultats",
        "s2_h": "Explorer les matières", "s2_lead": "Chaque matière du registre avec son statut réel "
                "et son nombre de pages publiées. Recherchez ou filtrez — les matières prévues sont étiquetées.",
        "circle_center": "Apprendre", "circle_hint": "Survolez, touchez ou sélectionnez un cercle — cliquez pour ouvrir son parcours.",
        "s3_h": "3 · Annuaire des matières", "s3_lead": "Chaque matière du registre avec son statut réel "
                "et son nombre de pages publiées. Recherchez ou filtrez — les matières prévues sont étiquetées.",
        "dir_search": "Rechercher une matière", "dir_status": "Statut", "all": "Toutes",
        "active": "Active", "framework": "Cadre", "planned": "Prévue",
        "pages": "pages publiées", "open_subject": "Ouvrir la matière", "related": "Reliée à",
        "s4_h": "4 · Comment on apprend", "s4_lead": "Chaque sujet, à chaque profondeur de L0 à L7, "
                "suit le même cycle honnête.",
        "method": [("Comprendre", "Rencontrer l'idée en mots simples d'abord : ce qu'elle est, pourquoi "
                    "elle compte, et ce qui est fait, modèle, hypothèse ou histoire."),
                   ("Explorer", "La toucher : un laboratoire, un jeu, une carte ou une observation à "
                    "répéter en variant une chose à la fois."),
                   ("Relier", "La relier aux autres matières et à l'histoire de Carbo, pour qu'une idée en éclaire beaucoup."),
                   ("Appliquer", "L'utiliser : répondre à une question, construire un modèle, ou l'expliquer à quelqu'un.")],
        "ladder_h": "Échelle de profondeur L0–L7",
        "s5_h": "5 · Commencer le voyage", "s5_lead": "Choisissez un âge, une matière ou une question — "
                "le premier pas est volontairement petit. Votre apprentissage récent reste sur cet appareil.",
        "start_cards": [("3–8 ans, avec un parent", "Toucher-écouter-jouer, couleurs, comptage et premiers "
                         "jeux de pensée. Sans lecture.", "{l}/learn/little/", "Petits explorateurs"),
                        ("Une matière aimée", "Mathématiques, physique, chimie, astronomie, biologie, "
                         "géographie, informatique et langues.", "{l}/learn/#subject-directory", "Annuaire des matières"),
                        ("La longue route L0–L7", "Voir toute l'échelle avant de monter : feuilles de route "
                         "en mathématiques, langue et informatique.", "{l}/learn/roadmap/", "Feuilles de route")],
    },
}
LANG_NAMES = {"en": "English (US)", "vi": "Tiếng Việt", "fr": "Français"}
THEME_INIT = ("<script>/* V3: exactly Light/Dark; blue->dark, white->light */"
              "(function(){try{var p=JSON.parse(localStorage.getItem('carboevera.preferences.v2')||'null');"
              "var t=p&&p.theme;if(!t){var l=JSON.parse(localStorage.getItem('ce-prefs')||'{}');t=l.theme;}"
              "var r=(t==='light'||t==='white'||t==='paper'||t==='sepia')?'light':'dark';"
              "document.documentElement.dataset.theme=r;document.documentElement.dataset.themePref=r;}"
              "catch(e){document.documentElement.dataset.theme='dark';}})();</script>")


def route_exists(site: Path, route: str) -> bool:
    path = route.split("#", 1)[0].strip("/")
    if path.endswith(".html"):
        return (site / path).is_file()
    return (site / path / "index.html").is_file() if path else (site / "index.html").is_file()


def href(site: Path, template: str, lang: str) -> str:
    if template.startswith("/"):
        route = template.lstrip("/")
        assert route_exists(site, route), f"V3 nav route does not exist: /{route}"
        return template
    route = template.format(l=lang) if "{l}" in template else f"{lang}/{template}"
    assert route_exists(site, route), f"V3 nav route does not exist: /{route}"
    return "/" + route


def lang_href(site: Path, page_rel: str, target: str) -> str:
    """Same route in the target language when it exists, else its home."""
    parts = page_rel.split("/")
    if parts and parts[0] in LANGS:
        candidate = "/".join([target] + parts[1:-1]) + "/"
        if route_exists(site, candidate):
            return "/" + candidate
    if page_rel.startswith("adventure/"):
        candidate = f"{target}/adventure/"
        if route_exists(site, candidate):
            return "/" + candidate
    return f"/{target}/"


def icon_svg(name: str) -> str:
    return (f'<svg class="ce-v3-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


def menu_item_html(site: Path, lang: str, item: dict) -> str:
    featured = " is-featured" if item.get("featured") else ""
    return (f'<a class="ce-v3-mitem{featured}" data-ce-menu-item="{E(item["id"])}" '
            f'href="{href(site, item["route"], lang)}">{icon_svg(item["icon"])}'
            f'<span><b>{E(item["title"][lang])}</b>'
            f'<small>{E(item["description"][lang])}</small></span></a>')


def footer_html(site: Path, lang: str) -> str:
    groups = []
    for group in NAVCFG["footer"]:
        links = "".join(
            f'<a href="{href(site, item["route"], lang)}">{E(item["title"][lang])}</a>'
            for item in group["items"])
        groups.append(f'<nav class="ce-v3-foot-group" data-ce-footer-group="{E(group["id"])}" '
                      f'aria-label="{E(group["heading"][lang])}">'
                      f'<h2>{E(group["heading"][lang])}</h2>{links}</nav>')
    return (f'<!--ce-v3:footer--><footer class="ce-v3-footer"><div class="ce-v3-wrap ce-v3-foot-grid">'
            f'<div class="ce-v3-foot-brand"><a class="ce-v3-logo" href="/{lang}/">Carbo<span>Evera</span></a>'
            f'<p>Science is the foundation. Curiosity is the journey.</p></div>'
            f'{"".join(groups)}</div></footer><!--/ce-v3:footer-->')


def header_html(site: Path, lang: str, page_rel: str) -> str:
    c = COPY[lang]
    rel = page_rel[len(lang) + 1:] if page_rel.startswith(lang + "/") else page_rel
    groups = []
    drawer = []
    for menu in NAVCFG["menus"]:
        key = menu["id"]
        label = menu["label"][lang]
        active = any(rel.startswith(prefix) for prefix in ACTIVE_PREFIX[key])
        columns = "".join(
            f'<div class="ce-v3-mcol" data-ce-menu-column="{index}">'
            + "".join(menu_item_html(site, lang, item) for item in column) + "</div>"
            for index, column in enumerate(menu["columns"], start=1))
        intro = menu["intro"]
        groups.append(
            f'<div class="ce-v3-group{" is-active" if active else ""}" data-ce-primary="{key}">'
            f'<a class="ce-v3-primary" href="{href(site, menu["route"], lang)}">{E(label)}</a>'
            f'<button type="button" class="ce-v3-chevron" aria-haspopup="true" '
            f'aria-expanded="false" aria-controls="ceMega-{key}" '
            f'aria-label="{E(label)}"><span aria-hidden="true">▾</span></button>'
            f'<div class="ce-v3-mega" id="ceMega-{key}" role="menu" aria-label="{E(label)}">'
            f'<div class="ce-v3-mega-inner"><div class="ce-v3-mega-intro"><p class="ce-v3-eyebrow">{E(label)}</p>'
            f'<h2>{E(intro["heading"][lang])}</h2><p>{E(intro["description"][lang])}</p>'
            f'<p class="ce-v3-mega-support">{E(intro["supporting"][lang])}</p></div>'
            f'<div class="ce-v3-mega-grid">{columns}</div></div></div></div>')
        drawer_links = "".join(
            f'<a href="{href(site, item["route"], lang)}">{icon_svg(item["icon"])}'
            f'<span><b>{E(item["title"][lang])}</b>'
            f'<small>{E(item["description"][lang])}</small></span></a>'
            for column in menu["columns"] for item in column)
        drawer.append(f'<details data-ce-primary="{key}"{" open" if active else ""}>'
                      f'<summary>{E(label)}</summary>'
                      f'<nav aria-label="{E(label)}">{drawer_links}</nav></details>')
    lang_links = "".join(
        f'<a href="{lang_href(site, page_rel, other)}" hreflang="{other}" data-ce-lang="{other}"'
        f'{" aria-current=\"true\"" if other == lang else ""}><b>{E(LANG_NAMES[other])}</b></a>'
        for other in LANGS)
    return (
        f'<!--ce-v3:header--><header class="site ce-v3-header"><div class="ce-v3-nav">'
        f'<a class="ce-v3-logo" href="/{lang}/">Carbo<span>Evera</span></a>'
        f'<nav class="ce-v3-groups" aria-label="{E(c["main_nav"])}">{"".join(groups)}</nav>'
        f'<div class="ce-v3-tools">'
        f'<button type="button" class="ce-v3-iconbtn" data-ce-search-open aria-label="{E(c["search_label"])}">'
        f'<svg class="ce-v3-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg><span>{E(c["search"])}</span></button>'
        f'<button type="button" class="ce-v3-iconbtn" data-ce-theme-toggle aria-pressed="true" '
        f'aria-label="{E(c["theme"])}" data-label-light="{E(c["light"])}" data-label-dark="{E(c["dark"])}">'
        f'<svg class="ce-v3-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M20 13.5A8.5 8.5 0 1 1 10.5 4a7 7 0 0 0 9.5 9.5z"/></svg><span data-ce-theme-label>{E(c["dark"])}</span></button>'
        f'<div class="ce-v3-langwrap"><button type="button" class="ce-v3-iconbtn" aria-haspopup="true" '
        f'aria-expanded="false" aria-label="{E(c["language"])}">{lang.upper()} <span aria-hidden="true">▾</span></button>'
        f'<div class="ce-v3-menu ce-v3-langmenu" role="menu" aria-label="{E(c["language"])}">{lang_links}</div></div>'
        f'<button type="button" class="ce-v3-iconbtn ce-v3-burger" data-ce-drawer-open '
        f'aria-label="{E(c["open_menu"])}" aria-expanded="false"><span aria-hidden="true">☰</span></button>'
        f'</div></div></header>'
        f'<div class="ce-v3-scrim" id="ceV3Scrim"></div>'
        f'<aside class="ce-v3-drawer" id="ceV3Drawer" aria-hidden="true" aria-label="{E(c["menu"])}">'
        f'<button type="button" class="ce-v3-iconbtn ce-v3-close" data-ce-drawer-close '
        f'aria-label="{E(c["close"])}">✕</button><h2>CarboEvera</h2>{"".join(drawer)}</aside>'
        f'<div class="ce-v3-search" id="ceV3Search" role="dialog" aria-modal="true" aria-hidden="true" '
        f'aria-label="{E(c["search_label"])}" data-hint="{E(c["search_hint"])}" '
        f'data-empty="{E(c["search_empty"])}" data-results="{E(c["results"])}">'
        f'<div class="ce-v3-search-box"><label for="ceV3SearchInput">{E(c["search_label"])}</label>'
        f'<input id="ceV3SearchInput" type="search" autocomplete="off" placeholder="{E(c["search"])}…">'
        f'<p class="ce-v3-search-status" id="ceV3SearchStatus" role="status"></p>'
        f'<ul class="ce-v3-results" id="ceV3SearchResults"></ul>'
        f'<button type="button" class="ce-v3-btn" data-ce-search-close>{E(c["close"])}</button>'
        f'</div></div><!--/ce-v3:header-->')

def demote_h1(html: str) -> str:
    html = re.sub(r"<h1(\s[^>]*)?>", r"<h2\1>", html)
    return html.replace("</h1>", "</h2>")


def home_block(site: Path, lang: str) -> str:
    c = COPY[lang]
    stats = "".join(f'<div class="ce-v3-stat"><b>{E(n)}</b><span>{E(label)}</span></div>'
                    for n, label in c["stats"])
    ways = "".join(
        f'<article class="ce-v3-card"><p class="ce-v3-meta">{E(c["groups"][group])}</p>'
        f'<h3>{E(title)}</h3><p>{E(desc)}</p>'
        f'<a class="ce-v3-go" href="{href(site, route, lang)}">{E(go)} →</a></article>'
        for group, title, desc, route, go in c["ways"])
    return (
        f'<!--ce-v3:home--><section class="ce-v3-hero"><div class="ce-v3-wrap">'
        f'<p class="ce-v3-eyebrow">{E(c["home_eyebrow"])}</p><h1>{E(c["home_h1"])}</h1>'
        f'<p class="ce-v3-lead">{E(c["home_lead"])}</p><div class="ce-v3-ctas">'
        f'<a class="ce-v3-btn ce-v3-btn-main" href="{href(site, "{l}/preface/", lang)}">{E(c["home_cta_read"])}</a>'
        f'<a class="ce-v3-btn" href="{href(site, "{l}/learn/", lang)}">{E(c["home_cta_learn"])}</a></div>'
        f'<div class="ce-v3-stats">{stats}</div></div></section>'
        f'<section class="ce-v3-section"><div class="ce-v3-wrap">'
        f'<h2 class="ce-v3-sec-h">{E(c["ways_h"])}</h2><p class="ce-v3-sec-lead">{E(c["ways_lead"])}</p>'
        f'<div class="ce-v3-grid">{ways}</div>'
        f'<p class="ce-v3-legacy-note">{E(c["legacy_home"])}</p></div></section><!--/ce-v3:home-->')


def academy_block(site: Path, lang: str, legacy_main: str = "") -> str:
    """Learn page: exactly two frames — Learning Journeys tree + Explore Subjects.

    The legacy hub main is intentionally not re-rendered (owner decision
    2026-12-25: no extra sections). Stage/subject content comes from the
    same registries, routes and progress key (ce-learn-v1) are preserved.
    """
    c = COPY[lang]
    cfg = json.loads((ROOT / "publishing" / "learning-hub.json").read_text(encoding="utf-8"))
    stages_data = json.loads((ROOT / "publishing" / "learn" / "stages.v1.json").read_text(encoding="utf-8"))
    stage_by_journey = {s["journey_id"]: s for s in stages_data["stages"]}
    tree_nodes = []
    for index, journey in enumerate(cfg["journeys"], start=1):
        stage = stage_by_journey[journey["id"]]
        text = cfg["strings"][lang]["journey"][journey["id"]]
        themes = "".join(f"<li>{E(t)}</li>" for t in stage["themes"][lang])
        outcomes = "".join(f"<li>{E(o)}</li>" for o in stage["outcomes"][lang])
        side = "is-left" if index % 2 else "is-right"
        tree_nodes.append(
            f'<li class="ce-v3-tree-node {side}" data-ce-stage="{E(journey["id"])}">'
            f'<span class="ce-v3-tree-dot" aria-hidden="true"><b>{index:02d}</b></span>'
            f'<article class="ce-v3-card ce-v3-tree-card">'
            f'<p class="ce-v3-meta">{E(c["age"])} {E(stage["age_range"])} · '
            f'{E(c["levels"])} {"–".join(journey["levels"])}</p>'
            f'<h3>{E(journey["icon"])} {E(text["title"])}</h3><p>{E(text["desc"])}</p>'
            f'<p class="ce-v3-meta">{E(c["themes"])}</p><ul class="ce-v3-pills">{themes}</ul>'
            f'<p class="ce-v3-meta">{E(c["outcomes"])}</p><ul>{outcomes}</ul>'
            f'<div class="ce-v3-tree-actions">'
            f'<label class="ce-v3-tree-check"><input type="checkbox" data-ce-stage-check '
            f'value="{E(journey["id"])}"> {E(c["journey_done"])}</label>'
            f'<a class="ce-v3-go" href="{href(site, "{l}/" + journey["start"], lang)}">{E(c["start_here"])} →</a>'
            f'</div></article></li>')
    subject_cards = []
    subject_info = {}
    for disc in stages_data["disciplines"]:
        slug = disc["slug"]
        route = disc.get("route") or f"learn/{slug}/"
        pages = len(list((site / lang / "learn" / slug).rglob("index.html"))) \
            if (site / lang / "learn" / slug).is_dir() else 0
        status = disc["status"] if pages > 1 else ("framework" if pages == 1 else disc["status"])
        related = ", ".join(
            next((d["name"][lang] for d in stages_data["disciplines"]
                  if d["discipline_id"] == rid), rid)
            for rid in disc.get("related_disciplines", [])[:4])
        levels = " ".join(disc.get("available_stages", []))
        search_text = " ".join([disc["name"][lang], slug, status, levels])
        subject_info[slug] = (disc, status, pages, related)
        subject_cards.append(
            f'<article class="ce-v3-card" data-ce-subject data-status="{E(status)}" '
            f'data-levels="{E(levels)}" data-search="{E(search_text)}">'
            f'<p class="ce-v3-meta">{E(c[status])} · {pages} {E(c["pages"])}</p>'
            f'<h3>{E(disc["icon"])} {E(disc["name"][lang])}</h3>'
            f'<p>{E(c["related"])}: {E(related)}</p>'
            f'<a class="ce-v3-go" href="{href(site, "{l}/" + route, lang)}">{E(c["open_subject"])} →</a></article>')

    # Restored 2026-12-25: the nine-subject circle (Little Explorers + the
    # eight registry disciplines) lives inside Explore Subjects, above the
    # directory/filter. Single click/tap opens the pathway; hover/focus
    # previews purpose + status in the centre.
    circle_nodes_data = [("little", "🧸", "#F59E0B", "learn/little/", c["little"], c["little_d"])]
    circle_colors = {"math": "#2563EB", "physics": "#7C3AED", "chemistry": "#059669",
                     "astronomy": "#0EA5E9", "biology": "#16A34A", "geography": "#D97706",
                     "computer-science": "#DB2777", "languages": "#0891B2"}
    circle_routes = {"computer-science": "learn/computer-science/",
                     "languages": "learn/roadmap/#ladder-language"}
    for disc in stages_data["disciplines"]:
        slug = disc["slug"]
        _d, status, pages, related = subject_info[slug]
        info = f'{c[status]} · {pages} {c["pages"]} · {c["related"]}: {related}'
        circle_nodes_data.append((slug, disc["icon"], circle_colors[slug],
                                  circle_routes.get(slug, disc.get("route") or f"learn/{slug}/"),
                                  disc["name"][lang], info))
    assert len(circle_nodes_data) == 9, len(circle_nodes_data)
    circle_nodes = "".join(
        f'<a class="ce-v3-snode n{i}" style="--c:{color}" data-ce-circle-node="{E(slug)}" '
        f'href="{href(site, "{l}/" + route, lang)}" title="{E(label)} — {E(info)}" '
        f'aria-label="{E(label)} — {E(info)}" data-ce-circle-label="{E(label)}" '
        f'data-ce-circle-info="{E(info)}">'
        f'<span class="ce-v3-sico" aria-hidden="true">{icon}</span><b>{E(label)}</b></a>'
        for i, (slug, icon, color, route, label, info) in enumerate(circle_nodes_data))
    subject_circle = (
        f'<div class="ce-v3-subject-circle" data-ce-subject-circle role="group" '
        f'aria-label="{E(c["s2_h"])}: 9">'
        f'<div class="ce-v3-circle-ring" aria-hidden="true"></div>'
        f'<div class="ce-v3-circle-center" aria-live="polite">'
        f'<span aria-hidden="true">🌏</span><b id="ceCircleTitle">{E(c["circle_center"])}</b>'
        f'<small id="ceCircleInfo">{E(c["circle_hint"])}</small></div>'
        f'{circle_nodes}</div>')
    return (
        f'<!--ce-v3:academy-->'
        f'<section class="ce-v3-section ce-v3-learn-frame" id="learning-journeys">'
        f'<span id="learning-paths" class="ce-v3-anchor"></span><div class="ce-v3-wrap">'
        f'<h1 class="ce-v3-sec-h">{E(c["s1_h"])}</h1><p class="ce-v3-sec-lead">{E(c["s1_lead"])}</p>'
        f'<div class="ce-v3-tree-progress"><span>{E(c["journey_progress"])}</span>'
        f'<span class="ce-v3-tree-bar" role="progressbar" aria-label="{E(c["journey_progress"])}" '
        f'aria-valuemin="0" aria-valuemax="6" aria-valuenow="0" id="ceJourneyBar">'
        f'<span id="ceJourneyFill"></span></span>'
        f'<b id="ceJourneyCount">0/6</b>'
        f'<button type="button" class="ce-v3-tree-reset" id="ceJourneyReset">{E(c["journey_reset"])}</button></div>'
        f'<ol class="ce-v3-tree" id="ceJourneyTree">{"".join(tree_nodes)}</ol>'
        f'</div></section>'
        f'<section class="ce-v3-section ce-v3-learn-frame" id="explore-subjects">'
        f'<span id="subject-directory" class="ce-v3-anchor"></span><div class="ce-v3-wrap">'
        f'<h2 class="ce-v3-sec-h">{E(c["s2_h"])}</h2><p class="ce-v3-sec-lead">{E(c["s2_lead"])}</p>'
        f'{subject_circle}'
        f'<form class="ce-v3-filters" role="search" onsubmit="return false">'
        f'<label>{E(c["dir_search"])}<input id="ceDirSearch" type="search" autocomplete="off"></label>'
        f'<label>{E(c["dir_status"])}<select id="ceDirStatus">'
        f'<option value="all">{E(c["all"])}</option><option value="active">{E(c["active"])}</option>'
        f'<option value="framework">{E(c["framework"])}</option><option value="planned">{E(c["planned"])}</option>'
        f'</select></label><p class="ce-v3-meta" id="ceDirCount" role="status"></p></form>'
        f'<div class="ce-v3-grid">{"".join(subject_cards)}</div></div></section>'
        f'<!--/ce-v3:academy-->')


def transform_page(site: Path, path: Path, page: str) -> str:
    rel = path.relative_to(site).as_posix()
    lang = rel.split("/")[0] if rel.split("/")[0] in LANGS else "en"
    # Assets + theme normalizer, once.
    page = re.sub(r"<!--ce-v3:assets-->.*?<!--/ce-v3:assets-->", "", page, flags=re.S)
    assets = ('<!--ce-v3:assets--><link rel="stylesheet" href="/design-v3/design-v3.css?v=20261225-megafull1">'
              + THEME_INIT + '<!--/ce-v3:assets-->')
    assert "</head>" in page, rel
    page = page.replace("</head>", assets + "</head>", 1)
    page = re.sub(r'<script src="/design-v3/design-v3\.js[^"]*"[^>]*></script>', "", page)
    assert "</body>" in page, rel
    page = page.replace("</body>", '<script src="/design-v3/design-v3.js?v=20261225-megafull1" defer></script></body>', 1)
    # Header + drawer replacement (marked region on re-runs).
    header = header_html(site, lang, rel)
    if "<!--ce-v3:header-->" in page:
        page = re.sub(r"<!--ce-v3:header-->.*?<!--/ce-v3:header-->",
                      lambda _m: header, page, count=1, flags=re.S)
    else:
        pattern = re.compile(
            r'<header class="site">.*?</header>'
            r'(?:\s*<div class="scrim" id="scrim"></div>\s*<aside class="drawer" id="drawer".*?</aside>)?',
            re.S)
        page, count = pattern.subn(lambda _m: header, page, count=1)
        assert count == 1, f"global header not found: {rel}"
    # About/Community/Resources footer replaces the legacy footer.
    footer = footer_html(site, lang)
    if "<!--ce-v3:footer-->" in page:
        page = re.sub(r"<!--ce-v3:footer-->.*?<!--/ce-v3:footer-->",
                      lambda _m: footer, page, count=1, flags=re.S)
    elif re.search(r"<footer\b.*?</footer>", page, re.S):
        page = re.sub(r"<footer\b.*?</footer>", lambda _m: footer, page, count=1, flags=re.S)
    else:
        page = page.replace("</body>", footer + "</body>", 1)
    # Games landing keeps every published game reachable with real links
    # (the Discovery mega-menu lists categories only, per owner spec).
    if rel in {f"{l}/adventure/index.html" for l in LANGS} | {"adventure/index.html"}:
        links = "".join(
            f'<a class="ce-v3-mitem" data-ce-game-link="{E(g["slug"])}" '
            f'href="{href(site, "/adventure/games/" + g["slug"] + "/", lang)}">'
            f'{icon_svg("game")}<span><b>{E(g["title"][lang])}</b></span></a>'
            for g in NAVCFG["games"])
        section = (f'<!--ce-v3:games--><section class="ce-v3-section"><div class="ce-v3-wrap">'
                   f'<h2 class="ce-v3-sec-h">{E(NAVCFG["games_heading"][lang])}</h2>'
                   f'<div class="ce-v3-mega-grid">{links}</div></div></section><!--/ce-v3:games-->')
        if "<!--ce-v3:games-->" in page:
            page = re.sub(r"<!--ce-v3:games-->.*?<!--/ce-v3:games-->",
                          lambda _m: section, page, count=1, flags=re.S)
        else:
            page = page.replace("<!--ce-v3:footer-->", section + "<!--ce-v3:footer-->", 1)
    # Legacy theme controls elsewhere (settings panels) map to the two themes.
    page = page.replace('data-set-theme="blue"', 'data-set-theme="dark"')
    page = page.replace('data-set-theme="white"', 'data-set-theme="light"')
    page = page.replace('data-theme-opt="blue"', 'data-theme-opt="dark"')
    page = page.replace('data-theme-opt="white"', 'data-theme-opt="light"')
    # Homepage reconstruction around the existing content.
    if rel in {f"{l}/index.html" for l in LANGS}:
        if "<!--ce-v3:home-->" in page:
            page = re.sub(r"<!--ce-v3:home-->.*?<!--/ce-v3:home-->",
                          lambda _m: home_block(site, lang), page, count=1, flags=re.S)
        else:
            main_open = re.search(r"<main\b[^>]*>", page)
            assert main_open, rel
            rest = demote_h1(page[main_open.end():])
            page = page[:main_open.end()] + home_block(site, lang) + rest
    # Academy reconstruction; the supplied hub main is kept verbatim inside.
    if rel in {f"{l}/learn/index.html" for l in LANGS}:
        if "<!--ce-v3:academy-->" in page:
            page = re.sub(r"<!--ce-v3:academy-->.*?<!--/ce-v3:academy-->",
                          lambda _m: academy_block(site, lang),
                          page, count=1, flags=re.S)
        else:
            first = re.search(r"<main\b[^>]*>", page)
            last_close = page.rfind("</main>")
            assert first and last_close > first.end(), rel
            legacy_main = demote_h1(page[first.end():last_close])
            page = (page[:first.end()] + academy_block(site, lang)
                    + page[last_close:])
    return page


def patch_reader_js(site: Path) -> None:
    path = site / "reader.js"
    if not path.is_file():
        return
    js = path.read_text(encoding="utf-8")
    replacements = [
        ("var THEMES=['blue','white','dark'];", "var THEMES=['light','dark'];"),
        ("theme:'blue'", "theme:'dark'"),
        ("out.theme={blue:'blue',white:'white',dark:'dark',paper:'white',light:'white',sepia:'white',system:'blue'}[p.theme]||'blue';",
         "out.theme={blue:'dark',white:'light',dark:'dark',paper:'light',light:'light',sepia:'light',system:'dark'}[p.theme]||'dark';"),
        ("var map={paper:'white',sepia:'white',night:'dark',dark:'dark',light:'white',white:'white'};",
         "var map={paper:'light',sepia:'light',night:'dark',dark:'dark',light:'light',white:'light',blue:'dark'};"),
        ("{blue:'#090D16',white:'#F8FAFC',dark:'#182234'}", "{light:'#F6F9FC',dark:'#050B1A'}"),
        ("prefs.theme='blue'", "prefs.theme='dark'"),
    ]
    for old, new in replacements:
        if old in js:
            js = js.replace(old, new)
        elif new not in js:
            raise AssertionError(f"reader.js theme patch anchor missing: {old[:60]}")
    path.write_text(js, encoding="utf-8")


def build_search_index(site: Path) -> dict[str, int]:
    counts = {}
    for lang in LANGS:
        entries = []
        for path in sorted((site / lang).rglob("index.html")):
            page = path.read_text(encoding="utf-8", errors="ignore")
            # Site search is not SEO: topic outlines stay findable here even
            # though apply_seo marks them noindex. Redirect stubs and the
            # private dashboard/statistics never enter the index.
            if "http-equiv=\"refresh\"" in page:
                continue
            if any(part in ("dashboard", "stats") for part in path.parts):
                continue
            title = re.search(r"<title>(.*?)</title>", page, re.S)
            desc = re.search(r'<meta name="description" content="([^"]*)"', page)
            if not title:
                continue
            route = "/" + path.parent.relative_to(site).as_posix() + "/"
            entries.append({
                "title": re.sub(r"\s+", " ", title.group(1)).strip()[:160],
                "description": (desc.group(1) if desc else "")[:240],
                "url": route,
            })
        out = site / "design-v3" / f"search-{lang}.json"
        out.write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")) + "\n",
                       encoding="utf-8")
        counts[lang] = len(entries)
    return counts


def ensure_simulations_pages(site: Path) -> None:
    """Localized Simulations landing pages from real published simulations."""
    cfg = NAVCFG["simulations_page"]
    for lang in LANGS:
        cards = "".join(
            f'<article class="ce-v3-card">{icon_svg(item["icon"])}'
            f'<h2>{E(item["title"][lang])}</h2><p>{E(item["description"][lang])}</p>'
            f'<a class="ce-v3-go" href="{href(site, item["route"], lang)}">'
            f'{E(item["title"][lang])} →</a></article>'
            for item in cfg["cards"])
        alternates = "".join(
            f'<link rel="alternate" hreflang="{other}" '
            f'href="https://carboevera.com/{other}/simulations/">' for other in LANGS)
        page = (
            f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{E(cfg["title"][lang])} | CarboEvera</title>'
            f'<meta name="description" content="{E(cfg["description"][lang])}">'
            f'<link rel="canonical" href="https://carboevera.com/{lang}/simulations/">'
            f'{alternates}<link rel="alternate" hreflang="x-default" '
            f'href="https://carboevera.com/en/simulations/">'
            f'<link rel="icon" href="/favicon.ico"><link rel="stylesheet" href="/reader.css">'
            f'</head><body><header class="site"></header><main id="main">'
            f'<section class="ce-v3-section"><div class="ce-v3-wrap">'
            f'<p class="ce-v3-eyebrow">CarboEvera · Discovery</p>'
            f'<h1 class="ce-v3-sec-h">{E(cfg["title"][lang])}</h1>'
            f'<p class="ce-v3-sec-lead">{E(cfg["lead"][lang])}</p>'
            f'<div class="ce-v3-grid">{cards}</div></div></section></main>'
            f'<footer></footer></body></html>')
        out = site / lang / "simulations" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        if not (out.is_file() and "<!--ce-v3:header-->" in out.read_text(encoding="utf-8", errors="ignore")):
            out.write_text(page, encoding="utf-8")


def apply(site: Path) -> dict:
    out_dir = site / "design-v3"
    out_dir.mkdir(parents=True, exist_ok=True)
    for name in ("design-v3.css", "design-v3.js"):
        (out_dir / name).write_bytes((ASSETS / name).read_bytes())
    ensure_simulations_pages(site)
    changed = 0
    for path in sorted(site.rglob("*.html")):
        rel = path.relative_to(site).as_posix()
        if not (rel.split("/")[0] in LANGS or rel.startswith("adventure/") or rel == "404.html"):
            continue
        page = path.read_text(encoding="utf-8", errors="ignore")
        if '<header class="site">' not in page and "<!--ce-v3:header-->" not in page:
            continue  # redirect stubs keep their exact behaviour
        new = transform_page(site, path, page)
        if new != page:
            path.write_text(new, encoding="utf-8")
            changed += 1
    patch_reader_js(site)
    return {"pages_changed": changed, "search_index": build_search_index(site)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", type=Path, default=ROOT / "site")
    args = ap.parse_args()
    print("design v3:", apply(args.site))


if __name__ == "__main__":
    main()
