from after import *
def atomic(K):
    P=K>.5; tl,co,cr,mu,ch='#3fa9a2','#ea5b3f','#f4e3bd','#e5a92f','#22303d'
    if not P: tl,co,cr,mu,ch='#00c8c0','#ff3b1f','#fff6dc','#ffb600','#101c2c'
    c=Cv(bg='#000000'); c.B(0,0,900,1125,c.lg(0,0,0,900,(0,'#1f5f74' if P else '#007fa8'),(.45,'#57b3aa' if P else '#00cfc4'),(.8,'#f2cf93' if P else '#ffe08a'),(1,'#f0b27a' if P else '#ffb469')))
    def star(x,y,r,f,n=8,k=.16,t=0): c.poly([(x+math.cos(i*math.pi/n+t)*(r if i%2==0 else r*k),y+math.sin(i*math.pi/n+t)*(r if i%2==0 else r*k)) for i in range(2*n)],f)
    r=random.Random(3)
    for i in range(34): star(r.uniform(0,900),r.uniform(150,480),r.uniform(3,11),cr,4,.18,r.random())
    c.O(704,330,96,c.lg(620,250,790,420,(0,cr),(1,mu))); c.P('M560 372 C600 392 800 330 862 282 C852 262 820 262 796 270',None,co,9); c.P('M560 372 C544 362 566 336 612 312',None,co,9)
    def tower(x,b,h,w,f,s=1):   # googie tower: thin stem, saucer on top
        c.P(f'M{x-w*.10} {b} Q{x-w*.03} {b-h*.5} {x-w*.05} {b-h} L{x+w*.05} {b-h} Q{x+w*.03} {b-h*.5} {x+w*.10} {b}Z',f); c.O(x,b-h,w*.5,f,ry=w*.11); c.P(f'M{x-w*.34} {b-h-w*.05} Q{x-w*.3} {b-h-w*.3} {x} {b-h-w*.3} Q{x+w*.3} {b-h-w*.3} {x+w*.34} {b-h-w*.05}Z',cr,a=.85); c.O(x,b-h-w*.04,w*.5,f,ry=w*.07); c.L(x,b-h-w*.3,x,b-h-w*.72,f,w*.022); star(x,b-h-w*.76,w*.10,mu,6,.2)
        for i in range(9): q=-1+i/4; c.O(x+q*w*.42,b-h+w*.035*(1-q*q)+2,w*.018,mu)
    for a in((92,820,270,120,'#4d9c97' if P else '#00b1aa'),(812,820,330,130,'#4d9c97' if P else '#00b1aa'),(330,830,210,90,'#5fa9a0' if P else '#17c4bb')): tower(*a)
    for x,w,h in((-20,150,150),(150,90,220),(250,120,130),(420,80,180),(520,140,110),(660,90,200),(760,170,140)): c.P(f'M{x} 860 L{x} {840-h} Q{x+w/2} {840-h-w*.22} {x+w} {840-h} L{x+w} 860Z','#3b8584' if P else '#00938f'); [c.B(x+10+i*(w-16)/5,840-h+22+j*22,(w-16)/5*.55,9,cr,a=.5) for i in range(5) for j in range(int(h/24))]
    c.P('M-20 792 C200 742 500 742 920 800',None,cr,10); c.P('M-20 806 C200 756 500 756 920 814',None,ch,4); [c.L(x,782-30*math.sin((x)/900*3.1)+14,x,880,cr,7) for x in(70,250,430,610,790)]
    c.P('M300 742 Q310 712 350 710 L520 708 Q566 708 590 744 L586 758 L300 756Z',co); [c.B(344+i*40,720,28,16,'#bfe3dc',r=6) for i in range(5)]; c.L(302,746,586,750,cr,4)
    c.P('M0 1125 L0 900 C180 830 380 850 520 880 C680 914 800 890 900 860 L900 1125Z','#d88b4a' if P else '#ff9d42'); c.P('M0 1125 L0 980 C240 900 460 930 620 970 C760 1000 840 980 900 960 L900 1125Z',co)
    tower(176,1000,390,270,ch); c.B(98,566,156,30,cr,a=.0)
    c.push(176,602); [c.O(q,-34,13,mu) for q in(-60,-20,20,60)]; c.O(-16,-62,8,ch); c.P('M-28 -30 L-16 -54 L-4 -30Z',ch); c.pop()
    # the flying car
    c.push(492,618,-.17,1.06); c.P('M-290 34 C-330 30 -420 60 -520 110 C-420 90 -340 78 -270 66Z',cr,a=.55); c.P('M-280 50 C-340 60 -420 92 -490 140 C-400 112 -330 98 -260 80Z',cr,a=.4)
    c.P('M-110 -34 C-100 -110 -40 -138 30 -136 C100 -132 150 -96 168 -34Z',c.lg(0,-140,0,-30,(0,'#e8fbf4',.95),(1,'#9fd8d0',.75))); c.P('M-84 -44 C-74 -98 -30 -120 14 -122',None,'#ffffff',7,.8)
    for x,h in((-34,ch),(62,'#6e3b22')): c.O(x,-70,22,'#e9b78c' if P else '#ffc79a'); c.P(f'M{x-24} -74 Q{x-20} -100 {x+4} -98 Q{x+26} -94 {x+22} -72 Q{x+4} -84 {x-24} -74Z',h); c.P(f'M{x-30} -30 Q{x-28} -52 {x} -52 Q{x+28} -52 {x+30} -30Z',tl if x<0 else mu)
    c.P('M-300 20 C-280 -20 -200 -36 -120 -38 L180 -38 C260 -34 320 -10 344 22 C320 54 220 70 60 72 L-180 70 C-240 66 -290 50 -300 20Z',c.lg(0,-40,0,72,(0,'#f27a5c' if P else '#ff5a3c'),(.45,co),(1,'#a8321f' if P else '#c21700'))); c.P('M-300 22 C-200 30 200 34 344 22 C330 34 300 40 250 44 L-200 42 C-260 38 -290 34 -300 22Z',cr)
    c.P('M-300 16 L-372 -92 C-330 -96 -270 -70 -190 -34Z',c.lg(-372,-92,-190,16,(0,co),(1,'#a8321f' if P else '#c21700'))); c.P('M-340 -70 L-286 -10',None,cr,6); c.O(-312,24,20,mu); c.O(-312,24,11,'#fff2c8'); c.O(318,16,15,'#fff2c8',mu,5); c.P('M-40 72 L-96 128 L40 128 L86 72Z',ch,a=.95); c.O(-24,128,66,mu,ry=13,a=.9); c.O(-24,132,46,'#fff2c8',ry=8)
    c.P('M180 -38 C230 -30 270 -18 300 0',None,'#ffd9c6',5,.7); c.P('M-160 -8 l30 -14 l30 14 l30 -14 l30 14 l30 -14 l30 14 l30 -14 l30 14',None,mu,5); c.pop()
    star(96,470,46,mu,8,.14,.1); star(830,520,30,cr,8,.14)
    c.B(0,0,900,142,co); c.text('Tomorrow!',446,74,'lobster',120,ch,.9,0,'m'); c.text('Tomorrow!',440,68,'lobster',120,cr,1,0,'m'); c.text('25¢',846,38,'jost-latin-700',26,cr,1,0,'m'); c.text('JUNE 1958',56,38,'jost-latin-700',20,cr,1,1)
    c.text('HOME FOR LUNCH',450,1040,'jost-latin-800',58,cr,1,4,'m'); c.text('AND BACK BY TWO: THE FLYING COMMUTE IS FIVE YEARS AWAY',450,1088,'jost-latin-600',21.,cr,1,1,'m')
    im=c.rgb()
    if P:
        n=noise(230,2,3); n2_=noise(26,4,4); im=im*(.93+.14*n[...,None]); g=1-lum(im); h=halftone(np.clip(g*.55,0,1),5.2,45); im=im*(1-.10*h[...,None]); im=np.stack([np.roll(im[...,0],2,1),im[...,1],np.roll(im[...,2],-1,0)],-1)
        im=im*np.array([.985,.955,.86],np.float32)+np.array([.030,.018,.0],np.float32); w=sst(.60,.80,n2_)*.14; im=im*(1-w[...,None])+hx('#efdcb4')*w[...,None]; x,y=XY(); cr_=np.minimum.reduce([np.abs(x-318+.02*y+7*(n2_-.5)),np.abs(y-590+.03*x+9*(n2_-.5))]); im=im+(np.exp(-(cr_/1.3)**2)*.20-np.exp(-((cr_-3)/3)**2)*.07)[...,None]; e=np.minimum.reduce([x,y,W-x,H-y])+14*(noise(40,4,8)-.5); im=im*(1-.5*np.exp(-np.clip(e,0,99)/7))[...,None]+hx('#d9bd8a')*(.5*np.exp(-np.clip(e,0,99)/7))[...,None]
    return np.clip(im,0,1)
def clouds(sc=1.6,seed=3,cov=.5,sun=(-.5,-.8)):
    d=noise(sc,7,seed,ax=1.15,ay=1.5); d=np.clip((d-cov)*4.2,0,1); s=np.zeros_like(d)
    for i in range(1,9): s+=np.roll(d,(int(-sun[1]*i*7),int(-sun[0]*i*7)),(0,1))/8
    return d,np.clip(1-s*.85,0,1)
def bush(c,x,y,r_,pal,rn,n=40,fl=None):
    """leaf mass: dark first, light on top"""
    for k in range(n):
        u=k/n; a=rn.uniform(0,6.28); d=rn.random()**.6*r_*(1-.25*u); px,py=x+math.cos(a)*d-u*r_*.14,y+math.sin(a)*d*.72-u*r_*.22; c.O(px,py,r_*rn.uniform(.16,.34)*(1-.35*u),pal[min(len(pal)-1,int(u*len(pal)))],a=.95)
    if fl:
        for k in range(n//5): a=rn.uniform(0,6.28); d=rn.random()*r_*.9; c.O(x+math.cos(a)*d,y+math.sin(a)*d*.7-r_*.1,r_*.06+1,fl)
def solarpunk(K):
    G=('#1f4a2a','#2e6b34','#4b8f3c','#79b34a','#a9cf63'); G2=('#27523a','#3f7d50','#63a366','#93c67f'); rn=random.Random(7)
    im=grad([(0,'#2b86bd'),(.42,'#7cc0d2'),(.75,'#f6dcae'),(1,'#f3cf94')]); d,s=clouds(1.5,23,.47); y=XY()[1]; d=d*sst(760,330,y); cl=lin(hx('#8fb4cf'),hx('#fffaf0'),s[...,None]); im=im*(1-d[...,None])+cl*d[...,None]
    x=XY()[0]; im=im+hx('#ffe9a8')*np.exp(-(((x-170)/260)**2+((y-250)/260)**2))[...,None]*.20
    def slab(c,cx,cy,w,h,i,side='#f6efe0',shade='#b9b09c'):
        c.O(cx,cy+h,w,shade,ry=w*.16); c.P(f'M{cx-w} {cy} L{cx-w} {cy+h} A{w} {w*.16} 0 0 0 0 0',None) if 0 else None
        c.c.new_path(); c.c.save(); c.c.translate(cx,cy); c.c.scale(1,.16); c.c.arc(0,0,w,0,math.pi); c.c.restore(); c.c.line_to(cx-w,cy+h); c.c.save(); c.c.translate(cx,cy+h); c.c.scale(1,.16); c.c.arc_negative(0,0,w,math.pi,0); c.c.restore(); c.c.close_path(); c._do(c.lg(cx-w,0,cx+w,0,(0,'#fff8e8'),(.45,side),(1,shade)),None,0,1.)
        c.O(cx,cy,w,'#efe6d2',ry=w*.16)
    def tower(c,cx,base,n,w0,w1,fh,tw=0,far=0,g=G):
        for i in range(n):
            u=i/(n-1); w=lin(w0,w1,u)*(1+.10*math.sin(i*1.35+tw)); yy=base-i*fh; ox=cx+9*math.sin(i*.55+tw)*w0/120
            c.P(f'M{ox-w*.80} {yy} L{ox-w*.80} {yy-fh+2} L{ox+w*.80} {yy-fh+2} L{ox+w*.80} {yy}Z',c.lg(ox-w,0,ox+w,0,(0,'#cfeaf0'),(.5,'#7fb9c6'),(1,'#3f7286'))); [c.L(ox+q*w*.78,yy,ox+q*w*.78,yy-fh,'#f6efe0',max(1.,w*.016)) for q in np.linspace(-1,1,11)]
            slab(c,ox,yy-fh,w,fh*.16,i)
            if K:
                m=int(5+w/17)
                for j in range(m): a=math.pi*(j+.5)/m; bx,by=ox-math.cos(a)*w*.97,yy-fh+math.sin(a)*w*.155; bush(c,bx,by-2,w*rn.uniform(.10,.17),g,rn,14,rn.choice((None,None,'#ff9e7a','#fff3d0','#e86aa0')) if not far else None)
                for j in range(m//2): a=math.pi*rn.random(); bx,by=ox-math.cos(a)*w*.98,yy-fh+math.sin(a)*w*.155; l=rn.uniform(.4,1.15)*fh; c.curve([(bx,by),(bx+rn.uniform(-4,4),by+l*.5),(bx+rn.uniform(-7,7),by+l)],None,g[1+j%2],max(1.4,w*.028))
        yy=base-n*fh; c.O(ox,yy-2,w1*.8,'#f6efe0',ry=w1*.16)
        return ox,yy
    fog=hx('#dff0e6')
    for a,f in(((742,830,11,64,30,42,1.,1),.60),((120,840,9,70,34,44,2.4,1),.55),((470,820,7,52,28,40,.3,1),.66)):
        c=Cv(); ox,yy=tower(c,*a); c.L(ox,yy,ox,yy-70,'#f6efe0',3); im=layer(im,c,fog,f)
    c=Cv(); ox,yy=tower(c,596,980,12,188,78,66,.6)
    c.P(f'M{ox-60} {yy} C{ox-60} {yy-70} {ox+60} {yy-70} {ox+60} {yy}Z','#bfe6ea',a=.9); [c.P(f'M{ox+q*58} {yy} Q{ox+q*50} {yy-46} {ox} {yy-54}',None,'#f6efe0',2.4) for q in(-1,-.6,-.2,.2,.6,1)]
    if K: bush(c,ox,yy-10,34,G,rn,24)
    for k in range(9):   # solar petals
        a=-math.pi*(.06+.88*k/8); l=136; bx,by=ox+math.cos(a)*l,yy-64+math.sin(a)*l*.62; c.P(f'M{ox} {yy-56} Q{(ox+bx)/2+math.sin(a)*20} {(yy-56+by)/2-math.cos(a)*18} {bx} {by} Q{(ox+bx)/2-math.sin(a)*20} {(yy-56+by)/2+math.cos(a)*18} {ox} {yy-56}Z',c.lg(ox,yy-56,bx,by,(0,'#1f4f7a'),(1,'#3f8fc0')),'#f6d88a',2.2)
    im=layer(im,c,fog,.06)
    c=Cv()   # kites and gliders
    for a,b,s,t,f in((190,330,1.,-.2,'#e8593a'),(300,470,.6,.15,'#f3b233'),(820,300,.55,-.1,'#e8593a')): c.push(a,b,t,s); c.P('M-64 0 Q-20 -34 60 -30 Q20 -8 0 6 Q-30 10 -64 0Z',f); c.P('M-64 0 Q-10 -14 60 -30',None,'#fff6e0',3); c.L(0,4,6,36,'#4a3a2a',2); c.O(6,42,6,'#4a3a2a'); c.pop()
    im=layer(im,c,fog,.08)
    c=Cv(); c.P('M0 1125 L0 900 Q160 868 330 902 L430 1125Z',c.lg(0,880,0,1125,(0,'#e7b98a'),(1,'#b5714a')))      # stepped ghat down to water
    for i in range(7): yy=914+i*30; c.P(f'M{-10} {yy} Q160 {yy-22} {332+i*15} {yy+6} L{336+i*15} {yy+16} Q160 {yy-10} -10 {yy+12}Z','#f7dcb4' if i%2==0 else '#cf9468')
    c.P('M330 900 C460 930 560 960 900 940 L900 1125 L430 1125Z',c.lg(0,910,0,1125,(0,'#9fd6cf'),(1,'#2f8f94')))
    for i in range(46): a,b=rn.uniform(400,900),rn.uniform(960,1120); l=rn.uniform(14,70); c.L(a,b,a+l,b+rn.uniform(-1,1),rn.choice(('#e9fff6','#fff1c4','#1f7a84')),rn.uniform(1.5,3.5),.55)
    for a,b,s,f in((96,968,1.,'#d8452e'),(140,972,.95,'#f0b42e'),(256,1000,1.12,'#2f6f8f'),(236,938,.8,'#f4efe2'),(52,1050,1.3,'#7a3f8f')): c.push(a,b,0,s); c.P('M-9 0 L-11 -34 Q-10 -46 0 -46 Q10 -46 11 -34 L9 0Z',f); c.O(0,-54,8,'#7a4a30'); c.P('M-8 -56 Q0 -68 8 -56 Q0 -60 -8 -56Z','#2a1a14'); c.pop()
    c.push(470,1010); c.P('M-84 0 Q0 34 92 -4 L80 18 Q0 44 -70 20Z','#8a4a2c'); c.P('M-4 0 L-4 -92 Q52 -60 58 -8Z','#fff1d6'); c.P('M-4 -92 Q52 -60 58 -8',None,'#e8593a',3); c.O(-34,-14,8,'#7a4a30'); c.P('M-46 4 Q-34 -14 -22 4Z','#e8593a'); c.pop()
    if K:
        for a,b,r_ in((30,900,96),(330,880,52),(-20,1080,120),(872,900,84),(900,1060,120)): bush(c,a,b,r_,G,rn,90,'#ffd9a0')
        for i in range(60): a=rn.choice((rn.uniform(-10,210),rn.uniform(740,910))); b=rn.uniform(1060,1130); l=rn.uniform(30,90); c.curve([(a,b),(a+rn.uniform(-14,14),b-l*.6),(a+rn.uniform(-30,30),b-l)],None,rn.choice(G[:4]),3)
    im=over(im,c); ang=flow(im,5); src=im.copy()
    im=paint(src,[(9000,34,11,.5,.045,.85,.1,3,0),(34000,18,6,.5,.04,.85,.1,1.1,.03),(42000,10,3.2,.4,.03,.85,.1,0,.06)],ang,under=src,imp=.16,seed=5)
    im=np.clip(im,0,1)**1.22; im=bloom(im,.86,.14,(14,50)); return paper(np.clip(sat(con(im,1.08,.5),1.12),0,1),.04)
def hud(K):
    P=K>.5; cy_='#7fe9ff'; or_='#ff7a1c'; dim=.34
    def L_(a,w): return (w,a) if P else (1.5,.62)
    c=Cv(); X,Y=450,520
    def ring(r,w,a,d=None,col=cy_,a0=0,a1=6.2832):
        w,a=L_(a,w); 
        if d: c.c.set_dash(d)
        c.O(X,Y,r,None,col if P else cy_,w,a,a0=a0,a1=a1); c.c.set_dash([])
    def ticks(r0,r1,n,w,a,ev=0,r2=0,a0=0,a1=6.2832):
        for i in range(n): q=a0+(a1-a0)*i/n; e=r2 if ev and i%ev==0 else r1; ww,aa=L_(a*(1.6 if ev and i%ev==0 else 1),w); c.L(X+math.cos(q)*r0,Y+math.sin(q)*r0,X+math.cos(q)*e,Y+math.sin(q)*e,cy_,ww,min(1,aa))
    # wire planet
    for i in range(1,12): la=math.pi*(i/12-.5); rr,yy=math.cos(la)*214,math.sin(la)*214; w,a=L_(.20,1); c.c.save(); c.c.translate(X,Y); c.c.rotate(-.35); c.O(0,yy*.93,max(rr,1),None,cy_,w,a,ry=max(rr*.36,1)); c.c.restore()
    for i in range(12): w,a=L_(.20,1); c.c.save(); c.c.translate(X,Y); c.c.rotate(-.35); q=abs(math.cos(i*math.pi/12))*214; c.O(0,0,max(q,1.5),None,cy_,w,a,ry=214); c.c.restore()
    ring(214,2.4,.9); ring(232,1,.4); ticks(238,246,120,1,.45,10,258); ring(286,9,.22,[3,7]); ring(304,1.2,.55); ring(330,16,.16,None,cy_,-.4,1.2); ring(330,16,.16,None,cy_,2.2,3.7); ring(352,1.2,.5,[26,10]); ticks(362,372,72,1.2,.5,6,384); ring(330,5,.95,None,cy_,-2.2,-1.5); ring(286,3,.9,None,cy_,.6,1.5)
    for i in range(12): q=i*math.pi/6-math.pi/2; w,a=L_(.6,1); c.text(f'{i*30:03d}',X+math.cos(q)*402,Y+math.sin(q)*402,'share-tech-mono',17 if P else 18,cy_,a,0,'m')
    # trajectory + target
    tx_,ty=596,404; w,a=L_(.9,2.2); c.c.set_dash([9,7] if P else []); c.curve([(118,870),(240,700),(380,560),(500,470),(tx_,ty)],None,cy_,w,a); c.c.set_dash([])
    for i,(a_,b_) in enumerate(((196,756),(300,637),(424,522))): w,a=L_(.8,1.6); c.poly([(a_,b_-8),(a_+8,b_),(a_,b_+8),(a_-8,b_)],None,cy_,w,a); c.text(f'WP-{i+1:02d}',a_-16,b_-20,'share-tech-mono',16 if P else 18,cy_,a*.8,0,'r')
    o=or_ if P else cy_; w,a=L_(1,3.2)
    for s,t in((-1,-1),(1,-1),(1,1),(-1,1)): c.P(f'M{tx_+s*46} {ty+t*22} L{tx_+s*46} {ty+t*46} L{tx_+s*22} {ty+t*46}',None,o,w if P else 1.5,a)
    c.O(tx_,ty,16,None,o,w if P else 1.5,a); c.O(tx_,ty,4.5,o); [c.L(tx_+dx*22,ty+dy*22,tx_+dx*34,ty+dy*34,o,w if P else 1.5,a) for dx,dy in((1,0),(-1,0),(0,1),(0,-1))]
    c.P(f'M{tx_+46} {ty-46} L{tx_+84} {ty-84} L{tx_+214} {ty-84}',None,o,2 if P else 1.5,a); c.text('CONTACT',tx_+90,ty-106,'michroma',25 if P else 18,o,1 if P else a); c.text('UNKNOWN / CLOSING',tx_+90,ty-64,'share-tech-mono',18,o,1 if P else a); c.text('00:41',tx_+90,ty-24,'michroma',42 if P else 18,o,1 if P else a)
    if P: c.B(tx_+84,ty-124,4,38,o)
    r=random.Random(5)
    def block(x,y,w_,h_,t):
        w,a=L_(.45,1); c.P(f'M{x} {y+14} L{x} {y} L{x+14} {y} M{x+w_-14} {y} L{x+w_} {y} L{x+w_} {y+14} M{x} {y+h_-14} L{x} {y+h_} L{x+14} {y+h_} M{x+w_-14} {y+h_} L{x+w_} {y+h_} L{x+w_} {y+h_-14}',None,cy_,w,a); w,a=L_(.95,1); c.text(t,x+14,y+22,'michroma',13.5 if P else 18,cy_,a)
    block(36,40,250,150,'HULL'); 
    for i in range(6): v=r.uniform(.3,.96); w,a=L_(.85,1); c.B(52,82+i*17,214,8,cy_,a=.10 if P else .25); c.B(52,82+i*17,214*v,8,cy_,a=(.75 if P else .55))
    block(612,40,252,150,'SIGNAL'); w,a=L_(.95,2); c.curve([(628+i*5.6,118+math.sin(i*.55)*26*math.exp(-((i-22)/12)**2)+r.uniform(-5,5)) for i in range(40)],None,cy_,w,a)
    for i in range(5): c.L(628,84+i*20,848,84+i*20,cy_,1,.14 if P else .6)
    block(36,944,360,146,'LOG'); 
    for i,t in enumerate(('0417  drift corrected','0418  antenna 3 silent','0419  it answered')): w,a=L_((.5,.65,1)[i],1); c.text(t,52,994+i*30,'share-tech-mono',21 if P else 18,cy_ if i<2 or not P else '#ffffff',a)
    block(428,944,436,146,'RANGE'); 
    for i in range(37): h=8+ (i%6==0)*14; w,a=L_(.6,1.4); c.L(450+i*10.8,1060,450+i*10.8,1060-h,cy_,w,a)
    w,a=L_(1,1); c.text('12 480',446,1006,'michroma',38 if P else 18,cy_,a); c.text('km',676 if P else 540,1016,'share-tech-mono',22 if P else 18,cy_,.6); c.P('M690 1066 l-8 14 l16 0Z',o)
    for i in range(26): w,a=L_(.32,1); c.text(''.join(r.choice('0123456789ABCDEF') for _ in range(6)),20+(i%2)*796,232+(i//2)*50,'share-tech-mono',14 if P else 18,cy_,a)
    a=c.arr()[0]; bg=gl('''vec3 img(vec2 p){vec3 c=mix(vec3(.010,.028,.045),vec3(.004,.010,.020),length(p));float n=fbm(p*2.2+3.);c+=vec3(.02,.06,.08)*S(.45,.8,n)*.7;c+=step(.9985,h2(floor(p*240.)))*.5*h2(floor(p*240.)+2.);vec2 g=abs(fract(p*9.)-.5);c+=vec3(.05,.12,.15)*S(.49,.5,max(g.x,g.y))*.5;return c;}''',K=K)
    im=bg+a
    if P: im=im+blur(a,5)*.65+blur(a,22)*.75; yy=np.arange(H)[:,None,None]; im=im*(.94+.06*np.sin(yy*math.pi/1.5)); x,y=XY(); u,v=(x/W-.5),(y/H-.5); rr=u*u+v*v; im=warp(im,-u*rr*70,-v*rr*70,cv2.BORDER_CONSTANT); im=ca(im,2.2); im=vig(im,.35)
    return grain(np.clip(im,0,1),.03)
def y2k(K):
    m=place(cv2.resize(txt('2000','michroma',300),(760,300)),450,560); x,y=XY(); m=warp(m,np.zeros_like(x),-70*np.sin((x-60)/780*math.pi),cv2.BORDER_CONSTANT); m=(blur(m,9)>.46).astype(np.float32); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))); ms=blur(m,1.1)
    dt=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); hm=np.sqrt(np.clip(1-(1-np.clip(dt/34,0,1))**2,0,1)); hm=blur(hm,3.2)
    im=gl('''
    vec3 env(vec3 r){float y=r.y+.10*sin(r.x*4.);vec3 c=mix(vec3(.99,1.,1.),vec3(.45,.72,.98),S(.95,.25,y));c=mix(c,vec3(.10,.22,.48),S(.20,.02,y));c=mix(c,vec3(.04,.07,.18),S(.02,-.06,y));c=mix(c,vec3(.55,.62,.78),S(-.06,-.35,y));c=mix(c,vec3(1.),S(-.5,-.95,y));return c;}
    vec3 bub(vec3 c,vec2 p,vec2 o,float r){vec2 q=(p-o)/r;float d=length(q);if(d>1.)return c;float z=sqrt(1.-d*d);vec3 n=vec3(q,z);float f=pow(1.-z,2.2);vec3 ir=.5+.5*cos(6.28*(vec3(0,.33,.67)+z*1.4+q.x*.5+q.y*.3));vec3 k=mix(c*1.02,c*.75+ir*.45,f);k+=vec3(1.)*S(.30,.10,length(q-vec2(-.40,.46))*1.0)*.85+vec3(.8,.95,1.)*S(.22,.05,length(q-vec2(.42,-.50)))*.5;k+=f*.35*vec3(.8,.95,1.);return mix(c,k,S(1.,.985,d));}
    vec3 img(vec2 p){vec3 c=mix(vec3(.88,.97,1.),vec3(.16,.50,.93),S(1.1,-1.,p.y+.25*sin(p.x*2.)));float r=length(p-vec2(.25,.35));c+=vec3(.5,.7,.6)*exp(-r*2.2)*.4;
      vec2 g=fract(p*22.)-.5;c=mix(c,vec3(1.),S(.17,.12,length(g))*.30*S(-.2,-1.,p.y));for(int i=0;i<4;i++){float f=float(i);float d=abs(length((p-vec2(-.35,.45))*vec2(1.,1.))-(.30+.16*f))-.012;c=mix(c,vec3(1.),S(.004,.0,d)*.28);}
      if(K>.5){c=bub(c,p,vec2(.40,.66),.27);c=bub(c,p,vec2(-.56,.74),.15);c=bub(c,p,vec2(-.50,-.62),.23);c=bub(c,p,vec2(.55,-.52),.13);c=bub(c,p,vec2(.08,.86),.07);c=bub(c,p,vec2(.18,-.78),.09);}
      vec2 q=p;q.y+=.03;q=rot(.24)*q;float el=length(q/vec2(.86,.25));float w=abs(el-1.);bool back=q.y>0.;vec3 rn=normalize(vec3(q.x*.3,sign(el-1.)*S(.0,.06,w)*1.3,.7));
      float a=tx(tm,p).r;float sd=tx(tm,p+vec2(-.02,.035)).r;vec3 rc=K>.5?env(rn):vec3(.72);if(back)c=mix(c,rc,S(.062,.052,w));
      c=mix(c,c*vec3(.35,.5,.75),sd*.35*(1.-a));if(a>.01){float e=.0035;vec3 n=normalize(vec3(tx(hm,p-vec2(e,0)).r-tx(hm,p+vec2(e,0)).r,tx(hm,p-vec2(0,e)).r-tx(hm,p+vec2(0,e)).r,.052));vec3 rf=reflect(vec3(0,0,-1),n);vec3 k=K>.5?env(vec3(rf.x,rf.y+(p.y-.0)*.55,rf.z))+pow(max(dot(n,normalize(vec3(-.45,.7,.55))),0.),50.)*.9:vec3(.60);c=mix(c,k,a);}
      if(!back)c=mix(c,rc,S(.062,.052,w));return c;}''',tex=dict(tm=ms,hm=hm),K=K,aa=2)
    c=Cv()
    if K:
        for a,b,s in((250,398,64),(700,690,46),(806,440,30),(128,640,26),(560,330,20)): c.P(f'M{a} {b-s} Q{a+s*.09} {b-s*.09} {a+s} {b} Q{a+s*.09} {b+s*.09} {a} {b+s} Q{a-s*.09} {b+s*.09} {a-s} {b} Q{a-s*.09} {b-s*.09} {a} {b-s}Z','#ffffff')
    c.B(60,56,250,52,c.lg(0,56,0,108,(0,'#ffffff'),(.5,'#c9dcf2'),(.52,'#8fb4e0'),(1,'#eaf4ff')) if K else '#b9c3cf','#2b5fa8',2,r=26); c.text('enter the future',185,81,'michroma',17,'#123a7a',1,0,'m')
    c.text('hello_world.net',60,1060,'michroma',22,'#ffffff'); c.text('version 2.0 / best viewed at 800 x 600',60,1092,'share-tech-mono',18,'#ffffff',.9); [c.B(730+i*28,1050,20,20,'#ffffff' if i<3 else None,'#ffffff',2,r=10) for i in range(4)]
    im=over(im,c); a=c.arr()[1]
    if K: im=bloom(np.clip(im,0,1.2),.92,.35,(8,30))
    return grain(np.clip(im,0,1),.018)
def indofuture(K):
    x,y=XY(); n=noise(1.6,6,81,ax=.8,ay=2.2); im=grad([(0,'#0a0630'),(.40,'#2c1160'),(.66,'#8a2560'),(.80,'#e8623a'),(.86,'#ffb04a'),(1,'#ffb04a')])
    st=np.random.default_rng(2).random((H,W)); im=im+((st>.9988)*(y<640)*.9*np.random.default_rng(3).random((H,W)))[...,None]; im=im*(.86+.30*n[...,None])
    c=Cv(); X=450; go,go2='#ffcf6a','#b86a1c'
    d=np.hypot(x-X,y-330); m=sst(259,256,d); im=im*(1-m[...,None])+lin(hx('#ff8a4a'),hx('#ffe0a0'),sst(600,90,y)[...,None])*(.90+.2*(noise(5,5,83)-.5))[...,None]*m[...,None]; im=im+hx('#ff7a3a')*(np.exp(-np.clip(d-256,0,999)/70)*(1-m)*.55)[...,None]
    if K:  # yantra rings round the moon
        for r_,w,a in((276,2,.9),(292,1,.6),(330,2.6,.8),(336,1,.5)): c.O(X,330,r_,None,go,w,a)
        for i in range(48): q=i*math.pi/24; c.push(X+math.cos(q)*311,330+math.sin(q)*311,q+math.pi/2); c.P('M0 16 Q-13 0 0 -16 Q13 0 0 16Z',None,go,1.8,.9); c.pop()
        for i in range(24): q=i*math.pi/12; c.O(X+math.cos(q)*352,330+math.sin(q)*352,3.4,go)
    im=over(im,c); fog=hx('#f07a48')
    def gop(c,cx,base,w0,w1,tiers,h,k1,k2,light,orn=1):
        """gopuram: every storey repeats the one below, smaller"""
        yy=base; e='#ffb347'
        for i in range(tiers):
            u=i/tiers; w=lin(w0,w1,u**.92); th=h/tiers*(1.22-.44*u); y0,y1=yy,yy-th; g=c.lg(cx-w/2,0,cx+w/2,0,(0,k1),(.30,k2),(.62,k1),(1,'#14081f')); c.poly([(cx-w/2,y0),(cx-w*.48,y1),(cx+w*.48,y1),(cx+w/2,y0)],g); yy=y1
            if not orn: continue
            c.B(cx-w*.525,y0-th*.13,w*1.05,th*.13,k2); c.B(cx-w*.50,y1,w,th*.10,k2); c.L(cx-w*.525,y0-th*.13,cx+w*.525,y0-th*.13,e,1.2,.8*light); nb=max(3,int(9-i*.55))|1
            for j in range(nb):
                q=(j-(nb-1)/2)/nb; px=cx+q*w*1.0; bw=w/nb*.74; mid=j==nb//2; bh=th*(.72 if mid else .56)
                c.B(px-bw/2,y0-th*.13-bh,bw,bh,k1); 
                if mid: arch(c,px,y0-th*.13,bw*.62,bh*.92,'#58f0e0' if light else '#2a1440'); c.O(px,y0-th*.13-bh*1.04,bw*.40,k2,e,1.4,a0=math.pi,a1=2*math.pi)
                else:
                    c.L(px-bw*.5,y0-th*.13,px-bw*.5,y0-th*.13-bh,e,1.1,.55*light); c.L(px+bw*.5,y0-th*.13,px+bw*.5,y0-th*.13-bh,e,1.1,.55*light); c.O(px,y0-th*.13-bh*.40,bw*.20,e,a=.85*light+.1); c.P(f'M{px-bw*.5} {y0-th*.13-bh} Q{px-bw*.4} {y0-th*.13-bh*1.42} {px} {y0-th*.13-bh*1.52} Q{px+bw*.4} {y0-th*.13-bh*1.42} {px+bw*.5} {y0-th*.13-bh}Z',k2,e,1.,.95)
        if orn:
            w=w1*1.18; c.P(f'M{cx-w/2} {yy} Q{cx-w*.56} {yy-w*.40} {cx} {yy-w*.42} Q{cx+w*.56} {yy-w*.40} {cx+w/2} {yy}Z',c.lg(cx-w/2,0,cx+w/2,0,(0,k1),(.35,go2),(1,k1)),e,2)
            for j in range(5): px=cx+(j-2)*w*.20; b=yy-w*.40+abs(j-2)*w*.035; c.P(f'M{px-5} {b} Q{px-11} {b-9} {px} {b-13} Q{px+11} {b-9} {px+5} {b}Z',go); c.P(f'M{px-3.500} {b-13} L{px} {b-38} L{px+3.500} {b-13}Z',go)
        return yy
    for a in((118,878,150,50,7,360),(790,878,170,58,8,410),(255,884,96,36,6,230),(660,884,100,36,6,250)): c=Cv(); gop(c,*a,'#4a1a50','#7a2c58',.4,K>.5); im=layer(im,c,fog,.48)
    c=Cv(); top=gop(c,X,916,372,104,10,640,'#3a1038','#8a3440',1.,K>.5)
    if K:
        for s in(-1,1):    # lotus-petal sails
            for k,(l,a,w) in enumerate(((250,.50,44),(225,.18,40),(190,-.14,34))): bx,by=X+s*150,840-k*64; ex,ey=bx+s*math.cos(a)*l,by-math.sin(a)*l; nx,ny=math.sin(a)*w*s,math.cos(a)*w; c.P(f'M{bx} {by} Q{(bx+ex)/2-nx} {(by+ey)/2-ny} {ex} {ey} Q{(bx+ex)/2+nx} {(by+ey)/2+ny} {bx} {by}Z',c.lg(bx,by,ex,ey,(0,'#0f6f78'),(1,'#58f0e0')),go,2.4); c.L(bx,by,ex,ey,go,1.4,.8)
    im=layer(im,c,fog,.05)
    # stepwell floor: triangles of stairs going down to light
    c=Cv(); c.B(0,900,900,225,'#1c0a2a')
    for j in range(6):
        y0=904+j*(20+j*5.2); h=20+j*5.2+5; n_=15-j; w=900/(n_-3)*1.02
        for i in range(-1,n_+1):
            px=450+(i-n_/2)*w
            for s in range(4): u=s/4; c.P(f'M{px+w*u*.5} {y0+h*u} L{px+w*(1-u*.5)} {y0+h*u} L{px+w*(1-u*.5)} {y0+h*(u+.13)} L{px+w*u*.5} {y0+h*(u+.13)}Z','#b5523a' if j%2==0 else '#8a3a48',a=.95-.5*u)
        if K: c.L(0,y0,900,y0,go,1.6,.8)
    c.P('M300 1125 L372 1010 L528 1010 L600 1125Z','#0a2a3a'); im=layer(im,c,fog,.0)
    if K:
        c=Cv(); c.P('M300 1125 L372 1010 L528 1010 L600 1125Z','#39e6d6',a=.55); 
        for i in range(5):
            for j in range(3): px,py=lin(336+j*-8,564+j*8,i/4),1030+j*34; c.O(px,py,3,'#ffffff'); c.O(px,py,14,None,'#d8fff8',1.8,ry=9)
        for s in(-1,1): c.curve([(450+s*150,1125),(450+s*118,1040),(450+s*190,985),(450+s*300,960),(450+s*420,912)],None,'#58f0e0',2.6); c.curve([(450+s*175,1125),(450+s*140,1052),(450+s*210,1000),(450+s*330,976),(450+s*450,930)],None,go,1.6); [c.O(450+s*q,v,5,'#ffffff','#58f0e0',2.4) for q,v in((118,1040),(190,985),(300,960))]
        a=c.arr()[0]; im=im*(1-c.arr()[1][...,None]*.5)+a*.9+blur(a,12)*.8
    c=Cv(); 
    for px,py,s,f in((168,1086,1.2,'#d8322a'),(214,1092,1.12,'#150820'),(742,1080,1.15,'#150820')):
        c.push(px,py,0,s); c.P('M-13 0 Q-18 -46 -9 -62 Q0 -68 9 -62 Q18 -46 13 0Z',f,'#ffb347',1.6); c.O(0,-74,10,'#150820','#ffb347',1.6); c.pop()
    im=over(im,c)
    c=Cv(); [(c.P(f'M{a-18*s} {b} Q{a} {b-9*s} {a+18*s} {b} Q{a} {b+7*s} {a-18*s} {b}Z','#2a0f3a',go,1.4),c.O(a,b-4*s,4*s,'#58f0e0')) for a,b,s in((210,470,1.1),(700,540,.9),(120,600,.7),(780,380,.8))]; im=over(im,c); im=bloom(im,.66,.50,(5,20,70)); return grain(vig(np.clip(con(im,1.04,.45),0,1),.35),.028)
M=dict(atomic=atomic,solarpunk=solarpunk,hud=hud,y2k=y2k,indofuture=indofuture)
if __name__=='__main__': cli(M)
