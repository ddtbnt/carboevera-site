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
      live = { type: type, ids: ids, age: 0, splitAt: 0.95 + ctx.rng() * 0.35,
        y: H * (top ? 0.24 : 0.76), phase: ctx.rng() * Math.PI * 2,
        drift: signs.map(function (s) {
          return { dy: s * (0.55 + ctx.rng() * 0.45), speed: 0.84 + ctx.rng() * 0.3 };
        }) };
    }
    function label(e) {
      if (e.type === "planet") return e.ids.map(name).join(" · ");
      if (e.type === "fragment") return e.age < e.splitAt ? "Sao và hố đen" : "Sao bị xé · 2025abcr";
      if (e.type === "comet") return /^Sao chổi/.test(name(e.ids[0])) ? name(e.ids[0]) : "Sao chổi " + name(e.ids[0]);
      return name(e.ids[0]);
    }
    function objects(e, age) {
      var t = age;
      var x = W + 72, y = e.y;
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
      if (e.type === "fragment") {
        x = W + 48 - Math.min(t, e.splitAt) * 195;
        if (t < e.splitAt) return [{ x: x, y: y, r: 26, draw: "star" }];
        t -= e.splitAt;
      }
      return e.drift.map(function (p, i) {
        var split = e.type === "fragment";
        return { x: x - (split ? 0 : i * 69) - t * (split ? 335 : 285) * p.speed,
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
      var rocks = objects(live, live.age);
      if (rocks.every(function (p) { return p.x + p.r < -25; })) {
        live = null; delay = 0.85 + ctx.rng() * 0.75;
        return null;
      }
      if (!rocks.some(function (p) {
        return p.draw !== "star" && Math.hypot(p.x - player.x, p.y - player.y) < p.r * 0.91 + player.r * 0.57;
      })) return null;
      hit = live.ids[0];
      return "catalog_" + live.type;
    }
    function ball(x, y, r, color) {
      g.fillStyle = color; g.beginPath(); g.arc(x, y, r, 0, 2 * Math.PI); g.fill();
    }
    function drawObjects(e) {
      var x = W + 72 - e.age * 235;
      if (e.type === "planet") {
        g.strokeStyle = "rgba(210,225,255,.38)"; g.lineWidth = 2;
        [60, 82].forEach(function (r) { g.beginPath(); g.ellipse(x, e.y, r, r * 0.52, 0, 0, 2 * Math.PI); g.stroke(); });
      }
      if (e.type === "fragment" && e.age < e.splitAt) {
        var bx = W + 48 - e.age * 195 + 38;
        ball(bx, e.y, 18, "#120f27");
        g.strokeStyle = "#f4a85c"; g.lineWidth = 4;
        g.beginPath(); g.ellipse(bx, e.y, 24, 11, -0.3, 0, 2 * Math.PI); g.stroke();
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
    function visibleBody(e) {
      return objects(e, e.age).find(function (p) { return p.x + p.r > 0 && p.x - p.r < W; });
    }
    function draw() {
      if (!live) return;
      var body = visibleBody(live);
      g.save();
      drawObjects(live);
      if (body) {
        var tx = Math.max(128, Math.min(W - 128, body.x));
        g.textAlign = "center"; g.textBaseline = "middle";
        g.font = "bold 22px system-ui, sans-serif";
        g.strokeStyle = "#10152b"; g.lineWidth = 4; g.lineJoin = "round";
        g.fillStyle = "#fff3d3";
        var caption = label(live), ty = body.y + (body.y < H / 2 ? 1 : -1) * (body.r + 26);
        g.strokeText(caption, tx, ty, 250);
        g.fillText(caption, tx, ty, 250);
      }
      g.restore();
    }
    function hud() { return live && visibleBody(live) ? label(live) : ""; }
    function state() {
      return live && { type: live.type, ids: live.ids.slice(), objects: objects(live, live.age), age: live.age };
    }
    reset();
    return { reset: reset, update: update, draw: draw, hud: hud, state: state,
      active: function () { return !!live; }, hit: function () { return hit; } };
  }
  root.CE_STARDUST_FLIGHT = { create: create };
})(typeof window !== "undefined" ? window : globalThis);
