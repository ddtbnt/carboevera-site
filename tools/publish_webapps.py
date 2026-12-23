"""Copy the installable web apps from publishing/webapps/ to site/app/ and check them.

The builds come from the app repository (tool/build_web.py and everaoffice/). They are copied after the
steps that rewrite pages, so that every file still matches the list in its service worker.
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(folder):
    page = (folder / 'index.html').read_text('utf-8')
    assert '<meta name="robots" content="noindex">' in page, f'{folder.name}: the app must stay out of search; its page in /apps/ is indexed'
    assert not re.search(r'<(?:script|link rel="stylesheet")[^>]*(?:src|href)="https?:', page), f'{folder.name}: loads code from another site'
    manifest = json.loads((folder / 'manifest.json').read_text('utf-8'))
    assert manifest['id'] == f'/app/{folder.name}/' and manifest['name']
    for icon in manifest['icons']:
        assert (folder / icon['src']).is_file(), icon['src']
    worker = (folder / 'sw.js').read_text('utf-8')
    listed = json.loads(re.search(r'const FILES = (\[.*?\]);', worker, re.S)[1])
    for file in listed:
        assert file == './' or (folder / file).is_file(), f'{folder.name}: {file} is listed but missing'
    return len(listed)


def main():
    catalog = json.loads((ROOT / 'publishing/app-catalog.json').read_text('utf-8'))
    for app in catalog['apps']:
        source, target = ROOT / 'publishing/webapps' / app['id'], ROOT / 'site/app' / app['id']
        count = check(source)
        shutil.rmtree(target, ignore_errors=True)
        shutil.copytree(source, target)
        print(f"{app['name']} {app['web']['version']}: {count} files at {app['web']['path']}")


if __name__ == '__main__':
    main()
