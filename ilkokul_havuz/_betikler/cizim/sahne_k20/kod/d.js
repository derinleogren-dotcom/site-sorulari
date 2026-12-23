const o=require('./o.js');const{L,Q,A,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,RS,ES,limb,scal,kisi,parcalar,nokta,go}=o;module.exports={L,Q};
const kat=(p)=>p.arka+p.govde+p.bas;const Yt='yetiskin';
const sise=(x,y,s=.7,a=0)=>rot(a,o.camSise(1),x,y,s);
const ter=(x,y)=>D(`M${x},${y}q-6,9 0,13q6,-4 0,-13Z`,'#8CCBEE',1.6,'#4F9CC8');
L['Y.4.3.4_T21_y']=()=>{let q=R(0,0,900,640,'#EEF0E8',0,0)+R(0,0,900,40,'#D3D8CE',0,2.4)+R(0,330,900,200,'#D9C7A2',0,2.4)+ln('M0,350H900',2,'#B8A47C');
 q+=[30,250,470,690].map((x,i)=>RS(x,80,190,170,'#fff',26)+clip(rr(x+14,94,162,142,16),R(x+14,94,162,60,'#CDEBFA',0,0)+R(x+14,154,162,90,'#5FA9CF',0,2.2)+ln(`M${x+30},${184}q12,-8 24,0t24,0M${x+90},210q12,-8 24,0t24,0`,2.6,'#fff')+(i==0?D('M30,156L70,120L110,140L150,116L210,156Z','#8FB58A',2.2):i==2?G(570,160,.5,S('M-60,0H60L44,26H-46Z','#fff',0,-5)+S('M0,-6V-100Q50,-50 46,-6Z','#D94B45',-4,-3)+ln('M0,0V-104',5)):i==3?ln('M740,120q8,-8 14,0q6,-8 14,0M790,134q6,-6 11,0q5,-6 11,0',2.6):''))+D(rr(x+14,94,162,142,16))).join('');
 q+=R(-5,530,910,115,'#B9A98C',0,2.4)+ln('M0,570H900M0,610H900',1.8,'#A08F70');
 // bank 4 koltuk
 q+=go(450,590,390,10)+[0,1,2,3].map(i=>RS(94+i*182,318,172,150,'#4F7FA8',14)+ln(`M${124+i*182},350H${236+i*182}`,2,'#3B6286')).join('')+[90,270,452,634,816].map(x=>RS(x-6,430,14,150,'#59626B',3)).join('')+[0,1,2,3].map(i=>RS(96+i*182,466,168,30,'#6FA0C8',8)).join('')+RS(90,496,732,12,'#59626B',2);
 q+=kisi({x:180,y:596,s:.82,yas:Yt,durus:'otur',otur:132,stil:'yan',sac:'#4a3a30',giysi:'#8E979E',palto:'#8E979E',altR:'#4B535B',yuz:'normal',goz:'asagi',don:-.2,ly:.6,dirsek:'asagi',sag:{hedef:[190,356],el:'tut',aci:190,nesne:RS(-12,-24,24,42,'#2d3138',4)}});
 q+=o.valiz(362,468,1.42,'#C0504A')+o.valiz(542,468,1.32,'#5FA08A');
 q+=kisi({x:724,y:600,s:.82,durus:'otur',otur:138,stil:'uzun',sac:'#7B4B2C',bere2:'#F29BB2',giysi:'#8E7CC3',alt:'etek',altR:'#4F6A9E',tayt:'#fff',yuz:'mutlu',goz:'asagi',ly:.5,dirsek:'asagi',sol:{hedef:[704,398],el:'kavra',aci:-50},sag:{hedef:[744,398],el:'kavra',aci:50},onunde:G(724,398,1.1,S('M-34,-20Q-16,-30 0,-20Q16,-30 34,-20V18Q16,10 0,18Q-16,10 -34,18Z','#F5C842',-2,-2)+ln('M0,-20V18',2.4))});
 q+=ln('M522,30V636',16)+ln('M522,30V636',10,'#F0B93A')+E(522,636,24,7,'#C9CDD1');
 q+=kisi({x:452,y:632,s:.84,yas:Yt,stil:'kisaK',sac:'#5A3A26',giysi:'#E08A5A',alt:'etek',altR:'#6A5A7E',canta:0,yuz:'yorgun',goz:'acik',don:.55,ly:.4,sag:{hedef:[522,322],el:'tut',aci:180},sol:{yer:[-14,150]}});
 return[900,640,q]};
L['Y.4.3.4_T22_y']=()=>{let q=A.duvar(900,650,340,'#FBE7C6','#C08A5C',{desen:'cizgi',zemin:'karo'})+A.pencere(40,50,150,140,{dis:'gece',perde:'#C0504A'})+o.G(660,60,1,RS(-60,0,130,90,'#A8733F',3)+R(-48,12,106,66,'#CDEBFA',0,2)+D('M-48,60Q0,30 58,56V78H-48Z','#8CC56C',2));
 q+=A.kanepe(640,392,430,'#6E9A8E');
 const f=(x,k)=>kisi({x,y:404,s:.6,durus:'otur',...k});
 q+=f(500,{yas:Yt,s:.56,otur:138,stil:'kisa',biyik:1,giysi:'#4F6A9E',altR:'#6A5A48',yuz:'mutlu',ly:.4,goz:'asagi',dirsek:'asagi',sol:{hedef:[468,216],el:'kavra',aci:0},sag:{hedef:[532,216],el:'kavra',aci:0},onunde:G(500,234,1,S('M-52,-34L0,-28L52,-34V32L0,38L-52,32Z','#F4F1E8',-3,-3)+ln('M0,-28V38M-44,-18l34,4M-44,-8l34,4M-44,2l34,4M10,-14l34,-4M10,-4l34,-4M10,16l34,-4',2,'#8B949C')+R(-44,10,30,16,'#C9CDD1',0,1.6))});
 q+=f(640,{yas:'yasli',s:.56,otur:138,stil:'topuz',sac:'#C9CDD1',kas:'#aaa',gozluk:1,giysi:'#9A78BE',alt:'etek',altR:'#5B6670',ayakTip:'terlik',yuz:'mutlu',don:.2,dirsek:'asagi',sag:{hedef:[668,228],el:'tut',aci:190,nesne:G(0,-6,.8,o.cayB())}});
 q+=f(772,{s:.62,otur:124,stil:'dik',giysi:'#D94B45',altR:'#4F6A9E',yuz:'guler',goz:'asagi',ly:.5,dirsek:'asagi',sol:{hedef:[754,280],el:'kavra',aci:-60},sag:{hedef:[792,280],el:'kavra',aci:60},onunde:RS(748,264,50,28,'#3b4248',7)+R(760,269,26,17,'#A9D98A',2,1.6)});
 // yemek masası
 q+=[[470,560],[860,560]].map(([x])=>'').join('')+A.masa(690,470,380,86,76,'#C98F52',{i:36})+go(690,512,60,10)+G(690,512,1,ln('M-54,-46H-70M54,-46H70',9)+S('M-54,-58H54V-14Q50,0 30,0H-30Q-50,0 -54,-14Z','#D94B45',-6,-4)+E(0,-58,54,11,'#C9CDD1')+ES(0,-66,8,6,'#333'))+[[570,512],[600,536],[790,516],[822,540]].map(([x,y])=>o.bardak(x,y,.95,'#DDF1FA')).join('');
 // tezgâh+lavabo
 q+=RS(-10,440,206,190,'#E9DDC4',2)+ln('M90,452V630',2.4)+O(78,520,4,'#8a5a34',1.8)+O(102,520,4,'#8a5a34',1.8)+RS(-10,424,220,22,'#C9CDD1',3)+E(96,432,72,9,'#8FA3B0')+ln('M30,428V362Q30,340 56,340Q76,340 76,362',13)+ln('M30,428V362Q30,340 56,340Q76,340 76,362',7,'#C9CDD1')+ln('M76,372V424',5,'#8CCDEB')+ES(150,420,26,7,'#fff',0,-2)+ES(150,412,26,7,'#fff',0,-2);
 const g={x:372,y:626,s:.94,durus:'yuru',yon:-1,stil:'at',sac:'#7B4B2C',giysi:'#4FA5B8',onluk:'#F5C842',altR:'#4F6A9E',yuz:'yorgun',goz:'acik',eg:-4,ly:0};
 const tb=[0,1,2,3,4,5,6].map(i=>ES(264+(i%3-1)*4,434-i*13,52-(i%2)*4,12,'#fff',0,-5,2.4)+E(264+(i%3-1)*4,432-i*13,36,5,'#E3EAEE',1.2)).join('')+D('M240,346q10,-10 22,-2q12,-6 18,4q-8,8 -20,6q-14,2 -20,-8Z','#E0A85A',1.6)+ln('M276,346l36,-12',7)+ln('M276,346l36,-12',3,'#C9CDD1');
 const pp=parcalar({...g,yakin:{hedef:[270,450],el:'avuc',aci:60},uzak:{hedef:[248,448],el:'avuc',aci:60}});q+=pp.arka+pp.govde+pp.bas+tb+pp.kol;
 const kz=nokta(g).bas;q+=ter(kz[0]-12,kz[1]-46)+ter(kz[0]+56,kz[1]-10);
 return[900,650,q]};
L['Y.4.3.4_T23_y']=()=>{let q=R(0,0,900,640,'#CDEBFA',0,0)+A.gunes(700,82,44)+A.bulut(90,40,.5)+A.tepe(900,210,640,'#8FC98A',24)+A.agac(560,226,.6)+A.agac(860,226,.7)+D('M-5,220H905V645H-5Z','#8FCB6E',2.2)+[0,2,4].map(i=>D(`M${i*150+75},220H${i*150+225}L${(i*150+225-450)*1.7+450},645H${(i*150+75-450)*1.7+450}Z`,'#A5D986',0)).join('')+ln('M450,220V645',5,'#fff')+E(450,430,120,56,'none',5,'').replace('#3b3b3b','#fff')+ln('M-5,250H905',5,'#fff');
 q+=o.top(450,470,24)+go(450,496,24,5);
 // gölgelik
 q+=D('M20,470H420L440,600H-10Z','#5E9A4C',0,0,'opacity=".55"')+ln('M40,470V190M400,470V190',12)+ln('M40,470V190M400,470V190',7,'#C9CDD1');
 q+=A.bank(220,540,1.18,'#B97F48');
 const a=(x,k)=>kisi({x,y:556,s:.78,durus:'otur',otur:92,giysi:'#F5C833',alt:'sort',altR:'#fff',kol:'kisa',golge:false,...k});
 q+=a(100,{stil:'kisa',yuz:'mutlu',don:.2,dirsek:'asagi',sag:{hedef:[116,360],el:'tut',aci:195,nesne:sise(0,-14,.7)}})+a(220,{stil:'at',sac:'#7B4B2C',yuz:'guler',don:-.2,sol:{hedef:[176,352],el:'tut',aci:190,nesne:sise(0,-14,.7)}})+a(340,{stil:'kivir',yuz:'mutlu',don:-.4,dirsek:'asagi',sag:{hedef:[356,374],el:'tut',aci:200,nesne:sise(0,-14,.7)}});
 q+=S('M0,196L60,110H380L440,196Z','#4F8FCB',-10,-5)+D(`M0,194H440V214${[...Array(8)].map((_,i)=>`Q${440-i*55-27},238 ${440-i*55-55},214`).join('')}Z`,koy('#4F8FCB',1.3))+ln('M130,110L110,194M220,110V194M310,110L330,194',2,'#3B6286');
 q+=go(76,620,60,7)+[50,76,102].map(x=>sise(x,556,.8)).join('')+RS(26,566,102,54,'#D94B45',5)+RS(58,578,38,12,'#B23A36',5);
 const b=(x,y,k)=>kisi({x,y,s:.78,durus:'bagdas',giysi:'#3E6FC0',alt:'sort',altR:'#fff',kol:'kisa',yuz:'yorgun',...k});
 const K=[[570,430,{stil:'dik',don:.2,sag:{hedef:[576,240],el:'normal',aci:95}}],[800,450,{stil:'orgu',sac:'#C98A3E',don:-.3,yuz:'uzgun'}],[668,606,{stil:'kut',sac:'#5A3A26',don:.1,goz:'kapa',sol:{hedef:[664,416],el:'normal',aci:-95}}]];
 K.forEach(([x,y,k])=>{const b0={x,y,s:.78,durus:'bagdas'},n=nokta(b0).bas;q+=b(x,y,k)+ter(n[0]-46,n[1]-26)+ter(n[0]+48,n[1]-30)+ter(n[0]+58,n[1]-4)});
 return[900,640,q]};
L['Y.4.3.4_T29_y']=()=>{let q=A.oda({duzen:1,renk:'yesil',h:620,yok:['saksi','resim'],perde:'#EE8F3F',desen:'cizgi',zy:380});
 for(let i=0;i<7;i++){const x=40+i*136;q+=D(`M${x-68},0Q${x},56 ${x+68},0`,'none',7,['#D94B45','#F5C842','#4F8FCB','#8E7CC3'][i%4])}
 q+=o.balon(60,190,'#D94B45',1.3,120)+o.balon(112,250,'#F5C842',1.2,110)+o.balon(846,180,'#4F8FCB',1.3,120)+o.balon(796,240,'#EE8F3F',1.2,110)+o.balon(870,262,'#8E7CC3',1.1,100);
 const X=[190,363,536,709],k=[{stil:'uzun',sac:'#7B4B2C',giysi:'#8E7CC3',yuz:'guler',don:.2},{stil:'dik',giysi:'#EE8F3F',yuz:'mutlu',don:.35},{stil:'kisa',giysi:'#fff',cizgi:'#4F8FCB',yuz:'uzgun',don:0,sag:{hedef:[566,192],el:'normal',aci:140}},{stil:'kuyruk',sac:'#3b2f2a',giysi:'#F29BB2',yuz:'guler',don:-.3}],sp=['#D94B45','#F5C842',null,'#4FA552'];
 k.forEach((a,i)=>{const b={x:X[i],y:590,s:.98,golge:false,...a},n=nokta(b).bas;q+=kisi(b);if(sp[i])q+=G(n[0],n[1]-50,1,ln('M-40,10L-46,60M40,10L46,60',0)+S('M-36,2L0,-88L36,2Q0,16 -36,2Z',sp[i],-6,-2)+[[-14,-10],[10,-20],[0,-48],[16,-4],[-4,-28]].map(([a,b])=>O(a,b,4.4,'#fff',1.4)).join('')+S(scal([[-8,-84],[-10,-98],[0,-106],[10,-98],[8,-84]],7),'#fff',0,-2,2))});
 q+=A.masa(450,470,820,70,90,'#F7F1E4',{i:40,ka:46});
 q+=[[150,512,'#4F8FCB'],[300,500,'#F5C842'],[620,500,'#D94B45'],[770,512,'#6BAF5B']].map(([x,y,f])=>A.tabak(x,y,44,13)+o.bardak(x+62,y+8,1,f)).join('');
 q+=go(455,534,110,12)+E(455,528,112,20,'#C9CDD1')+S('M365,524V466H545V524Q455,546 365,524Z','#F6C6D2',-6,-4)+S('M365,466Q455,446 545,466V478Q530,496 515,480Q500,500 482,482Q466,502 448,484Q430,502 414,482Q396,498 382,480Q370,488 365,478Z','#fff',0,-4)+E(455,466,90,14,'#fff')+[400,430,460,490,515].map((x,i)=>RS(x-4,430,8,34,['#D94B45','#4F8FCB','#F5C842','#6BAF5B','#8E7CC3'][i],2,0,0,2)+D(`M${x},428q-7,-8 0,-18q7,10 0,18Z`,'#F5A23A',1.8)).join('')+[385,415,445,475,505,530].map(x=>O(x,512,5,'#D94B45',1.6)).join('');
 return[900,620,q]};
L['Y.4.3.4_T32_y']=()=>{let q=R(0,0,900,640,'#A5D286',0,0)+D('M0,0H900V90Q450,70 0,90Z','#8FC57A',2)+A.cit(-10,910,84,64,'#F4EFE4')+A.cim(900,90,640,30,'#A5D286',11)+A.cali(60,130,.8)+A.cali(850,130,.8,'#6DB35A')+A.cicek(140,136)+A.cicek(780,140,1,'#F5C842')+A.cicek(170,146,.9,'#fff');
 q+=go(450,604,410,10)+D('M130,170H770L870,590H30Z','#B97F48',2.6)+D('M160,190H740L826,560H74Z','#F2DCA4',2.4)+D('M30,590H870V608H30Z','#8F5E33',2.4)+ln('M160,190L130,170M740,190L770,170',2.4);
 q+=[[210,240],[330,520],[480,290],[150,480],[560,540],[420,230],[560,220],[740,300],[770,500]].map(([x,y])=>ln(`M${x},${y}q12,-7 24,0`,2,'#CDAE6B')).join('');
 // ip: üstte %80 -> 160+580*.8=624, altta 74+752*.8=676
 q+=ln('M618,160Q634,300 644,370Q664,470 688,604',12)+ln('M618,160Q634,300 644,370Q664,470 688,604',7,'#D94B45')+O(618,160,8,'#D94B45')+O(688,604,8,'#D94B45');
 // kale
 const ks='#E3B867',kl=(x,y,w,h)=>RS(x-w/2,y-h,w,h,ks,0,-6,0)+[-1,0,1].map(i=>RS(x+i*w*.36-w*.13,y-h-12,w*.26,14,ks,0,-2,0,2.2)).join('');
 q+=go(430,470,150,16)+kl(430,440,120,150)+kl(330,456,70,120)+kl(530,456,70,120)+RS(336,400,190,64,ks,0,0,0)+[...Array(6)].map((_,i)=>RS(342+i*31,388,18,14,ks,0,0,0,2.2)).join('')+D('M406,464V430Q430,398 454,430V464Z','#8a5a34')+R(422,318,16,24,'#8a5a34',7)+R(322,366,14,20,'#8a5a34',6)+R(522,366,14,20,'#8a5a34',6)+ln('M430,278V236',4)+D('M430,238L464,248L430,260Z','#4F8FCB',2);
 const kv=(x,y,f,s=1)=>G(x,y,s,E(0,0,24,6,'#000',0,'opacity=".14"')+ln('M-22,-38Q0,-78 22,-38',4)+S('M-24,-40H24L18,0H-18Z',f,-4,-2)+E(0,-40,24,6,koy(f,.75)));
 q+=kv(290,540,'#4F8FCB',1.1)+kv(350,556,'#F5C842',1.1)+kv(550,520,'#6BAF5B')+kv(596,430,'#EE8F3F')+kv(240,330,'#D94B45',.9)+rot(50,RS(-4,-30,8,34,'#D94B45',3)+S('M-12,2H12V20Q0,34 -12,20Z','#D94B45',-2,0),470,540);
 q+=kisi({x:180,y:520,s:.8,durus:'bagdas',stil:'dik',giysi:'#5FA552',altR:'#4F6A9E',yuz:'guler',don:.7,sag:{hedef:[300,404],el:'normal',aci:-90},sol:{hedef:[118,470],el:'normal'}});
 q+=kisi({x:756,y:516,s:.72,durus:'bagdas',stil:'kut',sac:'#7B4B2C',giysi:'#F5C833',altR:'#8E7CC3',yuz:'uzgun',goz:'asagi',don:-.7,ly:.6,kollar:'onde'})+kv(764,570,'#F29BB2',.85);
 return[900,640,q]};
L['Y.4.3.4_T35_y']=()=>{let q=R(0,0,900,640,'#FBE3C0',0,0)+A.apart(560,330,380,3,4,{f:'#D9B7A8',kh:96})+A.apart(-60,330,120,3,1,{f:'#BFD0E6'})+R(-5,330,910,315,'#D6D0C6',0,2.4)+ln('M0,400H900M0,480H900M0,570H900',1.6,'#BDB6AA');
 // dükkân
 q+=RS(20,30,560,440,'#E8B98A',2)+R(44,130,512,200,'#F7E9CF',0,2.6)+[0,1].map(i=>R(60,186+i*62,300,8,'#8a5a34',0,2)+[90,140,190,240,290,340].map(x=>(i?ES(x,184+62-10,22,11,'#D99A4E',-3,-3,2.2)+ln(`M${x-10},${240}l5,-7M${x},${238}l5,-7`,2,'#9A6A3C'):RS(x-20,170,40,16,'#C98040',8,-2,-3,2.2)+ln(`M${x-8},180l5,-7M${x+4},180l5,-7`,2,'#8a5a34'))).join('')).join('');
 q+=D(`M10,60H590L610,120${[...Array(8)].map((_,i)=>`Q${610-i*77.5-38},156 ${610-i*77.5-77.5},120`).join('')}Z`,'#fff',0)+[...Array(8)].map((_,i)=>D(`M${10+i*72.5},60H${82.5+i*72.5}L${67.5+i*77.5},120Q${28.7+i*77.5},156 ${-10+i*77.5},120Z`,i%2?'#fff':'#D98040',2.4)).join('')+RS(4,48,592,16,'#A8733F',3);
 const f={x:290,y:560,s:.84,yas:Yt,stil:'kisa',biyik:1,asci:1,giysi:'#fff',kol:'kisa',onluk:'#F1E3C2',yuz:'mutlu',goz:'acik',don:.8,ly:-.1,eg:30,golge:false};
 q+=[' '].map(()=>'').join('');
 const S0=A.sanOn;const p=parcalar({...f,sag:{hedef:[592,250],el:'avuc',k:1.25,aci:-90},sol:{hedef:[262,340],el:'normal'}});
 // sıra
 const c=(x,k)=>({x,y:600,s:.7,govde:'yan',yon:-1,yuz:'saskin',...k});
 q+=kat(p)+RS(40,330,530,26,'#C98F52',4)+RS(50,356,510,196,'#B97F48',2,-10,-6)+[90,210,330,450].map(x=>R(x,376,90,150,'#C98F52',3,2.2)).join('')+go(300,560,260,10);
 q+=[70,130,190].map(x=>ES(x,322,30,15,'#D99A4E',-4,-4)+ln(`M${x-14},320l7,-9M${x},318l7,-9`,2.2,'#9A6A3C')).join('');
 q+=kisi(c(400,{stil:'orgu',sac:'#7B4B2C',giysi:'#8E7CC3',alt:'etek',altR:'#4F6A9E',don:.4,ly:-.5,s:.68,yakin:{hedef:[384,496],el:'tut',nesne:G(0,8,1,ln('M-14,6Q0,-24 14,6',4)+S('M-22,4H22L18,52H-18Z','#F1E3C2',-3,-3)+O(0,28,8,'#D94B45',1.8))}}));
 q+=kisi(c(490,{s:.56,yas:'yasli',stil:'topuz',sac:'#C9CDD1',kas:'#aaa',gozluk:1,giysi:'#B7799A',alt:'etek',altR:'#5B6670',don:-.2,ly:-.5}));
 q+=Q.kucakta({x:590,y:600,s:.55,yas:Yt,stil:'uzun',sac:'#5A3A26',giysi:'#5AA6A6',altR:'#6A5A7E',yuz:'saskin',don:-.4,ly:-.3},{giysi:'#F7D9A8'});
 q+=kisi({x:742,y:606,s:.74,govde:'yan',yon:-1,yas:Yt,stil:'kisa',biyik:1,giysi:'#4B6A8E',atki:'#F5C833',altR:'#4B535B',yuz:'guler',yakin:{hedef:[664,268],el:'avuc',aci:80}});
 q+=p.kol+ES(626,228,40,24,'#D99A4E',-5,-5)+ln('M606,226l10,-12M620,222l10,-12M634,224l10,-12',2.4,'#9A6A3C');
 return[900,640,q,f]};
module.exports={L,Q};
