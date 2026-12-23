const K='#3a3f47',R='#E4574C',B='#4A90D9',G='#5BAE5B',Y='#F5C543',O='#F0923E',P='#9B6BC2',Pk='#F29AB8',Br='#A8713F',Gr='#9AA3AD',W='#fff',S='#F6CFA8',LG='#CFE8B8',LB='#CDE6F7',Sand='#F3DFAE',Tan='#D9A867';
const a=(f,x='')=>`fill="${f}" ${x}`;
const c=(x,y,r,f='none',e='')=>`<circle cx="${x}" cy="${y}" r="${r}" ${a(f,e)}/>`;
const e=(x,y,rx,ry,f='none',z='')=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" ${a(f,z)}/>`;
const r=(x,y,w,h,f='none',rx=0,z='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" ${a(f,z)}/>`;
const p=(d,f='none',z='')=>`<path d="${d}" ${a(f,z)}/>`;
const l=(x1,y1,x2,y2,z='')=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" ${z}/>`;
const st=(col,w=2.5)=>`stroke="${col}" stroke-width="${w}"`;
const NS='stroke="none"';
const t=(x,y,s,z=30,an='middle',w='bold')=>`<text x="${x}" y="${y}" font-size="${z}" font-weight="${w}" text-anchor="${an}" fill="#2b2f36" stroke="none">${s}</text>`;
const g=(x,y,b,s=1,rot=0,sx=1)=>`<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s*sx} ${s})">${b}</g>`;
const rep=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('');
const svg=(w,h,b)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" font-family="DejaVu Sans"><rect width="${w}" height="${h}" fill="#fff"/><g stroke="${K}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round">${b}</g></svg>`;
const rng=s=>()=>{s=(s*1664525+1013904223)%4294967296;return s/4294967296};
const num=(x,y,n)=>c(x,y,24,W)+t(x,y+10.5,n,29);
const grid=(x,y,C,Rr,s,f=W,col='#8b8f96',z=2)=>r(x,y,C*s,Rr*s,f,0,st(col,z))+rep(C-1,i=>l(x+(i+1)*s,y,x+(i+1)*s,y+Rr*s,st(col,z)))+rep(Rr-1,i=>l(x,y+(i+1)*s,x+C*s,y+(i+1)*s,st(col,z)));
const smile=(x,y,w)=>p(`M${x-w} ${y} Q${x} ${y+w} ${x+w} ${y}`);
// tam boy çocuk: ayak (0,0), tepe -200
function kid(x,y,h,o={}){const q={shirt:B,pants:'#5b6b8c',hair:'#5a3a22',girl:0,back:0,bag:0,shorts:0,arm:0,...o};let b='';
 if(q.bag&&!q.back)b+=r(-40,-132,80,66,O,12);
 if(q.girl)b+=p('M-36 -168 Q-52 -120 -38 -108 L38 -108 Q52 -120 36 -168Z',q.hair);
 b+=q.girl?r(-17,-50,12,44,S)+r(5,-50,12,44,S)+p('M-20 -80 L20 -80 L32 -38 L-32 -38Z',q.pants):q.shorts?r(-19,-50,15,44,S)+r(4,-50,15,44,S)+p('M-24 -76 H24 V-36 H2 V-52 H-2 V-36 H-24Z',q.pants):p('M-24 -76 H24 V-8 H4 V-52 H-4 V-8 H-24Z',q.pants);
 b+=e(-15,-6,15,6,K)+e(15,-6,15,6,K);
 b+=p('M-22 -126 L-44 -84 L-33 -78 L-18 -104Z',q.shirt)+c(-40,-77,8,S)+(q.arm?p('M22 -126 L58 -142 L62 -130 L18 -102Z',q.shirt)+c(66,-138,8,S):p('M22 -126 L44 -84 L33 -78 L18 -104Z',q.shirt)+c(40,-77,8,S));
 b+=p('M-24 -128 Q0 -138 24 -128 L26 -72 H-26Z',q.shirt);
 if(q.bag&&!q.back)b+=l(-15,-131,-15,-74,st(Br,6))+l(15,-131,15,-74,st(Br,6));
 if(q.back)b+=c(0,-164,36,q.hair)+(q.girl?p('M-36 -166 Q-40 -112 -30 -108 H30 Q40 -112 36 -166',q.hair):'');
 else{b+=c(-34,-160,6,S)+c(34,-160,6,S)+c(0,-164,34,S)+p('M-36 -164 Q-38 -200 0 -200 Q38 -200 36 -164 Q22 -184 4 -182 Q-18 -180 -36 -164Z',q.hair)+c(-12,-160,3.2,K)+c(12,-160,3.2,K)+smile(0,-149,8);
 if(q.hat)b+=p('M-36 -178 Q0 -212 36 -178Z',q.hat)+e(0,-178,50,6,q.hat)}
 return g(x,y,b,h/200)}
// yüz, r~50
function face(x,y,s,ty,o={}){const q={hair:'#5a3a22',shirt:B,body:0,...o};let b='';
 if(q.body)b+=p('M-62 100 Q-60 52 -20 48 H20 Q60 52 62 100Z',q.shirt);
 if(ty=='girl')b+=p('M-52 0 Q-66 50 -50 62 L50 62 Q66 50 52 0Z',q.hair);
 if(ty=='nine')b+=c(0,-56,20,'#D9DCE0')+c(0,-8,54,'#D9DCE0');
 b+=c(-48,2,9,S)+c(48,2,9,S)+c(0,0,48,S);
 if(ty=='boy'||ty=='girl')b+=p('M-51 0 Q-54 -54 0 -54 Q54 -54 51 0 Q34 -30 6 -26 Q-26 -24 -51 0Z',q.hair);
 if(ty=='nine')b+=p('M-50 -6 Q-46 -52 0 -52 Q46 -52 50 -6 Q30 -34 0 -36 Q-30 -34 -50 -6Z','#D9DCE0');
 if(ty=='dede')b+=p('M-52 -14 Q-46 -62 0 -62 Q46 -62 52 -14Z','#7a6a58')+e(6,-14,62,8,'#7a6a58');
 if(ty=='bebek')b+=p('M-4 -48 Q-14 -66 4 -66 Q12 -62 4 -56')+c(-28,18,7,Pk,NS)+c(28,18,7,Pk,NS);
 b+=c(-17,2,4.5,K)+c(17,2,4.5,K);
 if(ty=='nine'||ty=='dede')b+=c(-17,2,14)+c(17,2,14)+l(-3,2,3,2);
 if(ty=='dede')b+=p('M0 20 Q-12 14 -28 26 Q-12 34 0 26 Q12 34 28 26 Q12 14 0 20Z',W);
 else if(ty=='bebek')b+=c(0,24,9,Y)+c(0,24,4,W); else b+=smile(0,20,12);
 return g(x,y,b,s)}
// üstten kişi, yukarı bakar (rot ile döner)
const top=(x,y,s,rot,shirt,hair,girl)=>g(x,y,p('M-52 -6 Q-62 -50 -40 -62 L-28 -56 Q-36 -30 -28 -8Z',shirt)+p('M52 -6 Q62 -50 40 -62 L28 -56 Q36 -30 28 -8Z',shirt)+c(-35,-64,10,S)+c(35,-64,10,S)+e(0,4,58,28,shirt)+p('M-7 -32 L0 -44 L7 -32Z',S)+c(0,-4,33,hair)+(girl?e(-30,14,10,17,hair)+e(30,14,10,17,hair):p('M-12 -8 Q0 -20 12 -8')),s,rot);
// birim nesneler: sol üst (x,y), genişlik w, yükseklik h
const kup=(x,y,s,f=Y)=>r(x,y,s,s,f,3)+p(`M${x+s*.2} ${y+s*.35} V${y+s*.2} H${x+s*.35}`,'none',st(K,1.6));
const atac=(x,y,w,f=B)=>{const h=w*.3,sw=w<100?5.6:8,m=sw/2,ra=(h-sw)/2,rb=(h*.7-m)/2,rc=h*.2,yb=y+h-m;const d=`M${x+w*.3} ${y+h*.72} H${x+w*.74} A${rc} ${rc} 0 0 0 ${x+w*.74} ${y+h*.3} H${x+rb+m} A${rb} ${rb} 0 0 0 ${x+rb+m} ${yb} H${x+w-ra-m} A${ra} ${ra} 0 0 0 ${x+w-ra-m} ${y+m} H${x+w*.3}`;return p(d,'none',st(K,sw))+p(d,'none',st(f,sw*.5))};
const kasik=(x,y,w,f=Gr)=>{const h=w*.24;return p(`M${x+w*.36} ${y+h*.4} L${x+w-6} ${y+h*.3} Q${x+w} ${y+h*.5} ${x+w-6} ${y+h*.7} L${x+w*.36} ${y+h*.6}Z`,f)+e(x+w*.19,y+h/2,w*.19,h/2,f)+e(x+w*.19,y+h/2,w*.13,h*.31,'#C9D0D6',st(K,1.5))};
const kurdele=(x,y,w,h,f)=>r(x,y,w,h,f)+l(x,y+h*.18,x+w,y+h*.18,st(W,2))+l(x,y+h*.82,x+w,y+h*.82,st(W,2))+r(x,y,w,h);
const dugme=(x,y,rr,f)=>c(x,y,rr,f)+c(x,y,rr*.72,'none',st(K,1.4))+[[-1,-1],[1,-1],[-1,1],[1,1]].map(([i,j])=>c(x+i*rr*.24,y+j*rr*.24,rr*.1,K,NS)).join('');
const ok=(x,y,s,d)=>g(x,y,r(-50,-50,100,100,'#FFF6D8',10)+g(0,0,p('M-34 -10 H4 V-28 L36 0 L4 28 V10 H-34Z',B),1,{r:0,d:90,l:180,u:270}[d]),s);
const bosk=(x,y,s)=>r(x-s/2,y-s/2,s,s,W,10);
const paint=(x,y,w,f)=>'' ;
function terazi(x,y,tilt,L,Rr,s=1,col=Br){const H=120,A=tilt*Math.PI/180,dx=H*Math.cos(A),dy=H*Math.sin(A);
 const pan=(px,py,ob)=>l(px,py,px-58,py+130)+l(px,py,px+58,py+130)+g(px,py+130,ob)+p(`M${px-66} ${py+130} H${px+66} Q${px+50} ${py+154} ${px} ${py+154} Q${px-50} ${py+154} ${px-66} ${py+130}Z`,Gr);
 return g(x,y,r(-7,0,14,215,col)+r(-60,213,120,18,col,6)+pan(-dx,dy,L)+pan(dx,-dy,Rr)+g(0,0,r(-H-6,-6,2*H+12,12,col,6),1,-tilt)+c(0,0,12,Y),s)}
module.exports={K,R,B,G,Y,O,P,Pk,Br,Gr,W,S,LG,LB,Sand,Tan,NS,a,c,e,r,p,l,st,t,g,rep,svg,rng,num,grid,smile,kid,face,top,kup,atac,kasik,kurdele,dugme,ok,bosk,terazi};
module.exports.run=async(D,only)=>{const{chromium}=require('/opt/node-tools/node_modules/playwright');const fs=require('fs');const br=await chromium.launch();const pg=await br.newPage({deviceScaleFactor:2,viewport:{width:900,height:700}});
 for(const[k,[w,h,b]]of Object.entries(D)){if(/undefined|NaN/.test(b))console.log('BOZUK',k);const kz=k.split('_')[0];fs.mkdirSync(`/tmp/w/ciz/${kz}`,{recursive:true});await pg.setViewportSize({width:w,height:h});await pg.setContent(`<body style="margin:0">${svg(w,h,b)}`);await pg.screenshot({path:`/tmp/w/ciz/${kz}/${k}_y.png`})}
 await br.close()};
