/*
 * CarboEvera privacy-first analytics SDK — schema v2 (V4.0)
 * DISABLED BY DEFAULT. With enabled:false (or per-event flags off) this SDK
 * makes ZERO network calls. No cookies, no visitor/session IDs, no
 * fingerprinting, no persistent retry queue. Raw scores/durations are
 * bucketed in the browser and never sent. All errors are swallowed
 * (fail-open): analytics must never break reading, playing, or learning.
 *
 * Usage:
 *   CEAnalytics.init({ enabled: false, endpoint: 'https://analytics.carboevera.com/collect', locale: 'en' });
 *   CEAnalytics.track('game_complete', { content_id: 'stardust-flap', score: 132, duration_ms: 45000, stars: 2, outcome: 'win' });
 *   CEAnalytics.setEnabled(false); // kill switch
 *
 * Enabling any event requires the documented privacy review + owner approval
 * (see ../docs/PRIVACY_REVIEW_CHECKLIST.md and ../event-registry.README.md).
 */
(function (global) {
  'use strict';

  /*__REGISTRY_TABLE__*/
var EVENTS = {"page_view":["site",1,["p","^[a-z0-9]+(-[a-z0-9]+)*$",64,0],{"route_type":["home","preface","library","volume","saga","read","learn","play_hub","game","about","feedback","other"],"entry_class":["direct","internal","external","unknown"]},["route_type"]],"preface_open":["read",2,["f","preface"],{"entry_point":["home","nav","read_hub","volume_page","direct","other"]},[]],"preface_complete":["read",2,["f","preface"],{"duration_bucket":["<10s","10-30s","30-60s","1-3m","3-10m","10m+"]},[]],"volume_open":["read",2,["a",["vol-000","vol-001","vol-002","vol-003","vol-004","vol-005","vol-006","vol-007","vol-008","vol-009"]],{"entry_point":["library","home","saga_page","read_hub","direct","other"]},[]],"chapter_open":["read",2,["p","^(ch-[0-9]{3}-[0-9]{3}|preview-vol-00[0-9])$",64,1],{"entry_point":["volume_page","saga_page","read_hub","resume","direct","other"],"reading_mode":["continuous","page","comic","focus"]},[]],"chapter_progress":["read",3,["p","^(ch-[0-9]{3}-[0-9]{3}|preview-vol-00[0-9])$",64,1],{"progress_bucket":["25","50","75"],"reading_mode":["continuous","page","comic","focus"]},["progress_bucket"]],"chapter_complete":["read",2,["p","^(ch-[0-9]{3}-[0-9]{3}|preview-vol-00[0-9])$",64,1],{"duration_bucket":["<10s","10-30s","30-60s","1-3m","3-10m","10m+"],"reading_mode":["continuous","page","comic","focus"]},[]],"pdf_download_click":["read",0,["p","^(ch-[0-9]{3}-[0-9]{3}|vol-00[0-9]|saga-[0-9]{3}|preface)$",64,1],{"pdf_kind":["chapter","volume","preface","activity_sheet"]},[]],"game_start":["play",0,["a",["stardust-flap","orbital-saucer-breaker","solar-flare-dash","primeval-drop","element-fusion-2048","genetic-code-breaker","gravity-slingshot","biosphere-balance","hop","puzzle","elements","time","find","earth"]],{"entry_point":["play_hub","daily_challenge","codex","volume_page","direct","other"],"challenge":["none","daily","shared_link"]},[]],"game_complete":["play",0,["a",["stardust-flap","orbital-saucer-breaker","solar-flare-dash","primeval-drop","element-fusion-2048","genetic-code-breaker","gravity-slingshot","biosphere-balance","hop","puzzle","elements","time","find","earth"]],{"score_bucket":["0","1-9","10-49","50-99","100-249","250-499","500-999","1000-2499","2500+"],"duration_bucket":["<10s","10-30s","30-60s","1-3m","3-10m","10m+"],"stars_bucket":["0","1","2","3"],"outcome":["win","game_over"]},["score_bucket","outcome"]],"game_restart":["play",0,["a",["stardust-flap","orbital-saucer-breaker","solar-flare-dash","primeval-drop","element-fusion-2048","genetic-code-breaker","gravity-slingshot","biosphere-balance","hop","puzzle","elements","time","find","earth"]],{"restart_from":["game_over","pause_menu","hud"]},[]],"game_share_click":["play",0,["a",["stardust-flap","orbital-saucer-breaker","solar-flare-dash","primeval-drop","element-fusion-2048","genetic-code-breaker","gravity-slingshot","biosphere-balance","hop","puzzle","elements","time","find","earth"]],{"share_method":["web_share","download_png","copy_link"]},["share_method"]],"science_article_open":["learn",2,["p","^(element-[a-z]{1,2}|science-[a-z0-9]+(-[a-z0-9]+)*|ch-[0-9]{3}-[0-9]{3})$",64,1],{"entry_point":["learn_hub","chapter","play_hub","element_map","direct","other"]},[]],"flashcard_flip":["learn",0,["p","^(ch-[0-9]{3}-[0-9]{3}|element-[a-z]{1,2}|deck-[a-z0-9]+(-[a-z0-9]+)*)$",64,1],{"flip_direction":["to_back","to_front"],"deck_kind":["word_treasure","element_story"]},["flip_direction"]],"discovery_card_unlock":["discover",2,["p","^(element-[a-z]{1,2}|vol-00[0-9]|carbo(-[a-z]+)?|oxy|nitro|helios|hydra|milestone-[a-z0-9]+(-[a-z0-9]+)*)$",64,1],{"unlock_kind":["element","era","character","milestone"]},["unlock_kind"]],"language_change":["site",0,["n"],{"from_locale":["en","vi","fr","other"],"to_locale":["en","vi","fr","other"],"surface":["nav_menu","gateway","settings"]},["from_locale","to_locale"]],"theme_change":["site",0,["n"],{"from_theme":["blue","light","paper","sepia","dark","system"],"to_theme":["blue","light","paper","sepia","dark","system"]},["from_theme","to_theme"]],"reading_mode_change":["read",0,["p","^(ch-[0-9]{3}-[0-9]{3}|preview-vol-00[0-9]|preface)$",64,0],{"from_mode":["continuous","page","comic","focus"],"to_mode":["continuous","page","comic","focus"]},["from_mode","to_mode"]],"feedback_open":["site",2,["p","^(ch-[0-9]{3}-[0-9]{3}|preview-vol-00[0-9]|preface|vol-00[0-9]|saga-[0-9]{3})$",64,0],{"feedback_kind":["site_feedback","passage_review"],"surface":["footer","nav","review_panel","learn_page","other"]},["feedback_kind"]]};
var LOCALES = ["en","vi","fr","other"];
/*__END_REGISTRY_TABLE__*/

  var SCHEMA_VERSION = 2;
  var MAX_BATCH = 8;
  var cfg = null;
  var queue = [];
  var seen = {};
  var sampledIn = true;
  var timer = null;

  function scoreBucket(n) {
    n = Number(n);
    if (!isFinite(n) || n < 0) return null;
    if (n === 0) return '0';
    if (n < 10) return '1-9';
    if (n < 50) return '10-49';
    if (n < 100) return '50-99';
    if (n < 250) return '100-249';
    if (n < 500) return '250-499';
    if (n < 1000) return '500-999';
    if (n < 2500) return '1000-2499';
    return '2500+';
  }

  function durationBucket(ms) {
    ms = Number(ms);
    if (!isFinite(ms) || ms < 0) return null;
    var s = ms / 1000;
    if (s < 10) return '<10s';
    if (s < 30) return '10-30s';
    if (s < 60) return '30-60s';
    if (s < 180) return '1-3m';
    if (s < 600) return '3-10m';
    return '10m+';
  }

  function eventEnabled(name) {
    if (!cfg || !cfg.enabled || !sampledIn) return false;
    if (!EVENTS[name]) return false;
    // Registry ships every event disabled; an event sends only when the
    // site config explicitly opts it in after privacy approval.
    return !!(cfg.events && cfg.events[name] === true);
  }

  function validContentId(rule, value) {
    var kind = rule[0];
    if (kind === 'n') return { ok: true, value: undefined };
    if (kind === 'f') return { ok: true, value: rule[1] };
    if (kind === 'a') {
      return rule[1].indexOf(value) >= 0 ? { ok: true, value: value } : { ok: false };
    }
    // pattern: ["p", regex, maxLen, required]
    if (value === undefined || value === null || value === '') {
      return rule[3] ? { ok: false } : { ok: true, value: undefined };
    }
    if (typeof value !== 'string' || value.length > rule[2]) return { ok: false };
    try {
      return new RegExp(rule[1]).test(value) ? { ok: true, value: value } : { ok: false };
    } catch (e) { return { ok: false }; }
  }

  function buildPayload(name, input) {
    var ev = EVENTS[name];
    var feature = ev[0], dedupCode = ev[1], rule = ev[2], props = ev[3], required = ev[4];
    input = input || {};

    var cid = validContentId(rule, input.content_id);
    if (!cid.ok) return null;

    var out = {};
    for (var prop in props) {
      if (!Object.prototype.hasOwnProperty.call(props, prop)) continue;
      var allowed = props[prop];
      var v = input[prop];
      // Raw numeric inputs are bucketed here and never leave the browser.
      if (prop === 'score_bucket' && (v === undefined) && input.score !== undefined) v = scoreBucket(input.score);
      if (prop === 'duration_bucket' && (v === undefined) && input.duration_ms !== undefined) v = durationBucket(input.duration_ms);
      if (prop === 'stars_bucket' && (v === undefined) && input.stars !== undefined) v = String(input.stars);
      if (v === undefined || v === null) {
        if (required.indexOf(prop) >= 0) return null;
        continue;
      }
      if (typeof v !== 'string' || allowed.indexOf(v) < 0) {
        if (required.indexOf(prop) >= 0) return null;
        continue; // drop invalid optional property, keep the event clean
      }
      out[prop] = v;
    }

    var locale = cfg.locale;
    if (LOCALES.indexOf(locale) < 0) locale = 'other';

    var payload = {
      schema_version: SCHEMA_VERSION,
      event_name: name,
      feature: feature,
      locale: locale,
      properties: out
    };
    if (cid.value !== undefined) payload.content_id = cid.value;

    // In-memory dedup only (page lifetime). No IDs are stored or sent.
    var key = null;
    if (dedupCode === 1) key = name;
    else if (dedupCode === 2) key = name + '|' + (cid.value || '');
    else if (dedupCode === 3) key = name + '|' + (cid.value || '') + '|' + (out.progress_bucket || '');
    if (key) {
      if (seen[key]) return null;
      seen[key] = 1;
    }
    return payload;
  }

  function send(batch) {
    var body;
    try { body = JSON.stringify({ events: batch }); } catch (e) { return; }
    try {
      var beacon = cfg.beaconImpl || (global.navigator && global.navigator.sendBeacon);
      if (beacon) {
        var blob;
        try { blob = new Blob([body], { type: 'text/plain' }); } catch (e) { blob = body; }
        if (beacon.call(global.navigator || null, cfg.endpoint, blob)) return;
      }
    } catch (e) { /* fall through to fetch */ }
    try {
      var f = cfg.fetchImpl || global.fetch;
      if (!f) return;
      var p = f(cfg.endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'text/plain' },
        body: body,
        keepalive: true,
        credentials: 'omit',
        mode: 'cors'
      });
      if (p && p.catch) p.catch(function () { /* fail-open: drop silently */ });
    } catch (e) { /* fail-open */ }
  }

  function flush() {
    try {
      if (!cfg || !cfg.enabled || queue.length === 0) return;
      var batch = queue.splice(0, MAX_BATCH);
      send(batch);
      if (queue.length > 0) schedule();
    } catch (e) { /* fail-open */ }
  }

  function schedule() {
    if (timer !== null) return;
    try {
      timer = setTimeout(function () { timer = null; flush(); }, cfg.flushMs || 5000);
      if (timer && timer.unref) timer.unref();
    } catch (e) { /* fail-open */ }
  }

  function init(config) {
    try {
      config = config || {};
      cfg = {
        enabled: config.enabled === true,
        endpoint: typeof config.endpoint === 'string' ? config.endpoint : '',
        locale: typeof config.locale === 'string' ? config.locale : 'other',
        events: config.events && typeof config.events === 'object' ? config.events : {},
        sampleRate: typeof config.sampleRate === 'number' ? config.sampleRate : 1,
        flushMs: typeof config.flushMs === 'number' ? config.flushMs : 5000,
        fetchImpl: config.fetchImpl || null,
        beaconImpl: config.beaconImpl || null
      };
      // Page-load-level sampling: a page is wholly in or out, so numerators
      // and denominators stay consistent. No per-event coin flips.
      sampledIn = Math.random() < cfg.sampleRate;
      // Respect Do Not Track / Global Privacy Control and a local opt-out.
      try {
        var nav = global.navigator || {};
        if (nav.doNotTrack === '1' || nav.globalPrivacyControl === true) cfg.enabled = false;
      } catch (e) { /* ignore */ }
      try {
        if (global.localStorage && global.localStorage.getItem('ce-analytics-optout') === '1') cfg.enabled = false;
      } catch (e) { /* storage may be unavailable; ignore */ }
      if (!cfg.endpoint) cfg.enabled = false;
      queue = [];
      seen = {};
      try {
        if (global.addEventListener) {
          global.addEventListener('pagehide', flush);
          if (global.document && global.document.addEventListener) {
            global.document.addEventListener('visibilitychange', function () {
              if (global.document.visibilityState === 'hidden') flush();
            });
          }
        }
      } catch (e) { /* ignore */ }
    } catch (e) { cfg = null; /* fail-open: stay disabled */ }
    return api;
  }

  function track(name, input) {
    try {
      if (!eventEnabled(name)) return false;
      var payload = buildPayload(name, input);
      if (!payload) return false;
      queue.push(payload);
      if (queue.length >= MAX_BATCH) flush(); else schedule();
      return true;
    } catch (e) { return false; /* fail-open: never break the page */ }
  }

  function setEnabled(on) {
    try {
      if (!cfg) return false;
      cfg.enabled = on === true && !!cfg.endpoint;
      if (!cfg.enabled) {
        queue = [];
        if (timer !== null) { clearTimeout(timer); timer = null; }
      }
      return cfg.enabled;
    } catch (e) { return false; }
  }

  var api = {
    init: init,
    track: track,
    setEnabled: setEnabled,
    flush: flush,
    scoreBucket: scoreBucket,
    durationBucket: durationBucket,
    _state: function () {
      return {
        enabled: !!(cfg && cfg.enabled),
        sampledIn: sampledIn,
        queued: queue.length,
        endpoint: cfg ? cfg.endpoint : null
      };
    }
  };

  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  global.CEAnalytics = api;
})(typeof window !== 'undefined' ? window : globalThis);
