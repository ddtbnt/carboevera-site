/* CarboEvera Design System V3.0 behaviour: two themes, grouped header
   menus, mobile drawer, site search, Academy subject filter.
   Progress keys are never touched: carboevera.reading.v1, ce-learn-v1,
   ce-activity-v1 and the reader fields of carboevera.preferences.v2. */
(function () {
  'use strict';
  var root = document.documentElement;
  var lang = (root.lang || 'en').slice(0, 2);
  if (['en', 'vi', 'fr'].indexOf(lang) < 0) lang = 'en';

  function normalizeTheme(value) {
    if (value === 'light' || value === 'white' || value === 'paper' || value === 'sepia') return 'light';
    return 'dark'; /* blue, dark, night, system and unknown keep the dark identity */
  }
  function storedTheme() {
    try {
      var prefs = JSON.parse(localStorage.getItem('carboevera.preferences.v2') || 'null');
      if (prefs && prefs.theme) return normalizeTheme(prefs.theme);
      var legacy = JSON.parse(localStorage.getItem('ce-prefs') || '{}');
      if (legacy.theme) return normalizeTheme(legacy.theme);
    } catch (e) { /* storage blocked: fall through to the painted theme */ }
    return normalizeTheme(root.dataset.theme);
  }
  function applyTheme(theme, persist) {
    theme = normalizeTheme(theme);
    root.dataset.theme = theme;
    root.dataset.themePref = theme;
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', theme === 'light' ? '#F6F9FC' : '#050B1A');
    document.querySelectorAll('[data-ce-theme-toggle]').forEach(function (btn) {
      btn.setAttribute('aria-pressed', String(theme === 'dark'));
      var label = btn.querySelector('[data-ce-theme-label]');
      if (label) label.textContent = theme === 'dark' ? btn.dataset.labelDark : btn.dataset.labelLight;
    });
    document.querySelectorAll('[data-theme-opt]').forEach(function (btn) {
      var on = normalizeTheme(btn.dataset.themeOpt) === theme && ['light', 'dark'].indexOf(btn.dataset.themeOpt) >= 0;
      btn.setAttribute('aria-checked', String(on));
    });
    if (persist) {
      try {
        var prefs = JSON.parse(localStorage.getItem('carboevera.preferences.v2') || 'null') || {};
        prefs.theme = theme; /* reader fields and every other key stay as they were */
        localStorage.setItem('carboevera.preferences.v2', JSON.stringify(prefs));
      } catch (e) { /* storage blocked */ }
      try {
        if (window.CEAnalytics) CEAnalytics.track('theme_change', { to_theme: theme, surface: 'v3_header' });
      } catch (e) { /* analytics is optional */ }
    }
  }
  applyTheme(storedTheme(), false);
  document.querySelectorAll('[data-ce-theme-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      applyTheme(root.dataset.theme === 'dark' ? 'light' : 'dark', true);
    });
  });
  window.CEV3 = { applyTheme: applyTheme, normalizeTheme: normalizeTheme };

  /* Grouped dropdowns: click, Escape, outside click, arrow keys. */
  var groups = Array.prototype.slice.call(document.querySelectorAll('.ce-v3-group,.ce-v3-langwrap'));
  function closeGroups(except) {
    groups.forEach(function (group) {
      if (group === except) return;
      group.classList.remove('open');
      var btn = group.querySelector('button[aria-expanded]');
      if (btn) btn.setAttribute('aria-expanded', 'false');
    });
  }
  groups.forEach(function (group) {
    var btn = group.querySelector('button[aria-expanded]');
    if (!btn) return;
    btn.addEventListener('click', function (event) {
      event.stopPropagation();
      var open = !group.classList.contains('open');
      closeGroups(group);
      group.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
    });
    if (group.classList.contains('ce-v3-group')) {
      var closeTimer = null;
      group.addEventListener('pointerenter', function (event) {
        if (event.pointerType === 'touch' || window.innerWidth <= 900) return;
        if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
        closeGroups(group); group.classList.add('open');
        btn.setAttribute('aria-expanded', 'true');
      });
      group.addEventListener('pointerleave', function (event) {
        if (event.pointerType === 'touch') return;
        /* Short intent delay: moving label -> full-width menu (or across
           to a neighbouring group) must not flicker; Escape and outside
           click still close immediately. */
        closeTimer = setTimeout(function () {
          group.classList.remove('open'); btn.setAttribute('aria-expanded', 'false');
        }, 140);
      });
      group.addEventListener('focusin', function () {
        closeGroups(group); group.classList.add('open');
        btn.setAttribute('aria-expanded', 'true');
      });
      group.addEventListener('focusout', function (event) {
        if (!group.contains(event.relatedTarget)) {
          group.classList.remove('open'); btn.setAttribute('aria-expanded', 'false');
        }
      });
    }
    group.addEventListener('keydown', function (event) {
      var links = Array.prototype.slice.call(group.querySelectorAll('.ce-v3-mega a,.ce-v3-menu a'));
      var index = links.indexOf(document.activeElement);
      if (event.key === 'Escape') { closeGroups(); btn.focus(); }
      else if (event.key === 'ArrowDown' && links.length) {
        event.preventDefault(); links[(index + 1) % links.length].focus();
      } else if (event.key === 'ArrowUp' && links.length) {
        event.preventDefault(); links[(index - 1 + links.length) % links.length].focus();
      }
    });
  });
  document.addEventListener('click', function () { closeGroups(); });

  /* Mobile drawer */
  var burger = document.querySelector('[data-ce-drawer-open]');
  var drawer = document.getElementById('ceV3Drawer');
  var scrim = document.getElementById('ceV3Scrim');
  function setDrawer(open) {
    if (!drawer) return;
    drawer.classList.toggle('open', open);
    drawer.setAttribute('aria-hidden', String(!open));
    if (scrim) scrim.classList.toggle('open', open);
    if (burger) burger.setAttribute('aria-expanded', String(open));
    if (open) {
      var first = drawer.querySelector('button,a,summary');
      if (first) first.focus();
    } else if (burger) burger.focus();
  }
  if (burger) burger.addEventListener('click', function () {
    setDrawer(!drawer.classList.contains('open'));
  });
  if (scrim) scrim.addEventListener('click', function () { setDrawer(false); });
  document.querySelectorAll('[data-ce-drawer-close]').forEach(function (btn) {
    btn.addEventListener('click', function () { setDrawer(false); });
  });

  /* Site search over the deploy-generated index for this language. */
  var searchBox = document.getElementById('ceV3Search');
  var searchInput = document.getElementById('ceV3SearchInput');
  var searchResults = document.getElementById('ceV3SearchResults');
  var searchStatus = document.getElementById('ceV3SearchStatus');
  var indexPromise = null;
  function fold(text) {
    return String(text || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  }
  function loadIndex() {
    if (!indexPromise) {
      indexPromise = fetch('/design-v3/search-' + lang + '.json')
        .then(function (response) { if (!response.ok) throw new Error(response.status); return response.json(); });
    }
    return indexPromise;
  }
  function renderSearch(query, entries) {
    var terms = fold(query).split(/\s+/).filter(Boolean);
    searchResults.textContent = '';
    if (!terms.length) { searchStatus.textContent = searchBox.dataset.hint || ''; return; }
    var hits = entries.filter(function (entry) {
      var haystack = fold(entry.title + ' ' + entry.description + ' ' + entry.url);
      return terms.every(function (term) { return haystack.indexOf(term) >= 0; });
    }).slice(0, 12);
    searchStatus.textContent = hits.length
      ? hits.length + ' ' + (searchBox.dataset.results || '')
      : (searchBox.dataset.empty || '');
    hits.forEach(function (entry) {
      var li = document.createElement('li');
      var a = document.createElement('a');
      a.href = entry.url;
      var b = document.createElement('b'); b.textContent = entry.title;
      var small = document.createElement('small'); small.textContent = entry.description || entry.url;
      a.appendChild(b); a.appendChild(small); li.appendChild(a); searchResults.appendChild(li);
    });
  }
  function setSearch(open) {
    if (!searchBox) return;
    searchBox.classList.toggle('open', open);
    searchBox.setAttribute('aria-hidden', String(!open));
    if (open) {
      searchStatus.textContent = searchBox.dataset.hint || '';
      loadIndex().catch(function () { searchStatus.textContent = searchBox.dataset.empty || ''; });
      if (searchInput) { searchInput.focus(); searchInput.select(); }
    }
  }
  document.querySelectorAll('[data-ce-search-open]').forEach(function (btn) {
    btn.addEventListener('click', function () { setSearch(true); });
  });
  document.querySelectorAll('[data-ce-search-close]').forEach(function (btn) {
    btn.addEventListener('click', function () { setSearch(false); });
  });
  if (searchBox) searchBox.addEventListener('click', function (event) {
    if (event.target === searchBox) setSearch(false);
  });
  if (searchInput) searchInput.addEventListener('input', function () {
    loadIndex().then(function (entries) { renderSearch(searchInput.value, entries); })
      .catch(function () { searchStatus.textContent = searchBox.dataset.empty || ''; });
  });
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') { setSearch(false); setDrawer(false); closeGroups(); }
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault(); setSearch(true);
    }
  });


  /* Explore Subjects nine-subject circle: hover/focus/touch previews in
     the centre; a single click/tap still opens the pathway. */
  var circleNodes = Array.prototype.slice.call(document.querySelectorAll('[data-ce-circle-node]'));
  var circleTitle = document.getElementById('ceCircleTitle');
  var circleInfo = document.getElementById('ceCircleInfo');
  if (circleNodes.length && circleTitle && circleInfo) {
    var circleHome = { title: circleTitle.textContent, info: circleInfo.textContent };
    function previewCircle(node) {
      circleNodes.forEach(function (n) { n.classList.toggle('is-on', n === node); });
      circleTitle.textContent = node.dataset.ceCircleLabel || circleHome.title;
      circleInfo.textContent = node.dataset.ceCircleInfo || circleHome.info;
    }
    function resetCircle() {
      circleNodes.forEach(function (n) { n.classList.remove('is-on'); });
      circleTitle.textContent = circleHome.title;
      circleInfo.textContent = circleHome.info;
    }
    circleNodes.forEach(function (node) {
      node.addEventListener('pointerenter', function () { previewCircle(node); });
      node.addEventListener('focus', function () { previewCircle(node); });
      node.addEventListener('touchstart', function () { previewCircle(node); }, { passive: true });
      node.addEventListener('pointerleave', resetCircle);
      node.addEventListener('blur', resetCircle);
    });
  }

  /* Academy subject directory filter (real metadata in data attributes). */
  var dirSearch = document.getElementById('ceDirSearch');
  var dirStatus = document.getElementById('ceDirStatus');
  var dirLevel = document.getElementById('ceDirLevel');
  var cards = Array.prototype.slice.call(document.querySelectorAll('[data-ce-subject]'));
  function filterDirectory() {
    var query = fold(dirSearch ? dirSearch.value : '');
    var status = dirStatus ? dirStatus.value : 'all';
    var level = dirLevel ? dirLevel.value : 'all';
    var shown = 0;
    cards.forEach(function (card) {
      var ok = (!query || fold(card.dataset.search).indexOf(query) >= 0) &&
        (status === 'all' || card.dataset.status === status) &&
        (level === 'all' || (card.dataset.levels || '').split(' ').indexOf(level) >= 0);
      card.hidden = !ok;
      if (ok) shown += 1;
    });
    var count = document.getElementById('ceDirCount');
    if (count) count.textContent = shown + ' / ' + cards.length;
  }
  [dirSearch, dirStatus, dirLevel].forEach(function (field) {
    if (field) field.addEventListener('input', filterDirectory);
    if (field) field.addEventListener('change', filterDirectory);
  });
  if (cards.length) filterDirectory();

  /* Learning Journeys tree progress. Same key as the legacy hub
     (ce-learn-v1); existing fields such as recent[] are preserved. */
  var journeyChecks = Array.prototype.slice.call(document.querySelectorAll('[data-ce-stage-check]'));
  if (journeyChecks.length) {
    var LEARN_KEY = 'ce-learn-v1';
    function loadLearn() {
      try { var v = JSON.parse(localStorage.getItem(LEARN_KEY) || 'null');
        return v && typeof v === 'object' && !Array.isArray(v) ? v : {}; }
      catch (e) { return {}; }
    }
    function saveLearn(v) { try { localStorage.setItem(LEARN_KEY, JSON.stringify(v)); } catch (e) {} }
    function paintJourney() {
      var done = journeyChecks.filter(function (box) { return box.checked; }).length;
      journeyChecks.forEach(function (box) {
        var node = box.closest('.ce-v3-tree-node');
        if (node) node.classList.toggle('is-done', box.checked);
      });
      var fill = document.getElementById('ceJourneyFill');
      var bar = document.getElementById('ceJourneyBar');
      var count = document.getElementById('ceJourneyCount');
      if (fill) fill.style.width = (done / journeyChecks.length * 100) + '%';
      if (bar) bar.setAttribute('aria-valuenow', String(done));
      if (count) count.textContent = done + '/' + journeyChecks.length;
    }
    var saved = loadLearn();
    var completed = Array.isArray(saved.completedStages) ? saved.completedStages : [];
    journeyChecks.forEach(function (box) {
      box.checked = completed.indexOf(box.value) >= 0;
      box.addEventListener('change', function () {
        var v = loadLearn();
        v.completedStages = journeyChecks.filter(function (b) { return b.checked; })
          .map(function (b) { return b.value; });
        saveLearn(v); paintJourney();
      });
    });
    var reset = document.getElementById('ceJourneyReset');
    if (reset) reset.addEventListener('click', function () {
      journeyChecks.forEach(function (box) { box.checked = false; });
      var v = loadLearn(); v.completedStages = []; saveLearn(v); paintJourney();
    });
    paintJourney();
    /* Keep the legacy recent-learning history working from the two frames. */
    document.addEventListener('click', function (event) {
      var a = event.target.closest && event.target.closest('main a[href]');
      if (!a) return;
      var h = a.getAttribute('href');
      if (!/^\/(en|vi|fr)\/(learn|wiki)\//.test(h) ||
          /^\/(en|vi|fr)\/learn\/(\?|#|$)/.test(h)) return;
      var v = loadLearn();
      var card = a.closest('article');
      var hd = card && card.querySelector('h3');
      var t = (hd ? hd.textContent : a.textContent).replace(/\s+/g, ' ').replace(/[→▶]/g, '').trim();
      var rec = Array.isArray(v.recent) ? v.recent.filter(function (x) { return x && x.href !== h; }) : [];
      rec.unshift({ href: h, title: t, ts: Date.now() });
      v.recent = rec.slice(0, 6); saveLearn(v);
    }, true);
  }
})();
