const o=require('./o.js');const{A,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta,ver,tekerlekli,degnekli,bastonlu,elele,go,F,dz,kat,ob}=o;const L={};
L['HB.3.3.2_O15_y']=()=>{let q=A.sokak({duzen:1,h:640,zy:270,t:2}).replace(/$/,'');
 // kaldırım 270-430, bordür 430-456, yol
 q+=R(-5,446,910,200,'#80868C',0,2.4)+R(-5,420,910,30,'#EDEAE3',0,2.4)+ln(dz(12,i=>`M${i*80+20},420v30`),1.8,'#a9a59b')+ln(dz(8,i=>`M${20+i*130},614h70`),6,'#fff');
 // rampa: kaldırımda alçalan
 q+=D('M226,322H416L470,450H172Z','#F5D04A')+dz(3,j=>dz(8,i=>O(238+i*24+(i-3.5)*j*1.5,336+j*13,3.4,'#C2983A',0)))+ln('M226,322L172,450M416,322L470,450',4,'#a9a59b');
 q+=kisi({x:660,y:408,s:.74,stil:'dik',giysi:'#5FA552',canta:'#D94B45',altR:'#4A5F86',yuz:'saskin',bakis:[770,300],govde:'yan',yon:1});
 const g=G(318,540,1.52,ob.araba('#F4F6F7'));q+=g;
 const m=parcalar({x:806,y:626,s:.72,yas:'yetiskin',govde:'yan',yon:-1,stil:'topuz',sac:'#7B4B2C',giysi:'#9A78BE',altR:'#4A5F86',yuz:'uzgun',goz:'asagi',bakis:[620,430],yakin:{hedef:[704,470],el:'tut',aci:80},uzak:{hedef:[698,464],el:'tut',aci:80}});
 const beb=O(0,0,20,'#F8D3AE')+ln('M-4,-18q2,-9 9,-6',2.4,'#7B4B2C')+O(-9,0,2.4,'#222',0)+O(4,0,2.4,'#222',0)+ln('M-8,8q5,5 10,0',2);
 q+=m.arka+m.govde+m.bas+G(618,628,1,G(20,-124,1.05,beb)+ob.bebekArabasi('#5AA6A6'))+m.kol;
 return[900,640,q]};
L['HB.3.3.2_T01_y']=()=>{let q=A.duvar(900,620,400,'#FCE2CC','#B98A5C',{desen:'badana',zemin:'karo'});
 q+=RS(330,40,470,190,'#8E5F36',3)+[96,160,222].map((y,j)=>dz(5,i=>ob.ekmek(388+i*88,y,.76))+RS(338,y+2,454,9,'#C08A50',1)).join('');
 const b=parcalar({x:640,y:560,s:.9,yas:'yetiskin',meslek:'asci',onluk:'#fff',giysi:'#FDFDFD',fular:0,biyik:1,yuz:'guler',bakis:[250,250],sol:{hedef:[572,398],el:'normal'},sag:{hedef:[712,398],el:'normal'}});
 q+=b.arka+b.govde+b.bas+D('M430,392H900V424H410Z','#E3BC83')+R(410,424,490,170,'#C98F52',0)+ln('M530,424V594M650,424V594M770,424V594',2.2,'#8A5F35')+RS(400,418,500,14,'#B97F48',2)+[470,800].map((x,i)=>ob.ekmek(x,392,.9)+ob.ekmek(x+34,384,.9,i?6:-6)).join('')+b.kol;
 // askı
 q+=RS(30,150,268,26,'#A8733F',4);const tor=(x,y,c,e)=>ln(`M${x-16},${y+36}C${x-14},${y-8} ${x+14},${y-8} ${x+16},${y+36}`,7)+ln(`M${x-16},${y+36}C${x-14},${y-8} ${x+14},${y-8} ${x+16},${y+36}`,3.4,c)+(e||'')+S(`M${x-34},${y+34}H${x+34}L${x+38},${y+124}Q${x},${y+134} ${x-38},${y+124}Z`,c,-5,-4);
 const kn=x=>ln(`M${x},172v14q0,8 9,8`,7)+ln(`M${x},172v14q0,8 9,8`,3,'#C9CDD1');
 q+=[74,164,254].map(kn).join('')+tor(80,186,'#E9D9B4',rot(-68,ob.ekmek(0,0,.92),82,212))+tor(170,186,'#BFD8CE',rot(-108,ob.ekmek(0,0,.92),170,212));
 const p=parcalar({x:372,y:606,s:.84,yas:'yetiskin',govde:'yan',yon:-1,stil:'yan',sac:'#3b2d25',giysi:'#4F8FCB',yaka:'gomlek',altR:'#5A4636',yuz:'mutlu',bakis:[250,230],yakin:{hedef:[352,386],el:'tut',aci:70},uzak:{hedef:[272,206],el:'tut',kat:'on'}});
 q+=p.arka+rot(-8,'',0,0)+p.govde+p.bas+ln('M272,206',1)+rot(-100,ob.ekmek(0,0,.92),262,216)+tor(260,186,'#F0C98C')+rot(-58,ob.ekmek(0,0,1.05),352,344).replace(/^/,'')+p.kol+kisi({x:120,y:606,s:.76,govde:'yan',yon:1,stil:'kuyruk',sac:'#7B4B2C',giysi:'#5FA552',hirka:'#fff',alt:'etek',altR:'#4F6A8E',yuz:'mutlu',bakis:[280,240]});
 return[900,620,q]};
L['HB.3.3.2_T04_y']=()=>{let q=R(0,0,900,640,'#CDEBFA',0,0)+A.bulut(80,50,.8)+A.agac(20,330,1.2)+A.agac(880,330,1.2)+RS(90,-10,720,340,'#E9B98C',0,-14,0)+[130,230,610,710].map(x=>RS(x,40,64,90,'#BFE5F7',1)+ln(`M${x+32},40v90M${x},85h64`,3,'#fff')+D(rr(x,40,64,90,1))+R(x-6,130,76,9,'#fff',1,2)+RS(x,190,64,90,'#BFE5F7',1)+ln(`M${x+32},190v90M${x},235h64`,3,'#fff')+D(rr(x,190,64,90,1))+R(x-6,280,76,9,'#fff',1,2)).join('');
 q+=RS(330,60,240,24,'#C9CDD1',3)+RS(348,84,14,248,'#C9CDD1',1)+RS(538,84,14,248,'#C9CDD1',1)+R(366,96,168,236,'#5B6670',1)+[374,452].map(x=>RS(x,104,74,220,'#BFE5F7',1,-5,-5)).join('')+ln('M442,200v44M458,200v44',5)+ln('M386,150l24,-24M464,150l24,-24',3,'#fff');
 q+=R(-5,330,910,320,'#C9D8B8',0,2)+R(-5,512,910,130,'#D5CFC4',0,2.4)+ln('M0,560H900M0,604H900',1.6,'#b9b3a7');
 q+=dz(5,i=>{const x=300-i*34,y=330+i*36,w=300+i*68;return D(`M${x},${y}H${x+w}L${x+w+14},${y+14}H${x-14}Z`,'#E4E0D7')+R(x-14,y+14,w+28,24,'#BDB7AC',0,2.4)});
 const dr=(d)=>ln(d,9)+ln(d,4.5,'#5B6670');q+=dr('M296,344V270L150,424V506')+dr('M604,344V270L750,424V506')+dr('M222,424V350M676,424V350');
 q+=kisi({x:536,y:440,s:.6,arkadan:1,stil:'at',sac:'#5b3519',giysi:'#EE8F3F',canta:'#5FA552',altR:'#5B6670',ayak:[[-18,-8],[18,-34]]})+kisi({x:634,y:476,s:.66,arkadan:1,stil:'kisa',giysi:'#9A78BE',canta:'#F5C842',altR:'#4A5F86',ayak:[[-18,-30],[18,-8]]});
 const cn=G(0,0,1,S('M-34,-52Q-34,-66 -20,-66H20Q34,-66 34,-52V4Q34,12 24,12H-24Q-34,12 -34,4Z','#4F8FCB',-6,-3)+RS(-22,-26,44,28,'#7FB2D9',6,-3,-2,2.2)+ln('M-12,-66q0,-12 12,-12t12,12M-34,-36H34',3));
 const cp={x:270,y:612,s:.96,yon:1,stil:'kisa',sac:'#3b2d25',giysi:'#D94B45',altR:'#5B6670',yuz:'uzgun',bakis:[470,160],yakin:{hedef:[348,468],el:'kavra',aci:-60}};
 const t=tekerlekli(cp,{renk:'#3E6FA8'});const kl=parcalar({...cp,durus:'oturYan',otur:96,golge:false}).kol;q+=t+G(334,504,.98,cn)+kl;
 return[900,640,q]};
L['HB.3.3.2_T06_y']=()=>{let q=A.sokak({duzen:2,h:620,zy:260,t:0});
 q+=D('M-5,440H905V540H-5Z','#F0C530')+ln(dz(3,j=>`M0,${460+j*30}H900`),7,'#C99B1E')+ln(dz(14,i=>`M${i*70+10},440L${i*70-14},540`),2,'#C99B1E')+D('M-5,440H905V540H-5Z');
 q+=kisi({x:796,y:428,s:.82,govde:'yan',yon:-1,stil:'kivir',giysi:'#4F8FCB',altR:'#5A4636',yuz:'saskin',bakis:[560,460],yakin:{isaret:[620,420]}});
 q+=rot(-4,ob.bisiklet('#5FA552'),592,470,1.08)+rot(3,ob.bisiklet('#D94B45'),560,566,1.24);
 q+=bastonlu({x:170,y:536,s:.84,yon:1,yas:'yetiskin',stil:'kisa',sac:'#5B6067',giysi:'#8A6A4C',yaka:'gomlek',altR:'#4A5F86',yuz:'normal'},{beyaz:1});
 return[900,620,q]};
L['HB.3.3.2_T13_y']=()=>{let q=A.duvar(900,640,400,'#DCEBF5','#D8C7A6',{desen:'lambri',ah:130,zemin:'karo'});q+=A.kapi(40,400,120,320,'#4F8FCB')+A.kapi(740,400,120,320,'#4F8FCB');
 q+=RS(310,26,280,230,'#A8733F',3)+R(322,38,256,206,'#fff',1,2);
 const gr=(d,w=5)=>ln(d,w+5)+ln(d,w,'#9AA3AB');
 q+=G(450,228,.92,gr('M-60,-150H-44L-30,-70H44L62,-20H84M30,-70V-22')+S('M-46,-142L-30,-72L-18,-72L-34,-142Z','#4F8FCB',-2,-2)+RS(-34,-78,86,14,'#4F8FCB',4)+gr('M-34,-106H24V-78')+R(-22,-112,48,9,'#333',4,0)+O(-12,-48,48,'none',7)+O(-12,-48,41,'none',2)+ln(dz(6,i=>{const a=i*30/57.3,u=40*Math.cos(a),v=40*Math.sin(a);return`M${-12-u},${-48-v}L${-12+u},${-48+v}`}),1.6,'#9AA3AA')+O(-12,-48,7,'#C9CDD1',2.4)+O(32,-14,13,'#fff',5));
 const c=['#D94B45','#4F8FCB','#F5C842','#5FA552','#EE8F3F','#9A78BE','#fff'],rn=A.rast(8);const kp=(x,y,i,k=1)=>G(x,y,k,rot((i*37)%50-25,RS(-10,-6,20,12,c[i%7],3,-2,-2,1.8)+ln('M-5,-3v7M0,-3v7M5,-3v7',1.4,koy(c[i%7],.65))));
 q+=go(450,612,150)+D('M324,360H576V604H324Z','#E9F5FB')+D('M324,360L346,340H598L576,360Z','#DCEEF7')+D('M576,360L598,340V584L576,604Z','#C9E2EE');
 let i=0;for(let y=594;y>478;y-=13)for(let x=338+(i%2)*8;x<568;x+=20)q+=kp(x+rn()*8,y+rn()*6,i++*3+(rn()*5|0));
 q+=D('M324,360H576V604H324Z')+ln('M344,560V390M356,430V390',4,'#fff')+ln('M324,360L346,340H598L576,360',2.6);
 q+=dz(6,j=>kp(394+j*20+(j%2)*4,390+[0,30,60,14,46,74][j],j+2,1));
 const a=parcalar({x:232,y:618,s:1,govde:'yan',yon:1,stil:'kut',sac:'#46342A',giysi:'#F5C842',alt:'etek',altR:'#4A5F86',yuz:'guler',bakis:[440,380],yakin:{hedef:[366,346],el:'avuc',aci:-70},uzak:{hedef:[352,330],el:'avuc',aci:-70}}),b=parcalar({x:680,y:618,s:1,govde:'yan',yon:-1,stil:'yan',sac:'#7B4B2C',giysi:'#A9B1B8',altR:'#4A5F86',yuz:'mutlu',bakis:[470,380],yakin:{hedef:[548,344],el:'avuc',aci:70},uzak:{hedef:[560,330],el:'avuc',aci:70}});
 q+=kat(a,b)+[[362,332,0],[374,336,1],[366,324,2]].map(z=>kp(...z)).join('')+[[552,330,3],[542,334,4],[550,322,5]].map(z=>kp(...z)).join('');
 return[900,640,q]};
L['HB.3.3.2_T14_y']=()=>{let q='<g transform="translate(0,76)">'+R(0,-80,900,740,'#C9DDEC',0,0)+dz(40,i=>O((i*137)%900,(i*71)%480-76,3.4,'#fff',0));q+=A.cam(120,420,1.5,'#5E927E')+S('M70,320Q120,200 126,190Q134,210 178,320Q150,300 122,316Q96,300 70,320Z','#fff',0,-4)+R(-5,410,910,235,'#F4F8FB',0,2.4);
 q+=RS(420,-90,490,500,'#E2B890',0,-10,0)+RS(720,40,120,130,'#BFE5F7',2)+ln('M780,40v130',3)+R(708,170,144,14,'#fff',2,2)+S('M706,172Q780,150 854,172V160Q780,146 706,160Z','#fff',0,0);
 q+=RS(480,-36,190,346,'#8E5F36',3)+R(494,-22,162,332,'#6A5A4A',1)+RS(440,-60,270,20,'#8D949B',2)+S('M436,-58Q470,-76 520,-70T620,-72T714,-58Z','#fff',0,-4)+dz(9,i=>D(`M${456+i*29},-40h9l-4,${18+(i*7%14)}Z`,'#DDF1FA',1.8));
 // basamaklar (sola iner)
 for(let i=0;i<4;i++){const y=310+i*68;q+=S(`M${440-i*72},${y}H910V${y+68}H${440-i*72}Z`,'#B7BEC4',0,0)+S(`M${428-i*72},${y-8}H910V${y+12}C${700},${y+22} ${620-i*30},${y+10} ${560-i*40},${y+20}C${520-i*50},${y+12} ${470-i*70},${y+22} ${428-i*72},${y+12}Z`,'#CFEAF7',0,-6)+ln(`M${470-i*70},${y-1}h50M${560-i*60},${y+2}h30M${700},${y-1}h70`,3,'#fff')+dz(5,j=>D(`M${450-i*72+j*26},${y+15}h8l-4,${14+j*5%11}Z`,'#CFEAF7',1.6))}
 q+=R(-5,582,910,64,'#F4F8FB',0,2.4)+ln('M40,610q30,-8 60,0M300,622q30,-8 60,0M560,612q30,-8 60,0',2.4,'#B7CEDD');
 
 const rl='M716,214L760,214M716,214L404,470V560';q+='';
 q+=bastonlu({x:572,y:306,s:.53,yon:-1,durus:'ayakta',govde:'yan',yas:'yasli',stil:'kel',sac:'#DFE3E6',kas:'#bbb',biyik:1,palto:'#6A5A4A',giysi:'#8A6A4C',atki:'#D94B45',kasketK:'#7A6A55',altR:'#4B4F5C',yuz:'korkmus',bakis:[280,460]});
 const dr=(d)=>ln(d,11)+ln(d,6,'#7C5236');q+=dr('M690,350V230L470,440V560')+dz(9,i=>D(`M${672-i*23},${251+i*22}h9l-4,${20+(i*5%12)}Z`,'#DDF1FA',1.8));
 q+=kisi({x:160,y:622,s:.94,govde:'yan',yon:1,stil:'kisa',bere2:'#EE8F3F',pon:'#fff',giysi:'#fff',palto:'#5FA552',atki:'#F5C842',altR:'#4A5F86',ayakTip:'bot',ayakkabi:'#7B5B3A',yuz:'saskin',bakis:[520,160]});
 return[900,716,q+'</g>']};
module.exports=L;if(require.main===module)o.baski(L,'/tmp/w/ciz/k04/png',process.argv[2]);
