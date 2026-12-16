from poster1 import *
def closed(p,n=14): p=[np.array(q,float) for q in p]; m=len(p); o=[]; \
    [o.append(.5*((2*p[i])+(p[(i+1)%m]-p[i-1])*t+(2*p[i-1]-5*p[i]+4*p[(i+1)%m]-p[(i+2)%m])*t*t+(3*p[i]-p[i-1]-3*p[(i+1)%m]+p[(i+2)%m])*t**3)) for i in range(m) for t in np.linspace(0,1,n,endpoint=False)]; return np.array(o)
def madhubani(K):
    P=K>.5; k='#1a1512'; rd,ye,bl,gn,pk,or_='#c22f22','#e8a91c','#24539c','#3f8a46','#d8457a','#e0701f'; c=Cv(bg='#efe2c0'); r=random.Random(3)
    def rs(q,st):
        q=np.vstack([q,q[:1]]); d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); t=np.arange(0,d[-1],st); return np.stack([np.interp(t,d,q[:,0]),np.interp(t,d,q[:,1])],1)
    def dbl(q,w=8,f=None,st=4.6,cl=True):
        """the Mithila line: two lines, and the gap between them stitched shut"""
        if not cl: pass
        a=rs(q,st) if cl else q; d=np.roll(a,-1,0)-np.roll(a,1,0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; n=np.stack([-d[:,1],d[:,0]],1); s=1 if np.sum(a[:,0]*np.roll(a[:,1],-1)-np.roll(a[:,0],-1)*a[:,1])>0 else -1; b=a+n*s*w
        if f: c.poly(a,f)
        if P: c.poly(a,None,k,2.3); c.poly(b,None,k,1.7); [c.L(*a[i],*b[i],k,1.15) for i in range(len(a))]
        else: c.poly(a,None,k,2.4)
        return b
    def petal(x,y,a,l,w,f,st=4.4,dw=6): q=closed([(0,0),(w*.62,-l*.34),(w*.5,-l*.72),(0,-l),(-w*.5,-l*.72),(-w*.62,-l*.34)],8); R=np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]]); q=q@R+[x,y]; b=dbl(q,dw,f,st); (c.curve([(x,y),(x+math.sin(a)*l*.5,y-math.cos(a)*l*.5),(x+math.sin(a)*l*.8,y-math.cos(a)*l*.8)],None,k,1.5) if P else None)
    occ=np.zeros((H,W),np.uint8)
    def mark(q): cv2.fillPoly(occ,[np.int32(q)],255)
    # border: three bands, as on a wall
    c.B(14,14,872,1097,rd,k,3)
    if P:
        for i in range(36):
            for yy,s in((14,1),(1111,-1)): x0=14+i*24.22; c.poly([(x0,yy),(x0+24.2,yy),(x0+12.1,yy+s*24)],ye,k,1.6); c.O(x0+12.1,yy+s*9,3.2,k)
        for i in range(45):
            for xx,s in((14,1),(886,-1)): y0=14+i*24.38; c.poly([(xx,y0),(xx,y0+24.3),(xx+s*24,y0+12.1)],ye,k,1.6); c.O(xx+s*9,y0+12.1,3.2,k)
    c.B(42,42,816,1041,'#efe2c0',k,3); 
    if P:
        c.B(52,52,796,1021,None,k,1.6); 
        for i in range(17):
            for yy in(75,1050): flo=(i+.5)*46.4+52; [c.O(flo+math.cos(a)*10,yy+math.sin(a)*10,6.4,(pk,bl)[i%2],k,1.4) for a in np.arange(0,6.28,1.047)]; c.O(flo,yy,5,ye,k,1.4); (c.P(f'M{flo+23} {yy-12} Q{flo+31} {yy} {flo+23} {yy+12} Q{flo+15} {yy} {flo+23} {yy-12}Z',gn,k,1.4) if i<16 else None)
        for i in range(20):
            for xx in(75,825): flo=(i+.5)*46.5+98; [c.O(xx+math.cos(a)*10,flo+math.sin(a)*10,6.4,(bl,pk)[i%2],k,1.4) for a in np.arange(0,6.28,1.047)]; c.O(xx,flo,5,ye,k,1.4); (c.P(f'M{xx-12} {flo+23} Q{xx} {flo+31} {xx+12} {flo+23} Q{xx} {flo+15} {xx-12} {flo+23}Z',gn,k,1.4) if i<19 else None)
        c.B(98,98,704,929,None,k,2.6); c.B(104,104,692,917,None,k,1.4)
    occ[:104]=255; occ[1021:]=255; occ[:,:104]=255; occ[:,796:]=255
    cx,cy=450,562
    # two fish chasing each other round a lotus
    def fish(rot,cols):
        ca,sa=math.cos(rot),math.sin(rot); T=lambda p:[(cx+x*ca-y*sa,cy+x*sa+y*ca) for x,y in p]; A=lambda a,R_:(math.cos(a)*R_,math.sin(a)*R_*1.18)
        top=[A(a,q) for a,q in((-2.72,262),(-2.35,316),(-1.9,344),(-1.4,346),(-.9,330),(-.45,296),(-.12,262))]; bot=[A(a,q) for a,q in((-.10,236),(-.5,206),(-1.0,172),(-1.5,160),(-2.0,166),(-2.45,186),(-2.75,212))]
        body=closed(T(top+bot),12); mark(body)
        # tail and fins first
        for (a,R0,R1,w,f) in((.02,246,346,.20,cols[1]),(.06,246,190,.22,cols[1])):
            q=closed(T([A(-.10,250),A(a+.16,(250+R1)/2),A(a+.42,R1+16),A(a+.50,R1-18),A(a+.34,(R1+250)/2-6),A(.02,246)]),8); mark(q); b=dbl(q,7,f)
        for (a0,a1,R0,R1) in((-2.05,-1.15,338,404),(-1.7,-1.2,170,118)):
            q=closed(T([A(a0,R0),A(a0*.7+a1*.3,(R0+R1)/2+(10 if R1>R0 else -10)),A(a0*.35+a1*.65,R1),A(a1,(R0+R1)/2),A(a1+.06,R0)]),8); mark(q); dbl(q,6,cols[1]); 
            if P: [c.L(*T([A(a0+(a1-a0)*t,R0+ (6 if R1>R0 else -6))])[0],*T([A(a0*.6+a1*.4+(a1-a0)*t*.5,(R0*.35+R1*.65))])[0],k,1.5) for t in np.linspace(.12,.9,9)]
        b=dbl(body,9,cols[0]); c.c.save(); c.poly(b,clip=True)
        if P:
            for j in range(16):
                for i in range(44):
                    a=-.2-i*.056-(j%2)*.028; R_=150+j*13.5; x,y=T([A(a,R_)])[0]
                    if a<-2.18: continue
                    c.O(x,y,9.6,(cols[2],cols[3],cols[0])[(i+j)%3],k,1.5); c.O(x,y,3.2,cols[1],k,1)
        c.c.restore()
        hd=closed(T([A(-2.16,346),A(-2.16,250),A(-2.16,166),A(-2.5,186),A(-2.80,232),A(-2.74,270),A(-2.45,312)]),8); dbl(hd,7,cols[4]); ex,ey=T([A(-2.42,256)])[0]; [c.O(ex,ey,q,f,k,2) for q,f in(((34,'#f7efd8'),(24,cols[2]),(15,'#f7efd8'),(8,k)) if P else ((30,'#f7efd8'),(8,k)))]
        if P: [c.O(*T([A(-2.42+math.cos(t)*.155,256+math.sin(t)*42)])[0],3,k) for t in np.arange(0,6.28,.36)]
        c.curve(T([A(-2.80,232),A(-2.66,222),A(-2.56,226)]),None,k,3)
    fish(0,(rd,ye,or_,'#f2d48a',ye)); fish(math.pi,(bl,pk,'#7fb0d8',gn,ye))
    q=np.array([(cx+math.cos(a)*96,cy+math.sin(a)*96) for a in np.linspace(0,6.28,80)]); mark(q)
    for n_,l,w,f in((12,108,46,pk),(8,74,40,rd)): [petal(cx,cy,i/n_*2*math.pi,l,w,f) for i in range(n_)]
    c.O(cx,cy,25,ye,k,2.4); [c.O(cx+math.cos(a)*15,cy+math.sin(a)*15,3,k) for a in np.arange(0,6.28,.63)]
    # corners: a lotus in each
    for X,Y,a0 in((118,118,math.pi*.75),(782,118,-math.pi*.75),(118,1007,math.pi*.25),(782,1007,-math.pi*.25)):
        [petal(X,Y,a0+i*.36,124-abs(i)*8,44,(rd,pk,or_)[abs(i)%3]) for i in(-3,3,-2,2,-1,1,0)]; c.O(X,Y,20,ye,k,2); cv2.circle(occ,(int(X),int(Y)),136,255,-1)
    if P:  # nothing may stay empty
        d=cv2.distanceTransform((occ==0).astype(np.uint8),cv2.DIST_L2,5); tries=0
        while tries<9000:
            tries+=1; X,Y=r.randrange(108,792),r.randrange(108,1018); q=d[Y,X]
            if q<7: continue
            s=min(q-3,r.choice((24,20,15,11,8))); t=r.random()
            if s>11 and t<.5: n_=6; [c.O(X+math.cos(a)*s*.60,Y+math.sin(a)*s*.60,s*.36,(pk,or_,bl,rd)[tries%4],k,1.4) for a in np.arange(0,6.28,6.2832/n_)]; c.O(X,Y,s*.30,ye,k,1.3)
            elif s>8: a=r.uniform(0,6.28); c.push(X,Y,a,s/22); c.P('M0 -20 C14 -8 14 8 0 20 C-14 8 -14 -8 0 -20Z',gn if t<.85 else ye,k,1.6*22/s); c.L(0,-16,0,16,k,1.2*22/s); [c.L(0,-8+j*7,7,-13+j*7,k,1*22/s) for j in range(3)]; [c.L(0,-8+j*7,-7,-13+j*7,k,1*22/s) for j in range(3)]; c.pop()
            else: c.O(X,Y,min(3.4,s*.5),k if t<.5 else rd)
            cv2.circle(occ,(X,Y),int(s+1.5),255,-1)
            if tries%12==0: d=cv2.distanceTransform((occ==0).astype(np.uint8),cv2.DIST_L2,5)
            else: yy,xx=np.ogrid[max(0,Y-60):Y+60,max(0,X-60):X+60]; d[max(0,Y-60):Y+60,max(0,X-60):X+60]=np.minimum(d[max(0,Y-60):Y+60,max(0,X-60):X+60],np.hypot(yy-Y,xx-X)-s-1.5)
    im=c.rgb(); n=noise(7,5,5); f=noise(200,2,6,ax=.2,ay=1.2); return np.clip(im*(.93+.10*n+.07*(f-.5))[...,None]*np.array([1.,.985,.94],np.float32),0,1)
def warli(K):
    P=K>.5; x,y=XY(); n=noise(5,6,3); f=noise(90,4,4); im=lin(hx('#7a3420'),hx('#9c4a2c'),n[...,None]*1.1)*(.86+.28*f)[...,None]; cr=np.clip(1-np.abs(noise(6,5,8)-.5)*70,0,1)*(noise(3,3,9)>.5); im=im*(1-.28*cr)[...,None]; st=(noise(260,2,10)>.70)[...,None]; im=lin(im,im*1.22,st*.8); st=Cv(); r=random.Random(4)
    [st.curve([(a,b),(a+r.uniform(-14,14),b+r.uniform(-6,6)),(a+r.uniform(-30,30),b+r.uniform(-12,12))],None,'#c98a5a',1.4,.5) for a,b in((r.uniform(0,900),r.uniform(0,1125)) for _ in range(260))]; im=over(im,st)
    c=Cv(); w='#f7efe2'; J=lambda q=1.2:r.uniform(-q,q)
    def ln(a,b,u,v,t=3.4): c.curve([(a+J(),b+J()),((a+u)/2+J(),(b+v)/2+J()),(u+J(),v+J())],None,w,t*r.uniform(.85,1.12))
    def man(X,Y,s,rot,ph,link=True,woman=False,arms=None):
        c.push(X,Y,rot,s); c.poly([(-13+J(),-58+J()),(13+J(),-58+J()),(J(),-30+J())],w); c.poly([(-11+J(),-4+J()),(11+J(),-4+J()),(J(),-31+J())],w); c.O(J(),-70,6.4,w); c.L(0,-64,0,-56,w,3)
        if woman: c.O(8,-76,4,w)
        k=8*math.sin(ph); c.curve([(-6,-4),(-12-k,12),(-8-k*1.4,30)],None,w,3.4); c.curve([(6,-4),(12-k*.6,12),(12-k*1.2,30)],None,w,3.4); c.L(-8-k*1.4,30,-1-k*1.4,31,w,3.2); c.L(12-k*1.2,30,19-k*1.2,31,w,3.2)
        if link: c.curve([(-13,-57),(-24,-46),(-33,-52)],None,w,3.1); c.curve([(13,-57),(24,-46),(33,-52)],None,w,3.1)
        elif arms: [c.curve(a,None,w,3.1) for a in arms]
        c.pop()
    cx,cy=450,606
    if P:
        th=.5; i=0; R0=lambda t:112+16.2*t
        while True:   # the spiral, one dancer per arm's length
            R_=R0(th); X,Y=cx+math.cos(th)*R_,cy+math.sin(th)*R_*1.0
            if R_>372: break
            man(X,Y,.80,th+math.pi/2,i*1.1,woman=i%2==0); th+=52/R_; i+=1
    else: [man(120+i*60,300+j*110,.80,0,i*1.1+j,woman=i%2==0) for j in range(7) for i in range(12)]
    if P:
        man(cx,cy+44,1.02,0,.4,False,arms=[[(-12,-57),(-26,-44),(-20,-30)],[(12,-57),(24,-52),(20,-36)]]); c.curve([(cx+4,cy-24),(cx+26,cy-12),(cx+42,cy+16),(cx+52,cy+44)],None,w,5.4); c.O(cx+58,cy+52,11,w,ry=14,rot=-.5); c.O(cx+24,cy-12,8,w)
        # sun, hills, huts, trees, birds
        for R_ in(40,32): c.O(760,118,R_,None,w,2.8)
        [ln(760+math.cos(a)*47,118+math.sin(a)*47,760+math.cos(a)*64,118+math.sin(a)*64,2.8) for a in np.arange(0,6.28,.262)]; [ln(760-28+i*8,118-20,760-28+i*8+2,118+20,1.8) for i in range(8)]
        p=[(0,196),(90,108),(150,160),(250,72),(340,158),(410,120),(500,186),(590,140),(664,190)]; [ln(*p[i],*p[i+1],3.4) for i in range(8)]
        for i in range(8):
            a,b=p[i],p[i+1]; m=int(math.hypot(b[0]-a[0],b[1]-a[1])/11); 
            for j in range(m): t=(j+.5)/m; X,Y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; ln(X,Y+5,X+(5 if b[1]<a[1] else -5),Y+18,2)
        def hut(X,Y,s):
            c.push(X,Y,0,s); [c.L(q,0,q,-56,w,3) for q in(-54,54)]; c.L(-54,0,54,0,w,3); c.L(-54,-56,54,-56,w,3); c.P('M-70 -52 L0 -112 L70 -52Z',None,w,3); [c.L(-62+i*8.2,-54-(i*7 if i<8 else (15-i)*7),-58+i*8.2,-54,w,2) for i in range(1,15)]; [c.L(-54+i*7.2,-2,-54+i*7.2,-54,w,1.6) for i in range(1,15) if not 5<i<10]; c.B(-13,-40,26,40,None,w,2.6); c.pop()
        hut(112,1072,1.18); hut(786,1068,1.0)
        def tree(X,Y,s,n_,sd):
            q=random.Random(sd); c.curve([(X,Y),(X+4*s,Y-70*s),(X-3*s,Y-150*s)],None,w,5.4*s)
            for i in range(n_):
                t=.25+.75*i/n_; sd_=1 if i%2 else -1; bx,by=X+3*s*math.sin(t*3),Y-150*s*t; l=(74-44*t)*s; a=-math.pi/2+sd_*(1.05-.35*t); ex,ey=bx+math.cos(a)*l,by+math.sin(a)*l; c.curve([(bx,by),((bx+ex)/2,(by+ey)/2+5*s),(ex,ey)],None,w,2.8*s); m=int(l/7)
                for j in range(1,m+1): u=j/m; qx,qy=bx+(ex-bx)*u,by+(ey-by)*u+5*s*math.sin(u*3.14); [c.L(qx,qy,qx+math.cos(a+v)*11*s,qy+math.sin(a+v)*11*s,w,1.9*s) for v in(-.8,.8)]
        tree(304,1084,1.0,13,1); tree(622,1082,1.12,14,2); tree(44,900,.62,11,3); tree(866,880,.62,11,4)
        for X,Y,s in((462,1070,1.),(500,1084,.8),(420,1086,.8)): c.push(X,Y,0,s); c.poly([(-16,-12),(10,-12),(-2,2)],w); c.L(8,-12,14,-24,w,3); c.O(15,-26,4,w); c.L(19,-26,25,-24,w,2); c.P('M-16 -12 q-10 -10 -8 -20',None,w,2.6); [c.L(q,0,q,10,w,2) for q in(-5,0)]; c.pop()
        for X,Y in((380,58),(424,80),(560,64),(600,44),(520,96)): c.P(f'M{X-14} {Y-5} Q{X-6} {Y-9} {X} {Y} Q{X+6} {Y-9} {X+14} {Y-5}',None,w,2.8)
        man(214,1080,.82,0,.9,False,True,arms=[[(-12,-57),(-18,-76),(-8,-88)],[(12,-57),(18,-76),(8,-88)]]); c.poly([(206,994),(224,994),(220,1008),(210,1008)],w); man(560,1088,.78,0,2.1,False,arms=[[(-12,-57),(-28,-50),(-40,-58)],[(12,-57),(24,-44),(14,-32)]])
    a=c.arr()[1]; a=warp(a,(noise(60,3,21)-.5)*5,(noise(60,3,22)-.5)*5,cv2.BORDER_CONSTANT); a=np.clip((a-.22*(noise(170,3,23)>.60))*1.1,0,1)*(.84+.2*noise(40,4,24)); im=im*(1-.35*np.roll(blur(a,2),(2,2),(0,1)))[...,None]; im=tint(im,a,w); return vig(np.clip(im,0,1),.25)
def levels(m,st,d0=0):
    """contours of a shape at every depth: the rows a Gond painter fills"""
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); o=[]
    for j,lv in enumerate(np.arange(d0+st*.6,d.max(),st)):
        cs,_=cv2.findContours((d>lv).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
        for q in cs:
            if len(q)>14: o.append((j,q[:,0,:].astype(np.float32)))
    return o
def gond(K):
    P=K>.5; bg='#f4e8cc'; k='#1b1714'; te,or_,rd,ye,gn,pu,bl='#1f8a8a','#e8702a','#c4302b','#f0b429','#4f9a3f','#7a3f8f','#2a5fa8'; c=Cv(bg=bg); r=random.Random(6); X=Cv(); L_=Cv()
    def fill(d,f,pat,poly=False,st=9.5,k2='#f7ecd0',out=True):
        q=Cv(); (q.poly(d,'#ffffff') if poly else q.P(d,'#ffffff')); m=q.arr()[1]; (c.poly(d,f) if poly else c.P(d,f)); 
        if P:
            for j,p in levels(m,st):
                n=len(p); i=0
                if pat=='dash':
                    while i<n-9: a,b=p[i],p[min(i+9,n-1)]; c.L(*a,*b,k2 if j%2==0 else k,2.5); i+=14
                elif pat=='dot':
                    while i<n: c.O(*p[i],2.6 if j%2 else 3.3,k2 if j%2==0 else k); i+=10
                elif pat=='comb':
                    while i<n-3: a=p[i]; t=p[(i+3)%n]-p[i-3]; t=t/(np.linalg.norm(t)+1e-6); c.L(a[0],a[1],a[0]-t[1]*6+t[0]*3,a[1]+t[0]*6+t[1]*3,k2 if j%2==0 else k,1.8); i+=6
                elif pat=='scale':
                    while i<n-3: t=p[(i+3)%n]-p[i-3]; a=math.atan2(t[1],t[0]); c.O(p[i][0],p[i][1],5.2,None,k2 if j%2==0 else k,1.8,a0=a,a1=a+math.pi); i+=11
        if out: (c.poly(d,None,k,4) if poly else c.P(d,None,k,4))
    c.B(22,22,856,1081,None,k,4); 
    if P: [c.poly([(22+i*17.1,22),(22+i*17.1+17.1,22),(22+i*17.1+8.5,40)],(rd,te,ye)[i%3],k,1) for i in range(50)]; [c.poly([(22+i*17.1,1103),(22+i*17.1+17.1,1103),(22+i*17.1+8.5,1085)],(rd,te,ye)[i%3],k,1) for i in range(50)]
    # ground
    fill('M26 1010 C160 972 300 1000 430 984 C600 964 740 1000 874 974 L874 1082 L26 1082Z',gn,'comb',st=12)
    # antlers that forgot to stop: they became a tree
    LV=[]
    def branch(x0,y0,a,l,w,d,s):
        if d==0: LV.append((x0,y0,a)); return
        x1,y1=x0+math.cos(a)*l,y0+math.sin(a)*l; mx,my=(x0+x1)/2+math.cos(a+1.57)*l*.12*s,(y0+y1)/2+math.sin(a+1.57)*l*.12*s; q=bz([(x0,y0),(mx,my),(x1,y1)],10); dd=np.gradient(q,axis=0); dd/=np.linalg.norm(dd,axis=1)[:,None]+1e-9; n=np.stack([-dd[:,1],dd[:,0]],1); ww=np.linspace(w,w*.70,len(q))[:,None]/2; c.poly(np.vstack([q+n*ww,(q-n*ww)[::-1]]),or_,k,2.6)
        if P: [c.L(*(q[i]-n[i]*ww[i]*.62),*(q[i]+n[i]*ww[i]*.62),'#f7ecd0',1.9) for i in range(1,len(q)-1,2)]
        if d>=2: LV.append(((x0+x1)/2,(y0+y1)/2,a+1.2*s))
        br=(.50,-.42) if d>1 else (.34,-.34)
        for e in br: branch(x1,y1,a+e*r.uniform(.8,1.15)+(.0 if d>3 else 0),l*r.uniform(.74,.86),w*.70,d-1,-s if e<0 else s)
    branch(318,470,-2.02,118,26,5,1); branch(368,462,-1.02,120,26,5,-1)
    for i,(a,b,t) in enumerate(LV):
        if not(50<a<850 and 56<b<700): continue
        t+=r.uniform(-.5,.5); l=r.uniform(34,46); f=(gn,te,ye,gn,rd)[i%5]; q=closed([(0,0),(l*.35,-l*.26),(l*.75,-l*.20),(l,0),(l*.75,l*.20),(l*.35,l*.26)],6); R=np.array([[math.cos(t),math.sin(t)],[-math.sin(t),math.cos(t)]]); q=q@R+[a,b]; c.poly(q,f,k,2.6)
        if P: c.L(a,b,a+math.cos(t)*l*.86,b+math.sin(t)*l*.86,'#f7ecd0',1.8); [c.L(a+math.cos(t)*l*u,b+math.sin(t)*l*u,a+math.cos(t)*l*(u+.12)+math.cos(t+s*1.57)*l*.15,b+math.sin(t)*l*(u+.12)+math.sin(t+s*1.57)*l*.15,'#f7ecd0',1.5) for u in(.22,.40,.58) for s in(-1,1)]
    # the deer
    for x0,f in((286,'#a5482a'),(650,'#a5482a')): fill(f'M{x0} 800 C{x0-6} 880 {x0+4} 940 {x0-4} 1006 L{x0+24} 1008 C{x0+30} 940 {x0+34} 880 {x0+48} 800Z',f,'dash',st=8)
    fill('M302 690 C360 640 470 640 560 648 C660 640 716 690 712 770 C708 830 660 850 600 836 C520 850 430 862 360 846 C300 830 274 760 302 690Z',rd,'dash',st=10.5)
    for x0 in(346,586): fill(f'M{x0} 820 C{x0-2} 890 {x0+10} 950 {x0+2} 1020 L{x0+30} 1022 C{x0+38} 950 {x0+42} 890 {x0+56} 816Z',or_,'comb',st=9)
    fill('M700 700 C732 680 752 700 744 736 C738 764 720 770 704 756Z',ye,'dash',st=7)
    fill('M302 710 C276 650 282 580 306 530 C330 500 372 506 384 540 C396 600 420 640 440 680 C420 760 330 780 302 710Z',or_,'scale',st=11)
    fill('M262 556 C230 566 206 560 200 542 C204 520 250 506 284 480 C312 458 366 452 388 478 C404 506 392 546 364 560 C330 572 296 560 262 556Z',rd,'dot',st=10)
    for s,d in((1,'M380 478 C410 452 446 448 464 462 C452 492 414 504 386 498Z'),(0,'M300 470 C290 440 296 414 314 404 C330 420 334 450 326 470Z')): fill(d,ye,'comb',st=8)
    c.O(318,508,17,'#f7ecd0',k,3.4); c.O(314,508,7.5,k); c.O(210,540,6,k); c.P('M204 552 C220 560 236 556 250 548',None,k,3)
    # birds in the branches, one being carried without knowing
    def bird(X,Y,s,fl,f,f2,pt):
        c.push(0,0); T=lambda d:re.sub(r'(-?\d+\.?\d*) (-?\d+\.?\d*)',lambda m:f'{X+fl*s*float(m[1]):.1f} {Y+s*float(m[2]):.1f}',d); fill(T('M-44 4 C-40 -24 -10 -34 16 -26 C24 -46 52 -46 56 -24 C58 -8 44 4 34 12 C14 30 -24 30 -44 4Z'),f,pt,st=8); fill(T('M-40 2 C-64 4 -84 18 -96 34 C-70 36 -44 28 -30 14Z'),f2,'dash',st=7); fill(T('M-18 -10 C-4 -18 14 -10 14 4 C0 16 -18 12 -28 6Z'),f2,'comb',st=7); c.P(T('M56 -26 L78 -20 L56 -14Z'),ye,k,2.4); c.O(X+fl*s*40,Y-s*24,5.4,'#f7ecd0',k,2.2); c.O(X+fl*s*41,Y-s*24,2.2,k); [c.L(X+fl*s*q,Y+s*22,X+fl*s*q,Y+s*38,k,3) for q in(-4,10)]; c.pop()
    bird(560,610,1.08,-1,bl,te,'scale'); bird(176,214,.86,1,te,pu,'dot'); bird(706,250,.92,-1,pu,bl,'scale'); bird(440,150,.72,1,bl,or_,'dash')
    for X,Y,s in((800,960,1.),(120,960,.9),(496,960,.7)):   # grass that is paying attention
        for a in np.linspace(-2.5,-.64,7): q=bz([(X,Y+36),(X+math.cos(a)*30*s,Y+10+math.sin(a)*30*s),(X+math.cos(a)*66*s,Y+20+math.sin(a)*62*s)],8); c.curve([tuple(v) for v in q[::3]]+[tuple(q[-1])],None,k,6.4); c.curve([tuple(v) for v in q[::3]]+[tuple(q[-1])],None,te,3.6); c.O(*q[-1],6,(ye,rd,pu)[int(X)%3],k,2)
    im=c.rgb(); n=noise(180,2,5); return np.clip(im*(.96+.07*n)[...,None]*np.array([1.,.99,.95],np.float32),0,1)
M=dict(madhubani=madhubani,warli=warli,gond=gond)
if __name__=='__main__': cli(M)
