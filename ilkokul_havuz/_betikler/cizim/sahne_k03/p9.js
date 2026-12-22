const{A,H,Q}=require('./h.js');const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,kucakta,bebek,bisiklet,elele,ver,yatakta,bastonlu}=Q;const go=H.go;const L={};
const P=p=>p.arka+p.govde+p.bas;
L['HB.3.3.1_T07_y']=()=>{const w=980,h=620;let q=A.oda({w,h,duzen:2,renk:'mavi',perde:'#5FA552'})+A.hali(490,606,900,180,['#D9A265','#F1E3C2','#8E5A6E'])+A.kanepe(490,470,420,'#D9A265');
 const K4=[{x:400,y:500,s:.76,yas:'yetiskin',durus:'otur',stil:'kisa',biyik:1,giysi:'#5AA6A6',altR:'#4B535B',yuz:'mutlu',don:.1},{x:572,y:500,s:.76,yas:'yetiskin',durus:'otur',stil:'uzun',giysi:'#D9728A',altR:'#6A5A7E',yuz:'mutlu',don:-.1,sag:{hedef:[664,130],el:'acik',aci:180}}];q+=K4.map(kisi).join('');
 q+=kisi({x:178,y:586,s:.86,durus:'bagdas',stil:'orgu',giysi:'#F5C842',altR:'#9A78BE',ayakTip:'corap',ayakkabi:'#fff',yuz:'guler',bakis:[500,300],sol:{hedef:[108,228],el:'acik',aci:180}})+kisi({x:812,y:586,s:.86,durus:'bagdas',stil:'dik',giysi:'#EE8F3F',altR:'#4A5B86',ayakTip:'corap',ayakkabi:'#fff',yuz:'guler',bakis:[480,300],sag:{hedef:[884,228],el:'acik',aci:180}});
 q+=go(490,606,190,14)+[-140,140].map(a=>RS(490+a-9,546,18,56,'#8A5A34',1)).join('')+D('M340,480H640L680,540H300Z','#D9A265')+D('M300,540H680V556H300Z',koy('#D9A265',.85));
 q+=G(420,524,1,ln('M-56,-50C-50,-108 50,-108 56,-50',10)+ln('M-56,-50C-50,-108 50,-108 56,-50',5.5,'#C98F4E')+S('M-66,-54H66L54,0H-54Z','#C98F4E')+ln('M-62,-36H62M-58,-18H58M-40,-54l6,54M-14,-54l2,54M14,-54l-2,54M40,-54l-6,54',2,'#8A5A34')+RS(-70,-62,140,12,'#B97F48',4)+S('M-50,-62Q-30,-82 0,-72T52,-62Z','#fff',-3,-2));
 const by=(x,y,ww,hh)=>{const d=rr(x,y,ww,hh,5);let c='';for(let i=0;i<8;i++)for(let j=0;j<2;j++)if((i+j)%2)c+=R(x+i*ww/8,y+j*hh/2,ww/8,hh/2,'#D94B45',0,0);return R(x,y,ww,hh,'#fff',5,0)+clip(d,c)+D(d)};q+=by(526,500,108,22)+by(526,478,108,22)+by(526,456,108,22);return[w,h,q]};
const karli=(w,h,zy)=>R(0,0,w,h,'#D3E3EF',0,0)+A.tepe(w,zy-30,h,'#EEF4F8',24);
const karEv=(x,y,ww,hh,d)=>A.ev(x,y,ww,hh,{duv:d,cat:'#FAFCFD',ch:ww*.34})+ln([0,1,2,3,4,5,6].map(i=>`M${x-ww*.5+i*ww*.16},${y-hh+6}v${10+i%3*6}`).join(''),5,'#fff');
L['HB.3.3.1_T08_y']=()=>{const w=1020,h=640;let q=karli(w,h,240)+[[120,250,200,130,'#F0C98C'],[380,250,180,120,'#BFD0E6'],[640,250,200,130,'#E9B9A5'],[900,250,190,120,'#F0D58E']].map(a=>karEv(...a)).join('')+[255,515,775].map(x=>G(x,254,.7,A.cam(0,0,1,'#5E927E')+[0,1,2].map(i=>D(`M${-16+i*2},${-66-i*40}L0,${-98-i*38}L${16-i*2},${-66-i*40}q-8,8 -16,0t-16,0Z`,'#fff',1.6)).join(''))).join('');
 q+=R(-5,246,1030,400,'#F7FAFC',0)+S('M-5,300Q60,262 150,290T330,280T520,292T700,278T880,292T1025,280V340H-5Z','#fff',-4,-6,2.4,'#D9E5EE')+R(-5,334,1030,214,'#80868C',0)+ln('M30,446h70M180,446h70M330,446h70M480,446h70M630,446h70M780,446h70M930,446h70',7,'#fff');
 // kar küreme aracı solda ileri (sağa gidiyor) — otobüs arkasında
 q+=H.otobus(330,494,.72,'#4F8FCB',{yolcu:[{stil:'uzun',giysi:'#D94B45'},null,{stil:'kel',giysi:'#5FA552'}],sur:{biyik:1}});
 q+=G(830,500,.8,go(0,2,230,16)+RS(-196,-60,330,28,'#5B6670',3)+S('M-196,-60V-176H-20V-60Z','#EE8F3F',-8,-6)+S('M-206,-176H-10L-26,-196H-190Z','#C9CDD1',0,-4)+S('M-8,-60V-226Q-8,-238 4,-238H96L128,-140V-60Z','#F2813A',-6,-6)+D('M12,-222H88L112,-142H12Z','#CDEBF7')+clip('M12,-222H88L112,-142H12Z',kisi(H.kaf({s:.44,yas:'yetiskin',yuz:'normal',giysi:'#4F8FCB',bere2:'#D94B45',durus:'oturYan',yon:1},52,-170)))+D('M12,-222H88L112,-142H12Z')+S('M36,-238Q36,-262 52,-262Q68,-262 68,-238Z','#F5C842')+[-160,-90,90].map(a=>H.tek(a,-34,34)).join('')+ln('M130,-56H168',12)+ln('M130,-56H168',7,'#F5C842')+S('M160,-122C206,-116 214,-50 196,0H164C182,-50 178,-90 150,-106Z','#F5B52E',-6,0)+ln('M176,-104C200,-80 200,-40 184,-6',2.4,koy('#F5B52E',.6)));
 q+=S('M978,506C986,470 1000,450 1030,446V512H970Z','#fff',-3,-4,2.4,'#D9E5EE')+[[985,440],[1002,424],[996,456],[1008,408]].map(([x,y])=>O(x,y,6,'#fff',1.8)).join('');
 q+=S('M-5,548Q60,522 140,540T300,534T470,560H560Q640,528 760,540T1025,530V645H-5Z','#fff',-4,-8,2.6,'#D9E5EE')+D('M470,548H600L640,645H430Z','#E4EAEE',2);
 // durak
 q+=RS(660,330,10,266,'#6E767E',2)+RS(634,322,62,56,'#4F8FCB',6)+G(665,350,.36,R(-54,-32,108,56,'#fff',8,0)+[-44,-20,4].map(a=>R(a,-22,20,20,'#4F8FCB',2,0)).join('')+O(-30,26,10,'#fff',0)+O(30,26,10,'#fff',0));
 const f=kisi({x:414,y:612,s:.66,yas:'yetiskin',durus:'yuru',yon:1,stil:'kisa',biyik:1,giysi:'#4B535B',palto:'#6A7F9E',atki:'#D94B45',ayakTip:'bot',yuz:'mutlu',uzak:{gizle:1},yakin:{yer:[10,160],el:'tut',nesne:G(0,4,.9,ln('M-14,8q0,-14 14,-14t14,14',5)+RS(-36,6,72,48,'#8A5A34',4)+R(-7,22,14,10,'#F5C842',2,2))}})+kisi({x:520,y:586,s:.68,durus:'yuru',yon:1,ayak:[[-26,0],[30,-44]],stil:'at',giysi:'#9A78BE',palto:'#9A78BE',bere2:'#F5C842',pon:'#fff',canta:'#D94B45',ayakTip:'bot',yuz:'guler'});
 return[w,h,q+f]};
const otobusIci=(w,h)=>{let q=R(0,0,w,h,'#E4EAEE',0,0)+R(0,0,w,50,'#C9D3DA',0)+R(0,360,w,130,'#B7C4CD',0)+R(0,480,w,h-480,'#6E7983',0)+ln(`M0,520H${w}M0,570H${w}`,2,'#616B74');q+=[20,345,670].map((x,i)=>{const d=rr(x,80,290,220,16);return clip(d,A.sokak({w:290,h:230,zy:210,duzen:1,t:i+1}).replace(/^/,`<g transform="translate(${x},80)">`)+'</g>')+D(d,'none',10)+D(d,'none',5,'#5B6670')}).join('')+ln(`M0,62H${w}`,10)+ln(`M0,62H${w}`,6,'#F5C842')+[120,260,600,740,880].map(x=>ln(`M${x},66V92`,5)+D(`M${x-14},92H${x+14}L${x+18},120H${x-18}Z`,'none',6)+D(`M${x-14},92H${x+14}L${x+18},120H${x-18}Z`,'none',2.6,'#F5C842')).join('');return q};
L['HB.3.3.1_T11_y']=()=>{const w=980,h=640;let q=otobusIci(w,h);
 const kol=(x,f='#C0504A')=>RS(x+4,500,12,60,'#4b535b',2)+RS(x+88,500,12,60,'#4b535b',2)+S(`M${x-34},300Q${x-38},280 ${x-16},280Q${x+4},280 ${x+8},302L${x+22},446H${x-16}Z`,f)+RS(x-16,440,136,46,koy(f,.92),14);
 q+=kol(70)+kisi({x:96,y:560,s:.76,yas:'yetiskin',durus:'oturYan',otur:120,yon:1,stil:'kivir',giysi:'#5AA6A6',altR:'#4B535B',yuz:'normal',don:.9,golge:false,ly:-.1});
 q+=kol(860)+kisi({x:884,y:560,s:.74,yas:'yetiskin',durus:'oturYan',otur:120,yon:1,stil:'uzun',giysi:'#9A78BE',altR:'#5B6670',yuz:'normal',don:.9,golge:false,ly:-.1});
 q+=kol(420);
 q+=kisi({x:318,y:600,s:.86,stil:'orgu',giysi:'#F5C842',palto:'#F5C842',ayakTip:'bot',ayakkabi:'#D94B45',altR:'#4A5B86',yuz:'guler',bakis:[660,200],sag:{hedef:[430,404],el:'avuc',aci:-70}});
 q+=RS(700,66,11,500,'#F5C842',3);
 q+=bastonlu({x:616,y:604,s:.8,yas:'yasli',yon:-1,durus:'ayakta',govde:'yan',eg:8,stil:'kisa',sac:'#C9CDD1',kas:'#aaa',biyik:1,siperli:null,giysi:'#6A7F5E',altR:'#5B6670',yuz:'guler',bakis:[330,300],kep:undefined,kasketK:'#9AA3AA'},{});return[w,h,q]};
L['HB.3.3.1_T12_y']=()=>{const w=980,h=640;let q=A.duvar(w,h,400,'#E3F0F3','#D8DDE0',{desen:'karo',ah:170,zemin:'karo'})+A.pencere(60,60,160,140,{perde:'#8FC7DE'})+A.resim(300,70,110,90,D('M14,-26a28,28 0 1 0 0,52a22,22 0 1 1 0,-52Z','#D93A34',2));
 q+=RS(740,90,200,170,'#fff',4)+ln('M840,90V260')+R(752,102,76,146,'#CFE6F2',2,2)+R(852,102,76,146,'#CFE6F2',2,2)+ln('M752,176H828M852,176H928')+[[764,176],[788,176],[810,176],[866,176],[892,176],[914,176],[764,248],[790,248],[814,248],[868,248],[896,248]].map(([x,y],i)=>RS(x-7,y-30,15,30,['#8A5A34','#5FA552','#4F8FCB','#F5C842','#C0504A'][i%5],3,-2,0,2)+R(x-4,y-38,9,8,'#fff',1,1.8)).join('');
 q+=kisi({x:392,y:560,s:.76,yas:'yetiskin',stil:'kisa',sakal:1,giysi:'#5FA552',altR:'#4B535B',yuz:'mutlu',don:.6,ly:.4})+kisi({x:548,y:556,s:.74,yas:'yetiskin',ortu:'#D9728A',giysi:'#9A78BE',yuz:'guler',don:.35,ly:.5});
 q+=kisi({x:250,y:590,s:.8,stil:'dik',giysi:'#D94B45',kol:'kisa',altR:'#4A5B86',yuz:'guler',bakis:[640,400]});
 const n=parcalar({x:862,y:600,s:.8,yas:'yetiskin',meslek:'hemsire',giysi:'#8CC5E8',altR:'#8CC5E8',durus:'ayakta',govde:'yan',yon:-1,eg:10,stil:'topuz',stetoskop:1,eldiven:'#fff',yuz:'mutlu',goz:'asagi',bakis:[640,400],yakin:{hedef:[728,398],el:'acik',aci:70},uzak:{hedef:[716,384],el:'acik',aci:70}});q+=P(n);
 q+=RS(420,500,420,110,'#EDF2F5',5)+ln('M560,502V608M700,502V608')+[540,580,720].map(x=>O(x,550,4.5,'#8A939B',1.8)).join('')+RS(406,484,448,20,'#C9CDD1',4);
 q+=S('M520,484L536,440H724L740,484Z','#fff')+R(596,456,68,18,'#2f3a48',3)+ln('M600,474V478',0)+S('M470,440C474,410 486,404 510,416Q630,444 750,416C774,404 786,410 790,440Q630,466 470,440Z','#fff',0,-4)+ln('M494,424Q630,450 766,424',2,'#C9D3DA');
 // yatan bebek
 q+=S('M560,424C558,398 584,386 620,388H672C700,390 706,424 690,430Q620,438 560,424Z','#F5E08A')+limb([[688,416],[722,408],[738,420]],19,'#F5E08A')+ES(744,414,9,12,'#F8D3AE')+limb([[606,400],[640,420]],15,'#F5E08A')+O(648,423,8,'#F8D3AE')+ES(536,398,34,31,'#F8D3AE')+E(538,404,5,6,'#222',0)+E(520,404,5,6,'#222',0)+ln('M522,415q8,8 17,0',2.4)+E(548,412,5,3.5,'#F3AF93',0)+E(512,412,5,3.5,'#F3AF93',0)+ln('M528,370q-4,-12 6,-12t4,10',3);
 const gn=nokta({x:862,y:600,s:.8,yas:'yetiskin',durus:'ayakta',yon:-1,eg:10,govde:'yan'}).gogus,sx=824,sy=300;const st='M804,262C800,290 804,322 812,336M846,262C852,290 832,326 814,336V358';return[w,h,q+n.kol+ln(st,7.5)+ln(st,4,'#8A939B')+O(814,362,9,'#C9CDD1',2.4)]};
L['HB.3.3.1_T15_y']=()=>{const w=1000,h=640;let q=A.sokak({w,h,zy:270,duzen:1,t:2});
 q+=[30,500,970].map(x=>A.sokakLamba(x,330,.98)).join('');
 const fl=(x0,x1,y)=>{let r=ln(`M${x0},${y}Q${(x0+x1)/2},${y+50} ${x1},${y}`,3);for(let i=1;i<11;i++){const t=i/11,x=x0+(x1-x0)*t,yy=y+100*t*(1-t);r+=D(`M${x-13},${yy}H${x+13}L${x},${yy+28}Z`,i%2?'#E30A17':'#fff',2)}return r};q+=fl(36,494,66)+fl(506,964,66);
 // bando
 const bn=(x,y,st,dv)=>{const o={x,y,s:.36,yas:'cocuk',stil:st,giysi:'#C0303A',altR:'#fff',yuz:'mutlu',don:.3,sol:{hedef:[x-20,y-66],el:'tut'},sag:{hedef:[x+20,y-66],el:'tut'}};return kisi(o)+RS(x-19,y-64,38,32,'#fff',3,0,0,2)+R(x-19,y-64,38,7,'#E30A17',1,1.8)+R(x-19,y-39,38,7,'#E30A17',1,1.8)+ln(`M${x-19},${y-57}l10,18l9,-18l9,18l10,-18`,1.6)+ln(`M${x-22},${y-72}L${x-4},${y-66}M${x+22},${y-72}L${x+4},${y-66}`,3.4,'#8A5A34')};
 q+=R(-5,330,1010,64,'#9AA0A5',0,2)+R(-5,322,1010,10,'#EDEAE3',0,2);q+=bn(90,376,'kisa')+bn(160,380,'at')+bn(230,376,'kivir');
 const ogr=[390,452,514,576,638,700,762,824];const st=['kisa','orgu','dik','kut','kivir','at','kisa','kuyruk'];q+=ogr.map((x,i)=>kisi({x,y:378+(i%2)*4,s:.36,durus:'yuru',yon:1,stil:st[i],giysi:'#fff',altR:'#3C4654',yuz:'mutlu',...(i<3?{uzak:{gizle:1},yakin:{gizle:1}}:{})})).join('');
 // büyük bayrak: ilk üç öğrencinin önünde taşınır (yukarıda)
 const BB=(x,y,g,y2)=>ln(`M${x},${y2}V${y-10}M${x+g*1.5},${y2}V${y-10}`,7)+ln(`M${x},${y2}V${y-10}M${x+g*1.5},${y2}V${y-10}`,3.6,'#D9A265')+H.bayrak(x,y,g)+O(x,y2-22,6.5,'#F8D3AE',1.8)+O(x+g*1.5,y2-22,6.5,'#F8D3AE',1.8);q+=BB(416,176,92,352)+BB(742,184,72,352);
 // ön: seyirciler (arkadan)
 const el=(x,y,g)=>ln(`M${x},${y+12}V${y-60}`,5)+ln(`M${x},${y+12}V${y-60}`,2.4,'#D9A265')+H.bayrak(x+2,y-60,g);
 const yan=(o,hx,hy,g=30)=>kisi({...o,sag:{hedef:[hx,hy],el:'tut',aci:180}})+el(hx,hy-6,g);
 q+=yan({x:66,y:606,s:.62,yas:'yetiskin',arkadan:1,stil:'kisa',giysi:'#8E5A6E',altR:'#4B535B'},128,352)+yan({x:176,y:626,s:.62,arkadan:1,stil:'kivir',giysi:'#5AA6A6'},232,428)+yan({x:872,y:606,s:.62,yas:'yetiskin',arkadan:1,ortu:'#4F8FCB',giysi:'#5FA552',alt:'etek',altR:'#4B535B'},936,350);
 q+=yan({x:352,y:628,s:.76,yas:'yetiskin',stil:'uzun',giysi:'#9A78BE',alt:'etek',altR:'#4B535B',yuz:'guler',don:.4},436,404,34)+yan({x:520,y:632,s:.8,stil:'orgu',sac:'#7B4B2C',giysi:'#fff',alt:'etek',altR:'#E30A17',yuz:'guler',don:.1},590,392,34)+yan({x:696,y:628,s:.76,yas:'yetiskin',stil:'kisa',biyik:1,giysi:'#4F8FCB',altR:'#6A5A4A',yuz:'guler',don:-.4},786,404,34);return[w,h,q]};
L['HB.3.3.1_T18_y']=()=>{const w=900,h=700;let q=R(0,0,w,h,'#26365C',0,0)+[...Array(34)].map((_,i)=>O((i*137%97)/97*w,(i*71%83)/83*420,2,'#fff',0)).join('')+D('M838,40a40,40 0 1 0 34,60a34,34 0 1 1 -34,-60Z','#FBE9A8')+A.cam(40,660,1.6,'#1F3B3A')+A.cam(860,664,1.5,'#1F3B3A')+R(-5,650,910,60,'#33524A',0);
 q+=RS(96,30,708,640,'#A9654A',2,-10,0)+RS(82,14,736,24,'#5B4038',3);const X=122,W=656;
 // üst daire
 const ust=clip(rr(X,56,W,276,1),`<g transform="translate(${X},56)">`+A.duvar(W,276,190,'#FCE2CC','#C99560',{desen:'cizgi',zemin:'tahta'})+A.resim(440,30,90,70,D('M-60,24C-30,-14 -6,0 10,14Q34,-6 70,24V60H-60Z','#8CC56C',2))+ln('M200,0V26',4)+S('M168,54Q172,26 200,24Q228,26 232,54Z','#F5C842')+O(200,58,9,'#FBE9A8')+A.kanepe(470,236,300,'#5AA6A6')+'</g>');
 q+=ust+kisi({x:534,y:318,s:.46,yas:'yetiskin',durus:'otur',stil:'kisa',biyik:1,giysi:'#4F8FCB',altR:'#4B535B',yuz:'normal',don:-.4})+kisi({x:650,y:318,s:.46,yas:'yetiskin',durus:'otur',stil:'uzun',giysi:'#D9728A',altR:'#6A5A7E',yuz:'normal',don:-.4});
 const ba=(x,y,r)=>O(x,y,r,'#EE8F3F')+ln(`M${x-r},${y}H${x+r}M${x},${y-r}V${y+r}M${x-r*.7},${y-r*.7}Q${x-r*.1},${y} ${x-r*.7},${y+r*.7}M${x+r*.7},${y-r*.7}Q${x+r*.1},${y} ${x+r*.7},${y+r*.7}`,2);
 q+=kisi({x:252,y:320,s:.56,stil:'dik',giysi:'#fff',cizgi:'#4F8FCB',altR:'#8FB4D9',ayakTip:'terlik',yuz:'guler',don:.4,sag:{hedef:[312,220],el:'acik',aci:-20}})+ba(328,302,18)+ln('M328,238v32M314,246v18M342,246v18M296,318l-14,6M360,318l14,6',3);
 q+=D(rr(X,56,W,276,1),'none',4)+RS(96,334,708,26,'#7B4B3A',0,0,-4)+ln('M300,372l-8,16M328,370v20M356,372l8,16',3.4,'#fff').replace(/.*/,'');
 // alt daire
 q+=clip(rr(X,362,W,290,1),`<g transform="translate(${X},362)">`+A.duvar(W,290,200,'#8F9BC0','#7E6A66',{desen:'nokta',zemin:'tahta'})+A.pencere(40,40,110,90,{dis:'gece'})+A.resim(510,40,80,64,O(0,0,18,'#F29BB2',2))+'</g>')+ln('M286,378l-10,16M328,374v20M370,378l10,16',4,'#F5E08A');
 const nx={x:450,y:640,s:.56,yas:'yasli',yon:1,stil:'topuz',sac:'#C9CDD1',giysi:'#F1E3C2',puan:'#D9728A',yuz:'zor',goz:'acik',ly:-1};
 q+='<!--N-->';L._n=nx;q+=yatakta({...nx,x:480,y:640,s:.5,yakin:{hedef:[372,452],el:'acik',aci:150},bakis:[430,340],egBas:-10},{gorunum:'otur',battaniye:'#5AA6A6'}).replace('','');q+=D(rr(X,362,W,290,1),'none',4)+R(96,652,708,18,'#7B4B3A',0);return[w,h,q]};
delete L._n;
const dom=(x,y,r=8)=>O(x,y,r,'#D94B45',2)+ln(`M${x-4},${y-r+1}l4,3l4,-3`,2,'#3E7A35');
L['HB.3.3.1_T19_y']=()=>{const w=1000,h=640;let q=R(0,0,w,h,'#CDEBFA',0,0)+A.gunes(910,70,30)+A.bulut(300,60,1)+A.tepe(w,190,h,'#93C98A',34)+[[90,'#F8E3B4'],[180,'#DCEBF5'],[600,'#F0C5A8']].map(([x,d])=>A.ev(x,206,70,44,{duv:d})).join('')+A.agac(260,214,.5)+A.agac(700,214,.55)+D('M-5,206H1005V645H-5Z','#B08A5E');
 const fide=(x,y,s)=>G(x,y,s,go(0,0,30,5)+ln('M0,0V-74',6,'#8A5A34')+S(scal([[-28,-6],[-40,-24],[-38,-48],[-22,-68],[0,-78],[22,-68],[38,-48],[40,-24],[28,-6],[0,0]],14),'#5FA552',-5,-5)+[[-20,-30],[10,-22],[22,-46],[-8,-52],[-2,-12],[-26,-50]].map(a=>dom(...a,7.5)).join(''));
 q+=[240,300].map((y,i)=>ln(`M0,${y+4}H1000`,2.4,'#8A6A44')+[...Array(12)].map((_,j)=>fide(30+j*86+(i%2)*40,y,.62+i*.14)).join('')).join('')+ln('M0,390H640M0,500H560',2.6,'#8A6A44')+[60,330,470].map(x=>fide(x,410,1.1)).join('')+[80].map(x=>fide(x,540,1.3)).join('');
 const kasa=(x,y,s,dolu=1)=>G(x,y,s,(dolu?[[-44,-46],[-20,-50],[4,-48],[28,-50],[46,-46],[-32,-58],[-8,-62],[16,-60],[36,-58]].map(a=>dom(...a,13)).join(''):'')+RS(-64,-44,128,18,'#D9A265',1)+RS(-64,-22,128,20,'#D9A265',1)+RS(-64,-48,12,48,'#B97F48',1)+RS(52,-48,12,48,'#B97F48',1));
 q+=kisi({x:200,y:470,s:.62,yas:'yetiskin',durus:'bukul',yon:-1,eg:22,meslek:undefined,yazma:'#F5C842',giysi:'#4F8FCB',alt:'salvar',altR:'#C0504A',yuz:'mutlu',goz:'asagi',yakin:{hedef:[106,372],el:'tut',nesne:dom(0,6,10)},uzak:{gizle:1}});
 q+=kisi({x:388,y:452,s:.6,yas:'yetiskin',durus:'bukul',yon:-1,eg:22,kasketK:'#8A7A5E',stil:'kisa',biyik:1,giysi:'#5FA552',altR:'#6A5A4A',yuz:'mutlu',goz:'asagi',yakin:{hedef:[336,366],el:'tut',nesne:dom(0,6,10)},uzak:{gizle:1}});
 q+=kisi({x:232,y:606,s:.68,yas:'yetiskin',durus:'topuk',yon:-1,ortu:'#D9728A',giysi:'#9A78BE',altR:'#4B6A8E',alt:'salvar',yuz:'guler',yakin:{hedef:[142,494],el:'tut',nesne:dom(0,6,11)},uzak:{gizle:1}})+kasa(330,606,.86);
 // römork
 q+=go(862,440,110)+H.tek(820,424,26)+H.tek(906,424,26)+[[800,344],[830,336],[860,340],[890,336],[920,344],[846,326],[876,326]].map(a=>dom(...a,13)).join('')+RS(766,344,190,68,'#4F8FCB',2)+ln('M766,366H956M766,390H956',2,'#33638f')+ln('M766,404L712,424',9)+ln('M766,404L712,424',5,'#5B6670');
 // iki adam kasa taşıyor
 const m={s:.68,yas:'yetiskin',durus:'yuru'};q+=(()=>{const a=parcalar({...m,x:474,y:596,yon:1,stil:'kisa',kasketK:'#6A5A4A',giysi:'#EE8F3F',altR:'#4B535B',yuz:'mutlu',yakin:{hedef:[546,448],el:'kavra',aci:-60},uzak:{gizle:1}}),b=parcalar({...m,x:686,y:600,yon:-1,durus:'yuru',stil:'kisa',biyik:1,kasketK:'#9AA3AA',giysi:'#5AA6A6',altR:'#6A5A4A',yuz:'guler',yakin:{hedef:[620,448],el:'kavra',aci:60},uzak:{gizle:1}});return P(a)+P(b)+kasa(583,470,.62*1)+a.kol+b.kol})();
 // hasta amca
 q+=D('M752,645Q780,520 1005,500V645Z','#A5D286',2.2)+A.sanOn(890,618,1.0);const a={x:890,y:624,s:.7,yas:'yasli',durus:'otur',otur:118,sac:'#C9CDD1',kas:'#aaa',stil:'kisa',biyik:1,kasketK:'#8A7A5E',giysi:'#F1E3C2',altR:'#5B6670',yuz:'mutlu',don:-.6,sag:{yer:[-34,52],el:'acik',aci:100},dirsek:'asagi'};const pa=parcalar(a),g=nokta(a);const X=g.gogus[0],Y=g.omuzSol[1];q+=pa.arka+pa.govde+pa.bas+pa.kol+S(`M${X-22},${Y-16}C${X-60},${Y-14} ${X-66},${Y+30} ${X-62},${Y+120}L${X-34},${Y+124}C${X-38},${Y+70} ${X-34},${Y+20} ${X-14},${Y-2}ZM${X+22},${Y-16}C${X+60},${Y-14} ${X+66},${Y+30} ${X+62},${Y+120}L${X+34},${Y+124}C${X+38},${Y+70} ${X+34},${Y+20} ${X+14},${Y-2}Z`,'#C0504A',-4,-3)+ln(`M${X-58},${Y+96}l24,2M${X-60},${Y+84}l24,2M${X+58},${Y+96}l-24,2M${X+60},${Y+84}l-24,2`,3,'#F5C842');return[w,h,q]};
L['HB.3.3.1_T24_y']=()=>{const w=980,h=640;let q=A.duvar(w,h,400,'#F3E3C6','#B07F50',{desen:'badana',zemin:'tahta'})+A.pencere(40,70,130,130,{perde:'#D94B45'})+ln('M0,20H980',0)+RS(-5,-5,990,26,'#8A5A34',0)+[120,330,560,790].map(x=>RS(x,18,26,16,'#6b4526',0)).join('');
 // tezgâh
 const x0=300,x1=690;q+=RS(x0-26,60,28,500,'#A8733F',3)+RS(x1-2,60,28,500,'#A8733F',3)+RS(x0-50,556,76,22,'#8A5A34',3)+RS(x1-26,556,76,22,'#8A5A34',3)+RS(x0-40,86,x1-x0+80,30,'#C08A50',12)+RS(x0-40,506,x1-x0+80,30,'#C08A50',12);
 q+=R(x0+22,116,x1-x0-44,390,'#FBF3E0',0,2)+ln([...Array(43)].map((_,i)=>`M${x0+26+i*8},116V506`).join(''),1.6,'#C9B78F');
 // kilim alt yarı
 const kx=x0+22,kw=x1-x0-44,ky=318;const kd=`M${kx},${ky}H${kx+kw}V506H${kx}Z`;const el4=(cx,cy,a,b,f)=>D(`M${cx-a},${cy}L${cx},${cy-b}L${cx+a},${cy}L${cx},${cy+b}Z`,f,2);let kl=D(kd,'#C0303A',0)+R(kx,ky,kw,24,'#2F5F8F',0,2)+[...Array(12)].map((_,i)=>D(`M${kx+i*30},${ky+24}l15,-20l15,20Z`,'#F5C842',1.6)).join('')+R(kx,472,kw,34,'#2F5F8F',0,2)+[...Array(12)].map((_,i)=>D(`M${kx+i*30},474l15,26l15,-26Z`,'#F1E3C2',1.6)).join('')+[0,1,2].map(i=>el4(kx+58+i*116,407,52,54,'#F1E3C2')+el4(kx+58+i*116,407,36,38,'#2F5F8F')+el4(kx+58+i*116,407,18,20,'#F5C842')).join('')+[0,1,2,3].map(i=>el4(kx+i*116,366,18,18,'#5FA552')+el4(kx+i*116,448,18,18,'#5FA552')).join('');q+=clip(kd,kl)+D(kd);
 q+=RS(x0+6,ky-14,x1-x0-12,12,'#D9A265',4);
 // sepet yün
 const yum=(x,y,r,f)=>ES(x,y,r,r,f)+ln(`M${x-r*.8},${y-r*.4}Q${x},${y-r*.3} ${x+r*.7},${y+r*.6}M${x-r},${y+r*.1}Q${x-r*.1},${y+r*.1} ${x+r*.3},${y+r*.9}M${x-r*.2},${y-r}Q${x+r*.6},${y-r*.5} ${x+r},${y+r*.1}`,2,koy(f,.65));q+=go(120,600,90)+yum(82,528,28,'#D94B45')+yum(134,518,30,'#4F8FCB')+yum(172,534,24,'#F5C842')+S('M40,536H200L186,602H54Z','#C98F4E')+ln('M44,556H196M48,578H192M70,538l6,62M100,538l3,62M134,538l-3,62M166,538l-5,62',2,'#8A5A34');
 // nine + kız (yandan, tezgâha dönük sağdan)
 const nn=(o)=>o;const tab=(x,ww)=>go(x,600,ww/2+6)+RS(x-ww/2,520,ww,16,'#B97F48',3)+RS(x-ww/2+8,536,12,62,'#8A5A34',1)+RS(x+ww/2-20,536,12,62,'#8A5A34',1);
 q+=tab(900,96);const N=parcalar({x:900,y:604,s:.84,yas:'yasli',durus:'oturYan',yon:-1,otur:98,ortu:'#fff',giysi:'#9A78BE',yelek:undefined,alt:'salvar',altR:'#4B6A8E',ayakTip:'terlik',yuz:'mutlu',goz:'asagi',eg:12,yakin:{hedef:[668,356],el:'kavra',aci:90},uzak:{gizle:1},golge:false});
 const E1=parcalar({x:752,y:612,s:.76,durus:'ayakta',govde:'yan',yon:-1,stil:'orgu',sac:'#7B4B2C',giysi:'#F5C842',altR:'#5AA6A6',yuz:'guler',bakis:[620,340],yakin:{hedef:[646,342],el:'tut',aci:90},uzak:{hedef:[614,326],el:'tut',aci:90}});
 q+=N.arka+N.govde+N.bas+N.kol+E1.arka+E1.govde+E1.bas+ln('M636,340C590,322 540,336 480,310L420,312',6)+ln('M636,340C590,322 540,336 480,310L420,312',3.2,'#D94B45')+E1.kol;return[w,h,q]};
L['HB.3.3.1_T28_y']=()=>{const w=980,h=640;let q=karli(w,h,300)+A.cam(490,320,1.5,'#5E927E')+D('M-5,330Q300,316 985,332V645H-5Z','#F7FAFC');
 const ev=(x,d,c)=>RS(x-180,140,360,250,d,0,-22,0)+S(`M${x-214},148L${x-130},40H${x+130}L${x+214},148Z`,'#FAFCFD',-6,-6,2.6,'#DCE6EE')+ln([0,1,2,3,4,5,6,7,8].map(i=>`M${x-190+i*46},148v${8+i%3*8}`).join(''),6,'#fff')+RS(x+80,24,36,60,'#A9654A',0)+RS(x+78,16,40,14,'#fff',4);
 q+=ev(220,'#F0C98C')+ev(730,'#BFD8CE');
 const kap=(x,f)=>RS(x-44,222,88,168,f,2)+R(x-30,238,60,54,koy(f,.88),2,2)+O(x+30,314,5,'#F5C842',2)+D(`M${x-60},390H${x+60}L${x+72},410H${x-72}Z`,'#C9CDD1')+D(`M${x-72},410H${x+72}V426H${x-72}Z`,'#A9B1B8')+D(`M${x-84},426H${x+84}L${x+92},444H${x-92}Z`,'#C9CDD1');
 q+=kap(290,'#8E5A34')+A.pencere(80,200,100,100,{perde:'#4F8FCB'})+D('M206,444H376L450,645H150Z','#B9B2A6')+ln('M190,500H392M172,560H416',2,'#99917F')+S('M20,470Q90,430 196,458L150,600Q60,610 10,560Z','#fff',-4,-6,2.4,'#D9E5EE');
 q+=kap(670,'#C0504A');
 // pencere nine
 const wn=[770,190,120,130];q+=R(wn[0]-10,wn[1]-10,wn[2]+20,wn[3]+20,'#fff',3)+R(...wn,'#FBEBCB',0);const pr=rr(...wn,1);q+=clip(pr,kisi({...H.kaf({s:.58,yas:'yasli',stil:'topuz',sac:'#C9CDD1',gozluk:1,giysi:'#9A78BE',yuz:'guler',bakis:[600,500],don:-.5,ly:.3},824,248)})+ln('M882,320V262q0,-14 -14,-14t-14,12',10)+ln('M882,320V262q0,-14 -14,-14t-14,12',5.5,'#9A6A3C'))+D(pr)+RS(wn[0]-18,wn[1]+wn[3]+8,wn[2]+36,14,'#fff',3);
 // merdiven karı ve kürekler
 q+=S('M596,404Q630,384 676,398L690,446H586Z','#fff',-3,-5,2.4,'#D9E5EE')+S('M812,470Q880,420 985,450V600Q880,620 820,560Z','#fff',-4,-6,2.4,'#D9E5EE')+D('M690,446L760,446L800,645H610Z','#CFC9BE',2);
 const kur=(x0,y0,x1,y1,f)=>ln(`M${x0},${y0}L${x1},${y1}`,10)+ln(`M${x0},${y0}L${x1},${y1}`,5.5,'#C98F52');
 const fx=560;q+=kur(520,372,622,440)+rot(24,S('M-6,-22H44Q52,0 44,22H-6Z','#4F8FCB')+S('M4,-18Q16,-46 42,-22Z','#fff',-2,-3,2.2,'#D9E5EE'),622,442);
 q+=kisi({x:470,y:590,s:.78,yas:'yetiskin',durus:'bukul',yon:1,eg:14,stil:'kisa',biyik:1,bere2:'#4B535B',giysi:'#6A7F9E',atki:'#D94B45',altR:'#4B535B',ayakTip:'bot',eldiven:'#3C4654',yuz:'mutlu',yakin:{hedef:[578,410],el:'tut',aci:-40},uzak:{hedef:[534,382],el:'tut',aci:-40}});
 q+=kur(806,470,728,556)+rot(132,S('M-6,-18H36Q42,0 36,18H-6Z','#D94B45')+S('M2,16Q18,40 34,16Z','#fff',-2,-3,2.2,'#D9E5EE'),728,556);
 q+=kisi({x:868,y:632,s:.66,durus:'bukul',yon:-1,eg:14,stil:'kisa',bere2:'#F5C842',pon:'#fff',giysi:'#5FA552',palto:undefined,atki:'#fff',altR:'#4A5B86',ayakTip:'bot',eldiven:'#D94B45',yuz:'guler',yakin:{hedef:[772,508],el:'tut',aci:40},uzak:{hedef:[796,481],el:'tut',aci:40}});return[w,h,q]};


const kuk=(x,y,s,f,y2,yon=1)=>G(x,y,s,`<g transform="scale(${yon},1)">`+S('M-16,0L-20,-44Q0,-58 20,-44L16,0Z',f,-3,-3)+ln('M-10,0l-4,30M10,0l6,30',9)+ln('M-10,0l-4,30M10,0l6,30',5,'#F5C842')+D('M-20,30h14v8h-20zM10,30h20v8h-20z','#8A5A34',2)+ln('M14,-38L40,-52',9)+ln('M14,-38L40,-52',5,f)+S('M-14,-54Q-18,-84 2,-86Q18,-86 16,-72L22,-66L15,-62Q12,-50 -2,-50Z','#F0C49A')+O(8,-72,2.4,'#222',0)+D('M2,-62Q10,-46 16,-60Z','#3b2a22',1.6)+D('M-18,-80Q-16,-108 4,-108Q20,-104 18,-82Z','#D94B45')+ln('M-20,-82H20',6)+ln('M-20,-82H20',3,'#fff')+'</g>');
const cub=(x0,y0,x1,y1)=>ln(`M${x0},${y0}L${x1},${y1}`,6)+ln(`M${x0},${y0}L${x1},${y1}`,3,'#D9A265');
const perde=(x,y,w,h,f)=>RS(x-14,y-14,w+28,h+28,f,4)+R(x,y,w,h,'#FFFBE8',2)+D(`M${x+w*.5},${y+h}m-${w*.42},0a${w*.42},${h*.8} 0 0 1 ${w*.84},0Z`,'#FFF0B8',0);
L['HB.3.3.1_T33_y']=()=>{
 const kiz={stil:'orgu',sac:'#7B4B2C',giysi:'#F29BB2',altR:'#4A5B86',yuz:'guler'};
 const a=(w,h)=>{let q=A.duvar(w,h,250,'#DDEFF2','#D8C39A',{zemin:'tahta'})+RS(18,26,94,58,'#2F6B55',4)+ln('M30,70h30',3,'#fff')+A.raf(w-86,250,74,170,3,{t:2});
  q+=perde(56,112,150,130,'#D94B45')+RS(40,256,182,100,'#C0504A',3)+cub(172,206,236,222)+kuk(136,216,.78,'#4F8FCB')+kisi({...kiz,x:276,y:396,s:.6,yon:-1,sol:{hedef:[238,222],el:'tut'}});
  return q+[[52,'dik','#5FA552'],[134,'kuyruk','#F5C842'],[216,'kivir','#4F8FCB']].map(([x,st,f])=>go(x,h-20,34)+kisi({x,y:h-22,s:.56,durus:'bagdas',arkadan:1,stil:st,giysi:f,altR:'#5B6670',golge:false})).join('')};
 const b=(w,h)=>{let q=A.duvar(w,h,270,'#E3C79A','#94693F',{desen:'badana',zemin:'tahta'})+RS(-5,-5,w+10,22,'#6b4526',0)+[40,150,260].map(x=>RS(x,14,18,14,'#543620',0)).join('')+D('M-5,440L60,400H290L355,460V480H-5Z','#B5563C')+ln('M10,440H330',4,'#F1E3C2');
  q+=perde(86,64,164,116,'#8A5A34')+RS(20,210,54,8,'#6b4526',1);
  // gaz lambası
  q+=G(47,210,.8,S('M-20,0Q-24,-22 -8,-26H8Q24,-22 20,0Z','#C98F2E')+S('M-12,-28C-26,-50 -10,-62 -9,-84H9C10,-62 26,-50 12,-28Z','#FFF3C4')+D('M0,-34C-9,-44 -2,-52 0,-62C5,-52 9,-44 0,-34Z','#F2813A',1.6)+R(-13,-32,26,6,'#8A5A34',2,2));
  q+=cub(188,272,176,150)+kuk(168,160,.7,'#5FA552');
  q+=kisi({x:104,y:446,s:.62,yas:'yetiskin',durus:'topuk',yon:1,stil:'kisa',biyik:1,fes:undefined,giysi:'#F1E3C2',yelek:'#6b4526',altR:'#4B535B',yuz:'mutlu',yakin:{hedef:[184,264],el:'kavra',aci:0},uzak:{gizle:1}});
  return q+kisi({x:254,y:446,s:.58,durus:'ayakta',govde:'yan',yon:-1,stil:'kisa',siperli:undefined,giysi:'#fff',yelek:'#8E3B3B',alt:'salvar',altR:'#5B6B8E',yuz:'guler',yakin:{hedef:[187,242],el:'tut',aci:60},uzak:{gizle:1}})};
 const c=(w,h)=>{let q=A.duvar(w,h,270,'#DDE6F3','#C99560',{zemin:'tahta'})+RS(8,56,70,44,'#fff',2)+clip(rr(8,56,70,44,2),D('M8,100L30,70L48,88L62,76L78,100Z','#8CC56C',2))+D(rr(8,56,70,44,2))+E(w/2,430,150,34,'#8FC7DE')+ln('M30,0V20',0);
  q+=RS(272,170,10,140,'#6E767E',2)+S('M250,176L262,136H294L306,176Z','#F5C842')+RS(258,306,40,10,'#6E767E',3)+RS(-14,270,60,84,'#5AA6A6',12)+RS(-28,300,82,46,'#6BB5B5',12);
  q+=perde(92,64,150,116,'#4F8FCB')+cub(170,272,156,150)+kuk(150,160,.7,'#D9728A');
  q+=kisi({x:248,y:446,s:.62,yas:'yetiskin',durus:'topuk',yon:-1,stil:'kisa',gozluk:1,giysi:'#4F8FCB',altR:'#5B6670',yuz:'mutlu',yakin:{hedef:[170,264],el:'kavra',aci:0},uzak:{gizle:1}});
  return q+kisi({...kiz,x:100,y:446,s:.58,durus:'ayakta',govde:'yan',yon:1,yakin:{hedef:[166,240],el:'tut',aci:-60},uzak:{gizle:1}})};
 return H.pan(3,1060,540,[a,b,c],['1. resim','2. resim','3. resim'])};
L['HB.3.3.1_T42_y']=()=>{
 const sal=(x,y,k)=>{const c='#4F8FCB';let q=ln(`M${x-90},${y}L${x-66},${y-170}L${x-42},${y}M${x+42},${y}L${x+66},${y-170}L${x+90},${y}`,10)+ln(`M${x-90},${y}L${x-66},${y-170}L${x-42},${y}M${x+42},${y}L${x+66},${y-170}L${x+90},${y}`,6,c)+RS(x-76,y-178,152,11,c,4);
  const z=(a,b)=>ln(`M${a},${y-168}V${b}`,3);
  q+=z(x-48,y-52)+z(x-14,y-52)+RS(x-54,y-54,46,9,'#D94B45',3);
  if(k)q+=z(x+14,y-60)+rot(66,RS(-3,-5,46,9,'#D94B45',3),x+14,y-60)+ln(`M${x+48},${y-168}v26l5,10`,3);else q+=z(x+14,y-52)+z(x+48,y-52)+RS(x+8,y-54,46,9,'#D94B45',3);return q};
 const bank=(x,y)=>RS(x-62,y-62,124,14,'#C98F4E',3)+RS(x-62,y-44,124,14,'#C98F4E',3);
 const bOn=(x,y)=>RS(x-68,y-28,136,13,'#C98F4E',3)+RS(x-56,y-15,10,24,'#5B6670',1)+RS(x+46,y-15,10,24,'#5B6670',1);
 const cic=(x,y,f,k)=>k?ln(`M${x},${y}q2,-20 12,-22`,3,'#9A7B45')+E(x+13,y-18,5,6,'#8A6A3C',1.8)+ln(`M${x},${y-6}l-8,2`,3,'#9A7B45'):ln(`M${x},${y}v-20`,3,'#3E7A35')+[0,72,144,216,288].map(a=>O(x+6*Math.cos(a*Math.PI/180),y-25+6*Math.sin(a*Math.PI/180),5,f,1.6)).join('')+O(x,y-25,4,'#F5C842',1.4);
 const park=k=>(w,h)=>{const ot=k?'#C2BE7E':'#A5D286';let q=R(0,0,w,h,k?'#D5DEE3':'#CDEBFA',0,0)+(k?A.bulut(120,60,.8)+A.bulut(400,50,.7):A.gunes(60,56,24)+A.bulut(400,56,.8))+A.tepe(w,170,h,k?'#B3B27C':'#93C98A',20)+A.agac(40,200,.6)+A.agac(262,190,.5)+A.agac(470,200,.62)+R(-5,196,w+10,h,ot,0)+D(`M-5,300Q250,270 ${w+5},306V350Q250,316 -5,344Z`,k?'#CDBB92':'#EAD3A0',2);
  q+=sal(94,286,k)+H.kaydirak(275,288,.55)+bank(434,262)+(k?bOn(434,262):kisi({x:404,y:274,s:.38,yas:'yetiskin',durus:'otur',otur:66,ortu:'#D9728A',giysi:'#5AA6A6',altR:'#4B535B',golge:false})+kisi({x:464,y:274,s:.38,yas:'yetiskin',durus:'otur',otur:66,stil:'kisa',biyik:1,giysi:'#EE8F3F',altR:'#5B6670',golge:false})+'');
  q+=bank(90,462)+bOn(90,462);
  [200,222,244,470,490,20,180].forEach((x,i)=>q+=cic(x,[392,400,390,384,396,350,476][i],['#D94B45','#fff','#9A78BE'][i%3],k));
  if(!k){q+=kisi({x:62,y:478,s:.44,yas:'yetiskin',durus:'otur',stil:'uzun',giysi:'#9A78BE',altR:'#4A5B86',yuz:'guler',golge:false})+kisi({x:122,y:478,s:.44,yas:'yetiskin',durus:'otur',stil:'kisa',sakal:1,giysi:'#4F8FCB',altR:'#4B535B',yuz:'mutlu',golge:false});
   q+=kisi({x:290,y:462,s:.54,durus:'kos',yon:1,stil:'orgu',giysi:'#F5C842',altR:'#4A5B86',yuz:'guler'})+kisi({x:438,y:466,s:.54,stil:'dik',giysi:'#D94B45',kol:'kisa',altR:'#5FA552',yuz:'guler',don:-.5})+H.top(368,450,17)}
  else{const sise=(x,y,a,f)=>rot(a,S('M-9,0V-28Q-9,-36 -4,-40V-50H4V-40Q9,-36 9,-28V0Z',f,-3,0)+R(-5,-56,10,8,'#D94B45',1,2)+R(-9,-26,18,12,'#fff',0,1.8),x,y);
   const kg=(x,y,s,f)=>G(x,y,s,S('M-18,0L-24,-14L-10,-26L4,-20L18,-26L24,-8L14,2Z',f)+ln('M-12,-10L2,-14L12,-6',2));
   q+=sise(250,430,78,'#8CC5E8')+sise(420,470,-70,'#7DBE8A')+sise(330,380,96,'#8CC5E8')+sise(180,440,84,'#7DBE8A')+sise(150,300,-80,'#8CC5E8')+kg(300,474,1,'#fff')+kg(390,410,1,'#F1E3C2')+kg(210,330,.8,'#fff')+kg(60,350,.9,'#F5C842')+kg(330,310,.7,'#F1E3C2')+kg(470,450,.9,'#fff')+G(360,440,1,S('M-10,0L-13,-26H13L10,0Z','#fff')+R(-15,-30,30,6,'#D94B45',2,2))+G(230,300,.8,rot(80,S('M-10,0L-13,-26H13L10,0Z','#F5C842')))}
  return q};
 return H.pan(2,1040,560,[park(0),park(1)],['1. resim','2. resim'])};
L['HB.3.3.1_T45_y']=()=>{const w=1000,h=640;let q=A.duvar(w,h,410,'#F6EAD2','#B98552',{zemin:'tahta'})+[10,262,514,766].map((x,i)=>A.raf(x,420,224,392,5,{t:i+2})).join('');
 q+=kisi({x:654,y:520,s:.78,yas:'yetiskin',stil:'topuz',sac:'#7B4B2C',gozluk:1,giysi:'#5AA6A6',yelek:undefined,yuz:'guler',don:-.5,bakis:[430,330],sol:{hedef:[588,374],el:'acik',aci:90}});
 q+=RS(500,412,330,200,'#C98F4E',4)+ln('M520,440H810V590H520Z',2.4,'#8A5A34')+RS(484,394,362,24,'#B97F48',4);
 const kt=(x,y,ww,f)=>RS(x,y,ww,17,f,3)+R(x+ww-8,y+4,8,9,'#fff',0,1.8);
 q+=RS(748,366,70,28,'#5B6670',4)+R(756,352,54,16,'#fff',2,2);
 const p=kisi({x:104,y:602,s:.8,yas:'yetiskin',stil:'kisa',biyik:1,giysi:'#4F8FCB',altR:'#4B535B',yuz:'mutlu',don:.5})+kisi({x:232,y:606,s:.77,yas:'yetiskin',ortu:'#F2B84B',giysi:'#8E5A6E',alt:'etek',altR:'#4B535B',yuz:'mutlu',don:.5});
 const c=parcalar({x:380,y:612,s:.84,durus:'ayakta',govde:'yan',yon:1,stil:'dik',giysi:'#D94B45',altR:'#4A5B86',yuz:'guler',bakis:[650,240],yakin:{hedef:[472,398],el:'avuc',aci:-90},uzak:{hedef:[500,398],el:'avuc',aci:-90}});
 q+=p+c.arka+c.govde+c.bas+kt(462,372,96,'#5FA552')+kt(468,355,88,'#F5C842')+kt(464,338,94,'#4F8FCB')+c.kol;
 q+=kisi({x:914,y:612,s:.82,stil:'orgu',giysi:'#9A78BE',alt:'etek',altR:'#F29BB2',yuz:'guler',don:-.6,bakis:[520,350]});return[w,h,q]};
module.exports=L;
