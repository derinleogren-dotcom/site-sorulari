const P='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/s4a/';const n=require(P+'nes.js');const {chromium}=require('/opt/node-tools/node_modules/playwright');
const {A,N2}=n,N=n.N;const K='#3a3a3a';
const C={kir:'#D94B45',mav:'#4F8FCB',sar:'#F5C842',yes:'#6BAF5B',tur:'#EE8F3F',mor:'#9A78BE',kah:'#A8733F',ten:'#F3CBA3',gri:'#B9BEC4',gok:'#CDE8F6',cim:'#A9D18A',cimk:'#8DBE6D',kum:'#F3E0AE',su:'#8CC8E8',ahsap:'#D9A66B',kre:'#FBF3DF'};
let cid=0;
const koyu=(h,k=.82)=>(h=h.length==4?'#'+h[1]+h[1]+h[2]+h[2]+h[3]+h[3]:h,'#')+[1,3,5].map(i=>Math.round(Math.min(255,parseInt(h.slice(i,i+2),16)*k)).toString(16).padStart(2,'0')).join('');
const st=(w=2.6,c=K)=>`stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
const D=(d,f='none',w=2.6,c=K)=>`<path d="${d}" fill="${f}" ${w?st(w,c):''}/>`;
const ln=(d,w=2.6,c=K)=>D(d,'none',w,c);
const el=(x,y,a,b=a)=>`M${x-a},${y}A${a},${b} 0 1 1 ${x+a},${y}A${a},${b} 0 1 1 ${x-a},${y}Z`;
const rr=(x,y,w,h,r=0)=>r?`M${x+r},${y}H${x+w-r}Q${x+w},${y} ${x+w},${y+r}V${y+h-r}Q${x+w},${y+h} ${x+w-r},${y+h}H${x+r}Q${x},${y+h} ${x},${y+h-r}V${y+r}Q${x},${y} ${x+r},${y}Z`:`M${x},${y}H${x+w}V${y+h}H${x}Z`;
const klip=(d,ic)=>{const i='h2k'+(++cid);return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})">${ic}</g>`};
// iki tonlu biçim: koyu taban + kaydırılmış ana renk
const Z=(d,f,dx=-5,dy=-4,w=2.6,fk)=>D(d,fk||koyu(f),0)+klip(d,`<path d="${d}" fill="${f}" transform="translate(${dx},${dy})"/>`)+D(d,'none',w);
const G=(x,y,s,c,a=0,sy)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${s},${sy??Math.abs(s)})">${c}</g>`;
const T=(x,y,t,s=28)=>`<text x="${x}" y="${y}" font-size="${s}" text-anchor="middle" font-weight="700" fill="#222">${t}</text>`;
const rnd=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const dizi=(n,f)=>[...Array(n)].map((_,i)=>f(i)).join('');
// ---- kişi
const KES='#6B4226',SIY='#3F342E',SARI='#D9A441';
function bas(o){const h=o.sac||KES,s=o.stil||'kisa',lx=o.lx||0,ly=o.ly||0,t=o.ten||C.ten;let a='',b='';const hz=(d)=>Z(d,h,-4,-3);
 const yuz='M-36,-6C-36,-46 36,-46 36,-6C36,20 18,38 0,38C-18,38 -36,20 -36,-6Z';
 if(s=='uzun')a+=hz('M-40,-10C-46,-58 46,-58 40,-10C42,16 50,40 44,58C20,68 -20,68 -44,58C-50,40 -42,16 -40,-10Z');
 if(s=='kut')a+=hz('M-41,-8C-46,-58 46,-58 41,-8C44,10 46,22 42,32C20,40 -20,40 -42,32C-46,22 -44,10 -41,-8Z');
 if(s=='at')a+=hz('M22,-34C54,-54 72,-20 58,16C54,28 46,30 44,22C46,0 38,-14 24,-20Z')+D(el(31,-31,6,6),o.toka||C.kir);
 if(s=='orgu')for(const k of[-1,1])a+=hz(`M${k*34},4Q${k*52},8 ${k*46},22Q${k*56},30 ${k*46},40Q${k*54},50 ${k*44},58Q${k*32},54 ${k*36},42Q${k*28},32 ${k*36},24Z`)+D(el(k*44,60,6,5),o.toka||C.kir)+D(`M${k*44},64l-7,14h14Z`,h);
 if(o.arka){b+=D(el(-37,0,6,9),t)+D(el(37,0,6,9),t)+hz(s=='kisa'?'M-38,2C-48,-58 48,-58 38,2C36,24 24,32 0,32C-24,32 -36,24 -38,2Z':'M-40,2C-48,-58 48,-58 40,2C42,20 44,34 38,42C20,50 -20,50 -38,42C-44,34 -42,20 -40,2Z');return[a,b]}
 if(o.esarp){b+=Z('M-42,-4C-46,-58 46,-58 42,-4C42,22 46,36 50,52Q26,74 0,76Q-26,74 -50,52C-46,36 -42,22 -42,-4Z',o.esarp);b+=D('M-28,-4C-28,-38 28,-38 28,-4C28,20 14,34 0,34C-14,34 -28,20 -28,-4Z',t)+ln('M-32,30Q-4,56 38,40M-24,52Q0,64 26,56',2.4,koyu(o.esarp,.6))}
 else b+=D(el(-37,0,6,9),t)+D(el(37,0,6,9),t)+Z(yuz,t,-3,-2,2.6,koyu(t,.9));
 for(const k of[-1,1]){b+=`<ellipse cx="${k*21+lx}" cy="${13+ly}" rx="6" ry="4" fill="#EBA58A"/>`+`<ellipse cx="${k*13+lx}" cy="${ly}" rx="4" ry="5.2" fill="#222"/><circle cx="${k*13+lx+1.4}" cy="${ly-1.8}" r="1.4" fill="#fff"/>`+ln(`M${k*19+lx},${-10+ly}Q${k*13+lx},${-14+ly} ${k*7+lx},${-11+ly}`,2.4,koyu(h,.8))}
 b+=ln(`M${lx-2},${8+ly}q3,3 5,0`,2,'#A86E4B');
 if(o.biyik)b+=D(`M${lx},${13+ly}C${lx-8},${8+ly} ${lx-18},${12+ly} ${lx-22},${20+ly}C${lx-12},${22+ly} ${lx-4},${20+ly} ${lx},${17+ly}C${lx+4},${20+ly} ${lx+12},${22+ly} ${lx+22},${20+ly}C${lx+18},${12+ly} ${lx+8},${8+ly} ${lx},${13+ly}Z`,h,2)+ln(`M${lx-7},${24+ly}q7,5 14,0`,2.4);
 else b+=o.saskin?D(el(lx,20+ly,5,6),'#A33',2):D(`M${lx-10},${17+ly}Q${lx},${31+ly} ${lx+10},${17+ly}Q${lx},${20+ly} ${lx-10},${17+ly}Z`,'#B5423C',2.2);
 if(!o.esarp){if(s=='kisa')b+=hz('M-38,0C-50,-56 -10,-60 4,-54C40,-56 46,-26 38,0C36,-12 32,-20 26,-25C14,-16 -4,-20 -14,-27C-24,-24 -34,-14 -38,0Z');
  else if(s=='kivir')b+=hz('M-38,2C-50,-4 -48,-20 -41,-24C-46,-40 -30,-50 -22,-46C-16,-60 8,-60 14,-49C28,-56 42,-42 38,-28C50,-22 48,-2 38,2C36,-10 30,-16 24,-20C16,-14 8,-16 2,-22C-6,-14 -18,-14 -24,-20C-32,-16 -36,-8 -38,2Z');
  else b+=hz('M-40,4C-48,-58 48,-58 40,4C36,-12 26,-22 6,-28C-10,-20 -32,-18 -40,4Z')}
 if(o.toka&&s!='at'&&s!='orgu')b+=D('M22,-36l-12,-8v16Z M22,-36l12,-8v16Z',o.toka,2.2);
 if(o.firinci)b+=Z('M-34,-24V-46C-60,-54 -46,-88 -22,-78C-12,-98 16,-98 22,-78C48,-88 58,-54 34,-46V-24Q0,-34 -34,-24Z','#FFFFFF',-5,-4,2.6,'#DDE3E8')+ln('M-34,-42Q0,-52 34,-42M-14,-48V-62M10,-49V-64',2.2);
 if(o.kasket)b+=Z('M-42,-16C-52,-56 44,-64 44,-20Z',o.kasket)+Z('M-44,-14C-20,-28 24,-30 50,-16C36,-8 -30,-8 -44,-14Z',koyu(o.kasket,.85))+ln('M0,-50C-8,-40 -10,-30 -8,-24',2);
 return[a,b]}
const kol=(a,h,L,yon,sl,kalin,kisa,ten)=>{let dx=h[0]-a[0],dy=h[1]-a[1],d=Math.hypot(dx,dy);const m=2*L*.995;if(d>m){dx*=m/d;dy*=m/d;d=m}const q=Math.sqrt(L*L-d*d/4),mx=a[0]+dx/2-yon*dy/d*q,my=a[1]+dy/2+yon*dx/d*q,hx=a[0]+dx,hy=a[1]+dy;
 const p=`M${a[0]},${a[1]}Q${mx+(mx-a[0]-dx/2)*.25},${my+(my-a[1]-dy/2)*.25} ${hx},${hy}`,ex=mx-(dx?0:0);const p1=`M${a[0]},${a[1]}L${a[0]+(mx-a[0])*.75},${a[1]+(my-a[1])*.75}`;
 const el_=D(el(hx,hy,kalin*.55),ten);
 return kisa?ln(p,kalin-1,K)+ln(p,kalin-6,ten)+el_+ln(p1,kalin+6)+ln(p1,kalin+1,sl):el_+ln(`M${a[0]},${a[1]}Q${mx},${my} ${a[0]+dx*.88},${a[1]+dy*.88}`,kalin+5)+ln(`M${a[0]},${a[1]}Q${mx},${my} ${a[0]+dx*.88},${a[1]+dy*.88}`,kalin,sl)};
/* o: b(oy) 'c'|'y', ust renk, alt renk, giy: 'elbise'|'uzunelbise'|'etek'|'pantolon', kisa, onluk, yelek, hirka, ayak, sol/sag el hedefi, tut:(önde çizilecek), otur */
function kisi(x,y,s,o={}){const y1=o.b=='y',H=y1?{r:.8,hy:-268,sy:-220,sx:35,bel:-150,kal:-128,L:52,k:19}:{r:1,hy:-214,sy:-160,sx:25,bel:-112,kal:-94,L:40,k:16};
 const u=o.ust||C.mav,al=o.alt||'#4A6A9A',ten=o.ten||C.ten,ay=o.ayak||'#5A4636',cor=o.cor;let S='';const[a,b]=bas(o);const bs=c=>G(o.bx||0,H.hy,H.r,c,o.egim||0);
 S+=bs(a);const sx=H.sx,sy=H.sy;
 const bacak=(g,renk,bas)=>[-1,1].map(k=>Z(rr(k*g-9,bas,18,-bas-8,3),renk,-4,0)+D(k<0?`M${k*g+9},-12H${k*g-9}Q${k*g-24},-6 ${k*g-22},2H${k*g+9}Z`:`M${k*g-9},-12H${k*g+9}Q${k*g+24},-6 ${k*g+22},2H${k*g-9}Z`,ay)).join('');
 const boyun=D(rr(-9,H.hy+24*H.r,18,sy-H.hy-24*H.r+4),ten);
 const govde=`M-${sx-6},${sy-8}Q-${sx+8},${sy-6} -${sx+6},${sy+16}L-${sx+1},${H.kal}H${sx+1}L${sx+6},${sy+16}Q${sx+8},${sy-6} ${sx-6},${sy-8}Q0,${sy+2} -${sx-6},${sy-8}Z`;
 if(o.otur){S+=boyun+Z(govde,u)+[-1,1].map(k=>D(el(k*52,-60,17,9),ay)).join('')+Z(`M-${sx+2},-112H${sx+2}C${sx+40},-104 74,-70 62,-58Q0,-40 -62,-58C-74,-70 -${sx+40},-104 -${sx+2},-112Z`,o.giy=='elbise'?u:al)}
 else if(o.giy=='elbise'||o.giy=='etek'){const e=o.giy=='elbise'?u:al,d=y1?-62:-42;S+=bacak(12,o.corap||ten,d-20)+boyun+Z(`M-${sx+1},${H.bel}H${sx+1}L${sx+22},${d}Q0,${d+12} -${sx+22},${d}Z`,e)+ln(`M-10,${H.bel+22}L-16,${d}M12,${H.bel+22}L18,${d}`,2,koyu(e,.6))+Z(govde.replace(`${H.kal}H`,`${H.bel+8}H`),u)}
 else if(o.giy=='uzunelbise')S+=bacak(13,ten,-30)+boyun+Z(`M-${sx-6},${sy-8}Q-${sx+8},${sy-6} -${sx+6},${sy+16}L-${sx-2},${H.bel}L-${sx+20},-16Q0,-6 ${sx+20},-16L${sx-2},${H.bel}L${sx+6},${sy+16}Q${sx+8},${sy-6} ${sx-6},${sy-8}Q0,${sy+2} -${sx-6},${sy-8}Z`,u)+ln(`M-12,${H.bel+30}L-18,-20M14,${H.bel+30}L20,-20`,2,koyu(u,.6));
 else S+=[-1,1].map(k=>D(k<0?`M-2,-12H-24Q-40,-6 -38,2H-2Z`:`M2,-12H24Q40,-6 38,2H2Z`,ay)).join('')+boyun+Z(`M-${sx+1},${H.kal-6}H${sx+1}L${sx-1},-10H3L0,${H.kal+30}L-3,-10H-${sx-1}Z`,al)+Z(govde,u);
 if(!o.arka){if(o.hirka)S+=D(`M-10,${sy-5}L0,${sy+26}L10,${sy-5}Q0,${sy+2} -10,${sy-5}Z`,'#fff',2.2)+ln(`M0,${sy+26}V${o.giy=='etek'?H.bel+6:H.kal}`,2.2)+dizi(3,i=>D(el(5,sy+36+i*(y1?18:10),2.2),'#fff',1.4));
 else if(o.yelek)S+=klip(govde,D(`M-60,${sy-20}H-6L-10,${H.kal}H-60ZM60,${sy-20}H6L10,${H.kal}H60Z`,o.yelek,2.4))+D(govde);
 else S+=ln(`M-13,${sy-7}Q0,${sy+9} 13,${sy-7}`,2.2);
 if(o.onluk){const g=y1?1:.8;S+=ln(`M-${18*g},${sy+22}L-${sx-10},${sy-6}M${18*g},${sy+22}L${sx-10},${sy-6}`,4,koyu(o.onluk,.7))+Z(`M-${20*g},${sy+20}H${20*g}L${24*g},${H.bel}H${sx+3}L${sx+6},-56Q0,-46 -${sx+6},-56L-${sx+3},${H.bel}H-${24*g}Z`,o.onluk,-4,-3,2.6,koyu(o.onluk,.88))+ln(`M-${sx},${H.bel}H${sx}`,2)}}
 S+=bs(b)+(o.arkatut||'');
 const L=o.sol||[-(sx+12),sy+H.L*1.98],Rr=o.sag||[sx+12,sy+H.L*1.98];S+=(o.tut||'');
 S+=kol([-(sx+1),sy+9],L,H.L,o.solB??-1*-1,o.kolr||u,H.k,o.kisa,ten)+kol([sx+1,sy+9],Rr,H.L,o.sagB??-1,o.kolr||u,H.k,o.kisa,ten);
 if(!o.yelek&&!o.arkasiz)for(const k of[-1,1])S+=D(el(k*(sx-3),sy+9,H.k*.52,H.k*.5),u,0);
 return G(x,y,s,S+(o.onde||''))}
// ---- mekân
const gok=(h,f=C.gok,w=900)=>D(rr(0,0,w,h),f,0);
const bulut=(x,y,s=1)=>G(x,y,s,Z('M-60,16C-84,14 -80,-14 -56,-12C-52,-38 -16,-40 -6,-22C8,-42 46,-32 44,-8C70,-12 76,14 54,16Z','#FFFFFF',-3,-6,2.4,'#DCE8EF'));
const gunes=(x,y,r=34)=>dizi(10,i=>{const a=i*36/57.3;return ln(`M${x+Math.cos(a)*(r+9)},${y+Math.sin(a)*(r+9)}L${x+Math.cos(a)*(r+22)},${y+Math.sin(a)*(r+22)}`,4,'#D9A02C')})+Z(el(x,y,r),'#F9D55A');
const zemin=(d,f=C.cim)=>D(d,f,2.4);
const ot=(x,y,s=1,c='#5F9447')=>G(x,y,s,ln('M-8,0Q-9,-10 -14,-15M0,0V-19M8,0Q9,-10 14,-14',2.6,c));
const otlar=(l)=>l.map(p=>ot(...p)).join('');
const agac=(x,y,s=1,f='#74B35E')=>G(x,y,s,Z('M-16,0C-10,-30 -12,-60 -12,-90H12C12,-60 10,-30 18,0Z','#A8733F')+ln('M0,-70L-22,-96M2,-60L24,-92',7,'#8A5A2B')+Z('M-20,-84C-54,-76 -78,-104 -62,-130C-84,-156 -58,-192 -30,-186C-20,-214 24,-214 34,-186C64,-190 82,-156 64,-130C78,-102 52,-76 22,-84C8,-74 -8,-74 -20,-84Z',f,-8,-8)+ln('M-34,-150q10,-10 20,0M6,-166q10,-10 20,0M-10,-116q10,-10 20,0M30,-122q8,-8 16,0',2.4,koyu(f,.6)));
const cali=(x,y,s=1,f='#7DB765')=>G(x,y,s,Z('M-60,0C-78,-20 -58,-42 -38,-36C-30,-60 6,-62 14,-42C36,-54 62,-32 54,-16C64,-10 62,0 58,0Z',f,-5,-6)+ln('M-30,-20q7,-7 14,0M8,-24q7,-7 14,0',2.2,koyu(f,.6)));
const tahtaUst=(x,y,w,h,f=C.ahsap,n=5,sd=7)=>{const r=rnd(sd),q=h/n;let s=D(rr(x,y,w,h),f,0);for(let i=0;i<n;i++){if(i%2)s+=D(rr(x,y+i*q,w,q),koyu(f,.94),0);s+=ln(`M${x},${y+i*q}H${x+w}`,2.2,koyu(f,.6));for(let j=0;j<3;j++){const a=x+r()*w*.85,b=y+i*q+q*(.25+r()*.5),l=40+r()*90;s+=ln(`M${a},${b}q${l/2},${-6+r()*12} ${l},0`,2,koyu(f,.76))}}return s};
const duvar=(h,f='#F6E7CB',des=0,w=900)=>D(rr(0,0,w,h),f,0)+(des==1?dizi(Math.ceil(w/60),i=>D(rr(i*60,0,30,h),koyu(f,.96),0)):des==2?dizi(Math.ceil(h/50),j=>ln(`M0,${j*50}H${w}`,2,koyu(f,.88))+dizi(Math.ceil(w/90)+1,i=>ln(`M${i*90+(j%2)*45},${j*50}v50`,2,koyu(f,.88)))):'');
async function bas_(is,out='png'){const sec=process.argv.slice(2);const b=await chromium.launch(),p=await b.newPage({viewport:{width:1000,height:900},deviceScaleFactor:2});
 for(const k in is){if(sec.length&&!sec.some(z=>k.includes(z)))continue;const[w,h,s]=is[k]();await p.setContent(`<style>*{margin:0}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${s}</svg>`);if(/NaN|undefined/.test(s))console.log('UYARI',k);await(await p.$('svg')).screenshot({path:`${out}/${k}.png`})}await b.close()}
module.exports={K,C,koyu,st,D,ln,el,rr,klip,Z,G,T,rnd,dizi,KES,SIY,SARI,kisi,gok,bulut,gunes,zemin,ot,otlar,agac,cali,tahtaUst,duvar,bas_,A,N,N2,M:n.M};
