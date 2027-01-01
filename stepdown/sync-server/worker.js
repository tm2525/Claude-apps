// Stepdown sync. Stores only ciphertext: the code, the key and every patient field stay on the devices.
// Room ids, tokens and document names are derived from the code on the device and mean nothing by themselves.
const MAX_DOC = 120000, MAX_DOCS = 5000, MAX_ROOMS = 20, PAGE = 400, DAY = 864e5;
const HEX32 = /^[0-9a-f]{32}$/, HEX64 = /^[0-9a-f]{64}$/, B64 = /^[A-Za-z0-9+/=]+$/;
const sha = async t => [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)))].map(b => b.toString(16).padStart(2, '0')).join('');

async function readJson(req) {
  if (+(req.headers.get('content-length') || 0) > MAX_DOC + 1000) return null;
  const t = await req.text(); if (t.length > MAX_DOC + 1000) return null;
  try { const j = JSON.parse(t); return j && typeof j === 'object' ? j : null } catch { return null }
}

async function handle(req, env) {
  const url = new URL(req.url), p = url.pathname.split('/').filter(Boolean), db = env.DB, now = Date.now();
  const out = (s, b = {}) => Response.json(b, { status: s });
  if (p[0] !== 'v1' || p[1] !== 'room' || !HEX32.test(p[2] || '')) return out(404, { error: 'not_found' });
  const id = p[2], tok = /^Bearer ([0-9a-f]{64})$/.exec(req.headers.get('authorization') || '')?.[1];
  if (!tok || !HEX64.test(tok)) return out(404, { error: 'no_room' });
  const auth = await sha(tok);

  if (p.length === 3 && req.method === 'POST') {
    await db.prepare('DELETE FROM rooms WHERE seq=0 AND deleted=0 AND created<?').bind(now - DAY).run(); // never used
    const r = await db.prepare('INSERT INTO rooms(id,auth,seq,created,deleted) SELECT ?1,?2,0,?3,0 WHERE (SELECT COUNT(*) FROM rooms WHERE deleted=0)<?4 ON CONFLICT DO NOTHING').bind(id, auth, now, MAX_ROOMS).run();
    return r.meta.changes ? out(201, { ok: true }) : out(409, { error: 'not_created' });
  }

  const room = await db.prepare('SELECT auth,seq,deleted FROM rooms WHERE id=?').bind(id).first();
  if (!room || room.auth !== auth) return out(404, { error: 'no_room' });
  if (room.deleted) return out(410, { error: 'gone' });

  if (p.length === 3 && req.method === 'DELETE') {
    await db.batch([db.prepare('DELETE FROM docs WHERE room=?').bind(id), db.prepare('UPDATE rooms SET deleted=1 WHERE id=?').bind(id)]);
    return out(200, { ok: true });
  }
  if (p.length === 4 && p[3] === 'docs' && req.method === 'GET') {
    const since = Math.max(0, Math.floor(+url.searchParams.get('since')) || 0);
    if (room.seq <= since) return out(200, { seq: room.seq, docs: [], more: false });
    const { results } = await db.prepare('SELECT k,v,seq,d FROM docs WHERE room=? AND seq>? ORDER BY seq LIMIT ?').bind(id, since, PAGE).all();
    const more = results.length === PAGE;
    return out(200, { seq: more ? results[PAGE - 1].seq : Math.max(room.seq, results.length ? results[results.length - 1].seq : 0), docs: results.map(({ k, v, d }) => ({ k, v, d })), more });
  }
  if (p.length === 5 && p[3] === 'doc' && HEX32.test(p[4]) && req.method === 'PUT') {
    const b = await readJson(req); if (!b) return out(413, { error: 'too_large' });
    const { d, base } = b;
    if (!(d === null || typeof d === 'string' && d.length <= MAX_DOC && B64.test(d)) || !Number.isInteger(base) || base < 0) return out(400, { error: 'bad_request' });
    if (base === 0 && (await db.prepare('SELECT COUNT(*) n FROM docs WHERE room=?').bind(id).first()).n >= MAX_DOCS) return out(507, { error: 'full' });
    // one transaction; the write happens only if nobody else changed this document first
    const r = await db.batch([
      db.prepare('UPDATE rooms SET seq=seq+1 WHERE id=?').bind(id),
      db.prepare('INSERT INTO docs(room,k,v,seq,d) VALUES(?1,?2,1,(SELECT seq FROM rooms WHERE id=?1),?3) ON CONFLICT(room,k) DO UPDATE SET v=docs.v+1,seq=excluded.seq,d=excluded.d WHERE docs.v=?4 RETURNING v').bind(id, p[4], d, base)]);
    const row = r[1].results?.[0];
    return row ? out(200, { v: row.v }) : out(409, { error: 'conflict' });
  }
  return out(404, { error: 'not_found' });
}

export default {
  async fetch(req, env) {
    const o = req.headers.get('origin'), ok = o && (env.ORIGINS || '').split(',').includes(o);
    const cors = { 'access-control-allow-origin': ok ? o : 'null', 'access-control-allow-methods': 'GET,PUT,POST,DELETE', 'access-control-allow-headers': 'authorization,content-type', 'access-control-max-age': '86400', vary: 'origin', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' };
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
    let r; try { r = await handle(req, env) } catch { r = Response.json({ error: 'unavailable' }, { status: 503 }) }
    r = new Response(r.body, r); for (const k in cors) r.headers.set(k, cors[k]); return r;
  }
};
