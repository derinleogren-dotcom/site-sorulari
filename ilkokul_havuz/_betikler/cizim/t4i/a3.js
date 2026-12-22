const n=require('./z.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,yildiz,yuz,F,gen,sar,blok,M,N,N2,A,S,B,YZ,rot,ok,X,pin,Z,df,kart,zen,nok,tablo,sut,notlar,etk}=n;
const P1=pat('cizgi',C.mav,'#fff',16),P2=pat('nokta',C.sar,'#8a6a10',16),P4=pat('yatay',C.tur,'#fff',14);
n.cal('T.4.4.4',()=>({
O05:kart({bas:'BAYKUŞ',hf:'#E9D9C4',s:36,ara:28,cizgi:1,ic:Z.baykus,ick:1.6,m:['Görünüşü: |iri gözlü','Uçuşu: |sessiz','Avlanma zamanı: |gece','Besini: |fare, böcek']}),
T03:kart({bas:'DEVE KUŞU',bic:'etiket',hf:'#FBE8B0',f:'#FFFDF4',s:34,ara:26,ic:Z.devekusu,ick:1.3,m:['Boyu: |2,5 metreye ulaşabilir.','Uçması: |Uçamaz.','Koşması: |Çok hızlı koşar.','Yumurtası: |Kuş yumurtalarının en büyüğüdür.']}),
T08:df({bas:'Deniz Yıldızları',bc:'#2F5F9E',s:33,imza:'Kerem',ic:Z.denizyil,icy:150,ick:1.25,t:['(1) Deniz yıldızları denizlerin dibinde yaşar.','(2) Çoğunun beş kolu vardır.','(3) Kopan kollarının yerine yenisi çıkabilir.','(4) Deniz suyu tuzlu olduğu için içilmez.']}),
T11:(()=>{let Q=R(8,8,884,664,C.kah,10,4)+R(28,28,844,624,'#E3C08C',4,2.5);
 [['1.','Gagası ve bacakları kırmızıdır.','#FFF3B8',48,60,-2],['2.','Yuvasını bacaların ve direklerin üstüne yapar.','#D6EBC4',474,56,2],['3.','Kurbağa ve böcek yer.','#CFE3F5',50,404,1.5],['4.','Tüyleri beyaz, kanat uçları siyahtır.','#F6CFC9',472,408,-1.5]].forEach(([a,t,f,x,y,r],i)=>Q+=rot(r,R(-189,-108,378,216,f,3,3.5)+pin(0,-88)+T(-156,-40,a,36)+blok(0,26,t,33,330,'middle',400),x+189,y+108));
 return[900,680,Q+R(310,300,280,80,'#fff',10,4)+T(450,355,'LEYLEK',42)]})(),
T18:(()=>{const k=(x,e,t,f,c)=>{const w=440;return R(x+10,110,w-20,340,f,8,4)+D(`M${x+w/2},130C${x+w/2-60},106 ${x+70},106 ${x+24},122V432C${x+70},418 ${x+w/2-60},418 ${x+w/2},440Z`,'#fff')+D(`M${x+w/2},130C${x+w/2+60},106 ${x+w-70},106 ${x+w-24},122V432C${x+w-70},418 ${x+w/2+60},418 ${x+w/2},440Z`,'#fff')+etk(x+w/2,52,e,34,c)+blok(x+w/2+103,275,t,28,184,'middle',400)};
 const kafa=(x,y,ek)=>G(x,y,1.25,D('M-40,34C-52,-54 52,-54 40,34Q20,42 0,42Q-20,42 -40,34Z',C.mor)+O(-14,0,9,'#fff',2.5)+O(14,0,9,'#fff',2.5)+O(-13,1,4,'#111',0)+O(15,1,4,'#111',0)+ln('M-10,20Q0,28 10,20',3)+ek);
 const sat=(x,y,w)=>ln([0,1,2].map(i=>`M${x},${y+i*24}H${x+w-(i==2?50:0)}`).join(''),4,'#C3CBD2');
 return[960,480,k(20,'Masal kitabı','Ahtapot Moki’nin on tane altın kolu varmış.',C.kir,'#FBE8B0')+kafa(138,262,D('M-24,-36L-30,-60L-12,-48L0,-66L12,-48L30,-60L24,-36Z',C.sar,2.5))+k(500,'Bilgi kitabı','Ahtapotun sekiz kolu vardır.',C.mav,'#CFE3F5')+sat(545,170,150)+G(620,300,.95,kafa(0,0,''))+sat(545,376,150).replace(/M545,424H645/,'')]})(),
T24:tablo({ad:'MÜZE ZİYARET BİLGİLERİ',w:[380,300],s:35,rh:78,sol:'#EFE4CC',hf:'#fff',ik:G(0,34,.62,B.muze()),ikx:14,ikk:1,sat:[['Salı - pazar','açık'],['Pazartesi','kapalı'],['Açılış saati','09.00'],['Kapanış saati','17.00'],['Rehberli gezi','11.00']]}),
T27:(()=>{let Q=D('M20,46L90,30L170,48L260,28L350,46L450,30L540,48L640,28L730,46L810,30L880,44V400H20Z','#FFFEF6',3.5);for(let y=98;y<390;y+=60)Q+=ln(`M22,${y}H878`,1.8,'#B5D2EA');Q+=ln('M92,34V398',2.5,'#E08A86')+T(114,212,'Yararlandığım kaynak:',35,'start','#1d2b53');
 ['“Denizlerin Dünyası”, Mavi Ada','Yayınevi, 2024.'].forEach((t,i)=>Q+=T(114,272+i*60,t,35,'start','#1d2b53',400));return[900,420,Q+G(800,120,1.1,'')]})(),
T34:df({bas:'TUZ GÖLÜ',stil:'spiral',s:36,ek:1,t:['- sığ bir göl','- suyu yazın azalır','- suyu azalınca tuz elde edilir'],ic:Z.tuz,icy:60,ick:1.25}),
T36:df({s:36,imza:'Defne',stil:'delik',f:'#FFFBF0',t:['Develer hörgüçlerinde yağ depolar. Yiyecek bulamadıkları zaman bu yağ onlara enerji verir.'],ic:Z.deve,icy:60,ick:1.25,pw:210}),
T38:(()=>sut({ad:'İlçemizde yağışlı gün sayısı',ek:'Yağışlı gün sayısı',k:['İlkbahar','Yaz','Sonbahar','Kış'],v:[30,8,22,36],mx:40,adim:2,H:760,deger:1,f:[pat('nokta',C.yes,'#fff',16),C.sar,P4,P1]}))(),
T41:kart({bas:'HABER NOTLARIM',bic:'kagit',f:'#FFF6CF',renk:C.kir,s:36,ara:28,ic:M.mikrofon(),ick:1.45,m:['Kim? |4-A öğrencileri','Ne? |Kitap kermesi','Nerede? |Okul bahçesi','Ne zaman? |6 Mart']}),
T46:sut({ad:'4-C öğrencileri okula nasıl geliyor?',ek:'Öğrenci sayısı',k:['Yürüyerek','Servis','Otobüs','Bisiklet'],v:[14,9,5,2],mx:16,adim:1,H:560,deger:1,f:[C.tur,pat('dik',C.mav,'#fff',14),pat('nokta',C.mor,'#fff',16),C.yes]}),
T47:df({bas:'Zürafalar',bc:'#8A5A2B',s:33,stil:'kareli',imza:'Ali',ic:Z.zurafa,icy:150,ick:1.35,t:['(1) Zürafa, karada yaşayan en uzun hayvandır.','(2) Uzun boynuyla yüksek dallardaki yapraklara ulaşır.','(3) Kara hayvanlarının en uzunu zürafadır.','(4) Derisindeki desen her zürafada farklıdır.']}),
T48:(()=>{const b=(x,y)=>O(x,y,112,'none',12)+O(x,y,112,'none',0,'stroke="#8d97a3" stroke-width="3"')+[...Array(8)].map((_,i)=>ln(`M${x},${y}L${x+106*Math.cos(i*.785)},${y+106*Math.sin(i*.785)}`,1.8,'#9aa3ab')).join('')+O(x,y,10,'#555');
 const bo=(d)=>ln(d,17)+ln(d,11,C.kir);let Q=ln('M40,555H860',4,'#8D949B')+b(240,440)+b(650,440);
 Q+=ln('M240,440L425,440',5,'#777')+bo('M240,440L350,270L425,440ZM350,270H590L425,440')+bo('M650,440L574,232')+ln('M350,270L336,226',12,'#777')+bo('M350,270V270');
 Q+=D('M282,206Q330,196 392,212Q396,226 372,228H300Q272,226 282,206Z','#4a3b30',4);
 Q+=ln('M574,232L564,192',12,'#777')+ln('M564,192H520Q486,196 494,224',13)+D('M486,210L508,204L516,240L492,246Z','#4a3b30',3.5);
 Q+=O(610,166,25,C.sar,4)+ln('M584,176H636',4)+O(610,146,5,'#fff',3)+ln('M564,192L598,182',7)+D('M628,158l20,-12',  'none',5);
 Q+=O(425,440,30,'#B9BEC4',4)+O(425,440,8,'#555')+ln('M425,440L462,494',11,'#555')+R(434,490,66,18,'#4a3b30',4,3.5);
 const e=(x,y,x2,y2,t)=>ok(x,y,x2,y2,6,'#2F5F9E')+O(x,y,30,'#fff',4)+T(x,y+13,t,37);
 Q+=e(430,80,512,180,'1')+e(560,610,504,516,'2')+e(230,110,310,192,'3')+e(760,80,642,148,'4');return[900,660,Q]})(),
}));
