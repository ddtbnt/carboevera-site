"""Shared readability rendering for long Wiki concept articles.

Short paragraphs (sentence-chunked), real h2 headings with anchor ids,
a table of contents, real lists and a terminology table — instead of
one wall of <p> text. Used by reality.py and subject.py so both
articles share exactly the same presentation standard.
"""
import re
from html import escape

TOC_LABEL = {"vi": "Mục lục", "en": "Contents", "fr": "Sommaire"}
TERM_HEADERS = {
    "vi": ("Thuật ngữ", "Vai trò trong hệ thống"),
    "en": ("Term", "Role in the system"),
    "fr": ("Terme", "Rôle dans le système"),
}


def inline(text):
    text = escape(text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
                  r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def _sentences(text):
    # Split on sentence ends, keeping abbreviations like V1.1 / CE-CON-000007
    # and decimals intact (no space after their dots).
    parts = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ỹ0-9\*\[(“«])", text.strip())
    return [p for p in parts if p]


def paragraphs(text, limit=400):
    """Render markdown-ish text as short <p> chunks of whole sentences."""
    # Very long sentences break at semicolons into readable clauses.
    units = []
    for sent in _sentences(text):
        if len(sent) > 520 and "; " in sent:
            parts = sent.split("; ")
            units.extend(p + ";" for p in parts[:-1])
            units.append(parts[-1])
        else:
            units.append(sent)
    chunks, cur = [], ""
    for sent in units:
        if cur and len(cur) + 1 + len(sent) > limit:
            chunks.append(cur)
            cur = sent
        else:
            cur = f"{cur} {sent}" if cur else sent
    if cur:
        chunks.append(cur)
    return "".join(f"<p>{inline(c)}</p>" for c in chunks)


def heading(title, number, extra=""):
    return f'<h2 id="sec-{number}"{extra}>{escape(title)}</h2>'


def toc(lang, titles):
    items = "".join(
        f'<li><a href="#sec-{i}">{escape(title)}</a></li>'
        for i, title in enumerate(titles, 1))
    return (f'<nav class="ce-toc" aria-label="{escape(TOC_LABEL[lang], quote=True)}">'
            f"<p><strong>{escape(TOC_LABEL[lang])}</strong></p>"
            f'<ul class="ce-toc-list">{items}</ul></nav>')


def terminology_table(lang, text):
    """Turn 'TERM — description. TERM2 — description. Notes…' into a table.

    Segments without an em dash (closing notes) stay as short paragraphs
    after the table.
    """
    rows, notes = [], []
    for seg in _sentences(text):
        seg = seg.rstrip(".")
        if " — " in seg:
            term, desc = seg.split(" — ", 1)
            rows.append((term.strip(), desc.strip()))
        elif re.fullmatch(r"[A-Z][A-Z ]+(?:\([^)]*\))?", seg.strip()):
            m = re.fullmatch(r"([A-Z][A-Z ]+?)(?:\s*\(([^)]*)\))?", seg.strip())
            rows.append((m.group(1).strip(), m.group(2) or ""))
        elif seg:
            notes.append(seg + ".")
    if not rows:
        return paragraphs(text)
    head = "".join(f"<th>{escape(h)}</th>" for h in TERM_HEADERS[lang])
    body = "".join(
        f"<tr><th scope=\"row\">{inline(term)}</th><td>{inline(desc)}</td></tr>"
        for term, desc in rows)
    table = (f'<div class="ce-table-wrap"><table class="ce-terms">'
             f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>")
    return table + "".join(paragraphs(n) for n in notes)
