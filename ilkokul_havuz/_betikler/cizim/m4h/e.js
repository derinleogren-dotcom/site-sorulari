const Q=require('./k.js');const{K,C,pat,R,O,E,D,G,T,ln,N,tw,et,yildiz}=Q;const fs=require('fs');
const rot=(x,y,a,c,s=1)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${s})">${c}</g>`;
// boş kutu
const bos=(x,y,w,h,c=K,t='')=>R(x-w/2,y-h/2,w,h,'#fff',8,4,`stroke-dasharray="11 9"`).replace(`stroke="${K}"`,`stroke="${c}"`)+(t?T(x,y+h*.2,t,h*.55):'');
const balon=(x,y,rx,ry,f,t,o={})=>ln(o.ip||`M${x},${y+ry+12}q-10,24 0,48t0,48`,3,'#555')+D(`M${x},${y+ry-4}l-11,18h22Z`,f)+E(x,y,rx,ry,f)+ln(`M${x-rx*.68},${y-ry*.3}Q${x-rx*.55},${y-ry*.66} ${x-rx*.22},${y-ry*.8}`,5,'#fff')+(t?et(x,y+4,t,o.s||28,'#fff',{h:50,r:25,w:o.w}):'');
// ayraç: x1..x2, uç yönü yukarı (d=-1) aşağı (d=1)
const ayrac=(x1,x2,y,d=-1,c=K)=>{const m=(x1+x2)/2,h=20*d;return ln(`M${x1},${y}q0,${h} 22,${h}H${m-20}q20,0 20,${h}q0,${-h} 20,${-h}H${x2-22}q22,0 22,${-h}`,4,c)};
const kareli=(x,y,w,h,g=36)=>{let s=R(x,y,w,h,'#fff',6,0);for(let a=x+g;a<x+w-4;a+=g)s+=ln(`M${a},${y+3}V${y+h-3}`,1.6,'#BBD6EA');for(let b=y+g;b<y+h-4;b+=g)s+=ln(`M${x+3},${b}H${x+w-3}`,1.6,'#BBD6EA');return s+R(x,y,w,h,'none',6,4)};
const cizgili=(x,y,w,h,g,ilk)=>{let s=R(x,y,w,h,'#FFFEF8',8,4);for(let b=y+ilk;b<y+h-8;b+=g)s+=ln(`M${x+4},${b}H${x+w-4}`,2,'#A9C6DF');return s+ln(`M${x+70},${y+4}V${y+h-4}`,2.5,'#E58D9B')};
const halka=(x,y,h)=>{let s='';for(let b=y+26;b<y+h-14;b+=44)s+=O(x+20,b,7,'#fff',2)+ln(`M${x+20},${b}H${x-12}`,4,'#888');return s};
const kalem=(x,y,s,a,f=C.sar)=>rot(x,y,a,R(-11,-90,22,130,f,0)+ln('M-4,-90V40M4,-90V40',1.8)+D('M-11,40L0,74L11,40Z','#F2D6A8')+D('M-4.5,60L0,74L4.5,60Z',f==C.sar?'#222':f,1.5)+R(-11,-98,22,12,'#C9CED3',0)+R(-11,-114,22,18,'#E58D9B',5),s);
const cuval=(w,h,f='#E2C89B')=>D(`M${-w*.3},${-h}Q${-w*.62},${-h*.72} ${-w*.5},${-h*.1}Q${-w*.5},0 ${-w*.38},0H${w*.38}Q${w*.5},0 ${w*.5},${-h*.1}Q${w*.62},${-h*.72} ${w*.3},${-h}Z`,f,4)+D(`M${-w*.3},${-h}L${-w*.4},${-h-34}Q${-w*.2},${-h-18} 0,${-h-32}Q${w*.2},${-h-18} ${w*.4},${-h-34}L${w*.3},${-h}Z`,f,4)+R(-w*.33,-h-6,w*.66,14,C.kah,6)+ln(`M${-w*.42},${-h*.22}q8,14 4,${h*.12}M${w*.42},${-h*.7}q-4,18 2,${h*.14}M${-w*.4},${-h*.72}l12,18`,3,'#A9895A');
const ok=(x1,y,x2,c=K,w=7)=>ln(`M${x1},${y}H${x2-16}`,w,c)+D(`M${x2-20},${y-14}L${x2},${y}L${x2-20},${y+14}Z`,c,2,c);
const oka=(x,y1,y2,c=K,w=7)=>ln(`M${x},${y1}V${y2-16}`,w,c)+D(`M${x-14},${y2-20}L${x},${y2}L${x+14},${y2-20}Z`,c,2,c);
// abaküs
const AF=[C.kir,C.mav,C.sar,C.yes,C.mor];
function abakus(ad,n,o={}){const g=o.g||190,w=g*ad.length+60,x0=40,H=420,s0=o.fr||AF;let s=R(x0-10,H,w,46,o.taban||C.kah,10,4);ad.forEach((a,i)=>{const x=x0+20+g*(i+.5);s+=R(x-6,50,12,H-50,'#B9BEC4',6);for(let j=0;j<n[i];j++)s+=E(x,H-19-j*36,44,18,s0[i])+ln(`M${x-26},${H-24-j*36}q8,-6 20,-7`,3,'#fff');s+=T(x,H+94,a,32)});return[w+60,H+120,s]}
const tablo=(x,y,cw,rh,rows,o={})=>{const W=cw.reduce((a,b)=>a+b,0),H=rh*rows.length;let s=R(x,y,W,H,'#fff',6,4)+R(x,y,W,rh,o.f||'#FBE3A0',6,4);rows.forEach((r,j)=>{let cx=x;if(j)s+=ln(`M${x},${y+rh*j}H${x+W}`,3);r.forEach((c,i)=>{s+=typeof c=='function'?c(cx+cw[i]/2,y+rh*(j+.5)):T(cx+cw[i]/2,y+rh*(j+.5)+(o.s||32)*.36,c,o.s||32);cx+=cw[i]})});let cx=x;cw.slice(0,-1).forEach(q=>{cx+=q;s+=ln(`M${cx},${y}V${y+H}`,3)});return s};
const ytahta=(w,h,f='#2F6B4F')=>R(16,16,w-32,h-56,C.kah,8,5)+R(38,38,w-76,h-100,f,3,4)+R(60,h-44,w-120,18,'#D9A25F',4,3)+R(w-250,h-62,84,20,'#8D949B',3,3)+R(w-250,h-48,84,8,'#F4F1EA',2,2.5)+R(100,h-55,58,12,'#fff',5,2.5)+R(176,h-55,40,12,C.sar,5,2.5);
const TB=(x,y,t,s,a='middle')=>T(x,y,t,s,a,'#fff');
const koli=(x,y,w,h,f='#D9A86C')=>G(x,y,1,Q.kutu(w,h,f,{bant:1,u:'#E6BE8A',y:'#BE8B50'}));
const cit=(x,y,w,h,f)=>{};
async function uret(kod,cizim){const d='/tmp/w/ciz/'+kod;fs.mkdirSync(d,{recursive:true});const sec=process.argv.slice(2);await Q.basla(async()=>{const p=global.pg;await p.setViewportSize({width:1200,height:1000});let defs;
 for(const [ad,[w,h,s]] of Object.entries(cizim)){if(sec.length&&!sec.includes(ad))continue;if(/undefined|NaN/.test(s))console.log('BOZUK',kod,ad);
  defs=Q.defs();await p.setContent(`<style>*{margin:0}body{background:#fff}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>${defs}</defs>${s}</svg>`);
  const u=await p.evaluate(([w,h])=>{const t=[...document.querySelectorAll('text')].map(e=>({t:e.textContent,r:e.getBoundingClientRect(),f:+e.getAttribute('font-size')*e.getScreenCTM().a}));const o=[];t.forEach((a,i)=>{if(a.r.left<6||a.r.right>w-6||a.r.top<0||a.r.bottom>h)o.push('TASMA '+a.t);if(a.f<24&&Math.abs(a.f)>1)o.push('KUCUK '+a.t+' '+a.f.toFixed(0));t.slice(i+1).forEach(b=>{const m=a.r.height*.2;if(a.r.left<b.r.right-2&&b.r.left<a.r.right-2&&a.r.top+m<b.r.bottom-m&&b.r.top+m<a.r.bottom-m)o.push('BINME '+a.t+' | '+b.t)})});return o},[w,h]);if(u.length)console.log(kod,ad,u);
  await (await p.$('svg')).screenshot({path:`${d}/${kod}_${ad}_y.png`})}})}
module.exports={...Q,rot,bos,balon,ayrac,kareli,cizgili,halka,kalem,cuval,ok,oka,abakus,tablo,ytahta,TB,koli,uret,fs};
