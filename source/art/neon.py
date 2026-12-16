from kit import *
def contour_path(mask,step=3,sm=3):
    cs,_=cv2.findContours((blur(mask.astype(np.float32),sm)>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=len)[:,0]; return c[::step]
def tubes():
    """list of (mask, colour)"""
    T=[]
    # palm reader's hand: fat strokes -> union -> outline becomes one bent tube
    c=Cv(); F=[((402,470),(372,236),60),((450,460),(446,190),62),((498,470),(520,222),59),((540,500),(588,300),50)]
    for a,b,w in F: c.L(*a,*b,'#ffffff',w)
    c.curve([(372,560),(318,500),(262,452),(236,384)],None,'#ffffff',60); c.P('M372 452 Q450 430 566 470 L560 590 Q540 660 512 690 L512 800 L390 800 L390 690 Q352 640 352 560 Z','#ffffff')
    m=c.arr()[1]; p=contour_path(m,4,5); 
    def line(d,w=9,col='#ffffff'):
        q=Cv(); d(q); return q.arr()[1]
    pts=[(x,y) for x,y in p]
    k=max(range(len(pts)),key=lambda i:pts[i][1]); pts=pts[k:]+pts[:k]; pts=[q for q in pts if q[1]<742]
    T.append((line(lambda q:q.curve(pts,None,'#ffffff',9)),'#ff2465'))
    T.append((line(lambda q:(q.P('M372 566 Q452 486 536 562 Q456 636 372 566 Z',None,'#ffffff',8),q.O(454,562,25,None,'#ffffff',7))),'#2fe3ff'))
    T.append((line(lambda q:q.O(454,562,7,None,'#ffffff',8)),'#fff3c4'))
    def rays(q):
        for i in range(17):
            a=math.pi*(1.0+i/16); r0,r1=(392,438) if i%2 else (392,418); cx,cy=446,560; sx=.93
            q.L(cx+math.cos(a)*r0*sx,cy+math.sin(a)*r0,cx+math.cos(a)*r1*sx,cy+math.sin(a)*r1,'#ffffff',8)
    T.append((line(rays),'#ffae1f'))
    T.append((line(lambda q:[q.P(f'M{x} {y-s} Q{x+s*.18} {y-s*.18} {x+s} {y} Q{x+s*.18} {y+s*.18} {x} {y+s} Q{x-s*.18} {y+s*.18} {x-s} {y} Q{x-s*.18} {y-s*.18} {x} {y-s}Z',None,'#ffffff',6) for x,y,s in((128,700,30),(770,690,38),(700,742,18))]),'#b98bff'))
    for t,y,w in(('you know it',858,560),('when you see it',980,700)):
        m=txt(t,'sacramento',200); m=cv2.resize(m,(w,int(m.shape[0]*w/m.shape[1])),interpolation=cv2.INTER_AREA); m=(blur(m,1.2)>.30).astype(np.float32); m=cv2.dilate(m,np.ones((3,3),np.uint8)); T.append((blur(place(m,450,y),.8),'#ff4a1c'))
    return T
def neonsign(K):
    T=tubes(); L=np.zeros((H,W,3),np.float32)
    for m,c in T: L+=m[...,None]*hx(c)
    lm=(blur(L,26)*2.6+blur(L,75)*4.2+blur(L,190)*5.)*K
    wall=gl('''
    float ht(vec2 p){vec2 q=p*vec2(5.4,15.5);float r=floor(q.y);q.x+=mod(r,2.)*.5+h1(r)*.06;vec2 f=fract(q);vec2 e=min(f,1.-f)*vec2(1./5.4,1./15.5);float d=min(e.x,e.y);float n=fbm(p*38.);return S(.0015,.0075,d+(n-.5)*.004)*(.75+.25*h2(vec2(floor(q.x),r)))+n*.22+fbm(p*140.)*.10;}
    vec3 img(vec2 p){float e=.0022;float h=ht(p);vec3 n=normalize(vec3(h-ht(p+vec2(e,0)),h-ht(p+vec2(0,e)),.55));
     vec2 q=p*vec2(5.4,15.5);float r=floor(q.y);q.x+=mod(r,2.)*.5+h1(r)*.06;vec2 id=vec2(floor(q.x),r);float b=h2(id+3.);
     vec3 paint=mix(vec3(.10,.15,.21),vec3(.13,.19,.26),b),brick=mix(vec3(.36,.15,.10),vec3(.50,.25,.17),b);
     float peel=S(.50,.60,fbm(p*3.1+4.)+.18*fbm(p*22.)-.03+.10*(h<.45?1.:0.));vec3 a=mix(paint,brick,peel);a*=.55+.6*S(.15,.8,h);a*=.8+.4*fbm(p*7.);
     vec3 l=tx(lm,p).rgb;float E=.05;float gx=dot(tx(lm,p+vec2(E,0)).rgb-tx(lm,p-vec2(E,0)).rgb,vec3(.33)),gy=dot(tx(lm,p+vec2(0,E)).rgb-tx(lm,p-vec2(0,E)).rgb,vec3(.33));
     vec2 g=vec2(gx,gy);g/=length(g)+.12;float d=max(dot(n,normalize(vec3(g*1.5,.75))),0.);vec3 amb=K>.5?vec3(.020,.026,.045):vec3(1.25)*max(dot(n,normalize(vec3(-.4,.7,.8))),0.)+.25;
     return a*(amb+l*d*1.15);}''',tex=dict(lm=lm),K=K,aa=2)
    c=Cv(); 
    for d in('M512 742 C560 800 690 770 742 800 S830 720 910 742','M390 742 C350 792 300 770 250 800','M610 925 C700 915 760 880 800 800','M180 905 C130 880 120 820 250 800'): c.P(d,None,'#050507',7)
    for x,y in((372,300),(520,300),(338,610),(566,560),(250,800),(742,800)): c.B(x-7,y-7,14,14,'#0a0a0d',r=3)
    s=blur(c.arr()[1],5); wall=wall*(1-.55*np.roll(s,(9,7),(0,1)))[...,None]; im=over(wall,c)
    for m,col in T:
        h=np.clip(blur(m,.8),0,1); core=np.clip(blur(m,1.6)*1.35-.42,0,1); C=hx(col)
        if K: im=im*(1-h[...,None])+h[...,None]*(C*1.15+.08); im+=core[...,None]*(1-C*.15)*.95; im+=(blur(m,6)[...,None]*C*.85+blur(m,20)[...,None]*C*.55)
        else: im=im*(1-h[...,None])+h[...,None]*(C*.62+.12)+core[...,None]*.12
    if K: im=bloom(im,.9,.30,(6,22,60)); im=vig(im,.35); return grain(aces(im*1.12),.028)
    return grain(np.clip(im*.95,0,1),.02)
def signs(defs,s=256):
    A=np.zeros((s,s*len(defs),3),np.float32)
    for i,(t,f,asp,bg,fg,vert) in enumerate(defs):
        h=512 if asp<1 else int(512/asp); w=int(h*asp) if asp<1 else 512; c=Cv(w,h,bg); c.B(10,10,w-20,h-20,None,fg,5,r=12)
        if vert:
            n=len(t); fs=int(min((h-50)/n*1.05,w*.95))
            for k,ch in enumerate(t): m=txt(ch,f,fs); ink(c,m,w/2,28+(h-56)*(k+.5)/n,fg,1,'m')
        else:
            m=txt(t,f,220); q=min((w-56)/m.shape[1],(h-50)/m.shape[0]); m=cv2.resize(m,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); ink(c,m,w/2,h/2,fg,1,'m')
        a=c.rgb(); a=a+blur(a,9)*.6; A[:,i*s:(i+1)*s]=cv2.resize(a,(s,s),interpolation=cv2.INTER_AREA)
    return A
def man(umb=True,w=400,h=520):
    c=Cv(w,h); k='#050608'
    c.P('M166 196 C150 210 140 250 136 300 C132 350 126 400 128 428 L176 430 L180 505 L168 516 L206 516 L208 430 L216 430 L222 506 L212 516 L250 516 L246 430 L286 424 C286 380 280 330 272 290 C266 246 256 208 236 196 C226 188 180 188 166 196Z',k); c.O(201,160,24,k,ry=30); c.P('M160 146 Q200 134 244 146 L238 154 Q200 146 166 154Z',k); c.P('M176 146 Q180 112 200 114 Q224 112 228 146Z',k)
    if umb: c.L(252,290,262,66,k,5); c.P('M60 112 C90 26 190 -2 268 26 C330 44 370 90 382 138 C356 118 330 118 306 134 C282 108 244 104 214 120 C186 96 142 94 112 114 C92 102 74 104 60 112Z',k); c.curve([(250,226),(270,262),(254,294)],None,k,24)
    return c
def neonnoir(K):
    D_=[('HOTEL','bebas-neue',.28,'#14020a','#ff2f7d',1),('होटल','baloo-2-devanagari-700-normal',1.9,'#02141a','#2fe6ff',0),('BAR','monoton',2.2,'#1a0500','#ff5a2a',0),('LODGE','oswald-latin-700-normal',.30,'#170d00','#ffb12e',1),('24 HRS','tilt-neon',2.6,'#02160d','#3dffa8',0),('पान','baloo-2-devanagari-800-normal',1.5,'#16001a','#e05aff',0),('RADIO','bungee',.26,'#00101c','#49b4ff',1)]
    fg=man().arr(); f=np.dstack([fg[0],fg[1]])
    im=gl('''
    const int N=7;
    const vec3 SP[7]=vec3[7](vec3(-1.45,3.3,5.2),vec3(1.35,2.75,4.6),vec3(-1.5,2.45,8.6),vec3(1.5,3.7,8.4),vec3(-1.35,4.6,11.5),vec3(1.5,2.5,12.5),vec3(-1.5,2.9,15.5));
    const vec3 SB[7]=vec3[7](vec3(.28,1.0,.06),vec3(.66,.35,.06),vec3(.62,.28,.06),vec3(.27,.9,.06),vec3(.62,.24,.06),vec3(.5,.33,.06),vec3(.26,1.0,.06));
    const vec3 SC[7]=vec3[7](vec3(1.,.10,.36),vec3(.10,.82,1.),vec3(1.,.26,.08),vec3(1.,.58,.10),vec3(.12,1.,.55),vec3(.80,.20,1.),vec3(.15,.55,1.));
    float wn(float y,float z,float s){vec2 c=vec2(mod(z+s,2.3)-1.15,mod(y,2.2)-1.1);return box2(c-vec2(0,.12),vec2(.55,.62));}
    float st(vec3 p){float L=p.x+2.15,Rr=2.05-p.x;float w1=wn(p.y,p.z,.3),w2=wn(p.y,p.z,1.4);L+=.0;L=max(L,-max(w1,-(p.x+2.35)));Rr=max(Rr,-max(w2,(p.x-2.25)));
      vec3 q=p;q.z=mod(p.z,2.3)-1.15;float f=floor(p.z/2.3);float ac=box(q-vec3(-2.0,1.9+2.2*floor(h1(f)*2.),.35),vec3(.22,.2,.28));ac=min(ac,box(q-vec3(1.9,4.1-2.2*floor(h1(f+7.)*2.),-.4),vec3(.22,.2,.28)));
      float aw=box(vec3(q.x+1.9,(p.y-2.15)+ (q.x+2.15)*.5,q.z),vec3(.35,.03,.8));aw=h1(f*3.1)>.5?aw:9.;float pi=length(vec2(p.x-1.97,mod(p.z+.4,4.6)-2.3))-.06;
      float cr=min(box(p-vec3(-1.7,.3,3.9),vec3(.3,.3,.35)),box(p-vec3(1.6,.22,6.1),vec3(.28,.22,.3)));return min(min(min(L,Rr),min(ac,aw)),min(pi,cr));}
    float sg_(vec3 p,out int k){float d=9.;k=0;for(int i=0;i<N;i++){float e=box(p-SP[i],SB[i]);if(e<d){d=e;k=i;}}return d;}
    vec3 nor(vec3 p){vec2 e=vec2(.004,0);float d=st(p);return normalize(vec3(st(p+e.xyy)-d,st(p+e.yxy)-d,st(p+e.yyx)-d));}
    vec3 glow(vec3 ro,vec3 rd,float t){vec3 s=vec3(0);for(int i=0;i<N;i++){vec3 q=ro-SP[i];float b=dot(rd,q),h=sqrt(max(dot(q,q)-b*b,.02));float yy=abs(rd.y*(-b)+q.y);h=sqrt(h*h+.06);s+=SC[i]*(atan((t+b)/h)-atan(b/h))/h*.030*(.75+.5*SB[i].y);}
      vec3 q=ro-vec3(.1,2.2,27.);float b=dot(rd,q),h=sqrt(max(dot(q,q)-b*b,.4));s+=vec3(.30,.62,.80)*(atan((t+b)/h)-atan(b/h))/h*.16;return s;}
    vec3 lit(vec3 p,vec3 n,vec3 a){vec3 c=vec3(0);for(int i=0;i<N;i++){vec3 l=SP[i]+vec3(0,0,-.1)-p;float d2=dot(l,l);l/=sqrt(d2);c+=SC[i]*(max(dot(n,l),0.)*.9+.1)/(.6+d2)*1.5;}
      vec3 l=vec3(.1,2.4,27.)-p;float d=length(l);c+=vec3(.3,.6,.8)*max(dot(n,l/d),0.)*.05;
      if(K<.5)return a*(vec3(.95,1.,1.05)*(.75+.5*n.y+.25*abs(n.z)));return a*(c+vec3(.006,.010,.018));}
    vec3 tr(vec3 ro,vec3 rd,int S_,out float t,out vec3 hp,out bool gnd){t=.02;gnd=false;int k;float tg=rd.y<0.?-ro.y/rd.y:1e3;vec3 col=vec3(0);bool hit=false;
      for(int i=0;i<S_;i++){vec3 p=ro+rd*t;float a=st(p),b=sg_(p,k);float d=min(a,b);if(d<.0015*t+.001){hit=true;if(b<a){vec3 q=(p-SP[k])/SB[k];vec2 u=vec2(q.x*.5+.5,.5-q.y*.5);vec3 e=texture(sg,vec2((float(k)+clamp(u.x,.01,.99))/7.,u.y)).rgb;bool fc=abs(q.z)>.8;col=K>.5?(fc?e*2.3:SC[k]*.12):(fc?e*.55+.08:vec3(.2));}else{vec3 n=nor(p);float g=fbm(p.zy*2.1+p.x)*.7+fbm(p.zy*9.)*.3;vec3 al=mix(vec3(.10,.11,.13),vec3(.22,.20,.19),g);al*=.6+.5*S(.35,.65,fbm(vec2(p.z*3.,p.y*.5)));
         float w1=wn(p.y,p.z,.3),w2=wn(p.y,p.z,1.4);bool wi=(p.x<-2.2&&w1<.0)||(p.x>2.1&&w2<.0);col=lit(p,n,al);if(wi){vec2 c=floor(vec2((p.z+(p.x<0.?.3:1.4))/2.3,p.y/2.2));float on=h2(c+p.x*0.+(p.x<0.?1.:9.));vec2 wu=vec2(mod(p.z+(p.x<0.?.3:1.4),2.3)-1.15,mod(p.y,2.2)-1.22);float br=S(.03,.0,min(min(abs(wu.x),abs(wu.x-.28)),min(abs(wu.x+.28),abs(wu.y-.2))));float cu=.35+.65*S(.1,.5,abs(wu.x))*(.7+.3*sin(wu.x*60.));vec3 wc=on>.74?vec3(.95,.50,.18)*.30*cu:vec3(.01,.014,.02);wc*=1.-br*.9;if(K<.5)wc=vec3(.22,.26,.3);col=wc+col*.3;}}break;}
        t+=d*.85;if(t>min(tg,42.)){break;}}
      if(!hit&&tg<42.){t=tg;gnd=true;}else if(!hit){t=42.;col=K>.5?vec3(.02,.05,.08):vec3(.72,.75,.78);}hp=ro+rd*t;
      float zf=7.2;float tf=(zf-ro.z)/rd.z;if(tf>0.&&tf<t){vec3 q=ro+rd*tf;vec2 u=vec2((q.x-.20)/1.62+.5,1.-(q.y)/2.1);if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.){vec4 f=texture(fg,u);if(f.a>.02){vec3 bc=K>.5?vec3(.004,.005,.008):vec3(.10,.11,.13);col=mix(col,bc,f.a);if(f.a>.5){t=tf;gnd=false;}}}}
      return col;}
    vec3 img(vec2 p){vec3 ro=vec3(.12,1.35,0.);vec3 rd=normalize(vec3(p.x*.62,(p.y+.16)*.62+.10,1.));float t;vec3 hp;bool g;vec3 c=tr(ro,rd,130,t,hp,g);
      if(g){vec2 q=hp.xz;float pd=S(.42,.60,fbm(q*.9+2.));float rp=(1.-pd*.82);vec3 n=normalize(vec3((fbm(q*7.)-.5)*.16*rp+(n2(q*vec2(40.,14.))-.5)*.035,1.,(fbm(q*7.+9.)-.5)*.30*rp+(n2(q*vec2(30.,12.)+5.)-.5)*.10));vec3 r=reflect(rd,n);r.y=abs(r.y)+.002;float t2;vec3 h2_;bool g2;vec3 rc=tr(hp+vec3(0,.01,0),r,70,t2,h2_,g2);if(K>.5)rc+=glow(hp,r,t2)*1.1;
        float fr=mix(.18,1.,pow(1.-max(dot(-rd,n),0.),3.5));vec3 al=vec3(.05,.052,.06)*(.6+.8*fbm(q*5.));vec3 dc=lit(hp,vec3(0,1,0),al);c=dc+rc*fr*(.62+.55*pd)*1.35;if(K<.5)c=vec3(.40,.41,.42)*(.8+.3*fbm(q*5.))+rc*.06;}
      if(K>.5){c=mix(c,vec3(.10,.24,.32),1.-exp(-max(t-9.,0.)*.030));c+=glow(ro,rd,t)*1.0;}else c=mix(c,vec3(.74,.77,.80),1.-exp(-max(t-6.,0.)*.04));return c;}''',tex=dict(sg=signs(D_),fg=f),K=K,aa=2)
    c=Cv()
    for a in(((-10,150),(450,250),(910,90)),((-10,60),(400,190),(910,200)),((-10,235),(520,300),(910,180)),((120,-10),(430,160),(910,20))): c.curve(a,None,'#04060a' if K else '#30343a',3.2)
    im=over(im,c)
    if K:
        r=np.random.default_rng(4); q=Cv()
        for i in range(1500): x,y,l=r.random()*W,r.random()*H*1.1,14+r.random()*46; q.L(x,y,x-l*.10,y+l,'#ffffff',.5+r.random()*.9,.10+.35*r.random())
        a=q.arr()[1]; g=blur(im,34); im=im+a[...,None]*(g*1.0+.018); im=bloom(im,.8,.55,(5,18,55,130)); im=ca(aces(im*1.25),1.4); return grain(vig(im,.45),.035)
    return grain(np.clip(im,0,1),.02)
def koi(w=900,h=1125):
    """hologram fish, seen from above, drawn in lines of light"""
    c=Cv(w,h); sp=np.array([(640,170),(560,240),(470,330),(430,440),(470,560),(540,650),(545,760),(480,850)],float)
    t=np.linspace(0,1,120); idx=np.linspace(0,1,len(sp)); from numpy import interp
    X,Y=cv2.GaussianBlur(interp(t,idx,sp[:,0]).astype(np.float32).reshape(1,-1),(0,0),7,borderType=cv2.BORDER_REPLICATE)[0],cv2.GaussianBlur(interp(t,idx,sp[:,1]).astype(np.float32).reshape(1,-1),(0,0),7,borderType=cv2.BORDER_REPLICATE)[0]
    dx,dy=np.gradient(X),np.gradient(Y); n=np.hypot(dx,dy); nx,ny=-dy/n,dx/n; wd=92*np.clip(np.sin(np.pi*np.clip(t*.93+.07,0,1)**.62),0,1)**.85+3
    Lx,Ly,Rx,Ry=X+nx*wd,Y+ny*wd,X-nx*wd,Y-ny*wd; body=list(zip(Lx,Ly))+list(zip(Rx,Ry))[::-1]
    def fin(i,s,l,a,n_=13,sp_=.9):
        bx,by=X[i]+nx[i]*wd[i]*s*.9,Y[i]+ny[i]*wd[i]*s*.9; b=math.atan2(dy[i],dx[i]); E=[]
        for k in range(n_):
            u=k/(n_-1); an=b+s*(a+sp_*(u-.5)); r=l*(.62+.38*math.sin(u*3.1)); ex,ey=bx+math.cos(an)*r,by+math.sin(an)*r; mx,my=bx+math.cos(an-s*.25)*r*.55,by+math.sin(an-s*.25)*r*.55; E.append((ex,ey)); c.curve([(bx,by),(mx,my),(ex,ey)],None,'#7ff6ff',1.4,.55)
        c.curve([(bx,by)]+E+[(bx,by)],'#1fd0ff',None,0,.13); c.curve(E,None,'#c8fdff',2.2,.8)
    for s in(1,-1): fin(34,s,190,.95); fin(74,s,105,.85,9)
    i=118; b=math.atan2(dy[i],dx[i])
    for s in(1,-1):
        E=[]
        for k in range(15): u=k/14; an=b+s*(.08+.75*u); r=250-120*u; ex,ey=X[i]+math.cos(an)*r,Y[i]+math.sin(an)*r; c.curve([(X[i],Y[i]),(X[i]+math.cos(an-s*.22)*r*.5,Y[i]+math.sin(an-s*.22)*r*.5),(ex,ey)],None,'#7ff6ff',1.3,.5); E.append((ex,ey))
        c.curve([(X[i],Y[i])]+E+[(X[i],Y[i])],'#1fd0ff',None,0,.12); c.curve(E,None,'#c8fdff',2,.75)
    c.poly(body,'#12b6ff',None,0,.26); c.curve(body[::6],None,'#e2feff',3.2,.95,close=True)
    for j in range(14,112,3):
        m=int(max(2,wd[j]/13))
        for q in range(-m,m+1):
            o=(q+(.5 if (j//3)%2 else 0))/m
            if abs(o)>.95: continue
            x,y=X[j]+nx[j]*wd[j]*o,Y[j]+ny[j]*wd[j]*o; a=math.atan2(dy[j],dx[j]); c.O(x,y,9,None,'#8ff4ff',1.2,.55,a0=a-1.2,a1=a+1.2)
    for a0,a1,o,r in((18,40,.35,46),(52,70,-.3,40),(82,98,.2,26)):
        for j in range(a0,a1,2): c.O(X[j]+nx[j]*wd[j]*o,Y[j]+ny[j]*wd[j]*o,r*.8,'#ff4fa0',None,0,.07)
    for s in(1,-1): c.O(X[9]+nx[9]*wd[9]*.62*s,Y[9]+ny[9]*wd[9]*.62*s,8,'#ffffff'); c.curve([(X[2],Y[2]),(X[0]-dx[3]*9+nx[0]*26*s,Y[0]-dy[3]*9+ny[0]*26*s),(X[0]-dx[3]*14+nx[0]*52*s,Y[0]-dy[3]*5+ny[0]*52*s)],None,'#c8fdff',2.4,.9)
    return c
def rimlight(c,dirs,base=None,w=3.5):
    """dark silhouettes with light caught on the edges that face the light"""
    rgb,a=c.arr(); o=rgb.copy(); s=blur(a,w)
    gx,gy=cv2.Sobel(s,cv2.CV_32F,1,0,ksize=5)/16,cv2.Sobel(s,cv2.CV_32F,0,1,ksize=5)/16
    for dx,dy,col,k in dirs: e=np.clip(-(gx*-dx+gy*-dy)*-w*1.2,0,1)**1.2; o+=e[...,None]*a[...,None]*hx(col)*k
    return o,a
def cyberpunk(K):
    im=gl('''
    float hh(vec2 c){return 2.5+13.*pow(h2(c+1.3),1.8)*(1.+.35*S(8.,30.,c.y));}
    float cell(vec3 p,out vec2 id){id=floor(p.xz);if(abs(id.x+.5)<1.2)return 9.;vec2 f=fract(p.xz)-.5;float H=hh(id);float s=.40+.08*h2(id+7.);float d=box(vec3(f.x,p.y-H*.5,f.y),vec3(s,H*.5,s));float H2=H*(1.2+.5*h2(id+3.));d=min(d,box(vec3(f.x,p.y-H2*.5,f.y),vec3(s*.6,H2*.5,s*.6)));d=min(d,box(vec3(f.x,p.y-H*(.3+.4*h2(id+5.)),f.y),vec3(s+.06,.05,s+.06)));return d;}
    vec3 fog(vec3 rd,float y){vec3 a=mix(vec3(.95,.16,.48),vec3(.05,.22,.42),S(-2.5,5.5,y));return a*.52;}
    vec3 img(vec2 p){vec3 ro=vec3(.15,4.6,0.);vec3 rd=normalize(vec3(p.x*.80+.03,p.y*.80+.05,1.));float t=.05;vec2 id;vec3 acc=vec3(0);bool hit=false;float d;
      for(int i=0;i<230;i++){vec3 q=ro+rd*t;d=cell(q,id);vec2 f=fract(q.xz),r=(step(0.,rd.xz)-f)/rd.xz;float ex=min(r.x,r.y)+.003;if(d<.001*t){hit=true;break;}t+=min(d,ex);if(t>60.)break;}
      vec3 c=vec3(0);if(hit){vec3 q=ro+rd*t;vec2 f=fract(q.xz)-.5;vec3 n=abs(f.x)>abs(f.y)?vec3(sign(f.x),0,0):vec3(0,0,sign(f.y));vec2 u=n.x!=0.?vec2(q.z,q.y):vec2(q.x,q.y);float s=h2(id*1.7+n.xz);
        vec2 g=u*vec2(13.,15.);vec2 gi=floor(g),gf=fract(g);float on=step(.80-.14*s,h2(gi+id*13.))*step(.18,gf.x)*step(gf.x,.82)*step(.25,gf.y)*step(gf.y,.78);float flr=step(.93,h2(vec2(floor(u.y*5.5),id.x*3.+id.y)));
        vec3 wc=mix(vec3(1.,.62,.28),vec3(.35,.85,1.),step(.62,h2(gi.yy+id)));wc=mix(wc,vec3(1.,.25,.6),step(.86,h2(gi+id+9.)));c=vec3(.012,.014,.026)*(1.+fbm(u*9.))+on*wc*(.35+.9*h2(gi+2.))*.9+flr*step(.1,gf.y)*vec3(.5,.8,1.)*.25;
        float ed=min(abs(f.x),abs(f.y));float hue=h2(id+21.);vec3 nc=hue<.36?vec3(1.,.08,.45):hue<.7?vec3(.05,.85,1.):hue<.85?vec3(1.,.5,.06):vec3(.6,.15,1.);
        if(h2(id+31.)>.40){float e=min(abs(abs(u.x-floor(u.x)-.5)-.30),1.);c+=nc*S(.014,.0,e)*3.2*S(hh(id)*.96,hh(id)*.9,q.y);}
        vec2 bu=vec2((u.x-floor(u.x)-.5)/.20,(q.y-hh(id)*.55-.5)/1.1);if(h2(id+41.)>.45&&abs(bu.x)<1.&&abs(bu.y)<1.&&n.z!=1.){float l=step(.35,n2(vec2(floor(bu.x*3.),floor(bu.y*13.))*3.7+id))*step(.2,fract(bu.y*13.));c=mix(vec3(.02),nc*2.1,l*.8+.16);}
        float a=S(0.,.06,d+.02);c*=1.;}
      float y=ro.y+rd.y*min(t,60.);float F=1.-exp(-max(t-1.2,0.)*.105);c=mix(c,fog(rd,y)*(hit?1.:1.15),F);
      for(int i=0;i<7;i++){float yy=1.2+float(i)*1.05,xx=(h1(float(i)+2.)-.5)*1.5;float tt=(yy-ro.y)/rd.y;float zz=0.;vec2 a=vec2(xx,yy)-ro.xy;float k=dot(a,rd.xy)/max(dot(rd.xy,rd.xy),1e-5);if(k>0.&&k<t){float dd=length(a-rd.xy*k);float ds=.5+.5*sin(k*5.+float(i)*9.);c+=(mod(float(i),2.)<.5?vec3(1.,.25,.12):vec3(.75,.9,1.))*exp(-dd*dd*(1600./(k*.3+.6)))*pow(ds,5.)*1.5*exp(-k*.04);}}
      c+=vec3(1.,.14,.46)*exp(-abs(y+1.5)*.34)*F*.50;return c;}''',K=K,aa=2)
    im=bloom(im,.55,.55,(4,14,44,120))
    f=koi().arr()[0]; y=np.arange(H)[:,None,None]; f=f*(.72+.28*(np.sin(y*math.pi/2.5)>0)); r=np.random.default_rng(2)
    for _ in range(7): a=int(r.integers(150,1000)); hgt=int(r.integers(5,26)); f[a:a+hgt]=np.roll(f[a:a+hgt],int(r.integers(-26,26)),1)
    f=ca(f,3.); im=im+f*.95+blur(f,12)*.55+blur(f,60)*.8
    if K:
        c=Cv(); k='#06070d'
        for a,w in((((-10,40),(300,170),(910,30)),5),(((-10,120),(420,230),(910,130)),3),(((-10,20),(500,120),(910,190)),4),(((200,-10),(260,160),(-10,300)),4),(((700,-10),(740,180),(910,330)),5),(((-10,180),(300,260),(910,250)),2.5),(((560,-10),(640,90),(910,90)),6)): c.curve(a,None,k,w)
        c.P('M0 620 L96 640 L96 660 L72 660 L72 1125 L0 1125Z',k); c.B(8,716,112,86,k,r=5); c.O(66,759,31,'#0b0d16','#151a28',3); [c.L(66+math.cos(i)*8,759+math.sin(i)*8,66+math.cos(i)*28,759+math.sin(i)*28,'#1a2032',3) for i in np.arange(0,6.2,1.05)]
        c.P('M96 806 L96 1125',None,k,9); c.P('M108 780 C150 850 92 900 130 1000',None,k,5)
        c.P('M0 1010 L900 968 L900 1125 L0 1125Z',k); c.P('M430 884 L900 850',None,k,11); c.P('M430 930 L900 900',None,k,5)
        for x in range(440,905,46): c.L(x,884-(x-430)*.072,x,1000,k,5.5)
        c.P('M900 560 C820 590 770 586 690 566',None,k,3); 
        for x,w in((716,62),(800,74)): yy=572+(x-690)*.03; c.P(f'M{x} {yy} l{w*.3} -5 l{w*.14} 12 l{w*.14} -12 l{w*.3} 5 l10 34 l-14 4 l-2 -10 l2 62 l{-w*.78} 2 l0 -62 l-4 12 l-14 -6Z','#0a0b14')
        c.P('M250 998 C236 940 240 880 262 846 C256 816 268 780 300 776 C334 778 344 812 338 842 C368 868 380 930 372 994 L420 988 C440 990 446 1004 436 1012 L360 1030 L262 1030 C246 1022 246 1010 250 998Z',k); c.P('M372 900 C392 918 404 936 398 958 L380 962Z',k)
        c.B(404,930,20,26,'#0a0b14',r=3)
        o,a=rimlight(c,[(-1,-.3,'#25d8ff',1.5),(1,-.2,'#ff2f86',1.25)]); im=im*(1-a[...,None])+o
        r=np.random.default_rng(4); q=Cv()
        for i in range(700): x,yy,l=r.random()*W,r.random()*H,12+r.random()*40; q.L(x,yy,x-l*.16,yy+l,'#ffffff',.5+r.random()*.8,.08+.3*r.random())
        im=im+q.arr()[1][...,None]*(blur(im,40)*.9)
    im=ca(aces(im*1.10),1.8); return grain(vig(im,.42),.03)
def synthwave(K):
    c=Cv()
    for s,x0 in((1,0),(-1,900)):
        for bx,by,h,l in((60,1010,560,170),(-10,1125,470,150)) if s==1 else((46,1030,640,180),(150,1125,380,130)):
            X=x0+s*bx; c.curve([(X,by+60),(X+s*14,by-h*.5),(X+s*44,by-h)],None,'#07020f',17); tx_,ty=X+s*44,by-h
            for i in range(11):
                a=-math.pi/2+(i-5)*.42; e=(tx_+math.cos(a)*l,ty+math.sin(a)*l*.75+abs(i-5)*16); m=(tx_+math.cos(a)*l*.55,ty+math.sin(a)*l*.75-18); c.curve([(tx_,ty),m,e],None,'#07020f',5)
                for q in np.linspace(.12,1,22):
                    px=(1-q)**2*tx_+2*q*(1-q)*m[0]+q*q*e[0]; py=(1-q)**2*ty+2*q*(1-q)*m[1]+q*q*e[1]; L_=34*math.sin(q*2.7+.3); c.L(px,py,px-6*s,py+L_,'#07020f',3); c.L(px,py,px+12*s,py+L_*.8,'#07020f',3)
    car=Cv()   # wedge car from behind
    car.P('M306 968 L322 902 Q330 884 352 880 L548 880 Q570 884 578 902 L594 968 L604 984 L604 1034 L296 1034 L296 984Z','#08040f'); car.P('M344 896 L556 896 L572 938 L328 938Z','#1a0b2e'); car.P('M280 946 L620 946 L626 956 L274 956Z','#08040f'); car.B(306,1030,56,34,'#040208',r=8); car.B(538,1030,56,34,'#040208',r=8)
    tl=Cv(); [tl.B(312,982+i*9,102,4.5,'#ff2a4d') for i in range(3)]; [tl.B(486,982+i*9,102,4.5,'#ff2a4d') for i in range(3)]; tl.B(428,990,44,14,'#ffd9a0')
    pal=c.arr(); t=np.dstack([pal[0],pal[1]])
    im=gl('''
    float mt(float x){x*=3.;return .16*abs(fract(x*.5+.2)-.5)*2.*(.6+.8*h1(floor(x*.5+.2)))+.10*abs(fract(x*1.3)-.5)*2.+.05*n2(vec2(x*5.,1.));}
    vec3 img(vec2 p){float hz=-.22;vec3 c;vec2 s=vec2(0.,.20);float R_=.47;
      vec3 sky=mix(vec3(.98,.28,.45),vec3(.36,.05,.48),S(hz,.25,p.y));sky=mix(sky,vec3(.045,.015,.14),S(.1,.95,p.y));sky+=vec3(1.,.45,.2)*exp(-(p.y-hz)*7.)*.45*step(hz,p.y);float st=step(.9972,h2(floor(p*150.)))*S(.2,.8,p.y);sky+=st*(.4+.6*h2(floor(p*150.)+4.));c=sky;
      float d=length(p-s);float y=(p.y-s.y)/R_;float cut=1.;if(y<.28){float k=(.28-y)*5.2;float w=.10+.11*k;cut=S(w-.03,w+.03,abs(fract(k*1.05+.5)-.5)*2.*.9);}vec3 sc=mix(vec3(1.,.10,.50),vec3(1.,.86,.28),S(-.75,.8,y));c=mix(c,sc*1.15,S(.004,-.004,d-R_)*cut);c+=vec3(1.,.25,.45)*exp(-max(d-R_,0.)*5.)*.34;
      float m=hz+mt(p.x+.35)*(S(.05,.55,abs(p.x))*.95+.15);if(p.y<m&&p.y>hz){vec2 q=vec2(p.x,(p.y-hz));c=vec3(.06,.015,.14)+vec3(.45,.05,.40)*q.y*1.2;float g=abs(fract((q.x+q.y*.9)*17.)-.5),g2=abs(fract((q.x-q.y*.9)*17.)-.5),g3=abs(fract(q.y*34.)-.5);c+=vec3(.9,.2,.85)*(S(.07,.0,g)+S(.07,.0,g2)+S(.10,.0,g3)*.8)*.42;c+=vec3(1.,.5,.8)*S(.006,.0,m-p.y)*1.2;}
      if(p.y<hz){float z=.55/(hz-p.y);float x=p.x*z;vec3 f=vec3(.035,.008,.085);float rf=exp(-abs(p.x)*3.5);f+=mix(vec3(1.,.22,.45),vec3(1.,.6,.3),S(-.5,hz,p.y))*rf*.30*S(-1.,hz,p.y)*(.6+.4*sin(p.y*260.));
        if(K>.5){vec2 g=vec2(x*1.45,z*1.45);vec2 w=vec2(.0016*z*1.45*1.6+.012,(z*z)*.0052*1.45+.010);vec2 a=abs(fract(g+.5)-.5);float l=max(S(w.x*1.6,w.x*.4,a.x),S(w.y*1.6,w.y*.4,a.y));float gw=exp(-a.x/(w.x*5.))+exp(-a.y/(w.y*5.));vec3 nc=mix(vec3(.15,.9,1.),vec3(1.,.2,.85),S(-.95,-.35,p.y));f+=nc*(l*1.5+gw*.28)*S(26.,5.,z);}
        c=f+vec3(1.,.35,.6)*exp((p.y-hz)*38.)*.8;}
      vec4 tr_=tx(pal,p);c=mix(c,tr_.rgb,tr_.a);return c;}''',tex=dict(pal=t),K=K,aa=2)
    sh=blur(car.arr()[1],14); im=im*(1-.6*np.roll(sh,26,0))[...,None]; im=over(im,car); l=tl.arr()[0]; im=im+l*1.6+blur(l,10)*1.4+blur(l,40)*1.6
    rf=cv2.flip(l,0); rf=np.roll(rf,1034*2-H+26,0); im=im+blur(cv2.resize(rf,(W,H)),9)*np.array([.8,.4,.7],np.float32)*.8
    im=bloom(im,.75,.50,(4,16,50,130)); y=np.arange(H)[:,None,None]; im=im*(.95+.05*np.sin(y*math.pi/1.5)); return grain(vig(ca(aces(im*1.08),1.2),.3),.03)
def blacklight(K):
    x,y=XY(); cx,cy=450,330; dx,dy=x-cx,y-cy; r=np.hypot(dx,dy*1.0)+1e-3; th=np.arctan2(dy,dx); n=noise(3,3,8)-.5
    v=th*22/(2*math.pi)+.55*np.sin(r/64+th*3)+n*1.1; b=v-np.floor(v); id_=np.floor(v).astype(int); ray=sst(.14,.19,b)*sst(.86,.81,b)*sst(196,202,r)
    cols=[hx(c) for c in('#ff1f8f','#ff6a00','#fff200','#39ff14','#00e5ff','#b026ff')]
    u=np.clip((r-200)/620,0,.999)*4+(id_%2)*1.5; a=np.floor(u).astype(int)%6; f=u-np.floor(u); C=np.array(cols,np.float32); col=C[a]*(1-f)[...,None]+C[(a+1)%6]*f[...,None]; im=col*ray[...,None]
    # thin inner echo lines inside every ray
    e=sst(.06,.03,np.abs(b-.5)); im=im*(1-e[...,None]*.95)
    c=Cv(); bk='#020104'
    c.O(cx,cy,196,bk); c.O(cx,cy,180,c.rg(cx,cy,180,(0,'#fff200'),(.62,'#ff8a00'),(1,'#ff1f5a'))); c.O(cx,cy,150,bk)
    c.P('M318 334 Q450 206 582 334 Q450 462 318 334Z','#f7ffe8'); c.P('M318 334 Q450 206 582 334 Q450 462 318 334Z',None,bk,9); c.c.save(); c.P('M322 334 Q450 212 578 334 Q450 456 322 334Z',clip=True); c.O(450,330,62,'#39ff14')
    for i in range(44): q=i*math.pi/22; c.L(450+math.cos(q)*22,330+math.sin(q)*22,450+math.cos(q)*58,330+math.sin(q)*58,'#00e5ff' if i%2 else '#046b2c',4)
    c.O(450,330,62,None,bk,8); c.O(450,330,26,bk); c.O(462,318,9,'#ffffff'); c.c.restore()
    for i,(x0,l) in enumerate(((356,120),(392,210),(428,300),(466,180),(504,260),(540,150))):   # the eye melts
        c.P(f'M{x0-15} 396 C{x0-13} {430+l*.3} {x0-9} {430+l*.6} {x0-13} {430+l} A13 13 0 0 0 0 0',None) if 0 else None
        y1=418+l; c.c.move_to(x0-14,398); c.c.curve_to(x0-10,430,x0-8,y1-60,x0-15,y1); c.c.curve_to(x0-18,y1+24,x0+18,y1+24,x0+15,y1); c.c.curve_to(x0+8,y1-60,x0+10,430,x0+14,398); c.c.close_path(); c._do(c.lg(0,400,0,y1+20,(0,'#ff1f5a'),(.5,'#ff8a00'),(1,'#fff200')),bk,9,1.)
    def shroom(X,Y,w,h,s,c1,c2,c3,t=0):
        c.push(X,Y,t); c.P(f'M{-s*.5} 0 C{-s*.35} {-h*.3} {-s*.3} {-h*.6} {-s*.42} {-h} L{s*.42} {-h} C{s*.3} {-h*.6} {s*.35} {-h*.3} {s*.5} 0Z',c2,bk,10)
        for i in range(-2,3): c.P(f'M{i*s*.16} 0 C{i*s*.11} {-h*.3} {i*s*.1} {-h*.6} {i*s*.14} {-h}',None,bk,4)
        c.P(f'M{-w} {-h} C{-w} {-h-w*1.05} {w} {-h-w*1.05} {w} {-h} C{w*.5} {-h+w*.22} {-w*.5} {-h+w*.22} {-w} {-h}Z',c1,bk,11); c.c.save(); c.P(f'M{-w} {-h} C{-w} {-h-w*1.05} {w} {-h-w*1.05} {w} {-h} C{w*.5} {-h+w*.22} {-w*.5} {-h+w*.22} {-w} {-h}Z',clip=True)
        for i,(a_,b_,q) in enumerate(((-.55,.28,.20),(0,.50,.26),(.55,.26,.19),(-.25,.18,.10),(.28,.14,.11),(-.82,.08,.10),(.84,.1,.10))): c.O(a_*w,-h-b_*w,q*w,c3,bk,6,ry=q*w*.82); c.O(a_*w,-h-b_*w,q*w*.45,c1,None,0)
        c.c.restore(); c.P(f'M{-w} {-h} C{-w*.5} {-h+w*.22} {w*.5} {-h+w*.22} {w} {-h}',None,c3,5); c.pop()
    for k,(yy,c1,c2) in enumerate(((900,'#b026ff','#00e5ff'),(985,'#ff1f8f','#fff200'),(1065,'#39ff14','#00e5ff'))):
        p=[(xx,yy+34*math.sin(xx/140+k*1.9)) for xx in range(-20,940,30)]; c.curve(p+[(940,1200),(-20,1200)],bk)
        for j in range(5): c.curve([(a,b_+12+j*17) for a,b_ in p],None,c1 if j%2==0 else c2,8)
        if k==0: shroom(170,985,88,170,44,'#ff6a00','#fff200','#39ff14',-.10); shroom(760,975,74,120,38,'#00e5ff','#ff1f8f','#fff200',.12)
        if k==1: shroom(640,1080,128,210,62,'#ff1f8f','#39ff14','#fff200',.05); shroom(300,1090,104,130,54,'#b026ff','#ff6a00','#00e5ff',-.04)
    rgb,al=c.arr(); im=im*(1-al[...,None])+rgb; m=np.clip(im.max(2)*1.6,0,1)
    if not K: pap=flat('#f4f1ea'); dull=sat(im,.62)*.82+.10; return grain(paper(pap*(1-m[...,None])+dull*m[...,None],.05),.02)
    vel=noise(260,2,3); fz=.035+.05*np.clip(vel-.45,0,1)*2.2; bg=np.stack([fz*.55,fz*.20,fz*1.5],-1)*(1.3-.7*(y/H))[...,None]; im=bg+im*m[...,None]*(.90+.14*(vel-.5)*2)[...,None]
    im=im+blur(im,14)*.38+blur(im,60)*.45; return grain(vig(np.clip(im,0,1),.25),.025)
def noir(K):
    im=gl('''
    vec3 LD=normalize(vec3(-.86,.40,-.46));
    float ell(vec3 p,vec3 r){float k=length(p/r);return k*(k-1.)/length(p/(r*r));}
    float man(vec3 p){p-=vec3(-.02,-.34,.75);p.xz=rot(.42)*p.xz;float d=ell(p-vec3(0,.52,0),vec3(.205,.275,.22));d=smin(d,ell(p-vec3(.085,.36,0.),vec3(.135,.135,.135)),.09);
      d=smin(d,caps(p,vec3(.19,.50,0),vec3(.262,.425,0),.026),.045);d=smin(d,ell(p-vec3(.205,.335,0),vec3(.035,.018,.05)),.02);d=smin(d,ell(p-vec3(.205,.302,0),vec3(.030,.018,.045)),.02);d=smin(d,ell(p-vec3(.16,.215,0),vec3(.075,.055,.075)),.05);d=smin(d,ell(p-vec3(-.01,.47,-.215),vec3(.045,.07,.025)),.02);
      d=smin(d,caps(p,vec3(-.03,.30,0),vec3(-.06,.0,0),.115),.06);
      vec3 q=p-vec3(-.005,.655,0);q.xy=rot(.16)*q.xy;float br=ell(q-vec3(0,.0,0),vec3(.43,.030,.36))*.7;br=min(br,9.);float cr=smax(ell(q-vec3(-.02,.11,0),vec3(.235,.215,.205)),-ell(q-vec3(-.02,.36,0),vec3(.26,.13,.045)),.05);cr=smax(cr,q.y-.245,.04);float bd=max(ell(q-vec3(-.02,.11,0),vec3(.243,.223,.213)),abs(q.y-.045)-.032);d=min(d,min(br,min(cr,bd)));
      float co=length(p.xz*vec2(1.,1.05)-vec2(-.06,0.))-(.20-.14*(p.y-.12));co=abs(co)-.014;co=max(co,abs(p.y-.16)-.15);co=max(co,-box(p-vec3(.25,.2,0.),vec3(.16,.3,.06)));d=min(d,co*.8);
      float sh=caps(p,vec3(-.06,-.14,-.40),vec3(-.06,-.14,.40),.155);sh=smin(sh,caps(p,vec3(-.06,.0,-.14),vec3(-.06,.0,.14),.15),.16);sh=smin(sh,ell(p-vec3(-.03,-.75,0),vec3(.31,.80,.50)),.14);sh=smin(sh,caps(p,vec3(-.04,-.16,.52),vec3(.04,-.80,.62),.115),.07);sh=smin(sh,caps(p,vec3(-.04,-.16,-.52),vec3(.04,-.80,-.62),.115),.07);d=smin(d,sh,.04);float lp=box(p-vec3(.175,-.30,.10),vec3(.10,.30,.012));lp=max(lp,-(p.y+.62+p.x*.5));d=min(d,max(lp,ell(p-vec3(-.02,-.4,0.),vec3(.36,.9,.5)))*.8);
      d=min(d,caps(p,vec3(.215,.318,.02),vec3(.40,.292,.05),.0115));return d;}
    float bl(vec3 p){float t=(-3.2-p.x)/LD.x;vec3 q=p+LD*t;vec2 u=q.yz-vec2(1.75,-1.05);float fr=S(.02,-.02,box2(u,vec2(1.55,1.75)));float mu=S(.035,.055,abs(u.y))*S(.035,.055,abs(u.x-.1));float sl=S(.40,.50,abs(fract(u.x*7.6)-.5)*2.*.86);return fr*mu*sl;}
    vec3 img(vec2 p){vec3 ro=vec3(.10,.22,-1.75),rd=normalize(vec3(p.x*.56,p.y*.56-.03,1.));float t=0.,d;bool h=false;for(int i=0;i<110;i++){d=man(ro+rd*t);if(d<.0012){h=true;break;}t+=d*.8;if(t>6.)break;}
      float tw=(2.05-ro.z)/rd.z;vec3 q,n;float al;if(h&&t<tw){q=ro+rd*t;vec2 e=vec2(.003,0);n=normalize(vec3(man(q+e.xyy)-man(q-e.xyy),man(q+e.yxy)-man(q-e.yxy),man(q+e.yyx)-man(q-e.yyx)));vec3 w=q-vec3(-.02,-.34,.75);w.xz=rot(.42)*w.xz;al=w.y>.60?.16:(w.y<.16?.13:.62);if(w.x>.235&&w.y<.335&&w.y>.27)al=.9;}else{h=false;q=ro+rd*tw;n=vec3(0,0,-1);float pl=fbm(q.xy*5.);al=.62+.12*pl;float wb=abs(fract(q.x*3.1)-.5);if(q.y<-1.0)al*=.45;if(abs(q.y+.98)<.03)al*=1.25;vec2 fr=abs(q.xy-vec2(1.12,.98));if(max(fr.x-.33,fr.y-.42)<0.){al*=max(fr.x-.29,fr.y-.38)<0.?.36+.3*n2(q.xy*7.):.22;}}
      if(K<.5){float l=.55+.35*max(dot(n,normalize(vec3(-.3,.5,-.8))),0.);return vec3(al*l*1.15);}
      float s=1.,tt=.03;for(int i=0;i<60;i++){float k=man(q+n*.01+LD*tt);s=min(s,10.*k/tt);tt+=clamp(k,.015,.15);if(s<.01||tt>3.2)break;}s=clamp(s,0.,1.);
      float l=max(dot(n,LD),0.)*s*bl(q)*2.9;float amb=.030+.02*max(n.y,0.);float rim=h?pow(1.-max(dot(n,-rd),0.),3.)*max(n.x,0.)*.22:0.;return vec3(al*(l+amb)+rim*al);}''',K=K,aa=3)
    # smoke: warped noise, rising from the cigarette, only visible where a blade of light hits it
    x,y=XY(); n=noise(3,5,11,ax=1,ay=.6); n2_=noise(5,5,12,ax=1.6,ay=.5); cx=626+ (470-y)*.10+60*np.sin(y/95)+120*(n-.5)*np.clip((520-y)/300,0,1.4); wd=8+np.clip(520-y,0,600)*.17; s=np.exp(-((x-cx)/wd)**2)*np.clip((516-y)/40,0,1)*np.clip(y/260+.2,0,1); s*=np.clip((np.sin((n*3+n2_*2.2)*15+x/60)*.5+.5)**2*1.2+.15,0,1)
    if K: im=im+(s*(.16+blur(lum(im),30)*1.0))[...,None]
    c=Cv(); ex,ey=612,521; 
    if K: e=np.exp(-((x-ex)**2+(y-ey)**2)/30)+.25*np.exp(-((x-ex)**2+(y-ey)**2)/700); im=im+e[...,None]
    im=im*np.array([1.0,.985,.955],np.float32); im=np.clip(im,0,1)**(.86 if K else 1.0); im=bloom(im,.7,.25,(6,30)); return grain(vig(np.clip(im,0,1),.5 if K else .15),.055 if K else .03,.8)
def acid(K):
    tl=Cv(1100,360); m=txt('ACID','unifrakturcook-latin-700',330); ink(tl,m,550,180,'#ffffff',1,'m'); w0=tl.arr()[1]
    b=Cv(); ink(b,cv2.resize(m,(820,470)),450,842,'#ffffff',1,'m'); ms=b.arr()[1]
    if K: n=noise(2.2,3,4)-.5; x,y=XY(); ms=warp(ms,46*np.sin(y/62)+90*n,38*np.sin(x/74+1)+60*(noise(2.2,3,9)-.5),cv2.BORDER_CONSTANT)
    hm=blur(ms,9)*.7+blur(ms,3)*.3
    im=gl('''
    vec3 env(vec3 r){float a=atan(r.x,r.z),y=r.y;float s=sin(y*9.+fbm(vec2(a*1.5,y*2.))*5.);vec3 c=mix(vec3(.02,.02,.03),vec3(.95,.97,1.),S(-.15,.35,s));c=mix(c,vec3(.78,1.,.05),.55*S(.55,.95,sin(a*3.+y*5.)));c=mix(c,vec3(.62,.42,1.),.45*S(.6,1.,sin(a*2.-y*7.+2.)));return c*(.6+.6*S(-1.,1.,y));}
    float star(vec3 p){float a=atan(p.y,p.x),r=length(p.xy);float w=K>.5?.10*sin(p.y*5.+p.x*3.)+.07*sin(a*3.+r*9.):0.;float k=pow(abs(cos(a*4.+w*6.)),.55);float R_=mix(.20,.60,1.-k)+w*.6;float d=length(vec2(max(r-R_,0.),p.z*1.4))-.085-.05*(1.-S(0.,.5,r));d=smin(d,length(p*vec3(1,1,1.25))-.24,.16);if(K>.5)d+=.022*sin(p.x*13.+p.y*9.)*sin(p.y*11.);return d*.45;}
    vec3 img(vec2 p){vec2 q=p;if(K>.5){float r=length(p-vec2(0,.30));q+=.16*vec2(sin(p.y*5.+2.*sin(p.x*3.)),cos(p.x*5.-1.5*sin(p.y*4.)));q+=normalize(p-vec2(0,.30)+1e-4)*(-.30*exp(-r*r*5.));}
      vec2 g=q*6.2;float ck=mod(floor(g.x)+floor(g.y),2.);vec3 gr=vec3(.78,1.,.0);vec3 c=mix(gr,vec3(.03,.03,.035),ck);c*=.92+.12*fbm(p*3.);
      if(p.y<-.06)c=mix(c,vec3(.03,.03,.035),S(-.06,-.10,p.y+.03*sin(p.x*6.)*K));
      vec3 ro=vec3(p.x*1.0,p.y-.30,-2.),rd=vec3(0,0,1);float t=1.2,d;bool h=false;for(int i=0;i<90;i++){d=star(ro+rd*t);if(d<.0015){h=true;break;}t+=d;if(t>3.)break;}
      float sd=0.;{vec2 k=p-vec2(.03,-.04);vec3 s=vec3(k.x,k.y-.30,0.);sd=S(.06,-.02,star(s));}c*=1.-.55*sd*(p.y>-.1?1.:0.);
      if(h){vec3 w=ro+rd*t;vec2 e=vec2(.004,0);vec3 n=normalize(vec3(star(w+e.xyy)-star(w-e.xyy),star(w+e.yxy)-star(w-e.yxy),star(w+e.yyx)-star(w-e.yyx)));if(K>.5){vec3 r=reflect(rd,n);c=env(r)*1.08+pow(max(dot(n,normalize(vec3(-.4,.6,-.7))),0.),60.);}else c=vec3(.62)*(.75+.25*n.y);}
      float m=tx(tm,p).r;float s2=tx(tm,p+vec2(-.014,.016)).r;if(m>.02){vec3 n;float e=.006;n=normalize(vec3(tx(hm,p-vec2(e,0)).r-tx(hm,p+vec2(e,0)).r,tx(hm,p-vec2(0,e)).r-tx(hm,p+vec2(0,e)).r,.16));vec3 k=K>.5?env(reflect(vec3(0,0,1),vec3(n.xy,-n.z)))*1.1:vec3(.80);c=mix(c,k,m);}return c;}''',tex=dict(tm=ms,hm=hm),K=K,aa=2)
    c=Cv(); G='#c8ff00'; V='#a98bff'
    c.text('LOST SIGNAL — ALL NIGHT',44,58,'syncopate-latin-700',19,'#0a0a0c' if 0 else '#ffffff',1,1); c.B(36,38,8,40,G)
    for i,t in enumerate(('22.00','BASEMENT 4','NO PHONES','BRING EARPLUGS')): c.text(t,44,1010+i*25,'space-mono-latin-700',19,G if i%2==0 else '#ffffff')
    r=random.Random(3); x_=600
    while x_<856: w=r.choice((2,2,3,4,6)); c.B(x_,1000,w,74,'#ffffff'); x_+=w+r.choice((2,3,3,5))
    c.text('0 13 0 24 0 35',728,1090,'space-mono',17,'#ffffff',1,0,'m'); c.O(820,612,44,V); 
    for a in(-14,14): c.O(820+a,600,5,'#0a0a0c',ry=10)
    c.O(820,612,27,None,'#0a0a0c',5,a0=.35,a1=2.79); im=over(im,c)
    if K: im=ca(im,1.4)
    return grain(np.clip(im,0,1),.045 if K else .02)
M=dict(neonsign=neonsign,neonnoir=neonnoir,cyberpunk=cyberpunk,synthwave=synthwave,blacklight=blacklight,noir=noir,acid=acid)
if __name__=='__main__': cli(M)
