/* CarboEvera — Stardust Flap (Carbo). Canvas game for games-engine.js.
   Redesign 2026-12-03: no pipe gates. Catch streaming stars (combo ×),
   drift through nebula clouds that slow you, and escape black holes whose
   gravity wells pull with different strengths. */
(function () {
  "use strict";
  window.CE_GAME = {
    size: { w: 960, h: 540 },
    strings: {
      en: {
        flapBtn: "Flap",
        starsHud: "Stars",
        tapHint: "Tap or press Space to flap — catch the stars!",
        starsCollected: "Stars caught",
        bestCombo: "Best combo",
        distance: "Distance"
      },
      vi: {
        flapBtn: "Vỗ cánh",
        starsHud: "Sao",
        tapHint: "Chạm hoặc nhấn Space để vỗ cánh — bắt các ngôi sao nhé!",
        starsCollected: "Sao đã bắt",
        bestCombo: "Combo cao nhất",
        distance: "Quãng đường"
      },
      fr: {
        flapBtn: "Coup d’aile",
        starsHud: "Étoiles",
        tapHint: "Touche l’écran ou appuie sur Espace — attrape les étoiles !",
        starsCollected: "Étoiles attrapées",
        bestCombo: "Meilleur combo",
        distance: "Distance"
      }
    },
    rules: {
      en: "<p>Carbo is a tiny grain of stardust flying through a young solar system. Catch the stars streaming toward you!</p><p><b>How to play:</b> Tap the canvas, press <b>Space</b>, or use the <b>Flap</b> button to flap upward. Gravity pulls you down between flaps.</p><p><b>Stars</b> score points. Catch them one after another to build a <b>combo</b> — up to <b>×5</b>! Rare <b>golden stars</b> are worth 5. Flying farther also adds points.</p><p><b>Nebula clouds</b> are soft and dreamy: inside one you drift slowly, your combo fades, and distance points pause. Float through or steer around them.</p><p><b>Black holes</b> are hungry! The glowing ring shows how far their gravity reaches — brighter rings pull harder. Flap to escape the pull, and never touch the dark core. Touching the top or bottom edge also ends the flight.</p><p><b>Stars:</b> score 50 for 1 star, 140 for 2 stars, and 300 for 3 stars.</p>",
      vi: "<p>Carbo là một hạt bụi sao nhỏ bé bay qua hệ Mặt Trời trẻ. Hãy bắt những ngôi sao đang bay về phía bạn!</p><p><b>Cách chơi:</b> Chạm vào màn hình, nhấn phím <b>Space</b>, hoặc dùng nút <b>Vỗ cánh</b> để vỗ cánh bay lên. Trọng lực sẽ kéo bạn xuống giữa các lần vỗ cánh.</p><p><b>Ngôi sao</b> cho điểm. Bắt sao liên tiếp để xây <b>combo</b> — tối đa <b>×5</b>! <b>Sao vàng</b> hiếm được 5 điểm. Bay càng xa càng thêm điểm.</p><p><b>Đám mây tinh vân</b> mềm và mơ màng: ở trong đó bạn trôi chậm lại, combo mờ dần và điểm quãng đường tạm dừng. Hãy trôi qua hoặc lách vòng qua.</p><p><b>Hố đen</b> rất háu ăn! Vòng sáng cho biết lực hút vươn tới đâu — vòng càng sáng, hút càng mạnh. Vỗ cánh để thoát khỏi lực hút, và đừng bao giờ chạm vào lõi đen. Chạm mép trên hoặc mép dưới cũng kết thúc chuyến bay.</p><p><b>Sao:</b> đạt 50 điểm được 1 sao, 140 điểm được 2 sao, và 300 điểm được 3 sao.</p>",
      fr: "<p>Carbo est un minuscule grain de poussière d’étoiles qui vole dans un jeune système solaire. Attrape les étoiles qui foncent vers toi !</p><p><b>Comment jouer :</b> touche l’écran, appuie sur <b>Espace</b> ou utilise le bouton <b>Coup d’aile</b> pour monter. La gravité te tire vers le bas entre deux coups d’aile.</p><p>Les <b>étoiles</b> rapportent des points. Attrape-les les unes après les autres pour construire un <b>combo</b> — jusqu’à <b>×5</b> ! Les rares <b>étoiles dorées</b> valent 5 points. Voler plus loin rapporte aussi des points.</p><p>Les <b>nuages de nébuleuse</b> sont doux et rêveurs : à l’intérieur, tu dérives lentement, ton combo s’efface et les points de distance se mettent en pause. Traverse-les ou contourne-les.</p><p>Les <b>trous noirs</b> ont très faim ! L’anneau lumineux montre jusqu’où leur gravité t’attire — plus l’anneau brille, plus l’attraction est forte. Donne des coups d’aile pour t’échapper, et ne touche jamais le cœur noir. Toucher le bord du haut ou du bas met aussi fin au vol.</p><p><b>Étoiles :</b> 50 points pour 1 étoile, 140 points pour 2 étoiles et 300 points pour 3 étoiles.</p>"
    },
    create: function (ctx) {
      var g = ctx.g, W = ctx.W, H = ctx.H;
      var alive = true, finished = false, flying = false;
      var time = 0, scroll = 0, dist = 0;
      var player = null, starItems = [], nebulae = [], holes = [], floats = [], trail = [], bgStars = [], sparks = [];
      var starsCaught = 0, starScore = 0, streak = 0, comboTimer = 0, bestMult = 1;
      var starT = 0.6, nebT = 5, bhT = 7, wingT = 0, shieldT = 0, inNebula = false;
      var lastHud = "", shooting = null;
      var BASE_X = 210;
      var GRAV = 880, FLAP_V = -335;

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
      function mult() { return Math.min(5, 1 + Math.floor(streak / 3)); }
      function distScore() { return Math.floor(dist / 260); }
      function currentScore() { return starScore + distScore(); }
      function speed() { return 170 + Math.min(140, time * 1.7); }
      function syncHud() {
        ctx.setScore(currentScore());
        var m = mult();
        var lv = ctx.t("starsHud") + ": " + starsCaught + (m > 1 ? " · ×" + m : "");
        if (lv !== lastHud) { lastHud = lv; ctx.setLevel(lv); }
      }
      function makeBgStars() {
        bgStars = [];
        for (var i = 0; i < 130; i++) {
          bgStars.push({ x: Math.random() * W, y: Math.random() * H, r: 0.7 + Math.random() * 1.8, p: 0.15 + Math.random() * 0.85, tw: Math.random() * 6.28 });
        }
      }
      function spawnStar() {
        var golden = ctx.rng() < 0.12;
        starItems.push({
          x: W + 40, baseY: 55 + ctx.rng() * (H - 110),
          amp: 8 + ctx.rng() * 22, freq: 1.2 + ctx.rng() * 2.2, phase: ctx.rng() * 6.28,
          spd: 0.9 + ctx.rng() * 0.4, golden: golden, r: golden ? 17 : 13,
          rot: ctx.rng() * 6.28, y: 0
        });
      }
      var NEB_HUES = [[255, 150, 200], [110, 220, 230], [170, 140, 255]];
      function spawnNebula() {
        var puffs = [];
        for (var i = 0; i < 8; i++) {
          puffs.push({ dx: (ctx.rng() - 0.5) * 1.5, dy: (ctx.rng() - 0.5) * 1.1, r: 0.35 + ctx.rng() * 0.4 });
        }
        nebulae.push({
          x: W + 200, y: 90 + ctx.rng() * (H - 180),
          rx: 110 + ctx.rng() * 70, ry: 58 + ctx.rng() * 42,
          vy: (ctx.rng() - 0.5) * 26, hue: NEB_HUES[Math.floor(ctx.rng() * 3)], puffs: puffs
        });
      }
      function spawnHole() {
        var strongP = Math.min(0.35, 0.08 + time * 0.003);
        var r = ctx.rng();
        var tier = r < strongP ? 2 : r < strongP + 0.38 ? 1 : 0;
        var conf = [
          { R: 150, pull: 310 },
          { R: 185, pull: 530 },
          { R: 222, pull: 770 }
        ][tier];
        var parts = [];
        for (var i = 0; i < 12; i++) parts.push({ a: ctx.rng() * 6.28, d: 0.25 + ctx.rng() * 0.75, s: 0.6 + ctx.rng() * 1.4 });
        holes.push({
          x: W + 260, y: 95 + ctx.rng() * (H - 190), tier: tier,
          R: conf.R, pull: conf.pull, coreR: 17, spin: ctx.rng() * 6.28, parts: parts
        });
      }
      function flap() {
        if (!alive || finished || !player) return;
        flying = true;
        player.vy = inNebula ? -245 : FLAP_V;
        wingT = 0.2;
        shieldT = 0.28; // brief gravity shield makes escapes feel fair
        ctx.sound("pop");
      }
      function endRun() {
        if (finished) return;
        finished = true;
        ctx.sound("hit");
        for (var i = 0; i < 22; i++) {
          sparks.push({ x: player.x, y: player.y, vx: (Math.random() - 0.5) * 260, vy: (Math.random() - 0.5) * 260, life: 0.7 + Math.random() * 0.5 });
        }
        var s = currentScore();
        var st = s >= 300 ? 3 : s >= 140 ? 2 : s >= 50 ? 1 : 0;
        var meters = Math.round(dist / 50);
        ctx.end(s, {
          won: false, stars: st,
          stats: [
            { label: ctx.t("starsCollected"), value: "★ " + starsCaught },
            { label: ctx.t("bestCombo"), value: "×" + bestMult },
            { label: ctx.t("distance"), value: meters + " m" }
          ],
          cardLines: [ctx.t("starsCollected") + ": " + starsCaught + " · " + ctx.t("bestCombo") + " ×" + bestMult + " · " + meters + " m"]
        });
      }

      function update(dt) {
        time += dt;
        var spd = flying ? speed() : 30;
        var i, p;
        if (wingT > 0) wingT -= dt;
        if (shieldT > 0) shieldT -= dt;
        // Trail.
        trail.unshift({ x: player.x, y: player.y, a: 0.55 });
        if (trail.length > 18) trail.pop();
        for (i = trail.length - 1; i >= 0; i--) {
          p = trail[i];
          p.x -= spd * dt;
          p.a -= dt * 1.4;
          if (p.a <= 0) trail.splice(i, 1);
        }
        for (i = floats.length - 1; i >= 0; i--) {
          floats[i].y -= 36 * dt;
          floats[i].life -= dt;
          if (floats[i].life <= 0) floats.splice(i, 1);
        }
        for (i = sparks.length - 1; i >= 0; i--) {
          p = sparks[i];
          p.x += p.vx * dt; p.y += p.vy * dt; p.vy += 300 * dt; p.life -= dt;
          if (p.life <= 0) sparks.splice(i, 1);
        }
        // Occasional shooting star (visual only).
        if (!shooting && Math.random() < dt * 0.12) {
          shooting = { x: W * (0.4 + Math.random() * 0.6), y: Math.random() * H * 0.3, vx: -520, vy: 210, life: 0.9 };
        }
        if (shooting) {
          shooting.x += shooting.vx * dt; shooting.y += shooting.vy * dt; shooting.life -= dt;
          if (shooting.life <= 0) shooting = null;
        }

        if (!flying) {
          player.y = H / 2 + Math.sin(time * 2.4) * 10;
          player.vy = 0;
          scroll += spd * dt;
          // A few slow decorative stars drift by.
          starT -= dt;
          if (starT <= 0 && starItems.length < 3) { spawnStar(); starT = 2.2; }
          for (i = starItems.length - 1; i >= 0; i--) {
            p = starItems[i];
            p.x -= 40 * dt;
            p.y = p.baseY + Math.sin(time * p.freq + p.phase) * p.amp;
            if (p.x < -40) starItems.splice(i, 1);
          }
          return;
        }

        scroll += spd * dt;
        // Nebula membership first (affects physics below).
        inNebula = false;
        for (i = 0; i < nebulae.length; i++) {
          var nb = nebulae[i];
          var ex = (player.x - nb.x) / nb.rx, ey = (player.y - nb.y) / nb.ry;
          if (ex * ex + ey * ey < 1) { inNebula = true; break; }
        }
        if (!inNebula) dist += spd * dt;

        // Combo timer.
        if (comboTimer > 0) {
          comboTimer -= dt * (inNebula ? 3 : 1);
          if (comboTimer <= 0 && streak > 0) { streak = 0; syncHud(); }
        }

        // Black-hole gravity.
        var ax = 0, ay = 0;
        var shield = shieldT > 0 ? 0.45 : 1;
        for (i = 0; i < holes.length; i++) {
          var bh = holes[i];
          var dx = bh.x - player.x, dy = bh.y - player.y;
          var d = Math.sqrt(dx * dx + dy * dy) || 1;
          if (d < bh.R) {
            var f = 1 - d / bh.R;
            var a = bh.pull * f * f * 1.9 * shield;
            ax += (dx / d) * a + (-dy / d) * a * 0.32;
            ay += (dy / d) * a + (dx / d) * a * 0.32;
          }
          if (d < bh.coreR + player.r * 0.62) { endRun(); return; }
        }

        // Player physics.
        player.vx += ax * dt;
        player.vx += (BASE_X - player.x) * 1.5 * dt; // gentle spring home
        player.vx *= Math.max(0, 1 - 0.55 * dt);
        player.x += player.vx * dt;
        if (player.x < 105) { player.x = 105; if (player.vx < 0) player.vx = 0; }
        if (player.x > 365) { player.x = 365; if (player.vx > 0) player.vx = 0; }
        var grav = GRAV * (inNebula ? 0.32 : 1);
        player.vy += (grav + ay) * dt;
        if (inNebula) player.vy *= Math.max(0, 1 - 1.7 * dt);
        player.vy = clamp(player.vy, -560, 500);
        player.y += player.vy * dt;
        if (player.y - player.r <= 2 || player.y + player.r >= H - 4) {
          player.y = clamp(player.y, player.r + 2, H - player.r - 4);
          endRun();
          return;
        }

        // Spawning.
        starT -= dt;
        if (starT <= 0) {
          spawnStar();
          starT = Math.max(0.42, 0.55 + ctx.rng() * 0.55 - time * 0.0012);
        }
        nebT -= dt;
        if (nebT <= 0) { spawnNebula(); nebT = 6 + ctx.rng() * 5; }
        bhT -= dt;
        if (bhT <= 0) {
          spawnHole();
          bhT = Math.max(3.4, 7.5 - time * 0.045) * (0.75 + ctx.rng() * 0.6);
        }

        // Stars.
        for (i = starItems.length - 1; i >= 0; i--) {
          p = starItems[i];
          p.x -= spd * p.spd * dt;
          p.y = p.baseY + Math.sin(time * p.freq + p.phase) * p.amp;
          var sdx = p.x - player.x, sdy = p.y - player.y;
          var cr = p.r + player.r + 7;
          if (sdx * sdx + sdy * sdy < cr * cr) {
            var before = mult();
            streak++;
            comboTimer = 2.6;
            var m = mult();
            if (m > bestMult) bestMult = m;
            var val = (p.golden ? 5 : 1) * m;
            starScore += val;
            starsCaught++;
            ctx.sound("pickup");
            floats.push({ x: p.x, y: p.y - 20, text: "+" + val, life: 0.9, big: p.golden });
            if (m > before) floats.push({ x: player.x, y: player.y - 34, text: "×" + m + "!", life: 1.1, big: true });
            starItems.splice(i, 1);
            syncHud();
          } else if (p.x < -40) {
            starItems.splice(i, 1);
          }
        }
        // Nebulae drift.
        for (i = nebulae.length - 1; i >= 0; i--) {
          p = nebulae[i];
          p.x -= spd * 0.5 * dt;
          p.y += p.vy * dt;
          if (p.y < p.ry * 0.6) { p.y = p.ry * 0.6; p.vy = Math.abs(p.vy); }
          if (p.y > H - p.ry * 0.6) { p.y = H - p.ry * 0.6; p.vy = -Math.abs(p.vy); }
          if (p.x + p.rx < -60) nebulae.splice(i, 1);
        }
        // Black holes drift + core re-check after movement.
        for (i = holes.length - 1; i >= 0; i--) {
          p = holes[i];
          p.x -= spd * 0.82 * dt;
          p.spin += dt * (1.6 + p.tier * 0.7);
          var hdx = p.x - player.x, hdy = p.y - player.y;
          if (hdx * hdx + hdy * hdy < Math.pow(p.coreR + player.r * 0.62, 2)) { endRun(); return; }
          if (p.x + p.R < -80) holes.splice(i, 1);
        }
        syncHud();
      }

      function starPath(x, y, r, rot) {
        g.beginPath();
        for (var i = 0; i < 10; i++) {
          var rad = i % 2 === 0 ? r : r * 0.48;
          var a = rot + i * Math.PI / 5 - Math.PI / 2;
          var px = x + Math.cos(a) * rad, py = y + Math.sin(a) * rad;
          if (i === 0) g.moveTo(px, py); else g.lineTo(px, py);
        }
        g.closePath();
      }
      function drawBackground() {
        var grad = g.createLinearGradient(0, 0, 0, H);
        grad.addColorStop(0, "#0B1026");
        grad.addColorStop(0.6, "#141C42");
        grad.addColorStop(1, "#1E2A5C");
        g.fillStyle = grad;
        g.fillRect(0, 0, W, H);
        // Distant decorative nebula wash (not gameplay clouds).
        var neb = g.createRadialGradient(760, 80, 10, 760, 80, 260);
        neb.addColorStop(0, "rgba(140,110,255,0.16)");
        neb.addColorStop(1, "rgba(140,110,255,0)");
        g.fillStyle = neb;
        g.fillRect(480, -180, 520, 520);
        neb = g.createRadialGradient(120, 470, 10, 120, 470, 220);
        neb.addColorStop(0, "rgba(70,200,220,0.11)");
        neb.addColorStop(1, "rgba(70,200,220,0)");
        g.fillStyle = neb;
        g.fillRect(-120, 240, 480, 480);
        // Parallax starfield.
        for (var i = 0; i < bgStars.length; i++) {
          var s = bgStars[i];
          var sx = ((s.x - scroll * 0.2 * s.p) % W + W) % W;
          g.globalAlpha = 0.3 + 0.7 * Math.abs(Math.sin(time * 1.5 + s.tw));
          g.fillStyle = "#FFE9B0";
          g.beginPath();
          g.arc(sx, s.y, s.r, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        if (shooting) {
          g.strokeStyle = "rgba(255,240,200," + clamp(shooting.life, 0, 1) + ")";
          g.lineWidth = 2;
          g.beginPath();
          g.moveTo(shooting.x, shooting.y);
          g.lineTo(shooting.x + 46, shooting.y - 18);
          g.stroke();
        }
        // Edge danger glow.
        var edgeA = 0.35 + 0.3 * Math.sin(time * 4);
        g.fillStyle = "rgba(255,150,110," + edgeA.toFixed(3) + ")";
        g.fillRect(0, 0, W, 3);
        g.fillRect(0, H - 3, W, 3);
      }
      function drawNebula(nb) {
        var c = nb.hue;
        for (var i = 0; i < nb.puffs.length; i++) {
          var p = nb.puffs[i];
          var px = nb.x + p.dx * nb.rx * 0.55, py = nb.y + p.dy * nb.ry * 0.55;
          var pr = nb.rx * p.r;
          var rg = g.createRadialGradient(px, py, 2, px, py, pr);
          rg.addColorStop(0, "rgba(" + c[0] + "," + c[1] + "," + c[2] + ",0.34)");
          rg.addColorStop(0.6, "rgba(" + c[0] + "," + c[1] + "," + c[2] + ",0.16)");
          rg.addColorStop(1, "rgba(" + c[0] + "," + c[1] + "," + c[2] + ",0)");
          g.fillStyle = rg;
          g.beginPath();
          g.arc(px, py, pr, 0, 6.29);
          g.fill();
        }
        // Sparkles inside the cloud.
        g.fillStyle = "rgba(255,255,255,0.75)";
        for (var k = 0; k < 5; k++) {
          var a = time * 0.7 + k * 1.9 + nb.x * 0.01;
          var sx = nb.x + Math.cos(a) * nb.rx * 0.5, sy = nb.y + Math.sin(a * 1.3) * nb.ry * 0.45;
          g.globalAlpha = 0.35 + 0.4 * Math.abs(Math.sin(time * 2 + k));
          g.beginPath(); g.arc(sx, sy, 1.8, 0, 6.29); g.fill();
        }
        g.globalAlpha = 1;
      }
      function drawHole(bh) {
        var tierA = [0.13, 0.22, 0.32][bh.tier];
        // Gravity well rings (brighter = stronger pull).
        g.strokeStyle = "rgba(190,150,255," + (tierA + 0.06 * Math.sin(time * 3)).toFixed(3) + ")";
        g.lineWidth = 2;
        g.setLineDash([10, 9]);
        g.lineDashOffset = -time * 26;
        g.beginPath(); g.arc(bh.x, bh.y, bh.R, 0, 6.29); g.stroke();
        g.strokeStyle = "rgba(255,170,120," + (tierA * 0.9).toFixed(3) + ")";
        g.beginPath(); g.arc(bh.x, bh.y, bh.R * 0.55, 0, 6.29); g.stroke();
        g.setLineDash([]);
        // Spiraling dust particles.
        g.fillStyle = "#FFD9A0";
        for (var i = 0; i < bh.parts.length; i++) {
          var p = bh.parts[i];
          var rr2 = bh.R * (0.2 + 0.75 * ((p.d + time * 0.05 * p.s) % 1));
          var a = p.a + time * (1.1 + p.s) + (bh.R - rr2) * 0.02;
          g.globalAlpha = 0.25 + 0.55 * (1 - rr2 / bh.R);
          g.beginPath();
          g.arc(bh.x + Math.cos(a) * rr2, bh.y + Math.sin(a) * rr2 * 0.62, 1.9, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        // Accretion disk.
        g.save();
        g.translate(bh.x, bh.y);
        g.rotate(-0.32);
        var dg = g.createLinearGradient(-bh.coreR * 3.4, 0, bh.coreR * 3.4, 0);
        dg.addColorStop(0, "rgba(255,140,80,0)");
        dg.addColorStop(0.3, "rgba(255,160,90,0.85)");
        dg.addColorStop(0.5, "rgba(255,225,170,0.95)");
        dg.addColorStop(0.7, "rgba(190,120,255,0.85)");
        dg.addColorStop(1, "rgba(150,90,255,0)");
        g.fillStyle = dg;
        g.beginPath();
        g.ellipse(0, 0, bh.coreR * 3.4, bh.coreR * 0.85, 0, 0, 6.29);
        g.fill();
        g.strokeStyle = "rgba(255,200,140,0.7)";
        g.lineWidth = 2;
        g.setLineDash([14, 10]);
        g.lineDashOffset = -time * 60;
        g.beginPath();
        g.ellipse(0, 0, bh.coreR * 2.5, bh.coreR * 0.62, 0, 0, 6.29);
        g.stroke();
        g.setLineDash([]);
        g.restore();
        // Core with glowing rim.
        g.shadowBlur = 22;
        g.shadowColor = "#B478FF";
        g.fillStyle = "#05030D";
        g.beginPath(); g.arc(bh.x, bh.y, bh.coreR, 0, 6.29); g.fill();
        g.shadowBlur = 0;
        g.strokeStyle = "rgba(255,205,150,0.95)";
        g.lineWidth = 2.4;
        g.beginPath(); g.arc(bh.x, bh.y, bh.coreR + 1.5, 0, 6.29); g.stroke();
      }
      function drawStarItem(p) {
        var pulse = 1 + Math.sin(time * 4 + p.phase) * 0.1;
        var glowR = p.r * 2.6;
        var glow = g.createRadialGradient(p.x, p.y, 2, p.x, p.y, glowR);
        glow.addColorStop(0, p.golden ? "rgba(255,205,80,0.55)" : "rgba(255,233,176,0.4)");
        glow.addColorStop(1, "rgba(255,233,176,0)");
        g.fillStyle = glow;
        g.beginPath(); g.arc(p.x, p.y, glowR, 0, 6.29); g.fill();
        g.shadowBlur = p.golden ? 16 : 9;
        g.shadowColor = p.golden ? "#FFC850" : "#FFE9B0";
        g.fillStyle = p.golden ? "#FFC850" : "#FFE9B0";
        starPath(p.x, p.y, p.r * pulse, p.rot + time * 0.8);
        g.fill();
        g.shadowBlur = 0;
        g.fillStyle = p.golden ? "#FFF3D6" : "#FFFDF5";
        starPath(p.x, p.y, p.r * 0.5 * pulse, p.rot + time * 0.8);
        g.fill();
      }
      function drawPlayer() {
        for (var i = trail.length - 1; i >= 0; i--) {
          var p = trail[i];
          g.globalAlpha = Math.max(0, p.a) * 0.65;
          g.fillStyle = "#FFD98A";
          g.beginPath();
          g.arc(p.x, p.y, player.r * (0.3 + 0.5 * p.a), 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        g.save();
        g.translate(player.x, player.y);
        g.rotate(clamp(player.vy / 950, -0.42, 0.52));
        // Wing (fast flutter right after a flap).
        var wingA = wingT > 0 ? -0.9 + Math.sin(time * 46) * 0.55 : -0.45 + Math.sin(time * 9) * 0.18;
        g.fillStyle = "rgba(255,233,176,0.92)";
        g.beginPath();
        g.ellipse(-13, 3, 10.5, 5, wingA, 0, 6.29);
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
        for (i = 0; i < nebulae.length; i++) drawNebula(nebulae[i]);
        for (i = 0; i < holes.length; i++) drawHole(holes[i]);
        for (i = 0; i < starItems.length; i++) drawStarItem(starItems[i]);
        drawPlayer();
        // End sparks.
        g.fillStyle = "#FFE9B0";
        for (i = 0; i < sparks.length; i++) {
          g.globalAlpha = clamp(sparks[i].life, 0, 1);
          g.beginPath(); g.arc(sparks[i].x, sparks[i].y, 2.4, 0, 6.29); g.fill();
        }
        g.globalAlpha = 1;
        // Nebula fog while inside (soft vision blur).
        if (inNebula && flying) {
          var fog = g.createRadialGradient(player.x, player.y, 60, player.x, player.y, 420);
          fog.addColorStop(0, "rgba(220,200,255,0)");
          fog.addColorStop(1, "rgba(220,200,255,0.30)");
          g.fillStyle = fog;
          g.fillRect(0, 0, W, H);
        }
        // Floating texts.
        g.textAlign = "center";
        g.textBaseline = "middle";
        for (i = 0; i < floats.length; i++) {
          var f = floats[i];
          g.font = f.big ? "800 22px system-ui, sans-serif" : "700 16px system-ui, sans-serif";
          g.globalAlpha = clamp(f.life, 0, 1);
          g.fillStyle = f.big ? "#FFD98A" : "#FFF3D6";
          g.fillText(f.text, f.x, f.y);
        }
        g.globalAlpha = 1;
        // Combo meter.
        if (flying && streak > 0) {
          var m = mult();
          var wBar = 120, frac = clamp(comboTimer / 2.6, 0, 1);
          var bx = player.x - wBar / 2, by = player.y - player.r - 22;
          g.fillStyle = "rgba(11,16,38,0.55)";
          rr(bx, by, wBar, 7, 3.5); g.fill();
          g.fillStyle = m >= 4 ? "#FFC850" : "#8CE8FF";
          rr(bx, by, wBar * frac, 7, 3.5); g.fill();
        }
        // Start hint.
        if (!flying) {
          var msg = ctx.t("tapHint");
          g.font = "700 19px system-ui, sans-serif";
          var tw = g.measureText(msg).width;
          var pw = tw + 44, ph = 42, px = W / 2 - pw / 2, py = H * 0.68;
          g.fillStyle = "rgba(11,16,38,0.8)";
          rr(px, py, pw, ph, 21);
          g.fill();
          g.strokeStyle = "rgba(255,217,138,0.6)";
          g.lineWidth = 1.5;
          rr(px, py, pw, ph, 21);
          g.stroke();
          g.fillStyle = "#FFF3D6";
          g.fillText(msg, W / 2, py + ph / 2 + 1);
        }
      }

      /* Test hook (engine already exposes CE_ENGINE for tests). */
      window.CE_FLAP_STATE = function () {
        var nh = null, ns = null;
        for (var i = 0; i < holes.length; i++) {
          if (!nh || Math.abs(holes[i].x - player.x) < Math.abs(nh.x - player.x)) nh = holes[i];
        }
        for (var j = 0; j < starItems.length; j++) {
          var si = starItems[j];
          if (si.x > player.x - 30 && (!ns || si.x < ns.x)) ns = si;
        }
        return {
          x: player ? player.x : 0, y: player ? player.y : 0, vy: player ? player.vy : 0,
          stars: starsCaught, score: currentScore(), flying: flying, inNebula: inNebula,
          holes: holes.length, nebulae: nebulae.length, starItems: starItems.length,
          holeX: nh ? nh.x : null, holeY: nh ? nh.y : null, holeTier: nh ? nh.tier : null,
          starX: ns ? ns.x : null, starY: ns ? ns.y : null
        };
      };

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
          dist = 0;
          starsCaught = 0;
          starScore = 0;
          streak = 0;
          comboTimer = 0;
          bestMult = 1;
          starT = 0.6;
          nebT = 5;
          bhT = 7;
          wingT = 0;
          shieldT = 0;
          inNebula = false;
          lastHud = "";
          shooting = null;
          player = { x: BASE_X, y: H / 2, vx: 0, vy: 0, r: 15 };
          starItems = [];
          nebulae = [];
          holes = [];
          floats = [];
          trail = [];
          sparks = [];
          makeBgStars();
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
