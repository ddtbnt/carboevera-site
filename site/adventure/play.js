(function(){
var board=document.getElementById('board'),statusEl=document.getElementById('status'),scoreEl=document.getElementById('score'),timerEl=document.getElementById('timer'),levelEl=document.getElementById('level'),card=document.getElementById('discovery');
var score=0,time=0,timer=null,game='hop',diff=1;
var LANG=(function(){var l=(document.documentElement.lang||'en').toLowerCase();return l.indexOf('vi')===0?'vi':l.indexOf('fr')===0?'fr':'en';})();
var STR={
en:{
 rules:'Rules',close:'Close',fullscreen:'Fullscreen',
 score:' Score: {score}',time:'Time: {time}s',
 fact_hop:'Star Hop — Gravity pulls stardust together. Given enough time, dust becomes worlds.',
 fact_puzzle:'Pieces of Earth — Earth formed about 4.54 billion years ago from a disk of gas and dust.',
 fact_elements:'Element Friends — The first stars forged carbon, oxygen, and iron in their cores.',
 fact_find:'Find Friends — Microbes can grow in layered mats. Some of these mats help build structures called stromatolites.',
 fact_time:'Time Traveler — Earth history spans 4.54 billion years across ten great ages.',
 fact_earth:'Earth Guardian — Photosynthesis filled the air with oxygen about 2.4 billion years ago.',
 elementDiscovery:'⚛️ Element Discovery — {symbol} · {name} ({other})',
 wonderQuestion:'Wonder Question:',yourCollection:'Your element collection: {got} / {total}',
 newUnlocked:' — new element unlocked! 🎉',seeAll:' See them all in the <a href="#elements">Element Explorer</a>.',
 hiddenCard:'Hidden card',memoryWin:'You matched every pair in {moves} moves. Beautiful work, explorer.',
 memoryFind:'Find the matching pairs.',
 hopCanvas:'Star Hop game canvas',
 hopHelp:'Press Space or tap to hop. Collect stardust, avoid the drifting rocks.',
 hopRock:'A rock ended the hop. Final score: {score}. Try again, Child of Stars.',
 hopWin:'You gathered 300 stardust. A new world can begin.',
 hopStatus:'Hop with Space or tap. Reach 300 stardust to win.',
 findPrompt:'Find the hidden microbial mat {target}. The symbols are clues in the game.',
 findWin:'You found the microbial mat {target}!',
 findMiss:'Not here — keep searching the shallows.',
 findStatus:'One of these waves hides the {target}.',
 timePrompt:'Tap the ages of Earth in order, from oldest to newest.',
 timeCorrect:'Correct — {n} of 10 ages placed.',
 timeWin:'You walked the whole story of Earth, from stardust to humanity.',
 timeWrong:'That age comes later. Think about what had to happen first.',
 timeStart:'Begin with the age before Earth existed.',
 ages:['Before Earth','Hadean','Archean','Proterozoic','Paleozoic','Mesozoic','Paleogene','Neogene','Quaternary','Humanity & Beyond'],
 earthPrompt:'Tap the green sprouts to help life spread. Avoid the grey ash clouds.',
 earthStatus:'Sprouts helped: {hits} · Ash touched: {missed}',
 earthWin:'The young Earth breathes green again. Guardian work, well done.',
 earthTime:'Time! You helped {hits} sprouts grow.',
 earthStart:'Help 12 sprouts grow before time runs out.',
 puzzleLabel:'Pieces of Earth — match the pieces of a young planet.',
 elementsLabel:'Element Friends — match the elements stars forged.'
},
vi:{
 rules:'Luật chơi',close:'Đóng',fullscreen:'Toàn màn hình',
 score:' Điểm: {score}',time:'Thời gian: {time} giây',
 fact_hop:'Nhảy sao — Trọng lực kéo bụi sao lại với nhau. Đủ thời gian, bụi thành thế giới.',
 fact_puzzle:'Mảnh ghép Trái Đất — Trái Đất hình thành khoảng 4,54 tỷ năm trước từ đĩa khí và bụi.',
 fact_elements:'Bạn nguyên tố — Những ngôi sao đầu tiên rèn cacbon, oxi và sắt trong lõi của chúng.',
 fact_find:'Tìm bạn nhỏ — Vi sinh vật có thể sống thành những thảm nhiều lớp. Một số thảm góp phần tạo nên các cấu trúc gọi là stromatolit.',
 fact_time:'Du hành thời gian — Lịch sử Trái Đất trải dài 4,54 tỷ năm qua mười thời đại lớn.',
 fact_earth:'Người gìn giữ Trái Đất — Quang hợp lấp đầy không khí bằng oxi khoảng 2,4 tỷ năm trước.',
 elementDiscovery:'⚛️ Khám phá nguyên tố — {symbol} · {name} ({other})',
 wonderQuestion:'Câu hỏi kỳ diệu:',yourCollection:'Bộ sưu tập nguyên tố của bạn: {got} / {total}',
 newUnlocked:' — nguyên tố mới đã mở khóa! 🎉',seeAll:' Xem tất cả tại <a href="#elements">Khám phá nguyên tố</a>.',
 hiddenCard:'Thẻ úp',memoryWin:'Bạn đã ghép đúng mọi cặp trong {moves} lượt. Tuyệt vời, nhà thám hiểm.',
 memoryFind:'Tìm các cặp giống nhau.',
 hopCanvas:'Khung trò chơi Nhảy sao',
 hopHelp:'Nhấn phím Cách hoặc chạm để nhảy. Thu thập bụi sao, tránh những tảng đá trôi.',
 hopRock:'Một tảng đá đã chặn cú nhảy. Điểm cuối: {score}. Thử lại nhé, Đứa trẻ của những vì sao.',
 hopWin:'Bạn đã gom đủ 300 bụi sao. Một thế giới mới có thể bắt đầu.',
 hopStatus:'Nhảy bằng phím Cách hoặc chạm. Gom 300 bụi sao để thắng.',
 findPrompt:'Hãy tìm thảm vi sinh {target} đang ẩn. Các biểu tượng là manh mối trong trò chơi.',
 findWin:'Bạn đã tìm thấy thảm vi sinh {target}!',
 findMiss:'Không ở đây — hãy tiếp tục tìm trong vùng nước nông.',
 findStatus:'Một trong những con sóng này đang giấu {target}.',
 timePrompt:'Chạm các thời đại của Trái Đất theo thứ tự, từ xưa nhất đến mới nhất.',
 timeCorrect:'Đúng rồi — đã đặt {n} trong 10 thời đại.',
 timeWin:'Bạn đã đi qua toàn bộ câu chuyện của Trái Đất, từ bụi sao đến nhân loại.',
 timeWrong:'Thời đại đó đến sau. Hãy nghĩ điều gì phải xảy ra trước.',
 timeStart:'Hãy bắt đầu bằng thời đại trước khi Trái Đất tồn tại.',
 ages:['Trước Trái Đất','Hỏa Thành (Hadean)','Thái Cổ (Archean)','Nguyên Sinh (Proterozoic)','Cổ Sinh (Paleozoic)','Trung Sinh (Mesozoic)','kỷ Paleogen','kỷ Neogen','kỷ Đệ Tứ','Loài người và những chân trời xa'],
 earthPrompt:'Chạm các mầm xanh để giúp sự sống lan rộng. Tránh những đám mây tro xám.',
 earthStatus:'Mầm đã giúp: {hits} · Tro đã chạm: {missed}',
 earthWin:'Trái Đất trẻ lại thở xanh. Người bảo vệ làm rất tốt.',
 earthTime:'Hết giờ! Bạn đã giúp {hits} mầm lớn lên.',
 earthStart:'Hãy giúp 12 mầm lớn lên trước khi hết giờ.',
 puzzleLabel:'Mảnh ghép Trái Đất — ghép các mảnh của một hành tinh trẻ.',
 elementsLabel:'Bạn nguyên tố — ghép các nguyên tố mà sao đã rèn.'
},
fr:{
 rules:'Règles',close:'Fermer',fullscreen:'Plein écran',
 score:' Score : {score}',
 time:'Temps : {time} s',
 fact_hop:'Saut d’étoile — La gravité rassemble la poussière d’étoiles. Avec le temps, la poussière devient des mondes.',
 fact_puzzle:'Les morceaux de la Terre — La Terre s’est formée il y a environ 4,54 milliards d’années à partir d’un disque de gaz et de poussière.',
 fact_elements:'Amis des éléments — Les premières étoiles ont fabriqué le carbone, l’oxygène et le fer en leur cœur.',
 fact_find:'Trouve tes amis — Des microbes peuvent former des tapis en couches. Certains de ces tapis contribuent à la formation de structures appelées stromatolithes.',
 fact_time:'Voyageur du temps — L’histoire de la Terre couvre 4,54 milliards d’années, en dix grands âges.',
 fact_earth:'Gardien de la Terre — La photosynthèse a rempli l’air d’oxygène il y a environ 2,4 milliards d’années.',
 elementDiscovery:'⚛️ Découverte d’élément — {symbol} · {name} ({other})',
 wonderQuestion:'Le grand pourquoi :',
 yourCollection:'Ta collection d’éléments : {got} / {total}',
 newUnlocked:' — nouvel élément débloqué ! 🎉',
 seeAll:' Vois-les tous dans l’<a href="#elements">Explorateur d’éléments</a>.',
 hiddenCard:'Carte cachée',
 memoryWin:'Tu as retrouvé toutes les paires en {moves} coups. Beau travail, explorateur !',
 memoryFind:'Trouve les paires identiques.',
 hopCanvas:'Zone de jeu Saut d’étoile',
 hopHelp:'Appuie sur Espace ou touche l’écran pour sauter. Ramasse la poussière d’étoiles, évite les rochers qui dérivent.',
 hopRock:'Un rocher a mis fin à ton saut. Score final : {score}. Réessaie, Enfant des étoiles !',
 hopWin:'Tu as ramassé 300 grains de poussière d’étoiles. Un nouveau monde peut commencer !',
 hopStatus:'Saute avec la touche Espace ou en touchant l’écran. Ramasse 300 grains de poussière d’étoiles pour gagner !',
 findPrompt:'Trouve le tapis microbien {target}. Les symboles servent de repères dans le jeu.',
 findWin:'Tu as trouvé le tapis microbien {target} !',
 findMiss:'Pas ici — continue de chercher dans les eaux peu profondes.',
 findStatus:'L’une de ces vagues cache {target}.',
 timePrompt:'Touche les âges de la Terre dans l’ordre, du plus ancien au plus récent.',
 timeCorrect:'Bravo ! {n} âges sur 10 sont placés.',
 timeWin:'Tu as parcouru toute l’histoire de la Terre, de la poussière d’étoiles à l’humanité.',
 timeWrong:'Cet âge vient plus tard. Demande-toi ce qui devait arriver avant lui.',
 timeStart:'Commence par l’âge d’avant la Terre.',
 ages:['Avant la Terre','Hadéen','Archéen','Protérozoïque','Paléozoïque','Mésozoïque','Paléogène','Néogène','Quaternaire','L’humanité et au-delà'],
 earthPrompt:'Touche les pousses vertes pour aider la vie à se répandre. Évite les nuages de cendre grise.',
 earthStatus:'Pousses aidées : {hits} · Cendres touchées : {missed}',
 earthWin:'La jeune Terre respire à nouveau la verdure. Beau travail, gardien !',
 earthTime:'Temps écoulé ! Tu as aidé {hits} pousses à grandir.',
 earthStart:'Aide 12 pousses à grandir avant la fin du temps imparti.',
 puzzleLabel:'Les morceaux de la Terre — assemble les pièces d’une jeune planète.',
 elementsLabel:'Amis des éléments — associe les éléments nés au cœur des étoiles.'
}};
function T(key,vars){var s=(STR[LANG]&&STR[LANG][key]!=null)?STR[LANG][key]:STR.en[key];if(vars&&typeof s==='string'){for(var k in vars){s=s.split('{'+k+'}').join(vars[k]);}}return s;}
var AVATARS={'carbo-stardust':'✨','carbo-ember':'🔥','carbo-ocean':'🌊','carbo-bloom':'🌿','carbo-shell':'🐚','carbo-giant':'🦕','carbo-frost':'❄️','carbo-starlight':'🌟','hydra':'💧','oxy':'🫧','nitro':'⚡','helios':'☀️'};
function charId(){try{return localStorage.getItem('ce-character')||'carbo-starlight';}catch(e){return 'carbo-starlight';}}
function avatar(){return AVATARS[charId()]||'🌟';}
function artStyle(){try{return localStorage.getItem('ce-art')||'cartoon';}catch(e){return 'cartoon';}}
var avatarImg=new Image();
if(artStyle()==='color'&&window.CE_COLOR&&window.CE_COLOR[charId()])avatarImg.src=window.CE_COLOR[charId()];
else if(window.CE_SPRITES&&window.CE_SPRITES[charId()])avatarImg.src=window.CE_SPRITES[charId()];
var jumpImg=new Image(),runImg=new Image(),celebrateImg=new Image();
if(window.CE_POSES){jumpImg.src=window.CE_POSES['pose-jump'];runImg.src=window.CE_POSES['pose-run'];celebrateImg.src=window.CE_POSES['pose-celebrate'];}
function isCarbo(){return charId().indexOf('carbo-')===0;}
var FACTS={hop:T('fact_hop'),puzzle:T('fact_puzzle'),elements:T('fact_elements'),find:T('fact_find'),time:T('fact_time'),earth:T('fact_earth'),findEndless:T('fact_find')};
function hud(){scoreEl.textContent=avatar()+T('score',{score:score});timerEl.textContent=T('time',{time:time});}
function setStatus(s){statusEl.textContent=s;}
/* Analytics (disabled by default): aggregate-only, fail-safe */
function ceTrack(n,p){try{if(!window.CEAnalytics)return;CEAnalytics.track(n,p);}catch(e){}}
var _runStartedAt=0,_classicHasRun=false,_classicEnded=false,_classicLastGame='';
var BANK=(LANG==='vi'&&window.ELEMENT_STORIES_VI&&window.ELEMENT_STORIES_VI.length)?window.ELEMENT_STORIES_VI:(LANG==='fr'&&window.ELEMENT_STORIES_FR&&window.ELEMENT_STORIES_FR.length)?window.ELEMENT_STORIES_FR:(window.ELEMENT_STORIES||[]);
var ELEMENT_STORIES=BANK;
window.ELEMENT_STORIES=BANK;
function drawElement(){
 if(!ELEMENT_STORIES.length)return;
 var got=[]; try{got=JSON.parse(localStorage.getItem('ce-elements')||'[]');}catch(e){}
 var pool=ELEMENT_STORIES.filter(function(e){return got.indexOf(e[0])<0;});
 if(!pool.length)pool=ELEMENT_STORIES;
 var e=pool[Math.floor(Math.random()*pool.length)];
 var isNew=got.indexOf(e[0])<0;
 if(isNew){got.push(e[0]);try{localStorage.setItem('ce-elements',JSON.stringify(got));}catch(err){}}
 ceTrack('science_article_open',{content_id:'element-'+String(e[0]).toLowerCase(),entry_point:'play_hub'});
 document.getElementById('elementStory').innerHTML='<h3 style="font-family:var(--font-display);margin:.6em 0 .2em">'+T('elementDiscovery',{symbol:e[0],name:e[1],other:e[2]})+'</h3><p>'+e[3]+'</p><p><b>'+T('wonderQuestion')+'</b> '+e[4]+'</p><p><b>'+T('yourCollection',{got:got.length,total:ELEMENT_STORIES.length})+'</b>'+(isNew?T('newUnlocked'):'')+T('seeAll')+'</p>';
 if(window.renderElements)window.renderElements();
}
function recordStars(){try{var meta=null;var list=window.CE_GAMES||[];for(var i=0;i<list.length;i++){if(list[i].id===game){meta=list[i];break;}}var stars=1;if(meta){if(meta.star3!=null&&score>=meta.star3)stars=3;else if(meta.star2!=null&&score>=meta.star2)stars=2;}var all={};try{all=JSON.parse(localStorage.getItem('ce-games-v1')||'{}');}catch(e2){all={};}if(!all||typeof all!=='object')all={};var rec=all[game]||{};rec.best=Math.max(rec.best||0,score);rec.stars=Math.max(rec.stars||0,stars);rec.plays=(rec.plays||0)+1;rec.lastPlayed=Date.now();all[game]=rec;localStorage.setItem('ce-games-v1',JSON.stringify(all));return stars;}catch(e){return 1;}}
function discover(){card.hidden=false;document.getElementById('cardText').textContent=FACTS[game];drawElement();var _st=recordStars();try{var st=JSON.parse(localStorage.getItem('ce-stats')||'{}');st.games=(st.games||0)+1;st.best=Math.max(st.best||0,score);localStorage.setItem('ce-stats',JSON.stringify(st));}catch(e){}return _st;}
function startTimer(){clearInterval(timer);time=0;timer=setInterval(function(){time++;hud();},1000);}
function stopClassicRun(){
  sessionRunning=false;
  clearInterval(timer);
  timer=null;
  disposeClassicGame();
  disposeClassicGame=function(){};
  document.onkeydown=null;
  board.querySelectorAll('button').forEach(function(button){button.disabled=true;});
}
function endGame(msg,won){if(!sessionRunning)return;stopClassicRun();_classicEnded=true;setStatus(msg);var _st=discover();ceTrack('game_complete',{content_id:game,score:score,duration_ms:_runStartedAt?(Date.now()-_runStartedAt):undefined,stars:_st,outcome:won?'win':'game_over'});}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
function memoryGame(symbols,label){
  var deck=shuffle(symbols.concat(symbols)),open=[],matched=0,moves=0;
  board.innerHTML='<p>'+label+'</p>';
  deck.forEach(function(sym,idx){var b=document.createElement('button');b.className='tile';b.textContent='✦';b.dataset.sym=sym;b.setAttribute('aria-label',T('hiddenCard'));b.onclick=function(){if(!sessionRunning||b.disabled||b.classList.contains('open')||b.classList.contains('done')||open.length===2)return;b.classList.add('open');b.textContent=sym;open.push(b);if(open.length===2){moves++;if(open[0].dataset.sym===open[1].dataset.sym){open.forEach(function(x){x.classList.add('done')});matched+=2;score+=100;open=[];hud();if(matched===deck.length)endGame(T('memoryWin',{moves:moves}),true);}else{var pair=open.slice();open=[];setTimeout(function(){pair.forEach(function(x){x.classList.remove('open');x.textContent='✦'});},700);}}};board.appendChild(b);});
  setStatus(T('memoryFind'));
}
function hopGame(){
  board.innerHTML='<canvas id="gameCanvas" width="900" height="320" aria-label="'+T('hopCanvas')+'"></canvas><p>'+T('hopHelp')+'</p>';
  var cv=document.getElementById('gameCanvas'),x=cv.getContext('2d'),y=240,vy=0,items=[],frame=0,alive=true;
  var animationFrame;
  disposeClassicGame=function(){
    alive=false;
    cancelAnimationFrame(animationFrame);
    cv.removeEventListener('pointerdown',jump);
  };
  function spawn(){items.push({x:920,y:180+Math.random()*110,type:Math.random()<.65?'star':'rock'});}
  function jump(){if(y>=238)vy=-11;}
  cv.addEventListener('pointerdown',jump);document.onkeydown=function(e){if(e.code==='Space'){e.preventDefault();jump();}};
  (function loop(){if(!alive)return;frame++;x.clearRect(0,0,900,320);x.fillStyle='#FFD98A';for(var i=0;i<40;i++){x.globalAlpha=.5;x.fillRect((i*97-frame*1.2)%900,(i*53)%300,2,2);}x.globalAlpha=1;
  vy+=.55;y+=vy;if(y>240){y=240;vy=0;}
  var spr=avatarImg;
  if(artStyle()==='color'){
    if(spr.complete&&spr.naturalWidth){x.save();x.beginPath();x.arc(90,y-14,27,0,6.29);x.clip();x.drawImage(spr,63,y-41,54,54);x.restore();x.strokeStyle='#FFD98A';x.lineWidth=3;x.beginPath();x.arc(90,y-14,27,0,6.29);x.stroke();}
    else{x.font='34px serif';x.fillText(avatar(),90,y);}
  }else{
    if(isCarbo()){spr=(y<238&&jumpImg.complete)?jumpImg:((Math.floor(frame/14)%2===0&&runImg.complete)?runImg:avatarImg);}
    if(spr.complete&&spr.naturalWidth){var sw=64,sh=64*spr.naturalHeight/spr.naturalWidth;x.drawImage(spr,90-sw/2,y-sh+16,sw,sh);}else{x.font='34px serif';x.fillText(avatar(),90,y);}
  }
  if(frame%70===0)spawn();
  items=items.filter(function(it){it.x-=3.2+diff;if(it.type==='star'){x.fillText('✨',it.x,it.y);if(Math.abs(it.x-90)<34&&Math.abs(it.y-y)<34){score+=25;hud();return false;}}else{x.fillText('🪨',it.x,262);if(Math.abs(it.x-90)<30&&y>215){alive=false;endGame(T('hopRock',{score:score}),false);return false;}}return it.x>-40;});
  if(score>=300&&alive){alive=false;endGame(T('hopWin'),true);return;}
  if(alive)animationFrame=requestAnimationFrame(loop);})();
  setStatus(T('hopStatus'));
}
function findGame(){
  var target='🦠',icons=['🪨','🫧','〰️','◌','◍','◆','○','△'];
  board.innerHTML='<p>'+T('findPrompt',{target:target})+'</p>';
  shuffle(icons.concat(icons,icons.slice(1),[target])).forEach(function(ic){var b=document.createElement('button');b.className='tile';b.textContent='🌊';b.onclick=function(){if(!sessionRunning||b.disabled)return;b.disabled=true;b.textContent=ic;if(ic===target){score+=150;hud();endGame(T('findWin',{target:target}),true);}else{score=Math.max(0,score-10);hud();setStatus(T('findMiss'));}};board.appendChild(b);});
  setStatus(T('findStatus',{target:target}));
}
var FIND_EXPEDITION={
 en:{mode:'Find Friends · Endless',seed:'Challenge code',zone:'Habitat',cell:'Search {zone}, marker {marker}',light:'lit shelf',dark:'shaded shelf',round:'Stage {stage} · Look on the {zone} for marker {marker}.',retry:'That spot does not match both clues.',done:'Stage {stage} complete. The habitat and marker together point to one spot.',next:'Next stage',stop:'Stop here',result:'Expedition ended · {stages} stages completed.',hint:'Match the habitat and marker before searching. Continue at your own pace.'},
 vi:{mode:'Tìm bạn nhỏ · Vô hạn',seed:'Mã thử thách',zone:'Sinh cảnh',cell:'Tìm ở {zone}, dấu {marker}',light:'thềm sáng',dark:'thềm râm',round:'Chặng {stage} · Tìm dấu {marker} ở {zone}.',retry:'Ô này chưa khớp cả hai manh mối.',done:'Qua chặng {stage}. Sinh cảnh và dấu hiệu cùng chỉ đến một vị trí.',next:'Chặng tiếp theo',stop:'Dừng ở đây',result:'Đã dừng chuyến đi · Hoàn thành {stages} chặng.',hint:'Đối chiếu sinh cảnh và dấu hiệu trước khi tìm. Bạn có thể chơi theo nhịp của mình.'},
 fr:{mode:'Trouve tes amis · Sans fin',seed:'Code du défi',zone:'Habitat',cell:'Chercher sur {zone}, repère {marker}',light:'le plateau éclairé',dark:'le plateau ombragé',round:'Étape {stage} · Cherche le repère {marker} sur {zone}.',retry:'Cette case ne correspond pas aux deux indices.',done:'Étape {stage} terminée. L’habitat et le repère désignent ensemble un seul endroit.',next:'Étape suivante',stop:'Arrêter ici',result:'Expédition terminée · {stages} étapes réussies.',hint:'Compare l’habitat et le repère avant de choisir. Prends le temps qu’il te faut.'}
}[LANG];
function findText(key,values){
  var label=FIND_EXPEDITION[key];
  Object.keys(values||{}).forEach(function(name){label=label.replace('{'+name+'}',values[name]);});
  return label;
}
function findExpedition(){
  clearInterval(timer);
  timer=null;
  var completed=0;
  var requestedSeed=new URLSearchParams(window.location.search).get('findChallenge');
  var match=/^FF1-([a-f0-9]{8})$/i.exec(requestedSeed||'');
  var seed=match?parseInt(match[1],16):Math.floor(Math.random()*0x100000000);
  var state=seed;
  var markers=['◆','■','▲','●','✚','★'];
  function pick(length){
    state=(Math.imul(state,1664525)+1013904223)>>>0;
    return Math.floor(state/0x100000000*length);
  }
  function button(parent,label,action){
    var control=document.createElement('button');
    control.type='button';
    control.className='btn';
    control.textContent=label;
    control.onclick=action;
    parent.appendChild(control);
    return control;
  }
  function round(){
    board.innerHTML='';
    var stage=completed+1;
    var count=stage===1?3:stage===2?4:6;
    var solution=[pick(2),markers[pick(count)]];
    var clue=document.createElement('p');
    var challengeCode='FF1-'+seed.toString(16).padStart(8,'0');
    var challengeLink=document.createElement('a');
    var challengeUrl=new URL(window.location.href);
    challengeUrl.searchParams.set('findChallenge',challengeCode);
    challengeUrl.hash='classicPanel';
    challengeLink.href=challengeUrl.href;
    challengeLink.textContent=findText('seed')+' · '+challengeCode;
    clue.appendChild(challengeLink);
    board.appendChild(clue);
    var instruction=findText('round',{stage:stage,zone:findText(solution[0]?'dark':'light'),marker:solution[1]});
    var options=[];
    var next;
    [findText('light'),findText('dark')].forEach(function(zone,index){
      var group=document.createElement('div');
      var caption=document.createElement('p');
      caption.textContent=zone;
      group.appendChild(caption);
      board.appendChild(group);
      var row=markers.slice(0,count);
      for(var i=row.length-1;i>0;i--){
        var j=pick(i+1), swap=row[i];
        row[i]=row[j];
        row[j]=swap;
      }
      row.forEach(function(marker){
        var control=button(group,marker,function(){
          if(!sessionRunning||classicRulesOpen||control.disabled)return;
          if(index!==solution[0]||marker!==solution[1]){
            control.disabled=true;
            setStatus(findText('retry')+' '+instruction);
            return;
          }
          completed++;
          score=completed;
          hud();
          control.textContent='🦠';
          options.forEach(function(option){option.disabled=true;});
          setStatus(findText('done',{stage:stage}));
          next.hidden=false;
          next.focus();
        });
        control.setAttribute('aria-label',findText('cell',{zone:zone,marker:marker}));
        options.push(control);
      });
    });
    next=button(board,findText('next'),function(){
      if(!sessionRunning||classicRulesOpen||next.hidden)return;
      round();
      board.querySelector('button').focus();
    });
    next.hidden=true;
    button(board,findText('stop'),function(){
      if(!sessionRunning)return;
      stopClassicRun();
      _classicEnded=true;
      setStatus(findText('result',{stages:completed}));
    });
    setStatus(instruction);
  }
  round();
}
function timeGame(){
  var ages=T('ages');
  var order=ages.slice(),shuffled=shuffle(ages.slice()),picked=[];
  board.innerHTML='<p>'+T('timePrompt')+'</p>';
  shuffled.forEach(function(name){var b=document.createElement('button');b.className='tile';b.style.width='auto';b.style.padding='0 14px';b.style.fontSize='1rem';b.textContent=name;b.onclick=function(){if(b.disabled)return;if(name===order[picked.length]){b.classList.add('done');b.disabled=true;picked.push(name);score+=50;hud();setStatus(T('timeCorrect',{n:picked.length}));if(picked.length===10)endGame(T('timeWin'),true);}else{score=Math.max(0,score-15);hud();setStatus(T('timeWrong'));}};board.appendChild(b);});
  setStatus(T('timeStart'));
}
function guardianGame(){
  var hits=0,missed=0;board.innerHTML='<p>'+T('earthPrompt')+'</p>';
  var expirations=new Set();
  function spawn(){
    var good=Math.random()<.7;
    var b=document.createElement('button');
    b.className='tile';
    b.textContent=good?'🌱':'🌫️';
    b.style.position='absolute';
    b.style.left=(5+Math.random()*85)+'%';
    b.style.top=(10+Math.random()*70)+'%';
    var expiration=setTimeout(function(){
      expirations.delete(expiration);
      b.remove();
    },1600);
    expirations.add(expiration);
    b.onclick=function(){
      if(!sessionRunning||classicRulesOpen||!expirations.delete(expiration))return;
      clearTimeout(expiration);
      b.remove();
      if(good){hits++;score+=30;}
      else{missed++;score=Math.max(0,score-20);}
      hud();
      setStatus(T('earthStatus',{hits:hits,missed:missed}));
      if(hits===12)endGame(T('earthWin'),true);
    };
    board.appendChild(b);
  }
  var spawner=setInterval(function(){
    if(classicRulesOpen)return;
    if(time>=60)endGame(T('earthTime',{hits:hits}),false);
    else spawn();
  },800);
  disposeClassicGame=function(){
    clearInterval(spawner);
    expirations.forEach(clearTimeout);
    expirations.clear();
  };
  setStatus(T('earthStart'));
}
var GAMES={hop:hopGame,puzzle:function(){memoryGame(['🌍','🌋','🌊','☄️','🌙','⭐'].slice(0,3+diff*2),T('puzzleLabel'));},elements:function(){memoryGame(['H','O','C','Fe','Si','N'].slice(0,3+diff*2),T('elementsLabel'));},find:findGame,findEndless:findExpedition,time:timeGame,earth:guardianGame};
var lastStartCountAt=0,lastStartGame='',sessionRunning=false,disposeClassicGame=function(){};
var expeditionOption=document.createElement('option');
expeditionOption.value='findEndless';
expeditionOption.textContent=findText('mode');
var gameSelect=document.getElementById('game');
gameSelect.appendChild(expeditionOption);
if(/^FF1-[a-f0-9]{8}$/i.test(new URLSearchParams(window.location.search).get('findChallenge')||'')){
  gameSelect.value=expeditionOption.value;
}
document.getElementById('start').addEventListener('click',function(){var wasRunning=sessionRunning;stopClassicRun();game=document.getElementById('game').value;diff=parseInt(document.getElementById('difficulty').value,10);score=0;card.hidden=true;startTimer();hud();var nowMs=Date.now();_runStartedAt=nowMs;var freshTransition=!wasRunning||game!==lastStartGame;if(game!=='findEndless'&&(freshTransition||nowMs-lastStartCountAt>=800)){lastStartCountAt=nowMs;lastStartGame=game;try{var _all={};try{_all=JSON.parse(localStorage.getItem('ce-games-v1')||'{}');}catch(e){_all={};}if(!_all||typeof _all!=='object')_all={};var _r=_all[game]||{};_r.starts=(+_r.starts||0)+1;_r.lastPlayed=nowMs;_all[game]=_r;localStorage.setItem('ce-games-v1',JSON.stringify(_all));}catch(e){}try{if(window.CE_act)CE_act('play');}catch(e){}if(_classicHasRun&&game===_classicLastGame)ceTrack('game_restart',{content_id:game,restart_from:_classicEnded?'game_over':'hud'});ceTrack('game_start',{content_id:game,entry_point:'play_hub',challenge:'none'});_classicHasRun=true;_classicLastGame=game;_classicEnded=false;}sessionRunning=true;GAMES[game]();});
/* ---- Rules overlay (full-screen reading layer) + fullscreen panel ---- */
function classicRulesHtml(g){
 var body='';
 if(g==='hop')body='<p>'+T('hopHelp')+'</p><p>'+T('hopStatus')+'</p>';
 else if(g==='puzzle')body='<p>'+T('puzzleLabel')+'</p><p>'+T('memoryFind')+'</p>';
 else if(g==='elements')body='<p>'+T('elementsLabel')+'</p><p>'+T('memoryFind')+'</p>';
 else if(g==='findEndless')body='<p>'+findText('hint')+'</p>';
 else if(g==='find')body='<p>'+T('findPrompt',{target:'🦠'})+'</p><p>'+T('findStatus',{target:'🦠'})+'</p>';
 else if(g==='time')body='<p>'+T('timePrompt')+'</p><p>'+T('timeStart')+'</p>';
 else if(g==='earth')body='<p>'+T('earthPrompt')+'</p><p>'+T('earthStart')+'</p>';
 return body+'<div class="ce-science"><p>'+FACTS[g]+'</p></div>';
}
var rulesOv=document.createElement('div');
rulesOv.className='ce-rules-overlay';rulesOv.id='classicRulesOverlay';rulesOv.hidden=true;
rulesOv.setAttribute('role','dialog');rulesOv.setAttribute('aria-modal','true');rulesOv.setAttribute('aria-labelledby','classicRulesTitle');
document.body.appendChild(rulesOv);
var classicRulesOpen=false,classicTimerPaused=false,classicReturnFocus=null;
function resumeClassicTimer(){clearInterval(timer);timer=setInterval(function(){time++;hud();},1000);}
function openClassicRules(){
 var sel=document.getElementById('game');var g=sel?sel.value:game;
 var title=sel&&sel.options[sel.selectedIndex]?sel.options[sel.selectedIndex].text:g;
 classicReturnFocus=document.activeElement;
 if(sessionRunning&&timer){clearInterval(timer);classicTimerPaused=true;}
 classicRulesOpen=true;document.body.classList.add('ce-rules-open');
 rulesOv.innerHTML='<div class="ce-rules-panel"><div class="ce-rules-head"><h2 id="classicRulesTitle">'+T('rules')+' — '+title+'</h2>'+
  '<button class="ce-rules-close" id="classicRulesClose" type="button" aria-label="'+T('close')+'">✕ '+T('close')+'</button></div>'+
  '<div class="ce-rules-body">'+classicRulesHtml(g)+'</div>'+
  '<div class="ce-rules-foot"><button class="btn btn-gold" id="classicRulesClose2" type="button">'+T('close')+'</button></div></div>';
 rulesOv.hidden=false;
 document.getElementById('classicRulesClose').addEventListener('click',closeClassicRules);
 document.getElementById('classicRulesClose2').addEventListener('click',closeClassicRules);
 var cb=document.getElementById('classicRulesClose');if(cb)cb.focus();
}
function closeClassicRules(){
 if(!classicRulesOpen)return;
 classicRulesOpen=false;rulesOv.hidden=true;rulesOv.innerHTML='';document.body.classList.remove('ce-rules-open');
 if(classicTimerPaused){classicTimerPaused=false;if(sessionRunning)resumeClassicTimer();}
 if(classicReturnFocus&&classicReturnFocus.focus)try{classicReturnFocus.focus();}catch(e){}
}
rulesOv.addEventListener('click',function(e){if(e.target===rulesOv)closeClassicRules();});
document.addEventListener('keydown',function(e){
 if(classicRulesOpen&&e.code==='Escape'){closeClassicRules();return;}
 var panel=document.getElementById('classicPanel');
 if(e.code==='Escape'&&panel&&panel.classList.contains('ce-classic-immersive')){panel.classList.remove('ce-classic-immersive');document.body.classList.remove('ce-playing');}
});
var crBtn=document.getElementById('classicRules');if(crBtn)crBtn.addEventListener('click',openClassicRules);
var cfBtn=document.getElementById('classicFull');
if(cfBtn)cfBtn.addEventListener('click',function(){
 var panel=document.getElementById('classicPanel');if(!panel)return;
 if(document.fullscreenElement){document.exitFullscreen();return;}
 if(panel.classList.contains('ce-classic-immersive')){panel.classList.remove('ce-classic-immersive');document.body.classList.remove('ce-playing');return;}
 if(panel.requestFullscreen){var p=panel.requestFullscreen();if(p&&p.catch)p.catch(function(){panel.classList.add('ce-classic-immersive');document.body.classList.add('ce-playing');});}
 else{panel.classList.add('ce-classic-immersive');document.body.classList.add('ce-playing');}
});
hud();
})();
