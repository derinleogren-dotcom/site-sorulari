from s7_1_2_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = v02()
S.append(Q("Görselde bir kaldırım boyunca döşenmiş sarı hissedilebilir yüzey gösterilmiştir. 1 numara bir direği, 2 numara bir çöp kutusunu, 3 numara yüzeyin boş bir bölümünü göstermektedir. Görselde yürüyen Zehra, bu kaldırımla ilgili belediyeye bir öneri yazmak istemektedir.\n\nZehra'nın yazacağı en uygun öneri aşağıdakilerden hangisidir?",
           ["Direğin ve çöp kutusunun sarı yüzeyin dışına taşınması", "Sarı yüzeyin tamamen sökülmesi", "Sarı yüzeyin üzerine daha çok çöp kutusu konması", "3 numaralı bölüme de bir direk dikilmesi"], "A", "orta", "Tip2c", "görselli + çözüm", "resim", f"gorseller/{T}_01.svg", "c",
           "Hissedilebilir yüzeyin üzeri engelsiz olmalıdır.", "Direk (1) ve çöp kutusu (2) yüzeyin üzerindedir ve görme yetersizliği olan bireyler için tehlike oluşturur. Bunların yüzeyin dışına taşınması sorunu çözer. Cevap A.",
           {"B": "Yüzeyi sökmek görme yetersizliği olan bireylerin yol bulmasını engeller.", "C": "Yeni çöp kutuları yeni engeller oluşturur.", "D": "Boş bölüme direk dikmek yeni bir engel oluşturur."}, cizim=cz("sahne", "Hissedilebilir yüzey (V02)")))

G[f"{T}_02"] = vv("V04")
S.append(Q("Görselde bir şehir otobüsünün orta kapısında açılan rampa gösterilmiştir. Bir grup öğrenci bu uygulamayı inceleyerek okulları için bir öneri geliştirmek istemektedir.\n\nÖğrencilerin bu uygulamadan yola çıkarak geliştirebileceği en uygun öneri aşağıdakilerden hangisidir?",
           ["Okul servislerinin de rampalı ya da alçak tabanlı araçlardan seçilmesi", "Okul servislerinin yalnızca merdivenli araçlardan seçilmesi", "Tekerlekli sandalye kullanan öğrencilerin servise binmemesi", "Otobüs duraklarının okuldan uzağa taşınması"], "A", "orta", "Tip3g", "görselli + uyarlama", "resim", f"gorseller/{T}_02.svg", "b",
           "Benzer girişimler incelenerek kendi çevremize uygun fikirler üretilir.", "Otobüs rampası, tekerlekli sandalye kullananların toplu taşımaya binmesini sağlar. Aynı fikir okul servislerine uyarlanabilir. Cevap A.",
           {"B": "Merdivenli araçlar erişimi zorlaştırır.", "C": "Bu öneri öğrencinin ulaşım hakkını kısıtlar.", "D": "Durakları uzaklaştırmak ulaşımı zorlaştırır."}, cizim=cz("sahne", "Otobüs rampası (V04)")))

G[f"{T}_03"] = vv("V09", isaret={0: "1", 1: "2", 2: "3"})
S.append(Q("Görselde dört katlı bir binanın kesiti gösterilmiştir. 1 numara merdivenleri, 2 numara asansörü, 3 numara giriş rampasını göstermektedir. Binanın girişi zeminden biraz yüksektedir ve girişe rampayla çıkılmaktadır.\n\nHangi numaralı düzenleme olmasaydı tekerlekli sandalye kullanan bir kişi binaya hiç giremezdi?",
           ["3", "1", "2", "1 ve 2"], "A", "orta", "Tip2b", "görselli + varsayım", "kesit", f"gorseller/{T}_03.svg", "a",
           "Yüksek girişlere tekerlekli sandalyeyle rampadan ulaşılır.", "Giriş kapısı zeminden yüksek olduğu için tekerlekli sandalye kullanan kişi binaya ancak rampadan (3) girebilir. Asansör binanın içindedir. Cevap A.",
           {"B": "Merdivenler tekerlekli sandalyeyle kullanılamaz.", "C": "Asansör binanın içindedir; girişi sağlamaz.", "D": "Bu düzenlemeler girişi sağlamaz."}, cizim=cz("kesit", "Bina erişilebilirliği (V09)")))

G[f"{T}_04"] = v11(["Kitap okuma", "Afiş hazırlama", "Resim", "Spor"])
S.append(Q("Bir okulda düzenlenen farkındalık haftasında öğrenciler, özel gereksinimli arkadaşlarıyla birlikte yapılacak etkinliklere gönüllü olmuştur. Resimli grafikte etkinliklere göre gönüllü öğrenci sayıları gösterilmiştir. Her simge 2 öğrenciyi, yarım simge 1 öğrenciyi gösterir.\n\nEtkinliklere toplam kaç öğrenci gönüllü olmuştur?",
           ["26", "13", "24", "28"], "A", "orta", "Tip5b", "resimli grafik + işlem", "grafik", f"gorseller/{T}_04.svg", "a",
           "Simge sayısı anahtardaki değerle çarpılır.", "Kitap okuma 8, afiş 6, resim 5, spor 7 öğrencidir. 8 + 6 + 5 + 7 = 26. Cevap A.",
           {"B": "Toplam simge sayısıdır; 2 ile çarpılmamıştır.", "C": "Yarım simgeler hesaba katılmamıştır.", "D": "Yarım simgeler tam simge gibi sayılmıştır."}, cizim=cz("resimli grafik", "Gönüllüler (V11)")))

G[f"{T}_05"] = karsilastir(("Uygun davranışlar", ["Yardım etmeden önce izin istemek", "Kişinin kendisiyle konuşmak", "?"]), ("Uygun olmayan davranışlar", ["Hissedilebilir yüzeye bisiklet bırakmak", "Ayrılmış park yerine park etmek"]))
S.append(Q("Görselde özel gereksinimli bireylere yönelik bazı davranışlar \"uygun\" ve \"uygun olmayan\" olarak gruplandırılmıştır. Bir yer boş bırakılmıştır.\n\nBoş bırakılan yere aşağıdakilerden hangisi yazılabilir?",
           ["Rampaların önünü boş bırakmak", "Bir kişinin bastonuna izinsiz dokunmak", "Tekerlekli sandalyeyi izin almadan itmek", "Asansörü ihtiyacı olanlara bırakmamak"], "A", "orta", "Tip4c", "görselli + sınıflama", "tablo", f"gorseller/{T}_05.svg", "a",
           "Uygun davranışlar özel gereksinimli bireylerin bağımsızlığına saygı gösterir.", "Rampaların önünü boş bırakmak, tekerlekli sandalye kullananların rampayı kullanabilmesini sağlar. Diğerleri uygun olmayan davranışlardır. Cevap A.",
           {"B": "İzinsiz dokunmak kişinin bağımsızlığına saygısızlıktır.", "C": "İzin almadan itmek uygun değildir.", "D": "Asansörü bırakmamak erişimi engeller."}, cizim=cz("karşılaştırma", "Uygun ve uygun olmayan davranışlar", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Ali", "Törenleri tamamen kaldıralım.", {}), ("Defne", "Konuşmaları aynı anda ekrana yazılı olarak yansıtalım.", {}), ("Emre", "Hoparlörlerin sesini sonuna kadar açalım.", {}), ("Elif", "O arkadaşımız törenlere katılmasın.", {})], sutun=2, baslik="Dört öğrencinin önerisi")
S.append(Q("Kartlarda, okul törenlerinde konuşmaları anlayamayan işitme yetersizliği olan bir öğrenci için dört öğrencinin önerileri verilmiştir.\n\nHangi öğrencinin önerisi hem sorunu çözer hem de fırsat eşitliğini destekler?",
           ["Defne", "Ali", "Emre", "Elif"], "A", "orta", "Tip3k", "görselli + karar", "kart", f"gorseller/{T}_06.svg", "c",
           "Çözüm, kimseyi dışlamadan sorunun nedenini gidermelidir.", "Konuşmaların ekrana yazılması, işitme yetersizliği olan öğrencinin töreni diğerleriyle birlikte takip etmesini sağlar. Cevap A.",
           {"B": "Törenleri kaldırmak herkesi etkinlikten mahrum bırakır.", "C": "İşitme yetersizliğinde sesi açmak her zaman çözüm değildir; diğerlerini de rahatsız eder.", "D": "Bu öneri öğrenciyi dışlar."}, cizim=cz("kartlar", "Öneriler", "kod (svg)")))

S.append(Q("Özel gereksinimli bireylere yönelik bazı girişimler şunlardır:\n\nI. Sesli kitapların bulunduğu kütüphaneler\nII. İlaç kutularının üzerine kabartma yazı eklenmesi\nIII. Kapı zilinin sesle birlikte ışıkla da uyarı vermesi\n\nBu girişimlerden hangileri görme yetersizliği olan bireylere yöneliktir?",
           ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "b",
           "Görme yetersizliği olan bireyler için ses ve dokunma kullanılır.", "Sesli kitaplar (I) ve kabartma yazılı ilaç kutuları (II) görme yetersizliği olan bireylere yöneliktir. Işıklı kapı zili (III) işitme yetersizliği olan bireyler içindir. Cevap C.",
           {"A": "II de görme yetersizliğine yöneliktir.", "B": "I de görme yetersizliğine yöneliktir.", "D": "III işitme yetersizliğine yöneliktir."}))

S.append(Q("Aşağıdakilerden hangisi fırsat eşitliğinin sürdürülmesinde biz öğrencilerin yerine getirebileceği sorumluluklardan biri değildir?",
           ["Özel gereksinimli bireylerin haklarıyla ilgili yasa çıkarmak", "Toplu taşımada öncelikli koltukları ihtiyacı olanlara bırakmak", "Özel gereksinimli arkadaşlarımızı oyunlara katmak", "İşaret dilinin temel sözcüklerini öğrenmek"], "A", "orta", "Tip3a", "olumsuz + sorumluluk", "metin", None, "a",
           "Yasa yapma yetkisi Türkiye Büyük Millet Meclisine aittir.", "Yasa çıkarmak öğrencilerin değil, Türkiye Büyük Millet Meclisinin görevidir. Diğerleri öğrencilerin yapabileceği davranışlardır. Cevap A.",
           {"B": "Öncelikli koltukları bırakmak bireysel bir sorumluluktur.", "C": "Arkadaşları oyunlara katmak bireysel bir sorumluluktur.", "D": "İşaret dili öğrenmek iletişimi kolaylaştırır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Kaan", "İşaret dili bütün dünyada tamamen aynıdır.", dict(kiz=False, giysi=PAL[4], sac=1))])
S.append(Q("Görselde Kaan'ın işaret diliyle ilgili düşüncesi verilmiştir. Kaan'ın düşüncesi yanlıştır.\n\nKaan'ın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["İşaret dilleri ülkelere göre farklılık gösterir; ülkemizde Türk İşaret Dili kullanılır.", "İşaret dili yalnızca öğretmenler tarafından kullanılır.", "İşaret dilinin hiçbir kuralı yoktur.", "İşaret dili yalnızca yazılı olarak kullanılır."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Her ülkenin kendine özgü işaret dili olabilir.", "Konuşulan diller gibi işaret dilleri de ülkelere göre farklıdır. Ülkemizde Türk İşaret Dili kullanılmaktadır. Cevap A.",
           {"B": "İşaret dilini herkes öğrenip kullanabilir.", "C": "İşaret dillerinin kendi kuralları vardır.", "D": "İşaret dili el, yüz ve beden hareketleriyle kullanılır."}, cizim=cz("konuşma balonu", "Kaan'ın düşüncesi", "kod (svg)")))

S.append(Q("Bazı binalardaki asansörlerde, asansör her durduğunda hangi katta olunduğu sesli olarak duyurulmaktadır.\n\nAsansörlerde bu sesli duyuru olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Görme yetersizliği olan bireyler hangi katta olduklarını anlamakta zorlanırdı.", "İşitme yetersizliği olan bireyler asansörü kullanamazdı.", "Asansörler daha hızlı çalışırdı.", "Binalarda merdivene hiç ihtiyaç kalmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Sesli duyurular görme yetersizliği olan bireylere bilgi sağlar.", "Sesli duyuru olmasaydı kat göstergesini göremeyen bireyler hangi katta olduklarını anlamakta zorlanırdı. Cevap A.",
           {"B": "İşitme yetersizliği olan bireyler göstergeyi görerek asansörü kullanabilir.", "C": "Sesli duyuru asansörün hızını etkilemez.", "D": "Merdiven ihtiyacı sesli duyuruyla ilgili değildir."}))

S.append(Q("Bir belediye, özel gereksinimli bireyler için evlerinden istedikleri yere götüren rampalı bir taşıma hizmeti başlatmıştır. Hizmetten randevuyla yararlanılmaktadır. Bir yıl içinde hizmeti kullananların sayısı artmış, kullanıcılar hastane ve okul ziyaretlerinin kolaylaştığını belirtmiştir.\n\nBu bilgilerden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Ulaşım desteği, özel gereksinimli bireylerin sağlık ve eğitim gibi hizmetlere ulaşmasını kolaylaştırabilir.", "Şehirdeki trafik sıkışıklığı da azalmış olabilir; çünkü özel gereksinimli bireyler artık bu taşıma hizmetini kullanmaktadır.", "Kullanıcı sayısının artmasının tek nedeni randevu sistemidir; araçların rampalı olmasının bu sonuçta hiçbir etkisi olmamıştır.", "Özel gereksinimli bireyler artık yalnızca bu hizmeti kullanmalıdır; şehir otobüslerine hiçbir düzenleme yapılmasına gerek yoktur."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Ulaşım, diğer haklara erişimin ön koşuludur.", "Kullanıcılar hastane ve okula ulaşmalarının kolaylaştığını belirtmiştir. Bu, ulaşım desteğinin diğer hizmetlere erişimi kolaylaştırabileceğini gösterir. Cevap A.",
           {"B": "Metinde trafikle ilgili bir bilgi yoktur; bu çıkarım metne dayanmaz.", "C": "Rampalı araçlar da etkilidir; tek neden gösterilemez.", "D": "Toplu taşımanın da erişilebilir olması gerekir."}))

S.append(Q("Özel gereksinimli sporcuların katıldığı, dört yılda bir Olimpiyat Oyunları'ndan sonra düzenlenen uluslararası spor organizasyonuna ne ad verilir?",
           ["Paralimpik Oyunları", "Akdeniz Oyunları", "Kış Olimpiyatları", "Gençlik Olimpiyatları"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "b",
           "Paralimpik Oyunları sporda fırsat eşitliğinin önemli bir örneğidir.", "Özel gereksinimli sporcuların yarıştığı uluslararası organizasyona Paralimpik Oyunları denir. Cevap A.",
           {"B": "Akdeniz Oyunları Akdeniz ülkelerinin katıldığı oyunlardır.", "C": "Kış Olimpiyatları kış sporlarına yöneliktir.", "D": "Gençlik Olimpiyatları genç sporculara yöneliktir."}))

G[f"{T}_13"] = sutun_grafik("Bir kütüphanedeki sesli kitap sayısı", ["2022", "2023", "2024", "2025"], [40, 55, 80, 120], eksen="Kitap sayısı", ymax=130, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir kütüphanedeki sesli kitap sayısının yıllara göre değişimi gösterilmiştir.\n\n2025 yılındaki sesli kitap sayısı, 2022 yılındakinin kaç katıdır?",
           ["3", "80", "160", "2"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Kaç katı olduğu bölme işlemiyle bulunur.", "2025'te 120, 2022'de 40 sesli kitap vardır; 120 : 40 = 3. Cevap A.",
           {"B": "İki değerin farkıdır.", "C": "İki değerin toplamıdır.", "D": "2024 ile 2022 karşılaştırılmıştır."}, cizim=cz("sütun grafik", "Sesli kitaplar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Özel gereksinimli arkadaşlarla tanışmak"), ("2", "Onların isteklerini dinlemek"), ("3", "?"), ("4", "Etkinliği birlikte yapmak")], yon='yatay')
S.append(Q("Görseldeki akışta bir sınıfın \"dayanışma günü\" hazırlığının adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Herkesin katılabileceği bir etkinlik planlamak", "Etkinliği yalnızca bazı öğrencilere açmak", "İstekleri dinledikten sonra unutmak", "Etkinliği hiç yapmamak"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Etkinlikler herkesin katılımına uygun planlanmalıdır.", "İstekler dinlendikten sonra herkesin katılabileceği bir etkinlik planlanır ve etkinlik birlikte yapılır. Cevap A.",
           {"B": "Bu öneri bazı öğrencileri dışlar.", "C": "İstekler planlamada kullanılmalıdır.", "D": "Etkinlik 4. adımda yapılmaktadır."}, cizim=cz("akış", "Dayanışma günü", "kod (svg)")))

anahtar_s(S, 3605, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
