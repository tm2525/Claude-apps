// Runs inside the angiogram app page (window.__D). Returns the drawings for the viva cases as [svg, title, caption, class].
(() => {
const {M3, proj, RAD, leadGrid, HX, root, D} = window.__D, f1 = v => (+v).toFixed(1);
const DYE = '#22262d', HIT = '#d9541e';
const DOWN = {LM: ['proximal LAD', 'mid LAD', 'apical LAD', 'D1', 'D2', 'septals', 'proximal LCx', 'distal LCx', 'OM1', 'OM2'],
  'proximal LAD': ['mid LAD', 'apical LAD', 'D1', 'D2', 'septals'], 'mid LAD': ['apical LAD', 'D2'], 'apical LAD': [],
  'proximal LCx': ['distal LCx', 'OM1', 'OM2'], 'distal LCx': ['OM2'], OM1: [], OM2: [], D1: [], D2: [],
  'proximal RCA': ['mid RCA', 'distal RCA', 'PDA', 'posterolateral', 'RV marginal'], 'mid RCA': ['distal RCA', 'PDA', 'posterolateral', 'RV marginal'], 'distal RCA': ['PDA', 'posterolateral'], PDA: []};
// les: {v, at (0-1), sev (0-1), len (fraction), occl, faint, lab, keep:[branches still filling]}
function angio(az, cr, side, les, ans, o = {}) {
  const q = proj(az, cr), skip = o.omit || [], ms = M3.filter(m => (side === 'B' || m.s === side) && !skip.includes(m.n)), all = ms.flatMap(m => m.p.map(q));
  const mm = k => [Math.min(...all.map(v => v[k])), Math.max(...all.map(v => v[k]))], bx = mm(0), by = mm(1), K = Math.min(38, 205 / (bx[1] - bx[0]), 205 / (by[1] - by[0]));
  const ox = (bx[0] + bx[1]) / 2, oy = (by[0] + by[1]) / 2, A = p => { const v = q(p); return [150 + (v[0] - ox) * K, 135 + (v[1] - oy) * K]; };
  let s = '<rect width="300" height="270" fill="#dfe2e5"/>';
  const sp = []; for (let z = -14; z < 14; z += 1.5) sp.push(A([0, -7.4, z]).map(f1).join(' '));
  s += `<path d="M${sp.join('L')}" fill="none" stroke="#c9ccd0" stroke-width="30" stroke-dasharray="17 4"/>`;
  // catheter from the aortic root to the ostium
  const a0 = A(root), os = A(ms[0].p[0]);
  s += `<path d="M${f1(a0[0] + 10)} -4C${f1(a0[0] + 16)} ${f1(a0[1] * .5)} ${f1(a0[0])} ${f1(a0[1])} ${os.map(f1).join(' ')}" fill="none" stroke="#7d848e" stroke-width="3.4"/>`;
  const dead = {}, marks = [];
  les.filter(l => l.occl).forEach(l => DOWN[l.v].forEach(n => { if (!(l.keep || []).includes(n)) dead[n] = l.faint ? 'faint' : 'gone'; }));
  for (const m of ms) {
    const ls = les.filter(l => l.v === m.n), n = m.p.length, pts = m.p.map(A), st = dead[m.n]; if (st === 'gone') continue;
    const W = m.w * 1.45, col = st === 'faint' ? '#a4a9b0' : DYE; let seg = '', prev = null, run = null; const flush = () => { if (run) seg += `<path d="${run.d}" stroke="${run.c}" stroke-width="${run.w}"/>`; run = null; };
    const len = [0]; for (let i = 1; i < n; i++) len.push(len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
    const N = 60, at = t => { const d = t * len[n - 1]; let i = 1; while (i < n - 1 && len[i] < d) i++; const u = (d - len[i - 1]) / Math.max(1e-6, len[i] - len[i - 1]); return [0, 1].map(k => pts[i - 1][k] + (pts[i][k] - pts[i - 1][k]) * u); };
    for (let i = 0; i < N; i++) {
      const t = (i + .5) / N; let w = W, c = col, off = false;
      for (const l of ls) { if (l.occl) { if (t > l.at) { if (l.faint && t > l.at + .22) { c = '#a4a9b0'; w = W * .8; } else off = true; } else if (l.taper && t > l.at - .12) w = W * (1 - .75 * (t - l.at + .12) / .12); }
        else if (l.smooth) { const e = .05, k = Math.min(1, Math.max(0, (t - l.at) / e)) * (l.toEnd ? 1 : Math.min(1, Math.max(0, (l.at + l.len - t) / e))); w = Math.min(w, W * (1 - l.sev * k)); }
        else w = Math.min(w, W * (1 - l.sev * Math.exp(-(((t - l.at) / (l.len || .09)) ** 2)))); }
      if (off) { prev = null; continue; }
      const p = at(i / N), r = at((i + 1) / N), ww = f1(Math.max(w, .9)), key = c + ww; if (prev === key) run.d += 'L' + r.map(f1).join(' '); else { flush(); run = {d: 'M' + p.map(f1).join(' ') + 'L' + r.map(f1).join(' '), c, w: ww}; prev = key; }
    }
    flush();
    s += `<g fill="none" stroke-linecap="round">${seg}</g>`;
    if (ans) ls.forEach(l => { const p = at(l.smooth ? Math.min(.97, l.at + (l.toEnd ? .5 : l.len / 2)) : l.at), R = l.smooth ? 26 : 15; marks.push([p, l, R]); });
  }
  if (ans) {
    marks.forEach(([p, l, R]) => { const rt = l.side ? l.side > 0 : p[0] < 165, x = p[0] + (rt ? R + 5 : -R - 5), y = p[1] + (l.dy || 5);
      s += `<circle cx="${f1(p[0])}" cy="${f1(p[1])}" r="${R}" fill="none" stroke="${HIT}" stroke-width="3"/><text x="${f1(x)}" y="${f1(y)}" text-anchor="${rt ? 'start' : 'end'}" font-size="14" font-weight="700" fill="#b13f0f" stroke="#fff" stroke-width="4" paint-order="stroke">${l.lab}</text>`; });
    const used = marks.map(([p, l]) => [p[0], p[1] + 5]);
    ms.filter(m => m.lab && dead[m.n] !== 'gone').forEach(m => { const i = ['LAD', 'RCA', 'LCx'].includes(m.lab) ? m.p.length >> 1 : m.p.length - 1, e = A(m.p[i]), a = e[0] > 150; let x = e[0] + (a ? 11 : -11), y = e[1] + 4, k = 0;
      if (les.some(l => l.v === m.n && i / m.p.length > .4 && ['LAD', 'RCA', 'LCx'].includes(m.lab) && l.occl)) return;
      while (k++ < 9 && used.some(u => Math.abs(u[1] - y) < 14 && Math.abs(u[0] - x) < 62)) y += 14; used.push([x, y]);
      x = Math.max(4, Math.min(296, x)); y = Math.max(14, Math.min(262, y));
      s += `<text x="${f1(x)}" y="${f1(y)}" text-anchor="${a ? (x > 270 ? 'end' : 'start') : (x < 30 ? 'start' : 'end')}" font-size="13" font-weight="600" fill="#15181d" stroke="#fff" stroke-width="3.5" paint-order="stroke">${m.lab}</text>`; });
  }
  return `<svg viewBox="0 0 300 270" role="img" aria-label="Angiogram drawing">${s}</svg>`;
}
const out = [], ix = {};
const add = (k, svg, t, c = '') => { ix[k] = out.length; out.push([svg, t, (t + ' ' + c).trim(), '']); };
const pair = (k, t, az, cr, side, les, c, o) => { add(k + 'q', angio(az, cr, side, les, false, o), t); add(k + 'a', angio(az, cr, side, les, true, o), t, c); };
const ecg = (k, up, dn, t, c) => { const m = {}; dn.split(' ').filter(Boolean).forEach(l => m[l] = -1); up.split(' ').filter(Boolean).forEach(l => m[l] = 1); const g = leadGrid(m, 'Case'); add(k + 'q', g.replace(/<path([^>]*?)stroke="#[0-9a-f]+"/gi, '<path$1stroke="#15181d"').replace(/(<rect[^>]*?)fill="#[0-9a-f]+"/gi, '$1fill="#fff"'), t); add(k + 'a', g, t, c); };
const T = (x, y, t, o = '') => `<text x="${x}" y="${y}" font-size="13" font-weight="600" fill="#15181d" stroke="#fff" stroke-width="3.5" paint-order="stroke" ${o}>${t}</text>`;
const box = b => `<svg viewBox="0 0 300 270" role="img" aria-label="Case drawing">${b}</svg>`;
// 1 stable three-vessel disease
pair('c1lad', 'Left, RAO cranial', -30, 30, 'L', [{v: 'mid LAD', at: .22, sev: .8, lab: 'LAD 80%'}], '');
pair('c1om', 'Left, RAO caudal', -20, -25, 'L', [{v: 'OM1', at: .3, sev: .75, lab: 'OM1 75%'}], '');
pair('c1rca', 'Right, LAO', 45, 0, 'R', [{v: 'mid RCA', at: .35, occl: true, taper: true, faint: true, lab: 'CTO', side: 1}], 'Late faint filling beyond the block, by collaterals.');
// 2 left main
ecg('c2e', 'aVR V1', 'I II aVL aVF V3 V4 V5 V6', 'ECG', 'ST depression in eight leads, ST elevation in aVR and V1.');
pair('c2lm', 'Left, AP caudal', 0, -30, 'L', [{v: 'LM', at: .72, sev: .82, len: .2, lab: 'left main 80%'}], '');
// 3 inferior with RV
ecg('c3e', 'II III aVF V1 V4R', 'I aVL', 'ECG', 'ST elevation II, III, aVF, V1 and V4R. ST depression I and aVL.');
pair('c3rca', 'Right, LAO', 45, 0, 'R', [{v: 'proximal RCA', at: .55, occl: true, lab: 'proximal RCA', side: 1}], 'Abrupt cut-off before the RV marginal. TIMI 0.');
// 4 anterior with shock
ecg('c4e', 'V1 V2 V3 V4 V5 aVL I aVR', 'II III aVF', 'ECG', 'ST elevation V1 to V5, I, aVL and aVR. ST depression II, III, aVF.');
pair('c4lad', 'Left, AP cranial', 0, 38, 'L', [{v: 'proximal LAD', at: .45, occl: true, lab: 'proximal LAD', side: 1}], 'Cut off before the first diagonal and septal. TIMI 0.');
// 5 after CABG
ecg('c5e', 'II III aVF', 'I aVL', 'ECG', 'New ST elevation II, III, aVF. ST depression I and aVL.');
const aorta = '<rect width="300" height="270" fill="#dfe2e5"/><path d="M118 270C112 190 108 130 122 86 136 44 190 34 214 66" fill="none" stroke="#c3c7cc" stroke-width="62" stroke-linecap="round"/>';
const stump = a => box(aorta + '<path d="M150 -4C150 60 122 130 100 150" fill="none" stroke="#7d848e" stroke-width="3.4"/><circle cx="90" cy="152" r="8" fill="none" stroke="#4a515c" stroke-width="2.5"/><path d="M90 152C76 154 66 160 60 170" fill="none" stroke="#22262d" stroke-width="10" stroke-linecap="round"/>' + (a ? '<circle cx="66" cy="165" r="20" fill="none" stroke="#d9541e" stroke-width="3"/>' + T(12, 206, 'blind stump', 'fill="#b13f0f"') + T(110, 156, 'marker ring') + T(170, 60, 'aorta') : ''));
add('c5gq', stump(false), 'Right vein graft injection, LAO'); add('c5ga', stump(true), 'Right vein graft injection, LAO', 'The graft stops 2 cm from the aorta. Nothing fills beyond it.');
// 6 string sign
const lad6 = 'M150 116C158 150 172 186 196 222 204 234 210 244 212 254';
const lima = a => box('<rect width="300" height="270" fill="#dfe2e5"/><path d="M60 0C64 40 66 70 66 270" fill="none" stroke="#c9ccd0" stroke-width="30" stroke-dasharray="17 4"/><path d="M300 22C262 14 226 18 204 34" fill="none" stroke="#22262d" stroke-width="13" stroke-linecap="round"/><path d="M222 24C224 70 196 110 176 172" fill="none" stroke="#22262d" stroke-width="1.7"/><path d="' + lad6 + '" fill="none" stroke="#8f959d" stroke-width="5"/><path d="M176 172C184 196 190 208 196 222" fill="none" stroke="#22262d" stroke-width="3"/><path d="M155 134C176 142 192 154 200 172M185 200C206 204 222 214 232 230" fill="none" stroke="#8f959d" stroke-width="3"/>' + (a ? T(232, 90, 'LIMA:', 'fill="#b13f0f"') + T(232, 106, 'a thread', 'fill="#b13f0f"') + T(226, 52, 'subclavian') + T(96, 214, 'LAD fills') + T(96, 230, 'faintly') : ''));
add('c6gq', lima(false), 'LIMA injection'); add('c6ga', lima(true), 'LIMA injection', 'Thin along its whole length, but open to the LAD.');
pair('c6lad', 'Native left, AP cranial', 0, 38, 'L', [{v: 'mid LAD', at: .25, sev: .45, lab: 'LAD 45%', side: 1}], 'The native LAD is only moderately narrowed and flows well.');
// 7 anomalous left main on CT
const ct = a => box('<rect width="300" height="270" fill="#3b4048"/><ellipse cx="182" cy="72" rx="52" ry="34" transform="rotate(-10 182 72)" fill="#b9c0c8"/><g fill="#eef0f2"><circle cx="136" cy="142" r="27"/><circle cx="162" cy="178" r="27"/><circle cx="114" cy="180" r="27"/><circle cx="138" cy="166" r="28"/></g><path d="M114 128C92 114 70 116 50 136" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M146 118C160 110 178 114 194 126" fill="none" stroke="#fff" stroke-width="4.5"/><path d="M194 126C212 138 222 150 230 166" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M210 138C230 128 250 130 268 142" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>' + (a ? '<circle cx="168" cy="114" r="19" fill="none" stroke="#ff7a3d" stroke-width="3"/>' + T(150, 66, 'pulmonary artery') + T(120, 176, 'aorta') + T(24, 160, 'RCA') + T(214, 190, 'left main') + T(10, 96, 'slit-like, between', 'fill="#b13f0f"') : ''));
add('c7q', ct(false), 'CT, axial, at the coronary origins'); add('c7a', ct(true), 'CT, axial, at the coronary origins', 'The left main leaves the right sinus and runs between the aorta and pulmonary artery.');
// 8 AS with LAD disease and a missing circumflex
pair('c8lad', 'Left, RAO caudal', -20, -25, 'L', [{v: 'mid LAD', at: .3, sev: .6, lab: 'LAD 60%'}], 'No circumflex fills from this injection.', {omit: ['proximal LCx', 'distal LCx', 'OM1', 'OM2']});
const dot = a => box('<rect width="300" height="270" fill="#dfe2e5"/><path d="M168 -6C172 60 150 90 138 118 122 128 116 150 130 166 146 178 176 176 186 158 194 142 188 124 182 116 196 80 214 60 220 -6Z" fill="#22262d" opacity=".72"/><path d="M130 166C96 190 66 220 44 262M186 158C200 196 160 250 110 268" fill="none" stroke="#b9bec6" stroke-width="2"/><circle cx="112" cy="150" r="6.5" fill="#15181d"/><path d="M196 140C214 146 232 160 244 184" fill="none" stroke="#22262d" stroke-width="6" stroke-linecap="round"/>' + (a ? '<circle cx="112" cy="150" r="16" fill="none" stroke="#d9541e" stroke-width="3"/>' + T(12, 134, 'dot behind', 'fill="#b13f0f"') + T(12, 150, 'the aorta', 'fill="#b13f0f"') + T(222, 40, 'aorta') + T(222, 208, 'RCA') : ''));
add('c8dq', dot(false), 'Aortogram, RAO'); add('c8da', dot(true), 'Aortogram, RAO', 'The circumflex seen end-on behind the root: a retroaortic course.');
// 9 ostial left main
const pr = a => { const w = (x, h, d) => `L${x + 8} ${200 - h}Q${x + 15} ${200 - h - 6} ${x + 22} ${200 - h * .75}L${x + 28} ${d ? 200 - h * .7 : 200 - h * .52}Q${x + 34} ${200 - h * .62} ${x + 40} ${200 - h * .4}L${x + 50} 196`; let p = 'M10 196', x = 10; for (let i = 0; i < 2; i++, x += 50) p += w(x, 120); let q = `M${x} 170`; for (let i = 0; i < 3; i++, x += 56) q += `Q${x + 16} 118 ${x + 30} 140T${x + 56} 170`;
  return box('<rect width="300" height="270" fill="#fff"/>' + [80, 120, 160, 200].map(y => `<path d="M0 ${y}H300" stroke="#e3e6ea"/>`).join('') + `<path d="${p}L110 170" fill="none" stroke="#b0452c" stroke-width="3" stroke-linejoin="round"/><path d="${q}" fill="none" stroke="#b0452c" stroke-width="3"/>` + (a ? T(14, 50, 'in the aorta') + T(140, 50, 'catheter in the ostium', 'fill="#b13f0f"') + T(140, 68, 'damped', 'fill="#b13f0f"') : '')); };
add('c9pq', pr(false), 'Pressure at the catheter tip'); add('c9pa', pr(true), 'Pressure at the catheter tip', 'The pressure falls and the wave flattens as the catheter engages.');
pair('c9lm', 'Left, LAO cranial', 45, 28, 'L', [{v: 'LM', at: .1, sev: .8, len: .2, lab: 'ostium 80%', side: -1}], 'No dye refluxes into the aorta.');
// 10 ischaemic cardiomyopathy
pair('c10l', 'Left, RAO caudal', -20, -25, 'L', [{v: 'proximal LAD', at: .7, occl: true, taper: true, faint: true, lab: 'LAD CTO', keep: []}, {v: 'proximal LCx', at: .6, sev: .88, lab: 'LCx 90%', dy: 22}], '');
pair('c10r', 'Right, LAO', 45, 0, 'R', [{v: 'mid RCA', at: .5, sev: .8, lab: 'RCA 80%', side: 1}], '');
// 11 SCAD
ecg('c11e', 'V2 V3 V4', '', 'ECG', 'ST elevation V2 to V4.');
pair('c11', 'Left, RAO cranial', -30, 30, 'L', [{v: 'mid LAD', at: .45, len: .55, sev: .68, smooth: true, toEnd: true, lab: ''}, {v: 'apical LAD', at: 0, len: 1, sev: .62, smooth: true, toEnd: true, lab: 'long smooth narrowing'}], 'Smooth from the mid LAD to the apex, with an abrupt change in calibre.');
// 12 posterior
ecg('c12e', 'V7 V8 V9', 'V1 V2 V3 V4', 'ECG', 'ST depression V1 to V4. ST elevation V7 to V9.');
pair('c12', 'Left, LAO caudal (spider)', 45, -30, 'L', [{v: 'proximal LCx', at: .5, occl: true, lab: 'circumflex', dy: 26}], 'Cut off before the first marginal. TIMI 0.');
// drawings shared with the Advanced page: k+q hides the name, k+a shows it
const share = (k, set, i, t) => { const e = document.createElement('div'); e.innerHTML = D[set](); const f = e.querySelectorAll('figure')[i], v = f.querySelector('svg'), c = f.querySelector('figcaption'), n = c.querySelector('b').textContent; v.setAttribute('aria-label', 'Case drawing'); add(k + 'q', v.outerHTML, t); add(k + 'a', v.outerHTML, n, c.textContent.slice(n.length).trim()); };
share('c13', 'ellis', 2, 'Right coronary, after a large balloon'); share('c13b', 'ellis', 1, 'A second patient');
share('c14', 'dunning', 1, 'Aortic root, after the catheter was withdrawn'); share('c14b', 'dunning', 2, 'CT, two hours later');
share('c15', 'resternum', 2, 'CT chest, axial'); share('c16', 'unusual', 3, 'Mechanism'); share('c17', 'lm10', 0, 'Evidence');
share('c18', 'unusual', 0, 'LAD'); share('c19', 'endo', 2, 'Artery during acetylcholine'); share('c19b', 'endo', 1, 'Another patient, during acetylcholine');
// ECG first, wall at risk in the answer
ecg('c21a', 'V1 V2 V3 V4 aVR aVL', 'II III aVF V6', 'ECG 1', 'V1 to V4, aVR and aVL up. II, III, aVF and V6 down.');
ecg('c21b', 'V3 V4 V5 V6 II III aVF', '', 'ECG 2', 'V3 to V6 up, with II, III and aVF also up.');
ecg('c21c', 'I aVL V2', 'III aVF', 'ECG 3', 'I, aVL and V2 up. III and aVF down.');
ecg('c21d', 'II III aVF V1 V4R', 'I aVL', 'ECG 4', 'II, III, aVF, V1 and V4R up. I and aVL down.');
ecg('c21e', 'II III aVF V7 V8 V9', 'V1 V2 V3', 'ECG 5', 'II, III, aVF and V7 to V9 up. V1 to V3 down.');
share('w1', 'terrb', 1, 'Wall'); share('w2', 'terrb', 3, 'Wall'); share('w3', 'terrb', 4, 'Wall'); share('w4', 'terrb', 8, 'Wall'); share('w5', 'terrb', 7, 'Wall');
return {out, ix};
})()
