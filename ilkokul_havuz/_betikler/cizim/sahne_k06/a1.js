const X=require('./o.js');const{N,Q,A,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta,ver,elele,kucakta,yatakta}=X;const go=N.go;const L={};
const arkaOn=(p,ms)=>p.arka+p.govde+p.bas+ms+p.kol;
L['T.K.3.3_O01_y']=()=>{let q=A.sinif({duzen:3,renk:'krem',h:640,zy:380,yok:['tahta','raf'],t:5});
 q+=RS(395,250,60,10,'#A8733F',3)+ln('M425,262v8',5)+S('M398,270H452V352Q440,346 425,352T398,350Z','#8FC7A0',-4,-3)+ln('M398,336Q412,330 425,338T452,336M412,272V334M438,272V334',2,'#5F9A74');
 const m=parcalar({x:250,y:650,s:1.12,stil:'kisa',giysi:'#6BAF5B',onluk:'#FAFAF7',yuz:'saskin',goz:'iri',ly:.5,don:.4,golge:false,sol:{hedef:[205,238],el:'acik',aci:150},sag:{hedef:[298,238],el:'acik',aci:-150}});
 const k=parcalar({x:660,y:650,s:1.1,stil:'kut',sac:'#9A4A2A',giysi:'#F5C842',onluk:'#4F8FCB',yuz:'uzgun',goz:'asagi',ly:.8,don:-.25,golge:false,dirsek:'asagi',sol:{hedef:[590,452]},sag:{hedef:[734,452]}});
 const leke=[[232,420,8,'#D94B45'],[262,400,6,'#4F8FCB'],[252,440,9,'#F5C842'],[222,392,5,'#9A78BE'],[278,436,6,'#5FA552']].map(([x,y,r,c])=>S(`M${x-r},${y}Q${x-r},${y-r} ${x},${y-r*.8}T${x+r},${y}Q${x+r*.8},${y+r} ${x},${y+r*.8}T${x-r},${y}Z`,c,-1,-1,1.4)).join('');
 q+=m.arka+m.govde+leke+m.bas+k.arka+k.govde+k.bas+A.masa(450,432,850,130,80,'#DDB074');
 // resim
 q+=D('M520,540L556,452H752L772,540Z','#fff',2.4)+clip('M520,540L556,452H752L772,540Z',R(500,440,300,60,'#CDEBFA',0,0)+D('M500,506Q640,490 800,508V560H500Z','#A5D286',0)+D('M622,520V488H706L712,520Z','#F5C842',2,'#8a6a2a')+D('M612,490L640,466H694L716,490Z','#D9803F',2,'#8a4a2a')+D('M656,520V500H674V520Z','#9A5B34',1.6,'#5f3a20')
  +D('M500,470C560,478 590,470 612,486C634,492 640,506 668,500C690,498 688,516 660,520C640,532 610,524 590,536C560,548 530,536 500,548Z','#6FB3E0',1.8,'#3F86B8','fill-opacity=".78"')+ln('M640,506q-6,14 4,26M668,500q8,14 2,30',4,'#7FB08A')+ln('M655,512q-3,12 3,22',4,'#D8B23A'));
 q+=D('M520,540L556,452H752L772,540Z')+D('M372,518C392,500 440,498 470,506C500,498 520,500 536,504L526,532C500,530 480,544 440,536C410,542 360,538 372,518Z','#6FB3E0',2,'#3F86B8')+rot(82,N.bardak(0,0,1.25,'#6FB3E0',.35),338,506);
 q+=S('M118,500H166L161,540Q142,546 123,540Z','#C98F52')+[[-10,-14,'#D94B45'],[0,0,'#4F8FCB'],[10,14,'#F5C842']].map(([x,a,c])=>rot(a,limb([[0,0],[0,-56]],4,'#C98F52')+S('M-6,-54Q-7,-70 0,-80Q7,-70 6,-54Z',c,-1,0,2),142+x,500)).join('')+S('M118,500H166L161,540Q142,546 123,540Z','#8FC7DE');
 q+=ES(818,512,44,17,'#fff',-3,-3)+[[-20,-3,'#D94B45'],[-4,-8,'#F5C842'],[14,-5,'#5FA552'],[-8,6,'#9A78BE'],[12,7,'#4F8FCB']].map(([a,b,c])=>E(818+a,512+b,8,4,c,1.4)).join('');
 q=q.replace(A.masa(450,432,850,130,80,'#DDB074'),A.masa(450,432,850,130,80,'#DDB074'));return[900,640,q+k.kol+m.kol]};
L['T.K.3.3_O02_y']=()=>{let q=A.duvar(900,640,500,'#E1EFD9','#B98A5C',{desen:'cizgi'});
 // sahanlık
 q+=R(330,70,330,450,'#F1E6D2',0,0)+R(330,470,330,60,'#CFC9BE',0,0)+ln('M330,470H660',2)+ln('M330,496H660M400,470L370,530M495,470V530M590,470L620,530',1.6,'#B3ADA2')+S('M660,470H540V430H580V390H620V350H660Z','#D8D2C6',0,-4)+ln('M556,430V350M596,390V310M636,350V270',4,'#6E767E')+ln('M546,352L660,238',9)+ln('M546,352L660,238',5,'#A8733F');
 q+=kisi({x:500,y:540,s:.76,yas:'yetiskin',ortu:'#FDFDFD',giysi:'#4F8FCB',alt:'etek',etekBoy:178,altR:'#4F8FCB',ayakkabi:'#6A4630',yuz:'guler',bakis:[250,300],sol:{hedef:[452,322],el:'kavra',aci:-70,dirsek:'asagi'},sag:{hedef:[540,322],el:'kavra',aci:70,dirsek:'asagi'},
  onunde:S('M446,304H546C544,340 526,352 496,352C466,352 448,340 446,304Z','#EFE0C0',-4,-3)+D('M446,304H546C544,340 526,352 496,352C466,352 448,340 446,304Z','#D6EEF8',0,K,'opacity=".35"')+E(496,304,50,11,'#F3DFB4')+[[-32,0],[-22,5],[-10,-3],[0,4],[12,-4],[24,3],[34,-1],[-16,-5],[8,7]].map(([a,b])=>O(496+a,303+b,3.2,'#C8323C',1)).join('')+[[-26,-3],[4,-1],[22,-4]].map(([a,b])=>S(`M${490+a},${304+b}q3,-8 8,-3q7,-2 5,4q-6,5 -13,-1Z`,'#A9713A',-1,-1,1.4)).join('')+ln('M456,320Q460,336 474,343',2.4,'#fff')});
 // kapı kasası + kanat
 q+=RS(312,52,20,476,'#fff',1,-4,0)+RS(658,52,20,476,'#fff',1,-4,0)+RS(312,46,366,22,'#fff',1,0,-4)+S('M312,70L170,34V600L312,528Z','#A8683A',-10,0)+D('M190,72L294,92V270L190,276ZM190,310L294,300V494L190,540Z',koy('#A8683A',.88),2.2)+ln('M312,528H678',4);
 q+=O(184,322,8,'#F5C842')+limb([[184,322],[206,322]],5,'#F5C842');
 q+=RS(730,140,110,86,'#A8733F',2)+R(739,149,92,68,'#CDEBFA',0,2)+clip('M739,149h92v68h-92Z',D('M730,204Q770,180 840,200V226H730Z','#8CC56C',2)+O(808,166,9,'#FBD24A',1.8))+RS(716,300,150,12,'#A8733F',2)+A.saksi(790,302,.7,'#D9803F')+RS(716,430,140,86,'#C08A50',3)+ln('M786,430V516M770,470v10M802,470v10',2.4);
 q+=D('M400,640L430,556H640L690,640Z','#C0504A')+D('M424,630L444,566H626L664,630Z','none',2.4,'#F1E3C2');
 q+=kisi({x:262,y:622,s:.86,stil:'kisa',sac:'#B98350',giysi:'#D94B45',yuz:'guler',bakis:[500,170],don:.6,sol:{hedef:[206,328],el:'tut'},altR:'#4A5F86'});return[900,640,q]};
L['T.K.3.3_O04_y']=()=>{const s=(t,d)=>(w,h)=>A.sokak({w,h,zy:290,duzen:d,t});
 const file=G(0,6,1,ln('M-14,-4Q0,-30 14,-4',4,'#7B5B3A')+S('M-14,-4C-34,16 -32,58 0,62C32,58 34,16 14,-4Z','#E9DFC8',-3,-3)+O(-9,40,11,'#D94B45',1.8)+O(10,42,10,'#EE9A3F',1.8)+O(1,22,10,'#6BAF5B',1.8)+ln('M-22,10L20,54M-28,28L8,60M-8,0L30,38M22,10L-20,54M28,28L-8,60M8,0L-30,38',1.7,'#7B5B3A'));
 const p1=(w,h)=>A.sokak({w,h,zy:290,duzen:2,t:0})+A.agac(250,300,.9)+kisi({x:140,y:408,s:.62,yas:'yasli',stil:'topuz',sac:'#C9CDD1',kas:'#aaa',giysi:'#8A5A3C',alt:'etek',altR:'#8A5A3C',etekBoy:180,yuz:'guler',don:.1,ayakkabi:'#4b3a2c',yaka:'gomlek',sag:{hedef:[214,290],nesne:G(0,0,.95,file)}});
 const p2=(w,h)=>{let q=A.sokak({w,h,zy:290,duzen:1,t:2,palet:['#E8BE90','#C5CDE3','#F0D58E','#DDB3B0']});q+=R(-5,372,w+10,64,'#80868C',0,2.4);
  q+=S('M-20,96H232Q250,96 252,116V372H-20Z','#D94B45',-8,-4)+R(-20,300,272,16,'#F4F1EA',0,2)+R(-20,126,84,96,'#BFE5F7',4)+ln('M4,180l26,-34',3.4,'#fff')+ln('M22,126V222');
  q+=R(84,130,98,240,'#4B535B',4)+R(84,130,98,240,'none',4)+D('M100,360H182V338H112V316H182',"#8D949B",2)+limb([[96,350],[96,200]],4,'#F5C842')+RS(74,128,14,240,'#F4F1EA',2)+RS(178,128,14,240,'#F4F1EA',2)+R(204,130,38,92,'#BFE5F7',4)+R(238,250,16,20,'#FBE28A',4,2);
  q+=O(28,374,30,'#3b4248')+O(28,374,13,'#C9CDD1',2)+O(240,374,14,'#3b4248',0)+R(-20,372,36,0,'#000',0,0);
  return q+kisi({x:150,y:414,s:.6,yas:'yetiskin',stil:'yan',giysi:'#9CC7EA',yaka:'gomlek',biyik:1,kravat:'#2F4472',altR:'#34405A',ayakkabi:'#22262E',yuz:'mutlu',don:0})};
 const p3=(w,h)=>A.sokak({w,h,zy:290,duzen:2,t:2}).replace(/^/,'')+A.cali(40,310,.7)+A.sokakLamba(246,316,.95)+(()=>{const b=[196,170];return ln(`M180,320Q188,260 ${b[0]},${b[1]+42}`,2.4)+S(`M${b[0]},${b[1]+38}C${b[0]-50},${b[1]+8} ${b[0]-42},${b[1]-52} ${b[0]},${b[1]-52}C${b[0]+42},${b[1]-52} ${b[0]+50},${b[1]+8} ${b[0]},${b[1]+38}Z`,'#F29BB2',-6,-5)+D(`M${b[0]-6},${b[1]+46}L${b[0]},${b[1]+37}L${b[0]+6},${b[1]+46}Z`,'#F29BB2',2)+ln(`M${b[0]-22},${b[1]-18}Q${b[0]-18},${b[1]-34} ${b[0]-6},${b[1]-38}`,3.6,'#fff')})()+kisi({x:132,y:408,s:.5,stil:'kuyruk',sac:'#C98A3E',giysi:'#F5C842',alt:'elbise',yuz:'guler',don:.1,basKay:[0,4],sag:{hedef:[180,322],el:'tut'}});
 return N.P(430,['1','2','3'],[p1,p2,p3])};
L['T.K.3.3_O08_y']=()=>{let q=A.oda({duzen:1,renk:'yesil',h:620,zy:400,yok:['resim','saksi'],perde:'#EE8F3F'});q+=A.hali(300,610,560,120,['#5FA5A5','#F1E3C2'])+A.kanepe(250,520,400,'#E0A95A');
 const k={x:262,y:566,s:1,durus:'otur',otur:118,stil:'kuyruk',sac:'#7B4B2C',giysi:'#F29BB2',alt:'pantolon',altR:'#6A7FA8',yuz:'konus',don:-.9,ly:-.1,dirsek:'asagi',sol:{hedef:[196,432],el:'tut',aci:-60},sag:{hedef:[330,432],el:'tut',aci:60},onunde:D('M196,436L214,414H314L330,436Z','#3B4248')+D('M208,431L221,418H307L318,431Z','#EAF4FB',2)+ln('M232,427L240,421M246,427L254,421',2.4,'#fff')+R(196,436,134,7,'#2B3036',2,2)+O(264,416,1.8,'#fff',0)};
 q+=kisi(k)+ln('M250,398V372M264,396V362M278,398V372',2.6,'#8D949B');
 // yuvarlak pencere
 const c=[672,306,214];q+=O(c[0]+4,c[1]+8,c[2],'#000',0,'opacity=".12"')+O(c[0],c[1],c[2]+9,'#fff')+clip(el(c[0],c[1],c[2],c[2]),R(440,80,460,470,'#DCEBF5',0,0)+R(440,440,460,120,'#D0A878',0,2)+A.raf(476,360,90,200,2,{t:3})
  +(()=>{const p=parcalar({x:688,y:760,s:1.02,yas:'yasli',stil:'kisa',sac:'#D5D9DC',kas:'#aaa',kasketK:'#7D8A5C',giysi:'#8C6A4F',yaka:'gomlek',biyik:1,yuz:'dusun',goz:'acik',don:-.12,ly:.75,golge:false,dirsek:'asagi',sol:{hedef:[592,444],el:'kavra',aci:-70},sag:{hedef:[784,444],el:'kavra',aci:70}});
   return p.arka+p.govde+p.bas+N.tablet(688,438,196,128,R(-90,-56,180,112,'#FBFBF8',0,0)+ln('M-90,-30L90,-46M-90,40L90,30',1.6,'#DDE0E2')+ln('M0,-56V-30',4)+S('M-30,-4Q-26,-32 0,-32Q26,-32 30,-4Z','#F5C842',-3,-2,2.2)+E(0,-4,30,6,'#FFF3B8',2))+p.kol})())+O(c[0],c[1],c[2],'none',4)+O(c[0],c[1],c[2]+9,'none',2.6);
 return[900,620,q]};
L['T.K.3.3_O09_y']=()=>{let q=R(0,0,900,620,'#CDEBFA',0,0)+A.bulut(180,70,1)+A.bulut(700,90,.8)+A.agac(110,330,1.4)+A.ev(470,330,250,150,{cat:'#C9553F'})+A.agac(780,330,1.3,'#8CC56C');
 q+=RS(-10,290,920,140,'#E6D3AE',0,0,-8)+RS(-14,278,928,20,'#C9A97A',2,0,-4)+ln('M60,330h70M200,360h80M330,320h60M470,372h80M620,330h70M760,364h70M130,400h70M400,404h60M700,404h70',2,'#C4AC80')+R(-5,430,910,200,'#D6D0C6',0,2.4)+ln('M0,470H900M0,530H900M120,430L60,620M270,430L240,620M450,430V620M630,430L660,620M780,430L840,620',1.6,'#BDB7AD')+A.cali(60,440,.9)+A.cali(850,440,1)+A.cicek(140,446,.9)+A.cicek(760,446,.9,'#F5C842');
 const foto=G(0,-54,1,RS(-62,-54,124,108,'#A8733F',3)+R(-50,-42,100,84,'#BFE0EE',1,2)+clip(rr(-50,-42,100,84,1),S('M-34,60C-38,20 -20,8 0,8C20,8 38,20 34,60Z','#fff',-3,-2,2.2,'#DDE3E7')+N.kediYuz(0,0,.98)));
 q+=kisi({x:300,y:590,s:1.02,stil:'kisa',sac:'#6E4427',giysi:'#4F8FCB',hirka:'#F4F1EA',yuz:'guler',don:.55,ly:-.1,sol:{yer:[-26,96]},sag:{hedef:[428,262],el:'tut',nesne:foto,aci:180}});
 q+=kisi({x:650,y:590,s:1,stil:'orgu',sac:'#2F2723',palto:'#F5C842',giysi:'#fff',altR:'#7A6AA0',ayakTip:'bot',ayakkabi:'#8E5A34',yuz:'dusun',goz:'acik',don:-.6,egBas:9,sol:{yer:[-66,42],el:'avuc'},toka:'#D94B45'}).replace(/^/,'');return[900,620,q]};
L['T.K.3.3_T11_y']=()=>{let q=A.mutfak({duzen:1,renk:'krem',h:640,zy:420,yok:['musluk'],dolap:'#CFE0C2'});
 const a=parcalar({x:450,y:650,s:.92,yas:'yetiskin',durus:'otur',stil:'uzun',sac:'#6E4427',giysi:'#5FA552',yuz:'saskin',don:0,golge:false,sol:{hedef:[352,322],el:'acik',aci:170,dirsek:'asagi'},sag:{hedef:[548,322],el:'acik',aci:-170,dirsek:'asagi'}});
 const b=parcalar({x:196,y:660,s:1.12,durus:'otur',stil:'dik',giysi:'#F4F1EA',cizgi:'#4F8FCB',yuz:'konus',goz:'acik',don:.75,eg:12,golge:false,sol:{hedef:[92,300],el:'acik',aci:160},sag:{hedef:[318,392],el:'acik',aci:-110}});
 const c=parcalar({x:704,y:660,s:1.08,durus:'otur',stil:'kut',sac:'#C98A3E',giysi:'#F29BB2',yuz:'konus',goz:'acik',don:-.75,eg:-12,golge:false,sol:{hedef:[586,396],el:'acik',aci:110},sag:{hedef:[806,306],el:'acik',aci:-160}});
 q+=a.arka+a.govde+a.bas+a.kol+b.arka+b.govde+b.bas+c.arka+c.govde+c.bas+A.masa(450,470,860,150,40,'#D9A265')+b.kol+c.kol;
 const pey=(x,y)=>A.tabak(x,y,56,20)+[[-26,2],[-4,-6],[18,2],[-6,8]].map(([a,b])=>D(`M${x+a},${y+b}l6,-8h20l-4,8v8h-22Z`,'#FBF6E2',2)).join(''),zey=(x,y)=>A.tabak(x,y,48,18)+[[-22,0],[-8,-6],[8,-4],[20,1],[-12,7],[4,6]].map(([a,b])=>ES(x+a,y+b,8,6,'#4B4A3A',-1,-1,1.8)+O(x+a+2,y+b,1.6,'#C8323C',0)).join('');
 q+=pey(330,540)+zey(590,540)+N.cay(210,562,1.25)+N.cay(450,506,1.15)+N.cay(716,562,1.25)+S('M404,582C404,552 520,552 522,580C520,598 406,598 404,582Z','#D9994C',-4,-5)+ln('M432,566l10,14M458,560l8,16M486,562l6,14',3,'#A96F2E')+[0,1].map(i=>D(`M${112+i*14},${530-i*5}h52q8,8 0,14h-56Z`,'#E9BE7E',2)).join('')+A.tabak(800,530,40,14)+[0,1,2].map(i=>E(782+i*18,526,12,7,'#F08A7A',1.8)).join('');
 return[900,640,q]};
L['T.K.3.3_T13_y']=()=>{let q=A.sokak({h:620,zy:380,duzen:1,t:2,yol:70});
 q+=go(430,512,360,14)+RS(150,110,14,404,'#5B6670',1,-4,0)+RS(700,110,14,404,'#5B6670',1,-4,0)+D('M164,150H700V440H164Z','#D8EFFB',2.6,K,'fill-opacity=".72"')+ln('M342,150V440M521,150V440',3)+ln('M190,260l60,-80M212,274l50,-66M560,260l60,-80',4,'#fff')+S('M118,88H746L758,118H106Z','#3E7FA8',0,-6);
 q+=RS(790,150,10,370,'#5B6670',1,-3,0)+S('M754,100h82q8,0 8,8v60q0,8 -8,8h-82q-8,0 -8,-8v-60q0,-8 8,-8Z','#4F8FCB')+G(795,138,.62,S('M-46,-24H40Q48,-24 48,-14V20H-46Z','#fff',0,0,2.2)+[-36,-12,12].map(x=>R(x,-15,18,15,'#4F8FCB',2,1.6)).join('')+O(-24,21,8,'#3b4248',1.6)+O(26,21,8,'#3b4248',1.6));
 const bk=A.bank(370,520,1.15,'#C08A50');q+=bk;
 const d={x:330,y:560,s:.86,yas:'yasli',durus:'otur',otur:112,stil:'kisa',sac:'#F1F3F4',kas:'#aaa',giysi:'#fff',yaka:'gomlek',palto:'#8D969E',altR:'#4B535B',ayakkabi:'#3b2d25',yuz:'mutlu',bakis:[560,260],sol:{hedef:[284,408],el:'normal'},sag:{hedef:[420,398],el:'tut'}};
 const n=nokta(d);q+=limb([[420,398],[428,562]],8,'#8A5A34')+limb([[404,396],[436,394]],10,'#8A5A34')+kisi(d);
 const w=n.bilekSag;q+=G(w[0]-6,w[1]-6,1,rot(24,R(-13,-5,26,10,'#5B3A22',2,2))+O(0,0,11,'#F5C842',2.4)+O(0,0,7.5,'#fff',1.6)+ln('M0,0V-5M0,0L4,2',1.8));
 q+=kisi({x:588,y:568,s:.98,stil:'kivir',giysi:'#5FA552',canta:'#EE8F3F',yuz:'konus',don:-.75,ly:.05,altR:'#4A5F86'});return[900,620,q]};
L['T.K.3.3_T15_y']=()=>{let q=R(0,0,900,620,'#F4EBD8',0,0)+R(0,0,900,40,'#E3D5B8',0,2.4);
 for(let i=0;i<4;i++){const x=24+i*218;q+=RS(x-8,84,206,196,'#fff',14)+clip(rr(x,92,190,180,10),R(x,92,190,180,'#CDEBFA',0,0)+(i==1?A.bulut(x+90,130,.5):'')+R(x-5,196,200,90,'#5FA8D3',0,2)+ln(`M${x+14},220q10,-7 20,0t20,0M${x+104},236q10,-7 20,0t20,0M${x+50},254q10,-7 20,0t20,0`,2.4,'#fff')+(i==2?D(`M${x+40},196L${x+58},150V190H${x+90}L${x+82},200H${x+48}Z`,'#fff',2):'')+(i==0?ln(`M${x+110},136q8,-9 14,0q8,-9 14,0M${x+60},160q6,-7 11,0q6,-7 11,0`,2.4):''))+D(rr(x,92,190,180,10))}
 q+=RS(-10,300,920,30,'#C98F52',0,0,-5)+R(-5,470,910,160,'#A9B8BE',0,2.4)+ln('M0,520H900M0,572H900',1.6,'#93A3AA');
 for(const x of[140,452,764])q+=go(x,560,120,10)+RS(x-118,356,236,110,'#4F7FA8',8)+ln(`M${x},362V462`,2,koy('#4F7FA8',.7))+RS(x-122,462,244,34,'#5E92BE',6)+[-1,1].map(a=>RS(x+a*96-8,496,16,62,'#6E767E',1)).join('');
 q+=kisi({x:126,y:582,s:.98,durus:'otur',otur:100,stil:'uzun',sac:'#7B4B2C',bere2:'#F5C842',giysi:'#5DB7B0',altR:'#8A6FAE',yuz:'konus',goz:'acik',don:.85,sol:{hedef:[118,340],el:'normal',aci:-150,dirsek:'asagi'},sag:{hedef:[184,344],el:'normal',aci:178,dirsek:'asagi'}});
 q+=kisi({x:776,y:582,s:.98,durus:'otur',otur:100,stil:'dik',giysi:'#2F4472',altR:'#8B7355',yuz:'konus',goz:'acik',don:-.85,sol:{hedef:[718,344],el:'normal',aci:-178,dirsek:'asagi'},sag:{hedef:[784,340],el:'normal',aci:150,dirsek:'asagi'}});
 q+=ln('M216,300l22,-10M220,318h26M214,336l22,8M686,300l-22,-10M682,318h-26M688,336l-22,8',3.4);
 q+=kucakta({x:452,y:584,s:.84,durus:'otur',otur:112,stil:'kisaK',sac:'#46342A',giysi:'#fff',palto:'#DCC39A',altR:'#6B5A48',yuz:'uzgun',goz:'acik',don:-.75,ly:.05},{giysi:'#FDFDFD'});return[900,620,q]};
L['T.K.3.3_T17_y']=()=>{let q=R(0,0,900,640,'#CDEBFA',0,0)+A.bulut(420,60,.9)+A.ev(150,300,240,150,{cat:'#5E7F9E',duv:'#FCE2CC'})+A.ev(740,300,250,150,{cat:'#C9553F',duv:'#F8E3B4'})+A.agac(340,310,.9)+R(-5,300,910,350,'#A5D286',0,2.4)+A.cim(900,320,640,40,'#A5D286',3);
 q+=[[520,372],[566,366],[612,374],[664,366],[716,372],[770,366],[822,372],[870,366]].map(([x,y],i)=>A.cicek(x,y,1.15,['#D94B45','#F5C842','#F29BB2','#9A78BE'][i%4])).join('');
 // duvar
 const f='#C9C2B4';q+=D('M404,300H424V262H404Z',f)+D('M372,600L402,262H428L470,600L470,640H372Z',koy(f,.9))+S('M372,500L402,262H428L470,500Z',koy(f,1.1),0,-3)+RS(372,500,98,150,f,0,-8,-3)+ln('M372,540H470M372,584H470M372,622H470M420,500V540M398,540V584M444,540V584M420,584V622M383,410H454M390,350H444M396,306H436M420,410V500M406,350V410M430,350V410',2,'#8D877B');
 q+=kisi({x:270,y:604,s:1.02,stil:'kisa',sac:'#3a2a22',giysi:'#fff',cizgi:'#D94B45',kol:'kisa',alt:'sort',altR:'#D94B45',corap:'#fff',yuz:'konus',bakis:[620,250],don:.7,sag:{isaret:[640,470]},sol:{yer:[-24,98]}}).replace(/$/,'');
 // hortum
 const h=[616,414];q+=ln('M900,612C800,560 780,640 700,626C640,616 690,520 640,430',11)+ln('M900,612C800,560 780,640 700,626C640,616 690,520 640,430',6,'#4C9A5A');
 q+=[-10,-4,2,8].map((a,i)=>ln(`M${h[0]-26},${h[1]+8}Q${h[0]-66-i*10},${h[1]+10+i*3} ${h[0]-82-i*7},${h[1]+100+i*4}`,2.6,'#6FB3E0')).join('');
 q+=[[500,560],[548,574],[600,556],[640,590],[520,612],[582,622]].map(([x,y],i)=>A.cicek(x,y,1.5,['#F29BB2','#D94B45','#F5C842','#9A78BE','#D94B45','#fff'][i])).join('');
 q+=kisi({x:744,y:604,s:.84,yas:'yasli',ortu:'#9A78BE',giysi:'#E9DDC5',hirka:'#fff',alt:'etek',etekBoy:150,altR:'#5B6E8A',ayakkabi:'#6A4630',yuz:'mutlu',don:-.7,ly:.3,sol:{hedef:[h[0]+14,h[1]],el:'tut',nesneUst:rot(76,RS(-7,-8,14,46,'#F5C842',2,-3,0)+R(-5,38,10,8,'#6E767E',1,2))},sag:{yer:[22,150]}});
 q+=go(664,622,30,5)+N.topF(664,596,28)+A.cicek(704,634,1.4,'#F29BB2')+A.cicek(626,640,1.3,'#F5C842');return[900,640,q]};
L['T.K.3.3_T22_y']=()=>{let q=R(0,0,900,640,'#EEF1F2',0,0)+D('M0,0H900L640,120H260Z','#DCE2E6')+D('M260,120H640V400H260Z','#E3E8EA')+R(330,150,240,250,'#C9D3D9',4)+R(362,176,176,90,'#BFE5F7',6)+D('M0,0L260,120V400L0,640Z','#F3EDE0')+D('M900,0L640,120V400L900,640Z','#F3EDE0')+D('M260,400H640L900,640H0Z','#B7AFA4')+D('M380,400H520L640,640H260Z','#8D8A92',2)+ln('M420,0L434,120M480,0L466,120',9,'#fff');
 q+=[[1,0],[-1,900]].map(([s,ox])=>{const X=x=>ox+s*x;const pen=(a,b)=>{const t=x=>120-(260-x)*120/260;const yT=x=>60+x*.36,yB=x=>330-x*.18;return D(`M${X(a)},${yT(a)}L${X(b)},${yT(b)}V${yB(b)}L${X(a)},${yB(a)}Z`,'#BFE5F7')+clip(`M${X(a)},${yT(a)}L${X(b)},${yT(b)}V${yB(b)}L${X(a)},${yB(a)}Z`,D(`M${X(0)},${250}Q${X(120)},210 ${X(260)},236V400H${X(0)}Z`,'#A5D286',2))};return pen(20,120)+pen(150,240)+limb([[X(0),70],[X(256),146]],6,'#C9CDD1')}).join('');
 const kol=(x,y,k,s)=>`<g transform="translate(${x},${y}) scale(${k*s},${k})">`+S('M-86,-14V-198Q-86,-226 -58,-226H54Q82,-226 82,-198V-14Z','#3F6FB0',-10,-5)+RS(-44,-244,86,44,'#F4F1EA',10)+S('M-86,-92H82L92,-60V-6H-96V-60Z','#4F86C9',-6,-5)+RS(74,-132,20,90,'#2F4472',6)+'</g>';
 for(const[y,k,d]of[[430,.62,176],[510,.88,96],[626,1.25,-4]])q+=kol(d+20,y,k,1)+kol(880-d,y,k,-1);
 q+=kisi({x:384,y:556,s:.78,yas:'yetiskin',govde:'yan',yon:1,bas:'on',stil:'yan',giysi:'#fff',palto:'#8A5A3C',kolR:'#8A5A3C',altR:'#4B535B',ayakkabi:'#3b2d25',yuz:'konus',bakis:[520,160],yakin:{yer:[60,96],el:'avuc'}})+kisi({x:520,y:556,s:.76,yas:'yetiskin',govde:'yan',yon:-1,stil:'uzun',sac:'#8A4F2B',giysi:'#fff',palto:'#4C8F5C',kolR:'#4C8F5C',altR:'#34405A',ayakTip:'bot',ayakkabi:'#5B3A22',yuz:'guler',bakis:[380,170],yakin:{yer:[30,120]}});
 q+=kisi({x:438,y:632,s:.84,arkadan:1,stil:'kisa',sac:'#B98350',giysi:'#F5C842',kol:'kisa',canta:'#D94B45',altR:'#4A5F86',ly:-.5,sag:{hedef:[528,388],el:'tut',nesne:rot(12,R(-14,-44,30,42,'#FDF6E0',2,2.2)+N.sat(-9,-36,20,3,9),0,0)}});return[900,640,q]};
L['T.K.3.3_T32_y']=()=>{let q=A.duvar(900,620,420,'#DDEEEA','#C7D3D2',{desen:'lambri',zemin:'karo'})+A.pencere(600,70,200,190,{perde:'#8FC7BE'});
 q+=R(30,80,140,342,'#5B6B70',0,0)+R(30,80,140,342,'#EAE3D2',0,2.4)+R(30,396,140,26,'#CFC9BE',0,2)+RS(20,66,14,356,'#fff',1)+RS(166,66,14,356,'#fff',1)+RS(20,60,160,16,'#fff',1)+S('M20,76L-40,50V480L20,422Z','#B97F48',-5,0);
 q+=RS(262,150,90,14,'#C9CDD1',3)+ln('M307,164V420',7)+ln('M307,164V420',3,'#C9CDD1')+ln('M280,164v12',3)+S('M264,176H296V220Q280,232 264,220Z','#CDEBFA',-2,-2)+ln('M280,228C280,300 330,330 336,396',2.4,'#8CC4DC');
 const d={x:792,y:556,s:.82,yas:'yasli',durus:'oturYan',otur:116,yon:-1,stil:'kisa',sac:'#D9DDE0',kas:'#aaa',giysi:'#fff',yaka:'gomlek',hirka:'#F4F1EA',yuz:'mutlu',altR:'#5B6670',ayakkabi:'#4b3a2c',bakis:[600,380]};d.giysi='#8A5A3C';
 q+=A.sanYan(800,558,1.12,'#B97F48',-1)+kisi(d);
 q+=RS(196,470,80,96,'#F4F1EA',4)+ln('M196,508H276M230,488h12M230,530h12',2.6)+A.saksi(236,472,.62,'#D9803F','#D9728A');
 q+=yatakta({x:520,y:606,s:.74,yas:'yasli',stil:'kisaK',sac:'#C9CDD1',kas:'#aaa',giysi:'#CFE0EE',yon:1},{gorunum:'ust',battaniye:'#8FB9D9',yatak:'#C9CDD1'});
 q+=kisi({x:118,y:596,s:.92,stil:'at',sac:'#7B4B2C',giysi:'#FAFAF7',altR:'#8A6FAE',yuz:'normal',don:.7,sag:{hedef:[178,406],el:'tut',dirsek:'asagi',nesne:N.bardak(0,18,.95,'#BFE5F7',.75)}});return[900,620,q]};
L['T.K.3.3_T33_y']=()=>{let q=A.sinif({duzen:3,renk:'sari',h:640,zy:330,yok:['raf','tahta'],zemin:'tahta',t:7,desen:'cizgi'});
 q+=kisi({x:450,y:438,s:.86,stil:'at',sac:'#C98A3E',giysi:'#5FA552',altR:'#6A7FA8',yuz:'konus',don:0,ly:.3,sag:{yer:[52,26],el:'avuc',dirsek:'asagi'}});
 const ark=(o)=>{const st=Q.sanArka(o.x,o.y,o.s,'#B97F48'),p=parcalar({...o,durus:'oturArka'});return st.arka+p.arka+p.govde+p.bas+(o.once||'')+p.kol+st.on};
 q+=ark({x:180,y:620,s:1,stil:'dik',giysi:'#D94B45',altR:'#4A5F86',sol:{_:0,hedef:[126,274],el:'acik',aci:180},sag:{yer:[-10,60],el:'yok'}});
 q+=ark({x:450,y:620,s:1,stil:'uzun',sac:'#6E4427',giysi:'#F5C842',alt:'etek',altR:'#F5C842',egBas:5,once:rot(12,R(-34,-40,66,84,'#fff',2)+R(-34,-40,9,84,'#4F8FCB',1,1.8)+N.sat(-18,-26,42,5,12),556,420),sag:{kalem:[556,424],kalemRenk:'#D94B45'},sol:{yer:[10,60],el:'yok'}});
 q+=A.sanOn(720,622,1.12)+kisi({x:720,y:622,s:1,durus:'otur',otur:84,stil:'kisa',giysi:'#9AA3AB',altR:'#46557A',yuz:'mutlu',ly:.6,don:.2,sag:{hedef:[790,440],el:'normal',aci:-20},sol:{}})+N.topF(800,534,17)+ln('M786,470v22M800,466v26M814,470v22M786,572q14,8 28,0',2.4,'#8D949B');
 return[900,640,q]};
L['T.K.3.3_T36_y']=()=>{let q=R(0,0,900,640,'#CDEBFA',0,0)+A.bulut(200,40,.8)+A.tepe(900,90,400,'#9BD07E',14);
 q+=S('M-20,70H780Q880,80 910,200V440H-20Z','#3F73B5',0,-8)+R(-20,330,940,22,'#F4F1EA',0,2.2)+S('M-20,54H770Q800,56 806,72H-20Z','#C9CDD1',0,-4)+R(-20,440,940,26,'#4B535B',0,2.2)+D('M800,120Q860,130 884,220H800Z','#BFE5F7');
 // pencere
 const px=90,py=112,pw=310,ph=196;q+=RS(px-12,py-12,pw+24,ph+24,'#DDE3E7',10)+clip(rr(px,py,pw,ph,6),R(px,py,pw,ph,'#F1E6D2',0,0)+R(px,py+42,pw,8,'#8D949B',0,2)+RS(px+196,py+4,88,40,'#C0504A',4)+ln(`M${px+214},${py+4}V${py+44}M${px+266},${py+4}V${py+44}`,2)+RS(px+170,py+92,130,130,'#5E92BE',12)
  +kisi({x:px+120,y:py+470,s:.74,yas:'yasli',yazma:'#E07A8A',sac:'#C9CDD1',kas:'#aaa',giysi:'#8A6FAE',yuz:'guler',don:.7,ly:.4,golge:false,sag:{hedef:[px+214,py+112],el:'acik',aci:-172},sol:{yer:[-10,80]}}))+D(rr(px,py,pw,ph,6))+R(px-14,py+ph+2,pw+28,12,'#F4F1EA',2);
 q+=RS(452,108,92,300,'#3A6BA8',4)+R(468,126,60,100,'#BFE5F7',4)+ln('M498,236V404',2)+R(604,112,150,130,'#BFE5F7',8)+ln('M620,190l40,-50',4,'#fff')+R(604,112,150,130,'none',8);
 q+=D('M-5,466H905V645H-5Z','#D6D0C6',2.4)+R(-5,466,910,18,'#F5C842',0,2.2)+ln('M0,530H900M0,586H900M150,484L90,640M330,484L300,640M500,484V640M680,484L710,640M830,484L880,640',1.6,'#BDB7AD')+ln('M560,424h-40M590,434h-30M860,474h-1',3,'#fff');
 const a={x:500,y:612,s:.92,stil:'kisa',sac:'#2F2723',palto:'#EE8F3F',giysi:'#fff',altR:'#4A5F86',ayakTip:'bot',ayakkabi:'#6A4630',yuz:'mutlu',don:-.8,ly:-.7,sol:{hedef:[410,308],el:'acik',aci:172}},b={x:622,y:618,s:.88,yas:'yetiskin',stil:'kisa',sac:'#3b2d25',giysi:'#fff',palto:'#5B6670',altR:'#34405A',ayakkabi:'#3b2d25',yuz:'mutlu',don:-.8,ly:-.1,sag:{yer:[18,170]}};
 return[900,640,q+elele(a,b)]};
L['T.K.3.3_T38_y']=()=>{let q=A.sokak({h:620,zy:350,duzen:2,t:1,kaldirim:'#F7FAFC',gok:'#C9DDEC'});
 const kr=(x,w,y,ch)=>D(`M${x-w*.6},${y+6}L${x-w*.36},${y-ch}Q${x},${y-ch-14} ${x+w*.36},${y-ch}L${x+w*.6},${y+6}Q${x+w*.45},${y+18} ${x+w*.3},${y+6}T${x},${y+8}T${x-w*.3},${y+6}T${x-w*.6},${y+6}Z`,'#fff');
 q=R(0,0,900,620,'#C9DDEC',0,0)+A.cam(318,358,1.1,'#5E927E')+A.ev(140,354,230,150,{duv:'#F3CFA0',cat:'#fff'})+kr(140,230,204,82)+A.ev(470,354,220,170,{kat:2,duv:'#BFD8CE',cat:'#fff'})+kr(470,220,184,80)+A.ev(776,354,240,150,{duv:'#E8C2C2',cat:'#fff'})+kr(776,240,204,86)+A.cam(28,360,1,'#5E927E')+D('M-5,352Q200,336 450,354T905,346V625H-5Z','#F7FAFC',2.4)+D('M-5,470Q400,440 905,480V560Q400,520 -5,560Z','#E4EDF4',0);
 q+=[[60,540],[96,560],[140,536],[178,558],[640,590],[790,560],[830,584],[868,556]].map(([x,y])=>rot(80,D('M-9,0C-9,-10 0,-14 6,-10C10,-4 8,8 0,10C-6,10 -9,6 -9,0Z','#C7D6E2',1.8,'#A5B8C7')+E(0,17,5,4,'#C7D6E2',1.8,'#A5B8C7'),x,y,.8)).join('');
 const eld=S('M-13,26V-8C-13,-28 13,-28 13,-8V26Z','#D94B45',-3,-2,2.4)+S('M12,10C24,8 27,-6 20,-10C15,-12 12,-4 11,-2Z','#D94B45',-1,-1,2.2)+R(-15,18,30,11,'#E9847F',3,2.2);
 q+=kisi({x:300,y:590,s:1.04,stil:'uzun',sac:'#7B4B2C',palto:'#4F8FCB',giysi:'#fff',bere2:'#FDFDFD',pon:'#FDFDFD',altR:'#5B6670',ayakTip:'bot',ayakkabi:'#8E5A34',yuz:'saskin',don:.75,sag:{yer:[34,96],el:'acik',eldiven:'#D94B45'},sol:{yer:[-34,98],el:'acik'}});
 q+=kisi({x:616,y:592,s:.86,yas:'yetiskin',stil:'kisaK',sac:'#3b2d25',palto:'#8D969E',giysi:'#fff',atki:'#D9728A',altR:'#4B535B',ayakTip:'bot',ayakkabi:'#4b3a2c',yuz:'guler',bakis:[320,220],don:-.7,sol:{hedef:[484,350],el:'tut',aci:60,nesne:rot(-6,G(0,14,1.1,eld))},sag:{yer:[24,150]}});return[900,620,q+N.kar(900,350,46,6)]};
L['T.K.3.3_T39_y']=()=>{let q=A.oda({duzen:2,renk:'lila',h:620,zy:390,dis:'yaz',perde:'#F1C27A',yok:['raf']})+A.sokakLamba(0,0,0)+A.saksi(846,440,1.1)+A.hali(470,612,760,130,['#D9728A','#F1E3C2','#7FB7B2']);
 q+=A.kanepe(620,530,420,'#7FA8C9')+kisi({x:640,y:572,s:1,durus:'otur',otur:116,stil:'kuyruk',sac:'#46342A',giysi:'#C9B3E2',alt:'elbise',yuz:'mutlu',goz:'acik',don:-.7,sol:{hedef:[552,318],el:'acik',aci:170},sag:{hedef:[646,402],el:'normal',aci:95}});
 const past=G(0,-6,1,A.tabak(0,0,54,15)+S('M-30,-4L-24,-42L34,-50V-10Z','#7B4A2E',-3,0)+D('M-29,-18L33,-26V-32L-28,-25Z','#F6E7D0',1.8)+D('M-24,-42L6,-56L34,-50Z','#5B3420',2.2)+O(6,-56,6,'#D94B45',1.8));
 q+=kisi({x:236,y:604,s:.86,yas:'yetiskin',stil:'topuz',sac:'#5b3a26',giysi:'#fff',hirka:'#fff',kolR:'#E0A32E',altR:'#5B6E8A',yuz:'mutlu',giysi:'#E0A32E',bakis:[640,280],don:.7,sag:{hedef:[388,352],el:'avuc',nesne:past}});
 q+=A.masa(520,520,300,50,30,'#C08A50')+A.tabak(570,544,44,13)+[[-14,0],[-2,3],[10,-2],[4,5],[-8,-4],[18,2]].map(([a,b])=>E(570+a,543+b,2.8,2,'#7B4A2E',0)).join('')+ln('M596,536l22,-10',3.4,'#8D949B')+N.cay(450,552,1.1)+N.cay(500,540,1);return[900,620,q]};
L['T.K.3.3_T48_y']=()=>{const W=900,H=640;let q=A.duvar(W,H,420,'#FCE8C8','#C9BFA9',{desen:'karo',ah:330,zemin:'karo'});
 // sağda tezgâh yandan (duvar sağda)
 q+=A.pencere(330,70,190,150,{perde:'#5AA6A6'})+RS(600,60,240,130,'#9CC3B0',3)+ln('M720,60V190M708,120v16M732,120v16',2.6)+RS(70,90,190,12,'#A8733F',2)+[[92,'#D94B45'],[132,'#F5C842'],[172,'#4F8FCB'],[212,'#6BAF5B']].map(([x,c])=>RS(x,50,28,40,c,4)+R(x-2,44,32,9,'#fff',2,2)).join('');
 q+=RS(640,372,280,200,'#9CC3B0',2)+RS(630,356,290,20,'#8D949B',3)+ln('M760,380V568M740,450v20M780,450v20',2.6)+D('M676,356H800V366H676Z','#6E767E',2);
 q+=limb([[780,354],[780,262],[738,262],[738,280]],11,'#C9CDD1')+limb([[780,250],[796,240]],6,'#C9CDD1')+D('M732,286H746L750,372H728Z','#A9D8F0',2,'#6FB3E0')+ln('M737,290L735,366M742,290L744,366',2,'#fff');
 // dede masada
 const d=parcalar({x:240,y:600,s:.88,yas:'yasli',durus:'otur',stil:'kel',sac:'#D9DDE0',kas:'#aaa',gozluk:1,giysi:'#7F93A8',yelek:'#8A5A3C',yaka:'gomlek',yuz:'dusun',goz:'acik',don:.6,golge:false,sol:{hedef:[196,470]},sag:{hedef:[306,240],el:'acik',aci:170,dirsek:'asagi'}});
 q+=A.sanOn(240,600,1.35)+d.arka+d.govde+d.bas+A.masa(230,450,400,84,70,'#D9A265')+d.kol+N.cay(130,512,1.2)+N.yatK(330,516,96,34,4)+A.tabak(230,508,34,12);
 const n=nokta({x:240,y:600,s:.88,yas:'yasli',durus:'otur',don:.6});q+=S(`M${n.bas[0]+34},${n.bas[1]-2}q10,-6 12,6q0,14 -8,16q4,-10 -4,-22Z`,'#8FB9D9',-1,-1,2);
 const sp='M726,372q10,-10 20,0',b=parcalar({x:614,y:612,s:1.1,govde:'yan',yon:1,bas:'yan',stil:'kisa',sac:'#2F2723',giysi:'#5FA552',yuz:'konus',eg:4,yakin:{hedef:[718,330],el:'tut'},uzak:{hedef:[736,326],el:'tut'}});
 q+=b.arka+b.govde+b.bas+G(734,316,.9,S('M0,-15C10,-24 26,-16 24,2C22,18 10,24 0,20C-10,24 -22,18 -24,2C-26,-16 -10,-24 0,-15Z','#D94B45',-4,-4,2.2)+ln('M0,-14q1,-8 5,-11',2.6,'#6b4526'))+b.kol+ln('M722,330q-10,6 -12,16M750,330q10,6 12,16',2.6,'#6FB3E0')+ln('M694,236l16,-6M696,250h18M694,264l16,6',3);
 return[W,H,q]};
module.exports=L;
