const O1=require('./ortak.js'),OG=require('./og.js');const{K,C,st,pat,R,O,E,D,G,T,yuz,gen,sar,blok,yil,tablo}=O1;
const ln=(d,w=4,c=K)=>D(d,'none',w,c),MR='#1d2b53';
const F={...OG.F,deniz:{stil:'kisa',sac:C.kes,giysi:'#3FA3A0',kapuson:1}};
const yaz={ece:'Ece',can:'Can',mert:'Mert',kerem:'Kerem',ayse:'Ayşe',zeynep:'Zeynep',yusuf:'Yusuf',elif:'Elif',efe:'Efe',defne:'Defne',deniz:'Deniz'};
// yüz + ad (merkez x, yüz merkezi y)
const kis=(k,x,y,r=70,o={})=>yuz(x,y,r,{...(F[k]||{}),...o})+(yaz[k]&&!o.adsiz?T(x,y+r+38,yaz[k],30):'');
// konuşma balonu; yon: sol/sag/alt/ust, t: uç konumu
function bal(x,y,w,h,yon='sol',t,f='#fff'){const r=26,X=x+w,Y=y+h;t=t??(yon=='sol'||yon=='sag'?y+h/2:x+w/2);
 let d=`M${x+r},${y}`;if(yon=='ust')d+=`H${t-16}L${t-4},${y-34}L${t+18},${y}`;d+=`H${X-r}Q${X},${y} ${X},${y+r}`;if(yon=='sag')d+=`V${t-16}L${X+36},${t+4}L${X},${t+18}`;d+=`V${Y-r}Q${X},${Y} ${X-r},${Y}`;if(yon=='alt')d+=`H${t+18}L${t-4},${Y+34}L${t-16},${Y}`;d+=`H${x+r}Q${x},${Y} ${x},${Y-r}`;if(yon=='sol')d+=`V${t+18}L${x-36},${t+4}L${x},${t-16}`;return D(d+`V${y+r}Q${x},${y} ${x+r},${y}Z`,f,3.5)}
const satirY=(t,s,w)=>sar(t,s,w,700).length*s*1.32;
// başlık (isteğe bağlı simge solda)
function bas(ad,o={}){const W=o.W||900,s=o.s||38,sw=o.ic?100:0,l=sar(ad,s,W-60-sw),h=Math.max(l.length*(s*1.24),o.ic?88:0),mw=Math.max(...l.map(q=>gen(q,s)));const cx=W/2+(o.ic?48:0);let S=l.map((q,i)=>T(cx,16+h/2+(i-(l.length-1)/2)*s*1.24+s*.36,q,s)).join('');if(o.ic)S+=G(cx-mw/2-62,16+h/2,o.is||.8,o.ic);return [h+34,S]}
// kişi + balon satırları. L: [[kim, metin, 'sol'|'sag', zemin]]
function konus(ad,L,o={}){let [y,S]=ad?bas(ad,o):[20,''];const s=o.s||32,r=o.r||68;for(const[k,t,yn='sol',f='#fff',ek]of L){const h=Math.max(satirY(t,s,600)+44,120),H=Math.max(h,2*r+50),cy=y+H/2,sol=yn=='sol',fx=sol?100:800;
  S+=(ek||kis(k,fx,cy-22,r))+bal(sol?212:28,cy-h/2,660,h,yn,cy-14,f)+blok(sol?542:358,cy,t,s,600,'middle',700);y+=H+20}return [900,Math.ceil(y+4),S]}
// sütun grafik
function graf(o){const n=o.k.length,mx=o.mx,b=o.b||40,x0=140,x1=880;let [ty,S]=bas(o.ad,{ic:o.ic,is:o.is,s:o.as||36});const yT=ty+(o.deg?34:14),y0=yT+mx*b,Y=v=>y0-v*b,a=(x1-x0)/n,e=o.et||1,w=o.bw||104;
 for(let v=0;v<=mx;v++)S+=D(`M${x0},${Y(v)}H${x1}`,'none',v%e?1:1.8,'#BCC3C9')+(v%e?'':T(x0-14,Y(v)+10,v,27,'end','#222',400));
 let ml=1;o.k.forEach((k,i)=>{const X=x0+a*(i+.5),l=sar(k,28,a-14);ml=Math.max(ml,l.length);S+=R(X-w/2,Y(o.v[i]),w,o.v[i]*b,o.f[i],0,3)+(o.deg?T(X,Y(o.v[i])-10,o.v[i],32):'')+l.map((q,j)=>T(X,y0+38+j*35,q,28)).join('')});
 S+=D(`M${x0},${yT-10}V${y0}H${x1}`,'none',4)+`<text transform="translate(46,${(yT+y0)/2}) rotate(-90)" font-size="29" text-anchor="middle" font-weight="700" fill="#222">${o.ek}</text>`;return [900,y0+ml*35+24,S]}
// simgeli tablo: üstte başlık+simge
function tab(o){let y=16,S='';if(o.ad){const b=bas(o.ad,o);y=b[0];S=b[1]}else if(o.ic){S=G(450,16+(o.ih||110)/2,o.is||1,o.ic);y=16+(o.ih||110)+14}
 const t=tablo({...o,ad:null,y});return [900,t[1],S+t[2]]}
const kad=(k)=>(cx,cy,x,y)=>yuz(x+62,cy,42,F[k])+T(x+122,cy+12,yaz[k],34,'start');
const I={
radyo:ln('M34,-34L62,-74',5,'#666')+O(62,-76,5,C.kir,2)+R(-74,-36,148,82,C.kir,12,3.5)+O(-34,5,27,'#FBF3DF')+O(-34,5,17,pat('nokta','#fff','#555',9),2)+R(8,-22,52,22,'#FBF3DF',3,2.5)+ln('M16,-10H52',2)+ln('M36,-18V-4',3,C.kir)+O(20,22,9,C.sar,2.5)+O(48,22,9,C.sar,2.5),
tv:ln('M-22,-58L0,-38L24,-60',5,'#666')+R(-76,-40,152,94,'#5A6470',10,3.5)+R(-64,-29,100,72,'#BFE3F7',5)+O(56,-14,8,C.sar,2.5)+O(56,10,8,C.kir,2.5)+ln('M48,28H64M48,36H64',3)+ln('M-40,54L-48,66M40,54L48,66',6)+D('M-64,28Q-30,6 0,24T36,20V38Q36,43 31,43H-59Q-64,43 -64,38Z',C.yes,2)+O(12,-12,9,C.sar,2),
hop:D('M-60,-20H-34L22,-54V54L-34,20H-60Z',C.tur,4)+E(22,0,14,54,'#F9D9A8',4)+E(22,0,6,20,'#6b4320',2.5)+R(-48,20,18,40,'#555',4)+R(-68,-14,12,28,'#555',3)+ln('M52,-26Q68,0 52,26M70,-40Q94,0 70,40',5,'#444'),
kulaklik:OG.N.kulak,palet:OG.N.palet,kitap:OG.N.kitap,liste:OG.N.liste,
kulakI:D('M-8,44C-22,40 -12,20 -22,6C-40,-22 -20,-50 6,-48C34,-46 40,-16 24,4C14,16 14,24 10,34C6,44 0,46 -8,44Z',C.ten,3.5)+ln('M-10,-6C-14,-30 16,-36 18,-14C18,0 2,-2 4,12',4)+ln('M-44,-22Q-54,-4 -44,14M-58,-32Q-74,-4 -58,24',4,C.mav),
penguen:D('M-24,48L-34,54H-6ZM24,48L34,54H6Z',C.tur)+D('M0,-52C26,-52 26,-26 30,-6C36,30 24,50 0,50C-24,50 -36,30 -30,-6C-26,-26 -26,-52 0,-52Z','#3C4654')+D('M0,-22C22,-22 24,44 0,44C-24,44 -22,-22 0,-22Z','#fff',2)+D('M-29,-10L-44,22L-28,14ZM29,-10L44,22L28,14Z','#3C4654')+O(-9,-34,5,'#fff',0)+O(9,-34,5,'#fff',0)+O(-8,-34,2.5,'#111',0)+O(8,-34,2.5,'#111',0)+D('M-8,-28H8L0,-18Z',C.tur,2),
dis:D('M-30,-34C-14,-46 -6,-32 0,-32C6,-32 14,-46 30,-34C46,-18 32,8 26,40C22,52 12,46 8,14Q0,4 -8,14C-12,46 -22,52 -26,40C-32,8 -46,-18 -30,-34Z','#fff',4)+ln('M-24,-22Q-30,-10 -26,2',4,'#9FD0EE'),
sure:R(-7,-58,14,14,'#777',3)+O(0,0,44,C.mav,4)+O(0,0,33,'#fff')+ln('M0,0V-22M0,0L16,10',5)+O(0,0,4,'#222',0),
takvim:R(-44,-36,88,80,'#fff',7)+D('M-44,-14V-29Q-44,-36 -37,-36H37Q44,-36 44,-29V-14Z',C.kir)+ln('M-22,-46V-28M22,-46V-28',6,'#555')+[-26,0,26].map(a=>R(a-7,-4,14,14,C.su,2,2)+R(a-7,20,14,14,C.su,2,2)).join(''),
ucurt:D('M0,-54L36,-10L0,46L-36,-10Z',C.sar,3.5)+D('M0,-54L36,-10H0ZM0,46L-36,-10H0Z',C.kir)+ln('M0,46Q22,58 6,72T20,92',3.5)+D('M10,58l14,-6v12ZM10,58l-12,-8v14Z',C.mav,2),
kovan:D('M-34,40C-48,30 -48,14 -40,8C-46,-6 -38,-18 -30,-20C-28,-40 -12,-50 0,-50C12,-50 28,-40 30,-20C38,-18 46,-6 40,8C48,14 48,30 34,40Z','#E8B04A')+ln('M-30,-20Q0,-10 30,-20M-40,8Q0,20 40,8',3)+D('M-10,40V30Q-10,20 0,20Q10,20 10,30V40Z','#5a3a20')+R(-46,40,92,9,C.kah,2),
bal:O1.N.bal(),
soba:R(-34,-14,68,48,'#5A6470',4)+R(-40,-22,80,10,'#444',3)+R(-20,-4,40,24,'#F9D9A8',3,2.5)+D('M-12,20Q-14,8 -4,0Q0,8 4,2Q14,10 12,20Z',C.tur,2)+ln('M-28,34V48M28,34V48',6)+D('M12,-22V-56H26V-22Z','#777')+E(-22,-28,9,7,'#7A3E1D',2)+E(-4,-28,9,7,'#7A3E1D',2),
balik:D('M-44,0C-20,-30 18,-28 34,0C18,28 -20,30 -44,0Z',C.mav)+D('M28,0L54,-20V20Z',C.mav)+O(-26,-5,4,'#222',0)+ln('M-12,-14Q-4,0 -12,14M4,-10q6,10 0,20',3)+ln('M-54,38q9,-9 18,0t18,0t18,0t18,0t18,0t18,0',3.5,'#3E7FB5'),
kizak:D('M-44,-8H36V4H-44Z',C.kir)+ln('M-30,4V26M22,4V26',5)+ln('M-46,28H36Q54,28 52,8',6,C.kah)+[[-30,-34],[0,-46],[32,-32]].map(([x,y])=>G(x,y,1,ln('M0,-9V9M-8,-5L8,5M-8,5L8,-5',3,'#5E9FD0'))).join('')+ln('M36,-4Q58,-10 60,-30',3),
findik:D('M-26,-6C-30,30 -8,42 0,46C8,42 30,30 26,-6Z','#C98B45')+D('M-32,0C-40,-20 -18,-28 -12,-24C-6,-40 6,-40 12,-24C18,-28 40,-20 32,0L20,-6L10,6L0,-6L-10,6L-20,-6Z',C.yes)+ln('M0,-34V-50',5,C.kes),
mikro:R(-8,8,16,50,'#555',5)+O(0,-16,26,pat('nokta','#D3D8DD','#555',10),3.5)+R(-16,6,32,10,C.kir,3),
tren:OG.G(0,0,1,OG.P.tren('#2F6BA3')),
kus:OG.N.kus,
kart:R(-44,-30,70,48,'#fff',4)+R(-30,-14,74,52,C.sar,4)+ln('M-18,2H32M-18,14H32M-18,26H12',3.5,'#777'),
yildizI:O1.yildiz(0,2,44),
balon2:D('M-50,-40H20V6H-20L-34,22V6H-50Z','#fff',3.5)+D('M-6,-10H52V32H40V48L22,32H-6Z',C.sar,3.5),
kaplum:O1.N.kaplum(),
soru:s=>T(0,s*.36,'?',s,'middle',C.mor)};
module.exports={...O1,OG,ln,F,yaz,kis,bal,bas,konus,graf,tab,kad,I,satirY};
