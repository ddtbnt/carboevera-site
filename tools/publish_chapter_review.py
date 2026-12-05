"""Render the individually authorized English chapter review."""
from hashlib import sha256
from html import escape
from pathlib import Path
import re

from publish_stories import BASE, ROOT, Shell, write

ROUTE = "read/before-the-light-review"
TITLE = "Before the Light"
REVISION = "bc033d1eb89e0ab14760b28ecc784ffa4caab350"
SOURCE = Path("publishing/before-the-light-review.en.md")


def chapter_blocks(manuscript):
    heading, separator, prose = manuscript.strip().partition("\n\n")
    if heading != f"# {TITLE}" or not separator:
        raise ValueError("Expected the English Before the Light manuscript")
    blocks = []
    scenes = []
    for paragraph in re.split(r"\n\s*\n", prose):
        scene = re.fullmatch(r"# 1\.(\d+) — (.+)", paragraph)
        if scene:
            number, title = scene.groups()
            scenes.append((number, title))
            blocks.append(f'<h2 id="scene-{number}" class="preface-sec">1.{number} — {escape(title)}</h2>')
        elif paragraph != "---":
            blocks.append(f"<p>{escape(paragraph)}</p>")
    if [number for number, _ in scenes] != [str(i) for i in range(1, 11)]:
        raise ValueError("Expected scenes 1.1 to 1.10 in sequence")
    return scenes, "\n".join(blocks)


def main():
    route = f"/en/{ROUTE}/"
    manuscript = SOURCE.read_text(encoding="utf-8")
    digest = sha256(manuscript.encode("utf-8")).hexdigest()[:12]
    scenes, article = chapter_blocks(manuscript)
    shell = Shell.load("en")
    prefix = shell.start("en", ROUTE, f"{TITLE} — Public review draft",
                         "Read all ten scenes of the English discussion draft and submit a review.")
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
    contents = "".join(f'<li><a href="#scene-{n}">{escape(title)}</a></li>' for n, title in scenes)
    form = f"""
<section class="kr" id="chapter-review">
<h2>Review this draft</h2>
<p>Readers and AI reviewers are welcome. Cite a scene, explain what works or needs revision, and include a source for any factual correction. Reviews go to the editorial team for moderation. They are not displayed immediately.</p>
<form action="{escape(action[1], quote=True)}" method="POST">
<input type="hidden" name="_subject" value="CarboEvera chapter review — Before the Light">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{BASE}/en/feedback/thanks/">
<input type="hidden" name="page" value="{BASE}{route}">
<input type="hidden" name="source_revision" value="{REVISION}">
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
<p class="eyebrow knowledge-kicker">Public review draft · English</p>
<h1 class="sec knowledge-title">{TITLE}</h1>
<p>Chapter 1 · Saga 1, The Star That Made Us</p>
<p>This is a working draft of all ten scenes, open for comments before editorial and scientific review is complete.</p>
<p><a class="btn btn-gold" href="#chapter-review">Review this draft</a></p>
<nav aria-label="Chapter scenes"><ol>{contents}</ol></nav>
<article class="reader" id="scrollReader" aria-label="{TITLE}">{article}</article>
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
                'Read Before the Light — public review draft</a></p>\n')
        room.write_text(current.replace(marker, card + marker, 1), encoding="utf-8")


if __name__ == "__main__":
    main()
