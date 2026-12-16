import glob,os
from fontTools.ttLib import TTFont
B='node_modules/@fontsource/';O='fonts/'
n=0
for d in sorted(glob.glob(B+'*/files')):
    f=d.split('/')[-2]
    L=glob.glob(d+'/*.woff2')
    for p in L:
        b=os.path.basename(p)[:-6]; r=b[len(f)+1:]
        if not any(r.startswith(s+'-') for s in('latin','devanagari','japanese')): continue
        if r.startswith('latin-ext'): continue
        if r.startswith('japanese') and '[' in r: continue
        w=r.split('-')[-2]; st=r.split('-')[-1]
        if w not in('400','700','900','800','300','500','600'): continue
        o=O+b+'.ttf'
        if os.path.exists(o): continue
        try: t=TTFont(p); t.flavor=None; t.save(o); n+=1
        except Exception as e: print(b,repr(e)[:80])
print(n,len(os.listdir(O)))
