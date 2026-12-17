exec(open("/mnt/project-files/ilkokul_etkinlik/_betik/mat1_a.py").read().split("# ---------- MAT.1.3.1")[0])
O=lambda amac,mat,uyg,destek,zengin,olcme:{"amac":amac,"materyal":mat,"uygulama":[T1]+uyg,"farklilastirma":{"destek":destek,"zengin":zengin},"olcme":olcme}
def oyun(ad,adim,ikili=False): return {"tip":"adimlar","ikon":"grup","yonerge":("İkili" if ikili else "Sınıfça")+f" oynayalım: <u>{ad}</u>","adimlar":adim}
def E(k,no,kaz,bas,s1,s2,oz,og): kaydet({"ders_kod":"matematik","sinif":1,"kod":k,"no":no,"bicim":"bireysel","sure":"2 ders saati","kazanim":kaz,"baslik":bas,"sayfalar":[s1,s2],"oz_degerlendirme":oz,"ogretmen":og})

k="MAT.1.1.3"
E(k,"05","Nesnelerin sıra sayısını gösterebilme","Kaçıncı Sıradayım?",[
  g(k,1,"Yarışa bak. Birinci gelen çocuğu sarıya, sonuncu gelen çocuğu maviye boya.",gyuk=48,cevap="Ayşe birinci (sarı), Ece sonuncu (mavi)."),
  g(k,3,"Lokomotiften başlayarak say. Üçüncü vagona X koy. Birinci vagonu daire içine al.",ikon="isaretle",gyuk=36,cevap="Lokomotiften: 1. kırmızı (daire), 2. mavi, 3. sarı (X)."),
  g(k,5,"Apartmanın katlarını alttan say. Kedi kaçıncı katta? O kadar daire boya.",genislik="yarim",gyuk=52,alt=[kut(K("○","○","○","○","○"))],cevap="3. kat; 3 daire boyanır."),
  g(k,7,"Kürsüye bak. Birinci olanı daire içine al, üçüncü olanı boya.",genislik="yarim",gyuk=44,cevap="Kerem birinci (en yüksek), Yusuf üçüncü (en alçak).")
],[
  g(k,4,"Kitapları soldan say. Beşinci kitabı boya. Şimdi sağdan say. Yıldızlı kitap sağdan kaçıncı? Kutuya yaz.",ikon="yaz",gyuk=40,alt=[kut(K("?3",on="Sağdan:"))],cevap="Soldan 5. turuncu kitap; sağdan 3."),
  g(k,11,"Tavuğun arkasındaki civcivleri say. Büyük civciv kaçıncı? Kutuya yaz.",ikon="yaz",genislik="yarim",gyuk=34,alt=[kut(K("?4"))]),
  g(k,8,"Merdiveni alttan say. Ece kaçıncı basamakta? Kerem kaçıncı basamakta?",ikon="yaz",genislik="yarim",gyuk=34,alt=[kut(K("?4",on="Ece:"),K("?2",on="Kerem:"),yan=True)]),
  oyun("Sıraya Gir",["5 çocuk tahtanın önünde sıraya girsin.","Öğretmen “Üçüncü çocuk el sallasın!” gibi yönergeler versin.","Sonra sıra ters çevrilsin; aynı çocuk şimdi kaçıncı, sınıf söylesin."])
],["Birinci, ikinci, üçüncü diye sıralayabilirim.","Sırayı hangi uçtan saydığımı bilirim.","Sıradaki yeri doğru gösterebilirim."],
O("Öğrenci nesnelerin sırasını birinci, ikinci, üçüncü… diye belirtir; saymaya hangi uçtan başladığının sırayı değiştirdiğini fark eder.",["Boya kalemleri"],
 ["2. görevde saymaya lokomotiften başlandığını vurgulayın.","5. görevde aynı kitabın soldan ve sağdan farklı sırada olduğunu tartışın.","Oyunda sıra ters çevrildiğinde neyin değiştiğini sorun."],
 "Gerçek nesneleri (5 kalem) masaya dizip ilk-son kavramıyla başlayın.","Öğrenci 7 kişilik sırada ortadaki kişinin kaçıncı olduğunu bulsun.","Öğrenci sıra sayısıyla sayma sayısını karıştırıyor mu? Sayma yönünü dikkate alıyor mu?"))

k="MAT.1.1.4"
E(k,"06","İki niceliğin büyüklüğünü “çok”, “daha çok”, “az”, “daha az” veya “eşit” terimleriyle karşılaştırabilme","Hangisi Daha Çok?",[
  g(k,1,"İki tabaktaki elmaları say, kutulara yaz. Daha çok elma olan tabağı daire içine al.",ikon="yaz",gyuk=36,alt=[kut(K("?5",on="Sol:"),K("?8",on="Sağ:"),yan=True)],cevap="5 ve 8; sağdaki tabak daha çok."),
  g(k,3,"Her bardağa bir kaşık düşüyor mu? Kaşığı olmayan bardakları boya.",genislik="yarim",gyuk=34,cevap="2 bardağın kaşığı yok; bardaklar daha çok."),
  g(k,6,"Daha az serçe olan dalı daire içine al.",ikon="isaretle",genislik="yarim",gyuk=34,cevap="Soldaki dal (3 serçe)."),
  g(k,2,"Kavanozlardaki bilyeleri say. Kutulara yaz. İkisi eşit mi?",ikon="yaz",gyuk=36,alt=[kut(K("?12",on="Sol:"),K("?12",on="Sağ:"),yan=True),{"tip":"isaretle","secenekler":[{"metin":"Eşit","dogru":True},{"metin":"Eşit değil"}]}],cevap="12 ve 12; eşit.")
],[
  g(k,8,"Yıldızlar çok yer kaplıyor ama hangisi daha çok? Say ve kutulara yaz.",ikon="dusun",gyuk=36,alt=[kut(K("?9",on="Sol:"),K("?11",on="Sağ:"),yan=True)],cevap="9 < 11; sağdaki daha çok (büyük ya da yayılmış olmak sayıyı değiştirmez)."),
  g(k,14,"İki taraf eşit olsun. Boş yerlere saksı çiz. Kaç saksı çizdin?",ikon="ciz",genislik="yarim",gyuk=34,alt=[kut(K("?2"))]),
  g(k,11,"En çok kalemi olan kutuyu maviye, en az kalemi olanı kırmızıya boya.",genislik="yarim",gyuk=34,cevap="7 kalemli en çok (mavi), 2 kalemli en az (kırmızı)."),
  oyun("Kim Daha Çok?",["Her çocuk avucuna biraz fasulye alsın.","Fasulyeleri birebir yan yana dizin.","Kimin fasulyesi açıkta kaldıysa o daha çok; eşitse “eşit” deyin."],ikili=True)
],["Daha çok ve daha az olanı bulurum.","Eşit olanları söylerim.","Büyük görünmenin daha çok olmak demek olmadığını bilirim."],
O("Öğrenci iki çokluğu sayarak ya da birebir eşleyerek karşılaştırır, sonucu çok, daha çok, az, daha az ve eşit sözcükleriyle söyler.",["Boya kalemleri","Fasulye (her ikiliye bir avuç)"],
 ["2. görevde birebir eşleme yapılır, sayı gerekmez; kaşıkla bardağı çizgiyle bağlatın.","5. görevde “yıldızlar büyük, o zaman çok mu?” sorusunu tartışın.","6. görevde eşitlemek için kaç tane eklenmesi gerektiğini sorun."],
 "Karşılaştırmayı gerçek nesnelerle ve 5’e kadar sayılarla yapın.","Öğrenci “daha çok” ile “daha az” arasındaki farkı bulup söylesin (8 ile 5 arasında 3 fark).","Öğrenci nesnenin boyutuna mı, sayısına mı bakıyor? “Eşit” sözcüğünü doğru kullanıyor mu?"))

k="MAT.1.1.6"
E(k,"07","Artan veya azalan sayı ve şekil örüntülerini çözümleyebilme","Örüntü Avcısı",[
  g(k,1,"Boncukların kuralını bul. Boş yere gelecek boncuğu boya.",gyuk=26,cevap="Mavi (kırmızı-mavi tekrar ediyor)."),
  g(k,2,"Şekillerin kuralını bul. Boş yere gelecek şekli çiz.",ikon="ciz",gyuk=26,cevap="Kare (daire-kare-üçgen)."),
  g(k,3,"Kuleler büyüyor. Beşinci kuleyi çiz. Kaç küp olacak?",ikon="ciz",gyuk=40,alt=[kut(K("?5"))],cevap="Her adımda 1 küp artıyor; 5 küp."),
  g(k,4,"Sayılar azalıyor. Boş karta gelecek sayıyı yaz.",ikon="yaz",genislik="yarim",gyuk=26,cevap="3 (ikişer azalıyor)."),
  g(k,8,"Çiçeklerin kuralını bul. Boş saksıya gelecek çiçeği boya.",genislik="yarim",gyuk=30,cevap="Sarı (pembe-pembe-sarı).")
],[
  g(k,7,"Kavanozlardaki bilyeler azalıyor. Son kavanoza kaç bilye gelir? Kutuya yaz.",ikon="yaz",gyuk=36,alt=[kut(K("10","8","6","4","?2",ok=True))],cevap="2 (ikişer azalıyor)."),
  g(k,10,"Bu örüntüde bir hata var. Hatalı şekli daire içine al.",ikon="isaretle",gyuk=26,cevap="5. şekil (ay yerine yıldız olmalı)."),
  {"tip":"cizim","ikon":"boya","yonerge":"Kendi boncuk örüntünü yap: İki renk seç, en az 8 boncuk çiz ve boya.","yuk":32},
  oyun("Alkış Örüntüsü",["Öğretmen bir ritim yapsın: alkış, dizine vur, alkış, dizine vur…","Sınıf ritmi sürdürsün.","Sonra bir öğrenci yeni bir ritim kursun, sınıf devam ettirsin."])
],["Örüntünün kuralını bulurum.","Sıradaki şekli ya da sayıyı söylerim.","Kendi örüntümü yaparım."],
O("Öğrenci tekrarlayan, artan ve azalan örüntülerin kuralını bulur, örüntüyü sürdürür ve hatalı ögeyi belirler.",["Boya kalemleri"],
 ["Her görevde önce kuralı sesli söyletin (“kırmızı, mavi, kırmızı, mavi…”).","3. görevde her adımda kaç küp eklendiğini parmakla gösterin.","8. görevde örüntüleri ikili olarak değiştirip arkadaşın kuralını buldurun."],
 "Örüntüyü gerçek boncuk ya da küplerle kurdurun; iki ögeli (AB) örüntülerle başlayın.","Öğrenci AAB ya da ABC türünde örüntü kurup arkadaşına sürdürtsün.","Öğrenci kuralı söyleyebiliyor mu, yoksa yalnız son ögeye mi bakıyor? Azalan örüntüde yönü karıştırıyor mu?"))

k="MAT.1.1.7"
E(k,"08","Verilen bir çokluktaki ilişkilerden yararlanarak 20’ye kadar (20 dâhil) olan nesnelerin sayısını tahmin edebilme","Tahmin Ustası",[
  g(k,2,"Çemberin içinde 5 elma var. Ağaçta kaç elma olabilir? Önce tahmin et, sonra say.",ikon="dusun",gyuk=46,alt=[kut(K("?",on="Tahminim:"),K("?17",on="Saydım:"),yan=True)],cevap="Tahmin 15-20 arası kabul; sayılan 17."),
  g(k,1,"Soldaki kavanozda 5 bilye var. Sağdaki kavanozda yaklaşık kaç bilye var? Daire içine al.",ikon="isaretle",gyuk=34,alt=[kut(K("5","15","50"))],cevap="15 (3 kat yükseklik)."),
  g(k,3,"Çevrili kurabiyeler 4 tane. Tabakta kaç kurabiye olabilir? Tahmin et, sonra say.",ikon="dusun",genislik="yarim",gyuk=34,alt=[kut(K("?",on="Tahmin:")),kut(K("?12",on="Sayı:"))],cevap="Tahmin 10-14 arası; sayı 12."),
  g(k,5,"Soldaki sepette 10 elma var. Sağdaki sepette yaklaşık kaç elma var?",ikon="dusun",genislik="yarim",gyuk=34,alt=[kut(K("?5"))],cevap="Yaklaşık 5 (yarısı dolu).")
],[
  g(k,13,"Bir avuç fındık 6 tane. Kâsede yaklaşık kaç fındık var? Daire içine al.",ikon="isaretle",gyuk=34,alt=[kut(K("6","18","40"))],cevap="18 (yaklaşık 3 avuç)."),
  g(k,8,"Balıkları sayma! Önce tahmin et, kutuya yaz. Sonra sayıp kontrol et.",ikon="dusun",gyuk=36,alt=[kut(K("?",on="Tahminim:"),K("?14",on="Saydım:"),yan=True)],cevap="Sayılan 14; 10-18 arası tahmin iyidir."),
  {"tip":"tablo","ikon":"grup","rozet":"İkili","yonerge":"Sınıftaki nesneleri tahmin et, sonra say. Tabloyu doldur.","satir_yuk":11,"baslik":["Ne sayıyoruz?","Tahminim","Saydım"],
   "satirlar":[["Penceredeki camlar",{"cevap":""},{"cevap":""}],["Kalem kutumdaki kalemler",{"cevap":""},{"cevap":""}],["Sıramızdaki defterler",{"cevap":""},{"cevap":""}]],"cevap":"Sınıfa göre değişir; tahmin ile sayı arasındaki farkı konuşun."}
],["Bir öbeği kullanarak tahmin ederim.","Tahminimi sayarak kontrol ederim.","Tahminim saydığıma yakın olur."],
O("Öğrenci verilen bir öbeği (5 elma, 1 avuç) ölçü alarak 20’ye kadar çoklukları tahmin eder, tahminini sayarak kontrol eder.",["Fındık ya da fasulye, bir kâse"],
 ["Tahminden önce saymayı engelleyin; 5 saniye bakıp kutuya yazsınlar.","1. görevde “5 elmalık öbek ağaçta kaç kez sığar?” diye sorun.","Tahmin ile sayı yakınsa övün; tahminin tam doğru olması gerekmez."],
 "Öbek büyüklüğünü 2-3 tutun; somut nesneyle önce öbek oluşturup sonra tahmin ettirin.","Öğrenci kâsedeki fındıkları avuçla ölçüp tahminini test etsin.","Öğrenci tahminde öbeği kullanıyor mu, yoksa rastgele sayı mı söylüyor?"))

k="MAT.1.1.8"
E(k,"09","Standart olmayan uygun ölçme araçları ile nesnelerin uzunluğunu ve tartacağı kütlenin ölçüm sonuçlarını tahmin edebilme","Ölçüyorum, Tartıyorum",[
  g(k,2,"Kalemin altına ataçlar dizilmiş. Kalem kaç ataç uzunluğunda?",ikon="yaz",gyuk=28,alt=[kut(K("?4"))]),
  g(k,4,"Hangi ölçme doğru yapılmış? Doğru olanı daire içine al.",ikon="isaretle",gyuk=34,cevap="Ataçların kalemin ucundan başlayıp aralıksız dizildiği ölçme."),
  g(k,10,"Defterin kenarlarını silgiyle ölçmüşler. Kutulara yaz.",ikon="yaz",genislik="yarim",gyuk=36,alt=[kut(K("?3",on="Kısa kenar:")),kut(K("?4",on="Uzun kenar:"))]),
  g(k,8,"Kerem halıyı adımlarıyla ölçüyor. Halı kaç adım?",ikon="yaz",genislik="yarim",gyuk=36,alt=[kut(K("?6"))])
],[
  g(k,6,"Terazinin hangi tarafı daha ağır? Ağır olanı boya.",genislik="yarim",gyuk=34,cevap="Aşağı inen kefedeki futbol topu."),
  g(k,5,"Terazi dengede. Bir elma kaç küp ağırlığında?",ikon="yaz",genislik="yarim",gyuk=34,alt=[kut(K("?3"))]),
  g(k,13,"Terazilere bak. En ağır olanı daire içine al.",ikon="dusun",gyuk=34,cevap="Koli (top < kitap < koli)."),
  {"tip":"tablo","ikon":"grup","rozet":"İkili","yonerge":"Önce tahmin et, sonra karışınla ölç.","satir_yuk":11,"baslik":["Ne ölçüyoruz?","Tahminim (karış)","Ölçtüm (karış)"],
   "satirlar":[["Sıramın uzunluğu",{"cevap":""},{"cevap":""}],["Defterimin uzunluğu",{"cevap":""},{"cevap":""}]],"cevap":"Sonuçlar elin büyüklüğüne göre değişir; farkı konuşun."}
],["Bir nesneyi ataç, silgi ya da karışla ölçerim.","Ölçerken boşluk bırakmam.","Terazide ağır olanı bulurum."],
O("Öğrenci ataç, silgi, karış ve adım gibi standart olmayan birimlerle uzunluk ölçer; eşit kollu terazide ağır-hafif karşılaştırması yapar, ölçüm sonucunu tahmin eder.",["Ataç, silgi","Varsa eşit kollu terazi ve küp"],
 ["2. görevde iki ölçme arasındaki farkı (başlangıç noktası, boşluk) bulmalarını isteyin.","8. görevde aynı sıranın farklı karış sayısıyla ölçülmesinin nedenini tartışın.","Terazi görevlerinden önce sınıfta gerçek terazi ile deneme yapın."],
 "Ölçmeyi önce kalem ve ataçla somut olarak yaptırın.","Öğrenci bir nesneyi iki farklı birimle ölçüp hangi birimle daha çok sayı çıktığını açıklasın.","Öğrenci ölçmeye uçtan başlıyor mu, birimleri arada boşluk bırakmadan diziyor mu? Terazide aşağı inen kefeyi ağır kabul ediyor mu?"))
print("ok")
