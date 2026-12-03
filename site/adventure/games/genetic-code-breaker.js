/* CarboEvera — Genetic Code Breaker (Mastermind). Crack the hidden molecule code. */
(function () {
"use strict";

var SYMS = [
  { s: "A", nameKey: "nameA", color: "#56ccf2" },
  { s: "C", nameKey: "nameC", color: "#f9d976" },
  { s: "G", nameKey: "nameG", color: "#2ee6a8" },
  { s: "T", nameKey: "nameT", color: "#ff6b81" },
  { s: "⭐", nameKey: "nameStar", color: "#ffd166" },
  { s: "🌿", nameKey: "nameLeaf", color: "#80ed99" }
];
var LEVELS = [
  { len: 4, syms: 4, turns: 8 },
  { len: 5, syms: 5, turns: 9 },
  { len: 6, syms: 6, turns: 10 }
];
var chosenLevel = 0; /* persists across engine restarts */

window.CE_GAME = {
  size: { w: 800, h: 500 },
  strings: {
    en: {
      nameA: "Adenine", nameC: "Cytosine", nameG: "Guanine", nameT: "Thymine",
      nameStar: "Star", nameLeaf: "Leaf",
      levelWord: "Level", chooseLevel: "Choose a level:", turnsLeft: "turns left",
      turnsWord: "turns", symbolsWord: "symbols", codeLen: "code length",
      secretCode: "Secret code", yourGuess: "Your guess", history: "Your guesses",
      guessBtn: "Guess", clearBtn: "Clear",
      pegExact: "right symbol, right place", pegMisplaced: "right symbol, wrong place",
      startHint: "Pick symbols below, then press Guess. The pegs will guide you!",
      dailyNote: "📅 Daily Challenge — today's code is Level 2, the same for every explorer!",
      pickHint: "Tap symbols to fill the slots. Fewer turns = more points!",
      needFull: "Fill every slot first!"
    },
    vi: {
      nameA: "Ađênin", nameC: "Xytôzin", nameG: "Guanin", nameT: "Timin",
      nameStar: "Sao", nameLeaf: "Lá",
      levelWord: "Màn", chooseLevel: "Chọn màn chơi:", turnsLeft: "lượt còn lại",
      turnsWord: "lượt", symbolsWord: "ký hiệu", codeLen: "độ dài mã",
      secretCode: "Mã bí mật", yourGuess: "Lượt đoán của bạn", history: "Các lượt đã đoán",
      guessBtn: "Đoán", clearBtn: "Xóa",
      pegExact: "đúng ký hiệu, đúng vị trí", pegMisplaced: "đúng ký hiệu, sai vị trí",
      startHint: "Chọn các ký hiệu bên dưới rồi nhấn Đoán. Các chấm màu sẽ dẫn đường cho bạn!",
      dailyNote: "📅 Thử thách hôm nay — mã hôm nay ở Màn 2, giống nhau cho mọi nhà thám hiểm!",
      pickHint: "Chạm các ký hiệu để lấp đầy ô. Càng ít lượt càng nhiều điểm!",
      needFull: "Hãy lấp đầy mọi ô trước đã!"
    },
    fr: {
      nameA: "Adénine", nameC: "Cytosine", nameG: "Guanine", nameT: "Thymine",
      nameStar: "Étoile", nameLeaf: "Feuille",
      levelWord: "Niveau", chooseLevel: "Choisis un niveau :", turnsLeft: "tours restants",
      turnsWord: "tours", symbolsWord: "symboles", codeLen: "longueur du code",
      secretCode: "Code secret", yourGuess: "Ta proposition", history: "Tes propositions",
      guessBtn: "Proposer", clearBtn: "Effacer",
      pegExact: "bon symbole, bonne place", pegMisplaced: "bon symbole, mauvaise place",
      startHint: "Choisis des symboles ci-dessous, puis appuie sur Proposer. Les pions te guideront !",
      dailyNote: "📅 Défi du jour — le code d’aujourd’hui est au Niveau 2, le même pour tous les explorateurs !",
      pickHint: "Touche les symboles pour remplir les cases. Moins de tours = plus de points !",
      needFull: "Remplis d’abord toutes les cases !"
    }
  },
  rules: {
    en: "<p>A secret molecule code is hidden at the top. Build a guess from the symbols <b>A, C, G, T</b> (higher levels add ⭐ and 🌿), then press <b>Guess</b>.</p><p>After each guess you get pegs: a <b>gold peg</b> means right symbol in the right place; a <b>white ring</b> means right symbol but wrong place. Use them to deduce the code before your turns run out!</p><p>Level 1: code of 4, 8 turns. Level 2: code of 5, 9 turns. Level 3: code of 6, 10 turns. Cracking the code in fewer turns earns more points.</p>",
    vi: "<p>Một mã phân tử bí mật ẩn ở phía trên. Hãy dựng lượt đoán từ các ký hiệu <b>A, C, G, T</b> (màn cao hơn thêm ⭐ và 🌿), rồi nhấn <b>Đoán</b>.</p><p>Sau mỗi lượt đoán bạn nhận các chấm: <b>chấm vàng</b> nghĩa là đúng ký hiệu và đúng vị trí; <b>vòng trắng</b> nghĩa là đúng ký hiệu nhưng sai vị trí. Hãy dùng chúng để suy ra mã trước khi hết lượt!</p><p>Màn 1: mã dài 4, 8 lượt. Màn 2: mã dài 5, 9 lượt. Màn 3: mã dài 6, 10 lượt. Phá mã càng ít lượt càng nhiều điểm.</p>",
    fr: "<p>Un code secret de molécules est caché en haut de l’écran. Compose une proposition avec les symboles <b>A, C, G, T</b> (les niveaux supérieurs ajoutent ⭐ et 🌿), puis appuie sur <b>Proposer</b>.</p><p>Après chaque proposition, tu reçois des pions : un <b>pion doré</b> signifie bon symbole à la bonne place ; un <b>anneau blanc</b> signifie bon symbole mais mauvaise place. Utilise-les pour déduire le code avant la fin de tes tours !</p><p>Niveau 1 : code de 4, 8 tours. Niveau 2 : code de 5, 9 tours. Niveau 3 : code de 6, 10 tours. Trouver le code en moins de tours rapporte plus de points.</p>"
  },
  create: function (ctx) {
    var g = ctx.g, W = ctx.W, H = ctx.H;
    var alive = true, ended = false;
    var levelIdx = ctx.daily ? 1 : chosenLevel;
    var cfg = LEVELS[levelIdx];
    var code = [], guesses = [], cur = [], cursor = 0;
    var reveal = false, endTimer = -1, finalScore = 0, finalWon = false, finalStars = 0;
    var time = 0;
    var slotsEl = null, guessBtn = null, statusEl = null;

    function t(k) { return ctx.t(k); }
    function symMeta(s) {
      for (var i = 0; i < SYMS.length; i++) if (SYMS[i].s === s) return SYMS[i];
      return SYMS[0];
    }

    function genCode() {
      code = [];
      for (var i = 0; i < cfg.len; i++)
        code.push(SYMS[Math.floor(ctx.rng() * cfg.syms)].s);
    }

    function feedback(guess) {
      var exact = 0, codeRem = [], guessRem = [], i;
      for (i = 0; i < cfg.len; i++) {
        if (guess[i] === code[i]) exact++;
        else { codeRem.push(code[i]); guessRem.push(guess[i]); }
      }
      var counts = {};
      codeRem.forEach(function (s) { counts[s] = (counts[s] || 0) + 1; });
      var misplaced = 0;
      guessRem.forEach(function (s) {
        if (counts[s] > 0) { misplaced++; counts[s]--; }
      });
      return { exact: exact, misplaced: misplaced };
    }

    function curFull() {
      for (var i = 0; i < cfg.len; i++) if (!cur[i]) return false;
      return true;
    }

    function updateLevel() {
      ctx.setLevel((levelIdx + 1) + " · " + (cfg.turns - guesses.length) + " " + t("turnsLeft"));
    }

    function reset() {
      cfg = LEVELS[levelIdx];
      genCode();
      guesses = [];
      cur = [];
      for (var i = 0; i < cfg.len; i++) cur.push(null);
      cursor = 0;
      reveal = false; endTimer = -1; ended = false;
      ctx.setScore(0);
      updateLevel();
      buildDom();
    }

    function pick(sym) {
      if (!alive || reveal || ended) return;
      cur[cursor] = sym;
      ctx.sound("pop");
      var next = -1;
      for (var i = 1; i <= cfg.len; i++) {
        var j = (cursor + i) % cfg.len;
        if (!cur[j]) { next = j; break; }
      }
      cursor = next >= 0 ? next : Math.min(cursor + 1, cfg.len - 1);
      refreshDom();
    }

    function clearGuess() {
      if (!alive || reveal || ended) return;
      for (var i = 0; i < cfg.len; i++) cur[i] = null;
      cursor = 0;
      ctx.sound("click");
      refreshDom();
    }

    function endOnce() {
      if (ended) return;
      ended = true;
      ctx.end(finalScore, { won: finalWon, stars: finalStars });
    }

    function submit() {
      if (!alive || reveal || ended) return;
      if (!curFull()) {
        ctx.sound("click");
        if (statusEl) statusEl.textContent = t("needFull");
        return;
      }
      var fb = feedback(cur);
      guesses.push({ g: cur.slice(), e: fb.exact, m: fb.misplaced });
      ctx.addScore((fb.exact + fb.misplaced) * 20);
      ctx.sound("merge");
      for (var i = 0; i < cfg.len; i++) cur[i] = null;
      cursor = 0;
      updateLevel();
      refreshDom();
      if (fb.exact === cfg.len) {
        finalScore = 1000 - (guesses.length - 1) * 120 + (levelIdx + 1) * 100;
        ctx.setScore(finalScore);
        finalStars = finalScore >= 800 ? 3 : finalScore >= 500 ? 2 : 1;
        finalWon = true;
        reveal = true; endTimer = 1.2;
      } else if (guesses.length >= cfg.turns) {
        finalScore = ctx.getScore();
        finalStars = 0;
        finalWon = false;
        reveal = true; endTimer = 1.2;
      }
    }

    /* ---------- DOM ---------- */
    function refreshDom() {
      if (slotsEl) {
        slotsEl.innerHTML = "";
        cur.forEach(function (s, i) {
          var sp = document.createElement("span");
          sp.textContent = s || "·";
          sp.style.display = "inline-block";
          sp.style.minWidth = "34px";
          sp.style.textAlign = "center";
          sp.style.fontSize = "22px";
          sp.style.fontWeight = "700";
          sp.style.padding = "4px 2px";
          sp.style.margin = "0 2px";
          sp.style.borderRadius = "8px";
          sp.style.border = i === cursor ? "2px solid #ffd166" : "2px solid rgba(128,128,128,.45)";
          slotsEl.appendChild(sp);
        });
      }
      if (guessBtn) guessBtn.disabled = !curFull() || reveal;
      if (statusEl) {
        statusEl.textContent = t("turnsLeft") + ": " + (cfg.turns - guesses.length) +
          " · " + t("codeLen") + ": " + cfg.len + " · " + t("symbolsWord") + ": " + cfg.syms;
      }
    }

    function buildDom() {
      ctx.dom.innerHTML = "";
      if (ctx.daily) {
        var dn = document.createElement("p");
        dn.style.textAlign = "center";
        dn.style.fontWeight = "700";
        dn.style.margin = "6px 8px";
        dn.textContent = t("dailyNote");
        ctx.dom.appendChild(dn);
      }
      var lvlRow = document.createElement("div");
      lvlRow.style.display = "flex";
      lvlRow.style.gap = "8px";
      lvlRow.style.justifyContent = "center";
      lvlRow.style.alignItems = "center";
      lvlRow.style.flexWrap = "wrap";
      lvlRow.style.margin = "6px 0";
      var lbl = document.createElement("span");
      lbl.textContent = t("chooseLevel");
      lvlRow.appendChild(lbl);
      LEVELS.forEach(function (lv, i) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = t("levelWord") + " " + (i + 1) + " (" + lv.len + " · " + lv.turns + " " + t("turnsWord") + ")";
        b.disabled = !!ctx.daily;
        if (i === levelIdx) {
          b.style.fontWeight = "700";
          b.style.outline = "2px solid currentColor";
        }
        b.addEventListener("click", function () {
          if (!alive || ctx.daily) return;
          chosenLevel = i;
          levelIdx = i;
          ctx.sound("click");
          reset();
        });
        lvlRow.appendChild(b);
      });
      ctx.dom.appendChild(lvlRow);

      slotsEl = document.createElement("div");
      slotsEl.style.textAlign = "center";
      slotsEl.style.margin = "8px 0";
      ctx.dom.appendChild(slotsEl);

      var symRow = document.createElement("div");
      symRow.style.display = "flex";
      symRow.style.gap = "8px";
      symRow.style.justifyContent = "center";
      symRow.style.flexWrap = "wrap";
      symRow.style.margin = "6px 0";
      for (var i = 0; i < cfg.syms; i++) {
        (function (sym) {
          var b = document.createElement("button");
          b.type = "button";
          b.textContent = sym.s;
          b.style.fontSize = "22px";
          b.style.minWidth = "52px";
          b.setAttribute("aria-label", t(sym.nameKey));
          b.addEventListener("click", function () { pick(sym.s); });
          symRow.appendChild(b);
        })(SYMS[i]);
      }
      ctx.dom.appendChild(symRow);

      var actRow = document.createElement("div");
      actRow.style.display = "flex";
      actRow.style.gap = "8px";
      actRow.style.justifyContent = "center";
      actRow.style.margin = "6px 0";
      guessBtn = document.createElement("button");
      guessBtn.type = "button";
      guessBtn.textContent = t("guessBtn");
      guessBtn.addEventListener("click", submit);
      actRow.appendChild(guessBtn);
      var clr = document.createElement("button");
      clr.type = "button";
      clr.textContent = t("clearBtn");
      clr.addEventListener("click", clearGuess);
      actRow.appendChild(clr);
      ctx.dom.appendChild(actRow);

      statusEl = document.createElement("p");
      statusEl.style.textAlign = "center";
      statusEl.style.margin = "4px 8px";
      ctx.dom.appendChild(statusEl);

      var hint = document.createElement("p");
      hint.style.textAlign = "center";
      hint.style.margin = "2px 8px";
      hint.textContent = t("pickHint");
      ctx.dom.appendChild(hint);

      refreshDom();
    }

    /* ---------- input ---------- */
    ctx.onKey(function (e) {
      if (!alive || !e.down || reveal || ended) return;
      if (e.key === "left") { cursor = Math.max(0, cursor - 1); refreshDom(); }
      else if (e.key === "right") { cursor = Math.min(cfg.len - 1, cursor + 1); refreshDom(); }
      else if (e.key === "up" || e.key === "down") {
        var idx = -1;
        for (var i = 0; i < cfg.syms; i++) if (SYMS[i].s === cur[cursor]) idx = i;
        if (e.key === "up") idx = idx < 0 ? 0 : (idx + 1) % cfg.syms;
        else idx = idx < 0 ? cfg.syms - 1 : (idx - 1 + cfg.syms) % cfg.syms;
        cur[cursor] = SYMS[idx].s;
        ctx.sound("pop");
        refreshDom();
      } else if (e.key === "action") {
        if (curFull()) submit();
        else {
          var next = -1;
          for (var j = 1; j <= cfg.len; j++) {
            var k = (cursor + j) % cfg.len;
            if (!cur[k]) { next = k; break; }
          }
          if (next >= 0) cursor = next;
          refreshDom();
        }
      }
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

    function drawSlot(x, y, size, sym, opts) {
      opts = opts || {};
      rr(x, y, size, size, 9);
      g.fillStyle = opts.secret ? "#2a1f4d" : "#1c2752";
      g.fill();
      if (opts.cursor) {
        g.strokeStyle = "#ffd166";
        g.lineWidth = 3;
        g.stroke();
      } else if (opts.dashed) {
        g.strokeStyle = "rgba(160,175,230,.6)";
        g.lineWidth = 1.5;
        g.setLineDash([5, 4]);
        g.stroke();
        g.setLineDash([]);
      }
      g.textAlign = "center";
      if (sym) {
        g.fillStyle = symMeta(sym).color;
        g.font = "700 " + Math.round(size * 0.55) + "px system-ui, sans-serif";
        g.fillText(sym, x + size / 2, y + size / 2 + size * 0.2);
      } else {
        g.fillStyle = "rgba(200,210,255,.55)";
        g.font = "700 " + Math.round(size * 0.5) + "px system-ui, sans-serif";
        g.fillText(opts.secret ? "?" : "·", x + size / 2, y + size / 2 + size * 0.18);
      }
    }

    function drawPeg(x, y, kind) {
      g.beginPath();
      g.arc(x, y, 6, 0, 6.29);
      if (kind === "exact") { g.fillStyle = "#ffd166"; g.fill(); }
      else if (kind === "misplaced") {
        g.strokeStyle = "#ffffff"; g.lineWidth = 2.5; g.stroke();
      } else { g.fillStyle = "rgba(160,170,210,.35)"; g.fill(); }
    }

    function draw() {
      var grad = g.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#0b1026");
      grad.addColorStop(1, "#1a2450");
      g.fillStyle = grad;
      g.fillRect(0, 0, W, H);
      g.fillStyle = "#ffe9b0";
      for (var i = 0; i < 60; i++) {
        g.globalAlpha = 0.2 + 0.5 * Math.abs(Math.sin(i * 2.1 + time * 0.6));
        g.beginPath();
        g.arc((i * 113) % W, (i * 67) % H, 1.4, 0, 6.29);
        g.fill();
      }
      g.globalAlpha = 1;

      g.fillStyle = "#d9deff";
      g.font = "600 15px system-ui, sans-serif";
      g.textAlign = "left";
      g.fillText(t("levelWord") + " " + (levelIdx + 1), 24, 28);

      /* secret row */
      var size = 46, gap = 8, total = cfg.len * (size + gap) - gap;
      var x0 = (W - total) / 2;
      g.fillStyle = "#ffd98a";
      g.font = "700 15px system-ui, sans-serif";
      g.textAlign = "center";
      g.fillText(t("secretCode"), W / 2, 26);
      for (i = 0; i < cfg.len; i++)
        drawSlot(x0 + i * (size + gap), 34, size, reveal ? code[i] : null, { secret: true });

      /* current guess row */
      var csize = 40, ctotal = cfg.len * (csize + gap) - gap, cx0 = (W - ctotal) / 2;
      g.fillStyle = "#d9deff";
      g.font = "600 14px system-ui, sans-serif";
      g.fillText(t("yourGuess"), W / 2, 102);
      for (i = 0; i < cfg.len; i++)
        drawSlot(cx0 + i * (csize + gap), 110, csize, cur[i], { cursor: i === cursor && !reveal, dashed: !cur[i] });

      /* history */
      g.fillStyle = "#8fa3e8";
      g.font = "600 14px system-ui, sans-serif";
      g.textAlign = "left";
      g.fillText(t("history"), 150, 176);
      var rowH = 29, hy = 186, hsize = 25;
      var hx = 190;
      guesses.forEach(function (gu, gi) {
        var y = hy + gi * rowH;
        g.fillStyle = "#d9deff";
        g.font = "600 13px system-ui, sans-serif";
        g.textAlign = "right";
        g.fillText("#" + (gi + 1), hx - 10, y + 17);
        for (var j = 0; j < cfg.len; j++)
          drawSlot(hx + j * (hsize + 5), y, hsize, gu.g[j], {});
        var px = hx + cfg.len * (hsize + 5) + 18;
        var py = y + hsize / 2;
        var kinds = [];
        for (j = 0; j < gu.e; j++) kinds.push("exact");
        for (j = 0; j < gu.m; j++) kinds.push("misplaced");
        while (kinds.length < cfg.len) kinds.push("none");
        kinds.forEach(function (k, ki) { drawPeg(px + ki * 17, py, k); });
      });
      if (!guesses.length) {
        g.fillStyle = "#aebcf5";
        g.font = "600 16px system-ui, sans-serif";
        g.textAlign = "center";
        g.fillText(t("startHint"), W / 2, 300);
      }

      /* legend */
      var ly = 478;
      drawPeg(W / 2 - 250, ly - 5, "exact");
      g.fillStyle = "#d9deff";
      g.font = "600 13px system-ui, sans-serif";
      g.textAlign = "left";
      g.fillText(t("pegExact"), W / 2 - 238, ly);
      drawPeg(W / 2 + 60, ly - 5, "misplaced");
      g.fillText(t("pegMisplaced"), W / 2 + 72, ly);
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
      start: function () { reset(); },
      destroy: function () { alive = false; }
    };
  }
};
})();
