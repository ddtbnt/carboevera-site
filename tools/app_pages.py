"""The Apps directory, one page per app, and the apps' shared privacy policy.

Facts about files and versions come from publishing/app-catalog.json; the words are here.
Each text is a (Vietnamese, English, French) triple.
"""
import json
from html import escape as E

LANGS = ('vi', 'en', 'fr')
BASE = 'https://carboevera.com'

T = {
    'title': ('Ứng dụng', 'Apps', 'Applications'),
    'home': ('Trang chủ', 'Home', 'Accueil'),
    'heading': ('Đọc, học, chơi và soạn văn bản', 'Read, learn, play and write', 'Lire, apprendre, jouer et écrire'),
    'intro': ('Ba ứng dụng miễn phí của CarboEvera. Mở là dùng được ngay, không cần tài khoản, và vẫn chạy khi mất mạng.',
              'Three free apps from CarboEvera. Open one and start right away: no account, and they keep working offline.',
              'Trois applications gratuites de CarboEvera. Ouvrez-les et commencez aussitôt, sans compte, même hors ligne.'),
    'open': ('Mở ứng dụng', 'Open the app', 'Ouvrir l’application'),
    'details': ('Chi tiết và cách cài', 'Details and installation', 'Détails et installation'),
    'inside': ('Trong ứng dụng có gì', 'What is inside', 'Ce que contient l’application'),
    'install': ('Cài vào máy', 'Install it on your device', 'L’installer sur votre appareil'),
    'install_intro': ('Bản này chạy trong trình duyệt và có thể cài như ứng dụng, có biểu tượng riêng. Lần mở đầu tiên cần có mạng.',
                      'This edition runs in the browser and can be installed like any app, with its own icon. The first start needs a connection.',
                      'Cette version fonctionne dans le navigateur et s’installe comme une application, avec sa propre icône. Le premier démarrage nécessite une connexion.'),
    'android': ('Điện thoại, máy tính bảng Android', 'Android phones and tablets', 'Téléphones et tablettes Android'),
    'apk': ('Tải cho Android', 'Download for Android', 'Télécharger pour Android'),
    'apk_needs': ('Dành cho Android {0} trở lên', 'For Android {0} or later', 'Pour Android {0} ou version ultérieure'),
    'apk_steps': (
        ('Bấm “Tải cho Android” và chờ tải xong.', 'Tap “Download for Android” and wait for the download to finish.',
         'Touchez « Télécharger pour Android » et attendez la fin du téléchargement.'),
        ('Mở tệp vừa tải. Nếu điện thoại hỏi, cho phép trình duyệt cài ứng dụng cho lần này.',
         'Open the downloaded file. If the phone asks, allow the browser to install apps this time.',
         'Ouvrez le fichier téléchargé. Si le téléphone le demande, autorisez le navigateur à installer des applications pour cette fois.'),
        ('Bấm “Cài đặt”. Xong, bạn có thể tắt quyền cài ứng dụng của trình duyệt.',
         'Tap “Install”. Afterwards you can turn the browser’s install permission off again.',
         'Touchez « Installer ». Vous pourrez ensuite retirer cette autorisation au navigateur.')),
    'apk_trial': ('Nếu máy đang có bản thử cũ, hãy gỡ bản đó trước khi cài.',
                  'If an earlier trial is on the phone, remove it before installing.',
                  'Si une ancienne version d’essai est installée, désinstallez-la d’abord.'),
    'apk_updates': ('Bản tải từ trang này không tự cập nhật. Khi có bản mới, tải và cài đè lên, dữ liệu vẫn giữ nguyên.',
                    'Copies from this page do not update themselves. Install a newer file over the old one and your data stays.',
                    'Les versions téléchargées ici ne se mettent pas à jour seules. Installez le nouveau fichier par-dessus l’ancien : vos données sont conservées.'),
    'apk_check': ('Kiểm tra tệp (dành cho người rành kỹ thuật)', 'Check the file (for technical readers)', 'Vérifier le fichier (pour les personnes averties)'),
    'apk_certificate': ('Chứng chỉ ký, SHA-256', 'Signing certificate, SHA-256', 'Certificat de signature, SHA-256'),
    'web_install': ('Cài bản web', 'Install the web edition', 'Installer la version web'),
    'android_how': ('Mở ứng dụng bằng Chrome, bấm nút ba chấm, rồi chọn “Cài đặt ứng dụng” hoặc “Thêm vào màn hình chính”.',
                    'Open the app in Chrome, tap the three dots, then choose “Install app” or “Add to Home screen”.',
                    'Ouvrez l’application dans Chrome, touchez les trois points, puis « Installer l’application » ou « Ajouter à l’écran d’accueil ».'),
    'computer': ('Máy tính Windows, macOS, Linux', 'Windows, macOS and Linux computers', 'Ordinateurs Windows, macOS et Linux'),
    'computer_how': ('Mở ứng dụng bằng Chrome hoặc Edge, rồi bấm biểu tượng cài đặt ở cuối thanh địa chỉ.',
                     'Open the app in Chrome or Edge, then click the install icon at the end of the address bar.',
                     'Ouvrez l’application dans Chrome ou Edge, puis cliquez sur l’icône d’installation au bout de la barre d’adresse.'),
    'apple': ('iPhone, iPad', 'iPhone and iPad', 'iPhone et iPad'),
    'apple_how': ('Bản dành cho App Store đang được chuẩn bị, hiện chưa có trên kho.',
                  'An App Store edition is being prepared and is not available yet.',
                  'Une version pour l’App Store est en préparation et n’est pas encore disponible.'),
    'limits': ('Điều nên biết', 'Good to know', 'Bon à savoir'),
    'stay': ('Dữ liệu của ứng dụng nằm trong trình duyệt trên máy bạn. Xóa dữ liệu trình duyệt sẽ xóa luôn phần này.',
             'The app keeps its data in the browser on your device. Clearing the browser’s data deletes it.',
             'L’application conserve ses données dans le navigateur de votre appareil. Les effacer dans le navigateur les supprime.'),
    'policy_link': ('Quyền riêng tư của các ứng dụng', 'Privacy policy for the apps', 'Politique de confidentialité des applications'),
    'older': ('Bản tải về trước đây', 'Earlier download', 'Ancien téléchargement'),
    'older_note': ('Các tệp này là bản thử cũ, ít chức năng hơn bản ở trên và ký bằng khóa thử nghiệm. Hãy gỡ bản thử trước khi cài bản Android chính thức.',
                   'These files are an older trial with fewer features than the app above, signed with a test key. Remove the trial before installing the official Android edition.',
                   'Ces fichiers correspondent à un ancien essai, moins complet que l’application ci-dessus et signé avec une clé de test. Désinstallez-le avant d’installer la version Android officielle.'),
    'download': ('Tải', 'Download', 'Télécharger'),
    'source': ('Mã nguồn và giấy phép của bản cũ', 'Source code and licenses of the earlier version', 'Code source et licences de l’ancienne version'),
    'privacy_note': ('Không quảng cáo, không theo dõi, không thu thập dữ liệu.', 'No advertising, no tracking, no data collection.', 'Sans publicité, sans suivi, sans collecte de données.'),
}

APPS = {
    'carboevera': {
        'category': 'EducationalApplication',
        'summary': ('Truyện về vũ trụ, Trái Đất và sự sống, cùng 101 bài học ngắn để hiểu kỹ hơn.',
                    'Stories about the universe, Earth and life, with 101 short lessons to understand them better.',
                    'Des récits sur l’univers, la Terre et la vie, avec 101 courtes leçons pour mieux les comprendre.'),
        'inside': (
            ('13 truyện: Lời tựa, Chương 1, Chương 2 và 10 truyện ngắn. Ứng dụng nhớ chỗ bạn đang đọc.',
             '13 stories: the preface, Chapters 1 and 2, and 10 short tales. The app remembers your place.',
             '13 récits : la préface, les chapitres 1 et 2 et 10 histoires courtes. L’application retient où vous en êtes.'),
            ('101 bài học về thiên văn, quỹ đạo, toán, hóa học và các khái niệm nền tảng, có nguồn tham khảo.',
             '101 lessons on astronomy, orbits, math, chemistry and basic concepts, with sources.',
             '101 leçons sur l’astronomie, les orbites, les mathématiques, la chimie et les notions de base, avec leurs sources.'),
            ('10 mô phỏng để tự tay thử, như quỹ đạo và trọng lực.',
             '10 simulations to try for yourself, such as orbits and gravity.',
             '10 simulations à manipuler, comme les orbites et la gravité.'),
            ('Chỉnh được cỡ chữ.', 'Adjustable text size.', 'Taille du texte réglable.')),
        'limits': (
            ('Chương 2 mới có tiếng Anh. Một số bài thiên văn chưa có tiếng Pháp nên mở bản tiếng Anh.',
             'Chapter 2 is in English only for now. Some astronomy lessons have no French edition yet and open in English.',
             'Le chapitre 2 n’existe qu’en anglais pour l’instant. Certaines leçons d’astronomie, pas encore traduites en français, s’ouvrent en anglais.'),),
    },
    'games': {
        'category': 'GameApplication',
        'summary': ('12 trò chơi khoa học: bay giữa các vì sao, ghép nguyên tố, giữ cân bằng sinh quyển.',
                    '12 science games: fly between the stars, fuse elements, keep a biosphere in balance.',
                    '12 jeux scientifiques : voler entre les étoiles, fusionner des éléments, équilibrer une biosphère.'),
        'inside': (
            ('12 trò chơi chia theo chủ đề: Vũ trụ, Vật chất, Trái Đất, Sự sống và Tư duy.',
             '12 games arranged by subject: space, matter, Earth, life and thinking.',
             '12 jeux classés par thème : l’espace, la matière, la Terre, la vie et la réflexion.'),
            ('Chơi được khi mất mạng, bằng cảm ứng hoặc bàn phím.',
             'Playable offline, by touch or keyboard.',
             'Jouables hors ligne, au doigt ou au clavier.'),
            ('Điểm số lưu trên máy của bạn.', 'Scores stay on your device.', 'Les scores restent sur votre appareil.')),
        'limits': (),
    },
    'everaoffice': {
        'category': 'BusinessApplication',
        'summary': ('Mở, sửa và lưu tệp Word (.docx), TXT và Markdown ngay trên máy của bạn.',
                    'Open, edit and save Word (.docx), TXT and Markdown files on your own device.',
                    'Ouvrez, modifiez et enregistrez des fichiers Word (.docx), TXT et Markdown sur votre appareil.'),
        'inside': (
            ('Tiêu đề, phông chữ, cỡ chữ, màu, căn lề, giãn dòng, danh sách, bảng, ảnh và liên kết.',
             'Headings, fonts, sizes, colors, alignment, line spacing, lists, tables, pictures and links.',
             'Titres, polices, tailles, couleurs, alignement, interligne, listes, tableaux, images et liens.'),
            ('Tìm và thay thế, đếm từ, in hoặc xuất PDF.',
             'Find and replace, word count, printing and PDF export.',
             'Rechercher et remplacer, nombre de mots, impression et export PDF.'),
            ('Tự lưu nháp trên máy. Tài liệu không được gửi lên mạng.',
             'Drafts are kept on the device as you type. Documents are never uploaded.',
             'Brouillons conservés sur l’appareil au fil de la saisie. Aucun document n’est envoyé en ligne.'),
            ('Tài liệu mới bằng tiếng Việt dùng sẵn Times New Roman cỡ 13 và lề trái 3 cm.',
             'New documents start with sensible page settings for your language.',
             'Les nouveaux documents adoptent une mise en page adaptée à votre langue.')),
        'limits': (
            ('Chưa giữ được đầu trang, chân trang, chú thích, nhận xét, công thức và hình vẽ. Ứng dụng báo trước khi mở tệp có các phần này. Tệp gốc không bị sửa.',
             'Headers, footers, notes, comments, equations and drawn shapes are not kept yet. The app tells you when a file has them. Your original file is never changed.',
             'Les en-têtes, pieds de page, notes, commentaires, équations et formes ne sont pas encore conservés. L’application vous prévient si un fichier en contient. L’original n’est jamais modifié.'),
            ('Chưa mở được tệp .doc đời cũ, bảng tính và PDF.',
             'Older .doc files, spreadsheets and PDF files cannot be opened yet.',
             'Les anciens fichiers .doc, les feuilles de calcul et les PDF ne s’ouvrent pas encore.')),
        'apk_limits': (
            ('Bản cài Android chưa in và chưa xuất PDF được. Khi cần, hãy dùng bản web.',
             'The Android edition cannot print or export PDF yet. Use the web edition for that.',
             'La version Android ne permet pas encore d’imprimer ni d’exporter en PDF. Utilisez pour cela la version web.'),),
    },
}

LEARNING = {
    'title': ('CarboEvera Học', 'CarboEvera Learning', 'CarboEvera Apprendre'),
    'heading': ('Phần Học nằm trong ứng dụng CarboEvera', 'Lessons are part of the CarboEvera app', 'Les leçons font partie de l’application CarboEvera'),
    'text': ('Truyện và 101 bài học ở chung một nơi, để bạn đọc xong một câu chuyện là có thể tìm hiểu ngay kiến thức phía sau.',
             'The stories and 101 lessons share one app, so you can go from a story straight to the science behind it.',
             'Les récits et 101 leçons partagent la même application : passez d’une histoire à la science qui l’inspire.'),
}

PRIVACY = {
    'title': ('Quyền riêng tư của các ứng dụng', 'Privacy policy for the apps', 'Politique de confidentialité des applications'),
    'intro': ('Chính sách này áp dụng cho CarboEvera, CarboEvera Games và EveraOffice, cả bản web lẫn bản cài trên điện thoại.',
              'This policy covers CarboEvera, CarboEvera Games and EveraOffice, in their web and mobile editions.',
              'Cette politique s’applique à CarboEvera, CarboEvera Games et EveraOffice, dans leurs versions web et mobiles.'),
    'sections': (
        (('Chúng tôi không thu thập dữ liệu', 'We collect no data', 'Nous ne collectons aucune donnée'),
         ('Các ứng dụng không có tài khoản, quảng cáo, công cụ thống kê hay mã theo dõi. Chúng không gửi cho chúng tôi hoặc bên thứ ba thông tin nào về bạn, và điều này áp dụng cho cả trẻ em.',
          'The apps have no accounts, advertising, analytics or trackers. They send no information about you to us or to anyone else. The same is true for children.',
          'Les applications n’ont ni compte, ni publicité, ni outil de mesure, ni traceur. Elles ne transmettent aucune information vous concernant, ni à nous ni à des tiers. Il en va de même pour les enfants.')),
        (('Dữ liệu nằm trên máy của bạn', 'What stays on your device', 'Ce qui reste sur votre appareil'),
         ('Ngôn ngữ, chỗ đang đọc, bài đã học, điểm số và bản nháp tài liệu chỉ lưu trên máy bạn. Bạn xóa chúng bằng cách xóa bản nháp trong EveraOffice, gỡ ứng dụng, hoặc xóa dữ liệu trang web trong trình duyệt.',
          'Your language, reading place, finished lessons, scores and document drafts are stored only on your device. To delete them, delete a draft in EveraOffice, uninstall the app, or clear the site’s data in your browser.',
          'La langue, votre progression de lecture, les leçons terminées, les scores et les brouillons sont enregistrés uniquement sur votre appareil. Pour les supprimer, effacez un brouillon dans EveraOffice, désinstallez l’application ou effacez les données du site dans le navigateur.')),
        (('Tệp, ảnh và máy ảnh', 'Files, pictures and camera', 'Fichiers, images et appareil photo'),
         ('EveraOffice chỉ đọc tệp hoặc ảnh do bạn chọn, và chỉ dùng máy ảnh khi bạn tự chụp ảnh để chèn vào tài liệu. Tệp được xử lý trên máy.',
          'EveraOffice reads only the files and pictures you choose, and uses the camera only when you take a photo for your document. Files are processed on the device.',
          'EveraOffice ne lit que les fichiers et images que vous choisissez, et n’utilise l’appareil photo que si vous prenez une photo pour votre document. Les fichiers sont traités sur l’appareil.')),
        (('Khi có kết nối mạng', 'When you are online', 'Lorsque vous êtes en ligne'),
         ('Bản web được tải từ carboevera.com, đặt trên GitHub Pages. Như mọi trang web, máy chủ nhận địa chỉ IP của bạn; xem <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">chính sách của GitHub</a>. Liên kết mở ra trang khác thì theo quy định của trang đó.',
          'The web editions load from carboevera.com, which is hosted on GitHub Pages. As with any website, the server receives your IP address; see <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>. Links that open other pages follow the rules of those pages.',
          'Les versions web sont chargées depuis carboevera.com, hébergé sur GitHub Pages. Comme pour tout site, le serveur reçoit votre adresse IP ; consultez la <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">déclaration de confidentialité de GitHub</a>. Les liens vers d’autres pages suivent les règles de ces pages.')),
        (('Thay đổi và liên hệ', 'Changes and contact', 'Modifications et contact'),
         ('Nếu một ứng dụng bắt đầu dùng dữ liệu theo cách khác, trang này sẽ được cập nhật trước. Câu hỏi xin gửi qua trang <a href="/vi/feedback/">Góp ý</a>.',
          'If an app ever starts to use data differently, this page will be updated first. Please send questions through the <a href="/en/feedback/">feedback page</a>.',
          'Si une application devait utiliser des données autrement, cette page serait mise à jour au préalable. Pour toute question, utilisez la page <a href="/fr/feedback/">Avis des lecteurs</a>.')),
    ),
    'date': ('Có hiệu lực từ ngày 24 tháng 12 năm 2026.', 'Effective December 24, 2026.', 'En vigueur depuis le 24 décembre 2026.'),
}


def pick(lang):
    index = LANGS.index(lang)
    return lambda triple: triple[index]


def open_link(app, lang):
    return f'{app["web"]["path"]}?lang={lang}'


def icon(app):
    return f'<img class="app-icon" src="{app["web"]["path"]}icons/icon-192.png" alt="" width="76" height="76">'


def size(count, lang):
    text = f'{count / 1048576:.1f}'
    return (text if lang == 'en' else text.replace('.', ',')) + (' Mio' if lang == 'fr' else ' MiB')


def page(lang, suffix, title, description, main, data):
    """A bare page: apply_apps.py puts its head entries and main part into the site's shell."""
    url = f'{BASE}/{lang}/apps/{suffix}'
    alternates = ''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE}/{l}/apps/{suffix}">' for l in LANGS)
    structured = {'@context': 'https://schema.org', 'url': url, 'name': title, 'description': description, 'inLanguage': lang, **data}
    return f'''<html><head><title>{E(title)} | CarboEvera</title><meta name="description" content="{E(description)}">
<link rel="canonical" href="{url}">{alternates}<link rel="alternate" hreflang="x-default" href="{BASE}/en/apps/{suffix}">
<meta property="og:title" content="{E(title)} | CarboEvera"><meta property="og:description" content="{E(description)}">
<script type="application/ld+json">{json.dumps(structured, ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script></head>
<body><main id="main">{main}</main></body></html>'''


def crumbs(lang, name):
    t = pick(lang)
    html = f'<p class="apps-breadcrumb"><a href="/{lang}/apps/">{t(T["title"])}</a> / {E(name)}</p>'
    data = {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': t(T['title']), 'item': f'{BASE}/{lang}/apps/'},
        {'@type': 'ListItem', 'position': 2, 'name': name}]}
    return html, data


def directory(lang, apps):
    t = pick(lang)
    cards = ''.join(f'''<article class="app-card" id="{app['id']}"><div class="app-card-top">{icon(app)}<h2>{E(app['name'])}</h2></div>
<p>{E(t(APPS[app['id']]['summary']))}</p><p class="app-actions"><a class="app-open" href="{open_link(app, lang)}" aria-label="{t(T['open'])}: {E(app['name'])}">{t(T['open'])}</a>
<a class="app-project-link" href="/{lang}/apps/{app['id']}/" aria-label="{t(T['details'])}: {E(app['name'])}">{t(T['details'])}</a></p></article>''' for app in apps)
    main = f'''<section class="apps-hero"><h1>{t(T['heading'])}</h1><p>{t(T['intro'])}</p></section><div class="app-grid">{cards}</div>
<p class="apps-context">{t(T['privacy_note'])} <a href="/{lang}/apps/privacy/">{t(T['policy_link'])}</a></p>'''
    return page(lang, '', t(T['title']), t(T['intro']), main, {'@type': 'CollectionPage', 'mainEntity': {'@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': app['name'], 'url': f'{BASE}/{lang}/apps/{app["id"]}/'} for i, app in enumerate(apps, 1)]}})


def older(app, lang):
    release = app.get('release')
    if not release:
        return ''
    t = pick(lang)
    files = {f['name']: f for f in release['files']}
    chosen = [('Windows', release['windows']['file'])] if 'windows' in release else []
    chosen.append(('Android', release['android']['file']))
    rows = ''.join(f'<li><a class="app-project-link" download href="{release["download_prefix"]}{name}">{t(T["download"])} {system} · {release["version"]}</a> '
                   f'({size(files[name]["bytes"], lang)})<br>SHA-256: <code class="release-hash">{files[name]["sha256"]}</code></li>' for system, name in chosen)
    extra = [name for name in ('source.zip', 'license.txt', 'third-party-notices.zip', 'third-party-sources.zip', 'checksums.sha256', 'README.txt', 'sbom.json', 'security.json') if name in files]
    if extra:
        rows += f'<li>{t(T["source"])}: ' + ', '.join(f'<a href="{release["download_prefix"]}{name}">{name}</a>' for name in extra) + '</li>'
    return f'<details><summary>{t(T["older"])}</summary><p>{t(T["older_note"])}</p><ul>{rows}</ul></details>'


def apk_button(app, lang):
    apk = app.get('apk')
    if not apk:
        return ''
    t = pick(lang)
    return f' <a class="app-project-link" download href="{apk_url(app)}">{t(T["apk"])} ({size(apk["bytes"], lang)})</a>'


def apk_url(app):
    return f'/downloads/apps/{app["id"]}/{app["apk"]["version"]}/{app["apk"]["file"]}'


def apk_guide(app, lang):
    apk = app.get('apk')
    if not apk:
        return ''
    t = pick(lang)
    notes = ([T['apk_trial']] if app.get('release') else []) + [T['apk_updates']]
    return f'''<section class="apps-guide"><h2>{t(T['apk'])}</h2><p>{t(T['apk_needs']).format(apk['min_android'])} · {apk['version']}</p>
<ol>{''.join(f'<li>{E(t(step))}</li>' for step in T['apk_steps'])}</ol>{''.join(f'<p>{E(t(note))}</p>' for note in notes)}
<details><summary>{t(T['apk_check'])}</summary><p>SHA-256: <code class="release-hash">{apk['sha256']}</code></p>
<p>{t(T['apk_certificate'])}: <code class="release-hash">{apk['certificate']}</code></p></details></section>'''


def detail(lang, app):
    t = pick(lang)
    words = APPS[app['id']]
    summary = t(words['summary'])
    trail, trail_data = crumbs(lang, app['name'])
    pictures = ''.join(f'<img src="/app-pictures/{app["id"]}-{lang}-{n}.webp" alt="{E(text[LANGS.index(lang)])}" width="{app["pictures"]["width"]}" height="{app["pictures"]["height"]}" loading="lazy">'
                       for n, text in enumerate(app['pictures']['alt'], 1)) if app.get('pictures') else ''
    main = f'''{trail}<section class="apps-hero app-product-hero">{icon(app)}<div><h1>{E(app['name'])}</h1><p>{E(summary)}</p>
<p class="app-actions"><a class="app-open" href="{open_link(app, lang)}">{t(T['open'])}</a>{apk_button(app, lang)}</p></div></section>
{f'<div class="app-pictures">{pictures}</div>' if pictures else ''}
<section class="apps-guide"><h2>{t(T['inside'])}</h2><ul>{''.join(f'<li>{E(t(item))}</li>' for item in words['inside'])}</ul></section>
{apk_guide(app, lang)}
<section class="apps-guide"><h2>{t(T['web_install'] if app.get('apk') else T['install'])}</h2><p>{t(T['install_intro'])}</p><dl>{''.join(f'<dt>{t(T[k])}</dt><dd>{t(T[k + "_how"])}</dd>' for k in ('android', 'computer', 'apple'))}</dl></section>
<section class="apps-guide"><h2>{t(T['limits'])}</h2><ul>{''.join(f'<li>{E(t(item))}</li>' for item in (*words['limits'], *(words.get('apk_limits', ()) if app.get('apk') else ()), T['stay']))}</ul>
<p>{t(T['privacy_note'])} <a href="/{lang}/apps/privacy/">{t(T['policy_link'])}</a></p>{older(app, lang)}</section>'''
    return page(lang, app['id'] + '/', app['name'], summary, main, {'@type': 'WebPage', 'breadcrumb': trail_data, 'about': {
        '@type': 'WebApplication', 'name': app['name'], 'description': summary, 'url': BASE + app['web']['path'], 'applicationCategory': words['category'],
        'operatingSystem': 'Any', 'browserRequirements': 'JavaScript', 'softwareVersion': app['web']['version'], 'inLanguage': list(LANGS), 'isAccessibleForFree': True}})


def learning(lang, story_app):
    t = pick(lang)
    name = t(LEARNING['title'])
    trail, trail_data = crumbs(lang, name)
    main = f'''{trail}<section class="apps-hero"><h1>{t(LEARNING['heading'])}</h1><p>{t(LEARNING['text'])}</p>
<p class="app-actions"><a class="app-open" href="{open_link(story_app, lang)}">{t(T['open'])}</a> <a class="app-project-link" href="/{lang}/apps/carboevera/">{t(T['details'])}</a></p></section>'''
    return page(lang, 'learning/', name, t(LEARNING['text']), main, {'@type': 'WebPage', 'breadcrumb': trail_data})


def privacy(lang):
    t = pick(lang)
    title = t(PRIVACY['title'])
    trail, trail_data = crumbs(lang, title)
    sections = ''.join(f'<section class="apps-guide"><h2>{t(head)}</h2><p>{t(text)}</p></section>' for head, text in PRIVACY['sections'])
    main = f'{trail}<section class="apps-hero"><h1>{title}</h1><p>{t(PRIVACY["intro"])}</p></section>{sections}<p class="apps-context">{t(PRIVACY["date"])}</p>'
    return page(lang, 'privacy/', title, t(PRIVACY['intro']), main, {'@type': 'WebPage', 'breadcrumb': trail_data})
