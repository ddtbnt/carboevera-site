const assert = require('node:assert/strict');
const test = require('node:test');
const fs = require('node:fs');
const vm = require('node:vm');
const logic = require('../publishing/primeval-drop/rules.js');
const orbits = require('../publishing/primeval-drop/orbits.js');
const game = fs.readFileSync(require.resolve('../publishing/primeval-drop/primeval-drop.js'), 'utf8');

test('continuous terrain never overlaps; even late gates leave a reachable overlap for full-size drops', () => {
  let shards = 0;
  for (let seed = 1; seed <= 128; seed++) {
    const rng = logic.random(seed);
    let y = 235, x = 400, prev = null;
    for (let i = 0; i < 130; i++) {
      const row = logic.makeGate(y, x, 800, rng);
      assert.ok(row.hi - row.lo >= 112);
      assert.ok(row.next - y >= 200);
      if (prev) {
        assert.ok(row.y > prev.y + prev.h);
        assert.ok(Math.min(row.hi, prev.hi) - Math.max(row.lo, prev.lo) > 32);
      }
      if (row.shard) shards++;
      y = row.next; x = row.center; prev = row;
    }
  }
  assert.ok(shards > 0);
});

test('water appears on [0, 0.025), not 2.5 percent restoration or a frame-based chance', () => {
  assert.equal(logic.loot(0), 'water');
  assert.equal(logic.loot(0.024999999), 'water');
  assert.equal(logic.loot(0.025), 'boost');
  assert.equal(logic.loot(0.0475), 'brake');
  assert.equal(logic.loot(0.07), null);
  assert.equal(Array.from({length:4000}, (_,i)=>i/4000).filter(x=>logic.loot(x)==='water').length, 100);
  assert.equal(logic.slotSpacing, 28);
});

const probe = `
      ctx.qa = {
        set: function(next) {
          if (next.d) d = next.d;
          if (next.water !== undefined) water = next.water;
          if (next.rows) rows = next.rows;
          if (next.drops) drops = next.drops;
          if (next.ledges) ledges = next.ledges;
          if (next.special) special = next.special;
          if (next.elapsed !== undefined) elapsed = next.elapsed;
        },
        state: function() { return {d:d, water:water, rows:rows, drops:drops, effect:effect,
          elapsed:elapsed, special:special, effectUntil:effectUntil, state:state, hazards:hazards}; },
        advance: update, cross: crossRows, spawn: spawnHazard, spawnSpecial: spawnSpecial, updateSpecial: updateSpecial
      };
`;
function harness(lang='en') {
  const entry={name:{en:'Test Object', vi:'Thiên thể thử', fr:'Objet test'}};
  const system={planet:{id:'jupiter',name:{en:'Jupiter'}},moons:[{id:'jupiter-io',name:{en:'Io'}},{id:'jupiter-europa',name:{en:'Europa'}}]};
  const window={ CEPrimevalRules: logic, CEPrimevalOrbits:orbits,
    CEPrimevalCatalog:{systems:[system,system],pools:{sun:[entry],meteor:[entry],rock:[entry],hole:[entry]}} };
  vm.runInNewContext(game.replace('      ctx.onPointer(function (e) {', probe + '      ctx.onPointer(function (e) {'), {window});
  const g=()=>{};
  const stats={end:[], score:null, level:null};
  const ctx={lang,W:800,H:500,keys:{},rng:logic.random(73),dom:{},
    t:k=>window.CE_GAME.strings[lang][k],sound:g,onPointer:g,
    setScore:x=>stats.score=x,setLevel:x=>stats.level=x,end:(s,o)=>stats.end.push([s,o]),touchButtons:g,loop:g};
  const run=window.CE_GAME.create(ctx);run.start();
  return {qa:ctx.qa, run, stats};
}

test('fixed rewards are collected once, can refill near empty, and expire or replace speed effects', () => {
  const {qa,run}=harness();
  const c=(kind, x=400, y=70, value=5)=>({kind,x,y,r:13,value});
  qa.set({water:1, drops:[c('water',200,75),c('water')]});
  qa.advance(0.01);
  assert.ok(qa.state().water>5.9 && qa.state().water<=6);
  assert.equal(qa.state().drops.length,1);
  for(let i=0;i<20;i++)qa.advance(.01);
  assert.equal(qa.state().drops[0].x,200);
  assert.equal(qa.state().drops[0].y,75);
  qa.set({drops:[c('brake',400,qa.state().d.y)]});qa.advance(.01);
  assert.equal(qa.state().effect,'brake');
  assert.ok(Math.abs(qa.state().effectUntil-qa.state().elapsed-4)<1e-10);
  assert.ok(logic.speed(100,'brake') < 100 && logic.speed(100,'boost') > 100);
  qa.set({drops:[c('boost',400,qa.state().d.y)]});qa.advance(.01);
  assert.equal(qa.state().effect,'boost');
  for(let i=0;i<401;i++)qa.advance(.01);
  assert.equal(qa.state().effect,null);
  run.start();assert.equal(qa.state().effect,null);assert.equal(qa.state().water,100);
});

test('clean gate is free, a ledge halves water only once and never stalls or kills a wet drop', () => {
  const {qa}=harness();
  const row=()=>({y:110, h:24, pieces:[{x:0,w:350},{x:450,w:350}]});
  function cross(x, water) {
    const d={x,y:112,vx:0,vy:180,r:16};
    qa.set({d,water,rows:[row()]});
    qa.cross(x,85,16);
    return d;
  }
  cross(400,80);assert.equal(qa.state().water,80);
  const d=cross(100,80);assert.equal(qa.state().water,40);
  assert.equal(d.y,112);assert.equal(d.vy,180);
  qa.cross(100,85,16);assert.equal(qa.state().water,40);
  cross(100,1.5);assert.equal(qa.state().water,1);
  cross(100,.3);assert.equal(qa.state().water,.3);
});

test('reuses localized catalog labels and never displays 0% for a live positive droplet', () => {
  const {qa,stats}=harness('vi');
  qa.spawn();assert.equal(qa.state().hazards[0].name,'Thiên thể thử');
  qa.set({water:.3,rows:[],ledges:[],drops:[]});qa.advance(.01);
  assert.match(stats.level,/Nước còn: 1%/);
  qa.set({water:0});for(let i=0;i<110;i++)qa.advance(.01);
  assert.equal(stats.end.length,1);
  assert.match(stats.end[0][1].cause.title,/Bốc hơi/);
});

test('asteroid speed increases; 18 fast fragments leave the opposite flank safe', () => {
  assert.ok(logic.asteroidSpeed(0,0) > 60);
  assert.ok(logic.asteroidSpeed(0.999,1) > 140);
  for(const dir of [1,-1]){
    const x=dir===1?130:670;
    const rays=logic.makeBurst(x,300,dir,logic.random(21));
    assert.equal(rays.length,18);
    assert.ok(rays.every(r=>Math.hypot(r.vx,r.vy)>=238));
    for (const r of rays) for(let t=0;t<2.2;t+=.01) if(logic.shardOnScreen(r,t,800)) {
      const distance=dir===1?740-r.x-r.vx*t:r.x+r.vx*t-60;
      assert.ok(distance>=16+r.r);
    }
  }
  assert.ok(logic.swept(-40,0,40,0,8));
  assert.equal(logic.swept(-40,20,40,20,8),false);
});

test('nova and planet events alternate; orbiting bodies move and hits do not stack', () => {
  const {qa,run}=harness();
  qa.spawnSpecial();
  assert.equal(qa.state().special.kind,'nova');
  assert.equal(qa.state().special.fragments.length,18);
  qa.spawnSpecial();
  const system=qa.state().special;
  assert.equal(system.kind,'orbits');
  const first=orbits.sample(system,0), later=orbits.sample(system,.4);
  assert.equal(first.length,3);
  assert.equal(first[0].planet,true);
  assert.notEqual(first[1].x,later[1].x);
  assert.ok(later.every(b=>Math.abs(b.x-system.x)+b.r<=110.01));
  assert.ok(first.slice(1).every(b=>b.r<first[0].r));
  qa.set({d:{x:first[0].x,y:first[0].y,r:16},water:80});
  qa.updateSpecial(.01,first[0].x,first[0].y);assert.equal(qa.state().water,67);
  qa.updateSpecial(.01,first[0].x,first[0].y);assert.equal(qa.state().water,67);
  run.start();assert.equal(qa.state().special,null);
});

test('a passing nova fragment has one nonterminal hit, and expires', () => {
  const {qa}=harness();
  const t=logic.burstDelay + .1;
  qa.set({elapsed:t, water:6, d:{x:117,y:110,r:16},
    special:{kind:'nova',x:90,y:110,born:0,hit:false,fragments:[{x:90,y:110,vx:270,vy:0,dir:1,r:6}]}});
  qa.updateSpecial(.01,117,110);assert.equal(qa.state().water,1);
  qa.updateSpecial(.01,117,110);assert.equal(qa.state().water,1);
  qa.set({elapsed:4});qa.updateSpecial(.01,117,110);assert.equal(qa.state().special,null);
});

test('four moons stay outside their planet and leave the far flank clear', () => {
  for(const planet of ['jupiter','saturn','uranus','neptune'])for(const dir of [1,-1]){
    const s={x:dir===1?130:670,y:240,dir,phase:1.6,planet:{id:planet,name:planet},
      moons:[1,2,3,4].map(id=>({id,name:String(id)}))};
    for(let t=0;t<12;t+=.025){
      const [p,...moons]=orbits.sample(s,t);
      assert.equal(p.ring,planet==='saturn');
      for (const m of moons){
        assert.ok(Math.hypot(m.x-p.x,m.y-p.y)>m.r+p.r);
        assert.ok(dir===1?m.x+m.r+16<400:m.x-m.r-16>400);
      }
    }
  }
});

test('frequent comets gain speed, asteroids grow, and black holes keep the same share', () => {
  const counts = {};
  for (let i=0; i<100; i++) {
    const type = logic.hazardKind(i/100, 80);
    counts[type] = (counts[type] || 0) + 1;
  }
  assert.equal(counts.meteor, 42);
  assert.equal(counts.hole, 11);
  assert.equal(logic.hazardKind(.95, 26), 'rock');
  for (const diff of [0, .5, 1]) {
    for (const roll of [0, .5, .999]) {
      assert.ok(logic.cometSpeed(roll,diff) >= (190 + roll*90 + diff*80)*1.15);
      assert.ok(logic.asteroidRadius(roll,diff) > 16 + roll*6);
      assert.ok(logic.asteroidRadius(roll,diff) < 38);
    }
  }
});

test('a fast comet crossing between frames is detected and removed after one hit', () => {
  const {qa}=harness();
  qa.set({d:{x:400,y:145,vx:0,vy:0,r:16},water:82});
  const state=qa.state();
  state.hazards.push({kind:'meteor',x:355,y:123,vx:1800,vy:880,r:13});
  qa.advance(.05);
  assert.equal(qa.state().hazards.length, 0);
  assert.ok(qa.state().water < 72 && qa.state().water > 71);
  qa.advance(.05);
  assert.ok(qa.state().water > 71);
});
