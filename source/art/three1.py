from b3 import *
def checker(a,b,s,rough=.12):
    m=mat(a,rough); t=m.node_tree; N=t.nodes.new; k=N('ShaderNodeTexChecker'); k.inputs['Scale'].default_value=s; k.inputs['Color1'].default_value=lc(a); k.inputs['Color2'].default_value=lc(b); g=N('ShaderNodeNewGeometry'); t.links.new(g.outputs['Position'],k.inputs['Vector']); t.links.new(k.outputs['Color'],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def vaporwave(K):
    new(); P=K>.5
    world((0,'#ffc4de'),(.30,'#f7a8e0'),(.62,'#9d8cf0'),(1,'#5fd0e6'),e=1.05) if P else world((0,'#e9edf0'),(.3,'#c5d6e6'),(.6,'#8fb3d6'),(1,'#5b8fc4'),e=1.0)
    plane((0,0,0),80,checker('#ff8cc6','#e9fbff',1.0) if P else checker('#8f8f8c','#e9e8e4',1.0,.3))
    mb=mat('#fff3fb' if P else '#efece6',.28,tex=(2.2,'#f2a9d6' if P else '#b9b5ae',.48,.62),coat=.3)
    # a marble elephant, as if Athens had been in Karnataka: spheres melted together, then sanded
    T=Matrix.Translation((0,.05,3.66))@Matrix.Rotation(math.radians(26),4,'Z'); pt=[]
    def b(l,r,sc=(1,1,1),rot=(0,0,0)): pt.append(sph((0,0,0),r,mb,(1,1,1),32)); o=pt[-1]; o.matrix_world=T@Matrix.Translation(l)@Euler(rot).to_matrix().to_4x4()@Matrix.Diagonal((*sc,1))
    b((0,0,.02),.74,(1,1.,1.08)); b((.27,-.16,.46),.42); b((-.27,-.16,.46),.42); b((0,-.42,-.06),.50,(.95,1,1.1)); b((0,.05,-.62),.60,(1,.95,.9)); b((0,.05,-.98),.62,(1.05,1.,.35))
    P_=[(0,-.62,.02),(0,-.98,-.22),(0,-1.12,-.62),(0,-1.08,-1.02),(0,-1.10,-1.36),(0,-1.34,-1.60),(0,-1.66,-1.50),(0,-1.74,-1.22)]
    def cr(p,t): i=min(int(t),len(p)-2); f=t-i; q=[np.array(p[max(0,min(len(p)-1,i+k))]) for k in(-1,0,1,2)]; return .5*(2*q[1]+(q[2]-q[0])*f+(2*q[0]-5*q[1]+4*q[2]-q[3])*f*f+(3*q[1]-q[0]-3*q[2]+q[3])*f**3)
    for i in range(46): t=i/45; b(tuple(cr(P_,t*(len(P_)-1.001))),(.37*(1-t)+.125*t)*(1+.022*math.sin(i*2.1)))
    for q in(-1,1):
        b((q*1.02,.22,.02),.70,(.92,.13,1.12),(0,q*.10,q*.42)); b((q*1.16,.30,-.34),.46,(.82,.15,1.05),(0,q*.35,q*.46)); b((q*.50,-.60,.16),.115,(.8,.7,.62)); b((q*.50,-.565,.235),.135,(1.1,.7,.35),(0,q*.2,0)); b((q*.40,-.62,-.36),.17,(1,1.2,1))
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in pt: o.select_set(True)
    bpy.context.view_layer.objects.active=pt[0]; bpy.ops.object.join(); o=bpy.context.object; m=o.modifiers.new('r','REMESH'); m.mode='VOXEL'; m.voxel_size=.032; m.use_smooth_shade=True; m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=7
    iv=mat('#fffdf2' if P else '#f3f1ea',.18,coat=.6)
    for q in(-1,1):
        tp=[tuple(T@Vector(v)) for v in((q*.38,-.66,-.40),(q*.45,-.98,-.62),(q*.50,-1.30,-.64),(q*.47,-1.58,-.44))]
        for i in range(30): t=i/29; w=cr(tp,t*2.999); sph(tuple(w),.095*(1-t)**.75+.012,iv,(1,1,1),16)
    def column(x,y,h,r=.42,top=True):
        n=20; p=[]
        for i in range(n*8): a=i/(n*8)*6.2832; rr=r*(1-.075*abs(math.sin(a*n/2))**.7); p.append((rr*math.cos(a),rr*math.sin(a)))
        extrude(p,h,mb,(x,y,h/2+.3)); cube((x,y,.1),(r*2.9,r*2.9,.2),mb,bevel=.02); cyl((x,y,.26),r*1.22,.12,mb,bevel=.03)
        if top: cyl((x,y,h+.34),r*1.25,.12,mb,bevel=.03); cube((x,y,h+.49),(r*2.9,r*2.9,.18),mb,bevel=.02)
    column(0,0,2.0,.50); column(-3.0,5.0,5.2); column(3.2,6.5,5.2); column(-5.4,9.5,5.2); column(5.8,11,5.2); column(2.2,2.2,.95,.36,False)
    sph((-1.75,-1.25,.62),.62,mat('#ffffff',.03,1.)); sph((1.75,-1.6,.32),.32,mat('#ffffff',.03,1.)); ico((1.95,-.3,2.1),.36,mat('#8ff3ff' if P else '#cfcfcf',.05,trans=.0,coat=1),1)
    plane((0,36,7.5),17,mat('#000000',1,emit=1.5,ec='#ffd9a0' if P else '#ffffff'),(math.radians(90),0,0)).scale=(1,1,1) if 0 else (.001,.001,.001)
    cyl((-.4,38,7.2),7.2,.1,mat('#000000',1,emit=1.25 if P else 1.0,ec='#ffe2b0' if P else '#f4f6f8'),(math.radians(90),0,0),96)
    for i,(x,z) in enumerate(((-9,13.5),(8,15),(3,18))):
        for j in range(7): sph((x+(j-3)*1.1,34,z+.5*math.sin(j*2.1)),1.0+.45*math.sin(j*1.3+i),mat('#ffe6f6' if P else '#ffffff',1,emit=.35,ec='#ff9ed2' if P else '#dfe6ee'),(1.2,.4,.62),24)
    area((-5,-5,8),(0,0,3),4,420,'#ffd0ec' if P else '#ffffff'); area((6,-2,4),(0,0,3),2,220,'#4be6ff' if P else '#e6ecf2'); cam((.2,-8.6,2.55),(0,0,2.72),42)
    im=render(64,'Standard',-.15); 
    c=Cv(); hi,sh,bg='#ffffff','#808080','#c3c3c3'
    def win(x,y,w,h,t,body,blue=('#1a2ea8','#8a6cff')):
        c.B(x,y,w,h,bg); c.L(x,y,x+w,y,hi,3); c.L(x,y,x,y+h,hi,3); c.L(x,y+h,x+w,y+h,'#202020',3); c.L(x+w,y,x+w,y+h,'#202020',3); c.B(x+6,y+6,w-12,30,c.lg(x,0,x+w,0,(0,blue[0] if P else '#5a5a5a'),(1,blue[1] if P else '#9a9a9a'))); c.text(t,x+14,y+21,'vt323',26,'#ffffff')
        for i in range(3): q=x+w-34-i*27; c.B(q,y+9,23,22,bg); c.L(q,y+9,q+23,y+9,hi,2); c.L(q,y+9,q,y+31,hi,2); c.L(q,y+31,q+23,y+31,'#202020',2); c.L(q+23,y+9,q+23,y+31,'#202020',2); c.text('×□_'[i],q+12,y+20,'vt323',24,'#101010',1,0,'m')
        body(x+10,y+44,w-20,h-54)
    def b1(x,y,w,h): c.B(x,y,w,h,'#ffffff'); c.B(x+16,y+14,44,44,'#f7d23a',r=22); c.B(x+35,y+24,6,17,'#202020'); c.B(x+35,y+44,6,6,'#202020'); c.text('summer.exe has',x+76,y+26,'vt323',28,'#101010'); c.text('stopped responding',x+76,y+52,'vt323',28,'#101010'); c.B(x+w/2-46,y+h-40,92,30,bg); c.L(x+w/2-46,y+h-40,x+w/2+46,y+h-40,hi,2); c.L(x+w/2-46,y+h-10,x+w/2+46,y+h-10,'#202020',2); c.L(x+w/2+46,y+h-40,x+w/2+46,y+h-10,'#202020',2); c.text('OK',x+w/2,y+h-25,'vt323',26,'#101010',1,0,'m')
    def b2(x,y,w,h): c.B(x,y,w,h,c.lg(0,y,0,y+h,(0,'#ff7ac2' if P else '#9db6cc'),(.55,'#ffc69a' if P else '#dfe5ea'),(.56,'#35c4d8' if P else '#6d8ba3'),(1,'#7a5cff' if P else '#48637a'))); c.O(x+w/2,y+h*.5,h*.27,'#fff0b8' if P else '#ffffff',a0=math.pi,a1=2*math.pi); [c.L(x+w*.5-40+i*9,y+h*.6+i*9,x+w*.5+40-i*9,y+h*.6+i*9,'#fff0b8',4,.7) for i in range(4)]
    win(532,700,344,186,'ERROR',b1); win(36,96,250,196,'SUNSET.BMP',b2)
    if P: 
        for i,ch in enumerate('夏の終わり'): c.text(ch,822,120+i*86,'noto-serif-jp-japanese-600-normal',74,'#ffffff',.95,0,'m')
        c.text('ENDLESS SUMMER',454,1074,'syncopate-latin-700',34,'#4b2a9a',.8,9,'m'); c.text('ENDLESS SUMMER',450,1070,'syncopate-latin-700',34,'#ffffff',1,9,'m')
    im=over(im,c)
    if P: y=np.arange(H)[:,None,None]; im=lin(hx('#4a2a7a')*.35,1.,im)*.96+.03; im=im*(.965+.035*np.sin(y*math.pi/2)); im=ca(bloom(np.clip(im,0,1),.8,.22,(8,30)),2.2); im[860:868]=np.roll(im[860:868],14,1); im[372:375]=np.roll(im[372:375],-20,1)
    return grain(np.clip(im,0,1),.03)
def tile(c='#eef4f2',g='#9fb3b0',s=.22,rough=.12):
    m=mat(c,rough,coat=.4); t=m.node_tree; N=t.nodes.new; L=t.links.new; b=t.nodes['Principled BSDF']; ge=N('ShaderNodeNewGeometry'); sc=N('ShaderNodeVectorMath'); sc.operation='SCALE'; sc.inputs['Scale'].default_value=1/s; L(ge.outputs['Position'],sc.inputs[0]); fr=N('ShaderNodeVectorMath'); fr.operation='FRACTION'; L(sc.outputs[0],fr.inputs[0]); sp=N('ShaderNodeSeparateXYZ'); L(fr.outputs[0],sp.inputs[0]); nm=N('ShaderNodeSeparateXYZ'); ab=N('ShaderNodeVectorMath'); ab.operation='ABSOLUTE'; L(ge.outputs['True Normal'],ab.inputs[0]); L(ab.outputs[0],nm.inputs[0])
    out=None
    for ax in 'XYZ':   # grout lines on the two axes that lie in the wall
        a=N('ShaderNodeMath'); a.operation='LESS_THAN'; a.inputs[1].default_value=.05; L(sp.outputs[ax],a.inputs[0]); q=N('ShaderNodeMath'); q.operation='LESS_THAN'; q.inputs[1].default_value=.5; L(nm.outputs[ax],q.inputs[0]); x=N('ShaderNodeMath'); x.operation='MULTIPLY'; L(a.outputs[0],x.inputs[0]); L(q.outputs[0],x.inputs[1])
        if out is None: out=x
        else: z=N('ShaderNodeMath'); z.operation='MAXIMUM'; L(out.outputs[0],z.inputs[0]); L(x.outputs[0],z.inputs[1]); out=z
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lc(c); mx.inputs[7].default_value=lc(g); L(out.outputs[0],mx.inputs[0]); L(mx.outputs[2],b.inputs['Base Color']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=-.01; L(out.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def liminal(K):
    new(); T=tile(); D_=tile('#a9dcd8','#6aa7a4')
    world('#e8f3ee',e=.05); WL=1.0
    cube((0,12,-.6),(14,44,.2),D_)                                   # pool floor
    cube((-5.2,12,2.5),(.4,44,8),T); cube((5.2,12,2.5),(.4,44,8),T)
    for x,y in((-2.3,3.2),(2.3,3.2),(-2.3,8.4),(2.3,8.4),(-2.3,13.6),(2.3,13.6)): cube((x,y,2.5),(.9,.9,8),T)
    cube((0,12,5.35),(14,44,.3),T)                                   # ceiling
    for y in(5.8,11.0,16.2): cube((0,y,5.25),(3.0,2.4,.16),mat('#ffffff',1,emit=7.5,ec='#eafff6')); 
    # end wall with a round-top doorway that goes on into another room
    cube((-3.2,19,2.5),(4.6,.6,8),T); cube((3.2,19,2.5),(4.6,.6,8),T); cube((0,19,4.9),(3,.6,3.2),T); cube((0,30,2.4),(9,.4,8),T); cube((0,24.5,4.2),(2.6,2.2,.2),mat('#fff',1,emit=9,ec='#fff3d8'))
    for i in range(5): cube((3.9,1.7+i*.42,-.5+i*.26),(2.2,.44,.26+i*.0),T)
    cube((3.9,5.2,.75),(2.2,3.6,.3),T); cube((-4.2,9,.55),(1.6,10,.3),T)
    w=mat('#bff4ea',.02,trans=1.,ior=1.33,bump=(1.7,.10,.12),detail=2); o=plane((0,12,.0),(14,44),w); o.visible_shadow=False
    if K<.5:   # somebody's there
        def ball(l,r):
            for i in range(6): pass
            m=[mat(c,.35,coat=.5) for c in('#f04a3c','#ffffff','#f8c93a','#2f7fd6','#ffffff','#39b36b')]; s=sph(l,r,None,seg=48,rot=(.5,.3,0)); s.data.materials.clear(); [s.data.materials.append(q) for q in m]
            for p in s.data.polygons: a=math.atan2(p.center.y,p.center.x); p.material_index=int((a+math.pi)/(2*math.pi)*6)%6
        ball((-1.2,3.6,.42),.52)
        for l,c,r in(((.75,4.9,.13),'#ff5aa0',(.06,0,.3)),((-.4,8.2,.13),'#ffb21f',(0,.05,0))): tor(l,.62,.21,mat(c,.3,coat=.6),r)
        a=mat('#ff8fb8',.35,coat=.6); tor((1.05,7.4,.18),.62,.24,a); tube([(1.05,6.8,.25),(1.05,6.45,.8),(1.05,6.75,1.35),(1.05,6.35,1.6),(1.05,6.05,1.4)],.13,a); sph((1.05,6.02,1.36),.17,a); cyl((1.05,5.86,1.30),.07,.2,mat('#222222'),(1.1,0,0),r2=.02)
        cube((3.9,5.2,1.02),(.9,1.9,.07),mat('#f04a3c'),bevel=.02); cube((3.9,6.0,1.3),(.9,.07,.7),mat('#f04a3c'),(-.5,0,0)); cube((3.7,4.5,1.08),(.5,.9,.05),mat('#ffffff'),bevel=.02)
        cyl((2.95,5.4,1.9),.04,2.2,mat('#ffffff')); cyl((2.95,5.4,2.95),1.5,.5,mat('#f8c93a'),v=12,r2=.02,smooth=False); sph((-.4,8.2,.72),.2,mat('#8a5a3c',.6)); sph((-.4,8.25,.8),.205,mat('#1a1210')); cyl((-.4,8.2,.35),.24,.5,mat('#2f7fd6'))
    cam((.35,-4.6,1.62),(-.05,12,1.35),27); im=render(72,'AgX',.55,bounces=7)
    im=sat(con(im,1.06),1.12)*np.array([.985,1.01,.965],np.float32); im=bloom(im,.82,.30,(10,40,100)); return grain(np.clip(im,0,1),.035)
def spaceage(K):
    new(); R_=9.; w=mat('#f1f0ec',.35,coat=.3); red=mat('#f59a0c' if K>.5 else '#d9d8d3',.5); gl_=mat('#ffffff',1,emit=2.0,ec='#fbfdff'); dk=mat('#1a1b1e',.3)
    world('#dfe6ee',e=.12); n=56; W2=2.5
    def arc(x0,x1,r0,r1,a0,a1,m,k=10):
        v=[];f=[]
        for i in range(k+1):
            a=a0+(a1-a0)*i/k
            for x,r in((x0,r0),(x1,r0),(x1,r1),(x0,r1)): v.append((x,-r*math.sin(a)*-1,R_-r*math.cos(a)))
        for i in range(k):
            b=i*4
            for j in range(4): f.append((b+j,b+(j+1)%4,b+4+(j+1)%4,b+4+j))
        f.append((0,1,2,3)); f.append((k*4+3,k*4+2,k*4+1,k*4)); return mesh(v,f,m)
    st=math.radians(11)
    for i in range(-3,17):
        a0,a1=i*st+.006,(i+1)*st-.006
        arc(-W2,W2,R_,R_+.2,a0,a1,w); arc(-1.15,1.15,R_-.005,R_+.01,a0+.03,a1-.03,mat('#e7e6e1',.22,coat=.5),8)
        arc(-W2,W2,R_-3.35,R_-3.15,a0,a1,w); arc(-.95,.95,R_-3.17,R_-3.14,a0+.03,a1-.03,gl_,6)
        for s in(-1,1):
            arc(s*W2-.1,s*W2+.1,R_-3.3,R_,a0,a1,w); arc(s*(W2-.14)-.05,s*(W2-.14)+.05,R_-2.95,R_-2.35,a0+.035,a1-.035,gl_,6)
            if i%2==0: arc(s*(W2-.15)-.05,s*(W2-.15)+.05,R_-2.0,R_-.9,a0+.05,a1-.05,dk if i%4==0 else w,6); 
            else: arc(s*(W2-.14)-.05,s*(W2-.14)+.05,R_-1.9,R_-.35,a0+.04,a1-.04,w,6)
    def chair(a,x,s):
        # one ribbon of foam, bent once
        p=[(-.62,.0),(-.52,.36),(-.10,.30),(.22,.20),(.40,.34),(.62,.86),(.78,1.04)]; q=[(-.40,.0),(-.36,.18),(-.06,.12),(.26,.02),(.52,.16),(.74,.62),(.90,.94)]
        pp=lambda P_:[(float(np.interp(u,np.linspace(0,1,len(P_)),[a[0] for a in P_])),float(np.interp(u,np.linspace(0,1,len(P_)),[a[1] for a in P_]))) for u in np.linspace(0,1,40)]; sm_=lambda P_:[(float(x),float(y)) for x,y in zip(cv2.GaussianBlur(np.float32([a[0] for a in P_])[None],(0,0),2.6,borderType=cv2.BORDER_REPLICATE)[0],cv2.GaussianBlur(np.float32([a[1] for a in P_])[None],(0,0),2.6,borderType=cv2.BORDER_REPLICATE)[0])]; out=sm_(pp(p))+sm_(pp(q))[::-1]; o=extrude([(u*s,v) for u,v in out],.78,red,bevel=.035)
        M1=Matrix.Translation((x,0,R_))@Matrix.Rotation(a,4,'X')@Matrix.Translation((0,0,-R_+.04))@Matrix.Rotation(math.radians(90),4,'X'); o.matrix_world=M1
    for a,x,s in((.16,-1.45,1),(.16,1.45,-1),(.42,-1.45,1),(.42,1.45,-1),(.70,-1.45,1),(.70,1.45,-1),(1.0,-1.45,1),(1.0,1.45,-1),(1.3,1.45,-1),(1.3,-1.45,1)): chair(a,x,s)
    for a in(.29,.56,.86):
        M1=Matrix.Translation((0,0,R_))@Matrix.Rotation(a,4,'X')
        for x in(-1.5,1.5):
            o=cyl((0,0,0),.36,.04,w,bevel=.015); o.matrix_world=M1@Matrix.Translation((x,0,-R_+.5)); o=cyl((0,0,0),.07,.48,w,r2=.05); o.matrix_world=M1@Matrix.Translation((x,0,-R_+.25)); o=cyl((0,0,0),.22,.04,w,bevel=.015); o.matrix_world=M1@Matrix.Translation((x,0,-R_+.03))
    # one person, standing where the floor has already started to climb
    a=.80; M1=Matrix.Translation((0,0,R_))@Matrix.Rotation(a,4,'X')@Matrix.Translation((.1,0,-R_)); sm=mat('#c9cdd2',.7)
    for (p0,p1,r) in(((-.09,0,.05),(-.08,0,.85),.085),((.09,0,.05),(.08,0,.85),.085),((0,0,.85),(0,0,1.35),.18),((-.24,0,1.36),(-.30,.02,.82),.055),((.24,0,1.36),(.30,.02,.82),.055)): o=tube([p0,tuple((p0[i]+p1[i])/2 for i in range(3)),p1],r,sm); o.matrix_world=M1
    o=sph((0,0,0),.125,mat('#6b4a38',.6),(1,1,1.2)); o.matrix_world=M1@Matrix.Translation((0,0,1.63))
    cam((0,-1.5,1.50),(0,3.4,1.72),21); im=render(64,'AgX',-.25,'AgX - Medium High Contrast',bounces=8); im=con(im,1.04,.6); im=bloom(im,.86,.22,(8,30)); return grain(np.clip(im,0,1),.022)
M=dict(vaporwave=vaporwave,liminal=liminal,spaceage=spaceage)
if __name__=='__main__': cli(M)
