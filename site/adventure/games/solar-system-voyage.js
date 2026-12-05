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
var ROUTE=["saturn","titan","jupiter","europa","vesta","mars","moon","venus","mercury","uranus","neptune","earth"];
var DICTIONARY={
  en:{
    sun:"Sun",mercury:"Mercury",venus:"Venus",earth:"Earth",moon:"Moon",mars:"Mars",vesta:"Vesta",jupiter:"Jupiter",europa:"Europa",saturn:"Saturn",titan:"Titan",uranus:"Uranus",neptune:"Neptune",
    leg:"Leg",angle:"Angle",power:"Power",launch:"Launch",preview:"Aim at the destination’s future position. Use the sliders or tap the map. The dotted line predicts your flight.",
    direct:"Direct arrival +100",assisted:"Gravity capture +55",missed:"The probe flew too far from its destination.",crashed:"The probe hit an object on the way.",
    next:"Next destination",stop:"End voyage",visited:"Destinations reached",guide:"Suggest an aim",noGuide:"No clear trajectory from here. Let the planets move briefly and try again.",orbit:"The probe enters orbit. Saturn and the other giant planets have no solid surface.",
    model:"Simplified model. Orbits, times, gravity and automatic capture are scaled for play."
  },
  vi:{
    sun:"Mặt Trời",mercury:"Sao Thủy",venus:"Sao Kim",earth:"Trái Đất",moon:"Mặt Trăng",mars:"Sao Hỏa",vesta:"Tiểu hành tinh Vesta",jupiter:"Sao Mộc",europa:"Europa",saturn:"Sao Thổ",titan:"Titan",uranus:"Sao Thiên Vương",neptune:"Sao Hải Vương",
    leg:"Chặng",angle:"Góc phóng",power:"Lực phóng",launch:"Phóng tàu",preview:"Ngắm vào vị trí tương lai của đích. Kéo thanh chỉnh hoặc chạm bản đồ để đổi góc. Đường chấm dự đoán đường bay.",
    direct:"Vào đích trực tiếp +100",assisted:"Được trọng lực kéo vào +55",missed:"Tàu đã bay quá xa đích.",crashed:"Tàu va vào một thiên thể trên đường bay.",
    next:"Đến đích tiếp theo",stop:"Kết thúc hành trình",visited:"Đích đã tới",guide:"Gợi ý góc và lực",noGuide:"Chưa tìm thấy đường bay thuận lợi. Hãy chờ các thiên thể dịch chuyển rồi thử lại.",orbit:"Tàu vào quỹ đạo. Sao Thổ và các hành tinh khổng lồ khác không có bề mặt rắn để đáp.",
    model:"Mô hình giản lược. Quỹ đạo, thời gian, lực hấp dẫn và cơ chế tự bắt vào quỹ đạo được điều chỉnh cho trò chơi."
  },
  fr:{
    sun:"Soleil",mercury:"Mercure",venus:"Vénus",earth:"Terre",moon:"Lune",mars:"Mars",vesta:"Astéroïde Vesta",jupiter:"Jupiter",europa:"Europe",saturn:"Saturne",titan:"Titan",uranus:"Uranus",neptune:"Neptune",
    leg:"Étape",angle:"Angle de tir",power:"Puissance",launch:"Lancer la sonde",preview:"Vise la position future de la cible. Utilise les curseurs ou touche la carte. Les pointillés indiquent la trajectoire prévue.",
    direct:"Arrivée directe +100",assisted:"Capture gravitationnelle +55",missed:"La sonde est passée trop loin de sa destination.",crashed:"La sonde a heurté un astre en chemin.",
    next:"Destination suivante",stop:"Terminer le voyage",visited:"Destinations atteintes",guide:"Aide à la visée",noGuide:"Aucune trajectoire dégagée pour le moment. Attends que les astres se déplacent, puis réessaie.",orbit:"La sonde se met en orbite. Saturne et les autres planètes géantes n’ont pas de surface solide.",
    model:"Modèle simplifié. Les orbites, le temps, la gravité et la capture automatique sont adaptés au jeu."
  }
};
var IDS=Object.keys(BODIES);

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
  for(var j=0;j<IDS.length;j++){
    var obstacle=IDS[j];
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
    en:"<p>Start from Earth and visit Saturn first. Each arrival unlocks the next moving destination, from planets and moons to the asteroid Vesta.</p><p>Aim and launch. An arrival in the inner ring scores 100 points. A close pass can trigger gravity capture for 55. Fly too far or hit an obstacle and the voyage ends.</p><p>"+DICTIONARY.en.model+"</p>",
    vi:"<p>Xuất phát từ Trái Đất, đến Sao Thổ trước. Mỗi lần đến nơi sẽ mở một điểm đến mới, gồm hành tinh, vệ tinh và tiểu hành tinh Vesta.</p><p>Chỉnh góc và lực rồi phóng tàu. Vào vòng trong được 100 điểm. Bay sượt đủ gần có thể được kéo vào và nhận 55 điểm. Tàu bay quá xa hoặc va chạm thì hành trình kết thúc.</p><p>"+DICTIONARY.vi.model+"</p>",
    fr:"<p>Pars de la Terre pour rejoindre Saturne. Chaque arrivée ouvre une nouvelle étape vers une planète, une lune ou l’astéroïde Vesta.</p><p>Règle l’angle et la puissance, puis lance la sonde. L’anneau intérieur rapporte 100 points. Un passage assez proche peut déclencher une capture à 55 points. Une collision ou une sortie de la zone met fin au voyage.</p><p>"+DICTIONARY.fr.model+"</p>"
  },
  create:function(ctx){
    var g=ctx.g, t=ctx.t, from="earth", to=ROUTE[0], visited=0;
    var time=0, accumulator=0, elapsed=0, angle=0, power=75, probe=null, state="aim";
    var trail=[], preview=[], lastPreview=-Infinity, forecastResult, resultTimer=0;
    var angleInput,powerInput,launchButton,guideButton,nextButton,stopButton,status;

    function button(row,key,action){
      var control=document.createElement("button");
      control.type="button";control.textContent=t(key);
      control.addEventListener("click",action);row.appendChild(control);
      return control;
    }
    function slider(row,key,min,max,value,onChange){
      var label=document.createElement("label");
      label.textContent=t(key)+" ";
      var input=document.createElement("input");
      input.type="range";input.min=min;input.max=max;input.value=value;
      input.addEventListener("input",function(){onChange(Number(input.value));lastPreview=-Infinity;});
      label.appendChild(input);row.appendChild(label);
      return input;
    }
    function sync(){
      angleInput.value=angle;powerInput.value=power;
      var aiming=state==="aim";
      launchButton.disabled=guideButton.disabled=angleInput.disabled=powerInput.disabled=!aiming;
      nextButton.hidden=state!=="arrived";
      stopButton.hidden=state!=="arrived";
      ctx.setLevel(t("leg")+" "+(visited+(state==="arrived"?0:1))+" · "+t(from)+" → "+t(to));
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
      from=to;to=ROUTE[visited%ROUTE.length];state="aim";probe=null;trail=[];
      var target=position(to,time);
      status.textContent=t("preview");aimAt(target.x,target.y);
    }
    function arrive(result){
      visited++;
      ctx.addScore(result==="direct"?100:55);
      ctx.sound("pickup");
      var message=t(to)+" · "+t(result);
      if(["jupiter","saturn","uranus","neptune"].includes(to))message+=". "+t("orbit");
      status.textContent=message;
      state="arrived";sync();nextButton.focus();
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
        if(!body.orbit||body.parent&&id!==to&&id!==from)return;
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
      IDS.forEach(function(id){
        var body=BODIES[id], at=position(id,time);
        g.fillStyle=body.color;circle(at.x,at.y,body.r);g.fill();
        if(id==="saturn"){
          g.beginPath();g.ellipse(at.x,at.y,16,5,-0.35,0,Math.PI*2);
          g.strokeStyle=body.color;g.lineWidth=1.5;g.stroke();
        }
        if(id!==to&&id!==from&&id!=="sun")return;
        g.fillStyle="#fff1c9";g.font="bold 19px system-ui";g.textAlign="center";
        g.fillText(t(id),Math.min(W-76,Math.max(76,at.x)),at.y-body.r-12);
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
    ctx.onPointer(function(event){if(state==="aim"&&event.type==="down")aimAt(event.x,event.y);});

    return {
      start:function(){
        var row=document.createElement("div");
        row.style.cssText="display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:.5rem";
        angleInput=slider(row,"angle",-180,180,angle,function(value){angle=value;});
        powerInput=slider(row,"power",5,100,power,function(value){power=value;});
        launchButton=button(row,"launch",launch);guideButton=button(row,"guide",guide);
        nextButton=button(row,"next",next);stopButton=button(row,"stop",function(){if(state==="arrived"&&!ctx.paused())finish();});
        status=document.createElement("p");status.setAttribute("role","status");
        status.style.cssText="text-align:center;margin:.4rem 0";
        ctx.dom.replaceChildren(row,status);
        status.textContent=t("preview");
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
      }
    };
  }
};
})();
