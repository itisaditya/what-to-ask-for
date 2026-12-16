from after import *
def surreal(K):
    s=Cv(500,900)   # the shadow: a seated man, feet at the bottom edge (the chair), head far away
    if K: s.P('M150 900 L150 560 L230 560 L230 470 C214 420 206 350 214 290 C218 250 236 232 256 226 C246 210 238 184 242 150 C246 108 276 84 306 90 C338 96 352 128 346 160 L356 178 L344 184 C342 206 332 220 312 220 C330 236 340 262 342 300 C346 360 352 430 350 490 L362 560 L360 600 L352 900 L318 900 L312 640 L190 636 L186 900Z','#ffffff')
    else: s.P('M150 900 L150 600 L160 250 L190 250 L190 600 L320 600 L320 900 L350 900 L350 560 L190 560 L190 520 L190 250 L150 250Z','#ffffff'); s.B(150,250,40,330,'#fff'); s.B(150,560,200,44,'#fff')
    sh=blur(s.arr()[1],4)
    im=gl('''
    vec3 L=normalize(vec3(-.80,.30,.62));
    float chair(vec3 p){p-=vec3(.52,0,3.0);p.xz=rot(.55)*p.xz;float d=box(p-vec3(0,.46,0),vec3(.21,.022,.21))-.008;for(int i=0;i<4;i++){float sx=mod(float(i),2.)*2.-1.,sz=floor(float(i)*.5)*2.-1.;d=min(d,box(p-vec3(sx*.19,.22,sz*.19),vec3(.018,.23,.018)));}for(int i=0;i<2;i++){float sx=float(i)*2.-1.;d=min(d,box(p-vec3(sx*.19,.74,.19),vec3(.018,.30,.018)));}d=min(d,box(p-vec3(0,.98,.19),vec3(.20,.05,.016)));d=min(d,box(p-vec3(0,.78,.19),vec3(.19,.025,.012)));d=min(d,box(p-vec3(0,.2,.19),vec3(.19,.012,.012)));return d;}
    float door(vec3 p,out float m){p-=vec3(-.78,0,4.2);p.xz=rot(-.22)*p.xz;m=1.;float d=max(box(p-vec3(0,1.10,0),vec3(.56,1.12,.07)),-box(p-vec3(0,1.0,0),vec3(.46,1.03,.3)));vec3 q=p-vec3(-.46,1.0,-.05);q.xz=rot(1.95)*q.xz;q.x-=.46;float l=box(q,vec3(.455,1.0,.022));l=max(l,-(box(abs(q)-vec3(.22,.48,.03),vec3(.14,.32,.016))));l=min(l,length(q-vec3(.38,-.02,-.05))-.028);if(l<d){d=l;m=2.;}return d;}
    float clo(vec3 p){p-=vec3(1.75,2.75,9.5);float d=length(p*vec3(.75,1.2,1.))-.62;d=smin(d,length(p-vec3(.72,-.05,0))-.46,.3);d=smin(d,length(p-vec3(-.75,-.08,.1))-.42,.3);d=smin(d,length(p-vec3(.15,.38,0))-.48,.3);return d-.10*fbm3(p*3.2)+.05;}
    float mp(vec3 p,out float m){float m2;float d=door(p,m2);m=m2;float c=chair(p);if(c<d){d=c;m=3.;}c=clo(p);if(c<d){d=c;m=4.;}c=caps(p,vec3(1.75,2.3,9.5),vec3(2.05,0.,8.6),.012);if(c<d){d=c;m=5.;}c=length((p-vec3(2.05,.07,8.6))*vec3(1,1.5,1))-.12;if(c<d){d=c;m=6.;}return d;}
    vec3 sky(vec3 rd){float y=rd.y;vec3 c=mix(vec3(.99,.86,.58),vec3(.60,.80,.76),S(.0,.22,y));c=mix(c,vec3(.16,.40,.56),S(.15,.75,y));float n=fbm(vec2(rd.x*1.6,y*9.)+4.);c=mix(c,vec3(1.,.93,.80),.35*S(.5,.75,n)*S(.5,.05,y));return c;}
    vec3 night(vec2 u){vec3 c=mix(vec3(.09,.14,.36),vec3(.015,.02,.09),S(-.2,.9,u.y));c+=step(.992,h2(floor(u*62.)))*h2(floor(u*62.)+3.);float d=length(u-vec2(.10,.42));c=mix(c,vec3(.98,.95,.82)*(.86+.2*fbm(u*9.)),S(.205,.197,d));c+=vec3(.5,.6,.9)*exp(-d*5.)*.4;if(u.y<-.42){float z=1./(-.40-u.y+.02);c=mix(vec3(.02,.05,.15),vec3(.8,.85,.95),S(.13,.0,abs(u.x-.10)*(1.1-.5*n2(vec2(u.x*9.,u.y*90.))))*step(.4,n2(vec2(u.x*14.,u.y*70.))));}return c;}
    vec3 img(vec2 p){vec3 ro=vec3(0.,1.02,-.6),rd=normalize(vec3(p.x*.60,p.y*.60+.07,1.));float t=.1,d,m;bool h=false;for(int i=0;i<140;i++){d=mp(ro+rd*t,m);if(d<.0012*t){h=true;break;}t+=d*.8;if(t>40.)break;}
      float tg=rd.y<0.?-ro.y/rd.y:1e4;vec3 c=sky(rd);
      // what the door opens on to
      vec3 q0=ro-vec3(-.78,0,4.2);q0.xz=rot(-.22)*q0.xz;vec3 r0=rd;r0.xz=rot(-.22)*r0.xz;float td=-q0.z/r0.z;vec3 w=q0+r0*td;bool in_=td>0.&&abs(w.x)<.462&&w.y<2.03&&w.y>0.;
      if(h&&t<min(tg,in_?td+.02:1e4)){vec3 q=ro+rd*t;vec2 e=vec2(.002,0);float k,x=mp(q,k);vec3 n=normalize(vec3(mp(q+e.xyy,k)-x,mp(q+e.yxy,k)-x,mp(q+e.yyx,k)-x));vec3 al=m<1.5?vec3(.93,.90,.82):m<2.5?vec3(.66,.16,.11):m<3.5?vec3(.48,.26,.12):m<4.5?vec3(1.):m<5.5?vec3(.5,.36,.2):vec3(.35,.33,.31);if(m==3.)al*=.75+.5*fbm(q.xy*vec2(40.,6.));float s=1.,tt=.02;for(int i=0;i<34;i++){float k2=mp(q+n*.004+L*tt,k);s=min(s,12.*k2/tt);tt+=clamp(k2,.02,.2);if(s<.01||tt>3.)break;}float df=max(dot(n,L),0.)*clamp(s,0.,1.);c=al*(vec3(1.45,1.12,.72)*df+vec3(.30,.38,.44)*(.55+.45*n.y)+vec3(.30,.22,.12)*max(-n.y,0.));if(m==4.)c=mix(vec3(.62,.66,.72),vec3(1.,.95,.84),S(-.5,.7,dot(n,L)))*1.02;}
      else if(in_&&td<tg&&K>.5){c=night(vec2(w.x,(w.y-1.15)*.9));float ed=min(.462-abs(w.x),2.03-w.y);c*=.75+.25*S(0.,.1,ed);}
      else if(tg<1e3){vec3 q=ro+rd*tg;float n=fbm(q.xz*1.3)*.6+fbm(q.xz*9.)*.4;c=mix(vec3(.86,.62,.34),vec3(.95,.76,.48),n);c*=1.-.06*S(.4,.6,fbm(q.xz*vec2(30.,6.)));
          float s=1.,tt=.02,k;for(int i=0;i<60;i++){vec3 z=q+vec3(0,.002,0)+L*tt;float m3;float k2=door(z,m3);k2=min(k2,min(clo(z),caps(z,vec3(1.75,2.3,9.5),vec3(2.05,0.,8.6),.012)));s=min(s,22.*k2/tt);tt+=clamp(k2,.02,.35);if(s<.01||tt>14.)break;}
          vec2 b=vec2(.52,3.0);vec2 dir=normalize(-L.xz);vec2 v=q.xz-b;float al_=dot(v,dir),ac=dot(v,vec2(-dir.y,dir.x));vec2 u=vec2(ac/1.15+.50,1.-al_/3.05);float ms=0.;if(u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.)ms=texture(sh,u).r;s=min(clamp(s,0.,1.),1.-ms);c=mix(c*vec3(.30,.30,.44),c*vec3(1.12,1.,.84),s);c=mix(c,vec3(.98,.84,.60),1.-exp(-tg*.030));}
      // far cliffs
      if(rd.y>0.&&rd.y<.10&&!h){float a=rd.x*3.;float hh=.018+.035*S(.35,.75,fbm(vec2(a*1.4+1.,1.)))*S(.1,.5,abs(rd.x+.02)+.1);if(rd.y<hh)c=mix(vec3(.58,.56,.60),vec3(.90,.74,.56),S(0.,hh,rd.y)*.5+.3*fbm(vec2(a*12.,rd.y*60.)));}
      return c;}''',tex=dict(sh=sh),K=K,aa=3)
    src=np.clip(im,0,1); o=paint(src,[(16000,26,7,.4,.03,.6,.1,1.6,.02),(60000,11,3,.35,.025,.75,.1,.6,.02)],None,under=src,imp=.10,seed=3); o=o*.75+src*.25; w=noise(300,1,9)*.5+np.sin(XY()[0]*math.pi/1.6)*.12+np.sin(XY()[1]*math.pi/1.6)*.12
    return grain(vig(np.clip(con(o*(1+(w-.25)*.05)[...,None],1.04,.5),0,1),.28),.018)
def psychedelic(K):
    f=Cv(); f.P('M388 420 C372 400 346 392 330 404 C310 420 296 452 290 486 C282 520 262 548 244 572 C234 586 238 598 254 602 L268 606 C262 618 258 626 266 634 C256 642 258 654 268 660 C260 674 264 700 290 706 C322 712 352 702 372 710 C392 730 392 790 372 840 L372 900 L600 900 C580 820 556 760 524 700 C492 644 506 566 478 508 C456 460 424 430 388 420Z','#ffffff'); fm=f.arr()[1]
    d=cv2.distanceTransform((fm<.5).astype(np.uint8),cv2.DIST_L2,5); x,y=XY(); n=noise(2.2,4,14)-.5; n2_=noise(1.4,3,15)-.5; th=np.arctan2(y-560,x-470)
    v=(d+90*n+120*n2_*np.clip(d/300,0,1)+26*np.sin(th*5+d/70)+10*np.sin(th*11-d/40))/31; i=np.floor(v).astype(int); fr=v-i
    C=[hx(c) for c in (('#ff1463','#ff7a00','#18b7a6','#ffd400','#7a1fd0','#ff3b1f','#12c46b') if K else ('#8d7d72','#b5a88e','#5f6f70','#d6cbb0','#4f4a55','#9a6f5f','#7d8b76'))]
    im=np.array(C,np.float32)[i%7]; ln=sst(.10,.04,fr)+sst(.90,.96,fr); ink_='#1b0838' if K else '#2c2a2e'; im=tint(im,ln,ink_); ech=sst(.05,.02,np.abs(fr-.5))*(i%2==0); im=tint(im,ech,ink_,.85)
    c=Cv(); fc='#ffb9c9' if K else '#cbbfae'; f1='M388 420 C372 400 346 392 330 404 C310 420 296 452 290 486 C282 520 262 548 244 572 C234 586 238 598 254 602 L268 606 C262 618 258 626 266 634 C256 642 258 654 268 660 C260 674 264 700 290 706 C322 712 352 702 372 710 C392 730 392 790 372 840 L372 900 L600 900 C580 820 556 760 524 700 C492 644 506 566 478 508 C456 460 424 430 388 420Z'; c.P(f1,fc,ink_,7)
    c.P('M318 520 C336 502 372 502 396 520 C372 532 340 534 318 520Z','#18b7a6' if K else '#6d7c7c',ink_,5); [c.P(f'M{330+k*13} {531-abs(k-2.5)*1.5} q-8 14 -18 20',None,ink_,4) for k in range(6)]; c.P('M304 486 C330 458 376 458 404 480',None,ink_,8)
    c.P('M266 632 C284 622 300 628 312 636 C300 650 284 664 268 660 C276 648 276 642 266 632Z','#ff1463' if K else '#8a5f58',ink_,4); c.P('M260 600 q14 4 20 -6',None,ink_,5); c.P('M372 712 C420 700 470 660 486 620',None,ink_,5)
    for r_,cc in((52,'#ffd400'),(38,'#ff1463'),(24,'#18b7a6'),(11,'#ffd400')): c.O(520,660,r_,cc if K else {'#ffd400':'#d6cbb0','#ff1463':'#8d7d72','#18b7a6':'#5f6f70'}[cc],ink_,5)
    for k in range(7): q=k*math.pi*2/7; c.push(420,596,q); c.P('M0 -8 C-16 -24 -14 -46 0 -54 C14 -46 16 -24 0 -8Z','#ff7a00' if K else '#b5a88e',ink_,4); c.pop()
    c.O(420,596,13,'#ffd400' if K else '#d6cbb0',ink_,4); im=over(im,c)
    # lettering that has melted into its box
    bx=Cv(); bx.curve([(-20,862),(130,822),(300,846),(470,876),(640,852),(800,828),(920,850)],None); bx.c.new_path()
    top=lambda u:858+26*np.sin(u*7+.6); bot=lambda u:1104+12*np.sin(u*5+2); L_=[]
    for t in('TONIGHT THE','WALLS BREATHE'): L_.append(cv2.resize(txt(t,'shrikhand',220),(1000,300),interpolation=cv2.INTER_AREA))
    u=x/W; tp,bt=top(u),bot(u); w=(y-tp)/(bt-tp); mid=.47+.06*np.sin(u*9+1); m=np.zeros((H,W),np.float32)
    for k,(a,b) in enumerate(((0.05,None),(None,.97))):
        t0=np.where(k==0,.05,mid+.04); t1=np.where(k==0,mid-.01,.97); q=(w-t0)/(t1-t0); sx=((u+.018*np.sin(w*8+u*6))*1.0-.04)/.92*1000; m+=cv2.remap(L_[k],sx.astype(np.float32),(q*300).astype(np.float32),cv2.INTER_LINEAR,borderValue=0)*((q>0)&(q<1))
    band=((w>0)&(y<1200)).astype(np.float32); band=blur(band,1); im=tint(im,band,'#12c46b' if K else '#a9a99a'); ed=sst(7,3,np.abs(y-tp)); im=tint(im,ed,ink_); im=tint(im,cv2.dilate(m,np.ones((7,7),np.uint8)),ink_); im=tint(im,m,'#ff1463' if K else '#6b6660')
    nn=noise(200,2,17); im=im*(.94+.12*nn[...,None]); return grain(np.clip(im,0,1),.03)
def dreamcore(K):
    P=K>.5; e=Cv()
    def eye(x,y,s):
        e.push(x,y,0,s); e.P('M-110 0 Q0 -84 110 0 Q0 70 -110 0Z','#f6f3f5'); e.c.save(); e.P('M-110 0 Q0 -84 110 0 Q0 70 -110 0Z',clip=True); e.O(6,-8,46,e.rg(6,-8,46,(0,'#9fc6e6'),(.75,'#5f8fbf'),(1,'#274466'))); [e.L(6+math.cos(a)*16,-8+math.sin(a)*16,6+math.cos(a)*42,-8+math.sin(a)*42,'#cfe6f7',1.4,.7) for a in np.arange(0,6.28,.14)]; e.O(6,-8,18,'#0c1016'); e.O(18,-22,9,'#ffffff'); e.P('M-110 0 Q0 -84 110 0 L110 -60 L-110 -60Z','#6b7a94',a=.35); e.c.restore(); e.P('M-112 2 Q0 -88 112 2',None,'#4a5570',5); e.P('M-96 -26 Q0 -112 100 -24',None,'#8c98b4',3); [e.P(f'M{-84+i*17} {-17-math.sin((i+1)/11*3.14)*27} q{(i-5)*3} -14 {(i-5)*5.5} -24',None,'#4a5570',3) for i in range(11)]; e.pop()
    eye(258,262,1.); eye(642,262,1.); E=np.dstack([*[e.arr()[0][...,k] for k in range(3)],e.arr()[1]]) if P else np.zeros((H,W,4),np.float32)
    im=gl('''
    float st(vec3 p,out float m){m=1.;float d=9.;vec3 q=p-vec3(0,0,5.2);float n=clamp(floor(q.z/.30+.5),0.,18.);for(int i=-1;i<2;i++){float k=clamp(n+float(i),0.,18.);float e=box(q-vec3(0,k*.20+.06,k*.30),vec3(.62,.05,.17));if(e<d)d=e;e=box(q-vec3(0,k*.20+.075,k*.30-.004),vec3(.34,.052,.176));if(e<d){d=e;m=2.;}}
      for(int s=-1;s<2;s+=2){vec3 a=q-vec3(float(s)*.60,0,0);float z=clamp(a.z,0.,5.4);float r=max(length(vec2(a.x,a.y-(z*.6667+.72)))-.026,max(-a.z,a.z-5.4));if(r<d){d=r;m=3.;}float k=clamp(floor(a.z/.30+.5),0.,18.);r=length(a.xz-vec2(0,k*.3))-.014;r=max(r,abs(a.y-(k*.2+.40))-.34);if(r<d){d=r;m=3.;}}
      vec3 w=p-vec3(0,3.75,10.9);float f=max(box(w-vec3(0,1.02,0),vec3(.60,1.10,.07)),-box(w-vec3(0,.98,0),vec3(.46,.98,.3)));if(f<d){d=f;m=3.;}w-=vec3(.46,.98,-.02);w.xz=rot(.95)*w.xz;w.x+=.46;f=box(w,vec3(.46,.97,.025));if(f<d){d=f;m=4.;}return d;}
    vec3 img(vec2 p){vec3 ro=vec3(0,1.05,0),rd=normalize(vec3(p.x*.62,p.y*.62+.20,1.));vec3 c=mix(vec3(1.,.90,.93),vec3(.50,.68,.94),S(.0,.80,rd.y));float cl=fbm(rd.xy*vec2(2.2,3.6)/(.35+rd.y*.4)+vec2(3.,1.));c=mix(c,vec3(1.,.98,1.),S(.46,.80,cl)*.78);vec4 e=tx(ey,p);c=mix(c,e.rgb,e.a*(.80-.30*S(.45,.75,cl)));
      float t=.1,d,m;bool h=false;for(int i=0;i<150;i++){d=st(ro+rd*t,m);if(d<.0015*t){h=true;break;}t+=d*.8;if(t>30.)break;}
      float tg=1e4;float gt=.2;for(int i=0;i<90;i++){vec3 q=ro+rd*gt;float hh=.34*sin(q.x*.32+1.)*sin(q.z*.22)+.10*sin(q.x*1.1+q.z*.6)-.02;if(q.y<hh){tg=gt;break;}gt+=max((q.y-hh)*.6,.03);if(gt>45.)break;}
      vec3 fog=vec3(.97,.93,.97);vec3 ld=normalize(vec3(-.4,.8,-.3));if(h&&t<tg){vec3 q=ro+rd*t;vec2 e2=vec2(.003,0);float k,x=st(q,k);vec3 n=normalize(vec3(st(q+e2.xyy,k)-x,st(q+e2.yxy,k)-x,st(q+e2.yyx,k)-x));vec3 al=m<1.5?vec3(.97,.95,.93):m<2.5?vec3(.86,.12,.20):m<3.5?vec3(1.,.97,.94):vec3(.96,.55,.68);c=al*(.62+.45*max(dot(n,ld),0.)+.15*n.y);c=mix(c,fog,1.-exp(-t*.028));}
      else if(tg<1e3){vec3 q=ro+rd*tg;float g=fbm(q.xz*vec2(9.,9.))*.5+n2(q.xz*vec2(60.,26.))*.5;c=mix(vec3(.22,.56,.20),vec3(.55,.86,.35),g);c*=.8+.35*S(-.3,.3,sin(q.x*.32+1.)*sin(q.z*.22));float sh=S(1.3,.4,abs(q.x+.35))*S(4.6,5.2,q.z)*S(12.,8.,q.z);c*=1.-.35*sh;c+=step(.985,h2(floor(q.xz*11.)))*vec3(1.,.95,.6)*.5*S(14.,3.,tg);c=mix(c,fog,1.-exp(-tg*.045));}
      // light from the open door
      {vec3 hp=vec3(0,4.7,10.95)-ro;float b=dot(hp,rd);vec3 w=ro+rd*(10.95/rd.z)-vec3(0,4.73,10.95);if(abs(w.x)<.46&&abs(w.y)<.98&&(!h||t>10.8))c=vec3(1.35,1.28,1.15);c+=vec3(1.,.93,.85)*.055/(length(hp-rd*b)*.8+.2);}return c;}''',tex=dict(ey=E),K=K,aa=2)
    if not P: return np.clip(con(im,1.02),0,1)
    im=np.clip(bloom(im*.93,.84,.30,(10,36,90)),0,1); q=cv2.resize(im,(250,312),interpolation=cv2.INTER_AREA); q=np.clip(con(q,1.12,.62)*np.array([1.02,.99,1.03],np.float32),0,1); q=grain(q,.045,.5,3,False)
    c=Cv(250,312); 
    for dx,dy,col,a in((1,1,'#3a3f66',.8),(0,0,'#ffffff',1)): c.text('you have been here before',125+dx,283+dy,'eb-garamond-latin-600',19,col,a,0,'m')
    q=over(q,c); ok,b=cv2.imencode('.jpg',(np.clip(q,0,1)*255).astype(np.uint8)[...,::-1],[1,17]); q=cv2.imdecode(b,1)[...,::-1].astype(np.float32)/255; o=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC); o=np.clip(o+(o-blur(o,3))*.55,0,1)
    c=Cv(); c.text("2003/07/19 04:12",690,60,'vt323',34,'#ff9a3c',.9,0,'m'); return np.clip(over(o,c),0,1)
def opart(K):
    x,y=XY(W*2,H*2); x,y=x/2,y/2; u,v=x-450,y-562
    if K:
        for cx,cy,r,s in((-120,-190,330,1),(190,270,250,1)):
            d=np.hypot(u-cx,v-cy); t=np.clip(d/r,0,1); z=np.sqrt(np.clip(1-t*t,0,1)); f=np.where(d<r,np.arcsin(t)/(math.pi/2)/np.maximum(t,1e-4),1.); f=lin(f,1.,sst(.96,1.,t)); u=cx+(u-cx)*f; v=cy+(v-cy)*f
        u=u+34*np.sin(v/118)+10*np.sin(v/47+1); v=v+26*np.sin(u/128+.6)
    a=np.sin(u*math.pi/30)*np.sin(v*math.pi/30); e=.10 if not K else .16; m=np.clip(a/e*.5+.5,0,1); im=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA); im=lin(hx('#0b0b0c'),hx('#f5f3ec'),im[...,None]); return np.clip(im,0,1)
def eyeball():
    return gl('''
    vec3 skin(vec2 p){float n=fbm(p*9.)*.5+fbm(p*30.)*.5;vec3 c=mix(vec3(.50,.30,.21),vec3(.72,.48,.35),n);vec2 g=p*vec2(46.,52.);vec2 i=floor(g),f=fract(g);float a=9.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 o=vec2(h2(i+vec2(x,y)),h2(i+vec2(x,y)+9.));a=min(a,length(vec2(x,y)+o-f));}c*=.86+.20*S(.0,.6,a);return c;}
    vec3 img(vec2 p){vec2 q=p-vec2(0,-.02);float up=.40*sqrt(max(1.-pow(abs(q.x+.04)/.76,2.1),0.))-.015;float lo=-.29*sqrt(max(1.-pow(abs(q.x-.02)/.76,2.4),0.));float in_=min(up-q.y,q.y-lo);in_=abs(q.x)<.76?in_:-1.;
      vec3 c=skin(p);float cr=abs(q.y-(.40*1.42*sqrt(max(1.-pow(abs(q.x+.04)/.90,2.2),0.))+.02));c*=1.-.55*S(.045,.0,cr)*S(.95,.5,abs(q.x));c*=1.-.35*S(.30,.0,-in_);c*=.75+.45*S(-1.,.9,p.y);c+=vec3(.16,.10,.07)*S(.10,.02,abs(q.y-lo+.06))*S(.7,.2,abs(q.x));
      if(in_>0.){vec2 e=q-vec2(.0,.045);float r=length(e);vec3 w=vec3(.86,.82,.80)*(1.-.45*S(.35,.85,length(q*vec2(.9,1.))));float ve=S(.030,.0,abs(fbm(q*vec2(5.,8.)+3.)-.5))*S(.32,.7,abs(q.x));w=mix(w,vec3(.75,.28,.25),ve*.45);c=w;
        if(r<.315){float a=atan(e.y,e.x);float f=fbm(vec2(a*9.,r*5.))*.6+fbm(vec2(a*30.,r*9.+4.))*.4;vec3 ir=mix(vec3(.20,.10,.03),vec3(.80,.50,.16),S(.25,.75,f));ir=mix(ir,vec3(.95,.70,.26),S(.17,.11,r+.04*f)*.8);ir*=S(.318,.270,r)*.9+.1;ir*=1.-.35*S(.0,.3,e.y+.05);float pu=S(.118,.108,r+.006*sin(a*21.));c=mix(ir,vec3(.012),pu);}
        // a lit window, and someone standing in it
        vec2 k=(e-vec2(-.10,.125));k.x+=k.y*.15;float wi=step(abs(k.x),.066)*step(abs(k.y),.078);float ba=step(.006,abs(k.x))*step(.006,abs(k.y+.004));float fg=step(length(k-vec2(.030,.004)),.014)+step(abs(k.x-.030),.018)*step(k.y,-.008);c=mix(c,vec3(1.,.97,.9),wi*ba*.95*(1.-min(fg,1.)));c+=.5*S(.030,.0,length(e-vec2(.14,-.13)));
        c*=.35+.65*S(.0,.15,up-q.y);c*=.75+.25*S(.0,.05,q.y-lo);}
      c=mix(c,vec3(.62,.30,.26),S(.030,.012,abs(in_+.006))*step(q.y,0.)*.8);c=mix(c,vec3(.04,.02,.015),S(.026,.008,abs(up-q.y))*step(abs(q.x),.78)*step(-.05,q.y)*.95);return c*1.12;}''',aa=2)
def glitch(K):
    im=eyeball(); c=Cv(); r=random.Random(6)
    for i in range(92):
        u=i/91; x=450+(u-.5)*850*.94; q=(x-450)/562.5; s=.40*math.sqrt(max(1-abs((q+.04)/.76)**2.1,0))-.035; y0=562-s*562.5; a=-math.pi/2+(u-.5)*1.9+r.uniform(-.10,.10); l=(92+70*math.sin(u*math.pi))*r.uniform(.72,1.1); c.curve([(x,y0),(x+math.cos(a)*l*.45+6*(u-.5),y0+math.sin(a)*l*.40),(x+math.cos(a+.12*(u-.5))*l,y0+math.sin(a)*l*1.02-14)],None,'#0a0605',3.4 if i%3 else 2.2)
    for i in range(50): u=i/49; x=450+(u-.5)*850*.86; q=(x-450)/562.5; s=-.29*math.sqrt(max(1-abs((q-.02)/.76)**2.4,0)); y0=586-s*562.5; a=math.pi/2-(u-.5)*1.5+r.uniform(-.14,.14); l=r.uniform(26,52); c.curve([(x,y0),(x+math.cos(a)*l*.5,y0+math.sin(a)*l*.5),(x+math.cos(a)*l,y0+math.sin(a)*l*.85)],None,'#0a0605',1.8,.85)
    im=over(im,c); im=sat(np.clip(im,0,1),.85)
    if not K: return grain(vig(im,.3),.02)
    im=lin(im,lum(im)[...,None]*np.array([.80,.95,1.15],np.float32),.75); R=np.random.default_rng(11)
    for (y0,h_,x0,w_,dr) in((92,150,80,560,1),(700,210,330,560,1),(420,70,0,900,1),(960,90,0,520,-1)):   # pixel sorting
        seg=im[y0:y0+h_,x0:x0+w_].copy(); l=lum(seg)
        for k in range(h_):
            e=np.where(l[k]>.30+.14*R.random())[0]
            if len(e)<30: continue
            a,b=e[0],min(e[-1],e[0]+int(R.integers(120,w_))); o=np.argsort(l[k,a:b])[::dr]; seg[k,a:b]=seg[k,a:b][o]
        im[y0:y0+h_,x0:x0+w_]=seg
    for _ in range(46): y0=int(R.integers(0,H-60)); h_=int(R.choice([3,6,10,18,34,56],p=[.25,.25,.2,.15,.1,.05])); im[y0:y0+h_]=np.roll(im[y0:y0+h_],int(R.normal(0,90)),1)
    o=im.copy(); o[...,0]=np.roll(im[...,0],(-3,24),(0,1)); o[...,2]=np.roll(im[...,2],(4,-26),(0,1)); im=o
    for _ in range(34):
        bw,bh=int(R.integers(1,9))*24,int(R.integers(1,4))*24; x0,y0=int(R.integers(0,(W-bw)//24))*24,int(R.integers(0,(H-bh)//24))*24; k=R.random()
        if k<.4: im[y0:y0+bh,x0:x0+bw]=im[(y0+120)%(H-bh):(y0+120)%(H-bh)+bh,(x0+200)%(W-bw):(x0+200)%(W-bw)+bw]
        elif k<.65: im[y0:y0+bh,x0:x0+bw,int(R.integers(0,3))]=1-im[y0:y0+bh,x0:x0+bw,int(R.integers(0,3))]
        elif k<.85: im[y0:y0+bh,x0:x0+bw]=hx(R.choice(['#00ffe1','#ff0055','#f4ff3a','#2b3bff']))*.9
        else: q=im[y0:y0+bh,x0:x0+bw].mean((0,1)); im[y0:y0+bh,x0:x0+bw]=q
    yy=np.arange(H)[:,None,None]; im=im*(.90+.10*np.sin(yy*math.pi/1.5)); return grain(np.clip(con(im,1.15,.45),0,1),.03)
def analog(K):
    im=gl('''
    float fig(vec3 p){p-=vec3(.10,0,10.2);float d=caps(p,vec3(0,1.05,0),vec3(.02,1.95,.03),.135);d=smin(d,caps(p,vec3(.02,2.0,.02),vec3(.06,2.28,-.02),.045),.05);d=smin(d,length((p-vec3(.10,2.44,-.04))*vec3(1.2,.86,1.))-.135,.04);for(int i=0;i<2;i++){float s=float(i)*2.-1.;d=smin(d,caps(p,vec3(s*.13,1.90,0),vec3(s*.30,1.15,.0),.045),.06);d=smin(d,caps(p,vec3(s*.30,1.15,0),vec3(s*.27,.36,-.10),.036),.03);d=min(d,caps(p,vec3(s*.27,.36,-.10),vec3(s*.25,.16,-.14),.020));d=smin(d,caps(p,vec3(s*.08,1.1,0),vec3(s*.10,0.,0),.062),.05);}return d;}
    float mp(vec3 p,out float m){m=1.;float d=min(1.18-abs(p.x),min(p.y,2.62-p.y));d=min(d,12.6-p.z);float z=mod(p.z+.6,3.1)-1.55;float f=abs(abs(p.x)-1.18);vec2 q=vec2(z,p.y-1.02);float fr=max(abs(box2(q,vec2(.47,1.04)))-.055,f-.045);if(fr<d){d=fr;m=2.;}float dr=max(box2(q,vec2(.44,1.0)),f-.010);if(dr<d){d=dr;m=3.;}
      float sk=max(abs(p.y-.07)-.07,f-.022);if(sk<d){d=sk;m=2.;}float la=max(length(vec2(p.x,mod(p.z,4.2)-2.1))-.17,abs(p.y-2.58)-.05);if(la<d){d=la;m=4.;}float ed=max(box2(vec2(p.x,p.y-1.02),vec2(.46,1.04)),abs(p.z-12.6)-.02);if(ed<d){d=ed;m=5.;}float g=K>.5?fig(p):9.;if(g<d){d=g;m=6.;}return d;}
    vec3 img(vec2 p){vec3 ro=vec3(-.22,1.48,.2),rd=normalize(vec3(p.x*.66+.02,p.y*.66-.04,1.));rd.xy=rot(.035)*rd.xy;float t=.05,d,m;for(int i=0;i<160;i++){d=mp(ro+rd*t,m);if(d<.001*t)break;t+=d*.85;}vec3 q=ro+rd*t;vec2 e=vec2(.002,0);float k,x=mp(q,k);vec3 n=normalize(vec3(mp(q+e.xyy,k)-x,mp(q+e.yxy,k)-x,mp(q+e.yyx,k)-x));
      vec3 al=vec3(.58,.56,.42);if(m<1.5){if(abs(n.x)>.5){al=q.y<.95?vec3(.22,.34,.28):vec3(.62,.60,.46);al*=.8+.4*fbm(q.zy*2.5);al=mix(al,al*.4,S(.55,.75,fbm(q.zy*vec2(1.2,.5)+4.)));if(abs(q.y-.95)<.02)al*=.5;}else if(n.y>.5){vec2 g=floor(q.xz*2.6);al=mod(g.x+g.y,2.)<.5?vec3(.42,.38,.30):vec3(.16,.15,.13);}else al=vec3(.50,.49,.42);}if(m==2.)al=vec3(.50,.42,.28);if(m==3.)al=vec3(.34,.22,.13)*(.8+.4*fbm(vec2(q.z*9.,q.y*1.4)));if(m==4.)al=vec3(.5);if(m==5.)al=vec3(.5,.5,.42);if(m==6.)al=vec3(.018);
      vec3 lp=ro+vec3(.1,.25,0.)-q;float l=length(lp);lp/=l;float sp=S(.62,.95,dot(-lp,normalize(vec3(.03,-.06,1.))));float ao=clamp(mp(q+n*.12,k)/.12,0.,1.)*.6+.4;vec3 c=al*max(dot(n,lp),0.)*sp*7.5/(1.+l*l*.55)*vec3(1.,.96,.82)*ao+al*.012*vec3(.5,.7,.9);
      if(K>.5&&m==5.)c+=vec3(.30,.34,.25)*(.6+.4*S(0.,2.,q.y));if(K>.5&&m==6.)c+=vec3(.012);if(K>.5){for(int i=0;i<2;i++){vec3 ep=vec3(.10+.10+(float(i)-.5)*.078,2.455,10.2-.17)-ro;float b=dot(ep,rd);float dd=length(ep-rd*b);c+=vec3(.95,1.,.92)*S(.013,.005,dd)*1.6+vec3(.6,.8,.7)*exp(-dd*55.)*.20;}}
      if(K<.5){c=al*(.45+.5*max(dot(n,normalize(vec3(.2,.9,-.4))),0.))*1.05*ao;if(m==4.)c=vec3(1.4);}return c;}''',K=K,aa=2)
    if not K: return grain(np.clip(im,0,1),.015)
    im=np.clip(aces(im*1.6),0,1); q=cv2.resize(im,(360,450),interpolation=cv2.INTER_AREA); c=Cv(360,450); c.text('REC',44,32,'vt323',30,'#f4f4f4'); c.O(28,32,6,'#ff2a1a'); c.text('AM 3:14',24,392,'vt323',30,'#f4f4f4'); c.text('OCT. 31 1994',24,418,'vt323',30,'#f4f4f4'); c.text('SP 0:41:07',338,32,'vt323',26,'#f4f4f4',1,0,'r')
    for i,(t,f,s) in enumerate((('रुकावट के लिए खेद है','khand-devanagari-600-normal',30),('SORRY FOR THE INTERRUPTION.','vt323',23),('DO NOT OPEN THE DOOR.','vt323',23))): c.text(t,182,306+(0,28,48)[i]+2,f,s,'#101010',.8,0,'m'); c.text(t,180,304+(0,28,48)[i],f,s,'#ffffff',1,0,'m')
    q=over(q,c); M_=np.array([[.299,.587,.114],[.596,-.274,-.322],[.211,-.523,.312]],np.float32); yiq=q@M_.T; R=np.random.default_rng(5)
    yiq[...,1:]=cv2.GaussianBlur(np.roll(yiq[...,1:],4,1),(0,0),sigmaX=6,sigmaY=1.2)*1.5; Y=yiq[...,0]; Y=cv2.GaussianBlur(Y,(0,0),sigmaX=.9,sigmaY=.3); Y=Y+(Y-cv2.GaussianBlur(Y,(0,0),sigmaX=2.5,sigmaY=.4))*.9; Y=Y+R.normal(0,.045,Y.shape)+cv2.GaussianBlur(R.normal(0,1,Y.shape),(0,0),sigmaX=3,sigmaY=.3)*.07; yiq[...,0]=Y
    q=(yiq@np.linalg.inv(M_).T).astype(np.float32); xx,yy=XY(360,450); jit=cv2.GaussianBlur(R.normal(0,1,(450,1)).astype(np.float32),(0,0),1.2)*1.3; band=np.exp(-((yy-150)/7)**2)*26*np.sin(yy*1.7)+np.exp(-((yy-434)/9)**2)*60; q=cv2.remap(q,(xx+jit+band).astype(np.float32),yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    for _ in range(16): y0=int(R.integers(0,449)); x0=int(R.integers(0,300)); w_=int(R.integers(12,110)); q[y0,x0:x0+w_]+=np.linspace(.9,.1,min(w_,360-x0))[:,None]
    q[146:155]+=R.random((9,360,1))**3*.8; q[430:]+=R.random((20,360,1))**4*.9; q=np.clip(q*np.array([.96,1.03,.98],np.float32)+.035,0,1); o=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR); y=np.arange(H)[:,None,None]; o=o*(.86+.14*np.sin(y*2*math.pi/2.5)); return vig(np.clip(bloom(o,.8,.25,(5,20)),0,1),.35)
def impossible(K):
    a=0. if K else .30; im=gl('''
    uniform float dummy;const float LL=5.;vec3 V;
    float arc(vec2 p,float w,float h){p.x=abs(p.x);float d=p.y>h?length(p-vec2(0,h))-w:p.x-w;return max(d,-p.y);}
    float mp(vec3 p,out float m){m=1.;float d=box(p-vec3(LL*.5,0,0),vec3(LL*.5+.5,.5,.5));d=min(d,box(p-vec3(LL,LL*.5,0),vec3(.5,LL*.5+.5,.5)));float b=box(p-vec3(LL,LL,LL*.5),vec3(.5,.5,LL*.5+.5));vec3 q=p-vec3(LL,LL,LL);b=max(b,-max(max(-(q.x-q.y),-(q.x-q.z)),-(q.z+.5)));d=min(d,b);
      // windows and doors cut into the walls
      vec3 w=p;w.x=mod(p.x+.5,1.)-.5;float cut=max(arc(vec2(w.x,p.y+.28),.17,.26),abs(p.z-.5)-.16);cut=max(cut,max(.6-p.x,p.x-LL+.6));d=max(d,-cut);w.y=mod(p.y+.5,1.)-.5;cut=max(arc(vec2(p.z,w.y+.28),.17,.26),abs(p.x-LL-.5)-.16);cut=max(cut,max(.6-p.y,p.y-LL+.6));d=max(d,-cut);w.z=mod(p.z+.5,1.)-.5;cut=max(arc(vec2(w.z,p.y-LL+.28),.17,.26),abs(p.x-LL-.5)-.16);cut=max(cut,max(.6-p.z,p.z-LL+1.5));d=max(d,-cut);
      // stairs along the bottom beam
      for(int i=0;i<5;i++){float f=float(i);float e=box(p-vec3(1.55+f*.30,.5+.09+f*.09,-.06),vec3(.15,.09+f*.09,.30));if(e<d){d=e;m=2.;}}float e=box(p-vec3(3.42,.5+.45,-.06),vec3(.42,.45,.30));if(e<d){d=e;m=2.;}
      // domes
      e=max(length((p-vec3(LL,LL+.5,0))*vec3(1,.86,1))-.40,LL+.5-p.y);e=min(e,max(cyl(p-vec3(LL,LL+.56,0),.44,.06),-9.));if(e<d){d=e;m=3.;}e=min(length(p-vec3(LL,LL+1.04,0))-.06,caps(p,vec3(LL,LL+.9,0),vec3(LL,LL+1.34,0),.018));if(e<d){d=e;m=3.;}
      // a small person with a red scarf
      vec3 h=p-vec3(3.42,1.40,-.02);e=max(length(h.xz)-.115*(1.-h.y*1.35),abs(h.y-.22)-.22);e=min(e,length(h-vec3(0,.50,0))-.085);if(e<d){d=e;m=4.;}e=min(tor(h-vec3(0,.415,0),.062,.030),box(h-vec3(-.13,.36,.07),vec3(.10,.02,.015)));if(e<d){d=e;m=5.;}
      // a tree on the top beam
      h=p-vec3(LL,LL+.5,2.2);e=caps(h,vec3(0,0,0),vec3(0,.45,0),.035);if(e<d){d=e;m=6.;}e=length((h-vec3(0,.78,0))*vec3(1.,.78,1.))-.36;if(e<d){d=e;m=7.;}h=p-vec3(LL,LL+.5,3.3);e=length((h-vec3(0,.2,0))*vec3(1.,1.1,1.))-.22;if(e<d){d=e;m=7.;}return d;}
    vec3 img(vec2 p){float a=K>.5?0.:.34;vec3 v=normalize(vec3(1.,1.,1.));float th=atan(v.z,v.x)+a*1.0,ph=asin(v.y)-a*.45;v=vec3(cos(ph)*cos(th),sin(ph),cos(ph)*sin(th));vec3 r=normalize(cross(vec3(0,1,0),v)),u=cross(v,r);vec3 c0=vec3(LL*.667,LL*.5,LL*.333);vec3 ro=c0+r*(p.x+.15)*4.9+u*(p.y-.06)*4.9+v*30.+u*(K>.5?-.25:.0);vec3 rd=-v;float t=0.,d,m;bool h=false;for(int i=0;i<190;i++){d=mp(ro+rd*t,m);if(d<.0016){h=true;break;}t+=d*.82;if(t>60.)break;}
      vec3 c=mix(vec3(.98,.80,.72),vec3(.42,.55,.66),S(-1.,1.,p.y));float sn=length(p-vec2(-.42,.58));c=mix(c,vec3(1.,.93,.82),S(.20,.197,sn));c+=vec3(.2,.12,.08)*exp(-sn*3.);for(int i=0;i<3;i++){float f=float(i);float y=-.62-f*.16+.05*sin(p.x*(2.+f)+f*2.);c=mix(c,mix(vec3(.80,.58,.62),vec3(.36,.36,.52),f/2.),S(.003,-.003,p.y-y)*.8);}
      if(h){vec3 q=ro+rd*t;vec2 e=vec2(.002,0);float k,x=mp(q,k);vec3 n=normalize(vec3(mp(q+e.xyy,k)-x,mp(q+e.yxy,k)-x,mp(q+e.yyx,k)-x));vec3 A=abs(n);vec3 f=n.y>.5?vec3(1.,.90,.78):(A.x>A.z?vec3(.90,.44,.42):vec3(.40,.28,.46));vec3 w=q;bool ins=(m<1.5)&&(A.x>A.z?(q.x<LL+.47&&q.x>LL-.2):(q.z<.47&&q.z>.2&&q.y<.6&&q.x<LL-.4));c=f;if(m<1.5){float gr=A.x>A.z?q.y*.04:q.y*.03;c*=.96+gr;if(n.y>.5){float g=min(abs(fract(q.x+.5)-.5),abs(fract(q.z+.5)-.5));c*=1.-.10*S(.49,.5,max(abs(fract(q.x)-.5),abs(fract(q.z)-.5)));}if(ins)c=vec3(.22,.14,.30);}
        if(m==2.)c=n.y>.5?vec3(1.,.95,.86):(A.x>A.z?vec3(.95,.62,.50):vec3(.62,.40,.52));if(m==3.)c=mix(vec3(.16,.42,.48),vec3(.98,.80,.42),S(.2,.9,dot(n,normalize(vec3(-.1,.8,.5)))));if(m==4.)c=mix(vec3(.20,.16,.30),vec3(.98,.95,.92),S(-.3,.6,dot(n,normalize(vec3(.5,.6,.2)))));if(m==5.)c=vec3(.92,.16,.16);if(m==6.)c=vec3(.40,.22,.22);if(m==7.)c=mix(vec3(.12,.40,.40),vec3(.60,.80,.52),S(-.4,.8,dot(n,normalize(vec3(.3,.9,.2)))));
        float s=1.;vec3 ld=normalize(vec3(.35,1.,-.25));float tt=.03;for(int i=0;i<24;i++){float k2=mp(q+n*.01+ld*tt,k);if(k2<.004){s=0.;break;}tt+=max(k2,.04);if(tt>3.)break;}if(n.y>.5&&K>.5)c*=.80+.20*s;else if(n.y>.5)c*=.80+.20*s;}
      return c;}''',K=K,aa=3)
    c=Cv(); 
    for x,y,s in((214,330,9),(250,300,12),(286,326,8)): c.P(f'M{x-s*2} {y-s*.6} Q{x-s*.8} {y-s} {x} {y} Q{x+s*.8} {y-s} {x+s*2} {y-s*.6} Q{x+s*.8} {y-s*.3} {x} {y+s*.5} Q{x-s*.8} {y-s*.3} {x-s*2} {y-s*.6}Z','#ffffff')
    im=over(im,c); return paper(np.clip(im,0,1),.025)
M=dict(surreal=surreal,psychedelic=psychedelic,dreamcore=dreamcore,opart=opart,glitch=glitch,analog=analog,impossible=impossible)
if __name__=='__main__': cli(M)
