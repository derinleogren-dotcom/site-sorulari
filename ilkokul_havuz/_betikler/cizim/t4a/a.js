const t=require('./t.js');const{K,C,st,pat,R,O,E,D,G,T,gen,sar,ln,Pm,N,oN,B,A,X,S,Z,F,kisi,ms,yaz,ok,no,ilk,bas,basH,tb,gr,bal,konus,izgara,kart,defter,ekle,igne,bant,notk,yuz,yildiz,MR,defterZ}=t;
const kizak=()=>ln('M-46,-14H30Q46,-14 50,-30',7,C.kah)+R(-40,-22,64,10,C.kir,3)+ln('M-28,-12V20M14,-12V20',6,C.kah)+ln('M-50,20H34Q54,20 54,2',7,'#777');
const karyol=()=>D('M-50,40L-14,-34H14L50,40Z','#EAF2F8')+ln('M0,-24V-10M0,2V16M0,26V38',5,'#8FA3B3')+G(-40,-14,.5,Pm.cam())+G(42,-14,.5,Pm.cam())+[[-20,-46],[22,-48],[0,-40]].map(([x,y])=>G(x,y,.28,Pm.kar(30,'#5DA4D6',8))).join('');
const kurt=()=>D('M-44,-10L-40,-62L-12,-40H12L40,-62L44,-10C50,20 20,34 0,50C-20,34 -50,20 -44,-10Z','#8E979F',3.5)+D('M-34,-20L-34,-48L-18,-36ZM34,-20L34,-48L18,-36Z','#5F6870',2)+D('M-44,-4L-22,6L-14,28L0,44L14,28L22,6L44,-4C48,20 20,34 0,50C-20,34 -48,20 -44,-4Z','#E6E9EC',2.5)+E(0,20,9,7,'#222',0)+ln('M0,26V34Q-8,40 -14,34M0,34Q8,40 14,34',3)+ln('M-28,-12L-12,-4M28,-12L12,-4',4)+O(-18,-1,5,'#222',0)+O(18,-1,5,'#222',0);
const coban={stil:'kasket',sac:C.kes,biyik:1,giysi:'#8C6B45',yaka:1};
t.kos(async()=>{
await t.calis('T.4.1.1',{T29:tb({ad:'Zeynep’in ipucu tablosu',w:[330,140,140,150,140],hf:'#D9ECF7',bas:['Tahmin',{t:'Karlı yol',i:karyol(),k:.8},{t:'Kızak',i:kizak(),k:.8},{t:'Köpekler',i:G(0,0,.62,N.kopek('#C99763','#7A4B2A')),k:.8},{t:'İlaç kutusu',i:ilk(),k:.8}],s:28,sat:[['Ailece geçirilen bir kış tatili','✓','✓','',''],['Karda köpeklerle yarış yapılması','✓','✓','✓',''],['Hasta hayvanların iyileştirilmesi','','','✓','✓'],['Uzak bir köye ilaç götürülmesi','✓','✓','✓','✓']]})});
// 4.1.10
const kah={Keçi:G(-10,14,.62,Pm.keci()),Köpek:G(0,-2,.62,N.kopek('#C99763','#7A4B2A')),Kurt:G(0,4,.9,kurt()),Çoban:yuz(0,0,52,coban)};
const sah=l=>(cx,cy)=>l.map((a,i)=>G(cx+(i-(l.length-1)/2)*185,cy-20,1,kah[a])+T(cx+(i-(l.length-1)/2)*185,cy+66,a,30)).join('');
const san=(x,y)=>R(x-22,y-18,44,36,C.tur,6,3)+R(x-22,y+12,44,12,C.kah,4,3);
const nk=(x,y,h,dx=26,dy=10)=>O(x,y,9,'#111',0)+T(x+dx,y+dy+2,h,34);
await t.calis('T.4.1.10',{T11:tb({ad:'Kayıp Keçi · sahne planı',i:G(0,0,1,X.agac()),k:.6,w:[210,620],rh:176,s:32,hf:'#F6D9C9',sol:['#FFF4D2','#E3F1DB','#E4EEF9'],bas:['Sahne','Sahnedeki kahramanlar'],orta:1,sat:[['1. sahne',sah(['Keçi','Köpek'])],['2. sahne',sah(['Keçi','Kurt'])],['3. sahne',sah(['Kurt','Köpek','Çoban'])]]}),
T25:[900,700,R(40,30,820,500,'#F6E7C8',4,5)+[...Array(9)].map((_,i)=>ln(`M${40+82*(i+1)-0},32V528`,1.4,'#E0C998')).join('')+D('M42,142'+'q20.4,-26 40.8,0t40.8,0'.repeat(10),'none',0)+R(44,136,812,20,C.kir,0,3)+[...Array(26)].map((_,i)=>ln(`M${60+i*31},138V154`,2.5,'#8E1F1B')).join('')+R(56,92,116,38,'#fff',6,2)+T(114,121,'perde',30)
 +R(441,156,18,340,C.kah,0,3)+R(476,430,120,40,'#fff',6,2)+T(536,460,'duvar',30)+ln('M474,450H462',3)
 +O(200,300,44,C.mav,3.5)+T(200,311,'ebe',32,'middle','#fff')+nk(340,300,'A')+nk(640,300,'B')+nk(690,84,'C')+nk(190,456,'D')+T(740,512,'sahne önü',28,'middle','#7a5a2b')
 +[...Array(10)].map((_,i)=>san(98+i*78,582)).join('')+T(450,660,'izleyiciler',34)]});
await t.calis('T.4.1.11',{
T09:(()=>{const l=['Cumartesi günü orman gezimiz var.','Otobüs okul kapısının önünden kalkacak.','Şapkanızı ve suyunuzu unutmayın.'];let s=R(10,10,880,560,C.kah,10,4)+R(32,32,836,516,'#E3C08C',4,2.5)+R(70,66,760,448,'#FFFDF4',4,3.5)+igne(92,82)+igne(808,82,C.mav)+T(450,132,'Orman Gezisi',48,'middle','#2F6B2F')+l.map((q,i)=>T(450,196+i*50,q,31,'middle','#222',400)).join('')+T(450,352,'4-B sınıf başkanı',31);
 s+=D('M72,512V470Q250,440 450,466T828,460V512Z','#BFE0A6',3)+[[120,470,.85],[190,476,.7],[700,474,.75],[776,472,.9]].map(([x,y,k])=>G(x,y-60*k,k*.95,Pm.cam())).join('')+G(430,420,1.05,X.otobus())+G(560,440,.62,Pm.fidan());return[900,580,s]})(),
T22:gr({ad:'4-A sınıfının okuduğu kitaplar',i:S.kitap,ek:'Kitap sayısı',k:['Ocak','Şubat','Mart','Nisan'],v:[12,18,15,24],mx:27,st:3,h:430,f:[C.mav,C.sar,C.yes,C.tur]}),
T49:tb({ad:'Dinlediğim haberler',i:X.radyo(),k:.75,w:[400,240,200],s:32,rh:110,hf:'#FCEBB8',bas:['Haber','Kaynağı','Tarihi'],sat:[['1. Köprü onarıldı','Belediye','5 Mart'],['2. Köprü yıkılacakmış','Bir tanıdık','Yok']]})});
// 4.1.12
const kro=(n,sag,x0,y0)=>{const X2=sag?95:325,d=sag?1:-1,yy=130;const p=v=>X2+d*v;let s=R(0,0,420,330,'#EAF4E0',10,3.5);
 const kop=n==3?210:105,evl=n==3?[120,0]:n==1?[200,0]:[180,255],m=n==4?1:0;
 // dere
 s+=D(`M${p(kop)-20},4Q${p(kop)-34},90 ${p(kop)-20},150T${p(kop)-22},326H${p(kop)+24}Q${p(kop)+8},230 ${p(kop)+24},150T${p(kop)+20},4Z`,C.su,2.5);
 s+=ln(`M${X2},300V${yy}H${p(300)}`,42)+ln(`M${X2},300V${yy}H${p(300)}`,35,'#E9DCC0');
 s+=R(p(kop)-34,yy-30,68,60,'#C08A4E',3,3)+[-20,-7,7,20].map(a=>ln(`M${p(kop)+a},${yy-28}V${yy+28}`,2.5,'#7A4B2A')).join('')+ln(`M${p(kop)-36},${yy-31}h72M${p(kop)-36},${yy+31}h72`,6,'#7A4B2A');
 s+=ln(`M${X2},306V${yy}H${p(24)}`,0);s+=ln(`M${X2},290V${yy+6}Q${X2},${yy} ${p(6)},${yy}H${p(40)}`,6,C.kir)+ok(p(36),yy,p(60),yy,C.kir,6,20);
 s+=G(X2,yy-28,.82,B.cesme);
 evl.forEach((v,i)=>{if(!v)return;const x=p(v),y=yy+128;s+=G(x,y-22,.62*1.15,oN.ev);if(i==m)s+=ln(`M${x-22},${y-44}l44,44m0,-44l-44,44`,10,'#fff')+ln(`M${x-22},${y-44}l44,44m0,-44l-44,44`,7,C.kir)});
 return G(x0,y0,1,s+no(sag?384:36,36,n,'#fff'))};
const nk4=(x,y,n,f,ic)=>notk(x,y,420,230,f)+bant(x+210,y+2,90,-3)+no(x+38,y+40,n,'#fff')+ic;
const kh=(o)=>{};
await t.calis('T.4.1.12',{
O05:(()=>{let s='';const dal=(x1,y1,x2,y2,dd)=>`<path d="M${x1},${y1}L${x2},${y2}" fill="none" ${st(5)} ${dd?'stroke-dasharray="14 12"':''}/>`;const kt=(x,y,t0,f,dd)=>(t0?T(x+150,y-16,t0,32):'')+`<rect x="${x}" y="${y}" width="300" height="110" rx="14" fill="${f}" ${st(4)} ${dd?'stroke-dasharray="14 12"':''}/>`;
 s+=dal(400,290,300,150)+dal(520,290,620,150)+dal(400,430,300,580)+dal(520,430,620,580,1);s+=O(460,350,120,'#fff',5);
 s+=kt(20,70,'Yaşadığı yer','#E3F1DB')+kt(600,70,'Topladığı','#FFF4D2')+kt(20,570,'','#E4EEF9')+T(170,722,'Yaptığı',32)+kt(600,570,'','#fff',1);return[920,745,s+G(840,370,1,oN.odev)]})(),
T01:[890,700,[[1,0],[2,1],[3,1],[4,1]].map(([n,s],i)=>kro(n,s,15+(i%2)*440,15+(i/2|0)*345)).join('')],
T11:(()=>{const w=(x,y,q,r=0)=>`<g transform="translate(${x},${y}) rotate(${r})">${T(0,0,q,30,'middle',MR,400)}</g>`;const sr=(x,y,a)=>{let s='';const W=a.map(q=>gen(q,29));[[0,1],[2,3]].forEach((p,j)=>{let xx=x+38,yy=y+116+j*66;p.forEach((k,i)=>{s+=T(xx,yy,a[k],29,'start',MR,400);xx+=W[k]+10;if(k<3){s+=ok(xx,yy-10,xx+44,yy-10,C.kir,5,16);xx+=56}})});return s};
 return[900,540,nk4(20,24,1,'#FFF4D2',w(130,110,'kelebek',-9)+w(310,90,'koza',7)+w(120,190,'yumurta',5)+w(300,180,'tırtıl',-6))+nk4(460,24,2,'#E4EEF9',sr(460,24,['yumurta','koza','tırtıl','kelebek']))+nk4(20,286,3,'#E3F1DB',sr(20,286,['yumurta','tırtıl','koza','kelebek']))+nk4(460,286,4,'#F9E2DC',yaz(500,370,'Bugün kelebekler anlatıldı.',30,350,{c:MR})+T(500,480,'Salı.',30,'start',MR,400))]})(),
T15:gr({ad:'En çok kullandığım dinleme stratejisi',s:28,ek:'Öğrenci sayısı',k:['Not alma','Soru sorma','Tekrar dinleme','Göz teması'],v:[12,7,5,4],mx:14,st:2,h:420,f:[C.yes,C.mor,C.tur,C.mav]}),
T17:(()=>{let s=ln('M500,300L170,430M500,300V430M500,300L830,430',5);s+=O(500,170,128,'#DDE8B9',4)+T(500,196,'Zeytin',44)+G(500,112,.9,ln('M-60,20Q0,-20 60,-10',5,C.kah)+[[-40,-2,-50],[-6,-20,10],[34,-22,40]].map(a=>t.H.yaprak(a[0],a[1]+6,a[2],.6,'#7E9A55')).join('')+E(-16,22,10,14,'#5C6B2F')+E(24,14,10,14,'#3b3346'));
 [['Nerede yetişir','ılık yerlerde','#E3F1DB'],['Ne zaman toplanır','?','#fff'],['Ne yapılır','zeytinyağı','#FFF4D2']].forEach(([a,b,f],i)=>{const x=15+i*330;s+=R(x,400,310,66,'#CFE3F5',12,3.5)+T(x+155,443,a,28)+ln(`M${x+155},466V500`,5)+R(x,500,310,100,f,12,3.5)+(b=='?'?T(x+155,570,'?',56,'middle','#C0392B'):T(x+155,560,b,31))});return[1000,622,s]})(),
T21:defter({ad:'Krep',l:['un – 2 bardak','süt – 3 bardak','yumurta – 3 tane','tuz – 1 tutam'].map(q=>({t:q,im:'•'})),s:36,ar:66,i:D('M66,-4L150,-14V4L66,8Z','#444')+E(0,0,76,34,'#555')+E(0,-3,62,25,'#F3D58A')+E(-18,-6,9,4,'#D9A94C',0)+E(20,2,11,5,'#D9A94C',0),ix:230,iy:150,k:1.1}),
T25:tb({ad:'Dinleme günlüğüm',i:A.kulak(),k:.6,w:[270,200,170,200],s:31,rh:88,hf:'#E3D8F0',bas:['Strateji','Pazartesi','Salı','Çarşamba'],sat:[['Tahmin etme','✓','✓','✓'],['Not alma','','✓',''],['Soru sorma','','✓','✓'],['Özetleme','','','']]}),
T43:(()=>{const l=[['10.00','Açılış'],['10.10','Yazarın konuşması'],['10.40','Soru ve cevap'],['11.00','Kapanış']];let s=R(14,14,872,480,'#FFFDF4',18,4)+D('M16,110V32Q16,16 32,16H868Q884,16 884,32V110Z','#D9C9EC',3)+T(450,78,'Yazarla Söyleşi',46)+G(90,64,.72,oN.kitapk(C.tur))+G(812,64,.8,X.mikrofon());l.forEach(([a,b],i)=>{const y=166+i*84;s+=R(50,y-34,150,62,i%2?'#E4EEF9':'#FCEBB8',10,3)+T(125,y+10,a,34)+ln(`M212,${y}h26`,4)+T(262,y+12,b,35,'start','#222',400)+(i<3?ln(`M50,${y+42}H850`,1.6,'#B4BBC2'):'')});return[900,508,s]})(),
T49:defter({ad:'Kutup Ayıları',l:['iyi yüzer','konuşmacı gözlüklü','kürkü kalın','fok avlar'].map(q=>({t:q,im:'•'})),s:36,ar:66,i:Pm.kutupAyi(),ix:190,iy:150,k:1.35})});
});
