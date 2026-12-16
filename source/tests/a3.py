from t3 import *
from PIL import Image
build()
with Site() as s:
    g=s.page(init=OLD); shots=[]
    def sh(n): g.wait_for_timeout(450); g.screenshot(path=f'/tmp/c_{n}.png'); shots.append(f'/tmp/c_{n}.png')
    g.tap('#wall [data-l=neonnoir]'); g.wait_for_timeout(900); print('focus',g.evaluate("[document.activeElement.id,document.activeElement.tagName]")); sh('open')
    g.tap('#ld [data-d="3"]'); sh('pin_low'); g.tap('#lcap'); print('closed',g.evaluate("document.querySelector('#lcap').hidden")); g.tap('#ld [data-d="0"]'); g.tap('#lcap'); print('tour',g.inner_text('#lcap').replace('\n',' / ')); sh('pin_high'); g.tap('#lsw'); sh('out'); print('btn',g.inner_text('#lsw')); g.tap('#lsw')
    g.tap('#lp',position={'x':200,'y':60}); print('bare',g.evaluate("document.querySelector('#lp').className")); sh('bare')
    g.tap('#lp',position={'x':200,'y':60}); print('bare off',g.evaluate("document.querySelector('#lp').className"))
    g.tap('#lt button >> nth=2'); g.wait_for_timeout(700); sh('tapword')
    g.tap('#lmk'); sh('circled'); g.tap('#lnx'); g.wait_for_timeout(600); print('next',g.inner_text('#ln'),'|',g.inner_text('#li'),'|',g.evaluate("document.querySelector('#l').scrollTop")); 
    for _ in range(2): g.tap('#lpv'); g.wait_for_timeout(200)
    print('back2',g.inner_text('#ln')); g.tap('#lpv'); g.wait_for_timeout(300); print('wrap',g.inner_text('#ln'),g.inner_text('#li'))
    g.evaluate("document.querySelector('#l').scrollTop=99999"); g.wait_for_timeout(200); sh('bottom'); g.tap('#lm .mx'); g.wait_for_timeout(500); print('mix ->',g.inner_text('#ln')); g.tap('#lx')
    for i in('psychedelic','neumorph','impossible','midcentury','editorial','filmposter'):
        g.evaluate(f"document.querySelector('#wall [data-l={i}]').click()"); g.wait_for_timeout(700); print(i,g.evaluate("[document.querySelector('#ln').style.fontSize,document.querySelector('#ln').offsetHeight,document.querySelector('#ln').scrollWidth]")); g.tap('#lx')
    print(s.er,s.c404)
    ims=[Image.open(o).convert('RGB').resize((393,800),Image.LANCZOS) for o in shots]; W=Image.new('RGB',(4*401,2*808),(120,120,120))
    for n,i in enumerate(ims[:8]): W.paste(i,(n%4*401,n//4*808))
    W.save('/tmp/c_all.png'); print(len(ims))
