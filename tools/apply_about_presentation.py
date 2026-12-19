#!/usr/bin/env python3
"""Restyle current CarboEvera About pages after owner-supplied HTML.

Presentation only: every existing main-content element is moved, never rewritten.
Site chrome/header/footer, Inter/Fraunces, 78%/92% frame and Blue/White/Dark
theme variables stay canonical. Idempotent: pages already carrying .ce-about
are left untouched.
"""
from copy import deepcopy
from pathlib import Path
import re
from lxml import html, etree

ROOT = Path(__file__).resolve().parents[1]  # repository root
LANGS = ('vi', 'en', 'fr')

UI = {
    'vi': {
        'cta_primary': 'Bắt đầu khám phá →', 'cta_secondary': 'Đọc câu chuyện',
        'nav_label': 'Mục lục trang Giới thiệu',
        'nav': ['Nền tảng', 'Bản đồ tri thức', 'Carbo', 'Hệ sinh thái', 'Phương pháp', 'Di sản', 'Tầm nhìn', 'Giá trị', 'Mọi thế hệ'],
        'alt': [
            'Cậu bé Carbo với đôi cánh và áo lá bay phía trên đường chân trời xanh của Trái Đất giữa vũ trụ đầy sao và tinh vân',
            'Cậu bé Carbo quỳ trên mỏm đá phủ rêu giữa bầu trời đêm đầy sao, dùng kính lúp nghiên cứu mầm cây, hóa thạch cúc đá, tinh thể thạch anh và hướng kính thiên văn về phía các vì sao',
            'Bức tranh minh họa di sản tri thức chung nối liền đài thiên văn phương Đông cổ đại với học giả, trẻ em và đài thiên văn hiện đại dưới bầu trời sao',
        ],
    },
    'en': {
        'cta_primary': 'Start exploring →', 'cta_secondary': 'Read the story',
        'nav_label': 'About page contents',
        'nav': ['Foundation', 'Knowledge map', 'Carbo', 'Ecosystem', 'Method', 'Heritage', 'Vision', 'Values', 'Every generation'],
        'alt': [
            'Carbo, a winged boy in a leaf tunic, flying above Earth’s blue horizon amid a star-filled universe and nebulae',
            'Carbo kneeling on a mossy rock beneath a starry night sky, using a magnifying glass to study a seedling, an ammonite fossil and quartz crystals beside a telescope',
            'An illustration of humanity’s shared heritage of knowledge linking an ancient East Asian observatory with scholars, children and a modern observatory beneath the stars',
        ],
    },
    'fr': {
        'cta_primary': 'Commencer l’exploration →', 'cta_secondary': 'Lire le récit',
        'nav_label': 'Sommaire de la page À propos',
        'nav': ['Fondement', 'Carte du savoir', 'Carbo', 'Écosystème', 'Méthode', 'Héritage', 'Vision', 'Valeurs', 'Toutes générations'],
        'nav_alt': None,
        'alt': [
            'Carbo, garçon ailé en tunique de feuilles, volant au-dessus de l’horizon bleu de la Terre dans un univers étoilé et des nébuleuses',
            'Carbo agenouillé sur un rocher couvert de mousse sous un ciel nocturne étoilé, étudiant à la loupe une jeune pousse, une ammonite fossile et des cristaux de quartz près d’un télescope',
            'Illustration de l’héritage commun du savoir reliant un ancien observatoire d’Asie de l’Est à des savants, des enfants et un observatoire moderne sous les étoiles',
        ],
    },
}

ASSETS = [
    ('about-hero-carbo-earth', 'eager'),
    ('about-carbo-explorer', 'lazy'),
    ('about-shared-knowledge', 'lazy'),
]

CREED_GRID = {
    'vi': '<div class="ce-about-creed-grid"><article class="ce-about-creed-card"><header><span class="is-num">01 · Triết lý</span><span class="is-en">CarboEvera Believes</span></header><p class="is-intro">Đây là niềm tin và động lực cốt lõi, trả lời câu hỏi: Vì sao CarboEvera tồn tại và hành trình này được dẫn dắt bởi điều gì?</p><p class="is-brand"><strong>CARBOEVERA</strong></p><ul><li>Khoa học là nền tảng.</li><li>Trí tò mò là khởi đầu.</li><li>Tình yêu là động lực.</li><li>Vũ trụ là nơi biến khát vọng khám phá trở thành di sản.</li></ul><p class="is-tagline"><em>From Matter to Life, From Earth to the Universe.</em></p><p>Bốn câu này có trình tự rất tự nhiên:</p><ul class="is-notes"><li>Khoa học xác lập nền tảng nhận thức.</li><li>Trí tò mò khơi mở hành trình.</li><li>Tình yêu tạo động lực gắn kết và cống hiến.</li><li>Khát vọng khám phá hướng đến những giá trị vượt qua một cá nhân hay thế hệ.</li></ul></article><article class="ce-about-creed-card"><header><span class="is-num">02 · Tầm nhìn</span><span class="is-en">CarboEvera Aspires To</span></header><p class="is-intro">Đây là hình ảnh tương lai mà CarboEvera muốn hướng đến, trả lời câu hỏi: CarboEvera muốn trở thành một hệ sinh thái như thế nào và muốn đóng góp giá trị gì cho nhân loại?</p><ul><li>Ngôn ngữ giản dị.</li><li>Tầm nhìn phổ quát.</li><li>Tư duy trong sáng.</li><li>Trí tuệ sâu sắc.</li><li>Khát vọng vô tận.</li></ul><p>Hướng đến một không gian tri thức rộng mở, nơi con người thuộc mọi thế hệ và nền văn hóa có thể cùng học hỏi, thấu hiểu và khám phá những chân trời mới.</p><p>Năm vế này có thể hiểu theo năm phương diện:</p><dl><div><dt>Ngôn ngữ giản dị</dt><dd>Tri thức dễ tiếp cận</dd></div><div><dt>Tầm nhìn phổ quát</dt><dd>Tri thức vượt qua ranh giới văn hóa và thế hệ</dd></div><div><dt>Tư duy trong sáng</dt><dd>Nhận thức khách quan, logic và phản biện</dd></div><div><dt>Trí tuệ sâu sắc</dt><dd>Hiểu bản chất, kết nối và vận dụng tri thức</dd></div><div><dt>Khát vọng vô tận</dt><dd>Không ngừng học hỏi và khám phá</dd></div></dl></article></div>',
    'en': '<div class="ce-about-creed-grid"><article class="ce-about-creed-card"><header><span class="is-num">01 · Philosophy</span><span class="is-en">CarboEvera Believes</span></header><p class="is-intro">This is the core belief and driving force, answering the question: Why does CarboEvera exist, and what guides this journey?</p><p class="is-brand"><strong>CARBOEVERA</strong></p><ul><li>Science is the foundation.</li><li>Curiosity is the beginning.</li><li>Love is the driving force.</li><li>The universe is where the aspiration to explore is turned into a legacy.</li></ul><p class="is-tagline"><em>From Matter to Life, From Earth to the Universe.</em></p><p>These four lines follow a natural sequence:</p><ul class="is-notes"><li>Science establishes the foundation of knowledge.</li><li>Curiosity opens the journey.</li><li>Love creates the driving force for connection and dedication.</li><li>The aspiration to explore reaches toward values beyond a single individual or generation.</li></ul></article><article class="ce-about-creed-card"><header><span class="is-num">02 · Vision</span><span class="is-en">CarboEvera Aspires To</span></header><p class="is-intro">This is the future CarboEvera aspires to, answering the question: What kind of ecosystem does CarboEvera want to become, and what value does it want to contribute to humanity?</p><ul><li>Simple language.</li><li>Universal vision.</li><li>Clear thinking.</li><li>Deep wisdom.</li><li>Endless aspiration.</li></ul><p>Toward an open space of knowledge where people of every generation and culture can learn, understand, and explore new horizons together.</p><p>These five facets can be understood across five dimensions:</p><dl><div><dt>Simple language</dt><dd>Knowledge that is easy to access</dd></div><div><dt>Universal vision</dt><dd>Knowledge beyond cultural and generational boundaries</dd></div><div><dt>Clear thinking</dt><dd>Objective, logical, and critical understanding</dd></div><div><dt>Deep wisdom</dt><dd>Understanding essence, connections, and the application of knowledge</dd></div><div><dt>Endless aspiration</dt><dd>Never ceasing to learn and explore</dd></div></dl></article></div>',
    'fr': '<div class="ce-about-creed-grid"><article class="ce-about-creed-card"><header><span class="is-num">01 · Philosophie</span><span class="is-en">CarboEvera Believes</span></header><p class="is-intro">C’est la conviction et la force motrice essentielles, qui répondent à la question : pourquoi CarboEvera existe-t-il, et qu’est-ce qui guide ce voyage ?</p><p class="is-brand"><strong>CARBOEVERA</strong></p><ul><li>La science est le fondement.</li><li>La curiosité est le commencement.</li><li>L’amour est la force motrice.</li><li>L’univers est le lieu qui transforme l’aspiration à explorer en héritage.</li></ul><p class="is-tagline"><em>From Matter to Life, From Earth to the Universe.</em></p><p>Ces quatre phrases suivent un ordre très naturel :</p><ul class="is-notes"><li>La science établit le fondement de la connaissance.</li><li>La curiosité ouvre le voyage.</li><li>L’amour crée la force motrice du lien et du dévouement.</li><li>L’aspiration à explorer tend vers des valeurs qui dépassent un individu ou une génération.</li></ul></article><article class="ce-about-creed-card"><header><span class="is-num">02 · Vision</span><span class="is-en">CarboEvera Aspires To</span></header><p class="is-intro">C’est l’avenir auquel CarboEvera aspire, qui répond à la question : quel écosystème CarboEvera veut-il devenir, et quelle valeur veut-il apporter à l’humanité ?</p><ul><li>Un langage simple.</li><li>Une vision universelle.</li><li>Une pensée claire.</li><li>Une sagesse profonde.</li><li>Une aspiration infinie.</li></ul><p>Vers un espace de savoir ouvert, où les personnes de toutes les générations et de toutes les cultures peuvent apprendre, comprendre et explorer ensemble de nouveaux horizons.</p><p>Ces cinq volets peuvent se comprendre selon cinq dimensions :</p><dl><div><dt>Un langage simple</dt><dd>Un savoir facile d’accès</dd></div><div><dt>Une vision universelle</dt><dd>Un savoir au-delà des frontières culturelles et générationnelles</dd></div><div><dt>Une pensée claire</dt><dd>Une compréhension objective, logique et critique</dd></div><div><dt>Une sagesse profonde</dt><dd>Comprendre l’essence, les liens et l’application du savoir</dd></div><div><dt>Une aspiration infinie</dt><dd>Ne jamais cesser d’apprendre et d’explorer</dd></div></dl></article></div>',
}

CSS = r'''
/* About presentation after owner-supplied HTML, mapped to canonical site
   Inter/Fraunces, --ce-content-width (78% desktop / 92% mobile), and the
   exactly-three Blue/White/Dark theme variables from reader.css. */
.ce-about{--about-radius:22px;--about-shadow:0 18px 44px rgba(0,0,0,.18);overflow:hidden}
.ce-about .ce-about-wrap{width:var(--ce-content-width);margin:0 auto}
.ce-about p{margin:0 0 1.05em}
.ce-about a:not(.btn):not(.ce-about-nav a){text-underline-offset:.16em}
.ce-about-hero{position:relative;isolation:isolate;min-height:min(760px,calc(100svh - 76px));display:flex;align-items:center;color:#fff;background:#071622}
.ce-about-hero-media{position:absolute;inset:0;z-index:-2}
.ce-about-hero-media img{width:100%;height:100%;object-fit:cover;object-position:68% 38%}
.ce-about-hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(4,18,34,.94) 0%,rgba(5,25,46,.82) 42%,rgba(5,25,46,.24) 76%,rgba(5,25,46,.12) 100%),linear-gradient(0deg,rgba(4,18,34,.72),transparent 48%)}
.ce-about-hero-inner{padding:clamp(64px,9vw,118px) 0 clamp(54px,8vw,96px)}
.ce-about-hero-copy{max-width:760px}
.ce-about .ce-about-hero .eyebrow{color:#F4C86B;margin:0 0 14px}
.ce-about-hero h1{font-family:var(--font-display);font-size:clamp(2.7rem,6vw,5.2rem);line-height:1.02;margin:0 0 .28em;color:#fff}
.ce-about-hero h2{font-family:var(--font-display);font-size:clamp(1.45rem,3vw,2.35rem);line-height:1.28;margin:0 0 .8em;color:#fff;max-width:17em}
.ce-about-hero .ce-about-lede{font-size:clamp(1.05rem,1.7vw,1.28rem);line-height:1.72;color:rgba(255,255,255,.92);max-width:42em}
.ce-about-hero .ce-about-lede a{color:#7DE3FC}
.ce-about-cta{display:flex;flex-wrap:wrap;gap:14px;margin-top:30px}
.ce-about-hero .btn-ghost{background:rgba(4,18,34,.42);border-color:rgba(255,255,255,.72);color:#fff;backdrop-filter:blur(6px)}
.ce-about-nav{position:sticky;top:76px;z-index:30;background:color-mix(in srgb,var(--canvas) 88%,transparent);backdrop-filter:blur(14px);border-bottom:1px solid var(--border)}
.ce-about-nav-inner{display:flex;gap:8px;overflow-x:auto;padding:12px 0;scrollbar-width:thin}
.ce-about-nav a{flex:0 0 auto;color:var(--text);text-decoration:none;font-size:.92rem;font-weight:700;padding:.55rem .9rem;border:1px solid var(--border);border-radius:999px;background:var(--surface)}
.ce-about-nav a:hover{color:var(--link);border-color:var(--link)}
.ce-about-section{padding:clamp(58px,8vw,104px) 0;scroll-margin-top:150px}
.ce-about-section.is-alt{background:color-mix(in srgb,var(--surface) 58%,var(--canvas));border-top:1px solid var(--border);border-bottom:1px solid var(--border)}
.ce-about-head{max-width:980px;margin-bottom:clamp(30px,4vw,52px)}
.ce-about-kicker{display:inline-flex;align-items:center;gap:12px;color:var(--gold2);font-size:.82rem;font-weight:800;letter-spacing:.24em;text-transform:uppercase;margin-bottom:14px}
html[data-theme="blue"] .ce-about-kicker{color:#2DD4EE}
.ce-about-kicker::before{content:"";width:34px;height:2px;background:currentColor}
.ce-about-head h2{font-family:var(--font-display);font-size:clamp(2rem,4vw,3.35rem);line-height:1.16;color:var(--heading);margin:0}
.ce-about-prose{max-width:none}
.ce-about-prose>p{color:var(--text);max-width:980px}
.ce-about-prose>p:last-child{margin-bottom:0}
.ce-about-intro-grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(300px,.75fr);gap:clamp(28px,5vw,72px);align-items:start}
.ce-about-question{font-family:var(--font-display);font-size:clamp(1.3rem,2.3vw,1.8rem);line-height:1.55;background:var(--surface);border:1px solid var(--border);border-left:6px solid var(--gold2);border-radius:0 var(--about-radius) var(--about-radius) 0;padding:clamp(24px,3vw,38px);box-shadow:var(--about-shadow)}
.ce-about-quote{font-family:var(--font-display);font-size:clamp(1.35rem,2.6vw,2rem);line-height:1.5;color:var(--heading);border-left:4px solid var(--gold2);padding:.35em 0 .35em 1em;margin:1.6em 0 0;max-width:980px}
.ce-about-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin:34px 0}
.ce-about-cards.is-five{grid-template-columns:repeat(5,minmax(0,1fr))}
.ce-about-cards.is-two{grid-template-columns:repeat(2,minmax(0,1fr))}
.ce-about-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--about-radius);padding:clamp(22px,2.4vw,32px);box-shadow:0 12px 32px rgba(0,0,0,.10);min-width:0}
.ce-about-card:hover{border-color:color-mix(in srgb,var(--link) 65%,var(--border));transform:translateY(-3px)}
.ce-about-card{transition:transform .2s ease,border-color .2s ease}
.ce-about-card-num{font-family:var(--font-display);font-weight:700;color:var(--gold2);letter-spacing:.12em;margin-bottom:18px}
html[data-theme="blue"] .ce-about-card-num{color:#2DD4EE}
.ce-about-card h3,.ce-about-card .ce-about-card-title{font-family:var(--font-display);font-size:1.28rem;line-height:1.32;color:var(--heading);margin:0 0 .65em}
.ce-about-card p{font-size:.98rem;line-height:1.68;color:var(--text-muted);margin:0}
.ce-about-card p+p{margin-top:.8em}
.ce-about-list{list-style:none;padding:0}
.ce-about-list li{font-size:.98rem;line-height:1.66;color:var(--text-muted)}
.ce-about-list li strong{color:var(--heading)}
.ce-about-chain{display:flex;flex-wrap:wrap;align-items:stretch;gap:10px;margin:34px 0;padding:clamp(20px,3vw,34px);background:var(--surface);border:1px solid var(--border);border-radius:var(--about-radius);box-shadow:var(--about-shadow)}
.ce-about-chain strong{display:contents}
.ce-about-node{display:inline-flex;align-items:center;justify-content:center;text-align:center;flex:1 1 118px;padding:.85rem .7rem;border-radius:14px;background:var(--surface-raised);border:1px solid var(--border);color:var(--heading);font-weight:800;line-height:1.3}
.ce-about-arrow{display:inline-flex;align-items:center;color:var(--gold2);font-weight:800}
.ce-about-split{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(30px,5vw,72px);align-items:start}
.ce-about-split.is-reverse{grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr)}
.ce-about-art{position:sticky;top:170px;margin:0;border-radius:var(--about-radius);overflow:hidden;border:1px solid var(--border);box-shadow:var(--about-shadow);background:var(--surface)}
.ce-about-art img{width:100%;height:auto;display:block;aspect-ratio:16/9;object-fit:cover}
.ce-about-art figcaption{font-size:.88rem;line-height:1.55;color:var(--text-muted);padding:14px 18px;background:var(--surface)}
.ce-about-story-groups{display:grid;gap:20px}
.ce-about-final{position:relative;isolation:isolate;text-align:center;color:#fff;background:radial-gradient(900px 520px at 50% -10%,rgba(45,212,238,.28),transparent 60%),linear-gradient(160deg,#082272,#05070B 72%);padding:clamp(72px,10vw,128px) 0}
.ce-about-final::before{content:"";position:absolute;inset:0;z-index:-1;background-image:radial-gradient(2px 2px at 14% 22%,rgba(255,255,255,.65),transparent),radial-gradient(1.5px 1.5px at 32% 68%,rgba(255,255,255,.45),transparent),radial-gradient(2px 2px at 78% 28%,rgba(244,200,107,.75),transparent),radial-gradient(1.5px 1.5px at 88% 72%,rgba(255,255,255,.5),transparent),radial-gradient(1px 1px at 56% 18%,rgba(255,255,255,.55),transparent)}
.ce-about-final .ce-about-head{margin-inline:auto}
.ce-about-final .ce-about-head h2{color:#fff}
.ce-about-final .ce-about-prose{margin-inline:auto;color:rgba(255,255,255,.88)}
.ce-about-final .ce-about-prose>p{margin-inline:auto}
.ce-about-final .ce-about-prose>p{color:rgba(255,255,255,.88)}
.ce-about-final a{color:#7DE3FC}
.ce-about-creed{max-width:780px;margin:48px auto 0;padding:34px 24px;border-top:1px solid rgba(255,255,255,.24);border-bottom:1px solid rgba(255,255,255,.24)}
.ce-about-creed p{margin:0 0 .65em}
.ce-about-creed .is-brand{font-family:var(--font-display);font-size:1.15rem;font-weight:700;letter-spacing:.32em;text-transform:uppercase;color:#F4C86B}
.ce-about-creed .is-line{font-family:var(--font-display);font-size:clamp(1.15rem,2.2vw,1.5rem);line-height:1.55;color:#fff}
.ce-about-creed .is-tagline{font-style:italic;letter-spacing:.06em;color:#F4C86B}
.ce-about-creed .is-motto{font-weight:700;color:rgba(255,255,255,.92)}
.ce-about-creed-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin:48px auto 0;text-align:left}
.ce-about-creed-card{background:rgba(8,34,52,.72);border:1px solid rgba(255,255,255,.22);border-radius:var(--about-radius);padding:clamp(24px,3vw,38px);box-shadow:0 18px 44px rgba(0,0,0,.28);min-width:0}
.ce-about-creed-card>header{display:flex;justify-content:space-between;align-items:baseline;gap:16px;border-bottom:1px solid rgba(244,200,107,.45);padding-bottom:16px;margin-bottom:20px}
.ce-about-creed-card>header .is-num{font-family:var(--font-display);font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#F4C86B}
.ce-about-creed-card>header .is-en{font-style:italic;color:rgba(255,255,255,.72);text-align:right}
.ce-about-creed-card p{color:rgba(255,255,255,.88);line-height:1.68;margin:0 0 1em}
.ce-about-creed-card .is-intro{color:rgba(255,255,255,.78)}
.ce-about-creed-card .is-brand{font-family:var(--font-display);font-size:1rem;font-weight:700;letter-spacing:.32em;text-transform:uppercase;color:#F4C86B;margin:1.2em 0 .8em}
.ce-about-creed-card ul{list-style:none;padding:0;margin:0 0 1.1em}
.ce-about-creed-card li{position:relative;font-family:var(--font-display);font-size:clamp(1.08rem,1.8vw,1.32rem);line-height:1.5;color:#fff;padding-left:1.15em;margin-bottom:.55em}
.ce-about-creed-card li::before{content:"";position:absolute;left:0;top:.62em;width:.42em;height:.42em;border-radius:50%;background:#F4C86B}
.ce-about-creed-card .is-tagline{font-style:italic;letter-spacing:.05em;color:#F4C86B}
.ce-about-creed-card .is-notes li,.ce-about-creed-card dl div{font-family:inherit;font-size:.98rem;line-height:1.66;color:rgba(255,255,255,.82)}
.ce-about-creed-card .is-notes li::before{top:.58em;width:.34em;height:.34em}
.ce-about-creed-card dl{margin:0}
.ce-about-creed-card dl div{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:14px;padding:.55em 0;border-top:1px solid rgba(255,255,255,.14)}
.ce-about-creed-card dt{font-weight:700;color:#fff}
.ce-about-creed-card dd{margin:0}
@media(max-width:820px){.ce-about-creed-grid{grid-template-columns:1fr}.ce-about-creed-card>header .is-num{white-space:nowrap;letter-spacing:.1em;font-size:.92rem}.ce-about-creed-card>header .is-en{font-size:.92rem}}
.ce-about-privacy{padding:clamp(48px,7vw,80px) 0}
.ce-about-privacy .panel{max-width:980px;margin:0 auto!important}
.ce-about hr{display:none}
@media(max-width:1180px){.ce-about-cards.is-five{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:980px){
 .ce-about-intro-grid,.ce-about-split,.ce-about-split.is-reverse{grid-template-columns:1fr}
 .ce-about-art{position:static}
 .ce-about-cards{grid-template-columns:repeat(2,minmax(0,1fr))}
 .ce-about-hero{min-height:auto}
 .ce-about-hero::after{background:linear-gradient(180deg,rgba(4,18,34,.88),rgba(4,18,34,.72) 58%,rgba(4,18,34,.94))}
 .ce-about-hero-media img{object-position:64% 38%}
 .ce-about-nav{top:0}
}
@media(max-width:640px){
 .ce-about-cards,.ce-about-cards.is-five,.ce-about-cards.is-two{grid-template-columns:1fr}
 .ce-about-section{padding:52px 0;scroll-margin-top:118px}
 .ce-about-hero-inner{padding:58px 0 52px}
 .ce-about-hero h1{font-size:2.65rem}
 .ce-about-chain{gap:8px}.ce-about-node{flex-basis:calc(50% - 24px)}.ce-about-arrow{font-size:.9rem}
 .ce-about-cta .btn{width:100%;text-align:center}
}
@media(prefers-reduced-motion:reduce){.ce-about-card{transition:none}.ce-about-card:hover{transform:none}}
'''


def el(tag, cls=None, text=None, **attrs):
    node = etree.Element(tag, {k.replace('_', '-'): str(v) for k, v in attrs.items() if v is not None})
    if cls:
        node.set('class', cls)
    if text is not None:
        node.text = text
    return node


def picture(lang, idx, cls=''):
    name, loading = ASSETS[idx]
    pic = el('picture', cls)
    source = el('source', type='image/webp', srcset=f'/about-assets/{name}.webp')
    img = el('img', src=f'/about-assets/{name}.jpg', alt=UI[lang]['alt'][idx],
             width='1344', height='756', loading=loading,
             decoding='async', fetchpriority='high' if idx == 0 else None)
    pic.append(source); pic.append(img)
    return pic


def is_strong_title(node):
    return (node.tag == 'p' and len(node) == 1 and node[0].tag == 'strong'
            and not (node.text or '').strip() and not (node[0].tail or '').strip()
            and len(node.text_content().strip()) <= 95
            and '→' not in node.text_content())


def card_from_pair(title_node, body_nodes, number):
    card = el('article', 'ce-about-card')
    card.append(el('div', 'ce-about-card-num', f'{number:02d}', aria_hidden='true'))
    title = deepcopy(title_node)
    title.tag = 'h3'
    title.attrib.clear(); title.set('class', 'ce-about-card-title')
    # unwrap the sole <strong>, preserving any links inside it
    strong = title[0]
    title.text = strong.text
    for child in list(strong):
        title.append(child)
    title.remove(strong)
    card.append(title)
    for node in body_nodes:
        card.append(deepcopy(node))
    return card


def group_strong_cards(nodes):
    """Group consecutive strong-title + following paragraph(s) into cards.
    Returns (new_nodes, grouped_count). Only used where structure is known."""
    out, i, grouped = [], 0, 0
    while i < len(nodes):
        if is_strong_title(nodes[i]) and i + 1 < len(nodes) and nodes[i+1].tag == 'p' and not is_strong_title(nodes[i+1]):
            body = [nodes[i+1]]; j = i + 2
            # A second body paragraph belongs to the card only when the next
            # item is another card title or the group is known to end here;
            # handled by caller slicing, so keep one paragraph per card.
            grouped += 1
            out.append(('__CARD__', nodes[i], body))
            i = j
        else:
            out.append(nodes[i]); i += 1
    return out, grouped


def render_grouped(nodes, start_number=1):
    grouped, count = group_strong_cards(nodes)
    if count < 2:
        return [deepcopy(n) for n in nodes]
    out, cards, number = [], [], start_number
    def flush():
        nonlocal cards
        if cards:
            grid = el('div', 'ce-about-cards')
            for c in cards: grid.append(c)
            out.append(grid); cards = []
    for item in grouped:
        if isinstance(item, tuple):
            cards.append(card_from_pair(item[1], item[2], number)); number += 1
        else:
            flush(); out.append(deepcopy(item))
    flush()
    return out


def list_cards(node):
    grid = el('div', 'ce-about-cards is-five' if len(node) == 5 else 'ce-about-cards')
    for i, li in enumerate(node, 1):
        card = el('article', 'ce-about-card')
        card.append(el('div', 'ce-about-card-num', f'{i:02d}', aria_hidden='true'))
        ul = el('ul', 'ce-about-list'); ul.append(deepcopy(li)); card.append(ul)
        grid.append(card)
    return grid


def chain_visual(node):
    text = node.text_content().strip()
    parts = [p.strip() for p in text.split('→')]
    if len(parts) < 4:
        return deepcopy(node)
    # Preserve exact wording/order; arrows remain as visible separators.
    wrap = el('p', 'ce-about-chain')
    strong = el('strong')
    for i, part in enumerate(parts):
        if i:
            strong.append(el('span', 'ce-about-arrow', ' → ', aria_hidden='true'))
        strong.append(el('span', 'ce-about-node', part))
    wrap.append(strong)
    return wrap


def section_shell(number, heading, body_nodes, alt=False, final=False):
    sec = el('section', 'ce-about-final' if final else 'ce-about-section' + (' is-alt' if alt else ''),
             id=f'about-{number}' if isinstance(number, int) else f'about-{number}')
    wrap = el('div', 'ce-about-wrap')
    head = el('div', 'ce-about-head')
    if isinstance(number, int):
        head.append(el('div', 'ce-about-kicker', f'{number:02d}', aria_hidden='true'))
    h = deepcopy(heading); h.attrib.clear(); head.append(h); wrap.append(head)
    prose = el('div', 'ce-about-prose')
    for node in body_nodes:
        prose.append(node)
    wrap.append(prose); sec.append(wrap)
    return sec


def transform(lang):
    src = ROOT / 'site' / lang / 'about' / 'index.html'
    doc = html.parse(str(src))
    root = doc.getroot()
    main = root.xpath('//main')[0]
    if main.xpath('.//*[contains(concat(" ",normalize-space(@class)," ")," ce-about ")]'):
        return None
    wrap = main.xpath('./section/div')[0]
    children = [c for c in wrap if isinstance(c.tag, str)]

    # Split: eyebrow+h1+subtitle+lede | intro rest | numbered h2 sections | final
    h1_i = next(i for i, c in enumerate(children) if c.tag == 'h1')
    eyebrow = children[h1_i - 1] if h1_i else None
    h1, subtitle, lede = children[h1_i], children[h1_i+1], children[h1_i+2]
    rest = children[h1_i+3:]
    sections = []  # (heading, [nodes])
    intro_nodes, current = [], None
    for node in rest:
        if node.tag == 'h2':
            current = (node, []); sections.append(current)
        elif current is None:
            intro_nodes.append(node)
        else:
            current[1].append(node)
    # intro_nodes should be empty because subtitle is first h2; guard anyway
    # subtitle h2 was consumed into hero; sections = 1..9 + final
    assert len(sections) == 10, (lang, len(sections))
    intro_body = intro_nodes
    numbered = sections[:9]
    final_heading, final_body = sections[9]

    new_main = el('main', id='main')
    article = el('article', 'ce-about')
    style = el('style'); style.text = CSS; article.append(style)

    # HERO (subtitle heading is the intro h2; keep h1 + h2 + lede verbatim)
    hero = el('section', 'ce-about-hero')
    media = el('div', 'ce-about-hero-media'); media.append(picture(lang, 0)); hero.append(media)
    hero_wrap = el('div', 'ce-about-wrap ce-about-hero-inner')
    copy = el('div', 'ce-about-hero-copy')
    if eyebrow is not None:
        e = deepcopy(eyebrow); e.attrib.clear(); e.set('class', 'eyebrow'); copy.append(e)
    h = deepcopy(h1); h.attrib.clear(); copy.append(h)
    sub = deepcopy(subtitle); sub.attrib.clear(); copy.append(sub)
    lead = deepcopy(lede); lead.attrib.clear(); lead.set('class', 'ce-about-lede'); copy.append(lead)
    cta = el('div', 'ce-about-cta')
    a1 = el('a', 'btn btn-gold', UI[lang]['cta_primary'], href=f'/{lang}/learn/')
    a2 = el('a', 'btn btn-ghost', UI[lang]['cta_secondary'], href=f'/{lang}/read/')
    cta.append(a1); cta.append(a2); copy.append(cta)
    hero_wrap.append(copy); hero.append(hero_wrap); article.append(hero)

    # Anchor nav (UI labels only)
    nav = el('nav', 'ce-about-nav', aria_label=UI[lang]['nav_label'])
    nav_inner = el('div', 'ce-about-wrap ce-about-nav-inner')
    for i, label in enumerate(UI[lang]['nav'], 1):
        nav_inner.append(el('a', None, label, href=f'#about-{i}'))
    nav.append(nav_inner); article.append(nav)

    # INTRO remainder: question panel + prose, closing strong as quote
    intro = [n for n in intro_body if n.tag != 'hr']
    # intro[0]=begin-with-question, [1]=questions, [2]=journey, [3]=story,
    # [4]=not only story, [5]=space, [6]=closing strong
    intro_sec = el('section', 'ce-about-section')
    iw = el('div', 'ce-about-wrap')
    grid = el('div', 'ce-about-intro-grid')
    left = el('div', 'ce-about-prose')
    for n in intro[:2]:
        c = deepcopy(n)
        if n is intro[1]: c.set('class', 'ce-about-question')
        left.append(c)
    right = el('div', 'ce-about-prose')
    for n in intro[2:-1]:
        right.append(deepcopy(n))
    grid.append(left); grid.append(right); iw.append(grid)
    if intro:
        q = deepcopy(intro[-1]); q.attrib.clear(); q.set('class', 'ce-about-quote'); iw.append(q)
    intro_sec.append(iw); article.append(intro_sec)

    # NUMBERED SECTIONS
    for idx, (heading, body) in enumerate(numbered, 1):
        body = [n for n in body if n.tag != 'hr']
        rendered = []
        if idx == 1:
            for n in body:
                if n.tag in ('ul', 'ol'):
                    rendered.append(list_cards(n))
                elif n is body[-1]:
                    q = deepcopy(n); q.attrib.clear(); q.set('class', 'ce-about-quote'); rendered.append(q)
                else:
                    rendered.append(deepcopy(n))
            article.append(section_shell(idx, heading, rendered, alt=False))
        elif idx == 2:
            # prose until chain, chain visual, prose, 6 domain cards, closing prose
            chain_i = next(i for i, n in enumerate(body) if '→' in n.text_content())
            first_card = next(i for i, n in enumerate(body) if is_strong_title(n))
            for n in body[:chain_i]: rendered.append(deepcopy(n))
            rendered.append(chain_visual(body[chain_i]))
            for n in body[chain_i+1:first_card]: rendered.append(deepcopy(n))
            # cards occupy pairs; remaining tail after last pair stays prose
            card_nodes = body[first_card:first_card+12]
            rendered.extend(render_grouped(card_nodes))
            for n in body[first_card+12:]: rendered.append(deepcopy(n))
            article.append(section_shell(idx, heading, rendered, alt=True))
        elif idx == 3:
            # split: artwork + story groups (h3 + following paras)
            sec = el('section', 'ce-about-section', id='about-3')
            w = el('div', 'ce-about-wrap')
            head = el('div', 'ce-about-head')
            head.append(el('div', 'ce-about-kicker', '03', aria_hidden='true'))
            hh = deepcopy(heading); hh.attrib.clear(); head.append(hh); w.append(head)
            split = el('div', 'ce-about-split')
            fig = el('figure', 'ce-about-art'); fig.append(picture(lang, 1))
            fig.append(el('figcaption', None, UI[lang]['alt'][1])); split.append(fig)
            groups = el('div', 'ce-about-story-groups')
            # group by h3
            cur = None
            for n in body:
                if n.tag == 'h3':
                    cur = el('article', 'ce-about-card')
                    t = deepcopy(n); t.attrib.clear(); cur.append(t); groups.append(cur)
                elif cur is not None:
                    cur.append(deepcopy(n))
                else:
                    groups.append(deepcopy(n))
            split.append(groups); w.append(split); sec.append(w); article.append(sec)
        elif idx == 4:
            first_card = next(i for i, n in enumerate(body) if is_strong_title(n))
            for n in body[:first_card]: rendered.append(deepcopy(n))
            rendered.extend(render_grouped(body[first_card:first_card+12]))
            for n in body[first_card+12:]:
                c = deepcopy(n)
                if c.tag == 'h3': c.attrib.clear(); c.set('class', 'ce-about-card-title')
                if n is body[-1] and n.tag == 'p':
                    c.attrib.clear(); c.set('class', 'ce-about-quote')
                rendered.append(c)
            article.append(section_shell(idx, heading, rendered, alt=True))
        elif idx == 5:
            for n in body:
                rendered.append(list_cards(n) if n.tag in ('ul', 'ol') else deepcopy(n))
            article.append(section_shell(idx, heading, rendered, alt=False))
        elif idx == 6:
            sec = el('section', 'ce-about-section is-alt', id='about-6')
            w = el('div', 'ce-about-wrap')
            head = el('div', 'ce-about-head')
            head.append(el('div', 'ce-about-kicker', '06', aria_hidden='true'))
            hh = deepcopy(heading); hh.attrib.clear(); head.append(hh); w.append(head)
            split = el('div', 'ce-about-split is-reverse')
            prose = el('div', 'ce-about-prose')
            for j, n in enumerate(body):
                c = deepcopy(n)
                if j == len(body) - 1:
                    c.attrib.clear(); c.set('class', 'ce-about-quote')
                prose.append(c)
            split.append(prose)
            fig = el('figure', 'ce-about-art'); fig.append(picture(lang, 2))
            fig.append(el('figcaption', None, UI[lang]['alt'][2])); split.append(fig)
            w.append(split); sec.append(w); article.append(sec)
        elif idx == 8:
            first_card = next(i for i, n in enumerate(body) if is_strong_title(n))
            for n in body[:first_card]: rendered.append(deepcopy(n))
            rendered.extend(render_grouped(body[first_card:first_card+12]))
            for n in body[first_card+12:]: rendered.append(deepcopy(n))
            article.append(section_shell(idx, heading, rendered, alt=True))
        else:  # 7 vision, 9 generations: prose, closing strong quote where present
            for j, n in enumerate(body):
                c = deepcopy(n)
                if j == len(body) - 1 and is_strong_title(n):
                    c.attrib.clear(); c.set('class', 'ce-about-quote')
                rendered.append(c)
            article.append(section_shell(idx, heading, rendered, alt=(idx % 2 == 0)))

    # FINAL manifesto + privacy (privacy nodes trail the creed in current pages)
    final_body = [n for n in final_body if n.tag != 'hr']
    # creed = brand p + following p lines (philosophy: brand, 4 lines,
    # tagline, motto) until privacy nodes (h3/div) or end
    brand_i = next(i for i, n in enumerate(final_body)
                   if n.text_content().strip().upper() == 'CARBOEVERA')
    creed_end = brand_i + 1
    while creed_end < len(final_body) and final_body[creed_end].tag == 'p':
        creed_end += 1
    creed_nodes = final_body[brand_i:creed_end]
    privacy_nodes = final_body[creed_end:]
    rendered = [deepcopy(n) for n in final_body[:brand_i]]
    # Owner-final Philosophy/Vision two-card finale (2026-12-19), canonical
    # text in CREED_GRID; supersedes the single creed block + motto line.
    rendered.append(html.fromstring(CREED_GRID[lang]))
    article.append(section_shell('final', final_heading, rendered, final=True))
    if privacy_nodes:
        psec = el('section', 'ce-about-privacy')
        pw = el('div', 'ce-about-wrap')
        # VI already has .panel div; EN/FR have h3+p... wrap uniformly
        if len(privacy_nodes) == 1 and privacy_nodes[0].tag == 'div':
            pw.append(deepcopy(privacy_nodes[0]))
        else:
            panel = el('div', 'panel')
            for n in privacy_nodes: panel.append(deepcopy(n))
            pw.append(panel)
        psec.append(pw); article.append(psec)

    new_main.append(article)
    main.getparent().replace(main, new_main)

    # Match Wiki header: Encyclopedia + Observatory desk links (About lacked them)
    desk_labels = {'vi': ('Bách khoa tri thức', 'Tản mạn'),
                   'en': ('Encyclopedia', 'Observatory'),
                   'fr': ('Encyclopédie', 'Observatoire')}[lang]
    nav_el = root.xpath('//header//nav')[0]
    for label, href in zip(desk_labels, (f'/{lang}/wiki/', f'/{lang}/observatory/')):
        if not nav_el.xpath(f'./a[@href="{href}"]'):
            theme_wrap = nav_el.xpath('./*[contains(concat(" ",normalize-space(@class)," ")," theme-wrap ")]')
            link = el('a', 'desk', label, href=href)
            if theme_wrap: theme_wrap[0].addprevious(link)
            else: nav_el.append(link)

    # OG/Twitter image -> hero artwork
    for meta in root.xpath('//meta[@property="og:image" or @name="twitter:image"]'):
        meta.set('content', 'https://carboevera.com/about-assets/about-hero-carbo-earth.jpg')
    for meta in root.xpath('//meta[@property="og:image:alt" or @name="twitter:image:alt"]'):
        meta.set('content', UI[lang]['alt'][0])
    for meta in root.xpath('//meta[@property="og:image:width"]'):
        meta.set('content', '1344')
    for meta in root.xpath('//meta[@property="og:image:height"]'):
        meta.set('content', '756')
    head = root.xpath('//head')[0]
    preload = el('link', rel='preload', as_='image', type='image/webp',
                 href='/about-assets/about-hero-carbo-earth.webp', fetchpriority='high')
    head.append(preload)

    out = src  # transform in place; idempotent
    out.parent.mkdir(parents=True, exist_ok=True)
    data = html.tostring(root, encoding='unicode', doctype='<!DOCTYPE html>')
    out.write_text(data, encoding='utf-8')
    return out


if __name__ == '__main__':
    for lang in LANGS:
        print(lang, transform(lang))


