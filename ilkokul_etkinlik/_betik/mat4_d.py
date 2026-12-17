import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/_betik")
from ortak_mat import *
Y=Yazici(4); g=Y.g; E=Y.E
DY=lambda ifs,duz=None: dict({"tip":"dy","ikon":"isaretle","yonerge":"Doğru ise D, yanlış ise Y’yi daire içine al.","ifadeler":[{"ifade":a,"cevap":b} for a,b in ifs]},**({"duzeltme":duz} if duz else {}))

k="M.4.1.5.1"
E(k,"21","Üç basamaklı doğal sayıları en çok iki basamaklı doğal sayılara böler.","İki Basamaklı Sayıya Bölme",[
  g(k,1,"Bölme işlemini yap. Ara adımları yaz.",genislik="yarim",gyuk=36,alt=[kut(K("?32",on="Bölüm:"))]),
  g(k,3,"Bölme işlemini yap. Kalanı kırmızı kutuya yaz.",genislik="yarim",gyuk=36,alt=[kut(K("?10",on="Bölüm:"),K("?10",on="Kalan:"))]),
  g(k,2,"144 bloğu 12 tabağa eşit paylaştır. Her tabağa kaç düşer?",gyuk=30,alt=[kut(K("144","÷","12","=","?12"))]),
  g(k,4,"Bölme tablosunu doldur.",gyuk=24,cevap="25, 20, 12 / 50, 40, 24")
],[
  g(k,5,"288 öğrenci 24 kişilik servislere biniyor. Kaç servis gerekir?",gyuk=30,alt=[kut(K("?12"))]),
  g(k,6,"Ayşe’nin hatasını bul. Balona yaz.",ikon="isaretle",genislik="yarim",gyuk=30,alt=[kut(K("?20",on="Doğrusu:"))],cevap="Bölüme birler basamağındaki 0’ı yazmamış."),
  g(k,7,"Bölmeyi çarpmayla kontrol et.",genislik="yarim",gyuk=30,alt=[kut(K("?391"))]),
  g(k,8,"Eksik rakam kaç?",ikon="dusun",genislik="yarim",gyuk=22,alt=[kut(K("?6"))],cevap="768 ÷ 24 = 32"),
  g(k,9,"Makineye giren ve çıkan sayıları bul.",genislik="yarim",gyuk=22,alt=[kut(K("?15","?270"))]),
  g(k,10,"180 yumurta viyollere konuyor. Kaç viyol dolar?",gyuk=28,alt=[kut(K("?12"))])
],["Üç basamaklı bir sayıyı iki basamaklı bir sayıya bölerim.","Kalanlı bölme yaparım.","Bölmeyi çarpmayla kontrol ederim."],
"Öğrenci üç basamaklı sayıları iki basamaklı sayılara kalanlı ve kalansız böler, bölümde sıfırı unutmaz ve sonucu çarpmayla kontrol eder.",["Basamak blokları"],
["2. görevde paylaştırmayı bloklarla yaptırın.","6. görevde bölümdeki 0’ın önemini tartışın.","Her bölmeden sonra bölen × bölüm + kalan = bölünen kontrolü yaptırın."],
"Önce 10, 20 gibi onluk bölenlerle çalışın.","Öğrenci kalanı 5 olan üç bölme işlemi kursun.",
"Öğrenci kalanın bölenden küçük olması gerektiğini biliyor mu?")

k="M.4.1.5.2"
E(k,"22","En çok dört basamaklı bir sayıyı bir basamaklı bir sayıya böler.","Bir Basamaklı Sayıya Bölme",[
  g(k,1,"Bölme işlemini yap.",genislik="yarim",gyuk=36,alt=[kut(K("?258",on="Bölüm:"))]),
  g(k,3,"Kalanlı bölmeyi yap.",genislik="yarim",gyuk=36,alt=[kut(K("?335",on="Bölüm:"),K("?5",on="Kalan:"))]),
  g(k,2,"Blokları 4 tabağa eşit paylaştır.",gyuk=30,alt=[kut(K("2400","÷","4","=","?600"))]),
  g(k,4,"Bölme tablosunu zihinden doldur.",gyuk=28,cevap="800, 400, 200 / 2400, 1200, 600 / 3600, 1800, 900")
],[
  g(k,5,"Yumurtalar 6’lık kolilere konuyor. Kaç koli dolar?",genislik="yarim",gyuk=32,alt=[kut(K("?210"))]),
  g(k,7,"Para 4 kumbaraya eşit paylaştırılıyor. Her birine ne kadar düşer?",genislik="yarim",gyuk=32,alt=[kut(K("?312 ₺"))]),
  g(k,6,"Yusuf’un hatasını bul. Balona doğrusunu yaz.",ikon="isaretle",gyuk=28,alt=[kut(K("?402",on="Doğrusu:"))],cevap="Onlar basamağındaki 0’ı bölüme yazmamış."),
  g(k,8,"Bölmeyi kontrol et.",genislik="yarim",gyuk=26,alt=[kut(K("?4375"))]),
  g(k,9,"Bölünen kaçtır?",ikon="dusun",genislik="yarim",gyuk=20,alt=[kut(K("?8435"))]),
  g(k,10,"Kitaplar 9 rafa eşit dizildi. Bir rafta kaç kitap var?",gyuk=30,alt=[kut(K("?304"))])
],["Dört basamaklı bir sayıyı bir basamaklı sayıya bölerim.","Bölümde sıfırı doğru yazarım.","Bölmeyi çarpma ve toplamayla kontrol ederim."],
"Öğrenci dört basamaklıya kadar sayıları bir basamaklı sayılara böler, bölümdeki sıfırları doğru yazar ve sonucu kontrol eder.",["Basamak blokları"],
["2. görevde binlikleri yüzlüklere bozarak paylaştırın.","6. görevde bölümün basamak sayısını önceden tahmin ettirin.","8. görevde kalanlı bölmenin kontrolünü gösterin."],
"Bölme adımlarını (böl, çarp, çıkar, indir) bir kart üzerinde gösterin.","Öğrenci 9. görevde kalanı 3 olacak biçimde yeni bir bölünen bulsun.",
"Öğrenci bölümün kaç basamaklı olacağını önceden kestirebiliyor mu?")

k="M.4.1.5.3"
E(k,"23","Son üç basamağı sıfır olan en çok beş basamaklı doğal sayıları 10, 100 ve 1000’e zihinden böler.","10, 100, 1000’e Bölme",[
  g(k,1,"45 000’i 10’a böl. Rakamlar nereye kaydı?",gyuk=30,alt=[kut(K("?4500"))],satir=1,cevap="Her rakam bir basamak sağa kaydı."),
  g(k,2,"Bölümleri yaz.",gyuk=22,alt=[kut(K("?7200","?720","?72"))]),
  g(k,3,"Tabloyu zihinden doldur.",gyuk=28,cevap="800, 80, 8 / 3600, 360, 36 / 9000, 900, 90"),
  g(k,4,"25 000 lira kaç tane 100 liralık eder?",genislik="yarim",gyuk=30,alt=[kut(K("?250"))]),
  g(k,8,"12 000 kitap 100’lük kolilere konuyor. Kaç koli gerekir?",genislik="yarim",gyuk=30,alt=[kut(K("?120"))])
],[
  g(k,5,"Ece’nin işlemi doğru mu? Balona yaz.",ikon="dusun",gyuk=28,alt=[kut(K("?400",on="Doğrusu:"))],cevap="Yanlış; 100’e bölünce iki sıfır atılır."),
  g(k,6,"Kutulara gelen sayıları bul.",ikon="dusun",genislik="yarim",gyuk=20,alt=[kut(K("?63 000","?100"))]),
  g(k,7,"Makineye giren ve çıkan sayıları bul.",genislik="yarim",gyuk=22,alt=[kut(K("?57","?9000"))]),
  g(k,9,"İşlemleri sonuçlarıyla eşleştir.",ikon="eslestir",genislik="yarim",gyuk=26,cevap="÷ 10 = 3000, ÷ 100 = 300, ÷ 1000 = 30"),
  g(k,10,"Çizilen sıfırlar neden atıldı? Sonucu yaz.",ikon="dusun",genislik="yarim",gyuk=22,alt=[kut(K("?680"))]),
  DY([("70 000 ÷ 100 = 700","D"),("15 000 ÷ 1000 = 150","Y"),("90 000 ÷ 10 = 9000","D")],"15 000 ÷ 1000 = 15.")
],["10, 100 ve 1000’e zihinden bölerim.","Rakamların basamak değiştirdiğini açıklarım.","Eksik böleni ya da bölüneni bulurum."],
"Öğrenci son üç basamağı sıfır olan sayıları 10, 100 ve 1000’e zihinden böler ve kuralı basamak değişimiyle açıklar.",["Basamak tablosu"],
["1. görevde basamak tablosunda rakamları sağa kaydırın.","Çarpma ile bölmenin ters işlem olduğunu (× 100 / ÷ 100) hatırlatın.","10. görevde sıfır atmanın neden doğru olduğunu tartışın."],
"Önce 10’a bölmeyle ve dört basamaklı sayılarla başlayın.","Öğrenci 40 000’i 20, 200 ve 2000’e bölmenin yolunu bulsun.",
"Öğrenci sayıdaki sıfırlardan fazlasını atıyor mu?")

k="M.4.1.5.4"
E(k,"24","Bir bölme işleminin sonucunu tahmin eder ve tahminini işlem sonucu ile karşılaştırır.","Bölümü Tahmin Edelim",[
  g(k,1,"476 ÷ 7 için kolay bir bölünen seç, tahmin et, sonra hesapla.",gyuk=22,alt=[kut(K("?70",on="≈"),K("?68",on="="),yan=True)]),
  g(k,2,"Tahmin ile sonuç arasında kaç fark var?",genislik="yarim",gyuk=24,alt=[kut(K("?2"))]),
  g(k,6,"Bölüm hangi bantta? Boya.",ikon="isaretle",genislik="yarim",gyuk=24,cevap="400-500 bandı (408)"),
  g(k,3,"396 lira 4 kişiye eşit paylaşılıyor. Kişi başı yaklaşık kaç lira düşer?",genislik="yarim",gyuk=30,alt=[kut(K("?100",on="≈"),K("?99",on="="))]),
  g(k,8,"342 öğrenci 48 kişilik otobüslere binecek. Kaç otobüs gerekir?",ikon="dusun",genislik="yarim",gyuk=30,satir=1,cevap="≈ 7; 342 ÷ 48 = 7 kalan 6, 8 otobüs gerekir."),
  g(k,4,"Önce tahmin et, sonra işlemi yap.",gyuk=26,cevap="≈ 50 / 49; ≈ 70 / 71; ≈ 400 / 405")
],[
  g(k,5,"Kerem’in tahmini akla yatkın mı? Balona yaz.",ikon="dusun",gyuk=28,satir=1,cevap="Değil; 3000 ÷ 6 = 500’e yakın. Gerçek 525."),
  g(k,7,"Kimin tahmini daha yakın?",ikon="dusun",genislik="yarim",gyuk=26,alt=[kut(K("?79",on="Gerçek:"))],cevap="Ayşe’nin"),
  g(k,9,"Hangi bölüm 50’ye en yakın? Daire içine al.",ikon="isaretle",genislik="yarim",gyuk=26,cevap="248 ÷ 5"),
  g(k,10,"Grafikte tahmin ve gerçek bölümler var. Hangi tahminler en yakın?",ikon="gozle",gyuk=36,satir=1,cevap="279 ÷ 9 ve 413 ÷ 7 (fark 1)"),
  {"tip":"yazi","ikon":"dusun","yonerge":"Tahmin edilen bölümü yaklaşık 30 olan bir bölme işlemi yaz. Tahminini nasıl yaptığını açıkla.","satir":2,"cevap":"Örnek: 186 ÷ 6 ≈ 180 ÷ 6 = 30; gerçek 31."}
],["Bölme işleminin sonucunu tahmin ederim.","Tahminimi sonuçla karşılaştırırım.","Kalanlı bölmede sonucu duruma göre yorumlarım."],
"Öğrenci bölünenin yerine bölünebilen yakın bir sayı seçerek bölümü tahmin eder, sonuçla karşılaştırır ve kalanı bağlama göre yorumlar.",["Sayı doğrusu şeridi"],
["1. görevde 476’ya yakın ve 7’ye bölünen sayıyı (490) çarpım tablosundan bulun.","8. görevde kalan öğrenciler için fazladan otobüs gerektiğini tartışın.","10. görevde grafiği birlikte okuyun."],
"Çarpım tablosundan bölünebilen sayıları önceden listeleyin.","Öğrenci tahmini ve gerçek bölümü aynı çıkan iki işlem bulsun.",
"Öğrenci tahminde uygun “uyumlu sayıyı” seçebiliyor mu?")

k="M.4.1.5.5"
E(k,"25","Çarpma ve bölme arasındaki ilişkiyi fark eder.","Çarpma ve Bölme Kardeştir",[
  g(k,1,"Nokta dizisine bak. Kutuları doldur.",gyuk=30,alt=[kut(K("?24","?24","?6",on="Sırasıyla:"))]),
  g(k,2,"Üçgendeki sayılarla iki çarpma, iki bölme yaz.",genislik="yarim",gyuk=32,cevap="7 × 8 = 56, 8 × 7 = 56, 56 ÷ 7 = 8, 56 ÷ 8 = 7"),
  g(k,3,"Gruplara bak. Bir çarpma ve bir bölme yaz.",genislik="yarim",gyuk=32,satir=1,cevap="5 × 3 = 15; 15 ÷ 5 = 3"),
  g(k,4,"Makinelerden geçen sayıyı izle.",gyuk=22,alt=[kut(K("?333","?37"))],satir=1,cevap="× 9 ve ÷ 9 birbirini götürür.")
],[
  g(k,5,"Kutulara gelen sayıları bul.",ikon="dusun",genislik="yarim",gyuk=20,alt=[kut(K("?12","?7"))]),
  g(k,7,"0’dan 42’ye 7’şer sıçrayarak kaç sıçramada gidilir?",genislik="yarim",gyuk=20,alt=[kut(K("42","÷","7","=","?6"))]),
  g(k,6,"Yusuf’un kontrolünde hata var. Balona doğrusunu yaz.",ikon="isaretle",gyuk=28,satir=1,cevap="72 ÷ 8 = 9 ise 9 × 8 = 72 olmalı."),
  g(k,8,"Kurabiyeler 4 çocuğa eşit paylaşılırsa her biri kaç alır?",genislik="yarim",gyuk=30,alt=[kut(K("?6"))],cevap="3 × 8 = 24; 24 ÷ 4 = 6"),
  g(k,9,"Tabloyu doldur.",genislik="yarim",gyuk=30,cevap="24 / 6, 63 / 9, 60 / 12"),
  g(k,10,"Kardeş işlemleri eşleştir.",ikon="eslestir",gyuk=26,cevap="6 × 9 = 54 ↔ 54 ÷ 9 = 6; 8 × 7 = 56 ↔ 56 ÷ 8 = 7; 4 × 12 = 48 ↔ 48 ÷ 4 = 12")
],["Bir çarpma işleminden bölme işlemi yazarım.","Bölmeyi çarpmayla kontrol ederim.","Eksik çarpanı bölmeyle bulurum."],
"Öğrenci çarpma ve bölmenin ters işlemler olduğunu fark eder; işlem ailelerini yazar, eksik çarpanı bölmeyle bulur.",["Sayma pulları"],
["1. görevde nokta dizisini satır ve sütun olarak iki yönden okuyun.","2. görevde işlem ailesi üçgenini tahtada büyütün.","4. görevde makineleri ters yönde çalıştırın."],
"Pullarla eşit gruplar kurup çarpma ve bölme cümlesini birlikte söyletin.","Öğrenci 1’den büyük üç farklı çarpan çifti olan bir sayı bulsun.",
"Öğrenci bölme sonucunu kontrol ederken doğru çarpanları kullanıyor mu?")

k="M.4.1.5.6"
E(k,"26","Doğal sayılarla en az bir bölme işlemi gerektiren problemleri çözer.","Bölme Problemleri",[
  g(k,1,"96 bilye 4 çocuğa eşit paylaşılıyor. Her biri kaç bilye alır?",genislik="yarim",gyuk=30,alt=[kut(K("?24"))]),
  g(k,2,"156 öğrenci 12’şer kişilik takımlara ayrılıyor. Kaç takım olur?",genislik="yarim",gyuk=30,alt=[kut(K("?13"))]),
  g(k,3,"125 kalem 12’lik kutulara konuyor. Kaç kutu dolar, kaç kalem artar?",gyuk=30,alt=[kut(K("?10",on="Kutu:"),K("?5",on="Artan:"),yan=True)]),
  g(k,4,"840’ı 6 eş parçaya ayır.",genislik="yarim",gyuk=22,alt=[kut(K("?140"))]),
  g(k,7,"Bir şişe su kaç lira?",genislik="yarim",gyuk=26,alt=[kut(K("?24 ₺"))])
],[
  g(k,5,"Kurabiyeler 8 tabağa eşit konuyor. Bir tabakta kaç kurabiye olur?",gyuk=28,alt=[kut(K("?72","÷","8","=","?9"))]),
  g(k,6,"50 kişi 8 kişilik masalara oturacak. Ayşe’nin cevabı uygun mu? Balona yaz.",ikon="dusun",gyuk=28,satir=1,cevap="Değil; 2 kişi ayakta kalır. 7 masa gerekir."),
  g(k,8,"Grafikte bir simge kaç kitabı gösterir? Kerem ve Ayşe kaç kitap okudu?",ikon="gozle",gyuk=30,alt=[kut(K("?8",on="Simge:"),K("?32",on="Kerem:"),K("?40",on="Ayşe:"),yan=True)]),
  g(k,9,"Kitap kaç günde biter?",genislik="yarim",gyuk=26,alt=[kut(K("?12 gün"))]),
  g(k,10,"Bir bölüm kaç km?",genislik="yarim",gyuk=26,alt=[kut(K("?90 km"))])
],["Bölme gerektiren problemleri çözerim.","Kalanı duruma göre yorumlarım.","İki adımlı problemleri çözerim."],
"Öğrenci bölme gerektiren problemleri çözer, kalanın bağlamdaki anlamını yorumlar ve iki adımlı problemlerde çarpma ile bölmeyi birlikte kullanır.",["Sayma pulları, şerit model kartları"],
["3. görevde artan kalemlerin anlamını tartışın.","6. görevde kalanın bir masa daha gerektirdiğini canlandırın.","8. görevde grafiğin anahtarını birlikte bulun."],
"Problemleri pullarla paylaştırarak canlandırın.","Öğrenci kalanın bir sonraki adımda önemli olduğu bir problem kursun.",
"Öğrenci kalanlı bölmede cevabı bağlama göre (yukarı ya da aşağı) yorumluyor mu?")

k="M.4.1.5.7"
E(k,"27","Aralarında eşitlik durumu olan iki matematiksel ifadeden birinde verilmeyen değeri belirler ve eşitliğin sağlandığını açıklar.","Eşitliği Koruyalım",[
  g(k,1,"Terazi dengede. Boş kutuya ne gelmeli?",genislik="yarim",gyuk=30,alt=[kut(K("?6"))]),
  g(k,4,"Kefeler dengede. Kesik kulede kaç küp olmalı?",genislik="yarim",gyuk=30,alt=[kut(K("?7"))]),
  g(k,2,"Kutuya gelen sayıyı bul. Eşitliği açıkla.",ikon="dusun",genislik="yarim",gyuk=20,alt=[kut(K("?10"))],satir=1,cevap="24 + 16 = 40; 10 + 30 = 40"),
  g(k,3,"Kutuya gelen sayıyı bul.",genislik="yarim",gyuk=20,alt=[kut(K("?3"))],satir=1,cevap="45 ÷ 5 = 9; 3 × 3 = 9"),
  g(k,7,"Kaç elma eklenmeli?",genislik="yarim",gyuk=30,alt=[kut(K("?5"))]),
  g(k,10,"Kutuda kaç gram olmalı?",genislik="yarim",gyuk=30,alt=[kut(K("?350 g"))])
],[
  g(k,5,"Kerem’in hatasını bul. Balona yaz.",ikon="isaretle",gyuk=28,alt=[kut(K("?20",on="Doğrusu:"))],cevap="= işaretini “sonuç” sanmış; iki taraf eşit olmalı: 25 = 20 + 5."),
  g(k,6,"Eşit ifadeleri eşleştir.",ikon="eslestir",genislik="yarim",gyuk=28,cevap="6 × 8 ↔ 50 − 2; 36 ÷ 4 ↔ 3 × 3; 7 + 9 ↔ 4 × 4"),
  g(k,8,"Kutuya gelen sayıyı bul.",genislik="yarim",gyuk=20,alt=[kut(K("?20"))]),
  g(k,9,"Eşitlikleri tamamla.",gyuk=26,cevap="6; 10; 10"),
  DY([("5 × 6 = 15 + 15","D"),("40 ÷ 4 = 2 × 6","Y"),("9 + 9 = 3 × 6","D")],"40 ÷ 4 = 10; 2 × 6 = 12.")
],["Eşitlikte verilmeyen değeri bulurum.","= işaretinin iki tarafın eşit olduğunu gösterdiğini bilirim.","Eşitliğin sağlandığını açıklarım."],
"Öğrenci eşit iki ifadeden birinde verilmeyen değeri bulur, = işaretini denge olarak yorumlar ve eşitliği açıklar.",["Eşit kollu terazi, birim küpler"],
["1-4. görevlerde teraziyi sınıfta kurun.","5. görevde = işaretinin “sonuç çıkar” anlamında kullanılması hatasını tartışın.","Her eşitlikte iki tarafın değerini ayrı ayrı yazdırın."],
"Terazi ve küplerle somut olarak dengeleyin.","Öğrenci iki tarafında da işlem olan beş eşitlik kurup arkadaşına çözdürsün.",
"Öğrenci kutuya işlemin sonucunu mu yazıyor, yoksa iki tarafı mı dengeliyor?")

k="M.4.1.5.8"
E(k,"28","Aralarında eşitlik durumu olmayan iki matematiksel ifadenin eşit olması için yapılması gereken işlemleri açıklar.","Dengeyi Kuralım",[
  g(k,1,"Terazi dengede değil. Sağ kefeye ne eklenmeli?",genislik="yarim",gyuk=30,alt=[kut(K("?4"))]),
  g(k,4,"Hangi kefeye ne eklenirse terazi dengelenir?",ikon="dusun",genislik="yarim",gyuk=30,satir=1,cevap="Sağ kefeye 100 g"),
  g(k,2,"Kuleleri eşitlemek için ne yapılmalı? İki yol yaz.",ikon="dusun",gyuk=28,satir=2,cevap="Kırmızıya 3 küp eklenir ya da maviden 3 küp çıkarılır."),
  g(k,3,"Daireye <, > ya da = koy. Kutuyu doldur.",genislik="yarim",gyuk=22,alt=[kut(K("?>","?2"))]),
  g(k,9,"Sepetlerdeki elmaları eşitlemek için ne yapılmalı?",ikon="dusun",genislik="yarim",gyuk=26,alt=[kut(K("?2"))],satir=1,cevap="Sol sepetten sağa 2 elma konur.")
],[
  g(k,5,"Ece’nin eşitliği doğru mu? Balona düzeltmesini yaz.",ikon="isaretle",gyuk=28,satir=1,cevap="Değil; 20 ≠ 18. 12 + 8 = 15 + 5 olmalı."),
  g(k,6,"Kerem Yusuf’a kaç bilye verirse bilyeleri eşit olur?",ikon="dusun",genislik="yarim",gyuk=26,alt=[kut(K("?3"))]),
  g(k,10,"İki ifade arasında kaç fark var?",genislik="yarim",gyuk=26,alt=[kut(K("?6"))]),
  g(k,7,"Her satırı eşitlik olacak biçimde düzelt.",gyuk=28,cevap="Sağa 3 ekle (9 = 6 + 3); sağdan 5 çıkar ya da sola 5 ekle; sağdan 2 çıkar ya da sola 2 ekle"),
  g(k,8,"İki yolla dengele.",ikon="dusun",gyuk=24,alt=[kut(K("?2",on="Sola ekle:"),K("?2",on="Sağdan çıkar:"),yan=True)])
],["İki ifadenin eşit olup olmadığına karar veririm.","Eşit olmayan ifadeleri eşitlemek için ne yapacağımı açıklarım.","Farklı eşitleme yolları bulurum."],
"Öğrenci eşit olmayan iki ifadenin farkını bulur ve eşitlik için yapılması gereken ekleme ya da çıkarmayı açıklar.",["Eşit kollu terazi, birim küpler"],
["2. görevde iki yolu küplerle uygulatın.","6. görevde verilen bilyenin iki tarafı da değiştirdiğini gösterin.","8. görevde iki yolun da eşitlik sağladığını kontrol ettirin."],
"Terazi ve küplerle somut dengeleme yaptırın.","Öğrenci çarpma ve bölme içeren eşit olmayan ifadeler kurup düzeltsin.",
"Öğrenci farkı bulup doğru tarafa ekliyor mu?")

k="M.4.1.6.1"
E(k,"29","Basit, bileşik ve tam sayılı kesri tanır ve modellerle gösterir.","Kesir Çeşitleri",[
  g(k,1,"Modellerin gösterdiği kesirleri yaz.",gyuk=32,cevap="3/4; 5/4 = 1 1/4; 2 1/3 = 7/3"),
  g(k,2,"Boyalı kısmı bileşik ve tam sayılı kesir olarak yaz.",genislik="yarim",gyuk=26,alt=[kut(K("?7/5","?1 2/5"))]),
  g(k,3,"Mavi nokta hangi kesri gösteriyor?",genislik="yarim",gyuk=26,alt=[kut(K("?7/4","?1 3/4"))]),
  g(k,4,"Masada ne kadar pizza var?",genislik="yarim",gyuk=30,alt=[kut(K("?2 3/8"))]),
  g(k,7,"Yeşil kısmı iki biçimde yaz.",genislik="yarim",gyuk=30,alt=[kut(K("?14/6","?2 2/6"))])
],[
  g(k,5,"Kesir kartlarını sepetlere ayır.",ikon="eslestir",gyuk=30,alt=[{"tip":"siniflandir","gruplar":[{"ad":"Basit","cevap":"3/7, 2/9"},{"ad":"Bileşik","cevap":"9/4, 5/5, 8/3"},{"ad":"Tam sayılı","cevap":"1 2/5"}],"yuk":14}]),
  g(k,6,"Kerem’in yazdığı kesir doğru mu? Balona yaz.",ikon="dusun",gyuk=28,satir=1,cevap="Yanlış; bütün 4 parça, 5 parça boyalı: 5/4."),
  g(k,8,"Kutuları doldur.",genislik="yarim",gyuk=22,cevap="17/5; 2 3/4"),
  g(k,9,"Kahverengi kısmı iki biçimde yaz.",genislik="yarim",gyuk=26,alt=[kut(K("?11/8","?1 3/8"))]),
  g(k,10,"Boyalı kısım hangi kesirdir?",gyuk=24,alt=[kut(K("?7/6","?1 1/6"))])
],["Basit, bileşik ve tam sayılı kesri ayırt ederim.","Kesirleri modelle gösteririm.","Bileşik kesri tam sayılı kesre çeviririm."],
"Öğrenci basit, bileşik ve tam sayılı kesirleri ayırt eder, modellerle gösterir ve bileşik kesirle tam sayılı kesir arasında dönüşüm yapar.",["Kesir daireleri, kesir şeritleri"],
["1. görevde bir bütünün kaç parçaya bölündüğünü önce sorun.","6. görevde paydayı bütünün parça sayısı olarak vurgulayın.","5. görevde paydanın paydan büyük, eşit ya da küçük olmasına göre sınıflayın."],
"Kesir şeritleriyle somut olarak çalışın.","Öğrenci 3 bütün ve 5 eş parça ile mümkün tüm tam sayılı kesirleri yazsın.",
"Öğrenci bileşik kesirde paydayı toplam parça sayısı mı sanıyor?")

k="M.4.1.6.2"
E(k,"30","Birim kesirleri karşılaştırır ve sıralar.","Birim Kesirleri Sıralayalım",[
  g(k,1,"Şeritlerdeki boyalı parçaları büyükten küçüğe sırala.",gyuk=38,satir=1,cevap="1/2 > 1/3 > 1/4 > 1/6 > 1/8"),
  g(k,2,"Çembere <, > ya da = koy.",genislik="yarim",gyuk=26,alt=[kut(K("?>"))]),
  g(k,3,"Ece ve Kerem birer dilim aldı. Kimin dilimi daha büyük?",ikon="dusun",genislik="yarim",gyuk=26,satir=1,cevap="Ece’nin; 1/4 > 1/6."),
  g(k,4,"Kartları büyükten küçüğe sırala.",gyuk=22,alt=[kut(K("?1/2",">","?1/4",">","?1/7",">","?1/9"))])
],[
  g(k,5,"Ayşe’nin karşılaştırması doğru mu? Balona yaz.",ikon="dusun",gyuk=28,satir=1,cevap="Yanlış; parça sayısı arttıkça parça küçülür. 1/8 < 1/3."),
  g(k,6,"Sayı doğrularındaki ilk parçaları karşılaştır.",genislik="yarim",gyuk=28,satir=1,cevap="1/2 > 1/4 > 1/8"),
  g(k,7,"Karelerdeki boyalı parçaları sırala.",genislik="yarim",gyuk=26,satir=1,cevap="1/4 > 1/9 > 1/16"),
  g(k,8,"Kurdelenin bir parçasını kim daha uzun aldı?",ikon="dusun",genislik="yarim",gyuk=26,satir=1,cevap="Ece; 1/3 > 1/5"),
  g(k,10,"Bardakları en doludan en boşa sırala.",genislik="yarim",gyuk=26,satir=1,cevap="1/2 > 1/3 > 1/4"),
  g(k,9,"Kutulara uygun sayılar yaz.",ikon="dusun",gyuk=20,cevap="Örnek: 1/6 < 1/5 < 1/4")
],["Birim kesirleri modelle karşılaştırırım.","Birim kesirleri sıralarım.","Paydası büyük olan birim kesrin küçük olduğunu açıklarım."],
"Öğrenci birim kesirleri şerit, daire ve sayı doğrusu modelleriyle karşılaştırır, sıralar ve payda ile parça büyüklüğü ilişkisini açıklar.",["Kesir şeritleri"],
["1. görevde şeritleri sınıfta kâğıt katlayarak yapın.","5. görevde “8 büyüktür, öyleyse 1/8 de büyüktür” yanılgısını tartışın.","Her karşılaştırmada bütünlerin eş olmasının gerektiğini vurgulayın."],
"Eş kâğıt şeritleri 2, 4 ve 8 parçaya katlayarak karşılaştırın.","Öğrenci 1/10 ile 1/100’ü karşılaştırıp açıklasın.",
"Öğrenci paydası büyük olan kesri büyük mü sanıyor?")

k="M.4.1.6.3"
E(k,"31","Bir çokluğun belirtilen bir basit kesir kadarını belirler.","Çokluğun Kesri",[
  g(k,1,"12 elmanın 1/3’ü kaç elmadır?",genislik="yarim",gyuk=28,alt=[kut(K("?4"))]),
  g(k,2,"20 bilyenin 3/4’ü kaç bilyedir?",genislik="yarim",gyuk=28,alt=[kut(K("?15"))]),
  g(k,3,"Şeritte boyalı kısım kaçtır?",genislik="yarim",gyuk=22,alt=[kut(K("?18"))]),
  g(k,4,"30 öğrencinin 2/5’i kızdır. Sınıfta kaç kız var?",genislik="yarim",gyuk=28,alt=[kut(K("?12"))]),
  g(k,5,"Paranın 1/4’ü harcandı. Ne kadar harcandı, ne kadar kaldı?",gyuk=26,alt=[kut(K("?15 ₺",on="Harcanan:"),K("?45 ₺",on="Kalan:"),yan=True)])
],[
  g(k,6,"Yusuf’un hatasını bul. Balona yaz.",ikon="isaretle",gyuk=28,alt=[kut(K("?12",on="Doğrusu:"))],cevap="Bir grubu (1/3) bulmuş; 2/3 için iki grup alınmalı."),
  g(k,7,"Yumurtaların 1/4’ü kırık. Kaç kırık, kaç sağlam yumurta var?",genislik="yarim",gyuk=26,alt=[kut(K("?3",on="Kırık:"),K("?9",on="Sağlam:"))]),
  g(k,10,"24 noktanın 5/6’sı kaçtır?",genislik="yarim",gyuk=26,alt=[kut(K("?20"))]),
  g(k,8,"Tabloyu doldur.",gyuk=26,cevap="6, 18 / 9, 27 / 10, 30"),
  g(k,9,"Kitabın 2/3’ü okundu. Kaç sayfa okundu, kaç sayfa kaldı?",gyuk=28,alt=[kut(K("?80",on="Okunan:"),K("?40",on="Kalan:"),yan=True)])
],["Bir çokluğun birim kesir kadarını bulurum.","Bir çokluğun basit kesir kadarını bulurum.","Kesir problemlerinde kalan kısmı da bulurum."],
"Öğrenci bir çokluğu paydası kadar eş gruba ayırarak birim kesir ve basit kesir kadarını bulur; kalan kısmı hesaplar.",["Sayma pulları"],
["1-2. görevlerde pulları eş gruplara ayırtın.","6. görevde “önce böl, sonra pay kadar al” adımlarını yazdırın.","5 ve 9. görevlerde kalan kısmı iki yolla (çıkarma ve kesir) bulun."],
"Pullarla gruplama yaparak birim kesirlerle başlayın.","Öğrenci 3/4’ü 18 olan çokluğu bulsun.",
"Öğrenci paydaya bölüp pay ile çarpma adımlarını sırasıyla yapıyor mu?")
print("ok")
