import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/_betik")
from ortak_mat import *
Y=Yazici(3); g=Y.g; E=Y.E

k="MAT.3.1.1"
E(k,"01","Niceliklerin büyüklüklerine karşılık gelen 1000’e kadar olan sayıların temsillerinden yararlanabilme","Yüzlükler Sahnede",[
  g(k,1,"Blokları say. Sayıyı yaz ve okunuşunu yaz.",gyuk=34,alt=[tablo(["Yüzlük","Onluk","Birlik","Sayı","Okunuşu"],[["?2","?4","?7","?247","?iki yüz kırk yedi"]])]),
  g(k,2,"Abaküsteki sayıyı yaz. Onlar çubuğunda neden boncuk yok?",genislik="yarim",gyuk=40,alt=[kut(K("?305"))],satir=1,cevap="305; onlar basamağında 0 var."),
  g(k,4,"Kaç kalem var?",genislik="yarim",gyuk=40,alt=[kut(K("?463"))],cevap="4 koli (400) + 6 paket (60) + 3 = 463"),
  g(k,7,"Boyalı kareleri say. Sayıyı yaz.",gyuk=34,alt=[kut(K("?347"))])
],[
  g(k,6,"İki panelde de 4 ve 1 rakamları var. Sayılar aynı mı? Açıkla.",ikon="dusun",gyuk=34,alt=[kut(K("?401",on="1. panel:"),K("?104",on="2. panel:"),yan=True)],satir=1,cevap="Hayır; 401 ≠ 104, rakamların basamağı farklı."),
  g(k,3,"Ok yaklaşık hangi sayıyı gösteriyor?",ikon="dusun",genislik="yarim",gyuk=26,alt=[kut(K("?720"))],cevap="Yaklaşık 700-750 arası (720)."),
  g(k,11,"10 yüzlük kaç eder?",genislik="yarim",gyuk=26,alt=[kut(K("?1000"))]),
  g(k,12,"Fincan, kavanoz ve kovadaki fasulyeleri tahmin et. Eşleştir.",ikon="eslestir",gyuk=30,alt=[kut(K("?10",on="Fincan:"),K("?100",on="Kavanoz:"),K("?1000",on="Kova:"),yan=True)]),
  {"tip":"cizim","ikon":"ciz","yonerge":"536 sayısını yüzlük, onluk ve birlik modelleriyle çiz.","yuk":34,"cevap":"5 yüzlük kare, 3 onluk çubuk, 6 birlik küp"}
],["1000’e kadar sayıları okur ve yazarım.","Sayıları bloklarla ve abaküsle gösteririm.","Sıfırın basamaktaki anlamını bilirim."],
"Öğrenci 1000’e kadar çoklukları yüzlük, onluk ve birlik modelleri, abaküs ve sayı doğrusu ile gösterir; sayıları okur ve yazar.",["Yüzlük-onluk-birlik blokları","Abaküs"],
["1. görevde önce yüzlükleri sayın.","2. görevde 0’ın “yok” anlamına geldiğini blokla gösterin.","5. görevde 401 ve 104’ü bloklarla kurdurun."],
"Sayıları önce bloklarla kurup sonra yazdırın; 500’e kadar sayılarla çalışın.","Öğrenci 1000’e kaç yüzlük, kaç onluk gerektiğini açıklasın.",
"Öğrenci içinde 0 olan sayıları (305, 470) doğru yazıyor mu? Basamakları karıştırıyor mu?")

k="MAT.3.1.2"
E(k,"02","1000’e kadar olan sayıları çözümleyebilme","Sayıyı Parçalarına Ayır",[
  g(k,4,"385 sayısını basamak değerlerine ayır.",gyuk=28,alt=[kut(K("385","=","?300","+","?80","+","?5"))]),
  g(k,3,"3 yüzlük, 14 onluk ve 2 birlik kaç eder? Açıkla.",ikon="dusun",gyuk=34,alt=[kut(K("?442"))],cevap="14 onluk = 1 yüzlük 4 onluk; 4 yüzlük 4 onluk 2 birlik = 442"),
  g(k,6,"Paraları say. Kaç lira?",genislik="yarim",gyuk=34,alt=[kut(K("?253"))]),
  g(k,10,"Boşluğa hangi sayı gelir?",genislik="yarim",gyuk=26,alt=[kut(K("?50"))]),
  tablo(["Sayı","Yüzler","Onlar","Birler","Çözümleme"],[["624","?6","?2","?4","?600 + 20 + 4"],["?809","8","0","9","?800 + 9"],["?370","?3","?7","?0","300 + 70"]],yuk=9,ikon="yaz",yonerge="Tabloyu doldur.")
],[
  g(k,7,"İki panel aynı sayıyı mı gösteriyor? Say ve yaz.",ikon="dusun",gyuk=34,alt=[kut(K("?420",on="1. panel:"),K("?420",on="2. panel:"),yan=True)]),
  g(k,12,"Kerem tahtaya ne yazmış? Hatasını bul, doğrusunu yaz.",ikon="isaretle",gyuk=34,satir=1,cevap="508 = 500 + 8 olmalı; 80 değil, onlar basamağı 0."),
  g(k,9,"Kartlarla üç basamaklı sayılar yaz.",gyuk=22,alt=[kut(K("?853",on="En büyük:"),K("?305",on="En küçük:"),yan=True)],cevap="En büyük 853; en küçük 305 (0 başa gelmez)."),
  oyun("Gizli Sayı",["Bir öğrenci bir sayı düşünsün ve ipucu versin: “4 yüzlüğüm, 12 onluğum var.”","Arkadaşı sayıyı bulsun (520).","Rolleri değiştirin."],ikili=True)
],["Sayıyı yüzler, onlar ve birler olarak ayırırım.","Bir sayıyı farklı biçimlerde çözümlerim.","Rakamın basamak değerini söylerim."],
"Öğrenci üç basamaklı sayıları basamak değerlerine göre çözümler, farklı gruplamalarla (14 onluk) aynı sayıyı gösterir.",["Bloklar, oyuncak para"],
["3. görevde 10 onluğu 1 yüzlükle değiştirerek gösterin.","8. görevde Kerem’in hatasını blokla kurarak gösterin.","Oyunda ipuçlarını farklı gruplamalarla verin."],
"Blokları önce standart gruplamayla kullanın, sonra bozma işlemine geçin.","Öğrenci 365’i kaç farklı biçimde çözümleyebileceğini bulsun.",
"Öğrenci içinde 0 olan sayılarda basamak değerini doğru yazıyor mu? 10’dan fazla onluğu yüzlüğe dönüştürebiliyor mu?")

k="MAT.3.1.3"
E(k,"03","Sayıları sıralayabilme","Hangisi Önde?",[
  g(k,1,"Kartları küçükten büyüğe sırala.",gyuk=26,alt=[kut(K("?75","<","?507","<","?570","<","?705"))]),
  g(k,2,"Kasasında en büyük sayı yazan kamyonu daire içine al.",ikon="isaretle",gyuk=36,cevap="483"),
  g(k,5,"Hangi sayı daha büyük? Hangi basamağa bakarak karar verdin?",ikon="dusun",genislik="yarim",gyuk=26,satir=2,cevap="674 > 647; yüzler eşit, onlar basamağına baktım (7 > 4)."),
  g(k,7,"Dairelere <, > ya da = yaz.",genislik="yarim",gyuk=30,cevap="499 < 500, 620 > 602, 333 = 333")
],[
  g(k,6,"Kim birinci, kim ikinci, kim üçüncü oldu? Podyuma adlarını yaz.",gyuk=40,cevap="Kerem 854 (1.), Ece 845 (2.), Ayşe 548 (3.)"),
  g(k,9,"Yusuf kitapları büyükten küçüğe dizdiğini söylüyor. Haklı mı? Açıkla.",ikon="dusun",gyuk=34,satir=1,cevap="Evet; 210 > 201 > 120 > 112 > 102."),
  g(k,11,"Kutulara hangi rakamları yazarsan soldaki sayı daha küçük olur? İki örnek yaz.",ikon="dusun",gyuk=24,satir=1,cevap="Örnek: 407 < 459; 417 < 455 (soldaki onlar rakamı 5’ten küçük olmalı)."),
  g(k,8,"Kartlarla yazılabilecek üç basamaklı sayıları büyükten küçüğe sırala.",gyuk=22,alt=[kut(K("?940",">","?904",">","?490",">","?409"))])
],["Üç basamaklı sayıları karşılaştırırım.","Sayıları sıralarım.","Karar verirken hangi basamağa bakacağımı bilirim."],
"Öğrenci 1000’e kadar sayıları basamak değerlerini karşılaştırarak sıralar ve <, >, = sembolleriyle gösterir.",["Sayı kartları, basamak tablosu"],
["1. görevde basamak sayısı farklı olan 75’i tartışın.","3. görevde yüzler eşitken onlara geçildiğini vurgulayın.","7. görev akıl yürütme ister; birden çok yanıt kabul edin."],
"Sayıları basamak tablosuna yazıp sütun sütun karşılaştırın.","Öğrenci 4 rakamla yazılabilecek en büyük ve en küçük üç basamaklı sayıyı bulsun.",
"Öğrenci basamak sayısını dikkate alıyor mu? Rakamların toplamına göre karar veriyor mu?")

k="MAT.3.1.4"
E(k,"04","Sayıları ileriye ve geriye doğru ritmik sayabilme","Atla Atla Say",[
  g(k,1,"200’den yüzer say. Boş kutulara yaz.",gyuk=26,cevap="600, 700"),
  g(k,2,"Onar geriye say. Boşlukları doldur.",genislik="yarim",gyuk=22,cevap="400, 380"),
  g(k,3,"Beşer ileri say. Boşlukları doldur.",genislik="yarim",gyuk=22,cevap="360, 370"),
  g(k,5,"Kurbağa taşlarda dörder atlıyor. Boş taşlara yaz.",gyuk=30,cevap="132, 140"),
  g(k,4,"Asansör kattan kata inerken sayılar yüzer azalıyor. Boşlukları yaz.",genislik="yarim",gyuk=48,cevap="600, 400"),
  g(k,8,"Her kolide 100 kalem var. Yüzer sayarak toplamı bul.",genislik="yarim",gyuk=40,alt=[kut(K("?700"))])
],[
  g(k,9,"Onar sayarken bir sayı atlanmış. Bul ve yaz.",ikon="isaretle",gyuk=22,alt=[kut(K("?590"))]),
  g(k,10,"Üst satır ikişer, alt satır beşer artıyor. Boşlukları doldur.",gyuk=26,cevap="224, 230"),
  g(k,12,"1000’den geriye ikişer say. Boş kutulara yaz.",gyuk=24,cevap="990, 988"),
  g(k,11,"Yol tabelalarındaki sayılar nasıl artıyor? Son tabelaya ne yazılmalı?",ikon="dusun",gyuk=30,alt=[kut(K("?400"))],satir=1,cevap="Ellişer artıyor; 400."),
  oyun("Ritim Zinciri",["Öğretmen bir başlangıç sayısı ve adım söylesin: “350, beşer ileri!”","Öğrenciler sırayla bir sonraki sayıyı söylesin.","Hata yapılınca adım değişsin: “Şimdi onar geri!”"])
],["Yüzer, onar, beşer ileri ve geri sayarım.","Ritmik saymada eksik sayıyı bulurum.","Bir dizinin kaç kaç arttığını söylerim."],
"Öğrenci 1000’e kadar ikişer, üçer, dörder, beşer, onar, ellişer ve yüzer ileri-geri ritmik sayar, eksik terimleri bulur.",["Sayı doğrusu şeridi"],
["Yüzlük geçişlerde (395 → 400) yavaşlayın.","2. ve 3. görevde dizinin kuralını önce sözlü söyletin.","Oyunda başlangıç sayılarını yüzlük geçiş yakınından seçin."],
"Sayı doğrusunda parmakla atlatarak sayın.","Öğrenci 1000’den başlayıp yirmibeşer geri sayarak 900’e ulaşsın.",
"Öğrenci yüzlük geçişlerinde hata yapıyor mu? Geri saymada onlar basamağını doğru azaltıyor mu?")

k="MAT.3.1.5"
E(k,"05","Sayıları tek-çift olarak sınıflandırabilme","Tek mi, Çift mi?",[
  g(k,1,"Eldivenleri say. Toplam sayı tek mi, çift mi? Neden?",ikon="dusun",gyuk=34,alt=[kut(K("?15"))],satir=1,cevap="15 tek; bir eldiven eşsiz kalıyor."),
  g(k,2,"Noktaları ikişer eşleştir. Her grubun tek mi çift mi olduğunu yaz.",gyuk=30,alt=[kut(K("?çift","?tek","?çift"))]),
  g(k,3,"Çocuklar el ele tutuşmuş. Çocuk sayısı tek mi, çift mi?",genislik="yarim",gyuk=34,alt=[kut(K("?tek"))]),
  g(k,8,"Tek sayıda küpten yapılmış yapıları boya.",genislik="yarim",gyuk=34,cevap="7 ve 9 küplü yapılar")
],[
  g(k,5,"Kartları uygun kutuya yaz.",gyuk=26,alt=[{"tip":"siniflandir","gruplar":[{"ad":"Çift","cevap":"346, 708, 520"},{"ad":"Tek","cevap":"135, 991, 77"}],"yuk":14}]),
  g(k,12,"Kutulara yanlış yerleştirilmiş iki sayı var. Bul ve nedenini yaz.",ikon="isaretle",gyuk=26,satir=1,cevap="57 tek, 46 çift; yerleri değişmeli. Birler basamağına bakılır."),
  g(k,9,"Sokağın bir yanında tek, diğer yanında çift numaralı evler var. Boş kapıya hangi numara gelir?",genislik="yarim",gyuk=36,alt=[kut(K("?26"))]),
  g(k,10,"Kartlarla en büyük çift ve en küçük tek sayıyı yaz.",genislik="yarim",gyuk=22,alt=[kut(K("?836",on="En büyük çift:")),kut(K("?683",on="En küçük tek:"))],cevap="En büyük çift 836; en küçük tek 683 (tek sayı 3 ile bitmeli).")
],["Bir sayının tek mi çift mi olduğunu bulurum.","Birler basamağına bakarak karar veririm.","Tek ve çift sayıları gruplarım."],
"Öğrenci nesneleri ikişer eşleyerek ve birler basamağına bakarak sayıları tek ve çift olarak sınıflandırır.",["Küp ya da fasulye"],
["1. görevde ikişer eşleme modelini kullanın; eşsiz kalan varsa “tek”.","5. görevde birler basamağı kuralını öğrencilerin keşfetmesini bekleyin.","8. görevde birden fazla koşulu birlikte düşünmeyi tartışın."],
"Küplerle ikişerli kule kurdurun; üstte tek küp kalırsa “tek” deyin.","Öğrenci 100 ile 120 arasındaki tek sayıları sayıp kaç tane olduğunu bulsun.",
"Öğrenci kararı sayının tamamına mı, birler basamağına mı bakarak veriyor? 0 ile biten sayıları çift kabul ediyor mu?")

k="MAT.3.1.6"
E(k,"06","Tek ve çift sayıların toplamlarının tek ya da çift olma durumu arasındaki ilişkiye yönelik tümevarımsal akıl yürütebilme","Toplamın Sırrı",[
  g(k,1,"5 mavi ve 3 kırmızı nokta birleşince toplam tek mi, çift mi?",gyuk=28,alt=[kut(K("5","+","3","=","?8","→","?çift"))]),
  g(k,2,"6 mavi ve 3 kırmızı nokta birleşince ne olur?",gyuk=28,alt=[kut(K("6","+","3","=","?9","→","?tek"))]),
  g(k,7,"Zarlardaki sayıları topla. Sonuç tek mi, çift mi?",gyuk=26,alt=[kut(K("?8 çift","?8 çift","?5 tek"))]),
  tablo(["+","Çift","Tek"],[["Çift","?çift","?tek"],["Tek","?tek","?çift"]],yuk=10,ikon="dusun",yonerge="Bulduklarını tabloya yaz: Hangi toplamlar tek, hangileri çift?")
],[
  g(k,11,"Yusuf, “İki tek sayının toplamı her zaman çifttir.” diyor. Haklı mı? Üç örnekle göster.",ikon="dusun",gyuk=36,satir=2,cevap="Haklı. 3 + 5 = 8, 1 + 7 = 8, 9 + 9 = 18; tek sayıların yalnız kalan birlikleri eşleşir."),
  g(k,8,"Ece’nin ve Kerem’in bilyeleri birleşince sayı tek mi çift mi olur? İşlem yapmadan karar ver.",ikon="dusun",gyuk=30,satir=1,cevap="Tek; 47 tek + 36 çift = tek (83)."),
  {"tip":"dy","ikon":"isaretle","yonerge":"İşlem yapmadan karar ver. Doğruysa D, yanlışsa Y.","ifadeler":[
    {"ifade":"124 + 236 toplamı çifttir.","cevap":"D"},{"ifade":"57 + 31 toplamı tektir.","cevap":"Y"},{"ifade":"405 + 210 toplamı tektir.","cevap":"D"},{"ifade":"99 + 99 toplamı tektir.","cevap":"Y"}]},
  oyun("Tek-Çift Zarı",["İki zar atın; toplam tekse bir oyuncu, çiftse diğeri puan alsın.","10 atıştan sonra kimin çok kazandığını tablo ile gösterin.","Hangi zar çiftleri tek toplam verdi, konuşun."],ikili=True)
],["Tek ve çift sayıları toplamadan sonucun tek mi çift mi olduğunu söylerim.","Bir kuralı örneklerle denerim.","Kuralımı nedenleriyle açıklarım."],
"Öğrenci örneklerden genelleme yaparak tek ve çift sayıların toplamının tek ya da çift olma kuralını keşfeder ve gerekçelendirir.",["İki zar, küp"],
["İlk görevlerde nokta modelinde yalnız kalan noktaların birleşmesini gösterin.","4. görevdeki tabloyu öğrenciler örneklerden kendileri doldursun.","5. görevde “her zaman” sözünü tartışın."],
"Küplerle ikişerli kuleler kurdurup birleştirin.","Öğrenci üç tek sayının toplamının tek mi çift mi olduğunu araştırsın.",
"Öğrenci kuralı birkaç örnekten genelleyebiliyor mu? Gerekçe olarak eşleşmeyen birimleri kullanıyor mu?")
print("ok")
