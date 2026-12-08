const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.join(__dirname, '..', 'site');
const js = fs.readFileSync(path.join(root, 'adventure/games/stardust-flap-flight.v2.js'), 'utf8');
function harness(seed = 912) {
  const world = { Math }; world.window = world;
  vm.createContext(world);
  vm.runInContext(js, world);
  const gradient = { addColorStop(){} };
  const drawing = { labels:[], dashes:[], rectangles:[] };
  const g = new Proxy({}, { get(o,k){ return o[k] ?? (k === 'measureText' ? (()=>({width:200})) :
    k.startsWith('create') ? (()=>gradient) : (()=>{})); } });
  let end, frame, key, pointer;
  const ctx = {g, W:960, H:540, lang:'vi', t:k=>world.window.CE_GAME.strings.vi[k] || k,
    rng(){seed = (Math.imul(seed,1664525)+1013904223)>>>0; return seed/4294967296;},
    setLevel(){}, setScore(){}, sound(){}, end(s,data){end={s,data};},
    loop(f){frame=f;}, onKey(f){key=f;}, onPointer(f){pointer=f;}, keys:{}, dom:{},touchButtons(){}};
  g.fillText = text => drawing.labels.push(text);
  g.setLineDash = pattern => drawing.dashes.push(pattern);
  g.fillRect = (...rect) => drawing.rectangles.push(rect);
  const model = () => world.window.CE_STARDUST_FLIGHT.create(ctx, world.CE_STARDUST_FLIGHT_RECORDS);
  const game = world.window.CE_GAME.create(ctx);
  return {model, game, drawing, state:world.window.CE_FLAP_STATE, tick:ms=>frame(ms/1000),
    flap:()=>key({down:true,key:'action'}), tap:()=>pointer({type:'down'}),
    hook:Object.values(world.window).find(x=>x && x.setPlayer && x.flap), result:()=>end};
}
test('encounters repeat deterministically, both giant planets orbit with named moons, and comets recur', () => {
  const a = harness().model(), b = harness().model(), ids = new Set();
  const off = {x:210,y:270,r:15};
  let previous = null, order = [];
  for(let i=0;i<3400;i++) {
    assert.equal(a.update(.05,off,true),null);
    b.update(.05,off,true);
    const ev = a.state();
    assert.deepEqual(JSON.parse(JSON.stringify(ev)), JSON.parse(JSON.stringify(b.state())));
    if(!ev) { previous=null; continue; }
    if(ev.type !== previous) { order.push(ev.type); for(const id of ev.ids) ids.add(id); }
    previous = ev.type;
    if(ev.type==='planet') assert.equal(ev.objects.length,3);
    if(ev.type==='fragment' && ev.objects[0].draw!=='star') assert.equal(ev.objects.length,3);
  }
  assert.deepEqual(order.slice(0,3), ['planet','comet','fragment']);
  assert.ok(order.filter(x=>x==='comet').length >= 7);
  for(const id of ['jupiter','jupiter-io','jupiter-europa','saturn','saturn-titan','saturn-enceladus','rubin-2025-mn45','swift-tde-2025abcr']) assert.ok(ids.has(id),id);
});
test('the moving star remains a visual effect, its fragments collide and identify their source', () => {
  const m=harness().model(), player={x:210,y:270,r:15};
  for(let i=0;i<3000;i++) {
    const e=m.state();
    if(e?.type==='fragment') {
      if(e.objects[0].draw==='star') {
        const p=e.objects[0];
        assert.equal(m.update(.001,{...p,r:15},true),null);
      } else {
        assert.equal(m.update(.001,{...e.objects[1],r:15},true),'catalog_fragment');
        assert.equal(m.hit(),'swift-tde-2025abcr');
        m.draw();
        return;
      }
    }
    m.update(.04,player,true);
  }
  assert.fail('no fragment encounter');
});
test('VI production game enters a real scored flight with encounter cues and restarts cleanly', () => {
  const a=harness();
  a.game.start();
  for(let i=0;i<15;i++) a.tick(16);
  assert.equal(a.state().catalogEncounter,null);
  a.flap();
  for(let i=0;i<24;i++) a.tick(16);
  assert.equal(a.state().catalogEncounter.type,'planet');
  const planetX = a.state().catalogEncounter.objects[0].x;
  a.tick(16);
  assert.ok(a.state().catalogEncounter.objects[0].x < planetX);
  for(let i=0;i<210;i++){
    if(a.state().y>290 && a.state().vy>=0) a.tap();
    a.tick(16);
    if(a.state().finished) break;
  }
  assert.equal(a.state().finished,false);
  assert.ok(a.state().score>0);
  a.game.start();
  assert.equal(a.state().catalogEncounter,null);
  assert.equal(a.state().score,0);
  const html=fs.readFileSync(path.join(root,'vi/adventure/games/stardust-flap/index.html'),'utf8');
  assert.match(html,/stardust-flap-flight\.v2\.js/);
  assert.match(html,/Trạm quan sát tự chọn/);
  assert.match(html,/Mới trong lượt tính điểm/);
  assert.doesNotMatch(html,/Xem vùng nét đứt/);
  assert.doesNotMatch(fs.readFileSync(path.join(root,'adventure/games/stardust-flap/index.html'),'utf8'),/flight\.v2/);
});

test('an object enters from offscreen without warnings; its name appears only as it enters', () => {
  const {model,drawing}=harness(), flight=model(), player={x:210,y:270,r:15};
  while(!flight.active()) flight.update(.03,player,true);
  assert.equal(flight.hud(),'');
  flight.draw();
  assert.equal(drawing.labels.length,0);
  for(let i=0;i<50&&!flight.hud();i++) flight.update(.03,player,true);
  assert.match(flight.hud(),/Sao Mộc|Sao Thổ/);
  flight.draw();
  assert.match(drawing.labels[0],/Europa|Titan/);
  assert.equal(drawing.dashes.length,0);
  assert.ok(drawing.rectangles.every(r=>r[2]<=74)); // only Jupiter's painted stripes
});
