from s7_1_2_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V04")
S.append(Q("Görselde bir şehir otobüsünün orta kapısında açılan rampa ve otobüse binmek üzere olan bir tekerlekli sandalye gösterilmiştir.\n\nOtobüste yapılan bu düzenleme, özel gereksinimli bireylerin en çok hangi alandaki fırsat eşitliğini desteklemektedir?",
           ["Ulaşım", "Beslenme", "Haber alma", "Barınma"], "A", "kolay", "Tip3b", "görselli + yorum", "resim", f"gorseller/{T}_01.svg", "a",
           "Toplu taşımadaki rampalar ulaşımda fırsat eşitliği sağlar.", "Rampa sayesinde tekerlekli sandalye kullanan bireyler otobüse kolayca binebilir; bu, ulaşımda fırsat eşitliğini destekler. Cevap A.",
           {"B": "Rampa beslenmeyle ilgili değildir.", "C": "Rampa bilgiye erişimle ilgili değildir.", "D": "Rampa konutla ilgili değildir."}, cizim=cz("sahne", "Otobüs rampası (V04)")))

G[f"{T}_02"] = vv("V06", isaret={0: "1", 1: "2"})
S.append(Q("Tabloda iki okuldaki erişilebilirlik düzenlemeleri simgelerle gösterilmiştir. Satırlardaki simgeler yukarıdan aşağıya rampa, asansör, kabartma yazı, işitme desteği ve tekerlekli sandalye erişimini gösterir. ✓ düzenlemenin olduğunu, ✗ olmadığını belirtir.\n\nTabloya göre aşağıdakilerden hangisi doğrudur?",
           ["İki okulda da işitme yetersizliği olan öğrencilere yönelik destek yoktur.", "2. okulda rampa vardır.", "1. okulda kabartma yazı vardır.", "2. okulda tekerlekli sandalye erişimi vardır."], "A", "orta", "Tip5c", "tablolu + yorum", "tablo", f"gorseller/{T}_02.svg", "b",
           "Tablo satır satır karşılaştırılarak okunur.", "İşitme desteği satırında iki okulda da ✗ vardır. Cevap A.",
           {"B": "2. okulda rampa satırında ✗ vardır.", "C": "1. okulda kabartma yazı satırında ✗ vardır.", "D": "2. okulda tekerlekli sandalye erişimi satırında ✗ vardır."}, cizim=cz("tablo", "İki okul karşılaştırması (V06)")))

G[f"{T}_03"] = v07()
S.append(Q("Görselde öğretmen, sınıfa tekerlekli sandalye kullanan yeni bir öğrencinin katılacağını anlatmaktadır. Öğrencinin tekerlekli sandalyesi oturacağı sıranın yanına getirilmiştir.\n\nYeni öğrencinin sınıfta diğer öğrencilerle eşit biçimde hareket edebilmesi için yapılabilecek en uygun düzenleme aşağıdakilerden hangisidir?",
           ["Sıraların arasını tekerlekli sandalyenin geçebileceği kadar genişletmek", "Yeni öğrencinin sırasını sınıfın en arka köşesine, kapıdan en uzak yere koymak", "Yeni öğrencinin teneffüslerde sınıftan hiç çıkmamasını istemek", "Sınıfı okulun en üst katındaki asansörsüz bir odaya taşımak"], "A", "orta", "Tip3h", "görselli + uygulama", "resim", f"gorseller/{T}_03.svg", "c",
           "Sınıf düzeni herkesin rahatça hareket edebileceği biçimde yapılır.", "Sıraların arası genişletilirse tekerlekli sandalye kullanan öğrenci sınıfta rahatça hareket edebilir. Cevap A.",
           {"B": "Kapıdan uzak olmak hareketi zorlaştırır.", "C": "Teneffüse çıkmamak fırsat eşitliğine aykırıdır.", "D": "Asansörsüz üst kat erişimi engeller."}, cizim=cz("sahne", "Sınıf (V07)")))

G[f"{T}_04"] = vv("V10", isaret={0: "1", 1: "2", 2: "3"})
S.append(Q("Görselde bir yaya geçidindeki trafik ışığı ve çevresindeki düzenlemeler gösterilmiştir. 1 numara ışığın renklerini, 2 numara ışıktan çıkan sesli uyarıyı, 3 numara direğin dibindeki sarı hissedilebilir yüzeyi göstermektedir.\n\nHangi numaralı düzenlemeler, ışığın rengini hiç göremeyen görme yetersizliği olan bir bireyin karşıya güvenle geçmesine yardımcı olur?",
           ["2 ve 3", "Yalnız 1", "1 ve 2", "1 ve 3"], "A", "orta", "Tip2b", "görselli + fark etme", "resim", f"gorseller/{T}_04.svg", "b",
           "Görme yetersizliği olan bireyler sesle ve dokunarak yön bulur.", "Sesli uyarı (2) ne zaman geçileceğini, hissedilebilir yüzey (3) geçidin yerini bildirir. Işığın rengi (1) görülerek fark edilir. Cevap A.",
           {"B": "Işığın rengi görme yetersizliği olan bireye yardımcı olmaz.", "C": "1 numara görsel bir uyarıdır.", "D": "1 numara görsel bir uyarıdır."}, cizim=cz("sahne", "Sesli trafik ışığı (V10)")))

G[f"{T}_05"] = karsilastir(("Fiziksel düzenlemeler", ["Rampa", "Asansör", "Geniş kapı"]), ("Bilgiye erişim düzenlemeleri", ["Sesli kitap", "İşaret dili tercümanı", "?"]))
S.append(Q("Görselde özel gereksinimli bireyler için yapılan bazı düzenlemeler iki grupta toplanmıştır. İkinci grupta bir yer boş bırakılmıştır.\n\nBoş bırakılan yere aşağıdakilerden hangisi yazılabilir?",
           ["Kabartma yazılı broşür", "Alçak tabanlı otobüs", "Tutamaklı merdiven", "Geniş park yeri"], "A", "orta", "Tip4c", "görselli + sınıflama", "tablo", f"gorseller/{T}_05.svg", "b",
           "Bilgiye erişim düzenlemeleri okuma, dinleme ve anlamayı kolaylaştırır.", "Kabartma yazılı broşür, görme yetersizliği olan bireylerin bilgiye ulaşmasını sağlar. Diğerleri fiziksel düzenlemelerdir. Cevap A.",
           {"B": "Otobüs ulaşımla ilgili fiziksel bir düzenlemedir.", "C": "Tutamak fiziksel bir düzenlemedir.", "D": "Park yeri fiziksel bir düzenlemedir."}, cizim=cz("karşılaştırma", "Düzenleme türleri", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Bir ilçe kütüphanesinin girişimi", "Kütüphanede sesli kitap bölümü açıldı, büyük puntolu kitaplar alındı ve işaret dili bilen bir görevli işe başladı. Kütüphanenin girişi zemin kattadır.", {})], sutun=1, numara=False, baslik="Benzer bir girişim")
S.append(Q("Okul kulübü, kartta verilen girişimi inceleyerek kendi okul kütüphaneleri için bir öneri hazırlamak istemektedir.\n\nKulübün bu girişimden yararlanarak hazırlayabileceği en uygun öneri aşağıdakilerden hangisidir?",
           ["Okul kütüphanesine sesli ve büyük puntolu kitaplar eklenmesi", "Okul kütüphanesinin bir süreliğine kapatılması", "Okul kütüphanesinde yalnızca ders kitaplarının bulundurulması", "Okul kütüphanesinin asansörü olmayan üst kata taşınması"], "A", "orta", "Tip3g", "görselli + uyarlama", "kart", f"gorseller/{T}_06.svg", "c",
           "Benzer girişimler incelenerek yeni fikirler üretilir.", "Kartta sesli ve büyük puntolu kitaplarla bilgiye erişimin kolaylaştırıldığı görülmektedir. Bu uygulama okul kütüphanesine de uyarlanabilir. Cevap A.",
           {"B": "Kapatmak erişimi engeller.", "C": "Kaynak çeşitliliğini azaltmak fırsat eşitliğine katkı sağlamaz.", "D": "Asansörsüz üst kat erişimi zorlaştırır."}, cizim=cz("bilgi kartı", "Kütüphane girişimi", "kod (svg)")))

S.append(Q("Bir okulda şu uygulamalar yapılmaktadır:\n\nI. Bahçedeki merdivenlerin yanına rampa yapılmaması\nII. Okul tiyatrosundaki gösterilerde işaret dili tercümanı bulundurulması\nIII. Okul asansörünün yalnızca öğretmenlerin kullanımına açık olması\n\nBu uygulamalardan hangileri fırsat eşitliğini destekler?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + değerlendirme", "metin", None, "a",
           "Fırsat eşitliği herkesin hizmetlerden yararlanabilmesini gerektirir.", "İşaret dili tercümanı, işitme yetersizliği olan öğrencilerin gösterileri anlamasını sağlar (II). Rampa yapılmaması (I) ve asansörün öğrencilere kapalı olması (III) erişimi engeller. Cevap B.",
           {"A": "Rampa yapılmaması erişimi engeller.", "C": "I ve III erişimi engeller.", "D": "III erişimi engeller."}))

S.append(Q("Aşağıdakilerden hangisi özel gereksinimli öğrencilerin eğitim hakkını kullanmasını kolaylaştıran uygulamalardan biri değildir?",
           ["Okul servisi için rampası olmayan araçların seçilmesi", "Görme yetersizliği olan öğrencilere kabartma yazılı kitap verilmesi", "İşitme yetersizliği olan öğrenciler için işaret dili bilen öğretmen görevlendirilmesi", "Tekerlekli sandalye kullanan öğrencinin sınıfının zemin kata alınması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Ulaşım engelleri eğitime erişimi de zorlaştırır.", "Rampası olmayan servis araçları, tekerlekli sandalye kullanan öğrencilerin okula ulaşmasını zorlaştırır. Cevap A.",
           {"B": "Kabartma kitap okumayı kolaylaştırır.", "C": "İşaret dili bilen öğretmen iletişimi kolaylaştırır.", "D": "Zemin kat sınıfa ulaşmayı kolaylaştırır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Berk", "Tekerlekli sandalye kullanan bir arkadaşımız var ama kantin ikinci katta ve okulda asansör yok.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(Q("Görselde Berk'in okulundaki bir sorunu anlattığı konuşma verilmiştir.\n\nBu soruna yönelik en uygun öneri aşağıdakilerden hangisidir?",
           ["Kantinin zemin kata taşınması ya da asansör yapılması için okul yönetimine öneri sunmak", "Arkadaşın kantine hiç gitmemesini istemek", "Sorunu görmezden gelip konuşmamak", "Arkadaşa başka bir okula gitmesini önermek"], "A", "orta", "Tip3k", "görselli + karar", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Sorunlara çözüm üretirken herkesin haklarını gözeten fikirler geliştirilir.", "Kantinin zemin kata taşınması ya da asansör yapılması, arkadaşın da kantine ulaşabilmesini sağlar. Cevap A.",
           {"B": "Bu öneri arkadaşın hakkını kısıtlar.", "C": "Görmezden gelmek sorunu çözmez.", "D": "Bu öneri arkadaşı okuldan uzaklaştırır."}, cizim=cz("konuşma balonu", "Berk'in sorunu", "kod (svg)")))

S.append(Q("Bazı şehirlerdeki otobüs ve tramvaylarda, bir sonraki durağın adı hem ekranda yazılı olarak gösterilmekte hem de hoparlörden sesli olarak duyurulmaktadır.\n\nDurak adları yalnızca ekranda yazılı olarak gösterilseydi aşağıdakilerden hangisi beklenirdi?",
           ["Görme yetersizliği olan yolcular inecekleri durağı anlamakta zorlanırdı.", "İşitme yetersizliği olan yolcular durağı anlamakta zorlanırdı.", "Yolcuların hepsi durakları daha kolay anlardı.", "Toplu taşıma araçları hiç kullanılmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Sesli duyurular görme yetersizliği olan bireylerin bilgiye erişimini sağlar.", "Sesli duyuru olmasaydı ekranı göremeyen yolcular durakların adını öğrenemezdi. Cevap A.",
           {"B": "İşitme yetersizliği olan yolcular yazılı ekrandan yararlanabilir.", "C": "Sesli duyuru olmadan bazı yolcular zorlanır.", "D": "Bu aşırı bir genellemedir."}))

S.append(Q("Bir şirket, iş görüşmelerinde işaret dili tercümanı bulundurmaya, çalışma ofislerine rampa ve asansör yaptırmaya başlamıştır. Bir yıl sonra şirkette çalışan özel gereksinimli birey sayısı artmış, bu çalışanlar iş ortamından memnun olduklarını belirtmiştir.\n\nBu bilgilerden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Gerekli düzenlemeler yapıldığında özel gereksinimli bireyler çalışma hayatına daha çok katılabilir.", "Şirketin kazancı da artmış olabilir; çünkü çalışan sayısı artan şirketler her zaman daha çok kazanır.", "Çalışan sayısının artmasının tek nedeni işaret dili tercümanıdır; rampa ve asansörün bu sonuçta hiçbir etkisi olmamıştır.", "Özel gereksinimli bireyler yalnızca bu şirkette çalışabilir; başka hiçbir iş yerinde bu tür düzenlemeler yapılamaz."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Erişilebilir ortamlar çalışma hayatında fırsat eşitliği sağlar.", "Düzenlemelerden sonra özel gereksinimli çalışan sayısı artmıştır. Bu, gerekli düzenlemelerin çalışma hayatına katılımı artırabileceğini gösterir. Cevap A.",
           {"B": "Metinde şirketin kazancıyla ilgili bir bilgi yoktur; bu çıkarım metne dayanmaz.", "C": "Düzenlemeler birlikte etkili olmuştur; tek neden gösterilemez.", "D": "Başka iş yerlerinde de bu düzenlemeler yapılabilir."}))

S.append(Q("Bir kişinin bedensel, duyusal ya da zihinsel farklılıkları nedeniyle eğitimde ve günlük hayatta ek desteğe ihtiyaç duymasına ne ad verilir?",
           ["Özel gereksinim", "Fırsat eşitliği", "Dayanışma", "Hoşgörü"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Özel gereksinimli bireyler uygun desteklerle haklarını kullanabilir.", "Farklılıkları nedeniyle ek desteğe ihtiyaç duyma durumuna özel gereksinim denir. Cevap A.",
           {"B": "Fırsat eşitliği, herkesin haklardan eşit yararlanabilmesidir.", "C": "Dayanışma, insanların birbirine yardım etmesidir.", "D": "Hoşgörü, farklılıklara saygı göstermektir."}))

G[f"{T}_13"] = sutun_grafik("Okul kulübünün kabartma yazıya çevirdiği hikâye sayısı", ["Ekim", "Kasım", "Aralık", "Ocak"], [6, 9, 12, 15], eksen="Hikâye sayısı", ymax=16, adim=2, deger_yaz=True)
S.append(Q("Bir okul kulübü, görme yetersizliği olan öğrenciler için hikâyeleri kabartma yazıya çevirmektedir. Grafikte kulübün dört ayda çevirdiği hikâye sayıları gösterilmiştir.\n\nKulüp bu dört ayda toplam kaç hikâyeyi kabartma yazıya çevirmiştir?",
           ["42", "36", "33", "27"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Toplam, değerlerin toplanmasıyla bulunur.", "6 + 9 + 12 + 15 = 42. Cevap A.",
           {"B": "Ekim ayı toplama eklenmemiştir.", "C": "Kasım ayı toplama eklenmemiştir.", "D": "Ocak ayı toplama eklenmemiştir."}, cizim=cz("sütun grafik", "Kabartma hikâyeler", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Kitap seçmek"), ("2", "Metni sesli okuyup kaydetmek"), ("3", "?"), ("4", "Kaydı kütüphaneye teslim etmek")], yon='yatay')
S.append(Q("Görseldeki akışta, görme yetersizliği olan öğrenciler için sesli kitap hazırlayan bir gönüllünün çalışma adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kaydı dinleyip hataları düzeltmek", "Kaydı silip yeniden kitap seçmek", "Kitabın yalnızca ilk sayfasını okumak", "Kaydı kimseyle paylaşmamak"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Hazırlanan bir ürün teslim edilmeden önce kontrol edilir.", "Kayıt yapıldıktan sonra dinlenip hatalar düzeltilmeli, ardından kütüphaneye teslim edilmelidir. Cevap A.",
           {"B": "Kaydı silmek emeği boşa çıkarır.", "C": "Kitabın tamamı okunmalıdır.", "D": "Kayıt kütüphaneye teslim edilecektir."}, cizim=cz("akış", "Sesli kitap hazırlama", "kod (svg)")))

anahtar_s(S, 3602, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
