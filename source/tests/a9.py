from t3 import *
build()
JS="""()=>{const q=s=>document.querySelector(s),h=q('#ln'),L=q('#l'),A=q('#lia'),B=q('#lib');const lum=c=>{const m=c.match(/[\\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4});return .2126*m[0]+.7152*m[1]+.0722*m[2]},cr=(a,b)=>{a=lum(a);b=lum(b);return(Math.max(a,b)+.05)/(Math.min(a,b)+.05)};
const bg=getComputedStyle(L).backgroundColor,pic=q('#lp').getBoundingClientRect(),sw=q('#lsw').getBoundingClientRect(),bot=q('#l .bot').getBoundingClientRect();
const words=h.textContent.split(/\\s+/);const r=document.createRange();let broken=0;
return{n:h.textContent,fs:parseInt(h.style.fontSize),lines:Math.round((h.offsetHeight-parseInt(h.style.fontSize)*.12)/(parseInt(h.style.fontSize)*1.02)),over:h.scrollWidth>h.clientWidth+1,sw:L.scrollWidth>L.clientWidth,a:A.naturalWidth,b:B.naturalWidth,fg:+cr(getComputedStyle(L).color,bg).toFixed(1),dim:+cr(getComputedStyle(q('#la')).color,bg).toFixed(1),btn:+cr(getComputedStyle(q('#lsw')).color,getComputedStyle(q('#lsw')).backgroundColor).toFixed(1),ratio:+(pic.width/pic.height).toFixed(3),gap:Math.round(bot.top-sw.bottom),font:document.fonts.check(getComputedStyle(h).fontStyle+' '+getComputedStyle(h).fontWeight+' 40px '+getComputedStyle(h).fontFamily.split(',')[0]),t:getComputedStyle(h).fontFamily.split(',')[0]}}"""
with Site() as s:
    for W,H,m in((393,800,True),(360,640,True),(1240,900,False)):
        g=s.page(W,H,m,init=OLD,scale=1); g.evaluate("document.querySelector('#wall .k').click()"); bad=[]; lo=999; sizes=[]
        for i in range(94):
            g.wait_for_timeout(260); g.evaluate("Promise.all([document.querySelector('#lia').decode(),document.querySelector('#lib').src?document.querySelector('#lib').decode():1]).catch(()=>{})"); g.wait_for_timeout(120)
            v=g.evaluate(JS); sizes.append(v['fs']); 
            p=[]
            if v['over'] or v['sw']: p.append('overflow')
            if v['lines']>2: p.append('lines %d'%v['lines'])
            if v['fs']<30: p.append('small %d'%v['fs'])
            if v['a']!=900 or v['b']<400: p.append('img %s %s'%(v['a'],v['b']))
            if v['fg']<7 and v['n']!='Swiss Style' or v['dim']<4.5 or v['btn']<4.5: p.append('contrast %s %s %s'%(v['fg'],v['dim'],v['btn']))
            if abs(v['ratio']-.8)>.01: p.append('ratio %s'%v['ratio'])
            if v['gap']<0: p.append('button under bar %d'%v['gap'])
            if not v['font']: p.append('font '+v['t'])
            if p: bad.append((v['n'],p))
            g.evaluate("document.querySelector('#lnx').click()")
        g.wait_for_timeout(200); print(W,H,'back at start:',g.inner_text('#ln'),'sizes',min(sizes),max(sizes)); [print('  ',b) for b in bad]; g.context.close()
    print(s.er,s.c404)
