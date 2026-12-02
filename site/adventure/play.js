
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
var ELEMENT_STORIES=[
['H','Hydrogen','Hiđrô','In 1766 Henry Cavendish collected the gas that made water when it burned — hydrogen, born in the Big Bang itself, is the oldest element of all.','Why is hydrogen the most common element in the universe?'],
['He','Helium','Heli','In 1868 astronomers saw a strange yellow line in sunlight during an eclipse — an element found in the Sun before it was ever found on Earth.','How can we discover elements in stars without touching them?'],
['C','Carbon','Cacbon','Known since ancient charcoal fires, carbon was recognized as an element in the 1700s. Every carbon atom was forged inside a star — Carbo himself.','Why can carbon build so many different things?'],
['N','Nitrogen','Nitơ','In 1772 Daniel Rutherford found the part of air that does not support life — yet nitrogen is essential for proteins and DNA. Nitro carries this puzzle.','If air is full of nitrogen, why do plants hunger for it?'],
['O','Oxygen','Oxy','In 1774 Joseph Priestley heated a red powder and released a gas that made flames blaze brighter. Two billion years earlier, microbes had filled Earth\'s air with it.','Why did oxygen change the whole world?'],
['Na','Sodium','Natri','In 1807 Humphry Davy used electricity to tear a shining metal out of soda — so reactive it bursts into flame in water. With chlorine it makes table salt.','Why does a metal that explodes in water sit safely in salt?'],
['Mg','Magnesium','Magie','Identified in 1755 by Joseph Black, magnesium burns with a brilliant white light and sits at the heart of chlorophyll, the green of leaves.','Why do leaves need magnesium to catch sunlight?'],
['Al','Aluminium','Nhôm','Once more precious than gold, aluminium was freed in 1825 by Hans Christian Ørsted. Napoleon served guests on aluminium plates to show off.','How did the most precious metal become the cheapest?'],
['Si','Silicon','Silic','Isolated in 1824 by Jöns Jacob Berzelius, silicon is the element of sand, stone — and computer chips. Earth\'s crust is built on it.','Why does sand run our digital world?'],
['P','Phosphorus','Phốtpho','In 1669 alchemist Hennig Brand boiled down urine hunting for gold — and found a substance that glowed in the dark instead. Phosphorus lights life\'s energy currency, ATP.','Why does phosphorus glow?'],
['S','Sulfur','Lưu huỳnh','Known since antiquity as brimstone near volcanoes, sulfur smells of rotten eggs and helps build proteins in every living cell.','Why do volcanoes smell of sulfur?'],
['Cl','Chlorine','Clo','In 1774 Carl Wilhelm Scheele produced a greenish gas from acid — chlorine, which with sodium makes salt and keeps drinking water safe.','How can a poisonous gas make water safe?'],
['K','Potassium','Kali','In 1807 Humphry Davy pulled potassium from potash with electricity. It bursts into violet flame in water, yet your nerves need it to fire.','Why do your nerves run on potassium?'],
['Ca','Calcium','Canxi','Isolated in 1808 by Davy, calcium builds bones, shells and limestone cliffs — ancient seas turned to stone.','How did seashells become mountains?'],
['Fe','Iron','Sắt','Humans first used iron fallen from the sky in meteorites. Earth\'s core is iron, and the iron in your blood was forged in a dying star.','Why is there star-iron in your blood?'],
['Cu','Copper','Đồng','Worked for over 10,000 years, copper began the age of metals. It carries electricity through our wires and warmth through our pans.','Why did copper start the age of metals?'],
['Zn','Zinc','Kẽm','Recognized in 1746 by Andreas Marggraf, zinc protects iron from rust and helps hundreds of enzymes in your body work.','Why does zinc stop rust?'],
['Ag','Silver','Bạc','Treasured since ancient times, silver is the best electrical conductor of all metals and turns black when it meets sulfur in the air.','Why does silver tarnish?'],
['Au','Gold','Vàng','Gold does not rust or tarnish, so ancient gold still shines today. It was forged when neutron stars collided, long before Earth.','Why does gold never rust?'],
['Hg','Mercury','Thủy ngân','The only metal liquid at room temperature, mercury was known to ancient alchemists as quicksilver — beautiful, useful, and poisonous.','Why is mercury liquid when other metals are solid?'],
['Pb','Lead','Chì','Soft and heavy, lead was used by Romans for pipes — and its poison taught humanity hard lessons about invisible dangers.','How did lead teach us about poison?'],
['I','Iodine','Iốt','In 1811 Bernard Courtois burned seaweed ash and saw violet vapor rise — iodine, named from the Greek for violet. Your thyroid needs it.','Why does seaweed hold a violet secret?'],
['Ti','Titanium','Titan','Found in 1791 by William Gregor in black sand and named for the Titans of myth, titanium is as strong as steel but far lighter.','Why is titanium strong yet light?'],
['U','Uranium','Urani','Discovered in 1789 by Martin Klaproth and named for the planet Uranus, uranium\'s slow decay keeps Earth\'s interior warm — and powers stars\' furnaces in reverse.','Why is Earth\'s heart still hot?']];
window.ELEMENT_STORIES=ELEMENT_STORIES;
function drawElement(){
 var got=[]; try{got=JSON.parse(localStorage.getItem('ce-elements')||'[]');}catch(e){}
 var pool=ELEMENT_STORIES.filter(function(e){return got.indexOf(e[0])<0;});
 if(!pool.length)pool=ELEMENT_STORIES;
 var e=pool[Math.floor(Math.random()*pool.length)];
 var isNew=got.indexOf(e[0])<0;
 if(isNew){got.push(e[0]);try{localStorage.setItem('ce-elements',JSON.stringify(got));}catch(err){}}
 document.getElementById('elementStory').innerHTML='<h3 style="font-family:var(--font-display);margin:.6em 0 .2em">⚛️ Element Discovery — '+e[0]+' · '+e[1]+' ('+e[2]+')</h3><p>'+e[3]+'</p><p><b>Wonder Question:</b> '+e[4]+'</p><p><b>Your element collection: '+got.length+' / '+ELEMENT_STORIES.length+'</b>'+(isNew?' — new element unlocked! 🎉':'')+' See them all in the <a href="#elements">Element Explorer</a>.</p>';
 if(window.renderElements)window.renderElements();
}
function discover(){card.hidden=false;document.getElementById('cardText').textContent=FACTS[game];drawElement();try{var st=JSON.parse(localStorage.getItem('ce-stats')||'{}');st.games=(st.games||0)+1;st.best=Math.max(st.best||0,score);localStorage.setItem('ce-stats',JSON.stringify(st));}catch(e){}}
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
