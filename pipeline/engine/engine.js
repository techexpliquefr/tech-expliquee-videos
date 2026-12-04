// Moteur d'animation déterministe : render(t) dessine l'image à l'instant t (secondes).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const eo=x=>1-Math.pow(1-x,3);
const eb=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const fmt=(n,sep)=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,sep||' ');
let SC=[];
function setup(){
  SC=[...document.querySelectorAll('.scene')].map(s=>({el:s,s:+s.dataset.s,e:+s.dataset.e,items:[...s.querySelectorAll('[data-a]')].map(el=>{
    if(el.dataset.a==='type'&&el._full===undefined)el._full=el.textContent;
    return el;})}));
}
function render(t){window.scrollTo(0,0);if(document.scrollingElement)document.scrollingElement.scrollLeft=0;
  const T=+document.body.dataset.total;
  document.getElementById('prog').style.width=(100*clamp(t/T))+'%';
  const cp=document.getElementById('cap');if(cp&&window.CAPS){const c=window.CAPS.find(c=>t>=c[0]&&t<c[1]);let h='';if(c){const ws=c[2].split(' ');const L=ws.reduce((a,w)=>a+w.length+1,0);const pr=(t-c[0])/(c[1]-c[0])*L;let acc=0,k=0;for(let i=0;i<ws.length;i++){acc+=ws[i].length+1;if(pr<acc){k=i;break}k=i}h='<span>'+ws.map((w,i)=>'<b class="'+(i<k?'w p':i===k?'w on':'w f')+'">'+w+'</b>').join(' ')+'</span>'}if(cp._h!==h){cp.innerHTML=h;cp._h=h;}}
  document.getElementById('bg').style.transform=`translate(${(t*9)%44}px,${(t*6)%44}px)`;
  for(const sc of SC){
    const D=sc.e-sc.s, l=t-sc.s;
    const OUT=0.22;
    let op=0, tr='';
    if(l>=0 && t<sc.e+OUT){
      op=sc.s===0?1:clamp(l/0.15);
      if(t>sc.e){const q=eo((t-sc.e)/OUT);op=1-q;tr=`scale(${1-0.08*q}) translateY(${-60*q}px)`;}
      else if(sc.s>0){const q=eo(clamp(l/0.3));tr=`translateY(${(1-q)*40}px)`;}
      if(t<=sc.e&&l>=0)tr+=` scale(${1+0.04*clamp(l/D)})`;
    }
    sc.el.style.opacity=op; sc.el.style.transform=tr;
    if(op===0)continue;
    for(const el of sc.items){
      const at=(+el.dataset.at||0)*D, dur=+(el.dataset.dur||0.45);
      const p=clamp((l-at)/dur), a=el.dataset.a;
      const base=el.dataset.rot?`rotate(${el.dataset.rot}deg) `:'';
      let o=1,x=base;
      if(a==='fade'){o=p}
      else if(a==='pop'){o=clamp(p*3);x+=`scale(${0.3+0.7*eb(p)})`}
      else if(a==='up'){o=clamp(p*2);x+=`translateY(${(1-eo(p))*90}px)`}
      else if(a==='left'){o=clamp(p*2);x+=`translateX(${(1-eo(p))*-160}px)`}
      else if(a==='right'){o=clamp(p*2);x+=`translateX(${(1-eo(p))*160}px)`}
      else if(a==='stamp'){o=clamp(p*4);x+=`rotate(${-8+(1-eo(p))*-10}deg) scale(${1+(1-eo(p))*1.6})`}
      else if(a==='type'){const n=Math.floor(el._full.length*p);el.textContent=el._full.slice(0,n);o=p>0?1:0}
      else if(a==='count'){const v=(+el.dataset.from)+((+el.dataset.to)-(+el.dataset.from))*eo(p);el.textContent=(el.dataset.pre||'')+fmt(v,el.dataset.sep)+(el.dataset.suf||'');o=1}
      else if(a==='bar'){el.style[el.dataset.prop||'width']=(+el.dataset.w0||0)+((+el.dataset.w)-(+el.dataset.w0||0))*eo(p)+'%';o=1}
      else if(a==='needle'){x=`rotate(${(+el.dataset.r0)+((+el.dataset.r1)-(+el.dataset.r0))*eb(p)}deg)`;o=1}
      else if(a==='spin'){x=`rotate(${l*(+el.dataset.speed||60)}deg)`;o=clamp(l/0.3)}
      else if(a==='pulse'){o=clamp(p*3);x+=`scale(${(0.3+0.7*eb(p))*(1+0.05*Math.sin((l-at)*7+(+el.dataset.ph||0)))})`}
      else if(a==='class'){el.classList.toggle(el.dataset.cls,p>0);continue}
      else if(a==='dots'){const n=el.children.length,k=Math.floor(n*eo(p));[...el.children].forEach((c,i)=>c.classList.toggle('on',i<k));continue}
      else if(a==='shake'){o=clamp(p*4);const s=p>0?Math.sin(l*40)*6*clamp(1-(l-at)/1.2):0;x+=`translateX(${s}px) scale(${0.3+0.7*eb(p)})`}
      el.style.opacity=o; el.style.transform=x;
    }
  }
}
window.addEventListener('load',()=>{setup();render(+(new URLSearchParams(location.search).get('t')||0));window.READY=true;});
