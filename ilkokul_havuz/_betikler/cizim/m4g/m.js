const g=require('./k.js');const {K,C,R,O,E,D,G,T,ln,pat,tw}=g;
const A={kir:'#F8D0CC',mav:'#D3E6F6',sar:'#FDEFBA',yes:'#D8EECB',tur:'#FBDDC0',mor:'#E6DAF2',gri:'#ECEFF1'};
const tc=(x,y,t,s=32,c='#222',a='middle')=>T(x,y+s*.36,t,s,a,c);
const rot=(x,y,a,s,c)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${s})">${c}</g>`;
const rep=(n,f)=>[...Array(n)].map((_,i)=>f(i)).join('');
const bg=(w,h,f)=>R(0,0,w,h,f,0,0);
// 26x tek satır düz yazı: genişliği ölç
const cok=(x,y,ls,s=32,lh=1.4,a='middle')=>ls.map((l,i)=>tc(x,y+(i-(ls.length-1)/2)*s*lh,l,s,'#222',a)).join('');
// tablo
const tb=(x,y,ws,h,rows,o={})=>{const W=ws.reduce((a,b)=>a+b,0);let s=R(x,y,W,h*rows.length,'#fff',0,3)+R(x,y,W,h,o.f||A.mav,0,3);rows.forEach((r,i)=>{let X=x;r.forEach((t,j)=>{s+=tc(X+ws[j]/2,y+h*(i+.5),t,o.s||34);X+=ws[j]});if(i)s+=ln(`M${x},${y+h*i}H${x+W}`,3)});let X=x;ws.slice(0,-1).forEach(w=>{X+=w;s+=ln(`M${X},${y}V${y+h*rows.length}`,3)});return s};
// kareli zemin
const kareli=(x,y,w,h,k=30,c='#BFD9EC')=>R(x,y,w,h,'#FFFEFA',8,0)+rep(Math.floor((w-1)/k),i=>ln(`M${x+(i+1)*k},${y}V${y+h}`,1.4,c))+rep(Math.floor((h-1)/k),i=>ln(`M${x},${y+(i+1)*k}H${x+w}`,1.4,c))+R(x,y,w,h,'none',8,3);
// uzun bölme: x,y ilk rakamın merkezi; k sütun, r satır
const bolme=(x,y,k,r,s,o)=>{const c=o.c||'#222';const yaz=(t,cl,rw)=>[...t].map((q,i)=>tc(x+(cl+i)*k,y+rw*r,q,s,c)).join('');const n=o.a.length;let z=yaz(o.a,0,0);const bx=x+(n-.5)*k+k*.35;
 z+=ln(`M${bx},${y-r*.5}V${y+r*(o.boy||1.5)}`,4,c)+ln(`M${bx},${y+r*.5}H${bx+k*(o.w||3.2)}`,4,c);
 z+=[...o.b].map((q,i)=>tc(bx+k*(.75+i),y,q,s,c)).join('')+[...o.q].map((q,i)=>tc(bx+k*(.75+i),y+r,q,s,c)).join('');
 for(const [t,cl,rw,m] of o.s){z+=yaz(t,cl,rw);if(m)z+=ln(`M${x+(cl-1)*k-9},${y+rw*r}h18`,4,c)+ln(`M${x+(cl-1)*k-12},${y+(rw+.5)*r}H${x+(cl+t.length-.4)*k}`,3.5,c)}return z};
const tahta=(w,h)=>R(8,8,w-16,h-16,C.kah,8,4)+R(28,28,w-56,h-70,'#2F6B4F',3,3)+R(w*.68,h-42,70,13,'#fff',3,2.5)+R(w*.68+84,h-42,48,13,'#F5C842',3,2.5)+R(70,h-48,96,20,'#444',4,2.5);
// iki farklı kart biçimi
const kb=(tip,x,y,w,h,f)=>({0:()=>R(x-w/2,y-h/2,w,h,f,22,4),1:()=>D(`M${x-w/2+34},${y-h/2}H${x+w/2-34}L${x+w/2},${y}L${x+w/2-34},${y+h/2}H${x-w/2+34}L${x-w/2},${y}Z`,f,4),
 2:()=>D(`M${x-w/2},${y-h/2}H${x+w/2}V${y-20}a20,20 0 0 0 0,40V${y+h/2}H${x-w/2}V${y+20}a20,20 0 0 0 0,-40Z`,f,4),3:()=>E(x,y,w/2,h/2,f,4),
 4:()=>D(`M${x-w/2},${y-h/2}H${x+w/2-36}L${x+w/2},${y-h/2+36}V${y+h/2}H${x-w/2}Z`,f,4)+D(`M${x+w/2-36},${y-h/2}V${y-h/2+36}H${x+w/2}`,'#fff',3)})[tip]();
const buyutec=(x,y,s=1,a=0)=>rot(x,y,a,s,R(-9,54,18,86,C.kah,7,4)+O(0,0,56,'#E3F2FB',4)+O(0,0,50,'none',0,`stroke="${C.mav}" stroke-width="9"`)+O(0,0,56,'none',3)+ln('M-28,-14Q-22,-30 -8,-32',5,'#fff'));
const kalem=(x,y,s=1,a=0)=>rot(x,y,a,s,g.N.kalem);
const klc=(x,y,s,a,f=C.sar)=>rot(x,y,a,s,R(-9,-70,18,110,f,0)+ln('M-3,-70V40M3,-70V40',1.6)+D('M-9,40L0,66L9,40Z','#F2D6A8')+D('M-3.5,56L0,66L3.5,56Z','#222',0)+R(-9,-84,18,15,'#E58D9B',4)+R(-9,-74,18,7,'#B9BEC4',0,2));
// üstten ağaç
const agu=(x,y,r,f=C.yes)=>G(x,y,r/40,D(rep(9,i=>{const a=i*40/57.3,b=(i+1)*40/57.3;return `${i?'':`M${34*Math.cos(a)},${34*Math.sin(a)}`}A13,13 0 0 1 ${34*Math.cos(b)},${34*Math.sin(b)}`})+'Z',f,3));
// şekil grafiği
const sg=(bas,rows,ic,o={})=>{const lw=o.lw||190,k=o.k||80,h=o.h||104,n=Math.max(...rows.map(r=>r[1])),x=30,w=lw+k*n+40,y=84,H=h*rows.length;let s=tc((x*2+w)/2,44,bas,38)+R(x,y,w,H,'#fff',10,4)+D(`M${x+2},${y+2}H${x+lw}V${y+H-2}H${x+2}Z`,o.f||A.mav,0);
 rows.forEach((r,i)=>{if(i)s+=ln(`M${x},${y+i*h}H${x+w}`,3);s+=tc(x+lw/2,y+h*(i+.5),r[0],o.s||32)+rep(r[1],j=>G(x+lw+20+k*(j+.5),y+h*(i+.5),o.z||.7,ic))});
 s+=ln(`M${x+lw},${y}V${y+H}`,3)+R(x,y,w,H,'none',10,4);const ay=y+H+26;s+=o.alt?o.alt(x,ay,w):R(x,ay,G0(o.key)+130,78,A.sar,12,3)+G(x+50,ay+39,(o.z||.7)*.85,ic)+tc(x+98,ay+39,o.key,32,'#222','start');return[x*2+w,ay+(o.ah||78)+24,s]};
const G0=t=>tw(t,32);
module.exports={...g,A,tc,rot,rep,bg,cok,tb,kareli,bolme,tahta,kb,buyutec,kalemx:kalem,klc,agu,sg,uret:async(kod,X)=>{for(const[k,v]of Object.entries(X))if(/undefined|NaN/.test(v[2])||!(v[0]>0&&v[1]>0))console.log('BOZUK',k);return g.uret(kod,X)}};
