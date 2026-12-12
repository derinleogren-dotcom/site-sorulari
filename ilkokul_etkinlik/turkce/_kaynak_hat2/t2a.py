import sys; sys.path.insert(0,"/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak_hat2")
from h import *
E=[]
def T2(k,n): return T(2,k,n)
E.append(dict(sinif=2,kod="T.HT.2",no="01",kazanim="Hatırlatma haftası: 1. sınıf dinleme, konuşma, okuma ve yazma çıktılarının (T.D.1.1-T.Y.1.4) tekrarı",baslik="Yeniden Merhaba!",
sayfalar=[[
 {"tip":"metin","ikon":"oku","yonerge":"Metni oku.","metin":"Yaz tatili bitti. Ece okula erkenden geldi. Sınıfta Kerem’i gördü. “Günaydın Kerem!” dedi. Kerem tatilde dedesinin köyüne gitmişti. Ece’ye tavukları ve koyunları anlattı. Ece de denizde yüzmeyi öğrenmişti."},
 DY("Metne göre doğru olanlara D, yanlış olanlara Y işaretle.",[("Ece okula geç kaldı.","Y"),("Kerem tatilde köye gitti.","D"),("Ece denizde yüzmeyi öğrendi.","D")]),
 G("Kerem tatilini anlatıyor. Resimde gördüğün üç hayvanın adını yaz.",T(1,"T.K.1.2",1),ikon="yaz",gyuk=42,satir=1,cevap="inek, koyun, tavuk (civciv)"),
 G("Öğretmen konuşuyor. Kurala uymayan çocuğu bul. Ne yapmalıydı? Yaz.",T(1,"T.K.1.3",1),ikon="dusun",gyuk=40,genislik="yarim",satir=2,cevap="Söz almadan konuşan Kerem; parmak kaldırıp sırasını beklemeliydi."),
 G("Resimlerin adlarını yaz.",SES("g","A"),ikon="yaz",gyuk=40,genislik="yarim",satir=2,cevap="ambulans, havlu, güneş, gemi, ev, gitar"),
],[
 YAZI("Cümleleri doğru yaz. Büyük harf ve noktaya dikkat et.",2,balon="ayşe okula geldi · kerem kitap okudu",cevap="Ayşe okula geldi. Kerem kitap okudu."),
 SIN("Sözcükleri ilk seslerine göre kutulara yaz.",[("a ile başlayanlar","ağaç, araba, ayva"),("k ile başlayanlar","kedi, kalem, kuş"),("e ile başlayanlar","elma, ekmek, eldiven")],ogeler=["kedi","elma","ağaç","kalem","ekmek","araba","kuş","ayva","eldiven"],ikon="yaz"),
 CIZ("Tatilde en çok neyi sevdin? Çiz. Altına iki cümle yaz.",40,alt=[{"tip":"yazi","satir":2}],cevap="Öğrenciye özgü resim ve iki cümle."),
 ADIM("Tanışma çemberi",["Halka olun. Topu tutan adını ve tatilde yaptığı bir şeyi söyler.","Topu bir arkadaşına atar.","Topu alan, önceki arkadaşının söylediğini tekrar eder, sonra kendini anlatır."],rozet="Grup",cevap="Gözlem: dinlediğini hatırlar, sırasını bekleyerek konuşur."),
]],
oz_degerlendirme=["Kısa bir metni okuyup anlayabiliyorum.","Cümleye büyük harfle başlayıp nokta koyuyorum.","Tatilimi sırayla anlatabiliyorum."],
ogretmen=dict(amac="Öğrenci 1. sınıfta kazandığı dinleme, konuşma, okuma ve yazma becerilerini hatırlar; kısa metin okur, cümle yazar, yaşantısını anlatır.",
 materyal=["Yumuşak top","Boya kalemleri"],
 uygulama=["Bu etkinlik hatırlatma haftası (1. hafta) içindir; 1. sınıfın 17 çıktısının tek etkinlikte kısa tekrarıdır.","1. görevde metni önce siz okuyun, sonra öğrenciler sessiz okusun.","5. görevdeki resimler: ambulans, havlu, güneş, gemi, ev, gitar.","7. görevde sözcükleri birlikte okuyun; ilk sesi vurgulayın.","9. görev ilk ders saatinde tanışma için kullanılabilir."],
 farklilastirma=dict(destek="Okumada zorlanan öğrenciyle metni eşli okuyun. 5. görevde yalnız üç resmin adını yazsın.",zengin="Tatilini anlatan dört beş cümlelik kısa bir yazı yazsın."),
 olcme="Okuma akıcılığı ve harf hataları neler? Büyük harf ve nokta kuralını hatırlıyor mu? Konuşurken söz alıyor mu? Hangi öğrencilerin ek okuma-yazma desteğine ihtiyacı var?")))
E.append(dict(sinif=2,kod="T.D.2.1",no="02",kazanim="Dinlemeyi/izlemeyi yönetebilme",baslik="Dinlemeye Hazırım",
sayfalar=[[
 G("Öğretmen kitap okuyor. Dinlemeyen çocuğu bul. Ne yapmalı? Yaz.",T2("T.D.2.1",1),ikon="gozle",gyuk=44,genislik="yarim",satir=2,cevap="Ayakta, arkası dönük çocuk (Yusuf); oturup öğretmene dönmeli."),
 G("Kapağa bak. Bu kitap neyi anlatıyor olabilir? Tahminini yaz.",T2("T.D.2.1",3),ikon="dusun",gyuk=44,genislik="yarim",satir=2,cevap="Ağaca takılan bir uçurtmayı ve onu kurtarmaya çalışan çocuğu (Kerem’i)."),
 G("Dinlerken ve izlerken hangisini kullanırız? Altlarına yaz: **dinlerim**, **izlerim** ya da **okurum**.",T2("T.D.2.1",4),ikon="yaz",gyuk=36,cevap="Radyo: dinlerim · Tablet: izlerim · Kitap: okurum · Gazete: okurum"),
 G("Öğretmen masal okurken neler oluyor? Resimlerin altına **önce**, **sırasında**, **sonra** yaz.",T2("T.D.2.1",7),ikon="yaz",gyuk=38,cevap="Kapağı gösteriyor: önce · Okuyor: sırasında · Ece el kaldırıyor: sonra"),
],[
 G("Kerem radyodan masal dinliyor. Yusuf yanında top oynuyor. Kerem masalı iyi anlayabilir mi? Neden? Yaz.",T2("T.D.2.1",5),ikon="dusun",gyuk=42,satir=2,cevap="Hayır; top sesi dikkatini dağıtır. Yusuf başka yerde oynamalı ya da Kerem sessiz bir yere geçmeli."),
 G("Dinleme saatinde bu levhalar asılı. Her levhanın altına uygun kuralı yaz.",T2("T.D.2.1",11),ikon="yaz",gyuk=34,cevap="Telefon kullanma · Yiyecek yeme · Kitabını yanına al · Oyuncakla oynama"),
 DY("Doğru dinleme davranışlarına D, yanlışlara Y işaretle.",[("Konuşana bakarım.","D"),("Anlamadığımı sonunda sorarım.","D"),("Dinlerken arkadaşımla oyun oynarım.","Y"),("Dinlemeden önce kapağa bakıp tahmin yaparım.","D")]),
 ADIM("Dinleme dedektifi",["Öğretmenin kısa bir masal okuyacak.","Masalda “kuş” sözcüğünü her duyduğunda parmağını kaldır.","Sonunda kaç kez duyduğunu söyle."],ikon="dinle",rozet="Oyun",cevap="Gözlem: dikkatini sürdürür (masaldaki sayı öğretmence belirlenir)."),
]],
oz_degerlendirme=["Dinlemeden önce konuyu tahmin ediyorum.","Dinlerken dikkatimi dağıtan şeyleri uzaklaştırıyorum.","Dinlerken konuşana bakıyorum."],
ogretmen=dict(amac="Öğrenci dinleme/izleme öncesinde tahmin yapar, uygun ortamı ve materyali seçer, dinleme sırasında dikkatini yönetir.",
 materyal=["Kısa bir masal kitabı"],
 uygulama=["2. görevde kapaktaki ipuçlarını gösterin; tahminin doğru ya da yanlış olması önemli değil, gerekçe önemli.","3. görevde resimler: radyo, tablet (kuş videosu), kitap, gazete.","6. görevde levhalar: telefon yasak, yiyecek yasak, kitap zorunlu, oyuncak yasak.","8. görev için “kuş” sözcüğünün 4-5 kez geçtiği bir masal seçin."],
 farklilastirma=dict(destek="Yazma yerine sözlü cevap alın; 4. görevde önce, sırasında, sonra kartlarını resimlerin altına koydurun.",zengin="Sınıf için “Dinleme saati kuralları” afişi hazırlasın."),
 olcme="Kapaktan anlamlı tahmin yapıyor mu? Dikkat dağıtıcıları fark ediyor mu? Dinleme sırasında dikkatini ne kadar sürdürebiliyor?")))
E.append(dict(sinif=2,kod="T.D.2.2",no="03",kazanim="Dinledikleri/izledikleri ile ilgili anlam oluşturabilme",baslik="Dinledim, Anladım",
sayfalar=[[
 G("“Kitap Köşesi” hikâyesini dinle. Resimleri sırala. Altlarına 1, 2, 3 yaz.",T2("T.D.2.2",1),ikon="dinle",gyuk=44,cevap="1. resim: 2 · 2. resim: 1 · 3. resim: 3"),
 G("Hikâye hangi mevsimde geçiyor? Altına ✓ koy.",T2("T.D.2.2",8),ikon="isaretle",gyuk=38,genislik="yarim",cevap="Sonbahar (yaprakları sararmış ağaç)"),
 G("Ece kitapları toplarken nasıl hissetti? Yüzü daire içine al.",T2("T.D.2.2",11),ikon="gozle",gyuk=38,genislik="yarim",cevap="Mutlu yüz"),
 TAB("Hikâyeyi düşün. Tabloyu doldur.",["Soru","Cevap"],[["Kim?","?Ece"],["Nerede?","?Sınıfta, kitap köşesinde"],["Ne yaptı?","?Yere düşen kitapları rafa dizdi."],["Sonunda ne oldu?","?Öğretmeni ona teşekkür etti."]],satir_yuk=11),
],[
 G("Şimdi “Çadır” hikâyesini dinle. Dede ile Yusuf ne yapıyor? Yaz.",T2("T.D.2.2",5),ikon="dinle",gyuk=44,genislik="yarim",satir=2,cevap="Ormanda kamp yapıyorlar (çadır kuruyorlar)."),
 G("Hikâyede kimden yardım istediler? Altına ✓ koy.",T2("T.D.2.2",10),ikon="isaretle",gyuk=40,genislik="yarim",cevap="Çiftçi (soldan 3. kişi)"),
 ES("Hikâyedeki sözcükleri anlamlarıyla eşleştir.",["pusula","çadır","kamp"],["Dışarıda kurulan bez ev","Yön bulmaya yarayan araç","Doğada birkaç gün kalma"],"pusula → Yön bulmaya yarayan araç · çadır → Dışarıda kurulan bez ev · kamp → Doğada birkaç gün kalma"),
 CIZ("Ailenle bir masal dinleyin ya da izleyin. Masalın en önemli yerini çiz, altına bir cümle yaz.",36,ikon="grup",rozet="Ailemle",alt=[{"tip":"yazi","satir":1}],cevap="Öğrenciye özgü."),
]],
oz_degerlendirme=["Dinlediğim hikâyenin kişilerini ve yerini söyleyebiliyorum.","Olayları sıraya koyabiliyorum.","Bilmediğim sözcüklerin anlamını hikâyeden çıkarabiliyorum."],
ogretmen=dict(amac="Öğrenci dinlediği metinde kişi, yer, zaman ve olay sırasını belirler; bilmediği sözcüklerin anlamını bağlamdan çıkarır.",
 materyal=["Boya kalemleri"],
 uygulama=["Dinleme metni 1 (Kitap Köşesi): “Sonbaharın ilk günleriydi. Teneffüste kitap köşesindeki kitaplar yere düştü. Herkes bahçeye koştu. Ece ise kitapları tek tek topladı, rafa dizdi. Öğretmeni içeri girince kitap köşesini düzenli buldu. ‘Teşekkür ederim Ece.’ dedi. Ece çok mutlu oldu.”","Dinleme metni 2 (Çadır): “Yusuf ile dedesi ormanda kamp yapmak istedi. Sırt çantalarını, pusulalarını ve çadırlarını aldılar. Çadırı kurmak zor oldu. Yakındaki tarlada çalışan çiftçi yardıma geldi. Üçü birlikte çadırı kurdu. Akşam dede, pusulayla yönleri gösterdi.”","Her metni iki kez okuyun. İlk okumada yalnız dinlesinler, ikincide görevleri yapsınlar.","2. görevdeki resimler: sonbahar ağacı, kar, yaz güneşi, çiçek ve arı."],
 farklilastirma=dict(destek="Metni bölüm bölüm okuyun, her bölümden sonra ilgili görevi yaptırın.",zengin="Çadır hikâyesine bir bölüm daha eklesin ve sınıfa anlatsın."),
 olcme="5N1K sorularına metne dayalı cevap veriyor mu? Olay sırasında hata yapıyor mu? Sözcük anlamını bağlamdan çıkarabiliyor mu?")))
E.append(dict(sinif=2,kod="T.D.2.3",no="04",kazanim="Dinlediklerini/izlediklerini çözümleyebilme",baslik="Hikâyenin İzinde",
sayfalar=[[
 G("“Yaralı Serçe” hikâyesini dinle. Hikâye nerede geçiyor? Altına ✓ koy.",T2("T.D.2.3",1),ikon="dinle",gyuk=40,genislik="yarim",cevap="Orman"),
 G("Hikâye günün hangi vaktinde başladı? Altına ✓ koy.",T2("T.D.2.3",3),ikon="isaretle",gyuk=40,genislik="yarim",cevap="Sabah"),
 G("Ece serçeyi bulunca ne yaptı? Bu davranış Ece hakkında ne söyler? Yaz.",T2("T.D.2.3",7),ikon="dusun",gyuk=42,satir=2,cevap="Serçeye yardım etti, onu korudu; Ece merhametli, hayvanları seven biridir."),
 G("Hikâye haritasını tamamla. Ortadaki kutuya hikâyeye bir ad ver.",T2("T.D.2.3",10),ikon="yaz",gyuk=48,cevap="Öğrenciye özgü başlık (ör. “Kerem’in Uçurtması”); kişi Kerem, yer park, zaman gündüz, olay uçurtma."),
],[
 G("Bitkinin büyüme resimleri karıştı. Altlarına 1, 2, 3, 4 yaz.",T2("T.D.2.3",5),ikon="yaz",gyuk=34,cevap="Çiçekli bitki 4 · Tohum 1 · Filiz 2 · Yapraklı bitki 3"),
 G("Resimlerdeki zıt anlamlı çiftleri bul. Altlarına uygun sözcüğü yaz: büyük, küçük, dolu, boş.",T2("T.D.2.3",8),ikon="yaz",gyuk=46,genislik="yarim",cevap="Büyük kedi / küçük kedi · büyük ağaç / küçük ağaç · dolu bardak / boş bardak"),
 G("Ayşe’nin duygusu nasıl değişti? Neden? Yaz.",T2("T.D.2.3",13),ikon="dusun",gyuk=36,genislik="yarim",satir=3,cevap="Önce üzgündü, kedisi kaybolmuştu; kedisini bulunca mutlu oldu."),
 ADIM("Hikâye zinciri",["Öğretmen bir hikâyeye başlar: “Bir sabah ormanda…”","Her öğrenci bir cümle ekler.","Hikâyede kim, nerede, ne zaman, ne oldu sorularının cevabı bulunmalı."],rozet="Grup",cevap="Gözlem: hikâye unsurlarını kullanarak tutarlı cümle ekler."),
]],
oz_degerlendirme=["Hikâyenin yerini ve zamanını bulabiliyorum.","Kişinin davranışından onun özelliğini çıkarabiliyorum.","Olayları oluş sırasına koyabiliyorum."],
ogretmen=dict(amac="Öğrenci dinlediği hikâyenin yer, zaman ve kişi unsurlarını belirler; olay sırası, neden-sonuç ve duygu değişimi üzerine çıkarım yapar.",
 materyal=["Boya kalemleri"],
 uygulama=["Dinleme metni (Yaralı Serçe): “Bir sabah Ece, babasıyla ormanda yürüyordu. Ağacın dibinde kanadı yaralanmış bir serçe gördü. Hemen eğilip ona baktı. Babası küçük bir kutu buldu. Serçeyi dikkatle kutuya koydular. Veteriner serçenin kanadını sardı. Birkaç gün sonra serçe iyileşti ve uçup gitti.”","1-3. görevler bu metne göredir; 4-7. görevler resimlerden yararlanır.","4. görevde haritanın kollarındaki resimler kişi (Kerem), yer (park), zaman (güneş), olaydır (uçurtma).","7. görevde iki resim karşılaştırılır: önce üzgün, sonra mutlu."],
 farklilastirma=dict(destek="1-2. görevlerde seçenekleri sözlü olarak tek tek sorun. 5. görevde ilk ve son resmi buldurun.",zengin="Yaralı Serçe hikâyesini serçenin gözünden anlatan üç cümle yazsın."),
 olcme="Yer ve zamanı ipucuna dayanarak buluyor mu? Kişinin özelliğini davranıştan çıkarabiliyor mu? Duygu değişimini nedeniyle açıklıyor mu?")))
E.append(dict(sinif=2,kod="T.D.2.4",no="05",kazanim="Dinleme/izleme sürecine etki eden durumları gözden geçirebilme",baslik="Neden Duyamadım?",
sayfalar=[[
 G("Hangi yerde dinlemek daha kolay? Her yerin altına **kolay** ya da **zor** yaz.",T2("T.D.2.1",15),ikon="yaz",gyuk=44,cevap="Park: zor · Kütüphane: kolay · Sokak: zor · Sahne (gösteri salonu): kolay"),
 G("İki sınıfa bak. Hangisinde öğretmen daha iyi anlaşılır? Neden? Yaz.",T2("T.D.2.1",12),ikon="dusun",gyuk=40,satir=2,cevap="1. resim: herkes öğretmene dönük. 2. resimde Ayşe arkadaşına dönmüş, dinlemeyi zorlaştırıyor."),
 G("Dede ile Kerem leylek belgeseli izliyor. İyi izleyebilmeleri için neler gerekir? İki madde yaz.",T2("T.D.2.1",14),ikon="gozle",gyuk=40,genislik="yarim",satir=3,cevap="Sessiz oda, uygun ses düzeyi, ekrana uygun uzaklık, başka işle uğraşmamak."),
 G("Yusuf’un dinlerken not alması ona nasıl yardım eder? Yaz.",T2("T.D.2.1",10),ikon="dusun",gyuk=40,genislik="yarim",satir=3,cevap="Önemli bilgileri unutmaz, sonra tekrar bakabilir."),
],[
 SIN("Dinlememizi zorlaştıranları ve kolaylaştıranları ayır.",[("Zorlaştırır","gürültü, açık televizyon, yorgunluk, aç olmak"),("Kolaylaştırır","sessiz oda, konuşana bakmak, not almak, soru sormak")],ogeler=["gürültü","sessiz oda","açık televizyon","konuşana bakmak","yorgunluk","not almak","aç olmak","soru sormak"],ikon="gozle"),
 TAB("Bugün dinlediğin bir şeyi düşün. Tabloyu doldur.",["Ne dinledim?","Nerede?","Beni ne zorladı?","Ne yapabilirim?"],[["?","?","?","?"]],satir_yuk=20,cevap="Öğrenciye özgü (ör. masal · sınıfta · koridordaki ses · kapıyı kapatmak)"),
 CIZ("Evinde dinlemek ve izlemek için en uygun yeri ailenle seç. O köşeyi çiz.",38,ikon="grup",rozet="Ailemle",cevap="Öğrenciye özgü (sessiz, aydınlık, dikkat dağıtıcısı az bir köşe)."),
 ADIM("Gürültülü – sessiz deneyi",["Öğretmen sınıf gürültülüyken kısa bir cümle söyler.","Sonra sınıf sessizken başka bir cümle söyler.","Hangi cümleyi daha iyi hatırladığınızı konuşun."],ikon="deney",rozet="Deney",cevap="Gözlem: gürültünün dinlemeyi zorlaştırdığını fark eder."),
]],
oz_degerlendirme=["Dinlememi zorlaştıran durumları fark ediyorum.","Dinlemem kolaylaşsın diye önlem alıyorum.","Anlamadığım yeri sorarak dinlememi düzeltiyorum."],
ogretmen=dict(amac="Öğrenci dinleme/izleme sürecini olumsuz etkileyen ortam, dikkat ve fiziksel durumları fark eder, çözüm önerir.",
 materyal=["Varsa kısa bir belgesel ya da ses kaydı"],
 uygulama=["1. görevdeki yerler: park, kütüphane, sokak, sahne. Sahnede gösteri sırasında izleyiciler sessizdir; tartışmaya açıktır, gerekçe isteyin.","5. görevde sözcükleri önce birlikte okuyun.","7. görevde gürültü için sınıfın 10 saniye konuşmasına izin verin, sonra hemen susturun."],
 farklilastirma=dict(destek="5. görevde yalnız dört sözcükle çalışsın. Tablo yerine sözlü anlatım kabul edin.",zengin="Evde dinlemeyi zorlaştıran üç durum ve çözümünü içeren küçük bir liste hazırlasın."),
 olcme="Dinlemeyi etkileyen durumları adlandırabiliyor mu? Önerdiği çözümler uygulanabilir mi? Kendi dinleme alışkanlığını değerlendirebiliyor mu?")))
E.append(dict(sinif=2,kod="T.D.2.5",no="06",kazanim="Dinleme/izleme sürecini değerlendirebilme",baslik="Dinlediğimi Değerlendiriyorum",
sayfalar=[[
 G("“Kayıp Köpek” hikâyesini dinle. Resimleri sırala. Altlarına 1, 2, 3 yaz.",T(2,"T.K.2.2",7),ikon="dinle",gyuk=44,cevap="1. resim (köpeğine kavuşma): 3 · 2. resim (üzgün Ece): 1 · 3. resim (ilan asma): 2"),
 G("Ece köpeğini bulunca nasıl hissetti? Yüzü daire içine al.",T2("T.D.2.2",11),ikon="gozle",gyuk=36,genislik="yarim",cevap="Mutlu yüz"),
 YAZI("Hikâyenin en sevdiğin bölümü hangisi? Neden?",3,genislik="yarim",cevap="Öğrenciye özgü; gerekçe istenir."),
 DY("Hikâyeye göre doğru olanlara D, yanlışlara Y işaretle.",[("Ece’nin köpeği parkta kayboldu.","D"),("Ece hemen ağlamaktan vazgeçip ilan astı.","D"),("Köpeği bir polis buldu.","Y"),("Köpek bulununca Ece komşusuna teşekkür etti.","D")]),
],[
 TAB("Dinlerken nasıldım? Her satırda sana uyan yere ✓ koy.",["","Her zaman","Bazen","Hiç"],[["Konuşana baktım.","?","?","?"],["Sessiz oldum.","?","?","?"],["Anlamadığımı sordum.","?","?","?"],["Olayları sırayla hatırladım.","?","?","?"]],ikon="isaretle",satir_yuk=10,cevap="Öğrenciye özgü öz değerlendirme."),
 YAZI("Bir arkadaşın bu hikâyeyi dinlemeli mi? Ona ne söylersin? İki cümle yaz.",3,cevap="Öğrenciye özgü (ör. Dinlemelisin, çünkü hayvan sevgisini anlatıyor.)"),
 CIZ("Hikâyeyi dinlerken gözünün önünde canlanan bir sahneyi çiz.",40,cevap="Öğrenciye özgü."),
 ADIM("Yıldız ve dilek",["Eşinle hikâyeyi konuşun.","Birbirinize bir “yıldız” söyleyin: “Dinlerken çok güzel … yaptın.”","Bir de “dilek” söyleyin: “Bir dahaki sefere … yapabilirsin.”"],rozet="İkili",cevap="Gözlem: dinleme davranışını nazikçe değerlendirir."),
]],
oz_degerlendirme=["Dinlediğim hikâye hakkında görüşümü söylüyorum.","Dinlerken nasıl davrandığımı değerlendiriyorum.","Arkadaşıma nazikçe öneride bulunuyorum."],
ogretmen=dict(amac="Öğrenci dinlediği metni içerik yönünden değerlendirir, görüşünü gerekçesiyle söyler ve kendi dinleme davranışını gözden geçirir.",
 materyal=["Yok"],
 uygulama=["Dinleme metni (Kayıp Köpek): “Ece köpeği Pamuk’la parkta oynuyordu. Bir an Pamuk gözden kayboldu. Ece önce çok üzüldü, ağladı. Sonra annesiyle birlikte Pamuk’un resmini koyduğu ilanlar hazırladı. İlanları sokağa astılar. Ertesi gün komşuları Pamuk’u getirdi. Ece Pamuk’a sarıldı, komşusuna teşekkür etti.”","1. görevde resimler: köpeğine kavuşma, üzgün Ece, ilan asma.","5. görev bir öz değerlendirmedir; doğru cevap yoktur.","7. görevde “yıldız ve dilek” kalıbını tahtaya yazın."],
 farklilastirma=dict(destek="Görüş yazmada cümle başı verin: “En çok … bölümünü sevdim, çünkü …”",zengin="Hikâyeye beş üzerinden puan verip nedenini yazsın."),
 olcme="Görüşünü gerekçeyle destekliyor mu? Öz değerlendirmesi gözleminizle uyumlu mu? Arkadaşına yapıcı geri bildirim verebiliyor mu?")))
SEC=sys.argv[1:]
for d in E:
    if not SEC or d["kod"] in SEC: kaydet(d)
