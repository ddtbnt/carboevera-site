/* CarboEvera analytics — single activation point. Activated
   2026-12-03 by owner decision. Aggregate-only, no cookies,
   no identifiers, raw IP never stored. */
window.CE_ANALYTICS_CONFIG={enabled:true,endpoint:"https://carboevera-analytics-collector.carboevera.workers.dev/collect",events:{"page_view":true,"preface_open":true,"preface_complete":true,"volume_open":true,"chapter_open":true,"chapter_progress":true,"chapter_complete":true,"pdf_download_click":true,"game_start":true,"game_complete":true,"game_restart":true,"game_share_click":true,"science_article_open":true,"flashcard_flip":true,"discovery_card_unlock":true,"language_change":true,"theme_change":true,"reading_mode_change":true,"feedback_open":true},sampleRate:1};
/* GA4 consent loader (G-16TK0KTC44): banner VI/EN/FR; Google code loads
   only after Accept. Decline/DNT/GPC run no Google code. Loaded here so
   every page that already includes analytics gets the banner even when
   the deploy-time injector (tools/apply_ga4.py) has not run. */
(function(){if(window.__ceGa4Loader)return;window.__ceGa4Loader=true;var s=document.createElement('script');s.src='/ga4-consent.js';s.defer=true;(document.head||document.documentElement).appendChild(s);})();
