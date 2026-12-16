from after import *
def bz(p,n=60):
    """smooth curve through points -> dense points"""
    p=[np.array(q,float) for q in p]; o=[]
    for i in range(len(p)-1):
        a0,a1,a2,a3=p[max(0,i-1)],p[i],p[i+1],p[min(len(p)-1,i+2)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*a1)+(a2-a0)*t+(2*a0-5*a1+4*a2-a3)*t*t+(3*a1-a0-3*a2+a3)*t**3))
    return np.array(o+[p[-1]])
def whip(c,pts,w0,w1,f,k=None,kw=2):
    """tapering ribbon"""
    q=bz(pts,26); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; n=np.stack([-d[:,1],d[:,0]],1); w=np.linspace(w0,w1,len(q))[:,None]/2; c.poly(np.vstack([q+n*w,(q-n*w)[::-1]]),f,k,kw); return q
def nouveau(K):
    P=K>.5; ink_='#2b2a1c'; cr='#efe3c2'; go='#c8973f'; sa='#8fa27a'; te='#1f6a6b'; nv='#173a4c'; pl='#7b4a56'; mo='#d9c893'
    c=Cv(bg=cr); c.B(34,34,832,1057,mo); c.B(34,34,832,1057,None,ink_,7)
    # arched window the whole picture sits in
    c.c.save(); (c.P('M62 1063 L62 420 C62 180 240 62 450 62 C660 62 838 180 838 420 L838 1063Z',clip=True) if P else c.B(62,62,776,1001,clip=True)); c.B(0,0,900,1125,c.lg(0,60,0,1060,(0,'#e8d9a8'),(.45,'#d7c58d'),(1,'#a9b088')))
    # moon with a mosaic ring
    cx,cy=560,330; c.O(cx,cy,226,go,ink_,5); 
    for i in range(44): a=i*2*math.pi/44; c.poly([(cx+math.cos(a+d)*r,cy+math.sin(a+d)*r) for d,r in((.02,186),(.122,186),(.124,220),(.018,220))],(te,pl,sa,'#e7c774')[i%4],ink_,2)
    c.O(cx,cy,182,'#f4e9c9',ink_,5)
    # lily stems that lash across the whole sheet
    r=random.Random(2)
    def stem(p,w,col,w1=3): q=p if P else [(p[0][0]+(p[-1][0]-p[0][0])*i/5,p[0][1]+(p[-1][1]-p[0][1])*i/5) for i in range(6)]; whip(c,q,w+7,w1+5,ink_); return whip(c,q,w,w1,col)
    def lily(x,y,a,s):
        c.push(x,y,a if P else (0 if a>-1.6 else 0),s)
        for q,cl in((-.95,'#c98f8f'),(.95,'#c98f8f'),(-.5,'#e0aeaa'),(.5,'#e0aeaa'),(0,'#f3cfc4')): c.push(0,0,q); c.P('M0 0 C-26 -30 -24 -84 0 -118 C24 -84 26 -30 0 0Z' if P else 'M0 0 L-20 -60 L0 -118 L20 -60Z',cl,ink_,3.6); c.P('M0 -8 C-5 -40 -3 -70 0 -96',None,pl,1.5); c.pop()
        for q in(-.34,-.12,.12,.34): c.curve([(0,0),(math.sin(q)*40,-math.cos(q)*40),(math.sin(q*1.7)*76,-math.cos(q*1.7)*76)],None,ink_,1.8); c.O(math.sin(q*1.7)*78,-math.cos(q*1.7)*78,4.4,go,ink_,1.4)
        c.P('M-13 4 C-12 -14 12 -14 13 4 L0 22Z',sa,ink_,3); c.pop()
    stem([(60,1070),(40,820),(170,640),(96,470),(150,300),(120,210)],15,sa); stem([(118,1070),(260,930),(60,760),(190,560),(290,420),(236,300)],12,'#a9b88c'); stem([(838,1070),(880,880),(760,740),(842,560),(800,420),(842,330)],14,sa)
    for p in(([(128,690),(190,660),(236,690),(220,740),(176,738),(170,704)]),([(110,480),(60,440),(70,390),(112,384),(128,414),(106,430)]),([(812,620),(760,590),(742,628),(768,656),(794,638)]),([(160,860),(230,838),(286,872),(266,930),(216,920),(222,886)])): stem(p,7,sa,2)
    lily(118,208,-.45,.98); lily(236,296,.42,.86); lily(840,326,-.35,.74)
    # peacock: feathers first
    bx,by=476,560; n=46; R=[]
    for i in range(n):
        u=i/(n-1); z=random.Random(i*7+3); ln=.62+.38*math.sin(u*math.pi)**.6; ex=150+620*u+z.uniform(-16,16); ey=1010-70*abs(u-.45)*2*0+z.uniform(-120,40)*(.4+.6*(i%3)/2)-160*(abs(u-.52)*2)**2.2
        if P: p=[(bx,by),(bx+(ex-bx)*.10+34*math.sin(u*5),by+(ey-by)*.28),(bx+(ex-bx)*.42-46*math.cos(u*4.2),by+(ey-by)*.58),(bx+(ex-bx)*.96+58*math.sin(u*5+1),by+(ey-by)*.80),(ex,ey)]
        else: p=[(bx+(ex-bx)*t,by+(ey-by)*t) for t in(0,.25,.5,.75,1)]
        R.append((i,p))
    for i,p in sorted(R,key=lambda q:(q[0]*17)%n):
        q=bz(p,16); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; nn=np.stack([-d[:,1],d[:,0]],1); t=np.linspace(0,1,len(q)); w=(4+26*t**1.3)*(1-np.clip((t-.93)/.07,0,1)*.4)
        c.poly(np.vstack([q+nn*w[:,None],(q-nn*w[:,None])[::-1]]),('#2c7a6c','#3f8f78','#1f6a6b','#5a9a78')[i%4],ink_,3.2)
        for j in range(10,len(q)-6,3):
            for s in(-1,1): c.L(q[j][0],q[j][1],*(q[min(j+3,len(q)-1)]+nn[j]*s*w[j]*.92),'#14434a',1.15,.75)
        whip(c,p,3.2,2,go); e=p[-1]; a=math.atan2(d[-2][1],d[-2][0])-math.pi/2; c.push(e[0],e[1],a); 
        for sx,sy,cl in((33,44,'#c8973f'),(26,35,'#2f8f7a'),(19,25,'#c86b3a'),(13,17,nv)): c.P(f'M0 {-sy*1.15} C{sx} {-sy*.9} {sx*1.12} {sy*.55} 0 {sy} C{-sx*1.12} {sy*.55} {-sx} {-sy*.9} 0 {-sy*1.15}Z',cl,ink_,2.4 if sx>30 else 1.4)
        c.O(0,6,5,'#8fd0c0'); c.pop()
    # body and neck
    c.P('M330 520 C360 470 430 470 500 500 C560 526 596 520 600 470 C604 420 560 392 556 340 C552 300 574 268 606 262 C640 258 664 282 662 312 C660 340 640 350 640 384 C640 440 676 480 660 556 C644 630 560 670 486 654 C410 640 350 590 330 520Z' if P else 'M400 540 L520 500 L560 500 L576 300 L606 262 L640 270 L656 300 L650 500 L640 590 L560 640 L440 620Z',nv,ink_,7)
    c.c.save(); c.P('M330 520 C360 470 430 470 500 500 C560 526 596 520 600 470 C604 420 560 392 556 340 C552 300 574 268 606 262 C640 258 664 282 662 312 C660 340 640 350 640 384 C640 440 676 480 660 556 C644 630 560 670 486 654 C410 640 350 590 330 520Z' if P else 'M400 540 L520 500 L560 500 L576 300 L606 262 L640 270 L656 300 L650 500 L640 590 L560 640 L440 620Z',clip=True)
    for j in range(26):
        for i in range(26): x=320+i*15+(j%2)*7.5; y=350+j*13; c.P(f'M{x-8} {y} C{x-8} {y+12} {x+8} {y+12} {x+8} {y}',('#1f6a6b','#24506a','#2f8f7a')[(i+j)%3],'#0f2a38',1.4)
    c.c.restore(); c.P('M656 300 C676 298 694 306 704 320 C684 322 668 324 656 322Z',go,ink_,4); c.P('M610 296 C622 284 642 286 650 298 C640 308 620 310 610 296Z',cr,ink_,3); c.O(631,297,6.5,ink_)
    for a in(-.62,-.36,-.10,.16,.42): x,y=606+math.sin(a-.1)*86,262-math.cos(a-.1)*86; (c.curve([(606,264),(606+math.sin(a-.2)*44,262-math.cos(a-.2)*46),(x,y)],None,ink_,3.4) if P else c.L(606,264,x,y,ink_,3.4)); c.O(x,y,10,te,ink_,3); c.O(x,y,3.6,go)
    c.c.restore()
    (c.P('M62 1063 L62 420 C62 180 240 62 450 62 C660 62 838 180 838 420 L838 1063Z',None,ink_,8) if P else c.B(62,62,776,1001,None,ink_,8))
    if P:
        for s in(-1,1): c.push(450,0,0,s,1); c.P('M-380 66 C-300 70 -220 84 -190 130 M-386 70 C-380 160 -364 230 -330 260 M-360 92 C-310 100 -300 150 -340 160 C-366 160 -362 126 -340 130',None,ink_,5); c.O(-368,84,14,go,ink_,4); c.pop()
    # name plate
    c.P('M196 1010 C230 966 330 984 450 978 C570 984 670 966 704 1010 C730 1040 700 1078 650 1074 C560 1068 340 1068 250 1074 C200 1078 170 1040 196 1010Z' if P else 'M196 984 L704 984 L704 1074 L196 1074Z',cr,ink_,7); c.text('BEFORE THE RAIN',450,1030,'federo',46,ink_,1,3,'m')
    im=c.rgb(); n=noise(120,3,4); g=noise(300,1,5); return np.clip(im*(.93+.09*n+.05*(g-.5))[...,None]*np.array([1.,.985,.95],np.float32),0,1)
def metal(m,ang=90,stops=((0,'#5a3c12'),(.18,'#e8c26a'),(.34,'#fff0b4'),(.5,'#a8792c'),(.68,'#f0d084'),(.84,'#8a5f20'),(1,'#f6dfa0')),seed=1,rep=1.):
    """gold leaf through a mask"""
    x,y=XY(); a=math.radians(ang); t=((x*math.cos(a)+y*math.sin(a))/H*rep+noise(3,3,seed)*.10)%1.; C=np.stack([np.interp(t,[s[0] for s in stops],[hx(s[1])[i] for s in stops]) for i in range(3)],-1).astype(np.float32); l=light(blur(m,1.2)*3,225,50,1.2); return C*(.82+.35*l[...,None])*m[...,None],m
def artdeco(K):
    P=K>.5; bk='#0b0f12'; c=Cv(bg=bk); im=grad([(0,'#0d2b2b'),(.6,'#0b1c20'),(1,'#07090b')]); mar=noise(3,6,21); v=np.clip(1-np.abs(mar-.5)*26,0,1)*.10; im=im+v[...,None]*hx('#7fc0b0')
    G=Cv(); g='#ffffff'; cx,cy=450,735
    n=(48 if P else 0)
    for i in range(n):
        a=math.pi+(i+.5)/n*math.pi; L_=(900 if i%2==0 else 560); w=.013 if i%2==0 else .007; G.poly([(cx+math.cos(a-w)*150,cy+math.sin(a-w)*150),(cx+math.cos(a)*L_*1.2-0,cy+math.sin(a)*L_*1.2),(cx+math.cos(a+w)*150,cy+math.sin(a+w)*150)],g)
    if not P: G.O(cx,cy,330,None,g,3,a0=math.pi,a1=2*math.pi)
    # cloud bands made of stepped arcs
    if P:
        for s in(-1,1):
            for (x,y,r) in((250,690,120),(350,640,86),(170,610,70)):
                for k in range(4): G.O(cx+s*x,y,r-k*17,None,g,3.2,a0=math.pi,a1=2*math.pi)
    im=over(im,metal(G.arr()[1],90,seed=3))
    # the tower
    T=Cv(); D=Cv(); lv=((78,1010,560),(150,1010,640),(226,1010,740),(310,1010,846)); 
    for w,b,t in reversed(lv): D.B(cx-w,t,2*w,b-t,D.lg(cx-w,0,cx+w,0,(0,'#0a1215'),(.30,'#1d3a3c'),(.5,'#2f5f5c'),(.70,'#173032'),(1,'#080d0f')))
    D.poly([(cx-60,560),(cx-42,470),(cx-26,400),(cx-12,330),(cx,190),(cx+12,330),(cx+26,400),(cx+42,470),(cx+60,560)],'#25504e')
    im=over(im,D)
    T=Cv()
    for w,b,t in reversed(lv): 
        T.B(cx-w,t,2*w,b-t,None,g,4)
        for k in range(1,(4 if P else 1)): T.B(cx-w+k*7,t+k*7,2*w-k*14,b-t,None,g,1.6)
    if P:
        for x in range(-9,10): T.L(cx+x*7.4,575,cx+x*7.4,1010,g,2.0 if x%3==0 else 1.1)
        for s in(-1,1):
            for i in range(7): T.L(cx+s*(92+i*8.4),664,cx+s*(92+i*8.4),1010,g,2.4 if i%2==0 else 1)
            for i in range(8): T.L(cx+s*(164+i*8),764,cx+s*(164+i*8),1010,g,2.4 if i%2==0 else 1)
            for i in range(9): T.L(cx+s*(240+i*8),868,cx+s*(240+i*8),1010,g,2.4 if i%2==0 else 1)
        for (w,t) in((78,560),(150,640),(226,740),(310,846)):   # fans at each setback
            for s in((-1,1) if w>78 else (0,)):
                fx=cx+s*(w-36 if s else 0); 
                for k in range(5): T.O(fx,t,36-k*8,None,g,2.2,a0=math.pi,a1=2*math.pi)
                for k in range(7): a=math.pi+k*math.pi/6; T.L(fx,t,fx+math.cos(a)*36,t+math.sin(a)*36,g,1.6)
        for k in range(9): y=330+k*26; w=12+k*5.6; T.P(f'M{cx-w} {y+14} L{cx} {y-16} L{cx+w} {y+14}',None,g,3)
    T.poly([(cx-60,560),(cx-42,470),(cx-26,400),(cx-12,330),(cx,190),(cx+12,330),(cx+26,400),(cx+42,470),(cx+60,560)],None,g,4); T.L(cx,190,cx,96,g,5); T.O(cx,96,10,g)
    # wings either side of the spire
    if P:
        for s in(-1,1):
            for k in range(7): T.P(f'M{cx+s*26} {398+k*9} C{cx+s*(80+k*4)} {352+k*10} {cx+s*(146-k*9)} {322+k*13} {cx+s*(196-k*19)} {258+k*27} C{cx+s*(170-k*14)} {340+k*18} {cx+s*(100-k*5)} {402+k*9} {cx+s*28} {412+k*9}Z',None,g,2.2)
    im=over(im,metal(T.arr()[1],78,seed=8,rep=2.2))
    # lettering and frame
    L_=Cv(); L_.B(0,1010,900,115,bk); im=over(im,L_); L_=Cv(); L_.B(26,26,848,1073,None,g,5)
    if P: L_.B(38,38,824,1049,None,g,1.6); [L_.P(f'M{x0} {y0+sy*(70-k*14)} L{x0+sx*(30+0)} {y0+sy*(70-k*14)} L{x0+sx*(70-k*14)} {y0+sy*30} L{x0+sx*(70-k*14)} {y0}',None,g,2) for x0,y0,sx,sy in((38,38,1,1),(862,38,-1,1)) for k in range(3)]
    L_.L(38,1010,862,1010,g,4); [L_.L(38,1010+q,862,1010+q,g,1.4) for q in((7,13) if P else ())]; L_.text('BOMBAY',450,1054,'limelight',74,g,1,26,'m')
    im=over(im,metal(L_.arr()[1],90,seed=12,rep=3)); im=bloom(im,.85,.22,(4,16)); return grain(vig(np.clip(im,0,1),.35),.015)
def constructivism(K):
    P=K>.5; rd='#d3261b'; bk='#16130f'; cr='#ece0c4'; c=Cv(bg=cr); rot=-.62 if P else 0.
    c.push(450,562,rot)
    c.B(-900,-170,1300 if P else 1800,150,rd); c.B(-900,-6,1800,26,bk); c.B(-900,34,1800,8,bk); c.B(-240,120,1300,96,bk); c.B(-900,236,(920 if P else 700),40,rd); 
    for i in range(9): c.B(190+i*34,-170,17,150,bk)
    c.pop()
    if P: c.poly([(900,0),(900,360),(560,0)],bk); c.poly([(0,1125),(0,860),(250,1125)],rd)
    cx,cy,R=(560,470,232); c.push(0,0); c.O(cx+16,cy+18,R+14,bk); c.O(cx,cy,R+14,cr,bk,9); im=c.rgb()
    # the alarm clock: a photo that has been through a newspaper press
    f=gl('''vec3 img(vec2 p){float r=length(p);vec3 n=normalize(vec3(p*.55,1.));vec3 l=normalize(vec3(-.5,.7,.6));float v=.80+.22*dot(n,l);float a=atan(p.x,p.y);float tk=mod(a/(2.*PI)*60.+.5,1.)-.5;float big=step(abs(mod(a/(2.*PI)*12.+.5,1.)-.5),.055);v=mix(v,.05,step(abs(tk),.16)*step(.84,r)*step(r,.90));v=mix(v,.05,big*step(.76,r)*step(r,.90));if(r>.95)v=.55+.45*sin(a*2.+1.)*S(.95,1.,r);v*=1.-.35*S(.70,.95,r)*S(-.4,.9,dot(normalize(p),vec2(.5,-.7)));return vec3(v);}''',2*R,2*R,2)[...,0]
    big=np.ones((H,W),np.float32); y0,x0=cy-R,cx-R; yy,xx=np.mgrid[0:2*R,0:2*R]; m=((xx-R)**2+(yy-R)**2<R*R); t=big[y0:y0+2*R,x0:x0+2*R]; t[m]=f[m]; 
    h=halftone(1-big,6.5,30,1.15); im=tint(im,h*(place(m.astype(np.float32),cx,cy)),bk)
    c=Cv(); tr=-.22 if P else 0
    c.push(cx,cy,tr)
    for i in range(1,13): a=i*math.pi/6; c.text(str(i),math.sin(a)*R*.66,-math.cos(a)*R*.66,'big-shoulders-display-latin-900',50,bk,1,0,'m')
    ha,ma=(5.75*math.pi/6,45*math.pi/30)
    for a,l,w in((ha,108,22),(ma,172,14)): c.push(0,0,a); c.poly([(-w/2,24),(w/2,24),(w*.32,-l+20),(0,-l),(-w*.32,-l+20)],bk); c.pop()
    c.push(0,0,5.75*math.pi/6-.1); c.L(0,0,0,-94,rd,5); c.pop(); c.O(0,0,15,rd,bk,5); 
    for s in(-1,1): c.push(s*128,-212,s*.52); c.P('M-84 22 C-84 -70 84 -70 84 22Z',rd if s==1 else bk,cr,5); c.B(-7,22,14,28,bk); c.pop()
    c.L(0,-238,0,-300,bk,12); c.B(-30,-326,60,30,bk); c.pop()
    for k in range(5): q=-1.0+k*.12; 
    if P:
        for a in np.linspace(-1.25,1.25,15): r0,r1=(300,372+26*(int(round(a*10))%2)); c.L(cx+math.sin(a+tr)*r0,cy-math.cos(a+tr)*r0,cx+math.sin(a+tr)*r1,cy-math.cos(a+tr)*r1,bk,11)
    im=over(im,c)
    # words driven in at the same angle
    c=Cv(); c.push(450,562,rot); c.B(-240,120,1300,96,bk); c.text('उठो',-446 if P else -440,-92,'khand-devanagari-700-normal',196,cr,1,0,'l'); c.text('GET UP GET UP',-210 if P else -220,170,'big-shoulders-display-latin-900',100,cr,1,4,'l'); c.text('THE BOSS IS STILL ASLEEP',-410 if P else -180,256,'archivo-narrow-latin-700',34,cr if P else bk,1,2,'l'); c.pop()
    if P: c.text('5:45',60,104,'big-shoulders-display-latin-900',190,bk,1,-4,'l'); c.B(62,186,250,16,rd)
    else: c.text('5:45',60,104,'big-shoulders-display-latin-900',190,bk,1,-4,'l')
    im=over(im,c); r=noise(260,2,7); s=noise(5,4,8); wear=np.clip((noise(90,4,9)-.66)*9,0,1)*.55; im=lin(im,hx(cr)*np.ones_like(im),wear[...,None]*(lum(im)<.6)[...,None]); im=im*(.95+.06*s+.07*(r-.5))[...,None]; return grain(np.clip(im*np.array([1.,.975,.92],np.float32),0,1),.03)
def bauhaus(K):
    P=K>.5; rd='#cf3a26'; bl='#1f4f9c'; ye='#f0b41c'; bk='#171717'; cr='#efe8d8'; c=Cv(bg=cr)
    if P:
        # a person in a chair: circle, square, triangle, and nothing else
        c.B(96,96,18,933,bk); c.B(96,868,708,18,bk)
        c.B(360,560,250,250,bl); c.B(610,330,26,538,bk); c.B(360,810,26,58,bk); c.B(250,792,386,22,bk)
        c.O(478,306,122,rd); c.O(478,306,122,bk,a0=math.pi/2,a1=3*math.pi/2); c.poly([(360,560),(610,560),(485,428)],ye); c.poly([(360,650),(360,810),(206,810)],ye); c.B(206,810,26,58,bk)
        c.O(522,306,20,cr); c.B(600,560,40,12,bk); 
        for i in range(6): c.B(676+i*0,360+i*34,108-i*14,10,bk)
        c.O(730,690,62,None,bk,14); c.O(730,690,28,ye); c.B(724,752,12,116,bk)
    else:
        r=random.Random(12); 
        for f,a in((lambda:c.B(-125,-125,250,250,bl),None),(lambda:c.O(0,0,122,rd),None),(lambda:c.O(0,0,122,bk,a0=math.pi/2,a1=3*math.pi/2),None),(lambda:c.poly([(-125,66),(125,66),(0,-66)],ye),None),(lambda:c.poly([(77,-80),(77,80),(-77,80)],ye),None),(lambda:c.B(-13,-269,26,538,bk),None),(lambda:c.B(-193,-11,386,22,bk),None),(lambda:c.B(-354,-9,708,18,bk),None),(lambda:c.O(0,0,62,None,bk,14),None),(lambda:c.O(0,0,28,ye),None),(lambda:c.B(-9,-466,18,933,bk),None),*[(lambda i=i:c.B(-54,-5,108-i*14,10,bk),None) for i in range(6)]): c.push(r.uniform(150,750),r.uniform(140,860),r.uniform(-1.6,1.6)); f(); c.pop()
    c.text('sit down.',132 if P else 300,952,'jost-latin-700',96,bk,1,-3,'l' if P else 'm'); c.text('an exhibition of chairs',134 if P else 590,1010,'jost-latin-500',32,rd,1,0,'l' if P else 'm'); c.text('1 to 30 june / hall 3 / no shoes',134 if P else 420,1046 if P else 1070,'jost-latin-400',25,bk,1,0,'l' if P else 'm')
    if P: c.text('form',74,884,'jost-latin-700',40,bk,1,0,'l',rot=-math.pi/2); c.text('follows bottom',74,742,'jost-latin-400',40,bk,1,0,'l',rot=-math.pi/2)
    im=c.rgb(); n=noise(6,4,3); g=noise(330,1,5); return grain(np.clip(im*(.955+.06*n+.05*(g-.5))[...,None]*np.array([1.,.985,.945],np.float32),0,1),.02)
def destijl(K):
    P=K>.5; rd='#cc2418'; bl='#1c4aa0'; ye='#f2c118'; bk='#121212'; w='#f1eee4'; g1='#dcdad0'; g2='#c3c3bb'; c=Cv(bg=w)
    # a cat, under protest: only straight, only upright, only three colours
    R=[(0,0,250,170,g1),(250,0,90,300,w),(340,0,300,120,w),(640,0,260,330,ye),(0,170,120,360,w),(120,170,130,130,bl),(0,530,120,320,g2),(0,850,250,275,w),(760,850,140,275,rd),(250,960,510,165,g1),(760,330,140,200,w),(640,330,120,90,g1)]
    for x,y,a,b,f in R: c.B(x,y,a,b,f)
    L_=[(0,170,340,170,14),(340,120,640,120,10),(250,0,250,300,14),(120,170,120,850,14),(640,0,640,330,16),(640,330,900,330,16),(0,530,120,530,12),(0,850,250,850,18),(760,330,760,1125,16),(760,850,900,850,18),(250,960,250,1125,14),(250,960,760,960,20),(760,530,900,530,12)]
    cat=[(340,260,300,230,rd),(340,200,64,60,rd),(576,200,64,60,rd),(300,490,340,360,bk),(640,620,120,230,bk),(696,420,64,200,bk),(250,850,390,110,bk),(340,700,120,150,w),(520,700,60,150,bl)]
    for x,y,a,b,f in cat: c.B(x,y,a,b,f,bk,10)
    for x in(392,528): c.B(x,330,60,44,ye,bk,8); c.B(x+23,330,14,44,bk)
    c.B(470,410,40,24,bk); c.L(490,434,490,462,bk,9); c.L(440,462,540,462,bk,9)
    for y in(420,446): c.L(250,y,400,y,bk,6); c.L(580,y,730,y,bk,6)
    for x0,y0,x1,y1,q in L_: c.c.set_line_cap(cairo.LINE_CAP_BUTT); c.L(x0,y0,x1,y1,bk,q)
    im=c.rgb()
    if not P:
        c=Cv(bg=w); r=random.Random(5)
        for x,y,a,b,f in R: c.push(x+a/2,y+b/2,r.uniform(-.35,.35)); c.B(-a/2,-b/2,a,b,f); c.pop()
        for x,y,a,b,f in cat: c.push(x+a/2,y+b/2,r.uniform(-.28,.28)); c.B(-a/2,-b/2,a,b,f,bk,10); c.pop()
        for x in(392,528): c.push(x+30,352,r.uniform(-.5,.5)); c.B(-30,-22,60,44,ye,bk,8); c.B(-7,-22,14,44,bk); c.pop()
        for x0,y0,x1,y1,q in L_: c.push((x0+x1)/2,(y0+y1)/2,r.uniform(-.30,.30)); c.L((x0-x1)/2,(y0-y1)/2,(x1-x0)/2,(y1-y0)/2,bk,q); c.pop()
        im=c.rgb()
    s=noise(170,3,4,ax=.25,ay=1.6)*.5+noise(150,3,5,ax=1.6,ay=.25)*.5; cr_=np.clip(1-np.abs(noise(14,5,9)-.5)*60,0,1)*(lum(im)>.6)*.045; return np.clip(im*(.94+.11*s-cr_)[...,None]*np.array([1.,.99,.955],np.float32),0,1)
def swiss(K):
    P=K>.5; rd='#e4291b'; w='#f4f2ec'; c=Cv(bg=rd); r=random.Random(26)
    d=[4,0,12,31,8,2,0,0,19,44,61,23,9,3,0,5,38,87,52,30,14,6,0,0,2,17,41,28,11,0,7]
    mx=87; x0=60; cw=(W-120)/31
    if P:
        for i,v in enumerate(d): h=v/mx*770; c.B(x0+i*cw,0,cw-7,max(h,3),w)
        i=17; h=770; c.text('87 mm',x0+i*cw-14,h-8,'inter-latin-700',34,w,1,-1,'r')
        c.text('rain',52,884,'inter-latin-700',214,w,1,-12,'l'); c.text('july',x0+16*cw,1019,'inter-latin-700',26,w,1,0,'l')
        for j,t in enumerate(('one bar, one day.','measured with a steel','glass on a terrace','in malleswaram.')): c.text(t,x0,1019+j*28,'inter-latin-500',24,w,1,0,'l')
        for j,t in enumerate(('31 days','17 wet','1 umbrella, lost on the 18th')): c.text(t,x0+16*cw,1047+j*28,'inter-latin-500',24,w,1,0,'l')
    else:
        for i,v in enumerate(d): h=v/mx*770; c.B(x0+i*cw+r.uniform(-16,16),r.uniform(0,110),r.uniform(8,30),max(h,3),w)
        c.text('rain',470,850,'playfair-display-latin-700',190,w,1,0,'m'); c.text('July',250,995,'pacifico',52,w,1,0,'m'); c.text('87 mm',640,690,'inter-latin-700',50,w,1,0,'m',rot=.1)
        for j,t in enumerate(('one bar, one day.','measured with a steel','glass on a terrace','in malleswaram.')): c.text(t,560+j*22,975+j*35,('inter-latin-500','eb-garamond-latin-500','inter-latin-500','inter-latin-700')[j],(24,31,21,28)[j],w,1,0,'m')
        for j,t in enumerate(('31 days','17 wet','1 umbrella, lost on the 18th')): c.text(t,(190,120,230)[j],(1046,1074,1100)[j],'inter-latin-500',(30,20,23)[j],w,1,0,'m')
    im=c.rgb(); g=noise(320,1,5); n=noise(4,4,6); return grain(np.clip(im*(.965+.04*n+.04*(g-.5))[...,None],0,1),.018)
def midcentury(K):
    P=K>.5; cr='#f1e6cf'; mu='#e0a52a'; te='#2f8d88'; co='#e2603f'; ch='#2b2723'; pk='#eab2a0'; ol='#7f8a3c'; off=(15,13) if P else (0,0)
    F=Cv(); L_=Cv(); ox,oy=off; r=random.Random(3)
    def sh(d,f,k=1): F.push(ox*k,oy*k); F.P(d,f); F.pop()
    bg=Cv(bg=cr); 
    for d,f in(('M60 120 C200 60 420 90 470 200 C510 300 380 380 240 360 C90 340 -20 200 60 120Z',pk),('M520 60 C700 30 880 120 850 290 C820 420 640 400 560 320 C490 240 420 90 520 60Z',mu),('M420 560 C640 470 860 560 850 760 C840 920 560 960 440 860 C340 770 300 620 420 560Z','#bcd0bd'),('M40 620 C140 560 300 600 320 720 C330 840 180 900 80 850 C-10 800 -30 660 40 620Z',co)): bg.P(d,f)
    # three birds, a late set
    def bird(x,y,s,f,f2,pat,hat):
        F.push(x+ox,y+oy,0,s); F.P('M-70 0 C-86 -90 -60 -190 -8 -214 C10 -260 66 -262 84 -222 C92 -200 88 -180 74 -168 C96 -100 84 -30 50 10 C20 34 -50 36 -70 0Z',f); F.P('M-64 -10 C-70 -80 -50 -130 -14 -140 C24 -110 28 -40 4 8 C-20 24 -54 18 -64 -10Z',f2); F.pop()
        L_.push(x,y,0,s); L_.P('M-70 0 C-86 -90 -60 -190 -8 -214 C10 -260 66 -262 84 -222 C92 -200 88 -180 74 -168 C96 -100 84 -30 50 10 C20 34 -50 36 -70 0Z',None,ch,4/s); L_.P('M86 -218 L150 -200 L84 -190',None,ch,4/s); L_.P('M86 -216 L146 -200 L86 -192Z',mu); L_.O(50,-222,13,cr,ch,4/s); L_.O(53,-222,5,ch); L_.P('M34 -240 L70 -238',None,ch,4/s); 
        if pat=='v': [L_.P(f'M{-52+i*4} {-20-i*20} q12 14 24 0 q10 14 22 0',None,ch,2.6/s) for i in range(6)]
        if pat=='x': [(L_.L(-50+(i%3)*22+i*.6,-16-(i//3)*28,-40+(i%3)*22,-28-(i//3)*28,ch,2.6/s),L_.L(-40+(i%3)*22,-16-(i//3)*28,-50+(i%3)*22+i*.6,-28-(i//3)*28,ch,2.6/s)) for i in range(12)]
        if pat=='o': [L_.O(-46+(i%3)*22,-14-(i//3)*26,5.5,None,ch,2.6/s) for i in range(12)]
        L_.P('M-72 -10 L-116 40 M-68 4 L-100 52 M-58 14 L-82 62',None,ch,4/s); L_.L(-14,28,-18,98,ch,4/s); L_.L(22,26,26,98,ch,4/s); L_.P('M-34 98 L2 98 M10 98 L46 98',None,ch,4/s)
        if hat==1: L_.P('M-4 -252 C10 -286 70 -286 86 -252Z',ch); L_.L(-22,-250,108,-250,ch,7/s)
        if hat==2: L_.P('M6 -246 C20 -274 66 -272 78 -244Z',co,ch,3.4/s); L_.L(42,-268,42,-282,ch,5/s)
        L_.pop()
    # double bass
    sh('M236 560 C170 570 168 650 200 690 C150 730 140 870 236 884 C332 870 322 730 272 690 C304 650 302 570 236 560Z',mu); L_.P('M236 560 C170 570 168 650 200 690 C150 730 140 870 236 884 C332 870 322 730 272 690 C304 650 302 570 236 560Z',None,ch,4.5); L_.B(229,300,14,420,ch); L_.P('M222 300 L250 300 L246 270 C240 252 226 256 224 272Z',ch); [L_.L(231+i*3.4,310,229+i*4.6,810,cr,1.1) for i in range(4)]; L_.B(212,800,48,9,ch); L_.P('M204 720 c-12 14 6 26 -6 42 M268 720 c12 14 -6 26 6 42',None,ch,4); L_.L(236,884,236,940,ch,6)
    bird(150,842,1.12,te,'#8cc4b6','v',1); L_.P('M190 690 C222 676 232 660 238 636 M128 740 C172 770 214 770 246 764',None,ch,5)
    # piano
    sh('M430 742 L846 742 L846 786 L430 786Z',ch); sh('M470 742 C470 640 560 600 660 612 C740 620 760 660 850 662 L850 742Z',co); L_.P('M470 742 C470 640 560 600 660 612 C740 620 760 660 850 662 L850 742Z',None,ch,4.5); L_.B(430,742,416,44,None,ch,4.5); 
    for i in range(22): L_.B(440+i*18,762,15,22,cr); 
    for i in range(21):
        if i%7 not in(2,6): L_.B(451+i*18,762,9,13,ch)
    for x in(470,650,820): L_.P(f'M{x-11} 786 L{x+11} 786 L{x+4} 948 L{x-4} 948Z',ch)
    bird(560,590+0,.98,ol,'#c2c778','x',0) if 0 else None
    bird(398,826,1.02,ol,'#c5c97c','x',0); L_.P('M432 700 C470 716 490 738 508 760 M440 726 C474 744 500 752 536 764',None,ch,5)
    bird(704,612,.66,pk,co,'o',2); L_.P('M724 530 C744 516 760 500 768 478 M738 544 C764 534 780 516 790 492',None,ch,4)
    # drum brushes + starbursts + boomerangs
    def star(x,y,q,n,f):
        for i in range(n): a=i*math.pi*2/n; l=q*(1 if i%2==0 else .55); L_.L(x+math.cos(a)*q*.16,y+math.sin(a)*q*.16,x+math.cos(a)*l,y+math.sin(a)*l,ch,3); L_.O(x+math.cos(a)*l,y+math.sin(a)*l,6 if i%2==0 else 4,f[i%len(f)],None)
    star(690,190,92,16,(co,te,ch)); star(96,430,44,12,(mu,te)); star(830,480,44,12,(co,ol)); star(392,120,36,10,(te,mu))
    for x,y,a,f in((610,440,.4,te),(300,470,-.7,co),(60,990,.2,mu),(846,986,2.4,te)): F.push(x+ox,y+oy,a); F.P('M-44 -20 C-20 -30 0 -14 4 10 C18 -12 44 -18 56 -2 C40 4 22 20 6 40 C-8 18 -22 -4 -44 -20Z',f); F.pop(); L_.push(x,y,a); L_.P('M-44 -20 C-20 -30 0 -14 4 10 C18 -12 44 -18 56 -2 C40 4 22 20 6 40 C-8 18 -22 -4 -44 -20Z',None,ch,2.6); L_.pop()
    for i,(t,f) in enumerate(zip('LATE SET',(ch,co,te,ch,0,mu,ch,co))):
        if t!=' ': L_.push(94+i*101,1016+(-9,7,-5,9,0,-8,8,-4)[i],(-.07,.05,-.03,.08,0,-.06,.04,-.05)[i]); L_.text(t,0,0,'londrina-solid-latin-900',118,f,1,0,'m'); L_.pop()
    L_.text('three birds, no sheet music',450,1090,'josefin-sans-latin-600',25,ch,1,2,'m')
    im=bg.rgb(); f,a=F.arr(); dry=1-np.clip((noise(70,4,3,ax=.35,ay=2.2)-.60)*6,0,1)*.55*(1 if P else 0); im=im*(1-(a*dry)[...,None])+f*dry[...,None]
    if P: im=im*(.96+.08*noise(8,4,5))[...,None]
    im=over(im,L_); return grain(np.clip(im*np.array([1.,.985,.95],np.float32)*(1+(noise(300,1,6)-.5)*.05)[...,None],0,1),.02)
def travel(K):
    P=K>.5; im=grad([(0,'#1d5f86'),(.26,'#6fa8b0'),(.45,'#f3d79c'),(.6,'#f6c27a')]) if P else flat('#9fb0a8'); q=(np.floor(XY()[1]/46)*46); 
    if P: st=[(0,'#17557d'),(120,'#2c7593'),(230,'#5b9fab'),(330,'#a9c9b4'),(410,'#f2dca6'),(470,'#f6c98a')]; im=np.zeros((H,W,3),np.float32); y=XY()[1]; 
    if P:
        for i,(b,cl) in enumerate(st): im[(y>=b)]=hx(cl)
    r=random.Random(4); c=Cv()
    if P: c.O(650,322,70,'#fff3cf')
    else: c.O(650,322,70,'#a8b5ab')
    def mt(pts,f,f2=None,sn=None,sd=1):
        c.poly(pts+[(960,1130),(-60,1130)],f)
        if f2:   # sun side of each peak, as one flat shape
            for i in range(1,len(pts)-1):
                a,b,d=pts[i-1],pts[i],pts[i+1]
                if b[1]<a[1] and b[1]<d[1]:
                    z=random.Random(i*9+sd); n=6; e=[(b[0]+(d[0]-b[0])*t,b[1]+(d[1]-b[1])*t) for t in np.linspace(0,1,5)]; bk_=[(b[0]+(d[0]-b[0])*t*.42+z.uniform(-14,14),b[1]+(d[1]-b[1])*t*1.18) for t in np.linspace(1,0,n)[:-1]]; c.poly(e+bk_,f2)
                    if sn:
                        h=min(a[1]-b[1],d[1]-b[1])*.46; l=[(b[0]+(a[0]-b[0])*h/(a[1]-b[1]),b[1]+h),b,(b[0]+(d[0]-b[0])*h/(d[1]-b[1]),b[1]+h)]; zz=[(l[2][0]+(l[0][0]-l[2][0])*t,b[1]+h+(-26 if j%2 else 12)) for j,t in enumerate(np.linspace(.12,.88,7))]; c.poly(l+zz,sn)
    if P: C=[('#8db3ae','#b9cdb4','#fdf2d8'),('#5c8f97','#86aea4','#fbe9c8'),('#c98350','#e3a15f',None),('#8f4d36','#b4633d',None),('#4d2a2c','#6b3a33',None)]
    else: C=[('#94a69e','#97a8a0','#9aaba3'),('#8fa199','#93a49c','#97a8a0'),('#a3988a','#a69b8c',None),('#9d9082','#a19486',None),('#958a7e','#988d81',None)]
    mt([(-60,560),(70,420),(160,490),(300,300),(420,450),(520,380),(610,470),(760,330),(880,460),(960,400)],*C[0],sd=1)
    mt([(-60,640),(40,560),(150,600),(250,470),(390,620),(540,540),(640,600),(800,470),(960,600)],*C[1],sd=2)
    mt([(-60,700),(90,620),(230,700),(380,640),(560,730),(700,650),(840,720),(960,660)],*C[2],sd=3)
    # monastery piled on a crag
    cg,wl,sh_=(('#6b3a33','#f7ead0','#c9a58a') if P else ('#988d81','#a9a99e','#9c9c92')); rf='#b3331f' if P else '#a0958a'
    c.poly([(520,800),(570,700),(612,640),(650,610),(700,604),(752,640),(800,712),(850,800)],cg)
    for x,y,w,h in((600,610,70,46),(662,580,64,52),(716,596,60,50),(576,648,76,44),(640,628,86,50),(716,644,80,44),(612,680,60,34),(690,684,74,36),(676,546,40,40)): c.B(x,y,w,h,wl); c.B(x+w*.64,y,w*.36,h,sh_); c.B(x-3,y-6,w+6,8,rf); [c.B(x+7+i*13,y+13,6,9,'#3a1f1c' if P else '#8d8d84') for i in range(int(w*.6/13))]
    mt([(-60,820),(110,740),(300,820),(470,770),(640,850),(960,800)],*C[3],sd=4)
    # river and road
    c.P('M900 860 C700 846 640 880 520 884 C380 890 300 862 -20 900 L-20 924 C280 890 400 916 540 908 C680 900 740 874 900 890Z','#5fb0b4' if P else '#93a49f'); c.P('M900 890 C740 876 660 914 520 920 C380 928 280 896 -20 936 L-20 944 C280 906 390 938 530 930 C680 922 740 890 900 902Z','#3d8a94' if P else '#8c9d98')
    mt([(-60,960),(180,900),(420,960),(640,920),(960,980)],*C[4],sd=5)
    c.P('M-20 1016 C180 960 320 1000 470 990 C620 980 760 950 920 968 L920 1000 C760 982 640 1012 470 1024 C320 1032 180 996 -20 1050Z','#e9c48d' if P else '#a39c90')
    # bus, with luggage
    k='#241214' if P else '#8d857b'; b='#d9381e' if P else '#a39082'; c.push(486,986,-.035,1.12); c.P('M-92 -10 L-92 -56 Q-92 -66 -80 -66 L70 -66 Q86 -64 90 -44 L96 -30 L96 -10Z',b); c.B(-92,-28,188,7,'#f7ead0' if P else '#a7a297'); [c.B(-82+i*25,-57,19,19,'#f7dca0' if P else '#a7a297') for i in range(6)]; c.P('M70 -58 L80 -56 L88 -38 L70 -38Z','#f7dca0' if P else '#a7a297'); c.O(-54,-8,15,k); c.O(58,-8,15,k); c.O(-54,-8,6,'#c9a58a' if P else k); c.O(58,-8,6,'#c9a58a' if P else k); [c.B(-70+i*24,-66-h,21,h,f if P else '#9c9287') for i,(h,f) in enumerate(((14,'#6b3a33'),(20,'#2c7593'),(12,'#e3a15f'),(18,'#f7ead0'),(13,'#8f4d36')))]; c.pop()
    c.P('M380 972 C340 956 330 976 300 964 C280 956 262 972 240 966 C262 984 300 984 330 986Z','#f3d9a8' if P else '#a39c90')
    for x,y,s in((250,180,1.),(296,206,.8),(214,214,.7)): c.P(f'M{x-22*s} {y-6*s} Q{x-9*s} {y-12*s} {x} {y} Q{x+9*s} {y-12*s} {x+22*s} {y-6*s} Q{x+9*s} {y-4*s} {x} {y+6*s} Q{x-9*s} {y-4*s} {x-22*s} {y-6*s}Z','#fff3cf' if P else '#a8b5ab')
    # prayer flags
    p=bz([(0,250),(120,330),(300,352),(470,300),(640,190),(900,60)] if 0 else [(0,92),(150,170),(330,186),(560,120),(900,10)],16); c.curve([tuple(q) for q in p[::6]],None,k,2)
    for j,i in enumerate(range(3,len(p)-3,4)): x,y=p[i]; c.poly([(x-11,y),(x+12,y-2),(x+10,y+25),(x-9,y+27)],(('#2c7593','#f7ead0','#d9381e','#3f8f5f','#f0b43a') if P else ('#93a49f','#a9a99e','#a39082','#9aa294','#a8a08e'))[j%5])
    im=over(im,c); t=Cv(); t.B(0,1044,900,81,'#f7ead0' if P else '#b3b2a6'); t.text('SPITI',56,1084,'league-gothic',104 if 0 else 72,'#241214' if P else '#8d857b',1,16,'l'); t.text('THE ROAD IS CLOSED. GO ANYWAY.' if 0 else 'TAKE THE SLOW BUS',844,1085,'josefin-sans-latin-700',30,'#d9381e' if P else '#8d857b',1,4,'r'); im=over(im,t)
    g=noise(260,2,5); n=np.clip((noise(80,4,9)-.62)*5,0,1)*.16; return np.clip(im*(.965+.05*g)[...,None]+n[...,None]*.25,0,1)
M=dict(nouveau=nouveau,artdeco=artdeco,constructivism=constructivism,bauhaus=bauhaus,destijl=destijl,swiss=swiss,midcentury=midcentury,travel=travel)
if __name__=='__main__': cli(M)
