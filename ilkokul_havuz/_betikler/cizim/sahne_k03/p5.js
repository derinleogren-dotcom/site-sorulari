const{A,H,Q}=require('./h.js');const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,kucakta,bisiklet,elele,sanArka}=Q;const go=H.go;const L={};
const kask=()=>0;const kemer=(o,s=1)=>'';
L['HB.3.2.3_T04_y']=()=>{const w=1000,h=620;let q=H.cadde({w,h,zy:230,y1:280,y2:480,t:2});
 q+=kisi({x:884,y:276,s:.46,stil:'at',giysi:'#F5C842',altR:'#8E5A6E',yuz:'normal',don:-.3});
 q+=H.kmon(560,452,.86)+ln('M196,250l-26,-6M196,300h-28M200,346l-26,8',3.4);
 q+=H.top(150,452,20)+kisi({x:104,y:470,s:.62,durus:'comel',yon:1,stil:'dik',giysi:'#D94B45',yuz:'normal',goz:'asagi',yakin:{hedef:[146,436],el:'acik'},uzak:{hedef:[158,434],el:'acik'}});
 q+=kisi({x:610,y:596,s:.62,durus:'yuru',yon:1,stil:'kivir',giysi:'#5FA552',altR:'#5B6670',yuz:'mutlu',golge:true}).replace('','');return[w,h,q]};
L['HB.3.2.3_T15_y']=()=>{const w=920,h=620;let q=A.sinif({w,h,duzen:1,renk:'yesil',tahta:'yesil',t:3});
 q+=kisi({x:180,y:560,s:.84,stil:'orgu',giysi:'#EE8F3F',yuz:'saskin',bakis:[620,440]})+kisi({x:400,y:560,s:.84,stil:'kivir',giysi:'#9A78BE',yuz:'mutlu',bakis:[620,440]});
 q+=kisi({x:800,y:566,s:.9,stil:'dik',giysi:'#4F8FCB',kol:'kisa',yuz:'konus',don:-.4,ly:.4,sol:{isaret:[690,430]}});
 q+=A.masa(460,416,900,130,60,'#DDB074');const tep=(x)=>go(x,522,150,10)+D(`M${x-150},500L${x-122},440H${x+122}L${x+150},500Q${x+150},512 ${x+140},512H${x-140}Q${x-150},512 ${x-150},500Z`,'#fff')+D(`M${x-130},496L${x-108},450H${x+108}L${x+130},496Z`,'#EEF2F5',2);
 q+=tep(230)+tep(620);
 q+=D('M140,482C130,462 170,452 200,460C220,446 270,448 290,460C330,456 336,482 310,488C290,500 240,496 220,492C190,500 150,498 140,482Z','#E7F0EE',2)+ES(240,470,36,15,'#F6B52E')+E(230,464,9,4,'#fff',0);
 q+=S('M150,474C146,446 166,428 184,436L176,446L190,452L180,462L188,474Q168,484 150,474Z','#F3DEC2',-2,-2)+S('M308,476C322,456 316,434 296,434L300,446L286,452L298,460L290,474Z','#F3DEC2',-2,-2);
 q+=S('M544,430C538,494 566,500 620,500C674,500 702,494 696,430Z','#F5C842',-8,-4)+[[566,456],[590,478],[628,470],[660,482],[678,452],[610,452],[644,450]].map(([x,y])=>E(x,y,4.5,3,'#C99B1E',0)).join('')+E(620,430,76,20,koy('#F5C842',.85))+S('M582,428C580,378 602,346 620,346C638,346 660,378 658,428Q620,446 582,428Z','#F6E4CB',-7,-3)+ln('M600,386q4,-16 12,-22',3,'#fff')+D('M544,430C546,444 580,450 620,450C660,450 694,444 696,430C690,440 660,444 620,444C580,444 550,440 544,430Z','#F5C842');return[w,h,q]};
L['HB.3.2.3_T16_y']=()=>{const w=940,h=620;let q=A.park({w,h,zy:170,duzen:3,yok:['yol','cicek']});
 q+=A.bank(180,262,.66,'#A8733F')+kisi({x:180,y:264,s:.5,yas:'yetiskin',durus:'otur',otur:96,stil:'kisa',biyik:1,giysi:'#8E5A6E',yuz:'normal',bakis:[500,400]});
 q+=R(-5,372,w+10,14,'#EDEAE3',0,2.2)+R(-5,386,w+10,239,'#80868C',0)+ln([0,1,2,3,4,5,6].map(i=>`M${20+i*140},512h70`).join(''),7,'#fff');
 q+=H.araba(780,560,1,'#4F8FCB',{yon:-1,sur:{stil:'kut',giysi:'#EE8F3F',yuz:'saskin'}})+ln('M560,470h-0',0);
 q+=go(410,540,34)+H.top(410,512,31)+ln('M352,500q-14,10 -10,24M340,486q-22,14 -16,42',3.4,'#fff');
 q+=kisi({x:352,y:376,s:.74,stil:'kisa',sac:'#7B4B2C',giysi:'#EE8F3F',kol:'kisa',yuz:'saskin',bakis:[410,520],sol:{yer:[-62,64],el:'acik',aci:30},sag:{yer:[66,60],el:'acik',aci:-30}});return[w,h,q]};
L['HB.3.2.3_T18_y']=()=>{const w=940,h=620;let q=A.sokak({w,h,zy:300,duzen:2,t:3})+R(-5,470,w+10,14,'#EDEAE3',0,2.2)+R(-5,484,w+10,140,'#80868C',0)+ln([0,1,2,3,4,5,6].map(i=>`M${40+i*140},600h70`).join(''),7,'#fff');
 q+=kisi({x:330,y:420,s:.72,durus:'yuru',yon:1,stil:'kut',giysi:'#5FA552',alt:'elbise',altR:'#5FA552',canta:'#F5C842',yuz:'mutlu'});
 q+=H.araba(746,590,.88,'#8E5A6E',{yon:-1,sur:{stil:'kel',biyik:1,giysi:'#4B535B',yuz:'saskin'}});
 const o={x:430,y:480,s:.8,durus:'yuru',yon:1,eg:6,egBas:20,stil:'at',sac:'#7B4B2C',giysi:'#F29BB2',canta:'#4F8FCB',altR:'#4B535B',yuz:'mutlu',goz:'asagi',ly:.9,ayak:[[-34,0],[46,14]]};const n=nokta(o).gogus;q+=kisi({...o,uzak:{hedef:[n[0]+70,n[1]+12],el:'tut',aci:-120},yakin:{hedef:[n[0]+64,n[1]+22],el:'tut',aci:-120,nesne:G(6,-14,1,H.telefon(1,28))}});return[w,h,q]};
L['HB.3.2.3_T19_y']=()=>{const w=980,h=620;let q=R(0,0,w,h,'#F5C842',0,0)+R(0,0,w,54,'#EDE6D6',0)+R(0,350,w,150,'#E3B432',0)+R(0,490,w,140,'#7A828A',0)+ln('M0,520H980M0,560H980',2,'#6A727A');
 const pen=(x,wd,ac)=>{const d=rr(x,90,wd,190,18);return clip(d,R(x,90,wd,190,'#CDEBFA',0,0)+A.tepe(2000,250,300,'#A5D286',20)+[x+30,x+150].map((a,i)=>A.agac(a,276,.72)).join('')+ln(`M${x+20},150h60M${x+90},190h70M${x+40},226h46`,4,'#fff'))+D(d,'none',9)+D(d,'none',4,'#9AA3AA')};
 q+=pen(30,250)+pen(330,280)+pen(660,290);q+='<g opacity=".55">'+R(474,96,130,178,'#8FB3C6',0,0)+'</g>'+RS(468,92,12,186,'#9AA3AA',2)+ln('M500,170l40,-46M530,180l30,-34',4,'#fff')+ln('M352,210q14,-8 28,0M346,236q14,-8 28,0',3.4,'#fff');
 // koltuklar yandan: 
 const kol=(x,f='#4F8FCB')=>RS(x-6,470,120,18,'#5B6670',3)+RS(x+4,486,12,50,'#5B6670',2)+RS(x+90,486,12,50,'#5B6670',2)+S(`M${x-34},290Q${x-38},270 ${x-16},270Q${x+4},270 ${x+8},292L${x+22},430H${x-16}Z`,f)+RS(x-16,424,142,48,koy(f,.92),14);
 // sol: ayakta
 q+=kol(236);q+=kisi({x:130,y:592,s:.96,durus:'ayakta',govde:'yan',yon:1,eg:6,stil:'dik',giysi:'#D94B45',kol:'kisa',altR:'#4B535B',yuz:'mutlu',yakin:{hedef:[222,292],el:'kavra',aci:-90},uzak:{gizle:1}});
 // orta: koltukta dizleri üstünde, kolu camdan dışarı
 q+=kol(470,'#4F8FCB');const o={x:520,y:428,s:.86,durus:'topuk',yon:-1,stil:'at',giysi:'#9A78BE',kol:'kisa',altR:'#5B6670',yuz:'guler',golge:false};
 q+=kisi({...o,durus:'diz',yon:-1,yakin:{hedef:[404,206],el:'acik',aci:110},uzak:{gizle:1}});q+=ln('M352,160q-16,10 -18,26M348,220q-14,-2 -20,-14',0);
 // sağ: kemerli
 const s={x:800,y:536,s:.92,durus:'oturYan',yon:1,otur:104,stil:'kivir',giysi:'#5FA552',kol:'kisa',altR:'#4A5B86',yuz:'mutlu',golge:false,don:.2};const p=parcalar(s);const kd='M764,306L786,318L838,424M760,440L838,424';q+=kol(780)+p.arka+p.govde+ln(kd,16)+ln(kd,10,'#F4F6F7')+RS(826,412,22,22,'#D94B45',3)+p.bas+p.kol;return[w,h,q]};
const kemerYan=(o)=>{const n=nokta(o),s=o.s,c='#2b2f34';const g=n.gogus,b=n.bel;return''};
module.exports=L;module.exports.kemerYan=kemerYan;delete L.kemerYan;
