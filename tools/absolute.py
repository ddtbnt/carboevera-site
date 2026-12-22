"""Public V1.1 Absolute entry for the shared Wiki reader.

Canonical concept CE-CON-000006. Original CarboEvera definition
(epistemic status: proposed), informed by established philosophical,
scientific and religious knowledge. Not an established fact.
Version 1.1 follows Thọ's full twelve-section text. The canonical
Vietnamese definition is kept verbatim at the head of the Vietnamese
article; English and French preserve its identify/control/exclude
elements while also presenting Thọ's expanded English formulation.
"""
import re
from html import escape

VERSION = "1.1"
DEFINITION = {
    "en": "Absolute is the property of stability, determinacy, or invariance of a thing, state, value, or outcome within a scope bounded by conditions, relationships, and influencing factors that have been fully identified. Absoluteness within this scope is established when the subject can identify, control, or exclude the factors capable of changing the object under consideration.",
    "vi": "Tuyệt đối là tính chất thể hiện sự ổn định, xác định hoặc không thay đổi của một sự vật, trạng thái, giá trị hay kết quả trong một phạm vi được giới hạn bởi các điều kiện, mối quan hệ và yếu tố tác động đã được xác định đầy đủ. Tính tuyệt đối trong phạm vi này được thiết lập khi chủ thể có thể nhận diện, kiểm soát hoặc loại trừ những yếu tố có khả năng làm thay đổi đối tượng đang xem xét.",
    "fr": "Absolu est la propriété de stabilité, de détermination ou d'invariance d'une chose, d'un état, d'une valeur ou d'un résultat dans un domaine délimité par des conditions, des relations et des facteurs d'influence pleinement identifiés. Le caractère absolu dans ce domaine est établi lorsque le sujet peut identifier, contrôler ou exclure les facteurs capables de modifier l'objet considéré.",
}

SOURCES = {
    "sep_spacetime": ("Stanford Encyclopedia of Philosophy, “Absolute and Relational Space and Motion: Post-Newtonian Theories”", "https://plato.stanford.edu/entries/spacetime-theories/"),
    "einstein": ("Albert Einstein, “On the Electrodynamics of Moving Bodies” (1905)", "https://www.fourmilab.ch/etexts/einstein/specrel/www/"),
    "sep_godel": ("Stanford Encyclopedia of Philosophy, “Gödel's Incompleteness Theorems” — mathematical axioms and proof", "https://plato.stanford.edu/entries/goedel-incompleteness/"),
    "bipm": ("BIPM, SI base units — defining constants of the International System of Units", "https://www.bipm.org/en/measurement-units/si-base-units"),
    "nist": ("NIST CODATA, Fundamental Physical Constants", "https://physics.nist.gov/cuu/Constants/"),
    "sep_plato": ("Stanford Encyclopedia of Philosophy, “Plato”", "https://plato.stanford.edu/entries/plato/"),
    "sep_aristotle": ("Stanford Encyclopedia of Philosophy, “Aristotle's Categories”", "https://plato.stanford.edu/entries/aristotle-categories/"),
    "sep_kant": ("Stanford Encyclopedia of Philosophy, “Immanuel Kant” — theory of knowledge", "https://plato.stanford.edu/entries/kant/"),
    "sep_hegel": ("Stanford Encyclopedia of Philosophy, “Georg Wilhelm Friedrich Hegel” — philosophy of the Absolute", "https://plato.stanford.edu/entries/hegel/"),
    "sep_newton": ("Stanford Encyclopedia of Philosophy, “Newton's Philosophiae Naturalis Principia Mathematica”", "https://plato.stanford.edu/entries/newton-principia/"),
    "sep_leibniz": ("Stanford Encyclopedia of Philosophy, “Leibniz's Philosophy of Physics”", "https://plato.stanford.edu/entries/leibniz-physics/"),
    "sutta": ("SuttaCentral, SN 12.1 Paṭiccasamuppādasutta — Dependent Origination", "https://suttacentral.net/sn12.1/en/sujato"),
    "sep_madhyamaka": ("Stanford Encyclopedia of Philosophy, “Madhyamaka”", "https://plato.stanford.edu/entries/madhyamaka/"),
    "sep_daoism": ("Stanford Encyclopedia of Philosophy, “Daoism”", "https://plato.stanford.edu/entries/daoism/"),
    "sep_ultimates": ("Stanford Encyclopedia of Philosophy, “God and Other Ultimates” — Brahman, Dao, emptiness and God", "https://plato.stanford.edu/archives/spr2025/entries/god-ultimates/"),
}

EN = {
 "domains": "Knowledge domains: Philosophy · Mathematics · Physics · Computer Science · Measurement Science · Religion · Everyday Life",
 "status": "Epistemic status: original CarboEvera definition (proposed), informed by established philosophical, scientific, and religious knowledge — not an established scientific fact. “Absolute” here primarily means absolute within a defined scope; the unconditional absolute is a separate metaphysical and theological question.",
 "definition": "1. Original Definition",
 "central": "**Absolute** describes a property, state, value, principle, or conclusion that remains unchanged or valid independently of variations in relevant reference points, perspectives, relationships, or conditions within a clearly defined scope. Conditional absoluteness is established when the boundaries of that scope, the applicable rules, and the relevant conditions have been sufficiently identified, so that factors capable of changing the result are either controlled, excluded, or accounted for. In its strongest philosophical sense, the absolute refers to that which exists or remains valid independently of all conditions, relationships, limitations, or external influences. **In simpler terms:** something is absolute within a given scope when its validity or result does not change under the conditions that have been defined for it. Something is unconditionally absolute only if it is independent of every possible condition or limitation.",
 "sections": [
  ("2. Understanding the Absolute", [
    ("p", "The idea of the absolute is closely connected to stability, invariance, certainty, and the limits of change. In everyday language, people often use *absolute* to describe something final, unquestionable, complete, or universally true. These meanings are not always interchangeable."),
    ("p", "A statement may be certain under a particular set of assumptions without being universally true. A result may remain unchanged in a controlled experiment without remaining unchanged under every possible natural condition."),
    ("p", "To understand whether something is absolute, we must ask:"),
    ("ul", ["What exactly is being considered?", "Within what scope is the claim being made?", "Which rules and assumptions apply?", "Which conditions could change the result?", "Have those conditions been identified and accounted for?", "Does the conclusion remain valid when relevant reference points or circumstances change?"]),
    ("p", "The answers determine the strength and limits of an absolute claim."),
  ]),
  ("3. Two Levels of Absoluteness", [
    ("h3", "3.1. Conditional Absolute"),
    ("p", "**Conditional absolute** describes something that remains invariant or valid within a clearly defined scope, provided that the specified rules, assumptions, and relevant conditions are satisfied. Its validity is not unrestricted; it depends on the system or domain in which it is established."),
    ("ul", ["A mathematical theorem is valid within the axiomatic system and logical rules under which it is proven.", "A deterministic computer program produces the same output when its algorithm, input, initial state, and relevant execution conditions are identical.", "A physical law may describe a system accurately within a specified range of conditions and domain of applicability.", "A geometric relationship remains valid under the definitions and assumptions of the geometry in which it is established."]),
    ("p", "Conditional absoluteness does not mean that a person must control every aspect of reality. It means that the relevant conditions and assumptions have been sufficiently specified for the conclusion to remain invariant within its domain. In the canonical CarboEvera formulation, the subject must be able to identify the changing factors and control, exclude, or account for them."),
    ("h3", "3.2. Unconditional Absolute"),
    ("p", "**Unconditional absolute** describes something that exists, remains valid, or holds true independently of all possible conditions, relationships, reference points, perspectives, and limitations. Unlike conditional absoluteness, it does not depend on a restricted system or domain."),
    ("p", "This is the strongest philosophical meaning of the absolute. It is associated with ultimate reality, the foundation of existence, and whether anything can be completely independent of all relationships and conditions. Its existence and nature remain subjects of metaphysical and theological debate and should not be presented as established scientific facts."),
  ]),
  ("4. The Relationship Between Relative and Absolute", [
    ("p", "Relative and absolute are not necessarily mutually exclusive. Something may be absolute within one defined scope while remaining relative when considered in a broader system of relationships or under different conditions."),
    ("p", "A mathematical equation may produce an exact result under its specified rules; that result is absolute within the mathematical framework. Applying the equation to a physical situation, however, requires measurements, assumptions, and a model of the real system, which may involve uncertainty and limitations. The mathematical result and its real-world application therefore have different conditions of validity."),
    ("p", "**A conclusion can be absolute within a defined scope without being absolute in every possible context.** Likewise, recognizing that a conclusion is conditional does not make it arbitrary or unreliable."),
  ]),
  ("5. The Importance of Scope and Conditions", [
    ("p", "Narrowing the scope of an investigation can make stable and precise conclusions easier to establish, but a narrow scope alone does not guarantee absoluteness. The relevant assumptions and variables must also be identified."),
    ("ul", ["**Defined boundaries:** the object, system, or problem is clearly specified.", "**Explicit assumptions:** the rules and premises supporting the conclusion are stated.", "**Identified conditions:** relevant variables and relationships are accounted for.", "**Consistent rules:** the same definitions and logical or operational rules are applied throughout.", "**Limited claims:** the conclusion is not extended beyond the domain in which its validity has been established."]),
    ("p", "If an important variable is overlooked, a conclusion that appears absolute may change when that variable becomes relevant. The more completely a system is defined, the more precisely its behavior can be determined within that system; nevertheless, validity must remain tied to the supporting conditions."),
  ]),
  ("6. The Absolute in Science and Mathematics", [
    ("h3", "6.1. Mathematics"),
    ("p", "Mathematics provides some of the clearest examples of conditional absoluteness. A theorem can be proven to follow necessarily from specified axioms and logical rules; once the proof is valid, the conclusion does not depend on individual preference. Its validity is nevertheless established within that framework, and different axiomatic systems may define different structures and relationships. This does not make mathematical truth arbitrary; conclusions must be understood in relation to their definitions and premises. Gödel's results further show limits of provability inside sufficiently rich formal systems; see the [Stanford Encyclopedia of Philosophy, “Gödel's Incompleteness Theorems”](https://plato.stanford.edu/entries/goedel-incompleteness/)."),
    ("h3", "6.2. Physics"),
    ("p", "Physics distinguishes quantities that depend on an observer or reference frame from relationships that remain invariant. In Einstein's special relativity, measurements of time, distance, and simultaneity can differ between inertial observers, yet the laws of physics have the same form in all inertial frames and the speed of light in vacuum is invariant. Relative measurements and invariant physical relationships can therefore coexist in one theory. An invariant quantity is not automatically an unconditional metaphysical absolute; its meaning and validity belong to the physical theory and domain in which it is defined. See [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/) and the [Stanford Encyclopedia of Philosophy on absolute and relational space and motion](https://plato.stanford.edu/entries/spacetime-theories/)."),
    ("h3", "6.3. Scientific Constants"),
    ("p", "Physical constants have different forms of certainty. Some have exact numerical values by definition within the International System of Units, as explained by the [BIPM](https://www.bipm.org/en/measurement-units/si-base-units); others are determined experimentally and carry measurement uncertainty, as the [NIST CODATA tables](https://physics.nist.gov/cuu/Constants/) show. A precisely defined value, an experimentally measured value, and an invariant relationship are different concepts. *Absolute* should not imply that every aspect of a constant, its interpretation, or its role in every possible theory is beyond investigation."),
    ("h3", "6.4. Scientific Knowledge and Its Limits"),
    ("p", "Science establishes conclusions through observation, measurement, mathematical reasoning, experimentation, and reproducibility. A conclusion may be highly reliable within its tested domain while remaining open to refinement when new evidence or broader conditions become relevant. This does not make established knowledge merely relative or unreliable. Claims should be evaluated by their evidence, assumptions, precision, and domain. The limits of human knowledge should encourage investigation, not justify unsupported claims about what must exist beyond current understanding."),
  ]),
  ("7. The Absolute in Philosophy", [
    ("p", "The relationship between relative and absolute has long been central to philosophy: whether reality contains permanent foundations, whether knowledge is limited by perspective, and whether universal principles can exist within a changing world."),
    ("h3", "7.1. Plato: The Search for What Is Unchanging"),
    ("p", "Plato distinguished the changing world of sensory experience from the more stable Forms or Ideas, enduring principles through which particular things can be understood. This is a classic approach to whether something stable can exist beyond changing appearances; see the [Stanford Encyclopedia of Philosophy, “Plato”](https://plato.stanford.edu/entries/plato/)."),
    ("h3", "7.2. Aristotle: Principles and Conditions"),
    ("p", "Aristotle examined ways things exist and can be described, including substance, quantity, quality, relation, and other categories. His approach helps distinguish properties belonging to something from properties depending on relationships with other things, and therefore whether a characteristic is independent or conditional; see [“Aristotle's Categories”](https://plato.stanford.edu/entries/aristotle-categories/)."),
    ("h3", "7.3. Kant: The Limits of Human Understanding"),
    ("p", "Kant explored the conditions under which human beings experience and understand reality, distinguishing phenomena—things as they appear to us—from things as they may exist independently of our experience. Even if an absolute reality exists, can human beings know it independently of the conditions and limitations of cognition? See the [Stanford Encyclopedia of Philosophy, “Immanuel Kant”](https://plato.stanford.edu/entries/kant/)."),
    ("h3", "7.4. Hegel: The Absolute and the Whole"),
    ("p", "Hegel understood reality and knowledge through development, contradiction, and interconnected relationships. For Hegel, the Absolute cannot be understood as an isolated fragment; it must be approached through the development and interconnection of the whole. This differs from defining the absolute merely as something that does not change; see the [Stanford Encyclopedia of Philosophy, “Georg Wilhelm Friedrich Hegel”](https://plato.stanford.edu/entries/hegel/)."),
    ("h3", "7.5. Newton and Leibniz: Absolute and Relational Space"),
    ("p", "Newton defended absolute space and motion in his framework, while Leibniz argued for a relational account. Their disagreement shows that the meaning of *absolute* depends partly on what kind of reality a theory assumes and which relationships it treats as fundamental. See the entries on [Newton's Principia](https://plato.stanford.edu/entries/newton-principia/), [Leibniz's philosophy of physics](https://plato.stanford.edu/entries/leibniz-physics/), and [absolute and relational space and motion](https://plato.stanford.edu/entries/spacetime-theories/)."),
  ]),
  ("8. The Absolute in Religion and Spiritual Traditions", [
    ("p", "Religious traditions approach the absolute through ultimate reality, divine existence, permanence, and the foundation of the universe. Their conclusions belong to different theological and philosophical frameworks and must not be treated as interchangeable."),
    ("h3", "8.1. Buddhism: Conditionality and Emptiness"),
    ("p", "Dependent origination teaches that phenomena arise through causes and conditions; see [SN 12.1](https://suttacentral.net/sn12.1/en/sujato). Madhyamaka develops this through emptiness: phenomena do not possess an entirely independent, permanent self-nature. Emptiness does not mean that nothing exists; it challenges existence independent of all relationships and conditions and contrasts with an unconditional absolute. See the [Stanford Encyclopedia of Philosophy, “Madhyamaka”](https://plato.stanford.edu/entries/madhyamaka/)."),
    ("h3", "8.2. Taoism: The Tao and the Changing World"),
    ("p", "Taoist philosophy explores the Tao, the changing world, and complementary transformations expressed through Yin and Yang. This perspective cautions against treating one state or condition as permanently isolated from its opposite or from the processes that transform it; see the [Stanford Encyclopedia of Philosophy, “Daoism”](https://plato.stanford.edu/entries/daoism/)."),
    ("h3", "8.3. Hindu Philosophy: Brahman and Ultimate Reality"),
    ("p", "In Advaita Vedanta, Brahman is ultimate, nondual reality, and the distinction between ultimate reality and ordinary empirical experience is central. Dvaita and Vishishtadvaita interpret the relationship between ultimate reality, individual selves, and the world differently. The absolute therefore has multiple interpretations even within Hindu philosophy; the [Stanford Encyclopedia of Philosophy, “God and Other Ultimates”](https://plato.stanford.edu/archives/spr2025/entries/god-ultimates/) compares Brahman with other ultimates without collapsing their differences."),
    ("h3", "8.4. Christianity: God as the Absolute"),
    ("p", "In Christian theology, God is eternal, uncreated, and independent of creation, while the created world is finite and dependent on God. This theological distinction between divine absoluteness and conditional created existence is a matter of religious belief and theological reasoning, not an experimentally established scientific conclusion."),
  ]),
  ("9. The Absolute in Everyday Life", [
    ("p", "The absolute appears in ordinary decisions whenever people treat a judgment, rule, or condition as universally valid."),
    ("h3", "9.1. Rules and Exceptions"),
    ("p", "A workplace procedure may function perfectly under normal operating conditions but fail during a power outage or network disruption. It is valid within its specified operational scope, not under every imaginable circumstance."),
    ("h3", "9.2. Wealth and Poverty"),
    ("p", "“No one stays rich forever, and no one remains poor forever” expresses that economic circumstances can change across generations and warns against treating present wealth or poverty as permanent. It is a reflection on change, not a guaranteed prediction about every family."),
    ("h3", "9.3. Success and Failure"),
    ("p", "A person may achieve a goal but lose something more important, or fail at a short-term objective while gaining knowledge for a later achievement. Calling an outcome absolutely successful or unsuccessful without specifying goal, timeframe, and criteria can be misleading."),
    ("h3", "9.4. Personal Principles"),
    ("p", "Honesty and respect can remain enduring ethical commitments even as circumstances change. Applying them in difficult situations may require judgment, context, and consideration of consequences; a stable principle does not always require an identical action in every situation."),
  ]),
  ("10. The Relationship Between Absolute, Good, Bad, Good Luck, and Bad Luck", [
    ("p", "Absolute and relative provide a framework for the scope and conditions under which value judgments and outcomes are evaluated."),
    ("h3", "10.1. GOOD"),
    ("p", "Good is a positive value judgment based on specified criteria, needs, or objectives. It can be stable within a clearly defined ethical or evaluative framework, but its application may depend on circumstances and competing values."),
    ("h3", "10.2. BAD"),
    ("p", "Bad is a negative value judgment based on specified criteria, needs, or objectives. An action may be harmful under one criterion while producing a benefit under another, so criteria and scope must be stated."),
    ("h3", "10.3. GOOD LUCK"),
    ("p", "Good luck is an actual favorable outcome materially influenced by chance, contingency, or factors beyond the subject's control. Whether an event counts as good luck depends on its relationship to the subject and circumstances."),
    ("h3", "10.4. BAD LUCK"),
    ("p", "Bad luck is an actual unfavorable outcome materially influenced by chance, contingency, or factors beyond the subject's control. Its significance likewise depends on the subject and relevant conditions."),
    ("h3", "10.5. A Shared Event and Different Evaluations"),
    ("p", "In a sudden storm, a farmer may benefit from rain while an event organizer suffers financial loss. Calling the storm absolutely good or absolutely bad would require a specified subject, criterion, timeframe, and scope; without those conditions, the evaluation remains relative."),
  ]),
  ("11. Fundamental Principles", [
    ("ul", ["**1. Scope defines validity.** A claim of absoluteness must identify the domain in which it applies.", "**2. Conditions must be explicit.** A result cannot be considered invariant if relevant conditions remain unexamined.", "**3. Control is not the only criterion.** Some conclusions are invariant through logical necessity or mathematical proof, even when no physical object is being controlled.", "**4. Conditional absoluteness is not universal absoluteness.** A result within one system should not automatically be extended to every possible system.", "**5. Relative and absolute can coexist.** A property may be invariant within a defined scope while depending on broader relationships and conditions.", "**6. Knowledge has limits.** Not yet explaining something does not prove that it is absolute, relative, or governed by a particular unknown principle.", "**7. Absolute claims require intellectual discipline.** The stronger a claim of universality, the greater the need to examine assumptions, scope, and possible exceptions."]),
  ]),
  ("12. Final Perspective", [
    ("p", "The absolute is not simply something a person can control, nor merely something that never changes under any circumstances. It requires us to identify the conditions under which a property, principle, or conclusion remains invariant."),
    ("p", "Within a defined system, a result may be stable, precise, and independent of changes that do not affect its underlying rules. Beyond that system, validity must be examined again. In its strongest philosophical sense, the absolute asks whether anything can exist independently of every condition, relationship, or limitation."),
    ("p", "The relative helps us recognize what depends on relationships and circumstances. The absolute helps us identify what remains invariant within a defined scope—or what would be independent of all conditions if unconditional absoluteness exists."),
    ("p", "**To understand the absolute, we must first understand the boundaries within which something does not change. To claim that something is unconditionally absolute, we must go further and ask whether any boundary or condition exists at all.**"),
  ]),
  ("13. Examples, Counterexamples, and Open Questions", [
    ("ul", ["**Example:** a deterministic program with fixed algorithm, input, state, and environment gives the same output; changing the environment changes the scope, not the logic of the claim.", "**Counterexample:** a laboratory result called “absolute” fails outdoors because weather was an unidentified changing factor.", "**Open question:** can any moral principle be absolute within a defined ethical scope, and what exceptions would that scope have to state?", "**Open question:** is an unconditional absolute knowable, or only thinkable as a limit concept?"]),
  ]),
 ],
 "related": "14. Related Concepts",
 "relative": "Relative", "good": "Good", "bad": "Bad", "good_luck": "Good Luck", "bad_luck": "Bad Luck",
 "wiki_hub": "Wiki Knowledge System", "learn_physics": "Learn Physics",
 "related_core": "RELATIVE — dependence on reference points, relationships, perspectives, or conditions. OBJECTIVITY (planned) — grounded in facts and reality rather than merely preference or perspective. SUBJECTIVITY (planned) — influence of experience, perspective, feelings, and position. GOOD — positive value judgment based on specified criteria. BAD — negative value judgment based on specified criteria. GOOD LUCK — favorable actual outcome materially influenced by chance or factors beyond control. BAD LUCK — unfavorable actual outcome materially influenced by chance or factors beyond control. TRUTH (planned) — whether a statement accurately represents reality.",
 "related_disc": "Further Reading topics: Absolute and Relational Space · Special Relativity · General Relativity · Mathematical Axioms and Proof · Dependent Origination · Madhyamaka Philosophy · Advaita Vedanta · Kant's Theory of Knowledge · Hegel's Philosophy of the Absolute.",
 "references": "15. References and Further Reading",
 "discussion": "Join the discussion", "invite": "Send a counterexample or source correction",
 "history": "16. Definition History",
 "versions": "Version 1.0 (2026-12-15): first publication with the canonical Vietnamese definition. Version 1.1 (2026-12-15): article rewritten from Thọ's full twelve-section ABSOLUTE text — two levels of absoluteness, scope conditions, science and mathematics, philosophy, religions, everyday life, relation to Good/Bad/Good Luck/Bad Luck, seven principles and final perspective. The canonical Vietnamese definition remains verbatim; English and French preserve identify/control/exclude and add Thọ's expanded formulation.",
 "principle": "**CarboEvera editorial principle.** Never claim “absolute” without its scope. Ask: absolute within what boundary, under which identified conditions, with which factors controlled, excluded, or accounted for? **State the scope. Identify the factors. Respect the boundary. Revise when reality answers.**",
}

VI = {
 "domains": "Lĩnh vực tri thức: Triết học · Toán học · Vật lý · Khoa học máy tính · Khoa học đo lường · Tôn giáo học · Đời sống",
 "status": "Trạng thái nhận thức: định nghĩa gốc của CarboEvera (đề xuất), được xây dựng trên tri thức triết học, khoa học và tôn giáo đã xác lập — không phải một sự thật khoa học đã được chứng minh. Trong bài này, “tuyệt đối” chủ yếu có nghĩa là tuyệt đối trong một phạm vi xác định; tuyệt đối vô điều kiện là một câu hỏi siêu hình và thần học riêng.",
 "definition": "1. Định nghĩa gốc",
 "central": "**Tuyệt đối** mô tả một tính chất, trạng thái, giá trị, nguyên tắc hay kết luận vẫn không thay đổi hoặc vẫn có giá trị, độc lập với sự biến đổi của các điểm tham chiếu, góc nhìn, mối quan hệ hay điều kiện liên quan trong một phạm vi được xác định rõ ràng. Tính tuyệt đối có điều kiện được thiết lập khi ranh giới của phạm vi, các quy tắc áp dụng và những điều kiện liên quan đã được xác định đầy đủ, để các yếu tố có khả năng làm thay đổi kết quả được kiểm soát, loại trừ hoặc tính đến. Theo nghĩa triết học mạnh nhất, tuyệt đối chỉ điều tồn tại hoặc vẫn có giá trị độc lập với mọi điều kiện, mối quan hệ, giới hạn hay tác động bên ngoài. **Nói đơn giản:** một điều là tuyệt đối trong một phạm vi cho trước khi giá trị hay kết quả của nó không thay đổi dưới những điều kiện đã xác định cho nó. Một điều chỉ tuyệt đối vô điều kiện nếu độc lập với mọi điều kiện hay giới hạn có thể có. Cần lưu ý: đây là tuyệt đối trong một phạm vi xác định, không đồng nghĩa với tuyệt đối vô điều kiện trong triết học. Ví dụ: phép tính toán học cho kết quả tuyệt đối trong hệ tiên đề và quy tắc của nó; chương trình máy tính cho kết quả xác định khi đầu vào, trạng thái, môi trường và thuật toán được cố định; thí nghiệm cho kết quả lặp lại trong điều kiện kiểm soát nhưng không vì thế đúng trong mọi điều kiện tự nhiên.",
 "sections": [
  ("2. Hiểu về Tuyệt đối", [
    ("p", "Ý niệm tuyệt đối gắn chặt với ổn định, bất biến, chắc chắn và giới hạn của sự thay đổi. Trong đời thường, người ta thường dùng *tuyệt đối* để chỉ điều cuối cùng, không thể chất vấn, trọn vẹn hoặc đúng phổ quát. Các nghĩa này không phải lúc nào cũng thay thế được cho nhau."),
    ("p", "Một mệnh đề có thể chắc chắn dưới một tập giả định nhất định mà không đúng phổ quát. Một kết quả có thể không đổi trong thí nghiệm kiểm soát mà không giữ nguyên trong mọi điều kiện tự nhiên có thể có."),
    ("p", "Để hiểu một điều có tuyệt đối hay không, cần hỏi:"),
    ("ul", ["Chính xác điều gì đang được xét?", "Tuyên bố được đưa ra trong phạm vi nào?", "Quy tắc và giả định nào được áp dụng?", "Điều kiện nào có thể làm thay đổi kết quả?", "Những điều kiện ấy đã được nhận diện và tính đến chưa?", "Kết luận còn đúng khi điểm tham chiếu hay hoàn cảnh liên quan thay đổi không?"]),
    ("p", "Câu trả lời quyết định sức mạnh và giới hạn của một tuyên bố tuyệt đối."),
  ]),
  ("3. Hai cấp độ của tính tuyệt đối", [
    ("h3", "3.1. Tuyệt đối có điều kiện"),
    ("p", "**Tuyệt đối có điều kiện** mô tả điều vẫn bất biến hoặc vẫn có giá trị trong một phạm vi xác định rõ ràng, với điều kiện các quy tắc, giả định và điều kiện liên quan đã nêu được thỏa mãn. Giá trị của nó không phải vô hạn; nó phụ thuộc vào hệ thống hay miền trong đó nó được thiết lập."),
    ("ul", ["Một định lý toán học có giá trị trong hệ tiên đề và quy tắc logic dùng để chứng minh nó.", "Một chương trình máy tính tất định cho cùng đầu ra khi thuật toán, đầu vào, trạng thái ban đầu và điều kiện thực thi liên quan giống hệt nhau.", "Một định luật vật lý có thể mô tả chính xác một hệ trong khoảng điều kiện và miền áp dụng đã nêu.", "Một quan hệ hình học vẫn đúng dưới các định nghĩa và giả định của hình học trong đó nó được thiết lập."]),
    ("p", "Tuyệt đối có điều kiện không có nghĩa con người phải kiểm soát mọi khía cạnh của thực tại. Điều đó có nghĩa là các điều kiện và giả định liên quan đã được xác định đủ để kết luận bất biến trong miền của nó. Theo định nghĩa gốc của CarboEvera, chủ thể phải nhận diện được các yếu tố gây thay đổi và kiểm soát, loại trừ hoặc tính đến chúng."),
    ("h3", "3.2. Tuyệt đối vô điều kiện"),
    ("p", "**Tuyệt đối vô điều kiện** mô tả điều tồn tại, vẫn có giá trị hoặc vẫn đúng độc lập với mọi điều kiện, mối quan hệ, điểm tham chiếu, góc nhìn và giới hạn có thể có. Khác với tuyệt đối có điều kiện, nó không phụ thuộc vào một hệ thống hay miền bị giới hạn."),
    ("p", "Đây là nghĩa triết học mạnh nhất của tuyệt đối, gắn với thực tại tối hậu, nền tảng của tồn tại và câu hỏi liệu có điều gì hoàn toàn độc lập với mọi quan hệ và điều kiện hay không. Sự tồn tại và bản chất của nó vẫn là chủ đề tranh luận siêu hình và thần học, không nên trình bày như sự thật khoa học đã xác lập."),
  ]),
  ("4. Quan hệ giữa Tương đối và Tuyệt đối", [
    ("p", "Tương đối và tuyệt đối không nhất thiết loại trừ nhau. Một điều có thể tuyệt đối trong một phạm vi xác định nhưng vẫn tương đối khi xét trong hệ quan hệ rộng hơn hoặc dưới điều kiện khác."),
    ("p", "Một phương trình toán học có thể cho kết quả chính xác theo quy tắc đã nêu; kết quả ấy tuyệt đối trong khung toán học. Nhưng áp dụng phương trình vào tình huống vật lý cần phép đo, giả định và mô hình của hệ thực, có thể chứa bất định và giới hạn. Kết quả toán học và ứng dụng thực tế vì vậy có điều kiện giá trị khác nhau."),
    ("p", "**Một kết luận có thể tuyệt đối trong một phạm vi xác định mà không tuyệt đối trong mọi bối cảnh có thể có.** Tương tự, thừa nhận một kết luận có điều kiện không làm nó tùy tiện hay không đáng tin."),
  ]),
  ("5. Tầm quan trọng của phạm vi và điều kiện", [
    ("p", "Thu hẹp phạm vi khảo sát có thể giúp thiết lập kết luận ổn định và chính xác dễ hơn, nhưng phạm vi hẹp tự nó không bảo đảm tính tuyệt đối. Các giả định và biến liên quan cũng phải được nhận diện."),
    ("ul", ["**Ranh giới xác định:** đối tượng, hệ thống hay vấn đề được nêu rõ.", "**Giả định tường minh:** quy tắc và tiền đề nâng đỡ kết luận được phát biểu.", "**Điều kiện được nhận diện:** biến và quan hệ liên quan được tính đến.", "**Quy tắc nhất quán:** cùng định nghĩa và quy tắc logic hay vận hành được áp dụng xuyên suốt.", "**Tuyên bố có giới hạn:** kết luận không bị mở rộng ra ngoài miền giá trị đã thiết lập."]),
    ("p", "Nếu một biến quan trọng bị bỏ sót, kết luận tưởng tuyệt đối có thể thay đổi khi biến ấy trở nên liên quan. Một hệ thống càng được xác định đầy đủ thì hành vi của nó càng có thể được xác định chính xác; tuy vậy, giá trị của kết luận vẫn phải gắn với những điều kiện làm nền cho nó."),
  ]),
  ("6. Tuyệt đối trong khoa học và toán học", [
    ("h3", "6.1. Toán học"),
    ("p", "Toán học cho những ví dụ rõ nhất về tuyệt đối có điều kiện. Một định lý có thể được chứng minh là hệ quả tất yếu của tiên đề và quy tắc logic đã nêu; khi chứng minh hợp lệ, kết luận không phụ thuộc sở thích cá nhân. Tuy vậy, giá trị của nó được thiết lập trong khung ấy, và các hệ tiên đề khác có thể xác định cấu trúc, quan hệ khác. Điều này không làm chân lý toán học tùy tiện; kết luận phải được hiểu theo định nghĩa và tiền đề của nó. Kết quả của Gödel còn cho thấy giới hạn chứng minh trong các hệ hình thức đủ giàu; xem [Stanford Encyclopedia of Philosophy, “Gödel's Incompleteness Theorems”](https://plato.stanford.edu/entries/goedel-incompleteness/)."),
    ("h3", "6.2. Vật lý"),
    ("p", "Vật lý phân biệt đại lượng phụ thuộc người quan sát hay hệ quy chiếu với quan hệ bất biến. Trong thuyết tương đối hẹp của Einstein, phép đo thời gian, khoảng cách và tính đồng thời có thể khác giữa các quan sát viên quán tính, nhưng định luật vật lý có cùng dạng trong mọi hệ quán tính và tốc độ ánh sáng trong chân không bất biến. Phép đo tương đối và quan hệ vật lý bất biến vì vậy cùng tồn tại trong một lý thuyết. Một đại lượng bất biến không tự động là tuyệt đối siêu hình vô điều kiện; nghĩa và giá trị của nó thuộc về lý thuyết và miền vật lý xác định nó. Xem [bài báo năm 1905 của Einstein](https://www.fourmilab.ch/etexts/einstein/specrel/www/) và [Stanford Encyclopedia of Philosophy về không gian, chuyển động tuyệt đối và quan hệ](https://plato.stanford.edu/entries/spacetime-theories/)."),
    ("h3", "6.3. Hằng số khoa học"),
    ("p", "Hằng số vật lý có nhiều dạng chắc chắn khác nhau. Một số có giá trị số chính xác theo định nghĩa trong Hệ đơn vị quốc tế, như [BIPM](https://www.bipm.org/en/measurement-units/si-base-units) giải thích; số khác được xác định bằng thực nghiệm và có độ bất định đo lường, như bảng [NIST CODATA](https://physics.nist.gov/cuu/Constants/) cho thấy. Giá trị xác định chính xác, giá trị đo thực nghiệm và quan hệ bất biến là các khái niệm khác nhau. *Tuyệt đối* không nên hàm ý mọi khía cạnh của một hằng số, cách diễn giải hay vai trò của nó trong mọi lý thuyết có thể có đều nằm ngoài khảo sát."),
    ("h3", "6.4. Tri thức khoa học và giới hạn của nó"),
    ("p", "Khoa học thiết lập kết luận bằng quan sát, đo lường, suy luận toán học, thực nghiệm và khả năng lặp lại. Một kết luận có thể rất đáng tin trong miền đã kiểm chứng nhưng vẫn có thể được tinh chỉnh khi bằng chứng mới hay điều kiện rộng hơn trở nên liên quan. Điều này không làm tri thức đã xác lập chỉ là tương đối hay không đáng tin. Tuyên bố cần được đánh giá theo bằng chứng, giả định, độ chính xác và miền của nó. Giới hạn tri thức con người nên thúc đẩy khảo sát, không biện minh cho tuyên bố vô căn cứ về điều phải tồn tại ngoài hiểu biết hiện nay."),
  ]),
  ("7. Tuyệt đối trong triết học", [
    ("p", "Quan hệ tương đối–tuyệt đối từ lâu là câu hỏi trung tâm của triết học: thực tại có nền tảng vĩnh cửu không, tri thức có bị giới hạn bởi góc nhìn không, và nguyên tắc phổ quát có thể tồn tại trong thế giới biến đổi không."),
    ("h3", "7.1. Plato: Tìm kiếm điều không thay đổi"),
    ("p", "Plato phân biệt thế giới cảm giác biến đổi với các Ý niệm (Forms) ổn định hơn, tức những nguyên tắc bền vững giúp ta hiểu các sự vật cụ thể. Đây là một cách tiếp cận cổ điển với câu hỏi liệu có điều gì ổn định đằng sau vẻ ngoài luôn biến đổi hay không; xem [Stanford Encyclopedia of Philosophy, “Plato”](https://plato.stanford.edu/entries/plato/)."),
    ("h3", "7.2. Aristotle: Nguyên tắc và điều kiện"),
    ("p", "Aristotle xét các cách sự vật tồn tại và được mô tả, gồm bản thể, lượng, chất, quan hệ và các phạm trù khác. Cách tiếp cận này giúp phân biệt tính chất thuộc về một vật với tính chất phụ thuộc quan hệ của nó với vật khác, từ đó xét một đặc tính độc lập hay có điều kiện; xem [“Aristotle's Categories”](https://plato.stanford.edu/entries/aristotle-categories/)."),
    ("h3", "7.3. Kant: Giới hạn của hiểu biết con người"),
    ("p", "Kant khảo sát điều kiện con người trải nghiệm và hiểu thực tại, phân biệt hiện tượng—sự vật như xuất hiện với ta—với sự vật như có thể tồn tại độc lập với trải nghiệm. Ngay cả nếu thực tại tuyệt đối tồn tại, con người có thể biết nó độc lập với điều kiện và giới hạn của nhận thức không? Xem [Stanford Encyclopedia of Philosophy, “Immanuel Kant”](https://plato.stanford.edu/entries/kant/)."),
    ("h3", "7.4. Hegel: Tuyệt đối và Toàn thể"),
    ("p", "Hegel hiểu thực tại và tri thức qua phát triển, mâu thuẫn và quan hệ liên kết. Với Hegel, không thể hiểu Tuyệt đối như một mảnh rời; phải tiếp cận nó qua sự phát triển và liên kết của toàn thể. Điều này khác với định nghĩa tuyệt đối chỉ là điều không thay đổi; xem [Stanford Encyclopedia of Philosophy, “Georg Wilhelm Friedrich Hegel”](https://plato.stanford.edu/entries/hegel/)."),
    ("h3", "7.5. Newton và Leibniz: Không gian tuyệt đối và quan hệ"),
    ("p", "Newton bảo vệ không gian và chuyển động tuyệt đối trong khung của ông, còn Leibniz lập luận cho cách hiểu quan hệ. Bất đồng của họ cho thấy nghĩa của *tuyệt đối* một phần phụ thuộc vào việc lý thuyết giả định loại thực tại nào và coi quan hệ nào là nền tảng. Xem các mục về [Principia của Newton](https://plato.stanford.edu/entries/newton-principia/), [triết học vật lý của Leibniz](https://plato.stanford.edu/entries/leibniz-physics/) và [không gian, chuyển động tuyệt đối và quan hệ](https://plato.stanford.edu/entries/spacetime-theories/)."),
  ]),
  ("8. Tuyệt đối trong tôn giáo và truyền thống tâm linh", [
    ("p", "Các truyền thống tôn giáo tiếp cận tuyệt đối qua thực tại tối hậu, tồn tại thần thánh, tính vĩnh cửu và nền tảng vũ trụ. Kết luận của chúng thuộc các khung thần học và triết học khác nhau, không nên coi chúng là có thể thay thế cho nhau."),
    ("h3", "8.1. Phật giáo: Duyên khởi và Tính không"),
    ("p", "Duyên khởi dạy các pháp sinh khởi qua nhân và duyên; xem [SN 12.1](https://suttacentral.net/sn12.1/en/sujato). Trung quán phát triển điều này qua tính không: các pháp không có tự tính hoàn toàn độc lập, vĩnh cửu. Tính không không có nghĩa là không có gì tồn tại; nó chất vấn ý niệm về một sự tồn tại độc lập với mọi quan hệ và điều kiện, và vì thế tương phản với tuyệt đối vô điều kiện. Xem [Stanford Encyclopedia of Philosophy, “Madhyamaka”](https://plato.stanford.edu/entries/madhyamaka/)."),
    ("h3", "8.2. Đạo giáo: Đạo và thế giới biến đổi"),
    ("p", "Triết học Đạo giáo khảo sát Đạo, thế giới biến đổi và sự chuyển hóa bổ sung cho nhau biểu hiện qua Âm–Dương. Góc nhìn này cảnh báo không coi một trạng thái hay điều kiện là vĩnh viễn tách khỏi đối cực của nó hay quá trình biến đổi nó; xem [Stanford Encyclopedia of Philosophy, “Daoism”](https://plato.stanford.edu/entries/daoism/)."),
    ("h3", "8.3. Triết học Hindu: Brahman và thực tại tối hậu"),
    ("p", "Trong Advaita Vedanta, Brahman là thực tại tối hậu, bất nhị, và phân biệt giữa thực tại tối hậu với trải nghiệm thường nghiệm là trung tâm. Dvaita và Vishishtadvaita lại diễn giải theo những cách khác về quan hệ giữa thực tại tối hậu, tự ngã cá nhân và thế giới. Tuyệt đối vì vậy có nhiều diễn giải ngay trong triết học Hindu; [Stanford Encyclopedia of Philosophy, “God and Other Ultimates”](https://plato.stanford.edu/archives/spr2025/entries/god-ultimates/) so sánh Brahman với các tối hậu khác mà không xóa nhòa khác biệt."),
    ("h3", "8.4. Kitô giáo: Thiên Chúa là Tuyệt đối"),
    ("p", "Trong thần học Kitô giáo, Thiên Chúa vĩnh cửu, không được tạo thành và độc lập với tạo thành, còn thế giới được tạo thành hữu hạn và phụ thuộc Thiên Chúa. Phân biệt thần học giữa tính tuyệt đối thần thánh và tồn tại có điều kiện của tạo vật là vấn đề đức tin và suy luận thần học, không phải kết luận khoa học được xác lập bằng thực nghiệm."),
  ]),
  ("9. Tuyệt đối trong đời sống thường ngày", [
    ("p", "Ý niệm tuyệt đối xuất hiện trong quyết định thường ngày mỗi khi người ta coi một phán đoán, quy tắc hay điều kiện là đúng phổ quát."),
    ("h3", "9.1. Quy tắc và ngoại lệ"),
    ("p", "Một quy trình nơi làm việc có thể vận hành hoàn hảo trong điều kiện bình thường nhưng thất bại khi mất điện hay gián đoạn mạng. Nó có giá trị trong phạm vi vận hành đã nêu, không phải trong mọi hoàn cảnh tưởng tượng được."),
    ("h3", "9.2. Giàu và nghèo"),
    ("p", "“Không ai giàu mãi, không ai nghèo mãi” diễn tả hoàn cảnh kinh tế có thể thay đổi qua các thế hệ và cảnh báo không coi giàu hay nghèo hiện tại là vĩnh viễn. Đó là suy ngẫm về thay đổi, không phải dự đoán bảo đảm cho mọi gia đình."),
    ("h3", "9.3. Thành công và thất bại"),
    ("p", "Một người có thể đạt mục tiêu nhưng mất điều quan trọng hơn, hoặc thất bại ở mục tiêu ngắn hạn nhưng thu được tri thức cho thành tựu sau. Gọi một kết quả là tuyệt đối thành công hay thất bại mà không nêu mục tiêu, khung thời gian và tiêu chí có thể gây hiểu lầm."),
    ("h3", "9.4. Nguyên tắc cá nhân"),
    ("p", "Trung thực và tôn trọng có thể là cam kết đạo đức bền vững ngay cả khi hoàn cảnh thay đổi. Khi áp dụng chúng trong tình huống khó, ta có thể phải cân nhắc, xét bối cảnh và hậu quả; một nguyên tắc ổn định không phải lúc nào cũng đòi hỏi hành động giống hệt nhau trong mọi tình huống."),
  ]),
  ("10. Quan hệ giữa Tuyệt đối, Tốt, Xấu, May mắn và Xui xẻo", [
    ("p", "Tuyệt đối và tương đối tạo khung cho phạm vi và điều kiện trong đó phán đoán giá trị và kết quả được đánh giá."),
    ("h3", "10.1. TỐT"),
    ("p", "Tốt là phán đoán giá trị tích cực dựa trên tiêu chí, nhu cầu hay mục tiêu đã nêu. Nó có thể ổn định trong khung đạo đức hay đánh giá xác định rõ, nhưng việc áp dụng có thể phụ thuộc vào hoàn cảnh và những giá trị cạnh tranh với nó."),
    ("h3", "10.2. XẤU"),
    ("p", "Xấu là phán đoán giá trị tiêu cực dựa trên tiêu chí, nhu cầu hay mục tiêu đã nêu. Một hành động có thể gây hại theo tiêu chí này nhưng mang lại lợi ích theo tiêu chí khác, nên phải nêu tiêu chí và phạm vi."),
    ("h3", "10.3. MAY MẮN"),
    ("p", "May mắn là kết quả thuận lợi đã thực sự xảy ra, chịu tác động đáng kể của ngẫu nhiên, tính bất định hoặc yếu tố ngoài kiểm soát của chủ thể. Một sự kiện có phải may mắn hay không phụ thuộc quan hệ của nó với chủ thể và hoàn cảnh."),
    ("h3", "10.4. XUI XẺO"),
    ("p", "Xui xẻo là kết quả bất lợi đã thực sự xảy ra, chịu tác động đáng kể của ngẫu nhiên, tính bất định hoặc yếu tố ngoài kiểm soát của chủ thể. Ý nghĩa của nó cũng phụ thuộc chủ thể và điều kiện liên quan."),
    ("h3", "10.5. Một sự kiện chung và các đánh giá khác nhau"),
    ("p", "Trong cơn bão bất ngờ, nông dân có thể hưởng lợi từ mưa còn người tổ chức sự kiện chịu thiệt hại tài chính. Muốn gọi cơn bão là tuyệt đối tốt hay tuyệt đối xấu, phải nêu rõ chủ thể, tiêu chí, khung thời gian và phạm vi đánh giá; thiếu những điều kiện ấy, đánh giá vẫn tương đối."),
  ]),
  ("11. Nguyên tắc nền tảng", [
    ("ul", ["**1. Phạm vi xác định giá trị.** Tuyên bố tuyệt đối phải nhận diện miền nó áp dụng.", "**2. Điều kiện phải tường minh.** Kết quả không thể coi là bất biến nếu điều kiện liên quan chưa được xét.", "**3. Kiểm soát không phải tiêu chí duy nhất.** Một số kết luận bất biến nhờ tất yếu logic hay chứng minh toán học, ngay cả khi không có vật thể vật lý nào được kiểm soát.", "**4. Tuyệt đối có điều kiện không phải tuyệt đối phổ quát.** Kết quả trong một hệ không nên tự động mở rộng sang mọi hệ có thể có.", "**5. Tương đối và tuyệt đối có thể cùng tồn tại.** Một tính chất có thể bất biến trong phạm vi xác định nhưng phụ thuộc quan hệ và điều kiện rộng hơn.", "**6. Tri thức có giới hạn.** Chưa giải thích được một điều không chứng minh nó tuyệt đối, tương đối hay bị chi phối bởi nguyên tắc chưa biết nào đó.", "**7. Tuyên bố tuyệt đối đòi hỏi sự nghiêm cẩn về trí tuệ.** Tuyên bố phổ quát càng mạnh, càng cần xét giả định, phạm vi và ngoại lệ có thể có."]),
  ]),
  ("12. Góc nhìn cuối cùng", [
    ("p", "Tuyệt đối không đơn giản là điều con người kiểm soát được, cũng không chỉ là điều không bao giờ thay đổi trong mọi hoàn cảnh. Nó đòi hỏi nhận diện điều kiện trong đó một tính chất, nguyên tắc hay kết luận vẫn bất biến."),
    ("p", "Trong hệ xác định, kết quả có thể ổn định, chính xác và độc lập với thay đổi không ảnh hưởng quy tắc nền của nó. Ngoài hệ ấy, giá trị phải được xét lại. Theo nghĩa triết học mạnh nhất, tuyệt đối hỏi liệu có điều gì tồn tại độc lập với mọi điều kiện, quan hệ hay giới hạn không."),
    ("p", "Tương đối giúp nhận ra điều phụ thuộc quan hệ và hoàn cảnh. Tuyệt đối giúp nhận diện điều bất biến trong phạm vi xác định—hoặc điều độc lập với mọi điều kiện nếu tuyệt đối vô điều kiện tồn tại."),
    ("p", "**Để hiểu tuyệt đối, trước hết phải hiểu ranh giới trong đó một điều không thay đổi. Để tuyên bố một điều tuyệt đối vô điều kiện, phải đi xa hơn và hỏi liệu có ranh giới hay điều kiện nào tồn tại hay không.**"),
  ]),
  ("13. Ví dụ, phản ví dụ và câu hỏi mở", [
    ("ul", ["**Ví dụ:** chương trình tất định với thuật toán, đầu vào, trạng thái và môi trường cố định cho cùng đầu ra; thay đổi môi trường là thay đổi phạm vi, không phải logic của tuyên bố.", "**Phản ví dụ:** kết quả phòng thí nghiệm bị gọi là “tuyệt đối” thất bại ngoài trời vì thời tiết là yếu tố gây thay đổi chưa được nhận diện.", "**Câu hỏi mở:** nguyên tắc đạo đức nào có thể tuyệt đối trong phạm vi đạo đức xác định, và phạm vi ấy phải nêu ngoại lệ nào?", "**Câu hỏi mở:** ta có thể biết được tuyệt đối vô điều kiện, hay chỉ có thể nghĩ về nó như một khái niệm giới hạn?"]),
  ]),
 ],
 "related": "14. Khái niệm liên quan",
 "relative": "Tương đối", "good": "Tốt", "bad": "Xấu", "good_luck": "May mắn", "bad_luck": "Xui xẻo",
 "wiki_hub": "Hệ tri thức Wiki", "learn_physics": "Học Vật lý",
 "related_core": "TƯƠNG ĐỐI — phụ thuộc điểm tham chiếu, quan hệ, góc nhìn hay điều kiện. KHÁCH QUAN (dự kiến) — dựa trên sự kiện và thực tại thay vì chỉ sở thích hay góc nhìn. CHỦ QUAN (dự kiến) — ảnh hưởng của trải nghiệm, góc nhìn, cảm xúc và vị trí. TỐT — phán đoán giá trị tích cực theo tiêu chí đã nêu. XẤU — phán đoán giá trị tiêu cực theo tiêu chí đã nêu. MAY MẮN — kết quả thuận lợi đã xảy ra, chịu tác động đáng kể của ngẫu nhiên hay yếu tố ngoài kiểm soát. XUI XẺO — kết quả bất lợi đã xảy ra, chịu tác động đáng kể của ngẫu nhiên hay yếu tố ngoài kiểm soát. CHÂN LÝ (dự kiến) — mệnh đề có phản ánh chính xác thực tại hay không.",
 "related_disc": "Chủ đề đọc thêm: Không gian tuyệt đối và quan hệ · Thuyết tương đối hẹp · Thuyết tương đối rộng · Tiên đề và chứng minh toán học · Duyên khởi · Triết học Trung quán · Advaita Vedanta · Lý thuyết tri thức của Kant · Triết học Tuyệt đối của Hegel.",
 "references": "15. Tài liệu tham khảo và đọc thêm",
 "discussion": "Tham gia thảo luận", "invite": "Gửi phản ví dụ hoặc sửa nguồn",
 "history": "16. Lịch sử định nghĩa",
 "versions": "Version 1.0 (2026-12-15): xuất bản lần đầu với định nghĩa canonical tiếng Việt. Version 1.1 (2026-12-15): viết lại bài theo toàn văn 12 mục ABSOLUTE của Thọ — hai cấp độ tuyệt đối, điều kiện phạm vi, khoa học và toán học, triết học, tôn giáo, đời sống, quan hệ với Tốt/Xấu/May mắn/Xui xẻo, bảy nguyên tắc và góc nhìn cuối. Định nghĩa canonical tiếng Việt giữ nguyên văn; EN/FR giữ yếu tố nhận diện/kiểm soát/loại trừ và bổ sung bản diễn đạt mở rộng của Thọ.",
 "principle": "**Nguyên tắc biên tập CarboEvera.** Không bao giờ tuyên bố “tuyệt đối” mà thiếu phạm vi của nó. Hãy hỏi: tuyệt đối trong ranh giới nào, dưới điều kiện đã nhận diện nào, với yếu tố nào được kiểm soát, loại trừ hoặc tính đến? **Nêu phạm vi. Nhận diện yếu tố. Tôn trọng ranh giới. Sửa khi thực tại trả lời.**",
}

FR = {
 "domains": "Domaines de connaissance : Philosophie · Mathématiques · Physique · Informatique · Sciences de la mesure · Religion · Vie quotidienne",
 "status": "Statut épistémique : définition originale CarboEvera (proposée), éclairée par des connaissances philosophiques, scientifiques et religieuses établies — ce n'est pas un fait scientifique établi. « Absolu » signifie ici d'abord absolu dans un domaine défini ; l'absolu inconditionnel est une question métaphysique et théologique distincte.",
 "definition": "1. Définition originale",
 "central": "**Absolu** décrit une propriété, un état, une valeur, un principe ou une conclusion qui demeure inchangé ou valable indépendamment des variations des points de référence, perspectives, relations ou conditions pertinentes dans un domaine clairement défini. Le caractère absolu conditionnel est établi lorsque les limites de ce domaine, les règles applicables et les conditions pertinentes ont été suffisamment identifiées pour que les facteurs capables de modifier le résultat soient contrôlés, exclus ou pris en compte. Au sens philosophique le plus fort, l'absolu désigne ce qui existe ou demeure valable indépendamment de toutes les conditions, relations, limites ou influences extérieures. **En termes simples :** une chose est absolue dans un domaine donné lorsque sa validité ou son résultat ne change pas sous les conditions définies pour elle. Elle n'est inconditionnellement absolue que si elle est indépendante de toute condition ou limite possible.",
 "sections": [
  ("2. Comprendre l'absolu", [
    ("p", "L'idée d'absolu est étroitement liée à la stabilité, à l'invariance, à la certitude et aux limites du changement. Dans le langage quotidien, *absolu* décrit souvent ce qui est final, indiscutable, complet ou universellement vrai. Ces sens ne sont pas toujours interchangeables."),
    ("p", "Un énoncé peut être certain sous un ensemble d'hypothèses sans être universellement vrai. Un résultat peut demeurer inchangé dans une expérience contrôlée sans le rester sous toutes les conditions naturelles possibles."),
    ("p", "Pour comprendre si une chose est absolue, il faut demander :"),
    ("ul", ["Qu'est-ce qui est exactement considéré ?", "Dans quel domaine l'affirmation est-elle faite ?", "Quelles règles et hypothèses s'appliquent ?", "Quelles conditions pourraient modifier le résultat ?", "Ces conditions ont-elles été identifiées et prises en compte ?", "La conclusion reste-t-elle valable lorsque les points de référence ou circonstances pertinents changent ?"]),
    ("p", "Les réponses déterminent la force et les limites d'une affirmation d'absolu."),
  ]),
  ("3. Deux niveaux de caractère absolu", [
    ("h3", "3.1. Absolu conditionnel"),
    ("p", "L'**absolu conditionnel** décrit ce qui demeure invariant ou valable dans un domaine clairement défini, pourvu que les règles, hypothèses et conditions pertinentes spécifiées soient satisfaites. Sa validité n'est pas illimitée ; elle dépend du système ou du domaine où elle est établie."),
    ("ul", ["Un théorème mathématique est valable dans le système axiomatique et les règles logiques de sa démonstration.", "Un programme informatique déterministe produit la même sortie lorsque son algorithme, son entrée, son état initial et ses conditions d'exécution pertinentes sont identiques.", "Une loi physique peut décrire exactement un système dans une plage de conditions et un domaine d'applicabilité spécifiés.", "Une relation géométrique demeure valable sous les définitions et hypothèses de la géométrie où elle est établie."]),
    ("p", "L'absolu conditionnel ne signifie pas qu'une personne doive contrôler tous les aspects de la réalité. Il signifie que les conditions et hypothèses pertinentes sont suffisamment spécifiées pour que la conclusion demeure invariante dans son domaine. Dans la formulation canonique de CarboEvera, le sujet doit identifier les facteurs de changement et les contrôler, les exclure ou les prendre en compte."),
    ("h3", "3.2. Absolu inconditionnel"),
    ("p", "L'**absolu inconditionnel** décrit ce qui existe, demeure valable ou reste vrai indépendamment de toutes les conditions, relations, points de référence, perspectives et limites possibles. Contrairement à l'absolu conditionnel, il ne dépend pas d'un système ou d'un domaine restreint."),
    ("p", "C'est le sens philosophique le plus fort de l'absolu, associé à la réalité ultime, au fondement de l'existence et à la question de savoir si quoi que ce soit peut être complètement indépendant de toutes les relations et conditions. Son existence et sa nature restent des sujets de débat métaphysique et théologique et ne doivent pas être présentées comme des faits scientifiques établis."),
  ]),
  ("4. Relation entre relatif et absolu", [
    ("p", "Relatif et absolu ne s'excluent pas nécessairement. Une chose peut être absolue dans un domaine défini tout en restant relative dans un système de relations plus large ou sous d'autres conditions."),
    ("p", "Une équation mathématique peut produire un résultat exact selon ses règles spécifiées ; ce résultat est absolu dans le cadre mathématique. Son application à une situation physique exige toutefois des mesures, des hypothèses et un modèle du système réel, avec incertitudes et limites possibles. Le résultat mathématique et son application réelle ont donc des conditions de validité différentes."),
    ("p", "**Une conclusion peut être absolue dans un domaine défini sans être absolue dans tous les contextes possibles.** De même, reconnaître qu'une conclusion est conditionnelle ne la rend ni arbitraire ni peu fiable."),
  ]),
  ("5. Importance du domaine et des conditions", [
    ("p", "Réduire le domaine d'une enquête peut faciliter des conclusions stables et précises, mais un domaine étroit ne garantit pas à lui seul le caractère absolu. Les hypothèses et variables pertinentes doivent aussi être identifiées."),
    ("ul", ["**Limites définies :** l'objet, le système ou le problème est clairement spécifié.", "**Hypothèses explicites :** les règles et prémisses qui soutiennent la conclusion sont énoncées.", "**Conditions identifiées :** les variables et relations pertinentes sont prises en compte.", "**Règles cohérentes :** les mêmes définitions et règles logiques ou opérationnelles sont appliquées partout.", "**Affirmations limitées :** la conclusion n'est pas étendue au-delà du domaine où sa validité est établie."]),
    ("p", "Si une variable importante est négligée, une conclusion apparemment absolue peut changer lorsque cette variable devient pertinente. Plus un système est complètement défini, plus son comportement peut être déterminé précisément dans ce système ; la validité doit néanmoins rester liée aux conditions qui la soutiennent."),
  ]),
  ("6. L'absolu en science et en mathématiques", [
    ("h3", "6.1. Mathématiques"),
    ("p", "Les mathématiques offrent certains des exemples les plus clairs d'absolu conditionnel. Un théorème peut suivre nécessairement d'axiomes et de règles logiques spécifiés ; une fois la démonstration valable, la conclusion ne dépend pas des préférences individuelles. Sa validité est néanmoins établie dans ce cadre, et d'autres systèmes axiomatiques peuvent définir d'autres structures et relations. Cela ne rend pas la vérité mathématique arbitraire ; les conclusions doivent être comprises selon leurs définitions et prémisses. Les résultats de Gödel montrent en outre les limites de la démontrabilité dans des systèmes formels suffisamment riches ; voir la [Stanford Encyclopedia of Philosophy, « Gödel's Incompleteness Theorems »](https://plato.stanford.edu/entries/goedel-incompleteness/)."),
    ("h3", "6.2. Physique"),
    ("p", "La physique distingue les quantités dépendant d'un observateur ou d'un référentiel des relations invariantes. Dans la relativité restreinte d'Einstein, les mesures du temps, de la distance et de la simultanéité peuvent différer entre observateurs inertiels, mais les lois physiques ont la même forme dans tous les référentiels inertiels et la vitesse de la lumière dans le vide est invariante. Mesures relatives et relations physiques invariantes peuvent donc coexister dans une théorie. Une quantité invariante n'est pas automatiquement un absolu métaphysique inconditionnel ; son sens et sa validité appartiennent à la théorie et au domaine physiques qui la définissent. Voir [l'article d'Einstein de 1905](https://www.fourmilab.ch/etexts/einstein/specrel/www/) et la [Stanford Encyclopedia of Philosophy sur l'espace et le mouvement absolus et relationnels](https://plato.stanford.edu/entries/spacetime-theories/)."),
    ("h3", "6.3. Constantes scientifiques"),
    ("p", "Les constantes physiques ont différentes formes de certitude. Certaines ont des valeurs numériques exactes par définition dans le Système international d'unités, comme l'explique le [BIPM](https://www.bipm.org/en/measurement-units/si-base-units) ; d'autres sont déterminées expérimentalement avec une incertitude de mesure, comme le montrent les [tables NIST CODATA](https://physics.nist.gov/cuu/Constants/). Une valeur précisément définie, une valeur mesurée et une relation invariante sont des concepts différents. *Absolu* ne doit pas impliquer que tous les aspects d'une constante, son interprétation ou son rôle dans toute théorie possible échappent à l'investigation."),
    ("h3", "6.4. Connaissance scientifique et ses limites"),
    ("p", "La science établit ses conclusions par l'observation, la mesure, le raisonnement mathématique, l'expérimentation et la reproductibilité. Une conclusion peut être très fiable dans son domaine testé tout en restant ouverte à un raffinement lorsque de nouvelles preuves ou des conditions plus larges deviennent pertinentes. Cela ne rend pas la connaissance établie simplement relative ou peu fiable. Les affirmations doivent être évaluées selon leurs preuves, hypothèses, précision et domaine. Les limites de la connaissance humaine doivent encourager l'investigation, non justifier des affirmations sans fondement sur ce qui doit exister au-delà de la compréhension actuelle."),
  ]),
  ("7. L'absolu en philosophie", [
    ("p", "La relation entre relatif et absolu est depuis longtemps centrale en philosophie : la réalité contient-elle des fondements permanents, la connaissance est-elle limitée par la perspective, et des principes universels peuvent-ils exister dans un monde changeant ?"),
    ("h3", "7.1. Platon : la recherche de l'immuable"),
    ("p", "Platon distinguait le monde changeant de l'expérience sensible des Formes ou Idées plus stables, principes durables par lesquels les choses particulières peuvent être comprises. C'est une approche classique de la question de savoir si quelque chose de stable peut exister au-delà des apparences changeantes ; voir la [Stanford Encyclopedia of Philosophy, « Plato »](https://plato.stanford.edu/entries/plato/)."),
    ("h3", "7.2. Aristote : principes et conditions"),
    ("p", "Aristote examinait les manières dont les choses existent et peuvent être décrites, notamment substance, quantité, qualité, relation et autres catégories. Son approche aide à distinguer les propriétés appartenant à une chose de celles qui dépendent de ses relations avec d'autres, et donc si une caractéristique est indépendante ou conditionnelle ; voir [« Aristotle's Categories »](https://plato.stanford.edu/entries/aristotle-categories/)."),
    ("h3", "7.3. Kant : limites de la compréhension humaine"),
    ("p", "Kant explorait les conditions dans lesquelles les humains expérimentent et comprennent la réalité, en distinguant les phénomènes — les choses telles qu'elles nous apparaissent — des choses telles qu'elles peuvent exister indépendamment de notre expérience. Même si une réalité absolue existe, les humains peuvent-ils la connaître indépendamment des conditions et limites de la cognition ? Voir la [Stanford Encyclopedia of Philosophy, « Immanuel Kant »](https://plato.stanford.edu/entries/kant/)."),
    ("h3", "7.4. Hegel : l'Absolu et le Tout"),
    ("p", "Hegel comprenait la réalité et la connaissance par le développement, la contradiction et les relations interconnectées. Pour Hegel, l'Absolu ne peut être compris comme un fragment isolé ; il doit être approché par le développement et l'interconnexion du tout. Cela diffère d'une définition de l'absolu comme simplement ce qui ne change pas ; voir la [Stanford Encyclopedia of Philosophy, « Georg Wilhelm Friedrich Hegel »](https://plato.stanford.edu/entries/hegel/)."),
    ("h3", "7.5. Newton et Leibniz : espace absolu et relationnel"),
    ("p", "Newton défendait l'espace et le mouvement absolus dans son cadre, tandis que Leibniz plaidait pour une approche relationnelle. Leur désaccord montre que le sens d'*absolu* dépend en partie du type de réalité qu'une théorie suppose et des relations qu'elle traite comme fondamentales. Voir les entrées sur les [Principia de Newton](https://plato.stanford.edu/entries/newton-principia/), la [philosophie de la physique de Leibniz](https://plato.stanford.edu/entries/leibniz-physics/) et [l'espace et le mouvement absolus et relationnels](https://plato.stanford.edu/entries/spacetime-theories/)."),
  ]),
  ("8. L'absolu dans les religions et traditions spirituelles", [
    ("p", "Les traditions religieuses approchent l'absolu par la réalité ultime, l'existence divine, la permanence et le fondement de l'univers. Leurs conclusions appartiennent à des cadres théologiques et philosophiques différents et ne doivent pas être traitées comme interchangeables."),
    ("h3", "8.1. Bouddhisme : conditionnalité et vacuité"),
    ("p", "La production conditionnée enseigne que les phénomènes surgissent par causes et conditions ; voir [SN 12.1](https://suttacentral.net/sn12.1/en/sujato). Le Madhyamaka développe cela par la vacuité : les phénomènes ne possèdent pas de nature propre entièrement indépendante et permanente. La vacuité ne signifie pas que rien n'existe ; elle conteste une existence indépendante de toutes les relations et conditions et contraste avec un absolu inconditionnel. Voir la [Stanford Encyclopedia of Philosophy, « Madhyamaka »](https://plato.stanford.edu/entries/madhyamaka/)."),
    ("h3", "8.2. Taoïsme : le Tao et le monde changeant"),
    ("p", "La philosophie taoïste explore le Tao, le monde changeant et les transformations complémentaires exprimées par le Yin et le Yang. Cette perspective met en garde contre le fait de traiter un état ou une condition comme définitivement isolé de son opposé ou des processus qui le transforment ; voir la [Stanford Encyclopedia of Philosophy, « Daoism »](https://plato.stanford.edu/entries/daoism/)."),
    ("h3", "8.3. Philosophie hindoue : Brahman et réalité ultime"),
    ("p", "Dans l'Advaita Vedanta, Brahman est la réalité ultime non duelle, et la distinction entre réalité ultime et expérience empirique ordinaire est centrale. Le Dvaita et le Vishishtadvaita interprètent différemment la relation entre réalité ultime, soi individuel et monde. L'absolu a donc plusieurs interprétations même dans la philosophie hindoue ; la [Stanford Encyclopedia of Philosophy, « God and Other Ultimates »](https://plato.stanford.edu/archives/spr2025/entries/god-ultimates/) compare Brahman à d'autres ultimes sans effacer leurs différences."),
    ("h3", "8.4. Christianisme : Dieu comme Absolu"),
    ("p", "Dans la théologie chrétienne, Dieu est éternel, incréé et indépendant de la création, tandis que le monde créé est fini et dépend de Dieu. Cette distinction théologique entre absolu divin et existence conditionnelle des créatures relève de la foi religieuse et du raisonnement théologique, non d'une conclusion scientifique établie expérimentalement."),
  ]),
  ("9. L'absolu dans la vie quotidienne", [
    ("p", "L'absolu apparaît dans les décisions ordinaires chaque fois qu'un jugement, une règle ou une condition est traité comme universellement valable."),
    ("h3", "9.1. Règles et exceptions"),
    ("p", "Une procédure de travail peut fonctionner parfaitement en conditions normales mais échouer lors d'une coupure de courant ou d'une interruption de réseau. Elle est valable dans son domaine opérationnel spécifié, non dans toutes les circonstances imaginables."),
    ("h3", "9.2. Richesse et pauvreté"),
    ("p", "« Nul ne reste riche pour toujours, nul ne reste pauvre pour toujours » exprime que les circonstances économiques peuvent changer au fil des générations et met en garde contre le fait de traiter la richesse ou la pauvreté présente comme permanente. C'est une réflexion sur le changement, non une prédiction garantie pour chaque famille."),
    ("h3", "9.3. Succès et échec"),
    ("p", "Une personne peut atteindre un objectif mais perdre quelque chose de plus important, ou échouer à court terme tout en acquérant des connaissances pour une réussite ultérieure. Qualifier un résultat d'absolument réussi ou raté sans spécifier objectif, horizon temporel et critères peut induire en erreur."),
    ("h3", "9.4. Principes personnels"),
    ("p", "L'honnêteté et le respect peuvent demeurer des engagements éthiques durables même lorsque les circonstances changent. Les appliquer dans des situations difficiles peut exiger jugement, contexte et considération des conséquences ; un principe stable n'exige pas toujours une action identique dans chaque situation."),
  ]),
  ("10. Relation entre Absolu, Bien, Mal, Chance et Malchance", [
    ("p", "Absolu et relatif fournissent un cadre pour le domaine et les conditions dans lesquels les jugements de valeur et les résultats sont évalués."),
    ("h3", "10.1. LE BIEN"),
    ("p", "Le bien est un jugement de valeur positif fondé sur des critères, besoins ou objectifs spécifiés. Il peut être stable dans un cadre éthique ou évaluatif clairement défini, mais son application peut dépendre des circonstances et de valeurs concurrentes."),
    ("h3", "10.2. LE MAL"),
    ("p", "Le mal est un jugement de valeur négatif fondé sur des critères, besoins ou objectifs spécifiés. Une action peut être nuisible selon un critère tout en produisant un bénéfice selon un autre ; critères et domaine doivent donc être énoncés."),
    ("h3", "10.3. LA CHANCE"),
    ("p", "La chance est un résultat favorable réel, influencé de manière importante par le hasard, la contingence ou des facteurs hors du contrôle du sujet. Qu'un événement compte comme chance dépend de sa relation au sujet et aux circonstances."),
    ("h3", "10.4. LA MALCHANCE"),
    ("p", "La malchance est un résultat défavorable réel, influencé de manière importante par le hasard, la contingence ou des facteurs hors du contrôle du sujet. Sa signification dépend également du sujet et des conditions pertinentes."),
    ("h3", "10.5. Un événement partagé et des évaluations différentes"),
    ("p", "Lors d'une tempête soudaine, un agriculteur peut bénéficier de la pluie tandis qu'un organisateur d'événement subit une perte financière. Qualifier la tempête d'absolument bonne ou mauvaise exigerait un sujet, un critère, un horizon temporel et un domaine d'évaluation spécifiés ; sans ces conditions, l'évaluation reste relative."),
  ]),
  ("11. Principes fondamentaux", [
    ("ul", ["**1. Le domaine définit la validité.** Une affirmation d'absolu doit identifier le domaine où elle s'applique.", "**2. Les conditions doivent être explicites.** Un résultat ne peut être considéré invariant si les conditions pertinentes restent inexplorées.", "**3. Le contrôle n'est pas le seul critère.** Certaines conclusions sont invariantes par nécessité logique ou démonstration mathématique, même sans objet physique contrôlé.", "**4. L'absolu conditionnel n'est pas l'absolu universel.** Un résultat dans un système ne doit pas être automatiquement étendu à tout système possible.", "**5. Relatif et absolu peuvent coexister.** Une propriété peut être invariante dans un domaine défini tout en dépendant de relations et conditions plus larges.", "**6. La connaissance a des limites.** Ne pas encore expliquer une chose ne prouve pas qu'elle est absolue, relative ou régie par un principe inconnu particulier.", "**7. Les affirmations d'absolu exigent une discipline intellectuelle.** Plus une affirmation d'universalité est forte, plus il faut examiner hypothèses, domaine et exceptions possibles."]),
  ]),
  ("12. Perspective finale", [
    ("p", "L'absolu n'est pas simplement ce qu'une personne peut contrôler, ni seulement ce qui ne change jamais en toutes circonstances. Il exige d'identifier les conditions dans lesquelles une propriété, un principe ou une conclusion demeure invariant."),
    ("p", "Dans un système défini, un résultat peut être stable, précis et indépendant des changements qui n'affectent pas ses règles sous-jacentes. Au-delà de ce système, la validité doit être réexaminée. Au sens philosophique le plus fort, l'absolu demande si quoi que ce soit peut exister indépendamment de toute condition, relation ou limite."),
    ("p", "Le relatif aide à reconnaître ce qui dépend des relations et circonstances. L'absolu aide à identifier ce qui demeure invariant dans un domaine défini — ou ce qui serait indépendant de toutes les conditions si l'absolu inconditionnel existe."),
    ("p", "**Pour comprendre l'absolu, il faut d'abord comprendre les limites dans lesquelles une chose ne change pas. Pour affirmer qu'une chose est inconditionnellement absolue, il faut aller plus loin et demander si une limite ou une condition existe.**"),
  ]),
  ("13. Exemples, contre-exemples et questions ouvertes", [
    ("ul", ["**Exemple :** un programme déterministe avec algorithme, entrée, état et environnement fixés donne la même sortie ; changer l'environnement change le domaine, non la logique de l'affirmation.", "**Contre-exemple :** un résultat de laboratoire qualifié d'« absolu » échoue à l'extérieur parce que la météo était un facteur de changement non identifié.", "**Question ouverte :** un principe moral peut-il être absolu dans un domaine éthique défini, et quelles exceptions ce domaine devrait-il énoncer ?", "**Question ouverte :** l'absolu inconditionnel est-il connaissable, ou seulement pensable comme concept limite ?"]),
  ]),
 ],
 "related": "14. Concepts liés",
 "relative": "Relatif", "good": "Le bien", "bad": "Le mal", "good_luck": "La chance", "bad_luck": "La malchance",
 "wiki_hub": "Système de connaissances Wiki", "learn_physics": "Apprendre la physique",
 "related_core": "RELATIF — dépendance aux points de référence, relations, perspectives ou conditions. OBJECTIVITÉ (prévue) — fondée sur les faits et la réalité plutôt que sur la seule préférence ou perspective. SUBJECTIVITÉ (prévue) — influence de l'expérience, de la perspective, des sentiments et de la position. LE BIEN — jugement de valeur positif selon des critères spécifiés. LE MAL — jugement de valeur négatif selon des critères spécifiés. LA CHANCE — résultat favorable réel influencé de manière importante par le hasard ou des facteurs hors de contrôle. LA MALCHANCE — résultat défavorable réel influencé de manière importante par le hasard ou des facteurs hors de contrôle. VÉRITÉ (prévue) — un énoncé représente-t-il exactement la réalité ?",
 "related_disc": "Lectures complémentaires : Espace absolu et relationnel · Relativité restreinte · Relativité générale · Axiomes et démonstration mathématiques · Production conditionnée · Philosophie Madhyamaka · Advaita Vedanta · Théorie de la connaissance de Kant · Philosophie de l'Absolu de Hegel.",
 "references": "15. Références et lectures complémentaires",
 "discussion": "Participer à la discussion", "invite": "Envoyer un contre-exemple ou une correction de source",
 "history": "16. Historique de la définition",
 "versions": "Version 1.0 (2026-12-15) : première publication avec la définition canonique vietnamienne. Version 1.1 (2026-12-15) : article réécrit à partir du texte complet en douze sections ABSOLUTE de Thọ — deux niveaux d'absolu, conditions de domaine, science et mathématiques, philosophie, religions, vie quotidienne, relation au Bien/Mal/Chance/Malchance, sept principes et perspective finale. La définition canonique vietnamienne reste mot pour mot ; l'anglais et le français conservent identifier/contrôler/exclure et ajoutent la formulation développée de Thọ.",
 "principle": "**Principe éditorial CarboEvera.** Ne revendiquez jamais l'« absolu » sans son domaine. Demandez : absolu dans quelle frontière, sous quelles conditions identifiées, avec quels facteurs contrôlés, exclus ou pris en compte ? **Énoncez le domaine. Identifiez les facteurs. Respectez la frontière. Révisez quand la réalité répond.**",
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
    """Render the V1.1 article body in the shared reader shell."""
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
        f'<p><a data-ce-concept-id="CE-CON-000005" href="/{lang}/wiki/relative/">{escape(t["relative"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000003" href="/{lang}/wiki/good/">{escape(t["good"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000004" href="/{lang}/wiki/bad/">{escape(t["bad"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000001" href="/{lang}/wiki/good-luck/">{escape(t["good_luck"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000002" href="/{lang}/wiki/bad-luck/">{escape(t["bad_luck"])}</a> · '
        f'<a href="/{lang}/wiki/">{escape(t["wiki_hub"])}</a> · '
        f'<a href="/{lang}/learn/physics/">{escape(t["learn_physics"])}</a></p>',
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
