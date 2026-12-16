from india1 import *
def miniature(K):
    P=K>.5; go='#e8b23a'; k='#2a1a14'; x,y=XY(); r=random.Random(7); C=(lambda a,b:a) if P else (lambda a,b:b)
    c=Cv(bg=C('#c8402c','#a89a8a')); 
    # painted margin: gold leaves on red, as if the story needed a garden to sit in
    if P:
        c.B(16,16,868,1093,None,go,3); 
        for i in range(19):
            for yy in(50,1075): X=40+i*45.6; c.O(X,yy,8,'#f7d9d0',go,1.6); [c.O(X+math.cos(a)*11,yy+math.sin(a)*11,5,'#f2a0a8',go,1) for a in np.arange(0,6.28,1.257)]; c.O(X,yy,3.4,go); (c.curve([(X+14,yy),(X+22,yy-(9 if i%2 else -9)),(X+32,yy)],None,go,2) if i<18 else None)
        for i in range(21):
            for xx in(50,850): Y=98+i*46.4; c.O(xx,Y,8,'#f7d9d0',go,1.6); [c.O(xx+math.cos(a)*11,Y+math.sin(a)*11,5,'#f2a0a8',go,1) for a in np.arange(0,6.28,1.257)]; c.O(xx,Y,3.4,go); (c.curve([(xx,Y+14),(xx+(9 if i%2 else -9),Y+23),(xx,Y+32)],None,go,2) if i<20 else None)
    c.B(84,84,732,957,C('#16244f','#8a8f96'),C(go,'#8a7f70'),5); c.c.save(); c.B(87,87,726,951,clip=True)
    c.B(84,84,732,600,c.lg(0,84,0,640,(0,C('#0f1a44','#7f858c')),(.6,C('#1f3a78','#979ca0')),(1,C('#4a6aa0','#a9aca8'))))
    if P:
        [c.O(r.uniform(90,810),r.uniform(90,420),r.uniform(.8,2),'#fff6da',a=r.uniform(.5,1)) for _ in range(150)]
        # rain clouds, curled at the edges and lit in gold
        for (X,Y,s) in((230,186,1.2),(420,150,.9),(660,250,1.1),(770,190,.9)):
            for dx,dy,q in((-70,16,38),(-28,-6,48),(26,2,44),(72,18,36),(0,28,50)): c.O(X+dx*s,Y+dy*s,q*s,'#33436f',go,2)
            for dx,dy,q in((-70,16,38),(-28,-6,48),(26,2,44),(72,18,36),(0,28,50)): c.O(X+dx*s,Y+dy*s+2,q*s-3,'#33436f'); c.curve([(X+(dx-q*.5)*s,Y+dy*s),(X+(dx-q*.1)*s,Y+(dy-q*.5)*s),(X+(dx+q*.4)*s,Y+(dy-q*.2)*s),(X+(dx+q*.1)*s,Y+(dy+q*.1)*s)],None,'#8fa0c8',2)
        for p in(((300,236),(282,290),(304,300),(276,368),(296,376),(262,440)),((690,300),(704,340),(684,352),(700,398))): c.poly(p,None,go,3.4,close=False); c.poly(p,None,'#fff3c0',1.2,close=False)
    c.O(590,158,44,C('#fff3d0','#c9c6bc'),C(go,'#8a7f70'),3)
    # distant hill with trees in rows
    c.P('M84 560 C200 470 330 500 450 530 C590 560 700 480 816 520 L816 700 L84 700Z',C('#2f6a4a','#8f988a')); 
    for i in range(26): X=96+i*29; Y=560-30*math.sin(i*.5)-r.uniform(0,16); c.L(X,Y+22,X,Y+44,C('#5a3a24','#7f786c'),3); c.O(X,Y+8,17,C(('#4f9a4a','#2f7f4f','#7fae3f')[i%3],('#9aa394','#8f988a','#a3a898')[i%3]),C('#173a2a','#7a8074'),1.4,ry=22); ([c.O(X+math.cos(a)*q,Y+8+math.sin(a)*q*1.3,1.7,'#d8e07a') for q in(5,11) for a in np.arange(0,6.28,.8 if q>6 else 1.5)] if P else None)
    # pavilion
    wh=C('#f7efe2','#c9c4b8'); sh=C('#d9c8b4','#b4ada0'); [c.B(X,440,22,330,wh,k,1.8) for X in(120,286)]; 
    c.P('M96 440 L336 440 L322 408 L110 408Z',wh,k,2); c.P('M118 408 C118 330 160 300 206 290 L206 262 L226 262 L226 290 C272 300 314 330 314 408Z',wh,k,2.2); c.L(216,262,216,232,C(go,'#9a8f7a'),5); c.O(216,230,6,C(go,'#9a8f7a')); ([c.curve([(216+s*q*96,406),(216+s*q*98,346),(216+s*q*20,296)],None,sh,2.4) for s in(-1,1) for q in(.25,.55,.85)],c.B(104,414,224,10,go)) if P else None
    c.P('M142 770 L142 520 C150 500 160 498 168 484 C180 496 200 476 214 462 C228 476 248 496 260 484 C268 498 278 500 286 520 L286 770Z',C('#8f1f2c','#8f8478')); c.P('M120 520 L142 520 C150 500 160 498 168 484 C180 496 200 476 214 462 C228 476 248 496 260 484 C268 498 278 500 286 520 L308 520 L308 452 L120 452Z',wh,k,1.8)
    if P: [ (c.O(160+i*27+(13 if j%2 else 0),552+j*30,5,go),[c.O(160+i*27+(13 if j%2 else 0)+math.cos(a)*8,552+j*30+math.sin(a)*8,2.4,'#f2a0a8') for a in np.arange(0,6.28,1.57)]) for j in range(7) for i in range(5) if 148<160+i*27+(13 if j%2 else 0)<282]; [c.P(f'M{128+i*22} 470 q5 -8 10 0 q-5 8 -10 0Z',C('#2f6a4a','#888')) for i in range(8)]
    c.B(150,700,130,70,C('#e8a23a','#b0a68f'),k,2,r=10); (c.B(158,712,114,46,'#c8402c',go,2,r=8) if P else None)
    # terrace: the floor is drawn from above because that is the best view of a carpet
    c.B(84,770,732,274,wh,k,2); ([c.L(84,770+i*27,816,770+i*27,sh,1.4) for i in range(1,10)],[c.L(84+i*61,770,84+i*61,1044,sh,1.4) for i in range(1,12)]) if P else None
    for i in range(12): X=340+i*40.5; c.B(X,690,34,80,wh,k,1.6); (c.P(f'M{X+6} 764 L{X+6} 716 Q{X+17} 696 {X+28} 716 L{X+28} 764Z',C('#1f6a6a','#9aa09a'),k,1.2) if P else None)
    c.B(334,680,482,12,wh,k,1.8)
    c.B(250,812,470,196,C('#1f5a8a','#96999a'),k,2.2); c.B(264,826,442,168,C('#c8402c','#a39a8f'),C(go,'#8a7f70'),2.4); c.B(292,850,386,120,C('#173a5a','#8f9294'),C(go,'#8a7f70'),2)
    if P:
        [c.O(257+i*14.4,819+q*182,3.4,go) for i in range(33) for q in(0,1)]; [c.O(257+q*456,826+i*14,3.4,go) for i in range(13) for q in(0,1)]
        for i in range(22):
            for q in(838,982): X=274+i*20.4; c.O(X,q,5.6,'#f7d9d0',go,1); c.O(X,q,2,k)
        for i in range(9):
            for j in range(3): X,Y=316+i*42,872+j*38; [c.push(X,Y,a) or c.P('M0 0 C7 -5 7 -13 0 -17 C-7 -13 -7 -5 0 0Z',('#f2a0a8','#e8b23a')[(i+j)%2]) or c.pop() for a in np.arange(0,6.28,1.257)]; c.O(X,Y,3.4,'#f7efe2')
    # she is reading the same message again
    sk=C('#c98a5a','#b09a84'); sk2=C('#a56a40','#9c8873'); gh=C('#1f8a5a','#9aa294'); ch=C('#e8702a','#b5a08a'); X,Y=508,838
    c.P(f'M{X-96} {Y+66} C{X-120} {Y-30} {X-60} {Y-70} {X-22} {Y-92} L{X+34} {Y-92} C{X+74} {Y-60} {X+128} {Y+10} {X+120} {Y+66} C{X+60} {Y+88} {X-50} {Y+88} {X-96} {Y+66}Z',gh,k,2.6)
    if P: [c.curve([(X+6+i*3,Y-84),(X+i*17,Y-10),(X+i*23,Y+74)],None,('#e8b23a','#2fa878')[i%2],2.2) for i in range(-4,6)]; c.P(f'M{X-96} {Y+66} C{X-50} {Y+88} {X+60} {Y+88} {X+120} {Y+66}',None,go,9); [c.O(X-84+i*21.6,Y+72+12*math.sin(i/9*3.14),3,'#c8402c') for i in range(10)]
    c.P(f'M{X-22} {Y-92} C{X-40} {Y-150} {X-34} {Y-186} {X-16} {Y-204} L{X+34} {Y-204} C{X+46} {Y-176} {X+42} {Y-130} {X+34} {Y-92}Z',ch,k,2.4); c.P(f'M{X-18} {Y-122} C{X} {Y-114} {X+20} {Y-114} {X+37} {Y-122} L{X+34} {Y-92} L{X-22} {Y-92}Z',sk); 
    c.P(f'M{X-8} {Y-204} L{X-10} {Y-236} L{X+18} {Y-236} L{X+24} {Y-204}Z',sk,k,1.8)
    # profile head
    c.P(f'M{X+34} {Y-240} C{X+30} {Y-222} {X+4} {Y-218} {X-16} {Y-226} C{X-26} {Y-222} {X-36} {Y-226} {X-34} {Y-238} L{X-42} {Y-244} L{X-38} {Y-252} L{X-52} {Y-262} C{X-48} {Y-272} {X-42} {Y-284} {X-42} {Y-296} C{X-34} {Y-330} {X+26} {Y-334} {X+42} {Y-296} C{X+50} {Y-270} {X+46} {Y-252} {X+34} {Y-240}Z',sk,k,2.2)
    c.P(f'M{X-40} {Y-296} C{X-32} {Y-334} {X+34} {Y-340} {X+50} {Y-296} C{X+60} {Y-240} {X+56} {Y-170} {X+74} {Y-110} C{X+52} {Y-112} {X+40} {Y-150} {X+34} {Y-206} C{X+26} {Y-250} {X+10} {Y-280} {X-40} {Y-296}Z','#14100f',k,1.6)
    c.P(f'M{X-42} {Y-300} C{X-30} {Y-346} {X+40} {Y-350} {X+58} {Y-300} C{X+84} {Y-220} {X+92} {Y-120} {X+138} {Y+20} C{X+104} {Y+20} {X+78} {Y-40} {X+62} {Y-120} C{X+54} {Y-220} {X+50} {Y-290} {X-42} {Y-300}Z',C('#f2c14a','#c0b49c'),k,1.8,a=.86 if P else 1.)
    c.P(f'M{X-34} {Y-270} C{X-24} {Y-282} {X-6} {Y-280} {X+6} {Y-268} C{X-8} {Y-262} {X-24} {Y-262} {X-34} {Y-270}Z','#f7efe2',k,1.8); c.O(X-18,Y-271,5.4,k); c.curve([(X-38,Y-286),(X-20,Y-294),(X+8,Y-282)],None,k,3); c.curve([(X+4,Y-268),(X+16,Y-266)],None,k,2.4); c.curve([(X-40,Y-246),(X-28,Y-246)],None,'#a02a2a',3.4)
    if P: c.O(X-40,Y-256,4.6,None,go,1.8); c.O(X+22,Y-250,9,go,k,1.4); [c.O(X+22,Y-238+i*7,3.4,go) for i in range(3)]; [c.O(X-14+i*6.4,Y-200+7*math.sin(i/6*3.14),3.2,('#f7efe2',go)[i%2],k,.8) for i in range(8)]; [c.O(X-18+i*7.4,Y-180+15*math.sin(i/7*3.14),3.6,('#c8402c','#f7efe2')[i%2],k,.8) for i in range(8)]; c.curve([(X-30,Y-314),(X-34,Y-300),(X-36,Y-290)],None,go,2.4); c.O(X-37,Y-286,4,'#c8402c')
    c.P(f'M{X+34} {Y-190} C{X+56} {Y-170} {X+42} {Y-130} {X+6} {Y-126} L{X-40} {Y-150} L{X-34} {Y-166} L{X+4} {Y-146} C{X+18} {Y-150} {X+18} {Y-170} {X+14} {Y-186}Z',sk,k,2); c.P(f'M{X-18} {Y-196} C{X-44} {Y-176} {X-60} {Y-150} {X-64} {Y-138} L{X-44} {Y-132} C{X-38} {Y-146} {X-22} {Y-158} {X-8} {Y-168}Z',sk,k,2)
    if P: [c.O(X-34+i*5,Y-158+i*3,3,go) for i in range(4)]; [c.O(X-50+i*5,Y-146+i*3,3,go) for i in range(3)]
    c.push(X-70,Y-160,-.32); c.B(-13,-28,26,50,'#14100f',C(go,'#777'),2,r=4); c.B(-9.5,-24,19,42,C('#bfe6ff','#d6d6d2'),r=2); (([c.B(-7,-20+i*8,(11,8,13,6)[i],4.6,'#2f8a5a' if i%2 else '#ffffff',r=2) for i in range(4)]) if P else None); c.pop()
    c.P(f'M{X-72} {Y-140} C{X-62} {Y-150} {X-48} {Y-150} {X-42} {Y-140} C{X-46} {Y-130} {X-62} {Y-128} {X-72} {Y-140}Z',sk,k,1.6)
    # bolster, fruit, lamp, peacock on the rail who already knows
    c.O(X+150,Y+36,30,C('#8f1f5a','#a08f94'),k,2,ry=26); c.P(f'M{X+150} {Y+10} L{X+226} {Y+10} C{X+240} {Y+20} {X+240} {Y+54} {X+226} {Y+62} L{X+150} {Y+62}Z',C('#8f1f5a','#a08f94'),k,2); c.O(X+150,Y+36,17,C(go,'#b0a68f'),k,1.6,ry=15)
    c.P('M318 900 C318 930 400 930 400 900Z',C('#2f6fb0','#9aa0a4'),k,2); [c.O(336+i*16,892-abs(i-1.5)*-4,11,C(('#e8702a','#f2c14a','#c8402c','#e8a23a')[i],'#b5a894'),k,1.6) for i in range(4)]
    if P:
        c.P('M690 690 C680 640 720 620 724 590 C726 566 752 560 764 576 C776 590 766 604 756 610 C758 640 770 660 756 690Z','#1f5fae',k,2.2); c.P('M762 578 L782 584 L764 590Z',go,k,1.2); c.O(752,580,3,k); [c.L(744,562,736+i*8,540,k,1.4) or c.O(736+i*8,538,3.4,'#2fa878',k,.8) for i in range(4)]; 
        for i in range(9): a=2.2+i*.10; ex,ey=704+math.cos(a)*(150+i*4),664+math.sin(a)*(150-i*2)+60; c.curve([(706,680),((706+ex)/2-10,(680+ey)/2-14),(ex,min(ey,800))],None,'#2f8a5a',5); c.O(ex,min(ey,800),8,'#e8b23a',k,1); c.O(ex,min(ey,800),4.4,'#1f3f8a')
    for X1 in(384,): c.L(X1,770,X1,700,C(go,'#9a8f7a'),6); c.O(X1,700,12,C(go,'#9a8f7a'),k,1.6,ry=6); (c.P(f'M{X1-6} 692 Q{X1} 664 {X1+6} 692Z','#fff3c0') if P else None)
    c.c.restore(); c.B(84,84,732,957,None,C(go,'#8a7f70'),5); (c.B(92,92,716,941,None,go,1.4),c.B(76,76,748,973,None,k,1.6)) if P else None
    im=c.rgb(); n=noise(200,2,5); s=noise(9,4,6); im=im*(.95+.06*n+.05*(s-.5))[...,None]
    if P: ph=np.exp(-(((x-438)/60)**2+((y-660)/70)**2)); im=im+ph[...,None]*hx('#9fd8ff')*.20; im=sat(im,1.12)
    return np.clip(im*np.array([1.,.985,.94],np.float32),0,1)
def ajrakh(K):
    body='''
    float pet(vec2 p,float n,float r,float w){float a=atan(p.y,p.x),q=PI/n;a=mod(a+q,2.*q)-q;vec2 u=length(p)*vec2(cos(a),sin(a));return length((u-vec2(r*.5,0.))*vec2(1.,r/w*.5))-r*.5;}
    float star(vec2 p,float n,float r,float m){float an=PI/n,en=PI/m;vec2 acs=vec2(cos(an),sin(an)),ecs=vec2(cos(en),sin(en));float bn=mod(atan(p.x,p.y),2.*an)-an;p=length(p)*vec2(cos(bn),abs(sin(bn)));p-=r*acs;p+=ecs*clamp(-dot(p,ecs),0.,r*acs.y/ecs.y);return length(p)*sign(p.x);}
    // 0 cloth, 1 indigo, 2 madder, 3 black
    float tile(vec2 p){p=p;vec2 a=abs(p);float c=1.;float r=length(p);
      float s8=star(p,8.,.95,3.2);if(s8<.0)c=0.;if(s8<-.035)c=2.;if(s8<-.075)c=0.;if(s8<-.10)c=3.;
      float f=pet(p,8.,.72,.30);if(f<.0)c=0.;if(f<-.028)c=1.;if(f<-.07)c=0.;if(f<-.09)c=2.;
      f=pet(rot(PI/8.)*p,8.,.50,.20);if(f<.0)c=0.;if(f<-.024)c=3.;if(f<-.05)c=0.;
      if(r<.215)c=0.;if(r<.185)c=2.;if(r<.12)c=0.;if(r<.095)c=3.;f=pet(p,8.,.085,.05);if(f<0.)c=0.;
      float an=atan(p.y,p.x);float k=length(vec2(r-.82,(mod(an+PI/16.,PI/8.)-PI/16.)*.82));if(s8>.02&&k<.034)c=0.;if(s8>.02&&k<.015)c=2.;
      vec2 q=1.-a;float rq=length(q);f=pet(vec2(q.x,q.y),8.,.46,.20);if(f<0.)c=0.;if(f<-.024)c=2.;if(f<-.055)c=0.;if(rq<.17)c=0.;if(rq<.14)c=3.;if(rq<.07)c=0.;if(rq<.04)c=2.;
      float e=min(q.x,q.y);if(e<.030)c=0.;if(e<.012)c=3.;
      q=vec2(max(a.x,a.y),min(a.x,a.y));vec2 u=vec2(q.x-.86,q.y);float tri=max(abs(u.y)*1.-.10+u.x*.9,-u.x-.06);if(tri<0.&&s8>.02)c=0.;if(tri<-.02&&s8>.02)c=2.;u=abs(q-vec2(.90,.22));if(length(u)<.030)c=0.;return c;}
    float band(vec2 p,float w){float c=2.;float y=abs(p.y)/w;if(y>.93)return 3.;if(y>.86)return 0.;if(y>.74)return mod(p.x*9.,1.)<.5?0.:1.;if(y>.68)return 0.;vec2 q=vec2(mod(p.x/w*.72+.5,1.)-.5,p.y/w);float f=length(q*vec2(1.2,1.))-.46;if(f<0.)c=0.;if(f<-.05)c=1.;f=pet(q*1.5,6.,.52,.30);if(f<0.)c=0.;if(f<-.05)c=2.;if(length(q)<.11)c=0.;if(length(q)<.07)c=3.;vec2 g=vec2(abs(q.x)-.5,q.y);f=length(vec2(abs(g.x),abs(g.y)-.36))-.11;if(f<0.)c=0.;if(f<-.05)c=3.;return c;}
    vec3 img(vec2 p){vec2 u=p;u+=.0022*vec2(fbm(p*60.),fbm(p*60.+9.))-.0011;float wob=(fbm(p*2.2)-.5)*.020;u+=wob;float c;
      if(p.y>.705){c=band(vec2(u.x*1.+.0,u.y-.852),.147);}else if(p.y<-.705){c=band(vec2(u.x,u.y+.852),.147);}
      else{float s=.2855;vec2 g=u/s;vec2 id=floor((g+1.)*.5);vec2 q=g-id*2.;
        if(K<.5){vec2 z=q;q=q*.5+.5;float h=h2(id+3.);q=h<.25?q:h<.5?vec2(q.y,1.-q.x):h<.75?1.-q:vec2(1.-q.y,q.x);}
        else{q+=(vec2(h2(id),h2(id+7.))-.5)*.022;q=rot((h2(id+3.)-.5)*.012)*q;}
        c=tile(q);}
      vec3 cl=vec3(.90,.83,.69),in_=vec3(.055,.11,.26),md=vec3(.56,.10,.07),bk=vec3(.075,.06,.065);float dy=fbm(p*5.+2.);vec3 o=c<.5?cl*(.92+.14*dy):c<1.5?mix(in_,in_*1.9,S(.35,.75,dy)):c<2.5?mix(md*.86,md*1.28,dy):bk*(.8+.6*dy);
      float dr=S(.62,.80,fbm(p*26.+3.));if(c>.5)o=mix(o,cl*.82,dr*.34);
      vec2 w=p*vec2(330.,330.);float we=.5+.5*sin(w.x*PI),wf=.5+.5*sin(w.y*PI);float ov=mod(floor(w.x)+floor(w.y),2.)<.5?we:wf;o*=.86+.20*ov+.06*(n2(p*vec2(8.,260.))-.5)+.06*(n2(p*vec2(260.,8.))-.5);return o;}'''
    im=gl(body,K=K,aa=3); x,y=XY(); f=.06*np.sin(x/900*7+y/1125*2.2)+.05*np.sin(x/900*3.1-y/1125*4.+1); return np.clip(vig(im*(1.03+f)[...,None],.2),0,1)
def trucks(K):
    P=K>.5; ye,rd,gn,bl,wh,k,or_,pk='#ffc815','#d8201f','#0f7a3c','#1546a0','#ffffff','#140f10','#f26a1b','#f25a94'; c=Cv(bg=ye); r=random.Random(5)
    def let(t,X,Y,f,s,col,o1=k,o2=wh,tr=0,rot=0,d=7):
        m=txt(t,f,s,tr)
        if P:
            p=np.pad(m,26); e1=cv2.dilate(p,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); e2=cv2.dilate(p,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))
            for i in range(d,0,-1): ink(c,e2,X+i*1.4,Y+i*1.4,o1,1,'m',rot)
            ink(c,e2,X,Y,o1,1,'m',rot); ink(c,e1,X,Y,o2,1,'m',rot); ink(c,p,X,Y,col,1,'m',rot); h=p.shape[0]; g=np.clip(np.linspace(1.15,-.6,h),0,1)[:,None]; hi=np.clip(p-np.roll(p,(5,4),(0,1)),0,1); ink(c,p*g*.42,X,Y,wh,1,'m',rot); ink(c,hi,X,Y,wh,.85,'m',rot)
        else: ink(c,m,X,Y,k,1,'m',rot)
    def stroke(X,Y,a,l,w,f,g): 
        c.push(X,Y,a); c.P(f'M0 0 C{-w} {-l*.3} {-w*.9} {-l*.8} 0 {-l} C{w*.9} {-l*.8} {w} {-l*.3} 0 0Z',f,k if P else None,3)
        if P: c.P(f'M{-w*.12} {-l*.12} C{-w*.62} {-l*.36} {-w*.56} {-l*.74} {-w*.06} {-l*.90} C{-w*.26} {-l*.66} {-w*.26} {-l*.36} {-w*.12} {-l*.12}Z',g)
        c.pop()
    # planks and frame
    for i in range(1,8): c.L(i*112.5,0,i*112.5,1125,'#c98a00' if P else '#e8b613',3); 
    c.B(0,0,900,176,rd); c.B(0,176,900,16,wh if P else rd); c.B(0,920,900,205,gn); c.B(0,906,900,14,wh if P else gn)
    if P:
        [c.poly([(i*36,192),(i*36+36,192),(i*36+18,220)],(bl,rd,gn)[i%3],k,2) for i in range(25)]; [c.poly([(i*36,906),(i*36+36,906),(i*36+18,878)],(rd,bl,pk)[i%3],k,2) for i in range(25)]
        for X in(0,852): c.B(X,192,48,714,bl,k,3); [ (c.O(X+24,232+i*50,17,(ye,wh)[i%2],k,2),c.O(X+24,232+i*50,9,(rd,or_)[i%2]),c.O(X+20,228+i*50,3.4,wh)) for i in range(14)]
    let('HORN',182,92,'bowlby-one',96,ye,k,wh); let('PLEASE',712,92,'bowlby-one',74,ye,k,wh); c.O(436,90,80,wh if P else ye,k,5 if P else 0); (c.O(436,90,69,bl,k,3) if P else None); let('OK',436,92,'bowlby-one',78,wh if P else k,k,rd) if P else let('OK',436,92,'bowlby-one',78,k)
    # two peacocks and a lotus, painted in single loaded strokes
    for s in(-1,1):
        c.push(450,0,0,s,1)
        for i in range(11):
            a=2.02+i*.104; L=282+14*math.sin(i*1.4); ex,ey=196+math.cos(a)*-L*.52,560+math.sin(a)*L*.96-150
            q=bz([(206,536),(206+(ex-206)*.35+24,536+(ey-536)*.40),(ex,ey)],10); c.curve([tuple(v) for v in q[::4]]+[tuple(q[-1])],None,k if P else gn,15 if P else 8); (c.curve([tuple(v) for v in q[::4]]+[tuple(q[-1])],None,gn,9),c.curve([(v[0]-2,v[1]-2) for v in q[::4]],None,'#8fd04a',2.6)) if P else None; c.O(ex,ey,21,ye if P else bl,k if P else None,3,ry=25); (c.O(ex,ey,14,bl,ry=17),c.O(ex,ey+2,7,or_),c.O(ex-5,ey-7,3.6,wh)) if P else None
        c.P('M150 560 C120 500 170 470 214 470 C250 468 262 440 252 404 C244 366 262 336 292 338 C318 340 326 366 312 384 C300 400 306 430 306 456 C308 520 270 590 210 596 C180 598 160 584 150 560Z',bl,k if P else None,5)
        if P: c.P('M168 552 C150 512 186 492 220 488 C262 484 274 450 268 410 C262 378 270 356 290 352 C276 372 280 400 284 430 C290 480 250 500 220 516 C196 526 180 536 168 552Z','#4f8fe8'); [c.P(f'M{196+i*18} {540-i*5} q10 12 18 -2',None,ye,3.6) for i in range(5)]; [c.P(f'M{204+i*18} {560-i*6} q10 12 18 -2',None,ye,3.6) for i in range(4)]
        c.P('M312 360 L346 368 L312 380Z',or_,k if P else None,3); c.O(298,358,8,wh,k,2.4); c.O(300,358,3.6,k); [ (c.L(286,340,268+i*13,302,k,3),c.O(268+i*13,300,7,(ye,pk,ye,pk)[i] if P else bl,k if P else None,2)) for i in range(4)]
        c.L(204,592,200,640,k,6); c.L(232,590,232,640,k,6); c.pop()
    for i,(a,l,w,f,g) in enumerate(((-1.32,176,40,pk,'#ffc4d8'),(1.32,176,40,pk,'#ffc4d8'),(-.98,200,44,rd,'#ff9a8a'),(.98,200,44,rd,'#ff9a8a'),(-.62,212,46,pk,'#ffc4d8'),(.62,212,46,pk,'#ffc4d8'),(-.28,222,46,rd,'#ff9a8a'),(.28,222,46,rd,'#ff9a8a'),(0,226,48,pk,'#ffd8e4'))): stroke(450,640,a,l,w,f,g)
    for a in(-1.75,1.75,-2.05,2.05): stroke(450,650,a,168,32,gn,'#8fd04a')
    (c.O(450,630,24,ye,k,3),[c.O(450+math.cos(a)*13,630+math.sin(a)*13,3,k) for a in np.arange(0,6.28,.8)]) if P else None
    let('बुरी नज़र वाले तेरा मुँह काला',450,778,'baloo-2-devanagari-800-normal',67,rd,k,wh,d=5); let('फिर मिलेंगे',450,846,'baloo-2-devanagari-800-normal',42,bl,k,wh,d=4)
    let('USE DIPPER AT NIGHT',450,975,'alfa-slab-one',47,ye,k,wh,2,d=4)
    c.B(298,1014,304,62,ye if 1 else wh,k,5,r=6); c.text('KA 01 AD 4521' if 0 else 'KL 00 X 0000',450,1045,'archivo-narrow-latin-700',44,k,1,2,'m')
    for s in(-1,1):
        X=450+s*292; c.B(X-64,1014,128,62,k if P else '#333333',k,3,r=8); 
        for q,f in((-32,rd),(0,or_),(32,wh)): c.O(X+q,1045,15,f,k,2); (c.O(X+q-4,1040,5,wh,a=.8) if P else None)
        if P: [ (c.L(X-50+i*20,1078,X-50+i*20,1112,k,9),c.L(X-50+i*20,1078,X-50+i*20,1110,(rd,ye,pk)[i%3],5)) for i in range(6)]
    im=c.rgb()
    if P:
        n=noise(60,4,5,ax=.25,ay=2.4); s=noise(6,5,6); im=im*(.94+.10*n)[...,None]; ch=np.clip((noise(70,4,7)-.74)*12,0,1)*(noise(5,3,8)>.52); im=lin(im,np.ones_like(im)*hx('#8a6a3a'),(ch*.7)[...,None]); d=sst(700,1125,XY()[1])*.22*s; im=im*(1-d[...,None])+hx('#8a6f4a')*d[...,None]; im=vig(im,.2)
    return np.clip(im,0,1)
M=dict(miniature=miniature,ajrakh=ajrakh,trucks=trucks)
if __name__=='__main__': cli(M)
