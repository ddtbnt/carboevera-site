/* Orbit/flight model for Gravity Slingshot only. Distances and speeds are game units. */
(function (root) {
"use strict";
var GROUPS = {
  1: [{ id: "jupiter-europa", parent: "jupiter", index: 1, orbit: 68, omega: 0.95, phase: -1.6, size: 9, reach: 57, mu: 280000 }],
  2: [{ id: "saturn-titan", parent: "saturn", index: 1, orbit: 66, omega: 0.83, phase: 1.15, size: 10, reach: 58, mu: 340000 }]
};
function encounters(level, catalog) {
  var records=(catalog && catalog.records)||{};
  return (GROUPS[level]||[]).filter(function (cfg) {
    var moon=records[cfg.id], parent=records[cfg.parent];
    return moon && moon.type==="moon" && moon.parentId===cfg.parent && parent && parent.type==="planet";
  });
}
function position(cfg, planets, orbitPosition, at) {
  var parent=orbitPosition(planets[cfg.index],cfg.index,at);
  var theta=cfg.phase+cfg.omega*at;
  return { x:parent.x+cfg.orbit*Math.cos(theta), y:parent.y+cfg.orbit*Math.sin(theta), parent:parent };
}
function sample(cfg, planets, orbitPosition, x, y, at) {
  var p=position(cfg,planets,orbitPosition,at);
  var dx=p.x-x,dy=p.y-y, gap=Math.hypot(dx,dy);
  var d2=dx*dx+dy*dy+100;
  var taper=Math.max(0,1-d2/(cfg.reach*cfg.reach+100));
  var factor=cfg.mu*taper*taper/(d2*Math.sqrt(d2));
  return { id:cfg.id, x:p.x, y:p.y, gap:gap, fx:dx*factor, fy:dy*factor };
}
function updatePass(probe,samples,step) {
  var oldV=Math.hypot(probe.vx,probe.vy)||1;
  var memory=probe.moonPass||(probe.moonPass={});
  samples.forEach(function (s) {
    var active=s.fx!==0||s.fy!==0, pass=memory[s.id];
    if(!active && !pass) return;
    if(!pass) pass=memory[s.id]={ min:Infinity, dSpeed:0, entered:false, complete:false };
    if(active && !pass.complete) {
      pass.entered=true;
      if(s.gap<pass.min) { pass.min=s.gap; pass.x=probe.x; pass.y=probe.y; }
      pass.dSpeed+=(probe.vx*s.fx+probe.vy*s.fy)*step/oldV;
    } else if(!active && pass.entered) pass.complete=true;
  });
}
function passKind(pass) {
  if(!pass || !pass.entered || !pass.complete) return "";
  return pass.dSpeed>=5 ? "moonGain" : pass.dSpeed<=-5 ? "moonLoss" : "moonBend";
}
root.CEGravityEncounters={ encounters:encounters, position:position, sample:sample, updatePass:updatePass, passKind:passKind };
})(typeof window!=="undefined"?window:globalThis);
