import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak_hat2")
from h import *
OKU="Yönergeleri siz okuyun; öğrenci resme bakarak cevaplar."
E=[]
# 01 T.Y.1.1
E.append(dict(sinif=1,kod="T.Y.1.1",no="01",kazanim="Yazılı anlatım becerilerini yönetebilme",baslik="Kalemim Yola Çıkıyor",
sayfalar=[[
 G("Hangi resimde Ayşe yazı yazmaya hazır? Altına ✓ koy.",T(1,"T.Y.1.1",1),ikon="isaretle",gyuk=38,genislik="yarim",
   alt=[ISA("1. resim: dik oturuyor","2. resim: ayakta eğilmiş",dogru=0)],cevap="1. resim (sandalyede dik oturan Ayşe)"),
 G("Hangi elma güzel boyanmış? Altına ✓ koy.",T(1,"T.Y.1.1",10),ikon="isaretle",gyuk=38,genislik="yarim",
   alt=[ISA("1. elma: çizginin içinde","2. elma: çizgiden taşmış",dogru=0)],cevap="1. elma (çizginin içinde boyanmış)"),
 G("Yeşil noktadan başla. Kesik çizgilerin üstünden kalemle geç.",T(1,"T.Y.1.1",2),ikon="yaz",gyuk=62,cevap="Gözlem: soldan sağa, yeşil noktadan başlayarak çizgileri izler."),
 G("Hayvanları ve Ece’yi yollarından götür. Sonra soruyu cevapla: Zikzak yol kimin?",T(1,"T.Y.1.1",3),ikon="ciz",gyuk=48,
   alt=[ISA("Kedinin yolu","Tavuğun yolu","Ece’nin yolu",dogru=1)],cevap="Tavuğun yolu zikzak."),
],[
 G("Şekillerin üstünden geç. Yeşil noktadan başla.",T(1,"T.Y.1.1",6),ikon="yaz",gyuk=30,
   alt=[CIZ("",22,etiket="Şimdi şekilleri sen çiz.")],cevap="Gözlem: başlangıç noktasından başlayıp şekli kopmadan tamamlar."),
 G("Ece’yi okula götür. Yolu kalemle çiz.",T(1,"T.Y.1.1",9),ikon="ciz",gyuk=50,genislik="yarim",cevap="Labirentte tek çözüm yolu çizilir."),
 G("Noktaları birleştir. Ne çıktı? Boya.",T(1,"T.Y.1.1",8),ikon="boya",gyuk=50,genislik="yarim",cevap="Ev ve balon"),
 ADIM("Havada çizgi oyunu",["Ayağa kalk. Kolunu uzat.","Havaya büyük bir yuvarlak çiz.","Şimdi dalga çiz, sonra zikzak çiz.","Arkadaşın gözünü kapatsın, sırtına bir çizgi çiz. Hangisi olduğunu bulsun."],rozet="Oyun",cevap="Gözlem: çizgi türlerini hareketle gösterir."),
]],
oz_degerlendirme=["Yazarken dik oturuyorum.","Kalemi çizginin üstünden götürebiliyorum.","Soldan sağa doğru çiziyorum."],
ogretmen=dict(amac="Öğrenci yazmaya uygun oturur, kalemi kontrol eder; dik, yatay, eğik, yuvarlak ve dalgalı çizgileri soldan sağa doğru çizer.",
 materyal=["Kurşun kalem, boya kalemleri","Silgi"],
 uygulama=[OKU,"Önce 1. görevde doğru oturuşu sınıfça canlandırın: sırt dik, ayaklar yerde, defter karşıda.","3. görevde her satıra yeşil noktadan başlandığını gösterin; acele etmeden, kalemi kaldırmadan çizilmesini isteyin.","4 ve 6. görevde parmakla önce yolu izletin, sonra kalemle çizdirin.","8. görev hareketli: sıraların arasında yapılabilir; yorulan eli dinlendirir."],
 farklilastirma=dict(destek="Kesik çizgileri kalın kalemle belirginleştirin; elini tutarak birlikte çizin. 3. görevde ilk üç satır yeterli.",zengin="Öğrenci kendi labirentini çizsin, arkadaşı çözsün."),
 olcme="Kalemi doğru tutuyor mu? Çizgiye başlangıç noktasından başlıyor mu? Soldan sağa yönü koruyor mu? Boyarken çizgide kalabiliyor mu?")))
# 02 T.D.1.2
E.append(dict(sinif=1,kod="T.D.1.2",no="02",kazanim="Dinledikleri/izledikleri ile ilgili anlam oluşturabilme",baslik="Dinle, Anla, Göster",
sayfalar=[[
 G("Öğretmenin “Uçurtma” hikâyesini okuyacak. Dinle. Hikâye nerede geçiyor? O resme ✓ koy.",T(1,"T.D.1.2",9),ikon="dinle",gyuk=52,genislik="yarim",cevap="Park (sol üstteki resim)"),
 G("Kerem’e kim yardım etti? Altına ✓ koy.",T(1,"T.D.1.2",10),ikon="isaretle",gyuk=40,genislik="yarim",cevap="Dede (soldan 2. kişi)"),
 G("Hikâyeyi sıraya koy. Resimlerin altına 1, 2, 3 yaz.",T(1,"T.D.1.2",14),ikon="yaz",gyuk=48,cevap="1. resim: 2 · 2. resim: 1 · 3. resim: 3"),
 G("Kerem, Ayşe’ye yardım etmişti. Ayşe ona hediye veriyor. Ayşe ne der? Söyle. Sonra balona bir kalp çiz.",T(1,"T.D.1.2",11),ikon="konus",gyuk=46,genislik="yarim",cevap="“Bana yardım ettiğin için teşekkür ederim.”"),
 CIZ("Hikâyede uçurtma ağaca takıldı. Sen olsan ne yapardın? Çiz.",46,genislik="yarim",cevap="Öğrenciye özgü (bir büyükten yardım istemek beklenir)."),
],[
 G("Şimdi “Doğum Günü” hikâyesini dinle. Resimdeki çocukları say. Sayıyı kutuya yaz.",T(1,"T.D.1.2",12),ikon="dinle",gyuk=50,
   alt=[{"tip":"kutular","satirlar":[{"on":"Çocuk sayısı:","degerler":[{"cevap":"4"}]}]}],cevap="4"),
 G("Ayşe’ye hangi hediyeler geldi? Hikâyede geçenleri boya.",T(1,"T.D.1.2",6),ikon="boya",gyuk=46,cevap="Top ve kitap"),
 CIZ("Akşam bu hikâyelerden birini ailene anlat. Sonra en sevdiğin yeri çiz.",34,ikon="grup",rozet="Ailemle",etiket="Hikâyede en sevdiğim yer"),
]],
oz_degerlendirme=["Hikâyenin nerede geçtiğini söyleyebiliyorum.","Hikâyedeki kişileri hatırlıyorum.","Olayları sırayla anlatabiliyorum."],
ogretmen=dict(amac="Öğrenci dinlediği kısa hikâyenin yerini, kişilerini ve olay sırasını belirler; ayrıntıları resimle eşleştirir.",
 materyal=["Boya kalemleri"],
 uygulama=[OKU,"Dinleme metni 1 (Uçurtma): “Kerem parkta uçurtma uçuruyordu. Birden rüzgâr esti. Uçurtma ağaca takıldı. Kerem çok üzüldü. Dedesi yanına geldi. Uzun bir sopayla uçurtmayı ağaçtan indirdi. Kerem dedesine sarıldı ve ‘Teşekkür ederim dedeciğim.’ dedi.” Metni iki kez okuyun, sonra 1-5. görevlere geçin.","Dinleme metni 2 (Doğum Günü): “Bugün Ayşe’nin doğum günü. Masada kocaman bir pasta var. Odayı rengârenk balonlarla süslediler. Ece, Kerem ve Yusuf geldi. Ece, Ayşe’ye bir kitap aldı. Kerem ile Yusuf da bir top getirdi. Ayşe çok sevindi.” Sonra 6 ve 7. görevler.","3. görevde resimlerin karışık olduğunu söyleyin: “Önce ne oldu?” diye sorun.","6. görevde Ayşe dahil 4 çocuk var; öğrencinin Ayşe’yi de saydığını kontrol edin."],
 farklilastirma=dict(destek="Metni cümle cümle okuyun, her cümleden sonra resmi gösterin. Sıralamada yalnız “ilk” ve “son” resmi buldurun.",zengin="Uçurtma hikâyesine yeni bir son uydurup sınıfa anlatsın."),
 olcme="Mekânı ve kişiyi doğru seçiyor mu? Olayları sıralarken “önce, sonra, en sonunda” sözcüklerini kullanıyor mu? Hikâyede geçmeyen varlıkları ayırt ediyor mu?")))
# 03 T.D.1.3
E.append(dict(sinif=1,kod="T.D.1.3",no="03",kazanim="Dinlediklerini/izlediklerini çözümleyebilme",baslik="Neden Oldu, Ne Olacak?",
sayfalar=[[
 G("Hikâyeyi dinle. Çocuklar neden eve girdi? ✓ koy.",T(1,"T.D.1.3",1),ikon="dinle",gyuk=40,genislik="yarim",
   alt=[ISA("Yağmur yağdı.","Topları patladı.","Acıktılar.",dogru=0)],cevap="Yağmur yağdı."),
 G("Top yola kaçtı. Servis geliyor. Kerem ne yapmalı? ✓ koy.",T(1,"T.D.1.3",3),ikon="dusun",gyuk=40,genislik="yarim",
   alt=[ISA("Hemen yola koşar.","Durur, bir büyükten yardım ister.",dogru=1)],cevap="Durur, bir büyükten yardım ister."),
 G("Hangi çocuk yanlış davranıyor? Onu daire içine al.",T(1,"T.D.1.3",5),ikon="gozle",gyuk=56,genislik="yarim",cevap="Sağ üstteki resim: paketi yere atıp yürüyen çocuk"),
 G("Ece’nin sabahını sırala. Kutulara 1, 2, 3, 4 yaz.",T(1,"T.D.1.3",8),ikon="yaz",gyuk=56,genislik="yarim",cevap="Okul kapısı 4 · El yıkama 1 · Okula yürüme 3 · Kahvaltı 2"),
],[
 G("Ece ve annesi salonu hazırlıyor. Birazdan ne olacak? Söyle, sonra çiz.",T(1,"T.D.1.3",10),ikon="dusun",gyuk=40,genislik="yarim",
   alt=[CIZ("",34)],cevap="Doğum günü kutlaması olacak (pasta, balon, hediye)."),
 G("İki çocuk aynı legoyu istiyor. Öğretmen ne dedi? Arkadaşınla konuşun.",T(1,"T.D.1.3",13),ikon="konus",gyuk=40,genislik="yarim",rozet="İkili",cevap="“Sırayla oynayın.” ya da “Birlikte oynayın.”"),
 G("Kedi ne istiyordu? Sonunda ne oldu? Anlat.",T(1,"T.D.1.3",14),ikon="konus",gyuk=36,cevap="Kedi açtı/süt istiyordu; Kerem süt koydu, kedi sütünü içti."),
 ADIM("“Sonra ne olur?” oyunu",["Öğretmenin bir olay söyler: “Yere su döküldü…”","Sırası gelen çocuk “Sonra…” diye devam eder.","Doğru bir sonuç söyleyen bir adım ileri gelir."],rozet="Oyun",cevap="Gözlem: olayın sonucunu mantıklı tahmin eder."),
]],
oz_degerlendirme=["Bir olayın nedenini söyleyebiliyorum.","Sonra ne olacağını tahmin edebiliyorum.","Doğru ve yanlış davranışı ayırabiliyorum."],
ogretmen=dict(amac="Öğrenci dinlediği/izlediği olaylarda neden-sonuç ilişkisi kurar, sonrasını tahmin eder ve davranışları değerlendirir.",
 materyal=["Boya kalemleri"],
 uygulama=[OKU,"1. görev dinleme metni: “Kerem ile Yusuf parkta top oynuyordu. Gökyüzünü kara bulutlar kapladı. Yağmur başladı. Çocuklar koşarak eve girdi. Salonda lego oynadılar.”","2. görevde güvenlik vurgusu yapın: yola asla koşulmaz.","4. görevde önce resimleri tek tek anlattırın, sonra sıralatın.","6. görevi ikili yaptırın; birkaç ikiliye çözümü sınıfa söyletin.","7. görev: “Kedi kapıda bekliyordu. Kerem bir kaba süt koydu. Kedi sütü içti.”"],
 farklilastirma=dict(destek="4. görevde yalnız ilk ve son resmi buldurun. Tahmin görevlerinde iki seçenek sunun.",zengin="Yağmur hikâyesinde çocuklar dışarıda kalsaydı ne olurdu, anlatsın."),
 olcme="“Neden?” sorusuna “çünkü” ile cevap veriyor mu? Tahminleri resimdeki ipuçlarına dayanıyor mu? Yanlış davranışı gerekçesiyle söylüyor mu?")))
SEC=sys.argv[1:]
for d in E:
    if not SEC or d["kod"] in SEC: kaydet(d)
