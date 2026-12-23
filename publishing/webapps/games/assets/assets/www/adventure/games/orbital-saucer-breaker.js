/* CE-BREAKER-ENCOUNTER compiled v1 */
window.CEBreakerEncounterData={"id":"rubin-2025-mn45","names":{"en":"Asteroid 2025 MN45","vi":"Ti\u1ec3u h\u00e0nh tinh 2025 MN45","fr":"Ast\u00e9ro\u00efde 2025 MN45"}};
/* CE-BREAKER-ENCOUNTER runtime v1: optional, harmless catalog flyby. */
(function () {
  "use strict";
  function intersection(x0, y0, x1, y1, x, y, r) {
    var dx=x1-x0, dy=y1-y0, ox=x0-x, oy=y0-y;
    var c=ox*ox+oy*oy-r*r, a=dx*dx+dy*dy;
    if (c<=0) return 0;
    if (a<=0) return null;
    var b=ox*dx+oy*dy, d=b*b-a*c;
    if (d<0) return null;
    var t=(-b-Math.sqrt(d))/a;
    return t>=0 && t<=1 ? t : null;
  }

  function create(ctx, data) {
    var g=ctx.g, W=ctx.W, H=ctx.H, name=data.names[ctx.lang]||data.names.en;
    var labels={
      en:{entered:" crossing the playfield.", hit:" split into debris; the shot ricocheted.", shard:"Debris redirected the shot."},
      vi:{entered:" đang bay ngang sân chơi.", hit:" tách thành mảnh nhỏ; viên đạn đổi hướng.", shard:"Mảnh đá làm viên đạn đổi hướng."},
      fr:{entered:" traverse la zone de jeu.", hit:" se fragmente et le tir ricoche.", shard:"Un fragment fait ricocher le tir."}
    };
    var words=labels[ctx.lang]||labels.en;
    var active=null, debris=[], next=3.7, pass=0, activeTime=0, live=null;
    var verts=[0.95,0.79,0.98,0.79,0.90,1,0.79,0.93,0.8];
    function say(s) { if (live) live.textContent=s; }
    function start() {
      active=null; debris=[]; next=3.7; pass=0; activeTime=0;
      live=document.createElement("div");
      live.setAttribute("role","status");
      live.setAttribute("aria-live","polite");
      live.setAttribute("aria-atomic","true");
      live.style.cssText="position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap";
      ctx.dom.appendChild(live);
    }
    function update(dt) {
      activeTime+=dt;
      if (!active && activeTime>=next) {
        var dir=pass%2===0?1:-1;
        active={ x:dir>0?-31:W+31, y:H*(pass%2===0?0.51:0.59), r:25,
          vx:dir*116, vy:0, a:dir*0.35, spin:dir*2.1, shown:false, shard:false };
        pass++;
        next=activeTime+19;
      }
      if (active) {
        active.x+=active.vx*dt;
        active.a+=active.spin*dt;
        if (!active.shown && active.x>active.r && active.x<W-active.r) {
          active.shown=true;
          say(name+words.entered);
        }
        if (active.x<-40 || active.x>W+40) active=null;
      }
      for (var i=debris.length-1;i>=0;i--) {
        var p=debris[i];
        p.x+=p.vx*dt; p.y+=p.vy*dt; p.a+=p.spin*dt;
        p.life-=dt;
        if (p.life<=0 || p.x<-24 || p.x>W+24) debris.splice(i,1);
      }
    }
    function strike(b) {
      // Every shot has at most one bank. The original enemy hit takes precedence.
      if (b.banked) return false;
      var targets=debris.slice();
      if (active && active.shown) targets.push(active);
      var best=null, tBest=2;
      for (var i=0;i<targets.length;i++) {
        var o=targets[i];
        var t=intersection(b.lastX,b.lastY,b.x,b.y,o.x,o.y,b.r+o.r);
        if (t!==null && t<tBest) { best=o;tBest=t; }
      }
      if (!best) return false;
      var atX=b.lastX+(b.x-b.lastX)*tBest, atY=b.lastY+(b.y-b.lastY)*tBest;
      var side=(Math.abs(atX-best.x)>4 ? atX-best.x : best.vx)<0 ? -1 : 1;
      // An illustrated bank, not a physical prediction. Keep it travelling
      // away from Earth. Opposite halves bank in opposite directions.
      var degrees=(30+Math.min(22,Math.abs(atX-best.x)*0.85))*Math.PI/180;
      var speed=535;
      b.vx=side*Math.sin(degrees)*speed;
      b.vy=-Math.cos(degrees)*speed;
      b.x=atX; b.y=atY;
      b.banked=true;
      b.hit=true; // neither a missed shot nor an enemy/bonus hit.
      if (!best.shard) {
        debris=[
          {x:best.x-12,y:best.y-8,r:11,vx:best.vx*0.82-43,vy:-30,a:best.a,spin:-3.2,life:3.2,shard:true},
          {x:best.x+12,y:best.y+8,r:10,vx:best.vx*0.82+43,vy:29,a:best.a+1.7,spin:2.9,life:3.2,shard:true}
        ];
        active=null;
        say(name+words.hit);
      } else {
        // Nudge the fragment so the hit reads on screen, without creating an enemy.
        best.vy+=side*15;
        say(words.shard);
      }
      ctx.sound("hit");
      return true;
    }
    function ring(o) {
      g.save();
      g.translate(o.x,o.y);
      g.rotate(o.a);
      g.beginPath();
      for (var i=0;i<verts.length;i++) {
        var a=i*2*Math.PI/verts.length, r=o.r*verts[i];
        var x=Math.cos(a)*r, y=Math.sin(a)*r;
        if (i===0) g.moveTo(x,y); else g.lineTo(x,y);
      }
      g.closePath();
      g.fillStyle=o.shard?"#C7B29A":"#A98167";
      g.fill();
      g.strokeStyle="#FFF0CE";
      g.lineWidth=o.shard?1.5:2.6;
      g.stroke();
      g.beginPath();
      g.moveTo(-o.r*0.46,-o.r*0.57);
      g.lineTo(o.r*0.16,-o.r*0.10);
      g.lineTo(-o.r*0.23,o.r*0.26);
      g.lineTo(o.r*0.4,o.r*0.60);
      g.strokeStyle="#30213B";
      g.lineWidth=2.2;
      g.stroke();
      g.restore();
    }
    function draw() {
      for (var i=0;i<debris.length;i++) ring(debris[i]);
      if (active) {
        ring(active);
        if (active.shown && active.x>0 && active.x<W) {
          g.save();
          g.font="bold 18px system-ui,sans-serif";
          g.textAlign="center"; g.textBaseline="bottom";
          var pad=Math.min(W/2, g.measureText(name).width/2+9);
          var x=Math.max(pad,Math.min(W-pad,active.x));
          g.strokeStyle="#191029"; g.lineWidth=4; g.lineJoin="round";
          g.strokeText(name,x,active.y-active.r-8);
          g.fillStyle="#FFF0CE"; g.fillText(name,x,active.y-active.r-8);
          g.restore();
        }
      }
    }
    return {start:start,update:update,strike:strike,draw:draw};
  }
  window.CEBreakerEncounter={create:create};
})();
/* CE-BREAKER-ENCOUNTER end generated prefix */
/* CarboEvera — Orbital Saucer Breaker (Helios & Oxy). Canvas game for games-engine.js. */
(function () {
  "use strict";
  window.CE_GAME = {
    size: { w: 800, h: 500 },
    strings: {
      en: {
        fireBtn: "FIRE",
        combo: "Combo",
        health: "Health",
        tapHint: "Tap to shoot — hold Space to keep firing!",
        shieldText: "Shield down!",
        bonusGold: "Golden saucer +150", bonusCrystal: "Crystal: rapid fire!", bonusComet: "Comet: double shot!", bonusSpread: "Star cluster: spread shot!", bonusDrone: "Repair drone: +20% health", bonusDroneFull: "Repair drone: health full +100", hazardMeteor: "Meteor streak incoming — move!", hazardFlare: "Solar flare charging — move!", hazardComet: "Rogue comet incoming!", bonusCore: "Shield core: shield on!", bonusSat: "Friendly satellite -100!", shieldBlock: "Shield blocked the hit!"
      },
      vi: {
        fireBtn: "BẮN",
        combo: "Chuỗi",
        health: "Máu",
        tapHint: "Chạm để bắn — giữ Space để bắn liên tục!",
        shieldText: "Khiên đã vỡ!",
        bonusGold: "Đĩa vàng +150", bonusCrystal: "Pha lê: bắn nhanh!", bonusComet: "Sao chổi: đạn đôi!", bonusSpread: "Cụm sao: đạn chùm!", bonusDrone: "Drone sửa chữa: +20% máu", bonusDroneFull: "Drone sửa chữa: đầy máu +100", hazardMeteor: "Sao xẹt sắp lao tới — tránh đi!", hazardFlare: "Bão lửa Mặt Trời đang nạp — tránh đi!", hazardComet: "Sao chổi lạc đang lao tới!", bonusCore: "Lõi khiên: bật khiên!", bonusSat: "Vệ tinh bạn -100!", shieldBlock: "Khiên đã chặn cú chạm!"
      },
      fr: {
        fireBtn: "FEU",
        combo: "Combo",
        health: "Santé",
        tapHint: "Touche pour tirer — maintiens Espace pour tirer en continu !",
        shieldText: "Bouclier brisé !",
        bonusGold: "Soucoupe dorée +150", bonusCrystal: "Cristal : tir rapide !", bonusComet: "Comète : tir double !", bonusSpread: "Amas d’étoiles : tir en éventail !", bonusDrone: "Drone réparateur : +20 % de santé", bonusDroneFull: "Drone réparateur : santé pleine +100", hazardMeteor: "Étoile filante en approche — bouge !", hazardFlare: "Éruption solaire en charge — bouge !", hazardComet: "Comète errante en approche !", bonusCore: "Noyau : bouclier actif !", bonusSat: "Satellite ami -100 !", shieldBlock: "Le bouclier a bloqué le choc !"
      }
    },
    rules: {
      en: "<p>Helios and Oxy guard Earth\u2019s orbit. Blast the falling asteroids and the zigzag saucers before they reach Earth!</p><p><b>Controls:</b> Move with the <b>◀ ▶</b> arrow keys, drag on the canvas, or use the touch buttons. Hold <b>Space</b> or the <b>FIRE</b> button to keep firing — tapping the canvas also fires.</p><p>Big asteroids split into two fragments. Saucers with a glowing ring have a shield and need <b>2 hits</b>. Hits in a row without a missed shot raise your combo up to <b>x5</b>. Your health bar starts at <b>100%</b>: a small fragment that reaches Earth or hits your turret deals <b>-5% health</b>, while a large asteroid or saucer deals <b>-10%</b>. At 0%, the run ends.</p><p><b>Bonus flybys:</b> shoot the golden saucer for +150, the crystal for rapid fire, the comet for double shot, the star cluster for a 9-second spread shot that sweeps small fragments, the repair drone to restore 20% health (or +100 when health is full), and the shield core for a temporary shield. Do <b>not</b> shoot the friendly satellite: -100 points and your combo resets.</p><p><b>Dangerous astronomy:</b> a dashed warning line shows where a meteor streak or solar flare will strike — move away or shoot it down. A direct meteor hit deals -20% health, a solar flare -15%, and a rogue comet -15% if it reaches Earth or your turret.</p><p><b>Stars:</b> score 200 for 1 star, 800 for 2 stars, and 2000 for 3 stars.</p><p data-ce-breaker-rule>When the named asteroid crosses, shoot either edge to bank your shot into a target. Debris can redirect a later shot, but cannot hurt Earth or your turret. The flyby and ricochet are fiction; 2025 MN45 is a real main-belt asteroid. <a href='https://rubinobservatory.org/news/rubin-record-breaking-asteroid-pre-survey'>Rubin Observatory: 2025 MN45</a></p>",
      vi: "<p>Helios và Oxy bảo vệ quỹ đạo Trái Đất. Hãy bắn các thiên thạch rơi và đĩa bay lượn zíc-zắc trước khi chúng chạm tới Trái Đất!</p><p><b>Điều khiển:</b> Di chuyển bằng phím mũi tên <b>◀ ▶</b>, kéo trên màn hình, hoặc dùng các nút cảm ứng. Giữ phím <b>Space</b> hoặc nút <b>BẮN</b> để bắn liên tục — chạm vào màn hình cũng bắn được.</p><p>Thiên thạch lớn vỡ thành hai mảnh. Đĩa bay có vòng sáng mang khiên chắn và cần <b>2 phát bắn</b>. Bắn trúng liên tiếp mà không hụt phát nào sẽ tăng chuỗi điểm tới <b>x5</b>. Thanh máu bắt đầu ở <b>100%</b>: mảnh vỡ nhỏ chạm Trái Đất hoặc trúng tháp pháo gây <b>-5% máu</b>, thiên thạch lớn hoặc đĩa bay gây <b>-10% máu</b>. Máu về 0% là thua.</p><p><b>Đối tượng thưởng:</b> bắn đĩa vàng được +150, pha lê để bắn nhanh, sao chổi để đạn đôi, cụm sao để bắn đạn chùm 9 giây quét các mảnh vỡ nhỏ, drone sửa chữa để hồi 20% máu (đầy máu thì +100 điểm), lõi khiên để bật khiên tạm. <b>Đừng</b> bắn vệ tinh bạn: bị trừ 100 điểm và mất chuỗi.</p><p><b>Thiên văn nguy hiểm:</b> đường cảnh báo nét đứt cho biết sao xẹt hoặc bão lửa Mặt Trời sẽ lao tới đâu — hãy tránh sang chỗ khác hoặc bắn hạ. Sao xẹt trúng trực tiếp gây -20% máu, bão lửa gây -15%, sao chổi lạc chạm Trái Đất hoặc tháp pháo gây -15%.</p><p><b>Sao:</b> đạt 200 điểm được 1 sao, 800 điểm được 2 sao, và 2000 điểm được 3 sao.</p><p data-ce-breaker-rule>Khi tiểu hành tinh có tên bay ngang, bắn vào một mép để viên đạn nảy chéo về phía mục tiêu. Mảnh đá có thể đổi hướng phát bắn sau nhưng không làm hại Trái Đất hay tháp pháo. Cảnh bay ngang và cú nảy là hư cấu; 2025 MN45 là tiểu hành tinh có thật ở vành đai chính. <a href='https://rubinobservatory.org/news/rubin-record-breaking-asteroid-pre-survey'>Rubin Observatory: 2025 MN45</a></p>",
      fr: "<p>Helios et Oxy gardent l’orbite de la Terre. Détruis les astéroïdes qui tombent et les soucoupes volantes en zigzag avant qu’ils n’atteignent la Terre !</p><p><b>Commandes :</b> déplace-toi avec les flèches <b>◀ ▶</b>, fais glisser ton doigt sur l’écran ou utilise les boutons tactiles. Maintiens <b>Espace</b> ou le bouton <b>FEU</b> pour tirer en continu — toucher l’écran permet aussi de tirer.</p><p>Les gros astéroïdes se brisent en deux fragments. Les soucoupes entourées d’un anneau lumineux ont un bouclier et demandent <b>2 tirs</b>. Enchaîner les tirs sans rater fait grimper ton multiplicateur jusqu’à <b>x5</b>. Ta jauge de santé commence à <b>100 %</b> : un petit fragment qui atteint la Terre ou touche ta tourelle inflige <b>-5 % de santé</b>, tandis qu’un gros astéroïde ou une soucoupe inflige <b>-10 %</b>. À 0 %, la partie se termine.</p><p><b>Bonus volants :</b> vise la soucoupe dorée pour +150, le cristal pour le tir rapide, la comète pour le tir double, l’amas d’étoiles pour un tir en éventail de 9 secondes contre les petits fragments, le drone réparateur pour restaurer 20 % de santé (ou +100 si la santé est pleine) et le noyau pour un bouclier temporaire. Ne tire <b>pas</b> sur le satellite ami : -100 points et combo perdu.</p><p><b>Astronomie dangereuse :</b> une ligne d’alerte en pointillés montre où une étoile filante ou une éruption solaire va frapper — déplace-toi ou détruis-la. Un impact direct d’étoile filante inflige -20 % de santé, une éruption solaire -15 %, et une comète errante -15 % si elle atteint la Terre ou ta tourelle.</p><p><b>Étoiles :</b> 200 points pour 1 étoile, 800 points pour 2 étoiles et 2 000 points pour 3 étoiles.</p><p data-ce-breaker-rule>Quand l’astéroïde nommé traverse l’écran, vise l’un de ses bords pour faire ricocher le tir vers une cible. Les fragments peuvent dévier un tir suivant sans menacer la Terre ni ta tourelle. Le passage et le ricochet sont fictifs ; 2025 MN45 appartient bien à la ceinture principale. <a href='https://rubinobservatory.org/news/rubin-record-breaking-asteroid-pre-survey'>Rubin Observatory: 2025 MN45</a></p>"
    },
    create: function (ctx) {
      var g = ctx.g, W = ctx.W, H = ctx.H;
      var alive = true, finished = false;
      var time = 0, elapsed = 0;
      var turret = null, bullets = [], enemies = [], particles = [], floats = [], stars = [];
      var score = 0, health = 100, streak = 0, mult = 1;
      var spawnT = 0.5, saucerT = 5, fireT = 0, muzzleT = 0;
      var pointerDown = false, pointerX = null;
      var invulnT = 0, shakeT = 0, hintT = 3.5;
      var bonuses = [], bonusT = 6, bonusBag = [];
      var hazards = [], hazardT = 9, hazardBag = [];
      var rapidT = 0, doubleT = 0, spreadT = 0, shieldT = 0, toast = null;
      var reducedMotion = false;
      try { reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
      var BONUS_KINDS = ["gold", "crystal", "comet", "spread", "drone", "core", "sat", "drone"];
      var HAZARD_KINDS = ["meteor", "flare", "comet"];
      var lastLevel = "";
      var EARTH_Y = H - 16;
      var encounter = window.CEBreakerEncounter.create(ctx, window.CEBreakerEncounterData);

      function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
      function rr(x, y, w, h, r) {
        r = Math.min(r, w / 2, h / 2);
        g.beginPath();
        g.moveTo(x + r, y);
        g.arcTo(x + w, y, x + w, y + h, r);
        g.arcTo(x + w, y + h, x, y + h, r);
        g.arcTo(x, y + h, x, y, r);
        g.arcTo(x, y, x + w, y, r);
        g.closePath();
      }
      function syncHud() {
        var lv = ctx.t("combo") + " x" + mult + " · " + ctx.t("health") + " " + Math.round(health) + "%";
        if (rapidT > 0) lv += " · ⚡" + Math.ceil(rapidT) + "s";
        if (doubleT > 0) lv += " · ⫶" + Math.ceil(doubleT) + "s";
        if (spreadT > 0) lv += " · ✹" + Math.ceil(spreadT) + "s";
        if (shieldT > 0) lv += " · 🛡" + Math.ceil(shieldT) + "s";
        if (lv !== lastLevel) { lastLevel = lv; ctx.setLevel(lv); }
      }
      function addPoints(n) {
        score += n;
        ctx.setScore(score);
      }
      function makeStars() {
        stars = [];
        for (var i = 0; i < 90; i++) {
          stars.push({ x: ctx.rng() * W, y: ctx.rng() * H, r: 0.8 + ctx.rng() * 1.6, p: 0.3 + ctx.rng() * 0.7, tw: ctx.rng() * 6.28 });
        }
      }
      function spawnParticles(x, y, color, n, spd) {
        for (var i = 0; i < n; i++) {
          var a = ctx.rng() * 6.28, v = (0.3 + ctx.rng() * 0.7) * spd;
          particles.push({
            x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v,
            life: 0.5 + ctx.rng() * 0.4, maxLife: 0.9, r: 2 + ctx.rng() * 3, color: color
          });
        }
      }
      function speedScale() { return Math.min(1.8, 1 + elapsed * 0.005); }
      function makeVerts() {
        var v = [];
        for (var i = 0; i < 9; i++) v.push(0.72 + ctx.rng() * 0.4);
        return v;
      }
      function spawnAsteroid() {
        var r = 17 + ctx.rng() * 13;
        enemies.push({
          type: "rock", x: 30 + ctx.rng() * (W - 60), y: -r - 6, r: r,
          vx: (ctx.rng() - 0.5) * 34, vy: (55 + ctx.rng() * 45) * speedScale(),
          hp: 1, shielded: false, rot: ctx.rng() * 6.28, vr: (ctx.rng() - 0.5) * 1.6,
          verts: makeVerts(), dead: false
        });
      }
      function spawnFragment(from, dir) {
        var r = 10 + ctx.rng() * 3.5;
        enemies.push({
          type: "frag", x: from.x, y: from.y, r: r,
          vx: dir * (65 + ctx.rng() * 70), vy: (90 + ctx.rng() * 55) * speedScale(),
          hp: 1, shielded: false, rot: ctx.rng() * 6.28, vr: (ctx.rng() - 0.5) * 3,
          verts: makeVerts(), dead: false
        });
      }
      function spawnSaucer() {
        var dir = ctx.rng() < 0.5 ? 1 : -1;
        var shielded = elapsed > 18 && ctx.rng() < 0.38;
        enemies.push({
          type: "saucer", x: dir > 0 ? -44 : W + 44, y: 80, r: 24,
          vx: dir * (70 + ctx.rng() * 50), vy: 0,
          baseY: 48 + ctx.rng() * 118, freq: 1.6 + ctx.rng() * 1.2,
          amp: 16 + ctx.rng() * 14, phase: ctx.rng() * 6.28,
          hp: shielded ? 2 : 1, shielded: shielded, dead: false
        });
      }
      function spawnBonus(kind) {
        if (!kind) {
          if (!bonusBag.length) {
            bonusBag = BONUS_KINDS.slice();
            for (var i = bonusBag.length - 1; i > 0; i--) {
              var j = Math.floor(ctx.rng() * (i + 1)), t = bonusBag[i];
              bonusBag[i] = bonusBag[j]; bonusBag[j] = t;
            }
          }
          kind = bonusBag.pop();
        }
        var dir = ctx.rng() < 0.5 ? 1 : -1;
        var fast = kind === "comet";
        bonuses.push({
          kind: kind, x: dir > 0 ? -40 : W + 40,
          baseY: 70 + ctx.rng() * 210, y: 120, r: kind === "gold" ? 24 : 19,
          vx: dir * (fast ? 210 + ctx.rng() * 60 : 85 + ctx.rng() * 55),
          vy: fast ? 55 : 0, phase: ctx.rng() * 6.28, amp: 10 + ctx.rng() * 12
        });
      }

      function spawnHazard(kind) {
        if (!kind) {
          if (!hazardBag.length) {
            hazardBag = HAZARD_KINDS.slice();
            for (var i = hazardBag.length - 1; i > 0; i--) {
              var j = Math.floor(ctx.rng() * (i + 1)), t = hazardBag[i];
              hazardBag[i] = hazardBag[j]; hazardBag[j] = t;
            }
          }
          kind = hazardBag.pop();
        }
        var h;
        if (kind === "meteor") {
          h = { kind: kind, phase: "warn", t: 0.95, x: 80 + ctx.rng() * (W - 160), y: 38,
            targetX: turret.x, targetY: EARTH_Y - 20, vx: 0, vy: 0, r: 14, hp: 1, damage: 20, phaseT: 0 };
          showToast(ctx.t("hazardMeteor"), "#FFB3B3");
        } else if (kind === "flare") {
          h = { kind: kind, phase: "charge", t: 1.15, x: ctx.rng() < 0.5 ? 76 : W - 76, y: 76,
            targetX: turret.x, targetY: EARTH_Y - 20, vx: 0, vy: 0, r: 21, hp: 2, damage: 15, phaseT: 0 };
          showToast(ctx.t("hazardFlare"), "#FFD98A");
        } else {
          var dir = ctx.rng() < 0.5 ? 1 : -1;
          h = { kind: "comet", phase: "fly", t: 0, x: dir > 0 ? -42 : W + 42, y: 96 + ctx.rng() * 92,
            targetX: turret.x, targetY: EARTH_Y - 20, vx: dir * (138 + ctx.rng() * 34), vy: 68 + ctx.rng() * 24,
            r: 22, hp: 2, damage: 15, phaseT: 0 };
          showToast(ctx.t("hazardComet"), "#FFB3B3");
        }
        hazards.push(h);
        ctx.sound("click");
        return h;
      }
      function launchHazard(h, speed) {
        var dx = h.targetX - h.x, dy = h.targetY - h.y;
        var len = Math.max(1, Math.sqrt(dx * dx + dy * dy));
        h.vx = dx / len * speed;
        h.vy = dy / len * speed;
        h.phase = "fly";
        h.phaseT = 0;
        if (h.kind === "flare") { h.r = 12; h.hp = 1; }
        if (h.kind === "meteor") h.r = 12;
        ctx.sound("hit");
      }
      function updateHazards(dt) {
        for (var i = hazards.length - 1; i >= 0; i--) {
          var h = hazards[i];
          h.phaseT += dt;
          if (h.phase === "warn" || h.phase === "charge") {
            h.t -= dt;
            if (h.t <= 0) launchHazard(h, h.kind === "meteor" ? 650 : 560);
            continue;
          }
          h.x += h.vx * dt;
          h.y += h.vy * dt;
          var dx = h.x - turret.x, dy = h.y - (EARTH_Y - 20);
          var hitsTurret = dx * dx + dy * dy < (h.r + 24) * (h.r + 24);
          var hitsEarth = h.kind === "comet" && h.y + h.r > EARTH_Y;
          if (hitsTurret || hitsEarth) {
            hazards.splice(i, 1);
            damagePlayer(h.damage, h);
            if (finished) return;
            continue;
          }
          if (h.x < -80 || h.x > W + 80 || h.y > EARTH_Y + 34 || h.y < -80) {
            hazards.splice(i, 1);
            if (h.kind !== "comet") {
              addPoints(25);
              floats.push({ x: clamp(h.x, 54, W - 54), y: EARTH_Y - 58, text: "+25", life: 0.85, color: "#B8FFC7" });
            }
          }
        }
      }
      function hitHazard(h) {
        h.hp--;
        spawnParticles(h.x, h.y, h.kind === "flare" ? "#FFD98A" : "#FFB3B3", h.hp > 0 ? 7 : 18, 165);
        registerHit();
        if (h.hp > 0) {
          ctx.sound("hit");
          return false;
        }
        var pts = h.kind === "comet" ? 120 : 80;
        addPoints(pts);
        floats.push({ x: h.x, y: h.y - 20, text: "+" + pts, life: 0.9, color: "#FFE9B0" });
        ctx.sound("pickup");
        return true;
      }
      function showToast(text, color) { toast = { text: text, life: 1.6, color: color || "#FFE9B0" }; }
      function hitBonus(o) {
        var colors = { gold: "#FFD24D", crystal: "#7DFFED", comet: "#FFB84D", spread: "#FF8AE2", drone: "#8DFF9E", core: "#6FE3FF", sat: "#FF8A8A" };
        spawnParticles(o.x, o.y, colors[o.kind], reducedMotion ? 5 : 16, 150);
        if (o.kind === "sat") {
          addPoints(-Math.min(100, score));
          resetCombo();
          showToast(ctx.t("bonusSat"), "#FFB3B3");
          ctx.sound("hit");
          return;
        }
        registerHit();
        if (o.kind === "gold") { addPoints(150); showToast(ctx.t("bonusGold"), "#FFD24D"); }
        else if (o.kind === "crystal") { rapidT = 8; showToast(ctx.t("bonusCrystal"), "#7DFFED"); }
        else if (o.kind === "comet") { doubleT = 8; showToast(ctx.t("bonusComet"), "#FFB84D"); }
        else if (o.kind === "spread") { spreadT = 9; showToast(ctx.t("bonusSpread"), "#FF8AE2"); }
        else if (o.kind === "drone") {
          if (health < 100) {
            var healed = Math.min(20, 100 - health);
            health += healed;
            floats.push({ x: turret.x, y: EARTH_Y - 82, text: "+" + Math.round(healed) + "% ♥", life: 1.1, color: "#8DFF9E" });
            showToast(ctx.t("bonusDrone"), "#8DFF9E");
          } else {
            addPoints(100);
            showToast(ctx.t("bonusDroneFull"), "#8DFF9E");
          }
        }
        else if (o.kind === "core") { shieldT = 8; showToast(ctx.t("bonusCore"), "#6FE3FF"); }
        ctx.sound("pickup");
        syncHud();
      }
      function fire() {
        var shots;
        if (spreadT > 0 && doubleT > 0) {
          shots = [[-10, -215, -500], [-7, -135, -528], [-3, -48, -545], [3, 48, -545], [7, 135, -528], [10, 215, -500]];
        } else if (spreadT > 0) {
          shots = [[-8, -190, -505], [-4, -96, -535], [0, 0, -550], [4, 96, -535], [8, 190, -505]];
        } else if (doubleT > 0) {
          shots = [[-8, -24, -540], [8, 24, -540]];
        } else {
          shots = [[0, 0, -540]];
        }
        var volley = { left: shots.length, hit: false };
        for (var i = 0; i < shots.length; i++) {
          bullets.push({
            x: turret.x + shots[i][0], y: EARTH_Y - 42,
            vx: shots[i][1], vy: shots[i][2], r: spreadT > 0 ? 3.5 : 4,
            hit: false, volley: volley
          });
        }
        muzzleT = 0.07;
        ctx.sound("shoot");
      }
      function resolveBullet(b, hit) {
        if (hit) b.hit = true;
        if (!b.volley || b.resolved) return;
        b.resolved = true;
        if (hit || b.hit) b.volley.hit = true;
        b.volley.left--;
        if (b.volley.left <= 0 && !b.volley.hit) resetCombo();
      }
      function registerHit() {
        streak++;
        var nm = Math.min(5, 1 + Math.floor(streak / 3));
        if (nm > mult) {
          floats.push({ x: turret.x, y: EARTH_Y - 78, text: ctx.t("combo") + " x" + nm, life: 0.9, color: "#FFD98A" });
        }
        mult = nm;
        syncHud();
      }
      function resetCombo() {
        streak = 0;
        mult = 1;
        syncHud();
      }
      function hitEnemy(e) {
        e.hp--;
        spawnParticles(e.x, e.y, e.type === "saucer" ? "#9BE7FF" : "#D9C7A7", e.hp > 0 ? 7 : 15, 140);
        if (e.hp > 0) {
          registerHit();
          ctx.sound("hit");
          floats.push({ x: e.x, y: e.y - 26, text: ctx.t("shieldText"), life: 0.8, color: "#9BE7FF" });
          return false;
        }
        registerHit();
        var base = e.type === "saucer" ? (e.shielded ? 250 : 150) : e.type === "frag" ? 30 : 50;
        var pts = base * mult;
        addPoints(pts);
        floats.push({ x: e.x, y: e.y - 18, text: "+" + pts, life: 0.9, color: "#FFE9B0" });
        ctx.sound(e.type === "saucer" ? "pickup" : "pop");
        if (e.type === "rock") {
          spawnFragment(e, -1);
          spawnFragment(e, 1);
        }
        return true;
      }
      function damagePlayer(amount, e) {
        spawnParticles(e.x, Math.min(e.y, EARTH_Y - 6), "#FF9E7A", reducedMotion ? 5 : 16, 160);
        if (invulnT > 0 || finished) return false;
        if (shieldT > 0) {
          shieldT = 0;
          invulnT = 0.9;
          showToast(ctx.t("shieldBlock"), "#6FE3FF");
          ctx.sound("pickup");
          syncHud();
          return false;
        }
        health = Math.max(0, health - amount);
        floats.push({ x: clamp(e.x, 54, W - 54), y: Math.min(e.y, EARTH_Y - 34), text: "-" + amount + "%", life: 1.05, color: "#FF8A8A" });
        resetCombo();
        invulnT = 0.85;
        shakeT = 0.3;
        ctx.sound("hit");
        syncHud();
        if (health <= 0) endRun();
        return true;
      }
      function endRun() {
        if (finished) return;
        finished = true;
        var st = score >= 2000 ? 3 : score >= 800 ? 2 : score >= 200 ? 1 : 0;
        ctx.end(score, { won: false, stars: st });
      }

      function update(dt) {
        time += dt;
        elapsed += dt;
        hintT -= dt;
        rapidT = Math.max(0, rapidT - dt);
        doubleT = Math.max(0, doubleT - dt);
        spreadT = Math.max(0, spreadT - dt);
        shieldT = Math.max(0, shieldT - dt);
        if (toast) { toast.life -= dt; if (toast.life <= 0) toast = null; }
        syncHud();
        invulnT -= dt;
        shakeT -= dt;
        muzzleT -= dt;
        var i, j;

        // Spawning (rate ramps up over time).
        spawnT -= dt;
        if (spawnT <= 0) {
          spawnAsteroid();
          spawnT = Math.max(0.42, 1.12 - elapsed * 0.0075) * (0.75 + ctx.rng() * 0.5);
        }
        saucerT -= dt;
        if (saucerT <= 0) {
          spawnSaucer();
          saucerT = Math.max(3.8, 7.5 - elapsed * 0.03) * (0.8 + ctx.rng() * 0.4);
        }
        bonusT -= dt;
        if (bonusT <= 0) {
          if (bonuses.length < 2) spawnBonus();
          bonusT = 6.5 + ctx.rng() * 3.5;
        }
        for (i = bonuses.length - 1; i >= 0; i--) {
          var bo = bonuses[i];
          bo.x += bo.vx * dt;
          bo.baseY += bo.vy * dt;
          bo.y = bo.baseY + Math.sin(elapsed * 2 + bo.phase) * bo.amp;
          if (bo.x < -70 || bo.x > W + 70 || bo.y > EARTH_Y - 30) bonuses.splice(i, 1);
        }
        hazardT -= dt;
        if (hazardT <= 0) {
          if (elapsed > 7 && hazards.length < 1) spawnHazard();
          hazardT = 9 + ctx.rng() * 5;
        }
        updateHazards(dt);
        if (finished) return;

        // Turret movement: keys, then pointer drag.
        if (ctx.keys.left) turret.x -= 350 * dt;
        if (ctx.keys.right) turret.x += 350 * dt;
        if (pointerDown && pointerX !== null) {
          turret.x += clamp(pointerX - turret.x, -950 * dt, 950 * dt);
        }
        turret.x = clamp(turret.x, 32, W - 32);

        // Firing: auto-fire while action / pointer held; a tap fires at once.
        fireT -= dt;
        if ((ctx.keys.action || pointerDown) && fireT <= 0) {
          fire();
          fireT = spreadT > 0 ? (rapidT > 0 ? 0.16 : 0.30) : (rapidT > 0 ? 0.11 : 0.22);
        }

        // Bonus flybys.
        var bonusEmoji = { gold: "🛸", crystal: "💎", comet: "☄️", spread: "🌟", drone: "🤖", core: "🔮", sat: "🛰️" };
        var bonusRing = { gold: "#FFD24D", crystal: "#7DFFED", comet: "#FFB84D", spread: "#FF8AE2", drone: "#8DFF9E", core: "#6FE3FF", sat: "#8DFF9E" };
        for (i = 0; i < bonuses.length; i++) {
          var bo3 = bonuses[i];
          g.strokeStyle = bonusRing[bo3.kind];
          g.lineWidth = 2.5;
          g.setLineDash(bo3.kind === "sat" ? [5, 4] : []);
          g.beginPath();
          g.arc(bo3.x, bo3.y, bo3.r + 5 + Math.sin(time * 4 + bo3.phase) * 2, 0, 6.29);
          g.stroke();
          g.setLineDash([]);
          if (bo3.kind === "gold") {
            g.fillStyle = "rgba(255,210,77,0.25)";
            g.beginPath(); g.arc(bo3.x, bo3.y, bo3.r + 5, 0, 6.29); g.fill();
          }
          g.textAlign = "center"; g.textBaseline = "middle";
          g.font = "30px serif";
          g.fillText(bonusEmoji[bo3.kind], bo3.x, bo3.y + 1);
          if (bo3.kind === "drone" || bo3.kind === "spread") {
            g.beginPath();
            g.arc(bo3.x + bo3.r - 2, bo3.y - bo3.r + 2, 10, 0, 6.29);
            g.fillStyle = bo3.kind === "drone" ? "#14532D" : "#5B214F";
            g.fill();
            g.strokeStyle = bonusRing[bo3.kind];
            g.lineWidth = 1.5;
            g.stroke();
            g.fillStyle = bo3.kind === "drone" ? "#8DFF9E" : "#FFD6F4";
            g.font = "700 12px system-ui, sans-serif";
            g.fillText(bo3.kind === "drone" ? "♥" : "✹", bo3.x + bo3.r - 2, bo3.y - bo3.r + 3);
          }
        }
        encounter.update(dt);

        // Bullets.
        for (i = bullets.length - 1; i >= 0; i--) {
          var b = bullets[i];
          b.lastX = b.x; b.lastY = b.y;
          b.x += (b.vx || 0) * dt;
          b.y += b.vy * dt;
          if (b.y < -12 || b.x < -12 || b.x > W + 12) {
            resolveBullet(b, false); // a wholly missed volley breaks the combo
            bullets.splice(i, 1);
          }
        }

        // Enemies.
        for (i = enemies.length - 1; i >= 0; i--) {
          var e = enemies[i];
          if (e.type === "saucer") {
            e.x += e.vx * dt;
            e.y = e.baseY + Math.sin(elapsed * e.freq + e.phase) * e.amp;
            if (e.x < -72 || e.x > W + 72) { enemies.splice(i, 1); continue; }
          } else {
            e.x += e.vx * dt;
            e.y += e.vy * dt;
            e.rot += e.vr * dt;
            if (e.x < e.r) { e.x = e.r; e.vx = Math.abs(e.vx); }
            if (e.x > W - e.r) { e.x = W - e.r; e.vx = -Math.abs(e.vx); }
          }
          // Reaching Earth or hitting the turret deals size-based health damage.
          var tdx = e.x - turret.x, tdy = e.y - (EARTH_Y - 20);
          if (e.y + e.r > EARTH_Y || tdx * tdx + tdy * tdy < (e.r + 26) * (e.r + 26)) {
            enemies.splice(i, 1);
            damagePlayer(e.type === "frag" ? 5 : 10, e);
            if (finished) return;
          }
        }

        // Bullet vs enemy.
        for (i = bullets.length - 1; i >= 0; i--) {
          b = bullets[i];
          var consumed = false;
          for (j = enemies.length - 1; j >= 0; j--) {
            e = enemies[j];
            var hit = false;
            if (e.type === "saucer") {
              var ex = (b.x - e.x) / 32, ey = (b.y - e.y) / 18;
              hit = ex * ex + ey * ey < 1;
            } else {
              var dx = b.x - e.x, dy = b.y - e.y;
              hit = dx * dx + dy * dy < (b.r + e.r) * (b.r + e.r);
            }
            if (hit) {
              resolveBullet(b, true);
              consumed = true;
              if (hitEnemy(e)) enemies.splice(j, 1);
              break;
            }
          }
          if (!consumed) {
            for (j = bonuses.length - 1; j >= 0; j--) {
              var bo2 = bonuses[j];
              var bdx = b.x - bo2.x, bdy = b.y - bo2.y;
              if (bdx * bdx + bdy * bdy < (b.r + bo2.r) * (b.r + bo2.r)) {
                resolveBullet(b, true);
                consumed = true;
                bonuses.splice(j, 1);
                hitBonus(bo2);
                break;
              }
            }
          }
          if (!consumed) {
            for (j = hazards.length - 1; j >= 0; j--) {
              var hz = hazards[j];
              var hdx = b.x - hz.x, hdy = b.y - hz.y;
              if (hdx * hdx + hdy * hdy < (b.r + hz.r) * (b.r + hz.r)) {
                resolveBullet(b, true);
                consumed = true;
                if (hitHazard(hz)) hazards.splice(j, 1);
                break;
              }
            }
          }
          if (consumed) bullets.splice(i, 1);
          else encounter.strike(b);
        }

        // Particles & floats.
        for (i = particles.length - 1; i >= 0; i--) {
          var p = particles[i];
          p.x += p.vx * dt;
          p.y += p.vy * dt;
          p.vx *= Math.exp(-2 * dt);
          p.vy *= Math.exp(-2 * dt);
          p.life -= dt;
          if (p.life <= 0) particles.splice(i, 1);
        }
        for (i = floats.length - 1; i >= 0; i--) {
          floats[i].y -= 32 * dt;
          floats[i].life -= dt;
          if (floats[i].life <= 0) floats.splice(i, 1);
        }
      }

      function drawBackground() {
        var grad = g.createLinearGradient(0, 0, 0, H);
        grad.addColorStop(0, "#0B1026");
        grad.addColorStop(1, "#1B2650");
        g.fillStyle = grad;
        g.fillRect(0, 0, W, H);
        g.fillStyle = "#FFE9B0";
        for (var i = 0; i < stars.length; i++) {
          var s = stars[i];
          var sy = (s.y + elapsed * 10 * s.p) % H;
          g.globalAlpha = 0.35 + 0.65 * Math.abs(Math.sin(time * 1.5 + s.tw));
          g.beginPath();
          g.arc(s.x, sy, s.r, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        // Earth horizon.
        var eg = g.createLinearGradient(0, EARTH_Y - 30, 0, H);
        eg.addColorStop(0, "#2E7CD6");
        eg.addColorStop(1, "#123B6E");
        g.fillStyle = eg;
        g.beginPath();
        g.ellipse(W / 2, H + 190, 560, 210, 0, 0, 6.29);
        g.fill();
        g.strokeStyle = "rgba(140,200,255,0.6)";
        g.lineWidth = 3;
        g.beginPath();
        g.ellipse(W / 2, H + 190, 560, 210, 0, 0, 6.29);
        g.stroke();
        g.fillStyle = "rgba(90,200,120,0.5)";
        g.beginPath(); g.ellipse(180, H - 4, 90, 12, 0, 0, 6.29); g.fill();
        g.beginPath(); g.ellipse(620, H - 2, 110, 12, 0, 0, 6.29); g.fill();
        g.fillStyle = "rgba(255,255,255,0.35)";
        g.beginPath(); g.ellipse(400, H - 6, 120, 8, 0, 0, 6.29); g.fill();
      }

      function drawRock(e) {
        g.save();
        g.translate(e.x, e.y);
        g.beginPath();
        for (var i = 0; i < e.verts.length; i++) {
          var a = e.rot + (i / e.verts.length) * 6.283;
          var px = Math.cos(a) * e.r * e.verts[i];
          var py = Math.sin(a) * e.r * e.verts[i];
          if (i === 0) g.moveTo(px, py); else g.lineTo(px, py);
        }
        g.closePath();
        g.fillStyle = e.type === "frag" ? "#A08B72" : "#8A7A68";
        g.fill();
        g.strokeStyle = "#5E5142";
        g.lineWidth = 2;
        g.stroke();
        g.fillStyle = "rgba(0,0,0,0.22)";
        g.beginPath();
        g.arc(Math.cos(e.rot) * e.r * 0.3, Math.sin(e.rot) * e.r * 0.3, e.r * 0.22, 0, 6.29);
        g.fill();
        g.beginPath();
        g.arc(Math.cos(e.rot + 2.4) * e.r * 0.42, Math.sin(e.rot + 2.4) * e.r * 0.42, e.r * 0.15, 0, 6.29);
        g.fill();
        g.restore();
      }

      function drawSaucer(e) {
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.font = "38px serif";
        g.fillText("🛸", e.x, e.y + 2);
        if (e.shielded && e.hp > 1) {
          g.strokeStyle = "rgba(111,227,255,0.9)";
          g.lineWidth = 3;
          g.beginPath();
          g.arc(e.x, e.y, 30 + Math.sin(time * 5) * 2, 0, 6.29);
          g.stroke();
          g.fillStyle = "rgba(111,227,255,0.08)";
          g.beginPath();
          g.arc(e.x, e.y, 30, 0, 6.29);
          g.fill();
        }
      }

      function drawTurret() {
        var x = turret.x, baseY = EARTH_Y;
        g.save();
        if (invulnT > 0 && Math.floor(time * 14) % 2 === 0) g.globalAlpha = 0.4;
        // Barrel.
        g.fillStyle = "#C7D2FE";
        g.fillRect(x - 3, baseY - 44, 6, 26);
        if (muzzleT > 0) {
          g.fillStyle = "#FFF3B0";
          g.beginPath();
          g.arc(x, baseY - 46, 6, 0, 6.29);
          g.fill();
        }
        // Sun rays around the dome (Helios).
        g.strokeStyle = "#FFB84D";
        g.lineWidth = 3;
        g.lineCap = "round";
        for (var i = 0; i < 8; i++) {
          var a = (i / 8) * 6.283 + time * 0.4;
          g.beginPath();
          g.moveTo(x + Math.cos(a) * 19, baseY - 18 + Math.sin(a) * 19);
          g.lineTo(x + Math.cos(a) * 25, baseY - 18 + Math.sin(a) * 25);
          g.stroke();
        }
        // Dome with a sun face.
        var dg = g.createRadialGradient(x - 4, baseY - 24, 2, x, baseY - 18, 18);
        dg.addColorStop(0, "#FFF6D8");
        dg.addColorStop(1, "#F5A623");
        g.fillStyle = dg;
        g.beginPath();
        g.arc(x, baseY - 18, 17, 0, 6.29);
        g.fill();
        g.fillStyle = "#5B3A1A";
        g.beginPath(); g.arc(x - 5, baseY - 20, 1.7, 0, 6.29); g.fill();
        g.beginPath(); g.arc(x + 5, baseY - 20, 1.7, 0, 6.29); g.fill();
        g.strokeStyle = "#5B3A1A";
        g.lineWidth = 1.6;
        g.beginPath();
        g.arc(x, baseY - 17, 5, 0.15 * Math.PI, 0.85 * Math.PI);
        g.stroke();
        // Base.
        var bg = g.createLinearGradient(0, baseY - 16, 0, baseY);
        bg.addColorStop(0, "#93A5CC");
        bg.addColorStop(1, "#5F719E");
        g.fillStyle = bg;
        rr(x - 32, baseY - 14, 64, 15, 7);
        g.fill();
        // Oxy, the little teal companion orb.
        var ox = x + 46 + Math.sin(time * 2) * 4;
        var oy = baseY - 28 + Math.cos(time * 2.6) * 3;
        var og = g.createRadialGradient(ox - 2, oy - 3, 1, ox, oy, 9);
        og.addColorStop(0, "#D8FFF6");
        og.addColorStop(1, "#2FBFA5");
        g.fillStyle = og;
        g.beginPath();
        g.arc(ox, oy, 8, 0, 6.29);
        g.fill();
        g.fillStyle = "#0E4A3E";
        g.beginPath(); g.arc(ox - 2.5, oy - 1, 1.1, 0, 6.29); g.fill();
        g.beginPath(); g.arc(ox + 2.5, oy - 1, 1.1, 0, 6.29); g.fill();
        g.restore();
      }


      function drawWarningLine(h, color) {
        var pulse = reducedMotion ? 0 : Math.sin(time * 10) * 3;
        g.save();
        g.strokeStyle = color;
        g.lineWidth = 2.5;
        g.setLineDash([9, 8]);
        g.beginPath();
        g.moveTo(h.x, h.y);
        g.lineTo(h.targetX, h.targetY);
        g.stroke();
        g.setLineDash([]);
        g.lineWidth = 3;
        g.beginPath();
        g.arc(h.targetX, h.targetY, 24 + pulse, 0, 6.29);
        g.stroke();
        g.beginPath();
        g.moveTo(h.targetX - 13, h.targetY - 13);
        g.lineTo(h.targetX + 13, h.targetY + 13);
        g.moveTo(h.targetX + 13, h.targetY - 13);
        g.lineTo(h.targetX - 13, h.targetY + 13);
        g.stroke();
        g.restore();
      }
      function drawHazardBadge(h) {
        g.save();
        g.beginPath();
        g.arc(h.x + h.r - 2, h.y - h.r + 2, 10, 0, 6.29);
        g.fillStyle = "#5B1616";
        g.fill();
        g.strokeStyle = "#FF8A8A";
        g.lineWidth = 1.5;
        g.stroke();
        g.fillStyle = "#FFE1E1";
        g.font = "700 13px system-ui, sans-serif";
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.fillText("!", h.x + h.r - 2, h.y - h.r + 3);
        g.restore();
      }
      function drawHazards() {
        for (var i = 0; i < hazards.length; i++) {
          var h = hazards[i];
          if (h.phase === "warn" || h.phase === "charge") {
            drawWarningLine(h, h.kind === "flare" ? "rgba(255,184,77,0.9)" : "rgba(255,90,90,0.92)");
          }
          g.save();
          if (h.kind === "meteor") {
            if (h.phase === "fly") {
              var grad = g.createLinearGradient(h.x - h.vx * 0.16, h.y - h.vy * 0.16, h.x, h.y);
              grad.addColorStop(0, "rgba(255,90,90,0)");
              grad.addColorStop(1, "rgba(255,190,90,0.95)");
              g.strokeStyle = grad;
              g.lineWidth = 7;
              g.lineCap = "round";
              g.beginPath();
              g.moveTo(h.x - h.vx * 0.16, h.y - h.vy * 0.16);
              g.lineTo(h.x, h.y);
              g.stroke();
            }
            g.fillStyle = "#8A6A52";
            g.beginPath(); g.arc(h.x, h.y, h.r, 0, 6.29); g.fill();
            g.strokeStyle = "#FF8A8A"; g.lineWidth = 2.5; g.stroke();
            g.fillStyle = "#FFE1B0";
            g.beginPath(); g.arc(h.x - 3, h.y - 3, 3.5, 0, 6.29); g.fill();
          } else if (h.kind === "flare") {
            if (h.phase === "fly") {
              g.strokeStyle = "rgba(255,184,77,0.75)";
              g.lineWidth = 8;
              g.lineCap = "round";
              g.beginPath();
              g.moveTo(h.x - h.vx * 0.13, h.y - h.vy * 0.13);
              g.lineTo(h.x, h.y);
              g.stroke();
            } else {
              g.strokeStyle = "rgba(255,184,77,0.85)";
              g.lineWidth = 3;
              for (var k = 0; k < 8; k++) {
                var a = k / 8 * 6.283 + (reducedMotion ? 0 : time * 1.6);
                g.beginPath();
                g.moveTo(h.x + Math.cos(a) * (h.r + 3), h.y + Math.sin(a) * (h.r + 3));
                g.lineTo(h.x + Math.cos(a) * (h.r + 11), h.y + Math.sin(a) * (h.r + 11));
                g.stroke();
              }
            }
            var fg = g.createRadialGradient(h.x - 4, h.y - 5, 2, h.x, h.y, h.r);
            fg.addColorStop(0, "#FFF6D8");
            fg.addColorStop(0.55, "#FFB84D");
            fg.addColorStop(1, "#E85D26");
            g.fillStyle = fg;
            g.beginPath(); g.arc(h.x, h.y, h.r, 0, 6.29); g.fill();
            g.strokeStyle = "#FFE1B0"; g.lineWidth = 2; g.stroke();
          } else {
            g.strokeStyle = "rgba(140,220,255,0.72)";
            g.lineWidth = 9;
            g.lineCap = "round";
            g.beginPath();
            g.moveTo(h.x - h.vx * 0.42, h.y - h.vy * 0.42);
            g.lineTo(h.x, h.y);
            g.stroke();
            g.strokeStyle = "rgba(255,120,120,0.55)";
            g.lineWidth = 4;
            g.beginPath();
            g.moveTo(h.x - h.vx * 0.30, h.y - h.vy * 0.30 + 7);
            g.lineTo(h.x, h.y + 3);
            g.stroke();
            var cg = g.createRadialGradient(h.x - 6, h.y - 7, 2, h.x, h.y, h.r);
            cg.addColorStop(0, "#FFFFFF");
            cg.addColorStop(0.55, "#BDEBFF");
            cg.addColorStop(1, "#5E8FB8");
            g.fillStyle = cg;
            g.beginPath(); g.arc(h.x, h.y, h.r, 0, 6.29); g.fill();
            g.strokeStyle = "#FF8A8A"; g.lineWidth = 2.5; g.stroke();
          }
          g.restore();
          drawHazardBadge(h);
        }
      }
      function drawHealthBar() {
        var x = 14, y = 14, w = 168, h = 18;
        var pct = clamp(health, 0, 100) / 100;
        g.save();
        g.fillStyle = "rgba(11,16,38,0.78)";
        rr(x, y, w, h, 9); g.fill();
        g.strokeStyle = "rgba(255,255,255,0.55)";
        g.lineWidth = 1.5;
        rr(x, y, w, h, 9); g.stroke();
        if (pct > 0) {
          g.fillStyle = health > 50 ? "#57D977" : health > 25 ? "#FFB84D" : "#FF5A5A";
          rr(x + 2, y + 2, Math.max(10, (w - 4) * pct), h - 4, 7); g.fill();
        }
        g.fillStyle = "#FFFFFF";
        g.font = "700 12px system-ui, sans-serif";
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.fillText(ctx.t("health") + " " + Math.round(health) + "%", x + w / 2, y + h / 2 + 1);
        g.restore();
      }
      function draw() {
        g.save();
        if (shakeT > 0 && !reducedMotion) {
          g.translate(Math.sin(time * 70) * shakeT * 14, Math.cos(time * 63) * shakeT * 10);
        }
        drawBackground();
        drawHazards();
        var i;
        for (i = 0; i < enemies.length; i++) {
          if (enemies[i].type === "saucer") drawSaucer(enemies[i]);
          else drawRock(enemies[i]);
        }
        encounter.draw();
        // Bullets.
        for (i = 0; i < bullets.length; i++) {
          var b = bullets[i];
          g.strokeStyle = "rgba(255,243,176,0.6)";
          g.lineWidth = 3;
          g.beginPath();
          if (b.banked) {
            g.strokeStyle = "#7DFFED";
            g.lineWidth = 3.5;
            g.moveTo(b.x - b.vx * 0.031, b.y - b.vy * 0.031);
          } else g.moveTo(b.x - (b.vx || 0) * 0.022, b.y - b.vy * 0.022);
          g.lineTo(b.x, b.y);
          g.stroke();
          g.fillStyle = "#FFF3B0";
          g.shadowBlur = 8;
          g.shadowColor = "#FFD98A";
          g.beginPath();
          g.arc(b.x, b.y, b.r, 0, 6.29);
          g.fill();
          g.shadowBlur = 0;
        }
        drawTurret();
        drawHealthBar();
        if (shieldT > 0) {
          g.strokeStyle = "rgba(111,227,255,0.85)";
          g.lineWidth = 3;
          g.beginPath();
          g.arc(turret.x, EARTH_Y - 20, 44 + Math.sin(time * 5) * 2, Math.PI, 2 * Math.PI);
          g.stroke();
        }
        if (toast) {
          g.font = "700 17px system-ui, sans-serif";
          var ttw = g.measureText(toast.text).width;
          var tpw = ttw + 36, tpx = W / 2 - tpw / 2, tpy = hintT > 0 ? 58 : 14;
          g.globalAlpha = clamp(toast.life, 0, 1);
          g.fillStyle = "rgba(11,16,38,0.85)";
          rr(tpx, tpy, tpw, 36, 18); g.fill();
          g.strokeStyle = toast.color; g.lineWidth = 1.5;
          rr(tpx, tpy, tpw, 36, 18); g.stroke();
          g.fillStyle = toast.color;
          g.textAlign = "center"; g.textBaseline = "middle";
          g.fillText(toast.text, W / 2, tpy + 19);
          g.globalAlpha = 1;
        }
        // Particles.
        for (i = 0; i < particles.length; i++) {
          var p = particles[i];
          g.globalAlpha = clamp(p.life / p.maxLife, 0, 1);
          g.fillStyle = p.color;
          g.beginPath();
          g.arc(p.x, p.y, p.r, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        // Floating texts.
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.font = "700 16px system-ui, sans-serif";
        for (i = 0; i < floats.length; i++) {
          g.globalAlpha = clamp(floats[i].life, 0, 1);
          g.fillStyle = floats[i].color;
          g.fillText(floats[i].text, floats[i].x, floats[i].y);
        }
        g.globalAlpha = 1;
        // Start hint.
        if (hintT > 0) {
          var msg = ctx.t("tapHint");
          g.font = "700 17px system-ui, sans-serif";
          var tw = g.measureText(msg).width;
          var pw = tw + 36, ph = 36, px = W / 2 - pw / 2, py = 14;
          g.fillStyle = "rgba(11,16,38,0.78)";
          rr(px, py, pw, ph, 18);
          g.fill();
          g.strokeStyle = "rgba(255,217,138,0.6)";
          g.lineWidth = 1.5;
          rr(px, py, pw, ph, 18);
          g.stroke();
          g.fillStyle = "#FFF3D6";
          g.fillText(msg, W / 2, py + ph / 2 + 1);
        }
        g.restore();
      }

      if (/[?&]ce-test/.test(window.location.search)) {
        window.CEOrbitalDebug = {
          spawnBonus: function (kind) { spawnBonus(kind); var o = bonuses[bonuses.length - 1]; o.x = turret.x; o.baseY = 200; o.y = 200; o.vx = 0; o.vy = 0; o.amp = 0; },
          spawnFragment: function (x, y) { spawnFragment({ x: x, y: y }, 1); var e = enemies[enemies.length - 1]; e.vx = 0; e.vy = 0; e.r = 12; },
          setHealth: function (n) { health = clamp(n, 0, 100); syncHud(); },
          setInvuln: function (n) { invulnT = n; },
          clearField: function () { enemies = []; bonuses = []; bullets = []; hazards = []; },
          spawnRock: function (x, y) { spawnAsteroid(); var e = enemies[enemies.length - 1]; e.x = x; e.y = y; e.vx = 0; e.vy = 0; e.r = 24; },
          spawnHazard: function (kind) { var h = spawnHazard(kind); return { kind: h.kind, phase: h.phase, x: h.x, y: h.y, targetX: h.targetX, targetY: h.targetY }; },
          state: function () { return { score: score, health: health, mult: mult, rapidT: rapidT, doubleT: doubleT, spreadT: spreadT, shieldT: shieldT, bonuses: bonuses.length, bonusKinds: bonuses.map(function (o) { return o.kind; }), bullets: bullets.length, bulletVx: bullets.map(function (b) { return b.vx; }), enemies: enemies.length, fragments: enemies.filter(function (e) { return e.type === "frag"; }).length, hazards: hazards.length, hazardState: hazards.map(function (h) { return { kind: h.kind, phase: h.phase, x: h.x, y: h.y, targetX: h.targetX, hp: h.hp }; }), toast: toast ? toast.text : null }; },
          protect: function () { health = 100; invulnT = 999; syncHud(); },
          hurt: function (amount) { invulnT = 0; damagePlayer(amount || 10, { x: turret.x, y: EARTH_Y - 10 }); }
        };
      }
      ctx.onKey(function (e) {
        if (!alive || finished) return;
        if (e.down && e.key === "action") fireT = 0;
      });
      ctx.onPointer(function (e) {
        if (!alive || finished) return;
        if (e.type === "down") {
          pointerDown = true;
          pointerX = e.x;
          fireT = 0;
        } else if (e.type === "move") {
          if (pointerDown) pointerX = e.x;
        } else if (e.type === "up") {
          pointerDown = false;
        }
      });

      return {
        start: function () {
          ctx.dom.innerHTML = "";
          ctx.keys.left = ctx.keys.right = ctx.keys.up = ctx.keys.down = ctx.keys.action = false;
          finished = false;
          time = 0;
          elapsed = 0;
          score = 0;
          health = 100;
          streak = 0;
          mult = 1;
          spawnT = 0.5;
          saucerT = 5;
          fireT = 0;
          muzzleT = 0;
          pointerDown = false;
          pointerX = null;
          invulnT = 0;
          shakeT = 0;
          hintT = 3.5;
          lastLevel = "";
          turret = { x: W / 2 };
          bullets = [];
          enemies = [];
          bonuses = [];
          bonusT = 6;
          bonusBag = [];
          hazards = [];
          hazardT = 9;
          hazardBag = [];
          rapidT = 0; doubleT = 0; spreadT = 0; shieldT = 0; toast = null;
          particles = [];
          floats = [];
          makeStars();
          encounter.start();
          ctx.setScore(0);
          syncHud();
          ctx.touchButtons([
            { id: "left", label: "◀", key: "left" },
            { id: "action", label: ctx.t("fireBtn"), key: "action" },
            { id: "right", label: "▶", key: "right" }
          ]);
          ctx.loop(function (dt) {
            if (!alive) return;
            update(dt);
            draw();
          });
        },
        destroy: function () {
          alive = false;
          try { ctx.touchButtons([]); } catch (e) {}
        }
      };
    }
  };
})();
