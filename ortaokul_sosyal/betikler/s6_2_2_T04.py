from s6_2_2_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V04", isaret=N(4), bant={0: "", 1: "", 2: "", 3: ""})
S.append(Q("Görseldeki numaralı panellerde farklı yerler gösterilmiştir.\n\nHangi panelde gösterilen yerde nüfusun en yoğun olması beklenir?",
           ["4", "1", "2", "3"], "A", "kolay", "Tip4b", "görselli + yorum", "resim", f"gorseller/{T}_01.svg", "b",
           "Sanayi ve iş olanakları nüfusu çeker.", "4 numaralı panelde çok katlı apartmanlar ve fabrika vardır. Sanayi iş olanağı sağladığı için nüfus yoğundur. Cevap A.",
           {"B": "1 numaralı panelde tek bir taş ev ve koyunlar vardır; nüfus seyrektir.", "C": "2 numaralı panelde tarla ve traktör vardır; ev görünmemektedir.", "D": "3 numaralı panelde yalnızca kıyı ve gemi vardır."}, cizim=cz("2x2 panel", "Dört ortam (V04)")))

G[f"{T}_02"] = vv("V03", isaret=N(4), bant={0: "Yoğun", 1: "Orta", 2: "Seyrek"})
S.append(Q("Haritada Türkiye'de nüfusun dağılışı renklerle gösterilmiştir. 4 numaralı yer Gaziantep'tir.\n\nGaziantep'in nüfus durumu ve bunun bir nedeni aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["Yoğun · Sanayi ve ticaretin gelişmiş olması", "Seyrek · Yükseltinin çok fazla olması", "Seyrek · Kışların çok uzun sürmesi", "Yoğun · Geniş ormanlarla kaplı olması"], "A", "orta", "Tip2b", "görselli + harita", "harita", f"gorseller/{T}_02.svg", "b",
           "Sanayi ve ticaret nüfusun yoğunlaşmasını sağlar.", "4 numaralı yer koyu kırmızı (yoğun) renktedir. Gaziantep'te sanayi ve ticaret gelişmiştir. Cevap A.",
           {"B": "4 numaralı yer yoğun nüfuslu alandadır.", "C": "4 numaralı yer yoğun nüfuslu alandadır.", "D": "Gaziantep'te geniş ormanlar yoktur; ormanlar nüfusu çekmez."}, cizim=cz("harita", "Nüfus dağılışı (V03)")))

G[f"{T}_03"] = vv("V08")
S.append(Q("Görselde yağışlı bir günde bir köyün yanındaki yamaçta toprak kayması yaşandığı gösterilmiştir. Köyde yaşayanlar yeni evler yapmak istemektedir.\n\nYeni evlerin nereye yapılması daha güvenli olur?",
           ["Eğimi az, sağlam zeminli ve yamaçtan uzak bir alana", "Kayan yamacın hemen altındaki geniş ve düz alana", "Yamacın üst kısmındaki gevşek topraklı düzlüğe", "Yağmur suyunun aktığı dere yatağının hemen içine"], "A", "orta", "Tip4d", "görselli + değerlendirme", "resim", f"gorseller/{T}_03.svg", "b",
           "Yerleşme yeri seçilirken doğal afet riski dikkate alınmalıdır.", "Heyelan eğimli ve gevşek topraklı yamaçlarda olur. Eğimi az, sağlam zeminli ve yamaçtan uzak yer daha güvenlidir. Cevap A.",
           {"B": "Kayan toprak yamacın altına iner.", "C": "Gevşek toprak kaymaya en elverişli yerdir.", "D": "Dere yatakları sel tehlikesi taşır."}, cizim=cz("sahne", "Heyelan (V08)")))

G[f"{T}_04"] = vv("V12")
S.append(Q("Görselde yaz aylarında dağların eteğindeki bir otlakta kurulan çadır, çoban ve hayvanlar gösterilmiştir.\n\nGörseldeki etkinlikle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Yazın gür otlaklardan yararlanılarak hayvancılık yapılmaktadır.", "Çadırda bütün yıl boyunca kalınmaktadır.", "Hayvanlar kışın da bu otlakta beslenmektedir.", "Bu otlakta makineli tarım yapılmaktadır."], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_04.svg", "b",
           "Yaylacılık, yüksek yerlerin yaz otlaklarından yararlanarak yapılan hayvancılıktır.", "Görselde otlakta çadır, çoban, koyun ve inek vardır. Yazın gür otlaklarda hayvan otlatılır; bu yaylacılığın temelidir. Cevap A.",
           {"B": "Çadır geçici bir barınaktır; yaz bitince köye dönülür.", "C": "Kışın otlaklar karla kaplanır; hayvanlar ahırda beslenir.", "D": "Görselde traktör ya da tarla yoktur."}, cizim=cz("sahne", "Yayla (V12)")))

G[f"{T}_05"] = tablo_svg(["No", "Yer", "İklim özelliği"], [["1", "Doğu Karadeniz kıyısı", "Her mevsim yağışlı"], ["2", "Akdeniz kıyısı", "Yazları sıcak ve kurak, kışları ılık"], ["3", "Doğu Anadolu", "Kışları uzun, çok soğuk ve karlı"]], genis=[90, 380, 530], ust="Yerler ve iklim özellikleri")
S.append(Q("Tabloda üç yerin iklim özellikleri verilmiştir. Bu yerler aşağıdaki etkinliklerle eşleştirilecektir:\n\na) Çay ve fındık tarımı\nb) Kış sporları ve büyükbaş hayvancılık\nc) Seracılık ve deniz turizmi\n\nDoğru eşleştirme aşağıdakilerin hangisinde verilmiştir?",
           ["1-a, 2-c, 3-b", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a", "1-a, 2-b, 3-c"], "A", "orta", "Tip5c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "b",
           "İklim özellikleri ekonomik faaliyetleri belirler.", "Her mevsim yağış çay ve fındığa (1-a), ılık kış seracılığa, sıcak yaz deniz turizmine (2-c), karlı uzun kış kış sporlarına ve hayvancılığa (3-b) uygundur. Cevap A.",
           {"B": "Çay ve fındık Doğu Karadeniz'de yetişir.", "C": "Seracılık Akdeniz kıyısında yaygındır.", "D": "Seracılık ve deniz turizmi Akdeniz'e, kış sporları Doğu Anadolu'ya uygundur."}, cizim=cz("tablo", "Yer-iklim", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("Doğal çevre", ["Dağlar", "Göller", "Baraj gölü"]), ("Beşerî çevre", ["Köprüler", "Okullar", "Yollar"]))
S.append(Q("Bir öğrenci çevre ögelerini doğal ve beşerî olarak iki sütuna ayırmıştır. Sütunlardan birinde bir öge yanlış yerleştirilmiştir.\n\nYanlış yerleştirilen öge aşağıdakilerden hangisidir?",
           ["Baraj gölü", "Göller", "Köprüler", "Dağlar"], "A", "orta", "Tip3h", "görselli + hata bulma", "tablo", f"gorseller/{T}_06.svg", "a",
           "İnsan eliyle oluşturulan ögeler beşerî çevreye aittir.", "Baraj gölü, insanların akarsuyun önüne baraj yapmasıyla oluşur; beşerî çevre ögesidir. Doğal göller ise doğal çevre ögesidir. Cevap A.",
           {"B": "Doğal göller kendiliğinden oluşur.", "C": "Köprüler insan yapımıdır; doğru sütundadır.", "D": "Dağlar doğal çevre ögesidir."}, cizim=cz("iki sütun", "Doğal-beşerî sınıflaması", "kod (svg)")))

S.append(Q("Aşağıda insanların yaptığı bazı çalışmalar verilmiştir:\n\nI. Dağların içinden tünel açılması\nII. Bataklıkların kurutularak tarım alanına dönüştürülmesi\nIII. Soğuk yerlerde kalın giysiler giyilmesi\n\nBu çalışmalardan hangileri insanların doğal çevreyi değiştirmesine örnektir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + kavram", "metin", None, "b",
           "İnsanlar doğal çevreye uyum sağlar ya da onu değiştirir.", "Tünel açmak (I) ve bataklık kurutmak (II) doğal çevreyi değiştirir. Kalın giysi giymek (III) iklime uyumdur. Cevap B.",
           {"A": "II de doğal çevreyi değiştirir.", "C": "III iklime uyum örneğidir.", "D": "III iklime uyum örneğidir."}))

S.append(Q("Türkiye'nin bazı yerlerinde nüfus seyrektir.\n\nAşağıdakilerden hangisi nüfusun seyrek olmasının nedenlerinden biri DEĞİLDİR?",
           ["Sanayinin gelişmiş olması", "Yükseltinin fazla olması", "Arazinin çok engebeli olması", "Kışların çok soğuk ve uzun geçmesi"], "A", "kolay", "Tip3a", "olumsuz + ilişki", "metin", None, "b",
           "Sanayi nüfusu çeker; yükselti, engebe ve sert iklim nüfusu azaltır.", "Sanayinin gelişmiş olması iş olanağı yaratır ve nüfusu artırır. Cevap A.",
           {"B": "Yükselti arttıkça yaşam koşulları zorlaşır.", "C": "Engebeli arazide tarım ve ulaşım zordur.", "D": "Sert iklim yaşamı zorlaştırır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Burak", "Şehrimiz geniş bir ovada kurulmuş. Babam şeker fabrikasında çalışıyor; fabrika şeker pancarını çevredeki tarlalardan alıyor.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Görselde Burak'ın şehrini anlattığı konuşma verilmiştir.\n\nBurak'ın anlattıklarına göre fabrikanın bu şehirde kurulmasında etkili olan durum aşağıdakilerden hangisidir?",
           ["Hammaddenin çevredeki ova tarlalarında yetişmesi", "Şehrin yüksek ve engebeli bir yerde olması", "Şehrin kıyıda ve büyük bir limana sahip olması", "Şehrin çevresinin ormanlarla kaplı olması"], "A", "orta", "Tip3k", "görselli + çıkarım", "konuşma", f"gorseller/{T}_09.svg", "b",
           "Fabrikalar çoğu zaman hammaddenin kolay elde edildiği yerlere kurulur.", "Fabrika şeker pancarını çevredeki tarlalardan almaktadır. Hammaddenin yakında yetişmesi fabrikanın burada kurulmasını sağlamıştır. Cevap A.",
           {"B": "Burak şehrin ovada kurulduğunu söylemiştir.", "C": "Burak kıyı ya da limandan söz etmemiştir.", "D": "Şeker fabrikasının hammaddesi ağaç değildir."}, cizim=cz("konuşma balonu", "Burak'ın şehri", "kod (svg)")))

S.append(Q("Doğu Karadeniz'de her mevsim bol yağış görülür; yamaçlar ormanlarla ve çay bahçeleriyle kaplıdır.\n\nBu bölgede yağış çok az olsaydı aşağıdakilerden hangisi beklenirdi?",
           ["Ormanların ve çay bahçelerinin azalması", "Kışların daha uzun ve karlı olması", "Kıyıda yeni limanlar kurulması", "Dağların zamanla alçalması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Bitki örtüsü ve tarım ürünleri yağışa bağlıdır.", "Ormanlar ve çay bol yağış ister. Yağış azalırsa ormanlar ve çay bahçeleri azalır. Cevap A.",
           {"B": "Kışların uzunluğu yağış miktarından çok sıcaklığa bağlıdır.", "C": "Limanların kurulması yağışa bağlı değildir.", "D": "Yağışın azalması dağları alçaltmaz."}))

S.append(Q("Erzurum ve Kars çevresinde büyükbaş hayvancılık çok yaygındır.\n\nBu durumu en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Yükseltinin fazla ve kışların uzun olması tarım süresini kısaltmış; yazın gür çayırlar ise hayvancılığı geliştirmiştir.", "Yükseltinin fazla olması tarım süresini kısaltmıştır; hayvanlar ise yıl boyunca açık havada, karla kaplı otlaklarda beslenmektedir.", "Kıyıda bulunması ve geniş limanları sayesinde hayvanlar yurt dışından gemilerle getirilmiş ve burada yetiştirilmiştir.", "Her mevsim bol yağış alması ve ormanların çok geniş olması nedeniyle hayvanlar ormanlarda serbestçe dolaşarak beslenmiştir."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "b",
           "Yüksek ve soğuk yerlerde tarım süresi kısa, yaz otlakları geniştir.", "Erzurum-Kars yüksek ve soğuktur; tarım süresi kısadır. Yazın yeşeren gür çayırlar büyükbaş hayvancılığı geliştirmiştir. Cevap A.",
           {"B": "İlk bölüm doğrudur ama kışın otlaklar karla kaplıdır; hayvanlar ahırlarda beslenir.", "C": "Erzurum ve Kars kıyıda değildir.", "D": "Hayvancılık çayırlara dayanır; her mevsim yağış Karadeniz'e özgüdür."}))

S.append(Q("Bir yerde insan eli değmeden kendiliğinden yetişen orman, maki, bozkır gibi bitkilerin tümü bir kavramla ifade edilir.\n\nBu kavram aşağıdakilerden hangisidir?",
           ["Doğal bitki örtüsü", "Tarım alanı", "Fidanlık", "Sera"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Doğal bitki örtüsü kendiliğinden yetişen bitkilerdir.", "Orman, maki ve bozkır insan eli değmeden yetişir; bunlara doğal bitki örtüsü denir. Cevap A.",
           {"B": "Tarım alanında bitkiler insanlar tarafından yetiştirilir.", "C": "Fidanlıkta fidanlar insanlar tarafından yetiştirilir.", "D": "Sera insan yapımıdır."}))

G[f"{T}_13"] = sutun_grafik("Bir ilde tarım alanlarının kullanımı", ["Çay", "Fındık", "Diğer"], [60, 30, 10], eksen="Tarım alanı (%)", ymax=70, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir ilde tarım alanlarının hangi ürünler için kullanıldığı yüzde olarak verilmiştir.\n\nGrafiğe göre bu ilin iklimiyle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Her mevsim bol yağış almaktadır.", "Yazları çok kurak geçmektedir.", "Kışları çok uzun ve karlı geçmektedir.", "Yıllık yağış miktarı çok azdır."], "A", "orta", "Tip5d", "grafikli + çıkarım", "grafik", f"gorseller/{T}_13.svg", "b",
           "Çay ve fındık her mevsim yağışlı ve ılıman iklimde yetişir.", "Tarım alanlarının %90'ında çay ve fındık yetişmektedir. Bu ürünler her mevsim bol yağış ister. Cevap A.",
           {"B": "Çay yaz kuraklığına dayanamaz.", "C": "Çay ve fındık uzun ve sert kışlı yerlerde yetişmez.", "D": "Çay bol yağış ister."}, cizim=cz("sütun grafiği", "Tarım alanları", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Sanayi"), ("2", "İş olanakları"), ("3", "?"), ("4", "Şehir nüfusu artar")], yon='yatay')
S.append(Q("Görseldeki akışta bir şehirde sanayinin gelişmesinin sonuçları sıralanmıştır. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Köylerden şehre göç", "Ormanların genişlemesi", "Yağışın artması", "Şehirden köye göç"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "b",
           "İş olanakları göçü ve nüfus artışını sağlar.", "Sanayi iş olanakları yaratır; insanlar iş bulmak için köylerden şehre göç eder ve şehrin nüfusu artar. Cevap A.",
           {"B": "Sanayi ormanları genişletmez.", "C": "Sanayi yağışı artırmaz.", "D": "Şehirden köye göç şehir nüfusunu azaltır."}, cizim=cz("akış", "Sanayi-göç", "kod (svg)")))

anahtar(S, oto_anahtar(2204, {6: "B"}))
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
