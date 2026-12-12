from s7_1_2_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", isaret=N(2), bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde bir okulun girişinin yapılan bir düzenlemeden önceki ve sonraki hâli gösterilmiştir.\n\nOkul girişinde yapılan bu düzenleme en çok aşağıdaki ilkelerden hangisini yansıtmaktadır?",
           ["Fırsat eşitliği", "Kuvvetler ayrılığı", "Gizlilik", "Laiklik"], "A", "kolay", "Tip2c", "görselli + ilke", "resim", f"gorseller/{T}_01.svg", "a",
           "Herkesin hizmetlerden eşit yararlanabilmesi için düzenleme yapılır.", "2. panelde girişe rampa ve sarı şerit eklenmiştir. Böylece özel gereksinimli bireyler de okula diğer öğrenciler gibi girebilir; bu, fırsat eşitliğini yansıtır. Cevap A.",
           {"B": "Kuvvetler ayrılığı devlet yönetimiyle ilgilidir.", "C": "Gizlilik kişisel bilgilerin korunmasıyla ilgilidir.", "D": "Laiklik din ve devlet işlerinin ayrılmasıyla ilgilidir."}, cizim=cz("önce/sonra", "Okul girişi (V01)")))

G[f"{T}_02"] = v02()
S.append(Q("Görselde bir kaldırım boyunca döşenmiş sarı hissedilebilir yüzey gösterilmiştir. Görme yetersizliği olan bireyler bu yüzeyi bastonları ve ayaklarıyla hissederek yollarını bulur.\n\nGörseldeki numaralı yerlerden hangileri bu bireyler için tehlike oluşturur?",
           ["1 ve 2", "Yalnız 3", "2 ve 3", "1 ve 3"], "A", "orta", "Tip2b", "görselli + fark etme", "resim", f"gorseller/{T}_02.svg", "a",
           "Hissedilebilir yüzeyin üzeri boş bırakılmalıdır.", "1 numaralı direk ve 2 numaralı çöp kutusu sarı yüzeyin üzerindedir; yüzeyi izleyen kişi bunlara çarpabilir. 3 numaralı yerde yüzey boştur. Cevap A.",
           {"B": "3 numaralı yerde yüzeyin üzeri boştur.", "C": "3 numaralı yer tehlike oluşturmaz.", "D": "3 numaralı yer tehlike oluşturmaz; 2 numaralı çöp kutusu ise yüzeyin üzerindedir."}, cizim=cz("sahne", "Hissedilebilir yüzey (V02)")))

G[f"{T}_03"] = v03()
S.append(Q("Görselde bazı erişilebilirlik simgeleri numaralı kartlarda verilmiştir.\n\nHangi kartlardaki simgelerin üçü de bedensel yetersizliği olan, örneğin tekerlekli sandalye kullanan bireylere yönelik düzenlemeleri gösterir?",
           ["1, 5 ve 6", "2, 3 ve 4", "1, 2 ve 3", "3, 4 ve 5"], "A", "orta", "Tip2d", "görselli + sınıflama", "kart", f"gorseller/{T}_03.svg", "b",
           "Tekerlekli sandalye, asansör ve rampa simgeleri bedensel erişimi gösterir.", "1 numaralı kart tekerlekli sandalyeyi, 5 asansörü, 6 rampayı gösterir; üçü de bedensel yetersizliği olan bireylerin ulaşımını kolaylaştırır. Cevap A.",
           {"B": "2 baston (görme), 3 işitme, 4 kabartma yazı (görme) simgesidir.", "C": "2 ve 3 bedensel yetersizlikle ilgili değildir.", "D": "3 ve 4 bedensel yetersizlikle ilgili değildir."}, cizim=cz("kartlar", "Erişilebilirlik simgeleri (V03)")))

G[f"{T}_04"] = vv("V05", bant={0: "a", 1: "b", 2: "c", 3: "d", 4: "", 5: ""})
S.append(Q("Görselde bir alfabenin ilk dört harfi kabartma noktalarla gösterilmiştir. Bu alfabede her harf, altı noktalık bir hücredeki kabarık noktaların farklı dizilişiyle yazılır.\n\nBu alfabe aşağıdakilerden hangisini sağlamak için geliştirilmiştir?",
           ["Görme yetersizliği olan bireylerin dokunarak okuyup yazabilmesini", "İşitme yetersizliği olan bireylerin el hareketleriyle anlaşabilmesini", "Gizli mesajların başkaları tarafından okunmamasını", "Küçük çocukların sayıları daha kolay öğrenmesini"], "A", "orta", "Tip2a", "görselli + amaç", "kart", f"gorseller/{T}_04.svg", "b",
           "Kabartma (Braille) alfabesi dokunarak okumayı sağlar.", "Kabarık noktalar parmak uçlarıyla hissedilerek okunur. Bu alfabe, görme yetersizliği olan bireylerin okuyup yazabilmesi için geliştirilmiştir. Cevap A.",
           {"B": "El hareketleriyle anlaşma işaret diliyle sağlanır.", "C": "Alfabenin amacı şifreleme değildir.", "D": "Alfabe harfleri göstermektedir; amacı sayı öğretmek değildir."}, cizim=cz("kartlar", "Kabartma alfabe (V05)")))

G[f"{T}_05"] = tablo_svg(["", "Uygulama", "Kimlere yönelik?"], [["1", "Alçak tabanlı otobüs", "Tekerlekli sandalye kullanan bireyler"], ["2", "Sesli kitap", "Görme yetersizliği olan bireyler"], ["3", "Sesli betimlemeli film", "İşitme yetersizliği olan bireyler"], ["4", "Geniş kapılı tuvalet", "Tekerlekli sandalye kullanan bireyler"]], genis=[50, 330, 480], ust="Defne'nin tablosu")
S.append(Q("Defne, özel gereksinimli bireyler için yapılan bazı uygulamaları ve bu uygulamaların kimlere yönelik olduğunu tabloda göstermiştir. Ancak bir satırda hata yapmıştır.\n\nDefne hangi numaralı satırda hata yapmıştır?",
           ["3", "1", "2", "4"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "b",
           "Sesli betimleme, görüntüdeki olayların sözle anlatılmasıdır.", "Sesli betimlemeli filmlerde ekranda olanlar sözle anlatılır; bu uygulama görme yetersizliği olan bireylere yöneliktir. 3. satır hatalıdır. Cevap A.",
           {"B": "Alçak tabanlı otobüse tekerlekli sandalyeyle binmek kolaydır.", "C": "Sesli kitap görme yetersizliği olan bireylere yöneliktir.", "D": "Geniş kapılar tekerlekli sandalyenin geçmesini sağlar."}, cizim=cz("tablo", "Defne'nin tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. girişim", "Belediye, şehir otobüslerine açılır rampa taktırdı.", {}), ("2. girişim", "Okul kütüphanesine sesli ve kabartma yazılı kitaplar alındı.", {}), ("3. girişim", "Parktaki oyun alanı tekerlekli sandalyeyle girilebilecek biçimde yenilendi.", {})], sutun=1, baslik="Haberlerde yer alan girişimler")
S.append(Q("Kartlarda özel gereksinimli bireyler için yapılan bazı girişimler verilmiştir.\n\nBu girişimlerden hangisi doğrudan eğitime erişimi kolaylaştırmaya yöneliktir?",
           ["2. girişim", "1. girişim", "3. girişim", "Hiçbiri"], "A", "kolay", "Tip3k", "görselli + seçme", "kart", f"gorseller/{T}_06.svg", "b",
           "Okul kütüphanesindeki kaynaklar eğitimle ilgilidir.", "Sesli ve kabartma yazılı kitaplar, görme yetersizliği olan öğrencilerin okuldaki kaynaklardan yararlanmasını sağlar. Cevap A.",
           {"B": "Otobüs rampası ulaşımı kolaylaştırır.", "C": "Oyun alanı oyun ve sosyal hayata katılımı kolaylaştırır.", "D": "2. girişim eğitime yöneliktir."}, cizim=cz("kartlar", "Girişimler", "kod (svg)")))

S.append(Q("Fırsat eşitliğiyle ilgili şu ifadeler verilmiştir:\n\nI. Herkesin eğitim, sağlık ve ulaşım gibi haklardan eşit biçimde yararlanabilmesidir.\nII. Herkese, ihtiyacına bakılmaksızın her durumda tamamen aynı şeyin verilmesidir.\nIII. Özel gereksinimli bireyler için gerekli düzenlemelerin yapılmasını gerektirir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + kavram", "metin", None, "a",
           "Fırsat eşitliği, ihtiyaca göre destekle haklara eşit erişimdir.", "Fırsat eşitliği herkesin haklardan eşit yararlanabilmesidir (I); bunun için özel gereksinimli bireylere uygun düzenlemeler yapılır (III). Herkese aynı şeyin verilmesi (II) her zaman eşit fırsat sağlamaz. Cevap C.",
           {"A": "III de doğrudur.", "B": "II yanlıştır; ihtiyaçlar farklı olabilir.", "D": "II yanlıştır."}))

S.append(Q("Aşağıdakilerden hangisi özel gereksinimli bireylerin toplumsal hayata katılımını kolaylaştıran bir uygulama değildir?",
           ["Özel gereksinimli bireyler için ayrılan park yerlerine başka araçların park etmesi", "Yaya geçitlerinde sesli trafik ışıkları kullanılması", "Kamu binalarının girişlerine rampa yapılması", "Okullarda işaret dili kursları açılması"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Ayrılan park yerlerinin işgal edilmesi erişimi engeller.", "Özel gereksinimli bireyler için ayrılan park yerlerine başka araçların park etmesi, bu bireylerin ulaşımını zorlaştırır. Diğerleri katılımı kolaylaştırır. Cevap A.",
           {"B": "Sesli trafik ışığı görme yetersizliği olan bireylerin güvenle karşıya geçmesini sağlar.", "C": "Rampa tekerlekli sandalye kullananların binaya girmesini sağlar.", "D": "İşaret dili işitme yetersizliği olan bireylerle iletişimi kolaylaştırır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Emir", "Fırsat eşitliği yalnızca devletin işidir; biz öğrencilerin yapabileceği hiçbir şey yoktur.", dict(kiz=False, giysi=PAL[0], sac=1))])
S.append(Q("Görselde Emir'in fırsat eşitliğiyle ilgili düşüncesi verilmiştir. Emir'in düşüncesi yanlıştır.\n\nEmir'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Fırsat eşitliğini sürdürmek için bireylere de görev düşer; örneğin özel gereksinimli arkadaşlarımızı oyunlara ve etkinliklere katabiliriz.", "Özel gereksinimli bireylere yalnızca aileleri yardım etmelidir.", "Öğrenciler bu konuda yalnızca devletin yaptıklarını beklemelidir.", "Fırsat eşitliği yalnızca yetişkinleri ilgilendirir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "a",
           "Fırsat eşitliği toplumun tüm bireylerinin katkısıyla sürer.", "Devletin yanında bireyler de fırsat eşitliğine katkı sağlayabilir; özel gereksinimli arkadaşlarını etkinliklere katmak bunun bir örneğidir. Cevap A.",
           {"B": "Toplumun bütün bireylerinin sorumluluğu vardır.", "C": "Öğrenciler de katkı sağlayabilir.", "D": "Fırsat eşitliği çocukları da ilgilendirir."}, cizim=cz("konuşma balonu", "Emir'in düşüncesi", "kod (svg)")))

S.append(Q("Bazı televizyon kanalları, haber programlarında konuşulanları ekranın köşesinde işaret diliyle aktaran bir tercümana yer vermektedir.\n\nBu uygulama hiç yapılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["İşitme yetersizliği olan bireyler haberlere ulaşmakta zorlanırdı.", "Görme yetersizliği olan bireyler haberleri daha kolay izlerdi.", "Haber programları hiç yayımlanmazdı.", "Bütün izleyiciler haberleri daha iyi anlardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "İşaret dili tercümanı işitme yetersizliği olan bireylerin bilgiye erişimini sağlar.", "İşaret dili tercümanı olmasaydı işitme yetersizliği olan bireyler haberlerde konuşulanları anlamakta zorlanırdı. Cevap A.",
           {"B": "İşaret dili tercümanı görme yetersizliğiyle ilgili değildir.", "C": "Haberler yine yayımlanırdı.", "D": "İşitme yetersizliği olan izleyiciler daha az anlardı."}))

S.append(Q("Bir okulda \"Farkındalık Günü\" düzenlenmiştir. Öğrenciler gözleri bantlı olarak koridorda yürümeyi denemiş, ardından görme yetersizliği olan bir konuşmacıyı dinlemiştir. Etkinlikten sonra, görme yetersizliği olan sınıf arkadaşlarına ders kitaplarını sesli okumak için gönüllü olan öğrenci sayısı artmıştır.\n\nBu bilgilerden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Empati kurmaya yönelik etkinlikler, özel gereksinimli bireylere yönelik duyarlılığı artırabilir.", "Okulda görme yetersizliği olan öğrenci sayısı ilerleyen yıllarda artabilir; çünkü gönüllü olan öğrenci sayısı artmıştır.", "Gönüllü sayısının artmasının tek nedeni konuşmacıdır; gözleri bantlı yürüme deneyiminin bu sonuçta hiçbir etkisi olmamıştır.", "Bu tür etkinlikler yalnızca görme yetersizliğiyle ilgili olabilir; diğer özel gereksinimler için farkındalık etkinliği düzenlenemez."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Farkındalık etkinlikleri empatiyi ve duyarlılığı artırır.", "Öğrenciler etkinlikle görme yetersizliğini daha iyi anlamış ve arkadaşlarına yardım etmek isteyenler artmıştır. Bu, empati etkinliklerinin duyarlılığı artırabileceğini gösterir. Cevap A.",
           {"B": "Gönüllü sayısı ile özel gereksinimli öğrenci sayısı arasında böyle bir ilişki yoktur; metne dayanmaz.", "C": "Tek neden olduğu söylenemez; iki etkinlik birlikte etkili olmuş olabilir.", "D": "Farklı özel gereksinimler için de farkındalık etkinlikleri yapılabilir."}))

S.append(Q("Fiziksel çevrenin, ulaşım araçlarının ve bilgi kaynaklarının özel gereksinimli bireyler de dâhil olmak üzere herkes tarafından kolayca kullanılabilir olmasına ne ad verilir?",
           ["Erişilebilirlik", "Dayanışma", "Hoşgörü", "Empati"], "A", "orta", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Erişilebilirlik fırsat eşitliğinin önemli bir koşuludur.", "Çevrenin, ulaşımın ve bilginin herkes tarafından kolayca kullanılabilmesine erişilebilirlik denir. Cevap A.",
           {"B": "Dayanışma, insanların birbirine yardım etmesidir.", "C": "Hoşgörü, farklılıklara saygı göstermektir.", "D": "Empati, kendini başkasının yerine koymaktır."}))

G[f"{T}_13"] = sutun_grafik("Bir ilçede erişilebilir hâle getirilen bina sayısı", ["2022", "2023", "2024", "2025"], [12, 20, 32, 45], eksen="Bina sayısı", ymax=50, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir ilçede rampa, asansör ve hissedilebilir yüzey gibi düzenlemelerle erişilebilir hâle getirilen bina sayısının yıllara göre değişimi gösterilmiştir.\n\n2023 yılından 2025 yılına kadar erişilebilir bina sayısı kaç artmıştır?",
           ["25", "33", "45", "13"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Artış, son değerden ilk değerin çıkarılmasıyla bulunur.", "2025'te 45, 2023'te 20 bina vardır; 45 − 20 = 25. Cevap A.",
           {"B": "2022'den 2025'e olan artıştır.", "C": "2025 yılındaki bina sayısıdır.", "D": "2024'ten 2025'e olan artıştır."}, cizim=cz("sütun grafik", "Erişilebilir binalar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Okuldaki sorunları belirlemek"), ("2", "Benzer uygulamaları incelemek"), ("3", "?"), ("4", "Okul yönetimine sunmak")], yon='yatay')
S.append(Q("Görseldeki akışta, okullarını özel gereksinimli öğrenciler için daha erişilebilir hâle getirmek isteyen bir öğrenci kulübünün çalışma adımları gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Okula uygun yeni fikirler üretmek", "Çalışmayı yarıda bırakmak", "Sorunları görmezden gelmek", "Başka okulların uygulamalarını hiç incelememek"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Sorun ve örnekler incelendikten sonra yeni fikir üretilir.", "Kulüp sorunları belirleyip benzer uygulamaları inceledikten sonra okula uygun fikirler üretmeli, ardından bunları yönetime sunmalıdır. Cevap A.",
           {"B": "Çalışmayı bırakmak önerilerin sunulmasını engeller.", "C": "Sorunlar zaten 1. adımda belirlenmiştir.", "D": "Benzer uygulamalar 2. adımda incelenmiştir."}, cizim=cz("akış", "Kulüp çalışması", "kod (svg)")))

anahtar_s(S, 3601, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
