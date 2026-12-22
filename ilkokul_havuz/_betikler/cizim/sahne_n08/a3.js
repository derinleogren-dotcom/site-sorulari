const o=require('./o.js');const{A,N,M,X,H,U,V,P,go,pan,n3,s3,ara,ses,balon,dede,nine,Y,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,RS,ES,limb,kisi,parcalar,nokta,baski}=o;const L={};
const gok=(w,h,c='#CDEBFA')=>R(0,0,w,h,c,0,0),yer=(w,h,y,c='#A5D286')=>D(`M-5,${y}H${w+5}V${h+5}H-5Z`,c);
L['T.K.2.1_T03_y']=()=>{const z={s:.68,stil:'orgu',sac:'#7B4B2C',giysi:'#F5C842',alt:'elbise'},e={s:.68,stil:'kut',giysi:'#F29BB2',alt:'elbise'};
 return pan([(w,h)=>{let q=R(0,0,w,h,'#8B93B8',0,0)+R(0,250,w,h,'#9C8580',0,2.4)+A.pencere(24,40,90,100,{dis:'gece',perde:'#6D6A9A'});
  q+=kisi({...z,x:52,y:366,yuz:'mutlu',don:.4})+kisi({...e,x:134,y:366,yuz:'mutlu',don:.2});
  const bx=214,by=400;q+=go(bx,by,72,8)+ln(`M${bx-60},${by-6}Q${bx},${by+18} ${bx+60},${by-6}`,11)+ln(`M${bx-60},${by-6}Q${bx},${by+18} ${bx+60},${by-6}`,6,'#B97F48')+ln(`M${bx-44},${by-30}L${bx-50},${by}M${bx+44},${by-30}L${bx+50},${by}`,8)+E(bx,by-98,62,14,'#EAD9C0')+S(`M${bx-58},${by-94}Q${bx-58},${by-122} ${bx-30},${by-122}Q${bx-6},${by-122} ${bx-4},${by-94}Z`,'#fff',-3,-3)+S(`M${bx-20},${by-90}Q${bx-14},${by-134} ${bx+20},${by-130}Q${bx+58},${by-126} ${bx+60},${by-90}Z`,'#8CC5E8',-5,-4)+ES(bx-26,by-116,23,21,o.TEN)+D(`M${bx-44},${by-130}Q${bx-26},${by-146} ${bx-8},${by-130}Q${bx-26},${by-134} ${bx-44},${by-130}Z`,'#7B4B2C',2)+ln(`M${bx-40},${by-117}q5,5 10,0M${bx-22},${by-117}q5,5 10,0M${bx-31},${by-105}q5,4 10,0`,2.4)+S(`M${bx-64},${by-92}H${bx+64}L${bx+48},${by-26}H${bx-48}Z`,'#F4E9D4',-6,0)+R(bx-66,by-98,132,12,'#C98F52',4)+ln([-36,-12,12,36].map(a=>`M${bx+a},${by-84}L${bx+a*.85},${by-32}`).join(''),2.2,'#C9B48A');
  return q},
 (w,h)=>{let q=gok(w,h)+A.bulut(150,60,.7)+A.tepe(w,180,h,'#93C98A',16)+A.agac(34,214,.5)+A.agac(262,210,.5,'#7FBF63')+yer(w,h,204);
  q+=D(`M108,204C96,280 90,340 70,${h+5}H222C196,340 190,280 176,204Z`,'#6FB3DD')+ln('M122,240q8,-6 16,0t16,0M112,286q9,-6 18,0t18,0M150,320q9,-6 18,0t18,0M102,350q9,-6 18,0t18,0M120,396q9,-6 18,0t18,0M168,384q9,-6 18,0',2.6,'#fff');
  return q+kisi({...z,x:44,y:404,s:.6,don:.6,yuz:'mutlu'})+kisi({...e,x:246,y:404,s:.6,don:-.6,yuz:'mutlu'})},
 (w,h)=>{let q=gok(w,h)+A.tepe(w,170,h,'#93C98A',14)+yer(w,h,190)+M.kaydirak(70,268,.62)+M.salincak(220,262,.56);
  const c={y:290,s:.46,yuz:'agiz'};q+=kisi({...c,x:122,stil:'kivir',giysi:'#4F8FCB',sol:{yer:[-40,-60],el:'acik',aci:180},sag:{yer:[40,-60],el:'acik',aci:180}})+kisi({...c,x:178,stil:'dik',giysi:'#5FA552',sol:{yer:[-40,-60],el:'acik',aci:180},sag:{yer:[40,-60],el:'acik',aci:180}});
  q+=ses(96,170,190,.6)+ses(206,170,-10,.6);
  q+=kisi({...z,x:42,y:414,s:.6,don:.5})+kisi({...e,x:248,y:414,s:.6,don:-.5});
  const d={x:146,y:414,s:.52,stil:'kisa',giysi:'#EE8F3F',yuz:'agiz'};return q+ara({...d,sol:{hedef:[122,300],el:'tut'},sag:{hedef:[172,300],el:'tut'}},N.davul(146,364,.62),ln('M120,300L138,322M174,300L156,322',4.6)+ses(100,300,190,.5)+ses(194,300,-10,.5))}],n3(),430)};
L['T.K.2.1_T09_y']=()=>{let q=gok(900,640)+A.bulut(450,60,1)+A.tepe(900,250,640,'#93C98A',26)+A.agac(400,266,.7)+A.agac(510,262,.75,'#7FBF63')+yer(900,640,258,'#A5D286');
 // yollar
 q+=D('M300,645C330,540 360,480 320,440C280,410 160,400 -5,396V330C180,330 330,340 450,400C570,340 720,330 905,330V396C740,400 620,410 580,440C540,480 570,540 600,645Z','#DDD5C8');
 // eczane
 const duk=(x,c,ic)=>RS(x-150,60,300,274,c,3)+RS(x-160,50,320,20,koy(c,.75),2)+ic;
 q+=duk(145,'#E4EFF5',R(20,206,140,110,'#BFE5F7',2)+[0,1,2,3].map(i=>RS(32+i*31,264-(i%2)*8,20,50+(i%2)*8-6,['#fff','#F29BB2','#5AA6A6','#F5C842'][i],3)+R(36+i*31,254-(i%2)*8,12,10,'#6E767E',1,2)).join('')+RS(184,200,80,134,'#5FA552',2)+O(196,270,4,'#F5C842')+D('M120,76H170V104H198V154H170V182H120V154H92V104H120Z','#2FA45A',3.4));
 q+=duk(755,'#F3CFA0',R(740,206,140,110,'#FBE9C0',2)+R(740,262,140,8,'#A8733F',0,2)+[0,1,2].map(i=>P('n1.ekmek',768+i*42,262,28)+P('n1.ekmek',766+i*44,314,32)).join('')+RS(636,200,80,134,'#9A5B34',2)+O(704,270,4,'#F5C842')+S('M604,140H906V170Q887,190 868,170Q849,190 830,170Q811,190 792,170Q773,190 754,170Q735,190 716,170Q697,190 678,170Q659,190 640,170Q622,190 604,170Z','#D94B45',0,-5)+P('n1.ekmek',755,128,52));
 // çeşme
 q+=go(450,424,86,10)+RS(400,236,100,176,'#CFC8BA',4,-8,0)+S('M388,240Q450,170 512,240Z','#B9B0A0',-6,-3)+ln('M400,290H500M400,340H424M476,340H500M450,240V290',2,'#9a9284')+S('M424,372V324Q424,300 450,300Q476,300 476,324V372Z','#A9A08F')+ln('M450,330V318',11)+ln('M450,330V318',6,'#8A939B')+ln('M450,336V384',6,'#6FB3DD')+RS(382,384,136,34,'#D9D2C4',5)+E(450,386,58,8,'#8CCBEE',2.2);
 q+=kisi({x:360,y:634,s:.8,arkadan:1,stil:'kisa',giysi:'#EE8F3F',altR:'#4A5F86'});
 const t={x:545,y:634,s:.72,...nine,arkadan:1,giysi:'#8A6FAE',alt:'etek',altR:'#5B6670'};const n=nokta(t);q+=ln(`M${n.elSag[0]+8},${n.elSag[1]+4}L${n.elSag[0]+12},632`,11)+ln(`M${n.elSag[0]+8},${n.elSag[1]+4}L${n.elSag[0]+12},632`,6,'#9A6A3C')+kisi(t);
 return[900,640,q]};
L['T.K.2.1_T10_y']=()=>{let q=A.sinif({h:620,zy:290,duzen:3,renk:'yesil'});q+=E(450,470,410,130,'#C0504A')+E(450,470,360,108,'#F1E3C2',2.2)+E(450,470,300,86,'#5F8F9E',2.2);
 q+=kisi({x:450,y:410,s:.8,durus:'bagdas',stil:'uzun',sac:'#46342A',giysi:'#5FA552',hirka:'#fff',yuz:'mutlu',altR:'#6A5A7E',sag:{yer:[36,-96],el:'acik',aci:180}});
 q+=kisi({x:190,y:510,s:.94,durus:'bagdas',stil:'kisa',giysi:'#4F8FCB',yaka:'gomlek',altR:'#6B5A48',yuz:'mutlu',don:.5,kollar:'onde'});
 q+=ara({x:470,y:590,s:1,durus:'bagdas',stil:'kuyruk',sac:'#7B4B2C',giysi:'#F5C842',kol:'kisa',yuz:'mutlu',altR:'#4A5F86',sol:{hedef:[430,528],el:'kavra',aci:-60},sag:{hedef:[510,528],el:'kavra',aci:60}},P('n1.topr',470,572,78));
 const k={x:716,y:510,s:.94,durus:'bagdas',stil:'dik',giysi:'#D94B45',altR:'#4F7FB8',yuz:'mutlu',don:-.5};const n=nokta(k);q+=kisi({...k,sol:{hedef:[n.agiz[0]-8,n.agiz[1]+36],el:'normal',aci:160,dirsek:'asagi'}});return[900,620,q]};
L['T.K.2.1_T13_y']=()=>{let q=A.mutfak({h:600,zy:400,duzen:2,renk:'krem',dolap:'#C9DDE3',perde:'#D94B45'});
 const a={x:640,y:600,s:.94,...Y,durus:'otur',otur:120,stil:'topuz',sac:'#46342A',giysi:'#D94B45',hirka:'#fff',yuz:'zor',don:-.45,egBas:8};
 const k={x:300,y:600,s:1.14,durus:'otur',otur:110,stil:'kisa',sac:'#5b3519',giysi:'#4F8FCB',kol:'kisa',yuz:'normal',don:.35};const n=nokta(k),b=n.bas,s=k.s;
 const m=A.masa(450,430,860,120,60,'#D09A5C');const p=parcalar({...k,sol:{hedef:[218,470],el:'tut',aci:-20,nesne:''},sag:{yer:[78,20],el:'acik',aci:200}}),r=parcalar({...a,sol:{hedef:[560,490],el:'normal'},sag:{hedef:[720,490],el:'normal'}});
 q+=A.sanOn(300,600,1.35)+A.sanOn(640,600,1.35)+p.arka+p.govde+r.arka+r.govde+p.bas+r.bas;
 // şişkin yanaklar
 const x=b[0]+6,y=b[1]+20;q+=ES(x-38*s,y+5,22*s,20*s,o.TEN,-3,-3)+ES(x+36*s,y+5,20*s,19*s,o.TEN,-3,-3)+E(x-34*s,y+7,20*s,17*s,o.TEN,0)+E(x+32*s,y+7,18*s,16*s,o.TEN,0)+E(x-38*s,y+5,9,6,'#F3AF93',0)+E(x+36*s,y+5,9,6,'#F3AF93',0)+[[-14,12],[10,18],[-4,24],[20,10],[-22,20]].map(([u,v])=>O(x+u,y+12+v,3.4,'#C98F52',1.4)).join('');
 q+=m+E(450,505,60,20,'#fff')+E(450,503,46,13,'#F3F6F9',1.8);
 const cor=(u,v)=>go(u,v+8,64,8)+S(`M${u-56},${v-28}C${u-52},${v+6} ${u-30},${v+10} ${u},${v+10}C${u+30},${v+10} ${u+52},${v+6} ${u+56},${v-28}Z`,'#fff',-6,-2)+E(u,v-28,56,15,'#fff')+E(u,v-27,46,11,'#EE8F3F',1.8);
 q+=cor(320,520)+cor(650,520)+P('X2.salata',462,512,84)+S('M770,500L784,474H860L872,500Z','#C98F52',0,-3)+P('n1.ekmek',820,482,40)+p.kol+r.kol+G(214,466,1,S('M-30,-16C-40,-44 34,-46 34,-14C30,0 22,-6 14,2C6,8 -2,0 -10,4C-20,6 -28,-2 -30,-16Z','#F3DDAF',-3,-3)+ln('M-30,-16C-40,-44 34,-46 34,-14',5,'#B9773A'))+o.kisi({...k,x:-999});return[900,600,q]};
L['T.K.2.1_T27_y']=()=>{const e={x:144,y:424,s:.92,stil:'at',sac:'#7B4B2C',giysi:'#fff',cizgi:'#4F8FCB',altR:'#4A5F86',yuz:'konus'};const bg=c=>(w,h)=>R(0,0,w,h,c,0,0)+R(0,h-60,w,70,koy(c,.88),0,2);
 return pan([(w,h)=>bg('#FBE9C4')(w,h)+kisi({...e,s:.88,yuz:'agiz',sol:{hedef:[18,184],el:'acik',aci:92},sag:{hedef:[270,184],el:'acik',aci:-92}}),
 (w,h)=>{const u=196,v=176;return bg('#DCEBF5')(w,h)+kisi({...e,yuz:'konus',don:.3,sag:{hedef:[206,212],gizle:0,el:'tut',aci:180,dirsek:'asagi'}})+S(`M${u-6},${v+34}C${u-20},${v+20} ${u-22},${v+4} ${u-10},${v-10}Q${u-4},${v-16} ${u+1},${v-10}Q${u-6},${v+6} ${u+6},${v+16}Z`,o.TEN,-1,-1,2.4)+S(`M${u+8},${v+34}C${u+26},${v+20} ${u+30},${v-14} ${u+16},${v-28}Q${u+8},${v-30} ${u+7},${v-22}Q${u+14},${v-4} ${u+4},${v+16}Z`,o.TEN,-1,-1,2.4)+ln(`M${u-6},${v+34}Q${u},${v+30} ${u+8},${v+34}`,5,o.TEN)},
 (w,h)=>bg('#DDEFD6')(w,h)+kisi({...e,yuz:'konus',kollar:'kavusuk'})],n3(),440)};
L['T.K.2.1_T32_y']=()=>pan([(w,h)=>{let q=R(0,0,w,h,'#DCEBF5',0,0)+R(0,300,w,h,'#B9C2C9',0,2.4)+RS(18,60,120,150,'#A8733F',4)+R(28,70,100,130,'#E3F1F8',2,2)+ln('M44,130L84,84M60,150L100,104',4,'#fff')+RS(10,214,136,14,'#A8733F',2)+[[32,'#4F8FCB'],[60,'#F5C842'],[88,'#D94B45']].map(([x,c])=>RS(x,184,18,30,c,3)+R(x+4,176,10,8,'#5B6670',1,2)).join('');
  q+=go(80,408,56,7)+RS(70,350,20,50,'#8A939B',2)+RS(40,394,80,12,'#5B6670',5)+RS(36,214,88,110,'#C0504A',12)+RS(48,190,64,28,'#C0504A',9)+RS(24,318,112,34,'#D9605A',10)+RS(16,280,16,44,'#5B6670',5)+RS(128,280,16,44,'#5B6670',5);
  return q+kisi({x:218,y:414,s:.66,...Y,stil:'yan',biyik:1,giysi:'#fff',yaka:'gomlek',palto:0,altR:'#4A5F86',yuz:'mutlu',onluk:0,sol:{yer:[-22,50],el:'tut',aci:180,nesne:''}})+P('W.makas',178,186,62,{r:-20})},
 (w,h)=>{let q=R(0,0,w,h,'#FBE3E6',0,0)+R(0,290,w,h,'#C9A982',0,2.4)+RS(14,140,260,12,'#A8733F',2)+[40,100,190,246].map((x,i)=>A.saksi(x,140,.56,['#4F8FCB','#C97B4A'][i%2])).join('');
  q+=kisi({x:144,y:396,s:.62,...Y,stil:'uzun',sac:'#8A4F2B',giysi:'#fff',onluk:'#5FA552',alt:'etek',altR:'#4A5F86',yuz:'guler',sag:{yer:[26,84],el:'tut',aci:170,nesne:P('PM.gul',0,16,96)}});
  const kv=(x,y,t,c)=>[-26,0,26].map((a,i)=>P(t,x+a,y-34+(i==1?-14:0),78,{r:(i-1)*12})).join('')+go(x,y+2,40,5)+S(`M${x-38},${y-62}H${x+38}L${x+28},${y}H${x-28}Z`,c,-5,0)+E(x,y-62,38,8,koy(c,.7),2.2);
  q+=kv(50,404,'PM.gul','#9FB4C6')+kv(238,404,'PM.papatya','#F5C842');return q},
 (w,h)=>{let q=R(0,0,w,h,'#F3E0BE',0,0)+S('M20,230V140Q20,60 100,60Q180,60 180,140V230Z','#C9694A',-6,-3)+S('M50,230V150Q50,96 100,96Q150,96 150,150V230Z','#4A332B')+D('M74,228C64,196 88,186 92,160C112,180 128,192 124,228Z','#F2913A',2)+D('M88,228C84,210 98,202 100,190C112,204 114,214 110,228Z','#FBD24A',0);
  q+=kisi({x:204,y:440,s:.64,...Y,stil:'kisa',asci:'#fff',giysi:'#fff',onluk:'#fff',biyik:1,yuz:'guler'});
  q+=RS(-6,306,w+12,130,'#B97F48',2)+RS(-6,294,w+12,20,'#D9A265',2)+ln('M70,320V430M150,320V430M230,320V430',2,'#8A5F35')+S('M20,296L36,268H258L272,296Z','#9BA3AB',0,-3);
  const sm=(x,y,k=1)=>P('X.simit',x,y,46*k);q+=[52,98,144,190,236].map(x=>sm(x,296)).join('')+[76,122,168,214].map(x=>sm(x,264)).join('')+[99,145,191].map(x=>sm(x,232)).join('');return q}],n3(),430);
L['T.K.2.1_T36_y']=()=>{let q=A.sinif({h:620,zy:360,duzen:2,renk:'seftali',yok:['raf'],tahta:'yesil'});
 q+=kisi({x:120,y:470,s:.68,...Y,stil:'kisaK',sac:'#46342A',gozluk:1,giysi:'#5AA6A6',alt:'etek',altR:'#5B6670',yuz:'mutlu',don:.6,kollar:'onde'});
 q+=A.sira(300,520,190,86).replace(/^/,'');const s1={y:500,s:.72,durus:'otur',otur:90};q='';q=A.sinif({h:620,zy:360,duzen:2,renk:'seftali',yok:['raf'],tahta:'yesil'})+kisi({x:90,y:500,s:.74,...Y,stil:'kisaK',sac:'#46342A',gozluk:1,giysi:'#5AA6A6',alt:'etek',altR:'#5B6670',yuz:'mutlu',don:.6,kollar:'onde'});
 q+=kisi({...s1,x:226,stil:'kivir',giysi:'#F5C842',don:.8,yuz:'mutlu'})+kisi({...s1,x:330,stil:'uzun',sac:'#2F2723',giysi:'#D9728A',don:.8,yuz:'mutlu'})+A.sira(278,520,220,74);
 q+=kisi({x:478,y:598,s:1.06,stil:'yan',giysi:'#fff',ekose:'#D94B45',yaka:'gomlek',altR:'#4A5F86',yuz:'agiz',don:-.35,sol:{yer:[-66,64],el:'acik',aci:130},sag:{yer:[62,72],el:'acik',aci:-130}});
 const d={x:736,y:600,s:1.02,durus:'otur',otur:100,stil:'kuyruk',sac:'#7B4B2C',giysi:'#9A78BE',yuz:'mutlu',don:-.1,sol:{yer:[-4,86],el:'normal'},sag:{hedef:[790,420],el:'tut',aci:200}};const n=nokta(d);const p=parcalar(d);
 q+=p.arka+p.govde+p.bas+A.sira(736,612,270,140,'#DDB074')+RS(690,462,76,10,'#fff',2)+D('M694,462L706,446H764L772,462Z','#fff')+ln('M712,456H756M716,451H752',1.8,'#9AA3AA')+p.kol+rot(24,N.cubuk?'':'')+rot(-150,RS(-5,-46,10,50,'#F5C842',1)+D('M-5,-46L0,-60L5,-46Z','#F6DDB5',2),792,418);
 q+=P('PM.ampul',738,152,100)+[-60,-30,0,30,60].map(a=>rot(a*1.4,ln('M0,-66V-84',5,'#F2A93B'),738,98)).join('');return[900,620,q]};
module.exports=L;if(require.main===module)baski(L,'png',process.argv[2]);
