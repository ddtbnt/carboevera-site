"""Render the published English chapter and its feedback form."""
from hashlib import sha256
from html import escape
from pathlib import Path
import re

from publish_stories import BASE, ROOT, Shell, write

ROUTE = "read/before-the-light-review"
TITLE = "Before the Light"
SOURCE = Path("publishing/before-the-light-review.en.md")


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

def chapter_blocks(manuscript):
    heading, separator, prose = manuscript.strip().partition("\n\n")
    if heading != f"# {TITLE}" or not separator:
        raise ValueError("Expected the English Before the Light manuscript")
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


def main():
    route = f"/en/{ROUTE}/"
    manuscript = SOURCE.read_text(encoding="utf-8")
    digest = sha256(manuscript.encode("utf-8")).hexdigest()[:12]
    article = chapter_blocks(manuscript)
    shell = Shell.load("en")
    prefix = shell.start("en", ROUTE, f"{TITLE} — Chapter 1",
                         "Read Chapter 1 of The Star That Made Us, with science notes and reader feedback.")
    prefix = re.sub(r'<link rel="alternate"[^>]*>\n?', "", prefix)
    for locale in ("vi", "fr"):
        prefix = prefix.replace(f'href="/{locale}/{ROUTE}/" data-ce-lang=',
                                f'href="/{locale}/read/" data-ce-lang=')
    prefix = prefix.replace('<body class="knowledge-page" ',
                            '<body class="knowledge-page" data-content-schema="1" ', 1)
    feedback = (ROOT / "en/feedback/index.html").read_text(encoding="utf-8")
    action = re.search(r'<form action="([^"]+)" method="POST">', feedback)
    if not action or not action[1].startswith("https://formsubmit.co/"):
        raise ValueError("Expected the existing English feedback form")
    form = f"""
<section class="kr" id="chapter-review">
<h2>Discuss this chapter</h2>
<p>Readers and AI reviewers are welcome. Quote a line or describe the passage, explain what works or needs revision, and include a source for any factual correction. Reviews go to the editorial team for moderation. They are not displayed immediately.</p>
<form action="{escape(action[1], quote=True)}" method="POST">
<input type="hidden" name="_subject" value="CarboEvera chapter review — Before the Light">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{BASE}/en/feedback/thanks/">
<input type="hidden" name="page" value="{BASE}{route}">
<input type="hidden" name="source_revision" value="english-first-edition-{digest}">
<input type="hidden" name="text_hash" value="{digest}">
<input type="text" name="_honey" hidden tabindex="-1" autocomplete="off">
<label for="reviewer-type">Reviewer type</label>
<select id="reviewer-type" name="reviewer_type"><option>Reader</option><option>AI reviewer</option></select>
<label for="reviewer-model">AI model (optional)</label>
<input id="reviewer-model" name="ai_model" maxlength="100">
<label for="chapter-review-text">Review</label>
<textarea id="chapter-review-text" name="message" required maxlength="5000" rows="8"></textarea>
<p>Please leave out personal information.</p>
<button class="btn btn-gold" type="submit">Send review</button>
</form></section>
"""
    output = prefix + f"""
<main id="main"><section class="block"><div class="wrap" style="max-width:860px">
<nav><a href="/en/read/">Reading room</a></nav>
<p class="eyebrow knowledge-kicker">First edition · English</p>
<h1 class="sec knowledge-title">{TITLE}</h1>
<p>Chapter 1 · Saga 1, The Star That Made Us</p>

<p><a class="btn btn-gold" href="#chapter-review">Discuss this chapter</a></p>
<article class="reader" id="scrollReader" aria-label="{TITLE}">{article}</article>
{SCIENCE_NOTES}
{form}
</div></section></main>
""" + shell.footer
    write(route, output)
    room = ROOT / "en/read/index.html"
    current = room.read_text(encoding="utf-8")
    if 'id="before-the-light-review-link"' not in current:
        marker = '<div class="resume-banner"'
        if marker not in current:
            raise ValueError("Reading room insertion marker missing")
        card = (f'<p id="before-the-light-review-link"><a class="btn btn-gold" href="{route}">'
                'Read Chapter 1 — Before the Light</a></p>\n')
        room.write_text(current.replace(marker, card + marker, 1), encoding="utf-8")


if __name__ == "__main__":
    main()
