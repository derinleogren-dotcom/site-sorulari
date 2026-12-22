const{A,H,Q}=require('./h.js');const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,kucakta,bisiklet,bastonlu,elele}=Q;const go=H.go;const L={};
const kulaklik=(o,f)=>{const n=nokta(o).bas,s=o.s;return G(n[0],n[1],s,ln('M-50,0C-60,-94 60,-94 50,0',13)+ln('M-50,0C-60,-94 60,-94 50,0',7,f)+RS(-68,-22,26,46,f,11)+RS(42,-22,26,46,f,11))};
L['HB.3.2.3_O01_y']=()=>{const w=940,h=620;let q=H.cadde({w,h,zy:210,y1:252,y2:500,t:1})+H.gecit(300,250,252,500,6,-20);
 q+=H.araba(716,470,.94,'#D94B45',{yon:-1,sur:{stil:'kisa',giysi:'#5AA6A6',yuz:'bagir',goz:'acik',don:.3}});q+=ln('M478,396q-14,22 0,46M458,384q-22,34 0,70M438,372q-30,46 0,94',5,'#3b3b3b')+ln('M478,396q-14,22 0,46M458,384q-22,34 0,70M438,372q-30,46 0,94',2.2,'#F5C842');
 const o={x:246,y:552,s:.84,durus:'yuru',yon:1,ayak:[[-34,-4],[42,-68]],stil:'kisa',giysi:'#4F8FCB',yuz:'mutlu',goz:'kapa',altR:'#4B535B',don:.45,atki:undefined};q+=kisi(o)+kulaklik({...o},'#EE8F3F');const n=nokta(o).bas;q+=G(n[0]+74,n[1]-60,.9,ln('M0,0V-34L20,-40V-6',5)+E(-6,2,8,6,'#3b3b3b',0)+E(14,-4,8,6,'#3b3b3b',0));return[w,h,q]};
L['HB.3.2.3_O02_y']=()=>{const w=960,h=620;let q=H.cadde({w,h,zy:250,y1:300,y2:462,duzen:2,t:2});
 q+=H.minibus(600,452,1.02,'#F5C842',{kapi:1,yolcu:[null,null,null],sur:{giysi:'#4F8FCB',biyik:1,don:-.7,yuz:'saskin'}}).replace('','');
 // kapi x: 600+136*1.02=739, basamak y ~ 452-37..; cocuklar kaldirimda
 q+=kisi({x:712,y:478,s:.72,durus:'yuru',yon:1,eg:16,stil:'at',giysi:'#9A78BE',palto:'#9A78BE',altR:'#4B535B',ayak:[[-24,12],[34,-68]],yuz:'saskin',yakin:{hedef:[786,310],el:'kavra',aci:180},uzak:{gizle:1},golge:false});
 q+=kisi({x:572,y:544,s:.78,durus:'yuru',yon:1,eg:14,stil:'dik',giysi:'#D94B45',palto:'#D94B45',yuz:'kiskanc',yakin:{hedef:[678,356],el:'acik',aci:-110},uzak:{hedef:[684,334],el:'acik',aci:-110}});
 q+=kisi({x:330,y:570,s:.8,stil:'kisa',sac:'#7B4B2C',giysi:'#5FA552',palto:'#5FA552',canta:'#EE8F3F',yuz:'normal',don:.5});return[w,h,q]};
L['HB.3.2.3_O05_y']=()=>{const w=920,h=620;let q=H.cadde({w,h,zy:230,y1:276,y2:470,t:3})+H.gecit(520,220,276,470,5,20);q+=H.araba(812,440,.86,'#5FA552',{yon:-1,sur:{stil:'uzun',giysi:'#EE8F3F'}});
 q+=H.isik(690,520,1.12,'k',262);
 q+=bastonlu({x:372,y:574,s:.84,yas:'yetiskin',yon:1,durus:'ayakta',govde:'yan',stil:'kisa',giysi:'#8E5A6E',palto:'#6A7F9E',altR:'#4B535B',yuz:'normal'},{beyaz:1});
 q+=kisi({x:216,y:580,s:.84,stil:'kivir',giysi:'#5FA552',hirka:'#F1E3C2',yuz:'normal',bakis:[390,110]});return[w,h,q]};
L['HB.3.2.3_O06_y']=()=>{const w=900,h=600;let q=A.duvar(w,h,360,'#EBE4F4','#C4A07A',{desen:'nokta'});const px=[600,50,210,150];q+=A.pen(...px,R(...px,'#F6A65B',0,0)+R(px[0],px[1]+84,px[2],70,'#F9C978',0,0)+O(700,146,30,'#FBE07A',2)+D('M600,160Q680,140 740,158T810,150V200H600Z','#6B5B7E',2)+ln('M620,80h50M720,70h60M740,96h40',5,'#FBD9A0'),{perde:'#5AA6A6',cam:0});q+=A.resim(70,80,130,100,O(0,0,26,'#F29BB2',2)+O(0,0,9,'#F5C842',2));
 q+=kisi({x:420,y:560,s:.92,stil:'kisaK',sac:'#7B4B2C',giysi:'#EE8F3F',yuz:'mutlu',ly:.9,goz:'asagi',sol:{yer:[-14,90]},sag:{yer:[14,90]}});
 // yatak
 q+=RS(30,250,34,320,'#B97F48',10)+RS(836,250,34,320,'#B97F48',10)+D('M70,372H830L872,508H28Z','#CFE3F5')+D('M28,508H872V570H28Z','#A9C9E6')+ln('M200,508V570M420,508V570M650,508V570',2,'#86ABCD')+S('M74,372Q160,342 250,372L240,392Q150,410 62,398Z','#fff',0,-5).replace(/.*/,'')+ln('M120,372L88,508M300,372L286,508M640,372L664,508M780,372L818,508',2,'#B2CEE8');
 // kask
 q+=go(150,476,66,9)+G(150,474,1.16,S('M-58,-14C-62,-96 60,-104 62,-16Q0,-2 -58,-14Z','#4F8FCB',-6,-6)+[[-28,-56,-20],[2,-64,0],[32,-54,20]].map(a=>rot(a[2],E(0,0,6,15,'#fff',2),a[0],a[1])).join('')+ln('M-46,-10Q-20,16 6,2M46,-10Q26,14 6,2',4,'#555'));
 // dizlik çifti
 q+=[332,420].map(x=>go(x,480,38,6)+G(x,440,1,S('M-34,-42Q0,-52 34,-42L30,40Q0,50 -30,40Z','#3C4654',-4,-4)+S('M-22,-22Q0,-34 22,-22Q26,6 0,24Q-26,6 -22,-22Z','#7A828A',-3,-3)+ln('M-34,-34H34M-31,30H31',4,'#23282d'))).join('');
 // yelek
 q+=G(566,484,1.12,S('M-50,0V-86L-36,-122L-14,-126Q0,-104 14,-126L36,-122L50,-86V0Z','#F7E03C',-5,0)+D('M-50,-44H50V-24H-50Z','#DDE3E8',2.2)+D('M-36,-122L-24,-124V-44H-36ZM24,-124L36,-122V-44H24Z','#DDE3E8',2)+ln('M0,-112V0')+ln('M-44,-40l10,12M-20,-40l10,12M10,-40l10,12M32,-40l10,12',2,'#fff'));
 // paten
 const pt=(x,y)=>G(x,y,1.1,RS(-46,-26,92,9,'#C9CDD1',2)+[-34,-11,12,35].map(a=>O(a,-10,10.5,'#fff',2.6)+O(a,-10,3.4,'#9A78BE',1.6)).join('')+S('M-40,-28V-98Q-22,-108 0,-98L4,-66C22,-60 46,-56 46,-28Z','#F28FB0',-4,-4)+RS(-42,-90,46,9,'#fff',3)+ln('M4,-64l14,-6M12,-56l14,-6M-2,-76l12,-4',3,'#fff'));q+=go(742,486,96,8)+pt(790,470)+pt(702,490);return[w,h,q]};
L['HB.3.2.3_O07_y']=()=>{const w=980,h=640;let q=R(0,0,w,h,'#C9DDEC',0,0)+A.bulut(300,60,1,'#EEF3F6')+A.bulut(760,50,.9,'#EEF3F6');const kar='#F7FAFC';
 q+=[[20,250,130,100,'#F0D58E'],[380,300,150,110,'#E8BE90'],[540,300,130,96,'#C5CDE3']].map(([x,y,a,b,f])=>A.ev(x+60,y,a,b,{duv:f,cat:'#fff'})).join('')+D('M-5,250Q300,280 480,296T985,280V645H-5Z',kar);
 // sol yokuş
 q+=S('M-5,120C80,140 150,250 240,350C300,420 340,450 400,470L-5,470Z',kar,-10,0,2.6,'#DCE6EE')+ln('M20,150C100,190 160,280 250,382M44,140C120,180 180,270 270,370',2.4,'#B9CBD9');
 // yol
 q+=D('M-5,478H560V600H-5Z','#80868C')+ln('M30,540h60M150,540h60M270,540h60M390,540h60M500,540h50',6,'#fff')+R(-5,598,570,50,kar,0)+D('M-5,470H560V482H-5Z','#EDEAE3',2);
 // sağ park
 q+=D('M560,648V300Q770,270 985,300V648Z',kar)+S('M562,612C640,560 740,470 850,452C910,444 960,456 985,470V648H562Z','#fff',0,-10,2.6,'#DCE6EE')+A.cam(610,350,.8,'#5E927E')+A.cam(690,336,.7,'#5E927E')+A.cam(944,350,.95,'#5E927E')+A.cam(860,330,.7,'#5E927E')+[...Array(1)].map(()=>A.cit(556,985,646,46,'#C98F52')).join('')+A.cit(556,620,392,46,'#C98F52').replace(/^/,'');
 q+=RS(552,350,16,298,'#A8733F',2)+[0,1,2,3,4,5].map(i=>'').join('');
 const kizak=(x,y,s,o,a,yn)=>`<g transform="translate(${x},${y}) scale(${s*yn},${s}) rotate(${a})">`+ln('M-86,-4H70Q104,-6 104,-40',11)+ln('M-86,-4H70Q104,-6 104,-40',6,'#C9CDD1')+ln('M-60,-6V-32M-10,-6V-32M44,-6V-32',7)+RS(-82,-44,160,13,'#A8733F',4)+kisi({x:-40,y:-36,s:1,durus:'uzunOtur',yon:1,golge:false,ayakTip:'bot',ayakkabi:'#6A4630',eldiven:'#3C4654',yuz:'guler',...o,yakin:{hedef:[60,-80],el:'tut'},uzak:{hedef:[64,-86],el:'tut'}})+ln('M60,-78Q90,-60 104,-40',3)+'</g>';
 q+=kizak(182,268,.62,{giysi:'#D94B45',palto:undefined,stil:'kisa',bere2:'#F5C842',pon:'#fff',atki:'#F5C842',yuz:'guler'},47,1);
 q+=ln('M92,120l-24,-22M70,152l-24,-20',3.4,'#8FA6B8');
 q+=H.araba(410,566,.6,'#EE8F3F',{yon:-1})+kizak(738,524,.6,{giysi:'#4F8FCB',stil:'orgu',bere2:'#fff',pon:'#4F8FCB',atki:'#fff'},-27,-1);
 q+=[...Array(30)].map((_,i)=>O((i*137%97)/97*w,(i*71%83)/83*300,3,'#fff',0)).join('');return[w,h,q]};
L['HB.3.2.3_O09_y']=()=>{const w=980,h=640;let q=R(0,0,w,h,'#CDEBFA',0,0)+A.apart(60,232,560,3,7,{f:'#F3D9A0',kj:3,kh:70})+RS(300,166,66,66,'#8E5A34',2)+A.agac(760,236,1)+A.agac(900,240,1.1)+R(-5,230,w+10,60,'#D6D0C6',0,2.2)+R(-5,282,w+10,10,'#EDEAE3',0,2)+R(-5,291,w+10,260,'#80868C',0)+R(-5,550,w+10,100,'#D6D0C6',0)+R(-5,546,w+10,12,'#EDEAE3',0,2);
 q+=H.gecit(440,340,291,548,6,0);
 q+=H.araba(110,366,.6,'#4F8FCB',{sur:null})+H.araba(850,366,.6,'#D94B45',{sur:null});
 q+=H.araba(440,420,.94,'#5FA552',{sur:null});
 q+=kisi({x:732,y:512,s:.6,durus:'yuru',yon:1,stil:'orgu',giysi:'#EE8F3F',canta:'#D94B45',altR:'#4A5B86',yuz:'normal'})+kisi({x:640,y:520,s:.62,durus:'yuru',yon:1,stil:'kisa',giysi:'#fff',cizgi:'#4F8FCB',canta:'#9A78BE',altR:'#4B535B',yuz:'normal'});
 q+=H.araba(130,536,.84,'#F5C842',{sur:{giysi:'#5B6670',stil:'kisa'}});return[w,h,q]};
L['HB.3.2.3_O12_y']=()=>{const c={stil:'dik',giysi:'#fff',cizgi:'#D94B45',kol:'kisa',altR:'#4A5B86'};return H.pan(3,960,470,[
 (w,h)=>{let q=H.cadde({w,h,zy:150,y1:182,y2:320,t:1})+kisi({x:236,y:180,s:.36,stil:'kivir',giysi:'#5FA552',yuz:'guler',sag:{yer:[30,-60],el:'acik',aci:-160},sol:{yer:[-6,70]}});return q+kisi({x:116,y:h-26,s:.66,durus:'kos',yon:1,...c,yuz:'guler',bakis:[230,60]})+ln('M36,330h-24M40,360h-30M44,390h-24',3)},
 (w,h)=>{let q=H.cadde({w,h,zy:130,y1:160,y2:330,t:2,duzen:2})+H.gecit(210,140,160,330,5,10)+H.araba(170,272,.52,'#4F8FCB',{yon:1});q+=ln('M34,214h-24M36,240h-28',3,'#fff');return q+H.isik(252,h-56,.78,'k',230)+kisi({x:110,y:h-20,s:.74,...c,yuz:'saskin',goz:'iri',bakis:[250,60],sol:{yer:[-34,62],el:'acik',aci:40},sag:{yer:[34,62],el:'acik',aci:-40}})+ln('M40,150l-14,-12M54,132l-8,-18',3)},
 (w,h)=>R(0,0,w,h,'#fff',0,0)])};
module.exports=L;
