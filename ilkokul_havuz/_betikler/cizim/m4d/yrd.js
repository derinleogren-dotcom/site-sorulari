const g=require('./base.js');const{K,C,R,O,E,D,G,T,ln,pat,tw,N,A,M,N2,ek,rot}=g;
// satırlı pano. o: s yazı, f zemin, c çerçeve, ay ayak uzunluğu, bas başlık, a hizalama, t=açık/koyu
const pano=(x,y,w,h,L,o={})=>{const s=o.s||34,hb=o.bas?s*1.9:0,ic=h-32-hb,q=ic/L.length,koyu=o.koyu;return(o.ay?R(x+w*.16,y+h-4,18,o.ay,'#8A5A2B')+R(x+w*.84-18,y+h-4,18,o.ay,'#8A5A2B'):'')+R(x,y,w,h,o.c||C.kah,10,4)+R(x+13,y+13,w-26,h-26,o.f||'#FFFDF3',4,2.5)+(o.bas?R(x+13,y+13,w-26,hb,o.bf||C.mav,4,2.5)+T(x+w/2,y+13+hb/2+s*.36,o.bas,s,'middle',o.bc||'#fff'):'')+L.map((l,i)=>(i&&!o.ciz?ln(`M${x+34},${y+16+hb+q*i}H${x+w-34}`,2,koyu?'#7fa594':'#D5CDB8'):'')+T(o.a=='start'?x+(o.px||40):x+w/2,y+16+hb+q*(i+.5)+s*.36,l,s,o.a||'middle',koyu?'#fff':'#222')).join('')};
const zem=(w,y,h,f='#CFE6B8')=>R(-5,y,w+10,h+10,f);
const gok=(w,h,f='#E4F2FA')=>R(-5,-5,w+10,h+5,f,0,0);
const blt=(x,y,s=1)=>G(x,y,s,ek.bulut(0,0,1));
const gns=(x,y,s=1)=>G(x,y,s,A.gunes());
// kareli kâğıt, alt alta işlem
const kareli=(x,y,nx,ny,k,ic='')=>{let s=R(x,y,nx*k,ny*k,'#fff',0,0);for(let i=0;i<=nx;i++)s+=ln(`M${x+i*k},${y}V${y+ny*k}`,1.6,'#A9CBE8');for(let i=0;i<=ny;i++)s+=ln(`M${x},${y+i*k}H${x+nx*k}`,1.6,'#A9CBE8');return s+R(x,y,nx*k,ny*k,'none',4,3.5)+ic};
// tablo: ws sütun genişlikleri
const tbl=(x,y,ws,h,rows,o={})=>{const s=o.s||32;let b='';rows.forEach((r,j)=>{let X=x;r.forEach((c,i)=>{const hd=j==0;b+=R(X,y+j*h,ws[i],h,hd?(o.hd||'#CFE3F5'):i==0?(o.sol||'#FBF3DF'):'#fff',0,3);b+=typeof c=='string'?T(X+ws[i]/2,y+j*h+h/2+s*.36,c,s,'middle','#222',hd||i==0?700:400):c?c(X,y+j*h,ws[i],h):'';X+=ws[i]})});return b+R(x,y,ws.reduce((a,c)=>a+c),h*rows.length,'none',0,5)};
const yz=(k,ad,s=32)=>(x,y,w,h)=>g.yuz(x+h*.55,y+h/2,h*.41,g.F[k])+T(x+h*1.1,y+h/2+s*.36,ad,s,'start');
const ikn=(i,k,t,s=32)=>(x,y,w,h)=>G(x+h*.6,y+h/2,k,i)+T(x+h*1.2,y+h/2+s*.36,t,s,'start');
// kavanoz taban ortası 0,0, h~230
const kav=(f,des,t)=>{const p=des,r=[];for(let j=0;j<5;j++)for(let i=0;i<5-(j%2);i++)r.push([-60+i*30+(j%2)*15,-22-j*27]);return D('M-84,0Q-96,0 -96,-14V-160Q-96,-186 -70,-192H70Q96,-186 96,-160V-14Q96,0 84,0Z','#EEF8FC',4)+r.map(([x,y])=>O(x,y,14,f,2.5)+p(x,y)).join('')+R(-74,-222,148,32,'#C98F52',8)+R(-70,-112,140,58,'#fff',6)+T(0,-71,t,36)};
const cuval=(f='#D9B985')=>D('M-46,0C-62,-26 -56,-70 -30,-92L-40,-112H40L30,-92C56,-70 62,-26 46,0Z',f)+ln('M-30,-92H30',6,'#8a5a2c')+ln('M-22,-20q-10,-24 0,-44M20,-16q10,-22 2,-40',2.5,'#a88350');
const zeytin=(x,y,s=1)=>G(x,y,s,ln('M0,30Q-6,0 4,-30',4,'#4D8A40')+[[-16,8,-50],[14,0,50],[-12,-18,-40],[16,-26,35]].map(([a,b,r])=>rot(r,E(0,0,6,17,'#7F9A3B',2),a,b)).join('')+E(-8,24,9,12,'#4A5A2A',2.5)+E(12,20,9,12,'#4A5A2A',2.5));
const zagac=(x,y,s=1)=>G(x,y,s,D('M-10,0Q-22,-40 -6,-60L-30,-90L0,-72L22,-96L10,-58Q2,-30 14,0Z','#8A7355')+D('M-60,-86C-86,-110 -60,-146 -34,-138C-20,-170 34,-168 42,-140C76,-142 86,-104 58,-84C40,-66 -40,-66 -60,-86Z','#8FA86A')+[[-40,-108],[-12,-130],[18,-112],[44,-114],[-14,-94],[26,-140],[34,-90]].map(([a,b])=>E(a,b,6,8,'#4A5A2A',1.5)).join(''));
const kirik=(x,y,w,h,ic='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" fill="#fff" stroke="${K}" stroke-width="3.5" stroke-dasharray="10 8"/>`+ic;
const kesik=(d,w=4,c=K)=>D(d,'none',w,c,'stroke-dasharray="11 9"');
const okd=(x1,y1,x2,y2,c=K,w=5)=>{const a=Math.atan2(y2-y1,x2-x1),p=(l,q)=>`${x2-l*Math.cos(a)-q*Math.sin(a)},${y2-l*Math.sin(a)+q*Math.cos(a)}`;return ln(`M${x1},${y1}L${p(14,0)}`,w,c)+D(`M${x2},${y2}L${p(24,11)}L${p(24,-11)}Z`,c,1,c)};
// altta 0: yandan duran insan (kosan vb. için FIG yerine)
const kitapy=(x,y,n,w=120)=>[...Array(n)].map((_,i)=>{const o=(i*37%17)-8,f=[C.kir,C.mav,C.sar,C.yes,C.mor,C.tur][(i*5+n)%6];return R(x-w/2+o,y-(i+1)*24,w,24,f,3)+R(x+w/2+o-26,y-(i+1)*24+5,24,14,'#fff',0,1.5)+ln(`M${x-w/2+o+14},${y-(i+1)*24+3}v18`,3,'#fff')}).join('');
module.exports={...g,pano,zem,gok,blt,gns,kareli,tbl,yz,ikn,kav,cuval,zeytin,zagac,kirik,kesik,okd,kitapy};
