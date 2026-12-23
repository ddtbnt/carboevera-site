"""Reader presentation for published editions. Does not change or release manuscripts."""
from dataclasses import dataclass
from hashlib import sha256
from html import escape
from pathlib import Path
from shutil import copyfile
import re

from publish_stories import BASE, ROOT, write

ASSETS = Path(__file__).resolve().parents[1] / "publishing" / "reader-journey"


@dataclass(frozen=True)
class Labels:
    room: str
    path: str
    preface: str
    preface_intro: str
    chapter: str
    start: str
    skip: str
    resume: str
    contents: str
    next_pending: str
    hub_intro: str
    chapter_hint: str
    archive: str
    end: str
    notes: str
    jump: str
    part: str
    print_label: str
    print_everything: str
    print_selection: str
    print_confirm: str
    cancel: str


L = {
    "vi": Labels(
        "Phòng đọc", "Lộ trình đọc", "Lời tựa", "Tác giả giới thiệu câu chuyện và cách đọc cùng con. Bạn có thể bỏ qua để vào truyện ngay.",
        "Chương 1", "Đọc Chương 1", "Vào thẳng Chương 1 →", "Đọc tiếp chỗ dở", "Mục lục Tập 1",
        "Chương 2 hiện chỉ có bản tiếng Anh. Mục lục sẽ có đường dẫn khi bản tiếng Việt phát hành.",
        "Bạn có thể đọc lời tựa trước, hoặc vào thẳng chương đầu của câu chuyện.",
        "Đọc bản đã phát hành. Có chế độ Cuộn, Lật trang và Tranh, cùng bản in cho gia đình.",
        "Xem bản đọc thử trước đây", "Bạn đã đến cuối Chương 1", "Đọc chú giải khoa học ↓",
        "Chọn phần trong chương", "Phần", "In / Lưu PDF",
        "In toàn bộ: trong hộp thoại in, để mục Trang ở chế độ Tất cả. Muốn lấy tệp, chọn Lưu dưới dạng PDF thay cho máy in.",
        "Chỉ in một vài trang: ở mục Trang, chọn Tùy chỉnh và nhập số như 2 hoặc 2–4, 7. Số trang tính theo bản xem trước khi in, không phải số trang khi lật trên web.",
        "Mở hộp thoại in", "Đóng",
    ),
    "en": Labels(
        "Reading room", "Reading path", "Preface", "Meet the story and find ideas for reading together. You can skip straight to the story.",
        "Chapter 1", "Read Chapter 1", "Skip to Chapter 1 →", "Resume Chapter 1", "Book 1 contents",
        "Chapter 3 hasn’t been released yet. The link will appear in the book’s contents when it’s available.",
        "Start with the preface, or jump straight into the story.",
        "Read the published edition. Choose a scrolling, paged, or comic-style layout, or print a copy for your family.",
        "View the earlier preview", "You’ve reached the end of Chapter 1", "Read the science notes ↓",
        "Jump to a section", "Part", "Print / Save as PDF",
        "To print the whole text, leave Pages set to All. To keep a file instead of printing, choose Save as PDF as the destination.",
        "For just a few pages, choose Custom under Pages and enter a number or range, such as 2 or 2–4, 7. Use the numbers in the print preview, not the on-screen reader.",
        "Open print dialog", "Close",
    ),
    "fr": Labels(
        "Salle de lecture", "Parcours de lecture", "Préface", "Découvrez le récit et quelques idées pour lire en famille. Vous pouvez aussi passer directement à l’histoire.",
        "Chapitre 1", "Lire le chapitre 1", "Passer au chapitre 1 →", "Reprendre la lecture", "Sommaire du livre 1",
        "Le chapitre 2 n’existe pour l’instant qu’en anglais. Le lien apparaîtra dans le sommaire dès la parution de la version française.",
        "Commencez par la préface ou entrez directement dans l’histoire.",
        "Lisez l’édition publiée. Choisissez le défilement, la lecture page par page ou le mode BD, ou imprimez le chapitre pour le lire en famille.",
        "Voir l’ancien extrait", "Vous êtes à la fin du chapitre 1", "Lire les notes scientifiques ↓",
        "Aller à une partie", "Partie", "Imprimer / Enregistrer en PDF",
        "Pour tout imprimer, laissez Toutes dans le menu Pages. Pour obtenir un fichier plutôt qu’une impression papier, choisissez Enregistrer en PDF.",
        "Pour n’imprimer que quelques pages, choisissez une plage personnalisée, par exemple 2 ou 2–4, 7. Fiez-vous aux numéros de l’aperçu avant impression, pas à ceux de la liseuse.",
        "Ouvrir la fenêtre d’impression", "Fermer",
    ),
}


def put_asset(filename):
    src = ASSETS / filename
    dest = ROOT / "shared" / ("reader-journey-" + filename)
    dest.parent.mkdir(parents=True, exist_ok=True)
    copyfile(src, dest)
    return f"/shared/{dest.name}?v={sha256(src.read_bytes()).hexdigest()[:12]}"


def map_path(lang, current):
    l = L[lang]
    chapter = f"/{lang}/read/before-the-light/"
    nodes = (("room", l.room, f"/{lang}/read/"), ("preface", l.preface, f"/{lang}/preface/"),
             ("chapter", l.chapter, chapter))
    return f'<nav class="ce-reading-path" aria-label="{escape(l.path)}">' + " ".join(
        f'<span aria-current="page">{escape(label)}</span>' if tag == current
        else f'<a href="{href}">{escape(label)}</a>' for tag, label, href in nodes
    ) + "</nav>"


def print_button(lang):
    return f'<button type="button" id="printReader" hidden aria-haspopup="dialog">{escape(L[lang].print_label)}</button>'


def print_dialog(lang):
    l = L[lang]
    return f"""<dialog class="ce-reader-dialog" id="printReaderDialog" aria-labelledby="printReaderTitle">
<h2 id="printReaderTitle">{escape(l.print_label)}</h2>
<p>{escape(l.print_everything)}</p>
<p>{escape(l.print_selection)}</p>
<div class="ce-reading-actions">
<button class="btn btn-gold" type="button" data-print-confirm autofocus>{escape(l.print_confirm)}</button>
<form method="dialog"><button class="btn btn-ink" type="submit">{escape(l.cancel)}</button></form>
</div></dialog>"""


def controls_with_print(html, lang):
    marker = '<button id="focusBtn"'
    if html.count(marker) != 1:
        raise ValueError(f"Reading controls changed for {lang}")
    html = html.replace(marker, print_button(lang) + "\n" + marker, 1)
    if lang == "vi":
        html = html.replace(">📖 Trang</button>", ">📖 Lật trang</button>", 1)
    return html


def chapter_navigation(lang):
    l = L[lang]
    # No link unless an approved Chapter 2 has been published.
    return f"""<section class="ce-reading-end" id="reading-next" aria-labelledby="reading-end-heading">
<h2 id="reading-end-heading">{escape(l.end)}</h2>
<p><strong>{escape(l.next_pending)}</strong></p>
<p class="ce-reading-actions"><a class="btn btn-gold" href="/{lang}/ages/vol-000/">{escape(l.contents)}</a>
<a class="btn btn-ink" href="#science-notes">{escape(l.notes)}</a></p>
</section>"""


def section_picker(lang):
    l = L[lang]
    links = "".join(f'<li><a href="#scene-{n}" data-reader-scene="{n}">{escape(l.part)} {n}</a></li>' for n in range(1,11))
    return f'<details class="ce-reading-tools"><summary>{escape(l.jump)}</summary><ol>{links}</ol></details>'


def harden_reader(js):
    """Adapt the original shared screen reader to longer chapters without changing its modes."""
    def swap(old, new):
        nonlocal js
        if js.count(old) != 1:
            raise ValueError("Reader runtime hook changed: " + old)
        js = js.replace(old, new, 1)

    swap("var pages=[],pageIdx=0;", "var pages=[],pageIdx=0,layoutKey='';")
    swap("  meas.style.fontSize=size+'px';", """  var key=[mode,w,pageHeight(),size,meas.style.lineHeight,meas.style.fontFamily].join('|');
  if(key===layoutKey && pages.length)return;
  layoutKey=key;
  meas.style.fontSize=size+'px';
  meas.innerHTML=paras.join('');
  Array.prototype.forEach.call(meas.children,function(p){p.removeAttribute('id');p.style.margin='0';});""")
    swap("  paras.forEach(function(html){meas.innerHTML=html;var ph=meas.offsetHeight+size*1.2;if(h+ph>limit&&cur.length){pages.push(cur);cur=[];h=0;}cur.push(html);h+=ph;});",
         """  Array.prototype.forEach.call(meas.children,function(p,i){
    var ph=p.getBoundingClientRect().height+size*1.2;
    if(h+ph>limit&&cur.length){pages.push(cur);cur=[];h=0;}
    cur.push(paras[i].replace(/ id="scene-([0-9]+)"/g,' data-rendered-scene="$1"'));
    h+=ph;
  });""")
    swap("gotoAnchor(a);saveReading();if(save&&_from!==m)", "if(mode==='continuous')render();if(save||mode!=='continuous')gotoAnchor(a);if(save)saveReading();if(save&&_from!==m)")
    swap("window.scrollTo(0,ps[anchorIdx].getBoundingClientRect().top+window.scrollY-90);",
         "window.scrollTo({top:ps[anchorIdx].getBoundingClientRect().top+window.scrollY-90,behavior:'instant'});")
    swap("pageIdx=n;render(dir>0?'next':'prev');", "pageIdx=n;render(dir>0?'next':'prev');saveReading();")
    swap("if(mode==='continuous')return;var t=e.target;", "if(mode==='continuous'||document.querySelector('dialog[open]'))return;var t=e.target;")
    swap("if(mode!=='continuous')render();gotoAnchor(a);},180);", "if(mode!=='continuous')gotoAnchor(a);},180);")
    swap("setMode(mode,false);\n})();", """setMode(mode,false);
if(document.fonts)document.fonts.ready.then(function(){
  if(mode!=='continuous'){var a=currentAnchor();layoutKey='';gotoAnchor(a);}
});
function openScene(hash){
  if(!/^#scene-[1-9][0-9]*$/.test(hash))return false;
  var p=reader.querySelector(hash);
  if(!p)return false;
  gotoAnchor(Array.prototype.indexOf.call(reader.querySelectorAll('p'),p));
  if(mode!=='continuous')document.getElementById('read-text').scrollIntoView({block:'start'});
  saveReading();
  return true;
}
document.querySelectorAll('[data-reader-scene]').forEach(function(a){a.addEventListener('click',function(e){
  if(e.ctrlKey||e.metaKey||e.altKey||e.shiftKey||e.button!==0)return;
  if(!openScene(a.hash))return;
  e.preventDefault();history.replaceState(null,'',a.hash);
});});
if(!openScene(location.hash)&&new URLSearchParams(location.search).get('resume')==='1'&&savedPos&&savedPos.anchor>0){
  var rb=document.getElementById('resumeBanner');
  if(rb)rb.hidden=true;
  gotoAnchor(savedPos.anchor);
  if(mode!=='continuous')document.getElementById('read-text').scrollIntoView({block:'start'});
}
})();""")
    return js


def css_head(html, stylesheet):
    return html.replace("</head>", f'<link rel="stylesheet" href="{stylesheet}">\n</head>', 1)


def chapter_assets(lang, css, printer):
    chapter = ROOT / lang / "read/before-the-light/index.html"
    preface = ROOT / lang / "preface/index.html"
    html = chapter.read_text(encoding="utf-8")
    source = preface.read_text(encoding="utf-8")
    script_pos = source.index("<script>", source.index('<nav class="bottom-nav"')) + len("<script>")
    runtime = harden_reader(source[script_pos:source.index("</script>", script_pos)])
    script = f"/shared/chapter-reader-{lang}.js?v={sha256(runtime.encode()).hexdigest()[:12]}"
    target = ROOT / script.split("?", 1)[0].lstrip("/")
    target.parent.mkdir(exist_ok=True)
    target.write_text(runtime, encoding="utf-8")
    html = css_head(html, css).replace('<body class="knowledge-page"', '<body data-ce-reader-print class="knowledge-page"', 1)
    html = re.sub(r'window.CE_ROUTE_TYPE="[^"]+"', 'window.CE_ROUTE_TYPE="read"', html, count=1)
    html = html.replace("</body>", f'<script src="{script}" defer></script><script src="{printer}" defer></script>\n</body>', 1)
    chapter.write_text(html, encoding="utf-8")


def update_preface(lang, css, printer):
    l = L[lang]
    p = ROOT / lang / "preface/index.html"
    old = p.read_text(encoding="utf-8")
    if "data-ce-reader-print" in old:
        return
    s = css_head(old, css).replace("<body ", '<body data-ce-reader-print ', 1)
    # Reveal the source text before jumping back to its paragraph in Continuous mode.
    s = s.replace("gotoAnchor(a);saveReading();if(save&&_from!==m)",
                  "if(mode==='continuous')render();if(save||mode!=='continuous')gotoAnchor(a);if(save)saveReading();if(save&&_from!==m)", 1)
    s = s.replace("pageIdx=n;render(dir>0?'next':'prev');", "pageIdx=n;render(dir>0?'next':'prev');saveReading();", 1)
    s = s.replace("if(mode==='continuous')return;var t=e.target;",
                  "if(mode==='continuous'||document.querySelector('dialog[open]'))return;var t=e.target;", 1)
    s = s.replace("window.scrollTo(0,ps[anchorIdx].getBoundingClientRect().top+window.scrollY-90);",
                  "window.scrollTo({top:ps[anchorIdx].getBoundingClientRect().top+window.scrollY-90,behavior:'instant'});", 1)
    s = controls_with_print(s, lang)
    s = re.sub(r'(<p class="sub">)[^<]*(</p>)', lambda m: m[1] + escape(l.preface_intro) + m[2], s, count=1)
    target = f"/{lang}/read/before-the-light/"
    path = map_path(lang, "preface")
    button = f'<div class="ce-reading-actions"><a class="btn btn-ink" href="{target}">{escape(l.skip)}</a></div>'
    marker = '<div class="resume-banner"'
    s = s.replace(marker, path + button + marker, 1)
    end = (f'<section class="ce-reading-end"><div class="ce-reading-actions">'
           f'<a class="btn btn-gold" href="{target}">{escape(l.start)} →</a>'
           f'<a class="btn btn-ink" href="/{lang}/ages/vol-000/">{escape(l.contents)}</a>'
           '</div></section>')
    s = s.replace('<div class="rv-wrap"', end + '<div class="rv-wrap"', 1)
    # Put the forward action above feedback; keep a compact final navigation after it.
    s, count = re.subn(r'<nav class="bottom-nav"[^\n]+\n<p style="text-align:center;color:var\(--muted\)">[^\n]+\n',
                       lambda _: f'<nav class="bottom-nav" aria-label="{escape(l.path)}"><a href="/{lang}/read/">{escape(l.room)}</a><a href="{target}">{escape(l.start)} →</a></nav>\n',
                       s, count=1)
    if count != 1:
        raise ValueError(f"Unexpected preface footer in {lang}")
    s = s.replace("</body>", print_dialog(lang) + f'<script src="{printer}" defer></script></body>', 1)
    p.write_text(s, encoding="utf-8")


def hub(lang, title, shell, css, hubjs):
    l = L[lang]
    directory = ROOT / lang / "read"
    entry = directory / "index.html"
    previous = entry.read_text(encoding="utf-8")
    if 'id="ce-reading-hub"' not in previous:
        archived = f"/{lang}/read/legacy-preview/"
        previous = previous.replace(f'href="{BASE}/{lang}/read/"', f'href="{BASE}{archived}"', 1)
        previous = previous.replace("</head>", '<meta name="robots" content="noindex,follow"></head>', 1)
        write(archived, previous)
    target = f"/{lang}/read/before-the-light/"
    prefix = css_head(shell.start(lang, "read", l.room, l.hub_intro), css)
    prefix = prefix.replace('<meta name="robots" content="noindex,follow">', "", 1)
    prefix = re.sub(r'window.CE_ROUTE_TYPE="[^"]+"', 'window.CE_ROUTE_TYPE="read_hub"', prefix, count=1)
    body = f"""
<main id="main"><section class="block"><div class="wrap" style="max-width:960px" id="ce-reading-hub">
{map_path(lang, "room")}
<h1 class="sec">{escape(l.room)}</h1>
<p class="sub">{escape(l.hub_intro)}</p>
<div class="ce-reading-hub">
<section class="ce-reading-card"><h2>{escape(l.preface)}</h2><p>{escape(l.preface_intro)}</p>
<div class="ce-reading-actions"><a class="btn btn-ink" href="/{lang}/preface/">{escape(l.preface)} →</a></div></section>
<section class="ce-reading-card"><h2>{escape(l.chapter)} · {escape(title)}</h2><p>{escape(l.chapter_hint)}</p>
<div class="ce-reading-actions"><a class="btn btn-gold" href="{target}">{escape(l.start)} →</a>
<a class="btn btn-ink" data-resume-chapter hidden href="{target}?resume=1">{escape(l.resume)}</a></div></section>
</div>
<p>{escape(l.next_pending)}</p>
<p><a href="/{lang}/ages/vol-000/">{escape(l.contents)}</a> · <a href="/{lang}/read/legacy-preview/">{escape(l.archive)}</a></p>
</div></section></main><script src="{hubjs}" defer></script>
"""
    entry.write_text(prefix + body + shell.footer, encoding="utf-8")


def update_home(lang, title):
    l = L[lang]
    previous = {"vi": "Bản đọc thử đã sẵn sàng", "en": "Read the preview", "fr": "Découvrez les premières pages"}
    target = f"/{lang}/read/before-the-light/"
    path = ROOT / lang / "index.html"
    s = path.read_text(encoding="utf-8")
    pattern = rf'(<div class="panel"><h3[^>]*>){re.escape(previous[lang])}(</h3>)[\s\S]*?</div>'
    replacement = (f'{escape(l.chapter)} · {escape(title)}</h3><p>{escape(l.hub_intro)}</p>'
                   f'<p><a href="/{lang}/preface/">{escape(l.preface)} →</a> · '
                   f'<a href="{target}">{escape(l.start)} →</a></p></div>')
    s, count = re.subn(pattern, lambda m: m[1] + replacement, s, count=1)
    if count != 1:
        raise ValueError(f"Unexpected reading preview placement: {lang}")
    s = s.replace(f'<a class="btn btn-gold" href="/{lang}/read/">',
                  f'<a class="btn btn-gold" href="{target}">', 1)
    path.write_text(s, encoding="utf-8")


def publish_reading_journey(editions, shell_type):
    css, printer, hubjs = (put_asset(x) for x in ("reader.css", "print.js", "hub.js"))
    for lang, words in editions.items():
        shell = shell_type.load(lang)
        chapter_assets(lang, css, printer)
        hub(lang, words[0], shell, css, hubjs)
        update_preface(lang, css, printer)
        update_home(lang, words[0])
