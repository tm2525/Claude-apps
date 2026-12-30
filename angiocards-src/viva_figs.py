#!/usr/bin/env python3
"""Draws the viva pictures from the angiogram app's own 3D model. Usage: viva_figs.py <angio html>. Writes set 'viva' into figs.json and viva_ix.json."""
import sys,json,os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));t=open(sys.argv[1]).read()
k='function armDraw(){';assert t.count(k)==1
t=t.replace(k,'window.__D={M3,proj,RAD,leadGrid,HX,root,D};'+k);open('/tmp/vf.html','w').write(t)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.goto('file:///tmp/vf.html');g.wait_for_timeout(800);r=g.evaluate(open(os.path.join(H,'viva_figs.js')).read());print(e)
    f=json.load(open(H+'/figs.json'));f['viva']=r['out'];json.dump(f,open(H+'/figs.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(r['ix'],open(H+'/viva_ix.json','w'))
    h='<body style="font:12px sans-serif;margin:0;display:grid;grid-template-columns:repeat(6,1fr);gap:4px">'+''.join(f'<div>{k}<br>{r["out"][i][0]}</div>' for k,i in r['ix'].items())
    g.set_viewport_size({'width':1500,'height':900});g.set_content(h);g.screenshot(path='/tmp/vf.png',full_page=True);print(len(r['out']),sum(len(x[0]) for x in r['out'])//1024,'KB');b.close()
