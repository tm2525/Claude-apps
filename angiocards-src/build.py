#!/usr/bin/env python3
"""Build ../angiocards from cards.json, figs.json and app.html. Usage: python3 build.py"""
import json,os,hashlib,datetime,zoneinfo
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(os.path.dirname(H),'angiocards');os.makedirs(OUT,exist_ok=True)
rd=lambda f:open(os.path.join(H,f),encoding='utf-8').read()
src=json.loads(rd('cards.json'))
PAGES=[('views','Views','angio'),('anatomy','Anatomy and abnormal origins','angio'),('grading','Grading and LV gram','angio'),('decision','Decisions and grafts','angio'),('pitfalls','Culprits and traps','angio'),
 ('territory','ECG and territory','angio'),
 ('trouble','When PCI goes wrong','adv'),('modern','IVUS, OCT, CT and clear arteries','adv'),('rare','Unusual arteries, redo and trials','adv'),
 ('ecgbasic','Rate, axis, intervals, hypertrophy','ecg'),('rhythm','Rhythm and conduction','ecg'),('mi','Infarct patterns','ecg'),('ecgother','Metabolic, pericardium, other','ecg'),('postop','After cardiac surgery','ecg'),('guide','Guidelines, December 2026','guide')]
ix={p[0]:i for i,p in enumerate(PAGES)};TAGS=['picture','guideline','classification','decision','technique','anatomy','pitfall','ECG']
C=[[c['id'],ix[c['page']],c['sec'],c['anchor'],c['q'],c['a'],c['src'],c['tag'],c['fig'] or 0,c['chk']] for c in sorted(src['cards'],key=lambda c:ix[c['page']])]
assert len({c[0] for c in C})==len(C) and {c[7] for c in C}==set(TAGS)
import sys;sys.path.insert(0,H)
from viva_cases import CASES
vx=json.loads(rd('viva_ix.json'));VF=lambda a:[vx[k] for k in a]
V=[{'id':i,'t':t,'s':s,'q':[[q,a,VF(f),VF(g)] for q,a,f,g in st],'src':'; '.join(src),'a':an} for i,t,s,st,src,an in CASES]
used={k for c in CASES for x in c[3] for k in x[2]+x[3]};assert used<=set(vx)
assert len({v['id'] for v in V})==len(V)
d=datetime.datetime.now(zoneinfo.ZoneInfo('Europe/London'))
js=json.dumps({'built':f'{d.day} {d:%B %Y}','tags':TAGS,'old':src['old_order'],'pages':[{'s':s,'t':t,'g':g} for s,t,g in PAGES],'cards':C,'viva':V},ensure_ascii=False,separators=(',',':'))
fj=rd('figs.json');app=rd('app.html');h=hashlib.sha1((js+fj+app).encode()).hexdigest()[:10]
app=app.replace('/*SIZE*/0',str(len(js.encode()))).replace('/*VER*/',h)
W=lambda f,t:open(os.path.join(OUT,f),'w',encoding='utf-8').write(t)
W('cards.json',js);W('figs.json',fj);W('index.html',app)
W('manifest.webmanifest',json.dumps({'name':'Angiogram and ECG cards','short_name':'Angio cards','start_url':'./','scope':'./','display':'standalone','background_color':'#ffffff','theme_color':'#0a5560','icons':[{'src':'icon-192.png','sizes':'192x192','type':'image/png'},{'src':'icon-512.png','sizes':'512x512','type':'image/png','purpose':'any maskable'}]},indent=1))
A=['./','index.html','cards.json?v='+h,'figs.json?v='+h,'manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png']
W('sw.js',"""const CACHE='angiocards-%s';
const ASSETS=%s;
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS.map(u=>new Request(u,{cache:/json.v/.test(u)?'default':'no-cache'})))))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('angiocards-')&&x!==CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url);if(u.origin!==location.origin||!u.pathname.includes('/angiocards/'))return;
e.respondWith(caches.open(CACHE).then(c=>c.match(e.request)).then(r=>r||fetch(e.request).catch(()=>e.request.mode==='navigate'?caches.match('index.html'):Response.error())))});
"""%(h,json.dumps(A)))
W('README.md','# Angiogram and ECG cards\n\nOffline spaced-repetition flashcards for reading coronary angiograms and ECGs: %d cards, %d of them pictures, and %d viva cases with model answers. Built by ../angiocards-src/build.py on the ST4 flashcards design. Progress stays on the device.\n\nFor learning only. Drawings are original schematics.\n'%(len(C),sum(c[7]=='picture' for c in C),len(V)))
S=1024;m=Image.new('RGB',(S,S),'#0a5560');g=ImageDraw.Draw(m)
g.rounded_rectangle([300,190,810,760],44,fill='#6fa3a9');g.rounded_rectangle([214,264,724,834],44,fill='#ffffff')
n=500
for k in range(n+1):
    t=k/n;u=1-t;p=[(300,360),(450,390),(470,600),(640,740)];x,y=[u**3*p[0][q]+3*u*u*t*p[1][q]+3*u*t*t*p[2][q]+t**3*p[3][q] for q in(0,1)];w=(66-26*t)*(1-.72*2.718**(-((t-.5)/.07)**2));g.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill='#22262d')
g.ellipse([384,452,544,612],outline='#e0652d',width=18)
for f,s in(('icon-512',512),('icon-192',192),('apple-touch-icon',180)):m.resize((s,s),Image.LANCZOS).save(os.path.join(OUT,f+'.png'))
print(len(C),'cards',len(V),'vivas',sum(len(v['q']) for v in V),'questions',len(js)//1024,'KB; figs',len(fj)//1024,'KB',h)
