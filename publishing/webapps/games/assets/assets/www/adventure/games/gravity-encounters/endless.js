/* Procedural flight sectors. Catalog identities are real; placements, paths and fragments are fictional. */
(function(root) {
"use strict";
var PALETTE = {
  mercury:["#bfc4d5","#655e66",26,1.55e6], venus:["#ffd39b","#b97143",30,2.35e6],
  earth:["#74d7f5","#266d9c",30,2.45e6], mars:["#f0a087","#893d3c",27,1.75e6],
  jupiter:["#ffceab","#955c6c",39,2.75e6], saturn:["#fce0a4","#847148",37,2.6e6],
  uranus:["#a0e8e4","#33879c",31,2.15e6], neptune:["#839cff","#4053a3",32,2.2e6]
};
var PAD_Y = 250;
function rng(seed) {
  return function() {
    seed=(Math.imul(1664525,seed)+1013904223)>>>0;
    return seed/4294967296;
  };
}
function attempts(n) { return n < 3 ? 5 : n < 7 ? 4 : 3; }
function pick(rng,list) { return list[Math.floor(rng()*list.length)]; }
function between(rng,a,b) { return a+(b-a)*rng(); }
function make(rng,n,pool,previous) {
  var count=n<4?2:3, ids=Object.keys(PALETTE).filter(function(id){return pool.records[id];});
  var moons=pool.endless.moons;
  var rocks=pool.endless.rocks.filter(function(id){return id!==previous;});
  var near=pick(rng,moons), planets=[];
  var target={x: between(rng,708,750), y:between(rng,105,395), r:Math.max(18,29-1.4*n)};
  var lane=function(x){return PAD_Y+(target.y-PAD_Y)*(x-72)/(target.x-72);};
  var side=rng()<0.5?-1:1;
  for(var i=0;i<count;i++) {
    var id=i===0?pool.records[near].parentId:pick(rng,ids);
    ids=ids.filter(function(candidate){return id!==candidate;});
    var style=PALETTE[id], x=between(rng,245+i*155,295+i*155);
    var y=Math.max(96,Math.min(404,lane(x)+(side*(i%2?-1:1))*between(rng,40,130)));
    planets.push({id:id,x:x,y:y,r:style[2],mu:style[3],color:style[0],dark:style[1],phase:between(rng,0,Math.PI*2)});
  }
  var moon={id:near,parent:planets[0].id,index:0,orbit:between(rng,62,75),omega:between(rng,0.65,1.05),
    phase:between(rng,0,Math.PI*2),size:8,reach:52,mu:270000};
  var id=pick(rng,rocks.length?rocks:pool.endless.rocks), fragments=[];
  var x0=between(rng,328,535), y0=lane(x0)+between(rng,-24,24), phase=between(rng,0,Math.PI*2);
  for(i=0;i<Math.min(5,2+Math.floor(n/2));i++) {
    fragments.push({id:id,x:x0+i*23,y:y0+(i%2?11:-11)*i,r:between(rng,9,14),
      phase:phase+i*0.64,omega:between(rng,0.68,1.12),ax:between(rng,17,40),ay:between(rng,62,94)});
  }
  return {planets:planets,moons:[moon],target:target,fragments:fragments,rockId:id};
}
function rockPosition(bit,at) {
  var phase=bit.phase+at*bit.omega;
  return {x:bit.x+Math.cos(phase)*bit.ax,y:bit.y+Math.sin(phase)*bit.ay};
}
function hitRock(scene,x,y,at) {
  for(var i=0;i<scene.fragments.length;i++) {
    var bit=scene.fragments[i], p=rockPosition(bit,at);
    if(Math.hypot(x-p.x,y-p.y)<bit.r+5) return bit;
  }
  return null;
}
// A stream chooses a fresh entry position and slant on each pass. Time, not the
// renderer or a launch, determines the rock's position, so predictions agree.
function fallStreams(rng,n,pool) {
  var ids=pool.endless.rocks.filter(function(id){return pool.records[id] && pool.records[id].type==="asteroid";});
  if(!ids.length)return [];
  return Array.from({length:n<2?2:3},function(_,i) {
    return {id:pick(rng,ids), seed:Math.floor(rng()*0x7fffffff),
      start:between(rng,0.35,1.12)+i*1.1, period:between(rng,4.35,5.6),
      speed:between(rng,185,238)+Math.min(n*2.2,42), size:between(rng,13,18)+Math.min(n*0.3,4)};
  });
}
function mix(seed,cycle) {
  var x=(seed+Math.imul(cycle+1,0x9e3779b9))|0;
  x=Math.imul(x^(x>>>16),0x21f0aaad);
  x=Math.imul(x^(x>>>15),0x735a2d97);
  return ((x^(x>>>15))>>>0)/4294967296;
}
function falling(stream,at) {
  var elapsed=at-stream.start;
  if(elapsed<0)return null;
  var cycle=Math.floor(elapsed/stream.period), dt=elapsed-cycle*stream.period;
  var y=-32+stream.speed*dt;
  if(y>535)return null;
  var r=stream.size, drift=38*(mix(stream.seed^0x624faac,cycle)-0.5);
  return {id:stream.id,x:218+332*mix(stream.seed,cycle)+drift*dt,y:y,r:r,dx:drift,dy:stream.speed,cycle:cycle};
}
function hitFall(scene,x,y,at) {
  var streams=scene.falls||[];
  for(var i=0;i<streams.length;i++){
    var p=falling(streams[i],at);
    if(!p)continue;
    var dx=x-p.x,dy=y-p.y,r=p.r+5;
    if(dx*dx+dy*dy<r*r)return p;
  }
  return null;
}
function select(rng,n,pool,last,canClear,withFalls) {
  for(var i=0;i<18;i++) {
    var scene=make(rng,n,pool,last&&last.rockId);
    if(withFalls)scene.falls=fallStreams(rng,n,pool);
    if(canClear(scene)) return scene;
  }
  // The random search is bounded. Softening only the hazards retains the new map if possible.
  scene.fragments=scene.fragments.slice(0,2);
  scene.planets=scene.planets.slice(0,2);
  scene.target.r=30;
  if(canClear(scene)) return scene;
  var safe=make(rng,0,pool,last&&last.rockId);
  // Keep the title, moon and debris, but clear the whole direct corridor.
  safe.target.y=250; safe.target.r=30;
  if(withFalls) {
    safe.falls=fallStreams(rng,0,pool).slice(0,1);
    if(safe.falls.length)safe.falls[0].start=7.75;
  }
  safe.planets=safe.planets.map(function(p,i){return Object.assign({},p,{y:i?407:94});});
  safe.fragments=safe.fragments.map(function(bit){return Object.assign({},bit,{y:380,ay:35});});
  return canClear(safe)?safe:(last||safe);
}
root.CEGravityEndless={make:make,select:select,rockPosition:rockPosition,hitRock:hitRock,attempts:attempts,rng:rng,falling:falling,hitFall:hitFall};
})(typeof window!=="undefined"?window:globalThis);
