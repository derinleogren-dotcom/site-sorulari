const M=require('./o7.js');const{Q,A,N,O2,B,uz,go,yan,flip,avize,kitapAcik,kitap,kalemy,saha,tv,sepetO,bardak,surahi}=M;const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,RS,ES,scal,kisi,parcalar,nokta,yatakta,TEN}=Q;const L={};
const defterY=(x,y,k=1)=>G(x,y,k,D('M-62,28L-50,-20H50L64,28Z','#fff')+ln('M0,-20V28',2.2)+ln('M-42,-8h34M-44,2h34M-47,12h30M10,-8h34M10,2h20',2,'#8E979F'));
const sirtC=(x,y,k,f)=>G(x,y,k,ln('M-12,-6Q0,-26 12,-6',8)+ln('M-12,-6Q0,-26 12,-6',4,koy(f,.7))+S('M-36,4Q-36,-8 -20,-8H20Q36,-8 36,4V68Q36,80 24,80H-24Q-36,80 -36,68Z',f,-6,-3)+RS(-24,34,48,34,koy(f,1.15),7,-3,-2,2.2)+ln('M-36,20H36',2)+R(-5,28,10,9,'#F5C842',1,1.6));
L['E4.5_O12_y']=()=>yan(3,400,.6,(i,w,h)=>{const d={ad:'defne',stil:'kivirK',sac:'#2F2723',toka:'#D94B45'};
 if(!i){const a={...d,x:236,y:620,s:.96,giysi:'#F29BB2',altR:'#6B6256',canta:'#D94B45',yuz:'guler'},b={x:326,y:622,s:.96,stil:'at',sac:'#A9713A',giysi:'#F5C842',altR:'#8A6FAE',canta:'#4FA34A',yuz:'mutlu'};
  return A.okulBahcesi({w,h,zy:350,duzen:1,bina:'#F0C5A8'})+kisi({x:92,y:606,s:.94,stil:'dik',sac:'#46342A',giysi:'#5FAE55',altR:'#4A5F86',canta:'#4F8FCB',yuz:'guler',don:.6,sag:{yer:[36,-92],el:'acik'}})+Q.saril(a,b)}
 if(i==1){const p=parcalar({...d,x:240,y:660,s:1.16,durus:'otur',otur:100,golge:false,giysi:'#EE8F3F',yuz:'mutlu',goz:'asagi',don:.05,ly:.4,sag:{hedef:[296,490],kalem:[262,512]},sol:{hedef:[184,508],el:'normal',aci:-50}});
  return A.oda({w,h,zy:410,duzen:1,renk:'lila',yok:['saksi','resim']})+A.raf(320,430,130,240,3,{t:6})+p.arka+p.govde+p.bas+A.masa(240,464,430,100,90,'#D9A265',{i:34})+defterY(240,526,1)+go(398,548,42,5)+RS(360,530,76,15,'#4F8FCB',2,0,-3)+RS(366,515,70,15,'#D94B45',2,0,-3)+p.kol}
 return A.duvar(w,h,410,'#C9D3EA','#A98A6C',{desen:'nokta'})+A.pencere(250,80,170,180,{dis:'gece',perde:'#8E6BB8'})+(()=>{const o={...d,x:244,y:630,s:.92,giysi:'#F5C842',altR:'#F5C842',yuz:'mutlu',yon:1};return yatakta(o,{gorunum:'otur',battaniye:'#6FA8DC'})})()},{et:['1','2','3']});
L['E4.5_O15_y']=()=>{let q=A.oda({w:900,h:640,zy:390,duzen:1,renk:'sari',yok:['saksi','resim'],desen:'cizgi',perde:'#EE8F3F'})+D('M100,250L262,250L420,640H40Z','#FFF6C4',0,K,'opacity=".45"');
 const p=parcalar({ad:'ece',x:190,y:640,s:1.02,durus:'otur',otur:96,golge:false,stil:'at',sac:'#7B4B2C',giysi:'#F29BB2',yuz:'normal',goz:'asagi',don:.1,ly:.4,sag:{hedef:[240,492],kalem:[212,508]},sol:{hedef:[140,506],el:'normal',aci:-50}});
 q+=p.arka+p.govde+p.bas+A.masa(200,470,350,92,80,'#C98F52',{i:30})+defterY(192,526,.95)+kitapAcik(316,520,.72,'#4F8FCB')+p.kol;
 q+=A.hali(640,628,440,90,['#4F8FCB','#F1E3C2','#4FA58A']);
 // TV solda konsolda yandan görünsün: karşıdan
 q+=tv(500,440,210,126,saha);
 q+=A.kanepe(745,560,300,'#5FA58A').replace('zz','')+kisi({ad:'agabey',x:752,y:606,s:.86,yas:'yetiskin',durus:'otur',otur:88,golge:false,stil:'dik',sac:'#46342A',giysi:'#9AA3AB',altR:'#4A5F86',yuz:'mutlu',bakis:[520,340],don:-.9,sol:{hedef:[688,478],el:'tut',nesne:rot(-60,RS(-8,-34,16,44,'#33393e',4,0,0)+O(0,-24,3,'#D94B45',1.2)+O(0,-14,2.4,'#C9CDD1',1)+O(0,-6,2.4,'#C9CDD1',1))},sag:{hedef:[806,512],el:'normal'}})+S(rr(872-20,424,0,0),'#000',0,0,0);return[900,640,q]};
L['E4.5_T20_y']=()=>{let q=A.duvar(900,640,400,'#DCEBF5','#C99560',{desen:'cizgi'});
 q+=A.pen(560,70,230,210,(()=>{const g=(k)=>`<g transform="translate(560,70)">${k}</g>`;return g(R(0,0,230,210,'#FCE3B8',0,0)+A.gunes(110,146,30)+D('M0,160Q80,130 150,156T230,148V210H0Z','#A5D286',2)+A.agac(196,196,.5))})(),{cam:0,perde:'#4F8FCB'});
 q+=A.resim(60,90,120,94,O(20,-14,11,'#FBD24A',2)+D('M-60,24C-30,-14 -6,0 10,14Q34,-6 70,24V60H-60Z','#8CC56C',2))+A.raf(210,250,140,70,1,{t:3});
 // yatak sağda
 q+=go(620,566,280,12)+RS(866,300,22,260,'#B97F48',4)+RS(360,400,20,160,'#B97F48',4)+S('M380,440H868V530H380Z','#fff',-3,-4)+RS(376,524,494,26,'#B97F48',2)+S('M378,430C480,420 640,420 760,432V516C640,524 480,524 378,516Z','#6FB08A',-4,-6)+ln('M378,470Q560,460 760,474M480,424V518M620,424V518',2,'#4C8A66')+S('M768,432C760,404 790,396 820,398C860,396 874,410 866,434Q820,446 768,432Z','#fff',-4,-4);
 // kazak
 q+=G(570,440,1.05,S('M-40,-30C-20,-36 20,-36 40,-30L84,2L66,24L44,10L48,40H-48L-44,10L-66,24L-84,2Z','#3F6FC4',-4,-5)+D('M-16,-33Q0,-14 16,-33','#2E5597',2.4)+ln('M-47,32H47M-78,-2l14,18M78,-2l-14,18',2.2,'#2E5597'));
 q+=kisi({ad:'efe',x:210,y:600,s:1.14,stil:'kisa',sac:'#A9713A',giysi:'#FFFFFF',yaka:'gomlek',altR:'#2F4470',ayakTip:'corap',ayakkabi:'#EDEFF2',yuz:'mutlu',don:.2,ly:.2,dirsek:'asagi',sol:{hedef:[196,368],el:'tut',aci:-70},sag:{hedef:[226,372],el:'tut',aci:70}})+[318,404,424].map(y=>O(211,y-6+4,3.4,'#DDE3E8',1.6)).join('');
 q+=go(330,618,40,6)+sirtC(330,540,1,'#D94B45');return[900,640,q]};
const tezgah=(x,y,w,f)=>RS(x-w/2,y-120,w,120,'#A9713A',2,0,0)+ln([...Array(Math.floor(w/50))].map((_,i)=>`M${x-w/2+50*(i+1)},${y-118}V${y}`).join(''),2,'#7B4B2C')+D(`M${x-w/2+14},${y-168}H${x+w/2-14}L${x+w/2+6},${y-112}H${x-w/2-6}Z`,'#C98F52')+f+RS(x-w/2-8,y-118,w+16,16,'#8A5F35',2);
const yig=(x,y,w,rw,f,k=1)=>{let q='';[[0,0],[1,-16*k],[2,-30*k]].forEach(([r,dy])=>{const n=rw-r;for(let i=0;i<n;i++)q+=f(x+(i-(n-1)/2)*w,y+dy)});return q};
const tente=(x0,x1,y,h,n,c)=>{const w=(x1-x0)/n;let s='';for(let i=0;i<n;i++){const a=x0+i*w;s+=S(`M${a+(n/2-i)*4},${y}H${a+w+(n/2-i-1)*4}L${a+w},${y+h}Q${a+w/2},${y+h+28} ${a},${y+h}Z`,i%2?'#fff':c,-3,-3)}return s};
const sogan=(x,y)=>G(x,y,.8,S('M0,-22C6,-12 20,-8 20,6C20,18 8,20 0,20C-8,20 -20,18 -20,6C-20,-8 -6,-12 0,-22Z','#C9853F',-3,-3,2.2)+ln('M-8,-6Q-14,6 -6,18M8,-6Q14,6 6,18M0,-20V-30',1.8,'#8A5524'));
const dom=(x,y)=>G(x,y,.62,uz(N.domates())),elm=(x,y)=>G(x,y,.62,uz(N.elma())),hav=(x,y)=>rot(62,G(0,0,.62,uz(N.havuc())),x,y),por=(x,y)=>ES(x,y,13,12,'#EE8F3F',-2,-2,2.2),pat=(x,y)=>G(x,y,.7,uz(N.patates()));
L['E4.5_T24_y']=()=>{let q=A.sokak({w:900,h:660,zy:360,t:3})+R(0,0,0,0);
 q+=RS(20,60,12,420,'#7B5230',1)+RS(864,60,12,420,'#7B5230',1)+RS(446,60,12,420,'#7B5230',1);
 // arka tezgah solda
 q+=tezgah(216,470,380,yig(100,340,24,5,por)+yig(230,340,24,5,elm)+yig(340,338,26,4,pat))+tente(24,440,46,86,9,'#4FA34A');
 // satıcı sağ tezgah arkasında
 const s=parcalar({ad:'satici',x:690,y:590,s:.82,yas:'yetiskin',stil:'kisa',sac:'#5B5049',biyik:1,kasketK:'#7B6A55',giysi:'#7FA0C9',yaka:'gomlek',onluk:'#4FA34A',yuz:'guler',bakis:[430,260],golge:false,sol:{hedef:[640,372],el:'tut'},sag:{hedef:[770,356],el:'kavra',aci:20}});
 q+=s.arka+s.govde+s.bas;
 q+=tezgah(676,520,400,yig(556,388,25,5,dom)+yig(840,386,22,2,hav)+'');
 q+=G(730,412,1,RS(-56,-26,112,34,'#D94B45',4)+O(0,-8,13,'#fff',2)+ln('M0,-8L7,-16',2.4)+ln('M0,-26V-38',7)+S('M-62,-52H62L48,-36H-48Z','#C9CDD1',0,-3)+[[-30,-60],[-8,-62],[14,-60],[34,-60],[-18,-78],[6,-80],[24,-76]].map(([a,b])=>sogan(a,b)).join(''))+s.kol+tente(462,900,46,86,9,'#D94B45');
 // anne
 q+=kisi({ad:'anne',x:430,y:632,s:.86,yas:'yetiskin',stil:'uzun',sac:'#7B4B2C',palto:'#D94B45',kolR:'#D94B45',giysi:'#fff',altR:'#4A4F63',ayakTip:'bot',ayakkabi:'#4b3a2c',yuz:'mutlu',bakis:[560,400],sol:{hedef:[366,398],el:'tut'},sag:{hedef:[500,372],el:'tut',nesne:G(6,6,.7,uz(N.domates()))}});
 q=q.replace(/$/,'')+'';
 const bez=G(366,410,1,ln('M-22,24C-20,-14 20,-14 22,24',7)+ln('M-22,24C-20,-14 20,-14 22,24',3.6,'#F1E3C2')+[[-14,24],[8,20],[20,26]].map(([a,b])=>dom(a,b)).join('')+S('M-38,24Q0,38 38,24L46,104Q0,118 -46,104Z','#F1E3C2',-5,-3)+D('M-10,62q10,-14 20,0q-4,16 -10,18q-8,-2 -10,-18Z','#6BAF5B',1.8));q+=bez;
 q+=kisi({ad:'can',x:210,y:642,s:.98,stil:'kisa',sac:'#2F2723',giysi:'#fff',palto:'#4FA34A',kolR:'#4FA34A',altR:'#5A6470',yuz:'guler',don:.5,ly:-.2,dirsek:'asagi',onunde:sepetO(210,548,1.05,rot(-14,G(0,0,.78,uz(N.ekmek())),-20,-62)+elm(24,-58)+elm(42,-50)+hav(4,-66)+hav(-6,-56)+elm(12,-46)).replace(/zz/,''),sol:{hedef:[160,494],el:'kavra',aci:-40},sag:{hedef:[260,494],el:'kavra',aci:40}});return[900,660,q]};
const kase=(x,y,k,c)=>G(x,y,k,S('M-34,-22H34C32,-4 18,2 0,2C-18,2 -32,-4 -34,-22Z','#fff',-3,-2)+E(0,-22,34,9,c)+ln('M-14,-24q6,-3 12,0',2,'#fff'));
L['E4.5_T27_y']=()=>{let q=A.duvar(900,640,390,'#F6D9B0','#A9774C',{desen:'lambri',ah:120})+A.pencere(330,50,240,190,{dis:'gece',perde:'#C0504A'})+A.resim(60,90,130,100,O(20,-14,11,'#FBD24A',2)+D('M-60,24C-30,-14 -6,0 10,14Q34,-6 70,24V60H-60Z','#8CC56C',2))+A.dolap(780,410,170,190,'#C98F52')+A.saksi(780,220,.7,'#5FA58A')+avize(664,14,1,1);
 const o={y:640,golge:false,durus:'otur'};
 const an=parcalar({...o,ad:'anne',x:130,s:.92,yas:'yetiskin',otur:112,stil:'uzun',sac:'#7B4B2C',giysi:'#5FA58A',yuz:'mutlu',bakis:[330,380],sag:{hedef:[190,470],el:'tut'},sol:{hedef:[82,478],el:'normal',aci:-40}}),ba=parcalar({...o,ad:'baba',x:770,s:.94,yas:'yetiskin',otur:112,stil:'kisa',sac:'#2F2723',biyik:1,giysi:'#4F6FA8',yaka:'gomlek',yuz:'guler',bakis:[560,380],sol:{hedef:[700,470],el:'tut',nesne:G(-4,-10,.6,uz(N.ekmek()))},sag:{hedef:[818,478],el:'normal',aci:40}});
 const de=parcalar({...o,ad:'defne',x:340,s:1.08,otur:112,stil:'kivirK',sac:'#46342A',toka:'#D94B45',giysi:'#F5C842',alt:'elbise',yuz:'mutlu',don:.15,ly:.1,sag:{hedef:[372,402],el:'tut',nesne:ln('M-34,-8L16,4',6)+ln('M-34,-8L16,4',3,'#C9CDD1')+ES(-40,-10,12,7,'#C9CDD1',-1,-1,2)+E(-40,-12,8,3.4,'#E8843A',0)},sol:{hedef:[292,474],el:'normal',aci:-40}}),kk=parcalar({...o,ad:'kardes',x:560,s:.98,otur:112,stil:'dik',sac:'#7B4B2C',giysi:'#D94B45',cizgi:'#fff',yuz:'guler',don:-.2,sol:{hedef:[508,474],el:'normal',aci:-40},sag:{hedef:[608,474],el:'tut'}});
 q+=[an,ba,de,kk].map(p=>p.arka+p.govde+p.bas).join('')+A.masa(450,448,860,124,70,'#C98F52',{i:44});
 const co='#E8843A';q+=go(150,536,36,5)+kase(150,534,1,co)+go(330,530,40,5)+kase(330,528,1.05,co)+go(560,530,38,5)+kase(560,528,1,co)+go(756,536,36,5)+kase(756,534,1,co);
 const ta=(x,y,k,ic)=>go(x,y+8,60*k,6)+E(x,y,60*k,18*k,'#fff')+E(x,y-2,44*k,12*k,'#EEF2F5',2)+ic;
 q+=ta(446,498,1.05,D('M404,496C410,466 432,456 448,458C466,454 488,468 490,496Q448,508 404,496Z','#fff')+ln('M424,480l6,3M440,470l6,-2M456,478l6,3M470,486l5,-3M436,490l6,-2M458,492l6,1',2.4,'#C9BFA0'))+ta(240,494,.82,S('M202,494C198,474 216,470 226,476C234,462 254,466 256,476C272,472 282,482 278,494Q240,504 202,494Z','#6BAF5B',-3,-3)+O(224,484,8,'#D94B45',2)+O(254,482,8,'#D94B45',2)+O(240,490,6,'#F1F3D8',1.8))+ta(662,496,.86,G(646,480,.72,uz(N.ekmek()))+G(680,484,.66,uz(N.ekmek())));
 q+=an.kol+ba.kol+de.kol+kk.kol;return[900,640,q]};
L['E4.5_T45_y']=()=>{let q=R(0,0,900,650,'#CDEBFA',0,0)+A.gunes(80,70,30)+A.bulut(300,60,.9)+A.apart(540,330,130,3,2,{f:'#F0C98C'})+A.apart(690,330,160,4,3,{f:'#D8C3DF'})+A.apart(-20,330,130,3,2,{f:'#BFD8CE'})+A.tepe(900,320,650,'#97C97C',16)+A.agac(170,360,1)+A.agac(480,350,.9,'#7FBF63')+A.agac(870,370,1.1)+D('M-5,360H905V655H-5Z','#A5D286',2.2)+D('M-5,440Q450,400 905,440V655H-5Z','#EAD3A0',2.4);
 // salıncak
 q+=go(170,486,150,10)+ln('M50,484L82,250M112,484L82,250M250,484L282,250M314,484L282,250',13)+ln('M50,484L82,250M112,484L82,250M250,484L282,250M314,484L282,250',8,'#4F8FCB')+ln('M74,250H290',14)+ln('M74,250H290',9,'#D94B45')+[[122,1],[212,1]].map(([x])=>ln(`M${x},254V420M${x+44},254V420`,3,'#5B6670')+RS(x-6,418,56,12,'#F5C842',3)).join('');
 // kaydırak
 q+=go(620,506,170,12)+ln('M700,500V240M760,500V240',13)+ln('M700,500V240M760,500V240',8,'#4F8FCB')+ln([0,1,2,3,4,5].map(i=>`M700,${470-i*38}H760`).join(''),9)+ln([0,1,2,3,4,5].map(i=>`M700,${470-i*38}H760`).join(''),5,'#F5C842')+RS(664,262,100,14,'#4F8FCB',2)+S('M676,262C650,266 620,340 580,400C550,446 520,476 470,482V502C540,502 576,470 606,424C640,370 660,310 692,284Z','#F5C842',0,-6)+S('M676,246C648,250 612,330 572,388C542,434 514,462 466,468V484C526,480 560,452 588,408C628,350 650,280 684,262Z','#D94B45',0,-4)+ln('M676,246V200H764V262M720,200V262',7)+ln('M676,246V200H764V262M720,200V262',3.4,'#4FA34A');
 // tahterevalli
 q+=go(790,592,120,8)+S('M762,590L790,540L818,590Z','#8E6BB8',-4,0)+rot(-10,RS(-126,-7,252,14,'#4FA34A',4,0,-3)+[-1,1].map(a=>ln(`M${a*88},-6V-30M${a*88-12},-30h24`,6)+ln(`M${a*88},-6V-30M${a*88-12},-30h24`,2.6,'#F5C842')+RS(a*108-14,-13,28,8,'#D94B45',2,0,0,2)).join(''),790,536);
 const a={ad:'mert',x:478,y:630,s:.86,stil:'kivir',sac:'#7B4B2C',giysi:'#4FA34A',kol:'kisa',altR:'#4A5F86',yuz:'guler',don:.6},b={ad:'kiz',x:626,y:630,s:.86,stil:'at',sac:'#46342A',giysi:'#F29BB2',kol:'kisa',altR:'#5B6B8C',yuz:'guler',don:-.6};
 q+=kisi({x:350,y:624,s:.84,stil:'dik',sac:'#2F2723',giysi:'#F5C842',kol:'kisa',alt:'sort',altR:'#33425C',yuz:'mutlu',don:.6,sol:{yer:[-34,-92],el:'acik'}})+kisi({...a,sag:{hedef:[547,322],el:'acik',aci:-170}})+kisi({...b,sol:{hedef:[557,322],el:'acik',aci:170}})+ln('M552,284v-18M530,290l-10,-14M574,290l10,-14',4,'#EE8F3F');return[900,650,q]};
module.exports=L;
