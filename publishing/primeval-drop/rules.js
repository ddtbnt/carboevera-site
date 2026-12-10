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
  var api = {makeGate: makeGate, loot: loot, slotSpacing: 28, remainingAfterSkim: remainingAfterSkim,
    speed: speed, overlaps: overlaps, effectDuration: 4, random: random};
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.CEPrimevalRules = api;
})(typeof globalThis === "object" ? globalThis : this);
