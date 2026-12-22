const a=require('./a.js');const{Q,A,N,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,go,J,dz,masali,arka,serit,testi,kil,cark,kitap,kagit}=a;const L={};
L['T.4.2.5_O04_y']=()=>{let q=A.sinif({duzen:2,renk:'yesil',h:640,zy:330});
 const f={x:350,y:556,s:.92,durus:'otur',stil:'at',sac:'#7B4B2C',giysi:'#F5C842',altR:'#6A7FA8',yuz:'konus',don:-.1,sol:{hedef:[292,404],el:'acik',aci:20},sag:{hedef:[372,414],el:'normal'}};
 const m={x:520,y:556,s:.92,durus:'otur',stil:'kisa',sac:'#3b2d25',giysi:'#2F4472',altR:'#5A6470',yuz:'normal',don:.95,ly:-.3,sol:{hedef:[384,326],el:'acik',aci:150},sag:{hedef:[566,414],el:'normal'}};
 const l={x:148,y:604,s:.95,durus:'oturYan',yon:1,otur:96,stil:'kivir',sac:'#46342A',giysi:'#5FA552',altR:'#7B5B3A',bakis:[350,290],yuz:'mutlu',yakin:{hedef:[256,470],el:'acik',aci:-80},uzak:{hedef:[270,450],el:'acik',aci:-80}};
 const r={x:752,y:604,s:.95,durus:'oturYan',yon:-1,otur:96,stil:'kut',sac:'#46342A',giysi:'#F29BB2',altR:'#6E5A96',goz:'asagi',ly:.7,yuz:'normal',yakin:{kalem:[640,462],kalemRenk:'#4F8FCB'},uzak:{hedef:[664,452],el:'acik',aci:80}};
 const pf=[f,m].map(parcalar),ps=[l,r].map(parcalar);
 const mas=RS(262,404,20,150,'#A9713A',1)+RS(618,404,20,150,'#A9713A',1);
 q+=A.sanOn(350,560,.92,'#8FB6D8')+A.sanOn(520,560,.92,'#8FB6D8')+pf.map(k=>k.arka+k.govde+k.bas).join('')+go(450,596,240,12)+mas+A.sanYan(146,606,.96,'#8FB6D8',1)+A.sanYan(754,606,.96,'#8FB6D8',-1)+ps.map(k=>k.arka+k.govde).join('')+A.masa(450,392,480,100,112,'#DDB074',{i:46});
 q+=kagit(632,436,100,40,14)+ln('M632,436V476',2)+ln('M596,446h26M592,456h28M588,466h28',2.4,'#7B8894')+pf.map(k=>k.kol).join('')+ps.map(k=>k.bas+k.kol).join('');return[900,640,q]};
L['T.4.2.5_O05_y']=()=>{let q=A.sinif({duzen:1,renk:'krem',h:680,zy:330,tahta:'yesil',t:3});
 const p=parcalar({x:450,y:548,s:.84,yas:'yasli',sac:'#ECEEF0',kas:'#aaa',sakal:1,biyik:1,stil:'kel',giysi:'#7FA0C4',onluk:'#8A5F3C',altR:'#4B4F5C',yuz:'guler',don:-.15,golge:false,sol:{hedef:[318,300],el:'acik',aci:60},sag:{hedef:[585,300],el:'acik',aci:-60}});
 q+=p.arka+p.govde+[[430,262,9],[470,300,12],[440,322,7],[462,236,6]].map(([x,y,r])=>D(`M${x-r},${y}q${r*.4},${-r} ${r},${-r*.6}q${r},0 ${r*.9},${r}q${-r},${r} ${-r*1.9},${-r*.4}Z`,'#C9B29A',1.6,'#6B4A30')).join('')+p.bas;
 // bere
 q+=G(450,97,.84,S('M-52,6C-86,-6 -70,-46 -8,-48C52,-50 84,-22 62,2C40,16 -20,12 -52,6Z','#7A3B3B',-6,-5)+S('M-46,2Q0,-14 48,0V12Q0,0 -46,14Z','#5E2C2C',-2,-2)+ln('M-4,-48q2,-8 8,-10',4,'#5E2C2C'));
 q+=A.masa(450,352,640,58,130,'#C98F52')+testi(270,392,.92)+kil(440,396,.92)+cark(612,398,1)+p.kol;
 const el=(x,y)=>({hedef:[x,y],el:'acik',aci:180});
 q+=arka(120,668,.92,{stil:'orgu',sac:'#7B4B2C',giysi:'#D9728A',altR:'#4A5F86',sol:el(70,330)})+arka(790,668,.92,{stil:'kisa',sac:'#3b2d25',giysi:'#5FA552',altR:'#4A5F86',sag:el(842,330)});return[900,680,q]};
L['T.4.2.5_O08_y']=()=>{let q=A.duvar(900,620,350,'#FCE2CC','#C4A07A',{desen:'nokta'})+A.pencere(70,50,190,170,{perde:'#8CC2B4'})+A.resim(640,60,170,120,R(-85,-60,170,120,'#CDEBFA',0,0)+D('M-85,30Q-20,0 85,26V60H-85Z','#A5D286',2)+A.agac(30,46,.5))+A.raf(300,384,520,190,2,{t:4,dol:.97})+A.hali(450,600,820,150,['#5A8FBF','#F1E3C2'])+ES(110,520,84,40,'#EE8F3F')+ln('M50,504Q110,530 170,504',2.4,'#B5642A');
 const bx=450,by=372;const c={yuz:'kiskanc'};
 q+=Q.ver({x:318,y:588,s:1.06,stil:'kut',sac:'#2b2523',giysi:'#D9A32E',altR:'#4A5F86',eg:-7,...c,don:.75,yakin:{hedef:[402,382],el:'kavra',aci:-80},uzak:{hedef:[404,352],el:'kavra',aci:-80},ayak:[[24,-8],[-20,-8]]},{x:582,y:588,s:1.06,stil:'kisa',sac:'#A8764A',giysi:'#2F4472',altR:'#7A6A55',eg:-7,...c,don:-.75,yakin:{hedef:[498,382],el:'kavra',aci:80},uzak:{hedef:[496,352],el:'kavra',aci:80},ayak:[[24,-8],[-20,-8]]},
  S(rr(-54,-46,108,92,4),'#D94B45',-4,-3)+ln('M-42,-46V46',2.6,'#8E2B27')+D(`M-48,46H54V54Q0,58 -48,54Z`,'#fff',2)+ln('M-30,-30H40V30H-30Z',2,'#F1B7A8'),{yer:[450,370]});return[900,620,q]};
L['T.4.2.5_T14_y']=()=>{let q=A.sinif({duzen:3,renk:'sari',h:660,zy:300,zemin:'tahta',t:2});
 q+=go(450,506,398,136)+ES(450,498,390,132,'#4F8FCB',0,-6)+E(450,494,330,106,'none',5,'').replace('#3b3b3b','#BFDDF2')+E(450,494,200,60,'#6FA8DA',2);
 const og=kisi({x:450,y:392,s:.66,durus:'otur',otur:96,yas:'yetiskin',stil:'topuz',sac:'#7B4B2C',giysi:'#9A78BE',alt:'etek',altR:'#4B5468',yuz:'mutlu',don:-.6,kollar:'onde'});
 q+=RS(396,232,108,124,'#C98F52',6)+RS(400,302,12,88,'#A9713A',1)+RS(488,302,12,88,'#A9713A',1)+og;
 const b={durus:'bagdas',s:.94},t=[210,330];
 q+=kisi({...b,x:285,y:452,s:.86,stil:'at',sac:'#C98F3E',giysi:'#F29BB2',altR:'#5A6FA0',bakis:[180,330],yuz:'normal',kollar:'onde'})+kisi({...b,x:620,y:452,s:.86,stil:'dik',sac:'#3b2d25',giysi:'#EE8F3F',altR:'#5A6470',bakis:[180,330],yuz:'mutlu',kollar:'onde'});
 q+=kisi({...b,x:146,y:556,stil:'kivirK',sac:'#6B4028',giysi:'#fff',altR:'#D9728A',yuz:'konus',don:.6,onunde:O(146,496,30,'#D94B45',2.6)+ln('M120,484Q146,498 172,484M140,467Q132,496 144,526',2.2,'#8E2B27'),sol:{hedef:[118,504],el:'kavra',aci:-40},sag:{hedef:[174,504],el:'kavra',aci:40}});
 q+=kisi({...b,x:760,y:556,stil:'yan',sac:'#8A5A34',gozluk:1,giysi:'#4E9A57',altR:'#4A5F86',yuz:'mutlu',don:-.7,sag:{hedef:[812,316],el:'acik',aci:180},sol:{hedef:[738,520],el:'acik'}});
 q+=kisi({...b,x:450,y:640,s:.9,arkadan:1,stil:'orgu',sac:'#46342A',giysi:'#6BAFA8',altR:'#7A6A55'});return[900,660,q]};
L['T.4.2.5_T15_y']=()=>{let q=A.sinif({duzen:1,renk:'mavi',h:660,zy:360,yok:['raf'],tahta:'beyaz'})+A.dolap(820,372,130,210);
 const k=parcalar({x:400,y:590,s:1.08,stil:'kisa',sac:'#7B4B2C',giysi:'#D94B45',altR:'#4A5F86',yuz:'guler',don:.35,sag:{hedef:[524,226],el:'tut',aci:180},sol:{yer:[-30,104]}});
 const y=G(530,250,1.3,ln('M-4,-20L-30,46M-4,-20L36,46',2.4)+S('M-46,72L-34,42L36,42L48,72Z','#F1F3F5',-4,-2)+S('M-34,42L-28,28H30L36,42Z','#DDE3E7',-2,-2)+S('M-46,72H30V176H-46Z','#FBFBF8',-4,-3)+S('M30,72H48V168L30,176Z','#D5DBE0',0,0)+R(-34,92,52,48,'#7A5A44',3)+D('M-33,139V126Q-24,118 -16,124Q-6,114 4,122Q12,118 17,126V139Z','#E2B85E',2)+dz(7,i=>E(-28+i*7,130-(i%2)*5,2.6,1.8,'#7A5A2C',0))+limb([[-52,152],[52,152]],6,'#C98F52')+D('M-46,164H30V176H-46Z','#8CC56C',2));
 q+=k.arka+k.govde+k.bas+y+k.kol+arka(130,690,1.02,{stil:'uzun',sac:'#2b2523',giysi:'#F5C842',altR:'#4A5F86'})+arka(776,690,1.02,{stil:'dik',sac:'#A8764A',giysi:'#5AA6A6',altR:'#4A5F86'});return[900,660,q]};
L['T.4.2.5_T19_y']=()=>{let q=A.sinif({duzen:3,renk:'lila',h:640,zy:330,yok:['raf'],t:5});const X=[122,338,562,776],s=1.04,y=540;
 const kk=[{stil:'dik',sac:'#46342A',giysi:'#EE8F3F',altR:'#4A5F86',yuz:'bagir',goz:'acik',kas:'#F8D3AE00',don:.1,sol:{hedef:[34,310],el:'acik',aci:120},sag:{hedef:[216,322],el:'acik',aci:-120}},
 {stil:'at',sac:'#7B4B2C',giysi:'#9A6FBE',altR:'#5A6470',yuz:'konus',eg:-13,don:-.8,sol:{hedef:[262,410],el:'acik',aci:40},sag:{hedef:[372,424],el:'normal'}},
 {stil:'orgu',sac:'#2b2523',giysi:'#9FD0EE',altR:'#4F6FA8',yuz:'mutlu',don:-.35,sag:{hedef:[616,170],el:'acik',aci:180},sol:{hedef:[540,430],el:'normal'}},
 {stil:'kisa',sac:'#A8764A',giysi:'#5FA552',altR:'#7A6A55',yuz:'normal',goz:'asagi',ly:.9,sol:{hedef:[738,428],el:'kavra',aci:-30},sag:{kalem:[786,418],kalemRenk:'#D94B45'},onunde:D('M728,402H826L838,440H716Z','#fff',2.4)+ln('M777,402V440')+ln('M738,416q8,-8 14,0t14,0M790,430l10,-14l10,14Z',2,'#5B6670')}];
 kk.forEach((k,i)=>q+=A.sanOn(X[i],y+6,1.04,'#C98F52')+kisi({x:X[i],y,s,durus:'otur',...k}));
 q+=serit(900,574,640,X.map((x,i)=>[x,''+(i+1)]),36);return[900,640,q]};
L['T.4.2.5_T23_y']=()=>{let q=A.sinif({duzen:2,renk:'seftali',h:640,zy:330,dis:'yaz'})+A.sira(150,440,220,110)+A.sira(420,440,220,110)+A.sira(740,440,220,110);
 const o={x:330,y:610,s:1.12,stil:'kisa',sac:'#2b2523',giysi:'#A9B1B8',altR:'#4A5F86',yuz:'mutlu',don:.45};const g=(x,y)=>[330+x*1.12,610+y*1.12];
 const P=(...p)=>p.map(([x,y])=>g(x,y).join(',')).join(' L');
 const kol=parcalar({...o,sol:{_e:[-52,82],_u:[30,74],el:'normal',alci:1},sag:{yer:[14,112]}});
 q+=kol.arka+S(`M${P([-40,-290],[-20,-268],[20,-268],[40,-290],[52,-268],[24,-246],[-24,-246],[-52,-268])}Z`,'#8F989F',-2,-2)+kol.govde+D(`M${P([-24,-288],[0,-262],[24,-288],[30,-270],[0,-244],[-30,-270])}Z`,'#8F989F',2.2)+kol.bas+ln(`M${P([26,-282],[8,-200])}`,17)+ln(`M${P([26,-282],[8,-200])}`,11.5,'#4F8FCB')+ln(`M${P([-30,-280],[-34,-226])}`,17)+ln(`M${P([-30,-280],[-34,-226])}`,11.5,'#4F8FCB')+kol.kol+S(`M${P([-44,-232],[-20,-232],[-6,-232],[-2,-184],[-22,-180],[-42,-184])}Z`,'#4F8FCB',-4,-4)+ln(`M${P([-36,-222],[-32,-192])}M${P([-16,-222],[-14,-192])}`,2,'#2F5F93');
 q+=kisi({x:592,y:612,s:1.1,govde:'yan',yon:-1,stil:'at',sac:'#8A5A34',giysi:'#EE8F3F',altR:'#6E5A96',yuz:'uzgun',bakis:[330,250],toka:'#4F8FCB',yakin:{hedef:[505,398],el:'avuc'},uzak:{yer:[6,112]}});return[900,640,q]};
L['T.4.2.5_T28_y']=()=>{let q=A.sinif({duzen:1,renk:'pembe',h:640,zy:360,yok:['raf'],t:6})+A.raf(740,380,140,250,3,{t:2});
 const k1=parcalar({x:200,y:590,s:1.05,stil:'orgu',sac:'#A8643A',giysi:'#F5C842',kol:'kisa',yuz:'guler',don:.4,altR:'#4A5F86',sag:{hedef:[318,342],el:'acik',aci:-80},sol:{hedef:[142,420],el:'normal'}}),k2=parcalar({x:690,y:590,s:1.08,stil:'kisa',sac:'#46342A',giysi:'#4F8FCB',altR:'#5A6470',yuz:'normal',bakis:[450,440],goz:'asagi',sol:{hedef:[616,440],el:'normal'},sag:{hedef:[742,430],el:'normal'}});
 q+=[k1,k2].map(k=>k.arka+k.govde+k.bas).join('')+A.masa(450,430,840,90,130,'#D9A265');
 const f=t=>[180+540*t,414+34*4*t*(1-t)],F=t=>[180+540*t,360+40*4*t*(1-t)],n=10;const cb=(a,b,w=8,c='#E8C38A')=>ln(`M${a}L${b}`,w+4)+ln(`M${a}L${b}`,w,c);let br='';
 br+=[186,714].map(x=>go(x,492,40)+S(`M${x-26},420H${x+26}L${x+34},490H${x-34}Z`,'#D9AE72',-5,-3)+ln(`M${x-28},438H${x+28}M${x-30},456H${x+30}M${x-32},474H${x+32}`,2,'#9A7442')).join('');
 for(let i=0;i<n;i++){const a=i/n,b=(i+1)/n;br+=cb(i%2?F(a):f(a),i%2?f(b):F(b),6,'#D9AE72')}
 for(let i=0;i<=n;i++)br+=cb(f(i/n),F(i/n),6,'#D9AE72');for(let i=0;i<n;i+=2){br+=cb(F(i/n),F((i+2)/n),9);br+=cb(f(i/n),f((i+2)/n),13)}
 q+=k2.kol+br+k1.kol;return[900,640,q]};
L['T.4.2.5_T34_y']=()=>{let q=A.sinif({duzen:1,renk:'gri',h:680,zy:340,tahta:'siyah',yok:['raf'],t:2})+A.pencere(760,60,110,160,{dis:'sehir'});
 const p=parcalar({x:340,y:560,s:.86,meslek:'itfaiyeci',itfaiye:null,stil:'at',sac:'#7B4B2C',yuz:'guler',bakis:[480,500],ly:.3,sag:{yer:[36,150]},sol:{_e:[-72,86],_u:[-34,146],el:'kavra',aci:-30}});
 const kask=G(276,330,1.05,S('M-46,18C-50,-40 46,-46 50,14Q0,26 -46,18Z','#D6403A')+S('M-58,18Q0,2 62,14Q66,24 52,28Q0,18 -52,30Q-64,26 -58,18Z','#B93630',-2,-2)+D('M-34,26Q4,18 44,24L36,52Q4,46 -26,54Z','#BFE0EE',2.2)+S('M-14,-22H14V-4Q10,8 0,12Q-10,8 -14,-4Z','#F5C842',-2,-2)+ln('M0,-34V-24M-24,-26Q-32,-8 -32,8M26,-28Q34,-10 34,6',2.2,'#8E241F'));
 q+=p.arka+p.govde+p.bas+kask+p.kol;
 q+=A.masa(660,392,400,56,130,'#C98F52');
 q+=G(625,412,.86,go(0,16,92,9)+ES(0,-8,88,30,'#E9E3D2',0,-8)+[70,52,34,18].map(r=>E(0,-14,r,r*.33,'none',2.4)).join('')+E(0,-14,8,3,'#8A7F68',2)+ln('M86,-6Q120,10 146,2',17)+ln('M86,-6Q120,10 146,2',12,'#E9E3D2')+RS(142,-10,14,22,'#C9A13B',2)+RS(154,-6,30,14,'#D9B24A',2));
 q+=arka(130,686,.9,{stil:'kisa',sac:'#A8764A',giysi:'#4F8FCB'})+arka(450,686,.9,{stil:'at',sac:'#46342A',giysi:'#EE8F3F',sag:{hedef:[500,380],el:'acik',aci:180}})+arka(818,686,.9,{stil:'kivir',sac:'#2b2523',giysi:'#6BAF5B'});return[900,680,q]};
module.exports=L;
