const g=require('./og.js');const{K,C,st,pat,R,O,E,D,G,T,poly,yildiz,ln,N,S,P,LV,kafa,yuz,F}=g;
let WD={400:{},700:{}};
const basla=f=>g.basla(async()=>{for(const b of[400,700])WD[b]=await global.pg.evaluate(b=>{const c=document.createElement('canvas').getContext('2d');c.font=`${b} 100px "DejaVu Sans"`;const o={};for(let i=32;i<400;i++){const k=String.fromCharCode(i);o[k]=c.measureText(k).width/100}for(const k of'“”’–…→')o[k]=c.measureText(k).width/100;return o},b);await f()});
const gen=(t,s,b=700)=>[...String(t)].reduce((a,c)=>a+(WD[b][c]??.65),0)*s;
const sar=(t,s,w,b=700)=>{const o=[];for(const par of String(t).split('\n')){let c='';for(const k of par.split(' ')){const d=c?c+' '+k:k;if(c&&gen(d,s,b)>w){o.push(c);c=k}else c=d}o.push(c)}return o};
const blok=(x,cy,t,s,w,a='middle',b=700,c='#222',lh=1.3)=>{const l=sar(t,s,w,b),y0=cy-(l.length-1)*s*lh/2+s*.36;return l.map((q,i)=>T(x,y0+i*s*lh,q,s,a,c,b)).join('')};
const tik=(x,y,s=1.05,c)=>g.tik(x,y,s,c);
// başlık + yanında simge
const bas=(t,o={})=>{const s=o.s||36,W=o.W||900,cy=o.cy||42,iw=o.ic?70:0,mw=W-80-2*iw,l=sar(t,s,mw),gw=Math.max(...l.map(q=>gen(q,s)));return blok(W/2+iw/2,cy+(l.length-1)*s*.65,t,s,mw)+(o.ic?G(W/2-gw/2-12,cy+(l.length-1)*s*.65,o.ik||.6,o.ic):'')};
const bl=(t,s=36,w=820)=>sar(t,s,w).length;
// sütun grafiği. o:{ad,k,v,mx,et,ara,h,ek,f,ust,ic,bw,zemin}
function graf(o){const n=o.k.length,H=o.h||420,mx=o.mx,et=o.et||1,ara=o.ara||et,x0=o.ek?130:96,x1=880,nl=bl(o.ad,36,o.ic?680:820),yT=64+nl*46,y0=yT+H,Y=v=>y0-v/mx*H;let s=bas(o.ad,{ic:o.ic,ik:o.ik});
 s+=R(x0,yT,x1-x0,H,o.zemin||'#fff',0,0);
 for(let v=0;v<=mx+1e-9;v+=ara){const b=v%et==0;s+=D(`M${b?x0-8:x0},${Y(v)}H${x1}`,'none',b?2:1.3,b?'#AEB6BE':'#D3D8DD');if(b)s+=T(x0-16,Y(v)+10,v,o.es||27,'end','#222',400)}
 const a=(x1-x0)/n,w=o.bw||Math.min(110,a*.56);let mxl=1;
 o.k.forEach((k,i)=>{const f=Array.isArray(o.f)?o.f[i]:o.f,cx=x0+a*(i+.5);if(o.v[i])s+=R(cx-w/2,Y(o.v[i]),w,y0-Y(o.v[i]),f,0,3.5);if(o.ust)s+=T(cx,Y(o.v[i])-10,o.v[i],30);const l=sar(k,o.ks||29,a-10);mxl=Math.max(mxl,l.length);l.forEach((q,j)=>s+=T(cx,y0+38+j*36,q,o.ks||29))});
 s+=D(`M${x0},${yT-10}V${y0}H${x1}`,'none',4.5);
 if(o.ek)s+=`<text transform="translate(42,${(yT+y0)/2}) rotate(-90)" font-size="29" text-anchor="middle" font-weight="700" fill="#222">${o.ek}</text>`;
 return[900,y0+24+mxl*36+(o.alt||0),s]}
// tablo. hücre: metin | '✓' | (cx,cy,x,y)=>svg
function tab(o){const W=o.w.reduce((a,b)=>a+b),x0=o.x??(900-W)/2,s=o.s||31,rh=o.rh||78,hh=o.bas?(o.hh||72):0;let y=o.y??22,z='';
 if(o.ad){z+=bas(o.ad,{ic:o.ic,ik:o.ik,cy:y+20});y+=bl(o.ad,36,o.ic?680:820)*46+18}
 const y1=y,al=o.alt||['#fff','#F6F8FA'];
 const hc=(v,x,yy,w,h,i,b)=>v==='✓'?tik(x+w/2,yy+h/2):typeof v=='function'?v(x+w/2,yy+h/2,x,yy):(!i&&!o.orta)?blok(x+20,yy+h/2,v,s,w-30,'start',b):blok(x+w/2,yy+h/2,v,s,w-18,'middle',b);
 if(o.bas){let x=x0;o.bas.forEach((v,i)=>{z+=R(x,y,o.w[i],hh,o.hf||'#CFE3F5',0,3)+(typeof v=='function'?v(x+o.w[i]/2,y+hh/2):v?blok(x+o.w[i]/2,y+hh/2,v,o.hs||s,o.w[i]-14):'');x+=o.w[i]});y+=hh}
 o.sat.forEach((r,j)=>{let x=x0;const h=o.rhs?o.rhs[j]:rh;r.forEach((v,i)=>{z+=R(x,y,o.w[i],h,(i==0&&o.sol)||al[j%2],0,3)+hc(v,x,y,o.w[i],h,i,(i==0&&!o.ince)||o.kalin?700:400);x+=o.w[i]});y+=h});
 z+=`<rect x="${x0}" y="${y1}" width="${W}" height="${y-y1}" fill="none" ${st(5)}/>`;return[900,Math.ceil(y+22),z,y]}
// simge + metin hücresi
const it=(ic,t,k=.6,s=30,w=400,b=400,ix=52)=>(cx,cy,x)=>G(x+ix,cy,k,ic)+blok(x+ix*2+6,cy,t,s,w,'start',b);
const im=(ic,k=.7)=>(cx,cy)=>G(cx,cy,k,ic);
const igne=(x,y,f=C.kir)=>D(`M${x},${y}L${x-9},${y+24}`,'none',3.5,'#666')+O(x,y,12,f,3)+O(x-4,y-4,3,'#fff',0);
const mantar=(W,H)=>R(8,8,W-16,H-16,C.kah,8,5)+R(30,30,W-60,H-60,'#EBCB98',2,3)+[...Array(46)].map((_,i)=>O(44+(i*197)%(W-90),46+(i*131)%(H-94),2.4,'#C9A268',0)).join('');
const kagit=(x,y,w,h,f='#fff')=>D(`M${x},${y}H${x+w}V${y+h-36}L${x+w-36},${y+h}H${x}Z`,f,3.5)+D(`M${x+w},${y+h-36}H${x+w-36}V${y+h}Z`,'#DDE3E8',3);
const cz=(x,y,w,h,ar,f='#FFFEF8',m=1)=>{let s=R(x,y,w,h,f,8,3.5);for(let k=y+ar;k<y+h-10;k+=ar)s+=ln(`M${x+3},${k}H${x+w-3}`,2,'#A9CBE8');return s+(m?ln(`M${x+56},${y+2}V${y+h-2}`,3,'#E08A86'):'')};
const ok=(x1,y,x2,w=6)=>ln(`M${x1},${y}H${x2-6}`,w)+D(`M${x2-18},${y-13}L${x2},${y}L${x2-18},${y+13}Z`,K,2);
// gövdeli kişi: baş merkezi 0,0; ölçek kafa ile aynı
const govde=(o,d='')=>{const[a,b]=kafa(o);return a+D('M-62,150 C-66,80 -50,56 -18,52 H18 C50,56 66,80 62,150Z',o.giysi)+d+b};
// ---- ek nesneler
const X={
kofte:E(0,18,54,24,'#fff')+D('M-46,14Q-20,-2 0,8Q24,-4 46,14Q20,30 0,26Q-24,30 -46,14Z','#9CCB6B',2.5)+[[-24,2,-14],[6,-4,8],[28,8,22],[-4,14,-6]].map(([x,y,a])=>`<g transform="translate(${x},${y}) rotate(${a})">`+E(0,0,17,10,'#C9743A',2.8)+ln('M-9,-3v6M-3,-4v8M3,-4v8M9,-3v6',1.8,'#8E4A22')+'</g>').join(''),
patates:[[-20,-34,-9],[-9,-44,-3],[2,-38,3],[13,-46,7],[22,-32,12]].map(([x,y,a])=>`<g transform="rotate(${a})">`+R(x-5,y,11,52,C.sar,1,2.5)+'</g>').join('')+D('M-34,-6Q0,14 34,-6L25,46H-25Z',pat('dik',C.kir,'#fff',18)),
ayran:D('M-28,-26H28L21,44H-21Z','#F4F8FB')+E(0,-27,28,9,'#fff')+[[-10,-31,7],[4,-33,8],[14,-28,6],[-2,-26,6]].map(a=>O(a[0],a[1],a[2],'#fff',2)).join('')+ln('M-18,-8L-13,30',4,'#fff')+ln('M-21,2H21M-19,18H19',4,'#BFD6E6'),
gazoz:D('M-9,-52H9V-30Q22,-18 22,-2V42Q22,48 16,48H-16Q-22,48 -22,42V-2Q-22,-18 -9,-30Z','#CFEBD0')+R(-11,-58,22,10,C.kir,2,2.5)+R(-22,2,44,24,C.sar,0,2.5)+[[-8,-10],[4,-16],[9,-4],[-10,34],[6,38],[2,32]].map(a=>O(a[0],a[1],2.8,'#fff',1.5)).join(''),
cikolata:'<g transform="rotate(-14)">'+R(-26,-46,52,64,'#7A4B2A',3)+ln('M0,-46V10M-26,-26H26M-26,-6H26',3,'#4a2c17')+D('M-30,2L-18,-4L-6,2L6,-4L18,2L30,-4V48H-30Z',C.mor)+ln('M-18,24H18',6,'#fff')+'</g>',
salata:D('M-36,-2C-50,-22 -26,-38 -14,-26C-8,-46 14,-44 16,-28C34,-40 50,-18 36,-2Z','#8CC760')+O(-14,-14,10,C.kir,2.5)+O(14,-12,10,C.kir,2.5)+E(0,-24,8,6,'#EAF5C9',2)+D('M-48,-4H48Q46,38 16,42H-16Q-46,38 -48,-4Z','#DCE9F4'),
makarna:E(0,22,54,22,'#fff')+D('M-34,18C-40,-8 -20,-24 0,-22C22,-24 42,-6 34,18C16,28 -16,28 -34,18Z','#F6D77A')+ln('M-26,14Q-22,-10 -4,-14Q16,-12 14,4Q8,16 -4,8M26,14Q26,-4 14,-12M-14,20Q4,26 22,16',2.8,'#C79A2A')+D('M-13,-18Q0,-34 13,-18Q10,-8 0,-10Q-10,-6 -13,-18Z',C.kir,2.5),
brokoli:D('M-12,48L-9,8L-26,-8L-14,-14L0,0L14,-14L26,-8L9,8L12,48Z','#A8CF7C')+[[-28,-14,16],[28,-14,16],[-14,-30,17],[14,-30,17],[0,-16,16]].map(a=>O(...a,'#4F9443',3)).join('')+[[-28,-16],[-14,-34],[12,-34],[28,-16],[0,-18],[-20,-22],[20,-24]].map(a=>O(a[0],a[1],2.2,'#2f5e28',0)).join(''),
kek:D('M-38,4H38L28,44H-28Z',pat('dik','#F3D9B4',C.tur,13))+D('M-44,4C-52,-14 -36,-26 -26,-26C-20,-44 20,-44 26,-26C36,-26 52,-14 44,4Z','#A8653A')+[[-22,-12],[0,-24],[20,-12],[4,-6]].map(a=>E(a[0],a[1],4,3,'#4a2c17',0)).join(''),
balik:D('M-46,0C-26,-30 14,-30 32,-4L54,-22V22L32,4C14,30 -26,30 -46,0Z','#8FB7D3')+O(-30,-4,4,'#222',0)+ln('M-18,-16Q-10,0 -18,16M-4,-8q6,8 0,16M10,-7q6,7 0,14',3),
ispanak:[[-22,-24],[22,24],[0,0]].map(([a,b],i)=>`<g transform="translate(${a},34) rotate(${a*1.3})">`+D('M0,0C-26,-14 -24,-54 0,-72C24,-54 26,-14 0,0Z',i==2?'#5EA24C':'#3F8038')+ln('M0,14V-56M0,-18L-10,-30M0,-18L10,-30M0,-36L-8,-46M0,-36L8,-46',2.8,'#CDEBAA')+'</g>').join(''),
tv:R(-48,-36,96,64,'#3C4654',5)+R(-40,-28,80,48,'#BFE3F7',2,2.5)+O(-16,-6,10,C.sar,2.5)+D('M-40,20L-10,-2L10,12L24,0L40,14V20Z',C.yes,2.5)+ln('M-24,28L-30,44M24,28L30,44',6),
oyunk:D('M-30,-22H30C52,-22 58,30 42,34C30,36 26,16 16,16H-16C-26,16 -30,36 -42,34C-58,30 -52,-22 -30,-22Z','#6E7F93')+ln('M-26,-12V8M-36,-2H-16',7,'#fff')+O(24,-9,6,C.kir,2.5)+O(36,2,6,C.sar,2.5),
gunes:[0,45,90,135,180,225,270,315].map(a=>`<path d="M0,-34V-50" ${st(6,'#E0A21B')} transform="rotate(${a})"/>`).join('')+O(0,0,26,C.sar),
dis:D('M0,-26C14,-42 42,-36 38,-6C36,14 30,44 18,44C8,44 12,12 0,12C-12,12 -8,44 -18,44C-30,44 -36,14 -38,-6C-42,-36 -14,-42 0,-26Z','#fff')+D('M-26,-14Q-24,-26 -14,-26','none',4,'#9FD0EE'),
firca:'<g transform="rotate(-24)">'+R(-52,4,104,12,C.mav,6)+D('M-50,4V-14H-12V4Z','#fff')+ln('M-42,-13V3M-34,-13V3M-26,-13V3M-19,-13V3',2.5,'#8aa')+D('M-52,-14Q-46,-28 -32,-22Q-18,-30 -10,-14Z','#A9E0D8',2.5)+'</g>',
roket:D('M0,-54C22,-34 24,0 18,26H-18C-24,0 -22,-34 0,-54Z','#fff')+D('M0,-54C10,-45 16,-34 19,-22H-19C-16,-34 -10,-45 0,-54Z',C.kir)+D('M-19,2L-36,30L-17,26ZM19,2L36,30L17,26Z',C.kir)+O(0,-4,10,C.su)+D('M-11,27L0,54L11,27Z',C.tur),
kisim:g.silu(0,0,40),
kosu:O(12,-40,11,C.ten)+D('M2,-28L20,-24L10,6L-10,2Z',C.kir)+ln('M14,-22L32,-8L42,-18M4,-22L-14,-20L-22,-6',7,C.ten)+ln('M-2,4L18,18L10,44M-4,4L-20,22L-42,20',10,'#3F5F8F'),
satranc:D('M-24,44H24V34H16C18,8 26,-10 14,-30C6,-42 -6,-42 -8,-50L-14,-38C-28,-24 -30,-12 -28,-6L-18,-2L-4,-10C2,4 -14,14 -14,34H-24Z',C.kah)+O(-8,-24,3,'#222',0),
tel:R(-22,-46,44,92,'#3C4654',8)+R(-16,-34,32,64,'#BFE3F7',2,2)+O(0,38,4,'#fff',0),
dondurma:D('M-24,-2H24L0,54Z','#E8B86A')+ln('M-16,14L8,34M-6,0L14,20M16,14L-8,34M6,0L-14,20',2,'#A8733F')+O(-13,-12,18,'#F3A9B4')+O(13,-12,18,'#FBF3DF')+O(0,-30,18,'#8A5A3A')+O(4,-50,6,C.kir),
sandik:R(-42,-18,84,62,'#E9DDC3',4)+R(-48,-28,96,14,C.mav,3)+R(-18,-24,36,6,'#222',2,0)+'<g transform="rotate(-6)">'+R(-13,-58,28,34,'#fff',1)+ln('M-6,-48H8M-6,-40H8',3,'#8aa')+'</g>'+D('M-13,8L-3,18L16,-4','none',7,'#2E8B3D'),
kamyon:R(-54,-16,68,40,'#E9EEF2',2)+[-46,-24,-2].map(x=>R(x,-32,20,16,'#C98F52',1,2.5)+[0].map(()=>D(`M${x+5},-32v-10h10v10Z`,C.kir,2)+R(x+4,-46,12,5,'#D9A93C',1,1.5)).join('')).join('')+D('M16,-18H36L52,0V24H16Z',C.mav)+D('M24,-11H34L44,1H24Z','#DFF1FB',2.5)+O(-34,27,12,'#333')+O(-34,27,4,'#ddd',0)+O(34,27,12,'#333')+O(34,27,4,'#ddd',0),
salca:R(-30,-28,60,72,C.kir,9)+R(-34,-44,68,18,'#D9A93C',4)+R(-24,-10,48,36,'#fff',2,2.5)+G(0,9,.32,N.domates),
raflar:R(-52,-48,104,96,'#F3E3C6',3)+R(-52,-4,104,8,C.kah,0,2.5)+R(-52,40,104,8,C.kah,0,2.5)+[-40,-14,12].map((x,i)=>R(x,-32,18,28,[C.kir,C.mav,C.yes][i],3,2.5)+R(x-1,-38,20,8,'#D9A93C',1,2)).join('')+[-38,-8,22].map((x,i)=>i%2?R(x-6,10,26,30,C.tur,1,2.5):O(x,30,10,C.kir,2.5)+O(x+16,30,10,C.sar,2.5)).join(''),
boyaf:'<g transform="rotate(38)">'+R(-6,-56,12,64,C.tur,4)+R(-9,6,18,14,'#C9D0D6',2)+D('M-10,20H10Q14,38 0,54Q-14,38 -10,20Z',C.mav)+'</g>',
baski:R(-54,-20,70,52,'#6E7F93',5)+R(-46,-34,54,16,'#C9D0D6',4)+O(-32,-26,7,'#444',2.5)+O(-8,-26,7,'#444',2.5)+O(-40,8,6,C.kir,2)+O(-24,8,6,C.yes,2)+D('M4,2H36V10H4Z','#fff',2.5)+[0,1,2,3,4].map(i=>R(18,36-i*7,38,7,'#fff',0,2)).join('')+ln('M24,5H34',2,'#8aa')+ln('M-46,32V44M8,32V44',6),
pamuk:ln('M0,52Q-6,10 2,-4M-2,26Q-20,20 -26,4M0,20Q18,16 24,0',5,C.kes)+[[0,-24,1],[-28,-6,.7],[27,-10,.75]].map(([x,y,k])=>G(x,y,k,D('M-18,14L0,26L18,14L24,-2L0,8L-24,-2Z','#8A5A2B',2.5)+[[-12,-2],[12,-2],[0,-14],[0,4]].map(a=>O(a[0],a[1],13,'#fff',2.8)).join(''))).join(''),
dikis:R(-54,30,108,12,C.kah,3)+D('M-44,30V18H34V-10H-28V4H-34V10H-46V4H-50V-24Q-50,-34 -40,-34H40Q54,-34 54,-20V30Z',C.mav)+O(54,-14,11,'#C9D0D6')+ln('M-41,10V26',3.5)+R(18,-46,12,12,C.kir,2,2.5)+ln('M24,-40Q-10,-54 -41,-34',2,C.kir)+D('M-52,24H-10V30H-52Z',C.sar,2.5),
kumas:D('M-40,-26H34V22H-40Z',pat('cizgi',C.mor,'#fff',16))+E(34,-2,12,24,'#E9DDF2')+E(34,-2,5,10,C.kah,2.5)+D('M-40,22H34Q46,22 46,34V46H-34Q-40,46 -40,36Z',pat('cizgi',C.mor,'#fff',16)),
tisort:ln('M0,-34V-42Q0,-52 9,-50Q12,-44 6,-42',3.5,'#666')+ln('M-20,-24L0,-35L20,-24',4,C.kah)+D('M-18,-26L-48,-10L-38,12L-26,6V46H26V6L38,12L48,-10L18,-26Q0,-10 -18,-26Z',C.yes)+yildiz(0,16,12,'#fff',2.5),
canak:N.corba,
mont:D('M-18,-44H18L44,-26L52,30H34L30,-2V46H-30V-2L-34,30H-52L-44,-26Z',C.mav)+ln('M0,-40V46',3)+D('M-18,-44Q0,-30 18,-44L14,-52H-14Z','#2F5F9E',2.5)+ln('M-24,18H-10M10,18H24',4),
bot:D('M-20,-44H16V8Q46,10 48,34H-20Z',C.kes)+R(-24,34,76,10,'#333',3)+R(-24,-48,44,12,'#FBF3DF',4)+ln('M2,-22H16M2,-10H16M4,2H20',3.5,'#FBF3DF'),
atki:D('M-26,-14H-4L-10,42H-34Z',pat('yatay',C.kir,'#fff',16))+D('M2,-14H26L36,42H12Z',pat('yatay',C.kir,'#fff',16))+D('M-40,-24Q0,-58 40,-24Q34,2 0,4Q-34,2 -40,-24Z',C.kir)+D('M-22,-22Q0,-38 22,-22Q0,-12 -22,-22Z','#8E1F1B',2.5)+ln('M-32,44v8M-22,44v8M-12,44v8M14,44v8M24,44v8M34,44v8',3,C.kir),
buket:D('M-20,2H20L6,48H-6Z','#CFE3F5')+g.cic5(-20,-14,9,C.kir)+g.cic5(20,-14,9,C.mor)+g.cic5(0,-28,10,C.tur)+ln('M-10,24H10',6,C.kir),
otobus:R(-54,-32,108,56,C.tur,8)+[-46,-24,-2,20].map(a=>R(a,-24,18,20,'#DFF1FB',2,2.5)).join('')+ln('M-54,6H54',3)+O(-30,26,12,'#333')+O(-30,26,4,'#ddd',0)+O(30,26,12,'#333')+O(30,26,4,'#ddd',0),
ekmek:D('M-46,30V-4C-62,-14 -52,-40 -28,-38H28C52,-40 62,-14 46,-4V30Z','#E3A75C')+D('M-38,24V-8C-48,-16 -40,-30 -26,-30H26C40,-30 48,-16 38,-8V24Z','#FBE9C0',2.5),
kasik:E(0,-26,11,16,'#D3D8DD')+ln('M0,-10V36',7,'#8d949b'),
alev:D('M0,-46C10,-24 34,-14 30,16C28,38 12,46 0,46C-14,46 -30,36 -30,14C-30,0 -20,-6 -18,-20C-10,-14 -8,-10 -6,-4C2,-14 4,-30 0,-46Z',C.tur)+D('M2,2C8,12 16,16 14,28C12,40 4,42 0,42C-8,42 -14,34 -12,24C-10,16 0,14 2,2Z',C.sar,2.5),
duman:D('M-30,20C-52,18 -48,-12 -28,-10C-26,-34 6,-38 12,-18C34,-26 48,2 30,14C24,24 -20,26 -30,20Z','#9AA2A8'),
mikrofon:R(-13,-46,26,48,'#8d97a3',13)+ln('M-13,-30H13M-13,-20H13',2.5)+D('M-24,-14V0Q-24,20 0,20Q24,20 24,0V-14M0,20V42M-16,42H16','none',5),
kukla:O(0,-20,20,C.ten)+D('M-20,-24Q0,-58 20,-24Z',C.kir)+O(0,-44,6,C.sar,2)+O(-7,-18,2.6,'#222',0)+O(7,-18,2.6,'#222',0)+D('M-8,-9Q0,-2 8,-9','none',2.5)+D('M-14,0H14L32,16L24,26L16,20L20,46H-20L-16,20L-24,26L-32,16Z',C.mor),
resim:R(-46,-36,92,72,C.kah,2)+R(-36,-26,72,52,C.su,0,2.5)+D('M-36,26V12L-14,-6L4,12L16,2L36,18V26Z',C.yes,2.5)+O(20,-14,7,C.sar,2),
siir:R(-34,-44,68,88,'#FFFDF4',4)+ln('M-22,-28H14M-22,-16H20M-22,-4H8M-22,14H16M-22,26H10',3.5,'#6E7F93')
};
const kamyonP=(c='#111')=>D('M-50,-26H12V18H-50Z',c,1,c)+D('M16,-14H34L48,4V18H16Z',c,1,c)+D('M23,-8H32L40,4H23Z','#fff',0)+O(-32,22,11,c,0,'stroke="#fff" stroke-width="3"')+O(32,22,11,c,0,'stroke="#fff" stroke-width="3"');
module.exports={...g,basla,gen,sar,blok,tik,bas,bl,graf,tab,it,im,igne,mantar,kagit,cz,ok,govde,X,kamyonP};
