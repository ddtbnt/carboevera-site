#!/usr/bin/env python3
"""Merge duplicated condensed/detail blocks in science Wiki articles.

Rules (chot 2026-12-17): a section must not repeat a condensed summary and
then a detailed .1 subsection saying the same thing; a lone x.1 subsection
(without x.2) is not allowed - merge it into the parent section. Figures
must sit in the section they illustrate, never inside a list flow.
Idempotent. Usage: wiki_dedup_sections.py [--dry] <file...>
"""
import re, sys, html, unicodedata, collections

FIG_TARGET = {  # image id -> section number it belongs to
    'COS-IMG-006': 4, 'COS-IMG-007': 4,          # lensing / CMB spectrum -> science
    'AST-IMG-005': 4, 'AST-IMG-006': 4,          # EM spectrum / multimessenger -> branches
    'PS-IMG-006': 3,                             # planet size comparison -> concept
    'GEOLOGY-IMG-014': 10,                       # Himalaya -> examples
}
# (slug, lang) -> [(from_sec, heading_prefix, to_sec)] move subsection content
MOVES = {
    ('astronomy', 'vi'): [(7, '7.1.', 8), (8, '8.1.', 9), (13, '13.1.', 7)],
    ('geography', 'en'): [(10, '10.1.', 3), (10, '10.2.', 4), (10, '10.3.', 6)],
    ('geography', 'fr'): [(10, '10.1.', 3), (10, '10.2.', 4), (10, '10.3.', 6)],
}
META_DROP = ('Detailed supplement from the original draft',
             'Complément détaillé du brouillon original')
CORE_Q = {
    'en': '<p>Core questions: What exists (ontology)? How did it begin (origin)? '
          'What are space and time? What is it made of (composition)? How does it '
          'move and change? Where does life fit? What can we know (knowledge)? '
          'What future awaits it? What meaning does it hold?</p>',
    'fr': '<p>Questions centrales : Qu\u2019est-ce qui existe (ontologie) ? Comment '
          'tout a-t-il commencé (origine) ? Que sont l\u2019espace et le temps ? '
          'De quoi l\u2019univers est-il fait (composition) ? Comment évolue-t-il ? '
          'Quelle place pour la vie ? Que pouvons-nous savoir (connaissance) ? '
          'Quel avenir ? Quel sens ?</p>',
}

def text_of(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()

def tokens(x):
    t = unicodedata.normalize('NFC', text_of(x).lower())
    return set(re.findall(r'[^\W_]+', t, re.UNICODE))

def split_sections(s):
    """Return (prefix, [(secnum, chunk)], suffix) splitting at numbered h2."""
    parts = re.split(r'(?=<h2[^>]*id="sec-\d+")', s)
    secs, pre, post = [], parts[0], ''
    for p in parts[1:]:
        m = re.match(r'<h2[^>]*id="sec-(\d+)"', p)
        if m and int(m.group(1)) <= 15 and not post:
            secs.append([int(m.group(1)), p])
        else:
            post += p
    return pre, secs, post

def move_figures(secs, log):
    by = {n: c for n, c in secs}
    for img, target in FIG_TARGET.items():
        pat = re.compile(r'(<!-- WIKI_IMAGE:' + img + r' -->\s*)?<figure[^>]*data-image-id="'
                         + img + r'".*?</figure>', re.S)
        for n in list(by):
            c = by[n]
            m = pat.search(c)
            if m and n != target:
                fig = m.group(0)
                by[n] = c[:m.start()] + c[m.end():]
                by[target] = by[target].rstrip() + '\n' + fig + '\n'
                log.append(f'figure {img}: sec{n} -> sec{target}')
                break
    return [[n, by[n]] for n, _ in secs]

def move_subsections(secs, slug, lang, log):
    for from_sec, prefix, to_sec in MOVES.get((slug, lang), []):
        by = {n: c for n, c in secs}
        src = by[from_sec]
        m = re.search(r'<h3[^>]*>\s*' + re.escape(prefix) + r'.*?</h3>', src, re.S)
        if not m:
            continue
        rest = src[m.end():]
        end = re.search(r'<h[23][\s>]', rest)
        body = rest[:end.start()] if end else rest
        by[from_sec] = src[:m.start()] + (rest[end.start():] if end else '')
        by[to_sec] = by[to_sec].rstrip() + '\n' + body.strip() + '\n'
        secs = [[n, by[n]] for n, _ in secs]
        log.append(f'move {prefix} sec{from_sec} -> sec{to_sec} (heading dropped)')
    return secs

def dedup_section(chunk, sec, log):
    if sec >= 13:
        return chunk
    blocks = list(re.finditer(r'<(p|li)(?:\s[^>]*)?>.*?</\1>', chunk, re.S))
    toks = [tokens(b.group(0)) for b in blocks]
    drop = set()
    for i, b in enumerate(blocks):
        if len(toks[i]) < 6:
            continue
        for j in range(len(blocks)):
            if i == j or len(toks[j]) < 6:
                continue
            inter = len(toks[i] & toks[j])
            contain = inter / len(toks[i])
            jac = inter / len(toks[i] | toks[j])
            # earlier condensed block covered by a later detailed one
            if j > i and contain >= 0.62 and len(toks[j]) >= len(toks[i]) * 0.9:
                drop.add(i); break
            # exact/near duplicate later copy
            if j < i and jac >= 0.85:
                drop.add(i); break
        if i not in drop and len(toks[i]) >= 6:
            later = set().union(*[toks[j] for j in range(i + 1, len(blocks))]) if i + 1 < len(blocks) else set()
            thr = 0.85 if len(toks[i]) >= 12 else 0.55
            if later and len(toks[i] & later) / len(toks[i]) >= thr:
                drop.add(i)
    for i in sorted(drop, reverse=True):
        b = blocks[i]
        log.append(f'sec{sec} dedup drop: {text_of(b.group(0))[:70]}')
        chunk = chunk[:b.start()] + chunk[b.end():]
    chunk = re.sub(r'<ul[^>]*>\s*</ul>', '', chunk)
    chunk = re.sub(r'<ol[^>]*>\s*</ol>', '', chunk)
    return chunk

def drop_lone_summary(chunk, sec, log):
    """Lone x.1 whose short body only summarises the parent section: drop body."""
    heads = list(re.finditer(r'<h3[^>]*>.*?</h3>', chunk, re.S))
    if len(heads) != 1:
        return chunk
    h = heads[0]
    main_toks = tokens(chunk[:h.start()])
    body = chunk[h.end():]
    body_toks = tokens(re.sub(r'<figure.*?</figure>', '', body, flags=re.S))
    if 0 < len(body_toks) < 60 and main_toks and \
            len(body_toks & main_toks) / len(body_toks) >= 0.30:
        figs = ''.join(re.findall(r'(?:<!-- WIKI_IMAGE:[\w-]+ -->\s*)?<figure.*?</figure>', body, re.S))
        log.append(f'sec{sec} lone-subsection summary body dropped ({len(body_toks)} tokens)')
        return chunk[:h.start()] + figs
    return chunk

def fix_headings(chunk, sec, log):
    heads = list(re.finditer(r'(<h3[^>]*>)(.*?)(</h3>)', chunk, re.S))
    titles = [re.sub(r'^\d+\.\d+\.\s*', '', text_of(h.group(2))) for h in heads]
    # duplicate-title subsection: drop the earlier heading (content deduped)
    seen = {}
    drop_idx = set()
    for i, t in enumerate(titles):
        if t in seen:
            drop_idx.add(seen[t]); log.append(f'sec{sec} duplicate h3 dropped: {t[:50]}')
        seen[t] = i
    remaining = [i for i in range(len(heads)) if i not in drop_idx]
    if len(remaining) == 1:
        drop_idx.add(remaining[0])
        log.append(f'sec{sec} lone subsection merged: {titles[remaining[0]][:50]}')
        remaining = []
    # rebuild from the end
    for pos in range(len(heads) - 1, -1, -1):
        h = heads[pos]
        if pos in drop_idx:
            chunk = chunk[:h.start()] + chunk[h.end():]
        else:
            n = remaining.index(pos) + 1
            new = f'{h.group(1)}{sec}.{n}. {titles[pos]}{h.group(3)}'
            chunk = chunk[:h.start()] + new + chunk[h.end():]
    return chunk

def process(path, dry):
    s = open(path, encoding='utf-8').read()
    m = re.search(r'site/(vi|en|fr)/wiki/([\w-]+)/', path)
    lang, slug = (m.group(1), m.group(2)) if m else ('', '')
    log = []
    pre, secs, post = split_sections(s)
    if len(secs) != 15:
        return [f'SKIP {path}: {len(secs)} sections']
    # meta supplement blocks (astronomy en/fr) + core-questions meta (cosmology en/fr)
    secs2 = []
    for n, c in secs:
        for meta in META_DROP:
            mm = re.search(r'<h3[^>]*>[^<]*' + re.escape(meta) + r'.*?</h3>.*?(?=<h[23][\s>]|$)', c, re.S)
            if mm:
                c = c[:mm.start()] + c[mm.end():]
                log.append(f'sec{n} meta supplement removed')
        if slug == 'cosmology' and lang in CORE_Q and n == 3:
            mm = re.search(r'<h3[^>]*>.*?</h3>\s*<p>[^<]*(?:original draft|brouillon original)[^<]*</p>', c, re.S)
            if mm:
                c = c[:mm.start()] + CORE_Q[lang] + c[mm.end():]
                log.append('sec3 meta core-questions replaced with real list')
        secs2.append([n, c])
    secs = move_subsections(secs2, slug, lang, log)
    secs = move_figures(secs, log)
    out = []
    for n, c in secs:
        c = drop_lone_summary(c, n, log)
        c = dedup_section(c, n, log)
        c = fix_headings(c, n, log)
        out.append([n, c])
    new = pre + ''.join(c for _, c in out) + post
    if not dry and new != s:
        open(path, 'w', encoding='utf-8').write(new)
    return [f'{path}: {len(log)} changes'] + ['  ' + x for x in log]

if __name__ == '__main__':
    dry = '--dry' in sys.argv
    for p in [a for a in sys.argv[1:] if a != '--dry']:
        print('\n'.join(process(p, dry)))
