#!/usr/bin/env python3
"""Biology restructure: Biology Learning + Tree of Life Explorer.

Data lives in publishing/biology/{chapters,taxonomy,phylogeny}.json.
Existing topic pages (347 x vi/en/fr) keep URL and content untouched.
Generated pages reuse the current Biology page shell (header/footer/theme)
and only replace <main> plus title/meta/canonical/hreflang.
Idempotent: rerunning regenerates the same pages.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DATA = ROOT / "publishing" / "biology"
LANGS = ("vi", "en", "fr")
E = lambda s: html.escape(str(s), quote=True)

UI = {
 "vi": dict(home="Sinh học", learn="Học", learning="Biology Learning — Học tập Sinh học",
  learning_s="Học Sinh học theo 18 chương, 4 nhóm kiến thức và cấp độ L0–L5.",
  tree="Tree of Life Explorer — Khám phá Cây Sự sống",
  tree_s="Khám phá đa dạng sinh học, phân loại và quan hệ tiến hóa: Bacteria, Archaea, Eukaryota.",
  enter="Vào không gian này", chapters="chương", topics="chủ đề", levels="Cấp độ",
  home_lead="Sinh học là khoa học về sự sống. CarboEvera tổ chức Biology thành hai không gian: học kiến thức theo chương trình, và khám phá sự sống theo phân loại cùng lịch sử tiến hóa. Hai không gian liên kết với nhau nhưng không dùng chung một cây điều hướng.",
  role="Vì sao học Sinh học?", role_p="Hiểu sự sống giúp ta hiểu cơ thể mình, thức ăn, bệnh tật, hệ sinh thái và vị trí của con người trong lịch sử 4,54 tỷ năm của Trái Đất.",
  diversity="Đa dạng và tiến hóa", diversity_p="Mọi sinh vật hiện còn đều có quan hệ họ hàng ở một độ sâu nào đó. Cây Sự sống giúp đọc quan hệ đó bằng bằng chứng, đồng thời ghi rõ chỗ nào khoa học chưa chắc chắn.",
  overview="Tổng quan Biology Learning", library="Thư viện 18 chương", search_ch="Tìm chương hoặc chủ đề…",
  all_groups="Mọi nhóm", all_levels="Mọi cấp độ", no_result="Không tìm thấy kết quả. Thử từ khóa khác hoặc bỏ bộ lọc.",
  group="Nhóm", objectives="Mục tiêu học tập", objectives_p="Nắm ý chính của chương, gọi tên đúng các khái niệm cốt lõi, và nối chương này với các chủ đề bên dưới theo thứ tự gợi ý.",
  topic_list="Chủ đề trong chương", prev="Chương trước", next="Chương sau", related_tree="Khám phá liên quan trong Cây Sự sống",
  pathways="Lộ trình gợi ý", path1="Nền tảng: BIO01 → BIO02 → BIO03 → BIO04", path2="Sự sống quanh ta: BIO07 → BIO08 → BIO09 → BIO10 → BIO12", path3="Con người và tương lai: BIO11 → BIO14 → BIO15 → BIO18",
  level_names=["Mầm non","Tiểu học","Trung học cơ sở","Trung học phổ thông","Đại học","Nghiên cứu chuyên sâu"],
  tree_lead="Ba lối vào điều hướng — Bacteria, Archaea, Eukaryota — không phải tuyên bố ba nhánh chị em ngang hàng. Bằng chứng hiện nay cho thấy Eukaryota có quan hệ tiến hóa sâu với dòng dõi Archaea; trong mô hình hai miền, sinh vật nhân thực xuất hiện từ một nhánh có nguồn gốc archaeal.",
  search_taxon="Tìm tên khoa học, tên phổ thông hoặc tên đồng nghĩa…", major_groups="Các nhóm lớn",
  status="Trạng thái khoa học", rank="Cấp bậc", synonyms="Tên đồng nghĩa / tên cũ", parent="Nhóm cha", children="Nhóm con",
  sources="Nguồn và phiên bản dữ liệu", source_note="ID nguồn từng taxon chưa verify; trạng thái provisional/disputed/unresolved nghĩa là vị trí chưa chốt, không phải kết luận chắc chắn.",
  tree_diagram="Sơ đồ cây (hiển thị)", zoom_in="Phóng to", zoom_out="Thu nhỏ", reset="Đặt lại",
  polytomy="Nhiều nhánh từ một nút trong sơ đồ hiển thị = thứ tự chưa giải quyết, không phải phân tách đồng thời. Độ dài nhánh và giá trị hỗ trợ chưa có vì chưa ghim cây nguồn có phiên bản.",
  back_biology="← Biology", back_tree="← Cây Sự sống", back_library="← Thư viện 18 chương",
  species_note="Trang loài mẫu: chỉ hiển thị dữ liệu đã có trong registry; phân bố, hình thái chi tiết và ảnh có giấy phép sẽ bổ sung khi có nguồn kiểm chứng.",
  taxonomy_vs_phylogeny="Phân loại (taxonomy), cây phát sinh chủng loại (phylogeny) và cây điều hướng website là ba cấu trúc khác nhau; trang này không suy ra quan hệ tổ tiên từ thứ tự thẻ.",
  representative="Đại diện / ghi chú", open_taxon="Mở trang nhóm", common="Tên phổ thông"),
 "en": dict(home="Biology", learn="Learn", learning="Biology Learning",
  learning_s="Learn biology through 18 chapters, 4 knowledge groups and levels L0–L5.",
  tree="Tree of Life Explorer",
  tree_s="Explore biodiversity, classification and evolutionary relationships: Bacteria, Archaea, Eukaryota.",
  enter="Enter this space", chapters="chapters", topics="topics", levels="Levels",
  home_lead="Biology is the science of life. CarboEvera organises Biology into two spaces: learning knowledge by curriculum, and exploring life by classification and evolutionary history. The two spaces link to each other but do not share one navigation tree.",
  role="Why learn biology?", role_p="Understanding life helps us understand our bodies, food, disease, ecosystems and humanity's place in Earth's 4.54-billion-year history.",
  diversity="Diversity and evolution", diversity_p="All living organisms are related at some depth. The Tree of Life reads those relationships from evidence, while marking clearly where science is still uncertain.",
  overview="Biology Learning overview", library="Library of 18 chapters", search_ch="Search chapters or topics…",
  all_groups="All groups", all_levels="All levels", no_result="No results. Try another keyword or clear the filters.",
  group="Group", objectives="Learning objectives", objectives_p="Grasp the chapter's main ideas, name its core concepts correctly, and connect it with the topics below in the suggested order.",
  topic_list="Topics in this chapter", prev="Previous chapter", next="Next chapter", related_tree="Related exploration in the Tree of Life",
  pathways="Suggested pathways", path1="Foundations: BIO01 → BIO02 → BIO03 → BIO04", path2="Life around us: BIO07 → BIO08 → BIO09 → BIO10 → BIO12", path3="Humans and the future: BIO11 → BIO14 → BIO15 → BIO18",
  level_names=["Early childhood","Primary school","Lower secondary","Upper secondary","University","Advanced research"],
  tree_lead="The three navigation entries — Bacteria, Archaea, Eukaryota — are not a claim of three equal sister branches. Current evidence shows Eukaryota is deeply related to archaeal lineages; in two-domain models, eukaryotes emerge from an archaeal-derived branch.",
  search_taxon="Search scientific, common or synonym names…", major_groups="Major groups",
  status="Scientific status", rank="Rank", synonyms="Synonyms / former names", parent="Parent group", children="Child groups",
  sources="Sources and data version", source_note="Per-taxon source IDs are not yet verified; provisional/disputed/unresolved means placement is not settled, not a firm conclusion.",
  tree_diagram="Tree diagram (display)", zoom_in="Zoom in", zoom_out="Zoom out", reset="Reset",
  polytomy="Several branches from one node in the display diagram means unresolved order, not simultaneous divergence. Branch lengths and support values are absent until a versioned source tree is pinned.",
  back_biology="← Biology", back_tree="← Tree of Life", back_library="← Library of 18 chapters",
  species_note="Sample species page: only registry data is shown; distribution, detailed morphology and licensed images will be added when verified sources are available.",
  taxonomy_vs_phylogeny="Taxonomy, phylogenetic trees and website navigation are three different structures; this page does not infer ancestry from card order.",
  representative="Representatives / note", open_taxon="Open group page", common="Common name"),
 "fr": dict(home="Biologie", learn="Apprendre", learning="Biology Learning — Apprendre la biologie",
  learning_s="Apprendre la biologie en 18 chapitres, 4 groupes de connaissances et niveaux L0–L5.",
  tree="Tree of Life Explorer — Explorer l'Arbre du Vivant",
  tree_s="Explorer la biodiversité, la classification et les relations évolutives : Bacteria, Archaea, Eukaryota.",
  enter="Entrer dans cet espace", chapters="chapitres", topics="sujets", levels="Niveaux",
  home_lead="La biologie est la science du vivant. CarboEvera organise la Biologie en deux espaces : apprendre les connaissances par programme, et explorer le vivant par classification et histoire évolutive. Les deux espaces sont reliés sans partager un même arbre de navigation.",
  role="Pourquoi apprendre la biologie ?", role_p="Comprendre le vivant aide à comprendre notre corps, l'alimentation, les maladies, les écosystèmes et la place de l'humanité dans les 4,54 milliards d'années d'histoire de la Terre.",
  diversity="Diversité et évolution", diversity_p="Tous les organismes vivants sont apparentés à une certaine profondeur. L'Arbre du Vivant lit ces relations à partir des preuves, en marquant clairement les incertitudes.",
  overview="Présentation de Biology Learning", library="Bibliothèque des 18 chapitres", search_ch="Rechercher un chapitre ou un sujet…",
  all_groups="Tous les groupes", all_levels="Tous les niveaux", no_result="Aucun résultat. Essayez un autre mot-clé ou retirez les filtres.",
  group="Groupe", objectives="Objectifs d'apprentissage", objectives_p="Saisir les idées principales du chapitre, nommer correctement ses concepts centraux et le relier aux sujets ci-dessous dans l'ordre suggéré.",
  topic_list="Sujets du chapitre", prev="Chapitre précédent", next="Chapitre suivant", related_tree="Exploration liée dans l'Arbre du Vivant",
  pathways="Parcours suggérés", path1="Fondements : BIO01 → BIO02 → BIO03 → BIO04", path2="Le vivant autour de nous : BIO07 → BIO08 → BIO09 → BIO10 → BIO12", path3="Humains et avenir : BIO11 → BIO14 → BIO15 → BIO18",
  level_names=["Petite enfance","École primaire","Collège","Lycée","Université","Recherche avancée"],
  tree_lead="Les trois entrées de navigation — Bacteria, Archaea, Eukaryota — ne prétendent pas être trois branches sœurs égales. Les preuves actuelles montrent qu'Eukaryota est profondément apparenté aux lignées d'archées ; dans les modèles à deux domaines, les eucaryotes émergent d'une branche d'origine archéenne.",
  search_taxon="Rechercher un nom scientifique, commun ou synonyme…", major_groups="Grands groupes",
  status="Statut scientifique", rank="Rang", synonyms="Synonymes / anciens noms", parent="Groupe parent", children="Groupes enfants",
  sources="Sources et version des données", source_note="Les identifiants source par taxon ne sont pas encore vérifiés ; provisional/disputed/unresolved signifie que la position n'est pas arrêtée, pas une conclusion ferme.",
  tree_diagram="Schéma de l'arbre (affichage)", zoom_in="Zoomer", zoom_out="Dézoomer", reset="Réinitialiser",
  polytomy="Plusieurs branches depuis un nœud du schéma signifie un ordre non résolu, pas une divergence simultanée. Longueurs de branches et valeurs de soutien sont absentes tant qu'un arbre source versionné n'est pas épinglé.",
  back_biology="← Biologie", back_tree="← Arbre du Vivant", back_library="← Bibliothèque des 18 chapitres",
  species_note="Page d'espèce exemple : seules les données du registre sont affichées ; répartition, morphologie détaillée et images sous licence seront ajoutées avec des sources vérifiées.",
  taxonomy_vs_phylogeny="Taxonomie, arbre phylogénétique et navigation du site sont trois structures différentes ; cette page ne déduit pas l'ascendance de l'ordre des cartes.",
  representative="Représentants / note", open_taxon="Ouvrir la page du groupe", common="Nom commun"),
}

CSS = """<style id="ce-biology-css">
.ce-bio{max-width:1180px;margin:0 auto;padding:28px 20px 64px;color:var(--text,#142033)}
.ce-bio a{color:inherit}.ce-bio .crumb{font-size:13px;color:var(--muted,#68758a);margin-bottom:14px}
.ce-bio .crumb a{text-decoration:none}.ce-bio .crumb a:hover{text-decoration:underline}
.ce-bio h1{font-size:clamp(34px,5vw,56px);line-height:1.05;margin:8px 0 12px;letter-spacing:-.03em}
.ce-bio h2{font-size:clamp(22px,3vw,30px);margin:34px 0 12px;letter-spacing:-.02em}
.ce-bio .lead{font-size:17px;line-height:1.65;color:var(--muted,#536176);max-width:780px}
.ce-bio .eyebrow{font-size:11px;letter-spacing:.18em;font-weight:800;text-transform:uppercase;color:#16a34a}
.ce-bio .grid2{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:26px 0}
.ce-bio .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:22px 0}
.ce-bio .grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:22px 0}
.ce-bio .card{background:var(--card,#fff);border:1px solid var(--line,#e5eaf1);border-radius:18px;padding:22px;box-shadow:0 10px 30px rgba(24,43,74,.05)}
.ce-bio .card h3{margin:6px 0 8px;font-size:20px}.ce-bio .card p{color:var(--muted,#5f6d81);line-height:1.6;margin:0 0 14px}
.ce-bio .cta{display:inline-block;background:#16a34a;color:#fff!important;padding:11px 16px;border-radius:11px;font-weight:750;text-decoration:none}
.ce-bio .cta.blue{background:#2864dc}.ce-bio .meta{display:flex;gap:18px;flex-wrap:wrap;color:var(--muted,#68758a);font-size:13px;margin:12px 0}
.ce-bio .meta strong{display:block;font-size:20px;color:var(--text,#142033)}
.ce-bio .toolbar{display:flex;gap:10px;flex-wrap:wrap;margin:20px 0}.ce-bio .toolbar input,.ce-bio .toolbar select{padding:11px 13px;border:1px solid var(--line,#dbe3ee);border-radius:11px;background:var(--card,#fff);color:var(--text,#142033);font:inherit}
.ce-bio .toolbar input{flex:1;min-width:220px}
.ce-bio .chips{display:flex;gap:7px;flex-wrap:wrap}.ce-bio .chip{font-size:11px;font-weight:700;border:1px solid var(--line,#e5eaf1);border-radius:999px;padding:4px 9px;color:var(--muted,#536176)}
.ce-bio .code{font-size:11px;font-weight:800;letter-spacing:.12em;color:#16a34a}
.ce-bio details.topics{margin-top:12px}.ce-bio details.topics summary{cursor:pointer;font-weight:700}
.ce-bio .topic-list{columns:2;column-gap:28px;margin:12px 0;padding-left:18px}.ce-bio .topic-list li{break-inside:avoid;margin:5px 0}
.ce-bio .note{border:1px solid var(--line,#dcece6);background:color-mix(in srgb,#16a34a 7%,var(--card,#fff));border-radius:14px;padding:16px 18px;line-height:1.65;margin:20px 0}
.ce-bio .status{display:inline-block;font-size:11px;font-weight:800;border-radius:999px;padding:4px 10px;background:#fff5d9;color:#946000;border:1px solid #ecd28a}
.ce-bio .status.accepted{background:#e8f7ef;color:#087a45;border-color:#a9dec2}
.ce-bio .status.disputed,.ce-bio .status.unresolved{background:#fdecec;color:#c62828;border-color:#f2b5b9}
.ce-bio .kv{display:grid;grid-template-columns:190px 1fr;gap:8px 16px;margin:16px 0}.ce-bio .kv dt{font-weight:750;color:var(--muted,#68758a)}.ce-bio .kv dd{margin:0}
.ce-bio .tree-wrap{overflow:auto;border:1px solid var(--line,#e5eaf1);border-radius:16px;background:var(--card,#fff);padding:10px}
.ce-bio .tree-tools{display:flex;gap:8px;margin:10px 0}.ce-bio .tree-tools button{padding:8px 12px;border-radius:9px;border:1px solid var(--line,#dbe3ee);background:var(--card,#fff);color:var(--text,#142033);cursor:pointer;font:inherit}
.ce-bio .prevnext{display:flex;justify-content:space-between;gap:14px;margin-top:34px;flex-wrap:wrap}
.ce-bio .search-results{margin:8px 0 18px}.ce-bio .search-results li{margin:6px 0}
@media(max-width:900px){.ce-bio .grid4{grid-template-columns:1fr 1fr}.ce-bio .grid3{grid-template-columns:1fr}}
@media(max-width:640px){.ce-bio{padding:20px 14px 48px}.ce-bio .grid2,.ce-bio .grid4{grid-template-columns:1fr}.ce-bio .topic-list{columns:1}.ce-bio .kv{grid-template-columns:1fr}}
</style>"""

CHAPTERS = json.loads((DATA / "chapters.json").read_text(encoding="utf-8"))
TAXONOMY = json.loads((DATA / "taxonomy.json").read_text(encoding="utf-8"))
PHYLOGENY = json.loads((DATA / "phylogeny.json").read_text(encoding="utf-8"))
TAXA = TAXONOMY["taxa"]
DOMAINS = {d["slug"]: d for d in TAXONOMY["domains"]}
BY_SLUG = {(t["domain"], t["slug"]): t for t in TAXA}

def topics(lang, prefixes):
    base = SITE / lang / "learn" / "biology"
    out = []
    for d in sorted(p.name for p in base.iterdir() if p.is_dir() and p.name[:2] in prefixes):
        s = (base / d / "index.html").read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"<title>(.*?)</title>", s, re.S)
        title = html.unescape(m.group(1)).split(" | ")[0].strip() if m else d
        out.append((d, title))
    return out

def taxon_path(t):
    """URL path segments under tree-of-life/ following parent chain."""
    parts = [t["slug"]]
    cur = t
    seen = set()
    while cur["parent_slug"] not in DOMAINS and cur["parent_slug"] not in seen:
        seen.add(cur["parent_slug"])
        cur = BY_SLUG[(cur["domain"], cur["parent_slug"])]
        parts.append(cur["slug"])
    parts.append(t["domain"])
    return "/".join(reversed(parts))

def taxon_url(lang, t):
    return f"/{lang}/learn/biology/tree-of-life/{taxon_path(t)}/"

def desc(t, lang):
    d = t.get("description") or {}
    if d.get(lang):
        return d[lang]
    name = t["scientific_name"]
    return {
        "vi": f"{name} là một nhóm trong hệ thống điều hướng {DOMAINS[t['domain']]['scientific_name']}. Mô tả chi tiết, đặc điểm nhận diện và đại diện tiêu biểu sẽ bổ sung khi đối chiếu xong nguồn phân loại; trạng thái hiện tại: {t['confidence_status']}.",
        "en": f"{name} is a group in the {DOMAINS[t['domain']]['scientific_name']} navigation system. Detailed description, identifying traits and representative taxa will be added after source cross-checking; current status: {t['confidence_status']}.",
        "fr": f"{name} est un groupe du système de navigation {DOMAINS[t['domain']]['scientific_name']}. Description détaillée, caractères et représentants seront ajoutés après vérification des sources ; statut actuel : {t['confidence_status']}.",
    }[lang]

def shell(lang):
    return (SITE / lang / "learn" / "biology" / "index.html").read_text(encoding="utf-8")

def render(lang, route, title, description, main_html):
    """route like 'learn/biology/learning/' (no lang prefix)."""
    page = shell(lang)
    url = f"https://carboevera.com/{lang}/{route}"
    page = re.sub(r"<title>.*?</title>", f"<title>{E(title)} | CarboEvera</title>", page, count=1, flags=re.S)
    page = re.sub(r'<meta name="description" content="[^"]*">',
                  f'<meta name="description" content="{E(description)}">', page, count=1)
    page = re.sub(r'<link rel="canonical" href="[^"]*">',
                  f'<link rel="canonical" href="{url}">', page, count=1)
    for l in LANGS:
        page = re.sub(rf'(<link rel="alternate" hreflang="{l}" href=")[^"]*(">)',
                      rf"\g<1>https://carboevera.com/{l}/{route}\g<2>", page, count=1)
    page = re.sub(r'(<link rel="alternate" hreflang="x-default" href=")[^"]*(">)',
                  rf"\g<1>https://carboevera.com/en/{route}\g<2>", page, count=1)
    page = re.sub(r'<meta property="og:title" content="[^"]*">',
                  f'<meta property="og:title" content="{E(title)}">', page, count=1)
    page = re.sub(r'<meta property="og:description" content="[^"]*">',
                  f'<meta property="og:description" content="{E(description)}">', page, count=1)
    page = re.sub(r'<meta property="og:url" content="[^"]*">',
                  f'<meta property="og:url" content="{url}">', page, count=1)
    if 'id="ce-biology-css"' not in page:
        page = page.replace("</head>", CSS + "</head>", 1)
    page = re.sub(r"<main[^>]*>.*?</main>",
                  f'<main id="main"><div class="ce-bio" data-ce-biology="v1">{main_html}</div></main>',
                  page, count=1, flags=re.S)
    out = SITE / lang / route / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    return out

def crumb(lang, items):
    u = UI[lang]
    links = [f'<a href="/{lang}/learn/">{E(u["learn"])}</a>']
    for label, href in items:
        links.append(f'<a href="{href}">{E(label)}</a>' if href else f"<span>{E(label)}</span>")
    return '<nav class="crumb" aria-label="breadcrumb">' + " › ".join(links) + "</nav>"

def chapter_topics(lang, ch):
    return topics(lang, set(ch["legacy_prefixes"]))

def home_page(lang):
    u = UI[lang]
    total = sum(len(chapter_topics(lang, c)) for c in CHAPTERS["chapters"])
    main = f"""{crumb(lang, [(u['home'], None)])}
<div class="eyebrow">CarboEvera · Life Sciences</div><h1>{E(u['home'])}</h1>
<p class="lead">{E(u['home_lead'])}</p>
<div class="grid2">
<article class="card"><div class="code">LEARNING SPACE</div><h3>{E(u['learning'])}</h3><p>{E(u['learning_s'])}</p>
<div class="meta"><div><strong>18</strong>{E(u['chapters'])}</div><div><strong>{total}</strong>{E(u['topics'])}</div><div><strong>L0–L5</strong>{E(u['levels'])}</div></div>
<a class="cta blue" href="/{lang}/learn/biology/learning/">{E(u['enter'])} →</a></article>
<article class="card"><div class="code">RESEARCH SPACE</div><h3>{E(u['tree'])}</h3><p>{E(u['tree_s'])}</p>
<div class="meta"><div><strong>3</strong>Bacteria · Archaea · Eukaryota</div><div><strong>{len(TAXA)}</strong>taxa</div></div>
<a class="cta" href="/{lang}/learn/biology/tree-of-life/">{E(u['enter'])} →</a></article>
</div>
<div class="grid2"><article class="card"><h3>{E(u['role'])}</h3><p>{E(u['role_p'])}</p></article>
<article class="card"><h3>{E(u['diversity'])}</h3><p>{E(u['diversity_p'])}</p></article></div>"""
    render(lang, "learn/biology/", u["home"], u["home_lead"][:300], main)

def learning_page(lang):
    u = UI[lang]
    groups = {g["id"]: g["titles"][lang] for g in CHAPTERS["groups"]}
    cards = []
    for gid in (1, 2, 3, 4):
        chs = [c for c in CHAPTERS["chapters"] if c["group"] == gid]
        items = "".join(
            f'<li><a href="/{lang}/learn/biology/lessons/{c["slug"]}/"><strong>{c["code"]}</strong> {E(c["titles"][lang])}</a></li>'
            for c in chs)
        cards.append(f'<article class="card"><div class="code">{E(u["group"])} {gid}</div><h3>{E(groups[gid])}</h3><ul>{items}</ul></article>')
    levels = "".join(
        f'<article class="card"><div class="code">L{i}</div><h3>{E(name)}</h3></article>'
        for i, name in enumerate(u["level_names"]))
    main = f"""{crumb(lang, [(u['home'], f'/{lang}/learn/biology/'), (u['learning'], None)])}
<div class="eyebrow">Biology Learning</div><h1>{E(u['overview'])}</h1><p class="lead">{E(u['learning_s'])}</p>
<p><a class="cta blue" href="/{lang}/learn/biology/lessons/">{E(u['library'])} →</a></p>
<h2>{E(u['group'])} 1–4 · 18 {E(u['chapters'])}</h2><div class="grid2">{''.join(cards)}</div>
<h2>{E(u['levels'])} L0–L5</h2><div class="grid3">{levels}</div>
<h2>{E(u['pathways'])}</h2><div class="note"><p>{E(u['path1'])}</p><p>{E(u['path2'])}</p><p>{E(u['path3'])}</p></div>
<p><a href="/{lang}/learn/biology/tree-of-life/">{E(u['tree'])} →</a></p>"""
    render(lang, "learn/biology/learning/", u["overview"], u["learning_s"], main)

def lessons_page(lang):
    u = UI[lang]
    groups = {g["id"]: g["titles"][lang] for g in CHAPTERS["groups"]}
    cards, index = [], []
    for c in CHAPTERS["chapters"]:
        tops = chapter_topics(lang, c)
        for slug, title in tops:
            index.append({"t": title, "u": f"/{lang}/learn/biology/{slug}/", "c": c["code"]})
        topic_items = "".join(f'<li><a href="/{lang}/learn/biology/{s}/">{E(t)}</a></li>' for s, t in tops)
        search_text = (c["code"] + " " + c["titles"][lang] + " " + " ".join(t for _, t in tops)).lower()
        cards.append(f"""<article class="card bio-chapter" data-group="{c['group']}" data-levels="{c['levels'][0]}-{c['levels'][1]}" data-search="{E(search_text)}">
<div class="code">{c['code']} · {E(u['group'])} {c['group']} · {E(groups[c['group']])}</div>
<h3><a href="/{lang}/learn/biology/lessons/{c['slug']}/">{E(c['titles'][lang])}</a></h3><p>{E(c['descriptions'][lang])}</p>
<div class="chips"><span class="chip">L{c['levels'][0]}–L{c['levels'][1]}</span><span class="chip">{len(tops)} {E(u['topics'])}</span></div>
<details class="topics"><summary>{E(u['topic_list'])} ({len(tops)})</summary><ul class="topic-list">{topic_items}</ul></details></article>""")
    group_opts = "".join(f'<option value="{i}">{E(u["group"])} {i}: {E(groups[i])}</option>' for i in (1, 2, 3, 4))
    level_opts = "".join(f'<option value="{i}">L{i} · {E(n)}</option>' for i, n in enumerate(u["level_names"]))
    main = f"""{crumb(lang, [(u['home'], f'/{lang}/learn/biology/'), (u['learning'], f'/{lang}/learn/biology/learning/'), (u['library'], None)])}
<div class="eyebrow">Biology Learning</div><h1>{E(u['library'])}</h1><p class="lead">18 {E(u['chapters'])} · {len(index)} {E(u['topics'])} · L0–L5</p>
<div class="toolbar"><input id="bio-q" type="search" placeholder="{E(u['search_ch'])}" aria-label="{E(u['search_ch'])}">
<select id="bio-group" aria-label="{E(u['group'])}"><option value="">{E(u['all_groups'])}</option>{group_opts}</select>
<select id="bio-level" aria-label="{E(u['levels'])}"><option value="">{E(u['all_levels'])}</option>{level_opts}</select></div>
<ul class="search-results" id="bio-results"></ul>
<div class="grid2" id="bio-cards">{''.join(cards)}</div>
<p id="bio-empty" hidden>{E(u['no_result'])}</p>
<script>var BIO_INDEX={json.dumps(index, ensure_ascii=False)};
(function(){{var q=document.getElementById('bio-q'),g=document.getElementById('bio-group'),l=document.getElementById('bio-level'),cards=[].slice.call(document.querySelectorAll('.bio-chapter')),res=document.getElementById('bio-results'),empty=document.getElementById('bio-empty');
function run(){{var s=q.value.trim().toLowerCase(),shown=0;cards.forEach(function(c){{var lv=c.dataset.levels.split('-'),ok=(!s||c.dataset.search.indexOf(s)>-1)&&(!g.value||c.dataset.group===g.value)&&(!l.value||(+l.value>=+lv[0]&&+l.value<=+lv[1]));c.style.display=ok?'':'none';if(ok)shown++;}});
res.innerHTML='';if(s.length>1){{BIO_INDEX.filter(function(x){{return x.t.toLowerCase().indexOf(s)>-1;}}).slice(0,12).forEach(function(x){{var li=document.createElement('li');li.innerHTML='<strong>'+x.c+'</strong> <a></a>';var a=li.querySelector('a');a.href=x.u;a.textContent=x.t;res.appendChild(li);}});}}
empty.hidden=shown>0;}}[q,g,l].forEach(function(el){{el.addEventListener('input',run);el.addEventListener('change',run);}});}})();</script>"""
    render(lang, "learn/biology/lessons/", u["library"],
           u["library"] + ": BIO01–BIO18, " + u["learning_s"], main)

def chapter_page(lang, idx, ch):
    u = UI[lang]
    groups = {g["id"]: g["titles"][lang] for g in CHAPTERS["groups"]}
    tops = chapter_topics(lang, ch)
    items = "".join(f'<li><a href="/{lang}/learn/biology/{s}/">{E(t)}</a></li>' for s, t in tops)
    tree_links = ""
    if ch["tree_links"]:
        links = []
        for link in ch["tree_links"]:
            href = f"/{lang}/learn/biology/tree-of-life/" if link == "tree-of-life" else f"/{lang}/learn/biology/tree-of-life/{link}/"
            links.append(f'<li><a href="{href}">{E(link.split("/")[-1].replace("-", " ").title())}</a></li>')
        tree_links = f"<h2>{E(u['related_tree'])}</h2><ul>{''.join(links)}</ul>"
    prev = CHAPTERS["chapters"][idx - 1] if idx > 0 else None
    nxt = CHAPTERS["chapters"][idx + 1] if idx < 17 else None
    nav = '<div class="prevnext">'
    nav += f'<a href="/{lang}/learn/biology/lessons/{prev["slug"]}/">← {E(u["prev"])}: {prev["code"]}</a>' if prev else "<span></span>"
    nav += f'<a href="/{lang}/learn/biology/lessons/{nxt["slug"]}/">{E(u["next"])}: {nxt["code"]} →</a>' if nxt else "<span></span>"
    nav += "</div>"
    main = f"""{crumb(lang, [(u['home'], f'/{lang}/learn/biology/'), (u['library'], f'/{lang}/learn/biology/lessons/'), (ch['code'], None)])}
<div class="eyebrow">{ch['code']} · {E(u['group'])} {ch['group']} · {E(groups[ch['group']])} · L{ch['levels'][0]}–L{ch['levels'][1]}</div>
<h1>{E(ch['titles'][lang])}</h1><p class="lead">{E(ch['descriptions'][lang])}</p>
<h2>{E(u['objectives'])}</h2><p>{E(u['objectives_p'])}</p>
<h2>{E(u['topic_list'])} ({len(tops)})</h2><ul class="topic-list">{items}</ul>
{tree_links}{nav}"""
    render(lang, f"learn/biology/lessons/{ch['slug']}/",
           f"{ch['code']} {ch['titles'][lang]}", ch["descriptions"][lang], main)

def tree_svg(lang, domain=None):
    """Display tree from phylogeny.json (separate from taxonomy parent links)."""
    nodes = PHYLOGENY["nodes"]
    if domain:
        kids = [t for t in TAXA if t["domain"] == domain and t["parent_slug"] == domain]
        labels = [(DOMAINS[domain]["scientific_name"], None)] + [(t["scientific_name"], taxon_url(lang, t)) for t in kids]
    else:
        labels = [("Cellular life", None), ("Bacteria", f"/{lang}/learn/biology/tree-of-life/bacteria/"),
                  ("Archaeal–eukaryotic stem", None),
                  ("Archaea", f"/{lang}/learn/biology/tree-of-life/archaea/"),
                  ("Eukaryota", f"/{lang}/learn/biology/tree-of-life/eukaryota/")]
    h = max(160, 34 * len(labels) + 30)
    rows = []
    for i, (label, href) in enumerate(labels):
        y = 36 + i * 34
        x = 30 if i == 0 else 170
        line = f'<path d="M70 36 V{y} H{x}" fill="none" stroke="#8c9bad" stroke-width="2"/>' if i else ""
        text = f'<text x="{x + 14}" y="{y + 4}" font-size="14" fill="currentColor">{E(label)}</text>'
        if href:
            text = f'<a href="{href}">{text}</a>'
        rows.append(line + f'<circle cx="{x}" cy="{y}" r="5" fill="#16a34a"/>' + text)
    return (f'<div class="tree-tools"><button type="button" data-zoom="1.2">{E(UI[lang]["zoom_in"])}</button>'
            f'<button type="button" data-zoom="0.83">{E(UI[lang]["zoom_out"])}</button>'
            f'<button type="button" data-zoom="reset">{E(UI[lang]["reset"])}</button></div>'
            f'<div class="tree-wrap"><svg class="bio-tree" viewBox="0 0 760 {h}" width="100%" role="img" '
            f'aria-label="{E(UI[lang]["tree_diagram"])}"><g class="bio-tree-g">{"".join(rows)}</g></svg></div>'
            f'<p>{E(UI[lang]["polytomy"])}</p>'
            """<script>(function(){var s=1,g=document.querySelector('.bio-tree-g');if(!g)return;
document.querySelectorAll('[data-zoom]').forEach(function(b){b.addEventListener('click',function(){
s=b.dataset.zoom==='reset'?1:Math.max(.5,Math.min(2.5,s*parseFloat(b.dataset.zoom)));
g.setAttribute('transform','scale('+s+')');});});})();</script>""")

def taxon_card(lang, t):
    u = UI[lang]
    common = (t.get("common_names") or {}).get(lang, "")
    return f"""<article class="card"><div class="code">{E(t['rank'])}</div>
<h3><a href="{taxon_url(lang, t)}">{E(t['scientific_name'])}</a></h3>
{f'<p>{E(common)}</p>' if common else ''}<p>{E(desc(t, lang))}</p>
<span class="status {E(t['confidence_status'])}">{E(u['status'])}: {E(t['confidence_status'])}</span>
<p><a href="{taxon_url(lang, t)}">{E(u['open_taxon'])} →</a></p></article>"""

def search_box(lang):
    u = UI[lang]
    index = []
    for d in DOMAINS.values():
        index.append({"t": d["scientific_name"], "u": f"/{lang}/learn/biology/tree-of-life/{d['slug']}/",
                      "s": (d["scientific_name"] + " " + " ".join(d["common_names"].values())).lower()})
    for t in TAXA:
        s = " ".join([t["scientific_name"]] + t["synonyms"] + list((t.get("common_names") or {}).values())).lower()
        index.append({"t": t["scientific_name"], "u": taxon_url(lang, t), "s": s})
    return f"""<div class="toolbar"><input id="tax-q" type="search" placeholder="{E(u['search_taxon'])}" aria-label="{E(u['search_taxon'])}"></div>
<ul class="search-results" id="tax-results"></ul>
<script>var TAX_INDEX={json.dumps(index, ensure_ascii=False)};
(function(){{var q=document.getElementById('tax-q'),res=document.getElementById('tax-results');
q.addEventListener('input',function(){{var s=q.value.trim().toLowerCase();res.innerHTML='';
if(s.length<2)return;TAX_INDEX.filter(function(x){{return x.s.indexOf(s)>-1;}}).slice(0,15).forEach(function(x){{
var li=document.createElement('li'),a=document.createElement('a');a.href=x.u;a.textContent=x.t;li.appendChild(a);res.appendChild(li);}});}});}})();</script>"""

def tree_home(lang):
    u = UI[lang]
    cards = "".join(
        f"""<article class="card"><div class="code">{E(d['rank'])}</div><h3>{E(d['scientific_name'])}</h3>
<p><strong>{E(d['common_names'][lang])}</strong></p><p>{E(d['description'][lang])}</p>
<a class="cta" href="/{lang}/learn/biology/tree-of-life/{d['slug']}/">{E(u['enter'])} →</a></article>"""
        for d in DOMAINS.values())
    main = f"""{crumb(lang, [(u['home'], f'/{lang}/learn/biology/'), (u['tree'], None)])}
<div class="eyebrow">Tree of Life Explorer</div><h1>{E(u['tree'])}</h1><p class="lead">{E(u['tree_lead'])}</p>
{search_box(lang)}<h2>{E(u['tree_diagram'])}</h2>{tree_svg(lang)}
<div class="grid3">{cards}</div>
<div class="note"><p>{E(u['taxonomy_vs_phylogeny'])}</p><p>{E(u['source_note'])}</p></div>
<p><a href="/{lang}/learn/biology/learning/">{E(u['learning'])} →</a></p>"""
    render(lang, "learn/biology/tree-of-life/", u["tree"], u["tree_s"], main)

def domain_page(lang, slug):
    u, d = UI[lang], DOMAINS[slug]
    majors = [t for t in TAXA if t["domain"] == slug and t["parent_slug"] == slug]
    cards = "".join(taxon_card(lang, t) for t in majors)
    main = f"""{crumb(lang, [(u['home'], f'/{lang}/learn/biology/'), (u['tree'], f'/{lang}/learn/biology/tree-of-life/'), (d['scientific_name'], None)])}
<div class="eyebrow">{E(d['common_names'][lang])}</div><h1>{E(d['scientific_name'])}</h1>
<p class="lead">{E(d['description'][lang])}</p>
{search_box(lang)}<h2>{E(u['tree_diagram'])}</h2>{tree_svg(lang, slug)}
<h2>{E(u['major_groups'])} ({len(majors)})</h2><div class="grid3">{cards}</div>
<div class="note"><p>{E(u['taxonomy_vs_phylogeny'])}</p><p>{E(u['source_note'])}</p></div>
<p><a href="/{lang}/learn/biology/tree-of-life/">{E(u['back_tree'])}</a></p>"""
    render(lang, f"learn/biology/tree-of-life/{slug}/",
           f"{d['scientific_name']} — {d['common_names'][lang]}", d["description"][lang], main)

def taxon_page(lang, t):
    u = UI[lang]
    children = [c for c in TAXA if c["domain"] == t["domain"] and c["parent_slug"] == t["slug"]]
    if t["parent_slug"] in DOMAINS:
        parent_label, parent_href = DOMAINS[t["domain"]]["scientific_name"], f"/{lang}/learn/biology/tree-of-life/{t['domain']}/"
    else:
        p = BY_SLUG[(t["domain"], t["parent_slug"])]
        parent_label, parent_href = p["scientific_name"], taxon_url(lang, p)
    common = (t.get("common_names") or {}).get(lang, "")
    refs = "".join(f'<li><a href="{E(r)}" rel="noopener">{E(r)}</a></li>' for r in t["references"])
    child_html = (f"<h2>{E(u['children'])} ({len(children)})</h2><div class=\"grid3\">"
                  + "".join(taxon_card(lang, c) for c in children) + "</div>") if children else ""
    species_html = f'<div class="note"><p>{E(u["species_note"])}</p></div>' if t["rank"] == "species" else ""
    main = f"""{crumb(lang, [(u['home'], f'/{lang}/learn/biology/'), (u['tree'], f'/{lang}/learn/biology/tree-of-life/'),
        (DOMAINS[t['domain']]['scientific_name'], f"/{lang}/learn/biology/tree-of-life/{t['domain']}/"), (t['scientific_name'], None)])}
<div class="eyebrow">{E(t['rank'])} · {E(DOMAINS[t['domain']]['scientific_name'])}</div>
<h1>{E(t['scientific_name'])}</h1>
{f'<p class="lead">{E(common)}</p>' if common else ''}
<p class="lead">{E(desc(t, lang))}</p>
<span class="status {E(t['confidence_status'])}">{E(u['status'])}: {E(t['confidence_status'])}</span>
<dl class="kv"><dt>{E(u['rank'])}</dt><dd>{E(t['rank'])}</dd>
<dt>{E(u['parent'])}</dt><dd><a href="{parent_href}">{E(parent_label)}</a></dd>
<dt>{E(u['synonyms'])}</dt><dd>{E(', '.join(t['synonyms']) if t['synonyms'] else '—')}</dd>
<dt>taxon_id</dt><dd><code>{E(t['taxon_id'])}</code></dd></dl>
{species_html}{child_html}
<h2>{E(u['sources'])}</h2><p>{E(t['source_database'])} · {E(t['source_version'])}</p><ul>{refs}</ul>
<div class="note"><p>{E(u['source_note'])}</p><p>{E(u['taxonomy_vs_phylogeny'])}</p></div>
<p><a href="{parent_href}">← {E(parent_label)}</a> · <a href="/{lang}/learn/biology/lessons/">{E(u['library'])} →</a></p>"""
    render(lang, f"learn/biology/tree-of-life/{taxon_path(t)}/",
           f"{t['scientific_name']} — {common or DOMAINS[t['domain']]['common_names'][lang]}",
           desc(t, lang)[:300], main)

def main():
    for lang in LANGS:
        home_page(lang)
        learning_page(lang)
        lessons_page(lang)
        for i, ch in enumerate(CHAPTERS["chapters"]):
            chapter_page(lang, i, ch)
        tree_home(lang)
        for slug in DOMAINS:
            domain_page(lang, slug)
        for t in TAXA:
            taxon_page(lang, t)
        # public data copies (lazy-loadable, separated from UI)
        data_dir = SITE / lang / "learn" / "biology" / "data"
        data_dir.mkdir(parents=True, exist_ok=True)
        for name in ("chapters.json", "taxonomy.json", "phylogeny.json"):
            (data_dir / name).write_text((DATA / name).read_text(encoding="utf-8"), encoding="utf-8")
    print(f"biology: 18 chapters, {len(TAXA)} taxa, {len(LANGS)} languages")

if __name__ == "__main__":
    main()
