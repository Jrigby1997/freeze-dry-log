"""Builds the stand-alone website copy of Freeze dry log into ./site from ./index.html.
Run again after any change to index.html:  python build_site.py"""
import os, json, re, hashlib
from PIL import Image, ImageDraw
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.join(here,'site'); os.makedirs(out,exist_ok=True)
s=open(os.path.join(here,'index.html'),encoding='utf-8').read()
assert s.count('const SITE=false;')==1
s=s.replace('const SITE=false;','const SITE=true;')
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s)
head='''<meta name="description" content="Freeze dry log: weigh your freeze dryer trays before and after, and get the exact water to add back to each bag or jar.">
<meta name="theme-color" content="#0a5291">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Freeze Dry">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
'''
s=s.replace('<title>Freeze dry log</title>\n','<title>Freeze dry log</title>\n'+head,1)
VER=hashlib.sha1(s.encode()).hexdigest()[:8]
open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(s)
json.dump({"name":"Freeze dry log","short_name":"Freeze Dry","start_url":"./","scope":"./","display":"standalone",
 "background_color":"#ffffff","theme_color":"#0a5291",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},
          {"src":"icon-512-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},
 open(os.path.join(out,'manifest.webmanifest'),'w'),indent=1)
open(os.path.join(out,'sw.js'),'w').write('''// Lets the app open with no signal. Pages are fetched fresh when online.
const C='fdlog-%s';
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(['./','index.html','manifest.webmanifest','icon-192.png'])));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{if(res.ok&&res.type==='basic'&&!res.redirected){const cp=res.clone();caches.open(C).then(c=>c.put('index.html',cp))}return res}).catch(()=>caches.match('index.html')));return}
 e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok||res.type==='opaque'){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res})))});
'''%VER)
def icon(n,pad=0.0,path=None):
    S=n*4; im=Image.new('RGBA',(S,S),(10,82,145,255)); d=ImageDraw.Draw(im)
    k=S*(1-2*pad)/34; ox=oy=S*pad
    P=lambda x,y:(ox+x*k,oy+y*k)
    # water drop: circle bottom + triangle top
    cx,cy,r=17,18.2,7.6
    d.ellipse([P(cx-r,cy-r),P(cx+r,cy+r)],fill=(159,211,255,255))
    d.polygon([P(17,4),P(cx-r*0.93,cy-2.6),P(cx+r*0.93,cy-2.6)],fill=(159,211,255,255))
    d.polygon([P(5,27.5),P(29,27.5),P(26.8,31),P(7.2,31)],fill=(255,255,255,255))
    im.resize((n,n),Image.LANCZOS).save(os.path.join(out,path))
icon(192,0.08,'icon-192.png'); icon(512,0.08,'icon-512.png'); icon(512,0.18,'icon-512-maskable.png'); icon(180,0.08,'apple-touch-icon.png')
print('built site/ version',VER)
