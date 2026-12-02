
(function(){
var board=document.getElementById('board'),statusEl=document.getElementById('status'),scoreEl=document.getElementById('score'),timerEl=document.getElementById('timer'),levelEl=document.getElementById('level'),card=document.getElementById('discovery');
var score=0,time=0,timer=null,game='hop',diff=1;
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
var FACTS={hop:'Star Hop — Gravity pulls stardust together. Given enough time, dust becomes worlds.',puzzle:'Pieces of Earth — Earth formed about 4.54 billion years ago from a disk of gas and dust.',elements:'Element Friends — The first stars forged carbon, oxygen and iron in their cores.',find:'Find Friends — Early life hid in warm shallow seas more than 3.5 billion years ago.',time:'Time Traveler — Earth history spans 4.54 billion years across ten great ages.',earth:'Earth Guardian — Photosynthesis filled the air with oxygen about 2.4 billion years ago.'};
function hud(){scoreEl.textContent=avatar()+' Score: '+score;timerEl.textContent='Time: '+time+'s';}
function setStatus(s){statusEl.textContent=s;}
function discover(){card.hidden=false;document.getElementById('cardText').textContent=FACTS[game];try{var st=JSON.parse(localStorage.getItem('ce-stats')||'{}');st.games=(st.games||0)+1;st.best=Math.max(st.best||0,score);localStorage.setItem('ce-stats',JSON.stringify(st));}catch(e){}}
function startTimer(){clearInterval(timer);time=0;timer=setInterval(function(){time++;hud();},1000);}
function endGame(msg){clearInterval(timer);setStatus(msg);discover();}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
function memoryGame(symbols,label){
  var deck=shuffle(symbols.concat(symbols)),open=[],matched=0,moves=0;
  board.innerHTML='<p>'+label+'</p>';
  deck.forEach(function(sym,idx){var b=document.createElement('button');b.className='tile';b.textContent='✦';b.dataset.sym=sym;b.setAttribute('aria-label','Hidden card');b.onclick=function(){if(b.classList.contains('open')||b.classList.contains('done')||open.length===2)return;b.classList.add('open');b.textContent=sym;open.push(b);if(open.length===2){moves++;if(open[0].dataset.sym===open[1].dataset.sym){open.forEach(function(x){x.classList.add('done')});matched+=2;score+=100;open=[];hud();if(matched===deck.length)endGame('You matched every pair in '+moves+' moves. Beautiful work, explorer.');}else{var pair=open.slice();open=[];setTimeout(function(){pair.forEach(function(x){x.classList.remove('open');x.textContent='✦'});},700);}}};board.appendChild(b);});
  setStatus('Find the matching pairs.');
}
function hopGame(){
  board.innerHTML='<canvas id="gameCanvas" width="900" height="320" aria-label="Star Hop game canvas"></canvas><p>Press Space or tap to hop. Collect stardust, avoid the drifting rocks.</p>';
  var cv=document.getElementById('gameCanvas'),x=cv.getContext('2d'),y=240,vy=0,items=[],frame=0,alive=true;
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
  items=items.filter(function(it){it.x-=3.2+diff;if(it.type==='star'){x.fillText('✨',it.x,it.y);if(Math.abs(it.x-90)<34&&Math.abs(it.y-y)<34){score+=25;hud();return false;}}else{x.fillText('🪨',it.x,262);if(Math.abs(it.x-90)<30&&y>215){alive=false;endGame('A rock ended the hop. Final score: '+score+'. Try again, Child of Stars.');return false;}}return it.x>-40;});
  if(score>=300&&alive){alive=false;endGame('You gathered 300 stardust. A new world can begin.');return;}
  requestAnimationFrame(loop);})();
  setStatus('Hop with Space or tap. Reach 300 stardust to win.');
}
function findGame(){
  var icons=['🐚','🦠','🌿','🐠','🦕','🦋','🌸','🐙'];var target=icons[Math.floor(Math.random()*icons.length)];
  board.innerHTML='<p>Find the '+target+' hiding among the ancient sea creatures.</p>';
  shuffle(icons.concat(icons).concat(icons)).forEach(function(ic){var b=document.createElement('button');b.className='tile';b.textContent='🌊';b.onclick=function(){b.textContent=ic;if(ic===target){score+=150;hud();endGame('Found it! The '+target+' was resting in the warm Archean sea.');}else{score=Math.max(0,score-10);hud();setStatus('Not here — keep searching the shallows.');}};board.appendChild(b);});
  setStatus('One of these waves hides the '+target+'.');
}
function timeGame(){
  var ages=['Before Earth','Hadean','Archean','Proterozoic','Paleozoic','Mesozoic','Paleogene','Neogene','Quaternary','Humanity & Beyond'];
  var order=ages.slice(),shuffled=shuffle(ages.slice()),picked=[];
  board.innerHTML='<p>Tap the ages of Earth in order, from oldest to newest.</p>';
  shuffled.forEach(function(name){var b=document.createElement('button');b.className='tile';b.style.width='auto';b.style.padding='0 14px';b.style.fontSize='1rem';b.textContent=name;b.onclick=function(){if(b.disabled)return;if(name===order[picked.length]){b.classList.add('done');b.disabled=true;picked.push(name);score+=50;hud();setStatus('Correct — '+picked.length+' of 10 ages placed.');if(picked.length===10)endGame('You walked the whole story of Earth, from stardust to humanity.');}else{score=Math.max(0,score-15);hud();setStatus('That age comes later. Think about what had to happen first.');}};board.appendChild(b);});
  setStatus('Begin with the age before Earth existed.');
}
function guardianGame(){
  var hits=0,missed=0;board.innerHTML='<p>Tap the green sprouts to help life spread. Avoid the grey ash clouds.</p>';
  function spawn(){if(hits+missed>=20)return;var good=Math.random()<.7;var b=document.createElement('button');b.className='tile';b.textContent=good?'🌱':'🌫️';b.style.position='absolute';b.style.left=(5+Math.random()*85)+'%';b.style.top=(10+Math.random()*70)+'%';b.onclick=function(){if(good){hits++;score+=30;}else{missed++;score=Math.max(0,score-20);}b.remove();hud();setStatus('Sprouts helped: '+hits+' · Ash touched: '+missed);if(hits>=12)endGame('The young Earth breathes green again. Guardian work, well done.');};board.appendChild(b);setTimeout(function(){if(b.parentNode){b.remove();if(good){missed++;} }},1600);}
  var iv=setInterval(function(){spawn();if(hits>=12||time>60){clearInterval(iv);if(time>60&&hits<12)endGame('Time! You helped '+hits+' sprouts grow.');}},800);
  setStatus('Help 12 sprouts grow before time runs out.');
}
var GAMES={hop:hopGame,puzzle:function(){memoryGame(['🌍','🌋','🌊','☄️','🌙','⭐'].slice(0,3+diff*2),'Pieces of Earth — match the pieces of a young planet.');},elements:function(){memoryGame(['H','O','C','Fe','Si','N'].slice(0,3+diff*2),'Element Friends — match the elements stars forged.');},find:findGame,time:timeGame,earth:guardianGame};
document.getElementById('start').addEventListener('click',function(){game=document.getElementById('game').value;diff=parseInt(document.getElementById('difficulty').value,10);score=0;card.hidden=true;document.onkeydown=null;hud();startTimer();GAMES[game]();});
hud();
})();
