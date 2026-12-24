"""Build the app directory and add navigation without replacing existing pages.

Standalone public copy lives at tools/apply_apps.py. Release exports use an exact
artifact allowlist and verified hashes; no private directory is copied.
"""
from pathlib import Path
import argparse
import json
import re
import shutil
import hashlib

import app_pages

COPY = {lang: {'title': app_pages.pick(lang)(app_pages.T['title'])} for lang in ('fr', 'en', 'vi')}

def load_catalog(path):
    catalog = json.loads(Path(path).read_text(encoding='utf-8'))
    assert catalog['schema_version'] == 1
    seen = set()
    for app in catalog['apps']:
        assert re.fullmatch(r'[a-z][a-z0-9-]*', app['id']) and app['id'] not in seen
        seen.add(app['id'])
        assert app['id'] in app_pages.APPS, 'No page text for ' + app['id']
        assert app['web']['path'] == f"/app/{app['id']}/" and re.fullmatch(r'\d+\.\d+\.\d+', app['web']['version'])
        if app.get('release'):
            assert app['id'] in ('everaoffice','carboevera')
            (validate_release if app['id']=='everaoffice' else validate_carbo_release)(app['release'])
        if app.get('apk'):
            validate_apk(app['id'], app['apk'])
        assert not app.get('downloads') and not app.get('releases'), 'Unverified release links'
        assert app['name']
    return catalog

# The owner's signing certificates. They never change: Android refuses an update signed with another key.
CERTIFICATES = {
    'carboevera': 'a455b2bc5e4ed54e8fab15cc961efdd04c7e6b2f2c82897e80fb16c260be22d6',
    'games': '9200412acfd8b68fd66186084c242c35af877f3ffe22d5f379735865e627518c',
    'everaoffice': '31e11d95e94a7dae232d686e9db1d7ff6c903816c0b5f6763c034715a83b3701',
}


def validate_apk(app_id, apk):
    assert re.fullmatch(r'\d+\.\d+\.\d+', apk['version']) and apk['file'] == f"{app_id}-{apk['version']}.apk"
    assert re.fullmatch('[0-9a-f]{64}', apk['sha256']) and 0 < apk['bytes'] < 200_000_000 and 0 < apk['parts'] < 100
    assert apk['certificate'] == CERTIFICATES[app_id], 'Signed with another key: ' + app_id
    assert re.fullmatch(r'\d+(\.\d+)?', apk['min_android'])


def join_apk(root, app):
    """An APK is kept in parts, because GitHub limits the size of one file."""
    apk = app['apk']
    folder = Path(root)/'publishing/apps'/app['id']/apk['version']
    data = b''.join((folder/f"{apk['file']}.part{i:02d}").read_bytes() for i in range(apk['parts']))
    assert len(data) == apk['bytes'] and hashlib.sha256(data).hexdigest() == apk['sha256'], 'Damaged file: ' + apk['file']
    return data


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
    return (prefix+'<main id="main" class="apps-main"><div class="wrap">'+article+'</div></main>'+tail)

def integrate(root, out, catalog_path=None, css_path=None):
    root, out = Path(root), Path(out)
    catalog = load_catalog(catalog_path or root/'apps/web/app-catalog.json')
    for app in catalog['apps']:
        if app.get('apk'):
            target = out/app_pages.apk_url(app).lstrip('/')
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(join_apk(root, app))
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
        pages = {'': app_pages.directory(lang, catalog['apps']), 'privacy/': app_pages.privacy(lang),
                 'learning/': app_pages.learning(lang, catalog['apps'][0])}
        pages.update({app['id']+'/': app_pages.detail(lang, app) for app in catalog['apps']})
        for suffix, page in pages.items():
            target = out/lang/'apps'/suffix/'index.html'
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(shared_app_layout(page, shell, lang, suffix), encoding='utf-8')
    if (root/'publishing/app-pictures').is_dir():
        shutil.copytree(root/'publishing/app-pictures', out/'app-pictures', dirs_exist_ok=True)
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



