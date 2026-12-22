const{Q,A,N,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta,kucakta,degnekli,bastonlu,ver,saril,baski}=require('./b.js');const L={};
L['Y.4.3.1_T34_y']=()=>{let q=A.duvar(900,620,360,'#E1EFD9','#C9BBA4',{desen:'cizgi',zemin:'karo'});
 for(const y of[150,250])q+=RS(30,y,560,12,'#C98F52',2);const ka=(x,y,m,n)=>D(`M${x-54},${y-26}L${x-46},${y-34}H${x+46}L${x+54},${y-26}Z`,'#8A5F35',2)+[...Array(n)].map((_,i)=>m(x-40+i*80/(n-1),y-34,.62)).join('')+RS(x-54,y-28,108,28,'#D9A765',2,0,-3);
 q+=ka(94,150,N.elma,5)+ka(224,150,N.port,5)+ka(354,150,N.limon,5)+ka(484,150,(x,y,k)=>N.elma(x,y,k,'#8CC56C'),5)+ka(94,250,N.uzum,4)+ka(224,250,(x,y,k)=>G(x,y,k,S('M-26,6C-18,-14 20,-16 28,-2L20,8C8,-2 -10,0 -20,14Z','#F5D54A',-2,-2,2)),4)+ka(354,250,(x,y,k)=>G(x,y,k,S('M0,-20C14,-18 20,0 14,14C6,22 -6,22 -14,14C-20,0 -14,-18 0,-20Z','#8E6BB0',-3,-3,2)+D('M-8,-18q8,-10 16,0l-8,5Z','#5FA552',1.6)),5)+ka(484,250,(x,y,k)=>N.elma(x,y,k,'#D94B45'),5)+A.pencere(690,60,150,160,{dis:'sehir'});
 const m={x:200,y:590,s:.82,yas:'yetiskin',stil:'yan',sac:'#46342A',biyik:1,giysi:'#F1E3C2',ekose:'#C0504A',onluk:'#5FA552',don:.6,ly:.3,yuz:'mutlu',sol:{hedef:[142,404],el:'normal',aci:20},sag:{hedef:[262,404],el:'normal',aci:-20}};const pm=parcalar(m);q+=pm.arka+pm.govde+pm.bas;
 q+=N.go(236,612,250)+RS(-10,412,466,200,'#C98F52',3)+RS(-10,392,482,24,'#E0B982',4)+ln([1,2,3,4,5,6].map(i=>`M${i*74},418V610`).join(''),1.8,'#A9713A')+pm.kol;
 q+=G(66,392,1,RS(-34,-22,68,22,'#8D949B',4)+S('M-44,-44Q0,-30 44,-44L36,-24H-36Z','#C9CDD1',-3,-2)+O(0,-10,6,'#fff',1.8));
 q+=[[344,384],[362,388],[380,383],[352,376],[372,377],[328,387]].map(([x,y])=>E(x,y,8,4,'#F5C842',1.8)).join('');
 const t={x:560,y:596,s:.76,yas:'yasli',durus:'bukul',yon:-1,eg:24,kivrim:14,stil:'topuz',sac:'#C9CDD1',kas:'#999',gozluk:1,giysi:'#8E6BB0',alt:'etek',altR:'#5B6670',don:-.8,ly:.6,yuz:'normal',goz:'asagi'};const n=nokta(t);
 q+=kisi({...t,yakin:{hedef:[396,372],el:'tut',aci:60},uzak:{hedef:[438,362],el:'avuc',aci:80,kat:'on',nesne:''}})+G(442,362,1,S('M-24,-4Q-28,20 -14,22H16Q28,20 24,-4Z','#D94B45',-3,-2)+D('M-24,-4Q0,-18 24,-4Q0,6 -24,-4Z','#8E2B27',2)+O(-24,-6,3,'#F5C842',1.4)+O(24,-6,3,'#F5C842',1.4))+E(396,364,7,5,'#F5C842',1.8);
 q+=kisi({x:768,y:600,s:.86,stil:'dik',sac:'#7B4B2C',giysi:'#4F8FCB',kol:'kisa',altR:'#5a4636',don:-.7,yuz:'mutlu',dirsek:'asagi',sol:{hedef:[746,462],el:'tut',aci:-40},sag:{hedef:[792,462],el:'tut',aci:40},onunde:ln('M756,456Q768,432 782,456',4,'#8A5A34')+[[748,470],[770,466],[792,470]].map(p=>N.port(p[0],p[1]-4,.72)).join('')+S('M728,470H810L816,530Q770,542 722,530Z','#F3E4C3',-5,-2)+[[752,500],[786,500],[769,518]].map(p=>N.port(p[0],p[1],.5)).join('')});
 q+=ka(866,596,N.port,5).slice(0,0);return[900,620,q]};
L['Y.4.3.1_T36_y']=()=>{let q=A.duvar(900,620,380,'#DCEBF5','#D9B58A',{desen:'nokta'})+A.pencere(370,70,170,180,{dis:'yaz',perde:'#D9728A'})+A.raf(40,150,170,70,1,{t:4})+A.resim(730,60,110,90,O(0,0,20,'#F5C842',2)+ln('M-30,20Q0,34 30,20',3))+A.hali(280,560,360,90,['#8E6BB0','#F1E3C2','#D9728A']);
 const iz={stil:'uzun',sac:'#2a2321',giysi:'#F5C842',altR:'#4F7FB8'};
 // nota sehpası
 q+=ln('M90,372L90,540M90,540L60,580M90,540L120,580',7)+ln('M90,372L90,540M90,540L60,580M90,540L120,580',3.4,'#8D949B')+rot(-6,RS(46,316,88,62,'#8D949B',3)+R(54,322,36,48,'#fff',1,1.6)+R(91,322,36,48,'#fff',1,1.6)+ln('M58,334h28M58,344h28M58,354h28M95,334h28M95,344h28M95,354h28',1.4,'#8A93A0')+[[64,342],[76,336],[102,352],[114,344]].map(p=>O(p[0],p[1],2.6,'#333',0)).join(''));
 const k={...iz,x:280,y:570,s:.9,don:-.3,egBas:-8,yuz:'mutlu',goz:'kapa'};
 const kem=G(0,0,1,S('M0,44C-24,46 -30,24 -20,10C-14,2 -16,-6 -20,-14C-24,-32 24,-32 20,-14C16,-6 14,2 20,10C30,24 24,46 0,44Z','#C06A2B',-4,-3)+R(-4.5,-88,9,66,'#3b2a20',2,2)+S('M-6,-88C-10,-100 8,-108 8,-98L6,-86Z','#8A4A20',-1,-1,2)+[-94,-88].map(y=>ln(`M-12,${y}H12`,3)).join('')+R(-9,8,18,4,'#3b2a20',1,1)+ln('M-2.5,-84V32M2.5,-84V32',1.2,'#fff')+ln('M-11,-2q4,6 0,12M11,-2q-4,6 0,12',2));
 const pk=parcalar({...k,sol:{hedef:[176,330],el:'kavra',aci:120},sag:{hedef:[300,360],el:'tut',aci:60}});q+=pk.arka+pk.govde+pk.bas+G(234,320,1,rot(-72,kem))+ln('M306,364L186,268',7)+ln('M306,364L186,268',3.4,'#8A5A34')+ln('M300,366L182,272',1.6,'#fff')+pk.kol;
 q+=[[120,256,1],[176,222,.8],[84,214,.75]].map(([x,y,k])=>G(x,y,k,ln('M0,0V-34L18,-40V-8',3.4)+E(-6,1,7,5,'#3b3b3b',0)+E(12,-7,7,5,'#3b3b3b',0))).join('');
 // masa
 const o={...iz,x:694,y:570,s:.9,durus:'otur',otur:112,don:-.3,ly:.4,yuz:'guler',dirsek:'asagi',sol:{hedef:[648,388],el:'kavra',aci:-20},sag:{hedef:[720,396],el:'tut',aci:60,nesne:''}};const p=parcalar(o);
 q+=A.sanOn(694,568,1.05,'#C98F52')+p.arka+p.govde+p.bas+A.masa(690,410,370,76,110,'#C98F52');
 q+=G(640,444,.9,RS(-30,-52,60,52,'#8FCBEA',6)+RS(-24,-96,48,38,'#C9CDD1',8)+ln('M0,-96V-112',3.4)+O(0,-116,5,'#D94B45',1.8)+O(-10,-78,6,'#fff',2)+O(10,-78,6,'#fff',2)+O(-10,-78,2.4,'#222',0)+O(10,-78,2.4,'#222',0)+ln('M-10,-66H10',2.6)+ln('M-30,-40L-48,-28L-44,-14',8)+ln('M-30,-40L-48,-28L-44,-14',4,'#8D949B')+ln('M30,-40L46,-34',8)+ln('M30,-40L46,-34',4,'#8D949B')+O(-12,-30,5,'#F5C842',1.6)+O(4,-30,5,'#6BAF5B',1.6)+R(-16,-16,32,8,'#5B6670',2,1.6)+R(-24,0,18,12,'#5B6670',3,2)+R(6,0,18,12,'#5B6670',3,2));
 q+=rot(66,D('M-2.4,0V-34H2.4V0Z','#C9CDD1',1.8)+RS(-6,0,12,26,'#D94B45',4,-2,0,2),712,398)+p.kol+[[770,452],[790,470],[752,472]].map(([a,b])=>O(a,b,6,'#8D949B',2)+O(a,b,2,'#333',0)).join('')+N.teker(818,452,13);
 return[900,620,q]};
L['Y.4.3.1_T42_y']=()=>{let q=A.mutfak({duzen:1,renk:'seftali',zy:420,h:640,dolap:'#BFD8CE',yok:['buzdolabi','ocak']});const y=610,s=.88,ot=0;
 const c=[{x:148,stil:'dik',sac:'#46342A',giysi:'#fff',onluk:'#5FA552',yuz:'zor',don:.8},{x:348,stil:'yan',sac:'#7B4B2C',giysi:'#8FCBEA',onluk:'#D94B45',yuz:'uzgun',don:-.35,ly:.2,ds:1},{x:556,stil:'at',sac:'#46342A',giysi:'#D9728A',onluk:'#F5C842',yuz:'guler',don:-.7},{x:768,stil:'kut',sac:'#C99A5B',giysi:'#F1E3C2',onluk:'#8E6BB0',yuz:'mutlu',don:-.1,ly:.6,goz:'asagi'}];
 const kl=[{sol:{hedef:[118,470],el:'normal'},sag:{hedef:[258,368],el:'tut',aci:-90}},{sol:{hedef:[296,392],el:'acik',aci:60},sag:{hedef:[404,436],el:'kavra',aci:60}},{sol:{hedef:[462,392],el:'tut',aci:80},sag:{hedef:[592,470],el:'normal'}},{sol:{hedef:[728,468],el:'normal',aci:10},sag:{hedef:[806,458],el:'tut',aci:0}}];
 const p=c.map((o,i)=>parcalar({...o,y,s,altR:'#4A5F86',dirsek:i==3?'asagi':undefined,...(o.ds?{goz:'yok_',kapali:0}:{}),...kl[i]}));
 q+=p.map((k,i)=>{let b=k.bas;if(i==1){const o={...c[1],y,s};b=parcalar({...c[1],y,s,goz:'kapa',yuz:'uzgun',altR:'#4A5F86',...kl[1]}).bas;const f=c[1].don*15,e1=-18+f,e2=18+f*.9,ey=4+c[1].ly*7;
   // Down sendromlu çocuk: çekik göz, küçük burun, yuvarlak yüz
   b+=N.basa(o,D(`M${e1-9},${ey-9}H${e1+10}V${ey+10}H${e1-9}ZM${e2-9},${ey-9}H${e2+10}V${ey+10}H${e2-9}Z`,'#F8D3AE',0)+[[e1,-1],[e2,1]].map(([x,g])=>rot(-g*12,D('M-9,1Q-2,-8 9,0Q0,7 -9,1Z','#fff',2.2)+O(0,-.6,3.4,'#2a2220',0),x,ey)+ln(`M${x+g*-9},${ey+3}q${g*2},-4 ${g*1},-7`,1.8,'#C08A62')).join(''))}
  return k.arka+k.govde+b}).join('')+A.masa(450,460,880,100,60,'#D9A265');
 q+=p[0].kol+rot(58,S('M-12,-44C-12,-62 12,-62 12,-44C12,-32 5,-30 4,-24V48H-4V-24C-5,-30 -12,-32 -12,-44Z','#C98F52',-3,0),280,376).slice(0,0);
 q+=S('M286,446H410Q408,506 372,516H324Q290,506 286,446Z','#8FB0D0',-7,-3)+E(348,446,62,14,'#F7EBCB')+ln('M320,446q14,-6 28,0t28,0',2,'#D9C79A')+rot(48,S('M-13,-46C-13,-66 13,-66 13,-46C13,-34 5,-32 4,-26V56H-4V-26C-5,-32 -13,-34 -13,-46Z','#C98F52',-3,0),262,372).replace('rotate(48)','rotate(118)')+parcalar({...c[0],y,s,golge:false,sol:{gizle:1},sag:kl[0].sag}).kol+ln('M292,356l10,-8M298,372l13,-2M290,340l6,-12',2.6)+p[1].kol;
 q+=S('M448,364H486L482,404H452Z','#fff',-3,-2)+ln('M486,370q16,6 -2,24',6)+ln('M486,370q16,6 -2,24',2.6,'#fff')+D('M450,364q18,-14 34,0Z','#F7F3E6',2)+p[2].kol;
 q+=S('M668,514C660,494 700,486 740,488C790,484 846,490 846,510C846,530 800,534 750,534C710,534 676,532 668,514Z','#F0D9A8',-5,-5)+[[700,508],[738,516],[780,520]].map(([a,b],i)=>i==1?D(`M${a},${b-12}l4,8h9l-7,6l3,9l-9,-5l-9,5l3,-9l-7,-6h9Z`,'none',2.2,'#A9824A'):E(a,b,13,7,'none',2.2)).join('')+E(812,504,17,9,'#C9CDD1',2.4)+E(812,496,17,9,'#E4E8EB',2.4)+p[3].kol;
 q+=N.go(200,540,40,6)+S('M176,500C170,480 184,472 200,472C216,472 230,480 224,500L230,540H170Z','#F7F3E6',-4,-2)+ln('M178,498H222',3,'#C98F52')+ES(610,520,14,11,'#F1D9B8')+ES(638,526,14,11,'#fff');
 return[900,640,q]};
const kamyon=()=>N.go(300,560,400)+R(20,470,640,26,'#4B535B',3)+S('M600,250H700C740,250 752,270 762,330L812,352Q826,360 826,384V500H600Z','#3F78C0',-9,-8)+[40,190,480].map(x=>D(`M${x+4},504A58,58 0 0 1 ${x+120},504Z`,'#33373D')+N.teker(x+62,512,46,x)).join('')+D(`M668,506A56,56 0 0 1 784,506Z`,'#33373D')+N.teker(726,512,46,20);
L['Y.4.3.1_T45_y']=()=>{let q=R(0,0,900,660,'#CDEBFA',0,0)+A.bulut(90,54,.7)+A.bulut(470,44,.8);
 // tezgâhlar arkada
 const tz=(x,c)=>RS(x+6,150,9,180,'#A9713A',1)+RS(x+165,150,9,180,'#A9713A',1)+RS(x,260,180,60,'#D9A765',2)+[0,1,2,3,4,5].map(i=>[N.elma,N.port,N.limon][(i+x+30)%3|0](x+22+i*27,256,.6)).join('')+[...Array(6)].map((_,i)=>S(`M${x+10+i*27-0},112H${x+37+i*27}L${x+30*(i+1)},156Q${x+30*i+15},172 ${x+30*i},156Z`,i%2?'#fff':c,-2,-2,2.2)).join('');
 q+=A.tepe(900,210,660,'#97C97C',20)+tz(-20,'#D94B45')+tz(470,'#5FA552')+tz(660,'#F2A93B')+tz(850,'#8E6BB0')+R(-5,318,910,350,'#D6D0C6',0,2.4)+ln('M0,400H900M0,580H900M0,630H900',1.6,'#BDB6A9');
 // kamyon, önü sağda
 q+=N.go(320,572,340)+RS(0,470,640,30,'#4B535B',3);
 // kasalar
 for(const[x,y]of[[70,392],[206,392],[342,392],[138,322],[274,322]])q+=N.kasa(x,y,132,'#D9A765',(a,b,k)=>N.elma(a,b,k*1.05,['#D94B45','#C0392F','#D94B45','#8CC56C'][Math.round(a/9)%4]));
 q+=RS(-10,388,424,86,'#3F78C0',2)+[0,1,2,3,4].map(i=>R(20+i*78,400,62,60,'#5B8FD0',2,2)).join('')+RS(406,300,12,176,'#2F5F9E',1);
 q+=S('M424,204H556C590,204 604,222 616,300L672,322Q690,330 690,356V494H424Z','#3F78C0',-9,-8)+D('M520,228H556C574,228 582,240 592,300H520Z','#BFE5F7')+ln('M536,284L562,248',3,'#fff')+D('M668,356H690V388H662Z','#FBE28A',2.2)+R(660,414,34,40,'#8D949B',2,2)+R(646,470,54,24,'#C9CDD1',4,2.2)+R(502,308,6,176,'#2F5F9E',0,0);
 // açık kapı boşluğu
 q+=D('M432,226H506V486H432Z','#3b4650')+R(440,346,50,90,'#6B4a2e',6)+S('M500,222L540,244V494L500,482Z','#5B8FD0',-2,0).slice(0,0)+[110,250].map(x=>D(`M${x-58},500A58,58 0 0 1 ${x+58},500Z`,'#33373D')+N.teker(x,514,46,x)).join('')+D('M546,500A56,56 0 0 1 658,500Z','#33373D')+N.teker(602,514,46,20)+RS(428,494,92,12,'#8D949B',2)+RS(436,528,76,10,'#8D949B',2)+ln('M446,506V528M502,506V528',4);
 // sola açılan kapı
 q+=S('M432,226L372,208V470L432,486Z','#5B8FD0',-3,0)+D('M424,244L384,232V318L424,326Z','#BFE5F7',2.2)+R(384,350,16,7,'#2F5F9E',2,1.8);
 const s={x:476,y:606,s:.74,yas:'yetiskin',stil:'kisaK',sac:'#5B3420',giysi:'#F1E3C2',ekose:'#D94B45',altR:'#3F5A8A',don:.4,ly:.2,yuz:'guler',eldiven:'#C99A5B',ayak:[[-24,-104],[24,-8]],ayakAci:[0,0],sol:{hedef:[424,330],el:'kavra',aci:60},sag:{hedef:[548,388],el:'tut',nesne:G(0,16,1,O(0,4,9,'none',3.4)+ln('M-2,12L-8,34M4,12L8,32',5)+ln('M-2,12L-8,34M4,12L8,32',2.4,'#F5C842')+ln('M-8,34h-5M8,32h5',3))}};
 q+=kisi(s);
 q+=kisi({x:792,y:636,s:.86,stil:'dik',sac:'#46342A',giysi:'#5FA552',kol:'kisa',altR:'#5a4636',don:-.8,ly:-.4,yuz:'saskin',goz:'iri',dirsek:'asagi',sol:{hedef:[770,452],el:'acik',aci:-150},sag:{hedef:[816,452],el:'acik',aci:150}});
 return[900,660,q]};
if(require.main===module)baski(L,'/tmp/w/ciz/k19/png',process.argv[2]);module.exports=L;
