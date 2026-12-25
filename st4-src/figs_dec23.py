"""Drawings added 23 December 2026: sections that had none, and the new topics. All original schematics."""
import textwrap
from figs import svg, T, box, arrow, line, bars, W  # noqa: F401


def _wrap(lines, n):
    out = []
    for s in ([lines] if isinstance(lines, str) else lines):
        out += textwrap.wrap(s, n) or ['']
    return out


def _cards(title, items, cols=3, y0=0, x0=10, width=None, cw=None):
    """Grid of titled boxes with wrapped text; returns (bottom y, svg)."""
    width = width or W - 20
    gap = 12
    w = (width - gap * (cols - 1)) / cols
    n = int((w - 16) / (cw or 6.35))
    b, y = '', y0
    if title:
        b += T(x0 + 2, y + 20, title, 'f-h', 'start')
        y += 32
    for r in range(0, len(items), cols):
        row = items[r:r + cols]
        wr = [(_wrap(h, int((w - 14) / 7.7)), _wrap(s, n), c) for h, s, c in row]
        hgt = max(len(h) * 17 + len(s) * 17 for h, s, c in wr) + 20
        for i, (h, s, c) in enumerate(wr):
            x = x0 + i * (w + gap)
            b += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{hgt}" rx="9" class="f-{c}"/>'
            b += T(x + w / 2, y + 20, h, 'f-h') + T(x + w / 2, y + 20 + 17 * len(h), s, 'f-s')
        y += hgt + gap
    return y, b


def _p(d, cls):
    return f'<path d="{d}" class="{cls}"/>'


def _c(x, y, r, cls):
    return f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/>'


def _e(x, y, rx, ry, cls):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" class="{cls}"/>'


def _r(x, y, w, h, cls, rx=4):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>'


# ------------------------------------------------------------ infection and vascular lung lesions
def g23_hydatid_signs():
    b = T(12, 20, 'Lung hydatid cyst: intact, leaking, then emptied', 'f-h', 'start')
    for i, (cap, sub) in enumerate([('Intact', 'Well defined, oval, dense'), ('Crescent', 'Air between the two walls'),
                                    ('Water lily', 'Membrane floats on fluid'), ('Dry cyst', 'Fluid coughed up')]):
        x = 95 + i * 177
        b += _c(x, 110, 66, 'f-b0') + _c(x, 110, 60, 'f-dash')
        if i == 0:
            b += _c(x, 110, 57, 'f-b1') + T(x, 108, ['Clear', 'fluid'], 'f-s')
        if i == 1:
            b += _c(x, 119, 49, 'f-b1') + T(x, 60, 'air', 'f-s') + T(x, 122, 'fluid', 'f-s')
        if i == 2:
            b += _p(f'M{x-57} 122 A57 57 0 0 0 {x+57} 122 Z', 'f-b1')
            b += _p(f'M{x-46} 122 q11 -20 23 0 q11 -24 23 0 q11 -24 23 0 q11 -20 23 0', 'f-cut')
            b += T(x, 84, 'air', 'f-s') + T(x, 148, 'fluid', 'f-s')
        if i == 3:
            b += _p(f'M{x-42} 146 q14 -26 28 -6 q14 -22 28 0 q14 -18 28 6', 'f-cut') + T(x, 92, 'air', 'f-s')
        b += T(x, 198, cap, 'f-h') + T(x, 216, sub, 'f-s')
    b += line(95, 236, 95, 236)
    y, c = _cards(None, [
        ('Outer wall: pericyst', 'The patient\'s own compressed lung. Stays behind after cystotomy; its bronchial openings must be closed.', 'b0'),
        ('Inner membrane: the parasite', 'Must come out whole. Spilled fluid can cause anaphylaxis. Albendazole after surgery to prevent recurrence.', 'warn'),
        ('Rupture into a bronchus', 'Fluid or membrane coughed up (hydatoptysis) in about 7%. On CT it can mimic cancer.', 'b1')], 3, 236)
    return svg(y, b + c)


def g23_capitonnage():
    b = T(12, 20, 'Cystotomy and capitonnage in four steps', 'f-h', 'start')
    cap = [('1 Pack and open', 'Wet packs around; aspirate, then open the pericyst'), ('2 Lift out membrane', 'Remove the whole white membrane'),
           ('3 Close bronchi', 'Fill with saline, inflate, stitch each leak'), ('4 Obliterate', 'Stitches from floor to rim close the cavity')]
    for i, (h, s) in enumerate(cap):
        x = 95 + i * 177
        b += _p(f'M{x-76} 150 Q{x-76} 44 {x} 44 Q{x+76} 44 {x+76} 150 Z', 'f-b0')
        if i < 3:
            b += _p(f'M{x-22} 62 A42 42 0 1 0 {x+22} 62', 'f-b1')
        if i == 0:
            b += _p(f'M{x-20} 70 A35 35 0 1 0 {x+20} 70', 'f-cut') + arrow(x, 34, x, 84)
        if i == 1:
            b += _p(f'M{x-14} 82 q8 -40 14 -44 q10 6 16 44', 'f-cut') + arrow(x, 74, x, 34)
        if i == 2:
            for dx, dy in ((-24, 118), (6, 134), (28, 112)):
                b += _c(x + dx, dy, 5, 'f-warn') + line(x + dx - 7, dy - 7, x + dx + 7, dy + 7, 'f-cut')
        if i == 3:
            for k in range(4):
                yy = 74 + k * 17
                b += _p(f'M{x-20} {yy} q20 13 40 0', 'f-cut')
            b += line(x, 58, x, 140, 'f-dash')
        b += T(x, 172, h, 'f-h') + T(x, 190, _wrap(s, 27), 'f-s')
    y, c = bars([('Any complication', 3.8, 'b1'), ('Prolonged air leak', 4.2, 'b1'), ('Empyema', 4.8, 'warn')], ' times less', 6,
                'With capitonnage against without (12 studies)')
    return svg(232 + y, b + f'<g transform="translate(0 226)">{c}</g>')


def g23_pavm():
    b = T(12, 20, 'Pulmonary arteriovenous malformation: a short cut past the filter', 'f-h', 'start')
    b += _r(20, 60, 90, 60, 'f-b0', 9) + T(65, 86, ['Right', 'heart'], 'f-s')
    b += _r(430, 60, 90, 60, 'f-b1', 9) + T(475, 86, ['Left', 'heart'], 'f-s')
    b += _p('M110 78 C190 40 210 44 250 52', 'f-l') + _p('M300 52 C350 44 370 44 430 78', 'f-l')
    for k in range(4):
        b += _p(f'M250 {46+k*5} C265 {36+k*8} 285 {36+k*8} 300 {46+k*5}', 'f-l')
    b += T(275, 72, 'capillaries: filter and oxygenate', 'f-s')
    b += _p('M110 104 C170 130 200 146 232 146', 'f-vessel') + _e(275, 146, 44, 28, 'f-warn') + _p('M318 146 C360 146 390 130 430 104', 'f-vessel')
    b += T(275, 142, ['Sac: no', 'capillaries'], 'f-s')
    b += T(150, 178, 'feeding artery', 'f-s') + T(404, 178, 'draining vein', 'f-s')
    b += arrow(520, 90, 552, 90) + _r(556, 44, 154, 124, 'f-warn', 9)
    b += T(633, 66, 'To the body', 'f-h') + T(633, 88, ['Clot: stroke', 'Bacteria: brain abscess', 'Low saturation', '(over 1 in 4 have a', 'paradoxical event)'], 'f-s')
    y, c = _cards(None, [
        ('Find', 'Contrast CT or bubble echo. About half of people with HHT have one; most PAVMs are due to HHT.', 'b0'),
        ('Embolise first', 'Every radiologically visible one is referred, even without symptoms. BTS sets no 3 mm rule.', 'ok'),
        ('Surgery', 'Localised, very complex lesion with many tiny feeders, or embolisation has failed. Wedge or segment if possible.', 'b1'),
        ('For life', 'Antibiotics before dental and other procedures; treat iron deficiency; warn about scuba and pregnancy.', 'b0')], 4, 194)
    return svg(y, b + c)


def g23_filament_bacteria():
    b = T(12, 20, 'Two branching bacteria that look like lung cancer', 'f-h', 'start')
    for k, x in enumerate((180, 540)):
        b += _c(x, 92, 58, 'f-b0')
        for dx, dy, r in ((-24, 0, 0), (0, -12, 50), (10, 16, 110)):
            dash = ' stroke-dasharray="4 5"' if k else ''
            b += f'<g transform="translate({x+dx} {92+dy}) rotate({r})"><path d="M-22 0 L22 0 M0 0 L14 -14 M8 0 L22 10" class="f-cut"{dash}/></g>'
    b += T(180, 172, 'Actinomyces', 'f-h') + T(540, 172, 'Nocardia', 'f-h')
    rows = [('Filaments', 'Branching; sulphur granules', 'Branching, beaded, weakly stained'),
            ('Who', 'Often no immune problem; mouth flora', 'Transplant, steroids, low T-cell immunity'),
            ('CT', 'Consolidation 93%, central necrosis 62%', 'Nodules, a third cavitate; effusion in a quarter'),
            ('Always do', 'Exclude cancer: tissue, not culture (1 of 26 grew)', 'Brain imaging even with no symptoms'),
            ('Drug', 'Penicillin or co-amoxiclav, months', 'Co-trimoxazole; 2 to 3 drugs if severe or brain'),
            ('Surgery', 'Cancer not excluded, big haemoptysis, drugs fail', 'Abscess: no diagnosis, or drugs fail')]
    y = 188
    for h, a, c in rows:
        b += _r(10, y, 96, 34, 'f-b0', 6) + T(58, y + 22, h, 'f-h')
        b += _r(112, y, 296, 34, 'f-b1', 6) + T(260, y + 22, a, 'f-s')
        b += _r(414, y, 296, 34, 'f-b1', 6) + T(562, y + 22, c, 'f-s')
        y += 40
    return svg(y + 2, b)


def g23_ntm_surgery():
    y, b = _cards('NTM lung disease: where the operation fits', [
        ('1 Is it disease?', 'Symptoms, plus CT nodules, cavity or bronchiectasis, plus 2 sputum cultures or 1 lavage or biopsy with culture', 'b0'),
        ('2 Drugs', 'MAC: macrolide, ethambutol and a third drug, for 12 months after cultures clear. Cavity: daily, add amikacin early', 'b1'),
        ('3 Ask about surgery', 'Drugs failing, cavity, macrolide resistance, haemoptysis or severe focal bronchiectasis', 'warn')], 3)
    b += arrow(360, y - 8, 360, y + 14)
    y2, c = _cards(None, [
        ('Before', 'Expert MDT. Drugs first to lower the load. Focal disease and enough lung. Albumin over 30 g/L.', 'b0'),
        ('During', 'Dense adhesions, so an extrapleural plane. Lung-sparing resection for focal disease. Cover the stump.', 'b1'),
        ('After', 'Finish the drug course. Fistula rates are high, so watch the stump.', 'ok')], 3, y + 18)
    return svg(y2, b + c)


def g23_cavities():
    b = T(12, 20, 'Four holes in the lung and what each needs', 'f-h', 'start')
    names = [('Abscess', 'Thick wall, air-fluid level', 'Antibiotics. Over 6 cm often fails: drain, then resect', 'b1'),
             ('Aspergilloma', 'Ball moves; air crescent', 'Silent: leave. Bleeding: embolise, then resect if fit', 'b1'),
             ('Invasive mould', 'Immunosuppressed; near vessels', 'Drugs; resect if bleeding or drugs fail', 'warn'),
             ('Mucormycosis', 'Ketoacidosis, neutropenia', 'Amphotericin and urgent wide resection', 'warn')]
    for i, (h, s, t, c) in enumerate(names):
        x = 95 + i * 177
        if i == 0:
            b += _c(x, 92, 54, 'f-b0') + _c(x, 92, 38, 'f-b1') + _p(f'M{x-38} 92 A38 38 0 0 0 {x+38} 92 Z', 'f-warn') + T(x, 80, 'air', 'f-s') + T(x, 114, 'pus', 'f-s')
        if i == 1:
            b += _c(x, 92, 54, 'f-b0') + _c(x, 92, 46, 'f-b1') + _c(x, 105, 30, 'f-warn') + T(x, 109, 'fungus', 'f-s') + T(x, 64, 'air', 'f-s')
        if i == 2:
            b += _c(x, 92, 54, 'f-dash') + _c(x, 92, 32, 'f-warn') + T(x, 96, 'nodule', 'f-s') + _p(f'M{x+20} 40 L{x+58} 144', 'f-vessel')
        if i == 3:
            b += _p(f'M{x-50} 80 q20 -50 60 -34 q46 6 38 46 q4 46 -40 48 q-60 4 -58 -60', 'f-warn') + line(x - 64, 70, x + 64, 124, 'f-dash') + T(x - 4, 74, 'dead tissue', 'f-s')
        b += T(x, 170, h, 'f-h') + T(x, 188, s, 'f-s')
        b += _r(x - 82, 202, 164, 74, f'f-{c}', 8) + T(x, 224, _wrap(t, 25), 'f-s')
    return svg(288, b)


def g23_flowvolume():
    b = T(12, 20, 'Flow-volume loops: where the loop is flat tells you where the block is', 'f-h', 'start')
    ins = {'n': 'C{b} 212 {c} 212 {a} 140'}
    data = [('Normal', 'Sharp peak, round below', 'n', 'b0'), ('Fixed', 'Both flat: stricture', 'f', 'warn'),
            ('Variable, in the neck', 'Breathing in flat: cord palsy', 've', 'b1'), ('Variable, in the chest', 'Breathing out flat: malacia', 'vi', 'b1')]
    for i, (h, s, k, c) in enumerate(data):
        x = 26 + i * 177
        b += line(x, 140, x + 142, 140, 'f-grid') + line(x, 50, x, 222, 'f-grid')
        up = f'M{x} 140 C{x+6} 40 {x+22} 46 {x+34} 74 L{x+130} 140' if k in ('n', 've') else f'M{x} 140 C{x+4} 104 {x+10} 100 {x+22} 100 L{x+92} 100 C{x+112} 102 {x+122} 124 {x+130} 140'
        dn = f'C{x+118} 224 {x+14} 224 {x} 140' if k in ('n', 'vi') else f'C{x+124} 168 {x+116} 172 {x+104} 172 L{x+24} 172 C{x+10} 172 {x+4} 160 {x} 140'
        b += _p(up + ' ' + dn, f'f-{c}')
        b += T(x + 72, 246, h, 'f-h') + T(x + 72, 264, s, 'f-s')
    b += T(34, 62, 'out', 'f-s', 'start') + T(34, 218, 'in', 'f-s', 'start')
    return svg(276, b)


def g23_carcinoid_iceberg():
    b = T(12, 20, 'Airway carcinoid: is it all inside the lumen, or an iceberg?', 'f-h', 'start')
    for k, x in enumerate((30, 390)):
        b += _r(x, 50, 300, 12, 'f-b0', 3) + _r(x, 128, 300, 12, 'f-b0', 3) + T(x + 48, 98, 'airway', 'f-s')
        if k == 0:
            b += _p(f'M{x+140} 128 q-6 -44 26 -46 q34 2 28 46 Z', 'f-b1') + T(x + 168, 116, 'tumour', 'f-s')
        else:
            b += _p(f'M{x+136} 128 q-2 -36 30 -38 q34 2 32 38 q56 12 40 56 q-70 26 -142 0 q-12 -46 40 -56', 'f-warn') + T(x + 168, 166, ['most of it', 'outside'], 'f-s')
    b += T(180, 172, 'Purely inside, under 20 mm', 'f-h') + T(180, 190, ['Bronchoscopic removal worked in 72%', '(Dutch series); then long follow-up'], 'f-s')
    b += T(540, 226, 'Through the wall, or 20 mm and over', 'f-h') + T(540, 244, 'Resect with nodes; sleeve to save lung', 'f-s')
    y, c = _cards(None, [('Typical (about 80%)', 'Under 2 mitoses per 2 mm², no necrosis. Nodes usually clear.', 'ok'),
                         ('Atypical', '2 to 10 mitoses per 2 mm² or necrosis. Nodes in up to 50%.', 'warn'),
                         ('Which scan', 'FDG PET is unreliable for typical. DOTATATE PET shows receptors. Biopsy is still needed.', 'b0')], 3, 262)
    return svg(y, b + c)


def g23_paraneoplastic():
    b = T(12, 20, 'Paraneoplastic syndromes: what you see, and the tumour behind it', 'f-h', 'start')
    b += _c(360, 74, 26, 'f-b0') + _p('M322 108 Q360 96 398 108 L410 236 L388 236 L384 372 L364 372 L360 250 L356 372 L336 372 L332 236 L310 236 Z', 'f-b0')
    b += _e(343, 150, 13, 26, 'f-b1') + _e(377, 150, 13, 26, 'f-b1') + _c(379, 146, 6, 'f-warn')
    L = [(48, 'Low sodium (SIADH)', 'Small cell', 346, 70), (118, 'Weak limbs, low reflexes (LEMS)', 'Small cell: half of cases', 330, 130),
         (188, 'Cushing: fast, low potassium', 'Small cell; slow with carcinoid', 334, 190), (258, 'Clots that move (Trousseau)', 'Advanced lung cancer', 346, 300)]
    R = [(48, 'Ataxia, neuropathy', 'Small cell antibodies', 376, 66), (118, 'High calcium', 'Squamous (PTH-related protein)', 392, 160),
         (188, 'Clubbing, painful wrists', 'NSCLC: new bone on X-ray', 406, 228), (258, 'Ptosis, fatigue (myasthenia)', 'Thymoma', 384, 74)]
    for y, h, s, tx, ty in L:
        b += _r(10, y - 8, 236, 54, 'f-b1', 8) + T(128, y + 14, h, 'f-h') + T(128, y + 33, s, 'f-s') + line(246, y + 19, tx, ty, 'f-dash')
    for y, h, s, tx, ty in R:
        b += _r(474, y - 8, 236, 54, 'f-b1', 8) + T(592, y + 14, h, 'f-h') + T(592, y + 33, s, 'f-s') + line(474, y + 19, tx, ty, 'f-dash')
    b += _r(10, 330, 270, 44, 'f-ok', 8) + T(145, 357, 'Treating the tumour is the treatment', 'f-s')
    b += _r(440, 330, 270, 44, 'f-b0', 8) + T(575, 357, 'May appear before the cancer is found', 'f-s')
    return svg(386, b)


def g23_ectopic_acth():
    y, b = _cards('Cushing syndrome with a chest tumour: the order of work', [
        ('1 Is cortisol high?', '24 h urine, late-night saliva, or no fall on 1 mg dexamethasone', 'b0'),
        ('2 ACTH not low', 'So it is ACTH-driven: pituitary or ectopic', 'b0'),
        ('3 Pituitary or not?', 'MRI. Petrosal sinus gradient under 2 (under 3 after CRH) = ectopic', 'b1'),
        ('4 Find the source', 'Thin CT chest first; then DOTATATE PET, then FDG PET', 'b1')], 4)
    for i in range(3):
        b += arrow(176 + i * 178, 74, 188 + i * 178, 74)
    b += T(360, y + 14, 'Control the cortisol before any operation or chemotherapy', 'f-h')
    y2, c = _cards(None, [('Bronchial carcinoid', 'Often under 2 cm. Anatomical resection with nodes, not a wedge. Curable.', 'ok'),
                          ('Thymic carcinoid', 'Think MEN1. Radical thymectomy en bloc. Recurs, so follow for years.', 'b1'),
                          ('Small-cell cancer', 'Onset in weeks, very low potassium. Not surgical.', 'warn')], 3, y + 28)
    return svg(y2, b + c)


def g23_brain_mets():
    b = T(12, 20, 'Brain metastases in lung cancer (NICE NG99)', 'f-h', 'start')
    for x, pts in ((120, [(20, -14)]), (360, [(-26, -10), (18, -22), (8, 18)]), (600, [(-34, -14), (-8, -30), (24, -20), (-20, 16), (12, 8), (34, 14)])):
        b += _e(x, 92, 74, 54, 'f-b0') + line(x, 40, x, 144, 'f-dash')
        for dx, dy in pts:
            b += _c(x + dx, 92 + dy, 8, 'f-warn')
    y, c = _cards(None, [('One', 'Consider maximal local treatment: surgery, or stereotactic radiosurgery or radiotherapy. No whole-brain treatment after it.', 'ok'),
                         ('Several', 'Consider stereotactic treatment if the rest of the disease is controlled and Karnofsky is 70 or more.', 'b1'),
                         ('Too many, Karnofsky under 70', 'No whole-brain radiotherapy in NSCLC. ', 'warn')], 3, 158)
    b += c + T(360, y + 12, 'Consider drugs first when they are likely to work well (small cell, germ cell). MRI every 3 months in year 1.', 'f-s')
    return svg(y + 24, b)


def g23_nsclc_targets():
    b = T(12, 20, 'Advanced NSCLC: test first, then pick the drug (NICE pathway, February 2026)', 'f-h', 'start')
    b += _r(250, 36, 220, 40, 'f-b1', 9) + T(360, 61, 'Is there a driver change?', 'f-h')
    b += arrow(300, 76, 190, 98) + arrow(420, 76, 530, 98) + T(216, 88, 'yes', 'f-n') + T(504, 88, 'no', 'f-n')
    t = [('EGFR', 'osimertinib, alone or with chemotherapy'), ('ALK', 'alectinib, brigatinib, lorlatinib'), ('ROS1', 'entrectinib, crizotinib'), ('RET', 'selpercatinib'),
         ('KRAS G12C', 'sotorasib, 2nd line only'), ('MET ex14', 'tepotinib'), ('BRAF V600', 'dabrafenib + trametinib')]
    for i, (g, d) in enumerate(t):
        y = 102 + i * 32
        b += _r(10, y, 96, 27, 'f-ok', 6) + T(58, y + 18, g, 'f-n') + _r(110, y, 256, 27, 'f-b0', 6) + T(238, y + 18, d, 'f-s')
    y, c = _cards(None, [('PD-L1 50% or more', 'Pembrolizumab or atezolizumab alone; add chemotherapy if a fast response is needed', 'b1'),
                         ('PD-L1 under 50%', 'Pembrolizumab with platinum chemotherapy (pemetrexed if non-squamous, paclitaxel if squamous)', 'b1')], 1, 102, 384, 326)
    b += c + T(547, y + 14, 'Check the live appraisal before quoting a line', 'f-s')
    return svg(332, b)


def g23_vats_poor_lungs():
    h1, a = bars([('VATS, all patients', 17.8, 'ok'), ('Thoracotomy, all patients', 21.7, 'warn')], '%', 30, 'Lung complications (STS database, 12,970; Ceppa 2012)')
    h2, c = bars([('VATS', 4.3, 'ok'), ('Thoracotomy', 21.7, 'warn')], '%', 30, 'Pneumonia when ppoFEV1 is under 40% (70 patients; Kachare 2011)')
    b = a + f'<g transform="translate(0 {h1})">{c}</g>' + T(360, h1 + h2 + 14, 'All seven studies are retrospective, so fitter patients may have been chosen for VATS', 'f-s')
    return svg(h1 + h2 + 26, b)


def g23_sabr_vs_surgery():
    b = T(12, 20, 'Stage I: what each treatment gives you', 'f-h', 'start')
    b += T(250, 46, 'Surgery', 'f-h') + T(560, 46, 'SABR', 'f-h')
    rows = [('Tumour control', 'Highest; margin seen', 'About 90% on scans; 40% had live tumour at 10 weeks'), ('Nodes', 'Sampled; 10 to 15% upstaged', 'Not staged'),
            ('Early risk', '1 to 2% death after lobectomy', 'Outpatient, minimal'), ('Later harm', 'Loses lung function', 'Pneumonitis, rib fracture, airway if central'),
            ('Drugs after', 'Guided by pathology', 'Limited by tissue')]
    for i, (h, s, r) in enumerate(rows):
        y = 56 + i * 40
        b += T(10, y + 22, h, 'f-h', 'start') + _r(130, y, 240, 34, 'f-b1', 6) + T(250, y + 22, s, 'f-s') + _r(378, y, 332, 34, 'f-b0', 6) + T(544, y + 22, r, 'f-s')
    y, c = _cards(None, [('Fit', 'Surgery', 'ok'), ('Borderline', 'Sublobar or SABR: position, lung function, tissue, choice', 'b1'), ('Unfit or declines', 'SABR', 'b0')], 3, 262)
    return svg(y, b + c)


def g23_sabr_fractions():
    b = T(12, 20, 'Fewer fractions as you move away from the airway', 'f-h', 'start')
    b += _p('M60 230 C40 120 90 50 170 50 C250 50 292 120 280 230 Z', 'f-b0')
    b += _r(158, 34, 24, 76, 'f-b1', 5) + _p('M160 108 L112 156 M180 108 L228 156', 'f-duct') + _p('M112 156 L92 184 M112 156 L128 190 M228 156 L246 184 M228 156 L212 190', 'f-l')
    b += f'<circle cx="170" cy="126" r="46" class="f-dash"/>'
    for x, y, n in ((170, 128, '8'), (128, 116, '5'), (78, 176, '3'), (262, 206, '1')):
        b += _c(x, y, 12, 'f-warn') + T(x, y + 5, n, 'f-n')
    y, c = _cards(None, [('1 fraction', '28 to 34 Gy; small, peripheral. RTOG 0915, SAFRON II', 'b0'), ('3 fractions', '54 Gy; peripheral. RTOG 0236, 0618', 'ok'),
                         ('5 fractions', 'Central. RTOG 0813', 'b1'), ('8 fractions', '60 Gy; central, by the airway. LungTech', 'b1')], 2, 40, 306, 404)
    b += c + _r(306, y + 2, 404, 52, 'f-warn', 9) + T(508, y + 23, ['Touching the main airway (ultracentral):', 'fatal bleeding 12%, treatment death 15% (HILUS)'], 'f-s')
    b += T(360, y + 78, 'The number is a safety choice by position. No trial compares 3, 5 and 8 fractions.', 'f-s')
    return svg(y + 90, b)


# ------------------------------------------------------------ airway, oesophagus, lung disease
def g23_oesophagus():
    b = T(12, 20, 'Oesophagus: levels, narrow points and neighbours', 'f-h', 'start')
    b += _p('M330 40 L330 96 C330 130 350 150 350 190 C350 230 322 250 316 290 L300 330', 'f-duct') + _p('M300 330 q-50 6 -48 44 q6 30 60 26 q30 -6 22 -40 q-6 -26 -34 -30', 'f-b1')
    b += _r(300, 40, 20, 96, 'f-b0', 4) + _p('M310 134 L270 168 M310 134 L366 162', 'f-l') + _p('M384 150 q26 -34 40 6 L410 330', 'f-dash')
    b += _p('M210 318 Q300 280 430 318', 'f-l') + T(200, 314, 'diaphragm', 'f-s', 'end') + T(432, 220, 'aorta', 'f-s', 'start') + T(290, 66, 'trachea', 'f-s', 'end')
    for y, h, s_ in ((52, '1 Upper sphincter', 'Narrowest. Usual site of scope injury'), (158, '2 Aorta and left main bronchus', 'Crosses behind the carina'), (300, '3 Lower sphincter', '40 cm from incisors; 14 to 34 mmHg')):
        b += _r(470, y - 20, 240, 50, 'f-warn', 8) + T(590, y, h, 'f-h') + T(590, y + 18, s_, 'f-s')
    b += line(340, 50, 470, 52, 'f-dash') + line(354, 166, 470, 160, 'f-dash') + line(322, 294, 470, 300, 'f-dash')
    for y, h, s_ in ((60, 'Neck, about 5 cm', 'Left neck approach; nerve in the groove'), (186, 'Chest, about 20 cm', 'Unsupported just above the diaphragm'), (350, 'Abdomen, about 3 cm', 'Behind the left liver')):
        b += _r(10, y - 20, 236, 50, 'f-b0', 8) + T(128, y, h, 'f-h') + T(128, y + 18, s_, 'f-s')
    return svg(412, b)


def g23_oes_layers():
    b = T(12, 20, 'Oesophageal lumps by the layer they grow in', 'f-h', 'start')
    names = ['Mucosa', 'Submucosa', 'Muscle', 'Outer coat (no serosa)']
    for i, n in enumerate(names):
        b += _r(150, 40 + i * 38, 330, 34, 'f-b0' if i % 2 else 'f-b1', 3) + T(140, 62 + i * 38, n, 'f-s', 'end')
    b += _p('M190 80 q-4 -26 20 -26 q24 2 20 26 Z', 'f-warn') + _e(330, 134, 44, 17, 'f-ok') + _p('M412 42 q30 40 -6 76 q46 40 34 76 L470 186 L462 42 Z', 'f-warn')
    b += line(214, 60, 500, 50, 'f-dash') + line(374, 134, 500, 116, 'f-dash') + line(464, 170, 500, 186, 'f-dash')
    for y, h, s_ in ((30, 'Inside the lumen', 'Presents earlier: blocks, aspirates'), (102, 'Leiomyoma', 'Smooth, mucosa intact: shell it out'), (174, 'Cancer', 'Crosses every layer')):
        b += _r(500, y, 210, 52, 'f-b0', 8) + T(605, y + 21, h, 'f-h') + T(605, y + 40, s_, 'f-s')
    y, c = _cards(None, [('GIST', 'c-KIT. Over 80% distal. Clear margin, do not breach the capsule, nodes not routine. Imatinib by size and mitoses.', 'b1'),
                         ('Small cell', 'Half have spread. Chemoradiation, then perhaps surgery.', 'warn'),
                         ('Leiomyosarcoma', 'Slow and bulky. Radical oesophagectomy; 5-year survival 35 to 80%.', 'b1')], 3, 238)
    return svg(y, b + c)


def g23_trachea_disease():
    b = T(12, 20, 'Narrow trachea: the level suggests the cause', 'f-h', 'start')
    b += _p('M330 36 L390 36 L388 60 L376 74 L388 90 L388 128 L372 146 L388 166 L388 230 L440 300 L418 312 L360 252 L302 312 L280 300 L332 230 L332 166 L348 146 L332 128 L332 90 L344 74 L332 60 Z', 'f-b1')
    b += _p('M388 184 q-34 6 -28 26 q6 16 28 12 Z', 'f-warn')
    L = [(60, 'Idiopathic', 'Subglottic, 2 to 3 cm, 5 to 7 mm lumen', 344, 74), (140, 'After a tube (commonest)', 'Stoma or cuff: pressure injury', 348, 146), (222, 'Complete rings (child)', 'With slings and vascular rings', 332, 210)]
    for y, h, s_, tx, ty in L:
        b += _r(10, y - 22, 252, 52, 'f-b0', 8) + T(136, y, h, 'f-h') + T(136, y + 18, s_, 'f-s') + line(262, y + 4, tx, ty, 'f-dash')
    b += _r(470, 30, 240, 122, 'f-warn', 9) + T(590, 52, 'Squamous cancer', 'f-h') + T(590, 74, ['Smoker, 60 to 70, men', 'Spreads to nodes', 'Worse outlook'], 'f-s')
    b += _r(470, 164, 240, 122, 'f-b1', 9) + T(590, 186, 'Adenoid cystic', 'f-h') + T(590, 208, ['Non-smoker, 40 to 50', 'Creeps under the mucosa and', 'along nerves: biopsy above', 'and below what you see'], 'f-s')
    b += line(470, 120, 384, 196, 'f-dash') + line(470, 220, 384, 206, 'f-dash')
    b += _r(10, 326, 700, 34, 'f-ok', 8) + T(360, 348, 'Tension beats margin: if a clear edge would strain the join, accept a positive edge and give radiotherapy', 'f-s')
    return svg(370, b)


def g23_ild_biopsy():
    b = T(12, 20, 'Interstitial lung disease: when does the surgeon biopsy?', 'f-h', 'start')
    for k, x in enumerate((80, 190)):
        b += _p(f'M{x-40} 210 C{x-52} 110 {x-24} 50 {x+8} 50 C{x+40} 56 {x+46} 150 {x+44} 210 Z', 'f-b0')
        for i in range(5):
            b += _c(x - 32 + i * 16, 200, 7, 'f-warn') + _c(x - 34 + i * 17, 186, 6, 'f-warn')
        b += _c(x + (-38 if k == 0 else 38), 160, 6, 'f-warn') + _c(x + (-34 if k == 0 else 38), 142, 5, 'f-warn')
    b += T(135, 236, 'UIP: honeycombing at the bases and edges', 'f-s')
    y, c = _cards(None, [('Over 50, typical history, UIP on CT', 'That is IPF. No biopsy. Refer for transplant at diagnosis.', 'ok'),
                         ('CT and history do not fit', 'Biopsy: guided by CT, representative lung, two or more sites.', 'b1'),
                         ('Acute flare with respiratory failure', 'Do not biopsy: 20 to 70% die.', 'warn'),
                         ('Yield', 'Surgical about 95%. Cryobiopsy 80 to 90%.', 'b0')], 2, 40, 270, 440)
    return svg(max(y, 248), b + c)


def g23_sarcoid_treat():
    y, b = _cards('Pulmonary sarcoidosis: who is treated (ERS 2021)', [
        ('Low risk, feels well', 'Usually no treatment. Watch.', 'ok'),
        ('High risk: low FVC or DLCO, fibrosis, pulmonary hypertension', 'Steroids', 'b1'),
        ('Still active, or steroid harm', 'Add methotrexate', 'b1'), ('Still progressing', 'Add infliximab', 'warn')], 4)
    y2, c = _cards(None, [('Heart block, arrhythmia or cardiomyopathy', 'Cardiac sarcoid: steroids, with or without other drugs (strong recommendation)', 'warn'),
                          ('Before any of this', 'Be sure it is sarcoid: a fitting picture, granulomas on tissue, and other causes excluded.', 'b0')], 2, y)
    return svg(y2, b + c)


# ------------------------------------------------------------ cardiac
def g23_tricuspid_repairs():
    b = T(12, 20, 'Tricuspid repair: suture, ring, or bigger leaflet (seen from the right atrium)', 'f-h', 'start')
    caps = [('Kay', 'Stitch away the posterior leaflet'), ('De Vega', 'Two purse strings, septum spared'), ('Ring', 'Open at the AV node'), ('Leaflet patch', 'For severe tethering')]
    for i, (h, s_) in enumerate(caps):
        x = 95 + i * 177
        b += _e(x, 100, 62, 48, 'f-b1') + _p(f'M{x} 104 L{x-30} 58 M{x} 104 L{x+58} 86 M{x} 104 L{x+16} 146', 'f-l')
        b += T(x + 16, 80, 'A', 'f-n') + T(x + 34, 124, 'P', 'f-n') + T(x - 30, 116, 'S', 'f-n')
        b += _c(x - 46, 66, 5, 'f-warn')
        if i == 0:
            for k in range(3):
                b += _p(f'M{x+26+k*11} {146-k*13} l14 8', 'f-cut')
        if i == 1:
            b += _p(f'M{x-30} 56 C{x+30} 34 {x+70} 70 {x+62} 104 C{x+56} 136 {x+30} 150 {x+14} 150', 'f-cut') + _p(f'M{x-32} 50 C{x+34} 26 {x+78} 66 {x+69} 106 C{x+62} 144 {x+32} 158 {x+14} 157', 'f-cut')
        if i == 2:
            b += _p(f'M{x-28} 54 C{x+40} 32 {x+82} 84 {x+58} 124 C{x+40} 156 {x-24} 162 {x-50} 128', 'f-duct')
        if i == 3:
            b += _p(f'M{x-16} 60 Q{x+18} 46 {x+44} 72 Q{x+16} 66 {x-10} 72 Z', 'f-ok') + T(x + 62, 48, 'patch', 'f-s')
        b += T(x, 176, h, 'f-h') + T(x, 194, _wrap(s_, 26), 'f-s')
    b += T(10, 238, 'A anterior, P posterior, S septal. Red dot: AV node.', 'f-s', 'start')
    y, c = _cards(None, [('Ring against suture', '7 studies favour a ring, 5 neutral, 2 favour De Vega', 'b1'), ('Early failure', '8 to 15% have residual leak at 1 month: worse with leads, tethering, pulmonary hypertension', 'warn'),
                         ('First ring stitch', 'About 1 cm from the AV node, not deep: the non-coronary sinus is behind', 'b0')], 3, 250)
    return svg(y, b + c)


def g23_mac():
    b = T(12, 20, 'Mitral annular calcification: what is around the calcium', 'f-h', 'start')
    b += _e(190, 140, 120, 84, 'f-b1') + _p('M92 118 C96 230 284 230 288 118', 'f-l') + _p('M104 128 C112 208 268 208 276 128', 'f-cut') + _p('M110 134 C120 200 260 200 270 134', 'f-cut') + _p('M116 140 C128 192 252 192 264 140', 'f-cut')
    b += T(190, 178, 'calcium', 'f-n') + T(190, 104, 'front leaflet', 'f-s') + _e(190, 44, 34, 18, 'f-b0') + T(190, 49, 'aorta', 'f-s')
    for x, y, tx, ty, h, s_ in ((370, 34, 214, 52, 'Outflow tract', 'Blocked by a valve in the ring'), (370, 98, 296, 150, 'Circumflex artery', 'Injury'), (370, 162, 278, 190, 'AV groove', 'Disruption if you debride too deep'), (370, 226, 236, 186, 'Uneven seat', 'Leak around the valve')):
        b += _r(x, y, 340, 54, 'f-warn', 8) + T(x + 170, y + 22, h, 'f-h') + T(x + 170, y + 41, s_, 'f-s') + line(x, y + 27, tx, ty, 'f-dash')
    y, c = _cards(None, [('1 Map on CT', 'How far round, how deep, into muscle or leaflets', 'b0'), ('2 Name the lesion', 'Narrow, leaking or both; is it the cause of the symptoms?', 'b0'),
                         ('3 Choose', 'Conventional, open transatrial valve, or transcatheter. Model the new outflow tract first', 'b1')], 3, 294)
    return svg(y, b + c)


def g23_ct_edges():
    b = T(12, 20, 'Same aorta, two rulers: never compare across them', 'f-h', 'start')
    for x, cap in ((180, 'Outer edge to outer edge'), (540, 'Inner edge to inner edge')):
        b += _c(x, 116, 70, 'f-warn') + _c(x, 116, 58, 'f-b0')
        b += T(x, 214, cap, 'f-h')
    b += arrow(180, 116, 110, 116) + arrow(180, 116, 250, 116) + arrow(540, 116, 482, 116) + arrow(540, 116, 598, 116)
    b += T(180, 106, 'larger number', 'f-s') + T(540, 106, 'smaller number', 'f-s') + T(180, 232, 'EACTS/STS 2024', 'f-s') + T(540, 232, 'ACC/AHA 2022', 'f-s')
    b += _r(10, 248, 700, 40, 'f-warn', 8) + T(360, 273, 'Switching method can look like growth. Report the method, the edge and the phase of the heartbeat', 'f-s')
    return svg(298, b)


def g23_root_evidence():
    b = T(12, 20, 'Root enlargement: sizes gained, and the early price', 'f-h', 'start')
    h, a = bars([('Nicks', 1, 'b0'), ('Manouguian', (1, 2), 'b1'), ('Konno-Rastan', (2, 4), 'warn'), ('Y-incision (Yang)', (3, 5), 'ok')], ' size(s)', 6, None)
    b += f'<g transform="translate(0 16)">{a}</g>'
    y, c = _cards(None, [('Early', 'STS and Medicare: 5.4% against 3.4% at 30 days with enlargement', 'warn'), ('Later', 'Curves crossed after 3 years in one cohort; no late gain in the larger one', 'b0'),
                         ('Mitral leak', 'Worse in 9.6% (5 of 52) after a Y-incision; 3.3% without enlargement', 'warn'), ('Why bother', 'A 21 mm valve or smaller is linked to twice the 1-year death after valve-in-valve', 'ok')], 4, h + 22)
    return svg(y, b + c)


def g23_pvr_2026():
    b = T(12, 20, 'Pulmonary valve replacement after Fallot repair: STS, WSPCHS and ECHSA 2026', 'f-h', 'start')
    b += _r(10, 34, 220, 214, 'f-ok', 9) + T(120, 56, 'Symptoms', 'f-h') + T(120, 80, ['and at least moderate leak:', 'REPLACE (I, B-NR)', '', 'Less exercise tolerance,', 'breathless, tired,', 'saturation under 90%'], 'f-s')
    b += _r(242, 34, 468, 214, 'f-b1', 9) + T(476, 56, 'No symptoms, adult, regurgitant fraction 25% or more', 'f-h')
    for i, (h, s_) in enumerate([('RVEDVi', '160 or more'), ('RVESVi', '80 or more'), ('RVEF', 'under 47%'), ('LVEF', 'under 55%')]):
        x = 254 + i * 112
        b += _r(x, 70, 106, 58, 'f-b0', 8) + T(x + 53, 92, h, 'f-n') + T(x + 53, 112, s_, 'f-s')
    b += T(476, 152, 'Two or more: reasonable (IIa, B-NR)', 'f-h') + T(476, 176, 'RVESVi 80 or more alone: may be considered (IIb)', 'f-s') + T(476, 196, 'RVEDVi alone: not a reason to refer', 'f-n')
    b += T(476, 222, 'Volumes in mL/m². Children: separate document', 'f-s')
    h, a = bars([('RVESVi 80 or more', 0.32, 'ok'), ('RVESVi under 80 (not significant)', 0.86, 'b0')], '', 1.2, 'Hazard ratio for death or sustained VT with replacement (INDICATOR; below 1 is better)')
    return svg(258 + h, b + f'<g transform="translate(0 252)">{a}</g>')


def g23_avr_sutures():
    b = T(12, 20, 'Aortic valve sutures: which way round does the pledget go?', 'f-h', 'start')
    for k, x in enumerate((40, 400)):
        b += _p(f'M{x} 190 L{x} 118 Q{x+40} 104 {x+66} 118 L{x+66} 190 Z', 'f-b0') + T(x + 32, 166, 'annulus', 'f-s')
        b += _r(x + 74, 78 if k == 0 else 104, 120, 16, 'f-b1', 6) + T(x + 134, 72 if k == 0 else 98, 'sewing ring', 'f-s')
        if k == 0:
            b += _r(x + 14, 122, 10, 0, 'f-ok') + _r(x + 26, 192, 26, 9, 'f-ok', 2) + _p(f'M{x+34} 192 L{x+40} 108 L{x+90} 78 M{x+44} 192 L{x+50} 110 L{x+104} 78', 'f-cut') + T(x + 40, 216, 'pledget below (ventricle)', 'f-s')
        else:
            b += _r(x + 26, 100, 26, 9, 'f-ok', 2) + _p(f'M{x+34} 104 L{x+44} 140 L{x+90} 120 M{x+44} 104 L{x+54} 134 L{x+104} 120', 'f-cut') + T(x + 40, 90, 'pledget above (aorta)', 'f-s')
    b += T(170, 246, 'Non-everting: ring sits on top', 'f-h') + T(170, 264, 'Usual for a stented valve', 'f-s') + T(530, 246, 'Everting: ring sits inside', 'f-h') + T(530, 264, 'Valve sits within the annulus', 'f-s')
    b += _r(10, 278, 700, 36, 'f-b1', 8) + T(360, 301, 'Even, solid bites matter more than the method. Pledgets may cut leaks in a brittle, calcified annulus', 'f-s')
    return svg(324, b)


def g23_pericardium_close():
    b = T(12, 20, 'Close the pericardium or leave it open?', 'f-h', 'start')
    for x, k in ((130, 0), (590, 1)):
        b += _r(x - 100, 40, 200, 16, 'f-b0', 6) + T(x, 52, 'sternum', 'f-s')
        b += _e(x, 130, 62, 48, 'f-b1') + T(x, 134, 'heart', 'f-s')
        b += _p(f'M{x-78} 176 C{x-96} 100 {x-60} 74 {x-26} 72', 'f-l') + _p(f'M{x+78} 176 C{x+96} 100 {x+60} 74 {x+26} 72', 'f-l')
        if k == 0:
            b += _p(f'M{x-26} 72 Q{x} 66 {x+26} 72', 'f-duct')
    b += _r(262, 40, 196, 130, 'f-b0', 9) + T(360, 62, 'Must close or patch', 'f-h') + T(360, 84, ['Right intrapericardial', 'pneumonectomy: always.', 'Herniation kills half', 'if missed'], 'f-s')
    y, c = _cards(None, [('For closing', 'Fewer adhesions, more space behind the sternum, safer redo', 'ok'), ('Against', 'Brief fall in output; can squeeze a graft; often will not reach', 'warn'),
                         ('PTFE membrane', 'Used when a redo is expected (bridge to transplant). Thick layer forms under it', 'b1'), ('Evidence', 'Weak. No trial compares the materials', 'b0')], 4, 194)
    return svg(y, b + c)


def g23_no_pericardium():
    b = T(12, 20, 'Missing pericardium: the small hole is the dangerous one', 'f-h', 'start')
    for x, k in ((180, 0), (540, 1)):
        b += _e(x, 116, 66, 54, 'f-b1') + T(x - 8, 122, 'heart', 'f-s')
        if k == 0:
            b += _p(f'M{x} 46 C{x-110} 50 {x-110} 184 {x} 186', 'f-l')
        else:
            b += _p(f'M{x+52} 66 C{x+10} 30 {x-110} 50 {x-94} 116 C{x-90} 190 {x+60} 206 {x+88} 128 L{x+82} 104', 'f-l') + _p(f'M{x+50} 82 q50 -44 62 -6 q-2 26 -50 24 Z', 'f-warn') + T(x + 118, 62, ['appendage', 'trapped'], 'f-s', 'start')
    b += T(180, 212, 'Complete (left 70%, right 17%, both 9%)', 'f-h') + T(180, 230, 'Usually silent; the heart swings left', 'f-s')
    b += T(540, 212, 'Partial (3 to 4%)', 'f-h') + T(540, 230, 'Herniates, strangles, presses on a coronary', 'f-s')
    y, c = _cards(None, [('Clues', 'Snoopy heart on the film. Breathless on lying on one side.', 'b0'), ('Goes with', 'ASD, tricuspid atresia, bronchogenic cyst, pectus, VATER', 'b0'), ('Act', 'Complete: rarely complicated. Partial: can strangulate, so assess for surgery.', 'warn')], 3, 244)
    return svg(y, b + c)


def g23_tah_anticoag():
    b = T(12, 20, 'Total artificial heart or two VADs: blood thinning by time', 'f-h', 'start')
    b += line(20, 60, 700, 60, 'f-l')
    for i, (h, l, c) in enumerate([('First 24 h', ['None', 'Wait for haemostasis'], 'warn'), ('24 to 48 h', ['IV heparin, aPTT 50 to 70', 'Aspirin 81 mg'], 'b1'),
                                   ('Over 48 h', ['IV heparin, aPTT 60 to 75', 'Aspirin 81 mg'], 'b1'), ('Over 72 h, drains out', ['Warfarin, INR 2.5 to 3.5', 'Heparin until bridged; aspirin'], 'ok')]):
        x = 10 + i * 177
        b += _c(x + 84, 60, 7, 'f-warn') + T(x + 84, 46, h, 'f-n') + _r(x, 76, 169, 58, f'f-{c}', 8) + T(x + 84, 100, l, 'f-s')
    y, c = _cards(None, [('Why', 'The total heart has 4 mechanical valves. That is the main clot risk.', 'b0'), ('Two VADs', 'High shear and bleeding: use aspirin sparingly.', 'b0'),
                         ('Never', 'DOACs are not indicated.', 'warn'), ('Aeson (Carmat)', 'Low-molecular-weight heparin plus aspirin, not warfarin.', 'b1')], 4, 150)
    return svg(y, b + c)


def g23_bypass_bleeding():
    b = T(12, 20, 'Why patients bleed after bypass', 'f-h', 'start')
    b += _r(270, 104, 180, 60, 'f-warn', 12) + T(360, 130, ['Thrombin made, then', 'clotting used up'], 'f-n')
    it = [(10, 34, 'Oxygenator and tubing', 'Contact switches on clotting and inflammation'), (250, 34, 'Shed blood from the chest', 'Already activated; worse if returned raw'), (490, 34, 'Platelets', 'Stick to the circuit and tire'),
          (10, 180, 'Cold and dilution', 'Enzymes slow; factors thin out'), (250, 190, 'Heparin', 'Speeds antithrombin up to 1000-fold'), (490, 180, 'Low fibrinogen before', 'Commonest lab clue, weak predictor')]
    for x, y, h, s_ in it:
        w = _wrap(s_, 33)
        b += _r(x, y, 220, 64, 'f-b1', 8) + T(x + 110, y + 19, h, 'f-h') + T(x + 110, y + 36, w, 'f-s')
    b += arrow(232, 98, 268, 116) + arrow(488, 98, 452, 116) + arrow(360, 98, 360, 103) + arrow(232, 180, 268, 156) + arrow(488, 180, 452, 156) + arrow(360, 188, 360, 166)
    b += _r(10, 266, 700, 36, 'f-ok', 8) + T(360, 289, 'So: full heparin, coated circuit, wash shed blood, warm, reverse, then test before you transfuse', 'f-s')
    return svg(312, b)


def g23_hf_pillars():
    b = T(12, 20, 'Heart failure drugs in the ESC 2026 guideline', 'f-h', 'start')
    b += _p('M20 74 L360 34 L700 74 Z', 'f-b0') + T(360, 64, 'LVEF under 50%: all four', 'f-h')
    for i, (h, l, c) in enumerate([('SGLT2 inhibitor', ['I A', 'any LVEF'], 'ok'), ('MRA', ['I A', 'any LVEF'], 'ok'), ('Beta-blocker', ['I A', 'reduced LVEF'], 'b1'), ('ACE-I or ARNI', ['I A', 'reduced LVEF'], 'b1')]):
        x = 40 + i * 166
        b += _r(x, 80, 142, 96, f'f-{c}', 4) + T(x + 71, 108, h, 'f-h') + T(x + 71, 134, l, 'f-s')
    b += _r(20, 180, 680, 16, 'f-b0', 3)
    y, c = _cards(None, [('How fast', 'Step up every 1 to 2 weeks to trial doses (I C)', 'b0'), ('Fluid', 'Loop diuretic, dose by congestion (I A)', 'b0'),
                         ('If still ill', 'Ivabradine: LVEF 35% or less, sinus, over 70/min (IIa). Digoxin (IIa). Vericiguat (IIb)', 'b1'), ('Do not stop', 'Keep going even when better (I C)', 'warn')], 4, 210)
    return svg(y, b + c)


def g23_tachycardia():
    b = T(12, 20, 'Fast pulse on the ward: ask why before you slow it', 'f-h', 'start')
    b += _p('M14 60 h60 l8 -18 l10 34 l8 -16 h50 l8 -18 l10 34 l8 -16 h50 l8 -18 l10 34 l8 -16 h50 l8 -18 l10 34 l8 -16 h50 l8 -18 l10 34 l8 -16 h50 l8 -18 l10 34 l8 -16 h62', 'f-cut')
    y, c = _cards(None, [('Driven', 'Pain, waking, fever, sepsis, infarction, drugs, lost vagal tone', 'b1'), ('Making up for something', 'Bleeding, dry, weak pump, embolism, shunt, low oxygen', 'warn'),
                         ('The rhythm itself', 'AF or flutter, SVT, VT, hidden pathway; thyroid', 'b1')], 3, 88)
    y2, d = _cards(None, [('Which part of oxygen delivery is short?', 'Stroke volume (filling, muscle, obstruction)  x  rate  x  haemoglobin  x  saturation', 'b0'),
                          ('Rate control is not first', 'No beta-blocker or calcium blocker unless it is prolonged or hurting the heart. It may be all that holds the pressure up.', 'warn')], 2, y)
    return svg(y2, b + c + d)


def g23_tracheostomy():
    b = T(12, 20, 'Tracheostomy: where it goes, and what to do when it bleeds or falls out', 'f-h', 'start')
    b += _p('M60 40 L60 250 M150 40 L150 250', 'f-l') + _r(56, 52, 98, 22, 'f-b0', 4) + T(105, 68, 'thyroid', 'f-s') + _r(56, 80, 98, 16, 'f-warn', 4) + T(105, 92, 'cricoid', 'f-s')
    for i in range(6):
        b += _r(60, 104 + i * 23, 90, 15, 'f-b1', 4)
        if i < 4:
            b += T(46, 116 + i * 23, str(i + 1), 'f-n')
    b += _c(105, 160, 11, 'f-ok') + _p('M20 236 Q105 206 210 226', 'f-vessel') + T(105, 268, 'innominate artery', 'f-s') + arrow(214, 160, 120, 160) + T(218, 164, 'third ring', 'f-s', 'start')
    y, c = _cards(None, [('When', 'About day 7 if long support is expected, day 14 if recovery is likely. High oxygen or PEEP: wait', 'b0'), ('Fire', 'Oxygen under 50% before diathermy near the airway', 'warn'),
                         ('Out before 14 days', 'Intubate from above. Never push it back blind into a fresh track', 'warn'), ('Big bleed', 'Innominate fistula until proved otherwise: tube from above, finger through the hole, press forward on the sternum, theatre', 'warn')], 2, 36, 296, 414)
    return svg(max(y, 280), b + c)


def g23_jehovah():
    b = T(12, 20, 'Refusing blood: what is refused, what is a personal choice', 'f-h', 'start')
    y, c = _cards(None, [('Refused', 'Whole blood, red cells, white cells, platelets, plasma; blood stored in advance', 'warn'),
                         ('Ask each patient', 'Albumin, clotting factors, cell salvage, haemodilution, bypass, dialysis, transplant', 'b1'),
                         ('Fine', 'Crystalloid, iron, erythropoietin, tranexamic acid', 'ok')], 3, 30)
    b += c
    y2, c = _cards('In cardiac surgery', [
        ('Before', 'Raise haemoglobin with iron and erythropoietin. Stop drugs that cause bleeding. Few, small blood tests', 'b0'),
        ('During', 'Tranexamic acid, small circuit, cell salvage if accepted, slow careful haemostasis', 'b1'),
        ('After', 'Early return to theatre for bleeding. Fewer samples. Iron and erythropoietin', 'b0')], 3, y)
    h, d = bars([('Witnesses', 3.7, 'ok'), ('Controls', 7.5, 'b0')], '%', 12, 'Return to theatre for bleeding (Pattakos; other studies found no difference)')
    b += c + f'<g transform="translate(0 {y2})">{d}</g>'
    y3, c = _cards(None, [('Consent', 'Capacity, no pressure, in writing: does the refusal hold even if you would die?', 'b1'), ('Child', 'A child who needs blood in an emergency gets it. If there is time, go to court', 'warn'), ('You may decline', 'But must refer on to a surgeon who will', 'b0')], 3, y2 + h + 2)
    return svg(y3, b + c)


def g23_kawasaki():
    b = T(12, 20, 'Kawasaki disease: why the bypass is an internal thoracic artery', 'f-h', 'start')
    b += _p('M30 90 C80 70 120 72 150 80', 'f-duct') + _e(196, 88, 48, 26, 'f-warn') + T(196, 92, 'giant aneurysm', 'f-s') + _p('M242 92 C264 96 276 100 290 104', 'f-cut') + _p('M290 104 C330 116 360 130 400 160', 'f-duct') + T(282, 78, 'narrow end', 'f-s', 'start')
    b += _p('M340 34 C356 70 366 100 372 138', 'f-duct') + T(352, 48, 'internal thoracic artery', 'f-s', 'start')
    b += T(196, 134, 'clots here', 'f-s') + T(430, 152, 'LAD beyond', 'f-s', 'start')
    h, a = bars([('Internal thoracic artery', 87, 'ok'), ('Vein', 44, 'warn')], '%', 100, 'Grafts open at about 20 years')
    b += f'<g transform="translate(0 166)">{a}</g>'
    y, c = _cards(None, [('114 children, median age 10', 'No operative deaths. 95% alive at 25 years; 60% free of cardiac events', 'ok'), ('When', 'Ischaemia with severe narrowing. No agreed threshold. Can often wait for the child to grow', 'b1'),
                         ('Graft', 'The artery grows with the child. Vein only if there is no choice', 'b0')], 3, 170 + h)
    return svg(y, b + c)


def g23_duct_lesions():
    b = T(12, 20, 'Which way does the duct save the baby?', 'f-h', 'start')
    for x, k in ((180, 0), (540, 1)):
        b += _p(f'M{x-60} 150 L{x-60} 76 Q{x-50} 46 {x-10} 48 L{x+90} 50', 'f-duct') + _p(f'M{x-10} 150 L{x-6} 104 L{x+90} 110', 'f-duct') + line(x + 42, 54, x + 42, 106, 'f-cut')
        b += T(x - 74, 112, 'aorta', 'f-s', 'end') + T(x + 96, 114, 'lungs', 'f-s', 'start') + T(x + 96, 54, 'body', 'f-s', 'start')
        if k == 0:
            b += arrow(x + 58, 60, x + 58, 100) + line(x - 22, 126, x + 6, 134, 'f-cut') + T(x + 10, 146, 'blocked', 'f-s', 'start')
        else:
            b += arrow(x + 58, 100, x + 58, 60) + line(x + 10, 40, x + 18, 60, 'f-cut') + T(x + 12, 36, 'blocked', 'f-s')
    b += T(180, 180, 'Duct feeds the lungs', 'f-h') + T(540, 180, 'Duct feeds the body', 'f-h')
    y, c = _cards(None, [('Blue baby', 'Pulmonary atresia (intact septum, VSD or single ventricle), critical pulmonary stenosis, severe Ebstein, rare Fallot', 'b1'),
                         ('Grey, shocked baby', 'Hypoplastic left heart, interrupted arch, critical aortic stenosis, critical coarctation', 'warn')], 2, 192)
    y2, d = _cards(None, [('Transposition with intact septum', 'Needs mixing, not just a duct. An open duct does not prove the mixing is enough.', 'b0')], 1, y)
    return svg(y2, b + c + d)


def g23_neonatal_heart():
    b = T(12, 20, 'The newborn heart: why it behaves differently', 'f-h', 'start')
    for x, k in ((120, 0), (330, 1)):
        b += _r(x - 90, 40, 180, 80, 'f-b0', 12)
        n = 3 if k == 0 else 7
        for i in range(n):
            yy = 54 + i * (22 if k == 0 else 9)
            b += line(x - 70, yy, x + 70, yy, 'f-cut')
        b += T(x, 138, ['Newborn: few fibres, stiff', 'Calcium comes from outside'] if k == 0 else ['Adult: many fibres', 'Calcium stored inside'], 'f-s')
    b += _r(440, 40, 270, 116, 'f-b1', 9) + T(575, 62, 'Output = rate', 'f-h') + T(575, 84, ['Stroke volume can hardly rise,', 'so a slow heart is a low output.', 'Vagal reflexes slow it easily.'], 'f-s')
    y, c = _cards(None, [('Give calcium', 'Low ionised calcium is badly tolerated', 'warn'), ('Pace or speed up', 'Avoid drugs that weaken or slow', 'warn'), ('Fuel', 'Glucose and lactate, not fatty acids', 'b0'), ('Oxygen', 'Fetal haemoglobin holds on to it until about 6 months', 'b0')], 4, 172)
    return svg(y, b + c)


def g23_child_bypass():
    b = T(12, 20, 'Bypass in a baby: what changes', 'f-h', 'start')
    b += T(120, 46, 'Newborn', 'f-h') + T(360, 46, 'Adult', 'f-h')
    b += _r(60, 56, 60, 84, 'f-b1', 4) + _r(122, 84, 60, 56, 'f-warn', 4) + T(90, 104, 'blood', 'f-s') + T(152, 116, 'prime', 'f-s')
    b += _r(270, 56, 120, 84, 'f-b1', 4) + _r(392, 118, 60, 22, 'f-warn', 4) + T(330, 104, 'blood', 'f-s') + T(422, 133, 'prime', 'f-s')
    b += T(256, 160, 'The prime dilutes a newborn far more, so blood is added (sizes not to scale)', 'f-s')
    b += _r(500, 40, 210, 110, 'f-b0', 9) + T(605, 62, 'Tie the duct first', 'f-h') + T(605, 84, ['A duct or collaterals steal', 'flow from the body and', 'flood the lungs'], 'f-s')
    y, c = _cards(None, [('Flow', 'About 150 mL/kg/min', 'b1'), ('Cold', '18°C for arch work; arrest under 40 min, or low flow, or perfuse the brain', 'b1'), ('Blood gas', 'pH-stat while cooling: more even', 'b0'), ('Afterwards', 'Filter out fluid. Expect low output at 6 to 12 h, JET, pulmonary crises', 'warn')], 4, 176)
    return svg(y, b + c)


def g23_fontan_criteria():
    b = T(12, 20, 'Glenn and Fontan: blood must fall through the lungs without a pump', 'f-h', 'start')
    b += _r(20, 42, 120, 60, 'f-b1', 9) + T(80, 68, ['Veins', '(pressure)'], 'f-s') + arrow(140, 72, 226, 72) + _r(228, 42, 150, 60, 'f-warn', 9) + T(303, 68, ['Lungs', '(resistance)'], 'f-s') + arrow(378, 72, 464, 72) + _r(466, 42, 150, 60, 'f-ok', 9) + T(541, 68, ['One ventricle', '(low filling pressure)'], 'f-s')
    y, c = _cards(None, [('Mean PA pressure', 'About 15 mmHg or less', 'warn'), ('Gradient across the lungs', 'About 6 to 8 mmHg or less', 'warn'), ('Lung resistance', 'Under 2 to 3 WU·m² (Choussat 1977 and TSRA: under 4)', 'warn'), ('Ventricle', 'Good function, tight AV valve, open branch arteries', 'ok')], 4, 118)
    h, a = bars([('Clopidogrel added', 19.1, 'b0'), ('Placebo', 20.5, 'b0')], '%', 30, 'BT shunt: death, transplant or clot by 120 days (CLARINET, 906 infants; P = 0.43)')
    b += c + f'<g transform="translate(0 {y})">{a}</g>'
    return svg(y + h + 4, b)


def g23_lcsg():
    h, a = bars([('Lobectomy (125)', 2.0, 'ok'), ('Limited resection (122)', 6.0, 'warn')], ' per 100 patient-years', 12, 'Lung Cancer Study Group 1995, randomised: local recurrence (P = 0.008)')
    y, c = _cards(None, [('Then', 'Lobectomy stayed the standard. Overall death was 30% higher after limited resection (P = 0.08)', 'b0'), ('Now', 'JCOG0802 and CALGB 140503: tumours of 2 cm or less, better CT and staging. Sublobar resection is accepted', 'ok')], 2, h + 4)
    return svg(y, a + c)


def g23_power():
    b = T(12, 20, 'A trial can be wrong in two ways', 'f-h', 'start')
    b += T(330, 48, 'Truth: no difference', 'f-h') + T(570, 48, 'Truth: a real difference', 'f-h')
    for i, (h, l, c1, m, c2) in enumerate([('Trial says different', ['Type I error (alpha)', 'usually set at 5%'], 'warn', ['Correct', 'power, usually 80 to 90%'], 'ok'), ('Trial says no difference', ['Correct', ''], 'ok', ['Type II error (beta)', 'often too few patients'], 'warn')]):
        y = 60 + i * 70
        b += T(10, y + 36, h, 'f-n', 'start') + _r(214, y, 232, 60, f'f-{c1}', 8) + T(330, y + 27, l, 'f-s') + _r(454, y, 232, 60, f'f-{c2}', 8) + T(570, y + 27, m, 'f-s')
    y, c = _cards(None, [('Bigger trial needed when', 'the difference is small, events are rare, or you want more power', 'b1'), ('Intention to treat', 'Analyse as randomised: keeps the groups fair', 'b0'), ('Per protocol', 'Only those who had the treatment. Important in non-inferiority trials', 'b0')], 3, 208)
    return svg(y, b + c)


# ------------------------------------------------------------ emergencies and scores
def g23_laryngospasm():
    b = T(12, 20, 'Laryngospasm: the cords slam shut', 'f-h', 'start')
    for x, k in ((90, 0), (240, 1)):
        b += _e(x, 100, 54, 60, 'f-b1')
        b += _p(f'M{x} 58 L{x-26} 132 L{x+26} 132 Z', 'f-b0') if k == 0 else _p(f'M{x} 58 L{x} 132', 'f-cut')
        b += T(x, 182, 'Open' if k == 0 else 'Spasm', 'f-h')
    y, c = _cards(None, [('1 Call, stop, clear', 'Stop touching the airway. Suction blood. Remove devices', 'b0'), ('2 Jaw thrust, CPAP', '100% oxygen by mask, not too hard', 'b1'),
                         ('3 Deepen', 'Propofol 0.25 to 0.5 mg/kg IV', 'b1'), ('4 Paralyse', 'Suxamethonium 0.25 to 0.5 mg/kg IV, or 4 mg/kg IM. Then intubate if it may recur', 'warn')], 2, 34, 320, 390)
    y = max(y, 196)
    y2, d = _cards(None, [('Afterwards', 'Empty the stomach. Watch for pulmonary oedema from pulling against closed cords. A tube in the right place rules laryngospasm out.', 'ok')], 1, y)
    return svg(y2, b + c + d)


def g23_anaphylaxis():
    b = T(12, 20, 'Anaphylaxis: adrenaline first, and again at 5 minutes (RCUK 2021)', 'f-h', 'start')
    b += line(30, 74, 690, 74, 'f-l')
    for x, h, l, c in ((10, '0 min', ['Call. Stop the trigger.', 'ADRENALINE', '500 micrograms IM, thigh', 'Lie flat, oxygen'], 'warn'), (188, 'Then', ['IV crystalloid', '500 to 1,000 mL', 'if low pressure', ''], 'b1'), (366, '5 min', ['No better?', 'ADRENALINE again', '500 micrograms IM', ''], 'warn'), (544, 'After 2 doses', ['Refractory: infusion', '1 mg in 100 mL saline', '0.5 to 1 mL/kg/h', 'IM every 5 min till then'], 'warn')):
        b += _c(x + 83, 74, 7, 'f-warn') + T(x + 83, 58, h, 'f-n') + _r(x, 90, 166, 92, f'f-{c}', 8) + T(x + 83, 112, l, 'f-s')
    y, c = _cards(None, [('No rash?', 'Absent in 10 to 20%. Do not wait for it', 'b0'), ('In theatre think of', 'Muscle relaxants, antibiotics, protamine', 'b0'), ('Protamine', 'Pressure falls with a failing right heart: heparin again, back on bypass if needed', 'b1'), ('Airway closing', 'Best intubator now. Nebulised adrenaline is only an extra', 'warn')], 4, 196)
    return svg(y, b + c)


def g23_vent_tof():
    b = T(12, 20, 'Tracheo-oesophageal fistula on the ventilator', 'f-h', 'start')
    b += _r(60, 40, 46, 190, 'f-b1', 6) + _r(120, 40, 34, 190, 'f-b0', 6) + _r(102, 118, 22, 18, 'f-warn', 2)
    b += _p('M84 30 L84 184', 'f-duct') + _e(83, 172, 20, 14, 'f-ok') + _p('M137 30 L137 226', 'f-dash')
    b += T(48, 60, 'trachea', 'f-s', 'end') + T(162, 60, 'oesophagus', 'f-s', 'start') + T(162, 131, 'hole', 'f-n', 'start') + T(162, 176, 'cuff BELOW the hole', 'f-n', 'start')
    y, c = _cards(None, [('Suspect', 'More and more secretions; stomach blows up with the ventilator', 'b0'), ('Now', 'Longer tube, cuff below the hole. Drain the stomach, feed into the jejunum. Antibiotics', 'warn'),
                         ('Then', 'Get off the ventilator first. Pressure breaks the repair', 'b1'), ('Repair', 'One stage: resect trachea, close oesophagus, muscle flap between', 'ok')], 2, 34, 316, 394)
    return svg(max(y, 244), b + c)


def g23_diaphragm_rupture():
    b = T(12, 20, 'Ruptured diaphragm: stomach in the chest', 'f-h', 'start')
    b += _p('M40 220 C30 120 70 44 150 44 C230 44 270 120 260 220 Z', 'f-b0') + _p('M44 196 Q96 146 146 190', 'f-l') + _p('M160 192 Q176 176 190 172 M232 178 Q248 186 258 198', 'f-l')
    b += _p('M196 226 C184 180 190 172 196 160 C176 128 196 98 224 108 C250 118 246 150 230 164 C234 180 236 200 226 226 Z', 'f-warn') + T(214, 136, 'stomach', 'f-s')
    b += T(92, 120, 'right', 'f-s') + T(160, 88, 'left (75% of blunt)', 'f-s') + T(92, 214, 'liver', 'f-s')
    y, c = _cards(None, [('Clues', 'Often silent. Bowel sounds in the chest; stomach tube curls up into it. CT misses some', 'b0'), ('First', 'Stomach tube. Finger sweep before any drain', 'warn'),
                         ('Acute: go through the abdomen', 'Up to 53% have an injury there too. Strong pledgeted sutures', 'b1'), ('Late: either way', 'The chest avoids the adhesions', 'b1')], 2, 34, 284, 426)
    y2, d = _cards(None, [('Look on purpose', 'Left lower chest or upper abdominal stab, stable: laparoscopy. At every trauma laparotomy, inspect both sides', 'ok')], 1, max(y, 234))
    return svg(y2, b + c + d)


def g23_potassium():
    b = T(12, 20, 'High potassium and stroke after heart surgery: the first moves', 'f-h', 'start')
    for i, (h, l, c) in enumerate([('5.5 to 5.9', 'mild', 'b0'), ('6.0 to 6.4', 'moderate', 'b1'), ('6.5 or more', 'severe', 'warn')]):
        b += _r(10 + i * 236, 34, 228, 44, f'f-{c}', 8) + T(124 + i * 236, 54, h + ' mmol/L', 'f-n') + T(124 + i * 236, 70, l, 'f-s')
    y, c = _cards(None, [('ECG changed: protect', 'Calcium gluconate 10%, 30 mL over 10 min', 'warn'), ('Severe: shift', '10 units insulin in 25 g glucose, with salbutamol 10 to 20 mg', 'b1'), ('Remove', 'Zirconium cyclosilicate; dialysis. On bypass: filter it', 'b1'), ('Check', 'At 1, 2, 4, 6 and 24 h. Watch the glucose', 'b0')], 4, 90)
    y2, d = _cards('Stroke', [('Not moving on waking', '70 to 80% are emboli. Call the stroke team', 'warn'), ('CT head, then CT angiogram', 'From arch to top of the head', 'b0'), ('Treatment', 'Clot-busting drugs usually ruled out. Clot retrieval may still be possible', 'b1')], 3, y)
    return svg(y2, b + c + d)


def g23_gcs():
    b = T(12, 20, 'Glasgow Coma Scale: best eye, voice and movement', 'f-h', 'start')
    cols = [('Eyes (4)', ['4 open', '3 to voice', '2 to pain', '1 none']), ('Voice (5)', ['5 oriented', '4 confused', '3 odd words', '2 sounds', '1 none']), ('Movement (6)', ['6 obeys', '5 goes to the pain', '4 pulls away', '3 bends abnormally', '2 straightens', '1 none'])]
    for i, (h, l) in enumerate(cols):
        x = 10 + i * 236
        b += _r(x, 32, 228, 142, 'f-b1', 9) + T(x + 114, 54, h, 'f-h') + T(x + 114, 76, l, 'f-s')
    for i, (h, l, c) in enumerate([('13 to 15', 'mild', 'ok'), ('9 to 12', 'moderate', 'b1'), ('3 to 8', 'severe: think airway', 'warn')]):
        b += _r(10 + i * 236, 186, 228, 46, f'f-{c}', 8) + T(124 + i * 236, 206, h, 'f-n') + T(124 + i * 236, 223, l, 'f-s')
    return svg(242, b)


def g23_childpugh():
    h, a = bars([('A (5 to 6 points)', (0, 3), 'ok'), ('B (7 to 9)', (42, 50), 'b1'), ('C (10 to 15)', 100, 'warn')], '%', 110, 'Mortality of cardiac surgery by Child-Pugh class (older review figures)')
    y, c = _cards(None, [('Five items, 1 to 3 points each', 'Bilirubin, albumin, INR, ascites, encephalopathy', 'b0'), ('Operate', 'Class A, and chosen class B with MELD under 12.7', 'ok'), ('LVAD', 'Risk climbs at MELD 13 to 17', 'warn')], 3, h + 2)
    return svg(y, a + c)


def g23_cotton():
    b = T(12, 20, 'Myer-Cotton grades: how much of the subglottis is blocked', 'f-h', 'start')
    for i, (g, s_, r) in enumerate([('I', 'up to 50%', 34), ('II', '51 to 70%', 27), ('III', 'over 70%', 15), ('IV', 'no opening', 0)]):
        x = 95 + i * 177
        b += _c(x, 92, 48, 'f-warn') + (_c(x, 92, r, 'f-b1') if r else line(x - 14, 78, x + 14, 106, 'f-cut') + line(x + 14, 78, x - 14, 106, 'f-cut'))
        b += T(x, 164, 'Grade ' + g, 'f-h') + T(x, 182, s_, 'f-s')
    b += T(360, 208, 'Measured by the largest tube that passes with a leak at 10 to 25 cmH2O, against the size expected for age', 'f-s')
    return svg(218, b)
