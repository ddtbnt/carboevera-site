const assert = require('node:assert/strict');
const test = require('node:test');
const fs = require('node:fs');
const vm = require('node:vm');
const logic = require('../publishing/primeval-drop/rules.js');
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
        },
        state: function() { return {d:d, water:water, rows:rows, drops:drops, effect:effect,
          elapsed:elapsed, effectUntil:effectUntil, state:state, hazards:hazards}; },
        advance: update, cross: crossRows, spawn: spawnHazard
      };
`;
function harness(lang='en') {
  const entry={name:{en:'Test Object', vi:'Thiên thể thử', fr:'Objet test'}};
  const window={ CEPrimevalRules: logic, CEPrimevalCatalog:{pools:{sun:[entry],meteor:[entry],rock:[entry],hole:[entry]}} };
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
