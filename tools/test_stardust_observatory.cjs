const {readFileSync} = require("node:fs");
const {resolve} = require("node:path");
const {test} = require("node:test");
const assert = require("node:assert/strict");
const vm = require("node:vm");
const root = resolve(__dirname, "..");
const script = readFileSync(resolve(root, "publishing/stardust-observatory/stardust-observatory.js"), "utf8");
const data = JSON.parse(readFileSync(resolve(root, "publishing/astronomy-catalog.v1.json"), "utf8"));

function setup(fetcher) {
  const focus = {el:null};
  const element = (query = {}) => ({
    dataset:{}, hidden:true, disabled:false, textContent:"", events:{},
    querySelector(key) { return query[key]; },
    addEventListener(key, fn) { this.events[key] = fn; },
    focus() { focus.el = this; },
  });
  const start = element(), feedback = element(), fact = element(), source = element();
  const cues = [element(), element()];
  const lanes = cues.map(cue => element({"[data-cue]":cue}));
  const routes = element();
  routes.querySelectorAll = () => lanes;
  const panel = element({"[data-start]":start,"[data-routes]":routes,"[data-feedback]":feedback,"[data-fact]":fact,"[data-source]":source});
  vm.runInNewContext(script,{document:{querySelector:() => panel},fetch:fetcher});
  return {start,feedback,fact,source,lanes,cues,routes,focus,panel};
}

test("two catalog examples, visible text for hazard, wrong path can retry, fact after success", async () => {
  let requests = 0;
  const g = setup(async (path) => {
    assert.equal(path, "/adventure/astronomy-catalog.v1.json");
    requests++;
    return {ok:true,json:async()=>data};
  });
  assert.equal(g.start.hidden,false);
  await g.start.events.click();
  assert.equal(g.focus.el,g.lanes[0]);
  assert.equal(g.cues[0].textContent,"Dải vật chất ▨");
  assert.equal(g.cues[1].textContent,"Trống");
  assert.equal(g.fact.hidden,true);
  g.lanes[0].events.click();
  assert.match(g.feedback.textContent,/không mất điểm/);
  assert.equal(g.lanes[1].disabled,false);
  g.lanes[1].events.click();
  assert.equal(g.focus.el,g.start);
  assert.equal(g.fact.hidden,false);
  assert.match(g.fact.textContent,/Tàu không làm sao vỡ/);
  assert.match(g.source.href,/science.nasa.gov/);
  await g.start.events.click();
  assert.equal(g.cues[1].textContent,"Tiểu hành tinh ◈");
  g.lanes[0].events.click();
  assert.match(g.fact.textContent,/1,88/);
  assert.equal(requests,1);
});

test("catalog errors keep the independent practice retryable", async () => {
  let calls = 0;
  const g = setup(async () => {
    if (++calls===1) throw Error("unavailable");
    return {ok:true,json:async()=>data};
  });
  await g.start.events.click();
  assert.equal(g.routes.hidden,true);
  assert.equal(g.start.disabled,false);
  assert.match(g.feedback.textContent,/vẫn có thể chơi/);
  await g.start.events.click();
  assert.equal(g.routes.hidden,false);
});

test("events focused within the practice do not bubble to canvas keyboard handlers", () => {
  const g = setup();
  let n = 0;
  g.panel.events.keydown({stopPropagation:() => n++});
  g.panel.events.keyup({stopPropagation:() => n++});
  assert.equal(n,2);
});
