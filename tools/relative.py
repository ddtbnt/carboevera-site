"""Public V1.1 Relative entry for the shared Wiki reader.

Canonical concept CE-CON-000005. Original CarboEvera definition
(epistemic status: proposed), informed by established philosophical,
scientific and religious knowledge. Not an established fact.
"""
import re
from html import escape

VERSION = "1.1"
DEFINITION = {
    "en": "Relative is the property that expresses the degree, value, or meaning of a thing, event, or outcome when considered in relation to a subject, a reference object, or a defined set of conditions. Relativity arises from dependence on relationships, conditions, and influencing factors that the subject cannot fully identify, control, or bound.",
    "vi": "Tương đối là tính chất thể hiện mức độ, giá trị hoặc ý nghĩa của một sự vật, sự kiện hay kết quả khi được xem xét trong mối quan hệ với một chủ thể, một đối tượng tham chiếu hoặc một tập hợp điều kiện xác định. Tính tương đối hình thành từ sự phụ thuộc vào các mối quan hệ, điều kiện và yếu tố tác động mà chủ thể không thể xác định, kiểm soát hoặc giới hạn một cách đầy đủ.",
    "fr": "Relatif est la propriété qui exprime le degré, la valeur ou le sens d'une chose, d'un événement ou d'un résultat lorsqu'ils sont considérés en relation avec un sujet, un objet de référence ou un ensemble défini de conditions. La relativité naît de la dépendance à l'égard de relations, de conditions et de facteurs d'influence que le sujet ne peut ni identifier, ni contrôler, ni délimiter entièrement.",
}

SOURCES = {
    "sep_spacetime": ("Stanford Encyclopedia of Philosophy, “Absolute and Relational Theories of Space and Motion” / spacetime theories", "https://plato.stanford.edu/entries/spacetime-theories/"),
    "einstein": ("Albert Einstein, “On the Electrodynamics of Moving Bodies” (1905), English translation", "https://www.fourmilab.ch/etexts/einstein/specrel/www/"),
    "bipm": ("BIPM, SI base units — the speed of light in vacuum as a defining constant", "https://www.bipm.org/en/measurement-units/si-base-units"),
    "nist": ("NIST CODATA, Fundamental Physical Constants", "https://physics.nist.gov/cuu/Constants/"),
    "sep_heraclitus": ("Stanford Encyclopedia of Philosophy, “Heraclitus”", "https://plato.stanford.edu/entries/heraclitus/"),
    "sep_protagoras": ("Stanford Encyclopedia of Philosophy, “Protagoras”", "https://plato.stanford.edu/entries/protagoras/"),
    "sep_plato": ("Stanford Encyclopedia of Philosophy, “Plato”", "https://plato.stanford.edu/entries/plato/"),
    "sep_aristotle_cat": ("Stanford Encyclopedia of Philosophy, “Aristotle's Categories”", "https://plato.stanford.edu/entries/aristotle-categories/"),
    "sep_kant": ("Stanford Encyclopedia of Philosophy, “Immanuel Kant”", "https://plato.stanford.edu/entries/kant/"),
    "sep_hegel": ("Stanford Encyclopedia of Philosophy, “Georg Wilhelm Friedrich Hegel”", "https://plato.stanford.edu/entries/hegel/"),
    "sep_madhyamaka": ("Stanford Encyclopedia of Philosophy, “Madhyamaka”", "https://plato.stanford.edu/entries/madhyamaka/"),
    "sep_daoism": ("Stanford Encyclopedia of Philosophy, “Daoism”", "https://plato.stanford.edu/entries/daoism/"),
    "suttacentral_sn12": ("Paṭiccasamuppāda Sutta (Saṃyutta Nikāya 12.1), SuttaCentral — dependent origination", "https://suttacentral.net/sn12.1/en/sujato"),
}

EN = {
 "domains": "Knowledge domains: Philosophy · Physics · Mathematics · Religion · Psychology · Sociology · Economics · Everyday Life",
 "status": "Epistemic status: original CarboEvera definition (proposed), informed by established philosophical, scientific, religious, and everyday knowledge — not an established scientific fact and not an absolute, universal standard.",
 "definition": "1. Original Definition",
 "central": "**The central idea:** Relative describes a property, value, judgment, or description whose meaning, truth, or significance depends on a specified reference, subject, condition, scale, framework, or relationship, rather than being determined independently of every context. In simpler terms, words such as *near* and *far*, *large* and *small*, *hot* and *cold*, *expensive* and *cheap*, or *good* and *bad* usually need further questions: **relative to what, for whom, under what conditions, by what standard, and at what time?** The general concept of the relative must also be distinguished from *relativity*: in physics, relativity refers specifically to Einstein’s special and general theories of space, time, motion, and gravitation, whereas *relative* is a much broader concept used in philosophy, science, religion, economics, and ordinary life. Neither should simply be equated with philosophical relativism, which makes further claims about truth, knowledge, or values. **The subject does not necessarily lose control entirely:** a subject may control some conditions while still being affected by conditions outside its control. A farmer can control seed, fertilizer, and cultivation methods, but cannot fully control the weather; the harvest therefore remains relative to conditions that cannot be controlled.",
 "sections": [
  ("2. Understanding Relativity", [
    ("p", "To call something relative is not to say that it is unreal, imaginary, or merely a matter of taste. It is to say that its description is incomplete until the relevant relationship is made explicit. A distance, a temperature, a price, a success, or a rainfall may be perfectly real, while words such as *near*, *hot*, *expensive*, *successful*, or *welcome* depend on the standpoint from which they are judged."),
    ("p", "A careful relative judgment normally involves eight factors:"),
    ("ul", [
      "**The subject:** the person, organism, community, or system for whom the judgment is made.",
      "**The object or event:** what is being described or evaluated.",
      "**The reference point:** the person, place, object, baseline, or frame of reference used for comparison.",
      "**The conditions:** the physical, social, economic, biological, or historical circumstances in which the relationship occurs.",
      "**The scale and units:** the measure being used, such as metres, degrees, money, time, risk, or effort.",
      "**The purpose or need:** what the subject is trying to do, obtain, avoid, or protect.",
      "**The time:** when the judgment is made, over what period, and whether circumstances may change.",
      "**The criterion or standard:** the rule by which something counts as large or small, sufficient or insufficient, beneficial or harmful, true within a framework or false within it.",
    ]),
    ("p", "Changing any one of these factors can change the judgment without changing the underlying event. This is why an apparently simple statement often hides an unfinished comparison. “It is far” may mean far for a child on foot, near for a cyclist, and negligible for an aircraft. The distance has not changed; the subject, means of travel, purpose, and standard have."),
    ("h3", "2.1 The subject: rainfall, the farmer, and the event"),
    ("p", "Consider rainfall over a farming district. For a farmer whose crops have been suffering from drought, steady rain may be timely, valuable, and even lifesaving. For the organizer of an outdoor event in the same district, the same rain may disrupt the programme, reduce attendance, and create financial loss. Neither person is necessarily mistaken. They stand in different relationships to the same event."),
    ("p", "This example shows why **the event must be distinguished from its evaluation**. The event is that a certain amount of rain fell at a particular place and time. The evaluation is that the rain was welcome, damaging, sufficient, excessive, fortunate, or unfortunate for a particular subject. Confusing these two levels produces needless disagreement: people argue as though one of them must be denying the rain itself, when in fact they are evaluating its consequences from different positions."),
    ("h3", "2.2 Conditions beyond control and the objective event"),
    ("p", "The farmer also illustrates the role of conditions that the subject does not control. A farmer may prepare the soil, choose seed, maintain irrigation, and watch forecasts, but cannot command the timing, quantity, intensity, or distribution of rain. The value of the rainfall therefore depends partly on the farmer’s needs and preparations, and partly on natural conditions outside the farmer’s control. Relativity here does not mean that the farmer invents the weather; it means that the significance of the weather arises through a relationship between an uncontrolled event and a vulnerable, purposeful subject."),
    ("p", "At the same time, the objective event remains independent of any one evaluation. Rain gauges can measure precipitation whether the farmer celebrates it or the event organizer regrets it. Rivers rise, soil absorbs water, and roads become wet regardless of whether somebody calls the result good or bad. **Relativity of evaluation does not abolish objectivity of occurrence.** A mature account must hold both truths together: events can be objectively described, while their meaning and value often depend on relationships."),
  ]),
  ("3. Relative and Absolute", [
    ("p", "The contrast between *relative* and *absolute* is useful only when the scope of each claim is stated. Many disputes arise because a claim that is dependable within a limited framework is presented as though it were independent of every framework, or because a judgment that depends on context is dismissed as though it had no factual basis at all."),
    ("h3", "3.1 The relative: one kilometre, near or far"),
    ("p", "One kilometre is a definite distance, but whether it is *near* or *far* is relative. It may be near for a healthy adult walking to a shop, far for an injured person, trivial for a train, and impossibly far for someone who must arrive within one minute without transport. The measured distance is stable; the practical description depends on the subject, capacity, purpose, available means, and time allowed."),
    ("p", "The same pattern appears throughout language. A salary may be high relative to local living costs but low relative to another country. A room may be large for one person and small for a family. A delay of ten minutes may be insignificant during a holiday and disastrous before a departing flight. In each case, the relative term compresses a comparison that should be unpacked before it is used in argument or decision-making."),
    ("h3", "3.2 The conditionally absolute: mathematics, programs, and the laboratory"),
    ("p", "Some claims are absolute **within stated conditions**. In standard arithmetic, 2 + 2 = 4 does not depend on personal preference. A computer program, given the same code, input, environment, and deterministic rules, produces the same output. A laboratory measurement can be treated as settled within a specified protocol, instrument calibration, uncertainty range, and set of background assumptions."),
    ("p", "These are conditionally absolute claims: they are not open to arbitrary revision inside their framework, but their authority depends on that framework being the relevant one. Change the axioms, the program, the input data, the instrument, or the experimental conditions, and the result may legitimately change. Conditional absoluteness is therefore neither weakness nor mere opinion. It is disciplined certainty with its boundaries made visible."),
    ("h3", "3.3 The unconditionally absolute: a metaphysical claim"),
    ("p", "An unconditionally absolute claim goes further. It asserts that something holds independently of every subject, condition, framework, time, and point of view. Claims about an ultimate reality, an unconditioned divine nature, an eternal moral law, or the final structure of being often take this form. Such claims belong primarily to metaphysics and theology rather than to ordinary measurement."),
    ("p", "This does not make unconditional absolutes meaningless, but it does change how they must be discussed. They cannot be established merely by pointing to a result that is absolute within mathematics, a computer system, or a laboratory protocol. A claim about all reality requires a different kind of argument from a claim that is secure inside a defined domain. Keeping that distinction clear protects both science and metaphysics from being asked to do work they cannot do in the same way."),
    ("h3", "3.4 Scope matters"),
    ("p", "Before calling a claim relative or absolute, its scope should be specified through at least five conditions:"),
    ("ul", [
      "**Reference:** compared with what, or measured from which standpoint?",
      "**Domain:** in which field, population, place, or range of cases is the claim meant to hold?",
      "**Assumptions:** which axioms, definitions, models, or background beliefs are being accepted?",
      "**Units and methods:** how is the quantity measured, calculated, observed, or verified?",
      "**Time and circumstance:** when, for how long, and under what changing conditions does the claim remain valid?",
    ]),
    ("p", "**Conclusion: do not ask only whether something is relative or absolute; ask relative to what, and absolute within what scope.**"),
  ]),
  ("4. Relative Does Not Mean Arbitrary", [
    ("p", "A common misunderstanding treats *relative* as a synonym for *arbitrary*, *random*, or *whatever anyone feels*. That is a serious error. A relative judgment can be constrained by facts, measurements, causal relationships, and shared standards. It becomes arbitrary only when no relevant reference, evidence, or criterion can be given."),
    ("p", "Temperature provides a clear example. Whether 30°C feels hot depends on climate, humidity, clothing, health, activity, and what a person is accustomed to. In that sense, *hot* is relative. But the temperature itself can be measured, heat can injure the body, crops can fail, and materials can expand or melt under definite conditions. Personal comfort varies; physical consequences do not become imaginary merely because comfort is relative."),
    ("p", "Investment returns show the same structure. A return of 8 per cent in a year may be excellent when inflation is low, risk is modest, and comparable investments returned 2 per cent. The same 8 per cent may be disappointing when inflation is 10 per cent, the investment was highly risky, or the relevant benchmark returned 20 per cent. The judgment is relative to inflation, risk, time horizon, liquidity needs, and alternatives, but it is not arbitrary: the numbers and constraints can be examined."),
    ("p", "**Relative means dependent on a relationship; arbitrary means lacking a justifying relationship.** The first invites clarification, while the second evades it."),
  ]),
  ("5. The Relative in Science", [
    ("h3", "5.1 Einstein: frame-dependent quantities and invariants"),
    ("p", "Einstein’s theories are often summarized by the slogan “everything is relative,” but that slogan reverses an essential part of the science. In special relativity, measurements of duration, length, and simultaneity depend on the observer’s inertial frame of reference. Two observers in relative motion can legitimately assign different times and lengths to the same physical situation. Einstein’s 1905 paper introduced this rethinking of space and time: [Einstein, “On the Electrodynamics of Moving Bodies” (1905)](https://www.fourmilab.ch/etexts/einstein/specrel/www/)."),
    ("p", "Yet relativity also identifies invariants: quantities and laws that remain the same across frames. The speed of light in vacuum is invariant for all inertial observers, the laws of physics take the same form in every inertial frame, and the spacetime interval is preserved even when separate spatial and temporal measurements differ. In general relativity, gravitation is described through the curvature of spacetime, while the theory still seeks laws that do not depend on an arbitrary choice of coordinates. For the longer philosophical background of absolute and relational space and time, see the [Stanford Encyclopedia of Philosophy, “Absolute and Relational Theories of Space and Motion”](https://plato.stanford.edu/entries/spacetime-theories/)."),
    ("p", "The scientific lesson is therefore double-sided. Some descriptions are frame-dependent, but frame-dependence is governed by precise transformation rules and balanced by invariants. Relativity is not permission to say anything; it is a stricter account of what changes, what remains invariant, and how different descriptions are related."),
    ("h3", "5.2 The speed of light: limits, apparent exceptions, and undiscovered possibilities"),
    ("p", "The speed of light in vacuum, *c*, is a limiting speed for the transport of matter, energy, and information in established physics. A massive object can approach *c* but cannot reach or exceed it with finite energy. This is a central result of special relativity and is supported by extensive experimental evidence."),
    ("p", "Apparent exceptions must be described carefully. In Cherenkov radiation, a charged particle moves through a material medium faster than light propagates through that medium, producing a characteristic glow. It does not exceed *c*, the speed of light in vacuum; light itself travels more slowly in the medium. Likewise, the expansion of the universe can make very distant galaxies recede from us at rates greater than *c* in cosmological models, but this is not an object moving locally through space faster than light or sending a signal faster than *c*."),
    ("p", "It is also necessary to distinguish the **undiscovered** from the **demonstrated**. Physics remains open to revision, and future evidence could transform present theories. But the bare possibility that something faster than light might one day be discovered is not evidence that it exists. A responsible statement is: no confirmed observation has demonstrated superluminal signalling or motion in violation of relativity, while science continues to test its limits."),
    ("h3", "5.3 Constants: defined, measured, and dimensionless"),
    ("p", "Physical constants illustrate different kinds of stability. Some are exact because the system of units defines them that way; others must be measured and carry experimental uncertainty; still others are dimensionless numbers whose values do not depend on human choices of units."),
    ("table", [
      ["Constant", "Status", "Why it matters"],
      ["Speed of light in vacuum, *c*", "Exactly 299,792,458 metres per second by SI definition", "It anchors the definition of the metre and expresses an invariant limit in relativity."],
      ["Gravitational constant, *G*", "Measured experimentally, with comparatively large uncertainty", "Its value must be determined through difficult experiments; it is not fixed by definition in the same way."],
      ["Fine-structure constant, α", "Dimensionless, approximately 1/137", "Because it has no units, its value cannot be changed merely by redefining metres, seconds, or kilograms."],
    ]),
    ("p", "The International System of Units defines its base units through fixed constants; see the [BIPM, SI base units](https://www.bipm.org/en/measurement-units/si-base-units). Current recommended values and uncertainties for physical constants are maintained by [NIST CODATA](https://physics.nist.gov/cuu/Constants/). The contrast is instructive: *c* is exact within the SI because the unit system is built around it, *G* remains a measured quantity, and the fine-structure constant is especially significant because, being dimensionless, it speaks more directly about nature rather than about our measuring conventions."),
  ]),
  ("6. Philosophical Perspectives", [
    ("p", "Philosophy has repeatedly returned to the tension between change and order, standpoint and truth, relation and substance. Different thinkers have drawn the boundary between the relative and the absolute in very different places."),
    ("p", "**Heraclitus** is associated with the image of a world in flux: things change, opposites transform into one another, and stability is never simple permanence. Yet Heraclitus also spoke of the *Logos*, an underlying rational order through which change can be understood. His thought is therefore not a simple claim that everything is chaotic or subjective; flux and order belong together. See the [Stanford Encyclopedia of Philosophy, “Heraclitus”](https://plato.stanford.edu/entries/heraclitus/)."),
    ("p", "**Protagoras** is remembered for the saying that the human being is the measure of all things. This can be read as a challenge to claims of standpoint-free knowledge: what appears true, useful, or good may depend on the perceiver and the community. Later philosophy has debated whether this leads to relativism, pragmatism, or a more limited insight into perception and judgment. See the [Stanford Encyclopedia of Philosophy, “Protagoras”](https://plato.stanford.edu/entries/protagoras/)."),
    ("p", "**Plato** moved in the opposite direction by positing Forms: intelligible realities such as Justice, Beauty, and the Good, by participation in which particular things are just, beautiful, or good. Particular judgments may vary and deceive, but they point toward standards that are not created by preference. Platonism therefore treats many relative appearances as shadows or copies of a more stable order."),
    ("p", "**Aristotle** gave relation a disciplined place in logic and metaphysics. In his categories, some things are said in relation to others: larger and smaller, double and half, parent and child. A relation requires relata, and changing one side can change the truth of the relational description. Aristotle also distinguished what is good without qualification from what is good for a particular person or in particular circumstances, showing that contextual judgment need not destroy objective standards."),
    ("p", "The debate between **Newton and Leibniz** made the issue physical as well as metaphysical. Newton treated space and time as absolute frameworks within which bodies move. Leibniz argued for a relational account: space is an order of coexisting things and time an order of successions, rather than independent containers. Modern physics has transformed both positions, but their dispute still clarifies the central question: are space and time independent realities, relations among events, or structures described differently at different levels?"),
    ("p", "**Kant** argued that human experience is structured by conditions of the mind, including space, time, and categories of understanding. We know phenomena — things as they appear under those conditions — while things in themselves remain beyond direct theoretical knowledge. This is not the claim that each person invents a private world; the conditions are universal for human cognition, which is why objective experience is possible. See the [Stanford Encyclopedia of Philosophy, “Immanuel Kant”](https://plato.stanford.edu/entries/kant/)."),
    ("p", "**Hegel** treated concepts and forms of life as developing through contradiction, mediation, and historical movement. A one-sided position reveals its limits and is taken up into a richer whole. Truth is therefore not a frozen slogan detached from process, but neither is it mere opinion: it must survive the labour of negation and integration. See the [Stanford Encyclopedia of Philosophy, “Georg Wilhelm Friedrich Hegel”](https://plato.stanford.edu/entries/hegel/)."),
    ("p", "Taken together, these perspectives warn against two opposite simplifications: denying that standpoint and relation matter, and concluding that because they matter, nothing stable can be known."),
  ]),
  ("7. Wisdom Across Religions and Civilizations", [
    ("p", "Religious traditions also reflect on dependence, relationship, and ultimate reality, but they do so with different doctrines, practices, and aims. Their insights may illuminate one another, yet they should not be flattened into a single message."),
    ("p", "In **Buddhism**, *pratītyasamutpāda*, dependent origination, teaches that phenomena arise in dependence on conditions. The early formulation can be read in [SuttaCentral, SN 12.1](https://suttacentral.net/sn12.1/en/sujato). In Mahāyāna thought, especially Madhyamaka, *śūnyatā* or emptiness means that things lack independent, inherent existence; they exist dependently and conventionally, not as self-sufficient essences. This is not simple nihilism, because causal and ethical consequences remain real at the conventional level. See the [Stanford Encyclopedia of Philosophy, “Madhyamaka”](https://plato.stanford.edu/entries/madhyamaka/)."),
    ("p", "In **Taoism**, yin and yang name complementary, interdependent tendencies rather than isolated absolutes. Light and dark, activity and receptivity, expansion and contraction define and transform one another within a dynamic whole. Balance is therefore relational and changing, not a fixed midpoint imposed from outside. See the [Stanford Encyclopedia of Philosophy, “Daoism”](https://plato.stanford.edu/entries/daoism/)."),
    ("p", "**Hindu traditions** contain several major accounts of the relation between the self, the world, and ultimate reality. Advaita Vedānta teaches non-duality: Ātman and Brahman are ultimately one, and plurality belongs to a lower level of appearance or ignorance. Dvaita maintains a real distinction between God, selves, and matter. Viśiṣṭādvaita, qualified non-dualism, understands selves and the world as real modes or body of Brahman, inseparable from the divine yet not simply identical in every respect. The coexistence of these schools shows that “the Hindu view” cannot responsibly be reduced to one formula."),
    ("p", "In **Christianity**, God is confessed as creator and ultimate ground of reality, and divine truth, goodness, and faithfulness are often spoken of in absolute terms. This is a theological claim about God and creation. It should not be confused with a scientific measurement, nor should scientific frame-dependence be treated as either proving or disproving the doctrine. Theology and science ask different kinds of questions, even when believers and scientists bring them into dialogue."),
    ("p", "**Confucian thought** emphasizes persons through relationships and roles: parent and child, ruler and minister, husband and wife, elder and younger, friend and friend. Virtue is expressed through fitting conduct within these relations, cultivated by ritual, learning, and humaneness. The self is therefore not treated as an isolated unit first and related only afterwards; relationship is partly constitutive of moral identity."),
    ("p", "**These traditions are not interchangeable.** Dependent origination, yin-yang complementarity, Advaita non-duality, Christian creation, and Confucian relational ethics arise from different histories and answer different questions. Respectful comparison begins by preserving those differences rather than using every tradition as decoration for a conclusion reached in advance."),
  ]),
  ("8. The Relative in Everyday Life", [
    ("p", "Everyday language is full of relative judgments whose hidden comparisons become visible as soon as circumstances change. Learning to notice them improves both reasoning and empathy."),
    ("p", "**Distance:** Ten kilometres may be a short drive, a demanding walk, a routine cycling commute, or an impossible journey for someone ill, elderly, or carrying a heavy load. The number is exact, but its practical meaning depends on body, transport, terrain, weather, safety, and time."),
    ("p", "**Temperature:** A temperature that feels mild after a cold winter may feel oppressive during humid summer work. Clothing, health, age, activity, housing, and acclimatization all affect the judgment. The thermometer gives a shared measure; lived experience gives the relationship."),
    ("p", "**Money:** The same sum can be negligible, useful, or life-changing depending on income, debts, prices, family responsibilities, and available alternatives. Calling something expensive therefore requires a reference: expensive compared with other products, with a monthly wage, with its durability, or with the cost of doing without it?"),
    ("p", "**Success:** Success is relative to goals, starting point, resources, obstacles, and time. A small business that survives its first year may have achieved more, relative to its conditions, than a large firm that grows slightly from an immense base. A student’s improvement from failure to competence may represent greater achievement than another student’s effortless top mark. Without a baseline, praise and blame easily become unjust."),
    ("p", "**A rainstorm** can carry four different meanings at once:"),
    ("ul", [
      "For the **farmer** facing drought, it may save the crop and restore hope.",
      "For the **outdoor event organizer**, it may cancel performances and cause losses.",
      "For the **reservoir or water manager**, it may replenish storage while also requiring flood control.",
      "For the **delivery rider or flood-prone resident**, it may mean danger, delay, damaged property, or a threat to life.",
    ]),
    ("p", "No single adjective — good, bad, fortunate, disastrous — captures the rainstorm for everyone. The responsible question is not which label wins in the abstract, but which relationship is being described and what consequences follow for each subject."),
  ]),
  ("9. Relationship to Good, Bad, Good Luck, and Bad Luck", [
    ("p", "The concept of the relative connects the neighbouring CarboEvera concepts of Good, Bad, Good Luck, and Bad Luck. It explains how the same event can receive different evaluations without forcing us to deny the event itself."),
    ("h3", "9.1 Relative and Good"),
    ("p", "Good is a positive evaluative quality attributed when something contributes to a defined value, need, purpose, or standard in a particular context. Relativity enters because the relevant subject, need, and standard must be specified. Rain is good for the drought-stricken farmer’s crop, medicine is good for a patient when correctly prescribed and dosed, and criticism is good when it helps a person improve rather than merely humiliating them. In each case, goodness is relational but answerable to consequences."),
    ("h3", "9.2 Relative and Bad"),
    ("p", "Bad is a negative evaluative quality attributed when something causes harm, creates deficiency, violates a relevant standard, or fails a defined need or purpose in context. The same rain may be bad for a flooded home; the same medicine may be bad at the wrong dose or for the wrong patient; the same criticism may be bad when it is false, cruel, or badly timed. Relativity does not excuse harm. It helps locate the harm precisely: bad for whom, in what respect, through which mechanism, and over what period?"),
    ("h3", "9.3 Relative and Good Luck"),
    ("p", "Good Luck is a random outcome that has actually occurred, is evaluated by the subject as beneficial to that subject, and arises from interacting relations and conditions not fully under the subject’s control, judged according to the subject’s needs, goals, and circumstances at the time. Rain arriving just before a crop fails can therefore be good luck for the farmer: the timing is not fully controlled, the outcome is real, and its benefit depends on the farmer’s need at that moment."),
    ("h3", "9.4 Relative and Bad Luck"),
    ("p", "Bad Luck is the corresponding harmful case: a random outcome that has actually occurred, is evaluated by the subject as detrimental, and arises from interacting relations and conditions not fully under the subject’s control, judged according to needs, goals, and circumstances at the time. The same rain may be bad luck for the event organizer whose one outdoor festival is ruined, or for a resident whose home floods. Luck is therefore not a substance carried by the event alone; it emerges in the relation between chance, control, vulnerability, timing, and evaluation."),
    ("p", "The farmer-and-rain example can be separated into three levels:"),
    ("table", [
      ["Level", "Question", "Farmer and rain"],
      ["Event", "What happened?", "A measured amount of rain fell at a particular place and time."],
      ["Relationship", "How does the event stand in relation to the subject and conditions?", "The crops needed water, the farmer could not control the weather, and the rain arrived before irreversible damage."],
      ["Evaluation", "How is the outcome judged?", "The rain is good for the crop and, because its timing was beyond full control, may count as good luck for the farmer."],
    ]),
    ("p", "Keeping these levels distinct prevents a common confusion: treating an evaluation as though it were the event, or treating a fortunate relationship as though chance had been deliberately arranged for one person’s benefit."),
  ]),
  ("10. A Four-Layer Framework", [
    ("p", "For analysis and discussion, relative judgments can be organized into four layers. The framework is a practical tool, not a claim that reality itself is divided into four separate compartments."),
    ("table", [
      ["Layer", "Focus", "Guiding question"],
      ["1. Event or fact", "What can be observed, measured, or established", "What happened, where, when, and with what magnitude?"],
      ["2. Relation or reference", "The standpoint, comparison, conditions, and framework", "Relative to what, for whom, and under what conditions?"],
      ["3. Evaluation", "The value, meaning, or classification assigned", "By what criterion is it good, bad, large, small, near, far, fortunate, or unfortunate?"],
      ["4. Consequence and action", "Effects over time and the response they justify", "What follows, who bears the cost or benefit, and what should be done or revised?"],
    ]),
    ("p", "Disagreement becomes clearer when the layer of disagreement is identified. Two people may agree about the event but differ about the reference point; agree about the relationship but use different criteria; or agree about the evaluation but dispute the proper action. Moving layer by layer is slower than exchanging slogans, but it reveals where evidence, empathy, or negotiation is actually needed."),
  ]),
  ("11. Seven Principles", [
    ("p", "The following principles summarize a disciplined way to use the concept of the relative:"),
    ("ul", [
      "**Specify the reference.** Never leave a comparison unfinished when a decision depends on it: relative to what, for whom, and by what standard?",
      "**Separate event from evaluation.** Establish what happened before arguing about whether it was good, bad, fortunate, or unfortunate.",
      "**State the scope.** Identify the domain, assumptions, units, methods, and period within which a claim is meant to hold.",
      "**Do not confuse relative with arbitrary.** A context-dependent judgment can still be measured, tested, justified, and corrected.",
      "**Look for invariants.** When descriptions change across frames or standpoints, ask what remains stable and what transformation rules connect the descriptions.",
      "**Consider other subjects.** The same event may benefit one person, harm another, and affect a wider community or ecosystem in yet another way.",
      "**Revise with evidence and time.** Conditions change, knowledge improves, and yesterday’s fitting judgment may become today’s error; revision is a strength, not a defeat.",
    ]),
  ]),
  ("12. Final Perspective", [
    ("p", "The relative is not a weakness in human thought. It is a reminder that many properties and judgments become intelligible only through relationship: between subject and event, measure and scale, need and condition, frame and invariant, present circumstance and future consequence. The absolute, likewise, should not be used as a rhetorical weapon. A claim may be secure within a defined scope, proposed as an unconditional metaphysical truth, or asserted without the work needed to support either status."),
    ("p", "Two questions therefore accompany every serious use of these words: **Relative to what? Absolute within what scope?** They do not end inquiry; they make inquiry honest. They force hidden comparisons into the open, protect objective facts from being dissolved into opinion, and protect human evaluations from being mistaken for facts independent of every subject."),
    ("p", "**Name the relationship. State the scope. Seek the invariant. Respect the subject. Revise when reality answers.**"),
  ]),
  ("13. Examples and Counterexamples", [
    ("p", "**Counterexample to an absolute claim about distance:** “One kilometre is far” sounds simple, but it fails as an unconditional claim. One kilometre is far for a toddler expected to walk alone, moderate for an adult pedestrian, near for a cyclist, and negligible for a passenger aircraft. The counterexample does not deny the distance; it refutes the attempt to turn a practical, subject-dependent description into an absolute property."),
    ("p", "**Relative price:** A meal costing the same amount in two cities may be inexpensive in one and costly in the other once wages, rent, ingredients, portion size, quality, and alternatives are considered. Price is a number, but *expensive* is a relationship among price, resources, need, and substitutes. This example also shows why relative judgments can be investigated rather than merely asserted."),
    ("p", "**Counterexample to “everything is relative”:** The invariant speed of light in vacuum and the frame-independence of physical laws in relativity count against the slogan that everything is relative in the sense of arbitrary or standpoint-created. Observers may measure different durations and lengths, but they are related by exact rules, and *c* remains invariant. A theory famous for relativity thus provides one of the strongest scientific counterexamples to careless relativism."),
    ("p", "**A further test:** If a claim survives a change of subject, reference point, units, and conditions, it may be conditionally or unconditionally absolute within the tested scope. If it changes in a regular, explainable way, it is relative but lawful. If it changes with no stable reference or evidence, it approaches arbitrariness. These distinctions are more useful than a single contest between the words *relative* and *absolute*."),
  ]),
  ("14. Open Questions", [
    ("ul", [
      "Which human judgments, if any, are valid independently of every subject, culture, and historical condition, and how could that independence be demonstrated?",
      "Where should the boundary be drawn between a conditionally absolute scientific claim and a metaphysical claim about unconditional reality?",
      "Can moral values be genuinely binding while still depending on relationships, vulnerability, and circumstances?",
      "How should societies decide when the same event benefits one group and seriously harms another, without reducing the decision to the loudest standpoint?",
      "Are the constants of nature truly constant across cosmic time and space, and what evidence would be strong enough to revise that assumption?",
      "Does dependent origination in Buddhism illuminate scientific accounts of relational reality, or does comparison risk confusing different kinds of explanation?",
      "How can education teach both respect for different standpoints and resistance to arbitrary claims that ignore evidence?",
      "When an evaluation changes over time, has the original judgment been refuted, or has the relationship that made it fitting simply ceased to hold?",
    ]),
  ]),
 ],
 "related": "15. Related Knowledge",
 "good": "Good",
 "bad": "Bad",
 "good_luck": "Good Luck",
 "bad_luck": "Bad Luck",
 "wiki_hub": "Wiki knowledge system",
 "learn_physics": "Learn Physics",
 "related_core": "Core concepts: Good · Bad · Good Luck · Bad Luck · Absolute · Relation (planned) · Frame of Reference (planned) · Invariant (planned) · Chance · Causality · Value · Context (planned).",
 "related_disc": "Related disciplines — Philosophy: metaphysics, epistemology, ethics, philosophy of science. Physics: special and general relativity, measurement, physical constants. Mathematics: axioms, invariance, scale, and reference frames. Religion: Buddhism, Taoism, Hindu philosophy, Christian theology, Confucian ethics. Economics: relative price, income, risk, and benchmarks. Psychology and sociology: standpoint, comparison, norms, and social position.",
 "references": "16. References and Further Reading",
 "discussion": "Join the discussion",
 "invite": "Send a counterexample or a source correction",
 "history": "17. Definition History",
 "versions": "Version 1.0 (2026-12-15): first publication. The English definition is presented as the Original Definition; Vietnamese and French are faithful translations. The article distinguishes the broad concept of the relative from physical relativity and from philosophical relativism, separates event, relationship, and evaluation, and connects Relative with Good, Bad, Good Luck, and Bad Luck. Version 1.1 (2026-12-15): the canonical Vietnamese definition was adopted verbatim at the head of the Vietnamese article, with faithful English and French translations; it stresses that the subject does not necessarily lose control entirely — some conditions can be controlled while others remain outside control, as with the farmer, seed, fertilizer, and weather. Absolute (CE-CON-000006) is now linked as its counterpart concept.",
 "principle": "**CarboEvera editorial principle.** Never leave “relative” or “absolute” unexamined. Ask: relative to what, for whom, under what conditions, by what standard, over what time — and absolute within what scope? **Name the relationship. State the scope. Seek the invariant. Respect the subject. Revise when reality answers.**",
}


VI = {
 "domains": "Lĩnh vực tri thức: Triết học · Vật lý · Khoa học đo lường · Tôn giáo học · Tâm lý học · Xã hội học · Đời sống",
 "status": "Trạng thái nhận thức: định nghĩa gốc của CarboEvera (đề xuất), được xây dựng trên tri thức triết học và khoa học đã xác lập — không phải một sự thật khoa học đã được chứng minh, cũng không phải một chuẩn mực tuyệt đối, phổ quát. Trong tiếng Việt, cần phân biệt *tương đối* (tính chất của một sự vật trong quan hệ với chủ thể, đối tượng khác, điểm tham chiếu hoặc điều kiện xác định) với *thuyết tương đối* của Einstein và với *tính tương đối* nói chung như một chủ đề rộng hơn.",
 "definition": "1. Định nghĩa gốc",
 "central": "**Ý tưởng trung tâm:** Nói một điều là tương đối là nói rằng độ lớn, giá trị, ý nghĩa hay tầm quan trọng của nó chưa thể hiểu đúng nếu tách khỏi quan hệ của nó với một chủ thể, một đối tượng khác, một điểm tham chiếu hoặc một tập điều kiện xác định. Nói đơn giản hơn: **tương đối so với cái gì, đối với ai, theo thang nào, và trong điều kiện nào?** “Gần”, “xa”, “nóng”, “nhiều”, “tốt”, “quan trọng” đều là những từ như vậy — chúng cần một mốc so sánh mới có nghĩa đầy đủ. Cần phân biệt ba cách dùng dễ lẫn: *tương đối* (*relative*) là tính chất hay quan hệ được mô tả trong bài này; *thuyết tương đối* (*relativity*) là lý thuyết vật lý của Einstein về không gian, thời gian và hấp dẫn; còn *tính tương đối* (*relativity* theo nghĩa rộng, hay *relativeness*) là chủ đề chung về việc các tính chất phụ thuộc vào quan hệ và điều kiện. Bài này bàn về khái niệm thứ nhất, và chỉ dùng thuyết tương đối của Einstein như một trường hợp khoa học quan trọng của nó. **Điểm quan trọng là chủ thể không nhất thiết mất hoàn toàn khả năng kiểm soát.** Chủ thể có thể kiểm soát một số điều kiện nhưng vẫn chịu tác động từ những điều kiện nằm ngoài phạm vi kiểm soát. Ví dụ: người nông dân có thể kiểm soát giống cây, phân bón và phương pháp canh tác, nhưng không thể kiểm soát hoàn toàn thời tiết. Vì vậy, kết quả mùa vụ vẫn mang tính tương đối trước những điều kiện không thể kiểm soát.",
 "sections": [
  ("2. Hiểu tính tương đối", [
    ("p", "Một tính chất là tương đối khi câu nói về nó còn thiếu một mảnh thông tin: thiếu mốc để so, thiếu người để xét, hoặc thiếu điều kiện để áp dụng. “Ngôi nhà này lớn” — lớn so với nhà bên cạnh, so với nhu cầu của một gia đình bốn người, hay so với chuẩn nhà ở của thành phố? Mỗi cách bổ sung cho ra một phán đoán khác nhau, và mỗi phán đoán có thể đúng hoặc sai theo cách kiểm chứng riêng."),
    ("p", "Để xét một phán đoán tương đối cho chặt chẽ, cần nêu rõ tám yếu tố sau — thiếu yếu tố nào, tranh luận dễ trượt thành hiểu lầm:"),
    ("ul", [
      "**Chủ thể:** ai là người chịu tác động, hưởng lợi, chịu thiệt hoặc đưa ra đánh giá?",
      "**Đối tượng:** sự vật, sự kiện hay tính chất nào đang được xét?",
      "**Điểm tham chiếu:** so với cái gì — một vật khác, một mốc cố định, một trạng thái trước đó?",
      "**Điều kiện:** hoàn cảnh, môi trường và các ràng buộc nào đang có hiệu lực khi xét?",
      "**Tiêu chuẩn hoặc thang đo:** dùng đơn vị, tiêu chí hay thước đo nào để so sánh?",
      "**Mục đích hoặc nhu cầu:** việc so sánh phục vụ nhu cầu, mục tiêu hay quyết định nào?",
      "**Thời gian:** xét tại thời điểm nào, trong khoảng thời gian dài bao lâu?",
      "**Phạm vi áp dụng:** phán đoán còn đúng trong giới hạn nào, và hết đúng ở đâu?",
    ]),
    ("h3", "2.1. Chủ thể: cùng một cơn mưa, nhiều đánh giá"),
    ("p", "Xét một cơn mưa lớn đổ xuống một vùng quê sau nhiều tuần hạn. Đối với người nông dân đang chờ nước cho ruộng lúa, cơn mưa ấy là cứu tinh: nó đến đúng lúc, đủ lượng, đúng nhu cầu. Đối với người tổ chức một sự kiện ngoài trời cùng buổi chiều hôm đó, cùng cơn mưa ấy là tai họa nhỏ: sân khấu ướt, khách không đến, chi phí đã bỏ ra không thu lại được."),
    ("p", "Hai đánh giá trái ngược nhau mà không ai sai, vì chúng trả lời hai câu hỏi khác nhau: mưa tốt *cho ai*, mưa xấu *cho việc gì*. Điều quan trọng là phân biệt **sự kiện** với **đánh giá về sự kiện**. Sự kiện — mưa rơi, lượng mưa đo được, thời điểm mưa đến — là một. Đánh giá — tốt hay xấu, may hay rủi — luôn gắn với một chủ thể, một nhu cầu và một hoàn cảnh. Trộn lẫn hai tầng này là nguồn gốc của nhiều tranh cãi không cần thiết: người ta tưởng mình đang tranh luận về sự kiện, trong khi thực ra mỗi người đang bảo vệ một đánh giá từ vị trí của mình."),
    ("h3", "2.2. Điều kiện ngoài kiểm soát và sự kiện khách quan"),
    ("p", "Người nông dân không điều khiển được cơn mưa. Anh ta có thể chuẩn bị ruộng, chọn giống, đắp bờ giữ nước, nhưng mưa đến hay không, đến lúc nào, nhiều hay ít — phần lớn nằm ngoài khả năng kiểm soát của anh ta. Chính khoảng ngoài kiểm soát ấy là nơi khái niệm may mắn và xui xẻo bước vào: kết quả tốt hay xấu mà chủ thể không hoàn toàn làm chủ được."),
    ("p", "Nhưng “ngoài kiểm soát” không có nghĩa là “không có thật” hay “muốn hiểu sao cũng được”. Cơn mưa là một **sự kiện khách quan**: nó xảy ra độc lập với việc ai vui hay ai buồn vì nó, và lượng mưa của nó đo được bằng dụng cụ, kiểm chứng được bởi nhiều người. Tính tương đối nằm ở *ý nghĩa và giá trị* của sự kiện đối với từng chủ thể, chứ không xóa bỏ tính khách quan của chính sự kiện. Một phán đoán tương đối tốt luôn giữ hai điều này tách bạch: sự kiện là gì, và sự kiện ấy có nghĩa gì đối với ai."),
  ]),
  ("3. Tương đối và Tuyệt đối", [
    ("p", "“Tương đối” thường được đặt đối lập với “tuyệt đối”, nhưng hai từ này không đơn giản là hai cực của một thang. Một điều có thể tương đối ở tầng này và tuyệt đối ở tầng khác, và nhiều điều được gọi là tuyệt đối thực ra chỉ tuyệt đối trong một phạm vi xác định. Phân biệt ba trường hợp sau giúp tránh cả hai cực đoan: coi mọi thứ đều tương đối đến mức không còn gì chắc chắn, và coi phán đoán của mình là tuyệt đối đến mức không cần nêu điều kiện."),
    ("h3", "3.1. Một kilômét: gần hay xa?"),
    ("p", "Một kilômét là gần hay xa? Đi bộ trong thành phố để mua một ổ bánh mì, một kilômét là xa. Lái xe trên cao tốc, một kilômét trôi qua trong chưa đầy một phút — rất gần. Đối với người đang tập chạy, một kilômét là khởi đầu; đối với vận động viên marathon ở kilômét cuối cùng, một kilômét có thể dài như vô tận."),
    ("p", "Nhưng chú ý: độ dài một kilômét tự nó không hề mơ hồ. Nó được định nghĩa chính xác trong hệ đo lường quốc tế, và hai người đo cùng một đoạn đường bằng dụng cụ chuẩn sẽ thu được cùng một kết quả. Cái tương đối ở đây không phải là độ dài, mà là **ý nghĩa thực tiễn** của độ dài ấy — gần hay xa, dễ hay khó, đáng đi hay không — đối với từng chủ thể, phương tiện và mục đích. Nhiều phán đoán đời thường có đúng cấu trúc này: một lõi đo lường khách quan, khoác bên ngoài một lớp ý nghĩa tương đối."),
    ("h3", "3.2. Tuyệt đối có điều kiện: trong một phạm vi xác định"),
    ("p", "Nhiều chân lý là tuyệt đối — nhưng tuyệt đối *trong phạm vi của chúng*. Trong toán học, tổng các góc của một tam giác bằng 180 độ là một kết quả chặt chẽ, không phụ thuộc vào người vẽ hay tâm trạng của người đọc; nhưng nó đúng trong hình học Euclid, còn trên mặt cầu, tam giác có tổng góc lớn hơn 180 độ. Trong một chương trình máy tính, một quy tắc có thể đúng tuyệt đối với mọi dữ liệu đầu vào hợp lệ theo đặc tả — và sai ngay khi đầu vào vượt ra ngoài đặc tả ấy. Trong một thí nghiệm, một kết quả có thể lặp lại ổn định trong điều kiện phòng thí nghiệm đã kiểm soát — và thay đổi khi nhiệt độ, áp suất hay vật liệu thay đổi."),
    ("p", "Gọi những điều này là “tuyệt đối có điều kiện” không làm chúng yếu đi. Ngược lại, nêu rõ phạm vi làm chúng mạnh hơn: người khác biết chính xác khi nào có thể dựa vào chúng, và khi nào phải kiểm tra lại. Một khẳng định không nêu phạm vi thường không phải vì nó đúng ở mọi nơi, mà vì phạm vi của nó chưa từng được xét đến."),
    ("h3", "3.3. Tuyệt đối vô điều kiện: một khẳng định siêu hình"),
    ("p", "Khác hẳn là khẳng định về một điều tuyệt đối *vô điều kiện*: đúng ở mọi nơi, mọi lúc, đối với mọi chủ thể, không phụ thuộc vào bất kỳ quan hệ hay hoàn cảnh nào. Trong lịch sử tư tưởng, những khẳng định như vậy thường thuộc về siêu hình học và thần học — chẳng hạn ý niệm về một thực tại tối hậu, một chân lý vĩnh cửu hay một chuẩn mực đạo đức không đổi. Các truyền thống triết học và tôn giáo tranh luận về chúng từ hàng nghìn năm nay, và bài này không phán quyết thay cho cuộc tranh luận đó."),
    ("p", "Điều cần giữ là sự phân biệt về loại khẳng định. Một kết quả đo lường, một định lý trong một hệ tiên đề, một quy tắc trong một chương trình — những điều này kiểm chứng được trong phạm vi của chúng. Một khẳng định tuyệt đối vô điều kiện thì không thể kiểm chứng bằng cùng một cách; nó dựa trên lập luận triết học, niềm tin tôn giáo hoặc cam kết giá trị. Lẫn lộn hai loại này — trình bày một niềm tin như một kết quả đo, hoặc bác bỏ một kết quả đo như thể nó chỉ là ý kiến — đều làm hỏng cuộc thảo luận."),
    ("h3", "3.4. Phạm vi: năm điều kiện cần nêu rõ"),
    ("p", "Mỗi khi một phán đoán được đưa ra — tương đối hay tuyệt đối — năm điều kiện phạm vi sau cần được nêu rõ, hoặc ít nhất có thể khôi phục lại khi bị chất vấn:"),
    ("ul", [
      "**Hệ quy chiếu và thang đo:** đo từ đâu, bằng đơn vị và dụng cụ nào?",
      "**Định nghĩa và quy ước:** các thuật ngữ được hiểu theo định nghĩa nào, của ai, từ khi nào?",
      "**Điều kiện biên:** nhiệt độ, áp suất, dữ liệu đầu vào, hoàn cảnh xã hội nào được giả định?",
      "**Khoảng thời gian:** phán đoán đúng tại thời điểm nào, và trong bao lâu thì cần xét lại?",
      "**Miền đối tượng:** áp dụng cho những vật, người hay trường hợp nào — và loại trừ những trường hợp nào?",
    ]),
    ("p", "Một phán đoán nêu đủ năm điều kiện này có thể được kiểm tra, phản bác và cải tiến. Một phán đoán giấu chúng đi thì chỉ còn cách tin hoặc không tin."),
  ]),
  ("4. Tương đối không có nghĩa là tùy tiện", [
    ("p", "Hiểu lầm phổ biến nhất về tính tương đối là: “mọi thứ đều tương đối, nên ý kiến nào cũng đúng như nhau”. Đây là một bước nhảy không hợp lệ. Từ việc một phán đoán phụ thuộc vào chủ thể, mốc so sánh và điều kiện, không suy ra được rằng mọi phán đoán đều ngang giá trị. Khi các yếu tố đã được nêu rõ, phán đoán vẫn có thể đúng hoặc sai, có căn cứ tốt hay yếu, và bị thực tế bác bỏ."),
    ("p", "Nhiệt độ là ví dụ rõ ràng. “Hôm nay nóng” là tương đối: nóng đối với người vừa từ vùng lạnh đến, mát đối với người quen khí hậu nhiệt đới. Nhưng nhiệt kế không quan tâm đến cảm giác: 35°C là 35°C, và khẳng định “hôm nay 20°C” trong khi nhiệt kế chỉ 35°C là sai, dù ai nói. Cảm nhận tương đối không làm cho phép đo thành tùy tiện; nó chỉ nhắc ta rằng con số cần được diễn giải theo cơ thể, thói quen và nhu cầu của từng người."),
    ("p", "Đầu tư cũng vậy. Một khoản đầu tư sinh lời 10% một năm là tốt hay xấu còn tùy thuộc vào lạm phát, rủi ro đã chịu, các lựa chọn thay thế và mục tiêu của nhà đầu tư: 10% khi lạm phát 2% khác hẳn 10% khi lạm phát 12%. Nhưng tính tương đối của đánh giá không cứu được một khoản đầu tư thua lỗ thật, cũng không biến một báo cáo tài chính gian dối thành “một góc nhìn khác”. Dòng tiền, nợ và khả năng thanh toán là những sự kiện kiểm chứng được."),
    ("p", "Nói ngắn gọn: **tương đối là phụ thuộc vào quan hệ và điều kiện; tùy tiện là không cần quan hệ, điều kiện hay bằng chứng nào cả.** Hai điều này đối lập nhau. Người hiểu tính tương đối sẽ nêu mốc so sánh và kiểm tra bằng chứng cẩn thận hơn, chứ không phải ít hơn."),
  ]),
  ("5. Trong khoa học", [
    ("p", "Khoa học là nơi tính tương đối được xử lý chặt chẽ nhất, vì khoa học buộc phải nói rõ: đo trong hệ nào, bằng dụng cụ nào, với độ bất định bao nhiêu. Vật lý hiện đại, đặc biệt là thuyết tương đối của Einstein, cho thấy một số đại lượng tưởng như tuyệt đối hóa ra phụ thuộc vào hệ quy chiếu — đồng thời một số đại lượng khác lại bất biến một cách sâu sắc. Cả hai mặt đều quan trọng."),
    ("h3", "5.1. Einstein: phụ thuộc hệ quy chiếu và bất biến"),
    ("p", "Trong thuyết tương đối hẹp (1905), Einstein chỉ ra rằng tính đồng thời của hai sự kiện, khoảng thời gian giữa chúng và độ dài của một vật đều phụ thuộc vào hệ quy chiếu quán tính của người quan sát: hai người chuyển động tương đối với nhau sẽ đo được các giá trị khác nhau, và cả hai đều đúng trong hệ của mình. Bài báo gốc của Einstein, [“Về điện động lực học của các vật chuyển động”](https://www.fourmilab.ch/etexts/einstein/specrel/www/), đặt nền móng cho cách nhìn này; tổng quan triết học về các lý thuyết không-thời gian có thể đọc tại [Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/spacetime-theories/)."),
    ("p", "Nhưng thuyết tương đối không nói rằng “mọi thứ đều tương đối”. Ngược lại, nó được xây trên những bất biến: tốc độ ánh sáng trong chân không *c* là như nhau đối với mọi người quan sát quán tính, các định luật vật lý có cùng dạng trong mọi hệ quán tính, và khoảng không-thời gian giữa hai sự kiện là một đại lượng mà mọi hệ quy chiếu đều thống nhất. Trong thuyết tương đối rộng, hấp dẫn được mô tả như độ cong của không-thời gian, và các định luật vẫn giữ dạng hiệp biến — tức không phụ thuộc vào cách chọn tọa độ. Bài học sâu sắc là: **cái phụ thuộc vào hệ quy chiếu và cái bất biến luôn đi cùng nhau; tìm ra cái bất biến chính là cách khoa học biến tính tương đối thành tri thức chắc chắn.**"),
    ("h3", "5.2. Giới hạn của tốc độ ánh sáng: điều đã biết và điều chưa biết"),
    ("p", "Thuyết tương đối hẹp đặt một giới hạn: không vật thể có khối lượng nào, và không tín hiệu mang thông tin nào, có thể đạt hay vượt tốc độ ánh sáng trong chân không. Giới hạn này thường bị hiểu lầm qua hai hiện tượng. Thứ nhất, bức xạ Cherenkov: các hạt tích điện có thể chuyển động nhanh hơn tốc độ ánh sáng *trong một môi trường* như nước — nơi ánh sáng bị chậm lại — nhưng vẫn chậm hơn *c* trong chân không, nên không vi phạm giới hạn. Thứ hai, sự giãn nở của vũ trụ: các thiên hà rất xa có thể lùi ra với tốc độ biểu kiến vượt *c* do chính không gian giãn nở, nhưng đó không phải là chuyển động xuyên qua không gian của một vật thể hay tín hiệu, nên cũng không phá vỡ giới hạn tương đối tính."),
    ("p", "Cần giữ một phân biệt nhận thức quan trọng: **chưa khám phá được không đồng nghĩa với đã chứng minh là không thể, và cũng không đồng nghĩa với đã chứng minh là có thể.** Giới hạn *c* là hệ quả của một lý thuyết đã được kiểm chứng rất mạnh trong miền của nó; ngoài miền ấy — chẳng hạn ở thang năng lượng cực cao hay trong các mô hình hấp dẫn lượng tử chưa hoàn thiện — khoa học thành thật nói “chưa biết”, thay vì khẳng định thay cho tương lai."),
    ("h3", "5.3. Hằng số vật lý: chính xác theo định nghĩa, đo có bất định"),
    ("p", "Các hằng số vật lý cho thấy ba mức độ chắc chắn khác nhau. Tốc độ ánh sáng *c* hiện có giá trị chính xác theo định nghĩa: từ năm 1983, mét được định nghĩa qua *c*, và trong hệ SI sửa đổi năm 2019, *c* = 299 792 458 m/s là một hằng số định nghĩa, không còn bất định đo lường — xem [các đơn vị cơ sở SI của BIPM](https://www.bipm.org/en/measurement-units/si-base-units). Ngược lại, hằng số hấp dẫn *G* phải đo bằng thực nghiệm và vẫn là một trong những hằng số cơ bản được biết kém chính xác nhất, với bất định tương đối ở mức khoảng 10⁻⁵. Ở giữa là các hằng số không thứ nguyên như hằng số cấu trúc tinh tế α ≈ 1/137, đặc trưng cho cường độ tương tác điện từ, được đo với độ chính xác rất cao nhưng vẫn là kết quả thực nghiệm có thể tinh chỉnh thêm. Giá trị khuyến nghị và độ bất định của các hằng số được cập nhật tại [CODATA của NIST](https://physics.nist.gov/cuu/Constants/)."),
    ("p", "Ba trường hợp này dạy cùng một bài học: “tuyệt đối” trong khoa học có nhiều nghĩa khác nhau — chính xác vì được chọn làm định nghĩa, bất biến vì là cấu trúc của lý thuyết, hay ổn định trong giới hạn bất định của phép đo hiện tại. Nói rõ nghĩa nào đang được dùng là một phần của tính trung thực khoa học."),
  ]),
  ("6. Trong triết học", [
    ("p", "Triết học đã vật lộn với tính tương đối từ thời cổ đại, rất lâu trước khi vật lý đặt tên cho nó. Mỗi thời đại nhấn mạnh một mặt khác nhau: sự biến đổi, vai trò của chủ thể, cấu trúc của quan hệ, hay giới hạn của nhận thức."),
    ("p", "**Heraclitus** (khoảng 535–475 TCN) nổi tiếng với hình ảnh dòng sông: không ai tắm hai lần trên cùng một dòng sông, vì nước đã chảy đi và người cũng đã đổi khác. Nhưng Heraclitus không dạy rằng mọi thứ đều hỗn loạn; ông nói về *Logos* — một trật tự, một nguyên lý chung chi phối sự biến đổi và các đối lập. Biến đổi là thật, nhưng biến đổi có cấu trúc: ngày và đêm, sống và chết, là các mặt của cùng một quá trình — xem [Heraclitus tại Stanford Encyclopedia](https://plato.stanford.edu/entries/heraclitus/)."),
    ("p", "**Protagoras** (khoảng 490–420 TCN), nhà ngụy biện Hy Lạp, để lại câu nói nổi tiếng “con người là thước đo của mọi vật”. Câu nói này thường được đọc như tuyên ngôn của thuyết tương đối chủ quan: điều gì hiện ra thế nào đối với mỗi người thì là như thế đối với người ấy. Các nhà phê bình từ Plato trở đi đã chất vấn: nếu mọi phán đoán đều đúng đối với người phán đoán, thì phán đoán “Protagoras sai” cũng đúng, và học thuyết tự mâu thuẫn. Cuộc tranh luận này vẫn là mẫu mực cho việc phân biệt “phụ thuộc vào chủ thể” với “không còn đúng sai” — xem [Protagoras tại Stanford Encyclopedia](https://plato.stanford.edu/entries/protagoras/)."),
    ("p", "**Plato** đi theo hướng ngược lại: bên trên thế giới cảm giác biến đổi là các Hình thức (*Forms*) — Cái Đẹp tự thân, Cái Thiện tự thân, sự bằng nhau tự thân — không thay đổi và không phụ thuộc vào người nhìn. Các vật cụ thể chỉ “tham dự” vào Hình thức ở mức độ nào đó: một vật đẹp đối với người này, xấu đối với người kia, nhưng Cái Đẹp tự thân thì không tương đối. Dù có đồng ý với Plato hay không, cấu trúc lập luận của ông vẫn sống: để nói một điều là tương đối, ta thường ngầm so nó với một chuẩn ổn định hơn."),
    ("p", "**Aristotle** đưa quan hệ vào hệ thống phạm trù của mình: “quan hệ” (*pros ti*, hướng về cái khác) là một trong mười phạm trù, dành cho những điều mà bản chất của chúng là hướng về một điều khác — lớn hơn, gấp đôi, là cha của, là chủ của. Một điều là “gấp đôi” không phải tự thân, mà gấp đôi *một điều khác*. Aristotle cũng phân biệt cái tốt tự thân với cái tốt cho một loài hay một cá thể nhất định, đặt nền cho cách nói “tốt đối với ai, trong hoàn cảnh nào” mà bài Tốt của CarboEvera tiếp nối."),
    ("p", "Thời cận đại, **Newton** và **Leibniz** tranh luận gay gắt về không gian và thời gian. Newton chủ trương không gian tuyệt đối và thời gian tuyệt đối: một sân khấu cố định, chảy đều, độc lập với mọi vật trong đó. Leibniz chủ trương quan điểm quan hệ: không gian chỉ là trật tự của các vật cùng tồn tại, thời gian là trật tự của các sự kiện nối tiếp — không có vật và sự kiện thì không có không gian, thời gian trống rỗng. Hai thế kỷ sau, thuyết tương đối của Einstein đã nghiêng mạnh về phía quan hệ, dù không đơn giản là Leibniz thắng tuyệt đối: không-thời gian trong thuyết tương đối rộng là một thực thể vật lý động, cong đi vì vật chất và năng lượng."),
    ("p", "**Kant** (1724–1804) chuyển câu hỏi sang cấu trúc của nhận thức: ta không biết vật tự thân (*Ding an sich*), mà chỉ biết hiện tượng — vật như nó xuất hiện dưới các hình thức tiên nghiệm của cảm tính (không gian, thời gian) và các phạm trù của giác tính. Nhận thức của ta vì thế luôn có điều kiện, luôn “từ một phía” — nhưng Kant không kết luận rằng mọi ý kiến đều ngang nhau: trong miền hiện tượng, khoa học vẫn có tính phổ quát và tất yếu đối với mọi chủ thể nhận thức có cùng cấu trúc. Đây là một mẫu mực nữa của tuyệt đối có điều kiện — xem [Kant tại Stanford Encyclopedia](https://plato.stanford.edu/entries/kant/)."),
    ("p", "**Hegel** (1770–1831) đưa tính tương đối vào lịch sử và sự phát triển: các khái niệm, thể chế và hình thức ý thức chỉ hiểu đúng trong quá trình hình thành và vượt qua chính mình của chúng; cái đúng ở một giai đoạn có thể trở thành phiến diện ở giai đoạn sau, không phải vì chân lý tùy tiện, mà vì thực tại và nhận thức cùng phát triển. Phương pháp biện chứng xét mọi điều trong quan hệ, mâu thuẫn và vận động của nó — xem [Hegel tại Stanford Encyclopedia](https://plato.stanford.edu/entries/hegel/)."),
  ]),
  ("7. Trong tôn giáo và các truyền thống tư tưởng", [
    ("p", "Nhiều truyền thống tôn giáo và tư tưởng phương Đông đã suy ngẫm sâu sắc về tính quan hệ của vạn vật. Cần nói ngay: các truyền thống này **không đồng nhất với nhau**, và cũng không đơn giản là “thuyết tương đối” theo nghĩa phương Tây hiện đại. Mỗi truyền thống có mục đích riêng — giải thoát, tu dưỡng, thờ phượng — và việc gộp chúng thành một khẩu hiệu duy nhất sẽ làm sai lệch tất cả. Phần này chỉ giới thiệu vài ý niệm tiêu biểu, với sự tôn trọng đối với sự khác biệt của chúng."),
    ("p", "Trong **Phật giáo**, giáo lý duyên khởi (*pratītyasamutpāda*) dạy rằng mọi pháp sinh khởi tùy thuộc vào điều kiện: “cái này có mặt thì cái kia có mặt; cái này sinh thì cái kia sinh” — công thức mở đầu của kinh điển về duyên khởi có thể đọc tại [SuttaCentral, SN 12.1](https://suttacentral.net/sn12.1/en/sujato). Trường phái Trung quán (Madhyamaka) của Long Thọ phát triển ý này thành giáo lý tính không (*śūnyatā*): các pháp trống rỗng tự tính độc lập, tồn tại chỉ trong quan hệ và tùy thuộc lẫn nhau — xem [Madhyamaka tại Stanford Encyclopedia](https://plato.stanford.edu/entries/madhyamaka/). Tính không ở đây không phải là “không có gì cả”, mà là không có gì tồn tại tự thân, tách rời khỏi điều kiện."),
    ("p", "Trong **Đạo giáo**, âm và dương là hai mặt đối lập mà nương tựa vào nhau: sáng chỉ có nghĩa trong quan hệ với tối, cứng với mềm, động với tĩnh; mỗi cực khi đến tột cùng lại chuyển hóa sang cực kia. Đạo (*dào*) là con đường, là trật tự tự nhiên mà vạn vật vận hành theo, không phải một vật tuyệt đối đứng ngoài quan hệ — xem [Đạo giáo tại Stanford Encyclopedia](https://plato.stanford.edu/entries/daoism/)."),
    ("p", "Trong **Ấn Độ giáo**, các trường phái Vedānta bất đồng sâu sắc với nhau chính ở câu hỏi về cái tuyệt đối và quan hệ. Advaita (bất nhị) của Śaṅkara chủ trương thực tại tối hậu là Brahman duy nhất, không hai; thế giới đa dạng là hiện tượng tương đối. Dvaita (nhị nguyên) của Madhva khẳng định sự phân biệt vĩnh cửu giữa Thượng đế, linh hồn và vật chất. Vishishtadvaita (bất nhị có phẩm tính) của Rāmānuja giữ cả hai: một thực tại duy nhất nhưng có cấu trúc nội tại, trong đó linh hồn và thế giới là thân thể của Thượng đế. Ba trường phái, ba câu trả lời khác nhau cho cùng một câu hỏi — một minh chứng rằng “phương Đông nghĩ thế này” là một câu nói quá đơn giản."),
    ("p", "Trong **Kitô giáo**, tính tuyệt đối của Thiên Chúa — đấng sáng tạo, vĩnh cửu, không lệ thuộc — là một khẳng định thần học, dựa trên mặc khải và đức tin, được trình bày bằng lập luận triết học trong thần học tự nhiên. Đây là một loại khẳng định khác với kết quả khoa học: nó không được kiểm chứng bằng thí nghiệm, và cũng không nên bị trình bày như thể nó là một phép đo. Đồng thời, nhiều nhà thần học Kitô giáo nhấn mạnh tính quan hệ trong chính đời sống con người: con người được tạo dựng cho quan hệ với Thiên Chúa và với nhau, và các phán đoán đạo đức cụ thể cần xét hoàn cảnh. Phân biệt rõ tầng thần học với tầng khoa học giúp cả hai được tôn trọng đúng chỗ của chúng."),
    ("p", "Trong **Nho giáo**, con người được hiểu qua các quan hệ: vua–tôi, cha–con, chồng–vợ, anh–em, bạn bè. Đức hạnh không phải là phẩm chất trừu tượng của một cá nhân tách rời, mà thể hiện trong cách ứng xử đúng đắn với từng quan hệ cụ thể: hiếu với cha mẹ, trung với vua, tín với bạn. Cùng một hành động có thể đúng trong quan hệ này và sai trong quan hệ khác, vì bổn phận gắn với vị trí và hoàn cảnh. Đây là một đạo đức học của quan hệ — không phải tùy tiện, vì các quan hệ có chuẩn mực chặt chẽ, nhưng cũng không trừu tượng-tuyệt đối, vì chuẩn mực luôn xét đến người và việc cụ thể."),
  ]),
  ("8. Trong đời sống", [
    ("p", "Đời sống hằng ngày đầy những phán đoán tương đối mà ta đưa ra trơn tru, thường không nhận ra cấu trúc của chúng. Nhận ra cấu trúc ấy giúp ta tranh luận ít hơn về từ ngữ và nhiều hơn về điều kiện thật."),
    ("p", "**Khoảng cách.** Mười kilômét là gần đối với người đi làm bằng ô tô trên đường vắng, xa đối với người đi bộ dưới nắng, và rất xa đối với người đang cõng một đứa trẻ bị thương. Con số 10 km không đổi; ý nghĩa của nó đổi theo phương tiện, sức lực, thời gian cho phép và mục đích chuyến đi."),
    ("p", "**Nhiệt độ.** 25°C là mát mẻ đối với người vừa trải qua mùa hè 40°C, ấm áp đối với người từ vùng núi lạnh xuống, và là nhiệt độ lý tưởng cho một số cây trồng nhưng quá nóng cho việc bảo quản một số thực phẩm. Nhiệt kế cho con số; cơ thể, thói quen và nhu cầu cho ý nghĩa."),
    ("p", "**Tiền.** Một triệu đồng là nhiều hay ít? Nhiều đối với học sinh tiết kiệm tiền ăn sáng, ít đối với một ca phẫu thuật, không đáng kể trong ngân sách một dự án lớn, và là toàn bộ gia tài của một gia đình đang túng thiếu. Giá trị của tiền luôn tương đối với nhu cầu, thu nhập, giá cả và các lựa chọn thay thế — đó là lý do cùng một mức lương có thể là “đủ sống” ở nơi này và không đủ ở nơi khác."),
    ("p", "**Thành công.** Một vận động viên về nhì ở Olympic có thể vừa là thành công vang dội đối với đất nước của mình, vừa là thất bại cay đắng đối với chính anh ta nếu mục tiêu là huy chương vàng. Một doanh nghiệp lãi 5% là thành công trong năm suy thoái, thất bại trong năm thị trường tăng 30%. Thành công luôn là thành công *so với* mục tiêu, điểm xuất phát và đối thủ so sánh."),
    ("p", "**Mưa bão.** Cùng một cơn bão đổ bộ vào một vùng ven biển, bốn chủ thể nhìn thấy bốn sự kiện khác nhau:"),
    ("ul", [
      "**Người nông dân** vùng đang hạn: mưa là nước cho ruộng, nhưng gió mạnh có thể đổ lúa sắp gặt — vừa mừng vừa lo.",
      "**Ngư dân:** bão là biển động, thuyền phải vào bờ, mất nhiều ngày thu nhập và đối mặt nguy hiểm nếu ra khơi.",
      "**Người tổ chức sự kiện ngoài trời:** bão là hủy chương trình, hoàn tiền vé, thiệt hại chi phí đã bỏ ra.",
      "**Nhà khí tượng:** bão là một hệ thống áp thấp cần đo đạc, dự báo đường đi và cảnh báo chính xác — một đối tượng nghiên cứu và trách nhiệm nghề nghiệp.",
    ]),
    ("p", "Không ai trong bốn người này nhìn sai cơn bão. Mỗi người nhìn đúng một mặt của nó, từ vị trí và nhu cầu của mình. Tranh luận chỉ trở nên vô ích khi một người khăng khăng rằng mặt mình nhìn thấy là toàn bộ sự thật."),
  ]),
  ("9. Quan hệ giữa Tương đối, Tốt, Xấu, May mắn và Xui xẻo", [
    ("p", "Trong hệ khái niệm của CarboEvera, Tương đối là khái niệm nền tảng nằm dưới Tốt, Xấu, May mắn và Xui xẻo: bốn khái niệm kia đều là những đánh giá gắn với chủ thể và điều kiện, và chỉ hiểu đúng khi các yếu tố tương đối của chúng được nêu rõ."),
    ("h3", "9.1. Tốt và Xấu là những đánh giá tương đối"),
    ("p", "Tốt là phẩm chất đánh giá tích cực được gán cho một người, sự vật, hành động, trạng thái hay kết quả khi nó đáp ứng một giá trị, nhu cầu, mục đích hoặc tiêu chuẩn xác định trong một bối cảnh cụ thể; Xấu là mặt đánh giá tiêu cực tương ứng. Cả hai định nghĩa đều chứa sẵn tính tương đối: tốt *cho ai*, tốt *để làm gì*, tốt *theo tiêu chuẩn nào*, xấu *trong điều kiện nào*. Một con dao tốt là dao sắc và bền theo tiêu chuẩn cắt; một quyết định tốt là quyết định đạt mục đích với chi phí chấp nhận được trong hoàn cảnh đã cho. Bỏ mất các yếu tố tương đối, “tốt” và “xấu” chỉ còn là tiếng khen và tiếng chê trống rỗng."),
    ("h3", "9.2. May mắn và Xui xẻo thêm vào yếu tố ngoài kiểm soát"),
    ("p", "May mắn là một kết quả ngẫu nhiên đã thực sự xảy ra, được chủ thể đánh giá là có lợi cho chính mình, hình thành từ sự tương tác giữa các mối liên hệ và điều kiện không hoàn toàn nằm trong khả năng kiểm soát của chủ thể, xét theo nhu cầu, mục tiêu và hoàn cảnh của chủ thể tại thời điểm xảy ra sự việc; Xui xẻo là mặt bất lợi tương ứng. So với Tốt và Xấu, May mắn và Xui xẻo cộng thêm hai yếu tố: kết quả đã *thực sự xảy ra* (không phải khả năng), và có đóng góp đáng kể của ngẫu nhiên hay điều kiện ngoài kiểm soát. Cả hai vẫn tương đối theo chủ thể: cùng một kết quả có thể là may mắn của người này và xui xẻo của người khác."),
    ("h3", "9.3. Ví dụ cơn mưa và người nông dân"),
    ("p", "Trở lại cơn mưa sau hạn. Sự kiện: mưa rơi 80 mm trong một đêm, đúng tuần lúa cần nước. Đối với người nông dân, kết quả được đánh giá là tốt — ruộng có nước, vụ mùa được cứu — và vì mưa nằm ngoài kiểm soát của anh ta, kết quả tốt ấy đồng thời là may mắn. Đối với người tổ chức sự kiện ngoài trời cùng đêm, cùng sự kiện ấy cho kết quả xấu và là xui xẻo. Nếu người nông dân đã chủ động bơm nước từ hồ chứa theo kế hoạch, kết quả vẫn tốt nhưng không còn là may mắn, vì yếu tố ngoài kiểm soát đã rút đi. Ví dụ này cho thấy bốn khái niệm lồng vào nhau theo từng lớp, và tính tương đối theo chủ thể là sợi chỉ xuyên suốt cả bốn."),
    ("h3", "9.4. Ba tầng: sự kiện, quan hệ, đánh giá"),
    ("p", "Để không lẫn lộn, hãy tách mọi tình huống thành ba tầng. **Tầng sự kiện:** điều gì đã xảy ra, đo được, kiểm chứng được — mưa 80 mm, giá tăng 10%, nhiệt độ 35°C. **Tầng quan hệ:** sự kiện ấy liên hệ thế nào với chủ thể, nhu cầu, mục tiêu và điều kiện của họ — ruộng đang khát nước, sự kiện cần trời quang, khoản đầu tư phải thắng lạm phát. **Tầng đánh giá:** kết luận rút ra từ quan hệ ấy — tốt hay xấu, may hay rủi, gần hay xa, nhiều hay ít. Phần lớn tranh cãi đời thường là do một người nói ở tầng sự kiện, người kia trả lời ở tầng đánh giá, và cả hai tưởng mình đang nói về cùng một điều. Nêu rõ tầng đang nói là bước đầu tiên để hiểu nhau."),
  ]),
  ("10. Khung bốn lớp để xét một phán đoán tương đối", [
    ("p", "Khi gặp một phán đoán có vẻ tương đối — “đắt”, “gần”, “tốt”, “quan trọng”, “thành công” — khung bốn lớp sau giúp xét nó một cách có hệ thống, từ sự kiện khách quan đến quyết định hành động:"),
    ("table", [["Lớp", "Câu hỏi cần trả lời", "Ví dụ: “Căn nhà này đắt”"],
               ["1. Sự kiện đo được", "Điều gì đo được, kiểm chứng được, độc lập với người đánh giá?", "Giá bán 3 tỷ đồng, diện tích 60 m², vị trí và tình trạng cụ thể."],
               ["2. Điểm tham chiếu", "So với cái gì? Mốc so sánh có công bằng và liên quan không?", "So với nhà cùng khu vực, so với thu nhập của người mua, so với giá năm ngoái."],
               ["3. Chủ thể và điều kiện", "Đối với ai, trong hoàn cảnh, nhu cầu và thời gian nào?", "Đối với gia đình thu nhập trung bình vay ngân hàng, trong bối cảnh lãi suất hiện tại."],
               ["4. Đánh giá và hành động", "Kết luận là gì, và quyết định nào suy ra từ đó? Điều gì sẽ làm thay đổi kết luận?", "Đắt đối với gia đình này lúc này; chờ, thương lượng, hoặc tìm khu vực khác; xét lại khi lãi suất giảm."]]),
    ("p", "Khung này không làm phán đoán thành tuyệt đối; nó làm phán đoán thành *minh bạch*. Hai người bất đồng có thể chỉ ra chính xác họ bất đồng ở lớp nào: số liệu khác nhau, mốc so sánh khác nhau, hoàn cảnh khác nhau, hay giá trị khác nhau. Bất đồng được định vị là bất đồng có thể giải quyết."),
  ]),
  ("11. Bảy nguyên tắc khi nói về điều tương đối", [
    ("ul", [
      "**Nêu mốc so sánh.** “Lớn”, “nhiều”, “gần”, “tốt” đều cần một điểm tham chiếu; không nêu mốc thì chưa nói xong câu.",
      "**Nêu chủ thể.** Tốt cho ai, xấu cho ai, quan trọng đối với ai — đánh giá không có chủ thể là đánh giá giấu mặt.",
      "**Nêu điều kiện và phạm vi.** Phán đoán đúng trong điều kiện nào, đến giới hạn nào thì hết đúng.",
      "**Tách sự kiện khỏi đánh giá.** Điều đã xảy ra và ý nghĩa của nó đối với từng người là hai tầng khác nhau.",
      "**Không suy ra tùy tiện.** Phụ thuộc vào điều kiện không có nghĩa là ý kiến nào cũng đúng như nhau; bằng chứng vẫn phân xử.",
      "**Tìm cái bất biến.** Trong mọi hệ quy chiếu và góc nhìn, điều gì vẫn giữ nguyên? Đó thường là phần chắc chắn nhất của tri thức.",
      "**Sẵn sàng xét lại.** Khi điều kiện đổi, phán đoán tương đối phải đổi theo; giữ nguyên kết luận khi hoàn cảnh đã khác là giáo điều, không phải kiên định.",
    ]),
  ]),
  ("12. Góc nhìn cuối", [
    ("p", "Tính tương đối không phải là một học thuyết để thắng tranh luận, mà là một thói quen tư duy để hiểu đúng. Nó không nói rằng không có sự thật; nó nói rằng nhiều sự thật chỉ hiện rõ khi quan hệ và điều kiện của chúng được nêu ra. Nó cũng không cấm nói về cái tuyệt đối; nó yêu cầu nói rõ tuyệt đối *trong phạm vi nào* — trong một hệ tiên đề, một định nghĩa đo lường, một điều kiện thí nghiệm — và phân biệt những tuyệt đối có điều kiện, kiểm chứng được ấy với khẳng định tuyệt đối vô điều kiện thuộc về siêu hình học và niềm tin."),
    ("p", "Vì vậy, trước bất kỳ phán đoán nào — của người khác hay của chính mình — hai câu hỏi sau đáng được hỏi thường xuyên nhất: **Tương đối so với cái gì?** và **Tuyệt đối trong phạm vi nào, với điều kiện gì?** Ai trả lời được hai câu hỏi này một cách cụ thể thì phán đoán của người ấy có thể kiểm tra, tranh luận và cải tiến. Ai né tránh chúng thì dù nói bằng giọng chắc chắn đến đâu, cũng mới chỉ đang khẳng định, chưa phải đang hiểu."),
  ]),
  ("13. Ví dụ và phản ví dụ", [
    ("ul", [
      "Ví dụ: “Đường này ngắn” — ngắn so với đường vòng qua núi, đối với ô tô, vào mùa khô; cùng con đường ấy dài và nguy hiểm đối với xe máy vào mùa mưa. Mốc, chủ thể và điều kiện làm rõ phán đoán.",
      "Ví dụ: tốc độ của một hành khách là 0 km/h so với toa tàu, 80 km/h so với mặt đất, và hàng chục nghìn km/h so với Mặt Trời — cả ba đều đúng, mỗi số đúng trong hệ quy chiếu của nó.",
      "Ví dụ: một mức lương là cao so với mặt bằng địa phương nhưng thấp so với chi phí sinh hoạt ở thủ đô; cả hai so sánh đều có ích, cho hai quyết định khác nhau.",
      "Phản ví dụ cho “mọi thứ đều tương đối”: khẳng định “nước sôi ở 100°C tại áp suất khí quyển tiêu chuẩn” không phụ thuộc vào người nói; ai phủ nhận sẽ bị nhiệt kế bác bỏ.",
      "Phản ví dụ cho “tương đối nghĩa là tùy tiện”: hai bác sĩ bất đồng về phác đồ điều trị cho một bệnh nhân cụ thể vẫn cùng dựa trên bằng chứng, xét nghiệm và nguy cơ đo được — bất đồng của họ không làm y học thành ý kiến cá nhân.",
      "Phản ví dụ cho tuyệt đối luận vội vàng: quy tắc quản lý hiệu quả trong một công ty nhỏ có thể thất bại trong một tập đoàn lớn; quy tắc không sai, phạm vi của nó đã bị vượt qua.",
      "Trường hợp biên: “hiện tại” và “ở đây” là những từ tương đối theo người nói một cách hiển nhiên, nhưng chính vì thế chúng hoạt động hoàn hảo — mọi người đều biết phải neo chúng vào người nói.",
    ]),
  ]),
  ("14. Câu hỏi mở", [
    ("ul", [
      "Có tính chất nào của thế giới là tuyệt đối vô điều kiện không, và nếu có, ta có thể biết điều đó bằng cách nào?",
      "Các hằng số vật lý có thực sự không đổi theo thời gian vũ trụ, hay chúng chỉ ổn định trong giới hạn đo lường hiện tại?",
      "Khi hai chủ thể đánh giá trái ngược nhau về cùng một sự kiện, có tiêu chuẩn nào cao hơn để phân xử mà không thiên vị một phía không?",
      "Chuẩn mực đạo đức có thể vừa phổ quát vừa xét đến hoàn cảnh cụ thể đến mức nào, trước khi nó tan thành tùy tiện?",
      "Nhận thức của con người bị giới hạn bởi cấu trúc của chính nó đến đâu, và khoa học vượt qua giới hạn ấy bằng cách nào?",
      "Các truyền thống tôn giáo khác nhau có thể đối thoại về cái tuyệt đối mà không đồng nhất hóa lẫn nhau hay không?",
      "Trong thời đại thông tin, làm sao giữ được thói quen nêu mốc so sánh và điều kiện khi các phán đoán lan truyền nhanh hơn ngữ cảnh của chúng?",
    ]),
  ]),
 ],
 "related": "15. Kiến thức liên quan",
 "good": "Tốt", "bad": "Xấu", "good_luck": "May mắn", "bad_luck": "Xui xẻo",
 "wiki_hub": "Hệ tri thức Wiki", "learn_physics": "Học Vật lý",
 "related_core": "Khái niệm cốt lõi: Tốt · Xấu · May mắn · Xui xẻo · Tuyệt đối · Quan hệ · Hệ quy chiếu · Điều kiện · Chủ thể · Ngẫu nhiên · Nhân quả.",
 "related_disc": "Lĩnh vực liên quan — Triết học: Siêu hình học, Nhận thức luận, Đạo đức học. Vật lý: Thuyết tương đối hẹp và rộng, Đo lường học. Tôn giáo học: Phật giáo, Đạo giáo, Ấn Độ giáo, Kitô giáo, Nho giáo. Tâm lý học và xã hội học: Phán đoán, chuẩn mực và bối cảnh.",
 "references": "16. Tài liệu tham khảo và đọc thêm",
 "discussion": "Tham gia thảo luận",
 "invite": "Gửi phản ví dụ hoặc đính chính nguồn",
 "history": "17. Lịch sử định nghĩa",
 "versions": "Phiên bản 1.0 (2026-12-15): xuất bản lần đầu. Định nghĩa tiếng Việt được giữ nguyên văn ở phần Định nghĩa gốc; tiếng Anh và tiếng Pháp là bản dịch sát nghĩa. Định nghĩa được chọn sao cho Tương đối mô tả một tính chất trong quan hệ với chủ thể, đối tượng khác, điểm tham chiếu hoặc điều kiện xác định — phân biệt rõ với thuyết tương đối của Einstein và với tính tùy tiện. Phiên bản 1.1 (2026-12-15): định nghĩa canonical tiếng Việt được Thọ chốt, đặt nguyên văn ở đầu bài; nhấn mạnh chủ thể không nhất thiết mất hoàn toàn khả năng kiểm soát — kiểm soát được một số điều kiện nhưng vẫn chịu tác động từ điều kiện ngoài kiểm soát, như người nông dân với giống cây, phân bón, phương pháp canh tác và thời tiết. Liên kết khái niệm đối ứng Tuyệt đối (CE-CON-000006).",
 "principle": "**Nguyên tắc biên tập CarboEvera.** Đừng để “tương đối” hay “tuyệt đối” không được xét hỏi. Hãy hỏi: tương đối so với cái gì, đối với ai, theo thang nào, trong điều kiện nào — và tuyệt đối trong phạm vi nào, với điều kiện gì? **Nêu mốc so sánh. Tách sự kiện khỏi đánh giá. Tìm cái bất biến. Xét lại khi điều kiện đổi.**",
}


# -*- coding: utf-8 -*-
"""Fragment de contenu français — article Wiki CarboEvera « Relatif ».

Définition FR (à rendre sous le titre de la section 1) :
« Relatif est la propriété qui exprime le degré, la valeur ou le sens d'une chose, d'un événement ou d'un résultat lorsqu'ils sont considérés en relation avec un sujet, un objet de référence ou un ensemble défini de conditions. La relativité naît de la dépendance à l'égard de relations, de conditions et de facteurs d'influence que le sujet ne peut ni identifier, ni contrôler, ni délimiter entièrement. »
"""

FR = {
 "domains": "Domaines de connaissance : Philosophie · Physique · Métaphysique · Éthique · Religion · Psychologie · Sociologie · Sciences de la mesure",
 "status": "Statut épistémique : définition originale CarboEvera (proposée), éclairée par des connaissances philosophiques, scientifiques et religieuses établies — ce n'est ni un fait scientifique établi ni une norme absolue et universelle. En français, « relatif » (adjectif) qualifie une propriété comprise en relation ; « la relativité » désigne soit le caractère relatif en général, soit, avec une majuscule implicite de contexte, les théories physiques d'Einstein.",
 "definition": "1. Définition originale",
 "central": "**L'idée centrale, en termes simples :** dire qu'une chose est relative, c'est dire que vous ne pouvez pas la comprendre correctement toute seule. Il vous faut toujours demander : *relative à quoi, pour qui, par rapport à quel point de référence, et dans quelles conditions ?* Un objet peut être grand à côté d'une fourmi et petit à côté d'une montagne ; une pluie peut être une bénédiction pour un agriculteur et un obstacle pour un voyageur. **Distinguez bien les deux mots :** « relatif » décrit une propriété ou une relation — la manière dont la grandeur, la valeur, le sens ou l'importance d'une chose dépendent d'un sujet, d'un autre objet, d'un point de référence ou de conditions définies. « La relativité », elle, désigne soit ce caractère relatif pris en général, soit, en physique, les théories d'Albert Einstein — la relativité restreinte et la relativité générale — qui décrivent l'espace, le temps et la gravitation. Confondre les deux conduit à deux erreurs opposées : croire qu'Einstein a prouvé que « tout se vaut », ou croire que, parce qu'une chose est relative, elle n'est pas réelle. **Point important : le sujet ne perd pas nécessairement tout contrôle.** Il peut contrôler certaines conditions tout en subissant celles qui échappent à son contrôle. L'agriculteur peut contrôler les semences, l'engrais et les méthodes de culture, mais il ne peut pas contrôler entièrement le temps qu'il fait ; la récolte reste donc relative aux conditions qu'il ne peut pas contrôler.",
 "sections": [
  ("2. Comprendre la relativité", [
    ("p", "Quand vous dites qu'une chose est relative, vous affirmez qu'au moins une partie de ce qu'elle est — sa grandeur, sa valeur, son sens ou son importance — ne se laisse pas fixer sans préciser à quoi elle se rapporte. « Près », « loin », « cher », « rapide », « important », « bon pour » : ces mots semblent décrire la chose elle-même, mais ils décrivent en réalité une **relation** entre la chose et autre chose. La question utile n'est donc pas seulement « qu'est-ce que c'est ? », mais « **relatif à quoi ?** »."),
    ("p", "Huit facteurs reviennent sans cesse lorsque vous examinez le caractère relatif d'une propriété :"),
    ("ul", [
      "**Le sujet** : qui observe, ressent, juge ou est affecté — un agriculteur, un enfant, une entreprise, un écosystème.",
      "**L'autre objet** : la chose à laquelle on compare — une fourmi, une montagne, un concurrent, une année précédente.",
      "**Le point de référence** : l'origine à partir de laquelle on mesure — votre maison, le niveau de la mer, un référentiel en mouvement.",
      "**Les conditions** : le moment, le lieu, la saison, l'état du système, les règles en vigueur.",
      "**Le besoin ou le but** : ce que le sujet cherche à accomplir — récolter, voyager, guérir, gagner du temps.",
      "**Le critère ou la norme** : l'étalon qui permet de trancher — un seuil, une moyenne, une loi, une promesse.",
      "**L'échelle** : l'ordre de grandeur auquel on regarde — un jour, une vie, un siècle ; un jardin, une planète.",
      "**Le degré de contrôle** : ce que le sujet peut changer, ce qu'il peut seulement prévoir, et ce qui lui échappe entièrement.",
    ]),
    ("p", "Nommer ces facteurs ne rend pas la propriété moins réelle. Cela rend votre description **plus exacte** : vous cessez d'attribuer à la chose seule ce qui appartient à la relation tout entière."),
    ("h3", "2.1. Le sujet : la même pluie, deux évaluations"),
    ("p", "Imaginez une averse qui tombe sur une région agricole après des semaines de sécheresse. Pour l'agriculteur dont les semis attendent l'eau, cette pluie est bonne, peut-être même décisive : elle peut sauver la récolte. Pour la famille qui avait prévu un mariage en plein air le même jour, ou pour le livreur dont la route devient glissante, la même pluie est un obstacle, voire un danger. L'événement est un seul — une quantité d'eau tombée à tel endroit, à telle heure, mesurable par un pluviomètre. Les évaluations, elles, sont deux, et elles diffèrent parce que les sujets, leurs besoins et leurs projets diffèrent."),
    ("p", "Retenez la distinction : **l'événement n'est pas l'évaluation**. Dire « la pluie est bonne » sans préciser pour qui et pour quoi, c'est compresser deux affirmations en une : un fait (il a plu) et un jugement (cette pluie sert tel but). Le mot « relatif » vous invite à décompresser : le fait peut être partagé par tous, tandis que le jugement dépend du sujet et de ses conditions. Deux personnes peuvent donc être en désaccord sur la valeur d'un événement sans qu'aucune des deux nie l'événement lui-même."),
    ("h3", "2.2. Les conditions que vous ne contrôlez pas"),
    ("p", "Revenons à l'agriculteur. Il ne commande ni la pluie, ni le vent, ni le prix auquel il vendra sa récolte, ni la santé de ses proches. Une grande partie des conditions qui rendent la pluie bonne ou mauvaise pour lui échappe à son contrôle : l'état du sol avant l'averse, le stade de croissance des plantes, la présence d'un drainage, la dette à rembourser ce mois-ci. C'est pourquoi la même quantité de pluie, tombée un mois plus tôt ou un mois plus tard, aurait pu être inutile ou destructrice. Le caractère relatif d'une propriété tient souvent moins à la chose qu'à **l'ensemble des conditions** dans lesquelles elle rencontre un sujet."),
    ("p", "Cela ne signifie pas que tout soit affaire d'opinion. **L'événement objectif existe indépendamment de votre évaluation** : il a plu tant de millimètres, le sol a absorbé tant d'eau, les plantes ont poussé ou ont pourri. Vous pouvez vous tromper sur ces faits, et les mesures peuvent vous corriger. La relativité de l'évaluation coexiste avec l'objectivité de l'événement : c'est précisément parce que l'événement est réel et mesurable que ses conséquences différentes pour des sujets différents méritent d'être distinguées, au lieu d'être confondues dans un seul mot comme « bon » ou « mauvais »."),
  ]),
  ("3. Relatif et absolu", [
    ("p", "« Relatif » et « absolu » forment une paire : chacun éclaire l'autre. Est absolu, au sens premier, ce qui ne dépend d'aucune relation — ce qui vaut en soi, sans référence à un sujet, à un autre objet ou à des conditions. Est relatif ce qui ne se comprend que dans une relation. Mais l'usage réel est plus fin : beaucoup de choses sont relatives sous un rapport et absolues sous un autre, et beaucoup d'« absolus » le sont seulement **dans une portée définie**."),
    ("h3", "3.1. Un kilomètre : près ou loin ?"),
    ("p", "Un kilomètre est-il près ou loin ? Pour un enfant qui marche vers l'école sous la pluie, c'est loin. Pour un pilote qui amorce son atterrissage, c'est tout près. Pour la lumière, c'est une fraction infime de seconde. La distance mesurée — mille mètres — ne change pas ; ce qui change, c'est le sujet, son moyen de transport, son urgence, son échelle. « Près » et « loin » sont donc des propriétés relatives : elles décrivent la relation entre une distance et un sujet situé. En revanche, « mille mètres » est une mesure qui, une fois l'unité définie, ne dépend plus de qui la lit. Vous voyez apparaître la structure de tout cet article : **une même réalité peut porter une description relative et une description stable**, et votre tâche est de ne pas les confondre."),
    ("h3", "3.2. L'absolu conditionnel : absolu dans un cadre défini"),
    ("p", "Il existe une forme d'absolu très utile et parfaitement honnête : l'**absolu conditionnel**, c'est-à-dire ce qui vaut sans exception *à l'intérieur d'un cadre explicitement défini*. En mathématiques, dans le cadre des axiomes de la géométrie euclidienne, la somme des angles d'un triangle vaut exactement 180 degrés — sans exception, pour tous les triangles du cadre. Changez de cadre, par exemple pour une géométrie sur une sphère, et le résultat change : l'absolu était réel, mais sa portée était le cadre. Dans un programme informatique, une règle comme « un mot de passe doit contenir au moins douze caractères » s'applique absolument à tous les comptes — tant que le programme, sa version et ses règles sont ceux-là. En laboratoire, un protocole fixe la température, la pression et les instruments : dans ces conditions définies, le résultat est reproductible par quiconque, ce qui est une forme d'absolu pratique. Dans les trois cas, la formule honnête est : **absolu, dans cette portée et sous ces conditions**."),
    ("h3", "3.3. L'absolu inconditionnel : une question métaphysique"),
    ("p", "L'**absolu inconditionnel** serait ce qui vaut sans aucun cadre, sans condition, sans portée limitée : une vérité, un bien ou un être qui ne dépendrait de rien d'autre. Les traditions philosophiques et religieuses en parlent depuis des millénaires — l'Un, le Bien en soi, Dieu, le Tao, le Brahman. CarboEvera ne tranche pas cette question : elle relève de la métaphysique et de la foi, non de la mesure. Ce que vous pouvez faire, en revanche, c'est **distinguer les registres** : ne présentez pas un absolu conditionnel (vrai dans un cadre) comme s'il était inconditionnel, et ne rejetez pas une affirmation métaphysique sous prétexte qu'elle n'est pas une mesure de laboratoire. Chaque registre a ses critères ; les confondre produit de faux conflits et de fausses certitudes."),
    ("h3", "3.4. La portée : cinq conditions à préciser"),
    ("p", "Avant de dire « c'est absolu » ou « c'est relatif », précisez la portée de votre affirmation. Cinq conditions suffisent le plus souvent :"),
    ("ul", [
      "**Pour qui** l'affirmation vaut-elle — un sujet, un groupe, tous les observateurs, aucun en particulier ?",
      "**Où et quand** vaut-elle — ce lieu, cette époque, cette saison, ou partout et toujours ?",
      "**Dans quel cadre** — quels axiomes, quelles règles, quel protocole, quelle théorie ?",
      "**À quelle échelle** — l'ordre de grandeur où l'affirmation a été vérifiée, et où elle pourrait cesser de tenir.",
      "**Avec quelle précision** — exactement, approximativement, ou seulement en tendance, et avec quelle marge d'erreur ?",
    ]),
    ("p", "Une affirmation dont la portée est précisée peut être à la fois modeste et solide. Une affirmation sans portée sonne souvent plus forte, mais elle est en réalité plus fragile : le premier contre-exemple venu la renverse, alors qu'elle aurait pu survivre, correctement délimitée."),
  ]),
  ("4. Relatif ne veut pas dire arbitraire", [
    ("p", "L'erreur la plus fréquente consiste à glisser de « relatif » à « arbitraire », puis à « tout se vaut ». Ce glissement est faux. **Arbitraire** signifie : sans raison, sans critère, au gré du caprice. **Relatif** signifie : dépendant d'une relation précisable. Une propriété relative peut être mesurée, vérifiée et discutée rationnellement, dès que vous nommez la relation. Deux sujets peuvent obtenir des résultats différents parce que leurs conditions diffèrent, sans qu'aucun des deux ne dise n'importe quoi."),
    ("p", "Prenez la température. Dire « il fait chaud » est relatif : 25 °C est une chaleur pour un habitant d'un climat froid au printemps, une fraîcheur pour un habitant des tropiques. Mais la température elle-même se mesure objectivement, et ses effets sont réels : l'eau gèle, les plantes souffrent, le corps humain régule. Le caractère relatif du mot « chaud » n'autorise personne à prétendre qu'il gèle en pleine canicule. De même, un investissement peut être « bon » relativement à un objectif — protéger un capital, préparer une retraite, financer des études — et mauvais relativement à un autre, par exemple un besoin d'argent immédiat. Pourtant, les rendements, les risques et les frais se mesurent, les erreurs se constatent, et certaines décisions restent objectivement imprudentes pour presque tous les objectifs raisonnables. **Le relatif se discute avec des critères ; l'arbitraire refuse les critères.** Toute la différence est là."),
    ("p", "Vous pouvez donc tenir ensemble deux idées sans contradiction : les évaluations dépendent des sujets et des conditions, **et** toutes les évaluations ne se valent pas. Une évaluation qui nomme son sujet, ses conditions, ses critères et ses preuves vaut mieux qu'une évaluation qui les cache — même si, et précisément parce qu'elle reconnaît son caractère relatif."),
  ]),
  ("5. Ce que la science dit du relatif", [
    ("p", "La physique moderne offre l'exemple le plus célèbre — et le plus souvent mal compris — de propriétés relatives. Au début du XXe siècle, Albert Einstein a montré que certaines grandeurs que l'on croyait absolues dépendent en fait du **référentiel** de l'observateur, c'est-à-dire de son état de mouvement. Vous pouvez lire son article fondateur de 1905, [« Sur l'électrodynamique des corps en mouvement »](https://www.fourmilab.ch/etexts/einstein/specrel/www/), et un exposé de référence sur [les théories de l'espace-temps](https://plato.stanford.edu/entries/spacetime-theories/) dans la Stanford Encyclopedia of Philosophy."),
    ("p", "Dans la **relativité restreinte** (1905), la durée entre deux événements, la longueur d'un objet en mouvement et la simultanéité de deux événements éloignés dépendent du référentiel inertiel depuis lequel vous les mesurez : deux observateurs en mouvement l'un par rapport à l'autre ne s'accordent pas nécessairement sur « en même temps », ni sur la durée écoulée. Dans la **relativité générale** (1915), la gravitation elle-même est décrite comme la courbure de l'espace-temps par la matière et l'énergie, et le temps s'écoule à des rythmes différents selon la profondeur du champ de gravitation : une horloge au sommet d'une montagne et une horloge au niveau de la mer ne battent pas exactement au même rythme, ce que les satellites de navigation doivent corriger chaque jour."),
    ("p", "Mais remarquez ce qu'Einstein n'a pas dit : il n'a pas dit que tout est relatif au sens où tout se vaudrait. Sa théorie repose sur des **invariants** — des grandeurs identiques pour tous les observateurs. La vitesse de la lumière dans le vide, notée *c*, est la même dans tous les référentiels inertiels ; les lois de la physique prennent la même forme pour tous ces observateurs ; l'intervalle d'espace-temps entre deux événements est invariant alors même que ses composantes d'espace et de temps varient. La leçon est profonde : **décrire ce qui est relatif exige de découvrir ce qui ne l'est pas**. La relativité physique est une théorie de la précision, pas une permission de dire n'importe quoi."),
    ("p", "La limite *c* elle-même mérite d'être comprise exactement. Aucun objet massif ne peut être accéléré jusqu'à la vitesse de la lumière dans le vide, et aucune information ne peut la dépasser dans le cadre de la théorie. Deux phénomènes sont souvent cités à tort comme des exceptions. L'**effet Tcherenkov** est la lumière émise par une particule chargée qui traverse un milieu — par exemple l'eau — plus vite que la lumière ne s'y propage ; elle reste plus lente que *c* dans le vide, donc aucune limite n'est franchie. L'**expansion de l'Univers**, elle, peut éloigner des galaxies lointaines les unes des autres à un rythme qui dépasse *c* en termes de distance croissante, mais il s'agit de l'expansion de l'espace lui-même, non d'un objet traversant l'espace plus vite que la lumière, et aucune information ne voyage ainsi d'une galaxie à l'autre. Enfin, gardez la distinction épistémique : **« non découvert » ne veut pas dire « démontré impossible »**, et inversement une limite théorique bien testée n'est pas une simple absence de découverte. *c* est une limite prédite par une théorie confirmée par un siècle d'expériences ; si un jour une expérience reproductible la contredisait, la science devrait réviser la théorie — c'est ainsi qu'elle fonctionne."),
    ("p", "Les constantes de la physique illustrent encore trois statuts différents qu'il ne faut pas confondre. La vitesse de la lumière *c* a aujourd'hui une valeur **exacte par définition** dans le Système international d'unités : depuis 1983, le mètre est défini à partir de *c*, de sorte que *c* = 299 792 458 mètres par seconde exactement, sans incertitude — c'est un absolu conditionnel au sens de la section 3.2, absolu dans le cadre du SI, comme l'explique le [Bureau international des poids et mesures](https://www.bipm.org/en/measurement-units/si-base-units). La constante de gravitation *G*, au contraire, est **mesurée** expérimentalement et reste l'une des constantes connues avec la plus grande incertitude relative : sa valeur est une affaire de mesure, pas de définition. Entre les deux, la **constante de structure fine**, un nombre sans dimension qui gouverne l'intensité de l'interaction électromagnétique, est mesurée avec une précision extraordinaire sans être définie : les physiciens la connaissent très bien sans savoir pourquoi elle vaut ce qu'elle vaut. Vous pouvez consulter les valeurs recommandées et leurs incertitudes auprès du [NIST](https://physics.nist.gov/cuu/Constants/). Trois constantes, trois rapports différents entre le relatif et l'absolu : définie, mesurée difficilement, mesurée précisément mais inexpliquée."),
  ]),
  ("6. Perspectives philosophiques", [
    ("p", "Bien avant Einstein, les philosophes se demandaient ce qui, dans le monde, demeure et ce qui dépend des relations. Leurs réponses divergent, et c'est précisément ce qui les rend instructives : chacune isole un aspect du problème."),
    ("p", "**Héraclite** (vers 540–480 avant notre ère) voyait le monde comme un flux ordonné : tout s'écoule, les contraires se transforment l'un dans l'autre — le jour dans la nuit, la vie dans la mort — mais ce changement obéit à un ordre commun qu'il nommait le **Logos**. Chez lui, le relatif n'est pas un chaos : les choses sont ce qu'elles sont dans leurs transformations et leurs oppositions, et pourtant une structure les traverse. Voir l'article [« Heraclitus »](https://plato.stanford.edu/entries/heraclitus/) de la Stanford Encyclopedia of Philosophy."),
    ("p", "**Protagoras** (vers 490–420 avant notre ère), le plus célèbre des sophistes, a laissé la formule « l'homme est la mesure de toutes choses ». Lue prudemment, elle dit que ce qui apparaît à chacun — chaud ou froid, juste ou injuste — dépend du sujet qui perçoit et juge. Lue radicalement, elle menace de dissoudre toute vérité commune. Le débat qu'elle a ouvert — où s'arrête la part du sujet, où commence celle du monde ? — n'est toujours pas clos. Voir l'article [« Protagoras »](https://plato.stanford.edu/entries/protagoras/)."),
    ("p", "**Platon** a répondu en sens inverse : derrière les choses changeantes et relatives du monde sensible, il a placé les **Formes** — le Beau en soi, le Juste en soi, l'Égal en soi — éternelles et absolues, dont les choses particulières ne sont que des participations imparfaites. Un bâton paraît égal à un autre sous un rapport et inégal sous un autre ; l'Égal en soi, lui, ne varie pas. Platon est ainsi le grand défenseur philosophique de l'absolu inconditionnel : le relatif du monde visible renverrait à un absolu intelligible."),
    ("p", "**Aristote**, élève de Platon, a ramené la question sur terre avec sa théorie des **catégories** : parmi les manières de dire ce qui est, l'une est précisément la **relation** — être le double de, être plus grand que, être le père de. Une relation n'est pas une chose de plus dans le monde ; elle est une manière dont les choses se tiennent les unes par rapport aux autres. Aristote vous donne ainsi un outil durable : avant de demander si une propriété est « vraiment » dans la chose, demandez si elle n'est pas plutôt **entre** les choses."),
    ("p", "À l'époque moderne, le débat a pris la forme d'un duel célèbre. **Newton** concevait l'espace et le temps comme absolus : un cadre fixe et indépendant, dans lequel les corps se meuvent, que personne ne les observe ou non. **Leibniz** soutenait au contraire que l'espace n'est rien d'autre que l'ordre des coexistences et le temps l'ordre des successions : pas de relations, pas d'espace ni de temps. Deux siècles plus tard, la physique d'Einstein a donné raison à Leibniz sur un point décisif — il n'existe pas de temps absolu universel — tout en conservant des invariants que ni l'un ni l'autre n'avaient prévus. L'histoire vous enseigne ici une prudence : une question philosophique peut attendre des siècles sa réponse expérimentale, et la réponse peut déplacer le problème plutôt que le clore."),
    ("p", "**Kant** a proposé une autre architecture : nous ne connaissons pas les choses telles qu'elles sont en elles-mêmes, mais seulement les **phénomènes**, c'est-à-dire les choses telles qu'elles nous apparaissent à travers les formes de notre esprit — l'espace, le temps, les catégories de l'entendement. Ce que nous appelons les lois de la nature vaut donc pour tout esprit constitué comme le nôtre : c'est un absolu relatif à notre manière de connaître, si vous permettez l'expression. Voir l'article [« Kant »](https://plato.stanford.edu/entries/kant/)."),
    ("p", "**Hegel**, enfin, a pensé le relatif et l'absolu comme des moments d'un même processus : chaque détermination finie est relative, parce qu'elle dépend de ce qu'elle n'est pas et se dépasse dans son contraire ; mais l'ensemble du processus — l'Absolu comme développement de l'Esprit — est le tout dans lequel ces relativités prennent sens. Chez Hegel, vous ne choisissez pas entre relatif et absolu : vous suivez le mouvement par lequel l'un engendre l'autre. Voir l'article [« Hegel »](https://plato.stanford.edu/entries/hegel/)."),
  ]),
  ("7. Sagesses des religions et des civilisations", [
    ("p", "Les grandes traditions religieuses ont toutes réfléchi, chacune dans sa langue, à ce qui dépend des relations et à ce qui n'en dépend pas. Leurs réponses ne sont **pas interchangeables** : les confondre sous un vague « tout est relatif » les trahit toutes. Écoutez-les plutôt comme des voix distinctes, qui se répondent parfois sans jamais se fondre."),
    ("p", "Dans le **bouddhisme**, l'enseignement de la **production conditionnée** (*pratītyasamutpāda*) affirme que tout phénomène surgit en dépendance de conditions : ceci étant, cela devient ; ceci cessant, cela cesse. Vous pouvez en lire une formulation ancienne dans le [discours sur la production conditionnée](https://suttacentral.net/sn12.1/en/sujato). L'école Madhyamaka, avec Nāgārjuna, a développé la notion de **vacuité** (*śūnyatā*) : les choses sont vides d'existence propre et indépendante, précisément parce qu'elles n'existent qu'en relation — ce qui ne les rend ni irréelles ni arbitraires, puisque les conséquences des actes demeurent. Voir l'article [« Madhyamaka »](https://plato.stanford.edu/entries/madhyamaka/)."),
    ("p", "Dans le **taoïsme**, le **yin et le yang** ne sont pas deux substances ennemies mais deux pôles relatifs et complémentaires : l'ombre n'existe que par la lumière, le repos que par le mouvement, et chacun porte en germe l'autre. Le *Daodejing* invite à ne pas figer les opposés en absolus rivaux, mais à suivre leur alternance. Le Tao lui-même, source sans nom, échappe aux déterminations relatives du langage. Voir l'article [« Daoism »](https://plato.stanford.edu/entries/daoism/)."),
    ("p", "Dans l'**hindouisme**, les écoles divergent de manière instructive. L'**Advaita Vedānta** enseigne la non-dualité : le Soi (*ātman*) et l'absolu (*Brahman*) sont un, et la multiplicité relative du monde relève d'un niveau de réalité conventionnel. Le **Dvaita** maintient au contraire une distinction éternelle entre Dieu, les âmes et le monde : l'absolu et le relatif ne se confondent jamais. Le **Vishishtadvaita** tient une position intermédiaire : les âmes et le monde sont réels, mais comme le corps ou les modes de l'absolu dont ils dépendent. Trois manières rigoureuses de penser le rapport du relatif à l'absolu, au sein d'une même grande tradition."),
    ("p", "Dans le **christianisme**, l'absolu est d'abord une personne : Dieu, créateur dont tout le reste dépend, source du bien et de la vérité. Les théologiens distinguent soigneusement ce que Dieu est en lui-même et ce que les créatures sont en relation avec lui et entre elles ; le monde créé est contingent — il aurait pu ne pas être — sans être pour autant illusoire ou sans valeur. Notez le registre : affirmer un absolu divin est un acte de **théologie et de foi**, non un résultat de science. La science, elle, décrit les relations mesurables à l'intérieur du monde ; elle ne démontre ni ne réfute, par ses méthodes, l'existence d'un absolu inconditionnel. Confondre théologie et science, dans un sens ou dans l'autre, fausse les deux."),
    ("p", "Dans le **confucianisme**, enfin, l'accent tombe sur les **relations** qui constituent la personne : enfant et parent, ami et ami, gouvernant et gouverné. Vous n'êtes pas d'abord un individu isolé qui entrerait ensuite en relation ; vous devenez humain dans et par des relations réglées par la bienveillance (*ren*) et les rites (*li*). Les devoirs sont relatifs aux rôles — ce qu'un fils doit à son père n'est pas ce qu'un père doit à son fils — sans être arbitraires : la réciprocité et l'harmonie fournissent le critère."),
    ("p", "Retenez la leçon de méthode : ces traditions ne disent pas la même chose avec des mots différents. L'une dissout l'existence propre, l'autre équilibre des pôles, une troisième distingue éternellement Dieu et le monde, une quatrième fait de la relation le lieu même de l'humanité. Les comparer avec respect suppose de garder leurs différences visibles — c'est aussi une manière d'appliquer, à l'étude des religions, la leçon de cet article : précisez toujours de quoi, et de qui, vous parlez."),
  ]),
  ("8. Le relatif dans la vie quotidienne", [
    ("p", "Vous maniez le relatif chaque jour, souvent sans le nommer. Le nommer vous rend plus lucide, et parfois plus juste envers les autres et envers vous-même."),
    ("p", "**La distance.** Dix kilomètres, c'est la distance entre votre maison et votre lieu de travail. À pied sous la chaleur, c'est une épreuve ; en voiture sur une route libre, c'est un quart d'heure ; pour un enfant malade qu'il faut conduire à l'hôpital la nuit, c'est une éternité ; pour un avion, ce n'est rien. La distance mesurée est la même ; son importance relative dépend du moyen, de l'urgence et de l'état du sujet. Quand quelqu'un vous dit « ce n'est pas loin », demandez-vous toujours : pas loin pour qui, et comment ?"),
    ("p", "**La température.** Une pièce à 20 °C convient à beaucoup d'adultes au repos ; elle est froide pour un nouveau-né, chaude pour un sportif en plein effort, indifférente pour un poisson dans son aquarium régulé. « Chaud » et « froid » décrivent une relation entre un milieu et un corps, avec ses besoins propres. C'est pourquoi les désaccords familiaux sur le thermostat sont rarement des désaccords sur les faits : chacun rapporte honnêtement sa relation au même air."),
    ("p", "**L'argent.** Une même somme est une fortune pour un étudiant, un mois de loyer pour une famille, une erreur d'arrondi pour une grande entreprise. Dire qu'une somme est « beaucoup » sans préciser par rapport à quel revenu, quelles dettes, quels projets et quel horizon de temps, c'est ne presque rien dire. Les comparaisons honnêtes précisent toujours le dénominateur : par rapport à quoi, sur quelle durée, avec quel risque."),
    ("p", "**La réussite.** Réussir est relatif à un but, à un point de départ et à un critère. L'enfant qui apprend à nager a réussi quelque chose de réel, même s'il ne gagnera jamais une médaille ; l'entreprise qui double ses profits en épuisant ses employés et son environnement a réussi selon un critère et échoué selon d'autres. Avant d'envier ou de mépriser une réussite, demandez : réussie par rapport à quel but, à quel prix, et sur quelle durée ?"),
    ("p", "**Une averse, quatre sujets.** Reprenez la pluie de la section 2 et regardez-la à travers quatre sujets :"),
    ("ul", [
      "**L'agriculteur** dont les semis souffrent de la sécheresse : l'averse est bonne, peut-être vitale.",
      "**L'organisateur d'un événement en plein air** : l'averse est mauvaise pour son projet, sans être mauvaise en soi.",
      "**L'enfant** qui rentre de l'école : l'averse est un jeu s'il a des bottes, une misère s'il est trempé et loin de chez lui.",
      "**La rivière et ses berges** : l'averse recharge les nappes si elle est douce, érode et inonde si elle est violente et que le sol est déjà saturé.",
    ]),
    ("p", "Quatre évaluations, un seul événement, aucune contradiction — à condition de nommer chaque fois le sujet et ses conditions. C'est la grammaire quotidienne du relatif, et elle désamorce bien des disputes : souvent, vous ne vous disputez pas sur les faits, mais sur des relations différentes au même fait."),
  ]),
  ("9. Relation entre Relatif, Bien, Mal, Chance et Malchance", [
    ("p", "Dans le système de connaissances CarboEvera, « Relatif » est un concept d'arrière-plan qui éclaire quatre concepts évaluatifs : le **Bien**, le **Mal**, la **Chance** et la **Malchance**. Chacun d'eux suppose une relation ; « Relatif » est le nom de cette supposition commune."),
    ("h3", "9.1. Relatif et Bien"),
    ("p", "Le Bien est une qualité évaluative positive attribuée à une personne, une chose, une action, un état ou un résultat lorsqu'ils contribuent à une valeur, un besoin, un but ou une norme définis, les soutiennent ou les accomplissent dans un contexte particulier. Le caractère relatif y est inscrit : bon **pour qui**, bon **pour quoi**, bon **selon quelle norme**, bon **dans quelles conditions**. La pluie de l'agriculteur est bonne relativement à ses semis, à la sécheresse qui précède et à la saison ; elle cesserait d'être bonne si elle tombait en déluge sur un sol saturé. Reconnaître le caractère relatif du bien ne l'affaiblit pas : cela vous oblige à dire en quoi il consiste, au lieu de brandir le mot comme un drapeau."),
    ("h3", "9.2. Relatif et Mal"),
    ("p", "Le Mal, de même, se comprend relativement à un sujet affecté, à une norme violée, à un tort causé, à des conditions et à une durée. Une même action peut être un mal pour l'un et un bien pour un autre — pensez à la pluie qui ruine une fête et sauve une récolte — sans que tout devienne permis : certains torts, comme la cruauté envers un enfant, sont mauvais relativement à presque tous les sujets, toutes les normes défendables et toutes les conditions réalistes. Le relatif admet des degrés de stabilité : plus une évaluation tient à travers les sujets, les conditions et les critères, plus elle approche, en pratique, d'un absolu moral — sans que vous ayez besoin de trancher la question métaphysique de l'absolu inconditionnel."),
    ("h3", "9.3. Relatif et Chance"),
    ("p", "La Chance est un résultat aléatoire qui s'est réellement produit, évalué par le sujet comme bénéfique pour lui-même, formé par l'interaction de relations et de conditions qui n'étaient pas entièrement sous son contrôle, au regard de ses besoins, de ses buts et de sa situation au moment des faits. Chaque élément de cette définition est relatif : le même résultat aléatoire — l'averse — est une chance pour l'agriculteur, parce qu'il rencontre son besoin au bon moment, et n'en est pas une pour l'organisateur de la fête. Sans sujet, sans besoin et sans conditions, il n'y a ni chance ni malchance : il n'y a que des événements."),
    ("h3", "9.4. Relatif et Malchance"),
    ("p", "La Malchance est le symétrique : un résultat aléatoire réellement survenu, évalué par le sujet comme lui étant défavorable, né de relations et de conditions qu'il ne contrôlait pas entièrement. L'agriculteur dont la récolte est détruite par une grêle la veille de la moisson n'a pas nécessairement mal travaillé ; les conditions ont rencontré son projet de la pire manière. Distinguer la malchance de la faute — et la chance du mérite — est un acte de justice autant que de lucidité : vous cessez de blâmer ou de louer les personnes pour ce qui appartenait aux relations et aux conditions."),
    ("p", "Pour garder ces distinctions nettes, séparez toujours **trois niveaux** :"),
    ("table", [["Niveau", "Question à poser", "Exemple : l'averse"],
               ["1. L'événement", "Que s'est-il passé, mesurablement ?", "Il est tombé 30 mm de pluie en une heure sur le village."],
               ["2. La relation", "Entre quoi et quoi, dans quelles conditions ?", "La pluie rencontre des semis assoiffés, un sol sec, une fête en plein air."],
               ["3. L'évaluation", "Bon ou mauvais, chance ou malchance — pour qui, selon quel critère ?", "Bonne et chanceuse pour l'agriculteur ; mauvaise pour l'organisateur."]]),
    ("p", "La plupart des confusions naissent quand un niveau en écrase un autre : quand l'évaluation (« quelle malchance ! ») fait oublier l'événement, ou quand l'événement brut (« il a plu, point ») fait semblant de trancher l'évaluation. Nommer les trois niveaux, c'est déjà penser plus juste."),
  ]),
  ("10. Un cadre en quatre couches", [
    ("p", "Pour appliquer cet article à n'importe quelle situation, CarboEvera vous propose un cadre en **quatre couches**, à parcourir dans l'ordre. Chaque couche répond à une question, et sauter une couche produit presque toujours une erreur caractéristique."),
    ("table", [["Couche", "Question", "Erreur si vous la sautez"],
               ["1. Les faits", "Que s'est-il passé, indépendamment de mon évaluation ?", "Vous discutez d'opinions sans événement commun."],
               ["2. Les relations", "Relatif à quoi, pour qui, par rapport à quel point de référence ?", "Vous attribuez à la chose seule ce qui appartient à la relation."],
               ["3. Les conditions et la portée", "Dans quelles conditions, à quelle échelle, avec quelle précision l'affirmation tient-elle ?", "Vous transformez un absolu conditionnel en absolu inconditionnel."],
               ["4. L'évaluation et la décision", "Selon quel critère, pour quel but, à quel prix — et que vais-je faire ?", "Vous confondez « relatif » avec « arbitraire » et renoncez à juger."]]),
    ("p", "Appliqué à l'averse : les faits sont les millimètres de pluie ; les relations sont celles de la pluie aux semis, à la fête, à l'enfant, à la rivière ; les conditions sont la sécheresse préalable, l'état du sol, la saison ; l'évaluation tranche, sujet par sujet, entre bien et mal, chance et malchance — puis vient la décision : irriguer ou attendre, reporter la fête ou dresser une tente. Le cadre ne décide pas à votre place ; il empêche vos décisions de reposer sur des confusions."),
  ]),
  ("11. Sept principes", [
    ("p", "Sept principes résument la discipline de pensée que cet article vous invite à pratiquer :"),
    ("ul", [
      "**Nommez la relation.** Devant « grand », « bon », « loin », « important », demandez : relatif à quoi, pour qui ?",
      "**Séparez l'événement de l'évaluation.** Les faits peuvent être communs quand les jugements diffèrent légitimement.",
      "**Précisez la portée.** Pour qui, où, quand, dans quel cadre, à quelle échelle, avec quelle précision ?",
      "**Distinguez l'absolu conditionnel de l'absolu inconditionnel.** Le premier se démontre dans un cadre ; le second relève de la métaphysique et de la foi.",
      "**Ne confondez pas relatif et arbitraire.** Une propriété relative se mesure et se discute dès que la relation est nommée.",
      "**Cherchez les invariants.** Comme en physique, décrire ce qui varie exige de découvrir ce qui ne varie pas.",
      "**Révisez quand les conditions changent.** Une évaluation juste hier peut devenir fausse aujourd'hui si le sujet, le but ou les conditions ont changé.",
    ]),
  ]),
  ("12. Perspective finale", [
    ("p", "Au terme de ce parcours, deux questions suffisent à garder l'esprit clair, et vous pouvez les appliquer à presque toutes les affirmations que vous rencontrerez — y compris les vôtres."),
    ("p", "La première : **« Relatif à quoi ? »** Elle décompresse les mots qui cachent une relation — près, loin, cher, bon, mauvais, chanceux — et vous oblige à nommer le sujet, l'autre objet, le point de référence et les conditions. La seconde : **« Absolu dans quelle portée, et sous quelles conditions ? »** Elle accueille les absolus honnêtes — ceux des mathématiques dans leurs axiomes, des programmes dans leurs règles, des laboratoires dans leurs protocoles, du Système international dans ses définitions — sans les laisser se déguiser en absolus inconditionnels."),
    ("p", "Tenir ces deux questions ensemble, c'est refuser deux paresse symétriques : celle qui déclare tout relatif pour ne plus avoir à juger, et celle qui déclare tout absolu pour ne plus avoir à examiner. Entre les deux s'ouvre l'espace du travail réel : mesurer ce qui peut l'être, nommer ce qui dépend des relations, respecter ce qui relève de la foi ou de la métaphysique, et décider, pour vous et les vôtres, en connaissance des conditions. C'est un espace exigeant, mais c'est celui où la pensée devient utile à la vie."),
  ]),
  ("13. Exemples et contre-exemples", [
    ("p", "**Exemples de propriétés relatives.** « Rapide » : un guépard est rapide par rapport à un humain, lent par rapport à un avion. « Ancien » : un téléphone de cinq ans est ancien, une montagne de cinq millions d'années est jeune. « À gauche » : votre gauche devient la droite de la personne en face de vous. « Chère » : une baguette à cinq euros est chère dans un village, normale dans un aéroport. Dans chaque cas, nommer la relation suffit à dissoudre l'apparente contradiction."),
    ("p", "**Contre-exemples apparents.** « Deux et deux font quatre » semble absolu sans condition ; c'est un absolu conditionnel, vrai dans le cadre de l'arithmétique usuelle, et ce cadre est si stable que nous oublions de le mentionner — ce qui est permis dans la vie courante, à condition de savoir le rappeler quand la discussion l'exige. « La vitesse de la lumière est constante » semble contredire le relatif ; en réalité, c'est l'invariant qui rend la description des grandeurs relatives possible. « Tuer un innocent est mal » semble échapper au relatif ; c'est une évaluation d'une stabilité exceptionnelle à travers les sujets, les cultures et les conditions, et la reconnaître comme telle est plus honnête — et plus fort — que de prétendre qu'elle ne dépend d'aucun critère."),
    ("p", "**Un contre-exemple qui instruit.** Si tout était relatif au sens arbitraire, alors l'affirmation « tout est relatif » serait elle-même arbitraire et ne vaudrait pas mieux que son contraire. Les philosophes connaissent ce piège depuis l'Antiquité : un relativisme total se réfute lui-même. La position de cet article est plus modeste et plus solide : **beaucoup de propriétés sont relatives à des relations précises, certaines grandeurs sont invariantes, certains absolus valent dans une portée définie, et la question de l'absolu inconditionnel reste ouverte**. Chaque partie de cette phrase peut être examinée, discutée et révisée — c'est ce qui la distingue d'un slogan."),
  ]),
  ("14. Questions ouvertes", [
    ("p", "CarboEvera laisse ces questions ouvertes, et vous invite à les porter avec vous plutôt qu'à les clore trop vite :"),
    ("ul", [
      "Existe-t-il un absolu inconditionnel — un bien, une vérité ou un être qui ne dépende d'aucune relation — et, si oui, comment pourrions-nous le connaître ?",
      "Quelles propriétés humaines — la dignité, la souffrance, la justice — sont assez stables à travers les sujets et les cultures pour être traitées comme pratiquement absolues ?",
      "La physique découvrira-t-elle un jour des invariants plus profonds, ou au contraire montrera-t-elle que certaines constantes varient à très grande échelle de temps ou d'espace ?",
      "Pourquoi la constante de structure fine vaut-elle ce qu'elle vaut ? Une théorie future l'expliquera-t-elle, ou restera-t-elle un fait brut de notre Univers ?",
      "Comment éduquer les enfants à tenir ensemble « cela dépend du point de vue » et « toutes les réponses ne se valent pas » ?",
      "Dans les désaccords de la vie quotidienne, quelle part vient des faits, quelle part des relations différentes au même fait, et quelle part des critères ?",
      "Les traditions religieuses qui parlent d'un absolu et celles qui parlent de vacuité ou de complémentarité décrivent-elles, au fond, des expériences comparables — ou des réalités irréductiblement différentes ?",
      "À l'ère des mesures omniprésentes, risquons-nous de ne plus voir que ce qui est mesurable, et d'oublier les relations — soin, confiance, gratitude — qui ne se laissent pas chiffrer ?",
    ]),
  ]),
 ],
 "related": "15. Connaissances liées",
 "good": "Le bien",
 "bad": "Le mal",
 "good_luck": "La chance",
 "bad_luck": "La malchance",
 "wiki_hub": "Système de connaissances Wiki",
 "learn_physics": "Apprendre la physique",
 "related_core": "Concepts centraux : Le bien · Le mal · La chance · La malchance · Absolu (en préparation) · Relation (en préparation) · Référence (en préparation) · Condition (en préparation) · Invariant (en préparation) · Évaluation (en préparation).",
 "related_disc": "Disciplines liées — Philosophie : métaphysique, épistémologie, éthique. Physique : relativité restreinte, relativité générale, métrologie. Religion : bouddhisme, taoïsme, hindouisme, christianisme, confucianisme. Psychologie : jugement et point de vue. Sociologie : rôles et relations.",
 "references": "16. Références et lectures complémentaires",
 "discussion": "Participer à la discussion",
 "invite": "Envoyer un contre-exemple ou une correction de source",
 "history": "17. Historique de la définition",
 "versions": "Version 1.0 (2026-12-15) : première publication. La définition française est une traduction fidèle de la définition originale ; elle décrit « relatif » comme une propriété comprise en relation avec un sujet, un autre objet, un point de référence ou un ensemble défini de conditions, et distingue ce concept des théories physiques de la relativité d'Einstein. L'article sépare l'événement de l'évaluation, l'absolu conditionnel de l'absolu inconditionnel, et le relatif de l'arbitraire, sans trancher la question métaphysique de l'absolu. Version 1.1 (2026-12-15) : définition canonique vietnamienne adoptée mot pour mot en tête de l'article vietnamien, traductions anglaise et française fidèles ; le sujet ne perd pas nécessairement tout contrôle — il peut contrôler certaines conditions tout en subissant celles qui échappent à son contrôle, comme l'agriculteur, les semences, l'engrais et le temps qu'il fait. Lien vers le concept opposé Absolu (CE-CON-000006).",
 "principle": "**Principe éditorial CarboEvera.** Ne laissez jamais « relatif » ni « absolu » sans examen. Demandez : relatif à quoi, pour qui, par rapport à quel point de référence, dans quelles conditions — et absolu dans quelle portée, sous quelles conditions ? **Nommez la relation. Précisez la portée. Cherchez les invariants. Révisez quand les conditions changent.**",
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
        f'<a data-ce-concept-id="CE-CON-000004" href="/{lang}/wiki/bad/">{escape(t["bad"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000001" href="/{lang}/wiki/good-luck/">{escape(t["good_luck"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000002" href="/{lang}/wiki/bad-luck/">{escape(t["bad_luck"])}</a> · '
        f'<a data-ce-concept-id="CE-CON-000006" href="/{lang}/wiki/absolute/">{escape({"en": "Absolute", "vi": "Tuyệt đối", "fr": "Absolu"}[lang])}</a> · '
        f'<a href="/{lang}/wiki/">{escape(t["wiki_hub"])}</a> · '
        f'<a href="/{lang}/learn/physics/">{escape(t["learn_physics"])}</a> · '
        f'<a href="/{lang}/learn/wiki/keplers-laws/">Kepler</a> · '
        f'<a href="/{lang}/learn/wiki/gravity/">{"Gravity" if lang=="en" else ("Trọng lực" if lang=="vi" else "Gravité")}</a></p>',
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

