import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/_betik")
from ortak_mat import *
Y=Yazici(3); g=Y.g; E=Y.E

k="MAT.3.1.13"
E(k,"13","Zaman ölçü birimlerini çözümleyebilme","Gün, Hafta, Ay, Yıl",[
  g(k,1,"Takvimde işaretli satıra bak. Bir hafta kaç gündür?",gyuk=34,alt=[kut(K("?7"))]),
  g(k,3,"Yelkovan bir tam tur atınca kaç dakika geçer? Saat kaç olur?",gyuk=28,alt=[kut(K("?60",on="Dakika:"),K("?3:00",on="Saat:"),yan=True)]),
  g(k,5,"Her mevsim kaç ay sürer? Bir yıl kaç aydır?",genislik="yarim",gyuk=40,alt=[kut(K("?3",on="Mevsim:")),kut(K("?12",on="Yıl:"))]),
  g(k,4,"Ölçme araçlarını kısa süreden uzun süreye sırala. Altlarına 1-4 yaz.",genislik="yarim",gyuk=26,cevap="Kum saati/kronometre (saniye), duvar saati (dakika-saat), takvim (gün)")
],[
  g(k,8,"Bugün ayın 4’ü. Doğum günü 18’inde. Kaç gün, kaç hafta kaldı?",ikon="dusun",gyuk=34,alt=[kut(K("?14",on="Gün:"),K("?2",on="Hafta:"),yan=True)]),
  g(k,11,"Ders 14:20’de başladı, 15:05’te bitti. Kaç dakika sürdü?",gyuk=22,alt=[kut(K("?45"))]),
  tablo(["","Dönüştür"],[["1 saat","?60 dakika"],["2 hafta","?14 gün"],["1 yıl","?12 ay"],["90 saniye","?1 dakika 30 saniye"]],yuk=9,ikon="yaz",yonerge="Boşlukları doldur."),
  oyun("Zaman Bingo",["Öğretmen “bir hafta”, “60 dakika” gibi ifadeler okusun.","Öğrenciler kartlarında eşini işaretlesin (7 gün, 1 saat).","İlk dolan satıra bingo!"])
],["Zaman birimlerini sıralarım.","Birimler arasında dönüşüm yaparım.","Takvim ve saatte süre hesaplarım."],
"Öğrenci saniye, dakika, saat, gün, hafta, ay, mevsim ve yıl arasındaki ilişkileri açıklar, birimler arası dönüşüm ve süre hesabı yapar.",["Takvim, oyuncak saat"],
["5. görevde takvimde gün gün sayarak kontrol ettirin.","6. görevde 14:20’den 15:00’e, sonra 15:05’e iki adımda gidin.","Bingo kartlarını önceden hazırlayın."],
"Takvim ve oyuncak saatle somut çalışın.","Öğrenci kendi yaşını ay ve hafta olarak hesaplamaya çalışsın.",
"Öğrenci dakika-saat dönüşümünde 100 tabanlı düşünüyor mu (1 saat = 100 dakika hatası)?")

k="MAT.3.1.14"
E(k,"14","Olayların oluş sürelerini tahmin ederek yargıda bulunabilme","Ne Kadar Sürer?",[
  g(k,7,"Bu işleri kısa süreden uzun süreye sırala.",gyuk=30,alt=[kut(K("?el yıkama","<","?yemek","<","?uyku"))]),
  tablo(["Olay","Saniye","Dakika","Saat","Gün"],[["Diş fırçalamak","","?✓","",""],["Uçakla şehirler arası yolculuk","","","?✓",""],["Tohumun filizlenmesi","","","","?✓"],["İp atlarken 10 sıçrama","?✓","","",""]],yuk=10,ikon="isaretle",yonerge="Her olayın süresini en iyi anlatan birimi ✓ ile işaretle."),
  g(k,5,"Kek fırına saat 14:00’te girdi. Yaklaşık ne zaman çıkar? Tahmin et.",ikon="dusun",gyuk=34,alt=[kut(K("?",on="Tahminim:"),K("?14:40",on="Gerçek:"),yan=True)],cevap="Kek yaklaşık 40 dakikada pişer; 14:40.")
],[
  g(k,12,"Kerem “Okula 5 saatte yürürüm.” diyor. Tahmini akla yatkın mı? Düzelt.",ikon="dusun",gyuk=32,satir=2,cevap="Hayır; okula yürümek dakikalar sürer (ör. 15 dakika)."),
  g(k,9,"Kerem 50 metreyi 58 saniyede koştu. Bu süre bir dakikadan az mı, çok mu?",gyuk=28,alt=[isr("Az","Çok","Eşit")]),
  tablo(["Etkinlik","Tahminim","Ölçtüğüm"],[["Sınıfı bir tur yürümek","?","?"],["Adımı 5 kez yazmak","?","?"],["20’ye kadar saymak","?","?"]],yuk=10,ikon="grup",rozet="İkili",yonerge="Arkadaşınla süre tut. Önce tahmin et, sonra saat ile ölç.",cevap="Öğrenciye göre değişir.")
],["Olayların süresini uygun birimle tahmin ederim.","Tahminimi ölçerek kontrol ederim.","Akla yatkın olmayan tahmini fark ederim."],
"Öğrenci olayların süresini uygun zaman birimiyle tahmin eder, tahminini ölçümle karşılaştırır ve tahminlerin akla yatkınlığını yargılar.",["Kronometre ya da saniyeli saat"],
["2. görevde neden o birimi seçtiklerini sorun.","4. görevde gerçekçi süreleri tartışın.","Son görevde süreyi öğretmen ya da bir öğrenci tutsun."],
"Önce 1 dakikanın ne kadar olduğunu sınıfça hissedin (1 dakika sessiz bekleme).","Öğrenci bir günlük programını tahmini sürelerle yazsın.",
"Öğrenci birim seçimini gerçek yaşamla ilişkilendiriyor mu?")

k="MAT.3.1.15"
E(k,"15","Uzunluk ve kütle birimleri arasındaki ilişkileri kullanarak bu birimleri kendi içerisinde çözümleyebilme","Metre, Santimetre, Kilogram, Gram",[
  g(k,1,"Kalemin uzunluğu kaç santimetre?",genislik="yarim",gyuk=24,alt=[kut(K("?12 cm"))]),
  g(k,2,"Kalem cetvelin 3’ünden başlıyor. Uzunluğu kaç santimetre?",ikon="dusun",genislik="yarim",gyuk=24,alt=[kut(K("?8 cm"))]),
  g(k,3,"Bir metre kaç santimetredir?",genislik="yarim",gyuk=26,alt=[kut(K("1 m =","?100 cm"))]),
  g(k,7,"İp kaç santimetre?",genislik="yarim",gyuk=26,alt=[kut(K("?2 m 40 cm =","?240 cm"))],cevap="2 m 40 cm = 240 cm"),
  g(k,5,"Terazi dengede. 1 kg kaç gramdır?",gyuk=34,alt=[kut(K("4","×","250 g","=","?1000 g"))])
],[
  g(k,6,"Sepetin kütlesini kilogram ve gram olarak yaz.",genislik="yarim",gyuk=34,alt=[kut(K("?1 kg 200 g"))]),
  g(k,9,"Hangi kefe daha ağır? Neden?",ikon="dusun",genislik="yarim",gyuk=34,satir=1,cevap="1 kg’lık kefe; 1000 g > 750 g."),
  g(k,8,"Paketleri hafiften ağıra sırala.",gyuk=28,alt=[kut(K("?pirinç","<","?şeker","<","?un"))],cevap="500 g < 1 kg 500 g < 2 kg"),
  g(k,12,"Yusuf “Pamuk daha hafiftir.” diyor. Haklı mı?",ikon="dusun",gyuk=30,satir=1,cevap="Hayır; ikisi de 1 kg, terazi dengede."),
  tablo(["Nesne","Tahminim (cm)","Ölçtüğüm (cm)"],[["Silgim","?","?"],["Sıramın kenarı","?","?"]],yuk=9,ikon="grup",rozet="İkili",yonerge="Önce tahmin et, sonra cetvelle ölç.",cevap="Öğrenciye göre değişir.")
],["Cetvelle doğru ölçerim.","Metre ile santimetre, kilogram ile gram arasında dönüşüm yaparım.","Kütleleri karşılaştırırım."],
"Öğrenci metre-santimetre ve kilogram-gram ilişkilerini kullanarak ölçme sonuçlarını dönüştürür ve karşılaştırır.",["Cetvel, metre, varsa mutfak terazisi"],
["2. görevde ölçmeye 0’dan başlama gerektiğini tartışın.","5. görevde 250 g’ları dörder sayın.","9. görevde “büyük olan ağırdır” yanılgısını konuşun."],
"Gerçek cetvel ve 1 kg’lık paketle somut çalışın.","Öğrenci sınıftaki 5 nesneyi ölçüp metre ve santimetreyle sıralasın.",
"Öğrenci cetveli 1’den başlatıyor mu? 1 kg 200 g’ı 1200 g olarak yazabiliyor mu?")

k="MAT.3.1.16"
E(k,"16","Madenî ve kâğıt paraları değerlerine göre ilişkilendirerek yorumlayabilme","Paralarımız",[
  g(k,2,"Her gruptaki paralar kaç lira eder?",gyuk=30,alt=[kut(K("?1 ₺","?1 ₺","?1 ₺"))]),
  g(k,5,"Cüzdandan çıkan paralar toplam kaç lira?",genislik="yarim",gyuk=34,alt=[kut(K("?77 ₺"))]),
  g(k,6,"100 lira kaç tane 20 lira eder?",genislik="yarim",gyuk=34,alt=[kut(K("?5"))]),
  g(k,7,"Ece’nin 20 lirası var. Sandviç ve meyve suyunu birlikte alabilir mi? Açıkla.",ikon="dusun",gyuk=34,satir=1,cevap="Alamaz; 15 + 8 = 23 lira, 20’den fazla.")
],[
  g(k,9,"Oyuncak araba 37 lira. 50 lira verildi. Para üstü kaç lira?",gyuk=28,alt=[kut(K("?13 ₺"))]),
  g(k,11,"Her hafta biriktirdiği 10 liraları say. Dört haftada kaç lira biriktirdi?",gyuk=30,alt=[kut(K("?100 ₺"))]),
  g(k,12,"Aynı top iki dükkânda farklı fiyatlarda. Hangisini alırsın? Kaç lira kazanırsın?",ikon="dusun",gyuk=28,satir=1,cevap="22 liralık; 3 lira daha az öder."),
  tablo(["Ürün","Fiyatı","Hangi paralarla öderim?"],[["Defter","25 ₺","?20 ₺ + 5 ₺"],["Kalem","8 ₺","?5 ₺ + 1 ₺ + 1 ₺ + 1 ₺"]],yuk=10,ikon="dusun",yonerge="Fiyatı farklı paralarla nasıl ödersin? Bir yol yaz.",cevap="Birden çok doğru yanıt vardır.")
],["Madenî ve kâğıt paraları tanırım.","Paraların birbirine dönüşümünü yaparım.","Alışverişte para üstünü hesaplarım."],
"Öğrenci madenî ve kâğıt paraların değerlerini ilişkilendirir, dönüşüm yapar ve alışveriş durumlarında karar verir.",["Oyuncak para seti"],
["1. görevde madenî paraları gerçek oyuncak paralarla gruplatın.","4. görevde Ece’nin ne yapabileceğini (yalnız sandviç) tartışın.","8. görevde farklı ödeme yollarını tahtada toplayın."],
"Oyuncak paralarla sınıfta mini market kurun.","Öğrenci 100 lirayı 5 farklı biçimde gösterebileceği bir tablo yapsın.",
"Öğrenci kuruş-lira dönüşümünde zorlanıyor mu? Para üstünü çıkarma ile mi, tamamlayarak mı buluyor?")

k="MAT.3.2.1"
E(k,"17","Toplama ve çıkarma işlemlerinin sonuçlarını tahminde bulunarak ve zihinden işlem yaparak muhakeme edebilme","Tahmin Et, Zihninden Hesapla",[
  g(k,1,"Sayıları en yakın onluğa yuvarla.",gyuk=24,alt=[kut(K("347","→","?350"),K("382","→","?380"),yan=True)]),
  g(k,2,"Sayıları en yakın yüzlüğe yuvarla.",gyuk=24,alt=[kut(K("268","→","?300"),K("712","→","?700"),yan=True)]),
  g(k,3,"Bisiklet ve kask birlikte yaklaşık kaç lira?",ikon="dusun",genislik="yarim",gyuk=32,alt=[kut(K("?600 ₺"))],cevap="400 + 200 = yaklaşık 600"),
  g(k,5,"412 + 289 hangi sayıya en yakın? Daire içine al.",ikon="isaretle",genislik="yarim",gyuk=32,cevap="700"),
  g(k,4,"Zihninden topla.",gyuk=30,alt=[kut(K("345","+","200","=","?545"))])
],[
  g(k,6,"560’tan önce 200, sonra 30 geri git.",gyuk=24,alt=[kut(K("560","→","?360","→","?330",ok=True))]),
  g(k,8,"Hangi toplam daha büyük? İşlem yapmadan karar ver.",ikon="dusun",gyuk=24,satir=1,cevap="500 + 250 daha büyük; 498 < 500 ve 251 > 250 ama toplamda 749 < 750."),
  g(k,11,"Kerem “389 + 415 yaklaşık 700” diyor. Doğru mu? Düzelt.",ikon="dusun",gyuk=30,satir=1,cevap="Hayır; 400 + 400 = yaklaşık 800."),
  g(k,12,"Tribün 900 kişilik. İki kuyruktaki herkes sığar mı?",ikon="dusun",gyuk=26,satir=1,cevap="Sığmaz; 436 + 487 = 923 > 900 (tahmin: 400 + 500 = 900, yakın; işlem gerekli).")
],["Sayıları en yakın onluğa ve yüzlüğe yuvarlarım.","Toplama ve çıkarmanın sonucunu tahmin ederim.","Zihinden yüzlük ve onluk eklerim."],
"Öğrenci toplama ve çıkarmanın sonucunu yuvarlayarak tahmin eder, yüzlük ve onluklarla zihinden işlem yapar, tahminin yeterli olup olmadığına karar verir.",["Sayı doğrusu şeridi"],
["1-2. görevlerde sayı doğrusunda hangi onluğa/yüzlüğe yakın olduğunu gösterin.","6. görevde zihinden çıkarmayı iki adıma bölün.","9. görevde tahminin yetmediği durumu tartışın."],
"Önce onluk yuvarlama ile çalışın.","Öğrenci tahminin yetmediği bir günlük yaşam durumu yazsın.",
"Öğrenci yuvarlamada 5 ile biten sayılarda ne yapıyor? Tahmin ile kesin sonucu ayırabiliyor mu?")

k="MAT.3.2.2"
E(k,"18","Toplama ve çıkarma işlemlerini çözümleyebilme","Topla, Çıkar, Kontrol Et",[
  g(k,1,"Toplamayı yap. Eldeyi kutuya yaz.",gyuk=34,alt=[kut(K("256","+","137","=","?393"))]),
  g(k,2,"Bloklarla göster: 13 birlik nasıl 1 onluk 3 birlik oldu? Açıkla.",ikon="dusun",gyuk=30,satir=1,cevap="10 birlik 1 onluk yapar; 3 birlik kalır."),
  g(k,4,"Çıkarmayı yap.",genislik="yarim",gyuk=34,alt=[kut(K("?256"))]),
  g(k,7,"Şerit modelinde boş parça kaç?",genislik="yarim",gyuk=26,alt=[kut(K("645","−","318","=","?327"))])
],[
  g(k,5,"Yusuf 352 − 127 = 235 bulmuş. Hatasını bul, doğrusunu yaz.",ikon="isaretle",gyuk=32,alt=[kut(K("?225",on="Doğrusu:"))],satir=1,cevap="Onluk bozarken onlar basamağını 1 azaltmayı unutmuş; 225."),
  g(k,9,"Çıkarmanın sonucunu toplama ile kontrol et.",gyuk=24,alt=[kut(K("237","+","286","=","?523"))]),
  g(k,6,"Kutulara gelen rakamları bul.",ikon="dusun",genislik="yarim",gyuk=26,cevap="446 + 235 = 681"),
  g(k,11,"Üç sınıfın kitaplarını topla.",genislik="yarim",gyuk=30,alt=[kut(K("?739"))]),
  {"tip":"yazi","ikon":"yaz","yonerge":"Toplama ve çıkarma gerektiren bir problem yaz. Arkadaşına çözdür.","satir":3,"cevap":"Öğrenciye göre değişir."}
],["Eldeli toplama yaparım.","Onluk bozarak çıkarma yaparım.","Çıkarmayı toplamayla kontrol ederim."],
"Öğrenci üç basamaklı sayılarla eldeli toplama ve onluk bozarak çıkarma yapar, işlemleri basamak modelleriyle açıklar ve kontrol eder.",["Yüzlük-onluk-birlik blokları"],
["2. görevde 10 birliği bir onlukla değiştirerek gösterin.","5. görevde hatayı bloklarla yeniden yaparak bulun.","6. görevde toplama ile çıkarmanın ters işlem olduğunu vurgulayın."],
"Elde ve bozma işlemlerini bloklarla adım adım yaptırın.","Öğrenci 1000’den en az bir basamakta bozma gerektiren bir çıkarma kurup çözsün.",
"Öğrenci eldeyi ekliyor mu? Çıkarmada küçük rakamdan büyüğü çıkarıyor mu (ters çıkarma hatası)?")
print("ok")
