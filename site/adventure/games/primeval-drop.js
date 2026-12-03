/* CarboEvera — Primeval Drop (Hydra). Canvas game for games-engine.js. */
(function () {
  "use strict";
  window.CE_GAME = {
    size: { w: 800, h: 500 },
    strings: {
      en: {
        depth: "Depth",
        water: "Water",
        evap: "Evaporation",
        splash: "Splash! You reached the ocean!",
        hotText: "Hot!"
      },
      vi: {
        depth: "Độ sâu",
        water: "Nước còn",
        evap: "Bốc hơi",
        splash: "Ùm! Bạn đã tới đại dương!",
        hotText: "Nóng quá!"
      },
      fr: {
        depth: "Profondeur",
        water: "Eau restante",
        evap: "Évaporation",
        splash: "Plouf ! Tu as atteint l’océan !",
        hotText: "Chaud !"
      }
    },
    rules: {
      en: "<p>Hydra sends a brave droplet down to the first ocean of young Earth. Guide it past hot rock and steam — do not let it evaporate!</p><p><b>Controls:</b> Steer with <b>◀ ▶</b>, drag on the canvas, or use the touch buttons. Press <b>▲</b> to fall slowly and <b>▼</b> to fall faster.</p><p>Hot rock ledges bounce you and heat you up. Steam jets push you upward but add heat too. Watch the <b>evaporation meter</b>: in open air the droplet cools down, but at 100 it evaporates! Reach the ocean at the bottom with as much water left as you can, and as quickly as you can.</p><p><b>Stars:</b> reaching the ocean earns 1 star, 600 points earns 2 stars, and 900 points earns 3 stars.</p>",
      vi: "<p>Hydra gửi một giọt nước dũng cảm xuống đại dương đầu tiên của Trái Đất trẻ. Hãy dẫn giọt nước qua đá nóng và hơi bốc — đừng để nó bốc hơi!</p><p><b>Điều khiển:</b> Lái bằng phím <b>◀ ▶</b>, kéo trên màn hình, hoặc dùng các nút cảm ứng. Nhấn <b>▲</b> để rơi chậm và <b>▼</b> để rơi nhanh hơn.</p><p>Gờ đá nóng sẽ hất bạn ra và làm bạn nóng lên. Luồng hơi bốc đẩy bạn lên nhưng cũng thêm nhiệt. Hãy canh <b>thước bốc hơi</b>: ở vùng không khí thoáng, giọt nước sẽ nguội dần, nhưng khi thước đầy 100, giọt nước sẽ bốc hơi! Hãy tới đại dương ở đáy với càng nhiều nước còn lại càng tốt, và càng nhanh càng tốt.</p><p><b>Sao:</b> tới được đại dương được 1 sao, đạt 600 điểm được 2 sao, và 900 điểm được 3 sao.</p>",
      fr: "<p>Hydra envoie une gouttelette courageuse vers le premier océan de la jeune Terre. Guide-la entre les rochers chauds et la vapeur — ne la laisse pas s’évaporer !</p><p><b>Commandes :</b> dirige-la avec <b>◀ ▶</b>, fais glisser ton doigt sur l’écran ou utilise les boutons tactiles. Appuie sur <b>▲</b> pour tomber lentement et sur <b>▼</b> pour tomber plus vite.</p><p>Les rebords de roche chaude te font rebondir et te réchauffent. Les jets de vapeur te poussent vers le haut, mais ils ajoutent aussi de la chaleur. Surveille la <b>jauge d’évaporation</b> : à l’air libre, la gouttelette refroidit, mais à 100, elle s’évapore ! Atteins l’océan tout en bas en gardant le plus d’eau possible, et le plus vite possible.</p><p><b>Étoiles :</b> atteindre l’océan donne 1 étoile, 600 points donnent 2 étoiles et 900 points donnent 3 étoiles.</p>"
    },
    create: function (ctx) {
      var g = ctx.g, W = ctx.W, H = ctx.H;
      var alive = true, finished = false;
      var time = 0, elapsed = 0;
      var WORLD_H = 1500; // about three screens tall
      var OCEAN_TOP = WORLD_H - 150;
      var START_Y = 70;
      var d = null, ledges = [], vents = [], clouds = [], stars = [];
      var particles = [], floats = [];
      var meter = 0, prevMeter = 0, camY = 0;
      var state = "play"; // play | winAnim | loseAnim
      var animT = 0, touchCd = 0, finalPct = 0;
      var pointerDown = false, pointerX = 0, pointerY = 0;
      var lastScore = -1, lastLevel = "";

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
      function lerpColor(c1, c2, f) {
        var r = Math.round(c1[0] + (c2[0] - c1[0]) * f);
        var gg = Math.round(c1[1] + (c2[1] - c1[1]) * f);
        var b = Math.round(c1[2] + (c2[2] - c1[2]) * f);
        return "rgb(" + r + "," + gg + "," + b + ")";
      }
      function depthPct() {
        return clamp((d.y - START_Y) / (OCEAN_TOP - START_Y) * 100, 0, 100);
      }
      function syncHud() {
        var pct = depthPct();
        if (state === "play") {
          var s = Math.floor(pct * 3);
          if (s !== lastScore) { lastScore = s; ctx.setScore(s); }
        }
        var pctUnit = ctx.lang === "fr" ? " %" : "%";
        var lv = ctx.t("depth") + ": " + Math.round(pct) + pctUnit + " · " + ctx.t("water") + ": " + Math.round(100 - meter) + pctUnit;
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

      function genWorld() {
        ledges = [];
        vents = [];
        clouds = [];
        stars = [];
        var y = 235;
        while (y < OCEAN_TOP - 150) {
          var h = 24 + ctx.rng() * 9;
          if (ctx.rng() < 0.6) {
            // Two ledges with a clear gap between them.
            var gapW = 200 + ctx.rng() * 70;
            var gapC = gapW / 2 + 30 + ctx.rng() * (W - gapW - 60);
            var lw = gapC - gapW / 2, rx = gapC + gapW / 2, rw = W - rx;
            if (lw > 46) ledges.push({ x: 0, y: y, w: lw, h: h });
            if (rw > 46) ledges.push({ x: rx, y: y, w: rw, h: h });
          } else {
            // One floating ledge, sometimes with a small partner.
            var w = 150 + ctx.rng() * 140;
            var x = 30 + ctx.rng() * (W - w - 60);
            ledges.push({ x: x, y: y, w: w, h: h });
            if (ctx.rng() < 0.5) {
              var w2 = 90 + ctx.rng() * 80;
              var x2 = x > W / 2 ? 20 + ctx.rng() * 60 : W - w2 - 20 - ctx.rng() * 60;
              ledges.push({ x: x2, y: y + 6, w: w2, h: h });
            }
          }
          y += 132 + ctx.rng() * 48;
        }
        // Steam vents rise from some ledges.
        for (var i = 0; i < ledges.length && vents.length < 8; i++) {
          var L = ledges[i];
          if (L.w > 90 && ctx.rng() < 0.34) {
            vents.push({
              x: L.x + 30 + ctx.rng() * (L.w - 60), y: L.y,
              h: 190 + ctx.rng() * 80, w: 46, phase: ctx.rng() * 6.28
            });
          }
        }
        for (i = 0; i < 14; i++) {
          clouds.push({ x: ctx.rng() * W, y: ctx.rng() * WORLD_H, s: 30 + ctx.rng() * 50, a: 0.05 + ctx.rng() * 0.08 });
        }
        for (i = 0; i < 60; i++) {
          stars.push({ x: ctx.rng() * W, y: ctx.rng() * H, r: 0.8 + ctx.rng() * 1.4, tw: ctx.rng() * 6.28 });
        }
      }

      function touchHeat() {
        if (touchCd > 0) return;
        touchCd = 0.6;
        meter = Math.min(100, meter + 5);
        ctx.sound("pop");
        spawnParticles(d.x, d.y, "#BFE9FF", 6, 90, 200);
      }
      function collideLedge(L) {
        var nx = clamp(d.x, L.x, L.x + L.w);
        var ny = clamp(d.y, L.y, L.y + L.h);
        var dx = d.x - nx, dy = d.y - ny;
        var distSq = dx * dx + dy * dy;
        if (distSq >= d.r * d.r) return;
        var dist = Math.sqrt(distSq);
        if (dist < 0.001) {
          // Center inside the rock: pop out on top with a bounce.
          d.y = L.y - d.r;
          d.vy = -Math.max(70, Math.abs(d.vy) * 0.45);
          touchHeat();
          return;
        }
        var ux = dx / dist, uy = dy / dist;
        d.x = nx + ux * d.r;
        d.y = ny + uy * d.r;
        var vn = d.vx * ux + d.vy * uy;
        if (vn < 0) {
          d.vx -= 1.55 * vn * ux; // reflect with a soft bounce
          d.vy -= 1.55 * vn * uy;
        }
        if (uy < -0.6 && d.vy > -70) d.vy = -70; // bounce off the top
        touchHeat();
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

      function finishWin() {
        if (finished) return;
        finished = true;
        var s = Math.round((100 - meter) * 8 + Math.max(0, 600 - elapsed * 5));
        ctx.setScore(s);
        var st = s >= 900 ? 3 : s >= 600 ? 2 : 1;
        ctx.end(s, { won: true, stars: st });
      }
      function finishLose() {
        if (finished) return;
        finished = true;
        var s = Math.round(finalPct * 3);
        ctx.setScore(s);
        ctx.end(s, { won: false, stars: 0 });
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
        var i;

        if (state !== "play") {
          animT += dt;
          if (state === "winAnim") {
            d.y += 22 * dt;
            if (ctx.rng() < dt * 20) spawnParticles(d.x + (ctx.rng() - 0.5) * 40, OCEAN_TOP + 8, "#DFF6FF", 2, 90, 260);
            if (animT >= 0.85) finishWin();
          } else {
            if (ctx.rng() < dt * 16) spawnParticles(d.x, d.y - 8, "rgba(255,255,255,0.9)", 2, 50, -40);
            if (animT >= 0.85) finishLose();
          }
          updateParticles(dt);
          syncHud();
          return;
        }

        elapsed += dt;
        prevMeter = meter;

        // Heat: nearby rock and steam warm the droplet; open air cools it.
        var heatRate = 0;
        for (i = 0; i < ledges.length; i++) {
          var dd = distToLedge(ledges[i]);
          if (dd < 54) heatRate += (1 - dd / 54) * 10;
        }
        var steam = inSteamJet();
        if (steam) heatRate += 8;
        if (heatRate > 0) meter += heatRate * dt;
        else meter -= 4.5 * dt;
        meter = clamp(meter, 0, 100);
        if (prevMeter < 70 && meter >= 70) {
          floats.push({ x: d.x, y: d.y - 30, text: ctx.t("hotText"), life: 1, color: "#FFB37A" });
          ctx.sound("hit");
        }
        d.r = Math.max(11, 16 - meter * 0.045); // the droplet shrinks as it heats

        // Steering: keys / touch buttons, then pointer drag.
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

        // Descent control: up = slow fall, down = fast fall.
        var targetFall = slow ? 34 : fast ? 195 : 88;
        d.vy += (targetFall - d.vy) * Math.min(1, 3.2 * dt);
        if (steam) d.vy = Math.max(d.vy - 320 * dt, -145); // steam pushes up

        d.x += d.vx * dt;
        d.y += d.vy * dt;
        if (d.x < d.r + 6) { d.x = d.r + 6; d.vx = Math.abs(d.vx) * 0.5; }
        if (d.x > W - d.r - 6) { d.x = W - d.r - 6; d.vx = -Math.abs(d.vx) * 0.5; }
        if (d.y < 40) { d.y = 40; if (d.vy < 0) d.vy = 0; }

        for (i = 0; i < ledges.length; i++) collideLedge(ledges[i]);

        // Camera follows the droplet.
        var targetCam = clamp(d.y - H * 0.42, 0, WORLD_H - H);
        camY += (targetCam - camY) * Math.min(1, 5 * dt);

        if (meter >= 100) {
          state = "loseAnim";
          animT = 0;
          finalPct = depthPct();
          ctx.sound("hit");
          spawnParticles(d.x, d.y, "rgba(255,255,255,0.9)", 18, 90, -40);
        } else if (d.y + d.r * 0.4 >= OCEAN_TOP + 14) {
          state = "winAnim";
          animT = 0;
          ctx.sound("pickup");
          spawnParticles(d.x, OCEAN_TOP + 8, "#DFF6FF", 26, 150, 280);
        }

        updateParticles(dt);
        syncHud();
      }

      function drawBackground() {
        var f = camY / (WORLD_H - H);
        var grad = g.createLinearGradient(0, 0, 0, H);
        grad.addColorStop(0, lerpColor([20, 30, 74], [58, 36, 64], f));
        grad.addColorStop(1, lerpColor([35, 57, 108], [20, 80, 90], f));
        g.fillStyle = grad;
        g.fillRect(0, 0, W, H);
        // Stars fade as the droplet descends toward the warm young Earth.
        g.fillStyle = "#FFE9B0";
        g.globalAlpha = Math.max(0, 1 - f * 1.3);
        for (var i = 0; i < stars.length; i++) {
          var s = stars[i];
          g.beginPath();
          g.arc(s.x, s.y, s.r, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        // Drifting mist clouds in world space.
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

      function drawOcean() {
        var oy = OCEAN_TOP - camY;
        if (oy > H + 40) return;
        var grad = g.createLinearGradient(0, oy, 0, oy + 150);
        grad.addColorStop(0, "#2E9BE6");
        grad.addColorStop(1, "#0B4F8A");
        g.fillStyle = grad;
        g.beginPath();
        g.moveTo(0, oy + Math.sin(time * 2.4) * 4);
        for (var x = 0; x <= W; x += 20) {
          g.lineTo(x, oy + Math.sin(x * 0.05 + time * 2.4) * 4);
        }
        g.lineTo(W, oy + 150);
        g.lineTo(0, oy + 150);
        g.closePath();
        g.fill();
        g.fillStyle = "rgba(255,255,255,0.65)";
        for (x = 14; x < W; x += 46) {
          g.beginPath();
          g.arc(x, oy + Math.sin(x * 0.05 + time * 2.4) * 4, 2.2, 0, 6.29);
          g.fill();
        }
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.font = "26px serif";
        g.globalAlpha = 0.85;
        g.fillText("🌊", 120, oy + 36);
        g.fillText("🌊", W - 140, oy + 44);
        g.globalAlpha = 1;
      }

      function drawLedgesAndVents() {
        var i;
        for (i = 0; i < ledges.length; i++) {
          var L = ledges[i];
          var sy = L.y - camY;
          if (sy < -60 || sy > H + 60) continue;
          // Heat glow under the hot rock.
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
          // Glowing cracks.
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
          // Vent nozzle.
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

      function drawDroplet() {
        var x = d.x, y = d.y - camY;
        var scale = 1;
        if (state === "loseAnim") scale = Math.max(0, 1 - animT * 1.2);
        if (scale <= 0.02) return;
        var r = d.r * scale;
        g.save();
        g.translate(x, y);
        // Teardrop body.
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
        // Highlight.
        g.fillStyle = "rgba(255,255,255,0.75)";
        g.beginPath();
        g.ellipse(-r * 0.38, -r * 0.25, r * 0.16, r * 0.26, -0.4, 0, 6.29);
        g.fill();
        // Face: calm, then worried as the meter climbs.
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
        if (state === "winAnim") {
          g.beginPath();
          g.arc(0, r * 0.3, r * 0.3, 0.1 * Math.PI, 0.9 * Math.PI);
          g.stroke();
        } else if (meter < 40) {
          g.beginPath();
          g.arc(0, r * 0.28, r * 0.24, 0.15 * Math.PI, 0.85 * Math.PI);
          g.stroke();
        } else if (meter < 70) {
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
        // Evaporation meter bar.
        g.textAlign = "left";
        g.textBaseline = "middle";
        g.font = "700 13px system-ui, sans-serif";
        g.fillStyle = "#FFFFFF";
        g.fillText(ctx.t("evap"), 16, 20);
        g.fillStyle = "rgba(0,0,0,0.4)";
        rr(16, 28, 210, 15, 7);
        g.fill();
        var mc = meter < 45 ? "#4ADE80" : meter < 70 ? "#FACC15" : "#F87171";
        if (meter > 0.5) {
          g.fillStyle = mc;
          rr(16, 28, 210 * meter / 100, 15, 7);
          g.fill();
        }
        g.strokeStyle = "rgba(255,255,255,0.4)";
        g.lineWidth = 1.5;
        rr(16, 28, 210, 15, 7);
        g.stroke();
        g.fillStyle = "#FFFFFF";
        g.fillText(Math.round(meter) + (ctx.lang === "fr" ? " %" : "%"), 234, 36);
        // Depth progress rail on the right.
        var pct = depthPct();
        var railY = 70, railH = H - 140;
        g.fillStyle = "rgba(0,0,0,0.35)";
        rr(W - 28, railY, 8, railH, 4);
        g.fill();
        g.fillStyle = "#2E9BE6";
        rr(W - 28, railY + railH - 18, 8, 18, 4);
        g.fill();
        var dotY = railY + (pct / 100) * railH;
        g.strokeStyle = "rgba(140,220,255,0.7)";
        g.lineWidth = 3;
        g.beginPath();
        g.moveTo(W - 24, railY);
        g.lineTo(W - 24, dotY);
        g.stroke();
        g.fillStyle = "#BFE9FF";
        g.beginPath();
        g.arc(W - 24, dotY, 6, 0, 6.29);
        g.fill();
        g.strokeStyle = "#3FA7E0";
        g.lineWidth = 2;
        g.beginPath();
        g.arc(W - 24, dotY, 6, 0, 6.29);
        g.stroke();
        // Heat warning vignette.
        if (meter > 65 && state === "play") {
          g.strokeStyle = "rgba(255,80,60," + (0.25 + 0.2 * Math.sin(time * 6)).toFixed(2) + ")";
          g.lineWidth = 10;
          g.strokeRect(5, 5, W - 10, H - 10);
        }
      }

      function draw() {
        drawBackground();
        drawOcean();
        drawLedgesAndVents();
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
        if (state === "winAnim") {
          var msg = ctx.t("splash");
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
          meter = 0;
          prevMeter = 0;
          camY = 0;
          state = "play";
          animT = 0;
          touchCd = 0;
          finalPct = 0;
          pointerDown = false;
          lastScore = -1;
          lastLevel = "";
          d = { x: W / 2, y: START_Y, vx: 0, vy: 0, r: 16 };
          particles = [];
          floats = [];
          genWorld();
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
