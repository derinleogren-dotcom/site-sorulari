const P0=require('./p.js'),H=require('./og.js'),EK=require('./ek3a.js'),fs=require('fs');const M=P0.M;
const{K,C,st,pat,R,O,E,D,G,T,poly,ypts,yildiz,bayrak,yuz,S,agac,ev,okul,kafa}=H;const{ln,N,B,LV,lev,dlev}=H;
const GRI='#E9ECEF',YES2='#A9CF92',YOL='#CFC9BE';
// yazı: beyaz haleli
const TH=(x,y,t,s=30,a='middle',c='#222')=>`<text x="${x}" y="${y}" font-size="${s}" text-anchor="${a}" fill="${c}" font-weight="700" stroke="#fff" stroke-width="7" stroke-linejoin="round" paint-order="stroke">${t}</text>`;
const TT=(x,y,t,s=30,a='middle',c='#222',lh=1.05,f=T)=>t.split('\n').map((q,i)=>f(x,y+i*s*lh,q,s,a,c)).join('');
const etk=(x,y,t,w,h=44,f='#fff',s=30,c='#222')=>R(x-w/2,y-h/2,w,h,f,8,2.5)+T(x,y+s*.34,t,s,'middle',c);
const rot=(x,y,a,s)=>`<g transform="translate(${x},${y}) rotate(${a})">${s}</g>`;
// hava simgeleri ±50
const bul=(f='#fff',y=0)=>D(`M-34,${22+y}C-56,${22+y} -56,${-8+y} -34,${-8+y}C-34,${-34+y} 0,${-40+y} 8,${-20+y}C26,${-30+y} 42,${-14+y} 36,${-2+y}C56,${-2+y} 54,${22+y} 36,${22+y}Z`,f,3.5);
const dam=(x,y,k=.42)=>G(x,y,k,D('M0,-34C8,-16 24,-4 24,14A24,24 0 0 1 -24,14C-24,-4 -8,-16 0,-34Z','#3F8FD4',5));
const tane=(x,y,r=13)=>G(x,y,1,[0,60,120].map(a=>`<path d="M0,${-r}V${r}M${-r*.35},${-r*.95}L0,${-r*.6}L${r*.35},${-r*.95}M${-r*.35},${r*.95}L0,${r*.6}L${r*.35},${r*.95}" fill="none" ${st(3,'#2C78B8')} transform="rotate(${a})"/>`).join(''));
const HV={gunes:[...Array(8)].map((_,i)=>`<path d="M0,-33V-48" ${st(7,'#D9931B')} transform="rotate(${i*45})"/>`).join('')+O(0,0,25,C.sar,3.5),
bulut:bul('#DDE4EA',8),
yagmur:bul('#C4D0DB',-14)+dam(-24,30)+dam(0,38)+dam(24,30),
kar:bul('#fff',-14)+tane(-26,30)+tane(0,39)+tane(26,30),
ruzgar:ln('M-46,-12H16C38,-12 38,-42 18,-42C8,-42 4,-34 8,-28M-46,6H32C52,6 52,32 34,32C24,32 20,24 24,18M-40,24H4C18,24 18,44 4,44C-3,44 -6,39 -4,34',6,'#4A6F8F'),
sis:[-34,-12,10,32].map((y,i)=>ln(`M${-46+(i%2)*10},${y}H${46-((i+1)%2)*8}`,9,'#8C98A3')).join(''),
karma:bul('#C4D0DB',-14)+dam(-38,28,.36)+tane(-14,36,11)+dam(11,28,.36)+tane(36,36,11),
firtina:bul('#7D8894',-14)+dam(-28,28)+dam(28,28)+D('M4,6L-12,30H0L-8,52L16,24H4L12,6Z',C.sar,2.5)};
// yapı/doğa: taban ortası 0,0; ~140x105
const cam=(x,y,s=1,f='#4F9A5B')=>G(x,y,s,R(-6,-20,12,20,C.kah,0,2.5)+D('M0,-104L26,-66H14L34,-40H20L40,-16H-40L-20,-40H-34L-14,-66H-26Z',f));
const Y={...B,
dag:D('M-78,0L-30,-76L-8,-44L22,-106L78,0Z','#97A6B3')+D('M22,-106L3,-68L13,-74L22,-62L32,-74L41,-70ZM-30,-76L-43,-55L-32,-60L-22,-52L-17,-57Z','#fff',2.5),
tepe:D('M-76,0C-52,-66 50,-68 76,0Z',C.yes)+ln('M-30,-20l4,-9l4,9M10,-30l4,-9l4,9M28,-12l4,-9l4,9',2.5,'#2f5e28'),
ova:D('M-80,0V-40H80V0Z','#CFE4A6')+D('M-80,-40L-52,-52L-34,-44L-8,-56L20,-42L48,-52L80,-40Z','#B9C6CE',2.5)+ln([[-60,-10],[-30,-26],[-14,-8],[14,-22],[34,-8],[58,-24]].map(([a,b])=>`M${a-6},${b}l-3,-8M${a-3},${b}v-11M${a},${b}l3,-8`).join(''),2.5,'#5d7a35'),
vadi:D('M-80,0V-84Q-50,-80 -40,-40Q-30,-10 0,-6Q30,-10 40,-44Q50,-86 80,-90V0Z','#8FB887')+D('M-14,-7Q0,-2 14,-7L26,0H-26Z',C.su,2.5)+ln('M-70,-50l10,6M-66,-24l12,4M66,-54l-10,6M64,-24l-12,4',2.5,'#4b6b45'),
irmak:R(-78,-90,156,90,'#CDE3B4',10,3)+D('M-40,-90C-60,-60 30,-56 10,-32C-4,-16 -40,-14 -30,0H22C10,-12 56,-20 58,-38C60,-64 -6,-66 2,-90Z','#6FB7E6')+ln('M-14,-76q8,-6 16,0M10,-46q8,-6 16,0M-4,-12q8,-6 16,0',3,'#fff'),
gol:G(0,-8,1.05,B.gol),
orman:agac(-46,-2,.85)+agac(46,-2,.85)+cam(0,-6,.95)+cam(-24,2,.72,'#3E8449')+agac(26,3,.7,'#7DBE6A'),
cami:D('M-46,-40Q-46,-86 0,-94Q46,-86 46,-40Z','#9FB7C4')+ln('M0,-94V-104',3.5)+R(-56,-42,112,42,'#F1E6CF')+D('M-12,0V-22Q0,-38 12,-22V0ZM-42,-10V-24Q-34,-34 -26,-24V-10ZM26,-10V-24Q34,-34 42,-24V-10Z','#7A4B2A',2.5)+R(60,-92,14,92,'#F1E6CF')+D('M56,-92H78L67,-120Z','#9FB7C4')+R(56,-66,22,7,'#D9CDB2',0,2.5),
baraj:D('M-80,0V-96L-44,-88V0ZM80,0V-96L44,-88V0Z','#A99F8E')+D('M-46,-74Q0,-62 46,-74V-46H-46Z','#6FB7E6')+D('M-46,-58Q0,-42 46,-58L54,-4Q0,10 -54,-4Z','#D3D6DA')+ln('M-46,-46Q0,-30 46,-46',3)+D('M-16,-26H16L20,4Q0,7 -20,4Z','#BFE3F7',2.5)+ln('M-7,-20L-9,0M7,-20L9,0',3,'#fff'),
fabrika:R(38,-108,18,60,'#C76B4B')+D('M42,-112q-10,-12 4,-18q14,-8 18,4q16,-2 10,12Z','#C9CED3',2.5)+D('M-72,0V-62L-36,-84V-62L0,-84V-62L36,-84V-54H72V0Z','#D9B38C')+[-60,-32,-4,24].map(a=>R(a,-46,18,16,C.su,0,2.5)).join('')+R(48,-30,16,30,C.kah,0,2.5),
tarla:R(-78,-70,156,70,'#C99A62',6)+[-60,-36,-12,12,36,60].map(a=>ln(`M${a},-64V-6`,3,'#8A5A2B')+[-54,-34,-14].map(b=>D(`M${a},${b+8}q-10,-4 -9,-13q8,1 9,9q1,-8 9,-9q1,9 -9,13Z`,C.yes,1.8)).join('')).join(''),
tunel:D('M-80,0C-66,-84 -26,-104 0,-104C30,-104 68,-80 80,0Z','#8FB887')+D('M-34,0V-34Q0,-74 34,-34V0Z','#C9CDD1')+D('M-24,0V-28Q0,-58 24,-28V0Z','#333')+ln('M-10,-2L-3,-26M10,-2L3,-26',3,'#ccc'),
istasyon:R(-66,-54,132,54,'#F6E3B4')+D('M-76,-54L-58,-80H58L76,-54Z','#C76B4B')+R(-20,-96,40,42,'#F6E3B4')+D('M-26,-96L0,-114L26,-96Z','#C76B4B')+O(0,-76,12,'#fff',2.5)+ln('M0,-76V-84M0,-76H6',2.5)+R(-12,-34,24,34,C.kah,0,2.5)+R(-52,-38,26,20,C.su,0,2.5)+R(26,-38,26,20,C.su,0,2.5),
saatk:R(-20,-84,40,84,'#E3D2AE')+R(-28,-10,56,10,'#C9B27F')+D('M-26,-84H26L0,-116Z','#C76B4B')+O(0,-62,14,'#fff',2.5)+ln('M0,-62V-72M0,-62H7',3)+D('M-8,-10V-26Q0,-36 8,-26V-10Z',C.kah,2.5)+ln('M-20,-42H20',2.5),
liman:R(-80,-22,86,22,'#C9B79A')+ln('M-60,-22V-96M-60,-90H10M-60,-74L-34,-90M4,-90V-62',6,'#C2562F')+R(-8,-62,24,16,C.sar,0,2.5)+R(-46,-40,26,18,C.kir,0,2.5)+R(6,-14,76,14,'#6FB7E6')+D('M16,-28H78L70,-10H24Z',C.mav)+R(38,-44,22,16,'#fff',0,2.5),
carsi:R(-74,-66,148,66,'#F6E9CF')+[-74,0].map((a,i)=>D(`M${a-(i?0:6)},-78H${a+74+(i?6:0)}V-56H${a-(i?0:6)}Z`,pat('dik','#fff',i?C.mav:C.kir,20))).join('')+ln('M0,-56V0',3)+R(-62,-44,34,26,C.su,0,2.5)+R(-22,-40,16,40,C.kah,0,2.5)+R(10,-44,34,26,'#FCE3A2',0,2.5)+R(50,-40,16,40,C.kah,0,2.5),
kayalik:D('M-78,0L-66,-40L-40,-54L-22,-30L-6,-86L30,-96L46,-52L66,-44L80,0Z','#A7A9AC')+ln('M-40,-54L-44,-22L-28,-4M30,-96L22,-50L38,-20M-6,-86L6,-60M46,-52L52,-24',3,'#6b6e72'),
ahsapev:G(0,0,1,ev(0,0,100,62,'#8A5A2B',{duv:pat('yatay','#D9A867','#8A5A2B',13)})),
toprak:D('M-80,0V-34Q-40,-46 0,-34Q40,-24 80,-36V0Z','#B5603A')+D('M-34,-36C-30,-70 26,-76 38,-32Z','#C97B4A')+ln('M-60,-16l12,6l10,-8M-8,-14l14,6l8,-9M44,-14l12,5M-6,-54l10,8',2.5,'#6b2f1a'),
otel:R(-46,-96,92,96,'#F1D7DF')+R(-52,-106,104,12,C.mor)+[-82,-58].flatMap(y=>[-34,-9,16].map(x=>R(x,y,18,16,C.su,0,2.5))).join('')+R(-14,-32,28,32,C.kah,0,2.5)+[-18,0,18].map(a=>yildiz(a,-118,8,C.sar,2)).join(''),
apt:(f='#F2D479',cat='#A65A3A')=>R(-48,-128,96,128,f)+R(-54,-138,108,12,cat)+[-116,-84,-52].flatMap(y=>[-36,12].map(x=>R(x,y,24,20,C.su,0,2.5))).join('')+R(-13,-34,26,34,C.kah,0,2.5),
degirmen:D('M-28,0L-20,-72H20L28,0Z','#EFE3C6')+D('M-24,-72L0,-98L24,-72Z','#A65A3A')+R(-9,-28,18,28,C.kah,0,2.5)+[45,135,225,315].map(a=>rot(0,-66,a,R(-6,-54,14,46,pat('yatay','#fff','#7A4B2A',9),0,2.5)+ln('M0,0V-54',4,C.kes))).join('')+O(0,-66,6,C.kir,2.5),
sudeg:G(0,0,1,ev(18,0,84,56,'#8A5A2B')+O(-38,-28,32,'#C98F52',4)+O(-38,-28,20,'#E8D3AE',3)+ln('M-38,-60V4M-70,-28H-6M-61,-51L-15,-5M-15,-51L-61,-5',4,C.kes)),
};
const kare=(x,y,w,h,ic,ad,o={})=>R(x,y,w,h,o.f||'#fff',o.r??12,o.sw||4)+G(x+w/2,y+h-(ad?(o.alt||58):18),o.s||1,ic)+(ad?T(x+w/2,y+h-18,ad,o.ts||30):'');
// kuzey oku
const kuz=(x,y,s=1)=>G(x,y,s,D('M0,-46L22,30L0,16L-22,30Z','#333',3)+D('M0,-46L-22,30L0,16Z','#fff',3))+TH(x,y-54*s,'K',34);
// kuşbakışı kişi (0° yukarı bakar)
const kusb=(x,y,a,f=C.kir,sac=C.koyu,s=1)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${s})">`+D('M-38,2C-44,-22 -32,-30 -26,-22L-20,-2ZM38,2C44,-22 32,-30 26,-22L20,-2Z',C.ten)+E(0,6,42,19,f)+D('M-5,-19L0,-28L5,-19Z',C.ten,2.5)+O(0,0,21,sac)+D('M-15,-14Q0,-28 15,-14Q0,-8 -15,-14Z',C.ten,2)+'</g>';
// ızgara: hücre merkezi c(s,r) r aşağıdan
const izg=(x,y,n,m,h,f='#FBFDF5')=>({s:R(x,y,n*h,m*h,f,0,4)+ln([...Array(n-1)].map((_,i)=>`M${x+(i+1)*h},${y}V${y+m*h}`).join('')+[...Array(m-1)].map((_,i)=>`M${x},${y+(i+1)*h}H${x+n*h}`).join(''),2,'#9AA5AE'),c:(a,b)=>[x+(a-.5)*h,y+(m-b+.5)*h]});
// sütun grafiği
function bar(o){const W=o.W||900,b=o.b||42,x0=o.yad?130:90,x1=W-30,mx=o.mx,yT=(o.bas?96:40)+(o.lej?58:0),y0=yT+mx*b,ad=o.adim||1,yz=o.yaz||1,Y=v=>y0-v*b;let s=o.bas?T(W/2,56,o.bas,40):'';
 if(o.lej){let x=W/2-o.seri.length*130+30;for(const q of o.seri){s+=R(x,yT-54,38,30,q.f,2,3)+T(x+50,yT-29,q.ad,30,'start');x+=260}}
 for(let v=0;v<=mx+1e-9;v+=ad){const k=v%yz==0;s+=ln(`M${x0},${Y(v)}H${x1}`,k?2:1.2,k?'#9AA3AC':'#C6CCD2')+(k?T(x0-14,Y(v)+10,v,30,'end'):'')}
 const a=(x1-x0)/o.k.length,n=o.seri.length,bw=o.bw||(n>1?a*.3:a*.5);let ml=1;
 o.k.forEach((k,i)=>{const X=x0+a*(i+.5);o.seri.forEach((q,j)=>{const x=X+(j-n/2)*bw;s+=R(x,Y(q.v[i]),bw,q.v[i]*b,q.f,0,3)});const l=k.split('\n');ml=Math.max(ml,l.length);s+=TT(X,y0+40,k,31)});
 s+=ln(`M${x0},${yT-8}V${y0}H${x1}`,4.5);if(o.yad)s+=`<text transform="translate(44,${(yT+y0)/2}) rotate(-90)" font-size="31" text-anchor="middle" font-weight="700" fill="#222">${o.yad}</text>`;
 return[W,y0+ml*33+28,s]}
// resimli grafik. rows:[simge, ad|null, n, ölçek?]
function pik(o){const W=o.W||900,x=o.x??20,lw=o.lw??190,rh=o.rh||100,ar=o.ar||96,k=o.is||.84,w=W-2*20;let y=(o.y||0)+(o.bas?84:20),s=o.bas?T(x+w/2,(o.y||0)+54,o.bas,o.bs||38):'';const H0=rh*o.rows.length;
 s+=R(x,y,w,H0,'#fff',8,4)+R(x+2,y+2,lw-2,H0-4,o.renk||'#EAF2F8',6,0);o.rows.forEach(([ic,ad,n,kk],i)=>{const cy=y+rh*(i+.5);if(i)s+=ln(`M${x},${y+rh*i}H${x+w}`,2.5);s+=typeof ad=='function'?ad(x+lw/2,cy):TT(x+lw/2,cy+11-(ad.split('\n').length-1)*16,ad,o.ts||32);const kr=kk||k,aa=o.arr?.[i]||ar;for(let j=0;j<n;j++)s+=G(x+lw+aa*(j+.5)+8,cy,kr,HV[ic]||ic)});
 s+=ln(`M${x+lw},${y}V${y+H0}`,3)+R(x,y,w,H0,'none',8,4);y+=H0;if(o.alt){s+=R(x+w/2-(o.aw||150),y+16,2*(o.aw||150),50,'#FFF6D8',10,2.5)+T(x+w/2,y+51,o.alt,31);y+=66}return[W,y+20,s]}
// hava şeridi
function ser(o){const n=o.l.length,x0=20,w=(o.W||900)-40,cw=w/n,y=o.y??20,hh=54,ch=o.ch||110;let s='';o.l.forEach((q,i)=>{const x=x0+i*cw,a=[].concat(q);s+=R(x,y,cw,hh,(o.r||['#FCEBC4','#DCEBF7'])[i%(o.r||[1,2]).length],0,3)+T(x+cw/2,y+38,o.b[i],o.ts||30)+R(x,y+hh,cw,ch,'#fff',0,3)+a.map((k,j)=>k=='?'?T(x+cw/2,y+hh+ch/2+24,'?',70,'middle',C.mor):G(x+cw/2+(a.length>1?(j-.5)*76:0),y+hh+ch/2,(o.is||.9)*(a.length>1?.8:1),HV[k])).join('')});return[w+40,y+hh+ch+20,s+R(x0,y,w,hh+ch,'none',0,4)]}
const tab=(o)=>{const w=o.w,x0=20,W=w.reduce((a,b)=>a+b),rh=o.rh||66,hh=o.hh||66;let y=o.bas?84:20,s=o.bas?T(x0+W/2,54,o.bas,38):'';const H0=hh+rh*o.rows.length;s+=R(x0,y,W,H0,'#fff',0,4)+R(x0,y,W,hh,o.renk||'#DCEBF7',0,3);let x=x0;w.forEach((a,i)=>{if(i)s+=ln(`M${x},${y}V${y+H0}`,2.5);s+=T(x+a/2,y+hh/2+11,o.kol[i],o.ts||31);o.rows.forEach((r,j)=>{const cy=y+hh+rh*(j+.5);if(!i)s+=ln(`M${x0},${cy-rh/2}H${x0+W}`,2.5);s+=typeof r[i]=='function'?r[i](x+a/2,cy):TT(x+a/2,cy+10-(String(r[i]).split('\n').length-1)*16,String(r[i]),o.ts||31)});x+=a});return[W+40,y+H0+20,s+R(x0,y,W,H0,'none',0,4)]};
const toplan=(x,y,r=34,yz)=>yz?dlev(x,y,r,yz,LV.toplan()):lev(x,y,r,LV.toplan());
// harita
const U=JSON.parse(fs.readFileSync('/mnt/project-files/gorseller/sosyal/_harita_veri/ulke50.json')).features;
const harita=(tr,kom,lo=24.4,hi=46,la=43.4,h=520)=>{const k=Math.cos(38.8*Math.PI/180),w=900,sc=w/((hi-lo)*k);const p=(a,b)=>`${((a-lo)*k*sc).toFixed(1)},${((la-b)*sc).toFixed(1)}`;
 const yol=g=>(g.type=='Polygon'?[g.coordinates]:g.coordinates).filter(q=>q[0].some(([a,b])=>a>16&&a<54&&b>28&&b<50)).map(q=>q.map(r=>'M'+r.map(z=>p(...z)).join('L')+'Z').join('')).join('');
 const T0=U.find(f=>f.properties.ADM0_A3=='TUR'),kd=U.filter(f=>f!==T0).map(f=>yol(f.geometry)).join('');
 return{w,h,p:(a,b)=>p(a,b).split(',').map(Number),s:R(0,0,w,h,'#A9D3EE',0,0)+D(kd,'none',4,'#8b8b83')+D(kd,kom,1.5,kom)+D(yol(T0.geometry),tr,3.8,'#333','fill-rule="evenodd"')+R(2,2,w-4,h-4,'none',0,4)}};
const SEH={Ankara:[32.85,39.93],'İzmir':[27.14,38.42],Samsun:[36.33,41.29],Erzurum:[41.27,39.90],Antalya:[30.71,36.89]};
let defsOf=null;
async function uret(kod,cizim){const d='/tmp/w/ciz/'+kod;fs.mkdirSync(d,{recursive:true});const sec=process.argv[2];
 for(const [ad,v] of Object.entries(cizim)){if(sec&&!`${kod}_${ad}`.match(new RegExp(sec)))continue;const[w,h,s]=await v;
  await global.pg.setContent(`<style>*{margin:0}body{background:#fff}svg{display:block;font-family:'Carlito','DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>${H.defsAl()}</defs>${s}</svg>`);
  const u=await global.pg.evaluate(([w,h])=>{const o=[],t=[...document.querySelectorAll('text')].map(e=>{const b=e.getBoundingClientRect(),m=e.getCTM(),fs=parseFloat(e.getAttribute('font-size'))*Math.hypot(m.a,m.b);return{t:e.textContent,x:b.x,y:b.y+b.height*.18,r:b.right,b:b.bottom-b.height*.2,fs}});
   for(const a of t){if(a.x<3||a.y<0||a.r>w-3||a.b>h-1)o.push('TAŞMA '+a.t);if(a.fs<26)o.push('KÜÇÜK '+a.t+a.fs.toFixed(0))}
   for(let i=0;i<t.length;i++)for(let j=0;j<i;j++){const a=t[i],b=t[j];if(a.x<b.r-1&&b.x<a.r-1&&a.y<b.b-1&&b.y<a.b-1)o.push('ÇAKIŞMA '+a.t+' / '+b.t)}return o},[w,h]);
  if(u.length)console.log(kod,ad,u.join(' | '));
  await (await global.pg.$('svg')).screenshot({path:`${d}/${kod}_${ad}_y.png`})}}
const mp=(d,f)=>d.replace(/([MLCSQHVZ])([^MLCSQHVZ]*)/g,(_,c,a)=>{const n=(a.match(/-?[\d.]+/g)||[]).map(Number);return c+(c=='V'?n:n.map((v,i)=>c=='H'||i%2==0?+f(v).toFixed(1):v)).join(',')});
module.exports={mp,...H,M,I:EK.I,GRI,YES2,YOL,TH,TT,etk,rot,HV,bul,dam,tane,cam,Y,kare,kuz,kusb,izg,bar,pik,ser,tab,toplan,harita,SEH,uret,F:EK.F};
