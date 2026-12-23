/* CarboEvera — Solar System Voyage. Distances, periods and capture are game-scaled. */
(function () {
"use strict";

/* voyage-catalog-encounters-v1 */
var VOYAGE_CATALOG={"labels":{"io":{"en":"Io","vi":"Io"},"europa":{"en":"Europa","vi":"Europa"},"titan":{"en":"Titan","vi":"Titan"}},"flybys":[{"id":"comet-3i-atlas","kind":"comet","name":{"en":"Comet 3I/ATLAS","vi":"Sao ch\u1ed5i 3I/ATLAS","fr":"3I/ATLAS"}},{"id":"jpl-1000036","kind":"comet","name":{"en":"1P/Halley","vi":"1P/Halley","fr":"1P/Halley"}},{"id":"jpl-1000025","kind":"comet","name":{"en":"2P/Encke","vi":"2P/Encke","fr":"2P/Encke"}},{"id":"rubin-2025-mn45","kind":"asteroid","name":{"en":"Asteroid 2025 MN45","vi":"Ti\u1ec3u h\u00e0nh tinh 2025 MN45","fr":"2025 MN45"}}],"copy":{"en":{"forecastHit":"Predicted collision with","wait":"Wait for it to pass or change your aim.","flybyNote":"The comet or asteroid is real; its path and timing here are fictional.","rules":"Some moons, including Jupiter\u2019s Io and Europa and Saturn\u2019s Titan, move with their planets and can cross the flight path. The destination moon is a target, not an obstacle. A named flyby may cross some later routes. Follow the forecast marker or wait for the crossing to clear. Its route and timing are fictional."},"vi":{"forecastHit":"D\u1ef1 b\u00e1o va ch\u1ea1m v\u1edbi","wait":"Ch\u1edd thi\u00ean th\u1ec3 \u0111i qua ho\u1eb7c \u0111\u1ed5i h\u01b0\u1edbng ng\u1eafm.","flybyNote":"\u0110\u00e2y l\u00e0 thi\u00ean th\u1ec3 th\u1eadt; \u0111\u01b0\u1eddng bay v\u00e0 th\u1eddi \u0111i\u1ec3m \u0111i qua \u0111\u01b0\u1ee3c d\u1ef1ng cho tr\u00f2 ch\u01a1i.","rules":"M\u1ed9t s\u1ed1 v\u1ec7 tinh, nh\u01b0 Io v\u00e0 Europa c\u1ee7a Sao M\u1ed9c hay Titan c\u1ee7a Sao Th\u1ed5, di chuy\u1ec3n c\u00f9ng h\u00e0nh tinh m\u1eb9 v\u00e0 c\u00f3 th\u1ec3 c\u1eaft \u0111\u01b0\u1eddng bay. V\u1ec7 tinh \u0111ang l\u00e0 \u0111\u00edch kh\u00f4ng t\u00ednh l\u00e0 v\u1eadt c\u1ea3n. \u1ede m\u1ed9t s\u1ed1 ch\u1eb7ng sau, sao ch\u1ed5i ho\u1eb7c ti\u1ec3u h\u00e0nh tinh c\u00f3 t\u00ean s\u1ebd bay ngang. Nh\u00ecn d\u1ea5u va ch\u1ea1m d\u1ef1 b\u00e1o ho\u1eb7c ch\u1edd \u0111\u01b0\u1eddng bay th\u00f4ng tho\u00e1ng. \u0110\u01b0\u1eddng bay v\u00e0 th\u1eddi \u0111i\u1ec3m \u0111i qua \u0111\u01b0\u1ee3c d\u1ef1ng cho tr\u00f2 ch\u01a1i."},"fr":{"forecastHit":"Collision pr\u00e9vue avec","wait":"Attends que l\u2019astre passe ou modifie ta vis\u00e9e.","flybyNote":"L\u2019astre est r\u00e9el, mais sa trajectoire et son passage sont fictifs.","rules":"Certaines lunes, dont Io et Europe autour de Jupiter et Titan autour de Saturne, se d\u00e9placent avec leur plan\u00e8te et peuvent couper la trajectoire. Une lune choisie pour cible ne compte pas comme obstacle. Une com\u00e8te ou un ast\u00e9ro\u00efde nomm\u00e9 peut traverser certaines \u00e9tapes suivantes. Suis le rep\u00e8re de collision ou attends que la voie se d\u00e9gage. La trajectoire et le passage sont fictifs."}}};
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
// Additional moons appear in the atlas; Io also participates in flight collisions.
var FLIGHT_BODIES=Object.keys(BODIES);
Object.assign(BODIES,{
  phobos:{parent:"mars",orbit:16,period:3.8,phase:0.2,r:2,color:"#dbc4b3"},
  deimos:{parent:"mars",orbit:24,period:6.5,phase:2.7,r:2,color:"#cfb7a1"},
  io:{parent:"jupiter",orbit:22,period:5,phase:2.4,r:3,color:"#ffe2a2"},
  ganymede:{parent:"jupiter",orbit:34,period:11,phase:0.9,r:3,color:"#d7c5ab"},
  callisto:{parent:"jupiter",orbit:43,period:15,phase:4.2,r:3,color:"#bfa988"},
  enceladus:{parent:"saturn",orbit:19,period:6,phase:3.1,r:3,color:"#ecf3ff"},
  rhea:{parent:"saturn",orbit:36,period:12,phase:5.2,r:3,color:"#e8ddcb"},
  titania:{parent:"uranus",orbit:20,period:10,phase:2.6,r:3,color:"#c7d8e1"},
  oberon:{parent:"uranus",orbit:29,period:14,phase:4.2,r:3,color:"#b9c3cf"},
  triton:{parent:"neptune",orbit:19,period:-10,phase:2.5,r:3,color:"#cddded"}
});
// Keep destination selection unchanged. Io is a moving obstacle, not a new forced route.
var MOON_OBSTACLES=["moon","io","europa","titan"];
var COLLISION_BODIES=FLIGHT_BODIES.concat(["io"]);
var PLANETS=["mercury","venus","earth","mars","jupiter","saturn","uranus","neptune"];
var MOON_NAMES={phobos:"Phobos",deimos:"Deimos",io:"Io",ganymede:"Ganymede",callisto:"Callisto",enceladus:"Enceladus",rhea:"Rhea",titania:"Titania",oberon:"Oberon",triton:"Triton"};
var BRIEF_SECONDS=10, AIM_ORBIT_RATE=0.2;

function aimDuration(rng){return (20+Math.floor(rng()*31))*60;}
function formatTime(seconds){return Math.floor(seconds/60)+":"+String(seconds%60).padStart(2,"0");}
var FLYBY={ warning:0, start:1.9, end:6.4, radius:9 };
var FIRST_DESTINATION="saturn";
var CAPTURE_MARGIN=13;
function launchSpeed(power){return (85+power*3.6)*0.8;}
var DICTIONARY={
  en:{
    sun:"Sun",mercury:"Mercury",venus:"Venus",earth:"Earth",moon:"Moon",mars:"Mars",vesta:"Vesta",jupiter:"Jupiter",europa:"Europa",saturn:"Saturn",titan:"Titan",uranus:"Uranus",neptune:"Neptune",
    leg:"Trip",angle:"Angle",power:"Power",launch:"Launch",preview:"Aim at the destination’s future position. The dotted line predicts your flight.",
    direct:"Direct arrival +100",assisted:"Gravity capture +55",missed:"The probe flew too far from its destination.",crashed:"The probe hit an object on the way.",
    next:"Next destination",stop:"End voyage",visited:"Trips completed",guide:"Suggest an aim",noGuide:"No clear trajectory from here. If an object is crossing, wait for it to pass.",orbit:"The probe enters orbit. Saturn and the other giant planets have no solid surface.",
    model:"Simplified model. Orbits, times, gravity and automatic capture are scaled for play."
  },
  vi:{
    sun:"Mặt Trời",mercury:"Sao Thủy",venus:"Sao Kim",earth:"Trái Đất",moon:"Mặt Trăng",mars:"Sao Hỏa",vesta:"Tiểu hành tinh Vesta",jupiter:"Sao Mộc",europa:"Europa",saturn:"Sao Thổ",titan:"Titan",uranus:"Sao Thiên Vương",neptune:"Sao Hải Vương",
    leg:"Chuyến",angle:"Góc phóng",power:"Lực phóng",launch:"Phóng tàu",preview:"Ngắm vào vị trí tương lai của đích. Đường chấm dự đoán đường bay.",
    direct:"Vào đích trực tiếp +100",assisted:"Được lực hấp dẫn kéo vào +55",missed:"Tàu đã bay quá xa đích.",crashed:"Tàu va vào một thiên thể trên đường bay.",
    next:"Đến đích tiếp theo",stop:"Kết thúc hành trình",visited:"Số chuyến hoàn thành",guide:"Gợi ý góc và lực",noGuide:"Chưa tìm thấy đường bay thuận lợi. Nếu có vật cản, hãy đợi nó đi qua.",orbit:"Tàu vào quỹ đạo. Sao Thổ và các hành tinh khổng lồ khác không có bề mặt rắn để đáp.",
    model:"Mô hình giản lược. Quỹ đạo, thời gian, lực hấp dẫn và cơ chế tự bắt vào quỹ đạo được điều chỉnh cho trò chơi."
  },
  fr:{
    sun:"Soleil",mercury:"Mercure",venus:"Vénus",earth:"Terre",moon:"Lune",mars:"Mars",vesta:"Astéroïde Vesta",jupiter:"Jupiter",europa:"Europe",saturn:"Saturne",titan:"Titan",uranus:"Uranus",neptune:"Neptune",
    leg:"Étape",angle:"Angle de tir",power:"Puissance",launch:"Lancer la sonde",preview:"Vise la position future de la cible. Les pointillés indiquent la trajectoire prévue.",
    direct:"Arrivée directe +100",assisted:"Capture gravitationnelle +55",missed:"La sonde est passée trop loin de sa destination.",crashed:"La sonde a heurté un astre en chemin.",
    next:"Destination suivante",stop:"Terminer le voyage",visited:"Étapes terminées",guide:"Aide à la visée",noGuide:"Aucune trajectoire dégagée pour le moment. Si un objet traverse la trajectoire, attends qu’il passe.",orbit:"La sonde se met en orbite. Saturne et les autres planètes géantes n’ont pas de surface solide.",
    model:"Modèle simplifié. Les orbites, le temps, la gravité et la capture automatique sont adaptés au jeu."
  }
};
var IDS=Object.keys(BODIES);
var FACTS={
  en:{
    stormWarning:"Comet shower ahead!",stormHit:"A comet shower destroyed the probe.",
    enter:"Play now", starts:"Starts in", aimFor:"Aim time", directFlight:"Aim at the moving destination.", warn:"Watch for", crossing:"Crossing the flight path", comet:"Comet", asteroid:"Asteroid", hitFlyby:"Collision with", detail:"Angle and power", preparing:"Preparing the map…",
    explore:"Explore a world", moons:"Selected moons", noMoons:"No natural moons", parent:"Orbits",
    mercury:"The smallest planet, and closest to the Sun.",venus:"The hottest planet. Its thick atmosphere traps heat.",earth:"A rocky world with oceans of liquid water.",mars:"Iron-rich dust gives Mars its rusty color.",
    jupiter:"The largest planet, a gas giant with a long-lived storm.",saturn:"A gas giant with bright rings made mainly of ice and rock.",uranus:"An ice giant that rotates on its side.",neptune:"The outermost planet, an ice giant with very fast winds.",
    sun:"The star at the center of the Solar System.",vesta:"A rocky asteroid in the main belt between Mars and Jupiter.",moon:"Earth’s natural satellite.",europa:"An icy moon of Jupiter with a subsurface ocean.",titan:"Saturn’s largest moon. It has a thick atmosphere.",
    nextRoute:"Show next route",retry:"Try this route again",near:"Near",mid:"Medium route",far:"Far",timeLeft:"Preparation",expired:"Launch window missed",unavailable:"No safe route found. Try again or end the voyage.",congrats:"🎉 Trip {n} complete: {route}! Ready for the next one?",flightHint:"Tap the map to aim. Use the planet selector to learn about an object."
  },
  vi:{
    stormWarning:"Cảnh báo: mưa sao chổi!",stormHit:"Tàu bị phá hủy do va vào mưa sao chổi.",
    enter:"Vào chơi ngay", starts:"Vào chặng sau", aimFor:"Thời gian ngắm", directFlight:"Ngắm tới vị trí dự kiến của đích.", warn:"Sắp cắt đường bay", crossing:"Đang cắt đường bay", comet:"Sao chổi", asteroid:"Tiểu hành tinh", hitFlyby:"Va chạm với", detail:"Chỉnh góc và lực", preparing:"Đang chuẩn bị bản đồ…",
    explore:"Khám phá thiên thể",moons:"Vệ tinh tiêu biểu",noMoons:"Không có vệ tinh tự nhiên",parent:"Quay quanh",
    mercury:"Hành tinh nhỏ nhất và gần Mặt Trời nhất.",venus:"Hành tinh nóng nhất. Khí quyển dày giữ nhiệt.",earth:"Hành tinh đá với những đại dương nước lỏng.",mars:"Bụi giàu sắt tạo nên màu đỏ gỉ đặc trưng.",
    jupiter:"Hành tinh lớn nhất, một hành tinh khí khổng lồ có cơn bão tồn tại lâu năm.",saturn:"Hành tinh khí khổng lồ có vành đai sáng gồm chủ yếu băng và đá.",uranus:"Hành tinh băng khổng lồ quay gần như nằm nghiêng.",neptune:"Hành tinh xa Mặt Trời nhất, với những luồng gió rất mạnh.",
    sun:"Ngôi sao ở trung tâm Hệ Mặt Trời.",vesta:"Tiểu hành tinh đá trong vành đai chính giữa Sao Hỏa và Sao Mộc.",moon:"Vệ tinh tự nhiên của Trái Đất.",europa:"Vệ tinh băng của Sao Mộc có đại dương dưới lớp băng.",titan:"Vệ tinh lớn nhất của Sao Thổ, có khí quyển dày.",
    nextRoute:"Xem tuyến kế",retry:"Thử lại tuyến này",near:"Tuyến gần",mid:"Tuyến vừa",far:"Tuyến xa",timeLeft:"Chuẩn bị",expired:"Lỡ cửa sổ phóng",unavailable:"Chưa tìm được tuyến an toàn. Bạn có thể thử lại hoặc kết thúc.",congrats:"🎉 Chúc mừng bạn đã hoàn thành chuyến đi thứ {n}: {route}! Giờ chúng ta bắt đầu chuyến tới nào.",flightHint:"Chạm bản đồ để ngắm. Chọn thiên thể trong danh sách để xem thông tin."
  },
  fr:{
    stormWarning:"Alerte : passage de comètes !",stormHit:"Un passage de comètes a détruit la sonde.",
    enter:"Jouer maintenant", starts:"Départ dans", aimFor:"Temps de visée", directFlight:"Vise la position prévue de la cible.", warn:"Approche", crossing:"Traverse la trajectoire", comet:"Comète", asteroid:"Astéroïde", hitFlyby:"Collision avec", detail:"Angle et puissance", preparing:"Préparation de la carte…",
    explore:"Explorer un astre",moons:"Quelques lunes",noMoons:"Aucun satellite naturel",parent:"Orbite autour de",
    mercury:"La plus petite planète et la plus proche du Soleil.",venus:"La planète la plus chaude. Son atmosphère épaisse retient la chaleur.",earth:"Une planète rocheuse avec des océans d’eau liquide.",mars:"Des poussières riches en fer lui donnent sa couleur rouille.",
    jupiter:"La plus grande planète, une géante gazeuse où souffle une tempête durable.",saturn:"Une géante gazeuse entourée de brillants anneaux de glace et de roche.",uranus:"Une géante de glace qui tourne presque couchée.",neptune:"La planète la plus éloignée du Soleil, balayée par des vents violents.",
    sun:"L’étoile au centre du Système solaire.",vesta:"Un astéroïde rocheux dans la ceinture principale entre Mars et Jupiter.",moon:"Le satellite naturel de la Terre.",europa:"Une lune glacée de Jupiter dotée d’un océan sous sa surface.",titan:"La plus grande lune de Saturne. Son atmosphère est épaisse.",
    nextRoute:"Voir le prochain trajet",retry:"Réessayer ce trajet",near:"Trajet court",mid:"Trajet moyen",far:"Trajet long",timeLeft:"Préparation",expired:"Fenêtre de lancement manquée",unavailable:"Aucun trajet sûr trouvé. Réessaie ou termine le voyage.",congrats:"🎉 Étape {n} terminée : {route} ! Prêt pour la suite ?",flightHint:"Touche la carte pour viser. Choisis un astre dans la liste pour en savoir plus."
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
  var rad=angle*Math.PI/180, speed=launchSpeed(power);
  return {x:origin.x,y:origin.y,vx:Math.cos(rad)*speed,vy:Math.sin(rad)*speed,near:gap(origin,position(to,time)), approaching:false};
}
function flybyPosition(event,clock){
  if(!event)return null;
  var start=event.start===undefined?FLYBY.start:event.start;
  var end=event.end===undefined?FLYBY.end:event.end;
  if(clock<start||clock>=end)return null;
  var progress=(clock-start)/(end-start);
  return {x:event.x+event.dx*(progress-0.5),y:event.y+event.dy*(progress-0.5)};
}
function flybyCollision(probe,event,clock){
  var object=flybyPosition(event,clock);
  return object&&gap(probe,object)<FLYBY.radius+4;
}
function advance(probe,from,to,time,event,clock){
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
  if(flybyCollision(probe,event,clock)) {
    probe.obstacle=event.object.id;
    return event.kind;
  }
  var distance=gap(probe,end);
  var direct=target.r+5, capture=target.r+CAPTURE_MARGIN;
  if(distance<=direct)return "direct";
  if(distance>probe.near&&probe.approaching&&probe.near<=capture)return "assisted";
  probe.approaching=distance<probe.near;
  probe.near=distance;
  for(var j=0;j<COLLISION_BODIES.length;j++){
    var obstacle=COLLISION_BODIES[j];
    if(obstacle===to||obstacle===from)continue;
    if(gap(probe,position(obstacle,time+STEP))<BODIES[obstacle].r+2){
      probe.obstacle=obstacle;return "crashed";
    }
  }
  if(probe.x<-23||probe.x>W+23||probe.y<-23||probe.y>H+23)return "missed";
  return null;
}
function forecast(from,to,time,angle,power,points,event,clock,hit){
  var probe=createProbe(from,to,time,angle,power);
  for(var i=0;i<LIMIT/STEP;i++){
    var result=advance(probe,from,to,time+i*STEP,event,(clock||0)+(i+1)*STEP);
    if(points&&i%10===0)points.push({x:probe.x,y:probe.y});
    if(result){
      if(hit&&probe.obstacle){hit.id=probe.obstacle;hit.x=probe.x;hit.y=probe.y;}
      return result;
    }
  }
  return "missed";
}
function suggestedAim(from,to,time,event,clock){
  var origin=position(from,time), best=null;
  for(var power=55;power<=100;power+=15){
    var travel=1;
    for(var i=0;i<7;i++)travel=gap(origin,position(to,time+travel))/launchSpeed(power);
    var end=position(to,time+travel);
    var direction=Math.atan2(end.y-origin.y,end.x-origin.x)*180/Math.PI;
    for(var offset=0;offset<=45;offset+=3){
      for(var sign=-1;sign<=1;sign+=2){
        if(!offset&&sign===1)continue;
        var angle=Math.round(direction+offset*sign);
        angle=((angle+540)%360)-180;
        var result=forecast(from,to,time,angle,power,null,event,clock);
        if(result==="direct")return {angle:angle,power:power};
        if(result==="assisted"&&!best)best={angle:angle,power:power};
      }
    }
  }
  return best;
}

function routeBand(distance){
  return distance<220?"near":distance<420?"mid":"far";
}

function isLocalMoonRoute(from,to){
  return [["saturn","titan"],["earth","moon"],["jupiter","europa"]]
    .some(function(pair){return pair.includes(from)&&pair.includes(to);});
}
function pickRoute(from,previous,time,rng){
  // Search a bounded number of launch snapshots without changing the origin.
  for(var shift=0;shift<=4;shift++){
    var at=time+shift, origin=position(from,at);
    var groups={near:[],mid:[],far:[]};
    FLIGHT_BODIES.forEach(function(to){
      if(to===from||to===previous||to==="sun")return;
      var distance=gap(origin,position(to,at));
      if(!isLocalMoonRoute(from,to)&&distance<Math.max(95,BODIES[from].r+BODIES[to].r+35))return;
      groups[routeBand(distance)].push(to);
    });
    var bands=Object.keys(groups);
    while(bands.length){
      var band=bands.splice(Math.floor(rng()*bands.length),1)[0];
      var options=groups[band];
      while(options.length){
        var to=options.splice(Math.floor(rng()*options.length),1)[0];
        var aim=suggestedAim(from,to,at);
        if(aim)return {to:to,time:at,band:band,aim:aim};
      }
    }
  }
  return null;
}

window.CE_GAME={
  size:{w:W,h:H},
  strings:DICTIONARY,
  rules:{
    en:"<p>Start from Earth and visit Saturn first. After each arrival, choose Show next route. A ten-second briefing opens the map automatically, or you can skip it when the map is ready. Each route resets the orbital layout and draws 20 to 50 minutes of aim time. A timeout lets you retry the same route or end the voyage.</p><p>Aim and launch. An arrival in the inner ring scores 100 points. A close pass can trigger gravity capture for 55. Fly too far or hit an obstacle and the voyage ends. Some moons, including Jupiter’s Io and Europa and Saturn’s Titan, move with their planets and can cross the flight path. The destination moon is a target, not an obstacle. A named flyby may cross some later routes. Follow the forecast marker or wait for the crossing to clear. Its route and timing are fictional.</p><p>"+DICTIONARY.en.model+"</p><p><a href='https://science.nasa.gov/solar-system/moons/'>Explore the moons with NASA</a></p>",
    vi:"<p>Xuất phát từ Trái Đất, đến Sao Thổ trước. Sau mỗi chuyến, bấm Xem tuyến kế. Thông báo kéo dài 10 giây và tự mở màn ngắm. Bạn cũng có thể vào chơi ngay khi bản đồ đã sẵn sàng. Mỗi chặng đặt lại quỹ đạo và bốc từ 20 đến 50 phút để ngắm. Hết giờ có thể thử lại cùng tuyến hoặc dừng.</p><p>Chỉnh góc và lực rồi phóng tàu. Vào vòng trong được 100 điểm. Bay sượt đủ gần có thể được kéo vào và nhận 55 điểm. Tàu bay quá xa hoặc va chạm thì hành trình kết thúc. Một số vệ tinh, như Io và Europa của Sao Mộc hay Titan của Sao Thổ, di chuyển cùng hành tinh mẹ và có thể cắt đường bay. Vệ tinh đang là đích không tính là vật cản. Ở một số chặng sau, sao chổi hoặc tiểu hành tinh có tên sẽ bay ngang. Nhìn dấu va chạm dự báo hoặc chờ đường bay thông thoáng. Đường bay và thời điểm đi qua được dựng cho trò chơi.</p><p>"+DICTIONARY.vi.model+"</p><p><a href='https://science.nasa.gov/solar-system/moons/'>Tìm hiểu các vệ tinh cùng NASA</a></p>",
    fr:"<p>Pars de la Terre pour rejoindre Saturne. Après chaque arrivée, affiche le prochain trajet. La carte s’ouvre après un aperçu de dix secondes, que tu peux passer. À chaque étape, les positions orbitales sont réinitialisées et le temps de visée est tiré au sort entre 20 et 50 minutes. Une fois le délai écoulé, tu peux réessayer le même trajet ou terminer le voyage.</p><p>Règle l’angle et la puissance, puis lance la sonde. L’anneau intérieur rapporte 100 points. Un passage assez proche peut déclencher une capture à 55 points. Une collision ou une sortie de la zone met fin au voyage. Certaines lunes, dont Io et Europe autour de Jupiter et Titan autour de Saturne, se déplacent avec leur planète et peuvent couper la trajectoire. Une lune choisie pour cible ne compte pas comme obstacle. Une comète ou un astéroïde nommé peut traverser certaines étapes suivantes. Suis le repère de collision ou attends que la voie se dégage. La trajectoire et le passage sont fictifs.</p><p>"+DICTIONARY.fr.model+"</p><p><a href='https://science.nasa.gov/solar-system/moons/'>Découvrir les lunes avec la NASA</a></p>"
  },
  create:function(ctx){
    var g=ctx.g, t=ctx.t, from="earth", to=FIRST_DESTINATION, visited=0;
    var time=0, accumulator=0, elapsed=0, angle=0, power=75, probe=null, state="brief";
    var trail=[], preview=[], lastPreview=-Infinity, forecastResult, resultTimer=0;
    var angleReadout,powerReadout,aimTools,launchButton,nextButton,stopButton,status;
    var facts=FACTS[ctx.lang]||FACTS.en, tooltip, infoSelect, infoText, inspected=null, labelHits=[];
    var remaining=0, aimWindow=aimDuration(ctx.rng), briefing=BRIEF_SECONDS, band=routeBand(gap(position(from,time),position(to,time)));
    var readyButton, timerText, popup, popupRoute, popupTime, popupCountdown, flybyText;
    var plannedAim=null, frameRequest=null, lastShown=-1, briefingPhase=0;
    var event=null, previousEvent=false, launchEvent=null, launchClock=0, mapReady=false;
    var arrivalMessage="", previewHit={};
    var encounterCopy=VOYAGE_CATALOG.copy[ctx.lang]||VOYAGE_CATALOG.copy.en;

    function name(id){
      var label=VOYAGE_CATALOG.labels[id];
      return label&&label[ctx.lang]||MOON_NAMES[id]||t(id);
    }
    function encounterName(encounter){
      return encounter.name[ctx.lang]||encounter.name.en;
    }
    function obstacleName(id){
      var record=VOYAGE_CATALOG.flybys.find(function(item){return item.id===id;});
      return record?encounterName(record):name(id);
    }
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

    function button(row,label,action){
      var control=document.createElement("button");
      control.type="button";control.textContent=label;
      control.addEventListener("click",action);
      control.addEventListener("keydown",function(event){if(event.code==="Space")event.stopPropagation();});
      row.appendChild(control);
      return control;
    }
    function adjust(key){
      if(state!=="aim"||ctx.paused())return;
      if(key==="up"||key==="down")angle=((angle+(key==="up"?-3:3)+540)%360)-180;
      else if(key==="left"||key==="right")power=Math.max(5,Math.min(100,power+(key==="left"?-5:5)));
      else return;
      lastPreview=-Infinity;sync();
    }
    function slider(row,key,min,max,unit,onChange){
      var group=document.createElement("label");
      group.className="voyage-slider";
      var caption=document.createElement("span");
      caption.textContent=t(key);
      var value=document.createElement("span");
      value.setAttribute("aria-hidden","true");
      var input=document.createElement("input");
      input.type="range";input.min=min;input.max=max;input.step=1;
      input.setAttribute("aria-label",t(key));
      input.addEventListener("input",function(){
        onChange(Number(input.value));lastPreview=-Infinity;sync();
      });
      input.addEventListener("keydown",function(event){
        if(event.code.startsWith("Arrow"))event.stopPropagation();
      });
      group.appendChild(caption);group.appendChild(value);group.appendChild(input);
      row.appendChild(group);
      return {input:input,value:value,unit:unit};
    }
    function updateSlider(slider,amount){
      slider.input.value=amount;
      slider.value.textContent=amount+slider.unit;
      slider.input.setAttribute("aria-valuetext",amount+slider.unit);
    }
    function updateTimer(){
      if(state==="brief"){
        var label=mapReady?facts.starts+" "+Math.ceil(briefing)+" s":facts.preparing;
        if(popupCountdown.textContent!==label)popupCountdown.textContent=label;
      }
      var shown=state==="aim"?Math.ceil(remaining):null;
      if(lastShown===shown)return;
      lastShown=shown;
      timerText.hidden=shown===null;
      timerText.textContent=shown===null?"":facts.timeLeft+": "+formatTime(shown);
    }
    function sync(){
      updateSlider(angleReadout,angle);
      updateSlider(powerReadout,power);
      var aiming=state==="aim";
      launchButton.hidden=aimTools.hidden=!aiming;
      nextButton.hidden=state!=="arrived"&&state!=="routing";
      nextButton.disabled=state==="routing";
      nextButton.textContent=state==="routing"?facts.preparing:facts.nextRoute;
      popup.hidden=state!=="brief"&&state!=="expired";
      status.className=state==="arrived"||state==="routing"?"voyage-status voyage-arrival":"voyage-status";
      readyButton.disabled=state==="brief"&&!mapReady;
      readyButton.textContent=state==="expired"?facts.retry:facts.enter;
      if(state==="expired")popupCountdown.textContent=facts.expired;
      stopButton.hidden=state!=="arrived"&&state!=="expired";
      var number=visited+(["arrived","routing"].includes(state)?0:1);
      var distance=state==="arrived"||state==="routing"?"":" · "+facts[band];
      ctx.setLevel(t("leg")+" "+number+" · "+t(from)+" → "+t(to)+distance+" · "+t("visited")+": "+visited);
      updateTimer();
    }
    function ready(){
      if((state!=="brief"&&state!=="expired")||!mapReady||ctx.paused())return;
      closeInfo();infoSelect.value="";infoText.hidden=true;
      if(state==="expired")time=briefingPhase;
      remaining=aimWindow;state="aim";lastPreview=-Infinity;
      angle=initialAngle();power=75;
      status.textContent=facts.directFlight+" "+facts.flightHint;
      sync();launchButton.focus();
    }
    function guide(){
      if(state!=="aim"||ctx.paused())return;
      var clock=aimWindow-remaining;
      var hazard=activePlan(clock);
      var aim=suggestedAim(from,to,time,hazard,clock);
      if(aim){angle=aim.angle;power=aim.power;lastPreview=-Infinity;sync();status.textContent=t("preview");}
      else status.textContent=t("noGuide");
    }
    function activePlan(clock){
      return event&&clock>=FLYBY.warning&&clock<FLYBY.end?event:null;
    }
    function initialAngle(){
      var start=position(from,time), target=position(to,time);
      return Math.round(Math.atan2(target.y-start.y,target.x-start.x)*180/Math.PI);
    }
    function setBriefing(){
      briefing=BRIEF_SECONDS;briefingPhase=time;mapReady=false;
      popupRoute.textContent=t("leg")+" "+(visited+1)+" · "+t(from)+" → "+t(to);
      popupTime.textContent=facts.aimFor+": "+formatTime(aimWindow);
      angle=initialAngle();power=75;
      state="brief";sync();
      draw();
      mapReady=true;sync();readyButton.focus();
    }
    function planFlyby(){
      if(visited<2||!plannedAim||previousEvent||ctx.rng()>=0.30)return null;
      // Cross the verified flight path away from either launch or arrival ring.
      var path=[];
      forecast(from,to,time,plannedAim.angle,plannedAim.power,path);
      if(path.length<8)return null;
      var middle=path[Math.floor(path.length/2)], start=position(from,time), target=position(to,time);
      if(gap(middle,start)<55||gap(middle,target)<55)return null;
      var rad=plannedAim.angle*Math.PI/180;
      var pool=VOYAGE_CATALOG.flybys;
      var object=pool[Math.floor(ctx.rng()*pool.length)];
      return {kind:object.kind,object:object,x:middle.x,y:middle.y,
        dx:-Math.sin(rad)*145,dy:Math.cos(rad)*145};
    }
    function aimAt(x,y){
      var origin=position(from,time);
      angle=Math.round(Math.atan2(y-origin.y,x-origin.x)*180/Math.PI);
      lastPreview=-Infinity;sync();
    }
    function launch(){
      if(state!=="aim"||remaining<=0||ctx.paused())return;
      launchClock=aimWindow-remaining;launchEvent=activePlan(launchClock);
      probe=createProbe(from,to,time,angle,power);elapsed=0;trail=[];state="flying";
      flybyText.textContent="";
      status.textContent=t(from)+" → "+t(to);sync();ctx.sound("shoot");
    }
    function finish(reason){
      if(state==="ended")return;
      state="ended";
      ctx.end(ctx.getScore(),{
        won:!reason&&visited>0,stars:visited>=12?3:visited>=5?2:visited?1:0,
        cause:reason?{title:(reason==="comet"||reason==="asteroid")&&launchEvent?facts.hitFlyby+" "+encounterName(launchEvent.object):
          reason==="crashed"&&probe&&probe.obstacle?t(reason)+" "+name(probe.obstacle):facts[reason]||t(reason)}:null,
        stats:[{label:t("visited"),value:visited}]
      });
    }
    function next(){
      if(state!=="arrived"||ctx.paused())return;
      state="routing";sync();
      // Give the disabled button a paint before evaluating candidate trajectories.
      frameRequest=requestAnimationFrame(function(){
        frameRequest=requestAnimationFrame(function(){
          frameRequest=null;
          if(state!=="routing")return;
          var route=pickRoute(to,from,0,ctx.rng);
          if(!route){state="arrived";status.textContent=arrivalMessage+" "+facts.unavailable;sync();return;}
          from=to;to=route.to;time=route.time;band=route.band;plannedAim=route.aim;
          probe=null;trail=[];preview=[];forecastResult=null;elapsed=0;launchEvent=null;
          closeInfo();infoSelect.value="";infoText.hidden=true;
          aimWindow=aimDuration(ctx.rng);
          event=planFlyby();previousEvent=Boolean(event);
          status.textContent=t("leg")+" "+(visited+1)+" · "+t(from)+" → "+t(to)+" · "+facts[band];
          setBriefing();
        });
      });
    }
    function arrive(result){
      visited++;
      ctx.addScore(result==="direct"?100:55);
      ctx.sound("pickup");
      var message=facts.congrats.replace("{n}",visited).replace("{route}",t(from)+" → "+t(to))+" "+t(result);
      if(facts[to])message+=". "+facts[to];
      if(["jupiter","saturn","uranus","neptune"].includes(to))message+=(message.endsWith(".")?" ":". ")+t("orbit");
      arrivalMessage=message;
      status.textContent=message;
      state="arrived";sync();nextButton.focus();
    }
    function tick(){
      if(state==="flying"){
        var result=advance(probe,from,to,time,launchEvent,launchClock+elapsed+STEP);
        elapsed+=STEP;
        if(result==="direct")arrive(result);
        else if(result==="assisted"){state="capture";resultTimer=0.45;}
        else if(result||elapsed>=LIMIT){trail.push({x:probe.x,y:probe.y});finish(result||"missed");}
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
        var relevant=body.parent&&(body.parent===to||body.parent===from||body.parent===BODIES[to].parent||body.parent===BODIES[from].parent);
        var activeMoon=MOON_OBSTACLES.includes(id)&&(relevant||id===previewHit.id);
        if(!body.orbit||body.parent&&!activeMoon&&id!==to&&id!==from&&id!==inspected&&body.parent!==inspected)return;
        var center=body.parent?position(body.parent,time):{x:CX,y:CY};
        g.beginPath();g.ellipse(center.x,center.y,body.orbit,body.orbit*0.65,0,0,Math.PI*2);
        g.strokeStyle=id===to?"#b59558":activeMoon?"#738ab4":"#323e61";g.lineWidth=1;g.stroke();
      });
      var target=position(to,time);
      g.strokeStyle="#ffd166";g.lineWidth=2;circle(target.x,target.y,BODIES[to].r+5);g.stroke();
      g.setLineDash([5,5]);circle(target.x,target.y,BODIES[to].r+CAPTURE_MARGIN);g.stroke();g.setLineDash([]);
      var clock=state==="aim"?aimWindow-remaining:launchClock+elapsed;
      var passing=state==="aim"?activePlan(clock):state==="flying"&&launchEvent&&clock<FLYBY.end?launchEvent:null;
      if(passing){
        g.setLineDash([5,5]);g.beginPath();g.moveTo(passing.x-passing.dx/2,passing.y-passing.dy/2);
        g.lineTo(passing.x+passing.dx/2,passing.y+passing.dy/2);
        g.strokeStyle="#f9b78a";g.stroke();g.setLineDash([]);
        var object=flybyPosition(passing,clock);
        if(!object&&state==="aim")object={x:passing.x-passing.dx/2,y:passing.y-passing.dy/2};
        if(object){
          g.fillStyle="#ffd3a8";circle(object.x,object.y,FLYBY.radius);g.fill();
          g.fillStyle="#fff";g.font="bold 18px system-ui";g.textAlign="center";
          g.fillText(passing.kind==="comet"?"☄":"◆",object.x,object.y+6);
          g.font="bold 15px system-ui";
          g.fillText(encounterName(passing.object),Math.max(84,Math.min(W-84,object.x)),Math.max(18,object.y-14));
        }
      }
      if(state==="brief"||state==="aim"){
        var origin=position(from,time), direction=angle*Math.PI/180;
        if(state==="brief"){
          g.setLineDash([5,6]);g.beginPath();g.moveTo(origin.x,origin.y);g.lineTo(target.x,target.y);
          g.strokeStyle="#92a6d2";g.stroke();g.setLineDash([]);
        }
        g.beginPath();g.moveTo(origin.x,origin.y);
        g.lineTo(origin.x+Math.cos(direction)*43,origin.y+Math.sin(direction)*43);
        g.strokeStyle="#fff";g.lineWidth=2;g.stroke();
      }
      if(state==="aim"&&preview.length){
        var start=position(from,time);
        g.beginPath();g.moveTo(start.x,start.y);
        preview.forEach(function(point){g.lineTo(point.x,point.y);});
        g.strokeStyle=previewHit.id?"#ffb697":forecastResult==="direct"?"#9beac5":"#d3e5ff";
        g.lineWidth=3;g.setLineDash([3,6]);g.stroke();g.setLineDash([]);
      }else{
        g.fillStyle="#d3e5ff";
        trail.forEach(function(point){circle(point.x,point.y,2);g.fill();});
      }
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
      if(state==="aim"&&previewHit.id){
        var hx=previewHit.x, hy=previewHit.y;
        g.strokeStyle="#ffd1ba";g.lineWidth=2;circle(hx,hy,9);g.stroke();
        g.beginPath();g.moveTo(hx-4,hy-4);g.lineTo(hx+4,hy+4);g.moveTo(hx+4,hy-4);g.lineTo(hx-4,hy+4);g.stroke();
      }
      var ship=(state==="arrived"||state==="routing")?target:probe||position(from,time);
      g.fillStyle="#fff";circle(ship.x,ship.y,4);g.fill();
      if(state==="ended"&&probe){g.strokeStyle="#ffb697";g.lineWidth=2;circle(probe.x,probe.y,13);g.stroke();}
    }

    ctx.onKey(function(event){
      if(!event.down||state!=="aim")return;
      if(event.key==="action"){launch();return;}
      adjust(event.key);
    });
    ctx.onPointer(function(event){
      if(ctx.paused()||state==="ended")return;
      var id=pickBody(event.x,event.y);
      if(event.type==="move"||event.type==="down")showInfo(id,true);
      if(event.type==="down"&&state==="aim")aimAt(event.x,event.y);
    });

    return {
      start:function(){
        var row=document.createElement("div");
        row.className="voyage-controls";
        launchButton=button(row,t("launch"),launch);launchButton.className="btn btn-gold";
        nextButton=button(row,facts.nextRoute,next);
        stopButton=button(row,t("stop"),function(){if(!ctx.paused()&&(state==="arrived"||state==="expired"))finish();});
        timerText=document.createElement("span");timerText.hidden=true;
        timerText.setAttribute("role","timer");row.appendChild(timerText);
        aimTools=document.createElement("div");
        aimTools.className="voyage-aim-tools";
        angleReadout=slider(aimTools,"angle",-180,180,"°",function(value){angle=value;});
        powerReadout=slider(aimTools,"power",5,100,"%",function(value){power=value;});
        button(aimTools,t("guide"),guide);
        row.appendChild(aimTools);
        popup=document.createElement("div");popup.className="voyage-brief";
        popup.setAttribute("role","group");popup.setAttribute("aria-labelledby","voyage-route");
        popupRoute=document.createElement("strong");popupRoute.id="voyage-route";popup.appendChild(popupRoute);
        popupTime=document.createElement("p");popup.appendChild(popupTime);
        popupCountdown=document.createElement("p");popup.appendChild(popupCountdown);
        readyButton=button(popup,facts.enter,ready);readyButton.className="btn btn-gold";
        ctx.canvas.parentElement.appendChild(popup);
        flybyText=document.createElement("p");flybyText.className="voyage-warning";
        flybyText.setAttribute("role","status");row.appendChild(flybyText);
        status=document.createElement("p");status.setAttribute("role","status");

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
        status.textContent=facts.flightHint;
        setBriefing();
        ctx.loop(function(dt,wallDt){
          if(state==="ended")return;
          if(ctx.paused())return;
          var clockDt=wallDt===undefined?dt:wallDt;
          if(state==="brief"){
            briefing=Math.max(0,briefing-clockDt);
            updateTimer();
            if(briefing<=0&&mapReady)ready();
          }else if(state==="aim"){
            time+=Math.min(remaining,clockDt)*AIM_ORBIT_RATE;
            remaining=Math.max(0,remaining-clockDt);
            if(remaining<=0){
              state="expired";status.textContent=facts.expired+". "+facts.retry+".";
              flybyText.textContent="";sync();readyButton.focus();
            }
            updateTimer();
          }
          if(state==="flying"||state==="capture"){
            accumulator+=dt;
            while(accumulator>=STEP&&(state==="flying"||state==="capture")){tick();accumulator-=STEP;}
          }else accumulator=0;
          if(state!=="aim"){
            var inFlight=state==="flying"&&launchEvent&&launchClock+elapsed<FLYBY.end;
            var note=inFlight?encounterName(launchEvent.object)+" · "+encounterCopy.flybyNote:"";
            if(flybyText.textContent!==note)flybyText.textContent=note;
          }
          if(state==="aim"){
            var clock=aimWindow-remaining, planned=activePlan(clock);
            var previewAt=Math.floor(clock*12);
            if(lastPreview!==previewAt){
              preview=[];previewHit={};forecastResult=forecast(from,to,time,angle,power,preview,planned,clock,previewHit);
              lastPreview=previewAt;
            }
            var warning=planned?(clock<FLYBY.start?facts.warn:facts.crossing)+" · "+encounterName(planned.object)+". "+encounterCopy.flybyNote:"";
            if(previewHit.id)warning+=(warning?" ":"")+encounterCopy.forecastHit+" "+obstacleName(previewHit.id)+". "+encounterCopy.wait;
            if(flybyText.textContent!==warning)flybyText.textContent=warning;
          }
          if((state==="flying"||state==="capture")&&probe){trail.push({x:probe.x,y:probe.y});if(trail.length>120)trail.shift();}
          draw();
        });
      },
      destroy:function(){
        if(frameRequest!==null)cancelAnimationFrame(frameRequest);
        ctx.canvas.removeEventListener("pointerleave",closeInfo);
        if(tooltip)tooltip.remove();
        if(popup)popup.remove();
      }
    };
  }
};
})();
