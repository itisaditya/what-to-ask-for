{
const $=i=>document.getElementById(i),K='street-4',RING='M62 22C118 4 232 6 262 64c34 70 34 300 8 420-18 74-180 88-228 34C2 470 0 150 30 66 44 30 96 10 168 16';
let S=P.map(p=>({a:'Cash today',b:'credit tomorrow',pair:0,ink:0,...p.at})),cur=-1,sel=0,dragging=0,t0=performance.now(),dl=null,rec=0;
S[1].pair=3;S[2].pair=5;S[3].pair=1;
try{const o=JSON.parse(localStorage.getItem(K));if(o&&o.length===4)S=S.map((s,i)=>{const q={...s};for(const k in s)if(typeof o[i][k]===typeof s[k])q[k]=o[i][k];q.pair=cl(q.pair|0,0,PAIRS.length-1);q.ink=cl(q.ink|0,0,4);return q})}catch(e){}
const LIVE=[[1.6,3.8],[1.1,6],[1.8,5.1],[1.8,5.4]];let shown=false;const hold=()=>{const t=((performance.now()-t0)/1000)%P[cur].loop,[a,b]=LIVE[cur];if(t<a||t>b-1.2)t0=performance.now()-a*1000};const bump=()=>{HIT[cur]=performance.now()};const keep=()=>{try{localStorage.setItem(K,JSON.stringify(S))}catch(e){}};
const still=()=>!Alive.moving;
// the sheet
const st=[...document.querySelectorAll('.strip')];P.forEach((p,i)=>{const b=document.createElement('button');b.className='fr';b.setAttribute('aria-label',p.name);b.innerHTML=`<canvas width="270" height="480"></canvas><i>${[12,'12A',13,'13A'][i]}</i><svg viewBox="0 0 300 530" preserveAspectRatio="none"><path class="ring" pathLength="1" d="${RING}"/></svg>`;b.onclick=()=>{b.classList.add('on');setTimeout(()=>{open(i);b.classList.remove('on')},still()?0:430)};st[i%2].append(b);p.cv=b.firstChild});
$('a0').value=S[0].a;$('b0').value=S[0].b;
const say=(a,b)=>{for(const s of S){s.a=a;s.b=b}keep()};$('a0').oninput=$('b0').oninput=()=>say($('a0').value,$('b0').value);
let small,bigB,ok=false;
// the desk
const s=()=>S[cur],G=$('dkbig').getContext('2d');
function open(i){cur=i;sel=0;$('desk').hidden=false;bigB=P[i].base(720/1080,s());t0=performance.now();$('a1').value=s().a;$('b1').value=s().b;tab('pl');fill();look();t0=performance.now();document.getElementById('dock').hidden=true;if(location.hash!=='#desk')history.pushState(null,'','#desk')}
const close=()=>{cur=-1;$('desk').hidden=true;document.getElementById('dock').hidden=false;slide(document.getElementById('rooms'));$('a0').value=S[0].a;$('b0').value=S[0].b};
$('dkx').onclick=()=>{if(location.hash==='#desk')history.back();else close()};addEventListener('popstate',()=>{if(cur>=0&&location.hash!=='#desk')close()});
function tab(p){for(const b of document.querySelectorAll('[data-p]'))b.setAttribute('aria-pressed',b.dataset.p===p);for(const x of['pw','pl','pi'])$(x).hidden=x!==p;slide($('dks2'))}
for(const b of document.querySelectorAll('[data-p]'))b.onclick=()=>tab(b.dataset.p);
function fill(){const q=s();$('pl').replaceChildren(...PAIRS.map((p,i)=>{const b=document.createElement('button');b.className='pr2';b.setAttribute('aria-pressed',i===q.pair);const x=document.createElement('b'),y=document.createElement('span');x.style.fontFamily=`"${p[0]}"`;x.style.fontWeight=W0[p[0]]||400;y.style.fontFamily=`"${p[1]}"`;y.style.fontWeight=p[2];x.textContent=q.a||'Loud';y.textContent=q.b||'quiet';b.append(x,y);b.onclick=()=>{q.pair=i;fill();bump();look(p[3])};return b}));
 const on=$('pl').children[q.pair];if(on)$('pl').scrollLeft=Math.max(0,on.offsetLeft-60);
 $('pi').replaceChildren(...P[cur].inks.map((I,i)=>{const b=document.createElement('button');b.className='tin';b.setAttribute('aria-label','Paint '+(i+1));b.setAttribute('aria-pressed',i===q.ink);b.innerHTML=`<svg viewBox="0 0 58 62"><path d="M9 14c9-8 34-9 41-1 6 8 4 34-2 40-8 7-32 6-39-1-6-8-6-31 0-38z" fill="${I[2]||'#1c1718'}"/><path d="M${14+i} 20c8-5 20-5 27-1 3 5 2 12-1 15-7 4-20 3-25 0-3-4-3-11-1-14z" fill="${I[0]}"/><path d="M19 41c6-3 15-3 20 0 2 3 1 7-1 8-5 2-14 2-18 0-2-2-2-6-1-8z" fill="${I[1]}"/><path class="ring" pathLength="1" d="M12 6c14-9 40-4 45 12 4 18 0 38-13 42-16 4-39 1-43-14C-3 30 2 10 18 5"/></svg>`;b.onclick=()=>{q.ink=i;fill();bump();look()};return b}))}
$('a1').oninput=$('b1').oninput=()=>{say($('a1').value,$('b1').value);fill();look()};
// The red pencil. It measures the real thing and says one thing, or tells you to stop.
function judge(){const q=s(),A=box(G0,q,0),B=box(G0,q,1),all=[A,B].filter(Boolean);if(!all.length)return['Say something.',null];
 for(const b of all)if(b.x0<14||b.x1>1066||b.y0<10||b.y1>1910)return['Falling off the edge.',b];
 if(A&&B&&A.x0<B.x1-8&&A.x1>B.x0+8&&A.y0<B.y1-6&&A.y1>B.y0+6)return['They’re standing on each other.',B];
 for(const b of all)if(b.y0<215||b.y1>1640)return['Instagram will sit on this.',b];
 if(B&&B.h<46)return['Can’t read this from across the road.',B];
 if(A&&B&&A.h<B.h*1.45&&B.h<A.h*1.45)return['Both shouting.',B];
 const ar=all.reduce((n,b)=>n+(b.x1-b.x0)*(b.y1-b.y0),0)/(1080*1920);if(ar>.42)return['Let it breathe.',A];
 if(A&&B&&Math.abs(q.ax-540)<9&&Math.abs(q.bx-540)<9&&(A.x1-A.x0)<700&&cur!==1)return['Dead centre. Safe. Shove one.',B];
 return['Leave it.',null]}
const G0=mk(4,4).getContext('2d');let nt;
function look(line){if(cur>=0&&!rec)hold();clearTimeout(nt);marks();$('dkn').style.opacity=0;keep();nt=setTimeout(()=>{const[w,b]=judge();say2(line||w,line?null:b);if(line)nt=setTimeout(()=>{const[w2,b2]=judge();say2(w2,b2)},2300)},line?60:420)}
let bad=null;function say2(w,b){bad=b;marks();const n=$('dkn');n.textContent=w;const q=s(),B=[box(G0,q,0),box(G0,q,1)].filter(Boolean),low=Math.max(0,...B.map(b=>b.y1)),top=Math.min(1920,...B.map(b=>b.y0));const y=low<1480?low+95:Math.max(60,top-330);n.style.top=y/19.2+'%';n.style.left=(b?cl(b.x0/10.8,5,34):9)+'%';n.style.opacity=1}
const wb=(r,n)=>(r()-.5)*n;
function marks(){if(cur<0)return;const b=box(G0,s(),sel),r=rnd(sel+3);let h='';if(b&&!rec){const[x0,y0,x1,y1]=[b.x0-26,b.y0-26,b.x1+26,b.y1+26],L=52;h=[[x0,y0,1,1],[x1,y0,-1,1],[x0,y1,1,-1],[x1,y1,-1,-1]].map(([x,y,i,j])=>`<path d="M${x+i*L+wb(r,8)} ${y+wb(r,8)}L${x+wb(r,6)} ${y+wb(r,6)}L${x+wb(r,8)} ${y+j*L+wb(r,8)}"/>`).join('');$('dkp').style.left=cl(x1,30,1050)/10.8+'%';$('dkp').style.top=cl(y1,30,1890)/19.2+'%'}
 if(bad&&!dragging&&!rec){const cx=(bad.x0+bad.x1)/2,cy=(bad.y0+bad.y1)/2,w=(bad.x1-bad.x0)/2+58,v=(bad.y1-bad.y0)/2+60;h+=`<path d="M${cx-w*.5} ${cy-v*.9}C${cx+w*.7} ${cy-v*1.35} ${cx+w*1.25} ${cy-v*.3} ${cx+w} ${cy+v*.35}C${cx+w*.7} ${cy+v*1.25} ${cx-w*.8} ${cy+v*1.2} ${cx-w} ${cy+v*.2}C${cx-w*1.12} ${cy-v*.7} ${cx-w*.4} ${cy-v*1.15} ${cx+w*.35} ${cy-v*1.02}"/>`}$('dkm').innerHTML=h}
// hands on it
const W=$('dkw'),pt=e=>{const r=W.getBoundingClientRect();return[(e.clientX-r.left)/r.width*1080,(e.clientY-r.top)/r.height*1920]};const ps=new Map();let d0=null;
const F=i=>i?['bx','by','bs']:['ax','ay','as'];
$('dkbig').onpointerdown=e=>{if(rec)return;const p=pt(e);ps.set(e.pointerId,p);$('dkbig').setPointerCapture(e.pointerId);if(ps.size===1){const B=[0,1].map(i=>box(G0,s(),i)),hit=i=>B[i]&&p[0]>B[i].x0-50&&p[0]<B[i].x1+50&&p[1]>B[i].y0-45&&p[1]<B[i].y1+45;const n=hit(1)?1:hit(0)?0:-1;if(n>=0)sel=n;dragging=n>=0;bump();hold();const f=F(sel);d0={p,x:s()[f[0]],y:s()[f[1]]}}else{const[a,b]=[...ps.values()];dragging=1;d0={z:Math.hypot(a[0]-b[0],a[1]-b[1]),v:s()[F(sel)[2]]}}bad=null;$('dkn').style.opacity=0;marks()};
$('dkbig').onpointermove=e=>{if(!ps.has(e.pointerId))return;const p=pt(e);ps.set(e.pointerId,p);if(!dragging||!d0)return;const f=F(sel),q=s();if(ps.size>1&&d0.z){const[a,b]=[...ps.values()];q[f[2]]=cl(d0.v*Math.hypot(a[0]-b[0],a[1]-b[1])/d0.z,50,900)}else if(d0.p){q[f[0]]=cl(d0.x+p[0]-d0.p[0],0,1080);q[f[1]]=cl(d0.y+p[1]-d0.p[1],0,1920)}marks()};
const up=e=>{ps.delete(e.pointerId);if(!ps.size){dragging=0;d0=null;look()}else d0=null};$('dkbig').onpointerup=$('dkbig').onpointercancel=up;
const pl=$('dkp');pl.onpointerdown=e=>{if(rec)return;pl.setPointerCapture(e.pointerId);const p=pt(e),q=s(),f=F(sel),c=[q[f[0]],q[f[1]]];// start from the size you can see, not the one it was asked for
 const v=setFont(G0,q,sel);q[f[2]]=v;d0={c,v,r:Math.max(40,Math.hypot(p[0]-c[0],p[1]-c[1]))};dragging=1;bad=null;$('dkn').style.opacity=0};
pl.onpointermove=e=>{if(!d0||!d0.c)return;const p=pt(e),q=s();q[F(sel)[2]]=cl(d0.v*Math.hypot(p[0]-d0.c[0],p[1]-d0.c[1])/d0.r,50,900);marks()};pl.onpointerup=pl.onpointercancel=()=>{d0=null;dragging=0;look()};
const keys=e=>{const q=s(),f=F(sel),m={ArrowLeft:[0,-12],ArrowRight:[0,12],ArrowUp:[1,-12],ArrowDown:[1,12],'+':[2,12],'=':[2,12],'-':[2,-12]}[e.key];if(m){q[f[m[0]]]=cl(q[f[m[0]]]+m[1],m[0]===2?50:0,1920);e.preventDefault();look()}else if(e.key===' '){sel=1-sel;marks();e.preventDefault()}};$('dkbig').onkeydown=pl.onkeydown=keys;
// keep it
$('dks').onclick=async()=>{if(rec)return;const ty=['video/mp4;codecs=avc1.42E01F','video/mp4','video/webm;codecs=vp9','video/webm'].find(x=>window.MediaRecorder&&MediaRecorder.isTypeSupported(x));if(!ty||!$('dkbig').captureStream){$('dkn').textContent='This browser can’t film it. Try Chrome.';$('dkn').style.opacity=1;return}rec=1;bad=null;HIT.fill(0);clearTimeout(nt);marks();$('dkn').style.opacity=0;t0=performance.now();const R=new MediaRecorder($('dkbig').captureStream(30),{mimeType:ty,videoBitsPerSecond:9e6}),ch=[];R.ondataavailable=e=>e.data.size&&ch.push(e.data);const L=P[cur].loop;const iv=setInterval(()=>$('dks').textContent=Math.max(0,Math.ceil(L-(performance.now()-t0)/1000))+' s',200);R.start();await new Promise(r=>setTimeout(r,L*1000-40));const done=new Promise(r=>R.onstop=r);R.stop();await done;clearInterval(iv);rec=0;$('dks').textContent='Save';const mp=ty.includes('mp4');try{await dl.save({filename:(s().a.trim().toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')||'street')+'.'+(mp?'mp4':'webm'),data:new Blob(ch,{type:mp?'video/mp4':'video/webm'})});say2('Out the door.',null)}catch(e){if(e&&/declin|cancel/.test(e.code||''))look();else say2('It wouldn’t save here.',null)}marks()};
let last=0,cost=0;const inView=c=>{const r=c.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight};
function tick(now){requestAnimationFrame(tick);if(!ok||document.hidden||(cur<0&&(!shown||document.querySelector('dialog[open]'))))return;if(now-last<(cur<0?Math.max(40,cost*2.2):30))return;last=now;
 if(cur<0){if(still()&&P[0].done)return;P.forEach((p,j)=>{if(still()||inView(p.cv))paint(p.cv.getContext('2d'),j,S[j],still()?p.hold:(now-t0)/1000+j*1.35+1.6,small[j],.25)});P[0].done=still()}
 else{let t=(now-t0)/1000;if(still()&&!rec)t=P[cur].hold;else if(dragging){const[a,b]=LIVE[cur],m=t%P[cur].loop;if(m>b-.05)t0=now-a*1000,t=a}paint(G,cur,s(),t,bigB,720/1080)}
 cost=cost*.8+(performance.now()-now)*.2}
const FN=[...new Set(PAIRS.flatMap(p=>[p[0],p[1]]))];Promise.race([Promise.all(FN.map(f=>document.fonts.load(`400 80px "${f}"`,'आज Ab').catch(()=>0)).concat(PAIRS.map(p=>document.fonts.load(`${p[2]} 80px "${p[1]}"`,'आज Ab').catch(()=>0)),document.fonts.load('600 80px Teko','आज Ab').catch(()=>0))),new Promise(r=>setTimeout(r,6000))]).then(()=>{small=P.map((p,i)=>p.base(.25,S[i]));ok=true;if(location.hash==='#desk')history.replaceState(null,'',location.pathname+location.search)});shown=!document.getElementById('make').hidden;
requestAnimationFrame(tick);window.DESK={S,sheet:v=>{shown=v;P[0].done=0},open:i=>open(i),P,judge,box:(i,j)=>box(G0,S[i],j)};
(async()=>{const c=window.claude;if(c&&c.use){dl=await c.use('downloads');$('dks').hidden=!dl}else{dl={save:async({filename,data})=>{const a=document.createElement('a');a.href=URL.createObjectURL(data);a.download=filename;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),6e4)}};$('dks').hidden=false}})();
}
