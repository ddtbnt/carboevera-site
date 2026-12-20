#!/usr/bin/env python3
"""Ensure every site footer carries a clear About item (owner request 2026-12-20).

Runs as the last content step in the Pages workflow, after all generators,
so no generator can overwrite it. Idempotent:
- Renames the legacy "About & privacy" style footer label (privacy panel was
  removed 2026-12-19) to a plain About label in VI/EN/FR.
- If a page footer has no /about/ link at all, inserts one before the
  feedback link (or at the end of the footer link row).
Only the <footer class="site"> block is touched; article content is never
modified.
"""
import pathlib
import re
import sys

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"

LABELS = {
    "vi": ("Giới thiệu", "/vi/about/"),
    "en": ("About", "/en/about/"),
    "fr": ("À propos", "/fr/about/"),
}
LEGACY = [
    ("Giới thiệu &amp; riêng tư", "Giới thiệu"),
    ("Giới thiệu & riêng tư", "Giới thiệu"),
    ("About &amp; privacy", "About"),
    ("About & privacy", "About"),
    ("À propos et confidentialité", "À propos"),
]

FOOTER_RE = re.compile(r'<footer class="site">.*?</footer>', re.S)
LANG_RE = re.compile(r'<html[^>]*\blang="([a-z]{2})"', re.I)


def lang_of(path: pathlib.Path, text: str) -> str:
    m = LANG_RE.search(text[:2000])
    if m and m.group(1).lower() in LABELS:
        return m.group(1).lower()
    parts = path.relative_to(SITE).parts
    if parts and parts[0] in LABELS:
        return parts[0]
    return "en"


def fix_footer(footer: str, lang: str) -> str:
    for old, new in LEGACY:
        footer = footer.replace(old, new)
    if "/about/" in footer:
        return footer
    label, href = LABELS[lang]
    link = f'<a href="{href}">{label}</a>'
    # Insert before the feedback link when present, keeping the " · " rhythm.
    m = re.search(r'( · )?<a href="[^"]*/feedback/">', footer)
    if m:
        return footer[: m.start()] + f" · {link}" + footer[m.start():]
    # Otherwise append to the last link row div inside the footer.
    idx = footer.rfind("</div>")
    if idx == -1:
        return footer
    return footer[:idx] + f" · {link}" + footer[idx:]


def main() -> int:
    changed = 0
    scanned = 0
    for path in sorted(SITE.rglob("*.html")):
        text = path.read_text(encoding="utf-8", errors="ignore")
        m = FOOTER_RE.search(text)
        if not m:
            continue
        scanned += 1
        lang = lang_of(path, text)
        new_footer = fix_footer(m.group(0), lang)
        if new_footer != m.group(0):
            path.write_text(text[: m.start()] + new_footer + text[m.end():],
                            encoding="utf-8")
            changed += 1
    print(f"footer-about: scanned={scanned} changed={changed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
