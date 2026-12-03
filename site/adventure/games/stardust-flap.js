/* CarboEvera — Stardust Flap (Carbo). Canvas game for games-engine.js. */
(function () {
  "use strict";
  window.CE_GAME = {
    size: { w: 800, h: 500 },
    strings: {
      en: {
        flapBtn: "Flap",
        gates: "Gates",
        tapHint: "Tap or press Space to flap!",
        atomText: "Atom +2"
      },
      vi: {
        flapBtn: "Vỗ cánh",
        gates: "Cổng",
        tapHint: "Chạm màn hình hoặc nhấn Space để vỗ cánh!",
        atomText: "Nguyên tử +2"
      },
      fr: {
        flapBtn: "Coup d’aile",
        gates: "Portes",
        tapHint: "Touche l’écran ou appuie sur Espace pour battre des ailes !",
        atomText: "Atome +2"
      }
    },
    rules: {
      en: "<p>Carbo is a tiny grain of stardust flying through a young solar system. Guide the grain through the meteor gates!</p><p><b>How to play:</b> Tap the canvas, press <b>Space</b>, or use the <b>Flap</b> button to flap upward. Gravity pulls you down between flaps.</p><p>Each gate you pass scores <b>+1</b>. Atoms ⚛️ score <b>+2</b> but make you fly a little faster. The gates slowly get narrower and faster. Do not touch a meteor or the bottom of the screen!</p><p><b>Stars:</b> score 5 for 1 star, 15 for 2 stars, and 30 for 3 stars.</p>",
      vi: "<p>Carbo là một hạt bụi sao nhỏ bé bay qua hệ Mặt Trời trẻ. Hãy dẫn hạt bụi vượt qua các cổng thiên thạch!</p><p><b>Cách chơi:</b> Chạm vào màn hình, nhấn phím <b>Space</b>, hoặc dùng nút <b>Vỗ cánh</b> để vỗ cánh bay lên. Trọng lực sẽ kéo bạn xuống giữa các lần vỗ cánh.</p><p>Mỗi cổng vượt qua được <b>+1</b> điểm. Nguyên tử ⚛️ được <b>+2</b> điểm nhưng khiến bạn bay nhanh hơn một chút. Các cổng sẽ dần hẹp lại và nhanh hơn. Đừng chạm vào thiên thạch hay đáy màn hình!</p><p><b>Sao:</b> đạt 5 điểm được 1 sao, 15 điểm được 2 sao, và 30 điểm được 3 sao.</p>",
      fr: "<p>Carbo est un minuscule grain de poussière d’étoiles qui vole dans un jeune système solaire. Guide le grain à travers les portes de météorites !</p><p><b>Comment jouer :</b> touche l’écran, appuie sur <b>Espace</b> ou utilise le bouton <b>Coup d’aile</b> pour monter. La gravité te tire vers le bas entre deux coups d’aile.</p><p>Chaque porte franchie rapporte <b>+1</b> point. Les atomes ⚛️ rapportent <b>+2</b> points, mais te font voler un peu plus vite. Les portes deviennent peu à peu plus étroites et plus rapides. Ne touche ni une météorite ni le bas de l’écran !</p><p><b>Étoiles :</b> 5 points pour 1 étoile, 15 points pour 2 étoiles et 30 points pour 3 étoiles.</p>"
    },
    create: function (ctx) {
      var g = ctx.g, W = ctx.W, H = ctx.H;
      var alive = true, finished = false, flying = false;
      var time = 0, scroll = 0;
      var player = null, columns = [], pickups = [], floats = [], trail = [], stars = [];
      var gates = 0, atoms = 0, speedBoost = 0, pickupT = 3.2;
      var lastLevel = "";
      var COL_W = 72, PLAYER_X = 180;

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
      function circleRect(cx, cy, cr, rx, ry, rw, rh) {
        var nx = clamp(cx, rx, rx + rw), ny = clamp(cy, ry, ry + rh);
        var dx = cx - nx, dy = cy - ny;
        return dx * dx + dy * dy < cr * cr;
      }
      function currentScore() { return gates + atoms * 2; }
      function currentSpeed() { return Math.min(268, 148 + gates * 2.6 + speedBoost); }
      function syncHud() {
        ctx.setScore(currentScore());
        var lv = ctx.t("gates") + ": " + gates;
        if (lv !== lastLevel) { lastLevel = lv; ctx.setLevel(lv); }
      }
      function makeStars() {
        stars = [];
        for (var i = 0; i < 90; i++) {
          stars.push({ x: ctx.rng() * W, y: ctx.rng() * H, r: 0.8 + ctx.rng() * 1.7, p: 0.25 + ctx.rng() * 0.75, tw: ctx.rng() * 6.28 });
        }
      }
      function spawnColumn(x) {
        var gapH = clamp(172 - gates * 1.3, 118, 172);
        var gapY = gapH / 2 + 38 + ctx.rng() * (H - gapH - 76);
        var speckles = [];
        for (var k = 0; k < 8; k++) {
          speckles.push({ fx: 0.14 + ctx.rng() * 0.72, fy: ctx.rng(), r: 2 + ctx.rng() * 4, top: k % 2 === 0 });
        }
        columns.push({ x: x, gapY: gapY, gapH: gapH, passed: false, speckles: speckles });
      }
      function spawnPickup() {
        pickups.push({ x: W + 30, y: 60 + ctx.rng() * (H - 120), r: 15, phase: ctx.rng() * 6.28 });
      }
      function flap() {
        if (!alive || finished || !player) return;
        flying = true;
        player.vy = -305;
        ctx.sound("pop");
      }
      function endRun() {
        if (finished) return;
        finished = true;
        ctx.sound("hit");
        var s = currentScore();
        var st = s >= 30 ? 3 : s >= 15 ? 2 : s >= 5 ? 1 : 0;
        ctx.end(s, { won: false, stars: st });
      }

      function update(dt) {
        time += dt;
        var speed = currentSpeed();
        var i, p;
        // Trail follows the grain and drifts left.
        trail.unshift({ x: player.x, y: player.y, a: 0.5 });
        if (trail.length > 16) trail.pop();
        for (i = trail.length - 1; i >= 0; i--) {
          p = trail[i];
          p.x -= (flying ? speed : 26) * dt;
          p.a -= dt * 1.5;
          if (p.a <= 0) trail.splice(i, 1);
        }
        for (i = floats.length - 1; i >= 0; i--) {
          floats[i].y -= 34 * dt;
          floats[i].life -= dt;
          if (floats[i].life <= 0) floats.splice(i, 1);
        }

        if (!flying) {
          player.y = H / 2 + Math.sin(time * 2.4) * 10;
          player.vy = 0;
          scroll += 26 * dt;
          return;
        }

        scroll += speed * dt;
        player.vy = Math.min(player.vy + 780 * dt, 430);
        player.y += player.vy * dt;
        if (player.y - player.r < 0) {
          player.y = player.r;
          if (player.vy < 0) player.vy = 0;
        }
        if (player.y + player.r >= H) {
          player.y = H - player.r;
          endRun();
          return;
        }

        var pr = player.r * 0.85; // forgiving hitbox for young players
        for (i = columns.length - 1; i >= 0; i--) {
          var col = columns[i];
          col.x -= speed * dt;
          var gapTop = col.gapY - col.gapH / 2;
          var gapBottom = col.gapY + col.gapH / 2;
          if (!col.passed && col.x + COL_W < player.x - player.r) {
            col.passed = true;
            gates++;
            ctx.sound("pop");
            syncHud();
          }
          if (circleRect(player.x, player.y, pr, col.x, 0, COL_W, gapTop) ||
              circleRect(player.x, player.y, pr, col.x, gapBottom, COL_W, H - gapBottom)) {
            endRun();
            return;
          }
          if (col.x + COL_W < -24) columns.splice(i, 1);
        }
        var last = columns[columns.length - 1];
        if (!last || last.x < W - 252) spawnColumn(W + 40);

        pickupT -= dt;
        if (pickupT <= 0) {
          spawnPickup();
          pickupT = 2.8 + ctx.rng() * 1.8;
        }
        for (i = pickups.length - 1; i >= 0; i--) {
          p = pickups[i];
          p.x -= speed * dt;
          var dx = p.x - player.x, dy = p.y - player.y;
          if (dx * dx + dy * dy < (player.r + 17) * (player.r + 17)) {
            atoms++;
            speedBoost = Math.min(62, speedBoost + 5);
            ctx.sound("pickup");
            floats.push({ x: p.x, y: p.y - 22, text: ctx.t("atomText"), life: 1 });
            pickups.splice(i, 1);
            syncHud();
          } else if (p.x < -30) {
            pickups.splice(i, 1);
          }
        }
      }

      function drawBackground() {
        var grad = g.createLinearGradient(0, 0, 0, H);
        grad.addColorStop(0, "#0B1026");
        grad.addColorStop(1, "#1B2650");
        g.fillStyle = grad;
        g.fillRect(0, 0, W, H);
        // Soft nebulas.
        var neb = g.createRadialGradient(630, 90, 10, 630, 90, 190);
        neb.addColorStop(0, "rgba(140,110,255,0.20)");
        neb.addColorStop(1, "rgba(140,110,255,0)");
        g.fillStyle = neb;
        g.fillRect(430, -110, 400, 400);
        neb = g.createRadialGradient(130, 430, 10, 130, 430, 170);
        neb.addColorStop(0, "rgba(70,200,220,0.14)");
        neb.addColorStop(1, "rgba(70,200,220,0)");
        g.fillStyle = neb;
        g.fillRect(-50, 250, 380, 380);
        // Parallax stars.
        g.fillStyle = "#FFE9B0";
        for (var i = 0; i < stars.length; i++) {
          var s = stars[i];
          var sx = ((s.x - scroll * 0.22 * s.p) % W + W) % W;
          g.globalAlpha = 0.35 + 0.65 * Math.abs(Math.sin(time * 1.6 + s.tw));
          g.beginPath();
          g.arc(sx, s.y, s.r, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        // Bottom danger line (touching the bottom ends the run).
        g.fillStyle = "#57406E";
        g.fillRect(0, H - 6, W, 6);
        g.fillStyle = "rgba(255,170,120,0.55)";
        g.fillRect(0, H - 8, W, 2);
      }

      function drawColumn(col) {
        var gapTop = col.gapY - col.gapH / 2;
        var gapBottom = col.gapY + col.gapH / 2;
        var grad = g.createLinearGradient(col.x, 0, col.x + COL_W, 0);
        grad.addColorStop(0, "#7D6752");
        grad.addColorStop(0.5, "#5D4A3A");
        grad.addColorStop(1, "#6E5844");
        g.fillStyle = grad;
        rr(col.x, -14, COL_W, gapTop + 14, 16);
        g.fill();
        rr(col.x, gapBottom, COL_W, H - gapBottom + 14, 16);
        g.fill();
        // Rounded light rims at the gap edges.
        g.fillStyle = "#C9A877";
        rr(col.x, gapTop - 9, COL_W, 9, 4);
        g.fill();
        rr(col.x, gapBottom, COL_W, 9, 4);
        g.fill();
        // Rocky speckles.
        g.fillStyle = "rgba(0,0,0,0.20)";
        for (var i = 0; i < col.speckles.length; i++) {
          var s = col.speckles[i];
          var sy = s.top ? 8 + s.fy * Math.max(10, gapTop - 22) : gapBottom + 12 + s.fy * Math.max(10, H - gapBottom - 24);
          g.beginPath();
          g.arc(col.x + s.fx * COL_W, sy, s.r, 0, 6.29);
          g.fill();
        }
      }

      function drawPlayer() {
        // Trail.
        for (var i = trail.length - 1; i >= 0; i--) {
          var p = trail[i];
          g.globalAlpha = Math.max(0, p.a) * 0.7;
          g.fillStyle = "#FFD98A";
          g.beginPath();
          g.arc(p.x, p.y, player.r * (0.35 + 0.5 * p.a), 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;

        g.save();
        g.translate(player.x, player.y);
        g.rotate(clamp(player.vy / 900, -0.4, 0.5));
        // Little wing.
        g.fillStyle = "rgba(255,233,176,0.9)";
        g.beginPath();
        g.ellipse(-13, 3, 10, 5, -0.5 + Math.sin(time * 18) * 0.25, 0, 6.29);
        g.fill();
        // Glowing grain body.
        g.shadowBlur = 18;
        g.shadowColor = "#FFD98A";
        var grad = g.createRadialGradient(-4, -5, 2, 0, 0, player.r + 3);
        grad.addColorStop(0, "#FFFDF5");
        grad.addColorStop(0.55, "#FFE9B0");
        grad.addColorStop(1, "#F5A623");
        g.fillStyle = grad;
        g.beginPath();
        g.arc(0, 0, player.r, 0, 6.29);
        g.fill();
        g.shadowBlur = 0;
        // Face.
        g.fillStyle = "#5B3A1A";
        g.beginPath(); g.arc(3, -3, 1.8, 0, 6.29); g.fill();
        g.beginPath(); g.arc(9, -3, 1.8, 0, 6.29); g.fill();
        g.strokeStyle = "#5B3A1A";
        g.lineWidth = 1.6;
        g.beginPath();
        g.arc(6, 1, 4, 0.15 * Math.PI, 0.85 * Math.PI);
        g.stroke();
        g.globalAlpha = 0.5;
        g.fillStyle = "#FF9E9E";
        g.beginPath(); g.arc(11, 3, 2.4, 0, 6.29); g.fill();
        g.globalAlpha = 1;
        g.restore();

        if (!flying) {
          g.strokeStyle = "rgba(255,217,138,0.8)";
          g.lineWidth = 2;
          g.setLineDash([6, 6]);
          g.beginPath();
          g.arc(player.x, player.y, player.r + 10 + Math.sin(time * 3) * 3, 0, 6.29);
          g.stroke();
          g.setLineDash([]);
        }
      }

      function draw() {
        drawBackground();
        var i;
        for (i = 0; i < columns.length; i++) drawColumn(columns[i]);
        // Atom pickups.
        g.textAlign = "center";
        g.textBaseline = "middle";
        for (i = 0; i < pickups.length; i++) {
          var p = pickups[i];
          var bob = Math.sin(time * 3 + p.phase) * 4;
          var pulse = 1 + Math.sin(time * 4 + p.phase) * 0.12;
          var glow = g.createRadialGradient(p.x, p.y + bob, 2, p.x, p.y + bob, 26);
          glow.addColorStop(0, "rgba(140,240,255,0.55)");
          glow.addColorStop(1, "rgba(140,240,255,0)");
          g.fillStyle = glow;
          g.beginPath();
          g.arc(p.x, p.y + bob, 26, 0, 6.29);
          g.fill();
          g.font = Math.round(24 * pulse) + "px serif";
          g.fillText("⚛️", p.x, p.y + bob + 1);
        }
        drawPlayer();
        // Floating texts.
        g.font = "700 17px system-ui, sans-serif";
        for (i = 0; i < floats.length; i++) {
          g.globalAlpha = clamp(floats[i].life, 0, 1);
          g.fillStyle = "#BFF3FF";
          g.fillText(floats[i].text, floats[i].x, floats[i].y);
        }
        g.globalAlpha = 1;
        // Start hint.
        if (!flying) {
          var msg = ctx.t("tapHint");
          g.font = "700 19px system-ui, sans-serif";
          var tw = g.measureText(msg).width;
          var pw = tw + 40, ph = 40, px = W / 2 - pw / 2, py = H * 0.66;
          g.fillStyle = "rgba(11,16,38,0.78)";
          rr(px, py, pw, ph, 20);
          g.fill();
          g.strokeStyle = "rgba(255,217,138,0.6)";
          g.lineWidth = 1.5;
          rr(px, py, pw, ph, 20);
          g.stroke();
          g.fillStyle = "#FFF3D6";
          g.fillText(msg, W / 2, py + ph / 2 + 1);
        }
      }

      ctx.onKey(function (e) {
        if (!alive || finished) return;
        if (e.down && (e.key === "action" || e.key === "up")) flap();
      });
      ctx.onPointer(function (e) {
        if (!alive || finished) return;
        if (e.type === "down") flap();
      });

      return {
        start: function () {
          ctx.dom.innerHTML = "";
          ctx.keys.left = ctx.keys.right = ctx.keys.up = ctx.keys.down = ctx.keys.action = false;
          finished = false;
          flying = false;
          time = 0;
          scroll = 0;
          gates = 0;
          atoms = 0;
          speedBoost = 0;
          pickupT = 3.2;
          lastLevel = "";
          player = { x: PLAYER_X, y: H / 2, vy: 0, r: 14 };
          columns = [];
          pickups = [];
          floats = [];
          trail = [];
          makeStars();
          spawnColumn(W + 60);
          ctx.setScore(0);
          syncHud();
          ctx.touchButtons([{ id: "action", label: ctx.t("flapBtn"), key: "action" }]);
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
