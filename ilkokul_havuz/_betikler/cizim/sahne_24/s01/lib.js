const K='#3a3a3a';let n=0;
const C={ten:'#F6CFA9',ten2:'#EDBE93',kah:'#B07A45',kes:'#7A4B2A',koyu:'#3B2C26',kir:'#D9483F',mav:'#4A8CCB',sar:'#F6C945',yes:'#5FA855',tur:'#F08C36',mor:'#8F6BB8',pem:'#F19BB5',gri:'#B4BBC2',kot:'#4D6FA3',cim:'#A9D486',gok:'#CDE9F7',krem:'#FBF1DA',ahsap:'#D9A869',su:'#6FB7DF'};
const hex=c=>{c=c.replace('#','');if(c.length==3)c=[...c].map(a=>a+a).join('');return[0,2,4].map(i=>parseInt(c.substr(i,2),16))};
const dark=(c,k=.82)=>c[0]!='#'?c:'#'+hex(c).map(v=>Math.round(v*k).toString(16).padStart(2,'0')).join('');
const st=(w,c=K)=>`stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
const D=(d,f='none',w=2.6,c=K)=>`<path d="${d}" fill="${f}" ${w?st(w,c):''}/>`;
const L=(d,w=2.6,c=K)=>D(d,'none',w,c);
const rp=(x,y,w,h,r=0)=>r?`M${x+r},${y}H${x+w-r}Q${x+w},${y} ${x+w},${y+r}V${y+h-r}Q${x+w},${y+h} ${x+w-r},${y+h}H${x+r}Q${x},${y+h} ${x},${y+h-r}V${y+r}Q${x},${y} ${x+r},${y}Z`:`M${x},${y}H${x+w}V${y+h}H${x}Z`;
const ep=(x,y,a,b=a)=>`M${x-a},${y}A${a},${b} 0 1 1 ${x+a},${y}A${a},${b} 0 1 1 ${x-a},${y}Z`;
// iki tonlu biçim
const B=(d,f,o={})=>{const i='b'+(++n),w=o.w??2.6;return `<clipPath id="${i}"><path d="${d}"/></clipPath><path d="${d}" fill="${o.k||dark(f)}"/><g clip-path="url(#${i})"><path d="${d}" fill="${f}" transform="translate(${-(o.dx??7)},${-(o.dy??4)})"/>${o.ic||''}</g>`+(w?D(d,'none',w,o.c||K):'')};
const BR=(x,y,w,h,f,r=0,o)=>B(rp(x,y,w,h,r),f,o),BE=(x,y,a,b,f,o)=>B(ep(x,y,a,b),f,o);
const R=(x,y,w,h,f,r=0,s=2.6,c)=>D(rp(x,y,w,h,r),f,s,c),O=(x,y,a,b,f,s=2.6,c)=>D(ep(x,y,a,b),f,s,c);
const G=(x,y,s,c,r=0,sx=1)=>`<g transform="translate(${x},${y}) rotate(${r}) scale(${s*sx},${s})">${c}</g>`;
const clip=(d,c)=>{const i='c'+(++n);return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})">${c}</g>`};
const T=(x,y,t,s=30)=>`<text x="${x}" y="${y}" font-size="${s}" text-anchor="middle" font-weight="700" fill="#222" font-family="DejaVu Sans">${t}</text>`;
const pan=(x,y,w,h,c,r=10)=>clip(rp(x,y,w,h,r),`<g transform="translate(${x},${y})">${c}</g>`)+R(x,y,w,h,'none',r,3.4);
// rasgele ama sabit
const rnd=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const limb=(p,w,f)=>{const d='M'+p.map(q=>q.join(',')).join('L');return L(d,w+5,K)+L(d,w,dark(f))+`<g transform="translate(${-w*.14},${-w*.05})">${L(d,w*.7,f)}</g>`};
const ik=(S,H,a,b,s)=>{let dx=H[0]-S[0],dy=H[1]-S[1],d=Math.hypot(dx,dy)||1;if(d>=a+b){return[S[0]+dx*a/(a+b),S[1]+dy*a/(a+b)]}d=Math.max(d,Math.abs(a-b)+1);const t=Math.atan2(dy,dx),k=Math.acos((a*a+d*d-b*b)/(2*a*d));return[S[0]+a*Math.cos(t+s*k),S[1]+a*Math.sin(t+s*k)]};
function kafa(o){const y=o.yon||0,h=o.sac||C.koyu,s=o.stil||'kisa',t=o.ten||C.ten,H=(d,q)=>B(d,h,{dx:5,dy:3,...q}),q=y<0?-1:1;let a='',b='';
 const bulut=(r,m,rr,cy=0,a0=0,a1=360)=>{let z='';for(let i=0;i<=m;i++){const A=(a0+(a1-a0)*i/m)*Math.PI/180,x=r*Math.cos(A),Y=cy+r*1.02*Math.sin(A);z+=(i?`A${rr},${rr} 0 0 1 `:'M')+x.toFixed(1)+','+Y.toFixed(1)}return z};
 // arka saç
 if(s=='uzun')a+=H('M-41,-10C-50,-62 50,-62 41,-10C44,30 50,62 46,82Q0,94 -46,82C-50,62 -44,30 -41,-10Z');
 if(s=='dalgali')a+=H('M-41,-10C-50,-62 50,-62 41,-10C54,8 44,22 54,38C62,56 50,66 54,82C30,94 -30,94 -54,82C-50,66 -62,56 -54,38C-44,22 -54,8 -41,-10Z');
 if(s=='kut')a+=H('M-42,-10C-50,-62 50,-62 42,-10C46,10 50,26 46,38Q0,50 -46,38C-50,26 -46,10 -42,-10Z');
 if(s=='kivir')a+=H(bulut(50,13,13,2)+'Z');
 if(s=='at'&&!o.arka)a+=H(`M${-q*18},-46C${-q*70},-70 ${-q*82},-10 ${-q*62},34C${-q*56},44 ${-q*50},38 ${-q*52},28C${-q*44},0 ${-q*40},-14 ${-q*26},-20Z`)+B(ep(-q*32,-36,8,10),o.toka||C.kir);
 if(s=='topuz')a+=H(ep(0,-54,17,15));
 if(o.arka){b+=B('M-37,0C-40,-54 40,-54 37,0C38,26 20,40 0,40C-20,40 -38,26 -37,0Z',h);
  if(s=='at')b+=H('M-12,-30C-30,-10 -22,50 -4,82C14,56 28,-8 12,-30Z',{dx:9})+B(rp(-13,-36,26,11,5),o.toka||C.kir);
  if(s=='kisa')b=O(-37,4,7,10,t)+O(37,4,7,10,t)+b;if(s=='uzun'||s=='dalgali')b+=a;if(s=='kut')b=H('M-42,-10C-50,-62 50,-62 42,-10C46,10 52,28 48,42Q0,54 -48,42C-52,28 -46,10 -42,-10Z')+L('M-20,-40Q-26,0 -24,44M0,-46V46M20,-40Q26,0 24,44',2,dark(h,.6));if(s=='orgu')b+=L('M0,-44V36',2);if(s=='kivir')b+=a}
 else{
 if(y<.55)b+=B(ep(-36,5,7,10),t,{dx:2,dy:2});if(y>-.55)b+=B(ep(36,5,7,10),t,{dx:3,dy:2});
 b+=B('M-36,-6C-38,-50 38,-50 36,-6C37,22 20,40 0,40C-20,40 -37,22 -36,-6Z',t,{dx:4,dy:3,k:dark(t,.9)});
 const f=y*11;const ey=4;
 for(const k of[-1,1]){const x=k*14+f;b+=O(x+k*7,17,6.5,4,'#F3AE93',0);
  if(o.goz=='kapali')b+=L(`M${x-6},${ey}Q${x},${ey+6} ${x+6},${ey}`,2.8);else if(o.goz=='kis')b+=L(`M${x-6},${ey-1}Q${x},${ey+4} ${x+6},${ey-1}M${x-7},${ey-5}L${x+7},${ey-4}`,2.6);
  else b+=O(x,ey,4.4,5.8,'#26211f',0)+O(x+1.5,ey-2,1.6,1.8,'#fff',0);
  b+=L(`M${x-6},${-9+(o.kas||0)*k*-1}Q${x},${-13-(o.saskin?4:0)} ${x+6},${-9+(o.kas||0)*k}`,2.6,dark(h,.8))}
 b+=L(`M${f*1.3-2},13Q${f*1.3+q*4},16 ${f*1.3},18`,2.2,dark(t,.62));
 if(o.cil)for(const k of[-1,1])b+=[[0,0],[5,3],[-5,3],[1,6]].map(p=>O(k*20+f+p[0],12+p[1],1.5,1.5,'#A9622F',0)).join('');
 const m=o.agiz||'gul';b+=m=='o'?O(f,27,5,6,'#A8413A',2):m=='duz'?L(`M${f-7},26H${f+7}`,2.6):m=='uz'?L(`M${f-8},29Q${f},22 ${f+8},29`,2.6):m=='ac'?D(`M${f-11},22Q${f},24 ${f+11},22Q${f},40 ${f-11},22Z`,'#A8413A',2.2):L(`M${f-10},23Q${f},33 ${f+10},23`,2.6);
 if(o.sakal)b+=B(`M-37,-2C-38,50 -12,48 0,48C12,48 38,50 37,-2C32,12 24,16 ${f+13},17Q${f},12 ${f-13},17C-24,16 -32,12 -37,-2Z`,h,{dx:4})+D(`M${f-8},25Q${f},33 ${f+8},25Z`,'#fff',2);
 if(o.biyik)b+=B(`M${f-17},24Q${f-8},14 ${f},19Q${f+8},14 ${f+17},24Q${f+8},26 ${f},23Q${f-8},26 ${f-17},24Z`,h,{dx:2,dy:1,w:2});
 // ön saç
 if(s=='kivir')b+=H('M-40,4A11,11 0 0 1 -42,-16A12,12 0 0 1 -32,-36A13,13 0 0 1 -12,-48A13,13 0 0 1 12,-48A13,13 0 0 1 32,-36A12,12 0 0 1 42,-16A11,11 0 0 1 40,4C36,-2 34,-8 31,-14A9,9 0 0 1 16,-19A9,9 0 0 1 0,-20A9,9 0 0 1 -16,-19A9,9 0 0 1 -31,-14C-34,-8 -36,-2 -40,4Z')+L('M-24,-36q6,-6 12,0M4,-38q6,-6 12,0M-34,-22q4,-6 10,-2M24,-26q6,-4 10,2',2,dark(h,.6));
 else if(s=='kisa')b+=H(`M-39,6C-47,-50 -24,-56 -2,-56C6,-62 16,-58 14,-55C34,-54 46,-42 39,6C35,-4 34,-12 30,-20C${16+f},-15 ${8+f},-20 ${2+f},-27C${-2+f},-17 ${-16+f},-14 -24,-22C-31,-14 -34,-6 -39,6Z`);
 else if(s=='kut'||s=='uzun'&&o.kakul)b+=H('M-40,14C-48,-52 -22,-55 0,-55C22,-55 48,-52 40,14C36,4 34,-6 32,-14C14,-10 -14,-10 -32,-14C-34,-6 -36,4 -40,14Z')+L('M-14,-46Q-18,-30 -16,-13M10,-46Q12,-30 10,-13',2,dark(h,.6));
 else if(s=='seyrek')b+=H('M-39,8C-44,-20 -38,-34 -30,-38C-34,-22 -32,-10 -39,8ZM39,8C44,-20 38,-34 30,-38C34,-22 32,-10 39,8Z');
 else b+=H(`M-40,10C-48,-50 -24,-55 0,-55C24,-55 48,-50 40,10C36,-6 30,-18 ${6+f},-30C-10,-20 -32,-14 -40,10Z`)+L(`M${6+f},-30Q${4+f},-44 ${8+f},-53`,2,dark(h,.6));
 if(s=='orgu')for(const k of[-1,1])b+=[22,38,54,68].map((Y,i)=>B(ep(k*(42+i),Y,11-i,10),h,{dx:4,dy:2,w:2.4})).join('')+B(rp(k*46-6,75,12,8,3),o.toka||C.kir)+H(`M${k*46-6},83L${k*46},98L${k*46+6},83Z`);
 if(o.gozluk)b+=O(-14+f,5,12.5,12.5,'none',5,o.gozluk)+O(14+f,5,12.5,12.5,'none',5,o.gozluk)+L(`M${f-2},4H${f+2}M${f-27},3L-36,0M${f+27},3L36,0`,3.6,o.gozluk);
 }
 if(o.bere)b+=B('M-42,-14C-46,-66 46,-66 42,-14Z',o.bere)+L('M-22,-52Q-28,-34 -26,-16M0,-54V-16M22,-52Q28,-34 26,-16',2,dark(o.bere,.65))+B(rp(-45,-22,90,18,8),dark(o.bere,.88))+(o.ponpon?B(ep(0,-58,11,10),'#fff'):'');
 return [a,b]}
// kişi: ayak tabanı (x,y)
function kisi(o){const by=o.buyuk,LL=o.LL||(by?148:108),TL=by?98:78,wd=(by?68:56)*(o.en||1),up=by?50:41,lo=by?48:40,y=o.yon||0,t=o.ten||C.ten,q=y<0?-1:1;
 const hip=o.hip||[0,-LL],ln=(o.lean||0)*Math.PI/180,rt=(px,py)=>[hip[0]+px*Math.cos(ln)-py*Math.sin(ln),hip[1]+px*Math.sin(ln)+py*Math.cos(ln)];
 const us=o.ust||o.elbise||C.mav,al=o.alt||C.kot,el=o.elbise;const lw=by?28:23,aw=by?20:16;
 const ay=o.ayak||[[-13,0],[13,0]],dz=o.diz||[q,q],bac=i=>{const S=rt(i?12:-12,-4),F=[ay[i][0],ay[i][1]-9],bl=o.hip?LL/2:(LL-12)/2,KN=ik(S,F,bl,bl,-dz[i]);const pc=el?(o.corap||t):al;let z=limb([S,KN,F],el?lw-7:lw,pc);if(o.sort)z=limb([S,KN,F],lw-6,t)+limb([S,[S[0]+(KN[0]-S[0])*.75,S[1]+(KN[1]-S[1])*.75]],lw+3,al);
  const a=ay[i],ad=a[2]??(Math.abs(y)>.4?q:0),pf=o.pab||'#5B4A43';
  if(o.ciplak)z+=G(a[0],a[1],1,B(ad?'M-10,-14C6,-14 10,-8 22,-4Q26,3 16,4H-9Q-13,-4 -10,-14Z':'M-10,-12Q0,-18 10,-12L14,0Q12,5 0,5Q-12,5 -14,0Z',t),0,ad||1);
  else{if(o.bot)z+=limb([[F[0]+(KN[0]-F[0])*.55,F[1]+(KN[1]-F[1])*.55],F],lw+2,pf);z+=G(a[0],a[1],by?1.15:1,B(ad?'M-13,-18C-4,-22 6,-20 8,-14Q26,-10 28,4Q28,7 24,7H-12Q-16,7 -15,2Z':'M-13,-14Q0,-22 13,-14C18,-4 17,7 12,7H-12C-17,7 -18,-4 -13,-14Z',pf,{dx:3,dy:3})+L(ad?'M-14,2H27':'M-15,2H15',2),a[3]||0,ad||1)}return z};
 const ShL=rt(-wd/2+7,-TL+13),ShR=rt(wd/2-7,-TL+13);
 const kol=i=>{const S=i?ShR:ShL,H=(o.el||[])[i]||[S[0]+(i?12:-12),S[1]+up+lo-1.5],bd=(o.dirsek||[1,-1])[i],EB=ik(S,H,up,lo,bd);let z=limb([S,EB,H],aw,o.kisa?t:us);if(o.kisa)z+=limb([S,[S[0]+(EB[0]-S[0])*.62,S[1]+(EB[1]-S[1])*.62]],aw+5,us);
  const A=Math.atan2(H[1]-EB[1],H[0]-EB[0])*180/Math.PI,ef=o.eldiven||t;z+=G(H[0],H[1],by?1.1:.95,B('M-7,-8C2,-12 14,-9 16,-2C17,6 8,11 -6,8Z',ef,{dx:2,dy:2,w:2.4})+(i?B('M0,-7C2,-15 9,-15 9,-9Q8,-4 3,-3Z',ef,{dx:1,dy:1,w:2.2}):B('M0,7C2,15 9,15 9,9Q8,4 3,3Z',ef,{dx:1,dy:1,w:2.2})),A);return z};
 const on=o.on||[1,1];let s='';const[ha,hb]=kafa(o),hc=rt(0,-TL),HS=o.hs||1,tilt=(o.basEg||0)+(o.lean||0)*.6;const HD=c=>G(hc[0]+Math.sin(ln)*42*HS,hc[1]-45*HS,HS,c,tilt);
 const govde=el?`M${-wd/2+4},${-TL+4}Q0,${-TL-8} ${wd/2-4},${-TL+4}L${wd/2-6},${-26}L${wd/2+(o.etek??16)},${by?46:34}Q0,${by?56:44} ${-wd/2-(o.etek??16)},${by?46:34}L${-wd/2+6},-26Z`:`M${-wd/2+4},${-TL+4}Q0,${-TL-8} ${wd/2-4},${-TL+4}Q${wd/2+3},${-TL+10} ${wd/2},-20L${wd/2-1},${o.mont?22:6}H${-wd/2+1}L${-wd/2},-20Q${-wd/2-3},${-TL+10} ${-wd/2+4},${-TL+4}Z`;
 const GV=c=>G(hip[0],hip[1],1,c,o.lean||0);
 s+=o.arka?'':HD(ha);
 for(const i of[0,1])if(!on[i])s+=kol(i);
 const cant=o.canta&&!o.arka?GV(B(rp(-wd/2-12,-TL+8,wd+24,TL-4,16),o.canta)):'';s+=cant;
 if(!o.bacOn)s+=bac(q<0?1:0)+bac(q<0?0:1);
 s+=HD(''),s+=(()=>{const a=rt(0,-TL+6),b=[hc[0]+Math.sin(ln)*14,hc[1]-14];return limb([a,b],14,t)})();
 s+=GV(B(govde,el||us,{dx:9,dy:2})+(o.desen||'')+(el?L(`M${-wd/2+6},-27Q0,-20 ${wd/2-6},-27`,2.4):'')+(o.yaka?B(`M-15,${-TL}L0,${-TL+16}L15,${-TL}Q0,${-TL-7} -15,${-TL}Z`,o.yaka,{dx:3,dy:2}):o.arka?'':L(`M-13,${-TL+1}Q0,${-TL+13} 13,${-TL+1}`,2.4))+((o.mont||o.hirka)&&!o.acik?L(`M0,${-TL+8}V${el?30:o.mont?22:6}`,2.4)+[20,42,64].map(k=>O(6,-TL+k,2.6,2.6,'#fff',1.6)).join(''):'')+(o.canta&&!o.arka?L(`M${-wd/2+10},${-TL+2}Q${-wd/2+16},-40 ${-wd/2+3},-18M${wd/2-10},${-TL+2}Q${wd/2-16},-40 ${wd/2-3},-18`,8,K)+L(`M${-wd/2+10},${-TL+2}Q${-wd/2+16},-40 ${-wd/2+3},-18M${wd/2-10},${-TL+2}Q${wd/2-16},-40 ${wd/2-3},-18`,4,o.canta):'')+(o.kapus?B(`M-26,${-TL+8}Q-24,${-TL-10} 0,${-TL-8}Q24,${-TL-10} 26,${-TL+8}Q0,${-TL+24} -26,${-TL+8}Z`,dark(us,.92))+L(`M-7,${-TL+14}v14M7,${-TL+14}v14`,2.2):''));
 if(o.bacOn)s+=bac(q<0?1:0)+bac(q<0?0:1);
 if(o.araya)s+=o.araya;
 if(!o.kafaUst)s+=HD(hb);
 if(o.atki)s+=G(hc[0],hc[1],1,B('M-24,-8Q0,6 24,-8Q30,4 22,12Q0,22 -22,12Q-30,4 -24,-8Z',o.atki)+B('M6,12L24,10L28,48L10,50Z',o.atki)+L('M12,42l-2,9M18,42l0,9M24,41l3,8',2),0,q);
 if(o.arka&&o.canta)s+=GV(L(`M-10,${-TL-2}V${-TL-12}H10V${-TL-2}`,5)+B(rp(-wd/2-3,-TL+2,wd+6,TL-6,16),o.canta)+B(rp(-wd/2+6,-34,wd-12,24,6),dark(o.canta,.9))+L(`M${-wd/2-1},${-TL+30}Q0,${-TL+42} ${wd/2+1},${-TL+30}`));
 if(o.arka&&o.canta&&(o.stil=='at'))s+=HD(hb);
 if(o.elde)s+=o.elde;
 for(const i of[0,1])if(on[i])s+=kol(i);
 if(o.kafaUst)s+=HD(hb);
 if(o.ust2)s+=o.ust2;
 return G(o.x||0,o.y||0,o.s||1,s)}
const golge=(x,y,a,b=a*.16,c='rgba(60,60,60,.18)')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}"/>`;
// --- doğa
const bulut=(x,y,s=1,f='#fff')=>G(x,y,s,B('M-60,16C-84,14 -80,-16 -56,-14C-52,-40 -14,-46 -4,-26C10,-42 44,-32 42,-10C68,-14 74,16 50,16Z',f,{dx:3,dy:8,k:'#DCE7EE',w:2.2,c:'#7b8b97'}));
const gunes=(x,y,r=34)=>[...Array(12)].map((_,i)=>{const a=i*30*Math.PI/180;return L(`M${x+Math.cos(a)*(r+8)},${y+Math.sin(a)*(r+8)}L${x+Math.cos(a)*(r+20)},${y+Math.sin(a)*(r+20)}`,4,'#E8A91F')}).join('')+BE(x,y,r,r,'#FBD34D');
const agac=(x,y,s=1,o={})=>G(x,y,s,B('M-13,0C-9,-30 -10,-50 -12,-80L12,-80C10,-50 10,-30 15,0Q22,6 28,6H-26Q-18,6 -13,0Z',o.g||'#9A6A3E')+L('M0,-70L-18,-96M2,-60L20,-88',6,'#6d4a2a')+B('M-20,-68C-52,-58 -76,-84 -62,-108C-86,-130 -66,-166 -40,-162C-34,-196 20,-204 34,-172C66,-176 82,-140 64,-116C82,-90 56,-60 26,-70C12,-58 -8,-58 -20,-68Z',o.f||'#69AE57',{dx:12,dy:9})+L('M-40,-128q10,-12 20,0M4,-160q10,-10 20,0M22,-112q10,-12 20,0M-24,-92q10,-10 18,0',2.2,dark(o.f||'#69AE57',.66))+(o.m||[]).map(p=>BE(p[0],p[1],o.mr||8,o.mr||8,o.mf||C.kir,{dx:3,dy:2,w:2})).join(''));
const MEY=[[-44,-140],[-14,-172],[26,-150],[50,-128],[-54,-100],[-8,-126],[30,-100],[-26,-82],[6,-92]];
const cam=(x,y,s=1,f='#3F8A5B',kar)=>{let z=B('M-8,0V-36H8V0Z','#8A5F38');const t=[[-52,-30,-84],[-42,-70,-122],[-30,-108,-164]];for(const[a,b,c]of t){z+=B(`M${a},${b}Q${a/2},${b-10} 0,${c}Q${-a/2},${b-10} ${-a},${b}Q${-a*.7},${b+7} ${-a*.5},${b-1}Q${-a*.25},${b+9} 0,${b}Q${a*.25},${b+9} ${a*.5},${b-1}Q${a*.7},${b+7} ${a},${b}Z`,f,{dx:9,dy:3});if(kar)z+=B(`M${a*.72},${b-16}Q${a*.3},${b-30} 0,${c}Q${-a*.3},${b-30} ${-a*.72},${b-16}Q${-a*.5},${b-8} ${-a*.35},${b-20}Q0,${b-10} ${a*.3},${b-20}Q${a*.5},${b-8} ${a*.72},${b-16}Z`,'#fff',{k:'#DCE8F0',w:2})}return G(x,y,s,z)};
const ot=(x,y,s=1,c='#5E9A47')=>G(x,y,s,L('M-8,0Q-10,-8 -14,-12M0,0V-15M8,0Q10,-8 14,-12',2.8,c));
const cicek=(x,y,s=1,f=C.kir)=>G(x,y,s,L('M0,0V-24',3.4,'#4c8a3c')+D('M0,-6C-12,-8 -14,-16 -14,-18C-6,-18 0,-14 0,-6Z','#6fb35c',1.8)+[0,72,144,216,288].map(a=>O(8*Math.sin(a/57.3),-32-8*Math.cos(a/57.3),6,6,f,2)).join('')+O(0,-32,4.5,4.5,f==C.sar?C.tur:C.sar,1.8));
const tepe=(d,f)=>B(d,f,{dx:0,dy:-9,k:dark(f,1.0)+'',w:2.4});
const cali=(x,y,s=1,f='#5C9F4E')=>G(x,y,s,B('M-50,0C-66,-14 -52,-34 -36,-30C-30,-50 -6,-50 2,-38C14,-52 40,-44 38,-26C58,-26 60,-4 48,0Z',f)+L('M-28,-16q8,-8 14,0M10,-20q8,-8 14,0',2,dark(f,.65)));
// --- yapı
const pen=(x,y,w,h,o={})=>BR(x,y,w,h,o.c||'#A9D6EE',0,{dx:w*.3,dy:0,k:o.c?dark(o.c,.9):'#8FC3E0'})+R(x,y,w,h,'none',0,o.k||5,'#fff')+R(x-2,y-2,w+4,h+4,'none',0,2.2)+(o.b===0?'':L(`M${x+w/2},${y}V${y+h}M${x},${y+h/2}H${x+w}`,o.k||5,'#fff')+L(`M${x+w/2},${y+3}V${y+h-3}M${x+3},${y+h/2}H${x+w-3}`,1.4))+(o.d===0?'':BR(x-7,y+h+1,w+14,6,'#EDE6D8',1,{w:2}));
const kapi=(x,y,w,h,f=C.kah)=>BR(x,y-h,w,h,f,3)+R(x+w*.16,y-h*.9,w*.68,h*.36,dark(f,.9),2,2)+R(x+w*.16,y-h*.44,w*.68,h*.34,dark(f,.9),2,2)+O(x+w*.88,y-h*.46,3.6,3.6,C.sar,1.8);
const cati=(x,y,w,h,f='#CE5A43',tas=16)=>{const d=`M${x-w/2-tas},${y}L${x-w/2+w*.16},${y-h}H${x+w/2-w*.16}L${x+w/2+tas},${y}Z`;let z='';for(let j=1;j<4;j++)z+=L(`M${x-w/2-tas},${y-h*j/4}H${x+w/2+tas}`,1.8,dark(f,.66));for(let i=0;i<w/18+3;i++)z+=L(`M${x-w/2-tas+i*18},${y}v${-h/4}M${x-w/2-tas+i*18+9},${y-h/4}v${-h/4}M${x-w/2-tas+i*18},${y-h/2}v${-h/4}M${x-w/2-tas+i*18+9},${y-h*.75}v${-h/4}`,1.5,dark(f,.66));return B(d,f,{ic:z,dx:14,dy:0})};
const ev=(x,y,w,h,o={})=>{const f=o.f||C.krem;let z='';if(o.tas){const r=rnd(o.tas);for(let j=0;j*17<h;j++)for(let i=-1;i*30<w;i++)z+=R(x-w/2+i*30+(j%2)*15+1,y-h+j*17+1,28,15,r()>.6?dark(f,.9):f,4,1.4,dark(f,.6))}
 let s=(o.baca!==0?BR(x+w*.2,y-h-(o.ch||h*.6)-10,18,38,'#B9705A'):'')+BR(x-w/2,y-h,w,h,f,0,{ic:z,dx:w*.14,dy:0})+cati(x,y-h,w,o.ch||h*.6,o.cat||'#CE5A43');const ph=Math.min(h*.62,o.kh||999);s+=kapi(x-w*.09+(o.kx||0),y,w*.2,ph,o.kap||C.kah);const pw=w*.17;s+=pen(x-w*.38,y-h*.7,pw,pw*1.15,{k:3.4,c:o.pc})+pen(x+w*.21,y-h*.7,pw,pw*1.15,{k:3.4,c:o.pc});return s};
const apt=(x,y,w,h,f,o={})=>{const nk=o.k||Math.round(h/42),nc=o.c||3,fh=(h-18)/nk,cw=w/nc;let z='';for(let j=0;j<nk;j++)for(let i=0;i<nc;i++){if(j==nk-1&&i==(nc>>1)&&o.kapi!==0){z+=BR(x-w/2+cw*(i+.5)-10,y-30,20,30,C.kes,2,{w:2});continue}const lit=o.isik?o.isik(i,j):null;z+=R(x-w/2+cw*(i+.5)-cw*.27,y-h+14+j*fh+fh*.14,cw*.54,fh*.56,lit==null?'#A9D6EE':lit?'#FFE07A':'#3F4B66',1,2);if(o.bal&&i!=(nc>>1))z+=L(`M${x-w/2+cw*(i+.5)-cw*.36},${y-h+14+j*fh+fh*.74}h${cw*.72}`,4,dark(f,.6))}return BR(x-w/2,y-h,w,h,f,0,{dx:w*.15,dy:0})+BR(x-w/2-4,y-h-7,w+8,9,dark(f,.85),1)+z};
// --- araç (yan görünüş, teker altı y=0, boy ~150)
const teker=(x,y,r)=>O(x,y,r,r,'#3d3f44',2.6)+O(x,y,r*.55,r*.55,'#D5DADF',2.2)+O(x,y,r*.16,r*.16,'#555',0);
const araba=(x,y,s=1,f=C.kir,sx=1)=>G(x,y,s,B('M-78,-14C-82,-34 -74,-42 -50,-45C-38,-68 -24,-74 4,-74C28,-74 38,-62 50,-46C72,-43 80,-36 79,-14Z',f)+B('M-40,-46C-32,-62 -24,-67 -6,-67V-46Z','#BFE3F5',{dx:4,w:2.2})+B('M1,-67C22,-67 30,-60 40,-46H1Z','#BFE3F5',{dx:4,w:2.2})+L('M-3,-46V-16M-12,-38h7M34,-38h7',2.2)+O(74,-32,5,6,'#FFE58A',2)+O(-77,-32,4,6,'#B0332C',2)+BR(-84,-20,168,9,'#C9D0D6',4,{w:2.2})+teker(-44,-11,15)+teker(44,-11,15),0,sx);
const otobus=(x,y,s=1,f=C.tur,sx=1)=>G(x,y,s,BR(-120,-108,240,96,f,12)+[-108,-68,-28,12].map(a=>BR(a,-96,34,38,'#BFE3F5',4,{dx:9,w:2.2})).join('')+BR(54,-96,26,78,'#BFE3F5',3,{dx:7,w:2.2})+L('M67,-96V-18',2.2)+BR(88,-96,31,44,'#BFE3F5',4,{dx:9,w:2.2})+L('M-118,-46H52',4,dark(f,.65))+O(114,-30,5,7,'#FFE58A',2)+teker(-74,-12,19)+teker(68,-12,19),0,sx);
// --- iç mekân
const oda=(w,h,zy,o={})=>{const d=o.duv||'#F6E9CF',z=o.zem||'#D9B07C';let s=R(0,0,w,h,d,0,0);if(o.cizgi)for(let x=20;x<w;x+=44)s+=L(`M${x},0V${zy}`,5,dark(d,.95));s+=R(0,zy,w,h-zy,z,0,0);const v=o.kacis??w/2;if(o.tahta!==0){for(let i=-14;i<=14;i++)s+=L(`M${v+i*62},${zy}L${v+i*150},${h}`,1.8,dark(z,.82));}if(o.karo){for(let j=1;j<5;j++){const y=zy+(h-zy)*Math.pow(j/5,1.4);s+=L(`M0,${y}H${w}`,1.8,dark(z,.82))}}
 return s+BR(-4,zy-13,w+8,13,o.sup||'#fff',0,{k:'#E4DDD0',w:2})};
const perde=(x,y,w,h,f,yon=1)=>B(`M${x},${y}H${x+yon*w}C${x+yon*w*.9},${y+h*.35} ${x+yon*w*.55},${y+h*.5} ${x+yon*w*.5},${y+h*.6}C${x+yon*w*.7},${y+h*.75} ${x+yon*w*.8},${y+h*.9} ${x+yon*w*.8},${y+h}H${x}Z`,f)+L(`M${x+yon*w*.3},${y+4}Q${x+yon*w*.24},${y+h*.4} ${x+yon*w*.22},${y+h*.58}M${x+yon*w*.62},${y+4}Q${x+yon*w*.5},${y+h*.4} ${x+yon*w*.38},${y+h*.58}M${x+yon*w*.26},${y+h*.64}V${y+h-6}M${x+yon*w*.52},${y+h*.66}V${y+h-6}`,2,dark(f,.66))+B(rp(yon>0?x-3:x-yon*-w*.56-3,y+h*.57,w*.56+6,10,4),dark(f,.7),{w:2});
const saksi=(x,y,s=1,f='#C9744B')=>G(x,y,s,[-62,-34,-8,18,44,66].map((a,i)=>G(0,-40,1,B('M0,0C-18,-22 -16,-54 0,-78C16,-54 18,-22 0,0Z',i%2?'#5FA855':'#4F9650',{dx:6})+L('M0,-6V-60',1.8,'#2f6a33'),a)).join('')+B('M-28,-44H28L21,0H-21Z',f)+BR(-32,-54,64,13,f,3));
const sira=(x,y,s=1,o={})=>G(x,y,s,L('M-52,-60V-6M52,-60V-6',9,K)+L('M-52,-60V-6M52,-60V-6',5,'#8D98A3')+L('M-46,-30H46',7)+L('M-46,-30H46',3.4,'#8D98A3')+BR(-54,-72,108,16,dark(o.f||C.ahsap,.86),2)+B('M-50,-92H50L64,-72H-64Z',o.f||C.ahsap));
const sandalye=(x,y,s=1,f=C.mav)=>G(x,y,s,L('M-20,-44V0M20,-44V0M-20,-44V-94M20,-44V-94',8)+L('M-20,-44V0M20,-44V0M-20,-44V-94M20,-44V-94',4,'#9AA4AE')+BR(-26,-100,52,28,f,7)+B('M-22,-52H22L28,-42H-28Z',f));
const cop=(x,y,s=1,f='#7F8C98')=>G(x,y,s,B('M-26,-60H26L21,0H-21Z',f)+L('M-12,-50L-10,-8M0,-50V-8M12,-50L10,-8',2,dark(f,.62))+B('M-31,-60C-28,-74 28,-74 31,-60Z',dark(f,.9))+BR(-7,-80,14,8,dark(f,.8),3));
const siraSet=(x,y,s,o={})=>sandalye(x,y-16*s,s*.95,o.c)+sira(x,y,s,o);
const sandYan=(x,y,s=1,f=C.mav,sx=1)=>G(x,y,s,L('M-26,-58L-30,0M26,-58L30,0M26,-58L34,-130',9)+L('M-26,-58L-30,0M26,-58L30,0M26,-58L34,-130',5,'#9AA4AE')+BR(-34,-64,68,11,f,4)+B('M25,-132Q33,-140 40,-132L36,-84Q30,-78 24,-84Z',f),0,sx);
const siraYan=(x,y,s=1,f=C.ahsap)=>G(x,y,s,L('M-48,-96V-4M48,-96V-4M-62,-3H-34M34,-3H62M-48,-40H48',10)+L('M-48,-96V-4M48,-96V-4M-62,-3H-34M34,-3H62M-48,-40H48',5.5,'#8D98A3')+BR(-54,-104,108,16,dark(f,.86),2)+BR(-64,-114,128,12,f,3));
const tepeler=(w,y,h,f,sd=1)=>{const r=rnd(sd*7919);let d=`M-10,${y+h}V${y}`,x=-10;while(x<w){const q=140+r()*140;d+=`Q${x+q/2},${y-30-r()*50} ${x+q},${y-4+r()*10}`;x+=q}return D(d+`V${y+h}Z`,f,2.4)};
const SV=(w,h,s,bg='#fff')=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><rect width="${w}" height="${h}" fill="${bg}"/>${s}</svg>`;
async function bas(M,sec){const{chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:660},deviceScaleFactor:2});for(const[k,f]of Object.entries(M)){if(sec&&!sec.some(q=>k.includes(q)))continue;const[w,h,s]=f();const sv=SV(w,h,s);if(/NaN|undefined/.test(sv))console.log('!!',k,sv.match(/.{60}(NaN|undefined).{30}/)?.[0]);await p.setContent('<style>*{margin:0}svg{display:block}</style>'+sv);await(await p.$('svg')).screenshot({path:`${k[0]=='_'?'/tmp/w/ciz/s01/':'/tmp/w/ciz/s01/png/'}${k}${k[0]=='_'?'':'_y'}.png`})}await b.close()}
module.exports={K,C,dark,st,D,L,rp,ep,B,BR,BE,R,O,G,clip,T,pan,rnd,limb,ik,kafa,kisi,golge,bulut,gunes,agac,MEY,cam,ot,cicek,cali,pen,kapi,cati,ev,apt,teker,araba,otobus,oda,perde,saksi,sira,sandalye,siraSet,sandYan,siraYan,tepeler,cop,bas};
