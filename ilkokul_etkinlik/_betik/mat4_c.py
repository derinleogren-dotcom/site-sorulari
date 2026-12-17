import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/_betik")
from ortak_mat import *
Y=Yazici(4); g=Y.g; E=Y.E

k="M.4.1.4.1"
E(k,"15","Üç basamaklı doğal sayılarla iki basamaklı doğal sayıları çarpar.","Çarpma Yapalım",[
  g(k,1,"Çarpmayı yap. Kısmi çarpımları da yaz.",genislik="yarim",gyuk=36,cevap="944, 472(0), 5664"),
  g(k,2,"Alan modelini doldur. Parçaları topla.",genislik="yarim",gyuk=36,cevap="4000 + 600 + 120 + 800 + 120 + 24 = 5664"),
  g(k,3,"İkinci satır neden bir basamak kaydırıldı? Sonucu yaz.",ikon="dusun",gyuk=30,alt=[kut(K("?7176"))],satir=1,cevap="Çünkü 312 × 20 = 6240; onlar basamağından başlar."),
  g(k,5,"Bir yığında 136 kitap var. 24 yığında kaç kitap var?",gyuk=30,alt=[kut(K("?3264"))])
],[
  g(k,6,"Kerem’in hatasını bul. Balona doğrusunu yaz.",ikon="isaretle",gyuk=30,alt=[kut(K("?2982",on="Doğrusu:"))],cevap="İkinci kısmi çarpımı kaydırmamış."),
  g(k,4,"Eksik rakamı bul.",ikon="dusun",genislik="yarim",gyuk=28,alt=[kut(K("?4"))]),
  g(k,8,"16 konserve kaç lira eder?",genislik="yarim",gyuk=28,alt=[kut(K("?2000 ₺"))]),
  g(k,7,"Çarpım tablosunu doldur.",gyuk=26,cevap="1440, 2400, 3000 / 3660, 6100, 7625"),
  g(k,10,"Servis 24 günde kaç km yol yapar?",genislik="yarim",gyuk=28,alt=[kut(K("?2760 km"))]),
  g(k,9,"Kartlarla çarpımı en büyük olan işlemi kur.",ikon="dusun",genislik="yarim",gyuk=28,satir=1,cevap="653 × 74 = 48 322")
],["Üç basamaklı bir sayıyı iki basamaklı bir sayıyla çarparım.","Kısmi çarpımları doğru basamağa yazarım.","Alan modeliyle çarpmayı açıklarım."],
"Öğrenci üç basamaklı sayıları iki basamaklı sayılarla alt alta ve alan modeliyle çarpar, kısmi çarpımları doğru hizalar.",["Kareli kâğıt"],
["2. görevde alan modeli ile alt alta çarpmayı karşılaştırın.","3. görevde kaydırmanın 10 ile çarpmaktan geldiğini vurgulayın.","9. görevde öğrencilerin denemelerini tahtada sıralayın."],
"Önce iki basamaklı × bir basamaklı çarpmayı alan modeliyle tekrar edin.","Öğrenci 9. görevde çarpımı en küçük işlemi de bulsun.",
"Öğrenci ikinci kısmi çarpımı kaydırıyor mu? Elde eklemelerini doğru yapıyor mu?")

k="M.4.1.4.2"
E(k,"16","Üç doğal sayı ile yapılan çarpma işleminde sayıların birbirleriyle çarpılma sırasının değişmesinin, sonucu değiştirmediğini gösterir.","Sıra Değişse de Sonuç Aynı",[
  g(k,1,"Yapıda kaç küp var? Üç farklı sırayla çarp.",gyuk=34,alt=[kut(K("?24"))],satir=1,cevap="(4 × 3) × 2 = 4 × (3 × 2) = (4 × 2) × 3 = 24"),
  g(k,2,"İki işlemi yap. Ne fark ettin?",ikon="dusun",genislik="yarim",gyuk=26,alt=[kut(K("?70","?70"))]),
  g(k,3,"Kasalarda kaç yumurta var?",genislik="yarim",gyuk=26,alt=[kut(K("?60"))]),
  g(k,6,"Tepsilerde kaç kurabiye var? İki yolla bul.",gyuk=30,alt=[kut(K("?60"))],satir=1,cevap="(3 × 4) × 5 = 60; 3 × (4 × 5) = 60")
],[
  g(k,4,"Yusuf’un sorusunu cevapla. Balona yaz.",ikon="dusun",gyuk=30,satir=1,cevap="300; çarpanların sırası değişince sonuç değişmez."),
  g(k,5,"İşlemleri sonuçlarıyla eşleştir.",ikon="eslestir",genislik="yarim",gyuk=28,cevap="6 × 5 × 2 = 60, 8 × 3 × 5 = 120, 2 × 7 × 5 = 70"),
  g(k,7,"Kutulara gelen sayıları bul.",ikon="dusun",genislik="yarim",gyuk=22,alt=[kut(K("?100","?25"))]),
  g(k,9,"Hangi sıra kolay? İki yolla hesapla.",ikon="dusun",gyuk=24,alt=[kut(K("?1300"))],cevap="25 × 4 = 100 önce; 100 × 13 = 1300"),
  {"tip":"dy","ikon":"isaretle","yonerge":"Doğru ise D, yanlış ise Y’yi daire içine al.","ifadeler":[{"ifade":"2 × 9 × 5 = 9 × 10","cevap":"D"},{"ifade":"4 × 6 × 5 = 4 × 30","cevap":"D"},{"ifade":"3 × 7 × 2 = 21 × 3","cevap":"Y"}],"duzeltme":"3 × 7 × 2 = 42; 21 × 3 = 63."}
],["Üç sayıyı farklı sıralarla çarparım.","Sıra değişince sonucun değişmediğini gösteririm.","Kolay sırayı seçerek hesaplarım."],
"Öğrenci üç sayının çarpımında çarpılma sırasının sonucu değiştirmediğini modellerle gösterir ve kolay sırayı seçer.",["Birim küpler"],
["1. görevde küp yapısını sınıfta birim küplerle kurun.","9. görevde 25 × 4 = 100 kolaylığını gösterin.","Doğru-yanlış maddelerini gerekçelendirin."],
"Birim küplerle küçük yapılar kurdurup katları sayın.","Öğrenci 5 × 17 × 20 gibi işlemleri zihinden yapma yolunu açıklasın.",
"Öğrenci kolay sırayı (10 ya da 100 yapan çarpanları) fark ediyor mu?")

k="M.4.1.4.3"
E(k,"17","En çok üç basamaklı doğal sayıları 10, 100 ve 1000’in en çok dokuz katı olan doğal sayılarla; en çok iki basamaklı doğal sayıları 5, 25 ve 50 ile kısa yoldan çarpar.","Kısa Yoldan Çarpalım",[
  g(k,1,"34 × 300 işlemini iki adımda yap.",gyuk=22,alt=[kut(K("?102","?10 200",on="Sırasıyla:"))]),
  g(k,2,"Tabloyu kısa yoldan doldur.",gyuk=30,cevap="240, 4800, 36 000 / 900, 18 000, 135 000 / 4160, 83 200, 624 000"),
  g(k,5,"46 × 5: önce 10 ile çarp, sonra ikiye böl.",genislik="yarim",gyuk=22,alt=[kut(K("?460","?230"))]),
  g(k,7,"36 × 25: önce 100 ile çarp, sonra dörde böl.",genislik="yarim",gyuk=22,alt=[kut(K("?3600","?900"))])
],[
  g(k,3,"18 tane 50 lira kaç lira eder?",genislik="yarim",gyuk=26,alt=[kut(K("?900 ₺"))]),
  g(k,4,"36 tane 25 kuruş kaç lira eder?",genislik="yarim",gyuk=26,alt=[kut(K("?9 ₺"))]),
  g(k,6,"Ece’nin hatasını bul. Balona yaz.",ikon="isaretle",gyuk=28,alt=[kut(K("?5000",on="Doğrusu:"))],cevap="125 × 4 = 500; 10 ile de çarpılmalı."),
  g(k,9,"Kutulara gelen sayıları bul.",ikon="dusun",genislik="yarim",gyuk=20,alt=[kut(K("?8","?100"))]),
  g(k,10,"İşlemleri sonuçlarıyla eşleştir.",ikon="eslestir",genislik="yarim",gyuk=26,cevap="18 × 50 = 900, 18 × 25 = 450, 18 × 5 = 90"),
  oyun("Kısa Yol Yarışı",["Öğretmen tahtaya 48 × 25 gibi bir işlem yazar.","İkililer kısa yolu söyleyerek sonucu bulur.","Doğru kısa yolu ilk açıklayan ikili puan alır."],ikili=True)
],["10, 100 ve 1000’in katlarıyla kısa yoldan çarparım.","5, 25 ve 50 ile kısa yoldan çarparım.","Kısa yolu açıklarım."],
"Öğrenci 10, 100, 1000’in katlarıyla ve 5, 25, 50 ile kısa yoldan çarpar; kısa yolun nedenini açıklar.",["Oyun parası (25 kr, 50 ₺)"],
["5 = 10 ÷ 2, 25 = 100 ÷ 4, 50 = 100 ÷ 2 ilişkisini tahtaya yazın.","4. görevde 4 tane 25 kuruşun 1 lira ettiğini paralarla gösterin.","Oyunda kısa yolun sesli açıklanmasını isteyin."],
"Önce yalnız 10 ve 100 ile çarpmayla başlayın.","Öğrenci 125 ile kısa yoldan çarpmanın yolunu keşfetsin (× 1000 ÷ 8).",
"Öğrenci sıfırları sayarken hata yapıyor mu? ÷ 2 ve ÷ 4 adımlarını doğru yapıyor mu?")

k="M.4.1.4.4"
E(k,"18","En çok üç basamaklı doğal sayıları 10, 100 ve 1000 ile zihinden çarpar.","10, 100, 1000 ile Çarpma",[
  g(k,1,"347’yi 10 ile çarp. Rakamlar nereye kaydı?",gyuk=30,alt=[kut(K("?3470"))],satir=1,cevap="Her rakam bir basamak sola kaydı."),
  g(k,2,"Çarpımları yaz.",gyuk=22,alt=[kut(K("?580","?5800","?58 000"))]),
  g(k,3,"Kaç birim küp var?",genislik="yarim",gyuk=30,alt=[kut(K("23","×","10","=","?230"))]),
  g(k,5,"27 tane 100 lira kaç lira eder?",genislik="yarim",gyuk=30,alt=[kut(K("?2700 ₺"))]),
  g(k,4,"Tabloyu zihinden doldur.",gyuk=28,cevap="60, 600, 6000 / 450, 4500, 45 000 / 3070, 30 700, 307 000")
],[
  g(k,6,"Yusuf’un işlemi doğru mu? Balona yaz.",ikon="dusun",gyuk=28,alt=[kut(K("?45 000",on="Doğrusu:"))],cevap="Yanlış; 100 ile çarpınca iki sıfır eklenir."),
  g(k,7,"Kutulara gelen sayıları bul.",ikon="dusun",genislik="yarim",gyuk=20,alt=[kut(K("?720","?100"))]),
  g(k,9,"Makineye giren ve çıkan sayıları bul.",genislik="yarim",gyuk=24,alt=[kut(K("?6400","?90"))]),
  g(k,8,"10 rafta kaç kitap var?",genislik="yarim",gyuk=30,alt=[kut(K("?1250"))]),
  g(k,10,"Kolilerde kaç silgi var?",genislik="yarim",gyuk=30,alt=[kut(K("?8000"))]),
  {"tip":"dy","ikon":"isaretle","yonerge":"Doğru ise D, yanlış ise Y’yi daire içine al.","ifadeler":[{"ifade":"605 × 100 = 60 500","cevap":"D"},{"ifade":"90 × 1000 = 9000","cevap":"Y"},{"ifade":"12 × 10 = 1200","cevap":"Y"}],"duzeltme":"90 × 1000 = 90 000; 12 × 10 = 120."}
],["10, 100 ve 1000 ile zihinden çarparım.","Rakamların basamak değiştirdiğini açıklarım.","Eksik çarpanı bulurum."],
"Öğrenci üç basamaklıya kadar sayıları 10, 100 ve 1000 ile zihinden çarpar; rakamların basamak değiştirdiğini açıklar.",["Basamak tablosu"],
["1. görevde basamak tablosunda rakamları kaydırın.","Sonu sıfırlı sayılarda (450, 90) sıfır sayısına dikkat çekin.","9. görevde makineyi tersine çalıştırın."],
"Basamak tablosu kullanarak bir basamaklı sayılarla başlayın.","Öğrenci 10 000 ile çarpmanın kuralını keşfetsin.",
"Öğrenci kuralı “sıfır ekle” diye mi ezberliyor, yoksa basamak değişimini açıklayabiliyor mu?")

k="M.4.1.4.5"
E(k,"19","En çok iki basamaklı bir doğal sayı ile bir basamaklı bir doğal sayının çarpımını tahmin eder ve tahminini işlem sonucu ile karşılaştırır.","Çarpımı Tahmin Edelim",[
  g(k,1,"48 × 6 için önce tahmin et, sonra hesapla.",gyuk=22,alt=[kut(K("?300",on="≈"),K("?288",on="="),yan=True)]),
  g(k,2,"Tahmin ile sonuç arasında kaç fark var?",genislik="yarim",gyuk=24,alt=[kut(K("?12"))]),
  g(k,6,"Çarpım hangi bantta? Boya.",ikon="isaretle",genislik="yarim",gyuk=24,cevap="400-500 bandı (456)"),
  g(k,3,"Ece’nin parası 7 sandviçe yeter mi? Tahminle karar ver.",ikon="dusun",gyuk=32,satir=1,cevap="40 × 7 = 280 < 300, yeter. Gerçek 266 ₺."),
  g(k,4,"Önce tahmin et, sonra işlemi yap.",gyuk=28,cevap="≈ 80 / 92; ≈ 560 / 536; ≈ 450 / 455")
],[
  g(k,5,"Kerem’in tahmini akla yatkın mı? Balona yaz.",ikon="dusun",gyuk=28,satir=1,cevap="Değil; 70 × 9 = 630 olmalı. Gerçek 648."),
  g(k,7,"Kimin tahmini daha yakın?",ikon="dusun",genislik="yarim",gyuk=28,alt=[kut(K("?238",on="Gerçek:"))],cevap="Yusuf’un (fark 7)"),
  g(k,9,"Hangi çarpım 400’e en yakın? Daire içine al.",ikon="isaretle",genislik="yarim",gyuk=28,cevap="52 × 8 = 416"),
  g(k,8,"Servislerdeki koltuk sayısı 280 öğrenciye yeter mi?",ikon="dusun",gyuk=30,satir=1,cevap="50 × 6 = 300’e yakın; 49 × 6 = 294 > 280, yeter."),
  g(k,10,"Grafikte tahmin ve gerçek sonuçlar var. Hangi tahminler en yakın?",ikon="gozle",gyuk=36,satir=1,cevap="29 × 3 (fark 3) ve 41 × 6 (fark 6)")
],["Çarpımı yuvarlayarak tahmin ederim.","Tahminimi işlem sonucuyla karşılaştırırım.","Tahminle karar veririm."],
"Öğrenci iki basamaklı bir sayı ile bir basamaklı bir sayının çarpımını yuvarlayarak tahmin eder, sonuçla karşılaştırır ve tahmini karar vermede kullanır.",["Sayı doğrusu şeridi"],
["1. görevde iki basamaklı çarpanı en yakın onluğa yuvarlamayı gösterin.","3 ve 8. görevlerde tahminin karar vermeye yettiği durumları tartışın.","10. görevde grafiği birlikte okuyun."],
"Önce 10’un katlarıyla çarpma (40 × 7) çalışın.","Öğrenci gerçek sonucu tahminden büyük ve küçük olan ikişer örnek bulsun.",
"Öğrenci tahminde 10’un katlarıyla çarpmayı doğru yapıyor mu?")

k="M.4.1.4.6"
E(k,"20","Doğal sayılarla çarpma işlemini gerektiren problemleri çözer.","Çarpma Problemleri",[
  g(k,1,"Salonda kaç koltuk var?",genislik="yarim",gyuk=34,alt=[kut(K("?432"))]),
  g(k,7,"Tarlada kaç fidan var?",genislik="yarim",gyuk=34,alt=[kut(K("?360"))]),
  g(k,2,"Alışverişin toplam tutarı ne kadar?",gyuk=30,alt=[kut(K("?540","+","?300","=","?840 ₺"))]),
  g(k,3,"Ayşe’nin şeridi kaçı gösterir?",genislik="yarim",gyuk=24,alt=[kut(K("?500"))]),
  g(k,5,"30 günde kaç sayfa okunur?",genislik="yarim",gyuk=30,alt=[kut(K("?450"))])
],[
  g(k,4,"Grafiğe göre kim kaç kitap okudu? Toplam kaç?",ikon="gozle",gyuk=30,alt=[tablo(["Ece","Kerem","Ayşe","Toplam"],[["?100","?150","?75","?325"]],yuk=9)]),
  g(k,6,"Ece’nin hatasını bul. Balona yaz.",ikon="isaretle",genislik="yarim",gyuk=30,alt=[kut(K("?540 ₺",on="Doğrusu:"))],cevap="Çarpma yerine toplama yapmış."),
  g(k,8,"Kaç sağlam yumurta kaldı?",genislik="yarim",gyuk=30,alt=[kut(K("?275"))],cevap="36 × 10 = 360; 360 − 85 = 275"),
  g(k,9,"Kaç sayfa okunmadı?",gyuk=26,alt=[kut(K("?750","−","480","=","?270"))]),
  g(k,10,"Servislere kaç kişi biner? Hepsi bilet alırsa ne kadar para toplanır?",gyuk=28,alt=[kut(K("?368",on="Kişi:"),K("?12 880 ₺",on="Para:"),yan=True)])
],["Çarpma gerektiren problemleri çözerim.","İki adımlı problemleri çözerim.","Grafik ve şekilden veri kullanırım."],
"Öğrenci çarpma gerektiren bir ve iki adımlı problemleri çözer; dizi, şerit model ve grafikten veri kullanır.",["Kareli kâğıt"],
["1 ve 7. görevlerde dizileri satır × sütun olarak okuyun.","3. görevde şerit modelde “4 katı”nı gösterin.","8 ve 9. görevlerde iki adımı ayrı ayrı yazdırın."],
"Problemleri dizi ya da şerit model çizerek canlandırın.","Öğrenci 10. görevden yola çıkarak kendi iki adımlı problemini kursun.",
"Öğrenci “katı” ifadesini çarpma ile ilişkilendiriyor mu?")
print("ok")
