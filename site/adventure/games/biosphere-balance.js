/* CarboEvera — Biosphere Balance. Keep O2, CO2 and temperature in balance for 20 cycles. */
(function () {
"use strict";

var TOTAL_CYCLES = 20;
var BANDS = {
  o2: { lo: 18, hi: 24, min: 0, max: 32, dangerLo: 12, dangerHi: 30 },
  co2: { lo: 250, hi: 450, min: 0, max: 800, dangerLo: 120, dangerHi: 700 },
  temp: { lo: -1, hi: 2, min: -5, max: 6, dangerLo: -4, dangerHi: 5 }
};
var LEVERS = [
  { key: "photo", emoji: "🌿", nameKey: "leverPhoto", delayKey: "delayPhoto" },
  { key: "volcano", emoji: "🌋", nameKey: "leverVolcano", delayKey: "delayVolcano" },
  { key: "ocean", emoji: "🌊", nameKey: "leverOcean", delayKey: "delayOcean" },
  { key: "life", emoji: "🐾", nameKey: "leverLife", delayKey: "delayLife" }
];
var EVENTS = [
  { key: "evDust", dO2: 0, dCO2: 0, dTemp: -0.5 },
  { key: "evFlare", dO2: 0, dCO2: 0, dTemp: 0.4 },
  { key: "evRain", dO2: 0.2, dCO2: -15, dTemp: 0 },
  { key: "evBloom", dO2: 0.4, dCO2: -10, dTemp: 0 },
  { key: "evVolc", dO2: 0, dCO2: 20, dTemp: 0.2 },
  { key: "evIce", dO2: 0, dCO2: 0, dTemp: -0.3 }
];

function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }

window.CE_GAME = {
  size: { w: 800, h: 500 },
  strings: {
    en: {
      cycle: "Cycle", oxygen: "Oxygen", carbon: "Carbon dioxide", temperature: "Temperature",
      safe: "Safe", okWord: "✓ balanced", warnWord: "⚠ out of balance",
      leverPhoto: "Photosynthesis", leverVolcano: "Volcanoes", leverOcean: "Ocean", leverLife: "Life",
      delayPhoto: "acts next cycle: +O₂, −CO₂", delayVolcano: "acts next cycle: +CO₂, warmer",
      delayOcean: "acts in 2 cycles: −CO₂, cooler", delayLife: "acts now: −O₂, +CO₂ · boosts plants",
      nextCycle: "▶ Next cycle",
      startHint: "Set the four levers, then press Next cycle. Keep all three gauges in their green safe zones!",
      allSafe: "🌍 Perfect balance! +100 stability",
      warnPrefix: "⚠ Out of balance:",
      comingNext: "Coming effects", nextCycleFx: "next cycle", in2Cycles: "in 2 cycles", nothingPending: "nothing yet",
      winMsg: "🌍 A living, balanced world after 20 cycles!",
      extremeMsg: "💔 The biosphere collapsed — a gauge went too far!",
      unbalancedMsg: "🌫️ The world survived, but out of balance at the end.",
      evDust: "Asteroid dust cools the planet", evFlare: "A solar flare warms the sky",
      evRain: "Gentle rains wash the air", evBloom: "Ocean plankton bloom",
      evVolc: "A quiet volcano puffs", evIce: "Bright ice reflects sunlight",
      leverHint: "Use − and + (or ← → to choose a lever, ↑ ↓ to adjust, Space for next cycle). Watch out: effects arrive with delays!",
      ariaDecrease: "Decrease", ariaIncrease: "Increase"
    },
    vi: {
      cycle: "Chu kỳ", oxygen: "Oxi", carbon: "Cacbon điôxit", temperature: "Nhiệt độ",
      safe: "An toàn", okWord: "✓ cân bằng", warnWord: "⚠ mất cân bằng",
      leverPhoto: "Quang hợp", leverVolcano: "Núi lửa", leverOcean: "Đại dương", leverLife: "Sự sống",
      delayPhoto: "tác động chu kỳ sau: +O₂, −CO₂", delayVolcano: "tác động chu kỳ sau: +CO₂, ấm hơn",
      delayOcean: "tác động sau 2 chu kỳ: −CO₂, mát hơn", delayLife: "tác động ngay: −O₂, +CO₂ · giúp cây mạnh hơn",
      nextCycle: "▶ Chu kỳ tiếp",
      startHint: "Chỉnh bốn cần điều khiển rồi nhấn Chu kỳ tiếp. Hãy giữ cả ba thước đo trong vùng xanh an toàn!",
      allSafe: "🌍 Cân bằng hoàn hảo! +100 ổn định",
      warnPrefix: "⚠ Mất cân bằng:",
      comingNext: "Tác động sắp tới", nextCycleFx: "chu kỳ sau", in2Cycles: "sau 2 chu kỳ", nothingPending: "chưa có",
      winMsg: "🌍 Một thế giới sống động và cân bằng sau 20 chu kỳ!",
      extremeMsg: "💔 Sinh quyển sụp đổ — một thước đo đã đi quá xa!",
      unbalancedMsg: "🌫️ Thế giới sống sót, nhưng mất cân bằng ở cuối hành trình.",
      evDust: "Bụi tiểu hành tinh làm mát hành tinh", evFlare: "Bùng phát mặt trời sưởi ấm bầu trời",
      evRain: "Mưa nhẹ gột sạch không khí", evBloom: "Sinh vật phù du đại dương nở rộ",
      evVolc: "Một ngọn núi lửa lặng lẽ phun khói", evIce: "Băng sáng phản chiếu ánh nắng",
      leverHint: "Dùng − và + (hoặc ← → chọn cần, ↑ ↓ chỉnh, Space sang chu kỳ tiếp). Coi chừng: tác động đến chậm!",
      ariaDecrease: "Giảm", ariaIncrease: "Tăng"
    },
    fr: {
      cycle: "Cycle", oxygen: "Oxygène", carbon: "Dioxyde de carbone", temperature: "Température",
      safe: "Zone sûre", okWord: "✓ en équilibre", warnWord: "⚠ en déséquilibre",
      leverPhoto: "Photosynthèse", leverVolcano: "Volcans", leverOcean: "Océan", leverLife: "Vie",
      delayPhoto: "agit au cycle suivant : +O₂, −CO₂", delayVolcano: "agit au cycle suivant : +CO₂, plus chaud",
      delayOcean: "agit dans 2 cycles : −CO₂, plus frais", delayLife: "agit tout de suite : −O₂, +CO₂ · renforce les plantes",
      nextCycle: "▶ Cycle suivant",
      startHint: "Règle les quatre leviers, puis appuie sur Cycle suivant. Garde les trois jauges dans le vert !",
      allSafe: "🌍 Équilibre parfait ! +100 de stabilité",
      warnPrefix: "⚠ En déséquilibre :",
      comingNext: "Effets à venir", nextCycleFx: "cycle suivant", in2Cycles: "dans 2 cycles", nothingPending: "rien pour l’instant",
      winMsg: "🌍 Un monde vivant et équilibré après 20 cycles !",
      extremeMsg: "💔 La biosphère s’est effondrée — une jauge est allée trop loin !",
      unbalancedMsg: "🌫️ Le monde a survécu, mais en déséquilibre à la fin.",
      evDust: "La poussière d’astéroïde refroidit la planète", evFlare: "Une éruption solaire réchauffe le ciel",
      evRain: "Des pluies douces lavent l’air", evBloom: "Le plancton de l’océan fleurit",
      evVolc: "Un volcan paisible dégage un peu de gaz", evIce: "La glace étincelante renvoie la lumière du Soleil",
      leverHint: "Utilise − et + (ou ← → pour choisir un levier, ↑ ↓ pour régler, Espace pour le cycle suivant). Attention : les effets arrivent avec du retard !",
      ariaDecrease: "Diminuer", ariaIncrease: "Augmenter"
    }
  },
  rules: {
    en: "<p>You are the guardian of a young planet. For <b>20 cycles</b>, keep <b>oxygen</b>, <b>carbon dioxide</b>, and <b>temperature</b> inside their green safe zones.</p><p>Each cycle set four levers — 🌿 Photosynthesis, 🌋 Volcanoes, 🌊 Ocean, 🐾 Life — then press <b>Next cycle</b>. Effects arrive with <b>delays</b>: plants and volcanoes act next cycle, the ocean in 2 cycles, life right away (and it boosts plants).</p><p>A cycle with all gauges safe earns <b>+100</b>; each unsafe gauge costs <b>−40</b>. If any gauge goes extreme, the biosphere collapses. Gentle surprise events may visit every few cycles — and the young world slowly warms while CO₂ creeps up, so doing nothing won't work for long. Think ahead!</p>",
    vi: "<p>Bạn là người gìn giữ của một hành tinh trẻ. Trong <b>20 chu kỳ</b>, hãy giữ <b>oxi</b>, <b>cacbon điôxit</b> và <b>nhiệt độ</b> trong vùng xanh an toàn.</p><p>Mỗi chu kỳ, chỉnh bốn cần — 🌿 Quang hợp, 🌋 Núi lửa, 🌊 Đại dương, 🐾 Sự sống — rồi nhấn <b>Chu kỳ tiếp</b>. Tác động <b>không đến ngay</b>: cây và núi lửa tác động chu kỳ sau, đại dương sau 2 chu kỳ, sự sống tác động ngay (và giúp cây mạnh hơn).</p><p>Chu kỳ mà mọi thước đo an toàn được <b>+100</b>; mỗi thước đo mất an toàn trừ <b>−40</b>. Nếu một thước đo vượt ngưỡng cực đoan, sinh quyển sẽ sụp đổ. Thỉnh thoảng sẽ có sự kiện bất ngờ nhẹ nhàng — và thế giới trẻ ấm dần trong khi CO₂ cứ tăng, nên đứng yên sẽ không ổn lâu đâu. Hãy nghĩ trước!</p>",
    fr: "<p>Tu veilles sur une jeune planète. Pendant <b>20 cycles</b>, garde l’<b>oxygène</b>, le <b>dioxyde de carbone</b> et la <b>température</b> dans leurs zones vertes sûres.</p><p>À chaque cycle, règle quatre leviers — 🌿 Photosynthèse, 🌋 Volcans, 🌊 Océan, 🐾 Vie — puis appuie sur <b>Cycle suivant</b>. Les effets arrivent avec des <b>retards</b> : les plantes et les volcans agissent au cycle suivant, l’océan dans 2 cycles, la vie tout de suite (et elle renforce les plantes).</p><p>Un cycle où toutes les jauges sont sûres rapporte <b>+100</b> ; chaque jauge en danger coûte <b>−40</b>. Si une jauge va trop loin, la biosphère s’effondre. De petites surprises peuvent survenir tous les quelques cycles — et le jeune monde se réchauffe lentement pendant que le CO₂ augmente peu à peu, alors rester sans rien faire ne marchera pas longtemps. Réfléchis à l’avance !</p>"
  },
  create: function (ctx) {
    var g = ctx.g, W = ctx.W, H = ctx.H;
    var alive = true, ended = false, finished = false;
    var cycle = 0;
    var o2 = 21, co2 = 320, temp = 0.3;
    var levers = { photo: 1, volcano: 1, ocean: 1, life: 1 };
    var selected = 0;
    var pending = []; /* {at, dO2, dCO2, dTemp, src} */
    var eventKey = null, eventCycle = 0;
    var statusText = "", statusKind = "info"; /* info | ok | warn */
    var endTimer = -1, finalWon = false, finalStars = 0;
    var time = 0;
    var nextBtn = null;

    function t(k) { return ctx.t(k); }

    function inBand(v, b) { return v >= b.lo && v <= b.hi; }
    function violations() {
      var v = [];
      if (!inBand(o2, BANDS.o2)) v.push(t("oxygen"));
      if (!inBand(co2, BANDS.co2)) v.push(t("carbon"));
      if (!inBand(temp, BANDS.temp)) v.push(t("temperature"));
      return v;
    }
    function isExtreme() {
      return o2 < 12 || o2 > 30 || co2 < 120 || co2 > 700 || temp < -4 || temp > 5;
    }

    function updateLevel() {
      ctx.setLevel(t("cycle") + " " + Math.min(cycle + 1, TOTAL_CYCLES) + "/" + TOTAL_CYCLES);
    }

    function applyFx(fx) {
      o2 += fx.dO2; co2 += fx.dCO2; temp += fx.dTemp;
    }

    function finish(won, msgKey) {
      finished = true;
      finalWon = won;
      var sc = ctx.getScore();
      finalStars = won ? (sc >= 1800 ? 3 : sc >= 1200 ? 2 : 1) : 0;
      statusText = t(msgKey);
      statusKind = won ? "ok" : "warn";
      if (nextBtn) nextBtn.disabled = true;
      endTimer = 1.5;
    }

    function endOnce() {
      if (ended) return;
      ended = true;
      ctx.end(ctx.getScore(), { won: finalWon, stars: finalStars });
    }

    function nextCycle() {
      if (!alive || finished || ended) return;
      cycle++;
      eventKey = null;

      /* life acts immediately */
      applyFx({ dO2: -0.25 * levers.life, dCO2: 4 * levers.life, dTemp: 0 });

      /* schedule delayed effects */
      var effPhoto = levers.photo * (1 + 0.25 * levers.life);
      pending.push({ at: cycle + 1, dO2: 0.3 * effPhoto, dCO2: -9 * effPhoto, dTemp: 0, src: "🌿" });
      pending.push({ at: cycle + 1, dO2: 0, dCO2: 11 * levers.volcano, dTemp: 0.12 * levers.volcano, src: "🌋" });
      pending.push({ at: cycle + 2, dO2: 0, dCO2: -8 * levers.ocean, dTemp: -0.06 * levers.ocean, src: "🌊" });

      /* apply effects due now */
      var still = [];
      pending.forEach(function (fx) {
        if (fx.at <= cycle) applyFx(fx);
        else still.push(fx);
      });
      pending = still;

      /* baseline drift: the young world slowly warms, CO2 creeps up, O2 is used up */
      co2 += 4 + cycle * 0.8;
      temp += (co2 - 320) * 0.0014 - temp * 0.03;
      o2 -= 0.3;

      /* gentle event every ~5 cycles */
      if (cycle % 5 === 0 && cycle < TOTAL_CYCLES) {
        var ev = EVENTS[Math.floor(ctx.rng() * EVENTS.length)];
        applyFx(ev);
        eventKey = ev.key;
        eventCycle = cycle;
        ctx.sound("pop");
      }

      o2 = clamp(o2, 0, 40);
      co2 = clamp(co2, 0, 1000);
      temp = clamp(temp, -8, 8);

      /* scoring */
      var v = violations();
      if (v.length === 0) {
        ctx.addScore(100);
        statusText = t("allSafe");
        statusKind = "ok";
        ctx.sound("pickup");
      } else {
        ctx.setScore(Math.max(0, ctx.getScore() - 40 * v.length));
        statusText = t("warnPrefix") + " " + v.join(", ") + " −" + 40 * v.length;
        statusKind = "warn";
        ctx.sound("hit");
      }

      updateLevel();
      if (isExtreme()) { finish(false, "extremeMsg"); return; }
      if (cycle >= TOTAL_CYCLES) {
        if (violations().length === 0) finish(true, "winMsg");
        else finish(false, "unbalancedMsg");
      }
    }

    function adjustLever(key, delta) {
      if (!alive || finished) return;
      var nv = clamp(levers[key] + delta, 0, 3);
      if (nv !== levers[key]) {
        levers[key] = nv;
        ctx.sound("click");
        buildDom();
      }
    }

    /* ---------- DOM ---------- */
    function dots(v) {
      var s = "";
      for (var i = 0; i < 3; i++) s += i < v ? "●" : "○";
      return s;
    }

    function buildDom() {
      ctx.dom.innerHTML = "";
      LEVERS.forEach(function (lv, i) {
        var row = document.createElement("div");
        row.style.display = "flex";
        row.style.gap = "8px";
        row.style.alignItems = "center";
        row.style.justifyContent = "center";
        row.style.flexWrap = "wrap";
        row.style.margin = "5px 0";
        row.style.padding = "3px 6px";
        row.style.borderRadius = "10px";
        if (i === selected) row.style.outline = "2px solid #ffd166";

        var name = document.createElement("span");
        name.style.minWidth = "170px";
        name.style.textAlign = "left";
        name.style.fontWeight = "700";
        name.textContent = lv.emoji + " " + t(lv.nameKey);
        row.appendChild(name);

        var minus = document.createElement("button");
        minus.type = "button";
        minus.textContent = "−";
        minus.setAttribute("aria-label", t("ariaDecrease") + ": " + t(lv.nameKey));
        minus.addEventListener("click", function () { selected = i; adjustLever(lv.key, -1); });
        row.appendChild(minus);

        var val = document.createElement("span");
        val.style.minWidth = "74px";
        val.style.textAlign = "center";
        val.style.fontWeight = "700";
        val.textContent = dots(levers[lv.key]) + " " + levers[lv.key];
        row.appendChild(val);

        var plus = document.createElement("button");
        plus.type = "button";
        plus.textContent = "+";
        plus.setAttribute("aria-label", t("ariaIncrease") + ": " + t(lv.nameKey));
        plus.addEventListener("click", function () { selected = i; adjustLever(lv.key, 1); });
        row.appendChild(plus);

        var note = document.createElement("span");
        note.style.minWidth = "210px";
        note.style.textAlign = "left";
        note.style.fontSize = "13px";
        note.style.opacity = "0.85";
        note.textContent = t(lv.delayKey);
        row.appendChild(note);

        ctx.dom.appendChild(row);
      });

      var actRow = document.createElement("div");
      actRow.style.display = "flex";
      actRow.style.justifyContent = "center";
      actRow.style.margin = "8px 0 4px";
      nextBtn = document.createElement("button");
      nextBtn.type = "button";
      nextBtn.textContent = t("nextCycle");
      nextBtn.style.fontSize = "18px";
      nextBtn.style.fontWeight = "700";
      nextBtn.disabled = finished;
      nextBtn.addEventListener("click", nextCycle);
      actRow.appendChild(nextBtn);
      ctx.dom.appendChild(actRow);

      var hint = document.createElement("p");
      hint.style.textAlign = "center";
      hint.style.margin = "2px 8px";
      hint.textContent = t("leverHint");
      ctx.dom.appendChild(hint);
    }

    /* ---------- input ---------- */
    ctx.onKey(function (e) {
      if (!alive || !e.down || finished) return;
      if (e.key === "left") { selected = (selected + LEVERS.length - 1) % LEVERS.length; ctx.sound("click"); buildDom(); }
      else if (e.key === "right") { selected = (selected + 1) % LEVERS.length; ctx.sound("click"); buildDom(); }
      else if (e.key === "up") adjustLever(LEVERS[selected].key, 1);
      else if (e.key === "down") adjustLever(LEVERS[selected].key, -1);
      else if (e.key === "action") nextCycle();
    });

    /* ---------- drawing ---------- */
    function rr(x, y, w, h, r) {
      g.beginPath();
      g.moveTo(x + r, y);
      g.lineTo(x + w - r, y); g.quadraticCurveTo(x + w, y, x + w, y + r);
      g.lineTo(x + w, y + h - r); g.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
      g.lineTo(x + r, y + h); g.quadraticCurveTo(x, y + h, x, y + h - r);
      g.lineTo(x, y + r); g.quadraticCurveTo(x, y, x + r, y);
      g.closePath();
    }

    function fmtDec(v) {
      var s = v.toFixed(1);
      if (ctx.lang === "fr" || ctx.lang === "vi") s = s.replace(".", ",");
      return s;
    }
    function fmtTemp(v) { return (v > 0 ? "+" : "") + fmtDec(v) + (ctx.lang === "fr" ? " °C" : "°C"); }

    function gauge(y, label, value, band, fmt) {
      var x = 110, w = 540, h = 24;
      function X(v) { return x + ((v - band.min) / (band.max - band.min)) * w; }
      g.fillStyle = "#d9deff";
      g.font = "700 16px system-ui, sans-serif";
      g.textAlign = "left";
      g.fillText(label, x, y - 8);
      g.textAlign = "right";
      g.font = "700 17px system-ui, sans-serif";
      g.fillStyle = inBand(value, band) ? "#2ee6a8" : "#ffb84d";
      g.fillText(fmt(value), x + w + 96, y - 8);

      rr(x, y, w, h, 8);
      g.fillStyle = "#1b2547";
      g.fill();
      /* danger zones */
      g.fillStyle = "rgba(255,93,93,.28)";
      g.fillRect(X(band.min), y, X(band.dangerLo) - X(band.min), h);
      g.fillRect(X(band.dangerHi), y, X(band.max) - X(band.dangerHi), h);
      /* safe band */
      g.fillStyle = "rgba(46,230,168,.32)";
      g.fillRect(X(band.lo), y, X(band.hi) - X(band.lo), h);
      g.strokeStyle = "rgba(46,230,168,.8)";
      g.lineWidth = 1.5;
      g.strokeRect(X(band.lo), y, X(band.hi) - X(band.lo), h);
      /* value fill */
      var extreme = value < band.dangerLo || value > band.dangerHi;
      g.fillStyle = inBand(value, band) ? "#2ee6a8" : extreme ? "#ff5d5d" : "#ffb84d";
      var vw = clamp(X(value) - x, 0, w);
      if (vw > 2) g.fillRect(x + 1, y + 3, vw - 2, h - 6);
      /* marker */
      g.fillStyle = "#ffffff";
      g.beginPath();
      var mx = clamp(X(value), x, x + w);
      g.moveTo(mx - 5, y + h + 2); g.lineTo(mx + 5, y + h + 2); g.lineTo(mx, y + h + 9);
      g.closePath();
      g.fill();

      g.font = "600 12px system-ui, sans-serif";
      g.fillStyle = "#8fa3e8";
      g.textAlign = "left";
      g.fillText(t("safe") + ": " + band.lo + "–" + band.hi, x, y + h + 22);
      g.textAlign = "right";
      g.fillStyle = inBand(value, band) ? "#2ee6a8" : "#ffb84d";
      g.fillText(inBand(value, band) ? t("okWord") : t("warnWord"), x + w, y + h + 22);
    }

    function pendingText() {
      var next = [], in2 = [];
      pending.forEach(function (fx) {
        if (fx.at === cycle + 1) next.push(fx.src);
        else if (fx.at === cycle + 2) in2.push(fx.src);
      });
      var s = t("comingNext") + " — " + t("nextCycleFx") + ": " + (next.length ? next.join(" ") : t("nothingPending"));
      s += " · " + t("in2Cycles") + ": " + (in2.length ? in2.join(" ") : t("nothingPending"));
      return s;
    }

    function draw() {
      var grad = g.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#0b1026");
      grad.addColorStop(1, "#14304a");
      g.fillStyle = grad;
      g.fillRect(0, 0, W, H);
      g.fillStyle = "#ffe9b0";
      for (var i = 0; i < 55; i++) {
        g.globalAlpha = 0.18 + 0.45 * Math.abs(Math.sin(i * 2.3 + time * 0.5));
        g.beginPath();
        g.arc((i * 101) % W, (i * 53) % H, 1.3, 0, 6.29);
        g.fill();
      }
      g.globalAlpha = 1;

      g.fillStyle = "#d9deff";
      g.font = "700 20px system-ui, sans-serif";
      g.textAlign = "left";
      g.fillText("🌍 " + t("cycle") + " " + Math.min(cycle + 1, TOTAL_CYCLES) + "/" + TOTAL_CYCLES, 24, 34);

      g.font = "600 15px system-ui, sans-serif";
      g.fillStyle = statusKind === "ok" ? "#2ee6a8" : statusKind === "warn" ? "#ffb84d" : "#aebcf5";
      g.fillText(statusText, 24, 60);

      gauge(92, "🫧 O₂ · " + t("oxygen"), o2, BANDS.o2, function (v) { return fmtDec(v) + (ctx.lang === "fr" ? " %" : "%"); });
      gauge(182, "🏭 CO₂ · " + t("carbon"), co2, BANDS.co2, function (v) { return Math.round(v) + " ppm"; });
      gauge(272, "🌡️ " + t("temperature"), temp, BANDS.temp, fmtTemp);

      /* event box */
      if (eventKey) {
        rr(110, 348, 580, 44, 12);
        g.fillStyle = "rgba(255,209,102,.14)";
        g.fill();
        g.strokeStyle = "rgba(255,209,102,.6)";
        g.lineWidth = 1.5;
        g.stroke();
        g.fillStyle = "#ffe9b0";
        g.font = "700 16px system-ui, sans-serif";
        g.textAlign = "center";
        g.fillText("☄️ " + t(eventKey) + " (" + t("cycle") + " " + eventCycle + ")", W / 2, 376);
      }

      g.fillStyle = "#aebcf5";
      g.font = "600 14px system-ui, sans-serif";
      g.textAlign = "center";
      g.fillText(pendingText(), W / 2, 432);

      /* lever icons summary */
      g.font = "600 15px system-ui, sans-serif";
      var parts = [];
      LEVERS.forEach(function (lv) { parts.push(lv.emoji + " " + levers[lv.key]); });
      g.fillText(parts.join("   "), W / 2, 462);
    }

    ctx.loop(function (dt) {
      if (!alive) return;
      time += dt;
      if (endTimer > 0) {
        endTimer -= dt;
        if (endTimer <= 0) endOnce();
      }
      draw();
    });

    return {
      start: function () {
        cycle = 0;
        o2 = 21; co2 = 320; temp = 0.3;
        levers = { photo: 1, volcano: 1, ocean: 1, life: 1 };
        selected = 0;
        pending = [];
        eventKey = null;
        finished = false; ended = false; endTimer = -1;
        statusText = t("startHint");
        statusKind = "info";
        ctx.setScore(0);
        updateLevel();
        buildDom();
      },
      destroy: function () { alive = false; }
    };
  }
};
})();
