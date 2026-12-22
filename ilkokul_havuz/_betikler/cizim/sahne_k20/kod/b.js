const o=require('./o.js');const{L,Q,A,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,RS,ES,limb,scal,kisi,parcalar,nokta,go}=o;module.exports={L,Q};
const kat=(p)=>p.arka+p.govde+p.bas;
L['Y.4.3.3_T13_y']=()=>{let q=A.duvar(900,620,300,'#E2EAF0','#C4CCD4',{zemin:'karo',sup:'#8FA3B8'});
 q+=R(300,40,600,190,'#BFE2F4',0,2.4)+A.bulut(420,90,.7)+D('M300,190Q600,176 900,186V230H300Z','#A5D286',2)+G(660,150,1,S('M-150,6C-160,-6 -140,-20 -110,-22H70C110,-22 140,-6 150,6C140,16 110,20 70,20H-100C-130,20 -146,14 -150,6Z','#fff',0,-7)+S('M-140,-12L-168,-66H-138L-104,-22Z','#D94B45',-3,0)+S('M-20,8L-70,58H-38L40,10Z','#C9D3DC',-3,0)+[-80,-55,-30,-5,20,45,70].map(x=>RS(x,-10,12,12,'#8FC7DE',3,0,0,1.8)).join('')+D('M112,-14Q128,-10 134,-4H112Z','#8FC7DE',2))+[300,450,600,750].map(x=>R(x-5,34,10,202,'#fff',0,2.2)).join('')+R(290,28,620,12,'#fff',0,2.2)+R(290,226,620,12,'#fff',0,2.2);
 // bant cihazı
 q+=go(60,560,120,10)+RS(-20,380,60,170,'#8B949C',4).slice(0,0)+RS(-30,290,170,250,'#8FA3B8',8)+RS(10,350,104,110,'#3b4248',3)+[0,1,2,3].map(i=>R(18+i*24,350,16,90,'#2d3138',0,1.6)).join('')+R(10,440,104,20,'#59626B',0,2)+RS(-6,306,60,22,'#6BAF5B',4);
 const dd=o.dedektor(250,560,.98);q+=go(250,562,104,9)+dd.arka;
 q+=kisi({x:372,y:592,s:.68,yas:'yetiskin',stil:'topuz',sac:'#5A3A26',giysi:'#33507A',kravat:'#26365A',altR:'#26365A',rozet:1,kemer:'#222',yuz:'mutlu',don:.6,sag:{hedef:[452,390],el:'acik',aci:200},sol:{yer:[-14,150],nesne:G(0,34,1,RS(-6,-20,12,64,'#333',5))}});
 const b=(x,k)=>({x,y:588,s:.68,govde:'yan',yon:-1,yas:'yetiskin',...k});
 q+=kisi(b(512,{yas:'yasli',sac:'#C9CDD1',kas:'#aaa',stil:'topuz',gozluk:1,giysi:'#B7799A',alt:'etek',altR:'#6A5A7E',s:.63,yuz:'normal',yakin:{hedef:[488,420],el:'tut',nesne:G(0,8,1,ln('M-14,8Q0,-22 14,8',4)+S('M-24,6H24L20,40H-20Z','#8E4B5A',-3,-3)+O(0,8,4,'#F5C842',1.6))}}));
 q+=kisi(b(622,{stil:'kisa',giysi:'#D5DCE4',puan:'#fff',yaka:'gomlek',altR:'#2d3138',kaptan:0,hasir:0,kara:1,yuz:'normal',fotr:1,yakin:{hedef:[606,440],el:'tut',nesne:''}}));
 const sn=b(622,{don:0,kara:1}),bb=nokta(sn).bas;q+=G(bb[0]-5,bb[1],.68,S('M-42,-26C-44,-92 -20,-88 0,-82C20,-88 44,-92 42,-26Z','#3E3A5C')+R(-42,-42,84,14,'#F5C842',1,2)+S('M-84,-22C-50,-44 50,-44 84,-22C50,-8 -50,-8 -84,-22Z','#3E3A5C'))+[[600,350],[636,372],[612,392],[642,410]].map(([x,y])=>D(`M${x},${y-8}L${x+2},${y-2}L${x+8},${y}L${x+2},${y+2}L${x},${y+8}L${x-2},${y+2}L${x-8},${y}L${x-2},${y-2}Z`,'#fff',1.4)).join('');
 q+=G(598,452,1,S('M-14,10H14C22,16 20,30 16,38C32,48 34,84 28,108Q0,124 -28,108C-34,84 -32,48 -16,38C-20,30 -22,16 -14,10Z','#59402F',-4,-4)+ln('M-8,10Q0,-6 8,10',5)+R(18,60,8,12,'#F5C842',1,1.6)+R(18,84,8,12,'#F5C842',1,1.6));
 q+=kisi(b(736,{kasketK:'#8A7A5A',stil:'kisa',biyik:1,sac:'#6b5a4a',giysi:'#7FA86A',ekose:'#5E8550',yelek:'#8A6A48',altR:'#6E5A48',yuz:'normal',yakin:{hedef:[712,424],el:'tut',nesne:o.sepet(0,82,70,40,ES(-12,-42,10,9,'#D94B45',-2,-2,2)+ES(8,-43,10,9,'#F5C842',-2,-2,2))}}));
 q+=kisi({x:836,y:590,s:.74,govde:'yan',yon:-1,stil:'dik',giysi:'#EE8F3F',altR:'#4F6A9E',canta:'#4FA07A',yuz:'mutlu'});
 return[900,620,q]};
L['Y.4.3.3_T18_y']=()=>{let q=R(0,0,900,620,'#CDEBFA',0,0)+A.gunes(420,70,26)+A.bulut(250,60,.7)+A.agac(560,340,.8);
 q+=A.apart(610,344,320,3,5,{f:'#F3D9A0',kj:2,kh:80})+RS(735,258,70,86,'#8E5A34',2)+ln('M770,258V344')+RS(715,246,110,14,'#C9553F',2);
 q+=R(-5,340,910,285,'#D6D0C6',0,2.4)+ln('M0,400H900M0,480H900M0,560H900',1.6,'#BDB6AA');
 q+=A.cit(580,690,360,60,'#fff')+A.cit(860,905,360,60,'#fff')+RS(690,276,16,90,'#C9A24A',2)+RS(846,276,16,90,'#C9A24A',2)+S('M690,296L656,310V376L690,362Z','#6E8FB0',0,0)+S('M862,296L896,310V376L862,362Z','#6E8FB0',0,0)+ln('M680,300V366M668,305V370M873,300V366M885,305V370',2.4);
 // inşaat
 q+=R(20,120,230,230,'#E3D9C6',0,2.4);let t='';for(let i=0;i<13;i++)for(let j=0;j<6;j++)if(!(i<4&&j>2+((i+j)%2))&&!(i==0&&j>0))t+=RS(20+j*40-(i%2?18:0),332-(12-i)*17,39,16,'#C9623F',1,-3,-2,1.8);q+=clip('M20,120H250V350H20Z',t)+RS(84,250,60,100,'#4a423c',1);
 q+=ln('M8,360V90M264,360V90M8,176H264M8,90L264,176',10)+ln('M8,360V90M264,360V90M8,176H264M8,90L264,176',5,'#C98F52')+RS(-4,168,280,12,'#D9A265',1);
 q+=D('M-5,470C60,440 330,440 400,500C440,560 200,600 -5,590Z','#D8BE8E',2.2)+o.tuglaYigin(76,478,5,3)+go(76,480,60,6)+o.elArabasi(330,490,.9,D('M-56,-84Q0,-120 60,-84Z','#C9B48A',2.4));
 q+=kisi({x:196,y:584,s:.8,stil:'dik',sac:'#5A3A26',giysi:'#C9B79A',kolR:'#C9B79A',yelek:'#8B949C',altR:'#8A7A64',ayakTip:'bot',yuz:'uzgun',don:.75,sol:{hedef:[160,424],el:'kavra',aci:-40},sag:{hedef:[232,424],el:'kavra',aci:40},onunde:o.tuglaYigin(196,428,3,2)+ln('M172,470l6,10l-8,6M224,476l-6,8',2)});
 q+=[[176,520],[214,548],[182,556]].map(([x,y])=>E(x,y,7,4,'#E3D9C6',0)).join('')+D('M166,362l10,12l-6,8l12,8','none',2)+D('M222,440l-8,-10l6,-8','none',2);
 const b=(x,k)=>kisi({x,y:556,s:.7,durus:'yuru',yon:1,...k});
 q+=b(480,{stil:'at',sac:'#7B4B2C',giysi:'#D9728A',alt:'etek',altR:'#4F6A9E',canta:'#8E7CC3',yuz:'guler',tayt:'#fff'})+b(612,{stil:'kisa',giysi:'#4F8FCB',altR:'#4B535B',canta:'#F5C233',yuz:'mutlu'})+b(744,{stil:'kivir',sac:'#3b2f2a',giysi:'#6BAF5B',altR:'#6A5A7E',canta:'#D94B45',yuz:'guler'});
 return[900,620,q]};
L['Y.4.3.3_T20_y']=()=>{let q=A.duvar(900,640,370,'#E7DFF1','#C4A07A',{desen:'badana',zemin:'tahta'});
 const gar=(y,f)=>{let r=ln(`M-10,${y}Q225,${y+76} 450,${y+16}T910,${y}`,3);for(let i=0;i<22;i++){const x=20+i*41,t=x/900,yy=y+(x<450?Math.sin(x/450*Math.PI)*44+16*x/450:16-(x-450)/450*16-Math.sin((x-450)/450*Math.PI)*36+0);r+=S(`M${x-14},${yy}H${x+14}L${x},${yy+30}Z`,f[i%f.length],-3,0,2.2)}return r};
 q+=A.pencere(70,110,170,170,{})+gar(24,['#D94B45','#F5C842','#4F8FCB','#6BAF5B','#EE8F3F']);
 q+=A.masa(790,330,240,30,70,'#D9A265')+G(790,336,1,S('M-60,0L-40,-40H40L60,0Z','#8A5A34',-3,-3)+S('M-16,-40Q0,-62 16,-40Z','#EE7A2F')+o.duman(6,-52,.7).replace('#8B949C','#C9CDD1'));
 q+=go(330,600,60,6).slice(0,0);
 const kz=parcalar({x:430,y:590,s:.98,stil:'orgu',sac:'#7B4B2C',giysi:'#6FB3D9',palto:'#fff',yuz:'guler',don:.5,sol:{hedef:[352,300],el:'acik',aci:150},sag:{hedef:[504,392],el:'kavra',aci:0}});
 const kb=nokta({x:430,y:590,s:.98,stil:'orgu'}).bas;
 q+=kat(kz)+G(kb[0]-4,kb[1]-46,.98,ln('M-48,16Q0,-10 48,16',7,'#59626B')+RS(-32,-14,30,24,'#BFE5F7',9,-3,-3)+RS(4,-14,30,24,'#BFE5F7',9,-3,-3)+ln('M-2,-3H4',4));
 q+=A.masa(330,430,520,70,120,'#5F8FB0',{i:30});
 // roket
 q+=go(210,474,70,8)+G(210,472,1.2,S('M-34,0L-58,8V-54L-30,-96Z','#D8403A',-3,0)+S('M34,0L58,8V-54L30,-96Z','#D8403A',-3,0)+S('M-34,-6C-44,-90 -38,-170 0,-226C38,-170 44,-90 34,-6Z','#fff',-7,0)+clip('M-34,-6C-44,-90 -38,-170 0,-226C38,-170 44,-90 34,-6Z',R(-50,-230,100,62,'#D8403A',0,2.4)+R(-50,-60,100,18,'#D8403A',0,2.4))+D('M-34,-6C-44,-90 -38,-170 0,-226C38,-170 44,-90 34,-6Z')+O(0,-124,18,'#C9CDD1')+O(0,-124,12,'#8FC7DE',2)+RS(-22,-8,44,12,'#59626B',3)+S('M-7,4V-50H7V4Z','#D8403A',-2,0));
 q+=o.kup(330,474,1.05)+ln('M392,480c20,-22 30,16 52,-6s22,10 40,2',4.5,'#D94B45')+ln('M400,488c20,-10 40,14 70,0',4.5,'#4F8FCB')+rot(60,ln('M0,0V-54',10)+ln('M0,0V-54',5,'#C9CDD1')+RS(-7,-4,14,32,'#EE8F3F',4),500,462)+rot(-70,RS(-5,0,10,46,'#8a5a34',3)+RS(-20,-14,40,16,'#59626B',3),560,482)+kz.kol;
 q+=kisi({x:706,y:622,s:1,stil:'kisa',giysi:'#4F8FCB',kol:'kisa',altR:'#5B6670',yuz:'saskin',bakis:[260,300],sol:{hedef:[652,398],el:'acik',aci:170},sag:{yer:[14,118],el:'normal'}});
 return[900,640,q]};
L['Y.4.3.3_T23_y']=()=>{let q=A.duvar(900,640,380,'#F6E3C4','#A9774C',{desen:'badana',zemin:'tahta'})+A.raf(20,400,250,350,4,{t:2})+A.raf(290,400,250,350,4,{t:6,f:'#A8733F'});
 q+=o.kapiAcik(700,396,120,270,R(690,120,140,280,'#CDEBFA',0,0)+A.agac(770,400,.9)+R(690,370,140,30,'#D6D0C6',0,2),'#8E5A34',1)+RS(566,170,100,130,'#A8733F',3).slice(0,0);
 q+=A.masa(452,404,250,34,120,'#C08A50',{i:14}).slice(0,0);
 q+=RS(560,110,110,14,'#8a5a34',2)+A.kitap(566,110,98,60,4);
 q+=kisi({x:440,y:560,s:.86,yas:'yetiskin',stil:'kel',sac:'#7A6A5C',gozluk:1,giysi:'#7B4B2C',yaka:'v',altR:'#4B535B',yuz:'mutlu',don:-.6,ly:.35,sol:{hedef:[314,352],el:'tut',aci:80,nesne:o.kitap(-20,0,1.2,'#4F8FCB',-8)},sag:{isaret:[720,170],uzat:.95}});
 q+=kisi({x:190,y:614,s:.86,stil:'yan',sac:'#5A3A26',giysi:'#3E7FCB',hirka:'#fff',altR:'#26365A',ayakkabi:'#7B2F2A',yuz:'guler',don:.6,ly:-.3,kollar:'onde'});
 q+=D('M150,600l8,-4M212,602l8,-4',2.4,'#fff')+ln('M160,602q8,-6 16,-4M198,602q8,-6 16,-4',3,'#fff');
 const e={x:690,y:614,s:.86,stil:'dik',sac:'#5A3A26',giysi:'#A89878',altR:'#7A7468',ayakkabi:'#8A7A6A',yuz:'uzgun',don:-.6,ly:-.2,kollar:'arkada'};q+=kisi(e);
 const y=(x,y,f,a,w=26)=>rot(a,RS(-w/2,-w/2,w,w,f,2,0,0,1.8)+ln([-1,1].map(i=>[-.6,0,.6].map(t=>`M${w/2*t},${i*w/2-4}v8M${i*w/2-4},${w/2*t}h8`).join('')).join(''),1.8),x,y);
 q+=y(674,410,'#C0504A',8)+y(712,448,'#6F8FA8',-10,24)+y(676,532,'#8E9F6A',5,22)+ln('M664,604l10,-6M700,604l8,-6M716,600l6,-4',2);
 return[900,640,q]};
L['Y.4.3.3_T25_y']=()=>{let q=A.duvar(900,640,420,'#DDEBE6','#C9D3D6',{zemin:'karo',desen:'badana'})+R(0,330,900,16,'#8FC0B2',0,2);
 q+=RS(80,44,740,264,'#fff',4)+clip(rr(98,60,704,232,1),R(98,60,704,232,'#FBF0DC',0,0)+R(98,226,704,70,'#E3D0B4',0,2)+A.pencere(400,74,100,60,{}).slice(0,0)+O(200,96,15,'#F9C9D2',2)+D('M480,110l12,-22l12,22zM470,110h44','#F5C842',2)+D('M690,84q-12,-12 -20,2q0,12 20,24q20,-12 20,-24q-8,-14 -20,-2Z','#F2A7B4',2)
 +[220,450,680].map(x=>G(x,268,1,ln('M-74,0V-34M74,0V-34',9)+ln('M-74,0V-34M74,0V-34',5,'#C9CDD1')+O(-74,4,6,'#59626B',2)+O(74,4,6,'#59626B',2)+RS(-88,-70,176,42,'#fff',8,-3,-6)+E(-44,-86,30,20,'#fff',2.2)+Q.bebek({x:4,y:-88,s:.62,durus:'kundak',giysi:'#fff',yuz:'huzur',aci:0})+RS(-88,-66,176,34,'#EAF4FA',6,-3,-5))).join(''))+D(rr(98,60,704,232,1))+ln('M332,60V292M568,60V292',9)+ln('M332,60V292M568,60V292',4.5,'#fff')+ln('M120,120l34,-46M136,132l24,-32M770,250l20,-28',3,'#fff');
 q+=kisi({x:190,y:616,s:.66,yas:'yetiskin',sakal:1,stil:'kisa',sac:'#6A4630',giysi:'#F5C833',palto:'#F5C833',bere2:'#3E5F8A',altR:'#4B6A8E',ayakTip:'bot',ayakkabi:'#4FA07A',yuz:'guler',don:.2,ly:-.8});
 q+=kisi({x:450,y:616,s:.66,yas:'yetiskin',stil:'yan',sac:'#2f2622',giysi:'#2E3A55',hirka:'#fff',kravat:'#C0504A',altR:'#2E3A55',ayakkabi:'#222',yuz:'guler',don:-.1,ly:-.8,sag:{yer:[12,158],el:'tut',nesne:G(0,8,1,ln('M-14,10V0H14V10',6)+RS(-38,8,76,50,'#7B4B2C',5)+ln('M-38,28H38',2)+R(-7,24,14,10,'#F5C842',1,1.8))}});
 q+=kisi({x:700,y:616,s:.66,yas:'yetiskin',biyik:1,hasir:1,stil:'kisa',giysi:'#C0504A',ekose:'#8E3B34',altR:'#8A7A5A',ayakTip:'bot',ayakkabi:'#6A4630',yuz:'guler',don:-.3,ly:-.8});
 q+=[[684,514,'#6F8FA8',6],[716,552,'#C9A24A',-8]].map(([x,y,f,a])=>rot(a,RS(-11,-11,22,22,f,2,0,0,1.8)+ln('M-11,-6h-4M-11,4h-4M11,-6h4M11,4h4M-5,-11v-4M5,-11v-4M-5,11v4M5,11v4',1.8),x,y)).join('');
 return[900,640,q]};
L['Y.4.3.3_T31_y']=()=>{let q=R(0,0,900,640,'#BFE5F7',0,0)+A.gunes(80,70,28)+A.bulut(260,60,.7)+A.tepe(900,250,640,'#9BD07E',26)+D('M-5,290H905V645H-5Z','#F0DDB0',2.2);
 q+=D('M620,420C700,390 860,390 905,400V645H560C520,560 560,450 620,420Z','#6FC1E0',2.4)+ln('M650,470q14,-9 28,0t28,0M740,520q14,-9 28,0t28,0M640,570q14,-9 28,0t28,0M800,590q14,-9 28,0t28,0',3,'#fff');
 // kule+kaydırak
 q+=S('M690,120H760C830,150 760,240 800,300C820,360 850,410 905,424V470C800,450 770,380 752,310C736,250 780,190 690,176Z','#F5833F',-4,-8)+RS(560,170,140,14,'#D9A265',2)+ln('M574,184V440M690,184V420',12)+ln('M574,184V440M690,184V420',7,'#8FA3B8')+ln('M566,170V110H694V170M566,140H694',7)+ln('M566,170V110H694V170M566,140H694',3.4,'#F5C842');
 const m=(d,a,b)=>ln(d,a)+ln(d,a-5,b);q+=m('M470,470L556,176M516,470L602,176',12,'#C0504A')+m([0,1,2,3,4,5].map(i=>`M${476+i*15},${446-i*50}h48`).join(''),10,'#F1E3C2');
 const ck=(x,k)=>kisi({x,y:478,s:.62,govde:'yan',yon:1,kol:'kolsuz',alt:'sort',ayakTip:'ciplak',yuz:'kiskanc',don:.35,...k});
 q+=ck(436,{stil:'kisa',giysi:'#4F8FCB',altR:'#4F8FCB'})+ck(330,{stil:'at',sac:'#7B4B2C',giysi:'#D9728A',altR:'#D9728A',don:.1})+ck(224,{stil:'kivir',giysi:'#6BAF5B',altR:'#6BAF5B',don:.5})+ck(118,{stil:'kut',sac:'#8A5A34',giysi:'#9A78BE',altR:'#9A78BE'});
 q+=kisi({x:384,y:624,s:.76,durus:'yuru',yon:1,kep:'#4FA552',stil:'kisa',sac:'#5A3A26',kol:'kolsuz',giysi:'#F5C842',alt:'sort',altR:'#3E5F8A',ayakTip:'ciplak',yuz:'gururlu',ly:-.7,egBas:-6});
 const cg=kisi({x:618,y:618,s:.76,yas:'yetiskin',stil:'at',sac:'#C98A3E',giysi:'#D8403A',kol:'kisa',alt:'sort',altR:'#F1E9D6',ayakTip:'terlik',yuz:'normal',don:-.6,sol:{hedef:[496,370],el:'acik',aci:170},sag:{yer:[14,150]}});
 q+=cg+ln('M602,300Q618,372 634,300',3,'#333')+RS(607,336,24,14,'#C9CDD1',5)+O(629,346,7,'#C9CDD1',2);
 return[900,640,q]};
L['Y.4.3.3_T38_y']=()=>{let q=A.duvar(900,660,230,'#EFE3CF','#B98A5C',{desen:'lambri',ah:80,zemin:'tahta'})+A.pencere(70,40,120,110,{})+A.pencere(270,40,120,110,{})+G(520,96,1,RS(-60,-56,120,112,'#A8733F',3)+[0,1,2,3].map(i=>[0,1,2,3].map(j=>R(-48+i*24,-46+j*24,24,24,(i+j)%2?'#5A4638':'#F5E9D0',0,0)).join('')).join('')+R(-48,-46,96,96,'none',0,2));
 const mt=(x,y,s,sol,sag)=>{let r='';const bo=(k,xx,yn)=>k?kisi({x:xx,y,s:s*1.02,durus:'oturYan',yon:yn,otur:80,yuz:'normal',goz:'asagi',...k,yakin:{hedef:[xx+yn*66*s,y-124*s],el:'normal'}}):'';
  const sn=(xx,yn)=>A.sanYan(xx,y,s*.86,'#8a5a34',yn);r+=sn(x-104*s,1)+sn(x+104*s,-1)+bo(sol,x-104*s,1)+bo(sag,x+104*s,-1);
  r+=go(x,y,64*s)+RS(x-6*s,y-104*s,12*s,104*s,'#59626B',2)+D(`M${x-54*s},${y-128*s}H${x+54*s}L${x+68*s},${y-104*s}H${x-68*s}Z`,'#D9A265',2.4)+RS(x-68*s,y-104*s,136*s,10*s,'#C08A50',2,0,0,2.2)+D(`M${x-32*s},${y-124*s}H${x+32*s}L${x+40*s},${y-109*s}H${x-40*s}Z`,'#F5E9D0',2)+ln([0,1,2,3].map(i=>`M${x+(-24+i*16)*s},${y-124*s}L${x+(-30+i*20)*s},${y-109*s}`).join('')+`M${x-36*s},${y-116.5*s}H${x+36*s}`,1.6)+[-28,-14,2,16,27].map((a,i)=>G(x+a*s,y-(i%2?121:112)*s,s*.8,D('M-6,2H6L3,-8C7,-14 5,-19 0,-19C-5,-19 -7,-14 -3,-8Z',i%2?'#333':'#fff',1.8))).join('');return r};
 const k=[{stil:'kut',giysi:'#D9728A',alt:'pantolon'},{stil:'kisa',giysi:'#6BAF5B'},{stil:'kivir',giysi:'#EE8F3F'},{stil:'at',sac:'#7B4B2C',giysi:'#8E7CC3'},{stil:'dik',giysi:'#4F8FCB'},{stil:'topuz',sac:'#C98A3E',giysi:'#C0504A'},{stil:'orgu',giysi:'#5AA6A6'}];
 q+=mt(140,352,.62,k[0],k[1])+mt(360,352,.62,k[2],k[3])+mt(118,520,.74,k[4],k[5])+mt(352,520,.74,k[6],null);
 // seyirci alanı
 q+=[330,396].map((y,i)=>[700,770,840].map(x=>A.sanOn(x+i*10,y,.62+i*.08,'#4F8FCB')).join('')).join('');
 const dr=(x,y)=>go(x,y,20,5)+RS(x-4,y-104,8,104,'#C9A24A',3)+O(x,y-106,8,'#F0C24A');q+=ln('M640,300Q650,360 664,398Q780,452 905,406',11)+ln('M640,300Q650,360 664,398Q780,452 905,406',6.4,'#C23E4A')+dr(640,400)+dr(664,500);
 q+=kisi({x:668,y:610,s:.76,yas:'yetiskin',stil:'yan',biyik:1,giysi:'#8E979E',hirka:'#fff',kravat:'#26365A',altR:'#4B535B',yuz:'konus',don:-.5,ly:.4,sag:{isaret:[860,330]},sol:{yer:[-10,150]}});
 q+=G(108,4,1,Q.tekerlekli({x:398,y:640,s:.86,stil:'kivir',sac:'#5A3A26',giysi:'#F5C842',altR:'#4F6A9E',yuz:'saskin',don:.6,ly:-.3,sag:{hedef:[446,456],el:'tut',aci:190,nesne:rot(180,G(0,-6,1.25,D('M-10,4H10L6,-14C12,-22 8,-34 0,-34C-8,-34 -12,-22 -6,-14Z','#333',2)),0,0)}},{renk:'#3E6FA8'}))+G(108,34,1,ln('M382,432L396,452M414,432L402,452',3.4,'#D94B45')+RS(384,452,30,34,'#fff',3)+G(399,480,.9,D('M-7,2H7L4,-10C8,-16 6,-22 0,-22C-6,-22 -8,-16 -4,-10Z','#333',1.4)));
 return[900,660,q]};
const cs=(x,y,s,k)=>kisi({x,y,s,...k});
L['Y.4.3.3_T40_y']=()=>{const W=440,H=310;
 const p1=()=>{let q=R(0,0,W,H,'#F7E3A8',0,0)+R(0,170,W,150,'#DDB878',0,2)+A.tepe(W,172,H,'#D9A95F',10)+A.agacBuyuk(300,214,.62,'#8FB04C')+A.tahta(40,70,120,80,'siyah')+ln('M50,160L40,214M150,160L160,214',6)+ln('M50,160L40,214M150,160L160,214',3,'#8a5a34');q+=cs(196,250,.34,{yas:'yetiskin',ten:'#D09866',stil:'topuz',sac:'#222',giysi:'#D94B45',alt:'etek',altR:'#F5C842',yuz:'guler',don:.5,sol:{hedef:[146,140],el:'isaret',aci:90}});
  [[250,268,'kisa','#4F8FCB'],[312,262,'topuz','#EE8F3F'],[374,268,'kisa','#6BAF5B'],[280,300,'kivir','#fff'],[346,300,'kisa','#D9728A']].forEach(([x,y,s,g])=>q+=cs(x,y,.36,{durus:'bagdas',ten:'#D09866',sac:'#222',stil:s,giysi:g,yuz:'mutlu',don:-.6}));return q};
 const p2=()=>{let q=R(0,0,W,H,'#CDEBFA',0,0)+D('M-5,110Q120,70 220,100T445,86V150H-5Z','#6DA95C',2)+A.agac(40,130,.5)+A.agac(400,124,.55)+R(-5,130,W+10,190,'#7CC3DC',0,2)+ln('M20,170q12,-7 24,0t24,0M380,160q12,-7 24,0M30,290q12,-7 24,0t24,0M340,296q12,-7 24,0t24,0',2.6,'#fff');
  q+=ln('M70,210V70M370,210V70',8)+ln('M70,210V70M370,210V70',4,'#8a5a34')+S('M46,78Q220,20 394,78Z','#C9A25A',-4,-4);
  q+=cs(104,222,.34,{yas:'yetiskin',stil:'yan',sac:'#222',giysi:'#fff',yaka:'gomlek',altR:'#4B535B',yuz:'konus',don:.6,sag:{hedef:[156,92],el:'tut',aci:180,nesne:o.kitap(0,-14,.7,'#D94B45',0)}});
  [[196,'kut','#F5C842'],[256,'kisa','#D9728A'],[316,'at','#6BAF5B']].forEach(([x,s,g])=>q+=cs(x,226,.36,{durus:'otur',sac:'#222',stil:s,giysi:g,yuz:'mutlu',don:-.6})+RS(x-24,166,48,9,'#D9A265',1)+RS(x-20,174,5,40,'#a8733f',0,0,0,2)+RS(x+15,174,5,40,'#a8733f',0,0,0,2));
  return q+S('M14,196H426C416,250 380,268 340,268H100C60,268 24,250 14,196Z','#A8733F',-4,-8)+ln('M24,220H416M44,244H396',2,'#7B4B2C')};
 const p3=()=>{let q=R(0,0,W,H,'#C9A679',0,0)+ln([1,2,3,4,5,6,7].map(i=>`M0,${i*26}H440`).join(''),2,'#A8845A')+R(-5,206,W+10,110,'#B98A5C',0,2.2)+A.pencere(34,40,110,90,{dis:'kar'})+A.pencere(296,40,110,90,{dis:'kar'})+A.soba(220,226,.6,0);
  [[86,'bere2','#D94B45','#4F8FCB','kut'],[150,'bere2','#6BAF5B','#EE8F3F','kisa'],[292,'bere2','#F5C842','#8E7CC3','orgu'],[358,'bere2','#4F8FCB','#C0504A','kisa']].forEach(([x,b,c,g,s],i)=>q+=cs(x,292,.42,{durus:'otur',otur:70,stil:s,[b]:c,atki:c,giysi:g,palto:g,dirsek:'asagi',yuz:'normal',goz:'asagi',don:i<2?.4:-.4,ly:.5,sol:{hedef:[x-14,222],el:'kavra',aci:-50},sag:{hedef:[x+14,222],el:'kavra',aci:50},onunde:G(x,222,.52,S('M-34,-18Q-16,-28 0,-18Q16,-28 34,-18V16Q16,8 0,16Q-16,8 -34,16Z','#fff',-2,-2)+ln('M0,-18V16',2.4))}));return q+[[18,18]].map(()=>'').join('')};
 const sh=x=>A.pen(x,34,84,96,[[2,40,26,'#F0C98C'],[30,18,24,'#BFD0E6'],[56,50,28,'#E6A98C']].map(([a,b,w,f])=>R(x+a,34+b,w,100,f,0,2)+[0,1,2,3].map(i=>R(x+a+5,40+b+i*18,5,8,'#fff',0,1.2)+R(x+a+w-10,40+b+i*18,5,8,'#fff',0,1.2)).join('')).join(''));const p4=()=>{let q=A.duvar(W,H,180,'#E4EEF5','#C9CDD1',{desen:'badana',zemin:'duz'})+A.tahta(130,36,170,96,'beyaz')+sh(16)+sh(336);
  [[80,'kivir','#EE8F3F'],[176,'at','#D9728A'],[272,'kisa','#6BAF5B'],[368,'kut','#4F8FCB']].forEach(([x,s,g],i)=>{const k={x,y:290,s:.5,durus:'otur',stil:s,sac:['#3b2f2a','#C98A3E','#5A3A26','#222'][i],ten:['#B97E55',undefined,'#D9A06B',undefined][i],giysi:g,yuz:'guler',sag:i==1?{hedef:[x+18,214]}:{hedef:[x+34,122],el:'acik',aci:180},sol:{hedef:[x-20,214]}};if(!k.ten)delete k.ten;q+=kisi(k)+A.sira(x,300,86,74,'#E9D3A6')});return q};
 return[900,640,R(0,0,900,640,'#fff',0,0)+A.panel(7,7,W,H,p1())+A.panel(453,7,W,H,p2())+A.panel(7,323,W,H,p3())+A.panel(453,323,W,H,p4())]};
L['Y.4.3.3_T41_y']=()=>{let q=R(0,0,900,640,'#CDEBFA',0,0)+A.gunes(820,60,26)+A.bulut(120,50,.7)+A.tepe(900,210,640,'#8FC98A',20)+D('M-5,215H905V645H-5Z','#B4D08C',2.2);
 for(const x of[40,150,740,850])q+=o.cadir(x,262,.42);for(const x of[20,880])q+=o.cadir(x,350,.72);
 q+=o.tente(460,600,700,400,'#F8F6EF','#E8E1CF')+D('M110,600L60,632H860L810,600Z','#C9B48A',2.2);
 q+=S('M110,200V600L160,590C176,500 160,360 210,226Z','#F8F6EF',-4,0)+S('M810,200V600L760,590C744,500 760,360 710,226Z','#F8F6EF',-4,0);
 q+=A.tahta(470,246,200,110,'beyaz')+ln('M490,366L474,470M650,366L666,470',9)+ln('M490,366L474,470M650,366L666,470',4.6,'#8B949C');
 q+=kisi({x:396,y:486,s:.56,yas:'yetiskin',stil:'kisaK',sac:'#7B4B2C',giysi:'#D8403A',hirka:'#fff',alt:'etek',altR:'#4B535B',yuz:'konus',don:.3,sag:{hedef:[472,300],el:'acik',aci:-120},sol:{yer:[-10,150]}});
 const c=[['kut','#F5C842'],['kisa','#4F8FCB'],['orgu','#D9728A'],['kivir','#6BAF5B'],['dik','#EE8F3F'],['at','#8E7CC3']];
 for(let i=0;i<3;i++){const x=[262,460,658][i],y=[590,612,590][i];for(let j=0;j<2;j++){const[s,g]=c[i*2+j],xx=x+(j?40:-40);q+=kisi({x:xx,y:y-6,s:.58,durus:'otur',stil:s,sac:['#3b2f2a','#5A3A26','#C98A3E','#222','#7B4B2C','#8A5A34'][i*2+j],giysi:g,yuz:['mutlu','normal','guler'][ (i+j)%3],don:(x<400?.25:x>500?-.35:-.1),sol:{hedef:[xx-18,y-74]},sag:{hedef:[xx+16,y-74]}})}
  q+=A.sira(x,y,172,72,'#DDB074')+[-40,40].map(a=>D(`M${x+a-20},${y-72}L${x+a-16},${y-84}H${x+a+16}L${x+a+20},${y-72}Z`,'#fff',2)+ln(`M${x+a},${y-84}V${y-72}`,1.8)).join('')}
 const ct=(x,y,f)=>go(x,y,26,5)+G(x,y,1,S('M-22,0V-38Q-22,-56 0,-56Q22,-56 22,-38V0Z',f,-4,-3)+RS(-15,-26,30,20,koy(f,1.15),4)+ln('M-8,-56Q0,-68 8,-56',3));
 q+=ct(140,622,'#D94B45')+ct(780,626,'#4FA07A')+ct(832,612,'#4F8FCB');return[900,640,q]};
L['Y.4.3.3_T49_y']=()=>{let q=R(0,0,900,640,'#CDEBFA',0,0)+A.bulut(60,30,.5)+R(-5,40,910,530,'#D98E6A',0,2.6);let t='';for(let i=0;i<20;i++)for(let j=-1;j<13;j++)if((i*7+j*3)%4==0)t+=R(j*76+(i%2)*38,46+i*27,70,22,'#C97B58',2,1.6);q+=t+RS(-10,28,920,18,'#B8623F',2)+R(-5,570,910,75,'#A5D286',0,2.4)+A.cim(900,570,640,16,'#A5D286',4)+A.cicek(40,620)+A.cicek(860,616,1,'#F5C842');
 // mural zemini
 const m='M50,76C200,56 700,60 850,78C866,200 862,420 848,548C640,562 240,562 54,548C36,400 40,200 50,76Z';
 q+=S(m,'#BFE8F5',0,0)+clip(m,A.gunes(130,130,30)+A.bulut(330,120,.7,'#fff')+A.bulut(640,110,.8,'#fff')+D('M30,330Q240,260 460,310T880,280V560H30Z','#8CC98A',2.2)
  +S('M250,322H650V400H250Z','#F5C842',0,0)+R(250,322,400,16,koy('#F5C842',1.3),0,2.2)
  +S('M150,430H750V480H150Z','#F29BB2',0,0)+R(150,396,600,60,'#F29BB2',0,2.4)+R(150,440,600,16,koy('#F29BB2',1.25),0,2.2)+R(150,456,600,44,'#E67F9B',0,2.4)
  +R(50,500,800,18,koy('#6FA8DC',1.25),0,2.4)+R(50,518,800,50,'#6FA8DC',0,2.4))+D(m,'none',4,'#fff')+D(m,'none',2);
 const y=452,yy=[0,0,0,0,0],X=[210,340,466,590,706],h=[y-116,y-116,y-116,y-116,y-116];
 const e=[[276,y-84],[404,y-92],[530,y-84],[650,y-84]];
 const k=[{stil:'kuyruk',sac:'#7B4B2C',giysi:'#8E7CC3'},{stil:'kisa',giysi:'#3E7FCB',altR:'#5B6670',s:.64},{stil:'at',sac:'#C98A3E',giysi:'#5FA552',alt:'elbise',altR:'#5FA552',s:.75},{stil:'dik',kep:'#EE8F3F',giysi:'#F1E3C2',alt:'sort',altR:'#C0504A',s:.52},{stil:'kivirK',sac:'#2f2622',ten:'#D9A06B',giysi:'#F5C842',alt:'etek',altR:'#D9728A',s:.66}];
 const P=k.map((a,i)=>({x:X[i],y,s:.64,yuz:'guler',golge:false,...a,...(i?{sol:{hedef:e[i-1],el:'tut'}}:{}),...(i<4?{sag:{hedef:e[i],el:'tut'}}:{})}));
 q+=Q.tekerlekli(P[0],{renk:'#C0504A'})+[1,2,4,3].map(i=>kisi(P[i])).join('');
 q+=G(810,600,1,['#D94B45','#F5C842','#4F8FCB'].map((f,i)=>S(`M${-60+i*36},0V-30H${-32+i*36}V0Z`,'#C9CDD1',-3,0)+E(-46+i*36,-30,14,5,f,2)).join(''));
 return[900,640,q]};
