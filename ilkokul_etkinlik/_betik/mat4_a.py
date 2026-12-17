import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/_betik")
from ortak_mat import *
Y=Yazici(4); g=Y.g; E=Y.E

k="M.4.1.1.1"
E(k,"01","4, 5 ve 6 basamaklı doğal sayıları okur ve yazar.","Büyük Sayılarla Tanışalım",[
  g(k,2,"Tabeladaki sayıyı okunuşuyla yaz.",gyuk=34,satir=1,cevap="Elli iki bin üç yüz kırk"),
  g(k,3,"Sayaçtaki sayıyı bölüklerine ayırarak yaz ve oku.",genislik="yarim",gyuk=26,alt=[kut(K("?128 450"))],satir=1,cevap="128 450: yüz yirmi sekiz bin dört yüz elli"),
  g(k,6,"Abaküsteki sayıyı yaz.",genislik="yarim",gyuk=34,alt=[kut(K("?204 107"))]),
  g(k,4,"Kırk bin yetmiş sayısı hangi kartta yazılı? Daire içine al.",ikon="isaretle",gyuk=26,cevap="40 070"),
  tablo(["Okunuşu","Rakamla yazılışı"],[["Üç bin altı yüz beş","?3605"],["Yetmiş iki bin kırk","?72 040"],["Beş yüz bin dokuz yüz","?500 900"],["?Seksen altı bin iki yüz beş","86 205"]],yuk=9,ikon="yaz",yonerge="Tabloyu doldur.")
],[
  g(k,8,"Kartların hepsini birer kez kullanarak yaz.",gyuk=22,alt=[kut(K("?987 530",on="En büyük:"),K("?305 789",on="En küçük:"),yan=True)]),
  g(k,7,"Traktörün fiyatını okunuşuyla yaz.",genislik="yarim",gyuk=34,satir=2,cevap="Sekiz yüz kırk beş bin lira"),
  g(k,9,"Dağın yüksekliğini okunuşuyla yaz.",genislik="yarim",gyuk=34,satir=2,cevap="Beş bin yüz otuz yedi metre"),
  {"tip":"yazi","ikon":"oku","rozet":"Araştır","yonerge":"Gazete ya da internette 4, 5 ve 6 basamaklı birer sayı bul. Rakamla ve okunuşuyla yaz.","satir":3,"cevap":"Öğrenciye göre değişir."}
],["Büyük sayıları doğru okurum.","Okunuşu verilen sayıyı rakamla yazarım.","Sayıyı bölüklerine ayırarak yazarım."],
"Öğrenci 4, 5 ve 6 basamaklı doğal sayıları bölüklerine ayırarak okur ve yazar; içinde 0 bulunan sayıları doğru yazar.",["Basamak tablosu, abaküs"],
["Sayıları sağdan üçerli bölüklere ayırarak okumayı gösterin.","4. görevde 40 070’i basamak tablosunda gösterin.","Araştırma görevini eve verin ve sonuçları sınıfta okutun."],
"Önce 4 basamaklı sayılarla çalışın; basamak tablosunu kullanın.","Öğrenci 6 rakam kartıyla en büyük çift ve en küçük tek sayıyı yazsın.",
"Öğrenci sıfır içeren sayıları yazarken basamak atlıyor mu? Bölük boşluğunu kullanıyor mu?")

k="M.4.1.1.2"
E(k,"02","10 000’e kadar (10 000 dâhil) yüzer ve biner sayar.","Yüzer ve Biner Sayalım",[
  g(k,1,"3000’den biner say. Boş kutulara yaz.",gyuk=24,cevap="7000, 8000"),
  g(k,2,"Yüzer ileri say.",genislik="yarim",gyuk=22,alt=[kut(K("?4900","?5100"))]),
  g(k,3,"Biner geri say.",genislik="yarim",gyuk=22,alt=[kut(K("?6000","?4000"))]),
  g(k,7,"Her ay 1000 lira biriktiriliyor. Tabloyu tamamla.",gyuk=40,cevap="3000, 4000"),
  g(k,5,"Merdivenden inerken sayılar yüzer azalıyor. Boşluğu doldur.",gyuk=30,alt=[kut(K("?2900"))])
],[
  g(k,8,"Yüzer sayarken atlanan sayıyı bul.",ikon="isaretle",gyuk=20,alt=[kut(K("?7000"))]),
  g(k,9,"Üst satır yüzer, alt satır biner artıyor. Boşlukları doldur.",gyuk=26,cevap="9000, 8000"),
  g(k,6,"Tabelalardaki sayılar biner artıyor. Son tabelaya ne yazılmalı?",gyuk=28,alt=[kut(K("?5500"))]),
  oyun("10 000 Yolu",["Gruplar 0’dan başlasın; zar 1-3 gelirse yüzer, 4-6 gelirse biner ileri gitsin.","Her hamlede ulaştığı sayıyı defterine yazsın.","10 000’e ilk ulaşan grup kazanır."],grup=True)
],["10 000’e kadar yüzer sayarım.","10 000’e kadar biner sayarım.","Dizide eksik sayıyı bulurum."],
"Öğrenci 10 000’e kadar yüzer ve biner ileri-geri sayar, ritmik sayma dizilerinde eksik terimi bulur.",["Zar, sayı doğrusu şeridi"],
["Binlik geçişlerde (4900 → 5000) yavaşlayın.","4. görevde biriktirme tablosunu sınıfça okuyun.","Oyunda her hamleyi sesli söyletin."],
"Sayı doğrusunda parmakla atlayarak sayın.","Öğrenci 10 000’den 250’şer geri sayarak 9000’e ulaşsın.",
"Öğrenci binlik geçişlerinde (4900’den sonra) doğru sayıyı söylüyor mu?")

k="M.4.1.1.3"
E(k,"03","4, 5 ve 6 basamaklı doğal sayıların bölüklerini ve basamaklarını, basamaklarındaki rakamların basamak değerlerini belirler ve çözümler.","Bölükler ve Basamaklar",[
  g(k,1,"Rakamları bölük ve basamak tablosuna yerleştir. Sayıyı yaz.",gyuk=34,alt=[kut(K("?730 529"))]),
  g(k,2,"Boş kutulara gelen sayıları yaz.",gyuk=20,alt=[kut(K("?5000","?6"))]),
  g(k,3,"Daire içindeki rakamın basamak değeri kaçtır?",genislik="yarim",gyuk=22,alt=[kut(K("?80 000"))]),
  g(k,5,"Abaküsteki sayıyı yaz ve çözümle.",genislik="yarim",gyuk=30,alt=[kut(K("?60 381"))],cevap="60 381 = 60 000 + 300 + 80 + 1"),
  g(k,7,"Üç 7 rakamının basamak değerlerini yaz.",gyuk=26,alt=[kut(K("?700 000","?7000","?7"))])
],[
  g(k,8,"Kerem’in çözümlemesinde hata var. Bul ve doğrusunu yaz.",ikon="isaretle",gyuk=30,satir=1,cevap="305 040 = 300 000 + 5000 + 40 (400 değil 40)."),
  g(k,10,"Pullar hangi sayıyı gösteriyor?",genislik="yarim",gyuk=30,alt=[kut(K("?234 000"))]),
  g(k,9,"Sayının binler ve birler bölüğünü yaz.",genislik="yarim",gyuk=22,alt=[kut(K("?245",on="Binler:")),kut(K("?806",on="Birler:"))]),
  tablo(["Sayı","Çözümleme"],[["48 302","?40 000 + 8000 + 300 + 2"],["?506 090","500 000 + 6000 + 90"],["7009","?7000 + 9"]],yuk=9,ikon="yaz",yonerge="Tabloyu doldur.")
],["Sayının bölüklerini ve basamaklarını söylerim.","Rakamın basamak değerini bulurum.","Sayıyı çözümlerim."],
"Öğrenci 6 basamaklıya kadar sayıların bölük ve basamaklarını belirler, rakamların basamak değerini bulur ve sayıları çözümler.",["Bölük-basamak tablosu"],
["1. görevde bölük adlarını tabloda gösterin.","5. görevde aynı rakamın farklı değerlerini tartışın.","6. görevde sıfır içeren basamakları vurgulayın."],
"Basamak tablosunu renkli kullanarak 4 basamaklı sayılarla başlayın.","Öğrenci kendi telefon numarasının ilk 6 hanesini sayı olarak çözümlesin.",
"Öğrenci basamak değeri ile sayı değerini ayırt ediyor mu? 0 olan basamakları çözümlemede yazıyor mu?")

k="M.4.1.1.4"
E(k,"04","Doğal sayıları en yakın onluğa veya yüzlüğe yuvarlar.","Yuvarla Bakalım",[
  g(k,1,"2346 hangi onluğa daha yakın?",gyuk=22,alt=[kut(K("?2350"))]),
  g(k,2,"Noktaları en yakın yüzlüğe yuvarla.",gyuk=24,alt=[kut(K("1240 →","?1200"),K("1250 →","?1300"),K("1290 →","?1300"),yan=True)]),
  g(k,3,"Top tepeden hangi yana yuvarlanır? 47 hangi onluğa yuvarlanır?",ikon="dusun",genislik="yarim",gyuk=30,alt=[kut(K("?50"))]),
  g(k,4,"Seyirci sayısını en yakın yüzlüğe yuvarla.",genislik="yarim",gyuk=30,alt=[kut(K("?3800"))]),
  g(k,5,"Bisikletin fiyatını en yakın onluğa ve yüzlüğe yuvarla.",gyuk=30,alt=[kut(K("?1290",on="Onluk:"),K("?1300",on="Yüzlük:"),yan=True)])
],[
  g(k,6,"Hangi sayılar en yakın onluğa yuvarlanınca 1350 olur? Daire içine al.",ikon="isaretle",gyuk=20,cevap="1349, 1351, 1345 (1355 → 1360, 1344 → 1340)"),
  g(k,7,"Ayşe’nin yuvarlaması doğru mu? Açıkla.",ikon="dusun",gyuk=30,satir=1,cevap="Doğru; 2649’un onlar basamağı 4 (5’ten küçük), 2600’e yuvarlanır."),
  g(k,9,"Otobüs yolculuklarındaki mesafeleri yuvarla.",gyuk=30,alt=[tablo(["Mesafe","En yakın onluk","En yakın yüzlük"],[["487","?490","?500"],["1235","?1240","?1200"],["892","?890","?900"]],yuk=9)]),
  g(k,10,"En yakın yüzlüğe yuvarlanınca 4500 olan en küçük ve en büyük sayı hangisidir?",ikon="dusun",gyuk=24,alt=[kut(K("?4450",on="En küçük:"),K("?4549",on="En büyük:"),yan=True)])
],["Sayıları en yakın onluğa yuvarlarım.","Sayıları en yakın yüzlüğe yuvarlarım.","Yuvarlamada hangi basamağa bakacağımı bilirim."],
"Öğrenci doğal sayıları en yakın onluğa ve yüzlüğe yuvarlar; 5 kuralını sayı doğrusu ile açıklar.",["Sayı doğrusu şeridi"],
["3. görevde tepe modeliyle 5’in yukarı yuvarlandığını gösterin.","6. görevde her kartı sayı doğrusunda yerleştirin.","9. görevde aralığın uçlarını sayı doğrusunda boyatın."],
"Yalnız onluğa yuvarlama ile ve sayı doğrusuyla başlayın.","Öğrenci en yakın bine yuvarlamayı keşfetsin.",
"Öğrenci yuvarlamada doğru basamağa bakıyor mu? 5 ile biten sayıları yukarı yuvarlıyor mu?")

k="M.4.1.1.5"
E(k,"05","En çok altı basamaklı doğal sayıları büyük/küçük sembolü kullanarak sıralar.","Büyük mü, Küçük mü?",[
  g(k,1,"Kartları küçükten büyüğe sırala.",gyuk=22,alt=[kut(K("?102 540","<","?120 405","<","?120 450","<","?125 040"))]),
  g(k,2,"Dağları yüksekten alçağa sırala.",gyuk=30,alt=[kut(K("?5137",">","?4058",">","?3916"))]),
  g(k,4,"Hangi sayı daha büyük? Hangi basamakta karar verdin?",ikon="dusun",genislik="yarim",gyuk=22,satir=2,cevap="472 815 > 472 185; yüzler basamağı (8 > 1)."),
  g(k,5,"Dairelere <, > ya da = yaz.",genislik="yarim",gyuk=26,cevap="<, <, =")
],[
  g(k,8,"Puanlara göre kim birinci, ikinci, üçüncü?",gyuk=34,cevap="Ece 98 750 (1.), Kerem 98 570 (2.), Ayşe 89 750 (3.)"),
  g(k,9,"Sıralamadaki hatalı işareti bul.",ikon="isaretle",gyuk=20,satir=1,cevap="86 750 > 87 065 yanlış; 86 750 < 87 065."),
  g(k,6,"Kartlarla en büyük ve en küçük 6 basamaklı sayıyı yaz.",gyuk=20,alt=[kut(K("?974 210",on="En büyük:"),K("?102 479",on="En küçük:"),yan=True)]),
  g(k,7,"Kutulara hangi rakamlar gelirse soldaki sayı daha küçük olur? Bir örnek yaz.",ikon="dusun",gyuk=20,satir=1,cevap="Örnek: 450 890 < 459 080 (soldaki kutu 9’dan küçük ise her zaman)."),
  g(k,10,"Kitap satışlarına göre en çok satılan yılı daire içine al.",ikon="isaretle",gyuk=30,cevap="254 300")
],["Büyük sayıları karşılaştırırım.","<, > ve = sembollerini doğru kullanırım.","Sayıları sıralarım."],
"Öğrenci en çok 6 basamaklı doğal sayıları en büyük basamaktan başlayarak karşılaştırır ve sembollerle sıralar.",["Bölük-basamak tablosu"],
["4. görevde sayıları alt alta yazıp soldan karşılaştırın.","6. görevdeki hatayı sayı doğrusunda gösterin.","8. görevde birden çok doğru yanıtı tartışın."],
"Sayıları basamak tablosuna alt alta yazdırın.","Öğrenci 6 rakamla yazılabilecek 500 000’e en yakın sayıyı bulsun.",
"Öğrenci basamak sayısı farklı sayılarda doğru karar veriyor mu? Sembolleri ters kullanıyor mu?")

k="M.4.1.1.6"
E(k,"06","Belli bir kurala göre artan veya azalan sayı örüntüleri oluşturur ve kuralını açıklar.","Kuralı Bul, Örüntü Kur",[
  g(k,1,"Kuralı bul ve boşlukları doldur.",gyuk=20,alt=[kut(K("?500","?750"))],satir=1,cevap="125’er artıyor: 500, 750"),
  g(k,2,"Kural nedir? Sonraki sayı?",genislik="yarim",gyuk=20,alt=[kut(K("?4000"))],cevap="250’şer azalıyor; 4000"),
  g(k,7,"Her sayı bir öncekinin kaç katı? Sonraki sayı?",genislik="yarim",gyuk=20,alt=[kut(K("?48"))],cevap="2 katı; 48"),
  g(k,3,"Kareler büyüyor. 4. adımda kaç kare olur? Çiz.",ikon="ciz",gyuk=30,alt=[kut(K("1","4","9","?16",ok=True))]),
  g(k,8,"Çubuk örüntüsünü tablo ile göster.",gyuk=26,alt=[tablo(["Kare sayısı","1","2","3","4","10"],[["Çubuk","4","7","10","?13","?31"]])])
],[
  g(k,6,"Örüntüde bir hata var. Bul ve düzelt.",ikon="isaretle",gyuk=20,alt=[kut(K("?1050",on="Doğrusu:"))],cevap="1060 yanlış; 1050 olmalı."),
  g(k,9,"Takvimde her 7. gün işaretli. Sonraki iki işaretli gün hangileri?",gyuk=34,alt=[kut(K("?24","?31"))]),
  g(k,10,"İki örüntüde ortak olan ilk sayıyı bul.",ikon="dusun",gyuk=24,alt=[kut(K("?200"))]),
  {"tip":"yazi","ikon":"ciz","yonerge":"Kendi örüntünü oluştur: 1000’den başlayan, bir kurala göre azalan 6 sayı yaz. Kuralını açıkla.","satir":2,"cevap":"Örnek: 1000, 900, 800, 700, 600, 500; yüzer azalıyor."}
],["Örüntünün kuralını açıklarım.","Kurala göre örüntü oluştururum.","Örüntüdeki hatayı bulurum."],
"Öğrenci artan ve azalan sayı ve şekil örüntülerinin kuralını bulur, açıklar ve kendi örüntüsünü oluşturur.",["Kibrit çubuğu ya da pipet"],
["Her görevde kuralı sözlü ifade ettirin (“her adımda 125 ekleniyor”).","5. görevde 10. adım için kısayol arayın (3 × 10 + 1).","9. görevde örüntüleri sınıfa okutun."],
"Örüntüyü önce sayı doğrusunda gösterin.","Öğrenci 100. adımdaki çubuk sayısını bulup açıklasın.",
"Öğrenci kuralı yalnız “artıyor” diye mi söylüyor, yoksa miktarıyla mı?")

k="M.4.1.2.1"
E(k,"07","En çok dört basamaklı doğal sayılarla toplama işlemini yapar.","Dört Basamaklı Toplama",[
  g(k,1,"Toplamayı yap. Eldeleri kutulara yaz.",gyuk=34,alt=[kut(K("?3943"))]),
  g(k,2,"Bloklarla gösterilen sayıları topla.",gyuk=30,alt=[kut(K("1468","+","2357","=","?3825"))]),
  g(k,4,"Üç sayıyı alt alta topla.",genislik="yarim",gyuk=34,alt=[kut(K("?4423"))]),
  g(k,7,"2350’den yaylar boyunca ilerle. Nereye vardın?",genislik="yarim",gyuk=26,alt=[kut(K("?3815"))])
],[
  g(k,5,"Yusuf’un toplamasındaki hatayı bul. Doğrusunu yap.",ikon="isaretle",gyuk=34,alt=[kut(K("?2843",on="Doğrusu:"))],satir=1,cevap="Basamakları kaydırmış; 2475 + 368 = 2843."),
  g(k,3,"Boş kutulara gelen rakamları bul.",ikon="dusun",genislik="yarim",gyuk=30,cevap="3447 + 1558 = 5005"),
  g(k,9,"Dairenin içine <, > ya da = yaz. Neden?",ikon="dusun",genislik="yarim",gyuk=22,satir=1,cevap="=; toplananların yeri değişince toplam değişmez."),
  g(k,10,"Kartların hepsini kullanarak toplamı en büyük olan iki sayıyı yaz.",ikon="dusun",gyuk=22,satir=1,cevap="Örnek: 8642 + 7531 = 16 173")
],["Eldeli toplama yaparım.","Basamakları hizalayarak alt alta toplarım.","Toplamanın değişme özelliğini kullanırım."],
"Öğrenci en çok dört basamaklı sayılarla eldeli toplama yapar, basamak hizalamasına dikkat eder ve işlem hatalarını bulur.",["Basamak blokları"],
["1. görevde elde aktarmayı bloklarla gösterin.","5. görevde hatalı hizalamayı basamak tablosunda gösterin.","8. görevde farklı çözümleri karşılaştırın."],
"Toplamayı basamak tablosunda renkli sütunlarla yaptırın.","Öğrenci toplamı 10 000’e en yakın iki dört basamaklı sayıyı bulsun.",
"Öğrenci eldeyi bir sonraki basamağa ekliyor mu? Basamak sayısı farklı sayıları doğru hizalıyor mu?")

k="M.4.1.2.2"
E(k,"08","İki doğal sayının toplamını tahmin eder ve tahminini işlem sonucu ile karşılaştırır.","Önce Tahmin, Sonra İşlem",[
  g(k,1,"Sayıları en yakın yüzlüğe yuvarla, toplamı tahmin et.",gyuk=22,alt=[kut(K("?400","+","?500","=","?900"))]),
  g(k,2,"2485 + 1312 toplamına en yakın tahmin hangisi?",ikon="isaretle",genislik="yarim",gyuk=26,cevap="3800"),
  g(k,4,"Kerem’in parası bisiklet ve kaska yeter mi? Tahminle karar ver.",ikon="dusun",genislik="yarim",gyuk=30,satir=1,cevap="1900 + 500 ≈ 2400; işlem: 2375 < 2400, yeter."),
  g(k,3,"Önce mor sütuna tahminini, sonra yeşil sütuna işlemin sonucunu yaz. Tahminin sonuca ne kadar yakın?",gyuk=36,satir=1,cevap="≈ 800 / 799; ≈ 4000 / 3999; ≈ 1000 / 1003")
],[
  g(k,5,"İki yolla tahmin et: binlere ve yüzlere yuvarlayarak. Hangisi daha yakın?",ikon="dusun",gyuk=30,alt=[kut(K("?3000",on="Binler:"),K("?3800",on="Yüzler:"),K("?3805",on="Gerçek:"),yan=True)],cevap="Yüzlere yuvarlama daha yakın."),
  g(k,7,"Ayşe’nin tahmini akla yatkın mı? Düzelt.",ikon="dusun",gyuk=30,satir=1,cevap="Hayır; 3650 + 2480 ≈ 3700 + 2500 = 6200 (≈ 6000)."),
  g(k,9,"Depo 5000 kasalık. İki kamyonun yükü sığar mı?",ikon="dusun",gyuk=28,satir=1,cevap="Sığmaz; 2380 + 2750 = 5130 > 5000. Tahmin 2400 + 2800 = 5200 de sığmadığını gösterir."),
  g(k,10,"Gri kartlardaki rakamlar gizli. Toplam en az ve en çok kaç olabilir?",ikon="dusun",gyuk=20,alt=[kut(K("?3600",on="En az:"),K("?3798",on="En çok:"),yan=True)])
],["Toplamı yuvarlayarak tahmin ederim.","Tahminimi işlem sonucuyla karşılaştırırım.","Tahminin akla yatkın olup olmadığına karar veririm."],
"Öğrenci toplama işleminin sonucunu yuvarlayarak tahmin eder, işlem sonucuyla karşılaştırır ve tahminin yeterli olduğu durumları belirler.",["Sayı doğrusu şeridi"],
["1. görevde yuvarlamayı sayı doğrusunda gösterin.","5. görevde iki tahmin yolunun farkını tartışın.","7. görevde tahminin sınır değere yakın olduğunda yetersiz kaldığını gösterin."],
"Önce iki basamaklı sayılarla tahmin yaptırın.","Öğrenci tahmini ile gerçek sonucu arasındaki farkı en aza indiren yuvarlama yolunu açıklasın.",
"Öğrenci tahmin için yuvarlama mı yapıyor, yoksa işlemi yapıp sonra mı yuvarlıyor?")
print("ok")
