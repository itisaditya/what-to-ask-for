from t3 import *
from PIL import Image
build()
MOCK="""
window.claude={use:async n=>{if(n!=='sample')return null;const f=async()=>({text:'',truncated:false});f.limits=async()=>({images:true});
f.json=async(p,o)=>{window.__p=p;window.__o=o;window.__img=o.images&&o.images[0]&&[o.images[0].type,o.images[0].size];await new Promise(r=>setTimeout(r,600));
 if(window.__fail)throw {code:window.__fail,message:'x'};
 return {name:'Neon-noir',also:'neo-noir, rainy neon city',sure:'fairly sure',why:'Almost everything is black and only the signs give light.',match:['neonnoir','cyberpunk','nonsense'],words:[{t:'Specular reflection',m:'The wet road works like a broken mirror.',w:'bottom half, on the road.'},{t:'Silhouette',m:'A person shown only as a dark shape.',w:'middle'},{t:'<img src=x onerror=alert(1)>',m:'Should show as plain text.',w:''},{t:'Practical light',m:'A lamp you can see in the picture.',w:'the signs'}],one:'The darkness around the signs',say:'Night street in heavy rain, nearly black, lit only by coloured signs.'}};return f}};
"""
with Site() as s:
    g=s.page(init=OLD+MOCK); shots=[]
    def sh(n,w=450): g.wait_for_timeout(w); g.screenshot(path=f'/tmp/e_{n}.png'); shots.append(f'/tmp/e_{n}.png')
    print('button',g.evaluate("document.querySelector('#nb').hidden")); sh('home')
    g.tap('#nb'); sh('nm0'); g.set_input_files('#nf','out/neonnoir_a.png'); g.wait_for_timeout(900); sh('nm1'); g.tap('#ng'); g.wait_for_timeout(200); print('while',g.inner_text('#ng'),g.inner_text('#ns')); g.wait_for_timeout(1500); sh('nm2')
    print(g.inner_text('#nr')); print('img',g.evaluate('window.__img'),'opts',g.evaluate('Object.keys(window.__o)'),'prompt len',g.evaluate('window.__p.length'),'injected',g.evaluate("document.querySelectorAll('#nr img').length"))
    g.evaluate("document.querySelector('#nm').scrollTop=99999"); sh('nm3')
    for c in ('not_granted','rate_limited','boom'):
        g.evaluate(f"window.__fail='{c}'"); g.evaluate("document.querySelector('#ng').scrollIntoView()"); g.tap('#ng'); g.wait_for_timeout(1000); print(c,'->',g.inner_text('#ns'),'|',g.inner_text('#ng'),g.evaluate("document.querySelector('#ng').disabled"))
    g.evaluate("window.__fail=null"); g.tap('#ng'); g.wait_for_timeout(1400); g.tap('#nr .mx >> nth=0'); g.wait_for_timeout(700); print('jump',g.inner_text('#ln'),g.evaluate("[document.querySelector('#nm').open,document.querySelector('#l').open]"))
    g.set_input_files('#nf',files=[{'name':'x.png','mimeType':'image/png','buffer':b'notapicture'}]); g.wait_for_timeout(300); print('bad file ->',g.evaluate("document.querySelector('#ns').textContent"))
    g.evaluate("document.querySelector('#ls').scrollIntoView({block:'center'})"); g.fill('#lth','a chai stall'); sh('say'); print('say:',g.inner_text('#lsay')); g.tap('#lnx'); g.wait_for_timeout(500); print('carries:',g.inner_text('#lsay')[:60])
    print(s.er,s.c404); 
    ims=[Image.open(o).convert('RGB').resize((393,800),Image.LANCZOS) for o in shots]; W=Image.new('RGB',(len(ims)*401,800),(120,120,120))
    for n,i in enumerate(ims): W.paste(i,(n*401,0))
    W.save('/tmp/e_all.png'); print(len(ims))
    k=s.page(1240,900,False); k.screenshot(path='/tmp/f_home.png'); k.click('#wall [data-l=ukiyoe]'); k.wait_for_timeout(900); k.screenshot(path='/tmp/f_look.png'); print('desk sw',k.evaluate("[document.documentElement.scrollWidth,document.querySelector('#l').scrollWidth,document.querySelector('#l').clientWidth]")); k.click('#ld [data-d="1"]'); k.wait_for_timeout(300); k.screenshot(path='/tmp/f_look2.png'); k.keyboard.press('ArrowRight'); k.wait_for_timeout(500); print('arrow',k.inner_text('#ln')); k.keyboard.press('Escape'); k.wait_for_timeout(200); print('esc closes',k.evaluate("document.querySelector('#l').open"))
    k.click('[data-t=words]'); k.wait_for_timeout(700); k.screenshot(path='/tmp/f_words.png'); print(s.er,s.c404)
