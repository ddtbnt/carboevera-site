"""Public V1.2 Reality entry for the shared Wiki reader.

Canonical concept CE-CON-000007 (CE-CON-000001 already belongs to
Good Luck, so Reality keeps 000007). V1.2, supplied by Thọ 2026-12-16,
upgrades the original definition and makes the Law of Motion and
Transformation of Reality the through-line. Epistemic status: proposed
CarboEvera definition and foundational law, open to critique — a
general philosophical framework, not a specialized scientific law
proven by experiment. The canonical Vietnamese definition and law are
kept verbatim; English and French preserve all of their elements.
"""
import re
from html import escape

from wiki_article import heading as _heading, paragraphs, terminology_table, toc

VERSION = "1.2"
DEFINITION = {
    "en": "Reality is the totality of what truly exists and what truly takes place, including entities, properties, states, events and processes, together with the relationships, interactions and mutual influences among them.",
    "vi": "Hiện thực là toàn bộ những gì thực sự tồn tại và những gì thực sự diễn ra, bao gồm các thực thể, thuộc tính, trạng thái, sự kiện và quá trình, cùng những mối quan hệ, sự tương tác và tác động qua lại giữa chúng.",
    "fr": "La réalité est l'ensemble de ce qui existe véritablement et de ce qui se produit véritablement, comprenant les entités, les propriétés, les états, les événements et les processus, ainsi que les relations, les interactions et les influences mutuelles entre eux.",
}
LAW = {
    "en": "Reality is always in motion and changing within specific conditions of existence. Entities, properties, states, processes and environments can interact, influence and transform one another. These changes can lead to the maintenance, alteration or ending of existing states and structures, while also forming new states, structures or modes of existence.",
    "vi": "Hiện thực luôn vận động và biến đổi trong những điều kiện tồn tại cụ thể. Các thực thể, thuộc tính, trạng thái, quá trình và môi trường có thể tương tác, tác động và làm biến đổi lẫn nhau. Những biến đổi này có thể dẫn đến sự duy trì, thay đổi hoặc chấm dứt trạng thái và cấu trúc hiện hữu, đồng thời hình thành những trạng thái, cấu trúc hoặc phương thức tồn tại mới.",
    "fr": "La réalité est toujours en mouvement et en transformation dans des conditions d'existence déterminées. Les entités, les propriétés, les états, les processus et les environnements peuvent interagir, s'influencer et se transformer mutuellement. Ces changements peuvent conduire au maintien, à la modification ou à la fin des états et des structures existants, tout en formant de nouveaux états, de nouvelles structures ou de nouveaux modes d'existence.",
}

SOURCES = [
    ("Stanford Encyclopedia of Philosophy, “Realism”", "https://plato.stanford.edu/entries/realism/"),
    ("Stanford Encyclopedia of Philosophy, “Scientific Realism”", "https://plato.stanford.edu/entries/scientific-realism/"),
    ("Stanford Encyclopedia of Philosophy, “Structural Realism”", "https://plato.stanford.edu/entries/structural-realism/"),
    ("Stanford Encyclopedia of Philosophy, “Idealism”", "https://plato.stanford.edu/entries/idealism/"),
    ("Stanford Encyclopedia of Philosophy, “Kant's Transcendental Idealism”", "https://plato.stanford.edu/entries/kant-transcendental-idealism/"),
    ("Stanford Encyclopedia of Philosophy, “Aristotle's Metaphysics”", "https://plato.stanford.edu/entries/aristotle-metaphysics/"),
    ("Stanford Encyclopedia of Philosophy, “Spinoza”", "https://plato.stanford.edu/entries/spinoza/"),
    ("Stanford Encyclopedia of Philosophy, “Madhyamaka”", "https://plato.stanford.edu/entries/madhyamaka/"),
    ("Stanford Encyclopedia of Philosophy, “Daoism”", "https://plato.stanford.edu/entries/daoism/"),
    ("Stanford Encyclopedia of Philosophy, “Śaṅkara”", "https://plato.stanford.edu/entries/shankara/"),
    ("Stanford Encyclopedia of Philosophy, “Creation and Conservation”", "https://plato.stanford.edu/entries/creation-conservation/"),
    ("NASA, “Overview of the Universe”", "https://science.nasa.gov/universe/overview/"),
    ("NASA, “Dark Energy”", "https://science.nasa.gov/dark-energy/"),
    ("NASA, “The Universe's Building Blocks”", "https://science.nasa.gov/universe/overview/building-blocks/"),
    ("DESI — Dark Energy Spectroscopic Instrument", "https://www.desi.lbl.gov/"),
    ("Berkeley Lab, “New DESI Results Strengthen Hints That Dark Energy May Evolve” (2025)", "https://newscenter.lbl.gov/2025/03/19/new-desi-results-strengthen-hints-that-dark-energy-may-evolve/"),
]

VI = {
 "domains": "Lĩnh vực: Triết học · Bản thể luận · Nhận thức luận · Vật lý · Hóa học · Sinh học · Tâm lý học · Khoa học xã hội · Tôn giáo học",
 "status": "Trạng thái nhận thức: định nghĩa gốc và quy luật nền tảng do CarboEvera đề xuất — chờ phản biện. Đây là khung khái quát triết học, không phải một định luật khoa học chuyên ngành đã được chứng minh bằng thực nghiệm. Không mặc định mọi dạng tồn tại đều có cùng phương thức hoặc cơ chế vận động.",
 "definition": "1. Định nghĩa gốc CarboEvera",
 "law_label": "Quy luật nền tảng của Hiện thực — QUY LUẬT VẬN ĐỘNG VÀ CHUYỂN HÓA CỦA HIỆN THỰC (Law of Motion and Transformation of Reality):",
 "central": "Hiện thực không chỉ bao gồm những sự vật có thể quan sát trực tiếp bằng giác quan, mà còn bao gồm những gì không thể nhận biết trực tiếp nhưng thực sự tồn tại hoặc diễn ra, có thể được nghiên cứu thông qua dấu hiệu, bằng chứng, suy luận, quan sát và thực nghiệm phù hợp. Hiện thực không đồng nhất với những gì một chủ thể nhận biết, cảm nhận, tin tưởng, tưởng tượng hay mô tả về nó: nhận thức và mô hình của con người có thể đúng, sai, chưa đầy đủ hoặc cần được điều chỉnh. **Một sự vật không cần được nhận biết mới tồn tại. Một sự kiện không cần có người chứng kiến mới thực sự xảy ra.** Quy luật này là nguyên lý khái quát xuyên suốt cách CarboEvera tiếp cận hiện thực; nó không giả định mọi sự vật đều biến đổi theo cùng một trình tự, cùng một tốc độ hoặc cùng một cơ chế. Một hệ thống có thể duy trì trạng thái tương đối ổn định trong những điều kiện nhất định; một hệ thống khác có thể biến đổi nhanh chóng, mất ổn định, tái cấu trúc hoặc chấm dứt phương thức tồn tại trước đó. Vận động không nhất thiết đồng nghĩa với tiến bộ; biến đổi không nhất thiết dẫn đến trạng thái tốt hơn; chuyển hóa không nhất thiết xóa bỏ hoàn toàn mọi thành phần của trạng thái trước. Định nghĩa và quy luật trả lời hai câu hỏi khác nhau: định nghĩa xác lập phạm vi của hiện thực — toàn bộ những gì thực sự tồn tại và diễn ra; quy luật khái quát đặc tính vận động, biến đổi và hình thành những trạng thái tồn tại khác nhau của phạm vi đó. Đây là hai nền tảng không thể thay thế lẫn nhau trong hệ thống tư tưởng CarboEvera.",
 "caption": "Hiện thực — Reality. Vũ trụ vẫn luôn ở đó, rực rỡ và tồn tại, dù có ai đang nhìn ngắm hay không.",
 "alt": "Carbo, Nitro, Oxy, Byte và Mẹ Hydra ngắm bầu trời sao, hành tinh và thiên hà từ đài quan sát",
 "sections": [
  ('2. Cấu trúc và các thành phần của Hiện thực',
   [('p',
     'Hiện thực không phải tập hợp những sự vật tồn tại riêng rẽ, không liên quan đến nhau. Những gì '
     'tồn tại có thể mang thuộc tính, biểu hiện trạng thái, tham gia các mối quan hệ, chịu tác động '
     'của điều kiện và trải qua những sự kiện hoặc quá trình.'),
    ('p',
     'Để nghiên cứu hiện thực, CarboEvera sử dụng một hệ thống khái niệm giúp nhận diện các phương '
     'diện cơ bản sau:'),
    ('h3', 'Thực thể (Entity)'),
    ('p',
     'Thực thể là cái tồn tại có thể xác định hoặc phân biệt trong một phạm vi nghiên cứu nhất '
     'định.'),
    ('p', 'Ví dụ: ngôi sao, hành tinh, nguyên tử, tế bào, sinh vật, con người và tổ chức.'),
    ('p',
     'Không phải mọi sự kiện, quá trình hoặc mối quan hệ đều là một thực thể độc lập. Việc xác định '
     'một thực thể còn phụ thuộc vào phạm vi và mục tiêu nghiên cứu.'),
    ('h3', 'Thuộc tính (Property)'),
    ('p',
     'Thuộc tính là đặc điểm dùng để mô tả, nhận diện hoặc phân biệt một thực thể hay hệ thống.'),
    ('p', 'Ví dụ: khối lượng, điện tích, nhiệt độ, độ bền, màu sắc và khả năng phản ứng.'),
    ('p',
     'Thuộc tính có thể được biểu hiện hoặc đo lường khác nhau tùy theo điều kiện tồn tại và phương '
     'pháp quan sát.'),
    ('h3', 'Trạng thái (State)'),
    ('p',
     'Trạng thái là tình trạng của một thực thể hoặc hệ thống tại một thời điểm và trong những điều '
     'kiện xác định.'),
    ('p',
     'Ví dụ: nước ở thể rắn, lỏng hoặc khí; một ngôi sao ở một giai đoạn tiến hóa; một hệ sinh thái '
     'trong trạng thái cân bằng động.'),
    ('h3', 'Sự kiện (Event)'),
    ('p', 'Sự kiện là điều thực sự xảy ra trong hiện thực.'),
    ('p', 'Ví dụ: va chạm thiên thể, động đất, phản ứng hóa học hoặc một quyết định được ban hành.'),
    ('p',
     'Một sự kiện có thể là kết quả của những điều kiện và quá trình trước đó, đồng thời trở thành '
     'điều kiện cho những diễn biến tiếp theo.'),
    ('h3', 'Quá trình (Process)'),
    ('p',
     'Quá trình là chuỗi diễn biến hoặc biến đổi diễn ra trong một khoảng thời gian, trong những '
     'điều kiện và quan hệ nhất định.'),
    ('p', 'Ví dụ: hình thành sao, tiến hóa sinh học, phát triển tổ chức và hình thành nhận thức.'),
    ('h3', 'Mối quan hệ (Relation)'),
    ('p', 'Mối quan hệ là sự liên hệ giữa các thực thể, trạng thái, sự kiện hoặc quá trình.'),
    ('p',
     'Ví dụ: quan hệ hấp dẫn giữa các thiên thể, quan hệ sinh thái giữa các loài và quan hệ xã hội '
     'giữa con người.'),
    ('p',
     'Không phải mọi mối quan hệ đều tạo ra tác động trực tiếp hoặc có thể đo lường ngay lập tức.'),
    ('h3', 'Tương tác (Interaction)'),
    ('p',
     'Tương tác là quá trình các thành phần tác động đến nhau thông qua một hoặc nhiều cơ chế, có '
     'thể làm thay đổi trạng thái, thuộc tính, chuyển động hoặc cấu trúc của chúng.'),
    ('p',
     'Tương tác là một dạng biểu hiện cụ thể của quan hệ, nhưng không nên đồng nhất hai khái niệm '
     'này.'),
    ('h3', 'Điều kiện tồn tại (Condition)'),
    ('p',
     'Điều kiện tồn tại là tập hợp những yếu tố và hoàn cảnh cần thiết hoặc có ảnh hưởng đến sự hình '
     'thành, duy trì và biến đổi của một thực thể hay hệ thống.'),
    ('p', 'Có thể xem xét các nhóm điều kiện:'),
    ('ul',
     ['Điều kiện nội tại: cấu trúc, thành phần, thuộc tính và trạng thái.',
      'Điều kiện bên ngoài: môi trường, nhiệt độ, áp suất và nguồn năng lượng.',
      'Điều kiện quan hệ: liên hệ, tương tác và tác động từ những thành phần khác.',
      'Điều kiện giới hạn: giới hạn cấu trúc, năng lượng, khả năng chịu đựng và điều kiện hoạt '
      'động.']),
    ('p',
     'Không phải mọi điều kiện đều là đại lượng định lượng. Cần phân biệt đại lượng có thể đo lường '
     'với cấu trúc, tính chất và cơ chế mang tính định tính.'),
    ('p',
     'Các thành phần trên không phải những bộ phận độc lập tuyệt đối, cũng không tạo thành một chuỗi '
     'nhân quả bắt buộc. Chúng là những phương diện có thể được sử dụng để mô tả và nghiên cứu hiện '
     'thực một cách có hệ thống.')]),
  ('3. Hiện thực không đồng nhất với nhận thức',
   [('p',
     'Một trong những nguyên tắc quan trọng nhất của CarboEvera là phân biệt hiện thực với hiểu biết '
     'của con người về hiện thực.'),
    ('p',
     'Hiện thực không phụ thuộc vào việc con người đã nhận biết đầy đủ về nó hay chưa. Một ngôi sao '
     'có thể hình thành và phát sáng trước khi con người xuất hiện. Cấu trúc bên trong Trái Đất đã '
     'tồn tại trước khi địa chất học phát triển.'),
    ('p',
     'Nhận thức của con người là một quá trình diễn ra trong hiện thực, thông qua tiếp nhận thông '
     'tin, trải nghiệm, học tập, suy luận, tương tác và kiểm chứng.'),
    ('h3', 'Phân biệt các khái niệm'),
    ('ul',
     ['Tiếp nhận: Tiếp nhận kích thích, tín hiệu hoặc thông tin từ môi trường và các nguồn khác.',
      'Cảm giác: Trải nghiệm cảm tính về những tác động nhất định.',
      'Tri giác: Quá trình tổ chức và diễn giải thông tin cảm giác thành hình ảnh hoặc trải nghiệm '
      'có ý nghĩa.',
      'Nhận thức (Cognition): Quá trình hình thành, xử lý và điều chỉnh hiểu biết thông qua trải '
      'nghiệm, học tập, suy luận và các hoạt động trí tuệ.',
      'Tri thức (Knowledge): Những hiểu biết được tích lũy, hệ thống hóa và kiểm chứng ở những mức '
      'độ khác nhau.',
      'Mô hình (Model): Cách biểu diễn có chọn lọc một phần hiện thực nhằm mô tả, giải thích, nghiên '
      'cứu hoặc dự đoán.']),
    ('p',
     'Những khái niệm này có liên quan nhưng không đồng nghĩa. Nhận thức là quá trình; tri thức là '
     'kết quả được tích lũy; mô hình là một công cụ biểu diễn và nghiên cứu.'),
    ('h3', 'Vị trí của Hiện thực trong hệ thống tư tưởng CarboEvera'),
    ('p',
     'Bài viết về Hiện thực là điểm khởi đầu của một hệ thống tư duy rộng hơn. Để hiểu thế giới, con '
     'người cần phân biệt ba phương diện: hiện thực được nghiên cứu, cách con người hình thành hiểu '
     'biết về nó và những công cụ được sử dụng để phân tích nó.'),
    ('p', 'CarboEvera tổ chức hệ thống này thành ba tầng có quan hệ với nhau:'),
    ('h3', 'I. Nền tảng bản thể luận — nghiên cứu cái tồn tại'),
    ('p', 'Hiện thực → Tồn tại → Thực thể → Chủ thể → Đối tượng → Mối quan hệ'),
    ('p', 'Tầng này giúp làm rõ:'),
    ('ul',
     ['Hiện thực là gì?',
      'Cái gì tồn tại và tồn tại theo những phương thức nào?',
      'Thực thể là gì?',
      'Chủ thể và đối tượng được xác định như thế nào trong một quan hệ?',
      'Các thực thể và thành phần liên hệ với nhau ra sao?']),
    ('p', 'Đây là nền tảng để xác định đối tượng nghiên cứu và phạm vi của những gì cần tìm hiểu.'),
    ('h3', 'II. Nền tảng nhận thức luận và phương pháp luận — nghiên cứu cách hình thành tri thức'),
    ('p', 'Nhận thức → Khái niệm → Định nghĩa → Phân loại → Mô hình'),
    ('p',
     'Tầng này tập trung vào cách chủ thể tiếp nhận, xử lý và kiểm chứng thông tin để hình thành '
     'hiểu biết:'),
    ('ul',
     ['Nhận thức giúp chủ thể hình thành hiểu biết về đối tượng.',
      'Khái niệm giúp nhận diện và khái quát những đặc điểm chung hoặc bản chất được xác định.',
      'Định nghĩa làm rõ nội hàm và phạm vi của một khái niệm.',
      'Phân loại giúp sắp xếp các đối tượng thành nhóm theo tiêu chí xác định.',
      'Mô hình giúp biểu diễn có chọn lọc cấu trúc, quan hệ hoặc cơ chế của hiện thực.']),
    ('p',
     'Đây là hệ thống công cụ tư duy và phương pháp giúp con người tổ chức tri thức. Chúng không '
     'phải những thành phần cấu tạo nên hiện thực khách quan.'),
    ('h3', 'III. Các phương diện phân tích hiện thực — nghiên cứu hiện thực từ nhiều góc độ'),
    ('p',
     'Sau khi xác định đối tượng, hình thành khái niệm, làm rõ định nghĩa, tổ chức phân loại và xây '
     'dựng mô hình, chủ thể có thể lựa chọn những phương diện phù hợp để phân tích hiện thực.'),
    ('p', 'Các phương diện có thể bao gồm:'),
    ('ul',
     ['Cấu trúc và thành phần.',
      'Thuộc tính và trạng thái.',
      'Điều kiện và môi trường.',
      'Nguồn lực và giới hạn.',
      'Quan hệ và tương tác.',
      'Vận động và biến đổi.',
      'Thích nghi và phát triển.',
      'Năng lực và khả năng duy trì.',
      'Kết quả và hệ quả.']),
    ('p',
     'Đây không phải danh sách những bộ phận độc lập cấu thành hiện thực. Chúng là các góc độ phân '
     'tích được lựa chọn tùy theo đối tượng, mục tiêu và lĩnh vực nghiên cứu.'),
    ('h3', 'Quan hệ giữa ba tầng'),
    ('p', 'Ba tầng trên thể hiện cách một hệ thống tri thức được tổ chức:'),
    ('p',
     'Xác định cái tồn tại → Hình thành hiểu biết về cái tồn tại → Phân tích và nghiên cứu cái tồn '
     'tại.'),
    ('p',
     'Tuy nhiên, đây không phải ba giai đoạn nhân quả bắt buộc mà mọi hoạt động nhận thức đều phải '
     'đi qua theo một chiều duy nhất. Trong thực tế, con người thường xuyên quay lại điều chỉnh khái '
     'niệm, định nghĩa, phân loại và mô hình khi phát hiện bằng chứng mới.'),
    ('p',
     'Hiện thực là đối tượng được nghiên cứu; nhận thức là quá trình chủ thể tìm hiểu hiện thực; còn '
     'khái niệm, định nghĩa, phân loại và mô hình là những công cụ giúp tổ chức và phát triển hiểu '
     'biết.'),
    ('p',
     'Mục tiêu không phải xây dựng một hệ thống tư duy để áp đặt lên hiện thực, mà là phát triển '
     'những công cụ giúp con người hiểu hiện thực chính xác hơn, suy nghĩ có hệ thống hơn và hành '
     'động có trách nhiệm hơn.')]),
  ('4. Hiện thực khách quan và trải nghiệm chủ quan',
   [('h3', 'Hiện thực khách quan (Objective Reality)'),
    ('p',
     'Hiện thực khách quan là những gì tồn tại hoặc diễn ra không phụ thuộc vào việc một chủ thể cụ '
     'thể có nhận biết, quan sát hay tin tưởng về chúng hay không.'),
    ('p',
     'Ví dụ: một ngôi sao phát sáng dù không có con người quan sát; một trận động đất vẫn xảy ra dù '
     'không có người chứng kiến.'),
    ('p',
     'Tính khách quan không có nghĩa con người tiếp cận hiện thực mà không thông qua giác quan, công '
     'cụ, phương pháp và hoạt động nhận thức.'),
    ('h3', 'Trải nghiệm chủ quan (Subjective Experience)'),
    ('p',
     'Trải nghiệm chủ quan là những trạng thái trải nghiệm gắn với một chủ thể, chẳng hạn cảm giác '
     'đau, nỗi sợ, niềm vui, ký ức hoặc cảm nhận về thời gian.'),
    ('p',
     'Việc một trải nghiệm phụ thuộc vào chủ thể không có nghĩa nó không có thật. Một trải nghiệm có '
     'thể là một sự kiện thực sự trong đời sống của chủ thể, dù cách diễn giải về nguyên nhân hoặc ý '
     'nghĩa của nó có thể khác nhau.'),
    ('p', 'Cần phân biệt:'),
    ('ul',
     ['Trải nghiệm thực sự xảy ra.',
      'Cách chủ thể cảm nhận và diễn giải trải nghiệm.',
      'Nhận định của chủ thể về nguyên nhân và ý nghĩa của trải nghiệm.']),
    ('p',
     'Một hiện tượng có thể được nghiên cứu dưới nhiều góc độ. Chẳng hạn, một cơn bão có thể được '
     'nghiên cứu qua khí tượng học, vật lý, sinh thái học, kinh tế học, tâm lý học và khoa học xã '
     'hội.'),
    ('p',
     'Các góc nhìn này không nhất thiết phủ định nhau, bởi chúng có thể tập trung vào những phương '
     'diện khác nhau của cùng một hiện thực.')]),
  ("5. Hiện thực dưới góc nhìn các trường phái triết học", [
    ("p", "CarboEvera không mặc định một trường phái triết học có thể đại diện đầy đủ cho mọi phương diện của hiện thực; việc đối chiếu nhằm nhận diện đóng góp, phạm vi giải thích và giới hạn của từng quan điểm. **Plato** phân biệt thế giới cảm giác luôn biến đổi với thế giới Ý niệm ổn định, nền tảng hơn — đóng góp là đặt vấn đề khác biệt giữa cái được cảm nhận và nguyên lý dùng để hiểu nó; giới hạn: không thể chuyển học thuyết Ý niệm thành kết luận khoa học về một thế giới vật lý độc lập mà chưa có bằng chứng. **Aristotle** nghiên cứu tồn tại qua thực thể, thuộc tính, lượng, chất, quan hệ, tiềm thể và hiện thể — hệ thống khái niệm quan trọng để phân tích sự vật, đặc tính và quá trình biến đổi. **Descartes** phân biệt thực thể tư duy và thực thể quảng tính, làm rõ vấn đề trải nghiệm chủ quan và thế giới vật chất. **Spinoza** phát triển nhất nguyên luận, xem Thượng đế hay Tự nhiên là thực thể duy nhất, đặt vấn đề tính thống nhất của tồn tại. **Berkeley** gắn tồn tại của đối tượng cảm giác với tri giác và sự bảo đảm của Thượng đế — lập trường siêu hình và thần học, không phải kết luận thực nghiệm. **Kant** phân biệt thế giới như nó xuất hiện trong kinh nghiệm với vật tự thân: nhận thức không phải bản sao không trung gian của thế giới, nhưng không nên diễn giải thành thế giới bên ngoài không tồn tại."),
    ("p", "**Marx và Engels** nhấn mạnh tính vật chất, vận động, quan hệ và biến đổi của thế giới tự nhiên và xã hội; phép biện chứng duy vật khái quát những phương diện như chuyển hóa giữa lượng và chất, quan hệ giữa các mặt đối lập, phủ định của phủ định. CarboEvera ghi nhận giá trị lịch sử và triết học của những khái quát này nhưng không mặc định chúng là ba giai đoạn bắt buộc của mọi quá trình; trong hệ thống CarboEvera, chúng được nghiên cứu như những cách khái quát các cơ chế và dạng thức biến đổi cụ thể, đặt dưới quy luật nền tảng về vận động và chuyển hóa của hiện thực. **Hiện thực luận khoa học** cho rằng thế giới khoa học nghiên cứu tồn tại độc lập với niềm tin của chúng ta và các lý thuyết khoa học có thể cung cấp hiểu biết gần đúng về thế giới đó; **hiện thực luận cấu trúc** nhấn mạnh vai trò của cấu trúc và quan hệ — những hướng tiếp cận có giá trị khi nghiên cứu thực thể không quan sát trực tiếp được, cấu trúc và quan hệ của chúng qua bằng chứng và mô hình. Xem [Stanford Encyclopedia of Philosophy, “Scientific Realism”](https://plato.stanford.edu/entries/scientific-realism/) và [“Structural Realism”](https://plato.stanford.edu/entries/structural-realism/)."),
  ]),
  ("6. Hiện thực dưới góc nhìn các tôn giáo và truyền thống tư tưởng", [
    ("p", "Việc đối chiếu các truyền thống tư tưởng cần phân biệt rõ luận điểm triết học, niềm tin thần học và kết luận khoa học. **Phật giáo**: Duyên khởi nhấn mạnh các hiện tượng sinh khởi và tồn tại trong sự phụ thuộc vào nguyên nhân, điều kiện và mối liên hệ; Tính không trong triết học Trung quán không có nghĩa là không có gì tồn tại, mà nhấn mạnh các pháp không có tự tính độc lập, bất biến — cái cây thực sự tồn tại, sinh trưởng, chịu tác động của môi trường, đồng thời phụ thuộc hạt giống, đất, nước, ánh sáng và nhiều điều kiện khác. Không đồng nhất Duyên khởi hay Tính không với một định luật vật lý hoặc lý thuyết lượng tử. **Đạo giáo** nghiên cứu Đạo như nguyên lý hoặc con đường để hiểu sự hình thành và biến đổi của vạn vật; Tự nhiên (zìrán) nhấn mạnh tính tự phát, tự vận hành và không cưỡng ép — không diễn giải Đạo thành một thực thể vật lý hoặc lực khoa học đã được xác định. **Hindu giáo**: Advaita Vedānta xem Brahman là thực tại tối hậu, Atman và Brahman đồng nhất ở cấp độ tối hậu; Samkhya phân biệt Prakriti và Purusha như hai nguyên lý nền tảng — không gộp mọi trường phái Hindu giáo vào một quan niệm duy nhất về hiện thực."),
    ("p", "**Do Thái giáo, Kitô giáo và Hồi giáo** có những truyền thống thần học về sáng tạo và sự duy trì thế giới bởi Thượng đế; những quan niệm này thuộc phạm vi thần học và siêu hình học, cần trình bày đúng trong hệ thống niềm tin tương ứng, không tự động coi là kết luận khoa học thực nghiệm. **Nho giáo** quan tâm đến Thiên, Đạo, Nhân, Lễ và các quan hệ đạo đức trong đời sống xã hội — đóng góp quan trọng là mở rộng việc nghiên cứu hiện thực sang phương diện con người, thiết chế, văn hóa, trách nhiệm và trật tự xã hội. Xem [“Madhyamaka”](https://plato.stanford.edu/entries/madhyamaka/), [“Daoism”](https://plato.stanford.edu/entries/daoism/) và [“Creation and Conservation”](https://plato.stanford.edu/entries/creation-conservation/)."),
  ]),
  ("7. Hiện thực dưới góc nhìn khoa học hiện đại", [
    ("p", "Khoa học hiện đại nghiên cứu hiện thực bằng các phương pháp chuyên ngành, mỗi phương pháp có phạm vi, giả định và giới hạn riêng. **Vũ trụ học**: mô hình hiện nay mô tả vũ trụ đang giãn nở, tuổi ước tính khoảng 13,8 tỷ năm; mô hình Big Bang mô tả sự tiến hóa của vũ trụ từ trạng thái rất nóng và đậm đặc, không nên diễn giải đơn giản đây là bằng chứng toàn bộ hiện thực được tạo ra từ hư vô tuyệt đối tại một thời điểm đã xác định. Những vấn đề còn nghiên cứu: giai đoạn sớm nhất của vũ trụ, lạm phát vũ trụ, vật chất tối, năng lượng tối, bản chất của không-thời gian. **Vật lý** nghiên cứu vật chất, trường, năng lượng, chuyển động, tương tác và cấu trúc không-thời gian; các lý thuyết hiện đại mô tả nhiều dạng vận động và biến đổi với những cơ chế khác nhau — không đồng nhất vật chất với toàn bộ hiện thực, năng lượng với vật chất thông thường, hay hiện tượng lượng tử với những diễn giải huyền bí không có bằng chứng. **Hóa học** nghiên cứu thành phần, cấu trúc, tính chất và sự biến đổi của các chất: phản ứng hóa học có thể thay đổi cấu trúc liên kết giữa các nguyên tử, tạo ra chất mới trong khi các nguyên tử được bảo toàn theo những nguyên tắc thích hợp — một dạng chuyển hóa có cơ chế chuyên biệt, không phải mô hình bắt buộc của mọi sự biến đổi."),
    ("p", "**Vật lý hạt nhân**: hạt nhân nguyên tử có thể biến đổi qua hấp thụ hạt, phân rã phóng xạ, phân hạch hoặc nhiệt hạch — ví dụ ¹²C + ¹n → ¹³C + γ, hạt nhân carbon-12 hấp thụ một neutron tạo thành carbon-13 và phát ra photon gamma, cho thấy thay đổi cấu trúc hạt nhân có thể hình thành một đồng vị khác của cùng nguyên tố. Các phản ứng hạt nhân phụ thuộc loại hạt nhân, trạng thái, năng lượng, kênh phản ứng và xác suất xảy ra; không thể giản lược tất cả thành một ngưỡng lượng duy nhất. **Sinh học** nghiên cứu sự sống từ cấp độ phân tử, tế bào, sinh vật, quần thể đến hệ sinh thái; sinh vật hình thành, duy trì, thích nghi, sinh sản và chấm dứt sự sống trong những điều kiện cụ thể, và tiến hóa sinh học không phải quá trình có mục tiêu định trước hay luôn hướng đến sự hoàn thiện. **Tâm lý học và khoa học nhận thức** nghiên cứu cảm giác, tri giác, trí nhớ, cảm xúc, học tập, ngôn ngữ và quyết định; trải nghiệm chủ quan là đối tượng nghiên cứu thực sự, dù cơ chế và bản chất của ý thức vẫn còn nhiều vấn đề chưa được giải quyết hoàn toàn. **Khoa học xã hội** nghiên cứu quyền lực, thiết chế, luật pháp, tiền tệ, ngôn ngữ, văn hóa và quan hệ xã hội — nhiều hiện tượng không tồn tại độc lập với hoạt động của con người, nhưng khi được hình thành, chúng tạo ra tác động thực tế đối với cá nhân và cộng đồng. Xem [NASA, “Overview of the Universe”](https://science.nasa.gov/universe/overview/) và [Berkeley Lab về DESI 2025](https://newscenter.lbl.gov/2025/03/19/new-desi-results-strengthen-hints-that-dark-energy-may-evolve/)."),
  ]),
  ("8. Hiện thực tự nhiên và hiện thực xã hội", [
    ("p", "**Hiện thực tự nhiên** bao gồm các thực thể, quá trình và hiện tượng tồn tại trong tự nhiên, không phụ thuộc vào việc con người tạo ra hay công nhận chúng: ngọn núi, đại dương, hành tinh, khí hậu, quá trình địa chất và tiến hóa sinh học. **Hiện thực xã hội** bao gồm các quan hệ, thiết chế, quy ước, giá trị, vai trò và hoạt động được hình thành trong đời sống cộng đồng: tiền tệ, biên giới quốc gia, pháp luật, tổ chức, ngôn ngữ và hệ thống giáo dục. Một tờ tiền không có giá trị kinh tế chỉ vì chất liệu giấy hoặc polymer — giá trị của nó gắn với hệ thống quy ước, niềm tin, luật pháp và hoạt động kinh tế; một tổ chức không chỉ là tập hợp các cá nhân mà còn bao gồm vai trò, quyền hạn, trách nhiệm, quy trình và quan hệ phối hợp. Con người là một phần của tự nhiên nhưng đồng thời tạo ra và duy trì nhiều cấu trúc xã hội: hoạt động xã hội chịu những điều kiện tự nhiên và sinh học nhất định, ngược lại có thể làm biến đổi môi trường tự nhiên. Do đó, không nên nghiên cứu hiện thực tự nhiên và xã hội như hai thế giới hoàn toàn tách biệt."),
  ]),
  ("9. Quy luật vận động và chuyển hóa của Hiện thực", [
    ("p", "Đây là nội dung trung tâm trong cách CarboEvera khái quát hiện thực. Hiện thực không phải một tập hợp những sự vật bất động, tách rời và tồn tại ngoài mọi điều kiện: các thực thể và hệ thống tồn tại trong những điều kiện nhất định, có thuộc tính, trạng thái và mối quan hệ nhất định; chúng có thể tương tác, chịu tác động, duy trì trạng thái hoặc trải qua những biến đổi khác nhau. Những biến đổi này có thể làm thay đổi thuộc tính, trạng thái, cấu trúc, quan hệ hoặc phương thức tồn tại của hệ thống; trong những điều kiện thích hợp, một trạng thái có thể được duy trì, một trạng thái khác có thể hình thành, một cấu trúc có thể tái tổ chức, một phương thức tồn tại có thể chấm dứt. Để nghiên cứu quy luật, CarboEvera sử dụng bốn phương diện phân tích — **A. Tồn tại và cấu trúc**: những thực thể nào đang tồn tại, thành phần, thuộc tính, trạng thái và cấu trúc duy trì hệ thống là gì; **B. Điều kiện và quan hệ**: hệ thống tồn tại trong điều kiện nào, yếu tố nội tại và bên ngoài nào ảnh hưởng, các thành phần quan hệ và tương tác ra sao; **C. Vận động và biến đổi**: đại lượng, thuộc tính, trạng thái hay quan hệ nào đang thay đổi, cơ chế nào tạo ra biến đổi, biến đổi liên tục, gián đoạn, có tính chu kỳ hay xác suất; **D. Chuyển hóa và trạng thái tiếp theo**: cấu trúc hiện hữu có được duy trì không, điều kiện nào làm xuất hiện trạng thái mới, thành phần nào được bảo toàn, thay đổi hoặc mất đi, phương thức tồn tại trước đó có tiếp tục hay chấm dứt. Bốn phương diện trên là khung phân tích, không phải bốn giai đoạn bắt buộc mà mọi hiện tượng đều phải đi qua."),
    ("p", "**Vận động không đồng nghĩa với chuyển hóa**: một hệ thống có thể vận động mà vẫn duy trì cấu trúc cơ bản — Trái Đất quay quanh Mặt Trời, các phân tử dao động nhiệt, hệ sinh thái duy trì cân bằng động trong một khoảng thời gian; không phải mọi vận động đều làm xuất hiện một phương thức tồn tại mới. **Biến đổi không đồng nghĩa với tiến bộ**: hệ thống có thể ổn định hơn, phức tạp hơn nhưng kém bền vững hơn, thích nghi với môi trường mới, suy thoái, tan rã, hoặc hình thành cấu trúc mới — không có căn cứ mặc định trạng thái mới luôn tốt hơn trạng thái trước. **Chuyển hóa không đồng nghĩa với xóa bỏ hoàn toàn cái cũ**: có thành phần được bảo toàn, thành phần bị biến đổi, thành phần không còn tồn tại theo cấu trúc trước đó — nguyên tử sắp xếp lại thành phân tử khác, đặc điểm quần thể thay đổi qua nhiều thế hệ, thiết chế chấm dứt nhưng một số quy tắc được kế thừa trong cấu trúc mới; cần xác định cụ thể điều gì được duy trì, điều gì thay đổi và điều gì chấm dứt."),
    ("p", "**Vai trò của điều kiện và ngưỡng**: một số quá trình biến đổi diễn ra khi các đại lượng đạt đến một giới hạn nhất định — áp suất trong quả bóng vượt quá khả năng chịu đựng của vật liệu thì vỏ bóng có thể bị rách — nhưng kết quả còn phụ thuộc độ dày vật liệu, chất lượng cấu trúc, nhiệt độ, vết nứt và sự phân bố ứng suất; không phải mọi chuyển hóa đều có một ngưỡng định lượng đơn giản, có những quá trình phụ thuộc chủ yếu vào cấu trúc, cơ chế phản ứng, điều kiện môi trường hoặc xác suất. **Tính đa dạng của cơ chế vận động**: quy luật nền tảng không thay thế các cơ chế chuyên ngành — vật lý nghiên cứu chuyển động, trường và tương tác vật lý; hóa học nghiên cứu phản ứng và biến đổi cấu trúc chất; sinh học nghiên cứu sự sống, di truyền, chọn lọc và tiến hóa; khoa học xã hội nghiên cứu sự hình thành, duy trì và biến đổi thiết chế, quan hệ và hành vi cộng đồng. Những lĩnh vực này cùng được đặt trong khung khái quát về vận động và chuyển hóa, nhưng không vì vậy mà có chung một cơ chế cụ thể. Quy luật giúp CarboEvera không chỉ nghiên cứu cái đang tồn tại, mà còn điều kiện hình thành, yếu tố duy trì, quan hệ và tương tác làm thay đổi, cơ chế dẫn đến trạng thái mới, điều kiện chấm dứt một phương thức tồn tại và những thành phần được kế thừa — trục tư duy kết nối các lĩnh vực tri thức trong CarboEvera."),
  ]),
  ("10. Những hiểu nhầm cần tránh", [
    ("ul", ["**1. Hiện thực chỉ là những gì con người nhìn thấy — không đúng.** Nhiều hiện tượng không thể quan sát trực tiếp bằng giác quan nhưng có thể nghiên cứu qua thiết bị, dấu hiệu, thực nghiệm và suy luận.", "**2. Cái con người chưa biết thì không tồn tại — không đúng.** Giới hạn nhận thức không đồng nhất với giới hạn của hiện thực.", "**3. Mọi thứ đều tồn tại độc lập với chủ thể — không đúng.** Trải nghiệm chủ quan và nhiều hiện tượng xã hội phụ thuộc vào chủ thể, hoạt động và quy ước.", "**4. Mọi điều được tưởng tượng đều tồn tại như thực thể vật lý — không đúng.** Nhân vật hư cấu có thể tồn tại như nội dung tư tưởng, tác phẩm hoặc đối tượng văn hóa, nhưng điều đó không chứng minh nó tồn tại như một sinh vật độc lập trong thế giới vật lý.", "**5. Mọi vận động đều dẫn đến chuyển hóa — không đúng.** Một hệ thống có thể vận động nhưng vẫn duy trì cấu trúc cơ bản.", "**6. Mọi chuyển hóa đều là phát triển hoặc tiến bộ — không đúng.** Chuyển hóa có thể dẫn đến thích nghi, suy thoái, tan rã, hình thành hoặc chấm dứt.", "**7. Mọi biến đổi đều do tích lũy số lượng — không đúng.** Biến đổi có thể liên quan đến đại lượng, cấu trúc, điều kiện, tương tác, cơ chế hoặc xác suất.", "**8. Mọi sự vật đều biến đổi theo một cơ chế giống nhau — không đúng.** Các lĩnh vực khoa học xác định những cơ chế chuyên biệt khác nhau.", "**9. Quy luật nền tảng CarboEvera thay thế mọi định luật khoa học — không đúng.** Quy luật này là khái quát triết học ở cấp độ nền tảng, không thay thế các định luật và lý thuyết chuyên ngành.", "**10. Mô hình mô tả hiện thực chính là hiện thực — không đúng.** Mô hình là công cụ biểu diễn có chọn lọc, không phải toàn bộ đối tượng được mô tả.", "**11. Điều chưa được khoa học giải thích phải thuộc về siêu nhiên — không có cơ sở.** Khoảng trống tri thức là lý do tiếp tục nghiên cứu, không phải bằng chứng tự động xác nhận một giả thuyết."]),
  ]),
  ("11. Phạm vi và giới hạn của định nghĩa và quy luật", [
    ("p", "Định nghĩa Hiện thực là định nghĩa khái quát ở cấp độ triết học, xác lập phạm vi nghiên cứu chung; nó không thay thế định nghĩa và phương pháp chuyên ngành của vật lý, hóa học, sinh học, tâm lý học, khoa học xã hội hoặc tôn giáo học. Quy luật vận động và chuyển hóa của hiện thực là một khái quát triết học về tính vận động và biến đổi của hiện thực; quy luật không tự xác định tốc độ biến đổi của một hệ thống, cơ chế vật lý hoặc hóa học cụ thể, ngưỡng chuyển trạng thái trong từng hiện tượng, xác suất xảy ra của một sự kiện, chiều hướng phát triển của mọi hệ thống hay trạng thái tương lai của một thực thể cụ thể — những nội dung này phải được nghiên cứu bằng lý thuyết, bằng chứng và phương pháp phù hợp."),
    ("p", "CarboEvera không xem định nghĩa này là lời giải cuối cùng cho các tranh luận về phương thức tồn tại của đối tượng toán học; khả năng chưa hiện thực hóa và quan hệ của nó với sự tồn tại; bản chất và cơ chế của ý thức; tính nền tảng của không-thời gian; quan hệ giữa quy luật tự nhiên và mô hình mô tả quy luật; khả năng tồn tại của một thực tại tối hậu độc lập với mọi điều kiện và quan hệ. Các vấn đề này cần được triển khai trong những bài Wiki riêng, với trạng thái nhận thức và bằng chứng tương ứng."),
  ]),
  ("12. Các nguyên tắc nền tảng CarboEvera", [
    ("ul", ["**1. Tôn trọng tồn tại** — không lấy hiểu biết của con người làm điều kiện để sự vật được tồn tại.", "**2. Bao quát hiện thực** — không giới hạn hiện thực vào vật thể hữu hình, quan sát trực tiếp hoặc những gì đã được khám phá.", "**3. Phân biệt hiện thực và mô tả** — không đồng nhất đối tượng nghiên cứu với mô hình biểu diễn nó.", "**4. Tôn trọng bằng chứng** — kết luận về hiện thực phải có căn cứ phù hợp với lĩnh vực nghiên cứu.", "**5. Nhận diện điều kiện** — nghiên cứu sự vật trong những điều kiện và hoàn cảnh tồn tại cụ thể.", "**6. Nhìn nhận quan hệ và tương tác** — không mặc định các thực thể tồn tại cô lập.", "**7. Phân biệt khách quan và chủ quan** — không biến trải nghiệm cá nhân thành sự thật phổ quát, đồng thời không phủ nhận trải nghiệm thực sự của chủ thể.", "**8. Nhìn nhận vận động và chuyển hóa** — nghiên cứu cả sự duy trì, biến đổi, hình thành và chấm dứt các trạng thái tồn tại.", "**9. Không tuyệt đối hóa tri thức hiện tại** — mô hình và kết luận cần được điều chỉnh khi có bằng chứng tốt hơn.", "**10. Giữ đúng giới hạn tri thức** — không đánh đồng triết học, khoa học và tôn giáo; không biến điều chưa biết thành điều đã biết."]),
  ]),
  ("13. Góc nhìn tổng kết CarboEvera", [
    ("p", "Hiện thực không phải một bức tranh tĩnh gồm những sự vật đứng cạnh nhau. Những gì tồn tại đều có những điều kiện tồn tại nhất định; các thực thể và hệ thống có thuộc tính, trạng thái, cấu trúc và quan hệ, có thể tương tác, duy trì, biến đổi, hình thành hoặc chấm dứt trong những điều kiện cụ thể. Một ngôi sao hình thành, phát sáng và tiến hóa; một nguyên tử có thể tham gia phản ứng; một tế bào có thể sinh trưởng và phân chia; một sinh vật có thể thích nghi với môi trường; một xã hội có thể hình thành thiết chế, thay đổi trật tự và xây dựng cấu trúc mới — những hiện tượng ấy khác nhau về thành phần, quy mô và cơ chế, nhưng đều thuộc phạm vi nghiên cứu về sự tồn tại và vận động của hiện thực."),
    ("p", "Con người cũng không đứng ngoài hiện thực để quan sát nó: chúng ta sinh ra trong tự nhiên, tồn tại nhờ những điều kiện vật lý và sinh học, hình thành nhận thức thông qua trải nghiệm, tương tác và đời sống xã hội; hoạt động nhận thức và hành động của con người cũng là những quá trình diễn ra trong hiện thực. Hiểu hiện thực không chỉ là nhận diện những gì đang tồn tại, mà còn là tìm hiểu những điều kiện duy trì chúng, những quan hệ tác động đến chúng và những quá trình có thể làm thay đổi phương thức tồn tại của chúng. **Hiện thực không cần sự đồng thuận của chúng ta để tồn tại. Hiện thực cũng không ngừng vận động chỉ vì con người chưa nhận biết được nó.** Muốn hiểu hiện thực, con người cần trung thực với bằng chứng, thận trọng trong suy luận và sẵn sàng điều chỉnh những nhận thức chưa phù hợp. Đó là điểm khởi đầu của CarboEvera: **Understanding Reality, Exploring Existence.**"),
  ]),
  ("14. Hệ thống thuật ngữ liên quan", [
    ("p", "REALITY — Hiện thực: toàn bộ những gì thực sự tồn tại và diễn ra. EXISTENCE (dự kiến) — Sự tồn tại: phương diện hoặc tình trạng tồn tại. ENTITY (dự kiến) — Thực thể: cái tồn tại có thể xác định hoặc phân biệt. SUBJECT — Chủ thể: thực thể trong vai trò trải nghiệm, nhận biết hoặc hành động. OBJECT (dự kiến) — Đối tượng: cái được hướng tới trong một quan hệ hoặc hoạt động. PROPERTY (dự kiến) — Thuộc tính: đặc điểm của thực thể hoặc hệ thống. STATE (dự kiến) — Trạng thái: tình trạng tại một thời điểm và điều kiện xác định. EVENT (dự kiến) — Sự kiện: điều thực sự xảy ra. PROCESS (dự kiến) — Quá trình: chuỗi diễn biến theo thời gian. RELATION (dự kiến) — Mối quan hệ: sự liên hệ giữa các thành phần. INTERACTION (dự kiến) — Tương tác: sự tác động giữa các thành phần. CONDITION (dự kiến) — Điều kiện: những yếu tố ảnh hưởng đến tồn tại và biến đổi. MOTION (dự kiến) — Vận động: sự vận hành và biến đổi theo thời gian. CHANGE (dự kiến) — Sự biến đổi: sự khác đi của một hoặc nhiều phương diện. TRANSFORMATION (dự kiến) — Sự chuyển hóa: sự thay đổi dẫn đến trạng thái, cấu trúc hoặc phương thức tồn tại khác. OBJECTIVE REALITY (dự kiến) — Hiện thực khách quan: những gì không phụ thuộc nhận thức của chủ thể cụ thể. SUBJECTIVE EXPERIENCE (dự kiến) — Trải nghiệm chủ quan: trải nghiệm gắn với chủ thể. COGNITION (dự kiến) — Nhận thức: quá trình hình thành hiểu biết. KNOWLEDGE (dự kiến) — Tri thức: hiểu biết được tích lũy và kiểm chứng. MODEL (dự kiến) — Mô hình: biểu diễn có chọn lọc một phần hiện thực. Các thuật ngữ không cùng cấp độ phân loại: một số mô tả phương diện tồn tại, một số mô tả quá trình, một số xác định vai trò trong quan hệ và một số thuộc hoạt động nhận thức. Các bài Wiki nền tảng liên quan — EXISTENCE, ENTITY, SUBJECT, OBJECT, PROPERTY, STATE, PROCESS, RELATION, MOTION, TRANSFORMATION — chỉ gắn liên kết khi bài Wiki tương ứng đã được xây dựng và xác lập; thuật ngữ dự kiến chưa có bài riêng nên không gắn liên kết giả."),
  ]),
 ],
 "related": "Thuật ngữ đã có bài",
 "relative": "Tương đối", "absolute": "Tuyệt đối", "good": "Tốt", "bad": "Xấu",
 "good_luck": "May mắn", "bad_luck": "Xui xẻo", "subject": "Chủ thể",
 "wiki_hub": "Hệ thống tri thức Wiki", "learn_physics": "Học Vật lý",
 "references": "15. Tài liệu tham chiếu và đọc thêm",
 "discussion": "Tham gia thảo luận", "invite": "Gửi phản ví dụ hoặc sửa nguồn",
 "history": "16. Thông tin quản trị và lịch sử định nghĩa",
 "versions": "Canonical term: REALITY · Vietnamese term: HIỆN THỰC · ID: CE-CON-000007 · Phiên bản đề xuất: 1.2 · Status: Proposed – Chờ phản biện · Lĩnh vực chính: Philosophy / Ontology · Definition type: CarboEvera Original Definition. Các nội dung được xác lập — định nghĩa gốc: “Hiện thực là toàn bộ những gì thực sự tồn tại và những gì thực sự diễn ra, bao gồm các thực thể, thuộc tính, trạng thái, sự kiện và quá trình, cùng những mối quan hệ, sự tương tác và tác động qua lại giữa chúng.” Quy luật nền tảng: “Quy luật vận động và chuyển hóa của hiện thực.” Quy tắc diễn giải: định nghĩa Hiện thực xác lập phạm vi của khái niệm, không đồng nhất với nhận thức về nó; quy luật vận động và chuyển hóa là khái quát nền tảng của CarboEvera về tính vận động và biến đổi của hiện thực; các quy luật chuyên ngành tiếp tục được nghiên cứu và sử dụng trong phạm vi tương ứng; không biến các khái quát triết học thành kết luận khoa học thực nghiệm khi chưa có căn cứ; các bài Wiki chuyên ngành được phép mở rộng, làm rõ nhưng không tự ý thay đổi định nghĩa gốc; mọi nội dung còn tranh luận phải được đánh dấu đúng trạng thái nhận thức; mọi thay đổi định nghĩa phải có lịch sử phiên bản, lý do và nội dung điều chỉnh. Lịch sử phiên bản — 1.0: đề xuất định nghĩa gốc Hiện thực; 1.1: mở rộng cấu trúc, các trường phái triết học, khoa học và tôn giáo; 1.2: đề xuất nâng cấp toàn diện, đưa Quy luật vận động và chuyển hóa của hiện thực thành trục nền tảng xuyên suốt bài viết. Ghi chú mã thuật ngữ: CE-CON-000007 được giữ nguyên theo registry canonical; không sử dụng lại CE-CON-000001 vì mã này đã được phân bổ cho một thuật ngữ khác. CarboEvera – Understanding Reality, Exploring Existence.",
 "principle": "**Tuyên ngôn biên tập CarboEvera. Tôn trọng tồn tại. Tôn trọng bằng chứng. Nhận diện điều kiện. Hiểu sự vận động. Theo dõi sự chuyển hóa. Phân biệt điều đã biết với điều chưa biết. Sẵn sàng sửa đổi nhận thức khi có căn cứ tốt hơn.**",
}
EN = {
 "domains": "Fields: Philosophy · Ontology · Epistemology · Physics · Chemistry · Biology · Psychology · Social science · Religious studies",
 "status": "Epistemic status: original definition and foundational law proposed by CarboEvera — open to critique. This is a general philosophical framework, not a specialized scientific law proven by experiment. It does not assume that every form of existence has the same mode or mechanism of motion.",
 "definition": "1. CarboEvera original definition",
 "law_label": "Foundational law of Reality — LAW OF MOTION AND TRANSFORMATION OF REALITY:",
 "central": "Reality includes not only things that can be observed directly through the senses, but also what cannot be known directly yet truly exists or takes place, and can be studied through appropriate signs, evidence, reasoning, observation and experiment. Reality is not identical with what a subject knows, perceives, believes, imagines or describes about it: human cognition and models can be correct, wrong, incomplete or in need of adjustment. **A thing does not need to be known in order to exist. An event does not need a witness in order truly to happen.** This law is the general principle running through CarboEvera's approach to reality; it does not assume that everything changes in the same sequence, at the same speed or by the same mechanism. One system may maintain a relatively stable state under certain conditions; another may change rapidly, become unstable, restructure itself or end its previous mode of existence. Motion does not necessarily mean progress; change does not necessarily lead to a better state; transformation does not necessarily erase every component of the previous state completely. The definition and the law answer two different questions: the definition establishes the scope of reality — the totality of what truly exists and takes place; the law generalizes the character of motion, change and the formation of different states of existence within that scope. These are two foundations that cannot replace one another in the CarboEvera system of thought.",
 "caption": "Reality. The universe is still there, radiant and existing, whether anyone is looking at it or not.",
 "alt": "Carbo, Nitro, Oxy, Byte and Mother Hydra watching the starry sky, planets and galaxies from an observatory",
 "sections": [
  ('2. Structure and components of Reality',
   [('p',
     'Reality is not a collection of things that exist separately, unrelated to one another. What '
     'exists can bear properties, manifest states, take part in relationships, be affected by '
     'conditions and undergo events or processes.'),
    ('p',
     'To study reality, CarboEvera uses a system of concepts that helps identify the following basic '
     'aspects:'),
    ('h3', 'Entity'),
    ('p',
     'An entity is what exists and can be identified or distinguished within a given scope of '
     'inquiry.'),
    ('p',
     'Examples: a star, a planet, an atom, a cell, an organism, a human being and an organization.'),
    ('p',
     'Not every event, process or relationship is an independent entity. Identifying an entity also '
     'depends on the scope and purpose of the inquiry.'),
    ('h3', 'Property'),
    ('p',
     'A property is a characteristic used to describe, identify or distinguish an entity or system.'),
    ('p', 'Examples: mass, electric charge, temperature, durability, colour and reactivity.'),
    ('p',
     'A property can be manifested or measured differently depending on the conditions of existence '
     'and the method of observation.'),
    ('h3', 'State'),
    ('p',
     'A state is the condition of an entity or system at a given time and under specified '
     'conditions.'),
    ('p',
     'Examples: water in solid, liquid or gas form; a star at a stage of its evolution; an ecosystem '
     'in a state of dynamic equilibrium.'),
    ('h3', 'Event'),
    ('p', 'An event is something that truly happens in reality.'),
    ('p',
     'Examples: a celestial collision, an earthquake, a chemical reaction or a decision being '
     'issued.'),
    ('p',
     'An event can be the result of prior conditions and processes, and at the same time become a '
     'condition for subsequent developments.'),
    ('h3', 'Process'),
    ('p',
     'A process is a sequence of developments or changes taking place over a period of time, under '
     'specific conditions and relationships.'),
    ('p',
     'Examples: star formation, biological evolution, organizational development and the formation '
     'of cognition.'),
    ('h3', 'Relation'),
    ('p', 'A relation is a connection between entities, states, events or processes.'),
    ('p',
     'Examples: the gravitational relationship between celestial bodies, ecological relations between '
     'species and social relations between human beings.'),
    ('p', 'Not every relation produces a direct effect or one that can be measured immediately.'),
    ('h3', 'Interaction'),
    ('p',
     'Interaction is the process by which components act on one another through one or more '
     'mechanisms, possibly changing their state, properties, motion or structure.'),
    ('p',
     'Interaction is a specific form of manifestation of relation, but the two concepts should not '
     'be identified with each other.'),
    ('h3', 'Condition of existence'),
    ('p',
     'Conditions of existence are the set of factors and circumstances that are necessary for, or '
     'influence, the formation, maintenance and change of an entity or system.'),
    ('p', 'The following groups of conditions can be considered:'),
    ('ul',
     ['Internal conditions: structure, composition, properties and state.',
      'External conditions: environment, temperature, pressure and energy source.',
      'Relational conditions: connections, interactions and effects from other components.',
      'Limiting conditions: structural limits, energy, strength and operating conditions.']),
    ('p',
     'Not every condition is a measurable quantity. Measurable quantities must be distinguished '
     'from qualitative structure, character and mechanisms.'),
    ('p',
     'The components above are not absolutely independent parts, nor do they form an obligatory '
     'causal chain. They are aspects that can be used to describe and study reality '
     'systematically.')]),
  ('3. Reality is not identical with cognition',
   [('p',
     "One of CarboEvera's most important principles is to distinguish reality from human "
     'understanding of reality.'),
    ('p',
     'Reality does not depend on whether human beings have fully recognized it or not. A star can '
     'form and shine before human beings appear. The internal structure of the Earth existed before '
     'geology developed.'),
    ('p',
     'Human cognition is a process that takes place within reality, through receiving information, '
     'experience, learning, reasoning, interaction and verification.'),
    ('h3', 'Distinguishing the concepts'),
    ('ul',
     ['Reception: Receiving stimuli, signals or information from the environment and other sources.',
      'Sensation: Sensory experience of certain effects.',
      'Perception: The process of organizing and interpreting sensory information into meaningful '
      'images or experiences.',
      'Cognition: The process of forming, processing and adjusting understanding through experience, '
      'learning, reasoning and intellectual activities.',
      'Knowledge: Understanding that has been accumulated, systematized and verified to varying '
      'degrees.',
      'Model: A selective way of representing part of reality in order to describe, explain, study '
      'or predict.']),
    ('p',
     'These concepts are related but not synonymous. Cognition is the process; knowledge is the '
     'accumulated result; a model is a tool of representation and inquiry.'),
    ('h3', 'The place of Reality in the CarboEvera system of thought'),
    ('p',
     'The article on Reality is the starting point of a broader system of thought. To understand the '
     'world, human beings need to distinguish three aspects: the reality being studied, the way '
     'human beings form understanding of it, and the tools used to analyse it.'),
    ('p', 'CarboEvera organizes this system into three interrelated layers:'),
    ('h3', 'I. Ontological foundation — studying what exists'),
    ('p', 'Reality → Existence → Entity → Subject → Object → Relation'),
    ('p', 'This layer helps clarify:'),
    ('ul',
     ['What is reality?',
      'What exists, and in what modes does it exist?',
      'What is an entity?',
      'How are subject and object determined within a relation?',
      'How are entities and components related to one another?']),
    ('p',
     'This is the foundation for determining the object of study and the scope of what needs to be '
     'investigated.'),
    ('h3', 'II. Epistemological and methodological foundation — studying how knowledge is formed'),
    ('p', 'Cognition → Concept → Definition → Classification → Model'),
    ('p',
     'This layer focuses on how the subject receives, processes and verifies information in order to '
     'form understanding:'),
    ('ul',
     ['Cognition helps the subject form an understanding of the object.',
      'Concepts help identify and generalize common or essential characteristics that have been '
      'determined.',
      'Definitions clarify the intension and scope of a concept.',
      'Classification helps arrange objects into groups according to specified criteria.',
      'Models help selectively represent the structure, relations or mechanisms of reality.']),
    ('p',
     'This is a system of thinking tools and methods that helps human beings organize knowledge. '
     'They are not components that constitute objective reality.'),
    ('h3', 'III. Aspects for analysing reality — studying reality from many angles'),
    ('p',
     'After determining the object, forming concepts, clarifying definitions, organizing '
     'classifications and building models, the subject can choose suitable aspects for analysing '
     'reality.'),
    ('p', 'These aspects can include:'),
    ('ul',
     ['Structure and components.',
      'Properties and states.',
      'Conditions and environment.',
      'Resources and limits.',
      'Relations and interactions.',
      'Motion and change.',
      'Adaptation and development.',
      'Capacity and ability to maintain itself.',
      'Results and consequences.']),
    ('p',
     'This is not a list of independent parts constituting reality. They are angles of analysis '
     'chosen according to the object, purpose and field of study.'),
    ('h3', 'The relationship between the three layers'),
    ('p', 'The three layers above show how a system of knowledge is organized:'),
    ('p',
     'Determining what exists → Forming understanding of what exists → Analysing and studying what '
     'exists.'),
    ('p',
     'However, these are not three obligatory causal stages that every cognitive activity must pass '
     'through in a single direction. In practice, human beings frequently return to adjust concepts, '
     'definitions, classifications and models when new evidence is discovered.'),
    ('p',
     'Reality is the object being studied; cognition is the process by which the subject '
     'investigates reality; and concepts, definitions, classifications and models are tools that '
     'help organize and develop understanding.'),
    ('p',
     'The aim is not to build a system of thought to impose on reality, but to develop tools that '
     'help human beings understand reality more accurately, think more systematically and act more '
     'responsibly.')]),
  ('4. Objective reality and subjective experience',
   [('h3', 'Objective Reality'),
    ('p',
     'Objective reality is what exists or takes place independently of whether a specific subject '
     'recognizes, observes or believes in it.'),
    ('p',
     'Examples: a star shines even if no human being observes it; an earthquake still happens even '
     'if there is no witness.'),
    ('p',
     'Objectivity does not mean that human beings gain access to reality without going through the senses, '
     'tools, methods and cognitive activity.'),
    ('h3', 'Subjective Experience'),
    ('p',
     'Subjective experience consists of experiential states bound to a subject, such as pain, fear, '
     'joy, memory or the sense of time.'),
    ('p',
     'The fact that an experience depends on a subject does not mean it is not real. An experience '
     "can be a real event in the subject's life, even though interpretations of its causes or "
     'meaning may differ.'),
    ('p', 'The following must be distinguished:'),
    ('ul',
     ['The experience that truly occurs.',
      'The way the subject perceives and interprets the experience.',
      "The subject's judgement about the causes and meaning of the experience."]),
    ('p',
     'A phenomenon can be studied from many angles. For example, a storm can be studied through '
     'meteorology, physics, ecology, economics, psychology and the social sciences.'),
    ('p',
     'These viewpoints do not necessarily negate one another, because they can focus on different '
     'aspects of the same reality.')]),
  ("5. Reality from the perspective of philosophical schools", [
    ("p", "CarboEvera does not assume that one philosophical school can fully represent every aspect of reality; comparison serves to identify each view's contribution, explanatory scope and limits. **Plato** distinguished the ever-changing world of sensation from the stable, more fundamental world of Ideas — his contribution was to bring out the difference between what is perceived and the principles used to understand it; his limit: without evidence, the doctrine of Ideas cannot be turned into a scientific conclusion about an independent physical world. **Aristotle** studied existence through substance, property, quantity, quality, relation, potentiality and actuality — an important conceptual system for analysing things, characteristics and processes of change. **Descartes** distinguished thinking substance from extended substance, clarifying the problem of subjective experience and the material world. **Spinoza** developed monism, regarding God or Nature as the sole substance, raising the question of the unity of existence. **Berkeley** tied the existence of sensible objects to perception and God's guarantee — a metaphysical and theological position, not an experimental conclusion. **Kant** distinguished the world as it appears in experience from the thing-in-itself: cognition is not an unmediated copy of the world, but this should not be interpreted to mean that the external world does not exist."),
    ("p", "**Marx and Engels** emphasized the materiality, motion, relationships and change of the natural and social world; dialectical materialism generalizes aspects such as the transformation between quantity and quality, the relation between opposites, and the negation of the negation. CarboEvera acknowledges the historical and philosophical value of these generalizations but does not assume they are three obligatory stages of every process; in the CarboEvera system they are studied as ways of generalizing specific mechanisms and forms of change, placed under the foundational law of the motion and transformation of reality. **Scientific realism** holds that the world studied by science exists independently of our beliefs and that scientific theories can provide an approximate understanding of that world; **structural realism** emphasizes the role of structure and relationships — valuable approaches when studying entities that cannot be observed directly, and their structures and relationships, through evidence and models. See [Stanford Encyclopedia of Philosophy, “Scientific Realism”](https://plato.stanford.edu/entries/scientific-realism/) and [“Structural Realism”](https://plato.stanford.edu/entries/structural-realism/)."),
  ]),
  ("6. Reality from the perspective of religions and traditions of thought", [
    ("p", "Comparing traditions of thought requires clearly distinguishing philosophical claims, theological beliefs and scientific conclusions. **Buddhism**: Dependent Origination emphasizes that phenomena arise and exist in dependence on causes, conditions and connections; Emptiness in Madhyamaka philosophy does not mean that nothing exists, but emphasizes that phenomena have no independent, unchanging self-nature — a tree truly exists, grows and is affected by its environment, while depending on seed, soil, water, light and many other conditions. Dependent Origination and Emptiness should not be identified with a physical law or quantum theory. **Daoism** studies the Dao as a principle or way for understanding the formation and change of all things; naturalness (zìrán) emphasizes spontaneity, self-operation and non-forcing — the Dao should not be interpreted as a physical entity or an established scientific force. **Hinduism**: Advaita Vedānta regards Brahman as ultimate reality, with Atman and Brahman identical at the ultimate level; Samkhya distinguishes Prakriti and Purusha as two foundational principles — not all Hindu schools should be merged into a single conception of reality."),
    ("p", "**Judaism, Christianity and Islam** have theological traditions concerning the creation and sustaining of the world by God; these conceptions belong to theology and metaphysics and should be presented accurately within their respective systems of belief, not automatically treated as experimental scientific conclusions. **Confucianism** is concerned with Heaven, the Dao, Humaneness, Ritual and moral relationships in social life — its important contribution is to extend the study of reality to the human dimension, institutions, culture, responsibility and social order. See [“Madhyamaka”](https://plato.stanford.edu/entries/madhyamaka/), [“Daoism”](https://plato.stanford.edu/entries/daoism/) and [“Creation and Conservation”](https://plato.stanford.edu/entries/creation-conservation/)."),
  ]),
  ("7. Reality from the perspective of modern science", [
    ("p", "Modern science studies reality through specialized methods, each with its own scope, assumptions and limits. **Cosmology**: the current model describes an expanding universe with an estimated age of about 13.8 billion years; the Big Bang model describes the evolution of the universe from a very hot, dense state, and should not be simplistically interpreted as proof that all reality was created from absolute nothingness at a particular moment. Questions still under study include the earliest stage of the universe, cosmic inflation, dark matter, dark energy and the nature of spacetime. **Physics** studies matter, fields, energy, motion, interaction and the structure of spacetime; modern theories describe many forms of motion and change with different mechanisms — matter should not be identified with all of reality, energy with ordinary matter, or quantum phenomena with mystical interpretations lacking evidence. **Chemistry** studies the composition, structure, properties and transformation of substances: a chemical reaction can change the bonding structure between atoms and create new substances while atoms are conserved according to appropriate principles — a form of transformation with a specialized mechanism, not an obligatory model for every change."),
    ("p", "**Nuclear physics**: atomic nuclei can change through particle absorption, radioactive decay, fission or fusion — for example ¹²C + ¹n → ¹³C + γ, where a carbon-12 nucleus absorbs a neutron to form carbon-13 and emits a gamma photon, showing that a change in nuclear structure can form a different isotope of the same element. Nuclear reactions depend on the type of nucleus, state, energy, reaction channel and probability of occurrence; they cannot all be reduced to a single quantitative threshold. **Biology** studies life from the molecular and cellular levels through organisms and populations to ecosystems; organisms form, maintain themselves, adapt, reproduce and die under specific conditions, and biological evolution is not a process with a predetermined goal or one always directed toward perfection. **Psychology and cognitive science** study sensation, perception, memory, emotion, learning, language and decision-making; subjective experience is a genuine object of study, even though the mechanisms and nature of consciousness still contain many unresolved questions. **Social science** studies power, institutions, law, money, language, culture and social relationships — many phenomena do not exist independently of human activity, but once formed they produce real effects on individuals and communities. See [NASA, “Overview of the Universe”](https://science.nasa.gov/universe/overview/) and [Berkeley Lab on DESI 2025](https://newscenter.lbl.gov/2025/03/19/new-desi-results-strengthen-hints-that-dark-energy-may-evolve/)."),
  ]),
  ("8. Natural reality and social reality", [
    ("p", "**Natural reality** includes entities, processes and phenomena existing in nature, independently of whether human beings create or recognize them: mountains, oceans, planets, climate, geological processes and biological evolution. **Social reality** includes relationships, institutions, conventions, values, roles and activities formed in community life: money, national borders, law, organizations, language and education systems. A banknote does not have economic value merely because of its paper or polymer material — its value is bound to a system of conventions, trust, law and economic activity; an organization is not merely a collection of individuals but also includes roles, authority, responsibilities, procedures and coordinating relationships. Human beings are part of nature while also creating and maintaining many social structures: social activity is subject to certain natural and biological conditions and, conversely, can transform the natural environment. Natural and social reality should therefore not be studied as two completely separate worlds."),
  ]),
  ("9. The Law of Motion and Transformation of Reality", [
    ("p", "This is the central content of CarboEvera's generalization of reality. Reality is not a collection of motionless, separate things existing outside all conditions: entities and systems exist under certain conditions, with certain properties, states and relationships; they can interact, be affected, maintain their state or undergo different changes. These changes can alter a system's properties, state, structure, relationships or mode of existence; under suitable conditions, one state may be maintained, another state may form, a structure may reorganize, and a mode of existence may end. To study the law, CarboEvera uses four analytical aspects — **A. Existence and structure**: which entities exist, and what are the components, properties, states and structure maintaining the system; **B. Conditions and relationships**: under what conditions does the system exist, which internal and external factors influence it, and how do its components relate and interact; **C. Motion and change**: which quantities, properties, states or relationships are changing, what mechanism produces the change, and is the change continuous, discontinuous, cyclical or probabilistic; **D. Transformation and the next state**: is the existing structure maintained, under what conditions does a new state appear, which components are conserved, changed or lost, and does the previous mode of existence continue or end. These four aspects form an analytical framework, not four obligatory stages through which every phenomenon must pass."),
    ("p", "**Motion is not identical with transformation**: a system can move while still maintaining its basic structure — the Earth orbits the Sun, molecules undergo thermal vibration, an ecosystem maintains dynamic equilibrium for a period of time; not every motion brings a new mode of existence into being. **Change is not identical with progress**: a system may become more stable, or more complex but less sustainable, adapt to a new environment, degrade, disintegrate, or form a new structure — there is no basis for assuming that the new state is always better than the previous one. **Transformation is not identical with completely erasing the old**: some components are conserved, some are changed, and some no longer exist in the form they had — atoms rearrange into different molecules, population characteristics change over many generations, an institution ends but some of its rules are inherited in a new structure; what is maintained, what changes and what ends must be determined case by case."),
    ("p", "**The role of conditions and thresholds**: some processes of change occur when quantities reach a certain limit — when the pressure in a balloon exceeds the strength of the material, its skin may tear — but the outcome also depends on material thickness, structural quality, temperature, cracks and stress distribution; not every transformation has a simple quantitative threshold, and some processes depend mainly on structure, reaction mechanism, environmental conditions or probability. **The diversity of mechanisms of motion**: the foundational law does not replace specialized mechanisms — physics studies motion, fields and physical interaction; chemistry studies reactions and changes in the structure of substances; biology studies life, heredity, selection and evolution; social science studies the formation, maintenance and change of institutions, relationships and community behaviour. These fields are all placed within the general framework of motion and transformation, but that does not give them one common specific mechanism. The law helps CarboEvera study not only what exists, but also the conditions of its formation, the factors maintaining it, the relationships and interactions that change it, the mechanisms leading to a new state, the conditions ending a mode of existence and the components carried forward — the axis of thought connecting CarboEvera's fields of knowledge."),
  ]),
  ("10. Misunderstandings to avoid", [
    ("ul", ["**1. Reality is only what human beings see — incorrect.** Many phenomena cannot be observed directly through the senses but can be studied through instruments, signs, experiment and reasoning.", "**2. What human beings do not yet know does not exist — incorrect.** The limits of cognition are not identical with the limits of reality.", "**3. Everything exists independently of a subject — incorrect.** Subjective experience and many social phenomena depend on subjects, activity and conventions.", "**4. Everything imagined exists as a physical entity — incorrect.** A fictional character can exist as content of thought, a work or a cultural object, but that does not prove it exists as an independent organism in the physical world.", "**5. Every motion leads to transformation — incorrect.** A system can move while still maintaining its basic structure.", "**6. Every transformation is development or progress — incorrect.** Transformation can lead to adaptation, degradation, disintegration, formation or ending.", "**7. Every change comes from quantitative accumulation — incorrect.** Change can involve quantities, structure, conditions, interaction, mechanism or probability.", "**8. Everything changes by the same mechanism — incorrect.** The sciences identify different specialized mechanisms.", "**9. CarboEvera's foundational law replaces every scientific law — incorrect.** This law is a philosophical generalization at the foundational level and does not replace specialized laws and theories.", "**10. A model describing reality is reality itself — incorrect.** A model is a selective representational tool, not the whole object described.", "**11. What science has not yet explained must belong to the supernatural — unfounded.** A gap in knowledge is a reason to continue research, not evidence automatically confirming a hypothesis."]),
  ]),
  ("11. Scope and limits of the definition and the law", [
    ("p", "The definition of Reality is a general definition at the philosophical level, establishing a common scope of inquiry; it does not replace the specialized definitions and methods of physics, chemistry, biology, psychology, social science or religious studies. The Law of Motion and Transformation of Reality is a philosophical generalization about the motion and change of reality; the law does not by itself determine a system's speed of change, a specific physical or chemical mechanism, the state-transition threshold in each phenomenon, the probability of an event, the direction of development of every system or the future state of a specific entity — these matters must be studied with appropriate theory, evidence and methods."),
    ("p", "CarboEvera does not regard this definition as the final answer to debates about the mode of existence of mathematical objects; unrealized possibility and its relation to existence; the nature and mechanisms of consciousness; the fundamentality of spacetime; the relation between natural laws and models describing those laws; or the possible existence of an ultimate reality independent of all conditions and relationships. These questions need to be developed in separate Wiki articles, with their corresponding epistemic status and evidence."),
  ]),
  ("12. CarboEvera foundational principles", [
    ("ul", ["**1. Respect existence** — do not make human understanding a condition for things to exist.", "**2. Encompass reality** — do not limit reality to tangible objects, direct observation or what has already been discovered.", "**3. Distinguish reality from description** — do not identify the object of study with the model representing it.", "**4. Respect evidence** — conclusions about reality must have grounds appropriate to the field of study.", "**5. Recognize conditions** — study things within their specific conditions and circumstances of existence.", "**6. Acknowledge relationships and interaction** — do not assume that entities exist in isolation.", "**7. Distinguish objective and subjective** — do not turn personal experience into universal truth, while not denying a subject's genuine experience.", "**8. Acknowledge motion and transformation** — study the maintenance, change, formation and ending of states of existence alike.", "**9. Do not absolutize current knowledge** — models and conclusions need adjustment when better evidence appears.", "**10. Keep within the limits of knowledge** — do not conflate philosophy, science and religion; do not turn the unknown into the known."]),
  ]),
  ("13. CarboEvera concluding perspective", [
    ("p", "Reality is not a static picture of things standing side by side. Whatever exists has specific conditions of existence; entities and systems have properties, states, structures and relationships, and can interact, maintain themselves, change, form or end under specific conditions. A star forms, shines and evolves; an atom can take part in a reaction; a cell can grow and divide; an organism can adapt to its environment; a society can form institutions, change its order and build new structures — these phenomena differ in composition, scale and mechanism, but all belong to the study of the existence and motion of reality."),
    ("p", "Human beings do not stand outside reality to observe it either: we are born in nature, exist thanks to physical and biological conditions, and form cognition through experience, interaction and social life; human cognitive activity and action are themselves processes taking place within reality. Understanding reality is not only recognizing what exists, but also investigating the conditions maintaining it, the relationships affecting it and the processes that can change its mode of existence. **Reality does not need our agreement in order to exist. Nor does reality stop moving merely because human beings have not yet recognized it.** To understand reality, human beings need honesty toward evidence, caution in reasoning and readiness to correct an understanding that does not fit. That is CarboEvera's starting point: **Understanding Reality, Exploring Existence.**"),
  ]),
  ("14. Related terminology system", [
    ("p", "REALITY — the totality of what truly exists and takes place. EXISTENCE (planned) — the aspect or condition of existing. ENTITY (planned) — what exists and can be identified or distinguished. SUBJECT — an entity in the role of experiencing, knowing or acting. OBJECT (planned) — what is directed toward in a relationship or activity. PROPERTY (planned) — a characteristic of an entity or system. STATE (planned) — a condition at a determined time and under determined conditions. EVENT (planned) — something that truly happens. PROCESS (planned) — a sequence of developments over time. RELATION (planned) — a connection between components. INTERACTION (planned) — the action of components on one another. CONDITION (planned) — factors influencing existence and change. MOTION (planned) — operation and change over time. CHANGE (planned) — the becoming different of one or more aspects. TRANSFORMATION (planned) — a change leading to a different state, structure or mode of existence. OBJECTIVE REALITY (planned) — what does not depend on a particular subject's cognition. SUBJECTIVE EXPERIENCE (planned) — experience bound to a subject. COGNITION (planned) — the process of forming understanding. KNOWLEDGE (planned) — understanding accumulated and verified. MODEL (planned) — a selective representation of part of reality. The terms do not belong to the same level of classification: some describe aspects of existence, some describe processes, some define roles in relationships and some belong to cognitive activity. Related foundational Wiki articles — EXISTENCE, ENTITY, SUBJECT, OBJECT, PROPERTY, STATE, PROCESS, RELATION, MOTION, TRANSFORMATION — are linked only when the corresponding Wiki article has been built and established; planned terms without their own article are not given false links."),
  ]),
 ],
 "related": "Terms with articles",
 "relative": "Relative", "absolute": "Absolute", "good": "Good", "bad": "Bad",
 "good_luck": "Good Luck", "bad_luck": "Bad Luck", "subject": "Subject",
 "wiki_hub": "Wiki knowledge system", "learn_physics": "Learn Physics",
 "references": "15. References and further reading",
 "discussion": "Join the discussion", "invite": "Send a counterexample or correct a source",
 "history": "16. Governance information and definition history",
 "versions": "Canonical term: REALITY · Vietnamese term: HIỆN THỰC · ID: CE-CON-000007 · Proposed version: 1.2 · Status: Proposed – Open to critique · Main fields: Philosophy / Ontology · Definition type: CarboEvera Original Definition. Established content — original definition: “Reality is the totality of what truly exists and what truly takes place, including entities, properties, states, events and processes, together with the relationships, interactions and mutual influences among them.” Foundational law: “Law of Motion and Transformation of Reality.” Interpretation rules: the definition of Reality establishes the scope of the concept and is not identical with cognition of it; the Law of Motion and Transformation is CarboEvera's foundational generalization about the motion and change of reality; specialized laws continue to be studied and used within their corresponding scopes; philosophical generalizations must not be turned into experimental scientific conclusions without grounds; specialized Wiki articles may expand and clarify but must not arbitrarily change the original definition; all disputed content must be marked with its correct epistemic status; every change to the definition must have a version history, reasons and the content adjusted. Version history — 1.0: proposal of the original definition of Reality; 1.1: expansion of structure, philosophical schools, science and religions; 1.2: proposal for a comprehensive upgrade, making the Law of Motion and Transformation of Reality the foundational axis running through the article. Note on the term code: CE-CON-000007 is retained according to the canonical registry; CE-CON-000001 is not reused because that code has already been allocated to another term. CarboEvera – Understanding Reality, Exploring Existence.",
 "principle": "**CarboEvera editorial declaration. Respect existence. Respect evidence. Recognize conditions. Understand motion. Follow transformation. Distinguish the known from the unknown. Be ready to revise cognition when better grounds appear.**",
}

FR = {
 "domains": "Domaines : Philosophie · Ontologie · Épistémologie · Physique · Chimie · Biologie · Psychologie · Sciences sociales · Sciences des religions",
 "status": "Statut épistémique : définition originale et loi fondamentale proposées par CarboEvera — ouvertes à la critique. Il s'agit d'un cadre philosophique général, non d'une loi scientifique spécialisée prouvée par l'expérience. On ne suppose pas que toute forme d'existence possède le même mode ou le même mécanisme de mouvement.",
 "definition": "1. Définition originale de CarboEvera",
 "law_label": "Loi fondamentale de la Réalité — LOI DU MOUVEMENT ET DE LA TRANSFORMATION DE LA RÉALITÉ :",
 "central": "La réalité ne comprend pas seulement les choses observables directement par les sens, mais aussi ce qui ne peut être connu directement tout en existant ou en se produisant véritablement, et qui peut être étudié au moyen de signes, de preuves, de raisonnements, d'observations et d'expériences appropriés. La réalité n'est pas identique à ce qu'un sujet connaît, perçoit, croit, imagine ou décrit à son sujet : la cognition et les modèles humains peuvent être justes, faux, incomplets ou devoir être ajustés. **Une chose n'a pas besoin d'être connue pour exister. Un événement n'a pas besoin d'un témoin pour se produire véritablement.** Cette loi est le principe général qui traverse l'approche de la réalité par CarboEvera ; elle ne suppose pas que tout change selon la même séquence, à la même vitesse ou par le même mécanisme. Un système peut maintenir un état relativement stable dans certaines conditions ; un autre peut changer rapidement, devenir instable, se restructurer ou mettre fin à son mode d'existence antérieur. Le mouvement ne signifie pas nécessairement le progrès ; le changement ne conduit pas nécessairement à un état meilleur ; la transformation n'efface pas nécessairement complètement toutes les composantes de l'état antérieur. La définition et la loi répondent à deux questions différentes : la définition établit le champ de la réalité — l'ensemble de ce qui existe et se produit véritablement ; la loi généralise le caractère de mouvement, de changement et de formation de différents états d'existence au sein de ce champ. Ce sont deux fondements qui ne peuvent se remplacer l'un l'autre dans le système de pensée de CarboEvera.",
 "caption": "La Réalité. L'univers est toujours là, rayonnant et existant, que quelqu'un le regarde ou non.",
 "alt": "Carbo, Nitro, Oxy, Byte et Mère Hydra observant le ciel étoilé, les planètes et les galaxies depuis un observatoire",
 "sections": [
  ('2. Structure et composantes de la Réalité',
   [('p',
     "La réalité n'est pas un ensemble de choses qui existent séparément, sans rapport les unes avec "
     'les autres. Ce qui existe peut porter des propriétés, manifester des états, participer à des '
     "relations, subir l'effet de conditions et traverser des événements ou des processus."),
    ('p',
     'Pour étudier la réalité, CarboEvera utilise un système de concepts qui aide à identifier les '
     'aspects fondamentaux suivants :'),
    ('h3', 'Entité (Entity)'),
    ('p',
     "Une entité est ce qui existe et peut être identifié ou distingué dans un champ d'étude donné."),
    ('p',
     'Exemples : une étoile, une planète, un atome, une cellule, un organisme, un être humain et une '
     'organisation.'),
    ('p',
     "Tout événement, processus ou relation n'est pas une entité indépendante. L'identification "
     "d'une entité dépend aussi du champ et de l'objectif de l'étude."),
    ('h3', 'Propriété (Property)'),
    ('p',
     'Une propriété est une caractéristique servant à décrire, identifier ou distinguer une entité '
     'ou un système.'),
    ('p',
     'Exemples : la masse, la charge électrique, la température, la durabilité, la couleur et la '
     'réactivité.'),
    ('p',
     "Une propriété peut se manifester ou être mesurée différemment selon les conditions d'existence "
     "et la méthode d'observation."),
    ('h3', 'État (State)'),
    ('p',
     "Un état est la situation d'une entité ou d'un système à un moment donné et dans des conditions "
     'déterminées.'),
    ('p',
     "Exemples : l'eau à l'état solide, liquide ou gazeux ; une étoile à un stade de son évolution ; "
     "un écosystème dans un état d'équilibre dynamique."),
    ('h3', 'Événement (Event)'),
    ('p', 'Un événement est ce qui se produit véritablement dans la réalité.'),
    ('p',
     'Exemples : une collision céleste, un tremblement de terre, une réaction chimique ou une '
     'décision qui est promulguée.'),
    ('p',
     'Un événement peut être le résultat de conditions et de processus antérieurs, tout en devenant '
     'une condition des développements ultérieurs.'),
    ('h3', 'Processus (Process)'),
    ('p',
     'Un processus est une suite de développements ou de transformations qui se déroule pendant une '
     'période, dans des conditions et des relations déterminées.'),
    ('p',
     "Exemples : la formation des étoiles, l'évolution biologique, le développement d'une "
     'organisation et la formation de la cognition.'),
    ('h3', 'Relation (Relation)'),
    ('p', 'Une relation est un lien entre des entités, des états, des événements ou des processus.'),
    ('p',
     'Exemples : la relation gravitationnelle entre les corps célestes, les relations écologiques '
     'entre les espèces et les relations sociales entre les êtres humains.'),
    ('p', 'Toute relation ne produit pas un effet direct ou mesurable immédiatement.'),
    ('h3', 'Interaction (Interaction)'),
    ('p',
     "L'interaction est le processus par lequel des composantes agissent les unes sur les autres par "
     'un ou plusieurs mécanismes, pouvant modifier leur état, leurs propriétés, leur mouvement ou '
     'leur structure.'),
    ('p',
     "L'interaction est une forme concrète de manifestation de la relation, mais il ne faut pas "
     "identifier ces deux concepts l'un à l'autre."),
    ('h3', "Condition d'existence (Condition)"),
    ('p',
     "Les conditions d'existence sont l'ensemble des facteurs et des circonstances nécessaires à la "
     "formation, au maintien et à la transformation d'une entité ou d'un système, ou qui les "
     'influencent.'),
    ('p', 'On peut considérer les groupes de conditions suivants :'),
    ('ul',
     ['Conditions internes : structure, composition, propriétés et état.',
      "Conditions externes : environnement, température, pression et source d'énergie.",
      "Conditions relationnelles : liens, interactions et effets venant d'autres composantes.",
      "Conditions limites : limites structurelles, énergie, capacité d'endurance et conditions de "
      'fonctionnement.']),
    ('p',
     "Toute condition n'est pas une grandeur quantitative. Il faut distinguer les grandeurs "
     'mesurables de la structure, du caractère et des mécanismes qualitatifs.'),
    ('p',
     'Les composantes ci-dessus ne sont pas des parties absolument indépendantes et ne forment pas '
     'non plus une chaîne causale obligatoire. Ce sont des aspects qui peuvent servir à décrire et à '
     'étudier la réalité de manière systématique.')]),
  ("3. La réalité n'est pas identique à la cognition",
   [('p',
     "L'un des principes les plus importants de CarboEvera est de distinguer la réalité de la "
     'compréhension humaine de la réalité.'),
    ('p',
     "La réalité ne dépend pas du fait que les êtres humains l'aient pleinement reconnue ou non. Une "
     "étoile peut se former et briller avant l'apparition des êtres humains. La structure interne de "
     'la Terre existait avant le développement de la géologie.'),
    ('p',
     'La cognition humaine est un processus qui se déroule dans la réalité, par la réception '
     "d'informations, l'expérience, l'apprentissage, le raisonnement, l'interaction et la "
     'vérification.'),
    ('h3', 'Distinguer les concepts'),
    ('ul',
     ["Réception : Recevoir des stimuli, des signaux ou des informations de l'environnement et "
      "d'autres sources.",
      'Sensation : Expérience sensorielle de certains effets.',
      "Perception : Processus d'organisation et d'interprétation de l'information sensorielle en "
      'images ou en expériences significatives.',
      "Cognition : Processus de formation, de traitement et d'ajustement de la compréhension par "
      "l'expérience, l'apprentissage, le raisonnement et les activités intellectuelles.",
      'Connaissance (Knowledge) : Compréhension accumulée, systématisée et vérifiée à des degrés '
      'divers.',
      'Modèle (Model) : Manière sélective de représenter une partie de la réalité afin de décrire, '
      'expliquer, étudier ou prédire.']),
    ('p',
     'Ces concepts sont liés mais non synonymes. La cognition est le processus ; la connaissance est '
     'le résultat accumulé ; le modèle est un outil de représentation et de recherche.'),
    ('h3', 'La place de la Réalité dans le système de pensée CarboEvera'),
    ('p',
     "L'article sur la Réalité est le point de départ d'un système de pensée plus large. Pour "
     'comprendre le monde, les êtres humains doivent distinguer trois aspects : la réalité étudiée, '
     'la manière dont ils forment leur compréhension de celle-ci et les outils utilisés pour '
     "l'analyser."),
    ('p', 'CarboEvera organise ce système en trois couches liées entre elles :'),
    ('h3', 'I. Fondement ontologique — étudier ce qui existe'),
    ('p', 'Réalité → Existence → Entité → Sujet → Objet → Relation'),
    ('p', 'Cette couche aide à clarifier :'),
    ('ul',
     ["Qu'est-ce que la réalité ?",
      "Qu'est-ce qui existe, et selon quels modes d'existence ?",
      "Qu'est-ce qu'une entité ?",
      "Comment le sujet et l'objet sont-ils déterminés dans une relation ?",
      'Comment les entités et les composantes sont-elles liées les unes aux autres ?']),
    ('p',
     "C'est le fondement permettant de déterminer l'objet d'étude et le champ de ce qui doit être "
     'examiné.'),
    ('h3',
     'II. Fondement épistémologique et méthodologique — étudier la formation de la connaissance'),
    ('p', 'Cognition → Concept → Définition → Classification → Modèle'),
    ('p',
     "Cette couche se concentre sur la manière dont le sujet reçoit, traite et vérifie l'information "
     'pour former sa compréhension :'),
    ('ul',
     ["La cognition aide le sujet à former sa compréhension de l'objet.",
      'Le concept aide à identifier et à généraliser des caractéristiques communes ou essentielles '
      'déterminées.',
      "La définition clarifie la compréhension et le champ d'un concept.",
      'La classification aide à ranger les objets en groupes selon des critères déterminés.',
      'Le modèle aide à représenter de manière sélective la structure, les relations ou les '
      'mécanismes de la réalité.']),
    ('p',
     "C'est un système d'outils de pensée et de méthodes qui aide les êtres humains à organiser la "
     'connaissance. Ce ne sont pas des composantes constitutives de la réalité objective.'),
    ('h3', "III. Aspects d'analyse de la réalité — étudier la réalité sous de nombreux angles"),
    ('p',
     "Après avoir déterminé l'objet, formé les concepts, clarifié les définitions, organisé les "
     'classifications et construit les modèles, le sujet peut choisir les aspects appropriés pour '
     'analyser la réalité.'),
    ('p', 'Ces aspects peuvent comprendre :'),
    ('ul',
     ['Structure et composantes.',
      'Propriétés et états.',
      'Conditions et environnement.',
      'Ressources et limites.',
      'Relations et interactions.',
      'Mouvement et transformation.',
      'Adaptation et développement.',
      'Capacité et aptitude à se maintenir.',
      'Résultats et conséquences.']),
    ('p',
     "Ce n'est pas une liste de parties indépendantes constituant la réalité. Ce sont des angles "
     "d'analyse choisis selon l'objet, l'objectif et le domaine d'étude."),
    ('h3', 'Relation entre les trois couches'),
    ('p', 'Les trois couches ci-dessus montrent comment un système de connaissance est organisé :'),
    ('p',
     'Déterminer ce qui existe → Former une compréhension de ce qui existe → Analyser et étudier ce '
     'qui existe.'),
    ('p',
     'Cependant, ce ne sont pas trois étapes causales obligatoires que toute activité cognitive '
     'devrait traverser dans un seul sens. En pratique, les êtres humains reviennent fréquemment '
     'ajuster les concepts, les définitions, les classifications et les modèles lorsque de nouvelles '
     'preuves sont découvertes.'),
    ('p',
     "La réalité est l'objet étudié ; la cognition est le processus par lequel le sujet examine la "
     'réalité ; et les concepts, les définitions, les classifications et les modèles sont des outils '
     'qui aident à organiser et à développer la compréhension.'),
    ('p',
     "L'objectif n'est pas de construire un système de pensée à imposer à la réalité, mais de "
     'développer des outils qui aident les êtres humains à comprendre la réalité plus exactement, à '
     'penser de manière plus systématique et à agir de manière plus responsable.')]),
  ('4. Réalité objective et expérience subjective',
   [('h3', 'Réalité objective (Objective Reality)'),
    ('p',
     "La réalité objective est ce qui existe ou se produit indépendamment du fait qu'un sujet "
     "déterminé le reconnaisse, l'observe ou y croie."),
    ('p',
     "Exemples : une étoile brille même si aucun être humain ne l'observe ; un tremblement de terre "
     'se produit même sans témoin.'),
    ('p',
     "L'objectivité ne signifie pas que les êtres humains approchent la réalité sans passer par les "
     "sens, les outils, les méthodes et l'activité cognitive."),
    ('h3', 'Expérience subjective (Subjective Experience)'),
    ('p',
     "L'expérience subjective consiste en des états d'expérience liés à un sujet, tels que la "
     'douleur, la peur, la joie, la mémoire ou la perception du temps.'),
    ('p',
     "Le fait qu'une expérience dépende d'un sujet ne signifie pas qu'elle n'est pas réelle. Une "
     'expérience peut être un événement réel dans la vie du sujet, même si les interprétations de '
     'ses causes ou de sa signification peuvent différer.'),
    ('p', 'Il faut distinguer :'),
    ('ul',
     ["L'expérience qui se produit véritablement.",
      "La manière dont le sujet perçoit et interprète l'expérience.",
      "Le jugement du sujet sur les causes et la signification de l'expérience."]),
    ('p',
     'Un phénomène peut être étudié sous de nombreux angles. Par exemple, une tempête peut être '
     "étudiée par la météorologie, la physique, l'écologie, l'économie, la psychologie et les "
     'sciences sociales.'),
    ('p',
     'Ces points de vue ne se nient pas nécessairement les uns les autres, car ils peuvent se '
     "concentrer sur différents aspects d'une même réalité.")]),
  ("5. La réalité du point de vue des écoles philosophiques", [
    ("p", "CarboEvera ne suppose pas qu'une école philosophique puisse représenter pleinement tous les aspects de la réalité ; la comparaison sert à identifier l'apport, le champ d'explication et les limites de chaque point de vue. **Platon** distinguait le monde de la sensation, toujours changeant, du monde des Idées, stable et plus fondamental — son apport est de soulever la différence entre ce qui est perçu et les principes utilisés pour le comprendre ; sa limite : la doctrine des Idées ne peut être transformée en conclusion scientifique sur un monde physique indépendant sans preuves. **Aristote** étudiait l'existence à travers l'entité, la propriété, la quantité, la qualité, la relation, la potentialité et l'actualité — un système conceptuel important pour analyser les choses, les caractéristiques et les processus de changement. **Descartes** distinguait la substance pensante de la substance étendue, clarifiant le problème de l'expérience subjective et du monde matériel. **Spinoza** a développé le monisme, considérant Dieu ou la Nature comme la substance unique et soulevant la question de l'unité de l'existence. **Berkeley** liait l'existence des objets sensibles à la perception et à la garantie de Dieu — une position métaphysique et théologique, non une conclusion expérimentale. **Kant** distinguait le monde tel qu'il apparaît dans l'expérience de la chose en soi : la cognition n'est pas une copie sans médiation du monde, mais il ne faut pas en conclure que le monde extérieur n'existe pas."),
    ("p", "**Marx et Engels** ont souligné la matérialité, le mouvement, les relations et le changement du monde naturel et social ; le matérialisme dialectique généralise des aspects tels que la transformation entre quantité et qualité, la relation entre les opposés et la négation de la négation. CarboEvera reconnaît la valeur historique et philosophique de ces généralisations, mais ne suppose pas qu'elles constituent trois étapes obligatoires de tout processus ; dans le système de CarboEvera, elles sont étudiées comme des manières de généraliser des mécanismes et des formes de changement déterminés, placées sous la loi fondamentale du mouvement et de la transformation de la réalité. Le **réalisme scientifique** soutient que le monde étudié par la science existe indépendamment de nos croyances et que les théories scientifiques peuvent fournir une compréhension approximative de ce monde ; le **réalisme structurel** souligne le rôle de la structure et des relations — des approches précieuses pour étudier, au moyen de preuves et de modèles, des entités non observables directement, ainsi que leurs structures et leurs relations. Voir [Stanford Encyclopedia of Philosophy, “Scientific Realism”](https://plato.stanford.edu/entries/scientific-realism/) et [“Structural Realism”](https://plato.stanford.edu/entries/structural-realism/)."),
  ]),
  ("6. La réalité du point de vue des religions et des traditions de pensée", [
    ("p", "La comparaison des traditions de pensée exige de distinguer clairement les thèses philosophiques, les croyances théologiques et les conclusions scientifiques. **Bouddhisme** : la Coproduction conditionnée souligne que les phénomènes naissent et existent en dépendance de causes, de conditions et de liens ; la Vacuité dans la philosophie Madhyamaka ne signifie pas que rien n'existe, mais souligne que les phénomènes n'ont pas de nature propre indépendante et immuable — un arbre existe véritablement, grandit et subit les effets de son environnement, tout en dépendant de la graine, du sol, de l'eau, de la lumière et de nombreuses autres conditions. Il ne faut identifier ni la Coproduction conditionnée ni la Vacuité à une loi physique ou à une théorie quantique. **Taoïsme** : il étudie le Dao comme principe ou voie permettant de comprendre la formation et le changement de toutes choses ; le naturel (zìrán) souligne la spontanéité, l'auto-fonctionnement et la non-contrainte — il ne faut pas interpréter le Dao comme une entité physique ou une force scientifique établie. **Hindouisme** : l'Advaita Vedānta considère Brahman comme la réalité ultime, Atman et Brahman étant identiques au niveau ultime ; le Samkhya distingue Prakriti et Purusha comme deux principes fondamentaux — il ne faut pas fusionner toutes les écoles hindoues en une seule conception de la réalité."),
    ("p", "Le **judaïsme, le christianisme et l'islam** possèdent des traditions théologiques concernant la création et le maintien du monde par Dieu ; ces conceptions relèvent de la théologie et de la métaphysique et doivent être présentées avec exactitude dans leurs systèmes de croyance respectifs, sans être automatiquement traitées comme des conclusions scientifiques expérimentales. Le **confucianisme** s'intéresse au Ciel, au Dao, à l'Humanité, aux Rites et aux relations morales dans la vie sociale — son apport important est d'étendre l'étude de la réalité à la dimension humaine, aux institutions, à la culture, à la responsabilité et à l'ordre social. Voir [“Madhyamaka”](https://plato.stanford.edu/entries/madhyamaka/), [“Daoism”](https://plato.stanford.edu/entries/daoism/) et [“Creation and Conservation”](https://plato.stanford.edu/entries/creation-conservation/)."),
  ]),
  ("7. La réalité du point de vue de la science moderne", [
    ("p", "La science moderne étudie la réalité par des méthodes spécialisées, chacune ayant son champ, ses hypothèses et ses limites. **Cosmologie** : le modèle actuel décrit un univers en expansion, âgé d'environ 13,8 milliards d'années ; le modèle du Big Bang décrit l'évolution de l'univers depuis un état très chaud et dense, et il ne faut pas l'interpréter de façon simpliste comme la preuve que toute la réalité a été créée à partir du néant absolu à un moment déterminé. Les questions encore étudiées comprennent la phase la plus ancienne de l'univers, l'inflation cosmique, la matière noire, l'énergie noire et la nature de l'espace-temps. **Physique** : elle étudie la matière, les champs, l'énergie, le mouvement, l'interaction et la structure de l'espace-temps ; les théories modernes décrivent de nombreuses formes de mouvement et de changement avec des mécanismes différents — il ne faut identifier ni la matière à toute la réalité, ni l'énergie à la matière ordinaire, ni les phénomènes quantiques à des interprétations mystiques sans preuves. **Chimie** : elle étudie la composition, la structure, les propriétés et la transformation des substances : une réaction chimique peut modifier la structure des liaisons entre atomes et créer de nouvelles substances, tandis que les atomes sont conservés selon des principes appropriés — une forme de transformation au mécanisme spécialisé, non un modèle obligatoire pour tout changement."),
    ("p", "**Physique nucléaire** : les noyaux atomiques peuvent changer par absorption de particules, désintégration radioactive, fission ou fusion — par exemple ¹²C + ¹n → ¹³C + γ, où un noyau de carbone 12 absorbe un neutron pour former du carbone 13 et émet un photon gamma, montrant qu'un changement de structure nucléaire peut former un autre isotope du même élément. Les réactions nucléaires dépendent du type de noyau, de l'état, de l'énergie, du canal de réaction et de la probabilité d'occurrence ; elles ne peuvent toutes être réduites à un seul seuil quantitatif. **Biologie** : elle étudie la vie du niveau moléculaire et cellulaire aux organismes, aux populations et aux écosystèmes ; les organismes se forment, se maintiennent, s'adaptent, se reproduisent et mettent fin à leur vie dans des conditions déterminées, et l'évolution biologique n'est pas un processus au but prédéterminé ni toujours orienté vers la perfection. **Psychologie et sciences cognitives** : elles étudient la sensation, la perception, la mémoire, l'émotion, l'apprentissage, le langage et la décision ; l'expérience subjective est un objet d'étude véritable, même si les mécanismes et la nature de la conscience comportent encore de nombreuses questions non résolues. **Sciences sociales** : elles étudient le pouvoir, les institutions, le droit, la monnaie, le langage, la culture et les relations sociales — de nombreux phénomènes n'existent pas indépendamment de l'activité humaine, mais une fois formés, ils produisent des effets réels sur les individus et les communautés. Voir [NASA, “Overview of the Universe”](https://science.nasa.gov/universe/overview/) et [Berkeley Lab sur DESI 2025](https://newscenter.lbl.gov/2025/03/19/new-desi-results-strengthen-hints-that-dark-energy-may-evolve/)."),
  ]),
  ("8. Réalité naturelle et réalité sociale", [
    ("p", "La **réalité naturelle** comprend les entités, les processus et les phénomènes existant dans la nature, indépendamment du fait que les êtres humains les créent ou les reconnaissent : montagnes, océans, planètes, climat, processus géologiques et évolution biologique. La **réalité sociale** comprend les relations, les institutions, les conventions, les valeurs, les rôles et les activités formés dans la vie communautaire : monnaie, frontières nationales, droit, organisations, langage et systèmes d'éducation. Un billet de banque n'a pas de valeur économique simplement à cause de son matériau en papier ou en polymère — sa valeur est liée à un système de conventions, de confiance, de droit et d'activité économique ; une organisation n'est pas simplement un ensemble d'individus, elle comprend aussi des rôles, une autorité, des responsabilités, des procédures et des relations de coordination. Les êtres humains font partie de la nature tout en créant et en maintenant de nombreuses structures sociales : l'activité sociale est soumise à certaines conditions naturelles et biologiques et peut, inversement, transformer l'environnement naturel. Il ne faut donc pas étudier la réalité naturelle et la réalité sociale comme deux mondes complètement séparés."),
  ]),
  ("9. La Loi du mouvement et de la transformation de la Réalité", [
    ("p", "C'est le contenu central de la généralisation de la réalité par CarboEvera. La réalité n'est pas un ensemble de choses immobiles et séparées existant hors de toute condition : les entités et les systèmes existent dans certaines conditions, avec certaines propriétés, certains états et certaines relations ; ils peuvent interagir, subir des effets, maintenir leur état ou traverser différents changements. Ces changements peuvent modifier les propriétés, l'état, la structure, les relations ou le mode d'existence d'un système ; dans des conditions appropriées, un état peut être maintenu, un autre état peut se former, une structure peut se réorganiser et un mode d'existence peut prendre fin. Pour étudier la loi, CarboEvera utilise quatre aspects d'analyse — **A. Existence et structure** : quelles entités existent, et quelles sont les composantes, les propriétés, les états et la structure qui maintiennent le système ; **B. Conditions et relations** : dans quelles conditions le système existe-t-il, quels facteurs internes et externes l'influencent, et comment ses composantes sont-elles liées et interagissent-elles ; **C. Mouvement et changement** : quelles grandeurs, propriétés, états ou relations changent, quel mécanisme produit le changement, et le changement est-il continu, discontinu, cyclique ou probabiliste ; **D. Transformation et état suivant** : la structure existante est-elle maintenue, dans quelles conditions un nouvel état apparaît-il, quelles composantes sont conservées, modifiées ou perdues, et le mode d'existence antérieur continue-t-il ou prend-il fin. Ces quatre aspects forment un cadre d'analyse, non quatre étapes obligatoires par lesquelles tout phénomène devrait passer."),
    ("p", "**Le mouvement n'est pas identique à la transformation** : un système peut se mouvoir tout en maintenant sa structure de base — la Terre orbite autour du Soleil, les molécules subissent une vibration thermique, un écosystème maintient un équilibre dynamique pendant une période ; tout mouvement ne fait pas naître un nouveau mode d'existence. **Le changement n'est pas identique au progrès** : un système peut devenir plus stable, plus complexe mais moins durable, s'adapter à un nouvel environnement, se dégrader, se désintégrer ou former une nouvelle structure — rien ne permet de supposer que le nouvel état est toujours meilleur que le précédent. **La transformation n'est pas identique à l'effacement complet de l'ancien** : certaines composantes sont conservées, certaines sont modifiées et certaines n'existent plus dans la structure antérieure — les atomes se réarrangent en molécules différentes, les caractéristiques d'une population changent au fil de nombreuses générations, une institution prend fin mais certaines de ses règles sont héritées dans une nouvelle structure ; il faut déterminer précisément ce qui est maintenu, ce qui change et ce qui prend fin."),
    ("p", "**Le rôle des conditions et des seuils** : certains processus de changement se produisent lorsque des grandeurs atteignent une certaine limite — lorsque la pression dans un ballon dépasse l'endurance du matériau, sa paroi peut se déchirer — mais le résultat dépend aussi de l'épaisseur du matériau, de la qualité de la structure, de la température, des fissures et de la distribution des contraintes ; toute transformation n'a pas un seuil quantitatif simple, et certains processus dépendent principalement de la structure, du mécanisme de réaction, des conditions environnementales ou de la probabilité. **La diversité des mécanismes de mouvement** : la loi fondamentale ne remplace pas les mécanismes spécialisés — la physique étudie le mouvement, les champs et l'interaction physique ; la chimie étudie les réactions et les changements de structure des substances ; la biologie étudie la vie, l'hérédité, la sélection et l'évolution ; les sciences sociales étudient la formation, le maintien et le changement des institutions, des relations et des comportements communautaires. Tous ces domaines sont placés dans le cadre général du mouvement et de la transformation, mais cela ne leur donne pas un mécanisme spécifique commun. La loi aide CarboEvera à étudier non seulement ce qui existe, mais aussi les conditions de sa formation, les facteurs qui le maintiennent, les relations et interactions qui le modifient, les mécanismes conduisant à un nouvel état, les conditions mettant fin à un mode d'existence et les composantes héritées — l'axe de pensée reliant les domaines de connaissance de CarboEvera."),
  ]),
  ("10. Malentendus à éviter", [
    ("ul", ["**1. La réalité n'est que ce que les êtres humains voient — incorrect.** De nombreux phénomènes ne peuvent être observés directement par les sens, mais peuvent être étudiés au moyen d'instruments, de signes, d'expériences et de raisonnements.", "**2. Ce que les êtres humains ne connaissent pas encore n'existe pas — incorrect.** Les limites de la cognition ne sont pas identiques aux limites de la réalité.", "**3. Tout existe indépendamment d'un sujet — incorrect.** L'expérience subjective et de nombreux phénomènes sociaux dépendent de sujets, d'activités et de conventions.", "**4. Tout ce qui est imaginé existe comme entité physique — incorrect.** Un personnage fictif peut exister comme contenu de pensée, œuvre ou objet culturel, mais cela ne prouve pas qu'il existe comme organisme indépendant dans le monde physique.", "**5. Tout mouvement conduit à une transformation — incorrect.** Un système peut se mouvoir tout en maintenant sa structure de base.", "**6. Toute transformation est un développement ou un progrès — incorrect.** La transformation peut conduire à l'adaptation, à la dégradation, à la désintégration, à la formation ou à la fin.", "**7. Tout changement provient d'une accumulation quantitative — incorrect.** Le changement peut concerner des grandeurs, la structure, les conditions, l'interaction, le mécanisme ou la probabilité.", "**8. Tout change par le même mécanisme — incorrect.** Les sciences identifient différents mécanismes spécialisés.", "**9. La loi fondamentale de CarboEvera remplace toute loi scientifique — incorrect.** Cette loi est une généralisation philosophique au niveau fondamental et ne remplace pas les lois et théories spécialisées.", "**10. Un modèle décrivant la réalité est la réalité elle-même — incorrect.** Un modèle est un outil de représentation sélective, non l'ensemble de l'objet décrit.", "**11. Ce que la science n'a pas encore expliqué doit relever du surnaturel — sans fondement.** Une lacune dans la connaissance est une raison de poursuivre la recherche, non une preuve confirmant automatiquement une hypothèse."]),
  ]),
  ("11. Champ et limites de la définition et de la loi", [
    ("p", "La définition de la Réalité est une définition générale au niveau philosophique, établissant un champ d'étude commun ; elle ne remplace pas les définitions et méthodes spécialisées de la physique, de la chimie, de la biologie, de la psychologie, des sciences sociales ou des sciences des religions. La Loi du mouvement et de la transformation de la Réalité est une généralisation philosophique sur le mouvement et le changement de la réalité ; la loi ne détermine pas par elle-même la vitesse de changement d'un système, un mécanisme physique ou chimique spécifique, le seuil de transition d'état dans chaque phénomène, la probabilité d'un événement, la direction de développement de tout système ou l'état futur d'une entité déterminée — ces questions doivent être étudiées avec une théorie, des preuves et des méthodes appropriées."),
    ("p", "CarboEvera ne considère pas cette définition comme la réponse finale aux débats sur le mode d'existence des objets mathématiques ; la possibilité non réalisée et sa relation à l'existence ; la nature et les mécanismes de la conscience ; le caractère fondamental de l'espace-temps ; la relation entre les lois naturelles et les modèles décrivant ces lois ; ou l'existence possible d'une réalité ultime indépendante de toutes les conditions et relations. Ces questions doivent être développées dans des articles Wiki séparés, avec leur statut épistémique et leurs preuves correspondants."),
  ]),
  ("12. Principes fondamentaux de CarboEvera", [
    ("ul", ["**1. Respecter l'existence** — ne pas faire de la compréhension humaine une condition pour que les choses existent.", "**2. Englober la réalité** — ne pas limiter la réalité aux objets tangibles, à l'observation directe ou à ce qui a déjà été découvert.", "**3. Distinguer la réalité de la description** — ne pas identifier l'objet d'étude au modèle qui le représente.", "**4. Respecter les preuves** — les conclusions sur la réalité doivent reposer sur des fondements appropriés au domaine d'étude.", "**5. Reconnaître les conditions** — étudier les choses dans leurs conditions et circonstances d'existence déterminées.", "**6. Reconnaître les relations et l'interaction** — ne pas supposer que les entités existent isolément.", "**7. Distinguer l'objectif et le subjectif** — ne pas transformer l'expérience personnelle en vérité universelle, sans nier l'expérience véritable d'un sujet.", "**8. Reconnaître le mouvement et la transformation** — étudier aussi bien le maintien, le changement, la formation et la fin des états d'existence.", "**9. Ne pas absolutiser la connaissance actuelle** — les modèles et les conclusions doivent être ajustés lorsque de meilleures preuves apparaissent.", "**10. Rester dans les limites de la connaissance** — ne pas confondre philosophie, science et religion ; ne pas transformer l'inconnu en connu."]),
  ]),
  ("13. Perspective de synthèse de CarboEvera", [
    ("p", "La réalité n'est pas une image statique de choses placées côte à côte. Tout ce qui existe possède des conditions d'existence déterminées ; les entités et les systèmes ont des propriétés, des états, des structures et des relations, et peuvent interagir, se maintenir, changer, se former ou prendre fin dans des conditions déterminées. Une étoile se forme, brille et évolue ; un atome peut participer à une réaction ; une cellule peut croître et se diviser ; un organisme peut s'adapter à son environnement ; une société peut former des institutions, changer son ordre et construire de nouvelles structures — ces phénomènes diffèrent par leur composition, leur échelle et leur mécanisme, mais appartiennent tous à l'étude de l'existence et du mouvement de la réalité."),
    ("p", "Les êtres humains ne se tiennent pas non plus hors de la réalité pour l'observer : nous naissons dans la nature, existons grâce à des conditions physiques et biologiques et formons notre cognition par l'expérience, l'interaction et la vie sociale ; l'activité cognitive et l'action humaines sont elles-mêmes des processus se déroulant dans la réalité. Comprendre la réalité, ce n'est pas seulement reconnaître ce qui existe, mais aussi étudier les conditions qui le maintiennent, les relations qui l'affectent et les processus qui peuvent changer son mode d'existence. **La réalité n'a pas besoin de notre accord pour exister. La réalité ne cesse pas non plus de se mouvoir simplement parce que les êtres humains ne l'ont pas encore reconnue.** Pour comprendre la réalité, les êtres humains ont besoin d'honnêteté envers les preuves, de prudence dans le raisonnement et de disposition à ajuster une cognition inadaptée. C'est le point de départ de CarboEvera : **Understanding Reality, Exploring Existence.**"),
  ]),
  ("14. Système de terminologie associée", [
    ("p", "REALITY — l'ensemble de ce qui existe et se produit véritablement. EXISTENCE (planned) — l'aspect ou la condition d'exister. ENTITY (planned) — ce qui existe et peut être identifié ou distingué. SUBJECT — une entité dans le rôle d'expérimenter, de connaître ou d'agir. OBJECT (planned) — ce vers quoi l'on se dirige dans une relation ou une activité. PROPERTY (planned) — une caractéristique d'une entité ou d'un système. STATE (planned) — une condition à un moment déterminé et dans des conditions déterminées. EVENT (planned) — ce qui se produit véritablement. PROCESS (planned) — une suite de développements dans le temps. RELATION (planned) — un lien entre des composantes. INTERACTION (planned) — l'action des composantes les unes sur les autres. CONDITION (planned) — les facteurs influençant l'existence et le changement. MOTION (planned) — le fonctionnement et le changement dans le temps. CHANGE (planned) — le fait de devenir différent sous un ou plusieurs aspects. TRANSFORMATION (planned) — un changement conduisant à un état, une structure ou un mode d'existence différent. OBJECTIVE REALITY (planned) — ce qui ne dépend pas de la cognition d'un sujet particulier. SUBJECTIVE EXPERIENCE (planned) — une expérience liée à un sujet. COGNITION (planned) — le processus de formation d'une compréhension. KNOWLEDGE (planned) — une compréhension accumulée et vérifiée. MODEL (planned) — une représentation sélective d'une partie de la réalité. Les termes n'appartiennent pas au même niveau de classification : certains décrivent des aspects de l'existence, certains décrivent des processus, certains définissent des rôles dans les relations et certains relèvent de l'activité cognitive. Les articles Wiki fondamentaux associés — EXISTENCE, ENTITY, SUBJECT, OBJECT, PROPERTY, STATE, PROCESS, RELATION, MOTION, TRANSFORMATION — ne sont liés que lorsque l'article Wiki correspondant a été construit et établi ; les termes prévus sans article propre ne reçoivent pas de faux liens."),
  ]),
 ],
 "related": "Termes ayant un article",
 "relative": "Relatif", "absolute": "Absolu", "good": "Bon", "bad": "Mauvais",
 "good_luck": "Bonne chance", "bad_luck": "Malchance", "subject": "Sujet",
 "wiki_hub": "Système de connaissances Wiki", "learn_physics": "Apprendre la physique",
 "references": "15. Références et lectures complémentaires",
 "discussion": "Participer à la discussion", "invite": "Envoyer un contre-exemple ou corriger une source",
 "history": "16. Informations de gouvernance et historique de la définition",
 "versions": "Canonical term: REALITY · Vietnamese term: HIỆN THỰC · ID: CE-CON-000007 · Version proposée : 1.2 · Status: Proposed – Ouvert à la critique · Domaines principaux : Philosophy / Ontology · Definition type: CarboEvera Original Definition. Contenu établi — définition originale : “La réalité est l'ensemble de ce qui existe véritablement et de ce qui se produit véritablement, comprenant les entités, les propriétés, les états, les événements et les processus, ainsi que les relations, les interactions et les influences mutuelles entre eux.” Loi fondamentale : “Loi du mouvement et de la transformation de la réalité.” Règles d'interprétation : la définition de la Réalité établit le champ du concept et n'est pas identique à la cognition qu'on en a ; la Loi du mouvement et de la transformation est la généralisation fondamentale de CarboEvera sur le mouvement et le changement de la réalité ; les lois spécialisées continuent d'être étudiées et utilisées dans leurs champs respectifs ; les généralisations philosophiques ne doivent pas être transformées en conclusions scientifiques expérimentales sans fondement ; les articles Wiki spécialisés peuvent élargir et clarifier, mais ne doivent pas modifier arbitrairement la définition originale ; tout contenu controversé doit être marqué selon son statut épistémique correct ; toute modification de la définition doit comporter un historique de versions, des raisons et le contenu ajusté. Historique des versions — 1.0 : proposition de la définition originale de la Réalité ; 1.1 : élargissement de la structure, des écoles philosophiques, de la science et des religions ; 1.2 : proposition d'une mise à niveau complète, faisant de la Loi du mouvement et de la transformation de la réalité l'axe fondamental traversant l'article. Note sur le code du terme : CE-CON-000007 est conservé selon le registre canonique ; CE-CON-000001 n'est pas réutilisé car ce code a déjà été attribué à un autre terme. CarboEvera – Understanding Reality, Exploring Existence.",
 "principle": "**Déclaration éditoriale de CarboEvera. Respecter l'existence. Respecter les preuves. Reconnaître les conditions. Comprendre le mouvement. Suivre la transformation. Distinguer le connu de l'inconnu. Être prêt à réviser la cognition lorsque de meilleurs fondements apparaissent.**",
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
    """Render the V1.2 article body in the shared reader shell."""
    t = TEXT[lang]

    _counter = [0]

    def heading(title, extra=""):
        _counter[0] += 1
        return _heading(title, _counter[0], extra)

    _toc_titles = ([t["definition"]] + [s[0] for s in t["sections"]]
                   + [t["related"], t["references"], t["discussion"],
                      t["history"]])

    result = [
        f"<p>{escape(t['domains'])}</p>",
        f"<p><strong>{escape(t['status'])}</strong></p>",
        heading(t["definition"]),
        f'<p id="definition">{escape(DEFINITION[lang])}</p>',
        f"<p>{escape(concept_id)} · Version {VERSION} · CarboEvera</p>",
        f"<p><strong>{escape(t['law_label'])}</strong></p>",
        f'<p id="foundational-law">{escape(LAW[lang])}</p>',
        '<figure><img src="/wiki/assets/reality.webp" '
        f'alt="{escape(t["alt"], quote=True)}" width="1152" height="864" '
        'loading="lazy" style="max-width:100%;height:auto;border-radius:14px">'
        f"<figcaption>{escape(t['caption'])}</figcaption></figure>",
        toc(lang, _toc_titles),
        paragraphs(t["central"]),
    ]
    for title, blocks in t["sections"]:
        result.append(heading(title))
        for kind, value in blocks:
            if kind == "h3":
                result.append(f"<h3>{escape(value)}</h3>")
            elif kind == "ul":
                result.append("<ul>" + "".join(
                    f"<li>{_inline(i)}</li>" for i in value) + "</ul>")
            elif any(k in title.lower() for k in
                     ("thuật ngữ", "terminology", "terminologie", "termes liés")):
                result.append(terminology_table(lang, value))
            else:
                result.append(paragraphs(value))
    result.extend([
        heading(t["related"]),
        f'<p><a data-ce-concept-id="CE-CON-000008" href="/{lang}/wiki/subject/">{escape(t["subject"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000005" href="/{lang}/wiki/relative/">{escape(t["relative"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000006" href="/{lang}/wiki/absolute/">{escape(t["absolute"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000003" href="/{lang}/wiki/good/">{escape(t["good"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000004" href="/{lang}/wiki/bad/">{escape(t["bad"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000001" href="/{lang}/wiki/good-luck/">{escape(t["good_luck"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000002" href="/{lang}/wiki/bad-luck/">{escape(t["bad_luck"])}</a> · '
        f'<a href="/{lang}/wiki/">{escape(t["wiki_hub"])}</a> · '
        f'<a href="/{lang}/learn/physics/">{escape(t["learn_physics"])}</a></p>',
    ])
    if story_links:
        result.extend(f"<p>{s}</p>" for s in story_links)
    result.append(heading(t["references"]))
    result.append("<ul>" + "".join(
        f'<li><a href="{escape(url, quote=True)}">{escape(title)}</a></li>'
        for title, url in SOURCES) + "</ul>")
    result.extend([
        heading(t["discussion"], ' class="wiki-interactive"'),
        f'<p class="wiki-interactive"><a href="#wiki-discussion">{escape(t["invite"])}</a></p>',
        heading(t["history"]),
        paragraphs(t["versions"]),
        paragraphs(t["principle"]),
    ])
    return "".join(result)

