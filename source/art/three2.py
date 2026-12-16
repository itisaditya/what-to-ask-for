from three1 import *
def steampunk(K):
    new(); br=mat('#c08a3a',.28,1.,tex=(9,'#8a5a22',.40,.70),bump=(60,.10,.01)); br2=mat('#d9ab5a',.20,1.,tex=(7,'#a5752f',.45,.72)); co=mat('#b3582f',.26,1.,tex=(8,'#7a3218',.42,.70)); ir=mat('#3a3634',.38,1.,tex=(9,'#201c1a',.40,.7)); wd=mat('#3a1c0d',.45,tex=(2.2,'#1a0b05',.35,.65,(1,1,9)),bump=(16,.22,.02),coat=.2); cr=mat('#efe2c2',.45,tex=(5,'#d8c192',.5,.75)); gl_=mat('#ffffff',.02,trans=1.)
    world('#3a2a1c',e=.10); R90=(math.radians(90),0,0)
    for i in range(9): cube((-4.4+i*1.1,.95,0),(1.07,.2,12),wd,bevel=.03)
    cyl((0,.80,.55),2.62,.18,ir,R90,96); tor((0,.55,.55),2.60,.20,br,R90)
    for i in range(24): a=i*math.pi/12; sph((2.60*math.cos(a),.33,.55+2.60*math.sin(a)),.066,br2,(1,.6,1),16)
    if K>.5:
        for l,r_,n,h,m,s,t in(((-.62,.42,1.22),1.32,40,.16,br,6,.1),((1.16,.30,.10),.98,30,.16,co,5,.05),((-.78,.22,-.86),.86,26,.14,br2,5,.2),((.62,.12,1.80),.60,18,.14,ir,4,.0),((1.55,.06,1.35),.52,16,.12,br2,4,.1),((.22,.08,-1.18),.50,15,.12,co,4,.3),((-1.75,.10,.12),.50,15,.12,ir,4,.1),((.10,-.02,.55),.66,20,.12,br2,5,.2),((-1.45,.02,2.05),.40,13,.1,co,0,.0),((1.62,-.02,-.92),.40,13,.1,br,0,.1),((-.35,-.04,2.55),.28,10,.1,br2,0,.0)): gear(l,r_,n,h,m,s,rot=t)
        for a,b in(((-.62,1.22),(.10,.55)),((1.16,.10),(.10,.55))): tube([(a[0],-.10,a[1]),(b[0],-.12,b[1])],.05,ir)
    else: cyl((0,.16,.55),2.40,.12,br,R90,96,bevel=.03)
    nr=2.02
    if K>.5: tor((0,-.16,.55),2.28,.045,br2,R90); tor((0,-.16,.55),1.72,.035,br2,R90)
    for i,t in enumerate('XII I II III IIII V VI VII VIII IX X XI'.split()):
        a=math.pi/2-i*math.pi/6; text3(t,(nr*math.cos(a),-.17,.55+nr*math.sin(a)),.40,br2 if K>.5 else ir,'cinzel-latin-700',.03,(math.radians(90),a-math.pi/2 if 0 else -(a-math.pi/2),0),bevel=.006)
    for i in range(60): a=i*math.pi/30; cube((1.72*math.cos(a),-.17,.55+1.72*math.sin(a)),(.10 if i%5==0 else .05,.04,.022),br2 if K>.5 else ir,(0,-a,0))
    def hand(a,l,w): extrude([(-w,-.28),(w,-.28),(w*.6,l*.60),(w*2.0,l*.70),(0,l),(-w*2.0,l*.70),(-w*.6,l*.60)],.035,mat('#141a2c',.25,.9),(0,-.30,.55),(math.radians(90),a,0),bevel=.008)
    hand(math.radians(-56),1.12,.055); hand(math.radians(62),1.66,.040); cyl((0,-.34,.55),.13,.12,br2,R90,bevel=.02)
    for x,r_ in((-2.95,.17),(2.98,.15)): tube([(x,.35,-5),(x,.35,-2.4),(x,.35,0),(x,.35,2.5),(x,.35,5)],r_,co); [tor((x,.35,z),r_+.03,.055,br2) for z in(-2.5,-.9,.9,2.6,3.6)]
    tube([(-2.95,.1,3.05),(-2.2,-.1,3.5),(-1.0,-.1,3.62),(.6,-.1,3.62),(1.6,.0,3.9),(1.9,.2,5)],.11,br); tube([(2.98,.1,-1.75),(2.3,-.15,-2.1),(1.2,-.25,-2.2),(.2,-.25,-2.35)],.10,br)
    for x,z,r_,v,lab in((-1.28,-2.66,.80,-.6,'STEAM'),(.98,-2.95,.62,.5,'HOPE')):
        cyl((x,-.10,z),r_,.42,br,R90,64,bevel=.05); cyl((x,-.33,z),r_*.86,.02,cr,R90,64); tor((x,-.34,z),r_*.90,r_*.085,br2,R90)
        for i in range(21): a=math.radians(225-i*13.5); cube((x+r_*.70*math.cos(a),-.35,z+r_*.70*math.sin(a)),(r_*(.13 if i%5==0 else .07),.012,r_*.022),mat('#8a1a10') if i>16 else ir,(0,-a,0))
        text3(lab,(x,-.35,z-r_*.36),r_*.19,ir,'cinzel-latin-700',.004,R90); a=math.radians(90-v*100); tube([(x-math.cos(a)*r_*.18,-.38,z-math.sin(a)*r_*.18),(x+math.cos(a)*r_*.66,-.38,z+math.sin(a)*r_*.66)],r_*.022,mat('#8a1a10',.3)); cyl((x,-.38,z),r_*.08,.06,br2,R90,bevel=.01)
    for z in(-2.05,):   # valve wheel
        tor((2.98,-.25,z-.75),.46,.055,mat('#a3261a',.35,.3),R90); [tube([(2.98-.46*math.cos(a),-.25,z-.75-.46*math.sin(a)),(2.98+.46*math.cos(a),-.25,z-.75+.46*math.sin(a))],.035,mat('#a3261a',.35,.3)) for a in(0,math.pi/3,2*math.pi/3)]; cyl((2.98,-.05,z-.75),.10,.5,br2,R90)
    area((-3.6,-4.6,4.4),(0,0,.5),1.6,520,'#ffb668'); area((4.5,-3.0,-1.0),(0,0,0),1.2,110,'#ff8a48'); area((1.5,-5,6),(0,0,1),.8,150,'#bcd4ff'); point((0,.0,.55),16 if K>.5 else 0,'#ff9a3c',.4)
    cam((.0,-9.4,.0),(0,0,-.12),36,fstop=2.4,focus=9.3); im=render(48,'AgX',.55,'AgX - Medium High Contrast'); im=np.clip(im,0,1)**.70*1.12; im=bloom(im,.82,.24,(8,30,90)); return grain(vig(np.clip(im*np.array([1.03,1.,.94],np.float32),0,1),.45),.03)
def crt(K):
    w,h=960,720; c=Cv(w,h,'#020402'); g='#ffb02e'; r=random.Random(4)
    if K>.5:
        for i,(t,x) in enumerate((('FREIGHTER  KAVERI-9',176),('DAY 2 914     CREW 4/5',150),('',0),('> WHERE IS THE FIFTH?',96),('  NOT ABOARD.',96),('> SINCE WHEN?',96),('  ALWAYS.',96),('> _',96))): c.text(t,x,86+i*57,'vt323',52,g)
        c.push(720,452); [c.O(0,yy,math.sqrt(max(128**2-yy**2,1)),None,g,2.4,ry=max(math.sqrt(max(128**2-yy**2,1))*.26,1)) for yy in range(-112,128,28)]; [c.O(0,0,max(abs(math.cos(i*math.pi/8))*128,1),None,g,2.4,ry=128) for i in range(8)]; c.O(0,0,178,None,g,2.4,ry=46,rot=-.4); c.pop()
        c.B(150,586,600,5,g); c.text('ORBIT DECAY 11%   AIR 63%',196,628,'vt323',46,g)
        im=c.rgb(); im=im+blur(im,5)*.8+blur(im,22)*.7; y=np.arange(h)[:,None,None]; im=im*(.62+.38*(np.sin(y*math.pi/2.5)>-.2)); x,yy=XY(w,h); u,v=x/w-.5,yy/h-.5; q=u*u+v*v; im=warp(im,u*q*120,v*q*120,cv2.BORDER_CONSTANT); im=im*(1-.9*np.clip(q*1.6,0,1))[...,None]+hx('#241400')*.5
    else: c.B(0,0,w,h,'#f4f6f8'); c.text('Good morning',60,120,'inter-latin-600',70,'#101418'); [c.B(60,200+i*120,840,92,'#e4e8ee',r=24) for i in range(4)]; im=c.rgb()
    f=f'/tmp/crt_{int(K)}.png'; cv2.imwrite(f,(np.clip(im,0,1)*255).astype(np.uint8)[...,::-1]); return f
def cassette(K):
    new(); P=K>.5; be=mat('#cfc3a6',.55,tex=(3,'#b5a684',.42,.75),bump=(140,.10,.004)); be2=mat('#b3a583',.55,bump=(140,.10,.004)); gy=mat('#57544c',.55,bump=(140,.1,.004)); bk=mat('#16150f',.4); org=mat('#d4561d',.45); ivory=mat('#e8dfc6',.4); red=mat('#b3241a',.35); grn=mat('#4f6b4a',.5); R90=(math.radians(90),0,0)
    world('#2a3138',e=.12); cube((0,2.2,1),(16,.3,12),gy); 
    for i in range(7): cube((-6+i*2,2.0,2.6),(1.85,.12,4.4),mat('#3f3d37',.6),bevel=.05); [cyl((-6+i*2+sx*.75,1.92,.7+sz*3.6),.05,.05,bk,R90,12) for sx in(-1,1) for sz in(0,1)]
    tube([(-6,1.7,4.6),(-2,1.7,4.7),(2,1.7,4.5),(6,1.7,4.7)],.12,bk); tube([(-6,1.6,4.25),(-1,1.6,4.35),(3,1.6,4.1),(6,1.6,4.3)],.08,org)
    s=crt(K)
    if P:
        cube((-.35,.75,2.05),(4.9,2.2,3.9),be,bevel=.16); cube((-.35,-.36,2.15),(4.35,.14,3.35),be2,bevel=.10); cube((-.35,-.41,2.22),(3.85,.1,2.95),bk,bevel=.14)
        v=[];f=[];n=24
        for j in range(n+1):
            for i in range(n+1): a,b=i/n*2-1,j/n*2-1; v.append((-.35+a*1.78,-.43-.13*(1-a*a)*(1-b*b)-.05*(2-a*a-b*b)+.04,2.22+b*1.34))
        for j in range(n):
            for i in range(n): q=j*(n+1)+i; f.append((q,q+1,q+n+2,q+n+1))
        m=mat('#050505',.12,emit=1.55,img=s,coat=.6); o=mesh(v,f,m,True); u=o.data.uv_layers.new()
        for l in o.data.loops: i=l.vertex_index; u.data[l.index].uv=((i%(n+1))/n,(i//(n+1))/n)
        o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0,0,0,1)
        for i in range(12): cube((-2.45+i*.17,-.36,.22),(.09,.05,.30),bk)
        cyl((1.30,-.42,.24),.16,.22,gy,R90,bevel=.02); cyl((1.72,-.42,.24),.16,.22,gy,R90,bevel=.02); cube((.75,-.40,.24),(.18,.10,.10),red,bevel=.02)
        # tape deck
        cube((3.1,.65,1.5),(1.75,2.0,2.8),be2,bevel=.12); cube((3.1,-.40,1.95),(1.42,.12,1.12),bk,bevel=.05); cube((3.1,-.46,1.95),(1.16,.10,.76),ivory,bevel=.04); cube((3.1,-.53,2.02),(1.0,.03,.34),org); 
        for q in(-.26,.26): cyl((3.1+q,-.54,1.98),.115,.05,bk,R90); cyl((3.1+q,-.56,1.98),.07,.05,ivory,R90,6,smooth=False)
        text3('LOG 2914',(3.1,-.54,2.24),.13,bk,'special-elite',.003,R90)
        for i in range(5): cube((2.52+i*.29,-.46,1.12),(.25,.22,.22),[ivory,ivory,ivory,ivory,red][i],bevel=.03)
        for i in range(2): cyl((2.62+i*.95,-.36,.50),.32,.08,ivory,R90,bevel=.02); cyl((2.62+i*.95,-.48,.50),.20,.26,bk,R90,bevel=.03); cube((2.62+i*.95,-.62,.60),(.03,.02,.16),ivory,(0,.6*(i*2-1),0))
    else:
        cube((.3,.75,2.0),(7.2,.5,3.9),mat('#0c0d0f',.08,coat=1),bevel=.12); o=plane((.3,.49,2.0),(6.8,3.55),mat('#050505',.05,emit=.75,img=s),(math.radians(90),0,0))
    # desk: sloped panel of things to press
    T=math.radians(17); dk=Matrix.Translation((0,-1.65,-.42))@Matrix.Rotation(T,4,'X')
    def on(o,x,y,z): o.matrix_world=dk@Matrix.Translation((x,y,z))@o.matrix_world.to_3x3().to_4x4(); return o
    on(cube((0,0,0),(9.4,3.3,.35),be if P else mat('#0c0d0f',.08,coat=1),bevel=.08),0,0,-.18)
    if P:
        r=random.Random(5); on(cube((0,0,0),(4.9,2.2,.06),gy,bevel=.03),-1.15,-.25,.02)
        for j in range(5):
            x=-3.45
            for i in range(14):
                w=.30 if not(j==4 and 3<i<9) else .30; c_=org if (i in(0,13) and j in(0,2)) else (be2 if i in(0,1,12,13) or j==0 else ivory); on(cube((0,0,0),(w,.34,.24),c_,bevel=.045),x+w/2,.68-j*.40,.14+.02*r.random()); x+=.338
        for i in range(4): on(cube((0,0,0),(.50,.42,.10),bk,bevel=.02),1.85+i*.62,.95,.02); on(cube((0,0,0),(.38,.30,.22),[red,org,grn,ivory][i],bevel=.05),1.85+i*.62,.95,.10)
        for i in range(6): on(cyl((0,0,0),.10,.06,gy,bevel=.01),1.75+i*.42,.32,.03); on(cyl((0,0,0),.035,.26,ivory,(.45*(1 if i%3 else -1),0,0),16),1.75+i*.42,.32+.05*(1 if i%3 else -1),.14)
        for i in range(3): on(cyl((0,0,0),.24,.16,bk,bevel=.03),1.95+i*.72,-.32,.08); on(cyl((0,0,0),.15,.20,ivory,bevel=.03),1.95+i*.72,-.32,.16); on(cube((0,0,0),(.03,.14,.02),red),1.95+i*.72,-.26,.27)
        for i in range(9): q=on(cube((0,0,0),(.12,.34,.02),mat('#e0a81a') if i%2==0 else bk),1.62+i*.22,-1.0,.02)
        on(cyl((0,0,0),.26,.10,mat('#e0a81a'),bevel=.02),3.95,-.95,.06); on(cyl((0,0,0),.19,.24,red,bevel=.05),3.95,-.95,.14)
        for x,c_ in((-3.6,'#ffb02e'),(-3.3,'#ff3b1c'),(-3.0,'#5bd06a'),(-2.7,'#ffb02e')): on(sph((0,0,0),.065,mat('#111111',.2,emit=5 if c_!='#5bd06a' else 2,ec=c_),seg=20),x,1.18,.04)
        cu=mat('#e9e4d4',.35); o=cyl((0,0,0),.27,.52,cu,v=40); on(o,-4.15,-.2,.28); on(cyl((0,0,0),.235,.02,mat('#2a140a',.1)),-4.15,-.2,.545); o=tor((0,0,0),.16,.04,cu,(math.radians(90),0,0)); on(o,-4.47,-.2,.28)
        for i in range(2): o=cube((0,0,0),(.9,1.2,.012),mat('#f0e7cf',.8),(0,0,.2+.25*i)); on(o,-4.1+.12*i,-1.15,.02+.012*i)
    area((-3.5,-5.0,6.2),(0,0,.8),1.4,330,'#ffcf94'); area((6,-3.0,4.5),(0,0,1),1.5,120,'#7fb4c9'); point((-.35,-1.3,2.2),22 if P else 18,'#ffa02a' if P else '#dfe8ff',.7)
    cam((.35,-9.2,3.3),(.22,0,.98),31,fstop=3.2,focus=8.6); im=render(48,'AgX',.45,'AgX - Medium High Contrast'); im=bloom(im,.72,.35,(8,30,90)); return grain(vig(np.clip(im,0,1),.42),.035)
M=dict(steampunk=steampunk,cassette=cassette)
if __name__=='__main__': cli(M)
