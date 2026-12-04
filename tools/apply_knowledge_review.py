import json, re, html
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
ROOT=Path("site")
D=json.loads(Path("publishing/knowledge-review.json").read_text(encoding="utf-8"))
assert len(D["stories"])==20
E=lambda s:html.escape(str(s),quote=True)
BASE="https://carboevera.com"
defs={
"en":["Good luck","Bad luck","Good luck is a chance outcome that a subject perceives as beneficial to themselves, arising from interactions and conditions not entirely within their control, in relation to their needs, goals and circumstances at the time of the event.","Bad luck is a chance outcome that a subject perceives as unfavorable to themselves, arising from interactions and conditions not entirely within their control, in relation to their needs, goals and circumstances at the time of the event."],
"vi":["May mắn","Xui xẻo","May mắn là kết quả ngẫu nhiên mà chủ thể thấy có lợi ích cho chính mình, hình thành từ các mối liên hệ và điều kiện không hoàn toàn nằm trong khả năng kiểm soát của chủ thể, xét theo nhu cầu, mục tiêu và hoàn cảnh của chủ thể tại thời điểm xảy ra sự việc.","Xui xẻo là kết quả ngẫu nhiên mà chủ thể thấy gây bất lợi cho chính mình, hình thành từ các mối liên hệ và điều kiện không hoàn toàn nằm trong khả năng kiểm soát của chủ thể, xét theo nhu cầu, mục tiêu và hoàn cảnh của chủ thể tại thời điểm xảy ra sự việc."]}
routes=[]
for lang in defs:
 vi=lang=="vi"
 wiki="Bách khoa tri thức" if vi else "Encyclopedia of Becoming"
 obs="Tản mạn" if vi else "The Observatory"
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
 slugs=["good-luck","bad-luck"]
 def storylink(i,s):return link(f"observatory/story-{i:03}",s[1 if vi else 0])
 page("wiki",wiki,"<p>"+("Thực tại khách quan, khoa học và thực tiễn là nền tảng. Định nghĩa mở cho phản biện và phát triển." if vi else "Objective reality, science and practice ground our understanding. Definitions evolve through open inquiry.")+"</p><ul>"+''.join("<li>"+link("wiki/"+s,defs[lang][i])+"</li>" for i,s in enumerate(slugs))+"</ul>",wiki)
 for i,s in enumerate(slugs):
  title=defs[lang][i];definition=defs[lang][i+2];cid=f"CE-CON-{i+1:06}"
  simple=("Khi một điều tình cờ mang lại lợi ích cho mình." if i==0 else "Khi một điều tình cờ gây bất lợi cho mình.") if vi else ("When something happens by chance and helps you." if i==0 else "When something happens by chance and causes you trouble.")
  body=f'<p>{cid} · 0.1 · CarboEvera</p><h2>'+("Định nghĩa nguyên bản" if vi else "Original definition")+f'</h2><p id="definition">{E(definition)}</p><h2>'+("Hiểu đơn giản" if vi else "In simple words")+f'</h2><p>{E(simple)}</p><p>'+("Mưa có thể giúp vườn cây nhưng làm hỏng buổi dã ngoại. Ngẫu nhiên không có nghĩa là không có nguyên nhân. Đây là cách diễn giải của CarboEvera, mở cho phản biện." if vi else "Rain can help a garden and spoil a picnic. Chance does not mean an absence of causes. This is CarboEvera's interpretation, open to revision.")+'</p><h2>'+("Khái niệm liên quan" if vi else "Related concept")+'</h2>'+link("wiki/"+slugs[1-i],defs[lang][1-i])+'<h2>'+("Truyện liên quan" if vi else "Related stories")+'</h2><ul>'+''.join("<li>"+storylink(j,t)+"</li>" for j,t in enumerate(D["stories"],1) if t[2]==s)+'</ul>'+form(cid,"wiki/"+s)
  page("wiki/"+s,title,body,definition)
 page("observatory",obs,"<p>"+("20 truyện cực ngắn ngoài Canon · Học mà không cảm thấy mình đang học." if vi else "20 non-canon microstories · Invisible Learning.")+"</p><ol>"+''.join("<li>"+storylink(i,s)+"</li>" for i,s in enumerate(D["stories"],1))+"</ol>",obs)
 for i,s in enumerate(D["stories"],1):
  title=s[1 if vi else 0];story=s[4 if vi else 3]
  body=f'<p>OBS-{i:06} · '+("Ngoài Canon" if vi else "Non-canon")+'</p><article><p>'+E(story)+'</p></article><h2>'+("Khám phá thêm" if vi else "Explore further")+'</h2>'+link("wiki/"+s[2],defs[lang][slugs.index(s[2])])
  if i==6:body+='<p>'+("Nếu đồng xu công bằng và các lần tung độc lập, xác suất mặt sấp ở lần tiếp theo vẫn là 50%." if vi else "For a fair coin with independent tosses, the next toss still has a 50% chance of tails.")+'</p>'
  body+='<p>'+link("observatory",obs)+'</p>'
  page(f"observatory/story-{i:03}",title,body,story[:150])
 for p in (ROOT/lang).rglob("index.html"):
  if p.relative_to(ROOT/lang).parts[0] in ("wiki","observatory"):continue
  t=p.read_text(encoding="utf-8")
  if 'data-knowledge-review' in t:continue
  links=f'<a data-knowledge-review class="desk" href="/{lang}/wiki/">{E(wiki)}</a><a class="desk" href="/{lang}/observatory/">{E(obs)}</a>'
  if '<span class="theme-wrap">' in t:t=t.replace('<span class="theme-wrap">',links+'<span class="theme-wrap">',1)
  t=re.sub(r'(<aside class="drawer"[^>]*>.*?<h3[^>]*>CarboEvera</h3>)',lambda m:m.group(1)+link("wiki",wiki)+link("observatory",obs),t,count=1,flags=re.S)
  p.write_text(t,encoding="utf-8")
(ROOT/"knowledge-review.css").write_text(".kr{max-width:760px;margin:0 auto;padding:24px;line-height:1.8}.kr nav{display:flex;flex-wrap:wrap;gap:12px}.kr-status{font-size:.9rem;color:inherit}.kr article{font-size:1.2rem}.kr li{margin:.7rem 0}.kr form{display:grid;gap:10px}.kr textarea,.kr select,.kr button{font:inherit;padding:10px;border:1px solid #888;border-radius:8px;max-width:100%;color:inherit;background:transparent}.kr a{text-decoration:underline}.kr button{cursor:pointer}.kr h1{line-height:1.2}",encoding="utf-8")
assert len(routes)==48
for url in routes:
 p=ROOT/url.strip("/")/"index.html"
 assert p.is_file()
 for href in re.findall(r'href="(/[^"]+)"',p.read_text(encoding="utf-8")):
  target=ROOT/href.strip("/")
  assert target.is_file() or (target/"index.html").is_file(),(url,href)
print("Validated 48 public review pages and local href targets; feedback delivery not tested.")
