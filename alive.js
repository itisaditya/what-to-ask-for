// Every picture is alive. Rub it and its one key thing wears off in the picture's own material, then heals.
// edge: how it wears off.  0 light 1 halftone 2 pixels 3 dry brush 4 scan lines 5 smoke 6 torn paper 7 wet ink 8 scratches 9 clean cut
// life: what it does alone. L lamps flicker  B drawn again frame by frame  T bad tape  P loose print  S light slides over it  F air and light  W water  G old film  K pixels step  C breathes slowly and lets a hand pass  R lamps and falling rain
const HOW={neonsign:'0L',neonnoir:'0R',cyberpunk:'4R',synthwave:'0L',vaporwave:'2T',blacklight:'7B',noir:'8G',acid:'7W',wasteland:'5F',overgrown:'3F',dieselpunk:'5G',grimdark:'5L',cosmic:'5W',biomech:'5F',concrete:'5G',gothic:'5F',
atomic:'1P',steampunk:'0S',cassette:'4T',solarpunk:'3F',spaceage:'9S',hud:'4L',y2k:'9S',indofuture:'0L',surreal:'5F',psychedelic:'7W',liminal:'5L',dreamcore:'4T',opart:'9W',glitch:'4T',analog:'4T',impossible:'9F',
symmetry:'9F',onepoint:'5G',tealorange:'0L',bleach:'8R',giallo:'0L',golden:'0F',amber:'0L',chiaro:'0L',nouveau:'3S',artdeco:'9S',constructivism:'6B',bauhaus:'9P',destijl:'9P',swiss:'9P',midcentury:'1P',travel:'1P',
popart:'1P',punk:'8B',memphis:'6B',grunge:'3G',collage:'6B',riso:'1P',maximal:'3B',minimal:'5C',ukiyoe:'3P',inkwash:'7F',watercolour:'7B',impression:'3B',expression:'3B',cubism:'6B',linocut:'8B',engraving:'8B',stained:'0S',
madhubani:'3B',warli:'3B',gond:'1B',miniature:'3S',ajrakh:'1P',trucks:'3B',filmposter:'3B',matchbox:'1P',kolam:'1B',pixel:'2K',voxel:'2K',lowpoly:'9F',isometric:'9F',cel:'9B',clay:'5B',papercraft:'6F',dither:'2K',
skeuo:'9S',aero:'9S',flat:'9C',neumorph:'0C',glass:'0S',neobrutalism:'9C',brutalist:'2C',bento:'9C',darktool:'9L',win95:'2C',terminal:'4L',editorial:'9C'};
const VS='attribute vec2 p;varying vec2 u;void main(){u=p*.5+.5;u.y=1.-u.y;gl_Position=vec4(p,0.,1.);}';
const FS=`precision highp float;varying vec2 u;uniform sampler2D a,b,m;uniform float t,ed,li,full,on,z;uniform vec2 tilt,sc;uniform vec3 paper;
float h1(float n){return fract(sin(n*91.345)*47453.5453);}
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1.,0.)),f.x),mix(h2(i+vec2(0.,1.)),h2(i+vec2(1.,1.)),f.x),f.y);}
float fbm(vec2 p){return vn(p)*.5+vn(p*2.1+7.)*.28+vn(p*4.3+3.)*.22;}
bool is(float x,float y){return abs(x-y)<.5;}
void main(){
 vec2 q=(u-.5)*sc/z+.5+tilt*(u-.5)*.012,v=q;float s;vec3 gh=vec3(0.);
 if(on>.5){
  if(is(li,1.)){s=floor(t*7.);v+=(vec2(vn(q*13.+s*3.7),vn(q*13.+s*5.1+40.))-.5)*.0058;}
  if(is(li,2.)){s=floor(t*24.);float r=floor(q.y*190.);float k=fract(t*.13);float band=smoothstep(.055,.0,abs(q.y-k*1.3+.15));
    v.x+=(h2(vec2(r,s))-.5)*(.0024+band*.055)+sin(q.y*9.+t*2.)*.0010;if(h1(floor(t*3.))>.82)v.x+=(step(.5,vn(vec2(q.y*7.,floor(t*12.))))-.5)*.022;gh=vec3(.0035+band*.02,0.,0.);}
  if(is(li,3.)){s=floor(t*4.);v+=(vec2(h1(s),h1(s+9.))-.5)*.0022;gh=vec3((h1(s+3.)-.5)*.0065,(h1(s+6.)-.5)*.0065,1.);}
  if(is(li,5.)){v=(v-.5)*(1.-.014*sin(t*.35))+.5;v+=vec2(vn(q*3.+t*.22),vn(q*3.+9.-t*.19))*.007-.0035;}
  if(is(li,6.)){v+=vec2(sin(q.y*11.+t*1.1)+sin(q.y*23.-t*1.7)*.4,cos(q.x*9.+t*.9))*.0052;}
  if(is(li,9.)){v=(v-.5)*(1.-.022*(.5-.5*cos(t*.55)))+.5;}
  if(is(li,7.)){s=floor(t*12.);v+=(vec2(h1(s),h1(s+5.))-.5)*.0034;}
 }
 v=clamp(v,.002,.998);
 vec3 A,C;
 if(gh.z>.5){A=vec3(texture2D(a,v+gh.xy).r,texture2D(a,v).g,texture2D(a,v-gh.yx).b);C=texture2D(b,v).rgb;}
 else if(gh.x>0.){A=vec3(texture2D(a,v+gh.xy).r,texture2D(a,v).g,texture2D(a,v-gh.xy).b);C=vec3(texture2D(b,v+gh.xy).r,texture2D(b,v).g,texture2D(b,v-gh.xy).b);}
 else{A=texture2D(a,v).rgb;C=texture2D(b,v).rgb;}
 // how much is worn off here, and with which grain
 vec2 g=q*vec2(1.,1.25);float k=max(texture2D(m,q).r,full),n,w,e=0.;
 if(is(ed,0.)){k=k*k*(3.-2.*k);}
 else if(is(ed,1.)){vec2 r=mat2(.7071,-.7071,.7071,.7071)*g*46.;n=length(fract(r)-.5)/.72;k=smoothstep(n-.07,n+.07,k*1.2-.07);}
 else if(is(ed,2.)){vec2 c=floor(q*vec2(44.,55.));float kk=max(texture2D(m,(c+.5)/vec2(44.,55.)).r,full);n=.08+.84*h2(c);k=step(n,kk);}
 else if(is(ed,3.)){n=vn(vec2(g.x*5.+g.y*1.5,g.y*120.-g.x*26.))*.62+vn(g*26.)*.38;k=smoothstep(n-.10,n+.10,k*1.3-.14);}
 else if(is(ed,4.)){n=h1(floor(q.y*150.))*.72+.1*vn(q*9.);k=smoothstep(n-.02,n+.02,k*1.05-.02);}
 else if(is(ed,5.)){n=fbm(g*5.+vec2(t*.10,-t*.16));k=smoothstep(n-.24,n+.24,k*1.5-.25);}
 else if(is(ed,6.)){n=.42+(vn(g*9.)-.5)*.30+(vn(g*38.)-.5)*.15;e=smoothstep(n-.13,n-.12,k)*(1.-smoothstep(n,n+.01,k));w=smoothstep(n-.30,n-.13,k);A*=1.-.30*w*(1.-step(.99,full));k=smoothstep(n,n+.01,k);}
 else if(is(ed,7.)){n=.40+(fbm(g*6.)-.5)*.70;w=smoothstep(n-.10,n,k)*(1.-smoothstep(n,n+.16,k));k=smoothstep(n-.015,n+.03,k);A*=1.-.28*w;C*=1.-.26*w;}
 else if(is(ed,8.)){n=vn(vec2((g.x+g.y*.45)*105.,g.y*7.))*.75+vn(g*60.)*.25;k=smoothstep(n-.05,n+.05,k*1.2-.1);}
 else{k=smoothstep(.40,.405,k);}
 vec3 c=mix(A,C,k);c=mix(c,paper*(.93+.07*vn(g*160.)),e);
 float L=dot(c,vec3(.3,.59,.11)),M=max(c.r,max(c.g,c.b)),Z=M-min(c.r,min(c.g,c.b));
 if(on>.5){
  if(is(li,0.)||is(li,10.)){float lamp=smoothstep(.42,.9,M)*smoothstep(.12,.5,Z+.25*step(.8,L));float zone=vn(q*2.6+floor(t*.42)*3.1);float st=step(.55,h1(floor(t*21.)))*step(h1(floor(t*.84)),.5);float f=1.+.05*sin(t*47.)*.6+.10*sin(t*1.9)-.62*st*smoothstep(.52,.72,zone);c*=mix(1.,f,lamp);c+=c*lamp*.10*(.5+.5*sin(t*1.3));}
  if(is(li,10.)){float R=0.;for(int i=0;i<3;i++){float f=float(i),N=70.+f*46.,x=q.x*N+q.y*(5.+f*2.),o=floor(x),sp=1.9-f*.35,y=q.y*(1.5+f*.6)-t*sp+h1(o+f*17.)*7.,e2=fract(y),l=step(.50,h1(o*1.7+floor(y)+f*5.));float w2=1.-abs(fract(x)-.5)*2.;R+=l*smoothstep(.62,.97,e2)*step(e2,.985)*w2*w2*(.42-f*.10);}c+=R*(.07+c*1.15);c+=(h2(q*431.+floor(t*12.))-.5)*.03;}
  if(is(li,4.)){float d=q.x+q.y*.55-fract(t*.17)*2.7+.55;c+=(exp(-d*d*70.)+.45*exp(-(d+.16)*(d+.16)*420.))*smoothstep(.22,.9,L+Z*.5)*(.16+.42*c);}
  if(is(li,5.)){c*=1.+.22*(fbm(q*2.2+vec2(t*.10,t*.05))-.5);}
  if(is(li,7.)){s=floor(t*12.);c*=.965+.07*h1(s+2.);c+=(h2(q*431.+s)-.5)*.075;float sx=h1(floor(t*2.))*1.2;c+=step(abs(q.x-sx-.002*sin(q.y*20.)),.0011)*step(.45,h1(s+8.))*.22;}
  if(is(li,8.)){vec2 cc=floor(q*vec2(90.,112.));c*=1.+.5*smoothstep(.45,.8,M)*step(.965,h2(cc+floor(t*3.)));c*=1.+.03*sin(floor(t*4.));}
  if(is(li,2.)){c*=.97+.05*sin(q.y*700.+t*9.);}
 }
 gl_FragColor=vec4(c,1.);}`;
const LIFE='LBTPSFWGKCR';
const IMG=new Map();
function pict(src){let p=IMG.get(src);if(!p){p=new Promise((r,x)=>{const i=new Image();i.onload=()=>(i.decode?i.decode().catch(()=>0):Promise.resolve()).then(()=>r(i));i.onerror=()=>{IMG.delete(src);x()};i.src=src});IMG.set(src,p);if(IMG.size>14)IMG.delete(IMG.keys().next().value)}return p}
class Alive{
 constructor(cv,opt={}){this.cv=cv;this.opt=opt;this.mask=document.createElement('canvas');this.mask.width=144;this.mask.height=180;this.mg=this.mask.getContext('2d');this.pt=null;this.full=0;this.want=0;this.id='';this.tilt=[0,0];this.seen=0;this.ready=false;this.gain=0;this.t0=performance.now()-Math.random()*9e3;
  const g=this.gl=cv.getContext('webgl',{antialias:false,alpha:false,powerPreference:'low-power'});if(!g){this.dead=1;return}this.boot();cv.addEventListener('webglcontextlost',e=>{e.preventDefault();this.ready=false});cv.addEventListener('webglcontextrestored',()=>{this.boot();const i=this.id;this.id='';this.show(i)})}
 boot(){const g=this.gl,sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS)&&!g.isContextLost()){this.dead=1;console.log('shader',g.getShaderInfoLog(o))}return o},p=g.createProgram();g.attachShader(p,sh(g.VERTEX_SHADER,VS));g.attachShader(p,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(p);g.useProgram(p);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(p,0,'p');g.vertexAttribPointer(g.getAttribLocation(p,'p'),2,g.FLOAT,false,0,0);
  this.U={};for(const n of['a','b','m','t','ed','li','full','on','z','tilt','sc','paper'])this.U[n]=g.getUniformLocation(p,n);this.tx=[0,1,2].map(i=>{const x=g.createTexture();g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,x);for(const[k,v]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,k,v);return x});g.uniform1i(this.U.a,0);g.uniform1i(this.U.b,1);g.uniform1i(this.U.m,2)}
 // returns true once the picture is on the glass
 async show(id){if(this.id===id&&this.ready)return true;this.id=id;this.ready=false;this.full=this.want=0;this.pt=null;this.mg.clearRect(0,0,144,180);if(this.dead)return false;let A,B;try{[A,B]=await Promise.all([pict(`l/${id}.webp`),pict(`l/${id}-b.webp`)])}catch(e){return false}if(this.id!==id)return false;
  const g=this.gl;[A,B].forEach((im,i)=>{g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,this.tx[i]);g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,im)});const h=HOW[id]||'5C';this.ed=+h[0];this.li=LIFE.indexOf(h[1]);this.born=performance.now();this.ready=true;this.draw(performance.now(),0);return true}
 size(){const r=this.cv.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2.5),w=Math.min(1000,Math.round(r.width*d)),h=Math.round(w*r.height/Math.max(1,r.width));if(w&&h&&(this.cv.width!==w||this.cv.height!==h)){this.cv.width=w;this.cv.height=h}}
 dab(x,y,r,a){const g=this.mg,X=x*144,Y=y*180,R=r*144,d=g.createRadialGradient(X,Y,0,X,Y,R);d.addColorStop(0,`rgba(255,255,255,${a})`);d.addColorStop(.45,`rgba(255,255,255,${a*.75})`);d.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=d;g.fillRect(X-R,Y-R,R*2,R*2)}
 rub(x,y,first){const p=this.pt;this.seen=performance.now();if(!first&&p){const n=Math.max(1,Math.ceil(Math.hypot(x-p[0],(y-p[1])*1.25)/.035));for(let i=1;i<=n;i++)this.dab(p[0]+(x-p[0])*i/n,p[1]+(y-p[1])*i/n,.27,.5)}else this.dab(x,y,.27,.6);this.pt=[x,y]}
 lift(){this.pt=null;this.seen=performance.now()}
 // a hand passes when nobody is touching it
 ghost(now){const idle=(now-Math.max(this.seen+3200,this.born+700))/1000;if(idle<0||this.want)return;const cy=this.li===9?3.9:6.2,c=idle%cy,n=Math.floor(idle/cy);if(c>1.7)return;const u=c/1.7,s=u*u*(3-2*u),a=[[.12,.30,.92,.62],[.88,.22,.16,.74],[.20,.80,.84,.28],[.50,.12,.46,.90]][(n+this.id.length)%4];this.dab(a[0]+(a[2]-a[0])*s,a[1]+(a[3]-a[1])*s+Math.sin(u*9)*.05,.25,.42)}
 draw(now,dt){const g=this.gl;if(!this.ready||this.dead)return;const M=this.mg;if(dt){if(!this.pt){M.globalCompositeOperation='destination-out';M.globalAlpha=Math.min(1,dt*1.35);M.fillStyle='#000';M.fillRect(0,0,144,180);M.globalAlpha=1;M.globalCompositeOperation='source-over'}if(Alive.moving&&this.opt.ghost!==false)this.ghost(now);this.full+=(this.want-this.full)*Math.min(1,dt*4.2);if(Math.abs(this.want-this.full)<.004)this.full=this.want}
  g.viewport(0,0,this.cv.width,this.cv.height);g.activeTexture(g.TEXTURE2);g.bindTexture(g.TEXTURE_2D,this.tx[2]);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,this.mask);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
  const T=this.pt?[(this.pt[0]-.5)*2,(this.pt[1]-.5)*2]:[0,0];for(const i of[0,1])this.tilt[i]+=(T[i]-this.tilt[i])*Math.min(1,dt*6);
  const ar=this.cv.width/this.cv.height/.8,U=this.U;g.uniform2f(U.sc,ar<1?ar:1,ar<1?1:1/ar);g.uniform1f(U.t,(now-this.t0)/1000);g.uniform1f(U.ed,this.ed);g.uniform1f(U.li,this.li);g.uniform1f(U.full,this.full);g.uniform1f(U.on,Alive.moving?1:0);g.uniform1f(U.z,1.012);g.uniform2f(U.tilt,this.tilt[0],this.tilt[1]);g.uniform3f(U.paper,.96,.94,.89);g.drawArrays(g.TRIANGLES,0,3)}
}
Alive.moving=!matchMedia('(prefers-reduced-motion:reduce)').matches;
Alive.on=new Set();let aliveLast=0;
(function loop(now){requestAnimationFrame(loop);const dt=Math.min(.1,(now-aliveLast)/1000);if(dt<.021||document.hidden)return;aliveLast=now;for(const a of Alive.on)a.draw(now,dt)})(performance.now());
// hands: drag to rub, a short still touch is a tap
function hands(el,al,tap){let d=null;const at=e=>{const r=al().cv.getBoundingClientRect(),q=r.width/r.height/.8;return[((e.clientX-r.left)/r.width-.5)*Math.min(1,q)+.5,((e.clientY-r.top)/r.height-.5)*Math.min(1,1/q)+.5]};
 el.addEventListener('pointerdown',e=>{if(e.button||e.target.closest('[data-d],.cap'))return;d={x:e.clientX,y:e.clientY,t:performance.now(),m:0};const p=at(e);al().rub(p[0],p[1],true);try{el.setPointerCapture(e.pointerId)}catch(x){}});
 el.addEventListener('pointermove',e=>{const p=at(e);if(d){if(Math.hypot(e.clientX-d.x,e.clientY-d.y)>9)d.m=1;al().rub(p[0],p[1]);if(d.m)el.dispatchEvent(new CustomEvent('rubbed'))}else if(e.pointerType==='mouse')al().rub(p[0],p[1])});
 const up=e=>{const q=d;d=null;al().lift();if(q&&!q.m&&e.type==='pointerup'&&performance.now()-q.t<420)tap(e)};el.addEventListener('pointerup',up);el.addEventListener('pointercancel',up);el.addEventListener('pointerleave',e=>{if(!d)al().lift()})}
