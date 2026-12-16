from after import *
def symmetry(K):
    P=lambda c_,d: c_; c=Cv(bg='#f7c9c0'); c.B(0,0,900,1125,c.lg(0,0,0,700,(0,'#9fd0cf'),(1,'#f6e0c8')))
    for p,f in((((0,470),(90,380),(170,430),(290,280),(450,170),(610,280),(730,430),(810,380),(900,470),(900,760),(0,760)),'#c9b7cf'),(((0,560),(120,470),(260,540),(450,330),(640,540),(780,470),(900,560),(900,800),(0,800)),'#a894b8')): c.poly(p,f)
    for s in(-1,1): c.poly([(450,170),(450+s*64,212),(450+s*30,226),(450+s*52,262),(450,236)],'#fff6ee')
    W2='#f3a9a9'; wh='#fff3e4'; mi='#7fb8ac'; dk='#7a2f46'; ye='#f2c14b'
    c.B(70,470,760,420,W2); c.poly([(40,472),(120,392),(780,392),(860,472)],'#c9566a'); c.B(40,468,820,16,wh); [c.L(60+i*26,470,136+i*21.2,394,'#a83f56',3) for i in range(31)]
    c.B(330,330,240,150,W2); c.poly([(306,334),(450,242),(594,334)],'#c9566a'); c.B(306,330,288,13,wh); c.O(450,398,46,wh,dk,6); [c.L(450+math.sin(i*math.pi/6)*36,398-math.cos(i*math.pi/6)*36,450+math.sin(i*math.pi/6)*41,398-math.cos(i*math.pi/6)*41,dk,4) for i in range(12)]; c.L(450,398,450,368,dk,5); c.L(450,398,472,410,dk,5); c.O(450,398,5,dk); c.L(450,242,450,196,dk,5); c.P('M450 198 L494 210 L450 224Z','#e8593a')
    def win(x,y,w,h):
        c.B(x-w/2-8,y-8,w+16,h+16,wh); c.B(x-w/2,y,w,h,'#4b6f86'); c.B(x-w/2,y,w,h*.5,'#6f97aa'); c.L(x,y,x,y+h,wh,5); c.L(x-w/2,y+h/2,x+w/2,y+h/2,wh,5); c.B(x-w/2-15,y+h+8,w+30,10,wh); c.P(f'M{x-w/2} {y} Q{x-w*.12} {y+h*.30} {x-w/2} {y+h*.78}Z',ye); c.P(f'M{x+w/2} {y} Q{x+w*.12} {y+h*.30} {x+w/2} {y+h*.78}Z',ye)
        for s in(-1,1): c.B(x+s*(w/2+23)-13,y-4,26,h+8,mi); [c.L(x+s*(w/2+23)-9,y+8+j*13,x+s*(w/2+23)+9,y+8+j*13,'#5d9a8e',4) for j in range(int(h/13)-1)]
    for x in(158,284,616,742): win(x,596,58,124)
    c.B(376,560,148,330,wh); arch(c,450,890,126,300,dk); 
    for s in(-1,1): c.B(450+(2 if s==1 else -58),662,56,228,mi); c.B(450+(12 if s==1 else -48),676,36,80,'#5d9a8e'); c.B(450+(12 if s==1 else -48),776,36,100,'#5d9a8e'); c.O(450+s*10,790,4.5,ye)
    c.P('M390 654 A60 60 0 0 0 0 0' if 0 else 'M392 656 Q396 596 450 592 Q504 596 508 656Z',ye); [c.L(450,656,450+math.cos(a)*56,656-math.sin(a)*60,wh,4) for a in np.linspace(.35,2.79,5)]
    # the sign: yellow board, three scripts, as on every Indian platform
    c.B(252,496,396,82,dk,r=4); c.B(257,501,386,72,ye,r=3); c.text('कहीं नहीं',450,522,'khand-devanagari-700-normal',42,'#2a1420',1,0,'m'); c.text('KAHIN NAHIN',450,556,'oswald-latin-700',23,'#2a1420',1,4,'m')
    for s in(-1,1):
        x=450+s*346; c.B(x-5,560,10,330,dk); c.P(f'M{x-22} 560 L{x-14} 506 L{x+14} 506 L{x+22} 560Z','#fff0b8',dk,5); c.O(x,500,9,dk); c.B(x-14,880,28,14,dk)
        x=450+s*230; c.B(x-92,812,184,11,'#8a4a34'); c.B(x-92,784,184,9,'#8a4a34'); [c.B(x+q*76-5,784,10,104,'#5c2f24') for q in(-1,1)]
        x=450+s*118; c.P(f'M{x-25} 840 L{x+25} 840 L{x+18} 892 L{x-18} 892Z','#e8593a'); c.O(x,812,33,'#3f7d6d'); c.O(x-9,802,20,'#5c9c86'); 
        x=450+s*398; c.poly([(x-40,892),(x,610),(x+40,892)],'#3f7d6d'); c.poly([(x-33,800),(x,560),(x+33,800)],'#4f8f7c')
    c.B(0,888,900,52,wh); c.B(0,900,900,5,'#e2a0a0'); c.B(0,938,900,187,'#e0a35c'); c.B(0,938,900,10,'#b97a3f')
    for i in range(19): c.poly([(450+(i-9)*62,950),(450+(i-9)*62+30,950),(450+(i-9)*88+38,1060),(450+(i-9)*88-8,1060)],'#7a4a34')
    c.B(0,972,900,9,'#8f98a0'); c.B(0,970,900,3,'#dfe6ea'); c.B(0,1030,900,13,'#8f98a0'); c.B(0,1027,900,4,'#dfe6ea')
    # the stationmaster, dead centre, with one flag in each hand
    u='#5a3a8a'; c.push(450,892); c.P('M-17 0 L-19 -74 L19 -74 L17 0 L3 0 L0 -62 L-3 0Z',u); c.P('M-25 -68 L-27 -146 Q0 -160 27 -146 L25 -68Z',u); [c.O(q,-132+j*17,2.8,ye) for q in(-7,7) for j in range(4)]; c.B(-27,-82,54,7,ye); 
    for s in(-1,1): c.P(f'M{s*24} -142 L{s*58} -108 L{s*50} -98 L{s*20} -122Z',u); c.O(s*57,-104,7,'#b87a58'); c.L(s*57,-96,s*57,-186,'#6b4a34',4); c.P(f'M{s*57} -186 L{s*112} -176 L{s*57} -150Z','#2f9a5a' if s==1 else '#d8322a')
    c.O(0,-172,19,'#b87a58'); c.P('M-20 -182 L20 -182 L24 -204 Q0 -214 -24 -204Z',u); c.P('M-22 -180 Q0 -172 22 -180 L20 -186 L-20 -186Z','#2a1420'); c.B(-20,-190,40,6,ye); c.P('M-11 -164 Q0 -158 11 -164 Q6 -154 0 -160 Q-6 -154 -11 -164Z','#2a1a14'); c.O(-7,-173,2.2,'#2a1a14'); c.O(7,-173,2.2,'#2a1a14'); c.pop()
    if K: c.text('Chapter Three',450,78,'jost-latin-700',60,dk,1,0,'m'); c.text('IN WHICH NO TRAIN ARRIVES',450,128,'jost-latin-600',24,dk,1,4,'m')
    im=c.rgb(); g=noise(220,2,4); im=im*(.965+.07*g[...,None]); sh=XY()[1]; im=im*(1-.16*np.exp(-((sh-492)/13)**2)*((XY()[0]>70)&(XY()[0]<830)))[...,None]
    if not K: im=persp(im,[[-260,-90],[820,120],[980,1010],[-420,1330]]); m=persp(np.ones((H,W),np.float32),[[-260,-90],[820,120],[980,1010],[-420,1330]]); bg=grad([(0,'#b9c4c6'),(.62,'#cfcac0'),(.63,'#b09a7c'),(1,'#a08a70')]); im=im*m[...,None]+bg*(1-m[...,None]); im=sat(im,.75)
    else: im=im*np.array([1.02,.99,.93],np.float32)
    return grain(np.clip(im,0,1),.022)
def onepoint(K):
    im=gl('''
    vec3 carpet(vec2 q){vec2 p=q*vec2(1.6,2.6);vec3 nv=vec3(.020,.075,.095),mu=vec3(.86,.50,.10),cr=vec3(.90,.80,.62),co=vec3(.72,.16,.13);float best=-1.;vec3 c=nv;for(int j=2;j>=-1;j--){float r=floor(p.y)+float(j);float off=.5*mod(r,2.);float cx=floor(p.x-off+.5)+off;for(int i=-1;i<2;i++){vec2 d=vec2(p.x-cx-float(i),(p.y-r)*.5);float l=length(d);if(l<.5&&d.y>=0.){float k=l/.5;float a=atan(d.x,d.y);c=k>.90?cr:(k>.70?nv:(k>.62?mu:(k>.30?mix(co,nv,step(.0,sin(a*14.))*.75):mu)));}}}return c*(.80+.35*n2(q*90.));}
    vec3 img(vec2 p){float a=K>.5?0.:.36;vec3 ro=vec3(K>.5?0.:-.85,1.18,0.),rd=normalize(vec3(p.x*.86,p.y*.86,1.));rd.xz=rot(a)*rd.xz;if(K<.5)rd.xy=rot(.07)*rd.xy;rd.y+=1.3e-5;rd.x+=1.1e-5;vec3 b=vec3(1.5,0.,0.);float tx_=rd.x>0.?(1.5-ro.x)/rd.x:(-1.5-ro.x)/rd.x,ty=rd.y>0.?(2.75-ro.y)/rd.y:-ro.y/rd.y,tz=(26.-ro.z)/rd.z;if(tz<0.)tz=1e4;float t=min(tx_,min(ty,tz));vec3 q=ro+rd*t;vec3 c;vec3 n;float glo=0.;float spec=0.;
      if(t==tx_){n=vec3(-sign(rd.x),0,0);float z=mod(q.z,3.2)-1.6;float iz=floor(q.z/3.2);float y=q.y;c=mix(vec3(.80,.44,.38),vec3(.87,.53,.46),step(.5,fract(q.z*5.)));vec2 f=fract(vec2(q.z*5.,y*3.6))-.5;c=mix(c,vec3(.62,.24,.20),S(.16,.13,abs(f.x)+abs(f.y)*.7)*.7);if(y<.92){c=vec3(.95,.92,.86);vec2 w=vec2(mod(q.z,.8)-.4,y-.5);float d=abs(box2(w,vec2(.28,.28)));c*=1.-.35*S(.02,.0,d);}if(abs(y-.95)<.035)c=vec3(.98,.96,.90);if(y<.13)c=vec3(.9,.86,.78);if(y>2.62)c=vec3(.96,.93,.86);
        vec2 dr=vec2(z,y-1.03);float bd=box2(dr,vec2(.52,1.05));if(bd<.10)c=vec3(.97,.94,.88)*(1.-.3*S(.02,.0,abs(bd-.05)));if(bd<0.){c=vec3(.025,.20,.17);float p1=abs(box2(dr-vec2(0,.48),vec2(.33,.36))),p2=abs(box2(dr-vec2(0,-.48),vec2(.33,.36)));c*=1.-.5*S(.025,.0,min(p1,p2));c*=.85+.3*fbm(vec2(z*16.,y*1.5));if(length(dr-vec2(.40,-.04))<.035)c=vec3(1.,.8,.35);spec=.25;if(length((dr-vec2(0,.52))*vec2(1.,1.3))<.10)c=vec3(.9,.72,.32);}
        vec2 l=vec2(abs(z)-1.12,y-1.72);float ld=length(l*vec2(1.,.72));if(ld<.115){c=vec3(1.9,1.5,.85);glo=1.;}}
      else if(t==ty){if(rd.y<0.){n=vec3(0,1,0);c=carpet(q.xz);if(abs(q.x)>1.34)c=vec3(.015,.05,.06);}else{n=vec3(0,-1,0);c=vec3(.93,.90,.82);float z=mod(q.z,3.2)-1.6;float r=length(vec2(q.x,z));c*=1.-.2*S(.03,.0,abs(r-.62));if(r<.34){c=vec3(2.2,1.9,1.3);glo=1.;}}}
      else{n=vec3(0,0,-1);c=vec3(.84,.48,.42);vec2 w=vec2(q.x,q.y-1.15);float bd=box2(w,vec2(.80,1.16));if(bd<.12)c=vec3(.97,.94,.88);if(bd<0.){c=vec3(.03,.24,.20);c*=1.-.6*S(.03,.0,abs(w.x));float p1=abs(box2(vec2(abs(w.x)-.40,w.y-.45),vec2(.25,.45))),p2=abs(box2(vec2(abs(w.x)-.40,w.y+.55),vec2(.25,.40)));c*=1.-.45*S(.03,.0,min(p1,p2));}c*=1.1;}
      float L=.16;for(int i=0;i<9;i++){vec3 lp=vec3(0,2.55,float(i)*3.2+1.6)-q;float d=length(lp);L+=max(dot(n,lp/d),0.)*1.25/(.7+d*d);for(int s=-1;s<2;s+=2){for(int k=-1;k<2;k+=2){vec3 a2=vec3(float(s)*1.36,1.75,float(i)*3.2+1.6+float(k)*1.12)-q;float e=length(a2);L+=max(dot(n,a2/e),0.)*.14/(.10+e*e);}}}
      if(glo<.5)c*=L*vec3(1.12,.95,.74);if(t==ty&&rd.y<0.){c*=.9;}c=mix(c,vec3(.42,.20,.13),(1.-exp(-t*.022))*.45);
      // someone at the end of the corridor
      float tf=(21.5-ro.z)/rd.z;if(tf>0.&&tf<t){vec3 w=ro+rd*tf;vec2 u=vec2(w.x,w.y);float d=min(seg(u,vec2(-.10,0.),vec2(-.07,.82))-.075,seg(u,vec2(.10,0.),vec2(.07,.82))-.075);d=min(d,seg(u,vec2(0,.85),vec2(0,1.36))-.17);d=min(d,seg(u,vec2(-.23,1.36),vec2(-.27,.78))-.05);d=min(d,seg(u,vec2(.23,1.36),vec2(.27,.78))-.05);d=min(d,length(u-vec2(0,1.66))-.12);d=min(d,box2(u-vec2(.40,.28),vec2(.16,.20))-.02);d=min(d,box2(u-vec2(-.40,.22),vec2(.13,.16))-.02);if(d<0.)c=vec3(.02,.012,.02);}
      return c;}''',K=K,aa=3)
    im=aces(im*1.45); im=bloom(im,.78,.35,(6,24,70)); im=con(im,1.06,.45); return grain(vig(np.clip(im,0,1),.38),.03)
def tealorange(K):
    c=Cv(); x,y=XY(); r=random.Random(4); R=np.random.default_rng(2)
    im=grad([(0,'#03161f'),(.40,'#0b3a4a'),(.66,'#2f7f86'),(.74,'#7fb9ad'),(1,'#0a2a33')]); a=-.95; u=(x-520)*math.cos(a)+(y-250)*math.sin(a); v=-(x-520)*math.sin(a)+(y-250)*math.cos(a); n=noise(3.,6,91); mw=np.exp(-(v/105)**2)*(.35+1.1*np.clip(n-.32,0,1)); du=np.exp(-((v+14*np.sin(u/80))/26)**2)*np.clip((noise(5,6,92)-.40)*3,0,1); im=im+(mw*.62)[...,None]*hx('#a9e2e0')-(mw*du*.60)[...,None]*hx('#9fd8d8')
    st=R.random((H,W)); s=(st>1-.0030-.006*mw)*(y<720); im=im+blur(s.astype(np.float32),.6)[...,None]*R.uniform(.5,2.3,(H,W,1)).astype(np.float32)
    def ridge(b,amp,f,seed,col,fg,k): 
        c=Cv(); rr=random.Random(seed); ph=[rr.uniform(0,6) for _ in range(6)]; p=[(i*10-10,b-amp*abs(sum(math.sin(i*10*f*2**j+ph[j])/1.8**j for j in range(5)))) for i in range(94)]; c.poly(p+[(930,1125),(-10,1125)],col); return layer(im,c,fg,k,.35,seed,[(-.3,-1,'#8fd4cc',.14)])
    im=ridge(720,150,.0042,3,'#0d3c49','#4d9a9a',.45); im=ridge(792,110,.006,9,'#08303b','#2f7f86',.28); im=ridge(850,60,.009,14,'#05222b','#1f6570',.12)
    f=gl('''vec3 img(vec2 p){float hz=-.50;if(p.y>hz+.05)return vec3(0);vec2 fi=vec2(.12,-.655);float z=.5/(hz+.12-p.y);vec2 q=vec2(p.x*z,z);float g=fbm(q*5.)*.6+fbm(q*17.)*.4;vec3 al=mix(vec3(.16,.14,.12),vec3(.46,.42,.36),g);float h0=fbm(q*9.),hx_=fbm(q*9.+vec2(.12,0)),hy=fbm(q*9.+vec2(0,.12));vec2 d=(p-fi)*vec2(1.,2.1);float l=length(d);float nd=clamp(.55+((h0-hx_)*sign(d.x)*-1.+(h0-hy)*sign(d.y))*3.5,0.,1.6);vec3 c=al*(vec3(1.9,.72,.17)*.105/(l*l+.045)*nd+vec3(.035,.115,.135));return c;}''',K=K,aa=2)
    m=sst(835,862,y+10*(noise(9,4,93)-.5)); im=im*(1-m[...,None])+f*m[...,None]
    fx,fy=517,922
    # tent, lit from inside
    c=Cv(); c.P('M60 946 L214 742 L246 742 L396 946Z',c.rg(250,930,260,(0,'#ffb04a'),(.5,'#e8752a'),(1,'#6a2a14'))); c.P('M214 742 L246 742 L300 946 L170 946Z',c.rg(240,900,170,(0,'#ffd98a'),(.6,'#f2933a'),(1,'#a5471c'))); c.P('M236 762 L262 946 L214 946Z','#3a1408',a=.75); c.L(60,946,214,742,'#ffcf8a',2.4,.7); c.L(246,742,396,946,'#5a2412',2.4,.9); c.L(230,742,230,726,'#1a1a1a',4); c.L(214,742,20,960,'#0a2a33',1.6); c.L(246,742,440,950,'#7a3a1a',1.6)
    c.O(226,884,19,'#2a0e06',a=.6,ry=23); c.P('M196 946 Q200 900 226 900 Q254 900 258 946Z','#2a0e06',a=.6); im=over(im,c)
    # motorcycle, rim-lit by the fire on its left side
    c=Cv(); k='#070b0d'; c.push(742,934,0,1.16)
    for a in(-104,104): c.O(a,-46,47,None,k,11); c.O(a,-46,8,k); [c.L(a,-46,a+math.cos(q)*44,-46+math.sin(q)*44,k,1.5) for q in np.arange(0,6.28,.35)]; c.P(f'M{a-52} -62 Q{a} -122 {a+54} -58 L{a+48} -54 Q{a} -108 {a-46} -56Z',k)
    c.P('M-60 -112 C-40 -150 30 -152 44 -116 L40 -100 L-58 -98Z',k); c.P('M34 -116 C60 -124 118 -122 140 -110 C142 -100 100 -98 44 -98Z',k); c.P('M-48 -96 L44 -96 L52 -44 L-40 -40Z',k); c.L(-104,-46,-66,-146,k,9); c.L(-66,-146,-34,-164,k,6); c.L(-66,-146,-80,-122,k,6); c.O(-88,-128,19,k); c.P('M-40 -44 L150 -38 L154 -28 L-30 -32Z',k); c.L(104,-46,40,-92,k,8); c.B(104,-160,54,42,k,r=6); c.B(96,-176,66,18,k,r=8); c.L(10,-30,26,0,k,5); c.pop()
    o,a_=rimlight(c,[(-1,-.35,'#ff9a3c',.85),(1,-.8,'#2aa3ad',.12)],w=3); im=im*(1-a_[...,None])+o
    # rider
    c=Cv(); k='#080807'; c.push(404,946,0,1.18); c.P('M-46 0 C-52 -30 -44 -66 -20 -92 C-14 -108 10 -112 22 -98 C36 -82 40 -62 40 -48 L66 -52 L96 -10 L92 2 L70 2 L50 -26 L30 -20 L60 -4 L58 4Z',k); c.P('M14 -80 L58 -62 L88 -70 L90 -62 L58 -48 L10 -62Z',k); c.O(6,-124,20,k,ry=23); c.P('M-16 -126 Q-14 -152 8 -150 Q28 -148 26 -126 Q10 -136 -16 -126Z',k); c.P('M-18 -104 Q0 -92 20 -104 L22 -94 Q0 -82 -20 -94Z','#2a1810'); c.pop()
    o,a_=rimlight(c,[(1,.1,'#ffa648',1.5),(-1,-.6,'#2aa3ad',.16)],w=4); im=im*(1-a_[...,None])+o
    # fire
    n1=noise(7,5,95,ax=1,ay=.55); fl=Cv(); 
    for i in range(7): q=r.uniform(-34,34); h=r.uniform(66,150)*(1-abs(q)/60); fl.P(f'M{fx+q-19} {fy} C{fx+q-26} {fy-h*.4} {fx+q-3} {fy-h*.55} {fx+q+r.uniform(-9,9)} {fy-h} C{fx+q+9} {fy-h*.5} {fx+q+27} {fy-h*.35} {fx+q+19} {fy}Z','#ffffff')
    m=blur(fl.arr()[1],5); m=warp(m,(n1-.5)*46,(n1-.5)*20,cv2.BORDER_CONSTANT); t=np.clip(m*1.2*(.7+.6*n1),0,1.2); im=im+hx('#ff5a10')*np.clip(t*2.2,0,1)[...,None]*1.2+hx('#ffc24a')*np.clip(t*2.2-.9,0,1)[...,None]*1.2+hx('#fff2c0')*np.clip(t*2.2-1.6,0,1)[...,None]
    c=Cv(); [c.L(fx-50+i*9,fy+10-abs(i-5)*2,fx+46-i*8,fy+2+i%3*5,'#1c0c06',11) for i in range(0,11,2)]; [c.O(fx+math.cos(q)*66,fy+9+math.sin(q)*17,13,'#241812' if math.sin(q)>0 else '#6a3a1e',ry=9) for q in np.arange(0,6.28,.5)]; im=over(im,c)
    c=Cv(); [c.L(a,b,a+r.uniform(-5,5),b-r.uniform(2,10),'#ffb24a',r.uniform(1,2.6),r.uniform(.4,1)) for a,b in((fx+r.gauss(0,50+i*.5),fy-60-i*3.2) for i in range(110))]; q=c.arr()[0]; im=im+q+blur(q,4)
    d2=(x-fx)**2+(y-(fy-40))**2; im=im+(np.exp(-d2/9000)*.35+np.exp(-d2/60000)*.12)[...,None]*hx('#ff8a30'); im=bloom(np.clip(im,0,3),.8,.4,(8,34,100))
    if K: l=lum(np.clip(im,0,1)); im=im*1.0+((1-l)[...,None]*np.array([-.028,.012,.030],np.float32)); im=sat(im,1.14)
    else: warm=sat(im,.34)*np.array([.96,1.0,.98],np.float32); l=lum(np.clip(im,0,1))[...,None]; im=warm*.82+np.array([.03,.035,.03],np.float32)
    return grain(vig(np.clip(im,0,1),.4),.035)
def bleach(K):
    im=gl('''
    float tr(vec3 p){vec3 q=p;q.x=abs(q.x);float z=mod(p.z,6.)-3.;float d=box(vec3(q.x-4.2,q.y-.55,0.),vec3(.16,.50,99.));d=min(d,box(vec3(q.x-4.2,q.y-7.4,0.),vec3(.28,.30,99.)));d=min(d,box(vec3(q.x-4.2,q.y-3.8,abs(z)-3.),vec3(.18,3.6,.20)));vec2 u=vec2(z,q.y-3.95);vec2 v=u;v.x=abs(v.x);float dg=abs(dot(v-vec2(1.5,0.),normalize(vec2(3.4,3.))))-.13;dg=max(max(dg,abs(q.y-3.95)-3.4),abs(q.x-4.2)-.12);d=min(d,dg);
      d=min(d,box(vec3(p.x,p.y-7.5,abs(z)-3.),vec3(4.3,.26,.18)));vec2 w=vec2(abs(p.x),z);float xd=max(max(abs(abs(p.x)*.70-abs(z)*1.)-.12,abs(p.y-7.5)-.09),abs(p.x)-4.2);d=min(d,xd);d=min(d,box(vec3(q.x-3.5,q.y-.10,0.),vec3(.55,.10,99.)));return d;}
    float car(vec3 p,out float m){p-=vec3(1.35,0,15.5);m=1.;float d=box(p-vec3(0,.72,0),vec3(.78,.22,1.9))-.16;d=smin(d,box(p-vec3(0,1.22,.35),vec3(.60,.30,.80))-.18,.14);float w=min(length(vec2(abs(p.z)-1.25,p.y-.34))-.34,9.);w=max(w,abs(abs(p.x)-.78)-.12);if(w<d){d=w;m=2.;}float b=box(p-vec3(0,.48,-2.1),vec3(.86,.055,.06))-.02;if(b<d){d=b;m=3.;}b=box(p-vec3(0,1.78,.2),vec3(.20,.09,.10));if(b<d){d=b;m=4.;}return d;}
    float mp(vec3 p,out float m){float m2;float d=tr(p);m=0.;float c=car(p,m2);if(c<d){d=c;m=m2;}return d;}
    vec3 sky(vec3 rd){vec3 c=mix(vec3(.74,.78,.82),vec3(.34,.46,.62),S(0.,.7,rd.y));float n=fbm(rd.xy/max(rd.z,.2)*vec2(1.6,3.)+3.);c=mix(c,vec3(.92),S(.40,.70,n)*.55);c=mix(c,vec3(.24,.27,.32),S(.48,.80,fbm(rd.xy*vec2(2.2,4.)+8.))*.65);return c;}
    vec3 shade(vec3 ro,vec3 rd,out float t,out vec3 q,out bool g){t=.1;g=false;float d,m=0.;bool h=false;float tg=rd.y<0.?-ro.y/rd.y:1e4;for(int i=0;i<150;i++){d=mp(ro+rd*t,m);if(d<.0013*t){h=true;break;}t+=d*.82;if(t>min(tg,90.))break;}vec3 fog=vec3(.70,.74,.77);if(h&&t<tg){q=ro+rd*t;vec2 e=vec2(.004,0);float k,x=mp(q,k);vec3 n=normalize(vec3(mp(q+e.xyy,k)-x,mp(q+e.yxy,k)-x,mp(q+e.yyx,k)-x));float ru=S(.46,.70,fbm(q.yz*vec2(1.2,2.)+q.x));vec3 al=mix(vec3(.16,.30,.24),vec3(.40,.20,.10),ru*.8);al*=.7+.5*fbm(q.yz*7.);float sp=.2;
          if(m==1.){al=vec3(.92,.62,.06);vec3 w=q-vec3(1.35,0,15.5);if(w.y<.82)al=vec3(.045);if(w.y>1.06&&w.y<1.46&&abs(w.x)<.62&&w.z<0.)al=vec3(.05,.07,.09);if(w.y>1.06&&w.y<1.46&&abs(w.z-.3)<.75&&abs(abs(w.z-.3)-.02)>.05)al=vec3(.05,.07,.09);sp=.9;}if(m==2.)al=vec3(.03);if(m==3.)al=vec3(.6);if(m==4.)al=vec3(.9,.85,.5);
          float ao=clamp(mp(q+n*.3,k)/.3,0.,1.)*.6+.4;vec3 L=normalize(vec3(.3,.85,-.45));vec3 c=al*(.35+.45*max(n.y,0.)+.5*max(dot(n,L),0.))*ao*1.15;c+=sp*sky(reflect(rd,n))*pow(1.-max(dot(n,-rd),0.),3.)*.6;return mix(c,fog,1.-exp(-t*.016));}
      if(tg<1e3){t=tg;q=ro+rd*t;g=true;return fog;}t=90.;q=ro+rd*t;return sky(rd);}
    vec3 img(vec2 p){vec3 ro=vec3(-.7,1.35,0.),rd=normalize(vec3(p.x*.62+.03,p.y*.62+.10,1.));float t;vec3 q;bool g;vec3 c=shade(ro,rd,t,q,g);vec3 fog=vec3(.70,.74,.77);
      if(g){float w=S(.42,.60,fbm(q.xz*vec2(.8,.45)+2.));vec3 al=vec3(.17,.175,.18)*(.6+.8*fbm(q.xz*6.));float ln=S(.09,.06,abs(q.x-.15))*step(.5,fract(q.z*.22));al=mix(al,vec3(.75,.74,.70),ln*.8);vec3 n=normalize(vec3((fbm(q.xz*5.)-.5)*.12*(1.2-w)+(n2(q.xz*vec2(50.,30.))-.5)*.03,1.,(fbm(q.xz*5.+9.)-.5)*.2*(1.2-w)+(n2(q.xz*vec2(40.,26.)+5.)-.5)*.06));vec3 r=reflect(rd,n);r.y=abs(r.y);float t2;vec3 q2;bool g2;vec3 rc=shade(q+vec3(0,.01,0),r,t2,q2,g2);float fr=mix(.10,1.,pow(1.-max(dot(-rd,n),0.),3.2));c=al*.75+rc*fr*(.35+.65*w);c=mix(c,fog,1.-exp(-t*.016));
          for(int i=0;i<2;i++){vec3 hp=vec3(1.35+(float(i)-.5)*1.16,.80,13.4);vec3 d=hp-q;float l=length(d);c+=vec3(1.,.92,.72)*pow(max(dot(r,d/l),0.),50.)*.9;}}
      for(int i=0;i<2;i++){vec3 hp=vec3(1.35+(float(i)-.5)*1.16,.80,13.35)-ro;float b=dot(hp,rd),h=length(hp-rd*b);if(t>b-.4)c+=vec3(1.,.90,.68)*(.0035/(h*h+.0022)+.020/(h+.05));}return c;}''',K=K,aa=2)
    c=Cv(); k='#121416'; c.push(262,1040,0,1.55); c.P('M-30 0 L-34 -104 C-44 -130 -42 -190 -26 -214 C-10 -226 14 -226 28 -214 C44 -190 46 -130 36 -104 L32 0 L6 0 L1 -96 L-4 0Z',k); c.O(1,-240,22,k,ry=25); c.P('M-46 -206 C-50 -160 -50 -120 -46 -92 L-34 -92 L-28 -190Z M46 -206 C52 -160 52 -120 48 -92 L36 -92 L30 -190Z',k); c.P('M-28 -238 Q-26 -272 2 -272 Q30 -272 30 -238 Q36 -226 30 -214 L-28 -214 Q-34 -226 -28 -238Z',k); c.P('M32 -96 L70 -96 L74 -50 L30 -50Z','#1c1410'); c.pop(); o,a=rimlight(c,[(.6,-1,'#cfd8de',.34)],w=3); im=im*(1-a[...,None])+o
    rf=cv2.flip(a,0); rf=np.roll(rf,2*1040-H,0); rf[:1040]=0; rf=blur(rf,6)*np.linspace(1,.2,H)[:,None]**.5*(noise(26,3,7,ax=.4,ay=2)>.42); im=im*(1-.6*blur(rf.astype(np.float32),2))[...,None]
    q=Cv(); r=random.Random(5); [q.L(x,y,x-l*.16,y+l,'#ffffff',r.uniform(.6,1.8),r.uniform(.10,.5)) for x,y,l in((r.uniform(0,950),r.uniform(-30,1125),r.uniform(16,70)) for _ in range(1500))]; im=im+q.arr()[0]*(.40 if K else .16); im=np.clip(im,0,1.4)
    if K: l=lum(np.clip(im,0,1))[...,None]; base=sat(np.clip(im,0,1),.30); ov=np.where(base<.5,2*base*l,1-2*(1-base)*(1-l)); im=con(ov,1.16,.50)*np.array([.985,1.0,1.015],np.float32); im=bloom(im,.82,.25,(5,20))
    else: im=sat(np.clip(im,0,1),1.12)
    return grain(vig(np.clip(im,0,1),.35 if K else .1),.07 if K else .015,.75)
def giallo(K):
    im=gl('''
    float mp(vec3 p,out float m){m=1.;float d=min(p.y,3.7-p.y);d=min(d,2.3-p.x);d=min(d,9.5-p.z);
      for(int i=0;i<3;i++){float f=float(i);float z=2.6+f*2.5;vec2 q=vec2(p.x+.1,p.y-1.7);float o=q.y>0.?length(q)-1.35:abs(q.x)-1.35;float a=max(abs(p.z-z)-.16,-o);if(a<d){d=a;m=2.;}float r=max(abs(p.z-z)-.22,abs(o)-.07);if(r<d){d=r;m=3.;}}
      float cu=p.x+1.95-.13*sin(p.z*9.+.6*sin(p.y*1.1))-.05*sin(p.z*23.)-.10*(1.-p.y/3.7)*sin(p.z*4.);cu*=.55;if(cu<d){d=cu;m=4.;}
      float st=9.;for(int i=0;i<7;i++){float f=float(i);st=min(st,box(p-vec3(1.55,f*.17+.08,8.8-f*.02-5.9+f*.34),vec3(.72,.09,.18)));}if(st<d){d=st;m=5.;}
      vec3 g=p-vec3(-.15,0,7.4);float b=length(g.xz*vec2(1.,1.1))-mix(.46,.115,S(0.,1.02,g.y))-.03*sin(atan(g.z,g.x)*9.)*S(1.,0.,g.y);b=max(b,g.y-1.10);b=smin(b,caps(g,vec3(0,1.05,0),vec3(0,1.36,0),.115),.08);b=smin(b,caps(g,vec3(-.13,1.36,0),vec3(.13,1.36,0),.055),.06);b=min(b,length(g-vec3(0,1.64,0))-.112);b=min(b,length((g-vec3(0,1.60,.05))*vec3(1.,.75,1.))-.145);b=min(b,caps(g,vec3(-.17,1.35,0),vec3(-.42,1.02,-.05),.034));b=min(b,caps(g,vec3(-.42,1.02,-.05),vec3(-.62,1.22,-.1),.028));b=min(b,caps(g,vec3(.17,1.35,0),vec3(.27,.88,0),.034));if(b<d){d=b;m=6.;}return d;}
    vec3 img(vec2 p){vec3 ro=vec3(.1,1.35,-1.5),rd=normalize(vec3(p.x*.70-.02,p.y*.70+.06,1.));rd.xy=rot(-.09)*rd.xy;float t=.1,d,m;for(int i=0;i<150;i++){d=mp(ro+rd*t,m);if(d<.0012*t)break;t+=d*.8;if(t>20.)break;}vec3 q=ro+rd*t;vec2 e=vec2(.003,0);float k,x=mp(q,k);vec3 n=normalize(vec3(mp(q+e.xyy,k)-x,mp(q+e.yxy,k)-x,mp(q+e.yyx,k)-x));
      vec3 al=vec3(.72,.66,.58);if(m==1.){if(n.y>.5){vec2 g=floor(q.xz*1.8);al=mod(g.x+g.y,2.)<.5?vec3(.86,.82,.76):vec3(.05);}else if(abs(n.x)>.5||n.z<-.5){vec2 u=abs(n.x)>.5?q.zy:q.xy;vec2 g=fract(u*vec2(1.7,1.25)+vec2(.5*mod(floor(u.y*1.25),2.),0.))-.5;float a=atan(g.y,g.x),r=length(g);float f=S(.02,-.02,r-.30-.10*cos(a*6.));f=max(f,S(.03,.0,abs(g.x-.10*sin(g.y*12.))));f*=1.-S(.015,-.015,r-.10);al=mix(vec3(.60,.50,.42),vec3(.22,.14,.12),f*.85);}else al=vec3(.5);}if(m==2.)al=vec3(.80,.74,.66);if(m==3.)al=vec3(.40,.30,.20);if(m==4.)al=vec3(.85,.80,.76);if(m==5.)al=vec3(.5,.42,.36);if(m==6.)al=vec3(.92,.90,.88);
      vec3 c=vec3(0);vec3 P_[4]=vec3[4](vec3(-1.2,2.6,.6),vec3(1.7,1.0,4.0),vec3(-1.1,2.9,6.0),vec3(.2,2.2,8.9));vec3 C_[4]=vec3[4](vec3(1.,.02,.05)*4.2,vec3(.02,.12,1.)*3.6,vec3(1.,.02,.07)*2.8,vec3(.03,.95,.50)*2.6);
      for(int i=0;i<4;i++){vec3 l=P_[i]-q;float dl=length(l);l/=dl;float s=1.,tt=.04;for(int j=0;j<30;j++){float k2=mp(q+n*.01+l*tt,k);s=min(s,9.*k2/tt);tt+=clamp(k2,.03,.4);if(s<.01||tt>dl)break;}vec3 lc=K>.5?C_[i]:vec3(1.,.95,.88)*2.6;c+=al*lc*max(dot(n,l),0.)*clamp(s,0.,1.)/(.5+dl*dl);float b=dot(P_[i]-ro,rd);float h=length(P_[i]-ro-rd*b);if(b<t)c+=lc*.0065/(h+.10);}
      c+=al*(K>.5?vec3(.030,.004,.020):vec3(.16));return c;}''',K=K,aa=2)
    im=aces(im*1.7)
    if K:
        s=Cv()   # a hand that belongs to nobody in the picture
        s.push(690,560,-.30,1.55); s.P('M-30 190 C-36 120 -40 90 -46 66 C-70 40 -92 20 -84 8 C-72 0 -52 20 -38 32 C-44 -10 -56 -60 -44 -66 C-30 -68 -24 -20 -18 8 C-18 -40 -20 -92 -4 -92 C12 -92 8 -38 10 4 C18 -36 24 -78 38 -74 C52 -68 38 -14 34 16 C44 -8 58 -40 70 -32 C80 -22 58 30 48 66 C44 100 42 130 44 190Z','#ffffff'); s.pop(); m=blur(s.arr()[1],7)*.80; x,y=XY(); im=im*(1-m*sst(520,600,x))[...,None]
        im=sat(im,1.12); im=bloom(im,.6,.45,(8,30,90))
    return grain(vig(np.clip(im,0,1),.45 if K else .1),.045)
def golden(K):
    x,y=XY(); P=K>.5; sx,sy=600,516; R=random.Random(9)
    if P: im=grad([(0,'#7d8fa8'),(.28,'#e2b98a'),(.44,'#ffd58a'),(.50,'#ffcb70'),(1,'#b8762a')]); d=np.hypot(x-sx,y-sy); im=im+(np.exp(-d/75)*1.3)[...,None]*hx('#fff0c0')+(np.exp(-d/330)*.55)[...,None]*hx('#ffb44a'); m=sst(45,40,d); im=im*(1-m[...,None])+m[...,None]*1.25; n=noise(2,5,33,ax=.7,ay=4); cl=np.clip((n-.5)*3,0,1)*sst(470,180,y); im=im+cl[...,None]*hx('#ff9a5a')*.22
    else: im=grad([(0,'#5f9bd6'),(.45,'#cfe3f2'),(1,'#cfe3f2')])
    hz=560; fog=blur(im,40)
    for b,amp,f,col,k,s in((556,44,.005,'#8a5a3a',.72,1),(570,30,.008,'#6b4226',.52,2)):
        c=Cv(); c.poly([(i*12-12,b-amp*abs(math.sin(i*12*f+s)+.4*math.sin(i*12*f*2.7+s*2))) for i in range(79)]+[(940,700),(-12,700)],col if P else '#6d8a6a'); im=layer(im,c,fog,k)
    c=Cv(); k='#2a170c' if P else '#3f5a34'; rr=random.Random(3); c.L(206,610,206,470,k,15); twig(c,206,500,56,-1.9,6,k,9,rr,.5,.76); twig(c,206,500,56,-1.2,6,k,9,rr,.5,.76); [c.O(206+rr.gauss(0,50),408+rr.gauss(0,34),rr.uniform(8,24),k,a=.75) for _ in range(90)]; im=layer(im,c,fog,.20,0,1,[(1,.2,'#ffce7a',1.3)] if P else None)
    g=lin(hx('#c98a34' if P else '#c9b25a'),hx('#4a2a10' if P else '#8a7a34'),sst(hz,H,y)[...,None]); m=sst(hz-2,hz+10,y+6*(noise(30,3,4)-.5)); im=im*(1-m[...,None])+g*m[...,None]
    if P: im=im+(np.exp(-((x-sx)/240)**2)*np.exp(-np.clip(y-hz,0,999)/150)*m*.6)[...,None]*hx('#ffcf7a')
    # rows of wheat, far to near; each head carries a bright edge from the sun behind it
    def wheat(y0,n,h,w,dark,lite,ear,gap=None):
        c=Cv(); e=Cv()
        for i in range(n):
            a=R.uniform(-20,920); b=y0+R.uniform(-6,10); hh=h*R.uniform(.72,1.12); ln=R.gauss(.12,.08)*hh
            if gap and abs(a-gap[0])<gap[1]: hh*=gap[2]+(1-gap[2])*(abs(a-gap[0])/gap[1])**2
            tx_,ty=a+ln,b-hh; c.curve([(a,b),(a+ln*.3,b-hh*.55),(tx_,ty)],None,dark,w); e.curve([(a+w*.4,b),(a+ln*.3+w*.4,b-hh*.55),(tx_+w*.4,ty)],None,lite,max(.5,w*.30),.55)
            an=math.atan2(-hh*.40,ln*1.1); L_=h*.21*ear; nx,ny=-math.sin(an),math.cos(an)
            for q in range(6):
                u=q/5; px,py=tx_+math.cos(an)*L_*u,ty+math.sin(an)*L_*u; s_=L_*.17*(1.08-.45*u)
                for sd in(-1,1):
                    d=an+sd*.50; gx,gy=px+nx*sd*s_*.42,py+ny*sd*s_*.42
                    for cv,cl,k_ in((c,dark,1.),(e,lite,.62)): cv.O(gx+math.cos(d)*s_*.5+(w*.35 if cv is e else 0),gy+math.sin(d)*s_*.5-(w*.35 if cv is e else 0),s_*.78*k_,cl,ry=s_*.34*k_,rot=d)
                    if q%2==0: e.L(gx+math.cos(d)*s_,gy+math.sin(d)*s_,gx+math.cos(an+sd*.16)*L_*.85,gy+math.sin(an+sd*.16)*L_*.85,lite,max(.5,w*.22),.7)
        return c,e
    def put(im,c,e,f,k):
        im=layer(im,c,fog,f); q=e.arr(); d=np.hypot(x-sx,(y-sy)*.8); g=(np.exp(-d/420)*k if P else np.full_like(d,.45))[...,None]; return im*(1-q[1][...,None]*g*.8)+q[0]*g
    for a in((620,900,34,1.0,'#7a4c1c','#ffe0a0',1.),(680,760,56,1.4,'#6b4018','#ffdf9a',1.),(770,420,92,1.9,'#553010','#ffd98c',1.)):
        q=a if P else (*a[:4],'#b39a44','#e8d98a',a[6]); im=put(im,*wheat(*q),.34-.12*((a[0]-620)/70),1.5)
    # girl with a kite string, seen against the light
    c=Cv(); k='#2b1509' if P else '#7a4a3a'; c.push(420,884,.03,1.62); c.P('M-15 0 L-12 -92 L12 -92 L22 -4 L10 -2 L2 -70 L-6 0Z',k); c.P('M-40 -64 C-28 -110 -20 -140 -17 -170 C-8 -178 8 -178 17 -170 C20 -140 30 -108 46 -70 C20 -52 -16 -52 -40 -64Z',k if P else '#c9443a'); c.O(0,-196,18,k,ry=21); c.P('M-19 -196 C-20 -222 20 -222 19 -196 C26 -184 34 -176 50 -178 C40 -166 26 -164 16 -170 C10 -184 -10 -184 -16 -176Z',k if P else '#2a1a14'); c.curve([(12,-162),(32,-184),(52,-216)],None,k,10); c.O(53,-220,6,k); c.curve([(-12,-162),(-34,-142),(-52,-132)],None,k,10); c.O(-54,-131,6,k); c.pop()
    if P: o,a=rimlight(c,[(1,-.5,'#ffd080',1.25),(-.4,-1,'#ffb860',.4)],w=3); im=im*(1-a[...,None])+o
    else: im=over(im,c)
    c=Cv(); c.curve([(508,515),(570,430),(650,318),(742,232)],None,'#8a4420' if P else '#333333',1.6,.85); c.push(752,222,.5); c.P('M0 -46 L32 0 L0 46 L-32 0Z','#d8452e' if P else '#e0382a','#ffe0a0' if P else '#7a1a12',2); c.L(0,-46,0,46,'#5a1a10',2); c.L(-32,0,32,0,'#5a1a10',2); c.curve([(0,46),(16,70),(-6,92),(14,118)],None,'#d8452e',3); c.pop(); im=over(im,c)
    for a in((946,250,168,3.0,'#3b1e0a','#ffcf80',1.05,(426,120,.52)),(1150,84,360,5.6,'#1e0e04','#ffc46c',1.1,(426,250,.40))): q=a if P else (*a[:4],'#a08a3a','#e2d080',*a[6:]); im=put(im,*wheat(*q),0,1.7)
    if P:
        c=Cv(); [c.O(R.uniform(0,900),R.uniform(380,1080),R.uniform(1,3.4),'#fff0c0',a=R.uniform(.2,.9)) for _ in range(170)]; q=c.arr()[0]; im=im+q*.8+blur(q,3)*.8
        for t,r_,col,a in((.35,26,'#ffb04a',.16),(.62,54,'#ff8a3a',.10),(.85,18,'#9fe0a0',.16),(1.2,84,'#ffb04a',.07),(1.45,30,'#ff7a4a',.13)): px,py=sx+(450-sx)*2*t*.9,sy+(760-sy)*t*1.05; im=im+(sst(r_+2,r_-2,np.hypot(x-px,y-py))*a)[...,None]*hx(col)
        im=im+(np.exp(-np.abs(y-sy)/5)*np.exp(-np.abs(x-sx)/420)*.28)[...,None]*hx('#ffdca0'); im=bloom(np.clip(im,0,2.5),.82,.5,(10,40,120)); im=lin(im,np.ones_like(im)*hx('#ffc070'),.05); return grain(vig(np.clip(im,0,1),.3),.03)
    return grain(np.clip(im,0,1),.015)
def amber(K):
    # a Paris-ish kitchen at night: everything green-gold, one red thing
    im=gl('''
    float dm(vec3 p,out float m){m=1.;float d=min(p.y,min(3.2-p.y,5.2-p.z));d=min(d,min(2.1-p.x,p.x+2.1));
      vec3 w=p-vec3(-.72,1.92,5.2);float wi=max(box(w,vec3(.62,.80,.10)),-min(box(vec3(abs(w.x)-.30,abs(w.y)-.385,w.z),vec3(.265,.345,.4)),9.));if(wi<d){d=wi;m=2.;}
      vec3 t=p-vec3(.10,.78,3.35);float tb=min(cyl(t,.82,.028)-.01,cyl(t-vec3(0,-.38,0),.05,.38));if(tb<d){d=tb;m=3.;}float cl=max(length(t.xz)-.84-.02*sin(atan(t.z,t.x)*16.),abs(t.y+.07)-.11);if(cl<d){d=cl;m=4.;}
      vec3 l=p-vec3(.10,1.98,3.35);float sh=max(abs(length(l*vec3(1.,1.15,1.))-.34)-.012,-l.y+.02);float cd=cyl(l-vec3(0,.8,0),.008,.55);if(min(sh,cd)<d){d=min(sh,cd);m=5.;}float bu=length(l-vec3(0,.04,0))-.075;if(bu<d){d=bu;m=6.;}
      // bowl of raspberries, cup, radio, shelf with jars, stool
      vec3 b=t-vec3(-.12,.03,-.26);b.xz=rot(-.30)*b.xz;float f_=clamp(b.y/.20,0.,1.);float bo=box(b-vec3(0,.095,0),vec3(mix(.215,.105,f_),.095,mix(.185,.085,f_)))-.020;bo*=.8;if(bo<d){d=bo;m=8.;}
      vec3 dq=b-vec3(0,.115,-.160);dq.yz=rot(-.56)*dq.yz;float di=max(length(dq.xy)-.098,abs(dq.z)-.016)-.004;if(di<d){d=di;m=17.;}for(int i=0;i<10;i++){float a=float(i)*.52+.9;float ho=length(dq-vec3(cos(a)*.068,sin(a)*.068,-.018))-.0165;if(ho<d){d=ho;m=18.;}}
      vec3 hq=b-vec3(0,.268,.0);float an=hq.y+.16*hq.x*hq.x*4.;float hs=length(vec2(an-.012,hq.z))-.026;hs=max(hs,abs(hq.x)-.21);hs=smin(hs,length((hq-vec3(.215,-.026,0))*vec3(1.,1.15,1.))-.062,.04);hs=smin(hs,length((hq-vec3(-.215,-.026,0))*vec3(1.,1.15,1.))-.062,.04);hs=min(hs,box(vec3(abs(b.x)-.085,b.y-.225,b.z),vec3(.016,.045,.030))-.006);hs*=.8;if(hs<d){d=hs;m=8.;}
      vec3 cq=b-vec3(.36,-.012,.06);float co_=length(vec2(length(cq.xz-vec2(sin(cq.x*9.)*.02,0.))-.16,cq.y))-.0085;co_=max(co_,-(cq.x+.02));if(co_<d){d=co_;m=8.;}
      b=t-vec3(.50,.075,-.02);float cu=max(abs(cyl(b,.062,.052))-.006,b.y-.048);cu=min(cu,length(vec2(length(b.xy-vec2(.075,.0))-.030,b.z))-.008);cu=min(cu,cyl(b-vec3(0,-.052,0),.115,.005));if(cu<d){d=cu;m=7.;}
      vec3 s=p-vec3(1.30,1.62,5.02);float sf=box(s,vec3(.62,.022,.16));if(sf<d){d=sf;m=9.;}for(int i=0;i<5;i++){float f=float(i);float j=cyl(s-vec3(-.46+f*.225,.145+.02*mod(f,2.),0.),.080,.12+.02*mod(f,2.))-.01;if(j<d){d=j;m=10.+mod(f,3.);}}
      s=p-vec3(1.28,.98,4.75);float ra=box(s,vec3(.36,.20,.15))-.05;if(ra<d){d=ra;m=13.;}float co=box(p-vec3(1.3,.38,4.75),vec3(.72,.36,.36));if(co<d){d=co;m=9.;}
      // an empty chair pulled back from the table
      vec3 g=p-vec3(.16,0.,4.42);g.xz=rot(.22)*g.xz;float h_=box(g-vec3(0,.50,0),vec3(.24,.025,.22))-.01;h_=min(h_,box(vec3(abs(g.x)-.21,g.y-.62,g.z-.20),vec3(.022,.62,.022)));h_=min(h_,box(vec3(abs(g.x)-.21,g.y-.25,g.z+.18),vec3(.022,.25,.022)));h_=min(h_,max(abs(length((g-vec3(0,1.06,.20))*vec3(1.,1.15,1.))-.21)-.020,abs(g.z-.20)-.022));for(int i=0;i<3;i++)h_=min(h_,box(g-vec3((float(i)-1.)*.10,.86,.20),vec3(.014,.34,.012)));if(h_<d){d=h_;m=9.;}
      return d;}
    vec3 wp(vec2 u){vec2 g=u*vec2(3.4,2.5);g.x+=.5*mod(floor(g.y),2.);vec2 f=fract(g)-.5;float a=atan(f.y,f.x),r=length(f);float l=S(.03,-.02,r-.24-.13*cos(a*3.+1.57));l=max(l,S(.025,.0,abs(f.x-.07*sin(f.y*9.)))*.8);return mix(vec3(.52,.50,.20),vec3(.28,.33,.10),l*.85);}
    vec3 img(vec2 p){vec3 ro=vec3(.02,1.34,.35),rd=normalize(vec3(p.x*.56,p.y*.56-.035,1.));float t=.1,d,m;for(int i=0;i<170;i++){d=dm(ro+rd*t,m);if(d<.0011*t)break;t+=d*.78;if(t>9.)break;}vec3 q=ro+rd*t;vec2 e=vec2(.0025,0);float k,x=dm(q,k);vec3 n=normalize(vec3(dm(q+e.xyy,k)-x,dm(q+e.yxy,k)-x,dm(q+e.yyx,k)-x));
      vec3 al=vec3(.5,.48,.25);float sp=.04;if(m==1.){if(n.y>.5){vec2 g=floor(q.xz*2.4);al=mod(g.x+g.y,2.)<.5?vec3(.62,.56,.34):vec3(.16,.17,.09);sp=.25;}else if(n.y<-.5)al=vec3(.48,.46,.26);else{vec2 u=abs(n.x)>.5?q.zy:q.xy;al=u.y<1.02?vec3(.20,.30,.15)*(.85+.15*step(.06,abs(fract(u.x*4.)-.5))):wp(u);if(abs(u.y-1.04)<.035)al=vec3(.34,.24,.09);}}
      if(m==2.)al=vec3(.42,.36,.18);if(m==3.||m==9.)al=vec3(.34,.19,.06)*(.7+.6*fbm(q.xz*vec2(4.,30.)));if(m==4.){vec2 g=floor(vec2(atan(q.z-3.35,q.x-.1)*7.,q.y*14.));al=mod(g.x+g.y,2.)<.5?vec3(.80,.78,.58):vec3(.36,.46,.20);}if(m==3.){vec2 g=floor(q.xz*9.);al=mod(g.x+g.y,2.)<.5?vec3(.80,.78,.58):vec3(.38,.48,.22);}if(m==5.)al=vec3(.14,.22,.10);if(m==7.)al=vec3(.86,.84,.70),sp=.5;if(m==8.)al=vec3(.78,.015,.022),sp=1.1;if(m==17.)al=vec3(.86,.82,.66),sp=.7;if(m==18.)al=vec3(.03),sp=.3;if(m==10.)al=vec3(.50,.40,.10),sp=.5;if(m==11.)al=vec3(.22,.32,.12),sp=.5;if(m==12.)al=vec3(.62,.52,.28),sp=.5;if(m==13.){al=vec3(.36,.22,.08);vec3 s=q-vec3(1.28,.98,4.75);if(s.z<-.17){if(abs(s.x+.10)<.20&&abs(s.y)<.14)al=vec3(.60,.50,.24)*(.6+.4*step(.3,fract(s.y*40.)));if(length(s.xy-vec2(.24,.05))<.07)al=vec3(1.5,1.2,.5);}sp=.4;}
      if(m==14.)al=vec3(.80,.025,.035);if(m==15.)al=vec3(.72,.50,.32);if(m==16.)al=vec3(.030,.022,.015),sp=.5;if(m==6.)return K>.5?vec3(2.2,1.75,.75):vec3(2.1,2.0,1.9);
      vec3 lp=vec3(.10,1.94,3.35);vec3 l=lp-q;float dl=length(l);l/=dl;float s=1.,tt=.03;for(int j=0;j<30;j++){float k2=dm(q+n*.008+l*tt,k);if(k==5.||k==6.)k2=max(k2,.05);s=min(s,10.*k2/tt);tt+=clamp(k2,.025,.25);if(s<.01||tt>dl-.40)break;}s=clamp(s,0.,1.);float cone=mix(.16,1.,S(.0,.35,l.y+.10));vec3 lc=vec3(1.,.90,.62)*1.75;vec3 c=al*lc*max(dot(n,l),0.)*s*cone/(.28+dl*dl*.55);
      float ao=clamp(dm(q+n*.14,k)/.14,0.,1.)*.6+.4;c+=al*(vec3(.12,.125,.085)+vec3(.03,.06,.09)*max(dot(n,normalize(vec3(-.72,1.9,5.2)-q)),0.))*ao;vec3 h=normalize(l-rd);c+=sp*lc*pow(max(dot(n,h),0.),60.)*s*.5;if(m==5.)c+=al*lc*.25;
      vec3 w=q-vec3(-.72,1.92,5.2);if(q.z>5.16&&abs(w.x)<.58&&abs(w.y)<.75&&m==1.){vec2 u=w.xy;c=mix(vec3(.05,.10,.14),vec3(.02,.04,.08),S(-.7,.7,u.y));float bl=step(u.y,-.18+.16*h1(floor(u.x*9.)));c=mix(c,vec3(.015,.025,.03),bl);c+=bl*step(.62,h2(floor(u*vec2(26.,22.))))*step(.3,fract(u.x*26.))*step(.35,fract(u.y*22.))*vec3(.9,.65,.2)*.7;c+=vec3(.9,.85,.6)*S(.075,.07,length(u-vec2(.30,.46)));}
      {float b=dot(lp-ro,rd);float hh=length(lp-ro-rd*b);if(b<t+.2)c+=vec3(1.,.85,.45)*.012/(hh*hh+.03);}return c;}''',K=K,aa=2)
    im=aces(im*1.55)
    if K:   # the grade: shadows to green, lights to gold, red kept clean
        l=lum(im)[...,None]; red=np.clip((im[...,0:1]-np.maximum(im[...,1:2],im[...,2:3]))*4-.7,0,1); tone=lin(np.array([.07,.17,.06],np.float32),np.array([1.06,.93,.46],np.float32),np.clip(l*1.15,0,1)); g=lin(im,tone*(.30+.9*l)+im*.25,.62); im=g*(1-red)+sat(im,1.18)*red; im=bloom(im,.72,.34,(8,30,80)); im=con(im,1.10,.40)
    else: im=im*np.array([.96,.95,1.20],np.float32); im=sat(im,.60)
    return grain(vig(np.clip(im,0,1),.42 if K else .12),.03)
M=dict(symmetry=symmetry,onepoint=onepoint,tealorange=tealorange,bleach=bleach,giallo=giallo,golden=golden,amber=amber)
if __name__=='__main__': cli(M)
