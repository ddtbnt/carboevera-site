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
      bag = []; previous = null; step = 0; delay = 0; live = null; hit = null;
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
    function name(id) { var n = records[id].name; return n[ctx.lang] || n.en || n.vi; }
    var WORDS = {
      en: { starHole: "Star and black hole", torn: "Torn star · 2025abcr", comet: "Comet " },
      vi: { starHole: "Sao và hố đen", torn: "Sao bị xé · 2025abcr", comet: "Sao chổi " },
      fr: { starHole: "Étoile et trou noir", torn: "Étoile déchirée · 2025abcr", comet: "Comète " }
    };
    function words() { return WORDS[ctx.lang] || WORDS.en; }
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
      if (e.type === "fragment") return e.age < e.splitAt ? words().starHole : words().torn;
      if (e.type === "comet") { var cn = name(e.ids[0]); return cn.indexOf(words().comet.trim()) === 0 ? cn : words().comet + cn; }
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
        live = null; delay = 0.1 + ctx.rng() * 0.35;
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

var CE_STARDUST_FLIGHT_RECORDS = {"jupiter": {"name": {"en": "Jupiter", "vi": "Sao Mộc", "fr": "Jupiter"}}, "jupiter-io": {"name": {"en": "Io", "vi": "Io", "fr": "Io"}}, "jupiter-europa": {"name": {"en": "Europa", "vi": "Europa", "fr": "Europe"}}, "saturn": {"name": {"en": "Saturn", "vi": "Sao Thổ", "fr": "Saturne"}}, "saturn-titan": {"name": {"en": "Titan", "vi": "Titan", "fr": "Titan"}}, "saturn-enceladus": {"name": {"en": "Enceladus", "vi": "Enceladus", "fr": "Encelade"}}, "jpl-1000036": {"name": {"en": "1P/Halley", "vi": "1P/Halley", "fr": "1P/Halley"}}, "jpl-1000025": {"name": {"en": "2P/Encke", "vi": "2P/Encke", "fr": "2P/Encke"}}, "comet-3i-atlas": {"name": {"en": "Comet 3I/ATLAS", "vi": "Sao chổi 3I/ATLAS", "fr": "Comète 3I/ATLAS"}}, "rubin-2025-mn45": {"name": {"en": "Asteroid 2025 MN45", "vi": "Tiểu hành tinh 2025 MN45", "fr": "Astéroïde 2025 MN45"}}, "swift-tde-2025abcr": {"name": {"en": "Tidal disruption event 2025abcr", "vi": "Sự kiện TDE 2025abcr", "fr": "Événement de rupture par effet de marée 2025abcr"}}};
var CE_STARDUST_FLIGHT_CAUSES = {
  en: {"planet": ["Hit a planet or moon", "Orbits and sizes in the game are simplified."], "comet": ["Hit a comet", "In the game, comets streak across with a glowing tail."], "asteroid": ["Hit an asteroid or rocky debris", "The rocks follow different paths."], "fragment": ["Hit a fragment from the torn-star scene", "In reality, a black hole's uneven pull stretches a star into a stream of matter, not boulders. The glowing fragments here are a game effect."]},
  vi: {"planet": ["Chạm hành tinh hoặc vệ tinh", "Quỹ đạo và kích thước trong game đã được giản lược."], "comet": ["Chạm sao chổi", "Trong game, sao chổi bay ngang qua với chiếc đuôi sáng."], "asteroid": ["Chạm tiểu hành tinh hoặc đá vụn", "Các mảnh đá đi theo những đường khác nhau."], "fragment": ["Chạm mảnh văng từ cảnh sao bị xé", "Ngoài đời, lực hút chênh lệch của hố đen kéo ngôi sao thành dòng vật chất, không phải các tảng đá. Mảnh sáng ở đây là hiệu ứng game."]},
  fr: {"planet": ["Collision avec une planète ou une lune", "Les orbites et les tailles du jeu sont simplifiées."], "comet": ["Collision avec une comète", "Dans le jeu, les comètes filent avec une queue lumineuse."], "asteroid": ["Collision avec un astéroïde ou des débris rocheux", "Les roches suivent des trajectoires différentes."], "fragment": ["Collision avec un fragment de l'étoile déchirée", "En réalité, l'attraction inégale d'un trou noir étire une étoile en un flux de matière, pas en rochers. Les fragments lumineux ici sont un effet de jeu."]}
};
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
        sectorWord: "Sector", sectorNames: ["Practice flapping", "Gravity wells", "Comet crossing", "Pulsar sky", "Stellar weather", "Clear stretch"],
        flapBtn: "Flap",
        starsHud: "Stars",
        tapHint: "Tap or press Space to flap — catch the stars!",
        starsCollected: "Stars caught",
        bestCombo: "Best combo",
        distance: "Distance",
        cometWarn: "Comet coming!",
        surpriseWarn: "Surprise comet!",
        windLabel: "Stellar wind!",
        novaLabel: "Supernova!",
        novaSurvived: "Survived the shockwave! +10",
        whiteholeLabel: "White hole (theoretical)!",
        bh_stellar: "Stellar black hole!",
        bh_intermediate: "Intermediate black hole!",
        bh_supermassive: "Supermassive black hole!", bh_strong: "Strong pull — deadly core!", bh_gentle: "Gentle pull — slows you down",
        death_blackhole_stellar_title: "Swallowed by a stellar black hole!",
        death_blackhole_stellar_fact: "Stellar black holes are born when a giant star collapses under its own weight at the end of its life.",
        death_blackhole_intermediate_title: "Caught by an intermediate black hole!",
        death_blackhole_intermediate_fact: "Intermediate-mass black holes are rare middleweights — heavier than star-born ones, far lighter than the giants in galaxy centers. Astronomers are still hunting for them!",
        death_blackhole_supermassive_title: "Lost in a supermassive black hole!",
        death_blackhole_supermassive_fact: "At the center of our Milky Way sits Sagittarius A*, a supermassive black hole weighing as much as 4 million Suns!",
        death_comet_title: "Hit by a comet!",
        death_comet_fact: "Comets are icy space rocks. When one nears the Sun, its ice turns to gas and forms a glowing tail that always points away from the Sun.",
        death_dwarf_title: "Touched a dwarf star!",
        death_dwarf_fact: "A white dwarf packs almost a whole Sun's mass into a ball the size of Earth — tiny, but incredibly heavy!",
        death_pulsar_title: "Caught by the pulsar beam!",
        death_pulsar_fact: "Pulsars are spinning star cores that sweep beams of light around like a lighthouse — some spin hundreds of times every second!",
        death_drift_title: "Drifted away into space!",
        death_drift_fact: "In space there is no up or down. The gravity of stars and planets is what holds worlds — and travelers — in their paths.",
        death_asteroid_title: "Crashed into an asteroid!",
        death_asteroid_fact: "Asteroids are rocky leftovers from when the planets formed, 4.6 billion years ago. Most live in a belt between Mars and Jupiter.",
        death_whitehole_title: "Pushed into a white hole!",
        death_whitehole_fact: "White holes are theoretical — the opposite of black holes, they would push everything away. Scientists have never found a real one… yet!"
      },
      vi: {
        sectorWord: "Chặng", sectorNames: ["Tập vỗ cánh", "Vùng hấp dẫn", "Đường sao chổi", "Vùng sao xung", "Thời tiết sao", "Khoảng trời yên"],
        flapBtn: "Vỗ cánh",
        starsHud: "Sao",
        tapHint: "Chạm hoặc nhấn Space để vỗ cánh — bắt các ngôi sao nhé!",
        starsCollected: "Sao đã bắt",
        bestCombo: "Combo cao nhất",
        distance: "Quãng đường",
        cometWarn: "Sao chổi tới!",
        surpriseWarn: "Sao chổi bất ngờ!",
        windLabel: "Gió sao!",
        novaLabel: "Siêu tân tinh!",
        novaSurvived: "Sống sót qua sóng xung kích! +10",
        whiteholeLabel: "Hố trắng (giả thuyết)!",
        bh_stellar: "Hố đen sao!",
        bh_intermediate: "Hố đen trung gian!",
        bh_supermassive: "Hố đen siêu khối!", bh_strong: "Lực hút mạnh — chạm tâm là chết!", bh_gentle: "Lực hút nhẹ — chỉ làm chậm",
        death_blackhole_stellar_title: "Bị hố đen sao nuốt!",
        death_blackhole_stellar_fact: "Hố đen sao sinh ra khi một ngôi sao khổng lồ sụp đổ dưới chính trọng lượng của mình vào cuối đời.",
        death_blackhole_intermediate_title: "Lọt vào hố đen trung gian!",
        death_blackhole_intermediate_fact: "Hố đen khối lượng trung gian là những 'hạng trung' hiếm gặp — nặng hơn hố đen sao nhưng nhẹ hơn nhiều so với những gã khổng lồ ở trung tâm thiên hà. Các nhà thiên văn vẫn đang săn tìm chúng!",
        death_blackhole_supermassive_title: "Lọt vào hố đen siêu khối!",
        death_blackhole_supermassive_fact: "Ở trung tâm Dải Ngân Hà của chúng ta có Sagittarius A*, một hố đen siêu khối nặng gấp 4 triệu lần Mặt Trời!",
        death_comet_title: "Va vào sao chổi!",
        death_comet_fact: "Sao chổi là những tảng đá băng trong vũ trụ. Khi đến gần Mặt Trời, băng biến thành khí tạo thành chiếc đuôi sáng luôn hướng ra xa Mặt Trời.",
        death_dwarf_title: "Chạm vào sao lùn!",
        death_dwarf_fact: "Sao lùn trắng nén gần như toàn bộ khối lượng của Mặt Trời vào một quả cầu chỉ bằng Trái Đất — nhỏ xíu mà nặng khủng khiếp!",
        death_pulsar_title: "Bị tia pulsar quét trúng!",
        death_pulsar_fact: "Pulsar là lõi sao quay tròn, quét các tia sáng quanh như ngọn hải đăng — có pulsar quay hàng trăm vòng mỗi giây!",
        death_drift_title: "Trôi lạc vào vũ trụ!",
        death_drift_fact: "Trong vũ trụ không có trên hay dưới. Chính trọng lực của các ngôi sao và hành tinh giữ các thế giới — và những kẻ du hành — trên quỹ đạo của chúng.",
        death_asteroid_title: "Đâm vào tiểu hành tinh!",
        death_asteroid_fact: "Tiểu hành tinh là những tảng đá còn sót lại từ khi các hành tinh hình thành, cách đây 4,6 tỷ năm. Hầu hết chúng sống trong vành đai giữa Sao Hỏa và Sao Mộc.",
        death_whitehole_title: "Bị đẩy vào hố trắng!",
        death_whitehole_fact: "Hố trắng mới chỉ là giả thuyết — ngược với hố đen, nó sẽ đẩy mọi thứ ra xa. Các nhà khoa học chưa từng tìm thấy hố trắng thật… cho tới nay!"
      },
      fr: {
        sectorWord: "Secteur", sectorNames: ["Entraînement", "Puits de gravité", "Passage des comètes", "Zone des pulsars", "Météo stellaire", "Zone calme"],
        flapBtn: "Coup d’aile",
        starsHud: "Étoiles",
        tapHint: "Touche l’écran ou appuie sur Espace — attrape les étoiles !",
        starsCollected: "Étoiles attrapées",
        bestCombo: "Meilleur combo",
        distance: "Distance",
        cometWarn: "Comète en approche !",
        surpriseWarn: "Comète surprise !",
        windLabel: "Vent stellaire !",
        novaLabel: "Supernova !",
        novaSurvived: "Tu as survécu à l’onde de choc ! +10",
        whiteholeLabel: "Trou blanc (théorique) !",
        bh_stellar: "Trou noir stellaire !",
        bh_intermediate: "Trou noir intermédiaire !",
        bh_supermassive: "Trou noir supermassif !", bh_strong: "Attraction forte — cœur mortel !", bh_gentle: "Attraction douce — elle te ralentit",
        death_blackhole_stellar_title: "Avalé par un trou noir stellaire !",
        death_blackhole_stellar_fact: "Les trous noirs stellaires naissent quand une étoile géante s’effondre sous son propre poids à la fin de sa vie.",
        death_blackhole_intermediate_title: "Pris par un trou noir intermédiaire !",
        death_blackhole_intermediate_fact: "Les trous noirs de masse intermédiaire sont des poids moyens très rares — plus lourds que ceux nés d’étoiles, bien plus légers que les géants au centre des galaxies. Les astronomes les recherchent encore !",
        death_blackhole_supermassive_title: "Perdu dans un trou noir supermassif !",
        death_blackhole_supermassive_fact: "Au centre de notre Voie lactée se trouve Sagittarius A*, un trou noir supermassif aussi lourd que 4 millions de Soleils !",
        death_comet_title: "Percuté par une comète !",
        death_comet_fact: "Les comètes sont des roches de glace. Près du Soleil, leur glace se transforme en gaz et forme une queue lumineuse toujours tournée à l’opposé du Soleil.",
        death_dwarf_title: "Tu as touché une naine blanche !",
        death_dwarf_fact: "Une naine blanche concentre presque toute la masse du Soleil dans une boule de la taille de la Terre — minuscule, mais incroyablement lourde !",
        death_pulsar_title: "Pris dans le faisceau du pulsar !",
        death_pulsar_fact: "Les pulsars sont des cœurs d’étoiles qui tournent et balayent des faisceaux de lumière comme un phare — certains tournent des centaines de fois par seconde !",
        death_drift_title: "Perdu dans l’espace !",
        death_drift_fact: "Dans l’espace, il n’y a ni haut ni bas. C’est la gravité des étoiles et des planètes qui maintient les mondes — et les voyageurs — sur leur trajectoire.",
        death_asteroid_title: "Collision avec un astéroïde !",
        death_asteroid_fact: "Les astéroïdes sont des roches restantes de la formation des planètes, il y a 4,6 milliards d’années. La plupart vivent dans une ceinture entre Mars et Jupiter.",
        death_whitehole_title: "Repoussé dans un trou blanc !",
        death_whitehole_fact: "Les trous blancs sont théoriques : à l’opposé des trous noirs, ils repousseraient tout. Les scientifiques n’en ont jamais trouvé de vrai… pour l’instant !"
      }
    },
    rules: {
      en: "<p>Carbo is a tiny grain of stardust flying through a young solar system. Catch the stars streaming toward you! Astronomical objects stream by continuously and at random — planets and moons, comets, asteroid debris, black holes and supernovae — so there is always something crossing your path.</p><p><b>How to play:</b> Tap the canvas, press <b>Space</b>, or use the <b>Flap</b> button to flap upward. Gravity pulls you down between flaps.</p><p><b>Stars</b> score points. Catch them one after another to build a <b>combo</b> — up to <b>×5</b>! Rare <b>golden stars</b> are worth 5. Flying farther also adds points.</p><p><b>Nebula clouds</b> are soft and dreamy: inside one you drift slowly, your combo fades, and distance points pause. Float through or steer around them.</p><p><b>Black holes</b> come in three kinds: small <b>stellar</b> ones that yank hard up close, wide <b>intermediate</b> ones, and rare giant <b>supermassive</b> ones whose pull reaches far and slows everything near them. Inside a gravity ring your flaps grow weaker and your grain stretches — flap fast and cleverly to escape, and never touch the dark core! Each black hole also rolls its own pull strength: <b>fiery orange rings</b> mean a strong, far-reaching pull with a deadly core, while <b>calm blue rings</b> mean a gentle pull that mostly slows you down — flap to escape. Touching the top or bottom edge also ends the flight.</p><p>Watch out for <b>comets</b>: a warning glint shows their path just before they streak across — dodge them! Small <b>dwarf stars</b> drift by with a strong pull in a tiny ring, and sometimes a <b>pulsar</b> sweeps its light beam across the sky — stay out of the beam!</p><p>Golden stars love the <b>dangerous edges</b> — chasing them means flirting with the border! Space can also <b>push</b> you: <b>stellar wind</b> gusts blow streams of star-particles that shove you sideways, and a <b>supernova shockwave</b> regularly sweeps across and pushes everything away — survive it for +10 points! A theoretical <b>white hole</b> repels everything around it. Watch for sudden <b>asteroid bursts</b> and surprise comets with barely any warning!</p><p><b>Stars:</b> score 50 for 1 star, 140 for 2 stars, and 300 for 3 stars.</p>",
      vi: "<p>Carbo là một hạt bụi sao nhỏ bé bay qua hệ Mặt Trời trẻ. Hãy bắt những ngôi sao đang bay về phía bạn! Các đối tượng thiên văn trôi qua liên tục và ngẫu nhiên — hành tinh và vệ tinh, sao chổi, mảnh vỡ tiểu hành tinh, hố đen và siêu tân tinh — nên lúc nào cũng có thứ băng ngang đường bay.</p><p><b>Cách chơi:</b> Chạm vào màn hình, nhấn phím <b>Space</b>, hoặc dùng nút <b>Vỗ cánh</b> để vỗ cánh bay lên. Trọng lực sẽ kéo bạn xuống giữa các lần vỗ cánh.</p><p><b>Ngôi sao</b> cho điểm. Bắt sao liên tiếp để xây <b>combo</b> — tối đa <b>×5</b>! <b>Sao vàng</b> hiếm được 5 điểm. Bay càng xa càng thêm điểm.</p><p><b>Đám mây tinh vân</b> mềm và mơ màng: ở trong đó bạn trôi chậm lại, combo mờ dần và điểm quãng đường tạm dừng. Hãy trôi qua hoặc lách vòng qua.</p><p><b>Hố đen</b> có ba loại: <b>hố đen sao</b> nhỏ mà kéo gắt khi ở gần, <b>hố đen trung gian</b> vùng hút rộng, và <b>hố đen siêu khối</b> khổng lồ hiếm gặp với lực hút vươn xa, làm mọi thứ gần nó chậm lại. Ở trong vòng trọng lực, vỗ cánh sẽ yếu đi và hạt bụi bị kéo giãn — hãy vỗ cánh liên tục và khéo léo để thoát, và đừng bao giờ chạm vào lõi đen! Mỗi hố đen còn có mức lực hút ngẫu nhiên riêng: <b>vòng cam lửa</b> là lực hút mạnh, vươn xa, chạm tâm là chết; <b>vòng xanh dịu</b> là lực hút nhẹ, chủ yếu làm bạn chậm lại — vỗ cánh để thoát ra. Chạm mép trên hoặc mép dưới cũng kết thúc chuyến bay.</p><p>Hãy coi chừng <b>sao chổi</b>: một tia sáng cảnh báo hiện đường bay ngay trước khi chúng vụt qua — né ra nhé! <b>Sao lùn</b> nhỏ trôi qua với lực hút mạnh trong vòng hẹp, và đôi khi <b>pulsar</b> quét tia sáng ngang bầu trời — đừng ở trong tia sáng đó!</p><p>Sao vàng thích lẩn ở <b>sát mép nguy hiểm</b> — đuổi theo chúng là phải liều gần bờ vực! Vũ trụ cũng có thể <b>đẩy</b> bạn: <b>gió sao</b> thổi những dòng hạt từ ngôi sao, xô bạn lệch hướng, và <b>sóng xung kích siêu tân tinh</b> thường xuyên quét qua đẩy mọi thứ ra xa — sống sót qua nó được +10 điểm! <b>Hố trắng</b> giả thuyết đẩy mọi thứ xung quanh ra. Hãy coi chừng <b>đợt tiểu hành tinh</b> bất ngờ và sao chổi bất ngờ gần như không cảnh báo!</p><p><b>Sao:</b> đạt 50 điểm được 1 sao, 140 điểm được 2 sao, và 300 điểm được 3 sao.</p>",
      fr: "<p>Carbo est un minuscule grain de poussière d’étoiles qui vole dans un jeune système solaire. Attrape les étoiles qui foncent vers toi ! Les objets astronomiques défilent en continu et au hasard — planètes et lunes, comètes, débris d’astéroïdes, trous noirs et supernovae — il y a donc toujours quelque chose qui traverse ta trajectoire.</p><p><b>Comment jouer :</b> touche l’écran, appuie sur <b>Espace</b> ou utilise le bouton <b>Coup d’aile</b> pour monter. La gravité te tire vers le bas entre deux coups d’aile.</p><p>Les <b>étoiles</b> rapportent des points. Attrape-les les unes après les autres pour construire un <b>combo</b> — jusqu’à <b>×5</b> ! Les rares <b>étoiles dorées</b> valent 5 points. Voler plus loin rapporte aussi des points.</p><p>Les <b>nuages de nébuleuse</b> sont doux et rêveurs : à l’intérieur, tu dérives lentement, ton combo s’efface et les points de distance se mettent en pause. Traverse-les ou contourne-les.</p><p>Il existe trois sortes de <b>trous noirs</b> : les petits <b>stellaires</b>, qui tirent fort de près ; les <b>intermédiaires</b>, à l’attraction large ; et les rares géants <b>supermassifs</b>, dont la gravité va loin et ralentit tout ce qui les approche. Dans un anneau de gravité, tes coups d’aile faiblissent et ton grain s’étire — bats des ailes vite et habilement pour t’échapper, et ne touche jamais le cœur noir ! Chaque trou noir tire aussi sa propre force d’attraction au hasard : les <b>anneaux orange feu</b> signalent une attraction forte et lointaine au cœur mortel, tandis que les <b>anneaux bleus calmes</b> signalent une attraction douce qui te ralentit surtout — bats des ailes pour t’échapper. Toucher le bord du haut ou du bas met aussi fin au vol.</p><p>Attention aux <b>comètes</b> : un éclat d’alerte montre leur trajectoire juste avant qu’elles ne foncent — esquive-les ! De petites <b>naines blanches</b> dérivent avec une forte attraction dans un anneau minuscule, et parfois un <b>pulsar</b> balaye son faisceau de lumière dans le ciel — reste hors du faisceau !</p><p>Les étoiles dorées aiment les <b>bords dangereux</b> — les poursuivre, c’est flirter avec la limite ! L’espace peut aussi te <b>pousser</b> : le <b>vent stellaire</b> souffle des flux de particules qui te dévient, et une <b>onde de choc de supernova</b> balaie régulièrement l’écran en repoussant tout — survis-y pour +10 points ! Un <b>trou blanc</b> théorique repousse tout autour de lui. Attention aux <b>averses d’astéroïdes</b> soudaines et aux comètes surprises presque sans alerte !</p><p><b>Étoiles :</b> 50 points pour 1 étoile, 140 points pour 2 étoiles et 300 points pour 3 étoiles.</p>"
    },
    create: function (ctx) {
      var flight = window.CE_STARDUST_FLIGHT.create(ctx, CE_STARDUST_FLIGHT_RECORDS);
      var g = ctx.g, W = ctx.W, H = ctx.H;
      var alive = true, finished = false, flying = false;
      var time = 0, flightTime = 0, scroll = 0, dist = 0;
      var player = null, starItems = [], nebulae = [], holes = [], floats = [], trail = [], bgStars = [], sparks = [];
      var comets = [], dwarfs = [], cometWarn = null, pulsar = null;
      var asteroids = [], whiteHoles = [], wind = null, nova = null;
      var starsCaught = 0, starScore = 0, streak = 0, comboTimer = 0, bestMult = 1;
      var starT = 0.2, nebT = 1.2, bhT = 3.2, wingT = 0, shieldT = 0, inNebula = false;
      var cometT = 4.5, dwarfT = 7, pulsarT = 10, deathCause = null;
      var windT = 8, novaT = 6.5, astT = 3.4, whT = 20, nextStarGolden = false, novaSurvived = 0;
      var windFx = 0, windFy = 0;
      var gravityDepth = 0, superDepth = 0, nearHoleAngle = 0, timeScale = 1;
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
      function speed() { return 170 + Math.min(140, flightTime * 1.7); }
      function sector() {
        return flightTime < 8 ? 0 : 1 + Math.floor((flightTime - 8) / 18);
      }
      function sectorKind() {
        var number = sector();
        if (!number) return 0;
        return 1 + (number - 1) % 4;
      }
      function syncHud() {
        ctx.setScore(currentScore());
        var m = mult();
        var names = window.CE_GAME.strings[ctx.lang] || window.CE_GAME.strings.en;
        var lv = ctx.t("sectorWord") + " " + (sector() + 1) + " · " + names.sectorNames[sectorKind()] + " · " + ctx.t("starsHud") + ": " + starsCaught + (m > 1 ? " · ×" + m : "");
        var encounterName = flight.hud();
        if (encounterName) lv = encounterName + " · " + lv;
        if (lv !== lastHud) { lastHud = lv; ctx.setLevel(lv); }
      }
      function makeBgStars() {
        bgStars = [];
        for (var i = 0; i < 130; i++) {
          bgStars.push({ x: Math.random() * W, y: Math.random() * H, r: 0.7 + Math.random() * 1.8, p: 0.15 + Math.random() * 0.85, tw: Math.random() * 6.28 });
        }
      }
      function spawnStar(forceGolden) {
        var golden = forceGolden === true || nextStarGolden || ctx.rng() < 0.12;
        nextStarGolden = false;
        var baseY;
        if (golden && ctx.rng() < 0.78) {
          // Big rewards hug the dangerous edges: chasing them risks drifting out.
          baseY = ctx.rng() < 0.5 ? 42 + ctx.rng() * 58 : H - 100 + ctx.rng() * 58;
        } else {
          baseY = 55 + ctx.rng() * (H - 110);
        }
        // Fairness: never park a star inside a black-hole/dwarf core zone at spawn.
        for (var hi = 0; hi < holes.length; hi++) {
          var hh = holes[hi];
          if (Math.abs(hh.x - (W + 40)) < hh.R && Math.abs(hh.y - baseY) < hh.coreR + 80) {
            baseY = baseY < H / 2 ? H - 70 : 70;
          }
        }
        for (var di = 0; di < dwarfs.length; di++) {
          var ddw = dwarfs[di];
          if (Math.abs(ddw.x - (W + 40)) < ddw.R && Math.abs(ddw.y - baseY) < ddw.coreR + 80) {
            baseY = baseY < H / 2 ? H - 70 : 70;
          }
        }
        baseY = clamp(baseY, 40, H - 40);
        starItems.push({
          x: W + 40, baseY: baseY,
          amp: golden ? 5 + ctx.rng() * 10 : 8 + ctx.rng() * 22, freq: 1.2 + ctx.rng() * 2.2, phase: ctx.rng() * 6.28,
          spd: 0.9 + ctx.rng() * 0.4, golden: golden, r: golden ? 17 : 13,
          rot: ctx.rng() * 6.28, y: 0, vxExtra: 0, vyExtra: 0
        });
        return starItems[starItems.length - 1];
      }
      function hazardLoad() {
        return holes.length + dwarfs.length + comets.length + whiteHoles.length +
          (pulsar ? 1 : 0) + (cometWarn ? 1 : 0) + asteroids.length / 3;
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
      var BH_TYPES = {
        stellar:      { R: 158, pull: 660, coreR: 17, disk: 3.1, label: "bh_stellar" },
        intermediate: { R: 248, pull: 640, coreR: 25, disk: 3.9, label: "bh_intermediate" },
        supermassive: { R: 348, pull: 545, coreR: 37, disk: 4.9, label: "bh_supermassive" }
      };
      function spawnHole(forceType) {
        var type = forceType;
        if (!type) {
          var superP = Math.min(0.22, 0.02 + time * 0.0016); // rare, likelier late-game
          var r = ctx.rng();
          type = r < superP ? "supermassive" : r < superP + 0.32 ? "intermediate" : "stellar";
        }
        var conf = BH_TYPES[type];
        var parts = [];
        for (var i = 0; i < 12; i++) parts.push({ a: ctx.rng() * 6.28, d: 0.25 + ctx.rng() * 0.75, s: 0.6 + ctx.rng() * 1.4 });
        // Random pull strength per hole: strong holes reach farther, yank
        // hard, and their core is deadly; gentle holes only slow Carbo
        // down and can be escaped by flapping.
        var strong = ctx.rng() < 0.45;
        holes.push({
          x: W + 340, y: 100 + ctx.rng() * (H - 200), type: type, strong: strong,
          tier: type === "supermassive" ? 2 : type === "intermediate" ? 1 : 0,
          R: conf.R * (strong ? 1.28 : 1), pull: conf.pull * (strong ? 1.55 : 0.42),
          coreR: conf.coreR * (strong ? 1.25 : 0.85), disk: conf.disk,
          spin: ctx.rng() * 6.28, parts: parts, labelT: 2.6
        });
      }
      function spawnCometWarn() {
        // Both comet speeds show the glint and dashed flight path before crossing.
        var surprise = flightTime > 45 && ctx.rng() < 0.25;
        var y0 = 60 + ctx.rng() * (H - 120);
        var vy = (ctx.rng() - 0.5) * 2 * (150 + ctx.rng() * 170);
        cometWarn = { t: surprise ? 0.85 : 1.0, y0: y0, vy: vy, vx: -(660 + ctx.rng() * 260) * (surprise ? 1.18 : 1), surprise: surprise };
      }
      function spawnWind() {
        // Stellar wind: a bright star at one edge blows a particle stream.
        var fromLeft = ctx.rng() < 0.7;
        var diag = (ctx.rng() - 0.5) * 2; // -1..1 vertical lean
        wind = {
          phase: "build", t: 0.8, blowT: 3,
          fx: (fromLeft ? 1 : -1) * (230 + ctx.rng() * 90),
          fy: diag * 150,
          starX: fromLeft ? 6 : W - 6, starY: 80 + ctx.rng() * (H - 160),
          streaks: []
        };
        for (var i = 0; i < 26; i++) {
          wind.streaks.push({ x: ctx.rng() * W, y: ctx.rng() * H, len: 26 + ctx.rng() * 46, sp: 0.7 + ctx.rng() * 0.7 });
        }
      }
      function spawnNova() {
        // Supernova explosion: a giant star flares at the right edge, bursts
        // into a bright flash with ejecta particles, then an expanding
        // shockwave ring sweeps across the sky (survive it for +10).
        var cx = W - 30, cy = 90 + ctx.rng() * (H - 180);
        var ejecta = [];
        for (var i = 0; i < 140; i++) {
          var ang = ctx.rng() * 6.283, sp = 90 + ctx.rng() * 420;
          ejecta.push({ x: cx, y: cy, vx: Math.cos(ang) * sp, vy: Math.sin(ang) * sp,
                        r: 1.6 + ctx.rng() * 3.4, life: 1.8 + ctx.rng() * 1.8 });
        }
        nova = {
          phase: "flash", t: 1.6,
          cx: cx, cy: cy,
          r: 0, pushed: false, awarded: false, ejecta: ejecta
        };
      }
      function spawnAsteroidBurst() {
        var n = 5 + Math.floor(ctx.rng() * 4); // 5–8 rocks
        for (var i = 0; i < n; i++) {
          var verts = [];
          var nv = 7 + Math.floor(ctx.rng() * 3);
          for (var k = 0; k < nv; k++) verts.push(0.62 + ctx.rng() * 0.5);
          var ay = 50 + ctx.rng() * (H - 100);
          if (player && Math.abs(ay - player.y) < 64) ay = ay < player.y ? Math.max(46, ay - 110) : Math.min(H - 46, ay + 110);
          asteroids.push({
            x: W + 40 + ctx.rng() * 190,
            y: ay,
            vx: -(150 + ctx.rng() * 150),
            vy: (ctx.rng() - 0.5) * 90,
            r: 16 + ctx.rng() * 11,
            rot: ctx.rng() * 6.28, vr: (ctx.rng() - 0.5) * 2.4, verts: verts
          });
        }
      }
      function spawnWhiteHole() {
        whiteHoles.push({
          x: W + 200, y: 100 + ctx.rng() * (H - 200),
          R: 175, pull: 620, coreR: 16, spin: ctx.rng() * 6.28, labelT: 2.6
        });
      }
      function launchComet() {
        if (!cometWarn) return;
        comets.push({ x: W + 30, y: cometWarn.y0, vx: cometWarn.vx, vy: cometWarn.vy, r: 13 });
        cometWarn = null;
        ctx.sound("shoot");
      }
      function spawnDwarf() {
        dwarfs.push({
          x: W + 160, y: 80 + ctx.rng() * (H - 160),
          vy: (ctx.rng() - 0.5) * 22, R: 118, pull: 980, coreR: 13, spin: ctx.rng() * 6.28
        });
      }
      function spawnPulsar() {
        pulsar = {
          x: W - 34, y: 90 + ctx.rng() * (H - 180),
          t: 0, warnT: 0.85, activeT: 4.4, baseA: Math.PI, sweep: 0.5 + ctx.rng() * 0.25,
          phase: ctx.rng() * 6.28
        };
      }
      function flap() {
        if (!alive || finished || !player) return;
        flying = true;
        // Inside a gravity well, flaps weaken with depth (spaghettification zone).
        var lift = (inNebula ? -245 : FLAP_V) * (1 - 0.58 * gravityDepth);
        player.vy = lift;
        wingT = 0.2;
        shieldT = 0.28; // brief gravity shield makes escapes feel fair (weaker when deep)
        ctx.sound("pop");
      }
      var CAUSE_ICONS = { blackhole_stellar: "🕳️", blackhole_intermediate: "🕳️", blackhole_supermassive: "🕳️", comet: "☄️", dwarf: "⭐", pulsar: "📡", drift: "🌌", asteroid: "🪨", whitehole: "⚪" };
      var catalogCauses = CE_STARDUST_FLIGHT_CAUSES[ctx.lang] || CE_STARDUST_FLIGHT_CAUSES.en;
      function endRun(cause) {
        if (finished) return;
        finished = true;
        deathCause = cause || "drift";
        ctx.sound("hit");
        for (var i = 0; i < 22; i++) {
          sparks.push({ x: player.x, y: player.y, vx: (Math.random() - 0.5) * 260, vy: (Math.random() - 0.5) * 260, life: 0.7 + Math.random() * 0.5 });
        }
        var s = currentScore();
        var st = s >= 300 ? 3 : s >= 140 ? 2 : s >= 50 ? 1 : 0;
        var meters = Math.round(dist / 50);
        var catalogCause = deathCause.indexOf("catalog_") === 0 ? catalogCauses[deathCause.slice(8)] : null;
        var record = CE_STARDUST_FLIGHT_RECORDS[flight.hit()];
        var causeTitle = catalogCause ? catalogCause[0] + (record && deathCause !== "catalog_fragment" ? " · " + (record.name[ctx.lang] || record.name.en) : "") :
          ctx.t("death_" + deathCause + "_title");
        ctx.end(s, {
          won: false, stars: st,
          cause: {
            icon: CAUSE_ICONS[deathCause] || "🌌",
            title: causeTitle,
            fact: catalogCause ? catalogCause[1] : ctx.t("death_" + deathCause + "_fact")
          },
          stats: [
            { label: ctx.t("starsCollected"), value: "★ " + starsCaught },
            { label: ctx.t("bestCombo"), value: "×" + bestMult },
            { label: ctx.t("distance"), value: meters + " m" }
          ],
          cardLines: [
            ctx.t("starsCollected") + ": " + starsCaught + " · " + ctx.t("bestCombo") + " ×" + bestMult + " · " + meters + " m",
            (CAUSE_ICONS[deathCause] || "") + " " + causeTitle
          ]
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
        if (!shooting && Math.random() < dt * 0.3) {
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

        flightTime += dt;
        var kind = sectorKind();
        var dtw = dt * timeScale; // world slows near a supermassive black hole
        scroll += spd * dtw;
        // Nebula membership first (affects physics below).
        inNebula = false;
        for (i = 0; i < nebulae.length; i++) {
          var nb = nebulae[i];
          var ex = (player.x - nb.x) / nb.rx, ey = (player.y - nb.y) / nb.ry;
          if (ex * ex + ey * ey < 1) { inNebula = true; break; }
        }
        if (!inNebula) dist += spd * dtw;

        // Combo timer.
        if (comboTimer > 0) {
          comboTimer -= dt * (inNebula ? 3 : 1);
          if (comboTimer <= 0 && streak > 0) { streak = 0; syncHud(); }
        }

        // Gravity depth first: controls degrade the deeper you are in a well.
        gravityDepth = 0;
        superDepth = 0;
        var nearD = 1e9;
        for (i = 0; i < holes.length; i++) {
          var bh0 = holes[i];
          var dx0 = bh0.x - player.x, dy0 = bh0.y - player.y;
          var d0 = Math.sqrt(dx0 * dx0 + dy0 * dy0) || 1;
          if (d0 < bh0.R) {
            var f0 = 1 - d0 / bh0.R;
            if (f0 > gravityDepth) gravityDepth = f0;
            if (bh0.type === "supermassive" && f0 > superDepth) superDepth = f0;
            if (d0 < nearD) { nearD = d0; nearHoleAngle = Math.atan2(dy0, dx0); }
          }
        }
        for (i = 0; i < dwarfs.length; i++) {
          var dw0 = dwarfs[i];
          var ddx0 = dw0.x - player.x, ddy0 = dw0.y - player.y;
          var dd0 = Math.sqrt(ddx0 * ddx0 + ddy0 * ddy0) || 1;
          if (dd0 < dw0.R) {
            var df0 = 1 - dd0 / dw0.R;
            if (df0 > gravityDepth) gravityDepth = df0;
            if (dd0 < nearD) { nearD = dd0; nearHoleAngle = Math.atan2(ddy0, ddx0); }
          }
        }
        timeScale = 1 - 0.32 * superDepth;
        // Flap shield still helps, but weakens when deep in a well.
        var shield = shieldT > 0 ? 0.45 + 0.42 * gravityDepth : 1;
        // Black-hole gravity.
        var ax = 0, ay = 0;
        for (i = 0; i < holes.length; i++) {
          var bh = holes[i];
          var dx = bh.x - player.x, dy = bh.y - player.y;
          var d = Math.sqrt(dx * dx + dy * dy) || 1;
          if (d < bh.R) {
            var f = 1 - d / bh.R;
            var a = bh.pull * f * f * 1.9 * shield;
            ax += (dx / d) * a + (-dy / d) * a * 0.32;
            ay += (dy / d) * a + (dx / d) * a * 0.32;
            if (!bh.strong) {
              // Gentle hole: drag slows Carbo instead of swallowing it.
              player.vy *= (1 - 1.6 * f * dt);
              ax -= (dx / d) * a * 0.35;
              ay -= (dy / d) * a * 0.35;
            }
          }
          if (d < bh.coreR + player.r * 0.62) { endRun("blackhole_" + bh.type); return; }
        }
        // Dwarf-star gravity: tight radius, strong localized pull.
        for (i = 0; i < dwarfs.length; i++) {
          var dw = dwarfs[i];
          var ddx = dw.x - player.x, ddy = dw.y - player.y;
          var dd = Math.sqrt(ddx * ddx + ddy * ddy) || 1;
          if (dd < dw.R) {
            var df = 1 - dd / dw.R;
            var da = dw.pull * df * df * 1.9 * shield;
            ax += (ddx / dd) * da;
            ay += (ddy / dd) * da;
          }
          if (dd < dw.coreR + player.r * 0.62) { endRun("dwarf"); return; }
        }

        // White-hole repulsion: the theoretical opposite of a black hole.
        for (i = 0; i < whiteHoles.length; i++) {
          var wh = whiteHoles[i];
          var wx = player.x - wh.x, wy = player.y - wh.y;
          var wd = Math.sqrt(wx * wx + wy * wy) || 1;
          if (wd < wh.R) {
            var wf = 1 - wd / wh.R;
            var wa = wh.pull * wf * wf * 1.9;
            ax += (wx / wd) * wa;
            ay += (wy / wd) * wa;
          }
          if (wd < wh.coreR + player.r * 0.62) { endRun("whitehole"); return; }
        }
        // Stellar wind push (builds up, then blows ~3s; never kills directly).
        windFx = 0; windFy = 0;
        if (wind) {
          if (wind.phase === "build") {
            wind.t -= dt;
            var bf = 1 - Math.max(0, wind.t) / 0.8;
            windFx = wind.fx * bf * 0.35;
            windFy = wind.fy * bf * 0.35;
            if (wind.t <= 0) wind.phase = "blow";
          } else {
            wind.blowT -= dt;
            windFx = wind.fx;
            windFy = wind.fy;
            if (wind.blowT <= 0) wind = null;
          }
          if (wind) {
            ax += windFx;
            ay += windFy;
            for (i = 0; i < wind.streaks.length; i++) {
              var st = wind.streaks[i];
              st.x += (windFx * 2.6 * st.sp - spd * 0.4) * dt;
              st.y += windFy * 2.2 * st.sp * dt;
              if (st.x > W + 70) st.x = -70;
              if (st.x < -70) st.x = W + 70;
              if (st.y > H + 20) st.y = -20;
              if (st.y < -20) st.y = H + 20;
            }
          }
        }
        // Supernova shockwave: expanding ring shoves everything outward once.
        if (nova) {
          if (nova.phase === "flash") {
            nova.t -= dt;
            if (nova.t <= 0) { nova.phase = "ring"; ctx.sound("shoot"); }
          } else {
            nova.r += 540 * dtw;
            for (var ei = nova.ejecta.length - 1; ei >= 0; ei--) {
              var ep = nova.ejecta[ei];
              ep.x += ep.vx * dtw; ep.y += ep.vy * dtw;
              ep.vx *= 0.985; ep.vy *= 0.985; ep.life -= dtw;
              if (ep.life <= 0) nova.ejecta.splice(ei, 1);
            }
            var ndx = player.x - nova.cx, ndy = player.y - nova.cy;
            var nd = Math.sqrt(ndx * ndx + ndy * ndy) || 1;
            if (!nova.pushed && Math.abs(nd - nova.r) < 30) {
              nova.pushed = true;
              player.vx += (ndx / nd) * 300;
              player.vy += (ndy / nd) * 300;
            }
            for (i = 0; i < starItems.length; i++) {
              var nsp = starItems[i];
              var sdx2 = nsp.x - nova.cx, sdy2 = nsp.y - nova.cy;
              var sd2 = Math.sqrt(sdx2 * sdx2 + sdy2 * sdy2) || 1;
              if (Math.abs(sd2 - nova.r) < 30 && !nsp.novaPushed) {
                nsp.novaPushed = true;
                nsp.vxExtra += (sdx2 / sd2) * 190;
                nsp.vyExtra += (sdy2 / sd2) * 190;
              }
            }
            if (nova.r > 1550) {
              if (!nova.awarded) {
                nova.awarded = true;
                novaSurvived++;
                starScore += 10;
                floats.push({ x: player.x, y: player.y - 44, text: ctx.t("novaSurvived"), life: 1.6, big: true });
                ctx.sound("pickup");
                syncHud();
              }
              nova = null;
            }
          }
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
          endRun("drift");
          return;
        }

        var encounterHit = flight.update(dt, player, hazardLoad() < 2.6 && !nova);
        if (encounterHit) { endRun(encounterHit); return; }
        var encounterActive = flight.active();

        // Spawning.
        starT -= dt;
        if (starT <= 0) {
          spawnStar();
          starT = Math.max(0.42, 0.55 + ctx.rng() * 0.55 - time * 0.0012);
        }
        nebT -= dt;
        if (nebT <= 0) { if (nebulae.length < 2) spawnNebula(); nebT = 5 + ctx.rng() * 4; }
        bhT -= dt;
        if (bhT <= 0) {
          if (holes.length < 2 && hazardLoad() < 3.2) spawnHole();
          bhT = Math.max(3.2, 6.2 - time * 0.03) * (0.7 + ctx.rng() * 0.6);
        }
        // Comets: telegraphed, occasional, faster cadence late-game.
        if (cometWarn) {
          cometWarn.t -= dt;
          if (cometWarn.t <= 0) launchComet();
        } else {
          // Named comet crossings are scheduled by the catalog encounters.
          cometT -= dt;
          if (cometT <= 0) {
            if (hazardLoad() < 3.6) spawnCometWarn();
            var late = Math.min(1, time / 90);
            cometT = (7 + ctx.rng() * 5) * (1 - late * 0.3);
          }
        }
        dwarfT -= dt;
        if (dwarfT <= 0) { if (dwarfs.length < 1 && hazardLoad() < 3.2) spawnDwarf(); dwarfT = 12 + ctx.rng() * 8; }
        if (!pulsar) {
          pulsarT -= dt;
          if (pulsarT <= 0) { if (hazardLoad() < 3) spawnPulsar(); pulsarT = 18 + ctx.rng() * 12; }
        }
        // Push events + surprise hazards, capped so the sky never turns impossible.
        if (!wind) {
          windT -= dt;
          if (windT <= 0) {
            if (hazardLoad() < 4) { spawnWind(); windT = 12 + ctx.rng() * 8; }
            else windT = 1.5;
          }
        }
        if (!nova) {
          novaT -= dt;
          if (novaT <= 0) {
            if (hazardLoad() < 3.6) { spawnNova(); novaT = 15 + ctx.rng() * 11; }
            else novaT = 1.5;
          }
        }
        // Asteroid debris bursts are part of the continuous stream.
        astT -= dt;
        if (astT <= 0) {
          if (hazardLoad() < 4.2) { spawnAsteroidBurst(); astT = Math.max(5.5, 9.5 - time * 0.03) * (0.75 + ctx.rng() * 0.5); }
          else astT = 1.5;
        }
        if (whiteHoles.length === 0) {
          whT -= dt;
          if (whT <= 0) {
            if (hazardLoad() < 3.2) { spawnWhiteHole(); whT = 34 + ctx.rng() * 22; }
            else whT = 2;
          }
        }

        // Stars.
        for (i = starItems.length - 1; i >= 0; i--) {
          p = starItems[i];
          p.x -= spd * p.spd * dtw;
          p.x += (p.vxExtra + windFx * 0.22) * dtw;
          p.baseY = clamp(p.baseY + (p.vyExtra + windFy * 0.18) * dtw, 34, H - 34);
          p.vxExtra *= Math.max(0, 1 - 2.2 * dt);
          p.vyExtra *= Math.max(0, 1 - 2.2 * dt);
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
            if (m > before) {
              floats.push({ x: player.x, y: player.y - 34, text: "×" + m + "!", life: 1.1, big: true });
              nextStarGolden = true; // combo milestone: next star is a golden edge-chaser
            }
            starItems.splice(i, 1);
            syncHud();
          } else if (p.x < -40) {
            starItems.splice(i, 1);
          }
        }
        // Nebulae drift.
        for (i = nebulae.length - 1; i >= 0; i--) {
          p = nebulae[i];
          p.x -= spd * 0.5 * dtw;
          p.y += p.vy * dt;
          if (p.y < p.ry * 0.6) { p.y = p.ry * 0.6; p.vy = Math.abs(p.vy); }
          if (p.y > H - p.ry * 0.6) { p.y = H - p.ry * 0.6; p.vy = -Math.abs(p.vy); }
          if (p.x + p.rx < -60) nebulae.splice(i, 1);
        }
        // Black holes drift + core re-check after movement.
        for (i = holes.length - 1; i >= 0; i--) {
          p = holes[i];
          p.x -= spd * 0.82 * dtw;
          p.spin += dt * (1.6 + p.tier * 0.7);
          if (p.labelT > 0) p.labelT -= dt;
          var hdx = p.x - player.x, hdy = p.y - player.y;
          if (hdx * hdx + hdy * hdy < Math.pow(p.coreR + player.r * 0.62, 2)) { endRun("blackhole_" + p.type); return; }
          if (p.x + p.R < -80) holes.splice(i, 1);
        }
        // Comets streak diagonally; forgiving hitbox.
        for (i = comets.length - 1; i >= 0; i--) {
          p = comets[i];
          p.x += p.vx * dtw;
          p.y += p.vy * dtw;
          var cdx = p.x - player.x, cdy = p.y - player.y;
          if (cdx * cdx + cdy * cdy < Math.pow(p.r + player.r * 0.55, 2)) { endRun("comet"); return; }
          if (p.x < -120 || p.y < -80 || p.y > H + 80) comets.splice(i, 1);
        }
        // Dwarf stars drift slowly; solid core.
        for (i = dwarfs.length - 1; i >= 0; i--) {
          p = dwarfs[i];
          p.x -= spd * 0.55 * dtw;
          p.y += p.vy * dt;
          p.spin += dt * 2.2;
          if (p.y < 50) { p.y = 50; p.vy = Math.abs(p.vy); }
          if (p.y > H - 50) { p.y = H - 50; p.vy = -Math.abs(p.vy); }
          var wdx = p.x - player.x, wdy = p.y - player.y;
          if (wdx * wdx + wdy * wdy < Math.pow(p.coreR + player.r * 0.62, 2)) { endRun("dwarf"); return; }
          if (p.x + p.R < -60) dwarfs.splice(i, 1);
        }
        // Pulsar: telegraph beam, then a slow vertical sweep.
        if (pulsar) {
          pulsar.t += dt;
          var pa = pulsar.baseA + Math.sin(pulsar.t * 0.55 + pulsar.phase) * pulsar.sweep;
          pulsar.angle = pa;
          if (pulsar.t > pulsar.warnT && pulsar.t < pulsar.warnT + pulsar.activeT) {
            // Distance from player to beam ray.
            var bx = Math.cos(pa), by = Math.sin(pa);
            var px = player.x - pulsar.x, py = player.y - pulsar.y;
            var proj = px * bx + py * by;
            if (proj > 0) {
              var perp = Math.abs(px * by - py * bx);
              if (perp < 11 + player.r * 0.45) { endRun("pulsar"); return; }
            }
          }
          if (pulsar.t >= pulsar.warnT + pulsar.activeT) pulsar = null;
        }
        // Asteroids drift across; forgiving hitbox, solid rocks.
        for (i = asteroids.length - 1; i >= 0; i--) {
          p = asteroids[i];
          p.x += p.vx * dtw - spd * 0.35 * dtw;
          p.y += p.vy * dtw;
          p.rot += p.vr * dt;
          if (p.y < 24) { p.y = 24; p.vy = Math.abs(p.vy); }
          if (p.y > H - 24) { p.y = H - 24; p.vy = -Math.abs(p.vy); }
          var adx = p.x - player.x, ady = p.y - player.y;
          if (adx * adx + ady * ady < Math.pow(p.r * 0.8 + player.r * 0.55, 2)) { endRun("asteroid"); return; }
          if (p.x < -70) asteroids.splice(i, 1);
        }
        // White holes drift slowly; core touch ends the run.
        for (i = whiteHoles.length - 1; i >= 0; i--) {
          p = whiteHoles[i];
          p.x -= spd * 0.6 * dtw;
          p.spin += dt * 1.8;
          if (p.labelT > 0) p.labelT -= dt;
          var whdx = p.x - player.x, whdy = p.y - player.y;
          if (whdx * whdx + whdy * whdy < Math.pow(p.coreR + player.r * 0.62, 2)) { endRun("whitehole"); return; }
          if (p.x + p.R < -60) whiteHoles.splice(i, 1);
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
        var tierA = [0.13, 0.22, 0.32][bh.tier] * (bh.strong ? 1.7 : 0.75);
        // Gravity well rings: fiery orange-red = strong/deadly pull,
        // calm blue-violet = gentle pull that only slows you.
        g.strokeStyle = bh.strong
          ? "rgba(255,120,70," + (tierA + 0.08 * Math.sin(time * 5)).toFixed(3) + ")"
          : "rgba(140,170,255," + (tierA + 0.04 * Math.sin(time * 2)).toFixed(3) + ")";
        g.lineWidth = 2;
        g.setLineDash([10, 9]);
        g.lineDashOffset = -time * 26;
        g.beginPath(); g.arc(bh.x, bh.y, bh.R, 0, 6.29); g.stroke();
        g.strokeStyle = bh.strong ? "rgba(255,170,90," + (tierA * 0.95).toFixed(3) + ")" : "rgba(170,200,255," + (tierA * 0.8).toFixed(3) + ")";
        g.beginPath(); g.arc(bh.x, bh.y, bh.R * 0.55, 0, 6.29); g.stroke();
        g.setLineDash([]);
        // Spiraling dust particles.
        g.fillStyle = "#FFD9A0";
        for (var i = 0; i < bh.parts.length; i++) {
          var p = bh.parts[i];
          var rr2 = bh.R * (0.2 + 0.75 * ((p.d + time * 0.05 * p.s) % 1));
          var a = p.a + time * (1.1 + p.s) * (bh.strong ? 1.9 : 0.7) + (bh.R - rr2) * 0.02;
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
        var dg = g.createLinearGradient(-bh.coreR * bh.disk, 0, bh.coreR * bh.disk, 0);
        dg.addColorStop(0, "rgba(255,140,80,0)");
        dg.addColorStop(0.3, "rgba(255,160,90,0.85)");
        dg.addColorStop(0.5, "rgba(255,225,170,0.95)");
        dg.addColorStop(0.7, "rgba(190,120,255,0.85)");
        dg.addColorStop(1, "rgba(150,90,255,0)");
        g.fillStyle = dg;
        g.beginPath();
        g.ellipse(0, 0, bh.coreR * bh.disk, bh.coreR * 0.85, 0, 0, 6.29);
        g.fill();
        g.strokeStyle = "rgba(255,200,140,0.7)";
        g.lineWidth = 2;
        g.setLineDash([14, 10]);
        g.lineDashOffset = -time * 60;
        g.beginPath();
        g.ellipse(0, 0, bh.coreR * bh.disk * 0.74, bh.coreR * 0.62, 0, 0, 6.29);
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
        // Type label when the hole first appears.
        if (bh.labelT > 0) {
          var la = clamp(bh.labelT, 0, 1);
          g.font = "800 16px system-ui, sans-serif";
          g.textAlign = "center";
          g.textBaseline = "middle";
          var label = ctx.t(BH_TYPES[bh.type].label) + " · " + ctx.t(bh.strong ? "bh_strong" : "bh_gentle");
          var lw = g.measureText(label).width + 26;
          var lx = clamp(bh.x, lw / 2 + 6, W - lw / 2 - 6), ly = bh.y - bh.coreR - 34;
          g.fillStyle = "rgba(11,16,38," + (0.82 * la).toFixed(3) + ")";
          rr(lx - lw / 2, ly - 14, lw, 28, 14); g.fill();
          g.strokeStyle = "rgba(190,150,255," + (0.8 * la).toFixed(3) + ")";
          g.lineWidth = 1.5;
          rr(lx - lw / 2, ly - 14, lw, 28, 14); g.stroke();
          g.fillStyle = "rgba(255,243,214," + la.toFixed(3) + ")";
          g.fillText(label, lx, ly + 1);
        }
      }
      function drawCometWarn() {
        if (!cometWarn) return;
        var cw = cometWarn;
        var blink = 0.55 + 0.45 * Math.sin(time * 18);
        // Dashed predicted path.
        g.strokeStyle = "rgba(255,170,120," + (0.5 * blink).toFixed(3) + ")";
        g.lineWidth = 2.5;
        g.setLineDash([12, 10]);
        g.beginPath();
        g.moveTo(W, cw.y0);
        g.lineTo(W + cw.vx * 1.15, cw.y0 + cw.vy * 1.15);
        g.stroke();
        g.setLineDash([]);
        // Warning glint + label at the edge.
        g.save();
        g.translate(W - 16, cw.y0);
        g.rotate(time * 3);
        g.fillStyle = "rgba(255,205,120," + blink.toFixed(3) + ")";
        starPath(0, 0, 13, 0);
        g.fill();
        g.restore();
        g.font = "800 15px system-ui, sans-serif";
        g.textAlign = "right";
        g.textBaseline = "middle";
        g.fillStyle = "rgba(255,205,120," + blink.toFixed(3) + ")";
        g.fillText(ctx.t(cw.surprise ? "surpriseWarn" : "cometWarn"), W - 38, cw.y0 - 20);
        g.textAlign = "center";
      }
      function drawComet(c) {
        var ang = Math.atan2(c.vy, c.vx);
        var tailLen = 110;
        var tx = c.x - Math.cos(ang) * tailLen, ty = c.y - Math.sin(ang) * tailLen;
        var tg = g.createLinearGradient(c.x, c.y, tx, ty);
        tg.addColorStop(0, "rgba(200,240,255,0.85)");
        tg.addColorStop(0.4, "rgba(140,210,255,0.4)");
        tg.addColorStop(1, "rgba(140,210,255,0)");
        g.strokeStyle = tg;
        g.lineWidth = 7;
        g.lineCap = "round";
        g.beginPath(); g.moveTo(c.x, c.y); g.lineTo(tx, ty); g.stroke();
        g.lineWidth = 3;
        g.beginPath(); g.moveTo(c.x, c.y); g.lineTo(tx * 0.7 + c.x * 0.3, ty + 10); g.stroke();
        g.shadowBlur = 18;
        g.shadowColor = "#BEE8FF";
        var cg = g.createRadialGradient(c.x - 3, c.y - 3, 2, c.x, c.y, c.r + 4);
        cg.addColorStop(0, "#FFFFFF");
        cg.addColorStop(0.6, "#CFEFFE");
        cg.addColorStop(1, "#7FB8D8");
        g.fillStyle = cg;
        g.beginPath(); g.arc(c.x, c.y, c.r, 0, 6.29); g.fill();
        g.shadowBlur = 0;
        g.fillStyle = "rgba(90,140,170,0.55)";
        g.beginPath(); g.arc(c.x + 3, c.y + 3, 3.4, 0, 6.29); g.fill();
        g.beginPath(); g.arc(c.x - 4, c.y - 2, 2.4, 0, 6.29); g.fill();
      }
      function drawDwarf(dw) {
        // Tight gravity ring (compact but strong).
        g.strokeStyle = "rgba(160,220,255," + (0.3 + 0.08 * Math.sin(time * 3.4)).toFixed(3) + ")";
        g.lineWidth = 2;
        g.setLineDash([8, 8]);
        g.lineDashOffset = -time * 30;
        g.beginPath(); g.arc(dw.x, dw.y, dw.R, 0, 6.29); g.stroke();
        g.setLineDash([]);
        // Compact glow.
        var dg2 = g.createRadialGradient(dw.x, dw.y, 2, dw.x, dw.y, dw.coreR * 3.2);
        dg2.addColorStop(0, "rgba(220,245,255,0.75)");
        dg2.addColorStop(0.5, "rgba(160,220,255,0.28)");
        dg2.addColorStop(1, "rgba(160,220,255,0)");
        g.fillStyle = dg2;
        g.beginPath(); g.arc(dw.x, dw.y, dw.coreR * 3.2, 0, 6.29); g.fill();
        // Bright white-blue star with sparkle cross.
        g.shadowBlur = 20;
        g.shadowColor = "#DFF4FF";
        g.fillStyle = "#F4FCFF";
        g.beginPath(); g.arc(dw.x, dw.y, dw.coreR, 0, 6.29); g.fill();
        g.shadowBlur = 0;
        g.strokeStyle = "rgba(220,245,255,0.9)";
        g.lineWidth = 2.2;
        g.lineCap = "round";
        var sp = dw.coreR * (1.7 + 0.25 * Math.sin(time * 5 + dw.spin));
        g.beginPath();
        g.moveTo(dw.x - sp, dw.y); g.lineTo(dw.x + sp, dw.y);
        g.moveTo(dw.x, dw.y - sp); g.lineTo(dw.x, dw.y + sp);
        g.stroke();
        g.fillStyle = "#BFE6FF";
        g.beginPath(); g.arc(dw.x, dw.y, dw.coreR * 0.45, 0, 6.29); g.fill();
      }
      function drawPulsar() {
        if (!pulsar) return;
        var pu = pulsar;
        var active = pu.t > pu.warnT;
        var a = pu.angle != null ? pu.angle : pu.baseA;
        var len = W + 120;
        var ex = pu.x + Math.cos(a) * len, ey = pu.y + Math.sin(a) * len;
        // Beam (faint telegraph, bright when active).
        g.lineCap = "round";
        g.strokeStyle = active ? "rgba(140,230,255,0.32)" : "rgba(140,230,255,0.14)";
        g.lineWidth = active ? 22 : 12;
        g.beginPath(); g.moveTo(pu.x, pu.y); g.lineTo(ex, ey); g.stroke();
        g.strokeStyle = active ? "rgba(220,250,255,0.9)" : "rgba(220,250,255,0.35)";
        g.lineWidth = active ? 4 : 2;
        if (!active) g.setLineDash([14, 12]);
        g.beginPath(); g.moveTo(pu.x, pu.y); g.lineTo(ex, ey); g.stroke();
        g.setLineDash([]);
        // Pulsar star with rotating sparkle.
        g.shadowBlur = 16;
        g.shadowColor = "#8CE8FF";
        g.fillStyle = "#EAFBFF";
        g.beginPath(); g.arc(pu.x, pu.y, 10, 0, 6.29); g.fill();
        g.shadowBlur = 0;
        g.save();
        g.translate(pu.x, pu.y);
        g.rotate(time * 4);
        g.strokeStyle = "rgba(190,240,255,0.85)";
        g.lineWidth = 2;
        g.beginPath();
        g.moveTo(-17, 0); g.lineTo(17, 0);
        g.moveTo(0, -17); g.lineTo(0, 17);
        g.stroke();
        g.restore();
      }
      function drawWind() {
        if (!wind) return;
        // Bright source star glowing at the edge the wind blows from.
        var sg = g.createRadialGradient(wind.starX, wind.starY, 2, wind.starX, wind.starY, 130);
        sg.addColorStop(0, "rgba(255,240,190,0.85)");
        sg.addColorStop(0.4, "rgba(255,220,140,0.3)");
        sg.addColorStop(1, "rgba(255,220,140,0)");
        g.fillStyle = sg;
        g.beginPath(); g.arc(wind.starX, wind.starY, 130, 0, 6.29); g.fill();
        g.fillStyle = "#FFF3D6";
        g.beginPath(); g.arc(wind.starX, wind.starY, 9, 0, 6.29); g.fill();
        // Particle streaks streaming with the wind.
        var strength = wind.phase === "build" ? 0.35 + 0.65 * (1 - Math.max(0, wind.t) / 0.8) : 1;
        var ang = Math.atan2(wind.fy, wind.fx);
        g.strokeStyle = "rgba(255,233,176," + (0.5 * strength).toFixed(3) + ")";
        g.lineWidth = 2;
        g.lineCap = "round";
        for (var i = 0; i < wind.streaks.length; i++) {
          var st = wind.streaks[i];
          g.beginPath();
          g.moveTo(st.x, st.y);
          g.lineTo(st.x - Math.cos(ang) * st.len, st.y - Math.sin(ang) * st.len);
          g.stroke();
        }
        // Label while building/blowing.
        g.font = "800 16px system-ui, sans-serif";
        g.textAlign = "center";
        g.textBaseline = "middle";
        var label = ctx.t("windLabel");
        var lw = g.measureText(label).width + 26;
        var lx = clamp(wind.starX + (wind.fx > 0 ? 90 : -90), lw / 2 + 6, W - lw / 2 - 6);
        var ly = clamp(wind.starY - 34, 20, H - 20);
        g.fillStyle = "rgba(11,16,38,0.82)";
        rr(lx - lw / 2, ly - 14, lw, 28, 14); g.fill();
        g.strokeStyle = "rgba(255,217,138,0.8)";
        g.lineWidth = 1.5;
        rr(lx - lw / 2, ly - 14, lw, 28, 14); g.stroke();
        g.fillStyle = "#FFF3D6";
        g.fillText(label, lx, ly + 1);
      }
      function drawNova() {
        if (!nova) return;
        if (nova.phase === "flash") {
          // The doomed giant star swells, flickers, then collapses inward.
          var prog = clamp(1 - nova.t / 1.6, 0, 1);
          var fa = 0.55 + 0.45 * Math.sin(time * 34);
          var starR = 22 + 44 * Math.sin(prog * 3.1416) * fa;
          var fg = g.createRadialGradient(nova.cx, nova.cy, 2, nova.cx, nova.cy, 260);
          fg.addColorStop(0, "rgba(255,255,255," + (0.95 * fa).toFixed(3) + ")");
          fg.addColorStop(0.35, "rgba(255,214,150," + (0.55 * fa).toFixed(3) + ")");
          fg.addColorStop(0.7, "rgba(255,150,110," + (0.22 * fa).toFixed(3) + ")");
          fg.addColorStop(1, "rgba(255,150,110,0)");
          g.fillStyle = fg;
          g.beginPath(); g.arc(nova.cx, nova.cy, 260, 0, 6.29); g.fill();
          g.fillStyle = "rgba(255,252,240," + fa.toFixed(3) + ")";
          g.beginPath(); g.arc(nova.cx, nova.cy, starR, 0, 6.29); g.fill();
          g.font = "800 16px system-ui, sans-serif";
          g.textAlign = "right";
          g.textBaseline = "middle";
          g.fillStyle = "rgba(255,240,200," + fa.toFixed(3) + ")";
          g.fillText(ctx.t("novaLabel"), nova.cx - 14, nova.cy - 34);
          g.textAlign = "center";
        } else {
          // Explosion flash: brief full-sky glow as the shockwave is born.
          var glow = clamp(1 - nova.r / 420, 0, 1);
          if (glow > 0) {
            g.fillStyle = "rgba(255,236,200," + (0.34 * glow).toFixed(3) + ")";
            g.fillRect(0, 0, W, H);
          }
          var fade = clamp(1 - nova.r / 1700, 0.15, 1);
          g.strokeStyle = "rgba(255,225,170," + (0.85 * fade).toFixed(3) + ")";
          g.lineWidth = 7;
          g.beginPath(); g.arc(nova.cx, nova.cy, nova.r, 0, 6.29); g.stroke();
          g.strokeStyle = "rgba(255,170,120," + (0.45 * fade).toFixed(3) + ")";
          g.lineWidth = 16;
          if (nova.r > 14) { g.beginPath(); g.arc(nova.cx, nova.cy, nova.r - 12, 0, 6.29); g.stroke(); }
          g.strokeStyle = "rgba(255,255,255," + (0.5 * fade).toFixed(3) + ")";
          g.lineWidth = 2.5;
          g.beginPath(); g.arc(nova.cx, nova.cy, nova.r + 8, 0, 6.29); g.stroke();
          // Second, slower shockwave ring trailing the first.
          if (nova.r > 130) {
            g.strokeStyle = "rgba(190,200,255," + (0.35 * fade).toFixed(3) + ")";
            g.lineWidth = 4;
            g.beginPath(); g.arc(nova.cx, nova.cy, nova.r - 110, 0, 6.29); g.stroke();
          }
          // Ejecta: glowing debris thrown out by the explosion.
          for (var i = 0; i < nova.ejecta.length; i++) {
            var ep = nova.ejecta[i];
            g.fillStyle = "rgba(255,205,150," + clamp(ep.life, 0, 1).toFixed(3) + ")";
            g.beginPath(); g.arc(ep.x, ep.y, ep.r, 0, 6.29); g.fill();
          }
          // Bright remnant core + young nebula glow at the center.
          var cg2 = g.createRadialGradient(nova.cx, nova.cy, 2, nova.cx, nova.cy, 74);
          cg2.addColorStop(0, "rgba(255,250,230,0.95)");
          cg2.addColorStop(0.45, "rgba(255,200,140,0.45)");
          cg2.addColorStop(1, "rgba(200,160,255,0)");
          g.fillStyle = cg2;
          g.beginPath(); g.arc(nova.cx, nova.cy, 74, 0, 6.29); g.fill();
        }
      }
      function drawAsteroid(a) {
        g.save();
        g.translate(a.x, a.y);
        g.rotate(a.rot);
        g.beginPath();
        for (var i = 0; i < a.verts.length; i++) {
          var ang = (i / a.verts.length) * 6.283;
          var rad = a.r * a.verts[i];
          var px = Math.cos(ang) * rad, py = Math.sin(ang) * rad;
          if (i === 0) g.moveTo(px, py); else g.lineTo(px, py);
        }
        g.closePath();
        var ag = g.createRadialGradient(-a.r * 0.3, -a.r * 0.3, 2, 0, 0, a.r * 1.15);
        ag.addColorStop(0, "#C9B8A6");
        ag.addColorStop(0.6, "#8A7663");
        ag.addColorStop(1, "#5D4E3F");
        g.fillStyle = ag;
        g.fill();
        g.strokeStyle = "rgba(230,215,195,0.5)";
        g.lineWidth = 1.4;
        g.stroke();
        g.fillStyle = "rgba(70,58,45,0.55)";
        g.beginPath(); g.arc(a.r * 0.25, a.r * 0.15, a.r * 0.2, 0, 6.29); g.fill();
        g.beginPath(); g.arc(-a.r * 0.3, -a.r * 0.2, a.r * 0.14, 0, 6.29); g.fill();
        g.restore();
      }
      function drawWhiteHole(wh) {
        // Repulsion ring: bright dashed ring, particles streaming outward.
        g.strokeStyle = "rgba(200,240,255," + (0.3 + 0.07 * Math.sin(time * 3.2)).toFixed(3) + ")";
        g.lineWidth = 2;
        g.setLineDash([10, 9]);
        g.lineDashOffset = time * 30;
        g.beginPath(); g.arc(wh.x, wh.y, wh.R, 0, 6.29); g.stroke();
        g.setLineDash([]);
        g.fillStyle = "#DFF4FF";
        for (var i = 0; i < 10; i++) {
          var pr = ((time * 0.35 + i * 0.1) % 1) * wh.R;
          var pa = i * 2.4 + wh.spin;
          g.globalAlpha = 0.7 * (1 - pr / wh.R);
          g.beginPath();
          g.arc(wh.x + Math.cos(pa) * pr, wh.y + Math.sin(pa) * pr, 2, 0, 6.29);
          g.fill();
        }
        g.globalAlpha = 1;
        g.shadowBlur = 24;
        g.shadowColor = "#DFF4FF";
        var wg = g.createRadialGradient(wh.x, wh.y, 2, wh.x, wh.y, wh.coreR * 2.2);
        wg.addColorStop(0, "#FFFFFF");
        wg.addColorStop(0.5, "#EAFBFF");
        wg.addColorStop(1, "rgba(190,230,255,0.25)");
        g.fillStyle = wg;
        g.beginPath(); g.arc(wh.x, wh.y, wh.coreR, 0, 6.29); g.fill();
        g.shadowBlur = 0;
        if (wh.labelT > 0) {
          var la = clamp(wh.labelT, 0, 1);
          g.font = "800 15px system-ui, sans-serif";
          g.textAlign = "center";
          g.textBaseline = "middle";
          var label = ctx.t("whiteholeLabel");
          var lw = g.measureText(label).width + 26;
          var lx = clamp(wh.x, lw / 2 + 6, W - lw / 2 - 6), ly = wh.y - wh.coreR - 32;
          g.fillStyle = "rgba(11,16,38," + (0.82 * la).toFixed(3) + ")";
          rr(lx - lw / 2, ly - 14, lw, 28, 14); g.fill();
          g.strokeStyle = "rgba(190,230,255," + (0.8 * la).toFixed(3) + ")";
          g.lineWidth = 1.5;
          rr(lx - lw / 2, ly - 14, lw, 28, 14); g.stroke();
          g.fillStyle = "rgba(240,250,255," + la.toFixed(3) + ")";
          g.fillText(label, lx, ly + 1);
        }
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
        // In a gravity well the grain wobbles and stretches toward the hole
        // (gentle, kid-friendly spaghettification).
        var wobX = gravityDepth > 0.1 ? Math.sin(time * 42) * gravityDepth * 3.2 : 0;
        var wobY = gravityDepth > 0.1 ? Math.cos(time * 37) * gravityDepth * 2.6 : 0;
        g.translate(player.x + wobX, player.y + wobY);
        if (gravityDepth > 0.06) {
          g.rotate(nearHoleAngle);
          g.scale(1 + 0.38 * gravityDepth, 1 - 0.2 * gravityDepth);
          g.rotate(-nearHoleAngle);
        }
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
        drawWind();
        drawPulsar();
        for (i = 0; i < holes.length; i++) drawHole(holes[i]);
        for (i = 0; i < whiteHoles.length; i++) drawWhiteHole(whiteHoles[i]);
        for (i = 0; i < dwarfs.length; i++) drawDwarf(dwarfs[i]);
        for (i = 0; i < starItems.length; i++) drawStarItem(starItems[i]);
        for (i = 0; i < asteroids.length; i++) drawAsteroid(asteroids[i]);
        drawNova();
        drawCometWarn();
        for (i = 0; i < comets.length; i++) drawComet(comets[i]);
        flight.draw();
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
          sector: sector() + 1, sectorKind: sectorKind(), stars: starsCaught, score: currentScore(), flying: flying, inNebula: inNebula,
          holes: holes.length, nebulae: nebulae.length, starItems: starItems.length,
          holeX: nh ? nh.x : null, holeY: nh ? nh.y : null, holeTier: nh ? nh.tier : null,
          starX: ns ? ns.x : null, starY: ns ? ns.y : null,
          comets: comets.length, cometWarn: !!cometWarn, dwarfs: dwarfs.length,
          pulsar: !!pulsar, pulsarActive: pulsar ? pulsar.t > pulsar.warnT : false,
          deathCause: deathCause, finished: finished,
          holeType: nh ? nh.type : null, holeR: nh ? nh.R : null, holeCoreR: nh ? nh.coreR : null,
          gravityDepth: gravityDepth, superDepth: superDepth, timeScale: timeScale,
          vx: player ? player.vx : 0,
          wind: wind ? { phase: wind.phase, fx: wind.fx, fy: wind.fy } : null,
          windFx: windFx, windFy: windFy,
          nova: nova ? { phase: nova.phase, r: nova.r, pushed: nova.pushed } : null,
          novaSurvived: novaSurvived,
          asteroids: asteroids.length, whiteHoles: whiteHoles.length,
          catalogEncounter: flight.state(),
          cometSurprise: cometWarn ? !!cometWarn.surprise : false,
          cometWarnT: cometWarn ? cometWarn.t : null,
          goldenYs: starItems.filter(function (s) { return s.golden; }).map(function (s) { return Math.round(s.baseY); })
        };
      };
      window.CE_FLAP_DEBUG = {
        spawnComet: function () { spawnCometWarn(); },
        spawnDwarf: function () { spawnDwarf(); },
        spawnPulsar: function () { spawnPulsar(); },
        spawnHole: function () { spawnHole(); },
        spawnHoleType: function (type) { spawnHole(type); },
        placeHole: function (type, x, y) {
          spawnHole(type);
          var h = holes[holes.length - 1];
          h.x = x; h.y = y;
          return { x: h.x, y: h.y, R: h.R, coreR: h.coreR };
        },
        flap: function () { flap(); },
        holeInfo: function () {
          return holes.map(function (h) { return { type: h.type, x: h.x, y: h.y, R: h.R, coreR: h.coreR, pull: h.pull }; });
        },
        setPlayer: function (x, y) { if (player) { player.x = x; player.y = y; player.vx = 0; player.vy = 0; } },
        aimCometAtPlayer: function () {
          if (!player) return;
          cometWarn = { t: 0.62, y0: player.y, vy: 0, vx: -760 };
        },
        kill: function (cause) { endRun(cause); },
        setTime: function (t) { time = t; },
        spawnWind: function () { spawnWind(); },
        spawnNova: function () { spawnNova(); },
        spawnAsteroids: function () { spawnAsteroidBurst(); },
        spawnWhiteHole: function () { spawnWhiteHole(); },
        spawnGolden: function (n) {
          var ys = [];
          for (var i = 0; i < (n || 1); i++) { var s = spawnStar(true); ys.push(Math.round(s.baseY)); }
          return ys;
        },
        aimAsteroidAtPlayer: function () {
          if (!player) return;
          asteroids.push({ x: player.x + 260, y: player.y, vx: -240, vy: 0, r: 14, rot: 0, vr: 0.5, verts: [1, 0.8, 1.05, 0.85, 1, 0.75, 0.95, 0.9] });
        },
        clearHazards: function () { holes = []; dwarfs = []; comets = []; cometWarn = null; pulsar = null; asteroids = []; whiteHoles = []; wind = null; nova = null; windFx = 0; windFy = 0; gravityDepth = 0; superDepth = 0; timeScale = 1; }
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
          flightTime = 0;
          scroll = 0;
          dist = 0;
          starsCaught = 0;
          starScore = 0;
          streak = 0;
          comboTimer = 0;
          bestMult = 1;
          starT = 0.2;
          nebT = 1.2;
          bhT = 3.2;
          cometT = 4.5;
          dwarfT = 7;
          pulsarT = 10;
          windT = 8;
          novaT = 6.5;
          astT = 3.4;
          whT = 20;
          nextStarGolden = false;
          novaSurvived = 0;
          windFx = 0;
          windFy = 0;
          wingT = 0;
          shieldT = 0;
          inNebula = false;
          deathCause = null;
          lastHud = "";
          shooting = null;
          player = { x: BASE_X, y: H / 2, vx: 0, vy: 0, r: 15 };
          starItems = [];
          nebulae = [];
          holes = [];
          comets = [];
          dwarfs = [];
          cometWarn = null;
          pulsar = null;
          asteroids = [];
          whiteHoles = [];
          wind = null;
          nova = null;
          floats = [];
          trail = [];
          sparks = [];
          flight.reset();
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

