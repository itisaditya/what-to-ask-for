from poster1 import *
def linocut(K):
    P=K>.5; pa='#efe6d0'; ik='#15171c'; ye='#f0a51e'; x,y=XY(); r=random.Random(5); mx,my,mr=486,372,268
    # block 1: the moon, in one flat colour, slightly off
    A=Cv(); A.O(mx+(7 if P else 0),my-(6 if P else 0),mr,'#ffffff'); moon=A.arr()[1]
    # block 2: everything that was NOT cut away prints black
    B=Cv(); B.B(26,26,848,1073,'#ffffff'); C=B; cut=lambda f:(C.c.set_operator(cairo.OPERATOR_DEST_OUT),f(),C.c.set_operator(cairo.OPERATOR_OVER))
    def gouge(x0,y0,a,l,w):
        j=lambda q:r.uniform(-q,q); c=C; c.push(x0,y0,a+j(.05)); c.P(f'M0 {j(.6)} C{l*.18} {-w*.62+j(.8)} {l*.5} {-w*.56+j(1)} {l} {j(1)} C{l*.55} {w*.56+j(1)} {l*.2} {w*.60+j(.8)} 0 {j(.6)}Z','#ffffff'); c.pop()
    sil='M300 1010 C250 930 226 800 244 660 C252 560 262 500 290 430 C276 392 268 348 276 300 C300 322 330 336 356 338 C396 326 452 326 492 338 C518 336 548 322 572 300 C580 348 572 392 558 430 C586 500 596 560 604 660 C622 800 598 930 548 1010Z'
    S_=Cv(); S_.P(sil,'#ffffff'); S_.P('M-20 1010 C120 980 260 1010 420 996 C600 980 760 1004 920 972 L920 1066 C760 1084 600 1060 420 1076 C260 1088 120 1062 -20 1088Z','#ffffff'); [S_.P(d,'#ffffff') for d in('M700 992 C716 900 776 860 850 846 C846 920 800 980 716 1004Z','M120 1000 C90 920 60 880 26 866 L26 960 C60 980 90 1000 120 1010Z')]; sl=S_.arr()[1]; sd=cv2.dilate((sl>.5).astype(np.uint8),np.ones((9,9),np.uint8))
    free=lambda a,b:0<=int(a)<W and 0<=int(b)<H and sd[int(b),int(a)]==0
    def bg():
        C.O(mx,my,mr-4,'#ffffff')
        if P:   # sky cleared with long radiating cuts; what the gouge missed stays as chatter
            for R_ in np.arange(mr+16,980,27):
                n=int(R_*.235)
                for i in range(n):
                    a=i/n*2*math.pi+R_*.013+r.uniform(-.012,.012); px,py=mx+math.cos(a)*R_,my+math.sin(a)*R_; l=r.uniform(20,40); e=(px+math.cos(a)*l,py+math.sin(a)*l)
                    if free(px,py) and free(*e) and 34<px<866 and 34<py<1060: gouge(px,py,a,l,r.uniform(5.2,9.4)*(1-.28*min(1,(R_-mr)/560)))
    cut(bg); C.P(sil,'#ffffff')
    for d in('M-20 1010 C120 980 260 1010 420 996 C600 980 760 1004 920 972 L920 1066 C760 1084 600 1060 420 1076 C260 1088 120 1062 -20 1088Z','M700 992 C716 900 776 860 850 846 C846 920 800 980 716 1004Z','M120 1000 C90 920 60 880 26 866 L26 960 C60 980 90 1000 120 1010Z'): C.c.save(); C.B(26,26,848,1073,clip=True); C.P(d,'#ffffff'); C.c.restore()
    def ring():   # a thin light line so black sits on black
        C.P(sil,None,'#ffffff',6)
        C.P('M-20 1010 C120 980 260 1010 420 996 C600 980 760 1004 920 972',None,'#ffffff',6)
    cut(ring)
    def owl():
        c=C
        for s in(-1,1):
            ex,ey=424+s*66,434; c.O(ex,ey,47,'#ffffff')
            if P:
                for i in range(26):
                    a=i/26*2*math.pi; q=1.0 if not(abs(a-(math.pi if s==1 else 0))<.6 or (s==-1 and a>5.7)) else .45; gouge(ex+math.cos(a)*54,ey+math.sin(a)*54,a,30*q+r.uniform(-4,6),7.5)
            c.P(f'M{424+s*20} 372 C{424+s*62} 338 {424+s*112} 330 {424+s*146} 306 C{424+s*128} 356 {424+s*84} 374 {424+s*24} 384Z','#ffffff')
        c.P('M424 446 C436 462 438 486 424 506 C410 486 412 462 424 446Z','#ffffff')
        if not P: return
        # breast: rows of short U cuts, getting longer as they go down
        for j in range(17):
            yy=560+j*25; hw=(70+j*6.0) if j<11 else (136-(j-11)*9); n=int(hw/11)
            for i in range(-n,n+1): 
                px=424+(i+(.5 if j%2 else 0))*21; 
                if abs(px-424)<hw: gouge(px,yy,math.pi/2+(px-424)*.0016,15+j*.55,8.4-abs(px-424)*.018)
        for s in(-1,1):   # wings: long feathers, each with its own spine left uncut
            for j in range(9):
                for i in range(4-(j>6)):
                    px=424+s*(142+i*11-(j*2.2 if j>5 else 0)); py=560+j*47+i*15
                    if py<985: gouge(px,py,math.pi/2+s*.10,40,6.5); gouge(px+s*7,py+8,math.pi/2+s*.10,30,4.2)
        for i in range(11): gouge(424+(i-5)*15,352+abs(i-5)*3.4,-math.pi/2+(i-5)*.05+math.pi,20,5)
        for i in range(9): gouge(424+(i-4)*9,520+abs(i-4)*-5,math.pi/2+(i-4)*.14,26,6)
    cut(owl)
    for s in(-1,1): ex=424+s*66; C.O(ex,434,30,'#ffffff')
    def eye():
        for s in(-1,1): ex=424+s*66; C.O(ex,434,20 if 0 else 23,None,'#ffffff',5); C.O(ex-8,425,6.5,'#ffffff')
        C.P('M336 1000 C332 982 346 972 356 984 C362 970 376 974 376 988 C386 976 398 986 394 1002 M456 1000 C452 982 466 972 476 984 C482 970 496 974 496 988 C506 976 518 986 514 1002',None,'#ffffff',6)
        if P:
            for i in range(95):
                px=r.uniform(30,850); py=1010+r.uniform(0,52); 
                gouge(px,py,r.uniform(-.06,.04),r.uniform(26,74),r.uniform(3.5,6.5))
            for d in range(7): gouge(716+d*19,988-d*21,-.35-d*.06,26+d*2,5); gouge(714+d*18,982-d*21,-1.25,24,5)
            for d in range(5): gouge(112-d*15,990-d*20,math.pi+.3,22,5); gouge(114-d*16,984-d*20,-1.7,22,5)
        for d in('M702 996 C740 930 790 884 848 848','M122 1004 C96 940 66 900 26 872'): C.P(d,None,'#ffffff',4)
    cut(eye); blk=C.arr()[1]
    if P: T=Cv(); T.text('WHO',424,0,'anton',10,'#ffffff') if 0 else None
    im=flat(pa)*(.96+.07*noise(260,2,3))[...,None]
    if P:
        n=noise(330,1,11); s=noise(11,5,12); yk=moon*(1-np.clip((n-.66)*5,0,1)*.8)*(.88+.2*s); im=im*(1-yk[...,None]+yk[...,None]*hx(ye)); b=np.clip((blur(blk,1.0)+(noise(140,3,13)-.5)*.16-.5)*5+.5,0,1); n2_=noise(330,1,14); b=b*(1-np.clip((n2_-.70)*8,0,1)*.75*(.5+s))*(.93+.08*s); im=im*(1-b[...,None])+hx(ik)*b[...,None]; l=light(blur(b,1.6)*2.2,225,50,1.); im=im*(1+(l-math.sin(math.radians(50)))[...,None]*.10)
        c=Cv(); c.text('7/40',64,1112,'homemade-apple',22,'#4a4640',.85,0,'l'); c.text('who?',420,1112,'homemade-apple',22,'#4a4640',.85,0,'m'); im=over(im,c)
    else: im=tint(im,moon,ye); im=im*(1-blk[...,None])+hx(ik)*blk[...,None]
    return np.clip(im,0,1)
GOAT='''
    float goat(vec3 p,out float m){m=1.;vec3 q=p;float d=length((q-vec3(0,.18,.10))*vec3(1.08,1.,.92))-.50;d=smin(d,caps(q,vec3(0,.06,-.16),vec3(0,-.40,-.60),.235),.22);d=smin(d,length((q-vec3(0,-.44,-.66))*vec3(1.,1.12,1.))-.225,.12);vec3 a=vec3(abs(q.x),q.y,q.z);
      d=smin(d,length((a-vec3(.27,.24,-.30))*vec3(1.,1.1,1.))-.16,.10);d=smax(d,-(length((a-vec3(.085,-.43,-.885))*vec3(1.,1.5,1.))-.045),.04);d=smax(d,-(max(abs(q.y+.535+.25*a.x*a.x)-.008,-(-q.z-.62))),.03);
      float ey=length((a-vec3(.335,.235,-.375)))-.115;if(ey<d){d=ey;m=2.;}float li=length((a-vec3(.335,.270,-.350))*vec3(1.,1.25,1.))-.145;li=max(li,-(a.y-.262));d=smin(d,li,.03);if(d<ey)m=m==2.?1.:m;
      vec3 e=a-vec3(.44,.30,.10);e.xy=rot(.50)*e.xy;e.xz=rot(-.35)*e.xz;float er=length(vec3((e.x-.30)*.42,(e.y+.04*sin(e.x*4.))*1.25,e.z*2.6))-.135;er=smax(er,-(length(vec3((e.x-.30)*.46,e.y*1.55,(e.z+.085)*2.4))-.115),.03);d=smin(d,er,.06);
      float t=0.,h=9.;for(int i=0;i<26;i++){float f=float(i)/25.;vec3 c=vec3(.17+.34*f+.12*f*f,.60+.92*f-.62*f*f,.02+.10*f+.78*f*f);float r=.118*(1.-f*.82)+.007*sin(f*70.);h=smin(h,length(a-c)-r,.05);}if(h<d){d=h;m=3.;}
      float be=length(vec3(q.x*1.5,(q.y+.86)*.62,(q.z+.50)*1.5))-.185;be+=.018*sin(q.x*46.+q.y*9.)+.012*sin(q.z*40.+q.y*6.);if(be<d){d=smin(d,be,.05);m=4.;}
      float ne=caps(q,vec3(0,-.05,.30),vec3(0,-1.45,.46),.43);ne+=.020*sin(atan(q.x,q.z)*15.+q.y*5.);d=smin(d,ne,.16);return d;}'''
def engraving(K):
    P=K>.5; G='#1d4a3c'; pa='#e9eedd'; ro='#b5563f'
    sh=gl(GOAT+'''
    vec3 img(vec2 p){p.y-=.06;vec3 ro=vec3(1.05,.20,-4.3);vec3 f=normalize(vec3(0.,.02,0.)-ro),rr=normalize(cross(vec3(0,1,0),f)),u=cross(f,rr);vec3 rd=normalize(f*2.75+rr*p.x+u*p.y);float t=2.2,d,m;bool h=false;for(int i=0;i<170;i++){d=goat(ro+rd*t,m);if(d<.0012){h=true;break;}t+=d*.62;if(t>8.)break;}if(!h)return vec3(1.,0.,0.);vec3 q=ro+rd*t;vec2 e=vec2(.0025,0);float k,x=goat(q,k);vec3 n=normalize(vec3(goat(q+e.xyy,k)-x,goat(q+e.yxy,k)-x,goat(q+e.yyx,k)-x));vec3 l=normalize(vec3(-.72,.80,-.62));float ao=clamp(goat(q+n*.13,k)/.13,0.,1.);float s=1.,tt=.03;for(int i=0;i<26;i++){float k2=goat(q+n*.01+l*tt,k);s=min(s,9.*k2/tt);tt+=clamp(k2,.02,.14);if(s<.02||tt>2.5)break;}
      float v=.10+.92*max(dot(n,l),0.)*clamp(s,.12,1.);v*=.45+.55*ao;v+=.16*max(dot(n,normalize(vec3(.9,.1,-.1))),0.);if(m==3.)v*=.70;if(m==2.){vec3 c=vec3(sign(q.x)*.335,.235,-.375);vec3 o=normalize(q-c);vec3 g=normalize(vec3(sign(q.x)*.50,-.02,-.86));vec3 sx=normalize(cross(vec3(0,1,0),g));float a=dot(o,sx),b=dot(o,cross(g,sx));v=.62;if(abs(a)<.52&&abs(b)<.17)v=.0;if(length(vec2(a+.30,b-.36))<.13)v=1.;}
      // the lines are cuts through the form itself, so they bend where it bends
      float c1=q.y*1.0+q.z*.55+q.x*.22,c2=q.y*-.45+q.z*.95+q.x*.75;if(m==3.)c1=length(q-vec3(sign(q.x)*.15,.35,.1))*1.1;if(m==4.||q.y<-.62)c1=q.x*1.15+q.z*.45+.10*sin(q.y*5.);return vec3(clamp(v,0.,1.),c1*.5+.5,c2*.5+.5);}''',aa=1,w=W*2,h=H*2)
    v,c1,c2=[sh[...,i] for i in range(3)]; hit=(c1>0); v=cv2.GaussianBlur(v,(0,0),1.6); X,Y=XY(W*2,H*2)
    def lines(c,f,w): q=np.abs(((c*f)%1.)-.5)*2; g=np.abs(cv2.Sobel(c*f,cv2.CV_32F,1,0,ksize=1))*.5+np.abs(cv2.Sobel(c*f,cv2.CV_32F,0,1,ksize=1))*.5; g=np.clip(g,.004,.5); return np.clip((w-q)/(g*2.2)+.5,0,1)
    dk=np.clip(1-v,0,1)
    if P: ink_=lines(c1,96,np.clip(dk*1.02-.06,0,.97)); ink_=np.maximum(ink_,lines(c2,84,np.clip(dk*1.5-.78,0,.80))); ink_=np.maximum(ink_,lines(c1+.5/96,96,np.clip(dk*1.8-1.42,0,.6)))
    else: ink_=lines((X+Y*.0)/1800*.0+Y/2250,150,np.full_like(dk,.42))
    ed=np.abs(cv2.Laplacian(hit.astype(np.float32),cv2.CV_32F)); ink_=ink_*hit; 
    if P:   # sky: ruled, opening into a halo round the head
        r_=np.hypot(X-900,(Y-900)*.92); sk=lines(Y/2250,150,np.clip(.10+.34*sst(560,1080,r_)+.05*np.sin(X/70),0,.6)); ink_=np.where(hit,ink_,sk)
        e2=cv2.GaussianBlur(hit.astype(np.float32),(0,0),2.4); ink_=np.maximum(ink_,np.clip(1-np.abs(e2-.5)*5,0,1)*.9)
    else: e2=cv2.GaussianBlur(hit.astype(np.float32),(0,0),2.4); ink_=np.maximum(ink_,np.clip(1-np.abs(e2-.5)*5,0,1)*.9)
    ink_=cv2.resize(ink_,(W,H),interpolation=cv2.INTER_AREA); im=flat(pa)*(.975+.035*noise(220,2,3))[...,None]
    if P: # tinted underprint, like the pale wash on a note
        gu=Cv(); 
        for j,(a,b_,q) in enumerate(((7,3.0,.62),(9,2.2,.42),(13,1.6,.80))): gu.curve([(450+430*(math.cos(t)*(1-q*.35)+q*.35*math.cos(a*t)),470+430*(math.sin(t)*(1-q*.35)-q*.35*math.sin(a*t))) for t in np.linspace(0,2*math.pi,900)],None,ro,1.1,.50)
        im=over(im,gu)
    ov=np.hypot((XY()[0]-450)/360,(XY()[1]-470)/430); m=sst(1.004,.996,ov); im=im*(1-(ink_*m)[...,None])+hx(G)*(ink_*m)[...,None]
    c=Cv(); c.O(450,470,360,None,G,3,ry=430); c.O(450,470,368,None,G,1.2,ry=438)
    if P:
        for k in range(150):    # lathe-work collar
            a0=k/150*2*math.pi; c.curve([(450+(368+q*5.4)*math.cos(a0+.10*math.sin(q*.9)),470+(438+q*5.4)*math.sin(a0+.10*math.sin(q*.9))) for q in range(0,6)],None,G,1.)
        c.O(450,470,395,None,G,2.4,ry=465)
        for X0,Y0,s in((92,96,1),(808,96,1),(92,846,1),(808,846,1)):
            for j,(n,R_,q) in enumerate(((11,62,.42),(17,50,.30),(8,70,.24))): c.curve([(X0+R_*(math.cos(t)*(1-q)+q*math.cos(n*t)),Y0+R_*(math.sin(t)*(1-q)+q*math.sin(n*t))) for t in np.linspace(0,2*math.pi,420)],None,G,1.1)
            c.O(X0,Y0,30,pa); c.text('1',X0,Y0,'bodoni-moda-latin-800',50,G,1,0,'m')
        c.B(16,16,868,1093,None,G,5); c.B(26,26,848,1073,None,G,1.3)
        for yy in np.arange(30,1096,9): c.L(18,yy,26,yy+4,G,1.4); c.L(874,yy,882,yy+4,G,1.4)
    else: c.B(16,16,868,1093,None,G,3)
    c.text('ONE GOAT',450,982,'bodoni-moda-latin-800',104,G,1,4,'m')
    if P: [c.L(170,1026+i*5,730,1026+i*5,G,1.1) for i in range(3)]
    c.text('good for one garden, eaten completely',450,1056,'eb-garamond-latin-500-italic',30,G,1,0,'m'); (c.text('M3H 000147',48,1084,'courier-prime-latin-700',22,ro,1,0,'l'),c.text('एक बकरी',852,1080,'rozha-one-devanagari',30,G,1,0,'r')) if P else None
    im=over(im,c); return np.clip(im,0,1)
def stained(K):
    P=K>.5; r=random.Random(3); G_=Cv(bg='#0d1a33'); I=Cv(bg='#808080'); L_=Cv(); n=[0]
    def gl_(d,f,w=9,poly=False):
        n[0]+=1; v=r.randrange(256); idc=f'#{v:02x}{r.randrange(256):02x}{r.randrange(256):02x}'
        for c,q in((G_,f),(I,idc)): (c.poly(d,q) if poly else c.P(d,q))
        (L_.poly(d,None,'#ffffff',w) if poly else L_.P(d,None,'#ffffff',w))
    cx,cy=450,250
    # rays from the lamp, in broken rings
    R=[60,150,262,400,570,780,1040]; N=18; B_=('#ffe9a0','#f7c45a','#5fa8c8','#2f78b5','#1f4f9a','#1a2f74','#2b1f5f')
    for j in range(len(R)-1):
        for i in range(N):
            a0=(i+(.5 if j%2 else 0))/N*2*math.pi; a1=a0+2*math.pi/N; p=[(cx+math.cos(a)*q,cy+math.sin(a)*q) for a,q in [(a0+(a1-a0)*t/5,R[j]) for t in range(6)]+[(a1-(a1-a0)*t/5,R[j+1]) for t in range(6)]]; f=lin(hx(B_[j]),hx(B_[j+1]),r.random()*.7); f=np.clip(f*r.uniform(.82,1.2)+(hx('#3fae9a')*.22 if r.random()<.22 else 0),0,1); gl_(p,f,8,True)
    G_.O(cx,cy,60,'#fff6d0'); I.O(cx,cy,60,'#ffffff'); L_.O(cx,cy,60,None,'#ffffff',10)
    # the moth, arriving
    def wing(s):
        M=lambda d:' '.join(re.sub(r'(-?\d+\.?\d*) (-?\d+\.?\d*)',lambda m:f'{cx+s*float(m[1]):.1f} {float(m[2]):.1f}',q) if not q.isalpha() else q for q in re.findall(r'[A-Z]|[^A-Z]+',d))
        F=[('M18 600 C80 520 200 420 396 352 C404 384 400 412 384 440 C270 470 120 540 24 636Z','#d9541e'),('M384 440 C376 480 356 516 330 540 C240 560 130 590 26 664 L24 636 C120 540 270 470 384 440Z','#f08a24'),('M330 540 C300 580 262 606 222 622 C160 636 90 660 30 696 L26 664 C130 590 240 560 330 540Z','#f7b83a'),('M222 622 C196 668 150 704 104 716 C80 716 50 712 32 722 L30 696 C90 660 160 636 222 622Z','#b5301f'),
           ('M32 722 C70 706 130 720 190 744 C220 760 240 790 246 822 C180 800 100 780 30 766Z','#e0742a'),('M30 766 C100 780 180 800 246 822 C248 862 232 900 204 926 C150 880 90 830 28 806Z','#f7c24a'),('M28 806 C90 830 150 880 204 926 C176 954 140 968 108 966 C84 920 56 876 26 846Z','#c43a22'),('M26 846 C56 876 84 920 108 966 C78 960 48 934 22 890Z','#7a1f3a')]
        for d,f in F: gl_(M(d),f,9)
        for (a,b,q,c1,c2) in((282,470,34,'#fff0b8','#1f4f9a'),(170,846,27,'#fff0b8','#1f6f6a')):
            X=cx+s*a
            for rr,cl,w in((q,c1,8),(q*.60,c2,7),(q*.24,'#0b1020',0)): G_.O(X,b,rr,cl); I.O(X,b,rr,f'#{r.randrange(90,170):02x}8080'); (L_.O(X,b,rr,None,'#ffffff',w) if w else None)
    wing(-1); wing(1)
    for d,f in(('M450 560 C474 560 484 590 482 620 L418 620 C416 590 426 560 450 560Z','#f2d9a0'),('M418 620 L482 620 C486 660 484 700 476 726 L424 726 C416 700 414 660 418 620Z','#c98a4a'),('M424 726 L476 726 L474 776 L426 776Z','#f2d9a0'),('M426 776 L474 776 L470 826 L430 826Z','#c98a4a'),('M430 826 L470 826 L464 876 L436 876Z','#f2d9a0'),('M436 876 L464 876 C462 910 456 936 450 946 C444 936 438 910 436 876Z','#c98a4a'),('M424 570 C414 536 426 506 450 504 C474 506 486 536 476 570 C460 560 440 560 424 570Z','#8f3a24')): gl_(d,f,9)
    for s in(-1,1): L_.P(f'M{450+s*12} 508 C{450+s*30} 440 {450+s*84} 424 {450+s*104} 372',None,'#ffffff',9); [L_.L(450+s*(30+i*10),462-i*13,450+s*(30+i*10)+s*22,446-i*13-6,'#ffffff',5) for i in range(6)]; G_.O(450+s*13,530,8,'#0b1020'); L_.O(450+s*13,530,8,None,'#ffffff',4)
    # border
    for q in range(12):
        for yy in(0,1125-46): gl_([(q*75,yy),(q*75+75,yy),(q*75+75,yy+46),(q*75,yy+46)],('#c43a22','#f7b83a','#1f6f6a')[q%3],9,True)
    for q in range(14):
        for xx in(0,900-46): h=(1125-92)/14; gl_([(xx,46+q*h),(xx+46,46+q*h),(xx+46,46+q*h+h),(xx,46+q*h+h)],('#1f6f6a','#c43a22','#f7b83a')[q%3],9,True)
    g=G_.rgb(); id_=I.rgb(); x,y=XY(); d=np.hypot(x-cx,y-cy)
    if not P: g=blur(g,16); return np.clip(g*(1.15-.5*np.clip(d/1000,0,1))[...,None],0,1)
    a=id_[...,0]*math.pi; st=cv2.remap(noise(60,4,5,ax=.22,ay=2.2),np.clip(450+(x-450)*np.cos(a)+(y-562)*np.sin(a),0,899).astype(np.float32),np.clip(562-(x-450)*np.sin(a)+(y-562)*np.cos(a),0,1124).astype(np.float32),cv2.INTER_LINEAR); cl=noise(9,4,8); bu=np.clip((noise(150,2,9)-.74)*9,0,1)
    g=g*(.50+.62*st+.42*cl)[...,None]*(.82+.36*id_[...,1:2]); g=g*(1.45*np.exp(-(d/560)**2)+.62)[...,None]+bu[...,None]*.10; g=sat(g,1.18)
    ld=np.clip(L_.arr()[1],0,1); hm=blur(ld,2.6); l=light(hm*7,235,42,1.); lead=np.ones_like(g)*hx('#17181b')*(.65+1.5*np.clip(l-.45,0,1))[...,None]+(np.clip(l-.86,0,1)*1.6)[...,None]; e=blur(ld,5)*.5; g=g*(1-e)[...,None]; im=g*(1-ld[...,None])+lead*ld[...,None]; gi=g*(1-ld[...,None]); im=im+blur(gi,10)*.20+blur(gi,42)*.26; im=im+(np.exp(-(d/74)**2)*.9)[...,None]*hx('#ffe6a0'); return grain(np.clip(con(im,1.05,.4),0,1),.02)
M=dict(linocut=linocut,engraving=engraving,stained=stained)
if __name__=='__main__': cli(M)
