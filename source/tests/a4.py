from t3 import *
from PIL import Image
build()
with Site() as s:
    g=s.page(init=OLD); shots=[]
    def sh(n,w=450): g.wait_for_timeout(w); g.screenshot(path=f'/tmp/d_{n}.png'); shots.append(f'/tmp/d_{n}.png')
    g.tap('#wall [data-l=wasteland]'); g.wait_for_timeout(700); g.tap('#ld [data-d="1"]'); g.tap('#lsw'); sh('out',700); g.tap('#lsw'); print('after back: cap hidden',g.evaluate("document.querySelector('#lcap').hidden")); g.tap('#lx')
    for q in ['glowing signs in rain','broken world','old computer game','indian truck','looks like a spy film','cheap newspaper dots','sad robot','apple glass','crowded','looks cheap','wedding','dark app for coders','scary hallway','gold','my grandmother saree']:
        g.fill('#dq',q); g.wait_for_timeout(250); print(q,'->',g.inner_text('#din'),'|',g.evaluate("[...document.querySelectorAll('#wall .k .n')].slice(0,6).map(e=>e.textContent).join(', ')"),'||',g.evaluate("[...document.querySelectorAll('#dgrid .f .n')].slice(0,5).map(e=>e.textContent).join(', ')"))
    g.fill('#dq','glowing signs in rain'); g.evaluate('scrollTo(0,0)'); sh('search',900); g.fill('#dq','zzzz'); print(g.inner_text('#din')); g.fill('#dq','')
    g.tap('[data-t=words]'); g.evaluate('scrollTo(0,0)'); sh('words',900); g.evaluate("document.querySelectorAll('#wall .fam')[3].scrollIntoView()"); sh('words2',900)
    g.evaluate("document.querySelectorAll('#wall .fam')[1].scrollIntoView()"); g.tap('[data-more=L]'); g.wait_for_timeout(300); print('more',g.evaluate("document.querySelectorAll('[data-g=L] .c').length")); g.evaluate("document.querySelectorAll('[data-g=L] .c')[12].scrollIntoView()"); sh('words3',500)
    g.evaluate("document.querySelectorAll('[data-g=L] .c')[2].click()"); sh('wordopen',900); g.tap('#lx')
    g.tap('[data-t=looks]'); g.evaluate("document.querySelector('#f-after').scrollIntoView()"); g.wait_for_timeout(500)
    g.tap('#wall [data-l=wasteland]'); g.wait_for_timeout(400); g.tap('#lmk'); g.tap('#lx'); sh('circled',500)
    g.tap('[data-t=make]'); g.fill('#want','a story for a friend\'s café. Must say: open till 2 am'); g.tap('[data-i=story]'); g.tap('#dm'); g.tap('#dx'); g.evaluate('scrollTo(0,0)'); g.tap('#go'); g.wait_for_timeout(400); print('---\n'+g.input_value('#bt')+'\n---'); sh('brief'); g.tap('#bx')
    print(g.evaluate("localStorage.getItem('reel-sheet-1')")); print(s.er,s.c404)
    ims=[Image.open(o).convert('RGB').resize((393,800),Image.LANCZOS) for o in shots]; W=Image.new('RGB',(4*401,2*808),(120,120,120))
    for n,i in enumerate(ims[:8]): W.paste(i,(n%4*401,n//4*808))
    W.save('/tmp/d_all.png'); print(len(ims))
