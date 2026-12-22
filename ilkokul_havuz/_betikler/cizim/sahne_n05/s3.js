const c=require('./c.js');const{A,Q,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,bebek,go,C,k,p,n,Y,yt,dede,nine,all,pan,r3,r2,kay,ses,J,H,o18:{N:N18},o6:{N:N6},n3,O2}=c;require('./s2.js');
const L={};
const cicekler=(s=1)=>G(0,0,s,[[-16,-34,'#D94B45'],[14,-36,'#F5C842'],[0,-48,'#F29BB2']].map(([x,y,f])=>ln(`M0,14L${x},${y+8}`,2.6,'#4F8A45')+[0,72,144,216,288].map(a=>O(x+8*Math.cos(a/57.3),y+8*Math.sin(a/57.3),6,f,1.6)).join('')+O(x,y,4.5,'#FBE28A',1.4)).join('')+S('M-16,-12L16,-12L6,22H-6Z','#CFE6F2',-2,-2));c.cicekler=cicekler;
L['HB.2.3.2_T05_y']=()=>{const od=(w,h,t)=>A.duvar(w,h,290,'#E1F0EC','#CFD6D8',{desen:'karo',ah:110,zemin:'karo'})+A.pencere(200,44,90,110,{dis:'yaz',perde:t})+RS(26,60,64,40,'#EDF2F5',5)+D('M36,82h12l6,-14l8,24l6,-10h12','none',2.6,'#5FA552')+ln('M112,60V250',5,'#8A939B')+RS(100,60,24,40,'#CFEAF4',5);
 const nb=(w,y,o)=>c.yatakta({x:w/2+4,y,s:.46,...nine,giysi:'#8CC5E8',...o},{gorunum:'otur',battaniye:'#F1D9A0',yatak:'#8A939B'});
 return pan(1060,540,[(w,h)=>{const y=400,b=[118,226];let q=od(w,h,'#8FC7DE');const o={x:w/2+4,y,s:.46,...nine};q+=nb(w,y,{yuz:'zor',goz:'sik',don:.2,uzak:{hedef:[70,212],el:'acik',aci:-170},yakin:{hedef:[22,214],el:'acik',aci:170}});
   q+=k('zeynep',{x:234,y:h-14,s:.68,yuz:'guler',don:-.3,sol:{hedef:[198,346],el:'tut',aci:-150,nesne:N6.cubuk(30,40)},sag:{hedef:[270,346],el:'tut',aci:150,nesne:N6.cubuk(-30,40)}})+N6.davul(234,h-68,1.15);return q},
  (w,h)=>{const y=400;let q=od(w,h,'#F5C842');q+=nb(w,y,{yuz:'guler',don:.6,yakin:{hedef:[176,280],el:'acik',aci:-70}});
   const sn=A.sanYan(292,h-16,.72,'#4F8FCB',-1);q+=sn+k('zeynep',{x:300,y:h-14,s:.68,durus:'oturYan',yon:-1,otur:96,yuz:'guler',don:-.5,golge:false,yakin:{hedef:[216,322],el:'tut',aci:140,nesne:cicekler(1)}});return q},
  (w,h)=>{const y=440;let q=od(w,h,'#F29BB2');q+=nb(w,y,{yuz:'korkmus',don:.7});
   q+=ln('M222,372q-10,8 -4,16M300,372q10,8 4,16M262,376v14',3.4,'#6b747c');
   return q+k('zeynep',{x:262,y:392,s:.6,durus:'zipla',yuksek:26,yuz:'guler',golge:false})}],r3)};
const port=(x,y,r=15)=>ES(x,y,r,r,'#EE8F3F',-3,-3)+O(x+3,y-r+4,2,'#7a4a1c',0)+ln(`M${x+3},${y-r+3}q4,-6 9,-5`,2.4,'#4F8A45');c.port=port;
// bebek arabası: yandan, sağa bakar; tutamak solda (-86,-150)
const puset=(x,y,s,a=0,f='#4F8FCB')=>G(x,y,s,rot(a,ln('M-40,-60L-92,-156H-108',9)+ln('M-40,-60L-92,-156H-108',4.6,'#8A939B')+ln('M-46,-24L40,-66M44,-24L-36,-62',9)+ln('M-46,-24L40,-66M44,-24L-36,-62',4.6,'#C9CDD1')+S('M-62,-122C-62,-76 -44,-58 -8,-56H20C50,-58 66,-80 66,-104L10,-108L-10,-122Z',f)+S('M66,-104C70,-150 34,-176 0,-170L4,-108Z',koy(f,.85),-4,-3)+O(-18,-126,17,'#F8D3AE',2.4)+E(-24,-126,2,3,'#222',0)+E(-13,-126,2,3,'#222',0)+ln('M-23,-119q5,4 9,0',1.8)+S('M-46,-104Q-20,-118 6,-108L4,-92Q-24,-84 -44,-92Z','#F5E08A',-2,-2)+[-46,44].map(X=>O(X,-18,18,'#3b4046')+O(X,-18,8,'#C9CDD1',2)).join('')));c.puset=puset;
L['HB.2.3.2_T07_y']=()=>pan(1080,540,[(w,h)=>{let q=A.sokak({w,h,zy:270,duzen:2,t:1});
   q+=c.bastonlu({x:92,y:h-40,s:.66,...nine,yon:1,durus:'ayakta',govde:'yan',giysi:'#9A78BE',alt:'etek',altR:'#5B4A6E',yuz:'mutlu',bakis:[250,300]},{});
   q+=G(62,h-104,1,S('M-20,-20H18L24,34L8,30L2,40L-8,30L-24,36Z','#fff',-3,-3)+ln('M-10,-20q8,-20 18,0',5)+ln('M-10,-20q8,-20 18,0',2.4,'#fff'));
   q+=k('ece',{x:262,y:h-30,s:.7,durus:'bukul',yon:-1,eg:34,yuz:'mutlu',bakis:[120,200],yakin:{hedef:[184,h-118],el:'avuc',nesne:port(0,-12,14)},uzak:{yer:[26,110]}});
   return q+go(150,h-20,14,3)+port(150,h-34)+go(206,h-12,14,3)+port(206,h-26)},
  (w,h)=>{let q=R(0,0,w,h,'#E9D3B0',0,0)+ln([50,100,150,200,250,300].map((y,i)=>`M0,${y}H${w}`+[0,1,2,3,4,5].map(j=>`M${j*80+(i%2)*40},${y-50}V${y}`).join('')).join(''),1.5,'#CDB48C')+R(-5,330,w+10,h,'#D6D0C6',0)+ln(`M0,390H${w}M0,440H${w}`,1.5,'#BDB6AA');
   q+=G(-42,0,1,R(150,64,130,268,'#fff',3)+R(160,74,110,258,'#59493f',0,2.4)+D('M270,74L326,52V372L270,332Z','#4F8FCB')+D('M282,92L314,80V190L282,194Z','#CFEAF4',2)+O(312,248,5,'#F5C842',2));
   const m={x:80,y:h-34,s:.68,yas:Y,durus:'yuru',yon:1,stil:'kisa',sac:'#46342A',giysi:'#4F8FCB',altR:'#5B6670',yuz:'mutlu'},a=nokta(m);
   const mp=parcalar({...m,yakin:{hedef:[a.gogus[0]+62,a.gogus[1]+52],el:'kavra',aci:-60},uzak:{hedef:[a.gogus[0]+92,a.gogus[1]+40],el:'kavra'}});
   q+=mp.arka+mp.govde+mp.bas+RS(a.gogus[0]+16,a.gogus[1]-26,96,82,'#D9A860',3)+R(a.gogus[0]+56,a.gogus[1]-26,16,82,'#F1E3C2',0,1.8)+mp.kol;
   return q+k('ece',{x:304,y:h-16,s:.68,yuz:'guler',don:-.6,bakis:[100,150],dirsek:'asagi',sol:{hedef:[254,252],el:'acik',aci:160}})},
  (w,h)=>{let q=A.sokak({w,h,zy:230,duzen:1,t:3})+R(-5,h-120,w+10,140,'#7D848B',0,0);
   q+=D(`M150,${h-160}H${w+5}V${h-92}H150Z`,'#D6D0C6',0)+D(`M-5,${h-120}H150V${h-92}H${w+5}`,'none',0)+R(150,h-104,w,22,'#EDEAE3',0,2.4)+R(-5,h-120,155,140,'#7D848B',0,0)+ln(`M-5,${h-120}H150V${h-82}`,2.4)+ln(`M20,${h-30}h60M130,${h-30}h60M240,${h-30}h60`,5,'#fff');
   q+=yt({x:38,y:h-40,s:.66,govde:'yan',yon:1,stil:'uzun',sac:'#46342A',giysi:'#F5C842',altR:'#5B6670',yuz:'mutlu',yakin:{hedef:[78,314],el:'tut'},uzak:{hedef:[84,312],el:'tut'}});
   q+=puset(212,h-52,.92,-16);
   return q+k('ece',{x:310,y:h-90,s:.66,durus:'bukul',yon:-1,eg:40,yuz:'guler',yakin:{hedef:[250,h-150],el:'kavra',aci:90},uzak:{hedef:[244,h-140],el:'kavra'}})}],r3);
const smt=(x,y,s=.5,ez=.62)=>G(x,y,s,(O2.O||O2).simit(1,ez));c.smt=smt;
L['HB.2.3.2_T10_y']=()=>{const w=980,h=640;let q=A.sokak({w,h,zy:330,duzen:1,t:3})+A.agac(70,380,1.2)+A.agac(930,390,1.15)+A.sokakLamba(850,400,1);
 // tente
 q+=ln('M330,90V430M860,90V430',10)+ln('M330,90V430M860,90V430',5.6,'#C9CDD1');
 const s=parcalar({x:712,y:632,s:.84,yas:Y,golge:false,stil:'kisa',sac:'#46342A',biyik:1,giysi:'#D94B45',onluk:'#fff',yuz:'saskin',don:-.6,bakis:[430,420],sol:{hedef:[636,402],el:'tut',aci:30},sag:{hedef:[790,446],el:'kavra'}});
 q+=s.arka+s.govde+s.bas;
 q+=go(600,618,290,16)+[430,770].map(x=>O(x,570,44,'#3b4046',3)+O(x,570,34,'#EDF2F5',2.4)+ln([0,45,90,135].map(a=>{const u=34*Math.cos(a/57.3),v=34*Math.sin(a/57.3);return`M${x-u},${570-v}L${x+u},${570+v}`}).join(''),3,'#8A939B')+O(x,570,7,'#D94B45')).join('');
 q+=D('M356,416H844L872,476H328Z','#E6D2A6')+D('M356,416H844L872,476H328Z','none');
 const sr=[[402,436],[470,436],[538,436],[606,436],[674,436],[742,436]].map(([x,y])=>smt(x,y,.44,.55)).join('');
 // ezik simitler
 const ez=(x,y,a)=>rot(a,S('M-34,2C-36,-14 -14,-16 -2,-10C12,-18 36,-14 34,2C36,14 14,16 2,11C-10,18 -34,14 -34,2Z','#C9813A',-3,-3,2.4)+ln('M-12,1Q0,5 14,-1',4,'#7a4a1c')+[[-22,-4],[-16,7],[20,-6],[24,5],[2,-6],[8,8]].map(([u,v])=>E(u,v,2.6,1.6,'#FFF1D0',0)).join(''),x,y);
 q+=[628,700,772].map(x=>smt(x,436,.46,.55)).join('')+smt(655,460,.46,.55)+ez(566,438,4)+ez(548,463,-6);
 q+=RS(328,476,544,86,'#D94B45',3)+D('M328,494Q396,530 464,494T600,494T736,494T872,494','none',8,'#fff')+RS(318,470,564,16,'#C98F52',4);
 // cam: üst raf çerçevesi
 q+=D('M590,416V300H844V416','none',9)+D('M590,416V300H844V416','none',5,'#C9CDD1')+D('M594,304H840V414H594Z','#CFEAF4',0,'','opacity=".28"').replace('stroke-width="0"','')+ln('M620,388l44,-62M646,398l54,-76',4,'#fff');
 q+=ln('M636,402L596,440M636,402L610,446',7)+ln('M636,402L596,440M636,402L610,446',3.4,'#C9CDD1');
 q+=G(0,-46,1,[0,1,2,3,4,5,6,7].map(i=>D(`M${300+i*74},84H${374+i*74}L${374+i*74},140Q${337+i*74},166 ${300+i*74},140Z`,i%2?'#fff':'#D94B45')).join('')+D('M340,50H852L892,86H300Z','#D94B45'));
 const e=p('efe',{x:288,y:622,s:1.02,govde:'yan',yon:1,yuz:'normal',don:.5,ly:.3,yakin:{hedef:[400,428],el:'tut',aci:-60,nesne:rot(20,smt(6,8,.46,.5))},uzak:{hedef:[474,424],el:'tut',aci:-40,nesne:smt(0,14,.46,.5)}});
 return[w,h,q+s.kol+all(e)]};
const kitO=(x,y,s=1)=>G(x,y,s,D('M-46,26L-38,-10Q-16,-18 0,-6Q16,-18 38,-10L46,26Q20,14 0,28Q-20,14 -46,26Z','#fff',2.4)+ln('M0,-6V27M-32,2h22M-34,11h24M10,2h22M10,11h24',1.9,'#8A939B'));c.kitO=kitO;
L['HB.2.3.2_T12_y']=()=>{const w=1000,h=640;let q=A.duvar(w,h,360,'#FCE2CC','#A9774C',{desen:'badana'})+A.raf(30,384,200,340,4,{t:2,f:'#8E5A34'})+A.raf(330,384,200,340,4,{t:4,f:'#8E5A34'})+A.raf(536,384,200,340,4,{t:6,f:'#8E5A34'})+A.raf(742,384,200,340,4,{t:9,f:'#8E5A34'});
 q+=yt({x:150,y:602,s:.88,durus:'yuru',yon:1,stil:'topuz',sac:'#46342A',gozluk:1,giysi:'#5B7F8E',yaka:'gomlek',alt:'etek',altR:'#3f4d63',yuz:'normal',don:.8,yakin:{hedef:[262,396],el:'acik',aci:-120}});
 const b={y:640,s:.98,durus:'otur',otur:100,golge:false};const a=p('ayse',{...b,x:420,yuz:'normal',goz:'asagi',don:0,ly:.7,sol:{hedef:[372,480],el:'kavra',aci:-30},sag:{hedef:[468,480],el:'kavra',aci:30}});
 const ko={...C.kerem,...b,x:640,don:.05};const kb=nokta(ko).bas;const m=parcalar({...ko,yuz:'guler',sag:{hedef:[kb[0]+54,kb[1]+16],el:'tut',aci:180,nesne:rot(6,H.telefon(1.3),-4,-6),dirsek:'asagi'},sol:{hedef:[592,484],el:'kavra',aci:-40}});
 const y=p('yusuf',{...b,x:860,yuz:'normal',goz:'asagi',ly:.7,sol:{hedef:[812,482],el:'kavra',aci:-30},sag:{kalem:[872,484],kalemRenk:'#4F8FCB'}});
 q+=[a,m,y].map(z=>z.arka+z.govde+z.bas).join('')+A.masa(640,452,680,96,92,'#D9A265')+kitO(420,482,1.05)+kitO(860,486,.95);
 const ag=nokta(ko).agiz;
 return[w,h,q+a.kol+m.kol+y.kol+G(ag[0],ag[1]-2,1,D('M-16,-8Q0,-4 16,-8Q18,18 0,20Q-18,18 -16,-8Z','#8E3B34',2.4)+E(0,13,8,5,'#E0857C',0)+D('M-12,-6Q0,-3 12,-6L10,-2H-10Z','#fff',0))]};
L['HB.2.3.2_T14_y']=()=>{const w=980,h=640;let q=A.park({w,h,duzen:2,yok:['cicek']})+A.bank(500,372,.8);
 const cu=G(0,0,1,RS(-44,-26,88,54,'#8A5A34',7)+R(-44,-8,88,9,koy('#8A5A34',.75),0,2)+RS(26,-14,18,20,'#C98F52',4)+O(33,-4,3,'#F5C842',1.4));
 const a={...C.can,x:300,y:600,s:.98,yuz:'mutlu'},b={x:660,y:596,s:.9,yas:Y,stil:'uzun',sac:'#7B4B2C',giysi:'#D94B45',palto:'#D94B45',altR:'#5B6670',yuz:'guler'};
 q+=G(742,420,1,D('M-34,-44C-30,-150 26,-150 34,-44','none',9)+D('M-34,-44C-30,-150 26,-150 34,-44','none',5,'#8A5A34')+E(0,-44,48,13,'#4a3020')+S('M-48,-44Q0,-28 48,-44L58,30Q0,46 -58,30Z','#A9713A')+ln('M-48,-44Q0,-28 48,-44')+R(-8,-34,16,14,'#F5C842',3,2));
 return[w,h,q+c.ver(a,b,cu,{yer:[468,392],en:70,cift:1,elA:'kavra'})]};
const hasir=(b,s)=>G(b[0],b[1],s,S('M-104,-34C-80,-20 80,-20 104,-34C96,-8 -96,-8 -104,-34Z','#E9C46A',0,-3)+S('M-50,-30L-44,-128Q0,-146 44,-128L50,-30Q0,-18 -50,-30Z','#E9C46A',-8,-3)+D('M-50,-34L-48,-58Q0,-44 48,-58L50,-34Q0,-20 -50,-34Z','#D94B45')+ln('M-36,-120L-38,-62M-14,-128V-54M14,-128V-54M36,-120L38,-62M-46,-90Q0,-76 46,-90',1.8,'#B98A2E'));
L['HB.2.3.2_T15_y']=()=>{const w=1000,h=640;let q=R(0,0,w,h,'#5A4A66',0,0)+[...Array(8)].map((_,i)=>R(340+i*90,0,40,400,'#52435e',0,0)).join('')+R(-5,470,w+10,200,'#7A5449',0);
 // sahne
 q+=D('M-5,60H300L330,30H-5Z','#D9A93C')+R(-5,60,310,340,'#F9E7B0',0)+R(20,110,250,250,'#BFE5F7',0,0)+A.agac(70,362,.8)+A.ev(200,362,110,80,{})+S('M-5,60H60C54,180 40,280 20,400H-5Z','#C23E39')+S('M305,60H238C250,180 262,280 284,400H305Z','#C23E39')+S('M-5,56H305V96Q280,120 254,96Q228,120 202,96Q176,120 150,96Q124,120 98,96Q72,120 46,96Q20,120 -5,96Z','#C23E39',0,-4);
 const kuk=(x,o,m)=>kisi({x,y:398,s:.44,golge:false,yuz:'guler',...o})+m;
 q+=kuk(110,{stil:'kivirK',sac:'#EE8F3F',giysi:'#5FA552',altR:'#F5C842',sol:{yer:[-60,-10],el:'acik'},sag:{yer:[60,-20],el:'acik'}},ln('M84,300V70M136,300V70',1.8))+kuk(204,{stil:'orgu',sac:'#F5C842',giysi:'#D9728A',alt:'elbise',altR:'#D9728A',sol:{yer:[-60,-20],el:'acik'},sag:{yer:[56,20],el:'acik'}},ln('M178,300V70M232,310V70',1.8));
 q+=S('M-5,396H318V486H-5Z','#A9713A',0,-6)+ln('M-5,396H318',6,'#8d5f33')+D('M60,66L20,400M250,66L300,400','none',0);
 const kt=(x,dy)=>`<g transform="translate(${x},0) scale(-1,1)">${c.kolt(0,'#C0504A',dy)}</g>`;
 // arka (uzak) sıra
 const u=(x,o)=>kt(x,-6)+kisi({y:540,s:.76,durus:'oturYan',otur:112,yon:-1,golge:false,yuz:'mutlu',don:-.7,...o,x:x-24});
 q+=u(630,{stil:'kisa',sac:'#A8733F',giysi:'#5AA6A6',altR:'#5B6670'})+u(900,{stil:'kut',sac:'#46342A',giysi:'#EE8F3F',altR:J});
 q+=kt(520,44);const e={...C.ece,x:492,y:614,s:.94,durus:'oturYan',otur:104,yon:-1,golge:false,yuz:'guler',don:-.8,tayt:'#fff'};q+=kisi(e);const eb=nokta(e).bas;q+=hasir([eb[0]+2,eb[1]-2],.95);
 q+=kt(786,44)+kisi({x:756,y:614,s:.84,durus:'oturYan',otur:112,yon:-1,golge:false,stil:'dik',giysi:'#F5D02E',altR:J,yuz:'zor',don:-.6,eg:14,egBas:-16,basKay:[-10,-6],yakin:{yer:[46,70],el:'kavra'}});
 return[w,h,q]};
L['HB.2.3.2_T18_y']=()=>{const fon=(w,h)=>A.duvar(w,h,290,'#FBEBCB','#D8CBB8',{desen:'karo',ah:120,zemin:'karo'})+RS(20,60,130,90,'#CFEAF4',3)+ln('M85,60V150M20,105H150',5,'#fff')+D(rr(20,60,130,90,3))+A.masa(w-70,246,150,24,40,'#8FC7DE');
 const masa=(x,y)=>A.masa(x,y,210,52,78,'#E6C48E',{ka:14});
 const teps=(x,y,s=1,a=0)=>rot(a,D('M-62,-14H62L76,18H-76Z','#EE8F3F')+D('M-76,18H76V26H-76Z',koy('#EE8F3F',.8))+ES(-26,-2,28,11,'#fff',0,-2)+E(-26,-3,19,6,'#D9843A',1.6)+O(-32,-4,3,'#8CC56C',1)+O(-20,-1,3,'#D94B45',1)+S('M24,-24H44L42,2Q34,6 26,2Z','#BFE5F7',-2,-1,2)+ln('M10,10L30,12',3,'#6b747c'),x,y,s);
 const sn=(x,y,yon=1)=>A.sanYan(x,y,.78,'#4F8FCB',yon);
 const mm={s:.74,kol:'uzun'};
 return pan(1060,540,[(w,h)=>{let q=fon(w,h);q+=sn(56,h-60,1)+masa(162,318)+teps(150,340,.86)+S('M196,350C210,340 236,346 240,356C256,360 250,372 238,370H200C186,368 184,356 196,350Z','#D9843A',-2,-2,2)+S('M222,382q-7,18 0,24q8,-4 4,-24Z','#D9843A',0,0,1.8);
   return q+k('mert',{...mm,x:286,y:h-16,durus:'yuru',yon:1,yuz:'normal'})},
  (w,h)=>{let q=fon(w,h);q+=masa(222,318)+sn(96,h-40,1)+teps(100,h-122,.66)+'';
   return q+k('mert',{...mm,x:296,y:h-12,durus:'yuru',yon:1,yuz:'mutlu',giysi:'#A9B1B8'})},
  (w,h)=>{let q=A.duvar(w,h,290,'#FBEBCB','#D8CBB8',{desen:'karo',ah:120,zemin:'karo'})+RS(120,60,120,90,'#CFEAF4',3);q+=G(70,366,.74,sn(-62,76)+masa(30,-24));
   // tepsi arabası
   q+=go(280,h-22,70)+ln(`M232,150V${h-32}M330,150V${h-32}`,11)+ln(`M232,150V${h-32}M330,150V${h-32}`,6,'#C9CDD1')+[180,232,284,336,388,440].map((y,i)=>ln(`M232,${y+10}H330`,4)+(i%2==0||i==1?R(236,y-2,90,10,['#4F8FCB','#EE8F3F','#5FA552','#EE8F3F'][i%4],2,2.2):'')).join('')+[232,330].map(x=>O(x,h-26,9,'#3b4046')).join('');
   const m={...C.mert,...mm,x:146,y:h-16,durus:'yuru',yon:1,yuz:'guler'},g=nokta(m).gogus,z=parcalar({...m,yakin:{hedef:[g[0]+44,g[1]+42],el:'kavra',aci:-50},uzak:{hedef:[g[0]+74,g[1]+34],el:'kavra'}});
   return q+z.arka+z.govde+z.bas+teps(g[0]+62,g[1]+24,.66)+z.kol}],r3)};
L['HB.2.3.2_T26_y']=()=>{const w=1000,h=640;let q=R(0,0,w,h,'#CDEBFA',0,0)+A.bulut(420,70,.9)+[[-20,150,3,3,'#E8BE90'],[136,130,4,2,'#C5CDE3'],[272,170,3,3,'#F0D58E'],[448,150,4,3,'#DDB3B0'],[604,180,3,3,'#BFD8CE'],[790,230,4,4,'#F3CFA0']].map(([x,W,a,b,f])=>A.apart(x,300,W,a,b,{f,kh:62})).join('');
 q+=R(-5,300,w+10,h,'#DCD3C2',0)+ln([350,410,480,560].map(y=>`M0,${y}H${w}`).join('')+[...Array(15)].map((_,i)=>`M${500+(i-7)*90},300L${500+(i-7)*180},640`).join(''),1.5,'#C2B8A4');
 q+=D('M400,300H560L640,645H270Z','#C9B08A')+ln('M392,340H568M380,390H580M366,450H594M348,520H612M324,590H628',2,'#A98F66');
 // çeşme (havuz)
 q+=S('M700,378C700,356 940,356 940,378L930,424Q820,446 710,424Z','#C9C0AE',-8,-4)+E(820,376,120,18,'#8CCBEE')+RS(806,250,28,120,'#C9C0AE',3)+S('M752,248H888Q880,276 834,280H806Q760,276 752,248Z','#C9C0AE',-6,-3)+E(820,248,68,10,'#8CCBEE')+RS(812,200,16,46,'#C9C0AE',3)+ln('M820,198C810,160 780,168 776,240M820,198C830,160 860,168 864,240M820,196V168M762,262C750,290 744,330 742,366M878,262C890,290 896,330 898,366',5,'#6FB7DF');
 q+=yt({x:790,y:500,s:.62,stil:'uzun',sac:'#5B3A26',giysi:'#9A78BE',alt:'etek',altR:'#5B6670',yuz:'guler',don:-.4})+kisi({x:706,y:506,s:.52,stil:'kuyruk',sac:'#7B4B2C',giysi:'#F5C842',alt:'elbise',altR:'#F5C842',yuz:'guler',don:-.4,sol:{hedef:[668,320],el:'acik',aci:170}})+kisi({x:874,y:508,s:.52,stil:'kivir',sac:'#46342A',giysi:'#5FA552',altR:J,yuz:'guler',don:-.4});
 const f={x:150,y:512,s:.66,yas:Y,govde:'yan',yon:1,stil:'kisa',sac:'#46342A',giysi:'#fff',yaka:'gomlek',altR:'#5B6670',yuz:'mutlu',don:.6},b=nokta(f).bas;
 const cam=RS(-22,-16,46,32,'#3b4046',5)+RS(18,-11,16,22,'#6b747c',3)+RS(-12,-24,20,9,'#3b4046',2)+O(-14,-8,3,'#D94B45',1.4);
 q+=yt({...f,yakin:{hedef:[b[0]+66,b[1]+14],el:'tut',aci:-150},uzak:{hedef:[b[0]+76,b[1]+20],el:'tut'}})+G(b[0]+74,b[1]-4,1,cam);
 q+=k('kerem',{x:452,y:632,s:.72,durus:'ayakta',yuz:'normal',don:-.8,bakis:[190,240]});
 return[w,h,q]};
module.exports=L;if(require.main===module)c.run(L);
