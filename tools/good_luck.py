"""Public V3.0 Good Luck entry for the shared Wiki reader.

Canonical concept CE-CON-000001. The definition is an original CarboEvera
definition (epistemic status: proposed), informed by established
philosophical and scientific knowledge. It is not presented as an
established scientific fact. Religious and philosophical traditions are
presented in their own contexts, never as scientific proof of a mechanism
of luck.
"""
import re
from html import escape

VERSION = "3.0"
DEFINITION = {
    "en": "Good luck is a chance outcome that has actually occurred, judged by the subject to be beneficial to themselves, arising from the interaction of relationships and conditions not entirely within the subject's control, in light of the subject's needs, goals, and circumstances at the time the event occurs.",
    "vi": "May mắn là một kết quả ngẫu nhiên đã thực sự xảy ra, được chủ thể đánh giá là có lợi cho chính mình, hình thành từ sự tương tác giữa các mối liên hệ và điều kiện không hoàn toàn nằm trong khả năng kiểm soát của chủ thể, xét theo nhu cầu, mục tiêu và hoàn cảnh của chủ thể tại thời điểm xảy ra sự việc.",
    "fr": "La chance est un résultat aléatoire qui s'est effectivement produit, jugé par le sujet comme bénéfique pour lui-même, né de l'interaction de relations et de conditions qui ne sont pas entièrement sous le contrôle du sujet, au regard de ses besoins, de ses buts et de ses circonstances au moment où l'événement se produit.",
}

SOURCES = {
    "aristotle_physics": ("Aristotle, Physics, Book II, Chapters 4–6 — Chance and spontaneity", "https://classics.mit.edu/Aristotle/physics.2.ii.html"),
    "aristotle_ethics": ("Aristotle, Nicomachean Ethics, Book I — Happiness, virtue, and external goods", "https://classics.mit.edu/Aristotle/nicomachaen.html"),
    "epicurus": ("Epicurus, Letter to Menoeceus — Necessity, chance, and human agency", "https://classics.mit.edu/Epicurus/menoec.html"),
    "epictetus": ("Epictetus, Enchiridion, Chapter 1 — What is and is not within our control", "https://epictetus-enchiridion.org/en/quotes/what-is-up-to-us/"),
    "sep_moral": ("Stanford Encyclopedia of Philosophy, “Moral Luck”", "https://plato.stanford.edu/entries/moral-luck/"),
    "iep_luck": ("Internet Encyclopedia of Philosophy, “Luck”", "https://iep.utm.edu/luck/"),
    "sep_engels": ("Stanford Encyclopedia of Philosophy, “Friedrich Engels” — Materialism and dialectics", "https://plato.stanford.edu/entries/engels/"),
    "routledge_dm": ("Routledge Encyclopedia of Philosophy, “Dialectical Materialism” (article summary)", "https://www.rep.routledge.com/articles/thematic/dialectical-materialism/"),
    "sep_hegel": ("Stanford Encyclopedia of Philosophy, “Hegel's Dialectics”", "https://plato.stanford.edu/entries/hegel-dialectics/"),
    "sivaka": ("Saṃyutta Nikāya 36.21 — Sivaka Sutta", "https://www.dhammatalks.org/suttas/SN/SN36_21.html"),
    "ecclesiastes": ("Ecclesiastes 9:11–12, New International Version", "https://www.biblegateway.com/passage/?search=Ecclesiastes+9%3A11-12&version=NIV"),
    "gita": ("Bhagavad Gita 2.47", "https://www.bhagavadgita.org.in/Chapters/2/47"),
    "analects": ("The Analects, Book XII, Section 5", "https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/XII"),
    "nist": ("NIST/SEMATECH e-Handbook of Statistical Methods — Binomial Distribution", "https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm"),
    "psu_lln": ("Pennsylvania State University — Statistical Concepts and Reasoning, Law of Large Numbers", "https://online.stat.psu.edu/stat100/Lesson07"),
    "umd_lln": ("University of Maryland — The Law of Large Numbers", "https://www.math.umd.edu/old/undergraduate/courses/dcp/S400/laws.pdf"),
}

# Inline markup in paragraph text: [label](url) links and **bold**.
EN = {
 "domains": "Knowledge domains: Philosophy · Probability and Statistics · Psychology · Ethics · Sociology",
 "status": "Epistemic status: original CarboEvera definition (proposed), informed by established philosophical and scientific knowledge — not an established scientific fact.",
 "definition": "1. Original Definition",
 "central": "**The central idea:** Luck is not an independent force that makes things happen. It is a way of describing how an outcome relates to a person, the conditions surrounding that person, and what that person stands to gain or lose.",
 "sections": [
  ("2. In Simple Words", [
    ("p", "Imagine that rain arrives after weeks of drought. For a farmer whose crops are dying, the rain may be good luck. For a family whose outdoor wedding is taking place that afternoon, the same rain may be bad luck."),
    ("p", "The rain itself is neither lucky nor unlucky. Its significance depends on the circumstances, the people affected, and the consequences. This illustrates an important distinction: **the event is objective, but its value is relational.**"),
  ]),
  ("3. Understanding the Concept", [
    ("h3", "3.1. An actual outcome"),
    ("p", "Luck is associated with something that happens or a condition that exists. A wish, prediction, lucky charm, or feeling of optimism is not itself a favorable outcome."),
    ("h3", "3.2. Favorability"),
    ("p", "An outcome must provide a genuine benefit to the person concerned, rather than merely appear beneficial. Winning a large amount of money may initially seem fortunate, but its longer-term consequences could be harmful. Conversely, losing an opportunity may eventually lead someone toward a better path. The evaluation of an outcome therefore depends on its consequences, not simply the first emotional reaction."),
    ("h3", "3.3. Interacting conditions"),
    ("p", "Outcomes emerge from multiple interacting factors, including natural conditions and environmental processes; social and economic circumstances; previous events and historical conditions; individual decisions, abilities, and preparation; other people's actions; and random or unpredictable events. No single factor necessarily explains the entire outcome."),
    ("h3", "3.4. Partial control"),
    ("p", "People can influence many events without controlling all the conditions that determine their results. A farmer can prepare the soil, choose crops, manage irrigation, and monitor weather forecasts, but cannot independently control rainfall, temperature, or every environmental disturbance. Good luck often describes the favorable contribution of conditions that lie partly or entirely beyond an individual's control."),
    ("h3", "3.5. Historical and temporal context"),
    ("p", "An event may be favorable at one moment and unfavorable at another. A technological invention may initially benefit a small group but later transform an entire society; a resource that once represented wealth may become a source of environmental damage. Luck must therefore be considered in relation to changing circumstances and longer-term consequences."),
  ]),
  ("4. Scientific Perspective", [
    ("p", "Science does not recognize luck as an independent physical force or a measurable substance. Instead, scientific disciplines investigate the processes commonly described as lucky or unlucky."),
    ("h3", "4.1. Probability and uncertainty"),
    ("p", "Probability provides a mathematical framework for describing uncertainty. When a fair coin is tossed, the probability of heads is 1/2; five consecutive heads do not change the probability of heads on the next toss, provided the tosses are independent and the coin remains fair — see the [NIST/SEMATECH e-Handbook on the binomial distribution](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm). A surprising outcome does not automatically imply that a hidden force caused it."),
    ("p", "Probability describes the likelihood of possible outcomes under specified assumptions. Causal investigation examines the mechanisms that produce particular outcomes. Luck describes how an outcome is evaluated in relation to an affected person. These are related questions, but they are not interchangeable."),
    ("h3", "4.2. Causality and complex systems"),
    ("p", "An outcome can be unpredictable without being causeless. Weather, biological systems, economic markets, and social interactions involve many variables and feedback mechanisms; limited information and complex interactions can make particular outcomes difficult to predict. What people call luck may therefore reflect the gap between the complexity of reality and their ability to understand, predict, or influence it."),
    ("h3", "4.3. Psychology and perception"),
    ("p", "People do not evaluate events in a completely neutral way. Memory, expectations, attention, emotions, and prior experiences influence how they interpret favorable and unfavorable outcomes. A person who expects failure may overlook opportunities; someone observant and prepared may recognize an opportunity that others miss. This does not mean positive thinking controls external events — beliefs and behavior influence how people respond to opportunities and constraints."),
    ("h3", "4.4. Luck and moral responsibility"),
    ("p", "When two people make similar decisions but experience very different outcomes because of circumstances beyond their control, should they be judged differently? Philosophy studies this as [moral luck](https://plato.stanford.edu/entries/moral-luck/). Outcomes, intentions, decisions, and responsibility must be analyzed separately."),
  ]),
  ("5. Philosophical Perspectives", [
    ("h3", "5.1. Ancient Greek philosophy: chance and the limits of human control"),
    ("p", "**Aristotle — Tyche (τύχη) and Automaton (αὐτόματον).** In [Physics, Book II](https://classics.mit.edu/Aristotle/physics.2.ii.html), Aristotle examines chance and spontaneity as incidental causes: a person visiting a marketplace for an ordinary reason may unexpectedly meet someone who owes them money. The meeting was not the intended purpose, yet it produces a beneficial result — an event can have causes without being the intended result of the actions that produced it. His [Nicomachean Ethics](https://classics.mit.edu/Aristotle/nicomachaen.html) considers external goods, virtue, happiness, and circumstances beyond personal control. **CarboEvera interpretation:** good luck can arise when independent or indirectly related causal processes intersect and produce an outcome favorable to a particular person."),
    ("p", "**Epicurus — necessity, chance, and human agency.** In the [Letter to Menoeceus](https://classics.mit.edu/Epicurus/menoec.html), Epicurus distinguishes things that happen through necessity, through chance, and through human agency, rejecting an all-governing destiny. This prevents two opposite errors: believing everything is predetermined, and believing every outcome can be controlled through personal effort. **CarboEvera interpretation:** human life develops through the interaction of objective conditions, contingent events, and deliberate action."),
    ("p", "**Stoicism — Epictetus.** The [Enchiridion, Chapter 1](https://epictetus-enchiridion.org/en/quotes/what-is-up-to-us/) distinguishes what depends on us from what does not: judgments, intentions, and choices differ from external conditions such as reputation, possessions, and other people's actions. This is not passivity but a practical distinction. **CarboEvera interpretation:** understanding luck requires recognizing the boundary between personal agency and external conditions, while acting responsibly within the sphere of influence available."),
    ("h3", "5.2. Dialectical materialism: luck as a relationship between objective conditions and human agency"),
    ("p", "Heraclitus emphasized change, tension, and the interconnected character of reality; Plato developed dialectic through dialogue; Democritus contributed to materialist explanations of nature. These were foundations, not yet dialectical materialism in its modern historical form. [Hegel](https://plato.stanford.edu/entries/hegel-dialectics/) developed a sophisticated account of dialectical development within an idealist system; Marx critically transformed the method by placing material and historical conditions at the center — see the [Routledge Encyclopedia of Philosophy on dialectical materialism](https://www.rep.routledge.com/articles/thematic/dialectical-materialism/)."),
    ("p", "**Marx and Engels** emphasized that human beings act within material conditions they did not simply choose: social position, historical circumstances, and access to resources influence available opportunities; individual effort can change the probability and consequences of outcomes; unexpected events can redirect development; a favorable result should not automatically be attributed entirely to individual merit — see [Friedrich Engels in the Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/engels/). **Lenin** further developed materialist analysis of knowledge, contradiction, and the relationship between objective reality and human consciousness: examine material conditions and relationships rather than appearances."),
    ("p", "**CarboEvera synthesis.** From a dialectical materialist perspective, good luck is not an external force acting independently of reality. It describes a favorable outcome emerging from the interaction of objective conditions, causal processes, contingent events, and human activity, evaluated in relation to a particular subject and historical context. The important questions: What material conditions made the outcome possible? Which causal processes contributed? Which factors were necessary, and which contingent? What could the individual influence, and what remained outside their control? Who benefited, who was disadvantaged, and over what period? How might the outcome change as circumstances develop? This approach does not deny chance; it understands chance within the wider network of objective processes and relationships."),
  ]),
  ("6. Wisdom Across Religions and Civilizations", [
    ("p", "Religious traditions have developed different explanations of fortune, suffering, destiny, divine providence, and human responsibility. They are presented here in their own historical and theological contexts — not as interchangeable doctrines and not as scientific proof of a mechanism of luck."),
    ("h3", "6.1. Buddhism — the Sivaka Sutta (Saṃyutta Nikāya 36.21)"),
    ("p", "In the [Sivaka Sutta](https://www.dhammatalks.org/suttas/SN/SN36_21.html), the Buddha challenges the claim that every pleasant or painful experience is caused exclusively by past actions, identifying multiple possible conditions: bodily disorders, changes in climate, careless behavior, physical injury, and the results of kamma. Human experience cannot be reduced to a single causal explanation. **CarboEvera interpretation:** examine a favorable or unfavorable experience through its actual conditions; reducing every outcome to one previous action ignores the complexity of causation, and suffering is not proof that an individual deserves it."),
    ("h3", "6.2. Christianity and Judaism — Ecclesiastes 9:11–12"),
    ("p", "[Ecclesiastes 9:11–12](https://www.biblegateway.com/passage/?search=Ecclesiastes+9%3A11-12&version=NIV) observes that success does not always follow strength, speed, skill, or wisdom; circumstances and timing affect the results of human effort. Proverbs 16:33 places apparently random decisions within divine sovereignty — different dimensions of biblical thought. **CarboEvera interpretation:** human ability and preparation do not guarantee success; people act within conditions that exceed their knowledge and control."),
    ("h3", "6.3. Hinduism — Bhagavad Gita 2.47"),
    ("p", "[Bhagavad Gita 2.47](https://www.bhagavadgita.org.in/Chapters/2/47) teaches acting according to duty without attachment to the outcome, and not using uncertainty about results as a reason for inaction. **CarboEvera interpretation:** distinguish responsible action from the expectation of controlling every consequence; an uncertain result does not eliminate the value of preparation, effort, and ethical responsibility."),
    ("h3", "6.4. Confucianism — the Analects, Book XII, Section 5"),
    ("p", "In [Analects XII.5](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/XII), Zixia responds to Sima Niu's distress by emphasizing character, conduct, relationships, and the limits of what a person can determine. It is not a formal theory of luck, but an ethical perspective on circumstances beyond personal choice. **CarboEvera interpretation:** external circumstances do not entirely determine the quality of human conduct; people can still cultivate responsibility, respect, and meaningful relationships."),
    ("h3", "6.5. A necessary distinction"),
    ("p", "Karma, divine providence, fate, fortune, and chance have different meanings across traditions. CarboEvera compares their ideas without collapsing them into one universal doctrine — to understand how civilizations approached uncertainty and human agency, not to claim they all teach the same theory of luck."),
  ]),
  ("7. Mathematical Principles and Theorems Related to Good Luck", [
    ("p", "Mathematics provides no theorem proving good luck as a physical force. Several established principles help explain why people experience outcomes as lucky."),
    ("h3", "7.1. Law of Large Numbers"),
    ("p", "Under its assumptions, the sample average of repeated independent observations with a common expected value converges toward that expected value as the number of observations increases — see [Penn State's lesson on the Law of Large Numbers](https://online.stat.psu.edu/stat100/Lesson07) and the [University of Maryland notes](https://www.math.umd.edu/old/undergraduate/courses/dcp/S400/laws.pdf)."),
    ("formula", "(X₁ + X₂ + … + Xₙ) / n → μ   as n increases"),
    ("p", "**Connection to luck:** an unusually favorable sequence can occur over a short period; over many independent repetitions, average behavior becomes more stable. The theorem does not mean bad luck must be compensated by good luck — independent random events have no memory."),
    ("h3", "7.2. Conditional Probability and Bayes' Theorem"),
    ("formula", "P(A|B) = P(B|A) · P(A) / P(B)"),
    ("p", "**Connection to luck:** an event may appear extraordinarily fortunate without context; new information can reveal it was more likely than assumed. An unexpected job opportunity may have become accessible through networks, experience, and preparation."),
    ("h3", "7.3. Expected Value"),
    ("formula", "E(X) = Σᵢ xᵢ · P(X = xᵢ)"),
    ("p", "**Connection to luck:** a single favorable result does not necessarily mean a decision was good. A lottery win can follow a decision with very low expected financial return; a rational decision can produce an unfavorable result. Decision quality and single outcomes must be separated."),
    ("h3", "7.4. Independence and the Gambler's Fallacy"),
    ("p", "If events are independent, one outcome does not change the probability distribution of the next: after several heads on a fair coin, the probability of tails is still 1/2. Believing a favorable outcome is now mathematically due is the gambler's fallacy — an error in reasoning, not a law of probability."),
    ("h3", "7.5. A practical distinction"),
    ("p", "These principles explain uncertainty, statistical regularity, and decision-making. They do not prove a permanent property called luck, nor that favorable events are distributed according to moral deservingness."),
  ]),
  ("8. Synthesis and Critical Analysis", [
    ("table", [["Dimension", "Central question"],
               ["Objective conditions", "What actually happened?"],
               ["Causality", "Which processes produced the outcome?"],
               ["Contingency", "Which factors could have unfolded differently?"],
               ["Human agency", "What could the person influence or control?"],
               ["Evaluation", "Why was the result favorable to this person at this time?"]]),
    ("h3", "8.1. Luck and causality are not opposites"),
    ("p", "An event can be caused by identifiable processes and still be considered lucky — surviving an accident because several physical conditions combine favorably. It has causes, even if the person could neither predict nor control their interaction."),
    ("h3", "8.2. Luck and effort can coexist"),
    ("p", "Preparation, knowledge, skill, and action influence whether opportunities are recognized and used, without guaranteeing a favorable result. A scientist's unexpected discovery involves preparation, observation, collaboration, and an unforeseen event. Luck should dismiss neither effort nor external conditions."),
    ("h3", "8.3. Luck is relational, not universal"),
    ("p", "An event may benefit one person while harming another; the same economic change creates opportunities for one group and hardship for another. Ask who benefits, who bears the costs, and how consequences develop over time."),
    ("h3", "8.4. Luck should not become an excuse for inequality"),
    ("p", "Calling someone lucky may hide material and social conditions — education, healthcare, stable housing, family resources, professional networks — that shape opportunities. A materialist analysis asks how such advantages are produced, distributed, maintained, and transformed."),
    ("h3", "8.5. Good luck does not establish moral superiority"),
    ("p", "A favorable outcome does not prove wisdom, virtue, or deservingness; an unfavorable one does not prove poor decisions or deserved suffering. Outcome, intention, conduct, and responsibility must be kept distinct — the problem of [moral luck](https://plato.stanford.edu/entries/moral-luck/) and the wider philosophical debate surveyed in the [Internet Encyclopedia of Philosophy entry on luck](https://iep.utm.edu/luck/)."),
  ]),
  ("9. Examples and Counterexamples", [
    ("p", "**Example 1 — the farmer and the rain.** The soil is prepared, the drought drags on, and then unexpected rain at a critical moment saves the harvest: preparation, environmental conditions, and timing interact. The rain is not a magical reward; it is a natural event whose consequences are favorable in this context."),
    ("p", "**Example 2 — an unexpected scientific discovery.** After years of investigation, an unforeseen observation reveals a new phenomenon. Chance and preparation work together."),
    ("p", "**Example 3 — winning a lottery.** The result is favorable but largely outside the winner's control. It shows neither that the winner is lucky by nature nor that buying more tickets will pay off."),
    ("p", "**Example 4 — an opportunity created by social conditions.** Two applicants are equally capable, but one has a better education, networks, and financial support. Calling the success solely good luck ignores the material conditions shaping both opportunities."),
    ("p", "**Counterexample 1 — a routine benefit.** An expected salary under an agreed contract is beneficial, but not ordinarily a stroke of good luck."),
    ("p", "**Counterexample 2 — a lucky object.** Owning a stone or number establishes no causal mechanism changing external events; cultural and psychological significance differs from scientifically demonstrated causal effects."),
    ("p", "**Counterexample 3 — a favorable result from a poor decision.** A reckless investment unexpectedly earns money; the result does not prove the decision rational or the strategy likely to succeed again."),
  ]),
  ("10. What We Still Don't Know", [
    ("ul", ["Must an event be improbable to count as good luck?",
            "Can an event be lucky if the person never becomes aware of its benefit?",
            "How should we distinguish good luck from ordinary good fortune?",
            "Can an outcome be simultaneously fortunate for one person and unfortunate for another?",
            "How much of human success is attributable to individual agency, inherited circumstances, and social structures?",
            "Can people systematically improve their exposure to favorable opportunities without controlling outcomes?",
            "How should society distinguish individual responsibility from circumstances beyond individual control?"]),
    ("p", "These questions remain relevant to philosophy, psychology, economics, ethics, and the social sciences."),
  ]),
 ],
 "related": "11. Related Knowledge",
 "related_core": "Core concepts: Bad Luck · Chance · Probability · Causality · Necessity · Contingency · Fate · Free Will · Agency · Risk · Uncertainty · Moral Luck · Serendipity · Opportunity · Responsibility · Happiness.",
 "related_disc": "Related disciplines — Mathematics: Probability and Statistics. Physics: Causality, Determinism and Randomness. Psychology: Cognitive Biases and Attribution. Philosophy: Ethics, Metaphysics and Dialectical Materialism. Sociology: Social Inequality and Opportunity. Economics: Risk, Expected Value and Decision Theory.",
 "chapters": "Related Chapters",
 "chapter_note": "The opening of Saga 1 offers a thematic companion on conditions and outcomes. It is a reading suggestion for the saga as a whole.",
 "saga": "The Star That Made Us",
 "stories": "Related Observatory Stories",
 "bad_luck": "Bad luck", "good": "Good", "bad": "Bad",
 "wiki_hub": "Wiki knowledge system",
 "learn_math": "Learn Mathematics",
 "references": "12. References and Further Reading",
 "discussion": "Join the Discussion",
 "invite": "Send a counterexample or a source correction",
 "history": "13. Definition History",
 "versions": "Version 0.1: described good luck primarily as an unexpected favorable outcome. Version 2.0: introduced the relationship between favorable outcomes, individual needs, circumstances, and partial control. Version 3.0: retains the original conceptual definition while expanding the analysis of causality, contingency, human agency, material conditions, philosophical traditions, religious perspectives, probability, and social context.",
 "principle": "**CarboEvera Editorial Principle.** Good luck is not a substitute for understanding reality. To understand why an outcome is favorable, examine the conditions that produced it, the relationships through which it emerged, the role of human action, and the circumstances in which its consequences are experienced. **Understand the conditions. Examine the causes. Recognize the limits of control. Act within reality.**",
}
VI = {
 "domains": "Lĩnh vực tri thức: Triết học · Xác suất và Thống kê · Tâm lý học · Đạo đức học · Xã hội học",
 "status": "Trạng thái nhận thức: định nghĩa gốc CarboEvera (đề xuất), dựa trên tri thức triết học và khoa học đã được xác lập — không phải một sự thật khoa học đã được xác lập.",
 "definition": "1. Định nghĩa nguyên bản",
 "central": "**Ý tưởng trung tâm:** May mắn không phải một lực độc lập làm cho sự việc xảy ra. Đó là cách mô tả mối quan hệ giữa một kết quả với một con người, những điều kiện quanh người đó, và những gì người đó được hay mất.",
 "sections": [
  ("2. Hiểu đơn giản", [
    ("p", "Hãy hình dung mưa đến sau nhiều tuần hạn hán. Với người nông dân có cây trồng sắp chết, cơn mưa có thể là may mắn. Với gia đình tổ chức đám cưới ngoài trời chiều hôm đó, cùng cơn mưa ấy có thể là xui xẻo."),
    ("p", "Bản thân cơn mưa không may cũng không rủi. Ý nghĩa của nó tùy thuộc hoàn cảnh, những người chịu tác động và hệ quả. Điều này cho thấy một phân biệt quan trọng: **sự việc là khách quan, nhưng giá trị của nó mang tính quan hệ.**"),
  ]),
  ("3. Hiểu khái niệm", [
    ("h3", "3.1. Một kết quả có thật"),
    ("p", "May mắn gắn với một điều xảy ra hoặc một điều kiện tồn tại. Ước muốn, dự đoán, vật may mắn hay cảm giác lạc quan tự chúng không phải kết quả thuận lợi."),
    ("h3", "3.2. Tính thuận lợi"),
    ("p", "Kết quả phải mang lại lợi ích thật cho người liên quan, chứ không chỉ trông có vẻ có lợi. Trúng một khoản tiền lớn ban đầu tưởng là may, nhưng hệ quả lâu dài có thể gây hại; ngược lại, mất một cơ hội có thể dẫn tới con đường tốt hơn. Đánh giá một kết quả phải dựa trên hệ quả của nó, không chỉ phản ứng cảm xúc đầu tiên."),
    ("h3", "3.3. Những điều kiện tương tác"),
    ("p", "Kết quả hình thành từ nhiều yếu tố tương tác: điều kiện tự nhiên và quá trình môi trường; hoàn cảnh xã hội và kinh tế; sự việc trước đó và điều kiện lịch sử; quyết định, năng lực và sự chuẩn bị của cá nhân; hành động của người khác; và những sự việc ngẫu nhiên hay khó đoán. Không một yếu tố đơn lẻ nào nhất thiết giải thích toàn bộ kết quả."),
    ("h3", "3.4. Kiểm soát một phần"),
    ("p", "Con người có thể tác động nhiều sự việc mà không kiểm soát mọi điều kiện quyết định kết quả. Người nông dân chuẩn bị đất, chọn cây, quản lý tưới tiêu, theo dõi dự báo thời tiết, nhưng không tự quyết định mưa, nhiệt độ hay mọi biến động môi trường. May mắn thường mô tả phần đóng góp thuận lợi của những điều kiện một phần hoặc hoàn toàn nằm ngoài khả năng kiểm soát của cá nhân."),
    ("h3", "3.5. Bối cảnh lịch sử và thời gian"),
    ("p", "Một sự việc có thể thuận lợi ở thời điểm này và bất lợi ở thời điểm khác. Một phát minh ban đầu chỉ lợi cho một nhóm nhỏ rồi biến đổi cả xã hội; một tài nguyên từng là của cải có thể thành nguồn hủy hoại môi trường. May mắn phải được xét trong quan hệ với hoàn cảnh thay đổi và hệ quả dài hạn."),
  ]),
  ("4. Góc nhìn khoa học", [
    ("p", "Khoa học không công nhận may mắn là một lực vật lý độc lập hay một chất đo được. Các ngành khoa học nghiên cứu những quá trình thường được gọi là may hay rủi."),
    ("h3", "4.1. Xác suất và sự bất định"),
    ("p", "Xác suất là khung toán học mô tả sự bất định. Khi tung một đồng xu cân đối, xác suất ra mặt ngửa là 1/2; năm lần ngửa liên tiếp không làm thay đổi xác suất của lần tiếp theo nếu các lần tung độc lập — xem [sổ tay NIST/SEMATECH về phân phối nhị thức](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm). Một kết quả gây ngạc nhiên không tự nó chứng tỏ một lực ẩn đã gây ra nó."),
    ("p", "Xác suất mô tả khả năng của các kết quả dưới những giả định xác định. Nghiên cứu nhân quả tìm hiểu cơ chế tạo ra một kết quả cụ thể. May mắn mô tả cách đánh giá một kết quả trong quan hệ với người chịu tác động. Ba câu hỏi này có liên quan nhưng không thay thế cho nhau."),
    ("h3", "4.2. Nhân quả và hệ phức tạp"),
    ("p", "Một kết quả có thể khó đoán nhưng không phải vì thế mà không có nguyên nhân. Thời tiết, hệ sinh học, thị trường kinh tế và tương tác xã hội gồm nhiều biến và cơ chế phản hồi; thông tin hạn chế cùng tương tác phức tạp khiến từng kết quả cụ thể khó dự đoán. Điều người ta gọi là may mắn có thể phản ánh khoảng cách giữa tính phức tạp của thực tại và khả năng hiểu, dự đoán hay tác động của con người."),
    ("h3", "4.3. Tâm lý và nhận thức"),
    ("p", "Con người không đánh giá sự việc hoàn toàn trung lập. Trí nhớ, kỳ vọng, sự chú ý, cảm xúc và trải nghiệm trước đó ảnh hưởng đến cách diễn giải một kết quả là thuận lợi hay bất lợi. Người luôn nghĩ mình sẽ thất bại có thể bỏ qua cơ hội; người quan sát và chuẩn bị tốt có thể nhận ra cơ hội người khác bỏ lỡ. Tư duy tích cực không kiểm soát sự việc bên ngoài, nhưng niềm tin và hành vi ảnh hưởng đến cách ta ứng phó với cơ hội và ràng buộc."),
    ("h3", "4.4. May mắn và trách nhiệm đạo đức"),
    ("p", "Hai người đưa ra quyết định tương tự nhưng nhận kết quả rất khác nhau vì những hoàn cảnh ngoài tầm kiểm soát — có nên đánh giá họ khác nhau? Triết học nghiên cứu điều này dưới tên [may rủi đạo đức](https://plato.stanford.edu/entries/moral-luck/). Kết quả, ý định, quyết định và trách nhiệm phải được phân tích riêng."),
  ]),
  ("5. Các góc nhìn triết học", [
    ("h3", "5.1. Triết học Hy Lạp cổ đại: ngẫu nhiên và giới hạn kiểm soát của con người"),
    ("p", "**Aristotle — Tyche (τύχη) và Automaton (αὐτόματον).** Trong [Vật lý học, Quyển II](https://classics.mit.edu/Aristotle/physics.2.ii.html), Aristotle xem ngẫu nhiên và tự phát là những nguyên nhân ngẫu hợp: một người đến chợ vì việc thường ngày có thể bất ngờ gặp người nợ mình tiền. Cuộc gặp không phải mục đích dự định nhưng mang lại kết quả có lợi — một sự việc có thể có nguyên nhân mà vẫn không phải là kết quả được dự định của hành động tạo ra nó. [Đạo đức học Nicomachean](https://classics.mit.edu/Aristotle/nicomachaen.html) bàn về của cải bên ngoài, đức hạnh, hạnh phúc và hoàn cảnh ngoài tầm kiểm soát. **Diễn giải CarboEvera:** may mắn có thể nảy sinh khi các quá trình nhân quả độc lập hoặc liên hệ gián tiếp giao nhau và tạo kết quả thuận lợi cho một người cụ thể."),
    ("p", "**Epicurus — tất yếu, ngẫu nhiên và hành động của con người.** Trong [Thư gửi Menoeceus](https://classics.mit.edu/Epicurus/menoec.html), Epicurus phân biệt điều xảy ra do tất yếu, do ngẫu nhiên và do hành động của con người, đồng thời bác bỏ ý niệm về một định mệnh chi phối tất cả. Điều này tránh hai sai lầm đối lập: tin mọi thứ đã định sẵn, và tin mọi kết quả đều kiểm soát được bằng nỗ lực. **Diễn giải CarboEvera:** đời sống con người phát triển qua tương tác của điều kiện khách quan, sự việc ngẫu hợp và hành động có chủ đích."),
    ("p", "**Chủ nghĩa Khắc kỷ — Epictetus.** [Enchiridion, Chương 1](https://epictetus-enchiridion.org/en/quotes/what-is-up-to-us/) phân biệt điều tùy thuộc vào ta với điều không tùy thuộc vào ta: phán đoán, ý định, lựa chọn khác với danh tiếng, tài sản và hành động của người khác. Đây không phải là thái độ thụ động mà là một phân biệt mang tính thực tiễn. **Diễn giải CarboEvera:** muốn hiểu may mắn, cần nhận ra ranh giới giữa hành động của cá nhân và điều kiện bên ngoài, đồng thời hành động có trách nhiệm trong phạm vi ảnh hưởng của mình."),
    ("h3", "5.2. Duy vật biện chứng: may mắn là quan hệ giữa điều kiện khách quan và hành động của con người"),
    ("p", "Heraclitus nhấn mạnh biến đổi, căng thẳng và tính liên kết của thực tại; Plato phát triển biện chứng qua đối thoại; Democritus góp phần vào giải thích duy vật về tự nhiên. Đó là nền tảng, chưa phải duy vật biện chứng ở dạng lịch sử hiện đại. [Hegel](https://plato.stanford.edu/entries/hegel-dialectics/) xây dựng lý thuyết phát triển biện chứng trong hệ duy tâm; Marx cải biến phương pháp một cách phê phán, đặt điều kiện vật chất và lịch sử vào trung tâm — xem [Routledge Encyclopedia of Philosophy về duy vật biện chứng](https://www.rep.routledge.com/articles/thematic/dialectical-materialism/)."),
    ("p", "**Marx và Engels** nhấn mạnh con người hành động trong những điều kiện vật chất không phải do mình tự chọn: vị thế xã hội, hoàn cảnh lịch sử và khả năng tiếp cận nguồn lực ảnh hưởng đến cơ hội; nỗ lực cá nhân có thể làm thay đổi xác suất và hệ quả; sự việc bất ngờ có thể làm đổi hướng phát triển; kết quả thuận lợi không nên tự động quy hết cho công trạng cá nhân — xem [Friedrich Engels trong Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/engels/). **Lenin** phát triển phân tích duy vật về nhận thức, mâu thuẫn và quan hệ giữa thực tại khách quan với ý thức con người: cần xem xét điều kiện vật chất và các mối quan hệ thay vì chỉ nhìn bề ngoài."),
    ("p", "**Tổng hợp CarboEvera.** Theo quan điểm duy vật biện chứng, may mắn không phải lực bên ngoài tác động độc lập với thực tại. Đó là mô tả một kết quả thuận lợi nảy sinh từ tương tác của điều kiện khách quan, quá trình nhân quả, sự việc ngẫu hợp và hoạt động con người, đánh giá trong quan hệ với một chủ thể và bối cảnh lịch sử cụ thể. Những câu hỏi quan trọng: điều kiện vật chất nào làm kết quả khả thi? Quá trình nhân quả nào góp phần? Yếu tố nào tất yếu, yếu tố nào ngẫu hợp? Cá nhân tác động được đến điều gì, và điều gì nằm ngoài tầm kiểm soát? Ai được lợi, ai chịu thiệt, trong bao lâu? Kết quả thay đổi ra sao khi hoàn cảnh thay đổi? Cách tiếp cận này không phủ nhận ngẫu nhiên; nó hiểu ngẫu nhiên trong mạng lưới rộng hơn của các quá trình và quan hệ khách quan."),
  ]),
  ("6. Trí tuệ qua các tôn giáo và nền văn minh", [
    ("p", "Các truyền thống tôn giáo đã phát triển những giải thích khác nhau về vận may, khổ đau, định mệnh, sự quan phòng và trách nhiệm con người. Chúng được trình bày trong bối cảnh lịch sử và thần học riêng — đó không phải là những học thuyết có thể hoán đổi cho nhau, cũng không phải bằng chứng khoa học về một cơ chế may mắn."),
    ("h3", "6.1. Phật giáo — Kinh Sivaka (Tương Ưng Bộ 36.21)"),
    ("p", "Trong [Kinh Sivaka](https://www.dhammatalks.org/suttas/SN/SN36_21.html), Đức Phật bác bỏ khẳng định mọi cảm thọ vui hay khổ đều chỉ do hành động quá khứ, nêu nhiều điều kiện khả dĩ: rối loạn thân thể, thay đổi khí hậu, hành vi bất cẩn, thương tích và kết quả của nghiệp. Không thể quy trải nghiệm của con người về một cách giải thích nhân quả duy nhất. **Diễn giải CarboEvera:** cần xem xét một trải nghiệm thuận lợi hay bất lợi qua những điều kiện thật của nó; quy mọi kết quả về một hành động trong quá khứ là bỏ qua tính phức tạp của nhân quả, và khổ đau không chứng tỏ người chịu khổ đáng phải chịu như vậy."),
    ("h3", "6.2. Kitô giáo và Do Thái giáo — Truyền Đạo 9:11–12"),
    ("p", "[Truyền Đạo 9:11–12](https://www.biblegateway.com/passage/?search=Ecclesiastes+9%3A11-12&version=NIV) nhận xét thành công không phải lúc nào cũng đến theo sức mạnh, tốc độ, kỹ năng hay trí tuệ; hoàn cảnh và thời điểm ảnh hưởng đến kết quả của nỗ lực. Châm Ngôn 16:33 đặt những quyết định tưởng như ngẫu nhiên trong sự tể trị của Thiên Chúa — những chiều khác nhau của tư tưởng Kinh Thánh. **Diễn giải CarboEvera:** năng lực và sự chuẩn bị không bảo đảm thành công; con người hành động trong những điều kiện vượt quá hiểu biết và kiểm soát của mình."),
    ("h3", "6.3. Ấn Độ giáo — Bhagavad Gita 2.47"),
    ("p", "[Bhagavad Gita 2.47](https://www.bhagavadgita.org.in/Chapters/2/47) dạy hành động theo bổn phận mà không dính mắc vào kết quả, và không lấy sự bất định làm cớ để không hành động. **Diễn giải CarboEvera:** phân biệt hành động có trách nhiệm với kỳ vọng kiểm soát mọi hệ quả; kết quả bất định không xóa đi giá trị của sự chuẩn bị, nỗ lực và trách nhiệm đạo đức."),
    ("h3", "6.4. Nho giáo — Luận Ngữ, Quyển XII, mục 5"),
    ("p", "Trong [Luận Ngữ XII.5](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/XII), Tử Hạ đáp lại nỗi buồn của Tư Mã Ngưu bằng cách nhấn mạnh phẩm hạnh, hành xử, quan hệ và giới hạn của những điều con người quyết định được. Đây không phải là một lý thuyết chính thức về may mắn mà là góc nhìn đạo đức trước những hoàn cảnh ta không lựa chọn. **Diễn giải CarboEvera:** hoàn cảnh bên ngoài không hoàn toàn quyết định chất lượng hành xử; con người vẫn có thể nuôi dưỡng trách nhiệm, sự tôn trọng và những mối quan hệ có ý nghĩa."),
    ("h3", "6.5. Một phân biệt cần thiết"),
    ("p", "Nghiệp, sự quan phòng, định mệnh, vận may và ngẫu nhiên có ý nghĩa khác nhau giữa các truyền thống. CarboEvera so sánh mà không gộp chúng thành một học thuyết phổ quát. Mục đích là tìm hiểu các nền văn minh tiếp cận sự bất định và hành động của con người ra sao, không phải khẳng định rằng tất cả đều dạy cùng một lý thuyết về may mắn."),
  ]),
  ("7. Nguyên lý và định lý toán học liên quan đến may mắn", [
    ("p", "Toán học không có định lý chứng minh may mắn là một lực vật lý. Một số nguyên lý đã xác lập giúp giải thích vì sao con người cảm nhận một kết quả là may mắn."),
    ("h3", "7.1. Luật số lớn"),
    ("p", "Dưới những giả định của nó, trung bình mẫu của các quan sát độc lập lặp lại với cùng kỳ vọng hội tụ về kỳ vọng đó khi số quan sát tăng — xem [bài học Luật số lớn của Penn State](https://online.stat.psu.edu/stat100/Lesson07) và [ghi chú của University of Maryland](https://www.math.umd.edu/old/undergraduate/courses/dcp/S400/laws.pdf)."),
    ("formula", "(X₁ + X₂ + … + Xₙ) / n → μ   khi n tăng"),
    ("p", "**Liên hệ với may mắn:** một chuỗi thuận lợi bất thường có thể xảy ra trong thời gian ngắn; qua nhiều lần lặp độc lập, giá trị trung bình sẽ ổn định hơn. Định lý không có nghĩa là xui xẻo sẽ được bù lại bằng may mắn — sự việc ngẫu nhiên độc lập không có trí nhớ."),
    ("h3", "7.2. Xác suất có điều kiện và định lý Bayes"),
    ("formula", "P(A|B) = P(B|A) · P(A) / P(B)"),
    ("p", "**Liên hệ với may mắn:** khi thiếu bối cảnh, một sự việc có thể trông cực kỳ may mắn; thông tin mới có thể cho thấy nó dễ xảy ra hơn ta tưởng. Một cơ hội việc làm bất ngờ có thể đến từ mạng lưới quan hệ, kinh nghiệm và chuẩn bị."),
    ("h3", "7.3. Giá trị kỳ vọng"),
    ("formula", "E(X) = Σᵢ xᵢ · P(X = xᵢ)"),
    ("p", "**Liên hệ với may mắn:** một kết quả thuận lợi đơn lẻ không nhất thiết có nghĩa là quyết định đúng. Người trúng xổ số có thể đã đưa ra một quyết định có kỳ vọng tài chính rất thấp; ngược lại, một quyết định hợp lý vẫn có thể cho kết quả bất lợi. Cần tách riêng chất lượng của quyết định với một kết quả đơn lẻ."),
    ("h3", "7.4. Tính độc lập và ngụy biện con bạc"),
    ("p", "Nếu các sự việc độc lập, một kết quả không làm thay đổi phân phối xác suất của kết quả tiếp theo: sau nhiều lần đồng xu cân đối ra mặt ngửa, xác suất ra mặt sấp vẫn là 1/2. Tin rằng theo toán học thì “đã đến lượt” một kết quả thuận lợi chính là ngụy biện con bạc: đó là lỗi suy luận, không phải quy luật xác suất."),
    ("h3", "7.5. Một phân biệt thực tiễn"),
    ("p", "Các nguyên lý này giúp giải thích sự bất định, tính đều đặn thống kê và việc ra quyết định. Chúng không chứng minh một thuộc tính vĩnh viễn gọi là may mắn, cũng không chứng minh sự việc thuận lợi được phân bổ theo mức độ xứng đáng về đạo đức."),
  ]),
  ("8. Tổng hợp và phân tích phê phán", [
    ("table", [["Chiều phân tích", "Câu hỏi trung tâm"],
               ["Điều kiện khách quan", "Điều gì thật sự đã xảy ra?"],
               ["Nhân quả", "Quá trình nào tạo ra kết quả?"],
               ["Tính ngẫu hợp", "Yếu tố nào đã có thể diễn ra theo cách khác?"],
               ["Chủ thể con người", "Người đó tác động hay kiểm soát được gì?"],
               ["Đánh giá", "Vì sao kết quả thuận lợi cho người này vào lúc này?"]]),
    ("h3", "8.1. May mắn và nhân quả không đối lập"),
    ("p", "Một sự việc có nguyên nhân xác định được vẫn có thể coi là may mắn — sống sót qua tai nạn vì nhiều điều kiện vật lý kết hợp thuận lợi. Nó có nguyên nhân, dù người đó không dự đoán hay kiểm soát được tương tác của chúng."),
    ("h3", "8.2. May mắn và nỗ lực có thể cùng tồn tại"),
    ("p", "Sự chuẩn bị, tri thức, kỹ năng và hành động giúp ta nhận ra và tận dụng cơ hội, nhưng không bảo đảm kết quả thuận lợi. Một khám phá bất ngờ của nhà khoa học là sự kết hợp giữa chuẩn bị, quan sát, cộng tác và điều không lường trước. May mắn không nên phủ nhận nỗ lực hay điều kiện bên ngoài."),
    ("h3", "8.3. May mắn mang tính quan hệ, không phổ quát"),
    ("p", "Một sự việc có thể có lợi cho người này nhưng gây hại cho người khác; cùng một thay đổi kinh tế có thể tạo cơ hội cho nhóm này và khó khăn cho nhóm khác. Hãy hỏi ai được lợi, ai chịu chi phí, hệ quả phát triển ra sao theo thời gian."),
    ("h3", "8.4. May mắn không nên thành cớ cho bất bình đẳng"),
    ("p", "Gọi ai đó là may mắn có thể che khuất những điều kiện vật chất và xã hội — giáo dục, y tế, nhà ở ổn định, nguồn lực gia đình, mạng lưới nghề nghiệp — định hình cơ hội. Phân tích duy vật đặt câu hỏi những lợi thế ấy được tạo ra, phân phối, duy trì và biến đổi thế nào."),
    ("h3", "8.5. May mắn không chứng tỏ sự ưu việt về đạo đức"),
    ("p", "Kết quả thuận lợi không chứng minh trí tuệ, đức hạnh hay sự xứng đáng; kết quả bất lợi không chứng minh quyết định kém hay người đó đáng phải chịu khổ. Cần phân biệt rõ kết quả, ý định, cách hành xử và trách nhiệm — vấn đề [may rủi đạo đức](https://plato.stanford.edu/entries/moral-luck/) và tranh luận triết học rộng hơn trong [mục Luck của Internet Encyclopedia of Philosophy](https://iep.utm.edu/luck/)."),
  ]),
  ("9. Ví dụ và phản ví dụ", [
    ("p", "**Ví dụ 1 — người nông dân và cơn mưa.** Đất đã được chuẩn bị, hạn hán kéo dài, rồi một cơn mưa bất ngờ đến đúng lúc cứu cả vụ mùa: sự chuẩn bị, điều kiện môi trường và thời điểm đã tương tác với nhau. Mưa không phải phần thưởng kỳ diệu; đó là sự việc tự nhiên có hệ quả thuận lợi trong bối cảnh này."),
    ("p", "**Ví dụ 2 — khám phá khoa học bất ngờ.** Sau nhiều năm nghiên cứu, một quan sát không lường trước hé lộ hiện tượng mới. Ngẫu nhiên và sự chuẩn bị cùng góp phần."),
    ("p", "**Ví dụ 3 — trúng xổ số.** Đây là kết quả thuận lợi phần lớn nằm ngoài tầm kiểm soát của người trúng. Nó không chứng minh rằng người đó luôn may mắn, cũng không chứng minh rằng mua thêm vé sẽ có lợi về tài chính."),
    ("p", "**Ví dụ 4 — cơ hội do điều kiện xã hội tạo ra.** Hai ứng viên năng lực ngang nhau; một người có giáo dục, quan hệ và hỗ trợ tài chính tốt hơn. Nếu chỉ gọi thành công ấy là may mắn, ta đã bỏ qua những điều kiện vật chất định hình cơ hội của cả hai."),
    ("p", "**Phản ví dụ 1 — lợi ích thường lệ.** Tiền lương nhận đúng theo hợp đồng là có lợi, nhưng thường không ai gọi đó là vận may."),
    ("p", "**Phản ví dụ 2 — vật may mắn.** Sở hữu một hòn đá hay con số không tạo ra một cơ chế nhân quả nào làm thay đổi sự việc bên ngoài; ý nghĩa văn hóa và tâm lý của nó khác với tác động nhân quả đã được khoa học chứng minh."),
    ("p", "**Phản ví dụ 3 — kết quả thuận lợi từ quyết định kém.** Một khoản đầu tư liều lĩnh bất ngờ có lãi; kết quả ấy không chứng minh quyết định là hợp lý hay chiến lược sẽ tiếp tục thành công."),
  ]),
  ("10. Những điều còn chưa biết", [
    ("ul", ["Một sự việc có nhất thiết phải hiếm mới được coi là may mắn không?",
            "Một sự việc có thể là may mắn nếu người trong cuộc không bao giờ biết đến lợi ích của nó không?",
            "Làm thế nào để phân biệt may mắn với sự thuận lợi thông thường?",
            "Một kết quả có thể đồng thời là may mắn với người này và rủi ro với người khác không?",
            "Thành công của con người đến từ hành động cá nhân, hoàn cảnh thừa hưởng và cấu trúc xã hội ở mức độ nào?",
            "Con người có thể cải thiện có hệ thống khả năng gặp cơ hội thuận lợi mà không kiểm soát được kết quả không?",
            "Xã hội nên phân biệt trách nhiệm cá nhân với hoàn cảnh ngoài tầm kiểm soát như thế nào?"]),
    ("p", "Những câu hỏi này còn để ngỏ trong triết học, tâm lý học, kinh tế học, đạo đức học và khoa học xã hội."),
  ]),
 ],
 "related": "11. Tri thức liên quan",
 "related_core": "Khái niệm cốt lõi: Xui xẻo · Ngẫu nhiên · Xác suất · Nhân quả · Tất yếu · Tính ngẫu hợp · Định mệnh · Ý chí tự do · Chủ thể · Rủi ro · Bất định · May rủi đạo đức · Tình cờ may mắn · Cơ hội · Trách nhiệm · Hạnh phúc.",
 "related_disc": "Lĩnh vực liên quan — Toán học: Xác suất và Thống kê. Vật lý: Nhân quả, Tất định và Ngẫu nhiên. Tâm lý học: Thiên kiến nhận thức và Quy kết. Triết học: Đạo đức học, Siêu hình học và Duy vật biện chứng. Xã hội học: Bất bình đẳng xã hội và Cơ hội. Kinh tế học: Rủi ro, Giá trị kỳ vọng và Lý thuyết quyết định.",
 "chapters": "Chương truyện liên quan",
 "chapter_note": "Phần mở đầu Saga 1 gợi suy nghĩ về điều kiện và kết quả. Đây là gợi ý đọc theo chủ đề của cả Saga.",
 "saga": "Ngôi sao đã tạo nên chúng ta",
 "stories": "Truyện Tản mạn liên quan",
 "bad_luck": "Xui xẻo", "good": "Tốt", "bad": "Xấu",
 "wiki_hub": "Hệ tri thức Wiki",
 "learn_math": "Học Toán",
 "references": "12. Tài liệu tham khảo và đọc thêm",
 "discussion": "Tham gia thảo luận",
 "invite": "Gửi ví dụ phản biện hoặc đính chính nguồn",
 "history": "13. Lịch sử định nghĩa",
 "versions": "Phiên bản 0.1: mô tả may mắn chủ yếu là kết quả thuận lợi bất ngờ. Phiên bản 2.0: đưa vào quan hệ giữa kết quả thuận lợi, nhu cầu cá nhân, hoàn cảnh và kiểm soát một phần. Phiên bản 3.0: giữ định nghĩa khái niệm gốc, mở rộng phân tích nhân quả, tính ngẫu hợp, chủ thể con người, điều kiện vật chất, truyền thống triết học, góc nhìn tôn giáo, xác suất và bối cảnh xã hội.",
 "principle": "**Nguyên tắc biên tập CarboEvera.** May mắn không thay thế việc hiểu thực tại. Để hiểu vì sao một kết quả thuận lợi, hãy xét những điều kiện tạo ra nó, các mối quan hệ qua đó nó nảy sinh, vai trò hành động con người và hoàn cảnh hệ quả của nó được trải nghiệm. **Hiểu điều kiện. Xét nguyên nhân. Nhận ra giới hạn kiểm soát. Hành động trong thực tại.**",
}
FR = {
 "domains": "Domaines de connaissance : Philosophie · Probabilités et statistiques · Psychologie · Éthique · Sociologie",
 "status": "Statut épistémique : définition originale CarboEvera (proposée), nourrie de connaissances philosophiques et scientifiques établies — ce n'est pas un fait scientifique établi.",
 "definition": "1. Définition originale",
 "central": "**L'idée centrale :** la chance n'est pas une force indépendante qui fait arriver les choses. C'est une manière de décrire le rapport entre un résultat, une personne, les conditions qui l'entourent et ce qu'elle peut gagner ou perdre.",
 "sections": [
  ("2. En mots simples", [
    ("p", "Imaginez la pluie après des semaines de sécheresse. Pour l'agriculteur dont les cultures dépérissent, elle peut être une chance. Pour la famille dont le mariage en plein air a lieu cet après-midi-là, la même pluie peut être une malchance."),
    ("p", "La pluie elle-même n'est ni chanceuse ni malchanceuse. Sa signification dépend des circonstances, des personnes touchées et des conséquences. **L'événement est objectif, mais sa valeur est relationnelle.**"),
  ]),
  ("3. Comprendre le concept", [
    ("h3", "3.1. Un résultat réel"),
    ("p", "La chance est liée à quelque chose qui arrive ou à une condition qui existe. Un souhait, une prédiction, un porte-bonheur ou un sentiment d'optimisme n'est pas en soi un résultat favorable."),
    ("h3", "3.2. Le caractère favorable"),
    ("p", "Le résultat doit apporter un bénéfice réel à la personne concernée, et pas seulement paraître bénéfique. Gagner une grosse somme peut sembler heureux puis nuire à long terme ; perdre une occasion peut mener vers une meilleure voie. L'évaluation dépend des conséquences, pas seulement de la première réaction émotionnelle."),
    ("h3", "3.3. Des conditions en interaction"),
    ("p", "Les résultats naissent de facteurs en interaction : conditions naturelles et processus environnementaux ; circonstances sociales et économiques ; événements antérieurs et conditions historiques ; décisions, capacités et préparation individuelles ; actions d'autrui ; événements aléatoires ou imprévisibles. Aucun facteur unique n'explique nécessairement l'ensemble."),
    ("h3", "3.4. Un contrôle partiel"),
    ("p", "On peut influencer beaucoup d'événements sans contrôler toutes les conditions de leurs résultats. L'agriculteur prépare le sol, choisit les cultures, gère l'irrigation et suit la météo, sans décider seul de la pluie ni de la température. La chance décrit souvent la contribution favorable de conditions en partie ou entièrement hors du contrôle individuel."),
    ("h3", "3.5. Contexte historique et temporel"),
    ("p", "Un événement peut être favorable à un moment et défavorable à un autre. Une invention profite d'abord à un petit groupe puis transforme une société ; une ressource autrefois richesse peut devenir source de dommage environnemental. La chance se juge dans des circonstances changeantes et des conséquences à long terme."),
  ]),
  ("4. Perspective scientifique", [
    ("p", "La science ne reconnaît pas la chance comme force physique indépendante ni substance mesurable. Les disciplines scientifiques étudient les processus communément dits chanceux ou malchanceux."),
    ("h3", "4.1. Probabilité et incertitude"),
    ("p", "La probabilité décrit l'incertitude dans un cadre mathématique. Pour une pièce équilibrée, la probabilité de pile est 1/2 ; cinq piles de suite ne changent pas celle du lancer suivant si les lancers sont indépendants — voir le [manuel NIST/SEMATECH sur la loi binomiale](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm). Un résultat surprenant n'implique pas automatiquement une force cachée."),
    ("p", "La probabilité décrit la vraisemblance de résultats sous des hypothèses précises. L'enquête causale examine les mécanismes. La chance décrit l'évaluation d'un résultat par rapport à une personne touchée. Ces questions sont liées, non interchangeables."),
    ("h3", "4.2. Causalité et systèmes complexes"),
    ("p", "Un résultat peut être imprévisible sans être sans cause. Météo, systèmes biologiques, marchés et interactions sociales comptent de nombreuses variables et rétroactions ; l'information limitée rend les résultats difficiles à prévoir. Ce qu'on appelle chance peut refléter l'écart entre la complexité du réel et notre capacité à le comprendre, le prévoir ou l'influencer."),
    ("h3", "4.3. Psychologie et perception"),
    ("p", "On n'évalue pas les événements de façon neutre : mémoire, attentes, attention, émotions et expériences influencent l'interprétation. Qui s'attend à échouer peut manquer une occasion ; qui observe et se prépare peut la reconnaître. La pensée positive ne contrôle pas les événements extérieurs, mais croyances et comportements influencent les réponses aux occasions et aux contraintes."),
    ("h3", "4.4. Chance et responsabilité morale"),
    ("p", "Deux personnes prennent des décisions semblables mais vivent des résultats très différents à cause de circonstances hors de leur contrôle : faut-il les juger différemment ? La philosophie étudie cela comme [chance morale](https://plato.stanford.edu/entries/moral-luck/). Résultats, intentions, décisions et responsabilité doivent être analysés séparément."),
  ]),
  ("5. Perspectives philosophiques", [
    ("h3", "5.1. Philosophie grecque antique : hasard et limites du contrôle humain"),
    ("p", "**Aristote — Tychè (τύχη) et Automaton (αὐτόματον).** Dans la [Physique, livre II](https://classics.mit.edu/Aristotle/physics.2.ii.html), Aristote examine hasard et spontanéité comme causes accidentelles : aller au marché pour une raison ordinaire et rencontrer par surprise un débiteur. La rencontre n'était pas le but visé, mais produit un résultat bénéfique — un événement peut avoir des causes sans être le résultat visé des actions qui l'ont produit. L'[Éthique à Nicomaque](https://classics.mit.edu/Aristotle/nicomachaen.html) considère biens extérieurs, vertu, bonheur et circonstances hors de contrôle. **Interprétation CarboEvera :** la chance peut naître lorsque des processus causaux indépendants ou indirectement liés se croisent et produisent un résultat favorable à une personne donnée."),
    ("p", "**Épicure — nécessité, hasard et action humaine.** Dans la [Lettre à Ménécée](https://classics.mit.edu/Epicurus/menoec.html), Épicure distingue ce qui arrive par nécessité, par hasard et par l'action humaine, rejetant un destin qui gouvernerait tout. Cela évite deux erreurs opposées : tout serait prédéterminé, ou tout serait contrôlable par l'effort. **Interprétation CarboEvera :** la vie humaine se développe par l'interaction de conditions objectives, d'événements contingents et d'actions délibérées."),
    ("p", "**Stoïcisme — Épictète.** Le [Manuel, chapitre 1](https://epictetus-enchiridion.org/en/quotes/what-is-up-to-us/) distingue ce qui dépend de nous de ce qui n'en dépend pas : jugements, intentions et choix diffèrent de la réputation, des biens et des actions d'autrui. Ce n'est pas de la passivité, mais une distinction pratique. **Interprétation CarboEvera :** comprendre la chance exige de reconnaître la frontière entre action personnelle et conditions extérieures, en agissant de façon responsable dans sa sphère d'influence."),
    ("h3", "5.2. Matérialisme dialectique : la chance comme rapport entre conditions objectives et action humaine"),
    ("p", "Héraclite a souligné changement, tension et interconnexion du réel ; Platon a développé la dialectique par le dialogue ; Démocrite a contribué aux explications matérialistes de la nature. Fondations, pas encore matérialisme dialectique sous sa forme historique moderne. [Hegel](https://plato.stanford.edu/entries/hegel-dialectics/) a développé une théorie du développement dialectique dans un système idéaliste ; Marx a transformé la méthode en plaçant conditions matérielles et historiques au centre — voir la [Routledge Encyclopedia of Philosophy sur le matérialisme dialectique](https://www.rep.routledge.com/articles/thematic/dialectical-materialism/)."),
    ("p", "**Marx et Engels** ont souligné que les humains agissent dans des conditions matérielles qu'ils n'ont pas simplement choisies : position sociale, circonstances historiques et accès aux ressources influencent les occasions ; l'effort peut changer probabilité et conséquences ; l'imprévu peut rediriger un développement ; un résultat favorable ne doit pas être automatiquement attribué au seul mérite individuel — voir [Friedrich Engels dans la Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/engels/). **Lénine** a développé l'analyse matérialiste de la connaissance, de la contradiction et du rapport entre réalité objective et conscience humaine : examiner conditions matérielles et relations plutôt que les apparences."),
    ("p", "**Synthèse CarboEvera.** Du point de vue du matérialisme dialectique, la chance n'est pas une force extérieure agissant indépendamment du réel. Elle décrit un résultat favorable né de l'interaction de conditions objectives, de processus causaux, d'événements contingents et d'activité humaine, évalué par rapport à un sujet et à un contexte historique donnés. Questions importantes : quelles conditions matérielles ont rendu le résultat possible ? Quels processus causaux y ont contribué ? Quels facteurs étaient nécessaires, lesquels contingents ? Que pouvait influencer l'individu, que restait-il hors de son contrôle ? Qui a bénéficié, qui a été désavantagé, sur quelle période ? Comment le résultat peut-il changer avec les circonstances ? Cette approche ne nie pas le hasard ; elle le comprend dans le réseau plus large des processus et relations objectifs."),
  ]),
  ("6. Sagesses des religions et des civilisations", [
    ("p", "Les traditions religieuses ont développé différentes explications du bonheur, de la souffrance, du destin, de la providence et de la responsabilité. Elles sont présentées dans leurs contextes historiques et théologiques propres — ni doctrines interchangeables, ni preuves scientifiques d'un mécanisme de la chance."),
    ("h3", "6.1. Bouddhisme — le Sivaka Sutta (Saṃyutta Nikāya 36.21)"),
    ("p", "Dans le [Sivaka Sutta](https://www.dhammatalks.org/suttas/SN/SN36_21.html), le Bouddha conteste l'idée que toute expérience agréable ou douloureuse serait causée uniquement par les actions passées, citant plusieurs conditions possibles : troubles corporels, changements de climat, négligence, blessure et résultats du kamma. L'expérience humaine ne se réduit pas à une seule explication causale. **Interprétation CarboEvera :** examiner une expérience favorable ou défavorable à travers ses conditions réelles ; tout rapporter à une action antérieure ignore la complexité causale, et la souffrance ne prouve pas qu'on la mérite."),
    ("h3", "6.2. Christianisme et judaïsme — Ecclésiaste 9:11–12"),
    ("p", "[Ecclésiaste 9:11–12](https://www.biblegateway.com/passage/?search=Ecclesiastes+9%3A11-12&version=NIV) observe que le succès ne suit pas toujours force, vitesse, habileté ou sagesse ; circonstances et moment affectent les résultats de l'effort. Proverbes 16:33 place des décisions apparemment aléatoires dans la souveraineté divine — dimensions différentes de la pensée biblique. **Interprétation CarboEvera :** capacité et préparation ne garantissent pas le succès ; on agit dans des conditions qui dépassent connaissance et contrôle."),
    ("h3", "6.3. Hindouisme — Bhagavad Gita 2.47"),
    ("p", "La [Bhagavad Gita 2.47](https://www.bhagavadgita.org.in/Chapters/2/47) enseigne d'agir selon le devoir sans attachement au résultat, sans faire de l'incertitude une raison d'inaction. **Interprétation CarboEvera :** distinguer l'action responsable de l'attente de contrôler toutes les conséquences ; un résultat incertain n'efface pas la valeur de la préparation, de l'effort et de la responsabilité éthique."),
    ("h3", "6.4. Confucianisme — les Entretiens, livre XII, section 5"),
    ("p", "Dans les [Entretiens XII.5](https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_1/Confucian_Analects/XII), Zixia répond à la tristesse de Sima Niu en soulignant caractère, conduite, relations et limites de ce qu'on peut déterminer. Pas une théorie formelle de la chance, mais une perspective éthique face aux circonstances hors de choix. **Interprétation CarboEvera :** les circonstances extérieures ne déterminent pas entièrement la qualité de la conduite ; on peut cultiver responsabilité, respect et relations significatives."),
    ("h3", "6.5. Une distinction nécessaire"),
    ("p", "Karma, providence divine, destin, fortune et hasard ont des sens différents selon les traditions. CarboEvera compare sans les fusionner en une doctrine universelle — pour comprendre comment les civilisations ont abordé incertitude et action humaine, non pour affirmer qu'elles enseignent toutes la même théorie de la chance."),
  ]),
  ("7. Principes et théorèmes mathématiques liés à la chance", [
    ("p", "Les mathématiques n'offrent aucun théorème prouvant la chance comme force physique. Plusieurs principes établis aident à expliquer pourquoi on vit des résultats comme chanceux."),
    ("h3", "7.1. Loi des grands nombres"),
    ("p", "Sous ses hypothèses, la moyenne d'observations indépendantes répétées de même espérance converge vers cette espérance quand leur nombre augmente — voir la [leçon de Penn State sur la loi des grands nombres](https://online.stat.psu.edu/stat100/Lesson07) et les [notes de l'University of Maryland](https://www.math.umd.edu/old/undergraduate/courses/dcp/S400/laws.pdf)."),
    ("formula", "(X₁ + X₂ + … + Xₙ) / n → μ   quand n augmente"),
    ("p", "**Lien avec la chance :** une série favorable inhabituelle peut survenir à court terme ; sur de nombreuses répétitions indépendantes, le comportement moyen se stabilise. Le théorème ne signifie pas que la malchance doit être compensée — les événements aléatoires indépendants n'ont pas de mémoire."),
    ("h3", "7.2. Probabilité conditionnelle et théorème de Bayes"),
    ("formula", "P(A|B) = P(B|A) · P(A) / P(B)"),
    ("p", "**Lien avec la chance :** un événement peut sembler extraordinairement chanceux sans contexte ; une information nouvelle peut montrer qu'il était plus probable qu'on ne le pensait. Une occasion d'emploi inattendue peut venir de réseaux, d'expérience et de préparation."),
    ("h3", "7.3. Espérance mathématique"),
    ("formula", "E(X) = Σᵢ xᵢ · P(X = xᵢ)"),
    ("p", "**Lien avec la chance :** un résultat favorable unique ne signifie pas forcément une bonne décision. Un gain de loterie peut suivre une décision d'espérance financière très faible ; une décision rationnelle peut aboutir défavorablement. Qualité de décision et résultat unique doivent être séparés."),
    ("h3", "7.4. Indépendance et sophisme du joueur"),
    ("p", "Si les événements sont indépendants, un résultat ne change pas la distribution du suivant : après plusieurs piles avec une pièce équilibrée, face reste à 1/2. Croire qu'un résultat favorable est désormais mathématiquement dû est le sophisme du joueur — une erreur de raisonnement, pas une loi de probabilité."),
    ("h3", "7.5. Une distinction pratique"),
    ("p", "Ces principes expliquent incertitude, régularité statistique et décision. Ils ne prouvent ni une propriété permanente appelée chance, ni une distribution des événements favorables selon le mérite moral."),
  ]),
  ("8. Synthèse et analyse critique", [
    ("table", [["Dimension", "Question centrale"],
               ["Conditions objectives", "Que s'est-il réellement passé ?"],
               ["Causalité", "Quels processus ont produit le résultat ?"],
               ["Contingence", "Quels facteurs auraient pu se dérouler autrement ?"],
               ["Action humaine", "Que pouvait influencer ou contrôler la personne ?"],
               ["Évaluation", "Pourquoi le résultat était-il favorable à cette personne à ce moment ?"]]),
    ("h3", "8.1. Chance et causalité ne sont pas opposées"),
    ("p", "Un événement aux causes identifiables peut encore être dit chanceux — survivre à un accident parce que plusieurs conditions physiques se combinent favorablement. Il a des causes, même si leur interaction n'était ni prévisible ni contrôlable."),
    ("h3", "8.2. Chance et effort peuvent coexister"),
    ("p", "Préparation, connaissance, compétence et action influencent la reconnaissance et l'usage des occasions, sans garantir un résultat favorable. Une découverte inattendue mêle préparation, observation, collaboration et imprévu. La chance ne doit écarter ni l'effort ni les conditions extérieures."),
    ("h3", "8.3. La chance est relationnelle, non universelle"),
    ("p", "Un événement peut bénéficier à l'un et nuire à l'autre ; un même changement économique crée des occasions pour un groupe et des difficultés pour un autre. Demander qui bénéficie, qui supporte les coûts et comment les conséquences évoluent."),
    ("h3", "8.4. La chance ne doit pas excuser l'inégalité"),
    ("p", "Dire quelqu'un chanceux peut cacher les conditions matérielles et sociales — éducation, santé, logement stable, ressources familiales, réseaux professionnels — qui façonnent les occasions. Une analyse matérialiste demande comment ces avantages sont produits, distribués, maintenus et transformés."),
    ("h3", "8.5. La chance n'établit pas de supériorité morale"),
    ("p", "Un résultat favorable ne prouve ni sagesse, ni vertu, ni mérite ; un résultat défavorable ne prouve ni mauvaises décisions ni souffrance méritée. Résultat, intention, conduite et responsabilité doivent rester distincts — problème de la [chance morale](https://plato.stanford.edu/entries/moral-luck/) et débat plus large dans l'[article Luck de l'Internet Encyclopedia of Philosophy](https://iep.utm.edu/luck/)."),
  ]),
  ("9. Exemples et contre-exemples", [
    ("p", "**Exemple 1 — l'agriculteur et la pluie.** Sol préparé, longue sécheresse, pluie inattendue au moment critique sauve la récolte : préparation, conditions environnementales et moment interagissent. La pluie n'est pas une récompense magique ; événement naturel aux conséquences favorables dans ce contexte."),
    ("p", "**Exemple 2 — une découverte scientifique inattendue.** Des années de recherche, puis une observation imprévue révèle un phénomène nouveau. Hasard et préparation travaillent ensemble."),
    ("p", "**Exemple 3 — gagner à la loterie.** Résultat favorable largement hors du contrôle du gagnant, sans prouver une nature chanceuse permanente ni que davantage de billets produiront un résultat financier favorable."),
    ("p", "**Exemple 4 — une occasion créée par les conditions sociales.** Deux candidats également capables ; l'un dispose d'une meilleure éducation, de réseaux et d'un soutien financier. Dire le succès uniquement chanceux ignore les conditions matérielles des deux parcours."),
    ("p", "**Contre-exemple 1 — un bénéfice routinier.** Un salaire attendu selon un contrat convenu est bénéfique, mais pas ordinairement un coup de chance."),
    ("p", "**Contre-exemple 2 — un objet porte-bonheur.** Posséder une pierre ou un numéro n'établit aucun mécanisme causal changeant les événements extérieurs ; signification culturelle et psychologique diffère des effets causaux démontrés scientifiquement."),
    ("p", "**Contre-exemple 3 — un résultat favorable d'une mauvaise décision.** Un investissement imprudent rapporte par surprise ; le résultat ne prouve ni décision rationnelle ni réussite future de la stratégie."),
  ]),
  ("10. Ce que nous ne savons pas encore", [
    ("ul", ["Un événement doit-il être improbable pour compter comme chance ?",
            "Un événement peut-il être chanceux si la personne n'en connaît jamais le bénéfice ?",
            "Comment distinguer chance et simple bonne fortune ?",
            "Un résultat peut-il être simultanément heureux pour l'un et malheureux pour l'autre ?",
            "Quelle part du succès humain revient à l'action individuelle, aux circonstances héritées et aux structures sociales ?",
            "Peut-on améliorer systématiquement l'exposition aux occasions favorables sans contrôler les résultats ?",
            "Comment la société doit-elle distinguer responsabilité individuelle et circonstances hors de contrôle ?"]),
    ("p", "Ces questions concernent encore philosophie, psychologie, économie, éthique et sciences sociales."),
  ]),
 ],
 "related": "11. Connaissances liées",
 "related_core": "Concepts centraux : Malchance · Hasard · Probabilité · Causalité · Nécessité · Contingence · Destin · Libre arbitre · Action · Risque · Incertitude · Chance morale · Sérendipité · Occasion · Responsabilité · Bonheur.",
 "related_disc": "Disciplines liées — Mathématiques : probabilités et statistiques. Physique : causalité, déterminisme et hasard. Psychologie : biais cognitifs et attribution. Philosophie : éthique, métaphysique et matérialisme dialectique. Sociologie : inégalité sociale et occasions. Économie : risque, espérance et théorie de la décision.",
 "chapters": "Chapitres liés",
 "chapter_note": "L'ouverture de la Saga 1 offre un compagnon thématique sur conditions et résultats. Suggestion de lecture pour l'ensemble de la saga.",
 "saga": "L'étoile qui nous a faits",
 "stories": "Histoires d'Observatoire liées",
 "bad_luck": "La malchance", "good": "Le bien", "bad": "Le mal",
 "wiki_hub": "Système de connaissances Wiki",
 "learn_math": "Apprendre les mathématiques",
 "references": "12. Références et lectures complémentaires",
 "discussion": "Rejoindre la discussion",
 "invite": "Envoyer un contre-exemple ou une correction de source",
 "history": "13. Historique de la définition",
 "versions": "Version 0.1 : décrivait la chance surtout comme résultat favorable inattendu. Version 2.0 : introduisait le rapport entre résultats favorables, besoins individuels, circonstances et contrôle partiel. Version 3.0 : conserve la définition conceptuelle originale en élargissant l'analyse de la causalité, de la contingence, de l'action humaine, des conditions matérielles, des traditions philosophiques, des perspectives religieuses, des probabilités et du contexte social.",
 "principle": "**Principe éditorial CarboEvera.** La chance ne remplace pas la compréhension du réel. Pour comprendre pourquoi un résultat est favorable, examiner les conditions qui l'ont produit, les relations par lesquelles il a émergé, le rôle de l'action humaine et les circonstances où ses conséquences sont vécues. **Comprendre les conditions. Examiner les causes. Reconnaître les limites du contrôle. Agir dans le réel.**",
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


def entry(lang, concept_id, story_links):
    """Render the V3.0 article body in the shared reader shell."""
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
            elif kind == "formula":
                result.append(f'<p class="ce-formula" style="text-align:center;font-size:1.15em">{escape(value)}</p>')
            elif kind == "table":
                head = "".join(f"<th>{escape(c)}</th>" for c in value[0])
                rows = "".join("<tr>" + "".join(f"<td>{escape(c)}</td>" for c in r) + "</tr>" for r in value[1:])
                result.append(f'<div style="overflow-x:auto"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
            else:
                result.append(f"<p>{_inline(value)}</p>")
    result.extend([
        heading(t["related"]),
        f'<p><a data-ce-concept-id="CE-CON-000002" href="/{lang}/wiki/bad-luck/">{escape(t["bad_luck"])}</a> · '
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




