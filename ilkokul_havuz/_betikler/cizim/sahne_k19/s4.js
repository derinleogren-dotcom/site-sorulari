const{Q,A,N,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta,kucakta,ver,baski}=require('./b.js');const L={};
L['Y.4.2.6_O01_y']=()=>{let q=A.duvar(900,620,350,'#E1EFD9','#D0A878',{desen:'lambri',ah:110})+O(250,150,74,'#fff',2.6)+clip(el(250,150,62,62),A.dis(186,86,128,128,'yaz'))+O(250,150,62,'none',2.6)+ln('M250,88V212M188,150H312',5,'#fff')+ln('M250,88V212M188,150H312',1.4)+A.resim(380,70,100,80,O(0,4,18,'#F29BB2',2))+A.saksi(866,378,1);
 q+=E(420,520,430,84,'#C3A6DC')+E(420,520,392,68,'#D9C6EA',2);
 // alçak raf + radyo
 q+=RS(30,300,260,110,'#C08A50',3)+R(44,314,232,84,'#7B5530',1,2)+A.kitap(50,398,100,66,2)+N.kitaplar(210,398,['#4F8FCB','#F5C842','#D94B45'],70,1);
 const rd=G(222,300,1,RS(-54,-64,108,62,'#D94B45',8)+O(-24,-30,18,'#EDE3D0')+O(-24,-30,7,'#8D949B',1.8)+R(6,-50,38,16,'#FBF3DF',2,1.8)+O(16,-18,5.5,'#F5C842',1.8)+O(34,-18,5.5,'#F5C842',1.8)+ln('M30,-64L62,-104',3.4)+O(62,-104,3,'#C9CDD1',1.6));q+=rd+N.ses(286,262,.95)+N.ses(160,262,.95,-1);
 q+=kisi({x:112,y:556,s:.84,durus:'bagdas',stil:'dik',sac:'#46342A',giysi:'#F1E3C2',ekose:'#4F8FCB',altR:'#5a4636',yuz:'guler',goz:'kapa',egBas:9,don:.4})+ln('M52,268q-10,8 -10,20M176,262q10,8 10,20',2.6,'#5B6670');
 // minder + yatan kız
 const m=S('M318,520C304,470 330,452 380,456H640C690,452 712,478 700,522C700,560 670,566 640,562H372C340,566 316,560 318,520Z','#EE8F3F',-7,-7)+ln('M340,480q12,20 6,60M676,480q-12,20 -6,60',2.2,'#A85F22')+S('M326,462C322,434 352,428 380,432C412,428 432,438 430,460C428,480 404,478 380,478C352,480 330,480 326,462Z','#fff',-4,-4,2.4,'#DCE3EA');
 q+=m+kisi({x:548,y:496,s:.84,durus:'yat',yon:1,golge:false,stil:'at',sac:'#7B4B2C',giysi:'#F5C842',altR:'#4F8FCB',ayakTip:'corap',ayakkabi:'#EDEFF2',bas:'yan',yuz:'uzgun',goz:'sik',yakin:{hedef:[402,448],el:'normal',aci:110},uzak:{yer:[10,40]}});
 q+=kisi({x:796,y:586,s:.86,govde:'yan',yon:-1,stil:'yan',sac:'#2f2622',giysi:'#C0504A',altR:'#C0504A',seritY:1,yuz:'guler',don:-.8,ayak:[[24,-8],[-16,-8]],yakin:{hedef:[700,330],el:'acik',aci:120},uzak:{yer:[36,60]}})+N.basket(560,250,24)+ln('M600,262q24,10 44,36M588,232l14,-10M592,282l14,12',2.8,'#5B6670')+ln('M548,212l-6,-14M530,224l-12,-8M528,262l-14,6',2.6,'#5B6670');
 return[900,620,q]};
L['Y.4.2.6_O02_y']=()=>{let q=R(0,0,900,620,'#7A4A5C',0,0)+[0,1,2,3,4,5,6,7,8].map(i=>R(i*104+10,0,50,400,'#865467',0,0)).join('')+R(-5,392,910,235,'#C9A27A',0,2.4)+ln('M0,436H900M0,496H900M0,566H900M150,392L60,620M330,392L280,620M520,392L520,620M700,392L760,620',1.7,'#AC855E');
 for(const[i,c]of[[0,'#4F8FCB'],[1,'#F2A93B'],[2,'#6BAF5B']]){const x=420+i*150;q+=RS(x,60,112,156,'#F5C842',3)+R(x+9,69,94,138,c,1,2)+[D('M20,120L56,40L92,120Z','#fff',2)+O(74,40,11,'#FBE28A',2),S('M56,34C84,40 86,80 56,116C26,80 28,40 56,34Z','#D94B45',-3,-3,2.2)+O(46,64,5,'#222',0)+O(66,64,5,'#222',0)+ln('M44,84q12,9 24,0',3),D('M26,110Q30,60 56,56Q82,60 86,110Z','#8E6BB0',2)+O(56,48,16,'#F8D3AE',2)+D('M38,42L56,14L74,42Z','#D94B45',2)][i].replace(/^/,`<g transform="translate(${x},70)">`)+'</g>'}
 // gişe
 q+=RS(-10,70,232,470,'#C0504A',4)+R(-10,300,232,22,'#fff',0,2.4)+RS(18,120,176,180,'#A8733F',3)+R(30,132,152,156,'#D8EEF6',1,2)+S('M-14,70H226V44Q206,26 186,44Q166,26 146,44Q126,26 106,44Q86,26 66,44Q46,26 26,44Q6,26 -14,44Z','#F5C842',-3,-4)+[0,1,2,3,4,5].map(i=>O(10+i*40,58,5,'#fff',1.8)).join('');
 q+=G(100,430,1,rot(-10,RS(-40,-24,80,48,'#FBE9B0',3)+D('M-40,-6a8,8 0 0 1 0,14M40,-6a8,8 0 0 0 0,14','#C0504A',2)+D('M0,-14L4,-4L15,-3L7,4L10,14L0,8L-10,14L-7,4L-15,-3L-4,-4Z','#F2913A',1.8)));
 q+=clip(rr(30,132,152,156),D('M66,288V240Q104,214 142,240V288Z','#5AA6A6')+D('M84,168Q104,146 124,168V214Q104,234 84,214Z','#8FB0BD',0)).slice(0,0);
 const y=584,s=.78;
 q+=kisi({x:392,y,s,yas:'yetiskin',stil:'kisa',sac:'#46342A',biyik:1,giysi:'#6F8F6A',yaka:'gomlek',altR:'#4B535B',don:-.9,ly:.4,yuz:'saskin',sol:{yer:[-46,70],el:'acik',aci:40},sag:{yer:[44,80],el:'acik',aci:-30}});
 q+=kisi({x:532,y,s,yas:'yetiskin',stil:'uzun',sac:'#7B4B2C',giysi:'#F2A93B',alt:'etek',altR:'#6E5A86',don:-.7,yuz:'normal'});
 q+=kisi({x:668,y,s,yas:'yetiskin',stil:'kel',sac:'#8A8F94',gozluk:1,giysi:'#7B8FB8',altR:'#5a4636',don:-.7,yuz:'normal',kollar:'arkada'});
 q+=kisi({x:804,y:y+6,s:.8,stil:'kuyruk',sac:'#46342A',giysi:'#D94B45',altR:'#4A5F86',don:-.7,yuz:'mutlu',sol:{hedef:[770,436],el:'tut',aci:90,dirsek:'asagi',nesne:R(-15,-14,30,17,'#A9D29A',2,2)+O(0,-5,5,'#fff',1.6)}});
 q+=kisi({x:270,y:y+8,s:.78,govde:'yan',yon:-1,eg:6,stil:'dik',sac:'#C99A5B',giysi:'#4F8FCB',altR:'#5a4636',yuz:'bagir',goz:'acik',ayak:[[34,-8],[-24,-12]],ayakAci:[0,12],yakin:{hedef:[196,262],el:'tut',aci:140,nesne:R(-15,-16,30,17,'#A9D29A',2,2)+O(0,-7,5,'#fff',1.6)},uzak:{yer:[-40,60],kat:'arka'}});
 return[900,620,q]};
L['Y.4.2.6_O06_y']=()=>{let q=A.okulBahcesi({duzen:2,zy:330,h:645,bina:'#E9C9A2',zeminR:'#D9CDB8'})+R(-5,420,910,225,'#CFC3AE',0,0)+ln('M0,470H900M0,540H900',1.6,'#B5A994');
 q+=A.cali(60,380,.9)+A.cali(840,384,.9)+A.bank(450,590,1.75,'#A9713A');
 const o=116/.92,ort={x:450,y:596,s:.96,durus:'otur',otur:o,stil:'orgu',sac:'#2f2622',giysi:'#fff',yaka:'gomlek',alt:'etek',altR:'#6E5A86',don:.35,ly:.7,egBas:4,yuz:'mahcup',goz:'asagi',dirsek:'asagi',sol:{hedef:[434,392],el:'tut',aci:-70},sag:{hedef:[482,392],el:'tut',aci:70}};
 q+=kisi({x:668,y:598,s:.96,durus:'otur',otur:o,stil:'kut',sac:'#7B4B2C',giysi:'#F5D777',hirka:'#F5D777',altR:'#4A5F86',don:1,ly:.6,yuz:'normal',goz:'asagi',giysi:'#5FA552',dirsek:'asagi',sol:{hedef:[652,386],el:'tut',aci:-70},sag:{hedef:[722,386],el:'tut',aci:70},onunde:N.kitapAc(688,378,.86,'#D94B45')});
 const p=parcalar(ort);q+=p.arka+p.govde+p.bas+G(0,46,1,D('M430,300L486,304L484,350L432,348Z','#FFE9A8',2.4)+ln('M438,312L478,314M438,322L478,324M438,332L466,333',2,'#8A93A8'))+p.kol;
 q+=kisi({x:268,y:598,s:.96,durus:'otur',otur:o,eg:16,basKay:[14,0],egBas:6,stil:'dik',sac:'#C99A5B',giysi:'#F5C842',kol:'kisa',altR:'#5a4636',don:.95,ly:.6,yuz:'guler',sol:{},sag:{hedef:[352,478],el:'normal',aci:0}});
 return[900,640,q]};
L['Y.4.2.6_O08_y']=()=>{let q=R(0,0,900,620,'#CDEBFA',0,0)+A.bulut(160,64,.8)+A.bulut(640,50,.9)+A.tepe(900,180,620,'#97C97C',24)+A.agac(80,214,.8)+A.agac(840,210,.85,'#7FBF63')+A.cam(720,204,.7)+D('M-5,200H905V625H-5Z','#A5D286',2.2)+A.cim(900,300,620,20);
 q+=E(300,272,110,22,'#D6D0C6',2.4)+E(300,268,92,16,'#7CC4E8',2)+ln('M250,268q12,-5 24,0M310,272q12,-5 24,0',2.2,'#fff')+A.bank(520,262,.34)+D('M-5,560Q450,520 905,566V625H-5Z','#EAD9B4',2.2);
 q+=A.bank(450,586,1.85,'#8E5B3A');const o=122/.8;
 const g={x:232,y:592,s:.8,yas:'yetiskin',durus:'otur',otur:o,stil:'uzun',sac:'#5B3420',giysi:'#fff',hirka:'#fff',altR:'#5a4636',yuz:'guler',goz:'kapa',egBas:-8,don:.2,giysi:'#4A6FA5',yaka:'gomlek',dirsek:'asagi'};
 const p=parcalar({...g,sag:{hedef:[256,416],el:'kavra',aci:60,kat:'on'},sol:{hedef:[142,330],el:'kavra',aci:-120}});q+=p.arka+p.govde+p.bas;
 q+=N.gitar(262,424,1.05,-52)+p.kol;const nt=(x,y,k)=>G(x,y,k,ln('M0,0V-34L18,-40V-8',3.4)+E(-6,1,7,5,'#3b3b3b',0)+E(12,-7,7,5,'#3b3b3b',0));q+=nt(330,196,1)+nt(376,150,.8)+nt(112,176,.9)+nt(150,124,.7);
 q+=kisi({x:676,y:592,s:.8,yas:'yetiskin',durus:'otur',otur:o,stil:'kisaK',sac:'#B5BBC0',kas:'#888',gozluk:1,giysi:'#8E6BB0',alt:'pantolon',altR:'#4B535B',don:.5,ly:.4,yuz:'yorgun',goz:'kapa',dirsek:'asagi',sag:{hedef:[706,226],el:'normal',aci:140},sol:{hedef:[640,418],el:'avuc',aci:-60},onunde:N.kitapIc(660,408,1.05,'#5AA6A6')});
 return[900,620,q]};
L['Y.4.2.6_T01_y']=()=>{let q=R(0,0,900,640,'#CDEBFA',0,0)+A.gunes(450,60,30)+A.bulut(190,52,.6)+R(-5,130,910,150,'#5FB0DD',0,2.2)+ln('M40,160q12,-8 24,0t24,0M300,176q12,-8 24,0t24,0M520,156q12,-8 24,0t24,0M760,180q12,-8 24,0t24,0M160,214q12,-8 24,0t24,0M640,220q12,-8 24,0t24,0',2.6,'#fff')+D('M-5,262Q120,244 240,262T480,262T720,260T905,264V645H-5Z','#fff',2)+D('M-5,274Q120,256 240,274T480,274T720,272T905,276V645H-5Z','#F3DDA6',0)+[...Array(40)].map((_,i)=>O(i*61%900,300+i*83%330,1.8,'#D1B36F',0)).join('');
 q+=N.semsiyeP(168,430,250,250,'#4F8FCB',-3);
 q+=D('M30,560L70,452H300L330,560Z','#F29BB2')+ln('M44,522L320,522M58,484H308',8,'#fff')+D('M30,560L70,452H300L330,560Z');
 const f={x:122,y:548,s:.62,yas:'yetiskin',durus:'bagdas',stil:'kisa',sac:'#46342A',giysi:'#5FA552',kol:'kisa',altR:'#4A5F86',yuz:'huzur',don:.2},g={x:246,y:556,s:.7,durus:'bagdas',stil:'at',sac:'#7B4B2C',giysi:'#fff',kol:'kisa',altR:'#8E6BB0',yuz:'huzur',don:-.2};q+=kisi(f)+N.kulaklik(f,'#D94B45')+kisi(g)+N.kulaklik(g,'#4F8FCB');
 q+=D('M150,628L180,580H440L452,628Z','#8FCBEA')+kisi({x:304,y:622,s:.56,yas:'yetiskin',durus:'yat',yon:1,golge:false,stil:'topuz',sac:'#2f2622',giysi:'#D94B45',kol:'kolsuz',alt:'sort',altR:'#D94B45',ayakTip:'ciplak',yuz:'huzur',bas:'yan',yakin:{yer:[14,70],el:'normal'}}).replace(/$/,'');
 // sağ
 q+=N.semsiyeP(612,420,262,400,'#F5C842',3);
 q+=D('M430,560L462,452H738L760,560Z','#8E6BB0')+ln('M444,520H750M456,484H744',7,'#D9C6EA')+D('M430,560L462,452H738L760,560Z');
 q+=kisi({x:498,y:524,s:.58,yas:'yetiskin',durus:'bagdas',stil:'yan',sakal:1,giysi:'#EE8F3F',kol:'kisa',altR:'#4A5F86',yuz:'guler',don:.4})+kisi({x:716,y:524,s:.56,yas:'yetiskin',durus:'bagdas',stil:'uzun',sac:'#7B4B2C',giysi:'#4F8FCB',kol:'kisa',altR:'#5a4636',yuz:'guler',don:-.4})+kisi({x:606,y:500,s:.62,durus:'bagdas',stil:'dik',sac:'#46342A',giysi:'#6BAF5B',kol:'kisa',altR:'#D94B45',yuz:'guler',don:.2,sol:{yer:[-40,-20],el:'acik',aci:150},sag:{yer:[40,-20],el:'acik',aci:-150}})+N.go(606,606,54)+N.hoparlor(606,608,1.1)+N.ses(660,540,1)+N.ses(552,540,1,-1);
 const d={x:824,y:606,s:.66,yas:'yasli',durus:'bagdas',stil:'kel',sac:'#C9CDD1',kas:'#aaa',giysi:'#8FCBEA',kol:'kisa',alt:'sort',altR:'#5a4636',yuz:'aci',goz:'sik',don:-.2},n=nokta(d);q+=D('M740,634L764,582H890L900,634Z','#D94B45')+kisi({...d,sol:{hedef:[n.bas[0]-32,n.bas[1]+6],el:'acik',aci:180},sag:{hedef:[n.bas[0]+30,n.bas[1]+6],el:'acik',aci:180}});
 return[900,640,q]};
if(require.main===module)baski(L,'/tmp/w/ciz/k19/png',process.argv[2]);module.exports=L;
