import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/_betik")
from ortak_mat import *
Y=Yazici(2); g=Y.g; E=Y.E

k="MAT.2.1.3"
E(k,"08","Sayıların sırasını belirleyebilme","Sayıları Sıralıyorum",[
  g(k,1,"Kartlardaki sayıları küçükten büyüğe sırala.",gyuk=30,alt=[kut(K("?40","<","?47","<","?70","<","?74"))]),
  g(k,2,"Çocukların kartlarına bak. Büyükten küçüğe doğru adlarını yaz.",gyuk=40,alt=[kut(K("?Yusuf","?Kerem","?Ayşe","?Ece",ok=True))],cevap="Yusuf 85, Kerem 63, Ayşe 58, Ece 36"),
  g(k,8,"Dairelere <, > ya da = yaz.",gyuk=30,cevap="56 < 65, 80 > 79, 33 = 33"),
  g(k,4,"Hangi sayı daha büyük? Neden? Yaz.",ikon="dusun",gyuk=32,satir=1,cevap="41 daha büyük; 4 onluk 3 onluktan fazladır (birlik sayısı önemli değil).")
],[
  g(k,7,"Yusuf kitapları küçükten büyüğe dizdiğini söylüyor. Yanlış yerdeki kitapları daire içine al. Doğru sırayı yaz.",ikon="isaretle",gyuk=36,alt=[kut(K("?45","?49","?54","?59","?94",ok=True))]),
  g(k,6,"Göğüs numarası en küçük olan Kerem yarışı birinci mi bitirecek? Ne düşünüyorsun?",ikon="dusun",gyuk=36,satir=1,cevap="Yarıştaki sıra konuma göredir, göğüs numarasına göre değil."),
  g(k,11,"Kartlarla iki basamaklı sayılar yaz.",genislik="yarim",gyuk=24,alt=[kut(K("?75",on="En büyük:")),kut(K("?25",on="En küçük:"))]),
  g(k,10,"Puan tablosuna göre birinci kim?",genislik="yarim",gyuk=40,satir=1,cevap="Yusuf (97)")
],["İki sayıyı karşılaştırırım.","Sayıları küçükten büyüğe ve büyükten küçüğe sıralarım.","<, > ve = işaretlerini doğru kullanırım."],
"Öğrenci 100’e kadar sayıları onluk ve birlik sayısına bakarak karşılaştırır, sıralar ve sembollerle gösterir.",["Sayı kartları"],
["1. görevde önce onluklara bakmayı öğretin.","4. görevde blokları sayarak karşılaştırma yaptırın.","6. görevde sıra ile numara farkını tartışın."],
"Sayıları sayı doğrusunda gösterip “sağdaki büyüktür” kuralıyla çalışın.","Öğrenci 3 rakam kartıyla yazılabilecek bütün sayıları büyükten küçüğe sıralasın.",
"Öğrenci önce onlar basamağına mı bakıyor? 38 ile 41’de birlik sayısına aldanıyor mu?")

k="MAT.2.1.4"
E(k,"09","İleriye ve geriye doğru ritmik sayabilme","Ritmik Sayma Yolculuğu",[
  g(k,3,"Eldivenleri ikişer say. Kaç eldiven var?",gyuk=34,alt=[kut(K("2","4","?6","?8","?10","?12","?14",ok=True))]),
  g(k,2,"50’den geriye beşer say. Boş kutulara yaz.",gyuk=28,cevap="25, 20"),
  g(k,7,"Kurbağa taşlarda geriye dörder atlıyor. Boş taşlara yaz.",genislik="yarim",gyuk=34,cevap="28, 20"),
  g(k,6,"Üçer sayıyoruz. Boş kutulara yaz.",genislik="yarim",gyuk=42,cevap="27, 30"),
  g(k,14,"Her tabakta 3 elma var. Üçer sayarak kaç elma olduğunu bul.",gyuk=30,alt=[kut(K("3","6","?9","?12","?15","?18",ok=True))])
],[
  g(k,9,"Beşer sayarken bir sayı atlanmış. Hangisi? Yaz.",ikon="isaretle",gyuk=24,alt=[kut(K("?50",on="Atlanan:"))]),
  g(k,12,"100’den geriye onar say. Boş kutulara yaz.",gyuk=26,cevap="50, 40"),
  g(k,13,"İki dizinin kurallarını bul. Boş kutuları doldur.",gyuk=30,cevap="Üst: ikişer → 8; alt: dörder → 16"),
  g(k,10,"Koyunların bacaklarını dörder say.",genislik="yarim",gyuk=30,alt=[kut(K("?20"))]),
  g(k,11,"Bisikletlerin tekerleklerini ikişer say.",genislik="yarim",gyuk=30,alt=[kut(K("?12"))])
],["İkişer, üçer, dörder, beşer ve onar sayarım.","Geriye doğru ritmik sayarım.","Ritmik saymayı nesneleri saymakta kullanırım."],
"Öğrenci 100’e kadar ikişer, üçer, dörder, beşer ve onar ileri ve geri ritmik sayar; ritmik saymayı gruplanmış nesneleri saymada kullanır.",["Yüzlük tablo"],
["Görevlerden önce sınıfça alkışla ritmik sayın.","Geriye saymalarda sayı doğrusunu tahtada gösterin.","8. ve 9. görevlerde “kaçar kaçar sayacağız?” sorusuyla başlayın."],
"Yüzlük tabloyu boyayarak ritmik saymayı görselleştirin.","Öğrenci 100’den geriye yedişer sayarak nereye kadar inebileceğini bulsun.",
"Öğrenci onluk geçişlerde (28→32) hata yapıyor mu? Geriye saymada yön karışıyor mu?")

k="MAT.2.1.5"
E(k,"10","Sayı ve sayı temsiline dönüşen şekil örüntülerine dayalı çıkarım yapabilme","Örüntünün Sırrı",[
  g(k,1,"Örüntü nasıl büyüyor? 4. adımı çiz. Kaç küp olur?",ikon="ciz",gyuk=34,alt=[kut(K("1","3","5","?7",ok=True))]),
  g(k,3,"Çubuklarla kareler yapılmış. Tabloyu doldur.",gyuk=30,alt=[tablo(["Kare sayısı","1","2","3","4"],[["Çubuk sayısı","4","7","10","?13"]])]),
  g(k,6,"Sayıların kuralını bul. Boş kartları doldur.",genislik="yarim",gyuk=22,alt=[kut(K("?21","?25"))],cevap="Dörder artıyor: 21, 25"),
  g(k,7,"Basamaklardaki sayılar azalıyor. Boşluğa yaz.",genislik="yarim",gyuk=30,alt=[kut(K("?33"))])
],[
  g(k,8,"Her adımda kaç çiçek açıyor? Tabloyu tamamla.",gyuk=30,cevap="12, 15 (üçer artıyor)"),
  g(k,12,"Örüntüde bir hata var. Hatalı grubu daire içine al. Nasıl düzeltirsin?",ikon="isaretle",gyuk=22,satir=1,cevap="3. grup; bir daire eksik (○○△ olmalı)."),
  g(k,9,"Tarhlardaki çiçekler artıyor. 4. tarha kaç çiçek dikilmeli? Çiz.",ikon="ciz",genislik="yarim",gyuk=30,alt=[kut(K("?8"))]),
  {"tip":"cizim","ikon":"boya","genislik":"yarim","yonerge":"Kendi büyüyen örüntünü çiz. İlk üç adımını çiz, arkadaşın 4. adımı bulsun.","yuk":44}
],["Örüntünün kuralını bulurum.","Örüntüde sonraki adımı çizerim.","Örüntüdeki hatayı fark ederim."],
"Öğrenci sayı ve şekil örüntülerinde kuralı belirler, sonraki adımları bulur ve örüntüdeki hatayı düzeltir.",["Küpler, kibrit çubuğu ya da pipet"],
["2. görevi gerçek çubuklarla kurdurun.","Her görevde “her adımda ne ekleniyor?” sorusunu sorun.","Son görevde ikililer örüntülerini değiştirsin."],
"Örüntüyü küplerle adım adım kurdurun.","Öğrenci 10. adımda kaç çubuk gerektiğini tablo uzatarak bulsun.",
"Öğrenci artış miktarını mı, toplam sayıyı mı izliyor? Tekrar eden örüntü ile büyüyen örüntüyü ayırabiliyor mu?")

k="MAT.2.1.6"
E(k,"11","Bir çokluktaki ilişkilerden yararlanarak 50’ye kadar olan nesnelerin sayısını tahmin edebilme","Tahmin Et, Sonra Say",[
  g(k,1,"Küçük kavanozda 10 bilye var. Büyük kavanozda yaklaşık kaç bilye var?",ikon="dusun",gyuk=36,alt=[kut(K("10","20","40"))],cevap="Yaklaşık 40"),
  g(k,2,"Halkanın içinde 10 yıldız var. Hepsi yaklaşık kaç tane? Tahmin et, sonra say.",ikon="dusun",gyuk=40,alt=[kut(K("?",on="Tahminim:"),K("?36",on="Saydım:"),yan=True)]),
  g(k,7,"Üst rafta 10 kitap var. Kitaplıkta yaklaşık kaç kitap var?",ikon="dusun",genislik="yarim",gyuk=40,alt=[kut(K("?40"))]),
  g(k,12,"Otoparkta yaklaşık kaç araba var?",ikon="dusun",genislik="yarim",gyuk=40,alt=[kut(K("?34"))],cevap="3 dolu sıra (30) + 4 = 34")
],[
  g(k,13,"Hangi tarafta daha çok nesne var? Görünüşe aldanma! Tahmin et, daire içine al.",ikon="isaretle",gyuk=34,cevap="Sağdaki (30 küçük bilye)."),
  g(k,11,"Ok hangi sayıyı gösteriyor olabilir?",ikon="dusun",gyuk=24,alt=[kut(K("?30"))],cevap="Yaklaşık 30"),
  tablo(["Ne sayıyoruz?","Tahminim","Saydım","Fark"],[["Sınıftaki sandalyeler","?","?","?"],["Bir avuç fasulye","?","?","?"]],yuk=11,ikon="grup",rozet="İkili",yonerge="Tahmin et, sonra say. Farkı yaz.",cevap="Sınıfa göre değişir.")
],["10’luk bir öbekten yararlanarak tahmin ederim.","Tahminimi sayarak kontrol ederim.","Görünüşe aldanmadan tahmin ederim."],
"Öğrenci 10’luk referans öbeği kullanarak 50’ye kadar çoklukları tahmin eder ve tahminini sayarak kontrol eder.",["Fasulye, kavanoz"],
["Tahmin sırasında saymayı engelleyin (süre verin).","1. görevde büyük kavanozun küçükten kaç kat olduğunu sorun.","5. görevde büyüklük ile sayının farklı olduğunu tartışın."],
"10’luk öbekleri somut nesnelerle oluşturup tahmin ettirin.","Öğrenci bir sayfadaki kelime sayısını satır sayısından tahmin etsin.",
"Öğrenci referans öbeği kullanıyor mu? Tahmini ile sayı arasındaki fark azalıyor mu?")

k="MAT.2.2.1"
E(k,"12","Toplama ve çıkarma işlemleri gerektiren günlük yaşam problemlerini çözebilme","Problem Çözüyorum",[
  g(k,4,"Ece’nin yanında 35, Kerem’in yanında 24 kitap var. Toplam kaç kitap var? Ece’nin kaç kitabı fazla?",gyuk=36,alt=[kut(K("35","+","24","=","?59")),kut(K("35","−","24","=","?11"))]),
  g(k,1,"Şeride bak. Bütün 63. Bir parça 25. Diğer parça kaç?",gyuk=24,alt=[kut(K("63","−","25","=","?38"))]),
  g(k,3,"Otobüste 36 yolcu vardı. 8 çocuk bindi, 15 kişi indi. Şimdi otobüste kaç kişi var?",gyuk=36,alt=[kut(K("36","+","8","=","?44")),kut(K("44","−","15","=","?29"))])
],[
  g(k,5,"Kutuda 50 kurabiye vardı. 12 tanesi yendi, sonra 20 kurabiye kondu. Kutuda kaç kurabiye oldu?",gyuk=30,satir=1,cevap="50 − 12 = 38; 38 + 20 = 58"),
  g(k,12,"Kutuya hangi sayı gelmeli?",ikon="dusun",genislik="yarim",gyuk=22,alt=[kut(K("?47"))],cevap="81 − 34 = 47"),
  g(k,6,"38’den 20 ve 5 atla. Nereye vardın?",genislik="yarim",gyuk=26,alt=[kut(K("?63"))]),
  {"tip":"yazi","ikon":"yaz","yonerge":"Resimdeki gibi bir problem sen yaz: Bir kumbarada 47 lira, diğerinde 26 lira var. Bu sayılarla bir soru yaz ve çöz.","satir":3,"cevap":"Örnek: İkisinde toplam kaç lira var? 47 + 26 = 73"}
],["Problemi okuyup ne istendiğini bulurum.","Toplama ya da çıkarmayı seçerim.","Kendi problemimi yazarım."],
"Öğrenci 100’e kadar sayılarla toplama ve çıkarma gerektiren günlük yaşam problemlerini çözer, şerit modeliyle gösterir ve problem kurar.",["Onluk-birlik blokları"],
["Her problemde “Ne biliyoruz? Ne soruluyor?” sorularını sorun.","2. görevde şerit modelinin parça-bütün ilişkisini anlatın.","Son görevde problemleri arkadaşlar değiştirerek çözsün."],
"Sayıları 20’ye kadar küçülterek aynı problemleri bloklarla çözdürün.","Öğrenci iki işlem gerektiren bir problem kurup çözsün.",
"Öğrenci hangi işlemi seçeceğini gerekçelendirebiliyor mu? Onluk bozmada hata yapıyor mu?")

k="MAT.2.2.2"
E(k,"13","Toplama ve çıkarma işlemlerinin sonuçlarını tahminde bulunarak ve zihinden işlem yaparak muhakeme edebilme","Kafadan Hesap",[
  g(k,1,"Sayıları en yakın onluğa yuvarla, sonucu tahmin et.",gyuk=28,alt=[kut(K("38","→","?40"),K("52","→","?50"),K("Tahmin:","?90"),yan=True)]),
  g(k,5,"39 + 42 işleminin sonucu hangisine en yakın? Daire içine al.",ikon="isaretle",genislik="yarim",gyuk=30,cevap="80"),
  g(k,3,"Zihninden topla: 46 + 30",genislik="yarim",gyuk=30,alt=[kut(K("?76"))]),
  g(k,4,"49 + 25 işlemini 49’u 50’ye tamamlayarak yap.",ikon="dusun",gyuk=30,alt=[kut(K("49","+","1","=","?50")),kut(K("50","+","24","=","?74"))])
],[
  g(k,7,"73’ten önce 20, sonra 3 geri git.",gyuk=28,alt=[kut(K("73","→","?53","→","?50",ok=True))]),
  g(k,11,"Hangi işlemin sonucu daha büyük? Daireye > ya da < koy.",ikon="dusun",gyuk=24,cevap="61 − 28 = 33 > 59 − 30 = 29"),
  g(k,10,"Serviste 45 koltuk var. 28 ve 14 kişilik iki grup binebilir mi? Tahmin et, açıkla.",ikon="dusun",gyuk=34,satir=1,cevap="Evet; 28 + 14 = 42, 45’ten az."),
  oyun("Kafadan Hesap Yarışı",["Öğretmen “35 + 20” gibi bir işlem söylesin.","Öğrenciler kâğıt kalem kullanmadan sonucu tahtaya yazsın.","Nasıl düşündüğünü anlatan öğrenci bir puan alsın."])
],["Sonucu tahmin ederim.","Onlukları kullanarak zihinden toplar, çıkarırım.","Tahminimi işlemle karşılaştırırım."],
"Öğrenci toplama ve çıkarmanın sonucunu en yakın onluğa yuvarlayarak tahmin eder, onluklara tamamlama ve parçalama stratejileriyle zihinden işlem yapar.",["Yüzlük tablo"],
["Kâğıt-kalem işlem yaptırmadan önce tahmin istenir.","4. görevde stratejiyi tahtada ok diyagramıyla gösterin.","Oyunda farklı stratejileri sınıfla paylaşın."],
"Önce yalnız onlukları ekleme (46 + 30) ile çalışın.","Öğrenci 98 + 47 gibi bir işlemi tamamlama stratejisiyle açıklasın.",
"Öğrenci yuvarlamada en yakın onluğu doğru seçiyor mu? Zihinden işlemde onlukları mı birlikleri mi önce işliyor?")
print("ok")
