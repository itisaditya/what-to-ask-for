from t3 import *
build()
with Site() as s:
    g=s.page(init=OLD)
    def go(room,a,b):
        g.evaluate('scrollTo(0,0)'); g.tap(f'[data-r={room}]'); g.tap(f'[data-t={a}]'); g.wait_for_timeout(300); g.evaluate('scrollTo(0,3000)'); g.wait_for_timeout(200); g.tap(f'[data-t={b}]'); g.wait_for_timeout(500); print(room,a,'->',b,'scrollY',g.evaluate('Math.round(scrollY)'),'nav top',g.evaluate("Math.round(document.querySelector('nav').getBoundingClientRect().top)"))
    go('design','looks','words'); go('design','words','looks'); go('reels','look','voice')
    print(s.er)
