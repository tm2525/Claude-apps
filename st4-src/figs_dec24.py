"""Drawings added 24 December 2026, with the settled conflicts. Original schematics."""
from figs import svg, T, box, line, W


def g24_fitness_2025():
    b = T(12, 22, 'Fitness for lung resection: published ERS/ESTS 2025 cut-offs', 'f-h', 'start')
    xs, w = [180, 358, 536], 170
    for x, t, c in zip(xs, ['Lower risk', 'In between', 'High-risk marker'], ['ok', 'b0', 'warn']):
        b += box(x, 36, w, 28, t, c, 'f-h')
    rows = [('ppoFEV1 and ppoDLCO', ['both 60% or more', 'either under 60%', 'ppoDLCO under 40%'], 'relative'),
            ('Shuttle or 6-min walk', ['400 m or more', 'under 400 m: do CPET', ''], ''),
            ('Stair climb', ['10 m or more', 'under 10 m: do CPET', ''], ''),
            ('CPET: peak VO2', ['15 or more', '12 to 15', 'under 12'], 'relative'),
            ('CPET: VE/VCO2 slope', ['under 35', '35 to 40', 'over 40'], 'absolute')]
    y = 72
    for name, cells, kind in rows:
        b += T(12, y + 24, name, 'f-t', 'start')
        for i, (x, t) in enumerate(zip(xs, cells)):
            if t:
                b += box(x, y, w, 40, [t, kind + ' factor'] if i == 2 else t, ['ok', 'b0', 'warn'][i], 'f-s' if i == 2 else 'f-t')
        y += 48
    b += T(12, y + 14, 'Peak VO2 in mL/kg/min.', 'f-s', 'start')
    b += box(12, y + 24, 694, 60, ['High risk = one absolute factor, or two relative factors',
                                  'Then: non-surgical curative treatment, or surgery in a highly specialised centre'], 'b1', 'f-t')
    return svg(y + 96, b)


def g24_typea_48h():
    b = T(12, 22, 'Type A dissection: dead at 48 hours', 'f-h', 'start')
    rows = [('Old teaching, no operation', 50, 'about 50%', '1 to 2% per hour', 'b0'),
            ('IRAD, medical treatment', 23.7, '23.7%', '0.5% per hour', 'warn'),
            ('IRAD, everyone', 5.8, '5.8%', '', 'b1'),
            ('IRAD, surgery intended', 4.4, '4.4%', '0.09% per hour', 'ok')]
    y, x0, k = 40, 220, 5.0
    for name, v, lab, rate, c in rows:
        b += T(12, y + 21, name, 'f-t', 'start') + box(x0, y, v * k, 32, '', c)
        b += T(x0 + v * k + 10, y + 21, lab + (' (' + rate + ')' if rate else ''), 'f-t', 'start')
        y += 44
    b += line(x0, 34, x0, y - 4, 'f-grid')
    b += T(12, y + 14, 'IRAD 1996 to 2018, 5,611 patients (Harris, JAMA Cardiol 2022). Quote both, and say which is which.', 'f-s', 'start')
    return svg(y + 28, b)
