
(function(){
  var saved={}; try{saved=JSON.parse(localStorage.getItem('ce-prefs')||'{}')}catch(e){}
  function apply(){
    if(saved.theme)document.body.dataset.theme=saved.theme;
    if(saved.size)document.documentElement.style.setProperty('--read-size',saved.size+'px');
    document.querySelectorAll('[data-set-theme]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.setTheme===(saved.theme||'paper')))});
  }
  function save(){try{localStorage.setItem('ce-prefs',JSON.stringify(saved))}catch(e){}}
  document.addEventListener('click',function(ev){
    var t=ev.target.closest('[data-set-theme]'); if(t){saved.theme=t.dataset.setTheme;save();apply();return;}
    var s=ev.target.closest('[data-size]'); if(s){saved.size=Math.max(16,Math.min(28,(saved.size||20)+parseInt(s.dataset.size,10)));save();apply();}
  });
  var bar=document.getElementById('readProgress');
  if(bar){addEventListener('scroll',function(){var h=document.documentElement;var p=h.scrollTop/(h.scrollHeight-h.clientHeight||1);bar.style.width=(p*100)+'%';},{passive:true});}
  function toggle(el,btn){if(!el)return;var open=el.classList.toggle('open');if(btn)btn.setAttribute('aria-expanded',String(open));}
  var megaBtn=document.getElementById('megaBtn'),mega=document.getElementById('megaMenu');
  if(megaBtn)megaBtn.addEventListener('click',function(e){e.stopPropagation();toggle(mega,megaBtn);});
  var flagBtn=document.getElementById('flagBtn'),flagMenu=document.getElementById('flagMenu');
  if(flagBtn)flagBtn.addEventListener('click',function(e){e.stopPropagation();toggle(flagMenu,flagBtn);});
  document.addEventListener('click',function(e){if(mega&&!mega.contains(e.target)){mega.classList.remove('open');if(megaBtn)megaBtn.setAttribute('aria-expanded','false');}if(flagMenu&&!flagMenu.contains(e.target)){flagMenu.classList.remove('open');if(flagBtn)flagBtn.setAttribute('aria-expanded','false');}});
  var burger=document.getElementById('burgerBtn'),drawer=document.getElementById('drawer'),scrim=document.getElementById('scrim');
  function setDrawer(open){if(drawer)drawer.classList.toggle('open',open);if(scrim)scrim.classList.toggle('open',open);if(burger)burger.setAttribute('aria-expanded',String(open));}
  if(burger)burger.addEventListener('click',function(){setDrawer(!drawer.classList.contains('open'));});
  if(scrim)scrim.addEventListener('click',function(){setDrawer(false);});
  var closeD=document.getElementById('drawerClose'); if(closeD)closeD.addEventListener('click',function(){setDrawer(false);});
  apply();
})();
