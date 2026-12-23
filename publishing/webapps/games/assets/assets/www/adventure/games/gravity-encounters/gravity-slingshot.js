/* CarboEvera — Gravity Slingshot. Bend a probe's path with planetary gravity. */
(function () {
"use strict";

var PAD = { x: 72, y: 250 };
var MAX_LAUNCHES = 5;
var FIRST_WINDOW = 12;
var FINAL_WINDOW = 24;
var LATE_PENALTY = 15;
var FLIGHT_STEP = 1 / 240;
var MOONS = window.CEGravityEncounters;
var CATALOG = window.CEGravityCatalog || {};
var ENDLESS = window.CEGravityEndless, params = new URLSearchParams(window.location ? window.location.search : "");
var STAGE_MODE = !!(ENDLESS && CATALOG.endless && (params.get("mode")==="endless" ||
  (params.get("mode")!=="classic" && !params.has("daily") && !params.has("challenge") && !params.has("seed"))));
// Earlier shared Endless challenges remain comparable with the original rules.
var FALL_MODE = STAGE_MODE && (params.get("rules")==="2" || !params.has("challenge"));
var FALL_WORDS = {
  en:{meteor:"A falling space rock hit the probe ({moon}).",label:"Falling rock",desc:"Rocks can sweep down across your flight path."},
  vi:{meteor:"Tàu va phải thiên thạch rơi ({moon}).",label:"Thiên thạch rơi",desc:"Thiên thạch có thể rơi từ trên xuống, cắt ngang đường bay."},
  fr:{meteor:"La sonde a heurté un bloc rocheux en chute ({moon}).",label:"Bloc en chute",desc:"Des blocs rocheux peuvent traverser la trajectoire de haut en bas."}
};
var STAGE_WORDS = {
  en:{mode:"Endless",stop:"End run & save score",sector:"Sector",clears:"Sectors cleared",rocks:"Debris from {moon} crossed your path.",field:"Debris: ",planet:"Crashed into {moon}.",runOver:"No launches left. Run over.",voluntary:"You ended this run.",desc:"New orbits and drifting debris in every sector. Clear the ring to fly on; miss all your launches and the run ends.",physical:"Real catalog names; this game's orbits and debris fields are fictional.",catalog:"Explore the astronomy catalog"},
  vi:{mode:"Vô hạn",stop:"Dừng và lưu điểm",sector:"Chặng",clears:"Chặng đã vượt",rocks:"Tàu va vào mảnh vỡ của {moon}.",field:"Mảnh vỡ: ",planet:"Tàu va vào {moon}.",runOver:"Hết lượt phóng. Kết thúc chuyến bay.",voluntary:"Bạn đã dừng chuyến bay.",desc:"Mỗi chặng có bố cục mới và mảnh vỡ trôi ngang. Vào vòng đích để đi tiếp; hết lượt phóng thì kết thúc.",physical:"Tên lấy từ Kho thiên văn; quỹ đạo và các cụm mảnh vỡ trong game là hư cấu.",catalog:"Tra cứu Kho thiên văn"},
  fr:{mode:"Sans fin",stop:"Arrêter et enregistrer le score",sector:"Secteur",clears:"Secteurs franchis",rocks:"Un débris de {moon} a heurté la sonde.",field:"Débris : ",planet:"Collision avec {moon}.",runOver:"Plus de lancements. Fin du vol.",voluntary:"Tu as mis fin au vol.",desc:"Des orbites et des débris différents à chaque secteur. Atteins l’anneau pour continuer ; le vol s’arrête si tu épuises tes lancements.",physical:"Objets réels du catalogue ; orbites et champs de débris fictifs.",catalog:"Consulter le catalogue astronomique"}
};
var CATALOG_PATH={en:"/en/adventure/astronomy-library/",vi:"/vi/adventure/kho-thien-van/",fr:"/en/adventure/astronomy-library/"};
var FR_NAMES={"jupiter":"Jupiter","jupiter-europa":"Europe","saturn":"Saturne","saturn-titan":"Titan"};
var MOON_WORDS = {
  "en": {
    "orbitNote": "Model only: paths, sizes and speeds are not to scale.",
    "moonAim": "A moving moon can steer the probe. Try a different angle or wait for a different side of its orbit. A flyby gives no extra points.",
    "moon": "Moon",
    "moonCrash": "Hit {moon}.",
    "moonGain": "A flyby of {moon} added speed.",
    "moonLoss": "A flyby of {moon} reduced speed.",
    "moonBend": "A flyby of {moon} changed the path.",
    "forecast": "If launched now: {effect}",
    "flown": "Last flight: {effect}",
    "pauseHint": "The dotted line uses the same forces and moving moon as the flight.",
    "sourceText": "NASA: how Cassini used Titan’s gravity"
  },
  "vi": {
    "orbitNote": "Mô hình minh họa: quỹ đạo, kích thước và tốc độ không theo tỉ lệ thực.",
    "moonAim": "Trọng lực của mặt trăng đang di chuyển có thể bẻ đường bay. Thử đổi góc, hoặc chờ mặt trăng sang phía khác. Bay sượt không tự cộng điểm.",
    "moon": "Mặt trăng",
    "moonCrash": "Va vào {moon}.",
    "moonGain": "Bay sượt qua {moon} làm tàu tăng tốc.",
    "moonLoss": "Bay sượt qua {moon} làm tàu giảm tốc.",
    "moonBend": "Bay sượt qua {moon} làm đường bay đổi hướng.",
    "forecast": "Nếu phóng ngay: {effect}",
    "flown": "Lượt vừa rồi: {effect}",
    "pauseHint": "Đường chấm dùng cùng lực hút và vị trí mặt trăng đang di chuyển như khi bay thật trong trò chơi.",
    "sourceText": "NASA: tàu Cassini dùng trọng lực của Titan thế nào?"
  },
  "fr": {
    "orbitNote": "Modèle simplifié : orbites, tailles et vitesses ne sont pas à l’échelle.",
    "moonAim": "La gravité d’une lune en mouvement peut dévier la sonde. Essaie un autre angle ou attends que la lune passe de l’autre côté. Le survol ne donne pas de points.",
    "moon": "Lune",
    "moonCrash": "Collision avec {moon}.",
    "moonGain": "Le survol de {moon} a accéléré la sonde.",
    "moonLoss": "Le survol de {moon} a ralenti la sonde.",
    "moonBend": "Le survol de {moon} a dévié la sonde.",
    "forecast": "Si tu lances maintenant : {effect}",
    "flown": "Dernier vol : {effect}",
    "pauseHint": "Le tracé utilise les mêmes forces et le même mouvement de la lune que le vol.",
    "sourceText": "NASA : comment Cassini a utilisé la gravité de Titan"
  }
};
var reducedMotion = typeof window.matchMedia==="function" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

function orbitPosition(planet, index, time) {
  var radius = 22 + index * 8;
  var phase = time * (0.24 - index * 0.045) + (planet.phase === undefined ? index * 2 : planet.phase);
  return {
    x: planet.x + radius * Math.cos(phase),
    y: planet.y + radius * Math.sin(phase)
  };
}
var LEVELS = [
  {
    nameKey: "lvl1Name",
    planets: [{ x: 400, y: 250, r: 36, mu: 2.4e6, nameKey: "pTerra", color: "#4cc9f0", dark: "#1d6f9e" }],
    target: { x: 725, y: 250, r: 27 }
  },
  {
    nameKey: "lvl2Name",
    planets: [
      { x: 320, y: 160, r: 30, mu: 2.0e6, nameKey: "pEmber", color: "#f4976c", dark: "#a34d1f" },
      { x: 530, y: 340, r: 38, mu: 2.6e6, nameKey: "pGiant", color: "#c77dff", dark: "#6d3ba8" }
    ],
    target: { x: 725, y: 150, r: 27 }
  },
  {
    nameKey: "lvl3Name",
    planets: [
      { x: 290, y: 340, r: 28, mu: 1.9e6, nameKey: "pFrost", color: "#90e0ef", dark: "#2a7fa5" },
      { x: 470, y: 175, r: 34, mu: 2.5e6, nameKey: "pTerra", color: "#4cc9f0", dark: "#1d6f9e" },
      { x: 610, y: 330, r: 26, mu: 1.8e6, nameKey: "pBloom", color: "#80ed99", dark: "#2f8f4e" }
    ],
    target: { x: 725, y: 385, r: 25 }
  }
];

function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }

window.CE_GAME = {
  size: { w: 800, h: 500 },
  recordMode: STAGE_MODE ? "endless" : "",
  modeWords: STAGE_MODE ? STAGE_WORDS : null,
  ruleSet: FALL_MODE ? "2" : "",
  strings: {
    en: {
      windowOpen: "Launch window closes in", lastWindow: "Final window (−15 pts) closes in", missedWindow: "Final launch window missed", seconds: "s", orbitHint: "Planets follow simplified circular paths. The dotted preview accounts for motion during flight.",
      levelWord: "Level", launchesLeft: "launches left",
      lvl1Name: "First Bend", lvl2Name: "Twin Giants", lvl3Name: "The Garden Maze",
      pTerra: "Terra", pEmber: "Ember", pGiant: "Giant", pFrost: "Frost", pBloom: "Bloom",
      angleWord: "Angle", powerWord: "Power", launchBtn: "🚀 Launch",
      aimHint: "Drag back from the probe to aim, then release to launch. Or use ↑ ↓ for angle, ← → for power, Space to launch. Let gravity bend your path into the glowing ring!",
      crashed: "💥 Crashed into a planet!", lostSpace: "🌌 Lost in deep space!", drifted: "🌀 Drifted too long!",
      levelClear: "🎯 Ring reached!", levelFailed: "Out of launches — onward!",
      targetWord: "Target"
    },
    vi: {
      windowOpen: "Còn thời gian phóng", lastWindow: "Cửa sổ cuối (−15 điểm), còn", missedWindow: "Đã lỡ cửa sổ phóng cuối", seconds: "giây", orbitHint: "Các hành tinh chuyển động theo quỹ đạo tròn đơn giản hóa. Đường chấm dự đoán đường bay khi chúng đang di chuyển.",
      levelWord: "Màn", launchesLeft: "lần phóng còn lại",
      lvl1Name: "Cú Bẻ Đầu Tiên", lvl2Name: "Hai Gã Khổng Lồ", lvl3Name: "Mê Cung Vườn Sao",
      pTerra: "Đất", pEmber: "Than Hồng", pGiant: "Khổng Lồ", pFrost: "Băng Giá", pBloom: "Hoa Nở",
      angleWord: "Góc", powerWord: "Lực", launchBtn: "🚀 Phóng",
      aimHint: "Kéo ngược từ tàu thăm dò để ngắm, rồi thả ra để phóng. Hoặc dùng ↑ ↓ chỉnh góc, ← → chỉnh lực, Space để phóng. Hãy để trọng lực bẻ cong đường bay vào vòng sáng!",
      crashed: "💥 Va vào hành tinh!", lostSpace: "🌌 Lạc vào không gian sâu!", drifted: "🌀 Trôi quá lâu!",
      levelClear: "🎯 Đã vào vòng đích!", levelFailed: "Hết lần phóng — đi tiếp nào!",
      targetWord: "Đích"
    },
    fr: {
      windowOpen: "Fin du créneau de lancement dans", lastWindow: "Dernier créneau (−15 pts), encore", missedWindow: "Dernier créneau de lancement manqué", seconds: "s", orbitHint: "Les planètes suivent des orbites circulaires simplifiées. Le tracé en pointillés tient compte de leur mouvement.",
      levelWord: "Niveau", launchesLeft: "lancements restants",
      lvl1Name: "Premier virage", lvl2Name: "Géantes jumelles", lvl3Name: "Le labyrinthe-jardin",
      pTerra: "Terra", pEmber: "Braise", pGiant: "Géante", pFrost: "Givre", pBloom: "Floraison",
      angleWord: "Angle", powerWord: "Puissance", launchBtn: "🚀 Lancer",
      aimHint: "Tire la sonde en arrière pour viser, puis relâche pour la lancer. Ou utilise ↑ ↓ pour l’angle, ← → pour la puissance, Espace pour lancer. Laisse la gravité courber ta trajectoire jusqu’à l’anneau lumineux !",
      crashed: "💥 Collision avec une planète !", lostSpace: "🌌 Perdu dans l’espace profond !", drifted: "🌀 Dérive trop longue !",
      levelClear: "🎯 Anneau atteint !", levelFailed: "Plus de lancements — on continue !",
      targetWord: "Cible"
    }
  },
  rules: {
    en: "<p>Launch the probe from the pad on the left and guide it into the <b>glowing target ring</b> on the right. Planets pull the probe with gravity — fly close to bend your path, but don't crash!</p><p><b>Aim:</b> drag back from the probe and release, or set angle with ↑ ↓ and power with ← →, then press <b>Space</b> to launch. The dotted line previews your flight.</p><p>You have <b>5 launches</b> per level and 3 levels. Fewer launches = more points. In the first 12 seconds of aiming per level, there is no time penalty. The next 12 seconds cost 15 points on a successful flight. Miss both windows and the level ends. This is a simplified model of gravity assists.</p>",
    vi: "<p>Phóng tàu thăm dò từ bệ bên trái và dẫn nó vào <b>vòng đích phát sáng</b> bên phải. Các hành tinh hút tàu bằng trọng lực — bay sát để bẻ cong đường bay, nhưng đừng va chạm!</p><p><b>Ngắm:</b> kéo ngược từ tàu rồi thả ra, hoặc chỉnh góc bằng ↑ ↓ và lực bằng ← →, rồi nhấn <b>Space</b> để phóng. Đường chấm cho xem trước đường bay.</p><p>Bạn có <b>5 lần phóng</b> cho mỗi màn và 3 màn. Càng ít lần phóng càng nhiều điểm. Trong 12 giây ngắm đầu tiên của mỗi màn, điểm được giữ nguyên. Phóng trong 12 giây tiếp theo sẽ bị trừ 15 điểm nếu tới đích. Lỡ cả hai cửa sổ thì màn kết thúc. Đây là mô hình đơn giản hóa của kỹ thuật trợ lực hấp dẫn.</p>",
    fr: "<p>Lance la sonde depuis la rampe de lancement, à gauche, et guide-la jusqu’à l’<b>anneau cible lumineux</b>, à droite. Les planètes attirent la sonde par leur gravité : frôle-les pour courber ta trajectoire, mais attention à ne pas t’écraser !</p><p><b>Visée :</b> tire la sonde en arrière puis relâche, ou règle l’angle avec ↑ ↓ et la puissance avec ← →, puis appuie sur <b>Espace</b> pour lancer. La ligne en pointillés te montre ta trajectoire à l’avance.</p><p>Tu as <b>5 lancements</b> par niveau et 3 niveaux. Moins de lancements = plus de points. Tu as 12 secondes de visée sans pénalité par niveau. Pendant les 12 secondes suivantes, un tir réussi rapporte 15 points de moins. Si les deux créneaux sont manqués, le niveau se termine. Le jeu simplifie le principe de l’assistance gravitationnelle.</p>"
  },
  create: function (ctx) {
    var g = ctx.g, W = ctx.W, H = ctx.H;
    var alive = true, ended = false;
    var levelIdx = 0, launchesUsed = 0, cleared = [false, false, false];
    var angle = 18, powerPct = 55;
    var phase = "aim"; /* aim | fly | banner */
    var probe = { x: PAD.x, y: PAD.y, vx: 0, vy: 0 };
    var trail = [], flyTime = 0;
    var dragging = false, drag = { x: 0, y: 0 }, dragLen = 0;
    var bannerText = "", bannerTimer = 0, afterBanner = null;
    var time = 0, aimTime = 0, flightStart = 0, flightRemainder = 0;
    var windowEl = null, launchEl = null;
    var readoutEl = null, lastReadout = "";
    var previewEl = null, lastFlightEl = null, lastPreview = "";
    var moons = [], scene = null, clearedCount = 0;
    // Unseeded restarts get a new sequence, while a shared challenge replays its sequence.
    var stageRng;
    if(STAGE_MODE) {
      var runSeed=params.has("seed") ? ctx.seed : 1+Math.floor(Math.random()*0x7ffffffe);
      window.CE_GAME.activeSeed=runSeed;
      stageRng=ENDLESS.rng(runSeed);
    }
    var stageWords = STAGE_WORDS[ctx.lang] || STAGE_WORDS.en;
    var fallWords = FALL_WORDS[ctx.lang] || FALL_WORDS.en;
    function maxLaunches() { return STAGE_MODE ? ENDLESS.attempts(levelIdx) : MAX_LAUNCHES; }
    var words = MOON_WORDS[ctx.lang] || MOON_WORDS.en;

    function astronomyName(id) {
      var r=(CATALOG.records||{})[id];
      return r && r.name && (r.name[ctx.lang] || (ctx.lang==="fr" && FR_NAMES[id]) || r.name.en) || id;
    }
    function effect(kind,id) { return (words[kind]||stageWords[kind]||fallWords[kind]).replace("{moon}",astronomyName(id)); }
    function formatEffect(kind,id,pattern) { return words[pattern].replace("{effect}",effect(kind,id)); }
    function reportFlight(result) {
      if (!lastFlightEl) return;
      if (typeof result==="object") {
        lastFlightEl.textContent=formatEffect(result.kind,result.id,"flown");
        return;
      }
      if(STAGE_MODE && result!=="levelClear") {
        lastFlightEl.textContent=words.flown.replace("{effect}",t(result));
        return;
      }
      if(!moons.length) return;
      var cfg=moons[0], kind=typeof result==="object" ? result.kind : MOONS.passKind((probe.moonPass||{})[cfg.id]);
      lastFlightEl.textContent=kind ? formatEffect(kind,cfg.id,"flown") : "";
    }

    function t(k) { return ctx.t(k); }
    function lvl() { return STAGE_MODE ? scene : LEVELS[levelIdx]; }

    function accel(x, y, at, samples, layout) {
      var ax = 0, ay = 0;
      layout.planets.forEach(function (p, index) {
        var orbit = orbitPosition(p, index, at);
        var dx = orbit.x - x, dy = orbit.y - y;
        var d2 = dx * dx + dy * dy + 900;
        var inv = p.mu / (d2 * Math.sqrt(d2));
        ax += dx * inv;
        ay += dy * inv;
      });
      samples.forEach(function(s) { ax+=s.fx; ay+=s.fy; });
      return [ax, ay];
    }

    function speed() { return 120 + (powerPct / 100) * 300; }

    function updateLevel() {
      ctx.setLevel((STAGE_MODE ? stageWords.sector+" "+(levelIdx+1) : (levelIdx+1)+"/3") +
        " · " + (maxLaunches() - launchesUsed) + " " + t("launchesLeft"));
    }

    function setupLevel() {
      if (STAGE_MODE) {
        scene=ENDLESS.select(stageRng,levelIdx,CATALOG,scene,canClear,FALL_MODE);
        time=0;
      }
      moons=STAGE_MODE ? scene.moons : (MOONS ? MOONS.encounters(levelIdx,CATALOG) : []);
      if (STAGE_MODE) updateField();
      lastPreview="";
      if(previewEl) previewEl.textContent=moons.length ? words.moon+": "+astronomyName(moons[0].id)+". "+words.moonAim : "";
      if(lastFlightEl) lastFlightEl.textContent="";
      launchesUsed = 0;
      aimTime = 0;
      angle = 18; powerPct = 55;
      probe = { x: PAD.x, y: PAD.y, vx: 0, vy: 0 };
      trail = [];
      dragging = false;
      phase = "aim";
      updateLevel();
      updateReadout(true);
    }

    function resetProbe() {
      probe = { x: PAD.x, y: PAD.y, vx: 0, vy: 0 };
      trail = [];
      phase = "aim";
      updateLevel();
    }

    function banner(text, secs, next) {
      bannerText = text;
      bannerTimer = secs;
      afterBanner = next;
      phase = "banner";
    }

    function nextLevelOrEnd() {
      if (STAGE_MODE || levelIdx < 2) {
        levelIdx++;
        setupLevel();
      } else {
        finishGame();
      }
    }

    function finishGame(reason) {
      if (ended) return;
      ended = true;
      var total = ctx.getScore();
      if(STAGE_MODE) {
        ctx.end(total,{stars:Math.min(3,Math.floor(clearedCount/2)),stats:[{label:stageWords.clears,value:clearedCount}],
          cause:{title:reason||stageWords.runOver}});
        return;
      }
      var completed = cleared[0] && cleared[1] && cleared[2];
      var stars = total >= 2600 ? 3 : total >= 1500 ? 2 : completed ? 1 : 0;
      ctx.end(total, { won: completed, stars: stars });
    }

    function launch() {
      if (!alive || ended || phase !== "aim" || aimTime >= FINAL_WINDOW) return;
      launchesUsed++;
      var rad = (angle * Math.PI) / 180, sp = speed();
      probe = { x: PAD.x, y: PAD.y, vx: Math.cos(rad) * sp, vy: -Math.sin(rad) * sp };
      trail = [{ x: probe.x, y: probe.y }];
      flyTime = 0;
      flightStart = time;
      flightRemainder = 0;
      dragging = false;
      phase = "fly";
      ctx.sound("shoot");
      updateLevel();
    }

    function onSuccess() {
      var pts = Math.max(200, 1000 - (launchesUsed - 1) * 200);
      if (aimTime >= FIRST_WINDOW) pts -= LATE_PENALTY;
      ctx.addScore(pts);
      if(STAGE_MODE) clearedCount++; else cleared[levelIdx] = true;
      ctx.sound("pickup");
      banner(t("levelClear") + " +" + pts, 1.5, nextLevelOrEnd);
    }

    function onFail(kindKey) {
      ctx.sound("hit");
      var label=typeof kindKey==="object" ? effect(kindKey.kind,kindKey.id) : t(kindKey);
      if (launchesUsed >= maxLaunches()) {
        if(STAGE_MODE) banner(label, 1.5, function(){finishGame(label+" "+stageWords.runOver);});
        else banner(label+" · "+t("levelFailed"), 1.5, nextLevelOrEnd);
      }
      else banner(label, 1.1, resetProbe);
    }

    function advance(probe, at, layout, satellites, solving) {
      layout=layout||lvl(); satellites=satellites||moons;
      var samples=satellites.map(function(moon) { return MOONS.sample(moon,layout.planets,orbitPosition,probe.x,probe.y,at); });
      if(samples.length && !solving) MOONS.updatePass(probe,samples,FLIGHT_STEP);
      var a = accel(probe.x, probe.y, at,samples,layout);
      probe.vx += a[0] * FLIGHT_STEP;
      probe.vy += a[1] * FLIGHT_STEP;
      probe.x += probe.vx * FLIGHT_STEP;
      probe.y += probe.vy * FLIGHT_STEP;
      var hit = layout.planets.find(function (planet, index) {
        var orbit = orbitPosition(planet, index, at + FLIGHT_STEP);
        return Math.hypot(probe.x - orbit.x, probe.y - orbit.y) < planet.r + 5;
      });
      if (hit) return hit.id ? {kind:"planet",id:hit.id,x:probe.x,y:probe.y} : "crashed";
      if(layout.falls) {
        var fall=ENDLESS.hitFall(layout,probe.x,probe.y,at+FLIGHT_STEP);
        if(fall)return {kind:"meteor",id:fall.id,x:probe.x,y:probe.y};
      }
      if(layout.fragments) {
        var bit=ENDLESS.hitRock(layout,probe.x,probe.y,at+FLIGHT_STEP);
        if(bit) return {kind:"rocks",id:bit.id,x:probe.x,y:probe.y};
      }
      for(var i=0;i<satellites.length;i++) {
        var m=satellites[i], p=MOONS.position(m,layout.planets,orbitPosition,at+FLIGHT_STEP);
        if (Math.hypot(probe.x-p.x,probe.y-p.y)<m.size+5) return {kind:"moonCrash",id:m.id,x:probe.x,y:probe.y};
      }
      var target = layout.target;
      if (Math.hypot(probe.x - target.x, probe.y - target.y) < target.r) return "levelClear";
      if (probe.x < -40 || probe.x > W + 40 || probe.y < -40 || probe.y > H + 40) return "lostSpace";
      return null;
    }

    function trial(layout, at, a, power) {
      var radians=a*Math.PI/180, sp=120+3*power;
      var trialProbe={x:PAD.x,y:PAD.y,vx:Math.cos(radians)*sp,vy:-Math.sin(radians)*sp};
      for(var i=0;i<Math.round(4 / FLIGHT_STEP);i++) {
        var result=advance(trialProbe,at+i*FLIGHT_STEP,layout,layout.moons,true);
        if(result) return result;
      }
      return "drifted";
    }

    function canClear(layout) {
      var direct=Math.round(Math.atan2(PAD.y-layout.target.y,layout.target.x-PAD.x)*180/Math.PI/2)*2;
      var offsets=[0,-4,4,-8,8,-12,12,-18,18,-24,24,-32,32];
      var powers=[73,94,55,37];
      var open=0;
      // Two independent early launch windows, with angles and powers close to real keyboard inputs.
      for(var at of [1.25,4.25,7.25]) {
        var found=offsets.some(function(offset) {
          return powers.some(function(power){
            var a=direct+offset;
            return [at,at-0.125,at+0.125].every(function(when){return trial(layout,when,a,power)==="levelClear";});
          });
        });
        if(found && ++open>=2) return true;
      }
      return false;
    }

    function stepFly(dt) {
      flightRemainder += dt;
      while (flightRemainder >= FLIGHT_STEP) {
        var result = advance(probe, flightStart + flyTime);
        flyTime += FLIGHT_STEP;
        flightRemainder -= FLIGHT_STEP;
        if (result) {
          reportFlight(result);
          if (result === "levelClear") onSuccess(); else onFail(result);
          return;
        }
      }
      trail.push({ x: probe.x, y: probe.y });
      if (trail.length > 400) trail.shift();
      if (flyTime > 14) { reportFlight("drifted"); onFail("drifted"); }
    }

    function previewDots() {
      var rad = angle * Math.PI / 180, sp = speed();
      var predicted = { x: PAD.x, y: PAD.y, vx: Math.cos(rad) * sp, vy: -Math.sin(rad) * sp };
      var dots = [], result = null;
      for (var i = 0; i < 960; i++) {
        result = advance(predicted, time + i * FLIGHT_STEP);
        if (i % 20 === 19 || result) dots.push({ x: predicted.x, y: predicted.y });
        if (result) break;
      }
      var cfg=moons[0], pass=cfg && predicted.moonPass && predicted.moonPass[cfg.id];
      var marker=typeof result==="object" ? result : (pass && MOONS.passKind(pass) ? {kind:MOONS.passKind(pass),id:cfg.id,x:pass.x,y:pass.y} : null);
      return {dots:dots,marker:marker,result:result};
    }

    function updateAimFromDrag() {
      var pullX = probe.x - drag.x, pullY = probe.y - drag.y;
      dragLen = Math.sqrt(pullX * pullX + pullY * pullY);
      angle = clamp((Math.atan2(-pullY, pullX) * 180) / Math.PI, -80, 80);
      powerPct = clamp(dragLen * 0.55, 5, 100);
      updateReadout(false);
    }

    /* ---------- DOM ---------- */
    function updateReadout(force) {
      if (!readoutEl) return;
      var s = t("angleWord") + ": " + Math.round(angle) + "° · " + t("powerWord") + ": " + Math.round(powerPct) + (ctx.lang === "fr" ? " %" : "%");
      if (force || s !== lastReadout) {
        readoutEl.textContent = s;
        lastReadout = s;
      }
    }

    var fieldEl=null;
    function updateField() {
      if(!fieldEl) return;
      var link=fieldEl.querySelector("a");
      link.textContent=stageWords.field+astronomyName(scene.rockId);
      link.href=(CATALOG_PATH[ctx.lang]||CATALOG_PATH.en)+"#"+encodeURIComponent(scene.rockId);
    }

    function buildDom() {
      ctx.dom.innerHTML = "";
      var row = document.createElement("div");
      row.style.display = "flex";
      row.style.gap = "10px";
      row.style.justifyContent = "center";
      row.style.alignItems = "center";
      row.style.flexWrap = "wrap";
      row.style.margin = "6px 0";
      readoutEl = document.createElement("span");
      readoutEl.style.fontWeight = "700";
      row.appendChild(readoutEl);
      var b = launchEl = document.createElement("button");
      b.type = "button";
      b.textContent = t("launchBtn");
      b.addEventListener("click", launch);
      row.appendChild(b);
      if(STAGE_MODE) {
        var stop=document.createElement("button");
        stop.type="button";
        stop.textContent=stageWords.stop;
        stop.addEventListener("click",function(){finishGame(stageWords.voluntary);});
        row.appendChild(stop);
      }
      ctx.dom.appendChild(row);
      if(STAGE_MODE) {
        fieldEl=document.createElement("p");
        fieldEl.style.textAlign="center";
        fieldEl.appendChild(document.createElement("a"));
        ctx.dom.appendChild(fieldEl);
      }
      var hint = document.createElement("p");
      hint.style.textAlign = "center";
      hint.style.margin = "4px 8px";
      hint.textContent = t("aimHint") + " " + t("orbitHint");
      ctx.dom.appendChild(hint);
      windowEl = document.createElement("p");
      windowEl.style.textAlign = "center";
      ctx.dom.appendChild(windowEl);
      previewEl=document.createElement("p");
      previewEl.style.textAlign="center";
      previewEl.setAttribute("aria-live","off");
      ctx.dom.appendChild(previewEl);
      lastFlightEl=document.createElement("p");
      lastFlightEl.style.textAlign="center";
      lastFlightEl.setAttribute("role","status");
      ctx.dom.appendChild(lastFlightEl);
      if(MOONS && Object.keys(CATALOG.records||{}).length) {
        var note=document.createElement("p"), source=document.createElement("a");
        note.style.textAlign="center";
        note.textContent=(STAGE_MODE ? stageWords.physical : words.orbitNote+" "+words.pauseHint)+" ";
        source.href="https://science.nasa.gov/mission/cassini/gravity-assists/";
        source.textContent=words.sourceText;
        note.appendChild(source);
        ctx.dom.appendChild(note);
      }
      updateReadout(true);
    }

    /* ---------- input ---------- */
    ctx.onKey(function (e) {
      if (!alive || !e.down || phase !== "aim") return;
      if (e.key === "action") launch();
      else if (e.key === "up") { angle = clamp(angle + 2, -80, 80); updateReadout(false); }
      else if (e.key === "down") { angle = clamp(angle - 2, -80, 80); updateReadout(false); }
      else if (e.key === "right") { powerPct = clamp(powerPct + 3, 5, 100); updateReadout(false); }
      else if (e.key === "left") { powerPct = clamp(powerPct - 3, 5, 100); updateReadout(false); }
    });
    ctx.onPointer(function (e) {
      if (!alive || phase !== "aim") return;
      if (e.type === "down") {
        var dx = e.x - probe.x, dy = e.y - probe.y;
        if (dx * dx + dy * dy < 90 * 90) {
          dragging = true;
          drag = { x: e.x, y: e.y };
          updateAimFromDrag();
        }
      } else if (e.type === "move" && dragging) {
        drag = { x: e.x, y: e.y };
        updateAimFromDrag();
      } else if (e.type === "up" && dragging) {
        dragging = false;
        if (dragLen > 18) launch();
      }
    });
    ctx.touchButtons([
      { id: "left", label: "◀", key: "left" },
      { id: "right", label: "▶", key: "right" },
      { id: "down", label: "▼", key: "down" },
      { id: "up", label: "▲", key: "up" },
      { id: "action", label: "🚀", key: "action" }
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

    function drawProbe(x, y, dirAngle) {
      g.save();
      g.translate(x, y);
      g.rotate(dirAngle);
      g.fillStyle = "#ffd166";
      g.beginPath();
      g.moveTo(11, 0); g.lineTo(-7, -6); g.lineTo(-4, 0); g.lineTo(-7, 6);
      g.closePath();
      g.fill();
      g.fillStyle = "#ffffff";
      g.beginPath();
      g.arc(2, 0, 3.4, 0, 6.29);
      g.fill();
      g.restore();
    }

    function draw() {
      var grad = g.createLinearGradient(0, 0, 0, H);
      grad.addColorStop(0, "#0b1026");
      grad.addColorStop(1, "#16224e");
      g.fillStyle = grad;
      g.fillRect(0, 0, W, H);
      g.fillStyle = "#ffe9b0";
      for (var i = 0; i < 80; i++) {
        g.globalAlpha = 0.2 + 0.55 * Math.abs(Math.sin(i * 1.9 + (reducedMotion?0:time * 0.5)));
        g.beginPath();
        g.arc((i * 89) % W, (i * 61) % H, 1.4, 0, 6.29);
        g.fill();
      }
      g.globalAlpha = 1;

      /* header */
      g.fillStyle = "#d9deff";
      g.font = "700 16px system-ui, sans-serif";
      g.textAlign = "left";
      g.fillText(STAGE_MODE ? stageWords.sector+" "+(levelIdx+1) :
        t("levelWord")+" "+(levelIdx+1)+" · "+t(lvl().nameKey),18,28);
      for (i = 0; i < maxLaunches(); i++) {
        g.beginPath();
        g.arc(W - 24 - i * 20, 22, 6, 0, 6.29);
        g.fillStyle = i < maxLaunches() - launchesUsed ? "#ffd166" : "rgba(160,170,210,.3)";
        g.fill();
      }

      /* planets */
      var orbitTime = phase === "fly" ? flightStart + flyTime : time;
      lvl().planets.forEach(function (planet, index) {
        var p = Object.assign({}, planet, orbitPosition(planet, index, orbitTime));
        g.beginPath();
        g.arc(planet.x, planet.y, 22 + index * 8, 0, 6.29);
        g.strokeStyle = "rgba(160,190,255,.36)";
        g.lineWidth = 1;
        g.stroke();
        g.beginPath();
        g.arc(p.x, p.y, p.r * 2.1, 0, 6.29);
        g.strokeStyle = "rgba(160,190,255,.16)";
        g.lineWidth = 1.5;
        g.setLineDash([6, 6]);
        g.stroke();
        g.setLineDash([]);
        var pg = g.createRadialGradient(p.x - p.r * 0.35, p.y - p.r * 0.35, p.r * 0.15, p.x, p.y, p.r);
        pg.addColorStop(0, p.color);
        pg.addColorStop(1, p.dark);
        g.beginPath();
        g.arc(p.x, p.y, p.r, 0, 6.29);
        g.fillStyle = pg;
        g.fill();
        g.fillStyle = "#eef1ff";
        g.font = "600 13px system-ui, sans-serif";
        g.textAlign = "center";
        var moon=moons.find(function(m){return m.index===index;});
        g.fillText(p.id ? astronomyName(p.id) : moon ? astronomyName(moon.parent) : t(p.nameKey), p.x, p.y + p.r + 18);
      });

      /* Moon motion, collision and prediction use the same orbit clock. */
      moons.forEach(function(cfg) {
        var m=MOONS.position(cfg,lvl().planets,orbitPosition,orbitTime);
        g.strokeStyle="rgba(177,211,249,.54)";
        g.lineWidth=1;
        g.setLineDash([3,5]);
        g.beginPath();
        g.arc(m.parent.x,m.parent.y,cfg.orbit,0,6.29);
        g.stroke();
        g.setLineDash([]);
        g.strokeStyle="rgba(255,220,165,.46)";
        g.beginPath();
        g.arc(m.x,m.y,cfg.reach,0,6.29);
        g.stroke();
        g.fillStyle="#ffe8b3";
        g.beginPath();
        g.arc(m.x,m.y,cfg.size,0,6.29);
        g.fill();
        g.fillStyle="#fff4da";
        g.textAlign="center";
        g.font="700 14px system-ui, sans-serif";
        g.fillText(astronomyName(cfg.id),m.x,m.y-14);
      });

      if(STAGE_MODE) scene.fragments.forEach(function(bit,index) {
        var p=ENDLESS.rockPosition(bit,orbitTime);
        g.save();
        g.translate(p.x,p.y);
        g.rotate(bit.phase+(reducedMotion?0:orbitTime*0.8));
        g.beginPath();
        for(var k=0;k<7;k++) {
          var a=k*Math.PI*2/7, radius=bit.r*(k%2?0.67:1.05);
          if(k===0) g.moveTo(radius,0); else g.lineTo(Math.cos(a)*radius,Math.sin(a)*radius);
        }
        g.closePath(); g.fillStyle="#cc9d89"; g.strokeStyle="#ffe0be"; g.lineWidth=1.5;
        g.fill(); g.stroke(); g.restore();
        if(index===0) {
          g.fillStyle="#ffe0be"; g.textAlign="center"; g.font="600 13px system-ui,sans-serif";
          g.fillText(astronomyName(bit.id),p.x,p.y-18,170);
        }
      });

      // Bright heads and downward tails distinguish these from the drifting debris.
      (lvl().falls||[]).forEach(function(stream){
        var rock=ENDLESS.falling(stream,orbitTime);
        if(!rock || rock.y<-6 || rock.y>H+rock.r)return;
        var tx=rock.x-rock.dx*.26,ty=rock.y-rock.dy*.26;
        var plume=g.createLinearGradient(tx,ty,rock.x,rock.y);
        plume.addColorStop(0,"rgba(255,95,69,0)");
        plume.addColorStop(1,"#ffc172");
        g.strokeStyle=plume;g.lineWidth=rock.r*.95;g.lineCap="round";
        g.beginPath();g.moveTo(tx,ty);g.lineTo(rock.x,rock.y);g.stroke();g.lineCap="butt";
        var core=g.createRadialGradient(rock.x-4,rock.y-5,2,rock.x,rock.y,rock.r);
        core.addColorStop(0,"#fff5cf");core.addColorStop(0.55,"#ffa06e");core.addColorStop(1,"#a93f41");
        g.fillStyle=core;g.strokeStyle="#ffe3b0";g.lineWidth=1.5;
        g.beginPath();g.arc(rock.x,rock.y,rock.r,0,Math.PI*2);g.fill();g.stroke();
        if(rock.y>36) {
          g.font="600 12px system-ui,sans-serif";g.textAlign="center";g.fillStyle="#ffe3b0";
          g.fillText(fallWords.label,rock.x,rock.y+rock.r+15,150);
        }
      });

      /* target ring */
      var tg = lvl().target;
      var pulse = reducedMotion ? 1 : 1 + Math.sin(time * 3) * 0.08;
      g.beginPath();
      g.arc(tg.x, tg.y, tg.r * pulse, 0, 6.29);
      g.strokeStyle = "#ffd166";
      g.lineWidth = 4;
      g.stroke();
      g.beginPath();
      g.arc(tg.x, tg.y, tg.r * 0.55, 0, 6.29);
      g.fillStyle = "rgba(255,209,102,.18)";
      g.fill();
      g.fillStyle = "#ffd98a";
      g.font = "600 12px system-ui, sans-serif";
      g.textAlign = "center";
      g.fillText(t("targetWord"), tg.x, tg.y - tg.r - 10);

      /* launch pad */
      rr(PAD.x - 28, PAD.y + 12, 56, 9, 4);
      g.fillStyle = "#8fa3e8";
      g.fill();
      g.fillStyle = "#5a6db3";
      g.fillRect(PAD.x - 20, PAD.y + 21, 6, 12);
      g.fillRect(PAD.x + 14, PAD.y + 21, 6, 12);

      /* trail */
      if (trail.length > 1) {
        g.beginPath();
        g.moveTo(trail[0].x, trail[0].y);
        for (i = 1; i < trail.length; i++) g.lineTo(trail[i].x, trail[i].y);
        g.strokeStyle = "rgba(255,233,176,.55)";
        g.lineWidth = 2;
        g.stroke();
      }

      /* aim preview + elastic */
      if (phase === "aim") {
        if (dragging) {
          g.beginPath();
          g.moveTo(probe.x, probe.y);
          g.lineTo(drag.x, drag.y);
          g.strokeStyle = "rgba(255,107,129,.8)";
          g.lineWidth = 2.5;
          g.stroke();
          g.beginPath();
          g.arc(drag.x, drag.y, 6, 0, 6.29);
          g.fillStyle = "#ff6b81";
          g.fill();
        }
        var previewData=previewDots(), dots=previewData.dots, marker=previewData.marker;
        var preview=moons.length ? words.moon+": "+astronomyName(moons[0].id)+". "+(marker ? formatEffect(marker.kind,marker.id,"forecast") : words.moonAim) : "";
        if(STAGE_MODE && !marker && previewData.result) {
          preview=words.forecast.replace("{effect}",t(previewData.result));
        }
        if (preview!==lastPreview) { previewEl.textContent=preview; lastPreview=preview; }
        dots.forEach(function (d, di) {
          g.globalAlpha = 0.85 - (di / Math.max(1, dots.length)) * 0.55;
          g.beginPath();
          g.arc(d.x, d.y, 3, 0, 6.29);
          g.fillStyle = "#ffffff";
          g.fill();
        });
        g.globalAlpha = 1;
        if(marker) {
          var crash=["moonCrash","planet","rocks","meteor"].includes(marker.kind);
          g.beginPath();
          g.arc(marker.x,marker.y,11,0,6.29);
          g.strokeStyle=crash?"#ff8797":"#ffe8b3";
          g.lineWidth=2;
          g.stroke();
          g.fillStyle="#fff4da";
          g.font="700 13px system-ui, sans-serif";
          g.textAlign="center";
          g.fillText(crash?"×":marker.kind==="moonGain"?"+":marker.kind==="moonLoss"?"−":"↪",marker.x,marker.y+5);
        }
        drawProbe(probe.x, probe.y, (-angle * Math.PI) / 180);
      } else if (phase === "fly") {
        drawProbe(probe.x, probe.y, Math.atan2(probe.vy, probe.vx));
      } else {
        drawProbe(probe.x, probe.y, phase === "banner" ? -0.4 : 0);
      }

      /* banner */
      if (phase === "banner") {
        rr(W / 2 - 230, H / 2 - 42, 460, 84, 16);
        g.fillStyle = "rgba(13,18,44,.88)";
        g.fill();
        g.strokeStyle = "#ffd166";
        g.lineWidth = 2;
        g.stroke();
        g.fillStyle = "#ffe9b0";
        g.font = "700 24px system-ui, sans-serif";
        g.textAlign = "center";
        g.fillText(bannerText, W / 2, H / 2 + 8, 435);
      }
    }

    ctx.loop(function (dt) {
      if (!alive) return;
      time += dt;
      if (phase === "aim") {
        aimTime += dt;
        if (aimTime >= FINAL_WINDOW) banner(t("missedWindow"), 1.5,
          STAGE_MODE ? function(){finishGame(t("missedWindow"));} : nextLevelOrEnd);
      }
      launchEl.disabled = phase !== "aim";
      if(phase!=="aim" && lastPreview) { previewEl.textContent=""; lastPreview=""; }
      var late = aimTime >= FIRST_WINDOW;
      var remaining = Math.max(0, Math.ceil((late ? FINAL_WINDOW : FIRST_WINDOW) - aimTime));
      var windowStatus = phase === "aim" ? t(late ? "lastWindow" : "windowOpen") + " " + remaining + " " + t("seconds") : "";
      if (windowEl.textContent !== windowStatus) windowEl.textContent = windowStatus;
      if (phase === "aim" && !dragging) {
        var changed = false;
        if (ctx.keys.up) { angle = clamp(angle + 45 * dt, -80, 80); changed = true; }
        if (ctx.keys.down) { angle = clamp(angle - 45 * dt, -80, 80); changed = true; }
        if (ctx.keys.right) { powerPct = clamp(powerPct + 60 * dt, 5, 100); changed = true; }
        if (ctx.keys.left) { powerPct = clamp(powerPct - 60 * dt, 5, 100); changed = true; }
        if (changed) updateReadout(false);
      } else if (phase === "fly") {
        stepFly(dt);
      } else if (phase === "banner") {
        bannerTimer -= dt;
        if (bannerTimer <= 0) {
          var next = afterBanner;
          afterBanner = null;
          if (next) next();
        }
      }
      draw();
    });

    return {
      start: function () {
        levelIdx = 0; scene=null; clearedCount=0;
        cleared = [false, false, false];
        ended = false;
        ctx.setScore(0);
        buildDom();
        setupLevel();
      },
      destroy: function () { alive = false; }
    };
  }
};
if(STAGE_MODE) Object.keys(STAGE_WORDS).forEach(function(lang) {
  var w=STAGE_WORDS[lang];
  if(FALL_MODE) w.desc+=" "+FALL_WORDS[lang].desc;
  var rule=window.CE_GAME.rules[lang];
  window.CE_GAME.rules[lang]=rule.slice(0,rule.lastIndexOf("<p>"))+"<p>"+w.desc+" "+w.physical+"</p>";
});
})();
