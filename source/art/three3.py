from b3 import *
def lathe(prof,m,l=(0,0,0),n=64,smooth=True,wob=0,rot=(0,0,0)):
    v=[];f=[]
    for j,(r,z) in enumerate(prof):
        for i in range(n): a=i/n*2*math.pi; q=r*(1+wob*math.cos(a*9)) if wob else r; v.append((q*math.cos(a),q*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    o=mesh(v,f,m,smooth); o.location=l; o.rotation_euler=rot; return o
def curve_prof(p,n=8):
    p=[np.array(q,float) for q in p]; o=[]
    for i in range(len(p)-1):
        a0,a1,a2,a3=p[max(0,i-1)],p[i],p[i+1],p[min(len(p)-1,i+2)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(tuple(.5*((2*a1)+(a2-a0)*t+(2*a0-5*a1+4*a2-a3)*t*t+(3*a1-a0-3*a2+a3)*t**3)))
    return [(max(0,r),z) for r,z in o+[tuple(p[-1])]]
def chiaro(K):
    new(); P=K>.5; r=random.Random(4)
    world('#1a1410',e=.02 if P else 1.9) if P else world('#e8eef2',e=1.25)
    wood=mat('#3a2313',.42,tex=(2.2,'#1c0f08',.35,.70,(1,9,9)),bump=(30,.25,.02)); cube((0,.2,-.25),(12,5,.5),wood,bevel=.05); plane((0,4.2,3),(24,16),mat('#2b2019',.9,tex=(1.2,'#15100c',.3,.75)),(math.radians(90),0,0))
    br=mat('#c8923f',.20,1.,tex=(5,'#7a4f1c',.50,.78),bump=(46,.10,.01)); lathe(curve_prof([(0,0),(.46,0),(.52,.06),(.40,.16),(.78,.40),(1.02,.82),(.97,1.22),(.66,1.56),(.44,1.74),(.43,1.90),(.64,2.10),(.69,2.16),(.62,2.16),(.40,1.94),(.36,1.70)]),br,(.35,.75,.72),80)
    # candle, half gone
    lathe(curve_prof([(0,.02),(.62,.02),(.74,.10),(.80,.22),(.76,.22),(.66,.12),(.22,.10),(.20,.30),(.25,.34),(.17,.34)]),br,(-1.42,-.15,0)); wx=mat('#f2dfb8',.45,sss=.6); cyl((-1.42,-.15,1.18),.155,1.70,wx,bevel=.03); 
    for i in range(11): a=r.uniform(0,6.28); z=r.uniform(1.2,1.98); [sph((-1.42+math.cos(a)*.155,-.15+math.sin(a)*.155,z-j*.05),.038*(1+j*.10),wx,seg=12) for j in range(r.randint(2,7))]
    cyl((-1.42,-.15,2.08),.012,.14,mat('#120d08',.9),v=8); lathe(curve_prof([(0,0),(.052,.07),(.060,.15),(.034,.28),(0,.44)]),mat('#000000',1,emit=34,ec='#ffb04a'),(-1.42,-.15,2.08),24)
    # pomegranates, one of them opened
    sk=mat('#8a1a1c',.33,tex=(2.6,'#c45a2c',.46,.74),bump=(70,.10,.01),coat=.25)
    def pom(x,y,s,rx,rz):
        M=Matrix.Translation((x,y,.50*s))@Euler((rx,0,rz)).to_matrix().to_4x4()@Matrix.Scale(s,4); o=sph((0,0,0),.52,sk,(1,1,.94)); o.matrix_world=M
        for i in range(6): a=i/6*6.2832; o=cyl((0,0,0),.085,.22,sk,v=10,r2=.02); o.matrix_world=M@Matrix.Translation((math.cos(a)*.12,math.sin(a)*.12,.56))@Euler((math.sin(a)*-.42,math.cos(a)*.42,0)).to_matrix().to_4x4()
        o=cyl((0,0,0),.13,.12,sk,v=20); o.matrix_world=M@Matrix.Translation((0,0,.48))
    pom(1.85,-.35,1.16,.5,.6); pom(2.42,-1.05,.84,-.9,1.9)
    M=Matrix.Translation((.62,-1.02,.47))@Euler((math.radians(66),0,math.radians(16))).to_matrix().to_4x4(); o=lathe([(.50*math.sin(t),-.50*math.cos(t)) for t in np.linspace(0,math.pi/2,16)],sk); o.matrix_world=M; o=cyl((0,0,0),.49,.03,mat('#f0d9a0',.6,sss=.3),bevel=.01); o.matrix_world=M; sd=mat('#8f0612',.10,trans=.35,coat=.8,sss=.3)
    for i in range(120):
        t=i*2.39996; q=.42*math.sqrt((i+.5)/120); a=t%(math.pi/3)
        if abs(a-math.pi/6)*q>.17*q+.06 and q>.14: continue
        o=sph((0,0,0),.040,sd,(1,.8,1.25),12); o.matrix_world=M@Matrix.Translation((q*math.cos(t),q*math.sin(t),.035+r.uniform(-.008,.02)))
    for i in range(11): sph((1.05+r.uniform(-.1,.75),-1.45+r.uniform(-.32,.35),.035),.042,sd,(1,.8,.9),12)
    bx=mat('#4a2a16',.5,tex=(2.4,'#24120a',.35,.7,(1,9,9))); cube((.35,.85,.36),(2.3,1.7,.72),bx,(0,0,.10),bevel=.03); cube((.35,.85,.60),(2.36,1.76,.03),mat('#1a0f08',.6),(0,0,.10)); kn=mat('#c9c9c4',.18,1.); o=cube((-.45,-1.35,.05),(1.25,.16,.018),kn,(0,0,.32),bevel=.004); cube((-1.28,-1.625,.055),(.62,.15,.07),mat('#2a160c',.4),(0,0,.32),bevel=.03)
    area((-5.2,-3.6,5.2),(.3,-.2,.6),.7,900 if P else 120,'#ffcf98' if P else '#ffffff'); point((-1.42,-.15,2.32),9 if P else 2,'#ff9a3c',.06)
    if not P: area((2,-8,5),(0,0,.5),6,900,'#ffffff')
    cam((.48,-8.8,2.5),(.48,0,1.22),43,fstop=4.,focus=8.4); im=render(40,'AgX',.35 if P else .1,'AgX - Medium High Contrast'); 
    if P: im=bloom(im,.78,.30,(8,30,90)); return grain(vig(np.clip(im*np.array([1.03,1.,.93],np.float32),0,1),.35),.03)
    return grain(np.clip(im,0,1),.01)
def voxmesh(V,pal,s=.2,smooth=False):
    nx,ny,nz=V.shape; mats=[mat(c,.75) if not (isinstance(c,tuple)) else mat(c[0],.4,emit=c[1],ec=c[0]) for c in pal]; v=[];f=[];idx=[]; C=((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)); Q={(1,0,0):((1,0,0),(1,1,0),(1,1,1),(1,0,1)),(-1,0,0):((0,1,0),(0,0,0),(0,0,1),(0,1,1)),(0,1,0):((1,1,0),(0,1,0),(0,1,1),(1,1,1)),(0,-1,0):((0,0,0),(1,0,0),(1,0,1),(0,0,1)),(0,0,1):((0,0,1),(1,0,1),(1,1,1),(0,1,1)),(0,0,-1):((0,1,0),(1,1,0),(1,0,0),(0,0,0))}
    for x,y,z in zip(*np.nonzero(V)):
        for d in C:
            a,b,c=x+d[0],y+d[1],z+d[2]
            if 0<=a<nx and 0<=b<ny and 0<=c<nz and V[a,b,c]: continue
            n=len(v); v+=[((x+q[0]-nx/2)*s,(y+q[1]-ny/2)*s,(z+q[2])*s) for q in Q[d]]; f.append((n,n+1,n+2,n+3)); idx.append(int(V[x,y,z])-1)
    o=mesh(v,f,None,smooth,mats,idx); return o
def voxel(K):
    new(); P=K>.5; r=random.Random(7); N=46; V=np.zeros((N,N,64),np.int32)
    pal=['#6fbf4a','#5fae40','#82cc58','#8a5a36','#74492a','#8f8f97','#777780','#f7a8c4','#f58fb4','#ffc4d8','#6b4226','#f3ead8','#d8432f','#b8321f','#4fb8e0','#8fdcf2',('#ffd36a',3.2),'#3a2a22','#ffffff','#22222a','#e8c98a','#f2b134','#c9b08a','#2f7f9f','#f29aa0']; z0=26; c=N/2
    n=lambda x,y,s:math.sin(x*.5+s)*math.cos(y*.43+s*2)+.5*math.sin(x*.9+y*.8+s)
    hgt=lambda x,y:z0+int(max(0,3.2*math.exp(-((x-12)**2+(y-34)**2)/60.)+2.2*math.exp(-((x-34)**2+(y-34)**2)/50.)+.5*n(x,y,1)))
    for x in range(N):
        for y in range(N):
            d=math.hypot(x-c,y-c)+1.3*n(x,y,3)
            if d<20:
                h=hgt(x,y); dep=int((20-d)**1.12*.95+2+r.random()*2)
                for z in range(max(0,h-dep),h+1): V[x,y,z]=(r.choice((1,2,3)) if z==h else (r.choice((4,5)) if z>h-5 else r.choice((6,7))))
    # stream, falling off the front edge
    for y in range(0,32):
        x0=27+int(3*math.sin(y*.22)); 
        for x in range(x0,x0+4):
            if V[x,y].any(): h=int(np.max(np.nonzero(V[x,y])[0])); V[x,y,h]=r.choice((15,15,16)); 
            if V[x,y].any() and h>z0: V[x,y,z0+1:h+1]=0; V[x,y,z0]=15
    ys=[y for y in range(N) if V[28,y].any()]; y0=min(ys)-1
    for x in range(24,32):
        yy=[y for y in range(N) if V[x,y].any()]
        if yy and V[x,min(yy),:].any():
            h=int(np.max(np.nonzero(V[x,min(yy)])[0]))
            if V[x,min(yy),h] in(15,16):
                for z in range(4,h+1): V[x,min(yy)-1,z]=r.choice((15,16,16,19)) if r.random()<(.96 if z>14 else .5) else 0
    # tree in flower
    tx,ty=13,29; g=hgt(tx,ty)
    for z in range(g,g+13): V[tx:tx+2,ty:ty+2,z]=11
    for q in range(5): V[tx-q,ty,g+8+q//2]=11; V[tx+1+q,ty+1,g+9+q//2]=11
    for (a,b,z,R) in((tx,ty,g+16,7.2),(tx-6,ty,g+13,4.8),(tx+7,ty+1,g+13,5.2),(tx+1,ty-5,g+13,4.6)):
        for x in range(N):
            for y in range(N):
                for w in range(g+5,64):
                    if ((x-a)**2+(y-b)**2+((w-z)*1.25)**2)<(R+r.uniform(-.9,.5))**2 and not V[x,y,w]: V[x,y,w]=r.choice((8,8,9,10))
    for _ in range(46): x,y=r.randint(5,24),r.randint(16,38); h=np.nonzero(V[x,y])[0]; h=[q for q in h if q<z0+6]; (V.__setitem__((x,y,max(h)+1),r.choice((8,10))) if h and V[x,y,max(h)] in(1,2,3) and not V[x,y,max(h)+1] else None)
    # house
    hx0,hy0=30,27; g=hgt(hx0+4,hy0+3); V[hx0:hx0+11,hy0:hy0+9,z0:g+9]=12; V[hx0:hx0+11,hy0:hy0+9,z0:g+2]=6
    for x in(hx0,hx0+10):
        for y in(hy0,hy0+8): V[x,y,g:g+9]=11
    V[hx0+4:hx0+7,hy0,g+1:g+7]=18; V[hx0+6,hy0,g+4]=22; V[hx0+1:hx0+3,hy0,g+4:g+7]=17; V[hx0+8:hx0+10,hy0,g+4:g+7]=17; V[hx0,hy0+3:hy0+6,g+4:g+7]=17
    for q in range(7): V[hx0-2+q:hx0+13-q,hy0-2:hy0+11,g+9+q]=r.choice((13,13,14)); 
    for q in range(6): V[hx0-1+q:hx0+12-q,hy0-1:hy0+10,g+9+q]=12 if q<0 else 13
    V[hx0+8:hx0+10,hy0+5:hy0+7,g+9:g+18]=7
    for i,(dx,dz) in enumerate(((0,0),(1,2),(0,4),(2,6))): V[hx0+8+dx:hx0+10+dx+i//2,hy0+5:hy0+7,g+19+dz]=19
    # path, lantern, cow with opinions
    for i in range(15): x=hx0+4-i//4; y=hy0-1-i; h=[q for q in np.nonzero(V[x,y])[0] if q<z0+6]; 
    for i in range(14):
        for dx in(0,1,2): x,y=hx0+4+dx-(i//3),hy0-1-i; h=[q for q in np.nonzero(V[x,y])[0] if q<z0+5]; (V.__setitem__((x,y,max(h)),21) if h and V[x,y,max(h)] in(1,2,3) else None)
    for (x,y) in((36,20),(22,17)): g=hgt(x,y); V[x,y,g+1:g+6]=18; V[x-1:x+2,y-1:y+2,g+6]=18; V[x-1:x+2,y-1:y+2,g+7:g+9]=17; V[x-1:x+2,y-1:y+2,g+9]=18
    x,y=13,15; g=z0+1; 
    for a,b in((0,0),(6,0),(0,2),(6,2)): V[x+a,y+b,g:g+3]=19
    V[x:x+7,y:y+3,g+3:g+7]=19; V[x+2:x+4,y,g+4:g+7]=20; V[x+5:x+7,y:y+2,g+5:g+7]=20; V[x+1,y+1:y+3,g+6]=20; V[x-3:x,y:y+3,g+5:g+9]=19; V[x-4,y:y+3,g+5:g+7]=25; V[x-3,y,g+8]=20; V[x-3,y+2,g+8]=20; V[x-3,y,g+7]=20; V[x-2,y-1,g+9]=19; V[x-2,y+3,g+9]=19; V[x-1,y,g+9:g+11]=21; V[x-1,y+2,g+9:g+11]=21; V[x+7,y+1,g+3:g+7]=20
    o=voxmesh(V,pal,.2,False)
    if not P:
        bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.001); bpy.ops.object.mode_set(mode='OBJECT'); m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=14; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    for (a,b,z,s) in((-4.6,2.2,9.6,.9),(4.8,1.2,10.8,.8),(4.6,-2.6,2.6,.7)): [cube((a+i*.62*s,b+.07*(i%2),z+(.13 if i%2 else 0)*s),(.64*s,(.6+.16*(i%2))*s,(.44+.23*(i%2))*s),mat('#ffffff',.9),bevel=0 if P else .2) for i in range(4)]
    world((0,'#bfe6f2'),(.5,'#8fcfee'),(1,'#5aa9e0'),e=.95); sun((-5,-6,9),4.2,'#fff0d0',.03); cam((9.2,-17.5,13.6),(.1,.2,5.35),47); im=render(32,'Standard',-.12); return grain(np.clip(sat(im,1.10),0,1),.008)
def lowpoly(K):
    new(); P=K>.5; r=random.Random(11); nx,ny=40,44; pal=dict(snow='#f7f3ff',rock='#8a7fa6',rock2='#6f6690',gr='#5fae8a',gr2='#3f8f7a',sand='#f0cf9a',deep='#2f6f74')
    def hh(x,y): 
        m=max(0,(y-3.2))*.62; a=abs(math.sin(x*.42+1.1)+.6*math.sin(x*.93+.4)); q=m*(.45+.75*a)*math.exp(-max(0,y-11)*.14); q+=.55*math.sin(x*.7+y*.5)*(y>1)*min(1,(y-1)*.4); side=max(0,abs(x)-5.0)*.40; lk=((x-.4)/4.2)**2+((y+1.6)/3.4)**2; return (q+side+.35)*min(1,max(0,lk-.72)*1.6)-(.5 if lk<.75 else 0)
    v=[];f=[];idx=[]
    for j in range(ny+1):
        for i in range(nx+1): x=-13+26*i/nx; y=-8+24*j/ny; x+=r.uniform(-.24,.24); y+=r.uniform(-.22,.22); v.append((x,y,hh(x,y)+r.uniform(-.12,.12)*(1 if hh(x,y)>.05 else .2)))
    ks=list(pal)
    for j in range(ny):
        for i in range(nx):
            a=j*(nx+1)+i; T=((a,a+1,a+nx+2),(a,a+nx+2,a+nx+1)) if (i+j)%2 else ((a,a+1,a+nx+1),(a+1,a+nx+2,a+nx+1))
            for t in T:
                p=[np.array(v[q]) for q in t]; n=np.cross(p[1]-p[0],p[2]-p[0]); n=n/np.linalg.norm(n); z=sum(q[2] for q in p)/3; s=abs(n[2]); k='sand' if z<.16 else 'snow' if (z>3.7+r.uniform(-.5,.5) and s>.30) else ('rock' if r.random()<.5 else 'rock2') if (z>2.2+r.uniform(-.4,.4) or s<.62) else ('gr' if r.random()<.55 else 'gr2'); f.append(t); idx.append(ks.index(k))
    o=mesh(v,f,None,not P,[mat(c,.85) for c in pal.values()],idx)
    if not P: m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=10; m=o.modifiers.new('ss','SUBSURF'); m.levels=m.render_levels=1
    wv=[];wf=[]
    for j in range(15):
        for i in range(19): wv.append((-6+12.8*i/18+r.uniform(-.2,.2),-6.6+10.4*j/14+r.uniform(-.2,.2),-.06+r.uniform(-.05,.05)*(1 if P else .0)))
    for j in range(14):
        for i in range(18): a=j*19+i; wf+=[(a,a+1,a+20),(a,a+20,a+19)]
    mesh(wv,wf,mat('#3fb0c4',.12,coat=.5),not P)
    g1,g2,tk=mat('#2f7f5f',.85),mat('#3f9a6a',.85),mat('#6b4030',.9); sg=6 if P else 40
    def tree(x,y,s): z=hh(x,y)-.06; cyl((x,y,z+.18*s),.07*s,.4*s,tk,v=5 if P else 24); [cyl((x,y,z+(.62+q*.46)*s),(.52-q*.12)*s,.72*s,g1 if q%2 else g2,(0,0,q*.5+x),sg,r2=0,smooth=not P) for q in range(3)]
    for _ in range(70):
        x,y=r.uniform(-9,9),r.uniform(-5.4,6.5); h=hh(x,y)
        if .12<h<2.4 and not(1.5<x<4.4 and .8<y<3.4): tree(x,y,r.uniform(.8,1.5))
    # cabin by the water, balloon above it
    z=hh(2.9,2.2)+.02; wd=mat('#b5623a',.8); cube((2.9,2.2,z+.42),(1.5,1.15,.95),wd,(0,0,.35)); o=extrude([(-.78,0),(.78,0),(0,.78)],1.75,mat('#5a3a4a',.8),(2.9,2.2,z+.86),(math.radians(90),0,.35+math.pi/2)); cube((2.9-.19,2.2-.54,z+.40),(.34,.10,.42),mat('#000000',.5,emit=5,ec='#ffd27a'),(0,0,.35)); cube((3.3,2.55,z+1.35),(.22,.22,.8),mat('#8a7fa6',.9),(0,0,.35))
    bx,by,bz=-2.5,2.4,6.25; me=bpy.data.meshes.new('b'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2 if P else 4,radius=1.32); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('b',me); bpy.context.collection.objects.link(o); o.location=(bx,by,bz); o.scale=(1,1,1.1)
    for c in('#ff5a4a','#ffd15a','#fff3e0'): me.materials.append(mat(c,.7))
    for p in me.polygons: a=math.atan2(p.center[1],p.center[0]); p.material_index=int((a+math.pi)/(2*math.pi)*12)%3 if p.center[2]>-1.05 else 0; p.use_smooth=not P
    for q in me.vertices:
        if q.co.z<-.35: k=1-(-q.co.z-.35)*.42; q.co.x*=k; q.co.y*=k; q.co.z*=1.28
    cube((bx,by,bz-2.32),(.46,.46,.38),tk); [tube([(bx+sx*.2,by+sy*.2,bz-2.12),(bx+sx*.34,by+sy*.34,bz-1.45)],.012,tk) for sx in(-1,1) for sy in(-1,1)]
    for (a,b,z,s) in((4.6,9,8.4,1.2),(-7,10,7.6,1.),(.8,13,9.6,.9)): [ico((a+i*.9*s,b,z+.2*math.sin(i*2)),(.72-.12*abs(i-1.5))*s,mat('#fff3f0',.95),1 if P else 4,(1.15,.8,.72),smooth=not P) for i in range(4)]
    world((0,'#ffd2b0'),(.28,'#ffb3a0'),(.6,'#c99ad0'),(1,'#6f7fc8'),e=.80); sun((-7,-5,5.5),4.4,'#ffd9a0',.02); cam((.2,-15.5,5.3),(.1,2.2,3.05),37); im=render(32,'Standard',-.05); return grain(np.clip(sat(im,1.08),0,1),.008)
def isometric(K):
    new(); P=K>.5; r=random.Random(3); R90=(math.radians(90),0,0); wl=mat('#2f8f87',.8); wl2=mat('#37a096',.8); tr=mat('#f6ead2',.6); fl=mat('#d98a52',.6,tex=(1.4,'#c4713e',.35,.7,(1,10,1))); wd=mat('#a8683c',.5,tex=(2,'#8a4f2a',.35,.7,(10,1,1))); dk=mat('#5a3322',.5); wt=mat('#fbf3e2',.7); co=mat('#f0643c',.7); ye=mat('#f7b733',.6); nv=mat('#22395c',.7); pk=mat('#f29aa0',.7); gn=mat('#3f8f4a',.6); bk=mat('#1c1b22',.4)
    cube((0,0,-.2),(6.36,6.36,.4),mat('#e9d9b8',.8)); [cube((-2.8+i*.62,0,.015),(.60,6.0,.03),fl) for i in range(10)]
    cube((-3.075,0,1.9),(.15,6.3,4.2),wl); cube((0,3.075,1.9),(6.3,.15,4.2),wl2); cube((-2.96,0,.22),(.08,6.,.36),tr); cube((0,2.96,.22),(6.,.08,.36),tr); cube((-3.075,3.075,1.93),(.152,.152,4.26),wl); cube((-3.075,0,4.03),(.2,6.3,.08),tr); cube((-3.075,3.075,4.03),(.2,.2,.082),tr); cube((0,3.075,4.03),(6.3,.2,.08),tr)
    # window on the right wall, evening outside
    cube((1.35,2.99,2.45),(1.9,.06,1.6),mat('#000000',.5,emit=2.3,ec='#ffb46a')); [cube((x,2.94,2.45),(.09,.12,1.75),tr) for x in(.38,1.35,2.32)]; [cube((1.35,2.94,z),(2.05,.12,.09),tr) for z in(1.6,2.45,3.3)]; cube((1.35,2.86,1.54),(2.3,.3,.07),tr); [cube((x,2.95,1.9+h/2-.25),(.3,.02,h),nv) for x,h in((.62,.5),(.95,.8),(1.6,.4),(1.92,.9),(2.15,.55))]
    for s in(-1,1): [cyl((1.35+s*(1.05+i*.11),2.84,2.5),.07,2.0,co,v=14) for i in range(4)]
    cyl((1.35,2.84,3.52),.03,3.1,dk,(0,math.radians(90),0),12)
    # bed with a cat that pays no rent
    cube((-1.7,1.45,.32),(2.2,2.9,.34),wd,bevel=.04); cube((-1.7,2.86,.75),(2.2,.12,1.2),wd,bevel=.05); cube((-1.7,1.42,.62),(2.06,2.74,.34),wt,bevel=.10); cube((-1.7,.95,.70),(2.14,1.85,.32),nv,bevel=.10); [cube((-1.7,.25+i*.36,.872),(2.145,.12,.012),ye) for i in range(5)]; [cube((-2.22+i*1.04,2.40,.92),(.86,.5,.24),(wt,pk)[i],(math.radians(16),0,0),bevel=.10) for i in(0,1)]
    ca=mat('#f2a14a',.8); sph((-1.45,.95,1.0),.34,ca,(1.15,.9,.55)); sph((-1.12,.72,1.06),.17,ca,(1,1,.88)); [cyl((-1.12+q*.09,.72,1.22),.055,.11,ca,v=8,r2=.0) for q in(-1,1)]; tube([(-1.75,.8,.96),(-1.8,.55,.94),(-1.5,.5,.94),(-1.25,.52,.94)],.055,ca)
    # desk, laptop, lamp, chair
    cube((1.55,2.35,1.0),(2.3,1.0,.08),wd,bevel=.02); [cube((1.55+sx*1.05,2.35+sy*.4,.5),(.08,.08,1.),dk) for sx in(-1,1) for sy in(-1,1)]; cube((2.25,2.35,.72),(.8,.9,.5),wd,bevel=.02); [cube((2.25,1.885,.60+i*.24),(.7,.03,.2),tr,bevel=.01) for i in(0,1)]
    cube((1.35,2.15,1.055),(.72,.48,.03),mat('#c9c9cc',.3,.8),bevel=.01); cube((1.35,2.45,1.31),(.72,.03,.48),mat('#c9c9cc',.3,.8),(math.radians(-12),0,0),bevel=.01); cube((1.35,2.43,1.31),(.66,.03,.42),mat('#000000',.3,emit=2.2,ec='#7fd8ff'),(math.radians(-12),0,0))
    cyl((.65,2.45,1.06),.14,.04,ye); tube([(.65,2.45,1.08),(.65,2.45,1.5),(.72,2.36,1.75),(.88,2.2,1.78)],.02,ye); cyl((.92,2.16,1.70),.17,.2,ye,(math.radians(22),math.radians(-18),0),r2=.07); point((.92,2.12,1.58),9,'#ffd08a',.06)
    cyl((2.05,2.5,1.12),.07,.16,co); [cyl((2.3+i*.02,2.5,1.16),.012,.26,(ye,nv,gn)[i],(0,.1*i-.1,0),8) for i in range(3)]; cyl((2.3,2.5,1.10),.055,.13,wt)
    cube((1.35,1.15,.58),(.62,.6,.08),co,bevel=.04); cube((1.35,.87,1.0),(.6,.07,.72),co,bevel=.04); [cyl((1.35+sx*.25,1.15+sy*.24,.28),.025,.56,dk,v=10) for sx in(-1,1) for sy in(-1,1)]
    # rug, records, player, plants
    cyl((.7,-1.0,.045),1.45,.03,co,v=64); cyl((.7,-1.0,.055),1.2,.03,tr,v=64); cyl((.7,-1.0,.065),.95,.03,ye,v=64); cyl((.7,-1.0,.075),.55,.03,nv,v=64)
    cube((-2.55,-1.2,.42),(.8,1.9,.8),wd,bevel=.02); cube((-2.14,-1.2,.42),(.02,1.7,.62),dk); [cube((-2.16,-1.95+i*.085,.40),(.10,.055,.56-.04*(i%3)),(co,ye,nv,tr,pk,gn)[i%6]) for i in range(18)]
    cube((-2.55,-1.55,.90),(.66,.72,.14),dk,bevel=.02); cyl((-2.55,-1.55,.985),.28,.02,bk,v=48); cyl((-2.55,-1.55,1.0),.09,.012,co,v=24); tube([(-2.3,-1.28,1.02),(-2.3,-1.5,1.04),(-2.42,-1.62,1.01)],.013,mat('#d9d9dc',.2,1.)); cube((-2.6,-.62,1.12),(.5,.42,.6),ye,bevel=.03); cyl((-2.34,-.62,1.16),.15,.03,bk,(0,math.radians(90),0),32)
    def plant(x,y,z,s,n,w=.16,pt=co): 
        cyl((x,y,z+.18*s),.22*s,.36*s,pt,r2=.28*s,v=32); 
        for i in range(n):
            a=i*2.4; h=r.uniform(.7,1.25)*s; o=r.uniform(.25,.6)*s; v=[];f=[]
            for j in range(9): t=j/8; q=w*s*math.sin(min(1,t*1.04+.06)*math.pi)**.8; cx,cy,cz=x+math.cos(a)*o*t**1.5,y+math.sin(a)*o*t**1.5,z+.34*s+h*(t-.34*t*t*t); v+=[(cx-math.sin(a)*q,cy+math.cos(a)*q,cz),(cx+math.sin(a)*q,cy-math.cos(a)*q,cz)]
            for j in range(8): f.append((2*j,2*j+1,2*j+3,2*j+2))
            mesh(v,f,(gn,mat('#2f7a4f',.6),mat('#6fae4a',.6))[i%3],True)
    plant(2.45,-.2,.03,1.15,11,.13,tr); plant(-2.6,2.5 if 0 else .02-.9+.95,.03,.001,1) if 0 else None; plant(2.35,2.72,1.58,.42,8,.15,pk); plant(-2.62,-1.0+.95,.86 if 0 else .03,.75,9,.15,ye)
    # pictures: from the other rooms of this very page
    for n_,y,z,w in(('travel',1.1,2.75,.92),('bauhaus',-.05,2.95,.66),('popart',-.95,2.65,.84)): cube((-2.96,y,z),(.05,w+.1,w*1.25+.1),dk if n_!='bauhaus' else tr); o=plane((-2.93,y,z),(w,w*1.25),mat(None,.7,img=f'{OUT}{n_}_a.png'),(math.radians(90),0,math.radians(90)))
    for i in range(22): t=i/21; y=-2.9+5.8*t; z=3.78-.30*math.sin((t*3%1)*math.pi); sph((-2.94,y,z),.045,mat('#000000',.5,emit=9,ec=('#ffd27a','#ff9a6a','#ffe9b0')[i%3]),seg=10)
    [cube((x,y,.07),(.2,.46,.08),c_,(0,0,a),bevel=.03) for x,y,a,c_ in((2.2,-2.5,.2,nv),(2.5,-2.45,.35,nv))]; cube((-.5,-2.2,.18),(.7,.5,.3),pk,(0,0,.5),bevel=.02); cube((-.46,-2.16,.37),(.6,.42,.08),nv,(0,0,.62),bevel=.01)
    world('#f7d9c4' if P else '#f7d9c4',e=.62); sun((6,-5,8),2.6,'#fff0dc',.06); area((1.3,2.4,2.5),(0,-1,.5),1.2,60,'#ffb06a')
    if P: cam((20,-20,17.6),(-.1,.1,1.36),50,ortho=11.5)
    else: cam((3.9,-4.3,3.3),(-1.1,1.2,1.15),17)
    im=render(36,'Standard',-.10); return grain(np.clip(sat(im,1.06),0,1),.006)
def prints():
    f='/tmp/prints.png'
    if os.path.exists(f): return f
    R=np.random.default_rng(3); n=1024; o=np.full((n,n),.5,np.float32); x,y=np.mgrid[0:n,0:n].astype(np.float32)[::-1]
    for _ in range(30):
        cx,cy,a=R.uniform(0,n),R.uniform(0,n),R.uniform(0,3.1); dx=(x-cx+n/2)%n-n/2; dy=(y-cy+n/2)%n-n/2; u=dx*math.cos(a)+dy*math.sin(a); v=-dx*math.sin(a)+dy*math.cos(a); m=np.clip(1.25-np.hypot(u/72,v/104),0,1); m=m*m*(3-2*m); d=np.hypot(u*1.12,v*.74+18*np.cos(u/46))+4*np.sin(u/27+v/39); o=lin(o,.5+.5*np.sin(d*.62),np.clip(m*1.6,0,1))
    cv2.imwrite(f,(cv2.GaussianBlur(o,(0,0),1.1)*255).astype(np.uint8)); return f
def clay_mat(c,P,sc=.55,rough=.62):
    m=mat(c,rough if P else .12,sss=.12 if P else 0,coat=0 if P else .7)
    if P:
        t=m.node_tree; N=t.nodes.new; K_=t.links.new; tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc,)*3; i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(prints()); i.image.colorspace_settings.name='Non-Color'; i.projection='BOX'; i.projection_blend=.35; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.2; n.inputs['Detail'].default_value=5
        b1=N('ShaderNodeBump'); b1.inputs['Strength'].default_value=.75; b1.inputs['Distance'].default_value=.16; b2=N('ShaderNodeBump'); b2.inputs['Strength'].default_value=.42; b2.inputs['Distance'].default_value=.020; K_(tc.outputs['Object'],mp.inputs['Vector']); K_(mp.outputs['Vector'],i.inputs['Vector']); K_(tc.outputs['Object'],n.inputs['Vector']); K_(n.outputs['Fac'],b1.inputs['Height']); K_(i.outputs['Color'],b2.inputs['Height']); K_(b1.outputs['Normal'],b2.inputs['Normal']); K_(b2.outputs['Normal'],t.nodes['Principled BSDF'].inputs['Normal'])
    return m
def clay(K):
    new(); P=K>.5; r=random.Random(5); C=lambda c,s=.55:clay_mat(c,P,s); gy,dg,te,pu,or_,wh,bk,rd,ye=C('#8f9fb5'),C('#5f6f8c'),C('#3fa08f'),C('#9a5fa8'),C('#f0843c'),C('#fbf6ea',.8),C('#1d1a20'),C('#e0402f'),C('#e8b04a')
    def lump(o,a=.05,s=.6):
        if P and o.type=='MESH': t=bpy.data.textures.new('t','CLOUDS'); t.noise_scale=s; m=o.modifiers.new('d','DISPLACE'); m.texture=t; m.strength=a; m.mid_level=.5; m.texture_coords='GLOBAL'
        return o
    # wall and ledge
    plane((0,5,3),(30,20),C('#f2c14a',.16),(math.radians(90),0,0)); lump(cube((0,.6,-.55),(14,4.4,1.1),C('#d9694a',.3),bevel=.22,seg=6),.10,1.2)
    # the pigeon, judging
    lump(sph((0,0,1.55),1.22,gy,(1.0,1.06,1.10),64),.09); lump(sph((0,-.34,2.35),.86,te,(1.02,.98,.72),64),.06); lump(sph((.02,-.42,2.86),.80,pu,(.98,.96,.50),64),.05); lump(sph((.04,-.46,3.52),.80,gy,(1.02,1.0,.98),64),.06)
    for s in(-1,1):
        o=lump(sph((s*1.10,.10,1.55),.80,dg,(.32,1.02,1.12),48,(0,s*-.16,0)),.06); [lump(sph((s*1.32,-.05+i*.34,1.10-.14*i),.30,gy if i%2 else dg,(.26,.66,1.2),24,(-.35,0,0)),.02) for i in range(3)]
        sph((s*.36+.04,-1.06,3.66),.30,wh,(1,.72,1),40); sph((s*.36+.04+(-.04 if s==1 else .07),-1.265,3.60),.105,bk,(1,.5,1),24); sph((s*.36+.02,-1.31,3.645),.028,mat('#ffffff',.1,emit=1.),seg=10)
        o=lump(sph((s*.36+.04,-1.03,3.87),.345,gy,(1.04,.82,.42),32,(.30,s*.30,0)),.02)
        tube([(s*.42,-.35,.62),(s*.44,-.45,.22),(s*.44,-.50,.08)],.095,or_); [tube([(s*.44,-.46,.07),(s*.44+q*.22,-.74,.06),(s*.44+q*.36,-.98,.05)],.075,or_) for q in(-1,0,1)]
    o=lump(cyl((.04,-1.42,3.30),.185,.58,or_,(math.radians(102),0,0),24,bevel=.05,r2=.04),.02); [sph((.04+q*.085,-1.13,3.42),.105,wh,(1,.9,.8),20) for q in(-1,1)]
    # scarf he did not ask for
    for i in range(34): a=i/34*6.2832; sph((math.cos(a)*.74+.01,-.36+math.sin(a)*.70,2.66+.06*math.sin(a*2)),.185,rd if (i//3)%2 else wh,(1,1,.95),18)
    for i in range(9): sph((.52+.05*math.sin(i),-1.04-.03*i,2.52-i*.17),.20,rd if (i//2)%2 else wh,(1,.5,.72),18); 
    [tube([(.40+i*.07,-1.28,.98),(.38+i*.08,-1.32,.78)],.028,rd) for i in range(5)]
    # samosa, unattended
    v=[(-.52,-.34,0),(.52,-.30,0),(.02,.42,0),(.0,-.02,.80)]; o=mesh(v,[(0,2,1),(0,1,3),(1,2,3),(2,0,3)],ye,True); o.location=(1.86,-1.10,.03); o.rotation_euler=(0,0,.3); b=o.modifiers.new('b','BEVEL'); b.width=.12; b.segments=6; s_=o.modifiers.new('s','SUBSURF'); s_.levels=s_.render_levels=3; lump(o,.05,.3); [sph((1.86+x,-1.10+y,.07),.05,ye,seg=10) for x,y in((-.75,-.28),(-.62,-.5),(.6,-.5),(.78,-.15))]
    cyl((-1.86,-1.05,.30),.30,.60,wh,bevel=.05,r2=.36,v=40); cyl((-1.86,-1.05,.585),.30,.05,C('#b06a34'),v=40); o=tor((-2.22,-1.05,.34),.17,.055,wh,(math.radians(90),0,0)); [lump(tube([(-1.86+q*.1,-1.05,.72),(-1.80+q*.1,-1.02,.92),(-1.92+q*.1,-1.02,1.12),(-1.84+q*.1,-1.0,1.34)],.045,wh),.01) for q in(-1,1)]
    world('#f6e6cf',e=.34); area((-5.5,-6,7.5),(0,0,2),2.4,900,'#ffe6c4'); area((6,-4,4),(0,0,2),3,190,'#9ac4ff'); cam((.1,-11.2,2.75),(.02,0,2.08),41,fstop=2.6,focus=10.0)
    im=render(40,'AgX',.55,'AgX - Punchy'); return grain(np.clip(sat(im,1.06),0,1),.012)
M=dict(chiaro=chiaro,voxel=voxel,lowpoly=lowpoly,isometric=isometric,clay=clay)
if __name__=='__main__': cli(M)
