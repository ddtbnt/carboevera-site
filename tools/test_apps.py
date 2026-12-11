"""Public deployment checks for truthful alpha metadata, links and immutable files."""
import copy
import json
import unittest
from pathlib import Path
from html.parser import HTMLParser
try:
    from apply_apps import load_catalog, validate_release, add_navigation
except ImportError:
    from integrate_apps import load_catalog, validate_release, add_navigation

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
            r=app['release'];validate_release(r,ROOT/'publishing/apps'/app['id']/r['version'])
            validate_release(r,ROOT/'site'/r['download_prefix'].lstrip('/'))
            for lang in ('en','vi','fr'):
                text=(ROOT/'site'/lang/'apps'/app['id']/'index.html').read_text(encoding='utf-8')
                p=Links();p.feed(text)
                self.assertEqual(len(p.downloads),2)
                self.assertIn('DOCX',text);self.assertIn('SHA-256',text)
                self.assertIn('application/ld+json',text)
                for link in p.links:
                    if link.startswith('/downloads/'):
                        self.assertTrue((ROOT/'site'/link.lstrip('/')).is_file(),link)
                self.assertNotIn('No installer has been published',text)
    def test_reject_false_status_and_unsafe_paths(self):
        for app in load_catalog(ROOT/'publishing/app-catalog.json')['apps']:
            if not app.get('release'):continue
            r=copy.deepcopy(app['release']);r['android']['physical_device_tested']=True
            with self.assertRaises(AssertionError):validate_release(r)
            r=copy.deepcopy(app['release']);r['files'][0]['name']='../../private.txt'
            with self.assertRaises(AssertionError):validate_release(r)
    def test_navigation_preserves_body_and_is_idempotent(self):
        text='<header><nav></nav></header><main>Approved content</main>'
        result=add_navigation(text,'vi')
        self.assertIn('<main>Approved content</main>',result)
        self.assertEqual(result,add_navigation(result,'vi'))

if __name__=='__main__':unittest.main()
