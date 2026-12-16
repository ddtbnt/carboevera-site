"""CarboEvera Observatory / Tan man registry: one record per story.

Adding a story = 1 record here + its article text; hub, counts, filters,
search shards and related links are generated from these records.
Scale rule: <=500 records one shard per language; >500 split by domain;
>5000 chunk domain shards at 1000 records. Hub loads manifest first and
only the shards a filter needs, never the whole catalogue at once.
"""
import json, re, unicodedata

DOMAINS = {
 "PERCEPTION": {"vi":("Nhận thức","Chúng ta nhìn, biết, tin và hiểu thế giới như thế nào?"),
  "en":("Perception","How do we see, know, believe and understand the world?"),
  "fr":("Perception","Comment voyons-nous, savons-nous et comprenons-nous le monde ?")},
 "RELATIONSHIPS": {"vi":("Quan hệ","Sự vật và con người tác động, phụ thuộc lẫn nhau ra sao?"),
  "en":("Relationships","How do things and people affect and depend on one another?"),
  "fr":("Relations","Comment les êtres et les choses s'influencent-ils ?")},
 "CHANGE": {"vi":("Thời gian & biến đổi","Vì sao sự vật vận động, phát triển, suy thoái hoặc ổn định?"),
  "en":("Time & Change","Why do things move, grow, decline or stay stable?"),
  "fr":("Temps & changement","Pourquoi les choses évoluent-elles ou restent-elles stables ?")},
 "VALUES": {"vi":("Giá trị & đánh giá","Dựa trên tiêu chí nào ta gọi điều gì là tốt, xấu, đúng, sai hay công bằng?"),
  "en":("Values & Judgement","By what criteria do we call something good, bad, right, wrong or fair?"),
  "fr":("Valeurs & jugement","Selon quels critères jugeons-nous le bien, le mal, le juste ?")},
 "SYSTEMS": {"vi":("Hệ thống & môi trường","Điều kiện, cấu trúc và môi trường định hình kết quả như thế nào?"),
  "en":("Systems & Environment","How do conditions, structures and environments shape outcomes?"),
  "fr":("Systèmes & environnement","Comment conditions et structures façonnent-elles les résultats ?")},
 "ACTION": {"vi":("Quyết định & hành động","Con người lựa chọn, hành động và chịu trách nhiệm trong những giới hạn nào?"),
  "en":("Decision & Action","How do people choose, act and take responsibility within limits?"),
  "fr":("Décision & action","Comment choisir et agir dans des limites données ?")},
}
# slug -> (primary, related, themes, wiki concept ids, planned concepts)
CLASSIFY = {
 "story-001":("SYSTEMS",["RELATIONSHIPS","ACTION"],["cause-chain","domino"],["CE-CON-000002","CE-CON-000005"],[]),
 "story-002":("PERCEPTION",["CHANGE","RELATIONSHIPS"],["detour","discovery","consequence"],["CE-CON-000001","CE-CON-000002","CE-CON-000005"],[]),
 "story-003":("RELATIONSHIPS",["VALUES","SYSTEMS"],["rain","perspective"],["CE-CON-000005","CE-CON-000001","CE-CON-000002"],[]),
 "story-004":("VALUES",["PERCEPTION"],["expectation","reward"],["CE-CON-000001","CE-CON-000003"],[]),
 "story-005":("PERCEPTION",["RELATIONSHIPS"],["idiom","language"],["CE-CON-000001"],[]),
 "story-006":("PERCEPTION",["SYSTEMS"],["coin","independence"],["CE-CON-000005"],["PROBABILITY"]),
 "story-007":("VALUES",["PERCEPTION"],["lucky-object","belief"],["CE-CON-000001"],[]),
 "story-008":("ACTION",["SYSTEMS"],["plan","uncertainty"],["CE-CON-000002","CE-CON-000006"],[]),
 "story-009":("ACTION",["CHANGE"],["persistence","trials"],["CE-CON-000001"],["PROBABILITY"]),
 "story-010":("VALUES",["PERCEPTION"],["ritual","socks"],["CE-CON-000001"],[]),
 "story-011":("VALUES",["RELATIONSHIPS"],["kindness","receipt"],["CE-CON-000003","CE-CON-000001"],[]),
 "story-012":("PERCEPTION",["VALUES"],["silver-lining","reframing"],["CE-CON-000002","CE-CON-000003"],[]),
 "story-013":("ACTION",["CHANGE"],["missed-bus","timing"],["CE-CON-000002"],[]),
 "story-014":("SYSTEMS",["PERCEPTION"],["algorithm","data"],["CE-CON-000001"],["SAMPLING_BIAS"]),
 "story-015":("ACTION",["VALUES"],["preparation","fortune"],["CE-CON-000001"],[]),
 "story-016":("RELATIONSHIPS",["VALUES"],["sharing","umbrella"],["CE-CON-000001","CE-CON-000003"],[]),
 "story-017":("SYSTEMS",["CHANGE"],["cascade","failure"],["CE-CON-000002"],[]),
 "story-018":("SYSTEMS",["VALUES","PERCEPTION"],["likes","attention"],["CE-CON-000002","CE-CON-000003"],[]),
 "story-019":("CHANGE",["ACTION"],["wish","tomorrow"],["CE-CON-000001"],[]),
 "story-020":("VALUES",["PERCEPTION","CHANGE"],["worst-day","reframing"],["CE-CON-000002","CE-CON-000003","CE-CON-000004"],[]),
}
QUESTIONS = {  # central question vi/en (+fr where translated)
 "story-001":("Một ngày hỏng liên tiếp là xui xẻo, hay một chuỗi nguyên nhân nối nhau?","Is a run of mishaps bad luck, or a chain of causes?","Une série d'ennuis est-elle de la malchance, ou une chaîne de causes ?"),
 "story-002":("Một chuyện không may có thể trở thành điều may mắn không — hay câu chuyện của nó chỉ chưa kết thúc?","Can an unlucky event become a lucky one — or is its story simply not finished yet?","Un événement malheureux peut-il devenir une chance — ou son histoire n'est-elle simplement pas encore terminée ?"),
 "story-003":("Cùng một cơn mưa, vì sao ba người thấy ba kết quả khác nhau?","Why does the same rain mean three different outcomes?"),
 "story-004":("Vũ trụ có nợ ta phần thưởng vì ta đã cố gắng?","Does the universe owe us a prize for trying?"),
 "story-005":("Một thành ngữ chúc may mắn hoạt động bằng ngôn ngữ hay bằng phép màu?","Does a lucky idiom work through language or magic?"),
 "story-006":("Đồng xu có nhớ những lần tung trước không?","Does a coin remember its past tosses?"),
 "story-007":("Hòn đá mang lại may mắn, hay mang lại sự tự tin?","Does the stone bring luck, or confidence?"),
 "story-008":("Kế hoạch hoàn hảo hỏng ở đâu: ở kế hoạch hay ở điều kiện?","Where does a perfect plan fail: in the plan or in the conditions?"),
 "story-009":("Thử một triệu lần thì may mắn còn là may mắn không?","After a million tries, is luck still luck?"),
 "story-010":("Đôi tất đỏ thay đổi kết quả, hay thay đổi người mang?","Do red socks change the outcome, or the wearer?"),
 "story-011":("Lòng tốt có cần hóa đơn để được ghi nhận?","Does kindness need a receipt to count?"),
 "story-012":("Viền bạc của đám mây là sự thật hay cách nhìn?","Is a silver lining a fact or a way of seeing?"),
 "story-013":("Lỡ một chuyến xe là mất mát, hay chỉ là một nhánh khác của ngày?","Is a missed bus a loss, or another branch of the day?"),
 "story-014":("Thuật toán có thể học được may mắn không?","Can an algorithm learn luck?"),
 "story-015":("Chuẩn bị tốt biến may mắn thành điều gì?","What does preparation turn luck into?"),
 "story-016":("Hai người cùng thắng dưới một chiếc ô bằng cách nào?","How can two people both win under one umbrella?"),
 "story-017":("Mọi chuyện cùng hỏng là ngẫu nhiên, hay hệ thống đã yếu sẵn?","When everything breaks at once, is it chance or a fragile system?"),
 "story-018":("Một triệu lượt thích đo giá trị gì?","What does a million likes actually measure?"),
 "story-019":("Điều ước cho ngày mai thay đổi hôm nay ra sao?","How does a wish for tomorrow change today?"),
 "story-020":("Ngày tồi tệ nhất có thể là ngày tuyệt vời theo tiêu chí nào?","By what criterion can the worst day be the best?"),
}
EXTRA_STORIES = [  # full Observatory articles added after the 20 migrated stories
 {"id":"OBS-000021","slug":"the-strange-shadow-in-the-garden","primary_domain":"PERCEPTION",
  "related_domains":["RELATIONSHIPS","VALUES"],
  "themes":["perspective","evidence","shadow"],
  "wiki_concepts":["CE-CON-000005","CE-CON-000006","CE-CON-000003","CE-CON-000004",
                   "CE-CON-000001","CE-CON-000002"],
  "planned_concepts":["OBJECTIVITY","SUBJECTIVITY","PERCEPTION","PAREIDOLIA",
                      "SAMPLING_BIAS","INDUCTIVE_REASONING"],
  "content_type":"story","status":"published","published":"2026-12-15","updated":"2026-12-15",
  "featured":True,"reading_minutes":9,"full":True,
  "image":{"src":"/observatory/assets/the-strange-shadow-in-the-garden.webp",
   "thumb":"/observatory/assets/the-strange-shadow-in-the-garden-thumb.webp",
   "og":"/observatory/assets/the-strange-shadow-in-the-garden.jpg",
   "width":1024,"height":768,
   "alt":{"vi":"Tranh đen trắng: chiếc bóng hình rồng khổng lồ trên tường vườn, Mẹ Hydra chỉ vào cành cây khô dưới đất cạnh chiếc đèn, nhóm trẻ nhìn theo ngạc nhiên.",
          "en":"Black-and-white illustration: a giant dragon-shaped shadow on a garden wall, Mother Hydra pointing at the dry branch on the ground beside the lamp while the children look on in amazement.",
          "fr":"Illustration en noir et blanc : une ombre géante en forme de dragon sur le mur du jardin, Mère Hydra montrant la branche sèche au sol près de la lampe, les enfants regardant avec étonnement."},
   "caption":{"vi":"Chiếc bóng hình rồng trên tường — và cành cây khô cạnh chiếc đèn là nguyên nhân thật.",
              "en":"The dragon-shaped shadow on the wall — and the dry branch beside the lamp that really cast it.",
              "fr":"L'ombre en forme de dragon sur le mur — et la branche sèche près de la lampe, sa vraie cause."}},
  "i18n":{
   "vi":{"title":"Chiếc bóng kỳ lạ trong khu vườn",
     "summary":"Một chiếc bóng trên tường thành quái vật, chim khổng lồ và rồng trong mắt mỗi người — cho tới khi cả nhóm lần theo ánh sáng và tìm thấy cành cây khô.",
     "question":"Cùng một chiếc bóng, vì sao mỗi người thấy một sinh vật khác nhau — và làm sao biết cách nhìn nào gần sự thật hơn?",
     "keywords":["perspective","evidence","shadow","perception"],
     "url":"/vi/observatory/the-strange-shadow-in-the-garden/"},
   "en":{"title":"The Strange Shadow in the Garden",
     "summary":"One shadow on a wall becomes a monster, a giant bird and a dragon in different eyes — until the group traces the light and finds a dry branch.",
     "question":"Why does the same shadow look like a different creature to each viewer — and how can we tell which reading is closer to the truth?",
     "keywords":["perspective","evidence","shadow","perception"],
     "url":"/en/observatory/the-strange-shadow-in-the-garden/"},
   "fr":{"title":"L'ombre étrange dans le jardin",
     "summary":"Une ombre sur un mur devient monstre, oiseau géant et dragon selon les yeux qui la regardent — jusqu'à ce que le groupe suive la lumière et trouve une branche sèche.",
     "question":"Pourquoi la même ombre ressemble-t-elle à une créature différente pour chaque observateur — et comment savoir quelle lecture est la plus proche de la vérité ?",
     "keywords":["perspective","evidence","shadow","perception"],
     "url":"/fr/observatory/the-strange-shadow-in-the-garden/"}}},
 {"id":"OBS-000022","slug":"the-kite-that-did-not-fly-as-planned","primary_domain":"ACTION",
  "related_domains":["RELATIONSHIPS","CHANGE"],
  "themes":["control","planning","adaptation","wind"],
  "wiki_concepts":["CE-CON-000005","CE-CON-000006","CE-CON-000001","CE-CON-000002",
                   "CE-CON-000003","CE-CON-000004"],
  "planned_concepts":[],
  "content_type":"story","status":"published","published":"2026-12-15","updated":"2026-12-15",
  "featured":True,"reading_minutes":8,"full":True,
  "image":{"src":"/observatory/assets/the-kite-that-did-not-fly-as-planned.webp",
   "thumb":"/observatory/assets/the-kite-that-did-not-fly-as-planned-thumb.webp",
   "og":"/observatory/assets/the-kite-that-did-not-fly-as-planned.jpg",
   "width":1024,"height":768,
   "alt":{"vi":"Tranh đen trắng: nhóm trẻ trong khu vườn với những chiếc diều nằm trên cỏ, một bạn cầm cuộn dây, Mẹ Hydra đứng phía sau, cây cối lặng gió.",
          "en":"Black-and-white illustration: children in a garden with kites resting on the grass, one holding the string spool, Mother Hydra standing behind them, the trees still in windless air.",
          "fr":"Illustration en noir et blanc : des enfants dans un jardin avec des cerfs-volants posés sur l'herbe, l'un tenant la bobine de fil, Mère Hydra debout derrière eux, les arbres immobiles sans vent."},
   "caption":{"vi":"Diều đã sẵn sàng, chỉ thiếu gió — phần chuẩn bị thuộc về ta, điều kiện thì không.",
              "en":"The kites are ready; only the wind is missing — preparation is ours, conditions are not.",
              "fr":"Les cerfs-volants sont prêts, il ne manque que le vent — la préparation nous appartient, pas les conditions."}},
  "i18n":{
   "vi":{"title":"Cánh diều không bay theo kế hoạch",
     "summary":"Năm chiếc diều chuẩn bị kỹ vẫn nằm trên cỏ vì trời lặng gió — cả nhóm học ranh giới giữa phần mình kiểm soát được và điều kiện bên ngoài.",
     "question":"Chuẩn bị kỹ đến đâu thì kết quả mới nằm trong tay ta — và phần nào vẫn thuộc về điều kiện bên ngoài?",
     "keywords":["control","planning","adaptation","wind"],
     "url":"/vi/observatory/the-kite-that-did-not-fly-as-planned/"},
   "en":{"title":"The Kite That Did Not Fly as Planned",
     "summary":"Five carefully prepared kites stay on the grass on a windless morning — the group learns the boundary between what they control and outside conditions.",
     "question":"How much preparation puts the outcome in our hands — and how much still belongs to outside conditions?",
     "keywords":["control","planning","adaptation","wind"],
     "url":"/en/observatory/the-kite-that-did-not-fly-as-planned/"},
   "fr":{"title":"Le cerf-volant qui n'a pas volé comme prévu",
     "summary":"Cinq cerfs-volants soigneusement préparés restent sur l'herbe un matin sans vent — le groupe découvre la frontière entre ce qu'il contrôle et les conditions extérieures.",
     "question":"Jusqu'où la préparation met-elle le résultat entre nos mains — et quelle part appartient encore aux conditions extérieures ?",
     "keywords":["control","planning","adaptation","wind"],
     "url":"/fr/observatory/the-kite-that-did-not-fly-as-planned/"}}},
 {"id":"OBS-000023","slug":"two-beans-and-two-gardens","primary_domain":"SYSTEMS",
  "related_domains":["CHANGE","RELATIONSHIPS"],
  "themes":["environment","adaptation","development"],
  "wiki_concepts":["CE-CON-000005","CE-CON-000006","CE-CON-000001","CE-CON-000002",
                   "CE-CON-000003","CE-CON-000004"],
  "planned_concepts":["ENVIRONMENT","ADAPTATION","DEVELOPMENT","NATURE_AND_NURTURE","SYSTEM","FEEDBACK"],
  "content_type":"story","status":"published","published":"2026-12-15","updated":"2026-12-15",
  "featured":True,"reading_minutes":8,"full":True,
  "image":{"src":"/observatory/assets/two-beans-and-two-gardens.webp",
   "thumb":"/observatory/assets/two-beans-and-two-gardens-thumb.webp",
   "og":"/observatory/assets/two-beans-and-two-gardens.jpg",
   "width":1024,"height":768,
   "alt":{"vi":"Tranh đen trắng: nhóm trẻ và Mẹ Hydra quanh chiếc bàn vườn, hai chậu đậu đánh số 1 và 2 — chậu 1 cây cao xanh tốt, chậu 2 cây nhỏ yếu hơn, sổ ghi chép và bình tưới bên cạnh.",
          "en":"Black-and-white illustration: the children and Mother Hydra around a garden table with two bean pots labelled 1 and 2 — pot 1 tall and green, pot 2 smaller and weaker, a notebook and watering can beside them.",
          "fr":"Illustration en noir et blanc : les enfants et Mère Hydra autour d'une table de jardin avec deux pots de haricot numérotés 1 et 2 — le pot 1 grand et vert, le pot 2 plus petit et plus faible, un carnet et un arrosoir à côté."},
   "caption":{"vi":"Hai chậu đậu 1 và 2: cùng hạt giống, khác điều kiện — cây lớn lên khác nhau.",
              "en":"Bean pots 1 and 2: the same seed, different conditions — the plants grow differently.",
              "fr":"Les pots de haricot 1 et 2 : la même graine, des conditions différentes — les plantes grandissent différemment."}},
  "i18n":{
   "vi":{"title":"Hai hạt đậu và hai khu vườn",
     "summary":"Hai hạt đậu giống hệt nhau lớn lên khác nhau trong hai điều kiện — cả nhóm học rằng môi trường định hình sự phát triển nhưng không quyết định duy nhất.",
     "question":"Hai hạt giống nhau lớn lên khác nhau: do bản thân hạt, do khu vườn — hay do quan hệ giữa cả hai?",
     "keywords":["environment","adaptation","development"],
     "url":"/vi/observatory/two-beans-and-two-gardens/"},
   "en":{"title":"Two Beans and Two Gardens",
     "summary":"Two identical bean seeds grow differently in two sets of conditions — the group learns that environment shapes development but does not decide it alone.",
     "question":"Two identical seeds grow differently: is it the seed itself, the garden — or the relationship between the two?",
     "keywords":["environment","adaptation","development"],
     "url":"/en/observatory/two-beans-and-two-gardens/"},
   "fr":{"title":"Deux haricots et deux jardins",
     "summary":"Deux graines de haricot identiques grandissent différemment dans deux conditions — le groupe apprend que l'environnement façonne le développement sans le décider seul.",
     "question":"Deux graines identiques grandissent différemment : est-ce la graine elle-même, le jardin — ou la relation entre les deux ?",
     "keywords":["environment","adaptation","development"],
     "url":"/fr/observatory/two-beans-and-two-gardens/"}}},
 {"id":"OBS-000024","slug":"the-small-stream-and-the-large-rock","primary_domain":"CHANGE",
  "related_domains":["SYSTEMS","ACTION"],
  "themes":["stability","change","persistence","erosion"],
  "wiki_concepts":["CE-CON-000005","CE-CON-000006","CE-CON-000001","CE-CON-000002",
                   "CE-CON-000003","CE-CON-000004"],
  "planned_concepts":["EROSION","ABRASION","WEATHERING","PERSISTENCE","FEEDBACK"],
  "content_type":"story","status":"published","published":"2026-12-16","updated":"2026-12-16",
  "featured":True,"reading_minutes":8,"full":True,
  "image":{"src":"/observatory/assets/the-small-stream-and-the-large-rock.webp",
   "thumb":"/observatory/assets/the-small-stream-and-the-large-rock-thumb.webp",
   "og":"/observatory/assets/the-small-stream-and-the-large-rock.jpg",
   "width":1024,"height":768,
   "alt":{"vi":"Tranh đen trắng: bác thợ đá ngồi bên suối chỉ vào rãnh nước trên tảng đá lớn, Carbo và các bạn quây quanh quan sát, Byte ghi chép.",
          "en":"Black-and-white illustration: the stonemason sits by the stream pointing at the water groove on the large rock while Carbo and friends gather around, Byte taking notes.",
          "fr":"Illustration en noir et blanc : le tailleur de pierre assis près du ruisseau montre la rainure d'eau sur le grand rocher, Carbo et ses amis autour, Byte prenant des notes."},
   "caption":{"vi":"Bác thợ đá chỉ rãnh nước trên tảng đá: tác động nhỏ, duy trì đủ lâu, để lại dấu vết rõ ràng.",
              "en":"The stonemason points to the groove in the rock: a small effect, sustained long enough, leaves a clear mark.",
              "fr":"Le tailleur de pierre montre la rainure dans la pierre : un petit effet, entretenu assez longtemps, laisse une trace claire."}},
  "i18n":{
   "vi":{"title":"Dòng nước nhỏ và tảng đá lớn",
     "summary":"Một dòng suối nhỏ, một rãnh đá và câu tục ngữ Nước chảy đá mòn — cả nhóm học rằng thay đổi cần tác động thật, điều kiện phù hợp và thời gian đủ lâu.",
     "question":"Một tác động nhỏ đến mức không nhìn thấy trong một buổi chiều, vì sao sau nhiều năm lại để lại dấu vết rõ ràng — và khi nào lặp lại mãi vẫn không tạo ra thay đổi?",
     "keywords":["stability","change","persistence","erosion"],
     "url":"/vi/observatory/the-small-stream-and-the-large-rock/"},
   "en":{"title":"The Small Stream and the Large Rock",
     "summary":"A small stream, a groove in the rock, and the proverb that flowing water wears away stone — the group learns that change needs a real effect, suitable conditions, and enough time.",
     "question":"How can an effect too small to see in one afternoon leave a clear mark after many years — and when does endless repetition still create no change?",
     "keywords":["stability","change","persistence","erosion"],
     "url":"/en/observatory/the-small-stream-and-the-large-rock/"},
   "fr":{"title":"Le petit ruisseau et le grand rocher",
     "summary":"Un petit ruisseau, une rainure dans la pierre et le proverbe de l'eau qui use la pierre — le groupe apprend que le changement demande un effet réel, des conditions favorables et assez de temps.",
     "question":"Comment un effet trop petit pour être vu en un après-midi peut-il laisser une trace claire après de nombreuses années — et quand la répétition sans fin ne crée-t-elle toujours aucun changement ?",
     "keywords":["stability","change","persistence","erosion"],
     "url":"/fr/observatory/the-small-stream-and-the-large-rock/"}}},
 {"id":"OBS-000025","slug":"three-generations-and-the-small-workshop","primary_domain":"CHANGE",
  "related_domains":["SYSTEMS","VALUES"],
  "themes":["inheritance","accumulation","adaptation","generations"],
  "wiki_concepts":["CE-CON-000005","CE-CON-000006","CE-CON-000001","CE-CON-000002",
                   "CE-CON-000003","CE-CON-000004"],
  "planned_concepts":["PERSISTENCE","CUMULATIVE_EFFECT","INHERITANCE","ADAPTATION",
                      "DEVELOPMENT","SOCIAL_MOBILITY"],
  "content_type":"story","status":"published","published":"2026-12-16","updated":"2026-12-16",
  "featured":True,"reading_minutes":9,"full":True,
  "image":{"src":"/observatory/assets/three-generations-and-the-small-workshop.webp",
   "thumb":"/observatory/assets/three-generations-and-the-small-workshop-thumb.webp",
   "og":"/observatory/assets/three-generations-and-the-small-workshop.jpg",
   "width":1024,"height":768,
   "alt":{"vi":"Tranh đen trắng: bên trong cái xưởng gỗ, người thợ đứng bên bàn làm việc, Carbo và các bạn ngắm thuyền gỗ cùng đồ chơi xếp hình, Byte ghi chép.",
          "en":"Black-and-white illustration: inside the wooden workshop, the craftsman stands at his workbench while Carbo and friends admire a wooden boat and building toys, Byte taking notes.",
          "fr":"Illustration en noir et blanc : à l'intérieur de l'atelier de menuiserie, l'artisan se tient près de son établi pendant que Carbo et ses amis admirent un bateau en bois et des jeux de construction, Byte prenant des notes."},
   "caption":{"vi":"Trong cái xưởng nhỏ: kỹ thuật của ông, máy móc của bố và ý tưởng mới của chú cùng nằm trên một bàn làm việc.",
              "en":"Inside the small workshop: the grandfather's technique, the father's machines and the son's new ideas share one workbench.",
              "fr":"Dans le petit atelier : la technique du grand-père, les machines du père et les idées nouvelles du fils partagent le même établi."}},
  "i18n":{
   "vi":{"title":"Ba thế hệ và cái xưởng nhỏ",
     "summary":"Một xưởng gỗ qua ba thế hệ: ông gây dựng, bố mở rộng rồi gặp khó, chú kế thừa có chọn lọc và đổi mới — bài cuối loạt năm bài Tương đối – Tuyệt đối.",
     "question":"Một gia đình duy trì thành quả qua nhiều thế hệ bằng cách nào — và vì sao hoàn cảnh giàu nghèo không phải định mệnh của ba đời?",
     "keywords":["inheritance","accumulation","adaptation","generations"],
     "url":"/vi/observatory/three-generations-and-the-small-workshop/"},
   "en":{"title":"Three Generations and the Small Workshop",
     "summary":"A woodworking workshop across three generations: the grandfather builds it, the father expands then struggles, the son inherits selectively and renews — the last of five Relative – Absolute stories.",
     "question":"How does a family sustain its achievements across generations — and why is being rich or poor not a three-generation destiny?",
     "keywords":["inheritance","accumulation","adaptation","generations"],
     "url":"/en/observatory/three-generations-and-the-small-workshop/"},
   "fr":{"title":"Trois générations et le petit atelier",
     "summary":"Un atelier de menuiserie sur trois générations : le grand-père le bâtit, le père le développe puis traverse des difficultés, le fils hérite de façon sélective et renouvelle — la dernière des cinq histoires Relatif – Absolu.",
     "question":"Comment une famille maintient-elle ses réussites au fil des générations — et pourquoi richesse ou pauvreté ne sont-elles pas un destin de trois générations ?",
     "keywords":["inheritance","accumulation","adaptation","generations"],
     "url":"/fr/observatory/three-generations-and-the-small-workshop/"}}}]

CONCEPT_SLUG = {"CE-CON-000001":"good-luck","CE-CON-000002":"bad-luck","CE-CON-000003":"good",
 "CE-CON-000004":"bad","CE-CON-000005":"relative","CE-CON-000006":"absolute"}
CONCEPT_LABEL = {"CE-CON-000001":("May mắn","Good Luck","La chance"),"CE-CON-000002":("Xui xẻo","Bad Luck","La malchance"),
 "CE-CON-000003":("Tốt","Good","Le bien"),"CE-CON-000004":("Xấu","Bad","Le mal"),
 "CE-CON-000005":("Tương đối","Relative","Relatif"),"CE-CON-000006":("Tuyệt đối","Absolute","Absolu")}

def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn").replace("đ","d")

STORY_IMAGES = {  # migrated stories with a cover illustration (mid-story anchor)
 "story-001": {"src": "/observatory/assets/story-001.webp",
  "thumb": "/observatory/assets/story-001-thumb.webp",
  "og": "/observatory/assets/story-001.jpg", "width": 1024, "height": 768,
  "alt": {"vi": "Tranh đen trắng: trong khu vườn, chiếc lá khô đậu trên đầu Nitro, khăn giấy bay trong gió, Mẹ Hydra mỉm cười phía sau, Carbo, Byte và Oxy nhìn theo.",
          "en": "Black-and-white illustration: in the garden, a dry leaf lands on Nitro's head, a napkin flies in the wind, Mother Hydra smiles behind, Carbo, Byte and Oxy look on.",
          "fr": "Illustration en noir et blanc : dans le jardin, une feuille sèche se pose sur la tête de Nitro, une serviette vole au vent, Mère Hydra sourit derrière, Carbo, Byte et Oxy regardent."},
  "caption": {"vi": "Chiếc lá đậu trên đầu Nitro trong vườn — một trong những chuyện không may nối đuôi nhau hôm ấy.",
              "en": "The leaf lands on Nitro's head in the garden — one of that day's string of mishaps.",
              "fr": "La feuille se pose sur la tête de Nitro dans le jardin — l'une des mésaventures de cette journée."}},
 "story-002": {"src": "/observatory/assets/story-002.webp",
  "thumb": "/observatory/assets/story-002-thumb.webp",
  "og": "/observatory/assets/story-002.jpg", "width": 1024, "height": 768,
  "alt": {"vi": "Tranh đen trắng: trong phòng quan sát của trạm nhỏ, Carbo chỉ vào màn hình thiên hà xoáy, Oxy cầm máy ảnh, Byte ghi chép, Mẹ Hydra mỉm cười, bác Viễn cầm cờ-lê đứng bên cạnh.",
          "en": "Black-and-white illustration: inside the little station's observation room, Carbo points at a spiral galaxy on the screen, Oxy holds her camera, Byte takes notes, Mother Hydra smiles, and Uncle Vien stands beside them holding a wrench.",
          "fr": "Illustration en noir et blanc : dans la salle d'observation de la petite station, Carbo montre une galaxie spirale à l'écran, Oxy tient son appareil photo, Byte prend des notes, Mère Hydra sourit et l'oncle Viên se tient près d'eux, une clé à la main."},
  "caption": {"vi": "Màn hình vùng hình thành sao tại trạm của bác Viễn: chuyến đi đã lỡ, và điều khám phá mới, cùng tồn tại.",
              "en": "The star-forming region on the screen at Uncle Vien's station: the missed trip and the new discovery, side by side.",
              "fr": "La région de formation d'étoiles à l'écran, à la station de l'oncle Viên : le voyage manqué et la nouvelle découverte, côte à côte."}},
}
FULL_MD = {"story-001", "story-002"}  # migrated stories whose md carries Part I + Part II

def build_records(kr_stories, published_meta):
    """kr_stories: knowledge-review stories list; published_meta: slug->{lang:[title,desc]}"""
    records = []
    for i, s in enumerate(kr_stories, 1):
        slug = f"story-{i:03d}"
        primary, related, themes, concepts, planned = CLASSIFY[slug]
        full = slug in published_meta
        rec = {"id": f"OBS-{i:06d}", "slug": slug, "primary_domain": primary,
               "related_domains": related, "themes": themes, "wiki_concepts": concepts,
               "planned_concepts": planned, "content_type": "story",
               "status": "published" if full else "review",
               "published": "2026-12-15", "updated": "2026-12-15",
               "featured": slug in ("story-001","story-002","story-003"),
               "reading_minutes": 10 if slug == "story-002" else (8 if slug in FULL_MD else (6 if full else 2)), "i18n": {}}
        if slug in FULL_MD: rec["full"] = True; rec["updated"] = "2026-12-16"
        if slug in STORY_IMAGES: rec["image"] = STORY_IMAGES[slug]
        q = QUESTIONS[slug]
        for li, lang in enumerate(("vi","en","fr")):
            if lang == "fr" and not full:
                continue
            if full:
                title, summary = published_meta[slug][lang]
            else:
                title = s[1] if lang == "vi" else s[0]
                text = s[4] if lang == "vi" else s[3]
                summary = text.split(". ")[0].strip() + "."
            rec["i18n"][lang] = {"title": title, "summary": summary,
                "question": q[li] if li < len(q) else q[1],
                "keywords": themes + [primary.lower()],
                "url": f"/{lang}/observatory/{slug}/"}
        records.append(rec)
    import copy
    records.extend(copy.deepcopy(EXTRA_STORIES))
    return records

def validate(records):
    ids, slugs = set(), set()
    for r in records:
        assert re.fullmatch(r"OBS-\d{6}", r["id"]) and r["id"] not in ids, r["id"]
        assert r["slug"] not in slugs, r["slug"]
        ids.add(r["id"]); slugs.add(r["slug"])
        assert r["primary_domain"] in DOMAINS
        assert all(d in DOMAINS and d != r["primary_domain"] for d in r["related_domains"])
        assert all(c in CONCEPT_SLUG for c in r["wiki_concepts"]), r
        assert r["i18n"], r["slug"]
        img = r.get("image")
        if img:  # cover image standard: assets path + alt/caption per language
            assert img["src"].startswith("/observatory/assets/"), r["slug"]
            assert img["thumb"].startswith("/observatory/assets/"), r["slug"]
            assert img["width"] > 0 and img["height"] > 0, r["slug"]
            for lang in r["i18n"]:
                assert img["alt"].get(lang) and img["caption"].get(lang), (r["slug"], lang)
    return True

def shard_records(records, lang):
    """Return {shard_name: [public records]} for one language, scale-aware."""
    pub = []
    for r in records:
        if lang not in r["i18n"]:
            continue
        x = {k: r[k] for k in ("id","slug","primary_domain","related_domains","themes",
             "wiki_concepts","planned_concepts","content_type","status","published",
             "updated","featured","reading_minutes")}
        x.update(r["i18n"][lang])
        if r.get("image"):
            img = r["image"]
            x["image"] = {"src": img["src"], "thumb": img["thumb"],
                          "width": img["width"], "height": img["height"],
                          "alt": img["alt"][lang], "caption": img["caption"][lang]}
        x["search"] = norm(" ".join([x["title"], x["summary"], x["question"]] + x["themes"]))
        pub.append(x)
    n = len(pub)
    if n <= 500:
        return {f"observatory.{lang}.json": pub}
    shards = {}
    for x in pub:
        shards.setdefault(x["primary_domain"], []).append(x)
    out = {}
    for domain, items in shards.items():
        if n <= 5000:
            out[f"observatory.{lang}.{domain.lower()}.json"] = items
        else:
            for j in range(0, len(items), 1000):
                out[f"observatory.{lang}.{domain.lower()}.{j//1000}.json"] = items[j:j+1000]
    return out

def manifest(records):
    m = {"version": 1, "count": len(records), "domains": list(DOMAINS),
         "shard_rule": "<=500 one shard/lang; >500 by domain; >5000 domain chunks of 1000",
         "languages": {}}
    for lang in ("vi","en","fr"):
        shards = shard_records(records, lang)
        m["languages"][lang] = {"count": sum(len(v) for v in shards.values()),
            "shards": [{"url": f"/observatory/registry/{k}", "count": len(v)} for k, v in shards.items()]}
    return m
