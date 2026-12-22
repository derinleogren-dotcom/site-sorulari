const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,bisiklet,A,P,ver}=require('./p.js');const L={};const{go}=P;
L['F.4.1.2.1_O03_y']=()=>{const w=900,h=640;let q=A.park({w,h,duzen:1,yok:['yol','cicek'],zy:270});
 const cx=600,cy=470;q+=`<ellipse cx="${cx}" cy="${cy}" rx="265" ry="112" fill="#EAD9B4" stroke="#B99A62" stroke-width="2.4"/><ellipse cx="${cx}" cy="${cy}" rx="196" ry="76" fill="#A5D286" stroke="${K}" stroke-width="2.4"/><ellipse cx="${cx}" cy="${cy}" rx="232" ry="94" fill="none" stroke="#5b4a2e" stroke-width="5" stroke-dasharray="2 15" stroke-linecap="round"/>`;
 q+=E(cx,cy,176,64,'#8A5F3C');const r=A.rast(9);const cc=[];for(let i=0;i<46;i++){const a=r()*6.28,m=Math.sqrt(r());cc.push([cx+Math.cos(a)*m*158,cy+10+Math.sin(a)*m*50])}cc.sort((a,b)=>a[1]-b[1]).forEach(([x,y],i)=>q+=A.cicek(x,y,1.05,'#F5C842'));q+=[...Array(30)].map((_,i)=>{const a=i/30*6.28;return Math.sin(a)>-.1?ES(cx+186*Math.cos(a),cy+70*Math.sin(a),17,9,'#C9CDD1',-3,-2,2):''}).join('');
 // scooter
 const X=640,Y=604,s=.86;const sc=(b)=>G(X,Y,s,b);const on=[78,-20],ark=[-82,-20],gd=[52,-214];
 q+=go(X,Y,110,9);const tk=(p)=>O(p[0],p[1],19,'#33393e')+O(p[0],p[1],8,'#C9CDD1',2);
 const gv=ln(`M${on}L${gd}`,11)+ln(`M${on}L${gd}`,6,'#C9CDD1')+S('M-82,-34H44L64,-60L74,-54L54,-20H-82Z','#4F8FCB',0,-4)+tk(on)+tk(ark)+ln(`M${gd[0]-4},${gd[1]}l24,-4`,9,'#333');
 const c={x:X,y:Y,s,govde:'yan',yon:1,durus:'ayakta',hip:[-16,-200],eg:10,ayak:[[24,-44],[-54,-44]],golge:false,kask:'#D94B45',stil:'kisa',giysi:'#5FA552',cizgi:'#E1EFD9',altR:'#4A5F86',yuz:'guler',araBacak:'',yakin:{hedef:[X+(gd[0]+4)*s,Y+gd[1]*s-2],el:'tut'},uzak:{hedef:[X+(gd[0]+18)*s,Y+(gd[1]-4)*s],el:'tut'}};
 const p=parcalar(c);q+=p.arka+sc(gv)+p.govde+p.bas+p.kol;
 const e=[272,232];q+=kisi({x:166,y:606,s:1,stil:'at',giysi:'#EE8F3F',alt:'sort',altR:'#4A5F86',yuz:'guler',bakis:[270,170],sag:{hedef:[e[0],e[1]],el:'isaret',aci:180,k:1.04}});
 q+=P.top(275,150,48)+ln('M212,128q-12,22 0,46M200,120q-18,30 0,62M338,128q12,22 0,46M350,120q18,30 0,62',3.4,'#5b6670');return[w,h,q]};
L['F.4.1.2.1_T12_y']=()=>{const w=900,h=640;let q=R(0,0,w,h,'#D9C9B0',0,0)+R(0,0,w,120,'#A5D286',0,0)+R(0,0,w,40,'#CDEBFA',0,0)+A.cali(120,60,.9)+A.cali(420,58,.8,'#7FBF63')+A.cali(760,60,1);
 q+=clip('M0,30H900V132H0Z',ln([...Array(60)].map((_,i)=>`M${i*22-200},30l110,110M${i*22-100},30l-110,110`).join(''),1.8,'#7d868e'))+[20,190,360,530,700,870].map(x=>RS(x-5,16,10,124,'#8A939B',3,-3,0)).join('')+ln('M0,30H900M0,134H900',5,'#6E767E')+ln('M0,146H900',2,'#9b8b72')+ln('M0,300H900M0,470H900',1.6,'#C6B498');
 const el0=(k,o)=>`<ellipse cx="450" cy="440" rx="${330+k}" ry="${142+k*.5}" fill="none" stroke="#fff" stroke-width="${o}"/>`;q+=`<ellipse cx="450" cy="440" rx="330" ry="142" fill="none" stroke="#8d7d63" stroke-width="13"/>`+el0(0,9);
 q+=ln('M494,250Q470,300 492,318',2.4)+S('M494,250C452,232 436,196 440,160C446,112 546,112 550,160C552,196 536,232 494,250Z','#F5C842',-7,-5)+D('M494,248l-8,12h16Z','#E0A32E',2)+ln('M462,150q4,-18 18,-22',4,'#fff');
 q+=kisi({x:440,y:470,s:.72,stil:'kivirK',sac:'#C4572E',giysi:'#9A78BE',alt:'elbise',yuz:'guler',bakis:[660,400],sag:{hedef:[492,316],el:'tut',aci:180}});
 q+=ln('M492,318q6,16 -2,30',2.4);
 const X=690,Y=548;q+=kisi({x:X,y:Y,s:.86,durus:'yuru',yon:-1,stil:'kisa',sac:'#7B4B2C',giysi:'#5FA552',altR:'#6B5A48',yuz:'mutlu',uzak:{hedef:[X-62,Y-168],el:'tut',kat:'arka'},yakin:{hedef:[X-52,Y-160],el:'tut',nesne:ES(-12,-12,30,30,'#4F8FCB',-5,-4)+ln('M-34,-20q22,14 48,-4',2,'#2f5f8f')}});return[w,h,q]};
L['F.4.1.2.1_T26_y']=()=>{const w=900,h=640,zy=420;let q=A.duvar(w,h,zy,'#FCE2CC','#B07F50',{desen:'badana'})+A.pencere(70,60,190,210,{dis:'yaz',perde:'#5AA6A6'})+D('M90,470L300,470L420,560L150,560Z','#E9BE7A',0,K,'opacity=".75"')+D('M70,270L260,270L300,470L90,470Z','#FFF3B0',0,K,'opacity=".35"');
 q+=A.kanepe(140,470,260,'#8CA76B')+A.saksi(330,440,.8,'#C0504A')+A.hali(500,626,560,120,['#C0504A','#F1E3C2','#5F8F6A']);
 // takvim
 q+='<g transform="translate(-30,58)">'+RS(436,84,128,176,'#A65A3A',6)+D('M450,96H550V122Q500,108 450,122Z','#F5C842',2)+ln('M500,70V84',4)+O(500,68,5,'#C9CDD1',2)+[8,6,4,2,0].map(d=>R(450+d*.6,122+d*1.4,100,124,'#fff',1,1.8)).join('')+R(450,120,100,12,'#E8D9BC',0,2);
 // koparılan yaprak
 q+=S('M452,132H548C560,164 584,184 604,176C596,214 560,238 520,236C486,226 462,196 452,132Z','#F7F9FA',-5,-3,2.4,'#D8DEE3')+'</g>';
 q+=RS(570,536,16,74,'#8E5A34',2)+RS(702,536,16,74,'#8E5A34',2)+RS(556,518,170,20,'#B97F48',4);
 q+=kisi({x:644,y:520,s:.8,stil:'kivir',giysi:'#8FC3E8',puan:'#fff',altR:'#8FC3E8',ayakTip:'corap',ayakkabi:'#fff',yuz:'guler',bakis:[480,240],golge:false,yaka:'v',sol:{hedef:[573,230],el:'tut',aci:130},sag:{yer:[14,112]}});
 q+=kisi({x:806,y:620,s:.8,yas:'yasli',stil:'kisa',sac:'#E3E6E8',kas:'#C9CDD1',biyik:1,giysi:'#F4F1EA',yelek:'#9A5B4A',yaka:'gomlek',altR:'#5B6670',yuz:'mutlu',ayakTip:'terlik',ayakkabi:'#6B4A35',bakis:[560,200],kollar:'arkada'});return[w,h,q]};
L['F.4.1.2.1_T28_y']=()=>{const w=900,h=640;let q=A.park({w,h,duzen:2,yok:['yol','cicek'],zy:200,cim:'#B4D98F'});
 const el1=(rx,ry,f,sw=2.4,dy=0)=>E(450,390+dy,rx,ry,f,sw);q+=el1(400,196,'#EAD9B4')+el1(262,110,'#B4D98F');
 q+=el1(232,92,'#B5B0A4',2.6,12)+el1(232,92,'#D9D5C9')+[...Array(28)].map((_,i)=>{const a=i/28*6.283;return ln(`M${450+206*Math.cos(a)},${390+76*Math.sin(a)}L${450+232*Math.cos(a)},${390+92*Math.sin(a)}`,1.8,'#8f8a7d')}).join('')+el1(206,76,'#7CC4E4')+ln('M330,372q14,-8 28,0t28,0M480,360q14,-8 28,0t28,0M400,412q14,-8 28,0t28,0t28,0M540,404q12,-7 24,0t24,0',3,'#E6F6FD');
 q+=A.bank(690,232,.5)+kisi({x:690,y:228,s:.42,durus:'otur',otur:122,stil:'kuyruk',giysi:'#D9728A',alt:'elbise',yuz:'guler',bakis:[400,480]});
 q+=bisiklet({x:380,y:590,s:.8,yon:1,stil:'kisa',sac:'#7B4B2C',kask:'#D94B45',giysi:'#F5C842',altR:'#5B6670',kol:'kisa',bakis:[800,200]},{renk:'#3F7FC8'});return[w,h,q]};
L['F.4.1.2.1_T36_y']=()=>{const tp=(k=1)=>G(0,0,k,S('M0,0C-10,-14 -64,-44 -76,-78C-80,-96 -60,-104 0,-104C60,-104 80,-96 76,-78C64,-44 10,-14 0,0Z','#D94B45',-10,-4)+clip('M0,0C-10,-14 -64,-44 -76,-78C-80,-96 -60,-104 0,-104C60,-104 80,-96 76,-78C64,-44 10,-14 0,0Z',D('M-90,-88Q0,-66 90,-88V-66Q0,-44 -90,-66Z','#F5C842',2)+D('M-60,-44Q0,-26 60,-44V-32Q0,-14 -60,-32Z','#F5C842',2))+E(0,-100,58,9,'#F5C842',2.2)+RS(-7,-138,14,38,'#C98F52',4,-3,0)+D('M-6,-6L0,8L6,-6Z','#8A939B',2));
 const od=(w,h,c,ek='')=>A.duvar(w,h,270,'#E1EFD9','#B98A5C',{desen:'cizgi'})+ek+A.masa(w/2,336,w+120,150,0,'#C99560',{ka:44});
 const f1=(w,h)=>od(w,h)+go(w/2,410,60,11)+G(w/2,404,1.25,tp())+ln('M100,312q-20,-22 0,-46M80,322q-32,-34 0,-72M344,312q20,-22 0,-46M364,322q32,-34 0,-72M190,424q32,14 64,0',4,'#5b6670');
 const f2=(w,h)=>{const c={x:280,y:560,s:1,stil:'kisa',sac:'#7B4B2C',giysi:'#4F8FCB',cizgi:'#DCEBF5',yuz:'normal',ly:.8,don:-.5};const p=parcalar({...c,sol:{hedef:[226,404],el:'normal',aci:20},sag:{hedef:[348,400],el:'normal'}});return A.duvar(w,h,270,'#E1EFD9','#B98A5C',{desen:'cizgi'})+p.arka+p.govde+p.bas+A.masa(w/2,336,w+120,150,0,'#C99560',{ka:44})+p.kol+go(130,448,96,9)+rot(-62,tp(),200,440,1.1)};
 return[900,540,P.sira([f1,f2],900,520)]};
L['F.4.1.2.2_O01_y']=()=>{const f=(g)=>(w,h)=>{const n=g?{gok:'#1F2B4D',den:'#22406B',kum:'#4A4A5C',cz:'#3D557F'}:{gok:'#9BDCF7',den:'#4FA9D8',kum:'#F1DCA6',cz:'#fff'};const kt=g?'#141a2b':K;let q=R(0,0,w,h,n.gok,0,0);
  if(g){const r=A.rast(12);for(let i=0;i<46;i++){const x=r()*w,y=r()*225,k=1.6+r()*2.6;q+=k>3.2?D(`M${x},${y-k*1.9}L${x+k*.5},${y-k*.5}L${x+k*1.9},${y}L${x+k*.5},${y+k*.5}L${x},${y+k*1.9}L${x-k*.5},${y+k*.5}L${x-k*1.9},${y}L${x-k*.5},${y-k*.5}Z`,'#FFF6CF',0):O(x,y,k,'#fff',0)}}else q+=A.gunes(330,78,34)+A.bulut(110,90,.7);
  q+=D(`M-5,250C40,206 90,214 130,236C170,226 210,240 240,250Z`,g?'#1B2A3E':'#8DB98A',2,kt)+R(-5,250,w+10,110,n.den,0,2)+ln('M40,284q14,-8 28,0t28,0M200,274q14,-8 28,0t28,0M320,300q14,-8 28,0t28,0M120,318q14,-8 28,0t28,0',2.6,n.cz)+D(`M-5,344C80,326 160,356 240,340S380,330 ${w+5},346V${h+5}H-5Z`,n.kum,2.4,kt)+(g?'':ln(`M-5,350C80,332 160,362 240,346S380,336 ${w+5},352`,5,'#fff'));
  if(!g)q+=[[70,390,'#D94B45','kisa'],[112,394,'#5FA552','uzun'],[150,390,'#EE8F3F','kuyruk']].map(([x,y,c,s])=>kisi({x,y,s:.2,durus:'bagdas',yas:s=='kuyruk'?'cocuk':'yetiskin',giysi:c,stil:s,golge:false})).join('');
  const b=g?['#2E4468','#3A4F74']:['#4F8FCB','#fff'];q+=(g?'':go(120,462,86,8))+D('M30,414C50,424 190,424 214,404C208,446 190,462 172,462H64C46,456 34,440 30,414Z',b[0],2.6,kt)+D('M30,414C50,424 190,424 214,404L212,414C190,436 50,436 32,424Z',b[1],2.2,kt)+ln('M66,430L36,470',5,kt);
  // şemsiye
  if(g)q+=ln('M330,540V340',7,kt)+ln('M330,540V340',3.4,'#5A6078')+D('M330,322C346,360 350,440 344,500H316C310,440 314,360 330,322Z','#4B4460',2.6,kt)+D('M330,322C334,380 336,440 334,500H326C324,440 326,380 330,322Z','#6A6484',1.6,kt)+ln('M314,474H346',4,'#6A6484');
  else q+=go(340,560,76,10)+ln('M330,556V350',9)+ln('M330,556V350',5,'#C98F52')+(()=>{const d='M230,392C236,318 290,294 330,294C370,294 424,318 430,392Q414,380 397,392Q380,380 363,392Q347,380 330,392Q313,380 297,392Q280,380 263,392Q246,380 230,392Z';return D(d,'#fff',0)+clip(d,D('M330,294C290,300 268,340 263,400H230V290ZM330,294C316,320 300,350 297,400L363,400C360,350 344,320 330,294ZM330,294C370,300 392,340 397,400H430V290Z','#D94B45',2))+D(d,'none',2.8)})();
  return q};return[900,600,P.sira([f(0),f(1)],900,580)]};
L['F.4.1.2.2_O13_y']=()=>{const w=900,h=640;let q=R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(330,70,.9)+A.tepe(w,205,h,'#A5CC82',26)+A.agac(100,246,1.3)+A.ev(800,230,170,100,{duv:'#F8E3B4'})+D('M-5,228H905V645H-5Z','#B4D98F',2.4)+A.cit(-10,910,252,52)+A.cim(w,250,h,24)+A.gunes(610,66,32);
 const c=[470,392],t=[[352,560],[440,592],[534,594],[626,566]];
 q+=D(`M${c[0]-7},${c[1]+2}L${t[0][0]-6},${t[0][1]-6}L${t[0][0]+7},${t[0][1]}L${c[0]+8},${c[1]+4}Z`,'#5F8A4A',0);
 q+=RS(c[0]-7,c[1]-190,14,194,'#A9713F',3,-4,0)+D(`M${c[0]-20},${c[1]+4}q20,-14 40,0q-18,10 -40,0Z`,'#8A5F3C',2);
 q+=t.map(([x,y],i)=>go(x,y+9,20,4)+P.tas(x-17,y-12,34,22,'#FAFAF7',i+4)).join('');
 q+=kisi({x:214,y:600,s:.92,durus:'diz',yon:1,eg:22,stil:'orgu',sac:'#7B4B2C',giysi:'#F2A0B4',altR:'#4A5F86',yuz:'mutlu',bakis:[352,560],yakin:{hedef:[338,540],el:'tut'},uzak:{yer:[30,96]}});
 q+=kisi({x:760,y:606,s:.96,stil:'kivir',giysi:'#4F8FCB',kol:'kisa',altR:'#8E7350',yuz:'normal',ly:.6,don:-.25,dirsek:'asagi',sag:{yer:[10,112]},sol:{hedef:[752,398],el:'tut',aci:-90}})
 +G(722,408,1,rot(28,RS(-7,-20,14,40,'#5A3A22',3,0,0,2)+O(0,0,12,'#fff',2.6)+ln('M0,0V-7M0,0L5,3',2)));return[w,h,q]};
module.exports=L;
