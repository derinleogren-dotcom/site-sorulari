const b=require('./b.js');const{K,C,st,pat,R,O,E,D,G,T,ln,yildiz,gen,sar,blok,yuz,X,rot,yz,siir,Y,PM,EK,MV,MR,grf,N,Z,anah}=b;
const tk=require('./tortak.js').tablo,DF=require('./tortak.js').DF;
const cic=G(-46,16,.95,b.cic1?b.N.cicek||'':'')+'';
const TN=require('./tortak.js').N,OG=require('./og.js');
const dalga=(y,W)=>ln(`M60,${y}q20,-18 40,0`+'t40,0'.repeat(Math.floor((W-160)/40)),5,C.mav)+ln(`M80,${y+18}q20,-18 40,0`+'t40,0'.repeat(Math.floor((W-200)/40)),5,'#9FD0EE');
const bos=(x,y,w)=>ln(`M${x},${y}h${w}`,3.5);
b.W('T.4.4.1',()=>{
const bahar=siir({st:'kart',f:'#F6FBEF',vc:C.yes,bas:'Bahar',no:1,s:42,d:['Çiçek açtı bahçemiz,','Güldü bütün evimiz.','Kuşlar öter dallarda,','Neşe var yollarda.'],ic:G(-30,6,1,TN.cicek(C.kir))+G(34,14,.9,TN.cicek(C.mor)),iw:210,ik:1.15,iy:135});
const deniz=siir({st:'kart',f:'#EFF8FD',vc:C.mav,bas:'Deniz',s:42,d:['Masmavi denizde dalga,','Kıyıya vurur usulca.','Martılar uzaktan gelir,','_',null],ust:H=>dalga(H-66,900)});
const cinar=(()=>{const d=DF({t:'Okulumuzun bahçesindeki yaşlı çınar ağacı bize her gün gölge yapar ve biz onun altında arkadaşlarımızla oyun oynarız.',s:38,ar:70,ek:2.6});return[900,d.h+20,d.S+b.agac(760,d.h-22,1.5,C.yes)]})();
const ay=(()=>{const l=['Bütün gece yolculara ışık tuttu.','Ay doğdu tepelerin ardından,','Sabah olunca usulca kayboldu.','İnce bir yay gibi asıldı göğe.'],f=['#FFF3B0','#E3D8F0','#CFE3F5','#D6EBC4'],a=[-1.2,1,-.8,1.3],dx=[30,70,20,60];return[900,560,l.map((t,i)=>{const x=dx[i],y=34+i*130,w=780;let p=`M${x},${y}H${x+w}`;for(let j=0;j<6;j++)p+=`l${j%2?-10:10},16`;p+=`H${x}`;for(let j=0;j<6;j++)p+=`l${j%2?10:-10},-16`;return rot(a[i],G(-450,-(y+48),1,D(p+'Z',f[i],3.5)+O(x+54,y+48,28,'#fff',3.5)+T(x+54,y+61,i+1,34)+T(x+104,y+62,t,37,'start','#222',400)),450,y+48)}).join('')]})();
const plan=tk({ad:'Ece’nin Şiir Planı',w:[330,510],s:33,rhs:[78,78,112,86],hf:'#fff',sol:'#FBDDE2',sat:[['Konu','Annem'],['Duygu','Sevgi ve minnet'],['Kullanacağım sözcükler','şefkat, sıcak, gülüş, el'],['Şiirin adı',(cx,cy)=>bos(cx-200,cy+18,400)]]});
const kitaT=(o)=>siir(o);
return{
O01:bahar,O02:deniz,
O05:siir({st:'kart',f:'#F3F8FC',vc:'#8CB8DA',dash:1,bas:'Kardan Adam',s:41,d:['Sokaklar bembeyaz oldu,','Kardan adam yaptık.',null,'Burnuna havuç taktık,','Atkımızı ona sardık.'],ic:PM.kar(48,'#5DA4D6',6),iw:150,ik:1}),
O07:plan,O08:cinar,O09:ay,
T01:siir({st:'defter',bas:'Köyde Sabah',s:42,ar:74,d:['Sabah olur,','Horoz öter,','Köy uyanır,','_'],lw:330,ic:Y.horoz(),iw:240,ik:1.3,iy:150,ix:170}),
T03:cinar,
T05:siir({st:'defter',s:40,no:1,ar:70,d:['Sabah pazar kurulur,','Domatesler dizilir,','Satıcılar seslenir.','Akşam tezgâh toplanır,','Yorgun kasalar yüklenir,','Sokak yine sessizdir.'],ic:R(-62,0,124,60,'#D9A867',3,3.5)+ln('M-62,20H62M-62,40H62',3,'#7A4B2A')+[-40,0,40].map(x=>G(x,-12,.72,TN.domates())).join('')+R(-62,0,124,20,'#D9A867',2,3.5),iw:180,ik:1.15,iy:120}),
T10:deniz,
T15:tk({ad:'Fırın Şiirim',w:[290,550],s:32,rh:88,sol:'#FBE0C2',sat:[['Gördüğüm','“Kürek uzanır kızıl fırına,”'],['Kokladığım','“Susam kokusu karşılar beni,”'],['Dokunduğum','“Un bulaşır parmak uçlarıma,”'],['Duyduğum',(cx,cy)=>bos(cx-235,cy+18,470)]]}),
T21:plan,
T25:siir({st:'duz',f:'#FBF7EE',vc:'#8C9A6B',bas:'',s:42,d:['Bir ayağı bu kıyıda,','Bir ayağı karşıda.','Sırtından geçer arabalar,','Sessizce suya bakar.']}),
T27:siir({st:'spiral',f:'#F6FBFF',bas:'Uçurtma',no:1,s:41,ar:72,d:['Uçurtmam çıktı göğe,','Kuyruğu döne döne.','Çantamı akşam topladım,','Selam verdi bulutlara.'],ek:1.2}),
T28:bahar,
T31:siir({st:'kart',f:'#FFF9E8',vc:'#3FA3A0',bas:'Liman',s:41,d:['Sabah olur, güneş doğar,','Limana tekneler dolar.',null,'Öğle olur, sular parlar,','Martılar simit kollar.',null,'_','_'],ic:Y.capa(),iw:190,ik:1.1,iy:120,ix:125}),
T32:ay,
T34:(()=>{const c=[[30,30,'ılık kum'],[600,30,'ince köpük'],[20,250,'hafif esinti'],[610,250,'uzaktaki yelkenli'],[315,470,'']],W=900;return[W,620,c.map(q=>ln(`M450,${290}L${q[0]+135},${q[1]+60}`,5,'#7d8a96')).join('')+E(450,290,126,84,C.su,4)+T(450,284,'Deniz –',38)+T(450,330,'Huzur',38)+c.map((q,i)=>R(q[0],q[1],270,120,['#FCEBC4','#E6F3DF','#E3D8F0','#FBDDD5','#fff'][i],22,3.5,q[2]?'':'stroke-dasharray="14 9"')+(q[2]?blok(q[0]+135,q[1]+60,q[2],33,230):'')).join('')]})(),
T35:siir({st:'defter',f:'#F8FBFF',bas:'Yaz Yağmuru',no:1,s:41,ar:72,d:['Yağmur indi bahçeye,','Boyun eğdi laleler,','Su doldu tencereye,','_'],ic:G(0,-14,1,PM.bulut())+PM.damlalar(),iw:180,ik:1.1,iy:120}),
T39:siir({st:'spiral',bas:'Okul Yolum',s:42,ar:72,d:['Yollar güzel,','Evler güzel,','Kuşlar güzel,','Her şey güzel.'],ic:PM.sirt(C.mav,C.sar),iw:210,ik:1.2,iy:130}),
T43:grf({ad:'Panodaki Şiirlerin Konuları',k:['Doğa','Aile','Okul','Vatan'],v:[9,6,4,5],mx:10,et:1,b:42,bw:106,f:[C.yes,pat('nokta',C.tur,'#fff',18),pat('cizgi',C.mor,'#fff',18),C.kir],ek:'Şiir sayısı'}),
T45:(()=>{const w=420,h=330,f=['#FFFDF4','#F2F8FD','#FFF6DC','#F6F0FA'],c=[l(['Süt','Ekmek','Peynir','Üç limon'],36),yz(36,54,'Dün yağmur yağdı. Pencereden baktım, sokak ıslaktı. İçim huzurla doldu.',34,350,{lh:1.5}).S,l(['Yağmur vurur cama,','Türkü söyler dama,','Ben dinlerim evde,','Kedim uyur yerde.'],34),T(36,90,'Sevgili Oya,',34,'start','#222',400)+T(36,144,'yağmur başladı.',34,'start','#222',400)+T(36,198,'Seni özledim.',34,'start','#222',400)+T(384,272,'Ali',34,'end','#222',400)];function l(a,s){return a.map((q,i)=>T(36,90+i*54,q,s,'start','#222',400)).join('')}return[900,820,c.map((q,i)=>G(20+(i%2)*440,20+(i>>1)*405,1,D(`M0,0H${w-40}L${w},40V${h}H0Z`,f[i],3.5)+D(`M${w-40},0V40H${w}Z`,'#fff',3)+q+T(w/2,h+48,i+1,40))).join('')]})(),
T46:(()=>{const h=470,p=[['Konu:','Dedemin bostanı'],['Duygu:','Neşe'],['Sözcükler:','karpuz, çapa, dede'],['Dize sayısı:','4']];return[1160,510,R(15,20,510,h,'#EAF5E4',14,4)+T(270,84,'Plan',42)+ln('M45,108H495',4,C.yes)+p.map((q,i)=>anah(42,172+i*82,q[0],q[1],28,{kc:'#2E6B34'})+(i<3?ln(`M42,${200+i*82}H498`,2,'#A9C9A0'):'')).join('')+R(545,20,600,h,'#FFF9E8',14,4)+T(845,84,'Bostan',42)+ln('M758,102H932',4,C.kir)+['Karpuzlar dizildi sıra sıra,','Çapa verdi dedem bana.','Toprak sıcak, gölge serin,','Ağladım akşama kadar derin derin.'].map((q,i)=>T(570,168+i*60,q,30,'start','#222',400)).join('')+G(1020,428,1,Y.karpuz())+G(680,415,1,rot(-14,ln('M-80,0H54Q70,0 70,16',11)+ln('M-80,0H50',6,C.kah)+D('M58,12H82L94,52H46Z','#B9C0C6',3.5)))]})(),
T47:(()=>{const L=[['D','algalar gelir kıyıya,'],['E','l sallarım balıkçıya.'],['N','e serindir ayağıma su,'],null,['Z','aman durur bu kıyıda.']],ar=78,s=42,h=6.6*ar;return[900,h+40,b.defterZ(20,20,860,h,ar,'#FFFEF8',1)+L.map((q,i)=>{const y=20+ar*(i+2)-10;return q?`<text x="110" y="${y}" font-size="${s}" fill="${MR}" font-weight="400"><tspan font-weight="700" fill="#C0392B" font-size="${s+6}">${q[0]}</tspan>${q[1]}</text>`:bos(110,y+3,500)}).join('')+G(775,h-60,1.25,PM.kabuk())]})(),
T48:[1100,410,[['1. taslak',['Yağmur yağdı,','Toprak ıslandı.'],440,'#FFFEF8',15],['2. taslak',['Yağmur tıpır tıpır indi,','Toprak onu doya doya içti.'],610,'#F6FBF2',475]].map((q,i)=>{const x=q[4];return b.defterZ(x,50,q[2],340,72,q[3],0)+R(x+q[2]/2-110,20,220,58,['#FBD9B5','#D3F0C4'][i],10,3.5)+T(x+q[2]/2,62,q[0],34)+q[1].map((t,j)=>T(x+30,50+72*(j+2)-9,t,37,'start',MR,400)).join('')+G(x+q[2]-75,318,.75,PM.bulut())+G(x+q[2]-75,322,.75,PM.damlalar())}).join('')],
}});
