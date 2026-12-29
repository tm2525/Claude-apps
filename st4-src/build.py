#!/usr/bin/env python3
"""Build the st4 notes app.

  python3 st4-src/build.py            (run from the repository root)

Inputs
  st4-src/content/<slug>.html   topic pages exported from the Claude doc (HTML fragments)
  st4-src/md/<slug>.md          topic pages written as markdown; '!fig name | caption' places a drawing from figs.py
  st4-src/md/<slug>add.md       markdown appended to an existing content page
  st4/img/                      raster figures used by the content pages
Output
  st4/index.html, st4/sw.js, st4/manifest.webmanifest
"""
import hashlib, json, os, re, sys
from html import escape
import markdown
from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'st4')
sys.path.insert(0, HERE)
import figs  # noqa: E402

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


BUILD_DATE, BUILD_NO = _stamp('st4')

# slug, title, kind   (kind: topic | course | digest | ref | new)
SECTIONS = [
    ('thoracic', 'Thoracic', [
        ('t1', 'Nodules, diagnosis and staging', 'topic'), ('t2', 'Fitness and surgery', 'topic'),
        ('t3', 'SABR and chemoradiotherapy', 'topic'), ('t4', 'Systemic therapy', 'topic'),
        ('t5', 'Small-cell, mediastinum, endocrine', 'topic'), ('t6', 'Guidelines and evidence', 'topic'),
        ('t7', 'Perioperative and emergencies', 'topic'), ('t8', 'MDT cases and teaching points', 'topic'),
        ('t9', 'Operative technique', 'topic'), ('t11', 'Pleura', 'new'), ('t12', 'Airway', 'new'),
        ('t13', 'Chest wall and diaphragm', 'new'), ('t14', 'Emphysema and lung transplantation', 'new'),
        ('t15', 'Cardiothoracic trauma', 'new'), ('t16', 'Trials and staging update', 'new'),
        ('t17', 'Lung function, resection complications, infection', 'new'),
        ('t18', 'Oesophagus', 'new'), ('t19', 'Benign and other thoracic conditions', 'new'),
        ('t10', 'TSRA Primer: thoracic', 'digest'), ('archlung', 'Archive: lung cancer advanced', 'digest'), ('thoracic', 'Course day notes', 'course')]),
    ('cardiac', 'Cardiac', [
        ('c1', 'Mitral valve', 'topic'), ('c2', 'Tricuspid valve', 'topic'), ('c3', 'Pulmonary valve', 'topic'),
        ('c4', 'Aortic valve', 'topic'), ('c5', 'Coronary surgery', 'topic'), ('c6', 'Aorta', 'topic'),
        ('c7', 'AF surgery', 'topic'), ('c8', 'Endocarditis', 'topic'), ('c9', 'TOE and CT', 'topic'),
        ('c10', 'Perioperative and safety', 'topic'), ('c11', 'Redo cardiac surgery', 'topic'),
        ('c14', 'Bypass and myocardial protection', 'new'),
        ('c15', 'Circulatory support and heart transplantation', 'new'),
        ('c16', 'Pericardium, tumours and pulmonary embolism', 'new'),
        ('c17', 'Critical care after cardiac surgery', 'new'),
        ('c18', 'Heart failure surgery and rhythm devices', 'new'),
        ('c19', 'Surgical anatomy, physiology and haemodynamics', 'new'),
        ('c20', 'Transcatheter and minimally invasive surgery', 'new'),
        ('c12', 'TSRA Primer: adult cardiac', 'digest'), ('archcardiac', 'Archive: cardiac advanced', 'digest'), ('archecho', 'Archive: echo and CT thresholds', 'digest'), ('c13', 'TSRA Primer: critical care', 'digest'),
        ('cardiac', 'Course day notes', 'course')]),
    ('congenital', 'Congenital', [
        ('g1', 'Guidelines and trials', 'topic'), ('g2', 'Lesions and operations', 'topic'),
        ('g3', 'Adult congenital', 'topic'), ('g4', 'Perioperative and transition', 'topic'),
        ('g5', 'Core principles', 'topic'), ('g6', 'Anatomy and physiology', 'topic'),
        ('g8', 'Embryology, physiology, palliation', 'new'), ('g9', 'Shunt lesions and septal defects', 'new'),
        ('g10', 'Arch and left heart obstruction', 'new'), ('g11', 'Right heart and conotruncal lesions', 'new'),
        ('g12', 'Venous, single ventricle and coronary anomalies', 'new'), ('g13', 'Paediatric support and intensive care', 'new'),
        ('congfigs', 'Source figures (text)', 'digest'), ('archcong', 'Archive: congenital advanced', 'digest'),
        ('congenital', 'Course day notes', 'course')]),
    ('cards', 'Cheat sheets', [
        ('k1', 'Echo and valve numbers', 'card'), ('k2', 'Aorta numbers', 'card'),
        ('k3', 'Haemodynamics and ICU', 'card'), ('k4', 'Bypass, perfusion and bleeding', 'card'),
        ('k5', 'Lung resection fitness', 'card'), ('k6', 'Lung cancer staging and treatment', 'card'),
        ('k7', 'Pleura, drains and thoracic emergencies', 'card'), ('k8', 'Oesophagus, mediastinum and airway', 'card'),
        ('k9', 'Transplant and mechanical support', 'card'), ('k10', 'Coronary and congenital numbers', 'card'),
        ('k11', 'Classifications and eponyms', 'card'), ('k12', 'Scores, statistics and professional', 'card'),
        ('k13', 'Drugs and doses', 'card'), ('k14', 'Resuscitation and arrest after surgery', 'card'),
        ('k15', 'Endocarditis', 'card'), ('k16', 'AF, pacing and devices', 'card'),
        ('k17', 'Pericardium, PE and pulmonary hypertension', 'card'), ('k18', 'Trauma', 'card'),
        ('k19', 'Heart failure, cardiomyopathy and ischaemic valve', 'card'), ('k20', 'The 9 critical conditions', 'card'),
        ('k21', 'The 8 index procedures', 'card'), ('k22', 'Anatomy facts and numbers', 'card'),
        ('k23', 'Landmark trials in one line', 'card'), ('k24', 'Imaging thresholds: CT, TOE and nuclear', 'card'),
        ('fc1', 'Flashcards: angiography and pressure wire', 'card'), ('fc2', 'Flashcards: aortic root and ascending', 'card'),
        ('fc3', 'Flashcards: endocarditis surgery timing', 'card'),
        ('k25', 'Scores: cardiac and valve', 'card'), ('k26', 'Scores: thoracic, ICU and general', 'card'), ('k27', 'Reading investigations: two-minute cards', 'card'), ('k28', 'Coming off bypass: checks', 'card'), ('k29', 'Heparin and protamine problems', 'card')]),
    ('calc', 'Calculators', [
        ('xc', 'Cardiac calculators', 'calc'), ('xt', 'Thoracic calculators', 'calc'), ('xi', 'ICU and general calculators', 'calc')]),
    ('emerg', 'Emergencies', [
        ('em1', 'Airway emergencies', 'card'), ('em2', 'Chest emergencies', 'card'), ('em3', 'Cardiothoracic emergencies', 'card')]),
    ('ref', 'Reference', [
        ('start', 'Start here', 'ref'), ('frcs', 'FRCS syllabus map', 'ref'), ('handbook', 'Society handbook', 'ref'), ('guidecheck', 'Guideline check', 'ref'), ('trials', 'Trials index', 'ref'),
        ('viva', 'Viva points', 'ref'), ('figures', 'Figure gallery', 'ref'), ('refs', 'References A to Z', 'ref'), ('flagged', 'Flagged sections', 'ref')]),
]
CRITICAL = [('Aortic dissection', 'c6'), ('Stridor', 't12'), ('Tension pneumothorax', 't11'),
            ('Cardiac tamponade', 'c16'), ('Acute haemothorax', 't15'), ('Low cardiac output', 'c17'),
            ('Endocarditis', 'c8'), ('Respiratory failure after thoracic surgery', 't17'),
            ('Myocardial ischaemia', 'c5')]
INDEX_PROC = [('Coronary bypass', 'c5'), ('Aortic valve replacement', 'c4'), ('Mitral valve replacement', 'c1'),
              ('Anatomical lung resection', 't9'), ('Empyema: decortication', 't11'),
              ('Pneumothorax surgery', 't11'), ('Mediastinal resection', 't5')]


CALC_PAGES = {'cardiac': 'xc', 'thoracic': 'xt', 'icu': 'xi'}


def load_calcs():
    import glob
    out = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'calcs', '*', '*.json'))):
        sp = json.load(open(f, encoding='utf-8'))
        sp.setdefault('group', os.path.basename(os.path.dirname(f)))
        out[sp['id']] = sp
    return out


CALCS = None


def calc_href(cid):
    sp = CALCS.get(cid)
    if not sp:
        return None
    pg = CALC_PAGES.get(sp['group'], 'xi')
    return f'#{pg}/{pg}--{kebab(sp["title"])}', sp['title']


def calc_pages():
    leads = {'cardiac': 'Cardiac surgical risk, valve, rhythm and support scores.',
             'thoracic': 'Lung resection risk, nodules, pleura and chest trauma.',
             'icu': 'Organ failure, sepsis, VTE, liver and general tools.'}
    pages = {}
    for grp, pg in CALC_PAGES.items():
        specs = sorted([s for s in CALCS.values() if s['group'] == grp], key=lambda s: (s.get('order', 99), s['title'].lower()))
        body = ''
        for sp in specs:
            b = f'<p>{escape(sp.get("what", ""))}</p><div class="calc" data-calc="{escape(sp["id"])}"></div>'
            if sp.get('notes'):
                b += f'<p class="cnote">{escape(sp["notes"])}</p>'
            if sp.get('source'):
                v = f' ({escape(sp["verified"])})' if sp.get('verified') else ''
                b += f'<p class="src">Source: {escape(sp["source"])}{v}</p>'
            body += sec_html(pg, sp['title'], b)
        pages[pg] = (f'<h1 id="{pg}--top">{escape(dict(CALC_TITLES)[pg])}</h1><div class="lead"><p>{leads[grp]} '
                     'Tick or enter each item; the result updates as you go. Tap Example to load the worked example from the source. '
                     'Revision tool: check a number against the official calculator before using it clinically.</p></div>'
                     f'<div class="grp">{len(specs)} calculators</div>{body}')
    return pages


CALC_TITLES = [('xc', 'Cardiac calculators'), ('xt', 'Thoracic calculators'), ('xi', 'ICU and general calculators')]


def kebab(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:70]


_FIT = None


def fit_text(name, svg):
    """Squeeze the few labels that a render check found wider than their box (figfit.json: name -> {text: width})."""
    global _FIT
    if _FIT is None:
        p = os.path.join(HERE, 'figfit.json')
        import json
        _FIT = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
    for t, w in _FIT.get(name, {}).items():
        svg = svg.replace('>' + escape(t) + '</text>', f' textLength="{w}" lengthAdjust="spacingAndGlyphs">' + escape(t) + '</text>')
    return svg


def fig_html(name, cap):
    return f'<figure class="svgfig" data-fig="{name}">{fit_text(name, figs.FIGS[name]())}<figcaption>{escape(cap)}</figcaption></figure>'


LISTLINE = re.compile(r'^( *)([-*+]|\d{1,2}\.) +(?=\S)')


def fix_lists(text):
    """The notes are written with lists straight under their lead-in line and with 2 or 3 space nesting.
    The converter needs a blank line before a list and 4 spaces per level, or the items run together as text."""
    out, kind, unit, code = [], None, 0, False      # kind: None, 'p', 'ul' or 'ol' for the block we are in
    listing = None                                  # kind of the last list, kept across blank lines
    for ln in text.split('\n'):
        if ln.startswith('```'):
            code = not code
        m = None if code else LISTLINE.match(ln)
        if not ln.strip():
            kind = None
        elif m:
            ind, k = len(m.group(1)), 'ol' if m.group(2)[0].isdigit() else 'ul'
            if ind == 0:
                if kind == 'p' or (kind in ('ul', 'ol') and kind != k):
                    out.append('')
                kind = listing = k
                unit = 0
            elif listing:
                unit = unit or ind
                ln = ' ' * (4 * max(1, round(ind / unit))) + ln.lstrip()
                kind = kind or listing
        elif kind is None:
            kind = 'p'
            if not ln.startswith(' '):
                listing = None
        out.append(ln)
    return '\n'.join(out)


def md_to_sections(slug, text):
    """Markdown -> (title, intro_html, [(h2 text, body html)])"""
    toks = {}

    def fig(m):
        k = f'FIGTOKEN{len(toks)}X'
        toks[k] = fig_html(m.group(1).strip(), m.group(2).strip())
        return '\n' + k + '\n'
    text = re.sub(r'^!fig\s+(\w+)\s*\|\s*(.+)$', fig, text, flags=re.M)

    def calcgo(m):
        r = calc_href(m.group(1).strip())
        if not r:
            return ''
        k = f'FIGTOKEN{len(toks)}X'
        toks[k] = f'<p class="calcgo"><a class="clink2" href="{r[0]}">Open the {escape(r[1])} calculator →</a></p>'
        return '\n' + k + '\n'
    text = re.sub(r'^!calc\s+(\w+)\s*$', calcgo, text, flags=re.M)
    text = re.sub(r'^(\d+\. .*)\n(- )', r'\1\n\n\2', text, flags=re.M)
    # a table needs a blank line before its header row, or it prints as raw text
    text = re.sub(r'^((?!\s*\|).*\S.*)\n(\|.*\|[ \t]*\n\|[ :|-]+\|[ \t]*$)', r'\1\n\n\2', text, flags=re.M)
    text = fix_lists(text)
    html = markdown.markdown(text, extensions=['tables', 'sane_lists'])
    for k, v in toks.items():
        html = html.replace(f'<p>{k}</p>', v)
    html = html.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
    html = re.sub(r'<p>(Sources?: )', r'<p class="src">\1', html)
    soup = BeautifulSoup(html, 'lxml').body
    title, intro, secs, cur = '', [], [], None
    for el in list(soup.children):
        if getattr(el, 'name', None) == 'h1':
            title = el.get_text()
        elif getattr(el, 'name', None) == 'h2':
            cur = [el.get_text(), []]
            secs.append(cur)
        elif cur is None:
            intro.append(str(el))
        else:
            if getattr(el, 'name', None) == 'h3':
                el['id'] = f'{slug}--{kebab(cur[0])}-{kebab(el.get_text())}'
            cur[1].append(str(el))
    return title, ''.join(intro), [(a, ''.join(b)) for a, b in secs]


def sec_html(slug, h, body):
    return (f'<details class="sec"><summary><h2 id="{slug}--{kebab(h)}">{escape(h)}</h2><small></small></summary>'
            f'<div class="secb">{body}</div></details>')


def load_pages():
    pages = {}
    cdir = os.path.join(HERE, 'content')
    for f in sorted(os.listdir(cdir)):
        if f.endswith('.html'):
            pages[f[:-5]] = open(os.path.join(cdir, f), encoding='utf-8').read()
    mdir = os.path.join(HERE, 'md')
    for f in sorted(os.listdir(mdir)):
        if not f.endswith('.md'):
            continue
        slug = f[:-3]
        text = open(os.path.join(mdir, f), encoding='utf-8').read()
        if slug.endswith('add'):
            base = slug[:-4] if slug.endswith(('zadd', 'yadd')) else slug[:-3]
            _, intro, secs = md_to_sections(base, text)
            add = ''.join(sec_html(base, h, b) for h, b in secs)
            pages[base] = pages[base] + f'<div class="grp">Added 25 December 2026</div>' + intro + add
        else:
            title, intro, secs = md_to_sections(slug, text)
            body = ''.join(sec_html(slug, h, b) for h, b in secs)
            pages[slug] = (f'<h1 id="{slug}--top">{escape(title)}</h1><div class="lead">{intro}</div>'
                           f'<div class="grp">Notes</div>{body}')
    return pages


def block_html(r):
    if 'fig' in r:
        return fig_html(r['fig'], r['caption'])
    h = markdown.markdown(fix_lists(re.sub(r'^((?!\s*\|).*\S.*)\n(\|.*\|[ \t]*\n\|[ :|-]+\|[ \t]*$)', r'\1\n\n\2', r['md'], flags=re.M)), extensions=['tables', 'sane_lists'])
    h = h.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
    h = re.sub(r'<p>(Sources?: )', r'<p class="src">\1', h)
    return '<div class="addtab">' + h + '</div>'


def place_figures(pages):
    """Insert drawings listed in placements/*.json after the first block whose text contains the anchor."""
    import json, glob
    from bs4 import BeautifulSoup
    pl = []
    for f in sorted(glob.glob(os.path.join(HERE, 'placements', '*.json'))):
        pl += json.load(open(f, encoding='utf-8'))
    by = {}
    for r in pl:
        by.setdefault(r['slug'], []).append(r)
    missed = []
    for slug, rs in by.items():
        if slug not in pages:
            missed += [r.get('fig', 'table') for r in rs]
            continue
        soup = BeautifulSoup(pages[slug], 'html.parser')
        for r in rs:
            if 'h2' in r:  # whole-section placement: after the first block of the section with this heading
                want = ' '.join(r['h2'].split())
                h = next((x for x in soup.find_all('h2') if ' '.join(x.get_text(' ').split()) == want), None)
                box_ = None
                if h is not None:
                    sm = h.find_parent('summary')
                    box_ = (sm or h).find_next_sibling('div') if sm is not None else None
                new = BeautifulSoup(block_html(r), 'html.parser')
                if h is None:
                    missed.append(r.get('fig', '?') + ' @ ' + want[:40])
                elif box_ is not None and r.get('end'):
                    box_.append(new)
                elif box_ is None:
                    p1 = h.find_next_sibling()
                    (p1 if p1 is not None and p1.name == 'p' else h).insert_after(new)
                else:
                    p1 = box_.find(True, recursive=False)
                    if p1 is not None and p1.name in ('p', 'blockquote'):
                        p1.insert_after(new)
                    else:
                        box_.insert(0, new)
                continue
            anchor = ' '.join(r['anchor'].split())
            hit = None
            for el in soup.find_all(['p', 'li', 'h3', 'h2', 'td', 'th']):
                if anchor in ' '.join(el.get_text(' ').split()):
                    hit = el
                    break
            if hit is None:
                missed.append(r.get('fig', 'table: ' + r['anchor'][:30]))
                continue
            blk = hit
            if blk.name in ('li',):
                blk = blk.find_parent(['ul', 'ol']) or blk
            if blk.name in ('td', 'th'):
                blk = blk.find_parent('table') or blk
                if blk.parent is not None and 'tw' in (blk.parent.get('class') or []):
                    blk = blk.parent
            if blk.name == 'h2':
                blk = blk.find_parent('summary') or blk
                sec = blk.find_next_sibling('div')
                if sec is not None:
                    sec.insert(0, BeautifulSoup(block_html(r), 'html.parser'))
                    continue
            blk.insert_after(BeautifulSoup(block_html(r), 'html.parser'))
        pages[slug] = str(soup)
    if missed:
        print('placement anchors not found:', ', '.join(missed))


def harvest(pages, titles):
    """Build the trials index, viva page and figure gallery from every page."""
    trials, viva, gallery = [], [], []
    for slug, html in pages.items():
        soup = BeautifulSoup(html, 'lxml')
        last = {'id': '', 'text': ''}
        for el in soup.find_all(['h2', 'h3', 'table', 'figure']):
            if el.name in ('h2', 'h3'):
                if el.get('id'):
                    last = {'id': el['id'], 'text': el.get_text(' ', strip=True)}
                if 'viva' in el.get_text().lower():
                    det = el.find_parent('details')
                    if det and el.name == 'h2':
                        body = det.find('div', class_='secb')
                        inner = body.decode_contents() if body else ''
                    else:
                        parts = []
                        for sib in el.next_siblings:
                            if getattr(sib, 'name', None) in ('h2', 'h3'):
                                break
                            parts.append(str(sib))
                        inner = ''.join(parts)
                    if inner.strip():
                        viva.append((slug, el.get('id', ''), inner))
            elif el.name == 'table':
                th = el.find(['th', 'td'])
                first = th.get_text(' ', strip=True).lower() if th else ''
                if first.startswith('trial') or first.startswith('study'):
                    trials.append((slug, last['id'], last['text'], str(el)))
            else:
                cap = el.find('figcaption')
                img = el.find('img')
                svg = el.find('svg')
                thumb = f'<img loading="lazy" src="{img["src"]}" alt="">' if img else (str(svg) if svg else '')
                if thumb:
                    gallery.append((slug, last['id'], cap.get_text(' ', strip=True) if cap else '', thumb))
    def link(slug, hid, text):
        return f'<a class="back" href="#{slug}{"/" + hid if hid else ""}">{escape(titles[slug])}{" › " + escape(text) if text else ""}</a>'
    t = ('<h1>Trials index</h1><div class="lead"><p>Every table in the notes whose first column is a trial or study, '
         f'gathered in one place: {len(trials)} tables. Tap the blue line to open the source section. '
         'How each figure was checked is stated in that section.</p></div>')
    cur = None
    for slug, hid, text, table in trials:
        if slug != cur:
            t += f'<div class="grp">{escape(titles[slug])}</div>'
            cur = slug
        t += link(slug, hid, text) + f'<div class="tw">{table}</div>'
    v = ('<h1>Viva points</h1><div class="lead"><p>The viva point lists from every topic. '
         'Cover the page and answer aloud before opening a topic.</p></div>')
    for slug, hid, inner in viva:
        v += (f'<details class="sec"><summary><h2 id="viva--{slug}-{kebab(hid)[-30:]}">{escape(titles[slug])}</h2><small></small></summary>'
              f'<div class="secb">{inner}{link(slug, hid, "open the topic")}</div></details>')
    g = (f'<h1>Figure gallery</h1><div class="lead"><p>All {len(gallery)} figures. Tap one to open its section.</p></div>'
         '<div class="gal">')
    for slug, hid, cap, thumb in gallery:
        g += (f'<a class="gi" href="#{slug}{"/" + hid if hid else ""}"><div class="gt">{thumb}</div>'
              f'<span><b>{escape(titles[slug])}</b>{escape(cap[:110])}</span></a>')
    g += '</div>'
    return t, v, g, len(trials), len(viva), len(gallery)


def own_ids(page):
    """Give every drawing its own ids. Shared ids resolve to the first drawing in the page; when that one is on a
    hidden tab, browsers draw nothing for arrowheads and clips in all the others."""
    n = [0]

    def one(m):
        g = m.group(0)
        n[0] += 1
        if 'url(#ah)' not in g:
            g = re.sub(r'<defs><marker\b[^>]*\bid="ah".*?</marker></defs>', '', g, count=1, flags=re.S)
        for i in set(re.findall(r'\bid="([^"]+)"', g)):
            if f'#{i})' in g or f'"#{i}"' in g:
                k = f'{i}_{n[0]}'
                g = g.replace(f'id="{i}"', f'id="{k}"').replace(f'(#{i})', f'(#{k})').replace(f'"#{i}"', f'"#{k}"')
        return g
    return re.sub(r'<svg\b.*?</svg>', one, page, flags=re.S)


def main():
    global CALCS
    CALCS = load_calcs()
    pages = load_pages()
    pages.update(calc_pages())
    place_figures(pages)
    titles, group = {}, {}
    for g, gname, items in SECTIONS:
        for slug, title, kind in items:
            titles[slug] = title
            group[slug] = g
    import refs as _refs
    pages, _refhtml, _nrefs = _refs.build(pages, titles, skip=('start', 'frcs', 'handbook', 'trials', 'viva', 'figures', 'flagged', 'refs'), cards=[s for g, gn, it in SECTIONS for s, t, k in it if k == 'card'])
    pages['refs'] = _refhtml
    print('references', _nrefs)
    missing = [s for s in titles if s not in pages and s not in ('trials', 'viva', 'figures', 'flagged')]
    assert not missing, missing
    # tidy every page: lazy images, section counts
    meta = {}
    for slug in list(pages):
        html = pages[slug].replace('<img ', '<img loading="lazy" ')
        html = re.sub(r'<div class="tools">.*?</div>', '', html, flags=re.S)
        pages[slug] = html
        meta[slug] = (html.count('<details class="sec"'), html.count('<figure'))
    t, v, g, nt, nv, ng = harvest(pages, titles)
    pages['trials'], pages['viva'], pages['figures'] = t, v, g
    pages['flagged'] = ('<h1>Flagged sections</h1><div class="lead"><p>Sections you have starred for another look. '
                        'Stars are kept on this device only.</p></div><div id="flaglist"></div>')
    meta['trials'], meta['viva'], meta['figures'], meta['flagged'] = (nt, 0), (nv, 0), (0, ng), (0, 0)

    # navigation and home
    nav = '<a class="nav home" href="#home" data-slug="home">Home</a>'
    home = ''
    for gk, gname, items in SECTIONS:
        nav += f'<div class="navg" data-g="{gk}"><i></i>{gname}</div><div class="navl" data-g="{gk}">'
        tiles = ''
        n = 0
        for slug, title, kind in items:
            if kind in ('topic', 'new', 'digest'):
                n += 1
            badge = {'new': '<em class="new">new</em>', 'digest': '<em>digest</em>', 'course': '<em>course</em>'}.get(kind, '')
            nav += f'<a class="nav" href="#{slug}" data-slug="{slug}" data-g="{gk}">{escape(title)}{badge}</a>'
            ns, nf = meta.get(slug, (0, 0))
            bits = []
            if ns:
                bits.append(f'{ns} {"tables" if slug == "trials" else "sections"}')
            if nf:
                bits.append(f'{nf} figures')
            tiles += (f'<a class="tile" href="#{slug}" data-slug="{slug}"><b>{escape(title)}</b>'
                      f'<span>{" · ".join(bits)}</span>{badge}<i class="tick"></i></a>')
        nav += '</div>'
        home += (f'<section class="hsec" data-g="{gk}"><div class="hh"><h2>{gname}</h2>'
                 f'<span class="prog" data-g="{gk}"></span></div><div class="tiles">{tiles}</div></section>')
    crit = ''.join(f'<a href="#{s}">{escape(n)}</a>' for n, s in CRITICAL)
    idxp = ''.join(f'<a href="#{s}">{escape(n)}</a>' for n, s in INDEX_PROC)
    total_secs = sum(a for s, (a, b) in meta.items() if s not in ('trials', 'viva'))
    home = (f'<div class="hero"><p class="kick">FRCS (C-Th) revision · update {BUILD_NO} · {BUILD_DATE}</p>'
            '<h1>Cardiothoracic surgery notes</h1>'
            f'<p>{len(titles) - 5} topics, {total_secs} sections and {ng} figures, each tied to its source. '
            'Search everything from the bar above, or start from a list below.</p>'
            '<a id="resume" class="resume" hidden></a></div>'
            f'<div class="quick crit"><h3>Critical conditions</h3><div>{crit}</div></div>'
            f'<div class="quick"><h3>Index procedures</h3><div>{idxp}</div></div>' + home +
            '<p class="src">Each section says where it came from: read from the guideline or paper, taken from a textbook chapter, '
            'as taught on the course, or from memory. Personal revision notes, not clinical guidance.</p>')

    secs = f'<section id="tab-home" data-slug="home" data-title="Home" data-g="home" hidden>{home}</section>'
    for slug in titles:
        gk = group[slug]
        gname = dict((a, b) for a, b, c in SECTIONS)[gk]
        head = (f'<div class="phead"><span class="crumb"><a href="#home">Home</a> › {gname}</span>'
                f'<div class="pt"><button class="xall" data-o="1">Open all</button><button class="xall" data-o="0">Close all</button>'
                f'<button class="rev" data-slug="{slug}">Mark as revised</button></div></div><div class="chips"></div>')
        secs += (f'<section id="tab-{slug}" data-slug="{slug}" data-title="{escape(titles[slug])}" data-g="{gk}" hidden>'
                 f'{head}{pages[slug]}</section>')

    import xlinks
    secs, _xc = xlinks.link_all(secs, set(titles))
    print('cross-references linked:', _xc[0], 'exact sections:', _xc[1], 'guessed sections:', _xc[2])
    import angiolinks
    secs = angiolinks.add(secs)
    tpl = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
    tpl = tpl.replace('{{CALCS}}', json.dumps(CALCS, ensure_ascii=False).replace('</', '<\\/'))
    page = tpl.replace('{{NAV}}', nav).replace('{{SECTIONS}}', own_ids(secs)).replace('{{BUILD}}', BUILD_DATE)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)

    assets = ['./', 'index.html', 'manifest.webmanifest', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png']
    assets += ['img/' + f for f in sorted(os.listdir(os.path.join(OUT, 'img')))]
    h = hashlib.sha1(page.encode()).hexdigest()[:10]
    sw = ("const CACHE='st4-" + h + "';\nconst ASSETS=" + json.dumps(assets) + ";\n" +
          "self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(CACHE).then(c=>Promise.all(ASSETS.map(a=>c.add(a).catch(()=>{})))))});\n"
          "self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('st4-')&&x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});\n"
          "self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url);if(u.origin!==location.origin)return;"
          "if(e.request.mode==='navigate'){e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(CACHE).then(x=>x.put('index.html',c));return r}).catch(()=>caches.match('index.html')));return}"
          "e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(n=>{const c=n.clone();caches.open(CACHE).then(x=>x.put(e.request,c));return n})))});\n")
    open(os.path.join(OUT, 'sw.js'), 'w').write(sw)
    # second copy of the same build at a new address: /frcs/
    import shutil
    out2 = os.path.join(ROOT, 'frcs')
    shutil.rmtree(out2, ignore_errors=True)
    shutil.copytree(OUT, out2)
    sw2 = open(os.path.join(out2, 'sw.js')).read().replace("x.startsWith('st4-')", "x.startsWith('frcs-')")
    sw2 = sw2.replace("const CACHE='", "const CACHE='frcs-", 1)
    open(os.path.join(out2, 'sw.js'), 'w').write(sw2)
    print('pages', len(titles), 'sections', total_secs, 'figures', ng, 'trial tables', nt, 'viva lists', nv,
          'bytes', len(page), 'cache', h)


if __name__ == '__main__':
    main()
