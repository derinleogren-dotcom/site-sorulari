const f=require('./f.js'),fos=require('./fos.js'),k=require('./k.js');const{A,N2,K,C,st,pat,R,O,E,D,G,T,ln,gen,blok,ok,poly}=f;
const tc=require('./npm/topojson-client-3.1.0/package/dist/topojson-client.js'),W=JSON.parse(require('fs').readFileSync(__dirname+'/npm/world-atlas-2.0.2/package/countries-110m.json'));
const AF='012 024 204 072 854 108 120 140 148 178 180 262 818 226 232 231 266 270 288 324 624 384 404 426 430 434 450 454 466 478 504 508 516 562 566 646 686 694 706 710 728 729 834 768 788 800 894 716 748 732'.split(' ');
const cg=W.objects.countries.geometries,isA=c=>AF.includes(c.id)||/Somaliland/.test(c.properties.name);
const afr=tc.merge(W,cg.filter(isA)).coordinates,oth=tc.merge(W,cg.filter(c=>!isA(c))).coordinates;
const d3=require('./npm/node_modules/d3-geo/dist/d3-geo.mjs');
const yol=(M,r,L0,P0)=>d3.geoPath(d3.geoOrthographic().rotate([-L0,-P0]).scale(r).translate([0,0]).clipAngle(90))({type:'MultiPolygon',coordinates:M})||'';
let n=0;
// küre: r yarıçap, L0,P0 bakış merkezi
const kure=(x,y,r,L0=20,P0=0,o={})=>{const id='ku'+(++n);let s=`<clipPath id="${id}"><circle r="${r}"/></clipPath>`+O(0,0,r,'#8CC6EC',0)+`<g clip-path="url(#${id})">`+D(yol(oth,r,L0,P0),'#6BAF5B',o.sw??1.5)+D(yol(afr,r,L0,P0),o.af||'#6BAF5B',o.sw??1.5)+(o.ic||'')+'</g>'+O(0,0,r,'none',o.cw||3);
 if(o.eks)s=ln(`M0,${-r-o.eks}V${r+o.eks}`,5,o.ec||K)+s;return `<g transform="translate(${x},${y})">${s}</g>`};
// Güneş yönü açısı a (derece): karşı yarı gölgeli
const golge=(r,a)=>`<g transform="rotate(${a})"><path d="M0,${-r-2}A${r+2},${r+2} 0 0 0 0,${r+2}Z" fill="#1E2A4A" fill-opacity=".62"/></g>`;
const gunes=(x,y,r,m=16)=>[...Array(m)].map((_,i)=>{const a=i*2*Math.PI/m,q=.12;return D(poly([[x+r*1.12*Math.cos(a-q),y+r*1.12*Math.sin(a-q)],[x+r*1.45*Math.cos(a),y+r*1.45*Math.sin(a)],[x+r*1.12*Math.cos(a+q),y+r*1.12*Math.sin(a+q)]]),C.tur,2.5)}).join('')+O(x,y,r,C.sar,4);
const uc=(x,y,a,s,c=K)=>`<g transform="translate(${x},${y}) rotate(${a})">${D(`M${s},0L${-s*.7},${-s*.75}L${-s*.7},${s*.75}Z`,c,2,c)}</g>`;
// çatlaklı kayaç dokusu
const catlak=(x,y,w,h,ad=1,t=7)=>{let s='',q=t;const rn=()=>(q=(q*16807)%2147483647)/2147483647;const m=Math.round(w*h/9000*ad);for(let i=0;i<m;i++){let a=x+8+rn()*(w-50),b=y+10+rn()*(h-44);s+=`M${a},${b}l${8+rn()*12},${4+rn()*10}l${-4+rn()*8},${8+rn()*8}l${10+rn()*8},${rn()*6}`}return ln(s,2.2,'#5b636b')};
const nok=(x,y,w,h,m,g,t=3)=>{let s='',q=t;const rn=()=>(q=(q*16807)%2147483647)/2147483647;for(let i=0;i<8;i++)rn();for(let i=0;i<m;i++)s+=g(x+rn()*w,y+rn()*h,rn());return s};
const cakil=(x,y,q)=>E(x,y,5+q*5,4+q*3,['#D9D3C7','#A59A8B','#EFE9DC'][q*3|0],2,`transform="rotate(${q*90} ${x} ${y})"`);
// kare doku örneği 84x72 merkezli
const dk=(ic,f0)=>{const id='dk'+(++n);return `<clipPath id="${id}"><rect x="-46" y="-36" width="92" height="72" rx="8"/></clipPath>`+R(-46,-36,92,72,f0,8,0)+`<g clip-path="url(#${id})">${ic}</g>`+R(-46,-36,92,72,'none',8,3)};
const DK={toprak:dk(nok(-46,-36,92,72,26,(x,y,q)=>O(x,y,1.6+q*2,'#5d3b20',0)),'#9C6B3F'),cakilli:dk(nok(-42,-32,84,64,16,cakil),'#A9794A'),kaya:dk(catlak(-46,-36,96,76,5.5,11)+ln('M-46,8L-10,-4L46,12',2.2,'#5b636b'),'#B4BAC0'),
granit:dk(nok(-44,-34,88,68,46,(x,y,q)=>D(`M${x-4},${y}l5,-4l5,3l-3,5z`,['#444','#fff','#C98A86'][q*3|0],1),9),'#CFCBC8'),
tahta:dk(ln('M-46,-20Q0,-28 46,-18M-46,-4Q-20,-12 0,-4T46,-2M-46,14Q0,6 46,16M-46,28Q0,22 46,29',2.5,'#7A4B2A')+E(8,5,10,5,'#A8733F',2.5),'#D9A86C'),
plastik:dk(ln('M-30,20L10,-24M-14,26L26,-18',6,'#fff'),'#7FB4E0'),tugla:dk(R(-46,-36,92,72,pat('tugla','#C96A4B','#F0DCCB',26),0,0),'#C96A4B'),
cakiltas:dk([[-32,-20,17,12],[2,-24,17,11],[33,-18,14,13],[-16,2,16,12],[18,3,18,12],[-36,14,12,12],[-10,27,18,11],[28,28,18,11]].map(([x,y,a,b],i)=>E(x,y,a,b,['#C9C3B8','#A9A29A','#E3DDD2'][i%3],2.5)).join(''),'#8d857a'),
minder:dk(ln('M-46,-12Q-23,-22 0,-12T46,-12M-46,14Q-23,4 0,14T46,14M-16,-36Q-8,0 -16,36M16,-36Q24,0 16,36',2.5,'#fff')+[[-14,-14],[18,-14],[-13,12],[19,12]].map(a=>O(...a,3.5,'#fff',1.5)).join(''),'#C58AB8'),
mermer:dk(ln('M-46,-16Q-20,2 -4,-14T46,-22M-46,22Q-10,4 10,20T46,8M-10,-6L6,12',2.4,'#9AA3AA')+D('M20,-36L34,-36L10,0L-2,0Z','#fff',0),'#EDEFF1'),
kaucuk:dk(nok(-42,-32,84,64,60,(x,y,q)=>O(x,y,2.6+q*1.6,['#C8503F','#2E3338','#E9A04C'][q*3|0],0),21),'#59626B')};
// ayak izi (üç parmak) ve sivri diş, ~100 birim
const iz=(f1='#6b5a46')=>D('M-9,44Q-14,22 -10,10L-40,-14L-46,-32L-28,-26L-8,-8L-7,-34L0,-54L7,-34L8,-8L28,-26L46,-32L40,-14L10,10Q14,22 9,44Q0,52 -9,44Z',f1,3);
const dis=D('M-30,-34Q0,-46 30,-34Q26,14 -4,50Q-24,10 -30,-34Z','#F4ECD8',3.5)+D('M-32,-34Q-30,-52 -14,-46Q0,-54 14,-46Q30,-52 32,-34Q0,-22 -32,-34Z','#C9B08A',3)+ln('M8,-26Q8,6 -2,30',2.5,'#a99a7a');
// dijital terazi: üst tabla (x,y) yüzeyi; altı y+~112
const lcd=(x,y,t,f1='#EEF2F5')=>D(`M${x-104},${y+34}H${x+104}L${x+118},${y+128}Q${x+118},${y+138} ${x+106},${y+138}H${x-106}Q${x-118},${y+138} ${x-118},${y+128}Z`,f1,3.5)+R(x-16,y+16,32,20,'#9AA3AA')+R(x-112,y,224,18,'#C9D0D6',8,3.5)+R(x-76,y+52,152,64,'#D5E8CC',6,3)+T(x,y+97,t,36,'middle','#1d2b1f');
const domat=(x,y,w)=>G(x,y,w/100,D('M0,-34C50,-46 56,8 42,30C28,48 -28,48 -42,30C-56,8 -50,-46 0,-34Z',C.kir,3)+D('M0,-34L-22,-42L-7,-44L0,-58L7,-44L22,-42L8,-34L10,-20L-1,-29L-13,-21Z',C.yes,2.5)+ln('M-34,-14q-6,14 0,26',4,'#fff'));
const kup=(x,y,a,f1='#E3B97B')=>{const d=a*.3;return D(`M${x},${y-a}l${d},${-d}h${a}l${-d},${d}Z`,'#F1D3A2')+D(`M${x+a},${y}v${-a}l${d},${-d}v${a}Z`,'#C2925A')+R(x,y-a,a,a,f1,0)+ln(`M${x+a*.12},${y-a*.7}q${a*.3},${a*.1} ${a*.7},0M${x+a*.12},${y-a*.3}q${a*.4},${-a*.1} ${a*.7},${a*.02}`,2,'#B98B55')};
module.exports={...k,...f,fos,kterazi:k.terazi,kure,golge,gunes,uc,catlak,nok,cakil,DK,dk,iz,dis,lcd,domat,kup};
