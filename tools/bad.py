"""Public V1.0 Bad entry for the shared Wiki reader.

Canonical concept CE-CON-000004. Original CarboEvera definition
(epistemic status: proposed), informed by established philosophical,
religious, scientific and social knowledge. Not an established fact.
"""
import re
from html import escape

VERSION = "1.0"
DEFINITION = {
    "en": "Bad is a negative evaluative quality attributed to a person, thing, action, condition, or outcome when it causes or contributes to harm, undermines well-being, violates a relevant ethical or social standard, or fails to meet a defined value, need, purpose, or requirement within a particular context.",
    "vi": "Xấu là phẩm chất đánh giá tiêu cực được gán cho một con người, sự vật, hành động, trạng thái hoặc kết quả khi nó gây ra hoặc góp phần gây hại, làm suy yếu phúc lợi, vi phạm một chuẩn mực đạo đức hay xã hội liên quan, hoặc không đáp ứng một giá trị, nhu cầu, mục đích hay yêu cầu đã xác định trong một bối cảnh cụ thể.",
    "fr": "Le mal est une qualité évaluative négative attribuée à une personne, une chose, une action, un état ou un résultat lorsqu'il cause un tort ou y contribue, affaiblit le bien-être, viole une norme éthique ou sociale pertinente, ou ne satisfait pas une valeur, un besoin, un but ou une exigence définis dans un contexte particulier.",
}

SOURCES = {
    "sep_concept_evil": ("Stanford Encyclopedia of Philosophy, “The Concept of Evil”", "https://plato.stanford.edu/entries/concept-evil/"),
    "sep_evil": ("Stanford Encyclopedia of Philosophy, “The Problem of Evil” — kinds and origins of evil", "https://plato.stanford.edu/entries/evil/"),
    "augustine": ("Augustine of Hippo, Enchiridion, Chapter 11: What is Called Evil in the Universe is But the Absence of Good (Wikisource)", "https://en.wikisource.org/wiki/Nicene_and_Post-Nicene_Fathers:_Series_I/Volume_III/Doctrinal_Treatises_of_St._Augustin/The_Enchiridion/Chapter_11"),
    "plato": ("Plato, Republic (MIT Classics) — Book VI and the Form of the Good", "https://classics.mit.edu/Plato/republic.html"),
    "aristotle": ("Aristotle, Nicomachean Ethics (MIT Classics) — virtue and vice", "https://classics.mit.edu/Aristotle/nicomachaen.html"),
    "kant": ("Immanuel Kant, Fundamental Principles of the Metaphysic of Morals (1785), Project Gutenberg", "https://www.gutenberg.org/ebooks/5682"),
    "sep_mencius": ("Stanford Encyclopedia of Philosophy, “Mencius”", "https://plato.stanford.edu/entries/mencius/"),
    "columbia_mencius": ("Columbia University, Asia for Educators — Selections from the Mencius: On Human Nature", "https://afe.easia.columbia.edu/main_pop/ps/ps_china-mencius-human-nature.htm"),
    "columbia_xunzi": ("Columbia University, Asia for Educators — Selections from the Xunzi: Human Nature Is Evil", "https://afe.easia.columbia.edu/main_pop/ps/ps_china-xunzi-human-nature.htm"),
    "suttacentral_mn9": ("Sammādiṭṭhi Sutta (Majjhima Nikāya 9), SuttaCentral — roots of the unwholesome", "https://suttacentral.net/mn9/en/sujato"),
    "who_report": ("World Health Organization, World Report on Social Determinants of Health Equity (2025)", "https://www.who.int/publications/i/item/9789240107588"),
    "who_sdh": ("World Health Organization, Social Determinants of Health (fact sheet)", "https://www.who.int/news-room/fact-sheets/detail/social-determinants-of-health"),
}

EN = {
 "domains": "Knowledge domains: Philosophy · Ethics · Religion · Biology · Medicine · Psychology · Sociology · Environmental Science · Mathematics",
 "status": "Epistemic status: original CarboEvera definition (proposed), informed by established philosophical, religious, scientific and social knowledge — not an established scientific fact and not an absolute, universal standard.",
 "definition": "1. Original Definition",
 "central": "**The central idea:** Bad is an evaluative concept used to identify and understand negative qualities, harmful consequences, deficiencies, and violations of relevant standards. Its meaning depends on what is being evaluated, the criteria applied, who or what is affected, and the circumstances in which the evaluation takes place.",
 "sections": [
  ("2. In Simple Words", [
    ("p", "Something is considered bad when it causes harm, creates undesirable consequences, violates an important standard, or prevents something from functioning or developing as it should."),
    ("ul", [
      "A disease is bad for a person's health because it damages normal bodily functions.",
      "An act of dishonesty is bad from an ethical perspective because it undermines trust and violates standards of honesty.",
      "Pollution is bad for an ecosystem when it damages environmental conditions and harms living organisms.",
      "An inefficient process is bad from an operational perspective because it fails to achieve its intended purpose effectively.",
    ]),
    ("p", "However, these examples do not represent exactly the same kind of badness. A disease is a biological condition; dishonesty is an ethical problem; pollution is an environmental problem; and inefficiency is a functional problem. **The important distinction: something can be bad in one respect without being bad in every respect.**"),
  ]),
  ("3. Understanding the Concept", [
    ("p", "Badness can be examined through several dimensions."),
    ("h3", "3.1. Negative value"),
    ("p", "Bad describes a negative evaluation according to a particular criterion. That criterion may concern human well-being and quality of life; moral principles and ethical responsibilities; physical health and biological functioning; environmental stability and ecological relationships; social justice and collective welfare; functional effectiveness and practical objectives; or knowledge, truth, and intellectual integrity. An evaluation should make clear which criterion is being used."),
    ("h3", "3.2. Harm and undesirable consequences"),
    ("p", "Something may be considered bad because it produces physical, psychological, social, environmental, or economic harm. An industrial process may increase production while simultaneously contaminating water sources: its productivity may be considered good from a narrow economic perspective, while its environmental consequences are bad. This illustrates why an evaluation should consider the distribution of benefits and costs rather than examining only one outcome."),
    ("h3", "3.3. Deficiency and failure"),
    ("p", "Badness does not always require an action that directly harms someone. It may also describe the absence or deterioration of something necessary for a particular function: poor health resulting from impaired biological functioning; weak infrastructure that cannot support expected demand; inadequate education that limits opportunities for development; deficient information that leads to incorrect decisions. This dimension connects BAD with the philosophical concept of privation: the absence or loss of a good or necessary condition."),
    ("h3", "3.4. Ethical wrongdoing"),
    ("p", "An action may be considered bad because it violates moral principles, disregards the rights of others, or causes unjustifiable suffering: deception for personal advantage; exploitation of vulnerable people; deliberate cruelty; abuse of authority; unjust discrimination. Here, badness is not simply a matter of whether an action produces a personally undesirable result. It involves evaluating the action according to ethical standards."),
    ("h3", "3.5. Context and perspective"),
    ("p", "The same thing can have different evaluations depending on the affected subject, purpose, and circumstances. A forest fire may destroy habitats and human property; however, some naturally occurring fires also contribute to ecological regeneration in fire-adapted ecosystems. This does not make every forest fire good. It demonstrates that the consequences must be evaluated in their ecological and temporal context."),
    ("h3", "3.6. Short-term and long-term consequences"),
    ("p", "An outcome that appears bad in the short term may contribute to a beneficial long-term result: a difficult medical treatment may cause temporary discomfort while improving a patient's health. Conversely, something that initially appears beneficial may produce harmful consequences over time. Therefore, the evaluation of badness should consider both immediate effects and longer-term consequences."),
  ]),
  ("4. Philosophical Perspectives", [
    ("p", "Philosophy has explored BAD through questions about value, virtue, suffering, human nature, moral responsibility, and the origins of evil. An important distinction must be maintained: **badness and evil are related, but they are not identical.** Bad is a broad evaluative concept. Evil, particularly in its narrower moral sense, generally refers to exceptionally serious moral wrongdoing, destructive intentions, or profoundly harmful actions and character. The [Stanford Encyclopedia of Philosophy distinguishes broad from narrow evil](https://plato.stanford.edu/entries/concept-evil/): broad evil includes natural and moral badness, while narrow evil concerns particularly serious moral wrongdoing; see also its survey of the [kinds and origins of evil](https://plato.stanford.edu/entries/evil/)."),
    ("h3", "4.1. Ancient Greek philosophy — virtue and vice"),
    ("p", "**Plato — the relationship between Good and the structure of reality.** In Plato's [Republic](https://classics.mit.edu/Plato/republic.html), particularly Book VI, the Form of the Good occupies a central position in the explanation of knowledge, truth, and intelligibility. Plato does not simply define badness as the opposite of something personally undesirable. His philosophy encourages a deeper question: what makes something genuinely good, and how does a failure to understand or pursue the Good affect human life? *CarboEvera interpretation:* BAD can be examined as a failure to recognize, understand, or realize values that contribute to a well-ordered life. However, this is an interpretation of Platonic thought, not a direct definition provided by Plato."),
    ("p", "**Aristotle — virtue and vice.** In the [Nicomachean Ethics](https://classics.mit.edu/Aristotle/nicomachaen.html), Aristotle examines virtue as a disposition developed through practice and guided by reason. Moral failure can arise when human dispositions and actions deviate from appropriate judgment. Courage is not simply the absence of fear; it involves responding to danger appropriately. Recklessness and cowardice represent different failures of practical judgment. *CarboEvera interpretation:* an action can be bad when it reflects a failure of practical wisdom, appropriate conduct, or the cultivation of human virtues."),
    ("h3", "4.2. Augustine — evil as the privation of Good"),
    ("p", "One of the most influential philosophical interpretations comes from Augustine of Hippo. In the [Enchiridion, Chapter 11](https://en.wikisource.org/wiki/Nicene_and_Post-Nicene_Fathers:_Series_I/Volume_III/Doctrinal_Treatises_of_St._Augustin/The_Enchiridion/Chapter_11), Augustine argues that evil is not an independent substance equal to Good; instead, evil is understood as a privation or corruption of something good. His example is disease: health is a positive condition of the body, while disease represents a loss or impairment of that condition. This idea is known as the privation theory of evil."),
    ("ul", [
      "Health is good; disease is a deficiency or impairment of health.",
      "Justice is good; injustice represents a violation of justice.",
      "Knowledge is good; ignorance may represent a lack of necessary understanding.",
      "Integrity is good; corruption represents its deterioration.",
    ]),
    ("p", "*CarboEvera interpretation:* some forms of badness can be understood not as independent properties, but as deficiencies, corruptions, or destructions of conditions that support well-being and proper functioning. However, privation theory is a philosophical and theological position, not a universally accepted explanation of every form of harm."),
    ("h3", "4.3. Kant — moral wrongdoing and human responsibility"),
    ("p", "In the [Groundwork of the Metaphysics of Morals](https://www.gutenberg.org/ebooks/5682) and *Religion within the Boundaries of Mere Reason*, Immanuel Kant examines moral responsibility, the human will, and the possibility of wrongdoing. Kant emphasizes that moral evaluation cannot be reduced to whether an action produces a favorable consequence: an action that happens to produce a beneficial result may still be morally problematic if its underlying principle violates moral duty. This creates an important distinction: a bad outcome does not necessarily mean that the decision was morally bad, and a beneficial outcome does not necessarily mean that the action was morally good. *CarboEvera interpretation:* BAD must distinguish the consequences of an action from the moral quality of the intention, principle, and conduct behind it."),
    ("h3", "4.4. Existential and political philosophy — Hannah Arendt"),
    ("p", "In *Eichmann in Jerusalem*, Hannah Arendt develops the controversial idea commonly associated with the phrase **the banality of evil**. Her analysis raises an important question about how serious wrongdoing can occur through ordinary administrative structures, uncritical obedience, and failures of independent judgment. The concept should not be interpreted as saying that atrocities are ordinary or insignificant. Rather, it challenges the assumption that profound wrongdoing always requires an extraordinary or visibly monstrous personality. *CarboEvera interpretation:* badness can emerge not only from individual intentions but also from institutional systems, normalized practices, and the abandonment of moral judgment."),
  ]),
  ("5. Wisdom Across Religions and Civilizations", [
    ("p", "Religious traditions provide different interpretations of wrongdoing, suffering, harmful conduct, moral responsibility, and the cultivation of good. They should be compared carefully without treating their teachings as interchangeable."),
    ("h3", "5.1. Buddhism — akusala: unwholesome or unskillful conduct"),
    ("p", "In Buddhist teachings, the distinction between *kusala* and *akusala* is particularly relevant. *Kusala*: wholesome, skillful, or beneficial states and actions. *Akusala*: unwholesome, unskillful, or harmful states and actions. The [Sammādiṭṭhi Sutta (Majjhima Nikāya 9)](https://suttacentral.net/mn9/en/sujato) identifies three roots of unwholesome conduct: **lobha** — greed, excessive craving and attachment; **dosa** — hatred, aversion, hostility, and ill will; **moha** — delusion, ignorance or misunderstanding of reality. The discourse also identifies harmful forms of bodily, verbal, and mental conduct."),
    ("p", "The philosophical significance is that harmful conduct is examined through its underlying mental conditions, actions, and consequences. *CarboEvera interpretation:* badness can arise from patterns of thought and behavior that generate suffering, damage relationships, and obstruct wisdom. A useful distinction is that Buddhism does not simply classify every unpleasant experience as moral wrongdoing: physical pain and misfortune must be distinguished from unwholesome intentional conduct."),
    ("h3", "5.2. Christianity — sin, moral failure, and the problem of evil"),
    ("p", "Christian thought examines badness through several interconnected ideas: sin and disobedience; the corruption of moral will; suffering and the consequences of wrongdoing; the relationship between divine goodness and the existence of evil. Augustine's privation theory is particularly important here. In addition, the biblical Book of Job provides a significant challenge to simplistic explanations of suffering: Job experiences profound suffering despite being presented as a righteous person, and his story questions the assumption that every misfortune is necessarily punishment for personal wrongdoing. *CarboEvera interpretation:* human suffering should not automatically be interpreted as evidence of moral failure. The distinction between natural suffering, personal wrongdoing, and unjust treatment is essential."),
    ("h3", "5.3. Hinduism — dharma, adharma, and the consequences of action"),
    ("p", "In Hindu philosophical and religious traditions, the distinction between *dharma* and *adharma* is central. *Dharma*: righteous conduct, duty, moral order, or the principles sustaining a properly ordered life and society. *Adharma*: conduct or conditions that violate or undermine dharma. The *Bhagavad Gita* examines the conflict between personal attachment, duty, moral responsibility, and right action through the dialogue between Krishna and Arjuna; in Chapter 16, the text also contrasts divine and demonic qualities, including qualities associated with self-control, compassion, arrogance, anger, and harmful conduct. *CarboEvera interpretation:* badness can be understood as a deviation from ethical responsibility and the principles that sustain individual and collective order. However, dharma has multiple meanings across Hindu traditions and should not be reduced to a single universal rule."),
    ("h3", "5.4. Confucianism — the cultivation of virtue and the danger of disorder"),
    ("p", "Confucian thought provides two particularly interesting perspectives through Mencius and Xunzi. **Mencius** argues that human beings possess innate moral tendencies, including compassion, shame, respect, and the ability to distinguish right from wrong; these tendencies must be cultivated to develop fully — see the [Stanford Encyclopedia entry on Mencius](https://plato.stanford.edu/entries/mencius/) and [Columbia's selections from the Mencius on human nature](https://afe.easia.columbia.edu/main_pop/ps/ps_china-mencius-human-nature.htm). From this perspective, bad conduct can emerge when people neglect or fail to develop their moral capacities."),
    ("p", "**Xunzi** offers a contrasting position: natural human desires, when left without guidance and regulation, can produce conflict and disorder, so education, ritual, moral instruction, and conscious effort are necessary to cultivate good conduct — see [Columbia's selections from the Xunzi](https://afe.easia.columbia.edu/main_pop/ps/ps_china-xunzi-human-nature.htm). *CarboEvera interpretation:* these two perspectives reveal a long-standing philosophical debate — does badness emerge primarily from the neglect of innate moral potential, or from natural tendencies that require education and social regulation? Both perspectives emphasize the importance of moral development and the social environment."),
    ("h3", "5.5. A necessary distinction across religions"),
    ("p", "Religious concepts such as sin, evil, adharma, akusala, and moral failure have different historical and theological meanings. They can inform the analysis of BAD, but they should not be translated into a single identical concept. CarboEvera should preserve these distinctions rather than claiming that all religions teach the same explanation of badness."),
  ]),
  ("6. Scientific Perspectives", [
    ("p", "Science does not establish a universal physical substance or force called BAD. Instead, scientific disciplines investigate the conditions, mechanisms, and consequences that people evaluate as harmful, dysfunctional, or undesirable."),
    ("h3", "6.1. Biology — disease and impaired functioning"),
    ("p", "In biology and medicine, a condition may be considered harmful when it damages an organism's health, survival, or normal physiological functioning: infectious diseases, genetic disorders, organ dysfunction, malnutrition, toxic exposure. However, biological variation is not automatically bad: a characteristic that is disadvantageous in one environment may be neutral or beneficial in another. *Connection:* biological badness should be evaluated in relation to the organism, its functioning, and its environment."),
    ("h3", "6.2. Evolutionary biology — adaptation and environmental context"),
    ("p", "Evolution does not operate according to a universal moral distinction between good and bad. Natural selection concerns differences in reproductive success under particular environmental conditions. A trait may be advantageous in one environment and disadvantageous in another: a thick coat may benefit an animal in a cold climate but become a disadvantage in a hot environment. This demonstrates an important principle: **biological disadvantage is not the same as moral badness.**"),
    ("h3", "6.3. Medicine and public health — harm and disease prevention"),
    ("p", "Medicine evaluates conditions according to their effects on health, functioning, suffering, and survival. Public health extends this analysis beyond individual bodies to populations and environmental conditions: contaminated drinking water can create widespread health risks. The evaluation is grounded in measurable effects rather than personal preference alone."),
    ("h3", "6.4. Environmental science — ecological degradation"),
    ("p", "Environmental damage can be assessed through changes in ecosystem structure and functioning: biodiversity loss, habitat destruction, soil degradation, water contamination, excessive greenhouse gas emissions. However, ecological systems are dynamic; a change should be assessed using appropriate ecological baselines, time scales, and affected species. A natural disturbance is not automatically an environmental disaster — its consequences depend on intensity, frequency, location, and ecosystem characteristics."),
    ("h3", "6.5. Psychology — harmful cognitive and behavioral patterns"),
    ("p", "Psychology investigates how thought patterns, emotions, and behavior influence individual and social well-being: persistent hostility, destructive impulsivity, cognitive distortions, manipulative behavior, unhealthy interpersonal patterns. However, psychological evaluation requires care: a difficult emotion, such as anger or sadness, is not inherently bad. Its significance depends on intensity, context, expression, and consequences."),
    ("h3", "6.6. Information science — falsehood, error, and misinformation"),
    ("p", "In knowledge systems, bad information can be understood through several dimensions: incorrect factual claims; incomplete or misleading information; unverified sources; biased or distorted representations; information that is outdated for its intended use. This is especially important in modern digital society: an incorrect medical claim may lead someone to make a harmful health decision. The problem is not simply that the information is unpleasant — it is that it fails to meet standards of accuracy, reliability, and responsible communication."),
  ]),
  ("7. Social and Cultural Perspectives", [
    ("p", "Badness is not evaluated only at the individual level. It can also emerge from relationships, institutions, social norms, and the distribution of resources."),
    ("h3", "7.1. Social inequality and structural disadvantage"),
    ("p", "A society may produce harmful outcomes even when no single individual intends to cause them: unequal access to education, inadequate housing, unsafe working conditions, discrimination, unequal access to healthcare, limited economic opportunities. The [World Health Organization's work on social determinants of health](https://www.who.int/news-room/fact-sheets/detail/social-determinants-of-health) and its [World Report on Social Determinants of Health Equity (2025)](https://www.who.int/publications/i/item/9789240107588) explain how the conditions in which people are born, grow, live, work, and age influence health inequalities. *CarboEvera interpretation:* badness can exist at a structural level; it should not always be attributed exclusively to individual decisions."),
    ("h3", "7.2. Cultural standards and moral disagreement"),
    ("p", "Different cultures may evaluate the same practice differently because they have different histories, values, institutions, and social expectations. However, cultural difference does not automatically make every practice ethically acceptable. A critical evaluation should consider human dignity; harm and suffering; consent and autonomy; fairness and justice; historical and social context; the rights of affected individuals. This avoids two extremes: assuming that every society shares exactly the same standards, and assuming that every practice is beyond ethical criticism because it belongs to a particular culture."),
    ("h3", "7.3. Literature and folklore — the representation of evil"),
    ("p", "Stories across civilizations frequently explore the conflict between good and bad through characters, actions, and consequences: the struggle between justice and corruption in classical epics; the temptation of power and greed in religious narratives; the consequences of pride and arrogance in Greek mythology; the conflict between individual desire and collective responsibility in traditional folktales. These stories are not scientific evidence about the nature of badness; they are cultural records of how societies have interpreted moral failure, destructive behavior, suffering, and responsibility."),
    ("h3", "7.4. The danger of labeling people as inherently bad"),
    ("p", "A particularly important social issue is the difference between evaluating an action and defining a person entirely by that action. A person may commit a harmful act without every aspect of their identity being reducible to that act. Similarly, social institutions may produce harmful consequences without every individual within those institutions having the same intentions or degree of responsibility. This distinction supports more accurate moral judgment and creates room for accountability, education, rehabilitation, and institutional reform."),
  ]),
  ("8. Mathematical and Logical Connections", [
    ("p", "Mathematics does not provide a universal formula for determining whether something is morally or socially bad. However, several formal methods can help analyze undesirable outcomes."),
    ("h3", "8.1. Loss functions"),
    ("p", "In statistics, machine learning, and optimization, a loss function measures the cost or error associated with a prediction or decision. A model may produce a prediction ŷ while the actual value is y. A simple squared-error loss is: **L(y, ŷ) = (y − ŷ)²**. A higher loss indicates a larger prediction error under this particular measure. *Connection:* what is considered bad depends on the objective and loss function selected; a model optimized for one metric may perform poorly according to another."),
    ("h3", "8.2. Multi-objective optimization"),
    ("p", "A decision may improve one objective while worsening another: maximizing industrial output may increase pollution. A simplified decision problem can be expressed as: **min ( f₁(x), f₂(x), …, fₙ(x) )**, where each fᵢ(x) represents a cost or undesirable outcome. This demonstrates that evaluating BAD often requires balancing several objectives rather than optimizing one isolated measure."),
    ("h3", "8.3. Probability and risk"),
    ("p", "Risk analysis considers both the likelihood of an event and the severity of its consequences. A simplified expected-loss model is: **E(L) = Σᵢ P(Eᵢ) · L(Eᵢ)**, where Eᵢ is a possible event, P(Eᵢ) is its probability, and L(Eᵢ) is the loss associated with that event. A low-probability event may still be considered serious if its consequences are sufficiently severe. *Connection:* badness can be assessed not only after harm occurs, but also through the potential consequences of decisions and actions."),
    ("h3", "8.4. Logical distinction between truth and value"),
    ("p", "A statement can be factually true but ethically harmful in its application. Likewise, a statement can be morally desirable but factually incorrect. Therefore, at least two independent questions must be asked: (1) Is the statement true or supported by evidence? (2) Is the action or consequence ethically acceptable? This distinction is important in science, education, public communication, and policymaking."),
  ]),
  ("9. Examples and Counterexamples", [
    ("ul", [
      "**Disease.** A person develops an infectious disease. The condition is bad from a medical perspective because it impairs health and may cause suffering. However, the person is not morally bad because they became ill.",
      "**Dishonesty.** A person deliberately lies to gain an unfair advantage. The action is bad because it violates standards of honesty, undermines trust, and may cause harm. Even if the person succeeds, the favorable outcome does not make the action ethically good.",
      "**Environmental pollution.** A factory increases production while releasing harmful pollutants into a river. The production increase may be economically beneficial, but the pollution creates environmental and public-health costs. The evaluation must account for all affected parties.",
      "**An ineffective decision.** A company adopts a technology that cannot support its expected workload. The decision may be bad from an engineering perspective because it fails to meet functional and scalability requirements; it does not necessarily imply that the decision-maker acted unethically.",
      "**Counterexample — temporary discomfort.** A patient experiences discomfort during a necessary medical treatment. The discomfort is undesirable, but the treatment may be beneficial overall; the temporary negative experience should not automatically be equated with a bad decision.",
      "**Counterexample — natural variation.** A plant grows more slowly than another because of differences in environmental conditions. This is not inherently bad; its significance depends on the biological context and the purpose of evaluation.",
      "**Counterexample — an unpopular decision.** A decision may be unpopular but ethically justified, such as a necessary safety regulation despite temporary inconvenience. Unpopularity alone does not establish badness.",
    ]),
  ]),
  ("10. Synthesis and Critical Analysis", [
    ("p", "The different perspectives can be organized into six dimensions."),
    ("table", [["Dimension", "Central question"],
               ["Value", "According to which criteria is something bad?"],
               ["Harm", "What damage or suffering does it cause?"],
               ["Function", "What necessary function or purpose does it fail to fulfill?"],
               ["Ethics", "Does it violate moral principles or rights?"],
               ["Causality", "What conditions and processes produced it?"],
               ["Context", "Who is affected, and over what period?"]]),
    ("h3", "10.1. Badness is not identical to evil"),
    ("p", "A broken machine is bad from an engineering perspective, but it is not morally evil. A natural disaster can cause extensive suffering without being the result of a morally responsible agent. A deliberate act of cruelty, by contrast, can be both bad and morally evil. The distinction between natural harm and moral wrongdoing is essential — see the [Stanford Encyclopedia on the concept of evil](https://plato.stanford.edu/entries/concept-evil/)."),
    ("h3", "10.2. Badness is not always subjective"),
    ("p", "Evaluations depend on criteria, but that does not mean all evaluations are merely personal opinions. Contaminated water can be shown to contain harmful substances through scientific measurement. A moral or political evaluation may require additional reasoning, but it can still be supported by evidence, ethical principles, and consistent standards."),
    ("h3", "10.3. Badness should not be confused with misfortune"),
    ("p", "A person experiencing a harmful outcome is not necessarily responsible for causing it. This distinction is especially important when examining disease, poverty, accidents, natural disasters, and social disadvantage."),
    ("h3", "10.4. Badness can be individual or structural"),
    ("p", "Harm can result from an individual's conduct, but it can also arise from institutions, policies, economic arrangements, or social systems. Understanding badness therefore requires examining both personal responsibility and the conditions that shape human behavior."),
    ("h3", "10.5. The evaluation of badness should remain open to evidence"),
    ("p", "A judgment may change when new information becomes available. A practice previously considered harmless may be shown to cause environmental damage; a technology once regarded as dangerous may become safer through improved design. This does not mean that every value is temporary. It means that responsible evaluation should remain open to better evidence and clearer reasoning."),
  ]),
  ("11. Relationship to GOOD, GOOD LUCK, and BAD LUCK", [
    ("p", "**VALUE EVALUATION** — the evaluation of things, actions, conditions, and outcomes. **GOOD**: positive evaluative quality. **BAD**: negative evaluative quality."),
    ("p", "**APPLICATION TO CHANCE AND UNCERTAINTY** — **GOOD LUCK**: a favorable actual outcome with a significant element of chance or factors beyond the subject's control. **BAD LUCK**: an unfavorable actual outcome with a significant element of chance or factors beyond the subject's control."),
    ("table", [["Concept", "Central question"],
               ["Good", "What makes something positively valuable?"],
               ["Bad", "What makes something negatively valuable?"],
               ["Good Luck", "Why is an actual outcome fortunate for a subject?"],
               ["Bad Luck", "Why is an actual outcome unfortunate for a subject?"]]),
    ("p", "The distinction is: GOOD and BAD establish the evaluative dimension; GOOD LUCK and BAD LUCK apply that dimension to actual outcomes involving chance, contingency, or factors beyond the subject's control. **This means not every bad outcome is bad luck, and not every good outcome is good luck.**"),
  ]),
  ("12. What We Still Don't Know", [
    ("ul", [
      "Is badness an objective property, a relational evaluation, or a combination of both?",
      "Can something be bad without causing harm?",
      "Is the absence of good sufficient to explain every form of evil?",
      "Where should the boundary between ordinary badness and moral evil be drawn?",
      "Can an action be morally bad even when it produces beneficial consequences?",
      "How should society distinguish individual responsibility from structural causes of harm?",
      "Can a practice be culturally accepted while still being ethically unjustifiable?",
      "How should conflicting values be evaluated when improving one dimension causes harm to another?",
      "Can something be bad in the short term but good in the long term?",
      "Is it possible to establish universal ethical standards without ignoring cultural and historical differences?",
    ]),
    ("p", "These questions connect BAD with value theory, ethics, metaphysics, religion, political philosophy, and social sciences."),
  ]),
 ],
 "related": "13. Related Knowledge",
 "good": "Good", "good_luck": "Good Luck", "bad_luck": "Bad Luck",
 "wiki_hub": "Wiki knowledge system", "learn_math": "Learn Mathematics",
 "related_core": "Core concepts: Good · Evil (planned) · Good Luck · Bad Luck · Harm (planned) · Suffering (planned) · Wrongdoing (planned) · Sin (planned) · Virtue (planned) · Vice (planned) · Justice (planned) · Injustice (planned) · Morality (planned) · Responsibility (planned) · Risk (planned) · Uncertainty (planned) · Deficiency (planned) · Corruption (planned) · Human Well-being (planned) · Social Inequality (planned).",
 "related_disc": "Related disciplines — Philosophy: value theory, ethics, metaphysics, philosophy of religion. Religion: Buddhist ethics, Christian theology, Hindu philosophy, Confucianism. Biology: disease, adaptation, natural selection. Medicine: health, disease prevention, public health. Psychology: harmful behavior, cognitive biases, mental well-being. Sociology: structural inequality, social harm, institutional behavior. Environmental science: pollution, biodiversity, ecological degradation. Mathematics: probability, risk analysis, optimization. Information science: data quality, misinformation, information integrity.",
 "references": "14. References and Further Reading",
 "discussion": "Join the discussion", "invite": "Send a counterexample or a source correction",
 "history": "15. Definition History",
 "versions": "Version 0.1: defines bad primarily as an undesirable or harmful quality. Version 1.0 (2026-12-15): establishes a broader evaluative framework covering harm, deficiency, ethical wrongdoing, functional failure, context, and long-term consequences, integrating philosophical, religious, scientific, cultural, and social perspectives. The English definition is kept verbatim as the original definition; Vietnamese and French are faithful translations.",
 "principle": "**CarboEvera editorial principle.** Never leave “bad” unexamined. Ask: bad for whom, bad in what respect, by what standard, caused by what conditions, at whose cost, and over what period? Distinguish harm from wrongdoing, misfortune from responsibility, and an action from the whole person. **Name the criterion. Examine the conditions. Weigh the consequences. Revise when reality answers.**",
}

VI = {
 "domains": "Lĩnh vực tri thức: Triết học · Đạo đức học · Tôn giáo · Sinh học · Y học · Tâm lý học · Xã hội học · Khoa học môi trường · Toán học",
 "status": "Trạng thái nhận thức: định nghĩa gốc CarboEvera (đề xuất), dựa trên tri thức triết học, tôn giáo, khoa học và xã hội đã xác lập — không phải sự thật khoa học đã được xác lập và không phải chuẩn mực tuyệt đối, phổ quát.",
 "definition": "1. Định nghĩa gốc",
 "central": "**Ý tưởng trung tâm:** Xấu là một khái niệm đánh giá dùng để nhận diện và hiểu các phẩm chất tiêu cực, hậu quả gây hại, sự thiếu hụt và sự vi phạm các chuẩn mực liên quan. Ý nghĩa của nó phụ thuộc vào đối tượng được đánh giá, tiêu chí được áp dụng, ai hoặc cái gì bị ảnh hưởng, và hoàn cảnh diễn ra việc đánh giá.",
 "sections": [
  ("2. Nói một cách đơn giản", [
    ("p", "Một điều được coi là xấu khi nó gây hại, tạo ra hậu quả không mong muốn, vi phạm một chuẩn mực quan trọng, hoặc ngăn cản một thứ vận hành hay phát triển như nó vốn phải thế."),
    ("ul", [
      "Một căn bệnh là xấu đối với sức khỏe của một người vì nó làm tổn hại các chức năng bình thường của cơ thể.",
      "Một hành vi không trung thực là xấu xét theo góc độ đạo đức vì nó làm xói mòn niềm tin và vi phạm chuẩn mực trung thực.",
      "Ô nhiễm là xấu đối với một hệ sinh thái khi nó làm tổn hại điều kiện môi trường và gây hại cho sinh vật.",
      "Một quy trình kém hiệu quả là xấu xét theo góc độ vận hành vì nó không đạt được mục đích dự định một cách hiệu quả.",
    ]),
    ("p", "Tuy nhiên, các ví dụ này không đại diện cho cùng một loại xấu. Bệnh là một trạng thái sinh học; không trung thực là vấn đề đạo đức; ô nhiễm là vấn đề môi trường; kém hiệu quả là vấn đề chức năng. **Phân biệt quan trọng: một điều có thể xấu ở một phương diện mà không xấu ở mọi phương diện.**"),
  ]),
  ("3. Hiểu khái niệm", [
    ("p", "Cái xấu có thể được xem xét qua nhiều chiều."),
    ("h3", "3.1. Giá trị tiêu cực"),
    ("p", "Xấu mô tả một đánh giá tiêu cực theo một tiêu chí cụ thể. Tiêu chí ấy có thể liên quan đến phúc lợi và chất lượng cuộc sống của con người; nguyên tắc đạo đức và trách nhiệm luân lý; sức khỏe thể chất và chức năng sinh học; sự ổn định môi trường và quan hệ sinh thái; công bằng xã hội và phúc lợi tập thể; hiệu quả chức năng và mục tiêu thực tiễn; hoặc tri thức, sự thật và liêm chính trí tuệ. Một đánh giá cần nói rõ tiêu chí nào đang được dùng."),
    ("h3", "3.2. Tổn hại và hậu quả không mong muốn"),
    ("p", "Một điều có thể bị coi là xấu vì nó gây tổn hại thể chất, tâm lý, xã hội, môi trường hoặc kinh tế. Một quy trình công nghiệp có thể tăng sản lượng đồng thời làm ô nhiễm nguồn nước: năng suất của nó có thể được coi là tốt theo góc nhìn kinh tế hẹp, trong khi hậu quả môi trường của nó là xấu. Điều này cho thấy đánh giá cần xét sự phân bổ lợi ích và chi phí thay vì chỉ nhìn một kết quả."),
    ("h3", "3.3. Thiếu hụt và thất bại"),
    ("p", "Cái xấu không phải lúc nào cũng cần một hành động trực tiếp gây hại cho ai đó. Nó cũng có thể mô tả sự vắng mặt hoặc suy thoái của điều cần thiết cho một chức năng: sức khỏe kém do chức năng sinh học suy giảm; hạ tầng yếu không đáp ứng được nhu cầu dự kiến; giáo dục không đầy đủ hạn chế cơ hội phát triển; thông tin thiếu sót dẫn đến quyết định sai. Chiều này nối XẤU với khái niệm triết học về sự thiếu hụt (privation): sự vắng mặt hoặc mất đi của một điều tốt hay điều kiện cần thiết."),
    ("h3", "3.4. Sai trái đạo đức"),
    ("p", "Một hành động có thể bị coi là xấu vì nó vi phạm nguyên tắc đạo đức, coi thường quyền của người khác, hoặc gây đau khổ không thể biện minh: lừa dối để trục lợi cá nhân; bóc lột người yếu thế; tàn ác có chủ ý; lạm quyền; phân biệt đối xử bất công. Ở đây, cái xấu không đơn giản là việc hành động có tạo ra kết quả cá nhân không mong muốn hay không; nó là việc đánh giá hành động theo chuẩn mực đạo đức."),
    ("h3", "3.5. Bối cảnh và góc nhìn"),
    ("p", "Cùng một điều có thể được đánh giá khác nhau tùy chủ thể bị ảnh hưởng, mục đích và hoàn cảnh. Một vụ cháy rừng có thể phá hủy môi trường sống và tài sản của con người; tuy nhiên, một số đám cháy tự nhiên cũng góp phần tái sinh sinh thái trong các hệ sinh thái thích nghi với lửa. Điều này không làm mọi vụ cháy rừng thành tốt; nó cho thấy hậu quả phải được đánh giá trong bối cảnh sinh thái và thời gian của chúng."),
    ("h3", "3.6. Hậu quả ngắn hạn và dài hạn"),
    ("p", "Một kết quả trông có vẻ xấu trong ngắn hạn có thể góp phần vào kết quả có lợi dài hạn: một liệu trình y tế khó khăn có thể gây khó chịu tạm thời trong khi cải thiện sức khỏe bệnh nhân. Ngược lại, điều ban đầu có vẻ có lợi có thể gây hậu quả có hại theo thời gian. Vì vậy, đánh giá cái xấu cần xét cả tác động tức thời lẫn hậu quả dài hạn."),
  ]),
  ("4. Góc nhìn triết học", [
    ("p", "Triết học đã khám phá XẤU qua các câu hỏi về giá trị, đức hạnh, đau khổ, bản tính con người, trách nhiệm đạo đức và nguồn gốc của cái ác. Cần giữ một phân biệt quan trọng: **cái xấu và cái ác liên quan với nhau, nhưng không đồng nhất.** Xấu là một khái niệm đánh giá rộng. Ác, đặc biệt theo nghĩa đạo đức hẹp, thường chỉ sự sai trái đạo đức đặc biệt nghiêm trọng, ý định phá hoại, hoặc hành động và nhân cách gây hại sâu sắc. [Bách khoa triết học Stanford phân biệt cái ác theo nghĩa rộng và nghĩa hẹp](https://plato.stanford.edu/entries/concept-evil/): nghĩa rộng bao gồm cái xấu tự nhiên và đạo đức, nghĩa hẹp chỉ sự sai trái đạo đức đặc biệt nghiêm trọng; xem thêm khảo cứu về [các loại và nguồn gốc của cái ác](https://plato.stanford.edu/entries/evil/)."),
    ("h3", "4.1. Triết học Hy Lạp cổ đại — đức hạnh và thói xấu"),
    ("p", "**Plato — quan hệ giữa Cái Tốt và cấu trúc của thực tại.** Trong [Cộng hòa](https://classics.mit.edu/Plato/republic.html), đặc biệt Quyển VI, Ý niệm Tốt (Form of the Good) giữ vị trí trung tâm trong việc giải thích tri thức, sự thật và tính khả tri. Plato không định nghĩa cái xấu một cách đơn giản là điều mà cá nhân không mong muốn. Triết học của ông gợi một câu hỏi sâu hơn: điều gì làm một thứ thực sự tốt, và việc không hiểu hay không theo đuổi Cái Tốt ảnh hưởng đến đời sống con người ra sao? *Diễn giải CarboEvera:* XẤU có thể được xem như sự thất bại trong việc nhận ra, hiểu hoặc hiện thực hóa các giá trị góp phần vào một đời sống có trật tự. Tuy nhiên, đây là diễn giải tư tưởng Plato, không phải định nghĩa trực tiếp do Plato đưa ra."),
    ("p", "**Aristotle — đức hạnh và thói xấu.** Trong [Đạo đức học Nicomachean](https://classics.mit.edu/Aristotle/nicomachaen.html), Aristotle xem đức hạnh là khuynh hướng được hình thành qua thực hành và được lý trí dẫn dắt. Thất bại đạo đức có thể nảy sinh khi khuynh hướng và hành động của con người lệch khỏi phán đoán thích hợp. Dũng cảm không đơn giản là không biết sợ, mà là ứng phó với nguy hiểm một cách thích hợp. Liều lĩnh và hèn nhát là những thất bại khác nhau của phán đoán thực tiễn. *Diễn giải CarboEvera:* một hành động có thể xấu khi nó phản ánh sự thất bại của trí tuệ thực tiễn, ứng xử thích hợp, hoặc việc tu dưỡng đức hạnh con người."),
    ("h3", "4.2. Augustine — cái ác như sự thiếu hụt Cái Tốt"),
    ("p", "Một trong những diễn giải triết học có ảnh hưởng nhất đến từ Augustine thành Hippo. Trong [Enchiridion, Chương 11](https://en.wikisource.org/wiki/Nicene_and_Post-Nicene_Fathers:_Series_I/Volume_III/Doctrinal_Treatises_of_St._Augustin/The_Enchiridion/Chapter_11), Augustine lập luận rằng cái ác không phải một thực thể độc lập ngang hàng với Cái Tốt; thay vào đó, cái ác được hiểu là sự thiếu hụt hoặc hư hỏng của một điều tốt. Ví dụ của ông là bệnh: sức khỏe là trạng thái tích cực của cơ thể, trong khi bệnh là sự mất đi hay suy giảm của trạng thái ấy. Ý tưởng này được gọi là thuyết thiếu hụt về cái ác (privation theory)."),
    ("ul", [
      "Sức khỏe là tốt; bệnh là sự thiếu hụt hoặc suy giảm sức khỏe.",
      "Công lý là tốt; bất công là sự vi phạm công lý.",
      "Tri thức là tốt; vô minh có thể là sự thiếu hiểu biết cần thiết.",
      "Liêm chính là tốt; tham nhũng là sự suy thoái của nó.",
    ]),
    ("p", "*Diễn giải CarboEvera:* một số dạng xấu có thể được hiểu không phải như thuộc tính độc lập, mà như sự thiếu hụt, hư hỏng hoặc phá hủy các điều kiện nâng đỡ phúc lợi và chức năng đúng đắn. Tuy nhiên, thuyết thiếu hụt là một lập trường triết học và thần học, không phải lời giải thích được tất cả mọi người chấp nhận cho mọi dạng tổn hại."),
    ("h3", "4.3. Kant — sai trái đạo đức và trách nhiệm con người"),
    ("p", "Trong [Nền tảng siêu hình học của đạo đức](https://www.gutenberg.org/ebooks/5682) và *Tôn giáo trong giới hạn của lý trí thuần túy*, Immanuel Kant xem xét trách nhiệm đạo đức, ý chí con người và khả năng làm điều sai. Kant nhấn mạnh rằng không thể đánh giá đạo đức chỉ bằng việc hành động có tạo ra kết quả thuận lợi hay không: một hành động tình cờ tạo kết quả có lợi vẫn có thể có vấn đề đạo đức nếu nguyên tắc nền tảng của nó vi phạm bổn phận đạo đức. Điều này tạo một phân biệt quan trọng: kết quả xấu không nhất thiết có nghĩa là quyết định sai về đạo đức, và kết quả có lợi không nhất thiết có nghĩa là hành động đúng về đạo đức. *Diễn giải CarboEvera:* XẤU phải phân biệt hậu quả của hành động với phẩm chất đạo đức của ý định, nguyên tắc và ứng xử phía sau nó."),
    ("h3", "4.4. Triết học hiện sinh và chính trị — Hannah Arendt"),
    ("p", "Trong *Eichmann ở Jerusalem*, Hannah Arendt phát triển ý tưởng gây tranh cãi thường gắn với cụm từ **sự tầm thường của cái ác**. Phân tích của bà đặt câu hỏi quan trọng về việc sự sai trái nghiêm trọng có thể xảy ra qua các cấu trúc hành chính thông thường, sự tuân phục thiếu suy xét và việc con người không còn phán đoán độc lập như thế nào. Không nên hiểu khái niệm này theo nghĩa các tội ác là bình thường hay không đáng kể. Thay vào đó, nó thách thức giả định rằng sự sai trái sâu sắc luôn cần một nhân cách phi thường hay quái dị lộ rõ. *Diễn giải CarboEvera:* cái xấu có thể nảy sinh không chỉ từ ý định cá nhân mà còn từ hệ thống thể chế, thực hành đã được bình thường hóa và sự từ bỏ phán đoán đạo đức."),
  ]),
  ("5. Trí tuệ trong các tôn giáo và nền văn minh", [
    ("p", "Các truyền thống tôn giáo đưa ra những diễn giải khác nhau về sai trái, đau khổ, hành vi gây hại, trách nhiệm đạo đức và việc tu dưỡng điều tốt. Cần so sánh chúng cẩn thận mà không coi giáo lý của các truyền thống là có thể thay thế cho nhau."),
    ("h3", "5.1. Phật giáo — akusala: hành vi bất thiện hay không khéo léo"),
    ("p", "Trong giáo lý Phật giáo, phân biệt *kusala* và *akusala* đặc biệt liên quan. *Kusala*: trạng thái và hành động thiện, khéo léo hoặc có lợi. *Akusala*: trạng thái và hành động bất thiện, không khéo léo hoặc gây hại. [Kinh Sammādiṭṭhi (Trung Bộ Kinh 9)](https://suttacentral.net/mn9/en/sujato) chỉ ra ba gốc rễ của hành vi bất thiện: **lobha** — tham, khao khát và bám chấp quá mức; **dosa** — sân, ác cảm, thù địch và ác ý; **moha** — si, vô minh hay hiểu sai thực tại. Bài kinh cũng chỉ ra các dạng hành vi gây hại qua thân, khẩu và ý."),
    ("p", "Ý nghĩa triết học là hành vi gây hại được xem xét qua điều kiện tâm lý nền tảng, hành động và hậu quả của nó. *Diễn giải CarboEvera:* cái xấu có thể nảy sinh từ các khuôn mẫu tư duy và hành vi tạo đau khổ, làm tổn hại quan hệ và cản trở trí tuệ. Một phân biệt hữu ích là Phật giáo không đơn giản xếp mọi trải nghiệm khó chịu là sai trái đạo đức: đau đớn thể chất và bất hạnh phải được phân biệt với hành vi bất thiện có chủ ý."),
    ("h3", "5.2. Kitô giáo — tội lỗi, thất bại đạo đức và vấn đề cái ác"),
    ("p", "Tư tưởng Kitô giáo xem xét cái xấu qua nhiều ý tưởng liên kết: tội lỗi và bất tuân; sự hư hỏng của ý chí đạo đức; đau khổ và hậu quả của sai trái; quan hệ giữa sự tốt lành của Thiên Chúa và sự tồn tại của cái ác. Thuyết thiếu hụt của Augustine đặc biệt quan trọng ở đây. Ngoài ra, Sách Gióp trong Kinh Thánh thách thức mạnh mẽ các giải thích đơn giản về đau khổ: Gióp trải qua đau khổ sâu sắc dù được trình bày là người công chính, và câu chuyện của ông chất vấn giả định rằng mọi bất hạnh nhất thiết là hình phạt cho sai trái cá nhân. *Diễn giải CarboEvera:* đau khổ của con người không nên tự động được diễn giải là bằng chứng của thất bại đạo đức. Điều thiết yếu là phân biệt đau khổ tự nhiên, sai trái cá nhân và sự đối xử bất công."),
    ("h3", "5.3. Ấn Độ giáo — dharma, adharma và hậu quả của hành động"),
    ("p", "Trong các truyền thống triết học và tôn giáo Ấn Độ, phân biệt *dharma* và *adharma* là trung tâm. *Dharma*: ứng xử chính đáng, bổn phận, trật tự đạo đức, hoặc các nguyên tắc nâng đỡ đời sống và xã hội có trật tự đúng đắn. *Adharma*: hành vi hay trạng thái vi phạm hoặc làm suy yếu dharma. *Bhagavad Gita* xem xét xung đột giữa bám chấp cá nhân, bổn phận, trách nhiệm đạo đức và hành động đúng qua đối thoại giữa Krishna và Arjuna; ở Chương 16, văn bản cũng đối chiếu phẩm chất thần thánh và ma quỷ, gồm các phẩm chất gắn với tự chủ, lòng trắc ẩn, kiêu ngạo, giận dữ và hành vi gây hại. *Diễn giải CarboEvera:* cái xấu có thể được hiểu là sự lệch khỏi trách nhiệm đạo đức và các nguyên tắc nâng đỡ trật tự cá nhân và tập thể. Tuy nhiên, dharma có nhiều nghĩa trong các truyền thống Ấn Độ và không nên bị rút gọn thành một quy tắc phổ quát duy nhất."),
    ("h3", "5.4. Nho giáo — tu dưỡng đức hạnh và nguy cơ rối loạn"),
    ("p", "Tư tưởng Nho giáo đưa ra hai góc nhìn đặc biệt thú vị qua Mạnh Tử và Tuân Tử. **Mạnh Tử** lập luận con người có khuynh hướng đạo đức bẩm sinh, gồm lòng trắc ẩn, xấu hổ, tôn trọng và khả năng phân biệt đúng sai; các khuynh hướng này phải được tu dưỡng để phát triển đầy đủ — xem [mục Mạnh Tử của Bách khoa Stanford](https://plato.stanford.edu/entries/mencius/) và [tuyển chọn Mạnh Tử về bản tính con người của Đại học Columbia](https://afe.easia.columbia.edu/main_pop/ps/ps_china-mencius-human-nature.htm). Theo góc nhìn này, hành vi xấu có thể nảy sinh khi con người sao nhãng hoặc không phát triển năng lực đạo đức của mình."),
    ("p", "**Tuân Tử** đưa ra lập trường đối lập: ham muốn tự nhiên của con người, khi không được dẫn dắt và điều tiết, có thể tạo xung đột và rối loạn, nên giáo dục, lễ nghi, giáo huấn đạo đức và nỗ lực có ý thức là cần thiết để tu dưỡng hành vi tốt — xem [tuyển chọn Tuân Tử của Đại học Columbia](https://afe.easia.columbia.edu/main_pop/ps/ps_china-xunzi-human-nature.htm). *Diễn giải CarboEvera:* hai góc nhìn này cho thấy một tranh luận triết học lâu đời — cái xấu chủ yếu nảy sinh từ việc sao nhãng tiềm năng đạo đức bẩm sinh, hay từ khuynh hướng tự nhiên cần giáo dục và điều tiết xã hội? Cả hai góc nhìn đều nhấn mạnh tầm quan trọng của phát triển đạo đức và môi trường xã hội."),
    ("h3", "5.5. Một phân biệt cần thiết giữa các tôn giáo"),
    ("p", "Các khái niệm tôn giáo như tội lỗi, cái ác, adharma, akusala và thất bại đạo đức có ý nghĩa lịch sử và thần học khác nhau. Chúng có thể soi sáng phân tích về XẤU, nhưng không nên được dịch thành một khái niệm đồng nhất duy nhất. CarboEvera cần giữ các phân biệt này thay vì khẳng định mọi tôn giáo dạy cùng một lời giải thích về cái xấu."),
  ]),
  ("6. Góc nhìn khoa học", [
    ("p", "Khoa học không xác lập một chất hay lực vật lý phổ quát gọi là XẤU. Thay vào đó, các ngành khoa học nghiên cứu điều kiện, cơ chế và hậu quả mà con người đánh giá là gây hại, rối loạn chức năng hoặc không mong muốn."),
    ("h3", "6.1. Sinh học — bệnh và suy giảm chức năng"),
    ("p", "Trong sinh học và y học, một trạng thái có thể bị coi là gây hại khi nó làm tổn hại sức khỏe, sự sống còn hoặc chức năng sinh lý bình thường của sinh vật: bệnh truyền nhiễm, rối loạn di truyền, rối loạn cơ quan, suy dinh dưỡng, phơi nhiễm chất độc. Tuy nhiên, biến dị sinh học không tự động là xấu: một đặc điểm bất lợi trong môi trường này có thể trung tính hoặc có lợi trong môi trường khác. *Liên hệ:* cái xấu sinh học cần được đánh giá trong quan hệ với sinh vật, chức năng của nó và môi trường của nó."),
    ("h3", "6.2. Sinh học tiến hóa — thích nghi và bối cảnh môi trường"),
    ("p", "Tiến hóa không vận hành theo phân biệt đạo đức phổ quát giữa tốt và xấu. Chọn lọc tự nhiên liên quan đến khác biệt về thành công sinh sản trong điều kiện môi trường cụ thể. Một đặc điểm có thể có lợi trong môi trường này và bất lợi trong môi trường khác: bộ lông dày có thể giúp một con vật trong khí hậu lạnh nhưng thành bất lợi trong môi trường nóng. Điều này cho thấy một nguyên tắc quan trọng: **bất lợi sinh học không giống với cái xấu đạo đức.**"),
    ("h3", "6.3. Y học và y tế công cộng — tổn hại và phòng bệnh"),
    ("p", "Y học đánh giá các trạng thái theo tác động của chúng lên sức khỏe, chức năng, đau khổ và sự sống còn. Y tế công cộng mở rộng phân tích này vượt ra ngoài cơ thể cá nhân tới quần thể và điều kiện môi trường: nước uống ô nhiễm có thể tạo rủi ro sức khỏe lan rộng. Đánh giá dựa trên tác động đo lường được chứ không chỉ sở thích cá nhân."),
    ("h3", "6.4. Khoa học môi trường — suy thoái sinh thái"),
    ("p", "Tổn hại môi trường có thể được đánh giá qua thay đổi cấu trúc và chức năng hệ sinh thái: mất đa dạng sinh học, phá hủy môi trường sống, suy thoái đất, ô nhiễm nước, phát thải khí nhà kính quá mức. Tuy nhiên, hệ sinh thái luôn động; một thay đổi cần được đánh giá bằng mốc sinh thái, thang thời gian và loài bị ảnh hưởng thích hợp. Một xáo trộn tự nhiên không tự động là thảm họa môi trường — hậu quả của nó phụ thuộc cường độ, tần suất, địa điểm và đặc điểm hệ sinh thái."),
    ("h3", "6.5. Tâm lý học — khuôn mẫu nhận thức và hành vi gây hại"),
    ("p", "Tâm lý học nghiên cứu cách các khuôn mẫu tư duy, cảm xúc và hành vi ảnh hưởng đến phúc lợi cá nhân và xã hội: thù địch kéo dài, bốc đồng phá hoại, méo mó nhận thức, hành vi thao túng, khuôn mẫu quan hệ không lành mạnh. Tuy nhiên, đánh giá tâm lý cần thận trọng: một cảm xúc khó chịu, như giận dữ hay buồn bã, tự nó không phải là xấu. Ý nghĩa của nó phụ thuộc cường độ, bối cảnh, cách biểu đạt và hậu quả."),
    ("h3", "6.6. Khoa học thông tin — sai lệch, lỗi và thông tin sai"),
    ("p", "Trong hệ thống tri thức, thông tin xấu có thể được hiểu qua nhiều chiều: khẳng định thực tế sai; thông tin không đầy đủ hoặc gây hiểu lầm; nguồn chưa kiểm chứng; trình bày thiên lệch hoặc méo mó; thông tin đã lỗi thời cho mục đích sử dụng. Điều này đặc biệt quan trọng trong xã hội số hiện đại: một khẳng định y tế sai có thể khiến ai đó đưa ra quyết định sức khỏe gây hại. Vấn đề không chỉ là thông tin khó chịu — mà là nó không đáp ứng chuẩn mực chính xác, đáng tin cậy và truyền đạt có trách nhiệm."),
  ]),
  ("7. Góc nhìn xã hội và văn hóa", [
    ("p", "Cái xấu không chỉ được đánh giá ở cấp cá nhân. Nó cũng có thể nảy sinh từ quan hệ, thể chế, chuẩn mực xã hội và sự phân bổ nguồn lực."),
    ("h3", "7.1. Bất bình đẳng xã hội và bất lợi cấu trúc"),
    ("p", "Một xã hội có thể tạo ra kết quả gây hại ngay cả khi không cá nhân nào có ý định gây ra chúng: tiếp cận giáo dục bất bình đẳng, nhà ở không đầy đủ, điều kiện làm việc không an toàn, phân biệt đối xử, tiếp cận chăm sóc sức khỏe bất bình đẳng, cơ hội kinh tế hạn chế. [Công trình của Tổ chức Y tế Thế giới về các yếu tố xã hội quyết định sức khỏe](https://www.who.int/news-room/fact-sheets/detail/social-determinants-of-health) và [Báo cáo thế giới về các yếu tố xã hội quyết định công bằng sức khỏe (2025)](https://www.who.int/publications/i/item/9789240107588) giải thích những điều kiện mà con người sinh ra, lớn lên, sống, làm việc và già đi ảnh hưởng đến bất bình đẳng sức khỏe ra sao. *Diễn giải CarboEvera:* cái xấu có thể tồn tại ở cấp cấu trúc; không nên luôn quy nó riêng cho quyết định cá nhân."),
    ("h3", "7.2. Chuẩn mực văn hóa và bất đồng đạo đức"),
    ("p", "Các nền văn hóa khác nhau có thể đánh giá cùng một thực hành khác nhau vì chúng có lịch sử, giá trị, thể chế và kỳ vọng xã hội khác nhau. Tuy nhiên, khác biệt văn hóa không tự động làm mọi thực hành đều chấp nhận được về đạo đức. Một đánh giá phê phán cần xét phẩm giá con người; tổn hại và đau khổ; đồng thuận và tự chủ; công bằng và công lý; bối cảnh lịch sử và xã hội; quyền của cá nhân bị ảnh hưởng. Điều này tránh hai cực đoan: giả định mọi xã hội chia sẻ đúng cùng chuẩn mực, và giả định mọi thực hành đều ngoài tầm phê phán đạo đức vì thuộc về một nền văn hóa cụ thể."),
    ("h3", "7.3. Văn học và folklore — hình tượng cái ác"),
    ("p", "Truyện kể khắp các nền văn minh thường khám phá xung đột giữa tốt và xấu qua nhân vật, hành động và hậu quả: đấu tranh giữa công lý và tham nhũng trong sử thi cổ điển; cám dỗ quyền lực và tham lam trong truyện tôn giáo; hậu quả của kiêu ngạo và ngạo mạn trong thần thoại Hy Lạp; xung đột giữa ham muốn cá nhân và trách nhiệm tập thể trong truyện dân gian truyền thống. Các truyện này không phải bằng chứng khoa học về bản chất cái xấu; chúng là những tư liệu văn hóa cho thấy các xã hội đã diễn giải thất bại đạo đức, hành vi phá hoại, đau khổ và trách nhiệm."),
    ("h3", "7.4. Nguy cơ dán nhãn con người là vốn dĩ xấu"),
    ("p", "Một vấn đề xã hội đặc biệt quan trọng là sự khác biệt giữa việc đánh giá một hành động và việc định nghĩa cả một con người bằng hành động ấy. Một người có thể gây hại, nhưng con người họ không chỉ gói gọn trong hành vi đó. Tương tự, thể chế xã hội có thể tạo hậu quả gây hại mà không phải mọi cá nhân trong thể chế ấy đều có cùng ý định hay mức trách nhiệm. Phân biệt này nâng đỡ phán đoán đạo đức chính xác hơn và tạo chỗ cho trách nhiệm giải trình, giáo dục, phục hồi và cải cách thể chế."),
  ]),
  ("8. Liên hệ toán học và logic", [
    ("p", "Toán học không đưa ra công thức phổ quát để xác định điều gì xấu về đạo đức hay xã hội. Tuy nhiên, nhiều phương pháp hình thức có thể giúp phân tích kết quả không mong muốn."),
    ("h3", "8.1. Hàm mất mát"),
    ("p", "Trong thống kê, học máy và tối ưu hóa, hàm mất mát đo chi phí hoặc lỗi gắn với một dự đoán hay quyết định. Một mô hình có thể đưa ra dự đoán ŷ trong khi giá trị thật là y. Một hàm mất mát bình phương sai số đơn giản là: **L(y, ŷ) = (y − ŷ)²**. Mất mát cao hơn cho thấy lỗi dự đoán lớn hơn theo thước đo cụ thể này. *Liên hệ:* điều bị coi là xấu phụ thuộc mục tiêu và hàm mất mát được chọn; một mô hình tối ưu cho chỉ số này có thể kém theo chỉ số khác."),
    ("h3", "8.2. Tối ưu đa mục tiêu"),
    ("p", "Một quyết định có thể cải thiện mục tiêu này trong khi làm xấu đi mục tiêu khác: tối đa hóa sản lượng công nghiệp có thể tăng ô nhiễm. Một bài toán quyết định đơn giản hóa có thể biểu diễn là: **min ( f₁(x), f₂(x), …, fₙ(x) )**, trong đó mỗi fᵢ(x) đại diện một chi phí hay kết quả không mong muốn. Điều này cho thấy đánh giá XẤU thường cần cân bằng nhiều mục tiêu thay vì tối ưu một thước đo cô lập."),
    ("h3", "8.3. Xác suất và rủi ro"),
    ("p", "Phân tích rủi ro xét cả khả năng xảy ra của một sự kiện lẫn mức nghiêm trọng của hậu quả. Một mô hình mất mát kỳ vọng đơn giản hóa là: **E(L) = Σᵢ P(Eᵢ) · L(Eᵢ)**, trong đó Eᵢ là một sự kiện có thể xảy ra, P(Eᵢ) là xác suất của nó, và L(Eᵢ) là mất mát gắn với sự kiện ấy. Một sự kiện xác suất thấp vẫn có thể bị coi là nghiêm trọng nếu hậu quả đủ nặng. *Liên hệ:* cái xấu có thể được đánh giá không chỉ sau khi tổn hại xảy ra, mà còn qua hậu quả tiềm năng của quyết định và hành động."),
    ("h3", "8.4. Phân biệt logic giữa sự thật và giá trị"),
    ("p", "Một phát biểu có thể đúng về thực tế nhưng gây hại về đạo đức khi áp dụng. Tương tự, một phát biểu có thể đáng mong muốn về đạo đức nhưng sai về thực tế. Vì vậy, ít nhất hai câu hỏi độc lập phải được đặt ra: (1) Phát biểu có đúng hoặc được bằng chứng nâng đỡ không? (2) Hành động hay hậu quả có chấp nhận được về đạo đức không? Phân biệt này quan trọng trong khoa học, giáo dục, truyền thông công cộng và hoạch định chính sách."),
  ]),
  ("9. Ví dụ và phản ví dụ", [
    ("ul", [
      "**Bệnh.** Một người mắc bệnh truyền nhiễm. Trạng thái này xấu theo góc độ y học vì nó làm suy giảm sức khỏe và có thể gây đau khổ. Tuy nhiên, việc mắc bệnh không khiến người ấy trở thành người xấu về đạo đức.",
      "**Không trung thực.** Một người cố ý nói dối để giành lợi thế bất công. Hành động này xấu vì nó vi phạm chuẩn mực trung thực, làm xói mòn niềm tin và có thể gây hại. Ngay cả khi người ấy thành công, kết quả thuận lợi không làm hành động thành tốt về đạo đức.",
      "**Ô nhiễm môi trường.** Một nhà máy tăng sản xuất đồng thời thải chất ô nhiễm gây hại xuống sông. Tăng sản xuất có thể có lợi kinh tế, nhưng ô nhiễm tạo chi phí môi trường và y tế công cộng. Đánh giá phải tính mọi bên bị ảnh hưởng.",
      "**Một quyết định kém hiệu quả.** Một công ty áp dụng công nghệ không đáp ứng được khối lượng công việc dự kiến. Quyết định có thể xấu theo góc độ kỹ thuật vì nó không đáp ứng yêu cầu chức năng và khả năng mở rộng; nó không nhất thiết nghĩa là người ra quyết định hành động phi đạo đức.",
      "**Phản ví dụ — khó chịu tạm thời.** Một bệnh nhân khó chịu trong liệu trình y tế cần thiết. Sự khó chịu là không mong muốn, nhưng liệu trình có thể có lợi tổng thể; trải nghiệm tiêu cực tạm thời không nên tự động đồng nhất với quyết định xấu.",
      "**Phản ví dụ — biến dị tự nhiên.** Một cây lớn chậm hơn cây khác vì khác biệt điều kiện môi trường. Điều này không vốn dĩ xấu; ý nghĩa của nó phụ thuộc bối cảnh sinh học và mục đích đánh giá.",
      "**Phản ví dụ — quyết định không được ưa chuộng.** Một quyết định có thể không được ưa chuộng nhưng chính đáng về đạo đức, như quy định an toàn cần thiết dù gây bất tiện tạm thời. Sự không được ưa chuộng tự nó không xác lập cái xấu.",
    ]),
  ]),
  ("10. Tổng hợp và phân tích phê phán", [
    ("p", "Các góc nhìn khác nhau có thể được tổ chức thành sáu chiều."),
    ("table", [["Chiều", "Câu hỏi trung tâm"],
               ["Giá trị", "Theo tiêu chí nào một điều là xấu?"],
               ["Tổn hại", "Nó gây thiệt hại hay đau khổ gì?"],
               ["Chức năng", "Nó không hoàn thành chức năng hay mục đích cần thiết nào?"],
               ["Đạo đức", "Nó có vi phạm nguyên tắc đạo đức hay quyền không?"],
               ["Nhân quả", "Điều kiện và quá trình nào tạo ra nó?"],
               ["Bối cảnh", "Ai bị ảnh hưởng, và trong thời gian bao lâu?"]]),
    ("h3", "10.1. Cái xấu không đồng nhất với cái ác"),
    ("p", "Một chiếc máy hỏng là xấu theo góc độ kỹ thuật, nhưng không ác về đạo đức. Một thảm họa tự nhiên có thể gây đau khổ lan rộng mà không phải kết quả của một chủ thể chịu trách nhiệm đạo đức. Ngược lại, một hành vi tàn ác có chủ ý có thể vừa xấu vừa ác về đạo đức. Điều thiết yếu là phân biệt tổn hại tự nhiên với sai trái đạo đức — xem [Bách khoa Stanford về khái niệm cái ác](https://plato.stanford.edu/entries/concept-evil/)."),
    ("h3", "10.2. Cái xấu không phải lúc nào cũng chủ quan"),
    ("p", "Đánh giá phụ thuộc tiêu chí, nhưng điều đó không có nghĩa mọi đánh giá chỉ là ý kiến cá nhân. Đo lường khoa học có thể chứng minh nước ô nhiễm chứa chất gây hại. Một đánh giá đạo đức hay chính trị có thể cần lập luận thêm, nhưng vẫn có thể được nâng đỡ bởi bằng chứng, nguyên tắc đạo đức và chuẩn mực nhất quán."),
    ("h3", "10.3. Cái xấu không nên bị nhầm với bất hạnh"),
    ("p", "Người phải chịu một kết quả gây hại không nhất thiết là người gây ra nó. Phân biệt này đặc biệt quan trọng khi xem xét bệnh tật, nghèo đói, tai nạn, thảm họa tự nhiên và bất lợi xã hội."),
    ("h3", "10.4. Cái xấu có thể là cá nhân hoặc cấu trúc"),
    ("p", "Tổn hại có thể xuất phát từ hành vi của một cá nhân, nhưng cũng có thể nảy sinh từ thể chế, chính sách, sắp xếp kinh tế hoặc hệ thống xã hội. Hiểu cái xấu vì vậy cần xét cả trách nhiệm cá nhân lẫn điều kiện định hình hành vi con người."),
    ("h3", "10.5. Đánh giá cái xấu cần cởi mở với bằng chứng"),
    ("p", "Một phán đoán có thể thay đổi khi thông tin mới xuất hiện. Một thực hành trước đây được coi là vô hại có thể được chứng minh là gây tổn hại cho môi trường; một công nghệ từng bị coi là nguy hiểm có thể trở nên an toàn hơn nhờ thiết kế cải tiến. Điều này không có nghĩa mọi giá trị đều tạm thời. Nó có nghĩa là một đánh giá có trách nhiệm phải sẵn sàng đón nhận bằng chứng tốt hơn và lập luận rõ ràng hơn."),
  ]),
  ("11. Quan hệ với TỐT, MAY MẮN và XUI XẺO", [
    ("p", "**ĐÁNH GIÁ GIÁ TRỊ** — đánh giá sự vật, hành động, trạng thái và kết quả. **TỐT**: phẩm chất đánh giá tích cực. **XẤU**: phẩm chất đánh giá tiêu cực."),
    ("p", "**ÁP DỤNG VÀO NGẪU NHIÊN VÀ BẤT ĐỊNH** — **MAY MẮN**: kết quả thực tế thuận lợi với yếu tố ngẫu nhiên đáng kể hoặc các yếu tố ngoài khả năng kiểm soát của chủ thể. **XUI XẺO**: kết quả thực tế bất lợi với yếu tố ngẫu nhiên đáng kể hoặc các yếu tố ngoài khả năng kiểm soát của chủ thể."),
    ("table", [["Khái niệm", "Câu hỏi trung tâm"],
               ["Tốt", "Điều gì làm một thứ có giá trị tích cực?"],
               ["Xấu", "Điều gì làm một thứ có giá trị tiêu cực?"],
               ["May mắn", "Vì sao một kết quả thực tế là may mắn đối với một chủ thể?"],
               ["Xui xẻo", "Vì sao một kết quả thực tế là xui xẻo đối với một chủ thể?"]]),
    ("p", "Phân biệt là: TỐT và XẤU thiết lập chiều đánh giá; MAY MẮN và XUI XẺO áp dụng chiều ấy vào kết quả thực tế có liên quan đến ngẫu nhiên, tính bất định, hoặc yếu tố ngoài khả năng kiểm soát của chủ thể. **Điều này có nghĩa không phải mọi kết quả xấu đều là xui xẻo, và không phải mọi kết quả tốt đều là may mắn.**"),
  ]),
  ("12. Điều chúng ta vẫn chưa biết", [
    ("ul", [
      "Cái xấu là thuộc tính khách quan, đánh giá quan hệ, hay kết hợp cả hai?",
      "Một điều có thể xấu mà không gây hại không?",
      "Sự vắng mặt của điều tốt có đủ giải thích mọi dạng cái ác không?",
      "Ranh giới giữa cái xấu thông thường và cái ác đạo đức nên được vạch ra ở đâu?",
      "Một hành động có thể xấu về đạo đức ngay cả khi tạo hậu quả có lợi không?",
      "Xã hội nên phân biệt trách nhiệm cá nhân với nguyên nhân cấu trúc của tổn hại ra sao?",
      "Một thực hành có thể được văn hóa chấp nhận mà vẫn không thể biện minh về đạo đức không?",
      "Các giá trị xung đột nên được đánh giá ra sao khi cải thiện một chiều gây hại cho chiều khác?",
      "Một điều có thể xấu trong ngắn hạn nhưng tốt trong dài hạn không?",
      "Có thể thiết lập chuẩn mực đạo đức phổ quát mà không bỏ qua khác biệt văn hóa và lịch sử không?",
    ]),
    ("p", "Các câu hỏi này nối XẤU với lý thuyết giá trị, đạo đức học, siêu hình học, tôn giáo, triết học chính trị và khoa học xã hội."),
  ]),
 ],
 "related": "13. Tri thức liên quan",
 "good": "Tốt", "good_luck": "May mắn", "bad_luck": "Xui xẻo",
 "wiki_hub": "Hệ thống tri thức Wiki", "learn_math": "Học Toán",
 "related_core": "Khái niệm cốt lõi: Tốt · Ác (dự kiến) · May mắn · Xui xẻo · Tổn hại (dự kiến) · Đau khổ (dự kiến) · Sai trái (dự kiến) · Tội lỗi (dự kiến) · Đức hạnh (dự kiến) · Thói xấu (dự kiến) · Công lý (dự kiến) · Bất công (dự kiến) · Đạo đức (dự kiến) · Trách nhiệm (dự kiến) · Rủi ro (dự kiến) · Bất định (dự kiến) · Thiếu hụt (dự kiến) · Hư hỏng (dự kiến) · Phúc lợi con người (dự kiến) · Bất bình đẳng xã hội (dự kiến).",
 "related_disc": "Ngành liên quan — Triết học: lý thuyết giá trị, đạo đức học, siêu hình học, triết học tôn giáo. Tôn giáo: đạo đức Phật giáo, thần học Kitô giáo, triết học Ấn Độ, Nho giáo. Sinh học: bệnh, thích nghi, chọn lọc tự nhiên. Y học: sức khỏe, phòng bệnh, y tế công cộng. Tâm lý học: hành vi gây hại, thiên kiến nhận thức, phúc lợi tinh thần. Xã hội học: bất bình đẳng cấu trúc, tổn hại xã hội, hành vi thể chế. Khoa học môi trường: ô nhiễm, đa dạng sinh học, suy thoái sinh thái. Toán học: xác suất, phân tích rủi ro, tối ưu hóa. Khoa học thông tin: chất lượng dữ liệu, thông tin sai, liêm chính thông tin.",
 "references": "14. Tài liệu tham khảo và đọc thêm",
 "discussion": "Tham gia thảo luận", "invite": "Gửi phản ví dụ hoặc sửa nguồn",
 "history": "15. Lịch sử định nghĩa",
 "versions": "Phiên bản 0.1: định nghĩa xấu chủ yếu là phẩm chất không mong muốn hoặc gây hại. Phiên bản 1.0 (2026-12-15): thiết lập khung đánh giá rộng hơn bao gồm tổn hại, thiếu hụt, sai trái đạo đức, thất bại chức năng, bối cảnh và hậu quả dài hạn, tích hợp góc nhìn triết học, tôn giáo, khoa học, văn hóa và xã hội. Định nghĩa tiếng Anh được giữ nguyên văn làm định nghĩa gốc; tiếng Việt và tiếng Pháp là bản dịch sát nghĩa.",
 "principle": "**Nguyên tắc biên tập CarboEvera.** Đừng bao giờ để “xấu” không được xem xét. Hãy hỏi: xấu đối với ai, xấu ở phương diện nào, theo chuẩn mực nào, do điều kiện nào gây ra, với chi phí của ai, và trong thời gian bao lâu? Phân biệt tổn hại với sai trái, bất hạnh với trách nhiệm, và một hành động với toàn bộ con người. **Nêu tên tiêu chí. Xem xét điều kiện. Cân nhắc hậu quả. Sửa đổi khi thực tại trả lời.**",
}

FR = {
 "domains": "Domaines de connaissance : Philosophie · Éthique · Religion · Biologie · Médecine · Psychologie · Sociologie · Sciences de l'environnement · Mathématiques",
 "status": "Statut épistémique : définition originale CarboEvera (proposée), éclairée par des connaissances philosophiques, religieuses, scientifiques et sociales établies — ce n'est ni un fait scientifique établi ni une norme absolue et universelle. En français, « le mal » (nom) désigne la qualité évaluée ; « mauvais » (adjectif) qualifie une personne, une chose ou une action.",
 "definition": "1. Définition originale",
 "central": "**L'idée centrale :** le mal est un concept évaluatif servant à identifier et à comprendre les qualités négatives, les conséquences nuisibles, les déficiences et les violations de normes pertinentes. Son sens dépend de ce qui est évalué, des critères appliqués, de qui ou de quoi est affecté, et des circonstances dans lesquelles l'évaluation a lieu.",
 "sections": [
  ("2. En termes simples", [
    ("p", "On considère une chose comme mauvaise lorsqu'elle cause un tort, produit des conséquences indésirables, viole une norme importante, ou empêche quelque chose de fonctionner ou de se développer comme il le devrait."),
    ("ul", [
      "Une maladie est mauvaise pour la santé d'une personne parce qu'elle endommage les fonctions corporelles normales.",
      "Un acte de malhonnêteté est mauvais du point de vue éthique parce qu'il affaiblit la confiance et viole les normes d'honnêteté.",
      "La pollution est mauvaise pour un écosystème lorsqu'elle dégrade les conditions environnementales et nuit aux organismes vivants.",
      "Un processus inefficace est mauvais du point de vue opérationnel parce qu'il n'atteint pas efficacement son but prévu.",
    ]),
    ("p", "Cependant, ces exemples ne représentent pas exactement le même type de mal. Une maladie est un état biologique ; la malhonnêteté est un problème éthique ; la pollution est un problème environnemental ; l'inefficacité est un problème fonctionnel. **La distinction importante : une chose peut être mauvaise sous un rapport sans être mauvaise sous tous les rapports.**"),
  ]),
  ("3. Comprendre le concept", [
    ("p", "Le mal peut être examiné selon plusieurs dimensions."),
    ("h3", "3.1. Valeur négative"),
    ("p", "« Mauvais » décrit une évaluation négative selon un critère particulier. Ce critère peut concerner le bien-être humain et la qualité de vie ; les principes moraux et les responsabilités éthiques ; la santé physique et le fonctionnement biologique ; la stabilité environnementale et les relations écologiques ; la justice sociale et le bien-être collectif ; l'efficacité fonctionnelle et les objectifs pratiques ; ou la connaissance, la vérité et l'intégrité intellectuelle. Une évaluation doit préciser quel critère est employé."),
    ("h3", "3.2. Tort et conséquences indésirables"),
    ("p", "Une chose peut être considérée comme mauvaise parce qu'elle produit un tort physique, psychologique, social, environnemental ou économique. Un processus industriel peut augmenter la production tout en contaminant les sources d'eau : sa productivité peut être jugée bonne d'un point de vue économique étroit, tandis que ses conséquences environnementales sont mauvaises. Cela montre pourquoi une évaluation doit considérer la répartition des bénéfices et des coûts plutôt qu'un seul résultat."),
    ("h3", "3.3. Déficience et échec"),
    ("p", "Le mal n'exige pas toujours une action qui nuit directement à quelqu'un. Il peut aussi décrire l'absence ou la détérioration de quelque chose de nécessaire à une fonction : mauvaise santé due à un fonctionnement biologique altéré ; infrastructure faible incapable de répondre à la demande prévue ; éducation inadéquate limitant les possibilités de développement ; information déficiente conduisant à des décisions incorrectes. Cette dimension relie le MAL au concept philosophique de privation : l'absence ou la perte d'un bien ou d'une condition nécessaire."),
    ("h3", "3.4. Faute éthique"),
    ("p", "Une action peut être considérée comme mauvaise parce qu'elle viole des principes moraux, méprise les droits d'autrui, ou cause une souffrance injustifiable : tromperie pour un avantage personnel ; exploitation de personnes vulnérables ; cruauté délibérée ; abus d'autorité ; discrimination injuste. Ici, le mal n'est pas simplement la question de savoir si une action produit un résultat personnellement indésirable ; il s'agit d'évaluer l'action selon des normes éthiques."),
    ("h3", "3.5. Contexte et perspective"),
    ("p", "La même chose peut recevoir des évaluations différentes selon le sujet affecté, le but et les circonstances. Un incendie de forêt peut détruire des habitats et des biens humains ; cependant, certains feux naturels contribuent aussi à la régénération écologique dans les écosystèmes adaptés au feu. Cela ne rend pas tout incendie de forêt bon ; cela montre que les conséquences doivent être évaluées dans leur contexte écologique et temporel."),
    ("h3", "3.6. Conséquences à court et à long terme"),
    ("p", "Un résultat qui paraît mauvais à court terme peut contribuer à un résultat bénéfique à long terme : un traitement médical difficile peut causer un inconfort temporaire tout en améliorant la santé du patient. Inversement, ce qui paraît d'abord bénéfique peut produire des conséquences nuisibles avec le temps. L'évaluation du mal doit donc considérer à la fois les effets immédiats et les conséquences à plus long terme."),
  ]),
  ("4. Perspectives philosophiques", [
    ("p", "La philosophie a exploré le MAL à travers les questions de valeur, de vertu, de souffrance, de nature humaine, de responsabilité morale et d'origines du mal. Une distinction importante doit être maintenue : **le mauvais et le mal moral sont liés, mais ils ne sont pas identiques.** « Mauvais » est un concept évaluatif large. Le mal, surtout en son sens moral étroit, désigne généralement une faute morale exceptionnellement grave, des intentions destructrices, ou des actions et un caractère profondément nuisibles. La [Stanford Encyclopedia of Philosophy distingue le mal au sens large et au sens étroit](https://plato.stanford.edu/entries/concept-evil/) : le sens large inclut le mauvais naturel et moral, le sens étroit concerne la faute morale particulièrement grave ; voir aussi son étude des [types et origines du mal](https://plato.stanford.edu/entries/evil/)."),
    ("h3", "4.1. Philosophie grecque antique — vertu et vice"),
    ("p", "**Platon — la relation entre le Bien et la structure de la réalité.** Dans la [République](https://classics.mit.edu/Plato/republic.html), en particulier le livre VI, la Forme du Bien occupe une position centrale dans l'explication de la connaissance, de la vérité et de l'intelligibilité. Platon ne définit pas simplement le mauvais comme l'opposé de ce qui est personnellement indésirable. Sa philosophie invite à une question plus profonde : qu'est-ce qui rend une chose véritablement bonne, et comment l'échec à comprendre ou à poursuivre le Bien affecte-t-il la vie humaine ? *Interprétation CarboEvera :* le MAL peut être examiné comme un échec à reconnaître, comprendre ou réaliser les valeurs qui contribuent à une vie bien ordonnée. C'est toutefois une interprétation de la pensée platonicienne, non une définition directe fournie par Platon."),
    ("p", "**Aristote — vertu et vice.** Dans l'[Éthique à Nicomaque](https://classics.mit.edu/Aristotle/nicomachaen.html), Aristote examine la vertu comme une disposition développée par la pratique et guidée par la raison. L'échec moral peut naître lorsque les dispositions et les actions humaines s'écartent du jugement approprié. Le courage n'est pas simplement l'absence de peur ; il consiste à répondre au danger de façon appropriée. La témérité et la lâcheté représentent des échecs différents du jugement pratique. *Interprétation CarboEvera :* une action peut être mauvaise lorsqu'elle reflète un échec de la sagesse pratique, de la conduite appropriée ou de la culture des vertus humaines."),
    ("h3", "4.2. Augustin — le mal comme privation du Bien"),
    ("p", "L'une des interprétations philosophiques les plus influentes vient d'Augustin d'Hippone. Dans l'[Enchiridion, chapitre 11](https://en.wikisource.org/wiki/Nicene_and_Post-Nicene_Fathers:_Series_I/Volume_III/Doctrinal_Treatises_of_St._Augustin/The_Enchiridion/Chapter_11), Augustin soutient que le mal n'est pas une substance indépendante égale au Bien ; le mal est plutôt compris comme une privation ou une corruption de quelque chose de bon. Son exemple est la maladie : la santé est un état positif du corps, tandis que la maladie représente la perte ou l'altération de cet état. Cette idée est connue comme la théorie de la privation du mal."),
    ("ul", [
      "La santé est bonne ; la maladie est une déficience ou une altération de la santé.",
      "La justice est bonne ; l'injustice représente une violation de la justice.",
      "La connaissance est bonne ; l'ignorance peut représenter un manque de compréhension nécessaire.",
      "L'intégrité est bonne ; la corruption représente sa détérioration.",
    ]),
    ("p", "*Interprétation CarboEvera :* certaines formes de mal peuvent être comprises non comme des propriétés indépendantes, mais comme des déficiences, corruptions ou destructions des conditions qui soutiennent le bien-être et le bon fonctionnement. Toutefois, la théorie de la privation est une position philosophique et théologique, non une explication universellement acceptée de toute forme de tort."),
    ("h3", "4.3. Kant — faute morale et responsabilité humaine"),
    ("p", "Dans les [Fondements de la métaphysique des mœurs](https://www.gutenberg.org/ebooks/5682) et *La Religion dans les limites de la simple raison*, Emmanuel Kant examine la responsabilité morale, la volonté humaine et la possibilité de la faute. Kant souligne que l'évaluation morale ne peut se réduire à la question de savoir si une action produit une conséquence favorable : une action qui produit par hasard un résultat bénéfique peut rester moralement problématique si son principe sous-jacent viole le devoir moral. Cela crée une distinction importante : un mauvais résultat ne signifie pas nécessairement que la décision était moralement mauvaise, et un résultat bénéfique ne signifie pas nécessairement que l'action était moralement bonne. *Interprétation CarboEvera :* le MAL doit distinguer les conséquences d'une action de la qualité morale de l'intention, du principe et de la conduite qui la sous-tendent."),
    ("h3", "4.4. Philosophie existentielle et politique — Hannah Arendt"),
    ("p", "Dans *Eichmann à Jérusalem*, Hannah Arendt développe l'idée controversée communément associée à l'expression **la banalité du mal**. Son analyse soulève une question importante : comment une faute grave peut-elle se produire à travers des structures administratives ordinaires, une obéissance sans critique et des échecs du jugement indépendant ? Le concept ne doit pas être interprété comme disant que les atrocités sont ordinaires ou insignifiantes. Il conteste plutôt l'hypothèse selon laquelle une faute profonde exige toujours une personnalité extraordinaire ou visiblement monstrueuse. *Interprétation CarboEvera :* le mal peut émerger non seulement des intentions individuelles, mais aussi des systèmes institutionnels, des pratiques normalisées et de l'abandon du jugement moral."),
  ]),
  ("5. Sagesse des religions et des civilisations", [
    ("p", "Les traditions religieuses offrent des interprétations différentes de la faute, de la souffrance, de la conduite nuisible, de la responsabilité morale et de la culture du bien. Elles doivent être comparées avec soin, sans traiter leurs enseignements comme interchangeables."),
    ("h3", "5.1. Bouddhisme — akusala : conduite malsaine ou malhabile"),
    ("p", "Dans les enseignements bouddhiques, la distinction entre *kusala* et *akusala* est particulièrement pertinente. *Kusala* : états et actions sains, habiles ou bénéfiques. *Akusala* : états et actions malsains, malhabiles ou nuisibles. Le [Sammādiṭṭhi Sutta (Majjhima Nikāya 9)](https://suttacentral.net/mn9/en/sujato) identifie trois racines de la conduite malsaine : **lobha** — l'avidité, désir excessif et attachement ; **dosa** — la haine, aversion, hostilité et malveillance ; **moha** — l'égarement, ignorance ou mauvaise compréhension de la réalité. Le discours identifie aussi les formes nuisibles de conduite corporelle, verbale et mentale."),
    ("p", "La signification philosophique est que la conduite nuisible est examinée à travers ses conditions mentales sous-jacentes, ses actions et ses conséquences. *Interprétation CarboEvera :* le mal peut naître de schémas de pensée et de comportement qui engendrent la souffrance, endommagent les relations et entravent la sagesse. Une distinction utile est que le bouddhisme ne classe pas simplement toute expérience désagréable comme faute morale : la douleur physique et le malheur doivent être distingués de la conduite malsaine intentionnelle."),
    ("h3", "5.2. Christianisme — péché, échec moral et problème du mal"),
    ("p", "La pensée chrétienne examine le mal à travers plusieurs idées interconnectées : péché et désobéissance ; corruption de la volonté morale ; souffrance et conséquences de la faute ; relation entre la bonté divine et l'existence du mal. La théorie de la privation d'Augustin y est particulièrement importante. En outre, le livre biblique de Job défie fortement les explications simplistes de la souffrance : Job subit une souffrance profonde tout en étant présenté comme un homme juste, et son histoire met en question l'hypothèse selon laquelle tout malheur serait nécessairement une punition pour une faute personnelle. *Interprétation CarboEvera :* la souffrance humaine ne doit pas être automatiquement interprétée comme preuve d'un échec moral. La distinction entre souffrance naturelle, faute personnelle et traitement injuste est essentielle."),
    ("h3", "5.3. Hindouisme — dharma, adharma et conséquences de l'action"),
    ("p", "Dans les traditions philosophiques et religieuses hindoues, la distinction entre *dharma* et *adharma* est centrale. *Dharma* : conduite juste, devoir, ordre moral, ou principes soutenant une vie et une société bien ordonnées. *Adharma* : conduite ou états qui violent ou affaiblissent le dharma. La *Bhagavad Gita* examine le conflit entre attachement personnel, devoir, responsabilité morale et action juste à travers le dialogue entre Krishna et Arjuna ; au chapitre 16, le texte oppose aussi les qualités divines et démoniaques, y compris celles associées à la maîtrise de soi, à la compassion, à l'arrogance, à la colère et à la conduite nuisible. *Interprétation CarboEvera :* le mal peut être compris comme un écart par rapport à la responsabilité éthique et aux principes qui soutiennent l'ordre individuel et collectif. Toutefois, le dharma a de multiples significations dans les traditions hindoues et ne doit pas être réduit à une seule règle universelle."),
    ("h3", "5.4. Confucianisme — culture de la vertu et danger du désordre"),
    ("p", "La pensée confucéenne offre deux perspectives particulièrement intéressantes à travers Mencius et Xunzi. **Mencius** soutient que les êtres humains possèdent des tendances morales innées, y compris la compassion, la honte, le respect et la capacité de distinguer le bien du mal ; ces tendances doivent être cultivées pour se développer pleinement — voir l'[article Mencius de la Stanford Encyclopedia](https://plato.stanford.edu/entries/mencius/) et les [sélections de Mencius sur la nature humaine de l'université Columbia](https://afe.easia.columbia.edu/main_pop/ps/ps_china-mencius-human-nature.htm). Dans cette perspective, la mauvaise conduite peut naître lorsque les gens négligent ou ne développent pas leurs capacités morales."),
    ("p", "**Xunzi** offre une position contraire : les désirs humains naturels, laissés sans guide ni régulation, peuvent produire conflit et désordre ; l'éducation, le rite, l'instruction morale et l'effort conscient sont donc nécessaires pour cultiver la bonne conduite — voir les [sélections de Xunzi de l'université Columbia](https://afe.easia.columbia.edu/main_pop/ps/ps_china-xunzi-human-nature.htm). *Interprétation CarboEvera :* ces deux perspectives révèlent un débat philosophique de longue date — le mal naît-il principalement de la négligence du potentiel moral inné, ou de tendances naturelles exigeant éducation et régulation sociale ? Les deux perspectives soulignent l'importance du développement moral et de l'environnement social."),
    ("h3", "5.5. Une distinction nécessaire entre les religions"),
    ("p", "Les concepts religieux tels que péché, mal, adharma, akusala et échec moral ont des significations historiques et théologiques différentes. Ils peuvent éclairer l'analyse du MAL, mais ne doivent pas être traduits en un seul concept identique. CarboEvera doit préserver ces distinctions plutôt que d'affirmer que toutes les religions enseignent la même explication du mal."),
  ]),
  ("6. Perspectives scientifiques", [
    ("p", "La science n'établit pas une substance ou une force physique universelle appelée MAL. Les disciplines scientifiques étudient plutôt les conditions, mécanismes et conséquences que les gens évaluent comme nuisibles, dysfonctionnels ou indésirables."),
    ("h3", "6.1. Biologie — maladie et fonctionnement altéré"),
    ("p", "En biologie et en médecine, un état peut être considéré comme nuisible lorsqu'il endommage la santé, la survie ou le fonctionnement physiologique normal d'un organisme : maladies infectieuses, troubles génétiques, dysfonctionnement d'organe, malnutrition, exposition toxique. Cependant, la variation biologique n'est pas automatiquement mauvaise : une caractéristique désavantageuse dans un environnement peut être neutre ou bénéfique dans un autre. *Lien :* le mal biologique doit être évalué en relation avec l'organisme, son fonctionnement et son environnement."),
    ("h3", "6.2. Biologie évolutive — adaptation et contexte environnemental"),
    ("p", "L'évolution ne fonctionne pas selon une distinction morale universelle entre bien et mal. La sélection naturelle concerne les différences de succès reproductif dans des conditions environnementales particulières. Un trait peut être avantageux dans un environnement et désavantageux dans un autre : un pelage épais peut bénéficier à un animal sous un climat froid mais devenir un désavantage sous un climat chaud. Cela démontre un principe important : **le désavantage biologique n'est pas la même chose que le mal moral.**"),
    ("h3", "6.3. Médecine et santé publique — tort et prévention des maladies"),
    ("p", "La médecine évalue les états selon leurs effets sur la santé, le fonctionnement, la souffrance et la survie. La santé publique étend cette analyse au-delà des corps individuels aux populations et aux conditions environnementales : l'eau potable contaminée peut créer des risques sanitaires étendus. L'évaluation repose sur des effets mesurables plutôt que sur la seule préférence personnelle."),
    ("h3", "6.4. Sciences de l'environnement — dégradation écologique"),
    ("p", "Les dommages environnementaux peuvent être évalués à travers les changements de structure et de fonctionnement des écosystèmes : perte de biodiversité, destruction d'habitats, dégradation des sols, contamination de l'eau, émissions excessives de gaz à effet de serre. Cependant, les écosystèmes sont dynamiques ; un changement doit être évalué avec des références écologiques, des échelles de temps et des espèces affectées appropriées. Une perturbation naturelle n'est pas automatiquement une catastrophe environnementale — ses conséquences dépendent de l'intensité, de la fréquence, du lieu et des caractéristiques de l'écosystème."),
    ("h3", "6.5. Psychologie — schémas cognitifs et comportementaux nuisibles"),
    ("p", "La psychologie étudie comment les schémas de pensée, les émotions et le comportement influencent le bien-être individuel et social : hostilité persistante, impulsivité destructrice, distorsions cognitives, comportement manipulateur, schémas relationnels malsains. Cependant, l'évaluation psychologique exige de la prudence : une émotion difficile, comme la colère ou la tristesse, n'est pas intrinsèquement mauvaise. Sa signification dépend de l'intensité, du contexte, de l'expression et des conséquences."),
    ("h3", "6.6. Sciences de l'information — fausseté, erreur et désinformation"),
    ("p", "Dans les systèmes de connaissance, la mauvaise information peut être comprise selon plusieurs dimensions : affirmations factuelles incorrectes ; information incomplète ou trompeuse ; sources non vérifiées ; représentations biaisées ou déformées ; information périmée pour son usage prévu. C'est particulièrement important dans la société numérique moderne : une affirmation médicale incorrecte peut conduire quelqu'un à prendre une décision de santé nuisible. Le problème n'est pas simplement que l'information est désagréable — c'est qu'elle ne satisfait pas les normes d'exactitude, de fiabilité et de communication responsable."),
  ]),
  ("7. Perspectives sociales et culturelles", [
    ("p", "Le mal n'est pas évalué seulement au niveau individuel. Il peut aussi émerger des relations, des institutions, des normes sociales et de la répartition des ressources."),
    ("h3", "7.1. Inégalité sociale et désavantage structurel"),
    ("p", "Une société peut produire des résultats nuisibles même lorsqu'aucun individu n'a l'intention de les causer : accès inégal à l'éducation, logement inadéquat, conditions de travail dangereuses, discrimination, accès inégal aux soins de santé, possibilités économiques limitées. Les [travaux de l'Organisation mondiale de la santé sur les déterminants sociaux de la santé](https://www.who.int/news-room/fact-sheets/detail/social-determinants-of-health) et son [Rapport mondial sur les déterminants sociaux de l'équité en santé (2025)](https://www.who.int/publications/i/item/9789240107588) expliquent comment les conditions dans lesquelles les gens naissent, grandissent, vivent, travaillent et vieillissent influencent les inégalités de santé. *Interprétation CarboEvera :* le mal peut exister à un niveau structurel ; il ne doit pas toujours être attribué exclusivement aux décisions individuelles."),
    ("h3", "7.2. Normes culturelles et désaccord moral"),
    ("p", "Différentes cultures peuvent évaluer la même pratique différemment parce qu'elles ont des histoires, valeurs, institutions et attentes sociales différentes. Cependant, la différence culturelle ne rend pas automatiquement toute pratique éthiquement acceptable. Une évaluation critique doit considérer la dignité humaine ; le tort et la souffrance ; le consentement et l'autonomie ; l'équité et la justice ; le contexte historique et social ; les droits des individus affectés. Cela évite deux extrêmes : supposer que toutes les sociétés partagent exactement les mêmes normes, et supposer que toute pratique échappe à la critique éthique parce qu'elle appartient à une culture particulière."),
    ("h3", "7.3. Littérature et folklore — la représentation du mal"),
    ("p", "Les récits à travers les civilisations explorent fréquemment le conflit entre bien et mal à travers personnages, actions et conséquences : lutte entre justice et corruption dans les épopées classiques ; tentation du pouvoir et de l'avidité dans les récits religieux ; conséquences de l'orgueil et de l'arrogance dans la mythologie grecque ; conflit entre désir individuel et responsabilité collective dans les contes folkloriques traditionnels. Ces récits ne sont pas des preuves scientifiques sur la nature du mal ; ce sont des archives culturelles de la façon dont les sociétés ont interprété l'échec moral, le comportement destructeur, la souffrance et la responsabilité."),
    ("h3", "7.4. Le danger d'étiqueter les personnes comme intrinsèquement mauvaises"),
    ("p", "Un enjeu social particulièrement important est la différence entre évaluer une action et définir une personne entièrement par cette action. Une personne peut commettre un acte nuisible sans que chaque aspect de son identité se réduise à cet acte. De même, les institutions sociales peuvent produire des conséquences nuisibles sans que chaque individu au sein de ces institutions ait les mêmes intentions ou le même degré de responsabilité. Cette distinction soutient un jugement moral plus exact et crée un espace pour la responsabilité, l'éducation, la réhabilitation et la réforme institutionnelle."),
  ]),
  ("8. Liens mathématiques et logiques", [
    ("p", "Les mathématiques ne fournissent pas de formule universelle pour déterminer ce qui est moralement ou socialement mauvais. Cependant, plusieurs méthodes formelles peuvent aider à analyser les résultats indésirables."),
    ("h3", "8.1. Fonctions de perte"),
    ("p", "En statistique, apprentissage automatique et optimisation, une fonction de perte mesure le coût ou l'erreur associé à une prédiction ou une décision. Un modèle peut produire une prédiction ŷ alors que la valeur réelle est y. Une perte d'erreur quadratique simple est : **L(y, ŷ) = (y − ŷ)²**. Une perte plus élevée indique une erreur de prédiction plus grande selon cette mesure particulière. *Lien :* ce qui est considéré comme mauvais dépend de l'objectif et de la fonction de perte choisis ; un modèle optimisé pour une métrique peut mal performer selon une autre."),
    ("h3", "8.2. Optimisation multi-objectif"),
    ("p", "Une décision peut améliorer un objectif tout en en aggravant un autre : maximiser la production industrielle peut augmenter la pollution. Un problème de décision simplifié peut s'exprimer ainsi : **min ( f₁(x), f₂(x), …, fₙ(x) )**, où chaque fᵢ(x) représente un coût ou un résultat indésirable. Cela démontre qu'évaluer le MAL exige souvent d'équilibrer plusieurs objectifs plutôt que d'optimiser une seule mesure isolée."),
    ("h3", "8.3. Probabilité et risque"),
    ("p", "L'analyse du risque considère à la fois la probabilité d'un événement et la gravité de ses conséquences. Un modèle de perte attendue simplifié est : **E(L) = Σᵢ P(Eᵢ) · L(Eᵢ)**, où Eᵢ est un événement possible, P(Eᵢ) sa probabilité, et L(Eᵢ) la perte associée à cet événement. Un événement de faible probabilité peut encore être considéré comme grave si ses conséquences sont suffisamment sévères. *Lien :* le mal peut être évalué non seulement après que le tort se produit, mais aussi à travers les conséquences potentielles des décisions et des actions."),
    ("h3", "8.4. Distinction logique entre vérité et valeur"),
    ("p", "Une affirmation peut être factuellement vraie mais éthiquement nuisible dans son application. De même, une affirmation peut être moralement désirable mais factuellement incorrecte. Au moins deux questions indépendantes doivent donc être posées : (1) L'affirmation est-elle vraie ou étayée par des preuves ? (2) L'action ou la conséquence est-elle éthiquement acceptable ? Cette distinction est importante en science, éducation, communication publique et élaboration des politiques."),
  ]),
  ("9. Exemples et contre-exemples", [
    ("ul", [
      "**Maladie.** Une personne contracte une maladie infectieuse. L'état est mauvais du point de vue médical parce qu'il altère la santé et peut causer de la souffrance. Cependant, la personne n'est pas moralement mauvaise parce qu'elle est tombée malade.",
      "**Malhonnêteté.** Une personne ment délibérément pour obtenir un avantage injuste. L'action est mauvaise parce qu'elle viole les normes d'honnêteté, affaiblit la confiance et peut causer un tort. Même si la personne réussit, le résultat favorable ne rend pas l'action éthiquement bonne.",
      "**Pollution environnementale.** Une usine augmente sa production tout en rejetant des polluants nuisibles dans une rivière. L'augmentation de production peut être économiquement bénéfique, mais la pollution crée des coûts environnementaux et de santé publique. L'évaluation doit tenir compte de toutes les parties affectées.",
      "**Une décision inefficace.** Une entreprise adopte une technologie incapable de supporter sa charge de travail prévue. La décision peut être mauvaise du point de vue de l'ingénierie parce qu'elle ne satisfait pas les exigences fonctionnelles et d'échelle ; cela n'implique pas nécessairement que le décideur a agi de façon contraire à l'éthique.",
      "**Contre-exemple — inconfort temporaire.** Un patient ressent un inconfort pendant un traitement médical nécessaire. L'inconfort est indésirable, mais le traitement peut être bénéfique dans l'ensemble ; l'expérience négative temporaire ne doit pas être automatiquement assimilée à une mauvaise décision.",
      "**Contre-exemple — variation naturelle.** Une plante pousse plus lentement qu'une autre en raison de différences de conditions environnementales. Ce n'est pas intrinsèquement mauvais ; sa signification dépend du contexte biologique et du but de l'évaluation.",
      "**Contre-exemple — une décision impopulaire.** Une décision peut être impopulaire mais éthiquement justifiée, comme une réglementation de sécurité nécessaire malgré un inconvénient temporaire. L'impopularité seule n'établit pas le mal.",
    ]),
  ]),
  ("10. Synthèse et analyse critique", [
    ("p", "Les différentes perspectives peuvent être organisées en six dimensions."),
    ("table", [["Dimension", "Question centrale"],
               ["Valeur", "Selon quels critères une chose est-elle mauvaise ?"],
               ["Tort", "Quel dommage ou quelle souffrance cause-t-elle ?"],
               ["Fonction", "Quelle fonction ou quel but nécessaire ne remplit-elle pas ?"],
               ["Éthique", "Viole-t-elle des principes moraux ou des droits ?"],
               ["Causalité", "Quelles conditions et quels processus l'ont produite ?"],
               ["Contexte", "Qui est affecté, et sur quelle période ?"]]),
    ("h3", "10.1. Le mauvais n'est pas identique au mal moral"),
    ("p", "Une machine cassée est mauvaise du point de vue de l'ingénierie, mais elle n'est pas moralement mauvaise au sens du mal. Une catastrophe naturelle peut causer une souffrance étendue sans résulter d'un agent moralement responsable. Un acte de cruauté délibéré, en revanche, peut être à la fois mauvais et moralement mauvais au sens du mal. La distinction entre tort naturel et faute morale est essentielle — voir la [Stanford Encyclopedia sur le concept de mal](https://plato.stanford.edu/entries/concept-evil/)."),
    ("h3", "10.2. Le mal n'est pas toujours subjectif"),
    ("p", "Les évaluations dépendent de critères, mais cela ne signifie pas que toutes les évaluations sont de simples opinions personnelles. L'eau contaminée peut être démontrée contenir des substances nuisibles par mesure scientifique. Une évaluation morale ou politique peut exiger un raisonnement supplémentaire, mais elle peut encore être étayée par des preuves, des principes éthiques et des normes cohérentes."),
    ("h3", "10.3. Le mal ne doit pas être confondu avec le malheur"),
    ("p", "Une personne subissant un résultat nuisible n'est pas nécessairement responsable de l'avoir causé. Cette distinction est particulièrement importante pour examiner maladie, pauvreté, accidents, catastrophes naturelles et désavantage social."),
    ("h3", "10.4. Le mal peut être individuel ou structurel"),
    ("p", "Le tort peut résulter de la conduite d'un individu, mais il peut aussi naître d'institutions, de politiques, d'arrangements économiques ou de systèmes sociaux. Comprendre le mal exige donc d'examiner à la fois la responsabilité personnelle et les conditions qui façonnent le comportement humain."),
    ("h3", "10.5. L'évaluation du mal doit rester ouverte aux preuves"),
    ("p", "Un jugement peut changer lorsque de nouvelles informations deviennent disponibles. Une pratique autrefois considérée comme inoffensive peut se révéler causer des dommages environnementaux ; une technologie autrefois jugée dangereuse peut devenir plus sûre grâce à une meilleure conception. Cela ne signifie pas que toute valeur est temporaire. Cela signifie qu'une évaluation responsable doit rester ouverte à de meilleures preuves et à un raisonnement plus clair."),
  ]),
  ("11. Relation au BIEN, à la CHANCE et à la MALCHANCE", [
    ("p", "**ÉVALUATION DE VALEUR** — l'évaluation des choses, actions, états et résultats. **LE BIEN** : qualité évaluative positive. **LE MAL** : qualité évaluative négative."),
    ("p", "**APPLICATION AU HASARD ET À L'INCERTITUDE** — **LA CHANCE** : un résultat réel favorable comportant un élément significatif de hasard ou de facteurs hors du contrôle du sujet. **LA MALCHANCE** : un résultat réel défavorable comportant un élément significatif de hasard ou de facteurs hors du contrôle du sujet."),
    ("table", [["Concept", "Question centrale"],
               ["Le Bien", "Qu'est-ce qui rend une chose positivement valable ?"],
               ["Le Mal", "Qu'est-ce qui rend une chose négativement valable ?"],
               ["La Chance", "Pourquoi un résultat réel est-il heureux pour un sujet ?"],
               ["La Malchance", "Pourquoi un résultat réel est-il malheureux pour un sujet ?"]]),
    ("p", "La distinction est la suivante : LE BIEN et LE MAL établissent la dimension évaluative ; LA CHANCE et LA MALCHANCE appliquent cette dimension à des résultats réels impliquant le hasard, la contingence, ou des facteurs hors du contrôle du sujet. **Cela signifie que tout mauvais résultat n'est pas de la malchance, et que tout bon résultat n'est pas de la chance.**"),
  ]),
  ("12. Ce que nous ne savons pas encore", [
    ("ul", [
      "Le mal est-il une propriété objective, une évaluation relationnelle, ou une combinaison des deux ?",
      "Une chose peut-elle être mauvaise sans causer de tort ?",
      "L'absence de bien suffit-elle à expliquer toute forme de mal ?",
      "Où tracer la frontière entre le mauvais ordinaire et le mal moral ?",
      "Une action peut-elle être moralement mauvaise même lorsqu'elle produit des conséquences bénéfiques ?",
      "Comment la société doit-elle distinguer la responsabilité individuelle des causes structurelles du tort ?",
      "Une pratique peut-elle être culturellement acceptée tout en restant éthiquement injustifiable ?",
      "Comment évaluer des valeurs conflictuelles lorsque l'amélioration d'une dimension cause un tort à une autre ?",
      "Une chose peut-elle être mauvaise à court terme mais bonne à long terme ?",
      "Est-il possible d'établir des normes éthiques universelles sans ignorer les différences culturelles et historiques ?",
    ]),
    ("p", "Ces questions relient le MAL à la théorie de la valeur, à l'éthique, à la métaphysique, à la religion, à la philosophie politique et aux sciences sociales."),
  ]),
 ],
 "related": "13. Connaissances liées",
 "good": "Le bien", "good_luck": "La chance", "bad_luck": "La malchance",
 "wiki_hub": "Système de connaissances Wiki", "learn_math": "Apprendre les mathématiques",
 "related_core": "Concepts centraux : Le bien · Le mal moral (en préparation) · La chance · La malchance · Tort (en préparation) · Souffrance (en préparation) · Faute (en préparation) · Péché (en préparation) · Vertu (en préparation) · Vice (en préparation) · Justice (en préparation) · Injustice (en préparation) · Moralité (en préparation) · Responsabilité (en préparation) · Risque (en préparation) · Incertitude (en préparation) · Déficience (en préparation) · Corruption (en préparation) · Bien-être humain (en préparation) · Inégalité sociale (en préparation).",
 "related_disc": "Disciplines liées — Philosophie : théorie de la valeur, éthique, métaphysique, philosophie de la religion. Religion : éthique bouddhique, théologie chrétienne, philosophie hindoue, confucianisme. Biologie : maladie, adaptation, sélection naturelle. Médecine : santé, prévention des maladies, santé publique. Psychologie : comportement nuisible, biais cognitifs, bien-être mental. Sociologie : inégalité structurelle, tort social, comportement institutionnel. Sciences de l'environnement : pollution, biodiversité, dégradation écologique. Mathématiques : probabilité, analyse du risque, optimisation. Sciences de l'information : qualité des données, désinformation, intégrité de l'information.",
 "references": "14. Références et lectures complémentaires",
 "discussion": "Participer à la discussion", "invite": "Envoyer un contre-exemple ou une correction de source",
 "history": "15. Historique de la définition",
 "versions": "Version 0.1 : définit le mal principalement comme une qualité indésirable ou nuisible. Version 1.0 (2026-12-15) : établit un cadre évaluatif plus large couvrant tort, déficience, faute éthique, échec fonctionnel, contexte et conséquences à long terme, en intégrant les perspectives philosophique, religieuse, scientifique, culturelle et sociale. La définition anglaise est conservée mot pour mot comme définition originale ; le vietnamien et le français en sont des traductions fidèles.",
 "principle": "**Principe éditorial CarboEvera.** Ne laissez jamais « mauvais » sans examen. Demandez : mauvais pour qui, mauvais sous quel rapport, selon quelle norme, causé par quelles conditions, aux dépens de qui, et sur quelle durée ? Distinguez le tort de la faute, le malheur de la responsabilité, et une action de la personne entière. **Nommez le critère. Examinez les conditions. Pesez les conséquences. Révisez quand la réalité répond.**",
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
        f'<p><a data-ce-concept-id="CE-CON-000003" href="/{lang}/wiki/good/">{escape(t["good"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000001" href="/{lang}/wiki/good-luck/">{escape(t["good_luck"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000002" href="/{lang}/wiki/bad-luck/">{escape(t["bad_luck"])}</a> · '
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


