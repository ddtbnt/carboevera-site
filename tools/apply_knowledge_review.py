import json, re, html
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from good_luck import DEFINITION, VERSION, entry
from bad_luck import DEFINITION as BAD_DEFINITION, VERSION as BAD_VERSION, entry as bad_entry
from good import DEFINITION as GOOD_DEFINITION, VERSION as GOOD_VERSION, entry as good_entry
from bad import DEFINITION as BADQ_DEFINITION, VERSION as BADQ_VERSION, entry as badq_entry
from relative import DEFINITION as REL_DEFINITION, VERSION as REL_VERSION, entry as rel_entry
from absolute import DEFINITION as ABS_DEFINITION, VERSION as ABS_VERSION, entry as abs_entry
from reality import DEFINITION as REAL_DEFINITION, VERSION as REAL_VERSION, entry as real_entry
from subject import DEFINITION as SUBJ_DEFINITION, VERSION as SUBJ_VERSION, entry as subj_entry
from publish_stories import load_stories, main as publish_stories

ROOT=Path("site")
PUBLISHED = load_stories()
D=json.loads(Path("publishing/knowledge-review.json").read_text(encoding="utf-8"))
assert len(D["stories"])==20
# 2026-12-16 Tho: delete 18 old luck-theme stories (story-003..020);
# keep only story-001/002 (Luck series 01/02). JSON kept as archive.
D["stories"]=D["stories"][:2]
E=lambda s:html.escape(str(s),quote=True)
BASE="https://carboevera.com"
defs={
"en":["Good luck","Bad luck","Good","Bad","Relative","Absolute","Reality","Subject","Good luck is a chance outcome that a subject perceives as beneficial to themselves, arising from interactions and conditions not entirely within their control, in relation to their needs, goals and circumstances at the time of the event.","Bad luck is a chance outcome that a subject perceives as unfavorable to themselves, arising from interactions and conditions not entirely within their control, in relation to their needs, goals and circumstances at the time of the event.","Good is a positive evaluative quality attributed to a person, thing, action, condition, or outcome when it contributes to, supports, or fulfills a defined value, need, purpose, or standard within a particular context.","Bad is a negative evaluative quality.","Relative describes a property understood in relation to a subject, reference point, or defined conditions.","Absolute is stability within a defined scope.","Reality is the totality of what truly exists and what truly takes place.","A subject is an entity considered in the role of having the capacity to experience, to be aware, to cognize or to perform actions within a specific relationship or activity."],
"vi":["May mắn","Xui xẻo","Tốt","Xấu","Tương đối","Tuyệt đối","Hiện thực","Chủ thể","May mắn là kết quả ngẫu nhiên mà chủ thể thấy có lợi ích cho chính mình, hình thành từ các mối liên hệ và điều kiện không hoàn toàn nằm trong khả năng kiểm soát của chủ thể, xét theo nhu cầu, mục tiêu và hoàn cảnh của chủ thể tại thời điểm xảy ra sự việc.","Xui xẻo là kết quả ngẫu nhiên mà chủ thể thấy gây bất lợi cho chính mình, hình thành từ các mối liên hệ và điều kiện không hoàn toàn nằm trong khả năng kiểm soát của chủ thể, xét theo nhu cầu, mục tiêu và hoàn cảnh của chủ thể tại thời điểm xảy ra sự việc.","Tốt là phẩm chất đánh giá tích cực được gán cho một con người, sự vật, hành động, trạng thái hoặc kết quả khi nó đóng góp vào, hỗ trợ hoặc đáp ứng một giá trị, nhu cầu, mục đích hay tiêu chuẩn đã xác định trong một bối cảnh cụ thể.","Xấu là phẩm chất đánh giá tiêu cực.","Tương đối mô tả tính chất chỉ hiểu đúng trong quan hệ với chủ thể, điểm tham chiếu hoặc điều kiện xác định.","Tuyệt đối là sự ổn định trong một phạm vi xác định.","Hiện thực là toàn bộ những gì thực sự tồn tại và những gì thực sự diễn ra.","Chủ thể là một thực thể được xét trong vai trò có năng lực trải nghiệm, nhận biết, nhận thức hoặc thực hiện hành động trong một quan hệ hay hoạt động cụ thể."]}
for locale in DEFINITION:
 if locale in defs: defs[locale][8]=DEFINITION[locale]
for locale in BAD_DEFINITION:
 if locale in defs: defs[locale][9]=BAD_DEFINITION[locale]
for locale in GOOD_DEFINITION:
 if locale in defs: defs[locale][10]=GOOD_DEFINITION[locale]
for locale in BADQ_DEFINITION:
 if locale in defs: defs[locale][11]=BADQ_DEFINITION[locale]
for locale in REL_DEFINITION:
 if locale in defs: defs[locale][12]=REL_DEFINITION[locale]
for locale in ABS_DEFINITION:
 if locale in defs: defs[locale][13]=ABS_DEFINITION[locale]
for locale in REAL_DEFINITION:
 if locale in defs: defs[locale][14]=REAL_DEFINITION[locale]
for locale in SUBJ_DEFINITION:
 if locale in defs: defs[locale][15]=SUBJ_DEFINITION[locale]
routes=[]
for lang in defs:
 vi=lang=="vi"
 wiki="Bách khoa tri thức" if vi else "Encyclopedia"
 obs="Tản mạn" if vi else "Observatory"
 template=(ROOT/lang/"feedback/index.html").read_text(encoding="utf-8")
 action=re.search(r'<form action="([^"]+)"',template).group(1)
 def link(path,label):return f'<a href="/{lang}/{path}/">{E(label)}</a>'
 def page(path,title,body,desc):
  url=f"/{lang}/{path}/"
  head=f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)} | CarboEvera</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{BASE}{url}"><meta name="robots" content="noindex,follow"><link rel="stylesheet" href="/reader.css"><link rel="stylesheet" href="/knowledge-review.css">'
  other="en" if vi else "vi"
  nav=link("", "CarboEvera").replace(f"/{lang}//",f"/{lang}/")+" · "+link("wiki",wiki)+" · "+link("observatory",obs)+f' · <a href="/{other}/{path}/">'+("English" if vi else "Tiếng Việt")+"</a>"
  content=f'<!doctype html><html lang="{lang}"><head>{head}</head><body><main class="kr"><nav>{nav}</nav><p class="kr-status">'+("Bản công khai để phản biện · 0.1" if vi else "Public review edition · 0.1")+f'</p><h1>{E(title)}</h1>{body}</main></body></html>'
  target=ROOT/url.strip("/")/"index.html";target.parent.mkdir(parents=True,exist_ok=True);target.write_text(content,encoding="utf-8");routes.append(url)
 def form(cid,path):
  labels=["Đề xuất định nghĩa","Ví dụ thực tiễn","Phản biện","Nguồn tham khảo","Báo lỗi"] if vi else ["Definition proposal","Example","Counterargument","Reference","Correction"]
  return f'<section><h2>'+("Đóng góp ý kiến" if vi else "Contribute your thoughts")+f'</h2><form action="{E(action)}" method="POST"><input type="hidden" name="_subject" value="CarboEvera Wiki {cid}"><input type="hidden" name="_template" value="table"><input type="hidden" name="_next" value="{BASE}/{lang}/feedback/thanks/"><input type="hidden" name="concept_id" value="{cid}"><input type="hidden" name="version" value="0.1"><input type="hidden" name="locale" value="{lang}"><input type="hidden" name="page" value="{BASE}/{lang}/{path}/"><input type="text" name="_honey" hidden tabindex="-1" autocomplete="off"><label for="kind">'+("Loại đóng góp" if vi else "Contribution type")+'</label><select id="kind" name="type">'+''.join(f'<option>{E(l)}</option>' for l in labels)+'</select><label for="message">'+("Ý kiến của bạn" if vi else "Your thoughts")+'</label><textarea id="message" name="message" required maxlength="5000" rows="6"></textarea><p>'+("Không gửi thông tin cá nhân. Ý kiến được gửi riêng tới tác giả qua dịch vụ góp ý hiện có." if vi else "Do not share personal information. Your message goes privately to the author via the existing feedback service.")+'</p><button type="submit">'+("Gửi đóng góp" if vi else "Send contribution")+'</button></form></section>'
 slugs=["good-luck","bad-luck","good","bad","relative","absolute","reality","subject"]
 def storylink(i,s):
  slug=f"story-{i:03}"
  title=PUBLISHED[slug][lang][0] if slug in PUBLISHED else s[1 if vi else 0]
  return link(f"observatory/{slug}",title)
 page("wiki",wiki,"<p>"+("Thực tại khách quan, khoa học và thực tiễn là nền tảng. Định nghĩa mở cho phản biện và phát triển." if vi else "Objective reality, science and practice ground our understanding. Definitions evolve through open inquiry.")+"</p><ul>"+''.join("<li>"+link("wiki/"+s,defs[lang][i])+"</li>" for i,s in enumerate(slugs))+"</ul>",wiki)
 for i,s in enumerate(slugs):
  title=defs[lang][i];definition=defs[lang][i+8];cid=f"CE-CON-{i+1:06}"
  simple=("Khi một điều tình cờ mang lại lợi ích cho mình." if i==0 else "Khi một điều tình cờ gây bất lợi cho mình.") if vi else ("When something happens by chance and helps you." if i==0 else "When something happens by chance and causes you trouble.")
  body=f'<p>{cid} · 0.1 · CarboEvera</p><h2>'+("Định nghĩa nguyên bản" if vi else "Original definition")+f'</h2><p id="definition">{E(definition)}</p><h2>'+("Hiểu đơn giản" if vi else "In simple words")+f'</h2><p>{E(simple)}</p><p>'+("Mưa có thể giúp vườn cây nhưng làm hỏng buổi dã ngoại. Ngẫu nhiên không có nghĩa là không có nguyên nhân. Đây là cách diễn giải của CarboEvera, mở cho phản biện." if vi else "Rain can help a garden and spoil a picnic. Chance does not mean an absence of causes. This is CarboEvera's interpretation, open to revision.")+'</p><h2>'+("Khái niệm liên quan" if vi else "Related concept")+'</h2>'+link("wiki/"+slugs[(i+1)%len(slugs)],defs[lang][(i+1)%len(slugs)])+'<h2>'+("Truyện liên quan" if vi else "Related stories")+'</h2><ul>'+''.join("<li>"+storylink(j,t)+"</li>" for j,t in enumerate(D["stories"],1) if t[2]==s)+'</ul>'+form(cid,"wiki/"+s)
  if s=="good-luck":
   story_links=[link(f"observatory/{slug}",story[lang][0]) for slug,story in PUBLISHED.items() if s in story["concepts"]]
   body=entry(lang,cid,story_links)
  if s=="bad-luck":
   story_links=[link(f"observatory/{slug}",story[lang][0]) for slug,story in PUBLISHED.items() if s in story["concepts"]]
   body=bad_entry(lang,cid,story_links)
  if s=="good":
   body=good_entry(lang,cid)
  if s=="bad":
   body=badq_entry(lang,cid)
  if s=="relative":
   body=rel_entry(lang,cid)
  if s=="absolute":
   body=abs_entry(lang,cid)
  if s=="reality":
   body=real_entry(lang,cid)
  if s=="subject":
   body=subj_entry(lang,cid)
  page("wiki/"+s,title,body,definition)
 page("observatory",obs,"<ol>"+''.join("<li>"+storylink(i,s)+"</li>" for i,s in enumerate(D["stories"],1))+"</ol>",obs)
 for i,s in enumerate(D["stories"],1):
  if f"story-{i:03}" in PUBLISHED:continue
  title=s[1 if vi else 0];story=s[4 if vi else 3]
  body=f'<p>OBS-{i:06} · '+("Ngoài Canon" if vi else "Non-canon")+'</p><article><p>'+E(story)+'</p></article><h2>'+("Khám phá thêm" if vi else "Explore further")+'</h2>'+link("wiki/"+s[2],defs[lang][slugs.index(s[2])])
  if i==6:body+='<p>'+("Nếu đồng xu công bằng và các lần tung độc lập, xác suất mặt sấp ở lần tiếp theo vẫn là 50%." if vi else "For a fair coin with independent tosses, the next toss still has a 50% chance of tails.")+'</p>'
  body+='<p>'+link("observatory",obs)+'</p>'
  page(f"observatory/story-{i:03}",title,body,story[:150])
for lang,(obs,wiki) in {"en":("Observatory","Encyclopedia"),"vi":("Tản mạn","Bách khoa tri thức"),
                        "fr":("Observatoire","Encyclopédie")}.items():
 def link(path,label):return f'<a href="/{lang}/{path}/">{E(label)}</a>'
 for p in (ROOT/lang).rglob("index.html"):
  if p.relative_to(ROOT/lang).parts[0] in ("wiki","observatory"):continue
  t=p.read_text(encoding="utf-8")
  if 'data-knowledge-review' in t:continue
  links=f'<a data-knowledge-review class="desk" href="/{lang}/wiki/">{E(wiki)}</a><a class="desk" href="/{lang}/observatory/">{E(obs)}</a>'
  if '<span class="theme-wrap">' in t:t=t.replace('<span class="theme-wrap">',links+'<span class="theme-wrap">',1)
  t=re.sub(r'(<aside class="drawer"[^>]*>.*?<h3[^>]*>CarboEvera</h3>)',lambda m:m.group(1)+link("wiki",wiki)+link("observatory",obs),t,count=1,flags=re.S)
  p.write_text(t,encoding="utf-8")
(ROOT/"knowledge-review.css").write_text(".kr{max-width:760px;margin:0 auto;padding:24px;line-height:1.8}.kr nav{display:flex;flex-wrap:wrap;gap:12px}.kr-status{font-size:.9rem;color:inherit}.kr article{font-size:1.2rem}.kr li{margin:.7rem 0}.kr form{display:grid;gap:10px}.kr textarea,.kr select,.kr button{font:inherit;padding:10px;border:1px solid #888;border-radius:8px;max-width:100%;color:inherit;background:transparent}.kr a{text-decoration:underline}.kr button{cursor:pointer}.kr h1{line-height:1.2}",encoding="utf-8")
publish_stories(PUBLISHED)
assert len(routes)==20  # 2 langs x (wiki hub+7 wiki+obs hub), stories 003-020 deleted
for url in routes:
 p=ROOT/url.strip("/")/"index.html"
 assert p.is_file()
 for href in re.findall(r'href="(/[^"]+)"',p.read_text(encoding="utf-8")):
  target=ROOT/href.strip("/")
  assert target.is_file() or (target/"index.html").is_file(),(url,href)
print(f"Validated {len(routes)} public review pages and local href targets; feedback delivery not tested.")

# Reuse the actual localized preface reader shell, not a second preference engine.
for lang in defs:
 vi=lang=="vi"
 shell=(ROOT/lang/"preface/index.html").read_text(encoding="utf-8")
 start=shell.index('<article class="reader" id="scrollReader">')
 end=shell.index("</article>",start)+len("</article>")
 main=shell.index("<main")
 controls=shell.index('<div class="resume-banner"',main)
 review_start=shell.index('<div class="rv-wrap"',end)
 review_end=shell.index('<nav class="bottom-nav"',review_start)
 review=shell[review_start:review_end]
 reader_script=shell[shell.index("<script>",shell.index("</main>",review_end)):shell.index("<footer",review_end)]
 # Keep the existing reader controls, theme menu, navigation and footer.
 for url in [u for u in routes if u.startswith("/"+lang+"/")]:
  target=ROOT/url.strip("/")/"index.html"
  old=target.read_text(encoding="utf-8")
  title=html.unescape(re.search(r"<h1>(.*?)</h1>",old).group(1))
  body=old.split("</h1>",1)[1].split("</main>",1)[0]
  is_hub=url in (f"/{lang}/wiki/",f"/{lang}/observatory/")
  prefix=shell[:main]
  prefix=re.sub(r"<title>.*?</title>",f"<title>{E(title)} | CarboEvera</title>",prefix,count=1,flags=re.S)
  prefix=re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>','',prefix)
  seo=f'<link rel="canonical" href="{BASE}{url}"><meta name="robots" content="noindex,follow"><link rel="stylesheet" href="/knowledge-review.css">'
  _slug=url.strip("/").split("/",1)[1].replace("wiki/","") if "/wiki/" in url else ""
  if _slug in ("good-luck","bad-luck","good","bad","relative","absolute","reality","subject"):
   _i=["good-luck","bad-luck","good","bad","relative","absolute","reality","subject"].index(_slug); _cid=f"CE-CON-{_i+1:06}"
   _ver={"good-luck":VERSION,"bad-luck":BAD_VERSION,"good":GOOD_VERSION,"bad":BADQ_VERSION,"relative":REL_VERSION,"absolute":ABS_VERSION,"reality":REAL_VERSION,"subject":SUBJ_VERSION}[_slug]
   _desc=defs[lang][_i+8]
   seo+=f'<meta name="description" content="{E(_desc)}">'
   for _l in ("en","vi","fr"):
    seo+=f'<link rel="alternate" hreflang="{_l}" href="{BASE}/{_l}/wiki/{_slug}/">'
   seo+=f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/wiki/{_slug}/">'
   seo+='<meta name="ce:depth-classification" content="L0 L1 L2 L3 L4 L5">'
   if _slug in ("reality","subject"):
    seo+=f'<meta property="og:title" content="{E(title)} | CarboEvera"><meta property="og:description" content="{E(_desc)}"><meta property="og:image" content="{BASE}/wiki/assets/{_slug}.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:url" content="{BASE}{url}"><meta property="og:type" content="article">'
   seo+='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"DefinedTerm","@id":f"{BASE}{url}#{_cid}","name":title,"description":_desc,"inDefinedTermSet":f"{BASE}/{lang}/wiki/","termCode":_cid,"version":_ver},ensure_ascii=False)+'</script>'
   if _slug in ("reality","subject"):
    _kw={"reality":{"vi":"hiện thực, thực tại, tồn tại, bản thể luận, nhận thức luận, vận động, chuyển hóa","en":"reality, the real, existence, ontology, epistemology, motion, transformation"},
         "subject":{"vi":"chủ thể, tác nhân, trải nghiệm, nhận thức, ý thức","en":"subject, agent, experience, cognition, consciousness"}}[_slug][lang]
    seo+=f'<meta name="keywords" content="{E(_kw)}">'
    seo+='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"CarboEvera","item":f"{BASE}/{lang}/"},{"@type":"ListItem","position":2,"name":"Wiki","item":f"{BASE}/{lang}/wiki/"},{"@type":"ListItem","position":3,"name":title,"item":f"{BASE}{url}"}]},ensure_ascii=False)+'</script>'
  prefix=prefix.replace("</head>",seo+"</head>")
  prefix=re.sub(r'<meta (?:name="description"|property="og:[^"]+")[^>]*>','',prefix)
  if url in (f"/{lang}/wiki/reality/",f"/{lang}/wiki/subject/"):
   prefix=prefix.replace("</head>",f'<meta property="og:title" content="{E(title)} | CarboEvera"><meta property="og:description" content="{E(defs[lang][14 if url.endswith("/reality/") else 15])}"><meta property="og:image" content="{BASE}/wiki/assets/{url.strip(chr(47)).split(chr(47))[-1]}.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:url" content="{BASE}{url}"><meta property="og:type" content="article"></head>',1)
  if url==f"/{lang}/wiki/subject/":  # SUBJECT-IMG-001: og/twitter alt + twitter image
   _salt={"vi":"Tranh màu nước: một đứa trẻ có cánh trắng, mặc trang phục lá, bay giữa bầu trời sao và vươn tay về phía một thiên hà xoắn ốc rực sáng, bên cạnh là hành tinh có vành đai và Trái Đất","en":"Watercolor: a child with white wings, dressed in leaves, flying through a starry sky and reaching toward a bright spiral galaxy, with a ringed planet and Earth nearby"}[lang]
   prefix=prefix.replace('<meta property="og:image:type" content="image/jpeg">',f'<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1344"><meta property="og:image:height" content="756"><meta property="og:image:alt" content="{E(_salt)}">',1)
   prefix=re.sub(r'<meta name="twitter:image" content="[^"]*">',f'<meta name="twitter:image" content="{BASE}/wiki/assets/subject.jpg">',prefix,count=1)
   prefix=re.sub(r'<meta name="twitter:image:alt" content="[^"]*">',f'<meta name="twitter:image:alt" content="{E(_salt)}">',prefix,count=1)
  prefix=re.sub(r'window.CE_ROUTE_TYPE="[^"]+"','window.CE_ROUTE_TYPE="knowledge_review"',prefix)
  prefix=re.sub(r'window.CE_CONTENT_ID=[^;]+',lambda m:"window.CE_CONTENT_ID="+json.dumps(url.strip("/").split("/",1)[1]),prefix)
  other="en" if vi else "vi"
  if "/wiki/" in url or is_hub:
   route=url.strip("/").split("/",1)[1]
   for locale in ("en","vi","fr"):
    prefix=prefix.replace(f'href="/{locale}/preface/" data-ce-lang=',f'href="/{locale}/{route}/" data-ce-lang=')
  nav=f'<p><a href="/{lang}/wiki/">Encyclopedia</a> · <a href="/{lang}/observatory/">Observatory</a> · <a href="/{other}/{url.strip("/").split("/",1)[1]}/">'+("English" if vi else "Tiếng Việt")+'</a></p>'
  good_luck=url==f"/{lang}/wiki/good-luck/"
  version=VERSION if good_luck else (BAD_VERSION if url==f"/{lang}/wiki/bad-luck/" else (GOOD_VERSION if url==f"/{lang}/wiki/good/" else (BADQ_VERSION if url==f"/{lang}/wiki/bad/" else (REL_VERSION if url==f"/{lang}/wiki/relative/" else (ABS_VERSION if url==f"/{lang}/wiki/absolute/" else (REAL_VERSION if url==f"/{lang}/wiki/reality/" else (SUBJ_VERSION if url==f"/{lang}/wiki/subject/" else "0.1")))))))
  heading=f'<main id="main"><section class="block"><div class="wrap">{nav}<p class="eyebrow">'+("Bản phản biện · " if vi else "Public review · ")+version+f'</p><h1 class="sec">{E(title)}</h1>'
  footer=shell[shell.index("<footer",review_end):]
  if is_hub:
   label="Tìm kiếm theo tên hoặc nội dung" if vi else "Search by title or content"
   entries=[]
   if "observatory" in url:
    entries.extend((f"/{lang}/observatory/{slug}/", *info[lang], " ".join(info["concepts"]))
                   for slug,info in PUBLISHED.items())
    for i,s in enumerate(D["stories"],1):
     if f"story-{i:03}" in PUBLISHED:continue
     entries.append((f"/{lang}/observatory/story-{i:03}/",s[1 if vi else 0],s[4 if vi else 3],s[2]))
   else:
    for i,s in enumerate(["good-luck","bad-luck","good","bad","relative","absolute","reality","subject"]):
     entries.append((f"/{lang}/wiki/{s}/",defs[lang][i],defs[lang][i+8],s))
   cards=''.join(f'<li data-search="{E(t+" "+d+" "+tag)}"><a href="{u}"><strong>{E(t)}</strong></a><p>{E(d[:160])}…</p></li>' for u,t,d,tag in entries)
   if "observatory" in url:
    heading+='<p><a href="/fr/observatory/" lang="fr" hreflang="fr">Français</a></p>'
   content=f'<label for="krSearch">{label}</label><input id="krSearch" type="search" class="rv-input" placeholder="{label}"><p id="krCount" role="status"></p><ul class="kr-grid" id="krList">{cards}</ul>'
   content+='<script>(function(){const q=document.getElementById("krSearch"),items=[...document.querySelectorAll("#krList li")],count=document.getElementById("krCount");const norm=s=>s.normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase().replace(/đ/g,"d");function filter(){let n=0;const words=norm(q.value).trim().split(/\\s+/);items.forEach(el=>{el.hidden=!words.every(w=>norm(el.dataset.search).includes(w));if(!el.hidden)n++});count.textContent=n+" / "+items.length}q.addEventListener("input",filter);filter()})();</script>'
   result=prefix+heading+content+"</div></section></main>"+footer
  else:
   # Use original in-page review, including selected passage and shared limit.
   body=re.sub(r'<section><h2>.*?</form></section>','',body,flags=re.S)
   body=body.replace("<article>","").replace("</article>","")
   _semantic = url in (f"/{lang}/wiki/reality/", f"/{lang}/wiki/subject/")
   if _semantic:
    pass  # Reality/Subject keep real h2 headings, lists and tables (SEO + readability)
   elif good_luck or url in (f"/{lang}/wiki/bad-luck/",f"/{lang}/wiki/good/",f"/{lang}/wiki/bad/",f"/{lang}/wiki/relative/",f"/{lang}/wiki/absolute/"):
    body=re.sub(r'<h2( class="wiki-interactive")?>(.*?)</h2>',
                lambda m: f'<p role="heading" aria-level="2" class="preface-sec{" wiki-interactive" if m[1] else ""}"><strong>{m[2]}</strong></p>',body)
   else:
    body=re.sub(r'<h2>(.*?)</h2>',r'<p class="preface-sec"><strong>\1</strong></p>',body)
   if not _semantic:
    body=re.sub(r'<ul>(.*?)</ul>',lambda m:re.sub(r'<li>(.*?)</li>',r'<p>\1</p>',m.group(1)),body,flags=re.S)
   body=re.sub(r'(?<![>])<a ', '<a ',body)
   # Include links in paragraph-based pagination.
   if not _semantic:
    body=re.sub(r'(</p>)(<a .*?</a>)',r'\1<p>\2</p>',body)
   rv=re.sub(r'data-title="[^"]*"',f'data-title="{E(title)} · {version}"',review,count=1)
   rv=re.sub(r'data-path="[^"]*"',f'data-path="{url}"',rv,count=1)
   rv=re.sub(r'<input class="rv-input rv-name"[^>]*>','<input class="rv-input rv-name" id="rvName" type="hidden">',rv,count=1)
   rv=re.sub(r'<label class="rv-label" for="rvName">.*?</label>','',rv,count=1)
   rv=rv.replace('<form class="rv-form" novalidate>','<form class="rv-form" novalidate><p>'+("Không gửi thông tin cá nhân." if vi else "Do not share personal information.")+'</p>')
   if good_luck or url in (f"/{lang}/wiki/bad-luck/",f"/{lang}/wiki/good/",f"/{lang}/wiki/bad/",f"/{lang}/wiki/relative/",f"/{lang}/wiki/absolute/",f"/{lang}/wiki/reality/",f"/{lang}/wiki/subject/"):
    rv=rv.replace('<div class="rv-wrap"', '<div class="rv-wrap" id="wiki-discussion"',1)
   exports='<div class="controls"><button type="button" onclick="window.print()">'+("In / Lưu PDF" if vi else "Print / Save PDF")+'</button></div>'
   result=prefix+heading+shell[controls:start]+f'<article class="reader" id="scrollReader">{body}</article>'+exports+rv+"</div></section></main>"+reader_script+footer
   if _semantic:
    result=result.replace("reader.querySelectorAll('p')",
                          "reader.querySelectorAll(':scope > p,:scope > h2,:scope > h3,:scope > ul,:scope > ol,:scope > figure,:scope > nav.ce-toc,:scope > div.ce-table-wrap')")
  target.write_text(result.replace("<body ",'<body class="knowledge-page" ',1),encoding="utf-8")
with (ROOT/"knowledge-review.css").open("a",encoding="utf-8") as f:
 f.write("\n.kr-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:16px;list-style:none;padding:0}.kr-grid li{padding:20px;border:1px solid var(--muted);border-radius:14px}.kr-grid li[hidden]{display:none}.kr-grid p{overflow-wrap:anywhere}#krSearch{width:100%;max-width:680px;min-height:44px;font:inherit}@media print{header,footer,.controls,.rv-wrap,.settings-panel,.resume-banner,.focus-exit,.progress,#pagedWrap,nav,.skip-link,.wiki-interactive{display:none!important}#scrollReader{display:block!important;color:#111!important;background:white!important}#scrollReader a[href]::after{content:none!important}body{background:white!important;color:#111!important}}")
with (ROOT/"knowledge-review.css").open("a",encoding="utf-8") as f:
 f.write("""
.reader h2{font-size:1.35em;line-height:1.3;margin:1.6em 0 .55em;scroll-margin-top:96px}
.reader h3{font-size:1.12em;margin:1.3em 0 .45em}
.reader p{margin:.55em 0}
.reader ul,.reader ol{margin:.6em 0 1em;padding-left:1.4em}
.reader li{margin:.35em 0;line-height:1.65}
.ce-toc{border:1px solid var(--border,#888);border-radius:14px;padding:16px 22px;margin:1.2em 0;background:transparent}
.ce-toc p{margin:.1em 0 .55em}
.ce-toc ul.ce-toc-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.32em 2.4em;font-size:.92em;line-height:1.45}
.ce-toc li{margin:0}
.ce-toc a{color:inherit;background:transparent;text-decoration:none}
.ce-toc a:hover{color:var(--link);text-decoration:underline;text-underline-offset:3px}
.ce-toc a:focus-visible{outline:2px solid var(--link);outline-offset:2px;border-radius:4px}
@media(max-width:700px){.ce-toc ul.ce-toc-list{grid-template-columns:1fr}}
.ce-table-wrap{overflow-x:auto;margin:.8em 0 1.2em}
table.ce-terms{border-collapse:collapse;width:100%;font-size:.94em;line-height:1.55}
table.ce-terms th,table.ce-terms td{border:1px solid var(--muted,#888);padding:8px 12px;text-align:left;vertical-align:top}
table.ce-terms thead th{font-weight:700}
table.ce-terms tbody th{white-space:nowrap;font-weight:600}
""")
print("Applied shared localized reader shell and searchable catalogs.")

# Use shared CSS, which is already loaded by all existing page shells.
for url in routes:
 p=ROOT/url.strip("/")/"index.html"
 t=p.read_text(encoding="utf-8")
 t=t.replace('<h1 class="sec">','<h1 class="sec knowledge-title">')
 t=t.replace('<ul class="kr-grid"','<ul class="kr-grid knowledge-catalog"')
 t=t.replace('<p class="eyebrow">','<p class="eyebrow knowledge-kicker">',1)
 p.write_text(t,encoding="utf-8")

# The astronomy catalog is public knowledge reused by the optional game practice.
from publish_astronomy import publish as publish_astronomy
print(f"Published {publish_astronomy()} public astronomy records and VI Stardust practice")

# Render the editorial astronomy articles and the canonical Encyclopedia index.
from publish_astronomy_wiki import publish as publish_astronomy_wiki
print(f"Published {publish_astronomy_wiki()} bilingual astronomy Wiki articles")

# Game mechanics stay in separate publishers; all consume the same generated
# catalog so names and object identities do not drift across game releases.
from publish_voyage_encounters import publish as publish_voyage_encounters
from publish_gravity_encounters import publish as publish_gravity_encounters
from publish_breaker_encounters import publish as publish_breaker_encounters
from publish_primeval_drop import publish as publish_primeval_drop

_repo = ROOT.resolve().parent
_game_catalog = json.loads((ROOT / "adventure/astronomy-catalog.v1.json").read_text(encoding="utf-8"))
for _game, _publish in (
    ("Solar System Voyage", publish_voyage_encounters),
    ("Gravity Slingshot", publish_gravity_encounters),
    ("Orbital Saucer Breaker", publish_breaker_encounters),
    ("Primeval Drop", publish_primeval_drop),
):
    _publish(_repo, _game_catalog)
    print(f"Published catalog-backed encounters for {_game}")



# CarboEvera Wiki knowledge system (2026-12-15): the canonical Wiki home
# (registry-driven search/filter/graph, VI/EN/FR) is the final hub page.
# It links the good-luck/bad-luck review articles, Astronomy Library and
# Observatory generated above; those pages themselves are untouched.
import shutil as _shutil
for _loc in ("en", "vi", "fr"):
    _src = Path("publishing/wiki-home") / f"{_loc}.html"
    if _src.is_file():
        _dst = ROOT / _loc / "wiki" / "index.html"
        _dst.parent.mkdir(parents=True, exist_ok=True)
        _shutil.copyfile(_src, _dst)
        print(f"Wiki knowledge-system home published for {_loc}")

# Good Luck V3.0 FR page (canonical CE-CON-000001): published last so the
# EN/VI workflow above never overwrites it.
_src = Path("publishing/wiki-good-luck/fr.html")
if _src.is_file():
    _dst = ROOT / "fr" / "wiki" / "good-luck" / "index.html"
    _dst.parent.mkdir(parents=True, exist_ok=True)
    _shutil.copyfile(_src, _dst)
    print("Good Luck V3.0 FR page published")
_src = Path("publishing/wiki-good-luck/fr-bad-luck.html")
if _src.is_file():
    _dst = ROOT / "fr" / "wiki" / "bad-luck" / "index.html"
    _dst.parent.mkdir(parents=True, exist_ok=True)
    _shutil.copyfile(_src, _dst)
    print("Bad Luck FR page published")


# Good V1.0 FR page (canonical CE-CON-000003): published last.
_src = Path("publishing/wiki-good/fr.html")
if _src.is_file():
    _dst = ROOT / "fr" / "wiki" / "good" / "index.html"
    _dst.parent.mkdir(parents=True, exist_ok=True)
    _shutil.copyfile(_src, _dst)
    print("Good V1.0 FR page published")


# Bad V1.0 FR page (canonical CE-CON-000004): published last.
_src = Path("publishing/wiki-bad/fr.html")
if _src.is_file():
    _dst = ROOT / "fr" / "wiki" / "bad" / "index.html"
    _dst.parent.mkdir(parents=True, exist_ok=True)
    _shutil.copyfile(_src, _dst)
    print("Bad V1.0 FR page published")


# Relative V1.1 FR page (canonical CE-CON-000005): published last.
_src = Path("publishing/wiki-relative/fr.html")
if _src.is_file():
    _dst = ROOT / "fr" / "wiki" / "relative" / "index.html"
    _dst.parent.mkdir(parents=True, exist_ok=True)
    _shutil.copyfile(_src, _dst)
    print("Relative V1.1 FR page published")



# Absolute V1.1 FR page (canonical CE-CON-000006): published last.
_src = Path("publishing/wiki-absolute/fr.html")
if _src.is_file():
    _dst = ROOT / "fr" / "wiki" / "absolute" / "index.html"
    _dst.parent.mkdir(parents=True, exist_ok=True)
    _shutil.copyfile(_src, _dst)
    print("Absolute V1.1 FR page published")


# Observatory / Tan man registry hub (2026-12-15): generated pages applied
# last so earlier workflow steps never overwrite the registry-driven hub.
import shutil as _sh
_obs_src = Path("publishing/observatory")
if _obs_src.is_dir():
    for _loc in ("vi", "en", "fr"):
        _s = _obs_src / _loc
        if _s.is_dir():
            _d = ROOT / _loc / "observatory"
            if _d.exists():
                _sh.rmtree(_d)
            _sh.copytree(_s, _d)
    _s = _obs_src / "registry"
    if _s.is_dir():
        _d = ROOT / "observatory" / "registry"
        if _d.exists():
            _sh.rmtree(_d)
        _sh.copytree(_s, _d)
    _s = _obs_src / "assets"  # story cover images (registry image field)
    if _s.is_dir():
        _d = ROOT / "observatory" / "assets"
        if _d.exists():
            _sh.rmtree(_d)
        _sh.copytree(_s, _d)
    print("Observatory registry hub published")



# Reality V1.2 FR page (canonical CE-CON-000007): published last.
_src = Path("publishing/wiki-reality/fr.html")
if _src.is_file():
    _dst = ROOT / "fr" / "wiki" / "reality" / "index.html"
    _dst.parent.mkdir(parents=True, exist_ok=True)
    _shutil.copyfile(_src, _dst)
    print("Reality V1.2 FR page published")

# Reality illustration assets (Thọ's image): published from publishing/.
for _name in ("reality.webp", "reality.jpg"):
    _src = Path("publishing/wiki-reality") / _name
    if _src.is_file():
        _dst = ROOT / "wiki" / "assets" / _name
        _dst.parent.mkdir(parents=True, exist_ok=True)
        _shutil.copyfile(_src, _dst)
        print(f"Reality asset {_name} published")


# Subject V1.0 FR page (canonical CE-CON-000008): published last.
_src = Path("publishing/wiki-subject/fr.html")
if _src.is_file():
    _dst = ROOT / "fr" / "wiki" / "subject" / "index.html"
    _dst.parent.mkdir(parents=True, exist_ok=True)
    _shutil.copyfile(_src, _dst)
    print("Subject V1.0 FR page published")

# Subject illustration assets (Thọ's image): published from publishing/.
for _name in ("subject.webp", "subject.jpg"):
    _src = Path("publishing/wiki-subject") / _name
    if _src.is_file():
        _dst = ROOT / "wiki" / "assets" / _name
        _dst.parent.mkdir(parents=True, exist_ok=True)
        _shutil.copyfile(_src, _dst)
        print(f"Subject asset {_name} published")

