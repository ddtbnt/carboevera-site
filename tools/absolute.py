"""Public V1.0 Absolute entry for the shared Wiki reader.

Canonical concept CE-CON-000006. Original CarboEvera definition
(epistemic status: proposed), informed by established philosophical,
scientific and religious knowledge. Not an established fact.
The canonical Vietnamese definition is kept verbatim at the head of
the Vietnamese article; English and French are faithful translations.
"""
import re
from html import escape

VERSION = "1.0"
DEFINITION = {
    "en": "Absolute is the property of stability, determinacy, or invariance of a thing, state, value, or outcome within a scope bounded by conditions, relationships, and influencing factors that have been fully identified. Absoluteness within this scope is established when the subject can identify, control, or exclude the factors capable of changing the object under consideration.",
    "vi": "Tuyệt đối là tính chất thể hiện sự ổn định, xác định hoặc không thay đổi của một sự vật, trạng thái, giá trị hay kết quả trong một phạm vi được giới hạn bởi các điều kiện, mối quan hệ và yếu tố tác động đã được xác định đầy đủ. Tính tuyệt đối trong phạm vi này được thiết lập khi chủ thể có thể nhận diện, kiểm soát hoặc loại trừ những yếu tố có khả năng làm thay đổi đối tượng đang xem xét.",
    "fr": "Absolu est la propriété de stabilité, de détermination ou d'invariance d'une chose, d'un état, d'une valeur ou d'un résultat dans un domaine délimité par des conditions, des relations et des facteurs d'influence pleinement identifiés. Le caractère absolu dans ce domaine est établi lorsque le sujet peut identifier, contrôler ou exclure les facteurs capables de modifier l'objet considéré.",
}

SOURCES = {
    "sep_spacetime": ("Stanford Encyclopedia of Philosophy, “Absolute and Relational Theories of Space and Motion” / spacetime theories", "https://plato.stanford.edu/entries/spacetime-theories/"),
    "sep_newton": ("Stanford Encyclopedia of Philosophy, “Newton's Philosophiae Naturalis Principia Mathematica”", "https://plato.stanford.edu/entries/newton-principia/"),
    "sep_leibniz": ("Stanford Encyclopedia of Philosophy, “Leibniz's Philosophy of Physics”", "https://plato.stanford.edu/entries/leibniz-physics/"),
    "sep_hegel": ("Stanford Encyclopedia of Philosophy, “Georg Wilhelm Friedrich Hegel”", "https://plato.stanford.edu/entries/hegel/"),
    "sep_plato": ("Stanford Encyclopedia of Philosophy, “Plato”", "https://plato.stanford.edu/entries/plato/"),
    "sep_kant": ("Stanford Encyclopedia of Philosophy, “Immanuel Kant”", "https://plato.stanford.edu/entries/kant/"),
    "sep_godel": ("Stanford Encyclopedia of Philosophy, “Gödel's Incompleteness Theorems”", "https://plato.stanford.edu/entries/goedel-incompleteness/"),
    "bipm": ("BIPM, SI base units — defining constants of the International System of Units", "https://www.bipm.org/en/measurement-units/si-base-units"),
    "nist": ("NIST CODATA, Fundamental Physical Constants", "https://physics.nist.gov/cuu/Constants/"),
}

EN = {
 "domains": "Knowledge domains: Philosophy · Mathematics · Physics · Computer Science · Measurement Science · Religion · Everyday Life",
 "status": "Epistemic status: original CarboEvera definition (proposed), informed by established philosophical, scientific, and religious knowledge — not an established scientific fact. In this article, “absolute” primarily means absolute within a defined scope; it is not automatically the unconditional absolute of metaphysics.",
 "definition": "1. Original Definition",
 "central": "**In simple words:** something is absolute when, inside a clearly bounded scope, it stays stable, determinate, or unchanged — because every factor that could change it has been identified and is controlled or excluded. A mathematical calculation can give an absolute result inside its axiom system and rules. A computer program can give a determinate result when its input, state, environment, and algorithm are fixed. An experiment can give a repeatable result under controlled conditions — but that does not make the result true under every natural condition. **Note:** this is absoluteness within a defined scope, not the unconditional absolute of philosophy, which would be independent of all conditions whatsoever.",
 "sections": [
  ("2. Analysing the Concept", [
    ("p", "Five elements decide whether a claim of absoluteness is serious or merely a confident tone of voice:"),
    ("ul", [
      "**Scope:** the boundary inside which the claim is made — which system, which range of inputs, which period, which conditions.",
      "**Conditions:** the relationships and influencing factors that bound the scope; they must be named, not assumed away.",
      "**Invariance:** what exactly stays the same — a value, a result, a law's form, an outcome — while other things vary.",
      "**Determinacy:** whether the same conditions always produce the same result, with no hidden randomness or missing input.",
      "**Identification, control, exclusion:** the subject can recognize the factors capable of changing the object, hold them fixed, or keep them outside the scope.",
    ]),
    ("p", "Absoluteness is therefore not the absence of conditions. It is the presence of fully identified conditions. Remove the boundary, and the same statement may become relative, uncertain, or simply false."),
  ]),
  ("3. Absolute Within a Scope, Unconditional Absolute, Invariant", [
    ("h3", "3.1. Absolute within a defined scope"),
    ("p", "This is the working concept of this article. Inside Euclidean geometry, the angles of a triangle sum to 180 degrees — not approximately, not usually, but necessarily, given the axioms. On a sphere the same sentence fails. The result did not become weaker when its scope was named; it became usable, because others now know exactly where it can be relied on."),
    ("h3", "3.2. The unconditional absolute"),
    ("p", "Philosophy and theology also use “absolute” in a stronger sense: that which exists or is valid independently of all conditions, relationships, and limitations. Whether such an unconditional absolute exists, and how it could be known, is a metaphysical question. This article does not settle it, and the scoped concept must not be smuggled into that stronger claim."),
    ("h3", "3.3. Physical invariants and exact-by-definition constants"),
    ("p", "Physics knows invariants: quantities or laws that remain the same across reference frames, such as the speed of light in vacuum for inertial observers. The [BIPM](https://www.bipm.org/en/measurement-units/si-base-units) defines SI units through exact defining constants, so some values are exact by definition inside that system. Other constants, such as Newton's gravitational constant, are measured with uncertainty, as the [NIST CODATA](https://physics.nist.gov/cuu/Constants/) tables show. Exact-by-definition, invariant-in-a-theory, and measured-with-uncertainty are three different statuses; calling all three “absolute” without distinction creates confusion."),
  ]),
  ("4. Five Conditions for Establishing Absoluteness in a Scope", [
    ("ul", [
      "**1. A clearly defined scope** — the boundary is stated before the conclusion, not invented after an exception appears.",
      "**2. Explicit reference points and assumptions** — axioms, inputs, units, and starting state are on the table.",
      "**3. Relevant variables identified** — the factors capable of changing the result have been searched for, not merely not yet noticed.",
      "**4. Factors controlled, accounted for, or excluded** — each such factor is fixed, measured, modelled, or kept outside the scope.",
      "**5. A stated domain of validity** — the conclusion carries its boundary with it wherever it is used.",
    ]),
    ("p", "The narrower and more precisely defined the scope, the easier stability is to establish — and the more dishonest it is to extend the conclusion beyond that scope."),
  ]),
  ("5. When a Claim of Absoluteness Fails", [
    ("ul", [
      "**Hidden variables:** the result looked stable only because an influencing factor had not yet been recognized.",
      "**Scope creep:** a result established in the laboratory, in one market, or in one axiom system is applied everywhere.",
      "**Unfixed inputs:** a program or procedure is called deterministic while its state, environment, or data still vary.",
      "**Confusing exactness with truth:** a value exact by definition inside a system is treated as a discovery about nature.",
      "**Authority instead of conditions:** “absolute” is claimed because of who said it, not because the factors were identified and controlled.",
    ]),
  ]),
  ("6. Mathematics, Computing, and Experiment", [
    ("p", "In mathematics, a proof is absolute relative to its axioms and rules of inference: anyone who accepts the system must accept the result. Change the axioms and a different geometry or arithmetic may follow. Gödel's incompleteness results add a further caution for sufficiently rich formal systems: not every truth of the system can be proved inside it, so even formal absoluteness has internal limits. See the [Stanford Encyclopedia of Philosophy, “Gödel's Incompleteness Theorems”](https://plato.stanford.edu/entries/goedel-incompleteness/)."),
    ("p", "In computing, a deterministic program returns the same output for the same input, initial state, and environment. A nondeterministic one — threaded race conditions, unseeded randomness, changing external data — may not. Calling software “always correct” without fixing those factors is a scope claim with the scope missing."),
    ("p", "In experiment, repeatability under controlled conditions is real knowledge, but it is knowledge about those conditions. A drug, a material, or a crop variety that performs stably in the laboratory still has to meet the weather, the soil, and the patient outside it."),
  ]),
  ("7. Philosophical and Theological Perspectives", [
    ("p", "Plato's Forms were conceived as stable realities behind changing appearances; the [Stanford Encyclopedia of Philosophy, “Plato”](https://plato.stanford.edu/entries/plato/) presents that contrast. Newton defended absolute space and time as the framework of motion, while Leibniz argued for a relational account; the debate is surveyed in the [Stanford Encyclopedia of Philosophy, “Absolute and Relational Theories of Space and Motion”](https://plato.stanford.edu/entries/spacetime-theories/), with Newton's own framework in the [entry on the Principia](https://plato.stanford.edu/entries/newton-principia/) and Leibniz's in the [entry on his philosophy of physics](https://plato.stanford.edu/entries/leibniz-physics/). Kant limited human knowledge to phenomena structured by the mind, leaving things-in-themselves beyond direct cognition; see the [Stanford Encyclopedia of Philosophy, “Immanuel Kant”](https://plato.stanford.edu/entries/kant/). Hegel's Absolute names the self-developing whole in which partial truths find their place; see the [Stanford Encyclopedia of Philosophy, “Georg Wilhelm Friedrich Hegel”](https://plato.stanford.edu/entries/hegel/)."),
    ("p", "In theology, God is often understood as the unconditional absolute — the source of existence independent of all conditions. That is a theological position, presented here in its own terms; it is neither proved nor refuted by the scoped, working concept of this article, and the two uses must not be confused."),
  ]),
  ("8. Absolute and Relative Together", [
    ("table", [["Question", "Relative", "Absolute (within a scope)"],
               ["Stable or dependent?", "Degree, value, or meaning depends on subject, reference, conditions", "Stable, determinate, or invariant inside the bounded scope"],
               ["Role of conditions", "Factors the subject cannot fully identify, control, or bound", "Factors fully identified, controlled, or excluded"],
               ["Control", "Partial: some conditions controlled, others not", "Sufficient: changing factors are recognized and held"],
               ["Key question", "Relative to what, for whom, under what conditions?", "Absolute within what scope, under which conditions?"],
               ["Example", "Harvest depends on weather the farmer cannot control", "Calculation result inside its axiom system"]]),
    ("p", "The two concepts coexist. The farmer's harvest is relative to the weather, while the arithmetic of the seed bill is absolute within its rules. A measurement can be invariant while its meaning for a subject is relative. Maturity is not choosing one word forever; it is knowing which word fits which layer, and stating the scope either way."),
  ]),
  ("9. Foundation for Good, Bad, Good Luck, and Bad Luck", [
    ("p", "Good and Bad evaluate within contexts; Good Luck and Bad Luck evaluate actual outcomes shaped partly by factors beyond the subject's control. Absolute and Relative supply the frame: they ask which conditions are fixed and identified, and which remain outside control. An outcome fully determined inside a closed scope leaves little room for luck; an outcome exposed to uncontrolled conditions is exactly where luck language becomes meaningful. Neither evaluation becomes absolute merely by being strongly felt."),
  ]),
  ("10. Examples and Counterexamples", [
    ("ul", [
      "**Example:** 2 + 2 = 4 inside standard arithmetic — absolute within that system, every time, for everyone who uses its rules.",
      "**Example:** a sealed, calibrated thermometer in a controlled bath repeats its reading — determinate within those conditions.",
      "**Counterexample:** “this variety always yields well” after one laboratory season — hidden variables (soil, weather, pests) were never identified, so the absoluteness was never established.",
      "**Counterexample:** a program that “never fails” until its input file changes format — the scope was the old format, unstated.",
    ]),
  ]),
  ("11. Open Questions", [
    ("ul", [
      "Does an unconditional absolute exist, or is every absoluteness we can establish scoped?",
      "How complete must identification of factors be before “fully identified” is honest rather than hopeful?",
      "Are physical invariants discoveries about nature, definitions inside our systems, or both at once?",
      "When a scoped absolute fails outside its scope, was the original claim wrong, or only its extension?",
      "Can moral principles be absolute within a scope — and what would their conditions and exclusions be?",
    ]),
  ]),
 ],
 "related": "12. Related Knowledge",
 "relative": "Relative", "good": "Good", "bad": "Bad", "good_luck": "Good Luck", "bad_luck": "Bad Luck",
 "wiki_hub": "Wiki knowledge system", "learn_physics": "Learn Physics",
 "related_core": "Core concepts: Relative · Good · Bad · Good Luck · Bad Luck · Invariant (planned) · Objectivity (planned) · Subjectivity (planned) · Truth (planned).",
 "related_disc": "Related disciplines — Philosophy: metaphysics, epistemology, philosophy of science. Mathematics: axioms, proof, incompleteness. Physics: invariants, constants, reference frames. Computer science: determinism, specification, testing. Measurement science: SI definitions, uncertainty.",
 "references": "13. References and Further Reading",
 "discussion": "Join the discussion", "invite": "Send a counterexample or a source correction",
 "history": "14. Definition History",
 "versions": "Version 1.0 (2026-12-15): first publication. The canonical Vietnamese definition is kept verbatim at the head of the Vietnamese article; English and French are faithful translations. The article establishes absoluteness within a defined scope — stability when changing factors are identified, controlled, or excluded — and distinguishes it from the unconditional absolute, physical invariants, and exact-by-definition constants.",
 "principle": "**CarboEvera editorial principle.** Never claim “absolute” without its scope. Ask: absolute within what boundary, under which identified conditions, with which factors controlled or excluded? **State the scope. Identify the factors. Respect the boundary. Revise when reality answers.**",
}

VI = {
 "domains": "Lĩnh vực tri thức: Triết học · Toán học · Vật lý · Khoa học máy tính · Khoa học đo lường · Tôn giáo học · Đời sống",
 "status": "Trạng thái nhận thức: định nghĩa gốc của CarboEvera (đề xuất), được xây dựng trên tri thức triết học, khoa học và tôn giáo đã xác lập — không phải một sự thật khoa học đã được chứng minh. Trong bài này, “tuyệt đối” chủ yếu nghĩa là tuyệt đối trong một phạm vi xác định; không tự động đồng nghĩa với tuyệt đối vô điều kiện trong siêu hình học.",
 "definition": "1. Định nghĩa gốc",
 "central": "**Nói đơn giản:** một điều là tuyệt đối khi, trong một phạm vi được giới hạn rõ ràng, nó ổn định, xác định hoặc không thay đổi — vì mọi yếu tố có thể làm nó thay đổi đã được nhận diện và được kiểm soát hoặc loại trừ. Cần lưu ý: đây là tuyệt đối trong một phạm vi xác định, không đồng nghĩa với tuyệt đối vô điều kiện trong triết học. Ví dụ: một phép tính toán học có thể cho kết quả tuyệt đối trong hệ tiên đề và quy tắc đã xác định; một chương trình máy tính có thể cho kết quả xác định khi đầu vào, trạng thái, môi trường và thuật toán được cố định; một thí nghiệm có thể cho kết quả lặp lại trong điều kiện được kiểm soát, nhưng không vì thế mà kết luận kết quả ấy đúng trong mọi điều kiện tự nhiên.",
 "sections": [
  ("2. Phân tích khái niệm", [
    ("p", "Năm yếu tố quyết định một tuyên bố tuyệt đối là nghiêm túc hay chỉ là giọng điệu chắc chắn:"),
    ("ul", [
      "**Phạm vi:** ranh giới bên trong đó tuyên bố được đưa ra — hệ nào, khoảng đầu vào nào, thời gian nào, điều kiện nào.",
      "**Điều kiện:** các mối quan hệ và yếu tố tác động giới hạn phạm vi; chúng phải được nêu tên, không được giả định cho qua.",
      "**Tính bất biến:** cái gì chính xác giữ nguyên — một giá trị, một kết quả, dạng của một định luật, một kết cục — trong khi những thứ khác thay đổi.",
      "**Tính xác định:** cùng điều kiện có luôn cho cùng kết quả không, không có ngẫu nhiên ẩn hay đầu vào bị thiếu.",
      "**Nhận diện, kiểm soát, loại trừ:** chủ thể nhận ra được các yếu tố có khả năng làm thay đổi đối tượng, giữ chúng cố định, hoặc giữ chúng ngoài phạm vi.",
    ]),
    ("p", "Vậy tuyệt đối không phải là sự vắng mặt của điều kiện. Nó là sự hiện diện của các điều kiện đã được xác định đầy đủ. Bỏ ranh giới đi, cùng một câu nói có thể trở thành tương đối, bất định, hoặc đơn giản là sai."),
  ]),
  ("3. Tuyệt đối trong phạm vi, tuyệt đối vô điều kiện, bất biến", [
    ("h3", "3.1. Tuyệt đối trong một phạm vi xác định"),
    ("p", "Đây là khái niệm làm việc của bài này. Trong hình học Euclid, tổng các góc của một tam giác bằng 180 độ — không phải xấp xỉ, không phải thường là vậy, mà tất yếu, với các tiên đề đã cho. Trên mặt cầu, cùng câu ấy sai. Kết quả không yếu đi khi phạm vi được nêu rõ; nó trở nên dùng được, vì người khác biết chính xác ở đâu có thể dựa vào nó."),
    ("h3", "3.2. Tuyệt đối vô điều kiện"),
    ("p", "Triết học và thần học còn dùng “tuyệt đối” theo nghĩa mạnh hơn: cái tồn tại hoặc có giá trị độc lập với mọi điều kiện, quan hệ và giới hạn. Một tuyệt đối vô điều kiện như vậy có tồn tại không, và làm sao biết được, là câu hỏi siêu hình. Bài này không kết luận câu hỏi ấy, và khái niệm trong phạm vi không được lén đưa thành tuyên bố mạnh hơn đó."),
    ("h3", "3.3. Bất biến vật lý và hằng số đúng theo định nghĩa"),
    ("p", "Vật lý có các bất biến: đại lượng hay định luật giữ nguyên qua các hệ quy chiếu, như tốc độ ánh sáng trong chân không đối với người quan sát quán tính. [BIPM](https://www.bipm.org/en/measurement-units/si-base-units) định nghĩa các đơn vị SI bằng các hằng số định nghĩa chính xác, nên một số giá trị đúng theo định nghĩa trong hệ ấy. Các hằng số khác, như hằng số hấp dẫn của Newton, được đo với độ bất định, như bảng [NIST CODATA](https://physics.nist.gov/cuu/Constants/) cho thấy. Đúng theo định nghĩa, bất biến trong một lý thuyết, và đo được với bất định là ba trạng thái khác nhau; gọi cả ba là “tuyệt đối” mà không phân biệt sẽ gây lẫn lộn."),
  ]),
  ("4. Năm điều kiện thiết lập tính tuyệt đối trong phạm vi", [
    ("ul", [
      "**1. Phạm vi được xác định rõ** — ranh giới nêu trước kết luận, không bịa ra sau khi ngoại lệ xuất hiện.",
      "**2. Điểm tham chiếu và giả định tường minh** — tiên đề, đầu vào, đơn vị, trạng thái ban đầu đều đặt trên bàn.",
      "**3. Biến liên quan đã được nhận diện** — các yếu tố có thể làm thay đổi kết quả đã được tìm kiếm, không phải chỉ chưa được nhận ra.",
      "**4. Yếu tố được kiểm soát, tính đến hoặc loại trừ** — mỗi yếu tố như vậy được cố định, đo lường, mô hình hóa, hoặc giữ ngoài phạm vi.",
      "**5. Miền giá trị được nêu rõ** — kết luận mang theo ranh giới của nó ở mọi nơi nó được dùng.",
    ]),
    ("p", "Phạm vi càng hẹp và càng xác định chính xác, tính ổn định càng dễ thiết lập — và càng không trung thực nếu mở rộng kết luận ra ngoài phạm vi ấy."),
  ]),
  ("5. Khi nào tuyên bố tuyệt đối sai", [
    ("ul", [
      "**Biến ẩn:** kết quả trông ổn định chỉ vì một yếu tố tác động chưa từng được nhận ra.",
      "**Trượt phạm vi:** kết quả thiết lập trong phòng thí nghiệm, trong một thị trường, hay trong một hệ tiên đề được áp dụng ở mọi nơi.",
      "**Đầu vào chưa cố định:** một chương trình hay quy trình được gọi là xác định trong khi trạng thái, môi trường hay dữ liệu của nó vẫn thay đổi.",
      "**Lẫn chính xác với chân lý:** một giá trị đúng theo định nghĩa trong một hệ bị coi là khám phá về tự nhiên.",
      "**Uy quyền thay điều kiện:** “tuyệt đối” được tuyên bố vì người nói là ai, không phải vì yếu tố đã được nhận diện và kiểm soát.",
    ]),
  ]),
  ("6. Toán học, máy tính và thí nghiệm", [
    ("p", "Trong toán học, một chứng minh là tuyệt đối so với tiên đề và quy tắc suy luận của nó: ai chấp nhận hệ ấy phải chấp nhận kết quả. Đổi tiên đề, một hình học hay số học khác có thể xuất hiện. Các kết quả bất toàn của Gödel thêm một cảnh báo cho các hệ hình thức đủ giàu: không phải mọi chân lý của hệ đều chứng minh được trong hệ, nên ngay cả tính tuyệt đối hình thức cũng có giới hạn nội tại. Xem [Stanford Encyclopedia of Philosophy, “Gödel's Incompleteness Theorems”](https://plato.stanford.edu/entries/goedel-incompleteness/)."),
    ("p", "Trong máy tính, chương trình xác định cho cùng đầu ra với cùng đầu vào, trạng thái ban đầu và môi trường. Chương trình bất định — tranh chấp luồng, ngẫu nhiên không hạt giống, dữ liệu ngoài thay đổi — có thể không. Gọi phần mềm là “luôn đúng” mà không cố định các yếu tố ấy là một tuyên bố phạm vi bị thiếu phạm vi."),
    ("p", "Trong thí nghiệm, khả năng lặp lại trong điều kiện kiểm soát là tri thức thật, nhưng là tri thức về các điều kiện ấy. Một loại thuốc, vật liệu hay giống cây hoạt động ổn định trong phòng thí nghiệm vẫn phải gặp thời tiết, đất đai và bệnh nhân ở bên ngoài."),
  ]),
  ("7. Góc nhìn triết học và thần học", [
    ("p", "Các Ý niệm của Plato được hình dung là thực tại ổn định sau những biểu hiện thay đổi; [Stanford Encyclopedia of Philosophy, “Plato”](https://plato.stanford.edu/entries/plato/) trình bày tương phản ấy. Newton bảo vệ không gian và thời gian tuyệt đối làm khung của chuyển động, còn Leibniz lập luận theo quan hệ; cuộc tranh luận được tổng quan trong [Stanford Encyclopedia of Philosophy, “Absolute and Relational Theories of Space and Motion”](https://plato.stanford.edu/entries/spacetime-theories/), khung của Newton trong [mục về Principia](https://plato.stanford.edu/entries/newton-principia/) và của Leibniz trong [mục về triết học vật lý của ông](https://plato.stanford.edu/entries/leibniz-physics/). Kant giới hạn tri thức con người ở hiện tượng được tâm trí cấu trúc, để vật tự thân ngoài nhận thức trực tiếp; xem [Stanford Encyclopedia of Philosophy, “Immanuel Kant”](https://plato.stanford.edu/entries/kant/). Tuyệt đối của Hegel gọi tên cái toàn thể tự phát triển, nơi các chân lý từng phần tìm thấy vị trí của mình; xem [Stanford Encyclopedia of Philosophy, “Georg Wilhelm Friedrich Hegel”](https://plato.stanford.edu/entries/hegel/)."),
    ("p", "Trong thần học, Thiên Chúa thường được hiểu là tuyệt đối vô điều kiện — nguồn của tồn tại độc lập với mọi điều kiện. Đó là một lập trường thần học, được trình bày theo thuật ngữ của chính nó; khái niệm làm việc trong phạm vi của bài này không chứng minh cũng không bác bỏ nó, và hai cách dùng không được lẫn với nhau."),
  ]),
  ("8. Tuyệt đối và Tương đối cùng tồn tại", [
    ("table", [["Câu hỏi", "Tương đối", "Tuyệt đối (trong phạm vi)"],
               ["Ổn định hay phụ thuộc?", "Mức độ, giá trị hay ý nghĩa phụ thuộc chủ thể, tham chiếu, điều kiện", "Ổn định, xác định hoặc bất biến trong phạm vi giới hạn"],
               ["Vai trò điều kiện", "Yếu tố chủ thể không thể xác định, kiểm soát hay giới hạn đầy đủ", "Yếu tố đã xác định đầy đủ, được kiểm soát hoặc loại trừ"],
               ["Kiểm soát", "Một phần: kiểm soát được một số điều kiện, số khác thì không", "Đủ: yếu tố thay đổi được nhận diện và giữ chặt"],
               ["Câu hỏi chính", "Tương đối so với cái gì, cho ai, trong điều kiện nào?", "Tuyệt đối trong phạm vi nào, với điều kiện gì?"],
               ["Ví dụ", "Mùa vụ phụ thuộc thời tiết nông dân không kiểm soát được", "Kết quả phép tính trong hệ tiên đề của nó"]]),
    ("p", "Hai khái niệm cùng tồn tại. Mùa vụ của người nông dân tương đối trước thời tiết, trong khi phép tính tiền giống là tuyệt đối trong quy tắc của nó. Một phép đo có thể bất biến trong khi ý nghĩa của nó đối với một chủ thể là tương đối. Trưởng thành không phải chọn một từ mãi mãi; là biết từ nào hợp với tầng nào, và nêu phạm vi trong cả hai trường hợp."),
  ]),
  ("9. Nền cho Tốt, Xấu, May mắn và Xui xẻo", [
    ("p", "Tốt và Xấu đánh giá trong bối cảnh; May mắn và Xui xẻo đánh giá kết quả đã xảy ra, được định hình một phần bởi yếu tố ngoài kiểm soát của chủ thể. Tuyệt đối và Tương đối cung cấp khung: chúng hỏi điều kiện nào đã cố định và xác định, điều kiện nào còn ngoài kiểm soát. Một kết quả hoàn toàn xác định trong phạm vi đóng để lại ít chỗ cho may rủi; một kết quả phơi ra trước điều kiện không kiểm soát được chính là nơi ngôn ngữ may rủi có ý nghĩa. Không đánh giá nào thành tuyệt đối chỉ vì được cảm nhận mạnh."),
  ]),
  ("10. Ví dụ và phản ví dụ", [
    ("ul", [
      "**Ví dụ:** 2 + 2 = 4 trong số học chuẩn — tuyệt đối trong hệ ấy, mọi lần, với mọi người dùng quy tắc của nó.",
      "**Ví dụ:** nhiệt kế kín, đã hiệu chuẩn, trong bể kiểm soát lặp lại số đọc của nó — xác định trong các điều kiện ấy.",
      "**Phản ví dụ:** “giống này luôn cho năng suất tốt” sau một mùa phòng thí nghiệm — biến ẩn (đất, thời tiết, sâu bệnh) chưa từng được nhận diện, nên tính tuyệt đối chưa từng được thiết lập.",
      "**Phản ví dụ:** chương trình “không bao giờ lỗi” cho đến khi tệp đầu vào đổi định dạng — phạm vi là định dạng cũ, không được nêu ra.",
    ]),
  ]),
  ("11. Câu hỏi mở", [
    ("ul", [
      "Tuyệt đối vô điều kiện có tồn tại không, hay mọi tính tuyệt đối ta thiết lập được đều có phạm vi?",
      "Việc nhận diện yếu tố phải đầy đủ đến mức nào thì “xác định đầy đủ” mới trung thực chứ không phải hy vọng?",
      "Bất biến vật lý là khám phá về tự nhiên, định nghĩa trong hệ của ta, hay cả hai cùng lúc?",
      "Khi một tuyệt đối trong phạm vi thất bại ngoài phạm vi, tuyên bố gốc sai, hay chỉ phần mở rộng của nó sai?",
      "Nguyên tắc đạo đức có thể tuyệt đối trong một phạm vi không — và điều kiện, loại trừ của chúng sẽ là gì?",
    ]),
  ]),
 ],
 "related": "12. Tri thức liên quan",
 "relative": "Tương đối", "good": "Tốt", "bad": "Xấu", "good_luck": "May mắn", "bad_luck": "Xui xẻo",
 "wiki_hub": "Hệ tri thức Wiki", "learn_physics": "Học Vật lý",
 "related_core": "Khái niệm cốt lõi: Tương đối · Tốt · Xấu · May mắn · Xui xẻo · Bất biến (dự kiến) · Khách quan (dự kiến) · Chủ quan (dự kiến) · Chân lý (dự kiến).",
 "related_disc": "Lĩnh vực liên quan — Triết học: siêu hình học, nhận thức luận, triết học khoa học. Toán học: tiên đề, chứng minh, bất toàn. Vật lý: bất biến, hằng số, hệ quy chiếu. Khoa học máy tính: tính xác định, đặc tả, kiểm thử. Khoa học đo lường: định nghĩa SI, độ bất định.",
 "references": "13. Tài liệu tham khảo và đọc thêm",
 "discussion": "Tham gia thảo luận", "invite": "Gửi phản ví dụ hoặc sửa nguồn",
 "history": "14. Lịch sử định nghĩa",
 "versions": "Phiên bản 1.0 (2026-12-15): xuất bản lần đầu. Định nghĩa canonical tiếng Việt được giữ nguyên văn ở đầu bài tiếng Việt; tiếng Anh và tiếng Pháp là bản dịch sát nghĩa. Bài thiết lập tính tuyệt đối trong một phạm vi xác định — ổn định khi yếu tố thay đổi được nhận diện, kiểm soát hoặc loại trừ — và phân biệt nó với tuyệt đối vô điều kiện, bất biến vật lý và hằng số đúng theo định nghĩa.",
 "principle": "**Nguyên tắc biên tập CarboEvera.** Không bao giờ tuyên bố “tuyệt đối” mà thiếu phạm vi của nó. Hãy hỏi: tuyệt đối trong ranh giới nào, với điều kiện đã xác định nào, yếu tố nào được kiểm soát hoặc loại trừ? **Nêu phạm vi. Nhận diện yếu tố. Tôn trọng ranh giới. Sửa khi thực tại trả lời.**",
}

FR = {
 "domains": "Domaines de connaissance : Philosophie · Mathématiques · Physique · Informatique · Sciences de la mesure · Religion · Vie quotidienne",
 "status": "Statut épistémique : définition originale CarboEvera (proposée), éclairée par des connaissances philosophiques, scientifiques et religieuses établies — ce n'est pas un fait scientifique établi. Dans cet article, « absolu » signifie d'abord absolu dans un domaine défini ; ce n'est pas automatiquement l'absolu inconditionnel de la métaphysique.",
 "definition": "1. Définition originale",
 "central": "**En termes simples :** une chose est absolue lorsque, dans un domaine clairement délimité, elle reste stable, déterminée ou inchangée — parce que tout facteur capable de la modifier a été identifié et est contrôlé ou exclu. Un calcul mathématique peut donner un résultat absolu dans son système d'axiomes et ses règles. Un programme informatique peut donner un résultat déterminé lorsque son entrée, son état, son environnement et son algorithme sont fixés. Une expérience peut donner un résultat reproductible dans des conditions contrôlées — sans que ce résultat soit pour autant vrai dans toutes les conditions naturelles. **Attention :** il s'agit de l'absolu dans un domaine défini, non de l'absolu inconditionnel de la philosophie, qui serait indépendant de toutes conditions.",
 "sections": [
  ("2. Analyser le concept", [
    ("p", "Cinq éléments décident si une prétention à l'absolu est sérieuse ou seulement un ton assuré :"),
    ("ul", [
      "**Le domaine :** la frontière à l'intérieur de laquelle l'affirmation est faite — quel système, quelle plage d'entrées, quelle période, quelles conditions.",
      "**Les conditions :** les relations et facteurs d'influence qui délimitent le domaine ; ils doivent être nommés, non supposés absents.",
      "**L'invariance :** ce qui exactement reste le même — une valeur, un résultat, la forme d'une loi, une issue — pendant que d'autres choses varient.",
      "**La détermination :** les mêmes conditions produisent-elles toujours le même résultat, sans hasard caché ni entrée manquante.",
      "**Identifier, contrôler, exclure :** le sujet peut reconnaître les facteurs capables de modifier l'objet, les tenir fixes, ou les garder hors du domaine.",
    ]),
    ("p", "L'absolu n'est donc pas l'absence de conditions. C'est la présence de conditions pleinement identifiées. Retirez la frontière, et la même phrase peut devenir relative, incertaine, ou simplement fausse."),
  ]),
  ("3. Absolu dans un domaine, absolu inconditionnel, invariant", [
    ("h3", "3.1. Absolu dans un domaine défini"),
    ("p", "C'est le concept de travail de cet article. Dans la géométrie euclidienne, les angles d'un triangle totalisent 180 degrés — non approximativement, non le plus souvent, mais nécessairement, étant donné les axiomes. Sur une sphère, la même phrase échoue. Le résultat ne s'est pas affaibli lorsque son domaine a été nommé ; il est devenu utilisable, car les autres savent exactement où s'y fier."),
    ("h3", "3.2. L'absolu inconditionnel"),
    ("p", "La philosophie et la théologie emploient aussi « absolu » en un sens plus fort : ce qui existe ou vaut indépendamment de toutes conditions, relations et limites. Un tel absolu inconditionnel existe-t-il, et comment pourrait-il être connu ? C'est une question métaphysique. Cet article ne la tranche pas, et le concept délimité ne doit pas être glissé dans cette prétention plus forte."),
    ("h3", "3.3. Invariants physiques et constantes exactes par définition"),
    ("p", "La physique connaît des invariants : quantités ou lois qui restent les mêmes d'un référentiel à l'autre, comme la vitesse de la lumière dans le vide pour les observateurs inertiels. Le [BIPM](https://www.bipm.org/en/measurement-units/si-base-units) définit les unités SI par des constantes définissantes exactes, de sorte que certaines valeurs sont exactes par définition dans ce système. D'autres constantes, comme la constante de gravitation de Newton, sont mesurées avec incertitude, comme le montrent les tables du [NIST CODATA](https://physics.nist.gov/cuu/Constants/). Exact par définition, invariant dans une théorie, et mesuré avec incertitude sont trois statuts différents ; appeler les trois « absolus » sans distinction crée la confusion."),
  ]),
  ("4. Cinq conditions pour établir l'absolu dans un domaine", [
    ("ul", [
      "**1. Un domaine clairement défini** — la frontière est énoncée avant la conclusion, non inventée après l'apparition d'une exception.",
      "**2. Points de référence et hypothèses explicites** — axiomes, entrées, unités et état initial sont sur la table.",
      "**3. Variables pertinentes identifiées** — les facteurs capables de modifier le résultat ont été cherchés, non simplement pas encore remarqués.",
      "**4. Facteurs contrôlés, pris en compte ou exclus** — chaque facteur de ce type est fixé, mesuré, modélisé, ou gardé hors du domaine.",
      "**5. Un domaine de validité énoncé** — la conclusion porte sa frontière partout où elle est utilisée.",
    ]),
    ("p", "Plus le domaine est étroit et précisément défini, plus la stabilité est facile à établir — et plus il est malhonnête d'étendre la conclusion au-delà de ce domaine."),
  ]),
  ("5. Quand une prétention à l'absolu échoue", [
    ("ul", [
      "**Variables cachées :** le résultat semblait stable seulement parce qu'un facteur d'influence n'avait pas encore été reconnu.",
      "**Extension du domaine :** un résultat établi au laboratoire, sur un marché, ou dans un système d'axiomes est appliqué partout.",
      "**Entrées non fixées :** un programme ou une procédure est dit déterministe alors que son état, son environnement ou ses données varient encore.",
      "**Confondre exactitude et vérité :** une valeur exacte par définition dans un système est traitée comme une découverte sur la nature.",
      "**L'autorité au lieu des conditions :** l'« absolu » est revendiqué à cause de qui l'a dit, non parce que les facteurs ont été identifiés et contrôlés.",
    ]),
  ]),
  ("6. Mathématiques, informatique et expérience", [
    ("p", "En mathématiques, une démonstration est absolue par rapport à ses axiomes et règles d'inférence : quiconque accepte le système doit accepter le résultat. Changez les axiomes, et une autre géométrie ou arithmétique peut suivre. Les résultats d'incomplétude de Gödel ajoutent une prudence pour les systèmes formels suffisamment riches : toutes les vérités du système ne peuvent pas être démontrées en son sein, de sorte que même l'absolu formel a des limites internes. Voir la [Stanford Encyclopedia of Philosophy, « Gödel's Incompleteness Theorems »](https://plato.stanford.edu/entries/goedel-incompleteness/)."),
    ("p", "En informatique, un programme déterministe renvoie la même sortie pour la même entrée, le même état initial et le même environnement. Un programme non déterministe — conditions de course entre fils d'exécution, hasard sans graine, données externes changeantes — peut ne pas le faire. Dire un logiciel « toujours correct » sans fixer ces facteurs, c'est une affirmation de domaine à laquelle le domaine manque."),
    ("p", "En expérience, la reproductibilité dans des conditions contrôlées est une connaissance réelle, mais c'est une connaissance de ces conditions. Un médicament, un matériau ou une variété de culture stable au laboratoire doit encore rencontrer le temps qu'il fait, le sol et le patient au-dehors."),
  ]),
  ("7. Perspectives philosophiques et théologiques", [
    ("p", "Les Formes de Platon étaient conçues comme des réalités stables derrière les apparences changeantes ; la [Stanford Encyclopedia of Philosophy, « Plato »](https://plato.stanford.edu/entries/plato/) présente ce contraste. Newton défendait l'espace et le temps absolus comme cadre du mouvement, tandis que Leibniz argumentait pour un compte rendu relationnel ; le débat est résumé dans la [Stanford Encyclopedia of Philosophy, « Absolute and Relational Theories of Space and Motion »](https://plato.stanford.edu/entries/spacetime-theories/), le cadre de Newton dans l'[article sur les Principia](https://plato.stanford.edu/entries/newton-principia/) et celui de Leibniz dans l'[article sur sa philosophie de la physique](https://plato.stanford.edu/entries/leibniz-physics/). Kant a limité la connaissance humaine aux phénomènes structurés par l'esprit, laissant les choses en soi hors de la cognition directe ; voir la [Stanford Encyclopedia of Philosophy, « Immanuel Kant »](https://plato.stanford.edu/entries/kant/). L'Absolu de Hegel nomme le tout en développement où les vérités partielles trouvent leur place ; voir la [Stanford Encyclopedia of Philosophy, « Georg Wilhelm Friedrich Hegel »](https://plato.stanford.edu/entries/hegel/)."),
    ("p", "En théologie, Dieu est souvent compris comme l'absolu inconditionnel — la source de l'existence indépendante de toutes conditions. C'est une position théologique, présentée ici en ses propres termes ; le concept de travail délimité de cet article ne la prouve ni ne la réfute, et les deux usages ne doivent pas être confondus."),
  ]),
  ("8. Absolu et relatif ensemble", [
    ("table", [["Question", "Relatif", "Absolu (dans un domaine)"],
               ["Stable ou dépendant ?", "Le degré, la valeur ou le sens dépend du sujet, de la référence, des conditions", "Stable, déterminé ou invariant dans le domaine délimité"],
               ["Rôle des conditions", "Facteurs que le sujet ne peut ni identifier, ni contrôler, ni délimiter entièrement", "Facteurs pleinement identifiés, contrôlés ou exclus"],
               ["Contrôle", "Partiel : certaines conditions contrôlées, d'autres non", "Suffisant : les facteurs de changement sont reconnus et tenus"],
               ["Question clé", "Relatif à quoi, pour qui, dans quelles conditions ?", "Absolu dans quel domaine, sous quelles conditions ?"],
               ["Exemple", "La récolte dépend d'un temps que l'agriculteur ne contrôle pas", "Le résultat d'un calcul dans son système d'axiomes"]]),
    ("p", "Les deux concepts coexistent. La récolte de l'agriculteur est relative au temps qu'il fait, tandis que l'arithmétique de la facture de semences est absolue dans ses règles. Une mesure peut être invariante pendant que son sens pour un sujet est relatif. La maturité n'est pas de choisir un mot pour toujours ; c'est de savoir quel mot convient à quelle couche, et d'énoncer le domaine dans les deux cas."),
  ]),
  ("9. Fondement pour le bien, le mal, la chance et la malchance", [
    ("p", "Le bien et le mal évaluent dans des contextes ; la chance et la malchance évaluent des résultats réels façonnés en partie par des facteurs hors du contrôle du sujet. L'absolu et le relatif fournissent le cadre : ils demandent quelles conditions sont fixées et identifiées, et lesquelles restent hors de contrôle. Un résultat entièrement déterminé dans un domaine fermé laisse peu de place à la chance ; un résultat exposé à des conditions incontrôlées est exactement là où le langage de la chance devient significatif. Aucune évaluation ne devient absolue du seul fait d'être fortement ressentie."),
  ]),
  ("10. Exemples et contre-exemples", [
    ("ul", [
      "**Exemple :** 2 + 2 = 4 dans l'arithmétique standard — absolu dans ce système, chaque fois, pour quiconque utilise ses règles.",
      "**Exemple :** un thermomètre scellé et étalonné, dans un bain contrôlé, répète sa lecture — déterminé dans ces conditions.",
      "**Contre-exemple :** « cette variété rend toujours bien » après une saison de laboratoire — les variables cachées (sol, temps, ravageurs) n'ont jamais été identifiées, donc l'absolu n'a jamais été établi.",
      "**Contre-exemple :** un programme qui « n'échoue jamais » jusqu'à ce que son fichier d'entrée change de format — le domaine était l'ancien format, non énoncé.",
    ]),
  ]),
  ("11. Questions ouvertes", [
    ("ul", [
      "Un absolu inconditionnel existe-t-il, ou tout absolu que nous pouvons établir a-t-il un domaine ?",
      "À quel point l'identification des facteurs doit-elle être complète pour que « pleinement identifiés » soit honnête plutôt qu'espéré ?",
      "Les invariants physiques sont-ils des découvertes sur la nature, des définitions dans nos systèmes, ou les deux à la fois ?",
      "Quand un absolu délimité échoue hors de son domaine, l'affirmation originale était-elle fausse, ou seulement son extension ?",
      "Des principes moraux peuvent-ils être absolus dans un domaine — et quelles seraient leurs conditions et exclusions ?",
    ]),
  ]),
 ],
 "related": "12. Connaissances liées",
 "relative": "Relatif", "good": "Le bien", "bad": "Le mal", "good_luck": "La chance", "bad_luck": "La malchance",
 "wiki_hub": "Système de connaissances Wiki", "learn_physics": "Apprendre la physique",
 "related_core": "Concepts centraux : Relatif · Le bien · Le mal · La chance · La malchance · Invariant (prévu) · Objectivité (prévue) · Subjectivité (prévue) · Vérité (prévue).",
 "related_disc": "Disciplines liées — Philosophie : métaphysique, épistémologie, philosophie des sciences. Mathématiques : axiomes, démonstration, incomplétude. Physique : invariants, constantes, référentiels. Informatique : déterminisme, spécification, tests. Sciences de la mesure : définitions SI, incertitude.",
 "references": "13. Références et lectures complémentaires",
 "discussion": "Participer à la discussion", "invite": "Envoyer un contre-exemple ou une correction de source",
 "history": "14. Historique de la définition",
 "versions": "Version 1.0 (2026-12-15) : première publication. La définition canonique vietnamienne est conservée mot pour mot en tête de l'article vietnamien ; l'anglais et le français sont des traductions fidèles. L'article établit l'absolu dans un domaine défini — stabilité lorsque les facteurs de changement sont identifiés, contrôlés ou exclus — et le distingue de l'absolu inconditionnel, des invariants physiques et des constantes exactes par définition.",
 "principle": "**Principe éditorial CarboEvera.** Ne revendiquez jamais l'« absolu » sans son domaine. Demandez : absolu dans quelle frontière, sous quelles conditions identifiées, avec quels facteurs contrôlés ou exclus ? **Énoncez le domaine. Identifiez les facteurs. Respectez la frontière. Révisez quand la réalité répond.**",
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
