"""Build per-page reference lists and an A to Z master list from the source lines already in each page.

Every section carries its own source line ("Source: ...", "Sources: ...", "Added <date> from ...",
"Reference ...", "Checked ... against ..."). This module collects those lines, splits them into single
references, removes duplicates, and returns:
  - an extra "References" section appended to each page
  - a master page listing every reference A to Z with links back to the pages that cite it
Nothing is added that is not already written in a source line.
"""
import re
from html import escape, unescape

LEAD = re.compile(
    r'^(Sources?\b|Source and status|References?\b|Checked\b|Added \d{1,2} [A-Z][a-z]+ 20\d\d\b)')
PREFIX = re.compile(
    r'^(Sources? and status|Sources?|References?|Added \d{1,2} [A-Z][a-z]+ 20\d\d'
    r'(?: (?:from|after|using|with))?)\s*(?:\([^)]{0,40}\))?\s*[:.,-]?\s*', re.I)
SPLIT = re.compile(r';\s+(?=[A-Z"“(\[])')
INTERNAL = re.compile(
    r'^(?:the )?(Cardiac|Thoracic|Congenital|Card|Cheat sheet|Chapter|this (tab|section|card|page)|'
    r'part \d|parts? \d|as (listed|above|in)|see |sources as|same as|ditto)', re.I)
MARK = re.compile(r'\b(?:19[5-9]\d|20[0-3]\d)\b|doi|PMC\d|PMID|\bch\. ?\d|TSRA|StatPearls|[Gg]uideline|NICE|slides|https?://|SmPC|label|[Cc]onsensus|Primer|Atlas|handbook')
NOTREF = re.compile(r'^(?:at your|in answer|comparing|status of|consolidated|this |these |every |only |each |nothing|no |not |none|where |which |it |they |all )', re.I)
BLOCK = re.compile(r'<(p|li|td)\b[^>]*>(.*?)</\1>', re.S)
TAG = re.compile(r'<[^>]+>')


LEADLIST = re.compile(r'<p\b[^>]*>((?:(?!</p>).){0,600}:)\s*</p>\s*<(ul|ol)\b[^>]*>(.*?)</\2>', re.S)
ITEM = re.compile(r'<li\b[^>]*>(.*?)(?=<li\b|</li>|$)', re.S)


def _blocks(html, lists_only=False):
    # a source line that ends in a colon with its papers listed underneath
    for m in LEADLIST.finditer(html):
        if LEAD.match(unescape(TAG.sub('', m.group(1))).strip()):
            for it in ITEM.finditer(m.group(3)):
                t = re.sub(r'\s+', ' ', unescape(TAG.sub('', it.group(1)))).strip()
                if t:
                    yield 'Source: ' + t
    if lists_only:
        return
    for m in BLOCK.finditer(html):
        txt = unescape(TAG.sub('', m.group(2))).strip()
        txt = re.sub(r'\s+', ' ', txt)
        if txt and LEAD.match(txt):
            yield txt


def _split(line):
    body = PREFIX.sub('', line, count=1)
    if line.startswith('Checked'):
        m = re.search(r'\bagainst\b\s*(.*)', line)
        body = m.group(1) if m else ''
    out = []
    parts, buf = [], ''
    for piece in SPLIT.split(body):
        buf = piece if not buf else buf + '; ' + piece
        if buf.count('(') <= buf.count(')'):
            parts.append(buf)
            buf = ''
    if buf:
        parts.append(buf)
    for frag in parts:
        frag = frag.strip(' .;,')
        frag = re.sub(r'^\(\d+\)\s*', '', frag)
        frag = re.sub(r'^(?:and|also|plus|with)\s+', '', frag, flags=re.I)
        if len(frag) < 12 or (frag.lower().startswith('the ') and 'in this tab' in frag and not MARK.search(frag.split('in this tab')[0][:0] or 'x')) or INTERNAL.match(frag) or NOTREF.match(frag) or not MARK.search(frag):
            continue
        if not re.search(r'[A-Z]', frag):
            continue
        out.append(frag)
    return out


def _key(frag):
    k = frag.lower()
    k = re.split(r',? (?:read|as read|abstract|full text|from the|checked|seen|via)\b', k)[0]
    k = re.sub(r'[^a-z0-9]+', ' ', k).strip()
    return k[:140]


def _sort_key(frag):
    s = re.sub(r'^[^A-Za-z0-9]+', '', frag)
    s = re.sub(r'^(the|a|an) ', '', s, flags=re.I)
    return s.lower()


PAREN = re.compile(r'\(([^()]{6,220})\)')
TD = re.compile(r'<td\b[^>]*>(.*?)</td>', re.S)


def _short_cites(html):
    """For cheat-sheet cards: short citations in table Source cells and in brackets, e.g. (Cardiac 4; ESC/EACTS 2025)."""
    texts = [unescape(TAG.sub('', m.group(1))).strip() for m in TD.finditer(html)]
    texts += [m.group(1) for m in PAREN.finditer(unescape(TAG.sub(' ', html)))]
    for t in texts:
        t = re.sub(r'\s+', ' ', t).strip().strip('()')
        for frag in re.split(r';\s*', t):
            frag = frag.strip(' .,')
            frag = re.sub(r'(?:,)?\s+(?:I{1,3}[ab]?\s+[ABC]|IIa|IIb|gave\b|in brackets|the same\b|as corrected|older wording|Table\b|Figure\b|full texts?\b|angles\b|for\b|: ).*$', '', frag).strip(' .,:')
            frag = re.sub(r'^(?:I{1,3}[ab]?\s*[ABC]?|IIa\s*[ABC]?|IIb\s*[ABC]?)\s*,\s*', '', frag)
            frag = re.sub(r'(?:,)?\s+(?:Fig\b|Rec\b|s\d|sections?\b|sec\b|still\b|new\b|adult\b|again\b|draft\b|worked\b|figure\b).*$', '', frag).strip(' .,:')
            if frag in ('Guideline check', 'Atlas figure') or len(frag) < 8:
                continue
            if frag.count('(') != frag.count(')'):
                continue
            if (10 <= len(frag) <= 140 and re.match(r'[A-Z]', frag) and MARK.search(frag)
                    and not re.search(r'[=%<>\u2264\u2265]|\d+\s*(mm|mg|ml|mL|kg|min|cm)\b', frag)
                    and not INTERNAL.match(frag) and not NOTREF.match(frag)):
                yield frag


def build(pages, titles, skip=(), cards=()):
    """Return (pages_with_refs, master_html, n_refs). pages is slug -> html."""
    master = {}
    for slug in list(pages):
        if slug in skip or slug not in titles:
            continue
        seen, refs = set(), []
        frags = [(f, True) for line in _blocks(pages[slug], slug == 'guidecheck') for f in _split(line)]
        if slug in cards:
            frags += [(f, False) for f in _short_cites(pages[slug])]
        for frag, full in frags:
            if True:
                k = _key(frag)
                if not k or k in seen:
                    continue
                seen.add(k)
                refs.append(frag)
                if not full:
                    continue
                ent = master.setdefault(k, [frag, []])
                if slug not in ent[1]:
                    ent[1].append(slug)
        if not refs:
            continue
        refs.sort(key=_sort_key)
        items = ''.join(f'<li>{escape(r)}</li>' for r in refs)
        short = ' Cheat-sheet cards cite in short form (author or body and year); the full reference is in the chapter the card points to.' if slug in cards else ''
        body = (f'<p>Every source named in this page\'s source lines, A to Z ({len(refs)}).{short} '
                f'Each section\'s own source line says how the source was read (full text, abstract or '
                f'secondary) and which statements it supports.</p><ol class="reflist">{items}</ol>')
        pages[slug] += (f'<details class="sec"><summary><h2 id="{slug}--references">References</h2>'
                        f'<small></small></summary><div class="secb">{body}</div></details>')

    # master page, grouped by first letter
    groups = {}
    for k, (frag, slugs) in master.items():
        c = _sort_key(frag)[:1].upper()
        c = c if c.isalpha() else '0-9'
        groups.setdefault(c, []).append((frag, slugs))
    secs = ''
    for c in sorted(groups, key=lambda x: (x == '0-9', x)):
        rows = sorted(groups[c], key=lambda x: _sort_key(x[0]))
        lis = ''.join(
            f'<li>{escape(f)} <span class="refwhere">' +
            ', '.join(f'<a href="#{s}/{s}--references">{escape(titles.get(s, s))}</a>' for s in sl) +
            '</span></li>' for f, sl in rows)
        secs += (f'<details class="sec"><summary><h2 id="refs--{c.lower()}">{c} ({len(rows)})</h2>'
                 f'<small></small></summary><div class="secb"><ol class="reflist">{lis}</ol></div></details>')
    master_html = ('<h1 id="refs--top">References A to Z</h1><div class="lead"><p>'
                   f'All {len(master)} sources named in the source lines across the app, with links to each page '
                   'that cites them. Built automatically from the source lines, so a source cited only inside a '
                   'table cell or a sentence, and not in a source line, will not appear here; the section it '
                   'supports still names it. How each source was read (full text, abstract only, secondary) is '
                   'in the source line of the section that uses it.</p></div><div class="grp">A to Z</div>' + secs)
    return pages, master_html, len(master)
