const X=require('./p.js');const{P,Q,A,go,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,bt,kis,bone,gozlukY,fon}=X;const L={};
require('./s1.js');require('./s4.js');
const perde=(w,h,c,o)=>R(0,0,w,h,c,0,0,`opacity="${o}"`);
L['HB.3.2.1_O02_y']=()=>{const h=640;let q=A.duvar(900,h,390,'#DCEFF5','#CFD9DD',{desen:'karo',ah:150,zemin:'karo'})+A.pencere(60,60,150,170,{dis:'yaz'})+ln('M330,0V56L250,96',11)+ln('M330,0V56L250,96',6,'#C3CAD0')+S('M206,84H296L280,130H222Z','#F7FAFB')+E(251,130,30,7,'#FBE28A',2.4);
 q+=A.dolap(800,398,170,130,'#EFD9A7')+RS(706,262,188,12,'#8D949B',2);
 // koltuk
 q+=go(230,600,130,10)+RS(200,520,56,70,'#9AA3AA',3)+RS(150,586,160,16,'#7F8990',5)+S('M96,214C104,196 168,196 176,214L186,330C230,330 250,420 316,452L372,460L366,502L300,506C230,500 130,500 112,470Z','#5AB0B0',-6,-6)+S('M100,212C98,180 172,180 172,212L168,268H106Z','#7CC7C5',-4,-4);
 const a={x:222,y:592,s:1.06,durus:'oturYan',otur:112,yon:1,eg:-10,stil:'kuyruk',sac:'#7B4B2C',giysi:'#F5C842',altR:'#5F6FA8',yuz:'nefes',goz:'acik',don:.6,yakin:{hedef:[180,300],el:'normal',aci:165}};
 q+=kisi(a);
 const d={x:760,y:656,s:.98,yas:'yetiskin',stil:'topuz',sac:'#3b2a20',giysi:'#8FC3DE',palto:'#fff',altR:'#4A5F86',yuz:'mutlu',don:-.6,ly:.3,sol:{hedef:[640,440],el:'tut',aci:70},sag:{}};
 const p=parcalar(d);q+=p.arka+p.govde+p.bas;
 // ayna
 const mx=500,my=310,r=134;q+=ln(`M${mx+92},${my+92}L650,448`,22)+ln(`M${mx+92},${my+92}L650,448`,16,'#D94B45')+O(mx,my,r+12,'#D94B45')+O(mx,my,r,'#DDEFF7')+clip(el(mx,my,r,r),`<g transform="translate(${mx},${my})">`+E(0,6,104,74,'#C9584F',3)+D('M-104,2C-96,-86 96,-86 104,2C70,-26 -70,-26 -104,2Z','#E58F86',2)+D('M-104,10C-94,92 94,92 104,10C70,40 -70,40 -104,10Z','#E58F86',2)+E(0,34,44,18,'#D9736B',2)
  +[[-78,-14,20,26],[-56,-24,22,30],[-32,-31,24,34],[-6,-34,26,37],[20,-34,26,37],[45,-30,23,33],[68,-22,20,28]].map(([x,y,w,hh])=>S(rr(x-8,y,w,hh,7),'#fff',-2,-2,2)).join('')
  +[[-74,14,20,24],[-52,24,22,26],[-28,30,24,27],[-3,32,24,27],[22,30,24,27],[46,24,22,26],[68,13,20,24]].map(([x,y,w,hh],i)=>S(rr(x-8,y,w,hh,7),'#fff',-2,-2,2)+(i==5?S(`M${x-4},${y+8}C${x-4},${y} ${x+12},${y-1} ${x+11},${y+8}C${x+14},${y+16} ${x+2},${y+21} ${x-2},${y+16}C${x-6},${y+14} ${x-6},${y+11} ${x-4},${y+8}Z`,'#5A3A22',-1,-1,1.8):'')).join('')+'</g>')+D(el(mx,my,r,r))+ln(`M${mx-104},${my-60}Q${mx-84},${my-92} ${mx-52},${my-110}`,5,'#fff')+p.kol;return[900,h,q]};
L['HB.3.2.1_O08_y']=()=>{const h=650;let q=R(0,0,900,h,'#E9E3D6',0,0)+ln('M0,300H900M0,420H900M0,560H900M120,240L-40,650M320,240L260,650M560,240L620,650M780,240L940,650',1.8,'#CFC7B6');
 const rf=(x,w,t)=>RS(x,-10,w,262,'#9AA7B2',2)+[0,1,2].map(i=>R(x+10,0+i*84,w-20,74,'#6E7B86',0,2)+[...Array(Math.floor((w-30)/34))].map((_,j)=>{const c=['#D94B45','#4F8FCB','#F5C842','#6BAF5B','#9A78BE','#EE8F3F'][(j*2+i+t)%6],a=x+18+j*34,b=74+i*84;return (i+t)%2?RS(a,b-52,26,52,c,3,-3,0,2)+R(a+4,b-36,18,14,'#fff',2,1.4):S(`M${a+4},${b-54}H${a+22}V${b-46}Q${a+27},${b-42} ${a+27},${b-34}V${b}H${a-1}V${b-34}Q${a-1},${b-42} ${a+4},${b-46}Z`,c,-3,0,2)}).join('')+RS(x+4,72+i*84,w-8,10,'#C3CAD0',1,0,0,2)).join('');
 q+=rf(-10,240,0)+rf(670,240,1)+rf(236,428,2);
 const g={x:318,y:524,s:.94,stil:'at',sac:'#7B4B2C',giysi:'#D9728A',yuz:'normal',ly:.8,don:.4,sol:{hedef:[270,318],el:'kavra'},sag:{hedef:[364,318],el:'kavra'}},b={x:560,y:640,s:.9,yas:'yetiskin',stil:'kisa',sac:'#2F2723',giysi:'#4F8FCB',yaka:'gomlek',yuz:'normal',ly:.8,don:-.3,sol:{hedef:[500,318],el:'kavra'},sag:{hedef:[632,318],el:'kavra'}};
 const p=parcalar(b),r=parcalar(g);q+=p.arka+p.govde+p.bas+r.arka+r.govde+r.bas;
 // araba (üstten açılı): arka kenar y=340, ön kenar y=560
 q+=E(450,632,300,14,'#000',0,'opacity=".16"')+ln('M250,324H652',17)+ln('M250,324H652',11,'#D94B45');
 const arka=[[256,346],[644,346]],on=[[168,520],[732,520]],aa=[[290,430],[610,430]],oo=[[222,592],[678,592]];
 q+=D(`M${arka[0]}L${arka[1]}L${on[1]}L${on[0]}Z`,'#D5DADF')+D(`M${arka[0]}L${arka[1]}L616,400L284,400Z`,'#B9C2C9',2.4)+D(`M${arka[0]}L284,400L214,518L${on[0]}Z`,'#C6CED4',2.4)+D(`M${arka[1]}L616,400L686,518L${on[1]}Z`,'#A9B4BC',2.4)+D('M284,400H616L686,518H214Z','#EDF1F4',2.4);
 let tel='';for(let i=1;i<12;i++){const t=i/12;tel+=`M${256+388*t},346L${284+332*t},400L${214+472*t},518`}for(const t of[.25,.5,.75])tel+=`M${284-70*t},${400+118*t}H${616+70*t}M${256+28*t},${346+54*t}H${644-28*t}`;q+=ln(tel,1.5,'#9AA6AE');
 // ürünler
 const sut=G(300,506,1.1,go(0,2,34,8)+S('M-14,-128H14V-104C28,-92 30,-84 30,-72V-6Q30,2 20,2H-20Q-30,2 -30,-6V-72C-30,-84 -28,-92 -14,-104Z','#FDFDFD',-7,0)+ln('M-30,-74Q0,-66 30,-74',2,'#B8CAD6')+RS(-17,-140,34,14,'#4F8FCB',3)+ln('M-18,-62V-14',4,'#DDE8EF'));
 const isp=G(404,500,1.1,go(0,4,46,9)+[[-26,-24],[24,20],[-12,-10],[12,8],[0,0]].map(([a,x])=>rot(a,S('M-4,-20C-30,-34 -32,-74 -10,-96C-4,-104 4,-104 10,-96C32,-74 30,-34 4,-20Z','#4C9A45',-4,-3)+ln('M0,-20V-88M0,-42l-14,-14M0,-42l14,-14M0,-62l-12,-13M0,-62l12,-13',2.2,'#2F6E2D'),x,0)).join('')+S('M-16,-26C-10,-10 -14,0 -20,8H20C14,0 10,-10 16,-26Z','#A6D28A',-3,0)+R(-16,-22,32,9,'#D94B45',3,2.2));
 const cv=(x,y,a)=>rot(a,D('M-14,2C-14,-10 12,-12 15,-2C14,8 -8,12 -14,2Z','#F8DC7A',2)+ln('M-7,1Q2,-5 9,-2',1.6,'#C99A3C'),x,y);
 const cips=G(508,508,1.1,go(0,2,46,9)+S('M-44,-116L-34,-122L-24,-116L-12,-122L0,-116L12,-122L24,-116L34,-122L44,-116C36,-80 38,-40 46,2L34,-3L22,2L11,-3L0,2L-11,-3L-22,2L-34,-3L-46,2C-38,-40 -36,-80 -44,-116Z','#EE7F2B',-7,-2)+E(0,-58,31,34,'#FFF1C9',2.4)+cv(-10,-74,-20)+cv(11,-62,30)+cv(-10,-50,10)+cv(8,-40,-24)+ln('M-42,-106H42M-42,-12H42',2,'#B85A16'));
 const gaz=G(606,508,1.12,go(0,2,32,8)+S('M-9,-146H9V-126C24,-112 27,-100 27,-88C27,-76 22,-70 22,-60C22,-50 28,-44 28,-32V-6Q28,2 18,2H-18Q-28,2 -28,-6V-32C-28,-44 -22,-50 -22,-60C-22,-70 -27,-76 -27,-88C-27,-100 -24,-112 -9,-126Z','#5B2E1E',-6,0)+D('M-24,-100C-20,-114 -9,-122 -9,-128H9C9,-122 20,-114 24,-100Z','#E9DDD4',2)+RS(-12,-160,24,15,'#D94B45',3)+R(-27,-90,54,30,'#D94B45',0,2.2)+[[-10,-36],[6,-24],[12,-44],[-8,-14],[2,-48],[-14,-52]].map(([a,b])=>O(a,b,2.8,'#C79A84',1)).join('')+ln('M-16,-36V-12',3,'#8E5A48'));
 q+=sut+isp+cips+gaz;
 // ön yüz
 q+=D('M168,520H732L700,604H200Z','#C6CED4')+ln([...Array(15)].map((_,i)=>`M${168+i*40.3},520L${200+i*35.7},604`).join('')+'M178,548H722M188,576H712',2,'#7F8990')+ln('M256,346L168,520H732L644,346Z',11)+ln('M256,346L168,520H732L644,346Z',6,'#D94B45')+[[214,618],[686,618]].map(([x,y])=>O(x,y,17,'#3b4248')+O(x,y,6,'#C9CDD1',2)).join('')+p.kol+r.kol;return[900,h,q]};
L['HB.3.2.1_O09_y']=()=>{const h=640;let q=A.duvar(900,h,390,'#C5B7E0','#9A7350',{desen:'nokta'})+A.pencere(640,80,170,190,{dis:'gece',perde:'#4F6FA0'})+A.resim(120,110,120,96,P.tr(0,0,P.top(26)),'#4F8FCB');
 q+=D('M390,70L250,390H650L510,70Z','#FFF3B8',0,K,'opacity=".6"')+ln('M450,0V34',6)+S('M390,72C392,44 416,32 450,32C484,32 508,44 510,72Z','#F2A93B',-5,-3)+E(450,72,60,11,'#FFF6CF')+O(450,82,13,'#FFF1A0',2.4)+ln('M370,96l-30,18M530,96l30,18M400,120l-16,30M500,120l16,30M450,124v32',5,'#F5C842');
 q+=RS(736,420,120,110,'#A9713A',3)+RS(728,408,136,14,'#C98F52',3)+O(796,474,5,'#F5C842',1.8)+G(796,408,1.25,S('M-20,-62H20L15,0H-15Z','#EAF4F8',-3,0)+D('M-18,-50H18L14.6,-2H-14.6Z','#5B2E1E',0)+D('M-20,-62H20L15,0H-15Z')+[[-8,-14],[5,-22],[-4,-32],[8,-40],[0,-8],[-9,-43]].map(([a,b])=>O(a,b,2.5,'#C79A84',.8)).join('')+ln('M6,-46L18,-84',4,'#D94B45')+[[-5,-54],[4,-56],[10,-53]].map(([a,b])=>O(a,b,3,'#E9DDD4',1.2)).join(''));
 const o={x:420,y:590,s:1.14,stil:'kivir',sac:'#2F2723',giysi:'#4F8FCB',yaka:'gomlek',yakaR:'#8FC3EE',yuz:'normal',goz:'acik',bakis:[420,400],yakin:{hedef:[352,404],el:'tut',aci:-40,nesne:rot(14,`<g transform="skewX(-14)">${RS(-14,-84,84,104,'#3b4248',7)+R(-6,-76,68,88,'#DFF5FF',3,2)+O(28,-34,14,'#F5C842',2)+R(4,-8,48,10,'#8CC56C',2,1.6)}</g>`)},uzak:{hedef:[372,406],el:'tut'}};
 // yatakta otur; tableti sonra koy
 q+=Q.yatakta(o,{gorunum:'otur',battaniye:'#D9728A'})+bt({...o,x:257,y:494.2,durus:'uzunOtur',eg:-14,yon:1},ln('M0,18Q7,24 14,18M35,18Q41,24 47,17',3,'#8A6FA0'));q+=go(640,604,46,7)+S('M600,600V536C600,506 680,506 680,536V600Q640,608 600,600Z','#4F9A8E',-6,-4)+ln('M622,514Q640,492 658,514',6)+S('M610,560H670V592Q640,598 610,592Z','#6FBBAF',-3,-2)+ln('M606,540Q640,552 674,540',2.6)+R(634,542,12,12,'#F5C842',2,2);
 return[900,h,q]};
const yatanKonum=0;
L['HB.3.2.1_O11_y']=()=>{const h=640;let q=A.duvar(900,h,400,'#FCE2CC','#B98A5C',{desen:'cizgi'});
 // açık kapı boşluğu
 q+=R(220,20,470,470,'#fff',2)+clip(rr(240,40,430,440,1),R(240,40,430,450,'#AEBBC6',0,0)+A.bulut(320,80,.9,'#8E9AA5')+A.bulut(560,70,1,'#8E9AA5')+A.apart(236,330,150,3,2,{f:'#C9B7A0',kh:60})+A.apart(520,330,170,3,3,{f:'#B4BFCB',kh:66})+R(230,330,450,160,'#9CA3A8',0,2.4)
  +[[300,'#D9728A','uzun','#5b3a24','#D94B45'],[600,'#5FA552','kisa','#2F2723','#4F6FA0']].map(([x,c,st,sc,u],i)=>kisi({x,y:432,s:.42,yas:'yetiskin',durus:'yuru',yon:i?-1:1,stil:st,sac:sc,giysi:c,palto:c,ayakTip:'bot',yuz:'normal',yakin:{hedef:[x+(i?-22:22),282],el:'tut',aci:180}})+ln(`M${x+(i?-22:22)},290V184`,4)+S(`M${x+(i?-22:22)-58},212C${x+(i?-22:22)-50},150 ${x+(i?-22:22)+50},150 ${x+(i?-22:22)+58},212Q${x+(i?-22:22)+40},200 ${x+(i?-22:22)+20},212Q${x+(i?-22:22)},200 ${x+(i?-22:22)-20},212Q${x+(i?-22:22)-40},200 ${x+(i?-22:22)-58},212Z`,u)).join('')+`<g transform="translate(240,30)">${P.yagmur(430,460,80,5)}</g>`)+D(rr(240,40,430,440,1));
 q+=S('M670,40L820,96V600L670,480Z','#8E5A34',-6,0)+O(798,360,8,'#F5C842',2.4)+D('M690,90L796,128V280L690,250ZM690,290L796,326V520L690,440Z','none',2.4);
 q+=RS(60,150,120,14,'#A8733F',3)+[84,120,156].map((x,i)=>ln(`M${x},162v10`,5)+(i==1?'':S(`M${x-22},180C${x-14},168 ${x+14},168 ${x+22},180L${x+18},270H${x-18}Z`,i?'#F5C842':'#6BAF5B'))).join('');
 q+=D('M270,540H630L680,620H220Z','#7B6B5A')+D('M290,550H610L648,610H252Z','#A08E78',2);
 q+=S('M330,592C350,570 560,568 590,590C610,606 560,622 460,622C360,622 310,608 330,592Z','#8FC3DE',0,-3,2.2);
 const o={x:450,y:600,s:1.12,stil:'uzun',sac:'#3b2a20',giysi:'#D9728A',kol:'kisa',alt:'elbise',canta:'#4F6FA0',yuz:'zor',don:0,ayakkabi:'#F1F3F5',sol:{_e:[-52,62],_u:[30,52],el:'kavra'},sag:{_e:[52,64],_u:[-30,72],el:'kavra'}};
 q+=kisi(o)+bt(o,ln('M-20,-28C-24,-10 -26,-4 -24,6M22,-28C26,-14 24,-6 27,8M-4,-34C-6,-24 -2,-18 -4,-12',3.4,'#3b2a20'));
 q+=[[384,180],[520,196],[376,330],[528,350],[398,470],[508,480],[430,506],[474,512],[392,250],[516,262]].map(([x,y])=>P.damla(x,y,1.25,'#8CCBEE')).join('')+ln('M340,290q-10,8 0,16t0,16M562,290q10,8 0,16t0,16M330,380q-10,8 0,16M572,380q10,8 0,16',3.6,'#7B8894');return[900,h,q]};
L['HB.3.2.1_O12_y']=()=>{const h=640;let q=A.duvar(900,h,390,'#E1EFD9','#C99560',{desen:'cizgi'});
 q+=A.pen(560,50,270,240,(()=>{const g=P.tr(560,50,R(0,0,270,240,'#CDEBFA',0,0)+A.gunes(44,40,20)+D('M0,150Q130,128 270,146V240H0Z','#A5D286',2)+A.agac(236,170,.6)+kisi({x:70,y:222,s:.36,govde:'yan',yon:1,stil:'at',sac:'#7B4B2C',giysi:'#D94B45',yuz:'guler',yakin:{hedef:[104,116],el:'tut',aci:200}})+kisi({x:204,y:222,s:.36,govde:'yan',yon:-1,stil:'kisa',giysi:'#4F8FCB',yuz:'guler',yakin:{hedef:[170,116],el:'tut',aci:160}})+[[104,114,24],[170,114,-24]].map(([a,b,r])=>rot(r,ln('M0,0V-18',3)+E(0,-30,9,12,'#fff',2)+ln('M-6,-30H6M0,-40V-20',1),a,b)).join('')+rot(-60,D('M-4,0L-8,-13H8L4,0Z','#fff',1.6)+O(0,2,4,'#D94B45',1.4),140,68));return g})(),{bol:0,perde:'#F2A93B',cam:0});
 q+=RS(80,80,150,14,'#A8733F',2)+A.kitap(92,80,120,54,4);
 const o={x:240,y:626,s:1.16,durus:'oturYan',otur:92,yon:1,eg:14,kivrim:12,stil:'kisa',giysi:'#A9B4BE',altR:'#4A5F86',yuz:'yorgun',goz:'acik',don:.55,ly:.4,uzak:{gizle:1}};
 q+=A.sanYan(236,626,1.14,'#4F8FCB',1);const p=parcalar(o);
 q+=p.arka+p.govde+p.bas+bt(o,E(26,5,6,2,'#D94B45',0)+S('M-16,-22a15,12 0 1 0 28,0a15,12 0 1 0 -28,0Z','#DDEFF7',-2,-2,2.6)+S('M17,-22a15,12 0 1 0 28,0a15,12 0 1 0 -28,0Z','#DDEFF7',-2,-2,2.6)+ln('M12,-22H17M-16,-22L-40,-16',3.4)+ln('M5,-2l-5,-4M4,3l-7,-1M5,9l-6,2',2,'#D94B45'));
 // kollar elle
 const n=Q.nokta(o),b=n.bas;
 return[900,h,q+`<!--k-->`+(()=>{const kol=parcalar({...o,uzak:{gizle:1},yakin:{hedef:[b[0]-40,b[1]+56],el:'kavra',aci:150,ters:1}}).kol;const ek=parcalar({...o,yakin:{gizle:1},uzak:{hedef:[b[0]+44,b[1]+18],el:'tut',aci:160,kat:'on'}}).kol;return ek+kol})()
 +A.masa(620,420,520,80,120,'#D9A265')+go(640,470,90,8)+RS(612,430,60,34,'#59626B',2)+RS(580,456,124,12,'#59626B',4)+RS(494,250,292,188,'#3b4248',8)+R(508,264,264,160,'#CDEBFA',2,2)+D('M508,392H772V424H508Z','#8CC56C',2)+P.tr(560,370,P.top(20))+P.tr(640,310,P.top(20,'#4F8FCB'))+P.tr(716,370,P.top(20,'#F2A93B'))+ln('M580,356Q606,300 624,304M656,316Q690,330 704,354',2.6,'#7B8894')+[[540,300,'#5FA552'],[600,290,'#F5C842'],[700,290,'#9A78BE'],[745,316,'#D94B45']].map(([a,b2,c])=>O(a,b2,10,c,2)).join('')+D('M400,470H520L528,494H392Z','#C9CDD1',2.4)+ln('M404,478H520M400,486H524',2)+ES(572,486,15,9,'#59626B',-2,-2,2.2)]};
L['HB.3.2.1_O14_y']=()=>P.pan([(w,h)=>{let q=fon(A.sinif({w:640,h,duzen:3,renk:'krem',zy:280}),0);const s=.8,a={x:58,y:h-22,s,durus:'otur',otur:94,stil:'kisa',giysi:'#4F8FCB',yuz:'normal',goz:'kapa',don:.4,dirsek:'asagi',sag:{hedef:[102,h-206],el:'tut',aci:100},sol:{hedef:[36,h-124],el:'normal'}},b={x:160,y:h-22,s,durus:'otur',otur:94,stil:'kivir',giysi:'#F5C842',yuz:'guler',don:-.6,sol:{hedef:[128,h-196],el:'avuc'},sag:{hedef:[186,h-124],el:'normal'}};
  const sis=rot(-62,G(0,0,.82,P.pet(1,1)),104,h-220);const p=parcalar(a),r=parcalar(b);return q+p.arka+p.govde+p.bas+r.arka+r.govde+r.bas+A.masa(w/2,h-150,w+20,60,100,'#DDB074')+sis+p.kol+r.kol},
 (w,h)=>{let q=A.duvar(w,h,280,'#DCEFF5','#C9D6DC',{desen:'karo',ah:280,zemin:'karo'})+P.lavabo(148,h-46,.92,{});const o={x:58,y:h-24,s:.86,govde:'yan',yon:1,stil:'orgu',sac:'#7B4B2C',giysi:'#D9728A',alt:'etek',altR:'#5F6FA8',yuz:'mutlu',ly:.6,yakin:{hedef:[142,h-242],el:'normal',aci:-80},uzak:{hedef:[156,h-240],el:'normal',aci:-80,kat:'on'}};
  return q+kisi(o)+[[134,-250,9],[148,-256,10],[160,-248,9],[142,-240,8],[156,-236,8],[170,-240,7],[128,-238,7]].map(([a,b,r])=>ES(a,h+b,r,r,'#fff',-2,-2,1.8)).join('')+O(176,h-268,5,'#EAF6FB',1.6)+O(120,h-262,4,'#EAF6FB',1.6)},
 (w,h)=>{let q=fon(A.koridor({w:640,h,duzen:1,zy:280,renk:'yesil'}),30);const o={x:w/2-4,y:h-24,s:.9,stil:'dik',giysi:'#EE8F3F',altR:'#4A5F86',yuz:'zor',goz:'sik',egBas:10,don:.3,ly:.7,sol:{}};const n=Q.nokta({...o});const p=parcalar({...o,sag:{gizle:1}}),om=n.omuzSag,ag=[n.agiz[0]+6,n.agiz[1]+8];
  const e=[ag[0]+4,ag[1]+14],bi=[om[0]-46,om[1]-4+18];
  return q+p.arka+p.govde+p.bas+p.kol+limb([[om[0]-2,om[1]+4],[om[0]+18,om[1]-22],[ag[0]+2,ag[1]+6],[ag[0]-40,ag[1]+34]],22,'#EE8F3F')+ln(`M${ag[0]+8},${ag[1]-2}q10,4 14,14`,2.2,koy('#EE8F3F',.6))+`<g transform="translate(${ag[0]-40},${ag[1]+34}) rotate(52)">${Q.D('M-9,-5C-14,2 -14,16 -7,20C0,24 11,22 13,14C15,6 13,0 9,-5Z',Q.TEN,2.4)+ln('M-12,5q8,-4 13,0M-13,11q8,-3 14,1',1.8,'#B97E55')}</g>`+ln(`M${n.bas[0]-56},${n.bas[1]-16}l-14,-6M${n.bas[0]-58},${n.bas[1]+6}l-16,0M${n.bas[0]+58},${n.bas[1]-20}l14,-8`,3.4,'#7B8894')},
 (w,h)=>{let q=fon(A.sinif({w:640,h,duzen:2,renk:'mavi',zy:280}),300)+A.sira(170,h-90,130,96);const o={x:78,y:h-24,s:.88,stil:'uzun',sac:'#F0CF78',kas:'#B98A3C',giysi:'#9A78BE',altR:'#5F6FA8',yuz:'yorgun',don:.2,sag:{hedef:[156,h-196],el:'acik',aci:-30}};
  const mn=(x,y,k)=>G(x,y,k,S('M-24,2L-18,-14L-6,-10L2,-20L12,-10L24,-12L20,4L26,14L8,12L-4,18L-12,10L-26,14Z','#fff',-3,-3,2.2)+ln('M-10,-4L4,4M8,-6L2,8',1.6,'#A9B4BC'));
  return q+kisi(o)+bt(o,ES(3,18,8.5,7,'#E5564C',-1,-1,1.8))+mn(160,h-120,.95)+ln(`M150,${h-168}v18M168,${h-170}v18`,2.6,'#7B8894')}],{h:460});
L['HB.3.2.1_T03_y']=()=>{const h=640;let q=A.duvar(900,h,390,'#FBEBCB','#B98A5C',{desen:'lambri',ah:100});
 q+=RS(330,30,240,366,'#8E5A34',2)+clip(rr(350,50,200,330,1),A.dis(350,50,200,330,'kar'))+D('M350,50H550V380H350Z')+ln('M450,50V380',10)+ln('M450,50V380',5,'#8E5A34')+O(434,220,5,'#F5C842',2)+O(466,220,5,'#F5C842',2)+RS(40,110,200,14,'#A8733F',3)+[80,140,200].map((x,i)=>ln(`M${x},122v12q0,8 8,8`,4)).join('')+A.resim(670,100,140,110,A.cam(-26,40,.4)+A.cam(26,44,.45),'#4F8FCB');
 q+=D('M300,440H600L640,500H260Z','#7B6B5A');
 const y=610,s=1.04;q+=kisi({x:160,y,s,stil:'kisa',bere2:'#4F6FA0',pon:'#fff',giysi:'#4F8FCB',palto:'#4F8FCB',altR:'#5B6670',ayakTip:'terlik',ayakkabi:'#F5C842',yuz:'mutlu'});
 q+=kisi({x:450,y,s,stil:'uzun',sac:'#7B4B2C',bere2:'#F5C842',pon:'#D94B45',giysi:'#D94B45',palto:'#D94B45',atki:'#F5C842',eldiven:'#5FA552',altR:'#4A5F86',ayakTip:'bot',ayakkabi:'#7B4B2C',yuz:'guler'});
 q+=kisi({x:740,y,s,stil:'dik',sac:'#3b2a20',giysi:'#5FA552',altR:'#6A5A4E',ayakTip:'bot',ayakkabi:'#59626B',yuz:'mutlu'});return[900,h,q]};
L['HB.3.2.1_T05_y']=()=>{const h=640;let q=A.duvar(900,h,390,'#DCEBF5','#C99560',{desen:'nokta'})+A.pencere(560,60,190,190,{dis:'aksam',perde:'#D9728A'})+RS(90,120,190,14,'#A8733F',2)+A.kitap(104,120,100,56,5)+G(246,120,.5,P.ayi());
 q+=A.sanYan(286,620,1.24,'#B97F48',1);
 const o={x:330,y:622,s:1.14,durus:'oturYan',otur:94,yon:1,eg:40,kivrim:30,bas:'yan',stil:'orgu',sac:'#7B4B2C',giysi:'#9A78BE',altR:'#4A5F86',yuz:'normal',goz:'asagi',don:.8,ly:.8,basKay:[6,14],egBas:2,yakin:{hedef:[476,452],el:'normal',aci:-70},uzak:{kat:'on',hedef:[572,424],el:'tut',aci:-20,nesne:rot(34,G(0,0,1,D('M-4.5,-44H4.5V22L0,34L-4.5,22Z','#D94B45',2)+D('M-4.5,22L0,34L4.5,22Z','#F3D9B1',1.6)))}};
 const pu=parcalar({...o,yakin:{gizle:1}});const p=parcalar({...o,uzak:{gizle:1}});q+=p.arka+p.govde;
 q+=A.masa(640,420,440,70,136,'#D9A265')+P.defter(586,458,1.05,{c:'#4F8FCB',n:0});
 q+=D('M810,300L560,440L700,470Z','#FFF3B8',0,K,'opacity=".55"')+RS(780,440,80,14,'#59626B',5)+ln('M820,440L850,350L790,290',11)+ln('M820,440L850,350L790,290',6,'#C9CDD1')+O(850,350,7,'#C9CDD1',2.4)+rot(40,S('M-20,-30H20L42,24H-42Z','#D94B45',-5,0)+E(0,24,42,9,'#FFF1A0',2.4),780,296);
 return[900,h,q+pu.kol+p.bas+p.kol]};
P.uzum=(k=1)=>G(0,0,k,ln('M0,-30V-48M0,-40l10,-8',4.5,'#8A6A3C')+S('M2,-38C14,-58 34,-52 40,-40C30,-28 14,-28 2,-38Z','#6DB35A',-2,-2,2)+[[-24,-22],[-8,-26],[8,-26],[24,-22],[-17,-8],[0,-10],[17,-8],[-10,6],[8,6],[-1,20]].map(([a,b])=>ES(a,b,11,11,'#8E5BA6',-2.5,-2.5,2)+O(a-3,b-4,2,'#D9BFE5',0)).join(''));
L['HB.3.2.1_T08_y']=()=>{const h=640,zy=440;let q=A.duvar(900,h,zy,'#FFF1BF','#C9B79A',{desen:'karo',ah:270,zemin:'karo'})+[0,1].map(i=>A.dolap(20+i*120,150,116,120,'#9CC4D8')).join('')+[0,1].map(i=>A.dolap(650+i*120,150,116,120,'#9CC4D8')).join('')+A.pencere(370,46,170,150,{dis:'yaz',perde:'#EE8F3F'});
 q+=RS(-10,316,920,150,'#9CC4D8',0)+ln([...Array(7)].map((_,i)=>`M${i*130+60},330V460`).join(''))+[...Array(7)].map((_,i)=>O(i*130+44,380,4.5,'#59626B',1.8)).join('')+RS(-10,300,920,20,'#8D949B',2);
 // lavabo önde, ortada
 const mz=RS(330,420,250,210,'#9CC4D8',2)+ln('M455,470V630')+O(440,540,5,'#59626B',2)+O(470,540,5,'#59626B',2)+D('M344,380H566L590,430H320Z','#8D949B')+D('M320,430H590V448H320Z','#737B82')+D('M384,390H530L546,422H368Z','#C3CAD0')+D('M396,396H520L532,418H382Z','#8A949C',2);
 const mus=S('M578,392V318Q578,284 540,284H500Q466,284 466,308H484Q484,300 500,300H540Q560,300 560,318V392Z','#C3CAD0',-3,-2)+RS(564,322,32,9,'#D94B45',4,0,0);
 const b={x:416,y:612,s:1.02,stil:'at',sac:'#7B4B2C',giysi:'#F5C842',kol:'kisa',yuz:'mutlu',ly:.6,don:.3,sol:{hedef:[412,372],el:'kavra',aci:-50},sag:{hedef:[536,372],el:'kavra',aci:40}};
 const p=parcalar(b);const sz=P.tr(475,364,P.uzum(1.0))+S('M420,372H530C526,408 504,418 475,418C446,418 424,408 420,372Z','#C3CAD0',-4,-2)+[...Array(10)].map((_,i)=>O(444+(i%5)*15,384+(i>4?12:0),2.2,'#59626B',0)).join('')+ln('M412,372H538',8)+ln('M412,372H538',4,'#E6EAED');
 const su=ln('M475,310V338',11,'#8CCBEE')+ln('M469,312V336M481,312V336',2,'#4F9CC8')+ln('M455,338q-12,4 -16,16M495,338q12,4 16,16M462,420v10M476,422v10M490,420v8',3.4,'#5FA9D8');
 // sol: bezle silen
 const a={x:158,y:610,s:1.02,stil:'kisa',giysi:'#4F8FCB',kol:'kisa',altR:'#6A5A4E',yuz:'normal',ly:.6,don:.2,sol:{hedef:[128,392],el:'tut',aci:-60},sag:{hedef:[202,398],el:'normal',aci:60}};
 const bez=S('M176,370C200,360 226,372 236,392C250,420 240,446 246,462C226,472 214,456 200,466C190,440 176,430 170,408Z','#fff',-4,-4,2.4,'#DDE3E7')+ln('M184,384q30,4 48,30M182,400q26,6 50,40',3,'#D94B45');
 const c={x:740,y:610,s:1.02,stil:'kivir',giysi:'#D94B45',kol:'kisa',altR:'#4A5F86',yuz:'guler',don:-.1,ly:.3,dirsek:'asagi',sol:{hedef:[708,420],el:'kavra',aci:-60},sag:{hedef:[758,298],el:'tut',aci:140}};
 const tr=S('M704,354L716,362L728,354L740,362L752,354L764,362L776,354L788,362L796,354L800,470H700Z','#C99A62',-7,0)+ln('M724,364L722,466',2,'#A97C48')+P.tr(752,350,G(0,0,.62,P.uzum()));
 return[900,h,q+p.arka+p.govde+p.bas+mz+sz+mus+su+p.kol+kis(a,{orta:P.tr(158,404,P.uzum(1.05))+bez})+kis(c,{orta:P.tr(740,356,P.uzum(.8))+tr})+ES(750,288,8,8,'#8E5BA6',-2,-2,2)]};
L['HB.3.2.1_T12_y']=()=>{const h=640;let q=A.duvar(900,h,390,'#FBEBCB','#C99560',{desen:'lambri',ah:90,zemin:'karo'})+A.pencere(420,60,150,170,{dis:'yaz'})+A.pencere(660,60,150,170,{dis:'yaz'});
 q+=S('M20,70L250,110V330L20,384Z','#A8733F',0,0)+D('M32,86L238,121V320L32,366Z','#3F7D63')+G(120,224,1.25,`<g transform="skewY(6)">${[0,60,120,180,240,300].map(a=>rot(a,E(0,-22,11,15,'none',4,''),0,-22)).join('').replace(/#3b3b3b/g,'#fff')+O(0,-22,9,'none',4).replace(/#3b3b3b/,'#fff')+ln('M0,14V74M0,50Q-24,46 -28,28Q-6,28 0,50M0,60Q22,56 28,38Q8,38 0,60',4,'#fff')}</g>`);
 q+=kisi({x:262,y:520,s:.82,yas:'yetiskin',govde:'yan',yon:-1,stil:'uzun',sac:'#3b2a20',giysi:'#5AA6A6',alt:'etek',altR:'#4B5468',yuz:'mutlu',yakin:{hedef:[176,250],el:'tut',aci:100,nesne:rot(60,RS(-3,-18,6,20,'#fff',1,0,0,1.8))}});
 const sr=(x,y,k)=>G(x,y,k,RS(-6,-114,110,14,'#DDB074',2)+RS(0,-100,98,26,'#BF9560',1)+RS(4,-76,11,76,'#7A828A',1)+RS(84,-76,11,76,'#7A828A',1));
 const oy=(x,y,o)=>{const p=parcalar({x,y,s:.84,durus:'oturYan',otur:92,yon:-1,yuz:'mutlu',yakin:{hedef:[x-78,y-104],el:'normal',aci:60},uzak:{hedef:[x-96,y-104],el:'normal',aci:60},...o});return A.sanYan(x+4,y,.86,'#4F8FCB',-1)+p.arka+p.govde+p.bas+sr(x-134,y+2,.86)+p.kol};
 q+=oy(440,524,{stil:'kisa',giysi:'#5FA552'})+oy(580,560,{stil:'orgu',sac:'#7B4B2C',giysi:'#D9728A'});
 const c={x:824,y:616,s:.98,durus:'oturYan',otur:92,yon:-1,eg:26,kivrim:8,stil:'kivir',giysi:'#EE8F3F',yuz:'zor',goz:'kapa',don:-.75,ly:-.1,yakin:{hedef:[706,488],el:'normal',aci:70},uzak:{hedef:[686,488],el:'normal',aci:70}};
 const p=parcalar(c);q+=A.sanYan(834,618,1,'#4F8FCB',-1)+p.arka+p.govde;
 q+=sr(662,620,1)+parcalar({...c,goz:'acik'}).bas+bt(c,[-14,16].map(x=>`<g transform="translate(${x+10},4)">`+E(0,0,10,11,Q.TEN,0)+D('M-8,1Q0,-4 8,1Q0,5 -8,1Z','#fff',2)+O(0,0.6,2.6,'#2a2220',0)+ln('M-11,-10L9,-5',3,'#46342A')+ln('M-7,8Q0,11 7,8',1.6,'#C08A62')+'</g>').join('')+ln('M20,-26v10M27,-26v10',2.2,'#C08A62'))+p.kol;return[900,h,q]};
L['HB.3.2.1_T15_y']=()=>{const h=650;let q=A.duvar(900,h,320,'#F1E3C2','#B98A5C',{desen:'lambri',ah:64,zemin:'karo'});
 for(const x of[70,360,650]){q+=A.pen(x,54,180,170,A.dis(x,54,180,170,'yaz')+R(x,54,180,170,'#fff',0,0,'opacity=".42"')+[[30,150,34],[80,166,30],[150,150,36],[20,20,24],[160,20,26]].map(([a,b,r])=>O(x+a,54+b,r,'#fff',0,'opacity=".5"')).join('')+ln(`M${x+50},${190}v24M${x+130},${176}v30M${x+66},${204}v14`,2.6,'#8FB4CC'),{perde:'#6E9BC8',cam:0})+R(x+78,130,24,10,'#9AA3AA',3,2)+R(x+86,132,8,24,'#9AA3AA',3,2)}
 q+=RS(330,0,240,20,'#C9CDD1',2)+RS(344,14,212,16,'#FFF6B0',5)+ln('M330,40l-14,12M400,42l-6,14M500,42l6,14M570,40l14,12',4,'#F5C842');
 const s=.76;const k=(x,y,o)=>({x,y,s:y>560?.86:.72,durus:'otur',otur:94,...o});
 const esne=(x,y,ss,o)=>{const oo=k(x,y,{yuz:'bagir',goz:'kapa',ly:-.1,dirsek:'asagi',...o});const n=Q.nokta(oo);return{...oo,sag:{hedef:[n.agiz[0]+16*oo.s,n.agiz[1]+14*oo.s],el:'normal',aci:120},sol:{hedef:[x-26*oo.s,y-150*oo.s],el:'normal'}}};
 const daya=(x,y,o)=>{const oo=k(x,y,{yuz:'yorgun',egBas:12,ly:.4,basKay:[8,14],...o});const n=Q.nokta(oo);return{...oo,sag:{hedef:[n.bas[0]+34*oo.s,n.bas[1]+46*oo.s],el:'tut',aci:170},sol:{hedef:[x-26*oo.s,y-150*oo.s],el:'normal'}}};
 const r1=[esne(160,470,0,{stil:'kisa',giysi:'#D94B45'}),daya(450,470,{stil:'orgu',sac:'#7B4B2C',giysi:'#5FA552'}),esne(740,470,0,{stil:'kut',sac:'#2F2723',giysi:'#9A78BE'})];
 const r2=[daya(160,630,{stil:'kivir',giysi:'#4F8FCB'}),esne(450,630,0,{stil:'at',sac:'#5b3a24',giysi:'#F5C842'}),k(740,630,{stil:'uzun',sac:'#7B4B2C',giysi:'#EE8F3F',yuz:'yorgun',sag:{hedef:[806,410],el:'tut',aci:170,nesne:rot(16,RS(-24,-62,50,64,'#4F8FCB',3)+R(-14,-50,28,16,'#fff',2,1.6))},sol:{hedef:[716,500],el:'normal'}})];
 q+=r1.map(o=>A.sanOn(o.x,470,.76)).join('')+P.masada(r1,r1.map(o=>A.sira(o.x,482,176,112)).join(''))+r2.map(o=>A.sanOn(o.x,630,.9)).join('')+P.masada(r2,r2.map(o=>A.sira(o.x,644,206,132)).join(''))+ln('M690,350q-10,8 0,16t0,16M676,356q-8,6 0,12t0,12',3,'#7B8894');
 return[900,h,q]};
L['HB.3.2.1_T24_y']=()=>{const h=640;let q=A.duvar(900,h,300,'#DCEFF5','#E6E0D2',{desen:'karo',ah:300,zemin:'karo'})+A.pencere(80,46,170,150,{dis:'yaz'})+A.pencere(650,46,170,150,{dis:'yaz'})+D('M-5,316H905V352H-5Z','#F7FAFB',2.2);
 q+=R(-5,330,910,84,'#6FBFE3',0,2.4)+ln([...Array(14)].map((_,i)=>`M${i*68},${350+(i%3)*18}q10,-7 20,0t20,0`).join(''),2.4,'#BFE6F7')+R(-5,412,910,14,'#F7FAFB',0,2.2);
 q+=A.bank(450,500,1.05)+P.tr(380,396,P.pet(.8,1))+P.tr(520,396,rot(0,P.pet(.8,1)));
 const b=(x,c,sh,o)=>({x,y:600,s:1.04,stil:'kel',giysi:Q.TEN,kol:'kolsuz',alt:'sort',altR:sh,ayakTip:'terlik',ayakkabi:'#59626B',yuz:'guler',...o,bn:c});
 const a=b(262,'#D94B45','#4F6FA0',{don:.3,sag:{hedef:[334,398],el:'tut',aci:-60},sol:{hedef:[228,352],el:'tut',aci:-40}}),d=b(640,'#F5C842','#5FA552',{don:-.3,sol:{hedef:[566,398],el:'tut',aci:60},sag:{hedef:[676,352],el:'tut',aci:40}});
 const hv=S('M222,340C260,316 300,352 338,380C410,436 490,436 562,380C600,352 640,316 682,340L692,420C660,412 622,440 584,470C500,530 400,530 316,470C280,440 246,412 214,420Z','#3F7FC4',-7,-7)+clip('M222,340C260,316 300,352 338,380C410,436 490,436 562,380C600,352 640,316 682,340L692,420C660,412 622,440 584,470C500,530 400,530 316,470C280,440 246,412 214,420Z',ln('M240,300L236,440M262,300L256,440M664,300L668,440M642,300L648,440',7,'#fff'))+ln('M350,404C420,452 480,452 550,404M340,440C410,496 490,496 560,440',2.4,'#28598F');
 q+=[a,d].map(o=>{const p=parcalar(o);return p.arka+p.govde+p.bas+bt(o,bone(o.bn))}).join('')+hv+[a,d].map(o=>parcalar(o).kol).join('')+[[214,250],[310,300],[700,260],[596,300],[230,470],[674,474]].map(([x,y])=>P.damla(x,y,1)).join('');return[900,h,q]};
L['HB.3.2.1_T25_y']=()=>{const k={stil:'dik',giysi:'#9FD0EE',kol:'kisa',altR:'#4A5F86'};return P.pan([(w,h)=>{let q=fon(A.okulBahcesi({w:640,h,duzen:1,zy:270}),300)+A.bank(w/2,h-60,.92);return q+kis({...k,x:w/2,y:h-48,s:.96,durus:'otur',otur:72,yuz:'normal',goz:'asagi',ly:.8,dirsek:'asagi',sol:{hedef:[108,h-190],el:'tut',aci:-40},sag:{hedef:[178,h-190],el:'tut',aci:40}},{orta:P.tr(143,h-198,P.tablet(80,58,'#FFF1B5'))})},
 (w,h)=>{let q=fon(A.okulBahcesi({w:640,h,duzen:2,zy:240}),20);q+=[[143,h-18,1.15],[143,h-60,1.08],[108,h-100,1],[178,h-100,1],[143,h-138,.95],[143,h-174,.88]].map(([x,y,kk])=>D(`M${x-32*kk},${y-38*kk}H${x+32*kk}L${x+36*kk},${y}H${x-36*kk}Z`,'#EDE7DA',5.5,'#fff')+D(`M${x-32*kk},${y-38*kk}H${x+32*kk}L${x+36*kk},${y}H${x-36*kk}Z`,'none',1.6)).join('');
  return q+kisi({...k,x:143,y:h-76,s:.86,yuz:'guler',ayak:[[-4,-8],[30,-64]],ayakAci:[0,30],sol:{hedef:[52,h-306],el:'acik',aci:110},sag:{hedef:[236,h-306],el:'acik',aci:-110}})},
 (w,h)=>{let q=fon(A.okulBahcesi({w:640,h,duzen:1,zy:270,bina:'#F0C5A8'}),180);for(let i=0;i<5;i++){const y0=h-230+i*44,e=i*14;q+=D(`M${40-e},${y0}H${w-40+e}L${w-32+e},${y0+12}H${32-e}Z`,'#EDE8DD',2.2)+R(32-e,y0+12,w-64+2*e,34,'#B9B2A4',0,2.4)}
  q+=R(0,h-12,w,20,'#D5CFC4',0,0);return q+kisi({...k,x:143,y:h-40,s:.94,durus:'otur',otur:92,yuz:'mutlu',dirsek:'asagi',sag:{hedef:[170,h-250],el:'tut',aci:160,nesneUst:P.tr(-6,-14,P.simit(1.05))},sol:{}})}])};
L['HB.3.2.1_T29_y']=()=>{const k={stil:'uzun',sac:'#5b3a24',giysi:'#5AA6A6'};const bant=o=>bt(o,S('M-49,-34C-44,-66 44,-66 49,-34L45,-24C38,-54 -38,-54 -45,-24Z','#D94B45',-2,-2,2.4));return P.pan([(w,h)=>{let q=A.duvar(w,h,300,'#3F4A6B','#4A3D3A',{})+A.pencere(150,40,100,120,{dis:'gece'});q+=RS(-20,h-150,w+40,110,'#6A4B33',4)+S(`M-10,${h-150}V${h-190}Q${w/2},${h-206} ${w+10},${h-190}V${h-150}Z`,'#B9C0D0',0,-4);
  // battaniye çadırı
  const d=`M8,${h-168}C20,${h-300} 60,${h-384} ${w/2},${h-392}C${w-60},${h-384} ${w-20},${h-300} ${w-8},${h-168}Q${w/2},${h-150} 8,${h-168}Z`;q+=S(d,'#5B6FA8',-8,-6);
  const ic=`M44,${h-166}C52,${h-280} 86,${h-342} ${w/2},${h-346}C${w-86},${h-342} ${w-52},${h-280} ${w-44},${h-166}Q${w/2},${h-154} 44,${h-166}Z`;q+=D(ic,'#262D45')+clip(ic,D(`M${w-70},${h-226}L96,${h-250}L104,${h-160}Z`,'#C9BE86',0,K,'opacity=".75"'));
  const o={...k,x:126,y:h+46,s:.92,yuz:'normal',goz:'asagi',ly:.7,don:.3,golge:false,dirsek:'asagi',sol:{gizle:1},sag:{gizle:1}};const p=parcalar(o);
  q+=clip(ic,p.arka+p.govde+p.bas+bant(o));q+=clip(ic,R(0,0,w,h,'#1D2438',0,0,'opacity=".28"'));
  q+=G(118,h-172,1,D('M-52,-12L-2,-22L48,-12L56,16L-2,8L-60,16Z','#fff',2.4)+ln('M-2,-22V8M-46,-4l36,-7M-48,4l38,-8M10,-11l34,6M10,-3l38,7',1.8,'#8A939B')+D('M-60,16L-2,8L56,16V22L-2,14L-60,22Z','#D94B45',2));
  q+=limb([[166,h-196],[200,h-176],[w-48,h-200]],20,'#3F7F80')+rot(-104,RS(-8,-10,16,46,'#F5C842',4)+S('M-8,-10L-15,-28H15L8,-10Z','#F5C842',-2,0)+E(0,-28,15,5,'#FFF6CF',2.2),w-62,h-208)+rot(100,Q.D('M-9,-5C-14,2 -14,16 -7,20C0,24 11,22 13,14C15,6 13,0 9,-5Z',Q.TEN,2.4)+ln('M-12,5q8,-4 13,0M-13,11q8,-3 14,1',1.8,'#B97E55'),w-36,h-200);
  return q},
 (w,h)=>{let q=fon(A.oda({w:640,h,duzen:1,renk:'sari',zy:290}),40)+A.sanOn(w/2,h-22,1.02,'#4F8FCB');const o={...k,x:w/2,y:h-22,s:.98,durus:'otur',otur:94,yuz:'normal',goz:'kapa',ly:.4,altR:'#5F6FA8'};const p=parcalar({...o,sol:{hedef:[92,h-302],el:'kavra',aci:-150},sag:{hedef:[194,h-302],el:'kavra',aci:150}});
  return q+p.arka+p.govde+p.bas+bant(o)+P.tr(143,h-290,P.kitapO('#D94B45',1.05))+p.kol},
 (w,h)=>{let q=fon(A.oda({w:640,h,duzen:3,renk:'krem',zy:290,yok:['kapi']}),190);const kt=A.koltuk(120,h-32,1.02,'#5B8FC4');q+=ln(`M250,${h-30}V120`,9)+ln(`M250,${h-30}V120`,5,'#8A5A34')+RS(226,h-34,48,10,'#8A5A34',4)+P.isik(250,120,70,.6)+S('M212,130L230,70H270L288,130Z','#FBE28A',-5,-3);
  const o={...k,x:120,y:h-26,s:.96,durus:'otur',otur:98,yuz:'mutlu',goz:'asagi',ly:.9,don:.35,altR:'#5F6FA8',sol:{hedef:[128,h-164],el:'tut',aci:-140},sag:{hedef:[206,h-164],el:'tut',aci:140}};const p=parcalar(o);
  return q+kt.arka+p.arka+p.govde+p.bas+bant(o)+kt.on+P.tr(167,h-172,P.kitapO('#5FA552',.92))+p.kol}])};
L['HB.3.2.1_T31_y']=()=>{const efe={stil:'kisa',sac:'#5b3a24',giysi:'#4F8FCB',atki:'#5FA552',altR:'#6A5A4E'};const kap=(x,h,k=1)=>S(`M${x},40H300V${h-60}H${x}Z`,'#C98F52',-4,0)+R(x+34,80,200,130,'#BFE5F7',3,2.6)+ln(`M${x+50},170l40,-50`,4,'#fff')+RS(x+8,h-262,30,64,'#A9B1B8',4)+RS(x+12,h-240,64,15,'#D5DBE0',7,-2,-3);
  return P.pan([(w,h)=>{let q=fon(A.koridor({w:760,h,duzen:2,zy:290,renk:'sari'}),20);const o={...efe,x:w/2,y:h-24,s:.98,yuz:'zor',goz:'sik',egBas:6,ly:.5,sol:{}};const n=Q.nokta(o);const p=parcalar({...o,dirsek:'asagi',sag:{hedef:[n.agiz[0]+4,n.agiz[1]+10],el:'normal',aci:170}});
   return q+p.arka+p.govde+p.bas+bt(o,ES(0,18,9,7.5,'#E5564C',-1,-1,1.8))+p.kol+ln(`M${n.bas[0]-60},${n.bas[1]-14}l-16,-8M${n.bas[0]-62},${n.bas[1]+10}l-18,2M${n.bas[0]+60},${n.bas[1]-14}l16,-8M${n.bas[0]+62},${n.bas[1]+10}l18,2`,3.6,'#7B8894')+[[-36,56],[-46,40],[40,58],[48,42]].map(([a,b])=>P.damla(n.bas[0]+a,n.bas[1]+b,.6)).join('')},
  (w,h)=>{let q=A.duvar(w,h,h-60,'#FFF1BF','#D5C3A3',{desen:'lambri',ah:110,zemin:'karo'})+kap(150,h);const o={...efe,x:70,y:h-20,s:.98,govde:'yan',yon:1,yuz:'normal',don:.8,yakin:{hedef:[196,h-228],el:'kavra',aci:-30}};return q+kisi(o)+bt(o,ES(16,18,8.5,7.5,'#E5564C',-1,-1,1.8))},
  (w,h)=>{let q=A.duvar(w,h,h-60,'#FFF1BF','#D5C3A3',{desen:'lambri',ah:110,zemin:'karo'})+kap(150,h);const o={x:76,y:h-20,s:.98,stil:'kut',sac:'#1F1B1A',giysi:'#F29BB2',altR:'#5F6FA8',yuz:'normal',don:.1};const n=Q.nokta(o);return q+kisi({...o,sag:{hedef:[186,h-230],el:'kavra',aci:-30},sol:{hedef:[n.bas[0]-20,n.bas[1]+6],el:'tut',aci:165}})}])};
L['HB.3.2.1_T38_y']=()=>{const h=640;let q=A.duvar(900,h,370,'#E8ECEE','#C99560',{desen:'cizgi'})+RS(20,60,160,312,'#fff',2,0,0)+R(34,74,132,298,'#C9BEB0',0,2.4)+R(34,74,132,200,'#DCD2C4',0,0)+D('M34,372V74H166V372');
 q+=RS(560,130,240,14,'#A8733F',2)+[['#D94B45',0,62],['#4F8FCB',30,54],['#F5C842',58,66],['#6BAF5B',90,52],['#9A78BE',118,60]].map(([c,x,b])=>RS(600+x,130-b,26,b,c,2,-3,0,2.2)+ln(`M${606+x},${130-b*.75}h14M${606+x},${130-b*.25}h14`,2,'#fff')).join('');
 q+=kisi({x:100,y:414,s:.82,stil:'kisa',giysi:'#4F8FCB',altR:'#6A5A4E',yuz:'saskin',don:.5,ly:.5,sag:{hedef:[176,212],el:'acik',aci:200}})+D('M20,60H34V400H20ZM166,74H180V400H166Z','#fff',2.4);
 q+=A.kanepe(660,440,420,'#E0A95C')+rot(10,S('M-52,-44C-20,-52 20,-52 52,-44C58,-16 58,16 52,42C20,50 -20,50 -52,42C-58,16 -58,-16 -52,-44Z','#5FA552',-6,-6)+ln('M-52,-44l-7,-8M52,-44l7,-8M-52,42l-7,8M52,42l7,8M0,-6v8M-4,-2h8',3,'#3d7a35'),570,322);
 q+=A.hali(520,634,720,150,['#C0504A','#F1E3C2','#4F8FCB']);
 q+=Q.bebek({x:300,y:606,s:1.25,durus:'emekle',yon:1,giysi:'#F5C842',yuz:'guler'});
 q+=A.masa(656,452,350,64,86,'#B97F48');
 const sx=560,sy=498;q+=go(sx,sy+3,24,5)+S(`M${sx-18},${sy-50}H${sx+18}V${sy-4}Q${sx+18},${sy+2} ${sx+12},${sy+2}H${sx-12}Q${sx-18},${sy+2} ${sx-18},${sy-4}Z`,'#A65A24',-4,0)+E(sx,sy-54,14,5,'#6E3914')+D(`M${sx-14},${sy-54}V${sy-48}H${sx+14}V${sy-54}`,'#A65A24')+E(sx,sy-54,14,5,'#6E3914')+[[602,496],[624,504],[640,490],[614,484]].map(([a,b])=>E(a,b,9,5.5,'#fff',2.2)+ln(`M${a-4},${b-2}l8,4`,1.4,'#9AA3AA')).join('')+go(690,492,28,5)+rot(80,RS(-14,-9,28,18,'#fff',3,-3,0),682,486);
 return[900,h,q]};
L['HB.3.2.1_T40_y']=()=>{const h=640;let q=A.sokak({w:900,h,duzen:1,zy:300,t:1,kaldirim:'#DDD6C8'}).replace('','')+ln([...Array(14)].map((_,i)=>`M${360+i*42},${50+18*Math.sin(i*.9)}l0,1`).join(''),0);
 q+=ln('M330,60Q480,110 620,60T905,70',3)+[[380,78,'#D94B45'],[440,88,'#F5C842'],[500,86,'#4F8FCB'],[560,74,'#5FA552'],[640,62,'#EE8F3F'],[710,72,'#9A78BE'],[780,80,'#D94B45'],[850,78,'#F5C842']].map(([x,y,c])=>D(`M${x-14},${y}H${x+14}L${x},${y+28}Z`,c,2)).join('');
 // sahne
 q+=RS(-10,40,20,420,'#7F8990',2)+RS(330,40,18,390,'#7F8990',2)+S('M-10,24H360L340,66H-10Z','#C0504A')+D('M-5,66H330V390H-5Z','#7B6B9A')+[40,110,180,250].map(x=>S(`M${x},66L${x+12},90H${x-12}Z`,'#F5C842',-2,0)).join('')+D('M-5,390H352L392,440H-5Z','#C98F52')+R(-5,440,397,64,'#8A5A34',0);
 q+=kisi({x:96,y:428,s:.62,yas:'yetiskin',stil:'uzun',sac:'#7B4B2C',giysi:'#D94B45',alt:'etek',altR:'#3b3b4b',yuz:'konus',don:.2,sag:{hedef:[122,184],el:'tut',aci:170,nesne:G(0,-6,.66,P.mik())},sol:{hedef:[30,196],el:'acik',aci:140}});
 // hoparlör
 q+=go(300,566,86,10)+D('M218,186L236,172H396L380,186Z','#4b4f57')+D('M380,186L396,172V552L380,566Z','#1f2226')+R(218,186,162,380,'#33373d',4)+O(299,254,38,'#4b4f57')+O(299,254,22,'#23262b')+O(299,254,8,'#7F8990',2)+O(299,430,68,'#4b4f57')+O(299,430,50,'#23262b')+O(299,430,34,'#3b3f46')+O(299,430,14,'#7F8990',2)+[[230,198],[368,198],[230,554],[368,554]].map(([a,b])=>O(a,b,4,'#9AA3AA',1.6)).join('');
 q+=ln('M412,330q18,24 0,50M430,312q30,44 0,88M404,232q12,16 0,34M420,220q22,28 0,58',5,'#D94B45');
 // arkada sağda: sandalyeler + aileler
 const san=(x,y)=>A.sanOn(x,y,.36,'#4F8FCB');
 const f=(x,y,s,o)=>kisi({x,y,s,durus:'otur',yuz:'guler',don:-.5,...o});
 q+=[640,694,748,802,856].map(x=>san(x,372)).join('');
 q+=[620,690,760,830].map(x=>'').join('')+[616,676,736,796,862].map(x=>san(x,430)).join('')+f(616,432,.36,{yas:'yetiskin',otur:100,stil:'uzun',sac:'#7B4B2C',giysi:'#5AA6A6'})+f(676,432,.36,{stil:'orgu',giysi:'#F5C842'})+f(796,432,.36,{yas:'yetiskin',otur:100,stil:'kisa',biyik:1,giysi:'#5FA552'})+f(862,432,.36,{stil:'kisa',giysi:'#D9728A'});
 q+=kisi({x:500,y:612,s:1.02,stil:'kivir',giysi:'#EE8F3F',kol:'kisa',altR:'#4A5F86',yuz:'aci',sol:{hedef:[450,252],el:'normal',aci:170},sag:{hedef:[550,252],el:'normal',aci:-170}});return[900,h,q]};
L['HB.3.2.1_T47_y']=()=>{const h=640;let q=A.duvar(900,h,390,'#5E6FA0','#6B5648',{desen:'cizgi'});
 // pencere tamamen kapalı perde
 q+=ln('M330,54H530',9)+ln('M330,54H530',5,'#A8733F')+S('M340,58H520V300Q505,312 490,300Q475,312 460,300Q445,312 430,300Q415,312 400,300Q385,312 370,300Q355,312 340,300Z','#8E5A7E',-5,0)+ln('M370,60V298M400,60V298M430,60V300M460,60V298M490,60V298',2.4,'#6B3F5E')+ln('M430,58V304',3);
 // dolap aralık
 q+=RS(560,70,150,350,'#A9713A',3)+R(572,84,126,324,'#4A3222',0,2.4)+ln('M572,112H698',6,'#C9CDD1')+S('M650,116L632,132V220H684V132L666,116Z','#D94B45',-3,-3)+S('M676,116L668,130V236H704V130Z','#F5C842',-3,0)+R(572,84,74,324,'#C98F52',2)+O(634,250,5,'#F5C842',2)+S('M698,84L722,96V430L698,408Z','#C98F52',-2,0)+R(560,70,150,14,'#A9713A',0);
 // komodin + sönük lamba
 q+=RS(20,440,86,90,'#7B5230',3)+RS(14,428,98,14,'#8E6038',3)+P.lambader(62,430,1.05,0);
 q+=Q.yatakta({x:352,y:600,s:1.06,stil:'dik',giysi:'#EDF2F5',cizgi:'#D94B45',yuz:'normal',goz:'acik',don:.9,ly:-.1},{gorunum:'otur',battaniye:'#6BAF5B'});
 // tv sağ önde
 q+=D('M756,330L560,200L200,470L560,600L756,520Z','#8FD3F5',0,K,'opacity=".3"');
 q+=RS(690,560,220,60,'#5B4030',3)+RS(780,520,50,42,'#2f343a',2)+D('M716,300L880,270V540L716,520Z','#2f343a')+D('M728,314L868,288V524L728,506Z','#8FD3F5',2.4)+D('M728,452L868,456V524L728,506Z','#8CC56C',2)+G(798,440,1.0,rot(-12,S('M-6,-44C-18,-84 -4,-96 4,-84C10,-70 8,-54 4,-42Z','#fff',-2,0,2.4),-10,0)+rot(12,S('M-6,-44C-14,-84 0,-96 8,-84C12,-70 8,-54 4,-42Z','#fff',-2,0,2.4),12,0)+S('M-24,34C-30,4 -20,-6 0,-6C20,-6 30,4 24,34Z','#4F8FCB',-3,-2,2.4)+ES(0,-22,28,24,'#fff',-3,-3,2.4)+O(-10,-26,3.4,'#222',0)+O(10,-26,3.4,'#222',0)+D('M-4,-17H4L0,-12Z','#E5564C',1.4)+ln('M0,-12Q-6,-4 -11,-9M0,-12Q6,-4 11,-9M-16,-14h-14M16,-14h14',2));
 return[900,h,q]};
L['HB.3.2.1_T49_y']=()=>{const h=640;let q=A.okulBahcesi({duzen:2,zy:290,h,zeminR:'#A5D286',bina:'#F0D58E'})+A.cim(900,300,h,24);
 q+=kis({x:150,y:590,s:.98,durus:'kos',yon:1,stil:'kisa',giysi:'#D94B45',kol:'kisa',altR:'#4A5F86',yuz:'zor',yakin:{hedef:[230,336],el:'tut',aci:170},uzak:{hedef:[92,370],el:'tut'}},{orta:P.tr(228,316,P.sandvic(.95))})+ln('M40,360h36M26,410h44M44,460h30',4,'#7B8894');
 q+=A.bank(456,560,.98);
 q+=kis({x:456,y:574,s:.98,durus:'otur',otur:76,stil:'orgu',sac:'#7B4B2C',giysi:'#fff',kol:'kisa',alt:'etek',altR:'#5F6FA8',yuz:'mutlu',dirsek:'asagi',sol:{hedef:[432,372],el:'tut',aci:-170},sag:{hedef:[482,372],el:'tut',aci:170}},{orta:P.tr(457,356,P.sandvic(1))});
 // salıncak
 q+=go(745,604,130,10)+ln('M640,604L668,150L700,604M890,604L866,150L830,604M656,150H880',14)+ln('M640,604L668,150L700,604M890,604L866,150L830,604M656,150H880',8.5,'#4F8FCB');
 const o={x:808,y:576,s:.86,durus:'oturYan',otur:132,yon:1,eg:-24,golge:false,stil:'dik',sac:'#3b2a20',giysi:'#5FA552',kol:'kisa',altR:'#6A5A4E',yuz:'guler',don:.3,diz:[[66,-160],[72,-162]],ayak:[[112,-116],[122,-112]],ayakAci:[-30,-30]};
 const n=Q.nokta(o);const W=svg=>`<g transform="translate(-70,0)">${svg}</g>`;
 q+=W(ln(`M${770},152L${n.bel[0]-6},${n.bel[1]+12}`,4)+rot(-16,RS(-34,-6,72,12,'#D94B45',3),n.bel[0]+8,n.bel[1]+20)+kis({...o,uzak:{hedef:[840,330],el:'tut',aci:180},yakin:{hedef:[n.agiz[0]+14,n.agiz[1]+26],el:'tut',aci:170}},{orta:P.tr(n.agiz[0]+12,n.agiz[1]+8,P.sandvic(.78))})+ln(`M${840},152L${n.bel[0]+42},${n.bel[1]+14}`,4))+ln('M690,470q-14,-26 -10,-50M716,500q-16,-20 -18,-40',4,'#7B8894');
 return[900,h,q]};
module.exports={L};
