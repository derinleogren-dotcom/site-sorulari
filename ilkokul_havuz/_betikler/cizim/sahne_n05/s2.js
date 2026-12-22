const c=require('./c.js');const{A,Q,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,bebek,go,C,k,p,n,Y,yt,dede,nine,all,pan,r3,r2,kay,ses,J,H,o18:{N:N18},o6:{N:N6},n3,O2}=c;
const L={};
const cit=(x0,x1,y,h=80,f='#F4EFE4')=>{let q=R(x0,y-h*.75,x1-x0,9,koy(f,.86),0,2)+R(x0,y-h*.32,x1-x0,9,koy(f,.86),0,2);for(let x=x0+3;x<=x1-16;x+=24)q+=D(`M${x},${y}V${y-h}l8,-11l8,11V${y}Z`,f,2.2);return q};
const topK=(x,y,r)=>O(x,y,r,'#D94B45')+clip(el(x,y,r,r),O(x+r*.5,y+r*.6,r*1.0,'#B93530',0)+O(x-r*.2,y-r*.2,r*.92,'#D94B45',0)+ln(`M${x-r},${y-r*.1}Q${x},${y+r*.5} ${x+r},${y-r*.1}`,3,'#fff'))+O(x,y,r,'none');
c.topK=topK;c.citB=cit;
L['HB.2.3.2_O10_y']=()=>{const bh=(w,h,ev)=>R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(w*.75,50,.55)+A.tepe(w,220,h,'#97C97C',20)+ev+D(`M-5,250H${w+5}V${h}H-5Z`,'#A5D286',2.2);
 const cc=(l)=>l.map(([x,y,f,s=1])=>A.cicek(x,y,s,f)).join('');
 const yol=(w,h,y)=>R(-5,y,w+10,h,'#D6D0C6',0)+ln(`M0,${y+42}H${w}M70,${y}L50,${h}M170,${y}L168,${h}M270,${y}L290,${h}`,1.6,'#BDB6AA');
 const dir=(x,y,h=150)=>RS(x-13,y-h,26,h,'#C9A27A',2)+RS(x-18,y-h-12,36,14,'#A9704A',3);
 return pan(1000,540,[(w,h)=>{let q=bh(w,h,A.ev(200,252,230,120,{}))+cc([[40,300,'#D94B45'],[300,290,'#F5C842']])+yol(w,h,356);
   q+=cit(-10,120,360,84)+dir(126,364)+dir(282,364)+cit(296,340,360,84);
   q+=RS(141,240,128,118,'#8A5A34',3)+[0,1,2,3,4].map(i=>ln(`M${163+i*21},240V358`,2,'#5d3a20')).join('')+ln('M141,262H269M141,336H269',5,'#5d3a20')+O(254,300,5,'#F5C842',2);
   q+=R(116,256,20,28,'#EDF2F5',3,2)+O(126,270,5.5,'#D94B45',1.8);
   return q+k('can',{x:60,y:h-20,s:.72,govde:'yan',yon:1,yuz:'normal',bakis:[180,200],yakin:{hedef:[112,274],el:'isaret',aci:-90}})},
  (w,h)=>{let q=bh(w,h,A.agac(60,262,.8)+A.ev(250,252,170,110,{}))+cc([[176,316,'#fff',1.1],[206,330,'#F5C842',1.1],[292,304,'#F5C842',1.1],[150,330,'#9A78BE',1.1],[312,336,'#9A78BE',1.1]]);
   q+=topK(248,292,23)+yol(w,h,384);
   q+=cit(-10,w+20,390,66);
   return q+k('can',{x:88,y:h-14,s:.76,yuz:'uzgun',don:.8,ly:.3,bakis:[256,292]})},
  (w,h)=>{let q=bh(w,h,A.ev(110,252,230,120,{}))+cc([[30,310,'#F5C842'],[300,300,'#D94B45'],[270,316,'#fff']])+yol(w,h,350);
   q+=cit(-10,40,358,84)+dir(46,362)+dir(292,362)+D('M54,244L94,258V392L54,362Z','#8A5A34')+ln('M68,249V372M81,254V382',2,'#5d3a20');
   const a={x:112,y:h-28,s:.66,yas:Y,stil:'topuz',sac:'#46342A',giysi:'#8E7CC3',onluk:'#fff',alt:'etek',altR:'#5B6670',yuz:'guler'},b={...C.can,x:262,y:h-16,s:.72,yuz:'guler'};
   return q+c.ver(a,b,topK(0,0,20),{yer:[186,296],en:26,cift:0})}],r3)};
const oIci=(w,h,o={})=>{let q=R(0,0,w,h,o.d||'#E4EAEE',0,0)+R(0,0,w,50,'#C9D3DA',0)+R(0,360,w,130,'#B7C4CD',0)+R(0,480,w,h-480,'#6E7983',0)+ln(`M0,520H${w}M0,570H${w}`,2,'#616B74');q+=[20,345,670].map((x,i)=>{const d=rr(x,80,290,220,16);return clip(d,`<g transform="translate(${x},80)">`+(o.park?A.park({w:290,h:230,zy:170,duzen:i+1}):A.sokak({w:290,h:230,zy:210,duzen:1,t:i+(o.t||2)}))+'</g>')+D(d,'none',10)+D(d,'none',5,'#5B6670')}).join('')+ln(`M0,62H${w}`,10)+ln(`M0,62H${w}`,6,'#F5C842')+(o.tut||[120,260,600,740,880]).map(x=>ln(`M${x},66V92`,5)+D(`M${x-14},92H${x+14}L${x+18},120H${x-18}Z`,'none',6)+D(`M${x-14},92H${x+14}L${x+18},120H${x-18}Z`,'none',2.6,'#F5C842')).join('');return q};
const kol=(x,f='#C0504A',dy=0)=>G(x,dy,1,RS(4,500,12,60,'#4b535b',2)+RS(88,500,12,60,'#4b535b',2)+S(`M-34,300Q-38,280 -16,280Q4,280 8,302L22,446H-16Z`,f)+RS(-16,440,136,46,koy(f,.92),14));
c.oIci=oIci;c.kolt=kol;
const kulaklik=(s=1,f='#3b4a5e')=>G(0,0,s,ln('M-24,6C-26,-34 26,-34 24,6',8)+ln('M-24,6C-26,-34 26,-34 24,6',4,f)+RS(-33,0,16,28,f,6,-2,-2)+RS(17,0,16,28,f,6,-2,-2));c.kulaklik=kulaklik;
L['HB.2.3.2_O11_y']=()=>{const w=980,h=640;let q=oIci(w,h,{t:2,tut:[330,640]});
 const f='#4F7FA8';q+=kol(96,f,34)+kol(420,f,34)+kol(744,f,34);
 const nn={...nine,x:124,y:596,s:.78,durus:'oturYan',otur:126,yon:1,giysi:'#9A78BE',alt:'etek',altR:'#5B4A6E',yuz:'zor',goz:'sik',don:.45,golge:false},b=nokta(nn).bas;
 q+=kisi({...nn,uzak:{hedef:[b[0]+40,b[1]+8],el:'acik',aci:-170},yakin:{hedef:[b[0]-38,b[1]+10],el:'acik',aci:170}});
 q+=k('can',{x:448,y:596,s:.92,durus:'oturYan',otur:100,yon:1,yuz:'guler',bakis:[560,350],golge:false,yakin:{hedef:[548,384],el:'tut',aci:-160,nesne:H.telefon(1.25)},uzak:{gizle:1}});
 q+=ses(570,352,.95,1)+ses(520,318,.6,-1,'#D94B45').replace(/^/,'')+'';
 const a=parcalar({x:772,y:596,s:.8,yas:Y,durus:'oturYan',otur:126,yon:1,stil:'at',sac:'#5B3A26',giysi:'#4F8FCB',altR:'#5B6670',yuz:'uzgun',don:.6,ly:.5,golge:false,yakin:{hedef:[856,404],el:'kavra',aci:-60},uzak:{hedef:[880,380],el:'kavra'}});
 q+=a.arka+a.govde+a.bas+bebek({x:846,y:376,s:.86,yon:1,giysi:'#F5E08A',yuz:'aglayan',aci:-6})+a.kol;
 // çanta + kulaklık
 q+=G(610,612,1.05,go(0,0,60)+S('M-46,0Q-54,-4 -52,-20L-44,-70Q-40,-84 -24,-84H24Q40,-84 44,-70L52,-20Q54,-4 46,0Z','#5FA552')+S('M-40,-74Q0,-52 40,-74Q34,-92 0,-92Q-34,-92 -40,-74Z','#3f6e38',0,0)+RS(-26,-44,52,32,koy('#5FA552',.9),6)+rot(14,kulaklik(.95,'#D94B45'),40,-64));
 return[w,h,q]};
L['HB.2.3.2_O12_y']=()=>{const w=1040,h=640;let q=A.duvar(w,h,390,'#E3F0F3','#D8DDE0',{desen:'karo',ah:150,zemin:'karo'})+A.pencere(80,60,170,140,{perde:'#8FC7DE'})+A.resim(360,66,120,100,D('M14,-30a32,32 0 1 0 0,60a25,25 0 1 1 0,-60Z','#D93A34',2))+A.kapi(860,390,130,300,'#8FC7DE')+A.saksi(610,404,.9);
 const X=[92,224,356,488];q+=X.map(x=>A.sanOn(x,474,1.12,'#4F8FCB')).join('');
 const b={y:494,s:.78,durus:'otur',otur:92};
 q+=kisi({...b,s:.74,otur:112,x:X[0],...dede,sakal:1,giysi:'#8A9B6E',altR:'#6B5B4A',yuz:'normal',don:.3})+k('ece',{...b,x:X[1],yuz:'mutlu',don:.6,bakis:[800,200]})+k('yusuf',{...b,x:X[2],yuz:'normal',don:.6});
 const nb={...b,s:.74,otur:112,x:X[3],...nine,giysi:'#9A78BE',alt:'etek',altR:'#5B4A6E',yuz:'normal',don:-.2};
 q+=kisi({...nb,sag:{hedef:[536,404],el:'tut',nesne:ln('M0,-6V94',10)+ln('M0,-6V94',5.6,'#A8733F')+ln('M0,-6q0,-16 -18,-12',10)+ln('M0,-6q0,-16 -18,-12',5.6,'#A8733F')}});
 q+=c.degnekli({x:718,y:606,s:.84,yas:Y,stil:'dik',sac:'#46342A',giysi:'#EE8F3F',altR:'#5B6670',yuz:'zor',don:-.5},{alci:'sag'});
 const g={x:916,y:610,s:.84,yas:Y,govde:'yan',yon:-1,stil:'uzun',sac:'#5B3A26',giysi:'#5FA552',alt:'elbise',altR:'#5FA552',yuz:'yorgun',don:-.7},m=nokta(g).bel;
 const gp=parcalar({...g,yakin:{hedef:[m[0]+38,m[1]-20],el:'avuc',aci:60},uzak:{hedef:[m[0]-48,m[1]+4],el:'kavra',aci:0}});
 q+=gp.arka+gp.govde+S(`M${m[0]-14},${m[1]-86}C${m[0]-60},${m[1]-66} ${m[0]-74},${m[1]-16} ${m[0]-44},${m[1]+22}Q${m[0]-24},${m[1]+36} ${m[0]-6},${m[1]+30}`,'#5FA552',5,-5)+R(m[0]-14,m[1]-80,18,108,'#5FA552',0,0)+gp.bas+gp.kol;
 return[w,h,q]};
L['HB.2.3.2_O15_y']=()=>pan(1020,570,[(w,h)=>{let q=A.duvar(w,h,330,'#F6E3C4','#B98A5C',{desen:'nokta'})+A.pencere(60,50,150,150,{dis:'gece',perde:'#C0504A'})+A.raf(400,130,150,60,1,{t:4});
  const sn=A.sanOn(270,478,.8);const y=p('yusuf',{x:270,y:500,s:.86,durus:'otur',otur:96,golge:false,yuz:'normal',don:.4,bakis:[352,280],sol:{hedef:[214,366],el:'kavra',aci:-30},sag:{hedef:[350,300],el:'tut',aci:-170,nesne:H.telefon(1.2)}});
  q+=sn+y.arka+y.govde+y.bas+A.masa(250,352,430,64,70,'#C98F52');
  q+=D('M176,404L190,372Q214,364 232,374Q250,364 274,372L290,404Q256,394 233,406Q206,394 176,404Z','#fff')+ln('M232,374V405M194,384h28M190,392h30M244,384h28M246,392h30',1.8,'#8A939B');
  q+=N6.lamba(404,392,.85,-1);return q+y.kol},
 (w,h)=>{let q=A.duvar(w,h,310,'#A9B6CC','#7E6A58',{desen:'cizgi'})+A.pencere(270,46,150,150,{dis:'gece',perde:'#5FA552'})+A.resim(80,70,110,90,ln('M-24,16L0,-20L24,16Z',3)+O(24,-20,8,'#F5C842',2));
  q+=c.yatakta({x:w/2+36,y:h-54,s:.8,stil:'kisa',sac:'#221c1a',giysi:'#EE8F3F',yuz:'huzur'},{gorunum:'ust',battaniye:'#4F8FCB'});
  q+=go(46,h-26,46)+RS(6,h-128,82,102,'#A8733F',4)+R(16,h-96,62,28,'#8d5f33',3,2)+O(47,h-82,4,'#F5C842',1.8)+RS(0,h-138,94,14,'#C08A50',4)+rot(78,H.telefon(1),50,h-146,.9);
  return q}],['Yusuf','Mert']);
// ---- fırın
const ekm=(x,y,s=1,a=0)=>rot(a,S('M-34,8C-42,-10 -24,-20 0,-20C24,-20 42,-10 34,8Q0,16 -34,8Z','#D9A050',-4,-4,2.4)+ln('M-18,-14q4,8 0,14M-2,-17q4,8 0,16M14,-15q4,8 0,14',2.2,'#9a6a28'),x,y,s);c.ekm=ekm;
L['HB.2.3.2_T02_y']=()=>{const fon=(w,h)=>A.duvar(w,h,300,'#FBE6C0','#C99560',{desen:'badana',zemin:'karo'});
 const rf=(x,y,w,m)=>[0,1].map(j=>R(x,y+j*62,w,48,'#8d5f33',2,2)+[...Array(m)].map((_,i)=>ekm(x+w*(i+.5)/m,y+34+j*62,.62)).join('')+RS(x-4,y+46+j*62,w+8,9,'#C08A50',2)).join('');
 const tz=(x,w,y=338,hh=110)=>go(x+w/2,y+hh,w/2+8,8)+RS(x,y,w,hh,'#C98F52',3)+ln([...Array(Math.max(1,Math.round(w/40)-1))].map((_,i)=>`M${x+(i+1)*40},${y+4}v${hh-8}`).join(''),2,'#8d5f33')+RS(x-8,y-12,w+16,16,'#EDE3D2',4);
 const fc=o=>parcalar({yas:Y,stil:'kisa',sac:'#46342A',biyik:1,giysi:'#fff',onluk:'#fff',asci:'#fff',altR:'#5B6670',s:.6,yuz:'guler',golge:false,...o});
 return pan(1080,540,[(w,h)=>{let q=fon(w,h)+rf(14,64,130,2);const f=fc({x:66,y:432,don:.6,sag:{hedef:[116,190],el:'acik',aci:-170}});q+=f.arka+f.govde+f.bas+tz(-10,150)+f.kol;
   // açık kapı: dış manzara
   q+=R(206,70,100,300,'#fff',3)+clip('M214,78H298V370H214Z',A.sokak({w:260,h:310,zy:280,duzen:1}).replace(/^/,'<g transform="translate(190,70)">')+'</g>')+D('M214,78H298V370H214Z')+D('M298,78L336,58V404L298,370Z','#CFEAF4')+ln('M308,190l18,-46',4,'#fff');
   return q+k('elif',{x:226,y:h-18,s:.72,yuz:'guler',don:-.5,sol:{hedef:[158,250],el:'acik',aci:170},sag:{hedef:[276,358],el:'tut',nesneUst:rot(0,ekm(0,-20,.6,-80)+ekm(4,4,.62,-74)+S('M-24,-6L-18,-12L-10,-6L-2,-12L6,-6L14,-12L22,-6L20,64H-22Z','#D8B486',-4,-3),0,6,.9)}})},
  (w,h)=>{let q=fon(w,h)+rf(20,64,190,3)+A.pencere(290,70,90,110,{dis:'yaz'});const f=fc({x:74,y:430,don:.6,sag:{hedef:[132,320],el:'acik',aci:-60}});q+=f.arka+f.govde+f.bas+tz(-10,150)+ekm(60,326,.7)+f.kol;
   q+=yt({x:204,y:458,s:.62,govde:'yan',yon:-1,stil:'kisa',sac:'#8A6A48',giysi:'#5AA6A6',altR:'#5B6670',yuz:'normal',don:-.7})+yt({x:298,y:470,s:.62,govde:'yan',yon:-1,ortu:'#D9728A',giysi:'#6A7FB0',alt:'etek',altR:'#46558A',yuz:'mutlu',don:-.7,capraz:'#8A5A34'});
   return q+k('elif',{x:392,y:478,s:.66,govde:'yan',yon:-1,yuz:'mutlu',don:-.6})},
  (w,h)=>{let q=fon(w,h)+rf(150,64,170,3);const f=fc({x:80,y:434,s:.64,don:.6,ly:.3,sag:{hedef:[150,312],el:'avuc',aci:-70}});q+=f.arka+f.govde+f.bas+tz(-10,176,346)+ekm(56,332,.95)+f.kol;
   return q+k('elif',{x:248,y:h-20,s:.76,govde:'yan',yon:-1,yuz:'guler',don:-.5,yakin:{hedef:[176,306],el:'avuc',nesne:O(-6,-10,8,'#F5C842',2)+O(6,-12,8,'#C9CDD1',2)+O(0,-20,8,'#F5C842',2)}})}],r3,{ws:[290,440,310]})};
// ---- salon koltuğu önden (arka, on)
const kolS=(x,y,s=1,f='#C23E39')=>({arka:G(x,y,s,S('M-62,-20V-176Q-62,-206 -30,-206H30Q62,-206 62,-176V-20Z',f)+S('M-60,-104H60L70,-74H-70Z',koy(f,1.1))),on:G(x,y,s,RS(-70,-76,140,26,f,6)+RS(-60,-50,120,40,koy(f,.8),2)+RS(-56,-10,14,10,'#3b3b3b',1)+RS(42,-10,14,10,'#3b3b3b',1)+[-1,1].map(i=>RS(i*76-11,-134,22,122,koy(f,.86),6)+RS(i*76-15,-142,30,14,'#8A5A34',5)).join(''))});c.kolS=kolS;
const otur=(o,x,y,s,f)=>{const t=kolS(x,y,s,f),q=parcalar(o);return t.arka+q.arka+t.on.replace(/^/,'')+q.govde+q.bas+q.kol};c.otur=otur;
L['HB.2.3.2_T03_y']=()=>{const w=980,h=640;let q=A.duvar(w,h,330,'#8E3A44','#6B4B42',{desen:'cizgi',zemin:'duz'});
 q+=S('M-5,-5H985V56Q940,96 895,56Q850,96 805,56Q760,96 715,56Q670,96 625,56Q580,96 535,56Q490,96 445,56Q400,96 355,56Q310,96 265,56Q220,96 175,56Q130,96 85,56Q40,96 -5,56Z','#C23E39',0,-6)+[[-5,1],[985,-1]].map(([x,a])=>S(`M${x},50H${x+a*110}C${x+a*100},180 ${x+a*70},260 ${x+a*40},330V360H${x}Z`,'#C23E39',-5,0)+ln(`M${x+a*30},60Q${x+a*30},200 ${x+a*16},330M${x+a*64},60Q${x+a*60},200 ${x+a*30},300`,2.4,'#8c2925')).join('');
 q+=[[250],[490],[730]].map(([x])=>RS(x-10,130,20,34,'#D9A93C',4)+S(`M${x-24},132L${x-14},100H${x+14}L${x+24},132Z`,'#FBE28A',-2,-2)).join('');
 q+=R(-5,330,w+10,40,'#5B3E37',0)+[60,170,280,390,500,610,720,830,940].map(x=>{const t=kolS(x,440,.66,'#A83732');return t.arka}).join('')+R(-5,404,w+10,40,'#7A5449',0)+R(-5,440,w+10,220,'#8E6354',0);
 const X=[396,600,806];X.forEach(x=>{const t=kolS(x,566,1.12);q+=t.arka+t.on});
 q+=yt({x:396,y:596,s:.86,durus:'otur',otur:112,stil:'topuz',sac:'#5B3A26',giysi:'#4F8FCB',alt:'elbise',altR:'#4F8FCB',yuz:'normal',don:-.3,golge:false})+yt({x:600,y:596,s:.86,durus:'otur',otur:112,stil:'kisa',sac:'#46342A',giysi:'#8A5A34',altR:'#4B535B',yuz:'normal',don:-.1,golge:false});
 q+=k('yusuf',{x:176,y:604,s:.98,yuz:'dusun',don:.8,bakis:[800,360],sag:{hedef:[292,356],el:'tut',aci:-110,nesne:rot(-14,RS(-14,-44,28,48,'#FFF1C9',3,-2,-2)+ln('M-14,-12H14',1.8)+O(0,-28,6,'#D94B45',1.6))}});
 return[w,h,q]};
L['HB.2.3.2_T04_y']=()=>{const w=980,h=640;let q=oIci(w,h,{t:1,tut:[210,330,560,860]});
 const f='#5F8F6A';[[70,{stil:'kivir',sac:'#A8733F',giysi:'#5AA6A6'}],[790,{ortu:'#E9C46A',giysi:'#9A78BE'}],[900,{stil:'kisa',sac:'#C9CDD1',giysi:'#8E5A6E',gozluk:1}]].forEach(([x,o])=>{const t=c.kolS(x,520,.92,f);q+=t.arka+t.on+yt({x,y:540,s:.7,durus:'otur',otur:110,altR:'#5B6670',yuz:'mutlu',golge:false,...o})});
 q+=RS(262,66,12,520,'#F5C842',3);
 const kd={x:640,y:604,s:.9,yas:Y,govde:'yan',yon:-1,eg:-12,stil:'uzun',sac:'#5B3A26',giysi:'#E3CDA4',palto:'#E3CDA4',altR:'#5B6670',yuz:'uzgun',bakis:[380,300]};
 q+=yt({...kd,uzak:{yer:[-10,150]},yakin:{hedef:[580,372],el:'acik',aci:120}});
 const kr={...C.kerem,x:372,y:606,s:.98,govde:'yan',yon:-1,yuz:'normal',don:-.8};
 // dev sırt çantası
 q+=G(478,408,1,S('M-74,96C-88,40 -86,-60 -66,-104Q-54,-128 -18,-128H18C60,-126 84,-84 88,-20C92,40 88,84 74,102Q0,118 -74,96Z','#F5C842',-9,-6)+D('M-68,-52Q0,-30 84,-50','none',3)+S('M-12,-10H62Q74,-10 74,4V60Q74,76 58,76H-8Q-22,76 -22,60V4Q-22,-10 -12,-10Z','#F2B632',-5,-4)+ln('M-14,20H68',2.6)+R(20,14,14,22,'#C9CDD1',3,2)+ln('M-18,-128q18,-26 36,0',8)+ln('M-18,-128q18,-26 36,0',4,'#D9A02B')+ln('M-52,-90q-8,40 -4,80M70,-60q12,40 10,90',2.2,'#B98A1E'));
 q+=kisi({...kr,uzak:{hedef:[268,330],el:'tut'},yakin:{yer:[-6,140]}})+ln('M372,330C404,328 416,360 408,440',11)+ln('M372,330C404,328 416,360 408,440',6.4,'#D9A02B');
 return[w,h,q]};
module.exports=L;if(require.main===module)c.run(L);
