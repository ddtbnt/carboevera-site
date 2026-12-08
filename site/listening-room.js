(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const data = JSON.parse($('audio-catalogue').textContent);
  const tracks = data.tracks;
  const audio = $('chapter-narration');
  const book = $('book'), saga = $('saga'), search = $('search');
  const status = $('listen-status'), play = $('play'), seek = $('seek');
  const speed = $('speed'), sleep = $('sleep');
  const format = seconds => Number.isFinite(seconds) ? `${Math.floor(seconds / 60)}:${String(Math.floor(seconds % 60)).padStart(2, '0')}` : '—:—';
  const get = key => { try { return localStorage.getItem(key); } catch { return null; } };
  const set = (key, value) => { try { localStorage.setItem(key, String(value)); } catch { /* Playback works without storage. */ } };
  let current = tracks.find(t => t.listen === location.pathname) || tracks[0];
  let visible = 20, deadline = 0, timeout = 0, lastSaved = 0;
  let restored = false, seeking = false;
  const key = () => `carboevera:listen:${current.src}`;
  const nextTrack = () => tracks[tracks.indexOf(current) + 1];

  function save() {
    if (!current || !audio || !Number.isFinite(audio.duration)) return;
    set(key(), audio.ended || audio.duration - audio.currentTime < 2 ? 0 : audio.currentTime);
  }
  function cancelTimer() { clearTimeout(timeout); timeout = 0; deadline = 0; }
  function checkTimer() {
    if (!deadline || Date.now() < deadline) return false;
    cancelTimer(); audio.pause(); sleep.value = '0';
    status.textContent = 'Paused by the sleep timer. Good night.';
    return true;
  }
  function clock() {
    if (!seeking) seek.value = audio.currentTime || 0;
    $('elapsed').textContent = format(audio.currentTime || 0);
    $('duration').textContent = format(audio.duration);
    seek.setAttribute('aria-valuetext', `${format(Number(seek.value))} of ${format(audio.duration)}`);
  }
  function transport() {
    play.textContent = audio.paused ? (audio.currentTime > 0 ? 'Resume chapter' : 'Play chapter') : 'Pause';
    play.setAttribute('aria-label', audio.paused ? 'Play ' + current.title : 'Pause ' + current.title);
    if ('mediaSession' in navigator) {
      try { navigator.mediaSession.playbackState = audio.paused ? 'paused' : 'playing'; } catch { /* Optional API. */ }
    }
  }
  async function start() {
    if (checkTimer()) return;
    const requested = current;
    try { status.textContent = 'Loading your chapter…'; await audio.play(); }
    catch { if (current === requested) { status.textContent = 'Playback could not start. Press play to try again.'; transport(); } }
  }
  function media() {
    if (!('mediaSession' in navigator)) return;
    try {
      if ('MediaMetadata' in window) navigator.mediaSession.metadata = new MediaMetadata({
        title: current.title, artist: 'CarboEvera', album: `Book ${current.book_number} · Saga ${current.saga_number}`
      });
      const handlers = {
        play: start, pause: () => audio.pause(),
        seekbackward: event => jump(-(event.seekOffset || 15)),
        seekforward: event => jump(event.seekOffset || 15),
        seekto: event => { if (Number.isFinite(audio.duration) && Number.isFinite(event.seekTime)) audio.currentTime = Math.max(0, Math.min(audio.duration, event.seekTime)); },
        nexttrack: nextTrack() ? () => select(nextTrack(), true) : null
      };
      Object.entries(handlers).forEach(([name, handler]) => { try { navigator.mediaSession.setActionHandler(name, handler); } catch { /* Browser-specific support. */ } });
    } catch { /* Native audio remains available on older browsers. */ }
  }
  function jump(seconds) {
    if (Number.isFinite(audio.duration)) audio.currentTime = Math.max(0, Math.min(audio.duration, audio.currentTime + seconds));
  }
  function select(track, shouldPlay = false, historyMode = 'push') {
    if (!track) return;
    if (current && restored) save();
    audio.pause(); current = track; restored = false;
    audio.src = track.src; // preload=none: selecting a chapter does not download its audio.
    $('track-title').textContent = track.title;
    $('chapter-number').textContent = `CHAPTER ${track.number}`;
    $('read-link').href = track.read;
    const context = $('track-context'); context.replaceChildren();
    [[`/en/ages/${track.book.toLowerCase()}/`, `Book ${track.book_number} · ${track.book_title}`],
     [`/en/sagas/${track.saga.toLowerCase()}/`, `Saga ${track.saga_number} · ${track.saga_title}`]].forEach(([href, label], i) => {
      if (i) context.append(document.createTextNode(' / '));
      const link = document.createElement('a'); link.href = href; link.textContent = label; context.append(link);
    });
    const position = Math.max(0, Number(get(key())) || 0);
    $('elapsed').textContent = format(position); $('duration').textContent = format(track.duration);
    seek.value = 0; seek.max = 0; seek.disabled = true;
    $('back').disabled = $('forward').disabled = true;
    play.textContent = position > 0 ? 'Resume chapter' : 'Play chapter';
    play.setAttribute('aria-label', 'Play ' + track.title);
    status.textContent = position > 0 ? `Saved at ${format(position)}. Press play to continue.` : 'Press play when you are ready.';
    $('next-options').hidden = !nextTrack();
    book.value = track.book; populateSagas(track.saga); renderList(); media();
    if (historyMode) {
      if (historyMode === 'push') history.pushState(null, '', track.listen);
      document.querySelector('link[rel=canonical]').href = 'https://carboevera.com' + location.pathname;
      document.title = `${track.title} · Listen | CarboEvera`;
    }
    if (shouldPlay) start();
  }
  function populateSagas(selected = '') {
    const entry = data.books.find(b => b.id === book.value);
    saga.replaceChildren(new Option('All Sagas in this Book', ''));
    entry.sagas.forEach(s => saga.add(new Option(`Saga ${s.number} · ${s.title}`, s.id)));
    saga.value = selected;
    visible = 20; search.value = '';
  }
  function renderList() {
    const query = search.value.trim().toLocaleLowerCase('en');
    const found = tracks.filter(t => t.book === book.value && (!saga.value || t.saga === saga.value) && t.title.toLocaleLowerCase('en').includes(query));
    $('library-count').textContent = found.length ? `${found.length} complete audio ${found.length === 1 ? 'chapter' : 'chapters'}` : 'No complete audio chapters here yet.';
    const list = $('chapters'); list.replaceChildren();
    found.slice(0, visible).forEach(track => {
      const item = document.createElement('li'), link = document.createElement('a'), label = document.createElement('small');
      link.href = track.listen; label.textContent = `SAGA ${track.saga_number} · CHAPTER ${track.number}`;
      link.append(label, document.createTextNode(track.title + (track.duration ? ` · ${format(track.duration)}` : '')));
      if (track === current) link.setAttribute('aria-current', 'page');
      link.addEventListener('click', event => {
        if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault(); if (track !== current) select(track); $('play').focus();
      });
      item.append(link); list.append(item);
    });
    $('more').hidden = found.length <= visible;
  }
  data.books.forEach(b => book.add(new Option(`Book ${b.number} · ${b.title}`, b.id)));
  book.value = current ? current.book : data.books[0].id;
  populateSagas(current ? current.saga : ''); renderList();
  $('library-controls').hidden = false;
  $('library').open = matchMedia('(min-width: 900px)').matches;
  book.addEventListener('change', () => { populateSagas(); renderList(); });
  saga.addEventListener('change', () => { visible = 20; renderList(); });
  search.addEventListener('input', () => { visible = 20; renderList(); });
  $('more').addEventListener('click', () => { visible += 20; renderList(); });
  $('browse-library').addEventListener('click', event => {
    event.preventDefault(); $('library').open = true;
    $('library').scrollIntoView({block:'start'}); book.focus({preventScroll:true});
  });
  if (!audio || !current) return;
  $('back-to-player').addEventListener('click', event => {
    event.preventDefault(); $('track-title').scrollIntoView({block:'start'}); play.focus({preventScroll:true});
  });
  const savedSpeed = get('carboevera:listen:speed');
  if (['0.75', '1', '1.25', '1.5'].includes(savedSpeed)) speed.value = savedSpeed;
  speed.addEventListener('change', () => { audio.playbackRate = Number(speed.value); set('carboevera:listen:speed', speed.value); });
  sleep.addEventListener('change', () => {
    cancelTimer();
    if (sleep.value === 'end') status.textContent = 'Playback will stop at the end of this chapter.';
    else if (Number(sleep.value)) {
      deadline = Date.now() + Number(sleep.value) * 60000;
      timeout = setTimeout(checkTimer, Number(sleep.value) * 60000);
      status.textContent = `Playback will pause in ${sleep.value} minutes.`;
    } else status.textContent = 'Sleep timer off.';
  });
  play.addEventListener('click', () => audio.paused ? start() : audio.pause());
  $('back').addEventListener('click', () => jump(-15));
  $('forward').addEventListener('click', () => jump(15));
  seek.addEventListener('input', () => { seeking = true; $('elapsed').textContent = format(Number(seek.value)); });
  seek.addEventListener('change', () => { if (Number.isFinite(audio.duration)) audio.currentTime = Number(seek.value); seeking = false; clock(); });
  $('next').addEventListener('click', () => select(nextTrack(), true));
  audio.addEventListener('loadedmetadata', () => {
    const position = Number(get(key()));
    if (!restored && position > 0 && position < audio.duration - 2) audio.currentTime = position;
    restored = true; audio.playbackRate = Number(speed.value);
    seek.max = audio.duration; seek.disabled = false;
    $('back').disabled = $('forward').disabled = false; clock();
  });
  audio.addEventListener('timeupdate', () => {
    checkTimer(); clock();
    if (Date.now() - lastSaved > 5000) {
      lastSaved = Date.now(); save();
      if ('mediaSession' in navigator && Number.isFinite(audio.duration) && audio.duration > 0) {
        try { navigator.mediaSession.setPositionState({duration:audio.duration, position:audio.currentTime, playbackRate:audio.playbackRate}); } catch { /* Optional API. */ }
      }
    }
  });
  audio.addEventListener('playing', () => { if (!checkTimer()) status.textContent = 'Now playing.'; transport(); });
  audio.addEventListener('pause', () => {
    save(); transport();
    if (['Now playing.', 'Buffering… playback will continue when ready.'].includes(status.textContent)) status.textContent = 'Paused. Your place is saved.';
  });
  audio.addEventListener('seeked', save);
  audio.addEventListener('waiting', () => { status.textContent = 'Buffering… playback will continue when ready.'; });
  audio.addEventListener('error', () => { status.textContent = 'Audio could not load. Check your connection and try play again.'; audio.controls = true; transport(); });
  audio.addEventListener('ended', () => {
    save();
    if ($('auto-next').checked && sleep.value !== 'end' && nextTrack() && !checkTimer()) select(nextTrack(), true);
    else { cancelTimer(); sleep.value = '0'; status.textContent = 'Chapter complete. Thank you for listening.'; transport(); }
  });
  window.addEventListener('pagehide', save);
  document.addEventListener('visibilitychange', () => { if (document.hidden) save(); checkTimer(); });
  window.addEventListener('popstate', () => { const target = tracks.find(t => t.listen === location.pathname) || tracks[0]; if (target !== current) select(target, false, 'replace'); });
  select(current, false, location.pathname === '/en/listen/' ? null : 'replace');
  $('enhanced-player').hidden = false;
  audio.controls = false;
})();
