from t3 import *
from PIL import Image
with Site() as s:
    g=s.page(411,760,True,init=OLD+"window.claude={use:async n=>{const f=async()=>0;f.limits=async()=>({images:true});return f}};"); sh=[]
    g.screenshot(path='/tmp/g0.png'); sh.append('/tmp/g0.png')
    for n,i in enumerate(['cosmic','psychedelic','trucks','minimal','neumorph']):
        g.evaluate(f"document.querySelector('#wall [data-l={i}]').click()"); g.wait_for_timeout(1000); g.screenshot(path=f'/tmp/g{n+1}.png'); sh.append(f'/tmp/g{n+1}.png')
        if i=='minimal': g.tap('#lsw'); g.wait_for_timeout(500); g.screenshot(path='/tmp/g9.png'); sh.append('/tmp/g9.png')
        g.evaluate("document.querySelector('#lx').click()")
    ims=[Image.open(o).convert('RGB').resize((411,760),Image.LANCZOS) for o in sh]; W=Image.new('RGB',(len(ims)*419,760),(120,120,120))
    for n,i in enumerate(ims): W.paste(i,(n*419,0))
    W=W.resize((W.width*1990//W.width,W.height*1990//W.width),Image.LANCZOS); W.save('/tmp/g_all.png'); print(W.size,s.er)
