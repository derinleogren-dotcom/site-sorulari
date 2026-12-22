const a=require('./a0.js');const gen=(t,s,b)=>a.gen(t.replace(/~/g,' '),s,b);const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,fit,rot,tr}=a;
// metin: {..} altı çizili, *..* kalın, \n paragraf. fl:{w,h,yan}
function pr(x,y,w,t,o={}){const s=o.s||32,lh=s*(o.lh||1.42),L=[];let yy=0;const fl=o.fl;
 for(const par of t.split('\n')){let u=0,b=0;const W=[];let c=null;const bas=(sp)=>{c={sp,p:[]};W.push(c)};bas(0);
  for(const ch of par){if(ch=='{'){u=1;continue}if(ch=='}'){u=0;continue}if(ch=='*'){b=!b;continue}if(ch==' '){bas(u?2:1);continue}const q=c.p[c.p.length-1];if(q&&q.u==u&&q.b==b)q.t+=ch;else c.p.push({t:ch,u,b})}
  const gw=k=>k.p.reduce((q,z)=>q+gen(z.t,s,z.b||o.b?700:400),0),bo=gen(' ',s,400);let sat=[],g=0;
  const ek=()=>{const dar=fl&&yy<fl.h?fl.w:0;return[w-dar,dar&&fl.yan=='sol'?dar:0]};
  const koy=()=>{const[aw,dx]=ek();L.push({sat,x:x+dx,aw,y:yy,g});yy+=lh;sat=[];g=0};
  for(const k of W){const q=gw(k);if(sat.length&&g+bo+q>ek()[0])koy();g+=(sat.length?bo:0)+q;sat.push(k)}koy();yy+=(o.pa??0)}
 yy-=(o.pa??0);const kes=q=>q.replace(/~/g,'\u00a0').replace(/&/g,'&amp;').replace(/</g,'&lt;');
 const S=L.map(l=>{let h='';l.sat.forEach((k,i)=>{if(i)h+=k.sp==2?'<tspan text-decoration="underline"> </tspan>':' ';for(const z of k.p)h+=`<tspan${z.u?' text-decoration="underline"':''}${z.b?' font-weight="700"':''}>${kes(z.t)}</tspan>`});
  const an=o.a||'start';return`<text xml:space="preserve" x="${an=='middle'?l.x+l.aw/2:l.x}" y="${(y+s*.98+l.y).toFixed(1)}" font-size="${s}" text-anchor="${an}" fill="${o.c||'#222'}" font-weight="${o.b?700:400}">${h}</text>`}).join('');
 return{S,h:yy,n:L.length,mw:Math.max(...L.map(l=>l.g))}}
// çizgili kâğıt satır aralığı
const cizgi=(x,y,w,h,ar)=>{let s='';for(let k=y;k<h;k+=ar)s+=ln(`M${x},${k}H${x+w}`,2,'#BCD6EC');return s};
const zemin=(W,H,f)=>`<rect width="${W}" height="${H}" fill="${f}"/>`;
const cim=(W,y,H,f='#A9C98A')=>D(`M4,${y+8}Q${W*.25},${y-10} ${W*.5},${y+4}T${W-4},${y}V${H-4}H4Z`,f,3);
// çerçeveler: p=[üst,sağ,alt,sol] alt=dış ek boşluk
const CV={
 kart:{p:[46,44,40,44],f:(W,H,o)=>R(8,8,W-16,H-16,o.f||'#FFFDF6',18,4)+`<rect x="18" y="18" width="${W-36}" height="${H-36}" rx="12" fill="none" ${st(3,o.r||C.mav)}/>`},
 bant:{p:[34,44,40,44],basz:1,f:(W,H,o)=>R(8,8,W-16,H-16,o.f||'#fff',18,4)+D(`M10,${o.bh}V26Q10,10 26,10H${W-26}Q${W-10},10 ${W-10},26V${o.bh}Z`,o.r||'#CFE3F5',3)},
 defter:{p:[30,30,24,92],f:(W,H,o)=>R(8,8,W-16,H-16,'#FFFEF8',6,3.5)+cizgi(10,o.c0,W-20,H-14,o.lh)+ln(`M76,10V${H-10}`,3,'#E08A86')},
 spiral:{p:[78,40,30,50],f:(W,H,o)=>R(8,30,W-16,H-38,o.f||'#FFFEF8',10,3.5)+cizgi(10,o.c0,W-20,H-14,o.lh)+[...Array(17)].map((_,i)=>{const x=40+i*(W-80)/16;return O(x,54,6,'#555',0)+ln(`M${x},54C${x-13},22 ${x+11},14 ${x+2},48`,4,'#777')}).join('')},
 eski:{p:[56,56,50,56],f:(W,H,o)=>a.kagit(8,8,W-16,H-16,o.f||'#F1DFB8')+ln(`M36,${H-60}q8,24 26,28M${W-60},30q24,6 28,26`,3,'#C9AE78')},
 gazete:{p:[44,44,56,44],f:(W,H,o)=>{let d=`M8,8H${W-8}V${H-34}`,n=24;for(let i=0;i<n;i++)d+=`L${W-8-(i+.5)*(W-16)/n},${H-(i%2?30:12)}L${W-8-(i+1)*(W-16)/n},${H-(i%3?34:24)}`;return D(d+'Z','#F2F0EA',3.5)+ln(`M30,26H${W-30}`,6)+ln(`M30,35H${W-30}`,2)},cift:1},
 dergi:{p:[70,48,74,48],f:(W,H,o)=>R(8,8,W-16,H-16,o.f||'#fff',4,3.5)+R(10,10,W-20,34,o.r||C.tur,0,0)+R(10,H-46,W-20,6,o.r||C.tur,0,0)+[0,1,2].map(i=>O(W/2-22+i*22,27,6,'#fff',0)).join('')+T(W-50,H-20,o.no||'14',26,'middle')},
 kitap:{p:[52,60,70,96],f:(W,H,o)=>D(`M8,20Q30,8 60,10H${W-10}V${H-10}H60Q30,${H-12} 8,${H-2}Z`,o.f||'#FFFCF2',3.5)+ln(`M58,12V${H-12}`,2,'#C9BFA6')+ln(`M44,13V${H-12}M30,14V${H-10}`,1.5,'#DDD4BD')+T((W+58)/2,H-28,o.no||'27',26)},
 levha:{p:[62,66,54,66],alt:120,f:(W,H,o)=>{const A=o.alt;return ln(`M150,${H-40}V${H+A-34}M${W-150},${H-40}V${H+A-34}`,34)+ln(`M150,${H-40}V${H+A-34}M${W-150},${H-40}V${H+A-34}`,27,'#8A5A2B')+R(12,12,W-24,H-20,C.kah,14,4)+R(34,34,W-68,H-64,'#F4E2BE',6,3)+[[24,24],[W-24,24],[24,H-20],[W-24,H-20]].map(q=>O(...q,5,'#555',2)).join('')}},
 metal:{p:[54,54,46,54],alt:0,f:(W,H,o)=>R(8,8,W-16,H-16,'#8d949b',10,4)+R(24,24,W-48,H-48,o.f||'#E4E8EC',4,3)+[[22,22],[W-22,22],[22,H-22],[W-22,H-22]].map(q=>O(...q,6,'#D9DDE1',2.5)).join('')},
 afis:{p:[58,58,54,58],f:(W,H,o)=>R(8,8,W-16,H-16,o.r||C.yes,6,4)+R(30,30,W-60,H-60,o.f||'#FFFDF6',4,3)+[[19,19],[W-19,19],[19,H-19],[W-19,H-19]].map(q=>O(...q,6,'#fff',2)).join('')},
 kapak:{p:[50,84,50,50],f:(W,H,o)=>R(8,8,W-16,H-16,o.f,8,4)+ln(`M${W-46},10V${H-10}`,3)+ln(`M${W-34},10V${H-10}`,2)+R(22,22,W-82,H-44,'none',6,3)},
 kareli:{p:[52,46,46,46],f:(W,H,o)=>{let s=R(8,8,W-16,H-16,'#fff',4,3.5);for(let x=34;x<W-10;x+=26)s+=ln(`M${x},10V${H-10}`,1.2,'#D3E3EF');for(let y=34;y<H-10;y+=26)s+=ln(`M10,${y}H${W-10}`,1.2,'#D3E3EF');return s}},
 yaprak:{p:[40,34,36,34],f:(W,H,o)=>D(`M6,6H${W-6}V${H-40}L${W-40},${H-6}H6Z`,o.f||'#FDF0B8',3.5)+D(`M${W-6},${H-40}H${W-40}V${H-6}Z`,'#fff',3)},
};
// belge: {cv,bas,t,res:[ad,w,h,yan],s,...} -> [W,H,S]
function doc(o){const c=CV[o.cv||'kart'],W=o.W||900,p=o.p||c.p,s=o.s||32,cizgili=o.cv=='defter'||o.cv=='spiral';const lhp=cizgili?s*1.62:s*(o.lh||1.42);
 const x=p[3],w=W-p[1]-p[3];let y=p[0],S='',bh=0;const fr=o.res;let fx,fy;
 const basR=fr&&fr[4]=='bas';fy=y;
 if(o.bas){const bs=o.bs||40;const bw=basR?w-fr[1]-24:w;const bx=basR&&fr[3]=='sol'?x+fr[1]+24:x;const r=pr(bx,y,bw,o.bas,{s:bs,b:1,a:o.ba||'middle',lh:1.25,c:o.bc});S+=r.S;y+=r.h+(c.basz?0:12);if(c.basz){bh=y+12;y=bh+22}if(c.cift){S+=ln(`M30,${y}H${W-30}`,2);y+=14}}
 if(!basR)fy=y;const q={...o,s,lh:lhp/s};let yt=y;
 if(fr){const top=fy;q.fl={w:fr[1]+26,h:top+fr[2]+6-yt,yan:fr[3]||'sag'}}
 const r=pr(x,yt,w,o.t,{...q,b:0,a:o.a,c:o.c,pa:o.pa??(cizgili?0:s*.25)});S+=r.S;y=yt+r.h;
 if(fr){fx=fr[3]=='sol'?x:x+w-fr[1];S+=fit(fr[0],fx,fy,fr[1],fr[2],{ters:fr[5]});y=Math.max(y,fy+fr[2])}
 if(o.ekle)y=o.ekle(y,k=>S+=k,x,w)||y;
 const H=Math.max(o.min||0,Math.ceil(y+p[2])),A=o.alt??c.alt??0;
 const Z=c.f(W,H,{...o,bh,alt:A,lh:lhp,c0:yt+s*.98+s*.24-(o.bas?Math.floor((yt-p[0])/lhp)*lhp:0)});
 let on='',ar='';if(o.arka)ar=o.arka(W,H,H+A);if(o.on)on=o.on(W,H,H+A);
 return[W,H+A,ar+Z+S+on]}
const yer=(x,y,d)=>tr(x,y,d[2]);
// yan yana / alt alta
const alta=(l,g=16)=>{let y=0,S='',W=Math.max(...l.map(d=>d[0]));for(const d of l){S+=yer((W-d[0])/2,y,d);y+=d[1]+g}return[W,y-g,S]};
const yana=(l,g=16)=>{let x=0,S='',H=Math.max(...l.map(d=>d[1]));for(const d of l){S+=yer(x,0,d);x+=d[0]+g}return[x-g,H,S]};
const res=(k,w,h,o)=>[w,h,fit(k,0,0,w,h,o)];
const pin=a.pin;
// telefon: ms [{ad,t}]
function tel(ad,ms,o={}){const W=o.W||760,s=o.s||31;let y=176,S='';ms.forEach((m,i)=>{const mx=W-190,r0=pr(0,0,mx,m.t,{s}),g=Math.max(r0.mw,m.ad?gen(m.ad,28,700):0)+48,h=r0.h+(m.ad?40:0)+30,x=o.sag&&i%2?W-50-g:50;S+=R(x,y,g,h,(o.f||['#fff'])[i%(o.f||[1]).length],20,3)+(m.ad?T(x+24,y+38,m.ad,28,'start',(o.ac||['#2F5F9E'])[i%(o.ac||[1]).length]):'')+pr(x+24,y+(m.ad?46:12),mx,m.t,{s}).S;y+=h+20});
 const H=y+80;return[W,H,R(8,8,W-16,H-16,'#3C4654',50,4)+R(28,54,W-56,H-120,o.z||'#DCEBDD',6,3)+R(W/2-50,26,100,10,'#8d97a3',5,0)+O(W/2,H-37,17,'#59667a',2.5)+D(`M29,150V54H${W-29}V150Z`,o.b||'#4F8FCB',3)+(o.p?yuz(88,102,36,o.p):O(88,102,36,'#fff',3)+tr(78,106,G(0,0,.62,a.FIG(0,30,66,C.tur)))+tr(98,106,G(0,0,.62,a.FIG(0,30,66,C.yes))))+T(140,114,ad,34,'start','#fff')+S]}
const kis=n=>F[({Ece:'ece',Can:'can',Mert:'mert',Kerem:'kerem','Ayşe':'ayse',Zeynep:'zeynep',Yusuf:'yusuf',Elif:'elif',Efe:'efe',Defne:'defne'})[n]];
// öğrenci+balon satırı
const sozler=(l,W=900,s=30)=>{const g=(W-20)/2;let S='',y=8;for(let i=0;i<l.length;i+=2){const hs=l.slice(i,i+2).map(([ad,t])=>Math.max(112,pr(0,0,g-190,t,{s,lh:1.3}).h+36));const h=Math.max(...hs);l.slice(i,i+2).forEach(([ad,t],j)=>{const x=j*(g+10)+6;S+=yuz(x+58,y+58,54,kis(ad))+T(x+58,y+148,ad,28)+a.bal(x+146,y,g-160,h,'sol',['#FFF6DC','#E8F2FB','#EAF5E4','#F6EAF5'][i+j],y+58);const r=pr(x+162,0,g-192,t,{s,lh:1.3,a:'middle'});S+=pr(x+162,y+(h-r.h)/2,g-192,t,{s,lh:1.3,a:'middle'}).S});y+=Math.max(h,156)+22}return[W,y,S]};
// içindekiler
const icin=(l,x,y,w,s=32,ar=66)=>l.map(([t,n],i)=>{const yy=y+i*ar,g=gen(t,s,400);let d='';for(let q=x+g+16;q<x+w-gen(n,s,700)-14;q+=14)d+=O(q,yy-3,2.4,'#555',0);return T(x,yy,t,s,'start','#222',400)+d+T(x+w,yy,n,s,'end')}).join('');
// eşit yükseklikli kutu: resim + metin
const kutu=(w,h,o)=>{let S=R(4,4,w-8,h-8,o.f||'#fff',o.rx??14,3.5),y=20;if(o.bas){const r=pr(18,y,w-36,o.bas,{s:o.bs||30,b:1,a:'middle',lh:1.25});S=S+(o.r?D(`M6,${y+r.h+8}V18Q6,6 18,6H${w-18}Q${w-6},6 ${w-6},18V${y+r.h+8}Z`,o.r,3):'')+r.S;y+=r.h+18}
 if(o.k){S+=fit(o.k,24,y,w-48,o.kh||130,o);y+=(o.kh||130)+12}const r=pr(22,0,w-44,o.t||'',{s:o.s||28,a:o.a||'middle',lh:1.32});const bos=h-y-16;if(o.t){if(r.h>bos)console.log('TAŞ',o.t.slice(0,30),r.h,bos);S+=pr(22,y+Math.max(0,(bos-r.h)/2),w-44,o.t,{s:o.s||28,a:o.a||'middle',lh:1.32}).S}return[w,h,S]};
const izgara=(l,c,g=14)=>{const w=l[0][0],h=l[0][1];return[c*w+(c-1)*g,Math.ceil(l.length/c)*(h+g)-g,l.map((d,i)=>yer(i%c*(w+g),(i/c|0)*(h+g),d)).join('')]};
const kos=async(kod,cz)=>{await a.basla(async()=>{await require('./tortak.js').hazirla();const src=Object.values(cz).map(f=>f.toString()).join('\n');const ks=[...new Set([...src.matchAll(/'((?:Y|A|N2|N|M|X|H|P|Z|B|S)\.[A-Za-z0-9]+)'/g)].map(m=>m[1]))];await a.olcBB(ks);
 const out={};for(const k in cz){const[W,H,S]=cz[k]();out[k]=[Math.ceil(W+16),Math.ceil(H+16),zemin(W+16,H+16,'#fff')+tr(8,8,S)];if(/NaN|undefined/.test(S))console.log('BOZUK',k)}await a.uret(kod,out)})};
module.exports={...a,pr,doc,yer,alta,yana,res,tel,sozler,icin,kutu,izgara,kos,cim,CV,zemin,kis};
