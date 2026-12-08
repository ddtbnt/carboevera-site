"""Render the public astronomy library without a runtime data dependency."""
from html import escape
from pathlib import Path
import re
from shutil import copyfile
from urllib.parse import quote, urlsplit

ROUTE = "/vi/adventure/kho-thien-van/"
HUB = "/vi/adventure/"
EN_ROUTE = "/en/adventure/astronomy-library/"
EN_HUB = "/adventure/"  # /en/adventure/ is a redirect to this canonical hub.
PAGES = {"en": (EN_ROUTE, EN_HUB), "vi": (ROUTE, HUB)}
ASSETS = "/adventure/astronomy-library/"
HUB_START = "<!-- ce-astronomy-library:start -->"
HUB_END = "<!-- ce-astronomy-library:end -->"
HUB_ANCHOR = '<div class="daily-banner" id="dailyBanner"></div>'
RECORD_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
TYPE = {
    "star": "Sao",
    "planet": "Hành tinh",
    "phenomenon": "Hiện tượng",
    "moon": "Vệ tinh tự nhiên",
    "dwarf-planet": "Hành tinh lùn",
    "asteroid": "Tiểu hành tinh",
    "comet": "Sao chổi",
    "interstellar-comet": "Sao chổi liên sao",
    "kuiper-belt-object": "Vật thể vành đai Kuiper",
    "trans-neptunian-object": "Vật thể ngoài Hải Vương",
    "centaur": "Thiên thể Centaur",
    "near-earth-object": "Vật thể gần Trái Đất",
    "exoplanet": "Ngoại hành tinh",
    "black-hole": "Hố đen",
    "black-hole-catalog": "Danh mục hố đen",
    "brown-dwarf": "Sao lùn nâu",
    "brown-dwarf-group": "Nhóm sao lùn nâu",
    "white-dwarf": "Sao lùn trắng",
    "white-dwarf-pair-sample": "Các hệ có sao lùn trắng",
    "tidal-disruption-event": "Sự kiện sao bị xé bởi lực thủy triều",
    "geomagnetic-storm": "Bão địa từ",
    "solar-flare": "Bùng phát Mặt Trời",
    "coronal-mass-ejection": "Phun trào vật chất vành nhật hoa (CME)",
}
SYSTEM = {
    "solar-system": "Hệ Mặt Trời",
    "outside-solar-system": "Ngoài Hệ Mặt Trời",
}
STATUS = {
    "established": "Đã xác lập",
    "reported": "Đã công bố",
    "observed": "Đã quan sát",
    "mixed-evidence": "Có cả mục đã xác nhận lẫn ứng viên",
    "confirmed": "Đã xác nhận",
    "candidate": "Ứng viên",
    "provisional": "Tạm thời",
    "unconfirmed": "Chưa xác nhận",
    "hypothesis": "Giả thuyết",
}
DATE = {
    "occurred": "Ngày xảy ra",
    "discovered": "Ngày phát hiện",
    "announced": "Ngày công bố",
    "published": "Ngày xuất bản",
    "firstObservedMonth": "Tháng quan sát đầu tiên",
}
META = {
    "designation": "Định danh khoa học",
    "officialName": "Tên chính thức",
    "parentName": "Thiên thể trung tâm",
    "discoveryYear": "Năm phát hiện",
    "orbitalPeriodDays": "Chu kỳ quỹ đạo (ngày)",
    "semiMajorAxisAU": "Bán trục lớn (AU)",
    "eccentricity": "Độ lệch tâm quỹ đạo",
    "rotationPeriodMinutes": "Chu kỳ tự quay (phút)",
    "diameterKm": "Đường kính (km)",
    "radiusKm": "Bán kính (km)",
    "sizeKm": "Kích thước (km)",
    "meanRadiusKm": "Bán kính trung bình (km)",
    "iauSatelliteNumber": "Số hiệu vệ tinh IAU",
    "jplSpkId": "Mã đối tượng JPL",
    "jplOrbitClass": "Phân lớp quỹ đạo JPL",
    "iauDesignation": "Định danh IAU",
    "constellationIAU": "Chòm sao (mã IAU)",
    "visualMagnitudeV": "Cấp sao biểu kiến V",
    "iauNameAdopted": "Tên được IAU thông qua",

}


EN_TYPE = {
    "star": "Stars", "planet": "Planets", "phenomenon": "Astronomical phenomena",
    "moon": "Moons", "dwarf-planet": "Dwarf planets", "asteroid": "Asteroids",
    "comet": "Comets", "interstellar-comet": "Interstellar comets",
    "kuiper-belt-object": "Kuiper Belt objects", "trans-neptunian-object": "Trans-Neptunian objects",
    "centaur": "Centaurs", "near-earth-object": "Near-Earth objects", "exoplanet": "Exoplanets",
    "black-hole": "Black holes", "black-hole-catalog": "Black hole catalogs",
    "brown-dwarf": "Brown dwarfs", "brown-dwarf-group": "Brown dwarf groups",
    "white-dwarf": "White dwarfs", "white-dwarf-pair-sample": "Systems with white dwarfs",
    "tidal-disruption-event": "Tidal disruption events", "geomagnetic-storm": "Geomagnetic storms",
    "solar-flare": "Solar flares", "coronal-mass-ejection": "Coronal mass ejections (CMEs)",
}
EN_SYSTEM = {"solar-system": "Solar system", "outside-solar-system": "Beyond the solar system"}
EN_STATUS = {
    "established": "Well established", "reported": "Announced", "observed": "Observed",
    "mixed-evidence": "Includes confirmed entries and candidates", "confirmed": "Confirmed",
    "candidate": "Candidate", "provisional": "Provisional", "unconfirmed": "Unconfirmed",
    "hypothesis": "Hypothesis",
}
EN_DATE = {
    "occurred": "Event date", "discovered": "Discovery date", "announced": "Announcement date",
    "published": "Publication date", "firstObservedMonth": "Month first observed",
}
EN_META = {
    "designation": "Scientific designation", "officialName": "Official name",
    "parentName": "Parent body", "discoveryYear": "Discovery year", "orbitalPeriodDays": "Orbital period (days)",
    "semiMajorAxisAU": "Semimajor axis (AU)", "eccentricity": "Orbital eccentricity",
    "rotationPeriodMinutes": "Rotation period (minutes)", "diameterKm": "Diameter (km)",
    "radiusKm": "Radius (km)", "sizeKm": "Size (km)", "meanRadiusKm": "Mean radius (km)",
    "iauSatelliteNumber": "IAU satellite number", "jplSpkId": "JPL SPK-ID",
    "jplOrbitClass": "JPL orbit class", "iauDesignation": "IAU designation",
    "constellationIAU": "Constellation (IAU code)", "visualMagnitudeV": "Apparent magnitude (V)",
    "iauNameAdopted": "IAU name approval",
}


def maps(locale):
    return (EN_TYPE, EN_SYSTEM, EN_STATUS, EN_DATE, EN_META) if locale == "en" else (TYPE, SYSTEM, STATUS, DATE, META)


def tr(locale, english, vietnamese):
    return english if locale == "en" else vietnamese


def e(value):
    return escape(str(value), quote=True)


def label(names, key):
    if key in names:
        return names[key]
    # Later catalogs can add categories without breaking browse or leaking markup.
    key = re.sub(r"([a-z])([A-Z])", r"\1 \2", str(key))
    return key.replace("-", " ").replace("_", " ")


def https(value):
    if not isinstance(value, str) or any(ch.isspace() for ch in value):
        return ""
    try:
        parts = urlsplit(value)
        return value if parts.scheme == "https" and parts.hostname and not parts.username and not parts.password else ""
    except ValueError:
        return ""


def fragment(key):
    return "#" + quote(key, safe="")


def render_options(groups, names, default):
    options = [f'<option value="">{e(default)}</option>']
    options += [f'<option value="{e(key)}">{e(label(names, key))}</option>' for key in sorted(groups, key=lambda key: label(names, key).casefold())]
    return "".join(options)


def name(records, key, locale):
    return records[key]["name"][locale]


def child_links(records, keys, locale):
    return "".join(f'<li><a href="{fragment(key)}">{e(name(records, key, locale))}</a></li>' for key in keys)


def render_record(records, sources, key, children, related_ids, locale):
    type_labels, system_labels, status_labels, date_labels, meta_labels = maps(locale)
    tag_labels = (type_labels, system_labels, status_labels)
    rec = records[key]
    names = rec["name"]
    translations = list(names.values())
    aliases = [value for value in rec.get("aliases", []) if isinstance(value, str)]
    tags = [rec["type"], rec["system"], rec["status"]]
    parent = rec.get("parentId")
    parent_text = [name(records, parent, locale)] if parent in records else []
    searchable = [key, *translations, *aliases, *parent_text, *tags, *[label(mapping, tag) for mapping, tag in zip(tag_labels, tags)]]
    chips = "".join(f"<li>{e(label(mapping, tag))}</li>" for mapping, tag in zip(tag_labels, tags))
    datum = []

    for field, value in rec.get("dates", {}).items():
        datum.append((label(date_labels, field), value))
    for field, value in rec.get("metadata", {}).items():
        if (isinstance(value, (str, int, float, bool)) and value != ""):
            datum.append((label(meta_labels, field), tr(locale, "Yes", "Có") if value is True else tr(locale, "No", "Không") if value is False else value))

    metadata = "".join(f"<dt>{e(term)}</dt><dd>{e(value)}</dd>" for term, value in datum)
    metadata = f'<dl class="ce-astro-meta">{metadata}</dl>' if metadata else ""
    # Every known provider gets an official URL; optional record URL is a more precise citation.
    refs = []
    seen = set()
    if ref := https(rec.get("sourceUrl")):
        refs.append((ref, tr(locale, "Original record", "Hồ sơ nguồn của mục này")))
        seen.add(ref)
    for source_id in rec.get("sourceIds", []):
        source = sources.get(source_id, {})
        if (ref := https(source.get("url"))) and ref not in seen:
            refs.append((ref, source.get("publisher") or tr(locale, "Reference", "Nguồn đối chiếu")))
            seen.add(ref)
    source_list = "".join(f'<li><a href="{e(ref)}">{e(title)}</a></li>' for ref, title in refs)
    source_list = f'<p class="ce-astro-label">{tr(locale, "Sources", "Nguồn kiểm chứng")}</p><ul>{source_list}</ul>' if source_list else ""

    related = ""
    if parent in records:
        related += f'<p class="ce-astro-parent">{tr(locale, "Orbits", "Quay quanh")}: <a href="{fragment(parent)}">{e(name(records, parent, locale))}</a></p>'
    if children:
        heading = f'{tr(locale, "Related entries", "Mục liên quan")} ({len(children)})'
        related += f'<details class="ce-astro-related"><summary>{heading}</summary><ul>{child_links(records, children, locale)}</ul></details>'
    edge_names = {
        "observed-with": ("Observed with", "Quan sát cùng"),
        "often-confused-with": ("Often confused with", "Dễ nhầm với"),
        "related-phenomenon": ("Related phenomenon", "Hiện tượng liên quan"),
    }
    if related_ids:
        paths = [f'<li>{e(tr(locale, *edge_names[kind]))}: <a href="{fragment(target)}">{e(name(records, target, locale))}</a></li>'
                 for kind, target in related_ids]
        related += '<ul class="ce-astro-related">' + "".join(paths) + "</ul>"
    claim_labels = {
        "catalogued": ("Catalog entry", "Có trong danh mục"),
        "observed": ("Observed", "Đã quan sát"),
        "inferred": ("Inferred from evidence", "Suy từ bằng chứng"),
        "candidate": ("Candidate", "Ứng viên"),
        "hypothesis": ("Hypothesis", "Giả thuyết"),
    }
    claims = []
    for claim in rec.get("claims", []):
        citations = " · ".join(f'<a href="{e(https(sources[sid]["url"]))}">{e(sources[sid]["publisher"])}</a>'
                               for sid in claim["sourceIds"])
        claims.append(f'<li><strong>{e(tr(locale, *claim_labels[claim["state"]]))}:</strong> {e(claim["text"][locale])} {citations}</li>')
    evidence = '<ul class="ce-astro-claims">' + "".join(claims) + "</ul>" if claims else ""
    other = list(dict.fromkeys(v for v in [names.get("en"), *aliases] if isinstance(v, str) and v != name(records, key, locale)))
    alias_text = f'<p class="ce-astro-aliases">{tr(locale, "Also known as", "Cũng gọi là")}: {e(", ".join(other))}</p>' if other else ""

    return f"""
      <article class="ce-astro-card" id="{e(key)}" data-astro-record
          data-type="{e(rec["type"])}" data-system="{e(rec["system"])}" data-status="{e(rec["status"])}"
          data-search="{e(" ".join(str(v) for v in searchable if v))}">
        <ul class="ce-astro-tags" aria-label="{tr(locale, "Classification", "Phân loại")}">{chips}</ul>
        <h3><a href="{fragment(key)}">{e(name(records, key, locale))}</a></h3>
        {alias_text}
        <p>{e(rec["fact"][locale])}</p>
        {related}
        <details class="ce-astro-evidence">
          <summary>{tr(locale, "Data &amp; sources", "Dữ liệu &amp; nguồn")}</summary>
          {evidence}{metadata}{source_list or tr(locale, '<p>No direct citation is available for this entry.</p>', '<p>Chưa có liên kết nguồn trực tiếp.</p>')}
        </details>
      </article>"""


def extra_link(site, route, title):
    return f'<a href="{route}">{e(title)}</a>' if (site / route.strip("/") / "index.html").is_file() else ""


def complete(records, locale):
    return bool(records) and all(
        isinstance(rec.get(field, {}).get(locale), str) and rec[field][locale].strip()
        for rec in records.values()
        for field in ("name", "fact")
    )


def render_library(site, data, locale=None, companion=True):
    locale = locale or data.get("defaultLocale", "vi")
    route, hub = PAGES[locale]
    english = locale == "en"
    type_labels, system_labels, status_labels, _, _ = maps(locale)
    t = lambda us, vi: tr(locale, us, vi)
    records = data["records"]
    sources = data["sources"]
    if not complete(records, locale):
        raise ValueError(f"Astronomy catalog requires a nonblank {locale} name and fact for every entry")
    types = {}
    children = {}
    related = {}
    for edge in data.get("relations", []):
        relation, left, right = edge["kind"], edge["from"], edge["to"]
        related.setdefault(left, []).append((relation, right))
        if relation != "observed-with":
            related.setdefault(right, []).append((relation, left))
    for key, rec in records.items():
        if not RECORD_ID.fullmatch(key):
            raise ValueError(f"Unsafe astronomy record ID: {key!r}")
        kind = rec["type"]
        if not RECORD_ID.fullmatch(kind):
            raise ValueError(f"Unsafe astronomy type: {kind!r}")
        types.setdefault(kind, []).append(key)
        if parent := rec.get("parentId"):
            children.setdefault(parent, []).append(key)
    sort_keys = lambda keys: sorted(keys, key=lambda key: (name(records, key, locale).casefold(), key))
    chapter_order = sorted(types, key=lambda key: label(type_labels, key).casefold())
    group_prefix, heading_prefix = ("type-", "heading-") if english else ("loai-", "tieu-de-")
    contents = "".join(
        f'<li><a href="#{group_prefix}{e(kind)}">{e(label(type_labels, kind))} <span>({len(types[kind])})</span></a></li>'
        for kind in chapter_order
    )
    groups = []
    for kind in chapter_order:
        cards = "".join(render_record(records, sources, key, sort_keys(children.get(key, [])), related.get(key, []), locale) for key in sort_keys(types[kind]))
        groups.append(f"""
    <section class="ce-astro-group" id="{group_prefix}{e(kind)}" data-astro-group aria-labelledby="{heading_prefix}{e(kind)}">
      <h2 id="{heading_prefix}{e(kind)}">{e(label(type_labels, kind))}</h2>
      <div class="ce-astro-grid">{cards}
      </div>
    </section>""")
    nav = " ".join(filter(None, [
        extra_link(site, t("/en/learn/", "/vi/learn/"), t("Learn with Carbo", "Học cùng Carbo")),
        extra_link(site, t("/adventure/games/stardust-flap/", "/vi/adventure/games/stardust-flap/"), t("Play Stardust Flap", "Chơi Cú nhảy bụi sao")),
    ]))
    systems = {rec["system"] for rec in records.values()}
    statuses = {rec["status"] for rec in records.values()}
    title = t("Astronomy Library", "Kho thiên văn")
    description = t("Explore worlds, stars, and events in space. Read a quick explanation, check the data, and go straight to the scientific sources.",
                    "Khám phá các thiên thể và hiện tượng thiên văn. Đọc nhanh, tra cứu dữ liệu, và mở nguồn khoa học cho từng mục.")
    intro = t("Start with a quick read, then open <strong>Data &amp; sources</strong> to see where the information comes from. Our games sometimes simplify sizes, distances, and timing.",
              "Đi từ một điều thú vị đến bằng chứng: <strong>Đọc nhanh → Dữ liệu &amp; nguồn</strong>. Trong trò chơi, kích thước và thời gian có thể được đơn giản hóa.")
    learn_play = f'<nav class="ce-astro-nav" aria-label="{t("Learn and play", "Học và chơi")}">{nav}</nav>' if nav else ""
    alt = ""
    language_link = ""
    if companion:
        alt = "\n  ".join(
            f'<link rel="alternate" hreflang="{lang}" href="https://carboevera.com{lang_route}">'
            for lang, lang_route in (("en", EN_ROUTE), ("vi", ROUTE), ("x-default", EN_ROUTE))
        )
        alt = "\n  " + alt
        language_link = t(f'<a href="{ROUTE}" lang="vi" hreflang="vi">Tiếng Việt</a>',
                          f'<a href="{EN_ROUTE}" lang="en" hreflang="en">English</a>')
    return f"""<!doctype html>
<html lang="{locale}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | CarboEvera</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="https://carboevera.com{route}">{alt}
  <link rel="stylesheet" href="/reader.css">
  <link rel="stylesheet" href="{ASSETS}library.v1.css">
  <script src="/reader.js" defer></script>
  <script src="{ASSETS}library.v1.js" defer></script>
</head>
<body class="ce-astro-library" data-content-schema="1">
  <a class="skip-link" href="#main">{t("Skip to content", "Bỏ qua, đến phần nội dung")}</a>
  <header class="ce-astro-top">
    <nav aria-label="{t("Main navigation", "Điều hướng")}" class="ce-astro-wrap ce-astro-nav">
      <a href="{t("/en/", "/vi/")}">CarboEvera</a> <a href="{hub}">{t("Play &amp; Discover", "Chơi &amp; Khám phá")}</a>
      {language_link}
    </nav>
  </header>
  <main class="ce-astro-wrap" id="main">
    <h1>{title}</h1>
    <p>{intro}</p>
    {learn_play}
    <section class="ce-astro-tools" data-astro-tools aria-label="{t("Search the astronomy library", "Tìm trong kho thiên văn")}" hidden>
      <label>{t("Search by name or designation", "Tra cứu tên hoặc định danh")} <input type="search" placeholder="{t("Try: Jupiter, Europa, 2025 MN45", "Ví dụ: Sao Mộc, Jupiter, 2025 MN45")}" data-astro-search></label>
      <label>{t("Type", "Loại")} <select data-astro-filter="type">{render_options(types, type_labels, t("All types", "Mọi loại"))}</select></label>
      <label>{t("Location", "Phạm vi")} <select data-astro-filter="system">{render_options(systems, system_labels, t("All locations", "Mọi phạm vi"))}</select></label>
      <label>{t("Evidence status", "Mức bằng chứng")} <select data-astro-filter="status">{render_options(statuses, status_labels, t("All statuses", "Mọi mức"))}</select></label>
      <button type="button" data-astro-clear>{t("Clear filters", "Xóa bộ lọc")}</button>
    </section>
    <p role="status" data-astro-count>{len(records)} {t("entries in the library", "mục trong kho")}</p>
    <nav aria-label="{t("Browse by category", "Đến nhóm thiên văn")}" data-astro-contents>
      <ul class="ce-astro-contents">{contents}</ul>
    </nav>
    <p data-astro-empty hidden>{t("No entries match. Try a different name or clear a filter.", "Không tìm thấy mục phù hợp. Thử tên khác hoặc xóa bớt bộ lọc.")}</p>
    {"".join(groups)}
  </main>
  <footer class="ce-astro-wrap ce-astro-foot">
    <a href="{hub}">{t("Back to Play &amp; Discover", "Về Chơi &amp; Khám phá")}</a> · <a href="#main">{t("Back to top", "Lên đầu kho")}</a>
  </footer>
</body>
</html>
"""


def publish_library(root: Path, data: dict):
    """Publish generated library pages, shared assets, and reciprocal hub entry links."""
    site = root / "site"
    primary = data.get("defaultLocale", "vi")
    records = data["records"]
    if primary not in PAGES or not complete(records, primary):
        raise ValueError(f"Astronomy catalog requires a nonblank {primary} name and fact for every entry")
    locales = [primary] + [locale for locale in PAGES if locale != primary and complete(records, locale)]
    outputs = {}
    for locale in locales:
        route, hub_route = PAGES[locale]
        hub = site / hub_route.strip("/") / "index.html"
        hub_html = hub.read_text(encoding="utf-8")
        if hub_html.count(HUB_ANCHOR) != 1:
            raise ValueError(f"Cannot locate astronomy entry anchor in the {locale} game hub")
        hub_base = re.sub(r"\n?" + re.escape(HUB_START) + r".*?" + re.escape(HUB_END) + r"\n?", "", hub_html, flags=re.S)
        if locale == "en":
            hub_card = f'<p class="sub desc"><a href="{route}">Explore the Astronomy Library</a> for quick reads, data, and sources on objects and events in space.</p>'
        else:
            hub_card = f'<p class="sub desc"><a href="{route}">Mở Kho thiên văn</a> để đọc về thiên thể, hiện tượng và nguồn khoa học.</p>'
        hub_card = f"{HUB_START}\n{hub_card}\n{HUB_END}\n"
        target = site / route.strip("/") / "index.html"
        outputs[locale] = (
            target, render_library(site, data, locale, len(locales) > 1),
            hub, hub_base.replace(HUB_ANCHOR, HUB_ANCHOR + "\n" + hub_card, 1),
        )
    assets = site / ASSETS.strip("/")
    assets.mkdir(parents=True, exist_ok=True)
    for file in ("library.v1.css", "library.v1.js"):
        copyfile(root / "publishing" / "astronomy-library" / file, assets / file)
    for target, page, hub, hub_html in outputs.values():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page, encoding="utf-8")
        hub.write_text(hub_html, encoding="utf-8")
    return outputs[primary][0]
