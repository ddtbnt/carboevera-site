#!/usr/bin/env python3
"""Validate Wiki article heading order: h2 sections 1..15 sequential,
h3 subsections numbered <section>.<n> sequential within their section,
TOC anchors sec-1..sec-15 present in order. Usage: wiki_heading_order.py <file...>"""
import re, sys, pathlib

def check(path):
    h = pathlib.Path(path).read_text(encoding='utf-8')
    errs = []
    heads = []
    for m in re.finditer(r'<h([23])([^>]*)>(.*?)</h\1>', h, re.S | re.I):
        txt = re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', m.group(3))).strip()
        idm = re.search(r'id="([^"]*)"', m.group(2))
        heads.append((int(m.group(1)), idm.group(1) if idm else '', txt))
    sec = 0; sub = 0
    for lvl, hid, txt in heads:
        if lvl == 2:
            m = re.match(r'(\d+)\.\s', txt)
            if not m:
                continue  # non-article h2 (footer etc.)
            n = int(m.group(1)); sec += 1; sub = 0
            if n != sec: errs.append(f'h2 out of order: expected {sec}, got "{txt}"')
            if hid != f'sec-{n}': errs.append(f'h2 anchor wrong: "{txt}" id={hid}')
        else:
            m = re.match(r'(\d+)\.(\d+)\.\s', txt)
            if not m:
                errs.append(f'h3 unnumbered in section {sec}: "{txt}"'); continue
            a, b = int(m.group(1)), int(m.group(2)); sub += 1
            if a != sec: errs.append(f'h3 in wrong section {sec}: "{txt}"')
            if b != sub: errs.append(f'h3 out of order in section {sec}: expected {sec}.{sub}, got "{txt}"')
    # lone x.1 without x.2 is not allowed - merge into parent section
    import collections
    subs = collections.Counter()
    for lvl, hid, txt in heads:
        mm = re.match(r'(\d+)\.\d+\.\s', txt)
        if lvl == 3 and mm: subs[int(mm.group(1))] += 1
    for n, c in subs.items():
        if c == 1: errs.append(f'lone subsection {n}.1 without {n}.2 - merge into section {n}')
    if sec != 15: errs.append(f'expected 15 numbered h2 sections, found {sec}')
    toc = re.findall(r'href="#(sec-\d+)"', h)
    first15 = []
    for t in toc:
        if t not in first15: first15.append(t)
    if first15[:15] != [f'sec-{i}' for i in range(1, 16)]:
        errs.append(f'TOC anchors out of order: {first15[:15]}')
    return errs

if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        errs = check(p)
        print(p, 'OK' if not errs else '')
        for e in errs: print('  -', e)
        bad += bool(errs)
    sys.exit(1 if bad else 0)
