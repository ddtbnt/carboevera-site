"""Build a truthful app directory and add navigation without replacing existing pages.

Standalone public copy lives at tools/apply_apps.py. Release exports use an exact
artifact allowlist and verified hashes; no private directory is copied.
"""
from pathlib import Path
from html import escape as E
import argparse
import json
import re
import shutil
import hashlib
from xml.etree import ElementTree as ET

COPY = {
    'fr': {
        'title': 'Applications', 'home': 'Accueil', 'eyebrow': 'APPLICATIONS CARBOEVERA',
        'heading': 'Des applications utiles, faciles à trouver.',
        'intro': 'Découvrez les applications indépendantes de CarboEvera. Consultez leur état de développement et les plateformes prévues avant de télécharger.',
        'status': 'En développement', 'details': 'Découvrir le projet',
        'availability': 'Aucun téléchargement disponible pour le moment',
        'note': 'EveraOffice est une application distincte. Les récits, les jeux et le Wiki restent sur CarboEvera.',
        'platforms': 'Plateformes prévues', 'priority': 'Windows en premier · Android ensuite',
        'gate': 'Les plateformes prévues ne constituent pas une garantie de disponibilité ou de compatibilité des documents. Aucun programme d’installation n’est publié ici.',
        'guide': 'Lorsqu’une version sera disponible',
        'steps': ['Choisissez la version adaptée à votre système d’exploitation.', 'Consultez la version, la configuration requise et les limitations connues.', 'Téléchargez le fichier depuis le lien officiel et vérifiez sa somme de contrôle SHA-256.'],
        'guide_note': 'Les liens apparaîtront après les vérifications de compilation, de sécurité et de licences. L’état de la signature et les notes de version accompagneront chaque téléchargement.',
        'principles': 'Les engagements d’EveraOffice',
        'values': ['Fonctionnalités essentielles gratuites', 'Sans publicité ni compte obligatoire', 'Documents traités sur votre appareil, sans transfert obligatoire'],
        'footer': 'Les applications sont publiées indépendamment de la bibliothèque de récits CarboEvera.',
    },
    'en': {
        'title': 'Apps', 'home': 'Home', 'eyebrow': 'CARBOEVERA APPS',
        'heading': 'Useful apps. A clear place to find them.',
        'intro': 'Discover standalone apps from CarboEvera. Check release status and supported platforms here before downloading.',
        'status': 'In development', 'details': 'Project details',
        'availability': 'Not available to download yet',
        'note': 'EveraOffice is a separate app. Reading stories, playing games and exploring the Wiki stay on CarboEvera.',
        'platforms': 'Planned platforms', 'priority': 'Windows first · Android next',
        'gate': 'Platform plans are not a claim of availability or verified document compatibility. No installer has been published here.',
        'guide': 'When a release is ready',
        'steps': ['Choose a release for your operating system.', 'Review its version, system requirements and known limitations.', 'Download the installer from the published release link and check its SHA-256 checksum.'],
        'guide_note': 'Release links will appear only after the corresponding build, security and licensing checks. Signing status and release notes will be shown with each download.',
        'principles': 'The EveraOffice commitment',
        'values': ['Free core functionality', 'No advertisements or mandatory account', 'Local document workflows without required uploads'],
        'footer': 'App releases are independent of the CarboEvera story library.',
    },
    'vi': {
        'title': 'Ứng dụng', 'home': 'Trang chủ', 'eyebrow': 'ỨNG DỤNG CARBOEVERA',
        'heading': 'Ứng dụng hữu ích. Dễ tìm, rõ thông tin.',
        'intro': 'Khám phá các ứng dụng độc lập của CarboEvera. Xem trạng thái phát hành và nền tảng hỗ trợ trước khi tải.',
        'status': 'Đang phát triển', 'details': 'Thông tin dự án',
        'availability': 'Chưa có bản tải xuống',
        'note': 'EveraOffice là ứng dụng riêng. Đọc truyện, chơi trò chơi và khám phá Wiki vẫn ở CarboEvera.',
        'platforms': 'Nền tảng dự kiến', 'priority': 'Windows trước · Android tiếp theo',
        'gate': 'Kế hoạch nền tảng không có nghĩa là đã phát hành hoặc đã kiểm chứng khả năng tương thích tài liệu. Chưa có bộ cài được công bố tại đây.',
        'guide': 'Khi có bản phát hành',
        'steps': ['Chọn bản phát hành cho hệ điều hành của bạn.', 'Xem phiên bản, yêu cầu hệ thống và các giới hạn đã biết.', 'Tải bộ cài từ liên kết phát hành và đối chiếu mã kiểm tra SHA-256.'],
        'guide_note': 'Liên kết tải chỉ xuất hiện sau các kiểm tra build, bảo mật và giấy phép tương ứng. Trạng thái ký số và ghi chú phát hành sẽ được hiển thị cùng mỗi bản tải.',
        'principles': 'Cam kết của EveraOffice',
        'values': ['Chức năng cốt lõi miễn phí', 'Không quảng cáo, không bắt buộc tài khoản', 'Làm việc với tài liệu trên thiết bị, không bắt buộc tải lên mạng'],
        'footer': 'Ứng dụng được phát hành độc lập với thư viện truyện CarboEvera.',
    },
}

def load_catalog(path):
    catalog = json.loads(Path(path).read_text(encoding='utf-8'))
    assert catalog['schema_version'] == 1
    seen = set()
    for app in catalog['apps']:
        assert re.fullmatch(r'[a-z][a-z0-9-]*', app['id']) and app['id'] not in seen
        seen.add(app['id'])
        assert app['status'] in ('development', 'public-alpha'), 'Unverified release status'
        if app['status']=='public-alpha':
            assert app['id'] in ('everaoffice','carboevera')
            (validate_release if app['id']=='everaoffice' else validate_carbo_release)(app['release'])
        else:assert not app.get('release'), 'Development app cannot offer a release'
        assert not app.get('downloads') and not app.get('releases'), 'Unverified release links'
        assert app['name'] and all(app.get('summary_'+lang) for lang in COPY)
        assert isinstance(app['platforms'], list) and all(isinstance(p, str) for p in app['platforms'])
    return catalog

RELEASE_NAMES = {'everaoffice-windows-x64.zip','everaoffice-android-arm64.apk','source.zip','third-party-notices.zip','third-party-sources.zip','sbom.json','security.json','license.txt','README.txt','ribbon.png','checksums.sha256'}

def validate_release(release, folder=None):
    assert release['version']=='0.1.0-alpha.1' and release['channel']=='public-alpha'
    assert release['owner_authorized'] is True and release['project_license']=='MIT'
    assert release['download_prefix']=='/downloads/apps/everaoffice/0.1.0-alpha.1/'
    assert release['windows']=={'file':'everaoffice-windows-x64.zip','signing':'unsigned','arch':'x64','mode':'text-edit'}
    assert release['android']=={'file':'everaoffice-android-arm64.apk','signing':'debug','arch':'arm64-v8a','min_api':29,'target_api':36,'mode':'read-only','physical_device_tested':False}
    assert len(release['files'])==len(RELEASE_NAMES)
    assert {f['name'] for f in release['files']}==RELEASE_NAMES
    for item in release['files']:
        assert re.fullmatch('[0-9a-f]{64}',item['sha256']) and 0 < item['bytes'] < 100_000_000
        if folder is not None:
            path=Path(folder)/item['name']
            assert path.is_file() and not path.is_symlink(), 'Missing or unsafe release file: '+item['name']
            data=path.read_bytes()
            assert len(data)==item['bytes'] and hashlib.sha256(data).hexdigest()==item['sha256'], 'Release integrity failure: '+item['name']


def validate_carbo_release(release, folder=None):
    assert release['version']=='0.1.0' and release['channel']=='public-alpha'
    assert release['owner_authorized'] is True
    assert release['download_prefix']=='/downloads/apps/carboevera/0.1.0/'
    assert release['android']=={'file':'carboevera-android.apk','arch':'universal','physical_device_tested':False}
    assert len(release['files'])==1 and release['files'][0]['name']=='carboevera-android.apk'
    item=release['files'][0]
    assert re.fullmatch('[0-9a-f]{64}',item['sha256']) and 0 < item['bytes'] < 100_000_000
    assert release.get('parts')==[f'carboevera-android.apk.part{i:02d}' for i in range(4)]
    if folder is not None:
        path=Path(folder)/item['name']
        if path.is_file() and not path.is_symlink():
            data=path.read_bytes()
        else:  # source tree stores 4 parts (GitHub API blob size limit); join in memory
            data=b''.join((Path(folder)/part).read_bytes() for part in release['parts'])
        assert len(data)==item['bytes'] and hashlib.sha256(data).hexdigest()==item['sha256'], 'Release integrity failure: '+item['name']

def games_root(lang):
    # English games live at the unprefixed address.
    return '/adventure/games' if lang == 'en' else f'/{lang}/adventure/games'


def carbo_copy(lang):
    return {
      'vi':('Alpha · Android','Tải APK Android miễn phí','Android · APK','Nền tảng','Bản Android đầu tiên 0.1.0 (14/12/2026): đọc và nghe truyện Carbo, chơi Stardust Flap và Primeval Drop. Chương mới tự cập nhật, không cần cập nhật app.','Tải APK cho Android','Android có thể hỏi cho phép cài đặt từ trình duyệt — đây là bản cài trực tiếp từ CarboEvera, chưa có trên Google Play.','Cam kết của CarboEvera',['Đọc và nghe miễn phí','Không quảng cáo, không bắt buộc tài khoản','Chương mới tự cập nhật qua mạng'],'Cài đặt và kiểm chứng'),
      'en':('Alpha · Android','Free Android APK download','Android · APK','Platform','First Android release 0.1.0 (2026-12-14): read and listen to Carbo\'s story, play Stardust Flap and Primeval Drop. New chapters arrive automatically, no app update needed.','Download the Android APK','Android may ask you to allow installs from your browser — this is a direct install from CarboEvera, not yet on Google Play.','The CarboEvera commitment',['Free reading and listening','No advertisements or mandatory account','New chapters update automatically online'],'Installation and verification'),
      'fr':('Alpha · Android','Téléchargement APK Android gratuit','Android · APK','Plateforme','Première version Android 0.1.0 (14/12/2026) : lisez et écoutez l\'histoire de Carbo, jouez à Stardust Flap et Primeval Drop. Nouveaux chapitres automatiques, sans mise à jour de l\'application.','Télécharger l\'APK Android','Android peut demander d\'autoriser l\'installation depuis le navigateur — installation directe depuis CarboEvera, pas encore sur Google Play.','Les engagements de CarboEvera',['Lecture et écoute gratuites','Sans publicité ni compte obligatoire','Nouveaux chapitres mis à jour automatiquement en ligne'],'Installation et vérification'),
    }[lang]

def carbo_page(lang, app, base, preview):
    r=app['release']; c=carbo_copy(lang); prefix=r['download_prefix']; f=r['files'][0]
    baseline=dict(app,status='development');baseline.pop('release')
    page=catalog_page(lang,{'apps':[baseline]},base,preview)
    content=f'''<main id="main" class="apps-main"><p class="apps-breadcrumb"><a href="/{lang}/apps/">{COPY[lang]['title']}</a> / CarboEvera</p>
<section class="apps-hero app-product-hero"><img src="/icon-512.png" alt="Carbo" style="width:160px;border-radius:36px"><div><p class="apps-eyebrow">{c[0]}</p><h1>CarboEvera</h1><p>{r['version']} · 2026-12-14 · Android</p><p>{E(c[4])}</p></div></section>
<section aria-labelledby="download-heading"><h2 id="download-heading">{c[9]}</h2><div class="platform-grid"><article class="platform-card" id="android"><span class="app-status">Alpha · {E(r['version'])}</span><h3>Android</h3><p>{E(c[6])}</p><a class="app-project-link" download href="{prefix}{f['name']}">{c[5]} ↓</a><p>{(f"{f['bytes']/1048576:.1f} MiB").replace('.',',') if lang in ('vi','fr') else f"{f['bytes']/1048576:.1f} MiB"} · {f['bytes']:,} bytes</p><details><summary>SHA-256</summary><code class="release-hash">{f['sha256']}</code></details></article></div></section>
<section class="apps-guide"><h2>{c[7]}</h2><ul>{''.join('<li>'+E(v)+'</li>' for v in c[8])}</ul><p><a class="app-project-link" href="{games_root(lang)}/stardust-flap/">Stardust Flap</a> · <a class="app-project-link" href="{games_root(lang)}/primeval-drop/">Primeval Drop</a></p></section></main>'''
    page=re.sub(r'<main\b.*?</main>',lambda _:content,page,count=1,flags=re.S)
    page=page.replace(f'<title>{COPY[lang]["title"]} |',f'<title>CarboEvera · {COPY[lang]["title"]} |')
    def schema(match):
        data=json.loads(match[1])
        data['about']={'@type':'SoftwareApplication','name':'CarboEvera','description':app['summary_'+lang],'applicationCategory':'EntertainmentApplication','operatingSystem':'Android','softwareVersion':r['version'],'downloadUrl':base+prefix+f['name']}
        return '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    page=re.sub(r'<script type="application/ld\+json">(.*?)</script>',schema,page,flags=re.S)
    for locale in COPY:
        page=page.replace(f'href="{base}/{locale}/apps/"',f'href="{base}/{locale}/apps/carboevera/"')
    for other in COPY:
        if other!=lang:
            page=page.replace(f'href="/{other}/apps/" lang=',f'href="/{other}/apps/carboevera/" lang=')
    return page.replace('aria-current="page"','aria-current="true"')

def release_copy(lang):
    return {
      'vi':('Alpha thử nghiệm · tải miễn phí','Chỉ hỗ trợ TXT/Markdown UTF-8, tối đa 4 MiB. Chưa hỗ trợ PDF, CSV, DOCX, XLSX hoặc PPTX. Đây chưa phải bản Office hoàn chỉnh.','Mở, sửa và lưu bản sao mới; không ghi đè tệp gốc. Windows 10/11 x64, cần WebView2 Runtime. EXE portable chưa ký số; giải nén ZIP để chạy.','Chỉ đọc. Android 10 trở lên, chip ARM64. APK ký bằng khóa debug, chưa thử trên điện thoại thật; khả năng chạy trên máy của bạn chưa được xác nhận.','Tải cho','Chưa phát hành','Mã nguồn, giấy phép và kiểm chứng','Giao diện Ribbon của bản alpha (ảnh chụp trong trình duyệt)','Kiểm thử: 9 Rust, 5 JavaScript và 6 UI trình duyệt đã qua. Kiểm thử UI dùng IPC giả lập; kiểm thử Ribbon native cuối cùng và thiết bị Android thật chưa hoàn tất.','Cài đặt và giới hạn'),
      'en':('Experimental alpha · free download','UTF-8 TXT/Markdown only, up to 4 MiB. No PDF, CSV, DOCX, XLSX or PPTX support. This is not a complete Office suite.','Open, edit and save a new copy; never overwrite the original. Windows 10/11 x64 with WebView2 Runtime required. Unsigned portable EXE; extract the ZIP to run.','Read-only. Android 10 or newer, ARM64. Debug-signed APK, not tested on a physical phone; compatibility with your device is unverified.','Download for','Not released','Source, licenses and verification','Alpha Ribbon interface (browser screenshot)','Tests: 9 Rust, 5 JavaScript and 6 browser UI checks passed. UI checks use mocked IPC; final native Ribbon acceptance and physical Android device tests remain incomplete.','Installation and limitations'),
      'fr':('Alpha expérimentale · téléchargement gratuit','TXT/Markdown UTF-8 uniquement, jusqu’à 4 Mio. Aucun support PDF, CSV, DOCX, XLSX ou PPTX. Ce n’est pas une suite Office complète.','Ouvrir, modifier et enregistrer une nouvelle copie, sans écraser l’original. Windows 10/11 x64 avec WebView2 Runtime. EXE portable non signé ; extraire le ZIP pour démarrer.','Lecture seule. Android 10 ou ultérieur, ARM64. APK signé avec une clé de débogage, non testé sur téléphone physique ; compatibilité avec votre appareil non vérifiée.','Télécharger pour','Non publié','Sources, licences et vérification','Interface Ribbon alpha (capture dans le navigateur)','Tests : 9 contrôles Rust, 5 JavaScript et 6 contrôles UI navigateur réussis. Les tests UI simulent IPC ; la validation finale du Ribbon natif et les tests Android physiques restent incomplets.','Installation et limites')
    }[lang]

def alpha_page(lang, app, base, preview):
    r=app['release']; c=release_copy(lang); prefix=r['download_prefix']
    baseline=dict(app,status='development');baseline.pop('release')
    page=app_page(lang,baseline,base,preview)
    files={f['name']:f for f in r['files']}
    cards=[]
    for key,title,note in [('windows','Windows x64',c[2]),('android','Android ARM64',c[3])]:
        f=files[r[key]['file']]
        cards.append(f'<article class="platform-card" id="{key}"><span class="app-status">Alpha · {E(r["version"])}</span><h3>{title}</h3><p>{E(note)}</p><a class="app-project-link" download href="{prefix}{f["name"]}">{c[4]} {title} ↓</a><p>{f["bytes"]/1_000_000:.2f} MB · {f["bytes"]:,} bytes</p><details><summary>SHA-256</summary><code class="release-hash">{f["sha256"]}</code></details></article>')
    for key,title in [('linux','Linux'),('macos','macOS'),('ios','iOS / iPadOS')]:
        cards.append(f'<article class="platform-card" id="{key}"><h3>{title}</h3><p>{c[5]}</p></article>')
    labels={'source.zip':'Source (MIT)','third-party-notices.zip':'Third-party notices','third-party-sources.zip':'MPL source archives','sbom.json':'Dependency inventory','security.json':'Security scan results','license.txt':'MIT license','README.txt':'README','checksums.sha256':'SHA-256 checksums'}
    links=''.join(f'<li><a href="{prefix}{name}">{label}</a></li>' for name,label in labels.items())
    content=f'''<main id="main" class="apps-main"><p class="apps-breadcrumb"><a href="/{lang}/apps/">{COPY[lang]['title']}</a> / EveraOffice</p>
<section class="apps-hero app-product-hero"><span class="app-symbol" aria-hidden="true">E</span><div><p class="apps-eyebrow">{c[0]}</p><h1>EveraOffice</h1><p>0.1.0-alpha.1 · 2026-12-11 · MIT · Việt / Français / English</p><p>{c[1]}</p></div></section>
<section aria-labelledby="download-heading"><h2 id="download-heading">{c[9]}</h2><div class="platform-grid">{''.join(cards)}</div></section>
<section class="apps-guide"><h2>{c[6]}</h2><p>{c[8]}</p><p>{E(r['quality'])}</p><ul>{links}</ul></section>
<figure><img class="ribbon-preview" src="{prefix}ribbon.png" alt="{E(c[7])}" width="1100" loading="lazy"><figcaption>{c[7]}</figcaption></figure></main>'''
    page=re.sub(r'<main\b.*?</main>',lambda _:content,page,count=1,flags=re.S)
    def schema(match):
        data=json.loads(match[1])
        data['about'].update(softwareVersion=r['version'],operatingSystem=['Windows 10/11 x64','Android 10+ ARM64'],license='https://opensource.org/license/mit',downloadUrl=[base+prefix+r[key]['file'] for key in ('windows','android')])
        return '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>',schema,page,flags=re.S)

def catalog_page(lang, catalog, base, preview):
    d = COPY[lang]
    cards = []
    for idx,app in enumerate(catalog['apps']):
        d = dict(COPY[lang])
        featured = idx==0
        download_link=''
        if app.get('release') and app['id']=='carboevera':
            c=carbo_copy(lang); f=app['release']['files'][0]
            d.update(status=c[0],availability=c[1],priority=c[2],platforms=c[3],gate=c[4],principles=c[7],values=c[8])
            size=f"{f['bytes']/1048576:.1f} MiB"; size=size.replace('.',',') if lang in ('vi','fr') else size
            download_link=f'<p><a class="app-project-link" download href="{app["release"]["download_prefix"]}{f["name"]}">{c[5]} ↓</a> · {size}</p>'
        elif app.get('release'):
            c=release_copy(lang)
            d.update(status='Alpha',availability=c[0],gate=c[1],guide_note=c[8])
        if app['id']!='everaoffice' and not app.get('release'):  # the local-documents promise is EveraOffice's own
            d.update(principles=carbo_copy(lang)[7],values=d['values'][:2])
        cards.append(f'''<article class="app-card{' app-featured' if featured else ''}" id="{E(app['id'])}">
<div class="app-card-top">{'<img src="/icon-512.png" alt="Carbo" style="width:160px;border-radius:36px">' if featured else '<span class="app-symbol" aria-hidden="true">'+E(app['name'][:1])+'</span>'}<span class="app-status">{d['status']}</span></div>
<h2>{E(app['name'])}</h2><p>{E(app['summary_'+lang])}</p>{('<p><a class="app-project-link" href="'+games_root(lang)+'/stardust-flap/">Stardust Flap</a> · <a class="app-project-link" href="'+games_root(lang)+'/primeval-drop/">Primeval Drop</a></p>') if featured else ''}
<p class="app-priority">{d['priority']}</p><h3>{d['platforms']}</h3>
<ul class="app-platforms">{''.join('<li>'+E(p)+'</li>' for p in app['platforms'])}</ul>
<p class="app-unavailable">{d['availability']}</p>{download_link}<a class="app-project-link" href="/{lang}/apps/{E(app['id'])}/">{d['details']} →</a>
<details><summary>{d['details']}</summary><p>{d['gate']}</p><h3>{d['principles']}</h3><ul>{''.join('<li>'+v+'</li>' for v in d['values'])}</ul></details></article>''')
    canonical = base + '/' + lang + '/apps/'
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{E(base)}/{l}/apps/">' for l in COPY)
    languages = ''.join(f'<a href="/{l}/apps/" lang="{l}" hreflang="{l}">{name}</a>' for l,name in [('en','English'),('vi','Tiếng Việt'),('fr','Français')] if l != lang)
    structured = {'@context':'https://schema.org','@type':'CollectionPage','name':d['title']+' | CarboEvera','description':d['intro'],'url':canonical,'inLanguage':lang,'mainEntity':{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i,'name':app['name'],'url':base+'/'+lang+'/apps/'+app['id']+'/'} for i,app in enumerate(catalog['apps'],1)]}}
    schema = '' if preview else '<script type="application/ld+json">'+json.dumps(structured,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{d['title']} | CarboEvera</title><meta name="description" content="{E(d['intro'])}"><meta name="robots" content="noindex,nofollow">
<link rel="canonical" href="{E(canonical)}">{alts}<link rel="alternate" hreflang="x-default" href="{E(base)}/en/apps/">
<meta property="og:title" content="{d['title']} | CarboEvera"><meta property="og:description" content="{E(d['intro'])}">
<link rel="stylesheet" href="/app-directory.css">{schema}</head><body>
<a class="apps-skip" href="#main">{d['title']}</a><header class="apps-header"><a class="apps-brand" href="/{lang}/">Carbo<span>Evera</span></a><nav aria-label="{'Navigation principale' if lang=='fr' else 'Main' if lang=='en' else 'Điều hướng chính'}"><a href="/{lang}/">{d['home']}</a><a data-ce-apps-nav href="/{lang}/apps/" aria-current="page">{d['title']}</a>{languages}</nav></header>
<main id="main" class="apps-main"><section class="apps-hero"><p class="apps-eyebrow">{d['eyebrow']}</p><h1>{d['heading']}</h1><p>{d['intro']}</p></section>
<div class="app-grid">{''.join(cards)}</div><p class="apps-context">{d['note']}</p>
<section class="apps-guide"><h2>{d['guide']}</h2><ol>{''.join('<li>'+step+'</li>' for step in d['steps'])}</ol><p>{d['guide_note']}</p></section></main>
<footer class="apps-footer">CarboEvera · {d['footer']}</footer></body></html>'''

def app_page(lang, app, base, preview):
    if app.get('release') and app['id']=='carboevera':return carbo_page(lang,app,base,preview)
    if app.get('release'):return alpha_page(lang,app,base,preview)
    d = COPY[lang]
    vi = lang == 'vi'
    platforms = [
        ('windows', 'Windows', 'Windows PC · x64', d['status'], 'Ưu tiên phát hành đầu tiên.' if vi else 'First release priority.'),
        ('android', 'Android', 'Android · ARM64', 'Dự kiến' if vi else 'Planned', 'Ưu tiên sau Windows.' if vi else 'Next priority after Windows.'),
        ('linux', 'Linux', 'Linux · x64', 'Dự kiến' if vi else 'Planned', 'Gói cài và bản phân phối hỗ trợ sẽ được xác nhận khi phát hành.' if vi else 'Packages and supported distributions will be confirmed at release.'),
        ('macos', 'macOS', 'Apple silicon / Intel', 'Dự kiến' if vi else 'Planned', 'Từng kiến trúc cần có bản build và kiểm thử tương ứng.' if vi else 'Each architecture needs its own verified build.'),
        ('ios', 'iOS / iPadOS', 'iPhone / iPad', 'Dự kiến' if vi else 'Planned', 'Kênh cài đặt sẽ được công bố sau khi đáp ứng yêu cầu phát hành của Apple.' if vi else 'Installation channels will be announced after Apple distribution requirements are met.'),
    ]
    choose = 'Chọn nền tảng của bạn' if vi else 'Choose your platform'
    description = 'Một ứng dụng, bộ cài phù hợp với từng thiết bị. Chỉ những bản đã kiểm thử và phát hành mới có liên kết tải.' if vi else 'One app, packaged for your device. Download links appear only for tested, published releases.'
    cards = ''.join(f'''<article class="platform-card" id="{key}"><div class="platform-top"><span class="platform-icon" aria-hidden="true">{title[:1]}</span><span class="app-status">{status}</span></div><h3>{title}</h3><p class="platform-arch">{arch}</p><p>{note}</p><p class="platform-pending">{d['availability']}</p></article>''' for key,title,arch,status,note in platforms)
    content = f'''<main id="main" class="apps-main"><p class="apps-breadcrumb"><a href="/{lang}/apps/">{d['title']}</a> / {E(app['name'])}</p><section class="apps-hero app-product-hero"><span class="app-symbol" aria-hidden="true">E</span><div><p class="apps-eyebrow">CARBOEVERA APPS</p><h1>{E(app['name'])}</h1><p>{E(app['summary_'+lang])}</p></div></section>
<section aria-labelledby="platform-heading"><h2 id="platform-heading">{choose}</h2><p class="platform-intro">{description}</p><nav class="platform-jumps" aria-label="{choose}">{''.join(f'<a href="#{p[0]}">{p[1]}</a>' for p in platforms)}</nav><div class="platform-grid">{cards}</div></section>
<section class="apps-guide"><h2>{'Vì sao có nhiều bộ cài?' if vi else 'Why separate downloads?'}</h2><p>{'Mỗi hệ điều hành có cách chạy ứng dụng, quyền truy cập tệp và định dạng cài đặt khác nhau. Máy dùng chip Intel/AMD và ARM cũng có thể cần bản build khác nhau. Bạn chỉ cần tải bản dành cho thiết bị của mình.' if vi else 'Operating systems use different app formats, file permissions and installation methods. Intel/AMD and ARM devices may also need different builds. You only need the download for your own device.'}</p><p>{d['gate']}</p><h3>{d['guide']}</h3><p>{d['guide_note']}</p></section></main>'''
    page = catalog_page(lang, {'apps': [app]}, base, preview)
    page = re.sub(r'<main\b.*?</main>', lambda _: content, page, count=1, flags=re.S)
    page = page.replace(f'<title>{d["title"]} |', f'<title>{E(app["name"])} · {d["title"]} |')
    page = page.replace(E(d['intro']), E(app['summary_'+lang]))
    page = page.replace('content="'+d['title']+' | CarboEvera"', 'content="'+E(app['name'])+' | CarboEvera"')
    structured = {'@context':'https://schema.org','@type':'WebPage','name':app['name'],'url':base+'/'+lang+'/apps/'+app['id']+'/','description':app['summary_'+lang],'inLanguage':lang,'about':{'@type':'SoftwareApplication','name':app['name'],'description':app['summary_'+lang],'applicationCategory':'BusinessApplication'},'breadcrumb':{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':d['title'],'item':base+'/'+lang+'/apps/'},{'@type':'ListItem','position':2,'name':app['name'],'item':base+'/'+lang+'/apps/'+app['id']+'/'}]}}
    page = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda _: '<script type="application/ld+json">'+json.dumps(structured,ensure_ascii=False).replace('<','\\u003c')+'</script>', page, flags=re.S)
    for locale in COPY:
        page = page.replace(f'href="{base}/{locale}/apps/"', f'href="{base}/{locale}/apps/{app["id"]}/"')
    for other in COPY:
        if other != lang:
            page = page.replace(f'href="/{other}/apps/" lang=', f'href="/{other}/apps/{app["id"]}/" lang=')
    language_note = {'en':'Planned app interface languages: English, Vietnamese and French. Availability will be confirmed per release.', 'vi':'Ngôn ngữ giao diện ứng dụng dự kiến: tiếng Việt, tiếng Pháp và tiếng Anh. Mỗi bản phát hành sẽ xác nhận các ngôn ngữ thực tế.', 'fr':'Langues prévues pour l’interface : français, vietnamien et anglais. Leur disponibilité sera confirmée pour chaque version.'}[lang]
    page = page.replace('</main>', '<p class="apps-context">'+language_note+'</p></main>')
    if lang == 'fr':
        translations = {
            'First release priority.':'Première priorité de publication.', 'Planned':'Prévu',
            'Next priority after Windows.':'Priorité suivante, après Windows.',
            'Packages and supported distributions will be confirmed at release.':'Les formats de paquets et les distributions compatibles seront précisés à la publication.',
            'Each architecture needs its own verified build.':'Chaque architecture nécessite une version compilée et vérifiée.',
            'Installation channels will be announced after Apple distribution requirements are met.':'Les modes d’installation seront annoncés après validation des exigences de distribution d’Apple.',
            'Choose your platform':'Choisissez votre plateforme',
            'One app, packaged for your device. Download links appear only for tested, published releases.':'Une application, un format adapté à votre appareil. Les liens sont réservés aux versions testées et publiées.',
            'Why separate downloads?':'Pourquoi des téléchargements distincts ?',
            'Operating systems use different app formats, file permissions and installation methods. Intel/AMD and ARM devices may also need different builds. You only need the download for your own device.':'Chaque système utilise ses propres formats, autorisations et méthodes d’installation. Les appareils Intel/AMD et ARM peuvent aussi nécessiter des versions différentes. Choisissez simplement celle de votre appareil.',
        }
        for original, translated in translations.items():
            page = page.replace(original, translated)
    return page.replace('aria-current="page"', 'aria-current="true"')

# Canonical site header (Tho, 2026-12-15): every page, every section, same
# main menu in the same order: Library, Read, Learn, Play & Discover, Apps,
# Encyclopedia, Observatory, Theme, Language. This is the final navigation
# step in the Pages workflow, so it also fixes Wiki/Observatory pages that
# earlier steps skip, and pages copied last from publishing/.
ENCYCLOPEDIA_LABEL = {'en':'Encyclopedia','vi':'Bách khoa tri thức','fr':'Encyclopédie'}
OBSERVATORY_LABEL = {'en':'Observatory','vi':'Tản mạn','fr':'Observatoire'}

FEEDBACK_LABEL = {
    'en': 'Reader feedback', 'vi': 'Góp ý độc giả',
    'fr': 'Avis des lecteurs', 'ja': '読者のフィードバック',
    'zh-Hans': '读者反馈',
}
ABOUT_LABEL = {
    'en': 'About &amp; privacy', 'vi': 'Giới thiệu &amp; riêng tư',
    'fr': 'À propos et confidentialité', 'ja': 'このサイトについて',
    'zh-Hans': '关于与隐私',
}

def add_navigation(text, lang):
    target_lang = lang if lang in COPY else 'en'
    label = COPY[target_lang]['title']
    href = f'/{target_lang}/apps/'
    about_pattern = re.compile(
        rf'<a\b(?=[^>]*\bhref=["\']/{re.escape(lang)}/about/["\'])(?![^>]*\bdata-ce-lang\b)[^>]*>.*?</a>',
        re.S | re.I,
    )
    app_page_active = '<main id="main" class="apps-main">' in text
    active = ' aria-current="true"' if app_page_active else ''
    removed_about = False
    removed_feedback = False
    feedback_pattern = re.compile(
        rf'<a\b(?=[^>]*\bclass=["\'][^"\']*\bdesk\b)(?=[^>]*\bhref=["\']/{re.escape(lang)}/feedback/["\'])[^>]*>.*?</a>',
        re.S | re.I,
    )

    def strip_about(section):
        nonlocal removed_about
        result, count = about_pattern.subn('', section)
        removed_about |= bool(count)
        return result

    def header(match):
        nonlocal removed_feedback
        content = match.group()
        if 'class="apps-header"' in content or '</nav>' not in content:
            return content
        content = strip_about(content)
        link = f'<a class="desk ce-apps-nav" data-ce-apps-nav href="{href}"{active}>{label}</a>'
        # Apps takes the Feedback slot in the header; Feedback lives in the footer.
        content, count = feedback_pattern.subn(link, content, count=1)
        removed_feedback |= bool(count)
        if count:
            seen = [False]
            def dedupe(m):
                if m.group() == link and not seen[0]:
                    seen[0] = True
                    return m.group()
                return ''
            content = re.sub(r'<a\b[^>]*\bdata-ce-apps-nav\b[^>]*>.*?</a>', dedupe, content, flags=re.S)
        else:
            content, kept = re.subn(r'<a\b[^>]*\bdata-ce-apps-nav\b[^>]*>.*?</a>', link, content, count=1, flags=re.S)
            if not kept:
                if '<span class="theme-wrap">' in content:
                    content = content.replace('<span class="theme-wrap">', link+'<span class="theme-wrap">', 1)
                else:
                    content = content.replace('</nav>', link+'</nav>', 1)
        if lang in ENCYCLOPEDIA_LABEL:
            # Canonical Encyclopedia + Observatory right after Apps, on every
            # page including Wiki/Observatory themselves; drop any earlier
            # injected copies first so order and labels never drift.
            for section in ('wiki', 'observatory'):
                content = re.sub(
                    rf'<a\b(?=[^>]*\bclass=["\'][^"\']*\bdesk\b)(?=[^>]*\bhref=["\']/{lang}/{section}/["\'])[^>]*>.*?</a>',
                    '', content, flags=re.S | re.I)
            pair = (f'<a data-knowledge-review class="desk" href="/{lang}/wiki/">{ENCYCLOPEDIA_LABEL[lang]}</a>'
                    f'<a class="desk" href="/{lang}/observatory/">{OBSERVATORY_LABEL[lang]}</a>')
            content = content.replace(link, link+pair, 1)
        # Active state from the canonical URL section.
        canon = re.search(r'rel="canonical" href="https://carboevera\.com(/[^"]*)"', text)
        section = ''
        if canon:
            parts = [x for x in canon.group(1).split('/') if x]
            if len(parts) > 1:
                section = parts[1]
        targets = {'read': f'/{lang}/read/', 'learn': f'/{lang}/learn/',
                   'apps': href, 'wiki': f'/{lang}/wiki/',
                   'observatory': f'/{lang}/observatory/'}
        if section == 'adventure':
            targets = {'adventure': '/adventure/' if lang == 'en' else f'/{lang}/adventure/'}
        want = targets.get(section)
        if want:
            def mark(m):
                tag = m.group()
                tag = re.sub(r'\saria-current="[^"]*"', '', tag)
                if f'href="{want}"' in tag and 'data-ce-lang' not in tag:
                    tag = tag.replace('>', ' aria-current="page">', 1)
                return tag
            content = re.sub(r'<a\b[^>]*\bclass="[^"]*\bdesk\b[^"]*"[^>]*>', mark, content)
        return content

    def drawer(match):
        content = strip_about(match.group())
        trio = f'<a data-ce-apps-drawer href="{href}"{active}>{label}</a>'
        if lang in ENCYCLOPEDIA_LABEL:
            trio += (f'<a href="/{lang}/wiki/">{ENCYCLOPEDIA_LABEL[lang]}</a>'
                     f'<a href="/{lang}/observatory/">{OBSERVATORY_LABEL[lang]}</a>')
            for section in ('wiki', 'observatory'):
                content = re.sub(rf'<a\b(?=[^>]*\bhref=["\']/{lang}/{section}/["\'])[^>]*>.*?</a>',
                                 '', content, flags=re.S | re.I)
        content = re.sub(r'<a\b[^>]*\bdata-ce-apps-drawer\b[^>]*>.*?</a>', '', content, flags=re.S)
        return content.replace('</h3>', '</h3>'+trio, 1)

    text = re.sub(r'<header\b[^>]*>.*?</header>', header, text, count=1, flags=re.S)
    text = re.sub(r'<aside\b[^>]*\bid="drawer"[^>]*>.*?</aside>', drawer, text, count=1, flags=re.S)
    if removed_about or removed_feedback:
        about = f'<a href="/{lang}/about/">{ABOUT_LABEL[lang]}</a>'
        feedback = f'<a href="/{lang}/feedback/">{FEEDBACK_LABEL.get(lang, FEEDBACK_LABEL["en"])}</a>'
        def footer(match):
            f = match.group()
            extra = ''
            if removed_about and not about_pattern.search(f):
                extra += about
            if removed_feedback and f'href="/{lang}/feedback/"' not in f:
                extra += (' · ' if extra else '') + feedback
            if not extra:
                return f
            return f.replace('</footer>', f'<div class="wrap">{extra}</div></footer>', 1)
        if re.search(r'<footer\b', text):
            text = re.sub(r'<footer\b[^>]*>.*?</footer>', footer, text, count=1, flags=re.S)
        else:
            extra = about if removed_about else ''
            if removed_feedback:
                extra += (' · ' if extra else '') + feedback
            text = text.replace('</body>', f'<footer class="site"><div class="wrap foot">{extra}</div></footer></body>', 1)
    return text

def shared_app_layout(page, shell, lang, suffix=''):
    """Reuse the locale's deployed site shell; keep Apps content and SEO."""
    app_head = page.split('<head>',1)[1].split('</head>',1)[0]
    metadata = re.findall(r'<title>.*?</title>|<meta (?:name="(?:description|robots)"|property="og:[^"]+")[^>]*>|<link rel="(?:canonical|alternate)"[^>]*>|<script type="application/ld\+json">.*?</script>', app_head, re.S)
    article = re.search(r'<main\b[^>]*>(.*?)</main>', page, re.S)[1]
    prefix, _, into_main = shell.partition('<main id="main">')
    assert into_main and '</main>' in into_main, f'{lang}: Can’t find main content in the shared site shell'
    tail = into_main.split('</main>',1)[1]
    pattern = r'<title>.*?</title>|<meta (?:name="(?:description|robots)"|property="og:(?:title|description|url|type)")[^>]*>|<link rel="(?:canonical|alternate)"[^>]*>|<script type="application/ld\+json">.*?</script>'
    prefix = re.sub(pattern, '', prefix, flags=re.S)
    # Apps previously emitted no telemetry. Do not copy the About page's analytics.
    prefix = re.sub(r'<script\b[^>]*>.*?</script>', lambda m: '' if re.search(r'CE_ROUTE_TYPE|CEAnalytics|(?:src="/(?:ce-analytics|analytics-config)\.js")',m[0]) else m[0], prefix, flags=re.S)
    prefix = prefix.replace('</head>', '\n'.join(metadata)+'\n<link rel="stylesheet" href="/app-directory.css">\n</head>',1)
    prefix = re.sub(r'href="(/(?:en|vi|fr))/about/"(\s+data-ce-lang=)',rf'href="\1/apps/{suffix}"\2',prefix)
    return (prefix+'<main id="main" class="apps-main"><div class="wrap">'+article
            +f'<p class="apps-release-note">{E(COPY[lang]["footer"])}</p></div></main>'+tail)

def integrate(root, out, base='https://carboevera.com', preview=False, catalog_path=None, css_path=None):
    root, out = Path(root), Path(out)
    catalog = load_catalog(catalog_path or root/'apps/web/app-catalog.json')
    for app in catalog['apps']:
        if not app.get('release'):continue
        release=app['release']
        source=root/'publishing/apps'/app['id']/release['version']
        (validate_release if app['id']=='everaoffice' else validate_carbo_release)(release,source)
        target=out/release['download_prefix'].lstrip('/')
        target.mkdir(parents=True,exist_ok=True)
        assert not any(p.is_symlink() for p in [source,target,*target.parents])
        if app['id']=='carboevera':
            with open(target/release['files'][0]['name'],'wb') as fh:
                for part in release['parts']:fh.write((source/part).read_bytes())
        else:
            for item in release['files']:shutil.copyfile(source/item['name'],target/item['name'])
        (validate_release if app['id']=='everaoffice' else validate_carbo_release)(release,target)
    for lang in COPY:
        shell = (out/lang/'about/index.html').read_text(encoding='utf-8')
        page = out/lang/'apps/index.html'
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(shared_app_layout(catalog_page(lang, catalog, base, preview), shell, lang), encoding='utf-8')
        for app in catalog['apps']:
            detail = out/lang/'apps'/app['id']/'index.html'
            detail.parent.mkdir(parents=True, exist_ok=True)
            detail.write_text(shared_app_layout(app_page(lang, app, base, preview), shell, lang, app['id']+'/'), encoding='utf-8')
    if False:  # SHOW_APPS=False (Tho 2026-12-17): keep apps out of sitemap/llms until ready
        routes = [base+'/'+lang+'/apps/'+suffix for lang in COPY for suffix in ['']+[app['id']+'/' for app in catalog['apps']]]
        sitemap = out/'sitemap.xml'
        if sitemap.exists():
            tree = ET.parse(sitemap)
            ns = 'http://www.sitemaps.org/schemas/sitemap/0.9'
            existing = {node.text for node in tree.getroot().iter('{'+ns+'}loc')}
            for route in routes:
                if route not in existing:
                    ET.SubElement(ET.SubElement(tree.getroot(), '{'+ns+'}url'), '{'+ns+'}loc').text = route
            ET.register_namespace('', ns)
            tree.write(sitemap, encoding='unicode')
        llms = out/'llms.txt'
        if llms.exists():
            text = llms.read_text(encoding='utf-8')
            additions = [route for route in routes if route not in text]
            if additions:llms.write_text(text.rstrip()+'\n\n## Apps\n'+''.join('- '+route+'\n' for route in additions),encoding='utf-8')
    shutil.copyfile(css_path or root/'apps/web/app-directory.css', out/'app-directory.css')
    for lang in ('en', 'vi', 'fr', 'zh-Hans', 'ja'):
        for page in (out/lang).rglob('*.html'):
            text = page.read_text(encoding='utf-8')
            updated = add_navigation(text, lang)
            if updated != text:
                page.write_text(updated, encoding='utf-8')

if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser()
    parser.add_argument('--site', type=Path, default=root/'site')
    args = parser.parse_args()
    integrate(root, args.site, catalog_path=root/'publishing/app-catalog.json', css_path=root/'publishing/app-directory.css')
    print('Generated app directory/navigation and verified configured release artifacts')



