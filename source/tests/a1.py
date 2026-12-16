from t3 import *
print('bytes',build())
with Site() as s:
    g=s.page(init=OLD); g.screenshot(path='/tmp/a_home.png')
    print('lead',g.inner_text('#lead'),'| din',g.inner_text('#din'),'| k',g.evaluate("document.querySelectorAll('.k').length"),'sw',g.evaluate('document.documentElement.scrollWidth'))
    for t in ['looks','words','screen','make']:
        g.click(f'[data-t={t}]'); g.wait_for_timeout(500); print(t,g.evaluate("[document.querySelectorAll('.k').length,document.querySelectorAll('.c').length,document.querySelectorAll('#dgrid .f,#wall .f').length,document.documentElement.scrollWidth,document.documentElement.scrollHeight]"))
    g.click('[data-t=looks]'); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(300)
    g.screenshot(path='/tmp/a_looks_full.png',full_page=True)
    print(s.er,s.c404)
