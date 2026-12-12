from s6_2_2_ortak import *
G = {}; S = []; T = "T05"
IKLIM = {0: "Karadeniz iklimi", 1: "Akdeniz iklimi", 2: "Geçiş iklimi", 3: "Karasal iklim"}

G[f"{T}_01"] = vv("V01", bant=IKLIM, isaret=N(4))
S.append(Q("Haritada Türkiye'deki iklim tipleri renklerle, bazı yerler de numaralarla gösterilmiştir.\n\n1 numaralı yerde geleneksel evlerin yapımında en çok kullanılan malzeme ve çatı biçimi aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["Ahşap · Yağmur suyunun akması için eğimli çatı", "Kerpiç · Üzeri toprakla örtülü düz dam", "Ahşap · Üzerinde su biriken düz dam", "Kerpiç · Yağmur suyunun akması için eğimli çatı"], "A", "orta", "Tip2b", "görselli + ilişki", "harita", f"gorseller/{T}_01.svg", "b",
           "Konutların malzemesi ve çatı biçimi iklime ve çevredeki kaynaklara göre değişir.", "1 numaralı yer her mevsim yağışlı Karadeniz iklimindedir. Ormanlar geniş olduğu için ahşap kullanılır; bol yağış nedeniyle çatılar eğimlidir. Cevap A.",
           {"B": "Kerpiç ve düz dam az yağışlı iç kesimlerde yaygındır.", "C": "Bol yağış alan yerde düz dam su biriktirir.", "D": "Kerpiç bol yağışlı yerde dayanıksızdır; ağaç bol olduğu için ahşap kullanılır."}, cizim=cz("harita", "İklim tipleri (V01)")))

G[f"{T}_02"] = vv("V02", bant={0: "Alçak", 1: "Orta yükselti", 2: "Yüksek"})
S.append(Q("Haritada Türkiye'nin yükselti basamakları renklerle gösterilmiştir.\n\nYükseltinin en fazla olduğu kahverengi alanda aşağıdakilerden hangisi beklenir?",
           ["Kışların uzun ve sert geçmesi, nüfusun seyrek olması", "Kışların ılık geçmesi ve seracılığın yaygın olması", "Kışların ılık geçmesi, nüfusun çok yoğun olması", "Her mevsim yağış görülmesi ve çay tarımının yaygın olması"], "A", "orta", "Tip4b", "görselli + yorum", "harita", f"gorseller/{T}_02.svg", "b",
           "Yükselti arttıkça sıcaklık düşer; sert iklim nüfusu azaltır.", "Kahverengi alan Doğu Anadolu'dur. Yükselti fazla olduğu için kışlar uzun ve serttir; nüfus seyrektir. Cevap A.",
           {"B": "Seracılık ılık kıyılarda yapılır.", "C": "Yüksek yerlerde kışlar soğuktur.", "D": "Çay Doğu Karadeniz kıyılarında yetişir."}, cizim=cz("harita", "Yükselti basamakları (V02)")))

G[f"{T}_03"] = vv("V06", bant={**V06B, 9: "", 10: ""}, kutu=[(990, 66, 160, 44, "2300 mm", True, 32), (1170, 373, 160, 44, "1100 mm", True, 32), (1350, 573, 160, 44, "320 mm", True, 32)])
S.append(Q("Görseldeki haritada Rize (yeşil), Antalya (turuncu) ve Konya (sarı) gösterilmiş, grafikte bu illerin yaklaşık yıllık yağış miktarları (mm) verilmiştir.\n\nGrafiğe göre Konya'nın yıllık yağışı Rize'nin yıllık yağışından yaklaşık kaç mm azdır?",
           ["Yaklaşık 2000 mm", "Yaklaşık 1100 mm", "Yaklaşık 800 mm", "Yaklaşık 300 mm"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_03.svg", "a",
           "Grafikte sütun boyları eksendeki değerlerle okunur.", "Rize'nin sütunu yaklaşık 2300, Konya'nınki yaklaşık 300 mm'dir. Aradaki fark yaklaşık 2000 mm'dir. Cevap A.",
           {"B": "Bu değer yaklaşık olarak Antalya'nın yağışıdır.", "C": "Bu değer Antalya ile Konya arasındaki farka yakındır.", "D": "Bu değer yaklaşık olarak Konya'nın yağışıdır."}, cizim=cz("harita + sütun", "Yağış karşılaştırması (V06)")))

G[f"{T}_04"] = vv("V10", isaret={0: "1", 1: "2"}, bant={0: "Önce", 1: "Sonra"})
S.append(Q("Görselde bir vadinin baraj yapılmadan önceki (1) ve sonraki (2) hâli gösterilmiştir.\n\nBu değişikliğin vadide yaşayanlar için olumlu sonucu aşağıdakilerden hangisidir?",
           ["Elektrik üretilmesi ve barajın suyuyla tarlaların sulanabilmesi", "Akarsuyun eski yatağına geri dönmesi", "Bazı tarım alanlarının baraj gölünün altında kalması", "Vadide yağışın tamamen kesilmesi"], "A", "orta", "Tip4d", "görselli + değerlendirme", "resim", f"gorseller/{T}_04.svg", "b",
           "Barajlar elektrik üretimi ve sulama sağlar; bazı olumsuz sonuçları da vardır.", "2. görselde baraj, göl ve enerji hatları vardır. Baraj elektrik üretir ve tarım alanlarının sulanmasını sağlar. Cevap A.",
           {"B": "Akarsuyun önü kesilmiş, eski hâline dönmemiştir.", "C": "Tarım alanlarının su altında kalması olumsuz bir sonuçtur.", "D": "Baraj yağışı kesmez."}, cizim=cz("önce-sonra", "Baraj (V10)")))

G[f"{T}_05"] = tablo_svg(["No", "Doğal afet", "Etkili olan doğal özellik"], [["1", "Heyelan", "Eğimli arazi ve bol yağış"], ["2", "Sel", "Kısa sürede çok yağış"], ["3", "Çığ", "Sıcak ve kurak yazlar"], ["4", "Deprem", "Fay hatları"]], genis=[90, 300, 610], ust="Selin'in tablosu")
S.append(Q("Selin, bazı doğal afetleri ve bu afetlerde etkili olan doğal özellikleri bir tabloya yazmıştır.\n\nTablonun hangi satırında hata yapılmıştır?",
           ["3", "1", "2", "4"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "b",
           "Doğal afetler belirli doğal koşullarda ortaya çıkar.", "Çığ, dik yamaçlarda biriken karın kaymasıdır; kar yağışı fazla, yamaçları dik yerlerde görülür. Sıcak ve kurak yazlarla ilgisi yoktur. Cevap A.",
           {"B": "Heyelan eğimli ve yağışlı yerlerde görülür.", "C": "Sel kısa sürede düşen çok yağışla oluşur.", "D": "Depremler fay hatları üzerinde olur."}, cizim=cz("tablo", "Afet-doğal özellik", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1", "Akarsu", {}), ("2", "Köprü", {}), ("3", "Dağ", {}), ("4", "Okul", {}), ("5", "Orman", {}), ("6", "Kereste fabrikası", {})], sutun=3, numara=False, baslik="Çevre ögeleri")
S.append(Q("Görseldeki kartlarda bazı çevre ögeleri verilmiştir. Bir doğal çevre ögesi, bu ögeye bağlı olarak yapılan bir beşerî ögeyle eşleştirilecektir.\n\nDoğru eşleştirilmiş iki çift aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["1-2 ve 5-6", "1-3 ve 4-6", "2-4 ve 3-5", "3-5 ve 2-6"], "A", "orta", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_06.svg", "b",
           "İnsanlar doğal çevre ögelerine bağlı olarak beşerî ögeler oluşturur.", "Akarsuyun üzerinden geçmek için köprü yapılır (1-2). Ormandan sağlanan ağaç kereste fabrikasında işlenir (5-6). Cevap A.",
           {"B": "1 ve 3 doğal ögedir; 4 ile 6 arasında böyle bir ilişki yoktur.", "C": "2 ve 4 beşerî, 3 ve 5 doğal ögedir.", "D": "3 ve 5 doğal ögedir; köprü ile fabrika beşerîdir."}, cizim=cz("kartlar", "Çevre ögeleri", "kod (svg)")))

S.append(Q("Bir ilin bazı özellikleri şunlardır:\n\nI. Yükseltisi yaklaşık 1800 metredir.\nII. Yazları serin geçer.\nIII. Kış sporları turizmi gelişmiştir.\nIV. Kışın kar yerde uzun süre kalır.\n\nBu özelliklerden hangileri beşerî çevre özelliğidir?",
           ["Yalnız III", "I ve II", "III ve IV", "I, II ve IV"], "A", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "a",
           "İnsan etkinlikleri beşerî, yükselti ve iklim doğal çevre özelliğidir.", "Kış sporları turizmi (III) insanların etkinliğidir; beşerîdir. Yükselti (I), serin yaz (II) ve karın uzun süre kalması (IV) doğaldır. Cevap A.",
           {"B": "I ve II doğal çevre özelliğidir.", "C": "IV doğal çevre özelliğidir.", "D": "Bunlar doğal çevre özellikleridir."}))

S.append(Q("Akdeniz kıyılarında turizm çok gelişmiştir.\n\nAşağıdakilerden hangisi Akdeniz kıyılarında turizmin gelişmesini sağlayan doğal etkenlerden biri DEĞİLDİR?",
           ["Havalimanlarının bulunması", "Yazların sıcak ve güneşli geçmesi", "Kıyıların uzun kumsallarla kaplı olması", "Deniz suyunun ılık olması"], "A", "kolay", "Tip3a", "olumsuz + sınıflama", "metin", None, "b",
           "Havalimanı gibi ulaşım olanakları beşerî etkenlerdir.", "Havalimanı insan yapımıdır; beşerî bir etkendir. Güneşli yaz, kumsal ve ılık deniz doğal etkenlerdir. Cevap A.",
           {"B": "Sıcak ve güneşli yaz doğal bir etkendir.", "C": "Kumsallar doğal bir etkendir.", "D": "Deniz suyunun ılık olması doğal bir etkendir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Selin", "Bizim kasabada evler kıyıdaki geniş düzlükte, bir arada kurulmuş.", dict(kiz=True, giysi=PAL[1], sac=2)),
                         ("Ali", "Bizim köyde evler dik yamaçlara, birbirinden uzak kurulmuş.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde Selin ve Ali'nin yaşadıkları yerleri anlattıkları konuşmalar verilmiştir.\n\nAli'nin köyünde evlerin birbirinden uzak olmasının en önemli nedeni aşağıdakilerden hangisidir?",
           ["Arazinin eğimli ve engebeli olması", "Kıyıdaki düzlüğün çok geniş olması", "Köyde fabrikaların çok olması", "Köyün ikliminin çok kurak olması"], "A", "kolay", "Tip3k", "görselli + çıkarım", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Engebeli yerlerde düz alan az olduğu için evler dağınık kurulur.", "Ali evlerin dik yamaçlarda olduğunu söylemiştir. Eğimli arazide düz alan az olduğundan evler birbirinden uzak kurulur. Cevap A.",
           {"B": "Geniş düzlük Selin'in kasabasında vardır ve toplu yerleşmeye yol açar.", "C": "Ali fabrikadan söz etmemiştir.", "D": "Ali iklimden söz etmemiştir."}, cizim=cz("konuşma balonu", "Toplu-dağınık yerleşme", "kod (svg)")))

S.append(Q("İç Anadolu'da yazlar sıcak ve kurak geçer. Bu yüzden bazı ovalarda tarlalar kanallarla sulanır.\n\nBu sulama kanalları yapılmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Kurak yazlarda sulama isteyen ürünlerin azalması", "Kışların daha ılık geçmesi", "Ovaların yükseltisinin artması", "Çay tarımının yaygınlaşması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "İnsanlar sulama ile doğal koşulların olumsuz etkisini azaltır.", "Sulama, yaz kuraklığında suya ihtiyaç duyan ürünlerin yetişmesini sağlar. Kanallar olmasaydı bu ürünler azalırdı. Cevap A.",
           {"B": "Sulama kış sıcaklığını değiştirmez.", "C": "Sulama yükseltiyi değiştirmez.", "D": "Çay bol yağışlı Karadeniz'de yetişir."}))

S.append(Q("Zonguldak, Karadeniz kıyısında nüfusu yoğun bir ildir.\n\nZonguldak'ta nüfusun yoğun olmasının nedenini en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Yer altındaki taş kömürü yataklarının madencilik ve sanayide iş olanağı yaratması nüfusu çekmiştir.", "Yükseltinin çok fazla ve kışların uzun olması nedeniyle insanlar burada toplanmış ve nüfus artmıştır.", "Kurak yazlar nedeniyle bozkırlar genişlemiş, bu da tahıl tarımını ve nüfusu çok artırmıştır.", "Kıyıdaki limanı nedeniyle nüfus artmıştır; yer altındaki kömür yataklarının ise nüfusa hiçbir etkisi olmamıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Yer altı kaynakları madencilik ve sanayi yoluyla nüfusu çeker.", "Zonguldak'ta taş kömürü çıkarılır. Madencilik ve buna bağlı sanayi iş olanağı yaratmış, nüfusu çekmiştir. Cevap A.",
           {"B": "Yüksek ve soğuk yerler nüfusu azaltır.", "C": "Zonguldak Karadeniz ikliminde yer alır; bozkır yaygın değildir.", "D": "Liman etkilidir ama taş kömürü madenciliği nüfusun yoğun olmasının temel nedenidir."}))

S.append(Q("Soğuk yerlerde kalın duvarlı evler yapılması, sıcak yerlerde ince giysiler giyilmesi gibi durumlar bir kavramla ifade edilir.\n\nBu kavram aşağıdakilerden hangisidir?",
           ["Doğal çevreye uyum", "Doğal çevreyi değiştirme", "Göç", "Kentleşme"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "İnsanların yaşam biçimini doğal koşullara göre düzenlemesi doğal çevreye uyumdur.", "Ev yapımı ve giyim iklime göre düzenlenmiştir; bu doğal çevreye uyumdur. Cevap A.",
           {"B": "Bu örneklerde doğal çevre değiştirilmemiştir.", "C": "Göç, insanların yer değiştirmesidir.", "D": "Kentleşme, şehirlerin büyümesidir."}))

G[f"{T}_13"] = sutun_grafik("Bir yaylada kalan aile sayısı", ["Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül"], [5, 30, 45, 40, 10], eksen="Aile sayısı", ymax=50, adim=10, deger_yaz=True)
S.append(Q("Grafikte Doğu Karadeniz'deki bir yaylada bazı aylarda kalan aile sayısı verilmiştir.\n\nAilelerin en çok Temmuz ve Ağustos aylarında yaylada kalmasının nedeni aşağıdakilerden hangisidir?",
           ["Yazın yaylalarda otların gür, havanın serin olması", "Yazın yaylalarda kar yağışının artması", "Yazın kıyılarda deniz suyunun soğuması", "Yazın yaylalarda havanın çok sıcak ve kurak olması"], "A", "orta", "Tip5c", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "b",
           "Yaylacılık yaz aylarında yüksek yerlerin serin havasından ve otlaklarından yararlanmaktır.", "Temmuz (45) ve Ağustos (40) en yüksek değerlerdir. Yazın yaylalarda otlar gür, hava serindir; aileler hayvanlarıyla yaylaya çıkar. Cevap A.",
           {"B": "Yazın yaylalarda genellikle kar yağmaz.", "C": "Yazın deniz suyu ısınır.", "D": "Yaylalar yüksek olduğu için yazın serindir."}, cizim=cz("sütun grafiği", "Yayla aileleri", "kod (svg)")))

G[f"{T}_14"] = kavram("Akdeniz kıyıları", [("İklim", "Yazları sıcak ve kurak"), ("Bitki örtüsü", "Maki"), ("Tarım", "Turunçgil"), ("Turizm", "?")])
S.append(Q("Görseldeki kavram haritasında Akdeniz kıyılarının bazı özellikleri verilmiştir. \"Turizm\" dalı boş bırakılmıştır.\n\nBu dala aşağıdakilerden hangisi yazılmalıdır?",
           ["Deniz turizmi", "Kayak turizmi", "Kar festivalleri", "Çay bahçesi gezileri"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "Sıcak ve güneşli yazlar deniz turizmini geliştirir.", "Akdeniz kıyılarında yazlar sıcak ve kuraktır; deniz turizmi gelişmiştir. Cevap A.",
           {"B": "Kayak turizmi karlı yüksek dağlarda yapılır.", "C": "Akdeniz kıyılarında kışlar ılıktır; kar az görülür.", "D": "Çay bahçeleri Doğu Karadeniz'dedir."}, cizim=cz("kavram haritası", "Akdeniz kıyıları", "kod (svg)")))

anahtar(S, oto_anahtar(2205, {6: "A"}))
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
