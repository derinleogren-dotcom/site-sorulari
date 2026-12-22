const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const X=require(D0+'sahne_k15/o.js');
const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,ik,scal,kisi,parcalar,nokta,A}=X;
let un=0;const uz=s=>{const p='n'+(++un)+'_';return s.replace(/id="([^"]+)"/g,(_,a)=>`id="${p}${a}"`).replace(/url\(#([^)]+)\)/g,(_,a)=>`url(#${p}${a})`)};
const go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');
const Y=o=>kisi({yas:'yetiskin',...o});
const kz=(o,ara='')=>{const p=parcalar(o);return p.arka+p.govde+p.bas+ara+p.kol};
const kart=(x,y,sat,s=30,o={})=>{const n=[].concat(sat),w=o.w||Math.max(...n.map(t=>t.length*s*.7))+26,h=o.h||n.length*s*1.25+18;return RS(x-w/2,y-h/2,w,h,'#fff',5,-3,-3)+n.map((t,i)=>T(x,y-(n.length-1)*s*.62+i*s*1.25+s*.36,t,s)).join('')};
const ses=(x,y,a,n=3,r=14,ad=11,w=3,c='#4B535B')=>rot(a,ln([...Array(n)].map((_,i)=>{const q=r+i*ad;return`M${q*.8},${-q*.6}A${q},${q} 0 0 1 ${q*.8},${q*.6}`}).join(''),w,c),x,y); // sağa açılan ses yayları
const titre=(x,y,a)=>rot(a,ln('M0,-10q6,5 0,10t0,10M9,-14q7,7 0,14t0,14',3),x,y);
const {N1,H2,N2}=X;const O2=require(D0+'sahne_02/o.js');
const tek=(x,y,r)=>O(x,y,r,'#3d4248')+O(x,y,r*.58,'#C9CDD1',2.2)+O(x,y,r*.2,'#6E767E',2);
const fir=(x0,y0,x1,y1)=>ln(`M${x0},${y0}L${x1},${y1}`);
const kos=(L)=>X.baski(L,'/tmp/w/ciz/n06/png',process.argv[2]);
const flip=(x,y,s,k=1)=>`<g transform="translate(${x},${y}) scale(${-k},${k})">${s}</g>`;
const kulak=(o,c='#EE8F3F')=>{const b=nokta(o).bas,s=o.s||1;return G(b[0],b[1],s,ln('M-54,2C-60,-90 60,-90 54,2',13)+ln('M-54,2C-60,-90 60,-90 54,2',8,c)+RS(-67,-18,23,46,c,10)+RS(44,-18,23,46,c,10))};
const PN=(fs,et,H=430)=>{const n=fs.length,g=n==2?14:9,w=(900-12-g*(n-1))/n;return[900,6+H+(et?48:6),R(0,0,900,1200,'#fff',0,0)+fs.map((f,i)=>{const x=6+i*(w+g);return A.panel(x,6,w,H,f(w,H))+(et?T(x+w/2,6+H+35,et[i],28):'')}).join('')]};
const res=(n,s='resim')=>[...Array(n)].map((_,i)=>`${i+1}. ${s}`);
const fon=(ad,o,w,H,k=.6,dx=0,zy)=>G(-dx*k,0,k,A[ad]({w:900,h:H/k,...(zy?{zy:zy/k}:{}),...o}));
module.exports={PN,res,fon,...X,X:{...X,...X.X},Y,uz,kz,kart,ses,titre,O2,tek,kos,flip,kulak,go,D0};
