#!/usr/bin/env python3
"""Link first mention of countries / international organisations to English Wikipedia.

Rule (chốt 2026-12-17): in Wiki articles, the first occurrence of a country
or international organisation name links to its en.wikipedia.org article.
No repeated links for the same entity on a page; headings, nav, captions,
existing links and metadata are never touched.
"""
import re, sys
from pathlib import Path
from urllib.parse import quote

# canonical en.wikipedia title -> name variants (vi/en/fr)
ENTITIES = {
 # countries & civilisations
 "Vietnam": ["Việt Nam", "Vietnam", "Viêt Nam"],
 "China": ["Trung Quốc", "Trung Hoa", "China", "Chine"],
 "India": ["Ấn Độ", "India", "Inde"],
 "Ancient Greece": ["Hy Lạp cổ đại", "Ancient Greece", "Grèce antique"],
 "Greece": ["Hy Lạp", "Greece", "Grèce"],
 "Ancient Egypt": ["Ai Cập cổ đại", "Ancient Egypt", "Égypte antique"],
 "Egypt": ["Ai Cập", "Egypt", "Égypte"],
 "Babylon": ["Babylon", "Babylone"],
 "Mesopotamia": ["Lưỡng Hà", "Mesopotamia", "Mésopotamie"],
 "Ancient Rome": ["La Mã cổ đại", "Ancient Rome", "Rome antique"],
 "Japan": ["Nhật Bản", "Japan", "Japon"],
 "South Korea": ["Hàn Quốc", "South Korea", "Corée du Sud"],
 "Brazil": ["Brazil", "Brésil"],
 "France": ["Pháp", "France"],
 "United Kingdom": ["Vương quốc Anh", "United Kingdom", "Royaume-Uni"],
 "United States": ["Hoa Kỳ", "United States", "États-Unis"],
 "Russia": ["Nga", "Russia", "Russie"],
 "Germany": ["nước Đức", "Germany", "Allemagne"],
 "Italy": ["nước Ý", "Italy", "Italie"],
 "Australia": ["Australia", "Australie"],
 "Canada": ["Canada"],
 "Indonesia": ["Indonesia", "Indonésie"],
 "Philippines": ["Philippines"],
 "Thailand": ["Thái Lan", "Thailand", "Thaïlande"],
 "Chile": ["Chile", "Chili"],
 "Mexico": ["Mexico", "Mexique"],
 "Iran": ["Ba Tư", "Iran"],
 "Iraq": ["Iraq", "Irak"],
 "Turkey": ["Thổ Nhĩ Kỳ", "Turkey", "Turquie"],
 "Spain": ["Tây Ban Nha", "Spain", "Espagne"],
 "Netherlands": ["Hà Lan", "Netherlands", "Pays-Bas"],
 "New Zealand": ["New Zealand", "Nouvelle-Zélande"],
 "South Africa": ["Nam Phi", "South Africa", "Afrique du Sud"],
 "Namibia": ["Namibia", "Namibie"],
 "Argentina": ["Argentina", "Argentine"],
 # international organisations & agencies
 "NASA": ["NASA"],
 "European Space Agency": ["Cơ quan Vũ trụ châu Âu", "European Space Agency", "Agence spatiale européenne", "ESA"],
 "International Astronomical Union": ["Hiệp hội Thiên văn Quốc tế", "International Astronomical Union", "Union astronomique internationale", "IAU"],
 "UNESCO": ["UNESCO"],
 "United Nations": ["Liên Hợp Quốc", "United Nations", "Nations unies"],
 "United States Geological Survey": ["USGS"],
 "National Oceanic and Atmospheric Administration": ["NOAA"],
 "Intergovernmental Panel on Climate Change": ["IPCC"],
 "World Meteorological Organization": ["WMO"],
 "International Union of Geological Sciences": ["IUGS"],
 "International Commission on Stratigraphy": ["ICS"],
 "European Southern Observatory": ["ESO"],
 "JAXA": ["JAXA"],
 "Indian Space Research Organisation": ["ISRO"],
 "China National Space Administration": ["CNSA"],
 "Korea Astronomy and Space Science Institute": ["KASI"],
 "Chinese Academy of Sciences": ["Chinese Academy of Sciences"],
 "National Geographic Society": ["National Geographic"],
 "Library of Congress": ["Library of Congress"],
 "International Geographical Union": ["International Geographical Union"],
 "Copernicus Programme": ["chương trình Copernicus", "Copernicus Programme", "programme Copernicus"],
 "OpenStreetMap": ["OpenStreetMap"],
 "DESI": ["DESI"],
 "Atacama Large Millimeter Array": ["ALMA"],
 "LIGO": ["LIGO"],
 "CERN": ["CERN"],
 "Roscosmos": ["Roscosmos"],
 "British Geological Survey": ["British Geological Survey"],
 "Geoscience Australia": ["Geoscience Australia"],
 "Japan Agency for Marine-Earth Science and Technology": ["JAMSTEC"],
 "Geological Survey of Japan": ["Geological Survey of Japan"],
 "China Geological Survey": ["China Geological Survey"],
 "Geological Survey of India": ["Geological Survey of India"],
}

VARIANTS = sorted(
    ((v, title) for title, vs in ENTITIES.items() for v in vs),
    key=lambda x: -len(x[0]),
)
PATTERN = re.compile(
    r"(?<![\wÀ-ỹ-])(" + "|".join(re.escape(v) for v, _ in VARIANTS) + r")(?![\wÀ-ỹ-])"
)
LOOKUP = {v: t for v, t in VARIANTS}
SKIP_TAGS = {"a", "script", "style", "nav", "head", "title", "h1", "h2", "h3", "h4", "figcaption", "button", "header", "footer"}
VOID = {"br", "img", "hr", "meta", "link", "input", "source"}


def link_page(html: str) -> tuple[str, list[str]]:
    linked: list[str] = []
    seen: set[str] = set()
    # entities already linked to en.wikipedia count as done
    for m in re.finditer(r'en\.wikipedia\.org/wiki/([^"#?]+)', html):
        seen.add(m.group(1).replace("_", " "))
    parts = re.split(r"(<[^>]+>)", html)
    stack: list[str] = []
    in_body = False
    out = []
    for part in parts:
        if part.startswith("<"):
            m = re.match(r"<\s*(/?)\s*([a-zA-Z0-9]+)", part)
            if m:
                closing, tag = m.group(1), m.group(2).lower()
                if tag == "body" and not closing:
                    in_body = True
                if closing:
                    if tag in stack:
                        while stack and stack.pop() != tag:
                            pass
                elif tag not in VOID and not part.rstrip().endswith("/>"):
                    stack.append(tag)
            out.append(part)
            continue
        if not in_body or any(t in SKIP_TAGS for t in stack):
            out.append(part)
            continue

        def repl(m):
            name = m.group(1)
            title = LOOKUP[name]
            if title in seen:
                return name
            seen.add(title)
            linked.append(f"{name} -> {title}")
            url = "https://en.wikipedia.org/wiki/" + quote(title.replace(" ", "_"))
            return f'<a href="{url}" rel="noopener" target="_blank">{name}</a>'

        out.append(PATTERN.sub(repl, part))
    return "".join(out), linked


def main():
    root = Path(__file__).resolve().parent.parent
    slugs = sys.argv[1:] or ["astronomy", "cosmology", "planetary-science", "geography"]
    for lang in ("vi", "en", "fr"):
        for slug in slugs:
            p = root / f"site/{lang}/wiki/{slug}/index.html"
            if not p.exists():
                print("MISSING", p); continue
            html, linked = link_page(p.read_text(encoding="utf-8"))
            p.write_text(html, encoding="utf-8")
            print(f"{lang}/{slug}: +{len(linked)} links", "; ".join(linked))


if __name__ == "__main__":
    main()
