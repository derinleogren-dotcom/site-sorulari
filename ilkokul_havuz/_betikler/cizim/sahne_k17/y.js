const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(D0+'kisi.js'),A=require(D0+'arkaplan.js');
const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta}=Q;const P=JSON.parse(require('fs').readFileSync('/tmp/w/ciz/k17/parca.json'));
// N: hazır parça; x orta, y taban, h boy. o:{m:ayna,r:açı}
const N=(ad,x,y,h,o={})=>{const p=P[ad];if(!p)throw ad;const[a,b,w,z]=p.b,k=h/z;return`<g transform="translate(${x},${y})${o.r?` rotate(${o.r})`:''} scale(${o.m?-k:k},${k}) translate(${-(a+w/2)},${-(b+z)})">${p.s}</g>`};
const go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');
const pan=(lar,W,H,cols,et,gx=10,gy=10,alt=44)=>{const n=lar.length,r=Math.ceil(n/cols),tw=cols*W+(cols-1)*gx+16,th=r*(H+alt+gy)+4;let q=R(0,0,tw,th,'#fff',0,0);lar.forEach((p,i)=>{const x=8+(i%cols)*(W+gx),y=8+(i/cols|0)*(H+alt+gy);q+=A.panel(x,y,W,H,p)+T(x+W/2,y+H+36,et(i+1),28)});return[tw,th,q]};
const p2=(a,et=i=>i+'. resim',H=470)=>pan(a,436,H,2,et,12);
const p3=(a,et=i=>i+'',H=430)=>pan(a,340,H,3,et,10);
const p4=(a,et=i=>i+'. resim',H=310)=>pan(a,436,H,4>2?2:4,et,12);
// masa: önden, tek tahta; y zemin
const mas=(x,y,w,h=92,f='#D09A5C')=>go(x,y+2,w/2+6,8)+RS(x-w/2+10,y-h+12,13,h-12,koy(f,.82),1,-3,0)+RS(x+w/2-23,y-h+12,13,h-12,koy(f,.82),1,-3,0)+RS(x-w/2,y-h,w,17,f,3);
// oturan/ayakta kişi + öndeki masa: ara parça kolların altında
const ara=(o,ic,ek='')=>{const p=parcalar(o);return p.arka+p.govde+p.bas+ic+p.kol+ek};
const cizgili=(x,y,w,n,ad=11,c='#A9B1B8',t=1)=>{const r=A.rast(t*13+5);let d='';for(let i=0;i<n;i++)d+=`M${x},${y+i*ad}q${w*.12},-3 ${w*.25},0t${w*.25},0t${w*.2},0h${w*.1+r()*w*.18}`;return ln(d,2.4,c)};
const kagitY=(x,y,w,d,n=4,eg=10,c='#fff')=>D(`M${x-w/2+eg},${y-d}H${x+w/2+eg*.2}L${x+w/2},${y}H${x-w/2}Z`,c,2.2)+(n?cizgili(x-w/2+eg*.7+8,y-d+d/(n+1),w-eg-16,n,d/(n+1)):'');
const ot=(x,y,k=1,f='#5FA552')=>G(x,y,k,S('M-20,0C-22,-14 -26,-22 -32,-28C-20,-26 -14,-18 -12,-10C-14,-24 -12,-34 -8,-42C-4,-30 -2,-20 -2,-10C2,-24 8,-34 16,-38C12,-26 12,-18 10,-8C16,-16 24,-22 32,-22C24,-16 20,-8 20,0Z',f,-2,-2,2));
const kar=(w,h,n=30,t=4,r0=2.5)=>{const r=A.rast(t);let q='';for(let i=0;i<n;i++)q+=O(r()*w,r()*h,r0+r()*2,'#fff',0);return q};
const L={};module.exports={D0,Q,A,N,go,pan,p2,p3,p4,mas,ara,cizgili,kagitY,ot,kar,P,...Q};
// yalnız kol: om omuz noktası, h el hedefi. yan 'sag'|'sol' dirsek yönü
const E2=module.exports;
E2.kolu=(om,h,o={})=>{const s=o.s||1.7,k={x:0,y:0,s,giysi:o.giysi||'#F5C842',kol:o.kol,golge:false,...(o.k||{})},yn=o.yan||'sag',n=nokta(k)[yn=='sag'?'omuzSag':'omuzSol'];k.x=om[0]-n[0];k.y=om[1]-n[1];k[yn]={hedef:h,el:o.el||'tut',aci:o.aci,ters:o.ters,nesne:o.nesne,nesneUst:o.nesneUst,bp:o.bp};k[yn=='sag'?'sol':'sag']={gizle:1};return parcalar(k).kol};
E2.fidan=(x,y,k,o={})=>G(x,y,k,(o.kok?ln('M0,-4C-6,10 -18,14 -24,26M0,-4C2,12 -4,20 -2,32M0,-4C6,10 18,12 24,24M-10,10l-14,2M12,10l12,0',4,'#7A5230'):'')+rot(o.eg||0,limb([[0,2],[-2,-60],[2,-140]],7,'#9A6A3C')+limb([[-1,-70],[-26,-100]],4,'#9A6A3C')+limb([[0,-88],[28,-118]],4,'#9A6A3C')+[[-26,-100,-60],[-34,-94,-100],[-16,-104,-20],[28,-118,40],[36,-108,90],[22,-124,0],[2,-140,0],[-8,-134,-50],[12,-134,50],[-4,-66,-80],[4,-54,70],[-2,-116,-60],[4,-104,60]].map(([a,b,c])=>rot(c,S('M0,4C-13,-8 -12,-28 0,-40C12,-28 13,-8 0,4Z',o.f||'#6DB35A',-3,-2,2.2)+ln('M0,0V-30',1.6,'#4C8F3F'),a,b)).join('')));
// önden oturan köpek; taban 0, boy ~250
E2.kop=(x,y,k,o={})=>{const f=o.f||'#5A5A62',m=o.muz||koy(f,1.35),g=koy(f,.78);return G(x,y,k,(o.kuyruk===0?'':S('M54,-20C90,-20 108,-50 100,-78C96,-90 82,-86 84,-72C86,-54 74,-44 50,-44Z',f,-3,-3,2.6,g))+S('M-62,0C-76,-70 -56,-130 -34,-150H34C56,-130 76,-70 62,0Z',f,-9,-5,2.6,g)+S('M-22,-128Q0,-140 22,-128C30,-90 18,-60 0,-54C-18,-60 -30,-90 -22,-128Z',m,-2,-2,0)
 +(o.bacak===0?'':[-1,1].map(a=>S(`M${a*26-15},-86C${a*26-17},-50 ${a*26-14},-28 ${a*26-15},-8H${a*26+15}C${a*26+14},-28 ${a*26+17},-50 ${a*26+15},-86`,f,-3,0,0,g)+ln(`M${a*26-15},-78C${a*26-17},-50 ${a*26-14},-28 ${a*26-15},-10M${a*26+15},-78C${a*26+17},-50 ${a*26+14},-28 ${a*26+15},-10`)+ES(a*28,-8,22,12,f)+ln(`M${a*28-7},-4v-6M${a*28+7},-4v-6`,2)).join(''))+(o.tasma?S('M-38,-150Q0,-126 38,-150L40,-136Q0,-110 -40,-136Z',o.tasma,-2,-2)+O(0,-118,7,'#F5C842',2):'')
 +S('M-54,-196C-56,-240 -30,-256 0,-256C30,-256 56,-240 54,-196C52,-160 30,-140 0,-140C-30,-140 -52,-160 -54,-196Z',f,-7,-5,2.6,g)+S('M-30,-172C-32,-192 -14,-200 0,-200C14,-200 32,-192 30,-172C28,-154 14,-148 0,-148C-14,-148 -28,-154 -30,-172Z',m,-3,-3,2)
 +S('M-34,-246C-64,-256 -86,-226 -80,-184C-76,-162 -58,-164 -54,-184C-50,-208 -44,-224 -34,-246Z',g,-3,-3)+S('M34,-246C64,-256 86,-226 80,-184C76,-162 58,-164 54,-184C50,-208 44,-224 34,-246Z',g,-3,-3)
 +E(0,-188,12,8.5,'#26262a',0)+E(-3,-191,3.5,2,'#fff',0)+ln('M0,-180v8M-14,-172Q-6,-162 0,-172Q6,-162 14,-172',2.6)+D('M-6,-167Q0,-148 7,-167Z','#E77F7F',1.8)+[-1,1].map(a=>E(a*22,-212,8,9,'#fff',2)+E(a*21,-211,5,6,'#222',0)+O(a*21+1.6,-213.5,1.8,'#fff',0)).join(''))};
E2.Y0=1;
