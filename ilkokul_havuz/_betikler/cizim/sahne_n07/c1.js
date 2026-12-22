const X=require('./o.js');const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,ver,A,Z,Y4,M,H5,H2,V,K9,K18,U,go,flip,yan,n3,ses,isin,titre,kulakTut,pr,kar,kitapE,hoparlor,minder,deniz,dalga,defter,ter,nota}=X;const L=module.exports={};
const tilkiKukla=(k=1)=>{const f='#E8702A';return G(0,0,k,S('M-26,70V14Q0,-6 26,14V70Z',f)+D('M-12,70V26Q0,14 12,26V70Z','#fff',0)+limb([[-22,24],[-46,8]],15,f)+limb([[22,24],[46,8]],15,f)+S('M-44,-44L-46,-84L-18,-64Q0,-68 18,-64L46,-84L44,-44C46,-22 22,-6 0,6C-22,-6 -46,-22 -44,-44Z',f,-4,-3)+D('M-44,-40C-28,-40 -10,-28 0,-12C10,-28 28,-40 44,-40C44,-20 22,-6 0,6C-22,-6 -44,-20 -44,-40Z','#fff',2)+O(-17,-42,5,'#222',0)+O(17,-42,5,'#222',0)+E(0,2,7,6,'#222',0))};
L['T.D.2.5_O03_y']=()=>{let q=A.duvar(900,640,370,'#E1EFD9','#C99560',{desen:'cizgi'})+[20,250,480,710].map((x,i)=>A.raf(x,384,176,320,4,{t:i+1})).join('')+A.hali(470,630,840,200,['#8A62B0','#F1E3C2','#5AA6A6']);
 // arka sıra: uzakta, solda-sağda değil: izleyiciler sağda, anlatıcı solda
 const a=parcalar({x:150,y:600,s:.86,yas:'yetiskin',durus:'otur',otur:52,golge:false,stil:'kivir',sac:'#7B4B2C',giysi:'#D9728A',puan:'#fff',alt:'pantolon',altR:'#5B6670',yuz:'guler',don:.6,ly:.3,sag:{hedef:[262,500],el:'tut'},sol:{hedef:[70,400],el:'avuc'}});
 const ar=(x,o)=>kisi({x,y:520,s:.76,durus:'dizOn',golge:false,yuz:'zor',goz:'acik',don:-.7,ly:-.1,...o});
 q+=ar(480,{stil:'dik',giysi:'#F5C842',altR:'#4A5F86',egBas:14})+ar(632,{stil:'orgu',sac:'#26211f',giysi:'#4F8FCB',altR:'#59606E',egBas:-14})+ar(786,{stil:'kisa',sac:'#A5561A',giysi:'#6BAF5B',altR:'#6B5B4A',egBas:14});
 const on=(x,o)=>kisi({x,y:616,s:.84,durus:'bagdas',golge:false,yuz:'guler',don:-.7,ly:.4,...o});
 q+=on(430,{stil:'kisa',sac:'#26211f',giysi:'#D94B45',altR:'#4A5F86'})+on(592,{stil:'kut',sac:'#7B4B2C',giysi:'#8A62B0',altR:'#59606E'})+on(752,{stil:'kivir',giysi:'#EE8F3F',altR:'#4F6A4F'});
 q+=RS(96,548,108,18,'#C98F52',4)+[108,178].map(x=>RS(x,564,14,46,'#A9713A',1)).join('')+a.arka+a.govde+a.bas+a.kol+G(276,470,1.05,tilkiKukla());
 return[900,640,q]};
const saksiT=(x,y,k)=>G(x,y,k,S('M-56,-84H56L42,0H-42Z','#C97B4A')+RS(-64,-106,128,28,'#C97B4A',4)+E(0,-104,58,12,'#5B3A22')+[[-30,-105],[-8,-101],[16,-107],[36,-102]].map(([a,b])=>E(a,b,5,2.6,'#7E5636',0)).join(''));
const sulama=(k=1,f='#5FA552')=>G(0,0,k,ln('M26,-50C66,-64 70,0 30,-6',10)+ln('M26,-50C66,-64 70,0 30,-6',5,f)+S('M-30,-24L-70,-58L-62,-66L-26,-46Z',f)+S('M-86,-60L-60,-78L-54,-68L-76,-46Z',koy(f,.8))+S('M-30,-62H30L34,0H-34Z',f)+E(0,-62,30,7,koy(f,.6)));
L['T.D.2.5_O07_y']=()=>{let q=A.bahce({w:900,h:640,zy:270,duzen:2,cati:'#C9553F',evR:'#FBF0D4',citR:'#F4EFE4'});
 const y=parcalar({x:220,y:606,s:.94,stil:'dik',giysi:'#D94B45',altR:'#4A5F86',yuz:'guler',golge:false,don:.4,ly:.4,sag:{hedef:[336,318],el:'tut'},sol:{yer:[-14,110]}});
 const d=parcalar({x:716,y:604,s:.84,yas:'yasli',stil:'kisa',sac:'#C9CDD1',kas:'#999',biyik:0,giysi:'#F1E3C2',yelek:'#8A5A34',altR:'#59606E',yuz:'mutlu',don:-.4,ly:.9,golge:false,sag:{hedef:[768,156],el:'normal',aci:150},sol:{hedef:[660,432],el:'normal'}});
 q+=y.arka+y.govde+y.bas+d.arka+d.govde+d.bas+A.masa(450,424,860,130,90,'#D9A265',{ka:24})+go(420,524,60,8)+saksiT(420,524,1.02);
 q+=`<g transform="translate(356,346) rotate(18) scale(-1,1)">${sulama(1.05)}</g>`+ln('M452,326q6,40 0,78M464,330q6,36 2,70M440,330q4,40 -4,72',4.5,'#5CB0DD')+y.kol;
 q+=E(596,506,92,24,'#000',0,'opacity=".14"')+ES(596,498,92,25,'#fff',0,-4)+E(596,495,66,16,'#F3F6F9',2)+[[554,494,-24],[597,487,8],[640,495,28]].map(([x,yy,a])=>rot(a,S('M-19,3C-21,-11 -8,-15 0,-10C8,-15 21,-11 19,3C16,14 -16,14 -19,3Z','#A5653A',-3,-3,2.4)+ln('M-5,-7Q0,-3 5,-7',3.4,'#F6E6CC')+ln('M-12,1q2,-6 6,-7',2,'#D9A27C'),x,yy,1)).join('')+d.kol+ln('M790,128q8,-6 8,-14M802,142q10,-2 14,-10',3.4);
 return[900,640,q]};
const boyaD=(x,y,a,c)=>rot(a,R(-60,-9,104,18,c,4)+R(-44,-9,12,18,koy(c,.75),0,2)+R(22,-9,10,18,koy(c,.75),0,2)+D('M44,-9L64,-3V3L44,9Z',c,2.4),x,y);
// boya kalemi dokusu
const tar=(x0,y0,x1,y1,c,a=13,w=5,sd=3)=>{const r=A.rast(sd);let q='';for(let x=x0-(y1-y0);x<x1;x+=a)q+=`M${x+r()*5},${y1-r()*6}L${x+(y1-y0)*.9+r()*6},${y0+r()*8}`;return clip(rr(x0,y0,x1-x0,y1-y0,2),ln(q,w,c))};
const yavruK=(x,y,a=0,k=1)=>rot(a,[[-12,-13,-40],[-12,13,40],[14,-13,40],[14,13,-40]].map(([p,t,g])=>rot(g,E(0,0,8,4.5,'#7FBF63',2),p,t)).join('')+E(25,0,8,7,'#7FBF63',2)+O(28,-2,1.8,'#222',0)+E(0,0,19,14,'#4F9E55',2.4)+ln('M-9,-10L9,10M9,-10L-9,10M-18,0H18',1.8,'#2F6B38'),x,y,k);
L['T.D.2.5_O08_y']=()=>{let q=R(0,0,900,620,'#E2B981',0,0)+ln('M0,110H900M0,250H900M0,400H900M0,520H900',2,'#C99A5E')+ln('M90,60q80,-8 160,0M600,460q90,-10 180,0M300,560q60,-6 120,0',2,'#C99A5E');
 const kag=(x,a,ic)=>rot(a,R(-6,8,420,390,'#000',4,0,'opacity=".13"')+R(-12,-4,420,390,'#fff',3)+`<g transform="translate(8,16)">${ic}</g>`,x,34);
 const W=380,H=350;
 const s1=clip(rr(0,0,W,H,6),R(0,0,W,140,'#5C74B8',0,0)+tar(0,0,W,140,'#3F558F',12,6)+R(0,140,W,210,'#F6DFA0',0,0)+tar(0,140,W,H,'#EBC76E',15,5,8))+ln(`M0,140Q100,134 200,142T${W},138`,4,'#8A6A34')+D('M62,28C40,36 34,72 62,88C38,96 8,76 14,46C20,22 44,18 62,28Z','#FBE28A',3)+[[120,40],[190,70],[250,34],[320,60],[350,110],[150,100]].map(([x,y])=>ln(`M${x-9},${y}H${x+9}M${x},${y-9}V${y+9}`,3.4,'#FBE28A')).join('')
  +E(98,284,76,34,'#C99A4E',3)+E(98,288,60,23,'#9A6F30',2.4)+[[66,288],[92,280],[118,290],[82,300],[108,304]].map(([x,y])=>O(x,y,12,'#fff',2.6)).join('')+O(150,262,12,'#fff',2.6)
  +(()=>G(244,214,.98,S('M-62,14C-92,30 -88,54 -58,48L-34,26Z','#7FBF63')+S('M50,24C60,62 86,70 92,56C94,38 78,22 64,12Z','#7FBF63')+S('M78,-12C96,-34 128,-28 126,-4C124,14 96,16 80,8Z','#7FBF63')+O(110,-10,4.4,'#222',0)+ln('M114,6q-8,2 -14,-2',2.8)+S('M-88,18C-84,-46 -40,-74 6,-72C58,-68 90,-26 88,18Q0,42 -88,18Z','#4F9E55')+D('M-30,-24L4,-40L38,-24L36,4L2,14L-30,4Z','#8CC56C',2.6)+ln('M-30,-24L-62,-40M4,-40V-70M38,-24L68,-36M36,4L74,18M2,14V28M-30,4L-70,20',2.6)))();
 const s2=clip(rr(0,0,W,H,6),R(0,0,W,80,'#BFE5F7',0,0)+tar(0,0,W,80,'#9BD0EC',13,5)+R(0,80,W,80,'#4F9CD0',0,0)+tar(0,80,W,160,'#357FB5',12,5,5)+R(0,160,W,190,'#F6DFA0',0,0)+tar(0,160,W,H,'#EBC76E',15,5,9))+ln(`M0,160q24,-16 48,0t48,0t48,0t48,0t48,0t48,0t48,0t48,0`,8,'#fff')+O(322,38,22,'#FBD24A',3)+isin(322,38,28,40,[0,45,90,135,180,225,270,315],'#F2A93B',4)+ln('M20,116q14,-10 28,0t28,0M150,126q14,-10 28,0t28,0M280,112q14,-10 28,0t28,0',3.4,'#fff');
 const ys=[[56,226],[128,268],[196,214],[262,276],[326,228]];
 const iz=ys.map(([x,y],i)=>ln([0,1,2,3].filter(j=>y+42+j*16<344).map(j=>`M${x-13},${y+40+j*16}l6,5M${x+13},${y+40+j*16}l-6,5`).join(''),3,'#A9803A')).join('');
 q+=kag(26,-2,s1)+kag(484,2,s2+iz+ys.map(([x,y],i)=>yavruK(x,y,-90+[4,-8,6,-5,8][i],1.42)).join(''));
 q+=boyaD(150,474,-8,'#5FA552')+boyaD(330,486,10,'#F5C842')+boyaD(560,480,-6,'#4F8FCB')+boyaD(740,488,12,'#B97F48');
 return[900,620,R(0,0,900,620,'#fff',0,0)+clip(rr(0,0,900,532,0),q)+T(218,592,'1. resim',32)+T(676,592,'2. resim',32)]};
const kopekB=(k=1)=>G(0,0,k,S('M112,-6L176,-62C168,-30 166,-14 178,34L120,14Z','#8697A5',-4,-3)+S('M-20,-46L28,-104C36,-80 40,-62 52,-44Z','#8697A5',-4,-3)+S('M-168,6C-150,-34 -80,-60 -10,-54C50,-50 100,-24 128,0C96,30 40,48 -20,50C-90,52 -150,34 -168,6Z','#9BAAB6',-5,-6)+D('M-158,18C-110,20 -40,34 20,26C60,22 100,8 122,4C92,32 40,48 -20,50C-86,52 -140,38 -158,18Z','#EEF3F6',2)+S('M-36,34L-22,88L16,38Z','#8697A5',-3,-3)+O(-116,-10,7,'#222',0)+O(-114,-12,2.2,'#fff',0)+ln('M-76,-22q-8,18 0,34M-62,-24q-8,20 0,38M-48,-26q-8,22 0,42',3)+D('M-152,20Q-122,34 -92,22Q-112,42 -140,36Z','#7E3A3A',2.4)+D('M-144,24l5,8l5,-6l6,8l5,-7l6,7l5,-8l5,5l4,-6',"#fff",1.6));
L['T.D.2.5_O15_y']=()=>{let q=R(0,0,900,640,'#33496B',0,0)+R(-5,470,910,175,'#2A3A55',0,2.4)+ln('M0,540H900M0,600H900',2,'#223049');
 q+=RS(20,40,630,440,'#22304A',10)+R(40,60,590,400,'#5CB6DE',4)+clip(rr(40,60,590,400,4),D('M60,50L160,470H280L150,50ZM360,50L440,470H540L440,50Z','#8AD0EC',0,'','').replace('/>',' opacity=".5"/>')+D('M30,420C120,390 220,430 330,412S560,400 640,424V470H30Z','#EAD6A0',2)+ln('M90,420q-20,-40 0,-76t0,-70M116,424q20,-32 0,-62t4,-50M590,420q-20,-40 0,-76t0,-64',11,'#3F9E72')+[[560,120],[580,96],[548,86],[90,140],[104,116]].map(([x,y])=>O(x,y,7,'#D9F2FB',2)).join(''))+G(330,196,1.28,kopekB())+D(rr(40,60,590,400,4))+ln('M60,100L100,60M60,130L128,62',5,'#D9F2FB');
 const c=(x,o)=>{const oo={x,y:618,s:.8,golge:true,arkadan:0,govde:'yan',yon:1,yuz:'saskin',...o};return oo};
 // çocuklar camın önünde: yandan, cama (yukarı) bakıyor; ikisi sağa, ikisi sola
 const kd=(x,yon,ox,o)=>{const oo={x,y:614,s:.82,govde:'yan',yon,yuz:'saskin',bakis:[330,200],...o};const g=nokta(oo);return kisi({...oo,yakin:{hedef:[x+yon*64,g.omuzSag?g.gogus[1]-60:370],el:'acik',aci:180},uzak:{hedef:[x+yon*78,g.gogus[1]-34],el:'acik',aci:180}})};
 q+=kd(96,1,0,{stil:'kisa',giysi:'#F5C842',altR:'#4A5F86'})+kd(234,1,0,{stil:'orgu',sac:'#7B4B2C',giysi:'#D94B45',altR:'#7A5FA0'})+kd(432,-1,0,{stil:'dik',sac:'#A5561A',giysi:'#6BAF5B',altR:'#6B5B4A'})+kd(570,-1,0,{stil:'kut',sac:'#26211f',giysi:'#F29BB2',altR:'#4A5F86'});
 q+=kisi({x:772,y:606,s:.84,yas:'yetiskin',stil:'kisa',sac:'#26211f',giysi:'#fff',yelek:'#EE8F3F',altR:'#8D949B',yuz:'konus',don:-.5,sol:{hedef:[678,150],el:'acik',aci:170},sag:{yer:[22,130]}});
 return[900,640,q]};
const roket=(k=1,al=0)=>G(0,0,k,(al?S('M-34,0C-60,40 -40,70 -30,110C-16,84 -10,120 0,160C10,120 18,84 32,110C42,70 58,40 34,0Z','#F2843A',-4,0)+D('M-18,0C-30,34 -16,50 -10,84C-4,64 0,80 4,104C8,76 12,60 14,76C22,50 28,30 18,0Z','#FBD24A',2):'')+S('M-46,-90L-88,-30V10L-44,-16Z','#D94B45',-3,-3)+S('M46,-90L88,-30V10L44,-16Z','#D94B45',-3,-3)+S('M-28,-6H28L36,14H-36Z','#5B6670')+S('M-46,-10V-190C-46,-250 -20,-290 0,-312C20,-290 46,-250 46,-190V-10Z','#F6F8FA',-9,0,2.6,'#CBD3DA')+D('M-33,-252C-22,-280 -10,-300 0,-312C10,-300 22,-280 33,-252Q0,-240 -33,-252Z','#D94B45')+O(0,-190,22,'#C9CDD1')+O(0,-190,14,'#7CC0E6')+R(-46,-100,92,14,'#4F8FCB',0,2)+ln('M0,-60V-14',5));
L['T.D.2.5_T05_y']=()=>yan(3,450,.74,(i,w,h)=>{const c=w/2;
 if(i<2){let q=R(0,0,w,h,i?'#9BD3F0':'#CDEBFA',0,0)+A.bulut(70,90,.7)+A.bulut(w-60,i?200:130,.6);
  if(i==0){q+=A.tepe(w,h*.72,h,'#93C97C',14)+D(`M-5,${h*.78}H${w+5}V${h+5}H-5Z`,'#C9CDD1',2.4)+RS(c-120,h-110,240,30,'#8b949c',3);
   q+=G(c,h-124,1.18,roket());const lx=c+82;q+=ln(`M${lx-16},${h-60}V150M${lx+16},${h-60}V150`,9)+ln(`M${lx-16},${h-60}V150M${lx+16},${h-60}V150`,5,'#E0A32E')+ln([...Array(12)].map((_,j)=>`M${lx-16},${h-84-j*31}H${lx+16}`).join(''),6)+ln([...Array(12)].map((_,j)=>`M${lx-16},${h-84-j*31}H${lx+16}`).join(''),3,'#E0A32E');
   const fr=(a,x,y)=>rot(a,RS(-4,-6,8,44,'#C98F52',2)+R(-10,-14,20,10,'#C9CDD1',1,2)+S('M-13,-40H13V-14H-13Z','#fff',-2,0,2.2),x,y);
   const is=(x,y,s,o)=>kisi({x,y,s,yas:'yetiskin',baret:'#F5C842',giysi:'#4F8FCB',yelek:'#EE8F3F',altR:'#4A5060',yuz:'mutlu',...o});
   q+=is(70,h-34,.6,{govde:'yan',yon:1,bakis:[c,200],yakin:{hedef:[118,h-282],el:'tut',nesne:fr(30,0,0)},uzak:{yer:[6,96]}})+S(`M20,${h-60}H62L58,${h-18}H24Z`,'#C9CDD1')+E(41,h-60,21,6,'#fff',2);
   q+=is(w-54,h-26,.6,{govde:'yan',yon:-1,stil:'kisa',sac:'#7B4B2C',bakis:[c,200],yakin:{hedef:[w-104,h-276],el:'tut',nesne:fr(-30,0,0)},uzak:{yer:[6,96]}});return q}
  q+=A.tepe(w,h*.88,h,'#93C97C',10);const pf=(x,y,r)=>S(scal([[x-r,y],[x-r*.8,y-r*.7],[x-r*.1,y-r],[x+r*.7,y-r*.7],[x+r,y],[x+r*.7,y+r*.6],[x-r*.6,y+r*.6]],r*.58),'#fff',-4,-4,2.4,'#D5DCE2');
  q+=[[c-112,h-60,62],[c+112,h-56,64],[c-52,h-96,56],[c+56,h-92,56],[c,h-50,66],[c-150,h-24,56],[c+154,h-20,56],[c-20,h-130,40],[c+26,h-160,32]].map(p=>pf(...p)).join('')+G(c,h-320,.84,roket(1,1));q+=ln(`M${c-110},${h-420}v70M${c+110},${h-420}v70M${c-92},${h-300}v50M${c+92},${h-300}v50`,5,'#fff');return q}
 let q=R(0,0,w,h,'#C9D3DC',0,0)+ln(`M0,130H${w}M0,${h-120}H${w}M60,0V130M${w-60},0V130M60,${h-120}V${h}M${w-60},${h-120}V${h}`,2.4,'#93A1AE')+O(c+60,190,0,'#fff')+O(100,150,72,'#8b949c')+O(100,150,58,'#1F2B4A')+clip(el(100,150,58,58),S(el(122,186,46,46),'#5FA9D4')+D('M96,166q16,-16 34,-6q6,20 -12,22q-22,4 -22,-16Z','#7FBF63',1.6)+[[70,120],[96,106],[128,118],[62,156]].map(([x,y])=>O(x,y,2.6,'#fff',0)).join(''))+O(100,150,58,'none');
 q+=RS(230,44,120,76,'#5B6670',8)+[[250,64,'#D94B45'],[276,64,'#F5C842'],[302,64,'#6BAF5B'],[328,64,'#4F8FCB']].map(([x,y,f])=>O(x,y,8,f,2)).join('')+R(244,82,92,26,'#9BD3F0',3,2);
 const f='#F6F8FA',g='#CBD3DA';
 const o={x:0,y:0,s:1,stil:'kisa',yas:'yetiskin',yuz:'guler',boyunsuz:1};
 const kf=kisi({x:0,y:430,s:.78,yas:'yetiskin',stil:'kisa',sac:'#46342A',giysi:f,altR:f,yuz:'guler',don:.4,ly:.3,golge:false,ayakTip:'bot',ayakkabi:'#8D949B',sag:{hedef:[96,92],el:'tut'},sol:{hedef:[-104,190],el:'acik'}});
 const nb=nokta({x:0,y:430,s:.78,yas:'yetiskin'}).bas;
 q+=rot(16,S('M-60,'+(nb[1]+48)+'H60V'+(nb[1]+180)+'H-60Z','#A9B1B8')+kf+RS(-22,nb[1]+76,44,32,'#C9CDD1',4)+O(-9,nb[1]+90,4.5,'#D94B45',1.6)+O(8,nb[1]+90,4.5,'#4F8FCB',1.6)+limb([[nb[0]-34,nb[1]+44],[nb[0]+34,nb[1]+44]],10,'#A9B1B8'),c-6,170);
 q+=rot(-14,S('M-40,12L-34,-4H34L40,12Z','#6DB35A',0,-2,2)+S('M-44,2C-44,-34 44,-34 44,2Q0,-6 -44,2Z','#E2A85C')+D('M-42,-1L-20,9L0,-2L22,9L42,-1Z','#FBD24A',2)+S('M-42,12H42V24Q0,34 -42,24Z','#E2A85C'),w-104,196,.95)+ln(`M${w-46},${160}q14,8 14,24M${w-130},${140}q10,-12 24,-12`,3.4);
 return q},{et:n3});
L['T.D.2.5_T14_y']=()=>{let q=A.sinif({w:900,h:640,zy:380,duzen:1,renk:'krem',yok:['pencere','raf'],desen:'lambri'})+A.pencere(700,60,150,180,{perde:'#5AA6A6'});
 q+=kisi({x:106,y:540,s:.82,yas:'yetiskin',stil:'uzun',sac:'#46342A',giysi:'#8D949B',yaka:'gomlek',alt:'etek',altR:'#4A5060',yuz:'konus',don:.6,sag:{hedef:[196,280],el:'avuc'},sol:{yer:[-20,130]}});
 const def=(x,ciz)=>D(`M${x-52},548L${x-42},524H${x+42}L${x+52},548Z`,'#fff')+ln(`M${x},524V548`,2)+(ciz?ln(`M${x-40},532q8,-4 16,0t14,0M${x-43},540q9,-4 17,0t16,0`,2,'#4F6FB5'):'');
 const c=(x,o,ek='')=>{const p=parcalar({x,y:624,s:.84,durus:'otur',otur:96,golge:false,altR:'#59606E',...o});return p.arka+p.govde+p.bas+A.sira(x,648,236,122)+ek+p.kol};
 q+=c(320,{stil:'at',sac:'#7B4B2C',giysi:'#5FA552',hirka:'#F1E3C2',yuz:'mutlu',don:-.6,ly:-.35,sag:{kalem:[346,538],kalemRenk:'#D94B45'},sol:{hedef:[270,542]}},def(320,1));
 q+=c(560,{stil:'kisa',sac:'#26211f',giysi:'#D94B45',yuz:'mutlu',don:-.6,ly:-.35,sol:{hedef:[548,534],el:'normal',aci:-60},sag:{hedef:[572,534],el:'normal',aci:60}});
 q+=c(788,{stil:'dik',sac:'#A5561A',giysi:'#3F78B5',yaka:'gomlek',yuz:'normal',don:.9,ly:-.8,sag:{kalem:[812,538],kalemRenk:'#F5C842'},sol:{hedef:[738,542]}},def(788,0));
 return[900,640,q]};
const yildiz=(x,y,r,f='#F5C842')=>D([...Array(10)].map((_,i)=>{const a=(i*36-90)/57.3,k=i%2?r*.45:r;return(i?'L':'M')+(x+k*Math.cos(a)).toFixed(1)+','+(y+k*Math.sin(a)).toFixed(1)}).join('')+'Z',f,2);
const kulk=(b,s,c='#D94B45')=>G(b[0],b[1],s,ln('M-52,2C-60,-92 60,-92 52,2',13)+ln('M-52,2C-60,-92 60,-92 52,2',7,c)+RS(-68,-16,24,44,c,10)+RS(44,-16,24,44,c,10));
L['T.D.2.5_T18_y']=()=>yan(3,460,.74,(i,w,h)=>{const c=w/2;let q=A.oda({w,h,zy:h*.55,duzen:9,renk:'sari',desen:'nokta'})+A.pencere(40,56,110,130,{perde:'#6BAF5B'})+RS(210,170,150,14,'#A8733F',3)+A.kitap(224,170,110,76,4);
 const o={x:c,y:h-20,s:1,durus:'otur',otur:96,golge:false,stil:'dik',sac:'#46342A',giysi:'#4F8FCB',kol:'kisa',altR:'#59606E'};const b=nokta(o).bas,my=h-200;
 const masa=A.masa(c,my,w-24,90,90,'#D9A265',{ka:18,i:26});
 const cal=(x,y)=>go(x,y+2,32,5)+RS(x-28,y-52,56,52,'#5AA6A6',8)+O(x,y-19,11,'#fff',2)+R(x-19,y-45,38,11,'#CFEBF5',2,1.8);
 if(i==0){const p=parcalar({...o,yuz:'mutlu',goz:'acik',don:.2,sol:{hedef:[b[0]-62,b[1]-26],el:'tut',aci:170},sag:{hedef:[c+92,h-142],el:'acik',aci:-40}});return q+p.arka+p.govde+p.bas+kulk([b[0],b[1]-26],1)+masa+cal(c+132,h-124)+p.kol}
 if(i==1){const p=parcalar({...o,yuz:'huzur',egBas:0,sol:{hedef:[c-46,h-138],el:'normal'},sag:{hedef:[c+46,h-138],el:'normal'}});return q+p.arka+p.govde+p.bas+kulk(b,1)+masa+cal(c+132,h-124)+ln(`M${c+60},${b[1]+26}C${c+110},${b[1]+80} ${c+90},${h-160} ${c+108},${h-146}`,3.4)+p.kol+nota(c-110,b[1]-10,1.1,'#D94B45')+nota(c+96,b[1]-40,1.1,'#4F6FB5')+nota(c+120,b[1]+20,.8,'#5FA552')+nota(c-130,b[1]+50,.8,'#4F6FB5')}
 const p=parcalar({...o,yuz:'dusun',goz:'asagi',don:0,ly:.9,sol:{hedef:[c-74,h-130],el:'normal',aci:-30},sag:{hedef:[c+38,h-146],el:'tut',aci:30}});
 return q+p.arka+p.govde+p.bas+masa+D(`M${c-92},${h-112}L${c-76},${h-164}H${c+58}L${c+74},${h-112}Z`,'#fff')+ln(`M${c-9},${h-164}V${h-112}`,2.4)+ln([0,1,2].map(j=>`M${c-80-j*4},${h-150+j*13}H${c-18}`).join(''),1.8,'#C3CDD5')+[0,1,2].map(j=>yildiz(c+8+j*22,h-126,11)).join('')+p.kol+yildiz(c+36,h-156,12)+G(c+136,h-140,.82,ln('M-34,10C-40,-44 40,-44 34,10',13)+ln('M-34,10C-40,-44 40,-44 34,10',7,'#D94B45')+RS(-48,-4,24,38,'#D94B45',9)+RS(24,-4,24,38,'#D94B45',9))+yildiz(c-128,h-128,10)+yildiz(c-112,h-146,10)},{et:n3});
L['T.D.2.5_T20_y']=()=>{let q=A.duvar(900,640,400,'#F9E1E2','#C99560',{desen:'cizgi'})+RS(366,150,168,16,'#A8733F',3)+RS(386,166,14,26,'#8A5A34',1)+RS(500,166,14,26,'#8A5A34',1)+hoparlor(450,150,1.6,'#3F4B66')+ses(520,90,-10,3,14,14)+ses(380,90,190,3,14,14)+nota(610,80,1.3,'#4F6FB5')+nota(680,140,1.1,'#D94B45')+nota(290,70,1.3,'#5FA552')+nota(222,130,1.1,'#4F6FB5')+nota(560,170,1,'#5FA552')+nota(340,190,1,'#D94B45');
 q+=G(840,420,1.15,rot(0,U.gitar(),0,-60))+G(76,416,1,S('M-46,-70V-8Q0,14 46,-8V-70Z','#D94B45')+ln('M-46,-62L-26,-4L-8,-56L10,4L28,-56L46,-8',3,'#fff')+E(0,-70,46,14,'#FBF3DC'));
 q+=A.hali(450,630,840,150,['#5AA6A6','#F1E3C2']);
 q+=kisi({x:260,y:606,s:.94,stil:'uzun',sac:'#7B4B2C',giysi:'#F5C842',alt:'elbise',altR:'#F5C842',yuz:'guler',eg:-6,egBas:10,ayak:[[-40,-8],[26,-34]],sol:{hedef:[150,240],el:'acik',aci:160},sag:{hedef:[366,226],el:'acik',aci:-160}})+ln('M196,560q-16,8 -20,24M330,540q18,6 24,20',4.5,'#F2A93B');
 q+=kisi(kulakTut({x:640,y:606,s:.94,stil:'kisa',giysi:'#5FA552',kol:'kisa',altR:'#4A5F86',yuz:'aci',goz:'sik'}));
 return[900,640,q]};
