const{Q,A,X,K,TEN,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta,ver}=require('./o.js');const{go}=X;const L={};
const yaprak=(x,y,a,k,c)=>rot(a,S('M0,-16C12,-8 12,8 0,16C-12,8 -12,-8 0,-16Z',c,-2,-1,1.8)+ln('M0,-12V22',1.6,koy(c,.65)),x,y,k);
const masaBas=(p,ms)=>p.arka+p.govde+p.bas+ms+p.kol;
// O05
L['ENG.3.3_O05_y']=()=>X.pan(440,[
 (w,h)=>{const p=parcalar({x:140,y:420,s:.92,durus:'otur',stil:'at',sac:'#7B4B2C',gozluk:1,giysi:'#9A78BE',yuz:'normal',goz:'asagi',ly:.6,don:.1,sag:{kalem:[150,304],kalemRenk:'#D94B45'},sol:{hedef:[106,306],el:'normal',aci:-60},altR:'#4A5F86'});
  return A.oda({w,h,zy:300,duzen:2,renk:'yesil',yok:['raf','pencere','resim']})+A.pencere(160,50,90,110,{dis:'yaz'})+A.resim(26,56,90,76,O(14,-10,9,'#FBD24A',1.8)+D('M-50,20Q-10,-14 50,18V50H-50Z','#8CC56C',1.8))+A.sanOn(140,420,.95)+masaBas(p,A.masa(143,284,262,54,86,'#DDB074')+X.defter(130,310,1)+X.kitaplar(224,312))},
 (w,h)=>{const o1={x:94,y:432,s:.78,yas:'cocuk',stil:'dik',giysi:'#4F8FCB',kol:'kisa',yuz:'guler',don:.3,ly:.5},o2={x:200,y:436,s:.7,yas:'yetiskin',stil:'kisa',biyik:1,giysi:'#F1E3C2',yaka:'gomlek',yuz:'mutlu',don:-.4,ly:.4};
  const tb=(x,y)=>ES(x,y,27,25,'#fff',-3,-3)+O(x,y,16,'#EAF1F5',1.8);
  const p1=parcalar({...o1,sol:{hedef:[68,300],el:'kavra',aci:-20},sag:{hedef:[116,296],el:'normal',aci:30}}),p2=parcalar({...o2,sol:{hedef:[176,262],el:'kavra',aci:-30},sag:{hedef:[220,258],el:'normal',aci:60,nesneUst:S('M-20,-8C-8,-18 10,-14 18,-4L24,26L8,20L-4,30L-18,22Z','#F5C842',-3,-2,2.2)+ln('M-14,8L20,12M-6,-10L-2,24',1.6,'#C0504A')}});
  const f='#EFD9A7';
  return X.kr(A.mutfak({w:620,h,zy:330,yok:['buzdolabi','ocak','musluk','pencere'],renk:'mavi'}),0)+A.pencere(176,24,84,96,{dis:'yaz'})+p2.arka+p2.govde+p2.bas+p1.arka+p1.govde+p1.bas+tb(196,254)+p2.kol
  +RS(-6,318,w+12,h-300,f,0)+ln('M96,336V440M196,336V440')+O(84,380,4)+O(108,380,4)+O(208,380,4)+RS(-10,304,w+20,18,'#9BA3AB',2)+E(92,310,70,10,'#C9CDD1')+E(92,310,58,6,'#8CCBEE',1.6)+tb(92,290)+[[52,306,9],[64,310,7],[122,308,9],[134,310,6],[108,312,7],[80,312,7],[42,310,5]].map(([a,b,r])=>O(a,b,r,'#fff',1.5)).join('')+p1.kol
  +ln('M22,306V262Q22,246 40,246Q54,246 54,262',11)+ln('M22,306V262Q22,246 40,246Q54,246 54,262',6,'#C9CDD1')+ln('M54,268V300',4,'#8CCBEE')+[0,1,2].map(i=>ES(238+i*13,288,8,17,'#fff',-2,-2,2)).join('')+R(226,300,46,8,'#D94B45',2,2)},
 (w,h)=>{const g={x:86,y:412,s:.84,govde:'yan',yon:1,stil:'orgu',sac:'#46342A',giysi:'#F5C842',alt:'elbise',yuz:'guler',bakis:[205,190],ly:.2},b={x:214,y:408,s:.7,durus:'otur',otur:92,stil:'kivir',giysi:'#6BAF5B',altR:'#5B6670',yuz:'aglayan',don:-.35,ly:.3};
  const cic=ln('M0,16V-26',3.4,'#4F8A45')+D('M0,2q-14,0 -15,-12q13,0 15,12Z','#6DB35A',1.6)+[0,60,120,180,240,300].map(a=>O(11*Math.cos(a/57.3),-34+11*Math.sin(a/57.3),8,'#E8607A',1.6)).join('')+O(0,-34,6,'#FBD24A',1.6);
  return X.kr(A.park({w:600,h,zy:240,duzen:1,yok:['cicek']}),0)+A.bank(236,408,.72)+kisi({...b,sag:{yer:[-4,96]},sol:{yer:[4,96]}})+kisi({...g,yakin:{hedef:[158,248],el:'tut',aci:-110,nesne:cic},uzak:{yer:[8,118]}})}],['1','2','3']);
// O10
L['ENG.3.3_O10_y']=()=>{let q=X.kr(A.sokak({w:900,h:640,zy:330,duzen:2,t:1,gok:'#BCC9D3',yol:86}));
 q+=A.bulut(150,60,1.1,'#A9B4BE')+A.bulut(460,46,1.3,'#9AA6B1')+A.bulut(760,66,1.1,'#A9B4BE')+X.damlaYag(900,560,90,4);
 q+=X.birikinti(300,528,60)+X.birikinti(690,516,74)+X.birikinti(520,606,90,14)+X.birikinti(120,600,60,12);
 // durak direği
 q+=go(450,470,34,6)+RS(443,96,14,374,'#7A828A',2,-4,0)+RS(406,60,88,88,'#3F7FB8',8)+G(450,104,.92,RS(-28,-22,56,40,'#fff',6)+R(-22,-16,18,14,'#BFE5F7',1,1.8)+R(2,-16,20,14,'#BFE5F7',1,1.8)+O(-14,20,6,'#444',1.8)+O(14,20,6,'#444',1.8))+RS(424,170,52,64,'#fff',2)+ln('M432,184h36M432,196h36M432,208h36M432,220h24',2,'#9AA3AA');
 const a={x:270,y:530,s:.94,stil:'kisa',sac:'#B5793F',giysi:'#D94B45',palto:'#D94B45',yuz:'normal',don:.55,altR:'#4A5F86',ayakTip:'bot',ayakkabi:'#6B4A2E'};
 q+=kisi({...a,sag:{hedef:[326,290],el:'tut',aci:180,nesne:X.semsiye('#4F8FCB',196,136,-46)}});
 q+=kisi({x:620,y:532,s:.92,stil:'kut',sac:'#2F2723',palto:'#5FA552',giysi:'#5FA552',yuz:'uzgun',don:-.4,altR:'#5B6670',ayakkabi:'#7B4B2C',ayakTip:'bot',sol:{hedef:[588,398],el:'tut'},sag:{hedef:[654,398],el:'tut'},onunde:RS(574,404,94,76,'#EE8F3F',12)+RS(588,438,66,34,koy('#EE8F3F',1.1),5)+ln('M600,404q0,-16 20,-16t20,16',5)});
 q+=[[570,206],[664,196],[684,280],[556,300],[690,360]].map(([x,y])=>D(`M${x},${y}q-7,11 0,15q8,-3 0,-15Z`,'#8CCBEE',1.6)).join('');
 return[900,640,q]};
// O13
L['ENG.3.3_O13_y']=()=>{const H=700;let q=R(0,0,900,620,'#C9DDEC',0,0)+A.apart(200,336,500,3,7,{f:'#E9C99A',kj:3,kh:88})+R(196,60,508,16,'#fff',6,2.2)+G(90,350,1.25,'')+A.cam(90,356,1.5,'#5E927E')+A.cam(820,356,1.5,'#5E927E');
 q+=[90,820].map(x=>[0,1,2].map(i=>D(`M${x-24+i*4},${254-i*57}L${x},${212-i*57}L${x+24-i*4},${254-i*57}q-12,10 -24,0t-24,0Z`,'#fff',1.6)).join('')).join('');
 q+=D('M-5,340Q200,320 450,338T905,330V640H-5Z','#fff')+ln('M60,420q60,-14 120,0M560,400q60,-14 120,0M300,590q70,-14 140,0M700,600q50,-12 100,0M40,560q40,-10 80,0',2.4,'#C3D3DF');
 q+=X.kar(900,610,90);const y=596;q+=kisi({x:170,y,s:1,stil:'uzun',sac:'#7B4B2C',bere2:'#D94B45',pon:'#fff',palto:'#4F9A55',giysi:'#4F9A55',yuz:'mutlu',altR:'#5B6670',ayakTip:'bot',ayakkabi:'#6B4A2E',eldiven:'#D94B45'});
 q+=kisi({x:450,y,s:1,stil:'kisa',giysi:'#F5C842',kol:'kisa',alt:'sort',altR:'#4F8FCB',ayakTip:'terlik',ayakkabi:'#8E5A34',yuz:'zor',goz:'acik',kollar:'kavusuk',don:0})+ln('M372,330q-10,14 0,28t0,28M528,330q10,14 0,28t0,28M362,470q-8,12 0,24M538,470q8,12 0,24',3,'#6F93AE');
 q+=kisi({x:730,y,s:1,stil:'at',sac:'#2F2723',palto:'#8A5FAE',giysi:'#8A5FAE',atki:'#EE8F3F',yuz:'guler',altR:'#46506B',ayakTip:'bot',ayakkabi:'#33393e',sol:{yer:[-22,96]}});
 q+=X.et(636,[170,450,730],['1','2','3'],H);return[900,H,q]};
// O15
L['ENG.3.3_O15_y']=()=>{let q=A.park({h:620,zy:300,duzen:3,yok:['yol']})+A.agacBuyuk(230,470,1.18)+A.bank(450,560,1.42);
 q+=kisi({x:350,y:568,s:1.04,yas:'yasli',durus:'otur',otur:92,stil:'kisa',sac:'#F2F3F4',kas:'#C9CDD1',biyik:1,gozluk:1,giysi:'#EBDDBE',yaka:'gomlek',yelek:'#8E5A34',altR:'#5B6670',ayakkabi:'#4b3a2c',yuz:'guler',don:.1})
 +kisi({x:556,y:566,s:1.08,durus:'otur',otur:88,stil:'kisa',sac:'#241d1a',giysi:'#4F8FCB',kol:'kisa',altR:'#8E6A45',ayakkabi:'#D94B45',yuz:'guler',don:-.35});return[900,620,q]};
// T07
L['ENG.3.3_T07_y']=()=>{let q=R(0,0,900,620,'#D5E2EA',0,0)+A.bulut(150,86,1.4,'#E9EDF0')+A.bulut(470,60,1.6,'#DDE3E8')+A.bulut(770,110,1.3,'#EDF0F2')+D('M-5,440C120,400 200,360 330,356C520,350 700,400 905,470V625H-5Z','#9BBF6A')+D('M-5,540C200,470 500,470 905,590V625H-5Z','#86AE58',2)+A.cim(900,470,620,30,'#9BBF6A',3);
 const ot=[];for(let i=0;i<16;i++)ot.push(`M${30+i*56},${520+((i*37)%70)}q10,-16 30,-16M${36+i*56},${520+((i*37)%70)}q14,-10 32,-6`);q+=ln(ot.join(''),2.6,'#5F8A3C');
 // eğik ağaç
 q+=S('M150,470C150,400 176,330 230,280L246,290C206,340 182,400 184,470Z','#8E6A4C',-5,0)+limb([[196,340],[250,316]],7,'#8E6A4C')+S('M176,268C150,240 176,200 214,196C230,160 284,150 312,170C350,160 392,184 388,206C420,210 440,232 418,244C440,262 400,284 372,276C350,300 300,300 280,288C250,306 196,300 176,268Z','#E88B3A',-8,-6)+ln('M220,236q22,-14 44,-6M290,206q26,-12 48,0M300,258q26,-12 50,0M360,226q20,-8 36,0',2.6,'#B9621F');
 const cs=['#E88B3A','#D9622F','#F0B040'];[[470,110,60],[520,190,100],[600,130,40],[690,200,80],[780,150,110],[840,240,60],[660,60,20],[430,330,70],[560,66,95],[880,330,40],[770,300,70],[330,420,50]].forEach(([x,y,a],i)=>q+=yaprak(x,y,a,.95,cs[i%3]));
 q+=ln('M430,140h70q22,0 18,-16M620,250h110q24,0 18,-18M60,180h80q20,0 16,-14M720,90h90',3.4,'#fff');
 // rüzgarda saç ve ceket: ek parçalar sağa uçar
 const uc=(x,y,s,c)=>G(x,y,s,S('M20,-200C60,-196 84,-178 128,-190C118,-172 122,-156 104,-140C82,-140 60,-124 26,-126Z',c,-4,-4));
 const sk=(x,y,s,c,p)=>G(x,y,s,S(p,c,-3,-4));
 q+=uc(490,560,.98,'#4F9A55')+uc(664,560,.98,'#3F7FB8');
 q+=sk(490,560,.98,'#7B4B2C','M-10,-428C40,-442 90,-428 142,-440C128,-426 112,-420 100,-418C122,-414 138,-404 152,-392C130,-392 112,-392 98,-396C112,-384 122,-370 126,-356C104,-364 86,-372 74,-374C80,-362 82,-350 80,-338C60,-344 44,-356 36,-366Z')+kisi({x:490,y:560,s:.98,stil:'topuz',sac:'#7B4B2C',giysi:'#F1E3C2',palto:'#4F9A55',altR:'#4A5F86',yuz:'guler',don:.3,ly:-.1,eg:-3,ayakTip:'bot',ayakkabi:'#7B4B2C',sol:{yer:[-24,110]},sag:{yer:[26,108]}})
 +sk(664,560,.98,'#2F2723','M-20,-424C10,-446 50,-440 92,-446C80,-434 72,-430 64,-428C80,-426 92,-418 102,-406C84,-408 74,-408 66,-410C76,-400 80,-388 82,-376C64,-382 50,-394 40,-402Z')+kisi({x:664,y:560,s:.98,stil:'kisa',sac:'#2F2723',giysi:'#fff',palto:'#3F7FB8',altR:'#8E6A45',yuz:'mutlu',don:.3,eg:-3,sag:{yer:[30,106]}});return[900,620,q]};
// T09
L['ENG.3.3_T09_y']=()=>{let q=R(0,0,900,640,'#CDEBFA',0,0)+RS(380,-20,540,440,'#F0C98C',0,-20,0)+[430,560].map(x=>A.pencere(x,40,80,110,{dis:'yaz'})).join('')+RS(660,120,180,300,'#8E5A34',2)+ln('M750,124V420',3)+R(678,144,54,150,'#BFE5F7',2)+R(768,144,54,150,'#BFE5F7',2)+O(740,320,5,'#F5C842')+O(760,320,5,'#F5C842')+RS(640,92,220,26,'#C9553F',2)+A.agac(110,420,1.4)+A.agac(280,416,1.05,'#7FBF63')+R(-5,412,390,8,'#B9B2A5',0,2)+R(-5,418,910,230,'#D6D0C6',0,2.4)+ln('M0,480H900M0,560H900M120,420L40,640M260,420L220,640M420,420L430,640',1.6,'#BDB6AA');
 // 3 basamak (sağa yükselir, yandan)
 q+=[[470,56],[560,112],[650,168]].map(([x,h])=>RS(x,592-h,905-x,h,'#C9C5BC',0,0,-6)+R(x-6,592-h-2,911-x,12,'#E3DFD6',2,2.2)).join('');
 const pos=(c,k=1)=>ln('M-16,14Q0,-14 16,14',4.4)+ln('M-16,14Q0,-14 16,14',2,'#fff')+S('M-30,12H30L36,88H-36Z',c,-5,-3)+ln('M-14,12V2M14,12V2',2)+D('M-24,12C-26,-2 -10,-6 -6,4C0,-10 14,-8 14,4C22,-4 30,2 26,12Z','#6DB35A',2);
 const k={ad:'k',x:622,y:480,s:.84,durus:'yuru',yon:1,stil:'kisa',sac:'#241d1a',giysi:'#4F8FCB',canta:'#D94B45',altR:'#5B6670',yuz:'mutlu',don:-.1};
 k.ayak=[[-46,-66/ .84*.0],[46,-66]];
 q+=kisi({x:210,y:592,s:.86,yas:'yasli',stil:'topuz',sac:'#E8EAEC',kas:'#C9CDD1',giysi:'#9A78BE',hirka:'#F5E9D6',alt:'etek',altR:'#5A5470',yuz:'guler',bakis:[600,250],sag:{hedef:[288,392],el:'tut',nesne:ln('M0,4L6,200',9)+ln('M0,4L6,200',5,'#9A6A3C')+ln('M-16,2Q0,-8 8,4',10)+ln('M-16,2Q0,-8 8,4',6,'#9A6A3C')},sol:{yer:[-12,150]}});
 q+=kisi({...k,ayak:[[56,-66],[-26,0]],uzak:{hedef:[672,340],el:'tut',nesne:pos('#6BAF5B')},yakin:{hedef:[560,344],el:'tut',nesne:pos('#EE8F3F')}});
 return[900,640,q]};
// T21
L['ENG.3.3_T21_y']=()=>{let q=X.salon(900,640,400);const y=598;q+=kisi({x:170,y,s:1.14,stil:'uzun',sac:'#1f1a18',giysi:'#D94B45',altR:'#D94B45',yuz:'mutlu',serit2:1});
 q=q.replace('','');
 const uz=G(170,y,1.14,S('M-52,-330C-64,-280 -66,-220 -58,-176Q-46,-170 -34,-178C-36,-230 -34,-280 -40,-330ZM52,-330C64,-280 66,-220 58,-176Q46,-170 34,-178C36,-230 34,-280 40,-330Z','#1f1a18',-2,0,2.4));q+=uz;
 q+=kisi({x:450,y,s:.82,stil:'kut',sac:'#1f1a18',giysi:'#F5C842',altR:'#F5C842',yuz:'guler'})+kisi({x:730,y,s:1.14,stil:'kut',sac:'#1f1a18',giysi:'#5FA552',altR:'#5FA552',yuz:'mutlu',sag:{yer:[22,98]}});
 return[900,704,q+X.et(640,[170,450,730],['1','2','3'],704)]};
// T24
L['ENG.3.3_T24_y']=()=>X.pan(420,[
 (w,h)=>{let q=A.oda({w,h,zy:270,duzen:1,renk:'krem',yok:['saksi','resim','pencere']})+A.pencere(176,34,80,96,{dis:'yaz',perde:'#5AA6A6'})+A.kanepe(144,320,250,'#9A78BE');
  q+=Q.kisi({x:142,y:276,s:.57,durus:'yat',yon:-1,stil:'kisa',giysi:'#D94B45',altR:'#5B6670',yuz:'nefes',goz:'kapa',ayakTip:'corap',ayakkabi:'#fff',golge:false});
  const cr=(x,y,a,c)=>rot(a,S('M-10,-18H8V6Q24,10 22,20H-4Q-12,16 -10,2Z',c,-2,-2,2)+R(-11,-20,20,7,'#fff',1,1.6),x,y);
  q+=cr(60,350,-20,'#6BAF5B')+cr(232,392,40,'#F5C842')+go(120,390,30,5)+G(116,374,.62,D('M-44,10V-6L-24,-8L-14,-28H18L28,-8L44,-4V10Z','#4F8FCB')+O(-24,12,11,'#444')+O(24,12,11,'#444'))+go(190,362,16,4)+O(190,346,16,'#EE8F3F')+ln('M174,346q16,-8 32,0M190,330q-8,16 0,32',2)+[[40,398,'#F5C842'],[64,404,'#D94B45'],[260,352,'#4F8FCB']].map(([x,y,c])=>rot(x,RS(-10,-10,20,20,c,1),x,y)).join('');return q},
 (w,h)=>{const mt={x:78,y:404,s:.66,yas:'yetiskin',govde:'yan',yon:1,stil:'topuz',sac:'#7B4B2C',giysi:'#5AA6A6',altR:'#46506B',yuz:'guler',bakis:[214,200]},g={x:226,y:404,s:.72,govde:'yan',yon:-1,stil:'kuyruk',sac:'#7B4B2C',giysi:'#F29BB2',alt:'elbise',yuz:'guler',bakis:[80,120]};
  const tb=E(0,-6,28,7,'#fff')+E(0,-7,18,4,'#EAF1F5',1.5);
  let q=A.oda({w,h,zy:270,duzen:3,renk:'mavi',yok:['kapi','pencere','resim']})+A.resim(96,40,96,72,O(12,-6,9,'#EE8F3F',1.8)+O(-12,-2,9,'#D94B45',1.8)+D('M-30,8H30L20,22H-20Z','#4F8FCB',1.8));
  q+=kisi({...mt,yakin:{hedef:[124,250],el:'kavra',aci:-90,nesne:tb},uzak:{hedef:[116,250],el:'normal',aci:-80}})+kisi({...g,yakin:{hedef:[182,256],el:'kavra',aci:90,nesne:tb},uzak:{hedef:[188,254],el:'normal',aci:80}});
  return q+A.masa(150,304,170,44,56,'#C98F52')+E(120,318,20,6,'#fff',2)+E(182,330,22,6,'#fff',2)+S('M140,304H162L158,326H144Z','#8CCBEE',-2,0,2)},
 (w,h)=>{const p=parcalar({x:140,y:410,s:.88,durus:'otur',stil:'kivir',sac:'#46342A',giysi:'#6BAF5B',kol:'kisa',yuz:'mutlu',goz:'asagi',ly:.6,sol:{kalem:[132,300],kalemRenk:'#4F8FCB'},sag:{hedef:[176,302],el:'normal',aci:60}});
  return A.oda({w,h,zy:290,duzen:1,renk:'seftali',yok:['saksi','resim','pencere']})+A.raf(20,130,120,90,2)+A.pencere(176,36,84,100,{dis:'gece',perde:'#4F8FCB'})+A.sanOn(140,410,.95,'#4F8FCB')+masaBas(p,A.masa(143,276,262,54,80,'#B97F48')+X.defter(150,304,1)+X.kitaplar(56,306,['#D94B45','#6BAF5B','#4F8FCB','#F5C842'],70)+RS(222,302,44,8,'#4B535B',3)+ln('M244,302L256,256L232,226',7)+ln('M244,302L256,256L232,226',3.4,'#C9CDD1')+S('M206,236L230,208L250,226Q240,246 218,252Z','#D94B45',-3,-3))}],['1','2','3']);
// T32
L['ENG.3.3_T32_y']=()=>{let q=A.sokak({h:640,zy:330,duzen:2,t:2,gok:'#BCC9D3',kaldirim:'#C3C6CA'})+A.bulut(200,50,1.2,'#9AA6B1')+A.bulut(620,56,1.4,'#A9B4BE')+X.damlaYag(900,620,90,8);
 q+=X.birikinti(140,470,80)+X.birikinti(470,600,110,16)+X.birikinti(800,500,80)+X.birikinti(740,610,70,12);
 q+=kisi({x:312,y:572,s:1,durus:'ayakta',stil:'orgu',sac:'#46342A',palto:'#F29BB2',giysi:'#F29BB2',canta:'#F5C842',altR:'#5B6670',ayakTip:'bot',ayakkabi:'#8A5FAE',yuz:'mutlu',don:.3,sol:{hedef:[252,318],el:'tut',aci:180,nesne:X.semsiye('#D94B45',206,138,52)},sag:{yer:[18,112]}});
 q+=kisi({x:592,y:572,s:1,stil:'kisa',palto:'#5FA552',giysi:'#5FA552',canta:'#3F7FB8',altR:'#4A5F86',ayakTip:'bot',ayakkabi:'#7B4B2C',yuz:'mutlu',don:-.3});
 // kapüşon
 const kp='M-60,-318C-78,-372 -62,-436 -14,-446C40,-450 72,-412 66,-358C64,-336 58,-322 48,-312C52,-350 48,-398 0,-402C-44,-402 -52,-356 -46,-312Z';q+=G(592,572,1,S(kp,'#5FA552',-5,-4)+ln('M-34,-300Q0,-278 34,-300',2));
 return[900,640,q]};
// T41
L['ENG.3.3_T41_y']=()=>{let q=A.duvar(900,660,430,'#F6E3C5','#C99560',{desen:'cizgi'});
 // kapı boşluğu + kar
 q+=RS(60,50,330,384,'#fff',2)+clip(rr(80,70,290,362,1),A.dis(80,70,290,362,'kar')+D('M80,330Q200,300 370,322V440H80Z','#fff',2)+X.kar(380,330,40,9))+D(rr(80,70,290,362,1))+S('M80,70L20,40V470L80,432Z','#B24A3A',-4,0)+O(34,262,6,'#F5C842')+D('M66,110L36,96V214L66,220Z','#C96A55',2);
 q+=A.resim(660,90,130,100,D('M-60,20Q-10,-20 60,16V60H-60Z','#8CC56C',2)+O(20,-14,11,'#FBD24A',2),'#7B5B3A')+A.aski(560,240,5,2);
 q+=D('M170,560H470L510,630H130Z','#8E6A4C')+D('M196,572H446L468,618H172Z','#B58A5E',2);
 q+=kisi({x:560,y:588,s:.94,yas:'yetiskin',stil:'uzun',sac:'#7B4B2C',giysi:'#5AA6A6',alt:'etek',altR:'#6A5A7E',yuz:'konus',don:-.45,ly:.3,ayakTip:'terlik',ayakkabi:'#8E5A34',sol:{hedef:[452,356],el:'acik',aci:100}});
 q+=kisi({x:320,y:600,s:1.02,stil:'kut',sac:'#2F2723',bere2:'#8A5FAE',pon:'#fff',palto:'#4F9A55',giysi:'#4F9A55',eldiven:'#D94B45',altR:'#46506B',ayakTip:'terlik',ayakkabi:'#7FC0EA',yuz:'guler',don:.2});return[900,660,q]};
// T46
L['ENG.3.3_T46_y']=()=>{let q=X.salon(900,620,380,{d:'#F6EBD3',z:'#C98F52'})+X.rib(330,378,240,220);const y=584;
 const a={x:160,y,s:.98,stil:'dik',giysi:'#D94B45',kol:'kisa',alt:'sort',altR:'#46506B',corap:'#fff',yuz:'mutlu'},b={x:450,y,s:.98,stil:'at',sac:'#7B4B2C',giysi:'#F5C842',kol:'kisa',altR:'#4A5F86',yuz:'guler'},c={x:764,y,s:.98,stil:'kivir',giysi:'#5FA552',kol:'kisa',alt:'sort',altR:'#3F7FB8',corap:'#fff',yuz:'mutlu'};
 const na=nokta(a).burun,nb=nokta(b).bas;
 q+=kisi({...a,sol:{hedef:[na[0]-42,na[1]-2],el:'isaret',aci:-104}});
 q+=kisi({...b,sol:{hedef:[nb[0]-52,nb[1]+16],el:'normal',aci:-170},sag:{hedef:[nb[0]+52,nb[1]+16],el:'normal',aci:170}});
 q+=kisi({...c,durus:'bukul',yon:-1,eg:50,yakin:{hedef:[754,486],el:'normal'},uzak:{hedef:[738,484],el:'normal'}});
 return[900,684,q+X.et(620,[160,450,730],['1. çocuk','2. çocuk','3. çocuk'],684)]};
module.exports=L;
