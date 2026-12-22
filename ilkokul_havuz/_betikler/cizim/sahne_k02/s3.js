const X=require('./p.js');const{P,Q,A,go,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,bt,kis,bone,gozlukY,fon}=X;const L={};
L['HB.3.1.2_O02_y']=()=>{let q=A.okulBahcesi({duzen:2,zy:300,h:620,bina:'#DCEBF5'});
 q+=kisi({x:352,y:372,s:.42,yas:'yetiskin',stil:'kisa',giysi:'#6E7F9E',altR:'#4B5468',govde:'yan',yon:1,yuz:'normal',yakin:{hedef:[384,232],el:'tut',aci:150,nesneUst:RS(-8,-20,18,10,'#F5C842',4,0,0,1.8)}});
 q+=D('M-5,440L905,424V452L-5,470Z','#EDEAE3')+D('M-5,470L905,452V474L-5,496Z','#B9B4AA')+ln('M150,440V494M330,436V488M510,433V482M690,430V478',2,'#8A857B')+R(-5,496,0,0);
 const a={x:560,y:590,s:1.08,durus:'uzunOtur',yon:-1,eg:10,stil:'kisa',giysi:'#9A78BE',kol:'kisa',alt:'sort',altR:'#4A5F86',yuz:'aglayan',diz:[[70,-60],[64,-84]],ayak:[[132,-14],[112,-12]],ayakAci:[0,0],yakin:{hedef:[474,520],el:'normal',aci:60},uzak:{hedef:[504,512],el:'normal',aci:50}};
 const b={x:268,y:592,s:1.02,durus:'topuk',yon:1,stil:'at',sac:'#7B4B2C',giysi:'#F5C842',kol:'kisa',altR:'#5F6FA8',yuz:'saskin',bakis:[560,360],yakin:{hedef:[400,420],el:'acik',aci:-80}};
 return[900,620,q+kisi(b)+kisi(a)+S('M482,492C492,488 500,494 498,502C494,510 482,508 479,502Z','#D94B45',-1,-1,1.8)+ln('M486,508v8',3,'#D94B45')]};
L['HB.3.1.2_O05_y']=()=>{const w=900,h=620;let q=R(0,0,w,h,'#F3E3B6',0,0)+R(0,0,w,70,'#FBF3DC',0,0)+ln('M0,70H900',2.4)+R(0,420,w,200,'#8D949B',0,2.4)+ln('M0,490H900M0,560H900',2,'#747B82');
 const dis=(x,W)=>clip(rr(x,96,W,190,16),R(x,96,W,190,'#CDEBFA',0,0)+D(`M${x-5},236Q${x+W/2},216 ${x+W+5},236V300H${x-5}Z`,'#A5D286',2)+G(x+W*.3,270,.78,A.agac(0,0,1))+G(x+W*.85,262,.6,A.agac(0,0,1,'#8CC56C'))+ln([110,140,176,206,250].map((y,i)=>`M${x+14+i*17%50},${y}h${50+i*9}`).join(''),3.4,'#fff'))+D(rr(x,96,W,190,16),'none',6)+D(rr(x,96,W,190,16),'none',2,'#C9CDD1');
 q+=dis(120,190)+dis(352,200)+dis(594,236);
 q+=ln('M0,84H900',9)+ln('M0,84H900',5,'#C9CDD1');
 // önde sürücü solda, arkadan
 const kol=(x,f,y=590)=>RS(x-14,y-60,130,30,koy(f,.8),6)+RS(x+4,y-32,16,34,'#59626B',2)+RS(x+84,y-32,16,34,'#59626B',2);
 const sirt=(x,f,y=590)=>S(`M${x+92},${y-40}C${x+88},${y-140} ${x+98},${y-220} ${x+112},${y-250}Q${x+136},${y-262} ${x+146},${y-238}C${x+146},${y-160} ${x+138},${y-90} ${x+134},${y-34}Z`,f);
 q+=RS(-20,470,70,130,'#59626B',6)+sirt(-74,'#4F6F94',600)+kisi({x:28,y:612,s:.7,yas:'yetiskin',durus:'otur',otur:150,arkadan:1,stil:'kisa',giysi:'#6E7F9E',golge:false,sol:{gizle:1},sag:{gizle:1}})+S('M-10,612V356Q28,336 74,356V612Z','#4F6F94')+ln('M-4,300Q24,250 6,214',0);
 // koltuklar yandan: çocuklar sola bakar (öne)
 const s=1.0;
 const kt=(x)=>sirt(x,'#4F8FCB')+kol(x,'#4F8FCB');
 const a={x:236,y:594,s,durus:'oturYan',otur:62,yon:-1,stil:'uzun',sac:'#7B4B2C',giysi:'#F29BB2',palto:'#F29BB2',altR:'#4A5F86',yuz:'mutlu',yakin:{hedef:[196,500],el:'normal'}};
 q+=sirt(148,'#4F8FCB');const p=parcalar(a);q+=kol(160,'#4F8FCB')+p.arka+p.govde+p.bas+ln('M262,396C240,420 216,450 204,498',15)+ln('M262,396C240,420 216,450 204,498',10,'#3b4248')+ln('M204,498L262,520',15)+ln('M204,498L262,520',10,'#3b4248')+R(194,490,22,20,'#C9CDD1',3,2.4)+R(200,496,10,8,'#D94B45',1,1.4)+p.kol;
 // orta: koltukta ayakta, geriye (sağa) dönük
 q+=sirt(400,'#4F8FCB')+kol(412,'#4F8FCB')+kisi({x:462,y:534,s:.96,govde:'yan',yon:1,stil:'kisa',giysi:'#3F7FC4',palto:'#3F7FC4',altR:'#6A5A4E',yuz:'guler',yakin:{hedef:[540,358],el:'kavra',aci:0},golge:false});
 // arka: kolu pencereden dışarıda
 q+=R(722,99,105,184,'#EAF6FB',0,2.4,'opacity=".75"')+ln('M750,150l30,-30M746,190l54,-54',3,'#fff')+ln('M722,99V283',9)+ln('M722,99V283',5,'#C9CDD1');q+=sirt(686,'#4F8FCB');const c={x:770,y:594,s,durus:'oturYan',otur:62,yon:-1,stil:'kivir',giysi:'#5FA552',palto:'#5FA552',altR:'#4A5F86',yuz:'guler',ly:-.2,uzak:{gizle:1},yakin:{gizle:1}};const r=parcalar(c);
 q+=r.arka+kol(698,'#4F8FCB')+r.govde+r.bas;
 q+=limb([[766,392],[694,372],[646,236]],23,'#5FA552')+ln('M642,246l14,-4',2.2,'#3d6b36')+`<g transform="translate(645,232) rotate(164) scale(1.05)">${[[-9,-13,27,7],[-3,-5,33,7],[3.5,4,33,7],[9.5,13,27,6.5]].map(([a,b,y,w])=>limb([[a,10],[b,y]],w,Q.TEN)).join('')+limb([[8,4],[21,11]],7,Q.TEN)+D('M-9,-6C-14,2 -14,10 -12,15Q0,20 13,14C14,8 13,0 9,-6Z',Q.TEN,0)+ln('M-9,-5C-13,2 -14,8 -12.6,14M9,-5C10,-3 11,-2 12,0')}</g>`;
 return[w,h,q]};
L['HB.3.1.2_O11_y']=()=>{const z={stil:'kivirK',sac:'#7B4B2C',giysi:'#EE8F3F',alt:'elbise'};return P.pan([(w,h)=>{let q=A.duvar(w,h,280,'#DCEBF5','#D0A878',{desen:'lambri',ah:70,zemin:'karo'})+A.pencere(92,40,130,170,{dis:'yaz'})+RS(70,216,170,16,'#fff',2)+A.saksi(162,216,.36,'#C97B4A')+A.saksi(200,216,.36,'#4F8FCB','#6DB35A');
  return q+kisi({...z,x:48,y:h-24,s:.86,govde:'yan',yon:1,yuz:'mutlu',yakin:{hedef:[106,138],el:'tut',aci:-90,nesne:rot(14,G(0,0,.66,P.sulama(1,'#D94B45')),10,14)},uzak:{}})},
 (w,h)=>{let q=A.duvar(w,h,280,'#FFF1BF','#BFA98C',{desen:'karo',ah:110,zemin:'karo'})+A.pencere(56,40,100,110,{dis:'yaz'})+A.sanOn(w/2,h-20,.9,'#D94B45');const o={...z,x:w/2,y:h-20,s:.88,durus:'otur',otur:96,yuz:'mutlu',ly:.3,dirsek:'asagi',sag:{hedef:[140,h-208],el:'tut',aci:100,nesneUst:rot(-78,ln('M0,20V-22',4.6)+ln('M0,20V-22',2.2,'#C3CAD0')+ES(0,-28,6,9,'#C3CAD0',-1,-1,2))},sol:{hedef:[62,h-122],el:'normal'}};
  return q+P.masada([o],A.masa(w/2,h-158,w+10,66,100,'#E9ECEE')+G(w/2,h-122,1,D('M-62,-24H62L74,24H-74Z','#9AB7CC')+R(-74,24,148,7,'#7694AA',3,2.2))+P.kase(92,h-122,.72,'#fff')+E(142,h-130,20,8,'#fff',2)+D(`M126,${h-132}q14,-10 30,0q-14,8 -30,0Z`,'#E8D9A0',1.6)+D(`M118,${h-108}l26,-4l6,8l-28,4Z`,'#E8C27A',1.8)+G(168,h-108,.6,D('M-15,-40H15L12,4Q0,9 -12,4Z','#E3F3F9',2.2)))},
 (w,h)=>{let q=A.duvar(w,h,280,'#E1EFD9','#B98A5C',{});q+=RS(96,60,150,h-100,'#A9713A',2)+[0,1,2,3].map(i=>R(106,70+i*82,130,72,'#7A5230',0,2)+(i==1?A.kitap(108,142+i*82-70,70,58,3)+'':A.kitap(108,142+i*82,126,58,i+2))+R(100,142+i*82,142,9,'#C08A50',0,2.2)).join('');
  q+=A.kitap(108,224,66,58,3);return q+kisi({...z,x:62,y:h-24,s:.86,govde:'yan',yon:1,yuz:'mutlu',yakin:{hedef:[176,200],el:'tut',aci:-90,nesne:rot(0,RS(-4,-34,15,54,'#D94B45',1,0,0,2)+ln('M0,-24h7M0,10h7',2,'#fff'),4,4)},uzak:{hedef:[150,238],el:'tut'}})},
 (w,h)=>{let q=fon(A.okulBahcesi({w:560,h,duzen:1,zy:220}),40);const ks=(x,y,k)=>D(`M${x-26*k},${y}H${x+26*k}L${x+30*k},${y+36*k}H${x-30*k}Z`,'#EFECE4',3.4,'#fff');const c='#fff';
  const kr=[[80,392],[80,352],[52,316],[108,316],[80,282]];q+=`<g>`+[[108,h-24,1.05],[108,h-62,1],[78,h-98,.95],[136,h-98,.95],[107,h-133,.9],[107,h-166,.85]].map(([x,y,k])=>D(`M${x-27*k},${y-36*k}H${x+27*k}L${x+30*k},${y}H${x-30*k}Z`,'#E9E3D6',5,'#fff')+D(`M${x-27*k},${y-36*k}H${x+27*k}L${x+30*k},${y}H${x-30*k}Z`,'none',1.6)).join('')+'</g>';
  return q+kisi({...z,x:108,y:h-76,s:.8,yuz:'guler',ayak:[[-4,-8],[26,-62]],ayakAci:[0,30],sol:{hedef:[28,h-270],el:'normal',aci:90},sag:{hedef:[188,h-270],el:'normal',aci:-90}})}],{h:460})};
L['HB.3.1.2_T01_y']=()=>{const h=620;let q=A.duvar(900,h,360,'#FFF1BF','#D5C3A3',{desen:'karo',ah:130,zemin:'karo'})+A.pencere(300,60,130,150,{dis:'yaz'})+A.pencere(480,60,130,150,{dis:'yaz'});
 // kapı açık
 q+=R(740,70,146,292,'#fff',2)+clip(rr(752,82,122,280,1),R(740,70,150,300,'#CDEBFA',0,0)+D('M740,250Q800,230 890,250V370H740Z','#A5D286',2)+A.agac(830,300,.7)+D('M780,370L800,262H820L850,370Z','#EAD9B4',2))+D(rr(752,82,122,280,1))+S('M752,82L706,104V392L752,362Z','#B97F48',-3,0)+O(716,240,5,'#F5C842',2);
 // raf
 q+=go(76,452,80,10)+ln('M22,170V450M130,170V450',14)+ln('M22,170V450M130,170V450',8,'#C3CAD0')+[200,262,324,386].map(y=>ln(`M22,${y}H130`,10)+ln(`M22,${y}H130`,5,'#C3CAD0')).join('')+ln('M22,170H130',12)+ln('M22,170H130',7,'#C3CAD0');
 const tp=(x,y,w=100)=>`<g transform="translate(${x},${y})">${P.tepsiOn(w)}</g>`;
 const a={x:204,y:560,s:.96,govde:'yan',yon:-1,stil:'orgu',sac:'#7B4B2C',giysi:'#fff',kol:'kisa',alt:'etek',altR:'#4F8FCB',yuz:'mutlu',yakin:{hedef:[122,322],el:'tut',aci:80},uzak:{hedef:[116,316],el:'tut',aci:80}};
 q+=tp(76,316,104)+kisi(a);
 const b={x:420,y:572,s:.96,durus:'yuru',yon:-1,stil:'kivir',giysi:'#9A78BE',kol:'kisa',altR:'#4A5F86',yuz:'mutlu',yakin:{hedef:[352,388],el:'tut',aci:80},uzak:{hedef:[340,384],el:'tut',aci:80}};
 q+=kis(b,{orta:tp(326,388,112)});
 // masa ve itilmiş sandalye
 q+=A.sanYan(560,540,1,'#4F8FCB',-1)+A.masa(660,430,170,60,80,'#E9ECEE')+P.tepsi(656,456,1.05,1);
 q+=kisi({x:800,y:590,s:.92,durus:'kos',yon:1,stil:'dik',giysi:'#EE8F3F',kol:'kisa',altR:'#5B6670',yuz:'guler'});
 return[900,h,q]};
L['HB.3.1.2_T07_y']=()=>{const h=620;let q=A.duvar(900,h,350,'#E8DCC8','#B07F50',{desen:'duz'})+A.raf(16,384,290,320,4,{t:3})+A.raf(330,384,200,320,4,{t:6,f:'#A9713A'})+A.pencere(590,60,130,170,{dis:'yaz',perde:'#5FA552'})+A.raf(780,384,110,320,4,{t:8});
 q+=kisi({x:150,y:560,s:.98,govde:'yan',yon:-1,stil:'kisa',sac:'#5b3a24',giysi:'#F5C842',kol:'kisa',altR:'#4A5F86',yuz:'normal',yakin:{hedef:[92,300],el:'tut',aci:100,nesne:RS(-20,-40,18,62,'#4F8FCB',1,0,0,2.2)+ln('M-16,-28h10M-16,10h10',2,'#fff')},uzak:{hedef:[104,340],el:'tut'}});
 const a={x:460,y:600,s:1.02,durus:'otur',otur:94,stil:'uzun',sac:'#2F2723',giysi:'#5FA552',kol:'kisa',yuz:'aci',don:1,ly:.1,dirsek:'asagi',sol:{hedef:[402,470],el:'normal'},sag:{kalem:[492,474],kalemRenk:'#D94B45',kalemAci:30}};
 q+=A.sanOn(460,594,1.05)+P.masada([a],A.masa(446,428,330,96,84,'#C98F52')+P.defter(450,474,1.05,{c:'#D94B45'}));
 q+=kisi({x:716,y:600,s:.98,stil:'dik',giysi:'#D94B45',kol:'kisa',altR:'#3f4d63',yuz:'guler',don:.2,ly:.4,sag:{hedef:[806,424],el:'normal',aci:-60}})+go(816,602,28,5)+ln('M790,470v44M842,470v44M800,540v20M832,540v20',3,'#7B8894')+P.tr(816,574,P.basket(27));
 return[900,h,q]};
L['HB.3.1.2_T17_y']=()=>{const h=620;let q=A.duvar(900,h,350,'#FCE2CC','#C99560',{desen:'lambri',ah:90,zemin:'karo'})+A.pencere(600,60,120,150,{dis:'yaz'})+A.pencere(756,60,120,150,{dis:'yaz'})+A.pano(330,60,220,140,3);
 q+=R(28,40,196,322,'#fff',2)+clip(rr(42,54,168,310,1),R(40,50,180,320,'#CDEBFA',0,0)+D('M40,250Q130,226 220,250V370H40Z','#A5D286',2)+A.agac(80,300,.7)+D('M90,370L122,262H140L190,370Z','#EAD9B4',2))+D(rr(42,54,168,310,1))+S('M210,54L262,78V396L210,364Z','#B97F48',-3,0)+O(250,240,5,'#F5C842',2);
 q+=kisi({x:300,y:470,s:.72,yas:'yetiskin',stil:'topuz',sac:'#7B4B2C',giysi:'#6E7F9E',alt:'etek',altR:'#4B5468',gozluk:1,yuz:'normal',don:.2,sol:{isaret:[120,300]}});
 q+=kisi({x:112,y:560,s:.94,durus:'yuru',yon:-1,stil:'uzun',sac:'#5b3a24',giysi:'#F29BB2',altR:'#5F6FA8',yuz:'normal'});
 q+=kisi({x:470,y:586,s:.94,stil:'kisa',giysi:'#5FA552',altR:'#6A5A4E',yuz:'normal',don:-.6,ayak:[[-26,-8],[20,-14]],sol:{hedef:[438,196],el:'normal',aci:-150},sag:{hedef:[502,196],el:'normal',aci:150}});
 q+=A.sira(806,560,170,110)+A.sanYan(780,592,.95,'#4F8FCB',-1)+S('M786,444C784,430 834,430 836,444L842,512Q812,522 782,512Z','#D94B45',-5,-3)+S('M790,476H836V504Q812,510 788,504Z','#EE7A6F',-2,-2)+ln('M796,434Q812,410 826,434',7)+ln('M796,434Q812,410 826,434',3.4,'#A9302C');
 q+=kisi({x:680,y:600,s:.96,govde:'yan',yon:1,eg:14,ayak:[[-26,-8],[30,-8]],stil:'dik',giysi:'#4F8FCB',altR:'#3f4d63',yuz:'zor',yakin:{hedef:[800,428],el:'tut',aci:-60},uzak:{hedef:[822,426],el:'tut'}});
 return[900,h,q]};
P.cuzdan=(k=1)=>G(0,0,k,S('M-22,-8Q0,-14 22,-8L26,16Q0,24 -26,16Z','#D94B45',-4,-3)+ln('M-22,-8Q0,-14 22,-8',7)+ln('M-22,-8Q0,-14 22,-8',3.4,'#F5C842')+O(-3,-14,3.6,'#F5C842',1.8)+O(4,-14,3.6,'#F5C842',1.8));
L['HB.3.1.2_T37_y']=()=>{const og={yas:'yetiskin',stil:'uzun',sac:'#3b2a20',giysi:'#5AA6A6',alt:'etek',altR:'#4B5468',gozluk:1},ef={stil:'kisa',giysi:'#8A5A34',palto:'#9A6A3C',altR:'#4A5F86'};return P.pan([(w,h)=>{let q=fon(A.sinif({w:640,h,duzen:3,renk:'krem',zy:290}),240);return q+Q.ver({...og,x:62,y:h-22,s:.7,yuz:'guler',bakis:[220,240]},{x:226,y:h-22,s:.82,stil:'kuyruk',sac:'#F0CF78',kas:'#B98A3C',giysi:'#9A78BE',alt:'etek',altR:'#5F6FA8',yuz:'guler',bakis:[70,140]},G(0,0,1.1,P.cuzdan()),{yer:[146,h-206],en:44})},
 (w,h)=>{let q=fon(A.koridor({w:760,h,duzen:1,zy:280}),40);return q+go(212,h-36,30,6)+P.tr(212,h-56,P.cuzdan(1.1))+kisi({...ef,x:116,y:h-34,s:.92,durus:'comel',yon:1,yuz:'saskin',bakis:[212,h-60],yakin:{hedef:[190,h-62],el:'tut',aci:-40}})},
 (w,h)=>{let q=fon(A.sinif({w:640,h,duzen:2,renk:'krem',zy:290}),330);const a={...ef,x:56,y:h-22,s:.82,govde:'yan',yon:1,yuz:'mutlu',bakis:[210,190],yakin:{hedef:[118,h-226],el:'tut'}},b={...og,x:216,y:h-14,s:.7,durus:'otur',otur:110,yuz:'guler',bakis:[60,200],sol:{hedef:[158,h-222],el:'avuc'},sag:{hedef:[240,h-150],el:'normal'}};
  const p=parcalar(b);return q+p.arka+p.govde+p.bas+A.masa(216,h-172,190,54,120,'#C98F52')+P.tr(270-20,h-150,D('M-24,-6H14L20,12H-28Z','#fff',2))+p.kol+kis(a,{orta:P.tr(138,h-236,P.cuzdan(1.05))})}])};
L['HB.3.1.2_T41_y']=()=>{const c={stil:'dik',sac:'#C8592B',giysi:'#A9B4BE'};return P.pan([(w,h)=>{let q=A.duvar(w,h,300,'#EBE4F4','#C4A07A',{desen:'lambri',ah:60,zemin:'karo'})+A.tahta(16,50,254,180,'yesil')+D('M60,76Q140,60 216,92Q190,120 226,150Q140,168 84,140Q96,108 60,76Z','#5B9680',0);return q+kisi({...c,x:104,y:h-24,s:.92,arkadan:1,altR:'#4A5F86',sag:{hedef:[190,142],el:'normal',aci:170,nesneUst:RS(-22,-22,44,24,'#F5C842',4,-3,-3,2.4)}})},
 (w,h)=>{let q=fon(A.okulBahcesi({w:620,h,duzen:2,zy:230,zeminR:'#D5CFC4'}),100);const y=h-40;q+=kisi({x:46,y:y-30,s:.66,govde:'yan',yon:1,stil:'orgu',giysi:'#F5C842',sac:'#5b3a24',altR:'#5F6FA8',yuz:'guler',yakin:{hedef:[84,y-150],el:'tut'}})+kisi({x:w-46,y:y-30,s:.66,govde:'yan',yon:-1,stil:'kivir',giysi:'#5FA552',yuz:'guler',yakin:{hedef:[w-84,y-150],el:'tut'}});
  const d=`M84,${y-152}Q143,${y+100} ${w-84},${y-152}`;return q+go(143,y+4,46,7)+kisi({...c,x:143,y:y-6,s:.82,durus:'zipla',yuksek:46,yuz:'guler',golge:false,altR:'#4A5F86',sol:{hedef:[88,y-302],el:'normal',aci:160},sag:{hedef:[198,y-302],el:'normal',aci:-160}})+ln(d,8)+ln(d,4.4,'#D94B45')},
 (w,h)=>{let q=fon(A.oda({w:640,h,duzen:1,renk:'mavi',zy:290,dis:'gece',perde:'#9A78BE'}),40)+A.sanOn(w/2-10,h-20,1.02);const o={...c,x:w/2-10,y:h-20,s:.98,durus:'otur',otur:94,yuz:'normal',goz:'asagi',ly:.7,dirsek:'asagi',sag:{kalem:[148,h-130],kalemRenk:'#F5C842',kalemAci:30},sol:{hedef:[72,h-120],el:'normal'}};
  return q+P.masada([o],A.masa(w/2,h-170,w+14,76,100,'#C98F52')+P.defter(110,h-126,.92,{c:'#4F8FCB',n:1})+P.defter(224,h-124,.66,{c:'#D94B45',res:O(-30,0,9,'#5FA552',1.6)+ln('M8,-8h28M8,0h30M8,8h32',1.8,'#8A939B')})+G(250,h-160,1,RS(-22,-4,44,10,'#59626B',3)+ln('M0,-4V-64',8)+ln('M0,-4V-64',4,'#C9CDD1')+S('M-34,-58H26L10,-92H-18Z','#F5C842',-3,-3)))}])};
L['HB.3.1.2_T44_y']=()=>{const w=900,h=620;let q=R(0,0,w,h,'#A5D286',0,0)+D('M-5,70L905,20V-5H-5Z','#CDEBFA',2);
 // uzak ağaç şeridi
 for(let x=20;x<900;x+=74)q+=A.agac(x,96-x*.05,.4,x%148==20?'#6DB35A':'#8CC56C');
 // avlu
 q+=D('M-5,250L250,200L640,150L700,620H-5Z','#D9D3C7')+ln('M100,330L655,250M60,440L676,360M20,560L690,480',1.8,'#C2BBAD');
 // yol + kapı (orta arkada)
 q+=D('M372,186L392,60H520L560,160Z','#8D949B')+ln('M452,168L456,72',4,'#fff');
 // duvar
 q+=D('M250,140V204L372,188V126Z','#E9E3D6')+D('M560,102V164L905,120V60Z','#E9E3D6')+D('M246,132L376,118V130L246,146Z','#C0504A',2.2)+D('M556,94L905,50V64L556,108Z','#C0504A',2.2);
 q+=RS(362,92,24,104,'#C9BFAF',2)+RS(550,76,24,98,'#C9BFAF',2)+ES(374,88,13,11,'#C0504A')+ES(562,72,13,11,'#C0504A');
 const kn=(a,b,c,d)=>ln([0,.2,.4,.6,.8,1].map(t=>{const x=a+(c-a)*t,y=b+(d-b)*t;return`M${x},${y}v78`}).join('')+`M${a},${b}L${c},${d}M${a},${b+78}L${c},${d+78}M${a},${b+38}L${c},${d+38}`,4.4,'#4B535B');q+=kn(388,112,340,162)+kn(550,96,612,142);
 // araba (öne doğru, avluya giriyor)
 q+=E(470,254,74,14,'#000',0,'opacity=".16"')+RS(406,120,128,116,'#FDFDFD',10,-8,-4)+S('M418,132H522L528,180H412Z','#BFE5F7',-4,-4)+ln('M440,170L462,142M456,172L474,148',3,'#fff')+R(404,196,132,34,'#EDF2F5',4)+ES(422,208,10,8,'#FBE28A',-2,-2)+ES(518,208,10,8,'#FBE28A',-2,-2)+R(448,204,44,14,'#59626B',3,2.2)+RS(410,228,24,28,'#3b4248',5)+RS(506,228,24,28,'#3b4248',5)+R(402,226,136,10,'#C3CAD0',3,2.2)+ln('M404,160h-14M536,160h14',5);
 // okul solda
 q+=D('M-5,60L250,120V470L-5,560Z','#F3D9A0')+D('M-5,60L250,120L250,96L-5,26Z','#C0504A')+D('M250,96V470L286,440V104Z','#D9B878')+ln('M-5,520L250,436',2.2,'#C9A862');
 const pn=(x0,x1)=>{const yt=x=>196+(x+5)*.10,yb=x=>420-(x+5)*.16;const d=`M${x0},${yt(x0)}L${x1},${yt(x1)}V${yb(x1)}L${x0},${yb(x0)}Z`;const m=(x0+x1)/2,b=yb(m),k=(x1-x0)/70;
  const cc=[['#D94B45','kisa','#2F2723'],['#F5C842','orgu','#7B4B2C'],['#5FA552','kivir','#3b2a20'],['#9A78BE','kut','#5b3a24'],['#4F8FCB','dik','#2F2723'],['#EE8F3F','at','#3b2a20']],i=x0<60?0:x0<140?2:4;
  return D(d,'#FFF6D8')+clip(d,[0,1].map(j=>kisi({x:m+(j?1:-1)*17*k,y:b+62+j*4,s:.36,giysi:cc[i+j][0],stil:cc[i+j][1],sac:cc[i+j][2],yuz:'normal',don:-.4,golge:false})).join('')+D(`M${x0},${b-20}L${x1},${b-28}V${b+20}H${x0}Z`,'#C98F52',2))+D(d,'none',6,'#fff')+D(d,'none',2.2)+ln(`M${m},${yt(m)}V${yb(m)}`,7)+ln(`M${m},${yt(m)}V${yb(m)}`,3.6,'#fff')};
 q+=pn(6,76)+pn(94,160)+pn(178,238);
 // sağ: yeşil alan
 q+=D('M640,190L905,168V600L700,612Z','#8CC56C',2.4)+A.cim(180,250,300,0)+[[690,560],[760,330],[850,420],[790,520],[720,400],[860,560]].map(([a,b])=>ln(`M${a-5},${b-8}L${a},${b}L${a+1},${b-11}M${a},${b}L${a+7},${b-7}`,2.2,'#5f9a48')).join('');
 q+=A.agac(700,280,.85)+A.agac(782,258,.95,'#5FA552')+A.agac(862,262,.85);
 for(let i=0;i<8;i++){const y=216+i*52,x=644+i*7.6;q+=RS(x-6,y-34,12,38,'#F4EFE4',2,-2,0,2.2);if(i<7)q+=ln(`M${x},${y-24}L${x+7.6},${y+28}M${x},${y-10}L${x+7.6},${y+42}`,3.4)}
 return[w,h,q]};
L['HB.3.1.2_T47_y']=()=>{const h=620;let q=A.duvar(900,h,340,'#DCEBF5','#C99560',{desen:'lambri',ah:80,zemin:'tahta'})+A.pencere(60,46,130,160,{dis:'yaz'})+A.pano(270,50,360,140,2)+A.pencere(710,46,130,160,{dis:'yaz'});
 const sr=(x,f)=>A.sira(x,600,226,150,f);
 const a={x:150,y:590,s:1,durus:'otur',otur:94,stil:'kisa',giysi:'#F5C842',kol:'kisa',yuz:'bagir',sol:{hedef:[100,342],el:'acik',aci:200},sag:{hedef:[200,342],el:'acik',aci:160}};
 const b={x:432,y:590,s:1,durus:'otur',otur:94,stil:'at',sac:'#7B4B2C',giysi:'#9A78BE',kol:'kisa',yuz:'normal',sag:{hedef:[494,182],el:'acik',aci:180},sol:{hedef:[388,440],el:'normal'}};
 q+=A.sanOn(150,590,1.08)+A.sanOn(432,590,1.08)+P.masada([a,b],sr(150)+sr(432));
 q+=A.sanOn(790,560,1,'#B97F48')+A.sira(790,560,200,140)+kisi({x:648,y:612,s:1,durus:'yuru',yon:-1,govde:null,stil:'kivir',giysi:'#5FA552',kol:'kisa',altR:'#4A5F86',yuz:'guler',don:-.1,uzak:{hedef:[566,196],el:'acik',aci:170},yakin:{hedef:[736,200],el:'acik',aci:190}});
 return[900,h,q]};
module.exports={L};
