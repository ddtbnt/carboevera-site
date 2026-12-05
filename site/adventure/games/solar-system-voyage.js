/* CarboEvera — Solar System Voyage. Distances, periods and capture are game-scaled. */
(function () {
"use strict";

var W=900, H=570, CX=W/2, CY=H/2, STEP=1/120, LIMIT=7;
var BODIES={
  sun:{r:16,color:"#ffd166"},
  mercury:{orbit:45,period:11,phase:3.5,r:4,color:"#c4b7ae"},
  venus:{orbit:71,period:16,phase:5,r:6,color:"#f8be8e"},
  earth:{orbit:104,period:21,phase:4.5,r:7,color:"#62c7ff"},
  moon:{orbit:22,period:7,phase:1,parent:"earth",r:4,color:"#d6dbef"},
  mars:{orbit:144,period:27,phase:4,r:6,color:"#ed8c65"},
  vesta:{orbit:177,period:32,phase:0.5,r:4,color:"#d4b3a9"},
  jupiter:{orbit:221,period:41,phase:0.1,r:12,color:"#f1b494"},
  europa:{orbit:25,period:8,phase:2,parent:"jupiter",r:4,color:"#f1e5bf"},
  saturn:{orbit:280,period:51,phase:5.55,r:10,color:"#f7d697"},
  titan:{orbit:28,period:9,phase:1,parent:"saturn",r:5,color:"#dfab69"},
  uranus:{orbit:329,period:64,phase:2.7,r:8,color:"#8edce1"},
  neptune:{orbit:385,period:78,phase:0.2,r:8,color:"#7fa9ff"}
};
// Additional moons are shown for exploration. Only the mission bodies affect flights.
var FLIGHT_BODIES=Object.keys(BODIES);
Object.assign(BODIES,{
  phobos:{parent:"mars",orbit:16,period:3.8,phase:0.2,r:2,color:"#dbc4b3"},
  deimos:{parent:"mars",orbit:24,period:6.5,phase:2.7,r:2,color:"#cfb7a1"},
  io:{parent:"jupiter",orbit:18,period:5,phase:2.4,r:3,color:"#ffe2a2"},
  ganymede:{parent:"jupiter",orbit:34,period:11,phase:0.9,r:3,color:"#d7c5ab"},
  callisto:{parent:"jupiter",orbit:43,period:15,phase:4.2,r:3,color:"#bfa988"},
  enceladus:{parent:"saturn",orbit:19,period:6,phase:3.1,r:3,color:"#ecf3ff"},
  rhea:{parent:"saturn",orbit:36,period:12,phase:5.2,r:3,color:"#e8ddcb"},
  titania:{parent:"uranus",orbit:20,period:10,phase:2.6,r:3,color:"#c7d8e1"},
  oberon:{parent:"uranus",orbit:29,period:14,phase:4.2,r:3,color:"#b9c3cf"},
  triton:{parent:"neptune",orbit:19,period:-10,phase:2.5,r:3,color:"#cddded"}
});
var PLANETS=["mercury","venus","earth","mars","jupiter","saturn","uranus","neptune"];
var MOON_NAMES={phobos:"Phobos",deimos:"Deimos",io:"Io",ganymede:"Ganymede",callisto:"Callisto",enceladus:"Enceladus",rhea:"Rhea",titania:"Titania",oberon:"Oberon",triton:"Triton"};
var ROUTE=["saturn","titan","jupiter","europa","vesta","mars","moon","venus","mercury","uranus","neptune","earth"];
var DICTIONARY={
  en:{
    sun:"Sun",mercury:"Mercury",venus:"Venus",earth:"Earth",moon:"Moon",mars:"Mars",vesta:"Vesta",jupiter:"Jupiter",europa:"Europa",saturn:"Saturn",titan:"Titan",uranus:"Uranus",neptune:"Neptune",
    leg:"Trip",angle:"Angle",power:"Power",launch:"Launch",preview:"Aim at the destination’s future position. The dotted line predicts your flight.",
    direct:"Direct arrival +100",assisted:"Gravity capture +55",missed:"The probe flew too far from its destination.",crashed:"The probe hit an object on the way.",
    next:"Next destination",stop:"End voyage",visited:"Trips completed",guide:"Suggest an aim",noGuide:"No clear trajectory from here. Let the planets move briefly and try again.",orbit:"The probe enters orbit. Saturn and the other giant planets have no solid surface.",
    model:"Simplified model. Orbits, times, gravity and automatic capture are scaled for play."
  },
  vi:{
    sun:"Mặt Trời",mercury:"Sao Thủy",venus:"Sao Kim",earth:"Trái Đất",moon:"Mặt Trăng",mars:"Sao Hỏa",vesta:"Tiểu hành tinh Vesta",jupiter:"Sao Mộc",europa:"Europa",saturn:"Sao Thổ",titan:"Titan",uranus:"Sao Thiên Vương",neptune:"Sao Hải Vương",
    leg:"Chuyến",angle:"Góc phóng",power:"Lực phóng",launch:"Phóng tàu",preview:"Ngắm vào vị trí tương lai của đích. Đường chấm dự đoán đường bay.",
    direct:"Vào đích trực tiếp +100",assisted:"Được trọng lực kéo vào +55",missed:"Tàu đã bay quá xa đích.",crashed:"Tàu va vào một thiên thể trên đường bay.",
    next:"Đến đích tiếp theo",stop:"Kết thúc hành trình",visited:"Số chuyến hoàn thành",guide:"Gợi ý góc và lực",noGuide:"Chưa tìm thấy đường bay thuận lợi. Hãy chờ các thiên thể dịch chuyển rồi thử lại.",orbit:"Tàu vào quỹ đạo. Sao Thổ và các hành tinh khổng lồ khác không có bề mặt rắn để đáp.",
    model:"Mô hình giản lược. Quỹ đạo, thời gian, lực hấp dẫn và cơ chế tự bắt vào quỹ đạo được điều chỉnh cho trò chơi."
  },
  fr:{
    sun:"Soleil",mercury:"Mercure",venus:"Vénus",earth:"Terre",moon:"Lune",mars:"Mars",vesta:"Astéroïde Vesta",jupiter:"Jupiter",europa:"Europe",saturn:"Saturne",titan:"Titan",uranus:"Uranus",neptune:"Neptune",
    leg:"Étape",angle:"Angle de tir",power:"Puissance",launch:"Lancer la sonde",preview:"Vise la position future de la cible. Les pointillés indiquent la trajectoire prévue.",
    direct:"Arrivée directe +100",assisted:"Capture gravitationnelle +55",missed:"La sonde est passée trop loin de sa destination.",crashed:"La sonde a heurté un astre en chemin.",
    next:"Destination suivante",stop:"Terminer le voyage",visited:"Étapes terminées",guide:"Aide à la visée",noGuide:"Aucune trajectoire dégagée pour le moment. Attends que les astres se déplacent, puis réessaie.",orbit:"La sonde se met en orbite. Saturne et les autres planètes géantes n’ont pas de surface solide.",
    model:"Modèle simplifié. Les orbites, le temps, la gravité et la capture automatique sont adaptés au jeu."
  }
};
var IDS=Object.keys(BODIES);
var FACTS={
  en:{
    explore:"Explore a world", moons:"Selected moons", noMoons:"No natural moons", parent:"Orbits",
    mercury:"The smallest planet, and closest to the Sun.",venus:"The hottest planet. Its thick atmosphere traps heat.",earth:"A rocky world with oceans of liquid water.",mars:"Iron-rich dust gives Mars its rusty colour.",
    jupiter:"The largest planet, a gas giant with a long-lived storm.",saturn:"A gas giant with bright rings made mainly of ice and rock.",uranus:"An ice giant that rotates on its side.",neptune:"The outermost planet, an ice giant with very fast winds.",
    sun:"The star at the centre of the Solar System.",vesta:"A rocky asteroid in the main belt between Mars and Jupiter.",moon:"Earth’s natural satellite.",europa:"An icy moon of Jupiter with a subsurface ocean.",titan:"Saturn’s largest moon. It has a thick atmosphere.",
    onward:"Next",completed:"Trip {n} completed",flightHint:"Tap an object to learn about it. Tap empty space to set the launch angle."
  },
  vi:{
    explore:"Khám phá thiên thể",moons:"Vệ tinh tiêu biểu",noMoons:"Không có vệ tinh tự nhiên",parent:"Quay quanh",
    mercury:"Hành tinh nhỏ nhất và gần Mặt Trời nhất.",venus:"Hành tinh nóng nhất. Khí quyển dày giữ nhiệt.",earth:"Hành tinh đá với những đại dương nước lỏng.",mars:"Bụi giàu sắt tạo nên màu đỏ gỉ đặc trưng.",
    jupiter:"Hành tinh lớn nhất, một hành tinh khí khổng lồ có cơn bão tồn tại lâu năm.",saturn:"Hành tinh khí khổng lồ có vành đai sáng gồm chủ yếu băng và đá.",uranus:"Hành tinh băng khổng lồ quay gần như nằm nghiêng.",neptune:"Hành tinh xa Mặt Trời nhất, với những luồng gió rất mạnh.",
    sun:"Ngôi sao ở trung tâm Hệ Mặt Trời.",vesta:"Tiểu hành tinh đá trong vành đai chính giữa Sao Hỏa và Sao Mộc.",moon:"Vệ tinh tự nhiên của Trái Đất.",europa:"Vệ tinh băng của Sao Mộc có đại dương dưới lớp băng.",titan:"Vệ tinh lớn nhất của Sao Thổ, có khí quyển dày.",
    onward:"Tiếp theo",completed:"Hoàn thành chuyến {n}",flightHint:"Chạm vào thiên thể để xem thông tin. Chạm khoảng trống để chỉnh góc phóng."
  },
  fr:{
    explore:"Explorer un astre",moons:"Quelques lunes",noMoons:"Aucun satellite naturel",parent:"Orbite autour de",
    mercury:"La plus petite planète et la plus proche du Soleil.",venus:"La planète la plus chaude. Son atmosphère épaisse retient la chaleur.",earth:"Une planète rocheuse avec des océans d’eau liquide.",mars:"Des poussières riches en fer lui donnent sa couleur rouille.",
    jupiter:"La plus grande planète, une géante gazeuse où souffle une tempête durable.",saturn:"Une géante gazeuse entourée de brillants anneaux de glace et de roche.",uranus:"Une géante de glace qui tourne presque couchée.",neptune:"La planète la plus éloignée du Soleil, balayée par des vents violents.",
    sun:"L’étoile au centre du Système solaire.",vesta:"Un astéroïde rocheux dans la ceinture principale entre Mars et Jupiter.",moon:"Le satellite naturel de la Terre.",europa:"Une lune glacée de Jupiter dotée d’un océan sous sa surface.",titan:"La plus grande lune de Saturne. Son atmosphère est épaisse.",
    onward:"Prochaine étape",completed:"Étape {n} terminée",flightHint:"Touche un astre pour le découvrir ou le fond de carte pour régler l’angle."
  }
};

function position(id,time) {
  var body=BODIES[id];
  if(!body.orbit) return {x:CX,y:CY};
  var center=body.parent?position(body.parent,time):{x:CX,y:CY};
  var theta=body.phase+time*Math.PI*2/body.period;
  return {x:center.x+Math.cos(theta)*body.orbit,y:center.y+Math.sin(theta)*body.orbit*0.65};
}
function gap(a,b){return Math.hypot(a.x-b.x,a.y-b.y);}
function createProbe(from,to,time,angle,power){
  var origin=position(from,time);
  var rad=angle*Math.PI/180, speed=85+power*3.6;
  return {x:origin.x,y:origin.y,vx:Math.cos(rad)*speed,vy:Math.sin(rad)*speed,near:gap(origin,position(to,time)), approaching:false};
}
function advance(probe,from,to,time){
  var end=position(to,time+STEP);
  var target=BODIES[to];
  var attract=[to,"sun","jupiter","saturn"];
  for(var i=0;i<attract.length;i++){
    var id=attract[i];
    if(id===from||attract.indexOf(id)!==i)continue;
    var point=position(id,time);
    var dx=point.x-probe.x,dy=point.y-probe.y;
    var squared=dx*dx+dy*dy+220;
    var strength=(id===to?51000:21000)/(squared*Math.sqrt(squared));
    probe.vx+=dx*strength*STEP;
    probe.vy+=dy*strength*STEP;
  }
  probe.x+=probe.vx*STEP;probe.y+=probe.vy*STEP;
  var distance=gap(probe,end);
  var direct=target.r+5, capture=target.r+27;
  if(distance<=direct)return "direct";
  if(distance>probe.near&&probe.approaching&&probe.near<=capture)return "assisted";
  probe.approaching=distance<probe.near;
  probe.near=distance;
  for(var j=0;j<FLIGHT_BODIES.length;j++){
    var obstacle=FLIGHT_BODIES[j];
    if(obstacle===to||obstacle===from)continue;
    if(gap(probe,position(obstacle,time+STEP))<BODIES[obstacle].r+2)return "crashed";
  }
  if(probe.x<-23||probe.x>W+23||probe.y<-23||probe.y>H+23)return "missed";
  return null;
}
function forecast(from,to,time,angle,power,points){
  var probe=createProbe(from,to,time,angle,power);
  for(var i=0;i<LIMIT/STEP;i++){
    var result=advance(probe,from,to,time+i*STEP);
    if(points&&i%10===0)points.push({x:probe.x,y:probe.y});
    if(result)return result;
  }
  return "missed";
}
function suggestedAim(from,to,time){
  var origin=position(from,time), best=null;
  for(var power=55;power<=100;power+=15){
    var travel=1;
    for(var i=0;i<7;i++)travel=gap(origin,position(to,time+travel))/(85+power*3.6);
    var end=position(to,time+travel);
    var direction=Math.atan2(end.y-origin.y,end.x-origin.x)*180/Math.PI;
    for(var offset=0;offset<=45;offset+=3){
      for(var sign=-1;sign<=1;sign+=2){
        if(!offset&&sign===1)continue;
        var angle=Math.round(direction+offset*sign);
        angle=((angle+540)%360)-180;
        var result=forecast(from,to,time,angle,power);
        if(result==="direct")return {angle:angle,power:power};
        if(result==="assisted"&&!best)best={angle:angle,power:power};
      }
    }
  }
  return best;
}

window.CE_GAME={
  size:{w:W,h:H},
  strings:DICTIONARY,
  rules:{
    en:"<p>Start from Earth and visit Saturn first. Each arrival automatically opens the next moving destination, from planets and moons to the asteroid Vesta.</p><p>Aim and launch. An arrival in the inner ring scores 100 points. A close pass can trigger gravity capture for 55. Fly too far or hit an obstacle and the voyage ends.</p><p>"+DICTIONARY.en.model+"</p><p><a href='https://science.nasa.gov/solar-system/moons/'>Explore the moons with NASA</a></p>",
    vi:"<p>Xuất phát từ Trái Đất, đến Sao Thổ trước. Mỗi lần đến nơi, trò chơi tự chuyển sang chặng tiếp theo, gồm hành tinh, vệ tinh và tiểu hành tinh Vesta.</p><p>Chỉnh góc và lực rồi phóng tàu. Vào vòng trong được 100 điểm. Bay sượt đủ gần có thể được kéo vào và nhận 55 điểm. Tàu bay quá xa hoặc va chạm thì hành trình kết thúc.</p><p>"+DICTIONARY.vi.model+"</p><p><a href='https://science.nasa.gov/solar-system/moons/'>Tìm hiểu các vệ tinh cùng NASA</a></p>",
    fr:"<p>Pars de la Terre pour rejoindre Saturne. Chaque arrivée ouvre automatiquement une nouvelle étape vers une planète, une lune ou l’astéroïde Vesta.</p><p>Règle l’angle et la puissance, puis lance la sonde. L’anneau intérieur rapporte 100 points. Un passage assez proche peut déclencher une capture à 55 points. Une collision ou une sortie de la zone met fin au voyage.</p><p>"+DICTIONARY.fr.model+"</p><p><a href='https://science.nasa.gov/solar-system/moons/'>Découvrir les lunes avec la NASA</a></p>"
  },
  create:function(ctx){
    var g=ctx.g, t=ctx.t, from="earth", to=ROUTE[0], visited=0;
    var time=0, accumulator=0, elapsed=0, angle=0, power=75, probe=null, state="aim";
    var trail=[], preview=[], lastPreview=-Infinity, forecastResult, resultTimer=0;
    var angleInput,powerInput,launchButton,guideButton,nextButton,stopButton,status;
    var facts=FACTS[ctx.lang]||FACTS.en, tooltip, infoSelect, infoText, inspected=null, labelHits=[];
    var arrivalMessage="";

    function name(id){return MOON_NAMES[id]||t(id);}
    function bodyInfo(id){
      var body=BODIES[id];
      var moons=IDS.filter(function(moon){return BODIES[moon].parent===id;});
      var detail=facts[id]||"";
      if(body.parent)return [name(id),detail,[facts.parent,name(body.parent)].join(" ")].filter(Boolean).join(" · ");
      if(PLANETS.includes(id))return [name(id),detail,moons.length?facts.moons+" — "+moons.map(name).join(", "):facts.noMoons].join(" · ");
      return name(id)+" · "+detail;
    }
    function showInfo(id,onMap){
      if(!onMap&&id){
        infoText.hidden=false;
        infoText.textContent=bodyInfo(id);
      }
      if(onMap&&id!==inspected){
        inspected=id;
        tooltip.hidden=!id;
        tooltip.textContent=id?bodyInfo(id):"";
      }
    }
    function pickBody(x,y){
      var nearest=null, best=Infinity;
      IDS.forEach(function(id){
        var pos=position(id,time), distance=Math.hypot(x-pos.x,y-pos.y);
        if(distance<=BODIES[id].r+10&&distance<best){nearest=id;best=distance;}
      });
      if(nearest)return nearest;
      var label=labelHits.find(function(rect){return x>=rect.x&&x<=rect.x+rect.w&&y>=rect.y&&y<=rect.y+rect.h;});
      return label?label.id:null;
    }
    function closeInfo(){showInfo(null,true);}

    function button(row,key,action){
      var control=document.createElement("button");
      control.type="button";control.textContent=t(key);
      control.addEventListener("click",action);
      control.addEventListener("keydown",function(event){if(event.code==="Space")event.stopPropagation();});
      row.appendChild(control);
      return control;
    }
    function slider(row,key,min,max,value,onChange){
      var label=document.createElement("label");
      label.textContent=t(key)+" ";
      var input=document.createElement("input");
      input.type="range";input.min=min;input.max=max;input.value=value;
      input.addEventListener("input",function(){onChange(Number(input.value));lastPreview=-Infinity;});
      input.addEventListener("keydown",function(event){if(event.code.startsWith("Arrow"))event.stopPropagation();});
      label.appendChild(input);row.appendChild(label);
      return input;
    }
    function sync(){
      angleInput.value=angle;powerInput.value=power;
      var aiming=state==="aim";
      launchButton.disabled=guideButton.disabled=angleInput.disabled=powerInput.disabled=!aiming;
      nextButton.hidden=state!=="arrived";
      stopButton.hidden=!visited||state==="flying"||state==="capture";
      ctx.setLevel(t("leg")+" "+(visited+(state==="arrived"?0:1))+" · "+t(from)+" → "+t(to)+" · "+t("visited")+": "+visited);
    }
    function guide(){
      if(state!=="aim"||ctx.paused())return;
      var aim=suggestedAim(from,to,time);
      if(aim){angle=aim.angle;power=aim.power;lastPreview=-Infinity;sync();status.textContent=t("preview");}
      else status.textContent=t("noGuide");
    }
    function aimAt(x,y){
      var origin=position(from,time);
      angle=Math.round(Math.atan2(y-origin.y,x-origin.x)*180/Math.PI);
      lastPreview=-Infinity;sync();
    }
    function launch(){
      if(state!=="aim"||ctx.paused())return;
      probe=createProbe(from,to,time,angle,power);elapsed=0;trail=[];state="flying";
      status.textContent=t(from)+" → "+t(to);sync();ctx.sound("shoot");
    }
    function finish(reason){
      if(state==="ended")return;
      state="ended";
      ctx.end(ctx.getScore(),{
        won:!reason&&visited>0,stars:visited>=12?3:visited>=5?2:visited?1:0,
        cause:reason?{title:t(reason)}:null,
        stats:[{label:t("visited"),value:visited}]
      });
    }
    function next(){
      if(state!=="arrived"||ctx.paused())return;
      from=to;to=ROUTE[visited%ROUTE.length];
      state="aim";probe=null;trail=[];preview=[];forecastResult=null;elapsed=0;power=75;
      closeInfo();
      var target=position(to,time);
      status.textContent=arrivalMessage+" · "+facts.onward+" — "+t("leg")+" "+(visited+1)+": "+t(to);
      aimAt(target.x,target.y);
    }
    function arrive(result){
      visited++;
      ctx.addScore(result==="direct"?100:55);
      ctx.sound("pickup");
      var message=facts.completed.replace("{n}",visited)+" · "+t(to)+" · "+t(result);
      if(["jupiter","saturn","uranus","neptune"].includes(to))message+=". "+t("orbit");
      arrivalMessage=message;
      status.textContent=message;
      state="arrived";resultTimer=1.6;sync();
    }
    function tick(){
      if(state==="flying"){
        var result=advance(probe,from,to,time);
        elapsed+=STEP;
        if(result==="direct")arrive(result);
        else if(result==="assisted"){state="capture";resultTimer=0.45;}
        else if(result||elapsed>=LIMIT)finish(result||"missed");
      }else if(state==="capture"){
        resultTimer-=STEP;
        var destination=position(to,time+STEP);
        probe.x+=(destination.x-probe.x)*0.10;
        probe.y+=(destination.y-probe.y)*0.10;
        if(resultTimer<=0)arrive("assisted");
      }else if(state==="arrived"){
        resultTimer-=STEP;
        if(resultTimer<=0)next();
      }
      time+=STEP;
    }
    function circle(x,y,r){
      g.beginPath();g.arc(x,y,r,0,Math.PI*2);
    }
    function draw(){
      g.fillStyle="#0b1026";g.fillRect(0,0,W,H);
      g.fillStyle="#a2aed0";
      for(var i=0;i<95;i++)g.fillRect((i*239)%W,(i*113)%H,1,1);
      IDS.forEach(function(id){
        var body=BODIES[id];
        if(!body.orbit||body.parent&&id!==to&&id!==from&&id!==inspected&&body.parent!==inspected)return;
        var center=body.parent?position(body.parent,time):{x:CX,y:CY};
        g.beginPath();g.ellipse(center.x,center.y,body.orbit,body.orbit*0.65,0,0,Math.PI*2);
        g.strokeStyle=id===to?"#b59558":"#323e61";g.lineWidth=1;g.stroke();
      });
      var target=position(to,time);
      g.strokeStyle="#ffd166";g.lineWidth=2;circle(target.x,target.y,BODIES[to].r+5);g.stroke();
      g.setLineDash([5,5]);circle(target.x,target.y,BODIES[to].r+27);g.stroke();g.setLineDash([]);
      var line=state==="aim"?preview:trail;
      g.fillStyle=state==="aim"&&forecastResult==="direct"?"#9beac5":"#d3e5ff";
      line.forEach(function(point){circle(point.x,point.y,2);g.fill();});
      labelHits=[];
      IDS.forEach(function(id){
        var body=BODIES[id], at=position(id,time);
        g.fillStyle=body.color;circle(at.x,at.y,body.parent?body.r:Math.max(body.r,7));g.fill();
        if(id==="saturn"){
          g.beginPath();g.ellipse(at.x,at.y,16,5,-0.35,0,Math.PI*2);
          g.strokeStyle=body.color;g.lineWidth=1.5;g.stroke();
        }
        if(id!==to&&id!==from)return;
        g.font=(id===to||id===inspected?"bold 22px":"600 19px")+" system-ui";
        var label=name(id), width=Math.ceil(g.measureText(label).width)+14;
        var x=Math.max(3,Math.min(W-width-3,at.x-width/2));
        var y=Math.max(3,at.y-body.r-32);
        for(var attempt=0;attempt<8;attempt++){
          if(!labelHits.some(function(rect){return x<rect.x+rect.w&&x+width>rect.x&&y<rect.y+rect.h&&y+25>rect.y;}))break;
          y=Math.min(H-26,y+26);
        }
        labelHits.push({id:id,x:x,y:y,w:width,h:25});
        g.fillStyle="#101936";g.fillRect(x,y,width,25);
        g.fillStyle=id===to?"#ffde89":"#f1f5ff";g.textAlign="left";
        g.fillText(label,x+7,y+19);
      });
      var ship=state==="arrived"?target:probe||position(from,time);
      g.fillStyle="#fff";circle(ship.x,ship.y,4);g.fill();
    }

    ctx.onKey(function(event){
      if(!event.down||state!=="aim")return;
      if(event.key==="action"){launch();return;}
      if(event.key==="up"||event.key==="down")angle=Math.max(-180,Math.min(180,angle+(event.key==="up"?-3:3)));
      else if(event.key==="left"||event.key==="right")power=Math.max(5,Math.min(100,power+(event.key==="left"?-5:5)));
      else return;
      lastPreview=-Infinity;sync();
    });
    ctx.onPointer(function(event){
      if(ctx.paused()||state==="ended")return;
      var id=pickBody(event.x,event.y);
      if(event.type==="move"||event.type==="down")showInfo(id,true);
      if(!id&&event.type==="down"&&state==="aim")aimAt(event.x,event.y);
    });

    return {
      start:function(){
        var row=document.createElement("div");
        row.style.cssText="display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:.5rem";
        angleInput=slider(row,"angle",-180,180,angle,function(value){angle=value;});
        powerInput=slider(row,"power",5,100,power,function(value){power=value;});
        launchButton=button(row,"launch",launch);guideButton=button(row,"guide",guide);
        nextButton=button(row,"next",next);stopButton=button(row,"stop",function(){if(visited&&(state==="arrived"||state==="aim")&&!ctx.paused())finish();});
        status=document.createElement("p");status.setAttribute("role","status");
        status.style.cssText="text-align:center;margin:.4rem 0";
        var panel=document.createElement("div");
        panel.style.cssText="text-align:center;margin:.35rem 0";
        var label=document.createElement("label");
        label.textContent=facts.explore+" ";
        infoSelect=document.createElement("select");
        var placeholder=document.createElement("option");
        placeholder.value="";placeholder.textContent="—";
        infoSelect.appendChild(placeholder);
        ["sun"].concat(PLANETS,IDS.filter(function(id){return BODIES[id].parent||id==="vesta";})).forEach(function(id){
          var option=document.createElement("option");option.value=id;option.textContent=name(id);infoSelect.appendChild(option);
        });
        infoSelect.addEventListener("change",function(){if(infoSelect.value)showInfo(infoSelect.value,false);else infoText.hidden=true;});
        infoSelect.addEventListener("keydown",function(event){
          if(["ArrowUp","ArrowDown","ArrowLeft","ArrowRight","Space"].includes(event.code))event.stopPropagation();
        });
        label.appendChild(infoSelect);panel.appendChild(label);
        infoText=document.createElement("p");infoText.hidden=true;infoText.style.margin=".25rem 0";panel.appendChild(infoText);
        ctx.dom.replaceChildren(row,status,panel);
        tooltip=document.createElement("div");
        tooltip.hidden=true;
        tooltip.setAttribute("aria-hidden","true");
        tooltip.style.cssText="position:absolute;z-index:4;bottom:8px;left:8px;right:8px;max-width:32rem;background:#111a34;color:#f4f7ff;border:1px solid #7a8bb8;border-radius:8px;padding:.5rem .65rem;pointer-events:none;font-size:clamp(.75rem,2vw,1rem);line-height:1.35";
        ctx.canvas.parentElement.appendChild(tooltip);
        ctx.canvas.addEventListener("pointerleave",closeInfo);
        status.textContent=t("preview")+" "+facts.flightHint;
        var target=position(to,time);aimAt(target.x,target.y);
        ctx.loop(function(dt){
          if(state==="ended")return;
          accumulator+=dt;
          while(accumulator>=STEP&&state!=="ended"){tick();accumulator-=STEP;}
          if(state==="aim"&&time-lastPreview>=0.09){
            preview=[];forecastResult=forecast(from,to,time,angle,power,preview);lastPreview=time;
          }
          if((state==="flying"||state==="capture")&&probe){trail.push({x:probe.x,y:probe.y});if(trail.length>120)trail.shift();}
          draw();
        });
      },
      destroy:function(){
        ctx.canvas.removeEventListener("pointerleave",closeInfo);
        if(tooltip)tooltip.remove();
      }
    };
  }
};
})();
