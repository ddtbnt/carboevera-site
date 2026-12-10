/* CarboEvera — Primeval Drop (Hydra). Endless descent edition.
   The droplet starts with 100% water. Collect small droplets (+1–5%),
   dodge fictional hazards inspired by real stars, comets, asteroids and black holes.
   At 0% you evaporate; stray too close to a black hole and you are swallowed. */
(function () {
  "use strict";
  var rules = window.CEPrimevalRules;
  var catalog = window.CEPrimevalCatalog;
  var orbits = window.CEPrimevalOrbits;
  var reduced = typeof window.matchMedia === "function" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  window.CE_GAME = {
    size: { w: 800, h: 500 },
    strings: {
      en: {
        water: "Water",
        depth: "Depth",
        hotText: "Hot!",
        evaporated: "Evaporated…",
        swallowed: "Swallowed by the black hole!",
        plusWater: "+{n}% water",
        minusWater: "−{n}% water", boost: "Speed boost", brake: "Slow fall", skim: "Scraped rock: half your water", catalog: "Explore these real objects", nova: "Supernova", novaHit: "Supernova debris", orbitHit: "Planet or moon impact", fiction: "Real objects inspired these hazards. Their orbits and encounters here are make-believe."
      },
      vi: {
        water: "Nước còn",
        depth: "Độ sâu",
        hotText: "Nóng quá!",
        evaporated: "Bốc hơi mất rồi…",
        swallowed: "Bị hố đen nuốt chửng!",
        plusWater: "+{n}% nước",
        minusWater: "−{n}% nước", boost: "Rơi nhanh", brake: "Rơi chậm", skim: "Sượt đá: mất nửa lượng nước", catalog: "Xem các vật thể thật", nova: "Siêu tân tinh", novaHit: "Mảnh văng siêu tân tinh", orbitHit: "Va vào hành tinh hoặc mặt trăng", fiction: "Chướng ngại lấy cảm hứng từ vật thể thật. Đường bay và các cuộc gặp trong trò chơi là hư cấu."
      },
      fr: {
        water: "Eau restante",
        depth: "Profondeur",
        hotText: "Chaud !",
        evaporated: "Évaporée…",
        swallowed: "Avalée par le trou noir !",
        plusWater: "+{n} % d’eau",
        minusWater: "−{n} % d’eau", boost: "Accélération", brake: "Chute ralentie", skim: "Roche frôlée : la moitié de ton eau", catalog: "Découvrir ces objets réels", nova: "Supernova", novaHit: "Débris de supernova", orbitHit: "Collision avec une planète ou une lune", fiction: "Ces obstacles s’inspirent d’objets réels. Leurs trajectoires et leurs rencontres sont fictives."
      }
    },
    rules: {
      en: "<p>Guide Hydra’s droplet through a make-believe descent. Start with 100% water and see how far you can go.</p><p>Use ◀ ▶ or drag to steer. Hold ▲ to slow down or ▼ to speed up. Arrow badges change your fall speed for four seconds.</p><p>Water rewards stay in place. Each reward spot has a 2.5% chance of a droplet that restores 1–5 percentage points of water. Aim for the gaps. If you hit a ledge, you keep falling but lose half your water; the ledge hit alone won’t end the run. Dodge quick comets, large asteroids, orbiting moons, and supernova debris. Heat and space hazards can still end the run.</p><p>Earn stars at 400, 900 and 1,600 m. The real objects in this game did not visit the young Earth this way.</p>",
      vi: "<p>Lái giọt nước của Hydra qua một chuyến rơi giả tưởng. Bạn bắt đầu với 100% nước. Xuống được sâu bao nhiêu là do bạn!</p><p>Dùng ◀ ▶ hoặc kéo để lái, giữ ▲ để rơi chậm hay ▼ để rơi nhanh. Vật phẩm mũi tên đổi tốc độ rơi trong 4 giây.</p><p>Giọt thưởng đứng yên. Mỗi vị trí sinh quà có xác suất 2,5% xuất hiện giọt hồi 1–5 điểm phần trăm nước. Nhắm vào khe đá. Chạm gờ đá thì mất nửa lượng nước nhưng vẫn rơi tiếp; cú chạm đó không tự kết thúc ván. Né sao chổi lao nhanh, tiểu hành tinh lớn, mặt trăng đang quay và mảnh văng từ siêu tân tinh. Nhiệt và các vật cản khác vẫn có thể làm bạn thua.</p><p>Nhận sao ở 400, 900 và 1.600 m. Các cuộc gặp vật thể thật trong game là hư cấu.</p>",
      fr: "<p>Guide la goutte d’Hydra dans une chute imaginaire. Tu pars avec 100 % d’eau : jusqu’où iras-tu ?</p><p>Dirige la goutte avec ◀ ▶ ou en faisant glisser ton doigt. Maintiens ▲ pour ralentir ou ▼ pour accélérer. Les bonus fléchés modifient ta vitesse pendant quatre secondes.</p><p>Les gouttes bonus restent en place. À chaque emplacement, il y a 2,5 % de chances de trouver de l’eau. Une goutte rend de 1 à 5 points d’eau. Passe par les ouvertures : heurter un rebord te fait perdre la moitié de ton eau, mais tu continues à tomber. Esquive les comètes rapides, les gros astéroïdes, les lunes en orbite et les débris de supernova. La chaleur et les autres obstacles peuvent mettre fin à la partie.</p><p>Gagne des étoiles à 400, 900 et 1 600 m. Les rencontres avec des objets réels sont fictives.</p>"
    },
    create: function (ctx) {
      var g = ctx.g, W = ctx.W, H = ctx.H;
      var alive = true, finished = false;
      var time = 0, elapsed = 0;
      var START_Y = 70;
      var d = null;
      var ledges = [], rows = [], vents = [], clouds = [], bgStars = [];
      var drops = [], hazards = [], particles = [], floats = [];
      var water = 100, camY = 0, genY = 0;
      var state = "play"; // play | evapAnim | swallowAnim
      var animT = 0, swallowedBy = null;
      var pointerDown = false, pointerX = 0, pointerY = 0;
      var lastScore = -1, lastLevel = "";
      var hazardTimer = 1.2;
      var nextGate = 235, nextLoot = 130, lastGap = W / 2;
      var terrainRng, lootRng, encounterRng;
      var effect = null, effectUntil = 0;
      var spaceRng, special = null, nextSpecial = 42, nextKind = "nova", orbitCount = 0;
      function percent() { return water > 0 ? Math.max(1, Math.round(water)) : 0; }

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
      function depthM() { return Math.max(0, Math.floor((d.y - START_Y) / 10)); }
      function difficulty() { return clamp(depthM() / 1600, 0, 1); } // 0 → 1 over 1600 m
      function scoreNow() { return depthM() + Math.round(water); }
      function syncHud() {
        var s = scoreNow();
        if (s !== lastScore) { lastScore = s; ctx.setScore(s); }
        var pctUnit = ctx.lang === "fr" ? " %" : "%";
        var lv = ctx.t("depth") + ": " + depthM() + " m · " + ctx.t("water") + ": " + percent() + pctUnit + (effect ? " · " + ctx.t(effect) + " " + Math.ceil(effectUntil - elapsed) + "s" : "");
        if (lv !== lastLevel) { lastLevel = lv; ctx.setLevel(lv); }
      }
      function spawnParticles(x, y, color, n, spd, grav) {
        for (var i = 0; i < n; i++) {
          var a = ctx.rng() * 6.28, v = (0.3 + ctx.rng() * 0.7) * spd;
          particles.push({
            x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v - (grav ? 60 : 0),
            life: 0.5 + ctx.rng() * 0.4, maxLife: 0.9, r: 2 + ctx.rng() * 3,
            color: color, grav: grav || 0
          });
        }
      }
      function addWater(n, x, y) {
        water = clamp(water + n, 0, 100);
        var txt = n >= 0
          ? ctx.t("plusWater").replace("{n}", Math.abs(Math.round(n)))
          : ctx.t("minusWater").replace("{n}", Math.abs(Math.round(n)));
        floats.push({ x: x, y: y - 24, text: txt, life: 1, color: n >= 0 ? "#8FE3FF" : "#FFB37A" });
      }

      function genChunk(fromY, toY) {
        while (nextGate < toY) {
          var row = rules.makeGate(nextGate, lastGap, W, terrainRng);
          row.pieces = [{ x: 0, y: row.y, w: row.lo, h: row.h },
                        { x: row.hi, y: row.y, w: W - row.hi, h: row.h }];
          if (row.shard) {
            // At depth, sometimes show only one small ledge, not a wall.
            var side = terrainRng() < 0.5 ? row.pieces[0] : row.pieces[1];
            var w = Math.min(85, side.w);
            row.pieces = [{ x: side.x === 0 ? side.w - w : side.x, y: row.y, w: w, h: row.h }];
          }
          rows.push(row);
          ledges.push.apply(ledges, row.pieces);
          for (var v = 0; v < row.pieces.length; v++) {
            var sidePiece = row.pieces[v];
            if (sidePiece.w > 100 && terrainRng() < 0.16) {
              var steamX = sidePiece.x === 0 ? sidePiece.x + 38 : sidePiece.x + sidePiece.w - 38;
              vents.push({ x: steamX, y: row.y, h: 125, w: 34, phase: terrainRng() * 6.28 });
            }
          }
          lastGap = row.center;
          nextGate = row.next;
        }
        while (nextLoot < toY) {
          var y = nextLoot;
          var kind = rules.loot(lootRng());
          nextLoot += rules.slotSpacing;
          if (!kind) continue;
          var guide = rows.find(function(row) { return row.y + 80 > y; });
          var center = guide ? guide.center : lastGap;
          var width = guide ? Math.min(174, guide.hi - guide.lo - 36) : 80;
          drops.push({kind: kind, x: center + (lootRng() - 0.5) * width,
            y: y, r: kind === "water" ? 8 : 13, value: kind === "water" ? 1 + Math.floor(lootRng() * 5) : 0});
        }
        for (var i = 0; i < 4; i++) {
          clouds.push({ x: terrainRng() * W, y: fromY + terrainRng() * (toY - fromY),
            r: 60 + terrainRng() * 120, a: 0.04 + terrainRng() * 0.06 });
        }
      }
      function markEncounter(hz) {
        var pool = catalog.pools[hz.kind];
        var entry = pool[Math.floor(encounterRng() * pool.length)];
        hz.name = entry.name[ctx.lang] || entry.name.en;
        return hz;
      }
      function spawnHazard() {
        var diff = difficulty();
        var kind = rules.hazardKind(ctx.rng(), depthM());
        var fromLeft = ctx.rng() < 0.5;
        var y = camY + 40 + ctx.rng() * (H - 120);
        if (kind === "sun") {
          hazards.push(markEncounter({ kind: "sun", x: fromLeft ? -40 : W + 40, y: y, vx: (fromLeft ? 1 : -1) * (42 + ctx.rng() * 30 + diff * 30), vy: 0, r: 24, phase: ctx.rng() * 6.28 }));
        } else if (kind === "meteor") {
          var dir = fromLeft ? 1 : -1;
          hazards.push(markEncounter({ kind: "meteor", x: fromLeft ? -40 : W + 40, y: d.y + 42 + ctx.rng() * 134, vx: dir * rules.cometSpeed(ctx.rng(), diff), vy: 108 + ctx.rng() * 67, r: 13, phase: ctx.rng() * 6.28 }));
        } else if (kind === "rock") {
          hazards.push(markEncounter({ kind: "rock", x: fromLeft ? -40 : W + 40, y: y, vx: (fromLeft ? 1 : -1) * rules.asteroidSpeed(ctx.rng(), diff), vy: (ctx.rng() - 0.5) * 30, r: rules.asteroidRadius(ctx.rng(), diff), rot: ctx.rng() * 6.28, vr: (ctx.rng() - 0.5) * 2.4 }));
        } else {
          hazards.push(markEncounter({ kind: "hole", x: 70 + ctx.rng() * (W - 140), y: camY + H + 60, vx: (ctx.rng() - 0.5) * 24, vy: 0, r: 20, pullR: 150 + diff * 30, phase: ctx.rng() * 6.28 }));
        }
      }

      function encounterDamage(hit, count, name) {
        if (hit.hit) return;
        hit.hit = true;
        var cost = Math.min(count, Math.max(0, water - 1));
        if (cost > 0) addWater(-cost, d.x, d.y);
        floats.push({x:d.x, y:d.y-48,text:name,life:1.2,color:"#FFCB95"});
        ctx.sound("hit");
        spawnParticles(d.x, d.y, "#FFD27A", 8, 130, 160);
      }
      function spawnSpecial() {
        var dir = spaceRng() < 0.5 ? 1 : -1;
        var x = dir === 1 ? 130 : W - 130;
        var y = d.y + 216;
        var kind = nextKind;
        special = {kind:kind, x:x, y:y, dir:dir, born:elapsed, hit:false};
        if (kind === "nova") {
          special.fragments = rules.makeBurst(x,y,dir,spaceRng);
          nextKind = "orbits";
        } else {
          var entry = catalog.systems[Math.floor(spaceRng()*(orbitCount++ ? catalog.systems.length : 2))];
          function local(item) { return {id:item.id, name:item.name[ctx.lang] || item.name.en}; }
          special.planet = local(entry.planet);
          special.moons = entry.moons.map(local);
          special.phase = spaceRng()*Math.PI*2;
          nextKind = "nova";
        }
        nextSpecial = depthM() + 34 + Math.floor(spaceRng()*16);
      }
      function updateSpecial(dt, prevX, prevY) {
        if (!special && depthM() >= nextSpecial) spawnSpecial();
        if (!special) return;
        var ev = special;
        var age = elapsed - ev.born;
        if (ev.kind === "orbits") {
          var old = orbits.sample(ev, Math.max(0, age-dt));
          var bodies = orbits.sample(ev, age);
          for (var i=0; i<bodies.length && !ev.hit; i++) {
            var a=old[i], b=bodies[i];
            if (rules.swept(prevX-a.x,prevY-a.y,d.x-b.x,d.y-b.y,d.r+b.r-1)) {
              encounterDamage(ev, b.planet ? 13 : 8, b.name);
            }
          }
          if (ev.y + 145 < camY) special = null;
          return;
        }
        if (age > rules.burstDelay) {
          var prevAge = Math.max(0, age-dt-rules.burstDelay);
          var flight = age-rules.burstDelay;
          for (var j=0;j<ev.fragments.length && !ev.hit;j++) {
            var f=ev.fragments[j];
            if (!rules.shardOnScreen(f, flight, W)) continue;
            if (rules.swept(prevX-f.x-f.vx*prevAge,prevY-f.y-f.vy*prevAge,
                d.x-f.x-f.vx*flight,d.y-f.y-f.vy*flight,d.r+f.r)) {
              encounterDamage(ev, 12, ctx.t("novaHit"));
            }
          }
        }
        if (age > rules.burstDelay + rules.shardLife) special = null;
      }
      function drawSpecial() {
        if (!special) return;
        var ev=special, age=elapsed-ev.born, y=ev.y-camY;
        if (ev.kind === "orbits") {
          var bodies=orbits.draw(g,ev,age,camY);
          g.font="700 11px system-ui"; g.textAlign="center"; g.textBaseline="middle";
          for (var i=0;i<bodies.length;i++) {
            var b=bodies[i], ly=b.y-camY+b.r+10;
            if(ly<52||ly>H-10) continue;
            g.fillStyle="#182035";g.fillText(b.name,b.x,ly+1,120);
            g.fillStyle="#FFF3D9";g.fillText(b.name,b.x,ly,120);
          }
          return;
        }
        var t=age-rules.burstDelay;
        g.save();
        if(t<0.9){
          var radius=t<0 ? 22+45*(age/rules.burstDelay) : 36+144*Math.min(1,t/0.72);
          var alpha=t<0 ? 0.58 : Math.max(0,0.8-t*0.85);
          g.globalAlpha=alpha*(reduced?0.73:1);
          var flare=g.createRadialGradient(ev.x,y,2,ev.x,y,radius);
          flare.addColorStop(0,"#FFF4D9");flare.addColorStop(0.28,"#FFBD65");
          flare.addColorStop(0.7,"rgba(255,83,129,0.33)");flare.addColorStop(1,"rgba(255,83,129,0)");
          g.fillStyle=flare;g.beginPath();g.arc(ev.x,y,radius,0,Math.PI*2);g.fill();
          g.strokeStyle="#FFE7B5";g.lineWidth=3;g.beginPath();g.arc(ev.x,y,radius*.83,0,Math.PI*2);g.stroke();
          g.globalAlpha=0.94;g.font="700 14px system-ui";g.textAlign="center";g.textBaseline="middle";
          g.fillStyle="#161B35";g.fillText(ctx.t("nova"),ev.x,y-45,180);
          g.fillStyle="#FFF8DC";g.fillText(ctx.t("nova"),ev.x,y-46,180);
        }
        if(t>=0){
          for(var j=0;j<ev.fragments.length;j++){
            var f=ev.fragments[j];
            if(!rules.shardOnScreen(f,t,W))continue;
            var tx=f.x+f.vx*t,ty=f.y+f.vy*t-camY;
            if(ty < -60 || ty > H+60) continue;
            g.globalAlpha=Math.min(1,Math.max(0,(rules.shardLife-t)*3));
            if(!reduced){
              g.strokeStyle="#FFA068";g.lineWidth=f.r*.72;g.beginPath();g.moveTo(tx-f.vx*.063,ty-f.vy*.063);g.lineTo(tx,ty);g.stroke();
            }
            g.fillStyle=j%3===0?"#FFCF79":"#FFF1BB";
            g.beginPath();g.arc(tx,ty,f.r,0,Math.PI*2);g.fill();
          }
        }
        g.restore();
      }
      function crossRows(prevX, prevY, prevR) {
        if (d.y <= prevY) return;
        for (var i = 0; i < rows.length; i++) {
          var row = rows[i];
          var plane = row.y - prevR;
          if (row.crossed || prevY > plane || d.y < plane) continue;
          row.crossed = true;
          var fraction = (plane - prevY) / (d.y - prevY);
          var x = prevX + (d.x - prevX) * fraction;
          if (!rules.overlaps(x, prevR, row.pieces)) continue;
          water = rules.remainingAfterSkim(water);
          floats.push({x:d.x, y:d.y-24, text:ctx.t("skim"), life:1.3, color:"#FFCB95"});
          ctx.sound("pop");
          spawnParticles(d.x, d.y, "#BFE9FF", 6, 90, 200);
        }
      }
      function distToLedge(L) {
        var nx = clamp(d.x, L.x, L.x + L.w);
        var ny = clamp(d.y, L.y, L.y + L.h);
        var dx = d.x - nx, dy = d.y - ny;
        return Math.sqrt(dx * dx + dy * dy);
      }
      function inSteamJet() {
        for (var i = 0; i < vents.length; i++) {
          var v = vents[i];
          if (Math.abs(d.x - v.x) < v.w / 2 + d.r * 0.4 && d.y < v.y + 4 && d.y > v.y - v.h) return true;
        }
        return false;
      }

      function finish() {
        if (finished) return;
        finished = true;
        var m = depthM();
        var s = scoreNow();
        ctx.setScore(s);
        var st = m >= 1600 ? 3 : m >= 900 ? 2 : m >= 400 ? 1 : 0;
        ctx.end(s, { won: st > 0, stars: st, cause: { title: ctx.t(state === "swallowAnim" ? "swallowed" : "evaporated") } });
      }

      function updateParticles(dt) {
        for (var i = particles.length - 1; i >= 0; i--) {
          var p = particles[i];
          p.vy += p.grav * dt;
          p.x += p.vx * dt;
          p.y += p.vy * dt;
          p.life -= dt;
          if (p.life <= 0) particles.splice(i, 1);
        }
        for (i = floats.length - 1; i >= 0; i--) {
          floats[i].y -= 30 * dt;
          floats[i].life -= dt;
          if (floats[i].life <= 0) floats.splice(i, 1);
        }
      }

      function update(dt) {
        time += dt;
        var i, hz;

        if (state === "evapAnim") {
          animT += dt;
          if (ctx.rng() < dt * 16) spawnParticles(d.x, d.y - 8, "rgba(255,255,255,0.9)", 2, 50, -40);
          if (animT >= 0.9) finish();
          updateParticles(dt);
          syncHud();
          return;
        }
        if (state === "swallowAnim") {
          animT += dt;
          if (swallowedBy) {
            var dx = swallowedBy.x - d.x, dy = swallowedBy.y - d.y;
            var dist = Math.max(1, Math.sqrt(dx * dx + dy * dy));
            var pull = 260 + animT * 500;
            d.vx += (dx / dist) * pull * dt - dy / dist * 180 * dt; // spiral in
            d.vy += (dy / dist) * pull * dt + dx / dist * 180 * dt;
            d.x += d.vx * dt;
            d.y += d.vy * dt;
            d.r = Math.max(2, d.r - 14 * dt);
          }
          if (animT >= 1.0) finish();
          updateParticles(dt);
          syncHud();
          return;
        }

        elapsed += dt;
        if (effect && elapsed >= effectUntil) effect = null;
        var diff = difficulty();

        // Gentle evaporation pressure grows with depth.
        water -= (0.19 + diff * 0.34) * dt;

        // Heat from nearby rock and steam drains water faster.
        var heatRate = 0;
        for (i = 0; i < ledges.length; i++) {
          var dd = distToLedge(ledges[i]);
          if (dd < 54) heatRate += (1 - dd / 54) * 2.4;
        }
        var steam = inSteamJet();
        if (steam) heatRate += 2.4;
        if (heatRate > 0) water -= heatRate * dt;
        water = clamp(water, 0, 100);
        d.r = 9 + water * 0.07; // droplet size shows remaining water (9–16)

        // Steering.
        var screenY = d.y - camY;
        var slow = ctx.keys.up, fast = ctx.keys.down;
        if (ctx.keys.left) d.vx -= 700 * dt;
        if (ctx.keys.right) d.vx += 700 * dt;
        if (pointerDown) {
          var pdx = pointerX - d.x;
          if (Math.abs(pdx) > 8) d.vx += (pdx > 0 ? 1 : -1) * 700 * dt;
          if (pointerY < screenY - 50) slow = true;
          else if (pointerY > screenY + 50) fast = true;
        }
        d.vx *= Math.exp(-3.5 * dt);

        var baseFall = 88 + diff * 55;
        var targetFall = rules.speed(slow ? 34 : fast ? 195 + diff * 60 : baseFall, effect);
        d.vy += (targetFall - d.vy) * Math.min(1, 3.2 * dt);
        if (steam) d.vy = Math.max(d.vy - 320 * dt, -145);

        // Black-hole gravity.
        for (i = 0; i < hazards.length; i++) {
          hz = hazards[i];
          if (hz.kind !== "hole") continue;
          var hdx = hz.x - d.x, hdy = hz.y - d.y;
          var hd = Math.sqrt(hdx * hdx + hdy * hdy);
          if (hd < hz.pullR && hd > 1) {
            var pull = (1 - hd / hz.pullR) * 520;
            d.vx += (hdx / hd) * pull * dt;
            d.vy += (hdy / hd) * pull * dt;
          }
          if (hd < hz.r + d.r * 0.4) {
            state = "swallowAnim";
            animT = 0;
            swallowedBy = hz;
            ctx.sound("hit");
            syncHud();
            return;
          }
        }

        var prevX = d.x, prevY = d.y, prevR = d.r;
        d.x += d.vx * dt;
        d.y += d.vy * dt;
        if (d.x < d.r + 6) { d.x = d.r + 6; d.vx = Math.abs(d.vx) * 0.5; }
        if (d.x > W - d.r - 6) { d.x = W - d.r - 6; d.vx = -Math.abs(d.vx) * 0.5; }
        if (d.y < camY + 30) { d.y = camY + 30; if (d.vy < 0) d.vy = 0; }

        crossRows(prevX, prevY, prevR);
        updateSpecial(dt, prevX, prevY);

        // Camera follows; world generates endlessly below.
        var targetCam = d.y - H * 0.42;
        camY += (targetCam - camY) * Math.min(1, 5 * dt);
        if (genY < camY + H + 600) {
          genChunk(genY, camY + H + 1200);
          genY = camY + H + 1200;
        }
        // Prune far-above objects.
        ledges = ledges.filter(function (L) { return L.y + L.h > camY - 200; });
        rows = rows.filter(function(row) { return row.y + row.h > camY - 200; });
        vents = vents.filter(function (v) { return v.y > camY - 200; });
        clouds = clouds.filter(function (c) { return c.y > camY - 200; });

        // Spawning.
        hazardTimer -= dt;
        if (hazardTimer <= 0) {
          spawnHazard();
          hazardTimer = Math.max(0.85, 2.1 - diff * 1.1) * (0.7 + ctx.rng() * 0.6);
        }

        // Drops.
        for (i = drops.length - 1; i >= 0; i--) {
          var dr = drops[i];
          var ddx = dr.x - d.x, ddy = dr.y - d.y;
          if (ddx * ddx + ddy * ddy < (dr.r + d.r + 3) * (dr.r + d.r + 3)) {
            if (dr.kind === "water") addWater(dr.value, dr.x, dr.y);
            else {
              effect = dr.kind;
              effectUntil = elapsed + rules.effectDuration;
              floats.push({ x: dr.x, y: dr.y - 22, text: ctx.t(effect), life: 1.3,
                color: effect === "boost" ? "#FFD47D" : "#D4D3FF" });
            }
            ctx.sound("pickup");
            spawnParticles(dr.x, dr.y, "#BFE9FF", 7, 80, 160);
            drops.splice(i, 1);
          } else if (dr.y < camY - 70) {
            drops.splice(i, 1);
          }
        }

        // Hazards.
        for (i = hazards.length - 1; i >= 0; i--) {
          hz = hazards[i];
          var oldHX = hz.x, oldHY = hz.y;
          hz.x += hz.vx * dt;
          hz.y += (hz.vy || 0) * dt;
          if (hz.kind === "sun") hz.y += Math.sin(time * 1.6 + hz.phase) * 14 * dt;
          if (hz.kind === "rock") hz.rot += hz.vr * dt;
          var hx = hz.x - d.x, hy = hz.y - d.y;
          var hd2 = hx * hx + hy * hy;
          if (hz.kind === "sun") {
            var aura = hz.r + 46;
            if (hd2 < aura * aura) {
              water -= 4.5 * dt; // scorching heat nearby
              if (ctx.rng() < dt * 6) spawnParticles(d.x, d.y - 6, "rgba(255,255,255,0.85)", 1, 40, -50);
            }
          }
          var hitR = hz.r + d.r * 0.8;
          if (hz.kind !== "hole" && rules.swept(prevX-oldHX, prevY-oldHY, -hx, -hy, hitR)) {
            var dmg = hz.kind === "sun" ? 8 : hz.kind === "meteor" ? 10 : 6;
            addWater(-dmg, d.x, d.y);
            ctx.sound("hit");
            spawnParticles(d.x, d.y, hz.kind === "sun" ? "#FFD27A" : "#FFB37A", 10, 110, 200);
            d.vx += (d.x < hz.x ? -1 : 1) * 130; // knocked aside
            hazards.splice(i, 1);
            continue;
          }
          if (hz.x < -120 || hz.x > W + 120 || hz.y > camY + H + 240 || hz.y < camY - 300) hazards.splice(i, 1);
        }

        if (water <= 0) {
          water = 0;
          state = "evapAnim";
          animT = 0;
          ctx.sound("hit");
          spawnParticles(d.x, d.y, "rgba(255,255,255,0.9)", 18, 90, -40);
        }

        updateParticles(dt);
        syncHud();
      }

      function drawBackground() {
        var f = difficulty();
        var grad = g.createLinearGradient(0, 0, 0, H);
        grad.addColorStop(0, "rgb(" + Math.round(20 + f * 38) + "," + Math.round(30 + f * 6) + "," + Math.round(74 - f * 10) + ")");
        grad.addColorStop(1, "rgb(" + Math.round(35 - f * 15) + "," + Math.round(57 + f * 23) + "," + Math.round(108 - f * 18) + ")");
        g.fillStyle = grad;
        g.fillRect(0, 0, W, H);
        g.fillStyle = "#FFE9B0";
        g.globalAlpha = Math.max(0, 0.9 - f * 1.2);
        for (var i = 0; i < bgStars.length; i++) {
          var s = bgStars[i];
          var sy = ((s.y - camY * 0.3) % H + H) % H;
          g.beginPath();
          g.arc(s.x, sy, s.r, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        for (i = 0; i < clouds.length; i++) {
          var c = clouds[i];
          var cy = c.y - camY;
          if (cy < -60 || cy > H + 60) continue;
          var cx = c.x + Math.sin(time * 0.2 + c.y) * 8;
          g.fillStyle = "rgba(255,255,255," + c.a.toFixed(2) + ")";
          g.beginPath();
          g.ellipse(cx, cy, c.s, c.s * 0.35, 0, 0, 6.29);
          g.fill();
          g.beginPath();
          g.ellipse(cx + c.s * 0.5, cy + 4, c.s * 0.7, c.s * 0.28, 0, 0, 6.29);
          g.fill();
        }
      }

      function drawLedgesAndVents() {
        var i;
        for (i = 0; i < ledges.length; i++) {
          var L = ledges[i];
          var sy = L.y - camY;
          if (sy < -60 || sy > H + 60) continue;
          g.fillStyle = "rgba(255,120,50," + (0.10 + 0.05 * Math.sin(time * 3 + L.y)).toFixed(2) + ")";
          g.beginPath();
          g.ellipse(L.x + L.w / 2, sy + L.h + 8, L.w / 2, 12, 0, 0, 6.29);
          g.fill();
          var grad = g.createLinearGradient(0, sy, 0, sy + L.h);
          grad.addColorStop(0, "#8A5A33");
          grad.addColorStop(1, "#5E3A1F");
          g.fillStyle = grad;
          rr(L.x, sy, L.w, L.h, 9);
          g.fill();
          g.strokeStyle = "#3E2712";
          g.lineWidth = 2;
          rr(L.x, sy, L.w, L.h, 9);
          g.stroke();
          g.fillStyle = "#C08A4E";
          rr(L.x, sy, L.w, 6, 3);
          g.fill();
          g.strokeStyle = "rgba(255,150,60," + (0.55 + 0.35 * Math.sin(time * 4 + L.x)).toFixed(2) + ")";
          g.lineWidth = 2;
          g.beginPath();
          g.moveTo(L.x + L.w * 0.25, sy + 6);
          g.lineTo(L.x + L.w * 0.32, sy + L.h - 5);
          g.moveTo(L.x + L.w * 0.62, sy + 5);
          g.lineTo(L.x + L.w * 0.56, sy + L.h - 6);
          g.stroke();
        }
        for (i = 0; i < vents.length; i++) {
          var v = vents[i];
          var vy = v.y - camY;
          if (vy < -260 || vy > H + 60) continue;
          g.fillStyle = "rgba(255,255,255,0.05)";
          g.fillRect(v.x - v.w / 2, vy - v.h, v.w, v.h);
          for (var k = 0; k < 6; k++) {
            var rise = (time * 42 + k * 36 + v.phase * 40) % v.h;
            var py = vy - rise;
            var a = 0.28 * (1 - rise / v.h);
            g.fillStyle = "rgba(255,255,255," + a.toFixed(2) + ")";
            g.beginPath();
            g.ellipse(v.x + Math.sin(time * 2 + k * 1.7 + v.phase) * 5, py, 12 + rise * 0.05, 8 + rise * 0.03, 0, 0, 6.29);
            g.fill();
          }
          g.fillStyle = "#4A2E18";
          g.beginPath();
          g.moveTo(v.x - 12, vy + 2);
          g.lineTo(v.x - 5, vy - 8);
          g.lineTo(v.x + 5, vy - 8);
          g.lineTo(v.x + 12, vy + 2);
          g.closePath();
          g.fill();
        }
      }

      function drawDrops() {
        for (var i = 0; i < drops.length; i++) {
          var dr = drops[i];
          var y = dr.y - camY;
          if (y < -30 || y > H + 30) continue;
          var r = dr.r;
          if (dr.kind !== "water") {
            g.fillStyle = dr.kind === "boost" ? "#FFCE69" : "#C6BEFF";
            g.beginPath(); g.arc(dr.x, y, r, 0, Math.PI * 2); g.fill();
            g.fillStyle = "#10152B"; g.textAlign = "center"; g.textBaseline = "middle";
            g.font = "bold 15px system-ui"; g.fillText(dr.kind === "boost" ? "▼" : "▲", dr.x, y + 1);
            continue;
          }
          var grad = g.createRadialGradient(dr.x - r * 0.3, y - r * 0.4, 1, dr.x, y, r * 1.3);
          grad.addColorStop(0, "#EAF9FF");
          grad.addColorStop(1, "#5BB8EE");
          g.fillStyle = grad;
          g.shadowBlur = 8;
          g.shadowColor = "rgba(140,220,255,0.8)";
          g.beginPath();
          g.moveTo(dr.x, y - r * 1.25);
          g.bezierCurveTo(dr.x + r * 0.85, y - r * 0.3, dr.x + r, y + r * 0.3, dr.x + r, y + r * 0.45);
          g.arc(dr.x, y + r * 0.45, r, 0, Math.PI, false);
          g.bezierCurveTo(dr.x - r, y + r * 0.3, dr.x - r * 0.85, y - r * 0.3, dr.x, y - r * 1.25);
          g.closePath();
          g.fill();
          g.shadowBlur = 0;
        }
      }

      function drawHazards() {
        for (var i = 0; i < hazards.length; i++) {
          var hz = hazards[i];
          var y = hz.y - camY;
          if (y < -140 || y > H + 140) continue;
          if (hz.kind === "sun") {
            var pulse = 1 + 0.08 * Math.sin(time * 4 + hz.phase);
            g.save();
            g.translate(hz.x, y);
            g.rotate(time * 0.4 + hz.phase);
            g.fillStyle = "rgba(255,190,60,0.85)";
            for (var k = 0; k < 8; k++) {
              g.rotate(Math.PI / 4);
              g.beginPath();
              g.moveTo(hz.r * pulse, -4);
              g.lineTo(hz.r * 1.55 * pulse, 0);
              g.lineTo(hz.r * pulse, 4);
              g.closePath();
              g.fill();
            }
            g.restore();
            var sg = g.createRadialGradient(hz.x, y, 2, hz.x, y, hz.r * 1.2);
            sg.addColorStop(0, "#FFF3B0");
            sg.addColorStop(0.6, "#FFD23F");
            sg.addColorStop(1, "#F59E0B");
            g.fillStyle = sg;
            g.shadowBlur = 22;
            g.shadowColor = "rgba(255,190,60,0.9)";
            g.beginPath();
            g.arc(hz.x, y, hz.r * pulse, 0, 6.29);
            g.fill();
            g.shadowBlur = 0;
            g.fillStyle = "rgba(255,120,50,0.18)";
            g.beginPath();
            g.arc(hz.x, y, hz.r + 46, 0, 6.29);
            g.fill();
          } else if (hz.kind === "meteor") {
            var ang = Math.atan2(hz.vy, hz.vx);
            g.save();
            g.translate(hz.x, y);
            g.rotate(ang);
            var tail = Math.hypot(hz.vx, hz.vy) * 0.27;
            var tg = g.createLinearGradient(-tail, 0, 0, 0);
            tg.addColorStop(0, "rgba(255,140,60,0)");
            tg.addColorStop(1, "rgba(255,170,80,0.85)");
            g.fillStyle = tg;
            g.beginPath();
            g.moveTo(-tail, 0);
            g.lineTo(0, -hz.r * 0.8);
            g.lineTo(0, hz.r * 0.8);
            g.closePath();
            g.fill();
            g.fillStyle = "#7A4A2B";
            g.beginPath();
            g.arc(0, 0, hz.r, 0, 6.29);
            g.fill();
            g.fillStyle = "#A06A3F";
            g.beginPath();
            g.arc(-3, -3, hz.r * 0.45, 0, 6.29);
            g.fill();
            g.restore();
          } else if (hz.kind === "rock") {
            g.save();
            g.translate(hz.x, y);
            g.rotate(hz.rot);
            g.fillStyle = "#6B7280";
            g.beginPath();
            var pts = 7;
            for (var p = 0; p < pts; p++) {
              var a2 = (p / pts) * 6.283;
              var rad = hz.r * (0.78 + 0.22 * Math.sin(p * 2.7 + hz.r));
              var px = Math.cos(a2) * rad, py = Math.sin(a2) * rad;
              if (p === 0) g.moveTo(px, py); else g.lineTo(px, py);
            }
            g.closePath();
            g.fill();
            g.strokeStyle = "#374151";
            g.lineWidth = 2;
            g.stroke();
            g.fillStyle = "#9CA3AF";
            g.beginPath();
            g.arc(-hz.r * 0.25, -hz.r * 0.2, hz.r * 0.3, 0, 6.29);
            g.fill();
            g.restore();
          } else if (hz.kind === "hole") {
            // Gravity zone hint.
            g.strokeStyle = "rgba(167,139,250,0.25)";
            g.setLineDash([6, 8]);
            g.lineWidth = 1.5;
            g.beginPath();
            g.arc(hz.x, y, hz.pullR, 0, 6.29);
            g.stroke();
            g.setLineDash([]);
            // Accretion swirl.
            g.save();
            g.translate(hz.x, y);
            g.rotate(time * 2.2 + hz.phase);
            g.strokeStyle = "rgba(196,181,253,0.85)";
            g.lineWidth = 4;
            g.beginPath();
            g.ellipse(0, 0, hz.r * 1.9, hz.r * 0.62, 0, 0, 6.29);
            g.stroke();
            g.strokeStyle = "rgba(147,197,253,0.6)";
            g.lineWidth = 2.5;
            g.beginPath();
            g.ellipse(0, 0, hz.r * 2.4, hz.r * 0.8, 0, 0, 6.29);
            g.stroke();
            g.restore();
            g.fillStyle = "#05030A";
            g.shadowBlur = 18;
            g.shadowColor = "rgba(124,58,237,0.9)";
            g.beginPath();
            g.arc(hz.x, y, hz.r, 0, 6.29);
            g.fill();
            g.shadowBlur = 0;
          }
        }
      }

      function drawDroplet() {
        var x = d.x, y = d.y - camY;
        var scale = 1;
        if (state === "evapAnim") scale = Math.max(0, 1 - animT * 1.1);
        if (scale <= 0.02) return;
        var r = d.r * scale;
        g.save();
        g.translate(x, y);
        var grad = g.createRadialGradient(-r * 0.3, -r * 0.4, 2, 0, 0, r * 1.3);
        grad.addColorStop(0, "#DFF6FF");
        grad.addColorStop(0.55, "#7AC7F2");
        grad.addColorStop(1, "#3FA7E0");
        g.fillStyle = grad;
        g.shadowBlur = 12;
        g.shadowColor = "rgba(120,200,255,0.7)";
        g.beginPath();
        g.moveTo(0, -r * 1.3);
        g.bezierCurveTo(r * 0.9, -r * 0.4, r, r * 0.3, r, r * 0.45);
        g.arc(0, r * 0.45, r, 0, Math.PI, false);
        g.bezierCurveTo(-r, r * 0.3, -r * 0.9, -r * 0.4, 0, -r * 1.3);
        g.closePath();
        g.fill();
        g.shadowBlur = 0;
        g.fillStyle = "rgba(255,255,255,0.75)";
        g.beginPath();
        g.ellipse(-r * 0.38, -r * 0.25, r * 0.16, r * 0.26, -0.4, 0, 6.29);
        g.fill();
        var blink = time % 3.4 < 0.12;
        g.strokeStyle = "#14425E";
        g.fillStyle = "#14425E";
        g.lineWidth = 1.8;
        if (blink) {
          g.beginPath();
          g.moveTo(-r * 0.42, r * 0.05); g.lineTo(-r * 0.18, r * 0.05);
          g.moveTo(r * 0.18, r * 0.05); g.lineTo(r * 0.42, r * 0.05);
          g.stroke();
        } else {
          g.beginPath(); g.arc(-r * 0.3, r * 0.05, r * 0.09, 0, 6.29); g.fill();
          g.beginPath(); g.arc(r * 0.3, r * 0.05, r * 0.09, 0, 6.29); g.fill();
        }
        if (water > 55) {
          g.beginPath();
          g.arc(0, r * 0.28, r * 0.24, 0.15 * Math.PI, 0.85 * Math.PI);
          g.stroke();
        } else if (water > 28) {
          g.beginPath();
          g.arc(0, r * 0.42, r * 0.11, 0, 6.29);
          g.stroke();
        } else {
          g.beginPath();
          g.moveTo(-r * 0.2, r * 0.48);
          g.quadraticCurveTo(-r * 0.07, r * 0.36, 0, r * 0.48);
          g.quadraticCurveTo(r * 0.07, r * 0.6, r * 0.2, r * 0.48);
          g.stroke();
        }
        g.globalAlpha = 0.45;
        g.fillStyle = "#FF9E9E";
        g.beginPath(); g.arc(-r * 0.52, r * 0.32, r * 0.13, 0, 6.29); g.fill();
        g.beginPath(); g.arc(r * 0.52, r * 0.32, r * 0.13, 0, 6.29); g.fill();
        g.globalAlpha = 1;
        g.restore();
      }

      function drawHud() {
        g.textAlign = "left";
        g.textBaseline = "middle";
        g.font = "700 13px system-ui, sans-serif";
        g.fillStyle = "#FFFFFF";
        g.fillText(ctx.t("water"), 16, 20);
        g.fillStyle = "rgba(0,0,0,0.4)";
        rr(16, 28, 230, 16, 8);
        g.fill();
        var wc = water > 50 ? "#38BDF8" : water > 25 ? "#FACC15" : "#F87171";
        if (water > 0.5) {
          g.fillStyle = wc;
          rr(16, 28, 230 * water / 100, 16, 8);
          g.fill();
        }
        g.strokeStyle = "rgba(255,255,255,0.4)";
        g.lineWidth = 1.5;
        rr(16, 28, 230, 16, 8);
        g.stroke();
        g.fillStyle = "#FFFFFF";
        g.font = "700 15px system-ui, sans-serif";
        g.fillText(percent() + (ctx.lang === "fr" ? " %" : "%"), 254, 37);
        // Depth readout top-right.
        g.textAlign = "right";
        g.font = "700 16px system-ui, sans-serif";
        g.fillStyle = "#DFF6FF";
        g.fillText(depthM() + " m", W - 16, 24);
        g.font = "600 11px system-ui, sans-serif";
        g.fillStyle = "rgba(223,246,255,0.75)";
        g.fillText(ctx.t("depth"), W - 16, 42);
        if (water < 25 && state === "play") {
          g.strokeStyle = "rgba(255,80,60," + (0.25 + 0.2 * Math.sin(time * 6)).toFixed(2) + ")";
          g.lineWidth = 10;
          g.strokeRect(5, 5, W - 10, H - 10);
        }
      }

      function draw() {
        drawBackground();
        drawLedgesAndVents();
        drawDrops();
        drawHazards();
        drawSpecial();
        g.textAlign = "center"; g.textBaseline = "middle"; g.font = "700 11px system-ui, sans-serif";
        for (var k = 0; k < hazards.length; k++) {
          var hz = hazards[k], hy = hz.y - camY + hz.r + 15;
          if (hz.x < 12 || hz.x > W - 12 || hy < 60 || hy > H - 10) continue;
          g.fillStyle = "#11182A"; g.fillText(hz.name, clamp(hz.x, 75, W - 75), hy + 1, 145);
          g.fillStyle = "#FFF3D9"; g.fillText(hz.name, clamp(hz.x, 75, W - 75), hy, 145);
        }
        drawDroplet();
        var i;
        for (i = 0; i < particles.length; i++) {
          var p = particles[i];
          g.globalAlpha = clamp(p.life / p.maxLife, 0, 1);
          g.fillStyle = p.color;
          g.beginPath();
          g.arc(p.x, p.y - camY, p.r, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.font = "700 16px system-ui, sans-serif";
        for (i = 0; i < floats.length; i++) {
          g.globalAlpha = clamp(floats[i].life, 0, 1);
          g.fillStyle = floats[i].color;
          g.fillText(floats[i].text, floats[i].x, floats[i].y - camY);
        }
        g.globalAlpha = 1;
        drawHud();
        if (state !== "play") {
          var msg = ctx.t(state === "swallowAnim" ? "swallowed" : "evaporated");
          g.font = "700 20px system-ui, sans-serif";
          var tw = g.measureText(msg).width;
          var pw = tw + 44, ph = 42, px = W / 2 - pw / 2, py = H * 0.4;
          g.fillStyle = "rgba(11,16,38,0.8)";
          rr(px, py, pw, ph, 21);
          g.fill();
          g.strokeStyle = "rgba(140,220,255,0.7)";
          g.lineWidth = 1.5;
          rr(px, py, pw, ph, 21);
          g.stroke();
          g.fillStyle = "#DFF6FF";
          g.textAlign = "center";
          g.fillText(msg, W / 2, py + ph / 2 + 1);
        }
      }

      ctx.onPointer(function (e) {
        if (!alive || finished) return;
        if (e.type === "down") {
          pointerDown = true;
          pointerX = e.x;
          pointerY = e.y;
        } else if (e.type === "move") {
          if (pointerDown) { pointerX = e.x; pointerY = e.y; }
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
          water = 100;
          camY = 0;
          state = "play";
          animT = 0;
          swallowedBy = null;
          pointerDown = false;
          lastScore = -1;
          lastLevel = "";
          nextGate = 235; nextLoot = 130; lastGap = W / 2;
          terrainRng = rules.random(Math.floor(ctx.rng() * 4294967296));
          lootRng = rules.random(Math.floor(ctx.rng() * 4294967296));
          encounterRng = rules.random(Math.floor(ctx.rng() * 4294967296));
          spaceRng = rules.random(Math.floor(ctx.rng() * 4294967296));
          special = null; nextKind = "nova"; orbitCount = 0; nextSpecial = 36 + Math.floor(spaceRng()*11);
          effect = null; effectUntil = 0;
          hazardTimer = 1.4;
          d = { x: W / 2, y: START_Y, vx: 0, vy: 0, r: 16 };
          ledges = []; rows = []; vents = []; clouds = [];
          drops = []; hazards = []; particles = []; floats = [];
          bgStars = [];
          for (var i = 0; i < 60; i++) {
            bgStars.push({ x: ctx.rng() * W, y: ctx.rng() * H, r: 0.8 + ctx.rng() * 1.4 });
          }
          genChunk(235, H + 1200);
          genY = H + 1200;
          ctx.setScore(0);
          syncHud();
          ctx.touchButtons([
            { id: "left", label: "◀", key: "left" },
            { id: "up", label: "▲", key: "up" },
            { id: "down", label: "▼", key: "down" },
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
