"""Public V1.0 Good entry for the shared Wiki reader.

Canonical concept CE-CON-000003. The definition is an original CarboEvera
definition (epistemic status: proposed), informed by established
philosophical and scientific knowledge. It is not presented as an
established scientific fact or an absolute, universal standard.
"""
import re
from html import escape

VERSION = "1.0"
DEFINITION = {
    "en": "Good is a positive evaluative quality attributed to a person, thing, action, condition, or outcome when it contributes to, supports, or fulfills a defined value, need, purpose, or standard within a particular context.",
    "vi": "Tốt là phẩm chất đánh giá tích cực được gán cho một con người, sự vật, hành động, trạng thái hoặc kết quả khi nó đóng góp vào, hỗ trợ hoặc đáp ứng một giá trị, nhu cầu, mục đích hay tiêu chuẩn đã xác định trong một bối cảnh cụ thể.",
    "fr": "Le bien est une qualité évaluative positive attribuée à une personne, une chose, une action, un état ou un résultat lorsqu'il contribue à une valeur, un besoin, un but ou une norme définis, les soutient ou les accomplit dans un contexte particulier.",
}

SOURCES = {
    "sep_value": ("Stanford Encyclopedia of Philosophy, “Value Theory”", "https://plato.stanford.edu/entries/value-theory/"),
    "sep_intrinsic": ("Stanford Encyclopedia of Philosophy, “Intrinsic vs. Extrinsic Value”", "https://plato.stanford.edu/entries/value-intrinsic-extrinsic/"),
    "sep_nonnat": ("Stanford Encyclopedia of Philosophy, “Moral Non-Naturalism” — Moore and the open-question argument", "https://plato.stanford.edu/entries/moral-non-naturalism/"),
    "aristotle": ("Aristotle, Nicomachean Ethics — Virtue, happiness, and external goods", "https://classics.mit.edu/Aristotle/nicomachaen.html"),
    "kant": ("Immanuel Kant, Fundamental Principles of the Metaphysic of Morals (1785), Project Gutenberg", "https://www.gutenberg.org/ebooks/5682"),
    "mill": ("John Stuart Mill, Utilitarianism (1863), Wikisource", "https://en.wikisource.org/wiki/Utilitarianism"),
    "sep_engels": ("Stanford Encyclopedia of Philosophy, “Friedrich Engels” — Materialism and dialectics", "https://plato.stanford.edu/entries/engels/"),
    "routledge_dm": ("Routledge Encyclopedia of Philosophy, “Dialectical Materialism” (article summary)", "https://www.rep.routledge.com/articles/thematic/dialectical-materialism/"),
    "sep_hegel": ("Stanford Encyclopedia of Philosophy, “Hegel's Dialectics”", "https://plato.stanford.edu/entries/hegel-dialectics/"),
}

# Inline markup in paragraph text: [label](url) links and **bold**.
EN = {
 "domains": "Knowledge domains: Philosophy · Ethics · Axiology · Psychology · Sociology · Science",
 "status": "Epistemic status: original CarboEvera definition (proposed), informed by established philosophical and scientific knowledge — not an established scientific fact and not an absolute, universal standard.",
 "definition": "1. Original Definition",
 "central": "**The central idea:** Good is an evaluative concept. It describes the positive value assigned to something in relation to the criteria, purposes, and circumstances through which it is assessed. What is good is not necessarily universal or absolute: the same thing may be beneficial in one situation and harmful, unsuitable, or undesirable in another.",
 "sections": [
  ("2. In Simple Words", [
    ("p", "Something is considered good when it has a positive value according to a particular standard, or in relation to a specific purpose, need, or context. A good knife cuts well; a good friend can be trusted; good rain arrives when the fields need water."),
    ("p", "Whenever we call something good, three questions hide inside the word: **good for whom, good for what, and good by what standard?** Making those questions explicit turns a vague compliment into an evaluation that can be examined, compared, and revised."),
  ]),
  ("3. Understanding the Concept", [
    ("h3", "3.1. What is being evaluated"),
    ("p", "Good is not limited to outcomes. It can describe a person, an action, a thing, a condition, or a result: a good teacher, a good decision, a good tool, good health, a good harvest. Each kind of object is judged by criteria appropriate to its kind."),
    ("h3", "3.2. The standard or criterion"),
    ("p", "An evaluation needs a standard: safety, honesty, accuracy, beauty, health, fairness, or usefulness. Without a stated criterion, two people can both say “good” and mean opposite things. The [theory of value](https://plato.stanford.edu/entries/value-theory/) studies exactly these varieties of goodness and how they relate."),
    ("h3", "3.3. Purpose and need"),
    ("p", "Many goods are good because they serve a purpose or meet a need: medicine for recovery, a bridge for crossing, knowledge for solving a problem. When the purpose changes, the evaluation can change with it — a fast car is good for reaching a hospital and bad for a quiet street."),
    ("h3", "3.4. Context and time"),
    ("p", "Context includes place, moment, alternatives, and consequences over time. Rain is good in a drought and bad during a flood. A policy, habit, or technology that helps in one period can harm in another, so evaluations must be revisited as conditions develop."),
    ("h3", "3.5. Who evaluates"),
    ("p", "Every judgment of good is made by someone, from some position, with some information. That does not make all judgments equal: an evaluation can be better or worse supported by evidence, experience, and honest reasoning. Naming the evaluator and the evidence makes disagreement productive instead of personal."),
    ("h3", "3.6. Degree and comparison"),
    ("p", "Good admits of degree: better and best, good enough, barely good. Comparisons require a shared criterion and a comparison class — better than what, for whom, at what cost? A thing can be good in one respect and bad in another at the same time."),
  ]),
  ("4. Kinds of Good", [
    ("p", "**Moral good** concerns character and conduct toward others: honesty, courage, compassion, justice. **Functional or instrumental good** concerns how well something performs its role: a good knife, a good algorithm, a good shelter."),
    ("p", "**Aesthetic good** concerns beauty and form. **Epistemic good** concerns truth and understanding: a good explanation fits evidence and survives testing. **Health and biological good** concerns the functioning and flourishing of living beings. **Social good** concerns institutions and arrangements that support shared life: safety, education, fair rules."),
    ("p", "These kinds can conflict. A technically excellent tool can serve a harmful purpose; a beautiful design can be unsafe. A complete evaluation states which kind of good is meant and weighs the conflicts openly."),
  ]),
  ("5. Value Distinctions", [
    ("h3", "5.1. Intrinsic and instrumental value"),
    ("p", "Something has instrumental value when it is good as a means to something else; it has intrinsic value when it is valued for its own sake, such as health, knowledge, friendship, or justice. The distinction is analyzed in the [Stanford Encyclopedia entry on intrinsic and extrinsic value](https://plato.stanford.edu/entries/value-intrinsic-extrinsic/). The same thing can hold both kinds of value at once."),
    ("h3", "5.2. Good for someone vs. good simpliciter"),
    ("p", "“Good for her” ties value to a person's welfare or interests. “Good” without qualification — good *simpliciter* — claims a more general standpoint. Much confusion comes from sliding between the two: what profits one person may damage others or the shared conditions everyone depends on."),
    ("h3", "5.3. Objective, subjective, relational — without extremes"),
    ("p", "CarboEvera treats good as **relational but not arbitrary**. Evaluations relate an object to criteria, purposes, and circumstances, yet they answer to facts: whether the medicine heals, whether the bridge holds, whether the action harmed someone. Pure subjectivism (“good is whatever I feel”) ignores evidence; rigid absolutism ignores context. A relational account keeps both evidence and context in view."),
  ]),
  ("6. Philosophical Perspectives", [
    ("p", "**Plato** placed the Form of the Good at the summit of reality in the *Republic*: as the sun makes seeing possible, the Good makes truth and knowledge possible. **Aristotle** brought the question back to human life: in the [Nicomachean Ethics](https://classics.mit.edu/Aristotle/nicomachaen.html), the good for humans is flourishing (*eudaimonia*) through virtue exercised over a complete life — the root of virtue ethics."),
    ("p", "**Kant** argued that only a good will is good without qualification, and that persons must be treated as ends, never merely as means — see the [Groundwork](https://www.gutenberg.org/ebooks/5682). **Mill** and the utilitarians judged actions by their consequences for overall happiness, counting everyone's happiness impartially — see [Utilitarianism](https://en.wikisource.org/wiki/Utilitarianism). Each tradition illuminates a real dimension — character, duty, consequences — and each faces serious objections from the others."),
    ("p", "**Axiology**, the theory of value, asks what things are good, how good they are, and how kinds of goodness connect. **Metaethics** asks what we are doing when we call something good at all; G. E. Moore argued goodness cannot simply be defined by a natural property, a debate surveyed under [moral non-naturalism](https://plato.stanford.edu/entries/moral-non-naturalism/). CarboEvera's definition is a working proposal inside this open inquiry, not its final word."),
  ]),
  ("7. Psychology and Society", [
    ("p", "People learn what counts as good from family, culture, education, and institutions. Norms coordinate shared life, but they can also entrench prejudice. Biases — halo effects, in-group favoritism, short-term reward — distort evaluation: we call familiar things good and unfamiliar things bad without examining criteria."),
    ("p", "Societies therefore need public ways to test claims of good: evidence, open criticism, law, science, and the testimony of those affected. A judgment that cannot survive the questions “good for whom, by what standard, at whose cost?” is not yet a responsible judgment."),
  ]),
  ("8. Science, Facts, and the Is–Ought Distinction", [
    ("p", "Science can establish what is the case and what works: a good model predicts accurately, good data are measured carefully and reproducibly, a good treatment outperforms alternatives in trials. These are genuine evaluations, governed by explicit criteria and open to correction."),
    ("p", "But facts alone do not settle what ought to be done. From “this is efficient” it does not follow that “this should be done”; a value premise must be stated and defended. Keeping the is–ought distinction clear protects both science and ethics: science informs our choices, and our values decide which questions to ask and which costs are acceptable."),
  ]),
  ("9. Dialectical Materialism as Method", [
    ("p", "Used as a method rather than a slogan, dialectical materialism examines good and bad within changing material and historical conditions: what benefits people under one set of conditions can harm them under another, and opposed evaluations often reflect real opposed interests and positions — see [Engels](https://plato.stanford.edu/entries/engels/), [Hegel's dialectics](https://plato.stanford.edu/entries/hegel-dialectics/), and the [Routledge summary](https://www.rep.routledge.com/articles/thematic/dialectical-materialism/)."),
    ("p", "This method does not force every concept into a philosophical formula. It asks concrete questions: Who benefits, who bears the cost, under what conditions, over what period, and how does the evaluation change as conditions develop? Practice — testing judgments against real consequences — remains the final check."),
  ]),
  ("10. Relationship to Bad, Good Luck, and Bad Luck", [
    ("p", "The concept of Good provides the evaluative foundation for understanding Good Luck and Bad Luck. Good Luck is an actual outcome evaluated as favorable to a subject, emerging from interacting conditions not entirely within that subject's control; Bad Luck is the unfavorable counterpart. Randomness belongs to luck, not to good itself."),
    ("p", "An outcome can be good without being good luck: receiving an expected salary under an employment contract is generally good, but not luck. An outcome can be bad without being bad luck: the foreseeable consequence of a deliberate, poorly considered decision may be bad, but it is not bad luck. **Goodness concerns the value of an outcome; luck concerns the relationship between that outcome, uncertainty, and factors beyond a subject's control.**"),
    ("table", [["Concept", "Central question"],
               ["Good", "What makes something positively valuable?"],
               ["Bad", "What makes something negatively valuable?"],
               ["Good Luck", "Why is an actual outcome fortunate for a subject?"],
               ["Bad Luck", "Why is an actual outcome unfortunate for a subject?"]]),
    ("p", "The logic chain: **GOOD** (positive evaluation) → a **good outcome** (evaluated as good, with no necessary role for chance) → **Good Luck** (a good outcome to which chance or factors beyond control contributed significantly). Bad is the negative counterpart of Good; see the linked article on Bad in Related Knowledge below."),
  ]),
  ("11. Examples and Counterexamples", [
    ("ul", [
      "Expected salary: a good outcome by contract and need — not good luck, because nothing depended significantly on chance.",
      "Bitter medicine that cures: unpleasant in experience, good by the criterion of health; short-term feeling is not the only standard.",
      "An altruistic act at personal cost: morally good even though it brings the actor no direct benefit — good is not identical to personal advantage.",
      "A well-made tool used for harm: functionally good, morally bad in use; the kind of good must be named.",
      "A short-term gain that destroys long-term conditions — fertile soil exhausted for one harvest: good by this year's criterion, bad across time.",
      "Counterexample to absolutism: the same rain, the same drug dose, the same rule can help in one context and harm in another.",
      "Counterexample to pure subjectivism: a bridge everyone feels is good still collapses if it cannot bear the load; feeling does not replace evidence.",
    ]),
  ]),
  ("12. Open Questions", [
    ("ul", [
      "Which goods, if any, are intrinsic, and how could we know?",
      "How should different kinds of good — moral, aesthetic, epistemic, social — be weighed when they conflict?",
      "Can evaluations across cultures be compared without imposing one culture's standard on all?",
      "What do we owe future generations and other living beings when we judge what is good now?",
      "How can institutions keep judgments of good open to evidence and correction instead of power and habit?",
    ]),
  ]),
 ],
 "related": "13. Related Knowledge",
 "good_luck": "Good Luck", "bad_luck": "Bad Luck", "bad": "Bad",
 "wiki_hub": "Wiki knowledge system", "learn_math": "Learn Mathematics",
 "related_core": "Core concepts: Good Luck · Bad Luck · Bad · Value · Virtue · Justice · Happiness · Responsibility · Chance · Causality.",
 "related_disc": "Related disciplines — Philosophy: Ethics, Axiology, Metaethics. Psychology: Judgment and Bias. Sociology: Norms and Institutions. Science: Evidence and Models.",
 "references": "14. References",
 "discussion": "Join the Discussion",
 "invite": "Send a counterexample or a source correction",
 "history": "15. Definition History",
 "versions": "Version 1.0 (2026-12-15): first publication. The English definition is kept verbatim as the Original Definition; Vietnamese and French are faithful translations. The definition was chosen so that Good is not identified with personal benefit, is not limited to outcomes, and contains no element of chance — chance enters only when the concept is extended to Luck.",
 "principle": "**CarboEvera Editorial Principle.** Never leave “good” unexamined. Ask: good for whom, good for what, by what standard, under what conditions, at whose cost, and over what time? **Name the criterion. Examine the conditions. Weigh the consequences. Revise when reality answers.**",
}

VI = {
 "domains": "Lĩnh vực tri thức: Triết học · Đạo đức học · Giá trị học · Tâm lý học · Xã hội học · Khoa học",
 "status": "Trạng thái nhận thức: định nghĩa gốc CarboEvera (đề xuất), dựa trên tri thức triết học và khoa học đã xác lập — không phải sự thật khoa học đã xác lập và không phải tiêu chuẩn tuyệt đối, phổ quát.",
 "definition": "1. Định nghĩa gốc",
 "central": "**Ý tưởng trung tâm:** Tốt là một khái niệm đánh giá. Nó mô tả giá trị tích cực được gán cho một điều gì đó trong quan hệ với các tiêu chí, mục đích và hoàn cảnh dùng để đánh giá nó. Điều tốt không nhất thiết phổ quát hay tuyệt đối: cùng một điều có thể có lợi trong tình huống này nhưng gây hại, không phù hợp hoặc không đáng mong muốn trong tình huống khác.",
 "sections": [
  ("2. Hiểu đơn giản", [
    ("p", "Một điều được coi là tốt khi nó có giá trị tích cực theo một tiêu chuẩn cụ thể, hoặc trong quan hệ với một mục đích, nhu cầu hay bối cảnh cụ thể. Dao tốt cắt ngọt; bạn tốt đáng tin cậy; mưa tốt đến khi đồng ruộng cần nước."),
    ("p", "Mỗi khi gọi một điều là tốt, ba câu hỏi ẩn trong từ đó: **tốt cho ai, tốt để làm gì, và tốt theo tiêu chuẩn nào?** Làm rõ ba câu hỏi ấy biến một lời khen mơ hồ thành một đánh giá có thể kiểm tra, so sánh và sửa đổi."),
  ]),
  ("3. Hiểu khái niệm", [
    ("h3", "3.1. Đối tượng được đánh giá"),
    ("p", "Tốt không giới hạn ở kết quả. Nó có thể mô tả con người, hành động, sự vật, trạng thái hoặc kết quả: người thầy tốt, quyết định tốt, công cụ tốt, sức khỏe tốt, mùa màng tốt. Mỗi loại đối tượng được xét theo tiêu chí phù hợp với loại của nó."),
    ("h3", "3.2. Tiêu chuẩn hay tiêu chí"),
    ("p", "Đánh giá cần một tiêu chuẩn: an toàn, trung thực, chính xác, cái đẹp, sức khỏe, công bằng hay tính hữu ích. Không nêu tiêu chí, hai người cùng nói “tốt” mà hiểu ngược nhau. [Lý thuyết giá trị](https://plato.stanford.edu/entries/value-theory/) nghiên cứu chính các dạng tốt này và quan hệ giữa chúng."),
    ("h3", "3.3. Mục đích và nhu cầu"),
    ("p", "Nhiều điều tốt vì phục vụ một mục đích hoặc đáp ứng một nhu cầu: thuốc để hồi phục, cầu để qua sông, tri thức để giải quyết vấn đề. Khi mục đích thay đổi, đánh giá cũng thay đổi theo — xe nhanh tốt để đến bệnh viện kịp thời nhưng xấu trên con phố yên tĩnh."),
    ("h3", "3.4. Bối cảnh và thời gian"),
    ("p", "Bối cảnh gồm nơi chốn, thời điểm, các lựa chọn thay thế và hệ quả theo thời gian. Mưa tốt trong hạn hán, xấu trong lũ lụt. Một chính sách, thói quen hay công nghệ giúp ích ở giai đoạn này có thể gây hại ở giai đoạn khác, nên đánh giá phải được xét lại khi điều kiện thay đổi."),
    ("h3", "3.5. Chủ thể đánh giá"),
    ("p", "Mọi phán đoán tốt đều do ai đó đưa ra, từ một vị trí nào đó, với thông tin nào đó. Điều đó không làm mọi phán đoán ngang nhau: một đánh giá có thể được hậu thuẫn tốt hơn hay kém hơn bởi bằng chứng, kinh nghiệm và lập luận trung thực. Nêu rõ người đánh giá và bằng chứng giúp bất đồng trở nên có ích thay vì thành chuyện cá nhân."),
    ("h3", "3.6. Mức độ và so sánh"),
    ("p", "Tốt có mức độ: tốt hơn và tốt nhất, đủ tốt, tạm tốt. So sánh cần tiêu chí chung và nhóm so sánh — tốt hơn cái gì, cho ai, với chi phí nào? Một điều có thể tốt ở khía cạnh này và xấu ở khía cạnh khác cùng lúc."),
  ]),
  ("4. Các loại tốt", [
    ("p", "**Tốt đạo đức** liên quan phẩm chất và cách ứng xử với người khác: trung thực, dũng cảm, lòng trắc ẩn, công lý. **Tốt chức năng hay công cụ** liên quan mức độ hoàn thành vai trò: dao tốt, thuật toán tốt, nơi trú ẩn tốt."),
    ("p", "**Tốt thẩm mỹ** liên quan cái đẹp và hình thức. **Tốt nhận thức** liên quan chân lý và hiểu biết: giải thích tốt khớp bằng chứng và đứng vững qua kiểm chứng. **Tốt sức khỏe và sinh học** liên quan sự vận hành và phát triển của sinh vật. **Tốt xã hội** liên quan thể chế và sắp xếp nâng đỡ đời sống chung: an toàn, giáo dục, luật lệ công bằng."),
    ("p", "Các loại tốt có thể xung đột. Công cụ kỹ thuật xuất sắc có thể phục vụ mục đích gây hại; thiết kế đẹp có thể không an toàn. Đánh giá đầy đủ nêu rõ loại tốt nào đang nói tới và cân nhắc xung đột một cách công khai."),
  ]),
  ("5. Phân biệt về giá trị", [
    ("h3", "5.1. Giá trị nội tại và giá trị công cụ"),
    ("p", "Một điều có giá trị công cụ khi tốt với tư cách phương tiện cho điều khác; có giá trị nội tại khi được trân trọng vì chính nó, như sức khỏe, tri thức, tình bạn hay công lý. Phân biệt này được phân tích trong [mục giá trị nội tại và ngoại tại của Bách khoa Triết học Stanford](https://plato.stanford.edu/entries/value-intrinsic-extrinsic/). Cùng một điều có thể mang cả hai loại giá trị."),
    ("h3", "5.2. Tốt cho ai đó và tốt tự thân"),
    ("p", "“Tốt cho cô ấy” gắn giá trị với phúc lợi hay lợi ích của một người. “Tốt” không kèm điều kiện — tốt *tự thân* (simpliciter) — tuyên bố một góc nhìn tổng quát hơn. Nhiều nhầm lẫn đến từ việc trượt giữa hai nghĩa: điều có lợi cho một người có thể gây hại cho người khác hoặc cho điều kiện chung mà mọi người cùng phụ thuộc."),
    ("h3", "5.3. Khách quan, chủ quan, quan hệ — không cực đoan"),
    ("p", "CarboEvera coi tốt là **có tính quan hệ nhưng không tùy tiện**. Đánh giá đặt đối tượng trong quan hệ với tiêu chí, mục đích và hoàn cảnh, nhưng vẫn phải trả lời trước sự kiện: thuốc có chữa khỏi không, cầu có chịu được tải không, hành động có gây hại cho ai không. Chủ quan thuần túy (“tốt là điều tôi cảm thấy”) bỏ qua bằng chứng; tuyệt đối cứng nhắc bỏ qua bối cảnh. Cách nhìn quan hệ giữ cả bằng chứng lẫn bối cảnh."),
  ]),
  ("6. Góc nhìn triết học", [
    ("p", "**Plato** đặt Ý niệm Tốt (Form of the Good) ở đỉnh thực tại trong *Cộng hòa*: như mặt trời làm cho việc nhìn thấy khả thi, cái Tốt làm cho chân lý và tri thức khả thi. **Aristotle** đưa câu hỏi về đời sống con người: trong [Đạo đức học Nicomachean](https://classics.mit.edu/Aristotle/nicomachaen.html), điều tốt cho con người là sự phát triển viên mãn (*eudaimonia*) qua đức hạnh được thực hành trong một đời trọn vẹn — gốc rễ của đạo đức đức hạnh."),
    ("p", "**Kant** cho rằng chỉ ý chí tốt mới tốt không kèm điều kiện, và con người phải được đối xử như mục đích, không bao giờ chỉ như phương tiện — xem [Nền tảng siêu hình học đạo đức](https://www.gutenberg.org/ebooks/5682). **Mill** và phái vị lợi xét hành động theo hệ quả đối với hạnh phúc chung, tính hạnh phúc của mọi người một cách vô tư — xem [Thuyết vị lợi](https://en.wikisource.org/wiki/Utilitarianism). Mỗi truyền thống soi sáng một chiều kích thật — phẩm chất, bổn phận, hệ quả — và mỗi truyền thống chịu phản biện nghiêm túc từ các truyền thống còn lại."),
    ("p", "**Giá trị học** (axiology) hỏi điều gì tốt, tốt đến đâu, và các loại tốt liên hệ thế nào. **Siêu đạo đức học** hỏi ta đang làm gì khi gọi một điều là tốt; G. E. Moore cho rằng tính tốt không thể đơn giản định nghĩa bằng một thuộc tính tự nhiên, cuộc tranh luận được khảo sát trong [thuyết phi tự nhiên đạo đức](https://plato.stanford.edu/entries/moral-non-naturalism/). Định nghĩa CarboEvera là đề xuất làm việc trong cuộc tìm tòi mở này, không phải lời cuối cùng."),
  ]),
  ("7. Tâm lý học và xã hội", [
    ("p", "Con người học điều gì được coi là tốt từ gia đình, văn hóa, giáo dục và thể chế. Chuẩn mực điều phối đời sống chung, nhưng cũng có thể củng cố định kiến. Thiên kiến — hiệu ứng hào quang, ưu ái nhóm mình, phần thưởng ngắn hạn — làm lệch đánh giá: ta gọi điều quen thuộc là tốt và điều xa lạ là xấu mà không xét tiêu chí."),
    ("p", "Vì vậy xã hội cần cách công khai để kiểm tra tuyên bố tốt: bằng chứng, phê bình mở, pháp luật, khoa học và tiếng nói của người chịu tác động. Một phán đoán không đứng vững trước các câu hỏi “tốt cho ai, theo tiêu chuẩn nào, ai chịu chi phí?” chưa phải phán đoán có trách nhiệm."),
  ]),
  ("8. Khoa học, sự kiện và phân biệt là–nên", [
    ("p", "Khoa học xác lập điều gì đang xảy ra và điều gì hiệu quả: mô hình tốt dự đoán chính xác, dữ liệu tốt được đo cẩn thận và lặp lại được, phương pháp điều trị tốt vượt trội lựa chọn khác trong thử nghiệm. Đó là những đánh giá thật, theo tiêu chí rõ ràng và mở cho sửa sai."),
    ("p", "Nhưng sự kiện đơn thuần không quyết định điều nên làm. Từ “điều này hiệu quả” không suy ra “điều này nên làm”; tiền đề giá trị phải được nêu và bảo vệ. Giữ rõ phân biệt là–nên bảo vệ cả khoa học lẫn đạo đức: khoa học thông tin cho lựa chọn, còn giá trị của ta quyết định hỏi câu nào và chi phí nào chấp nhận được."),
  ]),
  ("9. Duy vật biện chứng như phương pháp", [
    ("p", "Dùng như phương pháp thay vì khẩu hiệu, duy vật biện chứng xét tốt và xấu trong điều kiện vật chất và lịch sử biến đổi: điều có lợi cho con người trong điều kiện này có thể gây hại trong điều kiện khác, và các đánh giá đối lập thường phản ánh lợi ích và vị trí đối lập thật — xem [Engels](https://plato.stanford.edu/entries/engels/), [biện chứng của Hegel](https://plato.stanford.edu/entries/hegel-dialectics/) và [tóm tắt Routledge](https://www.rep.routledge.com/articles/thematic/dialectical-materialism/)."),
    ("p", "Phương pháp này không ép mọi khái niệm vào công thức triết học. Nó hỏi cụ thể: ai hưởng lợi, ai chịu chi phí, trong điều kiện nào, trong bao lâu, và đánh giá thay đổi thế nào khi điều kiện phát triển? Thực tiễn — kiểm tra phán đoán trước hệ quả thật — vẫn là phép thử cuối cùng."),
  ]),
  ("10. Quan hệ với Xấu, May mắn và Xui xẻo", [
    ("p", "Khái niệm Tốt là nền tảng đánh giá để hiểu May mắn và Xui xẻo. May mắn là kết quả thực tế được đánh giá có lợi cho chủ thể, hình thành từ các điều kiện tương tác không hoàn toàn trong kiểm soát của chủ thể; Xui xẻo là mặt bất lợi tương ứng. Ngẫu nhiên thuộc về may rủi, không thuộc về chính cái tốt."),
    ("p", "Một kết quả có thể tốt mà không phải may mắn: nhận lương kỳ vọng theo hợp đồng lao động thường là tốt, nhưng không phải may mắn. Một kết quả có thể xấu mà không phải xui xẻo: hệ quả thấy trước của quyết định cố ý nhưng thiếu cân nhắc có thể xấu, nhưng không phải xui xẻo. **Tính tốt liên quan giá trị của kết quả; may rủi liên quan quan hệ giữa kết quả đó, tính bất định và các yếu tố ngoài kiểm soát của chủ thể.**"),
    ("table", [["Khái niệm", "Câu hỏi trung tâm"],
               ["Tốt", "Điều gì làm một điều có giá trị tích cực?"],
               ["Xấu", "Điều gì làm một điều có giá trị tiêu cực?"],
               ["May mắn", "Vì sao một kết quả thực tế lại may mắn đối với chủ thể?"],
               ["Xui xẻo", "Vì sao một kết quả thực tế lại xui xẻo đối với chủ thể?"]]),
    ("p", "Chuỗi logic: **TỐT** (đánh giá tích cực) → **kết quả tốt** (được đánh giá là tốt, không nhất thiết có vai trò của ngẫu nhiên) → **May mắn** (kết quả tốt có đóng góp đáng kể của ngẫu nhiên hoặc yếu tố ngoài kiểm soát). Xấu là mặt đối lập tiêu cực của Tốt; bài đầy đủ về Xấu đang được lên kế hoạch và sẽ được nối link tại đây khi xuất bản."),
  ]),
  ("11. Ví dụ và phản ví dụ", [
    ("ul", [
      "Lương kỳ vọng: kết quả tốt theo hợp đồng và nhu cầu — không phải may mắn, vì không điều gì phụ thuộc đáng kể vào ngẫu nhiên.",
      "Thuốc đắng chữa khỏi bệnh: khó chịu khi dùng, tốt theo tiêu chí sức khỏe; cảm giác ngắn hạn không phải tiêu chuẩn duy nhất.",
      "Hành động vị tha chịu thiệt cho bản thân: tốt về đạo đức dù không mang lợi ích trực tiếp cho người làm — tốt không đồng nhất lợi ích cá nhân.",
      "Công cụ chế tạo tốt dùng để gây hại: tốt về chức năng, xấu về đạo đức trong sử dụng; phải nêu rõ loại tốt.",
      "Lợi ích ngắn hạn phá hủy điều kiện dài hạn — đất màu mỡ bị vắt kiệt cho một vụ: tốt theo tiêu chí năm nay, xấu theo thời gian.",
      "Phản ví dụ cho tuyệt đối luận: cùng cơn mưa, cùng liều thuốc, cùng quy định có thể giúp trong bối cảnh này và hại trong bối cảnh khác.",
      "Phản ví dụ cho chủ quan thuần túy: cây cầu ai cũng cảm thấy tốt vẫn sập nếu không chịu được tải; cảm giác không thay bằng chứng.",
    ]),
  ]),
  ("12. Câu hỏi mở", [
    ("ul", [
      "Điều tốt nào, nếu có, là nội tại, và ta biết bằng cách nào?",
      "Cân nhắc thế nào giữa các loại tốt — đạo đức, thẩm mỹ, nhận thức, xã hội — khi chúng xung đột?",
      "Có thể so sánh đánh giá giữa các nền văn hóa mà không áp tiêu chuẩn của một nền văn hóa lên tất cả không?",
      "Ta nợ thế hệ tương lai và các sinh vật khác điều gì khi phán đoán điều tốt hôm nay?",
      "Thể chế giữ phán đoán tốt mở cho bằng chứng và sửa sai thay vì quyền lực và thói quen bằng cách nào?",
    ]),
  ]),
 ],
 "related": "13. Tri thức liên quan",
 "good_luck": "May mắn", "bad_luck": "Xui xẻo", "bad": "Xấu",
 "wiki_hub": "Hệ tri thức Wiki", "learn_math": "Học Toán",
 "related_core": "Khái niệm cốt lõi: May mắn · Xui xẻo · Xấu (đang lên kế hoạch) · Giá trị · Đức hạnh · Công lý · Hạnh phúc · Trách nhiệm · Ngẫu nhiên · Nhân quả.",
 "related_disc": "Lĩnh vực liên quan — Triết học: Đạo đức học, Giá trị học, Siêu đạo đức học. Tâm lý học: Phán đoán và thiên kiến. Xã hội học: Chuẩn mực và thể chế. Khoa học: Bằng chứng và mô hình.",
 "references": "14. Tham khảo",
 "discussion": "Tham gia thảo luận",
 "invite": "Gửi phản ví dụ hoặc đính chính nguồn",
 "history": "15. Lịch sử định nghĩa",
 "versions": "Phiên bản 1.0 (2026-12-15): xuất bản lần đầu. Định nghĩa tiếng Anh được giữ nguyên văn ở phần Original Definition; tiếng Việt và tiếng Pháp là bản dịch sát nghĩa. Định nghĩa được chọn sao cho Tốt không đồng nhất lợi ích cá nhân, không giới hạn vào kết quả, và không chứa yếu tố ngẫu nhiên — ngẫu nhiên chỉ xuất hiện khi mở rộng sang May rủi.",
 "principle": "**Nguyên tắc biên tập CarboEvera.** Đừng để “tốt” không được xét hỏi. Hãy hỏi: tốt cho ai, tốt để làm gì, theo tiêu chuẩn nào, trong điều kiện nào, ai chịu chi phí, và trong bao lâu? **Nêu tiêu chí. Xét điều kiện. Cân hệ quả. Sửa khi thực tại trả lời.**",
}

FR = {
 "domains": "Domaines de connaissance : Philosophie · Éthique · Axiologie · Psychologie · Sociologie · Science",
 "status": "Statut épistémique : définition originale CarboEvera (proposée), éclairée par des connaissances philosophiques et scientifiques établies — ce n'est ni un fait scientifique établi ni une norme absolue et universelle. En français, « le bien » (nom) désigne la qualité évaluée ; « bon » (adjectif) qualifie une personne, une chose ou une action.",
 "definition": "1. Définition originale",
 "central": "**L'idée centrale :** le bien est un concept évaluatif. Il décrit la valeur positive attribuée à quelque chose en relation avec les critères, les buts et les circonstances selon lesquels on l'évalue. Ce qui est bon n'est pas nécessairement universel ni absolu : la même chose peut être bénéfique dans une situation et nuisible, inadaptée ou indésirable dans une autre.",
 "sections": [
  ("2. En termes simples", [
    ("p", "On considère une chose comme bonne lorsqu'elle a une valeur positive selon une norme particulière, ou en relation avec un but, un besoin ou un contexte précis. Un bon couteau coupe bien ; un bon ami mérite confiance ; une bonne pluie arrive quand les champs ont besoin d'eau."),
    ("p", "Chaque fois que nous disons qu'une chose est bonne, trois questions se cachent dans le mot : **bon pour qui, bon pour quoi, et bon selon quelle norme ?** Rendre ces questions explicites transforme un compliment vague en une évaluation que l'on peut examiner, comparer et réviser."),
  ]),
  ("3. Comprendre le concept", [
    ("h3", "3.1. Ce qui est évalué"),
    ("p", "Le bien ne se limite pas aux résultats. Il peut décrire une personne, une action, une chose, un état ou un résultat : un bon enseignant, une bonne décision, un bon outil, une bonne santé, une bonne récolte. Chaque type d'objet est jugé selon des critères appropriés à son genre."),
    ("h3", "3.2. La norme ou le critère"),
    ("p", "Une évaluation exige une norme : sécurité, honnêteté, exactitude, beauté, santé, équité ou utilité. Sans critère énoncé, deux personnes peuvent dire « bon » en entendant des choses opposées. La [théorie de la valeur](https://plato.stanford.edu/entries/value-theory/) étudie précisément ces variétés du bien et leurs relations."),
    ("h3", "3.3. Le but et le besoin"),
    ("p", "Beaucoup de biens sont bons parce qu'ils servent un but ou répondent à un besoin : un médicament pour guérir, un pont pour traverser, une connaissance pour résoudre un problème. Quand le but change, l'évaluation peut changer aussi — une voiture rapide est bonne pour atteindre un hôpital, mauvaise dans une rue tranquille."),
    ("h3", "3.4. Le contexte et le temps"),
    ("p", "Le contexte comprend le lieu, le moment, les alternatives et les conséquences dans le temps. La pluie est bonne pendant une sécheresse, mauvaise pendant une inondation. Une politique, une habitude ou une technologie utile à une période peut nuire à une autre ; les évaluations doivent donc être revisitées quand les conditions évoluent."),
    ("h3", "3.5. Qui évalue"),
    ("p", "Tout jugement de bien est porté par quelqu'un, depuis une position, avec certaines informations. Cela ne rend pas tous les jugements égaux : une évaluation peut être mieux ou moins bien étayée par les preuves, l'expérience et un raisonnement honnête. Nommer l'évaluateur et les preuves rend le désaccord fécond au lieu de personnel."),
    ("h3", "3.6. Degré et comparaison"),
    ("p", "Le bien admet des degrés : meilleur et meilleur possible, assez bon, à peine bon. Comparer exige un critère partagé et une classe de comparaison — meilleur que quoi, pour qui, à quel coût ? Une chose peut être bonne sous un rapport et mauvaise sous un autre en même temps."),
  ]),
  ("4. Les types de bien", [
    ("p", "Le **bien moral** concerne le caractère et la conduite envers autrui : honnêteté, courage, compassion, justice. Le **bien fonctionnel ou instrumental** concerne la manière dont une chose remplit son rôle : un bon couteau, un bon algorithme, un bon abri."),
    ("p", "Le **bien esthétique** concerne la beauté et la forme. Le **bien épistémique** concerne la vérité et la compréhension : une bonne explication s'accorde aux preuves et survit aux tests. Le **bien de santé et biologique** concerne le fonctionnement et l'épanouissement des êtres vivants. Le **bien social** concerne les institutions et les arrangements qui soutiennent la vie commune : sécurité, éducation, règles équitables."),
    ("p", "Ces types peuvent entrer en conflit. Un outil techniquement excellent peut servir un but nuisible ; un beau design peut être dangereux. Une évaluation complète dit de quel type de bien il s'agit et pèse les conflits ouvertement."),
  ]),
  ("5. Distinctions de valeur", [
    ("h3", "5.1. Valeur intrinsèque et valeur instrumentale"),
    ("p", "Une chose a une valeur instrumentale quand elle est bonne comme moyen pour autre chose ; elle a une valeur intrinsèque quand elle est valorisée pour elle-même, comme la santé, la connaissance, l'amitié ou la justice. Cette distinction est analysée dans [l'article de la Stanford Encyclopedia sur la valeur intrinsèque et extrinsèque](https://plato.stanford.edu/entries/value-intrinsic-extrinsic/). Une même chose peut porter les deux valeurs à la fois."),
    ("h3", "5.2. Bon pour quelqu'un et bon simpliciter"),
    ("p", "« Bon pour elle » lie la valeur au bien-être ou aux intérêts d'une personne. « Bon » sans qualification — bon *simpliciter* — revendique un point de vue plus général. Bien des confusions viennent du glissement entre les deux : ce qui profite à une personne peut nuire à d'autres ou aux conditions communes dont tous dépendent."),
    ("h3", "5.3. Objectif, subjectif, relationnel — sans extrêmes"),
    ("p", "CarboEvera tient le bien pour **relationnel mais non arbitraire**. Les évaluations relient un objet à des critères, des buts et des circonstances, mais elles répondent devant les faits : le médicament guérit-il, le pont tient-il, l'action a-t-elle nui à quelqu'un ? Le subjectivisme pur (« bon est ce que je ressens ») ignore les preuves ; l'absolutisme rigide ignore le contexte. Une approche relationnelle garde preuves et contexte en vue."),
  ]),
  ("6. Perspectives philosophiques", [
    ("p", "**Platon** plaçait la Forme du Bien au sommet de la réalité dans la *République* : comme le soleil rend la vision possible, le Bien rend la vérité et la connaissance possibles. **Aristote** ramenait la question à la vie humaine : dans l'[Éthique à Nicomaque](https://classics.mit.edu/Aristotle/nicomachaen.html), le bien pour l'humain est l'épanouissement (*eudaimonia*) par la vertu exercée sur une vie complète — la racine de l'éthique des vertus."),
    ("p", "**Kant** soutenait que seule une bonne volonté est bonne sans qualification, et que les personnes doivent être traitées comme des fins, jamais seulement comme des moyens — voir les [Fondements de la métaphysique des mœurs](https://www.gutenberg.org/ebooks/5682). **Mill** et les utilitaristes jugeaient les actions à leurs conséquences pour le bonheur général, en comptant impartialement le bonheur de chacun — voir [L'Utilitarisme](https://en.wikisource.org/wiki/Utilitarianism). Chaque tradition éclaire une dimension réelle — caractère, devoir, conséquences — et chacune subit les objections sérieuses des autres."),
    ("p", "L'**axiologie**, théorie de la valeur, demande quelles choses sont bonnes, à quel degré, et comment les types de bien se relient. La **métaéthique** demande ce que nous faisons lorsque nous disons qu'une chose est bonne ; G. E. Moore soutenait que la bonté ne se définit pas simplement par une propriété naturelle, débat examiné sous le [non-naturalisme moral](https://plato.stanford.edu/entries/moral-non-naturalism/). La définition de CarboEvera est une proposition de travail dans cette enquête ouverte, non son mot final."),
  ]),
  ("7. Psychologie et société", [
    ("p", "On apprend ce qui compte comme bon de la famille, de la culture, de l'éducation et des institutions. Les normes coordonnent la vie commune, mais elles peuvent aussi enraciner les préjugés. Les biais — effet de halo, favoritisme envers son groupe, récompense à court terme — faussent l'évaluation : nous disons bonnes les choses familières et mauvaises les choses étrangères sans examiner les critères."),
    ("p", "Les sociétés ont donc besoin de moyens publics pour éprouver les prétentions au bien : preuves, critique ouverte, droit, science et témoignage des personnes concernées. Un jugement qui ne survit pas aux questions « bon pour qui, selon quelle norme, aux dépens de qui ? » n'est pas encore un jugement responsable."),
  ]),
  ("8. Science, faits et distinction être–devoir", [
    ("p", "La science peut établir ce qui est et ce qui fonctionne : un bon modèle prédit avec exactitude, de bonnes données sont mesurées soigneusement et de façon reproductible, un bon traitement surpasse les alternatives dans les essais. Ce sont de véritables évaluations, gouvernées par des critères explicites et ouvertes à la correction."),
    ("p", "Mais les faits seuls ne décident pas de ce qui doit être fait. De « ceci est efficace » il ne suit pas « ceci doit être fait » ; une prémisse de valeur doit être énoncée et défendue. Garder claire la distinction entre être et devoir protège à la fois la science et l'éthique : la science éclaire nos choix, et nos valeurs décident quelles questions poser et quels coûts accepter."),
  ]),
  ("9. Le matérialisme dialectique comme méthode", [
    ("p", "Employé comme méthode plutôt que comme slogan, le matérialisme dialectique examine le bien et le mal dans des conditions matérielles et historiques changeantes : ce qui bénéficie aux gens dans certaines conditions peut leur nuire dans d'autres, et les évaluations opposées reflètent souvent des intérêts et des positions réellement opposés — voir [Engels](https://plato.stanford.edu/entries/engels/), la [dialectique de Hegel](https://plato.stanford.edu/entries/hegel-dialectics/) et le [résumé Routledge](https://www.rep.routledge.com/articles/thematic/dialectical-materialism/)."),
    ("p", "Cette méthode ne force pas chaque concept dans une formule philosophique. Elle pose des questions concrètes : qui bénéficie, qui supporte le coût, dans quelles conditions, sur quelle durée, et comment l'évaluation change-t-elle quand les conditions évoluent ? La pratique — éprouver les jugements devant leurs conséquences réelles — reste le test final."),
  ]),
  ("10. Relation au Mal, à la Chance et à la Malchance", [
    ("p", "Le concept de Bien fournit le fondement évaluatif pour comprendre la Chance et la Malchance. La Chance est un résultat réel évalué comme favorable à un sujet, né de conditions en interaction qui ne sont pas entièrement sous son contrôle ; la Malchance en est le pendant défavorable. Le hasard appartient à la chance, non au bien lui-même."),
    ("p", "Un résultat peut être bon sans être une chance : recevoir un salaire attendu selon un contrat de travail est généralement bon, mais ce n'est pas de la chance. Un résultat peut être mauvais sans être de la malchance : la conséquence prévisible d'une décision délibérée et mal réfléchie peut être mauvaise, mais ce n'est pas de la malchance. **La bonté concerne la valeur d'un résultat ; la chance concerne la relation entre ce résultat, l'incertitude et les facteurs hors du contrôle du sujet.**"),
    ("table", [["Concept", "Question centrale"],
               ["Le Bien", "Qu'est-ce qui rend une chose positivement valable ?"],
               ["Le Mal", "Qu'est-ce qui rend une chose négativement valable ?"],
               ["La Chance", "Pourquoi un résultat réel est-il heureux pour un sujet ?"],
               ["La Malchance", "Pourquoi un résultat réel est-il malheureux pour un sujet ?"]]),
    ("p", "La chaîne logique : **LE BIEN** (évaluation positive) → un **bon résultat** (évalué comme bon, sans rôle nécessaire du hasard) → **la Chance** (un bon résultat auquel le hasard ou des facteurs hors de contrôle ont contribué de façon significative). Le Mal est le pendant négatif du Bien ; voir l'article lié sur le Mal dans les connaissances liées ci-dessous."),
  ]),
  ("11. Exemples et contre-exemples", [
    ("ul", [
      "Le salaire attendu : un bon résultat selon le contrat et le besoin — pas de la chance, car rien ne dépendait significativement du hasard.",
      "Un médicament amer qui guérit : désagréable à prendre, bon selon le critère de la santé ; le ressenti à court terme n'est pas la seule norme.",
      "Un acte altruiste au prix d'un sacrifice personnel : moralement bon même sans bénéfice direct pour son auteur — le bien ne s'identifie pas à l'avantage personnel.",
      "Un outil bien fabriqué employé pour nuire : fonctionnellement bon, moralement mauvais dans l'usage ; il faut nommer le type de bien.",
      "Un gain à court terme qui détruit les conditions de long terme — un sol fertile épuisé pour une récolte : bon selon le critère de cette année, mauvais dans le temps.",
      "Contre-exemple à l'absolutisme : la même pluie, la même dose de médicament, la même règle peuvent aider dans un contexte et nuire dans un autre.",
      "Contre-exemple au subjectivisme pur : un pont que tout le monde ressent comme bon s'effondre quand même s'il ne peut porter la charge ; le ressenti ne remplace pas les preuves.",
    ]),
  ]),
  ("12. Questions ouvertes", [
    ("ul", [
      "Quels biens, s'il en existe, sont intrinsèques, et comment pourrions-nous le savoir ?",
      "Comment peser les différents types de bien — moral, esthétique, épistémique, social — quand ils entrent en conflit ?",
      "Peut-on comparer les évaluations entre cultures sans imposer la norme d'une culture à toutes ?",
      "Que devons-nous aux générations futures et aux autres êtres vivants lorsque nous jugeons ce qui est bon aujourd'hui ?",
      "Comment les institutions peuvent-elles garder les jugements de bien ouverts aux preuves et à la correction plutôt qu'au pouvoir et à l'habitude ?",
    ]),
  ]),
 ],
 "related": "13. Connaissances liées",
 "good_luck": "La chance", "bad_luck": "La malchance", "bad": "Le mal",
 "wiki_hub": "Système de connaissances Wiki", "learn_math": "Apprendre les mathématiques",
 "related_core": "Concepts centraux : Chance · Malchance · Le mal · Valeur · Vertu · Justice · Bonheur · Responsabilité · Hasard · Causalité.",
 "related_disc": "Disciplines liées — Philosophie : éthique, axiologie, métaéthique. Psychologie : jugement et biais. Sociologie : normes et institutions. Science : preuves et modèles.",
 "references": "14. Références",
 "discussion": "Participer à la discussion",
 "invite": "Envoyer un contre-exemple ou une correction de source",
 "history": "15. Historique de la définition",
 "versions": "Version 1.0 (2026-12-15) : première publication. La définition anglaise est conservée mot pour mot comme définition originale ; le vietnamien et le français en sont des traductions fidèles. La définition a été choisie pour que le Bien ne s'identifie pas au bénéfice personnel, ne se limite pas aux résultats et ne contienne aucun élément de hasard — le hasard n'entre que lorsque le concept s'étend à la Chance.",
 "principle": "**Principe éditorial CarboEvera.** Ne laissez jamais « bon » sans examen. Demandez : bon pour qui, bon pour quoi, selon quelle norme, dans quelles conditions, aux dépens de qui, et sur quelle durée ? **Nommez le critère. Examinez les conditions. Pesez les conséquences. Révisez quand la réalité répond.**",
}

TEXT = {"en": EN, "vi": VI, "fr": FR}


def _inline(text):
    text = escape(text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
                  r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def entry(lang, concept_id, story_links=None):
    """Render the V1.0 article body in the shared reader shell."""
    t = TEXT[lang]

    def heading(title, extra=""):
        return f"<h2{extra}>{escape(title)}</h2>"

    result = [
        f"<p>{escape(t['domains'])}</p>",
        f"<p><strong>{escape(t['status'])}</strong></p>",
        heading(t["definition"]),
        f'<p id="definition">{escape(DEFINITION[lang])}</p>',
        f"<p>{escape(concept_id)} · Version {VERSION} · CarboEvera</p>",
        f"<p>{_inline(t['central'])}</p>",
    ]
    for title, blocks in t["sections"]:
        result.append(heading(title))
        for kind, value in blocks:
            if kind == "h3":
                result.append(f"<h3>{escape(value)}</h3>")
            elif kind == "ul":
                result.append("<ul>" + "".join(f"<li>{_inline(i)}</li>" for i in value) + "</ul>")
            elif kind == "table":
                head = "".join(f"<th>{escape(c)}</th>" for c in value[0])
                rows = "".join("<tr>" + "".join(f"<td>{escape(c)}</td>" for c in r) + "</tr>" for r in value[1:])
                result.append(f'<div style="overflow-x:auto"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
            else:
                result.append(f"<p>{_inline(value)}</p>")
    result.extend([
        heading(t["related"]),
        f'<p><a data-ce-concept-id="CE-CON-000001" href="/{lang}/wiki/good-luck/">{escape(t["good_luck"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000002" href="/{lang}/wiki/bad-luck/">{escape(t["bad_luck"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000004" href="/{lang}/wiki/bad/">{escape(t["bad"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000005" href="/{lang}/wiki/relative/">{escape({"en": "Relative", "vi": "Tương đối", "fr": "Relatif"}[lang])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000006" href="/{lang}/wiki/absolute/">{escape({"en": "Absolute", "vi": "Tuyệt đối", "fr": "Absolu"}[lang])}</a> · '
        f'<a href="/{lang}/wiki/">{escape(t["wiki_hub"])}</a> · '
        f'<a href="/{lang}/learn/math/">{escape(t["learn_math"])}</a></p>',
        f"<p>{escape(t['related_core'])}</p>",
        f"<p>{escape(t['related_disc'])}</p>",
    ])
    if story_links:
        result.extend(f"<p>{s}</p>" for s in story_links)
    result.append(heading(t["references"]))
    result.extend(
        f'<p><a href="{escape(url, quote=True)}">{escape(title)}</a></p>'
        for title, url in SOURCES.values())
    result.extend([
        heading(t["discussion"], ' class="wiki-interactive"'),
        f'<p class="wiki-interactive"><a href="#wiki-discussion">{escape(t["invite"])}</a></p>',
        heading(t["history"]),
        f"<p>{escape(t['versions'])}</p>",
        f"<p>{_inline(t['principle'])}</p>",
    ])
    return "".join(result)



