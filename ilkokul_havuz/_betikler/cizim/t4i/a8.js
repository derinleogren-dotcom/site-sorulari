const n=require('./z.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,gen,sar,blok,M,N,N2,A,S,B,YZ,rot,ok,X,pin,Z,df,kart,zen,nok,tablo,sut,etk}=n;
const dalga=(x,y,w,c=C.mav,k=5)=>{let d=`M${x},${y}`;for(let i=0;i<w;i+=40)d+='q20,-20 40,0';return ln(d,k,c)};
const dalgaD=(x,y,w,h,f)=>{let d=`M${x},${y}`;const m=Math.round(w/60);for(let i=0;i<m;i++)d+=`q${w/m/2},-30 ${w/m},0`;return D(d+`V${y+h}H${x}Z`,f,3)};
n.cal('T.4.4.8',()=>({
O01:(()=>{let Q=R(20,20,760,560,'#FFF8DC',10,4)+D('M22,120V30Q22,22 30,22H770Q778,22 778,30V120Z',C.kir,3)+T(400,86,'HAFTANIN SALE ÜRÜNLERİ',42,'middle','#fff');
 for(let i=0;i<10;i++)Q+=D(`M${20+i*76},120h76v14a38,28 0 0 1 -76,0Z`,i%2?'#fff':C.kir,3);
 Q+=T(70,268,'Fresh sebzeler',44,'start')+T(70,358,'Big paket makarna',44,'start')+R(60,420,480,96,C.sar,48,4)+T(300,484,'Yarın son gün!',44);
 return[800,600,Q+G(636,260,1.5,N2.domates())+G(700,370,1.4,N2.biber())+G(610,400,1.15,N2.domates())]})(),
O06:(()=>{let Q=D('M20,40H880V190A40,40 0 0 0 880,270V420H20V270A40,40 0 0 0 20,190Z',C.sar,4)+`<path d="M640,48V412" ${st(4)} stroke-dasharray="12 12"/>`+R(56,70,548,320,'none',8,2.5);
 Q+=T(330,150,'ÇOCUK THEATRE',50)+[['Giriş:','free'],['Seat:','14'],['Saat:','15.00']].map(([a,b],i)=>T(110,226+i*64,a,40,'start')+T(260,226+i*64,b,40,'start','#222',400)).join('');return[900,460,Q+G(760,235,1.5,Z.maske)]})(),
T03:(()=>{let Q=R(20,20,660,840,'#E9D9C4',0,4)+D('M20,20H680V120H20Z',pat('dik','#fff',C.yes,60),4)+D('M20,120H680V136H20Z',C.yes,3)+R(130,170,440,680,'#8A5A2B',4,4)+R(168,208,364,604,'#DFF1FB',2,4)+ln('M200,720L330,560M230,790L420,560',6,'#fff')+ln('M20,850H680',6);
 Q+=ln('M350,222L250,300M350,222L450,300',4,'#777')+O(350,220,8,'#777')+R(210,296,280,120,'#fff',12,5)+T(350,376,'OPEN',62,'middle','#B0322C');
 Q+=R(478,470,24,150,'#B9BEC4',10,4)+R(272,500,180,84,C.mav,8,4)+T(362,558,'PUSH',44,'middle','#fff');return[700,880,Q]})(),
T11:(()=>{let Q=R(8,8,984,644,'#EAF2F7',10,4)+D('M10,480H990V650H10Z','#B9BEC4',3)+R(560,150,420,332,'#D3C3A0',0,4)+R(560,120,420,40,'#8D949B',0,4)+R(620,230,300,252,'#3C4654',0,4);
 Q+=ln('M770,640V590M770,560V510',7,'#fff');
 Q+=R(556,340,54,170,C.sar,6,4)+O(583,376,14,'#fff')+rot(0,[...Array(7)].map((_,i)=>D(`M${i*52},-13H${(i+1)*52}V13H${i*52}Z`,i%2?'#fff':C.kir,0)).join('')+R(0,-13,364,26,'none',4,3.5),600,400)+R(956,390,18,112,'#777',3,3.5);
 Q+=R(196,360,18,190,'#777',2,3.5)+R(306,360,18,190,'#777',2,3.5)+R(50,120,420,250,'#0B57A4',16,5)+R(62,132,396,226,'none',10,0,'stroke="#fff" stroke-width="5"')+T(260,220,'OTOPARK',60,'middle','#fff')+R(130,250,260,86,'#fff',8,3)+T(260,314,'FULL',58,'middle','#C6281F');
 return[1000,660,Q+n.agac(500,482,1.1)]})(),
T17:(()=>{const a=[['fresh portakal suyu','taze portakal suyu'],['homemade kek','ev yapımı kek'],['hot çikolata','soğuk çikolata'],['çocuk menu','çocuk menüsü']];let Q=R(20,20,900,500,'#FFFDF6',10,4)+R(20,20,900,84,'#F9D9C0',10,4)+T(290,75,'Eski yazı',38)+T(700,75,'Yeni yazı',38);
 a.forEach(([p,q],i)=>{const y=104+i*104;if(i)Q+=ln(`M20,${y}H920`,3);Q+=O(62,y+52,25,C.sar)+T(62,y+63,(i+1)+'.',28)+T(104,y+64,p,34,'start','#222',400)+ok(478,y+52,528,y+52,6)+T(560,y+64,q,34,'start','#222',400)});return[940,540,Q+ln('M500,20V104',3)]})(),
T19:(()=>{let Q=R(8,8,984,484,C.cim,12,4)+R(110,150,780,280,'#D9805A',0,4)+ln('M110,243H890M110,336H890',5,'#fff')+ln('M150,150V430',8,'#fff');for(let i=0;i<10;i++)for(let j=0;j<2;j++)Q+=R(834+j*18,150+i*28,18,28,(i+j)%2?'#222':'#fff',0,1);
 Q+=[196,290,383].map((y,i)=>T(190,y+14,i+1,38,'middle','#fff')).join('');
 Q+=ln('M100,200V40',9,'#777')+D('M104,44H320L296,84L320,124H104Z',C.yes,4)+T(198,99,'START',42,'middle','#fff');
 let c='';for(let i=0;i<12;i++)for(let j=0;j<2;j++)for(const y of[34,110])c+=R(650+i*20,y+j*10,20,10,(i+j)%2?'#222':'#fff',0,0);
 Q+=ln('M894,200V34',9,'#777')+R(650,34,240,96,'#fff',0,4)+c+R(650,34,240,96,'none',0,4)+T(770,96,'FINISH',40);return[1000,500,Q]})(),
T20:(()=>{const q=sut({ad:'',ek:'Soran ziyaretçi',k:['Yabancı kelimeli levhalar','Türkçe levhalar'],v:[18,5],mx:20,adim:2,H:480,bw:170,deger:1,f:[pat('cizgi',C.tur,'#fff',18),C.mav]});return[900,q[1]+56,T(450,56,'Görevliye “... nerede?” diye soranlar',36)+T(450,104,'(her gün 100 ziyaretçi)',32,'middle','#222',400)+G(0,56,1,q[2])]})(),
T22:(()=>{let Q=R(20,20,920,560,'#FFFCF2',6,4)+ln('M560,60V470',3);['Hi dedeciğim!','Her gün beach’e','gidiyoruz.','Love, Mert'].forEach((t,i)=>Q+=T(i==3?262:60,130+i*86,t,44,'start','#1d2b53',400));
 Q+=D('M750,50h150v170h-150Z','#fff',3)+`<rect x="750" y="50" width="150" height="170" fill="none" stroke="#fff" stroke-width="9" stroke-dasharray="1 13" stroke-linecap="round"/>`+R(766,66,118,138,'#CFE3F5',0,2.5)+G(825,138,.62,N2.yelken())+ln('M600,300H900M600,360H900M600,420H900',3,'#999');
 Q+=ln('M580,96q20,-14 40,0t40,0t40,0M580,122q20,-14 40,0t40,0t40,0M580,148q20,-14 40,0t40,0t40,0',3,'#777');
 return[960,600,Q+dalga(50,530,440)+dalga(70,554,400,'#9FD0EE')]})(),
T23:(()=>{const a=[['open','açık'],['closed','kapalı'],['online','çevrim içi'],['offline','']];let Q=R(110,20,750,440,'#fff',0,4)+R(110,20,750,84,'#E3D6F0',0,4)+T(290,75,'Yabancı kelime',36)+T(665,75,'Türkçesi',36);
 a.forEach(([p,q],i)=>{const y=104+i*89;Q+=R(110,y,360,89,i<2?'#F6F1FB':'#EAF4FB',0,3)+R(470,y,390,89,'#fff',0,3)+T(290,y+57,p,38)+(q?T(665,y+57,q,38,'middle','#222',400):nok(570,y+58,190))});
 const br=(y,c)=>ln(`M94,${y+12}Q66,${y+12} 66,${y+40}V${y+66}Q66,${y+88} 44,${y+88}Q66,${y+88} 66,${y+110}V${y+138}Q66,${y+166} 94,${y+166}`,6,c);return[880,480,Q+R(110,20,750,440,'none',0,5)+br(104,C.mor)+br(282,C.mav)]})(),
T27:(()=>{let Q=R(8,8,884,584,'#F3E6D2',0,4)+D('M10,470H890V590H10Z','#C9BFB0',3)+R(270,60,360,412,'#7A4B2A',4,4)+R(296,86,308,386,'#4F8F7A',0,4)+[[320,112],[460,112],[320,290],[460,290]].map(([x,y])=>R(x,y,120,154,'#5FA38C',4,3)).join('')+O(578,290,12,C.sar)+R(250,466,400,22,'#AEB4BA',0,3.5);
 Q+=D('M210,500H690L740,576H160Z',C.kah,4)+D('M228,508H672L712,568H188Z','none',2.5,'#5a3a20')+T(450,556,'WELCOME',50,'middle','#fff');
 return[900,600,Q+G(780,520,1.5,n.cic1(C.kir))+R(80,140,130,150,C.su,0,4)+ln('M145,140V290M80,215H210',4)]})(),
T29:(()=>{let Q=R(8,8,884,544,'#EDF5FB',10,4)+D('M30,340H870L890,440H10Z','#D9A25F',4)+D('M10,440H890V548H10Z',pat('dik','#fff',C.kir,44),4);
 const b=(x,y,c1,c2)=>{let q='';for(let i=0;i<18;i++){const a=i*20/57.3;q+=`<g transform="translate(${x+74*Math.cos(a)},${y+36*Math.sin(a)}) rotate(${Math.atan2(36*Math.cos(a),-74*Math.sin(a))*57.3+25})">${E(0,0,17,9,i%2?c1:c2,2.5)}</g>`}return q+ln(`M${x+70},${y+14}q26,8 30,24M${x+70},${y+10}q34,0 42,14`,4,c1)};
 Q+=b(130,392,C.kir,C.sar)+b(350,396,C.mav,'#fff')+b(560,392,C.yes,C.tur);
 Q+=D('M640,330L730,220L840,330Z','#fff',4).replace(/M640.*?Z/,'M150,300H750L790,330H110Z')+D('M150,300L190,80H710L750,300Z','#FFF3B8',4)+T(450,176,'Handmade bileklik',46)+T(450,248,'– 20 lira',46);return[900,560,Q]})(),
T30:(()=>{let Q=R(40,20,440,800,'#3C4654',48,5)+R(60,76,400,664,'#CFE3F5',4,3)+D('M62,738V560Q160,500 260,560T458,540V738Z','#A9CBE8',0)+R(212,42,76,12,'#8d97a3',6,0)+O(260,780,17,'#8d97a3',0);
 Q+=R(80,270,360,250,'#fff',22,4)+T(260,366,'Update ready!',38)+R(104,424,146,66,C.mav,20,3.5)+T(177,468,'Şimdi',34,'middle','#fff')+R(270,424,146,66,'#E3E6E9',20,3.5)+T(343,468,'Sonra',34);return[520,840,Q]})(),
T33:(()=>{let Q=R(20,20,860,560,C.kah,6,5)+R(48,150,804,190,'#F3E1C2',0,3.5)+R(48,370,804,186,'#F3E1C2',0,3.5)+R(120,40,660,86,'#FFF8DC',8,4)+T(450,99,'BEST SELLER KİTAPLAR',44);
 const f=[C.kir,C.mav,pat('yatay',C.sar,'#fff',18),C.yes,C.mor,pat('cizgi',C.tur,'#fff',18),'#2F6B6B',C.sar,pat('nokta',C.mav,'#fff',16),'#C98B5E'];
 const r=(x,yb,l,o)=>l.forEach((w,i)=>{const h=118+((i*37+o*23)%5)*11;Q+=R(x,yb-h,w,h,f[(i+o)%10],3,3)+ln(`M${x+4},${yb-h+18}H${x+w-4}M${x+4},${yb-18}H${x+w-4}`,3);x+=w+1});
 r(64,338,[44,56,38,62,48,40,58,46,52],0);r(470+130,338,[50,40,56,46],3);r(64,554,[52,40,60,46],5);r(330,554,[44,58,40,50,62,42,48,56,44],8);
 Q+=G(560,300,1,'')+rot(18,R(-20,-130,40,130,C.kir,3,3),548,336);return[900,600,Q]})(),
T34:(()=>{let Q=R(20,20,960,600,'#3C4654',18,5)+R(46,46,908,520,'#F7FAFC',2,4)+D('M420,620H580L610,690H390Z','#8D949B',4)+R(320,688,360,22,'#AEB4BA',8,4)+O(500,594,8,'#8d97a3',0);
 Q+=R(46,46,908,96,C.mav,0,3.5);const d=[['Home',150],['Haberler',200],['Etkinlikler',230],['İletişim',200]];let x=68;d.forEach(([t,w],i)=>{if(!i)Q+=R(x-9,57,w+18,74,C.sar,14,3);Q+=R(x,66,w,56,'#fff',8,3)+T(x+w/2,105,t,32);x+=w+26});
 Q+=n.okul(290,440,1.35)+n.agac(490,442,1.1)+ln('M80,442H530',4)+[190,230,270,310,350,390,430].map((y,i)=>ln(`M570,${y+10}H${i%3==2?800:910}`,9,'#C9D3DB')).join('')+R(80,480,840,56,'#E3ECF4',6,2.5);return[1000,720,Q]})(),
T36:(()=>{let Q=R(20,20,700,860,'#4F8FCB',8,5)+R(40,40,660,820,'none',4,0,'stroke="#fff" stroke-width="4"');
 [['NO PLASTIC,',60],['DENİZLER',60],['CLEAN',60],['KALSIN!',60]].forEach(([t,s],i)=>Q+=T(370,170+i*96,t,s+12,'middle','#fff'));
 Q+=dalgaD(20,600,700,280,'#2F6BA3')+dalgaD(20,690,700,190,'#1F4F85')+G(200,690,1.1,A.balik(C.tur))+G(440,800,1.3,A.balik(C.sar))+G(590,680,.8,A.balik('#F4B7CC'))+[[280,640,8],[300,618,6],[540,770,8],[556,742,6]].map(a=>O(...a,'none',0,'stroke="#fff" stroke-width="3"')).join('')+R(20,20,700,860,'none',8,5);return[740,900,Q]})(),
T38:(()=>{let Q='';[['1.','Otobüs |full|’dü, binemedik.','#EAF4FB',M.otobus?.()],['2.','Sınavdan |full| aldım, çok sevindim!','#FDF3D6',0]].forEach(([a,t,f],i)=>{const y=20+i*170;Q+=R(20,y,860,146,f,16,4)+O(76,y+73,32,'#fff',3.5)+T(76,y+87,a,38);let x=130;const p=t.split('|'),s=38;
  Q+=`<text x="130" y="${y+88}" font-size="${s}" fill="#222" font-weight="400" xml:space="preserve">${p[0]}<tspan fill="#D0241C" font-weight="700">${p[1]}</tspan>${p[2]}</text>`});return[900,360,Q]})(),
T43:(()=>{let Q=R(20,20,720,820,'#FFFDF4',12,5)+D('M22,300V32Q22,22 32,22H728Q738,22 738,32V300Z','#CFE3F5',0)+ln('M20,300H740',4)+R(22,270,716,30,'#A9CF8B',0,0);
 Q+=G(380,284,2,R(-60,-100,120,100,'#F7E3B0')+R(-68,-110,136,12,C.kir)+[-88,-62].flatMap(y=>[-48,-22,4,30].map(x=>R(x,y,18,16,C.su,0,2))).join('')+R(-14,-34,28,34,C.kah,0,2.5)+D('M-24,-34H24L30,-24H-30Z',C.kir,2.5)+[-48,30].map(x=>R(x,-34,18,18,C.su,0,2)).join(''))+T(380,0,'',1)+n.agac(150,290,1.4)+n.agac(630,290,1.5);
 ['Denize yakın odalar','Free kahvaltı','Geniş bahçe','Oyun parkı'].forEach((t,i)=>Q+=O(110,394+i*112,12,C.tur)+T(150,409+i*112,t,46,'start'));return[760,860,Q]})(),
}));
