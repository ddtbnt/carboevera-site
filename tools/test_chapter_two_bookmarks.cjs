const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const paths=require('node:path');
const root=paths.resolve(__dirname,'..');
const map=JSON.parse(fs.readFileSync(paths.join(root,'publishing/chapter-two-review/scene-map.json'),'utf8'));
const script=fs.readFileSync(paths.join(root,'site/shared/chapter-two-reader.js'),'utf8').split('\n')[0];
const path='/en/read/the-girl-who-wandered-review/';
function run(value,broken=false){
  const storage=new Map([['carboevera.reading.v1',broken?'bad json':JSON.stringify(value)]]);
  vm.runInNewContext(script,{location:{pathname:path},localStorage:{getItem:k=>storage.get(k)||null,setItem:(k,v)=>storage.set(k,v)}});
  return storage;
}
test('legacy bookmark remains in its scene and backs up original record',()=>{
  const scene=map.scenes[15],anchor=scene.legacy_paragraph_start+3;
  const record={anchor,bookmarked:true,locale:'en',ts:17};
  const storage=run({[path]:record,'/en/preface/':{anchor:9}});
  const state=JSON.parse(storage.get('carboevera.reading.v1'));
  assert.equal(state[path].anchor,map.bookmark_migration.legacy_to_current[anchor]);
  assert.equal(state[path].bookmarked,true);
  assert.equal(state[path].revision,map.manuscript_sha256);
  assert.deepEqual(state['/en/preface/'],{anchor:9});
  const backup=JSON.parse(storage.get('carboevera.reading.revision-backups.v1'));
  assert.deepEqual(backup[path+'@'+map.bookmark_migration.from_sha256],record);
});
test('current revision and unrelated revision positions are not migrated twice',()=>{
  for(const revision of [map.manuscript_sha256,'another-revision']){
    const record={anchor:41,bookmarked:true,revision};
    assert.deepEqual(JSON.parse(run({[path]:record}).get('carboevera.reading.v1'))[path],record);
  }
});
test('missing or malformed local state never blocks reading',()=>{
  assert.deepEqual(JSON.parse(run({}).get('carboevera.reading.v1')),{});
  assert.equal(run({},true).get('carboevera.reading.v1'),'bad json');
});
