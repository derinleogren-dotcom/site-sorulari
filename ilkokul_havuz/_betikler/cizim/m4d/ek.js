const Q=require('./og.js');const{K,C,pat,R,O,E,D,G,T,poly,yildiz,N,ln,spiral,B}=Q;
const rad=a=>a*Math.PI/180;
const AK='#1b1b1b',YK='#2468C4';
// sekil: daire kare sekiz kol ; o.rakam: 'hepsi'|'dort'; o.kol:0 kolsuz; o.yelk:0 yelkovansız; o.akrep: açı ver
function clk(x,y,r,h,m,o={}){let s='';const cer=o.cer||C.mav,z=o.z||'#fff',q=r+r*.13;
 const s8=k=>poly([...Array(8)].map((_,i)=>[x+k*1.09*Math.cos(rad(22.5+45*i)),y+k*1.09*Math.sin(rad(22.5+45*i))]));
 if(o.sekil=='kare')s+=R(x-q,y-q,2*q,2*q,cer,o.kr??16,4)+R(x-r,y-r,2*r,2*r,z,8,3);
 else if(o.sekil=='sekiz')s+=D(s8(q),cer,4)+D(s8(r),z,3);
 else if(o.sekil=='kol'){s+=D(`M${x-r*.55},${y-r}L${x-r*.45},${y-r*2.05}Q${x},${y-r*2.2} ${x+r*.45},${y-r*2.05}L${x+r*.55},${y-r}Z`,cer,4)+D(`M${x-r*.55},${y+r}L${x-r*.45},${y+r*2.05}Q${x},${y+r*2.2} ${x+r*.45},${y+r*2.05}L${x+r*.55},${y+r}Z`,cer,4)+[1.45,1.65,1.85].map(k=>O(x,y+r*k,r*.045,'#fff',2)).join('')+R(x+q-4,y-r*.12,r*.2,r*.24,'#8D949B',4,3)+O(x,y,q,'#C9CED3',4)+O(x,y,r,z,3)}
 else s+=O(x,y,q,cer,4)+(o.halka?O(x,y,r*1.065,'none',0,`stroke="${o.halka}" stroke-width="${r*.045}"`):'')+O(x,y,r,z,3);
 const t=(a,k1,k2,w)=>ln(`M${x+r*k1*Math.sin(rad(a))},${y-r*k1*Math.cos(rad(a))}L${x+r*k2*Math.sin(rad(a))},${y-r*k2*Math.cos(rad(a))}`,w);
 if(o.rakam=='dort'){for(let i=1;i<=12;i++)if(i%3)s+=t(i*30,.74,.92,7)}
 else for(let i=1;i<=60;i++)s+=t(i*6,i%5?.95:.91,.985,i%5?1.4:3.4);
 const rn=[C.kir,'#2F7D3B','#2468C4','#B5651D',C.mor];
 for(let i=1;i<=12;i++){if(o.rakam=='dort'&&i%3)continue;const a=rad(i*30),b=o.rs||.24;s+=T((x+r*.755*Math.sin(a)).toFixed(1),(y-r*.755*Math.cos(a)+r*b*.36).toFixed(1),i,r*b,'middle',o.renkli?rn[i%5]:'#222')}
 const kol=(a,l,w,c)=>ln(`M${x-r*.03*Math.sin(rad(a))},${y+r*.03*Math.cos(rad(a))}L${x+r*l*Math.sin(rad(a))},${y-r*l*Math.cos(rad(a))}`,w,c);
 if(o.kol!==0){s+=kol(o.akrep??((h%12)*30+m/2),.4,r*.095,AK);if(o.yelk!==0)s+=kol(m*6,.6,r*.05,YK)}
 return s+O(x,y,r*.065,AK,0)}
const SG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abfgcd'};
function seg(x,y,h,t,c='#1d2b1d'){ // (x,y) merkez
 const w=h*.52,k=h*.14,g=h*.2;const W=[...t].reduce((a,q)=>a+(q==':'?k:q=='1'?w*.5:w)+g,-g);let cx=x-W/2,s='';const y0=y-h/2,m=h/2;
 for(const q of t){if(q==':'){s+=R(cx,y0+h*.27,k,k,c,1,0)+R(cx,y0+h*.63,k,k,c,1,0);cx+=k+g;continue}
  if(q=='#'){cx+=3;s+=`<rect x="${cx}" y="${y0-5}" width="${w+2}" height="${h+10}" rx="4" fill="#fff" stroke="#222" stroke-width="4" stroke-dasharray="9 6"/>`;cx+=w+g+5;continue}
  if(q=='1'){const a=cx+w*.25,ee=k*.1,v=(b1,b2)=>D(`M${a},${b1}L${a+k/2},${b1+k/2}V${b2-k/2}L${a},${b2}L${a-k/2},${b2-k/2}V${b1+k/2}Z`,c,0);s+=v(y0+k/2+ee,y0+m-ee)+v(y0+m+ee,y0+h-k/2-ee);cx+=w*.5+g;continue}
  const e=k*.1,H=(b)=>{const x1=cx+k/2+e,x2=cx+w-k/2-e;return D(`M${x1},${b}L${x1+k/2},${b-k/2}H${x2-k/2}L${x2},${b}L${x2-k/2},${b+k/2}H${x1+k/2}Z`,c,0)},V=(a,b1,b2)=>{b1+=e;b2-=e;return D(`M${a},${b1}L${a+k/2},${b1+k/2}V${b2-k/2}L${a},${b2}L${a-k/2},${b2-k/2}V${b1+k/2}Z`,c,0)};
  const A=cx+k/2,Bx=cx+w-k/2,t0=y0+k/2,t1=y0+m,t2=y0+h-k/2,p={a:H(t0),g:H(t1),d:H(t2),f:V(A,t0,t1),b:V(Bx,t0,t1),e:V(A,t1,t2),c:V(Bx,t1,t2)};
  for(const i of SG[q])s+=p[i];cx+=w+g}return s}
const ekran=(x,y,w,h,t,sh)=>R(x-w/2,y-h/2,w,h,'#DCEBCF',8,3.5)+seg(x,y,sh||h*.62,t);
const dig=(x,y,w,h,t,f=C.mav)=>R(x-w/2+18,y+h/2-6,30,18,'#555',4)+R(x+w/2-48,y+h/2-6,30,18,'#555',4)+R(x-w/2,y-h/2,w,h,f,20,4)+R(x-26,y-h/2-13,52,14,'#555',5)+ekran(x,y,w-44,h-44,t);
// bilet: yanları yarım daire çentikli
function bilet(x,y,w,h,f,o={}){const n=Math.floor(h/30),q=h/n,r=q*.28;let d=`M${x},${y}H${x+w}`;for(let i=0;i<n;i++)d+=`V${y+i*q+q/2-r}A${r},${r} 0 0 0 ${x+w},${y+i*q+q/2+r}`;d+=`V${y+h}H${x}`;for(let i=n-1;i>=0;i--)d+=`V${y+i*q+q/2+r}A${r},${r} 0 0 0 ${x},${y+i*q+q/2-r}`;return D(d+'Z',f,4)}
const gunes=(x,y,r,f=C.sar)=>[...Array(12)].map((_,i)=>ln(`M${x+r*1.25*Math.cos(rad(i*30))},${y+r*1.25*Math.sin(rad(i*30))}L${x+r*1.6*Math.cos(rad(i*30))},${y+r*1.6*Math.sin(rad(i*30))}`,5,'#C99700')).join('')+O(x,y,r,f,3.5);
const ay=(x,y,s=1)=>G(x,y,s,D('M12,-40A42,42 0 1 0 40,18A34,34 0 0 1 12,-40Z','#FBE68A',3));
const bulut=(x,y,s=1)=>G(x,y,s,D('M-50,16C-70,14 -68,-12 -46,-12C-44,-34 -10,-38 -2,-20C10,-34 38,-26 36,-8C56,-10 60,16 40,16Z','#fff',3));
const dalga=(x,y,w,n=1,c='#fff')=>[...Array(n)].map((_,j)=>{let d=`M${x+(j%2)*22},${y+j*24}`;for(let i=0;i<Math.floor((w-(j%2)*22)/44);i++)d+='q11,-12 22,0t22,0';return ln(d,4,c)}).join('');
const tavuk=(x,y,s=1,f='#F5EFE3',yon=1)=>`<g transform="translate(${x},${y}) scale(${s*yon},${s})">`+ln('M-10,34V56M-20,58H0M10,34V56M0,58H20',4.5,'#C97B1C')+D('M-52,-34C-40,-30 -30,-20 -20,-10C-6,-8 14,-12 20,-46C22,-66 52,-66 52,-42C54,0 46,38 4,38C-34,38 -50,10 -52,-34Z',f)+D('M-52,-34C-62,-26 -64,-14 -58,-6C-66,-2 -62,8 -52,10C-46,16 -46,10 -44,6',f)+D('M24,-58C18,-74 30,-76 33,-66C35,-80 47,-78 45,-64C54,-70 58,-58 50,-52C42,-62 32,-62 24,-58Z',C.kir,2.5)+D('M52,-48L70,-40L52,-34Z',C.sar,2.5)+D('M50,-33Q58,-20 50,-16Q44,-22 48,-33Z',C.kir,2.5)+O(40,-46,3.6,'#222',0)+D('M-24,6Q-4,-6 16,4Q8,24 -10,22Q-22,18 -24,6Z','#D9B98A',2.5)+'</g>';
const inek=(x,y,s=1)=>G(x,y,s,ln('M-34,14V54M-20,16V54M28,16V54M42,14V54',10,K)+ln('M-34,14V52M-20,16V52M28,16V52M42,14V52',5.5,'#fff')+ln('M52,-14Q66,4 60,28',4)+D('M-40,-24H42Q56,-22 54,0V14Q50,26 36,26H-28Q-42,24 -42,8Z','#fff')+D('M-10,-24Q-14,-4 6,-4Q24,-4 20,-24Z','#444',0)+D('M54,0Q34,-2 34,14Q38,26 48,20Q54,14 54,0Z','#444',0)+D('M12,26Q14,40 24,38Q30,36 30,26Z','#F2B5B0',2.5)+D('M-44,-46Q-52,-60 -46,-66M-68,-46Q-64,-62 -74,-64','none',5)+D('M-40,-46L-24,-50L-34,-36ZM-74,-46L-88,-48L-78,-36Z','#444',2.5)+D('M-76,-48H-38L-42,-8Q-46,4 -58,4Q-70,4 -73,-8Z','#fff')+D('M-74,-14Q-58,-22 -41,-14Q-42,6 -58,6Q-72,6 -74,-14Z','#F2B5B0',2.5)+O(-67,-32,3.6,'#222',0)+O(-48,-32,3.6,'#222',0)+O(-64,-7,2.6,'#222',0)+O(-52,-7,2.6,'#222',0));
const hortum=(x,y,s=1)=>G(x,y,s,O(-8,10,38,'none',0,`stroke="${K}" stroke-width="15"`)+O(-8,10,38,'none',0,`stroke="${C.yes}" stroke-width="10"`)+O(-8,10,22,'none',0,`stroke="${K}" stroke-width="14"`)+O(-8,10,22,'none',0,`stroke="${C.yes}" stroke-width="9"`)+ln('M-8,48Q30,54 34,20Q36,-14 46,-26',15,K)+ln('M-8,48Q30,54 34,20Q36,-14 46,-26',10,C.yes)+D('M36,-20L46,-52L62,-46L54,-14Z',C.tur)+ln('M56,-58L60,-70M64,-54L76,-64M68,-46L82,-48',4,C.mav));
const tren=(x,y,s=1)=>G(x,y,s,D('M-60,-34H34Q58,-32 68,6V22H-60Z',C.kir)+R(-60,6,126,8,'#fff',0,2)+[-50,-22,6].map(a=>R(a,-24,20,20,'#DFF1FB',3,2.5)).join('')+D('M36,-24Q50,-20 56,-2H36Z','#DFF1FB',2.5)+[-42,-20,24,46].map(a=>O(a,24,10,'#444',3)+O(a,24,3,'#ddd',0)).join('')+ln('M-74,38H80',5));
const vapur=(x,y,s=1)=>G(x,y,s,R(-14,-64,20,26,C.kir)+R(-14,-56,20,7,'#fff',0,0)+R(-36,-38,72,18,'#fff',3)+R(-52,-20,102,22,'#FBF3DF',3)+[-42,-22,-2,18].map(a=>R(a,-15,13,11,'#8FD0F2',2,2.2)).join('')+D('M-70,2H70Q64,30 44,32H-48Q-66,28 -70,2Z',C.mav)+ln('M-64,14H62',4,'#fff')+ln('M4,-70q8,-10 18,-6t18,-8',4,'#999'));
const capa=(x,y,s=1,c='#2F5F9E')=>G(x,y,s,O(0,-34,9,'none',0,`stroke="${c}" stroke-width="7"`)+ln('M0,-25V36M-20,-14H20M-36,8Q-30,36 0,38Q30,36 36,8M-44,18L-36,6L-26,16M44,18L36,6L26,16',7.5,c));
const cark=null;
function takvim(o){const cw=118,ch=o.ch||82,x0=37,y0=o.bas?118:64,w=cw*7,G7=['Pzt','Sal','Çar','Per','Cum','Cmt','Paz'],rows=Math.ceil((o.ilk+o.n)/7),H=58+ch*rows;let s=R(x0-12,28,w+24,y0-28+H+14,o.renk,14,4);if(o.bas)s+=T(450,y0-26,o.bas,42,'middle',o.bc||'#fff');s+=R(x0,y0,w,H,'#fff',0,3)+R(x0,y0,w,58,'#EEF1F4',0,3);
 G7.forEach((g,i)=>{s+=T(x0+cw*(i+.5),y0+40,g,29)});for(let i=1;i<7;i++)s+=ln(`M${x0+cw*i},${y0}V${y0+H}`,2.5);for(let j=0;j<rows;j++)s+=ln(`M${x0},${y0+58+ch*j}H${x0+w}`,2.5);
 for(let d=1;d<=o.n;d++){const i=o.ilk+d-1,c=i%7,r=Math.floor(i/7),x=x0+cw*c,y=y0+58+ch*r,m=o.im&&o.im[d];if(m)s+=T(x+29,y+ch/2+11,d,31)+m(x+85,y+ch/2);else s+=T(x+cw/2,y+ch/2+11,d,31)}
 return[900,y0+H+34,s+spiral(x0+20,20,w-40,12)]}
const maske=(x,y)=>G(x,y,.54,D('M-44,-30Q0,-14 44,-30Q48,34 0,46Q-48,34 -44,-30Z','#F3D27A')+D('M-26,-6Q-18,-16 -8,-6Q-18,2 -26,-6ZM8,-6Q18,-16 26,-6Q18,2 8,-6Z','#222',2)+D('M-24,14Q0,22 24,14Q16,36 0,36Q-16,36 -24,14Z','#222',2));
const pati=(x,y,s=1,c='#6b4a2f')=>G(x,y,s,D('M0,-4C16,-4 30,20 24,32C18,42 8,34 0,34C-8,34 -18,42 -24,32C-30,20 -16,-4 0,-4Z',c,0)+[[-32,-6,-24],[-12,-26,-8],[12,-26,8],[32,-6,24]].map(([a,b,q])=>`<g transform="translate(${a},${b}) rotate(${q})">`+E(0,0,9,13,c,0)+'</g>').join(''));
const ayak=(x,y,s=1,c=C.mor,yon=1)=>`<g transform="translate(${x},${y}) scale(${s*yon},${s})">`+D('M-14,-22C2,-34 24,-24 22,0C20,16 12,18 14,34C16,52 -10,54 -14,36C-18,16 -28,-10 -14,-22Z',c,2.5)+[[-20,-36,8.5],[-5,-44,6.5],[8,-43,6],[19,-38,5.5],[28,-30,5]].map(a=>O(...a,c,2.5)).join('')+'</g>';
const mikro=(x,y,w,h,ic)=>R(x+30,y+h-4,40,16,'#444',3)+R(x+w-70,y+h-4,40,16,'#444',3)+R(x,y,w,h,'#D7DCE1',14,4)+R(x+20,y+22,w*.46,h-44,'#5B6670',10,3.5)+ln(`M${x+50},${y+h*.45}l36,-38M${x+66},${y+h*.6}l60,-64`,5,'#9FB0BC')+R(x+w*.46+32,y+34,12,h-68,'#8D949B',5,3)+ic;
const kare12=null;
const gezegen=(x,y,s=1)=>G(x,y,s,O(0,0,36,C.tur)+ln('M-33,-12Q0,-4 33,-13M-35,8Q0,18 35,7',4,'#B5601D')+'<g transform="rotate(-18)">'+D('M-34,-6C-74,2 -66,20 0,16C66,12 74,-8 34,-10','none',9,K)+D('M-34,-6C-74,2 -66,20 0,16C66,12 74,-8 34,-10','none',4.5,C.sar)+'</g>');
module.exports={...Q,clk,seg,ekran,dig,bilet,gunes,ay,bulut,dalga,tavuk,inek,hortum,tren,vapur,capa,takvim,maske,pati,ayak,mikro,gezegen,rad};
