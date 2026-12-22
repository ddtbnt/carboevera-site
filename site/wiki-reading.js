/* Wiki reading layer: section tracking, skim view and pauses. The page reads fully without it. */
(function () {
  'use strict';
  var KEY = 'carboevera.wiki.v1', REST_EVERY = 10;
  var reader = document.getElementById('scrollReader'), toc = document.getElementById('wrToc');
  if (!reader || !toc) { document.documentElement.classList.remove('wr-js'); return; }
  var bar = document.getElementById('wrBar'), open = document.getElementById('wrOpen'), close = document.getElementById('wrClose');
  var prev = document.getElementById('wrPrev'), next = document.getElementById('wrNext'), where = document.getElementById('wrWhere');
  var links = Array.prototype.slice.call(toc.querySelectorAll('a'));
  var heads = links.map(function (a) { return document.getElementById(a.hash.slice(1)); });
  var mins = links.map(function (a) { return (a.dataset.words || 0) / (toc.dataset.speed || 200); });
  var current = -1, entered = Date.now(), spent = {}, store = load();

  function fill(text, values) { return text.replace(/\{(\w)\}/g, function (_, k) { return values[k]; }); }
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) { /* private mode */ } }
  var page = store[location.pathname] || { read: [] };
  if (!Array.isArray(page.read)) page.read = [];

  function blocks(i) {
    var out = [], el = heads[i].nextElementSibling;
    while (el && el !== heads[i + 1]) { if (!el.hasAttribute('data-wr-ui')) out.push(el); el = el.nextElementSibling; }
    return out;
  }
  function markRead(i) {
    var id = heads[i].id;
    if (page.read.indexOf(id) < 0) { page.read.push(id); store[location.pathname] = page; save(); }
    paintRead(i);
  }
  function paintRead(i) {
    links[i].parentNode.classList.add('wr-read');
    links[i].title = toc.dataset.done;
  }
  heads.forEach(function (h, i) { if (page.read.indexOf(h.id) >= 0) paintRead(i); });

  /* Skim: every section keeps its opening lines; the rest opens on request. */
  function expand(i) {
    blocks(i).forEach(function (b) { b.classList.remove('wr-cut'); });
    var more = reader.querySelector('[data-wr-more="' + i + '"]');
    if (more) more.parentNode.remove();
  }
  function skim(on) {
    heads.forEach(function (h, i) {
      expand(i);
      if (!on || i === 0) return;
      var seen = 0, last = null, hidden = 0;
      blocks(i).forEach(function (b) {
        var n = b.textContent.trim().split(/\s+/).length;
        if (seen < 25) { seen += n; last = b; } else { b.classList.add('wr-cut'); hidden += n; }
      });
      if (!hidden) return;
      var p = document.createElement('p'), button = document.createElement('button');
      p.setAttribute('data-wr-ui', '');
      button.type = 'button'; button.className = 'wr-more'; button.setAttribute('data-wr-more', i);
      button.textContent = fill(toc.dataset.more, { m: Math.max(1, Math.round(mins[i])) });
      button.addEventListener('click', function () {
        var first = last.nextElementSibling === p ? p.nextElementSibling : null;
        expand(i);
        if (first) { first.tabIndex = -1; first.focus({ preventScroll: true }); }
      });
      p.appendChild(button); last.after(p);
    });
    document.querySelectorAll('[data-wr-depth]').forEach(function (b) {
      b.setAttribute('aria-pressed', String((b.dataset.wrDepth === 'skim') === on));
    });
    reader.classList.toggle('wr-skimming', on);
    track();
  }
  document.querySelectorAll('[data-wr-depth]').forEach(function (b) {
    b.addEventListener('click', function () {
      var paged = document.querySelector('[data-mode="continuous"]');
      if (reader.hidden && paged) paged.click();
      skim(b.dataset.wrDepth === 'skim');
    });
  });
  /* Resuming, printing or following a link inside the text needs the whole article. */
  var resume = document.getElementById('resumeBtn');
  if (resume) resume.addEventListener('click', function () { skim(false); }, true);

  /* Pauses between sections, about every ten minutes of reading. */
  (function () {
    var since = 0;
    for (var i = 0; i < heads.length - 2; i++) {
      since += mins[i];
      if (since < REST_EVERY) continue;
      since = 0;
      var box = document.createElement('div'), title = document.createElement('strong');
      box.className = 'wr-pause'; box.setAttribute('data-wr-ui', '');
      title.textContent = toc.dataset.rest;
      box.append(title, fill(toc.dataset.restText, { i: i + 1, n: heads.length }));
      heads[i + 1].before(box);
    }
  })();

  function go(i) {
    if (!heads[i]) return;
    var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    heads[i].scrollIntoView({ behavior: calm || Math.abs(i - current) > 1 ? 'auto' : 'smooth' });
  }
  function track() {
    if (reader.hidden) { bar.hidden = true; return; }
    bar.hidden = false;
    var line = innerHeight * 0.3, now = -1;
    heads.forEach(function (h, i) { if (h.getBoundingClientRect().top <= line) now = i; });
    heads.forEach(function (h, i) {
      var end = i < heads.length - 1 ? heads[i + 1].getBoundingClientRect().top : reader.getBoundingClientRect().bottom;
      /* Jumping past a section is not reading it: ask for about a fifth of its reading time. */
      var stay = (spent[i] || 0) + Date.now() - entered;
      if (i === current && stay > Math.min(45000, mins[i] * 12000) && end <= innerHeight * 0.6 && !reader.querySelector('[data-wr-more="' + i + '"]')) markRead(i);
    });
    if (now !== current) {
      if (links[current]) links[current].removeAttribute('aria-current');
      spent[current] = (spent[current] || 0) + Date.now() - entered; entered = Date.now();
      current = now;
      if (links[now]) {
        links[now].setAttribute('aria-current', 'true');
        var top = links[now].offsetTop, box = toc;
        if (box.scrollHeight > box.clientHeight) box.scrollTop = top - box.clientHeight / 2;
      }
    }
    var left = mins.slice(Math.max(0, now)).reduce(function (a, b) { return a + b; }, 0);
    where.textContent = Math.max(1, now + 1) + '/' + heads.length + ' · ' + fill(toc.dataset.left, { m: Math.max(1, Math.round(left)) });
    prev.disabled = now <= 0; next.disabled = now >= heads.length - 1;
  }
  prev.addEventListener('click', function () { go(current - 1); });
  next.addEventListener('click', function () { go(current + 1); });

  function sheet(on) {
    toc.classList.toggle('wr-open', on); close.hidden = !on; open.setAttribute('aria-expanded', String(on));
    if (on) (links[Math.max(0, current)] || close).focus(); else open.focus({ preventScroll: true });
  }
  open.addEventListener('click', function () { sheet(!toc.classList.contains('wr-open')); });
  close.addEventListener('click', function () { sheet(false); });
  toc.addEventListener('click', function (e) { if (e.target.closest('a') && toc.classList.contains('wr-open')) sheet(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && toc.classList.contains('wr-open')) sheet(false); });
  document.addEventListener('click', function (e) {
    if (toc.classList.contains('wr-open') && !toc.contains(e.target) && !bar.contains(e.target)) { toc.classList.remove('wr-open'); close.hidden = true; open.setAttribute('aria-expanded', 'false'); }
  });

  var y = scrollY, queued = false;
  addEventListener('scroll', function () {
    if (queued) return;
    queued = true;
    requestAnimationFrame(function () {
      queued = false;
      /* The bar steps aside while reading down and returns on the way up. */
      if (Math.abs(scrollY - y) > 12) { bar.classList.toggle('wr-away', scrollY > y && scrollY > 500); y = scrollY; }
      track();
    });
  }, { passive: true });
  addEventListener('resize', track);
  new MutationObserver(track).observe(reader, { attributes: true, attributeFilter: ['hidden'] });
  track();
})();
