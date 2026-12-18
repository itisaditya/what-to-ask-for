// the soft thumb that slides under the chosen word
function slide(el){let i=el.querySelector(':scope>i');if(!i){i=document.createElement('i');el.prepend(i)}const b=el.querySelector('[aria-selected=true],[aria-pressed=true]');if(!b||!b.offsetWidth){i.style.width=0;return}i.style.transform=`translateX(${b.offsetLeft}px)`;i.style.width=b.offsetWidth+'px';if(el.classList.contains('sc'))el.scrollTo({left:b.offsetLeft-el.clientWidth/2+b.offsetWidth/2,behavior:'smooth'})}

// the phone's back button closes whatever is on top. Each thing that opens leaves one step in the history, and hands it back when it closes
const Nav=(()=>{const L=[];let owe=0,ok=true,t,going=0,late=0;const put=n=>{try{history.pushState({n},'')}catch(e){ok=false}};try{history.replaceState({n:0},'')}catch(e){ok=false}
 // a step back takes a moment to land. Whatever opens in that moment waits for it
 const land=()=>{clearTimeout(going);going=0;for(;late>0;late--)put(L.length-late+1)};
 const settle=()=>{clearTimeout(t);t=setTimeout(()=>{if(going){settle();return}const n=owe;owe=0;if(n&&ok){going=setTimeout(land,600);history.go(-n)}},0)};
 addEventListener('popstate',e=>{if(going){land();return}const n=e.state&&e.state.n||0;while(L.length>n)L.pop()()});
 return{open(fn){L.push(fn);if(owe)owe--;else if(going)late++;else put(L.length);return fn},done(fn){const i=L.lastIndexOf(fn);if(i<0)return;L.splice(i,1);if(late)late--;else{owe++;settle()}},get depth(){return L.length}}})();
for(const d of document.querySelectorAll('dialog')){const show=d.showModal.bind(d);let k=null;d.showModal=()=>{show();k=Nav.open(()=>{k=null;d.close()})};d.addEventListener('close',()=>{if(k){const q=k;k=null;Nav.done(q)}})}
