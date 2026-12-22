const{A,H,Q}=require('./h.js');const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,kucakta,bebek,bisiklet,elele,ver,yatakta}=Q;const go=H.go;const L={};
const okur=(o,f,k={})=>{const s=o.s,ko=o.kx||0,h=[o.x+ko,o.y-(o.ky||190)*s];const p=parcalar({yuz:'normal',goz:'asagi',ly:.6,durus:'otur',...o,sol:{hedef:[h[0]-50*s,h[1]+22*s],el:'kavra',aci:0},sag:{hedef:[h[0]+50*s,h[1]+22*s],el:'kavra',aci:0},dirsek:'asagi'});return{p,b:H.kitapAcik(h[0],h[1],s*(k.b||1),f)}};
L['HB.3.3.1_O15_y']=()=>{const w=980,h=640;let q=A.oda({w,h,duzen:1,renk:'seftali',dis:'gece',perde:'#5A6A9A',yok:['resim','saksi'],desen:'nokta'});
 q+=RS(420,90,240,140,'#3b4248',6)+R(430,100,220,116,'#15181c',2)+ln('M446,150l34,-34M446,178l60,-60',3,'#3f464d')+R(500,246,80,0,'#fff',0,0);
 q+=RS(790,150,8,280,'#8A5A34',1)+S('M750,150H838L818,90H770Z','#F5DE8E')+E(794,432,36,8,'#8A5A34')+A.hali(490,632,820,150,['#5AA6A6','#F1E3C2','#C0504A']);
 q+=A.kanepe(470,540,400,'#7E9B6E');
 const go2=(o,f,k)=>{const r=okur(o,f,k);return r.p.arka+r.p.govde+r.p.bas+r.b+r.p.kol};
 q+=go2({x:390,y:572,s:.76,yas:'yetiskin',stil:'kisa',biyik:1,giysi:'#4F8FCB',altR:'#4B535B',ayakTip:'terlik',ky:258},'#D94B45')+go2({x:548,y:576,s:.82,stil:'dik',giysi:'#5FA552',puan:'#CFE8C4',altR:'#5FA552',ayakTip:'terlik',ayakkabi:'#4F8FCB',ky:178},'#F5C842');
 const kt=A.koltuk(150,590,1.06,'#C97B4A'),n=okur({x:150,y:596,s:.78,yas:'yasli',stil:'topuz',sac:'#C9CDD1',gozluk:1,giysi:'#9A78BE',alt:'etek',altR:'#6A5A7E',ayakTip:'terlik',otur:118,ky:250},'#5AA6A6');q+=kt.arka+n.p.arka+n.p.govde+n.p.bas+kt.on+n.b+n.p.kol;
 const k2=A.koltuk(842,594,1.06,'#C97B4A'),m=okur({x:842,y:600,s:.78,yas:'yetiskin',stil:'uzun',giysi:'#D9728A',altR:'#4B535B',ayakTip:'terlik',otur:118,ky:254},'#9A78BE');q+=k2.arka+m.p.arka+m.p.govde+m.p.bas+k2.on+m.b+m.p.kol;
 q+=go(680,622,66)+RS(674,560,14,60,'#8A5A34',1)+ES(681,560,66,20,'#D9A265')+S('M644,532H718L708,562H654Z','#EBC877')+ln('M648,542H714M652,552H710',2,'#A9824A')+rot(-10,S(rr(-30,-9,60,16,5),'#3C4654')+O(18,-2,3.6,'#7A828A',1.4),681,530)+S('M642,532H720V540H642Z','#D9AE5E');return[w,h,q]};
const oy=(f,k=1)=>G(0,0,k,S('M-40,2V-10Q-38,-16 -28,-17L-18,-32H14L28,-16Q42,-14 42,-4V2Z',f,-3,-3)+D('M-14,-28H-2V-17H-20ZM4,-28H12L20,-17H4Z','#CDEBF7',1.8)+O(-22,3,9,'#3d4248')+O(24,3,9,'#3d4248')+O(-22,3,3,'#fff',0)+O(24,3,3,'#fff',0));
L['HB.3.3.1_T01_y']=()=>{const c={stil:'at',giysi:'#F29BB2',alt:'elbise',altR:'#F29BB2'};return H.pan(2,960,510,[
 (w,h)=>{let q=A.oda({w,h,zy:290,duzen:1,renk:'yesil',yok:['saksi','resim'],perde:'#EE8F3F'}).replace('','')+A.raf(300,300,140,170,2,{t:4})+A.hali(232,h-14,440,130,['#4F8FCB','#F1E3C2','#EE8F3F']);
  q+=kisi({x:128,y:h-44,s:.82,...c,durus:'bagdas',alt:'pantolon',altR:'#9A78BE',ayakTip:'corap',ayakkabi:'#fff',yuz:'mutlu',bakis:[320,300],sag:{hedef:[222,346],el:'avuc',aci:-80,nesne:''},sol:{yer:[-4,86],el:'tut'}})+G(236,336,.78,oy('#D94B45'))+go(56,h-22,30)+G(56,h-32,.78,oy('#4F8FCB'));
  return q+kisi({x:342,y:h-40,s:.68,durus:'bagdas',stil:'kivir',giysi:'#F5C842',altR:'#5B6670',ayakTip:'corap',ayakkabi:'#fff',yuz:'guler',bakis:[130,250],sol:{hedef:[272,350],el:'avuc',aci:80}})},
 (w,h)=>{let q=A.sinif({w,h,zy:290,duzen:2,renk:'krem',yok:['raf'],zemin:'tahta'});const a=parcalar({x:138,y:h+20,s:.86,...c,yuz:'mutlu',bakis:[330,200],sag:{hedef:[234,298],el:'tut'},sol:{hedef:[100,372],el:'acik',aci:-40}}),b=parcalar({x:334,y:h+20,s:.86,stil:'dik',giysi:'#5FA552',yuz:'guler',bakis:[130,200],sol:{hedef:[268,306],el:'acik',aci:80},sag:{hedef:[374,372],el:'tut',nesneUst:''}});
  q+=a.arka+a.govde+a.bas+b.arka+b.govde+b.bas+A.masa(w/2,350,w+60,76,40,'#DDB074');
  q+=D('M292,410L304,364H392L396,410Z','#fff')+D('M300,404L304,392H346L342,404Z','#8CC56C',1.6)+D('M314,392V378L328,370L342,378V392Z','#D94B45',1.8)+O(368,378,7,'none',1.8)+D('M352,404q4,-14 12,-14t14,14','none',1.8);
  q+=a.kol+b.kol+G(252,294,1,[-20,-10,0,10,20].map((x,i)=>RS(x-4,-34,8,24,['#D94B45','#F5C842','#5FA552','#4F8FCB','#9A78BE'][i],2,-2,0,2)+D(`M${x-4},-34L${x},-43L${x+4},-34Z`,['#D94B45','#F5C842','#5FA552','#4F8FCB','#9A78BE'][i],1.8)).join('')+RS(-28,-16,56,36,'#F5C842',3)+D([0,1,2,3,4].map(k=>`${k?'L':'M'}${10*Math.cos((k*144-90)/57.3)},${3+10*Math.sin((k*144-90)/57.3)}`).join('')+'Z','#D94B45',0));return q}])};
const fidan=(x,y,s)=>G(x,y,s,limb([[0,0],[0,-120]],6,'#8A5A34')+[[-60,-60,-50],[0,-120,0],[46,-70,44],[-28,-96,-30],[30,-100,30]].map(([a,b,r])=>'').join('')+[[-1,-46],[1,-62],[-1,-80],[1,-96],[-1,-110]].map(([d,yy])=>rot(d*58,S('M0,0C-12,-10 -11,-28 0,-40C11,-28 12,-10 0,0Z','#6DB35A',-2,-1,2.2),0,yy)).join('')+S('M0,-116C-12,-126 -11,-146 0,-158C11,-146 12,-126 0,-116Z','#7FBF63',-2,-1,2.2));
const sulakap=(f)=>rot(18,S('M-20,-18H20V22H-20Z',f)+ln('M20,14L48,-14',9)+ln('M20,14L48,-14',5,f)+D('M42,-20L56,-6L62,-12L48,-28Z',f,2)+ln('M-20,-10C-44,-16 -44,18 -20,16',5));
L['HB.3.3.1_T02_y']=()=>{const w=980,h=640;let q=R(0,0,w,h,'#CDEBFA',0,0)+A.gunes(90,76,32)+A.bulut(520,60,1)+A.tepe(w,210,h,'#A9CFA0',26);const r=A.rast(8);for(let i=0;i<16;i++){const x=30+i*62+r()*10,y=226+(i%3)*22;q+=A.ev(x,y,52,34,{duv:['#F8E3B4','#DCEBF5','#F0C5A8'][i%3],cat:['#C9553F','#8E5A34','#7B6B9A'][(i*2)%3],ch:16,baca:0})}q+=[120,350,610,820].map(x=>A.agac(x,280,.34)).join('');
 q+=D('M-5,330C200,250 520,262 985,330V645H-5Z','#D8BE8C')+ln('M80,380h40M560,340h50M860,400h50M300,620h50M700,614h40',2.6,'#B9985E')+A.cim(w,340,h,16,'#C3B06C');
 q+=[[140,372,.5],[356,350,.46],[690,376,.46],[866,382,.5],[500,378,.5]].map(a=>go(a[0],a[1],20,5)+fidan(...a)).join('');
 const sul=(x,y,s,yn,f,o)=>{const e=[x+yn*46*s*(o.yas?1.5:1),y-(o.yas?210:140)*s];return kisi({x,y,s,durus:'bukul',yon:yn,eg:14,yuz:'mutlu',goz:'asagi',...o,yakin:{hedef:e,el:'tut',nesne:`<g transform="scale(${yn*.8},.8) translate(14,14)">${sulakap(f)}</g>`},uzak:{gizle:1}})+ln([0,1,2].map(i=>`M${e[0]+yn*(62+i*5)},${e[1]+22}q${yn*6},14 ${yn*8},${28+i*3}`).join(''),2.4,'#4F9CC8')};
 q+=sul(78,412,.42,1,'#4F8FCB',{yas:'yetiskin',yazma:'#F5C842',giysi:'#5AA6A6',alt:'etek',altR:'#6A5A7E'})+sul(212,410,.44,-1,'#EE8F3F',{stil:'kivir',giysi:'#D94B45',altR:'#4B535B'})+kisi({x:268,y:400,s:.42,yas:'yetiskin',stil:'kisa',giysi:'#8E5A6E',altR:'#4B535B',yuz:'mutlu',don:-.5});
 q+=sul(646,414,.42,1,'#5FA552',{stil:'kuyruk',giysi:'#9A78BE',altR:'#5B6670'})+sul(944,414,.42,-1,'#D94B45',{yas:'yetiskin',stil:'kisa',giysi:'#F5C842',altR:'#6A5A4A'})+kisi({x:606,y:402,s:.42,yas:'yetiskin',stil:'uzun',giysi:'#EE8F3F',altR:'#4B535B',yuz:'mutlu',don:.5});
 // ön aile
 q+=E(470,590,92,22,'#8E6A44')+fidan(470,588,1.35)+S('M404,594Q430,562 470,566Q512,562 538,594Q470,614 404,594Z','#A97C50');
 q+=kisi({x:362,y:604,s:.74,yas:'yetiskin',durus:'ayakta',govde:'yan',yon:1,eg:6,stil:'topuz',sac:'#7B4B2C',giysi:'#D9728A',altR:'#4A5B86',yuz:'mutlu',uzak:{gizle:1},yakin:{hedef:[464,486],el:'tut',aci:-90}});
 q+=kisi({x:560,y:612,s:.76,durus:'ayakta',govde:'yan',yon:-1,eg:4,stil:'kisa',giysi:'#4F8FCB',altR:'#5B6670',yuz:'guler',uzak:{gizle:1},yakin:{hedef:[476,520],el:'tut',aci:90}});
 q+=rot(0,ln('M760,382L640,580',11)+ln('M760,382L640,580',6.5,'#C98F52'))+S('M652,556L628,546C608,566 592,592 590,612C612,614 640,596 660,572Z','#9AA3AA',-3,-3)+S('M596,604C600,586 622,580 636,590C634,606 612,616 596,612Z','#8E6A44',0,-3);
 q+=kisi({x:792,y:616,s:.76,yas:'yetiskin',durus:'bukul',yon:-1,eg:16,stil:'kisa',biyik:1,kasketK:'#8A7A5E',giysi:'#5FA552',altR:'#6A5A4A',yuz:'mutlu',bakis:[520,560],yakin:{hedef:[738,418],el:'tut',aci:40},uzak:{hedef:[694,492],el:'tut',aci:40}});return[w,h,q]};
L['HB.3.3.1_T03_y']=()=>{const w=980,h=620;let q=A.duvar(w,h,400,'#DCE7EE','#CFC4B2',{zemin:'karo',desen:'lambri'})+R(420,20,470,400,'#FBEBCB',0)+R(420,350,470,76,'#C99560',0,0)+A.pencere(610,60,110,100,{});
 const koli=(x,y,a,b)=>RS(x,y-b,a,b,'#C99A62',2)+R(x+a/2-8,y-b,16,b,'#E3C08C',0,2)+R(x+a*.12,y-b*.4,a*.2,b*.2,koy('#C99A62',.8),0,1.8);
 q+=koli(440,400,100,86)+koli(452,316,80,66)+koli(760,404,116,92)+koli(772,314,92,70)+koli(690,398,70,60)+koli(780,246,64,50);
 q+=S('M556,410V170Q572,160 590,170V410Q572,418 556,410Z','#C0504A')+ES(573,170,17,9,'#F1E3C2')+ln('M573,170q8,-2 4,3t-9,1',2)+ln('M556,250H590M556,330H590',4,'#F5C842');
 q+=D('M412,430V12H898V430','none',18)+D('M412,430V12H898V430','none',12,'#A8733F')+S('M898,12L968,-20V476L898,430Z','#8E5A34',0,0)+O(956,232,6,'#F5C842',2);
 q+=kisi({x:650,y:476,s:.72,yas:'yetiskin',stil:'kivir',sakal:0,giysi:'#4F8FCB',kol:'kisa',altR:'#5B6670',yuz:'yorgun'}).replace(/[\s\S]*/,'')+kisi({x:636,y:474,s:.72,yas:'yetiskin',stil:'kivir',giysi:'#4F8FCB',altR:'#5B6670',yuz:'mutlu',goz:'yari',don:-.5});
 q+=kisi({x:802,y:476,s:.72,yas:'yetiskin',stil:'at',giysi:'#EE8F3F',altR:'#4B535B',yuz:'guler',goz:'yari',don:-.5})+kisi({x:722,y:488,s:.56,stil:'kut',giysi:'#9A78BE',altR:'#5B6670',yuz:'guler',don:-.5});
 q+=E(560,560,140,26,'#5AA6A6')+E(560,560,112,18,'#7CC0BE',2);
 const b=[408,404];const an={x:300,y:590,s:.8,yas:'yetiskin',durus:'ayakta',govde:'yan',yon:1,stil:'uzun',sac:'#7B4B2C',giysi:'#D94B45',alt:'etek',altR:'#4B535B',yuz:'guler',bakis:[640,160]};const p=parcalar({...an,yakin:{hedef:[366,360],el:'kavra',aci:-60},uzak:{hedef:[372,352],el:'kavra',aci:-60}});
 q+=p.arka+p.govde+p.bas+G(424,372,1.05,ln('M-52,-22h-16v18h16M52,-22h16v18h-16',6)+S('M-54,-36H54V22Q52,40 32,40H-32Q-52,40 -54,22Z','#EE8F3F')+S('M-58,-36Q-50,-60 0,-62Q50,-60 58,-36Z','#C97230',-3,-3)+O(0,-68,7,'#3b3b3b'))+H.duman(402,286,.8)+H.duman(440,284,.9)+p.kol;
 q+=kisi({x:154,y:596,s:.84,stil:'orgu',giysi:'#5FA552',hirka:'#F1E3C2',alt:'etek',altR:'#8E5A6E',yuz:'mutlu',bakis:[640,300]});return[w,h,q]};
L['HB.3.3.1_T04_y']=()=>{const w=1000,h=640;let q=A.duvar(w,h,370,'#FCE2CC','#C99560',{zemin:'tahta',desen:'badana'});
 // arka mutfak sol-orta
 q+=R(20,130,330,240,'#EEF4F6',0,2)+ln('M20,170H350M20,210H350M70,130V260M120,130V260M170,130V260M220,130V260M270,130V260M320,130V260',1.5,'#CBD9DE')+[0,1,2].map(i=>A.dolap(20+i*110,124,110,96,'#BFD8CE')).join('')+RS(16,262,340,14,'#8D949B',2)+RS(20,276,332,104,'#BFD8CE',0)+ln('M130,278V378M240,278V378')+[112,148,222,258].map(x=>O(x,312,4,'#8a5a34',1.6)).join('')+R(230,250,110,12,'#4b535b',2);
 q+=S('M256,250V206H322V250Z','#D94B45')+ln('M256,216h-14M322,216h14',6)+H.duman(276,190,.6)+H.duman(300,188,.7);
 q+=kisi({x:206,y:414,s:.6,yas:'yetiskin',durus:'ayakta',govde:'yan',yon:1,stil:'kisa',biyik:1,giysi:'#5AA6A6',onluk:'#fff',altR:'#4B535B',yuz:'mutlu',goz:'asagi',uzak:{gizle:1},yakin:{hedef:[284,192],el:'tut',nesne:ln('M0,-14V22',5,'#8A5A34')}});
 // orta: raf + anne
 q+=RS(440,196,190,16,'#C08A50',2)+D('M456,212V240L480,212ZM614,212V240L590,212Z','#8A939B')+rot(0,'')+S('M466,196V164Q480,150 494,164V196Z','#5AA6A6')+S('M520,196L514,166H554L548,196Z','#F5C842')+O(468,204,2.6,'#fff',1)+O(604,204,2.6,'#fff',1);
 q+=kisi({x:668,y:512,s:.74,yas:'yetiskin',arkadan:0,durus:'ayakta',govde:'yan',yon:-1,stil:'at',giysi:'#9A78BE',altR:'#4A5B86',yuz:'normal',bakis:[560,190],uzak:{hedef:[622,214],el:'kavra',aci:180},yakin:{hedef:[566,254],el:'tut',aci:170,nesne:rot(172,RS(-6,-8,12,34,'#F2A93B',4)+RS(-2.5,26,5,26,'#C9CDD1',0,0,0,2))}});
 q+=G(-120,-60,1,go(700,506,46)+S('M660,474H738V504H660Z','#4F8FCB')+ln('M680,474q0,-18 19,-18t19,18',5)+R(690,482,18,10,'#F5C842',2,2));
 // pencere + kız
 q+=A.pencere(790,60,170,170,{perde:'#F5C842'})+RS(764,250,226,16,'#fff',2);const sk=(x,f,c)=>G(x,250,.72,RS(-20,-34,40,34,'#C97B4A',2)+RS(-24,-40,48,10,'#C97B4A',2)+ln('M-10,-40V-62M0,-40V-78M10,-40V-60',4,'#4F8A45')+[[-10,-68],[0,-84],[10,-66]].map(([a,b])=>[0,72,144,216,288].map(g=>O(a+7*Math.cos(g/57.3),b+7*Math.sin(g/57.3),5.5,f,1.6)).join('')+O(a,b,4,'#FBD24A',1.4)).join(''));q+=sk(800,'#D94B45')+sk(870,'#9A78BE')+sk(940,'#fff');
 q+=kisi({x:758,y:540,s:.84,durus:'ayakta',govde:'yan',yon:1,stil:'kuyruk',giysi:'#F29BB2',alt:'elbise',altR:'#F29BB2',yuz:'mutlu',bakis:[870,210],uzak:{gizle:1},yakin:{hedef:[806,268],el:'tut',aci:-120,nesne:G(22,-10,.8,sulakap('#4F8FCB'))}}).replace('','')+ln('M872,238q6,4 6,12M864,236q8,6 8,14',2.6,'#4F9CC8');
 // masa + Kerem
 const kp=parcalar({x:126,y:596,s:.86,stil:'dik',giysi:'#4F8FCB',kol:'kisa',yuz:'mutlu',goz:'asagi',ly:.6,don:.3,sol:{hedef:[92,478],el:'tut',nesneUst:'',nesne:ln('M0,-6V18',4,'#9AA3AA')+E(0,22,6,9,'#C9CDD1',2)},sag:{hedef:[208,466],el:'kavra',aci:-40}});q+=kp.arka+kp.govde+kp.bas+A.masa(290,480,540,96,60,'#D9A265')+[[150,536],[300,540],[430,536]].map(([x,y])=>A.tabak(x,y,38,14)+ln(`M${x+54},${y+12}l4,-28`,6)+ln(`M${x+54},${y+12}l4,-28`,3,'#C9CDD1')+E(x+59,y-22,5,8,'#C9CDD1',1.8)).join('')+A.tabak(238,492,36,13)+RS(360,470,26,34,'#BFE5F7',3)+kp.kol;return[w,h,q]};
L['HB.3.3.1_T05_y']=()=>{const w=960,h=620;let q=A.park({w,h,duzen:3,zy:250,yok:['yol','cicek']})+E(520,540,430,54,'#EAD3A0')+A.cali(860,300,.9);
 const kz=(()=>{const s=1.42,x=420,y=540;return{s,x,y}})();
 // kaydırak sol tarafa iner, merdiven sağda
 q+=H.kaydirak(kz.x,kz.y,kz.s,'#F5C842',1);
 const M=(a,b)=>[kz.x+a*kz.s,kz.y+b*kz.s];
 q+=kisi({x:632,y:466,s:.66,durus:'ayakta',govde:'yan',yon:-1,eg:10,stil:'at',giysi:'#fff',alt:'elbise',altR:'#fff',yuz:'mutlu',golge:false,ayak:[[-6,0],[22,-44]],yakin:{hedef:[592,300],el:'tut',aci:150},uzak:{hedef:[580,284],el:'tut',aci:150}});
 q+=kisi({x:260,y:478,s:.7,durus:'yuru',yon:1,eg:26,stil:'kivir',giysi:'#F5C842',kol:'kisa',altR:'#4A5B86',yuz:'guler',golge:false,ayak:[[-32,14],[34,-34]],yakin:{hedef:[372,372],el:'kavra',aci:-60},uzak:{hedef:[386,352],el:'kavra',aci:-60}});
 q+=kisi({x:884,y:576,s:.76,stil:'kisa',giysi:'#5FA552',kol:'kisa',yuz:'normal',don:-.5,eg:7});
 q+=kisi({x:808,y:580,s:.76,durus:'yuru',yon:-1,eg:-14,stil:'dik',giysi:'#D94B45',kol:'kisa',altR:'#5B6670',yuz:'kiskanc',yakin:{yer:[34,82],el:'tut'},uzak:{gizle:1}});return[w,h,q]};
module.exports=L;
