from poster1 import *
def ukiyoe(K):
    P=K>.5; k='#1b2233'; c=Cv(); x,y=XY(); im=flat('#e9dcb8')
    fl=lambda f,*g:f
    # sky: one flat colour, wiped by hand along the top edge (bokashi)
    sky=hx('#e8d5a6')*np.ones((H,W,3),np.float32) if P else flat('#8fb0b5')
    if P: sky=lin(sky,hx('#1f3f66')*np.ones_like(sky),(sst(330,20,y+10*(noise(6,3,2)-.5))**1.1)[...,None]); sky=lin(sky,hx('#d98a63')*np.ones_like(sky),(sst(420,620,y)*.55)[...,None])
    im=sky; c.O(610,262,118,'#f6eecb',None if not P else k,3.4); im=over(im,c)
    def hill(pts,f,lo,g,w=3.6):
        nonlocal im
        c=Cv(); q=[tuple(v) for v in bz(pts,24)]; c.poly(q+[(960,1130),(-60,1130)],'#ffffff'); m=c.arr()[1]; col=hx(f)*np.ones((H,W,3),np.float32)
        if P: top=np.interp(np.arange(W),[v[0] for v in q],[v[1] for v in q])[None,:]; d=y-top; col=lin(col,hx(lo)*np.ones_like(col),sst(g[0],g[1],d)[...,None])
        im=im*(1-m[...,None])+col*m[...,None]; c=Cv(); 
        if P: c.curve(q[::4],None,k,w)
        return q,c
    q,c=hill([(-40,560),(60,470),(150,500),(260,372),(330,300),(400,372),(520,480),(640,440),(760,520),(940,500)],'#5f86a0','#e8d9b0',(20,210)); 
    if P: [c.curve([(330+s*i*9,306+i*15),(330+s*(i*13+8),330+i*18),(330+s*(i*17+10),356+i*20)],None,k,1.7) for s in(-1,1) for i in range(5)]
    im=over(im,c)
    q,c=hill([(-40,640),(120,560),(260,610),(430,540),(600,600),(760,552),(940,620)],'#3f6f6a','#e3d6ac',(10,130)); im=over(im,c)
    # river
    wt=flat('#3a6c8c'); 
    if P: wt=lin(flat('#8fb6b8'),hx('#1d4468')*np.ones_like(wt),sst(760,1125,y)[...,None])
    m=sst(718,720,y); im=im*(1-m[...,None])+wt*m[...,None]; c=Cv()
    if P:
        r=random.Random(3)
        for i in range(15):
            yy=742+i*24+i*i*.35; 
            for j in range(9): x0=r.uniform(-60,900); l=r.uniform(40,150)*(1+i*.05); c.curve([(x0,yy),(x0+l*.25,yy-5-i*.25),(x0+l*.5,yy),(x0+l*.75,yy+5+i*.25),(x0+l,yy)],None,'#e9f0e0' if j%3 else k,2.2+i*.06)
        for i in range(13): l=(96-i*4)*(1 if i%2 else .72); c.L(610-l+i%3*7,752+i*15,610+l-i%2*9,752+i*15,'#f6eecb',6.5)
    im=over(im,c)
    # trestle bridge and the night train
    c=Cv(); br='#8c4a32'; W_=3.4 if P else 0; K_=k if P else None
    c.poly([(-20,656),(920,612),(920,634),(-20,680)],br,K_,W_)
    for i in range(8):
        x0=40+i*122; yb=668-i*5.7; 
        for s in(-1,1): c.poly([(x0+s*8-5,yb),(x0+s*8+5,yb),(x0+s*34+6,yb+158),(x0+s*34-6,yb+158)],br,K_,W_)
        for t in(.33,.66): w=8+26*t; c.poly([(x0-w-5,yb+158*t-4),(x0+w+5,yb+158*t-4),(x0+w+5,yb+158*t+5),(x0-w-5,yb+158*t+5)],br,K_,2.4 if P else 0)
        c.L(x0-14,yb+50,x0+28,yb+150,K_ or br,2.6); c.L(x0+14,yb+50,x0-28,yb+150,K_ or br,2.6)
    for i in range(4):
        x0=236+i*172; y0=643-(x0*.0468); c.push(x0,y0,-.0468)
        if i==0: c.P('M-96 -6 L-96 -34 L-78 -34 L-78 -66 L-92 -84 L-58 -84 L-66 -66 L-66 -38 L16 -38 L16 -74 L66 -74 L66 -6Z','#23344a',K_,W_); c.O(-34,-42,15,'#23344a',K_,W_,a0=math.pi,a1=2*math.pi); c.B(24,-66,32,24,'#f3c95a',K_,2.4 if P else 0); c.poly([(-96,-6),(-120,2),(-96,2)],'#23344a',K_,W_); [c.O(qx,0,12,'#b5432f',K_,W_) for qx in(-74,-40,-8,40)]; c.P('M-96 -24 L-260 -44 L-260 12Z','#f6e3a0',a=.50 if P else .3)
        else: c.B(-78,-62,156,54,'#b5432f',K_,W_); c.P('M-82 -62 C-60 -76 60 -76 82 -62Z','#23344a',K_,W_); [c.B(-68+j*24,-52,16,22,'#f3c95a',K_,2.2 if P else 0) for j in range(6)]; c.B(-78,-22,156,5,'#f0dcae'); [c.O(qx,0,9,'#23344a',K_,2.6 if P else 0) for qx in(-58,-36,36,58)]
        c.pop()
    im=over(im,c)
    # smoke, as curls
    c=Cv(); 
    for i in range(11): t=i/10; x0=152+t*470+12*math.sin(i*2.3); y0=536-t*44-26*math.sin(t*3.0)+8*math.sin(i*1.7); rr=15+30*math.sin(min(1,t*1.25)*math.pi)**.6*(1-.35*t); c.O(x0,y0,rr,'#f1e8cd',K_,3 if P else 0)
    for i in range(11): t=i/10; x0=152+t*470+12*math.sin(i*2.3); y0=536-t*44-26*math.sin(t*3.0)+8*math.sin(i*1.7); rr=15+30*math.sin(min(1,t*1.25)*math.pi)**.6*(1-.35*t); c.O(x0,y0+3,rr-2.5,'#f1e8cd'); (c.O(x0-2,y0+3,rr*.52,None,k,2.2,a0=3.4+i,a1=6.4+i) if P else None)
    im=over(im,c)
    # pine, cropped hard and pushed into your face
    c=Cv(); r=random.Random(6)
    def bough(p,w0,w1):
        q=bz(p,20); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.stack([-d[:,1],d[:,0]],1); w=np.linspace(w0,w1,len(q))*(1+.10*np.sin(np.arange(len(q))*.7)); c.poly(np.vstack([q+n*w[:,None]/2,(q-n*w[:,None]/2)[::-1]]),'#6a4b38',K_,4 if P else 0)
        if P:
            for i in range(4,len(q)-4,5): s=r.choice((-1,1)); c.P(f'M{q[i][0]} {q[i][1]} q{6*s} {7} {-2*s} {15}',None,k,2)
        return q
    q1=bough([(950,1010),(820,930),(740,820),(800,700),(700,560),(560,470)] if 0 else [(960,1090),(850,980),(800,850),(846,720),(800,560),(690,470),(560,430)],92,12); q2=bough([(812,820),(700,800),(600,850),(470,830)],40,9); q3=bough([(836,680),(880,600),(930,560)],34,16)
    def pad(x0,y0,s):
        c.push(x0,y0,0,s); g=('#2c5a45','#3f7a58')
        for j,(dx,dy,rr) in enumerate(((-58,8,40),(0,-4,52),(58,8,40),(-26,-24,36),(30,-26,36))): c.O(dx,dy,rr,g[j%2],None,0,ry=rr*.50)
        if P:
            for j in range(62): a=r.uniform(-math.pi,0); dx=r.uniform(-84,84); l=r.uniform(16,28); bx,by=dx,14-abs(dx)*.06; c.L(bx,by-r.uniform(0,28),bx+math.cos(a)*l,by-r.uniform(4,30)+math.sin(a)*l*.6,k,1.9)
        c.pop()
    for (x0,y0,s) in((560,424,.98),(640,452,.86),(700,492,.9),(770,536,.82),(474,826,.92),(560,846,.86),(650,822,.84),(926,548,1.0),(868,640,.8)): pad(x0,y0,s)
    im=over(im,c)
    # title block and seal
    c=Cv(); c.B(52,70,62,236,'#c8432f' if P else '#b8bdb4',K_,3 if P else 0); [c.text(t,83,104+i*54,'noto-serif-jp-japanese-700-normal',42,'#f6eecb',1,0,'m') for i,t in enumerate('夜行列車')]; c.B(126,236,36,36,'#b5301f' if P else '#b8bdb4',r=4); c.text('夜',144,254,'noto-serif-jp-japanese-700-normal',26,'#f6eecb',1,0,'m'); im=over(im,c)
    if P:
        gr=noise(2.2,5,31,ax=.6,ay=1.0); w=np.sin((y*.07+gr*30+.02*x))*.5+.5; wf=noise(130,3,33,ax=.05,ay=1.)
        im=im*(.955+.035*w+.075*(wf-.5))[...,None]; im=im*(.97+.05*noise(300,1,5))[...,None]; e=np.minimum(np.minimum(x,900-x),np.minimum(y,1125-y)); m=sst(22,24,e+2*(noise(40,2,8)-.5)); im=im*m[...,None]+flat('#efe6cd')*(.97+.05*noise(260,2,9))[...,None]*(1-m[...,None]); c=Cv(); c.B(24,24,852,1077,None,k,3.4); im=over(im,c)
    return np.clip(im,0,1)
def inkwash(K):
    P=K>.5; x,y=XY(); pap=flat('#efe8d8')*(.97+.035*noise(4,4,1)+.03*(noise(220,2,2)-.5)+.02*(noise(90,2,3,ax=.15,ay=1.4)-.5))[...,None]; ink_=np.zeros((H,W),np.float32)
    def ridge(p,dens,fade,seed,edge=.30):
        q=bz(p,30); xs=q[:,0]; n1=np.interp(np.arange(W),xs,q[:,1]); r=noise(22,5,seed,h=1 if 0 else H)[300]; top=n1+(r-.5)*46; d=y-top[None,:]; n=noise(7,5,seed+1,ax=1.,ay=.55); s=noise(40,4,seed+2,ax=1.6,ay=.35); m=sst(-2,3,d)*np.exp(-np.clip(d,0,None)/(fade*(.45+1.2*n))); e=np.exp(-np.abs(d-3)/5)*sst(-3,1,d)*(s>.40)
        st=np.clip((noise(60,4,seed+5,ax=2.2,ay=.35)-.50)*5,0,1)*m*.7
        return np.clip(dens*m*(.55+.75*n)+edge*e*(.4+.9*n)+st*dens*.9,0,1)
    A=[ridge([(-60,420),(120,400),(250,260),(318,150),(380,236),(470,330),(640,400),(960,440)],.26,120,10,.12),ridge([(300,560),(470,520),(590,360),(660,214),(706,236),(760,390),(860,450),(960,470)],.46,120,20,.30),ridge([(-60,560),(40,520),(110,470),(190,540),(300,620),(420,660)],.34,70,30,.22)]
    wh=sst(290,330,x)[...]; A[1]=A[1]*sst(300,440,x); A[2]=A[2]*sst(430,300,x)
    for a in A: ink_=1-(1-ink_)*(1-a)
    mist=sst(.42,.72,noise(2.2,4,41,ax=.8,ay=2.2))*np.exp(-((y-560)/130)**2); ink_=ink_*(1-.75*mist)
    if not P: ink_=np.clip(ink_+.26+.18*noise(3,4,50)+.16*sst(500,1125,y),0,1)
    def stroke(p,w0,w1,d=.92,seed=1,dry=.5):
        nonlocal ink_
        q=bz(p,40); L=np.linspace(0,1,len(q)); dd=np.gradient(q,axis=0); ln=np.linalg.norm(dd,axis=1)[:,None]+1e-6; dd/=ln; n=np.stack([-dd[:,1],dd[:,0]],1); w=(w0+(w1-w0)*L)/2; w=w*np.minimum(1,L*14+.35)*np.minimum(1,(1-L)*10+.15); c=Cv(); c.poly(np.vstack([q+n*w[:,None],(q-n*w[:,None])[::-1]]),'#ffffff'); m=c.arr()[1]; ang=math.atan2(*(q[-1]-q[0])[::-1]); R=np.random.default_rng(seed)
        u=(x-q[0][0])*-math.sin(ang)+(y-q[0][1])*math.cos(ang); v=(x-q[0][0])*math.cos(ang)+(y-q[0][1])*math.sin(ang); ln_=np.linalg.norm(q[-1]-q[0])+1; b=cv2.remap(cv2.GaussianBlur(R.random((64,512)).astype(np.float32),(0,0),sigmaX=26,sigmaY=.8),np.clip(v/ln_*500,0,511).astype(np.float32),np.clip(u/max(w0,4)*26+32,0,63).astype(np.float32),cv2.INTER_LINEAR); b=(b-b.mean())/(b.std()+1e-6)
        t=np.clip(v/ln_,0,1); g=np.clip(1-np.clip((b*.22+dry*t*1.15-.42)*2.4,0,1),0,1); m=m*g*d*(.82+.25*noise(20,3,seed+60)); ink_=1-(1-ink_)*(1-m)
    # bamboo: each section one press of the brush
    for (x0,y0,x1,y1,w,d,s) in((806,1140,742,-20,34,.86,5),(868,1140,838,-20,20,.50,9)):
        n=8; r=random.Random(s); yy=0
        for i in range(n):
            a,b=i/n,(i+1)/n; f=lambda t:(x0+(x1-x0)*t+14*math.sin(t*3),y0+(y1-y0)*t); p,q=f(a+.006),f(b-.010); stroke([p,((p[0]+q[0])/2+2,(p[1]+q[1])/2),q],w*(1-.28*a),w*(1-.28*a)*.96,d,seed=s*10+i,dry=.42)
            jx,jy=f(b-.002); stroke([(jx-w*.62,jy+3),(jx,jy-3),(jx+w*.62,jy+4)],5,3,d,seed=s+i,dry=.2)
    def leaf(x0,y0,a,l,w,d,s): stroke([(x0,y0),(x0+math.cos(a)*l*.5,y0+math.sin(a)*l*.5-4),(x0+math.cos(a)*l,y0+math.sin(a)*l)],w,1.2,d,seed=s,dry=.35)
    r=random.Random(12)
    for (bx,by,n,sc,d) in((760,196,7,1.,.95),(778,420,6,.95,.92),(700,250,6,.9,.55),(836,300,6,.9,.48),(752,92,5,.8,.9)):
        stroke([(bx+36,by+26),(bx+10,by+8),(bx-26,by)],5,2,d,seed=int(by),dry=.2)
        for i in range(n): a=math.pi*(.98-.17*i)+r.uniform(-.12,.12); leaf(bx-18+i*8,by+r.uniform(-4,8),a,r.uniform(104,164)*sc,r.uniform(17,25)*sc,d*r.uniform(.8,1),int(bx+i*13))
    # one boat, one man
    stroke([(196,866),(268,886),(352,862)],13,7,.95,70,.15); stroke([(206,868),(270,878),(344,862)],5,3,.9,71,.1); stroke([(286,868),(284,842),(288,822)],17,11,.92,72,.1); stroke([(270,824),(288,806),(308,824)],10,5,.95,73,.05); stroke([(270,826),(290,822),(308,826)],5,4,.95,76,.05); stroke([(296,838),(336,790),(388,742)],3.4,1.6,.9,74,.05); stroke([(388,742),(392,800),(390,868)],1.3,1.,.6,75,.0)
    for i,(x0,l,yy) in enumerate(((150,120,900),(300,150,912),(228,80,926),(380,70,894))): stroke([(x0,yy),(x0+l*.5,yy+2),(x0+l,yy-1)],3.2,1.2,.34,80+i,.4)
    for i in range(5): q=420+i*26+i*i*2; stroke([(q,560-i*17),(q+9,553-i*17),(q+17,560-i*17)],3.,2.,.75,90+i,.1); stroke([(q+17,560-i*17),(q+27,552-i*17),(q+36,557-i*17)],3.,1.4,.75,95+i,.1)
    if not P:
        for i in range(16): x0=r.uniform(20,880); leaf(x0,r.uniform(620,1090),r.uniform(-2.6,-.5),r.uniform(60,130),r.uniform(8,15),.6,200+i)
        for i in range(26): x0=r.uniform(-20,820); yy=r.uniform(930,1110); stroke([(x0,yy),(x0+60,yy+4),(x0+r.uniform(90,180),yy)],5,2,.5,300+i,.3)
    bleed=blur(ink_,3.2)*.16+blur(ink_,11)*.05; t=np.clip(ink_+bleed*(1-ink_),0,1); im=pap*(1-t[...,None])+hx('#15161a')*t[...,None]*1.+0
    c=Cv(); c.B(92,118,58,58,'#b92f22',r=5); c.text('雨',121,146,'noto-serif-jp-japanese-700-normal',42,'#efe8d8',1,0,'m'); a=c.arr(); n=np.clip((noise(80,3,66)-.36)*9,.25,1); im=im*(1-(a[1]*n)[...,None])+a[0]*n[...,None]
    c=Cv(); [c.text(t,121,220+i*40,'noto-serif-jp-japanese-500-normal',32,'#1a1b1f',.88,0,'m') for i,t in enumerate('山雨欲来')]; im=over(im,c)
    return np.clip(im,0,1)
class WC:
    """watercolour: pigment pools at the edge of every wet shape, and the paper shows through"""
    def __init__(s,P): s.P=P; s.im=flat('#f6f1e4')*(.985+.02*noise(5,3,1))[...,None] if P else flat('#f6f1e4'); s.i=0; s.tooth=noise(330,1,2)*.6+noise(150,2,3)*.4
    def wash(s,d,col,a=.8,wet=5,edge=.5,bloom_=.25,col2=None,dirn=None,seed=None,lift=.90):
        s.i+=1; q=seed or s.i; c=Cv(); (d(c) if callable(d) else c.P(d,'#ffffff')); m=c.arr()[1]
        if not s.P: s.im=s.im*(1-m[...,None])+hx(col)*m[...,None]; return
        n1,n2_=noise(13,5,q*3),noise(13,5,q*3+1); m=warp(m,(n1-.5)*wet*4.5,(n2_-.5)*wet*4.5,cv2.BORDER_CONSTANT); m=np.clip((blur(m,1.2)-.5)*2.6+.5,0,1)
        s.im=s.im*(1-(m*lift)[...,None])+flat('#f6f1e4')*(m*lift)[...,None]; dr=np.clip((s.tooth-.62)*8,0,1)*sst(.45,.85,noise(3,3,q*7)); m=m*(1-dr*.7)
        ed=np.clip(m-blur(m,5),0,1)*1.9*edge+np.clip(m-blur(m,1.8),0,1)*1.5*edge; cl=noise(3.2,4,q*5); bl=np.clip(1-np.abs(noise(2.6,5,q*11)-.55)*16,0,1)*bloom_
        den=m*(a*(.42+.95*cl)+ed+bl*.35)+m*(s.tooth-.5)*.34*a; den=np.clip(den,0,1.5); C=hx(col)*np.ones((H,W,3),np.float32)
        if col2: t=sst(.30,.70,noise(2.4,4,q*13)) if dirn is None else np.clip((XY()[1]-dirn[0])/(dirn[1]-dirn[0])+(noise(4,4,q*13)-.5)*.7,0,1); C=lin(C,hx(col2)*np.ones_like(C),t[...,None])
        s.im=s.im*np.exp(-den[...,None]*(1-C)*1.45)
def watercolour(K):
    P=K>.5; w=WC(P); r=random.Random(5)
    w.wash('M-40 -40 L940 -40 L940 470 C820 520 760 400 640 440 C520 480 470 560 340 520 C220 480 120 560 -40 500Z','#7fb4cf',.62,14,.34,.6,'#b9d3d8',(0,560)); w.wash('M560 60 C640 20 760 60 820 120 C760 170 640 160 560 60Z','#6fa3c6',.35,16,.2,.5,lift=0)
    w.wash('M-40 640 C80 560 200 620 330 590 L330 720 L-40 730Z','#86a876',.6,10,.4,.4,'#5f8f7a')
    # the house
    w.wash('M208 420 L742 420 L742 900 L208 900Z','#f2c14e',.74,3.4,.55,.45,'#e8a23c',(420,900)); w.wash('M590 424 L742 424 L742 898 L590 898Z','#d98a3a',.42,4,.3,.3,lift=0)
    w.wash('M172 428 L262 300 L694 300 L782 428Z','#c65a3a',.82,3.4,.6,.5,'#a8402c',(300,430)); w.wash('M172 428 L782 428 L782 446 L172 446Z','#7a3526',.6,2.4,.4,.1)
    if 1:
        for i in range(15): x0=262+i*31; x1=172+i*43.6; w.wash(f'M{x0} 302 L{x0+4} 302 L{x1+6} 426 L{x1} 426Z','#8f3524',.42,1.6,.2,.1,lift=0)
    for x0 in(258,596): 
        w.wash(f'M{x0} 520 L{x0+92} 520 L{x0+92} 680 L{x0} 680Z','#2f4f66',.85,2.4,.5,.4,'#4f7f8f',(520,690))
        for s in(0,1): xx=x0-42 if s==0 else x0+96; w.wash(f'M{xx} 514 L{xx+38} 514 L{xx+38} 686 L{xx} 686Z','#2f8fa8',.84,2.2,.55,.3,'#1f6f94'); [w.wash(f'M{xx+5} {530+j*15} L{xx+33} {530+j*15} L{xx+33} {534+j*15} L{xx+5} {534+j*15}Z','#174f6a',.45,1.,.2,0,lift=0) for j in range(10)]
    w.wash('M424 900 L424 596 C424 548 526 548 526 596 L526 900Z','#2a7f99',.88,2.4,.6,.4,'#16566f',(560,900)); w.wash('M474 560 L478 560 L478 898 L474 898Z','#0f3f55',.6,1.4,.2,0,lift=0); [w.wash(f'M{q} {u} L{q+32} {u} L{q+32} {u+60} L{q} {u+60}Z','#16566f',.5,1.6,.4,.1,lift=0) for q in(434,486) for u in(640,730,820)]
    w.wash('M398 900 L552 900 L566 920 L384 920Z','#b9a58f',.6,2.4,.4,.2); w.wash('M370 920 L580 920 L596 944 L354 944Z','#a08c7c',.6,2.4,.4,.2)
    # ground, with the shadow doing the work
    w.wash('M-40 900 L210 900 L360 944 L600 944 L740 898 L940 890 L940 1170 L-40 1170Z','#dcc09a',.46,8,.3,.6,'#c9a078'); w.wash('M600 946 L742 900 L940 930 L940 1010 L760 1040 L520 990Z','#7a6a9a',.52,9,.35,.5,lift=0); w.wash('M60 1040 L300 1000 L420 1040 L240 1090Z','#7a6a9a',.40,9,.35,.5,lift=0)
    # bougainvillea, dropped in wet
    def blobs(cx,cy,rx,ry,n,sz,sd):
        q=random.Random(sd); P_=[(cx+q.gauss(0,rx),cy+q.gauss(0,ry),q.uniform(.5,1)*sz) for _ in range(n)]; return lambda c:[c.O(a,b,s,'#ffffff',ry=s*q.uniform(.6,1),rot=q.uniform(0,3)) for a,b,s in P_]
    w.wash(blobs(720,380,66,90,60,24,1),'#5f8f4a',.7,6,.4,.4,'#2f6a4a'); w.wash(blobs(740,540,48,120,50,20,2),'#4f8a4a',.65,6,.4,.4,'#2f6a4a')
    for i,(cx,cy,rx,ry,n,sz) in enumerate(((700,360,70,70,44,21),(752,470,50,80,40,19),(660,420,56,40,26,16),(764,620,34,84,26,15),(790,780,24,60,14,11))): w.wash(blobs(cx,cy,rx,ry,n,sz,10+i),'#e0418c',.78,6,.5,.6,'#b8266a')
    w.wash(blobs(716,400,90,130,40,8,31),'#8f1f5f',.6,3,.3,.2,lift=0); w.wash(blobs(680,930,90,26,26,6,33),'#e0418c',.7,2,.4,.2)
    # palm
    w.wash('M92 1010 C104 820 96 640 130 470 L148 472 C124 640 136 830 130 1010Z','#a5825f',.7,3,.5,.3,'#7a5a44')
    for i,a in enumerate((-2.9,-2.45,-2.0,-1.4,-.85,-.4,.05,2.75)):
        L=190+20*math.sin(i*2); x1,y1=138+math.cos(a)*L,468+math.sin(a)*L*.72+46; mx,my=138+math.cos(a)*L*.55,468+math.sin(a)*L*.72*.75-28; w.wash(f'M138 470 Q{mx} {my-14} {x1} {y1} Q{mx-6} {my+34} 138 470Z',('#4f8a4a','#2f6f55','#6f9f4a')[i%3],.76,5,.5,.3,'#1f5a4a')
    # scooter
    w.wash('M246 984 C246 946 270 940 300 944 L330 944 C344 920 336 890 326 862 L340 856 C356 890 372 930 372 960 C384 966 394 984 392 1000 L352 1000 L256 1000Z','#3f8fa0',.9,2.2,.6,.4,'#1f5f78'); w.wash('M240 940 C260 928 300 930 316 940 L306 952 L248 952Z','#3a2f2a',.9,2,.5,.2); w.wash(lambda c:(c.O(272,1004,23,'#ffffff'),c.O(376,1004,23,'#ffffff')),'#2a2a30',.95,1.6,.6,.2); w.wash(lambda c:(c.O(272,1004,9,'#ffffff'),c.O(376,1004,9,'#ffffff')),'#b9b2a4',.5,1.6,.3,.2); w.wash('M312 860 L352 846 L354 854 L314 868Z','#2a2a30',.9,1.4,.4,.1)
    im=w.im
    if P:
        c=Cv(); p='#4a4038'; J=lambda q=2.4:r.uniform(-q,q)
        def ln(a,b,u,v): c.curve([(a+J(),b+J()),((a+u)/2+J(),(b+v)/2+J()),(u+J(),v+J())],None,p,1.7,.62)
        for a,b,u,v in((206,418,208,902),(742,416,744,900),(172,430,262,298),(262,300,694,298),(694,298,784,430),(168,430,790,428),(424,900,424,596),(526,600,526,900),(596,520,690,518),(258,520,350,520),(258,682,352,680),(594,682,690,680)): ln(a,b,u,v); ln(a,b,u,v)
        c.P('M424 598 C424 546 526 546 526 598',None,p,1.7,.6)
        for i in range(26): a,b=r.uniform(626,800),r.uniform(290,700); c.curve([(a,b),(a+J(10),b+8+J(6)),(a+J(16),b+14+J(8))],None,p,1.4,.5)
        im=im*(1-c.arr()[1][...,None]*.9)+c.arr()[0]*.9; sp=Cv()
        for _ in range(70): a,b,q=r.uniform(0,900),r.uniform(0,1100),abs(r.gauss(0,2.1))+.6; sp.O(a,b,q,r.choice(('#e0418c','#2f8fa8','#f2c14e')),a=.55)
        a=sp.arr(); im=im*(1-a[1][...,None]+a[0]); e=np.minimum(np.minimum(XY()[0],900-XY()[0]),np.minimum(XY()[1],1125-XY()[1])); mk=sst(40,46,e+34*(noise(9,5,77)-.5)); im=im*mk[...,None]+flat('#f6f1e4')*(1-mk[...,None]); l=light(blur(s_:=noise(260,2,5),.8)*2.6,225,50,1.); im=im*(1+(l-math.sin(math.radians(50)))[...,None]*.085)
    return np.clip(im,0,1)
M=dict(ukiyoe=ukiyoe,inkwash=inkwash,watercolour=watercolour)
if __name__=='__main__': cli(M)
