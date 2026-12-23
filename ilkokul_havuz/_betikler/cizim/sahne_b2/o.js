const o=require('/tmp/w/ciz/n08/o.js');const{A,N,M,X,H,U,V,P,go,pan,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,RS,ES,limb,kisi,parcalar,nokta,dede,nine,Y}=o;
const Gk=(w=900,h=620,c='#CDEBFA')=>R(0,0,w,h,c,0,0);
const zem=(y,f='#A5D286',w=900,h=700)=>D(`M-5,${y}H${w+5}V${h}H-5Z`,f);
const sar=o=>({...o}); // düz
// yuvarlak ve sivri boş balon
const bal=(x,y,a,b,tx,ty,f='#fff')=>{const t=Math.atan2(ty-y,tx-x),p=q=>`${x+a*Math.cos(q)},${y+b*Math.sin(q)}`;return D(`M${p(t+.24)}A${a},${b} 0 1 1 ${p(t-.24)}L${tx},${ty}Z`,f,3)};
const siv=(x,y,a,b,tx,ty,f='#F7D54A',n=14)=>{const t=Math.atan2(ty-y,tx-x);let d='';for(let i=0;i<n*2;i++){const q=t+Math.PI*(i+.5)/n-Math.PI/n*.5+.0;const k=i%2?.74:1;if(i==0)d=`M${tx},${ty}`;else d+=`L${x+a*k*Math.cos(q)},${y+b*k*Math.sin(q)}`}return D(d+'Z',f,3)};
const kolt=(o,sc=.9,f='#C0504A',dx=0)=>{const k=A.koltuk(o.x+dx,o.y,sc,f),p=parcalar({otur:92*sc/(o.s||1)+6,...o,durus:'otur'});return k.arka+p.arka+p.govde+p.bas+k.on+p.kol};
const ara=(o,ic,ek='')=>{const p=parcalar(o);return p.arka+p.govde+p.bas+ic+p.kol+ek};
// ön masa: x orta, y ön kenar üstü
const masa=(x,y,w,d=34,bk=110,f='#D9A265')=>A.masa(x,y-d,w,d,bk,f);
const yat=(w,h,ic,a=0)=>ic;
const tel=(k=1)=>G(0,0,k,RS(-12,-40,24,56,'#33393e',5,-2,0));
// masada açık defter (perspektif)
const defter=(x,y,k=1,c='#fff')=>G(x,y,k,D('M-78,10L-58,-26H0V10Z',c,2.4)+D('M78,10L58,-26H0V10Z',koy(c,.96),2.4)+[-17,-8,1].map((q,i)=>ln(`M${-58-i*7},${q}H-8M8,${q}H${58+i*7}`,1.6,'#9DB6CC')).join('')+ln('M0,-26V10',2.6));
module.exports={...o,Gk,zem,bal,siv,kolt,ara,masa,tel,defter};
