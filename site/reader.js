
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
  var loc=document.getElementById('locale'); if(loc){loc.addEventListener('change',function(){location.href=loc.value;});}
  apply();
})();
