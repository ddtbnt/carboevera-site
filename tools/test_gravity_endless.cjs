/* Shipped scripts and collision model, exposed only inside the test VM. */
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const test=require('node:test');
const path=require('node:path');
const root=path.join(__dirname,'..');
const src=path.join(root,'publishing/gravity-encounters/');
const vmBoot=(search='?mode=endless&seed=1', seed=1)=>{
  const pool=JSON.parse(fs.readFileSync(path.join(root,'publishing/astronomy-catalog.v1.json')));
  const scope={URLSearchParams,Math,Object,window:{location:{search},CEGravityCatalog:pool}};
  pool.endless={moons:Object.keys(pool.records).filter(k=>pool.records[k].type==='moon'),
    rocks:['rubin-2025-mn45','comet-3i-atlas']};
  // Use the production generated pool in the full build; this fixture uses a subset of its record IDs.
  for(const file of ['moon-model.js','endless.js']) vm.runInNewContext(fs.readFileSync(src+file,'utf8'),scope);
  const game=fs.readFileSync(src+'gravity-slingshot.js','utf8');
  vm.runInNewContext(game.replace('return {\n      start: function () {','return { model: {trial, canClear, advance},\n      start: function () {'),scope);
  const ctx={W:800,H:500,lang:'vi',seed,onKey(){},onPointer(){},touchButtons(){},loop(){}};
  return {game:scope.window.CE_GAME, m:scope.window.CE_GAME.create(ctx).model, e:scope.window.CEGravityEndless, pool};
};

test('plain page uses Endless; old challenge, daily and explicit Classic still use three levels',()=>{
  assert.equal(vmBoot('').game.recordMode,'endless');
  assert.equal(vmBoot('?mode=classic').game.recordMode,'');
  assert.equal(vmBoot('?challenge=1000').game.recordMode,'');
  assert.equal(vmBoot('?daily=1').game.recordMode,'');
  assert.equal(vmBoot('?mode=endless&challenge=1000&seed=7').game.recordMode,'endless');
});

test('a fixed run seed replays; no stage cap; fresh layouts stay solvable',()=>{
  const {e,m,pool}=vmBoot(), a=e.rng(23), b=e.rng(23);
  let prior=null, replay=null;
  const layouts=new Set();
  for(let stage=0;stage<24;stage++) {
    let s=e.select(a,stage,pool,prior,m.canClear);
    let r=e.select(b,stage,pool,replay,m.canClear);
    assert.deepEqual(s,r);
    assert.notEqual(s.rockId,prior?.rockId);
    assert.equal(pool.records[s.moons[0].id].parentId,s.planets[0].id);
    layouts.add(s.target.y);
    assert.ok(m.canClear(s),`stage ${stage+1}`);
    prior=s; replay=r;
  }
  assert.equal(layouts.size,24);
  assert.equal(e.attempts(0),5);
  assert.equal(e.attempts(8),3);
  assert.equal(e.attempts(400),3);
});

test('visible moving debris can turn a previously winning launch into a miss',()=>{
  const {e,m,pool}=vmBoot(), rng=e.rng(19);
  let rocksHit=0, flips=0, samples=0;
  for(let n=0;n<12;n++) {
    const s=e.select(rng,n,pool,null,m.canClear), unblocked={...s,fragments:[]};
    for(const t of [1.25,4.25]) for(let a=-22;a<=22;a+=4) {
      const check=m.trial(s,t,a,73);
      samples++;
      if(check?.kind!=='rocks')continue;
      rocksHit++;
      assert.equal(check.id,s.rockId);
      if(m.trial(unblocked,t,a,73)==='levelClear')flips++;
    }
  }
  assert.ok(rocksHit>0 && flips>0,{rocksHit,flips});
  console.log({samples,rocksHit,flips});
});

test('new flight rules add randomized downward motion without changing old share links',()=>{
  assert.equal(vmBoot('').game.ruleSet,'2');
  assert.equal(vmBoot('?mode=classic').game.ruleSet,'');
  assert.equal(vmBoot('?mode=endless&challenge=1000&seed=7').game.ruleSet,'');
  assert.equal(vmBoot('?mode=endless&challenge=1000&seed=7&rules=2').game.ruleSet,'2');
  const {e,m,pool}=vmBoot();
  const scene=e.select(e.rng(108),1,pool,null,m.canClear,true), stream=scene.falls[0];
  assert.ok(stream);
  assert.equal(pool.records[stream.id].type,'asteroid');
  assert.equal(e.falling(stream,stream.start-.1),null);
  const a=e.falling(stream,stream.start+.3), b=e.falling(stream,stream.start+1.1);
  assert.ok(b.y>a.y);
  assert.notEqual(e.falling(stream,stream.start+stream.period+.3).x,a.x);
  assert.equal(e.hitFall(scene,b.x,b.y,stream.start+1.1).id,stream.id);
  assert.equal(e.hitFall(scene,72,250,stream.start+1.1),null);
});

test('falling hazards block otherwise successful flights; alternate windows remain',()=>{
  const {e,m,pool}=vmBoot(), rng=e.rng(2718);
  let last=null, impacts=0, blocked=0;
  for(let n=0;n<8;n++){
    const s=e.select(rng,n,pool,last,m.canClear,true), noFalls={...s,falls:[]};
    assert.ok(m.canClear(s));
    assert.ok(s.falls.length>=1);
    for(const at of [1.25,2.75,4.25,6.25]) for(let a=-22;a<=22;a+=4){
      const result=m.trial(s,at,a,73);
      if(result?.kind!=='meteor')continue;
      impacts++;
      if(m.trial(noFalls,at,a,73)==='levelClear')blocked++;
    }
    last=s;
  }
  console.log({impacts,blocked});
  assert.ok(impacts>0&&blocked>0,{impacts,blocked});
});
