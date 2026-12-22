const o=require('./o.js');const{A,N,M,X,H,U,V,P,go,pan,n3,s3,ara,ses,balon,dede,nine,Y,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,RS,ES,limb,kisi,parcalar,nokta,baski,elele}=o;const L={};
const gok=(w,h,c='#CDEBFA')=>R(0,0,w,h,c,0,0),yer=(w,h,y,c='#A5D286')=>D(`M-5,${y}H${w+5}V${h+5}H-5Z`,c);
const dom=(x,y,r)=>S(`M${x},${y-r*.8}C${x+r*.9},${y-r*1.1} ${x+r*1.2},${y-r*.1} ${x+r*.9},${y+r*.5}C${x+r*.5},${y+r} ${x-r*.5},${y+r} ${x-r*.9},${y+r*.5}C${x-r*1.2},${y-r*.1} ${x-r*.9},${y-r*1.1} ${x},${y-r*.8}Z`,'#D94B45',-4,-3)+D(`M${x},${y-r*.75}l${-r*.6},${r*.1}l${r*.25},${-r*.35}l${-r*.1},${-r*.35}l${r*.45},${r*.25}l${r*.45},${-r*.25}l${-r*.1},${r*.35}l${r*.25},${r*.35}Z`,'#4C8F3F',1.8);
L['T.K.2.2_T02_y']=()=>pan([(w,h)=>{let q=gok(w,h)+A.bulut(70,50,.6)+A.tepe(w,250,h,'#93C98A',16)+A.cit(-6,w+6,300,60)+yer(w,h,310,'#8E5F3C')+go(144,372,90,12);
  q+=RS(150,60,12,316,'#C98F52',2)+ln('M142,372C136,300 148,220 140,150C136,110 144,90 146,80',13)+ln('M142,372C136,300 148,220 140,150C136,110 144,90 146,80',7.5,'#4C8F3F');
  const yp=(x,y,a,k)=>rot(a,S('M0,0C-10,-8 -26,-10 -28,-24L-18,-26C-26,-34 -26,-44 -18,-52L-10,-48C-10,-60 -4,-70 0,-76C4,-70 10,-60 10,-48L18,-52C26,-44 26,-34 18,-26L28,-24C26,-10 10,-8 0,0Z','#5FA552',-3,-3,2.4)+ln('M0,-2V-60M0,-20L-14,-32M0,-20L14,-32',1.8,'#3f7d38'),x,y,k);
  q+=yp(142,330,-78,1.1)+yp(144,320,74,1.1)+yp(142,250,-70,1.15)+yp(144,240,68,1.15)+yp(140,170,-62,1.1)+yp(142,160,60,1.1)+yp(144,100,-30,.9)+yp(146,96,30,.9)+ln('M136,284q10,8 28,0M136,184q10,8 28,0',4,'#F1E3C2');
  return q+dom(92,292,27)+dom(204,282,28)+dom(86,200,25)+dom(206,188,25)+D('M-5,400Q60,378 150,384T293,392V435H-5Z','#7A5236',2.2)},
 (w,h)=>{let q=R(0,0,w,h,'#F3E3C6',0,0)+A.pencere(80,30,130,120,{dis:'yaz',perde:'#6BAF5B'})+R(-5,220,w+10,h,'#D9A265',0,2.6)+ln('M0,270H288M0,330H288M0,390H288',1.8,'#BD8850')+go(134,350,112,18)+E(130,330,110,70,'#fff')+E(130,326,82,50,'#F0F3F6',2);
  const dl=(x,y,a)=>rot(a,ES(0,0,38,27,'#D94B45',-3,-3)+E(0,0,29,19,'#EE7A6B',0)+[0,72,144,216,288].map(t=>rot(t,E(0,-11,6,5,'#F8D9A0',1.4))).join(''),x,y);
  return q+dl(90,308,-10)+dl(150,300,8)+dl(108,346,6)+dl(170,340,-8)+P('n3.catal',260,410,190)},
 (w,h)=>{let q=gok(w,h)+A.bulut(200,60,.7)+yer(w,h,250,'#8E5F3C')+clip('M0,250H300V440H0Z',[...Array(16)].map((_,i)=>ES((i*67)%288,272+(i*43)%150,8,5,'#6B4527',-1,-1,1.6)).join(''));
  q+=S('M92,252C106,246 116,250 120,262C124,306 164,306 168,262C172,250 184,246 196,252L204,262C190,268 184,330 144,330C104,330 98,268 84,262Z','#6B4527',0,0)+D('M118,254C122,316 166,316 170,254Z','#4A2F1B')+ES(144,224,9,12,'#E9C98A',-2,-2);
  // el
  q+=rot(-24,S('M-30,-190H34L30,-108H-24Z','#4F8FCB',-5,0)+R(-28,-118,62,16,'#3E73A3',5)+S('M-22,-102H28C38,-76 42,-54 34,-34L18,4Q10,14 4,4L8,-24L-4,8Q-12,18 -18,6L-8,-30C-28,-46 -30,-76 -22,-102Z',o.TEN,-4,-3)+ln('M8,-24L14,-46M-8,-30L2,-48',2.2),182,206);
  return q+ln('M144,186v14',3,'#8A5F35')}],n3(),430);
const yunus=(x,y,k,a,m=1)=>`<g transform="translate(${x},${y}) scale(${k*m},${k}) rotate(${a})">`+S('M-118,30C-90,-18 -40,-46 14,-42C34,-60 44,-64 56,-62C50,-50 48,-42 50,-34C74,-26 88,-14 96,-4C108,-2 124,2 130,8C128,16 112,16 98,14C80,30 40,30 6,22C-34,14 -76,22 -100,42C-104,58 -116,68 -132,66C-126,54 -126,46 -130,38C-142,36 -152,28 -154,16C-140,16 -126,20 -118,30Z','#8FA3B4',-3,-6)+D('M96,12C80,28 40,28 6,20C-10,16 -30,14 -46,16C-10,2 40,10 96,12Z','#E6EDF2',1.8)+S('M20,18C14,36 0,48 -16,50C-14,36 -8,24 0,16Z','#7E93A5',-2,-2)+O(76,-6,4.6,'#222',0)+O(77.4,-7.6,1.5,'#fff',0)+ln('M96,6Q108,10 120,10',2)+'</g>';
L['T.K.2.2_T03_y']=()=>{let q=gok(900,660)+A.gunes(810,80,36)+D('M-5,250C80,190 180,200 260,236C360,190 460,200 540,244C660,196 800,206 905,240V300H-5Z','#7FB88A')+R(-5,280,910,390,'#6FB3DD',0,2.4);
 q+=ln([[480,330],[620,320],[800,350],[560,400],[700,410],[850,440]].map(([x,y])=>`M${x},${y}q12,-9 24,0t24,0`).join(''),3,'#fff');
 // gemi: solda büyük gövde
 q+=S('M-20,60H330V250H-20Z','#fff',-8,0)+R(-20,44,372,22,'#D94B45',2)+[20,110,200].map(x=>RS(x,100,66,80,'#BFE5F7',6)+ln(`M${x+12},150l28,-34`,3,'#fff')).join('')+R(-20,250,520,40,'#E4E8EC',0);
 const a={x:180,y:480,s:.8,...Y,stil:'yan',giysi:'#fff',ekose:'#4F8FCB',yaka:'gomlek',biyik:1,yuz:'guler',don:.5,ly:.4,sag:{hedef:[258,376],el:'kavra'},sol:{hedef:[60,150],el:'acik',aci:170}},b={x:350,y:480,s:.94,stil:'dik',giysi:'#4F8FCB',kol:'kisa',yuz:'guler',don:.6,ly:.6,sag:{hedef:[452,170],el:'acik',aci:190},sol:{hedef:[300,376],el:'kavra'}};
 q+=kisi(a)+kisi(b);
 q+=ln([...Array(13)].map((_,i)=>`M${10+i*40},370V470`).join(''),8)+ln([...Array(13)].map((_,i)=>`M${10+i*40},370V470`).join(''),4,'#fff')+RS(-10,362,522,14,'#C98F52',5)+ln('M-10,420H500',7)+ln('M-10,420H500',3.4,'#fff');
 q+=S('M-20,466H530C524,540 500,600 470,670H-20Z','#fff',-10,0)+D('M-20,500H524L518,528H-20Z','#4F8FCB')+[60,170,280,390].map(x=>O(x,570,20,'#BFE5F7',5)).join('');
 q+=yunus(646,430,.92,-24)+yunus(780,520,1,-18);
 const su=(x,y)=>S(`M${x-60},${y}C${x-50},${y-26} ${x-34},${y-20} ${x-26},${y-34}C${x-14},${y-20} ${x-4},${y-20} ${x+2},${y-38}C${x+12},${y-18} ${x+26},${y-26} ${x+34},${y-14}C${x+46},${y-22} ${x+54},${y-10} ${x+60},${y}Q${x},${y+16} ${x-60},${y}Z`,'#fff',-3,-3,2.4,'#CFE6F4');
 q+=su(566,528)+su(690,616)+ln('M540,560q12,-9 24,0t24,0M760,600q12,-9 24,0t24,0M820,640q12,-9 24,0t24,0M600,640q12,-9 24,0t24,0',3,'#fff');return[900,660,q]};
L['T.K.2.2_T04_y']=()=>{let q=A.okulBahcesi({h:640,zy:330,duzen:1,zeminR:'#DAD2C4'});
 // bayrak dizileri
 const dz=(x0,y0,x1,y1,s)=>{let g=ln(`M${x0},${y0}Q${(x0+x1)/2},${(y0+y1)/2+s*2} ${x1},${y1}`,2.6);for(let i=1;i<9;i++){const t=i/9,x=(1-t)**2*x0+2*t*(1-t)*(x0+x1)/2+t*t*x1,y=(1-t)**2*y0+2*t*(1-t)*((y0+y1)/2+s*2)+t*t*y1;g+=H.bayrak(x-27,y,36)}return g};
 q+=dz(-10,16,910,16,44);
 // seyirciler
 const v=['uzun','kisa','topuz','yan','kut','kisaK','kisa'],c=['#C9A36B','#7FA87A','#A98BB8','#6F8FB5','#D9A0A0','#8FB3B8','#B9A080'];
 q+=v.map((s,i)=>kisi({x:90+i*120,y:440,s:.5,...Y,stil:s,sac:['#5b3519','#3b2d25','#46342A','#6b4a33'][i%4],giysi:c[i],alt:i%2?'pantolon':(s=='kisa'?'pantolon':'etek'),altR:'#5B6670',yuz:'guler',sol:{yer:[34,36],el:'acik',aci:200,dirsek:'asagi'},sag:{yer:[-34,30],el:'acik',aci:160,dirsek:'asagi'}})).join('');
 q+=A.cit(-6,906,452,44,'#F4EFE4')+[[30,'#D94B45'],[62,'#fff'],[836,'#fff'],[870,'#D94B45']].map(([x,f])=>U.balon(x,340,f,.9,80)).join('');
 const xs=[165,355,545,735],y=616;const bl=[['#D94B45','#2F6FB0'],['#5FA552','#D94B45'],['#2F6FB0','#EE8F3F'],['#EE8F3F','#5FA552']];
 const ks=xs.map((x,i)=>{const kiz=i%2==0;return{x,y,s:.94,stil:kiz?'orgu':'kisa',sac:kiz?'#5b3519':'#3b2d25',giysi:'#fff',yelek:bl[i][0],yaka:'',...(kiz?{yazma:bl[i][0],alt:'salvar',altR:bl[i][1],kusak:'#F5C842'}:{alt:'salvar',altR:'#33415C',kusak:'#D94B45',kasketK:0}),ayakTip:'bot',ayakkabi:'#6B4A33',yuz:'guler',sol:{hedef:[i?x-95:x-70,i?446:470],el:'normal'},sag:{hedef:[i<3?x+95:x+70,i<3?446:470],el:'normal'}}});
 q+=ks.map(k=>kisi(k)).join('');return[900,640,q]};
L['T.K.2.2_T16_y']=()=>{let q=R(0,0,900,640,'#EADFC8',0,0)+R(0,250,900,230,'#C9D8CF',0,2.2)+R(0,480,900,160,'#B9B4AC',0,2.4)+ln('M0,530H900M0,585H900M200,480L120,640M450,480V640M700,480L780,640',1.6,'#9C978F');
 // merdiven
 q+=[0,1,2,3,4,5].map(i=>RS(0,440-i*44,170-i*30,44,'#CFCac0',0,0,-6)).join('')+ln('M168,440V330L10,110',9)+ln('M168,440V330L10,110',5,'#A8733F')+ln('M138,396V292M108,352V250M78,308V210M48,264V166',5);
 q+=R(470,60,250,424,'#8A5F35',0)+R(484,74,222,410,'#FBE9C0',0,2)+R(484,300,222,184,'#E3C79A',0,2)+A.resim(560,110,80,66,D('M-40,20Q0,-20 40,20V40H-40Z','#8CC56C',1.6));
 q+=S('M720,60L850,30V540L720,484Z','#9A5B34',-5,0)+D('M742,96L826,78V236L742,240ZM742,276L826,276V470L742,440Z','#8A4F2B',2.2)+O(832,300,7,'#F5C842')+RS(400,190,20,30,'#fff',3)+O(410,205,4,'#D94B45',1.6);
 q+=kisi({x:600,y:500,s:.8,...nine,giysi:'#F1E3C2',hirka:'#F1E3C2',giysi:'#9A78BE',alt:'etek',altR:'#5B6670',corap:'#E9DCC8',ayakTip:'terlik',ayakkabi:'#D9728A',yuz:'guler',don:-.5,sol:{hedef:[498,300],el:'avuc',aci:90},sag:{hedef:[534,318],el:'avuc',aci:90}});
 q+=D('M210,560H430L470,618H180Z','#A8604A')+ln('M226,572H420M208,602H444',2.4,'#7d4030');
 const k={x:314,y:600,s:1.02,stil:'at',sac:'#7B4B2C',giysi:'#F29BB2',altR:'#4A5F86',yuz:'guler',don:.55,ly:-.2,sol:{hedef:[366,372],el:'avuc',aci:-90},sag:{hedef:[430,372],el:'avuc',aci:-90}};
 q+=ara(k,'',G(406,356,1,S('M-50,-34C-48,0 -26,14 0,14C26,14 48,0 50,-34Z','#fff',-5,-3)+E(0,-34,50,15,'#fff')+E(0,-33,42,11,'#C99A5E',2)+[[-28,-34],[-12,-30],[6,-38],[22,-31],[-2,-27],[-18,-39],[30,-36]].map(([a,b])=>O(a,b,3.6,'#C22F3E',1.2)).join('')+[[-6,-35],[14,-33],[-24,-29]].map(([a,b])=>E(a,b,6,4.4,'#7B4B2C',1.4)).join('')));return[900,640,q]};
const kedi=(k=1,f='#A9B1B8',yz='normal')=>N.yavru(0,0,k,f,yz);
const buyAg=(x,y,w)=>go(x,y,60,9)+S(`M${x-34},${y}C${x-24},${y-90} ${x-26},${y-180} ${x-24},${y-280}H${x+22}C${x+24},${y-180} ${x+24},${y-90} ${x+36},${y}Q${x},${y-10} ${x-34},${y}Z`,'#9A6A3C',-9,0)+S(o.Q.scal([[x-90,y-250],[x-136,y-290],[x-130,y-340],[x-86,y-376],[x-10,y-392],[x+70,y-378],[x+116,y-340],[x+120,y-292],[x+80,y-254],[x+20,y-262],[x-34,y-256]],34),'#6DB35A',-10,-10)+ln(`M${x-80},${y-310}q12,-18 26,-4M${x-10},${y-340}q12,-18 28,-2M${x+50},${y-300}q12,-16 26,-2`,2.4,'#4C8F3F');
L['T.K.2.2_T21_y']=()=>{const f=(w,h)=>gok(w,h)+A.bulut(330,50,.7)+A.tepe(w,230,h,'#93C98A',18)+yer(w,h,250)+A.cit(-8,w+8,276,46)+A.cim(w,300,130,14)+buyAg(150,396)+limb([[206,130],[262,126],[322,136]],11,'#9A6A3C');
 const z={stil:'at',sac:'#7B4B2C',giysi:'#EE8F3F',alt:'elbise',kol:'kisa'},b={...Y,stil:'yan',biyik:1,giysi:'#4F8FCB',yaka:'gomlek',altR:'#5B6670'};
 return pan([(w,h)=>f(w,h)+`<g transform="translate(272,124)">${o.kediKork(0,0,.9,'#A9B1B8')}</g>`+kisi({...b,x:374,y:424,s:.6,yuz:'uzgun',don:-.4,ly:-1.5,egBas:-6,sol:{hedef:[330,222],el:'acik',aci:150}})+kisi({...z,x:264,y:428,s:.66,yuz:'uzgun',don:.05,ly:-1.7,sol:{yer:[16,20],el:'normal',aci:200,dirsek:'asagi'},sag:{yer:[-16,20],el:'normal',aci:160,dirsek:'asagi'}}),
 (w,h)=>f(w,h)+N.merdiven(102,408,132,126,36,9)+kisi({...b,x:44,y:424,s:.6,yuz:'mutlu',don:.5,sag:{hedef:[104,282],el:'tut',aci:-40}})+ara({...z,x:310,y:428,s:.76,yuz:'huzur',egBas:-6,sol:{hedef:[286,248],el:'kavra',aci:-60,dirsek:'asagi'},sag:{hedef:[338,254],el:'kavra',aci:60,dirsek:'asagi'}},`<g transform="translate(314,270)">${kedi(.86)}</g>`)],['1. resim','2. resim'],440)};
const kusEvi=(k,f,yarim)=>G(0,0,k,yarim?RS(-46,-8,92,10,'#D9A265',1)+RS(-40,-80,12,74,'#C98F52',1)+R(-28,-78,56,70,'#EBC793',0,2.4)+S('M-58,-76L0,-124L10,-114L-48,-66Z','#C98F52',0,-3):S('M-42,0V-74L0,-108L42,-74V0Z',f,-6,-3)+O(0,-56,14,'#4A332B')+ln('M0,-30V-20',7)+ln('M0,-30V-20',3.6,'#B97F48')+S('M-58,-68L0,-118L58,-68L50,-58L0,-100L-50,-58Z',koy(f,.86),0,-3)+RS(-50,-6,100,9,koy(f,.86),2));
L['T.K.2.2_T31_y']=()=>{const d={...dede,stil:'yan',biyik:1,giysi:'#F4F1EA',yaka:'gomlek',yelek:'#8A5F35',altR:'#5B6670',s:.7,y:440},e={stil:'orgu',sac:'#46342A',giysi:'#F5C842',onluk:'#5FA552',s:.72,y:440};
 const f=(w,h)=>R(0,0,w,h,'#F0E2C8',0,0)+ln('M0,60H288M0,130H288',1.6,'#DCC9A6')+RS(30,40,226,10,'#A8733F',1)+P('W.makas',66,96,44)+X.cekic(.9).replace(/^/,'<g transform="translate(130,86)">')+'</g>'+G(200,72,.5,X.testere(0,0,1,80))+R(0,370,w,80,'#B9A080',0,2.4);
 const m=w=>RS(16,344,22,96,'#8A5F35',1)+RS(w-38,344,22,96,'#8A5F35',1)+RS(4,318,w-8,30,'#C98F52',3);
 return pan([(w,h)=>{const p=parcalar({...d,x:98,yuz:'normal',goz:'asagi',don:.2,sag:{hedef:[144,272],el:'tut',aci:40},sol:{hedef:[60,292],el:'kavra'}}),r=parcalar({...e,x:232,yuz:'mutlu',don:-.6,goz:'asagi',sol:{hedef:[214,306],el:'normal'},sag:{hedef:[254,306],el:'normal'}});
  return f(w,h)+p.arka+p.govde+p.bas+r.arka+r.govde+r.bas+m(w)+RS(8,298,190,18,'#E9C38C',1,0,-4)+X.testere(190,297,.66,26)+p.kol+r.kol+ln('M136,340l-6,10M150,342l2,10M142,346v10',2.6,'#E9C38C')},
 (w,h)=>{const p=parcalar({...d,x:92,yuz:'normal',goz:'asagi',don:.4,sol:{hedef:[118,170],el:'tut',aci:200},sag:{hedef:[132,230],el:'tut',aci:-40}}),r=parcalar({...e,x:230,yuz:'mutlu',don:-.6,sol:{hedef:[196,270],el:'kavra',aci:60},sag:{hedef:[212,296],el:'kavra',aci:60}});
  return f(w,h)+p.arka+p.govde+p.bas+r.arka+r.govde+r.bas+m(w)+`<g transform="translate(152,316)">${kusEvi(.98,'',1)}</g>`+RS(182,236,13,74,'#C98F52',1)+ln('M140,206V228',5)+ln('M133,206H147',5)+rot(64,X.cekic(1.05),118,172)+p.kol+r.kol},
 (w,h)=>{const p=parcalar({...e,x:84,s:.82,yuz:'mutlu',goz:'asagi',don:.4,sag:{hedef:[142,246],el:'tut',aci:-60},sol:{hedef:[60,304],el:'normal'}}),r=parcalar({...d,x:224,yuz:'guler',don:-.4,sol:{hedef:[208,306],el:'normal'},sag:{hedef:[256,306],el:'normal'}});
  return f(w,h)+r.arka+r.govde+r.bas+p.arka+p.govde+p.bas+m(w)+`<g transform="translate(180,316)">${kusEvi(.95,'#F5C842')}</g>`+RS(92,286,34,30,'#fff',3)+E(109,286,17,5,'#F5C842',2.2)+r.kol+p.kol+rot(74,R(-3,-34,6,46,'#C98F52',2,2)+R(-5,-42,10,10,'#C9CDD1',1,1.8)+D('M-5,-42Q-6,-54 0,-60Q6,-54 5,-42Z','#F5C842',1.8),136,248)}],n3(),440)};
module.exports=L;if(require.main===module)baski(L,'png',process.argv[2]);
