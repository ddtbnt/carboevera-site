/**
 * Run from repository root: node --test tools/test_gravity_encounters.cjs
 * This uses the shipped game and moon model. Only the test process exposes their closure.
 */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const test = require("node:test");
const root = require("node:path").resolve(__dirname, "..");
const model = fs.readFileSync(root + "/publishing/gravity-encounters/moon-model.js", "utf8");
const game = fs.readFileSync(root + "/publishing/gravity-encounters/gravity-slingshot.js", "utf8");
const catalog = JSON.parse(fs.readFileSync(root + "/publishing/astronomy-catalog.v1.json", "utf8"));

function boot(useCatalog) {
  const scope = {URLSearchParams,window:{CEGravityCatalog:useCatalog?catalog:{}}};
  vm.runInNewContext(model,scope);
  vm.runInNewContext(game.replace("return {\n      start: function () {", "return {model:{ advance, orbitPosition, previewDots, setup:(n,t,a,p)=>{levelIdx=n;setupLevel();time=t;angle=a;powerPct=p}, lvl, moonList:()=>moons },\n      start: function () {"),scope);
  const ctx = {W:800,H:500,lang:"en",setLevel(){},t:k=>k,onKey(){},onPointer(){},touchButtons(){},loop(){}};
  return {g:scope.window.CE_GAME.create(ctx).model,m:scope.window.CEGravityEncounters};
}
function shot({g}, level, start, angle, pct, steps=960) {
  g.setup(level,start,angle,pct);
  const rad=angle*Math.PI/180, speed=120+3*pct;
  const probe={x:72,y:250,vx:Math.cos(rad)*speed,vy:-Math.sin(rad)*speed};
  let outcome=null;
  for(let i=0;i<steps;i++){
    outcome=g.advance(probe,start+i/240);
    if(outcome) break;
  }
  return {outcome,probe};
}
test("Europa and Titan move with adequate clearance; no change to onboarding",()=>{
  const a=boot(true),b=boot(false);
  const s=[0,2,18,55];
  const as=shot(a,...s),bs=shot(b,...s);
  assert.equal(JSON.stringify(as),JSON.stringify(bs));
  for(const expected of [[1,"jupiter-europa"],[2,"saturn-titan"]]){
    const [level,id]=expected;
    a.g.setup(level,0,18,55);
    const moon=a.g.moonList()[0], scene=a.g.lvl();
    assert.equal(moon.id,id);
    const p0=a.m.position(moon,scene.planets,a.g.orbitPosition,0);
    const p1=a.m.position(moon,scene.planets,a.g.orbitPosition,1);
    assert.ok(Math.hypot(p0.x-p1.x,p0.y-p1.y)>15);
    for(let t=0;t<24;t+=.1){
      const p=a.m.position(moon,scene.planets,a.g.orbitPosition,t);
      assert.ok(Math.hypot(72-p.x,250-p.y)>moon.reach+5);
      assert.ok(Math.hypot(scene.target.x-p.x,scene.target.y-p.y)>scene.target.r+moon.size+5);
      assert.ok(Math.hypot(p.parent.x-p.x,p.parent.y-p.y)>scene.planets[moon.index].r+moon.size+5);
      scene.planets.forEach((planet,index)=>{
        if(index===moon.index)return;
        const center=a.g.orbitPosition(planet,index,t);
        assert.ok(Math.hypot(center.x-p.x,center.y-p.y)>planet.r+moon.size+5);
      });
    }
  }
});
test("Titan timing can turn a miss into successful assisted flight, not auto-score",()=>{
  const a=boot(true),b=boot(false);
  const useful=[2,4.5,27,50], miss=[2,0,0,70];
  assert.equal(shot(b,...useful).outcome,"lostSpace");
  const boosted=shot(a,...useful);
  assert.equal(boosted.outcome,"levelClear");
  assert.equal(a.m.passKind(boosted.probe.moonPass["saturn-titan"]),"moonGain");
  const crash=shot(a,...miss);
  assert.equal(crash.outcome.kind,"moonCrash");
  assert.equal(crash.outcome.id,"saturn-titan");
});
test("same initial state yields same flight terminal point and collision preview",()=>{
  const a=boot(true);
  for(const args of [[1,0,-39,20],[2,0,0,70],[2,4.5,27,50]]) {
    const r=shot(a,...args);
    const p=a.g.previewDots(), last=p.dots.at(-1);
    assert.equal(last.x,r.probe.x);
    assert.equal(last.y,r.probe.y);
    if (r.outcome.kind==="moonCrash") assert.equal(p.marker.id,r.outcome.id);
  }
});
