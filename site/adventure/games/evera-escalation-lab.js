/* Evera Escalation Lab — CarboEvera. Gameplay identical in VI/EN/FR; only text differs (lang from <html lang>). */
(function(){
'use strict';
var LANG=(document.documentElement.lang||'en').slice(0,2); if(['vi','en','fr'].indexOf(LANG)<0)LANG='en';
var LALL={"vi": {"locale": "vi-VN", "tagline": "CarboEvera Scientific Puzzle • Độ khó tự động tăng theo điểm (2 → 6 nguyên tử)", "modeAria": "Chế độ dữ liệu hóa học", "sci": "Scientific Mode", "exp": "Exploration Mode", "tierPill": "Bậc 1 • 2 nguyên tử", "verified": "Verified Formula Set", "tierMeta0": "Tốc độ rơi: 900ms • Điểm rơi không khai thác", "overlayDesc": "Ghép các nhóm nguyên tử liên thông khớp công thức mục tiêu. Điểm càng cao, tốc độ rơi càng nhanh và số nguyên tử mục tiêu tăng từ 2 đến 6.", "start": "Bắt đầu phiên", "score": "Tổng điểm", "best": "Kỷ lục cá nhân", "tierThresh": "Bậc / Ngưỡng", "combo": "Combo / Chuỗi", "nextPair": "Cặp nguyên tử tiếp theo", "targets": "3 Mục tiêu hiện tại (Phân biệt AtomCount / ElementCount)", "reroll": "Đổi đề", "pause": "Tạm dừng", "left": "◀ Trái", "rotate": "↻ Xoay", "right": "Phải ▶", "drop": "⤓ Thả", "move": "Di chuyển", "rot": "Xoay", "fast": "Rơi nhanh", "dropKey": "Thả rơi", "pauseKey": "Tạm dừng", "fullscreen": "Toàn màn hình", "exitFullscreen": "Thoát toàn màn hình", "ready": "Trạng thái: Sẵn sàng", "boardAria": "Bảng ghép nguyên tử", "touchAria": "Điều khiển cảm ứng", "status": "Trạng thái", "resolving": "Đang xử lý liên kết...", "milestone": "Vượt mốc!", "points": "điểm", "tierWord": "Bậc", "atoms": "nguyên tử", "fallSpeed": "Tốc độ rơi", "nextThresh": "Ngưỡng kế", "libError": "Lỗi xác thực thư viện hóa học", "paused": "Đã tạm dừng", "resume": "Tiếp tục", "pausedTitle": "TẠM DỪNG", "pausedDesc": "Nhấn Tiếp tục hoặc phím P để quay lại.", "restart": "Chơi lại từ đầu", "ended": "Kết thúc phiên", "newRecord": "Kỷ lục mới!", "done": "Hoàn tất", "summaryTitle": "TỔNG KẾT PHIÊN", "sciDesc": "Chế độ Scientific Mode — Dữ liệu hóa học đã xác minh.", "expDesc": "Chế độ Exploration Mode — Có sử dụng cụm giả lập.", "playAgain": "Chơi lại", "rerolled": "Đã đổi 3 mục tiêu", "scoreKept": "điểm giữ", "active": "Đang hoạt động", "maxTier": "Bậc cao nhất", "matches": "Tổ hợp thành công", "streak": "Chuỗi liên tiếp", "targetsDone": "Mục tiêu xong", "playTime": "Thời gian chơi", "achievement": "Thành tích", "simTag": "[Giả lập]", "simCluster6": "Mô phỏng cụm 6 nguyên tử", "simKind": "Cụm {n} nguyên tử (Giả lập)", "rerollLeft": "Đổi đề ({n})", "noReroll": "Hết lượt đổi đề", "howTitle": "Cách chơi", "how": ["Xem 3 công thức mục tiêu ở panel bên phải.", "Di chuyển và xoay cặp nguyên tử đang rơi bằng phím ← → ↑, Space để thả, hoặc nút cảm ứng / vuốt trên điện thoại.", "Ghép một cụm nguyên tử liên thông khớp đúng số nguyên tử và tỉ lệ của một công thức mục tiêu để ghi điểm.", "Hoàn thành cả 3 mục tiêu để lên bậc: mục tiêu tăng từ 2 đến 6 nguyên tử và tốc độ rơi nhanh dần."], "howNote": "Scientific Mode dùng công thức hóa học đã xác minh. Exploration Mode có thêm các cụm giả lập được gắn nhãn rõ “Giả lập” — đó không phải hợp chất thật. Điểm chỉ đến từ phản ứng và mốc bậc; thả rơi không farm điểm."}, "en": {"locale": "en-US", "tagline": "CarboEvera Scientific Puzzle • Difficulty rises with your score (2 → 6 atoms)", "modeAria": "Chemistry data mode", "sci": "Scientific Mode", "exp": "Exploration Mode", "tierPill": "Tier 1 • 2 atoms", "verified": "Verified Formula Set", "tierMeta0": "Fall speed: 900ms • Drops earn no points", "overlayDesc": "Build connected atom clusters that match the target formulas. The higher your score, the faster atoms fall and the more atoms each target needs, from 2 to 6.", "start": "Start session", "score": "Total score", "best": "Personal best", "tierThresh": "Tier / Threshold", "combo": "Combo / Streak", "nextPair": "Next atom pair", "targets": "3 current targets (AtomCount / ElementCount)", "reroll": "New targets", "pause": "Pause", "left": "◀ Left", "rotate": "↻ Rotate", "right": "Right ▶", "drop": "⤓ Drop", "move": "Move", "rot": "Rotate", "fast": "Fast fall", "dropKey": "Hard drop", "pauseKey": "Pause", "fullscreen": "Fullscreen", "exitFullscreen": "Exit fullscreen", "ready": "Status: Ready", "boardAria": "Atom matching board", "touchAria": "Touch controls", "status": "Status", "resolving": "Resolving bonds...", "milestone": "Milestone!", "points": "points", "tierWord": "Tier", "atoms": "atoms", "fallSpeed": "Fall speed", "nextThresh": "Next threshold", "libError": "Chemistry library validation error", "paused": "Paused", "resume": "Resume", "pausedTitle": "PAUSED", "pausedDesc": "Press Resume or the P key to return.", "restart": "Restart from scratch", "ended": "Session ended", "newRecord": "New record!", "done": "Completed", "summaryTitle": "SESSION SUMMARY", "sciDesc": "Scientific Mode — Verified chemistry data.", "expDesc": "Exploration Mode — Includes simulated clusters.", "playAgain": "Play again", "rerolled": "Replaced the 3 targets of", "scoreKept": "score kept", "active": "Playing", "maxTier": "Highest tier", "matches": "Successful clusters", "streak": "Best streak", "targetsDone": "Targets done", "playTime": "Play time", "achievement": "Achievement", "simTag": "[Simulated]", "simCluster6": "Simulated 6-atom cluster", "simKind": "{n}-atom cluster (Simulated)", "rerollLeft": "New targets ({n})", "noReroll": "No rerolls left", "howTitle": "How to play", "how": ["Look at the 3 target formulas in the side panel.", "Move and rotate the falling atom pair with ← → ↑, press Space to drop, or use the touch buttons / swipe on your phone.", "Build one connected atom cluster matching a target formula exactly — atom count and ratio — to score.", "Complete all 3 targets to climb a tier: targets grow from 2 to 6 atoms and fall speed increases."], "howNote": "Scientific Mode uses verified chemical formulas. Exploration Mode adds simulated clusters clearly labelled “Simulated” — they are not real compounds. Points come only from reactions and tier milestones; dropping earns nothing."}, "fr": {"locale": "fr-FR", "tagline": "CarboEvera Scientific Puzzle • La difficulté augmente avec le score (2 → 6 atomes)", "modeAria": "Mode de données chimiques", "sci": "Mode Scientifique", "exp": "Mode Exploration", "tierPill": "Palier 1 • 2 atomes", "verified": "Formules vérifiées", "tierMeta0": "Vitesse de chute : 900 ms • Les chutes ne rapportent aucun point", "overlayDesc": "Forme des groupes d’atomes connectés correspondant aux formules cibles. Plus ton score monte, plus les atomes tombent vite et plus les cibles demandent d’atomes, de 2 à 6.", "start": "Commencer la session", "score": "Score total", "best": "Record personnel", "tierThresh": "Palier / Seuil", "combo": "Combo / Série", "nextPair": "Paire d’atomes suivante", "targets": "3 cibles actuelles (AtomCount / ElementCount)", "reroll": "Nouvelles cibles", "pause": "Pause", "left": "◀ Gauche", "rotate": "↻ Tourner", "right": "Droite ▶", "drop": "⤓ Lâcher", "move": "Déplacer", "rot": "Tourner", "fast": "Chute rapide", "dropKey": "Chute directe", "pauseKey": "Pause", "fullscreen": "Plein écran", "exitFullscreen": "Quitter le plein écran", "ready": "État : Prêt", "boardAria": "Plateau d’assemblage d’atomes", "touchAria": "Commandes tactiles", "status": "État", "resolving": "Résolution des liaisons...", "milestone": "Palier franchi !", "points": "points", "tierWord": "Palier", "atoms": "atomes", "fallSpeed": "Vitesse de chute", "nextThresh": "Seuil suivant", "libError": "Erreur de validation de la bibliothèque chimique", "paused": "En pause", "resume": "Reprendre", "pausedTitle": "PAUSE", "pausedDesc": "Appuie sur Reprendre ou sur la touche P pour revenir.", "restart": "Recommencer depuis le début", "ended": "Session terminée", "newRecord": "Nouveau record !", "done": "Terminé", "summaryTitle": "BILAN DE LA SESSION", "sciDesc": "Mode Scientifique — Données chimiques vérifiées.", "expDesc": "Mode Exploration — Contient des groupes simulés.", "playAgain": "Rejouer", "rerolled": "Les 3 cibles remplacées :", "scoreKept": "score conservé", "active": "En cours", "maxTier": "Palier maximal", "matches": "Groupes réussis", "streak": "Série", "targetsDone": "Cibles terminées", "playTime": "Temps de jeu", "achievement": "Réussite", "simTag": "[Simulé]", "simCluster6": "Groupe simulé de 6 atomes", "simKind": "Groupe de {n} atomes (Simulé)", "rerollLeft": "Nouvelles cibles ({n})", "noReroll": "Plus de changements", "howTitle": "Comment jouer", "how": ["Regarde les 3 formules cibles dans le panneau latéral.", "Déplace et tourne la paire d’atomes qui tombe avec ← → ↑, Espace pour lâcher, ou les boutons tactiles / le glissement sur téléphone.", "Forme un groupe d’atomes connectés correspondant exactement à une formule cible — nombre d’atomes et proportions — pour marquer.", "Termine les 3 cibles pour monter d’un palier : les cibles passent de 2 à 6 atomes et la chute accélère."], "howNote": "Le Mode Scientifique utilise des formules chimiques vérifiées. Le Mode Exploration ajoute des groupes simulés clairement étiquetés « Simulé » — ce ne sont pas de vrais composés. Les points viennent uniquement des réactions et des paliers ; lâcher ne rapporte rien."}};
var KIND={"Đơn chất (Di-atomic)": ["Diatomic element", "Élément diatomique"], "Hợp chất ion": ["Ionic compound", "Composé ionique"], "Oxit": ["Oxide", "Oxyde"], "Hợp chất cộng hóa trị": ["Covalent compound", "Composé covalent"], "Oxit / Hợp chất": ["Oxide / Compound", "Oxyde / Composé"], "Oxit axit": ["Acidic oxide", "Oxyde acide"], "Oxit nitơ": ["Nitrogen oxide", "Oxyde d’azote"], "Hydroxide": ["Hydroxide", "Hydroxyde"], "Hợp chất": ["Compound", "Composé"], "Hydride": ["Hydride", "Hydrure"], "Peroxide": ["Peroxide", "Peroxyde"], "Halide": ["Halide", "Halogénure"], "Muối halide": ["Halide salt", "Sel halogénure"], "Hydrocacbon": ["Hydrocarbon", "Hydrocarbure"], "Silane": ["Silane", "Silane"], "Muối carbonate": ["Carbonate salt", "Sel carbonate"], "Muối sulfite": ["Sulfite salt", "Sel sulfite"], "Alcohol": ["Alcohol", "Alcool"], "Axit (mô hình)": ["Acid (model)", "Acide (modèle)"], "Oxit sắt (3O+2Fe+1H)": ["Iron oxide (3O+2Fe+1H)", "Oxyde de fer (3O+2Fe+1H)"]};
var ELEM={"Hydro": ["Hydrogen", "Hydrogène"], "Oxy": ["Oxygen", "Oxygène"], "Carbon": ["Carbon", "Carbone"], "Nitơ": ["Nitrogen", "Azote"], "Natri": ["Sodium", "Sodium"], "Clo": ["Chlorine", "Chlore"], "Lưu huỳnh": ["Sulfur", "Soufre"], "Canxi": ["Calcium", "Calcium"], "Magiê": ["Magnesium", "Magnésium"], "Nhôm": ["Aluminium", "Aluminium"], "Sắt": ["Iron", "Fer"], "Silic": ["Silicon", "Silicium"], "Kali": ["Potassium", "Potassium"], "Phốt pho": ["Phosphorus", "Phosphore"], "Flo": ["Fluorine", "Fluor"]};
var L=LALL[LANG];
var host=document.getElementById('ceGame'); if(!host)return;
var style=document.createElement('style'); style.textContent=".eel .topbar {\n      width: 100%;\n      max-width: 960px;\n      display: flex;\n      flex-wrap: wrap;\n      align-items: center;\n      justify-content: space-between;\n      gap: 10px;\n    }.eel .brand h1 {\n      font-size: 1.35rem;\n      font-weight: 800;\n      letter-spacing: 0.06em;\n      background: linear-gradient(90deg, var(--link), var(--link), var(--link));\n      -webkit-background-clip: text;\n      -webkit-text-fill-color: transparent;\n    }.eel .brand p { font-size: 0.78rem; color: var(--text-muted); }.eel .mode-switch {\n      display: inline-flex;\n      background: var(--surface);\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      padding: 3px;\n      gap: 4px;\n    }.eel .mode-btn {\n      padding: 6px 12px;\n      border-radius: 7px;\n      border: none;\n      background: transparent;\n      color: var(--text-muted);\n      font-size: 0.78rem;\n      font-weight: 700;\n      cursor: pointer;\n    }.eel .mode-btn.active {\n      background: rgba(45, 212, 191, 0.18);\n      color: var(--text);\n      outline: 1px solid var(--link);\n    }.eel .tier-panel {\n      width: 100%;\n      max-width: 960px;\n      background: var(--surface);\n      border: 1px solid var(--border);\n      border-radius: 14px;\n      padding: 12px 14px;\n      display: flex;\n      flex-direction: column;\n      gap: 8px;\n    }.eel .tier-row {\n      display: flex;\n      flex-wrap: wrap;\n      align-items: center;\n      justify-content: space-between;\n      gap: 8px;\n    }.eel .pill {\n      display: inline-flex;\n      align-items: center;\n      gap: 6px;\n      font-size: 0.75rem;\n      font-weight: 700;\n      padding: 3px 10px;\n      border-radius: 999px;\n      background: rgba(56, 189, 248, 0.14);\n      border: 1px solid rgba(56, 189, 248, 0.4);\n      color: var(--text);\n    }.eel .pill.sim {\n      background: rgba(245, 158, 11, 0.14);\n      border-color: rgba(245, 158, 11, 0.45);\n      color: var(--warning);\n    }.eel .progress-wrap {\n      width: 100%;\n      height: 8px;\n      background: #06111b;\n      border-radius: 999px;\n      overflow: hidden;\n      border: 1px solid rgba(30, 61, 88, 0.7);\n    }.eel .progress-bar {\n      height: 100%;\n      width: 0%;\n      background: linear-gradient(90deg, var(--link), var(--link), var(--link));\n      transition: width 0.25s ease;\n    }.eel .goals {\n      display: flex;\n      flex-wrap: wrap;\n      gap: 6px;\n    }.eel .goal-chip {\n      font-size: 0.76rem;\n      font-weight: 700;\n      padding: 4px 10px;\n      border-radius: 999px;\n      background: #06111b;\n      border: 1px solid var(--border);\n      color: var(--text);\n    }.eel .goal-chip.done {\n      border-color: var(--success);\n      background: rgba(34, 197, 94, 0.16);\n      color: #bbf7d0;\n    }.eel .main-grid {\n      width: 100%;\n      max-width: 960px;\n      display: grid;\n      grid-template-columns: minmax(280px, 420px) minmax(260px, 1fr);\n      gap: 16px;\n      align-items: start;\n    }.eel .board-card {\n      position: relative;\n      background: #040b12;\n      border: 2px solid var(--border);\n      border-radius: 16px;\n      padding: 8px;\n      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55);\n      transition: border-color 0.2s, box-shadow 0.2s;\n    }.eel .board-card.danger {\n      border-color: var(--error);\n      box-shadow: 0 0 26px rgba(239, 68, 68, 0.35);\n    }.eel canvas#eel-board {\n      width: 100%;\n      height: auto;\n      display: block;\n      border-radius: 11px;\n      background: var(--surface-raised);\n      touch-action: none;\n    }.eel .toast {\n      position: absolute;\n      top: 18px;\n      left: 50%;\n      transform: translateX(-50%) translateY(-6px);\n      background: rgba(45, 212, 191, 0.96);\n      color: #042f2e;\n      font-weight: 800;\n      font-size: 0.78rem;\n      padding: 6px 14px;\n      border-radius: 999px;\n      opacity: 0;\n      pointer-events: none;\n      transition: opacity 0.2s, transform 0.2s;\n      white-space: nowrap;\n      z-index: 4;\n    }.eel .toast.show {\n      opacity: 1;\n      transform: translateX(-50%) translateY(0);\n    }.eel .overlay {\n      position: absolute;\n      inset: 8px;\n      background: rgba(4, 11, 18, 0.94);\n      border-radius: 11px;\n      display: flex;\n      flex-direction: column;\n      align-items: center;\n      justify-content: center;\n      text-align: center;\n      padding: 18px;\n      gap: 10px;\n      z-index: 5;\n      backdrop-filter: blur(4px);\n    }.eel .overlay.hidden { display: none; }.eel .overlay h2 { font-size: 1.3rem; }.eel .overlay p { font-size: 0.84rem; color: var(--text-muted); max-width: 320px; line-height: 1.5; }.eel .stats-summary {\n      width: 100%;\n      max-width: 350px;\n      display: grid;\n      grid-template-columns: repeat(2, 1fr);\n      gap: 6px;\n      text-align: left;\n      font-size: 0.76rem;\n    }.eel .stats-summary .box {\n      background: var(--surface);\n      border: 1px solid var(--border);\n      border-radius: 8px;\n      padding: 7px 9px;\n    }.eel .stats-summary .box span { color: var(--text-muted); display: block; font-size: 0.68rem; }.eel .stats-summary .box strong { font-size: 0.92rem; }.eel .side-col {\n      display: flex;\n      flex-direction: column;\n      gap: 12px;\n    }.eel .kpi-grid {\n      display: grid;\n      grid-template-columns: repeat(2, 1fr);\n      gap: 8px;\n    }.eel .card {\n      background: var(--surface);\n      border: 1px solid var(--border);\n      border-radius: 14px;\n      padding: 12px;\n    }.eel .card-label {\n      font-size: 0.68rem;\n      text-transform: uppercase;\n      letter-spacing: 0.08em;\n      color: var(--text-muted);\n      margin-bottom: 4px;\n    }.eel .card-value {\n      font-size: 1.25rem;\n      font-weight: 800;\n      font-variant-numeric: tabular-nums;\n    }.eel canvas#eel-next {\n      width: 140px;\n      height: 60px;\n      display: block;\n      margin: 4px auto 0;\n      background: var(--surface-raised);\n      border-radius: 8px;\n    }.eel .target-list {\n      display: flex;\n      flex-direction: column;\n      gap: 6px;\n      max-height: 215px;\n      overflow-y: auto;\n    }.eel .target-item {\n      background: var(--surface-raised);\n      border: 1px solid var(--border);\n      border-radius: 9px;\n      padding: 7px 10px;\n      font-size: 0.76rem;\n    }.eel .target-item.done {\n      border-color: var(--success);\n      background: rgba(34, 197, 94, 0.1);\n    }.eel .target-head {\n      display: flex;\n      justify-content: space-between;\n      font-weight: 700;\n      gap: 6px;\n    }.eel .target-meta {\n      font-size: 0.68rem;\n      color: var(--text-muted);\n      margin-top: 2px;\n      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;\n    }.eel .btn-row {\n      display: grid;\n      grid-template-columns: repeat(3, 1fr);\n      gap: 8px;\n    }.eel button {\n      border: 1px solid var(--border);\n      border-radius: 10px;\n      background: var(--surface-raised);\n      color: var(--text);\n      font-weight: 700;\n      font-size: 0.78rem;\n      padding: 9px 10px;\n      cursor: pointer;\n    }.eel button:hover:not(:disabled) { border-color: var(--link); }.eel button:disabled { opacity: 0.45; cursor: not-allowed; }.eel button.primary {\n      background: linear-gradient(135deg, #14b8a6, #0284c7);\n      border-color: transparent;\n      color: #fff;\n      padding: 10px 16px;\n      font-size: 0.9rem;\n    }.eel .touch-pad {\n      display: grid;\n      grid-template-columns: repeat(4, 1fr);\n      gap: 8px;\n      margin-top: 4px;\n    }.eel .touch-pad button { padding: 12px 6px; font-size: 0.92rem; }.eel .hint {\n      font-size: 0.73rem;\n      color: var(--text-muted);\n      line-height: 1.5;\n    }.eel kbd {\n      background: var(--surface-raised);\n      border: 1px solid var(--border);\n      border-radius: 4px;\n      padding: 1px 5px;\n      font-size: 0.68rem;\n      color: var(--text);\n    }\n\n    @media (max-width: 800px) {\n      .main-grid { grid-template-columns: 1fr; }.eel .board-card { max-width: 420px; width: 100%; margin: 0 auto; }\n    }\n  \n.eel{font-family:var(--font-body);color:var(--text);display:flex;flex-direction:column;gap:12px}\n.eel .board-card{background:#050c14}\n.eel canvas#eel-board{background:#050c14}\n.eel .overlay{background:rgba(4,16,32,.88);color:#ecfeff}\n.eel .overlay p{color:#bfe3f5}\n.eel button.primary{background:var(--action-bg);color:var(--action-text)}\n.eel .brand h1{font-family:var(--font-display);background:none;-webkit-text-fill-color:currentColor;color:var(--heading)}\n.eel .howto{background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:14px 18px;text-align:left}\n.eel .howto h3{font-family:var(--font-display);color:var(--heading);margin:0 0 8px}\n.eel .howto ol{margin:0 0 8px;padding-left:20px;line-height:1.65}\n.eel .howto p{margin:0;color:var(--text-muted);line-height:1.65}\n.eel .btn-row{grid-template-columns:repeat(2,1fr)}\n\n.eel .top-actions{display:flex;align-items:center;gap:8px;flex-wrap:wrap}\n.eel .fs-btn{white-space:nowrap}\n/* Fullscreen / expanded play: whole original frame fits exactly one viewport (100dvh, no page scroll) on desktop, tablet and mobile. Board scales by available height; side panel compacts to fit. */\n#ceGame:fullscreen,#ceGame.eel-immersive{background:var(--bg);height:100dvh;max-height:100dvh;overflow:hidden;padding:10px;box-sizing:border-box}\n#ceGame.eel-immersive{position:fixed;inset:0;z-index:9999}\n#ceGame:fullscreen .eel,#ceGame.eel-immersive .eel{max-width:1180px;height:100%;margin:0 auto;gap:8px;min-height:0}\n#ceGame:fullscreen .howto,#ceGame.eel-immersive .howto{display:none}\n#ceGame:fullscreen .topbar,#ceGame.eel-immersive .topbar,#ceGame:fullscreen .tier-panel,#ceGame.eel-immersive .tier-panel,#ceGame:fullscreen .main-grid,#ceGame.eel-immersive .main-grid{max-width:1180px;flex:none}\n#ceGame:fullscreen .brand p,#ceGame.eel-immersive .brand p{display:none}\n#ceGame:fullscreen .brand h1,#ceGame.eel-immersive .brand h1{font-size:1.05rem}\n#ceGame:fullscreen .tier-panel,#ceGame.eel-immersive .tier-panel{padding:7px 12px;gap:5px}\n#ceGame:fullscreen .goals,#ceGame.eel-immersive .goals{display:none}\n#ceGame:fullscreen .main-grid,#ceGame.eel-immersive .main-grid{flex:1 1 auto;min-height:0;align-items:stretch;grid-template-columns:auto minmax(280px,1fr);gap:12px}\n#ceGame:fullscreen .board-card,#ceGame.eel-immersive .board-card{height:100%;box-sizing:border-box;display:flex;justify-content:center}\n#ceGame:fullscreen canvas#eel-board,#ceGame.eel-immersive canvas#eel-board{height:100%;width:auto;max-width:100%;aspect-ratio:320/520}\n#ceGame:fullscreen .side-col,#ceGame.eel-immersive .side-col{min-height:0;gap:8px;overflow:hidden}\n#ceGame:fullscreen .card,#ceGame.eel-immersive .card{padding:8px 10px}\n#ceGame:fullscreen .card-value,#ceGame.eel-immersive .card-value{font-size:1.05rem}\n#ceGame:fullscreen canvas#eel-next,#ceGame.eel-immersive canvas#eel-next{height:42px;width:98px}\n#ceGame:fullscreen .target-list,#ceGame.eel-immersive .target-list{max-height:none;flex:1 1 auto;min-height:0;overflow:hidden}\n#ceGame:fullscreen .side-col>.card:nth-child(3),#ceGame.eel-immersive .side-col>.card:nth-child(3){flex:1 1 auto;min-height:0;display:flex;flex-direction:column}\n#ceGame:fullscreen .target-item,#ceGame.eel-immersive .target-item{padding:5px 9px}\n#ceGame:fullscreen button,#ceGame.eel-immersive button{padding:7px 9px}\n#ceGame:fullscreen .touch-pad button,#ceGame.eel-immersive .touch-pad button{padding:10px 6px}\n#ceGame:fullscreen .hint>div:first-child,#ceGame.eel-immersive .hint>div:first-child{display:none}\n#ceGame:fullscreen .hint,#ceGame.eel-immersive .hint{padding:6px 10px}\n@media (max-width:900px){\n#ceGame:fullscreen .main-grid,#ceGame.eel-immersive .main-grid{grid-template-columns:auto minmax(240px,1fr);gap:10px}\n#ceGame:fullscreen .kpi-grid,#ceGame.eel-immersive .kpi-grid{gap:6px}\n}\n@media (max-width:640px){\n#ceGame:fullscreen,#ceGame.eel-immersive{padding:8px}\n#ceGame:fullscreen .topbar,#ceGame.eel-immersive .topbar{gap:6px}\n#ceGame:fullscreen .brand h1,#ceGame.eel-immersive .brand h1{font-size:.92rem}\n#ceGame:fullscreen .mode-btn,#ceGame.eel-immersive .mode-btn{padding:5px 8px;font-size:.72rem}\n#ceGame:fullscreen .tier-panel,#ceGame.eel-immersive .tier-panel{display:none}\n#ceGame:fullscreen .main-grid,#ceGame.eel-immersive .main-grid{grid-template-columns:1fr;grid-template-rows:minmax(0,1fr) auto;gap:8px}\n#ceGame:fullscreen .board-card,#ceGame.eel-immersive .board-card{max-width:100%;margin:0 auto}\n#ceGame:fullscreen .side-col,#ceGame.eel-immersive .side-col{display:grid;grid-template-columns:1fr 1fr;gap:6px}\n#ceGame:fullscreen .kpi-grid,#ceGame.eel-immersive .kpi-grid{grid-column:1/-1;grid-template-columns:repeat(4,1fr);gap:6px}\n#ceGame:fullscreen .kpi-grid .card,#ceGame.eel-immersive .kpi-grid .card{padding:5px 7px}\n#ceGame:fullscreen .card-label,#ceGame.eel-immersive .card-label{font-size:.58rem}\n#ceGame:fullscreen .card-value,#ceGame.eel-immersive .card-value{font-size:.92rem}\n#ceGame:fullscreen .side-col>.card:nth-child(2),#ceGame.eel-immersive .side-col>.card:nth-child(2){display:none}\n#ceGame:fullscreen .side-col>.card:nth-child(3),#ceGame.eel-immersive .side-col>.card:nth-child(3){grid-column:1/-1}\n#ceGame:fullscreen .target-list,#ceGame.eel-immersive .target-list{flex-direction:row}\n#ceGame:fullscreen .target-item,#ceGame.eel-immersive .target-item{flex:1 1 0;min-width:0;padding:5px 7px;font-size:.7rem}\n#ceGame:fullscreen .target-meta,#ceGame.eel-immersive .target-meta{display:none}\n#ceGame:fullscreen .btn-row,#ceGame.eel-immersive .btn-row{grid-column:1/-1}\n#ceGame:fullscreen .touch-pad,#ceGame.eel-immersive .touch-pad{grid-column:1/-1;margin-top:0}\n#ceGame:fullscreen .hint,#ceGame.eel-immersive .hint{display:none}\n}\n@media (max-height:520px){\n#ceGame:fullscreen .tier-panel,#ceGame.eel-immersive .tier-panel{display:none}\n#ceGame:fullscreen canvas#eel-next,#ceGame.eel-immersive canvas#eel-next{height:32px;width:75px}\n#ceGame:fullscreen .card,#ceGame.eel-immersive .card{padding:6px 9px}\n#ceGame:fullscreen .touch-pad button,#ceGame.eel-immersive .touch-pad button{padding:7px 6px}\n}\n/* Fullscreen fit v2: min-height:0 chain so board/panel can shrink below intrinsic\n   520px canvas height; JS sizes canvas to the real card box. Immersive uses\n   inset:0 (not 100dvh, which slides under mobile browser chrome). */\n.eel,.eel *{box-sizing:border-box}\n#ceGame:fullscreen{width:100%;height:100%;max-width:none;max-height:none;margin:0}\n#ceGame.eel-immersive{width:auto;height:auto;max-width:none;max-height:none;margin:0}\n#ceGame:fullscreen,#ceGame.eel-immersive{padding:calc(8px + env(safe-area-inset-top)) calc(8px + env(safe-area-inset-right)) calc(8px + env(safe-area-inset-bottom)) calc(8px + env(safe-area-inset-left))}\n#ceGame:fullscreen .eel,#ceGame.eel-immersive .eel{width:100%;height:100%;min-height:0}\n#ceGame:fullscreen .topbar,#ceGame.eel-immersive .topbar{flex:0 0 auto;min-height:0}\n#ceGame:fullscreen .main-grid,#ceGame.eel-immersive .main-grid{flex:1 1 0;min-height:0;min-width:0;grid-template-rows:minmax(0,1fr);grid-template-columns:minmax(0,1.15fr) minmax(290px,1fr)}\n#ceGame:fullscreen .board-card,#ceGame.eel-immersive .board-card{min-height:0;min-width:0;height:auto;padding:6px;align-items:center;overflow:hidden}\n#ceGame:fullscreen canvas#eel-board,#ceGame.eel-immersive canvas#eel-board{min-height:0;min-width:0;max-width:100%;max-height:100%}\n#ceGame:fullscreen .side-col,#ceGame.eel-immersive .side-col{min-height:0;min-width:0;height:100%}\n#ceGame:fullscreen .side-col>*,#ceGame.eel-immersive .side-col>*{min-height:0;flex:0 0 auto}\n#ceGame:fullscreen .side-col>.card:nth-child(3),#ceGame.eel-immersive .side-col>.card:nth-child(3){flex:1 1 0;min-height:0}\n#ceGame:fullscreen .target-list,#ceGame.eel-immersive .target-list{overflow-y:auto;min-height:0}\n@media (max-height:800px){\n#ceGame:fullscreen .tier-panel,#ceGame.eel-immersive .tier-panel{display:none}\n#ceGame:fullscreen .hint,#ceGame.eel-immersive .hint{display:none}\n#ceGame:fullscreen canvas#eel-next,#ceGame.eel-immersive canvas#eel-next{height:34px;width:80px}\n}\n@media (max-height:640px){\n#ceGame:fullscreen .card,#ceGame.eel-immersive .card{padding:6px 9px}\n#ceGame:fullscreen .card-value,#ceGame.eel-immersive .card-value{font-size:.95rem}\n#ceGame:fullscreen .side-col,#ceGame.eel-immersive .side-col{gap:6px}\n#ceGame:fullscreen button,#ceGame.eel-immersive button{padding:6px 8px}\n#ceGame:fullscreen .touch-pad button,#ceGame.eel-immersive .touch-pad button{padding:8px 6px}\n#ceGame:fullscreen .target-item,#ceGame.eel-immersive .target-item{padding:4px 8px}\n}\n@media (max-height:520px){\n#ceGame:fullscreen .side-col>.card:nth-child(2),#ceGame.eel-immersive .side-col>.card:nth-child(2){display:none}\n#ceGame:fullscreen .kpi-grid,#ceGame.eel-immersive .kpi-grid{grid-template-columns:repeat(4,1fr);gap:6px}\n#ceGame:fullscreen .kpi-grid .card,#ceGame.eel-immersive .kpi-grid .card{padding:5px 7px}\n#ceGame:fullscreen .card-label,#ceGame.eel-immersive .card-label{font-size:.58rem}\n#ceGame:fullscreen .brand h1,#ceGame.eel-immersive .brand h1{font-size:.9rem}\n#ceGame:fullscreen .mode-btn,#ceGame.eel-immersive .mode-btn{padding:5px 8px;font-size:.72rem}\n}\n@media (max-width:900px){\n#ceGame:fullscreen .main-grid,#ceGame.eel-immersive .main-grid{grid-template-columns:minmax(0,1fr) minmax(250px,.9fr)}\n}\n@media (max-width:640px){\n#ceGame:fullscreen .brand,#ceGame.eel-immersive .brand{display:none}\n#ceGame:fullscreen .topbar,#ceGame.eel-immersive .topbar{justify-content:flex-end;flex-wrap:nowrap}\n#ceGame:fullscreen .main-grid,#ceGame.eel-immersive .main-grid{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1fr) auto}\n#ceGame:fullscreen .board-card,#ceGame.eel-immersive .board-card{width:100%}\n#ceGame:fullscreen .side-col,#ceGame.eel-immersive .side-col{height:auto}\n#ceGame:fullscreen .side-col>.card:nth-child(3),#ceGame.eel-immersive .side-col>.card:nth-child(3){flex:none}\n}\n#ceGame:fullscreen .board-card,#ceGame.eel-immersive .board-card{justify-self:center;width:min(100%,calc((100dvh - 79px)*.61538 + 12px))}\n@media (max-width:640px){#ceGame:fullscreen .board-card,#ceGame.eel-immersive .board-card{width:100%}}\n\n/* Final session summary follows the theme the player is using (blue/white/dark):\n   every color comes from the site theme variables, nothing hardcoded navy/white.\n   Start/pause overlays keep the original dark board look. */\n.eel .overlay.summary{background:color-mix(in srgb,var(--canvas) 94%,transparent);color:var(--text);border:1px solid var(--border);overflow-y:auto}\n.eel .overlay.summary h2{color:var(--heading);font-family:var(--font-display)}\n.eel .overlay.summary p{color:var(--text-muted)}\n.eel .overlay.summary .stats-summary .box{background:var(--surface);border-color:var(--border);color:var(--text)}\n.eel .overlay.summary .stats-summary .box span{color:var(--text-muted)}\n.eel .overlay.summary .stats-summary .box strong{color:var(--heading)}\n.eel .overlay.summary .stats-summary .box:last-child{border-color:var(--success);background:color-mix(in srgb,var(--success) 14%,var(--surface))}\n.eel .overlay.summary .stats-summary .box:last-child strong{color:var(--success)}\n"; document.head.appendChild(style);
host.innerHTML='<div class="eel">'+`<section class="howto"><h3>${L.howTitle}</h3><ol>${L.how.map(s=>'<li>'+s+'</li>').join('')}</ol><p>${L.howNote}</p></section>

  <header class="topbar">
    <div class="brand">
      <h1>EVERA: ESCALATION LAB</h1>
      <p>${L.tagline}</p>
    </div>
    <div class="top-actions">
      <div class="mode-switch" role="group" aria-label="${L.modeAria}">
        <button id="eel-modeScientific" class="mode-btn active" type="button">${L.sci}</button>
        <button id="eel-modeExploration" class="mode-btn" type="button">${L.exp}</button>
      </div>
      <button id="eel-fullBtn" class="fs-btn" type="button" aria-label="${L.fullscreen}" title="${L.fullscreen} (F)">⛶ ${L.fullscreen}</button>
    </div>
  </header>

  <section class="tier-panel" aria-live="polite">
    <div class="tier-row">
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
        <span id="eel-tierPill" class="pill">${L.tierPill}</span>
        <span id="eel-modeBadge" class="pill">${L.verified}</span>
      </div>
      <div id="eel-tierMeta" style="font-size:0.76rem;color:var(--muted);">${L.tierMeta0}</div>
    </div>
    <div class="progress-wrap">
      <div id="eel-progressBar" class="progress-bar"></div>
    </div>
    <div id="eel-goalChips" class="goals"></div>
  </section>

  <main class="main-grid">
    <section class="board-card" id="eel-boardCard">
      <div id="eel-toast" class="toast"></div>
      <canvas id="eel-board" width="320" height="520" aria-label="${L.boardAria}"></canvas>
      <div id="eel-overlay" class="overlay">
        <h2 id="eel-overlayTitle">EVERA ESCALATION LAB</h2>
        <p id="eel-overlayDesc">${L.overlayDesc}</p>
        <div id="eel-sessionSummary" class="stats-summary" style="display:none;"></div>
        <button id="eel-startBtn" class="primary" type="button">${L.start}</button>
        <button id="eel-restartBtn" type="button" style="display:none;margin-top:8px;">${L.restart}</button>
      </div>
    </section>

    <aside class="side-col">
      <div class="kpi-grid">
        <div class="card">
          <div class="card-label">${L.score}</div>
          <div id="eel-scoreVal" class="card-value">0</div>
        </div>
        <div class="card">
          <div class="card-label">${L.best}</div>
          <div id="eel-bestVal" class="card-value">0</div>
        </div>
        <div class="card">
          <div class="card-label">${L.tierThresh}</div>
          <div id="eel-tierVal" class="card-value">1 / 5</div>
        </div>
        <div class="card">
          <div class="card-label">${L.combo}</div>
          <div id="eel-comboVal" class="card-value">x1 • 0</div>
        </div>
      </div>

      <div class="card" style="text-align:center;">
        <div class="card-label">${L.nextPair}</div>
        <canvas id="eel-next" width="140" height="60"></canvas>
      </div>

      <div class="card">
        <div class="card-label">${L.targets}</div>
        <div id="eel-targetList" class="target-list"></div>
      </div>

      <div class="btn-row">
        <button id="eel-rerollBtn" type="button">${L.reroll}</button>
        <button id="eel-pauseBtn" type="button" disabled>${L.pause}</button>
        
      </div>

      <div class="touch-pad" aria-label="${L.touchAria}">
        <button id="eel-tLeft" type="button">${L.left}</button>
        <button id="eel-tRotate" type="button">${L.rotate}</button>
        <button id="eel-tRight" type="button">${L.right}</button>
        <button id="eel-tDrop" type="button">${L.drop}</button>
      </div>

      <div class="card hint">
        <div><kbd>←</kbd> <kbd>→</kbd> ${L.move} • <kbd>↑</kbd> ${L.rot} • <kbd>↓</kbd> ${L.fast} • <kbd>Space</kbd> ${L.dropKey} • <kbd>P</kbd> ${L.pauseKey} • <kbd>F</kbd> ${L.fullscreen}</div>
        <div id="eel-statusNote" style="margin-top:4px;color:var(--accent);">${L.ready}</div>
      </div>
    </aside>
  </main>

  `+'</div>';
  /* Fullscreen / expand, same as Stardust Flap (games-engine toggleFullscreen):
     requestFullscreen on the game frame; if the browser refuses (e.g. iPhone
     Safari), fall back to an immersive fixed overlay that expands the frame. */
  (function(){
    var btn=document.getElementById('eel-fullBtn'); if(!btn)return;
    function isFs(){return !!document.fullscreenElement||host.classList.contains('eel-immersive');}
    /* Size the board canvas to the real card box (320x520 ratio) so the whole
       frame, including its bottom controls, always fits the viewport. */
    function fitBoard(){
      var card=document.getElementById('eel-boardCard'),cv=document.getElementById('eel-board');
      if(!card||!cv)return;
      if(!isFs()){cv.style.width='';cv.style.height='';return;}
      var aw=Math.max(0,card.clientWidth-12),ah=Math.max(0,card.clientHeight-12);
      if(!aw||!ah)return;
      var w=Math.min(aw,ah*320/520),h=w*520/320;
      cv.style.width=w+'px';cv.style.height=h+'px';
    }
    function fitSoon(){requestAnimationFrame(function(){requestAnimationFrame(fitBoard);});}
    function paint(){var on=isFs();btn.innerHTML='⛶ '+(on?L.exitFullscreen:L.fullscreen);btn.setAttribute('aria-label',on?L.exitFullscreen:L.fullscreen);btn.title=(on?L.exitFullscreen:L.fullscreen)+' (F)';fitSoon();}
    function enterImmersive(){host.classList.add('eel-immersive');document.body.style.overflow='hidden';paint();}
    function exitImmersive(){host.classList.remove('eel-immersive');document.body.style.overflow='';paint();}
    function toggle(){
      if(document.fullscreenElement){document.exitFullscreen();return;}
      if(host.classList.contains('eel-immersive')){exitImmersive();return;}
      if(host.requestFullscreen){var pr=host.requestFullscreen();if(pr&&pr.catch)pr.catch(enterImmersive);}
      else enterImmersive();
    }
    btn.addEventListener('click',toggle);
    document.addEventListener('fullscreenchange',paint);
    window.addEventListener('resize',fitSoon);
    window.addEventListener('orientationchange',fitSoon);
    if(window.ResizeObserver){new ResizeObserver(fitSoon).observe(host);}
    document.addEventListener('keydown',function(e){
      if(e.code==='KeyF'&&!e.metaKey&&!e.ctrlKey&&!e.altKey){toggle();}
      else if(e.code==='Escape'&&host.classList.contains('eel-immersive')){exitImmersive();}
    });
    paint();
  })();


    (() => {
      'use strict';

      // =========================================================
      // 1. CHEMICAL DATA & VALIDATION (Tách biệt dữ liệu hóa học)
      // =========================================================
      const ELEMENTS = (()=>{ const E = {
        H:  { symbol: 'H',  name: 'Hydro',     color: '#f1f5f9', glow: '#94a3b8', text: '#0f172a' },
        O:  { symbol: 'O',  name: 'Oxy',       color: '#38bdf8', glow: '#0284c7', text: '#082f49' },
        C:  { symbol: 'C',  name: 'Carbon',    color: '#64748b', glow: '#1e293b', text: '#f8fafc' },
        N:  { symbol: 'N',  name: 'Nitơ',      color: '#818cf8', glow: '#4338ca', text: '#eef2ff' },
        Na: { symbol: 'Na', name: 'Natri',     color: '#fb923c', glow: '#c2410c', text: '#431407' },
        Cl: { symbol: 'Cl', name: 'Clo',       color: '#4ade80', glow: '#15803d', text: '#052e16' },
        S:  { symbol: 'S',  name: 'Lưu huỳnh', color: '#eab308', glow: '#854d0e', text: '#422006' },
        Ca: { symbol: 'Ca', name: 'Canxi',     color: '#fde047', glow: '#ca8a04', text: '#422006' },
        Mg: { symbol: 'Mg', name: 'Magiê',     color: '#a3e635', glow: '#4d7c0f', text: '#1a2e05' },
        Al: { symbol: 'Al', name: 'Nhôm',      color: '#cbd5e1', glow: '#64748b', text: '#0f172a' },
        Fe: { symbol: 'Fe', name: 'Sắt',       color: '#ea580c', glow: '#9a3412', text: '#fff7ed' },
        Si: { symbol: 'Si', name: 'Silic',     color: '#94a3b8', glow: '#475569', text: '#0f172a' },
        K:  { symbol: 'K',  name: 'Kali',      color: '#c084fc', glow: '#7e22ce', text: '#3b0764' },
        P:  { symbol: 'P',  name: 'Phốt pho',  color: '#facc15', glow: '#a16207', text: '#422006' },
        F:  { symbol: 'F',  name: 'Flo',       color: '#5eead4', glow: '#0d9488', text: '#042f2e' }
      }; Object.values(E).forEach(e=>{ const n=ELEM[e.name]; if(n) e.name = LANG==='fr'?n[1]:LANG==='en'?n[0]:e.name; }); return E; })();

      // Công thức hóa học đã xác minh (Scientific Mode) — phân biệt atomCount, elementCount, compound
      const SCIENTIFIC_COMPOUNDS = [
        // 2 nguyên tử
        { id: 'H2',    formula: 'H₂',     kind: 'Đơn chất (Di-atomic)', need: { H: 2 }, equation: '2H → H₂', verified: true },
        { id: 'O2',    formula: 'O₂',     kind: 'Đơn chất (Di-atomic)', need: { O: 2 }, equation: '2O → O₂', verified: true },
        { id: 'N2',    formula: 'N₂',     kind: 'Đơn chất (Di-atomic)', need: { N: 2 }, equation: '2N → N₂', verified: true },
        { id: 'Cl2',   formula: 'Cl₂',    kind: 'Đơn chất (Di-atomic)', need: { Cl: 2 }, equation: '2Cl → Cl₂', verified: true },
        { id: 'NaCl',  formula: 'NaCl',   kind: 'Hợp chất ion',         need: { Na: 1, Cl: 1 }, equation: 'Na + Cl → NaCl', verified: true },
        { id: 'CO',    formula: 'CO',     kind: 'Oxit',                 need: { C: 1, O: 1 }, equation: 'C + O → CO', verified: true },
        { id: 'HF',    formula: 'HF',     kind: 'Hợp chất cộng hóa trị', need: { H: 1, F: 1 }, equation: 'H + F → HF', verified: true },
        // 3 nguyên tử
        { id: 'H2O',   formula: 'H₂O',    kind: 'Oxit / Hợp chất',      need: { H: 2, O: 1 }, equation: '2H + O → H₂O', verified: true },
        { id: 'CO2',   formula: 'CO₂',    kind: 'Oxit axit',            need: { C: 1, O: 2 }, equation: 'C + 2O → CO₂', verified: true },
        { id: 'SO2',   formula: 'SO₂',    kind: 'Oxit axit',            need: { S: 1, O: 2 }, equation: 'S + 2O → SO₂', verified: true },
        { id: 'NO2',   formula: 'NO₂',    kind: 'Oxit nitơ',            need: { N: 1, O: 2 }, equation: 'N + 2O → NO₂', verified: true },
        { id: 'NaOH',  formula: 'NaOH',   kind: 'Hydroxide',            need: { Na: 1, O: 1, H: 1 }, equation: 'Na + O + H → NaOH', verified: true },
        { id: 'KOH',   formula: 'KOH',    kind: 'Hydroxide',            need: { K: 1, O: 1, H: 1 }, equation: 'K + O + H → KOH', verified: true },
        { id: 'HCN',   formula: 'HCN',    kind: 'Hợp chất',             need: { H: 1, C: 1, N: 1 }, equation: 'H + C + N → HCN', verified: true },
        // 4 nguyên tử
        { id: 'NH3',   formula: 'NH₃',    kind: 'Hydride',              need: { N: 1, H: 3 }, equation: 'N + 3H → NH₃', verified: true },
        { id: 'PH3',   formula: 'PH₃',    kind: 'Hydride',              need: { P: 1, H: 3 }, equation: 'P + 3H → PH₃', verified: true },
        { id: 'H2O2',  formula: 'H₂O₂',   kind: 'Peroxide',             need: { H: 2, O: 2 }, equation: '2H + 2O → H₂O₂', verified: true },
        { id: 'SO3',   formula: 'SO₃',    kind: 'Oxit axit',            need: { S: 1, O: 3 }, equation: 'S + 3O → SO₃', verified: true },
        { id: 'PCl3',  formula: 'PCl₃',   kind: 'Halide',               need: { P: 1, Cl: 3 }, equation: 'P + 3Cl → PCl₃', verified: true },
        { id: 'AlCl3', formula: 'AlCl₃',  kind: 'Muối halide',          need: { Al: 1, Cl: 3 }, equation: 'Al + 3Cl → AlCl₃', verified: true },
        // 5 nguyên tử
        { id: 'CH4',   formula: 'CH₄',    kind: 'Hydrocacbon',          need: { C: 1, H: 4 }, equation: 'C + 4H → CH₄', verified: true },
        { id: 'SiH4',  formula: 'SiH₄',   kind: 'Silane',               need: { Si: 1, H: 4 }, equation: 'Si + 4H → SiH₄', verified: true },
        { id: 'CCl4',  formula: 'CCl₄',   kind: 'Halide',               need: { C: 1, Cl: 4 }, equation: 'C + 4Cl → CCl₄', verified: true },
        { id: 'SiCl4', formula: 'SiCl₄',  kind: 'Halide',               need: { Si: 1, Cl: 4 }, equation: 'Si + 4Cl → SiCl₄', verified: true },
        { id: 'CaCO3', formula: 'CaCO₃',  kind: 'Muối carbonate',       need: { Ca: 1, C: 1, O: 3 }, equation: 'Ca + C + 3O → CaCO₃', verified: true },
        { id: 'CaSO3', formula: 'CaSO₃',  kind: 'Muối sulfite',         need: { Ca: 1, S: 1, O: 3 }, equation: 'Ca + S + 3O → CaSO₃', verified: true },
        // 6 nguyên tử
        { id: 'CH3OH', formula: 'CH₃OH',  kind: 'Alcohol',              need: { C: 1, H: 4, O: 1 }, equation: 'C + 4H + O → CH₃OH', verified: true },
        { id: 'Na2CO3',formula: 'Na₂CO₃', kind: 'Muối carbonate',       need: { Na: 2, C: 1, O: 3 }, equation: '2Na + C + 3O → Na₂CO₃', verified: true },
        { id: 'H2SO3', formula: 'H₂SO₃',  kind: 'Axit (mô hình)',       need: { H: 2, S: 1, O: 3 }, equation: '2H + S + 3O → H₂SO₃', verified: true },
        { id: 'Fe2O3_m',formula:'Fe₂O₃ (6-atom)', kind: 'Oxit sắt (3O+2Fe+1H)', need: { Fe: 2, O: 3, H: 1 }, equation: 'Mô phỏng cụm 6 nguyên tử', verified: false }
      ].map(item => ({
        ...item,
        atomCount: Object.values(item.need).reduce((a, b) => a + b, 0),
        elementCount: Object.keys(item.need).length,
        mode: item.verified ? 'scientific' : 'exploration'
      }));

      // Bổ sung tập giả lập đánh dấu rõ ràng cho Exploration Mode ở các bậc 2..6
      const EXPLORATION_SYNTHESIS_LAB = (() => {
        const list = [];
        const base = [
          [2, 'SIM-2A', 'Cụm 2 nguyên tử (Giả lập)', { Fe: 1, O: 1 }],
          [2, 'SIM-2B', 'Cụm 2 nguyên tử (Giả lập)', { Mg: 1, S: 1 }],
          [3, 'SIM-3A', 'Cụm 3 nguyên tử (Giả lập)', { Al: 1, O: 2 }],
          [3, 'SIM-3B', 'Cụm 3 nguyên tử (Giả lập)', { Ca: 1, Cl: 2 }],
          [4, 'SIM-4A', 'Cụm 4 nguyên tử (Giả lập)', { Fe: 1, O: 3 }],
          [4, 'SIM-4B', 'Cụm 4 nguyên tử (Giả lập)', { Mg: 1, O: 2, H: 1 }],
          [5, 'SIM-5A', 'Cụm 5 nguyên tử (Giả lập)', { Al: 2, O: 3 }],
          [5, 'SIM-5B', 'Cụm 5 nguyên tử (Giả lập)', { Na: 2, S: 1, O: 2 }],
          [6, 'SIM-6A', 'Cụm 6 nguyên tử (Giả lập)', { Ca: 1, O: 4, H: 1 }],
          [6, 'SIM-6B', 'Cụm 6 nguyên tử (Giả lập)', { Si: 1, O: 4, H: 1 }]
        ];
        for (const [atomCount, formula, kind, need] of base) {
          list.push({
            id: `sim_${formula}`,
            formula,
            kind,
            need,
            equation: `[Giả lập] ${Object.entries(need).map(([k, v]) => `${v > 1 ? v : ''}${k}`).join(' + ')}`,
            atomCount,
            elementCount: Object.keys(need).length,
            verified: false,
            simulated: true,
            mode: 'exploration'
          });
        }
        return list;
      })();

      function validateLibrary(items) {
        if (!Array.isArray(items) || items.length === 0) return false;
        return items.every(it => {
          if (!it || !it.need || typeof it.need !== 'object') return false;
          const entries = Object.entries(it.need);
          if (entries.length === 0) return false;
          const sum = entries.reduce((s, [k, v]) => {
            if (!ELEMENTS[k] || typeof v !== 'number' || v <= 0) return NaN;
            return s + v;
          }, 0);
          return Number.isFinite(sum) && sum === it.atomCount && entries.length === it.elementCount;
        });
      }

      const LIBRARY_VALID = validateLibrary(SCIENTIFIC_COMPOUNDS) && validateLibrary(EXPLORATION_SYNTHESIS_LAB);
      function kindName(t){ const m=/^Cụm (\d+) nguyên tử/.exec(t.kind); if(m) return L.simKind.replace('{n}',m[1]); const k=KIND[t.kind]; return k ? (LANG==='fr'?k[1]:LANG==='en'?k[0]:t.kind) : t.kind; }
      function eqName(t){ if(t.equation==='Mô phỏng cụm 6 nguyên tử') return L.simCluster6; return t.equation.replace('[Giả lập]',L.simTag); }

      // =========================================================
      // 2. PROGRESSION ENGINE (5 bậc: 2 -> 6 nguyên tử)
      // =========================================================
      const TIERS = [
        { tier: 1, atomCount: 2, minScore: 0,     nextScore: 1200,  speed: 900,  bonus: 250 },
        { tier: 2, atomCount: 3, minScore: 1200,  nextScore: 3000,  speed: 740,  bonus: 450 },
        { tier: 3, atomCount: 4, minScore: 3000,  nextScore: 6000,  speed: 590,  bonus: 700 },
        { tier: 4, atomCount: 5, minScore: 6000,  nextScore: 10000, speed: 460,  bonus: 1000 },
        { tier: 5, atomCount: 6, minScore: 10000, nextScore: 18000, speed: 350,  bonus: 1500 }
      ];

      class ProgressionEngine {
        constructor(mode) {
          this.mode = mode;
          this.tierIndex = 0;
          this.targets = [];
          this.completedIds = new Set();
          this.totalTargetsCompleted = 0;
          this.totalTargetsAssigned = 0;
        }

        getPoolForTier(atomCount) {
          const verifiedOnly = SCIENTIFIC_COMPOUNDS.filter(c => c.atomCount === atomCount && c.verified);
          if (this.mode === 'scientific') {
            return verifiedOnly.length >= 3
              ? verifiedOnly
              : SCIENTIFIC_COMPOUNDS.filter(c => c.atomCount === atomCount);
          }
          const combined = [
            ...verifiedOnly,
            ...EXPLORATION_SYNTHESIS_LAB.filter(c => c.atomCount === atomCount)
          ];
          return combined.length >= 3 ? combined : SCIENTIFIC_COMPOUNDS.filter(c => c.atomCount === atomCount);
        }

        rollTargets(tierIndex) {
          this.tierIndex = tierIndex;
          const atomCount = TIERS[tierIndex].atomCount;
          const pool = [...this.getPoolForTier(atomCount)];
          pool.sort(() => Math.random() - 0.5);
          this.targets = pool.slice(0, Math.min(3, pool.length));
          this.completedIds.clear();
          this.totalTargetsAssigned += this.targets.length;
          return this.getActiveElementPool();
        }

        getActiveElementPool() {
          const set = new Set();
          this.targets.forEach(t => Object.keys(t.need).forEach(el => set.add(el)));
          return Array.from(set);
        }

        markCompleted(targetId) {
          if (!this.completedIds.has(targetId)) {
            this.completedIds.add(targetId);
            this.totalTargetsCompleted++;
            return true;
          }
          return false;
        }

        isTierCleared() {
          return this.targets.length > 0 && this.completedIds.size >= this.targets.length;
        }
      }

      // =========================================================
      // 3. SCORING ENGINE (Chống khai thác điểm rơi vô thưởng)
      // =========================================================
      class ScoringEngine {
        constructor() {
          this.score = 0;
          this.comboMultiplier = 1;
          this.consecutiveReactions = 0;
          this.totalMatches = 0;
          this.maxTierReached = 1;
        }

        reset() {
          this.score = 0;
          this.comboMultiplier = 1;
          this.consecutiveReactions = 0;
          this.totalMatches = 0;
          this.maxTierReached = 1;
        }

        awardReaction(atomCount, chainIndex, isNewTarget) {
          this.consecutiveReactions++;
          this.totalMatches++;
          this.comboMultiplier = Math.min(5, 1 + Math.floor((this.consecutiveReactions - 1) / 2));
          const base = atomCount * 110;
          const chainBonus = (chainIndex - 1) * 75;
          const targetBonus = isNewTarget ? 120 : 0;
          const pts = (base + chainBonus + targetBonus) * this.comboMultiplier;
          this.score += pts;
          return pts;
        }

        awardMilestone(tierBonus) {
          const capped = Math.min(2000, tierBonus);
          this.score += capped;
          return capped;
        }

        breakStreak() {
          this.consecutiveReactions = 0;
          this.comboMultiplier = 1;
        }
      }

      // =========================================================
      // 4. SAFE STORAGE & SESSION HISTORY
      // =========================================================
      const STORAGE_KEY = 'evera_escalation_v2_history';
      function loadHistory() {
        try {
          const raw = localStorage.getItem(STORAGE_KEY);
          const parsed = raw ? JSON.parse(raw) : [];
          return Array.isArray(parsed) ? parsed : [];
        } catch (_) {
          return [];
        }
      }

      function saveSessionRecord(record) {
        try {
          const hist = loadHistory();
          hist.unshift(record);
          localStorage.setItem(STORAGE_KEY, JSON.stringify(hist.slice(0, 20)));
        } catch (_) {
          // Bỏ qua an toàn khi storage bị chặn
        }
      }

      function getPersonalBest() {
        const hist = loadHistory();
        return hist.reduce((m, r) => Math.max(m, Number(r.score) || 0), 0);
      }

      // =========================================================
      // 5. GAME ENGINE, RENDERER & INPUT CONTROLLER
      // =========================================================
      const COLS = 8;
      const ROWS = 13;
      const CELL = 40;

      const boardCanvas = document.getElementById('eel-board');
      const boardCtx = boardCanvas.getContext('2d');
      const nextCanvas = document.getElementById('eel-next');
      const nextCtx = nextCanvas.getContext('2d');

      function setupHiDPI(canvas, ctx, w, h) {
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        canvas.width = w * dpr;
        canvas.height = h * dpr;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      }
      setupHiDPI(boardCanvas, boardCtx, COLS * CELL, ROWS * CELL);
      setupHiDPI(nextCanvas, nextCtx, 140, 60);

      const state = {
        mode: 'scientific',
        grid: Array.from({ length: ROWS }, () => Array(COLS).fill(null)),
        current: null,
        next: null,
        activePool: ['H', 'O'],
        particles: [],
        running: false,
        paused: false,
        resolving: false,
        sessionId: 0,
        rafId: null,
        lastTime: 0,
        dropTimer: 0,
        startTime: 0,
        elapsedMs: 0,
        isNewRecord: false
      };

      const progression = new ProgressionEngine('scientific');
      const scoring = new ScoringEngine();

      function showToast(msg) {
        const el = document.getElementById('eel-toast');
        el.textContent = msg;
        el.classList.add('show');
        clearTimeout(showToast._t);
        showToast._t = setTimeout(() => el.classList.remove('show'), 1400);
      }

      function setStatus(text) {
        document.getElementById('eel-statusNote').textContent = `${L.status}: ${text}`;
      }

      function syncControls() {
        const active = state.running && !state.resolving;
        document.getElementById('eel-pauseBtn').disabled = !active;
        document.getElementById('eel-rerollBtn').disabled = state.resolving;
        ['eel-tLeft', 'eel-tRight', 'eel-tRotate', 'eel-tDrop'].forEach(id => {
          document.getElementById(id).disabled = !active || state.paused;
        });
      }

      function createPair() {
        const pick = () => state.activePool[Math.floor(Math.random() * state.activePool.length)];
        return { a: pick(), b: pick(), x: 3, y: 0, rot: 0 };
      }

      function getCells(pair) {
        const offsets = [
          [[0, 0], [1, 0]],
          [[0, 0], [0, 1]],
          [[1, 0], [0, 0]],
          [[0, 1], [0, 0]]
        ][pair.rot];
        return [
          { x: pair.x + offsets[0][0], y: pair.y + offsets[0][1], type: pair.a },
          { x: pair.x + offsets[1][0], y: pair.y + offsets[1][1], type: pair.b }
        ];
      }

      function canPlace(pair) {
        return getCells(pair).every(c =>
          c.x >= 0 && c.x < COLS && c.y >= 0 && c.y < ROWS && !state.grid[c.y][c.x]
        );
      }

      function movePair(dx, dy) {
        if (!state.running || state.paused || state.resolving || !state.current) return false;
        const candidate = { ...state.current, x: state.current.x + dx, y: state.current.y + dy };
        if (canPlace(candidate)) {
          state.current = candidate;
          return true;
        }
        return false;
      }

      function rotatePair() {
        if (!state.running || state.paused || state.resolving || !state.current) return;
        const nextRot = (state.current.rot + 1) % 4;
        for (const kick of [0, -1, 1]) {
          const candidate = { ...state.current, rot: nextRot, x: state.current.x + kick };
          if (canPlace(candidate)) {
            state.current = candidate;
            return;
          }
        }
      }

      function applyGravity() {
        for (let c = 0; c < COLS; c++) {
          let write = ROWS - 1;
          for (let r = ROWS - 1; r >= 0; r--) {
            const cell = state.grid[r][c];
            if (cell) {
              if (write !== r) {
                state.grid[write][c] = cell;
                state.grid[r][c] = null;
              }
              write--;
            }
          }
        }
      }

      function findConnectedComponents() {
        const seen = Array.from({ length: ROWS }, () => Array(COLS).fill(false));
        const dirs = [[1,0],[-1,0],[0,1],[0,-1]];
        const comps = [];
        for (let r = 0; r < ROWS; r++) {
          for (let c = 0; c < COLS; c++) {
            if (!state.grid[r][c] || seen[r][c]) continue;
            const comp = [];
            const q = [[r, c]];
            seen[r][c] = true;
            while (q.length) {
              const [cr, cc] = q.shift();
              comp.push({ r: cr, c: cc, type: state.grid[cr][cc] });
              for (const [dr, dc] of dirs) {
                const nr = cr + dr, nc = cc + dc;
                if (nr >= 0 && nr < ROWS && nc >= 0 && nc < COLS && state.grid[nr][nc] && !seen[nr][nc]) {
                  seen[nr][nc] = true;
                  q.push([nr, nc]);
                }
              }
            }
            comps.push(comp);
          }
        }
        return comps;
      }

      function matchTargetInComponents(comps) {
        for (const target of progression.targets) {
          for (const comp of comps) {
            const buckets = Object.create(null);
            for (const cell of comp) {
              (buckets[cell.type] ||= []).push(cell);
            }
            let ok = true;
            const picked = [];
            for (const [el, needCount] of Object.entries(target.need)) {
              const list = buckets[el];
              if (!list || list.length < needCount) {
                ok = false;
                break;
              }
              picked.push(...list.slice(0, needCount));
            }
            if (ok) return { target, cells: picked };
          }
        }
        return null;
      }

      function spawnParticles(cx, cy, color) {
        for (let i = 0; i < 10; i++) {
          const a = (Math.PI * 2 * i) / 10 + Math.random() * 0.3;
          const sp = 1.4 + Math.random() * 2.2;
          state.particles.push({ x: cx, y: cy, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, r: 3, life: 1, color });
        }
      }

      function checkDangerWarning() {
        const topOccupied = state.grid[0].some(Boolean) || state.grid[1].some(Boolean);
        document.getElementById('eel-boardCard').classList.toggle('danger', topOccupied);
      }

      async function lockAndResolve() {
        const sessionGuard = state.sessionId;
        state.resolving = true;
        syncControls();
        setStatus(L.resolving);

        for (const c of getCells(state.current)) {
          state.grid[c.y][c.x] = c.type;
        }
        state.current = null;
        applyGravity();

        let chain = 0;
        let matchedAny = false;
        while (state.running && sessionGuard === state.sessionId) {
          const comps = findConnectedComponents();
          const match = matchTargetInComponents(comps);
          if (!match) break;

          matchedAny = true;
          chain++;
          for (const cell of match.cells) {
            spawnParticles((cell.c + 0.5) * CELL, (cell.r + 0.5) * CELL, ELEMENTS[cell.type].color);
            state.grid[cell.r][cell.c] = null;
          }

          const isNew = progression.markCompleted(match.target.id);
          const pts = scoring.awardReaction(match.target.atomCount, chain, isNew);
          showToast(`${match.target.formula} +${pts}${chain > 1 ? ` (x${chain})` : ''}`);
          renderHUD();
          await new Promise(r => setTimeout(r, 220));
          if (!state.running || sessionGuard !== state.sessionId) return;
          applyGravity();
        }

        if (!matchedAny) scoring.breakStreak();

        // Kiểm tra vượt bậc theo điểm hoặc hoàn thành 3 mục tiêu
        const tierFromScore = TIERS.reduce((acc, t, idx) => (scoring.score >= t.minScore ? idx : acc), 0);
        let escalated = false;
        if (tierFromScore > progression.tierIndex) {
          progression.tierIndex = tierFromScore;
          escalated = true;
        }
        if (progression.isTierCleared()) {
          const bonus = scoring.awardMilestone(TIERS[progression.tierIndex].bonus);
          progression.tierIndex = Math.min(TIERS.length - 1, progression.tierIndex + 1);
          escalated = true;
          showToast(`${L.milestone} +${bonus} ${L.points} → ${L.tierWord} ${progression.tierIndex + 1}`);
        }
        scoring.maxTierReached = Math.max(scoring.maxTierReached, progression.tierIndex + 1);
        if (escalated) {
          state.activePool = progression.rollTargets(progression.tierIndex);
        }

        checkDangerWarning();
        state.resolving = false;
        syncControls();
        renderHUD();
        setStatus(L.active);
        spawnNextPair();
      }

      function hardDrop() {
        if (!state.running || state.paused || state.resolving || !state.current) return;
        while (movePair(0, 1)) {}
        lockAndResolve();
      }

      function spawnNextPair() {
        state.current = state.next || createPair();
        state.next = createPair();
        drawNext();
        if (!canPlace(state.current)) {
          finishSession();
        }
      }

      function renderHUD() {
        const tierCfg = TIERS[progression.tierIndex];
        const best = Math.max(getPersonalBest(), scoring.score);

        document.getElementById('eel-scoreVal').textContent = scoring.score.toLocaleString(L.locale);
        document.getElementById('eel-bestVal').textContent = best.toLocaleString(L.locale);
        document.getElementById('eel-tierVal').textContent = `${tierCfg.tier} / ${TIERS.length}`;
        document.getElementById('eel-comboVal').textContent = `x${scoring.comboMultiplier} • ${scoring.consecutiveReactions}`;
        document.getElementById('eel-tierPill').textContent = `${L.tierWord} ${tierCfg.tier} • ${tierCfg.atomCount} ${L.atoms}`;
        document.getElementById('eel-tierMeta').textContent = `${L.fallSpeed}: ${tierCfg.speed}ms • ${L.nextThresh}: ${tierCfg.nextScore.toLocaleString(L.locale)}`;

        const modeBadge = document.getElementById('eel-modeBadge');
        if (state.mode === 'scientific') {
          modeBadge.textContent = L.sci + ' (Verified)';
          modeBadge.className = 'pill';
        } else {
          modeBadge.textContent = L.exp + ' (Simulated)';
          modeBadge.className = 'pill sim';
        }

        const span = Math.max(1, tierCfg.nextScore - tierCfg.minScore);
        const pct = Math.max(0, Math.min(100, ((scoring.score - tierCfg.minScore) / span) * 100));
        document.getElementById('eel-progressBar').style.width = `${pct}%`;

        const chips = document.getElementById('eel-goalChips');
        const list = document.getElementById('eel-targetList');
        chips.innerHTML = '';
        list.innerHTML = '';

        progression.targets.forEach(t => {
          const done = progression.completedIds.has(t.id);
          const chip = document.createElement('div');
          chip.className = 'goal-chip' + (done ? ' done' : '');
          chip.textContent = `${done ? '✓ ' : ''}${t.formula}`;
          chips.appendChild(chip);

          const item = document.createElement('div');
          item.className = 'target-item' + (done ? ' done' : '');
          item.innerHTML = `
            <div class="target-head">
              <span>${done ? '✓ ' : ''}${t.formula} — ${kindName(t)}</span>
              <span>${t.atomCount}A / ${t.elementCount}E</span>
            </div>
            <div class="target-meta">${eqName(t)}</div>
          `;
          list.appendChild(item);
        });
      }

      function drawAtom(ctx, cx, cy, type, r = 16.5, alpha = 1) {
        const info = ELEMENTS[type] || ELEMENTS.H;
        ctx.save();
        ctx.globalAlpha = alpha;
        const g = ctx.createRadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.15, cx, cy, r);
        g.addColorStop(0, '#ffffff');
        g.addColorStop(0.35, info.color);
        g.addColorStop(1, info.glow);
        ctx.beginPath();
        ctx.arc(cx, cy, r, 0, Math.PI * 2);
        ctx.fillStyle = g;
        ctx.fill();
        ctx.fillStyle = info.text;
        ctx.font = `800 ${type.length > 1 ? r * 0.72 : r * 0.88}px system-ui, sans-serif`;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(info.symbol, cx, cy + 0.5);
        ctx.restore();
      }

      function drawNext() {
        nextCtx.clearRect(0, 0, 140, 60);
        if (!state.next) return;
        drawAtom(nextCtx, 48, 30, state.next.a, 15);
        drawAtom(nextCtx, 92, 30, state.next.b, 15);
      }

      function renderBoard() {
        boardCtx.clearRect(0, 0, COLS * CELL, ROWS * CELL);
        boardCtx.strokeStyle = 'rgba(30, 61, 88, 0.35)';
        boardCtx.lineWidth = 1;
        for (let r = 0; r <= ROWS; r++) {
          boardCtx.beginPath();
          boardCtx.moveTo(0, r * CELL);
          boardCtx.lineTo(COLS * CELL, r * CELL);
          boardCtx.stroke();
        }
        for (let c = 0; c <= COLS; c++) {
          boardCtx.beginPath();
          boardCtx.moveTo(c * CELL, 0);
          boardCtx.lineTo(c * CELL, ROWS * CELL);
          boardCtx.stroke();
        }

        for (let r = 0; r < ROWS; r++) {
          for (let c = 0; c < COLS; c++) {
            const cell = state.grid[r][c];
            if (cell) drawAtom(boardCtx, (c + 0.5) * CELL, (r + 0.5) * CELL, cell);
          }
        }

        if (state.current && state.running) {
          const ghost = { ...state.current };
          while (canPlace({ ...ghost, y: ghost.y + 1 })) ghost.y++;
          for (const g of getCells(ghost)) {
            drawAtom(boardCtx, (g.x + 0.5) * CELL, (g.y + 0.5) * CELL, g.type, 16, 0.22);
          }
          const cells = getCells(state.current);
          boardCtx.strokeStyle = 'rgba(45, 212, 191, 0.6)';
          boardCtx.lineWidth = 4;
          boardCtx.beginPath();
          boardCtx.moveTo((cells[0].x + 0.5) * CELL, (cells[0].y + 0.5) * CELL);
          boardCtx.lineTo((cells[1].x + 0.5) * CELL, (cells[1].y + 0.5) * CELL);
          boardCtx.stroke();
          for (const cell of cells) {
            drawAtom(boardCtx, (cell.x + 0.5) * CELL, (cell.y + 0.5) * CELL, cell.type);
          }
        }

        state.particles = state.particles.filter(p => p.life > 0);
        for (const p of state.particles) {
          p.x += p.vx;
          p.y += p.vy;
          p.life -= 0.045;
          boardCtx.save();
          boardCtx.globalAlpha = Math.max(0, p.life);
          boardCtx.fillStyle = p.color;
          boardCtx.beginPath();
          boardCtx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
          boardCtx.fill();
          boardCtx.restore();
        }
      }

      function stopLoop() {
        if (state.rafId !== null) {
          cancelAnimationFrame(state.rafId);
          state.rafId = null;
        }
      }

      function loop(now) {
        if (!state.running) return;
        const dt = Math.min(100, now - state.lastTime);
        state.lastTime = now;

        if (!state.paused && !state.resolving && state.current) {
          state.elapsedMs += dt;
          state.dropTimer += dt;
          const speed = TIERS[progression.tierIndex].speed;
          if (state.dropTimer >= speed) {
            state.dropTimer = 0;
            if (!movePair(0, 1)) lockAndResolve();
          }
        }

        renderBoard();
        state.rafId = requestAnimationFrame(loop);
      }

      function startSession() {
        if (!LIBRARY_VALID) {
          setStatus(L.libError);
          return;
        }
        stopLoop();
        state.sessionId++;
        state.grid = Array.from({ length: ROWS }, () => Array(COLS).fill(null));
        state.particles = [];
        state.paused = false;
        state.resolving = false;
        state.running = true;
        state.dropTimer = 0;
        state.elapsedMs = 0;
        state.isNewRecord = false;

        scoring.reset();
        progression.mode = state.mode;
        progression.totalTargetsCompleted = 0;
        progression.totalTargetsAssigned = 0;
        state.activePool = progression.rollTargets(0);

        state.next = createPair();
        spawnNextPair();
        renderHUD();
        syncControls();
        setStatus(L.active);

        document.getElementById('eel-sessionSummary').style.display = 'none';
        document.getElementById('eel-overlay').classList.remove('summary');
        document.getElementById('eel-overlay').classList.add('hidden');
        document.getElementById('eel-pauseBtn').textContent = L.pause;

        state.lastTime = performance.now();
        state.rafId = requestAnimationFrame(loop);
      }

      function togglePause() {
        if (!state.running || state.resolving) return;
        state.paused = !state.paused;
        const overlay = document.getElementById('eel-overlay');
        if (state.paused) {
          setStatus(L.paused);
          document.getElementById('eel-pauseBtn').textContent = L.resume;
          document.getElementById('eel-overlayTitle').textContent = L.pausedTitle;
          document.getElementById('eel-overlayDesc').textContent = L.pausedDesc;
          document.getElementById('eel-sessionSummary').style.display = 'none';
          overlay.classList.remove('summary');
          document.getElementById('eel-startBtn').textContent = L.resume;
          document.getElementById('eel-restartBtn').style.display='';
          overlay.classList.remove('hidden');
        } else {
          setStatus(L.active);
          document.getElementById('eel-pauseBtn').textContent = L.pause;
          overlay.classList.add('hidden');
          state.lastTime = performance.now();
        }
        syncControls();
      }

      function finishSession() {
        state.running = false;
        stopLoop();
        syncControls();
        setStatus(L.ended);

        const prevBest = getPersonalBest();
        state.isNewRecord = scoring.score > 0 && scoring.score > prevBest;
        const sec = Math.max(1, Math.round(state.elapsedMs / 1000));
        const rate = progression.totalTargetsAssigned > 0
          ? Math.round((progression.totalTargetsCompleted / progression.totalTargetsAssigned) * 100)
          : 0;

        saveSessionRecord({
          at: new Date().toISOString(),
          mode: state.mode,
          score: scoring.score,
          maxTier: scoring.maxTierReached,
          matches: scoring.totalMatches,
          durationSec: sec
        });

        const bestAfter = Math.max(prevBest, scoring.score);
        const summary = document.getElementById('eel-sessionSummary');
        summary.style.display = 'grid';
        summary.innerHTML = `
          <div class="box"><span>${L.score}</span><strong>${scoring.score.toLocaleString(L.locale)}</strong></div>
          <div class="box"><span>${L.best}</span><strong>${bestAfter.toLocaleString(L.locale)}</strong></div>
          <div class="box"><span>${L.maxTier}</span><strong>${L.tierWord} ${scoring.maxTierReached}</strong></div>
          <div class="box"><span>${L.matches}</span><strong>${scoring.totalMatches}</strong></div>
          <div class="box"><span>${L.streak}</span><strong>${scoring.consecutiveReactions}</strong></div>
          <div class="box"><span>${L.targetsDone}</span><strong>${progression.totalTargetsCompleted} (${rate}%)</strong></div>
          <div class="box"><span>${L.playTime}</span><strong>${sec}s</strong></div>
          <div class="box"><span>${L.achievement}</span><strong>${state.isNewRecord ? L.newRecord : L.done}</strong></div>
        `;

        document.getElementById('eel-overlayTitle').textContent = L.summaryTitle;
        document.getElementById('eel-overlayDesc').textContent = state.mode === 'scientific'
          ? L.sciDesc
          : L.expDesc;
        document.getElementById('eel-startBtn').textContent = L.playAgain;
        document.getElementById('eel-restartBtn').style.display='none';
        document.getElementById('eel-overlay').classList.add('summary');
        document.getElementById('eel-overlay').classList.remove('hidden');
        renderHUD();
      }

      // =========================================================
      // 6. INPUT CONTROLS (Keyboard, Touch, Swipe)
      // =========================================================
      document.addEventListener('keydown', e => {
        if (state.running && !state.paused && ['ArrowLeft','ArrowRight','ArrowDown','ArrowUp','Space'].includes(e.code)) e.preventDefault();
        if (e.code === 'KeyP') { togglePause(); return; }
        if (!state.running || state.paused || state.resolving) return;
        if (e.code === 'ArrowLeft') movePair(-1, 0);
        else if (e.code === 'ArrowRight') movePair(1, 0);
        else if (e.code === 'ArrowDown') movePair(0, 1);
        else if (e.code === 'ArrowUp') rotatePair();
        else if (e.code === 'Space') hardDrop();
      });

      let touchStart = null;
      boardCanvas.addEventListener('touchstart', e => {
        if (!e.touches.length) return;
        touchStart = { x: e.touches[0].clientX, y: e.touches[0].clientY, moved: false };
      }, { passive: true });

      boardCanvas.addEventListener('touchmove', e => {
        if (!touchStart || !e.touches.length || !state.running || state.paused || state.resolving) return;
        const dx = e.touches[0].clientX - touchStart.x;
        const dy = e.touches[0].clientY - touchStart.y;
        if (Math.abs(dx) > 26) {
          movePair(dx > 0 ? 1 : -1, 0);
          touchStart.x = e.touches[0].clientX;
          touchStart.moved = true;
        } else if (dy > 32) {
          movePair(0, 1);
          touchStart.y = e.touches[0].clientY;
          touchStart.moved = true;
        }
      }, { passive: true });

      boardCanvas.addEventListener('touchend', () => {
        if (touchStart && !touchStart.moved) rotatePair();
        touchStart = null;
      });

      document.getElementById('eel-startBtn').addEventListener('click', () => { if (state.running && state.paused) { togglePause(); } else { rerollsLeft = 3; syncReroll(); startSession(); } });
      document.getElementById('eel-restartBtn').addEventListener('click', () => { rerollsLeft = 3; syncReroll(); startSession(); });
      document.getElementById('eel-pauseBtn').addEventListener('click', togglePause);
      let rerollsLeft = 3;
      function syncReroll(){ const rb=document.getElementById('eel-rerollBtn'); rb.textContent = rerollsLeft>0 ? L.rerollLeft.replace('{n}',rerollsLeft) : L.noReroll; rb.disabled = rerollsLeft<=0; }
      document.getElementById('eel-rerollBtn').addEventListener('click', () => {
        if (state.resolving || rerollsLeft<=0) return;
        rerollsLeft--; syncReroll();
        const prevScore = scoring.score;
        if (!state.running) {
          startSession();
          return;
        }
        state.activePool = progression.rollTargets(progression.tierIndex);
        state.next = createPair();
        drawNext();
        renderHUD();
        showToast(`${L.rerolled} ${L.tierWord} ${progression.tierIndex + 1} (${L.scoreKept} ${prevScore})`);
      });

      document.getElementById('eel-modeScientific').addEventListener('click', () => {
        state.mode = 'scientific';
        document.getElementById('eel-modeScientific').classList.add('active');
        document.getElementById('eel-modeExploration').classList.remove('active');
        progression.mode = 'scientific';
        if (state.running) { state.running=false; state.paused=false; stopLoop(); document.getElementById('eel-overlay').classList.remove('summary'); document.getElementById('eel-overlay').classList.remove('hidden'); document.getElementById('eel-overlayTitle').textContent='EVERA ESCALATION LAB'; document.getElementById('eel-overlayDesc').textContent=L.overlayDesc; document.getElementById('eel-startBtn').textContent=L.start; document.getElementById('eel-restartBtn').style.display='none'; setStatus(L.ready.replace(/^[^:]+: /,'')); }
        state.activePool = progression.rollTargets(progression.tierIndex);
        renderHUD(); syncControls();
      });

      document.getElementById('eel-modeExploration').addEventListener('click', () => {
        state.mode = 'exploration';
        document.getElementById('eel-modeExploration').classList.add('active');
        document.getElementById('eel-modeScientific').classList.remove('active');
        progression.mode = 'exploration';
        if (state.running) { state.running=false; state.paused=false; stopLoop(); document.getElementById('eel-overlay').classList.remove('summary'); document.getElementById('eel-overlay').classList.remove('hidden'); document.getElementById('eel-overlayTitle').textContent='EVERA ESCALATION LAB'; document.getElementById('eel-overlayDesc').textContent=L.overlayDesc; document.getElementById('eel-startBtn').textContent=L.start; document.getElementById('eel-restartBtn').style.display='none'; setStatus(L.ready.replace(/^[^:]+: /,'')); }
        state.activePool = progression.rollTargets(progression.tierIndex);
        renderHUD(); syncControls();
      });

      document.getElementById('eel-tLeft').addEventListener('click', () => movePair(-1, 0));
      document.getElementById('eel-tRight').addEventListener('click', () => movePair(1, 0));
      document.getElementById('eel-tRotate').addEventListener('click', rotatePair);
      document.getElementById('eel-tDrop').addEventListener('click', hardDrop);

      // =========================================================
      // 7. BUILT-IN SELF-TESTS (Kiểm thử các trường hợp cốt lõi)
      // =========================================================
      function runSelfTests() {
        const results = [];
        const assert = (name, cond) => results.push({ name, ok: Boolean(cond) });

        assert('Library validation', LIBRARY_VALID);
        const testProg = new ProgressionEngine('scientific');
        for (let i = 0; i < TIERS.length; i++) {
          const pool = testProg.rollTargets(i);
          assert(`Tier ${i + 1} feasible targets`, testProg.targets.length === 3 && pool.length >= 2);
        }

        const testScore = new ScoringEngine();
        const p1 = testScore.awardReaction(2, 1, true);
        const p2 = testScore.awardReaction(3, 2, true);
        assert('Scoring & combo', p1 > 0 && p2 > p1 && testScore.totalMatches === 2);

        const prevGrid = state.grid;
        state.grid = Array.from({ length: ROWS }, () => Array(COLS).fill(null));
        state.grid[12][0] = 'H';
        state.grid[12][1] = 'H';
        state.grid[11][0] = 'O';
        const comps = findConnectedComponents();
        assert('Connected component detection', comps.length === 1 && comps[0].length === 3);
        state.grid = prevGrid;

        const passed = results.filter(r => r.ok).length;
        showToast(`Self-test: ${passed}/${results.length}`);
        console.table(results);
      }

      window.__eelSelfTest = runSelfTests;

      // Khởi tạo trạng thái ban đầu
      state.activePool = progression.rollTargets(0);
      state.next = createPair();
      drawNext();
      renderHUD();
      renderBoard();
      syncControls(); syncReroll();
    })();
  
})();




