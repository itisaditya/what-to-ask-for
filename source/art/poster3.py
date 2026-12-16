from poster2 import *
def sneaker(c,x,y,a,s,k,hi,fl=1):
    c.push(x,y,a,s*fl,s)
    c.P('M-128 34 C-136 6 -132 -60 -122 -104 C-96 -116 -60 -118 -34 -110 C-26 -86 -10 -58 18 -36 C54 -16 104 -12 124 10 C134 20 134 34 130 42 L-126 46Z',k); c.P('M-134 34 L134 34 C140 46 138 62 126 66 L-124 66 C-136 62 -138 46 -134 34Z',hi); c.P('M-134 48 L136 48',None,k,3); c.P('M62 -20 C92 -18 120 -8 130 14 C134 24 132 34 128 36 L66 36 C56 16 54 -4 62 -20Z',hi)
    [c.L(-38+i*15,-96+i*17,-14+i*14,-104+i*17,hi,5) for i in range(5)]; c.P('M-122 -100 C-96 -112 -60 -114 -34 -106',None,hi,4); c.P('M-60 -20 C-40 0 -10 20 40 26',None,hi,2.4); c.P('M-118 -60 L-92 -60 L-92 30',None,hi,3); c.pop()
def grunge(K):
    P=K>.5; b=noise(1.6,6,61); d=noise(3.2,6,62); y=XY()[1]
    im=lin(hx('#c9b883'),hx('#4d5a48'),sst(.34,.66,b)[...,None]); im=lin(im,hx('#8f3f1a')*np.ones_like(im),(sst(.52,.74,d)*.85)[...,None]); im=im*(1.12-.55*sst(300,1125,y))[...,None] if P else grad([(0,'#b9c6c4'),(1,'#e6e2d2')])
    c=Cv(); k='#0c0a07'
    for i,(y0,y1,sg,w) in enumerate(((60,120,90,5),(118,160,110,7),(250,236,120,9),(330,300,96,4))): c.curve([(x,y0+(y1-y0)*(x/900)+sg*(1-((x-450)/470)**2)) for x in range(-20,940,60)],None,k,w)
    wy=lambda x:250+(236-250)*(x/900)+120*(1-((x-450)/470)**2)
    c.P('M806 0 L846 0 L862 1125 L790 1125Z',k); c.B(700,40,230,18,k); c.B(716,150,200,16,k); [c.B(716+i*62,22,14,22,k) for i in range(4)]; [c.B(728+i*56,132,14,22,k) for i in range(4)]
    for x in(250,268,296,120): q=wy(x); c.P(f'M{x-15} {q-4} C{x-18} {q-26} {x-6} {q-40} {x+3} {q-36} L{x+14} {q-32} L{x+4} {q-28} C{x+10} {q-18} {x+6} {q-4} {x-2} {q-2} L{x-16} {q+16}Z',k)
    lx=468; ly=wy(lx); hi='#e9dfbd' if P else '#f7f4ea'
    for dx,tx_,ty in((-8,344,548),(0,366,566),(9,600,618),(16,622,604)): c.curve([(lx+dx,ly-6),(lx+dx*1.6,ly+110),(tx_,ty)],None,hi,6)
    c.P(f'M{lx-16} {ly+6} C{lx-44} {ly-26} {lx+44} {ly-30} {lx+18} {ly+8} C{lx+40} {ly+44} {lx+64} {ly+62} {lx+52} {ly+84} M{lx-10} {ly+8} C{lx-40} {ly+38} {lx-46} {ly+70} {lx-30} {ly+92}',None,hi,7)
    sneaker(c,352,676,.95,1.18,k if P else '#2c4a6b',hi); sneaker(c,612,728,-.82,1.18,k if P else '#2c4a6b',hi,-1)
    im=over(im,c)
    if P:
        st_=np.clip(1-np.abs(noise(1.2,5,31)-.52)*26,0,1)*.35; im=im*(1-st_[...,None]*np.array([.5,.7,1.],np.float32)); R=np.random.default_rng(4); sc=Cv()
        for _ in range(150): x,yy,a,l=R.uniform(0,900),R.uniform(0,1125),R.normal(1.5,.35),R.exponential(80); sc.curve([(x,yy),(x+math.cos(a)*l*.5+R.normal(0,5),yy+math.sin(a)*l*.5),(x+math.cos(a)*l,yy+math.sin(a)*l)],None,'#f2e8c8' if R.random()<.7 else '#0a0806',R.uniform(.5,2.2),R.uniform(.25,.8))
        im=over(im,sc); F='courier-prime-latin-700'
        L_=[('nothing',30,900,'anton',262,'#efe5c6',-.05,-12,.96),('is',70,1030,'special-elite',112,'#0a0806',.10,-6,1),('Fi',226,1036,'playfair-display-latin-900',196,'#d1421a',-.03,-4,.97),('X',428,1012,'ultra',236,'#efe5c6',.10,0,.97),('ed',668,1050,'anton',176,'#d1421a',-.08,-4,.97)]
        for j,(t,x,yy,f,s_,col,a,tr,al) in enumerate(L_):
            q=Cv(); q.push(x,yy,a); q.text(t,0,0,f,s_,'#ffffff',1,tr,'l'); q.pop(); m=q.arr()[1]; n=noise(26,6,70+j); wr=np.clip((n-np.quantile(n,.13))*16,0,1); gh=np.roll(m,(8,-11),(0,1)); im=tint(im,np.clip(gh-m,0,1)*wr,col,.28); im=tint(im,m*wr,col,al)
        q=Cv(); q.push(54,66,.02); q.text('side b / recorded in a garage',0,0,F,33,'#0a0806',.95,-3,'l'); q.pop(); q.push(60,98,-.03); q.text('tape 4 tape 4 ta',0,0,F,25,'#0a0806',.9,5,'l'); q.pop()
        for i,t in enumerate(('3:47','4:12','2:58','do not adjust your set','9:01')): q.push(50+i*9,400+i*33,(-.04,.02,-.02,.05,-.06)[i]); q.text(t,0,0,F,(40,30,46,20,36)[i],'#efe5c6',.9,(-2,6,-5,-1,9)[i],'l'); q.pop()
        q.push(770,470,1.57); q.text('UNPLUGGED, UNWELL',0,0,'stardos-stencil-latin-700',50,'#d1421a',.95,2,'m'); q.pop(); im=over(im,q)
        d=np.clip((noise(260,2,41)-.76)*18,0,1); im=lin(im,hx('#efe4c0')*np.ones_like(im),(d*.5)[...,None]); e=np.minimum(np.minimum(XY()[0],900-XY()[0]),np.minimum(y,1125-y)); b=np.clip((46*noise(9,5,51)**1.2-e*.62)/7,0,1); im=lin(im,hx('#0b0906')*np.ones_like(im),b[...,None]); return np.clip(grain(con(im,1.12,.42)*np.array([1.05,.99,.84],np.float32),.10,.9),0,1)
    c=Cv(); c.text('nothing is fixed',450,960,'inter-latin-700',96,'#1c2a30',1,-2,'m'); c.text('side b / recorded in a garage',450,1030,'inter-latin-500',32,'#1c2a30',1,0,'m'); return np.clip(over(im,c),0,1)
def piece(im,src,poly,dst,ang=0.,sc=1.,edge=7,seed=1,K=1.,tone=None):
    """scissor-cut a polygon out of src and lay it on im. poly in src px, dst = where its centre goes"""
    r=random.Random(seed); p=np.array(poly,float); ce=p.mean(0); a=math.cos(ang)*sc; b=math.sin(ang)*sc; M=np.float32([[a,-b,dst[0]-a*ce[0]+b*ce[1]],[b,a,dst[1]-b*ce[0]-a*ce[1]]])
    s=src if tone is None else tone(src); s=cv2.warpAffine(s.astype(np.float32),M,(W,H),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); q=p@M[:,:2].T+M[:,2]
    if K>.5:
        c=Cv(); c.poly([tuple(v) for v in q],'#ffffff'); m=c.arr()[1]; e=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*edge+1,2*edge+1))); e=np.clip((blur(e,2.2)+(noise(60,3,seed+3)-.5)*.30-.5)*6+.5,0,1); e=np.maximum(e,m)
        im=im*(1-.50*np.roll(blur(e,7),(11,9),(0,1)))[...,None]; im=im*(1-.35*np.roll(blur(e,2),(3,3),(0,1)))[...,None]; im=tint(im,e,'#f7f2e4'); return im*(1-m[...,None])+s*m[...,None]
    c=Cv(); c.poly([tuple(v) for v in q],'#ffffff'); m=blur(c.arr()[1],34); m=np.clip(m*1.25-.1,0,1); return im*(1-m[...,None])+s*m[...,None]
def ell(cx,cy,rx,ry=None,n=34,j=1.5,seed=1): r=random.Random(seed); ry=ry or rx; return [(cx+math.cos(a)*(rx+r.uniform(-j,j)),cy+math.sin(a)*(ry+r.uniform(-j,j))) for a in np.linspace(0,6.2832,n,endpoint=False)]
def collage(K):
    P=K>.5; im=flat('#d9c7a0'); n=noise(5,5,3); g=noise(330,1,4); im=im*(.90+.16*n+.06*(g-.5))[...,None]
    def torn(im,y0,y1,col,seed,x0=-99,x1=999,tex=None):
        q=noise(9,5,seed); t=XY()[1]+(q-.5)*70; u=XY()[0]+(q-.5)*50; m=((t>y0)&(t<y1)&(u>x0)&(u<x1)).astype(np.float32); m=blur(m,.8); e=blur(cv2.dilate(m,np.ones((9,9),np.uint8)),1.)
        if P: im=im*(1-.4*np.roll(blur(e,6),(9,5),(0,1)))[...,None]; im=tint(im,e,'#fbf6e8')
        else: m=blur(m,40)
        return im*(1-m[...,None])+(tex if tex is not None else flat(col)*(.93+.14*noise(7,4,seed+1))[...,None])*m[...,None]
    im=torn(im,-90,470,'#1f5f6b',11); gp=flat('#f0ead8'); x,y=XY(); gp=gp*(1-.22*((x%30<1.6)|(y%30<1.6))[...,None]*np.array([1,.6,.3],np.float32)); im=torn(im,700,1400,'#f0ead8',15,tex=gp); im=torn(im,120,620,'#e2542c',19,590,1200)
    go=load('golden'); tr=load('travel'); ey=load('glitch','b'); no=load('nouveau'); sy=load('symmetry')
    bw=lambda s:np.clip(con(np.repeat(lum(s)[...,None],3,2),1.45,.45)*np.array([1.,.96,.86],np.float32),0,1)
    moon=gl('''vec3 img(vec2 p){float r=length(p);float a=fbm(p*3.+2.),c=0.;for(int i=0;i<26;i++){float f=float(i);vec2 q=vec2(h1(f*3.1)-.5,h1(f*7.7)-.5)*1.7;float s=.03+.14*pow(h1(f*1.7),3.);float d=length(p-q);c+=S(s*1.25,s,d)*-.10+S(s*.16,.0,abs(d-s))*.22;}float v=.82-.38*S(.45,.62,a)+c+.10*fbm(p*14.);v*=.70+.45*dot(normalize(vec3(p,sqrt(max(1.-r*r,0.)))),normalize(vec3(-.6,.5,.6)));return vec3(v)*vec3(1.,.97,.88);}''',aa=2)
    if P:
        c=Cv()
        for i,a in enumerate(np.linspace(0,6.2832,40,endpoint=False)): c.push(430+math.cos(a)*300,380+math.sin(a)*300,a); c.poly([(0,-10),(66 if i%2 else 44,0),(0,10)],('#e2542c','#f0b43a','#f7f2e4')[i%3]); c.pop()
        e=c.arr()[1]; im=im*(1-.4*np.roll(blur(e,4),(6,5),(0,1)))[...,None]; im=over(im,c)
    im=piece(im,moon,ell(450,562,540,540,n=90,j=3),(430,380),.2,.54,8,2,K)
    im=piece(im,ey,[(150,610),(170,540),(230,470),(310,420),(420,392),(520,396),(620,430),(700,480),(760,560),(786,640),(720,690),(620,730),(500,748),(380,738),(260,700)],(436,384),-.07,.68,6,3,K)
    im=piece(im,tr,[(0,720),(0,440),(70,424),(160,494),(300,304),(400,430),(425,452),(520,384),(610,472),(760,334),(860,444),(900,410),(900,720)],(450,690),0,1.06,7,5,K,tone=bw)
    im=piece(im,go,[(0,640),(120,622),(260,644),(330,630),(560,646),(700,630),(900,648),(900,1125),(0,1125)],(450,1010),-.03,1.1,8,6,K)
    im=piece(im,sy,[(62,468),(112,394),(318,392),(322,328),(450,238),(580,328),(584,392),(790,392),(848,468),(834,890),(66,890)],(690,742),.05,.46,6,8,K)
    pk=[(318,520),(360,478),(430,470),(500,492),(560,512),(598,470),(590,410),(556,352),(535,300),(548,220),(548,168),(600,150),(662,160),(690,200),(664,262),(716,318),(664,340),(645,392),(670,500),(662,580),(610,650),(690,740),(772,840),(800,920),(720,985),(560,980),(420,980),(250,978),(110,890),(108,800),(240,690),(400,650),(340,590)]
    im=piece(im,no,pk,(236,810),-.05,.62,6,7,K)
    c=Cv()
    if P:
        c.push(160,74,-.06); c.B(-122,-36,244,72,'#f7f2e4'); c.text('LOOK UP.',0,0,'special-elite',52,'#1b1b1b',1,0,'m'); c.pop(); c.push(668,1060,.04); c.B(-196,-30,392,60,'#1b1b1b'); c.text('it was already looking',0,0,'special-elite',30,'#f7f2e4',1,0,'m'); c.pop()
        c.push(846,330,1.45); c.B(-70,-20,140,40,'#efe3bd',a=.85); c.pop(); c.push(56,600,-.7); c.B(-60,-18,120,36,'#efe3bd',a=.85); c.pop()
        c.push(806,96,.12); c.B(-60,-74,124,150,'#000000',a=.25); c.poly([(-64,-78),(60,-78),(60,72),(-64,72)],'#f7f2e4'); c.B(-54,-68,104,130,'#2f8f87'); c.text('2',-2,-12,'abril-fatface',92,'#f7f2e4',1,0,'m'); c.text('PAISE',-2,44,'oswald-latin-600',21,'#f7f2e4',1,3,'m'); c.pop()
        for r_ in(46,39): c.O(752,150,r_,None,'#1b1b1b',2.4,a=.75)
        [c.curve([(786,126+i*12),(818,118+i*12),(848,128+i*12),(890,118+i*12)],None,'#1b1b1b',2.4,.75) for i in range(4)]
    im=over(im,c); return grain(np.clip(im*np.array([1.,.985,.95],np.float32),0,1),.03)
def riso(K):
    P=K>.5; PK,YE,BL='#ff4c82','#ffd400','#2b5fd9'; pa=flat('#f5f0e1')*(.97+.05*noise(300,1,3))[...,None]; Y,R_,B=Cv(),Cv(),Cv(); w='#ffffff'
    mg='M-20 -170 C60 -190 150 -120 160 -10 C170 110 90 200 -10 196 C-120 190 -170 80 -150 -20 C-136 -100 -90 -154 -20 -170Z'
    R_.O(450,430,322,w); M_=[(330,470,-.35,1.18),(602,560,.55,1.06),(420,792,.12,1.0)]
    for x,y,a,s in M_: Y.push(x,y,a,s); Y.P(mg,w); Y.pop()
    lf='M0 0 C40 -50 120 -70 250 -40 C180 10 80 40 0 0Z'
    LV=[(300,262,-2.5,1.1),(330,262,-.95,.92),(690,386,-.75,.80),(662,372,-2.3,.72),(438,586,-.35,.86),(120,700,.5,.8),(776,824,-1.9,.9),(150,900,-.5,.7)]
    for x,y,a,s in LV: Y.push(x,y,a,s); Y.P(lf,w); Y.pop(); B.push(x,y,a,s); B.P(lf,w); B.c.set_operator(cairo.OPERATOR_DEST_OUT); B.P('M8 0 C80 -20 160 -38 236 -40',None,w,5); [B.L(50+i*36,-12-i*6,70+i*36,-40+abs(i-2)*3-6,w,3.4) for i in range(5)]; [B.L(50+i*36,-10-i*6,76+i*34,12-i*7,w,3.4) for i in range(5)]; B.c.set_operator(cairo.OPERATOR_OVER); B.pop()
    for x,y,a,s in M_: B.push(x,y,a,s); B.P('M-20 -170 C-30 -200 -14 -216 4 -226',None,w,14); B.pop()
    pk=R_.arr()[1]*1.; sh=np.zeros((H,W),np.float32); bs=np.zeros((H,W),np.float32)
    for x,y,a,s in M_:
        q=Cv(); q.push(x,y,a,s); q.P(mg,w); q.pop(); m=q.arr()[1]; g=sst(-60,190,(XY()[0]-x)*.8+(XY()[1]-y)*.45); pk=pk*(1-m); sh=np.maximum(sh*(1-m),m*g); bs=bs*(1-m)+m*sst(90,230,(XY()[0]-x)*.5+(XY()[1]-y)*.9)*.55
    hp=halftone(sh*.95,9,75,1.1); hb=halftone(bs,9,15,1.); pk=np.maximum(pk,hp); bb=np.maximum(B.arr()[1],hb); T=Cv(); T.text('MANGO',450,1004,'sigmar-one',176,w,1,-4,'m'); t=T.arr()[1]
    S_=Cv(); S_.text('aam, for three months only',450,1096,'josefin-sans-latin-700',34,w,1,1,'m')
    for i in range(22): a=i*math.pi*2/22; S_.L(450+math.cos(a)*346,430+math.sin(a)*346,450+math.cos(a)*(392 if i%2 else 372),430+math.sin(a)*(392 if i%2 else 372),w,9)
    yy=Y.arr()[1]; tsh=np.roll(t,(9,10),(0,1)); pk=np.maximum(pk,t); bb=np.maximum(np.maximum(bb,tsh),S_.arr()[1]); yy=np.maximum(yy,np.roll(t,(-6,-7),(0,1)))
    def plate(m,sd,dx,dy,a):
        M=cv2.getRotationMatrix2D((450,562),a,1.); M[:,2]+=(dx,dy); m=cv2.warpAffine(m,M,(W,H)); n=noise(330,1,sd); s=noise(12,5,sd+1); return np.clip(m*(1-np.clip((n-.60)*3.2,0,1)*.55)*(.86+.22*s),0,1)
    yy,pk,bb=plate(yy,21,-5,4,.12),plate(pk,31,6,-3,-.22),plate(bb,41,0,5,.06); im=pa
    if P:
        for m,c in((yy,YE),(pk,PK),(bb,BL)): im=im*(1-m[...,None]+m[...,None]*(hx(c)*.97+.03))
    else:
        for m,c in((pk,PK),(yy,YE),(bb,BL)): im=tint(im,sst(.2,.5,m),c)
    return np.clip(im,0,1)
def maximal(K):
    P=K>.5; r=random.Random(9); H1='#ff4f6d'; D='#12332c'; G1,G2,G3='#1f6b52','#3c9a6b','#a8c65a'; ye='#f4b52e'; cr='#fbe9cf'; pu='#5a2a6b'; bl='#2f6fb3'; k='#3a0d1c' if P else '#222222'
    if not P: D,G1,G2,G3='#3f7dd1','#f0832e','#b0d94a','#8a4fc9'
    h_=(lambda i=0:H1) if P else (lambda i=0:('#17b5c9','#c9d94a','#8a4fc9','#f0832e','#2fae5f','#b36b2a')[i%6]); c=Cv(bg=D)
    def flower(x,y,s,i,n=8):
        c.push(x,y,r.uniform(0,6),s)
        for q in range(n): c.push(0,0,q*2*math.pi/n); c.P('M0 0 C-26 -24 -22 -70 0 -82 C22 -70 26 -24 0 0Z',h_(i),'#7a1230' if P else k,3); c.P('M0 -12 L0 -56',None,cr,3); c.pop()
        c.O(0,0,20,ye,k,3); [c.O(math.cos(a)*11,math.sin(a)*11,3,k) for a in np.arange(0,6.2,.9)]; c.pop()
    def leaf(x,y,s,a,f): c.push(x,y,a,s); c.P('M0 0 C30 -40 90 -52 150 -20 C96 18 40 26 0 0Z',f); c.P('M6 0 C50 -10 100 -20 140 -20',None,D,4); c.pop()
    for i in range(130): leaf(r.uniform(-60,900),r.uniform(-30,760),r.uniform(.45,.95),r.uniform(0,6.28),(G1,G2,G3,G1)[i%4])
    for i in range(22): flower((i%5)*212+(106 if (i//5)%2 else 0)-20+r.uniform(-14,14),(i//5)*168+20,r.uniform(.62,.86),i)
    for i in range(40): c.O(r.uniform(0,900),r.uniform(0,740),7,ye,k,2)
    im=c.rgb()*(.80 if P else 1.)
    for (n,x,y,w,fr) in(('travel',76,70,176,ye),('destijl',300,42,130,H1 if P else '#2fae5f'),('nouveau',648,60,190,ye),('bauhaus',472,62,134,cr),('swiss',84,336,128,H1 if P else '#17b5c9')):
        a=load(n); h=int(w*1.25); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); c=Cv(); b=15; c.B(x-b+6,y-b+10,w+2*b,h+2*b,'#000000',a=.35); c.B(x-b,y-b,w+2*b,h+2*b,fr,k,4)
        for i in range(int((w+2*b)/15)): c.O(x-b+9+i*15,y-b+7,4,k); c.O(x-b+9+i*15,y+h+b-7,4,k)
        im=over(im,c); im[y:y+h,x:x+w]=a
    c=Cv(); c.B(0,820,900,305,'#7a1f3a' if P else '#d9c35a'); [c.poly([(i*64-40,820),(i*64+24-40,820),((i*64-8)*1.5-240,1125),((i*64-44)*1.5-240,1125)],'#8f2a46' if P else '#8fbf6a') for i in range(17)]
    c.O(450,1010,430,ye,k,5,ry=108); c.O(450,1010,392,pu if P else '#2fae5f',ry=94); c.O(450,1010,330,H1 if P else '#17b5c9',ry=76); c.O(450,1010,250,D,ry=56); [c.O(450+math.cos(a)*361,1010+math.sin(a)*85,12,cr,ry=8) for a in np.arange(0,6.28,.26)]; [c.O(450+math.cos(a)*290,1010+math.sin(a)*66,13,ye,ry=8) for a in np.arange(0,6.28,.35)]; [c.L(450+math.cos(a)*430,1010+math.sin(a)*108,450+math.cos(a)*452,1010+math.sin(a)*122,ye,4) for a in np.arange(0.05,3.1,.06)]
    sf=H1 if P else '#8a4fc9'; sp='M120 880 L120 640 C120 560 180 520 250 540 C330 470 570 470 650 540 C720 520 780 560 780 640 L780 880Z'; c.P(sp,sf,k,6); c.c.save(); c.P(sp,clip=True); [c.B(x,460,15,430,'#ffd9d0' if P else '#b0d94a') for x in range(110,800,46)]; c.c.restore(); c.P(sp,None,k,6)
    c.B(176,742,548,84,'#c92c4c' if P else '#17b5c9',k,5,r=26); [c.O(206+i*40,784,6,ye) for i in range(13)]
    for s,x in((1,96),(-1,804)): c.P(f'M{x} 890 L{x} 690 C{x} 640 {x+s*86} 640 {x+s*86} 690 L{x+s*86} 890Z',sf,k,6); c.O(x+s*43,692,30,ye,k,5); c.O(x+s*43,692,13,k)
    for x in(140,760): c.B(x-9,888,18,34,ye,k,4)
    [c.L(126+i*13,880,126+i*13,904,ye,5) for i in range(50)]; c.L(110,880,790,880,ye,9)
    for x,y,a,f,g in((262,668,-.22,bl,cr),(650,668,.2,G2,ye),(340,690,.16,ye,k)): c.push(x,y,a); c.P('M-74 -66 Q0 -54 74 -66 Q62 0 74 66 Q0 54 -74 66 Q-62 0 -74 -66Z',f,k,5); [c.O(qx*28,qy*26,8,g) for qx in(-1.6,-.5,.5,1.6) for qy in(-1.4,0,1.4)]; [c.O(sx*76,sy*68,9,H1 if P else k,k,3) for sx in(-1,1) for sy in(-1,1)]; c.pop()
    le='#f2a93a'; c.P('M420 742 C410 660 440 600 500 590 C580 580 640 640 646 742Z',le,k,6); c.P('M640 730 C720 740 752 700 740 650 C734 630 760 620 764 644 C776 710 720 776 636 760Z',le,k,6)
    for s in(-1,1): c.O(476+s*48,518,20,le,k,6); c.O(476+s*48,520,9,H1 if P else k)
    c.O(476,566,66,le,k,6,ry=58); c.O(476,590,33,cr,ry=24); c.P('M464 580 L488 580 L476 594Z',k); c.P('M476 594 L476 604 M476 604 Q464 614 454 606 M476 604 Q488 614 498 606',None,k,4)
    for s in(-1,1): c.O(476+s*26,556,11,'#e8f0a0',k,4); c.O(476+s*26,556,4.5,k,ry=9)
    q=random.Random(4)
    for _ in range(46):
        x,y=q.uniform(436,632),q.uniform(620,732)
        if ((x-530)/100)**2+((y-735)/122)**2<1: a=q.uniform(0,6); c.O(x,y,8.5,None,k,4.4,a0=a,a1=a+4.4); c.O(x,y,2.4,'#b36a1a')
    for x,y in((446,530),(476,520),(506,530),(428,562),(524,562)): c.O(x,y,5,k)
    [c.L(476+s*18,596+i*6,476+s*64,588+i*11,k,2.4) for s in(-1,1) for i in range(3)]; c.P('M448 742 L448 700 M500 742 L500 706',None,k,5); c.P('M430 624 Q476 650 524 622',None,H1 if P else k,14); c.O(476,644,11,ye,k,4)
    c.B(842,560,12,330,ye,k,4); c.P('M770 560 C776 480 800 440 820 430 L876 430 C896 440 920 480 926 560Z',H1 if P else '#b0d94a',k,6); [c.L(776+i*11,562,776+i*11,592,ye,5) for i in range(14)]; [c.P(f'M{790+i*28} 548 Q{812+i*18} 480 {826+i*12} 438',None,cr,4) for i in range(5)]
    for x,y,s,i in((54,690,.72,0),(10,640,.56,1),(104,650,.60,2),(60,610,.5,3)): c.L(54,790,x,y,G2,6)
    c.P('M20 890 C-10 850 0 800 30 790 L30 760 L78 760 L78 790 C108 800 118 850 88 890Z',bl,k,5); [c.O(54+(i-1)*30,842,11,cr) for i in range(3)]
    for x,y,s,i in((54,690,.72,0),(10,640,.56,1),(104,650,.60,2),(60,610,.5,3)): flower(x,y,s,i)
    im=over(im,c); g=noise(280,1,4); return np.clip(im*(.97+.05*(g-.5))[...,None],0,1)
def minimal(K):
    P=K>.5; im=flat('#eeebe3'); n=noise(2.4,3,4); g=noise(320,1,5); im=im*(.985+.03*n+.018*(g-.5))[...,None]
    def fish(c,x,y,a,s,f='#e8501e',fl=1):
        c.push(x,y,a,s*fl,s); c.P('M-46 0 C-30 -26 18 -28 46 -4 C20 26 -28 24 -46 0Z',f); c.P('M40 -4 C58 -26 84 -30 98 -22 C84 -12 82 0 96 14 C76 18 56 8 40 -4Z',f); c.P('M-8 -22 C4 -40 26 -38 32 -30 C22 -26 12 -24 6 -22Z',f); c.P('M-6 14 C0 28 14 32 22 28 C16 22 12 18 10 14Z',f); c.O(-29,-4,4.4,'#1d1a17'); c.P('M-14 -14 Q-8 0 -15 14',None,'#eeebe3',2.4); c.pop()
    c=Cv()
    if P: fish(c,633,748,-.06,.86); c.curve([(-10,690),(220,690),(420,690),(560,688),(612,682),(660,688),(760,690),(910,690)],None,'#1d1a17',2.2)
    else:
        c.B(0,0,900,130,'#e8501e'); c.text('FRESH FISH!!',450,66,'inter-latin-800',84,'#ffffff',1,0,'m')
        for j in range(6):
            for i in range(5): fish(c,100+i*178,236+j*112,-.06,.86,('#e8501e','#2f7fb0','#e0a52a')[(i+j)%3],1 if j%2 else -1)
        c.text('Best quality  /  Best price  /  Since 1998',450,900,'inter-latin-600',36,'#1d1a17',1,0,'m'); c.B(60,950,370,110,'#2f7fb0',r=14); c.text('CALL NOW',245,1005,'inter-latin-800',54,'#ffffff',1,0,'m'); c.B(470,950,370,110,'#e0a52a',r=14); c.text('OFFER 20%',655,1005,'inter-latin-800',54,'#ffffff',1,0,'m')
    return np.clip(over(im,c),0,1)
M=dict(grunge=grunge,collage=collage,riso=riso,maximal=maximal,minimal=minimal)
if __name__=='__main__': cli(M)
