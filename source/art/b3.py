import sys; sys.path.insert(0,'./art')
from kit import *
import bpy, bmesh
from mathutils import Vector, Matrix, Euler
def lc(c):  # srgb hex -> linear rgba
    v=hx(c); v=np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4); return (*map(float,v),1.)
def new():
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; return S
def mat(c=None,rough=.5,metal=0.,emit=0.,bump=None,tex=None,coat=0.,trans=0.,ior=1.45,sss=0.,alpha=1.,ec=None,detail=6,img=None,spec=None,**k):
    """bump=(scale,strength,dist) ; tex=(scale,c2,lo,hi[,stretch]) noise mix ; img=path"""
    m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; I=b.inputs; N=t.nodes.new; K=t.links.new
    if c is not None: I['Base Color'].default_value=lc(c)
    I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Alpha'].default_value=alpha
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(1,.4,.25); I['Subsurface Scale'].default_value=.08
    if spec is not None: I['Specular IOR Level'].default_value=spec
    if emit: I['Emission Strength'].default_value=emit; I['Emission Color'].default_value=lc(ec or c)
    tc=None
    def co():
        nonlocal tc
        if tc is None: tc=N('ShaderNodeTexCoord')
        return tc.outputs['Object']
    if tex:
        n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=tex[0]; n.inputs['Detail'].default_value=8; n.inputs['Roughness'].default_value=.62
        if len(tex)>4: mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=tex[4]; K(co(),mp.inputs['Vector']); K(mp.outputs['Vector'],n.inputs['Vector'])
        else: K(co(),n.inputs['Vector'])
        r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=tex[2]; r.color_ramp.elements[1].position=tex[3]; r.color_ramp.elements[0].color=lc(c); r.color_ramp.elements[1].color=lc(tex[1]); K(n.outputs['Fac'],r.inputs['Fac']); K(r.outputs['Color'],I['Base Color'])
    if img:
        i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load(img); K(i.outputs['Color'],I['Base Color'])
        if emit: K(i.outputs['Color'],I['Emission Color'])
    if bump:
        n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bump[0]; n.inputs['Detail'].default_value=detail; K(co(),n.inputs['Vector']); p=N('ShaderNodeBump'); p.inputs['Strength'].default_value=bump[1]; p.inputs['Distance'].default_value=bump[2]; K(n.outputs['Fac'],p.inputs['Height']); K(p.outputs['Normal'],I['Normal'])
    return m
def fin_(o,m,smooth=False,bevel=0.,sub=0,seg=3):
    if m is not None: o.data.materials.clear(); o.data.materials.append(m)
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    if smooth or bevel:
        for p in o.data.polygons: p.use_smooth=True
    return o
def cube(l,s,m=None,r=(0,0,0),bevel=0.,**k):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=r); o=bpy.context.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin_(o,m,bevel=bevel,**k)
def cyl(l,r,h,m=None,rot=(0,0,0),v=48,bevel=0.,r2=None,**k):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=l,rotation=rot,vertices=v)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r2,depth=h,location=l,rotation=rot,vertices=v)
    k.setdefault('smooth',v>12); o=fin_(bpy.context.object,m,bevel=bevel,**k)
    if k['smooth'] and not bevel: b=o.modifiers.new('e','EDGE_SPLIT'); b.split_angle=.6
    return o
def sph(l,r,m=None,sc=(1,1,1),seg=48,rot=(0,0,0),**k):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=l,segments=seg,ring_count=seg//2,rotation=rot); o=bpy.context.object; o.scale=sc; k.setdefault('smooth',True); return fin_(o,m,**k)
def ico(l,r,m=None,sub=2,sc=(1,1,1),rot=(0,0,0),**k): bpy.ops.mesh.primitive_ico_sphere_add(radius=r,location=l,subdivisions=sub,rotation=rot); o=bpy.context.object; o.scale=sc; return fin_(o,m,**k)
def tor(l,R_,r,m=None,rot=(0,0,0),**k): bpy.ops.mesh.primitive_torus_add(major_radius=R_,minor_radius=r,location=l,rotation=rot,major_segments=72,minor_segments=24); return fin_(bpy.context.object,m,smooth=True,**k)
def plane(l,s,m=None,rot=(0,0,0)): bpy.ops.mesh.primitive_plane_add(size=1,location=l,rotation=rot); o=bpy.context.object; o.scale=(*s,1) if hasattr(s,'__len__') else (s,s,1); return fin_(o,m)
def mesh(v,f,m=None,smooth=False,mats=None,idx=None):
    d=bpy.data.meshes.new('x'); d.from_pydata([tuple(map(float,q)) for q in v],[],[tuple(map(int,q)) for q in f]); o=bpy.data.objects.new('x',d); bpy.context.collection.objects.link(o)
    if mats:
        for q in mats: d.materials.append(q)
        d.polygons.foreach_set('material_index',np.array(idx,np.int32))
    elif m: d.materials.append(m)
    if smooth: d.polygons.foreach_set('use_smooth',[True]*len(d.polygons))
    d.update(); return o
def tube(p,r,m=None,cyc=False,res=12,bez=False):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.resolution_u=res; s=c.splines.new('NURBS' if not bez else 'POLY'); s.points.add(len(p)-1)
    for i,q in enumerate(p): s.points[i].co=(*q,1)
    if not bez: s.use_endpoint_u=not cyc; s.order_u=min(4,len(p))
    s.use_cyclic_u=cyc; c.use_fill_caps=True; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); 
    if m: c.materials.append(m)
    return o
def extrude(p,h,m=None,l=(0,0,0),rot=(0,0,0),bevel=0.,holes=()):
    """2D outline -> solid"""
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D'; c.extrude=h/2; c.bevel_depth=bevel; c.bevel_resolution=2; c.fill_mode='BOTH'
    for q in (p,*holes):
        s=c.splines.new('POLY'); s.points.add(len(q)-1); s.use_cyclic_u=True
        for i,(x,y) in enumerate(q): s.points[i].co=(x,y,0,1)
    o=bpy.data.objects.new('c',c); o.location=l; o.rotation_euler=rot; bpy.context.collection.objects.link(o)
    if m: c.materials.append(m)
    return o
def look(o,t,up='Y'): d=Vector(t)-o.location; o.rotation_euler=d.to_track_quat('-Z',up).to_euler()
def area(l,t,s,e,c='#ffffff',s2=None,vis=False):
    d=bpy.data.lights.new('l','AREA'); d.energy=e; d.color=lc(c)[:3]; d.size=s; 
    if s2: d.shape='RECTANGLE'; d.size_y=s2
    o=bpy.data.objects.new('l',d); o.location=l; bpy.context.collection.objects.link(o); look(o,t); o.visible_camera=vis; return o
def point(l,e,c='#ffffff',r=.05): d=bpy.data.lights.new('l','POINT'); d.energy=e; d.color=lc(c)[:3]; d.shadow_soft_size=r; o=bpy.data.objects.new('l',d); o.location=l; bpy.context.collection.objects.link(o); return o
def sun(frm,e,c='#ffffff',ang=.01): d=bpy.data.lights.new('l','SUN'); d.energy=e; d.color=lc(c)[:3]; d.angle=ang; o=bpy.data.objects.new('l',d); o.location=frm; bpy.context.collection.objects.link(o); look(o,(0,0,0)); return o
def cam(l,t,lens=50,ortho=None,fstop=None,focus=None,shift=(0,0)):
    d=bpy.data.cameras.new('c'); d.lens=lens; d.sensor_fit='VERTICAL'; d.sensor_height=30; d.shift_x,d.shift_y=shift; d.clip_end=1000
    if ortho: d.type='ORTHO'; d.ortho_scale=ortho; d.sensor_fit='AUTO'
    if fstop: d.dof.use_dof=True; d.dof.aperture_fstop=fstop; d.dof.focus_distance=focus or (Vector(t)-Vector(l)).length
    o=bpy.data.objects.new('c',d); o.location=l; bpy.context.collection.objects.link(o); look(o,t); bpy.context.scene.camera=o; return o
def world(*st,e=1.,hdri=None,rot=0):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; t=w.node_tree; b=t.nodes['Background']; b.inputs['Strength'].default_value=e
    if hdri: n=t.nodes.new('ShaderNodeTexEnvironment'); n.image=bpy.data.images.load(hdri); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,rot); tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Generated'],mp.inputs['Vector']); t.links.new(mp.outputs['Vector'],n.inputs['Vector']); t.links.new(n.outputs['Color'],b.inputs['Color']); return
    if len(st)==1: b.inputs['Color'].default_value=lc(st[0]); return
    tc=t.nodes.new('ShaderNodeTexCoord'); s=t.nodes.new('ShaderNodeSeparateXYZ'); r=t.nodes.new('ShaderNodeValToRGB'); m=t.nodes.new('ShaderNodeMapRange'); m.inputs['From Min'].default_value=-.15; m.inputs['From Max'].default_value=.75
    t.links.new(tc.outputs['Generated'],s.inputs[0]); t.links.new(s.outputs['Z'],m.inputs['Value']); t.links.new(m.outputs['Result'],r.inputs['Fac']); t.links.new(r.outputs['Color'],b.inputs['Color'])
    e_=r.color_ramp.elements
    for i,(p,c) in enumerate(st): q=e_[i] if i<2 else e_.new(p); q.position=p; q.color=lc(c)
def render(spp=64,view='AgX',exp=0.,look_=None,thr=.04,bounces=6,w=W,h=H,K=1):
    Q=os.environ.get('Q'); w0,h0=w,h; spp=min(spp,40); thr=max(thr,.07); bounces=min(bounces,5); f_=float(os.environ.get('F','1'))
    if Q: w,h,spp=w//3,h//3,12
    elif f_!=1: w,h=int(w*f_),int(h*f_)
    rw=f"{D}raw/{os.environ.get('CUR','x')}.png"
    if os.environ.get('R') and os.path.exists(rw): return cv2.resize(cv2.imread(rw,cv2.IMREAD_UNCHANGED)[...,::-1].astype(np.float32)/65535,(w0,h0),interpolation=cv2.INTER_CUBIC)
    S=bpy.context.scene; c=S.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=thr; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=bounces; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    S.render.resolution_x,S.render.resolution_y=w,h; S.render.resolution_percentage=100; S.view_settings.view_transform=view; S.view_settings.exposure=exp
    if look_: S.view_settings.look=look_
    f=f'/tmp/b3_{os.getpid()}.png'; i=S.render.image_settings; i.file_format='PNG'; i.color_depth='16'; i.color_mode='RGB'; S.render.filepath=f; bpy.ops.render.render(write_still=True)
    a=cv2.imread(f,cv2.IMREAD_UNCHANGED)[...,::-1].astype(np.float32)/65535; (os.remove(f) if Q else __import__('shutil').move(f,rw)); return cv2.resize(a,(w0,h0),interpolation=cv2.INTER_CUBIC) if (w,h)!=(w0,h0) else a
def text3(t,l,size,m,font='cinzel',depth=.02,rot=(0,0,0),al='CENTER',bevel=0.):
    c=bpy.data.curves.new('t','FONT'); c.body=t; fnt(font,20); p=FD+font+'.ttf'
    if not os.path.exists(p): q=sorted(x for x in os.listdir(FD) if x.startswith(font) and 'latin' in x); p=FD+([x for x in q if '-700-' in x] or [x for x in q if '-400-' in x] or q)[0]
    c.font=bpy.data.fonts.load(p); c.size=size; c.extrude=depth; c.bevel_depth=bevel; c.align_x=al; c.align_y='CENTER'; o=bpy.data.objects.new('t',c); o.location=l; o.rotation_euler=rot; bpy.context.collection.objects.link(o); c.materials.append(m); return o
def gear(l,r,n,h,m,spokes=5,tooth=.11,rot=0.,hub=.26,axis='y'):
    p=[]
    for i in range(n):
        for a,q in((-.30,1-tooth),(-.18,1),(.18,1),(.30,1-tooth)): t=(i+a)/n*2*math.pi; p.append((r*q*math.cos(t),r*q*math.sin(t)))
    H_=[]
    if spokes:
        ri,ro=r*(hub+.10),r*(1-tooth-.13)
        for k in range(spokes):
            a0,a1=(k+.13)/spokes*2*math.pi,(k+.87)/spokes*2*math.pi; g0=a0+.05; H_.append([(ro*math.cos(a0+(a1-a0)*j/10),ro*math.sin(a0+(a1-a0)*j/10)) for j in range(11)]+[(ri*math.cos(a1-(a1-a0)*j/10),ri*math.sin(a1-(a1-a0)*j/10)) for j in range(11)])
    o=extrude(p,h,m,l,(math.radians(90),rot,0),bevel=min(.018,h*.2),holes=H_); cyl(l,r*hub*.72,h*1.9,m,(math.radians(90),0,0),bevel=.015); cyl((l[0],l[1]-h*.5,l[2]),r*hub*.26,h*2.2,m,(math.radians(90),0,0),bevel=.01); return o
