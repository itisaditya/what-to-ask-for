from poster1 import *
def popart(K):
    P=K>.5; rd='#e3202a'; ye='#ffd21f'; bl='#1c5fc4'; bk='#111111'; sk='#f7c9b0'; w='#ffffff'
    c=Cv(bg=ye); 
    for i in range(26): a=i*math.pi*2/26; c.poly([(330,700),(330+math.cos(a)*1400,700+math.sin(a)*1400),(330+math.cos(a+math.pi/26)*1400,700+math.sin(a+math.pi/26)*1400)],'#ffe773')
    bg=c.rgb(); hand=Cv(); ln=Cv(); red=Cv(); blue=Cv(); wh=Cv()
    # a thumb coming down on the snooze button
    c=red; c.P('M120 1040 L160 800 Q170 760 220 752 L660 752 Q712 760 720 800 L764 1040Z',rd); c.P('M286 752 L304 686 Q310 668 330 666 L556 666 Q576 668 582 686 L600 752Z','#b5141d')
    b=blue; b.P('M900 60 L900 420 C820 470 740 500 700 520 L560 330 C640 250 760 140 900 60Z',bl)
    h=hand; hp='M690 380 C640 360 560 400 520 440 C470 490 400 560 380 620 C366 668 420 700 470 676 C520 650 560 600 604 580 C650 610 720 640 790 600 C830 576 860 530 900 500 L900 300 C820 300 760 340 690 380Z'; h.P(hp,sk); nl='M394 622 C402 590 436 560 466 548 C492 566 492 600 470 628 C446 660 404 664 394 622Z'
    wh.P(nl,'#ffd9de'); wh.P('M410 618 C418 594 440 574 462 566',None,w,9)
    k=ln; k.P(hp,None,bk,10); k.P(nl,None,bk,7); k.P('M604 580 C620 560 640 540 668 530 M560 470 C580 462 596 464 608 474 M544 492 C566 482 590 486 602 498 M700 636 C690 610 700 590 720 570',None,bk,7); k.P('M120 1040 L160 800 Q170 760 220 752 L660 752 Q712 760 720 800 L764 1040Z M286 752 L304 686 Q310 668 330 666 L556 666 Q576 668 582 686 L600 752Z',None,bk,11); k.P('M900 60 C760 140 640 250 560 330 L700 520 C740 500 820 470 900 420 M620 300 L760 480 M660 262 L806 450',None,bk,9)
    k.B(236,806,410,170,'#16241c',bk,11,r=12); 
    for x,t in((300,'0'),(384,'7'),(498,'4'),(582,'5')): pass
    k.text('07:45',441,892,'vt323',190,'#59ff6a',1,2,'m')
    for s,(x0,y0,x1,y1) in enumerate(((300,640,236,596),(344,610,306,540),(392,560,372,500),(250,690,170,680))): k.L(x0,y0,x1,y1,bk,11 if s%2 else 7)
    im=bg.copy()
    if P: im=tint(im,halftone(np.clip((XY()[1]-420)/700,0,1)*.9,15,45,.9),rd,.9)
    im=over(im,red); im=over(im,blue); ha=hand.arr()
    if P:
        sh=ha[1]*np.clip(.16+.55*sst(560,690,XY()[1]+.25*(XY()[0]-600))+.28*sst(380,330,XY()[1])*0,0,1); im=im*(1-ha[1][...,None])+hx('#fff3ea')*ha[1][...,None]; im=tint(im,halftone(np.where(ha[1]>.5,.34+.50*np.clip(sh*1.3-.2,0,1),0),11,15,1.)*ha[1],'#e8384a'); ba=blue.arr()[1]; im=tint(im,halftone(ba*np.clip((XY()[0]-520)/520,0,1)*.9,13,75,1.)*ba,'#0c2f74'); ra=red.arr()[1]; im=tint(im,halftone(ra*np.clip((XY()[0]-420)/420,0,1)*.8,13,45,1.)*ra,'#7a0a14')
    else: im=over(im,hand)
    im=over(im,wh); im=over(im,ln)
    # the word
    bub=Cv(); r=random.Random(7); p=[]; 
    for i in range(34): a=i*math.pi*2/34; q=1 if i%2==0 else .77+r.uniform(-.04,.04); p.append((352+math.cos(a)*(332+r.uniform(-14,26))*q,232+math.sin(a)*(208+r.uniform(-8,16))*q))
    bub.poly([(x+12,y+14) for x,y in p],bk); bub.poly(p,w,bk,10); bub.c.save(); bub.c.translate(352,232); bub.c.rotate(-.09); 
    for dx,dy,f in((9,10,bk),(0,0,rd)): bub.text('NOT',-6+dx,-72+dy,'bowlby-one',142,f,1,-2,'m'); bub.text('TODAY!',4+dx,62+dy,'bowlby-one',118,f,1,-3,'m')
    bub.c.restore(); im=over(im,bub); fr=Cv(); fr.B(9,9,882,1107,None,bk,18); im=over(im,fr); n=noise(5,4,3); return np.clip(im*(.965+.05*n)[...,None]*np.array([1.,.985,.94],np.float32),0,1)
def xerox(im,a=1.,seed=3,cell=0):
    g=lum(im); g=np.clip((con(g,1.9,.5)),0,1); n=noise(420,1,seed); s=noise(40,4,seed+1); g=np.clip((g+(n-.5)*.30*a+(s-.5)*.18*a-.5)*5+.5,0,1); return g
def punk(K):
    P=K>.5; pk='#ff2f6e'; bk='#0d0d0d'; w='#f3f1ea'; r=random.Random(8)
    # the portrait: a cat with a safety pin, shot on a photocopier
    f=gl('''
    float H(vec3 p,out float m){m=1.;vec3 q=p;float d=length(q*vec3(1.,1.08,1.1))-.62;q.x=abs(q.x);d=smin(d,length((q-vec3(.22,-.20,-.46))*vec3(1.,1.15,1.))-.20,.12);d=smin(d,length((q-vec3(.0,-.36,-.42))*vec3(1.,1.,1.))-.17,.12);
      vec3 e=q-vec3(.38,.55,.05);e.xy=rot(-.42)*e.xy;float ea=max(abs(e.x)*1.25+e.y*.62-.20,abs(e.z+.02+e.y*.1)-.06)*.75;ea=max(ea,-.25-e.y);ea=max(ea,-(max(abs(e.x)*1.4+e.y*.7-.13,e.z+.02)));d=smin(d,ea,.06);float ey=length((q-vec3(.235,.06,-.50)))-.125;if(ey<d){d=ey;m=2.;}float no=length((q-vec3(0,-.125,-.655))*vec3(.8,1.2,1.))-.045;if(no<d){d=no;m=3.;}d=min(d,9.);float ne=length((p-vec3(0,-1.15,.15))*vec3(.62,.55,.8))-.46;if(ne<d){d=smin(d,ne,.15);}float co=abs(length((p-vec3(0,-.74,.08)).xz)-.50)-.035;co=max(co,abs(p.y+.74)-.085);if(co<d){d=co;m=4.;}return d;}
    vec3 img(vec2 p){vec3 ro=vec3(.55,-.02,-3.2);vec3 f=normalize(vec3(0.,-.06,0.)-ro),rr=normalize(cross(vec3(0,1,0),f)),u=cross(f,rr);vec3 rd=normalize(f*2.05+rr*p.x+u*p.y);float t=1.5,d,m;bool h=false;for(int i=0;i<120;i++){d=H(ro+rd*t,m);if(d<.001){h=true;break;}t+=d*.7;if(t>6.)break;}if(!h)return vec3(1.);vec3 q=ro+rd*t;vec2 e=vec2(.002,0);float k,x=H(q,k);vec3 n=normalize(vec3(H(q+e.xyy,k)-x,H(q+e.yxy,k)-x,H(q+e.yyx,k)-x));
      vec3 l=normalize(vec3(-.8,.75,-.6));float v=max(dot(n,l),0.)*.95+.10;float fu=n2(vec2(atan(q.x,q.z)*60.,q.y*18.))*.5+n2(q.xy*70.)*.5;v*=.62+.55*fu;float st=S(.35,.75,sin(q.y*17.+abs(q.x)*9.*sign(.2-q.y)+fbm(q.xy*3.)*3.)*.5+.5);if(m<1.5)v*=1.-.55*st*S(-.2,.25,q.y);
      if(m==2.){vec3 c=vec3(sign(q.x)*.235,.06,-.50);vec3 o=normalize(q-c);vec3 g=normalize(vec3(.18,-.02,-1.));float a=acos(clamp(dot(o,g),-1.,1.));v=.85;vec3 sx=normalize(cross(vec3(0,1,0),g));float px=dot(o,sx),py=dot(o,cross(g,sx));if(length(vec2(px*3.4,py))<.62)v=.02;if(length(vec2(px+.25,py-.35))<.13)v=1.;if(a>1.05)v=.05;v*=S(.0,.1,.17-abs(q.y-.04)*1.);}
      if(m==3.)v=.06;if(m==4.)v=.06+.5*pow(max(dot(n,normalize(l-rd)),0.),9.);return vec3(clamp(v*1.35,0.,1.));}''',760,900,2)[...,0]
    tone=1-f; L_=Cv(760,900)
    for s in(-1,1):
        for i in range(4): L_.curve([(400+s*70,545+i*13),(400+s*210,505+i*30),(400+s*(330-i*10),470+i*52)],None,'#ffffff',3.2)
    im=flat(pk if P else w)
    if P:
        st=noise(2,3,4); im=im*(.93+.10*st[...,None]); bar=Cv(); bar.poly([(0,210),(900,120),(900,300),(0,400)],bk); bar.poly([(0,800),(900,700),(900,930),(0,1010)],w); im=tint(im,bar.arr()[1]*np.clip(noise(200,2,5)*2.6-.5,0,1),bk) if 0 else over(im,bar)
    ph=np.ones((H,W),np.float32); ph[130:1030,70:830]=f; cat=place((f<.985).astype(np.float32),450,580); cat=cv2.morphologyEx((cat>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(np.float32)
    if P:
        cut=cv2.dilate(cat,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25))); cut=np.clip((blur(cut,5)+(noise(26,3,9)-.5)*.5-.5)*12+.5,0,1); im=im*(1-.55*np.roll(blur(cut,4),(12,10),(0,1)))[...,None]; im=tint(im,cut,w); h=halftone(np.where(cat>.5,np.clip((1-ph)*1.12,0,1),0),7.5,30,1.22); h=np.clip(h+(noise(300,1,2)-.5)*.5*cat,0,1)*cat; im=tint(im,np.clip((h-.45)*6+.5,0,1),bk)
    else: im=im*(1-cat[...,None])+ph[...,None]*cat[...,None]
    if P:
        wk=Cv()
        for s_,x0 in((-1,392),(1,470)):
            for i in range(4): wk.curve([(x0,604+i*8),(x0+s_*90,588+i*16-18),(x0+s_*(196-i*12),566+i*34)],None,'#ffffff',4.2)
        wk.P('M428 606 L428 630 C416 648 394 648 384 636 M428 630 C440 648 462 648 472 636',None,bk,6); im=over(im,wk)
    c=Cv(); tape=lambda x,y,a,w_,h_=40:(c.push(x,y,a),c.B(-w_/2,-h_/2,w_,h_,'#e9e2c4',a=.80),c.pop())
    def rans(t,x,y,sz,sp,seed):
        q=random.Random(seed); F=('anton','ultra','alfa-slab-one','courier-prime-latin-700','bodoni-moda-latin-900','rubik-mono-one','special-elite','abril-fatface','big-shoulders-display-latin-900','playfair-display-latin-900-italic')
        for i,ch in enumerate(t):
            if ch==' ': x+=sz*.42; continue
            s_=sz*q.uniform(.82,1.16) if P else sz; m=txt(ch,q.choice(F) if P else 'inter-latin-700',s_); h_,w_=m.shape; inv=q.random(); a=q.uniform(-.12,.12) if P else 0
            if P: z=lambda:q.uniform(-5,5); pd=sz*.13; c.push(x+w_/2,y+q.uniform(-9,9),a); c.poly([(-w_/2-pd+z()+5,-h_/2-pd+z()+6),(w_/2+pd+z()+5,-h_/2-pd+z()+6),(w_/2+pd+z()+5,h_/2+pd+z()+6),(-w_/2-pd+z()+5,h_/2+pd+z()+6)],'#000000',a=.35); bgc,fgc=((w,bk),(bk,w),('#ffe04a',bk),(w,'#d81e4c'))[int(inv*4)]; c.poly([(-w_/2-pd+z(),-h_/2-pd+z()),(w_/2+pd+z(),-h_/2-pd+z()),(w_/2+pd+z(),h_/2+pd+z()),(-w_/2-pd+z(),h_/2+pd+z())],bgc); ink(c,m,0,0,fgc,1,'m'); c.pop()
            else: ink(c,m,x+w_/2,y,bk,1,'m')
            x+=w_+sz*(sp if P else .08)
    if P: rans('NO',50,122,138,.22,3); rans('MASTERS',322,122,62,.34,5); rans('NINE LIVES LEFT',70,1016,58,.30,12)
    else: rans('NO MASTERS',60,110,110,0,3); rans('nine lives left',60,1050,46,0,12)
    if P:
        tape(96,44,-.5,150); tape(830,220,.7,140); tape(120,930,.35,150); c.push(794,814,-.13); c.text('SAT 9PM',0,0,'permanent-marker',44,bk,1,0,'m'); c.text('bring earplugs',0,36,'permanent-marker',21,bk,1,0,'m'); c.pop()
        # safety pin through the ear
        c.push(612,330,.62); c.P('M-60 0 C-60 -22 -30 -22 -30 0 L-30 4 M-60 0 L70 0 M-30 4 L78 22',None,w,9); c.P('M66 -8 L96 -8 Q106 10 96 30 L66 30Z',w,bk,3); c.pop()
        for _ in range(9): x,y,a=r.uniform(20,880),r.uniform(20,1100),r.uniform(0,3); c.push(x,y,a); c.B(-11,-2,22,4,'#c9c9c9','#333333',1); c.pop()
        sp=[(820,620)]; 
        for x,y,q in((800,640,60),(60,700,44)):
            for i in range(40): a,d=r.uniform(0,6.28),abs(r.gauss(0,q)); c.O(x+math.cos(a)*d,y+math.sin(a)*d,r.uniform(1,7)*(1-min(d/q/3,.8)),bk)
    im=over(im,c)
    if P: g=noise(420,1,21); d=np.clip((noise(330,2,22)-.80)*30,0,1); im=lin(im,hx(bk)*np.ones_like(im),d[...,None]*.8); l=np.clip((noise(1.,2,23,ax=60,ay=.5)-.74)*9,0,1)*.28; im=lin(im,hx(w)*np.ones_like(im),l[...,None]); im=im*(.93+.10*g)[...,None]; return np.clip(con(im,1.06,.5),0,1)
    return np.clip(im,0,1)
def memphis(K):
    P=K>.5; pk='#ff7fb0'; te='#16b5a8'; ye='#ffd12e'; bl='#2746d8'; co='#ff5a3c'; bk='#111111'; w='#fffaf2'; li='#c9b6f2'; c=Cv(bg='#f7c9dc' if P else '#f3d7e2')
    r=random.Random(5)
    def pat(k,x0,y0,x1,y1,f=bk):
        if not P or k is None: return
        if k=='squig':
            q=random.Random(int(x0+y0)); 
            for _ in range(int((x1-x0)*(y1-y0)/1500)): x,y,a=q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(0,3.1); c.push(x,y,a); c.curve([(-15,0),(-8,-7),(0,0),(8,7),(15,0)],None,f,5); c.pop()
        if k=='dots': [c.O(x+(13 if j%2 else 0),y,5.6,f) for j,y in enumerate(np.arange(y0,y1,18)) for x in np.arange(x0,x1,26)]
        if k=='stripe': [c.L(x,y0-20,x,y1+20,f,11) for x in np.arange(x0-300,x1+300,24)]
        if k=='diag': [c.L(x,y0-20,x+(y1-y0)+40,y1+20,f,9) for x in np.arange(x0-(y1-y0)-40,x1,23)]
        if k=='grid': [c.L(x,y0,x,y1,f,4) for x in np.arange(x0,x1,26)]; [c.L(x0,y,x1,y,f,4) for y in np.arange(y0,y1,26)]
        if k=='check': [c.B(x,y,20,20,f) for i,x in enumerate(np.arange(x0,x1,20)) for j,y in enumerate(np.arange(y0,y1,20)) if (i+j)%2==0]
        if k=='bact':
            q=random.Random(int(x0*3+y0)); 
            for _ in range(int((x1-x0)*(y1-y0)/560)): x,y,a=q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(0,3.1); l=q.uniform(5,13); c.L(x-math.cos(a)*l,y-math.sin(a)*l,x+math.cos(a)*l,y+math.sin(a)*l,f,6.5)
    def shape(d,f,k,bb,pf=bk,o=True):
        c.c.save(); svgpath(c.c,d); c.c.clip(); c.src(f); c.c.paint(); pat(k,*bb,pf); c.c.restore()
        if o: c.P(d,None,bk,7)
    pat('squig',0,0,900,1125,te)
    c.B(0,872,900,253,w); c.c.save(); c.B(0,872,900,253,clip=True); pat('check',0,872,900,1125,'#111111') if 0 else pat('grid',0,872,900,1125,'#1b1b1b'); c.c.restore(); c.L(0,872,900,872,bk,8)
    # a tea trolley nobody needs: lamp, shelf, cup
    shape('M120 872 L120 640 L360 640 L360 872Z',ye,'bact',(120,640,360,872)); shape('M360 872 L360 560 L560 560 L560 872Z',te,'stripe',(360,560,560,872),w); shape('M560 872 L800 872 L800 700 L560 560Z',co,'dots',(540,540,820,880),w)
    shape('M92 600 L388 600 L388 640 L92 640Z',bl,None,(0,0,1,1)); shape('M340 520 L600 520 L600 560 L340 560Z',pk,None,(0,0,1,1))
    for x,f in((170,co),(310,bl),(420,ye),(520,li),(640,ye),(760,te)): c.O(x,900,34,f,bk,7); c.O(x,900,10,bk)
    # lamp
    c.P('M208 600 C150 520 270 470 214 396 C170 330 280 300 260 236',None,bk,26); c.P('M208 600 C150 520 270 470 214 396 C170 330 280 300 260 236',None,co,13)
    shape('M130 240 L390 240 L330 96 L190 96Z',w,'diag',(120,80,400,250),bl); c.O(260,262,24,ye,bk,7)
    # cup, steam made of zigzag
    shape('M396 520 L412 396 L548 396 L564 520Z',w,'check',(390,390,570,530),bk); c.P('M554 420 C620 410 630 486 558 494',None,bk,22); c.P('M554 420 C620 410 630 486 558 494',None,ye,9)
    for x,f in((440,pk),(500,bl)): c.P(f'M{x} 370 L{x+26} 338 L{x-8} 312 L{x+26} 280 L{x-8} 252 L{x+22} 222',None,bk,19); c.P(f'M{x} 370 L{x+26} 338 L{x-8} 312 L{x+26} 280 L{x-8} 252 L{x+22} 222',None,f,10)
    # things floating because they can
    shape('M640 330 C640 210 850 210 850 330Z',li,'dots',(630,200,860,340),bl); shape('M706 420 L846 470 L738 560Z',ye,'diag',(690,400,860,570),co); c.O(684,130,56,te,bk,7); c.O(684,130,24,co,bk,7); 
    c.push(794,120,.5); shape('M-46 -46 L46 -46 L46 46 L-46 46Z',co,'bact',(-50,-50,50,50),w); c.pop(); c.push(80,450,.3); shape('M-30 -90 L30 -90 L30 90 L-30 90Z',pk,'stripe',(-40,-100,40,100),bk); c.pop()
    c.P('M590 640 q18 -26 36 0 t36 0 t36 0 t36 0',None,w,11) if not P else None
    for i,(ch,f) in enumerate(zip('TEA?',(bl,co,te,bk))): 
        x=150+i*200; m=txt(ch,('bowlby-one','alfa-slab-one','rubik-mono-one','bowlby-one')[i],168); 
        if P: ink(c,m,x+11,1018+11,bk,1,'m',(-.1,.07,-.05,.14)[i])
        ink(c,m,x,1018,f if P else bk,1,'m',(-.1,.07,-.05,.14)[i] if P else 0)
    im=c.rgb(); g=noise(300,1,4); return np.clip(im*(.97+.05*(g-.0)-.02)[...,None],0,1)
M=dict(popart=popart,punk=punk,memphis=memphis)
if __name__=='__main__': cli(M)
