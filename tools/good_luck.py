"""Public V2.0 Good Luck entry for the shared Wiki reader."""
from html import escape

VERSION = "2.0"
DEFINITION = {
    "en": "Good luck is a favorable outcome arising from interactions and conditions that are not entirely within a subject's control, evaluated in relation to that subject's needs, interests, and circumstances at a particular time.",
    "vi": "May mắn là kết quả thuận lợi đối với một chủ thể, hình thành từ những mối quan hệ, tương tác và điều kiện không hoàn toàn nằm trong khả năng kiểm soát của chủ thể, được xem xét trong mối liên hệ với nhu cầu, lợi ích và hoàn cảnh của chủ thể tại một thời điểm nhất định.",
}
SOURCES = {
    "cambridge": ("Cambridge Learner’s Dictionary, “luck”", "https://dictionary.cambridge.org/us/dictionary/learner-english/luck"),
    "iep": ("Fernando Broncano-Berrocal, “Luck,” Internet Encyclopedia of Philosophy", "https://iep.utm.edu/luck/"),
    "sep": ("Stanford Encyclopedia of Philosophy, “Moral Luck,” revised 2025", "https://plato.stanford.edu/entries/moral-luck/"),
    "wiki": ("Wikipedia, “Luck”", "https://en.wikipedia.org/wiki/Luck"),
    "nist": ("NIST/SEMATECH e-Handbook of Statistical Methods, §1.3.6.6.18, Binomial Distribution", "https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm"),
    "ecclesiastes": ("Ecclesiastes 9:11–12, New International Version", "https://www.biblegateway.com/passage/?search=Ecclesiastes+9%3A11-12&version=NIV"),
    "sivaka": ("Saṃyutta Nikāya 36.21, Sivaka Sutta, translated by Nyanaponika Thera", "https://accesstoinsight.org/tipitaka/sn/sn36/sn36.021.nypo.html"),
    "analects": ("Confucian Analects, Book XII §5, translated by James Legge", "https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/XII"),
}

TEXT = {
    "en": {
        "definition": "Original Definition",
        "sections": [
            ("In Simple Words", ["Rain can help a farmer and spoil a picnic. What it means to be lucky depends on whom the rain helps, what they need, and what they could do about it."]),
            ("Understanding the Concept", ["Ask what happened, who was affected, what they could control, and how their circumstances shaped the result. A farmer can prepare the soil but cannot decide when it rains. A benefit can be real before anyone notices it, and a seeming benefit can turn out to be harmful."]),
            ("Scientific Perspective", ["Probability describes uncertainty under specific assumptions. For instance, five heads in a row leave the next fair, independent toss at one chance in two. Explaining why a particular event happened calls for separate evidence about causes. Calling the outcome lucky does not establish a physical force or tell us which factors caused it."]),
            ("Definitions Across Sources", [
                ("cambridge", "Everyday usage emphasizes chance and distinguishes it from what we achieve through our own actions."),
                ("iep", "Philosophers debate control, how easily an outcome could have been different, and the line between luck and good fortune."),
                ("sep", "Moral luck asks how circumstances outside someone’s control should affect judgments of responsibility. Its scope is ethical."),
                ("wiki", "A starting point for finding competing uses and references. Follow those references before relying on a claim."),
            ]),
            ("Wisdom Across Civilizations", [
                ("ecclesiastes", "The passage observes that speed, strength, and skill do not guarantee success, and that no one knows their time."),
                ("sivaka", "The discourse rejects a single explanation that traces every felt experience solely to past action. It discusses feelings and their conditions within a Buddhist teaching context."),
                ("analects", "Zixia comforts Sima Niu by acknowledging what lies beyond his control and urging respectful conduct. The passage concerns grief, conduct, and fellowship."),
                "These passages illuminate different responses to uncertainty within their traditions. They are readings of texts, not empirical evidence of a mechanism of luck.",
            ]),
            ("Comparison & Synthesis", ["CarboEvera adds a question of perspective: favorable for whom, given which needs and at what time? A narrower account would also ask whether the outcome could easily have gone differently. That objection matters: if every good thing we cannot fully control counts, the word risks covering ordinary good fortune."]),
            ("Examples & Counterexamples", ["An unforeseen rainstorm that saves a crop can be lucky for the farmer. A regular paycheck arriving as agreed is ordinarily a benefit without being a stroke of luck. Skill and luck can coexist. A later benefit does not erase earlier harm or make someone responsible for suffering it."]),
            ("What We Still Don’t Know", ["Must luck be surprising, improbable, or significant? Can a person be lucky without ever learning about the benefit? Can one event be both lucky and unlucky for the same person at different times?"]),
        ],
        "chapters": "Related Chapters",
        "chapter_note": "The opening of Saga 1 offers a thematic companion on conditions and outcomes. It is a reading suggestion for the saga as a whole.",
        "saga": "The Star That Made Us",
        "stories": "Related Observatory Stories",
        "concepts": "Related Concepts",
        "ideas": "Probability, causality, control, fate, and responsibility.",
        "bad_luck": "Bad luck",
        "references": "References & Further Reading",
        "discussion": "Join the Discussion",
        "invite": "Send a counterexample or a source correction",
        "history": "Definition History",
        "versions": "0.1 — framed luck as a chance outcome perceived as beneficial. 2.0 — emphasizes actual benefit, context, and partial control, and states why narrower accounts disagree.",
    },
    "vi": {
        "definition": "Định nghĩa nguyên bản",
        "sections": [
            ("Hiểu đơn giản", ["Một trận mưa có thể giúp người trồng cây nhưng làm hỏng buổi dã ngoại. Có may hay không còn tùy vào việc trận mưa giúp ai, người đó đang cần gì và có thể làm gì trước tình huống ấy."]),
            ("Hiểu khái niệm", ["Hãy hỏi chuyện gì đã xảy ra, ai chịu tác động, họ kiểm soát được phần nào, và hoàn cảnh ảnh hưởng ra sao. Người trồng cây có thể chuẩn bị đất nhưng không quyết định lúc nào trời mưa. Một lợi ích có thể có thật dù ta chưa nhận ra, còn điều tưởng có lợi đôi khi hóa ra gây hại."]),
            ("Góc nhìn khoa học", ["Xác suất mô tả sự bất định dựa trên những giả định cụ thể. Năm lần tung đều ra mặt ngửa vẫn không đổi xác suất một phần hai ở lần tiếp theo, nếu đồng xu cân bằng và các lần tung độc lập. Muốn giải thích vì sao một sự việc cụ thể xảy ra, ta cần bằng chứng riêng về nguyên nhân. Gọi kết quả là may mắn không xác định được nguyên nhân hay một lực vật lý nào."]),
            ("Định nghĩa từ các nguồn", [
                ("cambridge", "Cách dùng thông thường nhấn mạnh sự tình cờ và phân biệt với kết quả đạt được nhờ hành động của chính mình."),
                ("iep", "Các nhà triết học tranh luận về khả năng kiểm soát, mức độ dễ đổi khác của kết quả và ranh giới giữa may mắn với điều thuận lợi nói chung."),
                ("sep", "May rủi đạo đức đặt câu hỏi về cách đánh giá trách nhiệm khi có yếu tố nằm ngoài tầm kiểm soát. Đây là vấn đề đạo đức học."),
                ("wiki", "Điểm bắt đầu để tìm các cách dùng và tài liệu tham khảo. Cần đọc nguồn gốc trước khi dựa vào một nhận định."),
            ]),
            ("Đối chiếu các truyền thống tư tưởng", [
                ("ecclesiastes", "Đoạn sách nhận xét rằng nhanh, mạnh hay giỏi đều không bảo đảm thành công, và con người không biết trước thời điểm biến cố của mình."),
                ("sivaka", "Bài kinh bác bỏ cách quy mọi cảm thọ chỉ về hành động trong quá khứ. Văn bản bàn về cảm thọ và những điều kiện làm chúng phát sinh trong bối cảnh giáo lý Phật giáo."),
                ("analects", "Tử Hạ an ủi Tư Mã Ngưu bằng cách thừa nhận những điều nằm ngoài khả năng của con người, đồng thời khuyên giữ cách cư xử có lễ. Câu chuyện nói về nỗi buồn, hành xử và tình thân."),
                "Mỗi đoạn cho thấy một cách nhìn trước sự bất định trong truyền thống của mình. Đây là cách đọc văn bản, không phải bằng chứng thực nghiệm về cơ chế may mắn.",
            ]),
            ("So sánh, tổng hợp và phản biện", ["CarboEvera thêm câu hỏi: thuận lợi cho ai, với nhu cầu nào và vào lúc nào? Cách hiểu hẹp hơn còn hỏi kết quả có dễ đổi khác hay không. Đây là phản biện đáng kể: nếu mọi điều có lợi mà ta không kiểm soát hoàn toàn đều gọi là may mắn, khái niệm sẽ bao trùm cả những thuận lợi rất bình thường."]),
            ("Ví dụ và phản ví dụ", ["Mưa bất ngờ cứu một vụ mùa có thể là may mắn với người trồng. Lương đều đặn đến đúng ngày thỏa thuận là điều có lợi nhưng thường không gọi là vận may. Kỹ năng và may mắn có thể cùng góp phần. Lợi ích về sau không xóa đi tổn hại trước đó, cũng không khiến người chịu thiệt phải chịu trách nhiệm về điều đã xảy ra."]),
            ("Những điều còn bỏ ngỏ", ["May mắn có nhất thiết phải bất ngờ, hiếm hoặc hệ trọng không? Một người có thể gặp may mà chẳng bao giờ biết mình được lợi không? Cùng một sự việc có thể vừa may vừa rủi với một người ở những thời điểm khác nhau không?"]),
        ],
        "chapters": "Chương truyện liên quan",
        "chapter_note": "Phần mở đầu Saga 1 gợi suy nghĩ về điều kiện và kết quả. Đây là gợi ý đọc theo chủ đề của cả Saga.",
        "saga": "Ngôi sao đã tạo nên chúng ta",
        "stories": "Truyện tản mạn liên quan",
        "concepts": "Khái niệm liên quan",
        "ideas": "Xác suất, nhân quả, khả năng kiểm soát, số phận và trách nhiệm.",
        "bad_luck": "Xui xẻo",
        "references": "Tài liệu tham khảo và đọc thêm",
        "discussion": "Tham gia thảo luận",
        "invite": "Gửi ví dụ phản biện hoặc đính chính nguồn",
        "history": "Lịch sử định nghĩa",
        "versions": "0.1 — mô tả may mắn là kết quả ngẫu nhiên mà chủ thể cảm nhận là có lợi. 2.0 — làm rõ lợi ích thực tế, hoàn cảnh và khả năng kiểm soát một phần, đồng thời trình bày phản biện từ cách hiểu hẹp hơn.",
    },
}


def entry(lang, concept_id, story_links):
    text = TEXT[lang]

    def heading(title, extra=""):
        return f'<h2{extra}>{escape(title)}</h2>'

    def paragraph(value):
        return f"<p>{escape(value)}</p>"

    def source_link(key):
        title, url = SOURCES[key]
        return f'<a href="{escape(url, quote=True)}">{escape(title)}</a>'

    result = [
        heading(text["definition"]),
        f'<p id="definition">{escape(DEFINITION[lang])}</p>',
        paragraph(f"{concept_id} · V{VERSION} · CarboEvera"),
    ]
    for title, items in text["sections"]:
        result.append(heading(title))
        for item in items:
            if isinstance(item, tuple):
                source, description = item
                result.append(f"<p>{source_link(source)}. {escape(description)}</p>")
            else:
                result.append(paragraph(item))
    result.extend([
        heading(text["chapters"]),
        paragraph(text["chapter_note"]),
        f'<p><a href="/{lang}/sagas/saga-001/">{escape(text["saga"])}</a></p>',
        heading(text["stories"]),
        *(f"<p>{story}</p>" for story in story_links),
        heading(text["concepts"]),
        f'<p><a href="/{lang}/wiki/bad-luck/">{escape(text["bad_luck"])}</a>. {escape(text["ideas"])}</p>',
        heading(text["references"]),
        *(f"<p>{source_link(key)}</p>" for key in SOURCES),
        heading(text["discussion"], ' class="wiki-interactive"'),
        f'<p class="wiki-interactive"><a href="#wiki-discussion">{escape(text["invite"])}</a></p>',
        heading(text["history"]),
        paragraph(text["versions"]),
    ])
    return "".join(result)
