from after import *
def pal(c): return np.array([hx(q) for q in c],np.float32)
BAY=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]],np.float32)/64
def pixel(K):
    from PIL import Image,ImageDraw
    w,h=180,225; r=random.Random(8); SK=['#1a1238','#2b1a52','#4a2468','#7a2f72','#b5406e','#e8605a','#f78f4a','#ffc25a','#ffe9a0']; y,x=np.mgrid[0:h,0:w]; t=np.clip((y-4)/150,0,1)*(len(SK)-1); i=np.floor(t+BAY[y%8,x%8]*.98).astype(int).clip(0,len(SK)-1); a=(pal(SK)[i]*255).astype(np.uint8); im=Image.fromarray(a); d=ImageDraw.Draw(im); H_=lambda c:tuple(int(c[q:q+2],16) for q in(1,3,5))
    R=lambda a,b,c,e,f:d.rectangle([a,b,max(a,a+c-1),max(b,b+e-1)],fill=H_(f)); P_=lambda a,b,f:d.point((a,b),fill=H_(f))
    d.ellipse([112,92,148,128],fill=H_('#fff3c4')); [R(110,106+j*5,42,1+j//2,SK[7] if j<3 else SK[8]) for j in range(5)]
    for _ in range(46): P_(r.randrange(w),r.randrange(50),r.choice(('#b9a4e0','#ffffff','#7a6ab0')))
    for (cx,cy,l) in((30,52,34),(74,38,24),(150,60,28),(112,74,20),(14,80,20)):   # clouds made of runs
        for j in range(4): q=l-j*7+r.randrange(4); R(cx-q//2+r.randrange(-3,4),cy+j*2 if j else cy,q,2,('#f7a07a','#e8746a','#c4506e','#8f3a70')[j])
    def tower(x0,b,w_,c1,c2,win,p):   # skyline
        R(x0,b,w_,h-b,c1); R(x0+w_-3,b,3,h-b,c2)
        for yy in range(b+4,170,5):
            for xx in range(x0+2,x0+w_-4,4):
                if r.random()<p: R(xx,yy,2,2,r.choice(win))
    for x0 in range(-4,180,13): tower(x0,118+r.randrange(22),14,'#7a3a78','#66306e',('#f7a07a','#ffc25a'),.30)
    for x0 in range(-8,180,21): b=124+r.randrange(26); tower(x0,b,20,'#4a2a66','#3c2259',('#ffc25a','#ffe9a0','#f78f4a'),.42); (R(x0+6,b-5,7,5,'#4a2a66'),R(x0+9,b-11,1,6,'#4a2a66')) if r.random()<.6 else None
    for x0 in(6,66,132): b=142+r.randrange(10); tower(x0,b,32,'#2f1c4c','#251540',('#ffe9a0','#ffc25a','#8fe0e0'),.44); R(x0-1,b-2,34,2,'#3c2259')
    # rooftop
    R(0,182,w,h-182,'#8a4a4a'); R(0,182,w,2,'#f2a07a'); R(0,184,w,3,'#b5604f'); R(0,187,w,1,'#5a2a3a')
    for yy in range(188,225,6): R(0,yy+5,w,1,'#6f3a42'); [R(xx,yy,1,5,'#6f3a42') for xx in range((yy//6%2)*8,w,16)]
    for _ in range(90): P_(r.randrange(w),r.randrange(188,225),r.choice(('#a5605a','#6f3a42','#9a5552')))
    # water tank
    R(8,146,3,38,'#2a1838'); R(34,146,3,38,'#2a1838'); R(8,160,29,2,'#2a1838'); R(5,142,35,4,'#3a2148'); R(7,112,31,30,'#24262f'); R(9,108,27,4,'#24262f'); R(15,105,15,3,'#24262f'); [R(7,114+j*6,31,1,'#3f4452') for j in range(5)]; R(9,112,3,30,'#5a6274'); R(12,112,1,30,'#3f4452'); R(35,112,3,30,'#16171e'); R(33,112,1,30,'#f78f4a'); R(14,122,17,9,'#24262f'); [[P_(15+k*4+i,124+j,'#e8e0c8') for j,r_ in enumerate(g_.split()) for i,q_ in enumerate(r_) if q_=='#'] for k,g_ in enumerate(('.#. ##. .#. .#. ###','### #.# #.# #.# ###','### #.# #.# #.# ###','### #.# #.# #.# ###'))]
    # dish, antenna, crow
    R(158,150,2,32,'#1a1230'); [R(150+abs(q),152+q*1,17-abs(q)*2,1,'#1a1230') for q in range(-4,5,4)]; d.polygon([(136,166),(150,156),(152,172),(142,178)],fill=H_('#d8c8d0')); d.polygon([(136,166),(150,156),(150,160),(139,169)],fill=H_('#fff0e0')); d.line([(144,168),(134,158)],fill=H_('#5a4a66')); R(144,174,2,9,'#5a4a66'); R(156,146,5,3,'#0e0a1c'); R(160,145,3,2,'#0e0a1c'); P_(163,146,'#f2b134'); R(152,147,4,1,'#0e0a1c'); P_(161,145,'#ffffff')
    # washing line
    d.line([(40,140),(70,146),(104,147),(134,141)],fill=H_('#1a1230')); R(134,136,2,47,'#1a1230')
    for (xx,ww,hh,c1,c2) in((45,11,16,'#3fb0b0','#2a8088'),(59,8,12,'#f2e8d8','#c9b4b8'),(70,13,20,'#e8405a','#b52a4a'),(86,9,11,'#f2c14a','#c4903a'),(98,12,17,'#4a6ad0','#344a9f'),(113,8,13,'#f2e8d8','#c9b4b8'),(123,8,10,'#8fd05a','#5a9a44')):
        yy=140+int(7*math.sin((xx-40)/94*3.14)); R(xx,yy,ww,hh,c1); R(xx+ww-2,yy+1,2,hh-1,c2); R(xx,yy+hh-1,ww,1,c2); P_(xx,yy-1,'#ffe9a0'); P_(xx+ww-1,yy-1,'#ffe9a0')
    R(73,149,7,1,'#ff7a8a'); R(73,154,7,1,'#ff7a8a'); R(47,145,3,9,'#6fd8d0')
    # plants, cat
    for xx,ht in((118,9),(128,7),(170,10)): R(xx,194-0,9,8,'#c4603a'); R(xx-1,193,11,2,'#e07a4a'); [R(xx+4+q,193-ht+abs(q)*2,2,ht-abs(q)*2,('#3f8a4a','#5fb05a','#2f6a44')[(q+4)%3]) for q in range(-4,5,2)]
    R(94,176,9,6,'#f2a04a'); R(92,171,6,6,'#f2a04a'); P_(92,170,'#f2a04a'); P_(97,170,'#f2a04a'); P_(93,173,'#1a1230'); P_(96,173,'#1a1230'); R(102,168,2,9,'#f2a04a'); R(103,166,2,3,'#f2a04a'); [R(96+j*3,176,1,3,'#c4703a') for j in range(3)]; P_(94,175,'#ff9aa0')
    # a boy and a kite; the string is the whole picture
    bx,by=60,186; R(bx,by+8,3,10,'#2a2050'); R(bx+5,by+8,3,10,'#2a2050'); R(bx-1,by+18,4,2,'#f2e8d8'); R(bx+5,by+18,4,2,'#f2e8d8'); R(bx-1,by-3,10,12,'#3fb0b0'); R(bx+6,by-3,3,12,'#2a8088'); R(bx-1,by+1,10,2,'#f2e8d8'); R(bx+1,by-12,7,8,'#a5603f'); R(bx,by-15,9,5,'#1a1230'); R(bx,by-12,2,3,'#1a1230'); R(bx+9,by-9,2,3,'#a5603f'); R(bx+10,by-12,2,4,'#a5603f'); R(bx-3,by-2,2,7,'#a5603f'); R(bx+8,by-4,2,3,'#3fb0b0'); P_(bx+7,by-9,'#c4805a')
    p=[(bx+12,by-13),(90,134),(104,84),(128,40)]; pt=[tuple((1-u)**3*np.array(p[0])+3*u*(1-u)**2*np.array(p[1])+3*u*u*(1-u)*np.array(p[2])+u**3*np.array(p[3])) for u in np.linspace(0,1,200)]
    for a,b in pt[::2]: P_(int(a),int(b),'#ffe9a0')
    kx,ky=130,32; d.polygon([(kx,ky-11),(kx+9,ky),(kx,ky+12),(kx-9,ky)],fill=H_('#e8304a')); d.polygon([(kx,ky-11),(kx+9,ky),(kx,ky)],fill=H_('#ffd23a')); d.polygon([(kx,ky+12),(kx-9,ky),(kx,ky)],fill=H_('#ffd23a')); d.line([(kx,ky-11),(kx,ky+12)],fill=H_('#2b1a52')); d.line([(kx-9,ky),(kx+9,ky)],fill=H_('#2b1a52')); [R(kx+(1 if j%2 else -2)+j,ky+14+j*3,3,2,('#e8304a','#ffd23a')[j%2]) for j in range(5)]
    for (a,b) in((40,28),(48,24),(56,30),(84,62),(90,58)): P_(a,b,'#1a1238'); P_(a-1,b-1,'#1a1238'); P_(a+1,b-1,'#1a1238'); P_(a-2,b-1,'#1a1238'); P_(a+2,b-1,'#1a1238')
    a=np.asarray(im,np.float32)/255
    if K>.5: return cv2.resize(a,(W,H),interpolation=cv2.INTER_NEAREST)
    return np.clip(cv2.GaussianBlur(cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),4.2),0,1)
def cel(K):
    P=K>.5; sh=gl('''
    float bolt(vec3 p,vec3 c,float r){return length(p-c)-r;}
    float mp(vec3 p,out float m){m=1.;p.xz=rot(-.46)*p.xz;vec3 a=vec3(abs(p.x),p.y,p.z);
      float d=length((p-vec3(0,.08,0))*vec3(1.,.92,1.04))-.62;d=smax(d,p.y-.52,.10);                                     // body
      float b=max(abs(length(p.xz)-.60),abs(p.y+.02)-.055)-.018;if(b<d){d=b;m=2.;}
      vec3 h=p-vec3(0,.98,.02);float hd=box(h,vec3(.40,.245,.29))-.13;if(hd<d){d=hd;m=1.;}                                 // head
      float vi=box(h-vec3(0,-.01,-.34),vec3(.335,.165,.06))-.075;if(vi<d){d=vi;m=3.;}float ne=cyl(p-vec3(0,.60,.02),.17,.10);if(ne<d){d=ne;m=4.;}
      float ea=length((vec3(a.x,h.y,h.z)-vec3(.545,0.,0.))*vec3(1.6,1.,1.))-.135;if(ea<d){d=ea;m=2.;}float an=caps(h,vec3(.16,.34,0),vec3(.24,.66,.02),.020);if(an<d){d=an;m=4.;}an=length(h-vec3(.245,.70,.02))-.066;if(an<d){d=an;m=5.;}
      float ca=max(length((h-vec3(0,.30,.0))*vec3(1.,1.6,1.))-.50,-(h.y-.335));ca=min(ca,max(length((h-vec3(0,.36,-.30))*vec3(.8,1.,1.))-.36,abs(h.y-.355)-.016));ca=max(ca,-(h.y-.31)*1.);if(ca<d){d=ca;m=6.;}   // white cap
      // legs mid-run
      float l=caps(p,vec3(.24,-.42,.0),vec3(.28,-.72,-.26),.095);l=min(l,caps(p,vec3(.28,-.72,-.26),vec3(.28,-1.06,-.14),.085));l=min(l,caps(p,vec3(-.24,-.42,.0),vec3(-.28,-.70,.20),.095));l=min(l,caps(p,vec3(-.28,-.70,.20),vec3(-.28,-.72,.56),.085));if(l<d){d=l;m=4.;}
      float f=length((p-vec3(.28,-1.14,-.22))*vec3(1.1,1.7,.78))-.185;f=min(f,length((p-vec3(-.28,-.66,.66))*vec3(1.1,.80,1.7))-.175);if(f<d){d=f;m=5.;}
      // one arm steadies the stack, one arm swings
      float r=caps(p,vec3(.60,.26,.0),vec3(.92,.42,.0),.085);r=min(r,caps(p,vec3(.92,.42,.0),vec3(.84,1.02,-.04),.078));r=min(r,caps(p,vec3(-.60,.22,.0),vec3(-.90,-.02,-.16),.085));r=min(r,caps(p,vec3(-.90,-.02,-.16),vec3(-.80,.06,-.58),.078));if(r<d){d=r;m=4.;}float hn=min(length(p-vec3(.82,1.12,-.05))-.135,length(p-vec3(-.79,.08,-.68))-.135);if(hn<d){d=hn;m=5.;}
      // the tiffins, on his head, where they belong
      vec3 t=p-vec3(.02,1.46,.02);t.xy=rot(.07)*t.xy;for(int i=0;i<4;i++){float y=.16+float(i)*.275;vec3 q=t-vec3(.02*sin(float(i)*2.),y,0);float c=cyl(q,.40,.105)-.022;if(c<d){d=c;m=7.;}c=cyl(q-vec3(0,.112,0),.425,.012)-.012;if(c<d){d=c;m=2.;}}
      float st=box(vec3(abs(t.x)-.455,t.y-.58,t.z),vec3(.016,.60,.05));st=min(st,max(abs(length((t-vec3(0,1.16,0)).xy)-.30)-.022,max(abs(t.z)-.05,1.16-t.y)));st=min(st,box(t-vec3(0,1.17,0),vec3(.455,.016,.05)));if(st<d){d=st;m=8.;}return d;}
    vec3 img(vec2 p){p=rot(.10)*p;vec3 ro=vec3(.0,.62,-7.2),rd=normalize(vec3(p.x*.335-.010,p.y*.335+.030,1.));float t=4.6,d,m;bool h=false;for(int i=0;i<150;i++){d=mp(ro+rd*t,m);if(d<.0012){h=true;break;}t+=d*.72;if(t>11.)break;}if(!h)return vec3(0.,0.,0.);vec3 q=ro+rd*t;vec2 e=vec2(.002,0);float k,x=mp(q,k);vec3 n=normalize(vec3(mp(q+e.xyy,k)-x,mp(q+e.yxy,k)-x,mp(q+e.yyx,k)-x));vec3 l=normalize(vec3(-.62,.72,-.52));float s=1.,tt=.04;for(int i=0;i<28;i++){float k2=mp(q+n*.012+l*tt,k);s=min(s,14.*k2/tt);tt+=clamp(k2,.02,.16);if(s<.02||tt>3.)break;}
      float v=max(dot(n,l),0.)*clamp(s,0.,1.);float rim=pow(1.-max(dot(n,-rd),0.),2.4)*max(dot(n,normalize(vec3(.85,.25,.2))),0.);float sp=pow(max(dot(n,normalize(l-rd)),0.),44.);return vec3(m/10.,v*.5+.5*sp*.0+.0,rim)+vec3(0,step(.5,sp)*2.,0.)*(K>.5?1.:0.)+vec3(0,K>.5?0.:sp*.5,0.);}''',aa=1,w=W*2,h=H*2,K=K)
    nm=gl('''vec3 img(vec2 p){return vec3(0);}''',aa=1,w=8,h=8) if 0 else None
    id_=np.round(sh[...,0]*10).astype(int); v=sh[...,1]; rim=sh[...,2]; L_=['#000000','#ff5a3c','#ffc42e','#14203f','#5a6a8f','#2f9fd8','#fff6e6','#e9eef2','#9aa8b8']; D_=['#000000','#b5264a','#d8701f','#0a1028','#343f66','#1f5fa8','#b9b0d8','#9fb0d0','#5f6f92']
    Lt=pal(L_)[id_]; Dk=pal(D_)[id_]; hit=id_>0
    if P: s=(v>.235).astype(np.float32); s2=(v>1.2); im2=Dk*(1-s[...,None])+Lt*s[...,None]; im2=np.where(s2[...,None],np.minimum(1,Lt*.4+.66),im2); im2=np.where((rim>.17)[...,None]&hit[...,None],np.minimum(1,Lt*.62+hx('#8fe8ff')*.5),im2)
    else: q=np.clip(v*1.5,0,1.15)[...,None]; im2=Dk*.42+(Lt*1.0-Dk*.42)*q; im2=im2+rim[...,None]*.12
    # sky first: one gradient, big painted cumulus, and everything that is fast
    x,y=XY(); bg=grad([(0,'#1f6fd8'),(.5,'#55b4f2'),(.82,'#c4f0f7'),(1,'#e9fbf2')]); c=Cv(); r=random.Random(4)
    def cloud(X,Y,s,sd):
        q=random.Random(sd); B=[(q.uniform(-150,150),q.uniform(-70,10),q.uniform(36,78)) for _ in range(17)]+[(q.uniform(-70,70),q.uniform(-140,-60),q.uniform(40,70)) for _ in range(8)]
        for dx,dy,f in((0,0,'#8fc4ea'),(-7,-9,'#d8eefa'),(-15,-19,'#ffffff')): 
            for a,b,R_ in B: c.O(X+a*s+dx*s,Y+b*s+dy*s,R_*s*(1 if dx==0 else .90 if dx==-7 else .74),f)
    cloud(170,560,1.30,3); cloud(770,690,1.42,9); cloud(700,300,.74,5); cloud(150,230,.56,12)
    if not P: pass
    c.poly([(-10,940),(910,860),(910,1135),(-10,1135)],'#f2c98a' if P else '#e0bd8a'); c.poly([(-10,940),(910,860),(910,884),(-10,968)],'#ffe7b0' if P else '#e0bd8a'); [c.poly([(a,1135),(a+34,1135),(a*.62+230,900),(a*.62+222,900)],'#d89a5f') for a in range(-500,1100,150)]
    if P:
        for _ in range(26): X,Y,l=r.uniform(-100,800),r.uniform(90,880),r.uniform(90,320); c.poly([(X,Y),(X+l,Y-l*.09-2.4),(X+l,Y-l*.09+2.4)],'#ffffff',a=.8)
    bg=over(bg,c); g=Cv(); g.O(432,972,190,'#8a5a5f' if P else '#8a6a5a',ry=30,rot=-.08); ga=g.arr(); ga=ga if P else (blur(ga[0],10),blur(ga[1],10)); bg=over(bg,ga,.9)
    m=hit.astype(np.float32); im2=im2*m[...,None]
    if P:
        e=np.zeros_like(m); 
        for dx,dy in((1,0),(0,1),(1,1),(-1,1)): e=np.maximum(e,(id_!=np.roll(id_,(dy,dx),(0,1))).astype(np.float32))
        dv=np.abs(cv2.Laplacian(cv2.GaussianBlur(sh[...,0].astype(np.float32),(0,0),1),cv2.CV_32F)); inn=cv2.dilate(e,np.ones((5,5),np.uint8)); out=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))-m; ol=np.clip(np.maximum(inn*m,out),0,1); A=np.clip(m+out,0,1); im2=im2*(1-ol[...,None])+hx('#1a1238')*ol[...,None]
    else: A=m
    im2=cv2.resize(im2.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); A=cv2.resize(A,(W,H),interpolation=cv2.INTER_AREA); im=bg*(1-A[...,None])+im2
    # a face drawn on glass
    c=Cv()
    return np.clip(im,0,1),A
def cel_(K):
    im,A=cel(K); P=K>.5; c=Cv(); X,Y=516,520; k='#7ff2ff'
    for dx in(-38,44): c.P(f'M{X+dx-19} {Y+6} Q{X+dx} {Y-25} {X+dx+19} {Y+6}',None,k,10)
    c.P(f'M{X-12} {Y+20} Q{X+4} {Y+40} {X+22} {Y+20} Z',k,k,5)
    return np.clip(over(im,c),0,1)
def papercraft(K):
    P=K>.5; x,y=XY(); C=['#0c1838','#13305a','#1a4a7a','#23699a','#2f8ab0','#55adc0','#8fcdc8','#cfe8d4','#fff3d0']; n_=len(C); gr=noise(330,1,3)*.6+noise(90,3,4)*.4; im=flat(C[-1])*(.94+.12*gr)[...,None]; cx,cy=450,500; r=np.random.default_rng(6)
    def lay(m,col,h,sd):
        nonlocal im
        if P:
            s=np.clip(np.roll(blur(m,h*.55),(int(h*.95),int(h*.45)),(0,1))*.62+np.roll(blur(m,h*.16),(int(h*.28),int(h*.14)),(0,1))*.34,0,.80); im=im*(1-s)[...,None]
        f=hx(col) if isinstance(col,str) else col; t=f*np.ones_like(im)*(.93+.13*np.roll(gr,(sd*37,sd*91),(0,1)))[...,None] if P else f*np.ones_like(im)
        if P: e=np.clip(m-np.roll(m,(2,2),(0,1)),0,1); t=t+e[...,None]*.16; b=np.clip(m-np.roll(m,(-2,-2),(0,1)),0,1); t=t*(1-b*.22)[...,None]
        im=im*(1-m[...,None])+t*m[...,None]
    def mask(f): c=Cv(); f(c); return c.arr()[1]
    th=np.arctan2((y-cy)*.86,x-cx); rad=np.hypot(x-cx,(y-cy)*.86)
    lay(mask(lambda c:c.O(560,330,92,'#fff')),'#ffc24a',10,1)
    def waves(b,a,f,ph): return sst(b-.7,b+.7,y+a*np.sin(x*f+ph)+a*.4*np.sin(x*f*2.3+ph*2)) if 0 else np.clip((y-(b+a*np.sin(x*f+ph)+a*.42*np.sin(x*f*2.1+ph*2)))*1.+.5,0,1)
    for X,Y,s in((350,250,1.),(690,226,.8)): lay(mask(lambda c:[c.O(X+dx*s,Y+dy*s,q*s,'#ffffff') for dx,dy,q in((-50,8,26),(-16,-8,36),(26,-2,30),(58,10,22),(0,14,34))]+[c.B(X-74*s,Y+12*s,152*s,24*s,'#fff',r=12*s)]),'#ffffff',12,2)
    lay(waves(600,16,.018,.4),'#8fcdc8',12,3)
    # the boat, folded from yesterday's news
    lay(mask(lambda c:c.poly([(520,500),(566,586),(474,586)],'#fff')),'#fff6e4',12,4); lay(mask(lambda c:c.poly([(436,570),(604,570),(566,622),(474,622)],'#fff')),'#e8503a',12,5); lay(mask(lambda c:c.poly([(520,500),(566,586),(520,586)],'#fff')),'#f2dcc0',3,6)
    lay(waves(648,15,.020,2.1),'#55adc0',14,6); lay(waves(700,17,.017,4.),'#2f8ab0',16,7)
    # what is under the boat
    wh='M214 846 C250 752 380 716 500 738 C610 758 672 800 716 806 C742 786 752 748 744 712 C776 722 800 742 806 768 C836 748 866 744 888 754 C872 796 830 826 780 832 C742 876 650 916 520 926 C380 936 240 918 214 846Z'
    lay(mask(lambda c:c.P(wh,'#fff')),'#1b3f6b',20,8); lay(mask(lambda c:c.P('M222 862 C300 884 470 900 640 872 C600 906 560 922 520 926 C380 936 250 920 222 862Z','#fff')),'#d8ecea',5,9); lay(mask(lambda c:c.P('M430 876 C450 920 420 968 372 986 C366 946 380 900 400 872Z','#fff')),'#13305a',11,10)
    lay(mask(lambda c:[c.L(270+i*36,892+i*1.6,300+i*36,912-i*1.5,'#fff',4) for i in range(7)]),'#8fb8c4',2,11); lay(mask(lambda c:c.O(300,830,13,'#fff')),'#fff6e4',4,12); lay(mask(lambda c:c.O(302,831,6,'#fff')),'#0c1838',2,13)
    lay(waves(960,22,.014,1.2),'#1a4a7a',18,9)
    for X,h_,s in((120,150,1),(190,104,-1),(760,160,-1),(690,90,1)): lay(mask(lambda c:whip_(c,X,1090,h_*1.4,s)),'#2f9a8a' if h_>120 else '#55b89a',10,14)
    lay(waves(1036,20,.016,3.3),'#13305a',18,10)
    # the hole we are looking through: ring after ring of card
    for i in range(5):
        R_=300+i*62; j=sum(np.sin(th*k_+ph)*a for k_,ph,a in((3,i*1.3,16+i*3),(5,i*2.1+1,11),(8,i*.7,6))); m=np.clip(rad-(R_+j+90)+.5,0,1); lay(m,C[4-i],26+i*3,20+i)
    for (X,Y,s,f) in((96,150,1.,0),(806,1010,1.,1),(838,120,.7,1),(70,1000,.8,0)): lay(mask(lambda c:[c.push(X,Y,0,s)]+[c.poly([(math.cos(i*math.pi/5-1.57)*(26 if i%2==0 else 11),math.sin(i*math.pi/5-1.57)*(26 if i%2==0 else 11)) for i in range(10)],'#fff')]+[c.pop()]),('#ffc24a','#e8503a')[f],9,30)
    return np.clip(im if not P else vig(im,.12),0,1)
def whip_(c,X,Y,h,s):
    p=[(X+s*16*math.sin(t*5),Y-h*t) for t in np.linspace(0,1,14)]; n=len(p)
    for i in range(1,n-1,2):
        for q in(-1,1): a=-math.pi/2+q*.9; c.push(p[i][0],p[i][1],a+math.pi/2); c.P('M0 0 C-11 -12 -10 -32 0 -42 C10 -32 11 -12 0 0Z','#fff'); c.pop()
    c.curve(p,None,'#fff',9)
def dither(K):
    w,h=225,281; g=gl('''
    vec3 img(vec2 p){float hz=-.22;vec2 L=vec2(.26,.40);vec3 c;float v;vec2 m=vec2(-.42,.62);
      v=.10+.20*S(1.,-.2,p.y);float n=fbm(vec2(p.x*1.5+p.y*.4,p.y*4.2)+7.);v+=.34*S(.46,.74,n)*S(hz,.5,p.y+.25);float md=length(p-m);v=mix(v,.98,S(.137,.130,md));if(md<.132)v-=.22*S(.48,.64,fbm(p*9.+3.));v+=.20*exp(-md*3.4);float st=step(.9935,h2(floor(p*112.)));v+=st*.9*step(hz+.1,p.y)*step(.16,md);
      // the beam, the only thing that is sure of itself
      vec2 q=p-L;for(int i=0;i<2;i++){float a=i==0?2.80:-.34;vec2 d=vec2(cos(a),sin(a));float t=dot(q,d),s=abs(dot(q,vec2(-d.y,d.x)));float b=S(.0,.05,t)*S(.028+t*.15,.0,s);v+=b*(.80*exp(-t*.75)+.10)*(.8+.4*fbm(p*5.));}v+=.75*exp(-length(q)*13.);
      if(p.y<hz){float z=.20/(hz-p.y+.015);vec2 u=vec2(p.x*z,z);float wv=fbm(vec2(u.x*3.,u.y*9.));v=.05+.26*S(.45,.78,wv);v+=.85*S(.12+.07*(hz-p.y),.0,abs(p.x-m.x+.05*sin(u.y*8.)))*S(.42,.62,wv+.08);v+=.30*S(.05,.0,hz-p.y);}
      // rock
      float ry=hz+.02+.34*S(.02,.75,p.x+.04*fbm(p*6.))+.05*fbm(vec2(p.x*7.,2.))-.40*S(.0,-.45,p.x-.05);float rk=ry-p.y;if(rk>0.&&p.x>-.36){float f=fbm(vec2(p.x*5.+p.y*3.,p.y*9.)+2.);float e=fbm(vec2(p.x*5.+p.y*3.-.05,p.y*9.+.09)+2.);v=.06+.95*max(0.,f-e)*3.2+.12*f;v+=.38*S(.028,.0,rk);if(p.y<hz+.02)v+=.7*S(.56,.76,fbm(vec2(p.x*9.,p.y*26.)))*S(hz-.16,hz,p.y);}
      // tower
      vec2 t=p-vec2(L.x,-.02);float hw=mix(.118,.074,S(-.10,.36,t.y));if(abs(t.x)<hw&&t.y>-.16&&t.y<.345){float s=t.x/hw;float band=step(.5,fract((t.y+.16)*4.6));v=mix(.92,.16,band)*(.42+.62*S(1.05,-.75,s));if(abs(t.x+.005)<.015&&abs(fract((t.y+.06)*4.6)-.5)<.16)v=.02;}
      if(abs(t.y-.355)<.014&&abs(t.x)<.112)v=.75;if(abs(t.y-.385)<.018&&abs(t.x)<.108&&fract(t.x*46.)<.30)v=.8;if(t.y>.37&&t.y<.475&&abs(t.x)<.060)v=abs(t.x)<.052?1.:.05;if(t.y>.475&&t.y<.475+.075*(1.-abs(t.x)/.080)&&abs(t.x)<.080)v=.10+.45*S(.02,-.06,t.x);if(length(t-vec2(0,.558))<.013)v=.7;
      // keeper's cottage with one window lit
      vec2 h=p-vec2(.60,.045);if(abs(h.x)<.125&&abs(h.y)<.075){v=.50-.2*S(-.1,.12,h.x);if(abs(h.x+.05)<.022&&abs(h.y-.0)<.028)v=1.;if(abs(h.x-.05)<.020&&h.y<.03)v=.06;}if(h.y>.070&&h.y<.070+.095*(1.-abs(h.x)/.155)&&abs(h.x)<.155)v=.12+.16*step(.5,fract(h.y*40.));if(abs(h.x-.07)<.016&&h.y>.10&&h.y<.185)v=.55;
      return vec3(clamp(v,0.,1.));}''',w,h,3)[...,0]
    if K>.5:
        a=g.copy()*1.0+(BAY[np.mgrid[0:h,0:w][0]%8,np.mgrid[0:h,0:w][1]%8]-.5)*.10; o=np.zeros((h,w),np.float32); a=np.pad(a,((0,3),(2,3)))
        for yy in range(h):     # Atkinson: pass on only 6/8 of the error, so blacks stay black
            for xx in range(2,w+2):
                v=1. if a[yy,xx]>.5 else 0.; e=(a[yy,xx]-v)/8; o[yy,xx-2]=v; a[yy,xx+1]+=e; a[yy,xx+2]+=e; a[yy+1,xx-1]+=e; a[yy+1,xx]+=e; a[yy+1,xx+1]+=e; a[yy+2,xx]+=e
    else: o=(g>.5).astype(np.float32)
    o=cv2.resize(o,(w*4,h*4),interpolation=cv2.INTER_NEAREST)[:H if h*4>=H else None,:W]; o=np.pad(o,((0,max(0,H-o.shape[0])),(0,max(0,W-o.shape[1]))),mode='edge'); return lin(hx('#14121f'),hx('#f2e6c8'),o[...,None])
M=dict(pixel=pixel,cel=cel_,papercraft=papercraft,dither=dither)
if __name__=='__main__': cli(M)
