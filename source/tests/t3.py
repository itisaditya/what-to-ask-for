import json,subprocess,time,sys,re,base64,glob,urllib.parse
from playwright.sync_api import sync_playwright
F='node_modules/'
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); sys.path.insert(0,'.')
from make_page import build
def ff(n,path,w='400',st='normal',ur=''):
    return "@font-face{font-family:'%s';font-weight:%s;font-style:%s;%ssrc:url(data:font/woff2;base64,%s)}"%(n,w,st,ur,base64.b64encode(open(F+path,'rb').read()).decode())
def css_for(url):
    out=''
    for fam in urllib.parse.parse_qs(urllib.parse.urlparse(url).query).get('family',[]):
        n=fam.split(':')[0]; slug=n.lower().replace(' ','-'); ax=fam.split(':')[1] if ':' in fam else 'wght@400'
        if n=='Archivo': out+=ff('Archivo','@fontsource-variable/archivo/files/archivo-latin-wght-normal.woff2','100 900'); continue
        it='ital' in ax.split('@')[0]; vals=ax.split('@')[1].split(';')
        for v in vals:
            p=v.split(','); w=p[-1]; s='italic' if it and p[0]=='1' else 'normal'
            for sub in('latin','devanagari'):
                g=glob.glob(F+f'@fontsource/{slug}/files/{slug}-{sub}-{w}-{s}.woff2')
                if g: out+=ff(n,g[0][len(F):],w,s,'unicode-range:U+0900-097F,U+200C-200D,U+20A8,U+20B9,U+25CC;' if sub=='devanagari' else '')
                elif sub=='latin': print('NO FONT',n,w,s)
    return out
class Site:
    def __enter__(s): s.sv=subprocess.Popen(['python3','-m','http.server','8125','-d','..'],stdout=-3,stderr=-3); time.sleep(1); s.p=sync_playwright().start(); s.b=s.p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--autoplay-policy=no-user-gesture-required']); s.er=[]; s.c404=[]; return s
    def page(s,w=393,h=800,mob=True,init=None,scale=2):
        c=s.b.new_context(viewport={'width':w,'height':h},device_scale_factor=scale if mob else 1,is_mobile=mob,has_touch=mob)
        c.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body=css_for(r.request.url),content_type='text/css',headers={'access-control-allow-origin':'*'}))
        if init: c.add_init_script(init)
        g=c.new_page(); g.on('pageerror',lambda e:s.er.append(str(e))); g.on('response',lambda r:s.c404.append(r.url) if r.status>=400 else None)
        g.goto('http://localhost:8125/'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(1200); return g
    def __exit__(s,*a): s.b.close(); s.p.stop(); s.sv.terminate()
OLD="try{if(!localStorage.getItem('reel-sheet-1'))localStorage.setItem('reel-sheet-1',JSON.stringify({look:['ukiyoe'],voice:['hm_omega'],style:['matchbox'],about:'old pick'}))}catch(e){}"
