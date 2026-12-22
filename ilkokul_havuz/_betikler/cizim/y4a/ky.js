const n=require('./ort.js'),t0=require('./tortak.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,kafa,F,TIP,gen,sar,blok,M,N,N2,A,ok,H,pin,kagit,metin,ev,okul,yaprak}=n;
const Y={...F,...{nur:{stil:'kut',sac:C.kes,giysi:C.kir},kaan:{stil:'kisa',sac:'#8A5A2B',giysi:C.yes,kapuson:1},ada:{stil:'orgu',sac:'#C98B45',giysi:C.mav},nil:{stil:'at',sac:'#222',giysi:C.tur,toka:C.kir},umut:{stil:'kisa',sac:'#222',giysi:C.mor},asya:{stil:'uzun',sac:C.kes,giysi:C.sar,toka:C.kir},lale:{stil:'orgu',sac:'#222',giysi:C.yes},ela:{stil:'at',sac:'#B98A5A',giysi:C.mor,toka:C.kir},sevgi:{stil:'orgu',sac:C.koyu,giysi:C.tur},ali:{stil:'kisa',sac:'#4a3320',giysi:C.gri},selin:{stil:'topuz',sac:C.kes,giysi:C.kir},leyla:{stil:'uzun',sac:'#222',giysi:C.mor},satici:{stil:'kasket',sac:'#777',biyik:1,giysi:C.yes,yaka:1},dede:TIP.dede,nine:TIP.nine,amca:{stil:'kisa',sac:C.koyu,biyik:1,giysi:C.mav,yaka:1},hala:{stil:'kut',sac:'#7A4B2A',gozluk:1,giysi:C.yes}}};
const yz=(k,r=50)=>yuz(0,0,r,Y[k]);
const X={};
X.battaniye=()=>R(-46,-14,92,46,pat('cizgi',C.mor,'#fff',18),10)+R(-46,-34,92,30,pat('cizgi','#C3A8DC','#fff',18),10)+ln('M-46,8H46',2.5);
X.kalemkutu=()=>R(-50,-16,100,42,C.mav,14)+ln('M-40,-4H30',4,'#fff')+R(28,-8,14,9,C.sar,2,2)+'<g transform="translate(-14,-26) rotate(12)">'+N2.kalem().replace(/^/,'')+'</g>';
X.kalemkutu=()=>G(-6,-24,.5,'<g transform="rotate(-10)">'+N2.kalem()+'</g>')+R(-50,-16,100,44,C.mav,14)+ln('M-40,-2H28',4,'#fff')+R(26,-7,15,10,C.sar,2,2);
X.dus=()=>ln('M34,46V-40H-4V-26',7,'#777')+D('M-28,-10Q-26,-28 -4,-28Q18,-28 20,-10Z','#C9D0D6')+ln('M-22,2L-28,42M-10,2L-13,42M2,2L3,42M14,2L19,42',4.5,C.mav);
X.bulasik=()=>N2? D('M-46,6H46L38,42H-38Z','#C9D0D6')+O(-14,-10,26,'#fff')+O(-14,-10,15,'#DCE9F4',2)+O(20,-4,20,'#fff')+D('M-46,6H46L38,42H-38Z','#C9D0D6')+[[-28,4,9],[-8,2,11],[14,4,9],[32,2,8]].map(a=>O(...a,'#EAF6FD',2)).join(''):'';
X.disfirca=()=>'<g transform="rotate(-25)">'+R(-52,-6,100,12,C.kir,6)+[0,1,2,3,4].map(i=>R(18+i*6,-22,6,16,i%2?'#fff':C.su,1,2)).join('')+D('M16,-22Q24,-36 34,-28Q46,-36 48,-22Z','#fff',2.5)+'</g>';
X.ates=()=>D('M0,34C-34,32 -30,-2 -12,-18C-10,-4 -2,-8 -4,-46C22,-28 38,8 24,26Q16,34 0,34Z',C.tur)+D('M2,34C-14,32 -14,14 -2,0C2,12 10,6 12,-4C22,16 18,32 2,34Z',C.sar,2.5)+'<g transform="translate(0,40) rotate(9)">'+R(-40,-6,80,12,C.kah,5)+'</g><g transform="translate(0,40) rotate(-9)">'+R(-40,-6,80,12,'#8A5A2B',5)+'</g>';
X.ruzgar=()=>ln('M-52,-14H14Q32,-16 30,-32Q24,-44 12,-34M-40,4H40Q58,6 52,24Q42,34 32,22M-52,22H6Q20,24 16,38Q8,46 0,38',6,'#5B8FB5')+[[-20,-32],[44,-14],[-28,36]].map(([x,y])=>D(`M${x},${y+7}Q${x-9},${y} ${x},${y-11}Q${x+9},${y} ${x},${y+7}Z`,C.tur,2)).join('');
X.yanan=()=>G(-24,0,.8,M.agac())+G(26,8,.85,D('M-6,46V2L-22,-18M0,20L18,-8M-4,4L6,-34',  'none',9)+ln('M-6,46V2L-22,-18M0,20L18,-8M-4,4L6,-34',5,'#444')+D('M0,46C-26,44 -20,18 -8,8C-4,18 2,8 0,-10C22,8 26,36 14,44Z',C.tur));
X.hilal=(x,y,r,f='#D8161B',z='#fff')=>O(x,y,r,f,0)+O(x+r*.3,y,r*.78,z,0);
X.doktor=()=>ln('M-16,-28V-42H16V-28',7,'#555')+R(-46,-28,92,66,'#fff',9)+X.hilal(-2,5,20);
X.eczane=(s=1)=>G(0,0,s,R(-62,-78,124,78,'#F4F8FA')+R(-70,-94,140,18,C.kir)+R(-52,-50,54,30,C.su,0,2.5)+R(18,-48,30,48,C.kah,0,2.5)+R(-26,-128,52,40,'#fff',4)+X.hilal(-1,-108,14));
X.baklava=()=>E(0,18,60,20,'#fff')+E(0,16,46,13,'#E4EEF5',2)+[[-24,8],[8,4],[-6,20],[26,16]].map(([x,y])=>D(`M${x-18},${y}L${x},${y-9}L${x+18},${y}L${x},${y+9}Z`,'#E0A23F',2.5)+D(`M${x-18},${y}V${y+7}L${x},${y+16}V${y+9}ZM${x+18},${y}V${y+7}L${x},${y+16}V${y+9}Z`,'#B9762A',2)+O(x,y,3.5,C.yes,0)).join('');
X.cadir=()=>D('M-60,40L-6,-40H10L62,40Z','#F1F3F5',3.5)+D('M-60,40L-6,-40L22,40Z',pat('dik','#fff','#9FC3DE',16))+D('M-34,40L-6,-26L4,40Z','#5B6670')+ln('M-66,40H68',4);
X.tabakbos=()=>O(0,0,34,'#fff')+O(0,0,21,'#DCE9F4',2.5)+ln('M-46,-28V-12Q-46,-4 -52,-4M-52,-28V-4V34M-58,-28V-12Q-58,-4 -52,-4',3.5,'#777')+ln('M50,34V-28Q60,-12 50,4',4,'#777');
X.havuz=()=>R(-50,-24,100,60,'#8FD0F2',10)+ln('M-40,2q10,-8 20,0t20,0t20,0t20,0M-40,20q10,-8 20,0t20,0t20,0t20,0',4,'#fff')+ln('M18,10V-34Q18,-46 28,-44M34,10V-34Q34,-46 44,-44M18,-12H34M18,-2H34',4.5,'#777');
X.salincak=()=>ln('M-44,44L-30,-40H30L44,44M-30,-40L-18,44M30,-40L18,44',6,C.mav)+ln('M-12,-38V10L-20,24',3)+ln('M12,-38V-10',3)+'<g transform="translate(2,28) rotate(32)">'+R(-22,-4,44,9,C.kir,2,2.5)+'</g>'+ln('M12,-10l5,8',3);
X.karyol=()=>D('M-54,44L-12,-20H12L54,44Z','#8d97a3')+ln('M0,-14V-4M0,6V18M0,28V42',4,'#fff')+D('M-54,44Q-58,18 -40,20Q-34,4 -20,8L-34,44ZM54,44Q58,18 40,20Q34,4 20,8L34,44Z','#fff')+[[-36,-26],[0,-40],[36,-28],[-18,-46],[20,-48],[-50,-6],[50,-6]].map(([x,y])=>ln(`M${x-6},${y}H${x+6}M${x},${y-6}V${y+6}M${x-4},${y-4}l8,8M${x+4},${y-4}l-8,8`,2,'#5B8FB5')).join('');
X.braille=()=>D('M0,-26C-14,-34 -36,-34 -54,-28V34C-36,28 -14,28 0,36C14,28 36,28 54,34V-28C36,-34 14,-34 0,-26Z','#FFF8E6')+ln('M0,-26V36',3)+[-44,-28,-14,10,24,38].map((x,i)=>[-16,0,16].map((y,j)=>[[0,0],[7,0],[0,6],[7,6]].filter((_,k)=>(i*3+j*2+k)%3).map(q=>O(x+q[0],y+q[1],2.2,'#333',0)).join('')).join('')).join('');
X.ilac=()=>R(-14,-46,28,16,'#fff',3)+R(-24,-30,48,74,'#B5651D',8)+R(-24,-12,48,34,'#fff',0,2.5)+ln('M-14,-2H14M-14,10H6',3,'#8aa');
const bul=(f)=>D('M-38,8C-60,6 -58,-24 -36,-22C-32,-48 6,-50 12,-28C34,-40 54,-10 36,4Q34,8 28,8Z',f);
X.gunes=()=>A.gunes();X.yagmur=()=>bul('#C9D3DB')+[-32,-14,4,22].map((x,i)=>ln(`M${x},${18+i%2*4}l-7,18`,4.5,C.mav)).join('');
X.firtina=()=>bul('#7d8893')+D('M4,6L-14,30H-2L-10,52L18,22H4L14,6Z',C.sar,2.5)+ln('M-54,20H-26M-60,32H-28M26,20H54M26,34H48',4,'#5B8FB5');
X.vida=()=>D('M-16,-34H16V-22H-16Z','#AEB4BA')+D('M-8,-22H8V26L0,40L-8,26Z','#C9D0D6')+ln('M-8,-12L8,-6M-8,0L8,6M-8,12L8,18',2.5);
X.makas=()=>ln('M-26,34L20,-40',8,K)+ln('M26,34L-20,-40',8,K)+ln('M-26,34L20,-40',4,'#D3D8DD')+ln('M26,34L-20,-40',4,'#D3D8DD')+O(-26,32,14,'none',7)+O(26,32,14,'none',7)+O(-26,32,14,'none',0,`stroke="${C.kir}" stroke-width="4"`)+O(26,32,14,'none',0,`stroke="${C.kir}" stroke-width="4"`)+O(0,-8,4,'#555',2);
X.satranc=()=>O(0,-26,13,'#fff')+D('M-9,-14H9L15,24H-15Z','#fff')+R(-22,24,44,14,'#fff',4)+R(-16,-16,32,7,'#fff',3);
X.megafon=()=>D('M-40,-12H-14L34,-38V34L-14,12H-40Z',C.kir)+R(-46,-12,12,24,'#8E1F1B',3)+D('M-26,12H-10L-4,38H-18Z','#5B6670')+ln('M44,-18Q54,0 44,16',5);
X.cesme=()=>G(0,44,.85,n.B.cesme);
X.lamba=()=>ln('M-14,48V-34Q-14,-46 0,-46H14',7,'#5B6670')+D('M8,-46H34L42,-28H0Z','#5B6670')+R(-26,46,24,8,'#444',2)+E(21,-24,14,7,'#fff',2.5);
X.koridor=()=>ln('M0,-50V-30',4)+D('M-26,-8Q-24,-30 0,-30Q24,-30 26,-8Z','#5B6670')+D('M-12,-8Q0,14 12,-8Z','#fff')+ln('M-44,46V-10M44,46V-10M-44,46H44',3.5,'#999');
X.itisme=()=>ln('M-16,40V10M16,40V10',2,'none');
X.sabun=()=>R(-34,-2,68,36,C.mor,14)+ln('M-14,14H14',4,'#fff')+[[-20,-18,10],[4,-24,14],[26,-14,8],[14,-44,6]].map(a=>O(...a,'#EAF6FD',2.5)).join('');
X.servis=M.otobus;
const sorK=(x,y,w,h,s=64)=>R(x,y,w,h,'#fff',14,4,'stroke-dasharray="14 10"')+T(x+w/2,y+h/2+s*.36,'?',s);
// yatay akış: ol [{i,k,t,no,alt}|'?'] 
function akisX(ol,o={}){const W=o.W||1140,g=o.g||46,m=ol.length,w=(W-40-g*(m-1))/m,s=o.s||27,ih=o.ih??130;const ls=ol.map(q=>q=='?'||q.bos?[]:sar(q.t,s,w-22,o.b||400));const nl=Math.max(...ls.map(l=>l.length)),h=ih+nl*s*1.32+26+(o.no?10:0),y=o.y??20;let S='';
 ol.forEach((q,i)=>{const x=20+i*(w+g),cx=x+w/2;if(q=='?')S+=sorK(x,y,w,h,76);else{S+=R(x,y,w,h,(o.f&&o.f[i%o.f.length])||'#fff',14,3.5)+G(cx,y+ih/2+6,q.k||.95,q.i)+ls[i].map((l,j)=>T(cx,y+ih+s+(j+(nl-ls[i].length)/2)*s*1.32,l,s,'middle','#222',o.b||400)).join('')}
  if(o.no)S+=O(x+4+18,y+22,20,C.sar)+T(x+22,y+32,i+1,28);if(i<m-1)S+=ok(x+w+5,y+h/2,x+w+g-3,y+h/2,6)});return{S,h,w,W,y1:y+h}}
function akisY(ol,o={}){const W=900,s=o.s||32,x=o.x??90,w=o.w||720;let y=o.y??20,S='';ol.forEach((q,i)=>{const h=o.h||118;if(q=='?')S+=sorK(x,y,w,h);else S+=R(x,y,w,h,(o.f&&o.f[i%o.f.length])||'#fff',14,3.5)+G(x+78,y+h/2,q.k||.9,q.i)+blok(x+150,y+h/2,q.t,s,w-170,'start',o.b||400);y+=h;if(i<ol.length-1){S+=ok(x+w/2,y+4,x+w/2,y+48,7);y+=52}});return{S,y}}
// kart ızgarası
function kartlar(ol,o={}){const W=o.W||900,c=o.c||2,g=o.g||24,s=o.s||30,ih=o.ih||130,x0=o.x0??20,w=(W-2*x0-g*(c-1))/c;let y=o.y??20,S='';const f=o.f||['#FFF7DC','#E6F3DF','#E6F1FB','#FCE9E4'];
 for(let r=0;r*c<ol.length;r++){const sat=ol.slice(r*c,r*c+c),ls=sat.map(q=>sar(q.t,s,w-36,400)),nl=Math.max(...ls.map(l=>l.length)),bh=sat[0].bas?46:0,h=ih+bh+nl*s*1.32+30;
  sat.forEach((q,i)=>{const x=x0+i*(w+g),cx=x+w/2,j=r*c+i;S+=R(x,y,w,h,f[j%f.length],14,3.5)+(o.pin?pin(cx,y+4,[C.kir,C.mav,C.yes,C.mor][j%4]):'')+G(cx,y+ih/2+12,q.k||1,q.i)+(o.no?O(x+36,y+36,26,C.sar)+T(x+36,y+48,j+1,33):'')+(q.bas?T(cx,y+ih+38,q.bas,34):'')+ls[i].map((l,k)=>T(cx,y+ih+bh+s+4+(k+(nl-ls[i].length)/2)*s*1.32,l,s,'middle','#222',400)).join('')});y+=h+g}
 return{S,y:y-g}}
// konuşma: [ad,yüz,söz]
function konus(ol,o={}){const s=o.s||34,W=900,r=o.r||72;let y=20,S='';ol.forEach(([ad,yk,t],i)=>{const sag=o.karsi&&i%2,bw=660,l=sar(t,s,bw-50,400),h=Math.max(2*r+44,l.length*s*1.35+50),cx=sag?W-r-26:r+26,bx=sag?20:W-20-bw,f=['#FFF7DC','#E6F1FB','#E6F3DF','#FCE9E4'][i%4],cy=y+h/2;
  const q=cy-18,xk=sag?bx+bw:bx;S+=R(bx,cy-(l.length*s*1.35+46)/2,bw,l.length*s*1.35+46,f,24,3.5)+D(sag?`M${xk-3},${q-14}L${xk+30},${q+2}L${xk-3},${q+18}`:`M${xk+3},${q-14}L${xk-30},${q+2}L${xk+3},${q+18}`,f,3.5)+R(sag?xk-8:xk+2,q-13,6,30,f,0,0);
  S+=blok(bx+bw/2,cy,t,s,bw-50,'middle',400)+yuz(cx,cy-20,r,Y[yk])+T(cx,cy+r+18,ad,32);y+=h+26});return[W,y,S]}
// liste kâğıdı
function liste(o){const s=o.s||34,rh=o.rh||84,W=900,x=o.x??90,w=o.w||720;if(!o.ad){let S=R(x,20,w,rh*o.sat.length+24,o.f||'#fff',12,4);o.sat.forEach((q,i)=>{const cy=32+rh*(i+.5);if(i)S+=ln(`M${x+24},${cy-rh/2}H${x+w-24}`,2,'#C9D0D6');S+=q(x,cy,w)});return[W,64+rh*o.sat.length,S]}const y0=20,h=120+rh*o.sat.length+(o.alt?80:20);let S=R(x,y0,w,h,o.f||'#fff',12,4)+D(`M${x+2},${y0+96}V${y0+14}Q${x+2},${y0+2} ${x+14},${y0+2}H${x+w-14}Q${x+w-2},${y0+2} ${x+w-2},${y0+14}V${y0+96}Z`,o.hf||'#CFE3F5',0)+ln(`M${x},${y0+96}H${x+w}`,3)+T(x+w/2+(o.ik?40:0),y0+63,o.ad,o.as||40);if(o.ik)S+=G(x+w/2-gen(o.ad,o.as||40)/2-22,y0+50,.72,o.ik);
 o.sat.forEach((q,i)=>{const cy=y0+108+rh*(i+.5);if(i)S+=ln(`M${x+24},${cy-rh/2}H${x+w-24}`,2,'#C9D0D6');S+=q(x,cy,w)});if(o.alt)S+=T(x+w/2,y0+h-34,o.alt,30,'middle','#222',400);return[W,y0+h+20,S]}
// el yazısı kâğıdı
function elyaz(x,y,w,t,o={}){const s=o.s||38,l=[];t.split('\n').forEach(p=>sar(p,s*.86,w-90,400).forEach(q=>l.push(q)));const lh=s*1.45,h=l.length*lh+(o.imza?lh:0)+(o.ust||0)+70;let S=(o.duz?R(x,y,w,h,o.f||'#FFFDF2',6,3.5):kagit(x,y,w,h,o.f||'#FFF6DC'));for(let i=0;i<l.length+(o.imza?1:0);i++)if(!o.ciz0)S+=ln(`M${x+30},${y+(o.ust||0)+30+lh*(i+1)}H${x+w-30}`,1.6,'#C9B98F');
 S+=l.map((q,i)=>H(x+44,y+(o.ust||0)+20+lh*(i+1),q,s)).join('')+(o.imza?H(x+w-56,y+(o.ust||0)+20+lh*(l.length+1),o.imza,s+2,'end'):'');return{S,h}}
const duy=(k,f)=>{const g=(q,z=C.sar)=>O(0,0,44,f||z,3.5)+q,gz=O(-15,-10,5.5,'#222',0)+O(15,-10,5.5,'#222',0);return{mutlu:g(gz+D('M-22,10Q0,34 22,10','none',4.5)),uzgun:g(gz+D('M-19,26Q0,4 19,26','none',4.5),'#A9CBE8'),ofke:g(gz+ln('M-26,-26L-8,-17M26,-26L8,-17',5)+D('M-16,24Q0,8 16,24Z','#fff',4),'#E8776F'),heyecan:g(O(-15,-10,9,'#fff',2.5)+O(15,-10,9,'#fff',2.5)+O(-15,-9,4,'#222',0)+O(15,-9,4,'#222',0)+D('M-18,10H18Q14,32 0,32Q-14,32 -18,10Z','#8E1F1B',3)),rahat:g(ln('M-23,-10Q-15,-3 -7,-10M23,-10Q15,-3 7,-10',4.5)+D('M-15,13Q0,24 15,13','none',4.5),'#BFE0A6')}[k]};
// ikili sütun
function ikili(o){const W=900,xl=140,xr=870,yt=150,Hh=o.H||460,yb=yt+Hh,px=Hh/o.mx,m=o.k.length,a=(xr-xl)/m,b=120;let S=T(450,52,o.ad,38);let lx=450-(o.l.reduce((q,z)=>q+gen(z,30)+90,0))/2;o.l.forEach((z,i)=>{S+=R(lx,78,36,32,o.f[i],3)+T(lx+48,105,z,30,'start');lx+=gen(z,30)+90});S+=R(xl,yt-6,xr-xl,Hh+6,'#F7FAFC',0,0);
 for(let v=0;v<=o.mx;v+=o.adim)S+=ln(`M${xl-8},${yb-v*px}H${xr}`,1.8,'#BAC3CB')+T(xl-16,yb-v*px+10,v,28,'end','#222',400);
 o.k.forEach((k,i)=>{const cx=xl+a*(i+.5);o.v[i].forEach((v,j)=>S+=R(cx+(j?6:-b-6),yb-v*px,b,v*px,o.f[j],0,3.5));S+=blok(cx,yb+(sar(k,30,a-20).length>1?50:32),k,30,a-20)});
 return[W,yb+(Math.max(...o.k.map(k=>sar(k,30,a-20).length))>1?100:64),S+ln(`M${xl},${yt-10}V${yb}H${xr}`,5)+`<text transform="translate(40,${(yt+yb)/2}) rotate(-90)" font-size="30" text-anchor="middle" font-weight="700" fill="#222">${o.ek}</text>`]}
const cerc=(w,h,c,ic,f='#FFFDF6')=>R(10,10,w-20,h-20,f,14,4)+R(24,24,w-48,h-48,'none',8,0,`stroke="${c}" stroke-width="7"`)+ic;
const gor=async(kod,o)=>n.uret(kod,o);
const hepsi=(...a)=>n.kos(async()=>{for(const[k,f]of a)await gor(k,f())});
const c9=(w,h,s)=>[w,h,s];
module.exports={...n,Y,yz,X,sorK,akisX,akisY,kartlar,konus,liste,elyaz,duy,ikili,cerc,hepsi};
