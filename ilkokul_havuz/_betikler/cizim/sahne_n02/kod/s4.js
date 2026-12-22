const Z=require('./o.js');const{K,TEN,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,A,P,o,go,kz,pans,res,kon,tb,sirada,kutu,pal,Q}=Z;const L={};const KS='#7B4B2C',SM='#4F8FCB';
const can={giysi:'#fff',cizgi:SM,kol:'kisa',stil:'kisa'};const ece={stil:'at',sac:KS};
L['HB.2.2.1_T20_y']=()=>{const w=900,h=660,zy=440;let q=R(0,0,w,h,'#F6EBD6',0,0)+R(0,0,w,128,'#FBF6EA',0,0);
 // üst kat: vitrin + korkuluk
 q+=[30,250,470,690].map((x,i)=>RS(x,14,180,96,['#F0C98C','#BFD8CE','#E9B9C4','#C5CDE3'][i],2)+R(x+12,34,156,76,'#DDF1FA',0,2)+S(`M${x-4},14H${x+184}V34${[0,1,2,3,4,5].map(j=>`Q${x+184-j*31.3-15.6},48 ${x+184-(j+1)*31.3},34`).join('')}Z`,['#D94B45','#4F8FCB','#EE8F3F','#6BAF5B'][i],0,-3)).join('');
 q+=RS(-10,128,920,34,'#D6CDBB',0,0,-6)+R(-5,zy,w+10,h,'#E3DCCD',0,2.4)+ln([...Array(13)].map((_,i)=>`M${450+(i-6)*80},${zy}L${450+(i-6)*150},${h}`).join('')+[.25,.6].map(t=>`M0,${zy+220*t}H900`).join(''),1.6,'#C9C0AD');
 // merdiven (sol): 9 basamak, önden yükselen
 const n=9;let m='';for(let i=n-1;i>=0;i--){const t=i/n,W=216-t*50,y=470-i*34;m+=R(140-W/2,y-34,W,34,'#C2B7A3',0,2.4)+D(`M${140-W/2+3},${y-42}H${140+W/2-3}L${140+W/2},${y-32}H${140-W/2}Z`,'#EFE7D8',2.2)}
 q+=m;for(const s of[-1,1]){q+=ln(`M${140+s*112},380L${140+s*88},${98}`,12)+ln(`M${140+s*112},380L${140+s*88},${98}`,7,'#B97F48')+[0,1,2,3].map(i=>{const t=i/3.2;return ln(`M${140+s*(111-24*t)},${384-280*t}v72`,5,'#7A828A')}).join('')}
 // yürüyen merdiven (orta)
 let y='';for(let i=11;i>=0;i--){const t=i/12,W=150-t*34,yy=470-i*27;y+=R(440-W/2,yy-27,W,27,i%2?'#9AA3AA':'#AEB6BC',0,2)+ln([...Array(9)].map((_,j)=>`M${440-W/2+(j+1)*W/10},${yy-24}v21`).join(''),1.5,'#6E767E')+ln(`M${440-W/2+2},${yy-27}H${440+W/2-2}`,3.2,'#F5C842')}
 q+=y;const ins=(x,yy,s,k)=>kisi({x,y:yy,s,arkadan:1,golge:false,...k});q+=ins(436,236,.36,{yas:'yetiskin',giysi:'#5B7FA6',stil:'kisa'})+ins(446,372,.42,{yas:'yetiskin',giysi:'#6BAF5B',alt:'etek',altR:'#5B6670',stil:'topuz',sac:KS});
 for(const s of[-1,1]){const a=440+s*76,b=440+s*59;q+=S(`M${a},474V400L${b},112H${b+s*18}L${a+s*24},400V474Z`,'#CFE3EC',0,0)+ln(`M${a+s*12},474V398L${b+s*9},108`,16)+ln(`M${a+s*12},474V398L${b+s*9},108`,10,'#33393e')}
 // asansör
 q+=RS(640,166,220,308,'#A9B1B8',4)+R(664,190,172,284,'#59626B',0)+RS(668,194,80,280,'#CDEBF5',1,-6,0)+RS(752,194,80,280,'#CDEBF5',1,-6,0)+ln('M684,300L730,236M684,336L736,262M768,300L814,236M768,336L820,262',3.4,'#fff')+ln('M738,330v44M762,330v44',5,'#7A828A')+RS(843,318,12,34,'#EDF0F2',3,-1,-1,2)+O(849,328,3,'#F2A93B',1.4)+O(849,342,3,'#F2A93B',1.4);
 q+=kisi({x:360,y:645,s:.54,arkadan:1,...ece,giysi:'#FDFDFB',alt:'elbise',altR:'#FDFDFB'})+kisi({x:560,y:650,s:.52,yas:'yetiskin',arkadan:1,giysi:pal.t,alt:'etek',altR:'#5B7FA6',stil:'uzun',sac:KS});return[w,h,q]};
L['HB.2.2.1_T21_y']=()=>{let q=A.duvar(900,650,400,'#E4F1F3','#C9D3DC',{desen:'lambri',ah:110,zemin:'karo'})+A.pencere(60,50,170,160,{perde:'#8CC5C9'});
 q+=RS(690,60,170,150,'#fff',6)+ln('M775,64V206')+O(764,136,4,'#8a5a34',1.8)+O(786,136,4,'#8a5a34',1.8)+D('M737,112A20,20 0 1 0 737,150A16,16 0 1 1 737,112Z','#D8232A',0);
 q+=kisi({x:300,y:560,s:.9,yas:'yetiskin',giysi:'#8E6A4C',stil:'kisa',biyik:1,yuz:'mutlu',don:.2,ly:.5});
 q+=A.sanOn(400,596,1.08,'#4F8FCB');
 const z=parcalar({x:400,y:604,s:1.04,durus:'otur',otur:98,giysi:pal.s,kol:'kisa',stil:'kivirK',yuz:'mutlu',don:.5,sag:{hedef:[494,508],el:'normal',aci:-20,kol:'kolsuz'},sol:{hedef:[362,480],el:'normal'}});q+=z.arka+z.govde+z.bas+z.kol;
 const n=nokta({x:400,y:604,s:1.04,durus:'otur',otur:98,don:.5});const sx=(n.omuzSag[0]+12),sy=n.omuzSag[1]+34;
 const h=parcalar({x:592,y:606,s:.9,meslek:'hemsire',giysi:'#8CC5E8',altR:'#8CC5E8',yon:-1,govde:'yan',stil:'topuz',sac:KS,yuz:'guler',ly:.4,yakin:{hedef:[sx+66,sy-14],el:'tut',aci:90},uzak:{hedef:[512,304],el:'tut',aci:120}});
 q+=h.arka+h.govde+h.bas;
 const c=G(sx+14,sy-12,1,rot(-10,ln('M-14,0H4',2.6,'#6E767E')+R(4,-8,44,16,'#EAF6FB',3,2.4)+R(8,-6,22,12,'#8CCBEE',1,0)+ln('M14,-7v6M22,-7v6M30,-7v6',1.6)+R(48,-3,20,6,'#fff',0,2)+R(66,-10,5,20,'#4F8FCB',1,2)));
 q+=c+h.kol+S(scal([[490,284],[503,277],[513,287],[507,300],[493,299]],9),'#fff',-2,-2,2.2);
 q+=RS(744,450,130,16,'#EDF0F2',3)+RS(756,466,10,150,'#A9B1B8',1)+RS(852,466,10,150,'#A9B1B8',1)+RS(760,540,98,10,'#C9CDD1',1)+G(782,450,1.15,S('M-15,-36H15V-3Q15,0 12,0H-12Q-15,0 -15,-3Z','#D9ECF5',-4,0)+R(-15,-22,30,12,'#8CC5E8',0,1.8)+RS(-10,-50,20,14,'#D94B45',2))+rot(-16,RS(-26,-9,52,18,'#EFC08E',9,-2,-2,2.2)+R(-9,-8,18,16,'#F8DFC2',1,1.6),836,436);
 return[900,650,q]};
const cantaYan=(k=1,c='#D94B45',asagi=0)=>G(0,0,k,S('M-32,96V28Q-32,0 0,0Q32,0 32,28V96Q32,104 24,104H-24Q-32,104 -32,96Z',c,-6,-4)+RS(-23,56,46,36,koy(c,1.15),6)+ln('M-23,66H23M-28,36H28',2.4,koy(c,.65))+ln('M-10,1Q0,-20 10,1',7)+ln('M-10,1Q0,-20 10,1',3.4,koy(c,.7)));
L['HB.2.2.1_T25_y']=()=>pans(480,[(w,h)=>{let q=A.sokak({w,h,zy:270,duzen:2,t:1});const k={x:138,y:448,s:.86,...can,yuz:'zor',altR:'#4A5F86',eg:9,egBas:4};const n=nokta(k);const p=parcalar({...k,sag:{hedef:[n.omuzSag[0]+2,n.omuzSag[1]+46],el:'tut',aci:150,dirsek:'asagi'}});
  const s=n.omuzSag;return[q+G(s[0]+26,s[1]+14,1.12,cantaYan(1))+p.arka+p.govde+p.bas+ln(`M${s[0]-14},${s[1]-8}Q${s[0]+10},${s[1]+30} ${s[0]+8},${s[1]+96}`,12)+ln(`M${s[0]-14},${s[1]-8}Q${s[0]+10},${s[1]+30} ${s[0]+8},${s[1]+96}`,7,'#A8322D')+p.kol].join('')},
 (w,h)=>{let q=A.park({w,h,zy:230,duzen:1,yok:['cicek']});const k={x:126,y:446,s:.86,...can,yuz:'zor',altR:'#4A5F86',eg:15,egBas:4};const p=parcalar({...k,sag:{hedef:[212,322],el:'tut',aci:0},sol:{hedef:[66,290],el:'normal',aci:30}});return q+go(214,446,30,5)+p.arka+p.govde+p.bas+G(214,336,1.02,cantaYan(1))+p.kol},
 (w,h)=>{let q=A.okulBahcesi({w,h,zy:270,duzen:2});const k={x:144,y:448,s:.9,...can,yuz:'guler',altR:'#4A5F86'};const n=nokta(k);const a=n.omuzSol,b=n.omuzSag;const p=parcalar({...k,sol:{hedef:[a[0]+2,a[1]+52],el:'tut',aci:-150,dirsek:'yan'},sag:{hedef:[b[0]-2,b[1]+52],el:'tut',aci:150,dirsek:'yan'}});
  const y0=a[1]-22;q+=S(`M${144-52},${y0+30}Q${144-52},${y0-8} 144,${y0-8}Q${144+52},${y0-8} ${144+52},${y0+30}V${y0+146}H${144-52}Z`,'#D94B45',-5,-3);
  const st=[a,b].map((u,i)=>{const e=i?-1:1;const d=`M${u[0]+e*11},${u[1]-8}Q${u[0]+e*15},${u[1]+50} ${u[0]+e*2},${u[1]+104}`;return ln(d,13)+ln(d,8,'#A8322D')}).join('');return q+p.arka+p.govde+st+p.bas+p.kol}],res(3));
L['HB.2.2.1_T29_y']=()=>{let q=A.bahce({duzen:1,h:650,zy:300,cati:'#A8604A',yok:[]});
 q+=A.masa(450,356,800,64,90,'#C98F52')+[270,332,56].map((x,i)=>P.kase(x+(i==2?14:0),396+i%2*12,.82,i%2?'#5AA6A6':'#C0704A')).join('')+G(600,398,.92,S('M-52,8C-60,-22 -30,-32 0,-32C30,-32 60,-22 52,8Z','#D9A25C',-5,-4)+ln('M-26,-20l12,18M-4,-24l12,20M18,-22l10,16',2.6,'#A8733F'));
 const av=(x,k)=>({sol:{hedef:[x-74,372],el:'acik',aci:172},sag:{hedef:[x+74,372],el:'acik',aci:188}});
 const cam=(x,yy,q0)=>G(x,yy,1,`<g transform="scale(${q0},1)">`+S('M-19,2C-20,-8 -16,-12 -17,-20C-18,-32 -10,-34 -9,-24C-9,-40 0,-42 1,-26C3,-40 12,-38 11,-22C16,-28 22,-22 19,-12C18,-2 20,8 12,14C0,20 -16,16 -19,2Z','#6B4526',-3,-3,2.4)+ln('M-8,-4q6,5 14,0M-6,6q6,3 12,0',2,'#46290F')+'</g>');
 [[150,{giysi:'#FDFDFB',stil:'uzun',sac:KS,altR:'#5B7FA6',yuz:'mutlu'}],[450,{giysi:pal.y,stil:'kisa',altR:'#7E6A50',yuz:'guler',eldiven:'#7A5230'}],[750,{giysi:pal.mor,stil:'kivirK',sac:'#46342A',altR:'#5B6670',yuz:'mutlu'}]].forEach(([x,k],i)=>{const y=620,s=1.02;const p=parcalar({x,y,s,kol:'kisa',dirsek:'asagi',...k,sol:{hedef:[x-72,352],el:'acik',aci:180},sag:{hedef:[x+72,352],el:'acik',aci:180}});q+=p.arka+p.govde+p.bas+p.kol;if(i==1)q+=[x-72,x+72].map((hx,j)=>[[-6,6,9,7],[9,-2,6,5],[-12,-10,4,6],[4,14,8,4],[2,-22,3.5,5]].map(([a,b,c,d])=>E(hx+(j?-a:a),350+b,c,d,'#4A2F17',0)).join('')).join('')});return[900,650,q]};
L['HB.2.2.1_T34_y']=()=>{const w=900,h=640;let q=A.duvar(w,h,400,'#59668F','#7A6250',{desen:'nokta',sup:'#C9CDE0'});
 q+=A.pencere(60,60,150,150,{dis:'gece',perde:'#5AA6A6'});
 const ic=R(560,60,220,360,'#DCEBF5',0,0)+ln([1,2,3,4,5,6,7].map(i=>`M560,${60+i*45}H780`).join('')+[1,2,3,4].map(i=>`M${560+i*44},60V420`).join(''),1.4,'#BFD0DA')+G(664,404,.78,P.lavabo(0,0,1,{su:0}))+G(640,250,1,rot(16,ln('M0,-4V-46',7)+ln('M0,-4V-46',4,'#4F8FCB')+R(-3,-58,12,16,'#fff',2,2),2,0)+D('M-13,-26H13L10,0H-10Z','#CDEBF5',2.4,K,'opacity=".9"')+P.damla(14,-56,.7)+P.damla(20,-42,.6));
 q+=o.kapiAcik(580,402,150,330,ic,'#B97F48',1);
 q+=RS(804,440,84,150,'#A9713A',3)+O(846,506,4,'#F5C842',2)+o.lamba(846,442,1.05);
 const b=Q.yatakta({x:390,y:600,s:1.08,...can,kol:'uzun',giysi:SM,cizgi:'#DCEBF5',goz:'acik',yuz:'mutlu',sag:{hedef:[262,352],el:'tut',aci:140,nesneUst:'',dirsek:'asagi'}},{gorunum:'otur',battaniye:'#6BAF5B'});
 const cik=rot(-34,S('M-14,-46C-10,-42 -6,-50 -2,-44C2,-40 6,-48 14,-44V20H-14Z','#6B3A1E',-3,-2,2.4)+ln('M0,-40V20M-14,-22H14M-14,0H14',1.8,'#42210D')+S('M-17,-2L-10,4L-4,-3L3,4L10,-3L17,3V44H-17Z','#D94B45',-4,0,2.4)+ln('M-17,34H17',2,'#8E2B27'),246,346);
 const i1=b.lastIndexOf('<g',b.length);return[w,h,q+b+cik+S(rr(248,348,26,24,10),'#F8D3AE',-3,-2,2.4)+ln('M254,356h14M254,364h14',1.8,'#B97E55')+rot(8,P.ayi(1.25),560,500)]};
L['HB.2.2.1_T37_y']=()=>{const w=900,h=650;let q=R(0,0,w,h,'#BFE5F7',0,0)+A.gunes(690,66,40)+A.bulut(130,80,.9)+A.bulut(330,60,.7)+R(-5,190,w+10,140,'#4FA6D3',0,2.4)+ln('M60,230q14,-8 28,0t28,0M260,214q14,-8 28,0M640,236q14,-8 28,0t28,0M800,210q14,-8 28,0',2.8,'#D7F0FA')+D('M-5,300Q150,286 300,304T600,298T905,304V655H-5Z','#F3DDA5')+ln('M-5,300Q150,286 300,304T600,298T905,304',5,'#fff')+ln('M40,360q14,-6 28,0M210,628q14,-6 28,0M650,630q14,-6 28,0M840,370q14,-6 28,0',2.4,'#D3B771');
 q+=E(450,592,196,48,'#B7995C',0)+E(450,592,196,48,'none',2,'').replace(K,'#9A7F46');
 q+=limb([[450,590],[450,150]],9,'#F0EDE4')+S('M210,262C220,120 340,92 450,92C560,92 680,120 690,262Q650,238 610,262Q570,238 530,262Q490,238 450,262Q410,238 370,262Q330,238 290,262Q250,238 210,262Z','#D8332D',-8,-6)+D('M450,92C400,130 372,200 370,262Q410,238 450,262Q490,238 530,262C528,200 500,130 450,92Z','#F06A5F',2.2)+ln('M450,92C340,120 296,190 290,262M450,92C560,120 604,190 610,262',2.2)+O(450,88,8,'#fff',2.4);
 q+=kisi({x:130,y:592,s:1.12,durus:'bagdas',giysi:SM,kol:'kisa',alt:'sort',altR:'#EE8F3F',stil:'dik',ayakTip:'ciplak',ayakkabi:TEN,kara:1,yuz:'mutlu',don:.2});
 q+=kisi({x:450,y:596,s:1.08,durus:'bagdas',giysi:'#DCEBF5',kol:'uzun',altR:'#F6E6C6',stil:'uzun',sac:KS,hasir:2,yuz:'guler',ayakTip:'ciplak',ayakkabi:TEN});
 const k={x:772,y:592,s:1.12,durus:'bagdas',giysi:pal.y,kol:'kisa',alt:'sort',altR:'#4A5F86',stil:'kisa',sac:'#2E2520',ayakTip:'ciplak',ayakkabi:TEN,yuz:'mutlu',don:-.2};q+=kisi(k);const n=nokta(k).bas;q+=[[-52,-14],[-40,22],[50,-6],[-20,-50],[14,-58],[58,30],[36,-42]].map(([a,b])=>P.damla(n[0]+a,n[1]+b,1)).join('');
 q+=P.kase(290,612,.9,'#F5C842').replace('#E98F4A','#E3C98C')+G(620,610,.9,S('M-44,0L-34,-40H-20V-52H-8V-40H8V-52H20V-40H34L44,0Z','#E0BE78',-4,-2));return[w,h,q]};
L['HB.2.2.1_T41_y']=()=>{const w=900,h=640;let q=A.duvar(w,h,400,'#FFF1BF','#C99560',{desen:'cizgi'});const x=300,y=40,W=300,H=200;
 const ic=G(x,y,1,R(0,0,W,H,'#CDEBFA',0,0)+A.bulut(60,36,.6)+R(-5,130,W+10,80,'#A5D286',0,2)+A.agac(262,150,.6)+kisi({x:92,y:236,s:.4,giysi:pal.k,stil:'kisa',yuz:'guler',golge:false,sag:{hedef:[128,56],el:'acik',aci:180}})+kisi({x:190,y:236,s:.4,giysi:pal.m,stil:'kivir',yuz:'guler',golge:false,sol:{hedef:[156,56],el:'acik',aci:180},sag:{hedef:[214,160],el:'tut'}})+Z.o.top(222,164,15));
 q+=A.pen(x,y,W,H,ic,{perde:'#E98BB0',cam:0});
 q+=RS(20,430,120,150,'#C98F52',3)+ln('M20,500H140')+O(80,466,4.5,'#F5C842',2)+O(80,536,4.5,'#F5C842',2)+G(50,430,1,D('M-15,-48H15L11,0H-11Z','#EAF6FB',2.4)+D('M-13,-34H13L10.5,-1H-10.5Z','#8CCBEE',0)+D('M-15,-48H15L11,0H-11Z','none',2.4))+G(104,430,1,RS(-28,-30,56,30,'#8FC7DE',2)+E(0,-29,15,4,'#59626B',1.6)+S('M-11,-30C-14,-44 -4,-48 2,-56C6,-46 14,-44 11,-30Z','#fff',-2,-2,2));
 const yo={x:440,y:596,s:1.05,...ece,giysi:pal.p,yuz:'yorgun',goz:'yari'};const b=Q.yatakta(yo,{gorunum:'ust',battaniye:'#4F8FCB'});q+=b;
 q+=rot(3,S(rr(226,418,34,78,7),'#fff',-4,-3)+ln('M238,422V492M249,422V492',1.8,'#A9C3D3'));
 const m=parcalar({x:640,y:612,s:.86,yas:'yetiskin',durus:'oturYan',yon:-1,otur:142,giysi:pal.t,altR:'#5B6670',stil:'topuz',sac:KS,yuz:'normal',goz:'asagi',ly:.5,yakin:{hedef:[540,340],el:'tut',aci:170},uzak:{gizle:1}});
 q+=m.arka+m.govde+m.bas+rot(-20,RS(-7,-62,14,66,'#fff',7,-2,-1,2.4)+ln('M0,-50V-8',3.6,'#D94B45')+O(0,0,7,'#D94B45',1.8),540,330)+m.kol;return[w,h,q]};
module.exports=L;if(require.main===module)Z.kos(L);
