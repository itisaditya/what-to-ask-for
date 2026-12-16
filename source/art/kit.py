import numpy as np, cv2, math, random, os, sys, time, re, ctypes, subprocess
import cairocffi as cairo
from PIL import Image, ImageFont, ImageDraw
cv2.setNumThreads(2)
W,H=900,1125
D='./'; OUT=D+'out/'; FD=D+'fonts/'
def hx(c):
    if isinstance(c,str):
        c=c.lstrip('#'); c=''.join(q*2 for q in c) if len(c)==3 else c; return np.array([int(c[i:i+2],16)/255 for i in (0,2,4)],np.float32)
    return np.array(c,np.float32)
def lin(a,b,t): return a+(b-a)*t
def sst(a,b,x): t=np.clip((x-a)/(b-a+1e-9),0,1); return t*t*(3-2*t)
def flat(c,w=W,h=H): return np.ones((h,w,3),np.float32)*hx(c)
def XY(w=W,h=H): y,x=np.mgrid[0:h,0:w].astype(np.float32); return x,y
def grad(stops,w=W,h=H,ang=90):
    x,y=XY(w,h); a=math.radians(ang); t=(x-w/2)*math.cos(a)+(y-h/2)*math.sin(a); t=(t-t.min())/(t.max()-t.min())
    P=[s[0] for s in stops]; C=np.array([hx(s[1]) for s in stops]); return np.stack([np.interp(t,P,C[:,i]) for i in range(3)],-1).astype(np.float32)
# ---------- GLSL ----------
PRE='''#version 330
uniform vec2 R; uniform float K; out vec4 o;
#define PI 3.14159265
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float h1(float n){return fract(sin(n*12.9898)*43758.5453);}
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*n2(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.1;a*=.5;}return s;}
float fbm3(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n3(p);p=p*2.03+vec3(3.1,1.7,5.3);a*=.5;}return s;}
float box2(vec2 p,vec2 b){vec2 d=abs(p)-b;return length(max(d,0.))+min(max(d.x,d.y),0.);}
float box(vec3 p,vec3 b){vec3 d=abs(p)-b;return length(max(d,0.))+min(max(d.x,max(d.y,d.z)),0.);}
float seg(vec2 p,vec2 a,vec2 b){vec2 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.));}
float caps(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.))-r;}
float cyl(vec3 p,float r,float h){vec2 d=vec2(length(p.xz)-r,abs(p.y)-h);return min(max(d.x,d.y),0.)+length(max(d,0.));}
float tor(vec3 p,float r,float t){return length(vec2(length(p.xz)-r,p.y))-t;}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
vec3 hsv(float h,float s,float v){vec3 q=abs(fract(h+vec3(0,2./3.,1./3.))*6.-3.);return v*mix(vec3(1),clamp(q-1.,0.,1.),s);}
vec3 hex(int c){return vec3((c>>16)&255,(c>>8)&255,c&255)/255.;}
float S(float a,float b,float x){return smoothstep(a,b,x);}
vec4 tx(sampler2D s,vec2 p){vec2 u=vec2(p.x/(R.x/R.y)*.5+.5,.5-p.y*.5);return texture(s,u);}
'''
MAIN='''
void main(){vec3 c=vec3(0);for(int i=0;i<AA;i++)for(int j=0;j<AA;j++){vec2 f=gl_FragCoord.xy-.5+(vec2(i,j)+.5)/float(AA);vec2 p=(f*2.-R)/R.y;c+=img(p);}o=vec4(c/float(AA*AA),1);}'''
_g=None
def gl(body,w=W,h=H,aa=2,tex={},K=1.,**u):
    global _g
    import moderngl
    if _g is None: _g=moderngl.create_standalone_context(backend='egl')
    src=PRE+''.join(f'uniform sampler2D {k};\n' for k in tex)+''.join((f'uniform float {k};\n' if not hasattr(v,'__len__') else f'uniform vec{len(v)} {k};\n') for k,v in u.items())+f'#define AA {aa}\n'+body+MAIN
    try: pr=_g.program(vertex_shader='#version 330\nin vec2 v;void main(){gl_Position=vec4(v,0,1);}',fragment_shader=src)
    except Exception as e:
        print(str(e)[:1500]); raise RuntimeError('glsl')
    for k,v in dict(R=(w,h),K=float(K),**u).items():
        if k in pr: pr[k].value=tuple(map(float,v)) if hasattr(v,'__len__') else float(v)
    T=[]
    for i,(k,a) in enumerate(tex.items()):
        a=np.ascontiguousarray(a,np.float32); 
        if a.ndim==2: a=np.repeat(a[...,None],4,2)
        if a.shape[2]==3: a=np.dstack([a,np.ones(a.shape[:2],np.float32)])
        a=np.ascontiguousarray(a.astype(np.float32)); t=_g.texture((a.shape[1],a.shape[0]),4,a.tobytes(),dtype='f4'); t.repeat_x=t.repeat_y=False; t.use(i)
        if k in pr: pr[k].value=i
        T.append(t)
    fb=_g.framebuffer([_g.texture((w,h),4,dtype='f4')]); fb.use()
    vb=_g.buffer(np.array([-1,-1,3,-1,-1,3],np.float32).tobytes()); va=_g.vertex_array(pr,[(vb,'2f','v')]); va.render(moderngl.TRIANGLES)
    a=np.frombuffer(fb.read(components=3,dtype='f4'),np.float32).reshape(h,w,3)[::-1].copy()
    for t in T: t.release()
    fb.release(); vb.release(); va.release(); pr.release()
    return np.nan_to_num(a)
# ---------- cairo ----------
def svgpath(c,d):
    t=re.findall(r'[MLHVCQSTZmlhvcqstz]|-?\d*\.?\d+(?:e-?\d+)?',d); i=0; x=y=sx=sy=0; cmd=''; px=py=0
    def n():
        nonlocal i; i+=1; return float(t[i-1])
    while i<len(t):
        if re.match('[A-Za-z]',t[i]): cmd=t[i]; i+=1
        r=cmd.islower(); C=cmd.upper(); ox,oy=(x,y) if r else (0,0)
        if C=='M': x,y=ox+n(),oy+n(); c.move_to(x,y); sx,sy=x,y; cmd='l' if r else 'L'
        elif C=='L': x,y=ox+n(),oy+n(); c.line_to(x,y)
        elif C=='H': x=ox+n(); c.line_to(x,y)
        elif C=='V': y=oy+n(); c.line_to(x,y)
        elif C=='C':
            a=[n() for _ in range(6)]; a=[v+(ox if k%2==0 else oy) for k,v in enumerate(a)]; c.curve_to(*a); px,py=a[2],a[3]; x,y=a[4],a[5]; continue
        elif C=='S':
            a=[n() for _ in range(4)]; a=[v+(ox if k%2==0 else oy) for k,v in enumerate(a)]; c.curve_to(2*x-px,2*y-py,*a); px,py=a[0],a[1]; x,y=a[2],a[3]; continue
        elif C=='Q':
            a=[n() for _ in range(4)]; a=[v+(ox if k%2==0 else oy) for k,v in enumerate(a)]; qx,qy=a[0],a[1]
            c.curve_to(x+2/3*(qx-x),y+2/3*(qy-y),a[2]+2/3*(qx-a[2]),a[3]+2/3*(qy-a[3]),a[2],a[3]); px,py=qx,qy; x,y=a[2],a[3]; continue
        elif C=='T':
            a=[ox+n(),oy+n()]; qx,qy=2*x-px,2*y-py
            c.curve_to(x+2/3*(qx-x),y+2/3*(qy-y),a[0]+2/3*(qx-a[0]),a[1]+2/3*(qy-a[1]),a[0],a[1]); px,py=qx,qy; x,y=a; continue
        elif C=='Z': c.close_path(); x,y=sx,sy
        px,py=x,y
class Cv:
    def __init__(s,w=W,h=H,bg=None):
        s.w,s.h=w,h; s.s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); s.c=cairo.Context(s.s); s.c.set_line_cap(cairo.LINE_CAP_ROUND); s.c.set_line_join(cairo.LINE_JOIN_ROUND)
        if bg is not None: s.src(bg); s.c.paint()
    def src(s,c,a=1.):
        if isinstance(c,cairo.Pattern): s.c.set_source(c)
        else: r,g,b=hx(c); s.c.set_source_rgba(float(r),float(g),float(b),a)
    def _do(s,f,k,w,a,cl=False):
        if f is not None:
            s.src(f,a); (s.c.fill_preserve if k is not None else s.c.fill)()
        if k is not None: s.src(k,a); s.c.set_line_width(w); s.c.stroke()
        if f is None and k is None and cl: s.c.clip()
        s.c.new_path()
    def P(s,d,f=None,k=None,w=2,a=1.,clip=False): svgpath(s.c,d); s._do(f,k,w,a,clip)
    def poly(s,p,f=None,k=None,w=2,a=1.,close=True,clip=False):
        for i,(x,y) in enumerate(p): (s.c.move_to if i==0 else s.c.line_to)(float(x),float(y))
        if close: s.c.close_path()
        s._do(f,k,w,a,clip)
    def curve(s,p,f=None,k=None,w=2,a=1.,close=False,clip=False,ten=.5):
        n=len(p); g=(lambda i:p[i%n]) if close else (lambda i:p[max(0,min(n-1,i))]); s.c.move_to(*map(float,p[0]))
        for i in range(n if close else n-1):
            a0,a1,a2,a3=g(i-1),g(i),g(i+1),g(i+2); t=ten/3*2
            s.c.curve_to(float(a1[0]+(a2[0]-a0[0])*t/2),float(a1[1]+(a2[1]-a0[1])*t/2),float(a2[0]-(a3[0]-a1[0])*t/2),float(a2[1]-(a3[1]-a1[1])*t/2),float(a2[0]),float(a2[1]))
        if close: s.c.close_path()
        s._do(f,k,w,a,clip)
    def O(s,x,y,r,f=None,k=None,w=2,a=1.,ry=None,rot=0,a0=0,a1=6.2832,clip=False):
        c=s.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(1,(ry or r)/r); c.new_sub_path(); c.arc(0,0,r,a0,a1); c.restore(); s._do(f,k,w,a,clip)
    def B(s,x,y,w,h,f=None,k=None,lw=2,a=1.,r=0,clip=False):
        c=s.c
        if r:
            c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,math.pi*1.5); c.close_path()
        else: c.rectangle(x,y,w,h)
        s._do(f,k,lw,a,clip)
    def L(s,x0,y0,x1,y1,k,w=2,a=1.): s.c.move_to(x0,y0); s.c.line_to(x1,y1); s._do(None,k,w,a)
    def lg(s,x0,y0,x1,y1,*st):
        g=cairo.LinearGradient(x0,y0,x1,y1)
        for t in st: r,gg,b=hx(t[1]); g.add_color_stop_rgba(t[0],float(r),float(gg),float(b),t[2] if len(t)>2 else 1.)
        return g
    def rg(s,x,y,r,*st,x1=None,y1=None,r0=0):
        g=cairo.RadialGradient(x if x1 is None else x1,y if y1 is None else y1,r0,x,y,r)
        for t in st: rr,gg,b=hx(t[1]); g.add_color_stop_rgba(t[0],float(rr),float(gg),float(b),t[2] if len(t)>2 else 1.)
        return g
    def push(s,x=0,y=0,rot=0,sc=1,sy=None): s.c.save(); s.c.translate(x,y); s.c.rotate(rot); s.c.scale(sc,sc if sy is None else sy)
    def pop(s): s.c.restore()
    def text(s,t,x,y,font,size,f,a=1.,track=0,anchor='l',rot=0,wt=0):
        m=txt(t,font,size,track); ink(s,m,x,y,f,a,anchor,rot,wt)
    def arr(s):
        s.s.flush(); b=np.frombuffer(s.s.get_data(),np.uint8).reshape(s.h,s.s.get_stride()//4,4)[:,:s.w].astype(np.float32)/255
        return b[...,2::-1].copy(),b[...,3].copy()     # premultiplied rgb, alpha
    def rgb(s): return s.arr()[0]
def ink(s,m,x,y,f,a=1.,anchor='l',rot=0,wt=0):
    h,w=m.shape; dx={'l':0,'m':-w/2,'r':-w}[anchor]; u=(np.clip(m,0,1)*255).astype(np.uint8); st=cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_A8,w)
    b=np.zeros((h,st),np.uint8); b[:,:w]=u; sf=cairo.ImageSurface.create_for_data(bytearray(b.tobytes()),cairo.FORMAT_A8,w,h,st)
    s.c.save(); s.c.translate(x,y); s.c.rotate(rot); s.src(f,a); s.c.mask_surface(sf,dx,-h/2); s.c.restore()
_f={}
def fnt(name,size):
    k=(name,size)
    if k not in _f:
        p=FD+name+('' if name.endswith('.ttf') else '.ttf')
        if not os.path.exists(p):
            c=sorted(q for q in os.listdir(FD) if q.startswith(name) and not 'italic' in q); c=[q for q in c if q.startswith(name+'-latin-400')] or [q for q in c if 'latin' in q] or c; p=FD+c[0]
        _f[k]=ImageFont.truetype(p,size,layout_engine=ImageFont.Layout.RAQM)
    return _f[k]
def txt(t,font,size,track=0,pad=None):
    """tight mask (float 0..1) of a text line"""
    F=fnt(font,int(size)); 
    if track:
        ws=[F.getlength(c) for c in t]; w=int(sum(ws)+track*(len(t)-1))+int(size); im=Image.new('L',(w+int(size),int(size*2.4)),0); d=ImageDraw.Draw(im); x=size*.5
        for c,q in zip(t,ws): d.text((x,size*.6),c,font=F,fill=255); x+=q+track
    else: im=Image.new('L',(int(F.getlength(t)+size*1.2),int(size*2.4)),0); ImageDraw.Draw(im).text((size*.5,size*.6),t,font=F,fill=255)
    a=np.asarray(im,np.float32)/255; ys=np.where(a.max(1)>0)[0]; xs=np.where(a.max(0)>0)[0]
    if len(ys)==0: return np.zeros((4,4),np.float32)
    return a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
def place(m,x,y,w=W,h=H,anchor='m'):
    """put mask on an empty canvas, x,y = centre ('m') or left-middle ('l')"""
    o=np.zeros((h,w),np.float32); mh,mw=m.shape; x0=int(round(x-(mw/2 if anchor=='m' else mw if anchor=='r' else 0))); y0=int(round(y-mh/2))
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(w,x0+mw),min(h,y0+mh)
    if X1>X0 and Y1>Y0: o[Y0:Y1,X0:X1]=m[Y0-y0:Y1-y0,X0-x0:X1-x0]
    return o
# ---------- comp ----------
def over(b,l,a=1.):
    if isinstance(l,Cv): l=l.arr()
    c,m=l; return b*(1-m[...,None]*a)+c*a
def mulc(b,l,a=1.):
    if isinstance(l,Cv): l=l.arr()
    c,m=l; q=1-m[...,None]*a+c*a; return b*q
def addc(b,l,a=1.):
    if isinstance(l,Cv): l=l.arr()
    return b+l[0]*a
def tint(b,m,c,a=1.): m=np.clip(m,0,1)[...,None]*a; return b*(1-m)+hx(c)*m
def blur(a,s):
    if s<=0: return a
    if s>14:
        f=max(2,int(s/5)); h,w=a.shape[:2]; q=cv2.resize(a,(max(2,w//f),max(2,h//f)),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(q,(0,0),s/f,borderType=cv2.BORDER_REPLICATE),(w,h),interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(a,(0,0),s,borderType=cv2.BORDER_REPLICATE)
def noise(sc=8,oc=5,seed=1,w=W,h=H,ax=1.,ay=1.):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1;t=0
    for i in range(oc):
        nx,ny=max(2,int(sc*ax*2**i*w/H)+3),max(2,int(sc*ay*2**i*h/H)+3)
        if nx>w*1.5 or ny>h*1.5: break
        o+=a*cv2.resize(r.random((ny,nx),np.float32),(w,h),interpolation=cv2.INTER_CUBIC); t+=a; a*=.5
    return o/t
def bloom(im,thr=.75,amt=.5,sig=(5,16,45,110),wts=None):
    b=np.maximum(im-thr,0); o=im.copy()
    for i,s in enumerate(sig): o+=blur(b,s)*amt*(wts[i] if wts else 1/len(sig))*1.6
    return o
def grain(im,a=.03,s=.7,seed=3,mono=True):
    r=np.random.default_rng(seed); g=r.standard_normal(im.shape[:2]+((1,) if mono else (3,))).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),s); g=g if g.ndim==3 else g[...,None]; g/=g.std()+1e-6
    l=im.mean(2,keepdims=True); return im+g*a*.58*(.5+1.1*np.clip(1-np.abs(l*2-1),0,1))
def vig(im,a=.4,p=2.4,cx=.5,cy=.5):
    h,w=im.shape[:2]; x,y=XY(w,h); r=np.sqrt(((x/w-cx)*1.25)**2+((y/h-cy)*1.25)**2)*1.2; return im*(1-a*np.clip(r,0,2)**p)[...,None]
def ca(im,px=1.5):
    h,w=im.shape[:2]; o=im.copy()
    for c,s in((0,1+px*2/w),(2,1-px*2/w)): M=np.float32([[s,0,(1-s)*w/2],[0,s,(1-s)*h/2]]); o[...,c]=cv2.warpAffine(im[...,c],M,(w,h),borderMode=cv2.BORDER_REPLICATE)
    return o
def warp(im,dx,dy,b=cv2.BORDER_REFLECT): x,y=XY(im.shape[1],im.shape[0]); return cv2.remap(im,(x+dx).astype(np.float32),(y+dy).astype(np.float32),cv2.INTER_LINEAR,borderMode=b)
def persp(im,dst,w=W,h=H,src=None,b=0):
    ih,iw=im.shape[:2]; s=np.float32(src if src is not None else [[0,0],[iw,0],[iw,ih],[0,ih]]); return cv2.warpPerspective(im,cv2.getPerspectiveTransform(s,np.float32(dst)),(w,h),flags=cv2.INTER_AREA if iw>w else cv2.INTER_LINEAR,borderValue=b)
def aces(x): x=np.maximum(x,0); return np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)
def sat(im,s): l=(im@np.array([.3,.59,.11],np.float32))[...,None]; return l+(im-l)*s
def lum(im): return im@np.array([.3,.59,.11],np.float32)
def con(im,c,m=.5): return (im-m)*c+m
def halftone(g,cell=8,ang=45,gain=1.,soft=1.2):
    """g: 0 white..1 ink -> dot coverage mask"""
    h,w=g.shape; x,y=XY(w,h); a=math.radians(ang); c,s=math.cos(a),math.sin(a); u=(x*c+y*s)/cell; v=(-x*s+y*c)/cell; cu,cv_=np.floor(u)+.5,np.floor(v)+.5
    sx=(cu*c-cv_*s)*cell; sy=(cu*s+cv_*c)*cell; q=cv2.remap(blur(g,cell*.35),np.clip(sx,0,w-1),np.clip(sy,0,h-1),cv2.INTER_LINEAR)
    r=np.sqrt(np.clip(q*gain,0,1)/math.pi)*cell*1.18; d=np.hypot(u-cu,v-cv_)*cell; return np.clip((r-d)/soft+.5,0,1)
def paper(im,a=.06,seed=5,sc=180): n=noise(sc,3,seed,im.shape[1],im.shape[0]); n2=noise(9,4,seed+1,im.shape[1],im.shape[0]); return im*(1+((n-.5)*a*2+(n2-.5)*a)[...,None])
def light(hm,az=225,el=45,k=1.):
    gx=cv2.Sobel(hm,cv2.CV_32F,1,0,ksize=3)*k; gy=cv2.Sobel(hm,cv2.CV_32F,0,1,ksize=3)*k; n=1/np.sqrt(gx*gx+gy*gy+1); a,e=math.radians(az),math.radians(el)
    return (-gx*math.cos(a)*math.cos(e)-gy*math.sin(a)*math.cos(e)+math.sin(e))*n
# ---------- brush engine ----------
CS=r'''
#include <math.h>
#include <stdlib.h>
static unsigned s=1; static float rf(){s=s*1664525u+1013904223u;return (s>>8)/16777216.f;}
// src,ang: w*h ; cv: canvas rgb ; hm: height ; strokes of length L width B (px), n strokes
void strokes(int w,int h,const float*src,const float*ang,const float*msk,float*cv,float*hm,int n,float L,float B,float jit,float jc,float op,float bend,unsigned seed,float thr){
  s=seed; int nb=64; float br[64];
  for(int i=0;i<n;i++){ float x=rf()*w,y=rf()*h; int ix=x,iy=y; int q=iy*w+ix; if(msk&&rf()>msk[q])continue;
    float r=src[q*3],g=src[q*3+1],b=src[q*3+2]; float e=fabsf(cv[q*3]-r)+fabsf(cv[q*3+1]-g)+fabsf(cv[q*3+2]-b); if(e<thr)continue;
    float v=(rf()-.5f)*jc; r+=v+(rf()-.5f)*jc*.6f; g+=v+(rf()-.5f)*jc*.6f; b+=v+(rf()-.5f)*jc*.6f;
    for(int k=0;k<nb;k++)br[k]=.55f+.45f*rf(); for(int k=1;k<nb;k++)br[k]=br[k]*.6f+br[k-1]*.4f;
    float l=L*(.6f+.8f*rf()),bw=B*(.7f+.6f*rf()),a=ang[q]+(rf()-.5f)*jit; float cx=x-cosf(a)*l*.5f,cy=y-sinf(a)*l*.5f; int steps=(int)(l/ .7f)+1; float hh=.35f+.65f*rf();
    float lx=-1e9,ly=0;
    for(int t=0;t<steps;t++){ float u=t/(float)steps; int jx=cx,jy=cy; if(jx>=0&&jy>=0&&jx<w&&jy<h&&bend>0){float ta=ang[jy*w+jx];float da=atan2f(sinf(ta-a),cosf(ta-a)); if(da>1.5708f)da-=3.14159f; if(da<-1.5708f)da+=3.14159f; a+=da*bend;}
      cx+=cosf(a)*.7f; cy+=sinf(a)*.7f; float nx=-sinf(a),ny=cosf(a); float tw=bw*.5f*(u<.12f?.55f+u*3.75f:(u>.8f?1.f-(u-.8f)*2.2f:1.f)); float dry=u>.6f?(u-.6f)*1.6f:0;
      for(float d=-tw;d<=tw;d+=.6f){ int px=(int)(cx+nx*d+.5f),py=(int)(cy+ny*d+.5f); if(px<0||py<0||px>=w||py>=h)continue; int k=(int)((d/tw*.5f+.5f)*(nb-1)); float al=br[k]-dry; if(al<=0)continue; al=al*1.3f; if(al>1)al=1; al*=op; float ed=1.f-fabsf(d)/tw; if(ed<.15f)al*=ed/.15f;
        int z=py*w+px; float sh=.90f+.2f*br[k]; cv[z*3]+=(r*sh-cv[z*3])*al; cv[z*3+1]+=(g*sh-cv[z*3+1])*al; cv[z*3+2]+=(b*sh-cv[z*3+2])*al; hm[z]+=((hh*br[k]+(ed<.25f?.25f:0))-hm[z])*al*.8f; } } } }
'''
_c=None
def _lib():
    global _c
    if _c is None:
        so=D+'art/brush.so'
        if not os.path.exists(so): open(D+'art/brush.c','w').write(CS); subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC',D+'art/brush.c','-o',so,'-lm'])
        _c=ctypes.CDLL(so)
    return _c
def flow(im,s=6): # direction along edges
    g=blur(lum(im).astype(np.float32),2); gx=cv2.Sobel(g,cv2.CV_32F,1,0); gy=cv2.Sobel(g,cv2.CV_32F,0,1); a,b,c=blur(gx*gx,s),blur(gx*gy,s),blur(gy*gy,s); return (.5*np.arctan2(2*b,a-c)+math.pi/2).astype(np.float32)
def paint(src,layers,ang=None,under=None,imp=.35,seed=1,msk=None,az=225):
    """layers: (n,length,width,angle jitter,colour jitter,opacity,bend,blur,thr)"""
    h,w=src.shape[:2]; cv=np.ascontiguousarray((under if under is not None else blur(src,20)).astype(np.float32)).copy(); hm=np.zeros((h,w),np.float32); fp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))
    if ang is None: ang=flow(src,8)
    ang=np.ascontiguousarray(ang,np.float32); m=np.ascontiguousarray(msk,np.float32) if msk is not None else None
    for i,(n,L,B,ja,jc,op,bd,bl,th) in enumerate(layers):
        s=np.ascontiguousarray(blur(src,bl).astype(np.float32)); _lib().strokes(w,h,fp(s),fp(ang),fp(m) if m is not None else None,fp(cv),fp(hm),int(n),ctypes.c_float(L),ctypes.c_float(B),ctypes.c_float(ja),ctypes.c_float(jc),ctypes.c_float(op),ctypes.c_float(bd),ctypes.c_uint(seed*977+i*131+7),ctypes.c_float(th))
    if imp: l=light(cv2.GaussianBlur(hm,(0,0),.7),az,50,1.1); cv=cv*(1+(l-math.sin(math.radians(50)))[...,None]*imp)
    return cv
# ---------- io ----------
def save(n,im,k='a'):
    im=np.clip(np.nan_to_num(im),0,1); r=np.random.default_rng(1).random(im.shape,np.float32)-.5
    cv2.imwrite(f'{OUT if not os.environ.get("Q") else "/tmp/q_"}{n}_{k}.png',np.clip(im*255+r,0,255).astype(np.uint8)[...,::-1])
def load(n,k='a'): return cv2.imread(f'{OUT}{n}_{k}.png')[...,::-1].astype(np.float32)/255
def sheet(names,cols=4,w=450,f='/tmp/sheet.jpg',kill=True):
    T=[]
    for n in names:
        a=cv2.imread(f'{OUT}{n}_a.png')
        if a is None: a=np.zeros((H,W,3),np.uint8)
        a=cv2.resize(a,(w,int(w*1.25)),interpolation=cv2.INTER_AREA)
        if kill:
            b=cv2.imread(f'{OUT}{n}_b.png'); q=w//3
            if b is not None: b=cv2.resize(b,(q,int(q*1.25)),interpolation=cv2.INTER_AREA); a[-b.shape[0]:,-q:]=b; a[-b.shape[0]-2:-b.shape[0],-q-2:]=255; a[-b.shape[0]-2:,-q-2:-q]=255
        cv2.putText(a,n,(8,20),0,.55,(0,0,0),3,cv2.LINE_AA); cv2.putText(a,n,(8,20),0,.55,(255,255,255),1,cv2.LINE_AA); T.append(a)
    while len(T)%cols: T.append(np.zeros_like(T[0]))
    cv2.imwrite(f,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]),[1,88])
def run(mod,only=None):
    """names like  liminal  or  liminal:b """
    for n,f in mod.items():
        ks='ab'
        if only:
            m=[o for o in only if o.split(':')[0]==n]
            if not m: continue
            ks=m[0].split(':')[1] if ':' in m[0] else 'ab'
        for k in ks:
            t=time.time(); os.environ['CUR']=f'{n}_{k}'
            try: save(n,f(1. if k=='a' else 0.),k)
            except Exception as e: import traceback; print('ERR',n,k); traceback.print_exc(limit=4); break
            print(f'{n}_{k} {time.time()-t:.1f}s',flush=True)
def cli(mod): run(mod,sys.argv[1:] or None)
