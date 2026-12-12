import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak_hat2")
from h import *
OKU="Yönergeleri siz okuyun; öğrenci resme bakarak cevaplar."
E=[]
E.append(dict(sinif=1,kod="T.D.1.1",no="04",kazanim="Dinlemeyi/izlemeyi yönetebilme",baslik="Kulağım da Gözüm de Sende",
sayfalar=[[
 G("Öğretmen kitap okuyor. Onu dinlemeyen çocukları daire içine al.",T(1,"T.D.1.1",1),ikon="gozle",gyuk=58,cevap="Birbirine dönüp konuşan iki çocuk (Kerem ve Yusuf)"),
 G("Dede masal anlatıyor. Ayşe hangi resimde daha iyi dinler? Altına ✓ koy.",T(1,"T.D.1.1",2),ikon="isaretle",gyuk=40,genislik="yarim",
   alt=[ISA("Televizyon açıkken","Televizyon kapalıyken",dogru=1)],cevap="Televizyon kapalıyken (2. resim)"),
 G("Yusuf annesini hangi resimde doğru dinliyor? Altına ✓ koy.",T(1,"T.D.1.1",3),ikon="isaretle",gyuk=40,genislik="yarim",
   alt=[ISA("1. resim","2. resim",dogru=0)],cevap="1. resim: annesine bakıyor"),
 G("Resimleri soldan sağa 1, 2, 3, 4 diye say. Doğru dinleyenlerin numarasını yeşil kutuya, dinlemeyenlerinkini kırmızı kutuya yaz.",T(1,"T.D.1.1",4),ikon="gozle",gyuk=54,
   alt=[SIN("",[("Doğru dinliyor","1, 3"),("Dinlemiyor","2, 4")],yuk=14)],cevap="Doğru dinliyor: 1, 3 · Dinlemiyor: 2, 4"),
],[
 CIZ("Kendini öğretmenini dinlerken çiz. Gözlerin nereye bakıyor?",44,genislik="yarim",cevap="Öğrenciye özgü: yüzü ve gözleri öğretmene dönük."),
 G("Dinlemeye en uygun yer hangisi? ✓ koy.",T(2,"T.D.2.1",15),ikon="isaretle",gyuk=44,genislik="yarim",cevap="Kütüphane (sessiz yer)"),
 ADIM("Sessizlik oyunu",["Gözlerini kapat. Bir dakika hiç konuşma.","Duyduğun sesleri aklında tut: kuş, araba, kapı…","Gözlerini aç. Kaç ses duyduğunu parmaklarınla göster.","Duyduğun bir sesi arkadaşına söyle."],ikon="dinle",rozet="Oyun",cevap="Gözlem: dikkatini sese yöneltir, duyduklarını söyler."),
 ADIM("Ailemle dinleme saati",["Akşam ailenden biri sana bir masal okusun.","Televizyon ve telefon kapalı olsun.","Masalın en sevdiğin yerini yarın sınıfta anlat."],rozet="Ailemle",cevap="Gözlem: ertesi gün masaldan bir bölüm anlatır."),
]],
oz_degerlendirme=["Dinlerken konuşana bakıyorum.","Dinlerken sessiz oluyorum.","Gürültülü yerde dinlemenin zor olduğunu biliyorum."],
ogretmen=dict(amac="Öğrenci dinlerken konuşana yönelir, sessiz kalır ve dinlemeye uygun ortamı seçer.",
 materyal=["Boya kalemleri (yeşil ve kırmızı)"],
 uygulama=[OKU,"1. görevden önce sınıfa kısa bir masal okuyun; sonra resimdeki çocuklarla kendilerini karşılaştırsınlar.","4. görevde Ayşe’nin parmak kaldırmasının doğru davranış olduğunu konuşun: söz istemek dinlemenin parçasıdır.","6. görevde resimler park, kütüphane, sokak ve sahne; neden kütüphane olduğunu sorun.","7. görevi gün içinde dikkat dağıldığında tekrar oynayabilirsiniz."],
 farklilastirma=dict(destek="4. görevde numara yerine resmi yeşil ya da kırmızı ile çerçevelemesini isteyin.",zengin="Sınıf için 3 maddelik bir “İyi dinleyici” kuralı resmi tasarlasın."),
 olcme="Dinlerken bakış yönü konuşana dönük mü? Doğru ve yanlış dinleme davranışını gerekçesiyle ayırıyor mu? Gürültülü ortamı fark ediyor mu?")))
E.append(dict(sinif=1,kod="T.D.1.4",no="05",kazanim="Dinleme/izleme sürecini değerlendirebilme",baslik="Kırmızı Balon",
sayfalar=[[
 G("“Kırmızı Balon” hikâyesini dinle. Resimleri sıraya koy. Altlarına 1, 2, 3 yaz.",T(1,"T.D.1.4",1),ikon="dinle",gyuk=46,cevap="1. resim: 3 · 2. resim: 1 · 3. resim: 2"),
 G("Hikâyede kimler vardı? Altlarına ✓ koy.",T(1,"T.D.1.4",2),ikon="isaretle",gyuk=38,genislik="yarim",cevap="Yusuf ve dedesi (1. ve 2. resim)"),
 G("Hikâye nerede geçti? Altına ✓ koy.",T(1,"T.D.1.4",3),ikon="isaretle",gyuk=38,genislik="yarim",cevap="Park (1. resim)"),
 G("Balon uçunca Yusuf nasıl hissetti? O yüzü boya.",T(1,"T.D.1.4",4),ikon="boya",gyuk=36,genislik="yarim",cevap="Üzgün yüz"),
 G("Dedesi yeni balon alınca Yusuf nasıl hissetti? O yüzü daire içine al.",T(1,"T.D.1.4",4),ikon="gozle",gyuk=36,genislik="yarim",cevap="Mutlu yüz"),
],[
 {"tip":"isaretle","ikon":"dusun","yonerge":"Dinlerken neler yaptım? Bana uyanlara ✓ koy.","secenekler":[{"metin":"Öğretmenime baktım."},{"metin":"Sessiz oldum."},{"metin":"Arkadaşımla konuştum."},{"metin":"Anlamadığım yeri sordum."}],"cevap":"Öğrenciye özgü (1, 2 ve 4. maddeler beklenen davranış)."},
 CIZ("Hikâyenin en sevdiğin yerini çiz.",48,genislik="yarim",cevap="Öğrenciye özgü"),
 CIZ("Hikâyeye yeni bir son bul. Çiz.",48,genislik="yarim",cevap="Öğrenciye özgü (ör. balon bir ağaca takılır, Yusuf’a geri gelir)"),
 ADIM("Hikâyeyi arkadaşına anlat",["Hikâyeyi arkadaşına baştan sona anlat.","Arkadaşın unuttuğun bir yer varsa söylesin.","Sonra yer değiştirin."],rozet="İkili",cevap="Gözlem: olayları sırasıyla anlatır; eksikleri fark eder."),
]],
oz_degerlendirme=["Hikâyeyi sırasıyla anlatabiliyorum.","Kişilerin duygularını söyleyebiliyorum.","Dinlerken nasıl davrandığımı biliyorum."],
ogretmen=dict(amac="Öğrenci dinlediği hikâyeyi kişi, yer, olay sırası ve duygular yönünden değerlendirir; kendi dinleme davranışını gözden geçirir.",
 materyal=["Boya kalemleri","Varsa kırmızı bir balon (giriş için)"],
 uygulama=[OKU,"Dinleme metni: “Yusuf parkta kırmızı balonuyla yürüyordu. Birden güçlü bir rüzgâr esti. Balon Yusuf’un elinden kaçıp gökyüzüne uçtu. Yusuf çok üzüldü. Dedesi onu gördü. Hemen yeni bir balon aldı. Yusuf dedesine sarıldı, çok sevindi.”","Metni bir kez okuyun, 1-5. görevleri yaptırın. Sonra metni yeniden okuyup cevapları birlikte kontrol edin.","2. görevdeki dört kişiden yalnız Yusuf ve dedesi hikâyede var.","6. görev bir öz değerlendirmedir; doğru-yanlış puanı vermeyin, konuşarak farkındalık kazandırın."],
 farklilastirma=dict(destek="1. görevde yalnız ilk resmi buldurun. Duygu görevlerinde yüz ifadesini aynada canlandırın.",zengin="Hikâyeyi dedenin gözünden anlatsın."),
 olcme="Olay sırasını doğru kuruyor mu? Kişilerin duygusunu olayla ilişkilendiriyor mu? Kendi dinleme davranışını dürüstçe değerlendiriyor mu?")))
E.append(dict(sinif=1,kod="T.K.1.2",no="06",kazanim="Konuşmalarında içerik oluşturabilme",baslik="Anlatacaklarım Var",
sayfalar=[[
 G("Çiftlik resmine bak. Gördüklerini arkadaşına anlat. Sonra soruyu cevapla: Resimde hangisi yok?",T(1,"T.K.1.2",1),ikon="konus",gyuk=56,
   alt=[ISA("İnek","Koyun","At","Tavuk",dogru=2)],cevap="At"),
 G("Kerem’in hafta sonu karışmış. Resimlerin altına 1, 2, 3 yaz. Sonra hikâyeyi anlat.",T(1,"T.K.1.2",2),ikon="yaz",gyuk=42,cevap="1. resim: 2 · 2. resim: 1 · 3. resim: 3 (önce sepet hazırlanır, sonra ormanda piknik, gece eve dönüş)"),
 G("Ayşe oyuncağını sınıfa tanıtıyor. Sen de en sevdiğin oyuncağı çiz. Adını, rengini, nasıl oynandığını anlat.",T(1,"T.K.1.2",3),ikon="konus",gyuk=40,genislik="yarim",cevap="Öğrenciye özgü"),
 CIZ("",62,genislik="yarim",yonerge="Oyuncağımın resmi",etiket="En sevdiğim oyuncak",ikon="ciz"),
],[
 G("Bir kart seç. Daire içine al. O konuda arkadaşlarına iki üç cümle söyle.",T(1,"T.K.1.2",4),ikon="konus",gyuk=40,cevap="Öğrenciye özgü (uçurtma, doğum günü, kedi ya da bisiklet hakkında)"),
 ADIM("Gizemli torba",["Öğretmenin torbaya bir nesne koyar.","Sırası gelen elini sokar, nesneyi görmeden yoklar.","Nesnenin şeklini ve neye benzediğini anlatır.","Sınıf tahmin eder, sonra nesne çıkarılır."],rozet="Grup",cevap="Gözlem: nesneyi betimleyen sözcükler kullanır (yuvarlak, yumuşak, büyük…)."),
 CIZ("Ailenle bir gününü konuş. O gün en çok güldüğün anı çiz. Yarın sınıfta anlat.",44,ikon="grup",rozet="Ailemle",etiket="En çok güldüğüm an"),
]],
oz_degerlendirme=["Resimde gördüklerimi anlatabiliyorum.","Olayları sırayla anlatıyorum.","Bir konu hakkında birkaç cümle söyleyebiliyorum."],
ogretmen=dict(amac="Öğrenci resim, nesne ve yaşantılardan yola çıkarak kısa, sıralı ve anlamlı konuşmalar yapar.",
 materyal=["Boya kalemleri","Bez torba ve tanıdık nesneler (silgi, top, kaşık, yumuşak oyuncak)"],
 uygulama=[OKU,"1. görevde önce sorular sorun: “Neler var? Kaç çocuk var? Hayvanlar ne yapıyor?”","2. görevde “önce, sonra, en sonunda” sözcüklerini kullanarak anlatmalarını isteyin.","3. görevde oyuncak tanıtımı için ipucu verin: adı, rengi, kimden aldığı, nasıl oynandığı.","5. görev grup halinde: her öğrenciye bir dakika konuşma süresi verin."],
 farklilastirma=dict(destek="Soru sorarak konuşmayı başlatın (“Kedin var mı? Rengi ne?”). Tek sözcüklü cevapları cümleye tamamlayın.",zengin="Seçtiği karttan küçük bir hikâye uydursun."),
 olcme="Konuşması konuyla ilgili mi? Olayları sıralı anlatıyor mu? Betimleme sözcükleri kullanıyor mu? Kısa da olsa tam cümle kuruyor mu?")))
E.append(dict(sinif=1,kod="T.K.1.3",no="07",kazanim="Konuşma kurallarını uygulayabilme",baslik="Konuşurken Kurallarım",
sayfalar=[[
 G("Öğretmen soru sordu. Kurala uymayan çocuğu daire içine al.",T(1,"T.K.1.3",1),ikon="gozle",gyuk=50,genislik="yarim",cevap="Söz almadan konuşan Kerem"),
 G("Hangi resimde sırayla konuşuyorlar? Altına ✓ koy.",T(1,"T.K.1.3",2),ikon="isaretle",gyuk=40,genislik="yarim",
   alt=[ISA("1. resim","2. resim",dogru=1)],cevap="2. resim (Ece konuşuyor, Yusuf dinliyor)"),
 G("Kerem hangi yerde bağırmamalı? Altına ✓ koy.",T(1,"T.K.1.3",3),ikon="isaretle",gyuk=40,genislik="yarim",
   alt=[ISA("Hastanede","Okul bahçesinde",dogru=0)],cevap="Hastanede"),
 G("Yusuf dedesiyle konuşuyor. Hangi resimde doğru davranıyor? Altına ✓ koy.",T(1,"T.K.1.3",5),ikon="isaretle",gyuk=40,genislik="yarim",
   alt=[ISA("1. resim","2. resim",dogru=1)],cevap="2. resim (dedesine bakıyor)"),
],[
 G("Ece kantinde simit istiyor. Nasıl söylemeli? ✓ koy.",T(1,"T.K.1.3",4),ikon="konus",gyuk=44,genislik="yarim",
   alt=[ISA("“Simit ver!”","“Bir simit verir misiniz, lütfen?”",dogru=1)],cevap="“Bir simit verir misiniz, lütfen?”"),
 CIZ("Sınıfımızın konuşma kuralı için bir resim çiz. (Örnek: parmak kaldıran el)",50,genislik="yarim",cevap="Öğrenciye özgü"),
 ADIM("Konuşma topu",["Halka olun. Topu tutan konuşur, diğerleri dinler.","Konuşan “Benim en sevdiğim yemek…” diye başlar.","Bitirince “Teşekkürler.” der, topu bir arkadaşına uzatır.","Topu olmayan konuşmaz."],rozet="Grup",cevap="Gözlem: sırasını bekler, konuşanın sözünü kesmez, nezaket sözcüğü kullanır."),
 ADIM("Sihirli sözcükler",["Evde bugün “lütfen”, “teşekkür ederim”, “günaydın” sözcüklerini kullan.","Kaç kez söylediğini ailen saysın.","Yarın sınıfa anlat."],ikon="konus",rozet="Ailemle",cevap="Gözlem: nezaket sözcüklerini günlük hayatta kullanır."),
]],
oz_degerlendirme=["Söz alarak konuşuyorum.","Konuşurken karşımdakine bakıyorum.","Sesimi yere göre ayarlıyorum."],
ogretmen=dict(amac="Öğrenci söz alarak, sırasını bekleyerek, göz teması kurarak ve ortama uygun ses tonuyla konuşur; nezaket sözcüklerini kullanır.",
 materyal=["Yumuşak bir top","Boya kalemleri"],
 uygulama=[OKU,"Her görevden sonra doğru davranışı sınıfça canlandırın (parmak kaldırma, fısıldama, dönüp bakma).","3. görevde “Hastanede neden alçak sesle konuşuruz?” sorusunu tartışın.","6. görevdeki çizimleri sınıf kuralları panosuna asın.","7. görevi haftada birkaç kez sabah çemberinde tekrarlayın."],
 farklilastirma=dict(destek="Kuralları resimli kartlarla tahtaya asın; görevlerde kartı göstererek ipucu verin.",zengin="“Kütüphanede, parkta, hastanede” için hangi ses tonunun uygun olduğunu canlandırsın."),
 olcme="Söz almadan konuşmayı fark ediyor mu? Ortama göre ses tonunu ayarlıyor mu? Nezaket sözcüklerini kendiliğinden kullanıyor mu?")))
E.append(dict(sinif=1,kod="T.O.1.1",no="08",kazanim="Okuma sürecini yönetebilme",baslik="Okumaya Hazırım",
sayfalar=[[
 G("Ayşe kitabı hangi resimde doğru tutuyor? Altına ✓ koy.",T(2,"T.O.2.1",1),ikon="isaretle",gyuk=36,genislik="yarim",
   alt=[ISA("1. resim","2. resim",dogru=0)],cevap="1. resim (kitap gözlerinden uygun uzaklıkta)"),
 G("Hangi odada okumak daha iyi? Altına ✓ koy.",T(2,"T.O.2.1",2),ikon="isaretle",gyuk=36,genislik="yarim",
   alt=[ISA("Aydınlık oda","Karanlık oda",dogru=0)],cevap="Aydınlık oda"),
 G("Okurken soldan sağa gideriz. Yeşil noktaya parmağını koy. Oku izle, sonra alt satıra in.",T(1,"T.Y.1.1",4),ikon="oku",gyuk=40,cevap="Gözlem: yeşil noktadan başlar, kırmızıda biter, alt satıra iner."),
 G("Adı **t** sesiyle başlayan resimleri boya.",SES("t","A"),ikon="boya",gyuk=48,genislik="yarim",cevap="Telefon, top, tren"),
 G("Adı **e** sesiyle başlamayan resmi daire içine al.",SES("e","C"),ikon="gozle",gyuk=26,genislik="yarim",cevap="Gitar"),
],[
 TAB("Sesleri birleştir. Oku. Okuduğunu yaz.",["Sesler","Okuyorum, yazıyorum"],[["e + l","?el"],["a + t","?at"],["n + e","?ne"],["a + l + i","?Ali"],["e + l + a","?Ela"]],ikon="oku",satir_yuk=11,cevap="el, at, ne, Ali, Ela"),
 CIZ("Ses avı: Sınıfta adı **k** sesiyle başlayan nesneler bul. Birini çiz.",42,genislik="yarim",rozet="Oyun",cevap="Ör. kalem, kitap, kapı, kalemlik"),
 ADIM("Ailemle okuma köşesi",["Evde aydınlık, sessiz bir köşe seç.","Her akşam ailenle bir kitaba bak.","Kitabın resimlerine bakıp ne anlattığını tahmin et."],ikon="oku",genislik="yarim",rozet="Ailemle",cevap="Gözlem: okuma için uygun ortamı tanır."),
]],
oz_degerlendirme=["Okurken dik oturuyor, kitabı doğru tutuyorum.","Soldan sağa doğru okuyorum.","Sesleri birleştirip okuyabiliyorum."],
ogretmen=dict(amac="Öğrenci okumaya uygun ortamı ve duruşu seçer, soldan sağa okuma yönünü izler, öğrendiği sesleri tanır ve birleştirerek okur.",
 materyal=["Boya kalemleri","Sınıf kitaplığından birkaç resimli kitap"],
 uygulama=[OKU,"Bu etkinlik e, l, a, n, t, i, k seslerinden sonra (5-9. haftalar) uygundur.","4. görevdeki resimler: bebek, telefon, top, tren, kask, yıldız. Adları birlikte söyleyin, ilk sesi vurgulayın.","5. görevdeki resimler: ev, gitar, elma.","6. görevde sesleri uzatarak birleştirin: “e…l → el”. Özel adların büyük harfle başladığını gösterin.","7. görevde nesneyi bulan, adını ilk sesini vurgulayarak söyler: “k-k-kalem”."],
 farklilastirma=dict(destek="6. görevde yalnız iki sesli heceleri yaptırın; ses kartlarını yan yana koyarak birleştirin.",zengin="Öğrendiği seslerle yeni bir sözcük kurup yazsın (ör. ana, kale, iki)."),
 olcme="Kitabı uygun uzaklıkta tutuyor mu? Satırı soldan sağa izliyor mu? İlk sesi duyup ayırt ediyor mu? Sesleri birleştirirken takılıyor mu?")))
E.append(dict(sinif=1,kod="T.Y.1.2",no="09",kazanim="Yazılarında içerik oluşturabilme",baslik="Resimden Yazıya",
sayfalar=[[
 G("Resimlere bak. Adlarını altlarına yaz.",T(1,"T.K.1.2",4),ikon="yaz",gyuk=36,cevap="uçurtma, pasta, kedi, bisiklet"),
 G("Ece kediye ne verdi? Cümleyi tamamla.<br>Ece kediye ___ verdi.",T(1,"T.D.1.2",7),ikon="yaz",gyuk=40,genislik="yarim",satir=1,cevap="süt"),
 G("Resimde ne oluyor? Bir cümle yaz.",T(1,"T.D.1.2",2),ikon="yaz",gyuk=40,genislik="yarim",satir=1,cevap="Ör. Kerem çöpü çöp kutusuna attı."),
 ES("Kim ne yapar? Eşleştir.",["Arı","Tavuk","İnek"],["süt verir.","bal yapar.","yumurta verir."],"Arı → bal yapar. · Tavuk → yumurta verir. · İnek → süt verir."),
 YAZI("Eşleştirdiklerinden birini cümle olarak yaz.",1,cevap="Ör. Arı bal yapar."),
],[
 YAZI("Sözcükleri sıraya koy. Cümleyi yaz.",1,balon="elma · Ela · yedi",cevap="Ela elma yedi."),
 CIZ("Bugün ne yaptın? Çiz. Altına bir cümle yaz.",40,etiket="Bugün",cevap="Öğrenciye özgü resim ve cümle (büyük harfle başlar, nokta ile biter).",alt=[{"tip":"yazi","satir":1}]),
 ADIM("Sınıf kitabımız",["Herkes bir hayvan çizsin.","Resmin altına hayvanın adını ve ne yaptığını yazsın.","Sayfaları birleştirip “Hayvanlar Kitabı” yapın.","Kitabı sırayla evlere götürün."],rozet="Grup",cevap="Gözlem: resme uygun sözcük ve kısa cümle yazar."),
]],
oz_degerlendirme=["Resimlerin adlarını yazabiliyorum.","Resme uygun bir cümle yazabiliyorum.","Sözcüklerden cümle kurabiliyorum."],
ogretmen=dict(amac="Öğrenci resim ve yaşantılarından yola çıkarak sözcük ve kısa cümleler yazar.",
 materyal=["Kurşun kalem, boya kalemleri","Sınıf kitabı için A4 kâğıt, zımba"],
 uygulama=[OKU,"Bu etkinlik dönemin son haftalarına (14-18. haftalar) uygundur; s, b, p, ç sesleri öğrenilmiş olmalı.","1. görevdeki resimler: uçurtma, pasta, kedi, bisiklet. Sözcükleri önce hecelerine ayırarak söyleyin.","3. görevde öğrenci kendi cümlesini kurar; tek doğru yoktur. Cümlenin resme uygunluğuna bakın.","4. görevde cümleleri siz okuyun, öğrenci çizgiyle eşleştirsin.","6. görevde balondaki sözcükleri kartlara yazıp sıralatabilirsiniz."],
 farklilastirma=dict(destek="1. görevde sözcüğün ilk hecesini yazıp gerisini tamamlatın. Cümle yazma yerine sözlü cümleyi siz yazın, o kopyalasın.",zengin="7. görevde iki üç cümleyle gününü anlatsın."),
 olcme="Yazdığı sözcük resimle uyumlu mu? Cümlesi anlamlı mı? Sözcükleri doğru sıraya koyuyor mu?")))
E.append(dict(sinif=1,kod="T.Y.1.3",no="10",kazanim="Yazma kurallarını uygulayabilme",baslik="Düzgün Yazıyorum",
sayfalar=[[
 G("Hangi defter düzenli? Altına ✓ koy.",T(1,"T.Y.1.1",5),ikon="isaretle",gyuk=38,genislik="yarim",
   alt=[ISA("1. defter","2. defter",dogru=0)],cevap="1. defter (satırların içinde, boşluklu)"),
 G("Hangi satırda sözcükler arasında doğru boşluk var? ✓ koy.",T(2,"T.Y.2.3",7),ikon="isaretle",gyuk=38,genislik="yarim",
   alt=[ISA("1. satır","2. satır","3. satır",dogru=0)],cevap="1. satır"),
 ES("Küçük harfi büyük harfiyle eşleştir.",["a","e","t","i","l"],["L","A","İ","E","T"],"a → A · e → E · t → T · i → İ · l → L"),
 G("Kişi adı olan resmi daire içine al. Adını büyük harfle başlayarak yaz.",T(2,"T.Y.2.3",9),ikon="yaz",gyuk=38,satir=1,cevap="Ece"),
],[
 YAZI("Cümleyi doğru yaz. Büyük harfle başla, sonuna nokta koy.",1,balon="ali okula koştu",cevap="Ali okula koştu."),
 YAZI("Bu cümleyi de doğru yaz.",1,balon="emel lale al",cevap="Emel lale al."),
 {"tip":"isaretle","ikon":"isaretle","yonerge":"Hangisi doğru yazılmış? ✓ koy.","secenekler":[{"metin":"ela kitap okudu"},{"metin":"Ela kitap okudu."},{"metin":"Elakitapokudu."}],"cevap":"Ela kitap okudu."},
 CIZ("Adının ilk harfini büyük harf olarak kocaman yaz. Süsle, boya.",28,ikon="boya",cevap="Öğrenciye özgü (adının ilk harfi büyük harf)."),
 ADIM("Sırtıma yaz",["Arkadaşın sırtına parmağıyla bir harf yazsın; sen bul.","Harfi defterine büyük ve küçük olarak yaz. Sonra yer değiştirin."],rozet="İkili",cevap="Gözlem: harfleri tanır ve doğru yazar."),
]],
oz_degerlendirme=["Cümleye büyük harfle başlıyorum.","Cümlenin sonuna nokta koyuyorum.","Sözcüklerin arasında boşluk bırakıyorum."],
ogretmen=dict(amac="Öğrenci harfleri satır içinde yazar; cümleye ve kişi adlarına büyük harfle başlar, sözcükler arasında boşluk bırakır, cümle sonuna nokta koyar.",
 materyal=["Kurşun kalem, silgi"],
 uygulama=[OKU,"Bu etkinlik o, ş, ç sesleri öğrenildikten sonra (15-18. haftalar) uygundur.","2. görevde sözcük arası boşluğu “bir parmak boşluk” kuralıyla gösterin.","4. görevdeki resimler: Ece, şehir, kedi, bayrak, köpek, okul. Yalnız Ece bir kişi adıdır.","5 ve 6. görevlerde cümleyi önce birlikte okuyun, hatayı buldurun, sonra yazdırın."],
 farklilastirma=dict(destek="Büyük harfleri kırmızı kalemle yazdırın; nokta için satır sonuna küçük bir daire çizdirin.",zengin="Sınıftaki üç arkadaşının adını büyük harfle başlayarak yazsın."),
 olcme="Harfleri satır çizgisine oturtuyor mu? Büyük harf ve nokta kuralını uyguluyor mu? Sözcük aralarında yeterli boşluk bırakıyor mu?")))
tasi(E,"T.K.1.2",0,3,1,0)
tasi(E,"T.K.1.2",0,2,1,0)
tasi(E,"T.K.1.2",1,2,0)
SEC=sys.argv[1:]
for d in E:
    if not SEC or d["kod"] in SEC: kaydet(d)
