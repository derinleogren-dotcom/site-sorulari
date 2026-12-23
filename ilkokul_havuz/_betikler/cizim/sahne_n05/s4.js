const c=require('./c.js');const{A,Q,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,bebek,go,C,k,p,n,Y,yt,dede,nine,all,pan,r3,r2,kay,ses,J,H,o18:{N:N18},o6:{N:N6},n3,N1,y7}=c;require('./s1.js');require('./s2.js');require('./s3.js');
const L={};
L['HB.2.3.2_T29_y']=()=>{const fon=(w,h,d='#F1E4CC')=>A.duvar(w,h,310,d,'#C9C3B8',{desen:'lambri',ah:110,zemin:'karo'});
 const pos=(x,y)=>S(`M${x-24},${y-78}L${x+24},${y-78}L${x+30},${y}H${x-30}Z`,'#F5F1E6',-4,-3)+ln(`M${x-12},${y-78}q2,-22 12,-22t12,22`,4);
 return pan(1080,540,[(w,h)=>{let q=fon(w,h)+A.kapi(190,310,112,240,'#8E5A34')+RS(180,314,132,20,'#5FA552',3)+R(74,120,52,70,'#fff',2,2.2)+O(100,150,14,'#F5C842',2);
   q+=k('kerem',{x:98,y:h-20,s:.76,yuz:'normal',don:.6,ly:.4,sag:{hedef:[176,300],el:'acik',aci:-40}});
   return q+go(224,h-58,46,6)+G(224,h-82,.72,N1.muzkabuk())+ln('M192,322v22M206,336v26',2.6,'#8A939B')},
  (w,h)=>{let q=fon(w,h,'#DCE7EE')+RS(30,60,214,262,'#8A939B',3,0,0)+R(44,74,186,248,'#F3EBD9',0,2.4)+R(56,86,162,160,'#CFE6F2',2,2)+ln('M56,276H218',5,'#8A939B')+RS(-20,74,64,248,'#C9CDD1',0,-8,0)+RS(230,74,30,248,'#C9CDD1',0,-6,0)+R(256,176,24,44,'#EDF2F5',4,2)+O(268,190,5,'#D94B45',1.6)+O(268,206,5,'#5FA552',1.6);
   const a={x:128,y:h-50,s:.66,yas:Y,stil:'uzun',sac:'#A8733F',giysi:'#4F9A6A',palto:'#4F9A6A',altR:'#5B6670',yuz:'guler',don:.5};
   q+=yt({...a,sol:{yer:[-24,140],el:'tut'},sag:{yer:[24,140],el:'tut'}});const m=nokta({...a,sol:{yer:[-24,140],el:'tut'},sag:{yer:[24,140],el:'tut'}});
   q+=pos(m.elSol[0],m.elSol[1]+94)+pos(m.elSag[0],m.elSag[1]+94);
   return q+k('kerem',{x:290,y:h-16,s:.74,yuz:'guler',don:-.6,bakis:[130,180],sol:{hedef:[236,260],el:'acik',aci:170}})},
  (w,h)=>{let q=fon(w,h,'#F6E0D6')+R(38,70,116,244,'#fff',2)+R(48,80,96,234,'#6b5a4c',0,2.4);
   q+=clip('M48,80H144V314H48Z',yt({x:102,y:372,s:.48,...dede,stil:'kel',giysi:'#8A9B6E',altR:'#6B5B4A',yuz:'kiskanc',goz:'acik',don:.7}))+D('M48,80H144V314H48Z')+D('M48,80L84,94V330L48,314Z','#4F7FA8')+O(76,212,4,'#F5C842',1.8);
   q+=O(286,150,22,'#EE8F3F')+ln('M264,150H308M286,128V172M270,135q16,15 0,30M302,135q-16,15 0,30',2)+ln('M318,120l14,-12M322,150h16M318,178l14,12',4,'#D94B45')+ln('M262,186Q236,220 232,262',2.6,'#8A939B','','').replace('/>',' stroke-dasharray="8 8"/>');
   return q+k('kerem',{x:204,y:h-18,s:.78,yuz:'guler',don:.4,bakis:[286,150],sol:{yer:[-40,60]},sag:{hedef:[254,236],el:'acik',aci:-150}})}],r3)};
L['HB.2.3.2_T30_y']=()=>{const w=1040,h=640;let q=R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(180,70,.9)+A.tepe(w,300,h,'#97C97C',24)+A.agac(60,340,1);
 // ev, açık kapı
 q+=RS(560,110,470,240,'#F8E3B4',0,-20,0)+S('M530,116L600,20H1010L1060,116Z','#C9553F',-8,-3)+A.pencere(850,160,120,110,{dis:'yaz',perde:'#4F8FCB'});
 q+=R(640,142,118,208,'#fff',2)+R(650,152,98,198,'#6b4f3d',0,2.4)+D('M748,152L786,168V372L748,350Z','#8E5A34')+O(756,262,4,'#F5C842',1.6);
 q+=R(-5,350,w+10,h,'#D6D0C6',0)+ln('M0,430H1040M0,520H1040M200,350L120,640M420,350L380,640M640,350L660,640M860,350L940,640',1.5,'#BDB6AA');
 const kut=(x,y,a=70,b=56)=>RS(x-a/2,y-b,a,b,'#D9A860',3,-6,-3)+R(x-6,y-b,12,b,'#F1E3C2',0,1.8);
 q+=yt({x:696,y:352,s:.4,stil:'topuz',sac:'#46342A',giysi:'#5FA552',alt:'etek',altR:'#5B6670',yuz:'guler',don:-.2,golge:false,sol:{hedef:[672,240],el:'kavra',aci:-60},sag:{hedef:[722,240],el:'kavra',aci:60},onunde:kut(697,254,46,34)});
 // kamyon: arkası sağa açık
 q+=go(220,470,250,16)+RS(30,140,360,270,'#F3F1EC',6,-10,-5)+R(60,170,300,110,'#4F8FCB',4,0)+D('M130,250V212L170,184L210,212V250Z','#fff',2.4)+RS(228,200,60,50,'#F5C842',3)+RS(390,150,16,262,'#5B6670',2)+D('M406,160L452,140V430L406,412Z','#DCE0E3')+S('M30,410H-60V260Q-60,236 -36,236H30Z','#EE8F3F',-5,-5)+D('M-40,252H16V320H-52Z','#CFEAF4')+RS(-60,410,470,18,'#4B535B',2)+[70,320].map(x=>O(x,436,34,'#3b4046',3)+O(x,436,14,'#C9CDD1',2.4)).join('');
 q+=D('M410,414L510,470H490L406,428Z','#C9CDD1');
 // sandalye taşıyan adam eve doğru
 const m={x:560,y:486,s:.62,yas:Y,durus:'yuru',yon:1,stil:'kisa',sac:'#46342A',biyik:1,giysi:'#5AA6A6',altR:'#5B6670',yuz:'mutlu'},g=nokta(m).gogus;
 const z=parcalar({...m,yakin:{hedef:[g[0]+48,g[1]+44],el:'tut',aci:-70},uzak:{hedef:[g[0]+84,g[1]+30],el:'tut'}});
 q+=z.arka+z.govde+z.bas+A.sanYan(g[0]+66,g[1]+94,.62,'#B97F48',-1)+z.kol;
 // kızlar
 const ay=N6.ayi(0,14,.62);
 q+=kisi({x:352,y:612,s:.82,stil:'kisaK',sac:'#E3B34F',giysi:'#5B9BD5',alt:'elbise',altR:'#5B9BD5',yuz:'normal',govde:'yan',yon:-1,don:-.6,dirsek:'asagi',yakin:{hedef:[322,452],el:'kavra',aci:60,nesne:ay},uzak:{gizle:1}});
 q+=k('defne',{x:140,y:614,s:.86,govde:'yan',yon:1,yuz:'guler',don:.6,yakin:{hedef:[208,410],el:'acik',aci:-120}});
 return[w,h,q]};
L['HB.2.3.2_T31_y']=()=>{const w=980,h=640;let q=A.okulBahcesi({w,h,duzen:1,zy:300,bina:'#EBC3A4'});
 q+=G(214,92,1,D('M0,0C-14,-18 -34,-16 -44,-4C-28,-6 -16,2 -6,12C-2,20 14,20 22,8L34,4L22,0C18,-8 8,-8 0,0Z','#6E8CA8',2.4)+D('M0,4C6,-22 26,-28 38,-24C30,-12 22,6 8,12Z','#54718c',2.2)+O(22,3,1.8,'#222',0));
 q+=RS(618,40,13,300,'#A9B1B8',2)+O(624.5,34,9,'#F5C842',2.4)+require('../sahne_k10/h.js').h.bayrak(631,52,112);   // tören: göndere çekilmiş Türk bayrağı
 const e={x:190,y:606,s:.98,yuz:'normal',eg:7,egBas:-4,don:.2,ly:-1,bakis:[230,60]};
 const[eo,ec]=N6.cep({...C.efe,x:190,y:606,s:.98,yuz:'normal',eg:7,hip:[6,-168],cepDx:7,don:.25,ly:-1});q+=kisi(eo)+ec;
 q+=k('zeynep',{x:490,y:606,s:.98,yuz:'normal',don:0,ly:0});
 q+=k('mert',{x:790,y:606,s:.98,durus:'bagdas',yuz:'normal',don:0});
 return[w,h,q]};
L['HB.2.3.2_T32_y']=()=>{const w=980,h=640;let q=A.bahce({w,h,duzen:2,cati:'#8E5A6E',evR:'#F3E3BF',zy:290,yok:['cit']})+c.citB(-10,w+10,372,84,'#C98F52');
 // leğen
 q+=go(600,592,150,16)+S('M462,484H738L706,584Q600,604 494,584Z','#4F8FCB',-10,-4)+E(600,484,138,26,'#3E76AF')+E(600,488,122,19,'#BFE5F7',2.2)+ln('M540,486q14,-8 28,0t28,0M620,494q12,-6 24,0',2.4,'#fff')+RS(446,474,34,14,'#4F8FCB',6)+RS(720,474,34,14,'#4F8FCB',6);
 // havlu
 q+=go(846,594,82,10)+S('M776,560Q774,540 794,540H900Q916,540 916,558V584Q916,594 902,594H790Q776,594 776,580Z','#fff',-4,-6)+ln('M778,566H914M784,552H908',2,'#A9B8C4')+ln('M870,541V594M884,541V594',4,'#8CC5E8');
 // top çamurlu
 const b={x:240,y:606,s:1};const X=240,Y0=420;
 const m=p('mert',{...b,yuz:'mahcup',goz:'asagi',ly:.5,sol:{hedef:[186,424],el:'kavra',aci:-70},sag:{hedef:[294,424],el:'kavra',aci:70}});
 const top=O(X,Y0,52,'#fff')+clip(el(X,Y0,52,52),D(`M${X},${Y0-20}l19,14l-7,22h-24l-7,-22Z`,'#3b3b3b',1.5)+ln(`M${X},${Y0-20}V${Y0-52}M${X+19},${Y0-6}l30,-10M${X-19},${Y0-6}l-30,-10M${X+12},${Y0+16}l18,26M${X-12},${Y0+16}l-18,26`,2)+D(`M${X-60},${Y0-20}Q${X-40},${Y0-44} ${X-22},${Y0-30}Q${X-6},${Y0-54} ${X+14},${Y0-36}Q${X+36},${Y0-46} ${X+60},${Y0-14}V${Y0+60}H${X-60}Z`,'#8A5A34',2.2)+D(`M${X-10},${Y0-6}q14,-10 22,4q2,12 -12,12q-14,-2 -10,-16Z`,'#fff',1.8)+D(`M${X+18},${Y0+22}q12,-4 14,6q-6,8 -14,-6Z`,'#fff',1.6)+ln(`M${X-36},${Y0+4}q6,10 2,20M${X-22},${Y0+26}q8,6 18,4M${X+30},${Y0-8}q6,8 2,16`,2.4,'#5f3b20'))+O(X,Y0,52,'none');
 q+=m.arka+m.govde+m.bas+top+m.kol+[[212,492,1],[246,508,1.2],[274,490,.9],[230,540,1]].map(([x,y,s])=>G(x,y,s,D('M0,-14C6,-4 8,0 7,5C5,11 -5,11 -7,5C-8,0 -6,-4 0,-14Z','#8A5A34',1.8))).join('')+E(240,612,60,9,'#8A5A34',2);
 return[w,h,q]};
L['HB.2.3.2_T33_y']=()=>{const w=1040,h=640;let q=R(0,0,w,h,'#EBD6B4',0,0)+ln([50,110,170,230,290].map((y,i)=>`M0,${y}H${w}`+[...Array(12)].map((_,j)=>`M${j*100+(i%2)*50},${y-60}V${y}`).join('')).join(''),1.5,'#D2B98F');
 q+=A.pencere(60,70,130,120,{perde:'#5FA552'})+A.pencere(860,70,130,120,{perde:'#5FA552'})+R(-5,470,w+10,h,'#D6D0C6',0)+ln('M0,540H1040M0,600H1040',1.5,'#BDB6AA');
 // kapı açık, platform y=330
 q+=R(230,70,170,260,'#fff',3)+R(242,82,146,248,'#6b5a4c',0,2.4)+D('M388,82L440,60V352L388,330Z','#4F8FCB')+D('M400,100L428,88V200L400,206Z','#CFEAF4',2)+S('M200,70H430L414,44H216Z','#C9553F',0,-3);
 q+=D('M140,330H560V480H140Z','#C9C0AE')+R(140,326,420,14,'#DCD5C6',0,2.4);
 // merdiven solda
 [0,1,2,3].forEach(i=>{q+=D(`M${156-i*8},${352+i*38}H${396}V${380+i*38}H${156-i*8}Z`,'#A9A08F')+D(`M${160-i*8},${340+i*38}H396V${353+i*38}H${152-i*8}Z`,'#EDE7DB',2.4)});
 // rampa sağda: yandan aşağı
 q+=D('M430,340H560L900,520H700Z','#B7B0A3')+D('M430,340L700,520V540L430,480Z','#A39C8E')+ln('M480,362L596,362M540,400L660,400M610,446L740,446M668,486L812,486',2,'#8f887b')+D('M700,520H900V530H700Z','#A39C8E',2.2);
 q+=ln('M560,340V262M660,392V314M760,446V368M860,498V420M560,262L860,420',9)+ln('M560,340V262M660,392V314M760,446V368M860,498V420M560,262L860,420',4.6,'#8A939B');
 q+=H.bis(634,462,.72,'#D94B45',1,10);
 // baba + puset (rampanın dibinde, sola bakar)
 q+=`<g transform="translate(784,604) scale(-1,1)">${c.puset(0,0,1,0)}</g>`+yt({x:930,y:612,s:.78,govde:'yan',yon:-1,stil:'kisa',sac:'#46342A',biyik:1,giysi:'#fff',yaka:'gomlek',altR:'#5B6670',yuz:'uzgun',don:-.6,bakis:[640,380],yakin:{hedef:[888,446],el:'tut'},uzak:{hedef:[884,448],el:'tut'}});
 q+=k('yusuf',{x:300,y:618,s:.84,yuz:'mahcup',don:.6,bakis:[640,420],sag:{yer:[16,120],el:'tut',nesne:N6.kask(6,34,.8,'#4F8FCB')}});
 return[w,h,q]};
L['HB.2.3.2_T36_y']=()=>{const w=1000,h=640;let q=A.park({w,h,duzen:3,yok:['yol','cicek']})+H.kaydirak(860,420,.8);
 // kum havuzu
 q+=D('M40,430H620L690,620H-30Z','#F0DDA6')+D('M40,430H620L690,620H-30Z','none',16)+D('M40,430H620L690,620H-30Z','none',10,'#B97F48');
 const kova=(x,y,f,s=1)=>G(x,y,s,ln('M-22,-40Q0,-74 22,-40',4)+S('M-25,-42H25L18,0H-18Z',f,-4,-2)+E(0,-42,25,6,koy(f,.7)));
 const kur=(x,y,a,f,s=1)=>rot(a,ln('M0,0V-40',8)+ln('M0,0V-40',4,f)+S('M-11,-2H11V16Q0,32 -11,16Z',f,-2,-2)+ln('M-7,-42H7',8)+ln('M-7,-42H7',4,f),x,y,s);
 // kale
 const kl='#E3C27A';q+=S('M236,566L252,500H414L430,566Q332,580 236,566Z',kl,-8,-3)+[262,404].map(x=>S(`M${x-22},506V446h10v10h8v-10h8v10h8v-10h10V506Z`,kl,-4,0)).join('')+S('M296,502V416h12v12h12v-12h24v12h12v-12h12V502Z',kl,-6,0)+D('M316,564V530Q332,508 348,530V564Z','#8E6A34')+ln('M332,416V380',3)+D('M332,380L356,390L332,400Z','#D94B45',2)+ln('M270,540h18M380,536h20M310,470h16M340,480h14',2,'#B8955a');
 q+=k('ece',{x:170,y:566,s:.86,durus:'diz',yon:1,yuz:'guler',don:.6,yakin:{hedef:[246,484],el:'tut',nesne:kur(6,10,-60,'#4F8FCB',.9)}});
 q+=kisi({x:506,y:566,s:.84,durus:'diz',yon:-1,stil:'kivirK',sac:'#46342A',giysi:'#5AA6A6',altR:J,yuz:'guler',don:-.6,yakin:{hedef:[434,486],el:'tut',nesne:kur(-6,10,60,'#D94B45',.9)}});
 q+=kova(96,604,'#5FA552')+kova(452,612,'#D94B45')+kova(560,606,'#F5C842')+kur(622,596,72,'#F5C842',.95);
 q+=kisi({x:838,y:596,s:.78,stil:'dik',sac:'#A8733F',giysi:'#F5D02E',kol:'kisa',alt:'sort',altR:J,yuz:'uzgun',don:-.8,kollar:'arkada',bakis:[400,480]});
 return[w,h,q]};
module.exports=L;if(require.main===module)c.run(L);
