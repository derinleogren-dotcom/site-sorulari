const fs=require('fs'),path=require('path');const {chromium}=require('/opt/node-tools/node_modules/playwright');
const K='#3b3b3b',C={kir:'#D94B45',mav:'#4F8FCB',sar:'#F5C842',yes:'#6BAF5B',tur:'#EE8F3F',mor:'#9A78BE',kah:'#A8733F',acik:'#F4F1EA',gri:'#B9BEC4',ten:'#F3CBA3',koyu:'#3F342E',kes:'#7A4B2A',cim:'#D6EBC4',su:'#9FD0EE',kre:'#FBF3DF'};
let defs={};
const st=(w=3,c=K)=>`stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
function pat(k,b,i=K,s=14){const id=('p'+k+b+i+s).replace(/[^a-z0-9]/gi,'');const h=s/2;
 const g={nokta:`<circle cx="${h}" cy="${h}" r="${s*.17}" fill="${i}"/>`,cizgi:`<path d="M0,${s}L${s},0M-2,2L2,-2M${s-2},${s+2}L${s+2},${s-2}" stroke="${i}" stroke-width="${s*.14}"/>`,yatay:`<path d="M0,${h}H${s}" stroke="${i}" stroke-width="${s*.12}"/>`,tugla:`<path d="M0,1H${s}M0,${h+1}H${s}M${h},1V${h+1}M1,${h+1}V${s+1}" stroke="${i}" stroke-width="1.6"/>`,dik:`<path d="M${h},0V${s}" stroke="${i}" stroke-width="${s*.12}"/>`}[k];
 defs[id]=`<pattern id="${id}" width="${s}" height="${s}" patternUnits="userSpaceOnUse"><rect width="${s}" height="${s}" fill="${b}"/>${g}</pattern>`;return `url(#${id})`}
const R=(x,y,w,h,f='#fff',r=0,sw=3,ex='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${sw?st(sw):''} ${ex}/>`;
const O=(x,y,r,f='#fff',sw=3,ex='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${sw?st(sw):''} ${ex}/>`;
const E=(x,y,a,b,f='#fff',sw=3,ex='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" ${sw?st(sw):''} ${ex}/>`;
const D=(d,f='none',sw=3,c=K,ex='')=>`<path d="${d}" fill="${f}" ${sw?st(sw,c):''} ${ex}/>`;
const G=(x,y,s,c,ex='')=>`<g transform="translate(${x},${y}) scale(${s}) ${ex}">${c}</g>`;
const T=(x,y,t,s=30,a='middle',c='#222',b=700)=>`<text x="${x}" y="${y}" font-size="${s}" text-anchor="${a}" fill="${c}" font-weight="${b}">${t}</text>`;
const poly=p=>'M'+p.map(q=>q.map(v=>v.toFixed(2)).join(',')).join('L')+'Z';
const ypts=(x,y,r,rot=-90,k=.382)=>[...Array(10)].map((_,i)=>{const a=(rot+i*36)*Math.PI/180,q=i%2?r*k:r;return[x+q*Math.cos(a),y+q*Math.sin(a)]});
const yildiz=(x,y,r,f=C.sar,sw=3)=>D(poly(ypts(x,y,r,-90,.48)),f,sw);
function bayrak(x,y,g,sw=2,ay=true,ren='#E30A17'){ // Türk Bayrağı Kanunu 2893: en G, boy 1,5G
 return `<rect x="${x}" y="${y}" width="${1.5*g}" height="${g}" fill="${ren}"/>`+O(x+.5*g,y+g/2,.25*g,'#fff',0)+O(x+.5625*g,y+g/2,.2*g,ren,0)+D(poly(ypts(x+(.3625+1/3+.125)*g,y+g/2,.125*g,180)),'#fff',0)+`<rect x="${x}" y="${y}" width="${1.5*g}" height="${g}" fill="none" ${st(sw)}/>`}
const num=(x,y,n,f=C.yes,r=22)=>O(x,y,r,f,3)+T(x,y+r*.42,n,r*1.2,'middle','#111');
let cid=0;
function kafa(o){const h=o.sac||C.koyu,s=o.stil||'kisa';let a='',b='';const cap=`M-45,-2 C-54,-74 54,-74 45,-2 C40,-26 24,-34 4,-32 C-18,-30 -38,-26 -45,-2Z`;
 if(s=='uzun')a+=D('M-50,-20 C-52,-78 52,-78 50,-20 C54,20 62,50 56,78 L-56,78 C-62,50 -54,20 -50,-20Z',h);
 if(s=='kut')a+=D('M-50,-20 C-52,-76 52,-76 50,-20 L56,30 C40,42 -40,42 -56,30Z',h);
 if(s=='topuz')a+=O(0,-66,20,h);
 if(s=='at')a+=D('M34,-44 C78,-60 84,-6 66,34 C60,10 58,-8 34,-18Z',h)+O(41,-36,8,o.toka||C.kir,2.5);
 if(s=='orgu')for(const k of[-1,1]){for(const y of[14,34,54])a+=E(k*54,y,12,13,h,2.5);a+=O(k*54,69,7,C.kir,2)}
 b+=D('M-17,30V62H17V30Z',C.ten,2.5)+E(-43,0,8,11,C.ten,2.5)+E(43,0,8,11,C.ten,2.5)+E(0,-3,43,48,C.ten);
 if(o.sakal)b+=D('M-43,0 C-44,64 44,64 43,0 C36,18 22,16 0,16 C-22,16 -36,18 -43,0Z',h);
 if(s=='kasket')b+=D('M-45,4 L-44,-22 L-36,-22 L-38,4Z M45,4 L44,-22 L36,-22 L38,4Z',h,2)+D('M-48,-20 C-50,-72 50,-72 48,-20Z',o.sapka||'#8A7A66')+D('M-52,-20 C-30,-32 30,-32 52,-20 C36,-10 -36,-10 -52,-20Z','#6E604F');
 else if(s=='kel')b+=D('M-46,6 C-50,-20 -44,-40 -34,-44 L-34,-14Z M46,6 C50,-20 44,-40 34,-44 L34,-14Z',h,2);
 else if(s=='kivir')b+=[[-40,-14],[-38,-32],[-26,-47],[-8,-54],[11,-53],[28,-45],[39,-30],[41,-13],[-22,-32],[-2,-37],[19,-32]].map(([x,y])=>O(x,y,13,h,2.5)).join('')+D('M-36,-28 Q0,-62 36,-28 Q0,-44 -36,-28Z',h,0);
 else b+=D(cap,h);
 if(o.toka)b+=O(30,-40,8,o.toka,2.5);
 b+=O(-16,2,4.5,'#222',0)+O(16,2,4.5,'#222',0);
 if(o.gozluk)b+=O(-17,2,13,'none',2.5)+O(17,2,13,'none',2.5)+D('M-4,2H4','none',2.5);
 b+=o.biyik?D('M-24,20 C-14,10 -4,12 0,15 C4,12 14,10 24,20 C12,24 4,22 0,20 C-4,22 -12,24 -24,20Z',h,2)+D('M-8,30Q0,35 8,30','none',2.5):o.sakal?D('M-13,24Q0,36 13,24Z','#fff',2.5):D('M-13,20Q0,34 13,20','none',3);
 return [a,b]}
function yuz(x,y,r,o={}){const id='c'+(++cid);const[a,b]=kafa(o);const kap=o.kapuson?D('M-62,60 C-64,20 64,20 62,60Z',o.giysi):'';
 let gy=E(0,102,74,50,o.giysi||C.mav);if(o.yaka)gy+=D('M-18,52L0,76L18,52Z','#fff',2.5);if(o.hirka)gy+=D('M-14,54L0,74L14,54Z','#fff',2.5)+D('M0,74V100','none',2.5);if(o.kapuson)gy+=D('M-10,62V84M10,62V84','none',3);
 return `<clipPath id="${id}"><circle r="98"/></clipPath>`&&`<g transform="translate(${x},${y}) scale(${r/100})"><clipPath id="${id}"><circle r="99"/></clipPath><circle r="100" fill="${o.zemin||'#EEF4F8'}"/><g clip-path="url(#${id})"><g transform="translate(0,4)">${a}${kap}${gy}${b}</g></g><circle r="100" fill="none" stroke="${o.cer||K}" stroke-width="${o.cw||4}"/>${o.cer?'<circle r="'+(100+o.cw/2)+'" fill="none" stroke="'+K+'" stroke-width="3"/>':''}</g>`}
const TIP={dede:{stil:'kasket',sac:'#C9C9C9',biyik:1,giysi:'#8C9A6B',yaka:1},dede2:{stil:'kel',sac:'#D5D5D5',biyik:1,gozluk:1,giysi:'#7C8FA6',yaka:1},nine:{stil:'topuz',sac:'#EDEDED',gozluk:1,giysi:C.mor},anne:{stil:'uzun',sac:C.kes,giysi:C.tur},baba:{stil:'kisa',sac:C.koyu,giysi:C.mav,yaka:1}};
const GULEN=(x,y,r,f=C.sar)=>G(x,y,r/40,O(0,0,40,f,3.5)+O(-14,-9,5,'#222',0)+O(14,-9,5,'#222',0)+D('M-20,9Q0,32 20,9','none',4));
// tam boy basit insan figürü, taban ortası (x,y), boy h
const FIG=(x,y,h,f)=>G(x,y,h/100,O(0,-86,13,f,3.5)+D('M-13,-70 H13 Q22,-70 23,-60 L25,-36 H16 L14,-52 V0 H2 V-32 H-2 V0 H-14 V-52 L-16,-36 H-25 L-23,-60 Q-22,-70 -13,-70Z',f,3.5));
// nesne simgeleri, ~100 birim kutu, merkez 0,0
const S={
goz:D('M-50,0 Q0,-48 50,0 Q0,48 -50,0Z','#fff',4)+O(0,0,21,'#6B9BC9',3.5)+O(0,0,10,'#222',0)+O(5,-6,4,'#fff',0)+D('M-36,-28L-42,-38M-18,-38L-21,-50M0,-41V-53M18,-38L21,-50M36,-28L42,-38','none',4),
sus:D('M-52,-14 Q-26,-38 0,-26 Q26,-38 52,-14 Q28,14 0,14 Q-28,14 -52,-14Z','#E08A86',3.5)+D('M-50,-14Q0,-6 50,-14','none',4)+D('M-13,28 V-40 Q-13,-54 0,-54 Q13,-54 13,-40 V28Z',C.ten,3.5)+D('M-7,-36 V-42 Q-7,-49 0,-49 Q7,-49 7,-42 V-36Z','#fff',2)+D('M-24,56 V28 Q-24,18 -13,18 H26 Q36,18 36,30 V44 Q36,56 26,56Z',C.ten,3.5)+D('M13,20V38M24,20V38','none',3),
el:D('M-20,54V20H20V54Z',C.mor,3.5)+R(-27,-34,12,44,C.ten,6,3)+R(-13,-50,12,56,C.ten,6,3)+R(1,-52,12,56,C.ten,6,3)+R(15,-42,12,50,C.ten,6,3)+D('M27,2 L38,-16 Q46,-22 48,-12 L34,18 Q28,30 14,30 H-14 Q-27,30 -27,14 V-4 H27Z',C.ten,3)+D('M-25,-4H25V4H-25Z',C.ten,0),
otur:D('M-34,54V-22M-34,14H20M14,14V54','none',7,'#8A5A2B')+R(-38,-28,9,44,C.kah,3,3)+R(-36,10,56,9,C.kah,3,3)+D('M-26,-8 H24 Q30,-8 30,-2 V42 H16 V10 H-26Z',C.mav,3)+D('M-27,-22 H-4 V4 H-27Z',C.kir,3)+D('M-14,-14 L6,-4 L20,-8','none',7,C.ten)+D('M14,42 H38 Q38,52 30,52 H14Z','#555',3)+O(-14,-40,17,C.ten,3)+D('M-31,-38 C-34,-64 4,-66 3,-46 C-8,-48 -16,-46 -20,-36 L-26,-30Z',C.koyu,3)+O(-4,-40,2.4,'#222',0)+D('M-6,-31Q-2,-29 1,-32','none',2.2),
yatak:R(-54,-38,10,82,C.kah,3)+R(46,-10,10,54,C.kah,3)+R(-44,4,90,24,'#fff',3)+D('M-44,4 Q-44,-14 -32,-14 H-16 Q-8,-14 -8,4Z','#fff')+D('M-10,-4 H46 V28 H-10Z',pat('dik',C.mav,'#fff',12))+D('M-10,-4H4V28H-10Z','#CFE3F5'),
kitap:R(-52,38,104,9,C.kah,2)+R(-46,-26,16,64,C.kir,2)+R(-30,-38,14,76,C.sar,2)+R(-16,-20,18,58,pat('yatay',C.mav,'#fff',12),2)+R(2,-32,14,70,C.yes,2)+R(16,-22,16,60,C.mor,2)+R(32,-36,14,74,pat('cizgi',C.tur,'#fff',12),2),
sula:D('M-4,-12 Q26,-50 40,-6 L34,22','none',7,'#3E7A35')+D('M-22,-14 H28 L34,42 H-28Z',C.yes)+D('M-24,24 L-50,-20 L-42,-24 L-20,4Z',C.yes)+D('M-58,-18 L-36,-32 L-34,-26 L-54,-12Z','#4D8A40')+D('M-60,-4V6M-52,-2V10M-44,-8V2','none',4,C.mav),
sulacicek:'',
tabak:O(-8,0,40,'#fff')+O(-8,0,25,'#DCE9F4')+D('M46,50V4','none',7,'#8D949B')+E(46,-20,12,24,'#D3D8DD')+'',
supurge:D('M0,-56V4','none',9,C.kah)+D('M-14,2 H14 L30,52 H-30Z',C.sar)+D('M-14,2H14V12H-14Z',C.kir)+D('M-10,20L-16,50M0,20V50M10,20L16,50','none',3),
tencere:D('M-40,-12 H40 V30 Q40,42 28,42 H-28 Q-40,42 -40,30Z',C.kir)+R(-46,-20,92,10,'#D3D8DD',4)+D('M-34,-20 Q0,-42 34,-20Z','#D3D8DD')+O(0,-37,6,'#555')+D('M-40,2H-54V14H-40M40,2H54V14H40','none',5)+D('M-16,-48q-6,-6 0,-12M16,-48q-6,-6 0,-12','none',3.5,'#888'),
sepet:D('M-34,-6 C-34,-64 34,-64 34,-6','none',8,'#8A5A2B')+D('M-48,-6 H48 L40,44 H-40Z',pat('tugla','#D9A25F','#8A5A2B',18))+D('M-20,-8 H36 L28,18 L10,4 L-4,20Z','#fff')+D('M-10,-8L2,6M6,-8L16,2M22,-8L30,6',  'none',3.5,C.kir),
bisiklet:O(-34,18,25,'none',5)+O(34,18,25,'none',5)+D('M-34,18 L-14,-18 H22 L0,18Z','none',6,C.kir)+D('M34,18 L20,-28 H34 M0,18 L-17,-28 M-28,-29H-8','none',5)+O(0,18,6,C.sar),
oyun:D('M-46,-6 L-16,-20 L14,-6 V30 L-16,46 L-46,30Z','#fff')+D('M-46,-6L-16,8L14,-6M-16,8V46','none',3)+E(-16,-6,6,3.5,'#222',0)+O(-36,10,4,'#222',0)+O(-26,28,4,'#222',0)+O(-6,14,4,'#222',0)+O(4,18,4,'#222',0)+O(-6,30,4,'#222',0)+O(4,4,4,'#222',0)+D('M18,46 H54 Q50,34 42,30 L40,4 H32 L30,30 Q22,34 18,46Z',C.kir)+O(36,-8,14,C.kir)};
S.sulacicek=G(-26,-6,.8,S.sula)+D('M34,14 V-14','none',4,'#3E7A35')+D('M34,6q12,-2 14,-12q-12,0 -14,12','#7CBF69',2)+[0,72,144,216,288].map(a=>O(34+9*Math.cos(a/57.3),-24+9*Math.sin(a/57.3),7,C.kir,2)).join('')+O(34,-24,5,C.sar,2)+D('M16,14 H52 L46,46 H22Z','#C97B4A');
const agac=(x,y,s=1,f=C.yes)=>G(x,y,s,D('M-7,0V-34H7V0Z',C.kah)+D('M0,-104 C22,-108 36,-92 32,-76 C46,-66 40,-40 20,-40 C10,-30 -10,-30 -20,-40 C-40,-40 -46,-66 -32,-76 C-36,-92 -22,-108 0,-104Z',f));
const ev=(x,y,w,h,cat,o={})=>{const c=w*.5;let s=R(x-w/2,y-h,w,h,o.duv||C.kre,0,3)+D(`M${x-w/2-w*.09},${y-h} L${x},${y-h-w*.42} L${x+w/2+w*.09},${y-h}Z`,cat);s+=R(x-w*.1,y-h*.55,w*.2,h*.55,C.kah,2,2.5)+R(x-w*.38,y-h*.72,w*.19,w*.19,C.su,0,2.5)+R(x+w*.19,y-h*.72,w*.19,w*.19,C.su,0,2.5);return s};
const okul=(x,y,s=1)=>G(x,y,s,R(-90,-80,180,80,'#F7E3B0')+D('M-98,-80 L-86,-104 H86 L98,-80Z','#C76B4B')+R(-30,-104,60,104,'#FBF0CF')+D('M-38,-104 L0,-132 L38,-104Z','#C76B4B')+O(0,-84,12,'#fff',2.5)+D('M0,-84V-92M0,-84H6','none',2.5)+R(-15,-40,30,40,C.kah,0,2.5)+D('M0,-40V0','none',2)+[-80,-55,38,63].map(a=>R(a,-58,18,24,C.su,0,2.5)).join(''));
const direk=(x,y,h,g)=>D(`M${x},${y}V${y-h}`,'none',5,'#777')+bayrak(x+2,y-h+3,g,1.6);
const park=(x,y,s=1)=>G(x,y,s,D('M-100,0 L-84,-84 H-16 L0,0 M-84,-84 L-68,0 M-16,-84 L-32,0','none',6,C.kir)+D('M-62,-84V-28M-40,-84V-28','none',3)+R(-66,-30,30,8,C.sar,2,2.5)+D('M30,0 V-78 M50,0V-78 M30,-14H50M30,-32H50M30,-50H50','none',5,'#666')+D('M26,-78 H54 C76,-70 74,-14 116,-8 V0 C66,-2 62,-52 26,-66Z',C.mav,3));
const firin=(x,y,s=1)=>G(x,y,s,R(-74,-84,148,84,'#F3D9B4')+R(-80,-96,160,14,C.kah)+D('M-74,-82 H74 L84,-58 H-84Z',pat('dik','#fff',C.tur,24))+R(-64,-48,84,36,'#EAF4FB',0,2.5)+[-50,-24,2].map(a=>E(a,-22,12,8,'#D99A4E',2.5)+D(`M${a-5},-26l3,6M${a+2},-27l3,6`,'none',2)).join('')+R(32,-50,28,50,'#8A5A2B',0,2.5));
const kisiArka=(x,y,s=1)=>G(x,y,s,D('M-14,-30V0H-2V-26H2V0H14V-30Z','#4A5F86',2.5)+D('M-18,-66 H18 L26,-36 L18,-32 L15,-46 V-28 H-15 V-46 L-18,-32 L-26,-36Z',C.kir,2.5)+O(0,-80,16,C.koyu,2.5)+D('M-6,-66H6','none',4,C.ten));
let W={};
async function uret(kod,cizim){const d='/tmp/w/ciz/'+kod;fs.mkdirSync(d,{recursive:true});const sec=process.argv[2];
 for(const [ad,[w,h,s]] of Object.entries(cizim)){if(sec&&!`${kod}_${ad}`.includes(sec))continue;
  await global.pg.setContent(`<style>*{margin:0}body{background:#fff}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>${Object.values(defs).join('')}</defs>${s}</svg>`);
  await (await global.pg.$('svg')).screenshot({path:`${d}/${kod}_${ad}_y.png`})}}
async function basla(f){const b=await chromium.launch();global.pg=await b.newPage({viewport:{width:1000,height:1000},deviceScaleFactor:2});try{await f()}finally{await b.close()}}
const olc=(t,s,b=700)=>global.pg.evaluate(([t,s,b])=>{const c=document.createElement('canvas').getContext('2d');c.font=`${b} ${s}px "DejaVu Sans"`;return c.measureText(t).width},[t,s,b]);
module.exports={K,C,st,pat,R,O,E,D,G,T,poly,ypts,yildiz,bayrak,num,yuz,kafa,TIP,GULEN,FIG,S,agac,ev,okul,direk,park,firin,kisiArka,uret,basla,olc,fs};
module.exports.basla_olc=()=>global.pg.evaluate(()=>{const c=document.createElement('canvas').getContext('2d'),o={};for(const b of[400,700]){c.font=`${b} 100px "DejaVu Sans"`;o[b]={};for(const k of ' ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZabcçdefgğhıijklmnoöprsştuüvyzqwx0123456789.,:;?!()-–—’‘“”•=/✓✗')o[b][k]=c.measureText(k).width/100}return o});
module.exports.defsAl=()=>Object.values(defs).join('');
