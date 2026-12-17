import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/_betik")
from ortak_mat import *
Y=Yazici(4); g=Y.g; E=Y.E

k="M.4.1.2.3"
E(k,"09","En çok dört basamaklı doğal sayıları 100’ün katlarıyla zihinden toplar.","Yüzlüklerle Zihinden Toplama",[
  g(k,1,"2450’den yüzer atla. Nereye vardın?",gyuk=22,alt=[kut(K("2450","+","300","=","?2750"))]),
  g(k,2,"Yeşil bloklara turuncu yüzlükleri ekle. Toplam kaç?",genislik="yarim",gyuk=30,alt=[kut(K("3246","+","500","=","?3746"))]),
  g(k,3,"Abaküsteki sayıya 600 ekle.",genislik="yarim",gyuk=30,alt=[kut(K("4352","+","600","=","?4952"))]),
  g(k,4,"Bu toplamada binlik değişiyor. Sonucu bul.",gyuk=28,alt=[kut(K("?3150"))]),
  g(k,5,"Zinciri tamamla.",gyuk=20,cevap="1650, 1950, 2850")
],[
  g(k,6,"Toplama tablosunu zihinden doldur.",gyuk=34,cevap="1500, 1800, 2100 / 2900, 3200, 3500 / 4650, 4950, 5250"),
  g(k,7,"Kumbarada ne kadar para oldu?",genislik="yarim",gyuk=30,alt=[kut(K("?2150 ₺"))]),
  g(k,9,"Kaç yüzlük eklenmeli?",genislik="yarim",ikon="dusun",gyuk=20,alt=[kut(K("?700"))]),
  g(k,8,"Kerem’in toplaması doğru mu? Balona açıklamanı yaz.",ikon="dusun",gyuk=30,satir=1,cevap="Yanlış; 500 yüzlüklere eklenir: 3480 + 500 = 3980."),
  g(k,10,"4700 + 900 işlemini iki yolla zihinden yap.",ikon="dusun",gyuk=30,alt=[kut(K("?5600",on="1. yol:"),K("?5600",on="2. yol:"),yan=True)])
],["100’ün katlarını zihinden eklerim.","Binlik geçişini fark ederim.","Zihinden toplamada farklı yollar kullanırım."],
"Öğrenci dört basamaklı sayılara 100’ün katlarını zihinden ekler; yalnız yüzler ve gerekirse binler basamağının değiştiğini fark eder.",["Basamak blokları, abaküs"],
["1. görevde yalnız yüzler basamağının değiştiğini vurgulayın.","4. görevde 2850 + 300’ü 2850 + 150 + 150 diye bine tamamlayarak gösterin.","10. görevde telafi (+1000 − 100) ve bine tamamlama yollarını karşılaştırın."],
"Önce üç basamaklı sayılara yüzlük ekleyerek başlayın.","Öğrenci 100’ün katlarıyla toplamı 10 000 olan üç farklı işlem yazsın.",
"Öğrenci yüzlüğü onlar basamağına ekleme hatası yapıyor mu?")

k="M.4.1.2.4"
E(k,"10","Doğal sayılarla toplama işlemini gerektiren problemleri çözer.","Toplama Problemleri",[
  g(k,1,"Parçaları topla, bütünü bul.",gyuk=22,alt=[kut(K("?3625"))]),
  g(k,2,"Kitap fuarında üç günde kaç kitap satıldı?",gyuk=32,alt=[kut(K("?5575"))]),
  g(k,3,"Dört okul toplam kaç fidan dikti?",genislik="yarim",gyuk=30,alt=[kut(K("?4200"))]),
  g(k,4,"A şehrinden C şehrine kaç km yol var?",genislik="yarim",gyuk=26,alt=[kut(K("?1925 km"))]),
  g(k,5,"Ayşe kaç adım attı? İkisi birlikte kaç adım attı?",gyuk=26,alt=[kut(K("?1825",on="Ayşe:"),K("?3175",on="Birlikte:"),yan=True)])
],[
  g(k,8,"Fişin toplamını hesapla.",genislik="yarim",gyuk=34,alt=[kut(K("?4205 ₺"))]),
  g(k,9,"Kütüphanede şimdi kaç kitap var?",genislik="yarim",gyuk=34,alt=[kut(K("?4005"))]),
  g(k,6,"İki tribündeki seyirci sayısı kaç? Stat doldu mu?",ikon="dusun",gyuk=28,alt=[kut(K("?6335"))],satir=1,cevap="6335 < 7000; dolmadı, 665 kişilik yer var."),
  g(k,10,"Yusuf’un balonuna kasalarla ilgili bir toplama problemi yaz ve çöz.",ikon="ciz",gyuk=30,satir=1,cevap="Örnek: Tezgâhta toplam kaç meyve var? 1250 + 980 + 1475 = 3705")
],["Problemde verilenleri ve isteneni bulurum.","Toplama ile problem çözerim.","Sonucu kontrol ederim.","Toplama problemi kurarım."],
"Öğrenci toplama gerektiren bir ve iki adımlı problemleri çözer, sonucu kontrol eder ve verilen duruma uygun problem kurar.",["Şerit model kartları"],
["Her problemde önce “ne veriliyor, ne isteniyor” sorusunu sorun.","1. görevde şerit modelin parça-bütün ilişkisini gösterin.","10. görevde öğrencilerin problemlerini birbirine çözdürün."],
"Problemleri şerit modelle çizerek okuyun.","Öğrenci 6. görevi stadın dolması için gereken en az seyirciyle genişletsin.",
"Öğrenci gereksiz veriyi ayıklayabiliyor mu? Sonucun akla yatkınlığını kontrol ediyor mu?")

k="M.4.1.3.1"
E(k,"11","En çok dört basamaklı doğal sayılarla çıkarma işlemini yapar.","Dört Basamaklı Çıkarma",[
  g(k,1,"Çıkarmayı yap.",genislik="yarim",gyuk=34,alt=[kut(K("?3774"))]),
  g(k,2,"Sıfırlı sayıdan çıkar.",genislik="yarim",gyuk=34,alt=[kut(K("?2725"))]),
  g(k,3,"3204’ten 1530 çıkarmak için bir binlik bozuldu. Sonucu bul.",gyuk=30,alt=[kut(K("3204","−","1530","=","?1674"))]),
  g(k,8,"Abaküslerle çıkarma yap.",gyuk=30,alt=[kut(K("5036","−","2419","=","?2617"))])
],[
  g(k,4,"Eksik rakamları bul.",ikon="dusun",genislik="yarim",gyuk=30,cevap="7125 − 2458 = 4667"),
  g(k,7,"Çıkarmayı toplamayla kontrol et.",genislik="yarim",gyuk=30,alt=[kut(K("?3725"))]),
  g(k,5,"Ayşe’nin hatasını bul. Doğrusunu yap.",ikon="isaretle",gyuk=30,alt=[kut(K("?4146",on="Doğrusu:"))],satir=1,cevap="Her basamakta büyükten küçüğü çıkarmış; onluk bozmalı."),
  g(k,6,"2680’den 5000’e sıçrayarak ilerle. Fark kaç?",genislik="yarim",gyuk=24,alt=[kut(K("?2320"))]),
  g(k,9,"Daireye <, > ya da = koy. Neden?",ikon="dusun",genislik="yarim",gyuk=20,satir=1,cevap="=; ikisi de 3001."),
  g(k,10,"Kartların hepsini birer kez kullan. Farkı en büyük olan çıkarmayı yaz.",ikon="dusun",gyuk=32,cevap="9876 − 2035 = 7841")
],["Onluk, yüzlük ve binlik bozarak çıkarırım.","Sıfırlı sayılardan çıkarırım.","Çıkarmayı toplamayla kontrol ederim."],
"Öğrenci en çok dört basamaklı sayılarla bozarak çıkarma yapar, sıfırlı sayılardan çıkarır ve sonucu toplamayla doğrular.",["Basamak blokları, abaküs"],
["3. görevde binlik bozmayı bloklarla canlandırın.","5. görevde “büyükten küçüğü çıkarma” hatasını tartışın.","6. görevde ileri sayarak çıkarma stratejisini gösterin."],
"Önce bozmasız çıkarmalarla, sonra tek bozmalı işlemlerle çalışın.","Öğrenci 10. görevde farkı en küçük olan çıkarmayı da bulsun.",
"Öğrenci sıfırlı basamaklarda bozmayı doğru yapıyor mu?")

k="M.4.1.3.2"
E(k,"12","Üç basamaklı doğal sayılardan 10’un katı olan iki basamaklı doğal sayıları ve 100’ün katı olan üç basamaklı doğal sayıları zihinden çıkarır.","Zihinden Çıkarma",[
  g(k,1,"486’dan onar geri say.",genislik="yarim",gyuk=22,alt=[kut(K("486","−","30","=","?456"))]),
  g(k,2,"845’ten 300 çıkar.",genislik="yarim",gyuk=22,alt=[kut(K("845","−","300","=","?545"))]),
  g(k,3,"Çarpılan onlukları çıkar. Kalan kaç?",genislik="yarim",gyuk=30,alt=[kut(K("673","−","40","=","?633"))]),
  g(k,4,"Abaküsteki sayıdan 400 çıkar.",genislik="yarim",gyuk=30,alt=[kut(K("752","−","400","=","?352"))]),
  g(k,5,"Zinciri tamamla.",gyuk=20,cevap="870, 670, 600")
],[
  g(k,6,"Çıkarma tablosunu zihinden doldur.",gyuk=34,cevap="550, 520, 280 / 705, 675, 435 / 930, 900, 660"),
  g(k,7,"Ece’nin cüzdanında ne kadar kaldı?",genislik="yarim",gyuk=28,alt=[kut(K("?370 ₺"))]),
  g(k,8,"523 − 40 işleminde yüzlük değişiyor. Sonucu bul.",genislik="yarim",gyuk=28,alt=[kut(K("?483"))]),
  g(k,9,"Yusuf’un işlemi doğru mu? Balona açıklamanı yaz.",ikon="dusun",gyuk=30,satir=1,cevap="Yanlış; 300 yüzlerden çıkar: 608 − 300 = 308."),
  g(k,10,"Kutulara hangi sayılar gelmeli?",ikon="dusun",gyuk=20,alt=[kut(K("?600","?40",on="Sırasıyla:"))])
],["10’un katlarını zihinden çıkarırım.","100’ün katlarını zihinden çıkarırım.","Yüzlük geçişinde dikkatli olurum."],
"Öğrenci üç basamaklı sayılardan onluk ve yüzlükleri zihinden çıkarır; hangi basamağın değiştiğini açıklar.",["Basamak blokları, sayı doğrusu"],
["1-2. görevlerde yalnız onlar ya da yüzler basamağının değiştiğini vurgulayın.","8. görevde 523 − 20 − 20 diye parçalayarak çıkarın.","Zincir ve tabloda sonuçları sesli okutun."],
"Sayı doğrusunda onar ve yüzer geri atlayarak başlayın.","Öğrenci 1000 − 370 gibi işlemleri zihinden yapma yolunu açıklasın.",
"Öğrenci 10’un katını çıkarırken birler basamağını değiştiriyor mu?")

k="M.4.1.3.3"
E(k,"13","Doğal sayılarla yapılan çıkarma işleminin sonucunu tahmin eder, tahminini işlem sonucuyla karşılaştırır.","Farkı Tahmin Edelim",[
  g(k,1,"3680 hangi yüzlüğe daha yakın?",gyuk=22,alt=[kut(K("?3700"))]),
  g(k,2,"6820 − 2390 için iki tahmin yap: binlere ve yüzlere yuvarla.",gyuk=30,alt=[kut(K("?5000",on="Binler:"),K("?4400",on="Yüzler:"),K("?4430",on="Gerçek:"),yan=True)]),
  g(k,3,"Kerem’e kaç lira kalır? Tahmin et, sonra hesapla.",genislik="yarim",gyuk=32,alt=[kut(K("?2000",on="≈"),K("?2110",on="="))]),
  g(k,7,"Kitaplıkta kaç kitap kalır? Tahmin et.",genislik="yarim",gyuk=32,alt=[kut(K("?3000",on="≈"),K("?2875",on="="))]),
  g(k,4,"En yakın yüzlüğe yuvarlayarak tahmin et, sonra işlemi yap.",gyuk=30,cevap="≈ 3300 / 3327; ≈ 4200 / 4185; ≈ 4000 / 4006")
],[
  g(k,6,"Tahmin ile gerçek sonuç arasında kaç fark var?",genislik="yarim",gyuk=24,alt=[kut(K("?327"))]),
  g(k,8,"Fark hangi renkli bantta? Boya.",ikon="isaretle",genislik="yarim",gyuk=24,cevap="Yeşil bant (5210 − 1890 = 3320)"),
  g(k,5,"Ayşe’nin tahmini akla yatkın mı? Balona yaz.",ikon="dusun",gyuk=30,satir=1,cevap="Değil; 8000 − 3000 = 5000’e yakındır (gerçek 4840)."),
  g(k,9,"Kimin tahmini gerçek sonuca daha yakın?",ikon="dusun",gyuk=30,alt=[kut(K("?3410",on="Gerçek:"))],satir=1,cevap="Yusuf’un (fark 10)"),
  g(k,10,"Zirveye kaç metre kaldı? Önce tahmin et.",gyuk=34,alt=[kut(K("?2000",on="≈"),K("?2136",on="="),yan=True)])
],["Çıkarmanın sonucunu yuvarlayarak tahmin ederim.","Tahminimi gerçek sonuçla karşılaştırırım.","Hangi tahminin daha yakın olduğunu açıklarım."],
"Öğrenci çıkarma işleminin sonucunu yuvarlayarak tahmin eder, işlem sonucuyla karşılaştırır ve tahminin akla yatkınlığını değerlendirir.",["Sayı doğrusu şeridi"],
["2. görevde binlere ve yüzlere yuvarlamanın yakınlığını karşılaştırın.","6. görevde farkı sayı doğrusunda gösterin.","9. görevde iki tahmini tartıştırın."],
"Önce üç basamaklı sayılarla onlara yuvarlayarak tahmin yaptırın.","Öğrenci tahmini 100’den az sapan bir çıkarma problemi kursun.",
"Öğrenci tahmini, işlemi yaptıktan sonra mı yazıyor?")

k="M.4.1.3.4"
E(k,"14","Doğal sayılarla toplama ve çıkarma işlemini gerektiren problemleri çözer.","Toplama ve Çıkarma Problemleri",[
  g(k,1,"Ece bisikleti aldıktan sonra kaç lirası kalır?",gyuk=32,alt=[kut(K("?2125",on="Toplam param:"),K("?485 ₺",on="Kalan:"),yan=True)]),
  g(k,2,"Grafiğe göre soruları cevapla.",ikon="gozle",genislik="yarim",gyuk=40,satir=2,cevap="Ayşe’nin Kerem’den 440 ₺ fazla; üçünün toplamı 3650 ₺."),
  g(k,3,"Otobüste kaç yolcu oldu?",genislik="yarim",gyuk=30,alt=[kut(K("38","−","12","+","17","=","?43"))]),
  g(k,4,"Kaç tavuk var?",genislik="yarim",gyuk=28,alt=[kut(K("?2375"))]),
  g(k,5,"Eksik parçayı bul.",genislik="yarim",gyuk=22,alt=[kut(K("?1750"))])
],[
  g(k,6,"Ayşe kaç kitap okudu? İkisi birlikte kaç kitap okudu?",gyuk=24,alt=[kut(K("?4730",on="Ayşe:"),K("?8010",on="Birlikte:"),yan=True)]),
  g(k,7,"Kasada ne kadar para üstü alınır?",genislik="yarim",gyuk=34,alt=[kut(K("?62 ₺"))]),
  g(k,9,"İkinci yol kaç km?",genislik="yarim",gyuk=30,alt=[kut(K("?635 km"))]),
  g(k,8,"Yusuf’un hatasını bul. Balona doğrusunu yaz.",ikon="isaretle",gyuk=28,satir=1,cevap="2400 − 650 = 1750; 1750 + 300 = 2050"),
  g(k,10,"Müzeyi 2. gün kaç kişi gezdi? İki günde toplam kaç kişi?",gyuk=28,alt=[kut(K("?2845",on="2. gün:"),K("?5310",on="Toplam:"),yan=True)])
],["Problemi okuyup hangi işlemi yapacağıma karar veririm.","İki adımlı problemleri çözerim.","Grafikten veri okuyarak problem çözerim."],
"Öğrenci toplama ve çıkarma gerektiren bir ve iki adımlı problemleri çözer, grafik ve şerit modelden veri kullanır.",["Şerit model kartları"],
["Problemleri çözmeden önce şerit model çizdirin.","2. görevde grafiğin ölçeğini (250’şer) birlikte okuyun.","8. görevde işlem sırasını tartışın."],
"Tek adımlı problemlerle başlayın, işlemi seçtirmeden önce durumu canlandırın.","Öğrenci grafikten yola çıkarak iki adımlı yeni bir problem kursun.",
"Öğrenci iki adımlı problemde ara sonucu kullanıyor mu? Sonucu kontrol ediyor mu?")
print("ok")
