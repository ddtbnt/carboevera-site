/* CarboEvera Play & Discover hub — catalog, codex, timeline, element map, daily challenge. */
(function(){
"use strict";
var lang=document.documentElement.lang==="vi"?"vi":document.documentElement.lang==="fr"?"fr":"en";
var I=(window.CE_I18N&&window.CE_I18N[lang])||{};
function t(k){return I[k]||k;}
function lsGet(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d;}catch(e){return d;}}
function lsSet(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");}
var gamesAll=lsGet("ce-games-v1",{});
function rec(id){return gamesAll[id]||{best:0,stars:0,plays:0};}
function played(id){return (rec(id).plays||0)>0;}
function starsOf(id){return rec(id).stars||0;}
function starsText(n){var s="";for(var i=0;i<3;i++)s+=i<n?"★":"☆";return s;}
var discovery=lsGet("ce-discovery-v1",{met:{},eras:[],elements:[]});
if(!discovery.met)discovery.met={}; if(!discovery.eras)discovery.eras=[]; if(!discovery.elements)discovery.elements=[];
function saveDiscovery(){lsSet("ce-discovery-v1",discovery);}
/* Analytics (disabled by default): aggregate-only, fail-safe */
function ceTrack(n,p){try{if(!window.CEAnalytics){document.addEventListener("DOMContentLoaded",function(){try{if(window.CEAnalytics)CEAnalytics.track(n,p);}catch(e){}});return;}CEAnalytics.track(n,p);}catch(e){}}
function ceElementId(sym){return "element-"+String(sym).toLowerCase();}
function ceCharContentId(charId,sprite){try{if(sprite&&/^(carbo(-[a-z]+)?|oxy|nitro|helios|hydra)$/.test(sprite))return sprite;}catch(e){}return charId;}
var _actSeen={};function actLearn(k){if(_actSeen[k])return;_actSeen[k]=1;try{if(window.CE_act)CE_act("learn");}catch(e){}}
var elementsGot=lsGet("ce-elements",[]); if(!Array.isArray(elementsGot))elementsGot=[];
var reading=lsGet("carboevera.reading.v1",{}); var readChapter=Object.keys(reading||{}).length>0;
var quests=lsGet("ce-quests",{}); var questsDone=Object.keys(quests||{}).filter(function(k){return quests[k];}).length;
var bank=(lang==="vi"&&window.ELEMENT_STORIES_VI)?window.ELEMENT_STORIES_VI:(lang==="fr"&&window.ELEMENT_STORIES_FR)?window.ELEMENT_STORIES_FR:(window.ELEMENT_STORIES||[]);
var hubBase=lang==="vi"?"/vi/adventure/":lang==="fr"?"/fr/adventure/":"/adventure/";
function gameHref(g){return g.isNew?hubBase+"games/"+g.slug+"/":"#games";}
function charName(id){var c=(window.CE_CHARS_INFO||[]).filter(function(x){return x.id===id;})[0];return c?c.name:id;}
function gameById(id){return (window.CE_GAMES||[]).filter(function(g){return g.id===id;})[0];}

/* ---------- Daily challenge ---------- */
(function(){
 var el=document.getElementById("dailyBanner"); if(!el)return;
 var d=new Date(); var seed=d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate();
 var news=(window.CE_GAMES||[]).filter(function(g){return g.isNew;});
 var feat=news[seed%news.length];
 var isCode=feat.id==="genetic-code-breaker";
 var href=hubBase+"games/"+feat.slug+"/"+"?daily=1";
 el.innerHTML="<h3>📅 "+t("daily")+" — "+esc(feat.title[lang])+"</h3><p>"+t("dailyText")+(isCode?" "+t("dailyCode"):"")+"</p>"+
  '<p><a class="btn btn-gold" href="'+href+'">▶ '+t("play")+" — "+esc(feat.title[lang])+"</a></p>";
})();

/* ---------- Catalog ---------- */
var showCount=(window.innerWidth<760)?12:99;
function filteredGames(){
 var q=(document.getElementById("catSearch").value||"").toLowerCase();
 var ch=document.getElementById("catChar").value, gr=document.getElementById("catGroup").value,
     df=document.getElementById("catDiff").value, vo=document.getElementById("catVol").value;
 return (window.CE_GAMES||[]).filter(function(g){
   if(ch&&g.chars.indexOf(ch)<0)return false;
   if(gr&&g.group!==gr)return false;
   if(df&&g.diff!==df)return false;
   if(vo&&g.vol!==+vo)return false;
   if(q){var hay=(g.title.en+" "+g.title.vi+" "+(g.title.fr||"")+" "+g.desc.en+" "+g.desc.vi+" "+(g.desc.fr||"")+" "+g.chars.map(charName).join(" ")).toLowerCase();if(hay.indexOf(q)<0)return false;}
   return true;
 });
}
function renderCatalog(){
 var grid=document.getElementById("catalogGrid"); if(!grid)return;
 var list=filteredGames();
 var shown=list.slice(0,showCount);
 grid.innerHTML=shown.map(function(g){
   var r=rec(g.id);
   var sub=(lang==="vi"||lang==="fr")?('<div class="gc-sub">'+esc(g.title.en)+"</div>"):"";
   return '<article class="game-card2"><div class="gc-top"><div class="gc-icon">'+g.icon+'</div><div><h3>'+esc(g.title[lang])+"</h3>"+sub+"</div></div>"+
    "<p>"+esc(g.desc[lang])+"</p>"+
    '<div class="gc-meta"><span>'+(g.isNew?t("newGame"):t("classic"))+"</span><span>"+t(g.group)+"</span><span>"+t(g.diff)+"</span><span>"+t("volume")+" "+g.vol+"</span><span>"+g.chars.map(charName).join(" · ")+"</span></div>"+
    '<div class="gc-score"><span>'+t("best")+": <b>"+(r.best||0)+'</b></span><span class="gc-stars">'+starsText(r.stars||0)+"</span></div>"+
    (g.isNew
      ? '<a class="btn btn-gold gc-play" href="'+gameHref(g)+'">▶ '+t("play")+"</a>"
      : '<button class="btn btn-gold gc-play" type="button" data-oldgame="'+g.id+'">▶ '+t("play")+"</button>")+
    "</article>";
 }).join("");
 grid.querySelectorAll("[data-oldgame]").forEach(function(b){b.addEventListener("click",function(){
   var sel=document.getElementById("game"); if(sel)sel.value=b.getAttribute("data-oldgame");
   var st=document.getElementById("start"); if(st)st.click();
   var board=document.getElementById("board"); if(board)board.scrollIntoView({behavior:"smooth"});
 });});
 var more=document.getElementById("catMore");
 if(more){more.hidden=list.length<=showCount;more.textContent=t("showMore")+" ("+(list.length-showCount)+")";}
}
["catSearch","catChar","catGroup","catDiff","catVol"].forEach(function(id){
 var el=document.getElementById(id); if(el)el.addEventListener("input",function(){showCount=(window.innerWidth<760)?12:99;renderCatalog();});
});
var moreBtn=document.getElementById("catMore");
if(moreBtn)moreBtn.addEventListener("click",function(){showCount+=12;renderCatalog();});
renderCatalog();

/* ---------- Codex ---------- */
function formUnlocked(charId,idx){
 var met=!!discovery.met[charId];
 function anyPlayed(ids){return ids.some(played);}
 if(charId==="carbo"){
   if(idx===0)return met||anyPlayed(["stardust-flap","element-fusion-2048","hop","puzzle","elements","time"]);
   if(idx===1)return played("stardust-flap");
   if(idx===2)return starsOf("stardust-flap")>=2||starsOf("element-fusion-2048")>=2;
   if(idx===3)return (starsOf("stardust-flap")>=3||starsOf("element-fusion-2048")>=3||starsOf("hop")>=3)&&readChapter;
 }
 if(charId==="hydra"){
   if(idx===0)return met||anyPlayed(["primeval-drop","genetic-code-breaker","find"]);
   if(idx===1)return played("primeval-drop");
   if(idx===2)return starsOf("primeval-drop")>=2||elementsGot.length>=12;
 }
 if(charId==="helios"){
   if(idx===0)return met||anyPlayed(["solar-flare-dash","gravity-slingshot","orbital-saucer-breaker","element-fusion-2048"]);
   if(idx===1)return played("solar-flare-dash")||played("gravity-slingshot");
   if(idx===2)return starsOf("gravity-slingshot")>=2||starsOf("orbital-saucer-breaker")>=2;
 }
 if(charId==="oxy"){
   if(idx===0)return met||anyPlayed(["biosphere-balance","earth","elements","orbital-saucer-breaker"]);
   if(idx===1)return played("biosphere-balance")||played("earth");
   if(idx===2)return starsOf("biosphere-balance")>=2;
 }
 if(charId==="nitro"){
   if(idx===0)return met||anyPlayed(["genetic-code-breaker","biosphere-balance"]);
   if(idx===1)return played("genetic-code-breaker")||played("biosphere-balance");
   if(idx===2)return starsOf("genetic-code-breaker")>=2||starsOf("biosphere-balance")>=2;
 }
 return false;
}
function charState(c){
 var highest=-1;
 c.forms.forEach(function(f,i){if(formUnlocked(c.id,i))highest=i;});
 if(highest<0)return{label:t("unmet"),highest:-1};
 if(highest===c.forms.length-1&&highest>0)return{label:t("upgraded"),highest:highest};
 return{label:t("unlocked"),highest:highest};
}
function renderCodex(){
 var cg=document.getElementById("codexGrid"); if(!cg)return;
 cg.innerHTML=(window.CE_CHARS_INFO||[]).map(function(c,i){
   var st=charState(c);
   var forms=c.forms.map(function(f,fi){return '<span class="'+(formUnlocked(c.id,fi)?"":"locked")+'" title="'+esc(f.name[lang])+'">'+f.emoji+"</span>";}).join("");
   var img=(window.CE_CHARS&&window.CE_CHARS[c.sprite])||"";
   return '<button class="codex-card" type="button" data-codex="'+i+'"><img src="'+img+'" alt="'+esc(c.name)+'" width="96" height="96" loading="lazy"><h3>'+esc(c.name)+"</h3><p>"+esc(c.atomic[lang])+'</p><div class="forms">'+forms+'</div><p><small>'+st.label+"</small></p></button>";
 }).join("");
 cg.querySelectorAll("[data-codex]").forEach(function(el){el.addEventListener("click",function(){showCodex(+el.getAttribute("data-codex"));});});
 checkFormUnlocks();
}
function checkFormUnlocks(){
 try{
  var chars=window.CE_CHARS_INFO||[];
  function unlockedForms(){var out=[];chars.forEach(function(c){c.forms.forEach(function(f,fi){if(formUnlocked(c.id,fi))out.push({charId:c.id,sprite:f.sprite,key:c.id+":"+fi});});});return out;}
  if(!Array.isArray(discovery.formsSeen)){discovery.formsSeen=unlockedForms().map(function(u){return u.key;});saveDiscovery();return;}
  var changed=false;
  unlockedForms().forEach(function(u){if(discovery.formsSeen.indexOf(u.key)<0){discovery.formsSeen.push(u.key);changed=true;ceTrack("discovery_card_unlock",{content_id:ceCharContentId(u.charId,u.sprite),unlock_kind:"character"});}});
  if(changed)saveDiscovery();
 }catch(e){}
}
function showCodex(i){
 var c=(window.CE_CHARS_INFO||[])[i]; if(!c)return; actLearn("codex:"+c.id);
 if(!discovery.met[c.id]){discovery.met[c.id]=true;saveDiscovery();ceTrack("discovery_card_unlock",{content_id:ceCharContentId(c.id,c.sprite),unlock_kind:"character"});renderCodex();}
 checkFormUnlocks();
 var d=document.getElementById("codexDetail"); if(!d)return;
 var g=gameById(c.game);
 var formsHtml=c.forms.map(function(f,fi){
   var un=formUnlocked(c.id,fi);
   var stLabel=un?(fi===c.forms.length-1&&fi>0?t("upgraded"):t("unlocked")):t("unmet");
   var img=(window.CE_CHARS&&window.CE_CHARS[f.sprite])||"";
   return '<div class="form-row'+(un?"":" locked")+'"><img src="'+img+'" alt=""><div><b>'+f.emoji+" "+esc(f.name[lang])+'</b> <span class="st">'+stLabel+"</span>"+
    (un?"":"<br><small>"+t("howUnlock")+": "+esc(f.how[lang])+"</small>")+"</div></div>";
 }).join("");
 d.hidden=false;
 d.innerHTML="<h3 style=\"font-family:var(--font-display);margin-top:0\">"+esc(c.name)+" — "+esc(c.atomic[lang])+"</h3>"+
  "<p>"+esc(c.role[lang])+"</p><p><b>"+t("strength")+":</b> "+esc(c.strength[lang])+"</p>"+
  "<p><i>"+esc(c.quote[lang])+"</i></p><p><b>"+t("firstAppears")+":</b> "+esc(c.chapter[lang])+"</p>"+
  formsHtml+
  (g?'<p><a class="btn btn-gold" href="'+gameHref(g)+'">▶ '+t("playLinked")+": "+esc(g.title[lang])+"</a></p>":"");
 d.scrollIntoView({behavior:"smooth",block:"nearest"});
}
renderCodex();

/* ---------- Timeline ---------- */
function renderTimeline(){
 var strip=document.getElementById("timelineStrip"); if(!strip)return;
 var icons=["✨","🌋","🌊","💨","🐚","🦕","🐒","🦣","🔥","🚀"];
 strip.innerHTML=(window.CE_ERAS||[]).map(function(e,i){
   var seen=discovery.eras.indexOf(i)>=0;
   return '<button class="tl-anchor" type="button" data-era="'+i+'" aria-pressed="false"><span class="dot">'+icons[i]+'</span><span class="vn">'+(i+1)+". "+esc(e.name[lang])+'</span><span class="vw">'+esc(e.when[lang])+"</span>"+(seen?'<span class="seen">✓ '+t("visited")+"</span>":"")+"</button>";
 }).join("");
 strip.querySelectorAll("[data-era]").forEach(function(el){el.addEventListener("click",function(){showEra(+el.getAttribute("data-era"));});});
 showEra(0);
}
function showEra(i){
 var e=(window.CE_ERAS||[])[i]; if(!e)return; actLearn("era:"+i);
 document.querySelectorAll("[data-era]").forEach(function(el){el.setAttribute("aria-pressed",String(+el.getAttribute("data-era")===i));});
 if(discovery.eras.indexOf(i)<0){discovery.eras.push(i);saveDiscovery();ceTrack("discovery_card_unlock",{content_id:"vol-00"+i,unlock_kind:"era"});
   var btn=document.querySelector('[data-era="'+i+'"]'); if(btn&&!btn.querySelector(".seen"))btn.insertAdjacentHTML("beforeend",'<span class="seen">✓ '+t("visited")+"</span>");}
 var g=gameById(e.game);
 var d=document.getElementById("timeDetail"); if(!d)return;
 d.innerHTML="<h3 style=\"font-family:var(--font-display);margin:.4em 0\">"+(i+1)+". "+esc(e.name[lang])+"</h3><p><b>"+esc(e.when[lang])+"</b></p><p>"+esc(e.event[lang])+"</p>"+
  '<p style="display:flex;gap:10px;flex-wrap:wrap">'+(g?'<a class="btn btn-gold" href="'+gameHref(g)+'">▶ '+t("playEra")+": "+esc(g.title[lang])+"</a>":"")+
  '<a class="btn btn-ink" href="/'+lang+'/ages/vol-00'+i+'/">'+t("readAge")+"</a></p>";
}
renderTimeline();

/* ---------- Element map ---------- */
window.renderElements=function(){
 var eg=document.getElementById("elementGrid"); if(!eg)return;
 elementsGot=lsGet("ce-elements",[]); if(!Array.isArray(elementsGot))elementsGot=[];
 eg.innerHTML=bank.map(function(e,i){
   var has=elementsGot.indexOf(e[0])>=0;
   return '<button class="el-card'+(has?"":" locked")+'" type="button" data-el="'+i+'"><div class="sym">'+(has?e[0]:"?")+"</div><small>"+(has?esc(e[1]):t("undiscovered"))+"</small></button>";
 }).join("");
 eg.querySelectorAll("[data-el]").forEach(function(el){el.addEventListener("click",function(){showElement(+el.getAttribute("data-el"));});});
 var sub=document.getElementById("elementCount");
 if(sub)sub.textContent=t("collection")+": "+elementsGot.length+" / "+bank.length+" "+t("elementsOf")+".";
};
function showElement(i){
 var e=bank[i]; if(!e)return; actLearn("el:"+e[0]);
 var d=document.getElementById("elementDetail"); if(!d)return;
 var has=elementsGot.indexOf(e[0])>=0;
 d.hidden=false;
 if(!has){d.innerHTML="<h3 style=\"font-family:var(--font-display);margin-top:0\">🔒 "+t("undiscovered")+"</h3><p>"+t("finishExpedition")+"</p>";d.scrollIntoView({behavior:"smooth",block:"nearest"});return;}
 ceTrack("science_article_open",{content_id:ceElementId(e[0]),entry_point:"element_map"});
 if(discovery.elements.indexOf(e[0])<0){discovery.elements.push(e[0]);saveDiscovery();ceTrack("discovery_card_unlock",{content_id:ceElementId(e[0]),unlock_kind:"element"});}
 var map=(window.CE_ELEMENT_MAP||{})[e[0]]||{vol:1,games:[]};
 var era=(window.CE_ERAS||[])[map.vol-1];
 var links=map.games.map(function(id){var g=gameById(id);return g?'<a class="btn btn-ink" href="'+gameHref(g)+'">▶ '+esc(g.title[lang])+"</a>":"";}).join(" ");
 d.innerHTML="<h3 style=\"font-family:var(--font-display);margin-top:0\">"+e[0]+" — "+esc(e[1])+" ("+esc(e[2])+")</h3><p>"+esc(e[3])+"</p>"+
  "<p><b>"+(lang==="vi"?"Câu hỏi kỳ diệu:":lang==="fr"?"Le grand pourquoi :":"Wonder Question:")+"</b> "+esc(e[4])+"</p>"+
  (era?"<p><b>"+t("eraOf")+":</b> "+t("volume")+" "+map.vol+" — "+esc(era.name[lang])+"</p>":"")+
  (links?"<p><b>"+t("linkedGames")+':</b></p><p style="display:flex;gap:8px;flex-wrap:wrap">'+links+"</p>":"");
 d.scrollIntoView({behavior:"smooth",block:"nearest"});
}
window.renderElements();

/* ---------- Character picker (legacy board) ---------- */
(function(){
 var grid=document.getElementById("charGrid"); if(!grid)return;
 var CHARS=[
 ["carbo-stardust","✨",{en:"Carbo · Stardust",vi:"Carbo · Bụi Sao",fr:"Carbo · Poussière d’étoiles"},{en:"Before Earth — curious and bright",vi:"Trước Trái Đất — tò mò và rạng rỡ",fr:"Avant la Terre — curieux et lumineux"}],
 ["carbo-ember","🔥",{en:"Carbo · Ember",vi:"Carbo · Than Hồng",fr:"Carbo · Braise"},{en:"Hadean — brave in the fire",vi:"Hadean — dũng cảm trong lửa",fr:"Hadéen — courageux dans le feu"}],
 ["carbo-ocean","🌊",{en:"Carbo · Ocean",vi:"Carbo · Đại Dương",fr:"Carbo · Océan"},{en:"Archean — gentle explorer of seas",vi:"Archean — nhà thám hiểm biển dịu dàng",fr:"Archéen — doux explorateur des mers"}],
 ["carbo-bloom","🌿",{en:"Carbo · Bloom",vi:"Carbo · Mầm Xanh",fr:"Carbo · Bourgeon"},{en:"Proterozoic — keeper of first green",vi:"Proterozoic — người giữ màu xanh đầu tiên",fr:"Protérozoïque — gardien de la première verdure"}],
 ["carbo-shell","🐚",{en:"Carbo · Shell",vi:"Carbo · Vỏ Ốc",fr:"Carbo · Coquille"},{en:"Paleozoic — armored and kind",vi:"Paleozoic — có giáp và hiền lành",fr:"Paléozoïque — blindé et bienveillant"}],
 ["carbo-giant","🦕",{en:"Carbo · Giant",vi:"Carbo · Khổng Lồ",fr:"Carbo · Géant"},{en:"Mesozoic — mighty friend of giants",vi:"Mesozoic — bạn hùng mạnh của khổng lồ",fr:"Mésozoïque — puissant ami des géants"}],
 ["carbo-frost","❄️",{en:"Carbo · Frost",vi:"Carbo · Băng Giá",fr:"Carbo · Givre"},{en:"Quaternary — resilient in the ice",vi:"Quaternary — bền bỉ trong băng",fr:"Quaternaire — courageux dans la glace"}],
 ["carbo-starlight","🌟",{en:"Carbo · Starlight",vi:"Carbo · Ánh Sao",fr:"Carbo · Lumière d’étoile"},{en:"Humanity & Beyond — the Child of Stars",vi:"Nhân loại & Xa hơn — Đứa trẻ của những vì sao",fr:"L’humanité et au-delà — l’Enfant des étoiles"}],
 ["hydra","💧",{en:"Hydra",vi:"Hydra",fr:"Hydra"},{en:"Mother of Carbo — water and care",vi:"Mẹ của Carbo — nước và yêu thương",fr:"Mère de Carbo — eau et tendresse"}],
 ["oxy","🫧",{en:"Oxy",vi:"Oxy",fr:"Oxy"},{en:"Independent friend — breath of life",vi:"Người bạn độc lập — hơi thở của sự sống",fr:"Amie indépendante — souffle de la vie"}],
 ["nitro","⚡",{en:"Nitro",vi:"Nitro",fr:"Nitro"},{en:"Rival and ally — swift and bold",vi:"Đối thủ và đồng minh — nhanh nhẹn và táo bạo",fr:"Rival et allié — vif comme l’éclair"}],
 ["helios","☀️",{en:"Helios",vi:"Helios",fr:"Helios"},{en:"Father symbol — light of the young Sun",vi:"Biểu tượng người cha — ánh sáng của Mặt Trời trẻ",fr:"Figure paternelle — lumière du jeune Soleil"}]];
 var saved="carbo-starlight"; try{saved=localStorage.getItem("ce-character")||saved;}catch(e){}
 var art="cartoon"; try{art=localStorage.getItem("ce-art")||"cartoon";}catch(e){}
 var isDesktop=window.matchMedia("(min-width:1024px) and (pointer:fine)").matches;
 var hint=document.getElementById("artHint");
 if(hint)hint.textContent=lang==="vi"
   ?(isDesktop?"Trên máy tính, tranh màu trông rực rỡ nhất — hãy thử!":"Phong cách hoạt hình nhẹ và vui trên thiết bị này.")
   :lang==="fr"
   ?(isDesktop?"Sur ordinateur, les portraits en couleur sont les plus éclatants : essaie-les !":"Sur cet appareil, le style dessin animé reste léger et joyeux.")
   :(isDesktop?"On desktop, color portraits look richest — try them!":"Cartoon style is light and playful on this device.");
 function renderChars(){
   var set=(art==="color"&&window.CE_COLOR)?window.CE_COLOR:window.CE_CHARS;
   grid.innerHTML=CHARS.map(function(c){return '<button class="char-card" type="button" data-char="'+c[0]+'" aria-pressed="'+String(c[0]===saved)+'"><img src="'+((set&&set[c[0]])||"")+'" alt="'+esc(c[2][lang])+'" width="110" height="110" loading="lazy"><b>'+esc(c[2][lang])+"</b><small>"+esc(c[3][lang])+"</small></button>";}).join("");
   grid.querySelectorAll("[data-char]").forEach(function(el){el.addEventListener("click",function(){grid.querySelectorAll("[data-char]").forEach(function(x){x.setAttribute("aria-pressed","false");});el.setAttribute("aria-pressed","true");saved=el.getAttribute("data-char");try{localStorage.setItem("ce-character",saved);}catch(e){}announce(saved);});});
   document.querySelectorAll("[data-art]").forEach(function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-art")===art));});
 }
 document.querySelectorAll("[data-art]").forEach(function(b){b.addEventListener("click",function(){art=b.getAttribute("data-art");try{localStorage.setItem("ce-art",art);}catch(e){}renderChars();});});
 function announce(id){var c=CHARS.filter(function(x){return x[0]===id;})[0];var el=document.getElementById("charStatus");if(el&&c)el.textContent=(lang==="vi"?"Bạn đang chơi với vai ":lang==="fr"?"Tu joues avec ":"You are playing as ")+c[2][lang]+" "+c[1]+" — "+c[3][lang]+".";}
 renderChars(); announce(saved);
})();
})();
