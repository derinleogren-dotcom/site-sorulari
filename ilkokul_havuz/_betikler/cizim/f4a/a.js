const h=require('./h.js');const{A,N,N2,K,C,st,pat,R,O,E,D,G,T,ln,yuz,gen,blok,tablo,sutun,ok,etk,poly,F,fos,DK,dk,iz,dis,kure,golge,gunes,uc,catlak,nok,cakil}=h;
const i=(ic,t,k=.8)=>({i:ic,k,t,yan:1});
const kabuk=k=>G(0,0,k,fos.ammonit()),yap=k=>G(0,0,k,fos.yaprakF),bal=k=>G(0,0,k,fos.balikI);
const dagI=D('M-50,34L-14,-34L6,2L18,-16L50,34Z','#A9B0B6')+D('M-14,-34L-26,-12L-14,-16L-6,-8L-3,-15Z','#fff',2.5);
const ovaI=D('M-50,34V4Q-20,-8 0,2T50,0V34Z','#A9D08C')+ln('M-34,30L-20,6M-8,32L-4,6M20,32L12,6',2.5,'#6b8f4e')+G(30,-20,.4,A.gunes());
const ormI=G(-26,36,.62,f0('#5C9A4F'))+G(26,36,.62,f0('#6BAF5B'))+G(0,42,.74,f0('#4D8A40'));
function f0(c){return h.agac(0,0,1,c)}
const heykel=R(-24,28,48,18,'#B9BEC4')+D('M-20,28Q-22,6 -8,4L-7,-4Q-18,-10 -16,-26Q-12,-44 4,-42Q18,-40 17,-26L21,-18L15,-15Q15,-4 8,-3L9,4Q22,8 20,28Z','#E4E1DA');
const tug=D('M-44,-8L-18,-24H46L22,-8Z','#D98368')+D('M22,-8L46,-24V8L22,26Z','#A54F36')+R(-44,-8,66,34,'#C96A4B',0);
// katmanlar
const TEPE=(cx,ad,kat,W=400)=>{const id='tp'+ad,H=150,y0=100;const kon=`M${cx-W/2},${y0+3*H}L${cx-W/2+58},${y0+14}Q${cx-W/2+66},${y0} ${cx-W/2+90},${y0}H${cx+W/2-90}Q${cx+W/2-66},${y0} ${cx+W/2-58},${y0+14}L${cx+W/2},${y0+3*H}Z`;
 let s=`<clipPath id="${id}"><path d="${kon}"/></clipPath><g clip-path="url(#${id})">`;kat.forEach(([f1,ic],j)=>s+=R(cx-W/2-5,y0+j*H,W+10,H,f1,0,3.5));s+='</g>'+D(kon,'none',4.5);kat.forEach(([_,ic],j)=>s+=G(cx,y0+j*H+H/2,1,ic));
 s+=ln(`M${cx-W/2+92},${y0-2}`+[...Array(12)].map((_,q)=>`l0,0M${cx-W/2+94+q*20},${y0-2}l-4,-13M${cx-W/2+94+q*20},${y0-2}l5,-12`).join(''),3.5,'#4D8A40');return s+T(cx,58,ad,44)};
const KS=['#F0D684',pat('nokta','#C3C9CE','#8d969e',26),pat('yatay','#C99A6B','#A5764A',30),pat('cizgi','#E9BDB0','#D39A8A',30)];
const siseC=(k=1,f1='#7CC49A')=>G(0,0,k,D('M-8,-50H8V-28Q20,-18 20,-4V46H-20V-4Q-20,-18 -8,-28Z',f1)+R(-10,-54,20,9,f1,3)+ln('M-11,2V32',4,'#fff'));
h.calis('',()=>({
'F.4.1.1.1':{
O04:tablo({tem:'kagit',zf:'#EFE6D6',ad:'Kazı Kayıtları',bas:['Yer','Toprağın kalınlığı','Toprağın altındaki tabaka'],w:[290,250,280],s:32,rh:100,hf:'#D9E7C6',sat:[[i(ormI,'Orman'),'3 metre','Kayaç'],[i(ovaI,'Ova'),'8 metre','Kayaç'],[i(dagI,'Dağ yamacı'),'1 metre','Kayaç']]}),
T04:tablo({tem:'klip',ad:'Tünel Kazısı',ik:D('M-52,40V6Q-52,-44 0,-44Q52,-44 52,6V40Z','#A9B0B6')+D('M-32,40V8Q-32,-24 0,-24Q32,-24 32,8V40Z','#33383d')+ln('M-10,40L-4,6M10,40L4,6M-8,30H8M-6,18H6',3,'#ddd'),bas:['Kazılan madde','Bölümün uzunluğu'],w:[400,320],s:33,rh:102,hf:'#FBE6A8',sat:[[i(DK.toprak,'Toprak',.9),'5 m'],[i(DK.cakilli,'Çakıllı toprak',.9),'15 m'],[i(DK.kaya,'Kayaç',.9),'800 m']]}),
T09:(()=>{const y0=50,m=72,x=230,w=190;let s='';const id='snd';s+=`<clipPath id="${id}"><path d="M${x},${y0}A${w/2},22 0 0 1 ${x+w},${y0}V${y0+10*m}A${w/2},22 0 0 1 ${x},${y0+10*m}Z"/></clipPath><g clip-path="url(#${id})">`;
 const eg=(a,f1,ic)=>D(`M${x},${y0+a*m}A${w/2},22 0 0 0 ${x+w},${y0+a*m}V${y0+11*m}H${x}Z`,f1,3)+ic;
 s+=R(x,0,w,900,'#9C6B3F',0,0)+nok(x+6,y0+10,w-12,m-6,26,(a,b,q)=>O(a,b,2+q*2,'#5d3b20',0))+eg(1,'#E2C08A',nok(x+16,y0+m+36,w-32,2*m-34,34,(a,b,q)=>cakil(a,b,q)))+eg(3,'#B4BAC0',catlak(x,y0+3*m+24,w,7*m-20,2.6,5));
 s+='</g>'+E(x+w/2,y0,w/2,22,'#B98553',3.5)+ln(`M${x},${y0}V${y0+10*m}A${w/2},22 0 0 0 ${x+w},${y0+10*m}V${y0}`,4);
 // cetvel; çizgi düzeyi silindir kenarıyla aynı
 s+=R(110,y0-14,84,10*m+28,'#FFF6D6',4,3);for(let q=0;q<=10;q++)s+=ln(`M170,${y0+q*m}H194`,3.5)+T(158,y0+q*m+10,q,28,'end')+(q?ln(`M196,${y0+q*m}H${x-3}`,1.6,'#8d969e'):'');s+=T(60,y0+10,'m',32);
 [['Toprak',DK.toprak],['Çakıl',dk(nok(-42,-32,84,64,16,cakil),'#E2C08A')],['Kayaç',DK.kaya]].forEach(([a,d],q)=>s+=G(570,250+q*130,1.1,d)+T(640,262+q*130,a,36,'start'));s+=T(660,170,'Renk anahtarı',34)+R(490,110,350,480,'none',12,3);return[900,830,s]})(),
T17:sutun({ad:'Yer Kabuğunun Ortalama Kalınlığı',ek:'Kalınlık (km)',k:['Karalarda','Okyanusların altında'],v:[35,7],mx:35,adim:7,H:490,bw:170,s:30,f:[pat('cizgi','#D9A86C','#A8733F',18),pat('yatay','#6FB0E0','#2F6BA3',16)]}),
T26:(()=>{const u=14,x0=30,x1=690,y0=130,yb=y0+35*u,k=y0+12*u;let s=R(x0,0,x1-x0,y0,'#DDF0FA',0,0)+R(x0,y0,x1-x0,35*u,'#B4BAC0',0,0)+catlak(x0,y0+16,140,12*u+20,1.5,17)+catlak(390,y0+16,x1-390,12*u+20,1.5,23)+catlak(x0,y0+13.5*u,x1-x0,21.5*u-8,1.4,17)+D(`M${x0},${yb}H${x1}V${yb+64}q-55,18 -110,0t-110,0t-110,0t-110,0t-110,0t-110,0Z`,C.tur,0)+ln(`M${x0},${yb}H${x1}`,5)+ln(`M${x0},0V${yb+64}M${x1},0V${yb+64}`,3)+R(x0,y0-6,x1-x0,14,'#7DB765',0,3);
 const c=200;s+=R(c-7,y0-6,14,12*u+6,'#fff',0,3)+D(`M${c-7},${k}L${c},${k+10}L${c+7},${k}Z`,'#555',2.5);
 s+=ln(`M${c-34},${y0-8}L${c-9},${y0-108}H${c+9}L${c+34},${y0-8}M${c-28},${y0-32}L${c+22},${y0-56}M${c+28},${y0-32}L${c-22},${y0-56}M${c-22},${y0-56}L${c+15},${y0-82}M${c+22},${y0-56}L${c-15},${y0-82}M${c-28},${y0-32}H${c+28}`,4.5,'#B8322D')+R(c-15,y0-118,30,12,C.sar,2,3)+R(c+44,y0-40,60,34,'#4F8FCB',2,3)+R(c+54,y0-32,16,14,'#fff',0,2);
 s+=R(c+44,y0+12*u/2-22,140,52,'#fff',8,2.5);
 s+=h.olcu(c+34,y0+2,c+34,k+8,'12 km',{yan:20,s:32,e:12})+h.olcu(x1+50,y0,x1+50,yb,'35 km',{yan:22,s:36,e:20});return[900,yb+80,s]})(),
T29:sutun({ad:'Kayaca Kadar Olan Toprağın Kalınlığı',ek:'Kalınlık (metre)',k:['Dereköy','Çamlı','Ovacık','Pınarlı'],v:[4,2,5,1],mx:6,adim:1,H:440,bw:110,f:pat('nokta','#B98553','#6b4320',18)}),
},
'F.4.1.1.2':{
O04:sutun({ad:'Toplanan Atıklar',ek:'Kütle (kilogram)',k:['Kâğıt','Cam','Metal','Kumaş'],v:[11,8,5,3],mx:12,adim:1,H:540,bw:110,s:32,f:['#F0D9A8',pat('nokta','#7CC49A','#fff',18),pat('cizgi','#B9BEC4','#6f7a85',16),pat('yatay',C.mor,'#fff',16)]}),
T16:(()=>{const cx=450,cy=400;const P=[[450,150],[735,400],[450,655],[165,400]],fz=['#E3F2E6','#E3F0FA','#FDEBD3','#F0E6F6'];let s='';
 const yay=(a,b)=>{const r=262,q=Math.PI/180,z=t=>[cx+r*Math.cos(t*q),cy+r*Math.sin(t*q)];const[x1,y1]=z(a),[x2,y2]=z(b);return ln(`M${x1},${y1}A${r},${r} 0 0 1 ${x2},${y2}`,9,'#2F7A5A')+uc(x2+4*Math.cos((b+90)*q),y2+4*Math.sin((b+90)*q),b+86,22,'#2F7A5A')};
 s+=yay(-52,-36)+yay(38,52)+yay(128,142)+yay(-142,-128);P.forEach(([x,y],j)=>s+=O(x,y,136,fz[j],4));
 // 1 kumbara: içi görünen yuvarlak cam kumbarası
 s+=D('M390,232V150Q390,74 450,74Q510,74 510,150V232Z','#5FAE7E',4)+E(450,112,24,17,'#22332a',4)+ln('M398,150H502',3)+`<g transform="translate(466,92) rotate(-150)">${siseC(.62,'#CDEBDA')}</g>`+R(402,164,96,58,'#EAF6EF',6,3)+[424,450,476].map((x,j)=>G(x,194,.48,siseC(1,['#7CC49A','#F3F8FA','#B7793F'][j]))).join('')+G(348,222,.0,'')+G(536,206,.66,siseC());
 // 2 kırıklar
 s+=[[-70,40,0,1.1],[-34,44,50,1.2],[6,42,20,1.2],[46,44,80,1.1],[78,42,10,.9],[-48,14,30,1.1],[-12,12,70,1.2],[28,12,10,1.2],[58,18,45,.9],[-26,-14,15,1.1],[10,-18,60,1.1],[-4,-40,30,1]].map(([a,b,r,k],j)=>`<g transform="translate(${735+a},${400+b}) rotate(${r}) scale(${k})">${D(['M-20,12L-6,-18L20,2L8,16Z','M-18,-10L14,-16L20,10L-8,16Z','M-16,14L0,-20L18,12Z'][j%3],['#7CC49A','#EAF6FA','#C08A52','#A9DDBE'][j%4],2.5)}</g>`).join('');
 // 3 fırın
 s+='<g transform="translate(45,72) scale(.9)">'+D('M372,722V606Q372,556 450,556Q528,556 528,606V722Z',pat('tugla','#C96A4B','#F0DCCB',22),4)+D('M402,722V646Q402,602 450,602Q498,602 498,646V722Z','#3a2a26',4)+D('M450,716C414,716 412,684 428,662C430,676 438,678 438,668C436,650 448,636 456,628C454,648 468,652 472,670C476,666 476,660 475,656C490,682 486,716 450,716Z',C.tur,3)+D('M450,716C432,716 434,696 444,684C446,694 452,692 452,680C464,692 470,716 450,716Z',C.sar,2)+R(470,516,34,46,'#9A5238',0,3.5)+R(362,722,176,16,'#8d969e',3,3.5)+'</g>';
 // 4 yeni şişeler
 s+=[-62,0,62].map((a,j)=>G(165+a,j==1?400:408,1.3,siseC(1,'#8FD3AC'))).join('')+ln('M102,340m-12,-12l-12,-12M165,318v-14M228,340m12,-12l12,-12',4,'#E0A416');
 return[900,806,s]})(),
T30:tablo({tem:'defter',bas:['Ürün','Ham madde'],w:[430,300],s:34,rh:104,hf:'#CFE3F5',sat:[[i(N.pencere,'Pencere camı',.75),'kum'],[i(tug,'Tuğla'),'kil'],[i(heykel,'Heykel'),'kömür'],[i(A.civi(),'Çivi'),'demir']]}),
T39:tablo({bas:['Malzeme','Kolay çizilir mi?','Sıcaktan zarar görür mü?','Su çeker mi?'].map(q=>q.replace('?','')),w:[260,200,240,180],s:31,rh:100,hf:'#F6D0C8',sat:[[i(DK.granit,'Granit',.88),'hayır','hayır','hayır'],[i(DK.tahta,'Tahta',.88),'evet','evet','evet'],[i(DK.plastik,'Plastik',.88),'evet','evet','hayır'],[i(DK.tugla,'Tuğla',.88),'evet','hayır','evet']]}),
T40:tablo({tem:'kagit',zf:'#E6EDF5',bas:['Bölge','Okula uzaklık','İçme suyu kaynağı','Bitki örtüsü'],w:[190,210,230,210],s:31,rh:88,hf:'#CDE6CF',sat:[['1. bölge','200 metre','yok','seyrek ot'],['2. bölge','9 km','var','seyrek ot'],['3. bölge','8 km','yok','seyrek ot'],['4. bölge','10 km','yok','orman']]}),
T45:tablo({tem:'pano',ad:'Cam Atölyesi',ik:siseC(),bas:['Gün','Kullanılan kum','Üretilen şişe'],w:[220,290,270],s:34,rh:90,hf:'#BFE3DD',sat:[['1. gün','2 çuval','10'],['2. gün','4 çuval','20'],['3. gün','6 çuval','30']]}),
T46:tablo({tem:'tahta',bas:['Yatak','Derinlik','Maden miktarı'],w:[250,250,290],s:34,rh:88,hf:'#FBE6A8',sat:[['1. yatak','40 metre','200 kamyon'],['2. yatak','80 metre','500 kamyon'],['3. yatak','150 metre','900 kamyon'],['4. yatak','90 metre','350 kamyon']]}),
},
'F.4.1.1.3':{
O03:(()=>{const H=176,y0=80,f1=['#8E6240',pat('nokta','#F0D684','#CDAA4C',28),'#D98F62',pat('cizgi','#C3C9CE','#A3ABB2',34),pat('yatay','#9DB6A2','#7E9A84',34)];let s=R(0,0,860,y0+4,'#DDF0FA',0,0)+G(780,32,.46,A.gunes());f1.forEach((q,j)=>s+=R(0,y0+j*H,860,H,q,0,4));
 s+=nok(10,y0+18,840,H-30,60,(x,y,q)=>O(x,y,2+q*2,'#5d3b20',0),5)+R(0,y0-6,860,16,'#7DB765',0,3.5)+[...Array(43)].map((_,q)=>ln(`M${10+q*20},${y0-6}l-4,-14M${10+q*20},${y0-6}l5,-12`,3,'#4D8A40')).join('');
 const p=j=>y0+H*j+H/2;s+=G(430,p(0)+4,1.4,N.sikke)+`<g transform="translate(300,${p(1)}) rotate(24) scale(1.35)">${dis}</g>`+G(560,p(2)+2,.78,fos.yaprakF)+G(330,p(3),1.25,fos.balikI)+G(540,p(4)+4,.84,fos.ammonit());return[860,y0+5*H,s+R(2,2,856,y0+5*H-4,'none',0,4)]})(),
O05:tablo({tem:'klip',bas:['Katman','Fosil','Sayısı'],w:[275,370,150],s:32,rh:112,hf:'#E3D7C6',sat:[['Üst katman',i(yap(.42),'kara ağacı yaprağı',1),'2'],['Orta katman',i(A.kabuk(),'deniz kabuğu'),'5'],['Alt katman',i(A.kabuk(),'deniz kabuğu'),'8']]}),
O12:(()=>[920,580,R(0,548,920,32,'#A8D08C',0,3.5)+TEPE(230,'A',[[KS[0],yap(.62)],[KS[1],kabuk(.7)],[KS[2],bal(1)]])+TEPE(690,'B',[[KS[1],kabuk(.7)],[KS[2],bal(1)],[KS[3],G(0,0,1.18,iz())]])])(),
T17:tablo({tem:'pano',bas:['Fosil','Yüzeyden derinliği'],w:[360,380],s:34,rh:106,hf:'#CFE3F5',sat:[[i(kabuk(.5),'Kabuk',1),'9 metre'],[i(iz(),'Ayak izi',.8),'12 metre'],[i(dis,'Diş',.75),'2 metre'],[i(yap(.42),'Yaprak',1),'5 metre']]}),
T22:tablo({bas:['Yer','Bulunan fosiller'],w:[290,520],s:34,rh:100,hf:'#CDE6CF',sat:['çam yaprağı','kara hayvanı ayak izi','deniz kabuğu ve mercan','ağaç gövdesi'].map((q,j)=>[i(D(['M-50,34Q-30,-34 0,-32Q30,-30 50,34Z','M-50,34L-22,-28L-2,-4L14,-30L50,34Z','M-50,34Q-40,-6 -16,-8Q-4,-36 18,-30Q42,-20 50,34Z','M-50,34L-30,-20H26L50,34Z'][j],['#A9C98C','#C9B08A','#B4BAC0','#D9A77C'][j]),`${j+1}. tepe`),q])}),
T31:tablo({tem:'kagit',zf:'#E3F0F5',bas:['Canlı','Sert parçası','Ölünce ne oldu'],w:[330,180,350],s:31,rh:110,hf:'#FBE6A8',sat:[[i(D('M-36,0C-38,-54 38,-54 36,0Q24,10 12,0Q0,10 -12,0Q-24,10 -36,0Z','#D9BCE8')+ln('M-24,6q-10,18 2,40M-8,6q8,20 -2,44M8,6q-8,18 2,42M24,6q10,18 -2,38',4,'#9A78BE'),'Denizanası'),'yok','hemen kumla örtüldü'],[i(D('M-46,10C-40,-34 20,-46 46,-20Q50,4 24,22Q-10,40 -46,10Z','#4A5B78')+ln('M-44,10Q-10,14 44,-20M-42,6Q-16,-16 40,-26M-40,2Q-20,-26 26,-32',2.5,'#9fb0cc'),'Midye'),'kabuk','hemen kumla örtüldü'],[i(A.balik('#EE9A5F'),'Balık',.75),'kılçık','kıyıda açıkta kaldı'],[i(ln('M-44,20Q-30,-24 -10,6T22,8T44,-16',17)+ln('M-44,20Q-30,-24 -10,6T22,8T44,-16',11,'#D98A7E')+ln('M-12,-6l-6,10M14,6l2,12',2.5),'Solucan'),'yok','toprağın üstünde kaldı']]}),
},
}));
