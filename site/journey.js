
(function(){
"use strict";
var dataEl=document.getElementById("journeyData");
if(!dataEl)return;
var CFG=JSON.parse(dataEl.textContent);
var L=CFG.lang, T=CFG.strings, REG=CFG.registry, QUESTS=CFG.quests, VOCAB=CFG.vocab;
var JSON_KEYS=["carboevera.reading.v1","carboevera.preferences.v2","ce-games-v1","ce-stats","ce-elements","ce-discovery-v1","ce-quests","ce-prefs","ce-activity-v1","ce-learn-v1","ce-review-limit"];
var STR_KEYS=["ce-lang","ce-read-mode","ce-character","ce-art"];
var ALL_KEYS=JSON_KEYS.concat(STR_KEYS);
var storageOK=true, corrupt=[];
try{localStorage.setItem("__ce_probe","1");localStorage.removeItem("__ce_probe");}catch(e){storageOK=false;}
function raw(k){try{return localStorage.getItem(k);}catch(e){storageOK=false;return null;}}
function jget(k,def){var r=raw(k);if(r==null)return def;try{var v=JSON.parse(r);return v==null?def:v;}catch(e){if(corrupt.indexOf(k)<0)corrupt.push(k);return def;}}
function jset(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true;}catch(e){storageOK=false;return false;}}
function esc(s){return String(s==null?"":s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
function fmtDate(ts){if(!ts)return "—";try{return new Date(ts).toLocaleDateString(L==="vi"?"vi-VN":L==="fr"?"fr-FR":"en-US",{year:"numeric",month:"short",day:"numeric"});}catch(e){return new Date(ts).toISOString().slice(0,10);}}
function dayKey(d){return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");}
function el(id){return document.getElementById(id);}
function fill(id,html){var n=el(id);if(n)n.innerHTML=html;}

/* ---------- load + migrate (additive only; legacy keys preserved) ---------- */
var reading={},prefs=null,games={},stats={},elements=[],discovery={met:{},eras:[],elements:[]},quests={},learn={flips:{},flipsCount:0},activity={};
var readEntries=[],openedVols={},openedCount=0;
function loadData(){
reading=jget("carboevera.reading.v1",{}); if(!reading||typeof reading!=="object"||Array.isArray(reading))reading={};
prefs=jget("carboevera.preferences.v2",null);
games=jget("ce-games-v1",{}); if(!games||typeof games!=="object"||Array.isArray(games))games={};
stats=jget("ce-stats",{}); if(!stats||typeof stats!=="object")stats={};
elements=jget("ce-elements",[]); if(!Array.isArray(elements))elements=[];
discovery=jget("ce-discovery-v1",{met:{},eras:[],elements:[]});
if(!discovery||typeof discovery!=="object")discovery={met:{},eras:[],elements:[]};
if(!discovery.met||typeof discovery.met!=="object")discovery.met={};
if(!Array.isArray(discovery.eras))discovery.eras=[];
if(!Array.isArray(discovery.elements))discovery.elements=[];
quests=jget("ce-quests",{}); if(!quests||typeof quests!=="object")quests={};
learn=jget("ce-learn-v1",{flips:{},flipsCount:0});
if(!learn||typeof learn!=="object")learn={flips:{},flipsCount:0};
if(!learn.flips||typeof learn.flips!=="object")learn.flips={};
activity=jget("ce-activity-v1",null);
if(!activity||typeof activity!=="object"||Array.isArray(activity)){
  /* Seed from real saved timestamps: one reading visit per saved text on its
     last-saved day, one game start on each game's last-played day. */
  activity={};
  Object.keys(reading).forEach(function(p){var r=reading[p];if(r&&r.ts){var k=dayKey(new Date(r.ts));activity[k]=activity[k]||{read:0,play:0,learn:0};activity[k].read+=1;}});
  Object.keys(games).forEach(function(id){var g=games[id];if(g&&g.lastPlayed){var k=dayKey(new Date(g.lastPlayed));activity[k]=activity[k]||{read:0,play:0,learn:0};activity[k].play+=1;}});
  if(storageOK)jset("ce-activity-v1",activity);
}
readEntries=Object.keys(reading).filter(function(p){return reading[p]&&typeof reading[p]==="object";}).map(function(p){var r=reading[p];return {path:p,anchor:r.anchor||0,ratio:Math.max(0,Math.min(1,+r.ratio||0)),bookmarked:!!r.bookmarked,ts:+r.ts||0,locale:r.locale||""};}).sort(function(a,b){return b.ts-a.ts;});
openedVols={};
readEntries.forEach(function(e){var v=volForPath(e.path);if(v)openedVols[v]=true;});
discovery.eras.forEach(function(i){if(i>=0&&i<10)openedVols[i+1]=true;});
GAMES.forEach(function(g){if(started(g.id)&&g.vol)openedVols[g.vol]=true;});
openedCount=Object.keys(openedVols).length;
if(!storageOK){var w=el("storageWarn");if(w)w.hidden=false;}
if(corrupt.length){var c=el("corruptWarn");if(c)c.hidden=false;}
}

/* ---------- registry helpers ---------- */
var GAMES=(window.CE_GAMES||[]).filter(function(g){return g&&g.id&&g.title;});
var ERAS=window.CE_ERAS||[];
var CHARS=window.CE_CHARS_INFO||[];
var BANK=(L==="vi"&&window.ELEMENT_STORIES_VI&&window.ELEMENT_STORIES_VI.length)?window.ELEMENT_STORIES_VI:(L==="fr"&&window.ELEMENT_STORIES_FR&&window.ELEMENT_STORIES_FR.length)?window.ELEMENT_STORIES_FR:(window.ELEMENT_STORIES||[]);
function hubBase(){return L==="en"?"/adventure/":"/"+L+"/adventure/";}
function gameHref(g){return g.isNew?hubBase()+"games/"+g.slug+"/":hubBase()+"#games";}
function rec(id){var r=games[id];return (r&&typeof r==="object")?r:{best:0,stars:0,plays:0,lastPlayed:0};}
function finished(id){return (rec(id).plays||0)>0;}
function played(id){return finished(id);}
function started(id){var r=rec(id);return (+r.starts||0)>0||(+r.plays||0)>0;}
function starsOf(id){return rec(id).stars||0;}
function starsText(n){var s="";for(var i=0;i<3;i++)s+=i<n?"★":"☆";return s;}
function titleFor(path){
  var m=path.match(/\/(en|vi|fr)\/(preface|read)\//);
  if(m)return m[2]==="preface"?T.preface:T.chapter1;
  m=path.match(/\/ages\/(vol-\d+)\//);
  if(m){for(var i=0;i<REG.length;i++)if(REG[i].slug===m[1])return REG[i].vol+" — "+REG[i].name;}
  m=path.match(/\/sagas\/(saga-\d+)\//);
  if(m){for(var i=0;i<REG.length;i++)for(var j=0;j<REG[i].sagas.length;j++)if(REG[i].sagas[j].slug===m[1])return REG[i].sagas[j].title;}
  return path;
}
function volForPath(path){
  if(/\/(preface|read)\//.test(path))return 1;
  var m=path.match(/\/ages\/vol-00(\d)\//); if(m)return +m[1]+1;
  m=path.match(/\/sagas\/saga-0*(\d+)\//); if(m)return Math.floor((+m[1]-1)/3)+1;
  return 0;
}
/* ---------- RD01 Continue ---------- */
function renderContinue(){
  var latest=null;
  for(var i=0;i<readEntries.length;i++){if(readEntries[i].anchor>0||readEntries[i].ratio>0.02){latest=readEntries[i];break;}}
  if(!latest&&readEntries.length)latest=readEntries[0];
  if(latest){
    var pct=Math.round(latest.ratio*100);
    var prog=latest.ratio>=0.98?T.finished:(pct+"% "+T.through);
    fill("continueBody",
      "<h3 class=\"j-hero-title\">"+esc(titleFor(latest.path))+"</h3>"+
      "<p class=\"j-hero-meta\">"+esc(T.lastRead)+": "+esc(fmtDate(latest.ts))+" · "+esc(prog)+"</p>"+
      "<p>"+esc(T.savedPlace)+"</p>"+
      "<p class=\"j-actions\"><a class=\"btn btn-gold\" href=\""+esc(latest.path)+"\">"+esc(T.resume)+"</a>"+
      "<a class=\"btn btn-ink\" href=\"/"+L+"/read/\">"+esc(T.readingRoom)+"</a></p>");
    el("continueH").textContent=T.continueH;
  }else{
    fill("continueBody",
      "<p>"+esc(T.continueNoneP)+"</p>"+
      "<p class=\"j-actions\"><a class=\"btn btn-gold\" href=\"/"+L+"/preface/\">"+esc(T.readPreface)+"</a>"+
      "<a class=\"btn btn-ink\" href=\"/"+L+"/read/\">"+esc(T.readChapter)+"</a></p>");
    el("continueH").textContent=T.continueNone;
  }
}

/* ---------- RD02 Reading ---------- */
function renderReading(){
  fill("readingKpis",
    "<div class=\"j-kpi\"><span>"+esc(T.booksOpened)+"</span><b>"+openedCount+"</b></div>"+
    "<div class=\"j-kpi\"><span>"+esc(T.booksAvailable)+"</span><b>10</b></div>"+
    "<div class=\"j-kpi\"><span>"+esc(T.historyH)+"</span><b>"+readEntries.length+"</b></div>");
  if(!readEntries.length){
    fill("readingBody","<p class=\"j-empty\">"+esc(T.readingEmpty)+"</p><p class=\"j-actions\"><a class=\"btn btn-gold\" href=\"/"+L+"/preface/\">"+esc(T.readPreface)+"</a><a class=\"btn btn-ink\" href=\"/"+L+"/read/\">"+esc(T.readChapter)+"</a></p>");
    return;
  }
  var rows=readEntries.map(function(e){
    var pct=Math.round(e.ratio*100);
    var prog=e.ratio>=0.98?T.finished:(pct+"% "+T.through);
    var loc=(e.locale&&e.locale!==L)?" <small>("+esc(T.inLocale.replace("{l}",e.locale.toUpperCase()))+")</small>":"";
    return "<tr><td><a href=\""+esc(e.path)+"\">"+esc(titleFor(e.path))+"</a>"+loc+(e.bookmarked?" <span class=\"j-chip\">🔖 "+esc(T.bookmark)+"</span>":"")+"</td><td>"+esc(prog)+"</td><td>"+esc(fmtDate(e.ts))+"</td></tr>";
  }).join("");
  fill("readingBody","<div class=\"j-tablewrap\"><table class=\"j-table j-table-sm\"><caption class=\"sr-only\">"+esc(T.historyH)+"</caption><thead><tr><th scope=\"col\">"+esc(T.chapter1.split(" — ")[0])+"</th><th scope=\"col\">%</th><th scope=\"col\">"+esc(T.lastRead)+"</th></tr></thead><tbody>"+rows+"</tbody></table></div>");
}

/* ---------- RD03 Games ---------- */
function renderGames(){
  var tried=GAMES.filter(function(g){return started(g.id);});
  var finishedGames=GAMES.filter(function(g){return finished(g.id);});
  var finishes=GAMES.reduce(function(s,g){return s+(rec(g.id).plays||0);},0);
  var stars=GAMES.reduce(function(s,g){return s+starsOf(g.id);},0);
  fill("gamesKpis",
    "<div class=\"j-kpi\"><span>"+esc(T.gamesTried)+"</span><b>"+tried.length+" / "+GAMES.length+"</b></div>"+
    "<div class=\"j-kpi\"><span>"+esc(T.gamesFinished)+"</span><b>"+finishedGames.length+" / "+GAMES.length+"</b></div>"+
    "<div class=\"j-kpi\"><span>"+esc(T.finishes)+"</span><b>"+finishes+"</b></div>"+
    "<div class=\"j-kpi\"><span>"+esc(T.starsEarned)+"</span><b>"+stars+"</b></div>");
  var legacy="";
  if(finishes===0&&stats&&+stats.games>0)legacy="<p class=\"j-note\">"+esc(T.legacyStats.replace("{n}",String(+stats.games)))+"</p>";
  var localNote="<p class=\"j-note\">"+esc(T.gamesLocal)+"</p>";
  if(!tried.length){
    fill("gamesBody",legacy+"<p class=\"j-empty\">"+esc(T.gamesEmpty)+"</p><p class=\"j-actions\"><a class=\"btn btn-gold\" href=\""+hubBase()+"\">"+esc(T.goPlay)+"</a></p>"+localNote);
    return;
  }
  var sorted=GAMES.slice().sort(function(a,b){
    var pa=started(a.id),pb=started(b.id);
    if(pa&&!pb)return -1; if(!pa&&pb)return 1;
    return (rec(b.id).lastPlayed||0)-(rec(a.id).lastPlayed||0);
  });
  var rows=sorted.map(function(g){
    var r=rec(g.id), fin=finished(g.id), st=started(g.id);
    var starts=(typeof r.starts==="number")?String(r.starts):"—";
    var last=r.lastPlayed?esc(fmtDate(r.lastPlayed)):(st?"—":esc(T.notPlayed));
    return "<tr><td><span aria-hidden=\"true\">"+esc(g.icon||"🎮")+"</span> <a href=\""+gameHref(g)+"\">"+esc(g.title[L]||g.title.en)+"</a></td>"+
      "<td>"+starts+"</td><td>"+(r.plays||0)+"</td>"+
      "<td>"+(fin?String(r.best||0):"—")+"</td>"+
      "<td><span class=\"j-stars\" role=\"img\" aria-label=\""+starsOf(g.id)+" / 3\">"+starsText(starsOf(g.id))+"</span></td>"+
      "<td>"+last+"</td></tr>";
  }).join("");
  fill("gamesBody",legacy+"<div class=\"j-tablewrap\"><table class=\"j-table\"><caption class=\"sr-only\">"+esc(T.gamesH)+"</caption><thead><tr><th scope=\"col\">"+esc(T.game)+"</th><th scope=\"col\">"+esc(T.starts)+"</th><th scope=\"col\">"+esc(T.completions)+"</th><th scope=\"col\">"+esc(T.best)+"</th><th scope=\"col\">"+esc(T.stars)+"</th><th scope=\"col\">"+esc(T.lastPlayed)+"</th></tr></thead><tbody>"+rows+"</tbody></table></div><p class=\"j-note\">"+esc(T.startsNote)+"</p>"+localNote);
}

/* ---------- RD04 Learning ---------- */
function renderLearn(){
  var doneCount=QUESTS.filter(function(q,i){return !!quests[i];}).length;
  var flipped=Object.keys(learn.flips).filter(function(k){return learn.flips[k];});
  var flipCount=flipped.length;
  var badge=doneCount===QUESTS.length&&QUESTS.length>0;
  fill("learnKpis",
    "<div class=\"j-kpi\"><span>"+esc(T.questsDone)+"</span><b>"+doneCount+" / "+QUESTS.length+"</b></div>"+
    "<div class=\"j-kpi\"><span>"+esc(T.wordsFlipped)+"</span><b>"+flipCount+" / "+VOCAB.length+"</b></div>");
  if(doneCount===0&&flipCount===0){
    fill("learnBody","<p class=\"j-empty\">"+esc(T.learnEmpty)+"</p><p class=\"j-actions\"><a class=\"btn btn-gold\" href=\"/"+L+"/learn/\">"+esc(T.goLearn)+"</a></p>");
    return;
  }
  var qrows=QUESTS.map(function(q,i){
    var d=!!quests[i];
    return "<li class=\"j-quest"+(d?" done":"")+"\"><span aria-hidden=\"true\">"+(d?"✓":"○")+"</span> <span>"+esc(q)+"</span> <span class=\"j-chip\">"+esc(d?T.questDone:T.questTodo)+"</span></li>";
  }).join("");
  var words=flipped.map(function(w){return "<span class=\"j-chip\">"+esc(w)+"</span>";}).join(" ");
  fill("learnBody",
    "<p class=\"j-badge\">"+(badge?"🏆 "+esc(T.badgeEarned):esc(T.badgeNext.replace("{n}",String(QUESTS.length))))+"</p>"+
    "<ul class=\"j-quests\">"+qrows+"</ul>"+
    (words?"<p>"+words+"</p>":"")+
    "<p class=\"j-actions\"><a class=\"btn btn-ink\" href=\"/"+L+"/learn/\">"+esc(T.goLearn)+"</a></p>");
}

/* ---------- RD06 Activity chart + table ---------- */
var chartDays=7;
function renderChart(){
  var days=[], now=new Date();
  for(var i=chartDays-1;i>=0;i--){var d=new Date(now.getFullYear(),now.getMonth(),now.getDate()-i);var k=dayKey(d);var a=activity[k]||{read:0,play:0,learn:0};days.push({key:k,date:d,read:+a.read||0,play:+a.play||0,learn:+a.learn||0});}
  var tr=0,tp=0,tl=0,max=1;
  days.forEach(function(d){tr+=d.read;tp+=d.play;tl+=d.learn;max=Math.max(max,d.read+d.play+d.learn);});
  var summary=T.chartSummary.replace("{d}",String(chartDays)).replace("{r}",String(tr)).replace("{p}",String(tp)).replace("{l}",String(tl));
  el("chartSummary").textContent=summary;
  el("chart7").setAttribute("aria-pressed",String(chartDays===7));
  el("chart30").setAttribute("aria-pressed",String(chartDays===30));
  if(tr+tp+tl===0){
    fill("chartBars","<p class=\"j-empty\">"+esc(T.activityEmpty)+"</p>");
  }else{
    var bars=days.map(function(d){
      var tot=d.read+d.play+d.learn;
      var h=function(v){return (tot?Math.max(v?8:0,Math.round(v/max*100)):0)+"%";};
      var label=d.key+": "+T.readN+" "+d.read+", "+T.playN+" "+d.play+", "+T.learnN+" "+d.learn;
      return "<div class=\"j-bar\" title=\""+esc(label)+"\"><div class=\"j-stack\" aria-hidden=\"true\">"+
        "<span class=\"j-seg seg-learn\" style=\"height:"+h(d.learn)+"\"></span>"+
        "<span class=\"j-seg seg-play\" style=\"height:"+h(d.play)+"\"></span>"+
        "<span class=\"j-seg seg-read\" style=\"height:"+h(d.read)+"\"></span></div>"+
        "<span class=\"j-barlab\">"+esc(d.date.toLocaleDateString(L==="vi"?"vi-VN":L==="fr"?"fr-FR":"en-US",{day:"numeric",month:"numeric"}))+"</span></div>";
    }).join("");
    fill("chartBars","<div class=\"j-chart\" role=\"img\" aria-label=\""+esc(summary)+"\">"+bars+"</div>"+
      "<p class=\"j-legend\"><span class=\"j-dot seg-read\"></span>"+esc(T.readN)+" <span class=\"j-dot seg-play\"></span>"+esc(T.playN)+" <span class=\"j-dot seg-learn\"></span>"+esc(T.learnN)+"</p>");
  }
  var rows=days.map(function(d){return "<tr><td>"+esc(fmtDate(d.date.getTime()))+"</td><td>"+d.read+"</td><td>"+d.play+"</td><td>"+d.learn+"</td><td>"+(d.read+d.play+d.learn)+"</td></tr>";}).join("");
  fill("chartTable","<div class=\"j-tablewrap\"><table class=\"j-table\"><caption>"+esc(T.activityTable)+"</caption><thead><tr><th scope=\"col\">"+esc(T.date)+"</th><th scope=\"col\">"+esc(T.readN)+"</th><th scope=\"col\">"+esc(T.playN)+"</th><th scope=\"col\">"+esc(T.learnN)+"</th><th scope=\"col\">"+esc(T.totalN)+"</th></tr></thead><tbody>"+rows+"</tbody></table></div>");
}
el("chart7").addEventListener("click",function(){chartDays=7;renderChart();});
el("chart30").addEventListener("click",function(){chartDays=30;renderChart();});

/* ---------- RD05 Discovery ---------- */
function formUnlocked(charId,idx){
  var met=!!discovery.met[charId];
  function anyPlayed(ids){return ids.some(played);}
  var readChapter=readEntries.length>0;
  if(charId==="carbo"){
    if(idx===0)return met||anyPlayed(["stardust-flap","element-fusion-2048","hop","puzzle","elements","time"]);
    if(idx===1)return played("stardust-flap");
    if(idx===2)return starsOf("stardust-flap")>=2||starsOf("element-fusion-2048")>=2;
    if(idx===3)return (starsOf("stardust-flap")>=3||starsOf("element-fusion-2048")>=3||starsOf("hop")>=3)&&readChapter;
  }
  if(charId==="hydra"){
    if(idx===0)return met||anyPlayed(["primeval-drop","genetic-code-breaker","find"]);
    if(idx===1)return played("primeval-drop");
    if(idx===2)return starsOf("primeval-drop")>=2||elements.length>=12;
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
function renderDiscovery(){
  var got={}; elements.forEach(function(s){got[s]=true;}); discovery.elements.forEach(function(s){got[s]=true;});
  var gotCount=BANK.filter(function(e){return got[e[0]];}).length;
  el("elementsCount").textContent=gotCount+" / "+BANK.length;
  fill("elementsGrid",BANK.map(function(e){
    var has=!!got[e[0]];
    return "<div class=\"j-el"+(has?"":" locked")+"\"><span class=\"j-sym\">"+(has?esc(e[0]):"?")+"</span><small>"+(has?esc(e[1]):esc(T.undiscovered))+"</small></div>";
  }).join(""));
  fill("charsGrid",CHARS.map(function(c){
    var un=0; (c.forms||[]).forEach(function(f,i){if(formUnlocked(c.id,i))un++;});
    var met=!!discovery.met[c.id]||un>0;
    var state=!met?T.unmet:(un===(c.forms||[]).length&&un>1?T.upgraded:T.unlocked);
    var forms=(c.forms||[]).map(function(f,i){return "<span class=\""+(formUnlocked(c.id,i)?"":"j-locked")+"\" title=\""+esc(f.name[L]||f.name.en)+"\">"+esc(f.emoji)+"</span>";}).join(" ");
    return "<div class=\"j-char\"><h4>"+esc(c.name)+"</h4><p><small>"+esc(c.atomic[L]||c.atomic.en)+"</small></p><p>"+forms+"</p><p><span class=\"j-chip\">"+esc(state)+"</span> <small>"+un+" / "+(c.forms||[]).length+" "+esc(T.formsUnlocked)+"</small></p></div>";
  }).join(""));
  fill("erasGrid",ERAS.map(function(e,i){
    var seen=discovery.eras.indexOf(i)>=0;
    return "<a class=\"j-era"+(seen?" seen":"")+"\" href=\"/"+L+"/ages/vol-00"+i+"/\"><b>"+(i+1)+". "+esc(e.name[L]||e.name.en)+"</b><small>"+esc(e.when[L]||e.when.en)+"</small><span class=\"j-chip\">"+esc(seen?T.visited:T.notVisited)+"</span></a>";
  }).join(""));
}

/* ---------- RD07 Universe ---------- */
function renderUniverse(){
  fill("universeGrid",REG.map(function(v,i){
    var open=!!openedVols[i+1];
    var sagas=v.sagas.map(function(s){return "<li><a href=\"/"+L+"/sagas/"+s.slug+"/\">"+esc(s.title)+"</a></li>";}).join("");
    return "<article class=\"j-vol"+(open?" open":"")+"\"><h4><a href=\"/"+L+"/ages/"+v.slug+"/\">"+esc(v.vol)+" — "+esc(v.name)+"</a></h4>"+
      "<p><small>"+esc(v.when)+"</small></p><p><span class=\"j-chip\">"+esc(open?T.opened:T.notOpened)+"</span></p>"+
      "<ul class=\"j-sagas\">"+sagas+"</ul></article>";
  }).join(""));
}

/* ---------- RD08 Library ---------- */
function renderLibrary(){
  var bms=readEntries.filter(function(e){return e.bookmarked;});
  if(!bms.length&&!readEntries.length){
    fill("libraryBody","<p class=\"j-empty\">"+esc(T.libraryEmpty)+"</p><p class=\"j-actions\"><a class=\"btn btn-gold\" href=\"/"+L+"/read/\">"+esc(T.readChapter)+"</a></p>");
    return;
  }
  var bmHtml=bms.length?("<ul class=\"j-lib\">"+bms.map(function(e){
    return "<li><a href=\""+esc(e.path)+"\">🔖 "+esc(titleFor(e.path))+"</a> <small>"+esc(T.savedOn)+" "+esc(fmtDate(e.ts))+"</small> <button type=\"button\" class=\"j-mini\" data-unbm=\""+esc(e.path)+"\">"+esc(T.removeBookmark)+"</button></li>";
  }).join("")+"</ul>"):"<p class=\"j-empty\">"+esc(T.libraryEmpty)+"</p>";
  var cont=readEntries.map(function(e){
    var pct=Math.round(e.ratio*100);
    return "<li><a href=\""+esc(e.path)+"\">"+esc(titleFor(e.path))+"</a> <small>"+(e.ratio>=0.98?esc(T.finished):pct+"% "+esc(T.through))+" · "+esc(fmtDate(e.ts))+"</small></li>";
  }).join("");
  fill("libraryBody",bmHtml+"<h4>"+esc(T.continueList)+"</h4><ul class=\"j-lib\">"+cont+"</ul>");
  document.querySelectorAll("[data-unbm]").forEach(function(b){
    b.addEventListener("click",function(){
      var p=b.getAttribute("data-unbm");
      var all=jget("carboevera.reading.v1",{});
      if(all&&all[p]){all[p].bookmarked=false;if(jset("carboevera.reading.v1",all)){reading=all;readEntries.forEach(function(e){if(e.path===p)e.bookmarked=false;});renderLibrary();}}
    });
  });
}

/* ---------- RD09 Preferences ---------- */
var markModesFn=null;
(function(){
  function markModes(){
    var mode=(prefs&&prefs.reader&&prefs.reader.mode)||"continuous";
    if(window.CE_prefs){try{mode=CE_prefs.get().reader.mode;}catch(e){}}
    document.querySelectorAll("[data-jmode]").forEach(function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-jmode")===mode));});
  }
  document.querySelectorAll("[data-jmode]").forEach(function(b){
    b.addEventListener("click",function(){
      var m=b.getAttribute("data-jmode");
      var _from=null; try{_from=window.CE_prefs?CE_prefs.get().reader.mode:null;}catch(e){}
      if(!_from){var _pp=jget("carboevera.preferences.v2",null);_from=_pp&&_pp.reader&&_pp.reader.mode;}
      if(window.CE_prefs){CE_prefs.setMode(m);}
      else{var p=jget("carboevera.preferences.v2",{version:2,theme:"blue",reader:{mode:m,fontScale:1,lineHeight:"comfortable",width:"comfortable",fontFamily:"serif"},libraryView:"bookshelf"});p.reader=p.reader||{};p.reader.mode=m;jset("carboevera.preferences.v2",p);prefs=p;}
      markModes();
      if(_from&&_from!==m)try{if(window.CEAnalytics)CEAnalytics.track("reading_mode_change",{from_mode:_from,to_mode:m});}catch(e){}
    });
  });
  markModesFn=markModes;
  markModes();
  /* reader.js setTheme() does not refresh [data-set-theme] pressed state; sync here */
  document.addEventListener("click",function(ev){
    if(!ev.target.closest||!ev.target.closest("[data-set-theme]"))return;
    setTimeout(function(){
      var th=null; try{th=window.CE_prefs?CE_prefs.get().theme:null;}catch(e){}
      if(!th){var p=jget("carboevera.preferences.v2",null);th=p&&p.theme;}
      document.querySelectorAll("[data-set-theme]").forEach(function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-set-theme")===th));});
    },30);
  });
})();

/* ---------- RD10 Data management ---------- */
function presentKeys(){return ALL_KEYS.filter(function(k){return raw(k)!=null;});}
function renderStored(){
  var ks=presentKeys();
  if(!ks.length){fill("storedList","<p class=\"j-empty\">"+esc(T.noData)+"</p>");return;}
  fill("storedList","<ul class=\"j-lib\">"+ks.map(function(k){var v=raw(k)||"";return "<li><code>"+esc(k)+"</code> <small>"+v.length+" "+esc(T.bytes)+"</small></li>";}).join("")+"</ul>");
}
function say(id,msg,ok){var n=el(id);if(n){n.textContent=msg;n.className="j-msg "+(ok?"ok":"err");n.hidden=false;}}
el("exportBtn").addEventListener("click",function(){
  var data={}; ALL_KEYS.forEach(function(k){var v=raw(k);if(v!=null)data[k]=v;});
  var payload={app:"carboevera",schema:1,exportedAt:new Date().toISOString(),data:data};
  var blob=new Blob([JSON.stringify(payload,null,2)],{type:"application/json"});
  var a=document.createElement("a"); a.href=URL.createObjectURL(blob);
  a.download="carboevera-journey-"+dayKey(new Date())+".json";
  document.body.appendChild(a); a.click();
  setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},500);
});
var pendingImport=null;
function validateImport(obj){
  if(!obj||typeof obj!=="object")return null;
  if(obj.app!=="carboevera"||obj.schema!==1||!obj.data||typeof obj.data!=="object")return null;
  var out={};
  var keys=Object.keys(obj.data);
  for(var i=0;i<keys.length;i++){
    var k=keys[i];
    if(ALL_KEYS.indexOf(k)<0)return null;
    var v=obj.data[k];
    if(typeof v!=="string"||v.length>2000000)return null;
    if(JSON_KEYS.indexOf(k)>=0){try{JSON.parse(v);}catch(e){return null;}}
    if(k==="ce-lang"&&["en","vi","fr"].indexOf(v)<0)return null;
    out[k]=v;
  }
  return out;
}
el("importFile").addEventListener("change",function(){
  var f=el("importFile").files&&el("importFile").files[0];
  el("importReview").hidden=true; pendingImport=null;
  if(!f)return;
  if(f.size>5000000){say("dataMsg",T.importBad,false);return;}
  var rd=new FileReader();
  rd.onload=function(){
    var obj=null; try{obj=JSON.parse(String(rd.result));}catch(e){}
    var valid=validateImport(obj);
    if(!valid){say("dataMsg",T.importBad,false);return;}
    pendingImport=valid;
    var ks=Object.keys(valid);
    fill("importSummary","<ul class=\"j-lib\">"+ks.map(function(k){return "<li><code>"+esc(k)+"</code> <small>"+valid[k].length+" "+esc(T.bytes)+"</small></li>";}).join("")+"</ul>");
    el("importReview").hidden=false;
    el("importConfirm").focus();
  };
  rd.onerror=function(){say("dataMsg",T.importBad,false);};
  rd.readAsText(f);
});
el("importConfirm").addEventListener("click",function(){
  if(!pendingImport)return;
  var ok=true;
  Object.keys(pendingImport).forEach(function(k){try{localStorage.setItem(k,pendingImport[k]);}catch(e){ok=false;}});
  el("importReview").hidden=true; pendingImport=null; el("importFile").value="";
  if(ok){say("dataMsg",T.importDone,true);setTimeout(function(){location.reload();},900);}
  else say("dataMsg",T.importBad,false);
});
el("importCancel").addEventListener("click",function(){pendingImport=null;el("importReview").hidden=true;el("importFile").value="";});
el("resetBtn").addEventListener("click",function(){el("resetReview").hidden=false;el("resetConfirm").focus();});
el("resetCancel").addEventListener("click",function(){el("resetReview").hidden=true;el("resetBtn").focus();});
el("resetConfirm").addEventListener("click",function(){
  ALL_KEYS.forEach(function(k){try{localStorage.removeItem(k);}catch(e){}});
  try{sessionStorage.removeItem("ce-admin");}catch(e){}
  el("resetReview").hidden=true;
  say("dataMsg",T.resetDone,true);
  setTimeout(function(){location.reload();},1200);
});

/* ---------- render all + stay fresh ---------- */
function renderAll(){
  loadData();
  renderContinue(); renderReading(); renderGames(); renderLearn();
  renderChart(); renderDiscovery(); renderUniverse(); renderLibrary();
  if(markModesFn)markModesFn();
  renderStored();
}
renderAll();
var refreshTimer=null;
function scheduleRefresh(){
  if(refreshTimer)clearTimeout(refreshTimer);
  refreshTimer=setTimeout(function(){refreshTimer=null;renderAll();},120);
}
/* Returning from a game (full navigation, back/forward cache, or another tab)
   must show the new numbers without a manual hard-refresh. */
window.addEventListener("pageshow",scheduleRefresh);
window.addEventListener("focus",scheduleRefresh);
document.addEventListener("visibilitychange",function(){if(document.visibilityState==="visible")scheduleRefresh();});
window.addEventListener("storage",function(ev){
  if(!ev.key||ALL_KEYS.indexOf(ev.key)>=0)scheduleRefresh();
});
})();
