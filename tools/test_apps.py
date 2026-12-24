"""Public deployment checks for truthful alpha metadata, links and immutable files."""
import copy
import json
import unittest
from pathlib import Path
from html.parser import HTMLParser
try:
    from apply_apps import load_catalog, validate_release, validate_carbo_release, validate_apk, join_apk, add_navigation
except ImportError:
    from integrate_apps import load_catalog, validate_release, validate_carbo_release, validate_apk, join_apk, add_navigation

ROOT=Path(__file__).resolve().parents[1]

class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.downloads=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a' and a.get('href'):
            self.links.append(a['href'])
            if 'download' in a:self.downloads.append(a['href'])

class Apps(unittest.TestCase):
    def test_released_files_and_pages(self):
        catalog=load_catalog(ROOT/'publishing/app-catalog.json')
        for app in catalog['apps']:
            if not app.get('release'):continue
            r=app['release'];validate=(validate_release if app['id']=='everaoffice' else validate_carbo_release)
            validate(r,ROOT/'publishing/apps'/app['id']/r['version'])
            validate(r,ROOT/'site'/r['download_prefix'].lstrip('/'))
            for lang in ('en','vi','fr'):
                text=(ROOT/'site'/lang/'apps'/app['id']/'index.html').read_text(encoding='utf-8')
                p=Links();p.feed(text)
                self.assertEqual(len(p.downloads),(2 if app['id']=='everaoffice' else 1)+bool(app.get('apk')))
                self.assertIn('SHA-256',text)
                for link in p.links:
                    if link.startswith('/downloads/'):
                        self.assertTrue((ROOT/'site'/link.lstrip('/')).is_file(),link)

    def test_android_files_match_the_page_and_the_owners_key(self):
        for app in load_catalog(ROOT/'publishing/app-catalog.json')['apps']:
            apk=app.get('apk')
            if not apk:continue
            link=f"/downloads/apps/{app['id']}/{apk['version']}/{apk['file']}"
            self.assertEqual((ROOT/'site'/link.lstrip('/')).read_bytes(),join_apk(ROOT,app))
            for lang in ('en','vi','fr'):
                text=(ROOT/'site'/lang/'apps'/app['id']/'index.html').read_text(encoding='utf-8')
                p=Links();p.feed(text)
                self.assertIn(link,p.downloads);self.assertIn(apk['sha256'],text);self.assertIn(apk['certificate'],text)
            for change in ({'certificate':'0'*64},{'file':'../x.apk'},{'sha256':'x'}):
                with self.assertRaises(AssertionError):validate_apk(app['id'],{**apk,**change})

    def test_every_app_opens_and_links_to_its_privacy_policy(self):
        for app in load_catalog(ROOT/'publishing/app-catalog.json')['apps']:
            folder=ROOT/'publishing/webapps'/app['id']
            for name in ('index.html','sw.js','manifest.json','icons/icon-192.png'):
                self.assertTrue((folder/name).is_file(),f"{app['id']}: {name}")
            for lang in ('en','vi','fr'):
                pages=[ROOT/'site'/lang/'apps'/suffix/'index.html' for suffix in ('',app['id'])]
                for page in pages:
                    p=Links();text=page.read_text(encoding='utf-8');p.feed(text)
                    self.assertIn(f"{app['web']['path']}?lang={lang}",p.links)
                    self.assertIn(f'/{lang}/apps/privacy/',p.links)
                    # No Apple download is offered before there is an App Store edition.
                    self.assertNotIn('apps.apple.com',text)
                self.assertTrue((ROOT/'site'/lang/'apps/privacy/index.html').is_file())

    def test_reject_false_status_and_unsafe_paths(self):
        for app in load_catalog(ROOT/'publishing/app-catalog.json')['apps']:
            if not app.get('release'):continue
            validate=(validate_release if app['id']=='everaoffice' else validate_carbo_release)
            r=copy.deepcopy(app['release']);r['android']['physical_device_tested']=True
            with self.assertRaises(AssertionError):validate(r)
            r=copy.deepcopy(app['release']);r['files'][0]['name']='../../private.txt'
            with self.assertRaises(AssertionError):validate(r)
    def test_navigation_preserves_body_and_is_idempotent(self):
        text='<header><nav></nav></header><main>Approved content</main>'
        result=add_navigation(text,'vi')
        self.assertIn('<main>Approved content</main>',result)
        self.assertEqual(result,add_navigation(result,'vi'))

    def test_about_lives_in_footer_not_navigation(self):
        text=('<header><nav><a href="/vi/about/">Giới thiệu</a></nav>'
              '<a href="/vi/about/" data-ce-lang="vi">Tiếng Việt</a></header>'
              '<aside id="drawer"><h3>Menu</h3><a href="/vi/about/">Giới thiệu</a></aside>'
              '<main><a href="/vi/about/">Read about this project</a></main>'
              '<footer>CarboEvera</footer></body>')
        result=add_navigation(text,'vi')
        self.assertIn('<footer>CarboEvera<div class="wrap"><a href="/vi/about/">',result)
        self.assertIn('data-ce-lang="vi"',result)
        self.assertIn('<main><a href="/vi/about/">Read about this project</a></main>',result)
        self.assertNotIn('>Giới thiệu</a>',result)
        self.assertEqual(result,add_navigation(result,'vi'))

    def test_apps_takes_feedback_slot_feedback_in_footer(self):
        for lang in ('en','vi','fr'):
            text=(f'<header><nav><a class="desk" href="/{lang}/learn/">Learn</a>'
                  f'<a class="desk" href="/{lang}/feedback/">Feedback</a>'
                  f'<a class="desk" href="/{lang}/wiki/">Wiki</a></nav></header>'
                  '<main>x</main><footer>CarboEvera</footer></body>')
            result=add_navigation(text,lang)
            header=result.split('</header>')[0]
            self.assertNotIn(f'href="/{lang}/feedback/"',header)
            self.assertLess(header.index(f'href="/{lang}/apps/"'),header.index(f'href="/{lang}/wiki/"'))
            self.assertIn(f'href="/{lang}/feedback/"',result.split('<footer>')[1])
            self.assertEqual(result,add_navigation(result,lang))

    def test_apps_reuse_shared_shell_in_every_locale(self):
        for lang in ('en','vi','fr'):
            for suffix in ('','games/','privacy/','learning/','everaoffice/'):
                text=(ROOT/'site'/lang/'apps'/suffix/'index.html').read_text(encoding='utf-8')
                prefix = text.split('<main id="main" class="apps-main">',1)[0]
                footer = text.split('</main>',1)[1]
                self.assertIn('<header class="site">',prefix)
                self.assertIn('id="drawer"',prefix)
                self.assertIn('id="themeBtn"',prefix)
                self.assertNotIn('class="apps-header"',prefix)
                self.assertIn('href="/reader.css',prefix)
                self.assertEqual(prefix.count('rel="canonical"'),1)
                self.assertIn(f'carboevera.com/{lang}/apps/{suffix}"',prefix)
                self.assertIn(f'href="/fr/apps/{suffix}" data-ce-lang="fr"',prefix)
                self.assertIn('data-ce-apps-nav href=',prefix)
                self.assertNotIn('window.CE_ROUTE_TYPE',prefix)
                self.assertIn(f'href="/{lang}/about/"',footer)
                self.assertIn('<footer class="site">',footer)

    def test_canonical_header_every_section(self):
        # Wiki/Observatory pages themselves must keep the full main menu:
        # Library, Read, Learn, Play, Apps, Encyclopedia, Observatory.
        labels={'en':('Apps','Encyclopedia','Observatory'),
                'vi':('Ứng dụng','Bách khoa tri thức','Tản mạn'),
                'fr':('Applications','Encyclopédie','Observatoire')}
        for lang,(apps,enc,obs) in labels.items():
            text=(f'<link rel="canonical" href="https://carboevera.com/{lang}/wiki/">'
                  f'<header class="site"><nav><a class="desk" href="/{lang}/read/">Read</a>'
                  f'<a class="desk" href="/{lang}/feedback/">Feedback</a>'
                  f'<span class="theme-wrap"></span></nav></header>'
                  '<aside id="drawer"><h3>CarboEvera</h3></aside>'
                  '<main>x</main><footer>CarboEvera</footer></body>')
            result=add_navigation(text,lang)
            header=result.split('</header>')[0]
            order=[header.index(f'>{x}</a>') for x in (apps,enc,obs)]
            self.assertEqual(order,sorted(order))
            self.assertIn(f'href="/{lang}/wiki/" aria-current="page">{enc}</a>',header)
            drawer=result.split('id="drawer"')[1].split('</aside>')[0]
            for x in (apps,enc,obs): self.assertIn(f'>{x}</a>',drawer)
            self.assertEqual(result,add_navigation(result,lang))

if __name__=='__main__':unittest.main()



