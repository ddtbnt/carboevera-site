/* CarboEvera — Primeval Drop (Hydra). Endless descent edition.
   The droplet starts with 100% water. Collect small droplets (+1–5%),
   dodge suns, meteors, flying rocks and black holes that drain your water.
   At 0% you evaporate; stray too close to a black hole and you are swallowed. */
(function () {
  "use strict";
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
        minusWater: "−{n}%",
        slow: "SLOW ▲", fast: "FAST ▼", slowAria: "Decrease speed: fall slowly", fastAria: "Increase speed: fall faster", gulp: "GULP! 😋", burp: "BURP! 💨"
      },
      vi: {
        water: "Nước còn",
        depth: "Độ sâu",
        hotText: "Nóng quá!",
        evaporated: "Bốc hơi mất rồi…",
        swallowed: "Bị hố đen nuốt chửng!",
        plusWater: "+{n}% nước",
        minusWater: "−{n}%",
        slow: "CHẬM ▲", fast: "NHANH ▼", slowAria: "Giảm tốc độ: rơi chậm lại", fastAria: "Tăng tốc độ: rơi nhanh hơn", gulp: "ỰC! 😋", burp: "Ợ! 💨"
      },
      fr: {
        water: "Eau restante",
        depth: "Profondeur",
        hotText: "Chaud !",
        evaporated: "Évaporée…",
        swallowed: "Avalée par le trou noir !",
        plusWater: "+{n} % d’eau",
        minusWater: "−{n} %",
        slow: "LENT ▲", fast: "VITE ▼", slowAria: "Réduire la vitesse : tomber lentement", fastAria: "Augmenter la vitesse : tomber plus vite", gulp: "GLOUP ! 😋", burp: "ROTS ! 💨"
      }
    },
    rules: {
      en: "<p>Hydra's droplet falls forever toward the heart of young Earth. You begin with <b>100% water</b> — how deep can you go?</p><p><b>Controls:</b> Steer with <b>◀ ▶</b>, drag on the canvas, or use the touch buttons. Press <b>▲</b> to fall slowly and <b>▼</b> to fall faster.</p><p>Catch the <b>small droplets</b> drifting down: each one gives back <b>1–5% water</b>. But beware the hazards swimming across your path: <b>suns</b> scorch you with heat, <b>meteors</b> and <b>flying rocks</b> knock water out of you, hot ledges zigzag across your path — thread the gap they leave; you cannot pass through them, and each touch costs a random 1–4% of your water — and <b>black holes</b> pull you in — stray too close and you are swallowed at once! When your water reaches <b>0%</b>, the droplet evaporates and the journey ends.</p><p><b>Stars:</b> reach 400 m for 1 star, 900 m for 2 stars, and 1,600 m for 3 stars. The deeper you fall, the faster and hotter it gets!</p>",
      vi: "<p>Giọt nước của Hydra rơi mãi xuống lòng Trái Đất trẻ. Bạn bắt đầu với <b>100% nước</b> — bạn xuống được sâu tới đâu?</p><p><b>Điều khiển:</b> Lái bằng phím <b>◀ ▶</b>, kéo trên màn hình, hoặc dùng các nút cảm ứng. Nhấn <b>▲</b> để rơi chậm và <b>▼</b> để rơi nhanh hơn.</p><p>Hãy hứng những <b>giọt nước nhỏ</b> trôi xuống: mỗi giọt hồi lại <b>1–5% nước</b>. Nhưng hãy coi chừng những hiểm họa bơi ngang đường rơi: <b>mặt trời</b> thiêu nóng bạn, <b>thiên thạch</b> và <b>đá bay</b> hất văng nước của bạn, gờ đá nóng xếp ziczac chắn đường — hãy luồn qua khe chúng chừa lại; bạn không đi xuyên qua thanh được, mỗi lần chạm thanh bị trừ ngẫu nhiên 1–4% nước — còn <b>hố đen</b> sẽ hút bạn vào — đến quá gần là bị nuốt chửng ngay! Khi nước còn <b>0%</b>, giọt nước bốc hơi và hành trình kết thúc.</p><p><b>Sao:</b> xuống tới 400 m được 1 sao, 900 m được 2 sao, 1.600 m được 3 sao. Càng xuống sâu, càng nhanh và càng nóng!</p>",
      fr: "<p>La gouttelette d’Hydra tombe sans fin vers le cœur de la jeune Terre. Tu commences avec <b>100 % d’eau</b> — jusqu’où descendras-tu ?</p><p><b>Commandes :</b> dirige-la avec <b>◀ ▶</b>, fais glisser ton doigt sur l’écran ou utilise les boutons tactiles. Appuie sur <b>▲</b> pour tomber lentement et sur <b>▼</b> pour tomber plus vite.</p><p>Attrape les <b>petites gouttelettes</b> qui descendent : chacune rend <b>1 à 5 % d’eau</b>. Mais attention aux dangers qui traversent ton chemin : les <b>soleils</b> te brûlent, les <b>météorites</b> et les <b>rochers volants</b> te font perdre de l’eau, les rebords chauds zigzaguent sur ton chemin — glisse-toi dans le passage qu’ils laissent ; tu ne peux pas les traverser, et chaque contact coûte de 1 à 4 % d’eau au hasard — et les <b>trous noirs</b> t’attirent — trop près, et tu es avalée d’un coup ! Quand ton eau tombe à <b>0 %</b>, la gouttelette s’évapore et le voyage se termine.</p><p><b>Étoiles :</b> 400 m pour 1 étoile, 900 m pour 2 étoiles, 1 600 m pour 3 étoiles. Plus tu descends, plus c’est rapide et chaud !</p>"
    },
    create: function (ctx) {
      var g = ctx.g, W = ctx.W, H = ctx.H;
      var alive = true, finished = false;
      var time = 0, elapsed = 0;
      var START_Y = 70;
      var d = null;
      var ledges = [], vents = [], clouds = [], bgStars = [];
      var drops = [], hazards = [], particles = [], floats = [];
      var water = 100, camY = 0, genY = 0;
      var state = "play"; // play | evapAnim | swallowAnim
      var animT = 0, touchCd = 0, swallowedBy = null;
      var pointerDown = false, pointerX = 0, pointerY = 0;
      var lastScore = -1, lastLevel = "";
      var dropTimer = 0, hazardTimer = 1.2, cometTimer = 0.8;
      var speedMode = 0; // -1 slow, 0 normal, 1 fast
      // Zigzag channel state: the escape gap swings side to side row by row.
      var lastGapC = W / 2, zigDir = 1;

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
        var lv = ctx.t("depth") + ": " + depthM() + " m · " + ctx.t("water") + ": " + Math.round(water) + pctUnit;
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

      // Every barrier row leaves one escape channel for the water: the gap is
      // always >= 198 px wide (droplet diameter <= 32 px) and its centre jumps
      // between the far-left and far-right zones row by row (swing >= ~320 px),
      // so the fall path zigzags hard. Bars tilt steeply down toward the gap,
      // so a droplet resting on a bar rolls toward the opening; falling
      // slowly (▲) gives time to cross. The channel is never closed.
      var GAP_MIN = 150;
      function genChunk(fromY, toY) {
        var y = fromY;
        while (y < toY) {
          var h = 24 + ctx.rng() * 9;
          // Diagonal-symmetric zigzag: each row has one LONG bar and one
          // SHORT bar on opposite walls, offset vertically (the short bar
          // sits lower), and the long side alternates strictly every row.
          // Widths are random; the diagonal gap between the bar tips is
          // 150-240 px, always wide enough for the droplet (<=32 px).
          zigDir = -zigDir; // long side flips every row: true zigzag
          var gapW = GAP_MIN + ctx.rng() * 90; // 150-240
          var longW = W * (0.52 + ctx.rng() * 0.16); // 416-544
          var shortW = W - longW - gapW;
          if (shortW < 70) { shortW = 70 + ctx.rng() * 50; longW = W - shortW - gapW; }
          var diag = 54 + ctx.rng() * 34; // vertical offset: diagonal pair
          var tilt = 0.10 + ctx.rng() * 0.09;
          var leftLong = zigDir < 0;
          if (leftLong) {
            ledges.push({ x: 0, y: y, w: longW, h: h, a: tilt, dir: 1 });
            ledges.push({ x: W - shortW, y: y + diag, w: shortW, h: h, a: -tilt, dir: -1 });
            lastGapC = longW + gapW / 2;
          } else {
            ledges.push({ x: W - longW, y: y, w: longW, h: h, a: -tilt, dir: -1 });
            ledges.push({ x: 0, y: y + diag, w: shortW, h: h, a: tilt, dir: 1 });
            lastGapC = shortW + gapW / 2;
          }
          y += 158 + ctx.rng() * 42; // rows 158-200 apart incl. diagonal drop
        }
        for (var i = 0; i < ledges.length; i++) {
          var L = ledges[i];
          if (L.y >= fromY && L.y < toY && L.w > 90 && ctx.rng() < 0.22) {
            vents.push({ x: L.x + 30 + ctx.rng() * (L.w - 60), y: L.y, h: 190 + ctx.rng() * 80, w: 46, phase: ctx.rng() * 6.28 });
          }
        }
        for (i = 0; i < 4; i++) {
          clouds.push({ x: ctx.rng() * W, y: fromY + ctx.rng() * (toY - fromY), s: 30 + ctx.rng() * 50, a: 0.05 + ctx.rng() * 0.08 });
        }
      }

      function spawnDrop() {
        drops.push({
          x: 30 + ctx.rng() * (W - 60),
          y: camY - 30,
          vy: 55 + ctx.rng() * 40,
          r: 6 + ctx.rng() * 3,
          value: 1 + Math.floor(ctx.rng() * 5), // 1–5%
          wob: ctx.rng() * 6.28
        });
      }
      function spawnHazard() {
        var diff = difficulty();
        var roll = ctx.rng();
        var fromLeft = ctx.rng() < 0.5;
        var y = camY + 40 + ctx.rng() * (H - 120);
        if (roll < 0.16) {
          hazards.push({ kind: "sun", x: fromLeft ? -40 : W + 40, y: y, vx: (fromLeft ? 1 : -1) * (42 + ctx.rng() * 30 + diff * 30), vy: 0, r: 24, phase: ctx.rng() * 6.28 });
        } else if (roll < 0.52) { // comets much more often
          var dir = fromLeft ? 1 : -1;
          hazards.push({ kind: "meteor", x: fromLeft ? -40 : W + 40, y: camY - 20 + ctx.rng() * 80, vx: dir * (190 + ctx.rng() * 90 + diff * 80), vy: 120 + ctx.rng() * 70, r: 13, phase: ctx.rng() * 6.28 });
        } else if (roll < 0.68) {
          hazards.push({ kind: "rock", x: fromLeft ? -40 : W + 40, y: y, vx: (fromLeft ? 1 : -1) * (60 + ctx.rng() * 40 + diff * 40), vy: (ctx.rng() - 0.5) * 30, r: 16 + ctx.rng() * 6, rot: ctx.rng() * 6.28, vr: (ctx.rng() - 0.5) * 2.4 });
        } else if (roll < 0.86) {
          // Supernova shards: bright spinning fragments, plentiful.
          hazards.push({ kind: "shard", x: fromLeft ? -40 : W + 40, y: y, vx: (fromLeft ? 1 : -1) * (95 + ctx.rng() * 80 + diff * 50), vy: (ctx.rng() - 0.3) * 70, r: 11 + ctx.rng() * 7, rot: ctx.rng() * 6.28, vr: (ctx.rng() - 0.5) * 7, phase: ctx.rng() * 6.28 });
        } else {
          hazards.push({ kind: "hole", x: 70 + ctx.rng() * (W - 140), y: camY + H + 60, vx: (ctx.rng() - 0.5) * 24, vy: 0, r: 20, pullR: 120 + ctx.rng() * 110 + diff * 30, strength: 0.3 + ctx.rng() * 1.7, pulse: 0.5 + ctx.rng() * 1.6, phase: ctx.rng() * 6.28 }); // random weak..very strong
        }
      }

      var BONKS = ["💥😵", "🌀😖", "⭐💫", "💦😵‍💫", "🔔😲"];
      function bonk(x, y) {
        ctx.sound("hit"); ctx.sound("pop"); // thud + splash
        floats.push({ x: x, y: y - 34, text: BONKS[Math.floor(ctx.rng() * BONKS.length)], life: 0.9, color: "#FDE68A", size: 26 });
        spawnParticles(x, y, "#FDE68A", 8, 130, 220);
      }
      function touchLedge() {
        if (touchCd > 0) return;
        touchCd = 0.8; // one touch, one penalty — no repeated draining
        addWater(-(1 + Math.floor(ctx.rng() * 4)), d.x, d.y); // random 1-4%
        bonk(d.x, d.y);
        spawnParticles(d.x, d.y, "#BFE9FF", 6, 90, 200);
      }
      // Closest point on a (possibly tilted) ledge to the droplet, in world px.
      function ledgeClosest(L) {
        var a = L.a || 0, cos = Math.cos(a), sin = Math.sin(a);
        var cx = L.x + L.w / 2, cy = L.y + L.h / 2;
        var dx = d.x - cx, dy = d.y - cy;
        var lx = dx * cos + dy * sin, ly = -dx * sin + dy * cos;
        var qx = clamp(lx, -L.w / 2, L.w / 2), qy = clamp(ly, -L.h / 2, L.h / 2);
        return {
          x: cx + qx * cos - qy * sin, y: cy + qx * sin + qy * cos,
          lx: lx, ly: ly, a: a
        };
      }
      function collideLedge(L, dt) {
        var c = ledgeClosest(L);
        var dx = d.x - c.x, dy = d.y - c.y;
        var distSq = dx * dx + dy * dy;
        if (distSq >= d.r * d.r) return;
        var dist = Math.sqrt(distSq);
        if (dist < 0.001) {
          // Centre inside the bar: push out through its top face.
          var delta = -L.h / 2 - d.r - c.ly;
          d.x += delta * Math.sin(c.a);
          d.y += -delta * Math.cos(c.a);
          if (d.vy > 0) d.vy = 0;
          touchLedge();
          return;
        }
        var ux = dx / dist, uy = dy / dist;
        d.x = c.x + ux * d.r;
        d.y = c.y + uy * d.r;
        var vn = d.vx * ux + d.vy * uy;
        // Solid bar: cancel motion into the face (never pass through),
        // keep the tangential part so the droplet slides along the bar,
        // with only a small bounce on a head-on hit.
        if (vn < 0) { d.vx -= 1.25 * vn * ux; d.vy -= 1.25 * vn * uy; }
        if (uy < -0.6) {
          // Resting/sliding on top: roll downhill along the tilt toward the gap.
          var downhill = Math.sin(c.a) >= 0 ? 1 : -1;
          d.vx += downhill * Math.cos(c.a) * 300 * (dt || 0.016);
          if (d.vy > 24) d.vy = 24;
        }
        touchLedge();
      }
      function distToLedge(L) {
        var c = ledgeClosest(L);
        var dx = d.x - c.x, dy = d.y - c.y;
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
        ctx.end(s, { won: st > 0, stars: st });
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
        touchCd -= dt;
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
          if (animT > 0.75 && !swallowedBy.burped) { swallowedBy.burped = true; floats.push({ x: swallowedBy.x, y: swallowedBy.y - 58, text: ctx.t("burp"), life: 0.8, color: "#A7F3D0" }); spawnParticles(swallowedBy.x, swallowedBy.y - 24, "#A7F3D0", 14, 90, -80); }
          if (animT >= 1.45) finish();
          updateParticles(dt);
          syncHud();
          return;
        }

        elapsed += dt;
        var diff = difficulty();

        // Gentle evaporation pressure grows with depth.
        water -= (0.28 + diff * 0.45) * dt;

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
        speedMode = 0;
        if (ctx.keys.left) d.vx -= 700 * dt;
        if (ctx.keys.right) d.vx += 700 * dt;
        if (pointerDown) {
          var pdx = pointerX - d.x;
          if (Math.abs(pdx) > 8) d.vx += (pdx > 0 ? 1 : -1) * 700 * dt;
          if (pointerY < screenY - 50) slow = true;
          else if (pointerY > screenY + 50) fast = true;
        }
        speedMode = slow ? -1 : fast ? 1 : 0;
        d.vx *= Math.exp(-3.5 * dt);

        var baseFall = 88 + diff * 55;
        var targetFall = slow ? 34 : fast ? 195 + diff * 60 : baseFall;
        d.vy += (targetFall - d.vy) * Math.min(1, 3.2 * dt);
        if (steam) d.vy = Math.max(d.vy - 320 * dt, -145);

        // Black-hole gravity.
        for (i = 0; i < hazards.length; i++) {
          hz = hazards[i];
          if (hz.kind !== "hole") continue;
          var hdx = hz.x - d.x, hdy = hz.y - d.y;
          var hd = Math.sqrt(hdx * hdx + hdy * hdy);
          if (hd < hz.pullR && hd > 1) {
            var liveStrength = hz.strength * (0.55 + 0.75 * (0.5 + 0.5 * Math.sin(time * hz.pulse + hz.phase)));
            hz.liveStrength = liveStrength;
            var pull = (1 - hd / hz.pullR) * 560 * liveStrength;
            d.vx += (hdx / hd) * pull * dt;
            d.vy += (hdy / hd) * pull * dt;
          }
          if (hd < hz.r + d.r * 0.4) {
            state = "swallowAnim";
            animT = 0;
            swallowedBy = hz;
            floats.push({ x: hz.x, y: hz.y - 46, text: ctx.t("gulp"), life: 1.4, color: "#FDE68A" });
            spawnParticles(hz.x, hz.y, "#C4B5FD", 22, 150, 0);
            ctx.sound("hit");
            syncHud();
            return;
          }
        }

        // Substep so no frame moves more than ~4 px: the droplet can never
        // tunnel through a barrier — it must slip through the gap.
        var steps = Math.max(1, Math.min(16, Math.ceil(Math.max(Math.abs(d.vx), Math.abs(d.vy)) * dt / 4)));
        var sdt = dt / steps;
        for (var st = 0; st < steps; st++) {
          d.x += d.vx * sdt;
          d.y += d.vy * sdt;
          if (d.x < d.r + 6) { if (Math.abs(d.vx) > 150 && touchCd <= 0) { touchCd = 0.8; bonk(d.x, d.y); } d.x = d.r + 6; d.vx = Math.abs(d.vx) * 0.5; }
          if (d.x > W - d.r - 6) { if (Math.abs(d.vx) > 150 && touchCd <= 0) { touchCd = 0.8; bonk(d.x, d.y); } d.x = W - d.r - 6; d.vx = -Math.abs(d.vx) * 0.5; }
          if (d.y < camY + 30) { d.y = camY + 30; if (d.vy < 0) d.vy = 0; }
          for (i = 0; i < ledges.length; i++) collideLedge(ledges[i], sdt);
        }

        // Camera follows; world generates endlessly below.
        var targetCam = d.y - H * 0.42;
        camY += (targetCam - camY) * Math.min(1, 5 * dt);
        if (genY < camY + H + 600) {
          genChunk(genY, camY + H + 1200);
          genY = camY + H + 1200;
        }
        // Prune far-above objects.
        ledges = ledges.filter(function (L) { return L.y + L.h > camY - 200; });
        vents = vents.filter(function (v) { return v.y > camY - 200; });
        clouds = clouds.filter(function (c) { return c.y > camY - 200; });

        // Spawning.
        dropTimer -= dt;
        if (dropTimer <= 0) {
          spawnDrop();
          if (ctx.rng() < 0.55) spawnDrop(); // water much more plentiful
          dropTimer = 0.32 + ctx.rng() * 0.45;
        }
        cometTimer -= dt;
        if (cometTimer <= 0) {
          // Comets rain straight down the screen, often.
          hazards.push({ kind: "comet", x: 30 + ctx.rng() * (W - 60), y: camY - 50, vx: (ctx.rng() - 0.5) * 60, vy: 270 + ctx.rng() * 160 + diff * 90, r: 9 + ctx.rng() * 4, phase: ctx.rng() * 6.28 });
          if (ctx.rng() < 0.4) hazards.push({ kind: "comet", x: 30 + ctx.rng() * (W - 60), y: camY - 130, vx: (ctx.rng() - 0.5) * 60, vy: 270 + ctx.rng() * 160 + diff * 90, r: 9 + ctx.rng() * 4, phase: ctx.rng() * 6.28 });
          cometTimer = 0.55 + ctx.rng() * 0.7;
        }
        hazardTimer -= dt;
        if (hazardTimer <= 0) {
          spawnHazard();
          hazardTimer = Math.max(0.55, 1.45 - diff * 0.75) * (0.65 + ctx.rng() * 0.55);
        }

        // Drops.
        for (i = drops.length - 1; i >= 0; i--) {
          var dr = drops[i];
          dr.y += dr.vy * dt;
          dr.x += Math.sin(time * 2 + dr.wob) * 12 * dt;
          var ddx = dr.x - d.x, ddy = dr.y - d.y;
          if (ddx * ddx + ddy * ddy < (dr.r + d.r + 3) * (dr.r + d.r + 3)) {
            addWater(dr.value, dr.x, dr.y);
            ctx.sound("pickup");
            spawnParticles(dr.x, dr.y, "#BFE9FF", 7, 80, 160);
            drops.splice(i, 1);
          } else if (dr.y > camY + H + 60) {
            drops.splice(i, 1);
          }
        }

        // Hazards.
        for (i = hazards.length - 1; i >= 0; i--) {
          hz = hazards[i];
          hz.x += hz.vx * dt;
          hz.y += (hz.vy || 0) * dt;
          if (hz.kind === "sun") hz.y += Math.sin(time * 1.6 + hz.phase) * 14 * dt;
          if (hz.kind === "rock" || hz.kind === "shard") hz.rot += hz.vr * dt;
          var hx = hz.x - d.x, hy = hz.y - d.y;
          var hd2 = hx * hx + hy * hy;
          if (hz.kind === "sun") {
            var aura = hz.r + 46;
            if (hd2 < aura * aura) {
              water -= 4.5 * dt; // scorching heat nearby
              if (ctx.rng() < dt * 6) spawnParticles(d.x, d.y - 6, "rgba(255,255,255,0.85)", 1, 40, -50);
            }
          }
          if (hz.kind !== "hole" && hd2 < (hz.r + d.r * 0.8) * (hz.r + d.r * 0.8)) {
            var dmg = hz.kind === "sun" ? 8 : hz.kind === "meteor" ? 10 : hz.kind === "comet" ? 9 : hz.kind === "shard" ? 7 : 6;
            addWater(-dmg, d.x, d.y);
            bonk(d.x, d.y);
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
          g.save();
          g.translate(L.x + L.w / 2, sy + L.h / 2);
          g.rotate(L.a || 0);
          var grad = g.createLinearGradient(0, -L.h / 2, 0, L.h / 2);
          grad.addColorStop(0, "#8A5A33");
          grad.addColorStop(1, "#5E3A1F");
          g.fillStyle = grad;
          rr(-L.w / 2, -L.h / 2, L.w, L.h, 9);
          g.fill();
          g.strokeStyle = "#3E2712";
          g.lineWidth = 2;
          rr(-L.w / 2, -L.h / 2, L.w, L.h, 9);
          g.stroke();
          g.fillStyle = "#C08A4E";
          rr(-L.w / 2, -L.h / 2, L.w, 6, 3);
          g.fill();
          g.strokeStyle = "rgba(255,150,60," + (0.55 + 0.35 * Math.sin(time * 4 + L.x)).toFixed(2) + ")";
          g.lineWidth = 2;
          g.beginPath();
          g.moveTo(-L.w * 0.25, -L.h / 2 + 6);
          g.lineTo(-L.w * 0.18, L.h / 2 - 5);
          g.moveTo(L.w * 0.12, -L.h / 2 + 5);
          g.lineTo(L.w * 0.06, L.h / 2 - 6);
          g.stroke();
          // Bright chevrons at the gap edge point the way through.
          if (L.dir && L.w > 90) {
            g.strokeStyle = "#FFE08A"; g.lineWidth = 3.5; g.lineCap = "round"; g.lineJoin = "round";
            for (var ci = 0; ci < 2; ci++) {
              var cxp = L.dir * (L.w / 2 - 16 - ci * 15);
              g.beginPath();
              g.moveTo(cxp - L.dir * 6, -7); g.lineTo(cxp + L.dir * 4, 0); g.lineTo(cxp - L.dir * 6, 7);
              g.stroke();
            }
          }
          g.restore();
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
            var tg = g.createLinearGradient(-70, 0, 0, 0);
            tg.addColorStop(0, "rgba(255,140,60,0)");
            tg.addColorStop(1, "rgba(255,170,80,0.85)");
            g.fillStyle = tg;
            g.beginPath();
            g.moveTo(-70, 0);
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
          } else if (hz.kind === "comet") {
            var cang = Math.atan2(hz.vy, hz.vx);
            g.save(); g.translate(hz.x, y); g.rotate(cang);
            var cg = g.createLinearGradient(-110, 0, 0, 0);
            cg.addColorStop(0, "rgba(147,197,253,0)");
            cg.addColorStop(0.7, "rgba(147,197,253,0.55)");
            cg.addColorStop(1, "rgba(224,242,254,0.95)");
            g.fillStyle = cg;
            g.beginPath(); g.moveTo(-110, 0); g.lineTo(0, -hz.r * 0.85); g.lineTo(0, hz.r * 0.85); g.closePath(); g.fill();
            g.shadowBlur = 14; g.shadowColor = "rgba(147,197,253,0.95)";
            var hg = g.createRadialGradient(-2, -2, 1, 0, 0, hz.r * 1.2);
            hg.addColorStop(0, "#FFFFFF"); hg.addColorStop(0.6, "#BAE6FD"); hg.addColorStop(1, "#38BDF8");
            g.fillStyle = hg; g.beginPath(); g.arc(0, 0, hz.r, 0, 6.29); g.fill();
            g.restore(); g.shadowBlur = 0;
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
          } else if (hz.kind === "shard") {
            g.save(); g.translate(hz.x, y); g.rotate(hz.rot);
            g.shadowBlur = 16; g.shadowColor = "rgba(251,191,36,0.95)";
            g.fillStyle = "#FDE68A"; g.strokeStyle = "#F59E0B"; g.lineWidth = 2;
            g.beginPath();
            for (var q = 0; q < 10; q++) { var aa = q * Math.PI / 5, rad2 = q % 2 ? hz.r * 0.45 : hz.r * 1.25; var qx = Math.cos(aa) * rad2, qy = Math.sin(aa) * rad2; if (q === 0) g.moveTo(qx, qy); else g.lineTo(qx, qy); }
            g.closePath(); g.fill(); g.stroke(); g.restore(); g.shadowBlur = 0;
          } else if (hz.kind === "hole") {
            // Gravity zone hint.
            var hs = hz.liveStrength || hz.strength || 1;
            g.strokeStyle = hs > 1.25 ? "rgba(248,113,113,0.75)" : hs < 0.55 ? "rgba(147,197,253,0.35)" : "rgba(167,139,250,0.5)";
            g.setLineDash([6, 8]);
            g.lineWidth = 1.5 + Math.min(3, hs * 1.6);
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
        if (state === "swallowAnim") { g.rotate(animT * 9); g.scale(1 + Math.sin(animT * 18) * 0.35, 1 - Math.sin(animT * 18) * 0.28); }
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
        g.fillText(Math.round(water) + (ctx.lang === "fr" ? " %" : "%"), 254, 37);
        // Depth readout top-right.
        g.textAlign = "right";
        g.font = "700 16px system-ui, sans-serif";
        g.fillStyle = "#DFF6FF";
        g.fillText(depthM() + " m", W - 16, 24);
        g.font = "600 11px system-ui, sans-serif";
        g.fillStyle = "rgba(223,246,255,0.75)";
        g.fillText(ctx.t("depth"), W - 16, 42);
        if (speedMode !== 0 && state === "play") {
          var label = ctx.t(speedMode < 0 ? "slow" : "fast");
          g.font = "800 20px system-ui, sans-serif";
          var lw2 = g.measureText(label).width + 92;
          var px2 = W / 2 - lw2 / 2, py2 = H - 60;
          g.fillStyle = speedMode < 0 ? "rgba(8,105,140,0.95)" : "rgba(190,55,8,0.95)";
          rr(px2, py2, lw2, 46, 23); g.fill();
          g.strokeStyle = "#FFFFFF"; g.lineWidth = 2.5; rr(px2, py2, lw2, 46, 23); g.stroke();
          // Slow: speedometer needle low + minus. Fast: lightning bolt.
          var gx = px2 + 30, gy = py2 + 34;
          if (speedMode > 0) {
            g.fillStyle = "#FACC15"; g.strokeStyle = "#92400E"; g.lineWidth = 1.6; g.lineJoin = "round";
            g.beginPath();
            g.moveTo(gx + 5, py2 + 5); g.lineTo(gx - 9, py2 + 26); g.lineTo(gx - 2, py2 + 26);
            g.lineTo(gx - 5, py2 + 41); g.lineTo(gx + 11, py2 + 19); g.lineTo(gx + 3, py2 + 19);
            g.closePath(); g.fill(); g.stroke();
            g.fillStyle = "#FFFFFF"; g.font = "800 20px system-ui, sans-serif"; g.textAlign = "left";
            g.fillText(label, px2 + 66, py2 + 24);
          } else {
          g.strokeStyle = "#FFFFFF"; g.lineWidth = 3; g.lineCap = "round";
          g.beginPath(); g.arc(gx, gy, 15, Math.PI, 0); g.stroke();
          g.lineWidth = 2;
          g.beginPath();
          g.moveTo(gx - 15, gy); g.lineTo(gx - 11, gy);
          g.moveTo(gx, gy - 15); g.lineTo(gx, gy - 11);
          g.moveTo(gx + 15, gy); g.lineTo(gx + 11, gy);
          g.stroke();
          var na = speedMode < 0 ? Math.PI * 0.82 : Math.PI * 0.18;
          g.lineWidth = 3.5;
          g.beginPath(); g.moveTo(gx, gy);
          g.lineTo(gx + Math.cos(na) * 12, gy - Math.sin(na) * 12); g.stroke();
          g.fillStyle = "#FFFFFF"; g.beginPath(); g.arc(gx, gy, 3, 0, 6.29); g.fill();
          g.font = "900 22px system-ui, sans-serif"; g.textAlign = "center";
          g.fillText(speedMode < 0 ? "\u2212" : "+", gx + 24, py2 + 24);
          g.font = "800 20px system-ui, sans-serif"; g.textAlign = "left";
          g.fillText(label, px2 + 66, py2 + 24);
          }
        }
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
        for (i = 0; i < floats.length; i++) {
          g.font = "700 " + (floats[i].size || 16) + "px system-ui, sans-serif";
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
          touchCd = 0;
          swallowedBy = null;
          pointerDown = false;
          lastScore = -1;
          lastLevel = "";
          dropTimer = 0.4;
          hazardTimer = 1.4;
          cometTimer = 0.8;
          d = { x: W / 2, y: START_Y, vx: 0, vy: 0, r: 16 };
          lastGapC = W / 2;
          zigDir = ctx.rng() < 0.5 ? -1 : 1;
          ledges = []; vents = []; clouds = [];
          drops = []; hazards = []; particles = []; floats = [];
          bgStars = [];
          for (var i = 0; i < 60; i++) {
            bgStars.push({ x: ctx.rng() * W, y: ctx.rng() * H, r: 0.8 + ctx.rng() * 1.4 });
          }
          genChunk(235, H + 1200);
          genY = H + 1200;
          ctx.setScore(0);
          syncHud();
          var svgSlow = '<svg viewBox="0 0 40 28" aria-hidden="true" focusable="false"><path d="M5 24a13 13 0 0 1 26 0" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><path d="M5 24h3.5M18 11v3.5M31 24h-3.5" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><path d="M18 24l-8.5-7.5" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/><circle cx="18" cy="24" r="2.8" fill="currentColor"/><circle cx="34" cy="6" r="5.5" fill="#fff"/><path d="M31 6h6" stroke="#08698c" stroke-width="2.8" stroke-linecap="round"/></svg>';
          var svgFast = '<svg viewBox="0 0 40 28" aria-hidden="true" focusable="false"><path d="M23 1 9 16h7l-3 11L29 11h-8l2-10z" fill="#FACC15" stroke="#92400E" stroke-width="1.6" stroke-linejoin="round"/></svg>';
          ctx.touchButtons([
            { id: "left", label: "◀", key: "left" },
            { id: "up", label: ctx.t("slow"), aria: ctx.t("slowAria"), cls: "ce-speed ce-speed-slow", html: svgSlow + "<span>" + ctx.t("slow") + "</span>", key: "up" },
            { id: "down", label: ctx.t("fast"), aria: ctx.t("fastAria"), cls: "ce-speed ce-speed-fast", html: svgFast + "<span>" + ctx.t("fast") + "</span>", key: "down" },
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
