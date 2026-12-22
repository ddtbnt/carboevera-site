/* CarboEvera — Orbital Saucer Breaker (Helios & Oxy). Canvas game for games-engine.js. */
(function () {
  "use strict";
  window.CE_GAME = {
    size: { w: 800, h: 500 },
    strings: {
      en: {
        fireBtn: "FIRE",
        combo: "Combo",
        lives: "Lives",
        tapHint: "Tap to shoot — hold Space to keep firing!",
        shieldText: "Shield down!",
        bonusGold: "Golden saucer +150", bonusCrystal: "Crystal: rapid fire!", bonusComet: "Comet: double shot!", bonusSpread: "Star cluster: spread shot!", bonusDrone: "Repair drone: +1 life", bonusDroneFull: "Repair drone: lives full +100", bonusCore: "Shield core: shield on!", bonusSat: "Friendly satellite -100!", shieldBlock: "Shield blocked the hit!"
      },
      vi: {
        fireBtn: "BẮN",
        combo: "Chuỗi",
        lives: "Mạng",
        tapHint: "Chạm để bắn — giữ Space để bắn liên tục!",
        shieldText: "Khiên đã vỡ!",
        bonusGold: "Đĩa vàng +150", bonusCrystal: "Pha lê: bắn nhanh!", bonusComet: "Sao chổi: đạn đôi!", bonusSpread: "Cụm sao: đạn chùm!", bonusDrone: "Drone sửa chữa: +1 mạng", bonusDroneFull: "Drone sửa chữa: đầy mạng +100", bonusCore: "Lõi khiên: bật khiên!", bonusSat: "Vệ tinh bạn -100!", shieldBlock: "Khiên đã chặn cú chạm!"
      },
      fr: {
        fireBtn: "FEU",
        combo: "Combo",
        lives: "Vies",
        tapHint: "Touche pour tirer — maintiens Espace pour tirer en continu !",
        shieldText: "Bouclier brisé !",
        bonusGold: "Soucoupe dorée +150", bonusCrystal: "Cristal : tir rapide !", bonusComet: "Comète : tir double !", bonusSpread: "Amas d’étoiles : tir en éventail !", bonusDrone: "Drone réparateur : +1 vie", bonusDroneFull: "Drone réparateur : vies pleines +100", bonusCore: "Noyau : bouclier actif !", bonusSat: "Satellite ami -100 !", shieldBlock: "Le bouclier a bloqué le choc !"
      }
    },
    rules: {
      en: "<p>Helios and Oxy guard Earth orbit. Blast the falling asteroids and the zigzag saucers before they reach Earth!</p><p><b>Controls:</b> Move with the <b>◀ ▶</b> arrow keys, drag on the canvas, or use the touch buttons. Hold <b>Space</b> or the <b>FIRE</b> button to keep firing — tapping the canvas also fires.</p><p>Big asteroids split into two fragments. Saucers with a glowing ring have a shield and need <b>2 hits</b>. Hits in a row without a missed shot raise your combo up to <b>x5</b>. You have <b>3 lives</b>: an asteroid or saucer that reaches Earth or hits your turret costs one life.</p><p><b>Bonus flybys:</b> shoot the golden saucer for +150, the crystal for rapid fire, the comet for double shot, the star cluster for a 9-second spread shot that sweeps small fragments, the repair drone for +1 life (or +100 when lives are full), and the shield core for a temporary shield. Do <b>not</b> shoot the friendly satellite: -100 points and your combo resets.</p><p><b>Stars:</b> score 200 for 1 star, 800 for 2 stars, and 2000 for 3 stars.</p>",
      vi: "<p>Helios và Oxy bảo vệ quỹ đạo Trái Đất. Hãy bắn các thiên thạch rơi và đĩa bay zic-zac trước khi chúng chạm tới Trái Đất!</p><p><b>Điều khiển:</b> Di chuyển bằng phím mũi tên <b>◀ ▶</b>, kéo trên màn hình, hoặc dùng các nút cảm ứng. Giữ phím <b>Space</b> hoặc nút <b>BẮN</b> để bắn liên tục — chạm vào màn hình cũng bắn được.</p><p>Thiên thạch lớn vỡ thành hai mảnh. Đĩa bay có vòng sáng mang khiên chắn và cần <b>2 phát bắn</b>. Bắn trúng liên tiếp mà không hụt phát nào sẽ tăng chuỗi điểm tới <b>x5</b>. Bạn có <b>3 mạng</b>: thiên thạch hay đĩa bay chạm Trái Đất hoặc trúng tháp pháo sẽ mất một mạng.</p><p><b>Đối tượng thưởng:</b> bắn đĩa vàng được +150, pha lê để bắn nhanh, sao chổi để đạn đôi, cụm sao để bắn đạn chùm 9 giây quét các mảnh vỡ nhỏ, drone sửa chữa để +1 mạng (đầy mạng thì +100 điểm), lõi khiên để bật khiên tạm. <b>Đừng</b> bắn vệ tinh bạn: bị trừ 100 điểm và mất chuỗi.</p><p><b>Sao:</b> đạt 200 điểm được 1 sao, 800 điểm được 2 sao, và 2000 điểm được 3 sao.</p>",
      fr: "<p>Helios et Oxy gardent l’orbite de la Terre. Détruis les astéroïdes qui tombent et les soucoupes volantes en zigzag avant qu’ils n’atteignent la Terre !</p><p><b>Commandes :</b> déplace-toi avec les flèches <b>◀ ▶</b>, fais glisser ton doigt sur l’écran ou utilise les boutons tactiles. Maintiens <b>Espace</b> ou le bouton <b>FEU</b> pour tirer en continu — toucher l’écran permet aussi de tirer.</p><p>Les gros astéroïdes se brisent en deux fragments. Les soucoupes entourées d’un anneau lumineux ont un bouclier et demandent <b>2 tirs</b>. Enchaîner les tirs sans rater fait grimper ton multiplicateur jusqu’à <b>x5</b>. Tu as <b>3 vies</b> : un astéroïde ou une soucoupe qui atteint la Terre ou touche ta tourelle te coûte une vie.</p><p><b>Bonus volants :</b> vise la soucoupe dorée pour +150, le cristal pour le tir rapide, la comète pour le tir double, l’amas d’étoiles pour un tir en éventail de 9 secondes contre les petits fragments, le drone réparateur pour +1 vie (ou +100 si les vies sont pleines) et le noyau pour un bouclier temporaire. Ne tire <b>pas</b> sur le satellite ami : -100 points et combo perdu.</p><p><b>Étoiles :</b> 200 points pour 1 étoile, 800 points pour 2 étoiles et 2 000 points pour 3 étoiles.</p>"
    },
    create: function (ctx) {
      var g = ctx.g, W = ctx.W, H = ctx.H;
      var alive = true, finished = false;
      var time = 0, elapsed = 0;
      var turret = null, bullets = [], enemies = [], particles = [], floats = [], stars = [];
      var score = 0, lives = 3, streak = 0, mult = 1;
      var spawnT = 0.5, saucerT = 5, fireT = 0, muzzleT = 0;
      var pointerDown = false, pointerX = null;
      var invulnT = 0, shakeT = 0, hintT = 3.5;
      var bonuses = [], bonusT = 6, bonusBag = [];
      var rapidT = 0, doubleT = 0, spreadT = 0, shieldT = 0, toast = null;
      var reducedMotion = false;
      try { reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}
      var BONUS_KINDS = ["gold", "crystal", "comet", "spread", "drone", "core", "sat", "drone"];
      var lastLevel = "";
      var EARTH_Y = H - 16;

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
      function hearts() {
        var h = "";
        for (var i = 0; i < 3; i++) h += i < lives ? "♥" : "♡";
        return h;
      }
      function syncHud() {
        var lv = ctx.t("combo") + " x" + mult + " · " + ctx.t("lives") + " " + hearts();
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
          if (lives < 3) {
            lives++;
            floats.push({ x: turret.x, y: EARTH_Y - 82, text: "+1 ♥", life: 1.1, color: "#8DFF9E" });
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
      function loseLife(e) {
        spawnParticles(e.x, Math.min(e.y, EARTH_Y - 6), "#FF9E7A", reducedMotion ? 5 : 16, 160);
        if (invulnT > 0) return;
        if (shieldT > 0) {
          shieldT = 0;
          invulnT = 1.3;
          showToast(ctx.t("shieldBlock"), "#6FE3FF");
          ctx.sound("pickup");
          syncHud();
          return;
        }
        lives--;
        resetCombo();
        invulnT = 1.3;
        shakeT = 0.3;
        ctx.sound("hit");
        syncHud();
        if (lives <= 0) endRun();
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
        // Bullets.
        for (i = bullets.length - 1; i >= 0; i--) {
          var b = bullets[i];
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
          // Reaching Earth or hitting the turret costs a life.
          var tdx = e.x - turret.x, tdy = e.y - (EARTH_Y - 20);
          if (e.y + e.r > EARTH_Y || tdx * tdx + tdy * tdy < (e.r + 26) * (e.r + 26)) {
            enemies.splice(i, 1);
            loseLife(e);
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
          if (consumed) bullets.splice(i, 1);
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

      function draw() {
        g.save();
        if (shakeT > 0 && !reducedMotion) {
          g.translate(Math.sin(time * 70) * shakeT * 14, Math.cos(time * 63) * shakeT * 10);
        }
        drawBackground();
        var i;
        for (i = 0; i < enemies.length; i++) {
          if (enemies[i].type === "saucer") drawSaucer(enemies[i]);
          else drawRock(enemies[i]);
        }
        // Bullets.
        for (i = 0; i < bullets.length; i++) {
          var b = bullets[i];
          g.strokeStyle = "rgba(255,243,176,0.6)";
          g.lineWidth = 3;
          g.beginPath();
          g.moveTo(b.x - (b.vx || 0) * 0.022, b.y - b.vy * 0.022);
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
          setLives: function (n) { lives = n; syncHud(); },
          clearField: function () { enemies = []; bonuses = []; bullets = []; },
          state: function () { return { score: score, lives: lives, mult: mult, rapidT: rapidT, doubleT: doubleT, spreadT: spreadT, shieldT: shieldT, bonuses: bonuses.length, bonusKinds: bonuses.map(function (o) { return o.kind; }), bullets: bullets.length, bulletVx: bullets.map(function (b) { return b.vx; }), enemies: enemies.length, fragments: enemies.filter(function (e) { return e.type === "frag"; }).length, toast: toast ? toast.text : null }; },
          protect: function () { lives = 3; invulnT = 999; },
          hurt: function () { invulnT = 0; loseLife({ x: turret.x, y: EARTH_Y - 10 }); }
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
          lives = 3;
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
          rapidT = 0; doubleT = 0; spreadT = 0; shieldT = 0; toast = null;
          particles = [];
          floats = [];
          makeStars();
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
