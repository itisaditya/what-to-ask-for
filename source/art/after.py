from neon import *
def twig(c,x,y,l,a,d,col,w,r,sp=.55,sh=.74):
    if d==0 or l<3: return
    x1,y1=x+math.cos(a)*l,y+math.sin(a)*l; c.L(x,y,x1,y1,col,max(.7,w))
    for s in (-1,1): twig(c,x1,y1,l*(sh+r.uniform(-.12,.1)),a+s*sp*r.uniform(.5,1.3),d-1,col,w*.66,r,sp,sh)
    if r.random()<.35: twig(c,x1,y1,l*.6,a+r.uniform(-.3,.3),d-1,col,w*.5,r,sp,sh)
def ruins(c,seed,base,hm,col,w0=34,w1=90,holes=.5,x0=-40,x1=940,env=lambda x:1):
    r=random.Random(seed); x=x0
    while x<x1:
        w=r.uniform(w0,w1); h=hm*r.uniform(.35,1)*env(x+w/2); t=base-h; n=7; p=[(x,base+60),(x,t+r.uniform(-8,30))]
        for i in range(1,n): p.append((x+w*i/n,t+r.choice((0,0,r.uniform(-14,40)*h/hm))+(i%2)*r.uniform(0,9)))
        p+=[(x+w,t+r.uniform(0,44)),(x+w,base+60)]; c.poly(p,col)
        if r.random()<holes:
            c.c.set_operator(cairo.OPERATOR_DEST_OUT); gx,gy=w/(r.randint(3,5)),r.uniform(13,19)
            for i in range(int(w//gx)):
                for j in range(int(h//gy)-1):
                    if r.random()<.5: c.B(x+i*gx+gx*.28,t+30+j*gy,gx*.45,gy*.5,'#fff')
            c.c.set_operator(cairo.OPERATOR_OVER)
        for k in range(r.randint(0,3)): q=x+r.uniform(.2,.8)*w; c.curve([(q,t+18),(q+r.uniform(-4,4),t-12),(q+r.uniform(-22,22),t-26)],None,col,1.3)
        x+=w*r.uniform(.8,1.5)
def layer(im,c,fogc,f,tex=.0,seed=1,rim=None):
    """painted cut-out; f=0 near .. 1 swallowed by the air"""
    rgb,a=c.arr() if isinstance(c,Cv) else c
    if rim: o,_=rimlight(c,rim); rgb=o
    if tex: rgb=rgb*(1+(noise(60,4,seed)-.5)[...,None]*tex)
    fc=fogc if isinstance(fogc,np.ndarray) and fogc.ndim==3 else hx(fogc)
    return im*(1-a[...,None])+(rgb*(1-f)+fc*f*a[...,None])
def rickshaw():
    c=Cv(420,360); rs=c.lg(0,60,0,330,(0,'#6b4022'),(1,'#2c180d')); k='#1a0f09'
    c.P('M64 84 Q70 60 104 56 L286 52 Q318 54 326 78 L330 96 L60 100Z',c.lg(0,50,0,100,(0,'#7d6a2c'),(1,'#4a3a18')),k,3); c.P('M60 98 L330 94 L346 120 L340 128 L58 126Z','#3a2512')
    c.P('M62 100 L58 210 M150 98 L146 210 M236 96 L246 200 M324 96 L352 206',None,'#3c2414',8)
    c.P('M40 206 L250 204 Q268 206 274 226 L300 226 L322 190 Q336 176 356 190 Q380 206 386 250 L384 288 L350 290 Q340 258 306 262 Q282 266 276 292 L150 296 Q142 252 104 252 Q66 254 60 294 L36 290 Q28 250 40 206Z',rs,k,3)
    c.P('M66 132 L140 130 L138 200 L62 202Z','#120a06'); c.P('M156 130 L230 128 L238 198 L154 200Z','#160d08'); c.P('M250 120 L318 118 L336 180 L262 190Z','#20140c'); c.P('M256 124 L300 120 L282 186 L264 188Z','#5a4632',a=.5)
    c.O(104,296,40,'#0f0907',k,3); c.O(104,296,20,'#3a2413'); c.O(312,300,36,'#0f0907',k,3); c.O(312,300,16,'#3a2413'); c.O(372,222,13,'#cdb78a','#24150b',4); c.P('M46 236 L240 232',None,'#8a7a34',9); c.P('M46 248 L238 244',None,'#3d5a34',6)
    c.P('M300 196 L330 176 L346 178',None,'#24150b',5); return c
def wasteland(K):
    P=K>.5; sunx,suny=612,372
    im=gl('''
    vec2 vor(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y);vec2 o=vec2(h2(i+g),h2(i+g+37.));float d=length(g+o-f);if(d<a){b=a;a=d;}else if(d<b)b=d;}return vec2(a,b-a);}
    float gh(vec2 q){float rd=S(1.5,.8,abs(q.x+.35*sin(q.y*.09)));return mix(fbm(q*.42)*.75+fbm(q*2.1)*.16+sin(q.y*3.+q.x*8.+fbm(q)*9.)*.012,.16+fbm(q*3.)*.05,rd);}
    vec3 img(vec2 p){vec2 s=vec2((612./900.-.5)*1.6,1.-372./1125.*2.);float hz=-.16;vec3 sky,c;
      if(K>.5){sky=mix(vec3(.93,.60,.30),vec3(.42,.25,.17),S(hz,1.05,p.y));float n=fbm(vec2(p.x*1.3+p.y*.6,p.y*5.)+3.);sky=mix(sky,vec3(.98,.72,.40),.45*S(.40,.75,n)*S(.9,-.1,p.y));sky*=.86+.28*fbm(vec2(p.x*2.,p.y*9.)+9.);float d=length(p-s);sky+=vec3(1.,.62,.28)*exp(-d*3.2)*.55;sky=mix(sky,vec3(1.,.93,.74),S(.118,.112,d));}
      else{sky=mix(vec3(.78,.88,.95),vec3(.20,.45,.80),S(hz,1.,p.y));sky=mix(sky,vec3(1.),.8*S(.52,.75,fbm(p*vec2(2.,4.)+2.)));}
      c=sky;if(p.y<hz){float z=.62/(hz-p.y);vec2 q=vec2(p.x*z*1.05,z*1.35);float e=.02*z+.01;float h=gh(q);vec3 n=normalize(vec3(h-gh(q+vec2(e,0)),e*1.4,h-gh(q+vec2(0,e))));float rx=abs(q.x+.35*sin(q.y*.09));float rd=S(1.5,1.2,rx+.4*(fbm(q*3.)-.5));vec2 v=vor(q*1.7+fbm(q*2.)*.6);float cr=S(.06,.0,v.y)*S(14.,2.,z);
        vec3 sand=mix(vec3(.50,.32,.18),vec3(.72,.50,.29),fbm(q*1.6)),tar=vec3(.22,.17,.14)*(.7+.6*fbm(q*9.));float ln=S(.07,.04,abs(q.x+.35*sin(q.y*.09)))*step(.45,fract(q.y*.35))*S(.35,.6,fbm(q*5.));tar=mix(tar,vec3(.62,.50,.32),ln*.75);tar*=1.-.75*cr;float dust=S(.38,.62,fbm(q*1.1+5.));vec3 al=mix(sand,mix(tar,sand,dust*.7),rd);
        vec3 l=K>.5?normalize(vec3(s.x*.8,.30,1.)):normalize(vec3(-.5,.8,-.3));float df=max(dot(n,l),0.);c=K>.5?al*(vec3(1.35,.86,.48)*df*1.5+vec3(.30,.20,.15)):al*(vec3(1.2)*df+vec3(.45,.5,.55));if(K>.5){c=mix(c,vec3(.90,.58,.30),1.-exp(-z*.105));}else c=mix(c,vec3(.75,.85,.92),1.-exp(-z*.012));}
      return c;}''',K=K,aa=2)
    fog=im.copy(); fog=blur(fog,40); rim=[(1,-.6,'#ffc27a',1.5)] if P else [(-1,-1,'#ffffff',.5)]; dk='#2a1a12' if P else '#5d5a57'
    c=Cv(); ruins(c,5,668,330,dk,40,96,.9,env=lambda x:.45+.75*abs(x-520)/520); im=layer(im,c,fog,.80 if P else .30)
    c=Cv(); ruins(c,12,680,205,dk,30,70,.8,env=lambda x:.35+.9*max(0,(x-120)/780 if x>460 else (460-x)/460)); im=layer(im,c,fog,.60 if P else .15)
    # the broken flyover
    c=Cv(); dc='#1d120c' if P else '#8c8781'
    c.P('M900 388 L640 474 L566 500 L548 496 L540 518 L520 512 L512 536 L536 540 L566 530 L900 432Z',dc); c.P('M900 380 L640 468 L640 474 L900 388Z',dc)
    for x,y,w in((842,418,44),(700,470,36)): c.P(f'M{x-w} {y+10} L{x+w} {y-14} L{x+w*.5} {y+26} L{x+w*.42} 716 L{x-w*.42} 716 L{x-w*.5} {y+34}Z',dc)
    for i in range(9): x=512+i*4; c.curve([(x,520+i%3*5),(x-10-i*2,548+i*3),(x-18+i%4*7,578+(i*37)%30)],None,dc,1.8)
    for i in range(17): x=650+i*15.6; y=470-(x-640)*.332; c.L(x,y,x,y-15,dc,2.4)
    c.P('M652 462 l316 -105',None,dc,2.4); c.P('M396 716 L430 640 L520 602 L560 620 L548 636 L470 672 L452 716Z',dc)     # the slab that fell
    c.P('M744 402 q4 -18 22 -20 l34 -10 q18 -3 24 10 l20 -2 l2 12 l-96 32Z',dc)
    im=layer(im,c,fog,.40 if P else .05,.5,3,rim)
    # pylons with dead wires
    c=Cv(); pc='#1a100a' if P else '#4a4845'
    def pylon(x,y,h,t):
        c.push(x,y,t); b=h*.16; [c.L(s*b,0,s*b*.16,-h,pc,h*.011) for s in(-1,1)]
        for i in range(9): a,b1=b*(1-i/9*.84),b*(1-(i+1)/9*.84); y0,y1=-h*i/9,-h*(i+1)/9; c.L(-a,y0,b1,y1,pc,1.8); c.L(a,y0,-b1,y1,pc,1.8)
        for q,l in((.70,.30),(.83,.24),(.95,.17)): c.L(-h*l,-h*q,h*l,-h*q,pc,h*.010); c.L(-h*l,-h*q,0,-h*(q+.05),pc,1.8); c.L(h*l,-h*q,0,-h*(q+.05),pc,1.8)
        c.pop()
    pylon(205,742,390,-.10); c.curve([(94,466),(40,560),(-20,540)],None,pc,1.6); c.curve([(280,438),(330,610),(352,690),(380,720)],None,pc,1.6); c.curve([(94,410),(30,470),(-20,450)],None,pc,1.6)
    im=layer(im,c,fog,.34 if P else .02,0,1,rim)
    if P:   # a wall of dust between here and there
        d=noise(2.2,5,31,ax=1.1,ay=2.6); y=XY()[1]; m=np.clip((d-.36)*2.4,0,1)*sst(470,660,y)*sst(860,690,y); im=im*(1-m[...,None]*.62)+fog*1.05*m[...,None]*.62
    sh=Cv(); 
    for x,y,rx in((690,930,210),(240,1010,70),(120,1030,66)): sh.O(x-46,y,rx,'#000000',None,0,.55,ry=rx*.10)
    s=blur(sh.arr()[1],9); im=im*(1-s)[...,None]
    r=rickshaw(); big=Cv(); big.push(470,604,.10,1.06); big.c.set_source_surface(r.s,0,0); big.c.paint(); big.pop(); rr,ra=big.arr(); n=noise(40,5,8); rust=sst(.44,.62,n)[...,None]; rr=rr*(.75+.5*n[...,None]); rr=rr*(1-rust*.55)+hx('#7a3a17')*ra[...,None]*rust*.40
    if not P: rr=rr*1.5
    y=XY()[1]; gy=924+12*noise(6,4,7)[...,]; ra=ra*sst(gy+6,gy-4,y); rr=rr*sst(gy+6,gy-4,y)[...,None]
    tmp=Cv(); e=blur(ra,3); gx=np.clip(cv2.Sobel(e,cv2.CV_32F,1,0,ksize=5)/-16*3+cv2.Sobel(e,cv2.CV_32F,0,1,ksize=5)/16*2,0,1)*ra; im=im*(1-ra[...,None])+rr*(.92 if P else 1)+gx[...,None]*(hx('#ffbf78') if P else hx('#ffffff')*.4)
    if P: f=.10; im=im*(1-ra[...,None]*f)+fog*ra[...,None]*f
    c=Cv(); mk='#130b07'
    # milestone: yellow cap = national highway
    c.push(96,1012,-.13); c.P('M-46 62 L-46 -44 Q-46 -92 0 -92 Q46 -92 46 -44 L46 62Z',c.lg(-46,0,46,0,(0,'#6d6154' if P else '#cfc8bd'),(1,'#b39e83' if P else '#f3efe8')),'#1d120c',3); c.P('M-46 -36 Q-46 -92 0 -92 Q46 -92 46 -36Z',c.lg(-46,0,46,0,(0,'#7c5a16' if P else '#d7a81c'),(1,'#c08a24' if P else '#f5c531')),'#1d120c',3); c.text('NH 44',0,-58,'oswald-latin-700',21,'#1d120c',1,0,'m'); c.text('कल',0,-10,'khand-devanagari-700-normal',34,'#1d120c',.9,0,'m'); c.text('0 km',0,30,'oswald-latin-700',27,'#1d120c',.9,0,'m'); c.pop()
    # walker, coat in the wind, and the dog who stayed
    wk='#140c08' if P else '#3a3632'
    c.push(262,892,0,1.12); c.P('M-4 -116 C-20 -118 -27 -100 -20 -88 C-34 -80 -40 -52 -42 -20 C-46 10 -52 34 -62 56 L-30 50 L-24 108 L-34 116 L-10 116 L-8 52 L6 50 L22 112 L14 118 L38 116 L26 48 C28 20 26 -20 20 -50 C18 -74 12 -84 4 -88 C12 -100 8 -116 -4 -116Z',wk); c.P('M-20 -90 C-40 -92 -66 -104 -92 -90 C-74 -86 -60 -80 -44 -82 C-62 -74 -74 -70 -88 -60 C-66 -62 -40 -66 -18 -78Z',wk); c.P('M-30 -78 Q-52 -60 -46 -14 L-22 -12 L-16 -78Z',wk); c.L(34,-92,40,118,wk,4.5); c.curve([(12,-70),(30,-44),(37,-34)],None,wk,11); c.pop()
    c.push(392,978,0,.92); c.P('M-58 -18 C-66 -34 -74 -46 -70 -58 C-60 -50 -54 -42 -44 -38 C-20 -44 16 -44 34 -40 C42 -54 52 -62 64 -62 L70 -72 L76 -60 C88 -56 98 -50 98 -44 C90 -38 78 -38 72 -36 C66 -22 56 -12 50 -8 L54 38 L44 38 L38 0 L34 38 L24 38 L24 -6 C4 0 -20 0 -34 -4 L-40 16 L-34 38 L-44 38 L-54 12 L-54 38 L-64 38 L-64 4Z',wk); c.pop()
    im=layer(im,c,fog,.0,.35,5,[(1,-.6,'#ffb469',.85)] if P else rim)
    c=Cv(); rn=random.Random(2)
    for i in range(40): x,y=rn.uniform(0,900),rn.uniform(930,1125); s=rn.uniform(2,9); c.poly([(x+math.cos(a+rn.random())*s*rn.uniform(.6,1.3),y+math.sin(a)*s*.5) for a in np.arange(0,6.2,1.1)],'#2a1a10')
    for i in range(26):
        x,y=rn.choice((rn.uniform(0,220),rn.uniform(600,900),rn.uniform(0,900))),rn.uniform(1040,1130)
        for j in range(7): a=-1.57+rn.uniform(-.75,.55); l=rn.uniform(22,66); c.curve([(x,y),(x+math.cos(a)*l*.6,y+math.sin(a)*l*.6),(x+math.cos(a+.25)*l,y+math.sin(a+.25)*l)],None,'#1c110a' if P else '#8a7a45',1.8)
    for x,y,s in((150,210,11),(212,184,8),(262,226,9),(420,150,6),(366,126,5)): c.P(f'M{x-s*2.2} {y-s*.7} Q{x-s} {y-s*.9} {x} {y} Q{x+s} {y-s*.9} {x+s*2.2} {y-s*.6} Q{x+s} {y-s*.2} {x} {y+s*.45} Q{x-s} {y-s*.2} {x-s*2.2} {y-s*.7}Z','#20130c')
    im=layer(im,c,fog,0,0,1)
    if P: d=noise(3,5,77,ax=1.4,ay=2.4); im=im*(1-(sst(.5,.8,d)*.28)[...,None])+hx('#e8a763')*(sst(.5,.8,d)*.28)[...,None]; im=bloom(im,.80,.40,(8,30,90)); im=con(im,1.10,.46); im=sat(im,.92)
    return grain(vig(np.clip(im,0,1),.42 if P else .1),.05 if P else .02)
def overgrown(K):
    im=gl('''
    vec3 LD=normalize(vec3(.42,.86,.16));
    float hole(vec2 q){return fbm(q*.55+vec2(2.3,7.1))+.18*S(2.6,.2,abs(q.x-.4))-.10;}
    float st(vec3 p){float z=mod(p.z+1.6,3.2)-1.6;float ax=abs(p.x);float w=abs(ax-3.2)-.34;float ar=max(abs(z)-1.02,0.);float op=length(vec2(ar+1.02*step(.0,1.),0.));vec2 a=vec2(z,p.y-2.35);float o=a.y>0.?length(a)-1.08:abs(a.x)-1.08;float d=max(w,-o);d=max(d,p.y-5.4);float rim_=max(abs(o-.02)-.10,abs(ax-2.88)-.10);d=min(d,max(rim_,-p.y));
      float v=length(vec2(p.x,(p.y-3.6)*1.0))-3.3;float ro=max(abs(v)-.16,3.6-p.y);ro=max(ro,(hole(p.xz)-.47)*1.3);float rb=max(abs(v+.12)-.13,max(abs(abs(z)-1.6)-.16,3.4-p.y));rb=max(rb,(hole(p.xz*1.+3.)-.60)*1.2);d=min(d,min(ro,rb));
      float fl=p.y-.10*fbm(p.xz*1.7)-.22*S(1.6,3.,ax)*fbm(p.xz*1.3+4.);float rk=p.y-(.95*S(1.7,.0,length(p.xz-vec2(1.6,7.2)))+.6*S(1.3,.0,length(p.xz-vec2(-1.9,4.4))))*(.6+.8*fbm(p.xz*3.));d=min(d,min(fl,rk));
      float ew=max(abs(p.z-27.)-.3,-min(length(vec2(p.x,p.y-4.2))-1.5,9.));return min(d,ew);}
    float gr(vec3 p,vec3 n){float g=fbm3(p*1.1+2.)*.9+.35*max(n.y,0.)+.22*S(1.5,4.8,p.y)*step(.1,abs(p.x)-2.)+.14*S(.5,.0,p.y);return K>.5?S(.50,.66,g):0.;}
    float mp(vec3 p){float d=st(p);if(K>.5&&d<.4){float g=S(.36,.66,fbm3(p*1.1+2.)*.9+.25*S(1.2,5.,p.y)+.20*S(.4,0.,p.y));d-=g*(.06+.17*n3(p*7.)*.8+.07*n3(p*17.));}return d;}
    float lt(vec3 p){vec3 q=p+LD*((6.3-p.y)/LD.y);float h=S(.45,.52,hole(q.xz));return h;}
    vec3 img(vec2 p){vec3 ro=vec3(-.25,1.45,-1.2),rd=normalize(vec3(p.x*.62+.03,p.y*.62+.13,1.));float t=.05,d;for(int i=0;i<150;i++){d=mp(ro+rd*t);if(d<.0012*t+.0005||t>40.)break;t+=d*.62;}
      vec3 c;if(t>40.){c=vec3(.75,.92,.78);}else{vec3 q=ro+rd*t;vec2 e=vec2(.006+.001*t,0);float m0=mp(q);vec3 n=normalize(vec3(mp(q+e.xyy)-m0,mp(q+e.yxy)-m0,mp(q+e.yyx)-m0));float g=gr(q,n);float no=fbm(q.zy*3.+q.x*2.);vec3 con_=mix(vec3(.46,.44,.40),vec3(.30,.28,.26),no)*(.75+.5*fbm(vec2(q.z*7.+q.x*7.,q.y*.9)));con_=mix(con_,vec3(.35,.20,.12),.4*S(.55,.75,fbm(q.zy*1.7+9.)));
        vec3 lf=mix(vec3(.05,.15,.03),vec3(.30,.46,.08),n3(q*9.)*.7+.3*n3(q*23.));lf=mix(lf,vec3(.46,.50,.10),.35*S(.6,.85,fbm3(q*2.3)));vec3 al=mix(con_,lf,g);float ao=1.;for(int i=1;i<5;i++){float h=.10*float(i);ao-=(h-mp(q+n*h))*.55/float(i);}ao=clamp(ao,.08,1.);
        float L=lt(q+n*.05)*max(dot(n,LD),0.);c=al*(vec3(1.,.95,.72)*L*2.9+ao*(vec3(.16,.22,.18)+.22*max(n.y,0.)*vec3(.6,.8,.7)+vec3(.12,.16,.10)*max(dot(n,vec3(0,0,-1)),0.)));c+=lf*g*max(dot(-n,LD),0.)*lt(q)*.5;c=mix(c,vec3(.62,.80,.66),1.-exp(-t*.030));}
      float T=min(t,26.);float s=0.;float j=h2(gl_FragCoord.xy);const int N=44;for(int i=0;i<N;i++){float u=(float(i)+j)/float(N)*T;vec3 q=ro+rd*u;s+=lt(q)*step(q.y,6.)*(.55+.9*n3(q*1.3));}s*=T/float(N);float ph=.55+.9*pow(max(dot(rd,LD),0.),2.);c+=vec3(.86,.96,.62)*s*.050*ph*(K>.5?1.:.45);return c;}''',K=K,aa=2)
    im=aces(im*1.15)
    c=Cv(); r=random.Random(5)
    if K:
        def leaf(x,y,s,a,col): c.push(x,y,a); c.P(f'M0 0 Q{s*.5} {-s*.42} {s} 0 Q{s*.5} {s*.42} 0 0Z',col); c.pop()
        for i in range(17):
            x=r.choice((r.uniform(-10,300),r.uniform(620,910),r.uniform(0,900))); l=r.uniform(90,430); p=[(x,-10)]; 
            for j in range(1,9): p.append((x+r.uniform(-9,9)+j*r.uniform(-2,2),-10+l*j/8))
            c.curve(p,None,'#0c1a08',2.2)
            for j in range(int(l/6)): u=j/(l/6); q=p[min(7,int(u*8))]; y=-10+l*u; leaf(q[0]+r.uniform(-4,4),y,r.uniform(10,22),r.uniform(.4,2.7),r.choice(('#0f2409','#1a3a0d','#2c5414','#0b1a07')))
        for i in range(900):
            x=r.uniform(-20,920); e=abs(x-470)/470; y=1130-r.random()**2*170*(e**1.5)-r.uniform(0,16); l=r.uniform(30,96)*(.45+.8*e); a=-1.57+r.uniform(-.55,.55); col=r.choice(('#0d1f08','#16320b','#234a10','#3d6b18','#0a1806')); c.curve([(x,y),(x+math.cos(a)*l*.6,y+math.sin(a)*l*.6),(x+math.cos(a)*l+math.copysign(l*.22,math.cos(a)),y+math.sin(a)*l*.9)],None,col,r.uniform(1.4,3.4))
        for i in range(46): x=r.choice((r.uniform(0,260),r.uniform(660,900))); y=r.uniform(985,1100); c.O(x,y,r.uniform(2.5,5),r.choice(('#f3e6a0','#f7f3df','#e8a9c4')))
    # the stag: he lives here now
    dx,dy=452,884; c.push(dx,dy,0,1.0); b=c.lg(0,-64,0,30,(0,'#6d4622'),(.35,'#3c2611'),(1,'#150d06'))
    if K:
        c.P('M-66 -46 C-40 -64 6 -62 34 -58 C42 -72 48 -92 52 -108 C50 -120 60 -130 70 -128 L92 -116 L94 -108 L76 -104 C74 -84 70 -62 62 -46 C58 -32 54 -22 46 -16 L48 22 L46 62 L38 62 L36 20 L30 -10 C10 -4 -22 -4 -40 -12 L-48 14 L-44 62 L-52 62 L-60 16 L-62 -8 C-72 -20 -74 -36 -66 -46Z',b); c.P('M30 -10 L26 24 L28 60 L20 60 L16 -6Z M-40 -12 L-34 16 L-34 60 L-42 60 L-50 4Z','#2c1a0b'); c.P('M60 -126 L50 -138 L64 -132Z','#5c3818')
        an='#3a2a17'
        for s,o in((1,0),(-1,-6)): c.P(f'M{64+o} -128 C{60+s*10+o} -150 {54+s*26+o} -164 {58+s*28+o} -190 M{62+s*8+o} -144 L{62+s*26+o} -152 M{58+s*22+o} -164 L{60+s*42+o} -176 M{58+s*27+o} -178 L{50+s*18+o} -200',None,an,3.2)
        c.P('M-66 -46 C-40 -64 6 -62 34 -58 C42 -72 48 -92 52 -108',None,'#fff0c4',3.2,.95); c.P('M70 -128 L92 -116 M70 -62 C74 -84 74 -96 76 -104 M60 -128 C58 -150 66 -170 66 -190',None,'#fff0c4',2,.8)
    c.pop(); im=over(im,c)
    if K: im=bloom(im,.72,.45,(8,34,100)); rr=random.Random(3); q=Cv(); [q.O(rr.uniform(150,800),rr.uniform(200,950),rr.uniform(.8,2.4),'#fff6c8',a=rr.uniform(.3,.9)) for _ in range(150)]; im=im+q.arr()[0]*.8
    return grain(vig(np.clip(con(im,1.22,.50),0,1),.38),.028)
def biomech(K):
    im=gl('''
    float KK;
    float mp(vec3 p,out float id){float k=KK;vec3 q=p;q.x=abs(q.x);float bend=.35*sin(p.z*.32);q.y-=bend*.4;float z=mod(p.z,.62)-.31;float iz=floor(p.z/.62);
      float R_=1.55+.10*sin(p.z*.9);float w=R_-length(vec2(q.x*1.05,(q.y-.1)*.86));float d=w;id=0.;
      vec2 a=vec2(q.x*1.05,(q.y-.1)*.86);float an=atan(a.x,a.y);float rr=length(a);float rb=length(vec2(rr-R_+.06+.05*sin(an*3.),z+.10*sin(an*2.)))-(.095+.045*cos(an*4.));d=smin(d,rb,.20*k);
      float ve=length(vec3(q.x*1.2,q.y-1.52,z*1.5))-.235;ve=smin(ve,caps(vec3(q.x,q.y,z),vec3(0,1.42,0),vec3(.50,1.22,.12),.055),.14*k);ve=smin(ve,caps(vec3(q.x,q.y,z),vec3(0,1.35,0),vec3(0,1.03,.14),.048),.12*k);d=smin(d,ve,.16*k);
      for(int i=0;i<4;i++){float f=float(i);float b=.55+f*.36;vec2 c=vec2(sin(b+1.0),cos(b+1.0))*(R_-.13-.03*f)*vec2(.95,1.16)+vec2(0,.1);c.x+=.05*sin(p.z*1.3+f*2.);float r=.085-.012*f;r+=.016*sin(p.z*(22.-4.*f))*(mod(f,2.)<.5?1.:.3);d=smin(d,length(q.xy-c)-r,.10*k);}
      float fl=q.y+1.18-.10*cos(q.x*5.)+.035*sin(p.z*10.14)*S(.9,.0,q.x);d=smin(d,fl,.30*k);float ch=length(vec2(q.x-.42,q.y+1.13))-.10-.02*sin(p.z*20.28);d=smin(d,ch,.10*k);return d;}
    vec3 img(vec2 p){KK=max(K,.02);vec3 ro=vec3(.0,-.05,0.),rd=normalize(vec3(p.x*.95,p.y*.95+.02,1.));float t=.0,d,id;for(int i=0;i<190;i++){d=mp(ro+rd*t,id);if(d<.0012*t+.0004||t>16.)break;t+=d*.55;}
      vec3 q=ro+rd*t;vec2 e=vec2(.003,0);float m=mp(q,id);vec3 n=normalize(vec3(mp(q+e.xyy,id)-m,mp(q+e.yxy,id)-m,mp(q+e.yyx,id)-m));float ao=1.;for(int i=1;i<6;i++){float h=.055*float(i);ao-=(h-mp(q+n*h,id))*.62/float(i);}ao=clamp(ao,.0,1.);ao=ao*ao;
      float tx_=fbm(q.xy*14.+q.z*9.)*.5+fbm(q.yz*37.)*.5;vec3 al=K>.5?mix(vec3(.40,.38,.31),vec3(.80,.76,.62),tx_):vec3(.62,.70,.78);vec3 c=vec3(0);vec3 L1=vec3(0,.15,10.5)-q;float l1=length(L1);L1/=l1;vec3 L2=vec3(.0,.55,q.z-1.1)-q;float l2=length(L2);L2/=l2;
      float s1=pow(max(dot(reflect(rd,n),L1),0.),18.),s2=pow(max(dot(reflect(rd,n),L2),0.),34.);c+=al*vec3(.62,.80,.78)*max(dot(n,L1),0.)*9./(1.+l1*l1*.35);c+=al*vec3(1.,.90,.70)*max(dot(n,L2),0.)*.42/(.35+l2*l2);c+=(vec3(.7,.9,.88)*s1*5./(1.+l1*l1*.35)+vec3(1.,.95,.8)*s2*.42)*(K>.5?1.:.5);c=c*ao+al*.020*ao;
      c=mix(c,vec3(.60,.74,.70),S(4.,15.,t)*.92);return c;}''',K=K,aa=2)
    im=aces(im*(2.1 if K else 2.6)); im=sat(im,.95); im=bloom(im,.75,.30,(8,40)); return grain(vig(np.clip(im,0,1),.45),.04)
def concrete(K):
    im=gl('''
    float bld(vec3 p){vec3 q=p;q.x=abs(q.x);float d=box(q-vec3(0,52.,66.),vec3(25.,52.,9.));d=max(d,-(length(q.xy-vec2(0,66.))-12.5));vec3 w=q-vec3(38.,0.,50.);w.xz=rot(.62)*w.xz;d=min(d,box(w-vec3(0,15.,0),vec3(14.,15.,5.)));
      d=min(d,box(q-vec3(0,24.2,55.),vec3(19.,2.0,5.)));d=min(d,max(abs(length(q.xy-vec2(0,66.))-13.6)-1.1,abs(q.z-57.)-1.6));d=max(d,-box(q-vec3(0,0,57.),vec3(2.2,6.4,3.)));for(int i=0;i<3;i++){float f=float(i);d=min(d,box(q-vec3(5.+f*6.,11.,54.5),vec3(.9,11.2,3.)));}return d;}
    float mp(vec3 p){float d=bld(p);if(d<2.2){float f=mod(p.y,4.)-2.,x=mod(p.x+1.15,2.3)-1.15;float w=max(abs(x)-.66,abs(f)-1.25);bool main_=abs(p.x)<24.&&p.y>28.&&p.z<58.5&&p.z>55.;if(main_&&length(p.xy-vec2(0,66.))>17.)d=max(d,-max(w,-(d+1.5)));vec3 k=p;k.x=abs(k.x);k-=vec3(38.,0.,50.);k.xz=rot(.62)*k.xz;if(abs(p.x)>26.&&p.y>3.&&p.y<28.){float x2=mod(k.x,2.3)-1.15;d=max(d,-max(max(abs(x2)-.66,abs(mod(p.y,5.)-2.5)-1.5),-(d+1.4)));}}
      d=min(d,p.y);for(int i=0;i<4;i++){float f=float(i);d=min(d,box(p-vec3(0,f*.42,51.5+f*1.1),vec3(11.,.42,3.)));}return d;}
    vec3 img(vec2 p){vec3 ro=vec3(0.,1.7,-30.),rd=normalize(vec3(p.x*.60,p.y*.60+.37,1.));float t=0.,d;for(int i=0;i<190;i++){d=mp(ro+rd*t);if(d<.0007*t||t>170.)break;t+=d*.9;}
      vec3 fog=mix(vec3(.66,.67,.665),vec3(.43,.455,.475),S(-.1,.62,rd.y));fog*=.93+.14*fbm(rd.xy*vec2(3.,7.)+3.);vec3 c=fog;if(t<170.){vec3 q=ro+rd*t;vec2 e=vec2(.01+.0006*t,0);float m=mp(q);vec3 n=normalize(vec3(mp(q+e.xyy)-m,mp(q+e.yxy)-m,mp(q+e.yyx)-m));float ao=1.;for(int i=1;i<6;i++){float h=.55*float(i);ao-=(h-mp(q+n*h))*.16/float(i)*1.2;}ao=clamp(ao,.12,1.);
          float st=fbm(vec2((q.x+q.z)*.5,q.y*.05))*.6+fbm(vec2((q.x+q.z)*2.,q.y*.16))*.4;vec3 al=mix(vec3(.30,.29,.275),vec3(.60,.585,.56),st);al*=.84+.3*fbm(q.xy*1.3+q.z);al=mix(al,al*.48,S(.52,.78,fbm(vec2((q.x+q.z)*1.6,q.y*.045+7.)))*step(1.,q.y));if(q.y<.05){al=vec3(.40,.395,.385)*(.8+.4*fbm(q.xz*.5));vec2 g=abs(fract(q.xz/3.2)-.5);al*=1.-.35*S(.485,.5,max(g.x,g.y));al*=1.-.35*S(.45,.7,fbm(q.xz*.35+3.));}
          float l=.40+.60*max(n.y,0.)+.22*max(dot(n,normalize(vec3(-.5,.3,-.8))),0.);c=al*l*ao*1.22;c=mix(c,fog,1.-exp(-max(t-30.,0.)*.0058));c=mix(c,fog,S(60.,112.,q.y)*.82);}
      return c;}''',K=K,aa=3)
    if K:
        c=Cv(); r=random.Random(4)
        Q_=[]; z=13.5      # camera stands at eye height, so every head sits on the horizon line
        while z<84: h=1594/z; Q_.append((450+(2.6*max(0.,1-(z-13.5)/70)**1.3+.35*math.sin(z*.16))*938/z,909+h*.93,h*.93)); z+=1.25+r.uniform(-.2,.25)
        for x,y,h in Q_[::-1]:
            k=.055+.25*(1-min(1,(h-17)/95)); col=(k,k*.99,k*.97); x+=r.uniform(-.05,.05)*h; c.P(f'M{x-h*.13} {y} L{x-h*.16} {y-h*.60} Q{x-h*.16} {y-h*.77} {x} {y-h*.77} Q{x+h*.16} {y-h*.77} {x+h*.16} {y-h*.60} L{x+h*.13} {y} L{x+h*.03} {y} L{x} {y-h*.3} L{x-h*.03} {y}Z',col); c.O(x,y-h*.88,h*.10,col)
            sh_=r.random()
            if sh_<.16: c.P(f'M{x-h*.46} {y-h*.80} Q{x} {y-h*1.42} {x+h*.46} {y-h*.80} Q{x+h*.2} {y-h*.9} {x} {y-h*.84} Q{x-h*.2} {y-h*.9} {x-h*.46} {y-h*.80}Z',col); c.L(x,y-h*.84,x+h*.05,y-h*.4,col,max(1,h*.03))
        im=over(im,c); im=con(im,1.22,.42); g=Cv(); g.B(443,836,14,20,'#ff2a12'); a=g.arr()[0]; im=im*(1-g.arr()[1][...,None])+a*1.4+blur(a,9)*1.6+blur(a,40)*2.2
        q=Cv(); [q.L(x,y,x-2,y+l,'#ffffff',1,.10) for x,y,l in((r.uniform(0,900),r.uniform(0,1125),r.uniform(12,34)) for _ in range(900))]; im=addc(im,q,.7)
    return grain(vig(np.clip(con(im,1.12,.5),0,1),.28),.035)
def cosmic(K):
    im=gl('''
    float ten(vec3 p,vec3 b,float s,float h,float ph){float d=9.;vec3 a=b;float r=s;for(int i=1;i<14;i++){float f=float(i)/13.;vec3 c=b+vec3(sin(f*4.2+ph)*h*.20*f,f*h,cos(f*3.+ph)*h*.10);d=smin(d,caps(p,a,c,r),.12*s);a=c;r=s*pow(1.-f,.75)+.012;}return d;}
    float mp(vec3 p,out float m){vec3 q=p-vec3(.25,.0,17.);float w=.25*sin(q.x*1.1+q.y*.7)*.5;float d=(length(q*vec3(.80,.78,.9)-vec3(0,1.2,0))-4.3);d=smin(d,length(q-vec3(-2.9,5.2,.8))-1.6,1.9);d=smin(d,length(q-vec3(2.6,5.8,.9))-1.8,1.9);d+=.16*sin(q.y*4.5+sin(q.x*2.)*1.4)*S(0.,3.,q.y)+.10*fbm(q.xy*2.3);
      float br=length((q-vec3(0.,3.95,-3.6))*vec3(.42,1.2,1.))-.62;d=smin(d,br,.7);m=0.;
      float T=ten(p,vec3(-5.2,-.8,12.),.95,12.5,.2);T=min(T,ten(p,vec3(5.9,-.8,13.),.85,10.8,2.4));T=min(T,ten(p,vec3(-2.6,-1.,9.2),.46,6.2,3.6));T=min(T,ten(p,vec3(3.2,-1.,9.8),.52,7.2,.9));T=min(T,ten(p,vec3(8.2,-1.,19.),1.1,15.5,4.));T=min(T,ten(p,vec3(-8.4,-1.,20.),1.2,14.,1.5));return smin(d,T,.5);}
    vec3 EY[5]=vec3[5](vec3(-1.55,3.05,12.95),vec3(1.95,3.10,12.95),vec3(.22,4.75,13.2),vec3(-2.85,4.55,13.9),vec3(3.35,4.75,14.1));
    float er(int i){return i<2?.64:(i==2?.46:.33);}
    vec3 img(vec2 p){vec3 ro=vec3(0,1.25,0.),rd=normalize(vec3(p.x*.62,p.y*.62+.16,1.));vec3 md=normalize(vec3(.10,.52,1.));vec3 sky=K>.5?mix(vec3(.030,.085,.075),vec3(.008,.020,.026),S(.0,.7,rd.y)):mix(vec3(.70,.83,.92),vec3(.30,.52,.78),S(0.,.7,rd.y));float cl=fbm(rd.xy/max(rd.z,.1)*vec2(2.2,3.4)+vec2(1.,4.));if(K>.5){sky+=vec3(.30,.52,.40)*exp(-acos(clamp(dot(rd,md),-1.,1.))*4.2)*(.25+1.2*S(.35,.75,cl));}
      float t=2.,d,m;bool hit=false;float tw=rd.y<0.?(-ro.y)/rd.y:1e3;for(int i=0;i<140;i++){d=mp(ro+rd*t,m);if(d<.004){hit=true;break;}t+=d*.6;if(t>34.||t>tw)break;}
      vec3 c=sky;float T=34.;if(hit&&t<tw){vec3 q=ro+rd*t;vec2 e=vec2(.02,0);float k=mp(q,m);vec3 n=normalize(vec3(mp(q+e.xyy,m)-k,mp(q+e.yxy,m)-k,mp(q+e.yyx,m)-k));vec3 al=mix(vec3(.10,.15,.13),vec3(.24,.30,.22),fbm(q.xy*2.+q.z));float ri=pow(1.-max(dot(n,-rd),0.),2.5);vec3 H=normalize(md-rd*.2);
          if(K>.5)c=al*(.10+.65*max(dot(n,normalize(vec3(.2,.9,.5))),0.)*vec3(.6,1.,.8))+vec3(.35,.70,.52)*ri*.42*max(n.y+.3,0.);else c=mix(vec3(.62,.30,.46),vec3(.80,.46,.58),fbm(q.xy*2.))*(.45+.65*max(dot(n,normalize(vec3(-.4,.7,-.5))),0.));T=t;}
      for(int i=0;i<5;i++){vec3 o=EY[i];float te=dot(o-ro,rd);vec2 u=vec2(dot(ro+rd*te-o,vec3(1,0,0)),(ro+rd*te-o).y)/er(i);u.y*=1.18;float r=length(u);if(te<T+1.6&&r<1.){float fb=fbm(vec2(atan(u.y,u.x)*5.,r*3.));vec3 ir=K>.5?mix(vec3(.95,.82,.25),vec3(.75,.30,.05),r+fb*.4-.2):mix(vec3(.95,.9,.4),vec3(.7,.6,.1),r);ir*=S(1.,.82,r);ir*=1.-S(.16,.10,abs(u.x)*(1.+.0*u.y)+.10*S(.5,.9,abs(u.y))-.04*S(.6,.0,abs(u.y)));float lid=S(.50,.22,u.y+.30*u.x*(i==0?1.:-1.)*(i<2?1.:0.)+.12*sin(u.x*1.5))*S(-.95,-.6,u.y);ir*=lid;c=mix(c,ir*(K>.5?.95:.9),S(1.,.94,r));T=min(T,te);}if(K>.5)c+=vec3(.8,.62,.14)*.045*exp(-r*1.1)*(T>te-1.?1.:.0);}
      if(K>.5){float fb=fbm(vec2(rd.x*5.+2.,rd.y*8.-1.)+fbm(rd.xy*6.)*.8);float F=S(.06,.64,fb+.42*S(.30,.0,rd.y)-.06+.40*S(.36,.66,rd.y)+.10*S(.0,.5,abs(rd.x+.12)));vec3 fc=vec3(.062,.135,.112)*(1.+1.4*exp(-acos(clamp(dot(rd,md),-1.,1.))*3.));c=mix(c,fc,clamp(F*S(8.,20.,T)*1.02,0.,.985));c=mix(c,fc,(1.-exp(-max(T-5.,0.)*.035))*.75);}
      if(rd.y<0.&&tw<(hit?t:1e3)){vec3 q=ro+rd*tw;float e=.04;float h0=fbm(q.xz*vec2(.8,1.6))+.35*fbm(q.xz*5.),hx_=fbm((q.xz+vec2(e,0))*vec2(.8,1.6))+.35*fbm((q.xz+vec2(e,0))*5.),hz=fbm((q.xz+vec2(0,e))*vec2(.8,1.6))+.35*fbm((q.xz+vec2(0,e))*5.);vec3 n=normalize(vec3((h0-hx_)*.55,e*2.2,(h0-hz)*.55));vec3 r=reflect(rd,n);r.y=abs(r.y);float fr=.04+.96*pow(1.-max(dot(n,-rd),0.),4.);
          if(K>.5){vec3 w=vec3(.008,.022,.022);vec3 rs=mix(vec3(.05,.12,.10),vec3(.012,.03,.034),S(0.,.6,r.y))+vec3(.30,.52,.40)*exp(-acos(clamp(dot(r,md),-1.,1.))*4.)*.9;c=w+rs*fr;vec3 lp=vec3(-.35,.75,5.1)-q;float l2=dot(lp,lp);c+=vec3(1.,.50,.12)*(max(dot(n,normalize(lp)),0.)*.10/(l2*.5+.1)+pow(max(dot(r,normalize(lp)),0.),60.)*.9/(1.+l2*.05));c=mix(c,vec3(.055,.12,.10),1.-exp(-max(tw-5.,0.)*.055));}
          else{c=mix(vec3(.06,.28,.38),vec3(.5,.7,.82),fr);c=mix(c,vec3(.6,.75,.85),1.-exp(-tw*.02));}}
      return c;}''',K=K,aa=2)
    c=Cv(); k='#030504' if K else '#4a2f1d'
    c.push(392,842,-.03,1.0); c.P('M-92 -4 C-70 30 64 34 98 -10 L104 -16 L92 -12 C50 8 -50 10 -84 -8 L-98 -14Z',k); c.P('M6 -4 C-2 -26 -2 -50 10 -62 C6 -76 14 -88 24 -86 C36 -84 38 -70 32 -62 C46 -52 48 -22 44 -2Z',k); c.P('M40 -46 L66 -24 L62 -18 L36 -36Z',k); c.L(58,-40,96,22,k,3.5); c.P('M-30 2 L-32 -56 L-10 -56',None,k,3.5); c.B(-19,-56,12,17,k); c.pop(); im=over(im,c)
    if K:
        lx,ly=379,795; x,y=XY(); d2=(x-lx)**2+(y-ly)**2; im=im+(np.exp(-d2/22)*1.6+np.exp(-d2/260)*.9+np.exp(-d2/5200)*.16)[...,None]*hx('#ffa63c'); im=np.clip(im,0,9)**.82*1.15; im=bloom(im,.6,.35,(6,30,90))
    return grain(vig(np.clip(im,0,1),.45 if K else .1),.045 if K else .02)

def dieselpunk(K):
    im=gl('''
    float riv(vec2 u,vec2 s){vec2 f=abs(fract(u/s)-.5)*s;vec2 e=s*.5-f;float seam=S(.012,.004,min(e.x,e.y));vec2 g=mod(u,.105)-.0525;float r=0.;if(e.x<.085&&e.x>.02)r=S(.026,.016,length(vec2(e.x-.052,g.y)));if(e.y<.085&&e.y>.02)r=max(r,S(.026,.016,length(vec2(g.x,e.y-.052))));return (r*1.-seam*1.4)*K;}
    float sup(vec3 p,vec3 r,float n){p=abs(p/r);return (pow(pow(p.x,n)+pow(p.y,n)+pow(p.z,n),1./n)-1.)*min(r.x,min(r.y,r.z));}
    float loco(vec3 p,out float m){m=1.;vec3 q=p-vec3(0,2.15,9.6);float z=max(-(q.z+0.),0.);float d=sup(vec3(q.x,q.y,min(q.z,0.)),vec3(1.62,1.95,3.9),2.7);d=max(d,q.z-16.);
      float sk=box(p-vec3(0,.62,7.4),vec3(1.75,.46,2.4))-.12;sk=max(sk,-(p.z*.35+p.y*1.-3.05+abs(p.x)*.45));d=smin(d,sk,.22);
      float fin=max(box(vec3(p.x,p.y-3.35,p.z-8.3),vec3(.075,1.1,2.6)),-(p.y*.9+p.z*.62-7.1));d=smin(d,fin,.14);
      vec3 l=p-vec3(0,2.72,5.98);float hl=max(length(l.xy)-.47,abs(l.z+.12)-.52);hl=max(hl,-max(length(l.xy)-.38,-(l.z+.45)-.0+ -.12));if(hl<d){d=hl;m=2.;}
      for(int i=0;i<5;i++){float f=float(i);float g=abs(p.y-(1.18+f*.20));float b=max(g-.035,abs(length(vec2(q.x/1.62,0.)))-.93);b=max(b,-(d+.07));if(K>.5){d=max(d,-max(g-.032,-(d+.09)));}}
      float bu=min(length(vec2(abs(p.x)-1.05,p.y-.72))-.23,9.);bu=max(bu,abs(p.z-5.15)-.16);bu=min(bu,max(length(vec2(abs(p.x)-1.05,p.y-.72))-.10,abs(p.z-5.6)-.5));if(bu<d){d=bu;m=3.;}return d;}
    float ship(vec3 p){vec3 q=p-vec3(-5.2,17.4,27.);q.xz=rot(-.42)*q.xz;q.xy=rot(-.04)*q.xy;float a=atan(q.y,q.z);float r=length(q.yz);float L=q.x/11.5;float R_=2.75*pow(max(1.-L*L*(L>0.?1.:.94),0.),.56);float d=(r-R_*(1.-.018*K*abs(cos(a*9.))))*.62;d=max(d,abs(q.x)-11.6);float f1=max(abs(q.z)-.07,0.);float fi=max(max(abs(q.z)-.07,abs(q.y)-3.1),max(q.x-11.3,-(q.x-7.6)-.0+abs(q.y)*.42));float f2=max(max(abs(q.y)-.07,abs(q.z)-3.1),max(q.x-11.3,-(q.x-7.6)+abs(q.z)*.42));d=min(d,min(fi,f2));d=min(d,box(q-vec3(-3.2,-3.05,0),vec3(1.7,.36,.42))-.12);return d;}
    float tow(vec3 p,out float id){float d=9e9;id=0.;for(int i=0;i<8;i++){float f=float(i);float s=mod(f,2.)<.5?-1.:1.;float x=s*(7.2+3.1*h1(f)+floor(f*.5)*2.3),z=20.+floor(f*.5)*8.;float H=11.+12.*h1(f+3.)+floor(f*.5)*4.;vec3 q=p-vec3(x,0,z);float e=box(q-vec3(0,H*.32,0),vec3(2.9,H*.32,2.9));e=min(e,box(q-vec3(0,H*.5,0),vec3(2.1,H*.5,2.1)));e=min(e,box(q-vec3(0,H*.62,0),vec3(1.25,H*.62,1.25)));e=min(e,box(q-vec3(0,H*.75,0),vec3(.16,H*.75,.16)));if(e<d){d=e;id=f;}}return d;}
    float mp(vec3 p,out float m){float m2,id;float d=loco(p,m2);m=m2;float s=ship(p);if(s<d){d=s;m=4.;}float t=tow(p,id);if(t<d){d=t;m=5.;}float g=p.y+.0;if(g<d){d=g;m=6.;}float r=box(vec3(abs(p.x)-1.0,p.y-.08,p.z),vec3(.06,.09,90.));if(r<d){d=r;m=7.;}return d;}
    vec3 img(vec2 p){vec3 ro=vec3(.0,.92,.6),rd=normalize(vec3(p.x*.66+.0,p.y*.66+.30,1.));float t=.1,d,m;for(int i=0;i<170;i++){d=mp(ro+rd*t,m);if(d<.0009*t||t>75.)break;t+=d*.78;}
      vec3 fog=mix(vec3(.50,.36,.20),vec3(.235,.205,.155),S(-.02,.62,rd.y));fog*=.75+.5*fbm(rd.xy*vec2(3.,5.)+vec2(0.,2.));vec3 c=fog;if(t<75.){vec3 q=ro+rd*t;vec2 e=vec2(.002+.0006*t,0);float k,x_=mp(q,k);vec3 n=normalize(vec3(mp(q+e.xyy,k)-x_,mp(q+e.yxy,k)-x_,mp(q+e.yyx,k)-x_));
          vec3 al=vec3(.17,.175,.16);float sp=30.,ks=.5;if(m<1.5||m==3.){vec2 u=abs(n.z)>.6?q.xy:(abs(n.x)>.6?q.zy:q.xz);float r=riv(u+vec2(.0,.1),vec2(.86,.74));float r2=riv(u+vec2(.012,.112),vec2(.86,.74));n=normalize(n+vec3(r-r2,r-r2,0.)*.9);al=mix(vec3(.15,.165,.145),vec3(.24,.235,.20),fbm(u*3.));al=mix(al,vec3(.22,.12,.06),.65*S(.55,.75,fbm(u*vec2(5.,1.3)+3.)));al*=1.+.35*min(r,0.);if(m==3.)al=vec3(.12);ks=.9;sp=38.;
            float st=max(abs(q.y-2.02)-.045,0.);if(K>.5&&abs(q.y-2.02)<.05&&q.z<9.)al=vec3(.55,.40,.16);}
          if(m==2.){al=vec3(.30,.25,.15);ks=1.2;}if(m==4.){vec3 w=q-vec3(-5.2,17.4,27.);w.xz=rot(-.42)*w.xz;float a=atan(w.y,w.z);al=mix(vec3(.26,.25,.22),vec3(.34,.32,.27),fbm(vec2(w.x*1.,a*3.)));float se=S(.06,.02,abs(fract(w.x*.62)-.5)-.0);al*=1.-.4*K*S(.47,.5,abs(fract(w.x*.62)-.5));ks=.3;}
          if(m==5.){al=vec3(.16,.155,.14)*(.6+.7*fbm(q.xy*.9+q.z));vec2 u=abs(n.x)>.5?q.zy:q.xy;vec2 g=vec2(fract(u.x*1.9),fract(u.y*1.15));float w=step(.28,g.x)*step(g.x,.72)*step(.2,g.y)*step(g.y,.75);al*=1.-.5*w;al+=w*step(.80,h2(floor(u*vec2(1.9,1.15))+q.z*0.))*vec3(1.3,.75,.28)*.55;ks=.1;}
          if(m==6.){al=vec3(.10,.085,.065)*(.5+1.*fbm(q.xz*6.));al*=.6+.6*step(.5,fract(q.z*1.5))*step(abs(q.x),1.6);ks=.25;}if(m==7.){al=vec3(.4,.36,.28);ks=1.6;}
          vec3 L1=normalize(vec3(-.75,.62,-.28)),L2=normalize(vec3(.95,.18,.30));float ao=clamp(.35+.65*mp(q+n*.35,k)/.35,0.,1.);float d1=max(dot(n,L1),0.),d2=max(dot(n,L2),0.);c=al*(vec3(.62,.66,.66)*d1*1.5+vec3(1.4,.72,.26)*d2*1.7+vec3(.20,.18,.14)*(.6+.4*n.y))*ao;c+=ks*(vec3(.75,.80,.80)*pow(max(dot(reflect(rd,n),L1),0.),sp)*.7+vec3(1.4,.7,.25)*pow(max(dot(reflect(rd,n),L2),0.),sp)*.8)*ao;
          if(m==2.&&length(q.xy-vec2(0,2.72))<.375)c=vec3(3.4,2.7,1.5);if(m==4.)c=c*.42+al*vec3(1.3,.8,.35)*max(-n.y,0.)*.5;c=mix(c,fog,1.-exp(-max(t-6.,0.)*(m==4.?.010:.028)));}
      {vec3 hp=vec3(0,2.72,5.35)-ro;float b=dot(hp,rd);float h=length(hp-rd*b);if(t>b-.6)c+=vec3(1.25,.86,.42)*(.034/(h*h+.02)+.10/(h+.12));else c+=vec3(1.25,.86,.42)*.05/(h+.2);}return c;}''',K=K,aa=2)
    # searchlights
    b=Cv()
    for x,y,a,w,k in((120,820,-1.16,.055,.75),(790,800,-1.98,.06,.8),(660,770,-1.30,.042,.55),(255,780,-1.80,.045,.5)):
        L_=1350; p0=(x,y); b.poly([p0,(x+math.cos(a-w)*L_,y+math.sin(a-w)*L_),(x+math.cos(a+w)*L_,y+math.sin(a+w)*L_)],b.lg(x,y,x+math.cos(a)*L_,y+math.sin(a)*L_,(0,'#ffe2a8',.55*k),(.5,'#e8c88a',.20*k),(1,'#c8a870',.04*k)))
    bm=blur(b.arr()[0],5); y=XY()[1]; im=im+bm*sst(860,640,y)[...,None]*.75
    s=noise(3.2,6,41,ax=1.,ay=1.4); s2=noise(7,5,42); x=XY()[0]
    for sx,k in((-1,1.),(1,.9)):   # steam
        m=np.clip((s*.7+s2*.3-.40)*3.2,0,1)*np.exp(-(((x-450)*sx-330-(1060-y)*.16)/150)**2)*sst(560,900,y)*sst(1125,1040,y)*k; im=im*(1-m[...,None]*.75)+hx('#b59a72')*m[...,None]*.55
    im=aces(im*1.25); im=sat(im,.80)*np.array([1.03,1.0,.92],np.float32); im=bloom(im,.72,.50,(8,30,100)); return grain(vig(np.clip(con(im,1.06,.42),0,1),.48),.05)
def arch(c,x,y,w,h,f=None,k=None,lw=2,a=1.):   # pointed gothic arch, x=centre y=foot
    c.P(f'M{x-w/2} {y} L{x-w/2} {y-h+w*.86} Q{x-w/2} {y-h+w*.25} {x} {y-h} Q{x+w/2} {y-h+w*.25} {x+w/2} {y-h+w*.86} L{x+w/2} {y}Z',f,k,lw,a)
def spire(c,x,y,w,h,col,r=None):
    c.poly([(x-w/2,y),(x-w/2,y-h*.42),(x,y-h),(x+w/2,y-h*.42),(x+w/2,y)],col)
    for i in range(5):
        u=.12+i*.17; px=w/2*(1-u); py=y-h*.42-(h*.58)*u
        for s in(-1,1): c.P(f'M{x+s*px} {py} q{s*w*.16} {-w*.02} {s*w*.18} {-w*.20} q{-s*w*.14} {w*.04} {-s*w*.2} {-w*.06}Z',col)
    c.L(x,y-h+4,x,y-h-w*.5,col,max(1.4,w*.05)); c.L(x-w*.14,y-h-w*.30,x+w*.14,y-h-w*.30,col,max(1.4,w*.05))
def grimdark(K):
    x,y=XY(); n=noise(2.4,6,51,ax=.9,ay=1.6); n2_=noise(6,5,52)
    f=np.clip((n*.75+n2_*.35-.30)*2.0,0,1); up=sst(1125,180,y); glow=np.exp(-(((x-450)/420)**2+((y-640)/330)**2)); sm=flat('#0c0708'); 
    im=sm+hx('#7c1d0a')*(f*(1-up*.75))[...,None]*.95+hx('#ff6a1c')*(glow**1.4*(.55+.75*f))[...,None]*1.05+hx('#ffc25a')*(np.exp(-(((x-450)/190)**2+((y-700)/210)**2))*(.6+.6*f))[...,None]*.8
    if not K: im=grad([(0,'#8d939a'),(.6,'#b9bcbd'),(1,'#a8a6a0')])*(.85+.3*n[...,None])
    fog=blur(im,30)
    def cath(c,cx,base,sc,col):
        for dx,w,h in((-250,58,330),(250,58,330),(-176,74,470),(176,74,470),(-100,60,400),(100,60,400)): spire(c,cx+dx*sc,base,w*sc,h*sc,col)
        c.B(cx-280*sc,base-190*sc,560*sc,200*sc,col); c.poly([(cx-112*sc,base-180*sc),(cx,base-400*sc),(cx+112*sc,base-180*sc)],col); spire(c,cx,base-200*sc,64*sc,470*sc,col)
        for s in(-1,1):
            for i in range(3): c.P(f'M{cx+s*(280+i*52)*sc} {base} L{cx+s*(280+i*52)*sc} {base-(170-i*34)*sc} q{-s*26*sc} {-34*sc} {-s*52*sc} {-30*sc} l0 {12*sc} q{s*24*sc} 0 {s*36*sc} {26*sc} L{cx+s*(268+i*52)*sc} {base}Z',col)
        c.c.set_operator(cairo.OPERATOR_DEST_OUT); c.O(cx,base-232*sc,50*sc,'#fff'); [arch(c,cx+d*sc,base-40*sc,24*sc,112*sc,'#fff') for d in(-230,-176,-110,110,176,230)]; arch(c,cx,base+6,84*sc,140*sc,'#fff'); c.c.set_operator(cairo.OPERATOR_OVER)
        for i in range(12): a=i*math.pi/6; c.L(cx,base-232*sc,cx+math.cos(a)*50*sc,base-232*sc+math.sin(a)*50*sc,col,3*sc)
        c.O(cx,base-232*sc,16*sc,None,col,3*sc); c.O(cx,base-232*sc,34*sc,None,col,2.4*sc); c.L(cx,base-120*sc,cx,base,col,4*sc)
        for d in(-230,-176,-110,110,176,230): c.L(cx+d*sc,base-150*sc,cx+d*sc,base-40*sc,col,2.2*sc)
    c=Cv(); cath(c,450,800,1.34,'#170a08' if K else '#54575a'); im=layer(im,c,fog,.16 if K else .25,.3,4,[(0,1,'#ff7a2a',1.2)] if K else None)
    if K: g=np.exp(-(((x-450)/430)**2+((y-850)/90)**2))*(.5+.7*n2_); im=im+hx('#ff5a14')*g[...,None]*.60
    r=random.Random(8); c=Cv(); col='#0f0606' if K else '#3f3d3b'
    for i in range(84):
        px=r.uniform(-10,910); 
        if abs(px-450)<120: continue
        by=940+r.uniform(-14,36); h=r.uniform(90,210); t=r.uniform(-.14,.14); c.L(px,by,px+h*t,by-h,col,2.6); q=r.random(); ex,ey=px+h*t,by-h
        if q<.4: c.P(f'M{ex-4} {ey+4} L{ex+h*t*.12} {ey-26} L{ex+4} {ey+4}Z',col)
        elif q<.6: c.P(f'M{ex} {ey+6} q22 -6 30 -24 q4 24 -8 38 q-12 8 -22 2Z',col)
        elif q<.72: c.P(f'M{ex} {ey+4} l{r.choice((-1,1))*44} 12 l-8 14 l10 16 l-46 -4Z',col)
        c.O(px+r.uniform(-9,9),by+2,9,col); c.P(f'M{px-16} {by+60} Q{px-18} {by+8} {px} {by+6} Q{px+18} {by+8} {px+16} {by+60}Z',col)
    c.B(0,968,900,160,col); im=layer(im,c,fog,.10 if K else .1,0,1,[(0,1,'#ff8a3a',.9)] if K else None)
    # the knight: plates painted back to front, each one only an edge of light
    c=Cv(); e='#ff9a4a' if K else '#e8e8e6'; d0,d1=('#0a0708','#2a1f1e') if K else ('#5d6064','#a7abae'); go='#8a5a22' if K else '#b98f3a'
    def pl(d,w=2.6,f=None,ea=.9): c.P(d,f or c.lg(330,0,570,0,(0,d1),(.35,d0),(.65,d0),(1,d1)),e,w,1.) if 0 else (c.P(d,f or c.lg(320,0,580,0,(0,d1),(.32,d0),(.68,d0),(1,d1))),c.P(d,None,c.lg(310,0,590,0,(0,e),(.26,d0),(.74,d0),(1,e)),w,ea))
    pl('M330 560 C260 640 214 800 168 1010 L196 998 L210 1050 L246 1012 L268 1084 L306 1022 L330 1100 L372 1030 L450 1075 L528 1030 L566 1102 L594 1022 L630 1086 L654 1012 L688 1052 L704 998 L732 1010 C686 800 640 640 570 560Z',3,c.lg(170,0,730,0,(0,'#3a0d0c' if K else '#7a2b2b'),(.5,'#120506' if K else '#4a1c1c'),(1,'#3a0d0c' if K else '#7a2b2b')))
    for s in(1,-1):
        c.push(450 if s==1 else 450,0); c.c.scale(s,1)
        g=lambda d,w=2.4,f=None: (c.P(d,f or c.lg(0,0,150,0,(0,d0),(.6,d0),(1,d1))),c.P(d,None,c.lg(30,0,140,0,(0,d0),(1,e)),w))
        g('M14 800 L74 800 L84 900 L72 1010 L92 1048 L20 1048 L26 1000 L12 900Z'); g('M16 892 Q52 872 82 894 L78 930 Q50 944 22 930Z'); g('M10 770 L92 770 L104 846 L60 872 L14 850Z'); g('M100 600 L142 612 L150 700 L112 752 L84 742 L96 690Z'); g('M86 736 L118 744 L70 800 L34 800 L30 772Z')
        g('M56 566 C96 520 168 536 184 604 C190 640 176 664 160 676 C150 640 120 616 60 616Z',3); g('M70 592 C104 576 150 590 166 640 M76 608 C104 600 134 612 150 650',2)
        c.P('M92 544 L112 470 L118 540Z M130 546 L166 486 L152 560Z M164 576 L214 546 L178 606Z',d0,e,1.6,1.)
        c.pop()
    pl('M372 580 L528 580 L520 700 L498 778 L402 778 L380 700Z'); c.P('M450 590 L450 776 M392 640 Q450 676 508 640 M398 690 Q450 722 502 690 M404 736 Q450 762 496 736',None,d1,2.4); pl('M396 566 Q450 600 504 566 L496 606 Q450 634 404 606Z',2)
    c.P('M450 628 l16 24 l-16 34 l-16 -34Z',go); c.O(450,652,6,'#ffb13a' if K else '#f0d890')
    pl('M404 566 L396 486 C396 436 420 412 450 408 C480 412 504 436 504 486 L496 566 L450 584Z',2.8); c.P('M402 492 L446 506 L446 516 L404 506Z M498 492 L454 506 L454 516 L496 506Z','#000000'); c.P('M450 410 L450 580',None,d1,3); 
    for i in range(5): c.L(420,528+i*9,440,532+i*9,'#000000',2.6); c.L(480,528+i*9,460,532+i*9,'#000000',2.6)
    for s in(-1,1): c.P(f'M{450+s*40} 440 C{450+s*84} 420 {450+s*96} 380 {450+s*92} 318 C{450+s*76} 366 {450+s*56} 388 {450+s*26} 416Z',d0,e,2.2); 
    for i,h in((-2,40),(-1,58),(0,82),(1,58),(2,40)): c.P(f'M{450+i*15-7} 420 L{450+i*17} {420-h} L{450+i*15+7} 420Z',d0,e,1.6)
    if K: [c.L(450+s*a,502+abs(a)*-.0+b,450+s*(a+26),502+b-5,'#ff5a1c',4) for s in(-1,1) for a,b in((10,7),)]
    pl('M434 790 L466 790 L462 1092 L450 1124 L438 1092Z',2.4,c.lg(434,0,466,0,(0,'#1a1515' if K else '#d7dadc'),(.48,'#4a3a34' if K else '#ffffff'),(.52,'#0f0b0b' if K else '#9aa0a4'),(1,'#241b1a' if K else '#c8ccd0'))); c.P('M350 782 Q450 758 550 782 L554 800 Q450 780 346 800Z',go,e,1.8); c.B(441,722,18,60,'#1a0f0a'); c.O(450,714,15,go,e,1.8)
    c.P('M416 752 q34 -16 68 0 l-4 22 q-30 -10 -60 0Z',d0,e,2); im=over(im,c)
    c=Cv(); r=random.Random(3)
    for i in range(48): # what he is standing on
        px,py,s=r.uniform(-10,910),r.uniform(1064,1130),r.uniform(16,27); k=r.uniform(.28,.55)*(.8 if K else 1.4); cc=(k,k*.86,k*.70); t=r.uniform(-.6,.6); c.push(px,py,t); c.O(0,-s*.2,s*.62,cc,ry=s*.58); c.B(-s*.34,s*.12,s*.68,s*.42,cc,r=4); [c.O(u*s*.25,-s*.1,s*.17,'#080405') for u in(-1,1)]; c.P(f'M0 {s*.08} l{-s*.08} {s*.14} l{s*.16} 0Z','#080405'); [c.L(u*s*.11,s*.34,u*s*.11,s*.52,'#080405',1.4) for u in(-2,-1,0,1,2)]; c.pop()
    im=over(im,c)
    if K:
        c=Cv(); 
        for i in range(420): px,py=r.uniform(0,900),r.uniform(0,1125); s=r.uniform(.6,2.6)*(1.2 if r.random()<.15 else .7); a=r.uniform(-1.9,-1.2); l=r.uniform(1,9)*s; c.L(px,py,px+math.cos(a)*l,py+math.sin(a)*l,r.choice(('#ff8a2a','#ffb84a','#ff5a1a')),s,r.uniform(.4,1))
        q=c.arr()[0]; im=im+q*1.2+blur(q,5)*1.4; ash=noise(2,4,9,ax=1.5,ay=1); im=im*(.80+.34*ash[...,None]); im=bloom(im,.62,.50,(6,26,90))
    return grain(vig(np.clip(con(im,1.08,.4),0,1),.5 if K else .1),.045)
def gothic(K):
    x,y=XY(); n=noise(2.,6,61,ax=.8,ay=2.6); mx,my=560,330; d=np.hypot(x-mx,y-my)
    if K: im=grad([(0,'#070a1e'),(.42,'#18224a'),(.66,'#42507e'),(1,'#1a2140')]); im=im+hx('#b9c8f0')*(np.exp(-d/210)*.60)[...,None]; cl=np.clip((n-.44)*3.4,0,1); im=im*(1-cl[...,None]*.5)+hx('#8f9fd0')*(cl*np.exp(-d/330))[...,None]*.75; m=sst(171,168,d); cr=noise(5,5,62); moon=hx('#f2f1dc')*(.80+.30*(cr-.35))[...,None]; im=im*(1-m[...,None])+moon*m[...,None]; im=im*(1-(cl*m*.55)[...,None])+hx('#5a6699')*(cl*m*.45)[...,None]
    else: im=grad([(0,'#9fa8ad'),(.6,'#c9cdcd'),(1,'#b5b8b4')])*(.9+.2*n[...,None])
    fog=blur(im,60); rim=[(.2,-1,'#b9ccff',1.0)] if K else None; kc='#0b0f24' if K else '#6b7276'
    c=Cv(); c.curve([(-30,800),(120,690),(260,640),(360,560),(430,520),(560,505),(660,520),(740,600),(840,700),(930,760),(930,1200),(-30,1200)],kc,close=True); 
    r=random.Random(5); 
    for i in range(60): a,b=r.uniform(300,800),r.uniform(530,760); c.poly([(a,b),(a+r.uniform(-30,30),b-r.uniform(20,50)),(a+r.uniform(30,60),b+r.uniform(10,40))],kc)
    im=layer(im,c,fog,.34 if K else .35,.2,6,rim)
    c=Cv(); k='#070a1a' if K else '#4f565a'
    def tower(tx_,by,w,h,sp):
        c.B(tx_-w/2,by-h,w,h+60,k); c.poly([(tx_-w*.66,by-h),(tx_,by-h-sp),(tx_+w*.66,by-h)],k); [c.B(tx_-w*.62+i*w*.275,by-h-7,w*.14,12,k) for i in range(5)]; c.L(tx_,by-h-sp+3,tx_,by-h-sp-24,k,2.2); c.P(f'M{tx_} {by-h-sp-22} l22 6 l-22 7Z',k)
    for a in((392,580,44,120,96),(446,560,58,196,132),(520,548,74,170,104),(590,545,52,290,170),(652,552,64,150,100),(712,590,42,118,92),(552,548,30,232,120)): tower(*a)
    c.B(380,520,340,120,k); [c.B(384+i*23,510,13,14,k) for i in range(15)]; c.P('M300 660 Q340 600 392 590 L392 640 L320 690Z',k); arch(c,534,640,40,74,'#02030a' if K else '#2a2f33')
    im=layer(im,c,fog,.14 if K else .15,0,1,rim)
    W_=Cv()
    for a,b,w,h in((446,420,12,26),(446,480,12,26),(520,440,13,30),(590,320,11,28),(590,380,11,28),(652,450,12,26),(500,600,11,24),(572,600,11,24),(392,500,10,20),(636,604,11,22)): arch(W_,a,b,w,h,'#ffb24a' if K else '#d8d5c8')
    a=W_.arr()[0]; im=im*(1-W_.arr()[1][...,None])+a*1.15+(blur(a,7)*1.1+blur(a,26)*.9 if K else 0)
    if K:
        for yy,s,k_ in((640,1,.75),(760,2,.85),(900,3,.7)): m=np.clip((noise(1.6,5,70+s,ax=.8,ay=5)-.30)*2.0,0,1)*np.exp(-((y-yy)/70)**2)*k_; im=im*(1-m[...,None])+hx('#8ea0d4')*m[...,None]*.72
    c=Cv(); k='#04060f' if K else '#33383a'; r=random.Random(21)
    c.curve([(-20,960),(140,930),(330,968),(520,948),(720,972),(930,930),(930,1180),(-20,1180)],k,close=True)
    c.P('M96 1130 C104 1010 84 900 110 800 C120 740 108 700 120 640 L150 640 C146 720 152 760 150 810 C152 900 160 1020 190 1130Z',k); twig(c,132,660,118,-1.95,8,k,17,r,.52,.76); twig(c,136,650,124,-1.05,8,k,16,r,.50,.76); twig(c,120,760,80,-2.7,6,k,9,r,.5,.74); twig(c,146,790,90,-.45,6,k,9,r,.5,.74)
    for gx,gy,w,h,t,s in((330,1010,66,104,-.10,0),(440,1030,60,86,.07,1),(580,1014,72,128,.03,2),(716,1030,62,92,-.08,0),(820,1008,66,116,.10,2)):
        c.push(gx,gy,t)
        if s==0: arch(c,0,40,w,h+40,k)
        elif s==1: c.B(-w/2,-h,w,h+40,k,r=8)
        else: c.B(-w*.14,-h,w*.28,h+40,k); c.B(-w*.46,-h*.72,w*.92,w*.26,k); c.O(0,-h*.72+w*.13,w*.30,None,k,6)
        c.pop()
    for i in range(27): gx=-10+i*36; c.L(gx,1140,gx,1034,k,6.5); c.P(f'M{gx-8} 1040 L{gx} 1006 L{gx+8} 1040Z',k)
    c.L(-10,1060,910,1060,k,6); c.L(-10,1108,910,1108,k,6)
    c.push(580,888); c.P('M-20 2 C-22 -16 -8 -26 8 -28 C12 -40 24 -42 30 -34 L46 -30 L30 -26 C28 -8 14 2 2 4 L-34 18Z',k); c.pop()
    for a,b,s in((250,250,15),(330,200,11),(700,170,13),(760,250,9),(640,130,8),(400,300,8)): c.P(f'M{a-s*2} {b-s*.5} Q{a-s*1.3} {b-s*1.1} {a-s*.5} {b-s*.2} L{a-s*.2} {b-s*.5} L{a} {b-s*.1} L{a+s*.2} {b-s*.5} L{a+s*.5} {b-s*.2} Q{a+s*1.3} {b-s*1.1} {a+s*2} {b-s*.5} Q{a+s*1.2} {b-s*.2} {a+s*.7} {b+s*.35} Q{a+s*.3} {b+s*.1} {a} {b+s*.6} Q{a-s*.3} {b+s*.1} {a-s*.7} {b+s*.35} Q{a-s*1.2} {b-s*.2} {a-s*2} {b-s*.5}Z','#060918' if K else '#33383a')
    im=layer(im,c,fog,.0,0,1,[(.3,-1,'#9db4ff',.75)] if K else None)
    if K: im=bloom(im,.74,.40,(8,34,110))
    return grain(vig(np.clip(con(im,1.05,.42),0,1),.42 if K else .1),.035)
M=dict(wasteland=wasteland,overgrown=overgrown,dieselpunk=dieselpunk,grimdark=grimdark,cosmic=cosmic,biomech=biomech,concrete=concrete,gothic=gothic)
if __name__=='__main__': cli(M)
