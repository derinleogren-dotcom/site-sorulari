const{C,Q,A,K,TEN,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,iz,kop,go,n3,pan,kulak,kagit,duman,madalya,gok,cimen}=require('./o.js');const L={};
L['T.D.3.2_O04_y']=()=>{let q=gok(900,620)+A.bulut(90,80,1)+A.bulut(810,90,.9)+A.tepe(900,400,620,'#9CCF80',30)+cimen(900,420,620,'#A5D286',4,30);
 // çadır
 const cat='M450,40C400,130 300,190 178,220H722C600,190 500,130 450,40Z';const go2='M205,214H695L720,500H180Z';
 const dil=[...Array(12)].map((_,i)=>D(`M${205+i*490/12},214L${180+i*45},502H${225+i*45}L${205+(i+1)*490/12},214Z`,i%2?'#fff':'#F2A93B',0)).join('');
 q+=go(450,502,300,14)+clip(go2,dil)+D(go2);
 q+=clip(cat,[...Array(12)].map((_,i)=>D(`M450,40L${178+i*544/12},222H${178+(i+1)*544/12}Z`,i%2?'#fff':'#F2A93B',0)).join('')+D('M450,40C500,130 600,190 722,220H640C560,190 490,130 450,40Z','#000',0,K,'opacity=".08"'))+D(cat);
 q+=[...Array(12)].map((_,i)=>{const a=178+i*544/12,w=544/12;return D(`M${a},218H${a+w}V232Q${a+w/2},262 ${a},232Z`,i%2?'#F2A93B':'#fff',2.2)}).join('');
 q+=ln('M450,42V6',5)+D('M452,8L496,18L452,30Z','#9A78BE',2.2);
 const kapi=(x,c)=>RS(x-52,300,104,204,'#8E5A34',3)+S(`M${x-42},504V312H${x+42}V504Z`,c)+R(x-28,328,56,66,koy(c,.88),3,2)+R(x-28,410,56,76,koy(c,.88),3,2)+O(x+30,410,5,'#F5C842',2);
 q+=kapi(382,'#3F7FC8')+kapi(518,'#D2362F');
 const y=(o)=>kisi({y:566,govde:'yan',...o});
 q+=y({x:276,yon:1,s:.8,stil:'at',sac:'#C98A3E',giysi:'#6BAF5B',altR:'#5B6670',yuz:'mutlu'})+y({x:150,yon:1,s:.8,yas:'yetiskin',stil:'kisa',biyik:1,giysi:'#8E7BB8',altR:'#4B5468',yuz:'normal'});
 q+=y({x:622,yon:-1,s:.8,stil:'dik',giysi:'#F5C842',altR:'#4A5F86',yuz:'mutlu'})+y({x:728,yon:-1,s:.8,yas:'yetiskin',stil:'kut',sac:'#7B4B2C',giysi:'#5AA6A6',alt:'etek',altR:'#7B5B7E',yuz:'mutlu'})+y({x:838,yon:-1,s:.8,stil:'kivir',giysi:'#EFEFEF',cizgi:'#4F8FCB',altR:'#8A5A34',yuz:'normal'});
 return[900,620,q]};
L['T.D.3.2_T08_y']=()=>{const w=900,h=620,zy=330;let q=gok(w,h)+A.gunes(90,80,32)+A.bulut(250,70,.9)+A.tepe(w,zy-10,h,'#93C98A',18)+duman(700,330,1.3,'#8B9197')+duman(800,310,1.15,'#777D84');
 for(let i=0;i<10;i++)q+=A.cam(i*100-6,zy+8,i>5?.75:1.2+(i*7%4)*.1,'#8FC49A');
 q+=A.cam(610,zy+26,1)+A.cam(700,zy+36,1.1)+A.cam(795,zy+40,1.2)+A.cam(885,zy+40,1.35)+A.cam(30,zy+40,2)+A.cam(150,zy+20,1.4)+D(`M-5,${zy+16}Q300,${zy+2} 560,${zy+20}T905,${zy+12}V625H-5Z`,'#A5D286',2.2);
 q+=D(`M420,${zy+14}C520,400 380,460 160,625H640C700,520 620,430 480,${zy+17}Z`,'#E3CFA0',2.4)+A.cim(w,zy+30,h,26,'#8CC56C',5)+A.cicek(720,560,1,'#F5C842')+A.cicek(800,500,.9,'#fff')+A.cicek(60,560,1,'#D9728A');
 q+=kisi({x:300,y:560,s:.9,yas:'yetiskin',stil:'topuz',sac:'#5B3A28',palto:'#4E9A5A',giysi:'#F3E9D2',altR:'#5B6670',yuz:'uzgun',goz:'iri',bakis:[800,160],sag:{hedef:[352,330],el:'tut',dirsek:'asagi',nesne:RS(-11,-40,24,46,'#2f3640',4)+R(-7,-34,16,32,'#BFE5F7',1,1.4)}});
 q+=kisi({x:430,y:584,s:.92,stil:'at',sac:'#7B4B2C',giysi:'#F5C842',kol:'kisa',altR:'#4F78A8',yuz:'korkmus',bakis:[800,160],sag:{isaret:[780,190],uzat:1}});
 return[w,h,q]};
L['T.D.3.2_T44_y']=()=>{let q=A.oda({duzen:3,renk:'yesil',zy:380,h:620,yok:['resim'],perde:'#F2B36B'});
 q+=A.resim(330,90,130,96,O(20,-14,12,'#FBD24A',2)+D('M-60,24C-30,-14 -6,0 10,14Q34,-6 70,24V60H-60Z','#8CC56C',2),'#7B5B3A');
 q+=A.hali(560,612,560,150,['#D9728A','#FBEBCB','#8FB7DA']);
 q+=D('M50,420H200L214,470H30Z','#8E6A4C')+[82,142].map((x,i)=>go(x+8,452,28,5)+G(x,446,1,S('M-14,-22H8L14,-10C28,-7 38,0 38,8H-15Z','#D94B45',-3,-2)+R(-16,6,56,7,'#F4F1EA',3,2.2)+ln('M4,-12l6,7M11,-9l5,5',2.2,'#fff'))).join('');
 // beşik
 q+=go(680,590,190,12)+ln('M520,586Q680,612 840,586',12)+ln('M520,586Q680,612 840,586',7,'#A9713A');
 const cr='#C98F52';q+=RS(512,350,20,232,cr,6)+RS(828,350,20,232,cr,6)+R(530,392,300,14,koy(cr,.85),2)+[560,596,632,668,704,740,776,804].map(x=>R(x,404,9,70,koy(cr,.8),2,2)).join('');
 q+=RS(530,470,300,40,'#fff',8)+Q.bebek({x:672,y:446,s:1.35,giysi:'#F5C842',yuz:'huzur',sac:'#7B4B2C'});
 q+=R(530,476,300,12,cr,2)+[552,592,632,672,712,752,792].map(x=>R(x,488,10,72,cr,2,2.2)).join('')+RS(526,556,308,18,cr,3);
 const b={x:330,y:590,s:.98,durus:'yuru',yon:1,ayakTip:'corap',ayakkabi:'#fff',ayakAci:[16,34],stil:'kisa',giysi:'#4F8FCB',cizgi:'#DCEBF5',altR:'#5B6670',yuz:'normal',ayak:[[38,-20],[-34,-22]]};const n=nokta(b);
 q+=kisi({...b,yakin:{hedef:[n.agiz[0]+3,n.agiz[1]+26],el:'isaret',aci:-168,dirsek:'asagi'},uzak:{yer:[44,60],el:'acik'}});
 return[900,620,q]};
L['T.D.3.3_O02_y']=()=>{let q=A.oda({duzen:2,renk:'seftali',zy:350,h:640,dis:'gece',perde:'#B5484F',yok:['raf','resim'],desen:'cizgi'});
 q+=RS(60,150,130,14,'#A8733F',2)+[[88,'#4F8FCB'],[128,'#F5C842'],[164,'#6BAF5B']].map(([x,c])=>S(`M${x-14},108H${x+14}Q${x+20},128 ${x+11},148H${x-11}Q${x-20},128 ${x-14},108Z`,c)).join('')+A.resim(730,90,120,92,G(0,20,.6,A.cicek(0,20,2,'#D94B45')));
 q+=A.hali(450,632,840,190,['#B5484F','#F1E3C2','#5F8F6A']);
 const k=(o)=>kisi({yas:'yetiskin',s:.82,alt:'elbise',...o});
 q+=k({x:190,y:520,stil:'uzun',sac:'#5B3A28',giysi:'#5AA6A6',puan:'#DDF0EE',yuz:'guler',don:.6})+k({x:618,y:500,stil:'topuz',sac:'#8A5230',giysi:'#8E6FB5',yuz:'konus',don:-.6,kollar:'onde'});
 // gelin
 const g={x:410,y:560,s:.86,yas:'yetiskin',durus:'otur',stil:'uzun',sac:'#3B2A22',giysi:'#F3E2C0',alt:'elbise',yazma:'#C8323A',yuz:'mutlu',ly:.2,dirsek:'asagi',sol:{hedef:[384,410],el:'normal'},sag:{hedef:[436,410],el:'normal'}};const p=parcalar(g),n=nokta(g).bas;
 const ort='M-54,-20C-60,-86 60,-86 54,-20C66,40 96,90 104,190Q0,214 -104,190C-96,90 -66,40 -54,-20Z';
 q+=G(410,560,1,A.sanOn(0,0,1.28,'#A8733F'))+G(n[0],n[1],.95,S(ort,'#C8323A')+clip(ort,ln('M-100,176Q0,200 100,176',7,'#F5C842')))+p.arka+p.govde+p.bas+G(n[0],n[1],.95,['',1].map((_,i)=>`<g transform="scale(${i?-1:1},1)">`+S('M-40,-30C-58,-10 -52,40 -62,70C-74,104 -92,140 -98,186L-60,192C-58,150 -44,110 -38,74C-34,50 -48,20 -40,-30Z','#C8323A',-4,-3)+[[-60,100],[-72,130],[-78,162],[-50,60]].map(([x,y])=>O(x,y,4,'#F5C842',1.5)).join('')+'</g>').join(''))+p.kol;
 // tepsili kadın
 const mum=(x,y)=>RS(x-6,y-30,12,30,'#FBF3DF',1,-3,0,2.2)+D(`M${x},${y-54}C${x+9},${y-42} ${x+7},${y-32} ${x},${y-32}C${x-7},${y-32} ${x-9},${y-42} ${x},${y-54}Z`,'#F6A93B',2);
 const t={x:766,y:560,s:.88,yas:'yetiskin',alt:'elbise',stil:'at',sac:'#C98A3E',giysi:'#4A78B5',yuz:'mutlu',don:-.5,ly:.3,sol:{hedef:[704,346],el:'kavra',aci:-60,dirsek:'asagi'},sag:{hedef:[828,346],el:'kavra',aci:60,dirsek:'asagi'}};const tp=parcalar(t);
 q+=tp.arka+tp.govde+tp.bas+ES(766,344,78,17,'#C4703A',-4,-4)+E(766,341,64,11,'#DB8B53',2)+[733,755,777,799].map((x,i)=>mum(x,i%2?345:338)).join('')+tp.kol;
 q+=kisi({x:180,y:616,s:.74,durus:'bagdas',stil:'kivir',giysi:'#4F8FCB',altR:'#5B6670',yuz:'guler',don:.6,ly:-.4})+kisi({x:612,y:618,s:.74,durus:'bagdas',stil:'orgu',sac:'#7B4B2C',giysi:'#F29BB2',altR:'#6A7FA8',yuz:'mutlu',don:-.6,ly:-.4});
 q+=go(286,618,46,7)+[[-24,-26],[-8,-32],[10,-31],[24,-26],[0,-24],[-14,-22],[14,-22]].map(([a,b],i)=>ES(286+a,612+b,9,7,i%2?'#C98F52':'#E4C08A',-2,-2,1.8)).join('')+S('M244,586H328C324,610 308,618 286,618C264,618 248,610 244,586Z','#6FA8C9');
 return[900,640,q]};
L['T.D.3.3_T06_y']=()=>pan([(w,h)=>gok(w,h)+A.gunes(236,60,24)+A.bulut(80,70,.7)+R(0,210,w,h,'#4F9FD0',0,0)+ln(`M0,210H${w}`,2.2)+D('M0,212Q30,184 66,196T130,212Z','#8FC49A',2)
  +G(144,278,1,S('M-128,-30H116L96,34H-104Z','#fff',-8,-6)+D('M-114,8H104L96,34H-104Z','#D94B45',2.4)+RS(-104,-66,190,36,'#fff',4)+RS(-84,-100,140,34,'#fff',4)+RS(4,-134,48,34,'#fff',4)+R(10,-126,36,14,'#8FD0EA',2,2)+[-94,-68,-42,-16,10,36,60].map(x=>R(x,-56,17,15,'#8FD0EA',2,2)).join('')+[-74,-48,-22,4,30].map(x=>R(x,-90,17,14,'#8FD0EA',2,2)).join('')+RS(-52,-144,30,44,'#F2A93B',2)+R(-52,-144,30,11,'#3b4248',1,2)+ln('M28,-134V-160',4)+[-90,-60,60,90].map(x=>O(x,-10,7,'#8FD0EA',2)).join(''))
  +D(`M-5,306Q20,296 45,306T95,306T145,306T195,306T245,306T295,306V${h}H-5Z`,'#3F8FC4',2.4)+ln('M30,340q10,-8 20,0t20,0M170,350q10,-8 20,0t20,0M90,376q10,-8 20,0t20,0',3,'#fff'),
 (w,h)=>gok(w,h)+A.bulut(60,60,.7)+D(`M60,310C110,180 150,70 220,50C260,60 290,90 300,120V320H60Z`,'#5FA05A',2.6)+D('M220,50C260,60 290,90 300,120V320H250C262,200 250,110 220,50Z','#4C8A4A',0)+A.cam(120,250,.42)+A.cam(256,150,.4)+A.cam(180,140,.36)+D(`M-5,300H${w+5}V${h}H-5Z`,'#A5D286',2.2)
  +D('M174,318V222C176,166 276,166 280,222V318Z','#B9B2A6')+D('M190,318V228C194,184 262,184 264,228V318Z','#20242a')+ln('M178,206l14,6M196,184l10,12M226,176v14M256,184l-8,12M276,206l-12,6',2)
  +R(-5,316,300,14,'#B8A78A',0,2)+ln([...Array(13)].map((_,i)=>`M${4+i*24},332v8`).join(''),7,'#7B5230')+ln('M-5,330H300',6)+ln('M-5,330H300',3,'#C9CDD1')
  +clip('M-10,150H236V330H-10Z',G(0,322,1,RS(-60,-104,136,92,'#D2362F',6)+S('M84,-12V-104H170C204,-104 220,-66 228,-34Q230,-12 214,-12Z','#D2362F')+R(-60,-46,136,10,'#fff',0,2)+D('M84,-46H224L228,-36H84Z','#fff',2)+[-50,-10,30].map(x=>R(x,-92,30,32,'#BFE5F7',3,2.2)).join('')+[96,132].map(x=>R(x,-92,28,32,'#BFE5F7',3,2.2)).join('')+D('M170,-94C190,-92 200,-76 206,-58H170Z','#BFE5F7',2.2)+R(74,-90,12,74,'#555',0,2)+[-40,-14,34,60,104,130,186].map(x=>O(x,-4,11,'#4b535b')+O(x,-4,4,'#C9CDD1',1.6)).join('')+E(218,-28,5,7,'#FFE98A',2)))+R(263,222,3,96,'#20242a',0,0),
 (w,h)=>gok(w,h)+A.bulut(230,70,.6)+A.bulut(50,150,.5)+D(`M-5,262L50,214L96,250L150,206L220,256L294,212V${h}H-5Z`,'#A9C7A0',2.2)+D(`M-5,300Q80,268 160,300T294,290V${h}H-5Z`,'#8CC56C',2.2)+D(`M130,${h}C160,370 90,350 140,326S170,306 160,300C186,316 180,324 164,336S196,372 184,${h}Z`,'#7FC0E2',2)+A.agac(40,360,.4)+A.agac(250,376,.46)+A.agac(228,330,.28)+(()=>{const b='M144,34C214,34 238,92 226,132C216,164 186,190 172,214H116C102,190 72,164 62,132C50,92 74,34 144,34Z';const c=['#D94B45','#F5C842','#4F8FCB','#6BAF5B','#EE8F3F','#9A78BE'];return ln('M118,214L124,244M170,214L164,244',3)+clip(b,[...Array(6)].map((_,i)=>{const a=-3+i;const X=t=>144+t*30;return D(`M144,20C${144+a*46},60 ${144+a*46},150 ${X(a*.32)},220H${X((a+1)*.32)}C${144+(a+1)*46},150 ${144+(a+1)*46},60 144,20Z`,c[i],2)}).join(''))+D(b)+R(114,210,60,9,'#8E5A34',2,2)+RS(120,242,48,34,'#C98F52',5)+ln('M122,252H166M122,263H166M134,244v30M152,244v30',1.8,'#8A5F35')})()],n3,400);
L['T.D.3.3_T14_y']=()=>{let q=A.okulBahcesi({duzen:2,h:620,zy:330,zeminR:'#A5D286'});q+=A.cim(900,350,620,24,'#8CC56C',3)+D('M-5,560Q450,520 905,560V625H-5Z','#D98B5F',2.4)+ln('M-5,588Q450,548 905,588',4,'#fff');
 const bl=(x,y,w,t)=>D(`M${x},${y}l16,-18H${x+w-(t==1?16:0)+(t==1?0:0)}l${t==1?16:0},18Z`,'#fff')+RS(x,y,w,t,'#F4F6F8',2,-5,0);
 const b=(x,y,w,h)=>D(`M${x},${y}L${x+16},${y-22}H${x+w-16}L${x+w},${y}Z`,'#fff')+RS(x,y,w,h,'#ECEFF2',2,-8,0);
 q+=go(450,580,330,14)+b(160,470,196,108)+b(544,530,196,48)+b(352,398,196,180);
 const m=(o)=>{const k={s:.76,kol:'kisa',altR:'#3b4654',alt:'sort',yuz:'guler',ayakkabi:'#fff',corap:'#fff',...o};return kisi(k)+madalya(k)};
 q+=m({x:258,y:462,stil:'kut',sac:'#3B2A22',giysi:'#F5C842',don:.4,sag:{},sol:{hedef:[206,166],el:'acik',aci:170}})+m({x:642,y:522,stil:'orgu',sac:'#C98A3E',giysi:'#3F7FC8',don:-.4})+m({x:450,y:390,stil:'at',sac:'#7B4B2C',giysi:'#4FA254',sol:{yer:[-46,-66],el:'acik',aci:170},sag:{yer:[46,-66],el:'acik',aci:-170}});
 return[900,620,q]};
L['T.D.3.3_T31_y']=()=>{let q=gok(900,620)+A.gunes(90,80,34)+A.bulut(250,90,.8);
 const bk=(x,y,k,c)=>G(x,y,k,S('M-62,22C-92,22 -90,-12 -62,-12C-58,-44 -18,-48 -2,-28C16,-48 58,-38 54,-8C84,-10 86,22 58,22Z',c,-4,-7,2.4,koy(c,.8)));
 q+=D('M520,-5C560,80 540,190 600,350H905V-5Z','#8D9AA8',0)+bk(620,60,1.6,'#5B6673')+bk(840,60,2,'#4B5562')+bk(700,130,2,'#3F4854')+bk(850,180,1.7,'#3F4854')+D('M742,160L700,226H728L706,292L772,208H742L766,160Z','#FBD24A');
 const dal=(y,a,p,c,f)=>{let d=`M-20,${y}`;for(let x=-20;x<920;x+=p)d+=`Q${x+p*.3},${y-a*1.5} ${x+p*.62},${y-a}T${x+p},${y}`;return D(d+'V630H-20Z',c,2.4)};
 q+=dal(330,18,130,'#5FA9D0')+dal(380,22,150,'#4C97C2');
 // kişiler
 const s=.8;const kp=parcalar({x:470,y:640,s,yas:'yetiskin',stil:'kisa',sac:'#F1F1EE',kas:'#bbb',sakal:1,kaptan:1,giysi:'#2F4472',yuz:'konus',bakis:[760,90],golge:false,sag:{isaret:[720,150],uzat:1},sol:{hedef:[400,452],el:'kavra'}});
 const c1=parcalar({x:300,y:652,s,stil:'kut',sac:'#7B4B2C',giysi:'#D9728A',yuz:'saskin',bakis:[470,230],golge:false}),c2=parcalar({x:616,y:652,s,stil:'dik',giysi:'#F5C842',yuz:'korkmus',bakis:[470,230],golge:false});
 q+=D('M150,470C300,496 600,496 780,456L770,500H160Z','#7A4B28');for(const p of[kp,c1,c2])q+=p.arka+p.govde+p.bas+p.kol;
 const ag='M176,470C190,440 240,430 268,452C290,470 268,520 240,540C214,552 190,530 176,470Z';
 q+=S('M120,456C300,500 600,500 812,436C800,520 760,572 720,590H222C170,570 134,520 120,456Z','#B9773F',-8,-8)+ln('M134,496C300,532 600,532 800,480M156,536C300,560 600,560 774,524',2.4,'#7A4B28')+ln('M118,456C300,500 600,500 814,436',9)+ln('M118,456C300,500 600,500 814,436',4.6,'#E3B071');
 q+=D(ag,'#D9E6E3')+clip(ag,ln([...Array(16)].map((_,i)=>`M${140+i*11},430l-50,120M${100+i*11},430l50,120`).join(''),1.8,'#4F7F7A'))+D(ag)+[[184,484],[196,514],[216,538]].map(([x,y])=>O(x,y,6,'#D94B45',2)).join('');
 q+=dal(568,20,170,'#3F88B4')+ln('M60,600q14,-10 28,0t28,0M420,604q14,-10 28,0t28,0M700,600q14,-10 28,0t28,0',3.2,'#fff');
 return[900,620,q]};
const kerem={stil:'kisa',sac:'#241F1D'};
const agacli=(w,h,y)=>gok(w,h)+A.bulut(w*.7,60,.6)+A.tepe(w,y-4,h,'#97C97C',16)+cimen(w,y+8,h,'#A5D286',5,14);
L['T.D.3.3_T40_y']=()=>pan([(w,h)=>{let q=A.duvar(w,h,290,'#DCEBF5','#C99560',{desen:'cizgi'})+A.dolap(8,320,64,150,'#C98F52');q+=G(40,170,.6,A.saksi(0,0,1,'#D9728A'));const m=[218,96];const k={x:124,y:380,s:.8,govde:'yan',yon:1,...kerem,giysi:'#F2F2F2',altR:'#5B7FB0',yuz:'mutlu',bakis:m,ayakTip:'terlik',ayakkabi:'#7B5B3A'};
  q+=O(m[0],m[1]-4,4,'#6E767E',2)+ln(`M${m[0]},${m[1]-2}L${m[0]-15},${m[1]+52}M${m[0]},${m[1]-2}L${m[0]+15},${m[1]+52}M${m[0]-15},${m[1]+52}L${m[0]},${m[1]+72}L${m[0]+15},${m[1]+52}`,11)+ln(`M${m[0]},${m[1]-2}L${m[0]-15},${m[1]+52}M${m[0]},${m[1]-2}L${m[0]+15},${m[1]+52}M${m[0]-15},${m[1]+52}L${m[0]},${m[1]+72}L${m[0]+15},${m[1]+52}`,6.5,'#D2362F')+ES(m[0],m[1]+92,24,24,'#F5C842',-4,-4)+O(m[0],m[1]+92,15,'none',2.2,'')+O(m[0],m[1]+92,6,'#E3AE2B',1.8);
  return q+kisi({...k,yakin:{hedef:[m[0]-12,m[1]+14],el:'tut'},uzak:{hedef:[m[0]-22,m[1]+58],el:'tut'}})},
 (w,h)=>agacli(w,h,220)+A.agac(44,262,1)+A.cam(130,240,.8)+A.agac(256,268,.9,'#7FBF63')+D(`M-5,330Q${w/2},306 ${w+5},334V${h}H-5Z`,'#EAD9B4',2.2)+kisi({x:138,y:372,s:.74,durus:'kos',yon:1,...kerem,giysi:'#8E98A3',kol:'kisa',alt:'sort',altR:'#3b4654',yuz:'zor',goz:'acik',ayakkabi:'#D94B45',corap:'#fff'})+D('M98,72q-9,14 0,18q9,-4 0,-18ZM80,104q-8,12 0,16q8,-4 0,-16ZM196,62q-8,12 0,16q8,-4 0,-16Z','#8FCBEA',2),
 (w,h)=>agacli(w,h,170)+A.cit(-6,w+6,196,36)+D(`M-5,206H${w+5}V${h}H-5Z`,'#D98B5F',2.4)+ln(`M-5,250H${w+5}M-5,310H${w+5}`,4,'#fff')+kisi({x:44,y:270,s:.5,durus:'kos',yon:1,stil:'kivir',giysi:'#4F8FCB',kol:'kisa',alt:'sort',altR:'#3b4654',yuz:'zor'})+kisi({x:112,y:300,s:.52,durus:'kos',yon:1,stil:'dik',sac:'#C98A3E',giysi:'#F5C842',kol:'kisa',alt:'sort',altR:'#6A5A7E',yuz:'zor'})+ln('M262,140V350',9)+ln('M262,140V350',5,'#D94B45')+kisi({x:182,y:384,s:.72,durus:'kos',yon:1,...kerem,giysi:'#8E98A3',kol:'kisa',alt:'sort',altR:'#3b4654',yuz:'guler',ayakkabi:'#D94B45',corap:'#fff',yakin:{yer:[84,-74],el:'acik',k:.95},uzak:{yer:[-52,-108],el:'acik',kat:'arka'}})+D('M262,196C240,210 226,224 214,216C196,214 184,226 170,222C156,218 140,234 122,226L124,238C142,246 156,232 170,234C186,238 198,226 212,230C228,236 244,222 262,208Z','#fff',2.2)],n3,400);
const sepya=s=>s.replace(/#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b(?!\))/g,(m,h)=>{if(h.length==3)h=[...h].map(c=>c+c).join('');const[r,g,b]=[0,2,4].map(i=>parseInt(h.substr(i,2),16));const v=(r*.3+g*.59+b*.11)/255,a=.18+v*.8;return'#'+[238*a+8,214*a+4,176*a].map(x=>Math.min(255,Math.round(x)).toString(16).padStart(2,'0')).join('')});
L['T.D.3.3_T46_y']=()=>pan([(w,h)=>{let q=gok(w,h)+A.bulut(330,60,.8)+[[60,150,96,'#D9C3A0'],[196,130,80,'#E8D8BC'],[330,140,92,'#CDB58E'],[430,90,80,'#E0CDA8']].map(([x,ww,hh,c])=>{const y=262;return RS(x-ww/2,y-hh,ww,hh,c,0)+S(`M${x-ww/2-14},${y-hh+4}L${x-ww*.3},${y-hh-34}H${x+ww*.3}L${x+ww/2+14},${y-hh+4}Z`,'#8E5A3C')+ln([1,2,3,4].map(i=>`M${x-ww/2},${y-hh*i/5}h${ww}`).join(''),1.5,'#9A7F58')+[-.25,.25].map(a=>RS(x+a*ww-11,y-hh*.74,22,28,'#6E5A44',1)+ln(`M${x+a*ww},${y-hh*.74}v28M${x+a*ww-11},${y-hh*.74+14}h22`,2,'#E8D8BC')).join('')+RS(x-11,y-38,22,38,'#7A5234',1)}).join('')+D(`M-5,262H${w+5}V${h}H-5Z`,'#D3B98E',2.2)+[[60,360],[150,390],[300,400],[390,350],[90,310],[250,300]].map(([x,y])=>ES(x,y,9,5,'#B59A70',-2,-2,1.8)+ln(`M${x+20},${y+12}q14,-5 28,0`,2,'#A98D62')).join('')+A.agacBuyuk(w/2-20,346,.62);
   q+=go(372,386,60,8)+RS(334,262,76,122,'#C9C3B8',4)+S('M326,266Q372,216 418,266Z','#B9B2A6')+D('M348,336V300Q372,272 396,300V336Z','#A69E90',2.2)+ln('M372,306v8q0,6 8,6',6)+ln('M372,306v8q0,6 8,6',3,'#F5C842')+ln('M380,324v24',4,'#fff')+RS(320,350,104,34,'#D6D0C4',4)+E(372,353,42,7,'#8FC7DE',2);return sepya(q)},
 (w,h)=>gok(w,h)+A.bulut(330,40,.7)+A.apart(-20,262,130,3,3,{f:'#F0C98C',balkon:1,kh:78})+A.apart(118,262,120,2,3,{f:'#BFD0E6',kh:82})+A.apart(246,262,110,3,2,{f:'#E3A79B',balkon:1,kh:74})+A.apart(364,262,120,2,3,{f:'#BFD8CE',kh:88})+R(-5,262,w+10,h,'#D6D0C6',0,2.4)+ln([...Array(15)].map((_,i)=>`M${w/2+(i-7)*36},262L${w/2+(i-7)*80},${h}`).join('')+'M0,284H440M0,316H440M0,358H440',1.6,'#B5AEA2')+E(w/2-20,346,64,16,'#8A6A4A',2.4)+A.agacBuyuk(w/2-20,346,.62)+A.bank(366,392,.42)],['Eski fotoğraf','Yeni fotoğraf'],420);
module.exports=L;if(require.main===module)Q.baski(L,'/tmp/w/ciz/k05/png',process.argv[2]);
