const l=require('/tmp/w/ciz/m2a/lib.js');const OG=require('/tmp/w/ciz/_h2/og.js'),OT=require('/tmp/w/ciz/_betik_t2/ortak.js');
const {K,c,R,C,E,L,P,Q,T,G,N,arr,eye,wood,page}=l;const fs=require('fs');
const MR='#26417a';
// kalınlığı az boya deseni
const PT=`<pattern id="q1" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#5B9BD5"/><rect width="4" height="14" fill="#fff"/></pattern><pattern id="q2" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#F7CB45"/><circle cx="8" cy="8" r="2.8" fill="#8a6a10"/></pattern><pattern id="q3" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#6DBB6A"/><rect width="14" height="4" fill="#fff"/></pattern><pattern id="q4" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#E8604F"/><path d="M0 0L16 16M16 0L0 16" stroke="#fff" stroke-width="2.2"/></pattern><pattern id="q5" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#A57CC9"/><rect width="4" height="14" fill="#fff"/></pattern>`;
const q=i=>`url(#q${i})`;
const run=async(set,only)=>{const {chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:1200,height:1100}});let n=0;
 for(const [k,v] of Object.entries(set)){if(only&&only.length&&!only.some(o=>k.endsWith(o)))continue;const d=`/tmp/w/ciz/e4/cik/${k.split('_')[0]}`;fs.mkdirSync(d,{recursive:true});if(/undefined|NaN/.test(v[2]))console.log('BOZUK',k,v[2].match(/.{60}(undefined|NaN).{40}/)?.[0]);
 const dd=Object.values({...OG.defs,...OT.defs}).join('');
 await p.setContent(`<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="${v[0]}" height="${v[1]}" font-family="DejaVu Sans" style="display:block;background:#fff"><defs>${PT}${dd}</defs>${v[2]}</svg>`);
 // taşma: tuval dışına çıkan yazı
 const t=await p.evaluate(([W,H])=>[...document.querySelectorAll('text')].filter(e=>{const r=e.getBoundingClientRect();return r.left<2||r.right>W-2||r.top<-4||r.bottom>H+4}).map(e=>e.textContent),[v[0],v[1]]);if(t.length)console.log('TAŞAN',k,t);
 await p.locator('svg').screenshot({path:`${d}/${k}_y.png`});n++}
 await b.close();console.log(n)};
// ahşap pano
const pano=(x,y,w,h,ic='#FFF6E0')=>R(x,y,w,h,wood,10)+R(x+14,y+14,w-28,h-28,ic,5)+[[7,7],[w-7,7],[7,h-7],[w-7,h-7]].map(a=>C(x+a[0],y+a[1],3.5,'#777')).join('');
const direk=(x,y,h)=>R(x-9,y,18,h,'#9A6B3F');
const tl=(x,y,s,z=34,f='#222')=>T(x,y,s,z,{a:'start',f});
const etiket=(x,y,s,f='#FFE9A8',z=36)=>{const w=s.length*z*.72+50;return P(`M${x-w/2+22} ${y-32}H${x+w/2}V${y+32}H${x-w/2+22}L${x-w/2} ${y}Z`,f)+C(x-w/2+22,y,6,'#fff')+T(x+12,y,s,z)};
const agac=(x,y,s=1,f=c.g)=>G(x,y,s,R(-8,-34,16,34,'#A06F45')+C(-20,-52,24,f)+C(20,-52,24,f)+C(0,-78,28,f)+`<circle cx="0" cy="-56" r="20" fill="${f}"/>`);
const cam=(x,y,s=1)=>G(x,y,s,R(-7,-20,14,20,'#8a5a2c')+P('M-38 -20L0 -70L38 -20Z','#3E8F45')+P('M-30 -48L0 -100L30 -48Z','#55A65A'));
const bulut=(x,y,s=1,f='#fff')=>G(x,y,s,P('M-60 24C-86 24 -88 -12 -60 -14C-58 -46 -12 -52 0 -28C16 -44 50 -34 48 -8C76 -10 80 24 52 24Z',f));
const gunes=(x,y,s=1)=>G(x,y,s,N(8,i=>{const a=i*Math.PI/4;return L(46*Math.cos(a),46*Math.sin(a),64*Math.cos(a),64*Math.sin(a),7,'#E39A1C')})+C(0,0,34,c.y));
const yag=(x,y,s=1)=>bulut(x,y-10,s,'#B9C6D2')+G(x,y,s,[[-38,40],[-6,50],[26,40],[-22,66],[12,72]].map(a=>P(`M${a[0]} ${a[1]-16}q10 14 0 20q-10 -6 0 -20Z`,'#3F8FD4')).join(''));
const kar=(x,y,s=1)=>bulut(x,y-10,s,'#E3E9EE')+G(x,y,s,[[-38,40],[2,44],[40,38],[-18,68],[22,70]].map(a=>N(3,i=>{const t=i*Math.PI/3;return L(a[0]-10*Math.cos(t),a[1]-10*Math.sin(t),a[0]+10*Math.cos(t),a[1]+10*Math.sin(t),3.5,'#2F74B8')})).join(''));
const ruzgar=(x,y,s=1)=>G(x,y,s,Q('M-66 -18H22C46 -18 44 -52 22 -50C10 -48 10 -36 20 -34M-50 4H50C78 4 76 40 52 38C40 36 40 24 50 22M-66 26H8C28 26 26 56 8 54C-2 52 -2 42 6 41',7,'#5B87A8'));
// alt alta işlem: satırlar dize; '#' kutu, '*' damla, ' ' boş
const damla=(x,y,f,s=1)=>G(x,y,s,P('M-30 -6C-36 -30 -12 -28 -4 -36C6 -44 20 -34 22 -24C40 -24 38 -4 30 4C40 20 22 32 10 26C2 38 -18 34 -18 24C-36 26 -38 6 -30 -6Z',f)+C(38,-34,5,f)+C(-36,-32,4,f)+C(40,26,4,f));
const suda=(x,y,s=1)=>G(x,y,s,P('M0 -44C8 -24 30 -8 30 12A30 30 0 0 1 -30 12C-30 -8 -8 -24 0 -44Z','#7FC3EA')+Q('M-16 12Q-15 24 -3 27',4,'#fff'));
const alt=(x,y,rows,op,z=64,f='#222',w=z*.95,lh=z*1.3)=>{let b='';const n=Math.max(...rows.map(r=>r.length));rows.forEach((r,j)=>{[...r].forEach((ch,i)=>{const X=x+(n-r.length+i+.5)*w,Y=y+(j+(j==rows.length-1&&j>1?.25:0))*lh;b+=ch==' '?'':ch=='#'?R(X-w*.42,Y-z*.55,w*.84,z*1.1,'#fff',4,'stroke-dasharray="8 7"'):ch=='*'?damla(X,Y,'#4A86C8',z/64):ch=='~'?suda(X,Y,z/64):T(X,Y,ch,z,{f})})});
 const k=rows.length>2?rows.length-2:rows.length-1;b+=T(x-w*.55,y+(k)*lh,op,z,{f})+L(x-w*.95,y+(k+.62)*lh,x+n*w+6,y+(k+.62)*lh,5,f);return b};
const defter=(x,y,w,h,g=64,t=70)=>page(x,y,w,h,{g,t});
const grafik=(o)=>{const x0=160,x1=870,yt=o.bas?100:40,h=o.h||420,y0=yt+h,Y=v=>y0-v/o.mx*h;let b=T(450,48,o.bas,38);for(let v=0;v<=o.mx;v+=o.st)b+=L(x0,Y(v),x1,Y(v),1.8,'#b4bbc2')+T(x0-16,Y(v),v,27,{a:'end'});
 const a=(x1-x0)/o.k.length,w=o.bw||100;o.k.forEach((k,i)=>{const X=x0+a*(i+.5);b+=R(X-w/2,Y(o.v[i]),w,y0-Y(o.v[i]),o.f[i])+(o.deg?T(X,Y(o.v[i])-24,o.v[i],34).replace('<text','<text paint-order="stroke" stroke="#fff" stroke-width="9"'):'')+T(X,y0+32,k,30)});
 b+=L(x0,yt-16,x0,y0,5)+L(x0,y0,x1,y0,5);if(o.ek)b+=`<text transform="translate(52 ${(yt+y0)/2}) rotate(-90)" font-size="29" font-weight="bold" text-anchor="middle" fill="#222">${o.ek}</text>`;return [900,y0+66,b]};
const kalem=(x,y,s,ro)=>G(x,y,s,l.pencil(),ro);
const bot=(x,y,s,f='#A06F45')=>G(x,y,s,P('M-34 -80H18V-14Q58 -10 60 24V34H-34Z',f)+R(-38,34,102,14,'#4a3b30',4)+R(-40,-92,64,22,'#F0DCC2',9)+Q('M4 -52H22M4 -34H22M6 -16H24',4,'#fff'));
const kazak=(x,y,s,f=c.b)=>G(x,y,s,P('M-36 -78Q0 -56 36 -78L66 -62L92 34L62 44L50 0V78H-50V0L-62 44L-92 34L-66 -62Z',f)+Q('M-36 -78Q0 -56 36 -78',8,'#fff')+Q('M-48 20L-32 4L-16 20L0 4L16 20L32 4L48 20M-48 38L-32 22L-16 38L0 22L16 38L32 22L48 38',5,'#fff')+Q('M-50 66H50',3));
const mont=(x,y,s,f=c.r)=>G(x,y,s,P('M-34 -80H34L64 -62L92 40L64 50L52 4V86H-52V4L-64 50L-92 40L-64 -62Z',f)+P('M-34 -80L0 -58L34 -80L42 -56L14 -36L0 -58L-14 -36L-42 -56Z','#F0DCC2')+L(0,-56,0,86,3)+[-20,12,44,72].map(a=>C(9,a,5,c.y)).join('')+Q('M-42 34H-18M20 34H42',5)+Q('M-82 22L-60 30M82 22L60 30',4));
const elbise=(x,y,s,f=c.pk)=>G(x,y,s,P('M-30 -84L-22 -64Q0 -50 22 -64L30 -84L52 -72L44 -34L30 -26L34 -4L74 84H-74L-34 -4L-30 -26L-44 -34L-52 -72Z',f)+R(-34,-10,68,13,c.m,3)+[[-28,34],[8,28],[38,54],[-46,66],[-8,62]].map(a=>C(a[0],a[1],6,'#fff')).join(''));
const hasir=(x,y,s)=>G(x,y,s,E(0,26,92,24,'#EBCB7C')+P('M-46 26C-50 -52 50 -52 46 26Q0 42 -46 26Z','#F3DB98')+P('M-47 12Q0 28 47 12L46 28Q0 44 -46 28Z',c.r)+Q('M-24 -26Q0 -36 24 -26M-34 -8Q0 4 34 -8',2.5,'#B98B3D'));
const bere=(x,y,s,f=c.o)=>G(x,y,s,P('M-56 28C-60 -58 60 -58 56 28Z',f)+R(-64,22,128,28,'#fff',10)+N(7,i=>L(-48+i*16,26,-48+i*16,46,3,'#999'))+C(0,-46,16,'#fff')+Q('M-22 -28Q-30 0 -28 20M22 -28Q30 0 28 20M0 -30V20',3));
const boncuk=(x,y,w,h,r,seed=3)=>{let b='';const cl=[c.r,c.b,c.y,c.g,'#A57CC9',c.o];let j=0;for(let Y=y+h-r-2;Y>y+r*.5;Y-=r*1.75,j++)for(let i=0,X=x+r+3+(j%2?r:0);X<x+w-r;X+=r*2.05,i++)b+=C(X,Y,r,cl[(i*seed+j*5+i*i)%6]);return b};
const okulB=(x,y,s,duv,cat)=>G(x,y,s,R(-110,-90,220,90,duv)+P('M-120 -90L-104 -118H104L120 -90Z',cat)+R(-36,-120,72,120,'#FBF0CF')+P('M-46 -120L0 -156L46 -120Z',cat)+C(0,-98,14)+Q('M0 -98V-107M0 -98H7',2.5)+R(-18,-46,36,46,'#A06F45')+L(0,-46,0,0)+[-98,-66,46,78].map(a=>R(a,-66,22,30,'#CDE6F7')).join(''));
module.exports={...l,OG,OT,MR,q,run,pano,direk,tl,etiket,agac,cam,bulut,gunes,yag,kar,ruzgar,damla,suda,alt,defter,grafik,kalem,bot,kazak,mont,elbise,hasir,bere,boncuk,okulB};
