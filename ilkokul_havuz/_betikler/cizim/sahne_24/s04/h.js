const n=require('./nes.js');const{C,poly,yildiz,M,A,N2}=n;const fs=require('fs');
const K='#3a3a3a';const f1=v=>Math.round(v*10)/10;
const st=(w=2.6,c=K)=>`stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
const R=(x,y,w,h,f='#fff',r=0,sw=2.6,ex='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${sw?st(sw):''} ${ex}/>`;
const O=(x,y,r,f='#fff',sw=2.6,ex='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${sw?st(sw):''} ${ex}/>`;
const E=(x,y,a,b,f='#fff',sw=2.6,ex='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" ${sw?st(sw):''} ${ex}/>`;
const D=(d,f='none',sw=2.6,c=K,ex='')=>`<path d="${d}" fill="${f}" ${sw?st(sw,c):''} ${ex}/>`;
const L=(d,w=2.6,c=K)=>D(d,'none',w,c);
const G=(x,y,s,c,rot=0,sx=1)=>`<g transform="translate(${x},${y}) rotate(${rot}) scale(${s*sx},${s})">${c}</g>`;
const T=(x,y,t,s=28)=>`<text x="${x}" y="${y}" font-size="${s}" text-anchor="middle" fill="#222" font-weight="700">${t}</text>`;
const rng=s=>()=>{s=(s*16807)%2147483647;return s/2147483647};
const dk=(h,k=.82)=>'#'+[1,3,5].map(i=>Math.min(255,Math.round(parseInt(h.substr(i,2),16)*k)).toString(16).padStart(2,'0')).join('');
let cid=0;const clip=(shape,ic)=>{const i='q'+(++cid);return `<clipPath id="${i}">${shape}</clipPath><g clip-path="url(#${i})">${ic}</g>`};
// daire + koyu hilal
const yuv=(x,y,r,f,sw=2.6)=>O(x,y,r,f,0)+D(`M${x+r*.35},${y-r*.94}A${r},${r} 0 1 1 ${x-r*.8},${y+r*.6}A${r*1.12},${r*1.12} 0 0 0 ${x+r*.35},${y-r*.94}Z`,dk(f),0)+O(x,y,r,'none',sw);
// koyu bölgeli yol: yol, renk, gölge yolu
const DG=(d,f,g,sw=2.6)=>clip(`<path d="${d}"/>`,D(d,f,0)+D(g,dk(f),0))+D(d,'none',sw);
const kol=(p,w,f)=>{const d='M'+p.map(q=>q.join(',')).join('L');return L(d,w+5)+L(d,w,f)};
const egri=(a,b,c,w,f)=>{const d=`M${a}Q${b} ${c}`;return L(d,w+5)+L(d,w,f)};
// ---- KİŞİ
const TEN='#F3CBA3';
function kafa(o){const h=o.sac||'#4a372c',h2=dk(h,.75),s=o.stil||'kisa',[bx,by]=o.bak||[0,0];const ten=o.ten||TEN;let a='',b='';
 if(s=='uzun')a+=D('M-49,-14C-56,-72 56,-72 49,-14C52,20 58,46 52,66C30,74 -30,74 -52,66C-58,46 -52,20 -49,-14Z',h);
 if(s=='kut')a+=D('M-50,-14C-54,-72 54,-72 50,-14L54,32C38,42 -38,42 -54,32Z',h);
 if(s=='orgu')for(const k of[-1,1])a+=[10,30,50].map(y=>E(k*52,y,11,12,h)).join('')+O(k*52,65,6,o.toka||C.kir,2)+D(`M${k*52-6},70L${k*52},88L${k*52+6},70Z`,h);
 if(s=='at')a+=D('M30,-40C62,-62 84,-28 72,6C68,26 60,34 52,38C56,16 52,-6 30,-22Z',h)+O(36,-32,8,o.toka||C.kir);
 b+=E(-44+bx*.4,2,8,11,ten)+E(44+bx*.4,2,8,11,ten)+D('M-43,-6C-44,-60 44,-60 43,-6C44,28 24,47 0,47C-24,47 -44,28 -43,-6Z',ten);
 if(o.sakal)b+=D('M-43,-2C-46,66 46,66 43,-2C38,16 24,18 0,16C-24,18 -38,16 -43,-2Z',o.sakal);
 b+=E(-26+bx,18+by,7,4.5,'#F0A890',0)+E(26+bx,18+by,7,4.5,'#F0A890',0);
 if(s=='bere')b+='';
 else if(s=='kel')b+=D('M-46,6C-50,-20 -42,-36 -36,-42L-37,-10ZM46,6C50,-20 42,-36 36,-42L37,-10Z',h);
 else if(s=='kisa')b+=D('M-46,-4C-56,-66 -14,-64 2,-60C30,-66 54,-48 46,-4C42,-18 38,-26 30,-30C10,-24 -14,-26 -30,-34C-36,-26 -42,-18 -46,-4Z',h)+L('M-18,-54Q-10,-44 -8,-34M10,-56Q14,-46 24,-38',2,h2);
 else if(s=='kivir')b+=D('M-46,-2C-60,-14 -58,-34 -46,-38C-48,-56 -28,-62 -18,-56C-8,-68 12,-68 20,-57C36,-62 50,-50 46,-38C58,-32 58,-14 46,-2C46,-18 40,-24 32,-28C22,-20 8,-32 0,-26C-10,-20 -22,-32 -32,-26C-40,-22 -44,-14 -46,-2Z',h);
 else b+=D('M-46,-2C-56,-68 56,-68 46,-2C42,-20 32,-30 16,-32C-4,-20 -28,-22 -36,-22C-42,-16 -44,-10 -46,-2Z',h)+L('M16,-32Q20,-46 14,-54',2,h2);
 if(o.sapka)b+=D('M-51,-16C-56,-82 56,-82 51,-16Z',o.sapka)+D('M-52,-14C-30,-26 40,-28 56,-14C42,-4 -36,-4 -52,-14Z',dk(o.sapka));
 if(o.kapuson)b+=D('M-46,20C-62,-6 -58,-64 0,-66C58,-64 62,-6 46,20C44,-20 40,-40 0,-42C-40,-40 -44,-20 -46,20Z',o.kapuson);
 if(o.toka&&s!='orgu'&&s!='at')b+=O(32,-36,7,o.toka);
 const ka=o.agiz=='saskin';
 b+=O(-16+bx,0+by,5,'#26221f',0)+O(16+bx,0+by,5,'#26221f',0)+O(-14.4+bx*1.02,-2+by,1.6,'#fff',0)+O(17.6+bx*1.02,-2+by,1.6,'#fff',0)+(ka?L(`M${-24+bx},${-11+by}Q${-17+bx},${-20+by} ${-10+bx},${-16+by}M${10+bx},${-14+by}Q${17+bx},${-17+by} ${24+bx},${-9+by}`,2.8,h2):L(`M${-23+bx},${-13+by}Q${-16+bx},${-18+by} ${-9+bx},${-14+by}M${9+bx},${-14+by}Q${16+bx},${-18+by} ${23+bx},${-13+by}`,2.8,h2));
 if(o.gozluk)b+=O(-17+bx,by,12,'none',2.4)+O(17+bx,by,12,'none',2.4)+L(`M${-5+bx},${by}H${5+bx}`,2.4);
 b+=L(`M${-2+bx*1.3},${9+by}Q${2+bx*1.5},${13+by} ${4+bx*1.2},${9+by}`,2.2,'#a8704a');
 const mx=bx*1.1,my=by;if(o.biyik)b+=D(`M${-20+mx},${20+my}Q${-8+mx},${9+my} ${mx},${14+my}Q${8+mx},${9+my} ${20+mx},${20+my}Q${mx},${22+my} ${-20+mx},${20+my}Z`,o.biyik,2);
 b+=ka?E(mx,26+my,6,4.5,'#8E3B34',2):o.agiz=='acik'?D(`M${-12+mx},${20+my}Q${mx},${18+my} ${12+mx},${20+my}Q${10+mx},${38+my} ${mx},${38+my}Q${-10+mx},${38+my} ${-12+mx},${20+my}Z`,'#8E3B34',2.2)+D(`M${-9+mx},${21+my}H${9+mx}L${8+mx},${25+my}H${-8+mx}Z`,'#fff',0):L(`M${-12+mx},${22+my}Q${mx},${34+my} ${12+mx},${22+my}`,2.8);
 return[a,b]}
// taban (x,y), s ölçek; kol: [[dirsek,el],[dirsek,el]] gövde birimi; bac: [[kalça,diz,ayak]...]
function kisi(x,y,s,o={}){const[a,b]=kafa(o),B=o.bs||1,g=o.giysi||C.mav,ten=o.ten||TEN,alt=o.alt||'#4A6A96',ay=o.ayak||'#E9E4DA';const gg=dk(g);let c='';
 const bac=o.bac||[[[-15,146],[-16,190],[-16,232]],[[15,146],[16,190],[16,232]]];const yon=o.yon||[-1,1];
 const elb=o.tip=='elbise';
 bac.forEach((q,i)=>{c+=kol(q,elb||o.sort?15:21,(elb||o.sort)&&!o.pant?ten:alt);if(o.sort&&!elb)c+=kol([q[0],q[1]],24,alt);const[fx,fy]=q[2],k=yon[i];
  if(o.cizme)c+=D(`M${fx-k*13},${fy-38}H${fx+k*13}V${fy+4}Q${fx+k*30},${fy+4} ${fx+k*28},${fy+16}H${fx-k*13}Z`,o.cizme);else c+=D(`M${fx-k*12},${fy-6}H${fx+k*9}Q${fx+k*28},${fy-2} ${fx+k*27},${fy+16}H${fx-k*13}Z`,ay)+L(`M${fx-k*12},${fy+11}H${fx+k*26}`,2)});
 const K1=o.kol||[];const def=[[[-47,108],[-49,146]],[[47,108],[49,146]]];
 const kl=i=>{const k=K1[i]||def[i],om=[i?31:-31,72];const w=15;let z=kol([om,...k],w,o.uzunkol?g:ten);if(!o.uzunkol){const q=k[0];z+=kol([om,[f1(om[0]+(q[0]-om[0])*.72),f1(om[1]+(q[1]-om[1])*.72)]],19,g)}z+=O(...k[k.length-1],9.5,ten);return z};
 const ark=o.arkakol||[];
 [0,1].forEach(i=>{if(ark.includes(i))c+=kl(i)});
 c+=D('M-12,38V62H12V38Z',ten);
 if(elb)c+=DG('M-15,56H15Q34,58 38,72L32,118L50,192H-50L-32,118L-38,72Q-34,58 -15,56Z',g,'M14,50Q30,120 34,200H60V50Z')+L('M-32,118Q0,126 32,118',2.4);
 else c+=DG('M-15,56H15Q34,58 38,74L35,154H-35L-38,74Q-34,58 -15,56Z',g,'M18,50Q26,110 20,160H50V50Z');
 c+=D('M-15,56Q0,72 15,56',ten);
 if(o.onluk)c+=D(elb?'M-20,78H20L24,118L36,182H-36L-24,118Z':'M-20,80H20L26,118V152H-26V118Z','#fff')+L('M-20,78L-14,60M20,78L14,60M-24,118H24',2.4)+D('M-12,136H12V156H-12Z','#EFEAE0',2);
 if(o.hirka)c+=D('M-12,57L0,80L12,57Z','#fff')+L('M0,80V153',2.4)+[95,115,135].map(q=>O(7,q,2.4,'#fff',1.4)).join('');
 if(o.dugme)c+=L('M0,68V153',2.4)+[84,106,128].map(q=>O(7,q,3,'#fff',1.6)).join('');
 if(o.tulum)c+=D('M-24,86H24V120H35V154H-35V120H-24Z',o.tulum)+L('M-24,88L-28,60M24,88L28,60',8,K)+L('M-24,88L-28,60M24,88L28,60',4,o.tulum)+R(-11,96,22,18,dk(o.tulum),2,2);
 let on='';[0,1].forEach(i=>{if(!ark.includes(i))on+=kl(i)});
 const govde=`<g transform="translate(0,${45*(1-B)}) scale(${B})">${c}</g>`,kolG=`<g transform="translate(0,${45*(1-B)}) scale(${B})">${on}${o.elde||''}</g>`;
 const taban=45+(248-45)*B;
 return G(x,y,s,`<g transform="translate(0,${-taban})">${a+govde}${o.kolust?b+kolG:kolG+b}</g>`,0,o.ters?-1:1)}
// ---- ZEMİN
const gokcim=(w,h,u,o={})=>{const r=rng(o.t||7);let s=R(0,0,w,h,o.gok||'#D5EBF7',0,0);if(o.bulut!==0)s+=(o.bulut||[[150,70,1],[700,55,.8]]).map(b=>bulut(...b)).join('');
 if(o.tepe!==0)s+=D(o.tepe||`M0,${u-40}C${w*.15},${u-100} ${w*.3},${u-90} ${w*.45},${u-34}C${w*.6},${u-96} ${w*.85},${u-110} ${w},${u-50}V${u+4}H0Z`,'#BBDDA5',2.2);
 s+=R(-5,u,w+10,h-u+5,o.cim||'#A9D487',0,2.2);for(let i=0;i<(o.n??26);i++){const x=20+r()*(w-40),y=u+18+r()*(h-u-26);s+=L(`M${f1(x-6)},${f1(y)}l-3,-9M${f1(x)},${f1(y)}v-12M${f1(x+6)},${f1(y)}l3,-9`,2,'#6FA552')}return s};
function bulut(x,y,s=1,f='#fff'){return G(x,y,s,D('M-60,16C-78,14 -78,-10 -56,-12C-54,-34 -22,-38 -12,-24C0,-40 36,-34 36,-12C58,-16 68,14 48,16Z',f,2.2))}
const agac=(x,y,s=1,f='#7FBF62',g='#A5703F')=>G(x,y,s,DG('M-13,0C-8,-30 -10,-60 -12,-84H12C10,-60 8,-30 15,0Z',g,'M3,-90Q2,-40 6,4H30V-90Z')+DG('M-4,-206C30,-216 58,-192 56,-168C84,-158 86,-116 60,-106C52,-78 14,-74 0,-86C-20,-72 -54,-80 -58,-104C-86,-114 -84,-156 -58,-166C-60,-194 -30,-212 -4,-206Z',f,'M30,-215C40,-160 30,-110 -40,-88L-20,-60L100,-70V-215Z')+L('M-34,-150q8,-10 16,0M2,-170q8,-10 16,0M-10,-120q8,-10 16,0M-42,-116q6,-8 12,0',2.4,dk(f,.7)));
const cam=(x,y,s=1,f='#5E9A63')=>G(x,y,s,DG('M-9,0V-34H9V0Z','#8A5A34','M1,-40H12V4H1Z')+['M-62,-30Q0,-16 62,-30L36,-84H-36Z','M-50,-76Q0,-64 50,-76L28,-126H-28Z','M-38,-118Q0,-108 38,-118L0,-182Z'].map(d=>DG(d,f,'M6,-190Q20,-100 14,-10H80V-190Z')).join(''));
const oda=(w,h,u,duvar='#F6E7C8',zemin='#D9A871',o={})=>{let s=R(0,0,w,h,duvar,0,0);if(o.serit)for(let x=20;x<w;x+=60)s+=R(x,0,26,u,o.serit,0,0);s+=R(-5,u-16,w+10,16,'#fff',0,2.2)+R(-5,u,w+10,h-u+5,zemin,0,2.2);
 if(o.karo){for(let y=u+(h-u)/2;y<h;y+=(h-u)/2)s+=L(`M0,${y}H${w}`,1.8,dk(zemin,.85));for(let i=-8;i<18;i++)s+=L(`M${w/2+(i-5)*90},${u}L${w/2+(i-5)*140},${h}`,1.8,dk(zemin,.85))}
 else{let j=0;for(let y=u+22;y<h;y+=26){s+=L(`M0,${y}H${w}`,1.8,dk(zemin,.8));for(let x=(j%2)*110+60;x<w;x+=230)s+=L(`M${x},${y}v26`,1.8,dk(zemin,.8));j++}}return s};
// önden, hafif üstten masa: üst yüz y1..y2
const masa=(w,h,y1,y2,f='#D9A25F',o={})=>{const g=dk(f),a=o.a??-20,b=o.b??w+20,i=o.i??50;let s='';if(o.ayak)s+=[[a+26,30],[b-56,30]].map(q=>R(q[0],y2+20,q[1],o.ayak-y2-20,g)).join('');
 s+=D(`M${a+i},${y1}H${b-i}L${b},${y2}H${a}Z`,f)+(o.dam!==0?[.3,.62].map((k,j)=>L(`M${a+i*(1-k)+60+j*90},${y1+(y2-y1)*k}H${a+i*(1-k)+260+j*160}M${b-420+j*70},${y1+(y2-y1)*(k+.16)}h${180-j*40}`,1.8,dk(f,.86))).join(''):'')+R(a,y2,b-a,o.k||22,g);if(o.dolap)s+=R(a,y2+(o.k||22),b-a,h-y2,o.dolap)+Array.from({length:4},(_,j)=>R(j*w/4+18,y2+50,w/4-36,h-y2-70,dk(o.dolap,1.06),4,2.2)+O(j%2?j*w/4+34:(j+1)*w/4-34,y2+80,5,'#777',2)).join('');return s};
const golge=(x,y,a,b=a*.16)=>E(x,y,a,b,'#000',0,'opacity=".13"');
const pencere=(x,y,w,h,ic='',f='#D5EBF7')=>R(x-8,y-8,w+16,h+16,'#fff',3)+R(x,y,w,h,f,0,2.2)+clip(`<rect x="${x}" y="${y}" width="${w}" height="${h}"/>`,ic)+R(x,y,w,h,'none',0,2.2)+R(x+w/2-4,y,8,h,'#fff',0,2)+R(x,y+h/2-4,w,8,'#fff',0,2)+R(x-16,y+h+8,w+32,12,'#fff',3);
// paneller
const panel=(n,w,h,fn,o={})=>{const b=o.b??16,P=(900-b*(n-1))/n;let s='';for(let i=0;i<n;i++){const x=i*(P+b);s+=`<g transform="translate(${x},0)">`+clip(`<rect width="${P}" height="${h}" rx="10"/>`,`<g transform="translate(0,${-(o.ust||0)})">${fn(i,P,h+(o.ust||0))}</g>`)+R(1.5,1.5,P-3,h-3,'none',10,3)+'</g>'+(o.et?T(x+P/2,h+42,o.et[i],30):'')}return[900,h+(o.et?58:0),s]};
// ---- TERAZİ: (x,y) taban ortası; e>0 sağ aşağı; içerik kefe tabanı ortası 0,0
const terazi=(x,y,s,e,sol,sag,o={})=>{const c=o.c||'#4F8FCB',c2=dk(c),W=o.w||180,H=o.h||250,kd=o.ip||120,q=o.kefe||92;const r=e*Math.PI/180,dx=W*Math.cos(r),dy=W*Math.sin(r);
 const kefe=(kx,ky,ic)=>L(`M${kx},${ky}L${kx-q+6},${ky+kd}M${kx},${ky}L${kx+q-6},${ky+kd}`,2.4)+(o.arka||'')+E(kx,ky+kd,q,11,dk(c,1.15),2.6)+G(kx,ky+kd+3,1,ic)+D(`M${kx-q},${ky+kd}Q${kx},${ky+kd+20} ${kx+q},${ky+kd}Q${kx+q*.7},${ky+kd+40} ${kx},${ky+kd+40}Q${kx-q*.7},${ky+kd+40} ${kx-q},${ky+kd}Z`,c)+D(`M${kx+q},${ky+kd}Q${kx+q*.7},${ky+kd+40} ${kx},${ky+kd+40}Q${kx+q*.5},${ky+kd+30} ${kx+q},${ky+kd}Z`,c2,0)+O(kx,ky,6,'#D3D8DD');
 return G(x,y,s,D(`M-80,0Q-76,-26 -20,-30H20Q76,-26 80,0Z`,c)+D('M10,-29H20Q76,-26 80,0H30Q30,-20 10,-29Z',c2,0)+D(`M-80,0Q-76,-26 -20,-30H20Q76,-26 80,0Z`)+D(`M-10,-28L-7,${-H}H7L10,-28Z`,c)+D(`M2,-28V${-H}H7L10,-28Z`,c2,0)+`<g transform="translate(0,${-H}) rotate(${e})">`+D(`M${-W-8},-5L0,-14L${W+8},-5V5L0,10L${-W-8},5Z`,c)+D(`M0,0H${W+8}V5L0,10Z`,c2,0)+D(`M${-W-8},-5L0,-14L${W+8},-5V5L0,10L${-W-8},5Z`)+'</g>'+O(0,-H,12,'#F5C842')+kefe(-dx,-H-dy,sol)+kefe(dx,-H+dy,sag))};
// ---- küçük nesneler (taban ortası 0,0 ise "t")
const Z={};
Z.kup=(a,f)=>R(-a/2,-a,a,a,f,3)+D(`M${-a/2+a*.72},${-a+1}H${a/2-1}V-1H${-a/2+a*.72}Z`,dk(f),0)+R(-a/2,-a,a,a,'none',3)+D(`M${-a/2+1.3},${-a*.8}V${-a+3}Q${-a/2+1.3},${-a+1.3} ${-a/2+3},${-a+1.3}H${a/2-3}V${-a*.8}Z`,dk(f,1.2),0)+R(-a/2,-a,a,a,'none',3);
Z.elma=(r=26,f='#D94B45')=>DG(`M0,${-r*1.5}C${r*.5},${-r*1.95} ${r*1.25},${-r*1.6} ${r*1.1},${-r*.8}C${r},${-r*.1} ${r*.5},${r*.1} 0,0C${-r*.5},${r*.1} ${-r},${-r*.1} ${-r*1.1},${-r*.8}C${-r*1.25},${-r*1.6} ${-r*.5},${-r*1.95} 0,${-r*1.5}Z`,f,`M${r*.5},${-r*2}Q${r*1},${-r*.6} ${-r*.4},0L${r},${r}L${r*2},${-r*2}Z`)+L(`M0,${-r*1.5}Q0,${-r*1.9} ${r*.2},${-r*2.1}`,3.4,'#7A4B2A')+D(`M${r*.1},${-r*1.75}Q${r*.4},${-r*2.3} ${r*.95},${-r*2.05}Q${r*.7},${-r*1.6} ${r*.1},${-r*1.75}Z`,C.yes,2);
Z.armut=(s=1,f='#F2CF45')=>G(0,0,s,DG('M-4,-52C10,-54 12,-40 14,-30C18,-20 26,-14 24,2C22,16 10,18 0,18C-10,18 -24,16 -24,2C-26,-14 -16,-20 -13,-30C-11,-40 -12,-52 -4,-52Z',f,'M8,-60C8,-20 20,0 -14,18L10,30L40,20V-60Z')+L('M0,-52Q-2,-62 4,-70',3.4,'#7A4B2A')+D('M2,-60Q12,-74 26,-68Q18,-56 2,-60Z',C.yes,2));
Z.portakal=(r=28,f='#F08F2E')=>yuv(0,-r,r,f)+[[-.4,-1.3],[-.1,-.8],[-.55,-.8],[-.2,-1.5]].map(q=>O(q[0]*r,q[1]*r,1.5,dk(f,.75),0)).join('')+D(`M0,${-r*1.9}Q${r*.35},${-r*2.45} ${r*.85},${-r*2.1}Q${r*.5},${-r*1.7} 0,${-r*1.9}Z`,C.yes,2)+O(0,-r*1.9,3,'#5b7a3a',1.4);
Z.ceviz=(r=22,f='#C28A52')=>DG(`M0,${-r*1.95}C${r*.9},${-r*2} ${r*1.15},${-r*1.3} ${r*1.05},${-r*.8}C${r},${-r*.2} ${r*.5},0 0,0C${-r*.5},0 ${-r},${-r*.2} ${-r*1.05},${-r*.8}C${-r*1.15},${-r*1.3} ${-r*.9},${-r*2} 0,${-r*1.95}Z`,f,`M${r*.5},${-r*2.1}Q${r},${-r*.5} ${-r*.2},0L${r*2},${r}V${-r*2.2}Z`)+L(`M0,${-r*1.95}Q${r*.22},${-r} 0,0`,3)+L(`M${-r*.35},${-r*1.65}Q${-r*.7},${-r*1.4} ${-r*.45},${-r*1.05}T${-r*.6},${-r*.45}M${-r*.8},${-r*1.25}q${r*.15},${r*.25} 0,${r*.5}M${r*.4},${-r*1.65}Q${r*.75},${-r*1.35} ${r*.5},${-r}T${r*.55},${-r*.4}M${r*.85},${-r*1.2}q${-r*.15},${r*.25} 0,${r*.45}`,1.8,'#7a4d22');
Z.kestane=(r=20)=>DG(`M0,${-r*2}C${r*.3},${-r*1.6} ${r*1.2},${-r*1.5} ${r*1.1},${-r*.6}C${r},0 ${-r},0 ${-r*1.1},${-r*.6}C${-r*1.2},${-r*1.5} ${-r*.3},${-r*1.6} 0,${-r*2}Z`,'#8A4A24',`M${r*.4},${-r*2}Q${r*.8},${-r*.8} 0,0H${r*2}V${-r*2}Z`)+D(`M${-r*.98},${-r*.38}Q0,${-r*.72} ${r*.98},${-r*.38}Q${r*.6},0 0,-1Q${-r*.6},0 ${-r*.98},${-r*.38}Z`,'#E0BC8C',2);
Z.kaset=()=>'';
Z.cicekbardak=()=>'';
Z.sut=(w,h)=>{const n=w*.36,b=h*.68;const d=`M${-n},${-h}H${n}V${-h*.82}C${n},${-h*.74} ${w/2},${-h*.74} ${w/2},${-b*.86}V-8Q${w/2},0 ${w/2-8},0H${-w/2+8}Q${-w/2},0 ${-w/2},-8V${-b*.86}C${-w/2},${-h*.74} ${-n},${-h*.74} ${-n},${-h*.82}Z`;return D(d,'#E4F1F8',0)+clip(`<path d="${d}"/>`,R(-w,-h*.86,w*2,h,'#FFFEFA',0,2)+R(w*.24,-h*.85,w,h,'#E3E6E8',0,0))+D(d)+R(-n-3,-h-h*.06,2*n+6,h*.09,C.kir,3)};
Z.kutuk=()=>'';
Z.top=(r=30,f=C.sar)=>yuv(0,-r,r,f)+L(`M${-r*.94},${-r*1.3}Q0,${-r*.75} ${r*.94},${-r*1.3}M${-r*.3},${-r*1.95}Q${r*.3},${-r} ${-r*.3},${-r*.05}`,2);
Z.top2=(r=30)=>clip(`<circle cx="0" cy="${-r}" r="${r}"/>`,O(0,-r,r,'#fff',0)+D(`M0,${-2*r}C${r*.7},${-1.6*r} ${r*.7},${-.4*r} 0,0H${-r*2}V${-2*r}ZM0,${-2*r}C${-r*.7},${-1.6*r} ${-r*.7},${-.4*r} 0,0L${-2*r},0V${-2*r}Z`,C.kir,2.2,K,'fill-rule="evenodd"')+D(`M${r},${-1.9*r}Q${r*.55},${-r} ${r},${-.1*r}Z`,C.kir,2.2))+O(0,-r,r,'none');
Z.koli=(w,h,o={})=>{const f='#D3A06A',g=dk(f);const d=o.d||26;if(o.acik)return D(`M${-w/2},${-h}L${-w/2+16},${-h-d}H${w/2-16}L${w/2},${-h}Z`,dk(f,.6))+(o.ic||'')+D(`M${-w/2},${-h}L${-w/2-34},${-h+20}L${-w/2-22},${-h-d+6}L${-w/2+16},${-h-d}ZM${w/2},${-h}L${w/2+34},${-h+20}L${w/2+22},${-h-d+6}L${w/2-16},${-h-d}Z`,dk(f,1.1))+R(-w/2,-h,w,h,f)+R(w/2-w*.24,-h+1.3,w*.24-1.3,h-2.6,g,0,0)+(o.kapak!==0?D(`M${-w/2},${-h}H${w/2}L${w/2-8},${-h+(o.kp||34)}H${-w/2+8}Z`,dk(f,1.1)):'')+R(-w/2,-h,w,h,'none');
 return D(`M${-w/2},${-h}L${-w/2+20},${-h-d}H${w/2-20}L${w/2},${-h}Z`,dk(f,1.1))+R(-w/2,-h,w,h,f)+R(w/2-w*.24,-h+1.3,w*.24-1.3,h-2.6,g,0,0)+R(-w/2,-h,w,h,'none')+D(`M-13,${-h-d}H13L14,${-h}V${-h+36}H-14V${-h}Z`,'#EBD9A8',2.2)+L(`M-14,${-h}H14M0,${-h-d}V${-h}`,2)};
Z.tabak=(a,b=a*.36)=>E(0,0,a,b,'#fff')+E(0,b*.08,a*.7,b*.66,'#EEF1F3',2);
Z.kedi=(f,k)=>N2.kedi(f,k);
const temel={K,C,st,R,O,E,D,L,G,T,rng,dk,clip,yuv,DG,kol,egri,TEN,kafa,kisi,gokcim,bulut,agac,cam,oda,masa,golge,pencere,panel,terazi,Z,M,A,N2,poly,yildiz,f1};
async function bas(set){const sec=process.argv.slice(2);await n.basla(async()=>{const ad=[];for(const[k,f]of Object.entries(set)){if(sec.length&&!sec.some(q=>k.endsWith(q+'_y')))continue;const[w,h,s]=f();const defs=Object.values(n.defs||{}).join('');
 await global.pg.setViewportSize({width:900,height:1000});await global.pg.setContent(`<style>*{margin:0}body{background:#fff}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>${defs}</defs><rect width="${w}" height="${h}" fill="#fff"/>${s}</svg>`);await(await global.pg.$('svg')).screenshot({path:`/tmp/w/ciz/s04/png/${k}.png`});ad.push([k,h])}
 for(let i=0;i<ad.length;i+=6){const p=ad.slice(i,i+6);await global.pg.setViewportSize({width:1840,height:600});await global.pg.setContent('<style>*{margin:0}body{display:grid;grid-template-columns:900px 900px;gap:14px;align-content:start;height:auto;font:18px sans-serif;width:1814px}img{width:900px}</style>'+p.map(q=>`<div>${q[0]}<br><img src="data:image/png;base64,${fs.readFileSync(`/tmp/w/ciz/s04/png/${q[0]}.png`).toString('base64')}"></div>`).join(''));
 await(await global.pg.$('body')).screenshot({path:`/tmp/w/ciz/s04/temas_${i/6}.png`,scale:'css'})}})}
module.exports={...temel,bas};
