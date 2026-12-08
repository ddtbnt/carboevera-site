const {test} = require('node:test');
const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const vm = require('node:vm');
const script = readFileSync(join(__dirname, '../site/listening-room.js'), 'utf8');

function player(blocked = false) {
  class Element {
    constructor(value = '') { this.value = value; this.children = []; this.handlers = {}; this.textContent = ''; this.attributes = {}; }
    addEventListener(name, handler) { (this.handlers[name] ||= []).push(handler); }
    emit(name, event = {}) { (this.handlers[name] || []).forEach(handler => handler(event)); }
    append(...children) { this.children.push(...children); }
    replaceChildren(...children) { this.children = children; this.value = children[0]?.value || ''; }
    add(child) { this.append(child); if (!this.value) this.value = child.value; }
    setAttribute(name, value) { this.attributes[name] = value; }
    focus() {}
    scrollIntoView() {}
  }
  class Audio extends Element {
    constructor() { super(); this.paused = true; this.ended = false; this.duration = NaN; this.currentTime = 0; }
    set src(value) { this.source = value; this.duration = NaN; this.currentTime = 0; this.ended = false; }
    get src() { return this.source; }
    pause() { if (!this.paused) { this.paused = true; this.emit('pause'); } }
    play() { this.duration = 100; this.emit('loadedmetadata'); this.paused = false; this.emit('playing'); return Promise.resolve(); }
  }
  const ids = 'audio-catalogue chapter-narration book saga search listen-status play seek speed sleep track-title chapter-number read-link track-context elapsed duration back forward next-options library-count chapters more library-controls library auto-next next enhanced-player browse-library back-to-player'.split(' ');
  const elements = Object.fromEntries(ids.map(id => [id, new Element()]));
  elements['chapter-narration'] = new Audio();
  elements.speed.value = '1'; elements.sleep.value = '0';
  const books = [0, 1].map(i => ({id:`VOL-00${i}`, number:i+1, title:`Book ${i+1}`, sagas:[{id:`SAGA-00${i+1}`,number:i+1,title:`Saga ${i+1}`}]}));
  const tracks = books.map((b, i) => ({slug:`chapter-${i+1}`,title:`Chapter ${i+1}`,number:i+1,book:b.id,book_number:b.number,book_title:b.title,saga:b.sagas[0].id,saga_number:i+1,saga_title:`Saga ${i+1}`,src:`/audio/chapter-${i+1}/en-123456789abc.mp3`,listen:`/en/listen/chapter-${i+1}/`,read:`/en/read/chapter-${i+1}/`}));
  elements['audio-catalogue'].textContent = JSON.stringify({books, tracks});
  const storage = new Map([['carboevera.reading.v1', '{"reading":"unchanged"}']]);
  const document = new Element(); document.getElementById = id => elements[id]; document.createElement = () => new Element(); document.createTextNode = text => text; document.querySelector = () => new Element();
  const window = new Element(); const location = {pathname:tracks[0].listen};
  let now = 1000;
  const context = {document,window,location,navigator:{},history:{pushState:(_a,_b,path) => location.pathname=path},matchMedia:() => ({matches:true}),Option:class extends Element {constructor(text,value){super(value);this.textContent=text;}},Date:{now:()=>now},setTimeout:()=>1,clearTimeout:()=>{},localStorage:{getItem:key=>{if(blocked)throw Error('blocked');return storage.get(key)||null;},setItem:(key,value)=>{if(blocked)throw Error('blocked');storage.set(key,value);}}};
  vm.runInNewContext(script, context);
  return {elements, audio:elements['chapter-narration'], storage, tracks, document, window, tick:ms=>now+=ms};
}

test('opening the player does not start playback or touch reading progress', () => {
  const p = player();
  assert.equal(p.audio.paused, true);
  assert.equal(p.audio.controls, false);
  assert.equal(p.storage.get('carboevera.reading.v1'), '{"reading":"unchanged"}');
});
test('browsing another Book keeps the current recording playing', () => {
  const p = player(); p.elements.play.emit('click');
  p.audio.currentTime = 23;
  p.elements.book.value = 'VOL-001'; p.elements.book.emit('change');
  assert.equal(p.audio.paused, false);
  assert.equal(p.audio.src, p.tracks[0].src);
  assert.equal(p.audio.currentTime, 23);
});
test('saved listening position resumes independently of reading', () => {
  const p = player(); p.storage.set(`carboevera:listen:${p.tracks[0].src}`, '38');
  p.elements.play.emit('click');
  assert.equal(p.audio.currentTime, 38);
  p.audio.currentTime = 42; p.audio.pause();
  assert.equal(p.storage.get(`carboevera:listen:${p.tracks[0].src}`), '42');
  assert.equal(p.storage.get('carboevera.reading.v1'), '{"reading":"unchanged"}');
  assert.equal(p.elements['listen-status'].textContent, 'Paused. Your place is saved.');
});
test('sleep deadline is enforced on returning from a suspended tab', () => {
  const p = player(); p.elements.play.emit('click');
  p.elements.sleep.value = '15'; p.elements.sleep.emit('change');
  p.tick(16*60000); p.document.emit('visibilitychange');
  assert.equal(p.audio.paused, true);
  assert.match(p.elements['listen-status'].textContent, /sleep timer/);
});
test('end-of-chapter timer prevents automatic next chapter', () => {
  const p = player(); p.elements.play.emit('click');
  p.elements['auto-next'].checked = true; p.elements.sleep.value = 'end';
  p.audio.ended = true; p.audio.paused = true; p.audio.currentTime = 100; p.audio.emit('ended');
  assert.equal(p.audio.src, p.tracks[0].src);
  assert.equal(p.audio.paused, true);
});
test('opted-in continuous listening loads only the next complete chapter', () => {
  const p = player(); p.elements.play.emit('click'); p.elements['auto-next'].checked = true;
  p.audio.ended = true; p.audio.paused = true; p.audio.currentTime = 100; p.audio.emit('ended');
  assert.equal(p.audio.src, p.tracks[1].src);
  assert.equal(p.audio.paused, false);
});
test('seek buttons clamp at the beginning and end', () => {
  const p = player(); p.elements.play.emit('click');
  p.audio.currentTime = 4; p.elements.back.emit('click'); assert.equal(p.audio.currentTime, 0);
  p.audio.currentTime = 98; p.elements.forward.emit('click'); assert.equal(p.audio.currentTime, 100);
});
test('blocked local storage does not prevent playback', () => {
  const p = player(true); p.elements.play.emit('click'); p.audio.currentTime = 25; p.audio.pause();
  assert.equal(p.audio.currentTime, 25); assert.equal(p.audio.paused, true);
});
test('opening and leaving the library keeps the recording playing', () => {
  const p = player(); p.elements.play.emit('click'); p.audio.currentTime = 37;
  const event = {preventDefault(){}};
  p.elements['browse-library'].emit('click', event);
  assert.equal(p.elements.library.open, true);
  p.elements['back-to-player'].emit('click', event);
  assert.equal(p.audio.paused, false); assert.equal(p.audio.currentTime, 37);
});
test('opening the already-playing chapter does not restart it', () => {
  const p = player(); p.elements.play.emit('click'); p.audio.currentTime = 37;
  p.elements.chapters.children[0].children[0].emit('click', {button:0,preventDefault(){}});
  assert.equal(p.audio.paused, false); assert.equal(p.audio.currentTime, 37);
});
test('same-chapter history navigation leaves playback intact', () => {
  const p = player(); p.elements.play.emit('click'); p.audio.currentTime = 37; p.window.emit('popstate');
  assert.equal(p.audio.paused, false); assert.equal(p.audio.currentTime, 37);
});
