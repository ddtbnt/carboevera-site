/* Stardust Flap: illustrative arcade encounters. Catalog facts are not physics constants. */
(function (root) {
  "use strict";
  function create(ctx, records) {
    var W = ctx.W, H = ctx.H, g = ctx.g;
    var planets = [["jupiter", "jupiter-io", "jupiter-europa"],
      ["saturn", "saturn-titan", "saturn-enceladus"]];
    var comets = ["jpl-1000036", "jpl-1000025", "comet-3i-atlas"];
    var bag, previous, step, delay, live, cometIndex, planetIndex, hit;
    function reset() {
      bag = []; previous = null; step = 0; delay = 0.25; live = null; hit = null;
      planetIndex = Math.floor(ctx.rng() * planets.length);
      cometIndex = Math.floor(ctx.rng() * comets.length);
    }
    function sample() {
      if (step++ === 0) return "planet";
      if ((step - 2) % 2 === 0) return "comet";
      if (step === 3) { previous = "fragment"; return previous; }
      if (!bag.length) {
        bag = step === 5 ? ["planet", "asteroid"] : ["planet", "asteroid", "fragment"];
        for (var i = bag.length - 1; i > 0; i--) {
          var j = Math.floor(ctx.rng() * (i + 1));
          var tmp = bag[i]; bag[i] = bag[j]; bag[j] = tmp;
        }
        if (bag[0] === previous) bag.push(bag.shift());
      }
      previous = bag.shift();
      return previous;
    }
    function name(id) { return records[id].name.vi; }
    function spawn() {
      var type = sample();
      var ids = type === "planet" ? planets[planetIndex++ % planets.length] :
        type === "comet" ? [comets[cometIndex++ % comets.length]] :
        type === "asteroid" ? ["rubin-2025-mn45"] : ["swift-tde-2025abcr"];
      var top = ctx.rng() < 0.5;
      var signs = type === "fragment" ? [-1, 0, 1] : [-1, 1];
      live = { type: type, ids: ids, age: 0, warning: type === "fragment" ? 1.85 : 1.45,
        top: top, y: H * (top ? 0.24 : 0.76), phase: ctx.rng() * Math.PI * 2,
        drift: signs.map(function (s) {
          return { dy: s * (0.55 + ctx.rng() * 0.45), speed: 0.84 + ctx.rng() * 0.3 };
        }) };
    }
    function label(e) {
      if (e.type === "planet") return e.ids.map(name).join(" · ");
      if (e.type === "fragment") return "Sao sắp bị xé: cảnh mô phỏng";
      if (e.type === "comet") return /^Sao chổi/.test(name(e.ids[0])) ? name(e.ids[0]) : "Sao chổi " + name(e.ids[0]);
      return name(e.ids[0]);
    }
    function objects(e, age) {
      var t = Math.max(0, age - e.warning);
      var x = W * 0.83, y = e.y;
      if (e.type === "planet") {
        x -= t * 235;
        var large = { x: x, y: y, r: 37, draw: e.ids[0] };
        return [large].concat(e.ids.slice(1).map(function (id, i) {
          var a = e.phase + t * (i ? 2.9 : 2.0) + i * Math.PI;
          var orbit = i ? 82 : 60;
          return { x: x + Math.cos(a) * orbit, y: y + Math.sin(a) * orbit * 0.52,
            r: i ? 9 : 11, draw: "moon", label: name(id) };
        }));
      }
      if (e.type === "comet") return [{ x: x - t * 425, y: y + Math.sin(t * 0.93) * 35, r: 18, draw: "comet" }];
      if (e.type === "fragment" && t === 0) return [{ x: x - 43, y: y, r: 26, draw: "star" }];
      return e.drift.map(function (p, i) {
        var split = e.type === "fragment";
        return { x: x - (split ? 43 : i * 69) - t * (split ? 335 : 285) * p.speed,
          y: y + p.dy * (split ? 78 * (1 - Math.exp(-t * 1.5)) : 31 + Math.sin(t * 1.5) * 22),
          r: split ? 13 - i * 1.5 : 20 - i * 5, draw: split ? "fragment" : "rock",
          spin: e.phase + t * (i + 1) * 1.8 };
      });
    }
    function update(dt, player, canSpawn) {
      if (!live) {
        delay -= dt;
        if (delay <= 0 && canSpawn) spawn();
        return null;
      }
      live.age += dt;
      if (live.age <= live.warning) return null;
      var rocks = objects(live, live.age);
      if (rocks.every(function (p) { return p.x + p.r < -25; })) {
        live = null; delay = 0.85 + ctx.rng() * 0.75;
        return null;
      }
      if (!rocks.some(function (p) {
        return Math.hypot(p.x - player.x, p.y - player.y) < p.r * 0.91 + player.r * 0.57;
      })) return null;
      hit = live.ids[0];
      return "catalog_" + live.type;
    }
    function ball(x, y, r, color) {
      g.fillStyle = color; g.beginPath(); g.arc(x, y, r, 0, 2 * Math.PI); g.fill();
    }
    function drawObjects(e) {
      var x = W * 0.83 - Math.max(0, e.age - e.warning) * 235;
      if (e.type === "planet") {
        g.strokeStyle = "rgba(210,225,255,.38)"; g.lineWidth = 2;
        [60, 82].forEach(function (r) { g.beginPath(); g.ellipse(x, e.y, r, r * 0.52, 0, 0, 2 * Math.PI); g.stroke(); });
      }
      if (e.type === "fragment" && e.age <= e.warning) {
        ball(W * 0.83 + 15, e.y, 18, "#120f27");
        g.strokeStyle = "#f4a85c"; g.lineWidth = 4;
        g.beginPath(); g.ellipse(W * 0.83 + 15, e.y, 24, 11, -0.3, 0, 2 * Math.PI); g.stroke();
      }
      objects(e, e.age).forEach(function (p) {
        var color = { jupiter: "#e6b07f", saturn: "#f1cf86", moon: "#d0def1", comet: "#aff5ff", star: "#ffd77f", fragment: "#ffb35d", rock: "#c39d94" }[p.draw];
        if (p.draw === "comet") {
          g.strokeStyle = "#68ccec"; g.lineWidth = 7;
          g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(p.x + 66, p.y - 15); g.stroke();
        }
        if (p.draw === "fragment" || p.draw === "rock") {
          g.fillStyle = color; g.strokeStyle = "#392130"; g.lineWidth = 2;
          g.beginPath();
          for (var i = 0; i < 7; i++) {
            var a = p.spin + i * Math.PI * 2 / 7, r = p.r * (i % 2 ? 0.7 : 1);
            if (i === 0) g.moveTo(p.x + Math.cos(a) * r, p.y + Math.sin(a) * r);
            else g.lineTo(p.x + Math.cos(a) * r, p.y + Math.sin(a) * r);
          }
          g.closePath(); g.fill(); g.stroke();
        } else ball(p.x, p.y, p.r, color);
        if (p.draw === "jupiter") {
          g.save(); g.beginPath(); g.arc(p.x, p.y, p.r, 0, 2 * Math.PI); g.clip();
          g.fillStyle = "#a35c51";
          [-18, 2, 15].forEach(function (dy) { g.fillRect(p.x - p.r, p.y + dy, p.r * 2, 7); });
          g.restore();
        }
        if (p.draw === "saturn") {
          g.strokeStyle = "#fff1cc"; g.lineWidth = 5;
          g.beginPath(); g.ellipse(p.x, p.y, 53, 14, -0.16, 0, 2 * Math.PI); g.stroke();
        }
      });
    }
    function draw() {
      if (!live) return;
      var e = live, warning = e.age <= e.warning;
      g.save();
      g.strokeStyle = "#ffd082"; g.lineWidth = 2; g.setLineDash([12, 10]);
      g.fillStyle = warning ? "rgba(224,127,32,.16)" : "rgba(224,127,32,.08)";
      g.fillRect(0, e.y - 99, W, 198);
      g.strokeRect(1, e.y - 99, W - 2, 198);
      g.setLineDash([]);
      drawObjects(e);
      g.fillStyle = "rgba(10,15,35,.94)";
      // Stay visible even when the site header overlaps the top of the canvas.
      var cx = W * 0.64, cy = H * 0.5;
      g.fillRect(cx - 247, cy - 34, 494, 68);
      g.textAlign = "center"; g.textBaseline = "middle";
      g.font = "bold 26px system-ui, sans-serif"; g.fillStyle = "#fff3d3";
      g.fillText((e.type === "fragment" && !warning ? "Mảnh sáng đang tản ra" : label(e)), cx, cy - 14, 472);
      g.font = "bold 24px system-ui, sans-serif"; g.fillStyle = "#c8f5ff";
      g.fillText(e.top ? "Lối trống: BAY THẤP" : "Lối trống: BAY CAO", cx, cy + 14);
      g.restore();
    }
    function hud() {
      return live ? (live.top ? "Né xuống" : "Né lên") + " · " +
        (live.type === "planet" ? name(live.ids[0]) : label(live)) : "";
    }
    function state() {
      return live && { type: live.type, ids: live.ids.slice(), top: live.top, warning: live.age <= live.warning,
        objects: objects(live, live.age), age: live.age };
    }
    reset();
    return { reset: reset, update: update, draw: draw, hud: hud, state: state, hit: function () { return hit; } };
  }
  root.CE_STARDUST_FLIGHT = { create: create };
})(typeof window !== "undefined" ? window : globalThis);
