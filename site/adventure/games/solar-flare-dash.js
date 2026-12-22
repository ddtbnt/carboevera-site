/* CarboEvera — Solar Flare Dash (Helios). Canvas game for games-engine.js. */
(function () {
  "use strict";
  window.CE_GAME = {
    size: { w: 800, h: 500 },
    strings: {
      en: {
        time: "Time",
        lives: "Lives",
        secUnit: "s",
        nearMiss: "Near miss +25",
        shieldZone: "Shield zone"
      },
      vi: {
        time: "Thời gian",
        lives: "Mạng",
        secUnit: " giây",
        nearMiss: "Suýt trúng +25",
        shieldZone: "Vùng che chắn"
      },
      fr: {
        time: "Temps",
        lives: "Vies",
        secUnit: " s",
        nearMiss: "Frôlé de justesse +25",
        shieldZone: "Zone protégée"
      }
    },
    rules: {
      en: "<p>Helios is storming! Dodge the solar flare columns and survive as long as you can.</p><p><b>Controls:</b> Move with the arrow keys or <b>WASD</b>, drag on the canvas, or use the touch buttons. Your ship flies in the lower part of the sky.</p><p>A flashing line with <b>⚠️</b> warns where a flare column is about to burst. Blue <b>shield zones</b> are safe: inside one, flares cannot hurt you. You have <b>3 lives</b>. Surviving earns points every second, and a flare that ends close to you gives a <b>near-miss bonus of +25</b>.</p><p><b>Stars:</b> score 100 for 1 star, 300 for 2 stars, and 700 for 3 stars.</p>",
      vi: "<p>Helios đang nổi bão! Hãy né các cột bùng phát của Mặt Trời và sống sót càng lâu càng tốt.</p><p><b>Điều khiển:</b> Di chuyển bằng phím mũi tên hoặc <b>WASD</b>, kéo trên màn hình, hoặc dùng các nút cảm ứng. Tàu của bạn bay ở vùng trời phía dưới.</p><p>Đường nhấp nháy kèm dấu <b>⚠️</b> cảnh báo nơi cột lửa sắp bùng lên. Các <b>vùng che chắn</b> màu xanh là nơi an toàn: ở trong đó, lửa không làm bạn bị thương. Bạn có <b>3 mạng</b>. Sống sót giúp bạn ghi điểm mỗi giây, và cột lửa kết thúc gần bạn sẽ tặng <b>điểm suýt trúng +25</b>.</p><p><b>Sao:</b> đạt 100 điểm được 1 sao, 300 điểm được 2 sao, và 700 điểm được 3 sao.</p>",
      fr: "<p>Helios est en pleine tempête ! Évite les colonnes d’éruption solaire et survis le plus longtemps possible.</p><p><b>Commandes :</b> déplace-toi avec les flèches ou <b>WASD</b>, fais glisser ton doigt sur l’écran ou utilise les boutons tactiles. Ton vaisseau vole dans la partie basse du ciel.</p><p>Une ligne clignotante avec <b>⚠️</b> prévient où une colonne de flammes va jaillir. Les <b>zones protégées</b> bleues sont sûres : à l’intérieur, les flammes ne peuvent pas te blesser. Tu as <b>3 vies</b>. Survivre rapporte des points chaque seconde, et une éruption qui s’achève tout près de toi te rapporte un <b>bonus de justesse de +25</b>.</p><p><b>Étoiles :</b> 100 points pour 1 étoile, 300 points pour 2 étoiles et 700 points pour 3 étoiles.</p>"
    },
    create: function (ctx) {
      var g = ctx.g, W = ctx.W, H = ctx.H;
      var alive = true, finished = false;
      var time = 0, elapsed = 0;
      var ship = null, columns = [], shields = [], particles = [], floats = [], stars = [];
      var lives = 3, bonus = 0, invulnT = 0;
      var spawnT = 1.2, shieldT = 2.5;
      var pointerDown = false, pointerX = 0, pointerY = 0;
      var lastScore = -1, lastLevel = "";
      var TOP_Y = Math.round(H / 3); // ship flies in the lower two thirds
      var WARN_DUR = 0.8, ACTIVE_DUR = 0.7, FADE_DUR = 0.18;

      function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
      function hearts() {
        var h = "";
        for (var i = 0; i < 3; i++) h += i < lives ? "♥" : "♡";
        return h;
      }
      function syncHud() {
        var s = Math.floor(elapsed * 10) + bonus;
        if (s !== lastScore) { lastScore = s; ctx.setScore(s); }
        var lv = ctx.t("time") + ": " + Math.floor(elapsed) + ctx.t("secUnit") + " · " + ctx.t("lives") + " " + hearts();
        if (lv !== lastLevel) { lastLevel = lv; ctx.setLevel(lv); }
      }
      function makeStars() {
        stars = [];
        for (var i = 0; i < 80; i++) {
          stars.push({ x: ctx.rng() * W, y: ctx.rng() * H, r: 0.8 + ctx.rng() * 1.5, tw: ctx.rng() * 6.28 });
        }
      }
      function spawnParticles(x, y, color, n, spd) {
        for (var i = 0; i < n; i++) {
          var a = ctx.rng() * 6.28, v = (0.3 + ctx.rng() * 0.7) * spd;
          particles.push({
            x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v,
            life: 0.45 + ctx.rng() * 0.35, maxLife: 0.8, r: 2 + ctx.rng() * 3, color: color
          });
        }
      }
      function inShield() {
        for (var i = 0; i < shields.length; i++) {
          var s = shields[i];
          var dx = ship.x - s.x, dy = ship.y - s.y;
          if (dx * dx + dy * dy < (s.r - 2) * (s.r - 2)) return true;
        }
        return false;
      }
      function spawnColumnAt(x) {
        var w = 50 + Math.min(16, elapsed * 0.15) + ctx.rng() * 8;
        var sweep = 0;
        if (elapsed > 20 && ctx.rng() < 0.45) {
          sweep = (ctx.rng() < 0.5 ? -1 : 1) * (30 + Math.min(40, elapsed * 0.4));
        }
        columns.push({ x: x, w: w, state: "warn", t: 0, sweep: sweep, hitPlayer: false });
        ctx.sound("click");
      }
      function spawnColumn() {
        var x = 46 + ctx.rng() * (W - 92);
        for (var tries = 0; tries < 8; tries++) {
          var ok = true;
          for (var i = 0; i < columns.length; i++) {
            if (Math.abs(x - columns[i].x) < 140) { ok = false; break; }
          }
          if (ok) break;
          x = 46 + ctx.rng() * (W - 92);
        }
        spawnColumnAt(x);
        // Later in the run, sometimes two flares burst together.
        if (elapsed > 45 && ctx.rng() < 0.3) {
          var x2 = x < W / 2 ? x + 240 + ctx.rng() * 120 : x - 240 - ctx.rng() * 120;
          x2 = clamp(x2, 46, W - 46);
          if (Math.abs(x2 - x) > 200) spawnColumnAt(x2);
        }
      }
      function spawnShield() {
        if (shields.length >= 2) return;
        shields.push({
          x: 70 + ctx.rng() * (W - 140),
          y: TOP_Y + 70 + ctx.rng() * (H - TOP_Y - 150),
          r: 64, t: 0, dur: 6.5
        });
      }
      function endRun() {
        if (finished) return;
        finished = true;
        var s = Math.floor(elapsed * 10) + bonus;
        ctx.setScore(s);
        var st = s >= 700 ? 3 : s >= 300 ? 2 : s >= 100 ? 1 : 0;
        ctx.end(s, { won: false, stars: st });
      }

      function update(dt) {
        time += dt;
        elapsed += dt;
        invulnT -= dt;
        var i;

        // Ship movement: keys / touch buttons, then pointer drag.
        var oldX = ship.x;
        var mvx = (ctx.keys.right ? 1 : 0) - (ctx.keys.left ? 1 : 0);
        var mvy = (ctx.keys.down ? 1 : 0) - (ctx.keys.up ? 1 : 0);
        ship.x += mvx * 310 * dt;
        ship.y += mvy * 310 * dt;
        if (pointerDown) {
          var dx = pointerX - ship.x, dy = pointerY - ship.y;
          var dist = Math.sqrt(dx * dx + dy * dy);
          if (dist > 4) {
            var step = Math.min(dist, 560 * dt);
            ship.x += (dx / dist) * step;
            ship.y += (dy / dist) * step;
          }
        }
        ship.x = clamp(ship.x, 22, W - 22);
        ship.y = clamp(ship.y, TOP_Y + 10, H - 24);
        ship.vx = dt > 0 ? (ship.x - oldX) / dt : 0;

        // Flare spawns get faster over time.
        spawnT -= dt;
        if (spawnT <= 0) {
          spawnColumn();
          spawnT = Math.max(0.85, 2.15 - elapsed * 0.016) * (0.8 + ctx.rng() * 0.4);
        }
        shieldT -= dt;
        if (shieldT <= 0) {
          spawnShield();
          shieldT = 6 + ctx.rng() * 3;
        }
        for (i = shields.length - 1; i >= 0; i--) {
          shields[i].t += dt;
          if (shields[i].t >= shields[i].dur) shields.splice(i, 1);
        }

        // Flare columns: warn -> active -> fade.
        var safe = inShield();
        for (i = columns.length - 1; i >= 0; i--) {
          var c = columns[i];
          c.t += dt;
          if (c.state === "warn") {
            if (c.t >= WARN_DUR) {
              c.state = "active";
              c.t = 0;
              ctx.sound("shoot");
            }
          } else if (c.state === "active") {
            if (c.sweep !== 0) {
              c.x += c.sweep * dt;
              if (c.x < 34) { c.x = 34; c.sweep = Math.abs(c.sweep); }
              if (c.x > W - 34) { c.x = W - 34; c.sweep = -Math.abs(c.sweep); }
            }
            if (ctx.rng() < dt * 18) {
              particles.push({
                x: c.x + (ctx.rng() - 0.5) * c.w, y: ctx.rng() * H,
                vx: (ctx.rng() - 0.5) * 30, vy: -40 - ctx.rng() * 60,
                life: 0.35, maxLife: 0.35, r: 1.6 + ctx.rng() * 2, color: "#FFC46B"
              });
            }
            // Forgiving hitbox: only the ship core counts.
            if (Math.abs(ship.x - c.x) < c.w / 2 + ship.r * 0.55 && invulnT <= 0 && !safe) {
              c.hitPlayer = true;
              lives--;
              invulnT = 1.6;
              ctx.sound("hit");
              spawnParticles(ship.x, ship.y, "#FF9E7A", 16, 170);
              ship.x = clamp(ship.x + (ship.x < c.x ? -46 : 46), 22, W - 22);
              syncHud();
              if (lives <= 0) { endRun(); return; }
            }
            if (c.t >= ACTIVE_DUR) {
              c.state = "fade";
              c.t = 0;
              var gap = Math.abs(ship.x - c.x) - c.w / 2;
              if (!c.hitPlayer && gap >= 0 && gap <= 60) {
                bonus += 25;
                floats.push({ x: ship.x, y: ship.y - 32, text: ctx.t("nearMiss"), life: 1, color: "#9BE7FF" });
                ctx.sound("pickup");
                spawnParticles(ship.x, ship.y, "#9BE7FF", 8, 110);
              }
            }
          } else { // fade
            if (c.t >= FADE_DUR) columns.splice(i, 1);
          }
        }

        for (i = particles.length - 1; i >= 0; i--) {
          var p = particles[i];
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
        syncHud();
      }

      function drawBackground() {
        var grad = g.createLinearGradient(0, 0, 0, H);
        grad.addColorStop(0, "#0B1026");
        grad.addColorStop(1, "#241A44");
        g.fillStyle = grad;
        g.fillRect(0, 0, W, H);
        g.fillStyle = "#FFE9B0";
        for (var i = 0; i < stars.length; i++) {
          var s = stars[i];
          g.globalAlpha = 0.3 + 0.7 * Math.abs(Math.sin(time * 1.4 + s.tw));
          g.beginPath();
          g.arc(s.x, s.y, s.r, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        // Helios, the storming Sun, at the top.
        var sx = W / 2, sy = -70;
        var glow = g.createRadialGradient(sx, sy, 20, sx, sy, 230);
        glow.addColorStop(0, "rgba(255,180,80,0.35)");
        glow.addColorStop(1, "rgba(255,180,80,0)");
        g.fillStyle = glow;
        g.fillRect(sx - 230, sy - 230, 460, 460);
        g.strokeStyle = "rgba(255,184,77,0.5)";
        g.lineWidth = 5;
        g.lineCap = "round";
        for (i = 0; i < 12; i++) {
          var a = (i / 12) * 6.283 + time * 0.15;
          g.beginPath();
          g.moveTo(sx + Math.cos(a) * 112, sy + Math.sin(a) * 112);
          g.lineTo(sx + Math.cos(a) * 140, sy + Math.sin(a) * 140);
          g.stroke();
        }
        var sg = g.createRadialGradient(sx - 20, sy - 10, 10, sx, sy, 112);
        sg.addColorStop(0, "#FFF6D8");
        sg.addColorStop(0.6, "#FFD98A");
        sg.addColorStop(1, "#FF9E3D");
        g.fillStyle = sg;
        g.beginPath();
        g.arc(sx, sy, 110, 0, 6.29);
        g.fill();
        // Faint top edge of the flight zone.
        g.strokeStyle = "rgba(255,255,255,0.12)";
        g.lineWidth = 1.5;
        g.setLineDash([8, 8]);
        g.beginPath();
        g.moveTo(0, TOP_Y);
        g.lineTo(W, TOP_Y);
        g.stroke();
        g.setLineDash([]);
      }

      function drawShield(s) {
        var fade = s.dur - s.t < 1 ? (s.dur - s.t) : 1;
        var blink = s.dur - s.t < 1 && Math.floor(time * 8) % 2 === 0 ? 0.45 : 1;
        g.globalAlpha = fade * blink;
        g.fillStyle = "rgba(80,160,255,0.16)";
        g.beginPath();
        g.arc(s.x, s.y, s.r, 0, 6.29);
        g.fill();
        g.strokeStyle = "rgba(120,200,255,0.9)";
        g.lineWidth = 2.5;
        g.beginPath();
        g.arc(s.x, s.y, s.r, 0, 6.29);
        g.stroke();
        g.strokeStyle = "rgba(160,220,255,0.55)";
        g.lineWidth = 2;
        g.setLineDash([10, 8]);
        g.beginPath();
        g.arc(s.x, s.y, s.r - 9, time * 0.8, time * 0.8 + 6.29);
        g.stroke();
        g.setLineDash([]);
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.font = "20px serif";
        g.fillText("🛡️", s.x, s.y - 14);
        g.font = "700 12px system-ui, sans-serif";
        g.fillStyle = "#CFEBFF";
        g.fillText(ctx.t("shieldZone"), s.x, s.y + 12);
        g.globalAlpha = 1;
      }

      function drawColumn(c) {
        if (c.state === "warn") {
          g.fillStyle = "rgba(255,90,90,0.07)";
          g.fillRect(c.x - c.w / 2, 0, c.w, H);
          var flash = 0.4 + 0.6 * Math.abs(Math.sin(time * 10));
          g.strokeStyle = "rgba(255,90,90," + flash.toFixed(2) + ")";
          g.lineWidth = 3;
          g.setLineDash([8, 8]);
          g.beginPath();
          g.moveTo(c.x, 0);
          g.lineTo(c.x, H);
          g.stroke();
          g.setLineDash([]);
          g.textAlign = "center";
          g.textBaseline = "middle";
          g.font = "24px serif";
          g.fillText("⚠️", c.x, 30);
          g.fillText("⚠️", c.x, H - 20);
        } else {
          var alpha = c.state === "fade" ? clamp(1 - c.t / FADE_DUR, 0, 1) : 1;
          g.globalAlpha = alpha;
          var grad = g.createLinearGradient(c.x - c.w / 2, 0, c.x + c.w / 2, 0);
          grad.addColorStop(0, "rgba(255,120,40,0)");
          grad.addColorStop(0.25, "rgba(255,138,61,0.75)");
          grad.addColorStop(0.5, "#FFF3B0");
          grad.addColorStop(0.75, "rgba(255,138,61,0.75)");
          grad.addColorStop(1, "rgba(255,120,40,0)");
          g.fillStyle = grad;
          g.shadowBlur = 22;
          g.shadowColor = "#FF8A3D";
          g.fillRect(c.x - c.w / 2, 0, c.w, H);
          g.shadowBlur = 0;
          g.fillStyle = "rgba(255,255,255,0.85)";
          g.fillRect(c.x - 3, 0, 6, H);
          g.globalAlpha = 1;
        }
      }

      function drawShip() {
        g.save();
        g.translate(ship.x, ship.y);
        if (invulnT > 0 && Math.floor(time * 12) % 2 === 0) g.globalAlpha = 0.35;
        g.rotate(clamp(ship.vx / 900, -0.35, 0.35));
        // Engine flame.
        var fl = 8 + Math.sin(time * 30) * 3;
        g.fillStyle = "rgba(255,160,60,0.9)";
        g.beginPath();
        g.moveTo(-6, 13);
        g.lineTo(0, 13 + fl + 6);
        g.lineTo(6, 13);
        g.closePath();
        g.fill();
        // Hull.
        var hg = g.createLinearGradient(0, -18, 0, 15);
        hg.addColorStop(0, "#FFE9B0");
        hg.addColorStop(1, "#FF8A3D");
        g.fillStyle = hg;
        g.strokeStyle = "#B3541E";
        g.lineWidth = 2;
        g.beginPath();
        g.moveTo(0, -18);
        g.lineTo(-16, 14);
        g.lineTo(16, 14);
        g.closePath();
        g.fill();
        g.stroke();
        // Sun cockpit.
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.font = "15px serif";
        g.fillText("☀️", 0, 2);
        g.restore();
        if (inShield()) {
          g.strokeStyle = "rgba(120,200,255,0.9)";
          g.lineWidth = 2.5;
          g.beginPath();
          g.arc(ship.x, ship.y, 26 + Math.sin(time * 5) * 2, 0, 6.29);
          g.stroke();
        }
      }

      function draw() {
        drawBackground();
        var i;
        for (i = 0; i < shields.length; i++) drawShield(shields[i]);
        for (i = 0; i < columns.length; i++) drawColumn(columns[i]);
        drawShip();
        for (i = 0; i < particles.length; i++) {
          var p = particles[i];
          g.globalAlpha = clamp(p.life / p.maxLife, 0, 1);
          g.fillStyle = p.color;
          g.beginPath();
          g.arc(p.x, p.y, p.r, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        g.textAlign = "center";
        g.textBaseline = "middle";
        g.font = "700 16px system-ui, sans-serif";
        for (i = 0; i < floats.length; i++) {
          g.globalAlpha = clamp(floats[i].life, 0, 1);
          g.fillStyle = floats[i].color;
          g.fillText(floats[i].text, floats[i].x, floats[i].y);
        }
        g.globalAlpha = 1;
        // Hearts, big and clear for young players.
        g.textAlign = "right";
        g.font = "20px system-ui, sans-serif";
        g.fillStyle = "#FF6B81";
        g.fillText(hearts(), W - 16, 24);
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
          lives = 3;
          bonus = 0;
          invulnT = 0;
          spawnT = 1.2;
          shieldT = 2.5;
          pointerDown = false;
          lastScore = -1;
          lastLevel = "";
          ship = { x: W / 2, y: H - 90, r: 15, vx: 0 };
          columns = [];
          shields = [];
          particles = [];
          floats = [];
          makeStars();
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
