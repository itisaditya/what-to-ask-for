from t3 import *
from PIL import Image
build()
ids=sys.argv[1].split(',')
with Site() as s:
    g=s.page(init=OLD); out=[]
    for i in ids:
        g.evaluate("document.querySelector('#l').open&&document.querySelector('#l').close()"); g.evaluate(f"document.querySelector('#wall [data-l={i}]').click()"); g.wait_for_timeout(1100)
        a=f'/tmp/v_{i}_1.png'; g.screenshot(path=a)
        # whole dialog as one long strip
        H=g.evaluate("document.querySelector('#l').scrollHeight"); g.set_viewport_size({'width':393,'height':min(3000,H)}); g.wait_for_timeout(350); b=f'/tmp/v_{i}_2.png'; g.screenshot(path=b); g.set_viewport_size({'width':393,'height':800})
        print(i,H,g.evaluate("[document.querySelector('#l').scrollWidth,document.querySelector('#ln').scrollWidth,document.querySelector('#ln').clientWidth,document.querySelector('#ln').style.fontSize,getComputedStyle(document.querySelector('#ln')).fontFamily]")); out.append(b)
    ims=[Image.open(o).convert('RGB') for o in out]; h=max(i.height for i in ims); W=Image.new('RGB',(sum(i.width for i in ims)+20*(len(ims)-1),h),(120,120,120)); x=0
    for i in ims: W.paste(i,(x,0)); x+=i.width+20
    k=2000/max(W.size); W=W.resize((int(W.width*k),int(W.height*k)),Image.LANCZOS) if k<1 else W; W.save('/tmp/v_strip.png'); print(W.size,s.er,s.c404)
