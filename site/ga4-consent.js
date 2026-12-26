/* CarboEvera GA4 with consent — G-16TK0KTC44.
   Google code loads ONLY after the visitor clicks Accept.
   Decline, Do Not Track, or Global Privacy Control: no Google code runs. */
(function () {
  'use strict';
  var MEASUREMENT_ID = 'G-16TK0KTC44';
  var KEY = 'ce-ga4-consent';
  var TEXT = {
    vi: {
      msg: 'Chúng tôi sử dụng cookie để mang đến trải nghiệm tốt hơn cho bạn.',
      accept: 'Chấp nhận', decline: 'Từ chối', privacy: 'Chính sách riêng tư'
    },
    en: {
      msg: 'We use cookies to give you a better experience.',
      accept: 'Accept', decline: 'Decline', privacy: 'Privacy Policy'
    },
    fr: {
      msg: 'Nous utilisons des cookies pour vous offrir une meilleure expérience.',
      accept: 'Accepter', decline: 'Refuser', privacy: 'Politique de confidentialité'
    }
  };

  function locale() {
    var lang = (document.documentElement.lang || '').slice(0, 2).toLowerCase();
    if (TEXT[lang]) return lang;
    var m = location.pathname.match(/^\/(vi|en|fr)\//);
    return m ? m[1] : 'en';
  }
  function stored() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }
  function save(v) {
    try { localStorage.setItem(KEY, v); } catch (e) { /* ignore */ }
  }
  function privacySignalsOff() {
    var nav = navigator || {};
    return nav.doNotTrack === '1' || nav.globalPrivacyControl === true;
  }

  var loaded = false;
  function loadGA() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    function gtag() { window.dataLayer.push(arguments); }
    window.gtag = gtag;
    gtag('consent', 'default', {
      ad_storage: 'denied',
      ad_user_data: 'denied',
      ad_personalization: 'denied',
      analytics_storage: 'granted'
    });
    gtag('js', new Date());
    gtag('config', MEASUREMENT_ID, {
      anonymize_ip: true,
      allow_google_signals: false,
      allow_ad_personalization_signals: false
    });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + MEASUREMENT_ID;
    document.head.appendChild(s);
  }

  function banner() {
    var t = TEXT[locale()];
    var box = document.createElement('div');
    box.id = 'ce-ga4-banner';
    box.setAttribute('role', 'region');
    box.setAttribute('aria-label', t.privacy);
    box.innerHTML =
      '<style>' +
      '#ce-ga4-banner{position:fixed;left:12px;right:12px;bottom:12px;z-index:99999;max-width:480px;margin:0 auto;' +
      'background:#fff;color:#17202a;border:1px solid rgba(0,0,0,.18);border-radius:12px;padding:12px 14px;' +
      'box-shadow:0 8px 28px rgba(0,0,0,.22);font:14px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif}' +
      '#ce-ga4-banner p{margin:0 0 10px}' +
      '#ce-ga4-banner .ce-ga4-row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}' +
      '#ce-ga4-banner button{border-radius:999px;padding:7px 16px;min-height:36px;font:inherit;font-weight:600;cursor:pointer}' +
      '#ce-ga4-banner button:focus-visible,#ce-ga4-banner a:focus-visible{outline:2px solid #1b6cae;outline-offset:2px}' +
      '#ce-ga4-accept{background:#175f99;color:#fff;border:1px solid #175f99}' +
      '#ce-ga4-decline{background:transparent;color:inherit;border:1px solid rgba(0,0,0,.35)}' +
      '#ce-ga4-banner a{color:#1b6cae;padding:7px 2px}' +
      '@media (max-width:480px){#ce-ga4-banner{left:10px;right:10px;bottom:10px;padding:11px 12px}}' +
      '@media (prefers-color-scheme:dark){#ce-ga4-banner{background:#16202b;color:#eef4f9;border-color:rgba(255,255,255,.22)}' +
      '#ce-ga4-decline{border-color:rgba(255,255,255,.45)}#ce-ga4-banner a{color:#7fc0f2}}' +
      'html[data-theme="dark"] #ce-ga4-banner,html[data-theme="blue"] #ce-ga4-banner{background:#16202b;color:#eef4f9;border-color:rgba(255,255,255,.22)}' +
      'html[data-theme="dark"] #ce-ga4-decline,html[data-theme="blue"] #ce-ga4-decline{border-color:rgba(255,255,255,.45)}' +
      'html[data-theme="dark"] #ce-ga4-banner a,html[data-theme="blue"] #ce-ga4-banner a{color:#7fc0f2}' +
      'html[data-theme="white"] #ce-ga4-banner,html[data-theme="light"] #ce-ga4-banner{background:#fff;color:#17202a;border-color:rgba(0,0,0,.18)}' +
      'html[data-theme="white"] #ce-ga4-decline,html[data-theme="light"] #ce-ga4-decline{border-color:rgba(0,0,0,.35)}' +
      'html[data-theme="white"] #ce-ga4-banner a,html[data-theme="light"] #ce-ga4-banner a{color:#1b6cae}' +
      '</style>' +
      '<p></p><div class="ce-ga4-row">' +
      '<button type="button" id="ce-ga4-accept"></button>' +
      '<button type="button" id="ce-ga4-decline"></button>' +
      '<a href="/' + locale() + '/about/#privacy"></a></div>';
    box.querySelector('p').textContent = t.msg;
    box.querySelector('#ce-ga4-accept').textContent = t.accept;
    box.querySelector('#ce-ga4-decline').textContent = t.decline;
    box.querySelector('a').textContent = t.privacy;
    box.querySelector('#ce-ga4-accept').addEventListener('click', function () {
      save('granted'); box.remove(); loadGA();
    });
    box.querySelector('#ce-ga4-decline').addEventListener('click', function () {
      save('denied'); box.remove();
    });
    document.body.appendChild(box);
  }


  var PRIVACY_TEXT = {
    vi: { h: 'Chính sách riêng tư', p: 'CarboEvera dùng Google Analytics (mã đo G-16TK0KTC44) để đếm lượt truy cập và hiểu nội dung nào được đọc nhiều. Mã Google chỉ tải sau khi bạn bấm Chấp nhận; từ chối hoặc tín hiệu Do Not Track / Global Privacy Control thì mã Google không chạy. Tín hiệu quảng cáo tắt, dữ liệu không được bán.', b: 'Đặt lại lựa chọn cookie' },
    en: { h: 'Privacy Policy', p: 'CarboEvera uses Google Analytics (measurement ID G-16TK0KTC44) to count visits and understand which content is read most. Google code loads only after you click Accept; if you decline, or your browser sends Do Not Track / Global Privacy Control, no Google code runs. Advertising signals are off and data is not sold.', b: 'Reset cookie choice' },
    fr: { h: 'Politique de confidentialité', p: "CarboEvera utilise Google Analytics (identifiant G-16TK0KTC44) pour compter les visites et comprendre quels contenus sont les plus lus. Le code Google ne se charge qu'après un clic sur Accepter ; en cas de refus ou de signal Do Not Track / Global Privacy Control, aucun code Google ne s'exécute. Signaux publicitaires désactivés, données non vendues.", b: 'Réinitialiser le choix des cookies' }
  };

  function injectPrivacy() {
    if (!/^\/(vi|en|fr)\/about\/?$/.test(location.pathname)) return;
    if (document.querySelector('[data-ce-ga4-reset]')) return;
    var t = PRIVACY_TEXT[locale()];
    var sec = document.createElement('section');
    sec.id = 'privacy';
    var h = document.createElement('h2'); h.textContent = t.h;
    var para = document.createElement('p'); para.textContent = t.p;
    var btn = document.createElement('button');
    btn.type = 'button'; btn.setAttribute('data-ce-ga4-reset', ''); btn.textContent = t.b;
    sec.appendChild(h); sec.appendChild(para); sec.appendChild(btn);
    var main = document.querySelector('main');
    if (main) main.appendChild(sec); else document.body.appendChild(sec);
  }

  function bindReset() {
    var els = document.querySelectorAll('[data-ce-ga4-reset]');
    for (var i = 0; i < els.length; i++) {
      els[i].addEventListener('click', function () {
        try { localStorage.removeItem(KEY); } catch (e) { /* ignore */ }
        location.reload();
      });
    }
  }

  function init() {
    injectPrivacy();
    bindReset();
    if (privacySignalsOff()) return; /* DNT/GPC: no banner, no Google code */
    var choice = stored();
    if (choice === 'granted') { loadGA(); return; }
    if (choice === 'denied') return;
    banner();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else { init(); }
})();
