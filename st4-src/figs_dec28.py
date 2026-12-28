"""Samurai cannulation drawings, 28 December 2026. Original schematics, drawn from the text of the sources only."""
from figs import svg, T, box, line, arrow, W

TRUE, FALSE = 'color-mix(in srgb, #2f7fc1 26%, var(--bg))', 'var(--warnbg)'


def _p(d, w, col, cap='butt', extra=''):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="{cap}"{extra}/>'


def _sh(d, fill, stroke='var(--ink)', w=1.4):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>'


def _cann(d, w=9):
    return _p(d, w + 3, 'var(--ink)', 'round') + _p(d, w, 'var(--bg)', 'round')


def _tag(x, y, s, anchor='middle'):
    return T(x, y, s, 'f-s', anchor)


def _num(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="11" class="f-b1"/>' + T(x, y + 4.5, str(n), 'f-n')


def _arch(ox, oy, tear=False, foot=172):
    """Whole dissected aorta seen from in front: ascending on the viewer's left, false lumen on the outer curve."""
    c = f'M{ox+70} {oy+foot} L{ox+70} {oy+95} C{ox+70} {oy+30} {ox+170} {oy+30} {ox+170} {oy+95} L{ox+170} {oy+foot+14}'
    t = f'M{ox+80} {oy+foot} L{ox+80} {oy+97} C{ox+80} {oy+44} {ox+160} {oy+44} {ox+160} {oy+97} L{ox+160} {oy+foot+14}'
    s = ''
    for x in (99, 120, 141):
        s += _p(f'M{ox+x} {oy+52} L{ox+x} {oy+2}', 15, 'var(--ink)') + _p(f'M{ox+x} {oy+54} L{ox+x} {oy+1}', 12, TRUE)
    s += _p(c, 49, 'var(--ink)') + _p(c, 46, FALSE)
    s += _p(t, 26, 'var(--warn)') + _p(t, 23, TRUE)
    if tear:
        s += _p(f'M{ox+107} {oy+47} L{ox+128} {oy+46}', 7, FALSE)
    return s


def _seg(ox, oy, gap=False, pinch=False):
    """Close-up of the ascending aorta, long axis vertical. False lumen on the viewer's left."""
    if not pinch:
        s = f'<rect x="{ox+60}" y="{oy}" width="100" height="190" fill="{FALSE}" stroke="none"/>'
        s += f'<rect x="{ox+98}" y="{oy}" width="58" height="190" fill="{TRUE}" stroke="none"/>'
        s += line(ox+60, oy, ox+60, oy+190) + line(ox+160, oy, ox+160, oy+190)
        s += line(ox+98, oy, ox+98, oy+190, 'f-cut') + line(ox+156, oy, ox+156, oy+190, 'f-cut')
    else:
        L = f'M{ox+60} {oy} L{ox+60} {oy+22} C{ox+60} {oy+44} {ox+116} {oy+40} {ox+116} {oy+58} L{ox+116} {oy+90} C{ox+116} {oy+108} {ox+60} {oy+106} {ox+60} {oy+126} L{ox+60} {oy+190}'
        R = f'L{ox+160} {oy+190} L{ox+160} {oy+126} C{ox+160} {oy+108} {ox+138} {oy+108} {ox+138} {oy+90} L{ox+138} {oy+58} C{ox+138} {oy+40} {ox+160} {oy+44} {ox+160} {oy+22} L{ox+160} {oy} Z'
        s = _sh(L + R, FALSE)
        l = f'M{ox+98} {oy} L{ox+98} {oy+22} C{ox+98} {oy+44} {ox+119} {oy+44} {ox+119} {oy+58} L{ox+119} {oy+90} C{ox+119} {oy+108} {ox+98} {oy+108} {ox+98} {oy+126} L{ox+98} {oy+190}'
        r = f'L{ox+156} {oy+190} L{ox+156} {oy+126} C{ox+156} {oy+108} {ox+135} {oy+108} {ox+135} {oy+90} L{ox+135} {oy+58} C{ox+135} {oy+44} {ox+156} {oy+44} {ox+156} {oy+22} L{ox+156} {oy} Z'
        s += _sh(l + r, TRUE, 'var(--warn)', 1.8)
    if gap:
        s += f'<path d="M{ox+52} {oy+136} L{ox+142} {oy+150} L{ox+52} {oy+166} Z" fill="var(--panel)" stroke="none"/>'
        s += line(ox+60, oy+137, ox+142, oy+150, 'f-cut') + line(ox+142, oy+150, ox+60, oy+165, 'f-cut')
    return s


def _tape(x1, x2, y, snug=False, tail=26):
    s = f'<rect x="{x1-3}" y="{y-3.5}" width="{x2-x1+6}" height="7" rx="3" fill="var(--ok)"/>'
    s += _p(f'M{x2+2} {y} L{x2+tail} {y+ (0 if snug else 9)}', 4, 'var(--ok)', 'round')
    if snug:
        s += f'<rect x="{x2+4}" y="{y-5}" width="{tail}" height="10" rx="4" class="f-ok"/>'
    return s


def g28_samurai_steps():
    b = T(12, 22, 'Samurai cannulation: open the aorta, see the true lumen, put the cannula in it', 'f-h', 'start')
    b += '<rect x="12" y="34" width="16" height="12" fill="color-mix(in srgb, #2f7fc1 26%, var(--bg))" stroke="var(--ink)"/>' + _tag(34, 45, 'true lumen', 'start')
    b += '<rect x="118" y="34" width="16" height="12" fill="var(--warnbg)" stroke="var(--ink)"/>' + _tag(140, 45, 'false lumen', 'start')
    b += line(232, 40, 252, 40, 'f-cut') + _tag(258, 45, 'dissection flap', 'start')
    b += '<rect x="366" y="36" width="20" height="7" rx="3" fill="var(--ok)"/>' + _tag(392, 45, 'tape (tourniquet)', 'start')
    pw, ph, x0, y0 = 230, 318, 6, 58
    cap = [('Tape', ['Start at the roof of the PA', 'bifurcation. Two tapes round the', 'ascending aorta. Circuits ready,', 'then heparin.']),
           ('Drain', ['100% oxygen, ACT reached, head', 'down. Drain RA and LV vent into', 'the reservoir: about 30 mmHg', 'in 10 to 15 s.']),
           ('Cut', ['Lift the aorta. Cut the outer wall', 'AND the flap together with large', 'scissors. Still see false lumen?', 'Suck it out, then cut the flap.']),
           ('Cannulate', ['24 Fr cannula, line running at low', 'flow, into the true lumen under', 'vision. Do not push it far. Let', 'blood well up to clear the air.']),
           ('Snare', ['Tighten the tapes on the cannula.', 'Pressure is low for 28 to 65 s', '(mean 43 s) in the first series;', 'under 90 s in two others.']),
           ('Flow, then check', ['Full flow 2.4 to 2.5 L/min/m2.', 'Cool; retrograde cardioplegia.', 'Check NIRS both sides, TOE,', 'line pressure, radial and foot.'])]
    for i, (h, c) in enumerate(cap):
        px, py = x0 + (i % 3) * (pw + 9), y0 + (i // 3) * (ph + 10)
        b += f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" class="f-b0"/>' + _num(px + 18, py + 18, i + 1)
        b += T(px + 36, py + 23, h, 'f-h', 'start')
        ox, oy = px + 2, py + 40
        if i in (0, 1, 5):
            hx, hy = ox + 84, oy + 180
            heart = _sh(f'M{hx-60} {hy-6} C{hx-62} {hy-26} {hx+44} {hy-30} {hx+62} {hy-8} C{hx+84} {hy+14} {hx+44} {hy+24} {hx+4} {hy+22} C{hx-40} {hy+22} {hx-58} {hy+14} {hx-60} {hy-6} Z', 'var(--bg)')
            b += _arch(ox, oy, foot=162) + heart
            b += _tag(hx - 34, hy + 6, 'RA') + _tag(hx + 38, hy + 8, 'LV')
        if i == 0:
            b += _tape(ox + 47, ox + 93, oy + 104, tail=20) + _tape(ox + 47, ox + 93, oy + 122, tail=20)
            b += _tag(ox + 42, oy + 60, 'arch', 'end') + _tag(ox + 180, oy + 60, '', 'start')
        if i == 1:
            b += _tape(ox + 47, ox + 93, oy + 104, tail=20) + _tape(ox + 47, ox + 93, oy + 122, tail=20)
            b += _cann(f'M{ox+10} {oy+112} C{ox+10} {oy+146} {ox+18} {oy+164} {ox+34} {oy+172}', 8)
            b += _cann(f'M{ox+6} {oy+196} C{ox+40} {oy+202} {ox+76} {oy+198} {ox+106} {oy+190}', 5)
            b += arrow(ox + 10, oy + 102, ox + 10, oy + 78) + _tag(ox + 4, oy + 68, 'RA line', 'start')
            b += _tag(ox + 146, oy + 202, 'LV vent', 'start') + _p(f'M{ox+142} {oy+199} L{ox+100} {oy+194}', 1, 'var(--ink)')
        if i == 2:
            b += _seg(ox, oy, gap=True) + _tape(ox + 60, ox + 160, oy + 60) + _tape(ox + 60, ox + 160, oy + 84)
            b += _p(f'M{ox+8} {oy+138} L{ox+96} {oy+149}', 4, 'var(--ink)', 'round') + _p(f'M{ox+8} {oy+164} L{ox+96} {oy+153}', 4, 'var(--ink)', 'round')
            b += _tag(ox + 128, oy + 24, 'true') + _tag(ox + 79, oy + 24, 'false')
            b += _tag(ox + 166, oy + 14, 'to arch', 'start') + _tag(ox + 166, oy + 184, 'to root', 'start')
        if i == 3:
            b += _seg(ox, oy, gap=True)
            b += _cann(f'M{ox+10} {oy+186} C{ox+60} {oy+176} {ox+127} {oy+168} {ox+127} {oy+124} L{ox+127} {oy+44}', 13)
            b += _tape(ox + 60, ox + 160, oy + 60) + _tape(ox + 60, ox + 160, oy + 84)
            b += arrow(ox + 127, oy + 34, ox + 127, oy + 8)
            b += _tag(ox + 166, oy + 14, 'to arch', 'start')
        if i == 4:
            b += _seg(ox, oy, gap=True, pinch=True)
            b += _cann(f'M{ox+10} {oy+186} C{ox+60} {oy+176} {ox+127} {oy+168} {ox+127} {oy+124} L{ox+127} {oy+30}', 13)
            b += _tape(ox + 114, ox + 140, oy + 64, True) + _tape(ox + 114, ox + 140, oy + 84, True)
            b += arrow(ox + 127, oy + 20, ox + 127, oy + 2)
            b += _tag(ox + 176, oy + 68, ['snares', 'tight'], 'start')
        if i == 5:
            b += _cann(f'M{ox+6} {oy+150} C{ox+34} {oy+150} {ox+80} {oy+150} {ox+80} {oy+122} L{ox+80} {oy+92}', 9)
            b += _tape(ox + 47, ox + 93, oy + 106, True, 14) + _tape(ox + 47, ox + 93, oy + 122, True, 14)
            b += arrow(ox + 80, oy + 84, ox + 88, oy + 64) + arrow(ox + 106, oy + 58, ox + 138, oy + 60) + arrow(ox + 160, oy + 100, ox + 160, oy + 150)
            b += arrow(ox + 99, oy + 40, ox + 99, oy + 8) + arrow(ox + 141, oy + 40, ox + 141, oy + 8)
        b += f'<rect x="{px+1.5}" y="{py+246}" width="{pw-3}" height="{ph-248}" rx="8" fill="var(--panel)"/>'
        for j, t in enumerate(c):
            b += _tag(px + 10, py + 260 + j * 15.5, t, 'start')
    yb = y0 + 2 * ph + 28
    b += _tag(12, yb, 'Not to scale. RA right atrium; LV left ventricle; PA pulmonary artery. The vent enters by the right superior pulmonary vein.', 'start')
    b += _tag(12, yb + 16, 'Tapes are drawn on the arch side of the cut, where the snare can seal the aorta on the cannula (our reading of the text).', 'start')
    return svg(yb + 28, b)


def g28_samurai_bevel():
    b = T(12, 22, 'Big tear in the arch: turn the bevel away from it', 'f-h', 'start')
    for k, (px, h, cls) in enumerate(((6, 'Wrong: bevel faces the tear', 'warn'), (364, 'Right: bevel faces away', 'ok'))):
        b += f'<rect x="{px}" y="36" width="350" height="272" rx="10" class="f-{cls}"/>' + T(px + 175, 60, h, 'f-h')
        ox, oy = px + 14, 84
        b += _arch(ox, oy, tear=True, foot=190)
        tip = oy + 78
        b += _cann(f'M{ox-4} {oy+176} C{ox+40} {oy+176} {ox+80} {oy+172} {ox+80} {oy+142} L{ox+80} {tip+10}', 11)
        # bevelled tip: open face to the tear (up and right, outer wall) or to the inner curve
        if k == 0:
            b += _sh(f'M{ox+73} {tip+12} L{ox+73} {tip+4} L{ox+87} {tip-12} L{ox+87} {tip+12} Z', 'var(--bg)')
            b += _p(f'M{ox+73} {tip+4} L{ox+87} {tip-12}', 3, 'var(--warn)')
            b += f'<path d="M{ox+80} {tip-10} C{ox+84} {oy+58} {ox+100} {oy+60} {ox+112} {oy+48} C{ox+120} {oy+38} {ox+130} {oy+32} {ox+150} {oy+38}" class="f-l" marker-end="url(#ah)"/>'
            b += arrow(ox + 182, oy + 92, ox + 182, oy + 160)
            t = ['Jet goes through', 'the tear. False', 'lumen fills, true', 'lumen is squeezed.', '', 'NIRS swings; TOE', 'shows flow mostly', 'in the false lumen.']
        else:
            b += _sh(f'M{ox+73} {tip+12} L{ox+73} {tip-12} L{ox+87} {tip+4} L{ox+87} {tip+12} Z', 'var(--bg)')
            b += _p(f'M{ox+73} {tip-12} L{ox+87} {tip+4}', 3, 'var(--ok)')
            b += f'<path d="M{ox+84} {tip-6} C{ox+92} {oy+62} {ox+116} {oy+56} {ox+146} {oy+70}" class="f-l" marker-end="url(#ah)"/>'
            b += arrow(ox + 160, oy + 96, ox + 160, oy + 164)
            t = ['Jet runs along the', 'true lumen past', 'the tear.', '', 'One patient: turning', 'the cannula brought', 'NIRS back and TOE', 'flow improved.']
        b += _tag(ox - 6, oy + 12, 'arch tear', 'start') + arrow(ox + 46, oy + 14, ox + 108, oy + 42, True)
        for j, s in enumerate(t):
            b += _tag(ox + 206, oy + 56 + j * 16, s, 'start')
    b += _tag(12, 328, 'Rotate first. If the lower body is still not perfused, add a femoral cannula on that side.', 'start')
    b += _tag(12, 345, 'Schematic drawn for these notes from Kitamura 2023 (Oper Tech Thorac Cardiovasc Surg).', 'start')
    return svg(356, b)


def g28_samurai_results():
    b = T(12, 22, 'Samurai against other sites: three single-centre series, none randomised', 'f-h', 'start')
    b += '<rect x="12" y="34" width="16" height="12" class="f-ok"/>' + _tag(34, 45, 'Samurai', 'start')
    b += '<rect x="106" y="34" width="16" height="12" class="f-b0" style="fill:var(--line)"/>' + _tag(128, 45, 'other sites', 'start')
    series = [('Kitasato 2018 (61 v 39)', [('30-day death', 5, 8, 'p 0.57'), ('New stroke', 7, 10, 'p 0.51')]),
              ('Mainz 2020 (277 v 251)', [('30-day death', 11.6, 12.0, 'not significant'), ('New neurological event', 8.5, 8.0, 'p 0.98')]),
              ('Osmaniye 2023 (71 v 53)', [('30-day death', 9.9, 9.4, 'p 0.40'), ('New neurological event', 11.3, 15.1, 'p 0.10')])]
    y, x0, k = 60, 200, 22.0
    for name, rows in series:
        b += T(12, y + 14, name, 'f-h', 'start')
        y += 22
        for lab, s, o, p in rows:
            b += T(x0 - 10, y + 23, lab, 'f-t', 'end')
            b += f'<rect x="{x0}" y="{y}" width="{s*k:.0f}" height="16" rx="3" class="f-ok"/>' + _tag(x0 + s*k + 7, y + 13, f'{s}%', 'start')
            b += f'<rect x="{x0}" y="{y+19}" width="{o*k:.0f}" height="16" rx="3" class="f-b0" style="fill:var(--line)"/>' + _tag(x0 + o*k + 7, y + 32, f'{o}%', 'start')
            b += _tag(706, y + 23, p, 'end')
            y += 44
        y += 8
    b += line(x0, 58, x0, y - 10, 'f-grid')
    b += _tag(12, y + 8, 'Surgeons chose the site. In Mainz the Samurai group arrived sicker (shock 26% v 13%).', 'start')
    b += _tag(12, y + 24, 'Small groups: "not significant" does not prove the sites are equal.', 'start')
    return svg(y + 36, b)


def g28_acs_forest():
    """CABG against PCI in acute settings: effect on death, log scale."""
    import math
    rows = [('STEMI + shock, 3 vessels', 'US database 2016 to 2020, preprint', .34, .26, .44, 'OR', 'ok'),
            ('NSTEMI + shock, 3 vessels', 'US database 2016 to 2020, preprint', .41, .31, .54, 'OR', 'ok'),
            ('NSTEMI, multivessel', 'SWEDEHEART 2025, median 7.1 years', .60, .55, .65, 'OR', 'ok'),
            ('NSTE-ACS, multivessel', 'Meta-analysis 2026, long term', .80, .68, .93, 'RR', 'ok'),
            ('Left main, all', 'NOBLE trial, 10 years', 1.08, .85, 1.35, 'HR', 'b1'),
            ('Left main, ACS subgroup', 'NOBLE trial, 10 years', 1.75, 1.01, 3.13, 'HR', 'warn')]
    x0, x1 = 268, 590
    X = lambda v: x0 + (math.log(v) - math.log(.25)) / (math.log(4) - math.log(.25)) * (x1 - x0)
    b = T(12, 22, 'Death after CABG against PCI in acute coronary disease: what each source shows', 'f-h', 'start')
    b += T(X(.5), 46, 'favours CABG', 'f-s') + T(X(2), 46, 'favours PCI', 'f-s')
    y = 62
    for v in (.25, .5, 1, 2, 4):
        b += line(X(v), y, X(v), y + 46 * len(rows), 'f-grid' if v != 1 else 'f-l') + T(X(v), y + 46 * len(rows) + 16, f'{v:g}', 'f-s')
    for i, (n, sub, m, lo, hi, k, c) in enumerate(rows):
        yy = y + 46 * i + 23
        b += T(12, yy - 2, n, 'f-t', 'start') + T(12, yy + 13, sub, 'f-s', 'start')
        b += line(X(lo), yy, X(hi), yy) + f'<circle cx="{X(m):.1f}" cy="{yy}" r="7" class="f-{c}"/>'
        b += T(604, yy + 4, f'{k} {m:.2f} ({lo:.2f}-{hi:.2f})', 'f-s', 'start')
    yb = y + 46 * len(rows) + 38
    b += T(12, yb, 'Green: observational; fitter patients may be chosen for surgery. Blue, red: randomised, no STEMI.', 'f-s', 'start')
    b += T(12, yb + 16, 'SWEDEHEART and NOBLE report PCI against CABG (1.67, 0.93, 0.57); inverted here to match.', 'f-s', 'start')
    return svg(yb + 28, b)


def g28_acs_route():
    b = T(12, 22, 'Acute coronary syndrome: who goes for a stent and who goes for surgery', 'f-h', 'start')
    cols = [('STEMI', 'Primary PCI first', ['PCI not possible or failed,', 'large area at risk: emergency', 'CABG should be considered', '(ESC 2023, IIa C)']),
            ('Cardiogenic shock', 'Open the culprit now', ['Culprit PCI not feasible or', 'unsuccessful: emergency', 'CABG (ESC 2023, I B)']),
            ('Very high-risk NSTEMI', 'PCI: it is faster', ['CABG if a mechanical', 'complication needs', 'surgery anyway']),
            ('Stable NSTEMI,', 'Heart team', ['Choose as for chronic', 'disease: vessels, SYNTAX,', 'diabetes, LV, surgical risk.', '(ESC 2023)'])]
    w, g = 170, 6
    for i, (h, first, s) in enumerate(cols):
        x = 11 + i * (w + g + 1)
        b += box(x, 38, w, 46, [h, 'multivessel or left main'] if i == 3 else [h], 'b0', 'f-h' if i != 3 else 'f-s')
        b += arrow(x + w / 2, 84, x + w / 2, 106)
        b += box(x, 108, w, 44, [first], 'b1' if i < 3 else 'ok', 'f-h')
        b += arrow(x + w / 2, 152, x + w / 2, 174)
        b += box(x, 176, w, 92, s, 'warn' if i < 3 else 'ok', 'f-s')
    b += box(11, 286, 698, 46, ['Papillary muscle, septal or free-wall rupture: call the surgeon now,', 'whatever the coronary plan'], 'warn', 'f-s')
    b += T(12, 352, 'Blue: first move. Red: when the surgeon is called. From the ESC 2023 section in Cardiac 5.', 'f-s', 'start')
    return svg(364, b)
