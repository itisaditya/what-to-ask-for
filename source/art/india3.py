from india2 import *
def filmposter(K):
    P=K>.5; x,y=XY(); r=random.Random(5); n=noise(3,5,4); d=np.hypot(x-470,y-420); im=lin(lin(hx('#ffd23a')*np.ones((H,W,3),np.float32),hx('#f2641a')*np.ones((H,W,3),np.float32),sst(120,470,d+260*(n-.5))[...,None]),hx('#7a1420')*np.ones((H,W,3),np.float32),sst(420,860,d+320*(n-.5))[...,None]); c=Cv()
    for i in range(34): a=i/34*6.28+r.uniform(-.05,.05); c.poly([(470+math.cos(a)*200,420+math.sin(a)*200),(470+math.cos(a-.03)*900,420+math.sin(a-.03)*900),(470+math.cos(a+.04)*900,420+math.sin(a+.04)*900)],('#ffe27a','#c4281c')[i%2],a=.35)
    # shoulders, neck
    c.P('M-40 1125 L-40 800 C60 720 220 690 330 660 L600 660 C720 690 860 730 940 820 L940 1125Z','#a3141c'); c.P('M600 660 C720 690 860 730 940 820 L940 1125 L640 1125Z','#5a0c1c'); c.P('M-40 830 C60 740 200 700 320 672 L350 760 C240 770 120 800 -40 900Z','#e8402a')
    c.P('M350 560 L350 690 C400 770 520 770 584 690 L584 560Z','#7a3a26'); c.P('M350 560 L350 690 C372 730 410 750 444 752 L430 600Z','#c8743a'); c.P('M330 664 C390 780 440 830 470 900 L420 980 C360 860 300 760 290 690Z','#e8402a'); c.P('M604 664 C560 780 510 830 470 900 L520 980 C580 860 640 760 650 700Z','#7a0f1c')
    # head: a warm side, a cool side, and nothing in between
    c.P('M262 250 C246 360 262 450 296 520 C330 590 400 648 466 650 C534 648 604 590 640 516 C672 446 688 350 668 246 C640 130 290 130 262 250Z','#b5622f'); c.P('M470 170 C560 160 650 180 668 246 C688 350 672 446 640 516 C604 590 534 648 466 650 C500 590 520 540 508 470 C500 420 520 380 506 320 C496 270 480 230 470 170Z','#6b2c2a'); c.P('M600 260 C640 290 656 350 644 430 C630 510 590 570 540 606 C590 540 612 470 604 400 C600 350 610 310 600 260Z','#2f7f7a'); c.P('M280 270 C290 220 340 190 420 190 C380 240 330 270 310 330 C300 400 310 450 330 500 C290 440 268 350 280 270Z','#f2a14a'); c.P('M330 240 C360 215 410 208 440 214 C420 240 370 250 340 290Z','#ffd890')
    c.P('M300 420 C320 400 370 410 384 440 C380 480 350 510 326 500 C306 480 296 450 300 420Z','#f2a14a'); c.P('M318 428 C336 416 362 424 366 440 C352 452 330 452 318 428Z','#ffe0a0'); c.P('M556 420 C590 410 620 430 614 462 C600 490 570 490 556 470Z','#8a3f34')
    for s,f,e in((-1,'#e88a3a','#b5622f'),(1,'#5a2a30','#3a1f2a')): c.P(f'M{466+s*200} 330 C{466+s*246} 300 {466+s*252} 400 {466+s*204} 450Z',f); c.P(f'M{466+s*212} 350 C{466+s*232} 340 {466+s*232} 390 {466+s*210} 420Z',e)
    # nose
    c.P('M446 330 C436 400 412 440 410 470 C420 496 450 500 474 500 C498 500 520 494 524 470 C516 440 498 400 492 330Z','#c8743a'); c.P('M472 330 C480 400 474 450 476 500 C500 500 520 494 524 470 C516 440 498 400 492 330Z','#5a2422'); c.P('M450 340 C446 400 436 440 440 474 C452 480 462 474 464 460 C460 410 462 370 464 336Z','#ffd08a'); c.O(440,490,10,'#3a1512',ry=6); c.O(498,490,10,'#2a1012',ry=6)
    # eyes that have seen the price of milk
    for s in(-1,1):
        X=466+s*92; c.P(f'M{X-58} 352 C{X-30} {322} {X+30} {322} {X+58} 352 C{X+30} 386 {X-30} 386 {X-58} 352Z','#3a1814'); c.P(f'M{X-46} 354 C{X-24} 334 {X+24} 334 {X+46} 354 C{X+22} 374 {X-22} 374 {X-46} 354Z','#fff0d8' if s==-1 else '#d8c0b4'); c.O(X+4,353,17,'#5a2a14'); c.O(X+4,353,9,'#0a0606'); c.O(X-3,346,5,'#ffffff'); c.P(f'M{X-52} 350 C{X-26} 326 {X+26} 326 {X+52} 350 L{X+50} 340 C{X+26} 316 {X-26} 316 {X-50} 340Z','#140a0a'); c.curve([(X-44,366),(X-14,378),(X+20,377),(X+44,364)],None,'#c43a24',4); [c.curve([(X-30+i*16,360-abs(i-1)*2),(X-34+i*18,356)],None,'#d8402a',1.8) for i in range(4)]
    c.P('M286 300 C320 262 380 268 440 322 L436 340 C390 306 330 300 290 322Z','#120a0c'); c.P('M646 296 C612 260 552 268 494 322 L498 340 C544 306 604 298 644 318Z','#0c080c'); [c.L(462+q,286,460+q*1.3,334,'#5a2422',6) for q in(-9,9)]
    # moustache, with its own weather system
    c.P('M466 508 C430 500 380 510 340 548 C312 572 276 566 258 540 C262 590 310 616 360 596 C400 580 436 560 466 560 C496 560 532 580 572 596 C622 616 670 590 674 540 C656 566 620 572 592 548 C552 510 502 500 466 508Z','#120a0c'); [c.curve([(462-i*16,522+i*1.5),(430-i*18,534+i*4),(392-i*14,566+i*2)],None,('#3f6fc4','#7a4a2a','#2a4a8a')[i%3],4) for i in range(7)]; [c.curve([(474+i*16,522+i*1.5),(506+i*18,534+i*4),(546+i*12,566+i*2)],None,('#1f3f7a','#2a1a1a')[i%2],4) for i in range(6)]
    c.P('M410 582 C440 572 494 572 524 582 C500 604 436 604 410 582Z','#8a2a24'); c.P('M420 584 L514 584',None,'#2a0a0c',5); c.P('M424 620 C450 632 486 632 510 618',None,'#f2a14a',7)
    c.P('M330 540 C350 600 410 640 466 644 C520 642 590 590 612 530 C600 580 540 626 466 628 C400 626 350 590 330 540Z','#2a3f4a',a=.55)
    # hair
    c.P('M256 330 C226 190 270 70 420 62 C470 30 620 50 668 150 C700 210 692 280 674 336 C664 280 650 236 610 214 C540 196 480 226 420 200 C360 200 300 210 282 262 C270 290 268 310 256 330Z','#0f0b12'); [c.curve([(300+i*34,200-abs(i-4)*3),(320+i*36,130-abs(i-5)*5),(390+i*28,84+abs(i-4)*5)],None,('#3f6fd8','#f26a1b','#6fa8ff','#8a3f9a')[i%4],7 if i%2 else 5) for i in range(9)]
    # the glass, raised; a fist that will not be refused
    c.push(168,838,-.10); c.P('M-78 -190 L78 -190 L58 120 L-58 120Z','#c9e0d8',a=.85); c.P('M-70 -120 L70 -120 L55 108 L-55 108Z','#c4641f'); c.P('M-70 -120 L70 -120 L68 -86 C30 -70 -30 -70 -68 -86Z','#f2c48a'); c.P('M-56 -180 L-40 -180 L-34 104 L-46 104Z','#ffffff',a=.8); c.O(0,-190,78,'#eef8f2','#5a3a2a',3,ry=14)
    c.P('M-150 60 C-160 -10 -110 -60 -60 -50 L70 -40 C110 -30 120 0 100 14 C124 24 124 54 104 66 C122 80 118 108 96 116 C104 134 90 154 70 154 L-40 170 C-110 180 -146 130 -150 60Z','#c8743a'); c.P('M-150 60 C-160 -10 -110 -60 -60 -50 C-100 -10 -100 80 -70 168 C-120 176 -146 130 -150 60Z','#6b2c2a')
    for i in range(4): c.P(f'M-40 {-44+i*52} C10 {-52+i*52} 70 {-46+i*52} 94 {-20+i*50} C100 {0+i*50} 80 {10+i*49} 60 {6+i*50} C20 {2+i*50} -20 {4+i*50} -50 {0+i*50}Z',('#e88a3a','#d8782f','#c8682a','#b55a26')[i]); c.P(f'M-20 {-38+i*51} C20 {-44+i*51} 60 {-40+i*51} 80 {-22+i*50}',None,'#ffd08a',7); c.curve([(-52,4+i*50),(0,8+i*50),(62,10+i*50)],None,'#4a1c18',5)
    c.pop(); [c.curve([(150+i*26,640),(130+i*30,580),(176+i*22,520),(150+i*28,440)],None,'#fff3dc',11-i*2,.55) for i in range(3)]
    # a truck that has left the road
    c.push(728,820,-.28,1.08); c.P('M-150 40 L-150 -70 L70 -78 L70 40Z','#e8a21f'); c.P('M-150 -20 L70 -28 L70 40 L-150 40Z','#b5301f'); c.P('M70 40 L70 -60 L118 -56 L146 -8 L150 40Z','#1f5fae'); c.P('M80 -46 L112 -44 L130 -10 L80 -10Z','#bfe6ff'); c.P('M-156 40 L154 40 L150 56 L-152 56Z','#241018'); [c.O(q,60,27,'#140c10') or c.O(q,60,12,'#9a8f8a') for q in(-100,-44,104)]; c.P('M-150 -70 L70 -78 L64 -96 L-144 -90Z','#f2d24a'); c.pop()
    for i in range(30): a=r.uniform(0,900); c.push(a,r.uniform(930,1010),r.uniform(-.5,.5),r.uniform(.6,1.5)); c.P('M-30 60 C-40 0 -14 -20 -6 -80 C14 -40 34 -10 30 60Z',r.choice(('#f2641a','#ffd23a','#c4281c','#ffe89a')),a=.9); c.pop()
    im=over(im,c)
    if P:
        an=flow(im,7); s=im.copy(); j=noise(16,3,9); s=s*(.84+.32*j)[...,None]; q=noise(10,4,11); s=lin(s,hx('#ff9a1f')*np.ones_like(s),(sst(.60,.78,q)*.34)[...,None]); s=lin(s,hx('#2f6fb0')*np.ones_like(s),(sst(.40,.24,q)*.36)[...,None]); s=lin(s,hx('#b5287a')*np.ones_like(s),(sst(.62,.80,noise(8,4,12))*.26)[...,None])
        im=paint(s,[(7000,86,24,.45,.17,.95,.25,3,.0),(16000,52,15,.45,.17,.95,.25,1.5,.06),(30000,30,9,.4,.14,.95,.25,.7,.11),(26000,17,5,.3,.09,.95,.2,.2,.16)],an,under=s,imp=.50,seed=8); im=sat(im,1.14)
    # title, cut from something heavy
    m=txt('चाय या मौत','baloo-2-devanagari-800-normal',164); h,w=m.shape; M=np.float32([[1,-.10,40],[-.085,1,150]]); cw,ch=W,H; big=np.zeros((H,W),np.float32); X0,Y0=(W-w)//2,884; ya,yb=max(0,Y0),min(H,Y0+h); big[ya:yb,max(0,X0):max(0,X0)+min(w,W)]=m[:yb-ya,max(0,-X0):max(0,-X0)+min(w,W)]; A=cv2.getRotationMatrix2D((450,970),4.2,1.02); big=cv2.warpAffine(big,A,(W,H))
    if P:
        e=cv2.dilate(big,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))); D=np.zeros((H,W),np.float32)
        for i in range(30): D=np.maximum(D,np.roll(e,(i,-int(i*.5)),(0,1))*(1-.018*i))
        im=im*(1-.6*blur(np.roll(D,(16,-8),(0,1)),9))[...,None]; im=tint(im,D,'#3a0a10'); im=tint(im,np.clip(np.maximum.reduce([np.roll(e,(i,-int(i*.5)),(0,1)) for i in range(0,20,2)])-0,0,1),'#8a1414'); im=tint(im,e,'#1a0608'); g=grad([(0,'#fff6b0'),(.80,'#fff0a0'),(.85,'#ffd21f'),(.90,'#f2641a'),(.96,'#b5141c'),(1,'#7a0f1c')]); st=noise(26,4,31); g=g*(.80+.42*st)[...,None]; im=im*(1-big[...,None])+g*big[...,None]; hi=np.clip(big-np.roll(big,(6,5),(0,1)),0,1); im=tint(im,hi,'#fffbe0',.95); cr=np.clip(1-np.abs(noise(16,5,41)-.5)*34,0,1)*big; im=im*(1-.65*cr)[...,None]
    else: im=tint(im,big,'#ffffff')
    c=Cv(); c.push(660,80,.0); c.text('दूध ख़त्म.',0,0,'baloo-2-devanagari-800-normal',54,'#1a0608',1,0,'m') if P else None; c.pop()
    c=Cv(); (c.text('दूध ख़त्म। अब तेरी बारी।',450,42,'baloo-2-devanagari-800-normal',46,'#1a0608' if P else '#ffffff',1,0,'m'),) ; c.text('CHAI YA MAUT   /   MUSIC: PRESSURE COOKER   /   EASTMAN COLOUR' if P else 'chai ya maut',450,1104,'archivo-narrow-latin-700',25,'#ffe89a' if P else '#ffffff',1,1,'m'); im=over(im,c); return np.clip(im,0,1)
def matchbox(K):
    P=K>.5; pa='#f3e6c4'; rd,ye,bl='#d42a1e','#f5b81c','#1b3f78'; w='#ffffff'; x,y=XY(); R_,Y_,B_=Cv(),Cv(),Cv(); ox=0
    X0,Y0,X1,Y1=92,70,808,1055
    if P:
        Y_.B(X0,Y0,X1-X0,Y1-Y0,w); cx,cy=450,560
        R_.c.save(); R_.O(cx,cy,300,clip=True); 
        for i in range(20): a=i/20*6.2832+.157; R_.poly([(cx,cy+40),(cx+math.cos(a-.079)*600,cy+40+math.sin(a-.079)*600),(cx+math.cos(a+.079)*600,cy+40+math.sin(a+.079)*600)],w)
        R_.c.restore(); R_.O(cx,cy,300,None,w,10); B_.O(cx,cy,312,None,w,5); B_.O(cx,cy,326,None,w,2.4)
        # frame with scalloped corners
        R_.B(X0+14,Y0+14,X1-X0-28,Y1-Y0-28,None,w,12); B_.B(X0+30,Y0+30,X1-X0-60,Y1-Y0-60,None,w,3.4)
        for i in range(33): R_.O(X0+38+i*20.1,Y0+14,4,w); 
        for X,Y,sx,sy in((X0+30,Y0+30,1,1),(X1-30,Y0+30,-1,1),(X0+30,Y1-30,1,-1),(X1-30,Y1-30,-1,-1)):
            for q in(74,58,42): B_.O(X,Y,q,None,w,3.4,a0=(0 if sx>0 else math.pi/2) if sy>0 else (-math.pi/2 if sx>0 else math.pi),a1=((0 if sx>0 else math.pi/2) if sy>0 else (-math.pi/2 if sx>0 else math.pi))+math.pi/2)
            R_.poly([(X+sx*6,Y+sy*6),(X+sx*30,Y+sy*6),(X+sx*6,Y+sy*30)],w)
    cx,cy=450,560
    # the night bus, head on
    def knock(cv,f): cv.c.set_operator(cairo.OPERATOR_DEST_OUT); f(cv); cv.c.set_operator(cairo.OPERATOR_OVER)
    body='M286 730 L286 470 C286 410 320 388 380 382 L520 382 C580 388 614 410 614 470 L614 730Z'
    for q in(R_,): knock(q,lambda q:q.P(body,w)); 
    knock(Y_,lambda q:(q.B(316,454,268,104,w,r=14),q.O(344,650,27,w),q.O(556,650,27,w))) if P else None
    R_.P(body,w); knock(R_,lambda q:(q.B(316,454,268,104,w,r=14),q.O(344,650,34,w),q.O(556,650,34,w),q.B(330,402,240,38,w,r=6),q.B(392,606,116,70,w,r=6)))
    B_.P(body,None,w,8); B_.B(316,454,268,104,None,w,7,r=14); B_.L(450,454,450,558,w,6); [B_.O(q,650,34,None,w,7) for q in(344,556)]; [B_.O(q,650,14,w) for q in(344,556)]; B_.B(330,402,240,38,w,r=6); knock(B_,lambda q:q.text('शहर से घर',450,422,'khand-devanagari-700-normal',34,w,1,0,'m')); B_.B(392,606,116,70,w,r=6); knock(B_,lambda q:[q.L(400,618+i*12,500,618+i*12,w,4) for i in range(5)]); B_.B(268,700,364,30,w,r=6); [B_.B(q,730,52,40,w,r=8) for q in(306,542)]
    [B_.P(f'M{450+s*168} 478 L{450+s*196} 468 L{450+s*196} 520 L{450+s*168} 512Z',w) for s in(-1,1)]; B_.P('M352 548 C352 506 384 500 384 478 C384 462 408 462 408 478 C408 500 438 506 438 548Z',w); B_.O(396,480,15,w); B_.L(384,470,410,466,w,6)
    [(B_.L(322+i*64,444,322+i*64,382,w,0.1)) for i in range(0)]; [R_.B(304+i*62,360,50,22,w,r=4) for i in range(5)]; [B_.B(304+i*62,360,50,22,None,w,4,r=4) for i in range(5)]
    if P:
        for s in(-1,1):   # crossed matches
            B_.push(450,804,s*.95); B_.B(-5,-190,10,380,w); R_.O(0,-200,16,w,ry=22); B_.pop()
        for q in(R_,B_,Y_): knock(q,lambda q:q.P('M150 820 C260 780 640 780 750 820 L750 914 C640 874 260 874 150 914Z',w))
        R_.P('M150 820 C260 780 640 780 750 820 L750 914 C640 874 260 874 150 914Z',w); R_.P('M150 836 L104 858 L128 888 L104 932 L170 906Z M750 836 L796 858 L772 888 L796 932 L730 906Z',w); B_.P('M150 820 C260 780 640 780 750 820 L750 914 C640 874 260 874 150 914Z',None,w,4.6)
        m=txt('SAFETY MATCHES','rozha-one-latin',64,3); T=np.zeros((H,W),np.float32); T=place(m,450,846); dy=((x-450)/300)**2*27-4; T=cv2.remap(T,x,(y-dy).astype(np.float32),cv2.INTER_LINEAR); 
        t=Cv(); t.text('NIGHT BUS',450,170,'rozha-one-latin',112,w,1,4,'m'); tt=t.arr()[1]; e=cv2.dilate(tt,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); sh=np.zeros_like(tt)
        for i in range(13): sh=np.maximum(sh,np.roll(e,(i,i),(0,1)))
        B_.text('रात की बस',450,252,'rozha-one-devanagari',50,w,1,0,'m'); [B_.push(450+s*210,252) or B_.poly([(math.cos(i*math.pi/5-1.57)*(17 if i%2==0 else 7.4),math.sin(i*math.pi/5-1.57)*(17 if i%2==0 else 7.4)) for i in range(10)],w) or B_.pop() for s in(-1,1)]
        B_.text('STRIKE ONCE. THEN PRAY.',450,964,'archivo-narrow-latin-700',33,w,1,3,'m'); B_.text('AV. CONTENTS 50 STICKS',450,1004,'archivo-narrow-latin-600',24,w,1,3,'m')
        rr,yy,bb=R_.arr()[1],Y_.arr()[1],B_.arr()[1]; bb=np.maximum(bb*(1-e),sh*(1-e)); rr=np.maximum(rr*(1-sh),tt); rr=rr*(1-T)
    else:
        rr,yy,bb=R_.arr()[1],Y_.arr()[1],B_.arr()[1]; g=Cv(); g.B(330,460,240,94,w,r=10); yy=np.maximum(yy,g.arr()[1]); t=Cv(); t.text('Night Bus safety matches',450,880,'inter-latin-500',44,w,1,0,'m'); bb=np.maximum(bb,t.arr()[1])
    def plate(m,sd,dx,dy,a):
        M=cv2.getRotationMatrix2D((450,562),a,1.); M[:,2]+=(dx,dy); m=cv2.warpAffine(m,M,(W,H)); n=noise(330,1,sd); s=noise(9,5,sd+1); return np.clip(blur(m,.8)*(1-np.clip((n-.63)*4,0,1)*.6)*(.84+.24*s),0,1)
    im=flat(pa)*(.95+.07*noise(5,4,3)+.05*(noise(300,1,4)-.5))[...,None]
    if P:
        rr,yy,bb=plate(rr,11,6,-5,.20),plate(yy,21,-5,5,-.12),plate(bb,31,0,2,.0)
        for m,c in((yy,ye),(rr,rd),(bb,bl)): im=im*(1-m[...,None]+m[...,None]*(hx(c)*.96+.02))
        e=np.minimum(np.minimum(x-X0+34,X1+34-x),np.minimum(y-Y0+32,Y1+32-y)); wr=np.clip(1-np.abs(noise(4,5,51)-.5)*90,0,1)*(noise(2.6,3,52)>.5); im=lin(im,hx('#f7efd8')*np.ones_like(im),(wr*.42)[...,None]); fx=sst(26,0,np.minimum(np.minimum(x,900-x),np.minimum(y,1125-y))+18*(noise(20,4,53)-.5)); im=lin(im,hx('#a5835a')*np.ones_like(im),(fx*.5)[...,None]); im=im*np.array([1.,.97,.88],np.float32)
    else:
        for m,c in((yy,ye),(rr,rd),(bb,bl)): im=tint(im,m,c)
    return np.clip(im,0,1)
def kolam(K):
    P=K>.5; x,y=XY(); im=gl('''
    vec3 img(vec2 p){float st=p.y>.80?1.:0.;vec2 q=p*vec2(2.2,2.2);float g=min(abs(fract(q.x+.5)-.5),abs(fract(q.y+.13)-.5));float n=fbm(p*5.),f=fbm(p*40.);vec3 c=mix(vec3(.30,.13,.095),vec3(.44,.21,.15),n)*(.82+.36*f);c*=1.-.45*S(.022,.006,g);float wet=S(.40,.62,fbm(p*1.7+4.));c*=mix(1.12,.74,wet);vec2 l=p-vec2(-.5,1.05);c+=vec3(1.,.80,.55)*pow(max(0.,1.-length(l*vec2(.75,.62))),2.6)*(.22+.55*wet*(.6+.8*fbm(p*vec2(30.,9.))));
      if(p.y>.80){c=mix(vec3(.50,.40,.32),vec3(.62,.52,.42),fbm(p*vec2(3.,30.)))*(.9+.2*f);c*=.82+.3*S(.80,1.,p.y);if(p.y<.812)c*=.45;}return c;}''',aa=2)
    # a diamond of dots; at every gap between two dots the line either crosses or turns back. 1 loop = one unbroken line
    rows=(1,3,5,7,9,7,5,3,1); s=78; cx,cy=450,628; cells={(i-(n//2),j-4) for j,n in enumerate(rows) for i in range(n)}; D=sorted(cells); T=lambda u,v:(cx+u*s,cy+v*s); DR=((0,-1),(1,0),(0,1),(-1,0))
    key=lambda q,k:(q[0]*2+DR[k][0],q[1]*2+DR[k][1]); rot=lambda p:(-p[1],p[0]); orb=lambda p:frozenset((p,rot(p),rot(rot(p)),rot(rot(rot(p)))))
    inner={key(q,k) for q in cells for k in range(4) if (q[0]+DR[k][0],q[1]+DR[k][1]) in cells}; O_=sorted({orb(p) for p in inner},key=lambda o:min(o))
    def loops(turn):
        left={(q,k) for q in cells for k in range(4)}; out=[]     # arc k of a cell runs from side k to side k+1
        while left:
            st=min(left); q,k=st; fw=True; pa=[]
            while True:
                left.discard((q,k)); a,b=(k,(k+1)%4) if fw else ((k+1)%4,k); pa.append((q,a,b)); m=key(q,b)
                if m in turn or m not in inner: k=(b if fw else (b-1)%4)
                else: q=(q[0]+DR[b][0],q[1]+DR[b][1]); e=(b+2)%4; k=((e-1)%4 if fw else e); fw=not fw
                if (q,k)==st and pa and ((k if fw else (k+1)%4)==(pa[0][1])): break
                if len(pa)>900: break
            out.append(pa)
        return out
    best=None
    for sd in range(5000):
        q=random.Random(sd); t=set().union(*[o for o in O_ if q.random()<.36]) if 1 else set(); l=loops(t); sc=len(l)*10+abs(len(t)/len(inner)-.36)*8
        if best is None or sc<best[0]: best=(sc,l,t,sd)
        if best[0]<10.6: break
    c=Cv(); w='#ffffff'; r=random.Random(4); print('kolam loops',len(best[1]),'seed',best[3])
    if P:
        for pa in best[1]:
            L_=[]
            for q,a0,b0 in pa:
                X,Y=T(*q); mm=key(q,a0); tr=mm in best[2] or mm not in inner; e=.405 if tr else .5; L_.append((X+DR[a0][0]*s*e,Y+DR[a0][1]*s*e)); L_.append((X+(DR[a0][0]+DR[b0][0])*s*.288,Y+(DR[a0][1]+DR[b0][1])*s*.288))
            q=closed(L_,9); n_=len(q)//30+2; j=np.stack([np.interp(np.arange(len(q)),np.linspace(0,len(q),n_),np.random.default_rng(k).normal(0,1.2,n_)) for k in(1,2)],1); c.poly(q+j,None,w,6.6)
        for k in range(4):      # a lotus on every point, vines along the slopes
            a0=-math.pi/2+k*math.pi/2; X,Y=cx+math.cos(a0)*s*5.02,cy+math.sin(a0)*s*5.02
            for q_ in(-1.05,-.54,0,.54,1.05): a1=a0+q_; l=58-abs(q_)*14; ex,ey=X+math.cos(a1)*l,Y+math.sin(a1)*l; c.curve([(X,Y),(X+math.cos(a1-.42)*l*.6,Y+math.sin(a1-.42)*l*.6),(ex,ey),(X+math.cos(a1+.42)*l*.6,Y+math.sin(a1+.42)*l*.6),(X,Y)],None,w,4.6)
            a2=a0+math.pi/4; X,Y=cx+math.cos(a2)*s*4.75,cy+math.sin(a2)*s*4.75
            for i in range(8): t=i/8*6.2832; c.curve([(X,Y),(X+math.cos(t-.30)*20,Y+math.sin(t-.30)*20),(X+math.cos(t)*36,Y+math.sin(t)*36),(X+math.cos(t+.30)*20,Y+math.sin(t+.30)*20),(X,Y)],None,w,4)
            for sg in(-1,1):
                px,py=X+math.cos(a2)*-6,Y+math.sin(a2)*-6; tx,ty=-math.sin(a2)*sg,math.cos(a2)*sg; q_=[(X+tx*(46+i*22)+math.cos(a2)*(7 if i%2 else -7),Y+ty*(46+i*22)+math.sin(a2)*(7 if i%2 else -7)) for i in range(6)]; c.curve(q_,None,w,4); [c.O(*v,4.6,w) for v in q_[::2]]
    for u,v in D: X,Y=T(u,v); c.O(X+r.uniform(-1.4,1.4),Y+r.uniform(-1.4,1.4),8 if P else 8.6,w)
    a=c.arr()[1]; g=noise(330,1,7); pw=np.clip(blur(a,1.0)*1.25-(g-.5)*1.1*(1-blur(a,1.))-.12*(noise(70,3,8)>.62),0,1); sc=blur(a,6); dust=(np.random.default_rng(5).random((H,W))<sc*.20).astype(np.float32); pw=np.clip(np.maximum(pw,blur(dust,.6)*1.3)+blur(a,9)*.10,0,1)
    im=im*(1-.35*np.roll(blur(a,2.4),(3,3),(0,1))*(1-pw))[...,None]; im=im*(1-pw[...,None])+hx('#f7f1e6')*(.82+.3*g)[...,None]*pw[...,None]
    # doorstep things: a lamp, marigolds, yesterday's slippers
    c=Cv(); [c.O(260+i*38+r.uniform(-6,6),70+r.uniform(-5,5),17,('#f2a01f','#e8701a')[i%2]) for i in range(11)]; 
    for i in range(11): X=260+i*38; [c.O(X+math.cos(t)*9,70+math.sin(t)*9,6,('#ffc23a','#f28a2a')[i%2]) for t in np.arange(0,6.28,.9)]; c.O(X,70,4,'#b5501a')
    for X,ro in((736,-.18),(800,.06)): c.push(X,66,ro); c.P('M-24 46 C-30 0 -26 -46 0 -48 C26 -46 30 0 24 46 C10 56 -10 56 -24 46Z','#1c2c4a'); c.P('M-18 40 C-22 2 -20 -38 0 -40 C20 -38 22 2 18 40Z','#2f4f86'); c.P('M-22 4 C-12 -18 -4 -24 0 -28 C4 -24 12 -18 22 4',None,'#e8402a',8); c.pop()
    for X in(120,):
        c.P(f'M{X-52} 84 C{X-40} 116 {X+40} 116 {X+52} 84 L{X+70} 74 L{X+44} 76 L{X-44} 76Z','#b5752a'); c.O(X,78,50,'#5a3212',ry=11); c.O(X,78,42,'#e8a83a',ry=7); c.P(f'M{X+46} 74 C{X+36} 56 {X+54} 40 {X+50} 18 C{X+70} 40 {X+72} 62 {X+58} 76Z','#ffd25a'); c.P(f'M{X+50} 72 C{X+46} 58 {X+54} 50 {X+53} 38 C{X+63} 50 {X+64} 62 {X+57} 73Z','#fff6d0')
    sh=c.arr()[1]; im=im*(1-.5*np.roll(blur(sh,7),(9,9),(0,1)))[...,None]; im=over(im,c); fd=np.hypot(x-174,y-50); im=im+(np.exp(-fd/34)*.9+np.exp(-fd/190)*.26)[...,None]*hx('#ffa63a'); return grain(vig(np.clip(im,0,1),.42),.025)
M=dict(filmposter=filmposter,matchbox=matchbox,kolam=kolam)
if __name__=='__main__': cli(M)
