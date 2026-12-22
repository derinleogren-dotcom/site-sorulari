const g=require('./og.js'),t=require('./tortak.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yuz}=g;const{gen,sar,blok}=t;
const A={}; // nesneler, merkez 0,0, ~100 birim
A.yarasa=(f='#6B5B73')=>D('M-8,-6C-24,-30 -44,-40 -72,-34C-62,-22 -62,-6 -66,8C-54,0 -46,4 -42,16C-34,6 -22,8 -16,22L0,30L16,22C22,8 34,6 42,16C46,4 54,0 66,8C62,-6 62,-22 72,-34C44,-40 24,-30 8,-6Z',f)+ln('M-12,-2L-44,-26L-42,14M-44,-26L-64,4M12,-2L44,-26L42,14M44,-26L64,4',2)+E(0,14,13,22,'#8A7893')+D('M-14,-18L-16,-42L-4,-28H4L16,-42L14,-18Z','#8A7893')+O(0,-15,15,'#8A7893')+O(-6,-17,3,'#111',0)+O(6,-17,3,'#111',0)+E(0,-10,3.4,2.2,'#111',0)+D('M-6,-5Q0,0 6,-5L4,0L2,-3H-2L-4,0Z','#fff',1.5)+ln('M-5,36V42M5,36V42',3);
A.gunes=(f=C.sar)=>[...Array(12)].map((_,i)=>ln(`M${30*Math.cos(i*.5236)},${30*Math.sin(i*.5236)}L${44*Math.cos(i*.5236)},${44*Math.sin(i*.5236)}`,5,'#D9A21B')).join('')+O(0,0,23,f);
A.golge=()=>D('M-10,36L70,42L72,34L-6,30Z','#9AA0A6',0)+E(-10,36,20,6,'#B98B5E',2.5)+R(-14,-44,9,80,C.kah,2,3)+G(-46,-30,.45,A.gunes());
A.araba=(f=C.kir)=>D('M-52,14V-6Q-50,-14 -40,-14H-28L-14,-34H18L34,-14H46Q54,-12 54,-2V14Z',f)+D('M-20,-14L-9,-28H1V-14ZM7,-14V-28H15L26,-14Z','#DFF1FB',2.5)+[-28,30].map(a=>O(a,16,13,'#444')+O(a,16,5,'#ddd',1.5)).join('');
A.dergi=()=>R(-32,-44,64,86,C.mor,2)+R(-24,-18,48,42,'#22315E',2,2.5)+O(0,4,13,C.sar,2)+E(0,4,22,5,'none',2.5,'transform="rotate(-18 0 4)"')+ln('M-22,-31H22',7,'#fff')+ln('M-20,32H10',4,'#fff');
A.net=()=>R(-48,-36,96,62,'#3C4654',6)+R(-41,-29,82,48,'#fff',1,2)+D('M-60,26H60L52,38H-52Z','#B9BEC4')+ln('M-32,-18H20M-32,-6H30M-32,6H10',4.5,C.mav);
A.bugday=(f='#E0AE3A',sap='#C9973A')=>ln('M0,60Q-2,20 0,-20',4,sap)+[0,1,2,3].map(i=>E(-8,-14-i*13,5.5,10,f,2,`transform="rotate(-24 -8 ${-14-i*13})"`)+E(8,-14-i*13,5.5,10,f,2,`transform="rotate(24 8 ${-14-i*13})"`)).join('')+E(0,-66,5.5,10,f,2)+ln('M-10,-60L-16,-82M0,-76V-94M10,-60L16,-82',1.8,sap);
A.filiz=(k=1)=>ln(`M0,40Q3,10 0,${-10*k}`,5,'#4D8A40')+D('M0,-8C-30,-6 -36,-30 -34,-36C-12,-36 0,-26 0,-8Z',C.yes,2.5)+D('M0,-8C30,-6 36,-30 34,-36C12,-36 0,-26 0,-8Z',C.yes,2.5);
A.fasulye=()=>D('M-26,40H26L20,72H-20Z','#C97B4A')+R(-30,32,60,12,'#C97B4A',3)+ln('M0,32Q6,0 -2,-30',5,'#4D8A40')+[[0,10,60],[2,-6,-60],[-1,-28,-20],[-2,-28,40]].map(([x,y,a])=>g.yaprak(x,y,a,.7)).join('');
A.ucankus=(f='#5C6B7A')=>D('M-46,-10Q-20,-34 -4,-4Q14,-36 46,-18Q22,-16 10,8Q0,18 -14,6Q-24,-8 -46,-10Z',f,2.5)+D('M8,2L26,8L10,12Z',f,2);
A.balik=(f=C.tur)=>D('M26,0L56,-22L50,0L56,22Z',f)+D('M-50,0C-34,-32 14,-32 32,0C14,32 -34,32 -50,0Z',f)+D('M-10,-23Q2,-42 18,-22Z',f)+ln('M-20,-18Q-10,0 -20,18',3)+O(-33,-6,4.5,'#222',0)+ln('M0,-8q6,8 0,16M14,-6q5,6 0,12',2.5)+ln('M-49,3Q-42,8 -38,5',2.5);
A.kurbaga=()=>D('M-26,18C-64,8 -62,42 -44,40H-14Z',C.yes)+D('M26,18C64,8 62,42 44,40H14Z',C.yes)+E(0,16,34,27,C.yes)+E(0,24,20,16,'#DCEBC0',2)+ln('M-20,30L-26,44M20,30L26,44',7)+ln('M-20,30L-26,43M20,30L26,43',3,C.yes)+E(0,-12,33,22,C.yes)+O(-19,-31,11,C.yes)+O(19,-31,11,C.yes)+O(-19,-32,5,'#222',0)+O(19,-32,5,'#222',0)+ln('M-20,-8Q0,8 20,-8',3);
A.nilufer=()=>E(0,30,52,14,'#5C9A4F')+D('M0,30L24,18L34,22Z','#CFE6F5',2)+[-60,-32,32,60,0].map(a=>`<g transform="translate(0,24) rotate(${a})">${D('M0,0C-18,-16 -14,-44 0,-54C14,-44 18,-16 0,0Z','#F4B7CC',2.5)}</g>`).join('')+E(0,14,9,7,C.sar,2);
A.saz=()=>ln('M-20,48V-24M4,48V-40M24,48V-14',5,'#4D8A40')+ln('M-8,48Q-10,10 -34,-10M14,48Q18,0 42,-24',5,'#4D8A40')+R(-26,-50,12,34,C.kes,6,2.5)+R(-2,-66,12,34,C.kes,6,2.5)+R(18,-38,12,32,C.kes,6,2.5);
A.mantar=()=>D('M-12,0Q-8,30 -16,46H16Q8,30 12,0Z','#F7EBD6')+D('M-46,4C-46,-50 46,-50 46,4Q0,16 -46,4Z',C.kir)+[[-20,-14,7],[4,-26,8],[24,-10,6]].map(a=>O(...a,'#fff',2)).join('');
A.mikrop=()=>E(-14,-12,19,12,C.yes,3,'transform="rotate(-25 -14 -12)"')+ln('M-32,-4q-10,2 -10,10M3,-22q8,-8 14,-4',2.5)+O(20,14,12,C.mor)+[0,60,120,180,240,300].map(a=>ln(`M${20+12*Math.cos(a/57.3)},${14+12*Math.sin(a/57.3)}l${7*Math.cos(a/57.3)},${7*Math.sin(a/57.3)}`,2.5)).join('')+E(-14,24,16,7,C.tur,3,'transform="rotate(20 -14 24)"')+O(-18,-13,3,'#222',0);
A.kulak=()=>D('M-6,48C-26,44 -14,20 -24,2C-40,-34 -8,-58 14,-50C40,-42 40,-8 24,8C10,22 14,46 -6,48Z',C.ten,3.5)+ln('M-12,-6C-18,-32 8,-42 18,-28C28,-12 10,-2 8,8Q8,18 0,18M-2,-14Q8,-22 8,-10Q0,-4 0,4',3.5,'#8a5a3a');
A.burun=()=>D('M-6,-46C-8,-10 -34,8 -30,26C-26,40 -12,34 0,38C12,34 26,40 30,26C34,8 8,-10 6,-46',C.ten,3.5)+E(-13,27,6,4,'#6b4a35',0)+E(13,27,6,4,'#6b4a35',0);
A.dil=()=>D('M-46,-20Q-22,-40 0,-28Q22,-40 46,-20Q30,14 0,14Q-30,14 -46,-20Z','#B9483F')+D('M-34,-18Q0,-26 34,-18L30,-10H-30Z','#fff',2)+D('M-22,-4Q0,-14 22,-4V26Q20,46 0,46Q-20,46 -22,26Z','#EE9A97')+ln('M0,2V28',2.5,'#B9483F');
A.deri=()=>g.S.el;A.goz=()=>g.S.goz;
A.yunus=(f='#7C9DB8')=>D('M-86,6C-74,-22 -40,-34 -4,-32L6,-52Q18,-42 20,-28C44,-20 52,-10 58,-2L80,2Q84,8 76,11L52,12C30,24 -20,22 -50,10L-78,14Z',f)+D('M-82,8L-106,-12Q-92,-14 -84,-4Q-98,14 -102,28Q-86,26 -76,12Z',f)+D('M52,12C30,24 -10,22 -34,14Q10,12 52,12Z','#E8F0F5',2)+D('M10,16L-4,38Q16,34 26,16Z',f,2.5)+O(46,-4,3.6,'#111',0)+ln('M58,6H76',2);
A.kostebek=()=>D('M-56,22C-58,-18 -10,-34 22,-18Q44,-10 62,8Q40,28 0,28H-44Z','#5B5148')+O(62,8,6,'#EFA7A0',2.5)+D('M10,20L4,42L12,38L16,46L22,38L30,42L26,18Z','#EFA7A0',2.5)+D('M-36,24L-40,40L-32,36L-26,42L-20,26Z','#EFA7A0',2.5)+O(34,-4,2.4,'#111',0)+ln('M54,14l8,10M48,16l4,11',2);
A.kartal=()=>D('M-10,0C-24,-34 -50,-44 -84,-38L-74,-26L-82,-20L-68,-12L-74,-4L-46,4L-12,14Z',C.kes)+D('M10,0C24,-34 50,-44 84,-38L74,-26L82,-20L68,-12L74,-4L46,4L12,14Z',C.kes)+D('M-12,-4Q0,-16 12,-4L10,26L20,46H-20L-10,26Z','#6A3F20')+D('M-20,46L-10,28H10L20,46Z','#fff',2.5)+O(0,-16,14,'#fff')+D('M-5,-14H5L0,0Z',C.sar,2.5)+O(-6,-19,2.6,'#111',0)+O(6,-19,2.6,'#111',0);
A.bocek=(f='#8AA86A')=>E(-9,-15,17,8,'#DCEEF6',2,'transform="rotate(30 -9 -15)"')+E(11,-15,17,8,'#DCEEF6',2,'transform="rotate(-30 11 -15)"')+E(0,0,20,10,f,2.5)+O(-22,-1,8,f,2.5)+O(-25,-3,2,'#111',0)+ln('M-7,-9V9M4,-10V10',2.5)+ln('M-26,-8l-7,-9M-20,-9l1,-10M-8,9l-4,9M4,10v9',2);
A.civciv=()=>ln('M-6,34V48M8,34V48',4,'#D98A2B')+D('M-38,2L-24,8C-26,-14 -4,-18 2,-14C0,-44 44,-46 42,-14C46,30 18,40 0,38C-20,38 -32,22 -38,2Z',C.sar)+D('M41,-20L56,-14L41,-9Z',C.tur,2.5)+O(28,-20,4,'#111',0)+D('M-12,6Q0,24 16,8Q2,4 -12,6Z','#EBB52B',2.5);
A.yumurtalar=()=>E(0,26,56,16,'#D9B36A')+[-26,0,26].map(a=>E(a,8,15,20,'#FBEBD6')).join('')+D('M-56,24Q0,50 56,24Q50,48 0,48Q-50,48 -56,24Z','#C79A4C')+ln('M-44,32l14,8M-14,38l16,2M16,40l18,-6',2.5,'#8a6a2c');
A.cuval=()=>D('M-32,-28C-48,10 -46,44 -38,50H38C46,44 48,10 32,-28Z','#D9B985')+D('M-32,-28Q-40,-46 -26,-44Q0,-36 26,-44Q40,-46 32,-28Q0,-18 -32,-28Z','#F0C95A')+[[-14,-34],[0,-31],[14,-34],[-22,-37],[22,-37]].map(a=>E(...a,4,3,'#C9973A',1.2)).join('')+G(0,20,.38,A.bugday('#8a6a2c','#8a6a2c'));
A.aycicek=()=>ln('M0,60V-6',6,'#4D8A40')+g.yaprak(0,46,-62,.75)+g.yaprak(0,36,62,.75)+[...Array(14)].map((_,i)=>`<g transform="translate(0,-22) rotate(${i*25.7})">${D('M-6,-16L0,-38L6,-16Z',C.sar,2)}</g>`).join('')+O(0,-22,18,pat('nokta',C.kes,'#3b2415',7));
A.cekirdek=()=>E(0,0,20,24,'#D9A978',3)+ln('M0,-24Q7,0 0,24',2.5,'#8a5a3a')+ln('M-10,-8q3,6 0,14M12,-6q-2,6 0,10',2,'#8a5a3a');
A.kiraz=()=>ln('M-18,14Q-14,-20 8,-42Q14,-10 22,18',4,'#4D8A40')+D('M8,-42Q30,-56 44,-40Q28,-26 8,-42Z',C.yes,2.5)+O(-20,24,18,C.kir)+O(22,28,18,C.kir)+ln('M-30,18q2,-6 7,-7M12,22q2,-6 7,-7',3,'#fff');
A.kirazcicek=()=>[0,72,144,216,288].map(a=>`<g transform="rotate(${a})">${D('M0,-6C-24,-18 -18,-42 -5,-42L0,-36L5,-42C18,-42 24,-18 0,-6Z','#FBE3EA',2.5)}</g>`).join('')+[0,60,120,180,240,300].map(a=>ln(`M0,0L${15*Math.cos(a/57.3)},${15*Math.sin(a/57.3)}`,2,'#C24B6B')+O(15*Math.cos(a/57.3),15*Math.sin(a/57.3),3,C.sar,1.2)).join('')+O(0,0,5,C.yes,2);
A.kirazagac=()=>D('M-8,50V8H8V50Z',C.kah)+D('M0,-52C26,-56 40,-38 36,-24C52,-12 44,16 22,14C10,24 -10,24 -22,14C-44,16 -52,-12 -36,-24C-40,-38 -26,-56 0,-52Z',C.yes);
A.iribas=(b=0)=>D('M10,-6C40,-16 50,10 78,-6C56,24 34,8 10,10Z','#5E6B4A')+E(-8,2,26,18,'#5E6B4A')+O(-20,-4,4,'#fff',1.5)+O(-21,-4,2,'#111',0)+(b?ln('M10,14L18,28L8,34',5):'');
A.tas=(k,f='#B4ADA4')=>{const p='M-48,20C-56,-6 -34,-32 -6,-32C26,-36 50,-14 48,14C44,34 -36,38 -48,20Z';let i='';if(k=='granit')i=[[-30,-6],[-14,-20],[4,-12],[22,-18],[34,2],[16,10],[-4,8],[-22,16],[2,24],[-36,12],[30,20]].map(([x,y],j)=>D(`M${x-4},${y}l4,-4l5,2l-2,6z`,['#333','#fff','#C98A86'][j%3],1)).join('');if(k=='delik')i=[[-30,2,6],[-14,-16,5],[4,-6,8],[24,-14,5],[32,8,6],[12,16,5],[-10,16,6],[-28,18,3],[18,-26,3]].map(a=>O(...a,'#6f675e',1.8)).join('');if(k=='kum')i=[[-34,-4],[-24,-16],[-10,-24],[6,-20],[20,-24],[34,-10],[38,8],[24,4],[8,-4],[-8,-8],[-22,4],[-36,14],[-14,16],[4,12],[20,20],[-2,26]].map(a=>O(...a,2.2,'#7d5a2c',0)).join('')+ln('M-46,8Q0,-4 47,6',2,'#A0763E');return D(p,f)+i};
A.kazma=()=>ln('M-34,44L20,-20',9,C.kah)+D('M-22,-34Q16,-44 40,8Q14,-14 -2,-10Z','#AEB4BA');
A.kabuk=(f='#F2C9A8')=>D('M0,38L-14,30C-60,14 -44,-40 0,-40C44,-40 60,14 14,30Z',f)+ln('M0,32V-38M-6,30L-24,-32M6,30L24,-32M-12,28L-42,-10M12,28L42,-10',2.5)+R(-14,30,28,11,f,3,3);
A.miknatis=()=>'<g transform="rotate(180)">'+D('M-40,-40H-14V6Q-14,18 0,18Q14,18 14,6V-40H40V8Q40,44 0,44Q-40,44 -40,8Z',C.kir)+R(-40,-40,26,18,'#D3D8DD')+R(14,-40,26,18,'#D3D8DD')+'</g>';
A.civi=()=>'<g transform="rotate(35)">'+R(-4,-40,8,70,'#AEB4BA',0,2.5)+D('M-4,30L0,44L4,30Z','#AEB4BA',2.5)+R(-13,-48,26,9,'#8D949B',2,2.5)+'</g>';
A.igne=()=>'<g transform="rotate(35)">'+ln('M0,-26V46',3.5,'#8D949B')+O(0,-34,11,C.kir)+'</g>';
A.yigin=(f,n='#999',s=3)=>D('M-50,34Q-20,-26 0,-28Q22,-26 50,34Z',f)+[[-24,20],[-8,2],[8,-10],[18,12],[0,22],[30,24],[-6,-14],[-34,28],[14,28]].map(a=>O(...a,s,n,0)).join('');
A.dugme=()=>O(0,0,34,C.mav)+O(0,0,25,'none',2.5)+[[-8,-8],[8,-8],[-8,8],[8,8]].map(a=>O(...a,4,'#fff',2)).join('');
A.atas=()=>'<g transform="rotate(30)">'+ln('M10,-24V22Q10,36 -2,36Q-16,36 -16,22V-26Q-16,-42 0,-42Q18,-42 18,-26V18',5,'#6f7a85')+'</g>';
A.tel=()=>[0,1,2].map(i=>E(-2,-14+i*13,36,14,'none',0,`stroke="${K}" stroke-width="8"`)+E(-2,-14+i*13,36,14,'none',0,'stroke="#C9683A" stroke-width="4.5"')).join('')+ln('M30,18Q46,24 50,38',7)+ln('M30,18Q46,24 50,38',4,'#C9683A');
A.folyo=()=>D('M-36,-28H38V26H-36Z','#DDE2E6')+ln('M-24,-28L-14,-8L-30,8M10,-28L2,-4L22,14L12,26M-14,-8L2,-4',2,'#8D949B')+R(-44,-36,14,70,'#B9BEC4',6);
A.elek=()=>D('M-50,-20H50L42,22H-42Z','#C98F52')+E(0,-20,50,13,pat('yatay','#F1F3F5','#8D949B',7))+D('M-34,-15V-26M-22,-10V-31M-10,-8V-33M2,-7V-33M14,-8V-33M26,-11V-30M38,-16V-25','none',1.3,'#8D949B')+E(0,-20,50,13,'none');
A.huni=()=>D('M-42,-34H42L8,14V44H-8V14Z','#DDF1FB')+D('M-34,-46H34L4,8H-4Z','#FFFDF5')+ln('M0,-44V4M-18,-45L-2,4M18,-45L2,4',1.8,'#aaa');
A.bardakSu=(f='#8CCBEE',s=.35)=>D('M-30,-44H30L24,44H-24Z','#F4FAFD')+D(`M${-30+6*s},${-44+88*s}H${30-6*s}L23,42H-23Z`,f,2);
A.kase=(f='#fff',d='#F6F1E4',b=pat('dik','#fff','#4F8FCB',18))=>D('M-50,-12Q-46,40 -16,42H16Q46,40 50,-12Z',b)+E(0,-12,50,13,d);
A.boncuk=(iki)=>[[-24,8,C.kir],[4,14,C.sar],[-8,-14,C.sar],[22,-10,C.kir],[32,18,C.kir],[-32,-18,C.sar]].map(([x,y,f])=>O(x,y,13,f)+O(x,y,3.6,'#fff',1.6)+(f==C.kir?'':ln(`M${x-9},${y-6}h5M${x+4},${y+7}h5`,1.6))).join('');
A.yag=()=>R(-9,-58,18,14,C.kes,3)+D('M-9,-44H9V-28Q22,-20 22,-4V44Q22,50 16,50H-16Q-22,50 -22,44V-4Q-22,-20 -9,-28Z','#D6D25E')+R(-20,0,40,30,'#fff',2,2.5)+E(-3,15,8,6,'#7F9A3B',2)+ln('M4,12Q10,4 14,6',2.5,'#4D8A40');
A.balon=(f=C.kir)=>D('M0,34C-30,20 -34,-44 0,-46C34,-44 30,20 0,34Z',f)+D('M-5,42L0,33L5,42Z',f,2.5)+ln('M0,42Q-8,52 2,62',2.5)+ln('M-14,-24q3,-10 10,-12',3,'#fff');
A.matara=()=>R(-10,-54,20,14,'#444',4)+R(-15,-42,30,8,'#777',2)+D('M-15,-34Q-22,-28 -22,-18V44Q-22,50 -16,50H16Q22,50 22,44V-18Q22,-28 15,-34Z',C.mav)+R(-22,-2,44,20,'#fff',0,2.5);
A.kutuCop=(f=C.sar)=>D('M-28,-26H28L22,46H-22Z',f)+R(-34,-38,68,13,f,4)+R(-10,-46,20,8,f,3,2.5)+ln('M-10,-10L-8,32M10,-10L8,32',2.5);
A.makine=()=>R(-28,-22,56,74,'#EDF1F4',5)+D('M-16,-24C-24,-40 -20,-56 -14,-58H14C20,-56 24,-40 16,-24Z','#9FD0EE')+R(-18,-10,36,22,'#C4CCD3',2,2.5)+ln('M-8,-6V2M8,-6V2',6,C.mav);
A.vagon=()=>D('M-48,-22H48L38,20H-38Z','#8D949B')+D('M-42,-22Q-30,-44 -14,-32Q0,-50 16,-34Q32,-44 42,-22Z','#C9683A')+[-24,24].map(a=>O(a,26,11,'#444')+O(a,26,4,'#ddd',0)).join('');
A.cop=()=>O(-24,20,14,'#B7C5CC')+D('M-10,-24L12,-30L24,-10L6,0Z','#fff',2.5)+R(10,4,22,34,'#A9D7EE',3)+R(14,-4,14,8,C.kir,2,2.5);
// saksıda ölçme cetveli
A.cetvel=()=>'<g transform="rotate(-90)">'+R(-52,-10,104,22,C.sar,2)+[...Array(11)].map((_,i)=>ln(`M${-45+i*9},-9V${i%5?-2:4}`,2)).join('')+'</g>';
A.defter=(f=C.mav)=>R(-34,-42,70,86,f,5)+R(-22,-42,58,86,'#fff',3)+ln('M-10,-22H24M-10,-6H24M-10,10H24M-10,26H10',3,'#8aa')+[-30,-10,10,30].map(y=>O(-29,y,3.5,'#fff',2)).join('');
A.buyutec=()=>ln('M14,14L44,44',13,K)+ln('M14,14L43,43',7,C.kah)+O(-6,-6,28,'#DFF1FB',5)+ln('M-20,-10q4,-12 14,-13',4,'#fff');
A.tencere=()=>g.S.tencere;
// --- tablo ---
const zf={};
function tablo(o){const s=o.s||30,W=o.w.reduce((a,b)=>a+b),fr=o.tem=='duz'||!o.tem?0:34,CW=Math.max(900,W+2*fr+40),x0=o.x??(CW-W)/2,p=22;let S='',y=fr+22;
 const koyu=o.tem=='tahta';
 if(o.ad){const l=sar(o.ad,36,W-(o.ik?130:20)),tw=Math.max(...l.map(q=>gen(q,36))),h=Math.max(l.length*46,o.ik?84:46),cx=CW/2+(o.ik?46:0);l.forEach((q,i)=>S+=T(cx,y+h/2+13+(i-(l.length-1)/2)*46,q,36,'middle',koyu?'#fff':'#222'));if(o.ik)S+=G(cx-tw/2-60-(o.ikx||0)/1,y+h/2,o.ikk||.8,o.ik);y+=h+18}
 const y1=y,hc=c=>{const i=o._i;if(typeof c=='object')return c};
 const satirlar=(o.bas?[o.bas]:[]).concat(o.sat);
 satirlar.forEach((r,j)=>{const b=o.bas&&j==0;const hs=r.map((c,i)=>{const w=o.w[i]-p;if(typeof c=='string')return sar(c,s,w,(b||i==0||o.kalin)?700:400).length*s*1.3+(b?30:34);return c.t?(c.yan?Math.max(92,sar(c.t,s,w-100,700).length*s*1.3+30):sar(c.t,s,w,700).length*s*1.3+118):80});
  const h=Math.max(o.rh||0,b?64:76,...hs)*1;let x=x0;
  r.forEach((c,i)=>{const w=o.w[i],cx=x+w/2,cy=y+h/2,bold=(b||i==0||o.kalin)?700:400;S+=R(x,y,w,h,b?(o.hf||'#CFE3F5'):(i==0&&o.sol)||(j%2?'#fff':(o.alt||'#F6F8FA')),0,3);
   if(c=='✓')S+=g.tik(cx,cy+4,1.05);else if(c=='✗')S+=t.car(cx,cy,1);
   else if(c=='?')S+=R(cx-34,cy-28,68,56,'#fff',6,3,'stroke-dasharray="9 7"')+T(cx,cy+15,'?',40);
   else if(/^\[\d\]$/.test(c))S+=R(cx-58,cy-29,116,58,'#fff',8,4)+T(cx,cy+12,c[1],33);
   else if(typeof c=='string'){if(c)S+=blok(cx,cy,c,s,w-p,'middle',bold)}
   else if(c.yan)S+=G(x+56,cy,c.k||.72,c.i)+blok(x+108,cy,c.t,s,w-116,'start',bold);
   else S+=G(cx,y+54,c.k||.8,c.i)+(c.t?blok(cx,y+h-14-sar(c.t,s,w-p,700).length*s*.65,c.t,s,w-p,'middle',bold):'');
   x+=w});y+=h});
 S+=`<rect x="${x0}" y="${y1}" width="${W}" height="${y-y1}" fill="none" ${st(5)}/>`;let H=y+22+fr,B='';const bx=x0-fr,bw=W+2*fr;
 if(o.tem=='pano')B=R(bx-8,8,bw+16,H-16,C.kah,8,4)+R(bx+6,22,bw-12,H-44,'#E9CFA3',3,2.5)+[[bx+22,38],[bx+bw-22,38]].map(q=>O(...q,8,C.kir,2.5)).join('');
 if(o.tem=='tahta')B=R(bx-8,8,bw+16,H-16,C.kah,8,4)+R(bx+6,22,bw-12,H-44,'#2F6B4F',3,2.5);
 if(o.tem=='klip')B=R(bx-6,24,bw+12,H-32,'#B98B5E',14,4)+R(bx+10,40,bw-20,H-64,'#fff',4,2.5)+R(CW/2-70,8,140,34,'#B9BEC4',8,3)+O(CW/2,22,6,'#fff',2);
 if(o.tem=='defter')B=R(bx-6,24,bw+12,H-32,o.zf||'#FFFEF4',10,4)+g.spiral(bx+20,24,bw-40,Math.round(bw/52));
 if(o.tem=='kagit')B=R(bx-6,8,bw+12,H-16,o.zf||'#EAF3EA',16,4);
 return [CW,Math.ceil(H),B+S]}
// --- sütun grafiği: kutu:true → her birim kutu; adim → eksen yazısı; soru:[i]
function sutun(o){const n=o.k.length,W=o.W||900,xl=o.eksen===false||o.kutu?70:o.ek?150:110,xr=W-30,mx=o.mx,H=o.H||440,px=H/mx,yt=o.ik?126:96,yb=yt+H,s=o.s||30,a=(xr-xl)/n,bw=o.bw||Math.min(120,a*.6);const tw=gen(o.ad,36);let S=T(W/2+(o.ik?46:0),o.ik?74:56,o.ad,36)+(o.ik?G(W/2+46-tw/2-60,62,o.ikk||.8,o.ik):'');
 S+=R(xl,yt-6,xr-xl,H+6,o.zem||'#F7FAFC',0,0);const ad=o.kutu?1:o.adim;
 if(ad)for(let v=0;v<=mx+1e-6;v+=ad){const y=yb-v*px;S+=ln(`M${xl-(o.kutu?0:8)},${y}H${xr}`,1.8,'#BAC3CB')+(o.kutu?'':T(xl-16,y+10,v,28,'end','#222',400))}
 o.k.forEach((k,i)=>{const cx=xl+a*(i+.5),f=Array.isArray(o.f)?o.f[i]:o.f;if(o.soru?.includes(i))S+=T(cx,yb-H*.42,'?',96);
  else if(o.kutu)for(let j=0;j<o.v[i];j++)S+=R(cx-bw/2,yb-(j+1)*px,bw,px,f,0,3);else S+=R(cx-bw/2,yb-o.v[i]*px,bw,o.v[i]*px,f,0,3.5);
  if(o.deger)S+=T(cx,yb-o.v[i]*px-14,o.v[i],30);const l=sar(k,s,a-14);l.forEach((q,m)=>S+=T(cx,yb+42+m*s*1.25,q,s))});
 S+=ln(`M${xl},${yt-10}V${yb}H${xr}`,5);if(o.ek)S+=`<text transform="translate(40,${(yt+yb)/2}) rotate(-90)" font-size="28" text-anchor="middle" font-weight="700" fill="#222">${o.ek}</text>`;
 const nl=Math.max(...o.k.map(k=>sar(k,s,a-14).length));return[W,yb+56+(nl-1)*s*1.25+(o.kutu&&o.not?46:0),S+(o.kutu&&o.not?T(W/2,yb+52+nl*s*1.25,o.not,27,'middle','#222',400):'')]}
function cizgi(o){const W=900,xl=140,xr=860,yt=o.ik?126:96,H=o.H||480,yb=yt+H,X=v=>xl+(v-o.x0)/(o.x1-o.x0)*(xr-xl-10),Y=v=>yb-v/o.mx*(H-6);const tw=gen(o.ad,36);let S=T(W/2+(o.ik?46:0),o.ik?74:56,o.ad,36)+(o.ik?G(W/2+46-tw/2-62,62,o.ikk||.8,o.ik):'')+R(xl,yt,xr-xl,H,'#FAFCF7',0,0);
 for(let v=0;v<=o.mx;v+=o.ince)S+=ln(`M${xl},${Y(v)}H${xr}`,v%o.yaz?1.3:2,v%o.yaz?'#D3DAE0':'#AEB8C0')+(v%o.yaz?'':T(xl-14,Y(v)+10,v,28,'end','#222',400));
 o.xs.forEach(v=>{S+=ln(`M${X(v)},${yt}V${yb}`,1.8,'#AEB8C0')+T(X(v),yb+40,v,28,'middle','#222',400)});
 S+=ln(`M${xl},${yt-8}V${yb}H${xr+4}`,5)+ln('M'+o.n.map(([a,b])=>`${X(a)},${Y(b)}`).join('L'),5,o.c)+o.n.map(([a,b])=>O(X(a),Y(b),9,o.c,3)).join('');
 S+=T((xl+xr)/2,yb+82,o.xl,30)+`<text transform="translate(44,${(yt+yb)/2}) rotate(-90)" font-size="30" text-anchor="middle" font-weight="700" fill="#222">${o.yl}</text>`;return[W,yb+104,S]}
const ok=(x1,y1,x2,y2,w=6,c=K)=>{const a=Math.atan2(y2-y1,x2-x1),h=w*2.6,X=x2-h*.8*Math.cos(a),Y=y2-h*.8*Math.sin(a);return ln(`M${x1},${y1}L${X},${Y}`,w,c)+D(poly([[x2,y2],[x2-h*1.3*Math.cos(a-.45),y2-h*1.3*Math.sin(a-.45)],[x2-h*1.3*Math.cos(a+.45),y2-h*1.3*Math.sin(a+.45)]]),c,1,c)};
const etk=(cx,cy,t1,s=30,f='#fff',pd=18)=>{const w=gen(t1,s)+pd*2;return R(cx-w/2,cy-s*.85,w,s*1.7,f,8,3)+T(cx,cy+s*.36,t1,s)};
// çizgili defter: satırlar [metin,...] sarılır
function defter(x,y,w,o){const s=o.s||30,ar=o.ar||s*1.7,ls=[];o.t.forEach(q=>{const l=sar(q,s,w-(o.sol??80)-24,400);l.forEach((k,i)=>ls.push([k,q,i]))});const n=ls.length+(o.bas?1:0)+(o.ek??1),h=o.h||n*ar+34;let S=R(x,y,w,h,o.f||'#FFFEF6',8,3.5);for(let k=y+20+ar;k<y+h-6;k+=ar)S+=ln(`M${x+3},${k}H${x+w-3}`,1.8,'#B5D2EA');S+=ln(`M${x+(o.sol??80)-18},${y+2}V${y+h-2}`,2.5,'#E08A86');
 if(o.bas)S+=T(x+w/2+20,y+20+ar-10,o.bas,o.bs||s+5,'middle','#1d2b53');const yer=[];ls.forEach((q,i)=>{const yy=y+20+ar*(i+1+(o.bas?1:0))-10;yer.push([q[1],yy,gen(q[0],s,400)]);S+=T(x+(o.sol??80),yy,q[0],s,'start','#1d2b53',400)});return{S:S+(o.sp?g.spiral(x+16,y,w-32,Math.round(w/52)):''),h,yer}}
const kon=(x,y,w,h,uc,f='#fff')=>{const[ux,uy,bx]=uc;const ust=uy<y;return D(ust?`M${x+22},${y}H${bx-18}L${ux},${uy}L${bx+18},${y}H${x+w-22}Q${x+w},${y} ${x+w},${y+22}V${y+h-22}Q${x+w},${y+h} ${x+w-22},${y+h}H${x+22}Q${x},${y+h} ${x},${y+h-22}V${y+22}Q${x},${y} ${x+22},${y}Z`:`M${x+22},${y}H${x+w-22}Q${x+w},${y} ${x+w},${y+22}V${y+h-22}Q${x+w},${y+h} ${x+w-22},${y+h}H${bx+18}L${ux},${uy}L${bx-18},${y+h}H${x+22}Q${x},${y+h} ${x},${y+h-22}V${y+22}Q${x},${y} ${x+22},${y}Z`,f,3.5)};
const calis=(kod,f)=>g.basla(async()=>{await t.hazirla();for(const[k,c]of Object.entries(f()))await g.uret(k,c)});
module.exports={...g,A,N2:t.N,gen,sar,blok,tablo,sutun,cizgi,ok,etk,defter,kon,calis,car:t.car};
