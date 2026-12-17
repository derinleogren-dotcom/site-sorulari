import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/_betik")
from ortak_mat import *
Y=Yazici(2); g=Y.g; E=Y.E

k="MAT.2.3.1"
E(k,"01","Günlük yaşamda kullanılan nesneleri biçimsel özelliklerine göre geometrik cisim olarak sınıflandırabilme","Nesneler Hangi Cisme Benziyor?",[
  g(k,2,"Nesnelere bak. Her nesnenin altındaki boşluğa benzediği cismin harfini yaz.",gyuk=56,alt=[{"tip":"ogeler","ogeler":["A · Küp","B · Küre","C · Silindir","D · Koni","E · Prizma","F · Piramit"]}],
    cevap="Zar A, futbol topu B, konserve C, dondurma külahı D, koli E, piramit maketi F, kamp çadırı E (üçgen prizma), pil C"),
  g(k,10,"Rampadan hangisi yuvarlanıyor, hangisi kayıyor? Tabloyu doldur.",gyuk=38,alt=[tablo(["Nesne","Yuvarlanır mı, kayar mı?","Neden?"],[["Top","?Yuvarlanır","?Yüzeyi eğri"],["Koli","?Kayar","?Yüzeyleri düz"]])]),
],[
  g(k,9,"Nesneleri üç gruba ayır. Tablonun başlığına grubun adını, altına nesneleri yaz.",gyuk=40,
    alt=[{"tip":"siniflandir","gruplar":[{"ad":"Küre","cevap":"futbol topu, plaj topu, balon"},{"ad":"Silindir","cevap":"konserve, pil, mum"},{"ad":"Prizma","cevap":"koli, kitap, zar"}],"yuk":20}]),
  g(k,7,"Kerem nesneleri gruplamış ama bir hata yapmış. Yanlış yerdeki nesneyi daire içine al ve nedenini yaz.",ikon="isaretle",gyuk=34,satir=1,cevap="1. çemberdeki koni; koni silindir değildir (sivri ucu var)."),
  {"tip":"tablo","ikon":"gozle","rozet":"Evde","yonerge":"Evinde bu cisimlere benzeyen birer nesne bul. Tabloya yaz.","satir_yuk":10,"baslik":["Küp","Küre","Silindir","Koni"],"satirlar":[[{"cevap":""},{"cevap":""},{"cevap":""},{"cevap":""}]],"cevap":"Örnek: zar, portakal, bardak, külah"}
],["Nesnelerin hangi cisme benzediğini söylerim.","Nesneleri biçimlerine göre gruplarım.","Yuvarlanan ve kayan nesneleri ayırırım."],
"Öğrenci günlük yaşamdaki nesneleri küp, küre, silindir, koni, prizma ve piramit modellerine benzeterek sınıflandırır.",["Geometrik cisim modelleri","Evden getirilen kutu, top, konserve gibi nesneler"],
["Derse sınıftaki nesnelerle başlayın; modelleri masaya koyun.","1. görevde harfleri birlikte okuyun.","2. görevde gerçek bir top ve kutuyu eğik bir kitap üzerinden kaydırın.","4. görevde Kerem’in hatasını sözlü tartışın."],
"Önce yalnız üç cisimle (küp, küre, silindir) çalışın; dokunarak yüzeyleri hissettirin.","Öğrenci sınıfta her cisim için iki örnek bulup fotoğrafını çizsin.",
"Öğrenci küp ile prizmayı, silindir ile koniyi ayırt edebiliyor mu? Gerekçe olarak yüzeyleri (düz, eğri) kullanıyor mu?")

k="MAT.2.3.2"
E(k,"02","Geometrik cisim modellerini kullanarak yapılar sentezleyebilme","Bloklarla Yapı Ustası",[
  g(k,1,"Kaleyi incele. Hangi cisimden kaç tane kullanılmış? Tabloya yaz.",gyuk=50,alt=[tablo(["Silindir","Koni","Küp","Üçgen prizma"],[["?2","?2","?2","?1"]])]),
  g(k,11,"Soldaki kutudaki parçalarla sağdaki yapı yapılmış. Hangi parça kullanılmamış? Daire içine al.",ikon="isaretle",gyuk=38,cevap="Küre kullanılmamış."),
  g(k,12,"Hangi kule devrilir? Nedenini yaz.",ikon="dusun",gyuk=34,satir=1,cevap="2. kule; küp, koninin sivri ucu üstünde duramaz.")
],[
  g(k,7,"Köprünün bir ayağı eksik. Hangi cisim gelmeli? Yaz.",gyuk=34,satir=1,cevap="Kare prizma"),
  g(k,6,"İki yapıda aynı parçalar kullanılmış mı? Neler değişmiş?",ikon="dusun",gyuk=34,alt=[isr("Parçalar aynı, diziliş farklı.","Parçalar farklı, diziliş aynı.")]),
  {"tip":"cizim","ikon":"grup","rozet":"Grup","yonerge":"Grubunuzla bloklardan bir yapı kurun. Yapınızı çizin ve kullandığınız cisimleri yazın.","yuk":46,"etiket":"Yapımızın adı: ..............   Kullandığımız cisimler: .............."}
],["Bir yapıdaki cisimleri söylerim.","Cisimlerle kendi yapımı kurarım.","Hangi cismin üstüne ne konursa durur, bilirim."],
"Öğrenci geometrik cisim modellerini bir araya getirerek yapı kurar; yapıdaki cisimleri ve sayılarını belirler.",["Geometrik cisim modelleri ya da tahta bloklar (her gruba bir set)"],
["1. görevde cisimleri sayarken yapının bölümlerini parmakla gösterin.","3. görevden önce koninin ucuna küp koymayı deneyin.","6. görevde grup yapısını sınıfa tanıtsın; diğer gruplar cisimleri saysın."],
"Yapıyı önce 3 parçayla sınırlayın; öğrenci modeli kopyalayarak başlasın.","Öğrenci yalnız 5 parça kullanarak en yüksek kuleyi tasarlasın ve nedenini açıklasın.",
"Öğrenci yapıdaki her parçanın adını doğru söylüyor mu? Dengeyi cisimlerin yüzeyleriyle ilişkilendiriyor mu?",bicim="grup")

k="MAT.2.3.3"
E(k,"03","Geometrik şekiller kullanarak modeller sentezleyebilme","Şekillerden Resimler",[
  g(k,5,"Kedi hangi şekillerden yapılmış? Say ve tabloya yaz.",gyuk=46,alt=[tablo(["Kare","Üçgen","Dikdörtgen","Daire"],[["?1","?2","?2","?2"]])]),
  g(k,8,"Evin çatısı eksik. Uygun şekli daire içine al.",ikon="isaretle",genislik="yarim",gyuk=42,cevap="Üçgen"),
  g(k,12,"Güneşte kaç üçgen, kaç daire var?",genislik="yarim",gyuk=42,alt=[kut(K("?8",on="Üçgen:"),K("?1",on="Daire:"),yan=True)])
],[
  g(k,10,"Soldaki şekil kartlarıyla hangi model yapılabilir? Daire içine al.",ikon="isaretle",gyuk=40,cevap="A modeli (2 kare, 3 üçgen, 1 daire)."),
  g(k,9,"Ece ile Kerem’in modellerinde ortak olan şekiller hangileri? Yaz.",gyuk=40,satir=1,cevap="Üçgen, daire ve dikdörtgen"),
  {"tip":"cizim","ikon":"ciz","yonerge":"Kare, üçgen, dikdörtgen ve daire kullanarak bir hayvan ya da taşıt çiz. Her şekli farklı renge boya.","yuk":56}
],["Bir modeldeki şekilleri sayarım.","Eksik şekli bulurum.","Şekillerle kendi modelimi tasarlarım."],
"Öğrenci kare, üçgen, dikdörtgen ve daire kullanarak model oluşturur; bir modelin hangi şekillerden yapıldığını belirler.",["Renkli kâğıttan kesilmiş şekiller (her öğrenciye bir set)","Yapıştırıcı"],
["Görevlerden önce şekil kartlarını dağıtın; öğrenciler masada model kursun.","3. görevde kartları elle sayarak kontrol ettirin.","6. görevde modelleri panoya asın."],
"Şekilleri kesip kâğıda yapıştırarak modeli kopyalamasını isteyin.","Öğrenci tangram parçalarıyla bir hayvan oluşturup kaç üçgen kullandığını söylesin.",
"Öğrenci kare ile dikdörtgeni ayırıyor mu? Şekilleri sayarken eksik ya da fazla sayıyor mu?")

k="MAT.2.3.4"
E(k,"04","Geometrik cisim ve şekillerin yön, konum veya büyüklükleri değiştiğinde biçimsel özelliklerinin değişmediğini yorumlayabilme","Döndür, Büyüt, Yine Aynı!",[
  g(k,1,"Üçgenlerin yönü değişmiş. Her birinin köşelerini say, kutulara yaz.",gyuk=34,alt=[kut(K("?3","?3","?3","?3"))]),
  g(k,4,"Şekilleri say. Yönleri ve büyüklükleri farklı olsa da hepsini say.",gyuk=46,alt=[tablo(["Üçgen","Kare","Dikdörtgen","Daire"],[["?4","?3","?3","?2"]])]),
  g(k,11,"Karelerin büyüklükleri farklı. Her birinde kaç köşe ve kenar var?",genislik="yarim",gyuk=30,alt=[kut(K("?4",on="Köşe:"),K("?4",on="Kenar:"),yan=True)]),
  g(k,9,"Bu cisimler aynı cisim mi? Doğru cümleyi işaretle.",ikon="isaretle",genislik="yarim",gyuk=30,alt=[isr("Hepsi küre; büyüklükleri farklı.","Büyük olan küre değildir.")])
],[
  g(k,6,"Kerem ters duran şekli gösteriyor. Sence bu şekil üçgen mi? Neden?",ikon="dusun",gyuk=40,balon=None,satir=2,cevap="Evet, üçgendir. Ters dönse de 3 kenarı ve 3 köşesi vardır."),
  g(k,13,"Soldaki şeklin döndürülmüş hâllerini daire içine al.",ikon="isaretle",gyuk=34,cevap="Döndürülmüş iki şekil; aynalanmış ve 5 kareli şekil değil."),
  {"tip":"dy","ikon":"isaretle","yonerge":"Doğru olanlara D, yanlış olanlara Y harfini daire içine al.","ifadeler":[
    {"ifade":"Yatırılan konserve kutusu yine silindirdir.","cevap":"D"},{"ifade":"Büyütülen kare dikdörtgen olur.","cevap":"Y"},
    {"ifade":"Ters çevrilen külah yine konidir.","cevap":"D"},{"ifade":"Döndürülen üçgenin köşe sayısı değişir.","cevap":"Y"}]},
  oyun("Döndür ve Söyle",["Bir öğrenci kartondan bir şekli farklı yönlere çevirsin.","Sınıf her seferinde şeklin adını ve köşe sayısını söylesin."])
],["Döndürülen şeklin adını söylerim.","Büyüyen ya da küçülen şeklin aynı kaldığını bilirim.","Yatırılan cismin adını değiştirmem."],
"Öğrenci şekil ve cisimlerin yönü, konumu ya da büyüklüğü değişse de kenar, köşe ve biçim özelliklerinin değişmediğini açıklar.",["Kartondan üçgen, kare, dikdörtgen","Konserve, külah gibi nesneler"],
["1. görevde gerçek bir üçgeni masada döndürün.","5. görevde öğrencilerin gerekçelerini “3 kenar, 3 köşe” sözcükleriyle söylemesini bekleyin.","D/Y görevinden sonra yanlış ifadelerin doğrusunu sözlü kurdurun."],
"Şekli eline alıp döndürerek kenarlarını parmakla saydırın.","Öğrenci döndürüldüğünde aynı görünen şekiller (kare, daire) ile farklı görünenleri (üçgen) karşılaştırsın.",
"Öğrenci “ters üçgen”i farklı bir şekil sanıyor mu? Kareyi 45° döndürünce “baklava” deyip ayrı şekil mi sayıyor?")

k="MAT.2.3.5"
E(k,"05","Standart olmayan sıvı ölçme araçları ile sıvı miktarını tahmin edebilme","Kaç Bardak Su?",[
  g(k,1,"Sürahideki su bardaklara dolduruldu. Sürahi kaç bardak su alıyor?",gyuk=36,alt=[kut(K("?4"))]),
  g(k,3,"Hangi kapta daha çok su var? Ece ve Kerem tartışıyor. Doğru cümleyi işaretle.",ikon="dusun",gyuk=40,alt=[isr("İki kapta da aynı miktar su var.","Uzun kapta daha çok su var.","Geniş kapta daha çok su var.")]),
  g(k,6,"Aynı sürahi büyük bardaklarla 4, küçük bardaklarla 8 bardak doldu. Neden farklı? Yaz.",ikon="dusun",gyuk=34,satir=1,cevap="Küçük bardak daha az su alır; bardak küçülünce sayı artar.")
],[
  g(k,8,"Kerem “Sürahi 3 bardak” diyor. Ölçmesinde ne yanlış?",ikon="dusun",gyuk=34,satir=1,cevap="Farklı büyüklükte bardaklar kullanmış; aynı bardakla ölçmeli."),
  g(k,9,"Kapları en az su alandan en çok su alana doğru sırala. Altlarına 1, 2, 3, 4 yaz.",gyuk=34,cevap="Fincan 1, şişe 2, sürahi 3, kova 4"),
  g(k,11,"Şişeye yaklaşık kaç bardak su sığar? Tahmin et.",ikon="dusun",genislik="yarim",gyuk=30,alt=[kut(K("?3"))]),
  {"tip":"tablo","ikon":"deney","rozet":"Grup","genislik":"yarim","yonerge":"Bir şişeyi bardakla doldurun.","satir_yuk":10,"baslik":["Tahminimiz","Ölçtüğümüz"],"satirlar":[[{"cevap":""},{"cevap":""}]],"cevap":"Gruba göre değişir."}
],["Sıvıyı bir bardakla ölçerim.","Kap biçiminin beni yanıltabileceğini bilirim.","Ölçmeden önce tahmin ederim."],
"Öğrenci bardak, kupa gibi standart olmayan araçlarla sıvı miktarını ölçer ve tahmin eder; aynı birimin kullanılması gerektiğini fark eder.",["Pet şişe, sürahi, aynı boyda bardaklar, su, leğen"],
["Deneyi leğen üzerinde yapın; su dökülebilir.","2. görevde iki farklı kaba aynı bardak sayısıyla su doldurarak gösterin.","7. görevde gruplar tahminlerini önce yazsın, sonra ölçsün."],
"Önce gerçek bardak ve sürahiyle sayarak doldurma yapın.","Öğrenci iki farklı bardakla aynı şişeyi ölçüp sonuçları karşılaştırsın.",
"Öğrenci suyun yüksekliğine mi, kap ölçüsüne mi bakıyor? Ölçerken aynı bardağı kullanmanın önemini söylüyor mu?",bicim="grup")

k="MAT.2.1.1"
E(k,"06","100’e kadar olan niceliklerin büyüklüklerini temsil etmede sayıların sembolik temsillerinden yararlanabilme","Onluklar ve Birlikler",[
  g(k,1,"Blokları say. Kaç onluk, kaç birlik var? Sayıyı yaz.",gyuk=34,alt=[kut(K("?4",on="Onluk:"),K("?7",on="Birlik:"),K("?47",on="Sayı:"),yan=True)]),
  g(k,5,"Tezgâhta kaç yumurta var? Yaz.",genislik="yarim",gyuk=34,alt=[kut(K("?54"))]),
  g(k,7,"Abaküsteki sayıyı yaz.",genislik="yarim",gyuk=34,alt=[kut(K("?72"))]),
  g(k,3,"Tablodaki boş kutulara yaz.",gyuk=30,cevap="47, 52, 59"),
  g(k,6,"Her blok modelini doğru kartla eşleştir. Çizgiyle birleştir.",ikon="eslestir",gyuk=36,cevap="3 onluk 5 birlik → 35; 5 onluk 3 birlik → 53; 5 onluk → 50")
],[
  g(k,9,"Kerem blokları “412” diye yazmış. Doğrusu kaç? Yaz ve açıkla.",ikon="dusun",gyuk=34,alt=[kut(K("?52",on="Doğrusu:"))],satir=1,cevap="12 birlik = 1 onluk 2 birlik; toplam 5 onluk 2 birlik = 52."),
  g(k,10,"Kartlardan iki tanesini kullanarak iki basamaklı sayılar yaz.",gyuk=26,alt=[kut(K("?85",on="En büyük:"),K("?30",on="En küçük:"),yan=True)],cevap="En büyük 85, en küçük 30 (0 başa gelmez)."),
  g(k,14,"10 onluk çubuk kaç eder? Yaz.",genislik="yarim",gyuk=30,alt=[kut(K("?100"))]),
  {"tip":"cizim","ikon":"ciz","genislik":"yarim","yonerge":"36 sayısını onluk çubuk ve birlik küplerle çiz.","yuk":44,"cevap":"3 onluk çubuk, 6 birlik küp"}
],["Onlukları ve birlikleri sayıp sayıyı yazarım.","100’e kadar sayıları farklı biçimlerde gösteririm.","Bir sayının kaç onluk kaç birlik olduğunu söylerim."],
"Öğrenci 100’e kadar çoklukları onluk ve birlik gruplarıyla gösterir, sayıyı rakamla yazar; blok, abaküs ve tablo temsillerini kullanır.",["Onluk-birlik blokları ya da demetlenmiş çubuklar","Abaküs"],
["1. görevde önce onlukları, sonra birlikleri saydırın.","6. görevde 10 birlik = 1 onluk değişimini bloklarla yaptırın.","7. görevde 0’ın başa gelemeyeceğini tartışın."],
"Çubukları 10’arlı demetleyerek somut çalışın; 50’ye kadar sayılarla başlayın.","Öğrenci 4 rakam kartıyla yazılabilecek bütün iki basamaklı sayıları bulsun.",
"Öğrenci 12 birliği onluğa çevirebiliyor mu? Onlar ve birler basamağını karıştırıyor mu (27-72)?")

k="MAT.2.1.2"
E(k,"07","İki basamaklı sayıları çözümleyebilme","Sayıları Parçalıyorum",[
  g(k,1,"Bloklara bak. Basamak tablosunu doldur.",gyuk=36,alt=[tablo(["Onlar","Birler","Sayı"],[["?5","?8","?58"]])]),
  g(k,3,"64 sayısı iki karta ayrıldı. Boşlukları doldur.",gyuk=30,alt=[kut(K("64","=","?60","+","?4"))]),
  g(k,4,"Abaküslerdeki sayıları yaz.",gyuk=30,alt=[kut(K("?46","?64","?40"))]),
  g(k,8,"77 sayısındaki iki 7 aynı değerde mi? Kutulara basamak değerlerini yaz.",ikon="dusun",gyuk=28,alt=[kut(K("?70",on="Mavi 7:"),K("?7",on="Kırmızı 7:"),yan=True)])
],[
  g(k,2,"İki panelde de aynı sayı mı var? Say ve yaz.",ikon="dusun",gyuk=36,alt=[kut(K("?46",on="1. panel:"),K("?46",on="2. panel:"),yan=True)],cevap="İkisi de 46; 3 onluk 16 birlik = 4 onluk 6 birlik."),
  g(k,6,"Ayşe “215” yazmış. Doğrusu kaç? Nerede yanıldı?",gyuk=30,alt=[kut(K("?35",on="Doğrusu:"))],satir=1,cevap="15 birlik 1 onluk 5 birliktir; 3 onluk 5 birlik = 35."),
  tablo(["Sayı","Onlar","Birler","Çözümleme"],[["63","?6","?3","?60 + 3"],["?29","2","9","?20 + 9"],["?80","?8","?0","80 + 0"]],yuk=10,ikon="yaz",yonerge="Tabloyu doldur."),
  oyun("Sayı Avı",["Öğretmen “4 onluk 7 birlik!” desin.","İkililer sayıyı bloklarla kurup yazsın.","İlk doğru yazan ikili yeni sayıyı söylesin."],ikili=True)
],["Bir sayının onlar ve birler basamağını söylerim.","Sayıyı onluk ve birlik olarak parçalarım.","Bir rakamın basamağa göre değerini bilirim."],
"Öğrenci iki basamaklı sayıları onlar ve birler basamağına ayırır, rakamların basamak değerini belirler, sayıyı farklı biçimlerde çözümler.",["Onluk-birlik blokları","Abaküs"],
["2. görevde ok kartlarını (60 ve 4) üst üste koyarak gösterin.","4. görevde aynı rakamın farklı değerini renklerle vurgulayın.","5. görevde 1 onluğu 10 birliğe bozarak gösterin."],
"Basamak tablosunu bloklarla birlikte kullanın; önce 50’ye kadar sayılarla çalışın.","Öğrenci 46 sayısını kaç farklı onluk-birlik biçiminde gösterebileceğini bulsun.",
"Öğrenci basamak değeri ile rakamı karıştırıyor mu (77’deki ilk 7’ye “7” diyor mu)? 10’dan büyük birliği onluğa dönüştürebiliyor mu?")
print("ok")
