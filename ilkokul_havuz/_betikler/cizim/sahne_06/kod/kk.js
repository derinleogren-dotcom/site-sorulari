const n=require('./obj.js');const{K,C,st,pat,R,O,E,D,G,T,ln,sar,gen,blok,pin,rot,H}=n;const MR='#1d2b53';
const bantS=(x,y,a=-3)=>`<rect x="${x-46}" y="${y-15}" width="92" height="30" fill="#EADFB4" ${st(2)} transform="rotate(${a} ${x} ${y})"/>`;
// kart gövdesi: o.st, bas, t, ic[svg,ölçek,yükseklik], ip, imza, f, r
function kt(o,w){const s=o.s||30,rl=['defter','gunluk'].includes(o.st),lh=s*(o.lh||(rl?1.52:1.38)),pl=o.st=='gunluk'?58:o.st=='defter'?46:26,pr=24;
 const sag=o.ip=='sag',iw=sag?(o.iw||240):0,tw=w-pl-pr-iw,ps=[].concat(o.t||[]);const L=[];
 ps.forEach((q,i)=>{if(q=='---'){L.push(['cizgi']);return}const m=q.match(/^(\d\.|•) /),ind=m?gen(m[0],s,o.b||400):0;sar(m?q.slice(m[0].length):q,s,tw-ind-4,o.b||400).forEach((l,j)=>L.push([l,ind,m&&!j?m[1]:0,i&&!j]))});
 const bs=o.bs||s+3,bl=o.bas?sar(o.bas,bs,(o.bant||o.st=='gazete'?w-40:tw-(o.basY||0))):[];const gap=rl?0:(o.gap??12);
 const top=(o.st=='gunluk'||o.st=='defter'?26:o.st=='post'?30:22)+(o.ig?26:0),bh=bl.length?(rl?bl.length*lh:bl.length*bs*1.25+(o.bant||o.st=='gazete'?30:18)):0,ih0=o.ic&&!sag?(o.ic[2]||120):0,ih=rl?Math.ceil(ih0/lh)*lh:ih0,im=o.imza?s*1.5+6:0;
 const th=L.reduce((a,l)=>a+lh+(l[3]?gap:0),0);const h=Math.max(top+bh+ih+th+im+(o.dip??22),sag?(o.ic?.[2]||0)+40:0,o.minh||0);
 return{h,S:(x,y,H1=h)=>{let Z='';const f=o.f||{kart:'#fff',defter:'#FFFEF8',gunluk:'#FFFDF3',kagit:'#FFF9E6',post:'#FFFDF6',gazete:'#F7F4EC',not:'#FFF1B0',afis:'#fff',levha:'#fff'}[o.st||'kart'];
  if(o.st=='kagit')Z+=D(`M${x},${y}H${x+w-40}L${x+w},${y+40}V${y+H1}H${x}Z`,f,3.5)+D(`M${x+w-40},${y}V${y+40}H${x+w}Z`,'#E7DEC4',3);
  else if(o.st=='gazete')Z+=D(`M${x},${y}H${x+w}V${y+H1}l${-w/8},-9 ${-w/8},9 ${-w/8},-9 ${-w/8},9 ${-w/8},-9 ${-w/8},9 ${-w/8},-9 ${-w/8},9Z`,f,3.5);
  else if(o.st=='afis')Z+=R(x,y,w,H1,f,8,4)+`<rect x="${x+9}" y="${y+9}" width="${w-18}" height="${H1-18}" rx="4" fill="none" ${st(3,o.k||C.kir)}/>`;
  else if(o.st=='post'){Z+=R(x,y,w,H1,f,4,3.5)}
  else Z+=R(x,y,w,H1,f,{kart:14,defter:6,gunluk:12,not:2,levha:12}[o.st||'kart']??6,o.st=='levha'?5:3.5);
  let yy=y+top;
  if(rl){for(let k=yy+lh;k<y+H1-8;k+=lh)Z+=ln(`M${x+3},${k}H${x+w-3}`,1.8,'#B9D3E8');Z+=ln(`M${x+pl-12},${y+3}V${y+H1-3}`,2.5,'#E08A86');if(o.st=='gunluk')for(let k=y+30;k<y+H1-14;k+=46)Z+=O(x+22,k,7,'#555',0)+ln(`M${x+22},${k}C${x+2},${k-16} ${x-16},${k-4} ${x+2},${k+4}`,3.5,'#777')}
  if(o.bant)Z+=D(`M${x+2},${y+bh+top-14}V${y+14}Q${x+2},${y+2} ${x+14},${y+2}H${x+w-14}Q${x+w-2},${y+2} ${x+w-2},${y+14}V${y+bh+top-14}Z`,o.bant,0)+ln(`M${x},${y+bh+top-14}H${x+w}`,3);
  if(o.bw)Z+=bantS(x+w/2,y);if(o.ig)Z+=pin(x+w/2,y+22,o.ig);
  const cx=x+pl+(w-pl-pr-iw)/2,bx=o.bant||o.st=='gazete'?x+w/2:cx-(o.basY||0)/2;bl.forEach((q,i)=>Z+=o.sol?T(x+pl,yy+(rl?lh*(i+1)-9:bs+i*bs*1.25),q,bs,'start',o.bc||'#222'):T(bx,yy+(rl?lh*(i+1)-9:bs+i*bs*1.25),q,bs,'middle',o.bc||(rl?MR:'#222')));
  if(o.st=='gazete'&&bl.length)Z+=ln(`M${x+20},${yy+bh-20}H${x+w-20}M${x+20},${yy+bh-14}H${x+w-20}`,2.5);
  yy+=bh;const drIc=()=>{if(!o.ic)return;if(sag)Z+=G(x+w-pr-iw/2+4,o.icy?y+o.icy:y+H1/2+(o.ick||0),o.ic[1]||1,o.ic[0]);else if(o.ip=='alt')Z+=G(x+w/2,y+H1-(o.dip??22)+6-ih/2-im,o.ic[1]||1,o.ic[0]);else if(o.ip=='kose')0;else Z+=G(x+w/2,yy+ih/2-6,o.ic[1]||1,o.ic[0])};drIc();if(ih&&o.ip!='alt')yy+=ih;
  L.forEach(l=>{if(l[3])yy+=gap;yy+=lh;if(l[0]=='cizgi'){Z+=ln(`M${x+pl},${yy-6}H${x+w-pr}`,2.5,'#777');return}const bb=yy-(rl?9:lh-s*1.02);if(l[2])Z+=T(x+pl,bb,l[2],s,'start',o.tc||(rl?MR:'#222'),700);Z+=T(o.orta?cx:x+pl+l[1],bb,l[0],s,o.orta?'middle':'start',o.tc||(rl?MR:'#222'),o.b||400)});
  if(o.imza)Z+=T(x+w-pr-4,y+H1-24-(o.imy||0),o.imza,s+1,'end',MR);
  if(o.ek)Z+=o.ek(x,y,w,H1);return Z}}}
// ızgara; o.zem zemin
function iz(l,o={}){const c=o.c||l.length,W=o.W||900,m=o.m??20,g=o.g??24,ws=o.ws||Array(c).fill((W-2*m-(c-1)*g)/c);let y=o.ust??18,Z='';
 for(let a=0;a<l.length;a+=c){const q=l.slice(a,a+c).map((z,i)=>kt({s:o.s,...z},ws[i])),h=Math.max(...q.map(z=>z.h));let x=m;q.forEach((z,i)=>{const r=l[a+i].r;const S=z.S(x,y,l[a+i].oz?z.h:h);Z+=r?`<g transform="rotate(${r} ${x+ws[i]/2} ${y+h/2})">${S}</g>`:S;x+=ws[i]+g});y+=h+(o.gy??28)}
 y+=(o.alt??18)-(o.gy??28);if(o.altS){Z+=G(W/2,y+o.altS[1]/2,1,o.altS[0]);y+=o.altS[1]}
 const zm={mantar:R(6,6,W-12,y-12,C.kah,10,4)+R(24,24,W-48,y-48,pat('nokta','#E3C08C','#D3AC74',26),4,2.5),ahsap:R(6,6,W-12,y-12,'#E2BE8C',10,4)+[1,2,3].map(i=>ln(`M8,${y*i/4}H${W-8}`,2.5,'#C49A62')).join(''),yok:''};
 return[W,Math.ceil(y),(o.zem?(zm[o.zem]??o.zem(W,y)):'')+Z]}
module.exports={...n,MR,kt,iz,bantS};
