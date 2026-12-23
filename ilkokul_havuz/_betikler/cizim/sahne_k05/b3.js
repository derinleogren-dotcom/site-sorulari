const{C,Q,A,K,TEN,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,iz,kop,h2,d22,go,n3,pan,kulak,kitap,kitapArka,kagit,dusBalon,gok,cimen}=require('./o.js');const L={};
const araba=(x,y,k)=>G(x,y,k,S('M-24,4V-6Q-22,-10 -14,-10L-8,-20H8L16,-10Q24,-9 24,4Z','#D2362F',-2,-2,2.2)+D('M-5,-17H1V-10H-9ZM4,-17H7L12,-10H4Z','#BFE5F7',1.5)+O(-13,5,6,'#333',1.8)+O(13,5,6,'#333',1.8));
const saman=(x,y,k)=>G(x,y,k,S(rr(-40,-44,80,44,6),'#E8BC4E',-5,-4)+ln('M-34,-34h22M-20,-24h30M8,-34h24M-30,-12h24M4,-12h28',2,'#B5862A')+ln('M-16,-44V0M16,-44V0',3,'#A9713A'));
L['T.D.3.5_O01_y']=()=>pan([0,1].map(i=>(w,h)=>{let q=gok(w,h)+A.gunes(34,38,20)+A.bulut(150,50,.6)+cimen(w,220,h,'#D9C58E',3+i,16);
 // ambar
 q+=RS(262,100,160,140,'#C0483C',0,-14,0)+S('M246,104L282,48H402L438,104Z','#7E5A48')+ln('M292,104V240M322,104V240M352,104V240M384,104V240',1.8,'#8E2F28')+R(296,146,96,94,'#5A3524',0,2.4)+saman(324,240,.62)+saman(368,240,.62)+saman(346,212,.62)+R(324,62,36,30,'#5A3524',2,2.2)+saman(342,92,.34);
 q+=A.cit(-6,262,246,44,'#C98F52')+A.cit(420,442,246,44,'#C98F52');
 const f={x:128,y:396,s:.62,meslek:'ciftci',biyik:1,yuz:'konus',sag:{isaret:[300,170],uzat:.95}};
 if(i==0)q+=kisi({...f,don:.55,ly:.2})+kisi({x:292,y:408,s:.58,govde:'yan',yon:-1,stil:'at',sac:'#241F1D',giysi:'#F29BB2',kol:'kisa',altR:'#4F78A8',yuz:'mutlu',bakis:[128,90]});
 else{const g={x:268,y:404,s:.72,durus:'topuk',yon:1,stil:'at',sac:'#241F1D',giysi:'#F29BB2',kol:'kisa',altR:'#4F78A8',yuz:'mutlu',goz:'kapa',eg:8,don:.6,ly:.5};const p=parcalar({...g,yakin:{hedef:[344,336],el:'acik',aci:-50},uzak:{hedef:[352,318],el:'acik',aci:-50}});
  q+=kisi({...f,don:.35,ly:.2})+p.arka+p.govde+p.bas+go(340,404,60,6)+G(332,354,.78,iz(h2.kuzu()))+p.kol}
 return q}),['1. resim: konuşmanın başı','2. resim: konuşmanın sonu'],420);
const kusEv=(x,y,k,cati)=>G(x,y,k,RS(-16,-8,32,8,'#8E5A34',1)+S('M-62,-10V-150L0,-206L62,-150V-10Z','#E3B071',-10,0)+ln('M-20,-184V-10M20,-184V-10',1.8,'#B98650')+O(0,-104,25,'#4A2E1C')+O(0,-104,25,'none',5,'')+RS(-6,-66,12,12,'#8E5A34',3)+RS(-74,-14,148,14,'#B97F48',2)+(cati?S('M-90,-134L0,-218L90,-134L78,-120L0,-192L-78,-120Z','#D2362F',-2,-4)+S('M0,-218L90,-134L78,-120L0,-192Z','#B52A25',0,-3)+ln('M-66,-138l10,10M-44,-158l10,10M-22,-178l10,10M66,-138l-10,10M44,-158l-10,10M22,-178l-10,10',2.2,'#7E1A17'):''));
const kusEvAcik=(x,y,k)=>G(x,y,k,S('M-62,-10V-150H62V-10Z','#E3B071',-10,0)+D('M-62,-150L-44,-172H76L62,-150Z','#5A3524')+D('M62,-150L76,-172V-28L62,-10Z','#B98650')+ln('M-20,-150V-10M20,-150V-10',1.8,'#B98650')+O(0,-100,25,'#4A2E1C')+O(0,-100,25,'none',5,'')+RS(-6,-62,12,12,'#8E5A34',3)+RS(-74,-14,154,14,'#B97F48',2));
L['T.D.3.5_O08_y']=()=>{let q=A.duvar(900,560,400,'#F0E2CB','#B98A5C',{desen:'lambri',ah:400})+A.pencere(70,60,170,150,{});
 q+=RS(330,60,240,150,'#C98F52',3)+G(370,130,1,RS(-5,-10,10,66,'#C98F52',3)+S('M-26,-28H20L30,-18H20V-8H-26Z','#8D98A3'))+G(450,130,1,S('M-14,-36H14L8,40H-8Z','#C9CDD1')+ln('M14,-36l-6,76',2)+RS(-16,-58,32,24,'#D94B45',6))+G(528,130,1,ln('M-14,50L6,-20M14,50L-6,-20',9)+ln('M-14,50L6,-20M14,50L-6,-20',5,'#4F8FCB')+S('M-8,-20L-12,-50L0,-40L12,-50L8,-20Z','#8D98A3'));
 const b=parcalar({x:756,y:590,s:1.12,stil:'dik',giysi:'#F5C842',onluk:'#4FA254',yuz:'dusun',goz:'acik',don:-.25,ly:.6,golge:false,sag:{yer:[10,-40],el:'normal',aci:165,dirsek:'asagi'},sol:{hedef:[700,400],el:'normal'}});
 q+=b.arka+b.govde+b.bas+b.kol+A.masa(450,392,980,96,90,'#D9A265',{i:60});
 q+=go(236,462,96,8)+kusEv(230,462,1.12,1)+go(690,466,96,8)+kusEvAcik(684,466,1.12);
 return[900,626,q+R(0,564,900,64,'#fff',0,0)+ln('M0,564H900')+T(230,608,'Ustanın kuş evi',30)+T(680,608,'Kerem’in kuş evi',30)]};
L['T.D.3.5_O14_y']=()=>{let q=gok(900,620)+A.bulut(200,70,1)+A.bulut(700,60,.8)+D('M-5,240C80,150 180,130 300,220C380,150 520,120 640,226C720,170 830,160 905,220V300H-5Z','#A9C7A0',2.2)+D('M-5,262Q200,236 460,258T905,250V320H-5Z','#7FB56A',2.2);for(let i=0;i<9;i++)q+=A.cam(60+i*100,272,.5+(i%3)*.08,'#4C8F5C');
 q+=R(-5,276,910,350,'#7FC0E2',0,2.4)+ln('M60,320q14,-8 28,0t28,0M250,304q14,-8 28,0t28,0M640,316q14,-8 28,0t28,0M790,360q14,-8 28,0t28,0M420,336q14,-8 28,0t28,0M80,580q14,-8 28,0t28,0M700,596q14,-8 28,0t28,0M380,600q14,-8 28,0t28,0',3,'#fff');
 const saz=(x,y,k)=>G(x,y,k,[-30,-14,0,16,32].map((a,i)=>ln(`M${a*.4},0Q${a*.6},-60 ${a},${-110-(i%3)*22}`,4,'#4C8F3F')+(i%2==0?rot(a*.2,RS(-6,-26,12,34,'#8E5A34',6,-2,-2,2.2),a,-112-(i%3)*22):'')).join('')+D('M-8,0Q-34,-40 -50,-74Q-20,-50 0,0ZM8,0Q34,-46 54,-66Q30,-34 10,0Z','#6DB35A',2));
 q+=saz(40,440,1.1)+saz(860,430,1.1)+saz(800,410,.8);
 // iskele
 q+=[190,440,690].map(x=>RS(x-12,440,24,190,'#8E5A34',2)).join('')+D('M150,396H750L800,452H100Z','#C98F52')+ln([1,2,3,4,5,6,7,8].map(i=>`M${150+i*66.6},396L${100+i*77.7},452`).join(''),2,'#8A5F35');
 q+=ln('M560,412L782,430',6)+ln('M560,412L782,430',3,'#E3B071')+O(590,418,8,'#8D98A3',2)+ln('M782,430q26,20 14,60',1.6);
 const otr=(o,h)=>kisi({...o,y:440+h*o.s,durus:'otur',otur:h,golge:false});
 q+=otr({x:300,s:.84,yas:'yasli',stil:'kisa',sac:'#EDEDEA',kas:'#bbb',biyik:1,kasketK:'#8D949B',giysi:'#EFE6D2',yelek:'#7B5B3A',altR:'#4B5468',ayakkabi:'#5A3A22',yuz:'guler',don:.7,sol:{yer:[-66,44],el:'acik',aci:-150,dirsek:null},sag:{yer:[66,44],el:'acik',aci:150}},126)
  +otr({x:510,s:.86,stil:'kut',sac:'#241F1D',giysi:'#3DB8B0',alt:'elbise',yuz:'saskin',bakis:[300,220]},96)+RS(98,450,704,18,'#A9713A',2);
 return[900,620,q]};
L['T.D.3.5_T04_y']=()=>pan([0,1,2].map(i=>(w,h)=>{let q=A.duvar(w,h,270,'#FFF1BF','#C99560',{desen:'badana'})+A.raf(10,286,150,230,4,{t:4})+A.raf(170,286,110,150,3,{t:7})+A.hali(w/2,404,270,90,['#4F8FCB','#F1E3C2','#D94B45']);
 const m={x:72,y:372,s:.56,yas:'yetiskin',durus:'otur',otur:118,stil:'uzun',sac:'#8A5230',giysi:'#4FA254',alt:'elbise',yuz:'konus',don:.6,ly:.3,dirsek:'asagi'};const p=parcalar({...m,sol:{hedef:[52,254],el:'kavra',aci:-60},sag:{hedef:[96,254],el:'kavra',aci:60}});
 q+=RS(44,306,56,10,'#B97F48',3)+ln('M52,316L46,372M92,316L98,372',6,'#8A5A34')+p.arka+p.govde+p.bas+G(74,248,.62,kitapArka(1,'#D94B45'))+p.kol;
 const bx=[204,204,166][i],by=398,st={x:bx,y:by-12,s:.58,durus:'bagdas',stil:'kivir',giysi:'#EE8F3F',altR:'#4A5F86',golge:false};
 q+=S(rr(bx-52,by-22,104,22,11),'#8E7BB8');
 if(i==0)q+=kisi({...st,yuz:'mutlu',bakis:[70,150]});
 if(i==1)q+=kisi({...st,yuz:'mutlu',goz:'asagi',ly:1,don:.1,dirsek:'asagi',onunde:araba(204,334,1),sol:{hedef:[188,338],el:'kavra',aci:-60},sag:{hedef:[222,338],el:'kavra',aci:60}});
 if(i==2){q+=S(rr(202,by-24,84,22,11),'#5AA6A6')+kisi({...st,x:244,s:.54,stil:'at',sac:'#C98A3E',giysi:'#F29BB2',altR:'#6A7FA8',yuz:'guler',don:-.3});const k={...st,x:162,yuz:'konus',don:1,eg:7,egBas:5};const n=nokta(k).agiz;q+=kisi({...k,sag:{hedef:[n[0]+18,n[1]+4],el:'acik',aci:170,dirsek:'asagi'}})}
 return q}),['1. gün','2. gün','3. gün'],420);
const kurt=(k)=>G(0,0,k,S('M-34,-14L-40,-62L-16,-40Q0,-44 16,-40L40,-62L34,-14C34,8 16,20 0,34C-16,20 -34,8 -34,-14Z','#8D98A3',-4,-4)+D('M-20,2Q0,-10 20,2Q10,18 0,30Q-10,18 -20,2Z','#fff',0)+D('M-34,-50L-31,-30L-24,-38ZM34,-50L31,-30L24,-38Z','#EDB7B3',0)+O(-13,-12,4.4,'#222',0)+O(13,-12,4.4,'#222',0)+ln('M-20,-23l12,4M20,-23l-12,4',3)+D('M-6,22H6L0,31Z','#222',1.5)+ln('M-14,14q7,6 12,2M14,14q-7,6 -12,2',2.2));
const kuklaG=(c,bas,k=1)=>G(0,0,k,S('M-34,70C-40,30 -26,4 -16,-6H16C26,4 40,30 34,70Z',c)+limb([[-20,10],[-46,-8]],14,c)+limb([[20,10],[46,-8]],14,c)+bas);
L['T.D.3.5_T19_y']=()=>{let q=A.duvar(900,620,390,'#E1EFD9','#C99560',{desen:'nokta'})+A.pano(300,250,150,100,4);
 // kukla sahnesi
 q+=go(728,592,180,12)+RS(568,120,320,470,'#EE8F3F',4)+S('M552,126Q728,20 904,126Z','#D94B45')+O(728,92,16,'#F5C842')+R(600,150,256,170,'#8FC7DE',0,2.6)+D('M600,300Q660,250 728,284T856,272V320H600Z','#8CC56C',2);
 q+='<clipPath id="ks"><rect x="600" y="150" width="256" height="170"/></clipPath><g clip-path="url(#ks)">'+G(690,274,1,iz(kuklaG('#4F6FA8',G(0,-30,1,kurt(.9)))))+G(776,278,1,iz(kuklaG('#D9728A',G(0,-26,.62,kop.tavsanYuz('#F1E9DC')))))+'</g>';
 q+=S('M600,150H650C648,210 632,260 606,320H600Z','#B5282E',-3,0)+S('M856,150H806C808,210 824,260 850,320H856Z','#B5282E',-3,0)+S('M596,146H860V168'+[0,1,2,3,4,5].map(i=>`Q${860-22-i*44},188 ${860-(i+1)*44},168`).join('')+'Z','#C8323A',0,-3)+RS(584,318,288,20,'#B97F48',3)+[620,684,748,812].map((x,i)=>D(`M${x+12},380l8,18l20,2l-15,13l5,20l-18,-11l-18,11l5,-20l-15,-13l20,-2Z`,i%2?'#F5C842':'#fff',2.2)).join('')+ln('M568,470H888M568,550H888',2.2,'#A85A1E');
 // bank
 q+=go(270,596,250,10)+RS(30,494,480,18,'#B97F48',4)+[70,290,460].map(x=>RS(x,512,14,82,'#8E5A34',2)).join('');
 const s=.84,c=(x,o)=>kisi({x,y:596,s,durus:'oturYan',yon:1,otur:106,...o});
 q+=c(284,{stil:'kisa',giysi:'#F5C842',altR:'#4F78A8',yuz:'guler',bakis:[720,260]})+c(416,{stil:'kut',sac:'#5B3A28',giysi:'#4F8FCB',altR:'#5B6670',yuz:'guler',bakis:[720,260]});
 const e={x:112,y:596,s,durus:'oturYan',yon:1,otur:106,stil:'orgu',sac:'#7B4B2C',giysi:'#8E6FB5',alt:'elbise',yuz:'mutlu',don:-.6,ly:-1,egBas:-8};
 q+=kisi(e)+dusBalon(196,110,1.12,G(0,-8,1,S('M-20,2L0,52L20,2Z','#D9A265',-2,-2)+ln('M-12,8l16,26M12,8l-16,26M-4,4l12,20M4,4l-12,20',1.6,'#A9713A')+ES(-13,-6,17,16,'#F29BB2')+ES(13,-6,17,16,'#FBF3DF')+ES(0,-26,18,17,'#A9713A')+O(2,-46,5,'#D2362F',2)));
 return[900,620,q]};
const vazo=(x,y,k,c,d)=>G(x,y,k,(d?limb([[-26,-70],[-46,-62],[-36,-34]],7,c)+limb([[26,-70],[46,-62],[36,-34]],7,c):'')+S('M-18,0C-46,-24 -42,-58 -16,-74V-92H16V-74C42,-58 46,-24 18,0Z',c)+RS(-22,-100,44,10,c,3)+(d?ln('M-34,-46l8,-8l8,8l8,-8l8,8l8,-8l8,8l8,-8l8,8M-34,-26H34',2.4,'#5A2E1C'):ln('M-37,-50Q0,-40 37,-50M-37,-36Q0,-26 37,-36',2.4,'#234')+[-18,0,18].map(a=>O(a,-18,4,'#fff',1.6)).join('')));
L['T.D.3.5_T24_y']=()=>{let q=A.duvar(900,620,390,'#DCE6EC','#CFC2AE',{zemin:'karo',sup:'#8D98A3'})+[[40,'#E3C28A'],[250,'#A9C7A0']].map(([x,c],i)=>A.resim(x,70,150,120,R(-80,-70,160,140,c,0,0)+(i?D('M-70,60L-20,-30L10,16L30,-10L70,60Z','#6E8FAE',2):S('M-50,40V-10H-20V-34L0,-50L20,-34V-10H50V40Z','#D9B98A')),'#7B5B3A')).join('')+RS(480,-5,46,395,'#fff',0,-10,0)+RS(470,372,66,24,'#fff',2);
 q+=go(770,594,130,12)+RS(660,430,220,160,'#7B5B3A',3)+R(676,446,188,128,koy('#7B5B3A',.88),2,2)+R(668,210,204,222,'#EAF6FB',2,2.8)+vazo(722,428,1.25,'#C9683E',1)+vazo(818,428,1.2,'#5F8FB5')+ln('M690,300l50,-60M690,336l80,-96',3.4,'#fff')+RS(656,200,228,14,'#7B5B3A',2);
 q+=kisi({x:596,y:592,s:.86,govde:'yan',yon:1,bas:'yan',yas:'yetiskin',stil:'kisa',giysi:'#26365A',yaka:'gomlek',kemer:'#1f2430',altR:'#26365A',yuz:'konus',yakin:{hedef:[664,318],el:'isaret'}});
 const c=(x,y,o,el_)=>{const k={x,y,s:.8,govde:'yan',yon:1,yuz:'zor',goz:'acik',eg:12,don:.7,...o};const n=nokta(k).bas;return kisi(el_?{...k,yakin:{hedef:[n[0]-38,n[1]+16],el:'acik',aci:-170}}:k)};
 q+=c(130,540,{stil:'kisaK',sac:'#C98A3E',giysi:'#F29BB2',altR:'#6A7FA8'})+c(346,540,{stil:'dik',giysi:'#55A65A',altR:'#5B6670',yuz:'saskin'})+c(66,600,{stil:'kivir',giysi:'#F5C842',altR:'#4F78A8'},1)+c(262,602,{stil:'at',sac:'#5B3A28',giysi:'#D94B45',altR:'#4B5468'},1);
 return[900,620,q]};
L['T.D.3.5_T32_y']=()=>{let q=R(0,0,900,620,'#2B2230',0,0)+[[80,.42],[170,.56],[272,.74]].map(([y,k],j)=>[...Array(11)].map((_,i)=>{const x=450+(i-5)*150*k+(j%2?75*k:0);return S(`M${x-62*k},${y+150*k}V${y+20*k}Q${x-62*k},${y} ${x-42*k},${y}H${x+42*k}Q${x+62*k},${y} ${x+62*k},${y+20*k}V${y+150*k}Z`,['#4A2A36','#57303D','#663643'][j],-4,-3,2,'#3a2029')}).join('')+R(0,y+130*k,900,30,'#2B2230',0,0)).join('')+R(0,470,900,160,'#5A3A42',0,2.2);
 const kt=(x)=>go(x,600,130,10)+S(`M${x-92},560V270Q${x-92},236 ${x-58},236H${x+58}Q${x+92},236 ${x+92},270V560Z`,'#C8323A',-10,-6)+RS(x-82,470,164,46,'#DB4B50',10)+RS(x-90,510,180,66,'#8E1F2A',5)+[-1,1].map(a=>RS(x+a*104-13,410,26,150,'#8E5A34',8)).join('');
 q+=[170,450,730].map(kt).join('');
 const s=1.02,b=(x,o)=>({x,y:598,s,durus:'otur',otur:106,golge:false,kol:'kisa',...o});
 q+=kisi(b(170,{stil:'dik',giysi:'#F5C842',altR:'#4F78A8',yuz:'guler',dirsek:'asagi',sol:{hedef:[158,372],el:'acik',aci:-160},sag:{hedef:[180,374],el:'acik',aci:160}}))+ln('M120,342l-14,-10M116,366h-16M222,342l14,-10M226,366h16',3.4,'#fff');
 {const k=b(450,{stil:'kisa',giysi:'#9AA3AB',kol:'uzun',altR:'#5B6670',yuz:'bagir',goz:'yari',kas:TEN,egBas:12,don:.05,sol:{}});const n=nokta(k).bas;q+=kisi({...k,sag:{hedef:[n[0]+40,n[1]+44],el:'tut',aci:170,dirsek:'asagi'}})}
 {const k=b(730,{stil:'kivir',giysi:'#55A65A',altR:'#6B5A48',yuz:'kiskanc',goz:'sik'});const n=nokta(k).bas;q+=kisi({...k,sol:{hedef:[n[0]-54,n[1]+14],el:'normal',aci:172},sag:{hedef:[n[0]+54,n[1]+14],el:'normal',aci:-172}})}
 return[900,620,q]};
const kase=(x,y,k,ic='#fff')=>G(x,y,k,S('M-70,-60H70C70,-20 40,0 0,0C-40,0 -70,-20 -70,-60Z','#CFE6EE')+D('M-64,-48Q0,-38 64,-48C58,-16 36,-6 0,-6C-36,-6 -58,-16 -64,-48Z',ic,1.8)+E(0,-60,70,13,'#E6F3F7')+E(0,-57,60,9,ic,1.8)+ln('M-52,-34q4,14 14,20',3,'#fff'));
L['T.D.3.5_T39_y']=()=>pan([0,1,2].map(i=>(w,h)=>{let q=A.duvar(w,h,330,'#FCE2CC','#C99560',{desen:'karo',ah:210})+A.dolap(12,120,w-24,96,'#EFD9A7')+ln(`M${w/3+4},24V120M${2*w/3-4},24V120`,2);
 const n={x:142,y:560,s:.84,yas:'yasli',stil:'kisa',sac:'#D5D9DC',kas:'#bbb',ortu:'#FDFDFD',giysi:'#B7799A',onluk:'#4F78A8',yuz:'mutlu',don:0,ly:.8,golge:false,dirsek:'asagi'};
 const tz=(d)=>R(-5,330,w+10,100,'#C98F52',0,0)+D(`M-5,318H${w+5}V338H-5Z`,'#8D949B')+R(-5,338,w+10,100,'#EFD9A7',0,2.2)+ln(`M${w/2},340V440`,2.2)+O(w/2-14,380,4.5,'#8a5a34',1.8)+O(w/2+14,380,4.5,'#8a5a34',1.8);
 if(i==0){const p=parcalar({...n,sol:{hedef:[86,290],el:'kavra',aci:-40},sag:{hedef:[152,196],el:'tut',aci:60}});q+=p.arka+p.govde+p.bas+tz()+rot(6,ln('M0,-9V22',10)+ln('M0,-9V22',5.6,'#8D98A3')+ln('M0,20C-26,40 -24,76 0,84C24,76 26,40 0,20M0,20V84M0,20C-13,42 -12,72 0,84C12,72 13,42 0,20',5.6)+ln('M0,20C-26,40 -24,76 0,84C24,76 26,40 0,20M0,20V84M0,20C-13,42 -12,72 0,84C12,72 13,42 0,20',2.6,'#fff'),150,196)+kase(146,320,.96)+ln('M72,232q-10,10 -4,22M214,232q10,10 4,22M100,212q10,-8 24,-8',3)+p.kol}
 if(i==1){const p=parcalar({...n,sol:{hedef:[94,206],el:'tut',aci:-40},sag:{hedef:[182,240],el:'tut',aci:50}});q+=p.arka+p.govde+p.bas+tz()+go(136,322,70,5)+R(96,308,86,12,'#fff',4,2.2)+[104,118,132,146,160,172].map((x,j)=>rot(j*40,R(-8,-2,16,4,'#EE8F3F',1,1.3),x,307)).join('')+G(120,316,1,ln('M-24,-116Q0,-136 24,-116',8)+ln('M-24,-116Q0,-136 24,-116',4,'#D94B45')+S('M-26,-114H26L36,0H-36Z','#C9CDD1',-6,0)+[0,1,2,3,4,5].map(r=>[-1,0,1].map(a=>E(a*13+(r%2?6:0)-2,-98+r*17,3.6,5,'#6E767E',1.3)).join('')).join(''))+rot(-62,S('M0,46C-14,20 -20,-14 -14,-30Q0,-40 14,-30C20,-14 14,20 0,46Z','#EE8F3F')+ln('M-14,-14h12M4,0h9M-9,12h9',2,'#B9601C')+D('M-4,-34C-22,-50 -18,-60 -14,-64L-6,-48L0,-70L6,-48L16,-62C20,-52 12,-42 4,-34Z','#5FA552',2),186,244)+p.kol}
 if(i==2){const p=parcalar({...n,sol:{hedef:[70,300],el:'normal',aci:-30},sag:{hedef:[176,196],el:'tut',aci:30}});const y=(x,yy,a,k=1)=>rot(a,D('M0,-10C9,-6 9,6 0,11C-9,6 -9,-6 0,-10Z','#4FA254',1.8)+ln('M0,-8V9',1.3,'#2F6B34'),x,yy,k);q+=p.arka+p.govde+p.bas+tz()+kase(146,320,1.1)+p.kol+[[160,222,20],[180,228,80],[150,238,-30],[168,244,50],[128,254,10],[112,257,70],[138,259,120],[160,256,-20],[180,258,40]].map(a=>y(...a)).join('')}
 return q}),n3,430);
const kask=(x,y,k)=>G(x,y,k,S('M-52,-20C-58,-92 58,-92 52,-20Q0,-36 -52,-20Z','#D6403A')+S('M-7,-82Q0,-90 7,-82L6,-34H-6Z','#F25A50',-2,-2)+S('M-66,-14Q-50,-34 0,-32Q50,-34 66,-14Q0,-24 -66,-14Z','#B0322C')+S('M-13,-58H13V-42Q10,-32 0,-28Q-10,-32 -13,-42Z','#F5C842',-2,-2));
L['T.D.3.5_T41_y']=()=>{let q=R(0,0,900,400,'#EDE3D3',0,0)+ln([...Array(9)].map((_,i)=>`M0,${i*44}H900`).join('')+[...Array(9)].map((_,i)=>[...Array(12)].map((_,j)=>`M${j*80+(i%2)*40},${i*44}v44`).join('')).join(''),1.5,'#D5C6AE')+R(-5,390,910,240,'#C9CDD1',0,2.4)+ln('M0,430H900M0,500H900M0,580H900',1.6,'#A9B1B8');
 q+=R(20,40,120,350,'#8D98A3',2,2.4)+ln([1,2,3,4,5,6].map(i=>`M20,${40+i*50}H140`).join(''),2.4,'#6E767E');
 q+=iz(d22.itfaiye(560,440,1.62));
 q+=kisi({x:150,y:590,s:.9,meslek:'itfaiyeci',itfaiye:null,stil:'at',sac:'#8A5230',yuz:'konus',don:.6,ly:.3,sol:{hedef:[92,350],el:'kavra',aci:20,nesneUst:''},sag:{yer:[70,20],el:'acik',aci:-110}}).replace('','')+kask(88,392,.86);
 const c=(x,o)=>kisi({x,y:600,s:.84,yuz:'mutlu',bakis:[150,120],...o});
 q+=c(384,{stil:'kut',sac:'#7B4B2C',giysi:'#F5C842',alt:'etek',altR:'#6A5A7E'})+c(510,{stil:'kivir',giysi:'#4F8FCB',altR:'#5B6670'})+c(636,{stil:'orgu',sac:'#C98A3E',giysi:'#55A65A',altR:'#4A5F86'});
 const oy=G(786,406,1,RS(-34,-19,68,38,'#8E7BB8',10)+R(-15,-13,30,24,'#BFE5F7',2,2)+ln('M-25,-6v12M-31,0h12',3.4)+O(24,-4,3.4,'#D94B45',1.4)+O(26,6,3.4,'#F5C842',1.4));
 q+=kisi({x:786,y:600,s:.88,stil:'kisa',sac:'#241F1D',giysi:'#fff',kol:'kisa',altR:'#4F78A8',canta:'#D9728A',yuz:'mutlu',goz:'asagi',don:0,ly:1,dirsek:'asagi',onunde:oy,sol:{hedef:[752,410],el:'kavra',aci:-60},sag:{hedef:[820,410],el:'kavra',aci:60}});
 return[900,620,q]};
L['T.D.3.5_T48_y']=()=>{let q=A.duvar(900,620,400,'#DCEBF5','#C99560',{desen:'cizgi'})+A.pencere(330,50,170,160,{})+S('M0,410V330H250V440H0Z','#B97F48')+D('M-10,350Q20,320 80,326Q100,350 80,372H-10Z','#fff')+S('M60,340H250Q262,350 258,470H-10V400Z','#6BAF5B',-4,-4)+RS(240,300,18,180,'#B97F48',4);
 q+=go(560,596,280,12)+A.masa(560,392,560,96,106,'#D9A265');
 // çanta (açık, boş)
 q+=go(392,452,72,8)+ln('M372,300Q392,274 412,300',9)+ln('M372,300Q392,274 412,300',4.6,'#2F5E96')+S('M326,318Q326,300 392,300Q458,300 458,318V440Q458,452 446,452H338Q326,452 326,440Z','#4F8FCB',-8,-4)+ES(392,318,62,17,'#1F3F66',0,-4)+E(392,322,50,10,'#17304F',0)+S('M326,318Q328,350 392,352Q456,350 458,318L462,352Q440,372 392,372Q344,372 322,352Z','#3F7FBB',-3,-3)+S(rr(346,388,92,50,10),'#6BA6DB',-4,-4)+ln('M346,404H438',2.2)+R(386,400,12,10,'#F5C842',2,1.8);
 q+=go(566,450,74,7)+S('M508,436C500,370 540,350 568,350C600,350 634,372 628,436Q568,452 508,436Z','#D2362F')+S('M504,434Q470,440 458,454Q500,474 566,450Q600,440 628,436Q568,420 504,434Z','#B52A25',-2,-3)+ln('M568,350C552,376 548,410 552,440M568,350C590,376 598,404 596,438',2.2,'#7E1A17')+O(568,350,6,'#B52A25',2);
 q+=go(730,452,34,6)+S('M700,330Q700,312 716,304V292H744V304Q760,312 760,330V440Q760,452 748,452H712Q700,452 700,440Z','#E3F3FA')+D('M702,326Q730,332 758,326V438Q758,450 747,450H713Q702,450 702,438Z','#8FD0EA',1.8)+RS(712,270,36,24,'#4F8FCB',4)+ln('M711,340V430',4,'#fff')+ln('M758,360h-14M758,384h-10M758,408h-14',2,'#4F8FCB');
 q+=kisi({x:190,y:600,s:1.02,stil:'kisa',sac:'#A87A45',giysi:'#EE8F3F',cizgi:'#fff',altR:'#4F6FA8',yuz:'guler',don:.3,kollar:'belde',ayakTip:'terlik',ayakkabi:'#5B6670'});
 return[900,620,q]};
const sYan=(x,y,s,f='#DDB074')=>go(x,y,60*s,6)+[-1,1].map(a=>RS(x+a*46*s-5,y-140*s,10,140*s,'#7A828A',1,-3,0)).join('')+RS(x-60*s,y-152*s,120*s,14*s,f,3)+RS(x-52*s,y-138*s,104*s,22*s,koy(f,.85),2);
L['T.D.3.5_T50_y']=()=>{let q=A.duvar(900,620,390,'#F9E1E2','#B98A5C',{desen:'lambri',ah:110})+A.tahta(560,60,310,190,'yesil')+A.pencere(60,56,150,170,{})+A.pencere(300,56,150,170,{});
 const t={x:800,y:590,s:.86,yas:'yetiskin',stil:'topuz',sac:'#5B3A28',giysi:'#fff',hirka:'#fff',kolR:'#F5C842',giysi:'#F5C842',alt:'etek',altR:'#4B5468',yuz:'konus',don:-.6,ly:.4,dirsek:'asagi'};const p=parcalar({...t,sol:{hedef:[766,352],el:'kavra',aci:-60},sag:{hedef:[832,352],el:'kavra',aci:60}});
 q+=p.arka+p.govde+p.bas+G(798,342,.78,kitapArka(1,'#4F8FCB'))+p.kol;
 const s=.82,y=596,c=(x,o)=>A.sanYan(x-6,y,s,'#B97F48')+kisi({x,y,s,durus:'oturYan',yon:1,yuz:'mutlu',bakis:[790,150],yakin:{hedef:[x+66*s,y-160*s],el:'normal'},...o})+sYan(x+110*s,y,s);
 q+=c(246,{stil:'orgu',sac:'#C98A3E',giysi:'#D94B45',altR:'#6A7FA8'})+c(418,{stil:'kivir',giysi:'#55A65A',altR:'#5B6670',yuz:'guler'})+c(590,{stil:'kut',sac:'#3B2A22',giysi:'#8E7BB8',altR:'#4A5F86'});
 // uyuyan Efe
 {const x=66,k={x,y,s,durus:'oturYan',yon:1,stil:'kisa',giysi:'#3F6FC0',altR:'#4B5468',yuz:'huzur',eg:44,egBas:44,basKay:[6,16],don:.35,yakin:{gizle:1},uzak:{gizle:1}};const e=parcalar(k),n=nokta(k);const ty=y-152*s;
 q+=A.sanYan(x-6,y,s,'#B97F48')+e.arka+e.govde+sYan(x+104*s,y,s)+limb([[n.omuzSag[0],n.omuzSag[1]+6],[x+70*s,ty-10],[x+140*s,ty-10]],19,'#3F6FC0')+e.bas+limb([[n.omuzSag[0]-2,n.omuzSag[1]+8],[n.omuzSag[0]+12,ty-9],[x+146*s,ty-9]],20,'#3F6FC0')+ES(x+152*s,ty-9,10,8,TEN,-2,-2)}
 return[900,620,q]};
module.exports=L;if(require.main===module)Q.baski(L,'/tmp/w/ciz/k05/png',process.argv[2]);
