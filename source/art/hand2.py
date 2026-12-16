from poster1 import *
def impression(K):
    # a wet evening near the station; the road is doing half the painting
    P=K>.5; x,y=XY(); hz=560; r=random.Random(4); im=grad([(0,'#5a6fa8'),(.22,'#9b8fc0'),(.40,'#f0b48a'),(.50,'#ffd79a'),(1,'#ffd79a')]); n=noise(2.4,5,3,ax=.8,ay=2.2); im=lin(im,hx('#f4c3b0')*np.ones_like(im),(np.clip((n-.48)*3,0,1)*sst(520,60,y)*.45)[...,None]); im=lin(im,hx('#6a6aa6')*np.ones_like(im),(np.clip((.44-n)*4,0,1)*sst(520,0,y)*.5)[...,None])
    c=Cv()
    for s in(-1,1):
        for i in range(6):
            d=i/5; x0=450+s*(470-d*330); x1=450+s*(470-(d+.2)*330-(8 if i<5 else 0)); t0=hz-(520-d*330)*(1+.12*math.sin(i*2.1+s)); t1=hz-(520-(d+.17)*330)*(1+.12*math.sin(i*2.1+s)); f=lin(hx(('#5a3f6b','#7a4f5f','#4a4a7a','#8a5a5a','#6a5a8a','#8f7a9a')[i]),hx('#d9a9a0'),d*.55); c.poly([(x0+s*30,hz+30),(x0+s*30,t0),(x1,t1),(x1,hz+30)],f)
            for j in range(5):
                for q in range(4): u=(q+.5)/4; xx=x0+(x1-x0)*u; tt=t0+(t1-t0)*u; yy=tt+40+j*(hz-tt-60)/5; 
                if True:
                    for q in range(4):
                        u=(q+.5)/4; xx=x0+(x1-x0)*u; tt=t0+(t1-t0)*u; yy=tt+34+j*(hz-tt-70)/5; w=(x0-x1)*s*.12; w=abs(w); 
                        if r.random()<.62: c.B(xx-w/2,yy,w,(hz-tt)*.075,r.choice(('#ffd36a','#ffb84a','#ffe9a0','#f08a4a')),a=.9)
    c.P('M396 560 L396 372 L410 340 L424 372 L424 330 C424 300 476 300 476 330 L476 372 L490 340 L504 372 L504 560Z','#8f7fb0'); c.P('M424 330 C424 290 476 290 476 330Z','#a08fc0'); c.L(450,296,450,262,'#8f7fb0',4); c.O(450,372,17,'#ffe9a0')
    im=over(im,c); c=Cv()
    # trams of light, umbrellas, taxi
    for s in(-1,1):
        for i in range(4): d=i/4; x0=450+s*(360-d*270); h=300*(1-d*.72); c.L(x0,hz+60*(1-d),x0,hz+60*(1-d)-h,'#2f2a4a',7*(1-d)+2); c.O(x0,hz+60*(1-d)-h,18*(1-d)+6,'#fff3c0')
    P_=[(130,700,1.25,'#c8323a'),(236,664,1.0,'#2f5a9a'),(330,640,.78,'#e8a23a'),(556,636,.76,'#2f7f7a'),(610,676,1.05,'#d8508a'),(404,620,.58,'#3a3a6a'),(502,616,.54,'#c8323a'),(64,650,.9,'#2f7f7a'),(290,742,1.42,'#f0c24a')]
    for X,Y,s,f in sorted(P_,key=lambda q:q[1]): c.push(X,Y,0,s); c.P('M-20 60 L-24 -26 C-18 -44 18 -44 24 -26 L20 60Z',('#2a2748','#3f3358','#2f3f5a')[int(X)%3]); c.L(-8,58,-12,100,'#1f1c38',8); c.L(8,58,12,98,'#1f1c38',8); c.O(0,-54,13,'#8a5a4a'); c.P('M-74 -58 C-66 -116 66 -116 74 -58 C56 -70 40 -68 26 -58 C14 -70 -12 -70 -26 -58 C-40 -68 -58 -68 -74 -58Z',f); c.P('M-60 -66 C-50 -104 -10 -110 0 -110 C-24 -96 -34 -82 -36 -64Z','#fff0d0',a=.35); c.pop()
    c.push(742,752,0,1.62); c.P('M-104 24 L-108 -22 C-96 -34 -76 -36 -62 -38 L-40 -74 C-30 -84 34 -84 46 -74 L66 -38 C84 -36 100 -30 104 -20 L104 24Z','#1c1a30'); c.P('M-40 -74 C-30 -86 34 -86 46 -74 L52 -62 L-48 -62Z','#f2b824'); c.P('M-54 -42 L-36 -68 L2 -68 L2 -42Z M10 -42 L10 -68 L42 -68 L56 -42Z','#b9c4e0'); c.O(-66,26,18,'#12101f'); c.O(66,26,18,'#12101f'); c.O(-100,-8,11,'#fff6c8'); c.O(98,-8,7,'#ff5a3a'); c.pop()
    top=over(im,c); road=np.zeros_like(top); fl=top[::-1].copy(); sh=np.zeros_like(top); Y0=hz+36
    my=np.clip(2*Y0-y,0,H-1); dx=26*np.sin(y*.14)*sst(Y0,H,y)+14*(noise(8,3,9,ax=.6,ay=3)-.5)*8*sst(Y0,H,y); rf=cv2.remap(blur(im,3),(x+dx).astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); rf=cv2.GaussianBlur(rf,(0,0),sigmaX=3,sigmaY=24); rf=rf*np.array([.80,.78,.98],np.float32)*(.92-.25*sst(Y0,H,y))[...,None]
    m=sst(Y0-3,Y0+3,y)[...,None]; b=im*(1-m)+rf*m; g=Cv()
    for X,Y,s,f in P_: g.P(f'M{X-40*s} {Y+96*s} L{X+40*s} {Y+96*s} L{X+26*s} {Y+250*s} L{X-26*s} {Y+250*s}Z',f,a=.62); g.P(f'M{X-18*s} {Y+96*s} L{X+18*s} {Y+96*s} L{X+12*s} {Y+190*s} L{X-12*s} {Y+190*s}Z','#2a2748',a=.6)
    g.P('M560 800 L910 800 L890 900 L590 900Z','#1c1a30',a=.6); g.P('M640 800 L860 800 L840 950 L670 950Z','#f2b824',a=.42); g.P('M540 770 L600 770 L610 1080 L520 1080Z','#fff0b0',a=.6)
    for s in(-1,1):
        for i in range(4): d=i/4; x0=450+s*(360-d*270); g.P(f'M{x0-12*(1-d)-3} {hz+60*(1-d)+40} L{x0+12*(1-d)+3} {hz+60*(1-d)+40} L{x0+16*(1-d)+3} {hz+60*(1-d)+330*(1-d*.6)} L{x0-16*(1-d)-3} {hz+60*(1-d)+330*(1-d*.6)}Z','#ffe9a0',a=.6)
    a=g.arr(); a=(cv2.GaussianBlur(a[0],(0,0),sigmaX=4,sigmaY=16),cv2.GaussianBlur(a[1],(0,0),sigmaX=4,sigmaY=16)); b=over(b,a); src=over(b,c); L_=Cv(); [L_.O(450+s*(360-i/4*270),hz+60*(1-i/4)-300*(1-i/4*.72),18,'#fff3c0') for s in(-1,1) for i in range(4)]; L_.O(580,739,16,'#fff6c8'); src=np.clip(src+blur(L_.arr()[0],26)*1.6+blur(L_.arr()[0],70)*1.2,0,1.1)
    if not P: return np.clip(blur(src,1.2),0,1)
    an=flow(src,9); rd=(y>Y0+20); an=np.where(rd,np.where(noise(30,2,5)>.42,math.pi/2,0.)+(noise(5,3,6)-.5)*.5,np.where(y<hz*.75,.5+(noise(2,3,7)-.5)*2.4,an)).astype(np.float32); s2=src.copy(); j=noise(26,2,8); s2=lin(s2,s2*np.array([.80,.92,1.25],np.float32)+np.array([.02,.03,.08],np.float32),(sst(.5,.62,j)*.34)[...,None]); s2=lin(s2,s2*np.array([1.2,1.0,.74],np.float32)+np.array([.08,.03,0],np.float32),(sst(.5,.38,j)*.30)[...,None]); s2=sat(np.clip(s2,0,1.1),1.16)
    o=paint(s2,[(9000,62,17,.5,.16,.92,.1,5,.0),(26000,40,11,.6,.17,.92,.1,2.4,.05),(52000,24,7.5,.6,.18,.95,.1,1.2,.10),(42000,14,5,.7,.12,.95,.1,.4,.15)],an,under=lin(s2,hx('#c9a48a')*np.ones_like(s2),.35),imp=.0,seed=5); fg=np.clip(sst(540,580,y)*sst(930,850,y),0,1); fg=fg*np.clip(blur((c.arr()[1]>.2).astype(np.float32),5)*1.6,.0,1); o=paint(s2,[(30000,20,6,.5,.10,.95,.1,.5,.05),(52000,11,3.6,.5,.09,.95,.1,.2,.08)],flow(src,3),under=o,imp=.40,seed=6,msk=fg.astype(np.float32)); return np.clip(con(o,1.06,.5),0,1)
def expression(K):
    # the 8:52 local, as felt rather than as seen
    P=K>.5; C=dict(sky='#f25a1c',wall='#1c3f8f',wall2='#7a1f6b',skin='#7fc242',sh='#1f6f6a',hi='#f7e04a',hair='#14123a',coat='#b3122f',eye='#f7f0c0',ln='#12102e',o='#f2a21c',f2='#e85a8a',f3='#3fa0c8') if P else dict(sky='#c9d3d8',wall='#8f9a9a',wall2='#7a8484',skin='#a9785a',sh='#8a5f48',hi='#c4937a',hair='#2a211c',coat='#5a6470',eye='#f2eee8',ln='#4a4440',o='#b9b4a8',f2='#b58a70',f3='#9a7058')
    c=Cv(bg=C['sky']); lw=13 if P else 2.5; k=C['ln']
    # carriage: window bars, doorway, city
    for i in range(9): h=(150,260,190,330,240,300,170,280,210)[i]; c.B(30+i*96,470-h,80,h,C['wall'] if i%2 else C['wall2'],k,lw*.6); [c.B(44+i*96+q*26,490-h+j*38,13,20,C['hi'] if P else '#dfe3e0') for q in(0,1) for j in range(int(h/44))]
    c.B(0,470,900,655,C['wall2']); c.B(0,470,900,26,C['o'],k,lw*.6)
    for x0 in(0,290,590,876): c.B(x0,0,26,1125,C['wall'],k,lw*.6)
    c.B(0,0,900,44,C['wall'],k,lw*.6); c.L(0,92,900,92,C['o'],16); 
    for x0 in(120,250,420,560,700,820): c.L(x0,92,x0,150,k,6); c.P(f'M{x0-26} 190 L{x0} 146 L{x0+26} 190Z',None,C['hi'],9)
    # the others
    def face(X,Y,s,f,sh,a=0,ms=1):
        c.push(X,Y,a,s); c.P('M-120 420 C-116 220 -70 190 0 190 C70 190 116 220 120 420Z',C['wall'] if P else C['coat'],k,lw/s*.8); c.P('M-76 -60 C-76 -150 76 -150 76 -60 C80 40 54 150 0 160 C-54 150 -80 40 -76 -60Z',f,k,lw/s*.8); c.P('M20 -116 C70 -110 78 -60 76 -20 C76 60 50 140 4 158 C30 90 20 40 34 -10 C40 -50 30 -80 20 -116Z',sh); c.P('M-80 -58 C-90 -160 90 -160 80 -58 C50 -96 -50 -96 -80 -58Z',C['hair'],k,lw/s*.6)
        for q in(-1,1): c.O(q*31,-14,17,C['eye'],k,lw/s*.55,ry=11 if not P else 14); c.O(q*31+4,-13,6,k); c.P(f'M{q*31-24} {-38+q*5*ms} L{q*31+22} {-42-q*5*ms}',None,k,lw/s*.7)
        c.P('M-4 -10 L-12 46 L10 48',None,k,lw/s*.6); c.P('M-30 92 C-10 80 14 80 32 92 C14 102 -10 102 -30 92Z',C['coat'] if P else '#8f5a50',k,lw/s*.5); c.pop()
    face(120,430,.92,C['f2'],C['wall2'] if P else C['f3'],-.06); face(778,410,.96,C['f3'],C['wall'] if P else C['sh'],.07,-1); face(300,350,.66,C['o'],C['coat'] if P else C['f3'],.04); face(612,340,.64,C['hi'],C['o'] if P else C['f2'],-.05,-1)
    # him
    c.push(450,700,0,1.62); c.P('M-250 320 C-230 180 -120 160 -60 140 L60 140 C120 160 230 180 250 320Z',C['coat'],k,lw/1.6); c.P('M-40 120 L-46 190 L0 240 L46 190 L40 120Z',C['skin'],k,lw/1.6*.7); c.P('M-46 190 L-90 160 L-70 270 L0 240Z M46 190 L90 160 L70 270 L0 240Z',C['hi'] if P else '#e9e6df',k,lw/1.6*.7)
    c.P('M-98 -80 C-100 -210 100 -210 98 -80 C104 40 70 180 0 196 C-70 180 -104 40 -98 -80Z',C['skin'],k,lw/1.6); c.P('M18 -176 C92 -168 102 -90 98 -60 C102 40 70 176 2 195 C44 110 30 70 48 10 C58 -50 40 -100 18 -176Z',C['sh']); c.P('M-74 -70 C-70 -130 -40 -150 -10 -152 C-40 -110 -50 -60 -56 -10Z',C['hi'])
    for q in(-1,1): c.P(f'M{q*100} -46 C{q*126} -60 {q*130} 10 {q*98} 26Z',C['skin'],k,lw/1.6*.7)
    c.P('M-102 -70 C-120 -220 120 -230 104 -70 C84 -130 40 -140 10 -128 C-30 -140 -80 -130 -102 -70Z',C['hair'],k,lw/1.6*.7)
    for q in(-1,1): c.P(f'M{q*42-34} -14 C{q*42-16} -38 {q*42+16} -38 {q*42+34} -14 C{q*42+16} 8 {q*42-16} 8 {q*42-34} -14Z',C['eye'],k,lw/1.6*.7); c.O(q*42,-14,11,C['coat'] if P else '#4a3020',k,3); c.O(q*42,-14,5,k); c.P(f'M{q*42-30} 18 C{q*42-12} 30 {q*42+12} 30 {q*42+30} 16',None,k if P else C['sh'],lw/1.6*.5); c.P(f'M{q*42-36} {-46-q*6} C{q*42-10} {-62} {q*42+10} {-62} {q*42+36} {-46+q*6}',None,k,lw/1.6*.9)
    c.P('M-6 -20 C-14 20 -24 50 -20 62 C-8 72 12 72 20 60',None,k,lw/1.6*.7); c.P('M-46 112 C-20 94 20 94 46 112 C20 128 -20 128 -46 112Z',C['coat'] if P else '#8f5a50',k,lw/1.6*.6); c.P('M-46 112 L46 112',None,k,lw/1.6*.5)
    c.pop(); c.P('M214 1125 C210 1000 190 900 176 760 L176 160 L236 160 L240 760 C260 880 300 960 320 1125Z' if 0 else 'M40 1125 C60 900 96 700 108 420 L108 170 L172 170 L178 430 C176 720 200 920 250 1125Z',C['coat'],k,lw); c.P('M96 186 C92 130 188 130 184 186 L180 224 L102 224Z',C['skin'],k,lw*.8); [c.L(110+i*18,150,112+i*18,186,k,lw*.5) for i in range(1,4)]
    im=c.rgb()
    if not P: return grain(np.clip(blur(im,.8),0,1),.01)
    x,y=XY(); dx=54*np.sin(y/150+.6)+26*np.sin(y/61+x/300)+.16*(y-562)*np.sin(x/420); dy=40*np.sin(x/170+1.2)+18*np.sin(x/58+y/210)-.10*np.abs(x-450); im=warp(im,dx,dy); an=flow(im,7); s=im.copy(); j=noise(14,3,9); s=s*(.82+.36*j)[...,None]; s=lin(s,hx('#f7e04a')*np.ones_like(s),(sst(.62,.80,noise(9,4,10))*.28)[...,None]); s=lin(s,hx('#1c2f8f')*np.ones_like(s),(sst(.62,.80,noise(9,4,11))*.30)[...,None])
    o=paint(s,[(5200,110,30,.35,.16,.95,.35,3,.0),(15000,70,18,.35,.17,.95,.35,1.6,.05),(26000,42,11,.3,.14,.95,.3,.8,.12),(16000,26,7,.25,.10,.95,.3,.2,.2)],an,under=s,imp=.62,seed=8); return np.clip(con(sat(o,1.16),1.08,.46),0,1)
def cubism(K):
    P=K>.5; oc,um,gr,bl,cr,bk,br='#c79a55','#7a5230','#8f9a94','#4f6a78','#e6d8b4','#1d1a17','#a9713a'; x,y=XY()
    pap=Cv(420,560,'#e2d6b6'); pap.text('THE DAILY',210,44,'bodoni-moda-latin-800',66,bk,1,-1,'m'); pap.L(14,84,406,84,bk,3); r=random.Random(3)
    for col in range(3): [pap.B(18+col*132,(230 if col<2 else 104)+j*11,r.uniform(84,120),4.6,bk,a=.75) for j in range(30 if col<2 else 41)]
    pap.B(18,100,252,116,bk,a=.55); pap.text('CHAI',144,158,'bodoni-moda-latin-900',70,'#e2d6b6',1,0,'m'); pa=pap.s
    wd=noise(1.6,5,5,ax=.5,ay=.5); gr_=np.sin((y*.10+wd*60)); wood=lin(hx('#8a5a2c'),hx('#c08a4a'),(.5+.5*gr_)[...,None]*.6+.2*noise(160,2,6,ax=.1,ay=1.4)[...,None])
    def wsurf(): a=np.dstack([wood[...,::-1],np.ones((H,W,1),np.float32)]); b=(np.clip(a,0,1)*255).astype(np.uint8).copy(order='C'); return cairo.ImageSurface.create_for_data(bytearray(b.tobytes()),cairo.FORMAT_ARGB32,W,H,W*4)
    def kettle(c,top=False):
        if not top:
            c.P('M-150 170 C-190 60 -150 -70 -70 -104 L70 -104 C150 -70 190 60 150 170Z',c.lg(-170,0,170,0,(0,'#6a4420'),(.28,'#d8a95a'),(.42,'#f0d48a'),(.7,'#a8722f'),(1,'#4a2f16')),bk,6); c.P('M-76 -104 C-60 -140 60 -140 76 -104Z',br,bk,5); c.O(0,-146,17,um,bk,5); c.P('M140 60 C210 40 214 -40 250 -86 L288 -74 C270 0 262 100 158 130Z',oc,bk,6); c.P('M-104 -96 C-120 -260 120 -260 104 -96',None,bk,26); c.P('M-104 -96 C-120 -260 120 -260 104 -96',None,um,14)
        else: c.O(0,20,176,c.rg(-40,-20,220,(0,'#f0d48a'),(.6,'#b8823a'),(1,'#5a3a1a')),bk,6); c.O(0,20,90,br,bk,5); c.O(0,20,20,um,bk,5); c.P('M166 -10 L290 -30 L296 20 L170 50Z',oc,bk,6); c.B(-112,8,224,24,um,bk,5)
    def glass(c,top=False):
        if not top: c.P('M-62 -120 L62 -120 L48 120 L-48 120Z','#c9d0c4',bk,6); c.P('M-57 -70 L57 -70 L47 112 L-47 112Z','#a8622a'); c.P('M-57 -70 L57 -70 L55 -44 L-55 -44Z','#d9a566'); [c.L(q*18,-116,q*14,116,'#f0ead6',3,.7) for q in(-2,-1,1,2)]; c.O(0,-120,62,'#e0dcc8',bk,5,ry=12)
        else: c.O(0,0,78,'#d7d8c8',bk,6); c.O(0,0,62,'#b06a2e',bk,4); c.O(-14,-10,26,'#d9a566',ry=12)
    def scene(v,s=1.):
        c=Cv(bg='#9a8f78'); c.B(0,0,900,1125,c.lg(0,0,900,1125,(0,'#b5ab90'),(.5,'#7f8a88'),(1,'#5f5a50')))
        if v==0: c.c.save(); c.poly([(-20,700),(920,640),(980,1200),(-20,1200)],clip=True); c.c.set_source_surface(wsurf(),0,0); c.c.paint(); c.c.restore(); c.poly([(-20,700),(920,640),(980,1200),(-20,1200)],None,bk,6)
        else: c.c.set_source_surface(wsurf(),0,0); c.c.paint(); c.O(450,600,430,None,bk,7); c.O(450,600,412,None,oc,5)
        c.c.save(); c.c.translate(120,(660 if v==0 else 600)); c.c.rotate(-.18 if v!=2 else .12); c.c.scale(1.05,(.62 if v==0 else 1.)); c.c.set_source_surface(pa,0,0); c.c.paint(); c.c.restore()
        c.push(410,(520 if v==0 else 500),(0,.22,-.16)[v],(1.22,1.25,1.45)[v]*s); kettle(c,v==1); c.pop(); c.push(700,(720 if v==0 else 760),(0,0,.14)[v],(1.15,1.3,1.4)[v]*s); glass(c,v==1); c.pop(); return c.rgb()
    if not P: return np.clip(paper(blur(scene(0),.6),.05),0,1)
    S_=[scene(0,1.16),scene(1,1.1),scene(2,1.05)]; R=random.Random(41)
    # cut the sheet with straight strokes of a knife, most of them through the middle
    def cut(poly,p,a):
        n=(-math.sin(a),math.cos(a)); A,B=[],[]; m=len(poly)
        for i in range(m):
            u,v=poly[i],poly[(i+1)%m]; du=(u[0]-p[0])*n[0]+(u[1]-p[1])*n[1]; dv=(v[0]-p[0])*n[0]+(v[1]-p[1])*n[1]
            (A if du>=0 else B).append(u)
            if du*dv<0: t=du/(du-dv); q=(u[0]+(v[0]-u[0])*t,u[1]+(v[1]-u[1])*t); A.append(q); B.append(q)
        return A,B
    ar=lambda p:abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))/2; ce=lambda p:(sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p))
    T=[[(0,0),(W,0),(W,H),(0,H)]]; AN=(1.22,-1.15,.62,-.55,1.57,.18,-.22,1.9)
    for i in range(54):
        w=[ar(p)**.85*math.exp(-math.hypot(ce(p)[0]-450,ce(p)[1]-580)/430) for p in T]; j=w.index(max(w)) if R.random()<.75 else R.choices(range(len(T)),w)[0]; p=T[j]; g=ce(p); A,B=cut(p,(g[0]+R.uniform(-26,26),g[1]+R.uniform(-26,26)),AN[(i*3+R.randrange(3))%8]+R.uniform(-.14,.14))
        if len(A)>2 and len(B)>2 and min(ar(A),ar(B))>1500: T[j]=A; T.append(B)
    o=S_[0].copy(); ln=Cv(); N_=np.random.default_rng(7)
    for i,p in enumerate(T):
        c0=ce(p); d=math.hypot(c0[0]-450,c0[1]-590); v=R.choices((0,1,2),(.58,.20,.22))[0]; a=R.uniform(-.17,.17); s=R.uniform(.92,1.16); M=cv2.getRotationMatrix2D(c0,math.degrees(a),s); M[:,2]+=(R.uniform(-30,30),R.uniform(-30,30)); q=cv2.warpAffine(S_[v],M,(W,H),borderMode=cv2.BORDER_REFLECT)
        c=Cv(); c.poly(p,'#ffffff'); m=c.arr()[1][...,None]; e=R.randrange(len(p)); u,w_=p[e],p[(e+1)%len(p)]; nx,ny=-(w_[1]-u[1]),w_[0]-u[0]; l=math.hypot(nx,ny)+1e-6; D=np.abs((x-u[0])*nx+(y-u[1])*ny)/l; ext=max(abs((z[0]-u[0])*nx+(z[1]-u[1])*ny)/l for z in p)+1; t=np.clip(D/ext,0,1)
        sh=(.50+.66*t**.7) if R.random()<.6 else (1.18-.34*t); tc=hx(R.choice([oc,gr,bl,cr,um,gr,cr])); k=.06+.40*min(1,max(0,(d-230)/330)); q=lin(q,np.ones_like(q)*tc,k)*sh[...,None]; o=o*(1-m)+q*m
        for f in range(len(p)):
            if R.random()<.78: ln.L(*p[f],*p[(f+1)%len(p)],bk,R.choice((2.2,3.2,4.6)),R.uniform(.6,1))
    for a,b,u,v in((0,742,900,212),(118,0,610,1125),(820,0,300,1125),(0,330,900,900)): ln.L(a,b,u,v,bk,3,.75)
    # a few outlines survive whole, or nobody would know what it was
    c=ln; c.push(410,520,0,1.40); c.P('M-104 -96 C-120 -260 20 -270 70 -190',None,bk,5); c.P('M150 170 C190 60 150 -70 70 -104',None,bk,4.5); c.P('M140 60 C210 40 214 -40 250 -86 L288 -74',None,bk,4.5); c.P('M-150 170 C-176 96 -170 20 -140 -30',None,bk,4); c.pop(); c.push(706,726,0,1.36); c.P('M62 -120 L48 120 L-48 120 M-62 -120 L-57 -60',None,bk,4.6); c.O(0,-120,62,None,bk,4.4,ry=14); c.pop(); c.push(250,886,-.2); c.text('LE CHAI' if 0 else 'CHAI',0,0,'bodoni-moda-latin-900',128,bk,.92,2,'m'); c.pop()
    n=noise(60,4,12); o=o*(.90+.20*n)[...,None]; an=((noise(5,2,45)-.5)*2+.7).astype(np.float32); o=paint(o,[(22000,20,7,.3,.06,.5,.0,.3,.02)],an,under=o,imp=.24,seed=3); o=over(o,ln); o=sat(o,.86)*np.array([1.03,1.,.92],np.float32); return grain(vig(np.clip(con(o,1.10,.46),0,1),.2),.02)
M=dict(impression=impression,expression=expression,cubism=cubism)
if __name__=='__main__': cli(M)
