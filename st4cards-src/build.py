#!/usr/bin/env python3
"""Build the ST4 flashcards PWA into ../st4cards from the card JSON files.
Usage: python3 build.py [cards_dir] [built_date]"""
import json, re, os, sys, hashlib, html, shutil, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'st4cards')
_AG = '/home/claude/agents/cardsapp/out'  # one chat's working copy; the copy in cards/ is the one kept on GitHub
CARDS = sys.argv[1] if len(sys.argv) > 1 else (_AG if os.path.isdir(_AG) else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cards'))
def _stamp(folder):
    """Today's date in London and this folder's next update number (commits so far plus this one)."""
    import datetime, subprocess, zoneinfo
    d = datetime.datetime.now(zoneinfo.ZoneInfo('Europe/London'))
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    try:
        n = int(subprocess.run(['git', 'rev-list', '--count', 'HEAD', '--', folder], cwd=root,
                               capture_output=True, text=True, check=True).stdout) + 1
    except Exception:
        n = 0
    return f'{d.day} {d:%B %Y}', n


_d, _n = _stamp('st4cards')
BUILT = sys.argv[2] if len(sys.argv) > 2 else f'{_d} (update {_n})'
TAGS = {'number', 'decision', 'technique', 'anatomy', 'physiology', 'classification',
        'trial', 'guideline', 'complication', 'drug', 'viva', 'picture'}

src = open(os.path.join(ROOT, 'st4', 'index.html'), encoding='utf-8').read()
pages = re.findall(r'<section id="tab-([^"]+)" data-slug="[^"]*" data-title="([^"]*)" data-g="([^"]*)"', src)
order = {s: i for i, (s, t, g) in enumerate(pages)}
title = {s: html.unescape(t) for s, t, g in pages}
group = {s: g for s, t, g in pages}


def norm(t):
    return re.sub(r'[^a-z0-9]+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t)).lower()).strip()


anchors = {}
for hid, text in re.findall(r'<h[1-4] id="([^"]+)"[^>]*>(.*?)</h[1-4]>', src, re.S):
    anchors.setdefault((hid.split('--')[0], norm(text)), hid)

files = sorted(glob.glob(os.path.join(CARDS, '*.json')), key=lambda f: order.get(os.path.basename(f)[:-5], 999))
P, C, seen, miss, bad = [], [], set(), 0, 0
for f in files:
    slug = os.path.basename(f)[:-5]
    if slug not in title:
        print('skip unknown page', slug)
        continue
    try:
        cards = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        print('BAD JSON', f, e)
        continue
    pi = len(P)
    P.append({'s': slug, 't': title[slug], 'g': group[slug]})
    for c in cards:
        q, a = (c.get('q') or '').strip(), (c.get('a') or '').strip()
        if not q or not a:
            bad += 1
            continue
        sec = (c.get('sec') or '').replace(' [HAS FIGURE]', '').strip()
        tag = (c.get('tag') or '').strip().lower()
        if tag not in TAGS:
            tag = 'viva' if 'viva' in tag else 'decision'
        key = (slug, re.sub(r'\W+', ' ', q.lower()).strip())
        if key in seen:
            continue
        seen.add(key)
        hid = anchors.get((slug, norm(sec)), '')
        if not hid:
            miss += 1
        cid = hashlib.sha1((slug + '|' + q).encode()).hexdigest()[:10]
        C.append([cid, pi, sec, hid, q, a, (c.get('src') or '').strip(), tag])

# ---- drawings: every section's figures, the best match for each card, and label-the-picture cards
import math, collections
FI, FN, FT, SF, FSEC = {}, [], [], collections.OrderedDict(), {}
for m in re.finditer(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>(.*?)(?=<h2 id=|</section>)', src, re.S):
    for n, svg, cap in re.findall(r'<figure class="svgfig" data-fig="([^"]*)"[^>]*>(<svg.*?</svg>)<figcaption>(.*?)</figcaption>', m.group(3), re.S):
        cap = html.unescape(re.sub(r'<[^>]+>', '', cap)).strip()
        if n not in FI:
            FI[n] = len(FN)
            FN.append([svg, cap])
            FT.append(cap + ' ' + ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', t)) for t in re.findall(r'<text[^>]*>(.*?)</text>', svg, re.S)))
            FSEC[n] = (m.group(1), html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip())
        L = SF.setdefault(m.group(1), [])
        if FI[n] not in L:
            L.append(FI[n])
STOP = set('the and for with from that this into are was were have has not but after before what which when how why under over than then who two three one first drawn notes original schematic section these those page patient patients surgery guideline year years more less does did you your give name'.split())
def W(t):
    return {re.sub(r'(ies|es|s|ing|ed)$', '', w) for w in re.findall(r'[a-z][a-z0-9-]{2,}|\d+(?:\.\d+)?', t.lower()) if w not in STOP}
FW = [W(t) for t in FT]
df = collections.Counter(w for f in FW for w in f)
best = 0
for c in C:
    c.append(-1)
    fs, q = SF.get(c[3], []), W(c[4] + ' ' + c[5])
    r = max(((sum(math.log(len(FW) / df[w]) for w in q & FW[i]) / (4 + sum(math.log(len(FW) / df[w]) if df[w] else 5 for w in q)), i) for i in fs), default=(0, -1))
    if r[0] >= 0.30:
        c[8] = r[1]
        best += 1
pix = {p['s']: i for i, p in enumerate(P)}
npic = 0
for n in json.load(open(os.path.join(HERE, 'pictures.json'))):
    if n not in FI or FSEC[n][0].split('--')[0] not in pix:
        continue
    slug, cap = FSEC[n][0].split('--')[0], FN[FI[n]][1]
    head = re.split(r'(?<=[a-z0-9)])\. |\s*(?:Original|Arrangement|Schematic|Drawn)\b', cap)[0].strip(' .;(')
    if len(head) > 150:
        head = re.split(r'[:;]', head)[0]
    m = re.search(r'\(([^()]*(?:\b(?:19|20)\d\d|ch\.|Cardiac|Thoracic|Congenital)[^()]*)\)', cap)
    C.append([hashlib.sha1(('pic|' + n).encode()).hexdigest()[:10], pix[slug], FSEC[n][1], FSEC[n][0],
              head + '. Name each label marked ?', cap, m.group(1) if m else 'the drawing in this section of the notes', 'picture', FI[n]])
    npic += 1
print('drawings', len(FN), 'cards with a matched drawing', best, 'picture cards', npic)

os.makedirs(OUT, exist_ok=True)
js = json.dumps({'built': BUILT, 'pages': P, 'cards': C}, ensure_ascii=False, separators=(',', ':'))
app = open(os.path.join(HERE, 'app.html'), encoding='utf-8').read()
fjs = json.dumps({'f': FN, 's': {k: v for k, v in SF.items() if k.split('--')[0] in pix}}, ensure_ascii=False, separators=(',', ':'))
h = hashlib.sha1((js + fjs + app).encode()).hexdigest()[:10]
open(os.path.join(OUT, 'figs.json'), 'w', encoding='utf-8').write(fjs)
open(os.path.join(OUT, 'cards.json'), 'w', encoding='utf-8').write(js)
if os.path.exists(os.path.join(OUT, 'cards.js')):
    os.remove(os.path.join(OUT, 'cards.js'))
app = app.replace('/*SIZE*/0', str(len(js.encode()))).replace('/*VER*/', h)
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(app)
for f in ('icon-192.png', 'icon-512.png', 'apple-touch-icon.png'):
    shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
json.dump({'name': 'ST4 flashcards', 'short_name': 'ST4 cards', 'start_url': './', 'scope': './',
           'display': 'standalone', 'background_color': '#f7f5f0', 'theme_color': '#16323a',
           'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                     {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}]},
          open(os.path.join(OUT, 'manifest.webmanifest'), 'w'), indent=1)
assets = ['./', 'index.html', 'cards.json?v=' + h, 'figs.json?v=' + h, 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png']
# cache first; every build gets a new cache name, so an update arrives whole and is used at the next open
sw = """const CACHE='st4cards-%s';
const ASSETS=%s;
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS.map(u=>new Request(u,{cache:/json.v/.test(u)?'default':'no-cache'})))))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('st4cards-')&&x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url);if(u.origin!==location.origin||!u.pathname.includes('/st4cards/'))return;
e.respondWith(caches.open(CACHE).then(c=>c.match(e.request)).then(r=>r||fetch(e.request).catch(()=>e.request.mode==='navigate'?caches.match('index.html'):Response.error())))});
""" % (h, json.dumps(assets))
open(os.path.join(OUT, 'sw.js'), 'w').write(sw)
open(os.path.join(OUT, 'README.md'), 'w').write(
    '# ST4 flashcards\n\nOffline flashcards (spaced repetition) built from the ST4 course notes app in ../st4. '
    'Generated by ../st4cards-src/build.py. %d cards from %d pages, built %s.\n' % (len(C), len(P), BUILT))
if os.path.isdir(CARDS):
    os.makedirs(os.path.join(HERE, 'cards'), exist_ok=True)
    for f in files:
        if os.path.abspath(f) != os.path.join(HERE, 'cards', os.path.basename(f)):
            shutil.copy(f, os.path.join(HERE, 'cards', os.path.basename(f)))
print('pages', len(P), 'cards', len(C), 'no-anchor', miss, 'bad', bad, 'cards.json', len(js) // 1024, 'KB')
