"""Install the Android files offered on the Apps pages in an emulator and use them as a reader would.

Usage: python3 tools/android/check_apks.py <folder-for-pictures-and-files>

The phone is offline during the test. EveraOffice writes a document, saves it with the
system's dialog and opens it again; the saved file is checked on this computer.
"""
import json
import re
import subprocess
import sys
import time
import zipfile
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from apply_apps import join_apk  # noqa: E402

OUT = Path(sys.argv[1]).resolve()
PACKAGES = {'carboevera': 'com.carboevera.carboevera_app', 'games': 'com.carboevera.games', 'everaoffice': 'com.carboevera.everaoffice'}


def adb(*words, check=True, text=True):
    result = subprocess.run(['adb', *map(str, words)], capture_output=True, text=text, timeout=180)
    if check and result.returncode:
        raise RuntimeError(f'adb {words}: {result.stdout}{result.stderr}')
    return result.stdout


def screen():
    """Everything on screen with a text or label: [(words, class, (left, top, right, bottom))]."""
    adb('shell', 'rm', '-f', '/sdcard/screen.xml', check=False)
    adb('shell', 'uiautomator', 'dump', '/sdcard/screen.xml', check=False)
    try:
        tree = ElementTree.fromstring(adb('shell', 'cat', '/sdcard/screen.xml', check=False))
    except ElementTree.ParseError:
        return []
    return [(node.get('text') or node.get('content-desc') or '', node.get('class') or '', tuple(map(int, re.findall(r'\d+', node.get('bounds')))))
            for node in tree.iter('node')]


def find(pattern, seconds=60, kind=''):
    end = time.time() + seconds
    while True:
        items = screen()
        for words, name, box in items:
            if re.search(pattern, words, re.I) and kind in name and box[2] > box[0] and box[3] > box[1]:
                return words, box
        if time.time() > end:
            raise AssertionError(f'Not on screen: {pattern}. Found: {[w[:60] for w, _, _ in items if w][:40]}')
        time.sleep(1)


def tap(pattern, seconds=60, kind=''):
    box = find(pattern, seconds, kind)[1]
    adb('shell', 'input', 'tap', (box[0] + box[2]) // 2, (box[1] + box[3]) // 2)
    time.sleep(2)


def picture(name):
    (OUT / f'{name}.png').write_bytes(adb('exec-out', 'screencap', '-p', text=False))


def back():
    adb('shell', 'input', 'keyevent', 'KEYCODE_BACK')
    time.sleep(2)


def carboevera():
    find('Before the Light')
    picture('carboevera-1-stories')
    tap('Before the Light')
    find('There was no sunrise')
    picture('carboevera-2-story')
    back()
    tap('^Learn')
    tap('^Orbit simulations')
    tap('The eight planets')
    picture('carboevera-3-lesson')
    tap('Open the simulation|^Open .*simulation')
    time.sleep(8)
    picture('carboevera-4-simulation')


def games():
    find('Stardust Defender')
    picture('games-1-list')
    for _ in range(6):
        if any(re.search('Element Fusion', words) for words, _, _ in screen()):
            break
        adb('shell', 'input', 'swipe', 500, 1500, 500, 700, 400)
        time.sleep(1)
    tap('Element Fusion')
    tap(r'^\W*Play$')
    time.sleep(3)
    picture('games-2-play')


def everaoffice():
    tap('^New document', kind='Button')
    picture('everaoffice-1-new')
    box = max((box for words, name, box in screen() if 'EditText' in name), key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    adb('shell', 'input', 'tap', (box[0] + box[2]) // 2, box[1] + min(120, (box[3] - box[1]) // 2))
    time.sleep(2)
    adb('shell', 'input', 'text', 'Study%splan%sfor%sDecember')
    time.sleep(3)
    find('Study plan for December')
    picture('everaoffice-2-write')
    tap('^Save$', kind='Button')
    picture('everaoffice-3-save')
    tap('Save to (this )?device|Save to')
    time.sleep(3)
    picture('everaoffice-4-system')
    tap('^save$', kind='Button')
    # The file itself is the proof: Android 11 keeps reporting the closed dialog as being on screen.
    end = time.time() + 30
    while '.docx' not in adb('shell', 'ls', '/sdcard/Download') and time.time() < end:
        time.sleep(1)
    time.sleep(2)
    picture('everaoffice-5-saved')
    adb('pull', '/sdcard/Download', OUT / 'saved')
    files = list((OUT / 'saved').rglob('*.docx'))
    assert len(files) == 1, f'Saved files: {files}'
    with zipfile.ZipFile(files[0]) as document:
        assert document.testzip() is None
        assert 'Study plan for December' in re.sub('<[^>]+>', '', document.read('word/document.xml').decode())
    print('Saved and checked:', files[0].name, files[0].stat().st_size, 'bytes')

    # A new start: the draft is still there, and the saved file opens again.
    adb('shell', 'am', 'force-stop', PACKAGES['everaoffice'])
    launch('everaoffice')
    find('^Open file', kind='Button')
    picture('everaoffice-6-start-again')
    tap('^Open file', kind='Button')
    time.sleep(3)
    picture('everaoffice-7-choose')
    # The whole name: Android 16 also has a "Preview the file …" button on each file.
    name = f'^{re.escape(files[0].name)}$'
    tap(name)
    if any(re.search(name, words) for words, _, _ in screen()):
        # Android 11's file list ignores the taps of "adb input", which do not say that they come from
        # a finger. The emulator's own touch screen does.
        box = find(name)[1]
        for pressed in (1, 0):
            adb('emu', 'event', 'mouse', (box[0] + box[2]) // 2, box[1] - 250, 0, pressed)
            time.sleep(.1)
        time.sleep(3)
    if any(re.search(name, words) for words, _, _ in screen()):
        for key in ('TAB', 'TAB', 'TAB', 'DPAD_DOWN', 'DPAD_DOWN', 'DPAD_DOWN', 'ENTER'):
            adb('shell', 'input', 'keyevent', key)
            time.sleep(.3)
        picture('everaoffice-7-keys')
    find('Study plan for December', 60)
    picture('everaoffice-8-opened')


def launch(app):
    adb('shell', 'monkey', '-p', PACKAGES[app], '-c', 'android.intent.category.LAUNCHER', 1)
    time.sleep(8)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    adb('shell', 'cmd', 'connectivity', 'airplane-mode', 'enable', check=False)
    adb('shell', 'svc', 'wifi', 'disable', check=False)
    adb('shell', 'svc', 'data', 'disable', check=False)
    failed = []
    for app in json.loads((ROOT / 'publishing/app-catalog.json').read_text('utf-8'))['apps']:
        if not app.get('apk'):
            continue
        name = app['id']
        file = OUT / app['apk']['file']
        file.write_bytes(join_apk(ROOT, app))
        try:
            adb('install', '-r', file)
            adb('logcat', '-c', check=False)
            launch(name)
            globals()[name]()
            crash = [line for line in adb('logcat', '-d', '-b', 'crash', check=False).splitlines() if PACKAGES[name] in line]
            assert not crash, crash[:5]
            print('OK', name, flush=True)
        except Exception as problem:  # the other apps are still worth testing
            failed.append(name)
            print('FAILED', name, repr(problem)[:3000], flush=True)
            picture(f'{name}-failed')
            (OUT / f'{name}-log.txt').write_text(adb('logcat', '-d', '-t', '800', check=False), 'utf-8')
        finally:
            file.unlink()
            adb('shell', 'am', 'force-stop', PACKAGES[name], check=False)
    raise SystemExit(f'Failed: {failed}' if failed else 0)


if __name__ == '__main__':
    main()
