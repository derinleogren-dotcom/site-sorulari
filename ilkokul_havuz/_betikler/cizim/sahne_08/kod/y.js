const n=require('./ort.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,gen,sar,blok,M,N,N2,A,S,P,B,LV,lev,ok,rot,tablo,sutun,pin,metin,tik,car}=n;
// kişiler
const k=(stil,sac,giysi,o={})=>({stil,sac,giysi,...o}),B1='#222',B2=C.kes,B3='#C98B45',GR='#CFCFCF';
const YZ={kiz:[k('orgu',B1,C.mor),k('uzun',B2,C.tur,{toka:C.sar}),k('kut',B1,C.yes,{toka:C.kir}),k('at',B2,C.kir,{toka:C.sar}),k('uzun',B3,C.mav,{toka:C.mor}),k('kut',B3,C.sar),k('orgu',B2,C.mav)],erk:[k('kisa',B1,C.tur,{kapuson:1}),k('kivir','#2b2421',C.yes),k('kisa',B2,C.mav,{gozluk:1,yaka:1}),k('kisa',B3,C.kir),k('kisa',B1,C.sar,{hirka:1}),k('kivir',B2,C.mor)],
dede:k('kasket',GR,'#8C9A6B',{biyik:1,yaka:1}),dede2:k('kel','#D5D5D5','#7C8FA6',{biyik:1,gozluk:1,yaka:1}),nine:k('topuz','#EDEDED',C.mor,{gozluk:1}),adam:k('kisa',B1,C.mav,{biyik:1,yaka:1}),adam2:k('kisa',B2,C.yes,{sakal:1}),kadin:k('uzun',B1,C.kir),kadin2:k('topuz',B2,C.tur)};
// konuşma balonu, kuyruk yan: sol/sag/alt
const bal=(x,y,w,h,yan='sol',f='#fff',q)=>{const r=24;let d=`M${x+r},${y}H${x+w-r}Q${x+w},${y} ${x+w},${y+r}`;const m=q??(yan=='alt'?x+w/2:y+h/2);
 if(yan=='sag')d+=`V${m-16}L${x+w+34},${m+4}L${x+w},${m+18}`;d+=`V${y+h-r}Q${x+w},${y+h} ${x+w-r},${y+h}`;if(yan=='alt')d+=`H${m+20}L${m},${y+h+34}L${m-14},${y+h}`;d+=`H${x+r}Q${x},${y+h} ${x},${y+h-r}`;if(yan=='sol')d+=`V${m+18}L${x-34},${m+4}L${x},${m-16}`;return D(d+`V${y+r}Q${x},${y} ${x+r},${y}Z`,f,3.5)};
// satır satır konuşma, l:[ad,metin,kişi]
function konus(l,o={}){const s=o.s||31,W=900,r=o.r||56;let y=20,Z='';l.forEach(([ad,t,p],i)=>{const sg=o.tek?0:i%2,w=o.w||640,q=sar(t,s,w-56,400),h=Math.max(100,q.length*s*1.3+48),bh=Math.max(h,2*r+46),cx=sg?W-95:95,bx=sg?W-95-r-50-w:95+r+50;const cy=y+r+2;
 Z+=yuz(cx,cy,r,{...p,zemin:(o.z||['#EEF4F8','#FCEFD9','#E6F3DF','#F3E6F3'])[i%4]})+T(cx,cy+r+36,ad,30)+bal(bx,y+4,w,h,sg?'sag':'sol',(o.f||['#fff'])[i%(o.f||[1]).length],cy)+blok(bx+w/2,y+4+h/2,t,s,w-50,'middle',400);y+=bh+22});return[W,y+4,Z]}
// ızgara konuşma: balon üstte, kişi altta
function konus2(l,o={}){const s=o.s||30,c=o.c||2,gw=880/c,w=gw-24,r=o.r||58;let y=20,Z='';for(let a=0;a<l.length;a+=c){const g=l.slice(a,a+c),h=Math.max(...g.map(q=>sar(q[1],s,w-44,400).length))*s*1.3+44;g.forEach(([ad,t,p,ic],i)=>{const x=10+i*gw+12,cx=x+w/2-(ic?40:0);Z+=bal(x,y,w,h,'alt',(o.f||['#fff'])[(a+i)%(o.f||[1]).length],cx)+blok(x+w/2,y+h/2,t,s,w-40,'middle',400)+yuz(cx,y+h+42+r,r,{...p,zemin:['#EEF4F8','#FCEFD9','#E6F3DF','#F3E6F3'][(a+i)%4]})+(ic?G(cx+r+66,y+h+42+r,.95,ic):'')+T(cx,y+h+42+2*r+36,ad,31)});y+=h+42+2*r+68}return[900,y,Z]}
const igne2=(x,y,f=C.kir)=>pin(x,y,f);
// not kağıdı; döner {S,h}
function not(x,y,w,t,o={}){const s=o.s||30,p=o.p??24,l=t?sar(t,s,w-2*p,400):[],bh=o.bas?s*1.3+18:0,ih=o.ic?(o.ich||110):0,ih2=o.imza?s*1.5:0;const h=o.h||44+bh+ih+l.length*s*1.34+ih2+26;let Z=R(x,y,w,h,o.f||'#FFF6CF',o.r??3,3.5);let yy=y+44;
 if(o.bas){Z+=T(x+w/2,yy+s*.85,o.bas,s+3);yy+=bh}if(o.ic){Z+=G(x+w/2,yy+ih/2-6,o.ik||.95,o.ic);yy+=ih}
 l.forEach((q,i)=>Z+=T(o.sol?x+p:x+w/2,yy+s*.95+i*s*1.34,q,s,o.sol?'start':'middle','#222',400));if(o.imza)Z+=T(x+w-p,yy+l.length*s*1.34+s*1.35,o.imza,s+2,'end','#1d2b53');
 Z+=o.bant?`<rect x="${x+w/2-46}" y="${y-14}" width="92" height="30" fill="#EADFB4" ${st(2)} transform="rotate(-3 ${x+w/2} ${y})"/>`:o.igne===0?'':pin(x+w/2,y+20,o.pc||C.kir);
 return{S:o.don?`<g transform="rotate(${o.don} ${x+w/2} ${y+h/2})">${Z}</g>`:Z,h}}
// yan yana / ızgara notlar. l:[{t,bas,ic,f..}]
function notlar(l,o={}){const c=o.c||2,W=o.W||900,m=o.m??44,g=o.g??28,w=(W-2*m-(c-1)*g)/c;let y=o.ust??54,Z='';for(let a=0;a<l.length;a+=c){const q=l.slice(a,a+c),hs=q.map(z=>not(0,0,w,z.t,{s:o.s,...z}).h),h=Math.max(...hs);q.forEach((z,i)=>Z+=not(m+i*(w+g),y,w,z.t,{s:o.s,...z,h}).S);y+=h+34}
 const H=y+(o.alt??14);const zm={mantar:R(8,8,W-16,H-16,C.kah,10,4)+R(26,26,W-52,H-52,'#E3C08C',4,2.5),yok:'',buz:R(8,8,W-16,H-16,'#E4EDF2',26,4.5),tahta:R(8,8,W-16,H-16,C.kah,10,4)+R(24,24,W-48,H-48,'#2F6B4F',4,2.5)}[o.zem||'mantar'];return[W,H,zm+Z]}
// ok zinciri kutuları. l:[metin,simge,no]
function kut(x,y,w,h,t,ic,o={}){const s=o.s||30;return R(x,y,w,h,o.f||'#fff',14,3.5,o.dash?'stroke-dasharray="14 9"':'')+(ic?G(x+w/2,y+(o.iy||74),o.ik||.95,ic):'')+(t?blok(x+w/2,ic?y+(o.iy||74)*2-14+(h-(o.iy||74)*2+4)/2:y+h/2,t,s,w-32,'middle',o.b||400):'')+(o.no?O(x+8,y+8,25,C.sar)+T(x+8,y+19,o.no,30):'')}
// gruplu sütun
function ikili(o){const W=900,xl=o.ek?140:100,xr=870,H=o.H||440,yt=180,yb=yt+H,px=H/o.mx,a=(xr-xl)/o.k.length,m=o.seri.length,bw=o.bw||Math.min(96,a*.32);let Z=T(W/2,54,o.ad,36);
 const lw=o.seri.map(q=>50+gen(q.ad,30)+44);let x=W/2-lw.reduce((p,q)=>p+q)/2+20;o.seri.forEach((q,i)=>{Z+=R(x,84,38,32,q.f,2,3)+T(x+50,111,q.ad,30,'start');x+=lw[i]});Z+=R(xl,yt-6,xr-xl,H+6,'#F7FAFC',0,0);
 if(o.adim)for(let v=0;v<=o.mx;v+=o.adim)Z+=ln(`M${xl-8},${yb-v*px}H${xr}`,1.8,'#BAC3CB')+T(xl-16,yb-v*px+10,v,28,'end','#222',400);let ml=1;
 o.k.forEach((q,i)=>{const cx=xl+a*(i+.5);o.seri.forEach((z,j)=>{const X=cx+(j-m/2)*(bw+6)+3;Z+=R(X,yb-z.v[i]*px,bw,z.v[i]*px,z.f,0,3.5)+T(X+bw/2,yb-z.v[i]*px-14,z.v[i],30)});const l=sar(q,29,a-12);ml=Math.max(ml,l.length);l.forEach((p,j)=>Z+=T(cx,yb+42+j*37,p,29))});
 Z+=ln(`M${xl},${yt-10}V${yb}H${xr}`,5);if(o.ek)Z+=`<text transform="translate(40,${(yt+yb)/2}) rotate(-90)" font-size="28" text-anchor="middle" font-weight="700" fill="#222">${o.ek}</text>`;return[W,yb+58+(ml-1)*37,Z]}
// sütun + altında simge
function sut(o){const d=o.deger?34:0;let[W,H,Z]=sutun({...o,ad:''});Z=T(W/2,56,o.ad,36)+G(0,d,1,Z);H+=d;if(!o.ics)return[W,H,Z];const xl=o.ek?150:110,a=(W-30-xl)/o.k.length;return[W,H+(o.ih||88)+8,Z+o.ics.map((q,i)=>G(xl+a*(i+.5),H+42,o.ick||.72,q)).join('')]}
// çizgi grafik; k: etiket, v: değer
function cizg(o){const W=900,xl=140,xr=870,H=o.H||440,yt=100,yb=yt+H,a=(xr-xl)/o.k.length,X=i=>xl+a*(i+.5),Y=v=>yb-v/o.mx*H;let Z=T(W/2,54,o.ad,36)+R(xl,yt-6,xr-xl,H+6,'#F7FAFC',0,0);for(let v=0;v<=o.mx;v+=o.adim)Z+=ln(`M${xl-8},${Y(v)}H${xr}`,1.8,'#BAC3CB')+T(xl-16,Y(v)+10,v,28,'end','#222',400);
 o.k.forEach((q,i)=>Z+=ln(`M${X(i)},${yt}V${yb}`,1.5,'#CDD5DB')+T(X(i),yb+42,q,29));if(o.ek2)Z+=o.ek2(X,Y,yt,yb);
 Z+=ln(`M${xl},${yt-10}V${yb}H${xr}`,5)+ln('M'+o.v.map((v,i)=>`${X(i)},${Y(v)}`).join('L'),5.5,o.c||C.mav)+o.v.map((v,i)=>O(X(i),Y(v),11,o.c||C.mav,3)).join('');if(o.ek)Z+=`<text transform="translate(44,${(yt+yb)/2}) rotate(-90)" font-size="28" text-anchor="middle" font-weight="700" fill="#222">${o.ek}</text>`;return[W,yb+64+(o.xl?36:0),Z+(o.xl?T((xl+xr)/2,yb+84,o.xl,28):'')]}
// telefon mesajları l:[gönderen,metin,sağda mı,renk]
function telf(bas,l,o={}){const W=o.W||720,s=o.s||30,x=30,w=W-60;let y=30+44+76,Z='';const icY=y;y+=26;l.forEach(([ad,t,sg,f])=>{const mw=w-150,q=sar(t,s,mw-50,400),bw=Math.max(gen(ad,28)+50,...q.map(z=>gen(z,s,400)+54)),h=q.length*s*1.32+72,bx=sg?x+w-44-bw:x+44;Z+=bal(bx,y,bw,h,sg?'sag':'sol',f||(sg?'#D6EBC4':'#fff'),y+h-34)+T(bx+26,y+40,ad,28,'start','#2F5F9E')+q.map((z,i)=>T(bx+26,y+78+i*s*1.32,z,s,'start','#222',400)).join('');y+=h+24});y+=o.bos||0;const H=y+74;
 return[W,H+20,R(x-14,16,w+28,H-10,'#3C4654',44,4)+R(x,58,w,H-104,o.zf||'#E7EEF3',4,3)+R(W/2-46,32,92,10,'#8d97a3',5,0)+R(x,58,w,92,o.bf||C.mav,4,3)+(o.ic?G(x+58,104,.62,o.ic):'')+T(x+(o.ic?108:30),116,bas,34,'start','#fff')+O(W/2,H-20,13,'none',3.5).replace(`stroke="${K}"`,'stroke="#8d97a3"')+Z]}
// ek nesneler (±50)
const X={
bank:ln('M-36,10V44M36,10V44',7,'#555')+R(-50,-4,100,14,C.kah,3)+R(-50,-32,100,12,C.kah,3)+R(-50,-18,100,10,C.kah,3)+ln('M-34,-32V4M34,-32V4',5,'#555'),
kaydirak:G(-8,44,.62,'').replace('','')+ln('M-38,44V-34M-18,44V-34M-38,30H-18M-38,10H-18M-38,-10H-18',5,'#666')+D('M-42,-34H-12C10,-26 8,30 50,36V44C-2,42 -8,-16 -26,-22Z',C.mav),
tasma:G(0,0,.5,N2.kopek('#D9A867','#8A5A2B').replace(/<path d="M-22,8 Q0,20[^>]*>/,'')),
sinif:G(0,0,.95,M.karatahta()),
salincak:ln('M-44,46L-28,-42H28L44,46M-28,-42L-14,46M28,-42L14,46',5,C.kir)+ln('M-9,-42V18M9,-42V18',3)+R(-14,16,28,8,C.sar,2,2.5),
nota:ln('M-16,32V-34L26,-44V22',5)+D('M-16,-34L26,-44V-30L-16,-20Z',K)+E(-25,33,12,9,K,2)+E(17,23,12,9,K,2),
soru:D('M-44,-36H44Q50,-36 50,-28V18Q50,26 44,26H4L-16,46V26H-44Q-50,26 -50,18V-28Q-50,-36 -44,-36Z','#DCEBF7')+T(0,12,'?',46),
kosan:O(12,-40,11,C.ten)+D('M1,-46C2,-58 24,-56 22,-42Q12,-48 1,-46Z',C.koyu,2.5)+D('M2,-28L20,-24L10,6L-10,2Z',C.kir)+ln('M14,-22L32,-8L42,-18M4,-22L-14,-20L-22,-6',8)+ln('M14,-22L32,-8L42,-18M4,-22L-14,-20L-22,-6',4,C.ten)+ln('M-2,4L18,18L10,44M-4,4L-20,22L-42,20',11)+ln('M-2,4L18,18L10,44M-4,4L-20,22L-42,20',7,'#3F5F8F'),
hilal:D('M14,-40A42,42 0 1 0 40,18A34,34 0 0 1 14,-40Z',C.sar,3),
corba:D('M-46,-4Q-42,36 -16,38H16Q42,36 46,-4Z',C.tur)+E(0,-4,46,12,'#F3C08C')+ln('M-16,-24q-7,-8 0,-16M4,-24q-7,-8 0,-16M22,-24q-7,-8 0,-16',3.5,'#888')+ln('M30,-6L50,-34',5,'#8D949B'),
kep:D('M0,-34L54,-10L0,14L-54,-10Z','#3C4654')+D('M-28,2V22Q0,38 28,22V2L0,14Z','#5B6670')+ln('M0,-10L38,2V28',3,C.sar)+D('M33,26H43L45,42H31Z',C.sar,2),
kitapa:G(0,0,.72,N2.kitap(C.kir)),
cubuk:E(-8,20,40,16,'#fff')+D('M-42,16Q-38,40 -8,42Q22,40 26,16Z',C.mav)+ln('M-20,12L44,-40M-4,14L50,-28',5,C.kah),
elle:D('M-44,22Q-40,42 0,42Q40,42 44,22Z','#fff')+E(0,22,44,10,'#F6D7A0')+rot(150,G(0,-2,.62,S.el),14,-14),
duz:'',
kapi:(ac)=>R(-32,-50,64,98,'#8A5A2B',2)+(ac?R(-26,-44,52,92,'#FFF1B8',0,2.5)+D('M-26,-44L6,-32V54L-26,48Z',C.kah)+O(-1,8,3.5,C.sar,2):R(-25,-43,50,90,C.kah,0,2.5)+R(-17,-34,34,30,'#C98F52',1,2)+R(-17,6,34,30,'#C98F52',1,2)+O(18,1,4,C.sar,2)),
kgoz:ln('M-46,-6Q0,38 46,-6',5)+ln('M-34,6L-44,20M-16,15L-22,32M0,17V36M16,15L22,32M34,6L44,20',4.5),
bostabak:O(0,0,40,'#fff')+O(0,0,25,'#EEF3F6',2.5)+ln('M-54,-34V-14Q-54,-6 -48,-6V38M-48,-34V-6M-42,-34V-14Q-42,-6 -48,-6M50,38V-8',4,'#777')+E(50,-20,8,15,'#C9D0D6',2.5),
ekmek:D('M-50,18C-60,-22 -30,-34 0,-34C30,-34 60,-22 50,18Q48,28 38,28H-38Q-48,28 -50,18Z','#D99A4E')+ln('M-26,-24Q-14,-10 -18,2M-2,-28Q10,-12 6,0M22,-26Q32,-12 28,0',4.5,'#8A5A2B'),
simit:O(0,0,40,'#C9803A',3.5)+O(0,0,16,'#fff',3.5)+[...Array(18)].map((_,i)=>{const a=i*.349*1.0,r=i%2?33:24;return E(r*Math.cos(a),r*Math.sin(a),4,2.4,'#FBEBC4',1.2,`transform="rotate(${i*40} ${r*Math.cos(a)} ${r*Math.sin(a)})"`)}).join(''),
sut:R(-11,-54,22,12,C.mav,3)+D('M-10,-42H10V-26Q24,-16 24,0V44Q24,50 18,50H-18Q-24,50 -24,44V0Q-24,-16 -10,-26Z','#fff')+R(-24,4,48,24,C.mav,0,2.5)+ln('M-12,16q6,-8 12,0t12,0',3.5,'#fff'),
korna:D('M-34,-10H-10L30,-36V36L-10,10H-34Z',C.sar)+O(-42,0,12,'#444')+ln('M42,-18q12,18 0,36M54,-28q18,28 0,56',5,'#555'),
merd:D('M-50,46V32H-30V16H-10V0H10V-16H30V-32H50V46Z','#C9CDD1')+ln('M-50,18L46,-58',4,C.kah)+ln('M-40,32V10M0,0V-22M40,-32V-52',4,C.kah),
fenerl:ln('M0,-50V-36',3)+D('M-16,-36H16L24,-6L16,24H-16L-24,-6Z',C.tur)+ln('M-24,-6H24M-8,-36L-10,24M8,-36L10,24',2.5)+ln('M0,24V44M-6,24V38M6,24V38',3,C.kir),
saksi:G(0,0,.78,A.fasulye()),
mangal:D('M-44,-10H44Q40,20 0,22Q-40,20 -44,-10Z','#444')+ln('M-20,20L-32,48M20,20L32,48M-48,-12H48',5,'#666')+[-24,-4,16].map(x=>D(`M${x-6},-14C${x-14},-26 ${x-2},-34 ${x},-44C${x+4},-32 ${x+14},-26 ${x+6},-14Z`,C.tur,2.5)).join(''),
yuzme:O(16,-22,14,C.ten)+D('M2,-26Q16,-44 31,-26Q16,-20 2,-26Z',C.kir)+ln('M4,-2L-22,-28L-40,-10',10)+ln('M4,-2L-22,-28L-40,-10',5,C.ten)+ln('M-52,8q13,-12 26,0t26,0t26,0t26,0M-52,26q13,-12 26,0t26,0t26,0t26,0',5,C.mav),
kaplica:'',
ilac:G(0,0,1,LV.kare?'':''),
havlu:R(-34,-40,68,84,C.mor,4)+R(-34,20,68,10,'#fff',0,2.5)+ln('M-28,44v8M-14,44v8M0,44v8M14,44v8M28,44v8',3)+ln('M0,-40V20',2.5),
dukkan:G(0,48,.72,B.market),
kiraci:'',
karton:rot(-8,R(-34,-40,64,80,C.tur,2))+rot(6,R(-28,-38,64,80,C.sar,2)),
terazi:ln('M0,-40V40M-40,-28H40',5)+D('M-26,46H26L16,36H-16Z',C.kah)+[-40,40].map(x=>ln(`M${x},-28L${x-18},8M${x},-28L${x+18},8`,2.5)+D(`M${x-22},8H${x+22}Q${x},30 ${x-22},8Z`,C.sar)).join('')+O(0,-42,6,C.sar,2.5),
sandik:R(-42,-14,84,58,'#CFE3F5',4)+R(-48,-26,96,14,C.mav,3)+R(-18,-22,36,6,'#222',2,0)+rot(-6,R(-13,-56,28,34,'#fff',1)+ln('M-6,-46H8M-6,-38H8',3,'#8aa')),
otob:M.otobus(),yaya:G(0,0,.95,P.yaya('#3b3b3b')),
misir:D('M0,-46C18,-36 20,14 8,40H-8C-20,14 -18,-36 0,-46Z',pat('tugla',C.sar,'#B98A1E',12))+D('M-6,48C-40,30 -34,-6 -22,-14C-20,8 -10,26 -2,44Z',C.yes)+D('M6,48C40,30 34,-6 22,-14C20,8 10,26 2,44Z',C.yes),
su:A.matara(),helikopter:D('M-20,-8C-10,-26 34,-26 44,4C44,18 20,20 -10,18Q-24,8 -58,2V-8Z',C.kir)+D('M14,-16C30,-16 38,-6 40,4H14Z','#DFF1FB',2.5)+ln('M10,-22V-34M-38,-36H58',5)+O(-58,-4,10,'none',3.5)+ln('M-14,30H40M-2,18V30M26,18V30',4)+O(-4,4,8,'#fff',2),
satranc:D('M-24,44H24V34H16C18,8 26,-10 14,-30C6,-42 -6,-42 -8,-50L-14,-38C-28,-24 -30,-12 -28,-6L-18,-2L-4,-10C2,4 -14,14 -14,34H-24Z',C.kah)+O(-8,-24,3,'#222',0),
robotk:R(-24,-34,48,36,'#C9D0D6',6)+O(-10,-18,6,C.mav,2.5)+O(10,-18,6,C.mav,2.5)+ln('M-10,-6H10M0,-34V-48',4)+O(0,-50,5,C.kir,2.5)+R(-30,6,60,38,C.sar,5)+R(-14,14,28,16,'#fff',2,2.5)+ln('M-30,14L-46,28M30,14L46,28',6),
paletr:D('M-46,4C-46,-34 40,-46 48,-6C52,16 26,8 20,18C14,30 28,42 0,42C-28,42 -46,26 -46,4Z','#E3B77A')+[[-24,-8,C.kir],[-4,-22,C.sar],[20,-20,C.yes],[-22,16,C.mav]].map(a=>O(...a.slice(0,2),8,a[2],2.5)).join('')+O(2,26,6,'#fff',2.5),
elma:D('M0,-20C-16,-34 -44,-24 -40,8C-38,32 -18,46 0,38C18,46 38,32 40,8C44,-24 16,-34 0,-20Z',C.kir)+ln('M0,-20Q0,-34 8,-42',5,C.kah)+D('M6,-32Q18,-48 34,-40Q24,-26 6,-32Z',C.yes,2.5),
gomlek:D('M-20,-42L-50,-24L-40,2L-28,-4V44H28V-4L40,2L50,-24L20,-42L0,-28Z','#CFE3F5')+D('M-20,-42L0,-28L-12,-14ZM20,-42L0,-28L12,-14Z','#fff',2.5)+ln('M0,-28V44',2.5)+[-10,8,26].map(y=>O(6,y,3,'#fff',1.8)).join(''),
kafes:R(-40,-20,80,62,'#F6EFD8',4)+D('M-40,-20Q0,-64 40,-20Z','#F6EFD8')+ln('M-24,-30V42M-8,-38V42M8,-38V42M24,-30V42',2.5)+ln('M0,-42V-52',4),
coban:G(0,0,.62,N2.kuzu()),kova:N2.kova(),
};
const cal=(kod,f)=>n.kos(async()=>{await n.uret(kod,f())});
module.exports={...n,YZ,bal,konus,konus2,not,notlar,kut,ikili,sut,cizg,telf,X,cal};
