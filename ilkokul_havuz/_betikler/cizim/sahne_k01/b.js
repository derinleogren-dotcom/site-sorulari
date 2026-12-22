const{Q,A,X,K,TEN,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta,ver}=require('./o.js');const{go}=X;const L={};
// göz koruyucu
X.gogl=(o,c='#BFE5F7',f='#5B6670')=>{const n=nokta(o),s=o.s||1,lk=o.don||0,[a,b]=n.bas,x=a+lk*14*s;return G(x,b+4*s,s,ln('M-46,0H46',7)+ln('M-46,0H46',3.4,f)+`<path d="M-36,-14H36Q40,-14 40,-6V6Q40,18 28,18H12Q4,18 0,9Q-4,18 -12,18H-28Q-40,18 -40,6V-6Q-40,-14 -36,-14Z" fill="${c}" fill-opacity=".5" stroke="${f}" stroke-width="4"/>`)};
const su=(x,y,a,b)=>X.birikinti(x,y,a,b,'#8CCBEE');
// T13
L['FB.3.1.1_T13_y']=()=>{const e={stil:'orgu',sac:'#7B4B2C',giysi:'#D94B45',altR:'#4A5F86',ayakkabi:'#fff'};
 const av=(w,h)=>X.kr(A.okulBahcesi({w:620,h,zy:210,duzen:1,zeminR:'#CFC9BE'}),170);
 return X.pan(430,[
 (w,h)=>{let q=A.sinif({w,h,zy:290,duzen:1,renk:'krem',yok:['pencere','tahta','raf']})+RS(122,36,152,186,'#fff',3)+O(198,42,5,'#D94B45',1.8)+G(198,150,1,S('M-62,0C-60,-34 -20,-40 6,-34C40,-40 64,-22 62,2C60,34 20,32 -4,34C-40,36 -64,26 -62,0Z','#DCEFFA',0,0)+S('M-38,0C-36,-20 -8,-24 6,-20C28,-22 40,-10 38,4C34,20 8,18 -4,20C-24,20 -38,14 -38,0Z','#8CCBEE',-3,-2))+A.gunes(158,78,13);
  q+=kisi({x:62,y:404,s:.78,...e,yuz:'konus',don:.35,sag:{isaret:[150,150]}});
  return q+kisi({x:148,y:548,s:.7,arkadan:1,stil:'kisa',giysi:'#5FA552',golge:false})+kisi({x:236,y:552,s:.7,arkadan:1,stil:'at',sac:'#46342A',giysi:'#F5C842',golge:false})},
 (w,h)=>{const o={x:84,y:352,s:.76,...e,yuz:'dusun',don:.4,ly:.5};const n=nokta(o);return av(w,h)+su(168,384,108,34)+kisi({...o,sag:{hedef:[n.agiz[0]+12,n.agiz[1]+18],el:'normal',aci:170},sol:{yer:[-6,118]}})},
 (w,h)=>{const o={x:76,y:362,s:.8,durus:'topuk',yon:1,...e,yuz:'normal',goz:'asagi',don:.5,ly:.7,eg:18,yakin:{hedef:[112,352],el:'tut',aci:-40,nesne:rot(30,R(-3,0,7,20,'#fff',2,1.8))},uzak:{yer:[36,86]}};
  return av(w,h)+`<g fill="none" stroke="#fff" stroke-width="4.5"><ellipse cx="184" cy="376" rx="98" ry="38"/><ellipse cx="190" cy="378" rx="66" ry="25"/></g>`+su(190,378,54,17)+kisi(o)}],['1','2','3'])};
// T24
L['FB.3.1.1_T24_y']=()=>{const w=900,h=640,zy=410;let q=A.duvar(w,h,zy,'#EADFF2','#C9A078',{desen:'lambri',zemin:'karo'})+[90,330,570].map((x,i)=>A.pencere(x+40,50,130,130,{dis:'yaz'})).join('')+ln('M0,16Q75,60 150,16T300,16T450,16T600,16T750,16T900,16',2.6)+[...Array(17)].map((_,i)=>{const x=30+i*52,y=18+20*Math.abs(Math.sin(x/150*Math.PI));return S(`M${x-15},${y}H${x+15}L${x},${y+32}Z`,['#D94B45','#F5C842','#4F8FCB','#6BAF5B'][i%4],-2,0,2)}).join('');
 // sol: yer bilimci
 q+=go(86,584,62)+RS(40,470,96,112,'#B97F48',2)+RS(30,458,116,16,'#D9A265',2)+S('M42,458L48,426L70,416L88,430L92,458Z','#9BA3AB',-4,-3)+ln('M56,430L64,444L82,438',2,'#6a727a')+S('M92,458L98,434L120,428L138,442L140,458Z','#B5654A',-4,-3)+ln('M96,446L138,450M100,438L130,436',2,'#7d3f2b');
 const cek=ln('M0,40V-34',9)+ln('M0,40V-34',5,'#B97F48')+S('M-22,-40L-14,-50H20V-34H-10Z','#9BA3AB',-2,-2,2.2);
 q+=kisi({x:222,y:590,s:.86,yas:'yetiskin',stil:'kivir',giysi:'#DCEBF5',yaka:'gomlek',yelek:'#EE8F3F',serit:'#F5E27A',altR:'#6B5A48',ayakTip:'bot',ayakkabi:'#7B4B2C',yuz:'mutlu',sag:{hedef:[286,320],el:'tut',aci:180,nesne:cek},sol:{yer:[-14,150]}});
 // orta: gök bilimci
 q+=kisi({x:436,y:590,s:.86,yas:'yetiskin',stil:'kut',sac:'#7B4B2C',giysi:'#fff',hirka:0,palto:'#2F4A7A',altR:'#46506B',yuz:'guler',sag:{hedef:[506,384],el:'normal',aci:-60}});
 const tl=ln('M560,392L522,586M560,392L598,586M560,392L562,592',10)+ln('M560,392L522,586M560,392L598,586M560,392L562,592',5.5,'#8A929A')+rot(-32,S('M-62,-13H16V13H-62Z','#fff',-0,-5)+S('M16,-18H72V18H16Z','#fff',0,-6)+RS(66,-22,14,44,'#4F8FCB',3,0,-6)+RS(-78,-8,18,16,'#4B535B',2,0,-3)+R(-30,-14,10,28,'#4F8FCB',0,2)+RS(-26,-26,40,9,'#4B535B',3,0,-2),560,366)+O(560,388,10,'#5B6670');
 q+=go(560,592,50)+tl;
 // sağ: dalgıç
 q+=go(842,584,60)+RS(790,486,104,96,'#B97F48',2)+R(794,410,96,76,'#D9F0FA',3)+R(797,424,90,60,'#8CCBEE',1,1.6)+ln('M812,484q-6,-14 2,-26M874,484q6,-16 -2,-30',3.4,'#5FA552')+D('M797,476H887V484H797Z','#E9D29A',1.4)+[[826,442,1,'#EE8F3F'],[858,460,-1,'#F5C842']].map(([x,y,m,c])=>`<g transform="translate(${x},${y}) scale(${m*.62},.62)">${S('M-20,0C-12,-16 12,-16 20,0C12,16 -12,16 -20,0ZM-18,0L-34,-12V12Z',c,-2,-2,2.6)}${O(11,-3,2.6,'#222',0)}</g>`).join('');
 const pl=k=>rot(k,S('M-7,-8H7L18,54Q0,62 -18,54Z','#F5C842',-3,0)+ln('M-4,4L-9,52M4,4L9,52',2,'#B58A1E')+R(-9,-14,18,12,'#33393e',3,2));
 q+=kisi({x:698,y:590,s:.86,yas:'yetiskin',stil:'kisa',sac:'#46342A',giysi:'#3A4048',altR:'#3A4048',ayakkabi:'#22272b',yuz:'mutlu',sol:{hedef:[654,412],el:'tut',nesne:pl(8)+G(-12,0,1,pl(20))},sag:{yer:[14,150]}})+ln('M698,238V372',3,'#F5C842')+ln('M668,240L672,366M728,240L724,366',5,'#4F8FCB');
 return[w,h,q]};
const bitki=(k=1)=>G(0,0,k,ln('M0,14V-10',2.2,'#4F8A45')+D('M0,4q-12,-2 -12,-12q12,0 12,12ZM0,-2q12,-2 12,-12q-12,0 -12,12Z','#6DB35A',1.4)+ln('M-8,14h16',2));
const defA=(k=1,c='#4F8FCB')=>G(0,0,k,D('M-46,-24H46V28H-46Z',c,2.2)+D('M-42,-27Q-20,-33 0,-25Q20,-33 42,-27V23Q20,17 0,25Q-20,17 -42,23Z','#fff',2)+ln('M0,-25V25',1.8)+G(-21,-2,.9,bitki())+G(21,-2,.9,bitki()));
// T03
L['FB.3.1.2_T03_y']=()=>{let q=A.sinif({duzen:2,renk:'mavi',h:640,zy:380,dis:'yaz',t:3});const y=586;
 q+=rot(-14,RS(-34,-46,68,88,'#5FA552',4)+R(-34,-46,10,88,'#3f7a3a',3,2),222,410)+kisi({x:160,y,s:.96,stil:'at',sac:'#46342A',giysi:'#F5C842',altR:'#4A5F86',yuz:'mahcup',goz:'acik',don:-.8,ly:.2,sag:{hedef:[204,424],el:'normal',kat:'arka'},sol:{yer:[-4,120]}});
 q+=go(478,590,50)+S('M436,470H520L508,588H448Z','#9BA3AB',-8,0)+E(478,470,42,9,'#5B6670')+[454,478,502].map(x=>ln(`M${x},488L${478+(x-478)*.75},580`,2,'#6a727a')).join('')+[[460,466],[494,464]].map(([a,b])=>S(`M${a-12},${b+3}L${a-9},${b-8}L${a-1},${b-12}L${a+9},${b-9}L${a+12},${b+2}L${a+4},${b+11}L${a-7},${b+9}Z`,'#fff',-3,-2,1.8,'#DDE3E7')+ln(`M${a-6},${b-6}L${a+1},${b-2}L${a-3},${b+5}`,1.4,'#9AA3AA')).join('');
 q+=kisi({x:396,y,s:.96,stil:'kisa',giysi:'#4F8FCB',altR:'#6B5A48',yuz:'normal',don:.5,ly:.6,sag:{hedef:[466,374],el:'tut',aci:-20},sol:{yer:[-4,120]}})+rot(18,RS(-26,-4,52,66,'#D94B45',3)+R(-26,-4,8,66,'#8E2B27',2,1.8),476,388);
 q+=kisi({x:812,y,s:.96,stil:'dik',sac:'#7B4B2C',giysi:'#5AA6A6',altR:'#5B6670',yuz:'mutlu',don:-.6,ly:.4,sol:{yer:[-2,118]}});
 q+=kisi({x:664,y,s:.96,stil:'uzun',sac:'#8A4F2B',giysi:'#D94B45',alt:'elbise',yuz:'konus',don:.5,ly:.3,onunde:G(726,384,1.05,defA(.86,'#F5C842')),sag:{hedef:[768,398],el:'kavra',aci:60},sol:{isaret:[712,392]}});
 return[900,640,q]};
// T08
L['FB.3.1.2_T08_y']=()=>X.pan(470,[
 (w,h)=>{const o={x:116,y:566,s:.86,yas:'yetiskin',stil:'topuz',sac:'#7B4B2C',giysi:'#8CCBEE',palto:'#fff',altR:'#5B6670',yuz:'mutlu',don:.2,golge:false};
  const sise=(x,y,c,k=1)=>G(x,y,k,D('M-8,-50V-28L-22,0H22L8,-28V-50Z','#EAF6FC')+clip('M-8,-50V-28L-22,0H22L8,-28V-50Z',R(-30,-20,60,24,c,0,1.6))+D('M-8,-50V-28L-22,0H22L8,-28V-50Z')+R(-11,-55,22,7,'#fff',2,2));
  const tp=D('M-9,-46H9V18Q9,30 0,30Q-9,30 -9,18Z','#EAF6FC')+D('M-9,-8H9V18Q9,30 0,30Q-9,30 -9,18Z','#6BAF5B',1.8)+R(-12,-50,24,7,'#fff',2,2);
  return A.duvar(w,h,360,'#E1EFF2','#C9CDD1',{desen:'karo'})+RS(20,96,250,10,'#8A929A',2)+sise(56,96,'#D94B45',.9)+sise(110,96,'#F5C842',.7)+sise(236,96,'#9A78BE',.95)+RS(158,46,44,50,'#fff',3)+R(164,60,32,16,'#4F8FCB',1,1.6)+kisi({...o,sag:{hedef:[178,262],el:'tut',aci:180,nesne:tp},sol:{yer:[-10,140]}})+X.gogl(o)+RS(-6,392,300,18,'#9BA3AB',2)+R(-6,410,300,70,'#fff',0)+ln('M96,412V470M196,412V470')+sise(48,392,'#4F8FCB',.9)+G(238,392,.9,ln('M-22,0H24',9)+ln('M-14,0V-62H10',7,'#4B535B')+RS(-26,-70,18,44,'#4B535B',4)+R(-28,-20,32,6,'#fff',1,2))},
 (w,h)=>{let q=R(0,0,w,h,'#6FBCE0',0,0)+D(`M0,0H${w}V40Q200,60 140,44T0,50Z`,'#9AD4EE',0)+D('M40,0L10,260H60L90,0ZM150,0L160,240H214L190,0Z','#8CCBEE',0);
  q+=D(`M-5,408Q80,384 160,404T${w+5},396V${h+5}H-5Z`,'#E9D29A')+S('M10,420C0,380 20,352 50,356C70,340 104,360 100,392C112,404 108,420 100,424Z','#9A78A0',-5,-4);
  const mc=(x,y,k,c)=>G(x,y,k,limb([[0,0],[0,-50],[-24,-84]],9,c)+limb([[0,-36],[22,-70],[20,-98]],9,c)+limb([[0,-50],[4,-104]],9,c)+limb([[-12,-66],[-34,-64]],8,c));
  q+=mc(40,366,.9,'#EE6B5A')+mc(250,412,1.15,'#F29BB2')+mc(196,420,.7,'#F5A63A')+S('M96,426C90,396 120,384 140,398C160,390 176,410 168,428Z','#D94B45',-4,-3)+[[112,412],[130,406],[150,414]].map(a=>O(...a,3,'#fff',1.4)).join('');
  q+=[[60,90,1,'#F5C842'],[96,122,1,'#F5C842'],[232,300,-1,'#EE8F3F']].map(([x,y,m,c])=>`<g transform="translate(${x},${y}) scale(${m*.6},.6)">${S('M-20,0C-12,-16 12,-16 20,0C12,16 -12,16 -20,0ZM-18,0L-34,-12V12Z',c,-2,-2,2.6)}${O(11,-3,2.6,'#222',0)}</g>`).join('');
  // dalgıç: yatay yüzen
  const s=.6,o={x:0,y:0,s,yas:'yetiskin',govde:'yan',yon:1,stil:'kisa',sac:'#46342A',giysi:'#3A4048',altR:'#3A4048',ayakkabi:'#33393e',yuz:'normal',golge:false,egBas:-52,don:.3,ly:-.1,ayak:[[-34,0],[20,-14]],yakin:{hedef:[96,-300],el:'tut',aci:-150},uzak:{hedef:[84,-316],el:'tut',aci:-150}};
  const n=nokta(o),p=parcalar(o);
  const fin=(x,y,a)=>rot(a,S('M-8,-4H8L16,46Q0,54 -16,46Z','#F5C842',-3,0)+ln('M-3,4L-7,44M3,4L7,44',1.8,'#B58A1E'),x,y);
  const [bx,by]=n.bas;
  const mask=rot(-52,G(4,0,s,S('M-38,-16H40Q46,-16 46,-6V10Q46,20 32,20H14L4,12L-6,20H-26Q-42,20 -42,8V-8Q-42,-16 -38,-16Z','#BFE5F7',-5,-3,4)+ln('M-52,0H-42M46,0H52',7)+R(-16,24,36,18,'#33393e',6,3)),bx,by);
  const tup=RS(-54,-262,26,112,'#F5C842',11,-4,0)+R(-48,-274,14,14,'#5B6670',3,2)+ln('M-41,-274Q-50,-330 -4,-334',5,'#33393e');
  const kam=G(100,-314,1,rot(-66,RS(-24,-18,48,36,'#4B535B',5)+O(0,0,11,'#8CCBEE')+O(0,0,5,'#2a3a55',1.6)+R(8,-26,14,9,'#D94B45',2,2)));
  q+=G(16,226,.74,rot(66,tup+fin(-20,0,20)+fin(12,-6,-4)+p.arka+p.govde+p.bas+mask+kam+p.kol));
  return q+[[262,60,7],[272,40,5],[256,24,9],[246,84,4]].map(([a,b,r])=>O(a,b,r,'#DDF2FB',1.8)).join('')},
 (w,h)=>{let q=R(0,0,w,h,'#F6D9C0',0,0)+A.bulut(236,44,.8,'#8D949B')+A.bulut(60,70,.6,'#fff')+G(80,20,.84,S('M60,250C100,220 130,170 150,120H184C204,170 236,224 290,250Z','#8A6A5E',-8,0)+D('M150,120C160,130 174,130 184,120L180,112H154Z','#E8542F',2)+D('M160,122C156,160 170,180 160,214C176,200 178,150 172,124Z','#EE6B3A',1.6)+S('M158,112C140,98 146,78 162,78C156,58 184,50 192,66C210,66 208,92 190,96C190,108 176,114 176,112Z','#A5ABB1',-4,-3));
  q+=S(`M-5,262C60,240 180,252 ${w+5},244V${h+5}H-5Z`,'#5B5558',0,-10)+ln('M20,300l30,-10l24,12M200,290l34,-8l20,12M30,420l40,-8l20,10M210,440l36,-10M120,274l20,-4l14,8',2.4,'#3a3538');
  const g='#C9CED4',o={x:96,y:446,s:.68,yas:'yetiskin',stil:'kisa',giysi:g,palto:0,altR:g,eldiven:'#9BA3AB',ayakTip:'bot',ayakkabi:'#5B6670',yuz:'normal',don:.2,goz:'acik',onunde:RS(104,240,74,54,'#EE8F3F',4)+R(104,254,74,8,'#fff',0,2)+ln('M126,240v-10h30v10',4),sag:{hedef:[176,270],el:'kavra',aci:50},sol:{hedef:[106,276],el:'kavra',aci:-60}};
  const n=nokta(o);const[bx,by]=n.bas;
  q+=kisi(o)+G(bx,by,.7,`<path d="M-66,66C-74,-20 -76,-88 0,-90C76,-88 74,-20 66,66Q0,86 -66,66ZM-44,-26V24Q-44,34 -34,34H38Q48,34 48,24V-26Q48,-36 38,-36H-34Q-44,-36 -44,-26Z" fill="${g}" fill-rule="evenodd" stroke="#3b3b3b" stroke-width="3.6" stroke-linejoin="round"/>`+R(-44,-36,92,70,'#F5C842',10,3.4,'fill-opacity=".28"')+ln('M-28,-20L-8,-32M-60,46Q0,64 60,46',3,'#fff'));return q}]);
// T09
L['FB.3.1.2_T09_y']=()=>{let q=R(0,0,900,620,'#CDEBFA',0,0)+A.bulut(170,80,1.1)+A.bulut(720,60,.9)+A.gunes(820,120,30)+R(-5,250,910,380,'#5FA8D3',0,2.2)+ln([...Array(26)].map((_,i)=>`M${(i*139)%880},${280+(i*47)%160}q12,-8 24,0t24,0`).join(''),2.4,'#9AD0EA');
 q+=G(200,0,1,S('M128,266C126,240 118,226 100,216C70,218 52,206 44,188C70,180 100,184 120,204C130,184 162,172 194,176C190,198 170,212 146,216C146,234 150,250 152,266Z','#4B5B70',-4,-4)+ln('M100,216Q86,202 64,194M146,216Q160,200 178,186',2,'#2f3b4b')+D('M96,268q14,-10 30,-2t30,0t28,2q-20,10 -44,8t-44,-8Z','#DDF2FB',2));
 // kabin
 q+=RS(560,196,190,250,'#fff',4)+RS(546,180,218,20,'#4F8FCB',4)+[584,664].map(x=>RS(x,226,60,54,'#BFE5F7',4)).join('')+ln('M700,180V110',6)+ln('M700,180V110',3,'#C9CDD1')+O(700,108,7,'#D94B45')+ln('M680,132h40M686,146h28',4);
 const yl=(x,y)=>'';const V={yas:'yetiskin',golge:false,s:.8,y:640,yelek:'#EE8F3F',serit:'#F5E27A'};
 const a={...V,x:200,stil:'uzun',sac:'#46342A',giysi:'#fff',yuz:'normal',don:-.6},na=nokta(a);const ex=na.bas[0]-10,ey=na.bas[1]+4;
 const sB=q;q='';q+=kisi({...a,sol:{hedef:[ex-24,ey+14],el:'tut',aci:170},sag:{hedef:[ex+26,ey+18],el:'tut',aci:-170,dirsek:'asagi'}});
 q+=G(ex,ey,1,RS(-30,-14,26,24,'#4B535B',5)+RS(4,-14,26,24,'#4B535B',5)+R(-6,-8,12,12,'#33393e',2,2)+E(-17,-2,9,9,'#8CCBEE',2)+E(17,-2,9,9,'#8CCBEE',2));
 q+=kisi({...a,sol:{hedef:[ex-30,ey+12],el:'tut',aci:170},sag:{hedef:[ex+32,ey+14],el:'tut',aci:-170}}).slice(0,0);
 const b={...V,x:440,stil:'kisa',sac:'#2F2723',giysi:'#8CCBEE',yuz:'normal',goz:'asagi',don:.1,ly:.6};
 q+=kisi({...b,sol:{hedef:[402,392],el:'kavra',aci:-60},sag:{kalem:[456,384],kalemRenk:'#D94B45'},onunde:rot(-6,D('M-44,-34H44V34H-44Z','#4F8A9A',2.2)+D('M-39,-30H39V30H-39Z','#fff',1.8)+ln('M-28,-14H20M-28,-2H12M-28,10H4',2.2,'#9AB'),438,394)});
 const c={...V,x:800,stil:'kut',sac:'#8A4F2B',giysi:'#5FA552',yuz:'normal',goz:'kapa',don:.2};const nc=nokta(c);
 q+=kisi({...c,sag:{hedef:[856,412],el:'tut',aci:-20},sol:{hedef:[812,424],el:'tut',aci:-40}})+G(nc.bas[0],nc.bas[1],.8,ln('M-54,2C-60,-86 60,-86 54,2',10)+ln('M-54,2C-60,-86 60,-86 54,2',5,'#D94B45')+RS(-66,-16,20,38,'#33393e',8)+RS(46,-16,20,38,'#33393e',8));
 q=sB+clip('M0,0H900V470H0Z',q);
 q+=S('M28,462H886C872,520 840,560 806,584H128C86,560 48,516 28,462Z','#fff',0,-14)+D('M44,496H878L868,514H54Z','#D94B45',2)+RS(20,450,872,16,'#C9853F',4)+ln('M60,450V424M300,450V424M540,450V424',5);
 q+=ln('M812,424Q836,408 856,412Q898,420 894,470V590',6)+ln('M812,424Q836,408 856,412Q898,420 894,470V590',3,'#F5C842')+kisi({...c,sag:{hedef:[856,412],el:'tut',aci:-20},sol:{hedef:[812,424],el:'tut',aci:-40}}).slice(0,0);
 q+=D('M-5,572q24,-14 48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0V625H-5Z','#5FA8D3',2.4)+ln('M100,602q12,-8 24,0t24,0M400,606q12,-8 24,0t24,0M700,600q12,-8 24,0t24,0',2.4,'#9AD0EA');
 return[900,620,q]};
// T13
L['FB.3.1.2_T13_y']=()=>{const tas=(x,y,r=15)=>S(`M${x-r},${y}C${x-r-2},${y-r} ${x-4},${y-r*1.3} ${x+3},${y-r*1.1}C${x+r+3},${y-r} ${x+r+2},${y-2} ${x+r-1},${y}Z`,'#9BA3AB',-3,-3,2.2);
 const cocuk=(o)=>({s:.9,stil:'kisa',sac:'#46342A',kep:'#D94B45',giysi:'#F5E27A',kol:'kisa',altR:'#4A5F86',...o});
 const leg=(x,y,ic)=>go(x,y+8,178,14)+S(`M${x-172},${y-64}L${x-152},${y-8}Q${x},${y+22} ${x+152},${y-8}L${x+172},${y-64}Z`,'#4F8FCB',-10,-2)+E(x,y-64,172,44,'#3F7FB8')+E(x,y-60,156,36,'#A9DBF2',2.2)+ln(`M${x-120},${y-58}q14,-7 28,0M${x+70},${y-46}q14,-7 28,0M${x-40},${y-34}q14,-7 28,0`,2.2,'#fff')+ic+ln(`M${x-160},${y-34}Q${x},${y+2} ${x+160},${y-34}`,2.2,'#2f6596');
 return X.pan(520,[
 (w,h)=>{let q=X.kr(A.bahce({w:700,h,zy:240,duzen:1}),60)+A.cicek(30,500,1,'#D94B45')+A.cicek(410,480,1,'#fff');const o=cocuk({x:216,y:398,yuz:'saskin',ly:.6,sol:{yer:[-34,60],el:'acik',aci:120},sag:{yer:[34,60],el:'acik',aci:-120}});q+=kisi(o);
  const g=clip('M0,0H437V452L290,466L150,466L0,440Z',rot(27,S('M-56,-6H58L42,22H-40Z','#C98F52',0,-6)+R(-60,-12,122,8,'#B97F48',2,2.2)+tas(-20,-11,12)+tas(8,-11,13)+tas(34,-11,12),222,434));
  return q+leg(218,498,g+E(258,462,58,9,'#A9DBF2',0)+ln('M196,460q14,-8 28,0t28,0t28,0t28,0',2.4,'#fff')+[[316,436],[326,420],[176,440]].map(([a,b])=>D(`M${a},${b}q-6,9 0,13q7,-3 0,-13Z`,'#8CCBEE',1.6)).join(''))},
 (w,h)=>{let q=X.kr(A.bahce({w:700,h,zy:240,duzen:2,cati:'#C9553F',evR:'#F8E3B4'}),200)+A.cicek(24,470,1,'#F5C842')+A.cicek(416,500,1,'#F29BB2');const o=cocuk({x:220,y:398,yuz:'guler',ly:.5,don:.1,sol:{yer:[-30,100]},sag:{yer:[30,100]}});q+=kisi(o);
  return q+leg(218,498,E(218,456,122,14,'#8CC4DF',0)+S('M100,430H336L318,456H118Z','#C98F52',0,-7)+RS(92,422,252,12,'#B97F48',3)+tas(160,423,14)+tas(216,423,16)+tas(272,423,14)+ln('M96,460q14,-7 28,0M308,460q14,-7 28,0',2.4,'#fff'))}])};
// T14
L['FB.3.1.2_T14_y']=()=>{let q=A.sinif({duzen:3,renk:'yesil',h:640,zy:390,yok:['raf','pano'],t:2})+A.pano(40,56,240,150,4);const cup=(x,y,h2,tas)=>{const d=`M${x-34},${y-92}L${x-28},${y}H${x+28}L${x+34},${y-92}`;return D(d+'Z','#F2FAFD',0)+clip(d+'Z',R(x-40,y-h2,80,h2+4,'#7FC4E8',0,1.8))+ln(`M${x-31.5},${y-52}H${x+31.5}`,5,'#D9322B')+ln(d,3)+(tas?D(`M${x-36},${y-94}Q${x},${y-104} ${x+36},${y-94}C${x+46},${y-60} ${x+40},${y-30} ${x+44},${y}H${x+34}L${x+35},${y-90}H${x-35}L${x-34},${y}H${x-44}C${x-40},${y-40} ${x-46},${y-60} ${x-36},${y-94}Z`,'#7FC4E8',1.8)+X.birikinti(x,y+8,84,14,'#7FC4E8')+clip(d+'Z','')+ln(`M${x-28},${y}H${x+28}`,3):'')};
 const srh=(a,m=1,c='#fff')=>`<g transform="scale(${m},1)">`+rot(a,ln('M-6,-34C-34,-34 -34,20 -8,18',9)+ln('M-6,-34C-34,-34 -34,20 -8,18',4.4,c)+S('M-6,-44H34L52,-52L44,-28C50,0 46,30 40,34H0C-10,20 -8,-10 -6,-44Z',c,-6,-2)+ln('M0,-26H40',2,'#4F8FCB'),6,0)+'</g>';
 const T1=(p,ic)=>p;const y=640;
 const a={x:120,y:648,s:1,stil:'orgu',sac:'#7B4B2C',gozluk:1,giysi:'#4F8FCB',yuz:'normal',don:.7,ly:.1,eg:30,hipKay:0};
 const pa=parcalar({...a,sag:{hedef:[158,404],el:'tut',aci:-80},sol:{hedef:[92,456],el:'normal'}});
 const b={x:440,y:640,s:1,stil:'dik',giysi:'#5FA552',yuz:'saskin',don:.3,ly:.5},pb=parcalar({...b,sag:{hedef:[482,330],el:'tut',aci:-60},sol:{hedef:[404,456],el:'normal'}});
 const c={x:744,y:640,s:1,stil:'kuyruk',sac:'#46342A',giysi:'#9A78BE',yuz:'mutlu',don:-1,ly:-.1},pc=parcalar({...c,sag:{hedef:[800,384],el:'tut',aci:-60,dirsek:'asagi'},sol:{hedef:[704,456],el:'normal'}});
 q+=pa.arka+pa.govde+pa.bas+pb.arka+pb.govde+pb.bas+pc.arka+pc.govde+pc.bas+A.masa(450,448,890,96,110,'#D9A265',{i:36});
 const ak=(x,y0,y1)=>ln(`M${x},${y0}V${y1}`,8,'#4F9CC8')+ln(`M${x},${y0}V${y1}`,5,'#7FC4E8');
 q+=cup(242,496,52)+ak(254,412,442)+ak(560,342,408)+cup(560,500,92,1)+cup(848,498,30)+ak(856,394,466);
 q+=G(186,396,.84,srh(30))+pa.kol+G(508,334,.95,srh(40,1,'#F5C842'))+pb.kol+G(808,384,.8,srh(34,1,'#F29BB2'))+pc.kol;
 return[900,640,q]};
// T16
L['FB.3.1.2_T16_y']=()=>{let q=R(0,0,900,640,'#DDE3E8',0,0)+S('M0,0H900L760,96H140Z','#C3CBD2',0,0)+S('M0,640H900L760,544H140Z','#B4BDC5',0,0)+D('M0,0L140,96V544L0,640Z','#CFD6DC')+D('M900,0L760,96V544L900,640Z','#CFD6DC')+R(140,96,620,448,'#EEF2F5',0);
 q+=[[156,254,184,130],[156,396,184,134],[560,396,184,134],[352,396,196,134]].map(([x,y,w,h])=>RS(x,y,w,h,'#fff',8,-5,-4,2.2)+[[10,10],[w-10,10],[10,h-10],[w-10,h-10]].map(([a,b])=>O(x+a,y+b,2.6,'#9BA3AB',1.2)).join('')).join('');
 const tt=(x,y,w)=>ln(`M${x},${y}v-14h${w}v14`,10)+ln(`M${x},${y}v-14h${w}v14`,5.5,'#4F8FCB');q+=tt(196,470,100)+tt(400,500,100)+tt(604,500,100)+ln('M40,120V260M40,380V520',10)+ln('M40,120V260M40,380V520',5.5,'#4F8FCB')+R(190,290,60,34,'#4B535B',4,2.2)+[0,1,2].map(i=>O(270+i*18,298,5,['#D94B45','#F5C842','#6BAF5B'][i],1.8)+O(270+i*18,316,5,'#C9CDD1',1.8)).join('');
 // pencere
 q+=G(-196,-20,1.0,O(446,218,92,'#9BA3AB')+clip(el(446,218,74,74),R(360,130,180,180,'#1d2640',0,0)+[[400,170],[430,156],[470,170],[496,190],[394,206],[450,190]].map(a=>O(...a,2.2,'#fff',0)).join('')+S(el(470,350,130,130),'#4F9CD8',-6,-6)+D('M420,250C440,232 470,240 476,254C500,250 510,270 498,284L440,300ZM386,268l16,-6l8,14l-16,8Z','#7FBF63',1.6)+ln('M410,262q24,-14 50,-6M470,244q20,-2 34,8',4,'#fff'))+O(446,218,74,'none')+[0,45,90,135,180,225,270,315].map(a=>O(446+83*Math.cos(a/57.3),218+83*Math.sin(a/57.3),3.4,'#5B6670',1.2)).join(''));
 // fide kutusu (sağ duvara sabit)
 q+=G(0,-56,1,RS(612,330,140,54,'#fff',5)+R(622,340,120,12,'#8E6A4C',2,1.8)+RS(600,376,164,12,'#9BA3AB',3)+[636,660,684,708,730].map((x,i)=>G(x,340,.95+(i%2)*.2,ln('M0,0V-30',3,'#4F8A45')+D('M0,-12q-16,-2 -17,-16q16,0 17,16ZM0,-20q16,-2 17,-16q-16,0 -17,16ZM0,-28q-9,-6 -4,-16q9,4 4,16Z','#6DB35A',1.6))).join('')+RS(612,250,140,16,'#FBF2C4',4));
 // Murat Bey süzülüyor
 const o={x:0,y:0,s:.8,yas:'yetiskin',govde:'yan',yon:1,stil:'kisa',sac:'#2F2723',giysi:'#3F6FB0',altR:'#3F6FB0',ayakTip:'corap',ayakkabi:'#fff',yuz:'mutlu',don:.2,golge:false,ayak:[[-88,-34],[-30,-6]],uzak:{hedef:[158,-346],el:'normal',aci:-90},yakin:{hedef:[126,-300],el:'tut',aci:-90,nesne:G(6,-6,1,S('M-22,-16Q0,-24 20,-14Q26,6 18,24Q0,30 -20,24Q-28,4 -22,-16Z','#A9DBF2',-4,-3)+R(18,-4,10,12,'#D94B45',2,2)+ln('M28,2Q46,2 52,14',4.4)+ln('M28,2Q46,2 52,14',2,'#fff'))}};
 q+=G(400,536,1,rot(12,kisi(o)+R(-20,-300,16,12,'#fff',2,1.8)));
 return[900,640,q]};
// T48
const testi=(k=1,o={})=>G(0,0,k,ln('M26,-84C62,-84 60,-44 34,-40',11)+ln('M26,-84C62,-84 60,-44 34,-40',5.5,'#C9743F')+S('M-16,-98H16L14,-80C46,-66 50,-22 22,0H-22C-50,-22 -46,-66 -14,-80Z','#C9743F',-7,-3)+RS(-20,-104,40,10,'#B5622F',3)+ln('M-39,-46L-28,-54L-17,-46L-6,-54L6,-46L17,-54L28,-46L39,-54M-38,-30Q0,-22 38,-30',2.6,'#F3D7B5')+(o.cat?ln('M-14,-78L-4,-62L-16,-44L2,-24L-6,-2M-4,-62L18,-56L38,-62M2,-24L30,-20',2.2,'#6b3518'):''));
L['FB.3.1.2_T48_y']=()=>{const e={yas:'yetiskin',stil:'at',sac:'#8A5530',giysi:'#8CC4DF',yelek:'#D9C39A',altR:'#7B6A4E',ayakTip:'bot',ayakkabi:'#7B4B2C'};
 return X.pan(440,[
 (w,h)=>{let q=A.duvar(w,h,310,'#E8E0EE','#C9B49A',{zemin:'karo',desen:'badana'})+A.resim(16,34,70,56,D('M-30,14Q-10,-20 6,0T30,14V30H-30Z','#D9A265',1.8),'#8A6FAE')+A.resim(200,34,76,56,D('M-24,18C-20,-6 -8,-16 0,-20C8,-16 20,-6 24,18Z','#5AA6A6',1.8),'#8A6FAE');
  q+=RS(108,300,86,116,'#7B5B8A',2)+RS(100,290,102,14,'#9A7BAA',2)+G(151,288,.84,testi(1,{cat:1}))+`<rect x="106" y="178" width="90" height="112" fill="#DFF3FB" fill-opacity=".35" stroke="#3b3b3b" stroke-width="2.6"/>`+ln('M114,214L134,188M114,232L128,214',2.4,'#fff');
  q+=kisi({x:50,y:416,s:.6,...e,yuz:'konus',don:.5,sag:{hedef:[98,236],el:'acik',aci:-90},sol:{yer:[8,150]}});
  return q+kisi({x:258,y:412,s:.52,yas:'yetiskin',stil:'kel',sac:'#8a6a4a',giysi:'#5FA552',altR:'#46506B',yuz:'mutlu',don:-.6,ly:.1})+kisi({x:230,y:432,s:.52,stil:'kut',sac:'#46342A',giysi:'#F5C842',alt:'etek',altR:'#D9728A',yuz:'guler',don:-.6,ly:-.1})},
 (w,h)=>{let q=R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(210,50,.8)+A.gunes(50,50,20)+A.tepe(w,170,h,'#D9BE86',20)+D(`M-5,190H${w+5}V${h+5}H-5Z`,'#E3C88F')+D('M22,232H270L300,420H-12Z','#A97C4C')+D('M36,252H258L280,408H8Z','#C99A62',2)+ln('M22,232L36,252M270,232L258,252',2)+[[22,232],[270,232]].map(([x,y])=>ln(`M${x},${y+8}V${y-22}`,6)+ln(`M${x},${y+8}V${y-22}`,3,'#F5C842')).join('')+ln('M22,216H270',2,'#D94B45')+[[60,300],[120,380],[230,300],[40,380],[250,370]].map(([x,y])=>O(x,y,4,'#8A6238',1.4)).join('');
  q+=clip(`M0,0H${w}V372Q230,362 212,378Q190,366 170,378Q160,370 140,374H0Z`,rot(34,testi(.9),188,382))+ln('M136,376Q150,364 168,376T204,374T244,372',2.4)+E(190,384,58,8,'#B5864E',0);
  return q+kisi({x:74,y:398,s:.74,...e,hasir:0,durus:'topuk',yon:1,yuz:'normal',goz:'asagi',don:.4,ly:.7,eg:16,yakin:{hedef:[152,308],el:'tut',aci:-60,nesne:rot(-50,RS(-4,-16,8,30,'#B97F48',2,-2,0,2)+R(-7,14,14,8,'#9BA3AB',1,1.8)+S('M-7,22H7L9,42H-9Z','#F1E3C2',-2,0,1.8))},uzak:{hedef:[118,366],el:'normal'}})},
 (w,h)=>{const p=parcalar({x:140,y:430,s:.7,...e,durus:'otur',otur:118,yuz:'normal',goz:'asagi',ly:.6,sol:{hedef:[112,284],el:'normal',aci:-90},sag:{hedef:[174,262],el:'tut',aci:80}});
  const yari=D('M-16,0H18C36,-14 44,-34 42,-52L26,-44L14,-58L2,-40L-12,-56L-26,-38L-41,-50C-44,-30 -36,-12 -22,0Z','#C9743F')+ln('M-32,-24L-20,-32L-8,-24L6,-32L20,-24L34,-32',2.4,'#F3D7B5');
  const kr=(x,y,a,d)=>rot(a,S(d,'#C9743F',-3,-2,2.2),x,y);
  return A.oda({w,h,zy:300,duzen:2,renk:'mavi',yok:['pencere','raf','resim']})+A.raf(14,140,110,104,2,{t:4})+A.pencere(168,36,90,100,{dis:'yaz'})+A.sanOn(140,430,.85)+p.arka+p.govde+p.bas+A.masa(143,290,270,64,76,'#D9A265')+G(142,330,.86,yari)+kr(52,330,10,'M-16,8L-10,-12L12,-10L16,10Z')+kr(80,346,-20,'M-12,8L0,-12L14,8Z')+kr(214,344,30,'M-14,6L-6,-12L14,-6L8,12Z')+kr(164,262,8,'M-14,14L-12,-10L10,-14L14,8L2,18Z')+RS(234,300,16,30,'#fff',3)+D('M237,300L242,284L247,300Z','#D94B45',2)+p.kol}],['1. resim','2. resim','3. resim'])};
module.exports=L;
