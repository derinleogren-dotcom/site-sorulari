const X=require('./ek.js');const{K,C,pat,R,O,E,D,G,T,ln,yuz,blok,tik,F,kis,bal,bas,konus,graf,tab,I,OG,yuzN,DF,sar,FIG}=X;
const P1=pat('cizgi',C.mav,'#fff',16),P2=pat('nokta',C.sar,'#8a6a10',16),P3=pat('dik',C.yes,'#fff',14),P4=pat('yatay',C.tur,'#fff',14),P5=pat('nokta',C.mor,'#fff',16),P6=pat('cizgi',C.kir,'#fff',18);
const kroki=()=>{let S='';const x0=200,x1=720,y0=24,y1=700;
 S+=R(0,0,200,724,C.cim,0,0)+R(720,0,180,724,'#EFE6D6',0,0);S+=R(x0,y0,x1-x0,y1-y0,'#FFFDF6',0,0);
 // duvarlar
 const w='#6B6F75';S+=R(x0-7,y0-7,x1-x0+14,14,w,0,0)+R(x0-7,y1-7,x1-x0+14,14,w,0,0)+R(x0-7,y0,14,276,w,0,0)+R(x0-7,440,14,y1-440,w,0,0)+R(x1-7,y0,14,506,w,0,0)+R(x1-7,650,14,50,w,0,0);
 // açık pencere: iki kanat dışa
 S+=ln('M200,300V440',2)+D('M200,300L150,274L146,282L200,310Z',C.su,3)+D('M200,440L150,466L146,458L200,430Z',C.su,3);
 // açık kapı koridora doğru
 S+=D('M720,650L812,672L809,684L720,660Z',C.kah,3);
 S+=R(330,40,260,26,'#2F6B4F',3)+ln('M348,53H430M450,53H500',3,'#fff');
 S+=R(410,146,100,38,C.kah,4)+R(424,152,34,22,'#fff',2,2)+R(466,154,28,20,C.kir,2,2);
 // öğretmen kuş bakışı
 const ust=(x,y,g,s,k=1)=>G(x,y,k,E(0,4,34,17,g)+O(0,0,17,s));
 S+=ust(460,112,C.mor,'#5a3a22');
 const sira=(x,y,no)=>no?R(x-58,y-26,116,44,'#fff',5,4)+R(x-26,y+26,52,32,'#fff',6,3)+O(x,y-4,24,C.sar,3.5)+T(x,y+7,no,30):R(x-58,y-26,116,44,'#C4C8CC',5,3)+R(x-26,y+40,52,22,'#C4C8CC',6,3)+ust(x,y+38,'#8F959B','#6d7278',.95);
 const xs=[290,460,630],ys=[260,370,480,590];
 ys.forEach((y,j)=>xs.forEach((x,i)=>{S+=sira(x,y,j==1&&i==0?1:j==0&&i==1?2:j==3&&i==2?3:0)}));
 // iş makinesi (sarı) sol dışta
 S+=G(80,384,.95,R(-62,34,104,30,'#444',15)+[-44,-10,24].map(a=>O(a,49,9,'#bbb',2.5)).join('')+R(-58,-4,92,38,C.sar,5)+D('M-50,-4V-56H-8L2,-4Z',C.sar)+D('M-42,-12V-46H-14L-8,-12Z',C.su,2.5)+D('M20,2L46,-64L60,-58L36,6Z',C.sar)+D('M46,-64L88,-40L82,-28L44,-50Z',C.sar)+D('M74,-36L98,-32L96,-4L72,-10Z','#777'))+ln('M10,300l-6,-14M36,288l-2,-16M62,290l6,-16',4,'#888');
 // koridorda konuşan iki kişi
 S+=FIG(778,618,120,C.mav)+FIG(860,618,120,C.kir)+D('M752,456H806V484H786L778,494L772,484H752Z','#fff',3)+D('M832,440H886V468H868L860,480L852,468H832Z','#fff',3)+ln('M764,470H794M844,454H874',3);
 return [900,724,S]};
const hafta=()=>{let S='';const k=(x,ad,t,n,alt,f,ic)=>{S+=R(x,20,410,400,f,20,3.5)+R(x+90,20,230,58,'#fff',0,3)+T(x+205,61,ad,34)+yuz(x+80,160,56,F.yusuf)+blok(x+268,160,t,31,240)+ic(x)+[0,1,2,3,4].map(i=>O(x+61+i*72,300,28,i<n?C.yes:'#fff',4)+(i<n?tik(x+61+i*72,300,.62).replace('#2E8B3D','#fff'):'')).join('')+T(x+205,384,alt,32)};
 k(20,'1. hafta','Not almadım.',2,'5 sorudan 2 doğru','#FBE3D3',()=>'');k(470,'2. hafta','Dinlerken not aldım.',4,'5 sorudan 4 doğru','#DCEBF8',()=>'');return [900,440,S]};
X.basla(async()=>{await X.hazirla();
await X.uret('T.D.3.1',{
O02:graf({ad:'Cuma Yayını Oyları',ic:OG.G(0,0,1,I.kulaklik),k:['Masal','Şiir','Türkü','Haber'],v:[9,4,6,3],mx:10,f:[P5,C.sar,P1,C.kir],ek:'Oy sayısı'}),
O04:tab({ic:G(0,14,.9,I.radyo),ih:130,w:[330,420],bas:['Saat','Yayın'],s:34,rh:80,hf:'#FBE3A2',sat:[['14.00-15.00','Türküler'],['15.00-15.30','Masal Saati'],['15.30-16.00','Bilmeceler'],['16.00-16.30','Haberler']]}),
T19:tab({ic:I.tv,ih:136,w:[200,600],bas:['Saat','Program'],s:33,rh:80,hf:'#CDE8C4',sat:[['17.00','Hayvanlar Belgeseli'],['18.00','Haberler'],['19.00','Çizgi Film'],['20.00','Hayvanlar Belgeseli (tekrar)']]})});
await X.uret('T.D.3.2',{T11:graf({ad:'Okunan Kitaplar',ic:I.kitap,k:['3-A','3-B','3-C'],v:[12,18,15],mx:20,et:5,b:24,bw:130,deg:1,f:[P4,C.mav,P3],ek:'Kitap sayısı'})});
await X.uret('T.D.3.3',{T41:tab({ad:'Yusuf’un Tablosu',ic:G(0,0,.5,yuz(0,0,100,F.yusuf)),is:.9,w:[250,530],s:35,rh:84,sat:[['Kişiler','Ayşe, amcası'],['Yer','Dağ evi'],['Zaman','Geçen yaz'],['Olay','Kirpiyi beslemek']],hz:[0,1,2,3].map(()=>['#E9DDF3'])})});
await X.uret('T.D.3.4',{
O03:graf({ad:'Dinlerken İşimize Yarayanlar',ic:I.kulakI,k:['Sessiz ortam','Resimler','Yavaş anlatım','Not almak'],v:[10,8,6,4],mx:10,f:[C.yes,P4,C.mav,P2],ek:'Öğrenci sayısı'}),
O08:tab({ad:'Defne’nin Dinleme Formu',ic:I.liste,w:[540,150,150],bas:['Durum','Evet','Hayır'],s:32,rh:82,hf:'#F9D9C0',sat:[['Salon sessizdi','✓',''],['Konuşanı görebiliyordum','','✓'],['Konuyu merak ediyordum','✓',''],['Karnım toktu','','✓']]}),
T21:graf({ad:'Defne’nin Doğru Cevapları',ic:G(0,0,.5,yuz(0,0,100,F.defne)),is:.9,k:['10. dakika','20. dakika','30. dakika','40. dakika'],v:[9,8,5,3],mx:10,f:[C.tur,C.tur,C.tur,C.tur],bw:84,ek:'Doğru sayısı'}),
T29:kroki(),
T37:tab({ad:'Yusuf’un Dinleme Tablosu',ic:I.kitap,w:[280,290,290],bas:['Masal','Bilmediği kelime','Doğru cevap (10 soruda)'],s:32,rh:82,hh:104,hf:'#CFE3F5',sat:[['Keloğlan','1','9'],['Altın Balık','4','6'],['Değirmenci','8','2']]}),
T45:tab({ad:'Elif’in Dinleme Günlüğü',ic:G(0,0,.5,yuz(0,0,100,F.elif)),is:.9,w:[140,150,205,140,225],bas:['Gün','Oda','Uyku','Karnı','Anladığı bölüm'],s:29,rh:100,hh:96,orta:1,hf:'#FBE3A2',sat:[['1. gün','Sessiz','Az uyumuş','Tok','Yarısı'],['2. gün','Sessiz','İyi uyumuş','Tok','Hepsi']]})});
const mt=yuzN(C.sar,1),uz=yuzN('#A9C8E6',-1);
await X.uret('T.D.3.5',{
O02:tab({ad:'Kerem’in sesli kitap değerlendirmesi',s:34,as:36,w:[560,200],rh:104,sat:[['Okuyanın sesi',mt],['Müzikler',mt],['Hikâyenin sonu',uz]],...{ic:I.kulaklik}}),
O03:graf({ad:'Radyo oyununun en sevdiğim yanı',ic:I.radyo,is:.68,k:['Ses efektleri','Kişilerin konuşması','Konusu'],v:[9,6,3],mx:10,bw:126,f:[P6,C.sar,P3],ek:'Öğrenci sayısı'}),
O06:(()=>{const a=konus('',[[0,'Bir deniz kaplumbağası dün gece kumsala seksen yumurta bıraktı.','sol','#FFF3CF',G(98,100,1.05,I.radyo)],['elif','Kaplumbağa yumurtalarını gece bırakmış.','sag','#DFF0D8'],['mert','Kaplumbağa yumurtalarını denize bırakmış, sekiz taneymiş.','sol','#DCEBF8']]);return a})(),
O10:konus('',[['x','Yarın okul tatilmiş!','sag','#F1F1EE',yuz(800,98,72,{stil:'kasket',sapka:'#6BAF5B',sac:C.kes,giysi:'#8F959B'})],['mert','Yaşasın! Çantamı hazırlamayacağım.','sol','#DCEBF8'],['ece','Ben önce öğretmenimize soracağım.','sag','#FBE3D3']]),
O11:hafta(),
O13:konus('Ressamla söyleşi',[['defne','Söyleşi güzeldi.','sol','#DFF0D8'],['can','Renkleri nasıl karıştırdığını göstermesi hoşuma gitti. Ama sorularımıza az zaman kaldı.','sag','#FFF3CF']],{ic:I.palet}),
T15:graf({ad:'Konuğu dinlerken beni en çok ne zorladı?',as:34,k:['Dışarıdaki gürültü','Bilmediğim sözcükler','Yorgun olmam'],v:[9,5,2],mx:10,bw:118,f:[C.mor,P4,C.su],ek:'Öğrenci sayısı'}),
T23:(()=>{let S=R(16,16,424,500,'#FFF3CF',18,3.5)+G(228,102,.85,I.radyo)+T(228,200,'Radyoda söylenen',34);['Yarın sabah yağmur yağacak.','Öğleden sonra güneş açacak.','Akşam rüzgâr çıkacak.'].forEach((t,i)=>S+=blok(228,262+i*96,t,31,390,'middle',400));
 const q=DF({x:462,y:16,w:422,ar:62,s:31,m:66,h:500,bas:'Zeynep’in notu',t:['Sabah:','\u00a0\u00a0\u00a0\u00a0güneşli','Öğleden sonra:','\u00a0\u00a0\u00a0\u00a0yağmurlu','Akşam:','\u00a0\u00a0\u00a0\u00a0rüzgârlı']});return [900,532,S+q.S]})(),
T30:tab({ad:'Penguenler',ic:I.penguen,is:.85,w:[420,440],bas:['Dinlemeden önce düşündüğüm','Dinlerken duyduğum'],s:31,rh:112,hh:104,sat:[['Penguenler uçabilir.','Kanatları vardır ama uçamaz, yüzer.'],['Penguenler balık yer.','Balık ve karides yer.'],['Penguenler yumurtlar.','Yumurtasını ayaklarının üstünde taşır.']]}),
T40:tab({ad:'Ayşe’nin dinleme günlüğü',ic:G(0,0,.5,yuz(0,0,100,F.ayse)),is:.9,w:[230,390,240],bas:['Gün','Dinlediği yer','Ne kadar anladı'],s:31,rh:100,hh:100,hf:'#DCD0EA',sat:[['Pazartesi','Televizyon açık, salon','Azını'],['Salı','Kapısı kapalı oda','Hepsini'],['Çarşamba','Bulaşık yıkanan mutfak','Yarısını']]}),
T47:konus('Konuşma yararlıydı çünkü…',[['deniz','Hekimin önlüğü bembeyazdı.','sol','#fff'],['elif','Dişimizi iki dakika fırçalamamız gerektiğini öğrendim.','sag','#fff'],['mert','Bütün sınıf oradaydı.','sol','#fff']],{ic:I.dis}),
T49:(()=>{const[y,S]=bas('Okul duyurusu',{s:42});return [900,y+290,S+R(16,y+10,16,250,'#9AA1A8',0)+R(30,y+110,44,14,'#777',2)+G(130,y+118,1.3,I.hop)+bal(306,y+10,576,250,'sol',y+118,'#FFF3CF')+blok(594,y+135,'Kitap şenliğimiz cuma günü saat 14.00’te başlıyor. Bütün 3. sınıfları bekliyoruz!',34,520)]})()});
});
