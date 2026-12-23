/* CarboEvera — Element Fusion 2048 (puzzle). Slide and merge elements H -> Fe. */
(function () {
"use strict";

var ELS = [
  { sym: "H",  val: 2,   color: "#56ccf2", text: "#0b2a3d", nameKey: "elH" },
  { sym: "He", val: 4,   color: "#f9d976", text: "#4a3405", nameKey: "elHe" },
  { sym: "C",  val: 8,   color: "#9b9bb4", text: "#1d1d2e", nameKey: "elC" },
  { sym: "O",  val: 16,  color: "#ff6b81", text: "#4d0a18", nameKey: "elO" },
  { sym: "Ne", val: 32,  color: "#2ee6a8", text: "#06382a", nameKey: "elNe" },
  { sym: "Si", val: 64,  color: "#f4976c", text: "#4d1f05", nameKey: "elSi" },
  { sym: "S",  val: 128, color: "#ffe14d", text: "#4d3d00", nameKey: "elS" },
  { sym: "Fe", val: 256, color: "#ff8c42", text: "#ffffff", nameKey: "elFe" }
];
var MAXLVL = ELS.length - 1;
var MOVE_LIMIT = 60;
var mode = "endless"; /* persists across engine restarts: endless | limit | hard */

function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }

window.CE_GAME = {
  size: { w: 800, h: 500 },
  strings: {
    en: {
      elH: "Hydrogen", elHe: "Helium", elC: "Carbon", elO: "Oxygen",
      elNe: "Neon", elSi: "Silicon", elS: "Sulfur", elFe: "Iron",
      modeEndless: "Endless", modeLimit: "Move limit 60", modeHard: "Challenge: heat tile",
      modeWord: "Mode", moves: "Moves", movesLeft: "moves left", highest: "Highest",
      swipeHint: "Slide with arrow keys, WASD, a swipe, or the touch buttons. Two equal elements fuse into the next one!",
      heatNote: "The heat tile 🔥 blocks the board — tiles cannot enter it or fuse across it.",
      goalFe: "Goal: fuse your way to Iron (Fe)!"
    },
    vi: {
      elH: "Hiđrô", elHe: "Heli", elC: "Cacbon", elO: "Oxi",
      elNe: "Neon", elSi: "Silic", elS: "Lưu huỳnh", elFe: "Sắt",
      modeEndless: "Không giới hạn", modeLimit: "Giới hạn 60 lượt", modeHard: "Thử thách: ô lửa",
      modeWord: "Chế độ", moves: "Số lượt", movesLeft: "lượt còn lại", highest: "Cao nhất",
      swipeHint: "Trượt bằng phím mũi tên, WASD, vuốt màn hình hoặc nút chạm. Hai nguyên tố giống nhau sẽ hợp nhất thành nguyên tố tiếp theo!",
      heatNote: "Ô lửa 🔥 chặn bảng — các ô không thể vào ô lửa hay hợp nhất xuyên qua nó.",
      goalFe: "Mục tiêu: hợp nhất dần tới Sắt (Fe)!"
    },
    fr: {
      elH: "Hydrogène", elHe: "Hélium", elC: "Carbone", elO: "Oxygène",
      elNe: "Néon", elSi: "Silicium", elS: "Soufre", elFe: "Fer",
      modeEndless: "Sans limite", modeLimit: "Limite de 60 coups", modeHard: "Défi : case de feu",
      modeWord: "Mode", moves: "Coups", movesLeft: "coups restants", highest: "Meilleur élément",
      swipeHint: "Fais glisser avec les flèches du clavier, un balayage du doigt ou les boutons tactiles. Deux éléments identiques fusionnent pour former le suivant !",
      heatNote: "La case de feu 🔥 bloque le plateau : les tuiles ne peuvent ni y entrer ni fusionner à travers elle.",
      goalFe: "Objectif : fusionne jusqu’au Fer (Fe) !"
    }
  },
  rules: {
    en: "<p>Slide all tiles with the <b>arrow keys / WASD</b>, a <b>swipe</b>, or the touch buttons. When two equal elements touch, they <b>fuse</b> into the next element: H → He → C → O → Ne → Si → S → Fe.</p><p>Each fusion earns points. After every move a new Hydrogen (sometimes Helium) appears. Create <b>Iron (Fe)</b> to win — but if the board fills up with no fusion left, the star cools down.</p><p>Modes: <b>Endless</b>, <b>Move limit 60</b>, or <b>Challenge</b> with a heat tile 🔥 that blocks one cell.</p>",
    vi: "<p>Trượt mọi ô bằng <b>phím mũi tên / WASD</b>, <b>vuốt màn hình</b> hoặc nút chạm. Khi hai nguyên tố giống nhau chạm nhau, chúng <b>hợp nhất</b> thành nguyên tố tiếp theo: H → He → C → O → Ne → Si → S → Fe.</p><p>Mỗi lần hợp nhất được cộng điểm. Sau mỗi lượt, một Hiđrô mới (đôi khi là Heli) xuất hiện. Tạo ra <b>Sắt (Fe)</b> để thắng — nhưng nếu bảng đầy và không còn nước hợp nhất, ngôi sao sẽ nguội dần.</p><p>Chế độ: <b>Không giới hạn</b>, <b>Giới hạn 60 lượt</b>, hoặc <b>Thử thách</b> với ô lửa 🔥 chặn một ô.</p>",
    fr: "<p>Fais glisser les tuiles avec les <b>flèches du clavier</b>, un <b>balayage du doigt</b> ou les boutons tactiles. Quand deux éléments identiques se touchent, ils <b>fusionnent</b> pour former l’élément suivant : H → He → C → O → Ne → Si → S → Fe.</p><p>Chaque fusion rapporte des points. Après chaque coup, un nouvel Hydrogène (parfois un Hélium) apparaît. Crée le <b>Fer (Fe)</b> pour gagner — mais si le plateau se remplit sans fusion possible, l’étoile refroidit.</p><p>Modes : <b>Sans limite</b>, <b>Limite de 60 coups</b>, ou <b>Défi</b> avec une case de feu 🔥 qui bloque une case.</p>"
  },
  create: function (ctx) {
    var g = ctx.g, W = ctx.W, H = ctx.H;
    var alive = true, ended = false;
    var grid = [], blocked = [], moves = 0, highest = 0, time = 0;
    var swipeStart = null;
    var CELL = 98, GAP = 10, BOARD = CELL * 4 + GAP * 3, BX = (W - BOARD) / 2, BY = 42;

    function t(k) { return ctx.t(k); }

    function emptyGrid(fill) {
      var a = [];
      for (var r = 0; r < 4; r++) { a.push([fill, fill, fill, fill]); }
      return a;
    }

    function spawn() {
      var empties = [];
      for (var r = 0; r < 4; r++) for (var c = 0; c < 4; c++)
        if (!grid[r][c] && !blocked[r][c]) empties.push([r, c]);
      if (!empties.length) return;
      var pick = empties[Math.floor(ctx.rng() * empties.length)];
      grid[pick[0]][pick[1]] = { lvl: ctx.rng() < 0.9 ? 0 : 1, pop: 0 };
    }

    function reset() {
      grid = emptyGrid(null);
      blocked = emptyGrid(false);
      moves = 0; highest = 0; ended = false;
      ctx.setScore(0);
      if (mode === "hard") {
        var br = Math.floor(ctx.rng() * 4), bc = Math.floor(ctx.rng() * 4);
        blocked[br][bc] = true;
      }
      spawn(); spawn();
      updateLevel();
      buildDom();
    }

    function updateLevel() {
      var s = t("highest") + ": " + ELS[highest].sym;
      if (mode === "limit") s += " · " + (MOVE_LIMIT - moves) + " " + t("movesLeft");
      ctx.setLevel(s);
    }

    function snapshot() {
      var s = "";
      for (var r = 0; r < 4; r++) for (var c = 0; c < 4; c++)
        s += (grid[r][c] ? grid[r][c].lvl : -1) + ",";
      return s;
    }

    function slideLine(cells, acc) {
      var segs = [[]];
      cells.forEach(function (cell) {
        if (blocked[cell[0]][cell[1]]) segs.push([]);
        else segs[segs.length - 1].push(cell);
      });
      segs.forEach(function (seg) {
        var tiles = [];
        seg.forEach(function (cell) {
          var tl = grid[cell[0]][cell[1]];
          if (tl) tiles.push(tl);
        });
        var out = [], i = 0;
        while (i < tiles.length) {
          if (i + 1 < tiles.length && tiles[i].lvl === tiles[i + 1].lvl && tiles[i].lvl < MAXLVL) {
            var nl = tiles[i].lvl + 1;
            out.push({ lvl: nl, pop: 0 });
            acc.gained += ELS[nl].val;
            acc.merges++;
            if (nl === MAXLVL) acc.madeFe = true;
            if (nl > highest) highest = nl;
            i += 2;
          } else {
            out.push({ lvl: tiles[i].lvl, pop: 1 });
            i++;
          }
        }
        seg.forEach(function (cell, j) { grid[cell[0]][cell[1]] = out[j] || null; });
      });
    }

    function canMove() {
      for (var r = 0; r < 4; r++) for (var c = 0; c < 4; c++) {
        if (blocked[r][c]) continue;
        var tl = grid[r][c];
        if (!tl) return true;
        if (tl.lvl < MAXLVL) {
          if (c + 1 < 4 && grid[r][c + 1] && grid[r][c + 1].lvl === tl.lvl) return true;
          if (r + 1 < 4 && grid[r + 1][c] && grid[r + 1][c].lvl === tl.lvl) return true;
        }
      }
      return false;
    }

    function starsFor(score, madeFe) {
      if (madeFe) return score >= 4000 ? 3 : 2;
      if (score >= 1500) return 2;
      if (score >= 500) return 1;
      return 0;
    }

    function finish(won, madeFe) {
      if (ended) return;
      ended = true;
      var sc = ctx.getScore();
      ctx.end(sc, { won: won, stars: starsFor(sc, madeFe) });
    }

    function move(dir) {
      if (!alive || ended) return;
      var before = snapshot();
      var acc = { gained: 0, merges: 0, madeFe: false };
      var i, cells;
      if (dir === "left" || dir === "right") {
        for (i = 0; i < 4; i++) {
          cells = [];
          for (var c = 0; c < 4; c++) cells.push([i, dir === "left" ? c : 3 - c]);
          slideLine(cells, acc);
        }
      } else {
        for (i = 0; i < 4; i++) {
          cells = [];
          for (var r = 0; r < 4; r++) cells.push([dir === "up" ? r : 3 - r, i]);
          slideLine(cells, acc);
        }
      }
      if (snapshot() === before) { ctx.sound("click"); return; }
      moves++;
      if (acc.gained) ctx.addScore(acc.gained);
      ctx.sound(acc.merges ? "merge" : "pop");
      if (acc.madeFe) { updateLevel(); finish(true, true); return; }
      spawn();
      updateLevel();
      if (!canMove()) { finish(false, false); return; }
      if (mode === "limit" && moves >= MOVE_LIMIT) finish(false, false);
    }

    /* ---------- DOM ---------- */
    function buildDom() {
      ctx.dom.innerHTML = "";
      var row = document.createElement("div");
      row.style.display = "flex";
      row.style.gap = "8px";
      row.style.justifyContent = "center";
      row.style.flexWrap = "wrap";
      row.style.margin = "6px 0";
      [["endless", "modeEndless"], ["limit", "modeLimit"], ["hard", "modeHard"]].forEach(function (m) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = t(m[1]);
        if (mode === m[0]) {
          b.style.fontWeight = "700";
          b.style.outline = "2px solid currentColor";
        }
        b.addEventListener("click", function () {
          if (!alive) return;
          mode = m[0];
          ctx.sound("click");
          reset();
        });
        row.appendChild(b);
      });
      ctx.dom.appendChild(row);
      var hint = document.createElement("p");
      hint.style.textAlign = "center";
      hint.style.margin = "4px 8px";
      hint.textContent = t("swipeHint") + (mode === "hard" ? " " + t("heatNote") : "");
      ctx.dom.appendChild(hint);
    }

    /* ---------- input ---------- */
    ctx.onKey(function (e) {
      if (!alive || !e.down) return;
      if (e.key === "left" || e.key === "right" || e.key === "up" || e.key === "down") move(e.key);
    });
    ctx.onPointer(function (e) {
      if (!alive) return;
      if (e.type === "down") swipeStart = { x: e.x, y: e.y };
      else if (e.type === "up" && swipeStart) {
        var dx = e.x - swipeStart.x, dy = e.y - swipeStart.y;
        swipeStart = null;
        if (Math.max(Math.abs(dx), Math.abs(dy)) < 24) return;
        if (Math.abs(dx) > Math.abs(dy)) move(dx > 0 ? "right" : "left");
        else move(dy > 0 ? "down" : "up");
      }
    });
    ctx.touchButtons([
      { id: "left", label: "◀" }, { id: "up", label: "▲" },
      { id: "down", label: "▼" }, { id: "right", label: "▶" }
    ]);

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

    function drawBg() {
      var grad = g.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#0b1026");
      grad.addColorStop(1, "#1a2450");
      g.fillStyle = grad;
      g.fillRect(0, 0, W, H);
      g.fillStyle = "#ffe9b0";
      for (var i = 0; i < 70; i++) {
        g.globalAlpha = 0.25 + 0.55 * Math.abs(Math.sin(i * 1.7 + time * 0.7));
        g.beginPath();
        g.arc((i * 97) % W, (i * 57) % H, 1.5, 0, 6.29);
        g.fill();
      }
      g.globalAlpha = 1;
    }

    function draw() {
      drawBg();
      /* header */
      g.fillStyle = "#d9deff";
      g.font = "600 17px system-ui, sans-serif";
      g.textAlign = "left";
      g.fillText(t("modeWord") + ": " + t(mode === "limit" ? "modeLimit" : mode === "hard" ? "modeHard" : "modeEndless"), BX, 28);
      g.textAlign = "right";
      g.fillText(t("moves") + ": " + moves, BX + BOARD, 28);

      /* board */
      rr(BX - 12, BY - 12, BOARD + 24, BOARD + 24, 16);
      g.fillStyle = "#141d42";
      g.fill();
      for (var r = 0; r < 4; r++) for (var c = 0; c < 4; c++) {
        var x = BX + c * (CELL + GAP), y = BY + r * (CELL + GAP);
        rr(x, y, CELL, CELL, 12);
        g.fillStyle = blocked[r][c] ? "#4a1520" : "#232f5e";
        g.fill();
        if (blocked[r][c]) {
          g.font = "44px system-ui, sans-serif";
          g.textAlign = "center";
          g.fillText("🔥", x + CELL / 2, y + CELL / 2 + 16);
          continue;
        }
        var tl = grid[r][c];
        if (!tl) continue;
        var el = ELS[tl.lvl];
        var s = tl.pop >= 1 ? 1 : 0.55 + 0.45 * tl.pop + Math.sin(tl.pop * Math.PI) * 0.06;
        var w2 = CELL * s, off = (CELL - w2) / 2;
        rr(x + off, y + off, w2, w2, 12);
        g.fillStyle = el.color;
        g.fill();
        g.fillStyle = el.text;
        g.textAlign = "center";
        g.font = "700 34px system-ui, sans-serif";
        g.fillText(el.sym, x + CELL / 2, y + CELL / 2 + 4);
        g.font = "600 13px system-ui, sans-serif";
        g.fillText(t(el.nameKey), x + CELL / 2, y + CELL / 2 + 26);
        g.font = "600 11px system-ui, sans-serif";
        g.globalAlpha = 0.75;
        g.fillText(String(el.val), x + CELL / 2, y + CELL / 2 - 24);
        g.globalAlpha = 1;
      }

      /* footer chain */
      g.font = "700 16px system-ui, sans-serif";
      g.textAlign = "center";
      var chain = "";
      ELS.forEach(function (el, i) { chain += (i ? " → " : "") + el.sym; });
      g.fillStyle = "#8fa3e8";
      g.fillText(chain, W / 2, BY + BOARD + 38);
      g.font = "600 14px system-ui, sans-serif";
      g.fillStyle = "#ffd98a";
      g.fillText(t("goalFe"), W / 2, BY + BOARD + 60);
    }

    ctx.loop(function (dt) {
      if (!alive) return;
      time += dt;
      for (var r = 0; r < 4; r++) for (var c = 0; c < 4; c++) {
        var tl = grid[r] && grid[r][c];
        if (tl && tl.pop < 1) tl.pop = Math.min(1, tl.pop + dt * 4);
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
