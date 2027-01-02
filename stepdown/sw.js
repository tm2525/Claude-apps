const V='stepdown-41',FILES=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x.startsWith('stepdown')).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
const saved=q=>caches.match(q,{ignoreSearch:true});
async function page(e){const net=fetch(e.request.url,{cache:'no-cache'}).then(async r=>{if(r.ok){const c=await caches.open(V);await c.put('./',r.clone())}return r});e.waitUntil(net.catch(()=>{}));
  const old=await saved('./');if(!old)return net;return Promise.race([net.then(r=>r.ok?r:old).catch(()=>old),new Promise(r=>setTimeout(()=>r(old),3000))])}
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||!e.request.url.startsWith(self.location.origin+'/'))return;e.respondWith(e.request.mode==='navigate'?page(e):saved(e.request).then(r=>r||fetch(e.request)))});
