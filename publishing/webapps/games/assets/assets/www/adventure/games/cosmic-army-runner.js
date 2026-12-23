/* Cosmic Army Runner — CarboEvera Play & Discover.
   Signed-algebra gate runner: 15–30 math gates per stage, boss HP set from a
   reachable optimal path. Gameplay identical in VI/EN/FR; only text differs.
   Fixes vs the supplied standalone draft: duplicate generateStagePlan removed
   (the true-negative version was being overwritten), fillBreakdown closed and
   completed, bullet→boss / bullet→flip-gate resolution restored, signed ammo
   no longer clamped to 0, quiz traps de-duplicated, element counter cycle
   closed (lux previously "beat" itself), boss damage capped by the ammo pool
   so an under-powered squad cannot grind forever, score floored at 0. */
(function () {
"use strict";

var STR = {
vi:{troops:"Quân",ammo:"Đạn / Lực bắn",gate:"Cổng",correct:"Đúng",shield:"Khiên",
 chooseHero:"Chọn chiến binh dẫn đầu",chooseLevel:"Chọn màn chơi",playStage:"▶ Chơi theo màn",
 endless:"∞ Vòng lặp vô hạn",record:"Kỷ lục",maxLoop:"Vòng tối đa",
 rulesTitle:"Luật sinh tồn — tính chuẩn mới thắng",
 rule1:"Mỗi màn có 15–30 cổng toán học & chiến thuật. Quân và đạn có thể âm thật: nhân một số âm sẽ làm nợ nặng thêm, đảo dấu mới cứu được.",
 rule2:"HP Boss đặt ở 80%–88% lượng đạn của đường tối ưu — chọn sai vài cổng là thiếu đạn thua Boss.",
 rule3:"Vuốt, kéo chuột hoặc phím A-D / ◀ ▶ để chọn làn. Bắn vỡ cổng đỏ để đảo − thành +.",
 victory:"CHIẾN THẮNG!",defeat:"THẤT BẠI!",breakdown:"📊 Bảng phân tích toán học",
 gates:"Số cổng",optLoss:"Tối ưu / Lỗ",ammoMax:"Đạn đạt / Tối đa",bossReq:"HP Boss yêu cầu",
 negTimes:"Số lần từng âm",negMul:"Bị nhân âm / đảo dấu",accuracy:"Độ chính xác",
 survivors:"Quân sống sót",score:"Điểm số",nextLevel:"▶ Màn tiếp theo",retry:"↻ Thử lại màn mới",
 finish:"Kết thúc & xem điểm",home:"⌂ Về trang chủ",progress:"Tiến độ",stage:"Màn",loop:"Vòng",
 optimal:"TỐI ƯU!",losing:"CHỌN LỖ!",wrong:"SAI! PHẠT ÂM",enough:"✅ ĐỦ HỎA LỰC HẠ BOSS",
 notEnough:"⚠️ THIẾU ĐẠN!",bossIn:"⚔️ BOSS XUẤT HIỆN!",debt:"NỢ QUÂN",shieldBlock:"💠 ĐỠ ĐÒN BẰNG KHIÊN!",
 outAmmo:"Hết đạn / đang âm đạn khi đối đầu",cantBeat:"Không đủ đạn/quân để hạ",
 signFlip:"Cổng đảo dấu",negTrap:"Bẫy nhân âm!",lighterSub:"Trừ nhẹ hơn",keepSign:"Giữ dấu ÷2",
 oddMul:"Nhân lẻ trừ",ammoDirect:"Trừ thẳng đạn",atkDown:"Giảm lực bắn",atkUp:"Tăng lực đạn",
 moreTroops:"Tăng số lượng",flipSign:"Đổi dấu quân",plainAdd:"Cộng thường",trade:"Đánh đổi hỏa lực",
 safer:"An toàn hơn",shootFlip:"🔫 Bắn đảo thành +",stable:"Ổn định",mirage:"⚡ Ảo ảnh!",sure:"Chắc chắn",
 quick:"Tính nhanh!",straightAdd:"Cộng thẳng",halveAdd:"Chia đôi + cộng",mulAdd:"Nhân + cộng",
 directAdd:"Cộng trực tiếp",answer:"Đáp án?",counter:"Khắc hệ!",counterQ:"Khắc hệ?",
 warnNeg:"CẢNH GIÁC BẪY NHÂN ÂM!",signedAlg:"ĐẠI SỐ CÓ DẤU!",debtCmp:"SO SÁNH NỢ ĐẠN!",
 ammoCmp:"SO SÁNH TỔNG ĐẠN!",flipGate:"CỔNG ĐẢO DẤU ±x!",tradeGate:"ĐÁNH ĐỔI HỎA LỰC!",
 biggest:"CHỌN QUÂN LỚN NHẤT!",whichBigger:"BIỂU THỨC NÀO LỚN HƠN?",calcAmmo:"TÍNH CHUẨN ĐỂ ĐỦ ĐẠN!",
 shootOrAtk:"BẮN ĐẢO CHIỀU HOẶC CHỌN ATK!",mirageGate:"CĂN THỜI ĐIỂM ẢO ẢNH!",
 counterOf:"KHẮC HỆ",isWhat:"LÀ?",troopUnit:"quân",ammoUnit:"ĐẠN",warp:"WARP VÒNG",
 contLoop:"∞ Tiếp tục vòng tiếp theo",bossHp:"Boss HP",ammoLeft:"Đạn còn lại",fighting:"Đang giao tranh…",
 missing:"Thiếu",ammoShort:"đạn để hạ Boss!",hpTrade:"HP −20% (đánh đổi)"},
en:{troops:"Troops",ammo:"Bullets / Firepower",gate:"Gate",correct:"Correct",shield:"Shield",
 chooseHero:"Choose your lead warrior",chooseLevel:"Choose a level",playStage:"▶ Play levels",
 endless:"∞ Endless loop",record:"Record",maxLoop:"Max loop",
 rulesTitle:"Survival rule — accurate math wins",
 rule1:"Each level has 15–30 math & strategy gates. Troops and bullets can truly go negative: multiplying a negative deepens the debt, only a sign flip rescues you.",
 rule2:"Boss HP is set at 80%–88% of the optimal path's bullets — a few wrong gates and you won't have enough to beat the Boss.",
 rule3:"Swipe, drag the mouse, or press A-D / ◀ ▶ to choose a lane. Shoot the red gate apart to flip − into +.",
 victory:"VICTORY!",defeat:"DEFEAT!",breakdown:"📊 Math analysis",
 gates:"Number of gates",optLoss:"Optimal / Loss",ammoMax:"Bullets reached / Maximum",bossReq:"Boss HP required",
 negTimes:"Times you went negative",negMul:"Negative multiplication / sign flip",accuracy:"Accuracy",
 survivors:"Surviving troops",score:"Score",nextLevel:"▶ Next level",retry:"↻ Try a new level",
 finish:"Finish & see score",home:"⌂ Back to home",progress:"Progress",stage:"Level",loop:"Loop",
 optimal:"OPTIMAL!",losing:"LOSING CHOICE!",wrong:"WRONG! NEGATIVE PENALTY",enough:"✅ ENOUGH FIREPOWER",
 notEnough:"⚠️ NOT ENOUGH BULLETS!",bossIn:"⚔️ BOSS INCOMING!",debt:"TROOP DEBT",shieldBlock:"💠 BLOCKED BY SHIELD!",
 outAmmo:"Out of bullets / negative bullets facing",cantBeat:"Not enough bullets/troops to defeat",
 signFlip:"Sign-flip gate",negTrap:"Negative-multiplication trap!",lighterSub:"Lighter subtraction",keepSign:"Keep the sign ÷2",
 oddMul:"Odd multiplication, then subtract",ammoDirect:"Subtract bullets directly",atkDown:"Reduce firepower",atkUp:"Increase bullet power",
 moreTroops:"Increase quantity",flipSign:"Flip the troops' sign",plainAdd:"Normal addition",trade:"Firepower trade-off",
 safer:"Safer",shootFlip:"🔫 Shots flip into +",stable:"Stable",mirage:"⚡ Illusion!",sure:"Guaranteed",
 quick:"Quick calculation!",straightAdd:"Straight addition",halveAdd:"Halve + add",mulAdd:"Multiply + add",
 directAdd:"Add directly",answer:"Answer?",counter:"Elemental advantage!",counterQ:"Elemental advantage?",
 warnNeg:"BEWARE THE NEGATIVE-MULTIPLICATION TRAP!",signedAlg:"SIGNED ALGEBRA!",debtCmp:"COMPARE THE BULLET DEBT!",
 ammoCmp:"COMPARE TOTAL BULLETS!",flipGate:"SIGN-FLIP GATE ±x!",tradeGate:"FIREPOWER TRADE-OFF!",
 biggest:"CHOOSE THE BIGGEST SQUAD!",whichBigger:"WHICH EXPRESSION IS BIGGER?",calcAmmo:"CALCULATE TO KEEP ENOUGH BULLETS!",
 shootOrAtk:"SHOOT TO FLIP OR TAKE ATK!",mirageGate:"TIME THE ILLUSION!",
 counterOf:"WHAT BEATS",isWhat:"?",troopUnit:"troops",ammoUnit:"BULLETS",warp:"WARP TO LOOP",
 contLoop:"∞ Continue to the next loop",bossHp:"Boss HP",ammoLeft:"Bullets left",fighting:"Fighting…",
 missing:"Missing",ammoShort:"bullets to beat the Boss!",hpTrade:"HP −20% (trade-off)"},
fr:{troops:"Troupes",ammo:"Munitions / Puissance de tir",gate:"Portail",correct:"Juste",shield:"Bouclier",
 chooseHero:"Choisis ton guerrier de tête",chooseLevel:"Choisis un niveau",playStage:"▶ Jouer les niveaux",
 endless:"∞ Boucle infinie",record:"Record",maxLoop:"Boucle max",
 rulesTitle:"Règle de survie — calcule juste pour gagner",
 rule1:"Chaque niveau compte 15 à 30 portails de maths et de stratégie. Tes troupes et munitions peuvent vraiment passer en négatif : multiplier un négatif creuse la dette, seule une inversion de signe te sauve.",
 rule2:"Les PV du boss sont fixés à 80 %–88 % des munitions du chemin optimal : quelques mauvais portails et tu n'auras pas assez de munitions pour le vaincre.",
 rule3:"Glisse ton doigt, fais glisser la souris ou appuie sur A-D / ◀ ▶ pour choisir ta voie. Détruis le portail rouge pour inverser − en +.",
 victory:"VICTOIRE !",defeat:"DÉFAITE !",breakdown:"📊 Analyse mathématique",
 gates:"Nombre de portails",optLoss:"Optimal / Perte",ammoMax:"Munitions obtenues / Maximum",bossReq:"PV du boss requis",
 negTimes:"Nombre de fois en négatif",negMul:"Multiplication négative / inversion de signe",accuracy:"Précision",
 survivors:"Troupes survivantes",score:"Score",nextLevel:"▶ Niveau suivant",retry:"↻ Essaie un nouveau niveau",
 finish:"Terminer et voir le score",home:"⌂ Retour à l'accueil",progress:"Progression",stage:"Niveau",loop:"Boucle",
 optimal:"OPTIMAL !",losing:"CHOIX PERDANT !",wrong:"FAUX ! PÉNALITÉ NÉGATIVE",enough:"✅ ASSEZ DE PUISSANCE DE TIR",
 notEnough:"⚠️ PAS ASSEZ DE MUNITIONS !",bossIn:"⚔️ LE BOSS APPARAÎT !",debt:"DETTE DE TROUPES",shieldBlock:"💠 BLOQUÉ PAR LE BOUCLIER !",
 outAmmo:"Munitions épuisées / négatives face à",cantBeat:"Pas assez de munitions/troupes pour vaincre",
 signFlip:"Portail d'inversion de signe",negTrap:"Piège de multiplication négative !",lighterSub:"Soustraction plus légère",keepSign:"Garde le signe ÷2",
 oddMul:"Multiplication impaire, puis soustraction",ammoDirect:"Soustraction directe de munitions",atkDown:"Réduction de la puissance de tir",atkUp:"Augmentation de la puissance des munitions",
 moreTroops:"Augmentation du nombre",flipSign:"Inversion du signe des troupes",plainAdd:"Addition simple",trade:"Compromis de puissance de tir",
 safer:"Plus sûr",shootFlip:"🔫 Les tirs s'inversent en +",stable:"Stable",mirage:"⚡ Illusion !",sure:"Garanti",
 quick:"Calcul rapide !",straightAdd:"Addition directe",halveAdd:"Diviser par deux + additionner",mulAdd:"Multiplier + additionner",
 directAdd:"Additionner directement",answer:"Réponse ?",counter:"Avantage élémentaire !",counterQ:"Avantage élémentaire ?",
 warnNeg:"ATTENTION AU PIÈGE DE MULTIPLICATION NÉGATIVE !",signedAlg:"ALGÈBRE SIGNÉE !",debtCmp:"COMPARE LA DETTE DE MUNITIONS !",
 ammoCmp:"COMPARE LE TOTAL DE MUNITIONS !",flipGate:"PORTAIL D'INVERSION ±x !",tradeGate:"COMPROMIS DE PUISSANCE !",
 biggest:"CHOISIS LA PLUS GRANDE TROUPE !",whichBigger:"QUELLE EXPRESSION EST LA PLUS GRANDE ?",calcAmmo:"CALCULE JUSTE POUR GARDER ASSEZ DE MUNITIONS !",
 shootOrAtk:"TIRE POUR INVERSER OU PRENDS L'ATK !",mirageGate:"CHOISIS LE BON MOMENT DE L'ILLUSION !",
 counterOf:"QUI BAT",isWhat:"?",troopUnit:"troupes",ammoUnit:"MUNITIONS",warp:"WARP VERS LA BOUCLE",
 contLoop:"∞ Continuer vers la boucle suivante",bossHp:"PV du boss",ammoLeft:"Munitions restantes",fighting:"Combat en cours…",
 missing:"Il manque",ammoShort:"munitions pour vaincre le boss !",hpTrade:"PV −20 % (compromis)"}
};

/* Element cycle closed: fire>wind>earth>light>water>fire (one counter each). */
var ELEMENTS = {
  ignis:{icon:"🔥",color:"#f97316",visor:"#fef08a",beats:"aero", name:{vi:"Hỏa",en:"Fire",fr:"Feu"}},
  aqua: {icon:"💧",color:"#0ea5e9",visor:"#67e8f9",beats:"ignis",name:{vi:"Thủy",en:"Water",fr:"Eau"}},
  terra:{icon:"🌿",color:"#10b981",visor:"#d1fae5",beats:"lux",  name:{vi:"Thổ",en:"Earth",fr:"Terre"}},
  aero: {icon:"🌪️",color:"#a855f7",visor:"#f5d0fe",beats:"terra",name:{vi:"Gió",en:"Wind",fr:"Vent"}},
  lux:  {icon:"✨",color:"#eab308",visor:"#ffffff",beats:"aqua", name:{vi:"Quang",en:"Light",fr:"Lumière"}}
};
var HEROES = [
  {id:"ignis",name:"Ignis",atk:12,startSquad:10,hpMult:1},
  {id:"aqua", name:"Aqua", atk:11,startSquad:10,hpMult:0.9},
  {id:"terra",name:"Terra",atk:10,startSquad:11,hpMult:0.72},
  {id:"aero", name:"Aero", atk:13,startSquad:10,hpMult:1.12},
  {id:"lux",  name:"Lux",  atk:12,startSquad:10,hpMult:1}
];
var LEVELS = [
  {id:1,skyTop:"#060f24",skyBot:"#172554",edge:"#38bdf8",track:"#0d1936",bossElem:"terra",bossColor:"#059669",bossCore:"#fde047",speed:0.40,
   name:{vi:"Hành tinh khởi nguyên",en:"Primordial Planet",fr:"Planète primordiale"},
   boss:{vi:"Golem Khởi Nguyên",en:"Primordial Golem",fr:"Golem primordial"}},
  {id:2,skyTop:"#160926",skyBot:"#312e81",edge:"#fb923c",track:"#1c1233",bossElem:"ignis",bossColor:"#ea580c",bossCore:"#fef08a",speed:0.43,
   name:{vi:"Vành đai tiểu hành tinh",en:"Asteroid Belt",fr:"Ceinture d'astéroïdes"},
   boss:{vi:"Titan Hỏa Diệm",en:"Flame Titan",fr:"Titan de flammes"}},
  {id:3,skyTop:"#080414",skyBot:"#2e1065",edge:"#c084fc",track:"#130b26",bossElem:"lux",bossColor:"#581c87",bossCore:"#f43f5e",speed:0.46,
   name:{vi:"Vùng không gian tối",en:"Dark Space Zone",fr:"Zone d'espace sombre"},
   boss:{vi:"Thực Thể Hố Đen",en:"Black Hole Entity",fr:"Entité du trou noir"}},
  {id:4,skyTop:"#061f29",skyBot:"#1e3a5f",edge:"#2dd4bf",track:"#0e2230",bossElem:"aero",bossColor:"#0f766e",bossCore:"#67e8f9",speed:0.49,
   name:{vi:"Tinh vân nguyên tố",en:"Elemental Nebula",fr:"Nébuleuse élémentaire"},
   boss:{vi:"Bão Tố Tinh Vân",en:"Nebula Storm",fr:"Tempête de nébuleuse"}},
  {id:5,skyTop:"#070b1a",skyBot:"#1e3a8a",edge:"#facc15",track:"#0d1733",bossElem:"aqua",bossColor:"#0284c7",bossCore:"#facc15",speed:0.52,
   name:{vi:"Cổng thiên hà",en:"Galactic Gate",fr:"Portail galactique"},
   boss:{vi:"Chúa Tể Ngân Hà",en:"Galactic Overlord",fr:"Seigneur galactique"}}
];

var SAVE_KEY = "carboevera-cosmic-army-runner-v1";
function loadSave(){try{var d=JSON.parse(localStorage.getItem(SAVE_KEY)||"null");
  if(d&&typeof d==="object")return{unlocked:Math.min(5,Math.max(1,d.unlocked|0||1)),bestScore:Math.max(0,d.bestScore|0),maxLoop:Math.max(0,d.maxLoop|0),heroId:d.heroId||"ignis"};}catch(e){}
  return{unlocked:1,bestScore:0,maxLoop:0,heroId:"ignis"};}
function writeSave(d){try{localStorage.setItem(SAVE_KEY,JSON.stringify(d));}catch(e){}}

/* True signed algebra: no floor-at-zero during gate transitions. Squad and
   ATK may go negative; ammo = round(squad*atk) keeps its sign. Upper caps
   only, for performance. */
function simApply(opt,s){
  var squad=s.squad,atk=s.atk,hpMult=s.hpMult||1,bonus=s.bonus||0;
  var negEvents=s.negEvents||0,negMulEvents=s.negMulEvents||0,wasNegative=!!s.wasNegative;
  var prevAmmo=Math.round(squad*atk+bonus);
  switch(opt.kind){
    case "add": squad+=opt.val; break;
    case "sub": squad-=opt.val; break;
    case "mulSub": if(squad<0)negMulEvents++; squad=Math.trunc(squad*opt.mul-opt.sub); break;
    case "divAdd": squad=Math.trunc(squad/opt.div+opt.add); break;
    case "mulAdd": if(squad<0&&opt.mul>1)negMulEvents++; squad=Math.trunc(squad*opt.mul+opt.add); break;
    case "atkPct": atk=atk*(1+opt.pct/100); break;
    case "atkPenalty": atk=atk*(1-opt.pct/100); break;
    case "ammoDelta": {var na=prevAmmo+opt.delta;
      atk=squad!==0?na/squad:(na>=0?Math.max(4,Math.abs(atk)):-Math.max(4,Math.abs(atk)));} break;
    case "signFlip": squad=-squad; negMulEvents++; break;
    case "tradeAmmo": squad=Math.round(squad*opt.squadMul); atk=atk*opt.atkMul; hpMult*=opt.hpMul; break;
    case "brainWin": bonus+=Math.round(Math.abs(prevAmmo)*0.08)+80; break;
    case "brainLose": if(squad<0)negMulEvents++; bonus-=Math.round(Math.abs(prevAmmo)*0.08)+80; break;
    case "flip": squad+=opt.val; break;
  }
  squad=Math.max(-260,Math.min(260,squad));
  if(Math.abs(atk)>500)atk=Math.sign(atk)*500;
  var ammo=Math.round(squad*atk+bonus);
  var isNeg=squad<=0||ammo<=0;
  if(isNeg&&!wasNegative)negEvents++;
  return{squad:squad,atk:atk,hpMult:hpMult,bonus:bonus,ammo:ammo,negEvents:negEvents,
         negMulEvents:negMulEvents,wasNegative:wasNegative||isNeg};
}

/* Beam search over a fixed plan: near-true maximum final ammo (greedy
   per-gate choice loses to compounding ATK/squad trade-offs). */
function beamMaxAmmo(plan,hero,fromState,fromIdx){
  var states=[fromState||{squad:hero.startSquad,atk:hero.atk,hpMult:hero.hpMult||1,bonus:0}];
  for(var i=fromIdx||0;i<plan.length;i++){
    var next=[],seen={};
    states.forEach(function(st){
      plan[i].lanes.forEach(function(ln){
        var opt=ln.kind==="flipNeg"?{kind:"flip",val:ln.flipToVal}:ln;
        var r=simApply(opt,st);
        var key=r.squad+"|"+Math.round(r.atk*10)+"|"+Math.round((r.bonus||0)/50);
        if(!seen[key]){seen[key]=1;next.push(r);}
      });
    });
    next.sort(function(a,b){return b.ammo-a.ammo;});
    states=next.slice(0,160);
  }
  return states.reduce(function(m,st){return Math.max(m,st.ammo);},-Infinity);
}
/* Stage plan: 15–30 gates. The "optimal" lane of each gate is evaluated
   against the state reached by always taking the optimal lane, so the
   resulting maxPossibleAmmo is a genuinely reachable path (boss HP is a
   fraction of it). Mirage gates are evaluated in their positive phase and
   flip gates as successfully flipped — both are player-executable, and the
   85–92% boss ratio leaves slack for imperfect timing. */
function generateStagePlan(level,hero,loop,rng,L){
  var totalGates=Math.min(30,13+level.id*2+Math.floor(rng()*6)), attempt=0, best=null;
  while(attempt<10){
    attempt++;
    var plan=[], sim={squad:hero.startSquad,atk:hero.atk,hpMult:1,negEvents:0,negMulEvents:0,wasNegative:false};
    for(var idx=0;idx<totalGates;idx++){
      var roll=rng(), lanes=[], label="";
      var absS=Math.max(6,Math.abs(sim.squad));
      if(roll<0.44){
        var v=Math.floor(rng()*6), a, b;
        if(v===0){var sub=Math.max(12,Math.round(absS*0.65)+10),neg=Math.max(8,Math.round(absS*0.35)+4);
          a={kind:"mulSub",mul:2,sub:sub,label:"×2 − "+sub,subTxt:L.negTrap,color:"#ef4444"};
          b={kind:"sub",val:neg,label:"−"+neg,subTxt:L.lighterSub,color:"#f97316"};
          label=L.warnNeg;}
        else if(v===1){var add=Math.max(10,Math.round(absS*0.6)+6),sub2=Math.max(6,Math.round(absS*0.3));
          a={kind:"divAdd",div:2,add:add,label:"÷2 + "+add,subTxt:L.keepSign,color:"#8b5cf6"};
          b={kind:"mulSub",mul:1.8,sub:sub2,label:"×1.8 − "+sub2,subTxt:L.oddMul,color:"#ec4899"};
          label=L.signedAlg;}
        else if(v===2){var delta=-(28+Math.floor(rng()*26));
          a={kind:"ammoDelta",delta:delta,label:L.ammoUnit+" "+delta,subTxt:L.ammoDirect,color:"#e11d48"};
          b={kind:"atkPenalty",pct:25,label:"ATK ×0.75",subTxt:L.atkDown,color:"#f59e0b"};
          label=L.debtCmp;}
        else if(v===3){var pct=15+Math.floor(rng()*16),add3=Math.max(6,Math.round(absS*0.35));
          a={kind:"atkPct",pct:pct,label:"ATK ×"+(1+pct/100).toFixed(2),subTxt:L.atkUp,color:"#f59e0b"};
          b={kind:"add",val:add3,label:"+"+add3+" "+L.troopUnit,subTxt:L.moreTroops,color:"#10b981"};
          label=L.ammoCmp;}
        else if(v===4){var add4=Math.max(8,Math.round(absS*0.3));
          a={kind:"signFlip",label:"±x "+L.signFlip,subTxt:L.flipSign,color:"#a855f7"};
          b={kind:"add",val:add4,label:"+"+add4+" "+L.troopUnit,subTxt:L.plainAdd,color:"#0ea5e9"};
          label=L.flipGate;}
        else{var add5=Math.max(5,Math.round(absS*0.25));
          a={kind:"tradeAmmo",squadMul:1,atkMul:1.35,hpMul:0.8,label:L.ammoUnit+" ×1.35",subTxt:L.hpTrade,color:"#f97316"};
          b={kind:"add",val:add5,label:"+"+add5+" "+L.troopUnit,subTxt:L.safer,color:"#0ea5e9"};
          label=L.tradeGate;}
        lanes=[a,b];
      }else if(roll<0.72){
        if(rng()<0.68){
          var x=4+Math.floor(rng()*14),y=2+Math.floor(rng()*8),z=2+Math.floor(rng()*5);
          var ans=x+y*z, trap1=(x+y)*z, trap2=ans+(rng()<0.5?z:-y);
          if(trap2===ans||trap2===trap1)trap2=ans+3;
          if(trap2===trap1)trap2=ans+5;
          label="BRAIN BOOST: "+x+" + "+y+" × "+z+" = ?";
          lanes=[{kind:"brainWin",label:String(ans),subTxt:L.answer,color:"#0ea5e9",isQuiz:true},
                 {kind:"brainLose",label:String(trap1),subTxt:L.answer,color:"#0ea5e9",isQuiz:true},
                 {kind:"brainLose",label:String(trap2),subTxt:L.answer,color:"#0ea5e9",isQuiz:true}];
        }else{
          var bossEl=ELEMENTS[level.bossElem];
          var counterId=Object.keys(ELEMENTS).filter(function(k){return ELEMENTS[k].beats===level.bossElem;})[0];
          var others=Object.keys(ELEMENTS).filter(function(k){return k!==counterId&&k!==level.bossElem;});
          /* shuffle others so the two decoys vary */
          others.sort(function(){return rng()-0.5;});
          label=L.counterOf+" "+bossEl.icon+" "+bossEl.name[L._lang].toUpperCase()+" "+L.isWhat;
          lanes=[{kind:"brainWin",label:ELEMENTS[counterId].icon+" "+ELEMENTS[counterId].name[L._lang],subTxt:L.counterQ,color:"#0ea5e9",isQuiz:true},
                 {kind:"brainLose",label:ELEMENTS[others[0]].icon+" "+ELEMENTS[others[0]].name[L._lang],subTxt:L.counterQ,color:"#0ea5e9",isQuiz:true},
                 {kind:"brainLose",label:ELEMENTS[others[1]].icon+" "+ELEMENTS[others[1]].name[L._lang],subTxt:L.counterQ,color:"#0ea5e9",isQuiz:true}];
        }
        for(var fi=lanes.length-1;fi>0;fi--){var fj=Math.floor(rng()*(fi+1));var ft=lanes[fi];lanes[fi]=lanes[fj];lanes[fj]=ft;}
      }else if(roll<0.87){
        var negF=6+Math.floor(rng()*8), posF=negF+6+Math.floor(rng()*6), atkS=18+Math.floor(rng()*10);
        var flipHp=Math.round(Math.max(8,Math.abs(sim.atk)*0.9)*4);
        lanes=[{kind:"flipNeg",flipToVal:posF,val:negF,shootable:true,flipHp:flipHp,maxFlipHp:flipHp,
                label:"−"+negF,subTxt:L.shootFlip+posF,color:"#ef4444"},
               {kind:"atkPct",pct:atkS,label:"ATK ×"+(1+atkS/100).toFixed(2),subTxt:L.stable,color:"#f59e0b"}];
        label=L.shootOrAtk;
      }else{
        var posM=Math.max(8,Math.round(absS*0.45)+4), negM=Math.max(6,Math.round(absS*0.35));
        lanes=[{kind:"add",val:posM,altNeg:negM,isMirage:true,label:"+"+posM,subTxt:L.mirage,color:"#a855f7"},
               {kind:"atkPct",pct:20,label:"ATK ×1.20",subTxt:L.sure,color:"#0ea5e9"}];
        label=L.mirageGate;
      }
      var bestScore=-Infinity,bestIdx=0;
      lanes.forEach(function(ln,i){
        var evalOpt=ln.kind==="flipNeg"?{kind:"flip",val:ln.flipToVal}:ln;
        var res=simApply(evalOpt,sim);
        var remaining=totalGates-idx-1;
        var projected=res.ammo*Math.pow(1.06,Math.min(remaining,6))-res.negMulEvents*180;
        ln.expectedAmmo=res.ammo;
        if(projected>bestScore){bestScore=projected;bestIdx=i;}
      });
      lanes.forEach(function(ln,i){ln.isOptimal=(i===bestIdx);});
      var chosen=lanes[bestIdx].kind==="flipNeg"?{kind:"flip",val:lanes[bestIdx].flipToVal}:lanes[bestIdx];
      sim=simApply(chosen,sim);
      if(lanes.length===2&&rng()<0.5)lanes.reverse();
      plan.push({idx:idx,lanes:lanes,label:(idx+1)+"/"+totalGates+" · "+label});
    }
    var maxAmmo=Math.round(sim.squad*sim.atk);
    best={totalGates:totalGates,plan:plan,maxPossibleAmmo:maxAmmo};
    if(maxAmmo>350)break;
  }
  var dpMax=beamMaxAmmo(best.plan,hero);
  var maxPossible=Math.max(400,dpMax);
  var ratio=Math.min(0.90,0.80+rng()*0.08+(loop-1)*0.01);
  return{totalGates:best.totalGates,plan:best.plan,maxPossibleAmmo:maxPossible,
         bossMaxHp:Math.min(Math.round(maxPossible*0.9),Math.max(300,Math.round(maxPossible*ratio))),ratio:ratio};
}

function esc(s){return String(s).replace(/[<>&"]/g,function(c){
  return{"<":"&lt;",">":"&gt;",'"':"&quot;","&":"&amp;"}[c];});}
function rr(g,x,y,w,h,r){r=Math.min(r,w/2,h/2);g.beginPath();
  g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);
  g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();}

window.CE_GAME = {
  size:{w:960,h:600},
  rules:{
    vi:"<p><b>"+STR.vi.rulesTitle+"</b></p><p>"+STR.vi.rule1+"</p><p>"+STR.vi.rule2+"</p><p>"+STR.vi.rule3+"</p>",
    en:"<p><b>"+STR.en.rulesTitle+"</b></p><p>"+STR.en.rule1+"</p><p>"+STR.en.rule2+"</p><p>"+STR.en.rule3+"</p>",
    fr:"<p><b>"+STR.fr.rulesTitle+"</b></p><p>"+STR.fr.rule1+"</p><p>"+STR.fr.rule2+"</p><p>"+STR.fr.rule3+"</p>"
  },
  create:function(ctx){
    var lang=ctx.lang in STR?ctx.lang:"en";
    var L=Object.assign({_lang:lang},STR[lang]);
    var g=ctx.g,W=ctx.W,H=ctx.H;
    var save=loadSave();
    var hero=HEROES.filter(function(h){return h.id===save.heroId;})[0]||HEROES[0];
    var selLevel=0, mode="STAGE", loopCount=1, level=LEVELS[0], plan=null;
    var state="MENU"; /* MENU RUN BOSS DONE */
    var squad=10,atk=10,hpMult=1,shields=1,score=0;
    var squadX=0,targetX=0,gateCursor=0,gatesCleared=0,optHits=0,wrongHits=0;
    var negEvents=0,negMulEvents=0,wasNeg=false;
    var ammoPool=0,ammoAtBoss=0,bossHp=0,bossTimer=0,bossFlash=0,bossWave=0;
    var fireTimer=0,shake=0,runTime=0,road=0,banner="";
    var gates=[],bullets=[],parts=[],floats=[];
    var stars=[];for(var i=0;i<90;i++)stars.push({x:ctx.rng(),y:ctx.rng(),s:0.6+ctx.rng()*1.8,v:0.1+ctx.rng()*0.25});
    var fmt=function(n){return Math.round(n).toLocaleString(lang==="vi"?"vi-VN":lang==="fr"?"fr-FR":"en-US");};
    var bonus=0;
    var ammo=function(){return Math.round(squad*atk+bonus);};

    function showMenu(){
      state="MENU";
      var heroBtns=HEROES.map(function(h){
        var e=ELEMENTS[h.id];
        return '<button type="button" class="btn '+(h.id===hero.id?"btn-gold":"btn-ink")+'" data-hero="'+h.id+'" style="min-width:92px">'+
          e.icon+" "+h.name+"<br><small>ATK "+h.atk+" · "+e.name[lang]+"</small></button>";}).join("");
      var lvlBtns=LEVELS.map(function(lv,i){
        var locked=lv.id>save.unlocked;
        return '<button type="button" class="btn '+(i===selLevel?"btn-gold":"btn-ink")+'" data-level="'+i+'" '+(locked?"disabled":"")+' style="min-width:64px">'+
          (locked?"🔒":"M"+lv.id)+"<br><small>"+ELEMENTS[lv.bossElem].icon+" Boss</small></button>";}).join("");
      ctx.overlay('<div class="ce-panel" style="max-width:640px"><h2>🚀 Cosmic Army Runner</h2>'+
        '<p><small>'+L.record+": <b>"+fmt(save.bestScore)+"</b> · "+L.maxLoop+": <b>"+(save.maxLoop||0)+"</b></small></p>"+
        '<p style="text-align:left"><b>'+L.chooseHero+'</b></p><div class="btnrow" style="flex-wrap:wrap">'+heroBtns+"</div>"+
        '<p style="text-align:left"><b>'+L.chooseLevel+'</b></p><div class="btnrow" style="flex-wrap:wrap">'+lvlBtns+"</div>"+
        '<div class="btnrow" style="flex-wrap:wrap;margin-top:10px">'+
        '<button type="button" class="btn btn-gold" id="carPlay">'+L.playStage+"</button>"+
        '<button type="button" class="btn btn-ink" id="carEndless">'+L.endless+"</button></div>"+
        '<p style="text-align:left"><small><b>'+L.rulesTitle+"</b><br>• "+L.rule1+"<br>• "+L.rule2+"<br>• "+L.rule3+"</small></p></div>");
      var root=ctx.canvas.parentNode;
      root.querySelectorAll("[data-hero]").forEach(function(b){b.addEventListener("click",function(){
        hero=HEROES.filter(function(h){return h.id===b.getAttribute("data-hero");})[0];
        save.heroId=hero.id;writeSave(save);ctx.sound("click");showMenu();});});
      root.querySelectorAll("[data-level]").forEach(function(b){b.addEventListener("click",function(){
        selLevel=+b.getAttribute("data-level");ctx.sound("click");showMenu();});});
      root.querySelector("#carPlay").addEventListener("click",function(){ctx.sound("click");startRun("STAGE",false);});
      root.querySelector("#carEndless").addEventListener("click",function(){ctx.sound("click");startRun("ENDLESS",false);});
    }

    function startRun(m,keepLoop){
      mode=m; if(!keepLoop){loopCount=1;score=0;}
      level=mode==="ENDLESS"?LEVELS[(loopCount-1)%LEVELS.length]:LEVELS[selLevel];
      plan=generateStagePlan(level,hero,loopCount,ctx.rng,L);
      squad=hero.startSquad;atk=hero.atk;hpMult=hero.hpMult||1;shields=1;
      squadX=0;targetX=0;gateCursor=0;gatesCleared=0;optHits=0;wrongHits=0;
      negEvents=0;negMulEvents=0;wasNeg=false;bonus=0;ammoAtBoss=0;ammoPool=0;
      bossHp=plan.bossMaxHp;bossTimer=1.6;bossFlash=0;bossWave=0;fireTimer=0;shake=0;
      gates=[];bullets=[];parts=[];floats=[];
      ctx.setScore(score);
      ctx.setLevel(mode==="ENDLESS"?"∞ "+loopCount:level.id+" / "+LEVELS.length);
      ctx.overlay(null);
      state="RUN";
      spawnRow();
    }
    function spawnRow(){
      if(gateCursor>=plan.totalGates)return;
      var row=plan.plan[gateCursor++],n=row.lanes.length;
      row.lanes.forEach(function(ln,i){
        gates.push(Object.assign({},ln,{
          x:n===2?(i===0?-0.46:0.46):(i===0?-0.60:i===1?0:0.60),
          w:n===2?0.42:0.34,z:1.0,rowIdx:row.idx,triggered:false,
          mirageTimer:0,mirageFlip:false,baseVal:ln.val}));
      });
      var travel=0.88/(level.speed+(mode==="ENDLESS"?Math.min(0.12,(loopCount-1)*0.02):0));
      gates.forEach(function(gt){if(gt.isMirage)gt.mirageTimer=travel*0.36;});
      banner=row.label;
    }
    function float(x,y,text,color){floats.push({x:x,y:y,text:text,color:color||"#fde047",life:1.15});}
    function burst(x,y,color){for(var i=0;i<14;i++){var a=Math.random()*6.283,sp=0.08+Math.random()*0.28;
      parts.push({x:x,y:y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,color:color,life:0.45+Math.random()*0.3,s:2.5+Math.random()*3});}}

    function applyGate(gt){
      /* Judge optimality from the player's actual state: best final ammo
         reachable through each lane of this row (beam over the rest). */
      var rowLanes=gates.filter(function(it){return it.rowIdx===gt.rowIdx;});
      var cur={squad:squad,atk:atk,hpMult:hpMult,bonus:bonus};
      var laneBest=rowLanes.map(function(ln){
        var opt=ln.kind==="flipNeg"?(ln.shootable?{kind:"flip",val:ln.flipToVal}:{kind:"sub",val:ln.val})
                :ln.isMirage&&ln.mirageFlip?{kind:"sub",val:ln.altNeg}:ln;
        var st=simApply(opt,cur);
        return beamMaxAmmo(plan.plan,hero,st,gt.rowIdx+1);
      });
      var bestFinal=Math.max.apply(null,laneBest);
      gt.isOptimal=laneBest[rowLanes.indexOf(gt)]>=bestFinal-Math.max(1,Math.abs(bestFinal)*0.005);
      gatesCleared++;
      var prev=ammo();
      var res=simApply(gt,{squad:squad,atk:atk,hpMult:hpMult,bonus:bonus,negEvents:negEvents,negMulEvents:negMulEvents,wasNegative:wasNeg});
      squad=res.squad;atk=res.atk;hpMult=res.hpMult;bonus=res.bonus;negEvents=res.negEvents;
      negMulEvents=res.negMulEvents;wasNeg=res.wasNegative;
      var now=ammo();
      if(gt.isOptimal){optHits++;score+=120;
        if(gt.isQuiz){shields=Math.min(5,shields+1);ctx.sound("pickup");}else ctx.sound("merge");
        float(gt.x,0.25,L.optimal+" "+(now-prev>=0?"+":"")+fmt(now-prev)+" "+L.ammoUnit,now>=prev?"#34d399":"#fbbf24");
        burst(gt.x,0.16,"#34d399");
      }else{wrongHits++;ctx.sound("hit");shake=0.22;
        float(gt.x,0.25,gt.isQuiz?L.wrong:L.losing,"#fb7185");burst(gt.x,0.16,"#ef4444");}
      ctx.setScore(score);
      gates=gates.filter(function(it){return it.rowIdx!==gt.rowIdx;});
      if(gatesCleared>=plan.totalGates){
        ammoAtBoss=ammo();ammoPool=Math.max(0,ammoAtBoss);
        if(squad<=0||ammoAtBoss<=0){
          finish(false,L.outAmmo+" "+level.boss[lang]+" ("+fmt(ammoAtBoss)+")!");return;}
        state="BOSS";bossTimer=1.6;
        banner=L.bossIn+" HP: "+fmt(plan.bossMaxHp)+" vs "+L.ammoUnit+": "+fmt(ammoAtBoss);
      }else spawnRow();
    }

    function breakdownHtml(){
      var total=optHits+wrongHits,pct=total?Math.round(optHits/total*100):0;
      var achieved=ammoAtBoss||ammo(),diff=plan.bossMaxHp-achieved;
      var cell=function(k,v){return '<div class="ce-stat"><b>'+esc(v)+"</b><small>"+esc(k)+"</small></div>";};
      return '<p><b>'+L.breakdown+'</b></p><div class="ce-stats">'+
        cell(L.gates,plan.totalGates)+cell(L.optLoss,optHits+" / "+wrongHits)+
        cell(L.ammoMax,fmt(achieved)+" / "+fmt(plan.maxPossibleAmmo))+
        cell(L.bossReq,fmt(plan.bossMaxHp))+
        cell(L.accuracy,pct+"%"+(diff>0?" · "+L.missing+" "+fmt(diff)+" "+L.ammoShort:""))+
        cell(L.survivors,Math.max(0,squad))+"</div>"+
        "<p><small>"+L.negTimes+": "+negEvents+" · "+L.negMul+": "+negMulEvents+"</small></p>";
    }
    function finish(won,reason){
      if(state==="DONE")return;
      state="DONE";
      if(won){score+=500+Math.max(0,squad)*15;
        if(mode==="STAGE"&&level.id>=save.unlocked&&level.id<LEVELS.length)save.unlocked=level.id+1;}
      if(mode==="ENDLESS"&&loopCount>(save.maxLoop||0))save.maxLoop=loopCount;
      score=Math.max(0,score);
      if(score>save.bestScore)save.bestScore=score;
      writeSave(save);ctx.setScore(score);
      ctx.sound(won?"win":"lose");
      var title=won?(mode==="ENDLESS"?L.warp+" "+(loopCount+1)+"!":"🏆 "+L.victory):"💥 "+L.defeat;
      ctx.overlay('<div class="ce-panel" style="max-width:620px"><h2>'+esc(title)+"</h2>"+
        (reason?"<p>"+esc(reason)+"</p>":"")+breakdownHtml()+
        '<div class="btnrow" style="flex-wrap:wrap">'+
        (won?'<button type="button" class="btn btn-gold" id="carNext">'+(mode==="ENDLESS"?L.contLoop:L.nextLevel)+"</button>"
            :'<button type="button" class="btn btn-gold" id="carRetry">'+L.retry+"</button>")+
        '<button type="button" class="btn btn-ink" id="carFinish">'+L.finish+"</button>"+
        '<button type="button" class="btn btn-ink" id="carHome">'+L.home+"</button></div></div>");
      var root=ctx.canvas.parentNode;
      var next=root.querySelector("#carNext"),retry=root.querySelector("#carRetry");
      if(next)next.addEventListener("click",function(){ctx.sound("click");
        if(mode==="ENDLESS"){loopCount++;startRun("ENDLESS",true);}
        else{selLevel=Math.min(LEVELS.length-1,selLevel+1);startRun("STAGE",false);}});
      if(retry)retry.addEventListener("click",function(){ctx.sound("click");startRun(mode,false);});
      root.querySelector("#carFinish").addEventListener("click",function(){
        var total=optHits+wrongHits;
        ctx.end(score,{won:won,
          stars:won?(wrongHits===0?3:wrongHits<=2?2:1):0,
          stats:[{label:L.accuracy,value:(total?Math.round(optHits/total*100):0)+"%"},
                 {label:L.gates,value:gatesCleared+"/"+plan.totalGates},
                 {label:L.survivors,value:Math.max(0,squad)}],
          cardLines:[level.name[lang]+" · "+optHits+"/"+(optHits+wrongHits)+" "+L.correct]});});
      root.querySelector("#carHome").addEventListener("click",function(){ctx.sound("click");showMenu();});
    }

    function update(dt){
      runTime+=dt; if(shake>0)shake=Math.max(0,shake-dt);
      stars.forEach(function(s){s.y+=s.v*dt*(state==="RUN"?1.8:0.35);
        if(s.y>1){s.y=0;s.x=Math.random();}});
      if(state!=="RUN"&&state!=="BOSS")return;
      if(ctx.keys.left)targetX-=1.85*dt;
      if(ctx.keys.right)targetX+=1.85*dt;
      targetX=Math.max(-0.76,Math.min(0.76,targetX));
      squadX+=(targetX-squadX)*Math.min(1,dt*13);

      if(state==="RUN"){
        road=(road+dt*2.2)%1;
        var speed=level.speed+(mode==="ENDLESS"?Math.min(0.12,(loopCount-1)*0.02):0);
        fireTimer-=dt;
        if(fireTimer<=0){fireTimer=0.22;
          var sh=gates.filter(function(gt){return gt.shootable&&gt.z<0.92&&Math.abs(gt.x-squadX)<0.28;})[0];
          if(sh){bullets.push({x:squadX,y:0.85,vx:0,vy:-1.4,gate:sh,dmg:Math.max(8,Math.abs(atk)*0.9)});ctx.sound("shoot");}}
        for(var i=gates.length-1;i>=0;i--){
          var gt=gates[i]; gt.z-=speed*dt;
          if(gt.isMirage&&!gt.triggered){gt.mirageTimer-=dt;
            if(gt.mirageTimer<=0){gt.mirageTimer=(0.88/speed)*0.36;gt.mirageFlip=!gt.mirageFlip;
              if(gt.mirageFlip){gt.kind="sub";gt.val=gt.altNeg;gt.label="−"+gt.altNeg;gt.color="#ef4444";}
              else{gt.kind="add";gt.val=gt.baseVal;gt.label="+"+gt.val;gt.color="#a855f7";}}}
          if(!gt.triggered&&gt.z<=0.12){
            var closest=gates.reduce(function(best,cur){
              return Math.abs(cur.x-squadX)<Math.abs(best.x-squadX)?cur:best;},gt);
            closest.triggered=true;applyGate(closest);break;}
        }
      }else{ /* BOSS */
        fireTimer-=dt;
        if(fireTimer<=0&&ammoPool>0){fireTimer=0.13;
          var dmg=Math.min(ammoPool,Math.max(25,Math.round(ammoAtBoss*0.085)));
          ammoPool-=dmg;
          bullets.push({x:squadX+(Math.random()-0.5)*0.25,y:0.82,vx:-squadX*0.5,vy:-1.65,boss:true,dmg:dmg});
          ctx.sound("shoot");}
        bossTimer-=dt;
        if(bossTimer<=0){bossTimer=Math.max(0.75,1.35-(loopCount-1)*0.08);bossWave=0.4;
          if(shields>0){shields--;float(squadX,0.72,L.shieldBlock,"#38bdf8");}
          else{var loss=Math.max(1,Math.ceil(squad*0.16*hpMult));
            squad-=loss;shake=0.2;ctx.sound("hit");
            float(squadX,0.72,"−"+loss+" "+L.troopUnit.toUpperCase(),"#fb7185");
            if(squad<=0){finish(false,L.cantBeat+" "+level.boss[lang]+"!");return;}}}
        if(bossFlash>0)bossFlash-=dt;
        if(bossWave>0)bossWave-=dt;
      }
      for(var j=bullets.length-1;j>=0;j--){
        var b=bullets[j];b.x+=b.vx*dt;b.y+=b.vy*dt;
        if(b.boss&&b.y<=0.30){
          bossHp-=b.dmg;bossFlash=0.12;bullets.splice(j,1);
          if(bossHp<=0){bossHp=0;burst(0,0.3,"#fde047");finish(true,"");return;}
          if(ammoPool<=0&&!bullets.some(function(x){return x.boss;})){
            finish(false,L.cantBeat+" "+level.boss[lang]+" — "+L.missing+" "+fmt(bossHp)+" "+L.ammoShort);return;}
          continue;}
        if(b.gate&&b.y<=0.30){
          var tg=b.gate;bullets.splice(j,1);
          if(tg.shootable&&gates.indexOf(tg)>=0){
            tg.flipHp-=b.dmg;ctx.sound("pop");
            if(tg.flipHp<=0){tg.shootable=false;tg.kind="flip";tg.val=tg.flipToVal;
              tg.label="+"+tg.flipToVal;tg.subTxt=L.sure;tg.color="#10b981";
              float(tg.x,0.3,"+"+tg.flipToVal,"#34d399");burst(tg.x,0.25,"#34d399");}}
          continue;}
        if(b.y<-0.05)bullets.splice(j,1);
      }
      for(var p=parts.length-1;p>=0;p--){var pt=parts[p];
        pt.x+=pt.vx*dt;pt.y+=pt.vy*dt;pt.life-=dt;if(pt.life<=0)parts.splice(p,1);}
      for(var f=floats.length-1;f>=0;f--){var fl=floats[f];
        fl.y-=0.14*dt;fl.life-=dt;if(fl.life<=0)floats.splice(f,1);}
    }

    function project(xNorm,z){
      var horizon=H*0.24,bottom=H*0.94,persp=1-Math.pow(z,0.72);
      return{x:W*0.5+xNorm*(W*(0.08+0.40*persp)),y:horizon+(bottom-horizon)*persp,
             scale:0.22+0.95*persp,halfW:W*(0.08+0.40*persp)};
    }
    function drawHero(x,y,scale,t){
      var e=ELEMENTS[hero.id],bob=Math.sin(t*10+x*0.05)*2.5*scale;
      g.save();g.translate(x,y+bob);g.scale(scale,scale);
      g.fillStyle="rgba(0,0,0,.4)";g.beginPath();g.ellipse(0,14,10,4,0,0,6.283);g.fill();
      g.fillStyle=e.color+"44";g.beginPath();g.arc(0,0,15,0,6.283);g.fill();
      g.fillStyle=e.color;rr(g,-10,-4,20,15,5);g.fill();
      g.strokeStyle="rgba(255,255,255,.65)";g.lineWidth=1.2;g.stroke();
      g.fillStyle="#0f172a";g.beginPath();g.arc(0,-10,9.5,0,6.283);g.fill();
      g.strokeStyle=e.color;g.lineWidth=2;g.stroke();
      g.fillStyle=e.visor;rr(g,-6.5,-13,13,5.5,3);g.fill();
      g.beginPath();g.moveTo(0,-23);g.lineTo(3.5,-16);g.lineTo(-3.5,-16);g.closePath();g.fill();
      g.restore();
    }
    function pill(x,y,text,color){
      g.font="800 15px Inter,system-ui,sans-serif";
      var w=g.measureText(text).width+22;
      g.fillStyle="rgba(8,14,36,.78)";rr(g,x,y,w,30,15);g.fill();
      g.strokeStyle=color;g.lineWidth=1.4;g.stroke();
      g.fillStyle="#f8fafc";g.textAlign="left";g.textBaseline="middle";
      g.fillText(text,x+11,y+16);
      return w;
    }
    function render(){
      g.save();
      if(shake>0)g.translate((Math.random()-0.5)*14,(Math.random()-0.5)*14);
      var sky=g.createLinearGradient(0,0,0,H);
      sky.addColorStop(0,level.skyTop);sky.addColorStop(1,level.skyBot);
      g.fillStyle=sky;g.fillRect(-20,-20,W+40,H+40);
      stars.forEach(function(s){g.fillStyle="rgba(255,255,255,"+(0.3+s.s*0.3)+")";
        g.beginPath();g.arc(s.x*W,s.y*H,s.s,0,6.283);g.fill();});
      var pTL=project(-1,1),pTR=project(1,1),pBL=project(-1,0),pBR=project(1,0);
      g.fillStyle=level.track;g.beginPath();
      g.moveTo(pTL.x,pTL.y);g.lineTo(pTR.x,pTR.y);g.lineTo(pBR.x,pBR.y);g.lineTo(pBL.x,pBL.y);
      g.closePath();g.fill();
      g.strokeStyle=level.edge;g.lineWidth=3.5;
      g.beginPath();g.moveTo(pTL.x,pTL.y);g.lineTo(pBL.x,pBL.y);g.stroke();
      g.beginPath();g.moveTo(pTR.x,pTR.y);g.lineTo(pBR.x,pBR.y);g.stroke();
      g.strokeStyle=level.edge+"33";g.lineWidth=1.5;
      for(var i=0;i<10;i++){var z=((i/10)+(1-road)*0.1)%1;
        var pl=project(-1,z),pr=project(1,z);
        g.beginPath();g.moveTo(pl.x,pl.y);g.lineTo(pr.x,pr.y);g.stroke();}

      gates.slice().sort(function(a,b){return b.z-a.z;}).forEach(function(gt){
        if(gt.z<0||gt.z>1)return;
        var p=project(gt.x,gt.z),gw=p.halfW*gt.w*2,gh=118*p.scale;
        g.save();g.translate(p.x,p.y);
        g.fillStyle=gt.color+"d9";g.strokeStyle="#fff";g.lineWidth=2.5*p.scale;
        rr(g,-gw/2,-gh,gw,gh,12*p.scale);g.fill();g.stroke();
        g.fillStyle="#fff";g.textAlign="center";g.textBaseline="middle";
        var fs=Math.max(12,Math.round(25*p.scale));
        g.font="900 "+fs+"px Inter,system-ui,sans-serif";
        while(g.measureText(gt.label).width>gw-14&&fs>10){fs-=2;g.font="900 "+fs+"px Inter,system-ui,sans-serif";}
        g.fillText(gt.label,0,-gh*0.58);
        var fs2=Math.max(9,Math.round(13*p.scale));
        g.font="700 "+fs2+"px Inter,system-ui,sans-serif";
        while(g.measureText(gt.subTxt).width>gw-12&&fs2>8){fs2-=1;g.font="700 "+fs2+"px Inter,system-ui,sans-serif";}
        g.fillStyle="rgba(255,255,255,.94)";g.fillText(gt.subTxt,0,-gh*0.26);
        if(gt.shootable){var bw=gw*0.72;
          g.fillStyle="rgba(0,0,0,.6)";g.fillRect(-bw/2,-gh+7*p.scale,bw,7*p.scale);
          g.fillStyle="#fde047";g.fillRect(-bw/2,-gh+7*p.scale,bw*Math.max(0,gt.flipHp/gt.maxFlipHp),7*p.scale);}
        g.restore();
      });

      if(state==="BOSS"){
        var bp=project(0,0.76),pulse=1+Math.sin(runTime*4)*0.04;
        g.save();g.translate(bp.x,bp.y-34);g.scale(pulse,pulse);
        if(bossWave>0){g.strokeStyle="rgba(244,63,94,.85)";g.lineWidth=6;
          g.beginPath();g.arc(0,0,(1-bossWave*2.2)*180+60,0,6.283);g.stroke();}
        g.fillStyle=bossFlash>0?"#ffffff":level.bossColor;
        g.beginPath();g.arc(0,0,58,0,6.283);g.fill();
        g.strokeStyle=level.bossCore;g.lineWidth=5;g.stroke();
        g.fillStyle=level.bossCore;g.beginPath();g.arc(0,-4,19,0,6.283);g.fill();
        g.fillStyle="#0f172a";g.beginPath();g.arc(0,-4,7.5,0,6.283);g.fill();
        g.restore();
      }

      var sp=project(squadX,0.09);
      if(squad<=0&&(state==="RUN"||state==="BOSS")){
        g.save();g.translate(sp.x,sp.y-12);
        g.fillStyle="rgba(239,68,68,.25)";g.strokeStyle="#f87171";g.lineWidth=2;g.setLineDash([6,4]);
        g.beginPath();g.ellipse(0,0,72,20,0,0,6.283);g.fill();g.stroke();g.setLineDash([]);
        g.fillStyle="#fca5a5";g.font="900 15px Inter,system-ui,sans-serif";g.textAlign="center";
        g.fillText(L.debt+": "+squad,0,5);g.restore();
      }else{
        var vis=Math.min(28,Math.max(0,squad));
        for(var k=vis-1;k>=0;k--){
          var row=Math.floor(k/5),col=(k%5)-2;
          drawHero(sp.x+col*26+(row%2?13:0),sp.y-row*17,0.95-row*0.05,runTime+k*0.2);}
      }
      bullets.forEach(function(b){g.fillStyle="#fde047";g.beginPath();
        g.arc(W*0.5+b.x*W*0.42,b.y*H,b.boss?6:4,0,6.283);g.fill();});
      parts.forEach(function(p){g.globalAlpha=Math.max(0,p.life);g.fillStyle=p.color;
        g.beginPath();g.arc(W*0.5+p.x*W*0.42,p.y*H,p.s,0,6.283);g.fill();g.globalAlpha=1;});
      floats.forEach(function(f){g.globalAlpha=Math.max(0,f.life);g.fillStyle=f.color;
        g.font="900 18px Inter,system-ui,sans-serif";g.textAlign="center";
        g.fillText(f.text,W*0.5+f.x*W*0.40,f.y*H);g.globalAlpha=1;});

      /* HUD */
      if(state==="RUN"||state==="BOSS"){
        var x=12;
        x+=pill(x,10,"🛡️ "+L.troops+" "+squad,squad<=0?"#f87171":"#22d3ee")+8;
        x+=pill(x,10,"🔥 "+L.ammo+" "+fmt(ammo()),ammo()<=0?"#f87171":"#f59e0b")+8;
        x+=pill(x,10,"ATK "+(Math.round(atk*10)/10),atk<0?"#f87171":"#fbbf24")+8;
        x+=pill(x,10,"🚪 "+gatesCleared+" / "+plan.totalGates,"#e879f9")+8;
        pill(x,10,"🧠 "+optHits+"/"+(optHits+wrongHits)+"  💠 "+shields,"#34d399");
        var e=ELEMENTS[hero.id];
        pill(W-150,10,e.icon+" "+e.name[lang],e.color);
        if(banner){
          g.font="900 17px Inter,system-ui,sans-serif";
          var bw2=Math.min(W-40,g.measureText(banner).width+36);
          g.fillStyle="rgba(8,14,36,.85)";rr(g,(W-bw2)/2,48,bw2,34,17);g.fill();
          g.strokeStyle="#fbbf24";g.lineWidth=1.5;g.stroke();
          g.fillStyle="#fde68a";g.textAlign="center";g.textBaseline="middle";
          g.fillText(banner,W/2,66);
        }
        var pw=Math.min(460,W-80),px=(W-pw)/2;
        g.fillStyle="rgba(2,6,23,.85)";rr(g,px,90,pw,10,5);g.fill();
        g.fillStyle="#22d3ee";rr(g,px,90,pw*Math.min(1,gatesCleared/plan.totalGates),10,5);g.fill();
        g.font="700 12px Inter,system-ui,sans-serif";g.fillStyle="#cbd5e1";g.textAlign="left";
        g.fillText((mode==="ENDLESS"?"∞ "+L.loop+" "+loopCount:L.stage+" "+level.id)+" · "+level.name[lang],px,114);
        g.textAlign="right";g.fillStyle="#fda4af";
        g.fillText(L.bossHp+": "+fmt(plan.bossMaxHp),px+pw,114);
        if(state==="BOSS"){
          var bw3=Math.min(560,W-80),bx=(W-bw3)/2;
          g.fillStyle="rgba(69,10,10,.85)";rr(g,bx,124,bw3,54,14);g.fill();
          g.strokeStyle="#f43f5e";g.lineWidth=1.5;g.stroke();
          g.fillStyle="#fda4af";g.font="900 14px Inter,system-ui,sans-serif";g.textAlign="left";
          g.fillText(ELEMENTS[level.bossElem].icon+" "+level.boss[lang],bx+14,144);
          g.textAlign="right";g.fillStyle="#fff";
          g.fillText(fmt(Math.max(0,bossHp))+" / "+fmt(plan.bossMaxHp),bx+bw3-14,144);
          g.fillStyle="rgba(2,6,23,.9)";rr(g,bx+14,154,bw3-28,12,6);g.fill();
          g.fillStyle="#f43f5e";rr(g,bx+14,154,(bw3-28)*Math.max(0,bossHp/plan.bossMaxHp),12,6);g.fill();
          g.font="800 12px Inter,system-ui,sans-serif";g.textAlign="center";
          g.fillStyle=ammoPool+bossHp>0&&ammoAtBoss>=plan.bossMaxHp?"#6ee7b7":"#fda4af";
          g.fillText("🔥 "+L.ammoLeft+": "+fmt(ammoPool)+" · "+
            (ammoAtBoss>=plan.bossMaxHp?L.enough:L.notEnough),W/2,192);
        }
      }
      g.restore();
    }

    ctx.onPointer(function(p){
      if(state!=="RUN"&&state!=="BOSS")return;
      if(p.type==="down"||p.type==="move")
        targetX=Math.max(-0.76,Math.min(0.76,((p.x/W)-0.5)*2.1));
    });
    ctx.touchButtons([
      {id:"left",label:"◀",key:"left",aria:"◀"},
      {id:"right",label:"▶",key:"right",aria:"▶"}
    ]);
    ctx.loop(function(dt){update(dt);render();});
    return{
      start:function(){render();showMenu();},
      destroy:function(){gates=[];bullets=[];parts=[];floats=[];}
    };
  }
};
/* exposed for tests */
window.CE_COSMIC_ARMY={simApply:simApply,generateStagePlan:generateStagePlan,
  ELEMENTS:ELEMENTS,HEROES:HEROES,LEVELS:LEVELS,STR:STR};
})();
