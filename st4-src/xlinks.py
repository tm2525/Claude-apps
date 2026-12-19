"""Turn written cross-references ("Thoracic 7", "Cardiac 13, "Bleeding after cardiac surgery"",
"Cheat sheet 21", "Emergencies 2", "cheat sheets k7, k14") into links to that page or section."""
import re, html as H

PREFIX = {'thoracic': 't', 'cardiac': 'c', 'congenital': 'g', 'cheat sheet': 'k', 'cheat sheets': 'k',
          'emergencies': 'em', 'emergency': 'em'}
SKIP = {'a', 'script', 'style', 'svg', 'h1', 'h2', 'h3', 'h4', 'summary', 'button', 'textarea', 'title', 'select', 'option', 'nav', 'code'}
Q = r'(?:"|&quot;|“|&#34;)'
QE = r'(?:"|&quot;|”|&#34;)'
NUM = r'(\d{1,2})(?![\d.,]\d|\s*(?:%|mm|cm|ml|mL|min|h\b|hours|days|weeks|months|years|kg|mg|°))'
MAIN = re.compile(
    r'\b(Thoracic|Cardiac|Congenital|Cheat sheets?|Emergenc(?:y|ies))( tab)? ' + NUM +
    r'((?:(?:, | and |, and )\d{1,2}(?![\d.,]\d|\s*(?:%|mm|cm|ml|min|h\b|days|weeks|months|years)))*)'
    r'(?:(, |,? \(|: |, section )' + Q + r'([^"”<]{3,200}?)' + QE + r')?')
KLIST = re.compile(r'\b([Cc]heat sheets?) (k\d{1,2}(?:(?:, | and |, and )k\d{1,2})*)\b')


STOP = set("""the and for with from that this into are was were have has not but its their after before about over under than then when which what where while there these those also only more most less some each other such been being both between above below within without upon onto per via vs versus use used using see seen detail details detailed full notes note section sections tab page cardiac thoracic congenital cheat sheet sheets emergencies surgery surgical patient patients guideline guidelines recommendation recommendations evidence trial trials review summary summarised covered given here below above part chapter chapters book atlas tsra primer source sources drawn additions update updates current position checked""".split())


def words(t):
    return {w for w in re.findall(r'[a-z][a-z0-9-]{2,}', norm(t)) if w not in STOP}


def norm(t):
    return re.sub(r'[^a-z0-9]+', ' ', H.unescape(re.sub(r'<[^>]+>', '', t)).lower()).strip()


def link_all(page, slugs):
    """page: full HTML. slugs: set of existing page slugs."""
    heads = {}
    for hid, text in re.findall(r'<h[1-4] id="([^"]+)"[^>]*>(.*?)</h[1-4]>', page, re.S):
        heads.setdefault(hid.split('--')[0], []).append((norm(text), hid))

    def find_head(slug, title):
        t = norm(title)
        if not t:
            return ''
        hs = heads.get(slug, [])
        for n, hid in hs:
            if n == t:
                return hid
        for n, hid in hs:
            if n.startswith(t) or t.startswith(n) and len(n) > 8:
                return hid
        for n, hid in hs:
            if t in n:
                return hid
        return ''

    hwords = {sl: [(words(n), hid) for n, hid in hs] for sl, hs in heads.items()}

    def guess(slug, ctx):
        hs = hwords.get(slug, [])
        if not hs or not ctx:
            return ''
        df = {}
        for ws, _ in hs:
            for w in ws:
                df[w] = df.get(w, 0) + 1
        best, bh = 0, ''
        for ws, hid in hs:
            if hid.endswith('--references') or hid.endswith('--additions'):
                continue
            sh = ws & ctx
            sc = sum(1.0 if df[w] == 1 else 0.5 for w in sh)
            if sc > best:
                best, bh = sc, hid
        if best >= 1.5 or (best >= 1 and any(len(w) >= 8 for w in (hwords and [x for x in ctx if len(x) >= 8]) if w in dict.fromkeys(h for ws, hh in hs if hh == bh for h in ws))):
            return bh
        return ''

    state = {'head': '', 'text': ''}

    def a(slug, hid, text):
        href = '#' + slug + ('/' + hid if hid else '')
        return '<a class="xref" href="%s">%s</a>' % (href, text)

    count = [0, 0, 0]

    def sub_main(m):
        word, tab, n, rest, sep, title = m.group(1), m.group(2) or '', m.group(3), m.group(4) or '', m.group(5), m.group(6)
        pre = PREFIX[word.lower()]
        slug = pre + n
        if slug not in slugs:
            return m.group(0)
        count[0] += 1
        st_ = m.start(0)
        ctx = words(state['head'] + ' ' + state['text'][max(0, st_ - 220):m.end(0) + 60]) if not title else set()
        g = guess(slug, ctx) if ctx else ''
        if g:
            count[2] += 1
        out = a(slug, g, word + tab + ' ' + n)
        def sub_rest(r):
            s2 = pre + r.group(2)
            return r.group(1) + (a(s2, '', r.group(2)) if s2 in slugs else r.group(2))
        out += re.sub(r'(, | and |, and )(\d{1,2})', sub_rest, rest)
        if title:
            hid = find_head(slug, title)
            quoted = m.group(0)[m.end(5) - m.start(0):]
            out += sep + (a(slug, hid, quoted) if hid else quoted)
            if hid:
                count[1] += 1
        return out

    def sub_k(m):
        def one(r):
            s = r.group(0)
            return a(s, '', s) if s in slugs else s
        count[0] += 1
        return m.group(1) + ' ' + re.sub(r'k\d{1,2}', one, m.group(2))

    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>|<!--.*?-->|<[^>]+>)', page, flags=re.S)
    stack = []
    for i, p in enumerate(parts):
        if not p:
            continue
        if p[0] == '<':
            if p.startswith(('<script', '<style', '<svg', '<!--')):
                continue
            mt = re.match(r'<(/?)([a-zA-Z0-9]+)', p)
            if mt and not mt.group(1) and mt.group(2).lower() in ('h2', 'h3'):
                j = i + 1
                txt = ''
                while j < len(parts) and not parts[j].startswith('</h'):
                    if not parts[j].startswith('<'):
                        txt += parts[j]
                    j += 1
                state['head'] = txt
            if mt:
                tag = mt.group(2).lower()
                if tag in SKIP:
                    if mt.group(1):
                        if tag in stack:
                            while stack and stack.pop() != tag:
                                pass
                    elif not p.endswith('/>'):
                        stack.append(tag)
            continue
        if stack:
            continue
        if not re.search(r'Thoracic|Cardiac|Congenital|[Cc]heat sheet|Emergenc', p):
            continue
        state['text'] = p
        p = MAIN.sub(sub_main, p)
        p = KLIST.sub(sub_k, p)
        parts[i] = p
    return ''.join(parts), count
