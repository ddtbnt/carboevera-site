/* Run: node --test publishing/breaker-encounters/encounter.test.cjs */
"use strict";
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const vm=require("node:vm");
const {test}=require("node:test");
const source=fs.readFileSync(path.join(__dirname,"encounter.js"),"utf8");

function fixture(lang="vi") {
  const window={}, announcements=[], translated=[], sound=[];
  let moves=[];
  const noop=()=>{};
  const g=new Proxy({
    translate:(x,y)=>moves.push([x,y]),
    measureText:(s)=>({width:s.length*8}),
    fillText:(s)=>translated.push(s),
  },{get:(t,k)=>t[k]||noop});
  const document={createElement:()=>({setAttribute:noop,style:{},textContent:""})};
  vm.runInNewContext(source,{window,document});
  const feature=window.CEBreakerEncounter.create({
    g,W:800,H:500,lang,sound:s=>sound.push(s),dom:{appendChild:n=>announcements.push(n)}
  },{names:{en:"Asteroid 2025 MN45",vi:"Tiểu hành tinh 2025 MN45",fr:"Astéroïde 2025 MN45"}});
  feature.start();
  return {feature,announcements,translated,sound,
    motion:()=>{moves=[];feature.draw();return moves},
    step(seconds){for(let i=0;i<Math.round(seconds*60);i++) feature.update(1/60)}
  };
}
function shot(x,y) { return {x,y:y-35,lastX:x,lastY:y+32,r:4,vy:-540}; }

test("flies in from offscreen, labels itself only when visible, then leaves without hazards",()=>{
  const h=fixture();
  h.step(3);
  assert.equal(h.motion().length,0);
  h.step(0.8);
  const [[x,y]]=h.motion();
  assert.ok(x<0 && y<500*0.65);
  assert.equal(h.translated.length,0);
  assert.equal(h.feature.strike(shot(x,y)),false);
  h.step(1);
  const [[visibleX]]=h.motion();
  assert.ok(visibleX>50);
  assert.equal(h.translated.at(-1),"Tiểu hành tinh 2025 MN45");
  assert.match(h.announcements[0].textContent,/đang bay ngang/);
  h.step(10);
  assert.equal(h.motion().length,0);
  assert.equal(h.sound.length,0);
});

test("opposite asteroid edges bank in opposite directions and split into two safe fragments",()=>{
  for (const side of [-1,1]) {
    const h=fixture(side<0?"en":"fr"); h.step(5);
    const [[x,y]]=h.motion();
    const b=shot(x+side*17,y);
    assert.ok(h.feature.strike(b)); // swept collision even if endpoint missed
    assert.ok(b.banked && b.hit && b.vx*side>200 && b.vy<0);
    assert.equal(h.motion().length,2);
    assert.equal(h.feature.strike(b),false);
    assert.deepEqual(h.sound,["hit"]);
    const [[sx,sy]]=h.motion();
    const fragmentShot=shot(sx,sy);
    assert.ok(h.feature.strike(fragmentShot));
    assert.equal(h.motion().length,2); // not a new enemy or chain split
    assert.ok(fragmentShot.banked);
    h.step(4);
    assert.equal(h.motion().length,0);
  }
});

test("restart clears encounter state and its previous launch schedule",()=>{
  const h=fixture();
  h.step(5);
  const [[x,y]]=h.motion(); h.feature.strike(shot(x,y));
  h.feature.start();
  assert.equal(h.motion().length,0);
  assert.equal(h.announcements.at(-1).textContent,"");
  h.step(4.8);
  assert.equal(h.motion().length,1);
});
