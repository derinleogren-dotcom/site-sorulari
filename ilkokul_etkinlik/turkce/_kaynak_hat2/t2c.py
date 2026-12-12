import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak_hat2")
from h import *
E=[]
def T2(k,n): return T(2,k,n)
E.append(dict(sinif=2,kod="T.O.2.1",no="11",kazanim="Okuma sürecini yönetebilme",baslik="Okuma Yolculuğum",
sayfalar=[[
 G("Ayşe kitabı nasıl tutmalı? Doğru resmin altına ✓, yanlışın altına ✗ koy.",T2("T.O.2.1",1),ikon="isaretle",gyuk=36,genislik="yarim",cevap="1. resim ✓ (uygun uzaklık) · 2. resim ✗ (çok yakın)"),
 G("Ece nerede okumalı? Doğru resmin altına ✓ koy. Nedenini yaz.",T2("T.O.2.1",2),ikon="isaretle",gyuk=36,genislik="yarim",satir=1,cevap="Aydınlık oda; karanlıkta gözler yorulur."),
 G("Yusuf okumadan önce, okurken ve okuduktan sonra ne yaptı? Resimlerin altına yaz.",T2("T.O.2.1",8),ikon="yaz",gyuk=38,cevap="Önce: kapağa baktı · Okurken: kitabı okudu · Sonra: okuduğunun resmini çizdi"),
 G("Yazı araçları eskiden yeniye nasıl değişti? Resimleri sırala. Altlarına 1, 2, 3, 4 yaz.",T2("T.O.2.1",5),ikon="yaz",gyuk=36,cevap="E-kitap 4 · Kil tablet 1 · Eski kitap 3 · Papirüs 2"),
],[
 G("Çocukların bu ay okuduğu kitaplar grafikte. Pembe Ece, mavi Kerem, yeşil Ayşe, kırmızı Yusuf. Tabloyu doldur.",T2("T.O.2.1",12),ikon="gozle",gyuk=42,
   alt=[TAB("",["Ece","Kerem","Ayşe","Yusuf"],[["?4","?2","?5","?3"]],satir_yuk=10)],cevap="Ece 4 · Kerem 2 · Ayşe 5 · Yusuf 3"),
 YAZI("En çok kim okudu? En az kim okudu? Yaz.",2,cevap="En çok Ayşe (5), en az Kerem (2) okudu."),
 G("Hangi amaçla hangisini okursun? Altlarına yaz: **haber**, **masal**, **mektup**.",T2("T.O.2.1",3),ikon="yaz",gyuk=40,cevap="Gazete: haber · Kitap: masal · Mektup: mektup (e-kitap ve tablet: masal ya da bilgi)"),
 ADIM("Okuma köşemiz",["Grupça sınıfta bir okuma köşesi tasarlayın.","Köşede neler olmalı? Işık, minder, kitaplık…","Köşenin kurallarını yazıp asın."],rozet="Grup",cevap="Gözlem: okumaya uygun ortamın özelliklerini sayar."),
]],
oz_degerlendirme=["Okumaya uygun yer ve duruşu seçiyorum.","Okumadan önce kapağa bakıp tahmin yapıyorum.","Amacıma uygun okuma materyalini seçiyorum."],
ogretmen=dict(amac="Öğrenci okumaya uygun ortam ve duruşu seçer, okuma öncesi-sırası-sonrası stratejilerini kullanır, amacına uygun materyali belirler.",
 materyal=["Sınıf kitaplığı, minder, masa lambası (varsa)"],
 uygulama=["4. görevde kil tabletten e-kitaba yazının yolculuğunu kısaca anlatın; ezber istenmez.","5. görevde grafiği birlikte okuyun: her kitap simgesi bir kitaptır.","7. görevdeki altı materyal: e-kitap, gazete, kitap, mektup, eski kitap, tablet. Birden fazla doğru cevap olabilir; gerekçe isteyin."],
 farklilastirma=dict(destek="Grafikte simgeleri parmakla saydırın. 4. görevde yalnız en eski ve en yeniyi buldurun.",zengin="Kendi okuma grafiğini bir hafta boyunca tutsun."),
 olcme="Okuma ortamını gerekçesiyle seçiyor mu? Okuma öncesi-sonrası stratejilerini biliyor mu? Grafikten bilgi çıkarabiliyor mu?")))
E.append(dict(sinif=2,kod="T.O.2.2",no="12",kazanim="Okudukları ile ilgili anlam oluşturabilme",baslik="Okudum, Anladım",
sayfalar=[[
 {"tip":"metin","ikon":"oku","yonerge":"İlanı oku.","metin":"<b>KAYIP KEDİ</b><br>Kedimiz Tarçın dün akşam kayboldu. Turuncu renkli, beyaz patilidir. Boynunda mavi bir tasma var. Gören olursa lütfen 5 numaralı eve haber versin. Teşekkürler. <i>Ayşe</i>"},
 TAB("İlana göre yaz.",["Soru","Cevap"],[["Kedinin adı ne?","?Tarçın"],["Ne zaman kayboldu?","?Dün akşam"],["Rengi nasıl?","?Turuncu, beyaz patili"],["Gören ne yapmalı?","?5 numaralı eve haber vermeli."]],satir_yuk=10),
 {"tip":"metin","ikon":"oku","yonerge":"Tarifi oku.","metin":"<b>Elmalı Kek</b><br>Malzemeler: 2 yumurta, 1 su bardağı süt, 2 su bardağı un, 1 elma<br>1. Yumurtaları ve sütü çırp. 2. Unu ekle, karıştır. 3. Elmayı küçük küçük doğra, harca kat. 4. Büyüklerinle birlikte fırında pişir."},
 G("Resimdeki malzemelerden hangisi tarifte var? Altlarına ✓ koy. Tarifte olup resimde olmayan bir malzeme yaz.",T2("T.O.2.2",4),ikon="isaretle",gyuk=38,satir=1,cevap="Süt ✓, elma ✓. Resimde olmayan: yumurta ya da un."),
],[
 G("Kerem’in serçe hikâyesini resimlerden oku. Her resim için bir cümle yaz.",T2("T.O.2.2",6),ikon="yaz",gyuk=36,satir=3,cevap="Ör. Kerem yerde bir serçe buldu. Serçeyi kutuya koyup taşıdı. Serçe iyileşip uçtu."),
 G("Okul bahçesinde ne değişti? Yaz.",T2("T.O.2.2",10),ikon="dusun",gyuk=34,genislik="yarim",satir=2,cevap="Bahçeye üç fidan dikildi."),
 G("Krokiye bak. Ece’yi önce manava, sonra okula götür. Yolunu kalemle çiz.",T2("T.O.2.2",8),ikon="ciz",gyuk=34,genislik="yarim",cevap="Kavşaktan manava, oradan okula giden yol çizilir (öğretmen kontrol eder)."),
 ADIM("Sınıf ilan panosu",["Kaybettiğin ya da bulduğun bir eşya için ilan yaz.","İlanda ne, ne zaman, nerede ve kime haber verileceği olsun.","İlanları panoya as, arkadaşlarının ilanlarını oku."],rozet="Grup",cevap="Gözlem: ilanın temel bilgilerini yazar ve okur."),
]],
oz_degerlendirme=["Okuduğum metinden bilgi bulabiliyorum.","İlan ve tarif gibi metinleri anlayabiliyorum.","Resimlerden olayı okuyabiliyorum."],
ogretmen=dict(amac="Öğrenci ilan, tarif ve resimli anlatım gibi farklı metinleri okur; metinden bilgi bulur, sonuç çıkarır.",
 materyal=["Pano, renkli kâğıt"],
 uygulama=["1-3. görevlerde ilanı önce sessiz, sonra sesli okutun.","5. görevde görselde tarif kartı, süt ve elma vardır.","8. görevde kroki: kavşakta Ece; çevrede ev, okul, park, manav. Öğrenci önce parmağıyla yolu göstersin, sonra çizsin.","9. görevde ilan bilgilerini (ne, ne zaman, nerede, kime) tahtaya yazın."],
 farklilastirma=dict(destek="Metinleri eşli okutun; tabloda yalnız iki soru cevaplasın.",zengin="Kendi tarifini (ör. meyve salatası) yazsın."),
 olcme="Metinden doğrudan bilgiyi buluyor mu? Resimdeki değişikliği fark ediyor mu? İlan yazarken gerekli bilgileri veriyor mu?")))
E.append(dict(sinif=2,kod="T.O.2.3",no="13",kazanim="Okuduklarını çözümleyebilme",baslik="Hikâyeyi Çözüyorum",
sayfalar=[[
 {"tip":"metin","ikon":"oku","yonerge":"Hikâyeyi oku.","metin":"<b>Kurt ile Kuzu</b><br>Bir sabah küçük kuzu, sürüden ayrılıp ormana girdi. Çiçekleri koklarken bir kurtla karşılaştı. Kurt dişlerini gösterdi. Kuzu çok korktu ama aklını kullandı. “Çobanım yakında, köpekler de geliyor!” dedi. Kurt bunu duyunca kaçtı. Kuzu koşarak sürüye döndü. O günden sonra sürüden hiç ayrılmadı."},
 TAB("Hikâye çizelgesini doldur.",["Kim?","Nerede?","Ne zaman?","Ne oldu?"],[["?Kuzu, kurt","?Ormanda","?Bir sabah","?Kuzu kurdu kandırıp sürüye döndü."]],satir_yuk=18),
 G("Bu resim hikâyenin hangi bölümü? Altına yaz: **giriş**, **gelişme** ya da **sonuç**.",T2("T.O.2.3",11),ikon="dusun",gyuk=40,genislik="yarim",satir=1,cevap="Gelişme (kurt ile kuzu karşılaşıyor)"),
 YAZI("Kuzu nasıl biri? Hikâyeden bir kanıt yaz.",3,genislik="yarim",cevap="Akıllı/zeki; korktuğu hâlde aklını kullanıp kurdu kandırdı."),
],[
 G("Ece’nin kitapla yolculuğu karışmış. Resimleri sırala. Altlarına 1, 2, 3, 4 yaz.",T2("T.O.2.3",2),ikon="yaz",gyuk=36,cevap="Kitabı anlatıyor 4 · Ödünç alıyor 1 · Evde okuyor 2 · İade ediyor 3"),
 G("Hangisi gerçek, hangisi hayal? Altlarına yaz.",T2("T.O.2.3",7),ikon="gozle",gyuk=36,genislik="yarim",cevap="Süt içen kedi: gerçek · Şapkalı, konuşan kedi: hayal"),
 G("Zıt anlamlı çiftleri bul. Altlarına sözcükleri yaz.",T2("T.O.2.3",4),ikon="yaz",gyuk=40,genislik="yarim",cevap="yaşlı-genç · sıcak-soğuk · açık-kapalı · uzun-kısa"),
 G("Hangi hayvan nerede yaşar? Tabloya ✓ koy.",T2("T.O.2.3",12),ikon="isaretle",gyuk=40,cevap="Serçe: ağaç · Balık: göl · Kedi: ev"),
 ADIM("Hikâye tiyatrosu",["Üç kişilik grup olun: kurt, kuzu, anlatıcı.","“Kurt ile Kuzu” hikâyesini canlandırın.","Kuzu kurdu başka nasıl kandırabilirdi? Yeni bir son deneyin."],rozet="Grup",cevap="Gözlem: hikâyenin bölümlerini doğru sırada canlandırır."),
]],
oz_degerlendirme=["Hikâyenin kişi, yer ve zamanını bulabiliyorum.","Hikâyenin giriş, gelişme ve sonucunu ayırabiliyorum.","Gerçek ile hayali ayırt edebiliyorum."],
ogretmen=dict(amac="Öğrenci okuduğu hikâyenin unsurlarını ve bölümlerini belirler, kişinin özelliğini kanıtla açıklar, gerçek-hayal ayrımı ve zıt anlam ilişkisi kurar.",
 materyal=["Canlandırma için basit maskeler (isteğe bağlı)"],
 uygulama=["Metin bu etkinlik için yazılmıştır; önce sessiz okutun, sonra sesli.","3. görevde giriş-gelişme-sonuç kavramlarını “başı, ortası, sonu” diye de açıklayabilirsiniz.","8. görevdeki tabloda satırlar serçe, balık, kedi; sütunlar göl, ağaç, ev.","9. görev ikinci ders saatinin sonuna uygundur."],
 farklilastirma=dict(destek="Hikâyeyi eşli okutun. Çizelgede yalnız kim ve nerede sorularını cevaplasın.",zengin="Hikâyeyi kurdun gözünden yeniden yazsın."),
 olcme="Unsurları metinden buluyor mu? Kişi özelliğine kanıt gösterebiliyor mu? Bölümleri doğru sıralıyor mu?")))
E.append(dict(sinif=2,kod="T.O.2.4",no="14",kazanim="Okuma sürecine etki eden durumları gözden geçirebilme",baslik="Okurken Ne Zorlar?",
sayfalar=[[
 G("Kerem kütüphanede kitap seçiyor. Kitap seçerken nelere dikkat etmeli? İki madde yaz.",T2("T.O.2.1",4),ikon="dusun",gyuk=40,satir=2,cevap="İlgisini çeken konu, yaşına uygun olması, yazıların büyüklüğü, resimler."),
 G("Kütüphanedeki levhalar okumamıza nasıl yardım eder? Her levhanın altına kuralı yaz.",T2("T.O.2.1",10),ikon="yaz",gyuk=34,cevap="Radyo açma · Yiyecek yeme · Kitapları buradan al · Saate dikkat et (zamanında iade et)"),
 SIN("Okumayı zorlaştıranları ve kolaylaştıranları ayır.",[("Zorlaştırır","karanlık oda, gürültü, çok uzun satırlar, yorgunluk"),("Kolaylaştırır","aydınlık oda, sessizlik, resimler, dinlenmiş olmak")],ogeler=["karanlık oda","aydınlık oda","gürültü","sessizlik","çok uzun satırlar","resimler","yorgunluk","dinlenmiş olmak"]),
],[
 {"tip":"metin","ikon":"oku","yonerge":"Okuma Notu","metin":"Ayşe bir kitaba başladı. Kitapta “tırtıl” sözcüğünü bilmiyordu. Önce sayfadaki resme baktı. Sonra cümleyi bir daha okudu. Yine anlamayınca öğretmenine sordu."},
 YAZI("Ayşe bilmediği sözcüğü anlamak için neler yaptı? Sırayla yaz.",3,cevap="1. Resme baktı. 2. Cümleyi tekrar okudu. 3. Öğretmenine sordu."),
 TAB("Bu hafta okurken seni ne zorladı? Ne yaptın?",["Beni zorlayan","Ne yaptım?"],[["?","?"],["?","?"]],satir_yuk=14,cevap="Öğrenciye özgü (ör. bilmediğim sözcük – sözlüğe baktım)"),
 G("Okuma köşesinde Ece ile Ayşe rahat okuyor. Senin okuma köşen nasıl olsun? Çiz.",T2("T.O.2.1",9),ikon="ciz",gyuk=34,alt=[CIZ("",32)],cevap="Öğrenciye özgü (aydınlık, sessiz, rahat bir köşe)."),
]],
oz_degerlendirme=["Okumamı zorlaştıran durumları fark ediyorum.","Bilmediğim sözcük için çözüm yolları kullanıyorum.","Bana uygun kitabı seçebiliyorum."],
ogretmen=dict(amac="Öğrenci okuma sürecini olumsuz etkileyen ortam, materyal ve kişisel durumları fark eder; bilmediği sözcük gibi güçlüklerde strateji kullanır.",
 materyal=["Sınıf kitaplığı, çocuk sözlüğü"],
 uygulama=["1. görevde “beş parmak kuralı”nı tanıtın: bir sayfada bilmediği beş sözcük varsa kitap zor gelebilir.","2. görevdeki levhalar: radyo yasak, yiyecek yasak, kitaplar (bilgi), saat (uyarı).","4-5. görevlerde bilinmeyen sözcük stratejilerini tahtaya yazın: resme bak, yeniden oku, sor, sözlüğe bak.","6. görev bir haftalık okuma günlüğü ile birlikte kullanılabilir."],
 farklilastirma=dict(destek="3. görevde sözcükleri birlikte okuyun; öğrenci kartları kutulara yapıştırsın.",zengin="Sınıfa “Okurken zorlanırsan” başlıklı bir ipucu afişi hazırlasın."),
 olcme="Okumayı etkileyen durumları adlandırabiliyor mu? Bilmediği sözcükte hangi stratejiyi kullanıyor? Kendi düzeyine uygun kitap seçebiliyor mu?")))

E.append(dict(sinif=2,kod="T.Y.2.1",no="15",kazanim="Yazılı anlatım becerilerini yönetebilme",baslik="Yazmaya Hazırım",
sayfalar=[[
 G("Kerem hangi resimde doğru yazıyor? Altına ✓ koy. Diğerindeki yanlışı yaz.",T2("T.Y.2.1",1),ikon="isaretle",gyuk=36,genislik="yarim",satir=1,cevap="1. resim ✓; 2. resimde ayakta eğilerek yazıyor."),
 G("Hangi defter düzenli? Altına ✓ koy.",T2("T.Y.2.1",11),ikon="isaretle",gyuk=36,genislik="yarim",cevap="1. defter (düzenli satırlar)"),
 G("Yazarken bu adımları izleriz. Her kutunun altına adımın adını yaz: **düşün**, **yaz**, **kontrol et**.",T2("T.Y.2.1",4),ikon="yaz",gyuk=34,cevap="Düşün → Yaz → Kontrol et"),
 G("Hangi işi hangi araçla yaparız? Araçların altına işini yaz.",T2("T.Y.2.1",12),ikon="eslestir",gyuk=40,cevap="Cetvel → düz çizgi · Silgili kalem → yanlışı silme · Boya → resmi boyama"),
],[
 G("Ece masada bir şey yazıyor. Kime yazıyor? Ne yazıyor olabilir? Yaz.",T2("T.Y.2.1",5),ikon="dusun",gyuk=38,genislik="yarim",satir=2,cevap="Ninesine mektup yazıyor; onu özlediğini, yakında ziyarete geleceğini yazıyor olabilir."),
 G("Yusuf markette listeye bakıyor. Neden liste yazmışlar? Yaz.",T2("T.Y.2.1",9),ikon="dusun",gyuk=38,genislik="yarim",satir=2,cevap="Alacaklarını unutmamak için."),
 G("Hangisini hangi amaçla yazarız? Altlarına yaz: **haber vermek**, **çağırmak**, **kutlamak**, **duyurmak**.",T2("T.Y.2.1",3),ikon="yaz",gyuk=34,cevap="Zarf (mektup): haber vermek · Davetiye: çağırmak · Kart: kutlamak · Afiş: duyurmak"),
 YAZI("Hafta sonu için kendi alışveriş listeni yaz. En az dört şey olsun.",2,cevap="Öğrenciye özgü liste (ör. ekmek, süt, elma, peynir)."),
 ADIM("Yazı köşesi",["Ailenle evde yazmaya uygun bir köşe seç.","Masada kalem, silgi, defter hazır olsun.","Bu köşede ailene kısa bir not yaz ve buzdolabına as."],ikon="grup",rozet="Ailemle",cevap="Gözlem: yazma ortamını ve araçlarını hazırlar."),
]],
oz_degerlendirme=["Yazmaya başlamadan önce ne yazacağımı düşünüyorum.","Yazmak için doğru oturuyor ve doğru aracı seçiyorum.","Yazdıktan sonra yazımı kontrol ediyorum."],
ogretmen=dict(amac="Öğrenci yazma sürecini planlar (düşün, yaz, kontrol et); yazma amacına uygun tür ve aracı seçer, uygun duruş ve düzenle yazar.",
 materyal=["Cetvel, silgili kalem, boya kalemleri"],
 uygulama=["3. görevdeki şemayı sınıfa asın; her yazma çalışmasında hatırlatın.","4. görevde görselin üst sırası araçlar, alt sırası yapılan işlerdir; karışık sıradadır.","7. görevdeki belgeler: zarf, davetiye, kart, afiş.","8. görevde listeyi alt alta yazmayı gösterin."],
 farklilastirma=dict(destek="Yazma görevlerinde iki maddelik liste yeterli. Yazma amacı görevinde sözlü cevap kabul edin.",zengin="Sınıf için “Yazmadan önce kontrol listesi” hazırlasın."),
 olcme="Yazma adımlarını sırayla uyguluyor mu? Amaca uygun yazı türünü seçiyor mu? Defter düzeni ve duruşu nasıl?")))
E.append(dict(sinif=2,kod="T.Y.2.2",no="16",kazanim="Yazılarında içerik oluşturabilme",baslik="Yazan Benim!",
sayfalar=[[
 G("Kardan adamın hikâyesini resimlere bakarak yaz. Her resim için bir cümle yaz.",T2("T.Y.2.2",1),ikon="yaz",gyuk=34,satir=4,cevap="Ör. Kar yağmaya başladı. Çocuklar kardan adamın gövdesini yaptı. Kardan adam tamamlandı. Güneş çıkınca kardan adam erimeye başladı."),
 G("Yusuf’un topu ağaca takıldı. Son kare boş. Hikâyenin sonunu çiz ve bir cümleyle yaz.",T2("T.Y.2.2",3),ikon="ciz",gyuk=40,genislik="yarim",satir=2,cevap="Öğrenciye özgü (ör. Dedesi topu uzun bir sopayla indirdi.)"),
 G("Ceylanı anlat. Boynuzlarını, rengini, bacaklarını betimleyen iki cümle yaz.",T2("T.Y.2.2",10),ikon="yaz",gyuk=40,genislik="yarim",satir=3,cevap="Ör. Ceylanın kıvrık boynuzları var. Rengi açık kahverengidir, ince uzun bacakları vardır."),
],[
 G("Kerem’in günü: Her saatin altına o saatte ne yaptığını yaz. Sonra kendi günlüğünü yaz.",T2("T.Y.2.2",13),ikon="yaz",gyuk=34,satir=3,cevap="Saat 8: kahvaltı yaptı · Saat 3: top oynadı · Akşam 8: kitap okudu. Günlük öğrenciye özgü."),
 G("Arkadaşını doğum gününe çağır. Davetiyeyi doldur: kim, ne zaman, nerede?",T2("T.Y.2.2",4),ikon="yaz",gyuk=56,genislik="yarim",cevap="Öğrenciye özgü; kime, tarih-saat, yer ve imza bulunmalı."),
 G("Sonbaharda Ayşe ile Yusuf ne yapıyor? Mevsimi anlatan iki cümle yaz.",T2("T.Y.2.2",12),ikon="yaz",gyuk=38,genislik="yarim",satir=3,cevap="Ör. Ayşe ile Yusuf yaprak topluyor. Sonbaharda yapraklar sararıp düşer."),
 ADIM("Sınıf gazetesi",["Grupça bir sayfa hazırlayın: haber, şiir, resim, bilmece.","Her öğrenci bir bölüm yazsın.","Sayfaları birleştirip panoya asın."],rozet="Grup",cevap="Gözlem: farklı türde kısa yazılar oluşturur."),
]],
oz_degerlendirme=["Resimlerden yola çıkarak hikâye yazabiliyorum.","Bir varlığı özellikleriyle anlatabiliyorum.","Davetiye ve günlük gibi yazılar yazabiliyorum."],
ogretmen=dict(amac="Öğrenci resim, hayal ve yaşantılarından yola çıkarak hikâye, betimleme, günlük ve davetiye gibi kısa yazılar oluşturur.",
 materyal=["Renkli kâğıt (sınıf gazetesi için)"],
 uygulama=["1. görevde hikâyenin giriş, gelişme ve sonucunu sorarak başlayın.","2. görevde farklı sonları sınıfta paylaşın; tek doğru yok.","6. görevde davetiyenin bölümlerini hatırlatın: kime, ne için, ne zaman, nerede, kimden.","8. görev bir hafta sürebilir."],
 farklilastirma=dict(destek="Cümle başları verin (“Önce…”, “Sonra…”, “En sonunda…”). Betimlemede renk ve büyüklük sözcüklerini tahtaya yazın.",zengin="Kardan adamın hikâyesini kardan adamın gözünden yazsın."),
 olcme="Yazısı resimle ve konuyla uyumlu mu? Olayları sıralı yazıyor mu? Betimlemede kaç özellik kullanıyor? Davetiyede gerekli bilgiler var mı?")))
E.append(dict(sinif=2,kod="T.Y.2.3",no="17",kazanim="Yazma kurallarını uygulayabilme",baslik="Kurallara Uygun Yazıyorum",
sayfalar=[[
 G("Hangi sayfa doğru düzenlenmiş? Altına ✓ koy. Diğerlerindeki hatayı söyle.",T2("T.Y.2.3",1),ikon="isaretle",gyuk=34,cevap="Başlığı ortada olan sayfa ✓ (diğerleri: başlık solda, kenar boşluğu yok, satırlar eğri)"),
 G("Hangi satırda sözcük aralıkları doğru? ✓ koy. Diğer satırlardaki hatayı yaz.",T2("T.Y.2.3",7),ikon="isaretle",gyuk=32,genislik="yarim",satir=2,cevap="1. satır ✓. 2. satırda sözcükler bitişik, 3. satırda aralıklar çok açık."),
 G("Çocuklar nasıl konuşuyor? Balonların altına uygun noktalama işaretini yaz: . ? !",T2("T.Y.2.3",10),ikon="yaz",gyuk=32,genislik="yarim",cevap="Ece: nokta (.) · Kerem: soru işareti (?) · Ayşe: ünlem (!)"),
 G("Hangileri özel ad? Resimlerin altına adlarını yaz. Özel adlara büyük harfle başla.",T2("T.Y.2.3",9),ikon="yaz",gyuk=40,cevap="Ece (özel ad, büyük harf) · şehir: ör. Ankara (özel ad) · kedi · bayrak · köpek: ör. Karabaş (özel ad) · okul"),
],[
 YAZI("Cümleleri yazım ve noktalama kurallarına uygun olarak yeniden yaz.",4,balon="ece ankaraya gitti · bugün hava çok güzel · okula kiminle geldin",cevap="Ece Ankara’ya gitti. Bugün hava çok güzel. Okula kiminle geldin?"),
 G("Zarfı doldur. Sol üste kendi adını, sağ alta alıcının adını ve adresini yaz.",T2("T.Y.2.3",5),ikon="yaz",gyuk=50,genislik="yarim",cevap="Gönderen sol üstte, alıcı sağ altta; adlar büyük harfle başlar."),
 DY("Doğru olanlara D, yanlış olanlara Y işaretle.",[("Cümleye büyük harfle başlarız.","D"),("Kişi adlarını küçük harfle yazarız.","Y"),("Soru cümlesinin sonuna nokta koyarız.","Y"),("Paragraf başında içeriden başlarız.","D")],genislik="yarim"),
 ADIM("Dikte oyunu",["Eşin sana üç kısa cümle okusun, sen yaz.","Sonra eşin yazını kontrol etsin: büyük harf, noktalama, aralık.","Yer değiştirin."],rozet="İkili",cevap="Gözlem: yazım ve noktalama kurallarını uygular."),
]],
oz_degerlendirme=["Cümleye ve özel adlara büyük harfle başlıyorum.","Cümlenin sonuna uygun noktalama işaretini koyuyorum.","Sayfamı düzenli kullanıyorum."],
ogretmen=dict(amac="Öğrenci sayfa düzeni, sözcük aralığı, büyük harf ve temel noktalama (nokta, soru işareti, ünlem) kurallarını uygular; zarf gibi belgeleri kurallara uygun doldurur.",
 materyal=["Yok"],
 uygulama=["1. görevdeki sayfalar: başlık ortada / başlık solda / kenar boşluksuz / eğri satırlı.","4. görevdeki resimler: Ece, şehir, kedi, bayrak, köpek, okul. Şehir ve köpeğe öğrenci bir özel ad verebilir; o zaman büyük harfle yazmalı.","5. görevde özel adlara gelen eklerin kesme işaretiyle ayrılacağını gösterin (Ankara’ya).","7. görevde paragraf başı girintisini defterde gösterin."],
 farklilastirma=dict(destek="5. görevde yalnız iki cümleyi düzeltsin; hatalı yerlerin altını siz çizin.",zengin="Kendi yazdığı kısa bir metindeki yazım hatalarını kendisi bulsun."),
 olcme="Büyük harfi cümle başında ve özel adlarda kullanıyor mu? Cümle türüne uygun noktalama işareti seçiyor mu? Sözcük aralıkları ve sayfa düzeni nasıl?")))
E.append(dict(sinif=2,kod="T.Y.2.5",no="18",kazanim="Yazma sürecini değerlendirebilme",baslik="Yazımı Gözden Geçiriyorum",
sayfalar=[[
 {"tip":"metin","ikon":"oku","yonerge":"Kerem bir mektup yazdı. Oku.","metin":"sevgili dedeciğim<br>nasılsın. ben çok iyiyim Okulda yeni arkadaşlarım var. dün parkta top oynadık Seni çok özledim. yaz tatilinde köye geleceğim.<br>torunun kerem"},
 YAZI("Mektuptaki hataları bul. Altlarını çiz. Kaç hata buldun?",1,cevap="Hatalar: sevgili (S), nasılsın. (? olmalı), ben (B), iyiyim (nokta eksik), oynadık (nokta eksik), yaz (Y), kerem (K). Toplam 7."),
 YAZI("Mektubu düzelterek yeniden yaz.",5,cevap="Sevgili Dedeciğim, Nasılsın? Ben çok iyiyim. Okulda yeni arkadaşlarım var. Dün parkta top oynadık. Seni çok özledim. Yaz tatilinde köye geleceğim. Torunun Kerem"),
 G("Mektubun bölümleri nereye yazılır? Kutuların içine yaz: **tarih**, **hitap**, **imza**.",T2("T.Y.2.3",4),ikon="yaz",gyuk=40,cevap="Sağ üst: tarih · Sol üst: hitap · Sağ alt: imza"),
],[
 TAB("Kendi yazını kontrol et. Bir mektup ya da kısa bir yazı yaz, sonra bu listeyle kontrol et.",["Kontrol listesi","Evet","Hayır"],[["Cümlelerime büyük harfle başladım.","?","?"],["Cümle sonlarına noktalama işareti koydum.","?","?"],["Özel adları büyük harfle yazdım.","?","?"],["Sözcükler arasında boşluk bıraktım.","?","?"],["Yazım okunaklı ve düzenli.","?","?"]],ikon="isaretle",satir_yuk=9,cevap="Öğrenciye özgü öz değerlendirme."),
 YAZI("Yazımın en güzel yanı:",1,genislik="yarim",cevap="Öğrenciye özgü"),
 YAZI("Bir dahaki yazımda daha iyi yapacağım şey:",1,genislik="yarim",cevap="Öğrenciye özgü"),
 G("Düzenli ve düzensiz iki defter. Senin defterin hangisine benziyor? Neden? Yaz.",T2("T.Y.2.3",2),ikon="dusun",gyuk=34,satir=2,cevap="Öğrenciye özgü; satır düzeni, kenar boşluğu, okunaklılık üzerinden gerekçe."),
 ADIM("Yazı arkadaşım",["Yazını bir arkadaşınla değiş.","Arkadaşın yazında beğendiği bir yeri yıldızla işaretlesin.","Düzeltilecek bir yeri kurşun kalemle nazikçe göstersin."],rozet="İkili",cevap="Gözlem: akranının yazısını kurallara göre değerlendirir."),
]],
oz_degerlendirme=["Yazımdaki hataları bulup düzeltebiliyorum.","Yazımı kontrol listesiyle gözden geçiriyorum.","Arkadaşımın yazısına nazikçe öneri veriyorum."],
ogretmen=dict(amac="Öğrenci kendi ve arkadaşlarının yazılarını yazım, noktalama, düzen ve içerik yönünden değerlendirir; hatalarını düzeltir.",
 materyal=["Renkli kalem (düzeltme için)"],
 uygulama=["Mektuptaki hatalar bilinçlidir; bulduktan sonra sınıfça düzeltin.","4. görevdeki şemada tarih, hitap ve imza yerleri kesik çizgili kutulardır.","5. görevdeki kontrol listesini sınıfa asın; her yazı çalışmasının sonunda kullanın.","9. görevde önce olumlu geri bildirim kuralını hatırlatın."],
 farklilastirma=dict(destek="Mektupta hatalı satırların altını siz çizin, öğrenci yalnız düzeltsin.",zengin="Kontrol listesine kendi maddesini eklesin."),
 olcme="Hataları bulma oranı nedir? Düzeltmeleri doğru mu? Öz değerlendirmesi yazısıyla tutarlı mı? Arkadaşına yapıcı öneri veriyor mu?")))
SEC=sys.argv[1:]
for d in E:
    if not SEC or d["kod"] in SEC: kaydet(d)
