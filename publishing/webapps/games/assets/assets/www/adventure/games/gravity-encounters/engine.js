/* CarboEvera games engine — HUD, storage, sound, challenge links, score cards.
   Game module contract:
     window.CE_GAME = {
       size: {w:800,h:500},                       // optional logical canvas size
       strings: {en:{...}, vi:{...}},             // optional extra i18n
       rules: {en:"<p>..</p>", vi:"<p>..</p>"},    // rules modal HTML
       create(ctx){ return { start(){}, destroy(){} }; }
     }
   ctx: {lang,t,meta,canvas,g,W,H,setScore,addScore,getScore,setLevel,end,sound,loop,onKey,keys,onPointer,rng,daily,seed,paused,overlay,dom,touchButtons,restart}
*/
(function(){
"use strict";
var LS_GAMES="ce-games-v1", LS_STATS="ce-stats", LS_ELEMENTS="ce-elements";
function lsGet(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d;}catch(e){return d;}}
function lsSet(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function mulberry32(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function todaySeed(){var d=new Date();return d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate();}
function metaById(id){var g=window.CE_GAMES||[];for(var i=0;i<g.length;i++)if(g[i].id===id)return g[i];return null;}
function gameRecord(id){var all=lsGet(LS_GAMES,{});return all[id]||{best:0,stars:0,plays:0,lastPlayed:0};}
function starsText(n){var s="";for(var i=0;i<3;i++)s+=i<n?"★":"☆";return s;}

function boot(){
 var root=document.getElementById("ceGame"); if(!root||!window.CE_GAME)return;
 var gameId=root.getAttribute("data-game"), lang=root.getAttribute("data-lang")||"en";
 var meta=metaById(gameId); if(!meta)return;
 var G=window.CE_GAME;
 var modeWords=G.modeWords&&(G.modeWords[lang]||G.modeWords.en);
 var modeNav=document.querySelector("[data-gravity-mode]");
 if(modeNav)modeNav.querySelectorAll("a").forEach(function(link){
   var current=link.hasAttribute(G.recordMode?"data-endless":"data-classic");
   link.classList.toggle("btn-gold",current);
   link.classList.toggle("btn-ink",!current);
   if(current)link.setAttribute("aria-current","page");
 });
 function scoreRecord(record,write){
   if(!G.recordMode)return record;
   if(write)record.modes=record.modes||{};
   if(write)record.modes[G.recordMode]=record.modes[G.recordMode]||{};
   return (record.modes&&record.modes[G.recordMode])||{};
 }
 var strings={}; var base=(window.CE_I18N&&window.CE_I18N[lang])||{};
 for(var k in base)strings[k]=base[k];
 if(G.strings&&G.strings.en)for(var k2 in G.strings.en)strings[k2]=G.strings.en[k2];
 if(G.strings&&G.strings[lang])for(var k3 in G.strings[lang])strings[k3]=G.strings[lang][k3];
 function t(key){return strings[key]||key;}
 var params=new URLSearchParams(location.search);
 var challenge=params.get("challenge"), challengeBy=params.get("by");
 var daily=params.get("daily")==="1";
 var seed=daily?todaySeed():(parseInt(params.get("seed")||"0",10)||((Math.random()*1e9)|0));
 var rng=mulberry32(seed);
 var W=(G.size&&G.size.w)||800, H=(G.size&&G.size.h)||500;
 var hubHref=lang==="vi"?"/vi/adventure/":lang==="fr"?"/fr/adventure/":"/adventure/";
 var learnHref=lang==="vi"?"/vi/learn/":lang==="fr"?"/fr/learn/":"/en/learn/";
 var readHref=lang==="vi"?"/vi/read/":lang==="fr"?"/fr/read/":"/en/read/";

 root.innerHTML=
  '<div class="ce-hud" id="ceHud" role="toolbar" aria-label="'+(lang==="fr"?"Commandes du jeu":"Game controls")+'">'+
   '<span class="stat2"><small>'+t("score")+'</small><span id="ceScore">0</span></span>'+
   '<span class="stat2"><small>'+t("best")+'</small><span id="ceBest">0</span></span>'+
   '<span class="stat2"><small>'+t("level")+'</small><span id="ceLevel">—</span></span>'+
   '<span class="spacer"></span>'+
   '<button id="cePause" type="button" aria-label="'+t("pause")+'">⏸</button>'+
   '<button id="ceRestart" type="button" data-label="'+t("restart")+'" aria-label="'+t("restart")+'">↻</button>'+
   '<button id="ceSound" type="button" data-label="'+t("sound")+'" aria-label="'+t("sound")+'">🔊</button>'+
   '<button id="ceRules" type="button" data-label="'+t("rules")+'" aria-label="'+t("rules")+'">?</button>'+
   '<button id="ceFull" type="button" data-label="'+t("fullscreen")+'" aria-label="'+t("fullscreen")+'">⛶</button>'+
   '<button id="ceExit" type="button" class="ce-exitbtn" data-label="'+t("exitGame")+'" aria-label="'+t("exitGame")+'">✕</button>'+
  '</div>'+
  '<div class="ce-stage" id="ceStage"><canvas id="ceCanvas" width="'+W+'" height="'+H+'" aria-label="'+meta.title[lang]+'"></canvas>'+
   '<div class="ce-overlay" id="ceOverlay"></div></div>'+
  '<div class="ce-rules-overlay" id="ceRulesOverlay" hidden role="dialog" aria-modal="true" aria-labelledby="ceRulesTitle"></div>'+
  '<div class="ce-mobilebar" id="ceMobileBar"></div>'+
  '<div class="ce-dom" id="ceDom"></div>'+
  '<div class="ce-touch" id="ceTouch"></div>'+
  '<button class="ce-rotate" id="ceRotate" type="button" hidden>📱 '+t("rotateHint")+' ✕</button>'+
  '<p class="ce-touchhint">'+t("touchHint")+'</p>'+
  '<p class="ce-keys">'+t("keysHint")+'</p>'+
  '<p class="ce-backwrap" style="text-align:center"><a class="ce-back" href="'+hubHref+'">← '+t("backHub")+'</a></p>';

 var canvas=document.getElementById("ceCanvas"), g=canvas.getContext("2d");
 var overlay=document.getElementById("ceOverlay");
 var scoreEl=document.getElementById("ceScore"), bestEl=document.getElementById("ceBest"), levelEl=document.getElementById("ceLevel");
 var dpr=Math.min(window.devicePixelRatio||1,2);
 canvas.width=W*dpr; canvas.height=H*dpr; g.setTransform(dpr,0,0,dpr,0,0);

 /* ---- Mobile / Duo layout ---- */
 var mqSmall=window.matchMedia("(max-width:680px)");
 var mqCoarse=window.matchMedia("(pointer:coarse)");
 var rotateDismissed=false;
 function isSmall(){return mqSmall.matches||(mqCoarse.matches&&Math.min(window.innerWidth,window.innerHeight)<=560);}
 function isFold(){
   if(params.get("fold")==="1")return true;
   try{
     if(window.matchMedia("(horizontal-viewport-segments: 2)").matches)return true;
     if(window.matchMedia("(spanning: single-fold-vertical)").matches)return true;
   }catch(e){}
   var ar=window.innerWidth/Math.max(1,window.innerHeight);
   return mqCoarse.matches&&window.innerWidth>=900&&window.innerHeight<=840&&ar>1.3&&ar<1.78;
 }
 function layoutButtons(){
   var hud=document.getElementById("ceHud"), bar=document.getElementById("ceMobileBar");
   var ids=["ceRestart","ceSound","ceRules","ceFull"];
   /* Bottom thumb bar only when width is tight; in landscape the HUD row
      has room for every button and the stage needs the height. */
   var target=window.innerWidth<=680?bar:hud;
   ids.forEach(function(id){var b=document.getElementById(id);if(b&&b.parentNode!==target)target.appendChild(b);});
   root.classList.toggle("ce-small",isSmall());
   root.classList.toggle("ce-fold",isFold());
 }
 function updateRotateHint(){
   var el=document.getElementById("ceRotate"); if(!el)return;
   var portrait=window.innerHeight>window.innerWidth;
   el.hidden=!(isSmall()&&portrait&&W>H&&!rotateDismissed);
 }
 document.getElementById("ceRotate").addEventListener("click",function(){rotateDismissed=true;updateRotateHint();});
 var immersiveManualOff=false;
 function wantImmersive(){
   /* Phones always; tablets/landscape touch screens when sideways, so the
      playfield owns the screen and only the control bar floats above it. */
   return isSmall()||(mqCoarse.matches&&window.innerWidth>window.innerHeight&&window.innerHeight<=900);
 }
 function enterImmersive(){
   root.classList.add("ce-immersive"); document.body.classList.add("ce-playing");
   setTimeout(fitCanvas,30); setTimeout(fitCanvas,160); wakeHud();
 }
 function exitImmersive(){
   root.classList.remove("ce-immersive"); root.classList.remove("ce-hud-idle");
   if(!document.fullscreenElement)document.body.classList.remove("ce-playing");
   setTimeout(fitCanvas,30);
 }
 function syncImmersive(){
   if(!started||ended||immersiveManualOff)return;
   if(wantImmersive()&&!root.classList.contains("ce-immersive"))enterImmersive();
   else if(!wantImmersive()&&!isSmall()&&root.classList.contains("ce-immersive")&&!document.fullscreenElement)exitImmersive();
 }
 /* Floating control bar fades while playing so it never covers the action;
    any pointer/key activity wakes it. Exit stays fully visible. */
 var hudIdleTimer=0;
 function wakeHud(){
   root.classList.remove("ce-hud-idle");
   clearTimeout(hudIdleTimer);
   if(started&&!ended&&!paused&&!rulesOpen&&(root.classList.contains("ce-immersive")||document.fullscreenElement)){
     hudIdleTimer=setTimeout(function(){root.classList.add("ce-hud-idle");},2600);
   }
 }
 root.addEventListener("pointermove",wakeHud);
 root.addEventListener("pointerdown",wakeHud);
 function exitToHub(){sound("click");window.location.href=hubHref;}
 /* Fit the canvas inside the stage keeping the logical aspect ratio.
    Immersive/fullscreen: stage flexes to the viewport, fit both axes.
    Small screens in-page: also cap height so the stage + controls stay
    on one screen (landscape phones, Duo spanned). Desktop unchanged. */
 function fitCanvas(){
   var st=document.getElementById("ceStage"); if(!st)return;
   var aw=st.clientWidth||W;
   var immersive=root.classList.contains("ce-immersive")||!!document.fullscreenElement;
   var ah;
   if(immersive){ah=st.clientHeight||Math.round(aw*H/W);}
   else{
     ah=Math.round(aw*H/W);
     if(isSmall()||isFold()||mqCoarse.matches){
       var hudH=(document.getElementById("ceHud")||{}).offsetHeight||0;
       var barH=(document.getElementById("ceMobileBar")||{}).offsetHeight||0;
       var touchH=(document.getElementById("ceTouch")||{}).offsetHeight||0;
       var avail=window.innerHeight-hudH-barH-touchH-170;
       ah=Math.max(150,Math.min(ah,avail));
     }
   }
   var s=Math.min(aw/W,ah/H); if(!(s>0))s=aw/W;
   canvas.style.width=Math.floor(W*s)+"px";
   canvas.style.height=Math.floor(H*s)+"px";
   updateRotateHint();
 }
 var fitQueued=false;
 function queueFit(){if(fitQueued)return;fitQueued=true;requestAnimationFrame(function(){fitQueued=false;layoutButtons();fitCanvas();});}
 window.addEventListener("resize",function(){queueFit();syncImmersive();});
 window.addEventListener("orientationchange",function(){setTimeout(function(){queueFit();syncImmersive();},60);setTimeout(function(){queueFit();syncImmersive();},250);});
 if(window.visualViewport)window.visualViewport.addEventListener("resize",queueFit);
 document.addEventListener("fullscreenchange",function(){
   document.body.classList.toggle("ce-playing",!!document.fullscreenElement||root.classList.contains("ce-immersive"));
   if(!document.fullscreenElement)root.classList.remove("ce-hud-idle");
   setTimeout(fitCanvas,30);setTimeout(fitCanvas,160); wakeHud();
 });
 layoutButtons(); fitCanvas();

 var score=0, paused=false, started=false, ended=false, rafId=0, lastTs=0, loopFn=null;
 var keys={left:false,right:false,up:false,down:false,action:false};
 var keyHandlers=[], pointerHandlers=[];
 var rec=scoreRecord(gameRecord(gameId)); bestEl.textContent=rec.best||0;

 /* sound */
 var actx=null, muted=!!lsGet(LS_GAMES,{})._muted;
 var soundBtn=document.getElementById("ceSound"); soundBtn.textContent=muted?"🔇":"🔊";
 function beep(freq,dur,type,vol,when){if(muted)return;try{
   if(!actx)actx=new (window.AudioContext||window.webkitAudioContext)();
   if(actx.state==="suspended")actx.resume();
   var o=actx.createOscillator(),gn=actx.createGain(),t0=actx.currentTime+(when||0);
   o.type=type||"sine";o.frequency.value=freq;gn.gain.setValueAtTime(vol||0.12,t0);gn.gain.exponentialRampToValueAtTime(0.001,t0+dur);
   o.connect(gn);gn.connect(actx.destination);o.start(t0);o.stop(t0+dur+0.02);}catch(e){}}
 function sound(name){if(muted)return;
   if(name==="click")beep(600,.07,"triangle",.08);
   else if(name==="pickup"){beep(880,.09,"sine",.12);beep(1320,.12,"sine",.1,.06);}
   else if(name==="hit")beep(180,.15,"sawtooth",.12);
   else if(name==="shoot")beep(1200,.06,"square",.06);
   else if(name==="merge"){beep(520,.08,"triangle",.1);beep(780,.1,"triangle",.1,.05);}
   else if(name==="pop")beep(440,.06,"sine",.1);
   else if(name==="win"){beep(523,.12,"triangle",.12);beep(659,.12,"triangle",.12,.1);beep(784,.2,"triangle",.12,.2);}
   else if(name==="lose"){beep(320,.15,"triangle",.1);beep(220,.25,"triangle",.1,.12);}
 }

 function setScore(n){score=n|0;scoreEl.textContent=score;}
 function addScore(n){setScore(score+n);}
 function setLevel(s){levelEl.textContent=s;}

 function drawIdle(){g.fillStyle="#0B1026";g.fillRect(0,0,W,H);g.fillStyle="#FFE9B0";for(var i=0;i<70;i++){g.globalAlpha=.3+.7*Math.abs(Math.sin(i*1.7));g.beginPath();g.arc((i*97)%W,(i*57)%H,1.6,0,6.29);g.fill();}g.globalAlpha=1;}
 drawIdle();

 function showOverlay(html,modal){overlay.innerHTML=html;overlay.hidden=false;overlay.classList.toggle("ce-modal",!!modal);}
 function hideOverlay(){overlay.hidden=true;overlay.innerHTML="";overlay.classList.remove("ce-modal");}
 function spriteImg(){return (window.CE_CHARS&&window.CE_CHARS[meta.sprite])||"";}
 var spritePreload=new Image(); if(spriteImg())spritePreload.src=spriteImg();
 function challengeBanner(){if(!challenge)return "";var by=challengeBy?(" · "+t("challengeFrom")+" "+challengeBy.replace(/[<>&"]/g,"")):"";return '<div class="ce-challenge">⚔️ '+t("beat")+" "+String(challenge).replace(/[<>&"]/g,"")+by+"</div>";}

 function showStart(){
   started=false;ended=false;paused=false;
   var r=scoreRecord(gameRecord(gameId));
   showOverlay('<div class="ce-panel">'+
    (spriteImg()?'<img class="sprite" src="'+spriteImg()+'" alt="">':"")+
    "<h2>"+meta.title[lang]+"</h2><p>"+(modeWords?modeWords.desc:meta.desc[lang])+"</p>"+challengeBanner()+
    (daily?'<div class="ce-challenge">📅 '+t("daily")+"</div>":"")+
    "<p>"+t("best")+": <b>"+(r.best||0)+"</b> · <span class=\"stars-big\" style=\"font-size:1.2rem\">"+starsText(r.stars||0)+"</span></p>"+
    '<div class="btnrow"><button class="btn btn-gold" id="cePlay" type="button">▶ '+t("play")+'</button><button class="btn btn-ink" id="ceRules2" type="button">'+t("rules")+'</button><a class="btn btn-exit" href="'+hubHref+'">🚪 '+t("exitGame")+"</a></div>"+
    "<p><small>"+t("tapStart")+"</small></p></div>");
   document.getElementById("cePlay").addEventListener("click",function(){sound("click");startGame();});
   document.getElementById("ceRules2").addEventListener("click",showRules);
 }
 /* Rules live in their own full-screen layer above the stage, so they are
    never squeezed under the game frame: big readable text, internal
    scroll, close by button / Escape / backdrop tap. */
 var rulesOverlay=document.getElementById("ceRulesOverlay");
 var rulesOpen=false, rulesPrevPaused=false, rulesReturnFocus=null;
 function showRules(){
   var rules=(G.rules&&(G.rules[lang]||G.rules.en))||"";
   rulesReturnFocus=document.activeElement;
   rulesPrevPaused=paused;
   if(started&&!ended)paused=true;
   rulesOpen=true;
   document.body.classList.add("ce-rules-open");
   root.classList.remove("ce-hud-idle");
   rulesOverlay.innerHTML='<div class="ce-rules-panel"><div class="ce-rules-head"><h2 id="ceRulesTitle">'+t("rules")+" — "+meta.title[lang]+'</h2>'+
    '<button class="ce-rules-close" id="ceRulesClose" type="button" aria-label="'+t("close")+'">✕ '+t("close")+"</button></div>"+
    '<div class="ce-rules-body">'+rules+"</div>"+
    '<div class="ce-rules-foot"><button class="btn btn-gold" id="ceRulesClose2" type="button">'+t("close")+"</button></div></div>";
   rulesOverlay.hidden=false;
   document.getElementById("ceRulesClose").addEventListener("click",function(){sound("click");closeRules();});
   document.getElementById("ceRulesClose2").addEventListener("click",function(){sound("click");closeRules();});
   var cb=document.getElementById("ceRulesClose"); if(cb)cb.focus();
 }
 function hideRulesOverlay(){
   rulesOpen=false;
   rulesOverlay.hidden=true;
   rulesOverlay.innerHTML="";
   document.body.classList.remove("ce-rules-open");
 }
 function closeRules(){
   if(!rulesOpen)return;
   hideRulesOverlay();
   if(started&&!ended){
     if(rulesPrevPaused){setPaused(true);}
     else{paused=false;hideOverlay();}
   }else showStart();
   if(rulesReturnFocus&&rulesReturnFocus.focus)try{rulesReturnFocus.focus();}catch(e){}
   wakeHud();
 }
 rulesOverlay.addEventListener("click",function(e){if(e.target===rulesOverlay){sound("click");closeRules();}});

 var game=null;
 var lastStartCountAt=0;
 /* Analytics (disabled by default): aggregate-only, fail-safe. Raw score and
    duration are bucketed by the SDK and never sent. */
 var runStartedAt=0, hasRunBefore=false;
 function ceTrack(n,p){try{if(!window.CEAnalytics)return;CEAnalytics.track(n,p);}catch(e){}}
 function ceEntryPoint(){try{if(daily)return "daily_challenge";var rp="";try{rp=document.referrer?new URL(document.referrer).pathname:"";}catch(e){}if(!rp)return "direct";if(rp.indexOf("/ages/")>=0)return "volume_page";if(rp.indexOf("/adventure")>=0)return "play_hub";return "other";}catch(e){return "other";}}
 function startGame(){
   hideOverlay(); hideRulesOverlay(); if(wantImmersive()&&!immersiveManualOff)enterImmersive(); fitCanvas(); setScore(0); setLevel("—"); wakeHud();
   /* Count exactly one start per play-session transition: a fresh start or an
      explicit restart/again counts once; a double-fired click within 800 ms
      (synthetic + real click landing together) must not count twice. */
   var nowMs=Date.now();
   var freshTransition=!started||ended;
   var wasEnded=ended, wasPaused=paused;
   if(freshTransition||nowMs-lastStartCountAt>=800){
     lastStartCountAt=nowMs;
     try{var _all=lsGet(LS_GAMES,{});var _r=_all[gameId]||{best:0,stars:0,plays:0,lastPlayed:0};_r.starts=(+_r.starts||0)+1;_r.lastPlayed=nowMs;_all[gameId]=_r;lsSet(LS_GAMES,_all);}catch(e){}
     try{if(window.CE_act)CE_act("play");}catch(e){}
     if(hasRunBefore&&(wasEnded||started))ceTrack("game_restart",{content_id:gameId,restart_from:wasEnded?"game_over":(wasPaused?"pause_menu":"hud")});
     runStartedAt=nowMs;
     ceTrack("game_start",{content_id:gameId,entry_point:ceEntryPoint(),challenge:daily?"daily":(challenge?"shared_link":"none")});
     hasRunBefore=true;
   }
   started=true; ended=false; paused=false; lastTs=0;
   document.getElementById("cePause").textContent="⏸";
   if(game&&game.destroy)try{game.destroy();}catch(e){}
   keyHandlers=[]; pointerHandlers=[]; loopFn=null;
   keys.left=keys.right=keys.up=keys.down=keys.action=false;
   game=G.create(ctx); if(game&&game.start)game.start();
   cancelAnimationFrame(rafId); rafId=requestAnimationFrame(frame);
 }
 function frame(ts){
   if(!started||ended)return;
   rafId=requestAnimationFrame(frame);
   if(paused){lastTs=ts;return;}
   var wallDt=lastTs?Math.max(0,(ts-lastTs)/1000):0.016; lastTs=ts;
   if(loopFn)loopFn(Math.min(wallDt,0.05),wallDt);
 }
 function setPaused(p){if(!started||ended)return;paused=p;document.getElementById("cePause").textContent=p?"▶":"⏸";wakeHud();if(p){showOverlay('<div class="ce-panel"><h2>⏸ '+t("pause")+'</h2><div class="btnrow"><button class="btn btn-gold" id="ceResume" type="button">'+t("resume")+'</button><button class="btn btn-ink" id="ceQuit" type="button">'+t("exitGame")+'</button></div></div>');document.getElementById("ceResume").addEventListener("click",function(){setPaused(false);hideOverlay();});document.getElementById("ceQuit").addEventListener("click",exitToHub);}}

 function computeStars(sc,won,explicit){
   if(typeof explicit==="number")return Math.max(0,Math.min(3,explicit));
   if(sc>=meta.star3)return 3; if(sc>=meta.star2)return 2; return won?1:0;
 }
 function rankName(st){return t(st>=3?"rank3":st===2?"rank2":st===1?"rank1":"rank0");}

 function discoverElement(){
   var bank=(lang==="vi"&&window.ELEMENT_STORIES_VI)?window.ELEMENT_STORIES_VI:(lang==="fr"&&window.ELEMENT_STORIES_FR)?window.ELEMENT_STORIES_FR:window.ELEMENT_STORIES;
   if(!bank||!bank.length)return "";
   var got=lsGet(LS_ELEMENTS,[]); if(!Array.isArray(got))got=[];
   var pool=bank.filter(function(e){return got.indexOf(e[0])<0;}); if(!pool.length)pool=bank;
   var e=pool[Math.floor(Math.random()*pool.length)];
   var isNew=got.indexOf(e[0])<0; if(isNew){got.push(e[0]);lsSet(LS_ELEMENTS,got);}
   ceTrack("science_article_open",{content_id:"element-"+String(e[0]).toLowerCase(),entry_point:"play_hub"});
   return '<div class="ce-science"><h3>⚛️ '+e[0]+" · "+e[1]+" ("+e[2]+")</h3><p>"+e[3]+"</p><p><b>"+(lang==="vi"?"Câu hỏi kỳ diệu:":lang==="fr"?"Le grand pourquoi :":"Wonder Question:")+"</b> "+e[4]+"</p><p><small>"+t("collection")+": "+got.length+" / "+bank.length+"</small></p></div>";
 }

 function drawScoreCard(sc,st,cardLines){
   var c=document.createElement("canvas");c.width=1200;c.height=630;var x=c.getContext("2d");
   var grad=x.createLinearGradient(0,0,1200,630);grad.addColorStop(0,"#0B1026");grad.addColorStop(1,"#23396C");
   x.fillStyle=grad;x.fillRect(0,0,1200,630);
   x.fillStyle="#FFE9B0";for(var i=0;i<120;i++){x.globalAlpha=.25+.75*Math.abs(Math.sin(i*2.3));x.beginPath();x.arc((i*173)%1200,(i*97)%630,2,0,6.29);x.fill();}x.globalAlpha=1;
   x.fillStyle="#FFD98A";x.font="700 44px Georgia,serif";x.fillText("CarboEvera",60,80);
   x.fillStyle="#D9DEFF";x.font="400 26px Georgia,serif";x.fillText(lang==="fr"?"L’Enfant des étoiles · Jouer et découvrir":"The Child of Stars · Play & Discover",60,120);
   x.fillStyle="#FFFFFF";x.font="700 64px Georgia,serif";x.fillText(meta.title[lang],60,230);
   x.fillStyle="#FFD98A";x.font="700 120px Georgia,serif";x.fillText(String(sc),60,370);
   x.font="400 34px Georgia,serif";x.fillStyle="#D9DEFF";x.fillText(t("yourScore")+" · "+rankName(st),60,430);
   var starY=530;
   if(cardLines&&cardLines.length){
     x.font="700 30px Georgia,serif";x.fillStyle="#FFE9B0";
     for(var li=0;li<cardLines.length;li++)x.fillText(String(cardLines[li]),60,478+li*40);
     starY=478+cardLines.length*40+44;
   }
   x.fillStyle="#E8B34B";x.font="700 72px Georgia,serif";x.fillText(starsText(st),60,starY);
   x.fillStyle="#D9DEFF";x.font="400 24px Georgia,serif";x.fillText("carboevera.com",60,590);
   if(spritePreload.complete&&spritePreload.naturalWidth)x.drawImage(spritePreload,860,180,280,280);
   else if(spriteImg()){var img=new Image();img.onload=function(){x.drawImage(img,860,180,280,280);};img.src=spriteImg();}
   return c;
 }

 function endGame(sc,opts){
   if(ended)return; ended=true; started=false; cancelAnimationFrame(rafId); hideRulesOverlay(); wakeHud();
   opts=opts||{}; var won=!!opts.won; var st=computeStars(sc,won,opts.stars);
   var all=lsGet(LS_GAMES,{}); var r=all[gameId]||{best:0,stars:0,plays:0,lastPlayed:0};
   var m=scoreRecord(r,true); var newBest=sc>(m.best||0);
   r.plays=(r.plays||0)+1; m.best=Math.max(m.best||0,sc); m.stars=Math.max(m.stars||0,st); r.lastPlayed=Date.now();
   all[gameId]=r; lsSet(LS_GAMES,all); bestEl.textContent=m.best;
   var stt=lsGet(LS_STATS,{}); stt.games=(stt.games||0)+1; stt.best=Math.max(stt.best||0,sc); lsSet(LS_STATS,stt);
   ceTrack("game_complete",{content_id:gameId,score:sc,duration_ms:runStartedAt?(Date.now()-runStartedAt):undefined,stars:st,outcome:won?"win":"game_over"});
   sound(won?"win":"lose");
   var card=drawScoreCard(sc,st,opts.cardLines);
   var beatMsg="";
   if(challenge){var target=parseInt(challenge,10)||0;beatMsg='<div class="ce-challenge">'+(sc>target?"🎉 ":"⚔️ ")+t("beat")+" "+target+": <b>"+sc+"</b></div>";}
   var statsHtml="";
   if(opts.stats&&opts.stats.length){
     statsHtml='<div class="ce-stats">'+opts.stats.map(function(s){
       return '<div class="ce-stat"><b>'+String(s.value).replace(/[<>&"]/g,"")+'</b><small>'+String(s.label).replace(/[<>&"]/g,"")+"</small></div>";
     }).join("")+"</div>";
   }
   var causeHtml="";
   if(opts.cause&&opts.cause.title){
     causeHtml='<div class="ce-cause"><div class="ce-cause-icon" aria-hidden="true">'+String(opts.cause.icon||"🌌")+'</div><div class="ce-cause-text"><b>'+String(opts.cause.title).replace(/[<>&"]/g,"")+"</b>"+(opts.cause.fact?"<p>"+String(opts.cause.fact).replace(/[<>&"]/g,"")+"</p>":"")+"</div></div>";
   }
   showOverlay('<div class="ce-panel ce-endpanel"><button class="ce-close" id="ceClose" type="button" aria-label="'+t("close")+'">✕</button><div class="ce-endhead"><h2>'+(won?"🎉 "+t("youWin"):t("gameOver"))+"</h2>"+beatMsg+"</div>"+
    '<div class="ce-endmain"><div class="ce-bigscore">'+sc+"</div>"+
    '<p class="ce-scorelabel">'+t("yourScore")+(newBest?' · 🌟 '+t("newBest"):"")+"</p>"+
    '<div class="stars-big">'+starsText(st)+'</div><p class="ce-rank">'+rankName(st)+"</p>"+
    causeHtml+statsHtml+"</div>"+
    '<div class="ce-endcards"><div class="ce-science"><h3>🔬 '+t("science")+"</h3><p>"+meta.science[lang]+"</p><p><a href=\""+learnHref+"\">"+t("learnMore")+"</a> · <a href=\""+readHref+"\">"+t("readChapter")+"</a></p></div>"+
    discoverElement()+"</div>"+
    '<div class="ce-endactions"><button class="btn btn-gold" id="ceAgain" type="button">↻ '+t("playAgain")+'</button>'+
    '<button class="btn btn-ink" id="ceShare" type="button">📤 '+t("share")+'</button>'+
    '<button class="btn btn-ink" id="ceDownload" type="button">⬇ '+t("download")+'</button>'+
    '<button class="btn btn-ink" id="ceCopy" type="button">🔗 '+t("copyChallenge")+'</button>'+
    '<a class="btn btn-exit" id="ceExitGame" href="'+hubHref+'">🚪 '+t("exitGame")+"</a></div></div>",true);
   document.getElementById("ceAgain").addEventListener("click",function(){sound("click");startGame();});
   document.getElementById("ceClose").addEventListener("click",function(){sound("click");exitImmersive();showStart();});
   document.getElementById("ceDownload").addEventListener("click",function(){
     ceTrack("game_share_click",{content_id:gameId,share_method:"download_png"});
     card.toBlob(function(b){var a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="carboevera-"+gameId+"-"+sc+".png";a.click();setTimeout(function(){URL.revokeObjectURL(a.href);},4000);},"image/png");});
   document.getElementById("ceShare").addEventListener("click",function(){
     card.toBlob(function(b){
       var file=new File([b],"carboevera-"+gameId+".png",{type:"image/png"});
       var url=challengeURL(sc);
       if(navigator.canShare&&navigator.canShare({files:[file]})){ceTrack("game_share_click",{content_id:gameId,share_method:"web_share"});navigator.share({files:[file],title:"CarboEvera — "+meta.title[lang],text:shareText(sc),url:url}).catch(function(){});}
       else if(navigator.share){ceTrack("game_share_click",{content_id:gameId,share_method:"web_share"});navigator.share({title:"CarboEvera — "+meta.title[lang],text:shareText(sc),url:url}).catch(function(){});}
       else{document.getElementById("ceDownload").click();}
     },"image/png");});
   document.getElementById("ceCopy").addEventListener("click",function(){
     ceTrack("game_share_click",{content_id:gameId,share_method:"copy_link"});
     var txt=shareText(sc)+" "+challengeURL(sc);var btn=this;
     if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(function(){btn.textContent="✓ "+t("copied");});}
     else{var ta=document.createElement("textarea");ta.value=txt;document.body.appendChild(ta);ta.select();try{document.execCommand("copy");btn.textContent="✓ "+t("copied");}catch(e){}ta.remove();}
   });
 }
 function challengeURL(sc){var m=location.pathname.match(/([a-z0-9-]+)\.(en|vi|fr)\.html$/);var u=new URL('https://carboevera.com'+(m[2]==='en'?'':'/'+m[2])+'/adventure/games/'+m[1]+'/');u.searchParams.set("challenge",String(sc));
   if(G.recordMode){u.searchParams.set("mode",G.recordMode);u.searchParams.set("seed",String(G.activeSeed));
     if(G.ruleSet)u.searchParams.set("rules",G.ruleSet);}
   return u.toString();}
 function shareText(sc){return "⚔️ "+t("beat")+" "+sc+" — "+meta.title[lang]+" · CarboEvera";}

 var ctx={
   lang:lang,t:t,meta:meta,canvas:canvas,g:g,W:W,H:H,
   setScore:setScore,addScore:addScore,getScore:function(){return score;},setLevel:setLevel,
   end:endGame,sound:sound,
   loop:function(fn){loopFn=fn;},
   onKey:function(fn){keyHandlers.push(fn);},
   keys:keys,
   onPointer:function(fn){pointerHandlers.push(fn);},
   rng:rng,daily:daily,seed:seed,
   paused:function(){return paused;},
   overlay:function(html){if(html===null){if(started&&!ended)hideOverlay();}else showOverlay(html);},
   dom:document.getElementById("ceDom"),
   restart:function(){startGame();},
   touchButtons:function(defs){
     var wrap=document.getElementById("ceTouch");wrap.innerHTML="";
     defs.forEach(function(d){var b=document.createElement("button");b.type="button";if(d.html)b.innerHTML=d.html;else b.textContent=d.label;if(d.cls)b.className=d.cls;b.setAttribute("aria-label",d.aria||d.label);
       function on(e){e.preventDefault();if(d.key)keys[d.key]=true;if(d.onDown)d.onDown();else keyHandlers.forEach(function(h){h({key:d.id,down:true});});}
       function off(e){e.preventDefault();if(d.key)keys[d.key]=false;if(d.onUp)d.onUp();else if(!d.onDown)keyHandlers.forEach(function(h){h({key:d.id,down:false});});}
       b.addEventListener("pointerdown",on);b.addEventListener("pointerup",off);b.addEventListener("pointerleave",off);b.addEventListener("pointercancel",off);
       wrap.appendChild(b);});
   }
 };

 /* input */
 var KEYMAP={ArrowLeft:"left",KeyA:"left",ArrowRight:"right",KeyD:"right",ArrowUp:"up",KeyW:"up",ArrowDown:"down",KeyS:"down",Space:"action"};
 document.addEventListener("keydown",function(e){
   wakeHud();
   if(rulesOpen){if(e.code==="Escape"){closeRules();}return;}
   if(e.code==="Escape"){if(ended){exitImmersive();showStart();}else if(paused){setPaused(false);hideOverlay();}else if(root.classList.contains("ce-immersive")){immersiveManualOff=true;exitImmersive();}return;}
   if(e.code==="KeyP"){setPaused(!paused);if(!paused)hideOverlay();wakeHud();return;}
   if(e.code==="Space"&&paused){e.preventDefault();setPaused(false);hideOverlay();wakeHud();return;}
   if(e.code==="KeyF"){toggleFullscreen();return;}
   if(e.code==="KeyR"){if(started||ended)startGame();return;}
   if(e.code==="KeyM"){toggleMute();return;}
   var k=KEYMAP[e.code]; if(!k)return;
   if(started)e.preventDefault();
   if(!keys[k]){keys[k]=true;keyHandlers.forEach(function(h){h({key:k,down:true,code:e.code});});}
 });
 document.addEventListener("keyup",function(e){var k=KEYMAP[e.code];if(!k)return;keys[k]=false;keyHandlers.forEach(function(h){h({key:k,down:false,code:e.code});});});
 function pointerPos(e){var r=canvas.getBoundingClientRect();return{x:(e.clientX-r.left)/r.width*W,y:(e.clientY-r.top)/r.height*H};}
 canvas.addEventListener("pointerdown",function(e){canvas.setPointerCapture(e.pointerId);var p=pointerPos(e);pointerHandlers.forEach(function(h){h({type:"down",x:p.x,y:p.y});});});
 canvas.addEventListener("pointermove",function(e){var p=pointerPos(e);pointerHandlers.forEach(function(h){h({type:"move",x:p.x,y:p.y});});});
 canvas.addEventListener("pointerup",function(e){var p=pointerPos(e);pointerHandlers.forEach(function(h){h({type:"up",x:p.x,y:p.y});});});
 document.addEventListener("visibilitychange",function(){if(document.hidden&&started&&!ended)setPaused(true);});

 function toggleMute(){muted=!muted;soundBtn.textContent=muted?"🔇":"🔊";var all=lsGet(LS_GAMES,{});all._muted=muted;lsSet(LS_GAMES,all);if(!muted)sound("click");}
 document.getElementById("cePause").addEventListener("click",function(){setPaused(!paused);if(!paused)hideOverlay();});
 document.getElementById("ceRestart").addEventListener("click",function(){sound("click");startGame();});
 soundBtn.addEventListener("click",toggleMute);
 document.getElementById("ceRules").addEventListener("click",showRules);
 document.getElementById("ceExit").addEventListener("click",exitToHub);
 function toggleFullscreen(){
   sound("click");
   if(document.fullscreenElement){document.exitFullscreen();return;}
   if(root.classList.contains("ce-immersive")){immersiveManualOff=true;exitImmersive();return;}
   immersiveManualOff=false;
   if(root.requestFullscreen){
     var p=root.requestFullscreen(); if(p&&p.catch)p.catch(function(){enterImmersive();});
   }else enterImmersive();
 }
 document.getElementById("ceFull").addEventListener("click",toggleFullscreen);
 /* Keep the page still while playing: no scroll-chaining, pull-to-refresh,
    long-press callouts or double-tap zoom fighting the controls. */
 canvas.addEventListener("touchmove",function(e){if(started)e.preventDefault();},{passive:false});
 document.getElementById("ceStage").addEventListener("touchmove",function(e){if(started&&e.target===canvas)e.preventDefault();},{passive:false});
 canvas.addEventListener("contextmenu",function(e){e.preventDefault();});
 document.addEventListener("touchmove",function(e){if(document.body.classList.contains("ce-playing")&&root.contains(e.target)&&!e.target.closest(".ce-panel,.ce-rules-panel"))e.preventDefault();},{passive:false});

 showStart();
 /* expose for tests */
 window.CE_ENGINE={start:startGame,end:endGame,ctx:ctx,gameRecord:gameRecord,showRules:showRules,closeRules:closeRules,toggleFullscreen:toggleFullscreen};
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",boot);else boot();
})();
