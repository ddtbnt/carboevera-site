/* Small deterministic rules, shared by Primeval Drop and its regression tests. */
(function(root) {
  "use strict";
  function clamp(x, lo, hi) { return Math.max(lo, Math.min(hi, x)); }
  function makeGate(y, last, w, rng) {
    var diff = clamp((y - 235) / 15900, 0, 1);
    // Keep consecutive openings within a modest sideways move, even when boosting.
    var gap = Math.round(248 - 126 * diff + (rng() - 0.5) * 20);
    var center = clamp(last + (rng() - 0.5) * 136, gap / 2 + 20, w - gap / 2 - 20);
    return { y: y, h: 21 + rng() * 7, lo: center - gap / 2, hi: center + gap / 2,
      center: center, next: y + 200 + rng() * 55, shard: diff > 0.6 && rng() < 0.55 };
  }
  function loot(roll) { return roll < 0.025 ? "water" : roll < 0.0475 ? "boost" : roll < 0.07 ? "brake" : null; }
  function remainingAfterSkim(water) { return water > 0 ? Math.max(Math.min(water, 1), water * 0.5) : 0; }
  function speed(base, effect) { return effect === "boost" ? base * 1.28 : effect === "brake" ? base * 0.60 : base; }
  function overlaps(x, radius, pieces) {
    return pieces.some(function(p) { return x + radius > p.x && x - radius < p.x + p.w; });
  }
  function random(seed) {
    return function() {
      seed = (seed + 0x6d2b79f5) | 0;
      var x = Math.imul(seed ^ seed >>> 15, seed | 1);
      x ^= x + Math.imul(x ^ x >>> 7, x | 61);
      return ((x ^ x >>> 14) >>> 0) / 4294967296;
    };
  }
  function hazardKind(roll, depth) {
    if (roll < 0.23) return "sun";
    if (roll < 0.65) return "meteor"; // catalog comets; 42% of regular flybys
    return roll < 0.89 || depth < 28 ? "rock" : "hole";
  }
  function cometSpeed(roll, diff) { return 278 + roll*82 + diff*56; }
  function asteroidRadius(roll, diff) { return 24 + roll*8 + diff*5; }
  function asteroidSpeed(roll,diff) { return 106 + roll*43 + diff*49; }
  function makeBurst(x,y,dir,rng) {
    return Array.from({length:18}, function(_, i) {
      var a=-0.80 + (i+rng()*0.68)*1.60/18;
      var v=238+rng()*144;
      return {x:x+Math.cos(a)*14*dir,y:y+Math.sin(a)*14,dir:dir,
        vx:Math.cos(a)*v*dir,vy:Math.sin(a)*v,r:4+rng()*4.5};
    });
  }
  function shardOnScreen(f,age,w) {
    if(age<0||age>=2.15)return false;
    var x=f.x+f.vx*age;
    // Preserve the opposite flank, including clearance for the biggest droplet.
    return f.dir===1 ? x+f.r < w*0.68 : x-f.r > w*0.32;
  }
  function swept(ax,ay,bx,by,r) {
    var dx=bx-ax,dy=by-ay,den=dx*dx+dy*dy;
    var t=den>0?clamp(-(ax*dx+ay*dy)/den,0,1):0;
    var x=ax+dx*t,y=ay+dy*t;
    return x*x+y*y<r*r;
  }
  var api = {hazardKind:hazardKind, cometSpeed:cometSpeed, asteroidRadius:asteroidRadius, asteroidSpeed:asteroidSpeed, makeBurst:makeBurst, shardOnScreen:shardOnScreen, swept:swept,
    burstDelay:0.52, shardLife:2.15, makeGate: makeGate, loot: loot, slotSpacing: 28, remainingAfterSkim: remainingAfterSkim,
    speed: speed, overlaps: overlaps, effectDuration: 4, random: random};
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.CEPrimevalRules = api;
})(typeof globalThis === "object" ? globalThis : this);
