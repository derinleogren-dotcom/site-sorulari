const o=require('./ortak.js');const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta,A,H,V,N,N2,M,n3,go,ol,pan,rk,P,katman,Y}=o;const{mik,tel}=require('./a2.js').ek,{tablet}=require('./a3.js').ek,{sapka}=require('./a6.js').ek;const L={};const T_=o.TEN;
L['T.4.1.6_O03_y']=()=>{let q=A.duvar(900,640,370,'#DCEBF5','#C99560',{desen:'nokta'})+A.pencere(70,50,150,150,{perde:'#F5C842'})+A.raf(690,386,170,300,4,{t:6,dol:.55})+A.hali(420,620,660,170,['#5AA6A6','#F1E3C2','#EE8F3F']);
 // kanepe + yatan çocuk
 const kx=420,ky=470;q+=go(kx,ky,250,14)+S(rr(kx-216,ky-196,432,150,26),'#8A6FAE')+RS(kx-200,ky-96,200,46,'#9F84C4',10)+RS(kx,ky-96,200,46,'#9F84C4',10)+RS(kx-216,ky-54,432,42,'#8A6FAE',8);
 q+=RS(kx-196,ky-136,84,46,'#F5C842',16);
 q+=kisi({x:kx+92,y:ky-94,s:.86,durus:'yat',yon:1,golge:false,stil:'dik',sac:'#7B4B2C',giysi:'#5FAE55',altR:'#4A5F86',ayakTip:'corap',ayakkabi:'#fff',yuz:'normal',goz:'acik',...{yakin:{gizle:1},uzak:{gizle:1}}});
 const kp={x:kx+92,y:ky-94,s:.86,durus:'yat',yon:1};const n=nokta(kp);const[bx,by]=n.bas;q+=limb([[bx+66,by+6],[bx+92,by-46],[bx+74,by-84]],20,'#5FAE55')+rot(-6,tablet(1.05,D('M-39,8Q0,-8 39,8V28H-39Z','#8CC56C',1.4)+O(18,-14,7,'#F5C842',1.4)),bx+36,by-110)+ES(bx+74,by-90,10,10,T_);
 q+=S(rr(kx-240,ky-130,42,122,18),'#7A5F9E')+S(rr(kx+198,ky-130,42,122,18),'#7A5F9E');
 // dağınık kitap yığını
 const kt=(x,y,a,c,w=86)=>rot(a,RS(-w/2,-10,w,22,c,3,0,-3)+R(w/2-14,-6,12,14,'#fff',1,1.6),x,y);
 q+=go(760,560,110,12)+kt(730,546,0,'#D94B45',110)+kt(800,540,-12,'#5FA552',96)+kt(744,522,6,'#F5C842',98)+kt(790,512,-18,'#EE8F3F',86)+kt(740,498,-6,'#8A6FAE',90)+kt(766,474,12,'#4F9A8E',84)+kt(676,570,24,'#4F8FCB',80)+rot(-24,S('M-46,8L-40,-26L0,-16V18Z','#fff',0,0,2.2)+S('M46,8L40,-26L0,-16V18Z','#fff',0,0,2.2)+ln('M-34,-12l26,6M-34,-2l26,6M34,-12l-26,6M34,-2l-26,6',1.6,'#8FA9C0'),846,574);
 // yüzlü kitap
 const B='#3F6FB0';q+=go(300,612,120,12)+rot(-5,S('M96,-196L124,-184V8L96,14Z','#fff',0,0)+ln('M103,-190V10M110,-187V10M117,-186V8',1.6,'#B9C2CB')+RS(-96,-200,192,214,B,8,-6,-5)+R(-96,-200,26,214,koy(B,.78),6)+R(-58,-186,140,186,'none',6,2.2).replace('#3b3b3b','#9CC0E8')+S('M96,14V-34L50,14Z','#E8EEF4',0,0)+D('M50,14L58,-24L96,-34','#CFDCE8',2.2)
  +[-22,46].map((x,i)=>E(x,-112,13,17,'#fff',2.4)+O(x+1,-106,7,'#222',0)+O(x+3,-109,2.3,'#fff',0)+ln(i?`M${x-12},-142L${x+14},-132`:`M${x-14},-132L${x+12},-142`,4)).join('')+E(-38,-82,10,6,'#F3AF93',0)+E(62,-82,10,6,'#F3AF93',0)+ln('M-8,-56Q12,-74 32,-56',4)+D('M50,-92Q42,-74 50,-68Q60,-72 50,-92Z','#8CCBEE',2)
  +ln('M-96,-150L-50,-200M-96,-120L-22,-200M-96,-200L-52,-152M-88,-158Q-72,-166 -58,-190M-92,-132Q-62,-146 -36,-192',1.8,'#EDF1F5')+[[60,-170],[72,-160],[-50,-14],[20,-176],[74,-60]].map(([a,b])=>O(a,b,2.6,'#C9CDD1',0)).join(''),300,598);
 return[900,640,q]};
L['T.4.1.6_O12_y']=()=>{const te={stil:'dik',sac:'#7B4B2C',giysi:'#EE8F3F',altR:'#4A5F86'},c=[{stil:'kuyruk',sac:'#46342A',giysi:'#F5C842',altR:'#4F9A8E'},{stil:'kivir',sac:'#3b2d25',giysi:'#4F8FCB',altR:'#6B5A48'},{stil:'at',sac:'#A8693A',giysi:'#D9728A',altR:'#4F6FA8'}];
 const f=(w,h)=>R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(60,44,.55)+A.tepe(w,170,h,'#97C97C',14)+D(`M0,196H${w}V${h}H0Z`,'#A5D286',2.2);
 const plat=(x0,w,y0,yu,h)=>R(x0,y0,w-x0+6,yu,'#C98F52',0,2.4)+ln([1,2,3,4,5,6,7].map(i=>`M${x0+i*36},${y0+14}V${y0+yu}`).join(''),1.8,'#A9713A')+R(x0-4,y0-10,w-x0+12,18,'#E0B47C',1);
 const kule=(x,y,k)=>G(x,y,k,RS(-44,-190,9,190,'#D94B45',1)+RS(35,-190,9,190,'#D94B45',1)+RS(-46,-96,92,12,'#F5C842',2)+S('M-58,-186L0,-232L58,-186Z','#4F8FCB',-3,-3)+S('M44,-96C70,-92 86,-30 124,-12L118,0C80,-10 60,-60 44,-76Z','#F5C842',-2,-2));
 const p1=(w,h)=>{let q=f(w,h)+kule(210,232,.72)+plat(130,w,236,84,h);
  q+=P({x:170,y:240,s:.36,...c[0],yuz:'guler',golge:false})+P({x:252,y:240,s:.36,...c[1],yuz:'guler',golge:false,sol:{yer:[-50,-60],el:'acik',aci:170}});
  q+=[2,1,0].map(i=>RS(130-(i+1)*19,257+i*21,(i+1)*19+2,63-i*21,'#D9D6CD',0,-4,-3)).join('')+D(`M-5,320H${w+5}V${h+5}H-5Z`,'#D9CBA8',2.2);
  q=q.replace(/$/,'');q+=o.tekerlekli({x:46,y:384,s:.52,...te,yon:1,yuz:'uzgun',don:.5,ly:-.3},{renk:'#3E6FA8'});return q};
 const rampa=(w)=>S('M6,322L130,232H156V240L30,330H6Z','#E0B47C',0,-3)+S('M6,322H30L156,240V322L156,336H6Z','#C98F52',0,0)+ln('M40,322V312M76,300V322M112,276V322',2,'#A9713A');
 const p2=(w,h)=>{let q=f(w,h)+kule(250,232,.6)+plat(170,w,236,84,h)+[2,1,0].map(i=>RS(170-(i+1)*19,257+i*21,(i+1)*19+2,63-i*21,'#D9D6CD',0,-4,-3)).join('')+D(`M-5,320H${w+5}V${h+5}H-5Z`,'#D9CBA8',2.2);
  const m=parcalar({x:236,y:372,s:.44,yas:Y,stil:'kisa',sac:'#5B3A28',biyik:1,kep:'#5FA552',giysi:'#D94B45',ekose:'#8E2B27',onluk:'#A9713A',altR:'#4B535B',govde:'yan',yon:-1,yuz:'mutlu',yakin:{hedef:[188,262],el:'kavra',aci:80},uzak:{}});
  const u=[{...c[1],x:44,y:364,yon:1,h:[82,300]},{...c[0],x:112,y:378,yon:0,h:[112,276]},{...c[2],x:166,y:384,yon:-1,h:[142,268]}];
  const bs=u.map(e=>parcalar({...e,s:.46,yuz:'mutlu',...(e.yon?{govde:'yan',yakin:{hedef:e.h,el:'kavra',aci:-80*e.yon},uzak:{}}:{arkadan:1,sol:{hedef:[96,288],el:'kavra'},sag:{hedef:[130,266],el:'kavra'}})}));
  q+=m.arka+m.govde+m.bas+bs[0].arka+bs[0].govde+bs[0].bas+S('M20,318L166,226L196,232L52,328Z','#E0B47C',0,-3)+S('M20,318L52,328V338L20,328Z','#C98F52',0,0)+D('M52,328L196,232V242L52,338Z','#C98F52',2.2)+ln('M56,302L86,308M92,280L122,286M128,256L158,262',1.8,'#A9713A')+m.kol+bs[0].kol+bs[1].arka+bs[1].govde+bs[1].bas+bs[1].kol+bs[2].arka+bs[2].govde+bs[2].bas+bs[2].kol;return q};
 const p3=(w,h)=>{let q=f(w,h)+kule(60,300,.86)+D(`M-5,300H${w+5}V${h+5}H-5Z`,'#E0B47C',2.4)+ln([0,1,2,3,4,5].map(i=>`M${20+i*50},302L${i*72-30},${h}`).join(''),1.8,'#C08A50');
  const hv={sol:{yer:[-46,-76],el:'acik',aci:170},sag:{yer:[46,-76],el:'acik',aci:-170},yuz:'guler'};
  q+=P({x:56,y:330,s:.44,...c[1],...hv,don:.4})+P({x:240,y:330,s:.44,...c[0],...hv,don:-.4})+o.tekerlekli({x:134,y:378,s:.6,...te,yuz:'guler',sol:{yer:[-46,-70],el:'acik',aci:170},sag:{yer:[42,-78],el:'acik',aci:-170}},{renk:'#3E6FA8'})+P({x:248,y:392,s:.46,...c[2],...hv,don:-.4});
  q+=ES(184,104,17,17,'#D94B45',-3,-3)+ln('M168,100q16,10 32,0',2,'#fff')+ln('M168,128l-6,10M178,132l-3,11',2.4,'#5F8FB0');return q};
 return pan([p1,p2,p3],['1. kare','2. kare','3. kare'],{H:400})};
L['T.4.1.6_T16_y']=()=>{
 const p1=(w,h)=>{let q=A.sokak({w,h,zy:200,duzen:1,t:2,gok:'#B7C3CE'})+R(-5,h-70,w+10,80,'#80868C',0,2.4);
  q+=G(214,h-30,1,go(0,2,110,8)+S(rr(-92,-176,200,164,14),'#EE8F3F',-6,-5)+R(-84,-164,60,66,'#D7EEF9',6,2.2)+R(-14,-164,48,66,'#D7EEF9',4,2.2)+R(44,-164,46,66,'#D7EEF9',4,2.2)+RS(-88,-90,190,12,'#fff',0)+E(-88,-44,6,10,'#FFF3B8',2.2)+[-48,60].map(x=>O(x,-10,21,'#3b4248')+O(x,-10,9,'#C9CDD1',2)).join(''));
  q+=D(`M-5,${h-72}H112L146,${h+5}H-5Z`,'#D6D0C6',2.4);q+=RS(30,120,11,250,'#6E767E',2)+RS(8,84,56,44,'#4F8FCB',5)+R(20,98,32,16,'#fff',3,1.8)+O(27,116,3,'#fff',0)+O(45,116,3,'#fff',0);
  const a={x:86,y:h-36,s:.52,yas:Y,stil:'kisa',sac:'#46342A',giysi:'#5B7F9E',yaka:'gomlek',altR:'#4B535B',yuz:'yorgun',goz:'yanBak',don:-.2,ly:-.6,eg:-9,egBas:-6,dirsek:'asagi',sag:{hedef:[122,238],el:'normal',aci:90},sol:{}};q+=P(a)+RS(116,226,12,18,'#5a4030',3).slice(0,0)+O(104,240,6.5,'#fff',2.2)+ln('M104,240v-4M104,240h3',1.6);
  const r=A.rast(5);return q+ln([...Array(60)].map(()=>`M${r()*w|0},${r()*h|0}l-5,17`).join(''),2.2,'#5F8AAB')};
 const p2=(w,h)=>{let q=A.bahce({w,h,zy:180,duzen:9,yok:['cit','cicek']});q=R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(90,46,.6)+A.tepe(w,170,h,'#97C97C',14)+D(`M0,206H${w}V${h}H0Z`,'#A5D286',2.2)+A.cit(-6,170,226,56)+RS(166,146,16,90,'#8E5A34',1)+RS(276,146,16,90,'#8E5A34',1)+S('M182,164L206,152V236L182,232Z','#C98F52',0,0)+ln('M190,162V232M198,158V234',1.8,'#8A5A34')+D(`M182,232H276L${w+30},${h+4}H90Z`,'#E3CFA0',2.2);
  q+=P({x:226,y:356,s:.5,yas:Y,stil:'kisa',sac:'#46342A',biyik:1,giysi:'#4F9A8E',palto:'#4F9A8E',altR:'#4B535B',yuz:'guler',don:-.5,sol:{yer:[-66,40],el:'avuc'},sag:{hedef:[262,238],el:'tut',nesne:G(0,34,1,ln('M-12,-14Q0,-34 12,-14',5)+S(rr(-32,-16,64,44,9),'#8A5A34',-3,-3)+ln('M-16,-16V28M16,-16V28',2,'#5a3a20'))}});
  q+=P({x:80,y:384,s:.58,durus:'kos',yon:1,stil:'at',sac:'#7B4B2C',giysi:'#F5C842',alt:'etek',altR:'#D9728A',yuz:'guler',yakin:{yer:[74,-20],el:'acik',aci:-120},uzak:{yer:[-70,-30],el:'acik',aci:120}});return q};
 const p3=(w,h)=>{let q=R(0,0,w,h,'#C3D6E2',0,0)+A.bulut(70,40,.6,'#E4EAEF')+D(`M0,190H${w}V330H0Z`,'#4F8FB8',2.2);
  q+=S(`M${w+6},40C${w-60},24 ${w-130},50 ${w-150},116C${w-154},140 ${w-140},150 ${w-126},138C${w-120},118 ${w-92},106 ${w-74},118C${w-96},170 ${w-140},260 ${w-230},300L${w+6},330Z`,'#5FA8D3',-6,-6)+D(`M${w-150},116C${w-164},100 ${w-150},86 ${w-140},90C${w-140},66 ${w-110},60 ${w-104},52C${w-80},34 ${w-30},24 ${w+6},36V56C${w-30},44 ${w-74},58 ${w-92},76C${w-112},84 ${w-116},100 ${w-120},116C${w-120},140 ${w-146},154 ${w-150},116Z`,'#fff',2.4)+ln(`M${w-20},90C${w-50},150 ${w-90},220 ${w-140},270M${w-4},140C${w-30},200 ${w-60},250 ${w-100},290`,3,'#BFE3F5');
  q+=D(`M-5,316C60,300 130,300 190,312S270,318 ${w+5},310V${h+5}H-5Z`,'#F1DCA6',2.4)+ln(`M-5,318C60,302 130,302 190,314S270,320 ${w+5},312`,5,'#fff')+S('M214,370l7,-15l7,15l15,1l-12,9l5,14l-15,-9l-14,9l5,-14l-12,-9Z','#EE8F3F',-2,-2,2);
  q+=P({x:84,y:382,s:.62,govde:'yan',yon:1,eg:-12,stil:'kisa',sac:'#A8693A',giysi:'#D94B45',cizgi:'#fff',kol:'kisa',alt:'sort',altR:'#3F6FB0',ayakTip:'ciplak',yuz:'korkmus',bakis:[200,120],ayak:[[-34,-4],[30,0]],yakin:{yer:[52,-34],el:'acik',aci:-170},uzak:{yer:[74,-46],el:'acik',aci:-170,kat:'on'}});return q};
 return pan([p1,p2,p3],['1. film','2. film','3. film'],{H:400})};
L['T.4.1.6_T20_y']=()=>{const e={stil:'dik',sac:'#7B4B2C',giysi:'#3F7FC4',altR:'#6B5A48',s:.5},ar={stil:'kivir',sac:'#3b2d25',giysi:'#F5C842',altR:'#4A5F86',s:.5};
 const sal=(x,y,k)=>G(x,y,k,ln('M-84,0L-56,-190M84,0L56,-190M-40,0L-56,-190M40,0L56,-190',9).replace(/$/,'')+ln('M-84,0L-56,-190M84,0L56,-190',4.8,'#D94B45')+ln('M-40,0L-56,-190M40,0L56,-190',4.8,'#B53A35')+ln('M-62,-190H62',12)+ln('M-62,-190H62',7,'#D94B45'));
 const f=(w,h)=>R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(60,40,.55)+A.tepe(w,166,h,'#97C97C',14)+D(`M0,190H${w}V${h}H0Z`,'#A5D286',2.2)+A.cim(w,200,h,12);
 const p1=(w,h)=>{let q=f(w,h)+A.agac(400,220,1);q+=ln('M120,284L170,34M342,284L294,34',10)+ln('M120,284L170,34M342,284L294,34',5.6,'#D94B45')+ln('M160,34H304',12)+ln('M160,34H304',7,'#D94B45');
  const c=parcalar({...e,x:262,y:262,golge:false,durus:'oturYan',otur:92,yon:1,eg:-12,yuz:'guler',s:.5,yakin:{hedef:[272,134],el:'tut'},uzak:{gizle:1}});q+=ln('M214,36L262,226',3)+P({...ar,x:154,y:284,govde:'yan',yon:1,eg:12,yuz:'guler',yakin:{hedef:[226,176],el:'acik',aci:-90},uzak:{}})+c.arka+c.govde+rot(-12,RS(-30,-4,60,10,'#8A5A34',2),266,220)+ln('M232,36L276,216',3)+c.bas+c.kol+ln('M200,250q20,18 50,20M330,200q12,-8 18,-22',2.6,'#7FA6BB');return q};
 const p2=(w,h)=>{let q=f(w,h);q+=A.ev(330,222,180,104,{cat:'#8E5A6E',duv:'#F1E3C2'});q+=[330-52,330+52].map(a=>R(a-20,152,40,34,'#C98FB0',1,2)+ln(`M${a},152v34M${a-10},154v30M${a+10},154v30`,1.6,'#8A5B78')).join('');
  q+=sal(120,278,1.12).replace(/$/,'')+ln('M92,66V206M148,66V206',3)+RS(84,204,72,10,'#8A5A34',2);
  q+=P({...e,x:222,y:286,s:.56,durus:'uzunOtur',yon:1,golge:true,yuz:'uzgun',goz:'asagi',eg:12,diz:0}).slice(0,0);
  const x=214,y=286;q+=go(x+6,y,50,6)+(()=>{const b=parcalar({...e,s:.54,x:x,y:y+42,golge:false,durus:'ayakta',govde:'yan',yon:1,eg:14,yuz:'uzgun',goz:'asagi',egBas:6,hip:[0,-100],ayak:[[46,-80],[52,-78]],yakin:{gizle:1},uzak:{gizle:1}});return b})().arka.slice(0,0);
  const S1=.56;const bs=parcalar({...e,s:S1,x:x,y:y,golge:false,durus:'uzunOtur',yon:1,eg:16,yuz:'uzgun',goz:'asagi',yakin:{gizle:1},uzak:{gizle:1}});
  // dizler çekik: bacakları elle çiz
  const bc=(dx,c)=>limb([[x+4+dx,y-14],[x+50+dx,y-62],[x+58+dx,y-10]],21,c)+S(`M${x+48+dx},${y-16}H${x+66+dx}Q${x+86+dx},${y-10} ${x+84+dx},${y}H${x+48+dx}Z`,'#5B6670',-1,-1,2);
  const g=bs.govde;q+=bc(7,koy('#6B5A48',.85));const n=nokta({...e,s:S1,x,y,durus:'uzunOtur',yon:1,eg:16});
  q+=S(`M${x-18},${y-2}C${x-22},${y-50} ${n.gogus[0]-26},${n.gogus[1]+4} ${n.gogus[0]-14},${n.gogus[1]-28}H${n.gogus[0]+20}C${n.gogus[0]+28},${n.gogus[1]+10} ${x+22},${y-30} ${x+20},${y-2}Z`,'#3F7FC4',-3,-2)+bs.bas+bc(0,'#6B5A48')+limb([[n.omuzSag[0],n.omuzSag[1]+8],[x+22,y-44],[x+60,y-38]],14,'#3F7FC4')+O(x+66,y-37,7,T_,2.2);return q};
 const p3=(w,h)=>{let q=A.orman({w,h,zy:190,gece:1,t:4,agaclar:[[30,1],[330,1.1],[420,1.3]]});const k=parcalar({...e,x:232,y:284,s:.54,yuz:'korkmus',don:-.5,eg:4,sol:{hedef:[196,170],el:'kavra',aci:60},sag:{}});
  q+=k.arka+k.govde+k.bas+S('M120,300C132,220 132,120 118,-10H196C188,100 192,200 212,300Z','#7B5638',-10,0)+ln('M140,40q8,60 2,120M168,80q-6,60 4,130M150,210q6,30 0,60',2.2,'#543824')+k.kol;return q};
 const p4=(w,h)=>{let q=A.okulBahcesi({w,h,zy:170,duzen:1});q+=P({...e,x:160,y:288,s:.6,yuz:'kiskanc',kollar:'kavusuk',don:.6})+P({...ar,giysi:'#5FAE55',x:296,y:288,s:.6,yuz:'bagir',goz:'acik',don:-.6,sol:{yer:[-66,10],el:'acik',aci:80},sag:{yer:[50,20],el:'acik',aci:-120}});const n=nokta({...e,x:160,y:288,s:.6,don:.6}).bas;q+=[-10,30].map(d=>E(n[0]+d,n[1]+14,8,5,'#E2544A',0,'opacity=".55"')).join('')+ln(`M${n[0]-30},${n[1]-54}l-8,-10M${n[0]+30},${n[1]-54}l8,-10M${n[0]},${n[1]-60}v-12`,3,'#D94B45');return q};
 return pan([p1,p2,p3,p4],['1. resim','2. resim','3. resim','4. resim'],{H:300})};
L['T.4.1.6_T27_y']=()=>{const kz={stil:'at',sac:'#5B3A28',giysi:'#F5C842',altR:'#4F6FA8'};
 const oda=(w,h,on)=>{const d=on?'#FBE3B0':'#7F8CA8';let q=A.duvar(w,h,250,d,on?'#C08A56':'#6B6474',{desen:'duz'})+A.pencere(18,50,70,100,{dis:'gece',perde:on?'#4F9A8E':'#4A6B78'});
  q+=ln('M146,0V34',4)+(on?D('M108,64L40,250H252L184,64Z','#FFF3B8',0,K,'opacity=".5"'):'')+S('M106,66C108,44 124,34 146,34C168,34 184,44 186,66Z',on?'#EE8F3F':'#8A6A5A',-4,-2)+E(146,68,20,8,on?'#FFF8D0':'#A9AEB8');
  q+=RS(98,214,130,46,on?'#A9713A':'#6B5248',3)+ln('M163,216V258')+RS(108,132,110,76,'#33393e',5,0,0)+(on?clip('M116,140H210V198H116Z',R(116,140,94,58,'#8FD0F2',0,0)+D('M116,180Q150,160 210,178V198H116Z','#6DB35A',1.6)+O(190,154,7,'#FBD24A',1.4)+ES(146,176,10,8,'#fff',-1,-1,1.6)):'')+R(116,140,94,58,on?'none':'#14171a',2,2)+RS(148,207,30,8,'#33393e',1);
  // vantilatör
  const fx=252;q+=go(fx,346,30,5)+S(`M${fx-26},346Q${fx},330 ${fx+26},346Z`,'#C9CDD1',-1,-1)+ln(`M${fx},338V236`,8)+ln(`M${fx},338V236`,4,'#C9CDD1')+O(fx,206,31,on?'#EAF3F8':'#A9B1BC',3)+(on?[0,120,240].map(a=>rot(a,D('M0,0C-16,-10 -14,-26 2,-27C12,-22 8,-8 0,0Z','#8FB9DC',1.6),fx,206)).join('')+ln(`M${fx-18},194a22,22 0 0 1 18,-10M${fx+18},218a22,22 0 0 1 -18,10`,2.4,'#4F7FA3'):[0,120,240].map(a=>rot(a+30,S('M0,0C-14,-10 -12,-24 2,-26C12,-20 8,-8 0,0Z','#6F8FB0',-1,-1,2),fx,206)).join(''))+ln([0,30,60,90,120,150].map(a=>{const u=Math.cos(a/57.3)*30,v=Math.sin(a/57.3)*30;return`M${fx-u},${206-v}L${fx+u},${206+v}`}).join(''),1.1,'#7A828A')+O(fx,206,5,'#4B535B',1.6);
  if(on)q+=ln('M216,196q-8,-5 -16,0M214,208q-8,-5 -16,0M216,220q-8,-5 -16,0',2.4,'#7FA6BB');return q};
 const kan=(w,on)=>{const kf=on?'#C0504A':'#7A4A56';return G(110,390,.68,A.kanepe(0,0,300,kf))};
 const p1=(w,h)=>oda(w,h,1)+kan(w,1);
 const p2=(w,h)=>oda(w,h,1)+P({...kz,x:96,y:388,s:.62,govde:'yan',yon:1,yuz:'saskin',don:.4,ayak:[[-26,0],[28,0]],yakin:{yer:[40,60],el:'acik'},uzak:{yer:[-40,66],el:'acik'}});
 const p3=(w,h)=>{let q=oda(w,h,0);q+=R(w-28,-5,40,h+10,'#5F6C88',0,2.4).slice(0,0)+RS(28,196,26,36,'#EDEFF2',3)+R(35,204,12,18,'#fff',2,1.6);q+=P({...kz,giysi:'#E0B33A',x:110,y:388,s:.62,govde:'yan',yon:-1,yuz:'mutlu',don:-.3,yakin:{isaret:[44,212]},uzak:{}});return q};
 return pan([p1,p2,p3],['1. kare','2. kare','3. kare'],{H:400})};
module.exports=L;if(require.main===module)o.baski(L,o.OUT,process.argv[2]);
