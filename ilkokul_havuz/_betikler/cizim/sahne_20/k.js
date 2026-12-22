const n=require('./nes.js');const{K,R:R0,O:O0,E:E0,D:D0,G,T,M,A,N,N2,B}=n;
const W=2.6;let id=0;const uid=()=>'q'+(++id);
const R=(x,y,w,h,f='#fff',r=0,sw=W,ex='')=>R0(x,y,w,h,f,r,sw,ex),O=(x,y,r,f='#fff',sw=W,ex='')=>O0(x,y,r,f,sw,ex),E=(x,y,a,b,f='#fff',sw=W,ex='')=>E0(x,y,a,b,f,sw,ex),D=(d,f='none',sw=W,c=K,ex='')=>D0(d,f,sw,c,ex);
const ln=(d,w=W,c=K)=>D(d,'none',w,c);
const rot=(a,s,x=0,y=0,k=1)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${k})">${s}</g>`;
const mir=(x,s)=>`<g transform="translate(${x},0) scale(-1,1)">${s}</g>`;
const koy=(h,k=.82)=>{if(h[0]!='#')return h;if(h.length==4)h='#'+[...h.slice(1)].map(c=>c+c).join('');return '#'+[1,3,5].map(i=>Math.max(0,Math.min(255,Math.round(parseInt(h.substr(i,2),16)*k))).toString(16).padStart(2,'0')).join('')};
const clip=(d,s)=>{const i=uid();return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})">${s}</g>`};
// iki tonlu biçim: koyu taban + kaydırılmış açık kopya
const S=(d,f,dx=-8,dy=-4,sw=W,g)=>clip(d,D(d,g||koy(f),0)+`<g transform="translate(${dx},${dy})">${D(d,f,0)}</g>`)+D(d,'none',sw);
const rr=(x,y,w,h,r=6)=>{r=Math.min(r,w/2,h/2);return`M${x+r},${y}H${x+w-r}Q${x+w},${y} ${x+w},${y+r}V${y+h-r}Q${x+w},${y+h} ${x+w-r},${y+h}H${x+r}Q${x},${y+h} ${x},${y+h-r}V${y+r}Q${x},${y} ${x+r},${y}Z`};
const el=(x,y,a,b)=>`M${x-a},${y}A${a},${b} 0 1 1 ${x+a},${y}A${a},${b} 0 1 1 ${x-a},${y}Z`;
const RS=(x,y,w,h,f,r=4,dx=-6,dy=-4,sw=W)=>S(rr(x,y,w,h,r),f,dx,dy,sw);
const ES=(x,y,a,b,f,dx=-5,dy=-4,sw=W)=>S(el(x,y,a,b),f,dx,dy,sw);
const limb=(p,w,f)=>{const d='M'+p.map(q=>q.join(',')).join('L');return ln(d,w+5,K)+ln(d,w,f)};
const limb2=(p,w,f)=>{const d='M'+p.map(q=>q.join(',')).join('L');return ln(d,w,f)+`<g transform="translate(${w*.22},${w*.12})">`+''+'</g>'};
const ik=(a,b,l1,l2,s)=>{let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1;const mx=(l1+l2)*.998;if(d>mx){b=[a[0]+dx/d*mx,a[1]+dy/d*mx];dx=b[0]-a[0];dy=b[1]-a[1];d=mx}
 if(d<Math.abs(l1-l2)+1)d=Math.abs(l1-l2)+1;const q=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-q*q));return{e:[a[0]+dx/d*q-s*dy/d*h,a[1]+dy/d*q+s*dx/d*h],b}};
const TEN='#F8D3AE',TK='#E8B48A',SK='#46342A',KS='#7B4B2C';
// ---- baş ---- merkez 0,0 ; lk: bakış (-1..1)
const scal=(pts,r)=>'M'+pts[0].join(',')+pts.slice(1).map(p=>`A${r},${r} 0 0 1 ${p.join(',')}`).join('')+'Z';
function bas(o){const h=o.sac||SK,hk=koy(h,.75),s=o.stil||'kisa',lk=['kut','uzun','kisaK','at','topuz','orgu'].includes(s)?Math.max(-.6,Math.min(.6,o.lk||0)):(o.lk||0),ly=o.ly||0,ten=o.ten||TEN,sg=lk<0?-1:1;let a='',b='';const f=lk*13,fy=ly*7;
 const ar=S; const seri=(d)=>ln(d,2,hk);
 // arka saç
 if(s=='uzun')a+=S('M-50,-20C-56,-78 56,-78 52,-20C54,20 66,52 58,92C40,100 -40,100 -58,92C-66,52 -54,20 -50,-20Z',h);
 if(s=='kut')a+=S('M-52,-16C-58,-78 58,-78 54,-16L58,34C48,50 -48,50 -58,34Z',h);
 if(s=='at'){const q=lk>0?-1:1;a+=S(`M${q*30},-46C${q*78},-66 ${q*92},-20 ${q*78},34Q${q*70},58 ${q*58},62C${q*66},28 ${q*58},-8 ${q*34},-20Z`,h,-q*6,-3)+seri(`M${q*50},-38Q${q*78},-20 ${q*68},34`)}
 if(s=='topuz')a+=ES(0,-68,22,19,h);
 if(s=='orgu')for(const q of[-1,1]){for(const y of[18,38,58,78])a+=ES(q*(52+(y>40?3:0)),y,13-(y>60?2:0),13,h)+seri(`M${q*54-7},${y-3}Q${q*54},${y+6} ${q*54+7},${y-3}`);a+=D(`M${q*54-7},92h14l3,16h-20Z`,h,2)+O(q*54,91,7,o.toka||'#D94B45',2)}
 // boyun
 if(!o.boyunsuz)b+=D('M-15,38V66Q0,76 15,66V38Z',ten)+clip('M-15,38V66Q0,76 15,66V38Z',D(`M-20,36H20V52Q0,64 -20,54Z`,TK,0))+ln('M-15,40V64M15,40V64');
 if(!(lk>.45))b+=ES(47-lk*4,6,8,12,ten,-3,-2)+ln(`M${47-lk*4},2q5,4 0,9`,1.8,'#B97E55');
 if(!(lk<-.45))b+=ES(-47-lk*4,6,8,12,ten,3,-2)+ln(`M${-47-lk*4},2q-5,4 0,9`,1.8,'#B97E55');
 b+=S('M-47,-8C-49,30 -28,55 0,55C28,55 49,30 47,-8C47,-58 -47,-58 -47,-8Z',ten,-6,-5,W,TK);
 // yüz
 const ey=4+fy,ex=18,yz=o.yuz||'mutlu';const e1=-ex+f*(lk>0?1:.9),e2=ex+f*(lk<0?1:.9);
 const kas=(i,x,d1,d2)=>ln(`M${x-8},${ey-15+(i?d2:d1)}Q${x},${ey-20} ${x+8},${ey-15+(i?d1:d2)}`,3,s=='dede'?'#999':hk);
 if(!o.kapali)b+=E(e1-9+f*.1,ey+17,7,4.5,'#F3AF93',0)+E(e2+9+f*.1,ey+17,7,4.5,'#F3AF93',0);
 const acik=(x)=>E(x,ey,5,7,'#2a2220',0)+O(x+1.8,ey-2.6,1.9,'#fff',0);
 const kapa=(x)=>ln(`M${x-7},${ey+1}Q${x},${ey+7} ${x+7},${ey+1}`,3);
 const sik=(x,q)=>ln(`M${x-7*q},${ey-6}L${x+6*q},${ey}L${x-7*q},${ey+6}`,3);
 const goz=o.goz||({aci:'sik',bagir:'sik',huzur:'kapa'}[yz])||'acik';
 b+=goz=='sik'?sik(e1,1)+sik(e2,-1):goz=='kapa'?kapa(e1)+kapa(e2):goz=='asagi'?[e1,e2].map(x=>E(x,ey+3,5,5.5,'#2a2220',0)+ln(`M${x-7},${ey-1}Q${x},${ey-6} ${x+7},${ey-1}`,2.8)).join(''):acik(e1)+acik(e2);
 const kk={uzgun:[2,-5],aci:[4,-3],saskin:[-5,-5],bagir:[-2,5],dusun:[-1,-4],zor:[2,-5]}[yz]||[0,0];b+=kas(0,e1,...kk)+kas(1,e2,...kk);
 const nx=f*1.35,my=ey+27,mx=f*1.15;b+=ln(`M${nx-4},${ey+13}Q${nx+(sg*2)},${ey+18} ${nx+5},${ey+13}`,2.2,'#A8683F');
 const ag={mutlu:ln(`M${mx-12},${my-2}Q${mx},${my+10} ${mx+12},${my-2}`,2.8),guler:D(`M${mx-14},${my-4}Q${mx},${my-1} ${mx+14},${my-4}Q${mx+9},${my+13} ${mx},${my+13}Q${mx-9},${my+13} ${mx-14},${my-4}Z`,'#fff',2.4)+D(`M${mx-9},${my+7}Q${mx},${my+2} ${mx+9},${my+7}Q${mx},${my+15} ${mx-9},${my+7}Z`,'#D9685F',0),
  normal:ln(`M${mx-9},${my+2}Q${mx},${my+5} ${mx+9},${my+2}`,2.8),uzgun:ln(`M${mx-11},${my+7}Q${mx},${my-3} ${mx+11},${my+7}`,2.8),aci:D(`M${mx-12},${my+8}Q${mx},${my-9} ${mx+12},${my+8}Q${mx},${my+4} ${mx-12},${my+8}Z`,'#fff',2.4),
  saskin:E(mx,my+3,6,8,'#8E3B34',2.4),bagir:D(`M${mx-15},${my-8}Q${mx},${my-15} ${mx+15},${my-8}Q${mx+17},${my+18} ${mx},${my+20}Q${mx-17},${my+18} ${mx-15},${my-8}Z`,'#8E3B34',2.4)+E(mx,my+13,8,5,'#E0857C',0)+D(`M${mx-11},${my-7}Q${mx},${my-11} ${mx+11},${my-7}L${mx+9},${my-3}H${mx-9}Z`,'#fff',0),
  konus:D(`M${mx-9},${my-2}Q${mx},${my-6} ${mx+9},${my-2}Q${mx+6},${my+11} ${mx},${my+11}Q${mx-6},${my+11} ${mx-9},${my-2}Z`,'#8E3B34',2.4)+E(mx,my+8,4.5,2.6,'#E0857C',0),dusun:ln(`M${mx-8},${my+4}Q${mx+2},${my-1} ${mx+9},${my+2}`,2.8),zor:ln(`M${mx-10},${my+3}q5,-5 10,0t10,0`,2.8),nefes:E(mx,my+3,8,6.5,'#8E3B34',2.4)}[yz=='agiz'?'bagir':yz]||'';
 if(o.sakal)b+=S('M-47,0C-50,34 -30,64 0,64C30,64 50,34 47,0C40,18 28,16 '+(f)+',18C-28,16 -40,18 -47,0Z',h);
 b+=o.biyik?D(`M${mx-22},${my+2}Q${mx-10},${my-12} ${mx},${my-6}Q${mx+10},${my-12} ${mx+22},${my+2}Q${mx+8},${my+3} ${mx},${my}Q${mx-8},${my+3} ${mx-22},${my+2}Z`,h,2.2)+(yz=='konus'?E(mx,my+8,7,5,'#8E3B34',2.2):ln(`M${mx-7},${my+7}Q${mx},${my+11} ${mx+7},${my+7}`,2.4)):ag;
 if(o.maske)b+=S(`M${-44+f*.4},${ey+14}Q${f},${ey+4} ${44+f*.4},${ey+14}L${36+f*.5},${ey+42}Q${f},${ey+58} ${-36+f*.5},${ey+42}Z`,'#CFE6F2')+ln(`M${-26+f},${ey+24}Q${f},${ey+20} ${26+f},${ey+24}M${-24+f},${ey+34}Q${f},${ey+32} ${24+f},${ey+34}`,2,'#7FA6BB');
 if(o.gozluk)b+=O(e1,ey,12.5,'none',2.6)+O(e2,ey,12.5,'none',2.6)+ln(`M${e1+12},${ey}H${e2-12}`);
 // ön saç
 const t=-lk*3;let c='';
 const yan=Math.abs(lk)>.45?`M${-sg*52},-4C${-sg*54},14 ${-sg*50},24 ${-sg*42},28C${-sg*36},14 ${-sg*36},-4 ${-sg*30},-20L${-sg*46},-30Z`:'';
 if(s=='kisa'||s=='kasket'){if(yan&&!o.sapka)c+=S(`M${-sg*50},-20C${-sg*55},-2 ${-sg*53},10 ${-sg*47},16C${-sg*42},4 ${-sg*36},-8 ${-sg*30},-22Z`,h);c+=S('M-50,2C-58,-54 -30,-72 0,-72C34,-72 58,-52 50,2L43,-6C44,-18 40,-26 31,-32C20,-22 4,-22 -6,-34C-14,-24 -26,-20 -34,-24C-40,-18 -43,-12 -43,-4Z',h)+seri('M-6,-34C-4,-48 4,-56 16,-60M31,-32C32,-42 28,-50 22,-54M-34,-24C-36,-40 -28,-52 -18,-58')}
 if(s=='dik')c+=S('M-50,2C-56,-34 -46,-50 -38,-54L-40,-68L-24,-62L-18,-76L-4,-66L6,-78L16,-65L32,-70L34,-56L48,-52C54,-34 54,-20 50,2L43,-6C44,-18 40,-28 30,-32C10,-26 -10,-26 -30,-32C-40,-28 -43,-14 -43,-4Z',h)+seri('M-16,-58L-12,-44M8,-60L8,-46M28,-52L24,-42');
 if(s=='kivir'||s=='kivirK'){const p=[[-50,10],[-60,-8],[-58,-30],[-48,-50],[-30,-64],[-8,-72],[14,-70],[34,-62],[50,-46],[59,-26],[59,-6],[50,10],[40,-4],[42,-20],[28,-28],[12,-24],[-4,-30],[-20,-24],[-34,-28],[-42,-14],[-41,0]];if(s=='kivirK')a+=S(scal([[-52,-30],[-66,-10],[-68,14],[-62,36],[-44,46],[44,46],[62,36],[68,14],[66,-10],[52,-30]],15),h);c+=S(scal(p,13),h)+seri('M-34,-44q6,-10 14,-2M-8,-52q8,-9 14,0M18,-46q8,-8 14,2M-46,-22q4,-8 10,-4M40,-28q6,-4 8,4')}
 if(s=='at'||s=='topuz'||s=='orgu'||s=='kisaK'||s=='uzun'){c+=S('M-51,8C-60,-56 -30,-74 0,-73C32,-74 60,-54 51,8C46,0 44,-10 42,-18C26,-22 8,-32 -4,-46C-12,-32 -30,-22 -42,-18C-44,-10 -46,0 -51,8Z',h)+seri('M-4,-46C-2,-56 0,-64 2,-70M42,-18C38,-36 28,-50 16,-58M-42,-18C-40,-36 -32,-50 -20,-58');if(s=='uzun')c+=S('M-51,-6C-50,20 -58,46 -54,70L-42,64C-40,40 -38,10 -42,-18Z M51,-6C50,20 58,46 54,70L42,64C40,40 38,10 42,-18Z',h);if(s=='kisaK')c+=S('M-51,0C-54,16 -50,30 -42,34C-38,20 -38,0 -42,-18ZM51,0C54,16 50,30 42,34C38,20 38,0 42,-18Z',h)}
 if(s=='kut')c+=S('M-53,34C-62,-54 -34,-73 0,-73C34,-73 62,-54 53,34C44,34 40,28 40,20C42,4 42,-8 38,-18C14,-12 -14,-12 -38,-18C-42,-8 -42,4 -40,20C-40,28 -44,34 -53,34Z',h)+seri('M-22,-16C-24,-30 -20,-44 -14,-52M0,-14V-34M22,-16C24,-30 20,-44 14,-52');
 if(s=='kel')c+=S('M-50,12C-56,-14 -52,-30 -42,-36C-44,-20 -42,-6 -43,8ZM50,12C56,-14 52,-30 42,-36C44,-20 42,-6 43,8Z',h);
 if(s=='yan')c+=S('M-50,4C-58,-52 -32,-72 2,-72C36,-72 58,-50 50,4L43,-6C44,-20 40,-28 34,-34C10,-30 -14,-36 -26,-46C-28,-32 -40,-24 -43,-6Z',h)+seri('M-26,-46C-10,-42 14,-42 32,-46M-20,-56C-4,-52 14,-52 28,-56');
 b+=`<g transform="translate(${t},0)">${c}</g>`;
 if(o.toka&&s!='orgu')b+=(s=='at'?O((lk>0?-1:1)*42,-40,8,o.toka,2.2):D('M26,-50q10,-10 16,2q-2,10 -10,8ZM26,-50q-12,-6 -14,6q4,8 12,4Z',o.toka,2)+O(26,-48,4,o.toka,2));
 if(o.kask)b+=S('M-56,-10C-64,-92 64,-92 56,-10Q0,-34 -56,-10Z',o.kask)+[[-26,-52,-16],[0,-60,0],[26,-52,16]].map(q=>rot(q[2],E(0,0,5,13,'#fff',2),q[0],q[1])).join('')+ln('M-50,-12L-40,40M50,-12L40,40M-40,40Q0,66 40,40',3.5,'#555');
 b+=ekler(o,lk);
 if(o.fes)b+=S('M-46,-26C-46,-84 46,-84 46,-26Q0,-44 -46,-26Z',o.fes)+ln('M-46,-30Q0,-48 46,-30',6)+ln('M-46,-30Q0,-48 46,-30',2.6,'#F5C842')+ln('M0,-74Q34,-78 44,-46',3,'#222')+O(45,-42,5,'#222',0);
 if(o.yazma)b+=S('M-56,40C-66,-20 -56,-80 0,-80C56,-80 66,-20 56,40L42,26C46,0 44,-20 34,-32Q0,-44 -34,-32C-44,-20 -46,0 -42,26Z',o.yazma)+[-30,-18,-6,6,18,30].map(x=>O(x,-31-(900-x*x)/110,4.6,'#F5C842',1.6)).join('');
 if(o.hasir)b+=S('M-38,-30C-42,-86 42,-86 38,-30Z','#EBC877')+D('M-39,-42Q0,-32 39,-42V-30Q0,-20 -39,-30Z','#C0504A')+S('M-78,-22C-50,-46 50,-46 78,-22C50,-10 -50,-10 -78,-22Z','#EBC877')+ln('M-60,-22Q0,-34 60,-22',2,'#B8924A');
 if(o.bere)b+=S('M-54,-12C-60,-84 60,-84 54,-12Z',o.bere)+S('M-58,-28Q0,-46 58,-28V-8Q0,-26 -58,-8Z',koy(o.bere,1.15))+ES(0,-78,13,13,'#fff')+ln('M-36,-32v18M-18,-37v19M0,-38v19M18,-37v19M36,-32v18',2,'#2a3e55');
 if(o.kep)b+=S('M-54,-14C-60,-96 60,-96 54,-14Q0,-32 -54,-14Z',o.kep)+S(`M-50,-16Q0,-36 50,-16Q${40+lk*14},-2 0,-4Q${-40+lk*14},-2 -50,-16Z`,koy(o.kep,.8));
 if(o.kulaklik)b+=ln('M-52,2C-58,-86 58,-86 52,2',9)+ln('M-52,2C-58,-86 58,-86 52,2',4.5,'#5B6670')+RS(-62,-10,18,32,'#3C4654',7)+RS(44,-10,18,32,'#3C4654',7)+ln(`M-54,20Q-46,46 ${mx-18},${my+8}`,4)+ES(mx-16,my+8,7,5,'#3C4654');
 return[a,b]}
const ekler=(o,lk=0)=>{let b='';
 if(o.asci)b+=S('M-40,-34C-74,-50 -62,-96 -32,-90C-22,-118 22,-118 32,-90C62,-96 74,-50 40,-34Z','#fff',-6,-5,W,'#DCE2E8')+S('M-46,-18V-46Q0,-62 46,-46V-18Q0,-36 -46,-18Z','#fff',-5,-3,W,'#DCE2E8')+ln('M-18,-62V-80M16,-62V-82',2,'#9aa3aa');
 if(o.baret)b+=S('M-54,-20C-58,-94 58,-94 54,-20Q0,-38 -54,-20Z',o.baret)+S(`M${-60+lk*8},-18Q0,-40 ${60+lk*14},-18Q${lk*20},-14 ${-60+lk*8},-18Z`,koy(o.baret,.85))+ln('M-12,-76Q-16,-50 -14,-32M12,-76Q16,-50 14,-32',2.2,koy(o.baret,.6));
 if(o.kaptan)b+=S('M-50,-34C-78,-62 -40,-88 0,-88C40,-88 78,-62 50,-34Z','#fff',-6,-5,W,'#D5DCE2')+S('M-50,-18V-38Q0,-54 50,-38V-18Q0,-36 -50,-18Z','#26365A',-4,-2)+S(`M${-44+lk*14},-20Q${lk*20},-38 ${44+lk*14},-20Q${lk*24},-4 ${-44+lk*14},-20Z`,'#1f2633')+O(lk*16,-42,8,'#F5C842',2.2);
 if(o.kasketK)b+=S('M-54,-20C-66,-58 -30,-82 6,-80C44,-80 62,-52 54,-20Q0,-44 -54,-20Z',o.kasketK)+S(`M${-46+lk*22},-20Q${lk*22},-40 ${46+lk*26},-20Q${lk*30},-6 ${-46+lk*22},-20Z`,koy(o.kasketK,.8))+ln('M-40,-58Q0,-40 42,-56',2,koy(o.kasketK,.65));
 if(o.bere2)b+=S('M-55,-12C-62,-108 62,-108 55,-12Z',o.bere2)+S('M-58,-28Q0,-46 58,-28V-8Q0,-26 -58,-8Z',koy(o.bere2,.85))+(o.pon?ES(0,-90,13,13,o.pon):'')+ln('M-36,-32v18M-18,-37v19M0,-38v19M18,-37v19M36,-32v18',2,koy(o.bere2,.55));
 if(o.ortu)b+=S('M-54,40L-40,26C-30,48 -14,56 0,56C14,56 30,48 40,26L54,40C54,72 34,86 0,88C-34,86 -54,72 -54,40Z',o.ortu,-4,-5,W,koy(o.ortu,.88))+S('M-55,44C-68,-20 -58,-84 0,-84C58,-84 68,-20 55,44L40,28C47,0 46,-14 36,-24Q0,-40 -36,-24C-46,-14 -47,0 -40,28Z',o.ortu,-6,-4,W,koy(o.ortu,.88))+ln('M-36,-62Q0,-78 36,-62M-20,74Q0,64 24,76M-56,-6Q-54,20 -48,32',2,koy(o.ortu,.7));
 if(o.kara){const f=lk*13,e1=-18+f,e2=18+f;b+=D(`M${e1-14},-6H${e1+14}Q${e1+14},16 ${e1},16Q${e1-14},16 ${e1-14},-6ZM${e2-14},-6H${e2+14}Q${e2+14},16 ${e2},16Q${e2-14},16 ${e2-14},-6Z`,'#2d3138')+ln(`M${e1+13},-3H${e2-13}M${e1-14},-3L-46,-6M${e2+14},-3L46,-6`,3)}
 return b};
// yandan baş (sağa bakar)
function basY(o){const h=o.sac||SK,hk=koy(h,.75);return ['',D('M-20,30V66Q-6,76 10,66V40Z',TK)+S('M-10,-50C26,-54 42,-36 42,-14C42,-8 45,-2 50,8C52,13 47,16 43,16L44,23L41,27L43,33C43,44 34,50 22,50C2,52 -20,44 -26,20Z',TEN,-6,-5,W,TK)+(o.goz=='asagi'?ln('M24,2Q31,8 37,3',3):E(30,1,4,7,'#2a2220',0)+O(31.5,-2,1.6,'#fff',0))+ln('M22,-14Q30,-20 38,-15',3,hk)+(o.yuz=='ufle'?ln('M18,14Q24,8 32,10M16,26Q18,38 30,38',2.2,'#B97E55')+D('M43,20Q56,20 57,26Q56,33 43,33Z','#E08B80',2.2):'')+ln(o.yuz=='ufle'?'M57,26h-5':o.yuz=='guler'?'M41,28Q32,34 27,27':'M42,28Q36,31 31,28',2.6)+E(20,19,7,4.5,'#F3AF93',0)+S('M-14,34C-50,40 -62,-4 -52,-34C-44,-66 -8,-74 16,-68C38,-62 46,-44 43,-24C34,-26 24,-32 16,-38C12,-26 8,-18 2,-14C2,-2 -2,8 -14,12Z',h)+(o.stil=='kivir'?S(scal([[-20,30],[-40,24],[-54,8],[-60,-12],[-58,-34],[-48,-54],[-30,-68],[-8,-76],[14,-74],[34,-64],[48,-46],[46,-28],[30,-24],[14,-30],[6,-16],[0,0],[-14,10]],13),h)+ln('M-40,-40q8,-12 16,0M-10,-54q8,-10 16,0M-40,-8q8,-12 16,0M16,-46q8,-8 14,0',2,hk):ln('M16,-38C10,-50 -4,-58 -18,-58M-14,12C-26,0 -36,-16 -36,-34',2,hk))+ES(-8,10,8,12,TEN,-3,-2)+ln('M-9,6q-5,4 0,9',1.8,'#B97E55')+(o.bere2?S('M-52,-14C-62,-104 46,-108 48,-24Z',o.bere2)+S('M-55,-26Q-4,-46 50,-32V-12Q-4,-26 -54,-4Z',koy(o.bere2,.85))+(o.pon?ES(-4,-90,12,12,o.pon):'')+ln('M-36,-32v20M-18,-37v20M0,-39v20M18,-39v20M36,-36v20',2,koy(o.bere2,.55)):'')+(o.kasketK?S('M-52,-16C-64,-60 -20,-84 10,-80C40,-78 52,-52 48,-30Q0,-36 -52,-16Z',o.kasketK)+S('M20,-34Q54,-40 72,-22Q50,-20 26,-22Z',koy(o.kasketK,.8)):'')+(o.hasir?S('M-40,-28C-44,-82 36,-86 34,-32Z','#EBC877')+D('M-41,-40Q0,-34 35,-44V-32Q0,-22 -41,-28Z','#C0504A',2.2)+S('M-74,-18C-50,-42 40,-46 72,-30C40,-14 -40,-8 -74,-18Z','#EBC877'):'')+(o.kulaklik?ln('M2,4C6,-86 -20,-80 -8,0',0)+ES(-6,8,14,18,'#3C4654')+ln('M-6,24Q10,44 36,36',4)+ES(38,36,7,5,'#3C4654')+ln('M-6,-10C-10,-50 -4,-66 6,-74',7)+ln('M-6,-10C-10,-50 -4,-66 6,-74',3.4,'#5B6670'):'')]}
// arkadan baş
function basA(o){const h=o.sac||SK,hk=koy(h,.75),s=o.stil||'kisa';let q=D('M-15,30V66Q0,74 15,66V30Z',TK)+ES(-48,6,8,12,TEN)+ES(48,6,8,12,TEN);
 if(s=='uzun')q+=S('M-52,-10C-60,-80 60,-80 52,-10C54,30 62,54 56,90C40,98 -40,98 -56,90C-62,54 -54,30 -52,-10Z',h)+ln('M-24,-40Q-32,20 -28,86M0,-50V88M24,-40Q32,20 28,86',2,hk);
 else if(s=='kut'||s=='kisaK')q+=S('M-52,-10C-60,-80 60,-80 52,-10L56,36C40,50 -40,50 -56,36Z',h)+ln('M-24,-44Q-34,0 -30,38M0,-54V40M24,-44Q34,0 30,38',2,hk);
 else if(s=='kivir')q+=S(scal([[-46,30],[-60,14],[-62,-8],[-58,-30],[-46,-50],[-28,-64],[-6,-72],[16,-70],[36,-62],[52,-46],[61,-26],[62,-4],[58,16],[44,32],[22,40],[0,42],[-24,40]],13),h)+ln('M-34,-34q8,-12 16,0M0,-44q8,-10 16,0M-20,-6q8,-12 16,0M16,-8q8,-12 16,0M-40,10q8,-10 14,0M0,20q8,-10 14,0',2,hk);
 else{q+=S('M-50,0C-58,-80 58,-80 50,0C50,26 34,44 0,44C-34,44 -50,26 -50,0Z',h)+ln('M0,-56C-10,-40 -20,-30 -36,-26M0,-56C10,-36 24,-28 38,-26M-20,20L-16,38M0,22V40M20,20L16,38',2,hk);if(s=='at')q+=S('M-10,-26C-34,0 -26,60 0,92C26,60 34,0 10,-26Z',h)+O(0,-24,10,o.toka||'#D94B45',2.4)+ln('M0,-8V70',2,hk);if(s=='orgu')q+=[-1,1].map(p=>[24,44,64].map(y=>ES(p*44,y,12,12,h)).join('')+O(p*44,80,6,o.toka||'#D94B45',2)).join('')}
 return['',q]}
const elc=(p,el0,a,ten,yon=1)=>{const[x,y]=p;if(el0=='yok')return'';if(el0=='acik')return rot(a,[-9,-3,3,9].map((q,i)=>limb([[q*.8,-6],[q*1.25,-24+Math.abs(i-1.4)*3]],6,ten)).join('')+limb([[yon*8,-4],[yon*19,-12]],6.5,ten)+O(0,-2,12.5,ten,0)+ln('M-12,0Q-12,11 0,11Q12,11 12,0'),x,y,1);
 if(el0=='tut')return rot(a,O(0,0,13,ten)+ln('M-5,-10.5Q2,-5 10,-7M-1,-3Q5,0 12,-1M-1,4Q4,7 10,6',1.9,'#B97E55'),x,y,1);
 if(el0=='avuc')return rot(a,S('M-14,-6C-8,4 8,8 26,0Q32,-3 26,-7L8,-8Q2,-16 -8,-12Z',ten,0,-3),x,y);
 return `<g transform="translate(${x},${y}) rotate(${a}) scale(${yon>0?-1:1},1)">`+(S('M-10,-9H9C14,0 13,14 5,19C-4,22 -12,14 -11,4ZM8,-6Q18,2 15,12Q9,13 7,4Z',ten,-3,-2))+'</g>'};
// ---- kişi ---- ayak zemini 0,0. boy: c(ocuk) / b(üyük)
function kisi(o){const b=o.b?{sh:58,sy:-440,hy:-238,hw:44,ua:88,la:82,tl:118,sl:112,aw:27,lw:36}:{sh:44,sy:-292,hy:-168,hw:36,ua:60,la:56,tl:80,sl:78,aw:22,lw:29};
 const hip=o.hip||[0,b.hy],ny=o.boyun||[0,b.sy],g=o.giysi||'#4F8FCB',alt=o.alt||'#4A5F86',ten=o.ten||TEN,q=o.yon||0;const sw=b.sh*(1-Math.abs(q)*.22),hw=b.hw*(1-Math.abs(q)*.16);
 const ang=Math.atan2(hip[0]-ny[0],-(ny[1]-hip[1]))*180/Math.PI*-1,H=Math.hypot(hip[0]-ny[0],hip[1]-ny[1]);const ra=ang*Math.PI/180;const loc=(x,y)=>[ny[0]+x*Math.cos(ra)+y*Math.sin(ra)*-1,ny[1]+x*Math.sin(ra)+y*Math.cos(ra)];
 const out=[];
 // bacaklar
 const ay=o.ayak||[[-hw*.55,-8],[hw*.55,-8]],bk=o.bk||[1,-1];const ayk=o.ayk||[q>0?1:q<0?-1:-1,q>0?1:q<0?-1:1];
 const leg=i=>{if(!ay[i])return'';const s=i?1:-1,h=[hip[0]+s*hw*.5,hip[1]-6],k=ik(h,ay[i],b.tl*(o.bs||1),b.sl*(o.bs||1),bk[i]);const LL=Math.hypot(k.b[0]-k.e[0],k.b[1]-k.e[1])||1;const kes=(o.kuma||'pantolon')=='pantolon'?.30*b.lw+4:12;const pb=[k.b[0]-(k.b[0]-k.e[0])/LL*kes,k.b[1]-(k.b[1]-k.e[1])/LL*kes];const p=[h,k.e,pb];let r='';const kz=o.kuma||'pantolon';
  const ay2=k.b,f=ayk[i],ang2=o.aya?.[i]||0;const ak=o.ayakkabi||'#5A6470',at=o.at||'ayakkabi';
  const sho=at=='bot'?S('M-14,-34H12L14,-10C24,-8 36,-4 36,10H-15Z',ak)+R(-17,8,55,7,koy(ak,.6),2,2.2)+ln('M-13,-24H12',2.2):at=='terlik'?D('M-14,0C-14,-8 8,-10 24,-4C34,-2 34,8 28,10H-12Z',ten)+S('M4,-9C16,-12 28,-4 30,8H2Z',ak,-3,-2)+R(-17,7,52,6,koy(ak,.7),3,2.2):at=='krampon'?S('M-14,-12H8L12,-6C24,-4 34,0 34,8H-15Z',ak)+ln('M4,-7l5,8M10,-5l5,7',2,'#fff')+[-9,3,15,26].map(x=>R(x,8,5,6,'#222',1,1.5)).join(''):at=='corap'?S('M-12,-14H10L12,-4C24,-4 32,2 30,10H-13Z',ak):S('M-14,-12H9L13,-5C25,-3 34,1 34,9H-15Z',ak)+R(-16,6,52,6,'#F4F1EA',3,2.2)+ln('M4,-7l5,6M10,-4l4,5',2,'#fff');
  const ayS=`<g transform="translate(${ay2[0]},${ay2[1]-4+(at=='bot'?0:0)}) rotate(${ang2}) scale(${f*(o.b?1.15:.92)},${o.b?1.15:.92})">${sho}</g>`;
  if(kz=='pantolon')r+=limb(p,b.lw,alt)+ayS+ln(`M${p[1][0]-s*2},${p[1][1]-4}l${s*8},4`,2,koy(alt));
  else{const d1=[p[1][0]+(p[2][0]-p[1][0])*.55,p[1][1]+(p[2][1]-p[1][1])*.55];r+=limb(p,b.lw*.62,ten);if(o.corap)r+=limb([d1,p[2]],b.lw*.66,o.corap);if(o.tayt)r+=limb(p,b.lw*.66,o.tayt);r+=ayS;if(kz=='sort'){const m=[h[0]+(p[1][0]-h[0])*.72,h[1]+(p[1][1]-h[1])*.72];const dx=p[1][0]-h[0],dy=p[1][1]-h[1],L=Math.hypot(dx,dy),nx=-dy/L*b.lw*.56,nyy=dx/L*b.lw*.56;r+=S(`M${h[0]+nx},${h[1]+nyy}L${m[0]+nx*1.15},${m[1]+nyy*1.15}L${m[0]-nx*1.15},${m[1]-nyy*1.15}L${h[0]-nx},${h[1]-nyy}Z`,alt,-4,-2)}}
  return r};
 const legs=o.bacak===false?'':(q<0?leg(1)+leg(0):leg(0)+leg(1));
 // gövde
 const kz=o.kuma||'pantolon';let gv='';const tp=`M${-sw*.42},-8C${-sw*.8},-6 ${-sw},0 ${-sw},14L${-hw-1},${H*.7}L${-hw-3},${H+8}Q0,${H+15} ${hw+3},${H+8}L${hw+1},${H*.7}L${sw},14C${sw},0 ${sw*.8},-6 ${sw*.42},-8Q0,6 ${-sw*.42},-8Z`;
 let et='';if(kz=='etek'||kz=='elbise'){const L=o.etb||(o.b?100:62),f=kz=='elbise'?g:alt;et=o.etek?S(o.etek,f):rot(ang,S(`M${-hw},${H-6}L${-hw-22},${H+L}Q0,${H+L+14} ${hw+22},${H+L}L${hw},${H-6}Z`,f)+ln(`M${-hw*.4},${H+14}L${-hw*.6},${H+L+4}M${hw*.4},${H+14}L${hw*.6},${H+L+4}`,2,koy(f)),...ny)}
 let ic='';if(o.cizgi)for(let y=16;y<H+14;y+=22)ic+=R(-90,y,180,10,o.cizgi,0,0);
 gv+=S(tp,g);if(ic)gv+=clip(tp,ic)+D(tp);
 const shy=q*8;
 if(o.yaka=='v')gv+=D(`M-16,-6L${shy},26L16,-6Z`,ten,2.4)+ln(`M-18,-8L${shy},28L18,-8`,4,koy(g,.7));
 else if(o.yaka=='gomlek')gv+=D(`M-20,-7L${shy},14L20,-7L26,8L10,22L${shy},14L-10,22L-26,8Z`,'#fff',2.2)+ln(`M${shy},16V${H+8}`,2)+[34,58,82].filter(y=>y<H).map(y=>O(shy+5,y,2.2,'#fff',1.4)).join('');
 else gv+=ln(`M-19,-6Q${shy},12 19,-6`,4.5)+ln(`M-19,-6Q${shy},12 19,-6`,2,koy(g,.7));
 if(o.hirka){gv+=D(`M-15,-5L${shy-7},${H+12}H${shy+9}L15,-5Q0,8 -15,-5Z`,o.hirka,2.3)+[24,48,72,96].filter(y=>y<H).map(y=>O(shy+14,y,2.6,'#fff',1.5)).join('')}
 if(o.ceket)gv+=D(`M-20,-7L${shy},44L20,-7Q0,8 -20,-7Z`,'#fff',2.2)+D(`M${shy-5},8H${shy+5}L${shy+7},40L${shy},48L${shy-7},40Z`,o.ceket,2)+D(`M-20,-7L-28,16L-16,20L${shy},50V${H+10}M20,-7L28,16L16,20L${shy},50`,'none',2.4)+O(shy+6,72,3,'#333',0)+O(shy+6,98,3,'#333',0);
 if(o.onluk)gv+=S(`M-24,20H24L${hw+2},${H*.55}V${H+(o.b?74:40)}H${-hw-2}V${H*.55}Z`,o.onluk)+ln('M-24,20L-18,-6M24,20L18,-6',5)+ln('M-24,20L-18,-6M24,20L18,-6',2,o.onluk)+R(-18,H*.62,36,24,o.onluk,3,2);
 if(o.yelek){gv+=clip(tp,D(`M${-sw-4},-10H-14L-6,${H+20}H${-hw-10}ZM${sw+4},-10H14L6,${H+20}H${hw+10}Z`,o.yelek,2.4))+D(tp)+(o.serit?clip(tp,R(-90,H*.42,85,12,'#F2F2C8',0,2)+R(6,H*.42,90,12,'#F2F2C8',0,2))+D(tp):'')}
 if(o.motif)gv+=G(shy,H*.45,.4,o.motif);
 gv+=o.gek||'';if(o.madalya)gv+=ln(`M-17,-4L${shy},${H*.42}L17,-4`,8)+ln(`M-17,-4L${shy},${H*.42}L17,-4`,4.5,'#D94B45')+ES(shy,H*.42+16,17,17,'#F3C33C')+O(shy,H*.42+16,11,'none',2,'')+n.yildiz(shy,H*.42+16,7,'#fff',1.5);
 gv=rot(ang,gv,...ny);
 // kollar
 const kol=i=>{const a=o.a?.[i]||{},s=i?1:-1;const p0=loc(s*(sw-9),13);const hd=a.h||[p0[0]+s*13,p0[1]+(b.ua+b.la)*.97];const k=ik(p0,hd,b.ua*(a.k||1),b.la*(a.k||1),a.b??(s*1));const p=[p0,k.e,k.b];const da=Math.atan2(k.b[1]-k.e[1],k.b[0]-k.e[0])*180/Math.PI-90;
  const sl=a.kol||o.kol||'uzun',kc=o.kolr||g;let r=limb(p,b.aw*.74,ten);if(sl=='uzun'){const w=[k.e[0]+(k.b[0]-k.e[0])*.86,k.e[1]+(k.b[1]-k.e[1])*.86];r+=limb([p0,k.e,w],b.aw,kc);if(o.cizgi)r+='';r+=ln(`M${w[0]-(k.b[1]-k.e[1])/b.la*b.aw*.5},${w[1]+(k.b[0]-k.e[0])/b.la*b.aw*.5}L${w[0]+(k.b[1]-k.e[1])/b.la*b.aw*.5},${w[1]-(k.b[0]-k.e[0])/b.la*b.aw*.5}`,2.4)}
  else if(sl=='kisa'){const w=[p0[0]+(k.e[0]-p0[0])*.62,p0[1]+(k.e[1]-p0[1])*.62];r+=limb([p0,w],b.aw,kc)}
  if(!o.hirka&&!o.yelek)r+=ln(`M${p0[0]},${p0[1]}L${p0[0]-s*6},${p0[1]+6}`,b.aw-1,kc);
  return r+(a.nes?rot(a.na||0,a.nes,...k.b):'')+elc(k.b,a.el||'normal',a.ea??(a.el=='acik'?da+180:a.el?0:da),ten,a.ey??s)+(a.ust?rot(a.na||0,a.ust,...k.b):'')};
 const ark=[0,1].filter(i=>o.a?.[i]?.z=='arka').map(kol).join(''),on=[0,1].filter(i=>o.a?.[i]!==null&&o.a?.[i]?.z!='arka'&&o.a?.[i]?.z!='yuz').map(kol).join(''),yzk=[0,1].filter(i=>o.a?.[i]?.z=='yuz').map(kol).join('');
 const hd=(o.yan?basY:o.arkadan?basA:bas)(o);const hr=o.br||0,hp=loc(0,-64);const hk=x=>`<g transform="translate(${hp[0]+(o.bx||0)},${hp[1]+(o.by||0)}) rotate(${hr+ang*.5}) ">${x}</g>`;
 if(o.yal=='kol')return on+yzk;if(o.yal=='bas')return hk(hd[1]);const res=(o.sirt||'')+hk(hd[0])+ark+legs+(o.etekUst?'':et)+(o.hirkali?'':'')+(o.arkadan?hk(hd[1])+gv:gv)+(o.atki?rot(ang,S('M-26,-14Q0,4 26,-14L28,6Q0,20 -28,6ZM8,8L24,4L30,62L12,66Z',o.atki)+ln('M13,56l3,10M22,54l3,10',2),...ny):'')+(o.arkadan?hk(hd[1]):hk(hd[1]))+(o.ara||'')+(o.yal=='kolsuz'?'':on+yzk);
 return res}
const P=(x,y,s,o)=>`<g transform="translate(${x},${y}) scale(${(o.f?-1:1)*s},${s})">${kisi(o)}</g>`;
const uret=async(l)=>{for(const[k,v]of Object.entries(l)){const[w,h,s]=v();await global.pg.setContent(`<style>*{margin:0}body{background:#fff}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>${require('./lib.js').defsAl()}</defs>${s}</svg>`);if(/NaN|undefined/.test(s))console.log('!!',k,s.match(/.{60}(NaN|undefined).{40}/)?.[0]);await(await global.pg.$('svg')).screenshot({path:`/tmp/w/ciz/s20/${k.startsWith('_')?'t':'png'}/${k}_y.png`})}};
const kos=l=>n.basla(()=>{const s=process.argv[2];return uret(s?Object.fromEntries(Object.entries(l).filter(([k])=>new RegExp(s).test(k))):l)});
module.exports={n,K,C:n.C,R,O,E,D,G,T,M,A,N,N2,B,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,ik,TEN,TK,SK,KS,kisi,P,kos,scal};
