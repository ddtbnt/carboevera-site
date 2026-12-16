#!/usr/bin/env python3
"""Vietnamese Learning Journey L0-L7 (Master Curriculum Framework v1.0, author 2026-12-16).

Content-driven registry: levels/modules/competencies/assessment/sources.
Status is honest: only modules with a real deep sample lesson are 'sample';
the rest are 'frame' (roadmap frame awaiting detailed writing), never faked done.
"""
# (level, name_vi, age, outcome_vi, [module titles vi], [competencies vi], assessment_vi)
LEVELS = [
 ("L0","Khám phá tiền đọc viết","3–5","Khám phá ngôn ngữ nói và chữ viết",
  ["Khám phá âm thanh","Nghe và phân biệt âm","Khám phá chữ cái tiếng Việt","Chữ hoa và chữ thường","Khám phá thanh điệu","Từ qua hình ảnh","Vốn từ hằng ngày","Nghe kể chuyện","Kể lại câu chuyện","Làm quen với sách"],
  ["Nhận ra âm quen thuộc","Nhận biết chữ quen thuộc và tên của mình","Nối hình ảnh với từ nói","Hiểu chỉ dẫn nói đơn giản","Kể lại sự việc đơn giản, diễn đạt ý cơ bản bằng lời"],
  "Quan sát, nhận biết, nối hình–từ, nghe và tương tác nói. Không đòi tốc độ đọc hay viết chữ nâng cao."),
 ("L1","Nền tảng đọc viết tiếng Việt","5–8","Làm chủ chữ, âm, âm tiết và chính tả tiếng Việt",
  ["Bảng chữ cái tiếng Việt — 29 chữ","Tên chữ và giá trị âm","Chữ hoa và chữ thường","Nguyên âm đơn","Nguyên âm đôi và ba","Phụ âm","Tổ hợp phụ âm (ch, gh, kh, ng, ngh, nh, ph, qu, th, tr)","Âm đầu","Âm đệm","Âm chính","Âm cuối","Vần tiếng Việt","Sáu thanh và năm dấu thanh","Cấu tạo âm tiết","Quan hệ âm – chữ","Đọc âm tiết","Đọc từ","Đọc câu","Chính tả tiếng Việt","Tập viết","Lỗi chính tả thường gặp","Đọc từ chưa quen"],
  ["Nhận biết đủ 29 chữ cái","Hiểu quan hệ âm – chữ cơ bản","Phân tích thành phần âm tiết: âm đầu, âm đệm, âm chính, âm cuối, thanh","Đọc đúng âm tiết và từ hợp lệ, kể cả từ chưa quen","Đọc văn bản ngắn liên tục; viết đúng từ và câu cơ bản"],
  "Nhận biết chữ/âm, ghép âm tiết, phân biệt âm tiết hợp lệ – không hợp lệ, đọc từ lạ, nghe – viết, đọc câu, hiểu đoạn ngắn."),
 ("L2","Đọc trôi chảy và vốn từ","8–11","Đọc độc lập và hiểu văn bản hằng ngày",
  ["Đọc từ quen thuộc","Đọc từ chưa quen","Đọc câu trôi chảy","Đọc đoạn văn","Đọc truyện ngắn","Vốn từ thông dụng","Danh từ và từ gọi tên","Động từ và hành động","Tính từ và miêu tả","Cấu tạo từ đơn giản","Từ ghép","Từ láy","Từ đồng nghĩa","Từ trái nghĩa","Nghĩa theo ngữ cảnh","Dựng câu","Hỏi và trả lời","Kể lại truyện","Viết đoạn văn ngắn","Giao tiếp hằng ngày"],
  ["Đọc độc lập văn bản phù hợp lứa tuổi","Hiểu vốn từ thông dụng và loại từ cơ bản","Nắm ý chính của đoạn văn","Kể lại truyện bằng lời của mình","Viết câu mạch lạc, đoạn miêu tả/kể ngắn"],
  "Đoạn đọc chưa quen, vận dụng từ vựng, dựng câu, kể lại bằng lời, viết độc lập."),
 ("L3","Đọc hiểu và diễn đạt","8–14","Hiểu văn bản và giao tiếp hiệu quả",
  ["Nghĩa của từ và quan hệ ngữ nghĩa","Nghĩa đen và nghĩa bóng","Họ từ","Thành ngữ và tục ngữ","Từ loại","Danh từ, động từ, tính từ","Đại từ và hư từ","Thành phần câu","Kiểu câu","Dấu câu","Cấu trúc đoạn văn","Ý chính và chi tiết hỗ trợ","Nhân vật và bối cảnh","Cấu trúc truyện kể","Viết miêu tả","Diễn đạt cá nhân","Kể chuyện","Thuyết trình miệng","Nghe và phản hồi","Đọc nhiều thể loại"],
  ["Xác định ý chính và chi tiết hỗ trợ","Giải thích từ trong nhiều ngữ cảnh","Phân tích nhân vật, sự việc đơn giản","Tổ chức đoạn văn mạch lạc","Viết văn kể và miêu tả; trình bày miệng"],
  "Đọc hiểu văn bản mới, phân tích câu/đoạn, viết có cấu trúc, thuyết trình và phản hồi."),
 ("L4","Làm chủ ngôn ngữ và văn bản","11–14","Hiểu cấu trúc văn bản văn học, viết văn hoàn chỉnh",
  ["Phân loại văn bản tiếng Việt","Văn bản tự sự","Văn bản miêu tả","Văn bản thông tin","Thơ và nhịp điệu","Hình ảnh văn học","So sánh","Ẩn dụ","Nhân hóa","Nói quá và các biện pháp khác","Góc nhìn trần thuật","Xây dựng nhân vật","Cốt truyện và xung đột","Chủ đề và thông điệp","Mạch lạc đoạn văn","Viết bài văn hoàn chỉnh","Mở bài và kết bài","Nhập môn nghị luận","So sánh văn bản","Cảm thụ văn học"],
  ["Nhận diện thể loại văn bản","Giải thích tác dụng biện pháp tu từ","Phân tích hình ảnh văn học cơ bản","Hiểu phát triển nhân vật, chủ đề, thông điệp","Viết bài văn có cấu trúc, dẫn chứng từ văn bản"],
  "Phân tích văn bản chưa học, viết bài hoàn chỉnh có dẫn chứng, so sánh hai văn bản."),
 ("L5","Tư duy văn học và nghị luận","14–18","Phân tích, so sánh, diễn giải và lập luận",
  ["Văn học dân gian Việt Nam","Thần thoại và truyền thuyết","Truyện cổ tích và ngụ ngôn","Thơ ca dân gian và tục ngữ","Văn học trung đại Việt Nam","Văn học hiện đại Việt Nam","Văn học đương đại","Văn học thế giới","Thể loại văn học và đặc trưng","Hình ảnh và biểu tượng văn học","Góc nhìn và điểm nhìn trần thuật","Phân tích nhân vật và tâm lý","Ngôn ngữ nghệ thuật","Chủ đề và cảm hứng văn học","Nghị luận xã hội","Nghị luận văn học","Viết bài so sánh","Đọc phê phán","Dẫn chứng và lập luận","Diễn giải văn học độc lập"],
  ["Diễn giải văn bản độc lập","So sánh các tác phẩm","Giải thích thủ pháp nghệ thuật","Lập luận có dẫn chứng, đánh giá diễn giải khác","Viết nghị luận văn học/xã hội mạch lạc, quan điểm riêng"],
  "Bài nghị luận có rubric minh bạch, đọc phê phán văn bản mới, bảo vệ quan điểm bằng dẫn chứng."),
 ("L6","Văn học nâng cao và chuyên sâu","14–18+","Phân tích nâng cao, sẵn sàng thi chuyên/học sinh giỏi",
  ["Nhập môn lý luận văn học","Mỹ học văn học","Hình ảnh và biểu tượng","Cảm hứng và chủ đề","Phong cách tác giả","Cấu trúc trần thuật","Phân tích thơ","Phân tích văn xuôi","Văn học kịch","Lịch sử văn học Việt Nam","Truyền thống văn học thế giới","Văn học so sánh","Phê bình văn học","Chiều kích triết học của văn học","Nghị luận xã hội nâng cao","Nghị luận văn học nâng cao","Diễn giải nhận định phê bình","Đọc văn bản chưa gặp","Luyện thi học sinh giỏi","Chuẩn bị thi vào trường chuyên","Chỉnh sửa bài viết và phong cách","Nghiên cứu độc lập"],
  ["Diễn giải văn bản lạ phức tạp","Phân tích cấu trúc nghệ thuật","Đánh giá quan điểm văn học đối lập","Nối văn học với lịch sử, triết học, xã hội","Lập luận tinh vi, viết nghị luận nâng cao, nghiên cứu độc lập"],
  "Phân biệt rõ kiểm tra phổ thông / thi học sinh giỏi / thi trường chuyên / nghiên cứu; chỉ dùng định dạng thi đã kiểm chứng, không giả định mọi trường chuyên giống nhau."),
 ("L7","Sáng tạo văn học và nghiên cứu độc lập","18+","Sáng tạo, nghiên cứu, phê bình, bảo vệ quan điểm riêng",
  ["Nền tảng viết sáng tạo","Sáng tác thơ","Viết truyện ngắn","Xây dựng nhân vật và thế giới","Giọng kể và phong cách","Thử nghiệm văn học","Phương pháp nghiên cứu văn học","Viết học thuật","Nghiên cứu văn học so sánh","Phê bình văn học","Biên tập và chỉnh sửa","Xuất bản văn học","Thảo luận văn học công chúng","Dự án nghiên cứu độc lập","Hồ sơ tác phẩm gốc"],
  ["Sáng tác tác phẩm gốc, phong cách riêng","Nghiên cứu văn học độc lập","Đánh giá phê bình, trình bày và bảo vệ diễn giải","Chỉnh sửa tác phẩm, xây dựng portfolio"],
  "Portfolio tác phẩm + dự án nghiên cứu có rubric; L7 là lộ trình nâng cao, không bắt buộc với mọi người học."),
]
# Modules with a real deep sample lesson on the page today.
SAMPLE = {"L0.05", "L1.13", "L1.14"}
PRINCIPLES = ["Ngôn ngữ trước trình diễn văn học","Năng lực trước hoàn thành bài","Hiểu trước ghi nhớ",
 "Tư duy gốc trước bài văn mẫu","Ngữ cảnh trước phức tạp","Phức tạp dần theo cấp độ"]
COMPETENCIES = [("Đọc","Giải mã → nhận biết → đọc trôi chảy → hiểu → diễn giải → phân tích → phê phán"),
 ("Viết","Tạo chữ → viết từ → dựng câu → phát triển đoạn → viết bài → lập luận → sáng tạo"),
 ("Nói","Phát âm → gọi tên → miêu tả → kể → giải thích → trình bày → tranh biện"),
 ("Nghe","Nhận âm → hiểu từ → làm theo chỉ dẫn → hiểu truyện → diễn giải nghĩa → đánh giá lập luận")]
MASTERY = [("Đang học","Đã giới thiệu nhưng chưa hiểu đủ"),("Đang luyện","Thể hiện năng lực một phần"),
 ("Đã làm chủ","Thể hiện độc lập, nhất quán — chỉ khi có bằng chứng đánh giá, không phải vì đã bấm mở bài")]
SOURCES = [("Tầng 1 — Chính thức","Bộ Giáo dục và Đào tạo, Chương trình giáo dục phổ thông, chương trình chuyên, thông báo thi/tuyển sinh chính thức"),
 ("Tầng 2 — Học thuật","Nghiên cứu ngôn ngữ học và văn học, ấn phẩm đại học, từ điển học thuật, nghiên cứu bình duyệt"),
 ("Tầng 3 — Giáo dục chuyên nghiệp","Tài nguyên giáo viên, thư viện học liệu, cộng đồng giáo viên"),
 ("Tầng 4 — Báo chí uy tín","Báo Giáo dục và Thời đại, Nhân Dân, Tuổi Trẻ, Thanh Niên, VnExpress…"),
 ("Tầng 5 — Bổ trợ cộng đồng","Website giáo dục độc lập, diễn đàn — chỉ gợi ý, không vượt nguồn chính thức/học thuật")]
STAGES = [("Mầm non","3–5","Khám phá ngôn ngữ"),("Đầu tiểu học","5–8","Nền tảng đọc viết"),
 ("Tiểu học","8–11","Đọc hiểu và diễn đạt"),("Trung học cơ sở","11–14","Làm chủ ngôn ngữ, ý thức văn học"),
 ("Trung học phổ thông","14–18","Văn học nâng cao, tư duy phê phán"),("Học suốt đời","18+","Phát triển văn học độc lập")]

def registry():
    levels = []
    for code, name, age, outcome, mods, comps, assess in LEVELS:
        levels.append({"level": code, "name_vi": name, "reference_age": age, "outcome_vi": outcome,
          "competencies_vi": comps, "assessment_vi": assess,
          "modules": [{"module_id": f"{code}.{i+1:02d}", "title_vi": t,
                       "status": "sample-deep" if f"{code}.{i+1:02d}" in SAMPLE else "frame"}
                      for i, t in enumerate(mods)]})
    return {"framework": "Vietnamese Learning Journey — Master Curriculum Framework v1.0",
      "language": "vi-VN", "levels": levels,
      "module_count": sum(len(l["modules"]) for l in levels),
      "sample_deep_modules": sorted(SAMPLE),
      "status_note": "frame = khung lộ trình chờ viết chi tiết; sample-deep = đã có bài mẫu sâu tương tác. Không module nào bị ghi hoàn thành khi chưa có nội dung thật.",
      "principles_vi": PRINCIPLES,
      "core_competencies": [{"name_vi": n, "progression_vi": p} for n, p in COMPETENCIES],
      "mastery_states": [{"state_vi": s, "meaning_vi": m} for s, m in MASTERY],
      "developmental_stages": [{"stage_vi": s, "reference_age": a, "focus_vi": f} for s, a, f in STAGES],
      "source_hierarchy": [{"tier_vi": t, "sources_vi": s} for t, s in SOURCES],
      "lesson_standard": ["Nhận diện","Mục tiêu","Điều kiện tiên quyết","Khám phá","Hiểu","Khám phá sâu",
                          "Luyện tập","Vận dụng","Suy ngẫm","Đánh giá","Tiêu chí làm chủ","Nguồn tham khảo"]}
