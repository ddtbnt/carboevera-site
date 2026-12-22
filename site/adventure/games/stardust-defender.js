/* Stardust Defender — CarboEvera. Original frame/gameplay from Thọ's HTML; colors follow the 3 site themes, board stays dark. Gameplay identical VI/EN/FR; only text differs. */
(function(){
'use strict';
var LANG=(document.documentElement.lang||'en').slice(0,2); if(['vi','en','fr'].indexOf(LANG)<0)LANG='en';
var LALL={"vi": {"subtitle": "Vệ Binh Vũ Trụ", "lore": "Thiên văn", "soundOn": "Âm thanh: BẬT", "soundOff": "Âm thanh: TẮT", "pauseP": "Tạm dừng (P)", "resumeP": "Tiếp tục (P)", "menu": "Menu", "score": "Điểm", "best": "Kỷ lục", "lives": "Mạng", "sector": "Khu vực", "badge": "ARCADE VŨ TRỤ • MÔ PHỎNG GAMEPLAY", "intro1": "Điều khiển phi thuyền, bắn hạ UFO và bảo vệ", "station": "Trạm Chỉ huy Quỹ đạo", "intro2": "trước Mẫu hạm ngoài hành tinh.", "sectorLabel": "KHU VỰC:", "play": "CHƠI NGAY", "guideBtn": "Hướng dẫn & Mẹo", "keysMove": "WASD / Mũi tên:", "fly": "Bay 360°", "fireKey": "Space / Chuột:", "fireHold": "Bắn (giữ)", "pauseKey": "P / Esc:", "pauseWord": "Tạm dừng", "restartKey": "R:", "restartWord": "Chơi lại", "tip": "Mẹo: Không đứng yên khi Blaster ngắm bắn; ưu tiên hạ Speed UFO; giữ Khiên cho wave dày hoặc Boss.", "loreTitle": "Kiến thức thiên văn (Bối cảnh tham khảo)", "lore1a": "Quỹ đạo Trái Đất & Vành đai thiên thạch:", "lore1b": "Khối đá/kim loại trôi dạt; tốc độ và khoảng cách trong game là mô phỏng arcade.", "lore2a": "Tinh vân & Sao Thổ:", "lore2b": "Đám mây khí bụi khuếch tán ánh sáng và hệ thống vành đai băng-đá đặc trưng.", "ready": "Chuẩn bị chiến đấu", "pausedTitle": "TẠM DỪNG", "pausedDesc": "Âm thanh được tắt trong lúc tạm dừng.", "resume": "Tiếp tục", "retry": "Chơi lại", "clearBadge": "Hoàn thành khu vực", "sectorTotal": "Tổng điểm khu vực", "nextSector": "KHU VỰC TIẾP THEO ▶", "endBadgeDefault": "Nhiệm vụ kết thúc", "endSubDefault": "Phi thuyền đã hết mạng phòng thủ.", "finalScore": "Điểm cuối cùng:", "bestLabel": "Kỷ lục (HI-SCORE):", "retryR": "Chơi lại (R)", "toMenu": "Về Menu", "scoreFull": "Điểm số", "bestFull": "Kỷ lục (HI-SCORE)", "wave": "Đợt (Wave)", "ufoLeft": "UFO còn lại", "weapon": "Vũ khí", "multi": "Đa tia", "shield": "Khiên", "warp": "Làm chậm", "status": "Trạng thái", "fireHoldTouch": "Giữ bắn", "off": "Tắt", "sectorWord": "KHU VỰC", "cleared": "SẠCH BÓNG", "bossWarn": "CẢNH BÁO: MẪU HẠM UFO", "waveWord": "WAVE", "incoming": "INCOMING", "waveClear": "CLEAR", "shieldBreak": "SHIELD BREAK", "stationHit": "STATION -6%", "endBadgeLose": "Hết mạng phòng thủ", "endSubLose": "Hạm đội UFO đã vượt qua tuyến phòng thủ quỹ đạo.", "endBadgeWin": "Chiến dịch hoàn tất", "endSubWin": "Bạn đã đánh bại Mẫu hạm UFO và bảo vệ thành công Trạm Chỉ huy Quỹ đạo!", "fullscreen": "Toàn màn hình", "exitFullscreen": "Thoát toàn màn hình", "boardAria": "Sân chơi Stardust Defender", "joyAria": "Cần điều khiển cảm ứng", "fireAria": "Giữ để bắn", "howTitle": "Cách chơi", "how": ["Chọn khu vực rồi bấm CHƠI NGAY. Bay bằng WASD / phím mũi tên hoặc cần cảm ứng; ngắm bằng chuột, giữ Space / click chuột hoặc nút FIRE để bắn; E dùng kỹ năng Nova, Shift tăng tốc né tránh.", "Bắn hạ mọi UFO trong từng đợt, né đạn, thiên thạch và vùng năng lượng nguy hiểm; nhặt vật phẩm để nâng vũ khí, khiên, đa tia hoặc làm chậm thời gian. Va vào các đối tượng thiên văn đang bay là nổ tàu; riêng hố đen có lực hút mạnh ngẫu nhiên khi bay gần — bị kéo vào là chết.", "Giữ Trạm Chỉ huy Quỹ đạo không bị UFO xâm nhập quá sâu, hoàn thành 5 khu vực và đánh bại Mẫu hạm UFO ở khu vực cuối.", "P / Esc tạm dừng, R chơi lại, F toàn màn hình. Trên điện thoại dùng cần cảm ứng bên trái và nút FIRE bên phải."], "howNote": "Quỹ đạo Trái Đất, vành đai thiên thạch, tinh vân và vành đai Sao Thổ là những nơi có thật; UFO và Mẫu hạm là hư cấu, còn tốc độ và khoảng cách trong game là mô phỏng arcade đơn giản hóa.", "sectors": [["Quỹ đạo Trái Đất", "Earth Orbit — Làm quen di chuyển, bắn và né UFO."], ["Vành đai Thiên thạch", "Asteroid Belt — Nhiều thiên thạch trôi và mảnh kim loại."], ["Vùng Tinh vân", "Nebula Zone — Mây khí khuếch tán làm giảm tầm nhìn."], ["Biên giới Sao Thổ", "Saturn Frontier — Trường hấp dẫn làm lệch quỹ đạo."], ["Căn cứ Ngoài hành tinh", "Alien Stronghold — Đánh bại Mẫu hạm UFO!"]], "powerups": ["Lõi năng lượng", "Khiên năng lượng", "Đa tia", "Bom Nova", "Làm chậm thời gian", "Thêm mạng"]}, "en": {"subtitle": "Guardian of the Universe", "lore": "Astronomy", "soundOn": "Sound: ON", "soundOff": "Sound: OFF", "pauseP": "Pause (P)", "resumeP": "Resume (P)", "menu": "Menu", "score": "Score", "best": "Best", "lives": "Lives", "sector": "Sector", "badge": "SPACE ARCADE • GAMEPLAY SIMULATION", "intro1": "Pilot your ship, shoot down UFOs and defend the", "station": "Orbital Command Station", "intro2": "against the alien Mothership.", "sectorLabel": "SECTOR:", "play": "PLAY NOW", "guideBtn": "Guide & Tips", "keysMove": "WASD / Arrows:", "fly": "Fly 360°", "fireKey": "Space / Mouse:", "fireHold": "Shoot (hold)", "pauseKey": "P / Esc:", "pauseWord": "Pause", "restartKey": "R:", "restartWord": "Restart", "tip": "Tip: Keep moving while a Blaster aims; take out Speed UFOs first; save your Shield for dense waves or the Boss.", "loreTitle": "Astronomy notes (background reference)", "lore1a": "Earth Orbit & the Asteroid Belt:", "lore1b": "Drifting rock and metal; speeds and distances in the game are an arcade simulation.", "lore2a": "Nebulae & Saturn:", "lore2b": "Diffuse gas-and-dust clouds that scatter light, and Saturn's signature ice-and-rock ring system.", "ready": "Get ready", "pausedTitle": "PAUSED", "pausedDesc": "Sound is muted while paused.", "resume": "Resume", "retry": "Retry", "clearBadge": "Sector complete", "sectorTotal": "Sector score", "nextSector": "NEXT SECTOR ▶", "endBadgeDefault": "Mission over", "endSubDefault": "Your ship has run out of lives.", "finalScore": "Final score:", "bestLabel": "Best (HI-SCORE):", "retryR": "Retry (R)", "toMenu": "Back to Menu", "scoreFull": "Score", "bestFull": "Best (HI-SCORE)", "wave": "Wave", "ufoLeft": "UFOs left", "weapon": "Weapon", "multi": "Multi-laser", "shield": "Shield", "warp": "Time warp", "status": "Status", "fireHoldTouch": "Hold to fire", "off": "Off", "sectorWord": "SECTOR", "cleared": "CLEAR", "bossWarn": "WARNING: UFO MOTHERSHIP", "waveWord": "WAVE", "incoming": "INCOMING", "waveClear": "CLEAR", "shieldBreak": "SHIELD BREAK", "stationHit": "STATION -6%", "endBadgeLose": "Out of lives", "endSubLose": "The UFO fleet broke through the orbital defense line.", "endBadgeWin": "Campaign complete", "endSubWin": "You defeated the UFO Mothership and saved the Orbital Command Station!", "fullscreen": "Fullscreen", "exitFullscreen": "Exit fullscreen", "boardAria": "Stardust Defender playfield", "joyAria": "Touch joystick", "fireAria": "Hold to fire", "howTitle": "How to play", "how": ["Pick a sector and press PLAY NOW. Fly with WASD / arrow keys or the touch joystick; aim with the mouse, hold Space / mouse click or the FIRE button to shoot; E triggers the Nova ability, Shift boosts to dodge.", "Shoot down every UFO in each wave, dodge bullets, asteroids and hazard zones, and collect power-ups for weapon upgrades, shields, multi-laser or time warp. Crashing into a flying astronomical object destroys your ship; a black hole also pulls with random surges when you fly close — get dragged in and you die.", "Keep UFOs from diving too deep toward the Orbital Command Station, clear all 5 sectors and defeat the UFO Mothership in the final sector.", "P / Esc pauses, R restarts, F toggles fullscreen. On phones, use the joystick on the left and the FIRE button on the right."], "howNote": "Earth orbit, the asteroid belt, nebulae and Saturn's rings are real places; the UFOs and Mothership are fiction, and speeds and distances in the game are a simplified arcade simulation.", "sectors": [["Earth Orbit", "Learn to move, shoot and dodge UFOs."], ["Asteroid Belt", "Drifting asteroids and metal fragments."], ["Nebula Zone", "Diffuse gas clouds reduce visibility."], ["Saturn Frontier", "Gravity fields bend your flight path."], ["Alien Stronghold", "Defeat the UFO Mothership!"]], "powerups": ["Energy Core", "Energy Shield", "Multi-Laser", "Nova Bomb", "Time Warp", "Extra Life"]}, "fr": {"subtitle": "Gardien de l'univers", "lore": "Astronomie", "soundOn": "Son : ACTIVÉ", "soundOff": "Son : COUPÉ", "pauseP": "Pause (P)", "resumeP": "Reprendre (P)", "menu": "Menu", "score": "Score", "best": "Record", "lives": "Vies", "sector": "Secteur", "badge": "ARCADE SPATIALE • SIMULATION DE JEU", "intro1": "Pilote ton vaisseau, abats les OVNI et défends la", "station": "Station de commandement orbitale", "intro2": "contre le Vaisseau-mère extraterrestre.", "sectorLabel": "SECTEUR :", "play": "JOUER", "guideBtn": "Guide et astuces", "keysMove": "WASD / Flèches :", "fly": "Voler à 360°", "fireKey": "Espace / Souris :", "fireHold": "Tirer (maintenir)", "pauseKey": "P / Échap :", "pauseWord": "Pause", "restartKey": "R :", "restartWord": "Recommencer", "tip": "Astuce : bouge sans cesse pendant qu'un Blaster vise ; élimine d'abord les OVNI Speed ; garde ton bouclier pour les vagues denses ou le Boss.", "loreTitle": "Notes d'astronomie (contexte de référence)", "lore1a": "Orbite terrestre et ceinture d'astéroïdes :", "lore1b": "Roches et métaux dérivants ; les vitesses et distances du jeu sont une simulation arcade.", "lore2a": "Nébuleuses et Saturne :", "lore2b": "Nuages diffus de gaz et de poussière qui dispersent la lumière, et le système d'anneaux de glace et de roche de Saturne.", "ready": "Prépare-toi au combat", "pausedTitle": "PAUSE", "pausedDesc": "Le son est coupé pendant la pause.", "resume": "Reprendre", "retry": "Rejouer", "clearBadge": "Secteur terminé", "sectorTotal": "Score du secteur", "nextSector": "SECTEUR SUIVANT ▶", "endBadgeDefault": "Mission terminée", "endSubDefault": "Ton vaisseau n'a plus de vies.", "finalScore": "Score final :", "bestLabel": "Record (HI-SCORE) :", "retryR": "Rejouer (R)", "toMenu": "Retour au menu", "scoreFull": "Score", "bestFull": "Record (HI-SCORE)", "wave": "Vague", "ufoLeft": "OVNI restants", "weapon": "Arme", "multi": "Multi-laser", "shield": "Bouclier", "warp": "Ralentissement", "status": "État", "fireHoldTouch": "Maintenir pour tirer", "off": "Arrêt", "sectorWord": "SECTEUR", "cleared": "NETTOYÉ", "bossWarn": "ALERTE : VAISSEAU-MÈRE OVNI", "waveWord": "VAGUE", "incoming": "EN APPROCHE", "waveClear": "TERMINÉE", "shieldBreak": "BOUCLIER BRISÉ", "stationHit": "STATION -6 %", "endBadgeLose": "Plus de vies", "endSubLose": "La flotte OVNI a franchi la ligne de défense orbitale.", "endBadgeWin": "Campagne terminée", "endSubWin": "Tu as vaincu le Vaisseau-mère OVNI et sauvé la Station de commandement orbitale !", "fullscreen": "Plein écran", "exitFullscreen": "Quitter le plein écran", "boardAria": "Terrain de jeu Stardust Defender", "joyAria": "Joystick tactile", "fireAria": "Maintenir pour tirer", "howTitle": "Comment jouer", "how": ["Choisis un secteur et appuie sur JOUER. Vole avec WASD / les flèches ou le joystick tactile ; vise à la souris, maintiens Espace / le clic ou le bouton FIRE pour tirer ; E déclenche Nova, Maj booste pour esquiver.", "Abats tous les OVNI de chaque vague, esquive les tirs, les astéroïdes et les zones dangereuses, et ramasse les bonus : arme améliorée, bouclier, multi-laser ou ralentissement. Percuter un objet astronomique en vol détruit ton vaisseau ; un trou noir attire aussi par sursauts aléatoires quand tu passes près — aspiré, tu meurs.", "Empêche les OVNI de plonger trop profondément vers la Station de commandement orbitale, termine les 5 secteurs et vaincs le Vaisseau-mère OVNI dans le dernier secteur.", "P / Échap met en pause, R recommence, F bascule le plein écran. Sur téléphone, utilise le joystick à gauche et le bouton FIRE à droite."], "howNote": "L'orbite terrestre, la ceinture d'astéroïdes, les nébuleuses et les anneaux de Saturne sont des lieux réels ; les OVNI et le Vaisseau-mère sont fictifs, et les vitesses et distances du jeu sont une simulation arcade simplifiée.", "sectors": [["Orbite terrestre", "Apprends à te déplacer, tirer et éviter les OVNI."], ["Ceinture d'astéroïdes", "Astéroïdes dérivants et fragments métalliques."], ["Zone de nébuleuse", "Les nuages de gaz diffus réduisent la visibilité."], ["Frontière de Saturne", "Les champs de gravité dévient ta trajectoire."], ["Bastion extraterrestre", "Bats le Vaisseau-mère OVNI !"]], "powerups": ["Noyau d'énergie", "Bouclier d'énergie", "Multi-laser", "Bombe Nova", "Ralentissement temporel", "Vie supplémentaire"]}};
var L=LALL[LANG];
var host=document.getElementById('ceGame'); if(!host)return;
var LX=({vi:{shieldBar:'Khiên / Combo',energy:'Năng lượng Nova',radar:'Radar',volume:'Âm lượng',motion:'Giảm chuyển động',contrast:'Tương phản cao',on:'BẬT',off:'TẮT',cause:{bullet:'HULL BREACH — Đạn địch xuyên vỏ tàu',asteroid:'HULL BREACH — Va chạm thiên thạch tốc độ cao',hazard:'SYSTEM OVERLOAD — Vùng năng lượng nguy hiểm',ufo:'HULL BREACH — Va chạm trực tiếp với UFO',boss:'CRITICAL DAMAGE — Mẫu hạm UFO phá hủy tàu',astro:'HULL BREACH — Va chạm với đối tượng thiên văn',blackhole:'GRAVITATIONAL CAPTURE — Hố đen nuốt phi thuyền'},bhWarn:'⚠ LỰC HÚT HỐ ĐEN!',stats:function(k,t,w){return 'Tiêu diệt: '+k+' • Sống sót: '+t+'s • Đợt: '+w;},combo:'COMBO',novaReady:'NOVA SẴN SÀNG (E)',phase:'GIAI ĐOẠN',unlock:'Đã mở khóa khu vực mới!'},
en:{shieldBar:'Shield / Combo',energy:'Nova energy',radar:'Radar',volume:'Volume',motion:'Reduce motion',contrast:'High contrast',on:'ON',off:'OFF',cause:{bullet:'HULL BREACH — Enemy fire penetrated the hull',asteroid:'HULL BREACH — High-velocity asteroid impact',hazard:'SYSTEM OVERLOAD — Hazard energy zone',ufo:'HULL BREACH — Direct UFO collision',boss:'CRITICAL DAMAGE — Mothership destroyed the ship',astro:'HULL BREACH — Collision with an astronomical object',blackhole:'GRAVITATIONAL CAPTURE — Swallowed by a black hole'},bhWarn:'⚠ BLACK HOLE GRAVITY!',stats:function(k,t,w){return 'Destroyed: '+k+' • Survived: '+t+'s • Wave: '+w;},combo:'COMBO',novaReady:'NOVA READY (E)',phase:'PHASE',unlock:'New sector unlocked!'},
fr:{shieldBar:'Bouclier / Combo',energy:'Énergie Nova',radar:'Radar',volume:'Volume',motion:'Réduire les mouvements',contrast:'Contraste élevé',on:'OUI',off:'NON',cause:{bullet:'HULL BREACH — Tir ennemi à travers la coque',asteroid:'HULL BREACH — Impact d’astéroïde à grande vitesse',hazard:'SYSTEM OVERLOAD — Zone d’énergie dangereuse',ufo:'HULL BREACH — Collision directe avec un OVNI',boss:'CRITICAL DAMAGE — Le vaisseau-mère a détruit le navire',astro:'HULL BREACH — Collision avec un objet astronomique',blackhole:'GRAVITATIONAL CAPTURE — Avalé par un trou noir'},bhWarn:'⚠ GRAVITÉ DU TROU NOIR !',stats:function(k,t,w){return 'Détruits : '+k+' • Survie : '+t+'s • Vague : '+w;},combo:'COMBO',novaReady:'NOVA PRÊT (E)',phase:'PHASE',unlock:'Nouveau secteur débloqué !'}})[LANG];
var style=document.createElement('style'); style.textContent=".sd .flex{display:flex}\n.sd .grid{display:grid}\n.sd .hidden{display:none}\n.sd .inline-flex{display:inline-flex}\n.sd .inline-block{display:inline-block}\n.sd .flex-col{flex-direction:column}\n.sd .flex-wrap{flex-wrap:wrap}\n.sd .items-center{align-items:center}\n.sd .justify-between{justify-content:space-between}\n.sd .justify-center{justify-content:center}\n.sd .grid-cols-4{grid-template-columns:repeat(4,1fr)}\n.sd .relative{position:relative}\n.sd .absolute{position:absolute}\n.sd .inset-0{inset:0}\n.sd .top-4{top:1rem}\n.sd .left-1/2{left:50%}\n.sd .-translate-x-1/2{transform:translateX(-50%)}\n.sd .z-10{z-index:10}\n.sd .z-20{z-index:20}\n.sd .overflow-hidden{overflow:hidden}\n.sd .pointer-events-none{pointer-events:none}\n.sd .cursor-pointer{cursor:pointer}\n.sd .shrink-0{flex-shrink:0}\n.sd .backdrop-blur-sm{backdrop-filter:blur(4px)}\n.sd .w-full{width:100%}\n.sd .h-full{height:100%}\n.sd .max-w-5xl{max-width:64rem}\n.sd .max-w-md{max-width:28rem}\n.sd .max-w-sm{max-width:24rem}\n.sd .max-w-xs{max-width:20rem}\n.sd .min-w-\\[165px\\]{min-width:165px}\n.sd .text-center{text-align:center}\n.sd .text-left{text-align:left}\n.sd .uppercase{text-transform:uppercase}\n.sd .tracking-wider{letter-spacing:.05em}\n.sd .tracking-widest{letter-spacing:.1em}\n.sd .leading-relaxed{line-height:1.625}\n.sd .rounded-lg{border-radius:.5rem}\n.sd .rounded-xl{border-radius:.75rem}\n.sd .rounded-full{border-radius:9999px}\n.sd .border{border:1px solid var(--border)}\n.sd .border-2{border:2px solid var(--border)}\n.sd .border-t{border-top:1px solid var(--border)}\n.sd .border-dashed{border-style:dashed}\n.sd .font-medium{font-weight:500}\n.sd .font-semibold{font-weight:600}\n.sd .font-bold{font-weight:700}\n.sd .font-extrabold{font-weight:800}\n.sd .font-black{font-weight:900}\n.sd .font-display{font-family:var(--font-display)}\n.sd .font-sans{font-family:var(--font-body)}\n.sd .font-mono{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}\n.sd .opacity-85{opacity:.85}\n.sd .transition-all{transition:all .15s ease}\n.sd .transition-transform{transition:transform .08s ease}\n.sd .duration-75{transition-duration:75ms}\n.sd .duration-150{transition-duration:150ms}\n.sd .shadow-lg{box-shadow:0 10px 25px rgba(0,0,0,.35)}\n.sd .shadow-inner{box-shadow:inset 0 2px 8px rgba(0,0,0,.45)}\n.sd .shadow-\\[0_0_10px_\\#22d3ee\\]{box-shadow:0 0 10px #22d3ee}\n.sd .bg-clip-text{-webkit-background-clip:text;background-clip:text}\n.sd .text-transparent{color:transparent}\n.sd .bg-gradient-to-r{background-image:linear-gradient(to right,var(--sd-from,#22d3ee),var(--sd-via,var(--sd-from,#22d3ee)),var(--sd-to,#fcd34d))}\n.sd .bg-gradient-to-br{background-image:linear-gradient(to bottom right,var(--sd-from,#67e8f9),var(--sd-to,#2563eb))}\n.sd .from-cyan-300{--sd-from:#67e8f9}\n.sd .from-cyan-400{--sd-from:#22d3ee}\n.sd .via-sky-200{--sd-via:#bae6fd}\n.sd .to-amber-300{--sd-to:#fcd34d}\n.sd .to-emerald-400{--sd-to:#34d399}\n.sd .to-blue-600{--sd-to:#2563eb}\n.sd .p-0{padding:0}\n.sd .p-0\\.5{padding:.125rem}\n.sd .p-1{padding:.25rem}\n.sd .p-1\\.5{padding:.375rem}\n.sd .p-2{padding:.5rem}\n.sd .p-2\\.5{padding:.625rem}\n.sd .p-3{padding:.75rem}\n.sd .p-3\\.5{padding:.875rem}\n.sd .p-4{padding:1rem}\n.sd .p-5{padding:1.25rem}\n.sd .p-6{padding:1.5rem}\n.sd .p-7{padding:1.75rem}\n.sd .p-8{padding:2rem}\n.sd .p-12{padding:3rem}\n.sd .p-16{padding:4rem}\n.sd .p-24{padding:6rem}\n.sd .p-32{padding:8rem}\n.sd .p-56{padding:14rem}\n.sd .px-0{padding-left:0;padding-right:0}\n.sd .px-0\\.5{padding-left:.125rem;padding-right:.125rem}\n.sd .px-1{padding-left:.25rem;padding-right:.25rem}\n.sd .px-1\\.5{padding-left:.375rem;padding-right:.375rem}\n.sd .px-2{padding-left:.5rem;padding-right:.5rem}\n.sd .px-2\\.5{padding-left:.625rem;padding-right:.625rem}\n.sd .px-3{padding-left:.75rem;padding-right:.75rem}\n.sd .px-3\\.5{padding-left:.875rem;padding-right:.875rem}\n.sd .px-4{padding-left:1rem;padding-right:1rem}\n.sd .px-5{padding-left:1.25rem;padding-right:1.25rem}\n.sd .px-6{padding-left:1.5rem;padding-right:1.5rem}\n.sd .px-7{padding-left:1.75rem;padding-right:1.75rem}\n.sd .px-8{padding-left:2rem;padding-right:2rem}\n.sd .px-12{padding-left:3rem;padding-right:3rem}\n.sd .px-16{padding-left:4rem;padding-right:4rem}\n.sd .px-24{padding-left:6rem;padding-right:6rem}\n.sd .px-32{padding-left:8rem;padding-right:8rem}\n.sd .px-56{padding-left:14rem;padding-right:14rem}\n.sd .py-0{padding-top:0;padding-bottom:0}\n.sd .py-0\\.5{padding-top:.125rem;padding-bottom:.125rem}\n.sd .py-1{padding-top:.25rem;padding-bottom:.25rem}\n.sd .py-1\\.5{padding-top:.375rem;padding-bottom:.375rem}\n.sd .py-2{padding-top:.5rem;padding-bottom:.5rem}\n.sd .py-2\\.5{padding-top:.625rem;padding-bottom:.625rem}\n.sd .py-3{padding-top:.75rem;padding-bottom:.75rem}\n.sd .py-3\\.5{padding-top:.875rem;padding-bottom:.875rem}\n.sd .py-4{padding-top:1rem;padding-bottom:1rem}\n.sd .py-5{padding-top:1.25rem;padding-bottom:1.25rem}\n.sd .py-6{padding-top:1.5rem;padding-bottom:1.5rem}\n.sd .py-7{padding-top:1.75rem;padding-bottom:1.75rem}\n.sd .py-8{padding-top:2rem;padding-bottom:2rem}\n.sd .py-12{padding-top:3rem;padding-bottom:3rem}\n.sd .py-16{padding-top:4rem;padding-bottom:4rem}\n.sd .py-24{padding-top:6rem;padding-bottom:6rem}\n.sd .py-32{padding-top:8rem;padding-bottom:8rem}\n.sd .py-56{padding-top:14rem;padding-bottom:14rem}\n.sd .pt-0{padding-top:0}\n.sd .pt-0\\.5{padding-top:.125rem}\n.sd .pt-1{padding-top:.25rem}\n.sd .pt-1\\.5{padding-top:.375rem}\n.sd .pt-2{padding-top:.5rem}\n.sd .pt-2\\.5{padding-top:.625rem}\n.sd .pt-3{padding-top:.75rem}\n.sd .pt-3\\.5{padding-top:.875rem}\n.sd .pt-4{padding-top:1rem}\n.sd .pt-5{padding-top:1.25rem}\n.sd .pt-6{padding-top:1.5rem}\n.sd .pt-7{padding-top:1.75rem}\n.sd .pt-8{padding-top:2rem}\n.sd .pt-12{padding-top:3rem}\n.sd .pt-16{padding-top:4rem}\n.sd .pt-24{padding-top:6rem}\n.sd .pt-32{padding-top:8rem}\n.sd .pt-56{padding-top:14rem}\n.sd .mb-0{margin-bottom:0}\n.sd .mb-0\\.5{margin-bottom:.125rem}\n.sd .mb-1{margin-bottom:.25rem}\n.sd .mb-1\\.5{margin-bottom:.375rem}\n.sd .mb-2{margin-bottom:.5rem}\n.sd .mb-2\\.5{margin-bottom:.625rem}\n.sd .mb-3{margin-bottom:.75rem}\n.sd .mb-3\\.5{margin-bottom:.875rem}\n.sd .mb-4{margin-bottom:1rem}\n.sd .mb-5{margin-bottom:1.25rem}\n.sd .mb-6{margin-bottom:1.5rem}\n.sd .mb-7{margin-bottom:1.75rem}\n.sd .mb-8{margin-bottom:2rem}\n.sd .mb-12{margin-bottom:3rem}\n.sd .mb-16{margin-bottom:4rem}\n.sd .mb-24{margin-bottom:6rem}\n.sd .mb-32{margin-bottom:8rem}\n.sd .mb-56{margin-bottom:14rem}\n.sd .mt-0{margin-top:0}\n.sd .mt-0\\.5{margin-top:.125rem}\n.sd .mt-1{margin-top:.25rem}\n.sd .mt-1\\.5{margin-top:.375rem}\n.sd .mt-2{margin-top:.5rem}\n.sd .mt-2\\.5{margin-top:.625rem}\n.sd .mt-3{margin-top:.75rem}\n.sd .mt-3\\.5{margin-top:.875rem}\n.sd .mt-4{margin-top:1rem}\n.sd .mt-5{margin-top:1.25rem}\n.sd .mt-6{margin-top:1.5rem}\n.sd .mt-7{margin-top:1.75rem}\n.sd .mt-8{margin-top:2rem}\n.sd .mt-12{margin-top:3rem}\n.sd .mt-16{margin-top:4rem}\n.sd .mt-24{margin-top:6rem}\n.sd .mt-32{margin-top:8rem}\n.sd .mt-56{margin-top:14rem}\n.sd .gap-0{gap:0}\n.sd .gap-0\\.5{gap:.125rem}\n.sd .gap-1{gap:.25rem}\n.sd .gap-1\\.5{gap:.375rem}\n.sd .gap-2{gap:.5rem}\n.sd .gap-2\\.5{gap:.625rem}\n.sd .gap-3{gap:.75rem}\n.sd .gap-3\\.5{gap:.875rem}\n.sd .gap-4{gap:1rem}\n.sd .gap-5{gap:1.25rem}\n.sd .gap-6{gap:1.5rem}\n.sd .gap-7{gap:1.75rem}\n.sd .gap-8{gap:2rem}\n.sd .gap-12{gap:3rem}\n.sd .gap-16{gap:4rem}\n.sd .gap-24{gap:6rem}\n.sd .gap-32{gap:8rem}\n.sd .gap-56{gap:14rem}\n.sd .gap-x-0{column-gap:0}\n.sd .gap-y-0{row-gap:0}\n.sd .w-0{width:0}\n.sd .h-0{height:0}\n.sd .space-y-0>*+*{margin-top:0}\n.sd .gap-x-0\\.5{column-gap:.125rem}\n.sd .gap-y-0\\.5{row-gap:.125rem}\n.sd .w-0\\.5{width:.125rem}\n.sd .h-0\\.5{height:.125rem}\n.sd .space-y-0\\.5>*+*{margin-top:.125rem}\n.sd .gap-x-1{column-gap:.25rem}\n.sd .gap-y-1{row-gap:.25rem}\n.sd .w-1{width:.25rem}\n.sd .h-1{height:.25rem}\n.sd .space-y-1>*+*{margin-top:.25rem}\n.sd .gap-x-1\\.5{column-gap:.375rem}\n.sd .gap-y-1\\.5{row-gap:.375rem}\n.sd .w-1\\.5{width:.375rem}\n.sd .h-1\\.5{height:.375rem}\n.sd .space-y-1\\.5>*+*{margin-top:.375rem}\n.sd .gap-x-2{column-gap:.5rem}\n.sd .gap-y-2{row-gap:.5rem}\n.sd .w-2{width:.5rem}\n.sd .h-2{height:.5rem}\n.sd .space-y-2>*+*{margin-top:.5rem}\n.sd .gap-x-2\\.5{column-gap:.625rem}\n.sd .gap-y-2\\.5{row-gap:.625rem}\n.sd .w-2\\.5{width:.625rem}\n.sd .h-2\\.5{height:.625rem}\n.sd .space-y-2\\.5>*+*{margin-top:.625rem}\n.sd .gap-x-3{column-gap:.75rem}\n.sd .gap-y-3{row-gap:.75rem}\n.sd .w-3{width:.75rem}\n.sd .h-3{height:.75rem}\n.sd .space-y-3>*+*{margin-top:.75rem}\n.sd .gap-x-3\\.5{column-gap:.875rem}\n.sd .gap-y-3\\.5{row-gap:.875rem}\n.sd .w-3\\.5{width:.875rem}\n.sd .h-3\\.5{height:.875rem}\n.sd .space-y-3\\.5>*+*{margin-top:.875rem}\n.sd .gap-x-4{column-gap:1rem}\n.sd .gap-y-4{row-gap:1rem}\n.sd .w-4{width:1rem}\n.sd .h-4{height:1rem}\n.sd .space-y-4>*+*{margin-top:1rem}\n.sd .gap-x-5{column-gap:1.25rem}\n.sd .gap-y-5{row-gap:1.25rem}\n.sd .w-5{width:1.25rem}\n.sd .h-5{height:1.25rem}\n.sd .space-y-5>*+*{margin-top:1.25rem}\n.sd .gap-x-6{column-gap:1.5rem}\n.sd .gap-y-6{row-gap:1.5rem}\n.sd .w-6{width:1.5rem}\n.sd .h-6{height:1.5rem}\n.sd .space-y-6>*+*{margin-top:1.5rem}\n.sd .gap-x-7{column-gap:1.75rem}\n.sd .gap-y-7{row-gap:1.75rem}\n.sd .w-7{width:1.75rem}\n.sd .h-7{height:1.75rem}\n.sd .space-y-7>*+*{margin-top:1.75rem}\n.sd .gap-x-8{column-gap:2rem}\n.sd .gap-y-8{row-gap:2rem}\n.sd .w-8{width:2rem}\n.sd .h-8{height:2rem}\n.sd .space-y-8>*+*{margin-top:2rem}\n.sd .gap-x-12{column-gap:3rem}\n.sd .gap-y-12{row-gap:3rem}\n.sd .w-12{width:3rem}\n.sd .h-12{height:3rem}\n.sd .space-y-12>*+*{margin-top:3rem}\n.sd .gap-x-16{column-gap:4rem}\n.sd .gap-y-16{row-gap:4rem}\n.sd .w-16{width:4rem}\n.sd .h-16{height:4rem}\n.sd .space-y-16>*+*{margin-top:4rem}\n.sd .gap-x-24{column-gap:6rem}\n.sd .gap-y-24{row-gap:6rem}\n.sd .w-24{width:6rem}\n.sd .h-24{height:6rem}\n.sd .space-y-24>*+*{margin-top:6rem}\n.sd .gap-x-32{column-gap:8rem}\n.sd .gap-y-32{row-gap:8rem}\n.sd .w-32{width:8rem}\n.sd .h-32{height:8rem}\n.sd .space-y-32>*+*{margin-top:8rem}\n.sd .gap-x-56{column-gap:14rem}\n.sd .gap-y-56{row-gap:14rem}\n.sd .w-56{width:14rem}\n.sd .h-56{height:14rem}\n.sd .space-y-56>*+*{margin-top:14rem}\n.sd .text-\\[9px\\]{font-size:9px}\n.sd .text-\\[10px\\]{font-size:10px}\n.sd .text-\\[11px\\]{font-size:11px}\n.sd .text-xs{font-size:.75rem}\n.sd .text-sm{font-size:.875rem}\n.sd .text-base{font-size:1rem}\n.sd .text-lg{font-size:1.125rem}\n.sd .text-xl{font-size:1.25rem}\n.sd .text-2xl{font-size:1.5rem}\n.sd .text-white{color:#fff}\n.sd .text-slate-100{color:var(--text)}\n.sd .text-slate-200{color:var(--text)}\n.sd .text-slate-300{color:var(--text)}\n.sd .text-slate-400{color:var(--text-muted)}\n.sd .text-slate-500{color:var(--text-muted)}\n.sd .text-cyan-200{color:var(--link)}\n.sd .text-cyan-300{color:var(--link)}\n.sd .text-sky-300{color:var(--link)}\n.sd .text-amber-200{color:var(--warning)}\n.sd .text-amber-300{color:var(--warning)}\n.sd .text-rose-300{color:var(--error)}\n.sd .text-rose-400{color:var(--error)}\n.sd .text-emerald-300{color:var(--success)}\n.sd .text-indigo-100{color:#e0e7ff}\n.sd .text-purple-300{color:#a855f7}\n.sd .bg-cyan-400{background:#22d3ee}\n.sd .bg-cyan-500/15{background:color-mix(in srgb,var(--link) 15%,transparent)}\n.sd .bg-slate-800{background:var(--surface-raised)}\n.sd .bg-slate-900/80{background:rgba(15,23,42,.8)}\n.sd .bg-slate-900/85{background:rgba(15,23,42,.85)}\n.sd .bg-slate-900/90{background:rgba(15,23,42,.9)}\n.sd .bg-slate-950/75{background:rgba(2,6,23,.75)}\n.sd .bg-slate-950/80{background:rgba(2,6,23,.8)}\n.sd .bg-slate-950/90{background:rgba(2,6,23,.9)}\n.sd .bg-slate-950/92{background:rgba(2,6,23,.92)}\n.sd .bg-indigo-950/75{background:rgba(30,27,75,.75)}\n.sd .border-cyan-400/30{border-color:color-mix(in srgb,var(--link) 30%,transparent)}\n.sd .border-cyan-400/35{border-color:color-mix(in srgb,var(--link) 35%,transparent)}\n.sd .border-cyan-400/40{border-color:color-mix(in srgb,var(--link) 40%,transparent)}\n.sd .border-amber-400/60{border-color:color-mix(in srgb,var(--warning) 60%,transparent)}\n.sd .border-indigo-400/35{border-color:rgba(129,140,248,.35)}\n.sd .border-slate-600/70{border-color:var(--border)}\n.sd .border-slate-700{border-color:var(--border)}\n.sd .border-slate-700/70{border-color:var(--border)}\n.sd .border-slate-700/80{border-color:var(--border)}\n.sd .border-white/70{border-color:rgba(255,255,255,.7)}\n@media (min-width:640px){.sd .sm:p-4{padding:1rem}.sd .sm:p-6{padding:1.5rem}.sd .sm:gap-2{gap:.5rem}.sd .sm:inline{display:inline}.sd .sm:text-xs{font-size:.75rem}.sd .sm:text-sm{font-size:.875rem}.sd .sm:text-base{font-size:1rem}.sd .sm:text-2xl{font-size:1.5rem}.sd .sm:text-3xl{font-size:1.875rem}.sd .sm:text-4xl{font-size:2.25rem}}\n@media (min-width:768px){.sd .md:hidden{display:none}.sd .md:flex{display:flex}.sd .md:flex-row{flex-direction:row}.sd .md:items-stretch{align-items:stretch}}\n.sd,.sd *{box-sizing:border-box}\n.sd{font-family:var(--font-body);color:var(--text);display:flex;flex-direction:column;align-items:center;width:100%}\n.sd .glass-panel{background:var(--surface);border:1px solid var(--border);box-shadow:0 10px 30px rgba(0,0,0,.18)}\n.sd .canvas-shell{position:relative;flex:1 1 auto;min-width:0;width:100%;max-width:960px;aspect-ratio:16/9;border-radius:14px;overflow:hidden;border:2px solid color-mix(in srgb,var(--link) 55%,transparent);box-shadow:0 18px 45px rgba(0,0,0,.35);background:#040711;touch-action:none;color:#f1f5f9}\n.sd canvas#sd-gameCanvas{display:block;width:100%;height:100%}\n.sd .btn-sci{background:var(--surface);border:1px solid var(--border);box-shadow:0 2px 0 rgba(0,0,0,.25);transition:transform .08s ease,border-color .12s ease}\n.sd .btn-sci:hover{border-color:var(--link)}\n.sd .btn-sci:active,.sd .btn-sci.active{transform:translateY(2px)}\n.sd .btn-launch{background:var(--action-bg);color:var(--action-text);border:1px solid color-mix(in srgb,var(--action-bg) 60%,#fff);box-shadow:0 6px 24px rgba(0,0,0,.3);transition:transform .08s ease}\n.sd .btn-launch:active{transform:translateY(2px) scale(.99)}\n.sd .touch-zone{touch-action:none;user-select:none;-webkit-user-select:none}\n/* dark board overlays keep light text in every theme */\n.sd .canvas-shell .text-slate-200{color:#e2e8f0}.sd .canvas-shell .text-slate-300{color:#cbd5e1}\n.sd .canvas-shell .text-slate-400{color:#94a3b8}.sd .canvas-shell .text-cyan-200{color:#a5f3fc}\n.sd .canvas-shell .text-cyan-300{color:#67e8f9}.sd .canvas-shell .text-amber-200{color:#fde68a}\n.sd .canvas-shell .text-amber-300{color:#fcd34d}.sd .canvas-shell .text-rose-300{color:#fda4af}\n.sd .canvas-shell .text-rose-400{color:#fb7185}.sd .canvas-shell .text-emerald-300{color:#6ee7b7}\n.sd .canvas-shell .btn-sci{background:linear-gradient(180deg,rgba(30,41,59,.95),rgba(15,23,42,.98));border-color:rgba(125,211,252,.45)}\n.sd .canvas-shell .border-slate-700,.sd .canvas-shell .border-slate-700\\/80{border-color:rgba(51,65,85,.8)}\n.sd>header,.sd .sd-main,.sd .sd-howto{max-width:1240px;width:100%}.sd .sd-howto{width:100%;max-width:1240px;margin-top:14px;background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:14px 18px;text-align:left}\n.sd .sd-howto h3{font-family:var(--font-display);color:var(--heading);margin:0 0 8px}\n.sd .sd-howto ol{margin:0 0 8px;padding-left:20px;line-height:1.65}\n.sd .sd-howto p{margin:0;color:var(--text-muted);line-height:1.65}\n/* Fullscreen / expanded: whole original frame fits exactly one viewport, no page scroll,\n   desktop/tablet/mobile (fit approach verified on Evera Escalation Lab). */\n#ceGame:fullscreen,#ceGame.sd-immersive{background:var(--bg);overflow:hidden;box-sizing:border-box;padding:calc(8px + env(safe-area-inset-top)) calc(8px + env(safe-area-inset-right)) calc(8px + env(safe-area-inset-bottom)) calc(8px + env(safe-area-inset-left))}\n#ceGame:fullscreen{width:100%;height:100%}\n#ceGame.sd-immersive{position:fixed;inset:0;z-index:9999}\n#ceGame:fullscreen .sd,#ceGame.sd-immersive .sd{height:100%;min-height:0;max-width:1600px;margin:0 auto}\n#ceGame:fullscreen .sd-howto,#ceGame.sd-immersive .sd-howto{display:none}\n#ceGame:fullscreen .sd>header,#ceGame.sd-immersive .sd>header{flex:0 0 auto;margin-bottom:6px}\n#ceGame:fullscreen .sd-main,#ceGame.sd-immersive .sd-main{flex:1 1 0;min-height:0;min-width:0;max-width:1600px;width:100%}\n#ceGame:fullscreen .canvas-shell,#ceGame.sd-immersive .canvas-shell{max-width:none;margin:auto}\n#ceGame:fullscreen .sd aside,#ceGame.sd-immersive .sd aside{height:100%;overflow:hidden}\n#ceGame:fullscreen .sd>section,#ceGame.sd-immersive .sd>section{flex:0 0 auto;margin-top:8px}\n@media (max-width:767px){\n#ceGame:fullscreen .sd>header .hidden,#ceGame.sd-immersive .sd>header .hidden{display:none}\n#ceGame:fullscreen #sd-joyBase,#ceGame.sd-immersive #sd-joyBase{width:104px;height:104px}\n#ceGame:fullscreen #sd-touchFire,#ceGame.sd-immersive #sd-touchFire{width:80px;height:80px}\n}\n.sd .sd-bar{height:7px;border-radius:99px;background:rgba(100,116,139,.35);overflow:hidden}.sd .sd-bar>i{display:block;height:100%;border-radius:99px;transition:width .12s}.sd.sd-hc .canvas-shell{filter:contrast(1.25) saturate(1.2)}.sd.sd-hc{--text:#fff;--text-muted:#e2e8f0}.sd input[type=range]{accent-color:var(--link);width:110px}\n.sd .sd-fire-float{position:absolute;right:14px;bottom:14px;z-index:30;width:84px;height:84px;border-radius:9999px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;color:#fff;font-family:var(--font-display);cursor:pointer;touch-action:none;user-select:none;-webkit-user-select:none;background:radial-gradient(circle at 32% 28%,#fda4af,#e11d48 55%,#881337);border:3px solid rgba(255,255,255,.85);box-shadow:0 10px 28px rgba(225,29,72,.55),inset 0 -8px 16px rgba(0,0,0,.35)}.sd .sd-fire-float b{font-size:17px;letter-spacing:.08em;line-height:1}\n.sd .sd-fire-float span{font-size:9px;font-family:var(--font-body);opacity:.92}\n.sd .sd-fire-float.active{transform:scale(.93);filter:brightness(1.35)}\n.sd .sd-fire-float.hidden{display:none}\n@media (max-width:640px){.sd .sd-fire-float{width:72px;height:72px;right:10px;bottom:10px}}\n\n@media (max-height:520px){\n#ceGame:fullscreen .sd>header,#ceGame.sd-immersive .sd>header{display:none}\n#ceGame:fullscreen #sd-joyBase,#ceGame.sd-immersive #sd-joyBase{width:88px;height:88px}\n#ceGame:fullscreen #sd-touchFire,#ceGame.sd-immersive #sd-touchFire{width:68px;height:68px}\n}\n"; document.head.appendChild(style);
host.innerHTML=`<div class="sd">
  <!-- Thanh điều khiển phía trên -->
  <header class="w-full max-w-5xl flex flex-wrap items-center justify-between gap-2 mb-2.5 px-1">
    <div class="flex items-center gap-2.5">
      <span class="w-2.5 h-2.5 rounded-full bg-cyan-400 shadow-[0_0_10px_#22d3ee]"></span>
      <h1 class="font-display text-sm sm:text-base font-extrabold tracking-wider text-cyan-200">
        STARDUST DEFENDER
      </h1>
      <span class="hidden sm:inline text-xs text-slate-400 font-medium">${L.subtitle}</span>
    </div>
    <div class="flex items-center gap-1.5 sm:gap-2">
      <button id="sd-btnLoreTop" type="button" class="btn-sci px-2.5 py-1.5 rounded-lg text-xs font-semibold text-amber-200 cursor-pointer">
        ${L.lore}
      </button>
      <button id="sd-btnSound" type="button" class="btn-sci px-2.5 py-1.5 rounded-lg text-xs font-semibold text-cyan-200 cursor-pointer">
        ${L.soundOn}
      </button>
      <button id="sd-btnPause" type="button" class="btn-sci px-2.5 py-1.5 rounded-lg text-xs font-semibold text-slate-100 cursor-pointer">
        ${L.pauseP}
      </button>
      <button id="sd-btnMenu" type="button" class="btn-sci px-2.5 py-1.5 rounded-lg text-xs font-semibold text-slate-200 cursor-pointer">
        ${L.menu}
      </button>
      <button id="sd-btnFullscreen" type="button" class="btn-sci px-2.5 py-1.5 rounded-lg text-xs font-semibold text-slate-200 cursor-pointer">⛶ ${L.fullscreen}</button>
    </div>
  </header>

  <!-- HUD gọn trên Mobile -->
  <div class="w-full max-w-5xl grid grid-cols-4 gap-1.5 mb-2 md:hidden text-[11px]">
    <div class="glass-panel rounded-lg px-2 py-1.5 text-center">
      <div class="text-[9px] text-slate-400 uppercase">${L.score}</div>
      <div id="sd-mScore" class="font-display font-bold text-cyan-300">0</div>
    </div>
    <div class="glass-panel rounded-lg px-2 py-1.5 text-center">
      <div class="text-[9px] text-slate-400 uppercase">${L.best}</div>
      <div id="sd-mHiScore" class="font-display font-bold text-amber-300">20000</div>
    </div>
    <div class="glass-panel rounded-lg px-2 py-1.5 text-center">
      <div class="text-[9px] text-slate-400 uppercase">${L.lives}</div>
      <div id="sd-mLives" class="font-display font-bold text-rose-300">3</div>
    </div>
    <div class="glass-panel rounded-lg px-2 py-1.5 text-center">
      <div class="text-[9px] text-slate-400 uppercase">${L.sector}</div>
      <div id="sd-mSector" class="font-display font-bold text-emerald-300">01 • W1</div>
    </div>
  </div>

  <!-- Khung chơi chính -->
  <div class="sd-main w-full flex flex-col md:flex-row items-center md:items-stretch justify-center gap-3">
    <!-- Canvas 960x540 widescreen world -->
    <div class="canvas-shell shrink-0">
      <canvas id="sd-gameCanvas" width="960" height="540" role="img" aria-label="${L.boardAria}"></canvas>
      <button id="sd-touchFire" aria-label="${L.fireAria}" type="button" class="sd-fire-float hidden"><b>FIRE</b><span>${L.fireHoldTouch}</span></button>

      <!-- OVERLAY: TITLE / MAIN MENU -->
      <div id="sd-overlayTitle" class="absolute inset-0 bg-slate-950/92 flex flex-col items-center justify-center p-4 sm:p-6 text-center z-20">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cyan-500/15 border border-cyan-400/35 text-[11px] font-semibold text-cyan-200 mb-2">
          <span>${L.badge}</span>
        </div>
        <h2 class="font-display text-2xl sm:text-4xl font-black tracking-wider text-transparent bg-clip-text bg-gradient-to-r from-cyan-300 via-sky-200 to-amber-300 mb-1.5">
          STARDUST DEFENDER
        </h2>
        <p class="text-xs sm:text-sm text-slate-300 max-w-md mb-4 leading-relaxed">
          ${L.intro1} <span class="text-cyan-300 font-semibold">${L.station}</span> ${L.intro2}
        </p>

        <!-- Chọn khu vực -->
        <div class="flex items-center gap-3 mb-4">
          <span class="text-xs text-slate-400 font-semibold">${L.sectorLabel}</span>
          <button id="sd-btnSectorPrev" type="button" class="btn-sci w-8 h-8 rounded-lg text-sm font-bold cursor-pointer">◀</button>
          <div class="min-w-[165px] px-3 py-1.5 rounded-lg bg-slate-900/90 border border-cyan-400/30">
            <div id="sd-titleSectorName" class="font-display text-xs font-bold text-amber-300">01 • ${L.sectors[0][0]}</div>
          </div>
          <button id="sd-btnSectorNext" type="button" class="btn-sci w-8 h-8 rounded-lg text-sm font-bold cursor-pointer">▶</button>
        </div>

        <div class="flex flex-wrap items-center justify-center gap-2.5 mb-5">
          <button id="sd-btnPlay" type="button" class="btn-launch px-7 py-3 rounded-xl font-display text-sm font-extrabold tracking-wider text-white cursor-pointer">
            ${L.play}
          </button>
          <button id="sd-btnToggleGuide" type="button" class="btn-sci px-4 py-3 rounded-xl text-xs font-semibold text-slate-200 cursor-pointer">
            ${L.guideBtn}
          </button>
        </div>

        <!-- Hướng dẫn ngắn -->
        <div id="sd-guideBox" class="w-full max-w-md rounded-xl bg-slate-900/85 border border-slate-700/80 p-3 text-left text-[11px] sm:text-xs text-slate-300 space-y-1.5">
          <div class="flex flex-wrap gap-x-4 gap-y-1">
            <span><strong class="text-cyan-300">${L.keysMove}</strong> ${L.fly}</span>
            <span><strong class="text-cyan-300">${L.fireKey}</strong> ${L.fireHold}</span>
            <span><strong class="text-amber-300">${L.pauseKey}</strong> ${L.pauseWord}</span>
            <span><strong class="text-emerald-300">R:</strong> ${L.retry}</span>
          </div>
          <p class="text-slate-400 text-[11px]">
            ${L.tip}
          </p>
        </div>

        <!-- Ngăn thông tin thiên văn (tùy chọn) -->
        <div id="sd-loreDrawer" class="hidden w-full max-w-md mt-2.5 rounded-xl bg-indigo-950/75 border border-indigo-400/35 p-3 text-left text-[11px] text-indigo-100 space-y-1">
          <div class="font-semibold text-amber-300">${L.loreTitle}</div>
          <p>• <strong>${L.lore1a}</strong> ${L.lore1b}</p>
          <p>• <strong>${L.lore2a}</strong> ${L.lore2b}</p>
        </div>
      </div>

      <!-- OVERLAY: READY / SECTOR INTRO -->
      <div id="sd-overlayReady" class="hidden absolute inset-0 bg-slate-950/75 flex flex-col items-center justify-center p-4 text-center z-20">
        <div class="text-xs uppercase tracking-widest text-cyan-300 font-semibold mb-1">${L.ready}</div>
        <h3 id="sd-readySectorTitle" class="font-display text-2xl sm:text-3xl font-black text-amber-300 mb-2">${L.sectorWord} 01</h3>
        <p id="sd-readySectorDesc" class="text-xs sm:text-sm text-slate-200 max-w-sm">${L.sectors[0][0]} — ${L.sectors[0][1]}</p>
      </div>

      <!-- OVERLAY: WAVE INCOMING BANNER -->
      <div id="sd-waveBanner" class="hidden absolute top-4 left-1/2 -translate-x-1/2 px-4 py-2 rounded-full bg-slate-950/90 border border-amber-400/60 shadow-lg z-10 pointer-events-none">
        <span id="sd-waveBannerText" class="font-display text-xs sm:text-sm font-bold tracking-wider text-amber-300">WAVE INCOMING</span>
      </div>

      <!-- OVERLAY: PAUSED -->
      <div id="sd-overlayPause" class="hidden absolute inset-0 bg-slate-950/70 flex flex-col items-center justify-center p-4 text-center z-20">
        <h3 class="font-display text-2xl sm:text-3xl font-black text-cyan-300 mb-2">${L.pausedTitle}</h3>
        <p class="text-xs text-slate-300 mb-5">${L.pausedDesc}</p>
        <div class="flex flex-wrap gap-2.5 justify-center">
          <button id="sd-btnResume" type="button" class="btn-launch px-5 py-2.5 rounded-xl text-xs font-bold text-white cursor-pointer">${L.resume}</button>
          <button id="sd-btnPauseRetry" type="button" class="btn-sci px-4 py-2.5 rounded-xl text-xs font-semibold text-amber-200 cursor-pointer">${L.retry}</button>
          <button id="sd-btnPauseMenu" type="button" class="btn-sci px-4 py-2.5 rounded-xl text-xs font-semibold text-slate-200 cursor-pointer">${L.menu}</button>
        </div>
        <div class="flex flex-wrap gap-2 justify-center items-center mt-4 text-[11px]">
          <button id="sd-btnMotion" type="button" class="btn-sci px-3 py-2 rounded-lg font-semibold text-slate-200 cursor-pointer"></button>
          <button id="sd-btnContrast" type="button" class="btn-sci px-3 py-2 rounded-lg font-semibold text-slate-200 cursor-pointer"></button>
          <label class="flex items-center gap-1.5 text-slate-300">${LX.volume}<input id="sd-vol" type="range" min="0" max="100" value="80"></label>
        </div>
      </div>

      <!-- OVERLAY: SECTOR CLEAR -->
      <div id="sd-overlayClear" class="hidden absolute inset-0 bg-slate-950/90 flex flex-col items-center justify-center p-5 text-center z-20">
        <div class="text-xs uppercase tracking-widest text-emerald-300 font-semibold mb-1">${L.clearBadge}</div>
        <h3 id="sd-clearTitle" class="font-display text-xl sm:text-2xl font-black text-amber-300 mb-4">${L.sectorWord} 01 ${L.cleared}</h3>
        <div class="w-full max-w-xs space-y-2 text-xs mb-5 bg-slate-900/80 border border-slate-700/80 rounded-xl p-3.5">
          <div class="flex justify-between"><span>Scout Saucer</span><span id="sd-clrScout" class="font-mono text-cyan-200">0 • 0</span></div>
          <div class="flex justify-between"><span>Speed Saucer</span><span id="sd-clrSpeed" class="font-mono text-rose-300">0 • 0</span></div>
          <div class="flex justify-between"><span>Blaster Saucer</span><span id="sd-clrBlaster" class="font-mono text-amber-300">0 • 0</span></div>
          <div class="flex justify-between"><span>Armor Saucer</span><span id="sd-clrArmor" class="font-mono text-emerald-300">0 • 0</span></div>
          <div class="border-t border-slate-700 pt-2 flex justify-between font-bold text-amber-300">
            <span>${L.sectorTotal}</span>
            <span id="sd-clrTotal">0</span>
          </div>
        </div>
        <button id="sd-btnNextSector" type="button" class="btn-launch px-6 py-3 rounded-xl font-display text-xs sm:text-sm font-bold text-white cursor-pointer">
          ${L.nextSector}
        </button>
      </div>

      <!-- OVERLAY: GAME OVER / CAMPAIGN COMPLETE -->
      <div id="sd-overlayEnd" class="hidden absolute inset-0 bg-slate-950/92 flex flex-col items-center justify-center p-5 text-center z-20">
        <div id="sd-endBadge" class="text-xs uppercase tracking-widest text-rose-400 font-semibold mb-1">${L.endBadgeDefault}</div>
        <h3 id="sd-endTitle" class="font-display text-2xl sm:text-3xl font-black text-rose-400 mb-2">GAME OVER</h3>
        <p id="sd-endSubtitle" class="text-xs sm:text-sm text-slate-300 max-w-sm mb-4">${L.endSubDefault}</p>
        <div class="bg-slate-900/85 border border-slate-700 rounded-xl px-5 py-3 mb-5 text-xs space-y-1">
          <div>${L.finalScore} <strong id="sd-endScore" class="font-display text-amber-300 text-sm">0</strong></div>
          <div>${L.bestLabel} <strong id="sd-endHiScore" class="font-display text-cyan-300 text-sm">0</strong></div>
          <div id="sd-endStats" class="text-slate-300"></div>
          <div id="sd-endCause" class="text-rose-300 font-semibold"></div>
        </div>
        <div class="flex flex-wrap gap-2.5 justify-center">
          <button id="sd-btnEndRetry" type="button" class="btn-launch px-5 py-2.5 rounded-xl font-display text-xs font-bold text-white cursor-pointer">${L.retryR}</button>
          <button id="sd-btnEndMenu" type="button" class="btn-sci px-4 py-2.5 rounded-xl text-xs font-semibold text-slate-200 cursor-pointer">${L.toMenu}</button>
        </div>
      </div>
    </div>

    <!-- HUD bên phải trên Desktop -->
    <aside class="glass-panel hidden md:flex flex-col justify-between w-56 rounded-xl p-3.5 text-xs shrink-0">
      <div class="space-y-3">
        <div>
          <div class="text-[10px] uppercase tracking-wider text-slate-400">${L.scoreFull}</div>
          <div id="sd-dScore" class="font-display text-lg font-extrabold text-cyan-300">0</div>
        </div>
        <div>
          <div class="text-[10px] uppercase tracking-wider text-slate-400">${L.bestFull}</div>
          <div id="sd-dHiScore" class="font-display text-sm font-bold text-amber-300">20000</div>
        </div>

        <div class="border-t border-slate-700/70 pt-2.5 space-y-2">
          <div class="flex items-center justify-between">
            <span class="text-slate-400">${L.lives}</span>
            <div id="sd-dLivesIcons" class="flex items-center gap-1"></div>
          </div>
          <div class="flex items-center justify-between">
            <span class="text-slate-400">${L.sector}</span>
            <span id="sd-dSector" class="font-display font-bold text-emerald-300">01 / 05</span>
          </div>
          <div class="flex items-center justify-between">
            <span class="text-slate-400">${L.wave}</span>
            <span id="sd-dWave" class="font-display font-bold text-sky-300">1 / 2</span>
          </div>
          <div class="flex items-center justify-between">
            <span class="text-slate-400">${L.ufoLeft}</span>
            <span id="sd-dUfoLeft" class="font-display font-bold text-rose-300">0</span>
          </div>
        </div>

        <div class="border-t border-slate-700/70 pt-2.5 space-y-1.5">
          <div class="flex items-center justify-between">
            <span class="text-slate-400">${L.weapon}</span>
            <span id="sd-dWeapon" class="font-display font-bold text-amber-300">LV 1</span>
          </div>
          <div class="flex items-center justify-between">
            <span class="text-slate-400">${L.multi}</span>
            <span id="sd-dMulti" class="font-semibold text-slate-500">Tắt</span>
          </div>
          <div class="flex items-center justify-between">
            <span class="text-slate-400">${L.shield}</span>
            <span id="sd-dShield" class="font-semibold text-slate-500">Tắt</span>
          </div>
          <div class="flex items-center justify-between">
            <span class="text-slate-400">${L.warp}</span>
            <span id="sd-dWarp" class="font-semibold text-slate-500">Tắt</span>
          </div>
        </div>
      </div>

      <div class="border-t border-slate-700/70 pt-2.5 space-y-1.5">
        <div class="flex items-center justify-between"><span class="text-slate-400">${LX.shieldBar}</span><span id="sd-dCombo" class="font-display font-bold text-amber-300">x1</span></div>
        <div class="sd-bar"><i id="sd-dShieldBar" style="width:0%;background:#38bdf8"></i></div>
        <div class="flex items-center justify-between"><span class="text-slate-400">${LX.energy}</span><span class="text-slate-500">E</span></div>
        <div class="sd-bar"><i id="sd-dEnergyBar" style="width:0%;background:#f472b6"></i></div>
        <div class="text-slate-400">${LX.radar}</div>
        <canvas id="sd-radar" width="196" height="70" style="width:100%;border-radius:8px;background:rgba(2,6,23,.85)"></canvas>
      </div>
      <div class="border-t border-slate-700/70 pt-2.5 text-[10px] text-slate-400 space-y-1">
        <div class="text-slate-200 font-semibold">${L.station}</div>
        <div class="w-full h-2 rounded-full bg-slate-800 overflow-hidden">
          <div id="sd-dStationBar" class="h-full bg-gradient-to-r from-cyan-400 to-emerald-400 w-full transition-all duration-150"></div>
        </div>
        <div class="flex justify-between">
          <span>${L.status}</span>
          <span id="sd-dStationText" class="text-emerald-300">100%</span>
        </div>
      </div>
    </aside>
  </div>

  <!-- Điều khiển cảm ứng cho Mobile / Tablet (ngoài vùng canvas) -->
  <section class="w-full max-w-5xl mt-3 flex md:hidden items-center justify-between px-4 touch-zone">
    <!-- Joystick ảo 8 hướng -->
    <div id="sd-joyBase" role="application" aria-label="${L.joyAria}" class="relative w-32 h-32 rounded-full bg-slate-900/90 border-2 border-cyan-400/40 shadow-inner flex items-center justify-center">
      <div class="w-16 h-16 rounded-full border border-dashed border-slate-600/70 pointer-events-none"></div>
      <div id="sd-joyKnob" class="w-12 h-12 rounded-full bg-gradient-to-br from-cyan-300 to-blue-600 border-2 border-white/70 shadow-lg pointer-events-none transition-transform duration-75"></div>
    </div>

    <div class="text-xs text-slate-400 font-semibold pr-2">FIRE ▶</div>
  </section>
  <section class="sd-howto"><h3>${L.howTitle}</h3><ol>${L.how.map(function(s){return '<li>'+s+'</li>';}).join('')}</ol><p>${L.howNote}</p></section>
</div>`;

      'use strict';

      // =========================================================
      // 1. CẤU HÌNH (GAME, UFO, SECTORS, POWERUPS)
      // =========================================================
      const GAME_CONFIG = {
        width: 960,
        height: 540,
        fixedDt: 1 / 60,
        maxDt: 0.05,
        initialLives: 3,
        maxLives: 5,
        maxPlayerBullets: 18,
        maxEnemyBullets: 28,
        maxParticles: 260,
        maxUfos: 10,
        hiScoreKey: 'stardust_defender_hi_score_v1',
        audioPrefKey: 'stardust_defender_audio_v1',
        defaultHiScore: 20000
      };

      const UFO_CONFIG = {
        SCOUT:   { name: 'Scout Saucer',   hp: 1, speed: 88,  fireCd: 2.1, bulletSpeed: 215, score: 100, radius: 15, color: '#38bdf8' },
        SPEED:   { name: 'Speed Saucer',   hp: 1, speed: 152, fireCd: 1.7, bulletSpeed: 250, score: 200, radius: 14, color: '#fb7185' },
        BLASTER: { name: 'Blaster Saucer', hp: 2, speed: 74,  fireCd: 1.35, bulletSpeed: 285, score: 300, radius: 16, color: '#fbbf24' },
        ARMOR:   { name: 'Armor Saucer',   hp: 4, speed: 56,  fireCd: 1.9, bulletSpeed: 225, score: 400, radius: 19, color: '#34d399' },
        BOMBER:  { name: 'Bomber Saucer',  hp: 3, speed: 46,  fireCd: 2.6, bulletSpeed: 200, score: 450, radius: 20, color: '#a78bfa' },
        INTERCEPTOR: { name: 'Interceptor', hp: 1, speed: 215, fireCd: 2.4, bulletSpeed: 260, score: 350, radius: 13, color: '#f472b6' }
      };

      const SECTOR_CONFIG = [
        {
          id: 0, code: '01', name: L.sectors[0][0], subtitle: L.sectors[0][1],
          bgTop: '#050b1f', bgBottom: '#0c1d3d', accent: '#38bdf8', planet: 'earth',
          nebulaCount: 1, gravityCount: 0, hazardCount: 0,
          asteroids: [
            { x: 130, y: 160, r: 22, metal: false },
            { x: 390, y: 170, r: 20, metal: false },
            { x: 260, y: 260, r: 18, metal: true }
          ],
          waves: [
            ['SCOUT', 'SCOUT', 'SCOUT', 'SPEED'],
            ['SCOUT', 'SPEED', 'BLASTER', 'SCOUT', 'SPEED']
          ],
          hasBoss: false
        },
        {
          id: 1, code: '02', name: L.sectors[1][0], subtitle: L.sectors[1][1],
          bgTop: '#0b0a17', bgBottom: '#1f192e', accent: '#f59e0b', planet: 'belt',
          nebulaCount: 1, gravityCount: 0, hazardCount: 1,
          asteroids: [
            { x: 100, y: 130, r: 24, metal: false },
            { x: 260, y: 145, r: 22, metal: true },
            { x: 420, y: 135, r: 24, metal: false },
            { x: 170, y: 295, r: 20, metal: false },
            { x: 350, y: 300, r: 22, metal: true }
          ],
          waves: [
            ['SCOUT', 'SPEED', 'BLASTER', 'SPEED'],
            ['SPEED', 'BLASTER', 'ARMOR', 'SCOUT', 'SPEED'],
            ['BLASTER', 'ARMOR', 'SPEED', 'BLASTER', 'INTERCEPTOR']
          ],
          hasBoss: false
        },
        {
          id: 2, code: '03', name: L.sectors[2][0], subtitle: L.sectors[2][1],
          bgTop: '#140624', bgBottom: '#2b0f47', accent: '#c084fc', planet: 'nebula',
          nebulaCount: 3, gravityCount: 0, hazardCount: 1,
          asteroids: [
            { x: 145, y: 190, r: 22, metal: true },
            { x: 375, y: 210, r: 22, metal: true },
            { x: 260, y: 335, r: 20, metal: false }
          ],
          waves: [
            ['SPEED', 'BLASTER', 'SPEED', 'SCOUT'],
            ['BLASTER', 'ARMOR', 'SPEED', 'BLASTER', 'SPEED'],
            ['ARMOR', 'SPEED', 'BOMBER', 'ARMOR', 'INTERCEPTOR', 'BLASTER']
          ],
          hasBoss: false
        },
        {
          id: 3, code: '04', name: L.sectors[3][0], subtitle: L.sectors[3][1],
          bgTop: '#08121e', bgBottom: '#1a2e42', accent: '#fde047', planet: 'saturn',
          nebulaCount: 1, gravityCount: 2, hazardCount: 2,
          asteroids: [
            { x: 110, y: 170, r: 22, metal: false },
            { x: 410, y: 170, r: 22, metal: false },
            { x: 260, y: 120, r: 20, metal: true },
            { x: 185, y: 330, r: 20, metal: true },
            { x: 335, y: 330, r: 20, metal: true }
          ],
          waves: [
            ['BLASTER', 'SPEED', 'ARMOR', 'SPEED'],
            ['ARMOR', 'BLASTER', 'SPEED', 'ARMOR', 'BLASTER'],
            ['SPEED', 'BOMBER', 'ARMOR', 'BLASTER', 'INTERCEPTOR', 'ARMOR']
          ],
          hasBoss: false
        },
        {
          id: 4, code: '05', name: L.sectors[4][0], subtitle: L.sectors[4][1],
          bgTop: '#1c050d', bgBottom: '#3b0a18', accent: '#fb7185', planet: 'stronghold',
          nebulaCount: 1, gravityCount: 1, hazardCount: 2,
          asteroids: [
            { x: 95, y: 220, r: 20, metal: true },
            { x: 425, y: 220, r: 20, metal: true }
          ],
          waves: [
            ['BLASTER', 'ARMOR', 'SPEED', 'ARMOR'],
            ['ARMOR', 'BOMBER', 'INTERCEPTOR', 'ARMOR', 'BLASTER']
          ],
          hasBoss: true
        }
      ];

      SECTOR_CONFIG.forEach(function(c){c.asteroids.forEach(function(a){a.x=Math.round(a.x*960/520);});});
      const POWERUP_TYPES = [
        { id: 'CORE',   label: 'CORE',   name: L.powerups[0],  color: '#fbbf24' },
        { id: 'SHIELD', label: 'SHLD',   name: L.powerups[1], color: '#38bdf8' },
        { id: 'MULTI',  label: 'MULTI',  name: L.powerups[2],  color: '#c084fc' },
        { id: 'NOVA',   label: 'NOVA',   name: L.powerups[3],    color: '#fb7185' },
        { id: 'WARP',   label: 'WARP',   name: L.powerups[4],    color: '#34d399' },
        { id: 'LIFE',   label: '+1UP',   name: L.powerups[5],   color: '#f472b6' }
      ];

      // =========================================================
      // 2. AUDIO SYSTEM (WEB AUDIO API SCI-FI SYNTH)
      // =========================================================
      class AudioSystem {
        constructor() {
          this.ctx = null;
          const saved = localStorage.getItem(GAME_CONFIG.audioPrefKey);
          this.enabled = saved === null ? true : saved === '1';
          this.lastSoundAt = {}; this.volume=Number(localStorage.getItem('sd_volume_v1')||0.8); this.master=null; this.ambient=null;
        }
        setEnabled(val) {
          this.enabled = Boolean(val);
          localStorage.setItem(GAME_CONFIG.audioPrefKey, this.enabled ? '1' : '0');
        }
        canPlay(key, minGap = 0.055) {
          if (!this.enabled) return false;
          const now = performance.now() / 1000;
          if (now - (this.lastSoundAt[key] || 0) < minGap) return false;
          this.lastSoundAt[key] = now;
          return true;
        }
        ensureCtx() {
          if (!this.enabled) return null;
          if (!this.ctx) {
            const AC = window.AudioContext || window.webkitAudioContext;
            if (AC) this.ctx = new AC();
          }
          if (this.ctx && this.ctx.state === 'suspended') {
            this.ctx.resume().catch(() => {});
          }
          return this.ctx;
        }
        masterGain(ctx){ if(!this.master){this.master=ctx.createGain(); this.master.gain.value=this.volume; this.master.connect(ctx.destination);} return this.master; }
        setVolume(v){ this.volume=Math.max(0,Math.min(1,v)); localStorage.setItem('sd_volume_v1',String(this.volume)); if(this.master)this.master.gain.value=this.volume; }
        startAmbient(){ const ctx=this.ensureCtx(); if(!ctx||this.ambient)return; const o=ctx.createOscillator(),g=ctx.createGain(); o.type='sine'; o.frequency.value=55; g.gain.value=0.018; o.connect(g); g.connect(this.masterGain(ctx)); o.start(); this.ambient={o,g}; }
        victory(){ if(!this.canPlay('victory',0.5))return; [523,659,784,1046,1318].forEach((f,i)=>setTimeout(()=>this.playTone(f,0.18,'triangle',0.07),i*110)); }
        defeat(){ if(!this.canPlay('defeat',0.5))return; [392,330,262,196].forEach((f,i)=>setTimeout(()=>this.playTone(f,0.22,'sawtooth',0.06),i*150)); }
        playTone(freq, dur, type = 'sawtooth', gain = 0.06, endFreq = null) {
          const ctx = this.ensureCtx();
          if (!ctx) return;
          const t = ctx.currentTime;
          const osc = ctx.createOscillator();
          const g = ctx.createGain();
          osc.type = type;
          osc.frequency.setValueAtTime(freq, t);
          if (endFreq) osc.frequency.exponentialRampToValueAtTime(Math.max(30, endFreq), t + dur);
          g.gain.setValueAtTime(gain, t);
          g.gain.exponentialRampToValueAtTime(0.0008, t + dur);
          osc.connect(g);
          g.connect(this.masterGain(ctx));
          osc.start(t);
          osc.stop(t + dur);
        }
        playNoise(dur, gain = 0.1, cutoff = 1100) {
          const ctx = this.ensureCtx();
          if (!ctx) return;
          const len = Math.max(1, Math.floor(ctx.sampleRate * dur));
          const buf = ctx.createBuffer(1, len, ctx.sampleRate);
          const data = buf.getChannelData(0);
          for (let i = 0; i < len; i++) data[i] = (Math.random() * 2 - 1);
          const src = ctx.createBufferSource();
          src.buffer = buf;
          const filter = ctx.createBiquadFilter();
          filter.type = 'lowpass';
          filter.frequency.value = cutoff;
          const g = ctx.createGain();
          g.gain.setValueAtTime(gain, ctx.currentTime);
          g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + dur);
          src.connect(filter);
          filter.connect(g);
          g.connect(this.masterGain(ctx));
          src.start();
        }
        laser(level = 1) {
          if (!this.canPlay('laser', 0.07)) return;
          this.playTone(760 + level * 110, 0.08, 'sawtooth', 0.045, 210);
        }
        hit() {
          if (!this.canPlay('hit', 0.05)) return;
          this.playTone(1180, 0.05, 'triangle', 0.055, 520);
        }
        explode(big = false) {
          if (!this.canPlay('explode', 0.08)) return;
          this.playNoise(big ? 0.55 : 0.24, big ? 0.18 : 0.11, big ? 650 : 1200);
          this.playTone(big ? 120 : 185, big ? 0.45 : 0.2, 'sawtooth', 0.07, 32);
        }
        pickup() {
          if (!this.canPlay('pickup', 0.08)) return;
          [523, 659, 784, 1046].forEach((f, i) => setTimeout(() => this.playTone(f, 0.08, 'square', 0.05), i * 50));
        }
        shield() {
          if (!this.canPlay('shield', 0.15)) return;
          this.playTone(340, 0.22, 'sine', 0.07, 880);
        }
        bossAlert() {
          if (!this.canPlay('boss', 0.5)) return;
          [220, 185, 220, 165].forEach((f, i) => setTimeout(() => this.playTone(f, 0.16, 'sawtooth', 0.08), i * 140));
        }
        sectorClear() {
          if (!this.canPlay('clear', 0.5)) return;
          [440, 554, 659, 880].forEach((f, i) => setTimeout(() => this.playTone(f, 0.14, 'triangle', 0.07), i * 95));
        }
      }

      // =========================================================
      // 3. INPUT MANAGER (KEYBOARD + 8-WAY JOYSTICK + HOLD FIRE)
      // =========================================================
      class InputManager {
        constructor(joyBase, joyKnob, fireBtn) {
          this.keys = new Set();
          this.joyVec = { x: 0, y: 0 };
          this.joyActive = false;
          this.fireHeld = false; this.mouse={x:480,y:120,active:false,down:false}; this.specialQueued=false;
          this.joyPointerId = null;
          this.joyBase = joyBase;
          this.joyKnob = joyKnob;
          this.fireBtn = fireBtn;
          this.bindEvents();
        }
        bindEvents() {
          window.addEventListener('keydown', (e) => {
            if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space'].includes(e.code) &&
                ['PLAYING', 'READY', 'WAVE_CLEAR', 'PAUSED'].includes(app.state)) {
              e.preventDefault();
            }
            if((e.code==='KeyE'||e.code==='KeyK')&&!e.repeat&&app.state==='PLAYING') this.specialQueued=true;
            this.keys.add(e.code);
            if (e.code === 'KeyP' || e.code === 'Escape') {
              app.handlePauseToggle();
            }
            if (e.code === 'KeyR') {
              app.handleRestartShortcut();
            }
          });
          window.addEventListener('keyup', (e) => this.keys.delete(e.code));
          window.addEventListener('blur', () => {
            this.clearAll();
            app.handleWindowBlur();
          });
          document.addEventListener('visibilitychange', () => { if (document.hidden) { this.clearAll(); app.handleWindowBlur(); } });
          const cv = document.getElementById('sd-gameCanvas');
          const toWorld = (e) => { const r = cv.getBoundingClientRect(); this.mouse.x = (e.clientX - r.left) / r.width * GAME_CONFIG.width; this.mouse.y = (e.clientY - r.top) / r.height * GAME_CONFIG.height; this.mouse.active = true; };
          cv.addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') toWorld(e); });
          cv.addEventListener('pointerdown', (e) => { if (e.pointerType === 'mouse' && e.button === 0) { toWorld(e); this.mouse.down = true; } });
          window.addEventListener('pointerup', () => { this.mouse.down = false; });

          // Joystick cảm ứng
          this.joyBase.addEventListener('pointerdown', (e) => {
            e.preventDefault();
            this.joyPointerId = e.pointerId;
            this.joyActive = true;
            this.joyBase.setPointerCapture(e.pointerId);
            this.updateJoystick(e.clientX, e.clientY);
          });
          this.joyBase.addEventListener('pointermove', (e) => {
            if (!this.joyActive || e.pointerId !== this.joyPointerId) return;
            this.updateJoystick(e.clientX, e.clientY);
          });
          const endJoy = (e) => {
            if (e.pointerId !== this.joyPointerId) return;
            this.joyActive = false;
            this.joyPointerId = null;
            this.joyVec.x = 0;
            this.joyVec.y = 0;
            this.joyKnob.style.transform = 'translate(0px, 0px)';
          };
          this.joyBase.addEventListener('pointerup', endJoy);
          this.joyBase.addEventListener('pointercancel', endJoy);

          // Nút FIRE giữ liên tục
          const fireDown = (e) => { e.preventDefault(); this.fireHeld = true; this.fireBtn.classList.add('active'); };
          const fireUp = () => { this.fireHeld = false; this.fireBtn.classList.remove('active'); };
          this.fireBtn.addEventListener('pointerdown', fireDown);
          window.addEventListener('pointerup', fireUp);
          window.addEventListener('pointercancel', fireUp);
        }
        updateJoystick(clientX, clientY) {
          const rect = this.joyBase.getBoundingClientRect();
          const cx = rect.left + rect.width / 2;
          const cy = rect.top + rect.height / 2;
          const maxR = rect.width * 0.36;
          let dx = clientX - cx;
          let dy = clientY - cy;
          const dist = Math.hypot(dx, dy);
          if (dist > maxR) {
            dx = (dx / dist) * maxR;
            dy = (dy / dist) * maxR;
          }
          this.joyKnob.style.transform = `translate(${dx.toFixed(1)}px, ${dy.toFixed(1)}px)`;
          // True analog: small dead-zone, then rescaled magnitude (no 8-way snap)
          const rawMag = Math.hypot(dx, dy) / maxR;
          if (rawMag > 0.08) {
            const mag = Math.min(1, (rawMag - 0.08) / 0.92);
            const inv = mag / Math.max(1e-6, Math.hypot(dx, dy));
            this.joyVec.x = dx * inv;
            this.joyVec.y = dy * inv;
          } else {
            this.joyVec.x = 0;
            this.joyVec.y = 0;
          }
        }
        getMoveVector() {
          let x = 0, y = 0;
          if (this.keys.has('KeyA') || this.keys.has('ArrowLeft')) x -= 1;
          if (this.keys.has('KeyD') || this.keys.has('ArrowRight')) x += 1;
          if (this.keys.has('KeyW') || this.keys.has('ArrowUp')) y -= 1;
          if (this.keys.has('KeyS') || this.keys.has('ArrowDown')) y += 1;
          if (x !== 0 || y !== 0) {
            const len = Math.hypot(x, y);
            return { x: x / len, y: y / len };
          }
          if (this.joyActive) {
            return { x: this.joyVec.x, y: this.joyVec.y };
          }
          return { x: 0, y: 0 };
        }
        isBoosting(){ return this.keys.has('ShiftLeft')||this.keys.has('ShiftRight'); }
        isFiring() {
          return this.fireHeld || this.mouse.down || this.keys.has('KeyJ') || this.keys.has('Space');
        }
        clearAll() {
          this.keys.clear();
          this.joyActive = false;
          this.joyVec.x = 0;
          this.joyVec.y = 0;
          this.fireHeld = false; this.mouse.down=false;
          this.joyKnob.style.transform = 'translate(0px, 0px)';
          this.fireBtn.classList.remove('active');
        }
      }

      // =========================================================
      // 4. COLLISION HELPERS (FORGIVING HITBOXES)
      // =========================================================
      function circleHit(ax, ay, ar, bx, by, br) {
        const dx = ax - bx;
        const dy = ay - by;
        const r = ar + br;
        return dx * dx + dy * dy <= r * r;
      }

      function circleRectHit(cx, cy, cr, rx, ry, rw, rh) {
        const nx = Math.max(rx, Math.min(cx, rx + rw));
        const ny = Math.max(ry, Math.min(cy, ry + rh));
        const dx = cx - nx;
        const dy = cy - ny;
        return dx * dx + dy * dy <= cr * cr;
      }

      // =========================================================
      // 5. MAIN GAME CONTROLLER & STATE MACHINE
      // =========================================================
      const canvas = document.getElementById('sd-gameCanvas');
      const ctx = canvas.getContext('2d');
      let reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches || localStorage.getItem('sd_motion_v1')==='1';

      const dom = {
        btnLoreTop: document.getElementById('sd-btnLoreTop'),
        btnSound: document.getElementById('sd-btnSound'),
        btnPause: document.getElementById('sd-btnPause'),
        btnMenu: document.getElementById('sd-btnMenu'),
        overlayTitle: document.getElementById('sd-overlayTitle'),
        overlayReady: document.getElementById('sd-overlayReady'),
        overlayPause: document.getElementById('sd-overlayPause'),
        overlayClear: document.getElementById('sd-overlayClear'),
        overlayEnd: document.getElementById('sd-overlayEnd'),
        waveBanner: document.getElementById('sd-waveBanner'),
        waveBannerText: document.getElementById('sd-waveBannerText'),
        titleSectorName: document.getElementById('sd-titleSectorName'),
        btnSectorPrev: document.getElementById('sd-btnSectorPrev'),
        btnSectorNext: document.getElementById('sd-btnSectorNext'),
        btnPlay: document.getElementById('sd-btnPlay'),
        btnToggleGuide: document.getElementById('sd-btnToggleGuide'),
        guideBox: document.getElementById('sd-guideBox'),
        loreDrawer: document.getElementById('sd-loreDrawer'),
        readySectorTitle: document.getElementById('sd-readySectorTitle'),
        readySectorDesc: document.getElementById('sd-readySectorDesc'),
        btnResume: document.getElementById('sd-btnResume'),
        btnPauseRetry: document.getElementById('sd-btnPauseRetry'),
        btnPauseMenu: document.getElementById('sd-btnPauseMenu'),
        clearTitle: document.getElementById('sd-clearTitle'),
        clrScout: document.getElementById('sd-clrScout'),
        clrSpeed: document.getElementById('sd-clrSpeed'),
        clrBlaster: document.getElementById('sd-clrBlaster'),
        clrArmor: document.getElementById('sd-clrArmor'),
        clrTotal: document.getElementById('sd-clrTotal'),
        btnNextSector: document.getElementById('sd-btnNextSector'),
        endBadge: document.getElementById('sd-endBadge'),
        endTitle: document.getElementById('sd-endTitle'),
        endSubtitle: document.getElementById('sd-endSubtitle'),
        endScore: document.getElementById('sd-endScore'),
        endHiScore: document.getElementById('sd-endHiScore'),
        btnEndRetry: document.getElementById('sd-btnEndRetry'),
        btnEndMenu: document.getElementById('sd-btnEndMenu'),
        dScore: document.getElementById('sd-dScore'),
        dHiScore: document.getElementById('sd-dHiScore'),
        dLivesIcons: document.getElementById('sd-dLivesIcons'),
        dSector: document.getElementById('sd-dSector'),
        dWave: document.getElementById('sd-dWave'),
        dUfoLeft: document.getElementById('sd-dUfoLeft'),
        dWeapon: document.getElementById('sd-dWeapon'),
        dMulti: document.getElementById('sd-dMulti'),
        dShield: document.getElementById('sd-dShield'),
        dWarp: document.getElementById('sd-dWarp'),
        dStationBar: document.getElementById('sd-dStationBar'),
        dStationText: document.getElementById('sd-dStationText'),
        mScore: document.getElementById('sd-mScore'),
        mHiScore: document.getElementById('sd-mHiScore'),
        mLives: document.getElementById('sd-mLives'),
        mSector: document.getElementById('sd-mSector'),
        joyBase: document.getElementById('sd-joyBase'),
        joyKnob: document.getElementById('sd-joyKnob'),
        touchFire: document.getElementById('sd-touchFire')
      };

      const audio = new AudioSystem();
      const input = new InputManager(dom.joyBase, dom.joyKnob, dom.touchFire);

      const app = {
        state: 'TITLE', // TITLE | READY | PLAYING | PAUSED | WAVE_CLEAR | SECTOR_CLEAR | GAME_OVER | CAMPAIGN_COMPLETE
        selectedSector: 0,
        sectorIdx: 0,
        waveIdx: 0,
        waveQueue: [],
        spawnTimer: 0,
        stateTimer: 0,
        waveBannerTimer: 0,
        score: 0,
        sectorScore: 0,
        hiScore: Math.max(GAME_CONFIG.defaultHiScore, Number(localStorage.getItem(GAME_CONFIG.hiScoreKey) || 0)),
        lives: GAME_CONFIG.initialLives,
        stationHp: 100,
        stationMaxHp: 100,
        warpTimer: 0,
        shakeTimer: 0,
        shakeMag: 0,
        time: 0,
        kills: { SCOUT: 0, SPEED: 0, BLASTER: 0, ARMOR: 0, BOMBER: 0, INTERCEPTOR: 0 }, combo:0, comboTimer:0, energy:35, runTime:0, lastCause:'bullet', quality:1, fpsAcc:0, fpsN:0, unlocked: Math.min(4, Number(localStorage.getItem('sd_unlocked_v1')||0)),
        stars: [],
        player: null,
        ufos: [],
        boss: null,
        bullets: [],
        asteroids: [],
        nebulae: [],
        gravityZones: [],
        hazards: [],
        powerups: [],
        particles: [],
        popups: [],
        rafId: null,
        lastFrameTime: 0,
        accumulator: 0,

        init() {
          this.initStars();
          this.syncAudioLabel();
          this.syncSectorSelector();
          this.syncHUD(true);
          this.bindUI();
          this.lastFrameTime = performance.now();
          this.rafId = requestAnimationFrame((ts) => this.loop(ts));
        },

        initStars() {
          this.stars = Array.from({ length: 170 }, () => ({
            x: Math.random() * GAME_CONFIG.width,
            y: Math.random() * GAME_CONFIG.height,
            r: 0.7 + Math.random() * 1.8,
            layer: 0.35 + Math.random() * 0.9,
            alpha: 0.35 + Math.random() * 0.65
          }));
        },

        setState(next) {
          this.state = next;
          dom.overlayTitle.classList.toggle('hidden', next !== 'TITLE');
          dom.overlayReady.classList.toggle('hidden', next !== 'READY');
          dom.overlayPause.classList.toggle('hidden', next !== 'PAUSED');
          dom.overlayClear.classList.toggle('hidden', next !== 'SECTOR_CLEAR');
          dom.overlayEnd.classList.toggle('hidden', next !== 'GAME_OVER' && next !== 'CAMPAIGN_COMPLETE');
          dom.touchFire.classList.toggle('hidden', next !== 'PLAYING' && next !== 'WAVE_CLEAR');

          if (next === 'PAUSED') {
            dom.btnPause.textContent = L.resumeP;
          } else {
            dom.btnPause.textContent = L.pauseP;
          }
        },

        createPlayer() {
          return {
            x: GAME_CONFIG.width / 2,
            y: GAME_CONFIG.height - 68,
            vx: 0,
            vy: 0,
            angle: -Math.PI / 2,
            radius: 14, // Hitbox nhỏ hơn trực quan để tránh va chạm oan
            fireCd: 0,
            weaponLv: 1, // 1..3
            multiTimer: 0,
            shieldTimer: 0,
            invulnTimer: 2.2,
            deadTimer: 0,
            thrusting: false
          };
        },

        resetCampaign(startSector = this.selectedSector) {
          input.clearAll();
          this.score = 0; this.combo=0; this.comboTimer=0; this.energy=35; this.runTime=0;
          this.lives = GAME_CONFIG.initialLives;
          this.player = this.createPlayer();
          this.loadSector(startSector, true);
        },

        loadSector(idx, resetStation = false) {
          this.sectorIdx = Math.max(0, Math.min(SECTOR_CONFIG.length - 1, idx));
          const cfg = SECTOR_CONFIG[this.sectorIdx];

          this.waveIdx = 0;
          this.pickAstroScene();
          this.waveQueue = [...cfg.waves[0]];
          this.spawnTimer = 0.8;
          this.sectorScore = 0;
          this.kills = { SCOUT: 0, SPEED: 0, BLASTER: 0, ARMOR: 0, BOMBER: 0, INTERCEPTOR: 0 };
          this.warpTimer = 0;
          if (resetStation) this.stationHp = this.stationMaxHp;

          this.ufos = [];
          this.boss = null;
          this.bullets = [];
          this.powerups = [];
          this.particles = [];
          this.popups = [];

          // Thiên thạch
          this.asteroids = cfg.asteroids.map(a => ({
            x: a.x, y: a.y, r: a.r,
            vx: (Math.random() - 0.5) * 18,
            vy: (Math.random() - 0.5) * 14,
            metal: a.metal,
            hp: a.metal ? 999 : 3,
            rot: Math.random() * Math.PI * 2,
            vRot: (Math.random() - 0.5) * 0.6
          }));

          // Tinh vân
          this.nebulae = Array.from({ length: cfg.nebulaCount }, (_, i) => ({
            x: 180 + ((i * 320) % 620),
            y: 165 + ((i * 110) % 220),
            r: 68 + (i % 2) * 20
          }));

          // Trường hấp dẫn
          this.gravityZones = Array.from({ length: cfg.gravityCount }, (_, i) => ({
            x: 300 + i * 360,
            y: 265,
            r: 72,
            strength: 95
          }));

          // Vùng năng lượng nguy hiểm
          this.hazards = Array.from({ length: cfg.hazardCount }, (_, i) => ({
            x: 260 + i * 440,
            y: 380,
            r: 34,
            pulse: i * 1.4
          }));

          if (this.player) {
            this.player.x = GAME_CONFIG.width / 2;
            this.player.y = GAME_CONFIG.height - 68;
            this.player.vx = 0;
            this.player.vy = 0;
            this.player.invulnTimer = 2.0;
          }

          dom.readySectorTitle.textContent = `${L.sectorWord} ${cfg.code}`;
          dom.readySectorDesc.textContent = `${cfg.name} — ${cfg.subtitle}`;
          this.stateTimer = 1.5;
          this.setState('READY');
          this.syncHUD(true);
        },

        spawnUfo(type) {
          if (this.ufos.length >= GAME_CONFIG.maxUfos) return;
          const spec = UFO_CONFIG[type];
          let x = 60 + Math.random() * (GAME_CONFIG.width - 120);
          let y = 44 + Math.random() * 46;
          if (this.player && circleHit(x, y, 48, this.player.x, this.player.y, 20)) {
            x = (x + 180) % (GAME_CONFIG.width - 80) + 40;
          }
          this.ufos.push({
            type,
            x, y,
            vx: (Math.random() < 0.5 ? -1 : 1) * spec.speed * 0.6,
            vy: spec.speed * 0.35,
            hp: spec.hp,
            maxHp: spec.hp,
            radius: spec.radius,
            score: spec.score,
            color: spec.color,
            fireCd: spec.fireCd * (0.6 + Math.random() * 0.6),
            aiTimer: 1.1 + Math.random() * 1.2,
            zigzagDir: Math.random() < 0.5 ? -1 : 1,
            dropsPower: Math.random() < 0.24
          });
        },

        spawnBoss() {
          audio.bossAlert();
          this.boss = {
            x: GAME_CONFIG.width / 2,
            y: 86,
            vx: 62,
            hp: 95,
            maxHp: 95,
            radius: 44,
            phase: 1,
            attackCd: 1.6,
            telegraphTimer: 0,
            telegraphMode: 'FAN',
            score: 2500
          };
          this.showWaveBanner(L.bossWarn);
        },

        showWaveBanner(text) {
          dom.waveBannerText.textContent = text;
          dom.waveBanner.classList.remove('hidden');
          this.waveBannerTimer = 1.8;
        },

        addScore(pts, isSector = true) {
          this.score += pts;
          if (isSector) this.sectorScore += pts;
          if (this.score > this.hiScore) {
            this.hiScore = this.score;
            localStorage.setItem(GAME_CONFIG.hiScoreKey, String(this.hiScore));
          }
        },

        addParticles(x, y, count, colors, speed = 170) {
          count = Math.max(2, Math.floor(count * (reducedMotion ? 0.35 : (this.quality || 1))));
          const overflow = this.particles.length + count - GAME_CONFIG.maxParticles;
          if (overflow > 0) this.particles.splice(0, overflow);
          for (let i = 0; i < count; i++) {
            const ang = Math.random() * Math.PI * 2;
            const spd = 25 + Math.random() * speed;
            this.particles.push({
              x, y,
              vx: Math.cos(ang) * spd,
              vy: Math.sin(ang) * spd,
              life: 0.28 + Math.random() * 0.45,
              maxLife: 0.72,
              size: 2 + Math.random() * 3.5,
              color: colors[i % colors.length]
            });
          }
        },

        addPopup(x, y, text, color = '#fde047') {
          if (this.popups.length >= 24) this.popups.shift();
          this.popups.push({ x, y, text, color, life: 0.85 });
        },

        addShake(mag, dur) {
          if (reducedMotion) return;
          this.shakeMag = Math.max(this.shakeMag, mag);
          this.shakeTimer = Math.max(this.shakeTimer, dur);
        },

        spawnPowerup(x, y, forcedType = null) {
          if (this.powerups.length >= 3) return;
          const spec = forcedType
            ? POWERUP_TYPES.find(p => p.id === forcedType)
            : POWERUP_TYPES[Math.floor(Math.random() * POWERUP_TYPES.length)];
          this.powerups.push({
            id: spec.id,
            label: spec.label,
            name: spec.name,
            color: spec.color,
            x: Math.max(28, Math.min(GAME_CONFIG.width - 28, x)),
            y: Math.max(28, Math.min(GAME_CONFIG.height - 28, y)),
            radius: 15,
            life: 11
          });
        },

        applyPowerup(pu) {
          audio.pickup();
          this.addScore(500);
          const p = this.player;
          this.addPopup(p.x, p.y - 18, pu.name, pu.color);

          if (pu.id === 'CORE') {
            p.weaponLv = Math.min(3, p.weaponLv + 1);
          } else if (pu.id === 'SHIELD') {
            p.shieldTimer = 9.0;
            audio.shield();
          } else if (pu.id === 'MULTI') {
            p.multiTimer = 11.0;
          } else if (pu.id === 'NOVA') {
            audio.explode(true);
            this.addShake(9, 0.28);
            this.bullets = this.bullets.filter(b => b.fromPlayer);
            for (let i = this.ufos.length - 1; i >= 0; i--) {
              const u = this.ufos[i];
              this.destroyUfo(i, true);
            }
            if (this.boss) {
              this.boss.hp = Math.max(1, this.boss.hp - 12);
              this.addPopup(this.boss.x, this.boss.y, '-12 NOVA', '#fb7185');
            }
          } else if (pu.id === 'WARP') {
            this.warpTimer = 7.0;
          } else if (pu.id === 'LIFE') {
            this.lives = Math.min(GAME_CONFIG.maxLives, this.lives + 1);
          }
        },

        fireNova() {
          const p = this.player;
          if (!p || p.deadTimer > 0 || this.energy < 50) { if (p) this.addPopup(p.x, p.y - 24, Math.floor(this.energy) + '/50', '#f472b6'); return; }
          this.energy -= 50;
          audio.explode(true);
          this.addShake(7, 0.25);
          this.bullets = this.bullets.filter(b => b.fromPlayer);
          this.addParticles(p.x, p.y, 46, ['#f472b6', '#fde047', '#ffffff'], 320);
          for (let i = this.ufos.length - 1; i >= 0; i--) { const u = this.ufos[i]; u.hp -= 2; if (u.hp <= 0) this.destroyUfo(i, true); }
          if (this.boss) { this.boss.hp = Math.max(1, this.boss.hp - 8); this.addPopup(this.boss.x, this.boss.y, '-8 NOVA', '#f472b6'); }
        },
        firePlayerLaser() {
          const p = this.player;
          if (!p || p.deadTimer > 0 || p.fireCd > 0) return;

          const lv = p.weaponLv;
          const baseSpeed = 480 + (lv - 1) * 65;
          const dmg = lv >= 3 ? 2 : 1;
          const angles = p.multiTimer > 0
            ? [p.angle - 0.22, p.angle, p.angle + 0.22]
            : [p.angle];

          for (const ang of angles) {
            if (this.bullets.filter(b => b.fromPlayer).length >= GAME_CONFIG.maxPlayerBullets) break;
            this.bullets.push({
              fromPlayer: true,
              x: p.x + Math.cos(ang) * 18,
              y: p.y + Math.sin(ang) * 18,
              vx: Math.cos(ang) * baseSpeed,
              vy: Math.sin(ang) * baseSpeed,
              angle: ang,
              radius: 4.5,
              dmg,
              life: 1.15,
              color: lv >= 3 ? '#fbbf24' : '#22d3ee'
            });
          }
          p.fireCd = Math.max(0.11, 0.23 - (lv - 1) * 0.04);
          audio.laser(lv);
        },

        fireEnemyBullet(x, y, angle, speed, color = '#fb7185', radius = 5) {
          if (this.bullets.filter(b => !b.fromPlayer).length >= GAME_CONFIG.maxEnemyBullets) return;
          this.bullets.push({
            fromPlayer: false,
            x, y,
            vx: Math.cos(angle) * speed,
            vy: Math.sin(angle) * speed,
            angle,
            radius,
            dmg: 1,
            life: 3.2,
            color
          });
        },

        destroyUfo(index, fromNova = false) {
          const u = this.ufos[index];
          this.kills[u.type] = (this.kills[u.type] || 0) + 1;
          this.combo = this.comboTimer > 0 ? this.combo + 1 : 1;
          this.comboTimer = 3.0;
          const mult = Math.min(5, 1 + Math.floor(this.combo / 4));
          const pts = u.score * mult;
          this.energy = Math.min(100, this.energy + 7);
          this.addScore(pts);
          this.addPopup(u.x, u.y - 8, `+${pts}` + (mult > 1 ? ' ' + LX.combo + ' x' + mult : ''), u.color);
          this.addParticles(u.x, u.y, 18, [u.color, '#fef08a', '#ffffff'], 165);
          if (!fromNova) audio.explode(false);
          if (u.dropsPower) this.spawnPowerup(u.x, u.y);
          this.ufos.splice(index, 1);
        },

        damagePlayer(cause = 'bullet') { this.lastCause = cause; this.combo = 0; this.comboTimer = 0;
          const p = this.player;
          if (!p || p.deadTimer > 0 || p.invulnTimer > 0) return;

          const astroFatal = cause === 'astro' || cause === 'blackhole';
          if (p.shieldTimer > 0 && !astroFatal) {
            p.shieldTimer = 0;
            p.invulnTimer = 1.0;
            audio.hit();
            this.addParticles(p.x, p.y, 14, ['#38bdf8', '#ffffff'], 130);
            this.addPopup(p.x, p.y - 14, L.shieldBreak, '#38bdf8');
            return;
          }

          audio.explode(true);
          this.addShake(astroFatal ? 17 : 11, astroFatal ? 0.55 : 0.35);
          this.addParticles(p.x, p.y, astroFatal ? 64 : 32,
            cause === 'blackhole' ? ['#fde68a', '#f59e0b', '#ffffff', '#a78bfa'] : ['#22d3ee', '#fb7185', '#fbbf24', '#ffffff'],
            astroFatal ? 300 : 210);
          if (astroFatal) {
            // Expanding shockwave ring of sparks around the wreck
            for (let i = 0; i < 26 && this.particles.length < GAME_CONFIG.maxParticles; i++) {
              const a = (i / 26) * Math.PI * 2;
              this.particles.push({ x: p.x + Math.cos(a) * 10, y: p.y + Math.sin(a) * 10,
                vx: Math.cos(a) * 240, vy: Math.sin(a) * 240,
                life: 0.55, maxLife: 0.55, size: 3.2, color: i % 2 ? '#fde68a' : '#ffffff' });
            }
            if (this.lastAstroName) this.addPopup(p.x, p.y - 26, this.lastAstroName, '#fda4af');
          }
          p.deadTimer = 1.1;
          p.vx = 0;
          p.vy = 0;
          this.bullets = this.bullets.filter(b => b.fromPlayer);
        },

        loop(ts) {
          // Schedule the next frame first: an exception in update/render
          // must never kill the rAF chain and freeze the game for good.
          this.rafId = requestAnimationFrame((t) => this.loop(t));
          try {
            if (!isFinite(ts)) ts = performance.now();
            if (!isFinite(this.lastFrameTime) || this.lastFrameTime <= 0) this.lastFrameTime = ts;
            const rawDt = Math.max(0, (ts - this.lastFrameTime) / 1000);
            this.lastFrameTime = ts;
            const clampedDt = Math.min(GAME_CONFIG.maxDt, rawDt);
            if (rawDt > 0) { this.fpsAcc += rawDt; this.fpsN++; if (this.fpsN >= 90) { const avg = this.fpsAcc / this.fpsN; this.quality = avg > 0.024 ? 0.45 : avg > 0.019 ? 0.7 : 1; this.fpsAcc = 0; this.fpsN = 0; } }

            if (this.state === 'PLAYING' || this.state === 'READY' || this.state === 'WAVE_CLEAR') {
              this.accumulator += clampedDt;
              // Hard cap: at most 3 fixed steps per frame, then drop the
              // backlog. Without this a slow frame makes the next frame
              // simulate even more (spiral of death = apparent freeze).
              let steps = 0;
              while (this.accumulator >= GAME_CONFIG.fixedDt && steps < 3) {
                this.update(GAME_CONFIG.fixedDt);
                this.accumulator -= GAME_CONFIG.fixedDt;
                steps++;
              }
              if (this.accumulator >= GAME_CONFIG.fixedDt) this.accumulator = 0;
            } else {
              this.accumulator = 0;
              this.updateAmbientStars(clampedDt);
            }
            this.render();
          } catch (err) {
            this.accumulator = 0;
            if (!this._loopErrLogged) { this._loopErrLogged = true; console.error('Stardust Defender frame error (recovered):', err); }
          }
        },

        updateAmbientStars(dt) {
          this.time += dt;
          this.updateAstroTravelers(dt);
          for (const s of this.stars) {
            s.y += 18 * s.layer * dt;
            if (s.y > GAME_CONFIG.height) {
              s.y = 0;
              s.x = Math.random() * GAME_CONFIG.width;
            }
          }
        },

        update(dt) {
          this.time += dt;
          this.updateAmbientStars(dt);

          if (this.waveBannerTimer > 0) {
            this.waveBannerTimer -= dt;
            if (this.waveBannerTimer <= 0) dom.waveBanner.classList.add('hidden');
          }

          if (this.shakeTimer > 0) {
            this.shakeTimer -= dt;
            if (this.shakeTimer <= 0) this.shakeMag = 0;
          }

          if (this.state === 'READY') {
            this.stateTimer -= dt;
            if (this.stateTimer <= 0) {
              this.setState('PLAYING');
              this.showWaveBanner(`${L.waveWord} ${this.waveIdx + 1} ${L.incoming}`);
            }
            return;
          }

          if (this.state === 'WAVE_CLEAR') {
            this.stateTimer -= dt;
            if (this.stateTimer <= 0) {
              const cfg = SECTOR_CONFIG[this.sectorIdx];
              this.waveIdx++;
              if (this.waveIdx < cfg.waves.length) {
                this.waveQueue = [...cfg.waves[this.waveIdx]];
                this.spawnTimer = 0.6;
                this.setState('PLAYING');
                this.showWaveBanner(`${L.waveWord} ${this.waveIdx + 1} ${L.incoming}`);
              } else if (cfg.hasBoss && !this.boss) {
                this.spawnBoss();
                this.setState('PLAYING');
              } else {
                this.completeSector();
              }
            }
            return;
          }

          this.runTime += dt;
          if (this.astroFade < 1) this.astroFade = Math.min(1, this.astroFade + dt / 1.6);
          if (this.comboTimer > 0) { this.comboTimer -= dt; if (this.comboTimer <= 0) this.combo = 0; }
          if (input.specialQueued) { input.specialQueued = false; this.fireNova(); }
          if (this.warpTimer > 0) this.warpTimer -= dt;
          const enemyScale = this.warpTimer > 0 ? 0.45 : 1.0;

          // Spawn UFO theo wave
          if (this.waveQueue.length > 0) {
            this.spawnTimer -= dt;
            if (this.spawnTimer <= 0 && this.ufos.length < 4) {
              this.spawnUfo(this.waveQueue.shift());
              this.spawnTimer = 1.45;
            }
          }

          this.updatePlayer(dt);
          this.updateAsteroids(dt);
          this.updateUfos(dt * enemyScale);
          this.updateBoss(dt * enemyScale);
          this.updateBullets(dt, enemyScale);
          this.updatePowerups(dt);
          this.updateParticles(dt);

          // Kiểm tra hoàn thành wave / khu vực
          const cfg = SECTOR_CONFIG[this.sectorIdx];
          if (this.waveQueue.length === 0 && this.ufos.length === 0 && !this.boss) {
            if (this.waveIdx + 1 < cfg.waves.length) {
              this.stateTimer = 1.25;
              this.setState('WAVE_CLEAR');
              this.showWaveBanner(`${L.waveWord} ${this.waveIdx + 1} ${L.waveClear}`);
            } else if (cfg.hasBoss) {
              this.spawnBoss();
            } else {
              this.completeSector();
            }
          }

          this.syncHUD();
        },

        updatePlayer(dt) {
          const p = this.player;
          if (!p) return;

          if (p.deadTimer > 0) {
            p.deadTimer -= dt;
            if (p.deadTimer <= 0) {
              this.lives--;
              if (this.lives <= 0) {
                this.lives = 0;
                this.syncHUD();
                audio.explode(true);
                dom.endBadge.textContent = L.endBadgeLose;
                dom.endBadge.className = 'text-xs uppercase tracking-widest text-rose-400 font-semibold mb-1';
                dom.endTitle.textContent = 'GAME OVER';
                dom.endTitle.className = 'font-display text-2xl sm:text-3xl font-black text-rose-400 mb-2';
                dom.endSubtitle.textContent = L.endSubLose;
                dom.endScore.textContent = String(this.score);
                dom.endHiScore.textContent = String(this.hiScore);
                document.getElementById('sd-endStats').textContent = LX.stats(Object.values(this.kills).reduce((a,b)=>a+b,0), Math.round(this.runTime), this.waveIdx + 1);
                document.getElementById('sd-endCause').textContent = LX.cause[this.lastCause] || '';
                audio.defeat();
                this.setState('GAME_OVER');
                return;
              }
              this.player = this.createPlayer();
              this.player.weaponLv = Math.max(1, p.weaponLv - 1);
            }
            return;
          }

          if (p.fireCd > 0) p.fireCd -= dt;
          if (p.multiTimer > 0) p.multiTimer -= dt;
          if (p.shieldTimer > 0) p.shieldTimer -= dt;
          if (p.invulnTimer > 0) p.invulnTimer -= dt;

          const mv = input.getMoveVector();
          const mvMag = Math.min(1, Math.hypot(mv.x, mv.y));
          const boosting = input.isBoosting() && mvMag > 0.08;
          const maxSpeed = boosting ? 400 : 278;
          if (boosting && !reducedMotion) this.addParticles(p.x, p.y + 10, 1, ['#67e8f9'], 40);
          p.thrusting = mvMag > 0.08;
          // Critically-damped velocity steering: fast response, no drift,
          // identical feel with keyboard, joystick, with or without mouse.
          const steerK = 1 - Math.exp(-(p.thrusting ? (boosting ? 9.5 : 11.5) : 13.5) * dt);
          p.vx += (mv.x * maxSpeed - p.vx) * steerK;
          p.vy += (mv.y * maxSpeed - p.vy) * steerK;
          // Smooth shortest-arc turning toward aim / move direction
          let targetAngle = p.angle;
          if (input.mouse.active) targetAngle = Math.atan2(input.mouse.y - p.y, input.mouse.x - p.x);
          else if (p.thrusting) targetAngle = Math.atan2(mv.y, mv.x);
          let dAng = targetAngle - p.angle;
          dAng = Math.atan2(Math.sin(dAng), Math.cos(dAng));
          p.angle += dAng * (1 - Math.exp(-16 * dt));

          // Trường hấp dẫn (Gravity Anomaly)
          for (const g of this.gravityZones) {
            const dx = g.x - p.x;
            const dy = g.y - p.y;
            const dist = Math.hypot(dx, dy);
            if (dist > 12 && dist < g.r) {
              const pull = (1 - dist / g.r) * g.strength * dt;
              p.vx += (dx / dist) * pull;
              p.vy += (dy / dist) * pull;
            }
          }

          const spd = Math.hypot(p.vx, p.vy);
          if (spd > maxSpeed) {
            p.vx = (p.vx / spd) * maxSpeed;
            p.vy = (p.vy / spd) * maxSpeed;
          }

          this.blackHolePull(dt);
          p.x += p.vx * dt;
          p.y += p.vy * dt;

          // Giữ trong biên
          const pad = p.radius + 4;
          if (p.x < pad) { p.x = pad; p.vx = Math.abs(p.vx) * 0.35; }
          if (p.x > GAME_CONFIG.width - pad) { p.x = GAME_CONFIG.width - pad; p.vx = -Math.abs(p.vx) * 0.35; }
          if (p.y < pad) { p.y = pad; p.vy = Math.abs(p.vy) * 0.35; }
          if (p.y > GAME_CONFIG.height - pad) { p.y = GAME_CONFIG.height - pad; p.vy = -Math.abs(p.vy) * 0.35; }

          // Vùng năng lượng nguy hiểm (Hazard)
          for (const h of this.hazards) {
            if (circleHit(p.x, p.y, p.radius * 0.85, h.x, h.y, h.r * 0.72)) {
              this.damagePlayer('hazard');
              break;
            }
          }

          // Va chạm thiên thạch
          for (const a of this.asteroids) {
            if (circleHit(p.x, p.y, p.radius * 0.88, a.x, a.y, a.r * 0.86)) {
              this.damagePlayer('asteroid');
              break;
            }
          }

          // Va chạm đối tượng thiên văn đang bay / chân trời hố đen
          this.astroCollision();

          if (input.isFiring()) {
            this.firePlayerLaser();
          }
        },

        // Flying astronomical objects are solid: crash into one and the
        // ship is destroyed (shield cannot save it). A black hole also
        // drags the ship in with random gravity surges when flown close.
        astroName(o) { return LANG === 'vi' ? o[1] : LANG === 'fr' ? o[3] : o[2]; },
        blackHolePull(dt) {
          const p = this.player;
          if (!p || p.deadTimer > 0 || !this.astroTravelers) return;
          if (this.bhWarnCd > 0) this.bhWarnCd -= dt;
          for (const t of this.astroTravelers) {
            const o = this.ASTRO_CATALOG[t.idx];
            if (o[4] !== 'blackhole') continue;
            const dx = t.x - p.x, dy = t.y - p.y;
            const dist = Math.hypot(dx, dy) || 1;
            const gr = t.R * 3.4; // gravity reach
            // Random surge cycle: calm, then a sudden stronger pull
            if (t.surge > 0) t.surge -= dt;
            else {
              t.surgeCd -= dt;
              if (t.surgeCd <= 0) {
                t.surge = 0.45 + Math.random() * 0.55;
                t.surgeMul = 1.7 + Math.random() * 1.4;
                t.surgeCd = 1.3 + Math.random() * 2.3;
              }
            }
            if (dist >= gr) continue;
            const f = 1 - dist / gr;
            const mul = t.surge > 0 ? t.surgeMul : 1;
            const accel = (260 + 4200 * f * f * f) * mul;
            const ux = dx / dist, uy = dy / dist;
            // Inward pull + tangential swirl around the accretion disk
            p.vx += (ux * accel - uy * accel * 0.42 * t.spin) * dt;
            p.vy += (uy * accel + ux * accel * 0.42 * t.spin) * dt;
            if (Math.random() < 0.55 && this.particles.length < GAME_CONFIG.maxParticles) {
              this.particles.push({ x: p.x + (Math.random() - 0.5) * 22, y: p.y + (Math.random() - 0.5) * 22,
                vx: ux * 190, vy: uy * 190, life: 0.4, maxLife: 0.4, size: 2.4,
                color: t.surge > 0 ? '#f59e0b' : '#fde68a' });
            }
            if (this.bhWarnCd === undefined || this.bhWarnCd <= 0) {
              this.addPopup(p.x, p.y - 30, LX.bhWarn, '#fbbf24');
              this.bhWarnCd = 1.6;
            }
          }
        },
        astroCollision() {
          const p = this.player;
          if (!p || p.deadTimer > 0 || p.invulnTimer > 0 || !this.astroTravelers) return;
          for (const t of this.astroTravelers) {
            const o = this.ASTRO_CATALOG[t.idx], kind = o[4];
            const dist = Math.hypot(t.x - p.x, t.y - p.y);
            let hit = false, cause = 'astro';
            if (kind === 'blackhole') {
              hit = dist < t.R * 0.62 + p.radius * 0.55; // event horizon
              cause = 'blackhole';
            } else if (kind === 'earth' && t.hero) {
              hit = dist < 62 * 0.92 + p.radius * 0.7;
              if (!hit) { // the Moon orbiting Earth is solid too
                const ang = this.time * 0.22 + 2.2, tilt = -0.32;
                const mx = t.x + Math.cos(ang) * 118 * Math.cos(tilt) - Math.sin(ang) * 40 * Math.sin(tilt);
                const my = t.y + Math.cos(ang) * 118 * Math.sin(tilt) + Math.sin(ang) * 40 * Math.cos(tilt);
                hit = Math.hypot(mx - p.x, my - p.y) < 15 + p.radius * 0.7;
              }
            } else if (kind === 'ring' || kind === 'ring2') {
              hit = dist < t.R * 0.9 + p.radius * 0.7;
              if (!hit) { // ring band (ellipse), empty space inside stays safe
                const tilt = kind === 'ring' ? -0.24 : 0.5;
                const dx = p.x - t.x, dy = p.y - t.y;
                const rx = dx * Math.cos(tilt) + dy * Math.sin(tilt);
                const ry = -dx * Math.sin(tilt) + dy * Math.cos(tilt);
                const e = (rx / (t.R * 2.05)) ** 2 + (ry / (t.R * 0.6)) ** 2;
                hit = e > 0.72 && e < 1.18;
              }
            } else {
              const scale = (kind === 'nebula' || kind === 'galaxy' || kind === 'cluster') ? 0.75
                : (kind === 'comet' || kind === 'pulsar') ? 0.48 : 0.9;
              hit = dist < t.R * scale + p.radius * 0.7;
            }
            if (hit) {
              this.lastAstroName = this.astroName(o);
              this.damagePlayer(cause);
              return;
            }
          }
        },

        updateAsteroids(dt) {
          for (const a of this.asteroids) {
            a.x += a.vx * dt;
            a.y += a.vy * dt;
            a.rot += a.vRot * dt;
            if (a.x < a.r + 8) { a.x = a.r + 8; a.vx = Math.abs(a.vx); }
            if (a.x > GAME_CONFIG.width - a.r - 8) { a.x = GAME_CONFIG.width - a.r - 8; a.vx = -Math.abs(a.vx); }
            if (a.y < a.r + 8) { a.y = a.r + 8; a.vy = Math.abs(a.vy); }
            if (a.y > GAME_CONFIG.height - a.r - 8) { a.y = GAME_CONFIG.height - a.r - 8; a.vy = -Math.abs(a.vy); }
          }
        },

        updateUfos(dt) {
          const p = this.player;
          for (let i = this.ufos.length - 1; i >= 0; i--) {
            const u = this.ufos[i];
            const spec = UFO_CONFIG[u.type];
            u.aiTimer -= dt;
            u.fireCd -= dt;

            if (u.type === 'SCOUT') {
              if (u.aiTimer <= 0) {
                u.vx = (Math.random() - 0.5) * spec.speed * 1.4;
                u.vy = 28 + Math.random() * 48;
                u.aiTimer = 1.4 + Math.random();
              }
            } else if (u.type === 'SPEED') {
              if (u.aiTimer <= 0) {
                u.zigzagDir *= -1;
                u.aiTimer = 0.45 + Math.random() * 0.35;
              }
              const toP = p ? Math.atan2(p.y - u.y, p.x - u.x) : Math.PI / 2;
              u.vx = Math.cos(toP + u.zigzagDir * 0.65) * spec.speed;
              u.vy = Math.sin(toP + u.zigzagDir * 0.65) * spec.speed;
            } else if (u.type === 'BLASTER') {
              const dx = p ? p.x - u.x : 0;
              const desiredY = 125;
              u.vx = Math.sign(dx || 1) * spec.speed * 0.85;
              u.vy = (desiredY - u.y) * 1.4;
            } else if (u.type === 'BOMBER') {
              u.vx = Math.sin(this.time * 0.9 + u.y * 0.01) * spec.speed;
              u.vy = (150 - u.y) * 0.9;
            } else if (u.type === 'INTERCEPTOR') {
              const toP2 = p ? Math.atan2(p.y - u.y, p.x - u.x) : Math.PI / 2;
              u.vx += Math.cos(toP2) * 340 * dt;
              u.vy += Math.sin(toP2) * 340 * dt;
              const sp = Math.hypot(u.vx, u.vy);
              if (sp > spec.speed) { u.vx = u.vx / sp * spec.speed; u.vy = u.vy / sp * spec.speed; }
            } else if (u.type === 'ARMOR') {
              u.vx *= 0.98;
              u.vy = spec.speed * 0.52;
            }

            u.x += u.vx * dt;
            u.y += u.vy * dt;

            if (u.x < u.radius + 10) { u.x = u.radius + 10; u.vx = Math.abs(u.vx); }
            if (u.x > GAME_CONFIG.width - u.radius - 10) { u.x = GAME_CONFIG.width - u.radius - 10; u.vx = -Math.abs(u.vx); }
            if (u.y < u.radius + 10) { u.y = u.radius + 10; u.vy = Math.abs(u.vy); }
            if (u.y > GAME_CONFIG.height - u.radius - 16) {
              // UFO xâm nhập sâu xuống quấy rối Trạm Chỉ huy
              u.y = 48;
              this.stationHp = Math.max(0, this.stationHp - 6);
              this.addPopup(u.x, 56, L.stationHit, '#fb7185');
            }

            if (u.fireCd <= 0 && p && p.deadTimer <= 0) {
              const ang = Math.atan2(p.y - u.y, p.x - u.x);
              if (u.type === 'BOMBER') {
                for (let k = -2; k <= 2; k++) this.fireEnemyBullet(u.x, u.y, ang + k * 0.22, spec.bulletSpeed, '#a78bfa', 6);
              } else if (u.type === 'BLASTER') {
                this.fireEnemyBullet(u.x, u.y, ang - 0.14, spec.bulletSpeed, '#fbbf24', 5);
                this.fireEnemyBullet(u.x, u.y, ang + 0.14, spec.bulletSpeed, '#fbbf24', 5);
              } else {
                this.fireEnemyBullet(u.x, u.y, ang, spec.bulletSpeed, u.color, 5);
              }
              u.fireCd = spec.fireCd * (0.85 + Math.random() * 0.45);
            }

            if (p && p.deadTimer <= 0 && circleHit(u.x, u.y, u.radius * 0.85, p.x, p.y, p.radius * 0.88)) {
              this.damagePlayer('ufo');
              this.destroyUfo(i, false);
            }
          }
        },

        updateBoss(dt) {
          const b = this.boss;
          if (!b) return;

          const newPhase = b.hp > b.maxHp * 0.66 ? 1 : (b.hp > b.maxHp * 0.33 ? 2 : 3);
          if (newPhase !== b.phase) { b.phase = newPhase; this.showWaveBanner(LX.phase + ' ' + newPhase); audio.bossAlert(); this.addParticles(b.x, b.y, 30, ['#fb7185', '#fbbf24', '#fff'], 200); if (newPhase === 3) { this.spawnUfo('SCOUT'); this.spawnUfo('INTERCEPTOR'); } }
          b.x += b.vx * dt * (b.phase === 3 ? 1.6 : b.phase === 2 ? 1.35 : 1);
          if (b.x < 90) { b.x = 90; b.vx = Math.abs(b.vx); }
          if (b.x > GAME_CONFIG.width - 90) { b.x = GAME_CONFIG.width - 90; b.vx = -Math.abs(b.vx); }

          if (b.telegraphTimer > 0) {
            b.telegraphTimer -= dt;
            if (b.telegraphTimer <= 0) {
              const p = this.player;
              const baseAng = p ? Math.atan2(p.y - b.y, p.x - b.x) : Math.PI / 2;
              if (b.telegraphMode === 'FAN') {
                const count = b.phase === 3 ? 9 : b.phase === 2 ? 7 : 5;
                for (let i = 0; i < count; i++) {
                  const off = (i - (count - 1) / 2) * 0.24;
                  this.fireEnemyBullet(b.x, b.y + 24, baseAng + off, 235, '#fb7185', 6);
                }
              } else if (b.telegraphMode === 'SPIRAL') {
                for (let i = 0; i < 14; i++) {
                  const ang2 = (Math.PI * 2 * i) / 14 + this.time * 2.2;
                  this.fireEnemyBullet(b.x, b.y, ang2, 175, '#f472b6', 5);
                }
              } else {
                for (let i = 0; i < 8; i++) {
                  const ang = (Math.PI * 2 * i) / 8 + this.time;
                  this.fireEnemyBullet(b.x, b.y, ang, 195, '#c084fc', 5.5);
                }
              }
              b.attackCd = b.telegraphMode === 'RING' || b.telegraphMode === 'SPIRAL' ? 2.1 : (b.phase === 3 ? 1.1 : b.phase === 2 ? 1.35 : 1.8);
            }
          } else {
            b.attackCd -= dt;
            if (b.attackCd <= 0) {
              b.telegraphTimer = 0.55;
              b.telegraphMode = b.phase === 3 ? (Math.random() < 0.45 ? 'SPIRAL' : 'FAN') : (b.phase === 2 && Math.random() < 0.5) ? 'RING' : 'FAN';
            }
          }

          if (this.player && this.player.deadTimer <= 0 && circleHit(b.x, b.y, b.radius * 0.85, this.player.x, this.player.y, this.player.radius)) {
            this.damagePlayer('boss');
          }
        },

        updateBullets(dt, enemyScale) {
          for (let i = this.bullets.length - 1; i >= 0; i--) {
            const b = this.bullets[i];
            if (!b) continue;
            const spdScale = b.fromPlayer ? 1 : enemyScale;
            b.x += b.vx * spdScale * dt;
            b.y += b.vy * spdScale * dt;
            b.life -= dt;

            if (
              b.life <= 0 ||
              b.x < -12 || b.x > GAME_CONFIG.width + 12 ||
              b.y < -12 || b.y > GAME_CONFIG.height + 12
            ) {
              this.bullets.splice(i, 1);
              continue;
            }

            // Va chạm thiên thạch
            let hitAst = false;
            for (let j = this.asteroids.length - 1; j >= 0; j--) {
              const a = this.asteroids[j];
              if (circleHit(b.x, b.y, b.radius, a.x, a.y, a.r * 0.92)) {
                hitAst = true;
                if (b.fromPlayer && !a.metal) {
                  a.hp -= b.dmg;
                  audio.hit();
                  this.addParticles(b.x, b.y, 6, ['#f59e0b', '#fde68a'], 90);
                  if (a.hp <= 0) {
                    audio.explode(false);
                    this.addScore(50);
                    this.addParticles(a.x, a.y, 16, ['#d97706', '#78716c'], 135);
                    if (Math.random() < 0.25) this.spawnPowerup(a.x, a.y);
                    this.asteroids.splice(j, 1);
                  }
                } else {
                  audio.hit();
                  this.addParticles(b.x, b.y, 4, ['#cbd5e1', '#fff'], 70);
                }
                break;
              }
            }
            if (hitAst) { this.bullets.splice(i, 1); continue; }

            if (b.fromPlayer) {
              let consumed = false;
              for (let j = this.ufos.length - 1; j >= 0; j--) {
                const u = this.ufos[j];
                if (circleHit(b.x, b.y, b.radius + 2, u.x, u.y, u.radius)) {
                  u.hp -= b.dmg;
                  consumed = true;
                  if (u.hp <= 0) {
                    this.destroyUfo(j, false);
                  } else {
                    audio.hit();
                    this.addParticles(b.x, b.y, 6, ['#fff', u.color], 95);
                  }
                  break;
                }
              }
              if (!consumed && this.boss && circleHit(b.x, b.y, b.radius + 2, this.boss.x, this.boss.y, this.boss.radius)) {
                this.boss.hp -= b.dmg;
                consumed = true;
                audio.hit();
                this.addParticles(b.x, b.y, 7, ['#fbbf24', '#fb7185'], 110);
                if (this.boss.hp <= 0) {
                  audio.explode(true);
                  this.addShake(16, 0.65);
                  this.addScore(this.boss.score);
                  this.addParticles(this.boss.x, this.boss.y, 55, ['#fbbf24', '#fb7185', '#c084fc', '#fff'], 260);
                  this.boss = null;
                }
              }
              if (consumed) { this.bullets.splice(i, 1); continue; }
            } else if (this.player && this.player.deadTimer <= 0) {
              if (circleHit(b.x, b.y, b.radius, this.player.x, this.player.y, this.player.radius * 0.85)) {
                this.bullets.splice(i, 1);
                this.damagePlayer();
                break;
              }
            }
          }
        },

        updatePowerups(dt) {
          for (let i = this.powerups.length - 1; i >= 0; i--) {
            const pu = this.powerups[i];
            pu.life -= dt;
            if (pu.life <= 0) {
              this.powerups.splice(i, 1);
              continue;
            }
            if (this.player && this.player.deadTimer <= 0 && circleHit(this.player.x, this.player.y, this.player.radius + 8, pu.x, pu.y, pu.radius)) {
              this.applyPowerup(pu);
              this.powerups.splice(i, 1);
            }
          }
        },

        updateParticles(dt) {
          for (let i = this.particles.length - 1; i >= 0; i--) {
            const pt = this.particles[i];
            pt.x += pt.vx * dt;
            pt.y += pt.vy * dt;
            pt.life -= dt;
            if (pt.life <= 0) this.particles.splice(i, 1);
          }
          for (let i = this.popups.length - 1; i >= 0; i--) {
            const pop = this.popups[i];
            pop.y -= 28 * dt;
            pop.life -= dt;
            if (pop.life <= 0) this.popups.splice(i, 1);
          }
        },

        completeSector() {
          audio.sectorClear();
          if (this.sectorIdx >= SECTOR_CONFIG.length - 1) {
            dom.endBadge.textContent = L.endBadgeWin;
            dom.endBadge.className = 'text-xs uppercase tracking-widest text-emerald-300 font-semibold mb-1';
            dom.endTitle.textContent = 'CAMPAIGN COMPLETE';
            dom.endTitle.className = 'font-display text-2xl sm:text-3xl font-black text-amber-300 mb-2';
            dom.endSubtitle.textContent = L.endSubWin;
            dom.endScore.textContent = String(this.score);
            dom.endHiScore.textContent = String(this.hiScore);
            document.getElementById('sd-endStats').textContent = LX.stats(Object.values(this.kills).reduce((a,b)=>a+b,0), Math.round(this.runTime), this.waveIdx + 1);
            document.getElementById('sd-endCause').textContent = '';
            audio.victory();
            this.setState('CAMPAIGN_COMPLETE');
            return;
          }

          const cfg = SECTOR_CONFIG[this.sectorIdx];
          if (this.sectorIdx + 1 > this.unlocked && this.sectorIdx + 1 < SECTOR_CONFIG.length) { this.unlocked = this.sectorIdx + 1; localStorage.setItem('sd_unlocked_v1', String(this.unlocked)); this.addPopup(GAME_CONFIG.width/2, 120, LX.unlock, '#34d399'); }
          const k = this.kills;
          dom.clearTitle.textContent = `${L.sectorWord} ${cfg.code} ${L.cleared}`;
          dom.clrScout.textContent = `${k.SCOUT || 0} • ${(k.SCOUT || 0) * 100}`;
          dom.clrSpeed.textContent = `${k.SPEED || 0} • ${(k.SPEED || 0) * 200}`;
          dom.clrBlaster.textContent = `${k.BLASTER || 0} • ${(k.BLASTER || 0) * 300}`;
          dom.clrArmor.textContent = `${k.ARMOR || 0} • ${(k.ARMOR || 0) * 400}`;
          dom.clrTotal.textContent = String(this.sectorScore);
          this.setState('SECTOR_CLEAR');
        },

        // =========================================================
        // 6. RENDERING
        // =========================================================
        render() {
          const cfg = SECTOR_CONFIG[this.sectorIdx];
          const dpr = Math.min(this.quality < 0.7 ? 1.25 : 2, window.devicePixelRatio || 1);
          if (canvas.width !== Math.round(GAME_CONFIG.width * dpr)) { canvas.width = Math.round(GAME_CONFIG.width * dpr); canvas.height = Math.round(GAME_CONFIG.height * dpr); }
          ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
          ctx.save();

          if (this.shakeTimer > 0) {
            const sx = (Math.random() - 0.5) * this.shakeMag * 2;
            const sy = (Math.random() - 0.5) * this.shakeMag * 2;
            ctx.translate(sx, sy);
          }

          // Nền gradient khu vực
          const grad = ctx.createLinearGradient(0, 0, 0, GAME_CONFIG.height);
          grad.addColorStop(0, cfg.bgTop);
          grad.addColorStop(1, cfg.bgBottom);
          ctx.fillStyle = grad;
          ctx.fillRect(0, 0, GAME_CONFIG.width, GAME_CONFIG.height);

          // Hành tinh nền nhẹ
          this.drawAstro(cfg);

          // Sao parallax
          for (const s of this.stars) {
            ctx.fillStyle = `rgba(226, 232, 240, ${s.alpha})`;
            ctx.beginPath();
            ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
            ctx.fill();
          }

          // Vùng hấp dẫn
          for (const g of this.gravityZones) {
            ctx.save();
            ctx.strokeStyle = 'rgba(56, 189, 248, 0.35)';
            ctx.setLineDash([6, 6]);
            ctx.lineWidth = 1.5;
            ctx.beginPath();
            ctx.arc(g.x, g.y, g.r, this.time * 0.6, this.time * 0.6 + Math.PI * 2);
            ctx.stroke();
            ctx.restore();
          }

          // Vùng năng lượng nguy hiểm
          for (const h of this.hazards) {
            const pulse = 0.85 + Math.sin(this.time * 5 + h.pulse) * 0.14;
            ctx.fillStyle = 'rgba(244, 63, 94, 0.16)';
            ctx.beginPath();
            ctx.arc(h.x, h.y, h.r * pulse, 0, Math.PI * 2);
            ctx.fill();
            ctx.strokeStyle = 'rgba(251, 113, 133, 0.75)';
            ctx.lineWidth = 2;
            ctx.stroke();
          }

          // Thiên thạch
          for (const a of this.asteroids) {
            ctx.save();
            ctx.translate(a.x, a.y);
            ctx.rotate(a.rot);
            ctx.beginPath();
            const sides = 7;
            for (let i = 0; i < sides; i++) {
              const ang = (Math.PI * 2 * i) / sides;
              const rad = a.r * (i % 2 === 0 ? 1 : 0.78);
              if (i === 0) ctx.moveTo(Math.cos(ang) * rad, Math.sin(ang) * rad);
              else ctx.lineTo(Math.cos(ang) * rad, Math.sin(ang) * rad);
            }
            ctx.closePath();
            ctx.fillStyle = a.metal ? '#475569' : '#78350f';
            ctx.fill();
            ctx.strokeStyle = a.metal ? '#cbd5e1' : '#f59e0b';
            ctx.lineWidth = 2;
            ctx.stroke();
            ctx.restore();
          }

          // Power-ups
          for (const pu of this.powerups) {
            const blink = pu.life < 2.5 ? Math.floor(this.time * 10) % 2 === 0 : true;
            if (!blink) continue;
            ctx.save();
            ctx.translate(pu.x, pu.y);
            ctx.fillStyle = 'rgba(15, 23, 42, 0.92)';
            ctx.beginPath();
            ctx.arc(0, 0, pu.radius, 0, Math.PI * 2);
            ctx.fill();
            ctx.strokeStyle = pu.color;
            ctx.lineWidth = 2.5;
            ctx.stroke();
            ctx.fillStyle = pu.color;
            ctx.font = 'bold 8px Orbitron, sans-serif';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText(pu.label, 0, 0.5);
            ctx.restore();
          }

          // UFOs
          for (const u of this.ufos) {
            this.drawUfo(u);
          }

          // Boss Mothership
          if (this.boss) {
            this.drawBoss(this.boss);
          }

          // Phi thuyền người chơi
          if (this.player && this.player.deadTimer <= 0) {
            this.drawPlayerShip(this.player);
          }

          // Tinh vân (vẽ bán trong suốt phía trên để tạo cảm giác che khuất)
          for (const n of this.nebulae) {
            const ng = ctx.createRadialGradient(n.x, n.y, 6, n.x, n.y, n.r);
            ng.addColorStop(0, cfg.accent + '3d');
            ng.addColorStop(1, 'rgba(168, 85, 247, 0)');
            ctx.fillStyle = ng;
            ctx.beginPath();
            ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
            ctx.fill();
          }

          // Laser / Plasma bolts
          for (const b of this.bullets) {
            ctx.save();
            ctx.translate(b.x, b.y);
            ctx.rotate(b.angle);
            ctx.fillStyle = b.color;
            ctx.fillRect(-9, -2.5, 18, 5);
            ctx.fillStyle = '#ffffff';
            ctx.fillRect(-5, -1, 10, 2);
            ctx.restore();
          }

          // Particles
          for (const pt of this.particles) {
            ctx.globalAlpha = Math.max(0, pt.life / pt.maxLife);
            ctx.fillStyle = pt.color;
            ctx.fillRect(pt.x - pt.size / 2, pt.y - pt.size / 2, pt.size, pt.size);
          }
          ctx.globalAlpha = 1;

          // Floating popups
          ctx.font = 'bold 11px Orbitron, sans-serif';
          ctx.textAlign = 'center';
          for (const pop of this.popups) {
            ctx.fillStyle = pop.color;
            ctx.fillText(pop.text, pop.x, pop.y);
          }

          // Hiệu ứng Time Warp
          if (this.warpTimer > 0) {
            ctx.strokeStyle = 'rgba(52, 211, 153, 0.55)';
            ctx.lineWidth = 5;
            ctx.strokeRect(2.5, 2.5, GAME_CONFIG.width - 5, GAME_CONFIG.height - 5);
          }

          ctx.restore();
        },


        // Systematic astronomical backdrop per sector: real named bodies,
        // deterministic layout, gentle parallax, never obscures gameplay.

        // 29 real astronomical objects crossing the screen continuously:
        // each enters from a random edge and travels in a straight line at
        // a random angle to a different edge, then a fresh random object
        // enters in its place.
        ASTRO_CATALOG: [
          ['sun','Mặt Trời','Sun','Soleil','star','#fef9c3','#f59e0b'],
          ['mercury','Sao Thủy','Mercury','Mercure','rocky','#e7e5e4','#57534e'],
          ['venus','Sao Kim','Venus','Vénus','swirl','#fde68a','#b45309'],
          ['earth','Trái Đất','Earth','Terre','earth','#7dd3fc','#1d4ed8'],
          ['mars','Sao Hỏa','Mars','Mars','rocky','#fdba74','#9a3412'],
          ['jupiter','Sao Mộc','Jupiter','Jupiter','gas','#fde68a','#92400e'],
          ['saturn','Sao Thổ','Saturn','Saturne','ring','#fef3c7','#b45309'],
          ['uranus','Sao Thiên Vương','Uranus','Uranus','ring2','#a5f3fc','#0e7490'],
          ['neptune','Sao Hải Vương','Neptune','Neptune','swirl','#93c5fd','#1e3a8a'],
          ['pluto','Sao Diêm Vương','Pluto','Pluton','rocky','#fde68a','#78716c'],
          ['ceres','Ceres','Ceres','Cérès','rocky','#d6d3d1','#57534e'],
          ['vesta','Vesta','Vesta','Vesta','rocky','#fde68a','#92400e'],
          ['moon','Mặt Trăng','Moon','Lune','rocky','#f8fafc','#64748b'],
          ['europa','Europa','Europa','Europe','ice','#fef9c3','#a16207'],
          ['io','Io','Io','Io','rocky','#fde047','#a16207'],
          ['ganymede','Ganymede','Ganymede','Ganymède','ice','#e7e5e4','#78716c'],
          ['titan','Titan','Titan','Titan','swirl','#fdba74','#9a3412'],
          ['enceladus','Enceladus','Enceladus','Encelade','ice','#f0f9ff','#7dd3fc'],
          ['triton','Triton','Triton','Triton','ice','#fbcfe8','#9d174d'],
          ['charon','Charon','Charon','Charon','rocky','#e7e5e4','#57534e'],
          ['halley','Sao chổi Halley','Halley’s Comet','Comète de Halley','comet','#f8fafc','#38bdf8'],
          ['orion','Tinh vân Orion','Orion Nebula','Nébuleuse d’Orion','nebula','#f9a8d4','#7c3aed'],
          ['pleiades','Cụm sao Tua Rua','Pleiades','Pléiades','cluster','#bae6fd','#2563eb'],
          ['andromeda','Thiên hà Andromeda','Andromeda Galaxy','Galaxie d’Andromède','galaxy','#fda4af','#7c2d12'],
          ['milkyway','Dải Ngân Hà','Milky Way','Voie lactée','galaxy','#e0e7ff','#4338ca'],
          ['redgiant','Sao khổng lồ đỏ','Red giant','Géante rouge','star','#fecaca','#991b1b'],
          ['whitedwarf','Sao lùn trắng','White dwarf','Naine blanche','star','#ffffff','#93c5fd'],
          ['pulsar','Sao xung','Pulsar','Pulsar','pulsar','#e0f2fe','#0284c7'],
          ['blackhole','Hố đen','Black hole','Trou noir','blackhole','#fde68a','#7c2d12']
        ],
        // Each astronomical object enters from a random one of the four
        // edges and travels in a straight line at a random angle toward a
        // random point on a different edge; when it leaves, a fresh random
        // object from the 29-object catalog enters in its place.
        spawnAstroTraveler(hero, R, initial) {
          const W = GAME_CONFIG.width, H = GAME_CONFIG.height;
          const cat = this.ASTRO_CATALOG;
          const used = new Set((this.astroTravelers || []).map(t => t.idx));
          let idx = Math.floor(Math.random() * cat.length);
          for (let k = 0; k < 40 && used.has(idx); k++) idx = Math.floor(Math.random() * cat.length);
          const margin = hero ? 190 : 110;
          const edgePoint = (edge) => {
            if (edge === 0) return { x: Math.random() * W, y: -margin };
            if (edge === 1) return { x: Math.random() * W, y: H + margin };
            if (edge === 2) return { x: -margin, y: Math.random() * H };
            return { x: W + margin, y: Math.random() * H };
          };
          let entry = null, exit = null;
          for (let k = 0; k < 60; k++) {
            const e1 = Math.floor(Math.random() * 4);
            let e2 = Math.floor(Math.random() * 4);
            if (e2 === e1) e2 = (e2 + 1 + Math.floor(Math.random() * 3)) % 4;
            entry = edgePoint(e1); exit = edgePoint(e2);
            // Keep the straight path crossing the visible field, not just
            // clipping a corner: distance from screen centre to segment.
            const dx = exit.x - entry.x, dy = exit.y - entry.y;
            const len2 = dx * dx + dy * dy;
            let t = ((W / 2 - entry.x) * dx + (H / 2 - entry.y) * dy) / len2;
            t = Math.max(0, Math.min(1, t));
            const cx = entry.x + dx * t, cy = entry.y + dy * t;
            if (Math.hypot(W / 2 - cx, H / 2 - cy) < (hero ? 270 : 310)) break;
          }
          const dx = exit.x - entry.x, dy = exit.y - entry.y;
          const len = Math.hypot(dx, dy) || 1;
          const speed = hero ? 24 + Math.random() * 8 : 14 + Math.random() * 8;
          const progress = initial ? 0.12 + Math.random() * 0.55 : 0;
          return {
            idx, hero, R, margin,
            x: entry.x + dx * progress, y: entry.y + dy * progress,
            vx: dx / len * speed, vy: dy / len * speed,
            exitX: exit.x, exitY: exit.y,
            surge: 0, surgeCd: 0.8 + Math.random() * 1.8, surgeMul: 1,
            spin: Math.random() < 0.5 ? -1 : 1
          };
        },
        pickAstroScene() {
          this.astroTravelers = [];
          this.astroTravelers.push(this.spawnAstroTraveler(true, 54, true));
          [20, 27, 20].forEach(R => this.astroTravelers.push(this.spawnAstroTraveler(false, R, true)));
          this.astroScene = { hero: this.astroTravelers[0].idx };
          this.astroPrev = null;
          this.astroFade = 1;
        },
        updateAstroTravelers(dt) {
          if (!this.astroTravelers) return;
          const f = (reducedMotion ? 0.25 : 1) * dt;
          const next = [];
          this.astroTravelers.forEach((t, i, all) => {
            t.x += t.vx * f; t.y += t.vy * f;
            const passed = (t.x - t.exitX) * t.vx + (t.y - t.exitY) * t.vy > 0;
            if (passed) {
              // Exclude objects already placed and those still travelling
              // so the four on screen never duplicate in the same frame.
              this.astroTravelers = next.concat(all.slice(i + 1));
              next.push(this.spawnAstroTraveler(t.hero, t.R, false));
            } else next.push(t);
          });
          this.astroTravelers = next;
        },
        drawAstro(cfg) {
          const W = GAME_CONFIG.width, H = GAME_CONFIG.height;
          const px = this.player ? (this.player.x - W/2) * 0.012 : 0;
          const py = this.player ? (this.player.y - H/2) * 0.008 : 0;
          const seed = (n) => { let x = Math.sin(n * 127.1 + cfg.id * 311.7) * 43758.5453; return x - Math.floor(x); };
          const NM = { earth: LANG==='vi'?'Trái Đất':LANG==='fr'?'Terre':'Earth',
                       moon: LANG==='vi'?'Mặt Trăng':LANG==='fr'?'Lune':'Moon',
                       saturn: LANG==='vi'?'Sao Thổ':LANG==='fr'?'Saturne':'Saturn',
                       giant: LANG==='vi'?'Sao khổng lồ đỏ':LANG==='fr'?'Géante rouge':'Red giant',
                       galaxy: LANG==='vi'?'Thiên hà xa':LANG==='fr'?'Galaxie lointaine':'Distant galaxy' };
          const label2 = (txt, x, y) => { ctx.save(); ctx.font='700 11px sans-serif'; ctx.textAlign='center';
            ctx.shadowColor='rgba(0,0,0,.9)'; ctx.shadowBlur=4; ctx.fillStyle='rgba(241,245,249,.92)';
            ctx.fillText(txt, x, y); ctx.restore(); };
          const body = (x, y, r, c1, c2, label) => {
            const glow = ctx.createRadialGradient(x, y, r*0.7, x, y, r*1.45);
            glow.addColorStop(0, 'rgba(125,211,252,0.20)'); glow.addColorStop(1, 'rgba(125,211,252,0)');
            ctx.fillStyle = glow; ctx.beginPath(); ctx.arc(x, y, r*1.45, 0, Math.PI*2); ctx.fill();
            const g = ctx.createRadialGradient(x - r*0.45, y - r*0.45, r*0.08, x, y, r*1.05);
            g.addColorStop(0, c1); g.addColorStop(0.55, c2); g.addColorStop(0.88, 'rgba(2,6,23,0.55)'); g.addColorStop(1, 'rgba(2,6,23,0.92)');
            ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI*2); ctx.fill();
            ctx.save(); ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI*2); ctx.clip();
            ctx.fillStyle = 'rgba(255,255,255,0.10)';
            for (let i = 0; i < 5; i++) ctx.fillRect(x - r, y - r + (i + seed(i + x)) * r * 0.42, r*2, r*0.10);
            ctx.fillStyle = 'rgba(0,0,0,0.20)';
            for (let i = 0; i < 7; i++) { ctx.beginPath(); ctx.arc(x + (seed(i*3+x)-0.5)*r*1.5, y + (seed(i*7+y)-0.5)*r*1.5, 2 + seed(i+x)*r*0.09, 0, Math.PI*2); ctx.fill(); }
            const term = ctx.createLinearGradient(x - r, y, x + r, y);
            term.addColorStop(0, 'rgba(255,255,255,0.14)'); term.addColorStop(0.55, 'rgba(0,0,0,0)'); term.addColorStop(1, 'rgba(0,0,10,0.55)');
            ctx.fillStyle = term; ctx.fillRect(x - r, y - r, r*2, r*2);
            ctx.restore();
            ctx.save(); ctx.strokeStyle='rgba(186,230,253,0.65)'; ctx.lineWidth=1.6;
            ctx.beginPath(); ctx.arc(x, y, r-0.8, Math.PI*0.75, Math.PI*1.55); ctx.stroke(); ctx.restore();
            if (label) label2(label, x, y + r + 15);
          };
          const earthMoon = (ex, ey) => {
            const R = 62, orbA = 118, orbB = 40, tilt = -0.32;
            const ang = this.time * 0.22 + 2.2;
            const mx = ex + Math.cos(ang)*orbA*Math.cos(tilt) - Math.sin(ang)*orbB*Math.sin(tilt);
            const my = ey + Math.cos(ang)*orbA*Math.sin(tilt) + Math.sin(ang)*orbB*Math.cos(tilt);
            const behind = Math.sin(ang) < 0;
            const drawMoon = () => {
              const mr = 17;
              const mg = ctx.createRadialGradient(mx-mr*0.45, my-mr*0.45, 2, mx, my, mr*1.05);
              mg.addColorStop(0,'#f8fafc'); mg.addColorStop(0.55,'#cbd5e1'); mg.addColorStop(1,'#475569');
              ctx.fillStyle = mg; ctx.beginPath(); ctx.arc(mx, my, mr, 0, Math.PI*2); ctx.fill();
              ctx.save(); ctx.beginPath(); ctx.arc(mx, my, mr, 0, Math.PI*2); ctx.clip();
              [[-6,-4,4.5],[5,3,3.4],[-1,8,2.6],[8,-7,2.2],[-10,6,2.4]].forEach(c=>{
                ctx.fillStyle='rgba(100,116,139,.55)'; ctx.beginPath(); ctx.arc(mx+c[0], my+c[1], c[2], 0, Math.PI*2); ctx.fill();
                ctx.strokeStyle='rgba(248,250,252,.5)'; ctx.lineWidth=1; ctx.stroke(); });
              const sh = ctx.createLinearGradient(mx-mr, my, mx+mr, my);
              sh.addColorStop(0,'rgba(255,255,255,.18)'); sh.addColorStop(0.6,'rgba(0,0,0,0)'); sh.addColorStop(1,'rgba(0,0,10,.5)');
              ctx.fillStyle=sh; ctx.fillRect(mx-mr, my-mr, mr*2, mr*2); ctx.restore();
              label2(NM.moon, mx, my + mr + 14);
            };
            ctx.save(); ctx.translate(ex, ey); ctx.rotate(tilt);
            ctx.strokeStyle='rgba(186,230,253,0.40)'; ctx.lineWidth=1.4; ctx.setLineDash([5,6]);
            ctx.beginPath(); ctx.ellipse(0, 0, orbA, orbB, 0, 0, Math.PI*2); ctx.stroke(); ctx.restore();
            if (behind) drawMoon();
            // Earth: oceans, continents, ice caps, clouds, atmosphere
            const glow = ctx.createRadialGradient(ex, ey, R*0.75, ex, ey, R*1.5);
            glow.addColorStop(0,'rgba(56,189,248,0.35)'); glow.addColorStop(1,'rgba(56,189,248,0)');
            ctx.fillStyle=glow; ctx.beginPath(); ctx.arc(ex, ey, R*1.5, 0, Math.PI*2); ctx.fill();
            const og = ctx.createRadialGradient(ex-R*0.45, ey-R*0.45, R*0.08, ex, ey, R*1.05);
            og.addColorStop(0,'#7dd3fc'); og.addColorStop(0.5,'#0284c7'); og.addColorStop(0.85,'#1e3a8a'); og.addColorStop(1,'#0b1026');
            ctx.fillStyle=og; ctx.beginPath(); ctx.arc(ex, ey, R, 0, Math.PI*2); ctx.fill();
            ctx.save(); ctx.beginPath(); ctx.arc(ex, ey, R, 0, Math.PI*2); ctx.clip();
            const blob=(pts,col)=>{ ctx.fillStyle=col; ctx.beginPath();
              pts.forEach((q,i)=>{ const X=ex+q[0]*R, Y=ey+q[1]*R; if(i===0)ctx.moveTo(X,Y); else ctx.quadraticCurveTo(ex+pts[i-1][0]*R, ey+pts[i-1][1]*R, X, Y); });
              ctx.closePath(); ctx.fill(); };
            blob([[-0.72,-0.42],[-0.38,-0.62],[-0.05,-0.45],[-0.12,-0.12],[-0.42,0.02],[-0.66,-0.08]],'#22c55e');
            blob([[-0.30,0.10],[0.02,0.02],[0.10,0.38],[-0.08,0.68],[-0.34,0.52],[-0.44,0.24]],'#16a34a');
            blob([[0.16,-0.58],[0.58,-0.48],[0.72,-0.14],[0.44,0.06],[0.20,-0.16]],'#4ade80');
            blob([[0.34,0.16],[0.66,0.24],[0.58,0.52],[0.30,0.44]],'#d6b25e');
            blob([[0.52,0.58],[0.80,0.62],[0.74,0.86],[0.48,0.80]],'#65a30d');
            ctx.fillStyle='rgba(248,250,252,.95)';
            ctx.beginPath(); ctx.ellipse(ex, ey-R*0.94, R*0.42, R*0.16, 0, 0, Math.PI*2); ctx.fill();
            ctx.beginPath(); ctx.ellipse(ex, ey+R*0.96, R*0.55, R*0.15, 0, 0, Math.PI*2); ctx.fill();
            ctx.strokeStyle='rgba(255,255,255,.75)'; ctx.lineCap='round';
            [[-0.55,-0.25,0.5,7],[-0.15,0.28,0.65,6],[0.25,-0.38,0.45,5],[0.05,0.62,0.55,5]].forEach(c=>{
              ctx.lineWidth=c[3]; ctx.beginPath();
              ctx.arc(ex+c[0]*R, ey+c[1]*R, c[2]*R*0.55, Math.PI*1.05, Math.PI*1.75); ctx.stroke(); });
            const term=ctx.createLinearGradient(ex-R,ey,ex+R,ey);
            term.addColorStop(0,'rgba(255,255,255,.16)'); term.addColorStop(0.55,'rgba(0,0,0,0)'); term.addColorStop(1,'rgba(0,0,12,.58)');
            ctx.fillStyle=term; ctx.fillRect(ex-R,ey-R,R*2,R*2);
            ctx.restore();
            ctx.save(); ctx.strokeStyle='rgba(125,211,252,.9)'; ctx.lineWidth=2.2;
            ctx.beginPath(); ctx.arc(ex, ey, R-1, Math.PI*0.72, Math.PI*1.58); ctx.stroke(); ctx.restore();
            label2(NM.earth, ex, ey + R + 16);
            if (!behind) drawMoon();
          };
          const cluster = (cx, cy, n, spread, col) => {
            for (let i = 0; i < n; i++) {
              const a = seed(i + cx) * Math.PI * 2, d = Math.pow(seed(i*2 + cy), 0.6) * spread;
              ctx.globalAlpha = 0.25 + seed(i*3) * 0.6; ctx.fillStyle = col;
              ctx.beginPath(); ctx.arc(cx + Math.cos(a)*d - px*1.6, cy + Math.sin(a)*d*0.62 - py*1.6, 0.8 + seed(i*5)*1.7, 0, Math.PI*2); ctx.fill();
            }
            ctx.globalAlpha = 1;
          };
          const comet = (speed, y0, col) => {
            const t = ((this.time * speed + cfg.id * 0.37) % 1.4) / 1.4;
            const x = W + 90 - t * (W + 260), y = y0 + Math.sin(t * 5) * 26;
            const grad = ctx.createLinearGradient(x, y, x + 130, y - 34);
            grad.addColorStop(0, col); grad.addColorStop(1, 'rgba(255,255,255,0)');
            ctx.strokeStyle = grad; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 130, y - 34); ctx.stroke();
            ctx.fillStyle = '#f8fafc'; ctx.beginPath(); ctx.arc(x, y, 3.2, 0, Math.PI*2); ctx.fill();
          };
          const cat = this.ASTRO_CATALOG;
          if (!this.astroScene) this.pickAstroScene();
          const nameOf = (o) => LANG === 'vi' ? o[1] : LANG === 'fr' ? o[3] : o[2];
          const drawObject = (idx, x, y, R, hero) => {
            const o = cat[idx], kind = o[4], nm = nameOf(o);
            if (kind === 'earth' && hero) { earthMoon(x, y); return; }
            if (kind === 'nebula') {
              [[0,0,R*1.9,'236,72,153'],[-R*0.7,R*0.3,R*1.3,'168,85,247'],[R*0.7,-R*0.3,R*1.4,'56,189,248']].forEach(n => {
                const g = ctx.createRadialGradient(x+n[0], y+n[1], 6, x+n[0], y+n[1], n[2]);
                g.addColorStop(0, 'rgba(' + n[3] + ',0.26)'); g.addColorStop(1, 'rgba(' + n[3] + ',0)');
                ctx.fillStyle = g; ctx.fillRect(x-R*2.2, y-R*2.2, R*4.4, R*4.4); });
              cluster(x, y, hero ? 70 : 30, R*1.1, '#e9d5ff'); label2(nm, x, y + R*1.35); return;
            }
            if (kind === 'galaxy') {
              ctx.save(); ctx.translate(x, y); ctx.rotate(-0.5);
              for (let arm = 0; arm < 2; arm++) for (let i = 0; i < 80; i++) {
                const t2 = i / 80, a = arm * Math.PI + t2 * 4.2, rr = 5 + t2 * R * 1.7;
                ctx.globalAlpha = 0.6 * (1 - t2) + 0.08; ctx.fillStyle = i % 6 ? o[5] : '#bae6fd';
                ctx.beginPath(); ctx.arc(Math.cos(a)*rr, Math.sin(a)*rr*0.42, 1 + (1-t2)*2.2, 0, Math.PI*2); ctx.fill(); }
              ctx.restore(); ctx.globalAlpha = 1; label2(nm, x, y + R*1.15); return;
            }
            if (kind === 'cluster') { cluster(x, y, hero ? 90 : 40, R*1.2, o[5]); label2(nm, x, y + R*1.3); return; }
            if (kind === 'comet') {
              const grad = ctx.createLinearGradient(x, y, x + R*2.6, y - R*0.8);
              grad.addColorStop(0, 'rgba(186,230,253,0.9)'); grad.addColorStop(1, 'rgba(255,255,255,0)');
              ctx.strokeStyle = grad; ctx.lineWidth = Math.max(3, R*0.14); ctx.lineCap = 'round';
              ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + R*2.6, y - R*0.8); ctx.stroke();
              body(x, y, R*0.42, o[5], o[6], nm); return;
            }
            if (kind === 'pulsar') {
              const a = this.time * 1.6;
              ctx.save(); ctx.translate(x, y); ctx.rotate(a);
              const bg = ctx.createLinearGradient(-R*2.4, 0, R*2.4, 0);
              bg.addColorStop(0, 'rgba(125,211,252,0)'); bg.addColorStop(0.5, 'rgba(224,242,254,0.75)'); bg.addColorStop(1, 'rgba(125,211,252,0)');
              ctx.fillStyle = bg; ctx.beginPath();
              ctx.moveTo(-R*2.4, -3); ctx.lineTo(0, -R*0.16); ctx.lineTo(R*2.4, -3); ctx.lineTo(R*2.4, 3); ctx.lineTo(0, R*0.16); ctx.lineTo(-R*2.4, 3);
              ctx.closePath(); ctx.fill(); ctx.restore();
              body(x, y, R*0.4, o[5], o[6], nm); return;
            }
            if (kind === 'blackhole') {
              // Gravity reach: dashed amber ring, brighter when ship is inside
              const pd = this.player ? Math.hypot(this.player.x - x, this.player.y - y) : 1e9;
              const inside = pd < R * 3.4;
              ctx.save();
              ctx.strokeStyle = inside ? 'rgba(251,191,36,0.85)' : 'rgba(251,191,36,0.30)';
              ctx.lineWidth = inside ? 2.2 : 1.4;
              ctx.setLineDash([7, 9]);
              ctx.lineDashOffset = -this.time * 26;
              ctx.beginPath(); ctx.arc(x, y, R * 3.4, 0, Math.PI * 2); ctx.stroke();
              ctx.restore();
              ctx.save(); ctx.translate(x, y); ctx.rotate(-0.28);
              for (let i = 0; i < 90; i++) { const a = seed(i) * Math.PI * 2, rr = R*0.75 + seed(i*2) * R*0.85;
                ctx.globalAlpha = 0.2 + seed(i*3)*0.6; ctx.fillStyle = i % 3 ? '#fcd34d' : '#fdba74';
                ctx.fillRect(Math.cos(a)*rr, Math.sin(a)*rr*0.34, 2.4, 1.6); }
              ctx.restore(); ctx.globalAlpha = 1;
              ctx.fillStyle = '#000'; ctx.beginPath(); ctx.arc(x, y, R*0.52, 0, Math.PI*2); ctx.fill();
              ctx.strokeStyle = 'rgba(253,224,71,0.9)'; ctx.lineWidth = 2.4;
              ctx.beginPath(); ctx.arc(x, y, R*0.56, 0, Math.PI*2); ctx.stroke();
              label2(nm, x, y + R*1.25); return;
            }
            if (kind === 'ring' || kind === 'ring2') {
              const tilt = kind === 'ring' ? -0.24 : 0.5;
              ctx.save(); ctx.translate(x, y); ctx.rotate(tilt);
              ctx.strokeStyle = 'rgba(226,232,240,0.35)'; ctx.lineWidth = Math.max(3, R*0.12);
              ctx.beginPath(); ctx.ellipse(0, 0, R*1.95, R*0.55, 0, Math.PI, Math.PI*2); ctx.stroke(); ctx.restore();
              body(x, y, R, o[5], o[6], nm);
              ctx.save(); ctx.translate(x, y); ctx.rotate(tilt);
              ctx.strokeStyle = kind === 'ring' ? 'rgba(253,230,138,0.75)' : 'rgba(165,243,252,0.7)';
              ctx.lineWidth = Math.max(4, R*0.16);
              ctx.beginPath(); ctx.ellipse(0, 0, R*1.95, R*0.55, 0, 0.08*Math.PI, 0.92*Math.PI); ctx.stroke();
              ctx.lineWidth = Math.max(2, R*0.07);
              ctx.beginPath(); ctx.ellipse(0, 0, R*2.3, R*0.66, 0, 0.08*Math.PI, 0.92*Math.PI); ctx.stroke(); ctx.restore();
              return;
            }
            body(x, y, R, o[5], o[6], nm);
            if (kind === 'gas' || kind === 'swirl') { // bands / cloud swirls + Great Red Spot for Jupiter
              ctx.save(); ctx.beginPath(); ctx.arc(x, y, R, 0, Math.PI*2); ctx.clip();
              for (let i = 0; i < 6; i++) { ctx.fillStyle = i % 2 ? 'rgba(255,255,255,0.13)' : 'rgba(120,53,15,0.16)';
                ctx.fillRect(x - R, y - R + i * R * 0.34, R*2, R*0.17); }
              if (o[0] === 'jupiter') { ctx.fillStyle = 'rgba(220,38,38,0.75)';
                ctx.beginPath(); ctx.ellipse(x + R*0.35, y + R*0.3, R*0.3, R*0.17, 0, 0, Math.PI*2); ctx.fill(); }
              ctx.restore();
            }
            if (kind === 'ice') { // cracks / geysers hint
              ctx.save(); ctx.strokeStyle = 'rgba(125,211,252,0.55)'; ctx.lineWidth = 1.3;
              for (let i = 0; i < 5; i++) { ctx.beginPath();
                ctx.moveTo(x - R*0.7 + seed(i+x)*R*0.5, y - R*0.6 + seed(i+y)*R*1.1);
                ctx.lineTo(x + seed(i*3+x)*R*0.7, y - R*0.4 + seed(i*5+y)*R*0.9); ctx.stroke(); }
              ctx.restore();
            }
          };
          if (!this.astroTravelers) this.pickAstroScene();
          ctx.save();
          this.astroTravelers.forEach(t => drawObject(t.idx, t.x, t.y, t.R, t.hero));
          ctx.restore();
        },
        drawBackdropPlanet(cfg) {
          ctx.save();
          ctx.globalAlpha = 0.22;
          ctx.fillStyle = cfg.accent;
          ctx.beginPath();
          ctx.arc(800, 105, 64, 0, Math.PI * 2);
          ctx.fill();
          if (cfg.planet === 'saturn') {
            ctx.strokeStyle = cfg.accent;
            ctx.lineWidth = 5;
            ctx.beginPath();
            ctx.ellipse(800, 105, 115, 24, -0.28, 0, Math.PI * 2);
            ctx.stroke();
          }
          ctx.restore();
        },

        drawPlayerShip(p) {
          if (p.invulnTimer > 0 && Math.floor(this.time * 16) % 2 === 0) return;
          ctx.save();
          ctx.translate(p.x, p.y);
          ctx.rotate(p.angle + Math.PI / 2);

          // Luồng động cơ
          if (p.thrusting) {
            const flame = 12 + Math.sin(this.time * 38) * 5;
            ctx.fillStyle = '#38bdf8';
            ctx.beginPath();
            ctx.moveTo(-6, 15);
            ctx.lineTo(0, 15 + flame);
            ctx.lineTo(6, 15);
            ctx.closePath();
            ctx.fill();
          }

          // Thân phi thuyền
          ctx.fillStyle = '#e2e8f0';
          ctx.beginPath();
          ctx.moveTo(0, -20);
          ctx.lineTo(16, 14);
          ctx.lineTo(5, 10);
          ctx.lineTo(-5, 10);
          ctx.lineTo(-16, 14);
          ctx.closePath();
          ctx.fill();

          // Buồng lái
          ctx.fillStyle = '#22d3ee';
          ctx.beginPath();
          ctx.arc(0, -2, 5.5, 0, Math.PI * 2);
          ctx.fill();

          ctx.restore();

          // Khiên năng lượng
          if (p.shieldTimer > 0) {
            ctx.strokeStyle = 'rgba(56, 189, 248, 0.85)';
            ctx.lineWidth = 2.5;
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.radius + 9, 0, Math.PI * 2);
            ctx.stroke();
          }
        },

        drawUfo(u) {
          ctx.save();
          ctx.translate(u.x, u.y);
          // Đĩa bay
          ctx.fillStyle = u.color;
          ctx.beginPath();
          ctx.ellipse(0, 2, u.radius, u.radius * 0.48, 0, 0, Math.PI * 2);
          ctx.fill();
          // Vòm kính
          ctx.fillStyle = '#e2e8f0';
          ctx.beginPath();
          ctx.arc(0, -2, u.radius * 0.46, Math.PI, 0);
          ctx.fill();
          // Đèn viền
          ctx.fillStyle = '#ffffff';
          ctx.fillRect(-u.radius * 0.55, 1, 3, 3);
          ctx.fillRect(u.radius * 0.45, 1, 3, 3);
          ctx.restore();

          if (u.maxHp > 1 && u.hp < u.maxHp) {
            ctx.fillStyle = 'rgba(15, 23, 42, 0.8)';
            ctx.fillRect(u.x - 16, u.y - u.radius - 9, 32, 4);
            ctx.fillStyle = '#34d399';
            ctx.fillRect(u.x - 16, u.y - u.radius - 9, 32 * (u.hp / u.maxHp), 4);
          }
        },

        drawBoss(b) {
          ctx.save();
          ctx.translate(b.x, b.y);
          if (b.telegraphTimer > 0) {
            ctx.strokeStyle = 'rgba(251, 113, 133, 0.9)';
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.arc(0, 0, b.radius + 14 + Math.sin(this.time * 30) * 4, 0, Math.PI * 2);
            ctx.stroke();
          }
          ctx.fillStyle = b.phase === 2 ? '#e11d48' : '#7c3aed';
          ctx.beginPath();
          ctx.ellipse(0, 4, b.radius, b.radius * 0.52, 0, 0, Math.PI * 2);
          ctx.fill();
          ctx.strokeStyle = '#fbbf24';
          ctx.lineWidth = 2.5;
          ctx.stroke();

          ctx.fillStyle = '#f8fafc';
          ctx.beginPath();
          ctx.arc(0, -6, 18, Math.PI, 0);
          ctx.fill();
          ctx.fillStyle = '#fde047';
          ctx.beginPath();
          ctx.arc(0, 6, 7 + Math.sin(this.time * 6) * 1.5, 0, Math.PI * 2);
          ctx.fill();
          ctx.restore();

          // Thanh HP Boss ở đầu canvas
          const bw = 420;
          const bx = (GAME_CONFIG.width - bw) / 2;
          ctx.fillStyle = 'rgba(15, 23, 42, 0.85)';
          ctx.fillRect(bx, 10, bw, 10);
          ctx.fillStyle = '#fb7185';
          ctx.fillRect(bx, 10, bw * Math.max(0, b.hp / b.maxHp), 10);
          ctx.strokeStyle = '#fda4af';
          ctx.strokeRect(bx, 10, bw, 10);
        },

        // =========================================================
        // 7. HUD & UI BINDINGS
        // =========================================================
        syncHUD(force = false) {
          // Throttle DOM writes to 10x/s: syncHUD used to run on every
          // fixed step (up to 180x/s), rebuilding the lives icons and
          // reading offsetParent (forced layout) each time.
          const nowMs = performance.now();
          if (!force && this._hudAt && nowMs - this._hudAt < 100) return;
          this._hudAt = nowMs;
          const cfg = SECTOR_CONFIG[this.sectorIdx];
          const ufoLeft = this.waveQueue.length + this.ufos.length + (this.boss ? 1 : 0);
          const waveText = `${this.waveIdx + 1} / ${cfg.waves.length}`;

          dom.dScore.textContent = String(this.score);
          dom.dHiScore.textContent = String(this.hiScore);
          dom.dSector.textContent = `${cfg.code} / 05`;
          dom.dWave.textContent = waveText;
          dom.dUfoLeft.textContent = String(ufoLeft);

          const p = this.player;
          dom.dWeapon.textContent = `LV ${p ? p.weaponLv : 1}`;
          dom.dMulti.textContent = p && p.multiTimer > 0 ? `${p.multiTimer.toFixed(1)}s` : L.off;
          dom.dMulti.className = p && p.multiTimer > 0 ? 'font-semibold text-purple-300' : 'font-semibold text-slate-500';
          dom.dShield.textContent = p && p.shieldTimer > 0 ? `${p.shieldTimer.toFixed(1)}s` : L.off;
          dom.dShield.className = p && p.shieldTimer > 0 ? 'font-semibold text-cyan-300' : 'font-semibold text-slate-500';
          dom.dWarp.textContent = this.warpTimer > 0 ? `${this.warpTimer.toFixed(1)}s` : L.off;
          dom.dWarp.className = this.warpTimer > 0 ? 'font-semibold text-emerald-300' : 'font-semibold text-slate-500';

          dom.dStationBar.style.width = `${this.stationHp}%`;
          dom.dStationText.textContent = `${this.stationHp}%`;

          if (this._hudLives !== this.lives) {
          this._hudLives = this.lives;
          dom.dLivesIcons.innerHTML = '';
          for (let i = 0; i < this.lives; i++) {
            const ship = document.createElement('span');
            ship.className = 'inline-block w-3 h-3 bg-cyan-400';
            ship.style.clipPath = 'polygon(50% 0%, 100% 100%, 50% 75%, 0% 100%)';
            dom.dLivesIcons.appendChild(ship);
          }
          }

          if (!this._hudEls) this._hudEls = { sb: document.getElementById('sd-dShieldBar'), eb: document.getElementById('sd-dEnergyBar'), cb: document.getElementById('sd-dCombo'), rc: document.getElementById('sd-radar') };
          const sb = this._hudEls.sb; if (sb) sb.style.width = (p && p.shieldTimer > 0 ? Math.min(100, p.shieldTimer / 9 * 100) : 0) + '%';
          const eb = this._hudEls.eb; if (eb) eb.style.width = this.energy + '%';
          const cb = this._hudEls.cb; if (cb) cb.textContent = 'x' + Math.min(5, 1 + Math.floor(this.combo / 4)) + (this.energy >= 50 ? ' • ' + LX.novaReady : '');
          const rc = this._hudEls.rc;
          if (rc && window.innerWidth >= 768) { const r = rc.getContext('2d'); r.fillStyle = 'rgba(2,6,23,.9)'; r.fillRect(0, 0, 196, 70); const dot = (x, y, c, s2) => { r.fillStyle = c; r.fillRect(x / GAME_CONFIG.width * 196 - s2/2, y / GAME_CONFIG.height * 70 - s2/2, s2, s2); }; this.ufos.forEach(u => dot(u.x, u.y, u.color, 4)); if (this.boss) dot(this.boss.x, this.boss.y, '#fb7185', 7); this.asteroids.forEach(a => dot(a.x, a.y, '#78716c', 3)); if (p) dot(p.x, p.y, '#22d3ee', 5); }
          dom.mScore.textContent = String(this.score);
          dom.mHiScore.textContent = String(this.hiScore);
          dom.mLives.textContent = String(this.lives);
          dom.mSector.textContent = `${cfg.code} • W${this.waveIdx + 1}`;
        },

        syncAudioLabel() {
          dom.btnSound.textContent = audio.enabled ? L.soundOn : L.soundOff;
        },

        syncSectorSelector() {
          const cfg = SECTOR_CONFIG[this.selectedSector];
          dom.titleSectorName.textContent = `${cfg.code} • ${cfg.name}`;
        },

        handlePauseToggle() {
          if (this.state === 'PLAYING') {
            input.clearAll();
            this.setState('PAUSED');
          } else if (this.state === 'PAUSED') {
            this.lastFrameTime = performance.now();
            this.setState('PLAYING');
          }
        },

        handleWindowBlur() {
          if (this.state === 'PLAYING') {
            this.setState('PAUSED');
          }
        },

        handleRestartShortcut() {
          if (['PLAYING', 'PAUSED', 'GAME_OVER', 'CAMPAIGN_COMPLETE'].includes(this.state)) {
            this.resetCampaign(this.sectorIdx);
          }
        },

        bindUI() {
          dom.btnSound.addEventListener('click', () => {
            audio.setEnabled(!audio.enabled);
            this.syncAudioLabel();
          });
          dom.btnPause.addEventListener('click', () => this.handlePauseToggle());
          dom.btnMenu.addEventListener('click', () => {
            input.clearAll();
            this.setState('TITLE');
          });
          dom.btnLoreTop.addEventListener('click', () => {
            this.setState('TITLE');
            dom.loreDrawer.classList.toggle('hidden');
          });
          dom.btnToggleGuide.addEventListener('click', () => {
            dom.guideBox.classList.toggle('hidden');
          });
          dom.btnSectorPrev.addEventListener('click', () => {
            this.selectedSector = Math.max(0, this.selectedSector - 1);
            this.syncSectorSelector();
          });
          dom.btnSectorNext.addEventListener('click', () => {
            this.selectedSector = Math.min(this.unlocked, this.selectedSector + 1);
            this.syncSectorSelector();
          });
          const btnMotion = document.getElementById('sd-btnMotion');
          const btnContrast = document.getElementById('sd-btnContrast');
          const vol = document.getElementById('sd-vol');
          const paintSettings = () => { btnMotion.textContent = LX.motion + ': ' + (reducedMotion ? LX.on : LX.off); btnContrast.textContent = LX.contrast + ': ' + (document.querySelector('.sd').classList.contains('sd-hc') ? LX.on : LX.off); };
          if (localStorage.getItem('sd_contrast_v1') === '1') document.querySelector('.sd').classList.add('sd-hc');
          vol.value = Math.round(audio.volume * 100);
          btnMotion.addEventListener('click', () => { reducedMotion = !reducedMotion; localStorage.setItem('sd_motion_v1', reducedMotion ? '1' : '0'); paintSettings(); });
          btnContrast.addEventListener('click', () => { const on = document.querySelector('.sd').classList.toggle('sd-hc'); localStorage.setItem('sd_contrast_v1', on ? '1' : '0'); paintSettings(); });
          vol.addEventListener('input', () => audio.setVolume(vol.value / 100));
          paintSettings();
          dom.btnPlay.addEventListener('click', () => {
            audio.ensureCtx(); audio.startAmbient();
            this.resetCampaign(this.selectedSector);
          });
          dom.btnResume.addEventListener('click', () => this.handlePauseToggle());
          dom.btnPauseRetry.addEventListener('click', () => this.resetCampaign(this.sectorIdx));
          dom.btnPauseMenu.addEventListener('click', () => this.setState('TITLE'));
          dom.btnNextSector.addEventListener('click', () => this.loadSector(this.sectorIdx + 1, false));
          dom.btnEndRetry.addEventListener('click', () => this.resetCampaign(this.selectedSector));
          dom.btnEndMenu.addEventListener('click', () => this.setState('TITLE'));
        }
      };

      app.init();
    
      /* Fullscreen / expand (Stardust-style): button + F key, immersive fallback
         when the browser refuses requestFullscreen (e.g. iPhone Safari). */
      (function(){
        var host=document.getElementById('ceGame');
        var btn=document.getElementById('sd-btnFullscreen');
        var shell=host.querySelector('.canvas-shell');
        var main=host.querySelector('.sd-main');
        var aside=host.querySelector('aside');
        function isFs(){return !!document.fullscreenElement||host.classList.contains('sd-immersive');}
        function paint(){btn.textContent='⛶ '+(isFs()?L.exitFullscreen:L.fullscreen);fit();}
        function fit(){
          if(!isFs()){shell.style.width='';shell.style.height='';return;}
          var aw=main.clientWidth, ah=main.clientHeight;
          if(aside&&getComputedStyle(aside).display!=='none')aw-=aside.offsetWidth+12;
          var w=Math.max(280,Math.min(aw,ah*16/9));
          shell.style.width=w+'px';shell.style.height=(w*9/16)+'px';
        }
        function enterImmersive(){host.classList.add('sd-immersive');document.body.style.overflow='hidden';paint();}
        function exitImmersive(){host.classList.remove('sd-immersive');document.body.style.overflow='';paint();}
        function toggle(){
          if(document.fullscreenElement){document.exitFullscreen();return;}
          if(host.classList.contains('sd-immersive')){exitImmersive();return;}
          if(host.requestFullscreen){var pr=host.requestFullscreen();if(pr&&pr.catch)pr.catch(enterImmersive);}
          else enterImmersive();
        }
        btn.addEventListener('click',toggle);
        document.addEventListener('fullscreenchange',paint);
        window.addEventListener('resize',fit);
        if(window.ResizeObserver)new ResizeObserver(fit).observe(host);
        window.addEventListener('keydown',function(e){
          if(e.code==='KeyF'&&!e.metaKey&&!e.ctrlKey&&!e.altKey)toggle();
        });
        window.addEventListener('keydown',function(e){
          if(e.code==='Escape'&&host.classList.contains('sd-immersive')){e.stopPropagation();exitImmersive();}
        },true);
      })();

})();






