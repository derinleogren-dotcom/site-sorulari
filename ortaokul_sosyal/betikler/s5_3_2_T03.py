from s5_3_2_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V15", isaret=N4, bant=V15B)
S.append(Q("Görselde Anadolu'daki ilk yerleşim yerlerinde ortaya çıkarılan bazı buluntular ve kalıntılar numaralandırılmıştır.\n\nNumaralı buluntulardan hangisi bu toplumların hayvancılık yaptığına kanıt olarak gösterilebilir?",
           ["1", "2", "3", "4"], "B", "kolay", "Tip3k", "görselli + kanıt", "resim", f"gorseller/{T}_01.svg", "a",
           "Hayvanların bir arada tutulduğu ağıllar, hayvancılığın kanıtıdır.", "2 numaradaki taş duvarlı ağılda koyun ve inek beslenmektedir. Bu, hayvanların evcilleştirildiğini ve beslendiğini gösterir. Cevap B.",
           {"A": "Öğütme taşı tarımla ilgilidir.", "C": "Duvar resmi sanat ve inançla ilgilidir.", "D": "Dokuma parçası giyimle ilgilidir."}, cizim=cz("2×2", "Dört buluntu (V15)")))

G[f"{T}_02"] = vv("V16", bant={0: ["Toprak, su ve", "saman karıştırılır"], 1: "Kalıba dökülür", 2: "?", 3: "Duvar örülür"})
S.append(Q("Görselde ilk yerleşimlerde evlerin yapımında kullanılan kerpicin hazırlanış aşamaları verilmiştir. Üçüncü aşamanın altı boş bırakılmıştır.\n\nSoru işaretli aşamaya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ateşte eritilir", "Suya batırılır", "Güneşte kurutulur", "Ağaçtan oyulur"], "C", "kolay", "Tip3i", "görselli + aşama", "şema", f"gorseller/{T}_02.svg", "b",
           "Kerpiç, çamurun kalıplanıp güneşte kurutulmasıyla yapılır.", "Kalıba dökülen çamur, sertleşmesi için güneşte kurutulur. Kuruyan kerpiçlerle duvar örülür. Cevap C.",
           {"A": "Kerpiç eritilmez.", "B": "Suya batırılan çamur dağılır.", "D": "Kerpiç topraktan yapılır, ağaçtan oyulmaz."}, cizim=cz("akış", "Kerpiç yapımı (V16)")))

G[f"{T}_03"] = vv("V17", isaret=N3, bant={0: "Obsidyenin taşındığı yollar"})
S.append(Q("Haritada 1 numara Kapadokya'daki obsidyen yataklarını, 2 numara Çatalhöyük'ü göstermektedir. Oklar obsidyenin taşındığı yönleri göstermektedir.\n\nHaritaya göre aşağıdakilerden hangisi söylenebilir?",
           ["Obsidyen, kaynağından farklı yerleşimlere ulaştırılmıştır.", "Obsidyen yalnızca Çatalhöyük'te çıkarılmıştır.", "Çatalhöyük, obsidyen yataklarının doğusundadır.", "Obsidyen denizden çıkarılan bir taştır."], "A", "orta", "Tip4b", "görselli + harita", "harita", f"gorseller/{T}_03.svg", "b",
           "Haritadaki oklar, bir ürünün nereden nereye taşındığını gösterir.", "Oklar 1 numaradaki kaynaktan Çatalhöyük'e ve güneye uzanır. Bu, obsidyenin farklı yerleşimlere ulaştırıldığını gösterir. Cevap A.",
           {"B": "Obsidyen Kapadokya'dan çıkarılmıştır.", "C": "Çatalhöyük, kaynağın batısındadır.", "D": "Obsidyen volkanik dağlardan çıkarılır."}, cizim=cz("harita", "Obsidyen yolları (V17)")))

G[f"{T}_04"] = vv("V18", bant=V18K)
S.append(Q("Görselde Defne ve Emre, hazırladıkları Çatalhöyük maketini sınıfta tanıtmaktadır.\n\nDefne: \"Evlerin bitişik olması, insanların birbirine yakın ve dayanışma içinde yaşadığını gösterebilir.\"\nEmre: \"Evlerin kapısız olması, yabani hayvanlardan ve sellerden korunmak için olabilir.\"\n\nDefne ile Emre'nin ortak olarak yaptığı aşağıdakilerden hangisidir?",
           ["Yalnızca kendi hayallerini anlatmışlardır.", "Çatalhöyük'ün bulunduğu ili söylemişlerdir.", "Evlerin yapım tarihini hesaplamışlardır.", "Kaynaklardaki bilgilerden yola çıkarak yorum yapmışlardır."], "D", "orta", "Tip3g", "görselli + bakış açısı", "resim", f"gorseller/{T}_04.svg", "c",
           "Bakış açısı geliştirmek, kaynaklardaki bilgileri yorumlamakla olur.", "Defne ve Emre, evlerin bitişik ve kapısız olması bilgisinden yola çıkarak olası nedenler üzerine yorum yapmıştır. Cevap D.",
           {"A": "Yorumları bilinen özelliklere dayanmaktadır.", "B": "Konuşmalarda il adı geçmez.", "C": "Konuşmalarda tarih hesabı yoktur."}, cizim=cz("sahne", "Maket sunumu (V18)")))

G[f"{T}_05"] = vv("V19", isaret=N3, bant={0: "10 metre"})
S.append(Q("Görselde Göbeklitepe'deki üç yapının yukarıdan görünüşü (plan) verilmiştir. Her yapının çevresinde küçük dikilitaşlar, ortasında ise iki büyük dikilitaş vardır.\n\nPlana göre bu yapılar için aşağıdakilerden hangisi söylenebilir?",
           ["Kare biçiminde planlanmış ve köşelerinde kuleler vardır.", "Ortalarında yemek pişirilen birer büyük ocak bulunur.", "Dairesel planlı olup ortalarında iki dikilitaş vardır.", "Birbirine bitişik ve damdan girilen evlerden oluşur."], "C", "orta", "Tip5d", "görselli + plan okuma", "şema", f"gorseller/{T}_05.svg", "a",
           "Göbeklitepe'deki yapılar dairesel ya da oval planlıdır; ortada iki büyük dikilitaş bulunur.", "Planda üç yapı da dairesel çizilmiştir ve her birinin ortasında iki büyük dikilitaş vardır. Cevap C.",
           {"A": "Yapılar dairesel çizilmiştir.", "B": "Planda ocak gösterilmemiştir.", "D": "Bitişik evler Çatalhöyük'ün özelliğidir."}, cizim=cz("plan", "Göbeklitepe yukarıdan (V19)")))

G[f"{T}_06"] = vv("V20", bant={0: "Arkeolog", 1: "Can", 2: "Elif", 3: ["1. gün: Ocak çevresinde yanmış", "buğday taneleri bulundu."], 4: ["2. gün: Bir evin duvarında", "boğa resmi ortaya çıktı."], 5: ["3. gün: Kemik iğneler ve", "dokuma izleri bulundu."]}, zemin={3, 4, 5})
S.append(Q("Görselde bir arkeolog, kazı günlüğüne yazdığı notları Can ile Elif'e anlatmaktadır.\n\nKazı günlüğündeki notlardan aşağıdakilerden hangisine ulaşılamaz?",
           ["Halkın tarım yaptığına", "Halkın resim yaptığına", "Halkın giysi ürettiğine", "Halkın demirden silah yaptığına"], "D", "orta", "Tip3a", "görselli + olumsuz", "resim", f"gorseller/{T}_06.svg", "a",
           "Buluntular yalnızca kendi gösterdikleri konuda kanıt sunar.", "Yanmış buğday tarımı, duvar resmi sanatı, kemik iğne ve dokuma izleri giysi üretimini gösterir. Notlarda demir ya da silahla ilgili bir buluntu yoktur. Cevap D.",
           {"A": "Buğday taneleri tarımı gösterir.", "B": "Duvar resmi bunu gösterir.", "C": "İğneler ve dokuma izleri bunu gösterir."}, kok_tipi="olumsuz", cizim=cz("sahne", "Kazı günlüğü (V20)")))

G[f"{T}_07"] = vv("V05", bant={0: "Taş aletler", 1: "Ateşin kullanılması", 2: "Tarım", 3: "Yerleşik hayat", 4: "Çanak çömlek"})
S.append(Q("Görselde insanlık tarihindeki bazı gelişmeler, oluş sırasına göre soldan sağa bir zaman şeridinde gösterilmiştir.\n\nZaman şeridine göre aşağıdakilerden hangisi doğrudur?",
           ["Tarım, ateşin kullanılmasından önce başlamıştır.", "Yerleşik hayat, tarımdan sonra başlamıştır.", "Çanak çömlek, taş aletlerden önce yapılmıştır.", "Ateş, yerleşik hayattan sonra kullanılmıştır."], "B", "kolay", "Tip3f", "görselli + karşılaştırma", "resim", f"gorseller/{T}_07.svg", "b",
           "Zaman şeridinde soldaki gelişme sağdakinden önce olmuştur.", "Şeritte tarım üçüncü, yerleşik hayat dördüncü sıradadır. Yani yerleşik hayat tarımdan sonra başlamıştır. Cevap B.",
           {"A": "Ateş, tarımdan önce kullanılmıştır.", "C": "Taş aletler, çanak çömlekten önce yapılmıştır.", "D": "Ateş, yerleşik hayattan önce kullanılmıştır."}, cizim=cz("zaman şeridi", "Beş gelişme (V05)")))

S.append(Q("Burdur'daki Hacılar'da yapılan kazılarda üzerleri boyalı desenlerle süslenmiş çanak çömlekler ve kilden yapılmış kadın heykelcikleri bulunmuştur. Bu döneme ait yazılı bir belgeye ise rastlanmamıştır.\n\nBu bilgilere göre Hacılar'da yaşayanlarla ilgili,\n\nI. Çanak çömlek yapımında ustalaşmışlardır.\nII. Kilden heykelcikler yapmışlardır.\nIII. Yazıyı kullanmışlardır.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "orta", "Tip1", "öncüllü + çıkarım", "metin", None, "a",
           "Yargılar, buluntuların gösterdiği bilgilerle sınırlıdır.", "Boyalı çanak çömlekler bu işte ustalaştıklarını (I), kadın heykelcikleri kilden heykelcik yaptıklarını (II) gösterir. Yazılı belge bulunmadığı için III'e ulaşılamaz. Cevap B.",
           {"A": "II de buluntularla desteklenir.", "C": "Yazılı belge bulunmamıştır.", "D": "Yazılı belge bulunmamıştır."}))

G[f"{T}_09"] = sutun_grafik("Müze gezisinde en çok ilgi çeken buluntu", ["Obsidyen ayna", "Duvar resmi", "Figürin", "Çömlek"], [12, 18, 9, 6], eksen="Öğrenci sayısı", ymax=20, adim=2)
S.append(Q("Bir sınıf, Konya'daki müzede Çatalhöyük buluntularını incelemiştir. Gezi sonunda her öğrenci en çok ilgisini çeken buluntuyu söylemiş, sonuçlar grafikte gösterilmiştir.\n\nGrafiğe göre en çok ilgi çeken buluntuyu seçenlerin sayısı, en az ilgi çekeni seçenlerin sayısından kaç fazladır?",
           ["3", "6", "9", "12"], "D", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "a",
           "En büyük ve en küçük değer bulunup fark alınır.", "En çok seçilen duvar resmi (18), en az seçilen çömlektir (6). 18 − 6 = 12. Cevap D.",
           {"A": "Figürin ile çömleğin farkıdır.", "B": "Duvar resmi ile obsidyen aynanın farkıdır.", "C": "Duvar resmi ile figürinin farkıdır."}, cizim=cz("sütun grafiği", "12-18-9-6", "kod (svg)")))

S.append(Q("Çatalhöyük'te yapılan kazılarda, ölülerin evlerin tabanına, oturma sekilerinin altına gömüldüğü anlaşılmıştır.\n\nBu bilgiye dayanarak Çatalhöyük'te yaşayanlarla ilgili ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Ölen yakınlarıyla bağlarını sürdürmek istemiş olabilirler.", "Evlerini yalnızca mezar olarak kullanmış olabilirler.", "Yerleşimde boş toprak hiç kalmadığı için böyle yapmışlardır.", "Ölülerini her zaman uzak dağlara taşımış olabilirler."], "A", "zor", "Tip3c", "uzun şıklı + bağlam", "metin", None, "c",
           "Gömme gelenekleri, bir toplumun inanç ve aile anlayışına ışık tutar.", "Ölülerin evlerin içine gömülmesi, ailenin ölen yakınlarını kendilerine yakın tutmak istediğini düşündürür. Cevap A.",
           {"B": "Evlerde ocak, seki gibi yaşam alanları vardır.", "C": "Metin, boş toprak olmadığına dair bilgi vermez; kesin bir yargıdır.", "D": "Metne göre ölüler ev tabanına gömülmüştür."}))

S.append(Q("Zeynep, Göbeklitepe hakkında sınıfta bir sunum yapacaktır. Sunumundaki bilgilerin doğru olmasını istemektedir.\n\nZeynep'in kaynaklarını seçerken dikkat etmesi gereken en önemli nokta aşağıdakilerden hangisidir?",
           ["Kaynağın en renkli resimlere sahip olması", "Kaynağın en kısa metne sahip olması", "Bilgilerin kazı çalışmalarına ve uzmanlara dayanması", "Bilgilerin arkadaşları tarafından beğenilmesi"], "C", "orta", "Tip3h", "bağlam + kaynak", "metin", None, "c",
           "Güvenilir kaynak, bilgisini kanıta ve uzman çalışmalarına dayandırır.", "Göbeklitepe hakkındaki doğru bilgiler kazı çalışmalarından ve bu konuda çalışan uzmanlardan gelir. Resim, uzunluk ya da beğeni güvenilirliği göstermez. Cevap C.",
           {"A": "Resimler bilginin doğruluğunu göstermez.", "B": "Metnin kısalığı doğruluğu göstermez.", "D": "Beğeni doğruluk ölçütü değildir."}))

G[f"{T}_12"] = karsilastir(("Avcı-toplayıcı hayat", ["Besin doğada aranır.", "Sık sık yer değiştirilir.", "Mağara ve çadırda barınılır."]), ("Yerleşik hayat", ["Besin üretilir ve depolanır.", "Aynı yerde uzun süre yaşanır.", "Kerpiç evler yapılır."]))
S.append(Q("Görselde avcı-toplayıcı hayat ile yerleşik hayat karşılaştırılmıştır.\n\nBu karşılaştırmaya göre yerleşik hayata geçişle birlikte ortaya çıkan değişiklik aşağıdakilerden hangisidir?",
           ["Besinin üretilip saklanmaya başlanması", "Mağaralarda barınmanın yaygınlaşması", "Besin aramak için daha sık göç edilmesi", "Avcılığın tek geçim yolu olması"], "A", "kolay", "Tip5b", "görselli + karşılaştırma tablosu", "kart", f"gorseller/{T}_12.svg", "a",
           "Yerleşik hayatın temeli besin üretimidir.", "Yerleşik hayat sütununda besinin üretildiği ve depolandığı yazmaktadır. Diğer seçenekler avcı-toplayıcı hayatın özellikleridir. Cevap A.",
           {"B": "Mağarada barınma avcı-toplayıcı hayatın özelliğidir.", "C": "Sık göç avcı-toplayıcı hayatın özelliğidir.", "D": "Yerleşik hayatta tarım ve hayvancılık da vardır."}, cizim=cz("karşılaştırma", "İki yaşam biçimi", "kod (svg)")))

S.append(Q("Volkanik dağlarda lavların hızla soğumasıyla oluşan, siyah renkli ve cam gibi parlak bir taştır. Kırıldığında çok keskin kenarlar oluşur. İlk yerleşimlerde bıçak, ok ucu ve ayna yapımında kullanılmıştır.\n\nTanımı verilen taş aşağıdakilerden hangisidir?",
           ["Mermer", "Kireç taşı", "Obsidyen", "Kum taşı"], "C", "kolay", "Tip4d", "tanım + kavram", "metin", None, "a",
           "Obsidyen volkanik bir camdır; keskin alet yapımında kullanılmıştır.", "Volkanik, siyah, cam gibi parlak ve keskin kenarlı taş obsidyendir. Çatalhöyük'te obsidyenden aynalar bile yapılmıştır. Cevap C.",
           {"A": "Mermer volkanik değildir, cam gibi değildir.", "B": "Kireç taşı keskin kenarlı ve parlak değildir.", "D": "Kum taşı kolay ufalanır."}))

S.append(Q("Öğretmen, Anadolu'daki ilk yerleşim yerleri ile bulundukları illeri eşleştiren bir etkinlik hazırlamıştır.\n\nAşağıdaki eşleştirmelerden hangisi doğrudur?",
           ["Çatalhöyük – Burdur", "Çayönü – Konya", "Hacılar – Diyarbakır", "Göbeklitepe – Şanlıurfa"], "D", "kolay", "Tip2a", "eşleştirme + bilgi", "metin", None, "b",
           "Çatalhöyük Konya'da, Göbeklitepe Şanlıurfa'da, Çayönü Diyarbakır'da, Hacılar Burdur'dadır.", "Göbeklitepe Şanlıurfa'dadır. Diğer eşleştirmelerde iller karıştırılmıştır. Cevap D.",
           {"A": "Çatalhöyük Konya'dadır.", "B": "Çayönü Diyarbakır'dadır.", "C": "Hacılar Burdur'dadır."}))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
