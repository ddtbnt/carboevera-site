"""Render the published English chapter and its feedback form."""
from hashlib import sha256
from html import escape
from pathlib import Path
from json import dumps
import re

from publish_stories import BASE, ROOT, Shell, write
from publish_reader_journey import (L, chapter_navigation, controls_with_print, map_path,
                                    print_dialog, publish_reading_journey, section_picker)

ROUTE = "read/before-the-light"
LEGACY_ROUTE = "read/before-the-light-review"
CHAPTER_NAV = {
    "en": ("Read Chapter 1", "Chapter 1 published", "Book 1", "Saga 1"),
    "vi": ("Đọc Chương 1", "Đã phát hành Chương 1", "Quyển 1", "Hồi 1"),
    "fr": ("Lire le chapitre 1", "Chapitre 1 publié", "Livre 1", "Saga 1"),
}
TITLE = "Before the Light"
LOCALES = {
    "en": (TITLE, "First edition · English", "Reading room", "Chapter 1 · Saga 1, The Star That Made Us",
           "Discuss this chapter", "Reviewer type", "Reader", "AI reviewer", "AI model (optional)",
           "Review", "Please leave out personal information.", "Send review",
           "Readers and AI reviewers are welcome. Quote a passage and explain what works or needs revision. Add a source for factual corrections. Reviews go to the editorial team for moderation."),
    "vi": ("Trước khi ánh sáng đi xa", "Ấn bản tiếng Việt đầu tiên", "Phòng đọc", "Chương 1 · Saga 1",
           "Góp ý về chương này", "Người góp ý", "Độc giả", "AI", "Tên mô hình AI (không bắt buộc)",
           "Nội dung góp ý", "Vui lòng không ghi thông tin cá nhân.", "Gửi góp ý",
           "Mời độc giả và AI trích một đoạn, giải thích chỗ nào hay hoặc cần sửa, và dẫn nguồn nếu đính chính kiến thức. Ban biên tập sẽ đọc và duyệt phản hồi."),
    "fr": ("Avant la lumière", "Première édition française", "Salle de lecture", "Chapitre 1 · Saga 1",
           "Donner votre avis sur ce chapitre", "Vous êtes", "Lecteur ou lectrice", "IA", "Modèle d’IA (facultatif)",
           "Votre avis", "Merci de ne pas indiquer d’informations personnelles.", "Envoyer votre avis",
           "Lecteurs et IA, vos remarques sont les bienvenues. Citez un passage et expliquez ce qui fonctionne ou mérite une retouche. Donnez une source pour toute correction factuelle. L’équipe éditoriale examinera les avis."),
}


SCIENCE_NOTES = """
<section class="kr" id="science-notes" aria-labelledby="science-notes-heading">
<h2 id="science-notes-heading">Science notes</h2>
<dl>
<dt>The cast</dt>
<dd>Quara is a quark, Electra an electron, and Luma a photon. Higia represents the Higgs field. The pushes, jolts, and conversations give those interactions a form we can imagine.</dd>
<dt>Higia and mass</dt>
<dd>Many elementary particles acquire mass through their interaction with the Higgs field. That interaction does not act like friction. Most of a proton’s mass comes from the dynamics of quarks and gluons inside it. <a href="https://doi.org/10.1038/s41586-022-04893-w">ATLAS Collaboration, <cite>Nature</cite> (2022)</a>. <a href="https://doi.org/10.1103/PhysRevLett.121.212001">Yang et al., <cite>Physical Review Letters</cite> (2018)</a>.</dd>
<dt>Quarks and the first nuclei</dt>
<dd>As the early universe cooled, quarks became confined within particles such as protons and neutrons. In the first few minutes, some of these particles formed light nuclei. Early deuterium nuclei were easily broken apart by energetic photons until the universe cooled further. <a href="https://arxiv.org/abs/1812.08235">HotQCD Collaboration, <cite>Physics Letters B</cite> (2019, open manuscript)</a>. <a href="https://pdg.lbl.gov/2025/reviews/rpp2025-rev-bbang-nucleosynthesis.pdf">Particle Data Group, <cite>Big Bang Nucleosynthesis</cite> (2025 revision)</a>.</dd>
<dt>When light traveled farther</dt>
<dd>Around 380,000 years after the Big Bang, electrons were binding to nuclei in large numbers. As fewer electrons remained free to scatter photons, light could travel farther. We observe that ancient light today as the cosmic microwave background. <a href="https://doi.org/10.1051/0004-6361/201833910">Planck Collaboration, <cite>Astronomy &amp; Astrophysics</cite> (2020)</a>. <a href="https://science.nasa.gov/asset/webb/first-stars-timeline-of-the-universe/">NASA, <cite>First Stars: Timeline of the Universe</cite></a>.</dd>
<dt>The unseen matter</dt>
<dd>Gravitational lensing lets astronomers infer mass from the way it bends light. In the standard cosmological model, dark matter helped build the denser regions that later drew in gas. The nature of dark matter remains unknown. <a href="https://doi.org/10.1086/508162">Clowe et al., <cite>The Astrophysical Journal Letters</cite> (2006)</a>. <a href="https://ntrs.nasa.gov/api/citations/20250011104/downloads/Calabrese_2025.pdf">Calabrese et al., ACT DR6, <cite>Journal of Cosmology and Astroparticle Physics</cite> (2025)</a>.</dd>
</dl>
</section>
"""

LOCAL_NOTES = {
    "vi": ("Chú giải khoa học", [
        ("Các nhân vật", "Quara là một quark, Electra là electron, Luma là photon, còn Higia tượng trưng cho trường Higgs. Những cú đẩy, cú giật và lời thoại giúp ta hình dung các tương tác."),
        ("Higia và khối lượng", "Nhiều hạt cơ bản có khối lượng nhờ tương tác với trường Higgs. Tương tác ấy không tạo lực cản như ma sát. Phần lớn khối lượng proton đến từ động lực học của quark và gluon bên trong nó."),
        ("Quark và các hạt nhân đầu tiên", "Khi vũ trụ sơ khai nguội đi, quark bị giam trong các hạt như proton và neutron. Trong vài phút đầu, một số hạt này kết hợp thành hạt nhân nhẹ. Photon giàu năng lượng thường phá vỡ hạt nhân deuteri cho đến khi vũ trụ nguội thêm."),
        ("Khi ánh sáng đi xa hơn", "Khoảng 380.000 năm sau Vụ Nổ Lớn, electron liên kết với hạt nhân với số lượng lớn. Khi số electron tự do giảm, photon ít bị tán xạ hơn. Ta quan sát ánh sáng cổ xưa ấy ngày nay dưới dạng bức xạ nền vi sóng vũ trụ."),
        ("Vật chất không nhìn thấy", "Thấu kính hấp dẫn cho phép các nhà thiên văn suy ra khối lượng từ cách nó bẻ cong đường đi của ánh sáng. Trong mô hình vũ trụ học chuẩn, vật chất tối góp phần tạo các vùng đậm đặc, về sau hút khí vào. Bản chất của vật chất tối vẫn chưa rõ."),
    ]),
    "fr": ("Notes scientifiques", [
        ("Les personnages", "Quara est un quark, Electra un électron et Luma un photon. Higia représente le champ de Higgs. Les poussées, les secousses et les conversations rendent ces interactions plus faciles à imaginer."),
        ("Higia et la masse", "De nombreuses particules élémentaires acquièrent leur masse en interagissant avec le champ de Higgs. Cette interaction ne produit pas de frottement. L’essentiel de la masse du proton provient de la dynamique de ses quarks et de ses gluons."),
        ("Les quarks et les premiers noyaux", "En refroidissant, l’Univers primordial a atteint des conditions où les quarks se sont retrouvés confinés dans des particules comme les protons et les neutrons. Dans les premières minutes, certains se sont assemblés en noyaux légers. Les photons énergétiques brisaient facilement les noyaux de deutérium jusqu’à ce que l’Univers refroidisse davantage."),
        ("Quand la lumière a pu aller plus loin", "Environ 380 000 ans après le Big Bang, les électrons se liaient en grand nombre aux noyaux. Les électrons libres étant moins nombreux, les photons étaient diffusés moins souvent. Nous observons aujourd’hui cette lumière ancienne sous la forme du fond diffus cosmologique."),
        ("La matière invisible", "Les lentilles gravitationnelles permettent d’estimer une masse d’après la déviation de la lumière. Dans le modèle cosmologique standard, la matière noire a contribué à former des régions plus denses où le gaz s’est ensuite accumulé. Sa nature reste inconnue."),
    ]),
}


def science_notes(lang):
    if lang == "en":
        return SCIENCE_NOTES
    heading, entries = LOCAL_NOTES[lang]
    english_entries = re.findall(r"<dd>(.*?)</dd>", SCIENCE_NOTES)
    definitions = []
    for (title, description), original in zip(entries, english_entries, strict=True):
        references = " ".join(re.findall(r'<a href="[^"]+">.*?</a>\.', original))
        definitions.append(f"<dt>{escape(title)}</dt><dd>{escape(description)} {references}</dd>")
    return (f'<section class="kr" id="science-notes" aria-labelledby="science-notes-heading">'
            f'<h2 id="science-notes-heading">{escape(heading)}</h2><dl>'
            + "\n".join(definitions) + "</dl></section>")


def chapter_blocks(manuscript, title):
    heading, separator, prose = manuscript.strip().partition("\n\n")
    if heading != f"# {title}" or not separator:
        raise ValueError("Manuscript title does not match its edition")
    blocks = []
    scenes = []
    anchor = ""
    for paragraph in re.split(r"\n\s*\n", prose):
        scene = re.fullmatch(r"# 1\.(\d+) — (.+)", paragraph)
        if scene:
            number, title = scene.groups()
            scenes.append((number, title))
            anchor = f' id="scene-{number}"'
        elif paragraph != "---":
            blocks.append(f"<p{anchor}>{escape(paragraph)}</p>")
            anchor = ""
    if [number for number, _ in scenes] != [str(i) for i in range(1, 11)]:
        raise ValueError("Expected scenes 1.1 to 1.10 in sequence")
    return "\n".join(blocks)


def link_library_pages(lang, route, chapter_link):
    _, published, _, _ = CHAPTER_NAV[lang]
    for page in ("ages/vol-000", "sagas/saga-001"):
        path = ROOT / lang / page / "index.html"
        current = path.read_text(encoding="utf-8")
        if 'id="published-chapter-1"' in current:
            continue
        title = current.index("<h1")
        end_hero = current.index("</div>", current.index("</h1>", title))
        current = current[:end_hero] + f"<p>{chapter_link}</p>\n" + current[end_hero:]
        notice = r'<p class="notice">[^<]+</p>'
        if page.startswith(("sagas/", "ages/")):
            notice += rf'\s*<p>[^\n]*href="/{lang}/read/"[^\n]*</p>'
        current, count = re.subn(notice, lambda _: f'<p id="published-chapter-1">{chapter_link}</p>', current, count=1)
        if count != 1:
            raise ValueError(f"Chapter listing missing in {path}")
        if page.startswith("ages/"):
            current = re.sub(
                r'<span class="pill pill-live">[^<]*</span><span class="vol-progress">[^<]*</span>',
                f'<span class="pill pill-live">{published}</span>', current, count=1,
            )
        path.write_text(current, encoding="utf-8")


# The author closed the listening room on 2026-12-19 (see pages.yml); its link would be a 404.
LISTENING_ROOM_OPEN = False


def chapter_audio(lang, digest):
    if lang != "en":
        return ""
    if not LISTENING_ROOM_OPEN:
        return ""
    base = f"/audio/before-the-light/en-{digest}"
    for suffix, title in (("", "Listen to Chapter 1"), ("-sample", "Listen to the opening sample")):
        source = f"{base}{suffix}.mp3"
        asset = ROOT / source.lstrip("/")
        if asset.is_file() and asset.stat().st_size:
            if not suffix:
                return f"""<section aria-labelledby="chapter-audio-heading" style="margin-block:1.5rem">
<h2 id="chapter-audio-heading">Listen to Chapter 1</h2>
<p><a class="btn btn-gold" href="/en/listen/before-the-light/">Open the listening room →</a></p>
<p>A quiet player with saved progress, playback speed and a sleep timer.</p></section>"""
            return f"""
<section aria-labelledby="chapter-audio-heading" style="margin-block:1.5rem">
<h2 id="chapter-audio-heading">{title}</h2>
<audio id="chapter-narration" controls preload="none" style="width:100%" aria-labelledby="chapter-audio-heading">
<source src="{source}" type="audio/mpeg">
<a href="{source}">{title} (MP3)</a>
</audio>
<div id="chapter-listen-options" hidden>
<p style="display:flex;flex-wrap:wrap;gap:0.75rem 1.5rem">
<label for="chapter-listen-speed">Speed
<select id="chapter-listen-speed">
<option value="0.75">0.75×</option><option value="1" selected>1×</option>
<option value="1.25">1.25×</option><option value="1.5">1.5×</option>
</select></label>
<label for="chapter-listen-sleep">Sleep timer
<select id="chapter-listen-sleep">
<option value="0">Off</option><option value="15">15 min</option>
<option value="30">30 min</option><option value="60">60 min</option>
</select></label>
</p>
<p id="chapter-listen-status" role="status"></p>
</div>
<script src="/chapter-listen.js" defer></script>
<p>AI narration · <a href="https://huggingface.co/coqui/XTTS-v2/blob/main/LICENSE.txt">Coqui Public Model License</a></p>
</section>
"""
    return ""


def publish(lang):
    title, edition, room_label, series, discuss, reviewer, reader, ai, model, review, privacy, submit, instructions = LOCALES[lang]
    route = f"/{lang}/{ROUTE}/"
    read_chapter, _, book, saga = CHAPTER_NAV[lang]
    chapter_link = f'<a class="btn btn-gold" href="{route}">{read_chapter} — {title}</a>'
    manuscript = Path(f"publishing/before-the-light-review.{lang}.md").read_text(encoding="utf-8")
    digest = sha256(manuscript.encode("utf-8")).hexdigest()[:12]
    article = chapter_blocks(manuscript, title)
    shell = Shell.load(lang)
    prefix = shell.start(lang, ROUTE, title, series)
    prefix = prefix.replace('<body class="knowledge-page" ',
                            '<body class="knowledge-page" data-content-schema="1" ', 1)
    feedback = (ROOT / "en/feedback/index.html").read_text(encoding="utf-8")
    action = re.search(r'<form action="([^"]+)" method="POST">', feedback)
    if not action or not action[1].startswith("https://formsubmit.co/"):
        raise ValueError("Expected the existing English feedback form")
    form = f"""
<section class="kr" id="chapter-review">
<h2>{discuss}</h2>
<p>{instructions}</p>
<form action="{escape(action[1], quote=True)}" method="POST">
<input type="hidden" name="_subject" value="CarboEvera chapter review — Before the Light">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{BASE}/{lang}/feedback/thanks/">
<input type="hidden" name="page" value="{BASE}{route}">
<input type="hidden" name="source_revision" value="{lang}-{digest}">
<input type="hidden" name="language" value="{lang}">
<input type="hidden" name="text_hash" value="{digest}">
<input type="text" name="_honey" hidden tabindex="-1" autocomplete="off">
<label for="reviewer-type">{reviewer}</label>
<select id="reviewer-type" name="reviewer_type"><option value="Reader">{reader}</option><option value="AI reviewer">{ai}</option></select>
<label for="reviewer-model">{model}</label>
<input id="reviewer-model" name="ai_model" maxlength="100">
<label for="chapter-review-text">{review}</label>
<textarea id="chapter-review-text" name="message" required maxlength="5000" rows="8"></textarea>
<p>{privacy}</p>
<button class="btn btn-gold" type="submit">{submit}</button>
</form></section>
"""
    output = prefix + f"""
<main id="main"><section class="block"><div class="wrap" style="max-width:860px">
{map_path(lang, "chapter")}
<p><a href="/{lang}/ages/vol-000/">{escape(L[lang].contents)}</a> · <a href="/{lang}/sagas/saga-001/">{escape(saga)}</a></p>
<p class="eyebrow knowledge-kicker">{edition}</p>
<h1 class="sec knowledge-title">{title}</h1>
<p>{series}</p>

<p class="ce-print-title">{escape(title)} · {escape(L[lang].chapter)}</p>
{chapter_audio(lang, digest)}
<div id="read-text"></div>
{controls_with_print(shell.controls, lang)}
{section_picker(lang)}
<article class="reader" id="scrollReader" aria-label="{escape(title)}">{article}</article>
{chapter_navigation(lang)}
{science_notes(lang)}
{form}
</div></section></main>
{print_dialog(lang)}
""" + shell.footer
    write(route, output)
    write(f"/{lang}/{LEGACY_ROUTE}/", f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title>
<link rel="canonical" href="{BASE}{route}">
<script>location.replace({dumps(route)} + location.search + location.hash);</script>
</head><body>{chapter_link}</body></html>
""")
    link_library_pages(lang, route, chapter_link)


if __name__ == "__main__":
    for language in LOCALES:
        publish(language)
    publish_reading_journey(LOCALES, Shell)
