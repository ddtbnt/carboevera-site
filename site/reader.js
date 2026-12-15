
(function(){
  /* ===== V3.8 preference module: carboevera.preferences.v2 ===== */
  var THEMES=['blue','white','dark'];
  var DEFAULTS={version:2,theme:'blue',reader:{mode:'continuous',fontScale:1,lineHeight:'comfortable',width:'comfortable',fontFamily:'serif'},libraryView:'bookshelf'};
  var storeOK=true;
  function lsGet(k){try{return localStorage.getItem(k)}catch(e){storeOK=false;return null}}
  function lsSet(k,v){try{localStorage.setItem(k,v)}catch(e){storeOK=false}}
  function clampScale(s){s=parseFloat(s);if(!isFinite(s))return 1;return Math.min(2,Math.max(.8,Math.round(s*10)/10))}
  function validate(p){
    var out=JSON.parse(JSON.stringify(DEFAULTS)); if(!p||typeof p!=='object')return out;
    out.theme={blue:'blue',white:'white',dark:'dark',paper:'white',light:'white',sepia:'white',system:'blue'}[p.theme]||'blue';
    var r=p.reader||{};
    if(['continuous','page','comic'].indexOf(r.mode)>=0)out.reader.mode=r.mode;
    out.reader.fontScale=clampScale(r.fontScale);
    if(['compact','comfortable','relaxed'].indexOf(r.lineHeight)>=0)out.reader.lineHeight=r.lineHeight;
    if(['narrow','comfortable','wide'].indexOf(r.width)>=0)out.reader.width=r.width;
    if(['serif','sans'].indexOf(r.fontFamily)>=0)out.reader.fontFamily=r.fontFamily;
    if(typeof p.libraryView==='string')out.libraryView=p.libraryView;
    return out;
  }
  function migrate(){
    var raw=lsGet('carboevera.preferences.v2');
    if(raw){try{return validate(JSON.parse(raw))}catch(e){}}
    var p=JSON.parse(JSON.stringify(DEFAULTS));
    try{
      var legacy=JSON.parse(lsGet('ce-prefs')||'{}');
      var map={paper:'white',sepia:'white',night:'dark',dark:'dark',light:'white',white:'white'};
      if(legacy.theme&&map[legacy.theme])p.theme=map[legacy.theme];
      if(legacy.size)p.reader.fontScale=clampScale(legacy.size/20);
      var m=lsGet('ce-read-mode');
      if(m==='book')p.reader.mode='page'; else if(m==='comic')p.reader.mode='comic'; else if(m==='scroll')p.reader.mode='continuous';
    }catch(e){}
    lsSet('carboevera.preferences.v2',JSON.stringify(p)); /* legacy keys preserved, migration idempotent */
    return p;
  }
  var prefs=migrate();
  var mq=matchMedia('(prefers-color-scheme: dark)');
  function resolvedTheme(){return prefs.theme}
  function applyTheme(){
    document.documentElement.dataset.theme=resolvedTheme();
    document.documentElement.dataset.themePref=prefs.theme;
    var tc=document.querySelector('meta[name="theme-color"]');
    if(tc)tc.setAttribute('content',{blue:'#090D16',white:'#F8FAFC',dark:'#182234'}[resolvedTheme()]);
    document.querySelectorAll('[data-theme-opt]').forEach(function(b){
      var on=b.dataset.themeOpt===prefs.theme; b.setAttribute('aria-checked',String(on));
      var c=b.querySelector('.check'); if(c)c.textContent=on?'✓':'';
    });
  }
  function applyReader(){
    var r=prefs.reader, root=document.documentElement;
    root.style.setProperty('--reader-scale',r.fontScale);
    root.style.setProperty('--reader-lh',{compact:'1.5',comfortable:'1.75',relaxed:'2'}[r.lineHeight]);
    root.style.setProperty('--reader-width',{narrow:'min(55ch,100%)',comfortable:'var(--ce-content-width)',wide:'min(92vw,1400px)'}[r.width]);
    root.style.setProperty('--font-read',r.fontFamily==='sans'?'var(--font-body)':'Georgia,"Noto Serif",serif');
    document.querySelectorAll('[data-set-theme]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.setTheme===prefs.theme))});
    document.querySelectorAll('[data-rset]').forEach(function(b){
      var k=b.dataset.rset,v=b.dataset.rval;
      var cur=k==='scale'?(r.fontScale===1?'auto':'set'):r[k];
      b.setAttribute('aria-pressed',String(String(cur)===v));
    });
    var sv=document.getElementById('scaleVal'); if(sv)sv.textContent=Math.round(r.fontScale*100)+(document.documentElement.lang==='fr'?'\u202f%':'%');
  }
  function save(){lsSet('carboevera.preferences.v2',JSON.stringify(prefs))}
  function ceTrack(n,p){try{if(!window.CEAnalytics)return;CEAnalytics.track(n,p);}catch(e){}}
  function setTheme(t){if(THEMES.indexOf(t)<0)return;var _from=prefs.theme;prefs.theme=t;save();applyTheme();announce(t);if(_from!==t)ceTrack('theme_change',{from_theme:_from,to_theme:t});}
  function announce(t){var el=document.getElementById('themeLive');if(!el)return;var b=document.querySelector('[data-theme-opt="'+t+'"]');el.textContent=b?b.textContent.replace('✓','').trim():t}
  mq.addEventListener&&mq.addEventListener('change',function(){if(prefs.theme==='system')applyTheme()});
  addEventListener('storage',function(e){if(e.key==='carboevera.preferences.v2'&&e.newValue){try{prefs=validate(JSON.parse(e.newValue));applyTheme();applyReader();if(window.CE_applyMode)window.CE_applyMode(prefs.reader.mode)}catch(err){}}});
  document.addEventListener('click',function(ev){
    var t=ev.target.closest('[data-set-theme]'); if(t){setTheme(t.dataset.setTheme);return;}
    var s=ev.target.closest('[data-size]'); if(s){prefs.reader.fontScale=clampScale(prefs.reader.fontScale+parseInt(s.dataset.size,10)/10);save();applyReader();if(window.CE_reflow)window.CE_reflow();return;}
    var rs=ev.target.closest('[data-rset]'); if(rs){var k=rs.dataset.rset,v=rs.dataset.rval;
      if(k==='scale'&&v==='auto')prefs.reader.fontScale=1; else prefs.reader[k]=v;
      save();applyReader();if(window.CE_reflow)window.CE_reflow();return;}
    var rb=ev.target.closest('[data-reset]'); if(rb){var scope=rb.dataset.reset;var _fromTheme=prefs.theme;
      if(scope==='theme')prefs.theme='blue';
      if(scope==='reading')prefs.reader=JSON.parse(JSON.stringify(DEFAULTS.reader));
      if(scope==='all'){prefs.theme='blue';prefs.reader=JSON.parse(JSON.stringify(DEFAULTS.reader));}
      save();applyTheme();applyReader();if(window.CE_applyMode)window.CE_applyMode(prefs.reader.mode);if(_fromTheme!==prefs.theme)ceTrack('theme_change',{from_theme:_fromTheme,to_theme:prefs.theme});return;}
  });
  /* Theme menu: radio group, keyboard, Escape, focus return */
  var themeBtn=document.getElementById('themeBtn'),themeMenu=document.getElementById('themeMenu');
  function setThemeMenu(open){
    if(!themeMenu)return; themeMenu.classList.toggle('open',open);
    if(themeBtn)themeBtn.setAttribute('aria-expanded',String(open));
    if(open){var cur=themeMenu.querySelector('[aria-checked="true"]')||themeMenu.querySelector('[data-theme-opt]');if(cur)cur.focus();}
    else if(themeBtn&&document.activeElement&&themeMenu.contains(document.activeElement))themeBtn.focus();
  }
  if(themeBtn)themeBtn.addEventListener('click',function(e){e.stopPropagation();setThemeMenu(!themeMenu.classList.contains('open'));});
  if(themeMenu){
    themeMenu.addEventListener('click',function(e){var b=e.target.closest('[data-theme-opt]');if(b){setTheme(b.dataset.themeOpt);setThemeMenu(false);}});
    themeMenu.addEventListener('keydown',function(e){
      var items=[].slice.call(themeMenu.querySelectorAll('[data-theme-opt]'));var i=items.indexOf(document.activeElement);
      if(e.key==='Escape'){setThemeMenu(false);}
      else if(e.key==='ArrowDown'){e.preventDefault();items[(i+1)%items.length].focus();}
      else if(e.key==='ArrowUp'){e.preventDefault();items[(i-1+items.length)%items.length].focus();}
      else if(e.key==='Home'){e.preventDefault();items[0].focus();}
      else if(e.key==='End'){e.preventDefault();items[items.length-1].focus();}
    });
    document.addEventListener('click',function(e){if(!themeMenu.contains(e.target)&&e.target!==themeBtn)setThemeMenu(false);});
  }
  document.querySelectorAll('img[data-icon]').forEach(function(im){if(window.CE_ICONS&&CE_ICONS[im.dataset.icon])im.src=CE_ICONS[im.dataset.icon];});
  window.CE_prefs={get:function(){return prefs},setMode:function(m){prefs.reader.mode=m;save();},storeOK:function(){return storeOK}};
  /* V4.0 activity log (additive): ce-activity-v1 {date:{read,play,learn}} — local only, failure-safe */
  window.CE_act=function(kind){try{if(['read','play','learn'].indexOf(kind)<0)return;var d=new Date();var k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');var all={};try{all=JSON.parse(localStorage.getItem('ce-activity-v1')||'{}');}catch(e){all={};}if(!all||typeof all!=='object')all={};all[k]=all[k]||{read:0,play:0,learn:0};all[k][kind]=(+all[k][kind]||0)+1;localStorage.setItem('ce-activity-v1',JSON.stringify(all));}catch(e){}};
  applyTheme(); applyReader();
  var bar=document.getElementById('readProgress');
  if(bar){addEventListener('scroll',function(){var h=document.documentElement;var p=h.scrollTop/(h.scrollHeight-h.clientHeight||1);bar.style.width=(p*100)+'%';},{passive:true});}
  function toggle(el,btn){if(!el)return;var open=el.classList.toggle('open');if(btn)btn.setAttribute('aria-expanded',String(open));}
  var megaBtn=document.getElementById('megaBtn'),mega=document.getElementById('megaMenu');
  if(megaBtn)megaBtn.addEventListener('click',function(e){e.stopPropagation();toggle(mega,megaBtn);});
  var megaClose=document.getElementById('megaClose'); if(megaClose)megaClose.addEventListener('click',function(){mega.classList.remove('open');if(megaBtn){megaBtn.setAttribute('aria-expanded','false');megaBtn.focus();}});
  var flagBtn=document.getElementById('flagBtn'),flagMenu=document.getElementById('flagMenu');
  if(flagBtn)flagBtn.addEventListener('click',function(e){e.stopPropagation();toggle(flagMenu,flagBtn);});
  document.addEventListener('click',function(e){if(mega&&!mega.contains(e.target)){mega.classList.remove('open');if(megaBtn)megaBtn.setAttribute('aria-expanded','false');}if(flagMenu&&!flagMenu.contains(e.target)){flagMenu.classList.remove('open');if(flagBtn)flagBtn.setAttribute('aria-expanded','false');}});
  var burger=document.getElementById('burgerBtn'),drawer=document.getElementById('drawer'),scrim=document.getElementById('scrim');
  function setDrawer(open){if(drawer)drawer.classList.toggle('open',open);if(scrim)scrim.classList.toggle('open',open);if(burger)burger.setAttribute('aria-expanded',String(open));}
  if(burger)burger.addEventListener('click',function(){setDrawer(!drawer.classList.contains('open'));});
  if(scrim)scrim.addEventListener('click',function(){setDrawer(false);});
  var closeD=document.getElementById('drawerClose'); if(closeD)closeD.addEventListener('click',function(){setDrawer(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){setDrawer(false);if(mega){mega.classList.remove('open');}if(flagMenu){flagMenu.classList.remove('open');}}});
  /* Wiki knowledge system nav (2026-12-15): ensure Wiki link after Learn */
  try{var _lang=(document.documentElement.lang||'en').toLowerCase();if(['en','vi','fr'].indexOf(_lang)<0)_lang='en';
  if(!document.querySelector('header.site a[href="/'+_lang+'/wiki/"]')){
    var _learn=document.querySelector('header.site a[href="/'+_lang+'/learn/"]');
    if(_learn){var _w=document.createElement('a');_w.className='desk';_w.href='/'+_lang+'/wiki/';_w.textContent='Wiki';_learn.after(_w);}}
  if(drawer&&!drawer.querySelector('a[href="/'+_lang+'/wiki/"]')){
    var _dl=drawer.querySelector('a[href="/'+_lang+'/learn/"]');
    var _dw=document.createElement('a');_dw.href='/'+_lang+'/wiki/';_dw.textContent='Wiki';
    if(_dl)_dl.after(_dw); else drawer.appendChild(_dw);}}catch(e){}
})();
