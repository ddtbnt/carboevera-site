"""Public V1.0 Bad Luck entry for the shared Wiki reader.

Canonical concept CE-CON-000002. Original CarboEvera definition
(epistemic status: proposed), informed by established knowledge; not an
established scientific fact. Traditions are presented in their own
contexts, never as scientific proof of a mechanism of luck.
"""
import re
from html import escape

VERSION = "1.0"
DEFINITION = {
    "en": "Bad luck is a chance outcome that has actually occurred, judged by the subject to be harmful to themselves, arising from the interaction of relationships and conditions not entirely within the subject's control, in light of the subject's needs, goals, and circumstances at the time the event occurs.",
    "vi": "Xui xẻo là một kết quả ngẫu nhiên đã thực sự xảy ra, được chủ thể đánh giá là gây bất lợi cho chính mình, hình thành từ sự tương tác giữa các mối liên hệ và điều kiện không hoàn toàn nằm trong khả năng kiểm soát của chủ thể, xét theo nhu cầu, mục tiêu và hoàn cảnh của chủ thể tại thời điểm xảy ra sự việc.",
    "fr": "La malchance est un résultat aléatoire qui s'est effectivement produit, jugé par le sujet comme nuisible pour lui-même, né de l'interaction de relations et de conditions qui ne sont pas entièrement sous le contrôle du sujet, au regard de ses besoins, de ses buts et de ses circonstances au moment où l'événement se produit.",
}
SOURCES = {
    "aristotle": ("Aristotle, Physics, Book II — Chance and spontaneity", "https://classics.mit.edu/Aristotle/physics.2.ii.html"),
    "epicurus": ("Epicurus, Letter to Menoeceus", "https://classics.mit.edu/Epicurus/menoec.html"),
    "epictetus": ("Epictetus, Enchiridion, Chapter 1", "https://epictetus-enchiridion.org/en/quotes/what-is-up-to-us/"),
    "iep": ("Internet Encyclopedia of Philosophy, “Luck”", "https://iep.utm.edu/luck/"),
    "sep_moral": ("Stanford Encyclopedia of Philosophy, “Moral Luck”", "https://plato.stanford.edu/entries/moral-luck/"),
    "sep_justice": ("Stanford Encyclopedia of Philosophy, “Justice and Bad Luck”", "https://plato.stanford.edu/entries/justice-bad-luck/"),
    "sep_engels": ("Stanford Encyclopedia of Philosophy, “Friedrich Engels”", "https://plato.stanford.edu/entries/engels/"),
    "routledge": ("Routledge Encyclopedia of Philosophy, “Dialectical Materialism” (article summary)", "https://www.rep.routledge.com/articles/thematic/dialectical-materialism/"),
    "sep_hegel": ("Stanford Encyclopedia of Philosophy, “Hegel's Dialectics”", "https://plato.stanford.edu/entries/hegel-dialectics/"),
    "sivaka": ("Saṃyutta Nikāya 36.21, Sivaka Sutta, translated by Bhikkhu Bodhi (SuttaCentral)", "https://suttacentral.net/sn36.21/en/bodhi"),
    "ecclesiastes": ("Ecclesiastes 9:11–12, New International Version", "https://www.biblegateway.com/passage/?search=Ecclesiastes+9%3A11-12&version=NIV"),
    "job": ("Job 1–2, New International Version", "https://www.biblegateway.com/passage/?search=Job+1-2&version=NIV"),
    "gita": ("Bhagavad Gita 2.47", "https://www.bhagavadgita.org.in/Chapters/2/47"),
    "analects": ("The Analects, Book XII (Legge translation, Wikisource)", "https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/XII"),
    "huainanzi": ("Huainanzi, Ren Jian Xun — the old man at the frontier (Chinese Text Project)", "https://ctext.org/huainanzi/ren-jian-xun"),
    "nist": ("NIST/SEMATECH e-Handbook of Statistical Methods — Binomial Distribution", "https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm"),
    "psu": ("Pennsylvania State University — Law of Large Numbers", "https://online.stat.psu.edu/stat100/Lesson07"),
    "tk1974": ("Tversky & Kahneman (1974), Judgment under Uncertainty: Heuristics and Biases, Science", "https://doi.org/10.1126/science.185.4157.1124"),
    "kr1998": ("Kahneman & Riepe (1998), Aspects of Investor Psychology, The Journal of Portfolio Management", "https://doi.org/10.3905/jpm.1998.409643"),
}
EN = {
 "domains": "Knowledge domains: Philosophy · Probability and Statistics · Psychology · Ethics · Sociology · Physics · Risk Science",
 "status": "Epistemic status: original CarboEvera definition (proposed), informed by established philosophical and scientific knowledge — not an established scientific fact.",
 "definition": "1. Original Definition",
 "central": "**The central idea:** Bad luck is not an independent force. It describes how an outcome relates to a person and their conditions; it can have entirely ordinary causes.",
 "sections": [
  ("2. In Simple Words", [
    ("p", "Rain after drought may save a farmer's crops and ruin an outdoor wedding: the same event, opposite evaluations. Two students travel to the same examination; one meets a road closure caused by an accident and arrives late. The event has objective causes; its consequences are unfavorable for that student."),
  ]),
  ("3. Understanding the Concept", [
    ("h3", "3.1. An actual unfavorable outcome"),
    ("p", "Fear of harm, exposure to risk, or a bad omen is not itself bad luck; something unfavorable must actually happen or exist."),
    ("h3", "3.2. Unfavorable consequences"),
    ("p", "The harm must be real in light of the person's needs and goals. Long-term re-evaluation is possible — a lost opportunity may later open a better path — without romanticizing suffering: later benefit does not erase earlier harm."),
    ("h3", "3.3. Interacting conditions"),
    ("p", "Natural and biological processes, social and historical circumstances, individual decisions, other people's actions, random events, and technical-organizational conditions interact. No single factor need explain the whole outcome."),
    ("h3", "3.4. Limited control"),
    ("p", "People influence many conditions without controlling all of them. Preparation reduces some risks; it cannot command weather, other drivers, or every failure in a complex system."),
    ("h3", "3.5. Historical and temporal context"),
    ("p", "What is harmful at one moment may be neutral or useful later, and the reverse. Any evaluation is tied to circumstances and to a time horizon."),
    ("h3", "3.6. Degree of unpredictability and borderline cases"),
    ("p", "Bad luck usually involves some unpredictability or lack of control, but borderline cases exist: a foreseeable consequence of a chosen risk is better described as a realized risk or a poor decision than as bad luck, while a foreseeable harm imposed by conditions one cannot change may still be misfortune."),
  ]),
  ("4. Scientific Perspective", [
    ("h3", "4.1. Probability"),
    ("p", "For a fair die, P(6) = 1/6, and independent rolls do not remember previous results — see the [NIST/SEMATECH e-Handbook](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm). Probability quantifies uncertainty under assumptions; it does not name a force of misfortune."),
    ("h3", "4.2. Causality and complex systems"),
    ("p", "A storm's damage emerges from meteorology, geography, infrastructure, warning systems, and human settlement. Being unpredictable in detail does not mean having no cause."),
    ("h3", "4.3. Psychology"),
    ("p", "Negativity bias, hindsight bias, confirmation bias, and attribution errors shape how misfortune is perceived and remembered — the heuristics-and-biases research program begins with [Tversky & Kahneman (1974)](https://doi.org/10.1126/science.185.4157.1124); [Kahneman & Riepe (1998)](https://doi.org/10.3905/jpm.1998.409643) applies related psychology to investor judgment. Recognizing bias does not mean denying real misfortune; it means interpreting it more carefully."),
    ("h3", "4.4. Risk and vulnerability"),
    ("p", "The same flood does different amounts of harm depending on drainage, housing quality, income, and emergency capacity. Much apparent bad luck is preventable vulnerability: risk can often be reduced even when the triggering event cannot be prevented."),
    ("h3", "4.5. Moral responsibility"),
    ("p", "Outcomes, intentions, decisions, and responsibility must be separated; misfortune alone proves neither that someone is at fault nor that they deserve it — see [moral luck](https://plato.stanford.edu/entries/moral-luck/) and [justice and bad luck](https://plato.stanford.edu/entries/justice-bad-luck/)."),
  ]),
  ("5. Philosophical Perspectives", [
    ("h3", "5.1. Ancient Greek philosophy"),
    ("p", "**Aristotle** treats chance (tyche) and spontaneity (automaton) as incidental causes in [Physics, Book II](https://classics.mit.edu/Aristotle/physics.2.ii.html): causal processes intersect without the outcome being anyone's purpose. **Epicurus**, in the [Letter to Menoeceus](https://classics.mit.edu/Epicurus/menoec.html), distinguishes necessity, chance, and human agency against all-governing destiny. **Epictetus**, in [Enchiridion, Chapter 1](https://epictetus-enchiridion.org/en/quotes/what-is-up-to-us/), separates what depends on us from what does not — a practical boundary, not passivity."),
    ("h3", "5.2. Dialectical materialism"),
    ("p", "From Heraclitus on change and interconnection, through [Hegel's dialectics](https://plato.stanford.edu/entries/hegel-dialectics/), to Marx and Engels on material conditions people do not choose ([Stanford Encyclopedia of Philosophy, “Friedrich Engels”](https://plato.stanford.edu/entries/engels/); [Routledge Encyclopedia of Philosophy, “Dialectical Materialism”](https://www.rep.routledge.com/articles/thematic/dialectical-materialism/)) and Lenin on examining material conditions rather than appearances: misfortune is analyzed through objective conditions, causal processes, contingency, and human activity in historical context."),
    ("p", "**CarboEvera synthesis.** Ask: What material conditions made this harm possible? Which risks were reducible, by whom, at what cost? How did inequality decide who was exposed and who was protected? What remained genuinely contingent? Bad luck must not hide preventable structural causes."),
    ("h3", "5.3. Moral luck: Nagel and Williams"),
    ("p", "The modern debate associated with Thomas Nagel and Bernard Williams distinguishes resultant luck (how actions turn out), circumstantial luck (the situations one faces), constitutive luck (the character and dispositions one has), and causal luck (how one's actions are determined by prior conditions) — surveyed in the [Stanford Encyclopedia of Philosophy entry on moral luck](https://plato.stanford.edu/entries/moral-luck/) and the [Internet Encyclopedia of Philosophy entry on luck](https://iep.utm.edu/luck/)."),
  ]),
  ("6. Wisdom Across Religions and Civilizations", [
    ("p", "Traditions are presented in their own contexts, without merging them into one doctrine and without treating them as scientific evidence for a mechanism of luck."),
    ("h3", "6.1. Buddhism — the Sivaka Sutta"),
    ("p", "The [Sivaka Sutta (SN 36.21)](https://suttacentral.net/sn36.21/en/bodhi) rejects explaining every pleasant or painful feeling solely by past action, listing multiple conditions including bodily disorders, climate, carelessness, injury, and kamma. Suffering is not proof of deserving it."),
    ("h3", "6.2. Christianity and Judaism — Ecclesiastes and Job"),
    ("p", "[Ecclesiastes 9:11–12](https://www.biblegateway.com/passage/?search=Ecclesiastes+9%3A11-12&version=NIV) observes that success does not always follow strength or skill. [Job 1–2](https://www.biblegateway.com/passage/?search=Job+1-2&version=NIV) presents profound suffering that is not equated with the sufferer's sin."),
    ("h3", "6.3. Hinduism — Bhagavad Gita 2.47"),
    ("p", "[Bhagavad Gita 2.47](https://www.bhagavadgita.org.in/Chapters/2/47) teaches action according to duty without attachment to outcomes: uncertainty does not excuse inaction, and outcomes are not fully ours to command."),
    ("h3", "6.4. Confucianism — the Analects"),
    ("p", "The [Analects](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/XII) emphasize ren (humaneness) and yi (rightness) in conduct amid circumstances one cannot determine: character and relationships can still be cultivated."),
    ("h3", "6.5. Taoism — the old man at the frontier"),
    ("p", "The Huainanzi story of the old man at the frontier ([Ren Jian Xun, Chinese Text Project](https://ctext.org/huainanzi/ren-jian-xun)) shows fortune and misfortune turning into each other over time. Its lesson is epistemic humility — not that every tragedy is a disguised blessing."),
    ("table", [["Tradition", "Distinct emphasis"],
               ["Buddhism", "Multiple conditions; suffering is not proof of deserving"],
               ["Ecclesiastes / Job", "Success is not guaranteed; suffering is not equated with sin"],
               ["Bhagavad Gita", "Duty without attachment to outcomes"],
               ["Confucianism", "Ren and yi in conduct amid undetermined circumstances"],
               ["Taoism (Huainanzi)", "Fortune and misfortune transform; epistemic humility"]]),
  ]),
  ("7. Mathematical Principles Related to Bad Luck", [
    ("h3", "7.1. Rare events"),
    ("formula", "P(6, 6, 6) = (1/6)³ = 1/216"),
    ("p", "Rare sequences occur given enough trials; rarity alone does not imply a hidden force or a personal curse."),
    ("h3", "7.2. Bayes' theorem"),
    ("formula", "P(A|B) = P(B|A) · P(A) / P(B)"),
    ("p", "New evidence updates probabilities: an apparently freak failure may become explicable once maintenance history or base rates are known."),
    ("h3", "7.3. Expected value"),
    ("formula", "0.9 × (−100) + 0.1 × (500) = −40"),
    ("p", "A gamble with negative expected value remains a poor decision even when it occasionally wins; a single bad outcome does not by itself prove a decision was wrong."),
    ("h3", "7.4. Independence and the gambler's fallacy"),
    ("p", "Independent events have no memory: a run of losses does not make a win due, and a run of wins does not make a loss due."),
    ("h3", "7.5. Law of Large Numbers"),
    ("p", "Averages of many independent observations stabilize toward expected values — see [Penn State on the Law of Large Numbers](https://online.stat.psu.edu/stat100/Lesson07). Short-run streaks, good or bad, are expected under randomness."),
    ("h3", "7.6. Regression toward the mean"),
    ("p", "Extreme measurements tend to be followed by less extreme ones. Improvement after a terrible period, or decline after an exceptional one, need not signal a change in anyone's luck."),
    ("h3", "7.7. Sensitive dependence (the butterfly effect)"),
    ("p", "In some nonlinear systems small differences amplify over time, limiting long-range prediction. This is a statement about models and measurement, not a license to attribute every misfortune to tiny causes or fate."),
    ("p", "None of these principles proves that anyone is permanently unlucky, or that bad luck is handed out according to moral merit."),
  ]),
  ("8. Synthesis and Critical Analysis", [
    ("table", [["Dimension", "Central question"],
               ["Objective conditions", "What actually happened?"],
               ["Causality", "Which processes produced the harm?"],
               ["Contingency", "What could have gone differently?"],
               ["Vulnerability", "Why was this person or system exposed?"],
               ["Agency", "What could be influenced or controlled?"],
               ["Evaluation", "Why was it harmful for this person at this time?"]]),
    ("p", "**Causality.** Misfortune usually has causes; calling it bad luck does not end the investigation. **Responsibility.** Harm, intention, decision quality, and blame are distinct. **Relational.** The same event harms some and benefits others. **Structural inequality.** Exposure and protection vary with social position; calling the result luck can hide preventable causes. **Not personal failure.** Misfortune is not proof of incompetence or unworthiness. **Reduce, not eliminate.** Preparation, insurance, redundancy, and just institutions reduce risk; contingency remains. **Danger of fatalism.** Treating everything as fate blocks prevention and learning."),
  ]),
  ("9. Examples and Counterexamples", [
    ("p", "**Examples.** A farmer suffers a drought despite sound preparation; a technical failure arises from several interacting faults; two equally capable students have unequal access to opportunities; a careful experiment fails but still yields knowledge; a poor decision turns out badly because a foreseeable risk came true."),
    ("p", "**Counterexamples.** A salary paid as agreed is not bad luck; an imagined disaster that never occurs is anxiety, not misfortune; an object tied to superstition has no demonstrated causal effect; a foreseeable maintenance failure is negligence or organizational failure, not pure bad luck."),
  ]),
  ("10. What We Still Don't Know", [
    ("ul", ["Must bad luck be improbable, or can a common harm count?",
            "Can an event be bad luck if the person never learns of the harm?",
            "Where does a realized risk end and bad luck begin?",
            "Can the same outcome be bad luck now and good luck later for the same person?",
            "How should preventable vulnerability change the label we use?",
            "How much misfortune is attributable to agency, inheritance, and social structure?",
            "Can exposure to misfortune be fairly compensated without denying responsibility?",
            "Does calling something bad luck help people cope, or does it hinder prevention?",
            "How do cultures differ in attributing misfortune, and with what effects?",
            "What would a just distribution of unavoidable risk look like?"]),
  ]),
 ],
 "related": "11. Related Knowledge",
 "related_core": "Core concepts: Good Luck · Chance · Probability · Causality · Risk · Vulnerability · Uncertainty · Moral Luck · Fate · Responsibility · Resilience · Inequality.",
 "related_disc": "Related disciplines — Philosophy: Ethics and Metaphysics. Mathematics: Probability and Statistics. Psychology: Bias and Attribution. Sociology: Inequality and Opportunity. Physics: Complex Systems. Risk Science: Prevention and Resilience.",
 "chapters": "Related Chapters",
 "chapter_note": "The opening of Saga 1 offers a thematic companion on conditions and outcomes.",
 "saga": "The Star That Made Us",
 "stories": "Related Observatory Stories",
 "good_luck": "Good luck", "good": "Good", "bad": "Bad",
 "wiki_hub": "Wiki knowledge system",
 "learn_math": "Learn Mathematics",
 "references": "12. References and Further Reading",
 "discussion": "Join the Discussion",
 "invite": "Send a counterexample or a source correction",
 "history": "13. Definition History",
 "versions": "Version 0.1: described bad luck as an unfavorable chance outcome perceived by the subject. Version 1.0: defines bad luck through interacting conditions, partial control, vulnerability, and relational evaluation, with scientific, philosophical, religious, and mathematical analysis.",
 "principle": "**CarboEvera Editorial Principle.** Understand causes, recognize constraints, reduce preventable risks, respond responsibly.",
 "relationship": "14. Relationship Between Good Luck and Bad Luck",
 "relationship_body": [
    ("p", "Good luck and bad luck are relational opposites: the same event can be favorable for one person and harmful for another, and evaluations can transform over time. Transformation does not mean suffering was beneficial or deserved."),
    ("table", [["Event", "Favorable for", "Harmful for"],
               ["Rain after drought", "Farmer with dying crops", "Outdoor wedding that afternoon"],
               ["Market price rise", "Seller holding stock", "Buyer with fixed budget"],
               ["Technology disruption", "New entrants and users", "Workers in displaced roles"],
               ["Event cancellation", "Organizer avoiding unsafe conditions", "Travelers who already paid"]]),
  ],
}
VI = {
 "domains": "Lĩnh vực tri thức: Triết học · Xác suất và Thống kê · Tâm lý học · Đạo đức học · Xã hội học · Vật lý · Khoa học rủi ro",
 "status": "Trạng thái nhận thức: định nghĩa gốc CarboEvera (đề xuất), dựa trên tri thức triết học và khoa học đã được xác lập — không phải một sự thật khoa học đã được xác lập.",
 "definition": "1. Định nghĩa nguyên bản",
 "central": "**Ý tưởng trung tâm:** Xui xẻo không phải một lực độc lập. Đó là cách mô tả quan hệ giữa một kết quả với một con người và điều kiện của họ; nó có thể có nguyên nhân hoàn toàn thông thường.",
 "sections": [
  ("2. Hiểu đơn giản", [
    ("p", "Mưa sau hạn hán có thể cứu cây trồng của nông dân và làm hỏng đám cưới ngoài trời: cùng sự việc, đánh giá trái ngược. Hai học sinh đi thi ở cùng một nơi; một em gặp đoạn đường bị phong tỏa vì tai nạn nên đến muộn. Sự việc có nguyên nhân khách quan, còn hệ quả thì bất lợi cho em học sinh đó."),
  ]),
  ("3. Hiểu khái niệm", [
    ("h3", "3.1. Một kết quả bất lợi có thật"),
    ("p", "Nỗi sợ bị tổn hại, việc đối mặt với rủi ro hay một điềm xấu tự chúng không phải là xui xẻo; điều bất lợi phải thật sự xảy ra hoặc tồn tại."),
    ("h3", "3.2. Hệ quả bất lợi"),
    ("p", "Tổn hại phải có thật xét theo nhu cầu và mục tiêu của người đó. Về lâu dài, ta có thể đánh giá lại, vì một cơ hội đã mất có thể mở ra con đường tốt hơn. Nhưng không nên lãng mạn hóa khổ đau: lợi ích về sau không xóa đi tổn hại trước đó."),
    ("h3", "3.3. Những điều kiện tương tác"),
    ("p", "Quá trình tự nhiên và sinh học, hoàn cảnh xã hội và lịch sử, quyết định cá nhân, hành động của người khác, sự việc ngẫu nhiên và điều kiện kỹ thuật-tổ chức tương tác với nhau. Không yếu tố đơn lẻ nào nhất thiết giải thích toàn bộ."),
    ("h3", "3.4. Kiểm soát hạn chế"),
    ("p", "Con người có thể tác động đến nhiều điều kiện nhưng không kiểm soát được tất cả. Sự chuẩn bị làm giảm một số rủi ro, nhưng không thể ra lệnh cho thời tiết, cho người lái xe khác hay ngăn mọi hỏng hóc trong một hệ phức tạp."),
    ("h3", "3.5. Bối cảnh lịch sử và thời gian"),
    ("p", "Điều gây hại lúc này có thể trung tính hoặc hữu ích sau này, và ngược lại. Đánh giá luôn gắn với hoàn cảnh và khoảng thời gian được xét."),
    ("h3", "3.6. Mức độ khó đoán và trường hợp biên"),
    ("p", "Xui xẻo thường gồm một phần khó đoán hoặc thiếu kiểm soát, nhưng có trường hợp biên: nếu ta đã chọn một rủi ro và lường trước được hệ quả, nên gọi đó là rủi ro đã thành hiện thực hoặc một quyết định kém, thay vì xui xẻo; còn một tổn hại lường trước được nhưng do những điều kiện không thể thay đổi gây ra vẫn có thể là bất hạnh."),
  ]),
  ("4. Góc nhìn khoa học", [
    ("h3", "4.1. Xác suất"),
    ("p", "Với một con xúc xắc cân đối, P(6) = 1/6, và các lần gieo độc lập không nhớ kết quả trước — xem [sổ tay NIST/SEMATECH](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm). Xác suất định lượng sự bất định dưới những giả định; nó không phải tên gọi của một thế lực gây bất hạnh."),
    ("h3", "4.2. Nhân quả và hệ phức tạp"),
    ("p", "Thiệt hại của một cơn bão nảy sinh từ khí tượng, địa lý, hạ tầng, hệ thống cảnh báo và cách con người định cư. Khó đoán trong chi tiết không có nghĩa là không có nguyên nhân."),
    ("h3", "4.3. Tâm lý học"),
    ("p", "Thiên kiến tiêu cực, thiên kiến nhận thức muộn, thiên kiến xác nhận và lỗi quy kết định hình cách ta nhận thức và ghi nhớ bất hạnh; chương trình nghiên cứu về lối suy nghĩ tắt và thiên kiến (heuristics and biases) bắt đầu với [Tversky & Kahneman (1974)](https://doi.org/10.1126/science.185.4157.1124); [Kahneman & Riepe (1998)](https://doi.org/10.3905/jpm.1998.409643) áp dụng tâm lý học liên quan vào phán đoán của nhà đầu tư. Nhận ra thiên kiến không có nghĩa là phủ nhận bất hạnh có thật, mà là diễn giải nó một cách chặt chẽ hơn."),
    ("h3", "4.4. Rủi ro và tính dễ tổn thương"),
    ("p", "Cùng một trận lụt gây thiệt hại khác nhau tùy hệ thống thoát nước, chất lượng nhà ở, thu nhập và năng lực ứng cứu. Nhiều điều tưởng là xui xẻo thật ra là sự dễ tổn thương có thể phòng ngừa: rủi ro thường vẫn giảm được ngay cả khi không ngăn được sự việc khởi phát."),
    ("h3", "4.5. Trách nhiệm đạo đức"),
    ("p", "Cần tách riêng kết quả, ý định, quyết định và trách nhiệm; bất hạnh tự nó không chứng minh ai có lỗi hay đáng phải chịu — xem [may rủi đạo đức](https://plato.stanford.edu/entries/moral-luck/) và [công bằng và xui xẻo](https://plato.stanford.edu/entries/justice-bad-luck/)."),
  ]),
  ("5. Các góc nhìn triết học", [
    ("h3", "5.1. Triết học Hy Lạp cổ đại"),
    ("p", "**Aristotle** coi ngẫu nhiên (tyche) và tính tự phát (automaton) là nguyên nhân ngẫu hợp trong [Vật lý học, Quyển II](https://classics.mit.edu/Aristotle/physics.2.ii.html): các quá trình nhân quả giao nhau mà kết quả không phải mục đích của ai. **Epicurus**, trong [Thư gửi Menoeceus](https://classics.mit.edu/Epicurus/menoec.html), phân biệt tất yếu, ngẫu nhiên và hành động của con người, đồng thời bác bỏ ý niệm về một định mệnh chi phối tất cả. **Epictetus**, trong [Enchiridion, Chương 1](https://epictetus-enchiridion.org/en/quotes/what-is-up-to-us/), tách điều tùy thuộc vào ta khỏi điều không tùy thuộc vào ta; đó là một ranh giới thực tiễn, không phải thái độ thụ động."),
    ("h3", "5.2. Duy vật biện chứng"),
    ("p", "Từ tư tưởng của Heraclitus về biến đổi và liên kết, qua [biện chứng của Hegel](https://plato.stanford.edu/entries/hegel-dialectics/), tới Marx và Engels về những điều kiện vật chất mà con người không tự chọn ([Stanford Encyclopedia of Philosophy, “Friedrich Engels”](https://plato.stanford.edu/entries/engels/); [Routledge Encyclopedia of Philosophy, “Dialectical Materialism”](https://www.rep.routledge.com/articles/thematic/dialectical-materialism/)) và Lenin về việc xem xét điều kiện vật chất thay vì bề ngoài: bất hạnh được phân tích qua điều kiện khách quan, quá trình nhân quả, tính ngẫu hợp và hoạt động con người trong bối cảnh lịch sử."),
    ("p", "**Tổng hợp CarboEvera.** Hỏi: điều kiện vật chất nào đã khiến tổn hại này có thể xảy ra? Rủi ro nào có thể giảm, ai giảm được, với chi phí nào? Bất bình đẳng khiến ai phải chịu rủi ro nhiều hơn và ai được bảo vệ tốt hơn? Điều gì thật sự là ngẫu hợp? Không nên lấy xui xẻo để che giấu những nguyên nhân cấu trúc có thể phòng ngừa."),
    ("h3", "5.3. May rủi đạo đức: Nagel và Williams"),
    ("p", "Tranh luận hiện đại gắn với Thomas Nagel và Bernard Williams phân biệt may rủi kết quả (hành động diễn ra thế nào), may rủi hoàn cảnh (tình huống phải đối mặt), may rủi cấu thành (tính cách và khuynh hướng có sẵn) và may rủi nhân quả (hành động bị những điều kiện có trước quyết định ra sao); xem phần tổng quan trong [mục may rủi đạo đức của Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/moral-luck/) và [mục Luck của Internet Encyclopedia of Philosophy](https://iep.utm.edu/luck/)."),
  ]),
  ("6. Trí tuệ qua các tôn giáo và nền văn minh", [
    ("p", "Các truyền thống được trình bày trong bối cảnh riêng, không gộp thành một học thuyết và không coi là bằng chứng khoa học về cơ chế may mắn."),
    ("h3", "6.1. Phật giáo — Kinh Sivaka"),
    ("p", "[Kinh Sivaka (SN 36.21)](https://suttacentral.net/sn36.21/en/bodhi) bác bỏ cách giải thích mọi cảm thọ vui hay khổ chỉ bằng hành động quá khứ, và nêu nhiều điều kiện gồm rối loạn thân thể, khí hậu, sự bất cẩn, thương tích và nghiệp. Khổ đau không chứng tỏ người chịu khổ đáng phải chịu như vậy."),
    ("h3", "6.2. Kitô giáo và Do Thái giáo — Truyền Đạo và Gióp"),
    ("p", "[Truyền Đạo 9:11–12](https://www.biblegateway.com/passage/?search=Ecclesiastes+9%3A11-12&version=NIV) nhận xét thành công không phải lúc nào cũng đến theo sức mạnh hay kỹ năng. [Gióp 1–2](https://www.biblegateway.com/passage/?search=Job+1-2&version=NIV) kể về nỗi khổ đau sâu sắc mà không quy cho tội lỗi của người chịu khổ."),
    ("h3", "6.3. Ấn Độ giáo — Bhagavad Gita 2.47"),
    ("p", "[Bhagavad Gita 2.47](https://www.bhagavadgita.org.in/Chapters/2/47) dạy hành động theo bổn phận mà không dính mắc vào kết quả: sự bất định không phải lý do để không hành động, và kết quả không hoàn toàn do ta quyết định."),
    ("h3", "6.4. Nho giáo — Luận Ngữ"),
    ("p", "[Luận Ngữ](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/XII) nhấn mạnh nhân (ren) và nghĩa (yi) trong cách hành xử giữa những hoàn cảnh ta không quyết định được: phẩm hạnh và các mối quan hệ vẫn có thể được vun đắp."),
    ("h3", "6.5. Đạo giáo — ông lão biên giới"),
    ("p", "Câu chuyện ông lão biên giới trong Hoài Nam Tử ([Ren Jian Xun, Chinese Text Project](https://ctext.org/huainanzi/ren-jian-xun)) cho thấy phúc họa chuyển hóa theo thời gian. Bài học ở đây là sự khiêm tốn về nhận thức, không phải ý rằng mọi bi kịch đều là phúc trá hình."),
    ("table", [["Truyền thống", "Nhấn mạnh riêng"],
               ["Phật giáo", "Nhiều điều kiện; khổ đau không phải bằng chứng đáng chịu"],
               ["Truyền Đạo / Gióp", "Thành công không bảo đảm; khổ đau không đồng nghĩa tội"],
               ["Bhagavad Gita", "Bổn phận không dính mắc kết quả"],
               ["Nho giáo", "Nhân và nghĩa trong hành xử giữa hoàn cảnh chưa định"],
               ["Đạo giáo (Hoài Nam Tử)", "Phúc họa chuyển hóa; khiêm tốn nhận thức"]]),
  ]),
  ("7. Nguyên lý toán học liên quan đến xui xẻo", [
    ("h3", "7.1. Sự việc hiếm"),
    ("formula", "P(6, 6, 6) = (1/6)³ = 1/216"),
    ("p", "Một chuỗi hiếm vẫn xảy ra khi số lần thử đủ nhiều; bản thân sự hiếm hoi không hàm ý một lực ẩn hay một lời nguyền nào."),
    ("h3", "7.2. Định lý Bayes"),
    ("formula", "P(A|B) = P(B|A) · P(A) / P(B)"),
    ("p", "Bằng chứng mới giúp cập nhật xác suất: một hỏng hóc tưởng như kỳ quái có thể giải thích được khi biết lịch sử bảo trì hay tỉ lệ nền."),
    ("h3", "7.3. Giá trị kỳ vọng"),
    ("formula", "0,9 × (−100) + 0,1 × (500) = −40"),
    ("p", "Một canh bạc có kỳ vọng âm vẫn là quyết định kém dù thỉnh thoảng thắng; một kết quả xấu đơn lẻ tự nó không chứng minh quyết định là sai."),
    ("h3", "7.4. Tính độc lập và ngụy biện con bạc"),
    ("p", "Các sự việc độc lập không có trí nhớ: thua nhiều lần liên tiếp không có nghĩa là sắp đến lượt thắng, và thắng nhiều lần liên tiếp cũng không có nghĩa là sắp đến lượt thua."),
    ("h3", "7.5. Luật số lớn"),
    ("p", "Trung bình của nhiều quan sát độc lập ổn định về giá trị kỳ vọng — xem [Penn State về Luật số lớn](https://online.stat.psu.edu/stat100/Lesson07). Trong ngắn hạn, những chuỗi tốt hay xấu là điều bình thường của ngẫu nhiên."),
    ("h3", "7.6. Hồi quy về trung bình"),
    ("p", "Sau một kết quả đo cực đoan thường là một kết quả ít cực đoan hơn. Sự cải thiện sau giai đoạn tệ, hay sự sa sút sau giai đoạn xuất sắc, không nhất thiết báo hiệu vận may đã đổi chiều."),
    ("h3", "7.7. Phụ thuộc nhạy (hiệu ứng cánh bướm)"),
    ("p", "Trong một số hệ phi tuyến, khác biệt nhỏ được khuếch đại theo thời gian, làm hạn chế khả năng dự đoán dài hạn. Đây là nhận định về mô hình và đo lường; nó không cho phép ta quy mọi bất hạnh về một nguyên nhân nhỏ hay định mệnh."),
    ("p", "Không nguyên lý nào trong số này chứng minh có người mang sẵn sự xui xẻo vĩnh viễn, hay xui xẻo được phân bổ theo mức độ xứng đáng về đạo đức."),
  ]),
  ("8. Tổng hợp và phân tích phê phán", [
    ("table", [["Chiều phân tích", "Câu hỏi trung tâm"],
               ["Điều kiện khách quan", "Điều gì thật sự đã xảy ra?"],
               ["Nhân quả", "Quá trình nào tạo ra tổn hại?"],
               ["Tính ngẫu hợp", "Điều gì đã có thể diễn ra theo cách khác?"],
               ["Tính dễ tổn thương", "Vì sao người hay hệ thống này phải hứng chịu?"],
               ["Chủ thể", "Người trong cuộc tác động hay kiểm soát được điều gì?"],
               ["Đánh giá", "Vì sao nó gây hại cho người này vào lúc này?"]]),
    ("p", "**Nhân quả.** Bất hạnh thường có nguyên nhân; gọi đó là xui xẻo không có nghĩa là ngừng tìm hiểu. **Trách nhiệm.** Cần phân biệt tổn hại, ý định, chất lượng quyết định và trách nhiệm. **Quan hệ.** Cùng một sự việc có thể gây hại cho người này và có lợi cho người khác. **Bất bình đẳng cấu trúc.** Mức độ hứng chịu rủi ro và được bảo vệ khác nhau theo vị trí xã hội; gọi kết quả là may rủi có thể che khuất những nguyên nhân phòng ngừa được. **Không phải thất bại cá nhân.** Bất hạnh không chứng minh ai đó bất tài hay không xứng đáng. **Giảm, không loại bỏ.** Sự chuẩn bị, bảo hiểm, dự phòng và các thể chế công bằng làm giảm rủi ro, nhưng yếu tố ngẫu hợp vẫn còn. **Nguy cơ định mệnh luận.** Coi mọi thứ là số phận sẽ cản trở việc phòng ngừa và học hỏi."),
  ]),
  ("9. Ví dụ và phản ví dụ", [
    ("p", "**Ví dụ.** Người nông dân gặp hạn hán dù đã chuẩn bị tốt; một hỏng hóc kỹ thuật nảy sinh khi nhiều thành phần lỗi tương tác với nhau; hai học sinh năng lực ngang nhau nhưng cơ hội không như nhau; một thí nghiệm cẩn thận thất bại nhưng vẫn đem lại tri thức; một quyết định kém dẫn đến kết quả xấu vì rủi ro đã lường trước thành hiện thực."),
    ("p", "**Phản ví dụ.** Tiền lương nhận đúng theo hợp đồng không phải là xui xẻo; một thảm họa chỉ có trong tưởng tượng là nỗi lo âu, không phải bất hạnh; đồ vật mê tín không có tác động nhân quả nào được chứng minh; hỏng hóc do thiếu bảo trì mà ai cũng lường trước được là tắc trách hoặc lỗi của tổ chức, không phải xui xẻo thuần túy."),
  ]),
  ("10. Những điều còn chưa biết", [
    ("ul", ["Xui xẻo có nhất thiết phải hiếm, hay một tổn hại phổ biến cũng được tính?",
            "Một sự việc có thể là xui xẻo nếu người trong cuộc không bao giờ biết đến tổn hại không?",
            "Đâu là ranh giới giữa rủi ro đã thành hiện thực và xui xẻo?",
            "Cùng một kết quả có thể là xui xẻo lúc này nhưng là may mắn về sau với cùng một người không?",
            "Khi sự dễ tổn thương vốn có thể phòng ngừa, ta có nên dùng một tên gọi khác không?",
            "Bất hạnh đến từ hành động cá nhân, hoàn cảnh thừa hưởng và cấu trúc xã hội ở mức độ nào?",
            "Có thể bù đắp công bằng cho người phải chịu nhiều bất hạnh mà không phủ nhận trách nhiệm không?",
            "Gọi một điều là xui xẻo giúp ta ứng phó hay lại cản trở việc phòng ngừa?",
            "Các nền văn hóa giải thích nguyên nhân của bất hạnh khác nhau ra sao, và điều đó có tác động gì?",
            "Phân bổ công bằng những rủi ro không thể tránh sẽ như thế nào?"]),
  ]),
 ],
 "related": "11. Tri thức liên quan",
 "related_core": "Khái niệm cốt lõi: May mắn · Ngẫu nhiên · Xác suất · Nhân quả · Rủi ro · Tính dễ tổn thương · Bất định · May rủi đạo đức · Định mệnh · Trách nhiệm · Khả năng phục hồi · Bất bình đẳng.",
 "related_disc": "Lĩnh vực liên quan — Triết học: Đạo đức học và Siêu hình học. Toán học: Xác suất và Thống kê. Tâm lý học: Thiên kiến và Quy kết. Xã hội học: Bất bình đẳng và Cơ hội. Vật lý: Hệ phức tạp. Khoa học rủi ro: Phòng ngừa và Phục hồi.",
 "chapters": "Chương truyện liên quan",
 "chapter_note": "Phần mở đầu Saga 1 gợi suy nghĩ về điều kiện và kết quả.",
 "saga": "Ngôi sao đã tạo nên chúng ta",
 "stories": "Truyện Tản mạn liên quan",
 "good_luck": "May mắn", "good": "Tốt", "bad": "Xấu",
 "wiki_hub": "Hệ tri thức Wiki",
 "learn_math": "Học Toán",
 "references": "12. Tài liệu tham khảo và đọc thêm",
 "discussion": "Tham gia thảo luận",
 "invite": "Gửi ví dụ phản biện hoặc đính chính nguồn",
 "history": "13. Lịch sử định nghĩa",
 "versions": "Phiên bản 0.1: mô tả xui xẻo là kết quả ngẫu nhiên bất lợi mà chủ thể cảm nhận. Phiên bản 1.0: định nghĩa xui xẻo qua điều kiện tương tác, kiểm soát một phần, tính dễ tổn thương và đánh giá quan hệ, với phân tích khoa học, triết học, tôn giáo và toán học.",
 "principle": "**Nguyên tắc biên tập CarboEvera.** Hiểu nguyên nhân, nhận ra ràng buộc, giảm rủi ro phòng ngừa được, ứng phó có trách nhiệm.",
 "relationship": "14. Quan hệ giữa May mắn và Xui xẻo",
 "relationship_body": [
    ("p", "May mắn và xui xẻo là đối cực quan hệ: cùng sự việc có thể thuận lợi cho người này, gây hại cho người khác, và đánh giá có thể chuyển hóa theo thời gian. Chuyển hóa không có nghĩa khổ đau là có lợi hay đáng chịu."),
    ("table", [["Sự việc", "Thuận lợi cho", "Gây hại cho"],
               ["Mưa sau hạn hán", "Nông dân cây sắp chết", "Đám cưới ngoài trời chiều đó"],
               ["Giá thị trường tăng", "Người bán giữ hàng", "Người mua ngân sách cố định"],
               ["Đứt gãy công nghệ", "Người mới vào và người dùng", "Lao động ở vai trò bị thay thế"],
               ["Hủy sự kiện", "Ban tổ chức tránh điều kiện không an toàn", "Khách đã trả tiền đi lại"]]),
  ],
}
FR = {
 "domains": "Domaines de connaissance : Philosophie · Probabilités et statistiques · Psychologie · Éthique · Sociologie · Physique · Science du risque",
 "status": "Statut épistémique : définition originale CarboEvera (proposée), nourrie de connaissances établies — ce n'est pas un fait scientifique établi.",
 "definition": "1. Définition originale",
 "central": "**L'idée centrale :** la malchance n'est pas une force indépendante. Elle décrit le rapport entre un résultat, une personne et ses conditions ; elle peut avoir des causes entièrement ordinaires.",
 "sections": [
  ("2. En mots simples", [("p", "La pluie après la sécheresse peut sauver les cultures d'un agriculteur et gâcher un mariage en plein air : même événement, évaluations opposées. Deux élèves se rendent au même examen ; l'un rencontre une route fermée à cause d'un accident et arrive en retard. L'événement a des causes objectives ; ses conséquences sont défavorables pour cet élève.")]),
  ("3. Comprendre le concept", [
    ("h3", "3.1. Un résultat défavorable réel"), ("p", "Peur du dommage, exposition au risque ou mauvais présage ne sont pas en soi de la malchance ; quelque chose de défavorable doit réellement arriver ou exister."),
    ("h3", "3.2. Conséquences défavorables"), ("p", "Le dommage doit être réel au regard des besoins et des buts. Une réévaluation à long terme est possible — une occasion perdue peut ouvrir une meilleure voie — sans romantiser la souffrance : un bénéfice ultérieur n'efface pas le dommage antérieur."),
    ("h3", "3.3. Conditions en interaction"), ("p", "Processus naturels et biologiques, circonstances sociales et historiques, décisions individuelles, actions d'autrui, événements aléatoires et conditions technico-organisationnelles interagissent. Aucun facteur unique n'explique nécessairement l'ensemble."),
    ("h3", "3.4. Contrôle limité"), ("p", "On influence beaucoup de conditions sans toutes les contrôler. La préparation réduit certains risques ; elle ne commande ni la météo, ni les autres conducteurs, ni chaque défaillance d'un système complexe."),
    ("h3", "3.5. Contexte historique et temporel"), ("p", "Ce qui nuit à un moment peut être neutre ou utile plus tard, et inversement. L'évaluation est liée aux circonstances et à l'horizon temporel."),
    ("h3", "3.6. Degré d'imprévisibilité et cas limites"), ("p", "La malchance comporte habituellement une part d'imprévisibilité ou de manque de contrôle, mais il existe des cas limites : la conséquence prévisible d'un risque choisi se décrit mieux comme risque réalisé ou mauvaise décision, tandis qu'un dommage prévisible imposé par des conditions inchangables peut rester un malheur."),
  ]),
  ("4. Perspective scientifique", [
    ("h3", "4.1. Probabilité"), ("p", "Pour un dé équilibré, P(6) = 1/6, et les lancers indépendants n'ont pas de mémoire — voir le [manuel NIST/SEMATECH](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm). La probabilité quantifie l'incertitude sous des hypothèses ; elle ne nomme pas une force du malheur."),
    ("h3", "4.2. Causalité et systèmes complexes"), ("p", "Les dommages d'une tempête naissent de la météorologie, de la géographie, des infrastructures, des alertes et de l'habitat. Imprévisible dans le détail ne signifie pas sans cause."),
    ("h3", "4.3. Psychologie"), ("p", "Biais de négativité, biais rétrospectif, biais de confirmation et erreurs d'attribution façonnent la perception du malheur — le programme des heuristiques et biais commence avec [Tversky & Kahneman (1974)](https://doi.org/10.1126/science.185.4157.1124) ; [Kahneman & Riepe (1998)](https://doi.org/10.3905/jpm.1998.409643) applique une psychologie voisine au jugement des investisseurs. Reconnaître les biais ne nie pas le malheur réel ; cela discipline son interprétation."),
    ("h3", "4.4. Risque et vulnérabilité"), ("p", "La même inondation nuit différemment selon drainage, qualité du logement, revenu et capacité d'urgence. Beaucoup de malchance apparente est une vulnérabilité évitable : le risque se réduit souvent même quand l'événement déclencheur ne peut être empêché."),
    ("h3", "4.5. Responsabilité morale"), ("p", "Résultats, intentions, décisions et responsabilité doivent être séparés ; le malheur seul ne prouve ni faute ni mérite — voir [chance morale](https://plato.stanford.edu/entries/moral-luck/) et [justice et malchance](https://plato.stanford.edu/entries/justice-bad-luck/)."),
  ]),
  ("5. Perspectives philosophiques", [
    ("h3", "5.1. Philosophie grecque antique"),
    ("p", "**Aristote** traite hasard (tychè) et spontanéité (automaton) comme causes accidentelles dans la [Physique, livre II](https://classics.mit.edu/Aristotle/physics.2.ii.html). **Épicure**, dans la [Lettre à Ménécée](https://classics.mit.edu/Epicurus/menoec.html), distingue nécessité, hasard et action humaine contre un destin tout-puissant. **Épictète**, dans le [Manuel, chapitre 1](https://epictetus-enchiridion.org/en/quotes/what-is-up-to-us/), sépare ce qui dépend de nous de ce qui n'en dépend pas — frontière pratique, non passivité."),
    ("h3", "5.2. Matérialisme dialectique"),
    ("p", "D'Héraclite sur changement et interconnexion, via la [dialectique de Hegel](https://plato.stanford.edu/entries/hegel-dialectics/), à Marx et Engels sur les conditions matérielles non choisies ([Stanford Encyclopedia of Philosophy, « Friedrich Engels »](https://plato.stanford.edu/entries/engels/) ; [Routledge Encyclopedia of Philosophy, « Dialectical Materialism »](https://www.rep.routledge.com/articles/thematic/dialectical-materialism/)) et Lénine sur l'examen des conditions matérielles plutôt que des apparences : le malheur s'analyse par conditions objectives, processus causaux, contingence et activité humaine en contexte historique."),
    ("p", "**Synthèse CarboEvera.** Quelles conditions matérielles ont rendu ce dommage possible ? Quels risques étaient réductibles, par qui, à quel coût ? Comment l'inégalité a-t-elle distribué exposition et protection ? Que restait-il véritablement contingent ? La malchance ne doit pas cacher des causes structurelles évitables."),
    ("h3", "5.3. Chance morale : Nagel et Williams"),
    ("p", "Le débat moderne associé à Thomas Nagel et Bernard Williams distingue chance résultante, circonstancielle, constitutive et causale — panorama dans l'[article chance morale de la Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/moral-luck/) et l'[article Luck de l'Internet Encyclopedia of Philosophy](https://iep.utm.edu/luck/)."),
  ]),
  ("6. Sagesses des religions et des civilisations", [
    ("p", "Les traditions sont présentées dans leurs contextes propres, sans les fusionner en une doctrine ni les traiter comme preuves scientifiques d'un mécanisme de la chance."),
    ("h3", "6.1. Bouddhisme — le Sivaka Sutta"), ("p", "Le [Sivaka Sutta (SN 36.21)](https://suttacentral.net/sn36.21/en/bodhi) rejette l'explication de toute sensation agréable ou douloureuse par les seules actions passées, citant troubles corporels, climat, négligence, blessure et kamma. La souffrance ne prouve pas qu'on la mérite."),
    ("h3", "6.2. Christianisme et judaïsme — Ecclésiaste et Job"), ("p", "[Ecclésiaste 9:11–12](https://www.biblegateway.com/passage/?search=Ecclesiastes+9%3A11-12&version=NIV) observe que le succès ne suit pas toujours force ou habileté. [Job 1–2](https://www.biblegateway.com/passage/?search=Job+1-2&version=NIV) présente une souffrance profonde non assimilée au péché de celui qui souffre."),
    ("h3", "6.3. Hindouisme — Bhagavad Gita 2.47"), ("p", "La [Bhagavad Gita 2.47](https://www.bhagavadgita.org.in/Chapters/2/47) enseigne l'action selon le devoir sans attachement aux résultats : l'incertitude n'excuse pas l'inaction."),
    ("h3", "6.4. Confucianisme — les Entretiens"), ("p", "Les [Entretiens](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/XII) soulignent ren (humanité) et yi (justesse) dans la conduite parmi des circonstances indéterminées."),
    ("h3", "6.5. Taoïsme — le vieil homme de la frontière"), ("p", "L'histoire du Huainanzi ([Ren Jian Xun, Chinese Text Project](https://ctext.org/huainanzi/ren-jian-xun)) montre fortune et malheur se transformant avec le temps : humilité épistémique, non pas que toute tragédie serait une bénédiction déguisée."),
    ("table", [["Tradition", "Accent distinct"],
               ["Bouddhisme", "Conditions multiples ; la souffrance ne prouve pas le mérite"],
               ["Ecclésiaste / Job", "Succès non garanti ; souffrance non assimilée au péché"],
               ["Bhagavad Gita", "Devoir sans attachement aux résultats"],
               ["Confucianisme", "Ren et yi dans la conduite"],
               ["Taoïsme (Huainanzi)", "Fortune et malheur se transforment ; humilité épistémique"]]),
  ]),
  ("7. Principes mathématiques liés à la malchance", [
    ("h3", "7.1. Événements rares"), ("formula", "P(6, 6, 6) = (1/6)³ = 1/216"), ("p", "Les séquences rares surviennent avec assez d'essais ; la rareté seule n'implique ni force cachée ni malédiction personnelle."),
    ("h3", "7.2. Théorème de Bayes"), ("formula", "P(A|B) = P(B|A) · P(A) / P(B)"), ("p", "Une preuve nouvelle met à jour les probabilités : une défaillance apparemment freak peut s'expliquer par l'historique de maintenance ou les taux de base."),
    ("h3", "7.3. Espérance mathématique"), ("formula", "0,9 × (−100) + 0,1 × (500) = −40"), ("p", "Un pari d'espérance négative reste une mauvaise décision même s'il gagne parfois ; un mauvais résultat unique ne prouve pas à lui seul une décision erronée."),
    ("h3", "7.4. Indépendance et sophisme du joueur"), ("p", "Les événements indépendants n'ont pas de mémoire : une série de pertes ne rend pas un gain dû."),
    ("h3", "7.5. Loi des grands nombres"), ("p", "Les moyennes de nombreuses observations indépendantes se stabilisent vers les espérances — voir [Penn State sur la loi des grands nombres](https://online.stat.psu.edu/stat100/Lesson07)."),
    ("h3", "7.6. Régression vers la moyenne"), ("p", "Les mesures extrêmes sont souvent suivies de mesures moins extrêmes, sans signaler un changement de chance."),
    ("h3", "7.7. Dépendance sensible (effet papillon)"), ("p", "Dans certains systèmes non linéaires, de petites différences s'amplifient, limitant la prédiction à long terme — énoncé sur modèles et mesure, non licence d'attribuer tout malheur à de petites causes ou au destin."),
    ("p", "Aucun de ces principes ne prouve une propriété permanente de malchance ni une distribution selon le mérite moral."),
  ]),
  ("8. Synthèse et analyse critique", [
    ("table", [["Dimension", "Question centrale"],
               ["Conditions objectives", "Que s'est-il réellement passé ?"],
               ["Causalité", "Quels processus ont produit le dommage ?"],
               ["Contingence", "Qu'est-ce qui aurait pu se dérouler autrement ?"],
               ["Vulnérabilité", "Pourquoi cette personne ou ce système était-il exposé ?"],
               ["Action", "Que pouvait-on influencer ou contrôler ?"],
               ["Évaluation", "Pourquoi était-ce nuisible pour cette personne à ce moment ?"]]),
    ("p", "**Causalité.** Le malheur a habituellement des causes. **Responsabilité.** Dommage, intention, qualité de décision et blâme sont distincts. **Relationnel.** Le même événement nuit aux uns, bénéficie aux autres. **Inégalité structurelle.** Exposition et protection sont socialement distribuées. **Pas un échec personnel.** Le malheur ne prouve ni incompétence ni indignité. **Réduire, non éliminer.** Préparation, assurance, redondance et institutions justes réduisent le risque. **Danger du fatalisme.** Tout traiter comme destin bloque prévention et apprentissage."),
  ]),
  ("9. Exemples et contre-exemples", [
    ("p", "**Exemples.** Sécheresse d'un agriculteur malgré une bonne préparation ; défaillance technique par fautes de composants en interaction ; deux élèves également capables à l'accès inégal aux occasions ; expérience soigneuse qui échoue et produit quand même du savoir ; mauvaise décision dont le mauvais résultat était un risque prévisible réalisé."),
    ("p", "**Contre-exemples.** Un salaire conforme au contrat n'est pas de la malchance ; un désastre imaginé qui n'arrive pas est de l'anxiété ; un objet superstitieux n'a pas d'effet causal démontré ; une défaillance de maintenance prévisible est négligence ou échec organisationnel, non pure malchance."),
  ]),
  ("10. Ce que nous ne savons pas encore", [
    ("ul", ["La malchance doit-elle être improbable, ou un dommage commun compte-t-il ?",
            "Un événement peut-il être malchanceux si la personne n'en connaît jamais le dommage ?",
            "Où finit le risque réalisé et où commence la malchance ?",
            "Le même résultat peut-il être malchance maintenant et chance plus tard pour la même personne ?",
            "Comment la vulnérabilité évitable doit-elle changer l'étiquette utilisée ?",
            "Quelle part du malheur revient à l'action, à l'héritage et à la structure sociale ?",
            "L'exposition au malheur peut-elle être justement compensée sans nier la responsabilité ?",
            "Dire malchance aide-t-il à faire face ou entrave-t-il la prévention ?",
            "Comment les cultures attribuent-elles différemment le malheur, avec quels effets ?",
            "À quoi ressemblerait une distribution juste du risque inévitable ?"]),
  ]),
 ],
 "related": "11. Connaissances liées",
 "related_core": "Concepts centraux : Chance · Hasard · Probabilité · Causalité · Risque · Vulnérabilité · Incertitude · Chance morale · Destin · Responsabilité · Résilience · Inégalité.",
 "related_disc": "Disciplines liées — Philosophie : éthique et métaphysique. Mathématiques : probabilités et statistiques. Psychologie : biais et attribution. Sociologie : inégalité et occasions. Physique : systèmes complexes. Science du risque : prévention et résilience.",
 "chapters": "Chapitres liés",
 "chapter_note": "L'ouverture de la Saga 1 offre un compagnon thématique sur conditions et résultats.",
 "saga": "L'étoile qui nous a faits",
 "stories": "Histoires d'Observatoire liées",
 "good_luck": "La chance", "good": "Le bien", "bad": "Le mal",
 "wiki_hub": "Système de connaissances Wiki",
 "learn_math": "Apprendre les mathématiques",
 "references": "12. Références et lectures complémentaires",
 "discussion": "Rejoindre la discussion",
 "invite": "Envoyer un contre-exemple ou une correction de source",
 "history": "13. Historique de la définition",
 "versions": "Version 0.1 : décrivait la malchance comme résultat aléatoire défavorable perçu par le sujet. Version 1.0 : définit la malchance par conditions en interaction, contrôle partiel, vulnérabilité et évaluation relationnelle, avec analyse scientifique, philosophique, religieuse et mathématique.",
 "principle": "**Principe éditorial CarboEvera.** Comprendre les causes, reconnaître les contraintes, réduire les risques évitables, répondre de façon responsable.",
 "relationship": "14. Relation entre chance et malchance",
 "relationship_body": [
    ("p", "Chance et malchance sont des opposés relationnels : le même événement peut être favorable à l'un et nuisible à l'autre, et les évaluations peuvent se transformer avec le temps. La transformation ne signifie pas que la souffrance était bénéfique ou méritée."),
    ("table", [["Événement", "Favorable à", "Nuisible à"],
               ["Pluie après sécheresse", "Agriculteur aux cultures mourantes", "Mariage en plein air cet après-midi"],
               ["Hausse des prix du marché", "Vendeur détenant du stock", "Acheteur au budget fixe"],
               ["Rupture technologique", "Nouveaux entrants et utilisateurs", "Travailleurs aux rôles déplacés"],
               ["Annulation d'événement", "Organisateur évitant des conditions dangereuses", "Voyageurs ayant déjà payé"]]),
  ],
}

TEXT = {"en": EN, "vi": VI, "fr": FR}
_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)]+|/[^)]+)\)")
_BOLD = re.compile(r"\*\*([^*]+)\*\*")


def _inline(text):
    out, pos = [], 0
    for m in _LINK.finditer(text):
        out.append(_BOLD.sub(r"<strong>\1</strong>", escape(text[pos:m.start()])))
        out.append(f'<a href="{escape(m.group(2), quote=True)}">{escape(m.group(1))}</a>')
        pos = m.end()
    out.append(_BOLD.sub(r"<strong>\1</strong>", escape(text[pos:])))
    return "".join(out)


def _blocks(blocks):
    out = []
    for kind, value in blocks:
        if kind == "h3":
            out.append(f"<h3>{escape(value)}</h3>")
        elif kind == "ul":
            out.append("<ul>" + "".join(f"<li>{_inline(i)}</li>" for i in value) + "</ul>")
        elif kind == "formula":
            out.append(f'<p class="ce-formula" style="text-align:center;font-size:1.15em">{escape(value)}</p>')
        elif kind == "table":
            head = "".join(f"<th>{escape(c)}</th>" for c in value[0])
            rows = "".join("<tr>" + "".join(f"<td>{escape(c)}</td>" for c in r) + "</tr>" for r in value[1:])
            out.append(f'<div style="overflow-x:auto"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
        else:
            out.append(f"<p>{_inline(value)}</p>")
    return out


def entry(lang, concept_id, story_links):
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
        result.extend(_blocks(blocks))
    result.extend([
        heading(t["related"]),
        f'<p><a data-ce-concept-id="CE-CON-000001" href="/{lang}/wiki/good-luck/">{escape(t["good_luck"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000003" href="/{lang}/wiki/good/">{escape(t["good"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000004" href="/{lang}/wiki/bad/">{escape(t["bad"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000005" href="/{lang}/wiki/relative/">{escape({"en": "Relative", "vi": "Tương đối", "fr": "Relatif"}[lang])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000006" href="/{lang}/wiki/absolute/">{escape({"en": "Absolute", "vi": "Tuyệt đối", "fr": "Absolu"}[lang])}</a> · '
        f'<a href="/{lang}/wiki/">{escape(t["wiki_hub"])}</a> · '
        f'<a href="/{lang}/learn/math/">{escape(t["learn_math"])}</a></p>',
        f"<p>{escape(t['related_core'])}</p>",
        f"<p>{escape(t['related_disc'])}</p>",
        heading(t["chapters"]),
        f"<p>{escape(t['chapter_note'])}</p>",
        f'<p><a href="/{lang}/sagas/saga-001/">{escape(t["saga"])}</a></p>',
    ])
    if story_links:
        result.append(heading(t["stories"]))
        result.extend(f"<p>{s}</p>" for s in story_links)
    result.append(heading(t["references"]))
    result.extend(f'<p><a href="{escape(url, quote=True)}">{escape(title)}</a></p>' for title, url in SOURCES.values())
    result.extend([
        heading(t["discussion"], ' class="wiki-interactive"'),
        f'<p class="wiki-interactive"><a href="#wiki-discussion">{escape(t["invite"])}</a></p>',
        heading(t["history"]),
        f"<p>{escape(t['versions'])}</p>",
        f"<p>{_inline(t['principle'])}</p>",
        heading(t["relationship"]),
    ])
    result.extend(_blocks(t["relationship_body"]))
    return "".join(result)




