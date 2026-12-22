const n=require('./z.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,gen,sar,blok,M,N,N2,A,S,B,YZ,rot,ok,X,pin,Z,df,kart,zen,nok,sut,okul,firin,park}=n;
const agac2=(x,y,s=.5)=>n.agac(x,y,s);
n.cal('T.4.4.2',()=>({
O02:(()=>{let Q=R(8,8,884,604,'#EFE3CF',12,3)+ln('M10,208H890M10,408H890M300,10V208M620,208V408M260,408V610',2,'#D9C6A5');
 const c=(x,y,a,h,t,ic,f)=>rot(a,R(-200,-120,400,240,'#fff',14,4)+D('M-198,-70V-104Q-198,-118 -184,-118H184Q198,-118 198,-104V-70Z',f,0)+ln('M-200,-70H200',3)+T(0,-82,h,34)+G(-138,22,.92,ic)+zen(-82,-54,t,29,272).S,x,y);
 Q+=c(228,156,-4,'A','Süslediğin kartonun ucuna delgeçle delik aç.',Z.delgec,'#CFE3F5')+c(672,162,3,'B','Makasla kartondan uzun bir dikdörtgen kes.',Z.makas,'#F6CFC9')+c(230,456,3,'C','Delikten renkli bir ip geçirip bağla.',Z.ipR,'#E3D6F0')+c(668,464,-3,'D','Kestiğin kartonu boya kalemleriyle süsle.',G(0,0,.9,rot(-55,N2.kalem(C.sar),-14,4)+rot(-105,N2.kalem(C.yes),18,4)),'#FBE8B0');
 return[900,620,Q]})(),
O03:df({bas:'Elde Bulaşık Yıkama',s:33,t:['1. Tabaktaki yemek artığını çöpe sıyır.','2. Tabağı temiz bezle kurula.','3. Tabağı köpüklü süngerle ovala.','4. Tabağı durula.','5. Tabağı rafa koy.'],ic:Z.bulasik,icy:200,ick:1.35}),
O04:(()=>{const x=478;let Q=n.not(20,60,400,'',{igne:0}).S.slice(0,0);
 Q+=R(20,140,410,390,'#FFF6CF',4,3.5)+pin(225,160);let y=206;['Duraktan inince biraz yürü.','Bir yerden dön.','Evimiz şu tarafta, kapıyı çal.'].forEach((t,i)=>{const z=zen(92,y,t,32,316);Q+=O(58,y+20,22,'#F5C842')+T(58,y+31,i+1,28)+z.S;y+=z.h+34});
 Q+=R(460,20,560,620,C.cim,12,4)+R(560,22,90,616,'#D3D6DA',0,0)+R(648,210,370,84,'#D3D6DA',0,0)+ln('M560,22V638M650,22V210H1018M1018,294H650V638',3)+ln('M605,40V500M664,252H1010',4,'#fff" stroke-dasharray="22 18');
 Q+=ok(605,560,605,452,9,C.kir);
 Q+=G(734,420,.95,B.market)+T(734,466,'Market',32);
 Q+=G(0,0,1,n.ev(880,200,100,72,'#8E5A3A',{}).replace(C.kah,'#E02B20'))+T(860,72,'Deniz’in evi',32);
 Q+=G(726,600,.86,B.durak)+T(850,606,'Durak',32)+n.agac(505,200,.7)+n.agac(505,420,.6)+n.agac(958,430,.75)+n.agac(700,190,.6);
 return[1040,660,Q]})(),
T04:(()=>{let Q=kart({bas:'Torununu Görüntülü Ara',W:590,m:['Rehberden adımı bul.','Yeşil düğmeye bas.','Yüzümü görünce konuş.'],no:1,hf:'#D6EBC4',bs:34,ust:90,ara:34})[2];
 Q+=R(610,20,320,560,'#3C4654',40,5)+R(626,66,288,452,'#E7EEF3',4,3)+R(732,38,76,10,'#8d97a3',5,0)+O(770,548,13,'#8d97a3',0)+T(770,122,'Can',42)+yuz(770,248,96,{...F.can,zemin:'#FBE8B0'});
 const g='#46A049';Q+=O(676,438,38,g,4)+O(864,438,38,g,4)+O(770,438,38,'#A9AFB5',4)
 +G(676,438,1,D('M-17,-12Q-19,-20 -11,-20L-6,-9L-10,-4Q-5,6 5,11L10,6L20,12Q20,20 11,19Q-13,15 -17,-12Z','#fff',2))
 +G(864,438,1,R(-21,-12,27,24,'#fff',5,2)+D('M9,-4L21,-12V12L9,4Z','#fff',2))+G(770,438,1,D('M-20,-14H20V8H-2L-12,18V8H-20Z','#fff',2)+ln('M-12,-3H12',3));
 return[950,600,Q]})(),
T12:df({bas:'Kitap Nasıl Kaplanır?',stil:'kareli',s:32,t:['1. Kaplama kâğıdını masaya ser.','2. Kitabı kâğıdın ortasına koy.','3. Kenarlardaki fazla kâğıdı içe katla.','4. Kapağa ad etiketini yapıştır.'],ic:N.kitapk(C.mav),icy:200,ick:1.3}),
T23:(()=>{const W=1000,H=860,cx=500,hw=42;let Q=R(8,8,W-16,H-16,'#E4F0D6',12,4);const y2=230,y1=500,g='#D3D6DA';
 Q+=R(cx-hw,10,2*hw,690,g,0,0)+R(10,y1-hw,W-20,84,g,0,0)+R(10,y2-hw,W-20,84,g,0,0);
 const s=(a,b)=>`M10,${a}H${cx-hw}V${b??a}`;
 Q+=ln(`M10,${y2-hw}H${cx-hw}V10M${W-10},${y2-hw}H${cx+hw}V10M10,${y2+hw}H${cx-hw}V${y1-hw}H10M${W-10},${y2+hw}H${cx+hw}V${y1-hw}H${W-10}M10,${y1+hw}H${cx-hw}V700H${cx+hw}V${y1+hw}H${W-10}`,3);
 Q+=`<path d="M${cx},20V178M${cx},282V448M${cx},556V590M24,${y1}H440M560,${y1}H980M24,${y2}H440M560,${y2}H980" ${st(4,'#fff')} stroke-dasharray="22 18"/>`;
 Q+=ok(cx,688,cx,594,10,C.kir);
 Q+=G(cx,812,.82,okul(0,0))+T(640,790,'Okul',32,'start');
 const b=(x,yb,ic,t,ty)=>ic(x,yb)+T(x,ty,t,30);
 Q+=firin(640,446,.8)+T(640,356,'Fırın',30)+G(850,446,.86,B.kutup)+T(850,346,'Kütüphane',30);
 Q+=park(330,642,.72)+T(345,676,'Park',30);
 Q+=G(130,640,1,R(-74,-66,148,66,'#F2F7FA')+R(-82,-80,164,16,C.mav)+R(-60,-46,28,24,C.su,0,2.5)+R(32,-46,28,24,C.su,0,2.5)+R(-15,-38,30,38,C.kah,0,2.5)+O(0,-56,0,'#fff',0)+D('M6,-60A11,11 0 1 0 6,-42A9,9 0 0 1 6,-60Z','#D8161B',0))+T(130,676,'Sağlık ocağı',30);
 Q+=G(640,186,.86,B.market)+T(640,102,'Market',30)+G(850,186,.86,B.muze())+T(850,62,'Müze',30);
 Q+=n.agac(80,176,.8)+n.agac(200,176,.65)+n.agac(350,176,.75)+n.agac(120,436,.7)+n.agac(300,440,.75)+n.agac(740,670,.7)+n.agac(900,680,.8);
 return[W,H,Q]})(),
T24:kart({bas:'El Fenerine Pil Takma',no:1,hf:'#FBE8B0',ic:rot(0,N.fener),ick:1.2,m:['Arka kapağı çevirerek aç.','İçinde eski pil varsa çıkar, atık pil kutusuna at.','İki yeni pili “+” uçları öne gelecek biçimde tak.','Kapağı kapat.','Fener yanmazsa pillerin yönünü kontrol et.']}),
T28:kart({bas:'Çorap Kukla',bic:'etiket',hf:'#F6CFC9',no:'kare',f:'#FFFDF6',on:'Malzemeler: |bir çorap, iki düğme, yün ip, cetvel, yapıştırıcı',ic:Z.corap(C.mor),ick:1.55,m:['Çorabı eline geçir.','Göz yerlerine düğmeleri yapıştır.','Yün ipten saç yapıp başına yapıştır.','Kuruyunca kuklanı oynat.']}),
T29:sut({ad:'Adımı Doğru Yapan Öğrenciler',ek:'Öğrenci sayısı',k:['1. adım','2. adım','3. adım','4. adım'],v:[10,9,3,7],mx:10,adim:1,f:[C.mav,pat('cizgi',C.sar,'#fff',16),pat('nokta',C.kir,'#fff',16),pat('yatay',C.yes,'#fff',14)]}),
T35:kart({bas:'',bic:'duz',no:'bay',hf:'#D6EBC4',renk:C.yes,f:'#F9FCF4',m:['Kâğıdı uzunlamasına ikiye katla ve aç.','Üst köşeleri orta çizgiye katla.','Kanatlarını iki yana aç.','Hafifçe ileri fırlat.'],s:34}),
T37:kart({bas:'Tarçınlı Elma Tabağı',no:'kare',bic:'duz',renk:C.kir,hf:'#F9D9C0',f:'#FFFBF2',s:34,ic:E(0,34,56,16,'#fff')+G(-20,8,.72,N.elma)+G(24,10,.66,N.elma.split(C.kir).join('#A9CF5B')),ick:1.35,m:['Elmaları bol suyla yıka.','Elmaları bıçakla ince ince dilimle.','Dilimleri tabağa diz.','Üzerine tarçın serp.']}),
T41:kart({bas:'Kovaya Top Oyunu',no:1,bic:'kagit',f:'#EAF4FB',hf:C.tur,renk:C.mav,ic:G(-8,20,.95,N2.kova())+G(40,-40,.55,N2.top())+ln('M4,-62Q18,-72 30,-62',3,'#888'),ick:1.35,m:['İki takıma ayrılın.','Kovayı çizgiden beş adım uzağa koyun.','Sırayla çizginin arkasından topu kovaya atın.']}),
T49:(()=>{let Q=R(20,20,960,480,'#EDF5FB',18,4)+T(440,76,'Karşıya Güvenle Geçelim',38);
 Q+=G(880,82,1,D('M-70,40L-46,-40H46L70,40Z','#6B737B')+[-38,-14,10,34].map((a,i)=>D(`M${a-8},-28H${a+6}L${a*1.35+7},28H${a*1.35-12}Z`,'#fff',0)).join(''));
 const k=(x,t,no)=>R(x,170,270,300,'#fff',14,4)+O(x+135,170,29,C.sar)+T(x+135,182,no,32)+(t?blok(x+135,325,t,30,240,'middle',400):T(x+135,358,'?',100,'middle','#2F6BA3'));
 Q+=k(44,'Yaya geçidinin başında, kaldırımda dur.','1.')+k(365,'','2.')+k(686,'Araçlar durunca yaya geçidinden yürüyerek geç.','3.')+ok(318,320,360,320,7)+ok(639,320,681,320,7);return[1000,520,Q]})(),
}));
