from s5_3_3_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V14", bant={i: str(i + 1) for i in range(6)})
S.append(Q("Görselde Mezopotamya ve Anadolu medeniyetlerine ait altı eser numaralandırılmıştır (eserler zaman sırasına göre dizilmemiştir): 1 zigurat, 2 kanun steli, 3 kil tablet arşivi, 4 aslanlı kapı, 5 kale, 6 sikke.\n\nNumaralı eserlerden hangisi Babillilere aittir?",
           ["1", "2", "3", "4"], "B", "kolay", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_01.svg", "a",
           "Hammurabi Kanunları'nın yazılı olduğu stel Babillilere aittir.", "2 numaradaki kanun steli, Babil Kralı Hammurabi'nin kanunlarının yazılı olduğu taştır. Cevap B.",
           {"A": "Zigurat Sümerlere aittir.", "C": "Tablet arşivi Asurlularla ilişkilidir.", "D": "Aslanlı kapı Hititlere aittir."}, cizim=cz("zaman şeridi", "Altı eser (V14)")))

G[f"{T}_02"] = vv("V12", bant={0: "Van çevresi · Urartular"})
S.append(Q("Görselde Urartuların Van çevresinde yaptığı su kanalı ve kale canlandırılmıştır. Urartuların yaptığı bazı su kanalları yaklaşık 2800 yıldır kullanılmaktadır.\n\nBu bilgilerden ulaşılabilecek en kapsamlı yargı aşağıdakilerden hangisidir?",
           ["Geçmiş medeniyetlerin eserleri bugün de insanlara yarar sağlayabilir.", "Eski yapılar bugün hiçbir işe yaramamaktadır.", "Su kanallarını yalnızca bugünkü insanlar yapabilir.", "Urartular yalnızca kale yapmayı bilmiştir."], "A", "orta", "Tip3l", "görselli + genelleme", "resim", f"gorseller/{T}_02.svg", "a",
           "Ortak miras ögeleri bugün de hayatımıza katkı sağlar.", "Binlerce yıl önce yapılan kanalların bugün de kullanılması, geçmiş medeniyetlerin eserlerinin bugün de yarar sağladığını gösterir. Cevap A.",
           {"B": "Kanallar bugün de kullanılmaktadır.", "C": "Urartular binlerce yıl önce kanal yapmıştır.", "D": "Su kanalları da yapmışlardır."}, cizim=cz("sahne", "Urartu kanalı (V12)")))

G[f"{T}_03"] = vv("V15", isaret=N4)
S.append(Q("Görselde Mezopotamya ve Anadolu medeniyetlerinin dört katkısı numaralandırılmıştır: 1 kil tablet, 2 tekerlekli araba, 3 sikkeler, 4 kanun steli.\n\nBugün mahkemelerde yazılı kanunlara göre karar verilmesi, numaralı katkılardan hangisinin günümüzdeki izidir?",
           ["1", "2", "3", "4"], "D", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_03.svg", "a",
           "Yazılı kanunlar adaletin herkese eşit uygulanmasını amaçlar.", "Kanun steli, kanunların yazılı hâle getirildiğini gösterir. Bugün mahkemelerin yazılı kanunlara göre karar vermesi bu katkının izidir. Cevap D.",
           {"A": "Yazı genel bir katkıdır; soruda kanunlar sorulmaktadır.", "B": "Tekerlek ulaşımla ilgilidir.", "C": "Para ekonomiyle ilgilidir."}, cizim=cz("2×2", "Dört katkı (V15)")))

G[f"{T}_04"] = vv("V16", bant=V16K)
S.append(Q("Görselde öğretmen, müzedeki vitrinleri öğrencilere anlatmaktadır. Defne'nin önündeki vitrinde Babillilere ait bir kanun steli vardır. Öğretmen, vitrinlerdeki eserlerin geçmişi öğrenmemiz için birer kaynak olduğunu söylemiştir.\n\nDefne'nin önündeki eser, Babilliler hakkında daha çok hangi konuda bilgi verir?",
           ["Tarım ürünleri", "Ulaşım araçları", "Hukuk ve adalet anlayışı", "Gök bilimi"], "C", "orta", "Tip3h", "görselli + kaynak", "resim", f"gorseller/{T}_04.svg", "a",
           "Kanun yazıtları, bir toplumun hukuk ve adalet anlayışını gösterir.", "Kanun steli, Babillilerin hangi kurallara göre yaşadığını ve suçları nasıl cezalandırdığını anlatır. Cevap C.",
           {"A": "Stel tarım ürünlerini göstermez.", "B": "Ulaşım aracı tekerlekli arabadır.", "D": "Gök bilimi ziguratlarla ilişkilidir."}, cizim=cz("sahne", "Müzede vitrinler (V16)")))

G[f"{T}_05"] = vv("V09")
S.append(Q("Görselde Zeynep, müzedeki Hammurabi Kanunları steli önünde durmaktadır. Stel Zeynep'ten çok daha uzundur ve yüzeyi baştan sona satırlarla doludur.\n\nBu görsele dayanarak ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Babil'de birçok konuda ayrıntılı kurallar belirlenmiş olabilir.", "Babilliler yazıyı hiç kullanmamış olabilir.", "Stel yalnızca süs için dikilmiş olabilir.", "Babil'de hiçbir kural olmamış olabilir."], "A", "orta", "Tip3c", "görselli + varsayım", "resim", f"gorseller/{T}_05.svg", "a",
           "Uzun bir kanun yazıtı, pek çok konuda kural bulunduğunu düşündürür.", "Büyük bir taşın baştan sona yazıyla dolu olması, pek çok konuda ayrıntılı kurallar yazıldığını düşündürür. Cevap A.",
           {"B": "Stel yazıyla doludur.", "C": "Üzeri kanunlarla doludur.", "D": "Kanun steli kuralların varlığını gösterir."}, cizim=cz("sahne", "Kanun steli (V09)")))

G[f"{T}_06"] = vv("V13", bant={0: "Bilim ve düşünceyi simgeleyen nesneler"})
S.append(Q("Görselde İyonların bilim ve düşünceye katkısını simgeleyen bugünkü parşömen, papirüs, pergel ve küre örnekleri verilmiştir. İyonlar, Milet gibi şehirlerde bilim ve düşünce alanında önemli kişiler yetiştirmiştir.\n\nİyonların yaşadığı bölge aşağıdakilerden hangisidir?",
           ["Ege kıyıları (Batı Anadolu)", "Karadeniz kıyıları", "Dicle ve Fırat arası", "Van Gölü çevresi"], "A", "orta", "Tip4b", "görselli + konum", "resim", f"gorseller/{T}_06.svg", "b",
           "İyonlar Batı Anadolu'nun Ege kıyılarında yaşamıştır.", "Milet, Efes, İzmir gibi İyon şehirleri Ege kıyısındadır. İyonlar Batı Anadolu'nun Ege kıyılarında yaşamıştır. Cevap A.",
           {"B": "Bu şehirler Karadeniz kıyısında değildir.", "C": "Dicle ve Fırat arası Mezopotamya'dır.", "D": "Van Gölü çevresinde Urartular yaşamıştır."}, cizim=cz("nesne", "Bilim ve düşünce (V13)")))

G[f"{T}_07"] = tablo_svg(["Katkı", "Mezopotamya", "Anadolu"], [["Yazılı kanunlar", "Var", "Var"], ["Çivi yazısı", "Var", "Var"], ["Madenî para", "Yok", "Var"], ["Zigurat", "Var", "Yok"]], genis=[400, 300, 300])
S.append(Q("Tabloda bazı katkıların Mezopotamya ve Anadolu medeniyetlerinde bulunup bulunmadığı verilmiştir.\n\nTabloya göre iki bölgenin benzerlikleri aşağıdakilerden hangisinde birlikte verilmiştir?",
           ["Madenî para ve zigurat", "Çivi yazısı ve madenî para", "Yazılı kanunlar ve çivi yazısı", "Zigurat ve yazılı kanunlar"], "C", "orta", "Tip5b", "tablolu + benzerlik", "tablo", f"gorseller/{T}_07.svg", "b",
           "İki sütunda da \"Var\" yazan satırlar benzerlikleri gösterir.", "Yazılı kanunlar ve çivi yazısı satırlarında iki bölgede de \"Var\" yazmaktadır. Cevap C.",
           {"A": "Bunlar farklılıklardır.", "B": "Madenî para yalnız Anadolu'dadır.", "D": "Zigurat yalnız Mezopotamya'dadır."}, cizim=cz("tablo", "Var/yok tablosu", "kod (svg)")))

S.append(Q("İyonlarla ilgili şu bilgiler verilmiştir:\n\nI. Batı Anadolu kıyılarında yaşamışlardır.\nII. Bilim ve felsefe alanında önemli düşünürler yetiştirmişlerdir.\nIII. Milet önemli bir İyon şehridir.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "İyonlar Ege kıyılarında yaşamış; Milet gibi şehirlerinde bilim ve felsefe gelişmiştir.", "Üç bilgi de doğrudur. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

G[f"{T}_09"] = daire_grafik("Okul sergisindeki 60 eserin dağılımı", ["Sümerler (%30)", "Babilliler (%20)", "Hititler (%35)", "Lidyalılar (%15)"], [30, 20, 35, 15])
S.append(Q("Daire grafiğinde bir okul sergisindeki 60 eserin medeniyetlere göre dağılımı verilmiştir.\n\nGrafiğe göre sergideki Anadolu medeniyetlerine ait eser sayısı kaçtır?",
           ["9", "21", "30", "36"], "C", "zor", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "b",
           "Hititler ve Lidyalılar Anadolu'da kurulmuştur.", "Anadolu medeniyetleri: Hititler %35 + Lidyalılar %15 = %50. 60'ın yarısı 30'dur. Cevap C.",
           {"A": "Bu, yalnız Lidyalıların eser sayısıdır.", "B": "Bu, yalnız Hititlerin eser sayısıdır.", "D": "Yüzdeler yanlış toplanmıştır."}, cizim=cz("daire grafiği", "30-20-35-15", "kod (svg)")))

S.append(Q("Sümerler gökyüzünü gözlemleyerek Ay'ın hareketlerine dayanan bir takvim hazırlamıştır. Bu takvim ekim ve hasat zamanlarının belirlenmesinde kullanılmıştır.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Sümerler gökyüzüyle hiç ilgilenmemiş, yalnızca ticaret yapmıştır.", "Takvim, tarım işlerinin zamanında yapılmasını kolaylaştırmıştır.", "Sümerler takvimi yalnızca bayramları kutlamak için kullanmıştır.", "Takvimin hazırlanması tarımın bırakılmasına yol açmıştır."], "B", "zor", "Tip3e", "uzun şıklı + bağlam", "metin", None, "a",
           "Takvim, tarım toplumlarında ekim ve hasat zamanını belirlemek için gereklidir.", "Takvim ekim ve hasat zamanlarını belirlemede kullanılmıştır; bu da tarım işlerinin zamanında yapılmasını kolaylaştırmıştır. Cevap B.",
           {"A": "Sümerler gökyüzünü gözlemlemiştir.", "C": "Metne göre tarım için kullanılmıştır.", "D": "Takvim tarımı kolaylaştırmıştır."}))

S.append(Q("Elif, Mezopotamya ve Anadolu medeniyetlerinin benzerliklerini listelemiştir:\n\n1. İki bölgede de tarım yapılmıştır.\n2. İki bölgede de çivi yazısı kullanılmıştır.\n3. İki bölgede de ziguratlar yapılmıştır.\n4. İki bölgede de çok tanrılı inanç vardır.\n\nElif'in listesindeki hangi madde yanlıştır?",
           ["1", "2", "3", "4"], "C", "orta", "Tip3d", "bağlam + hata bulma", "metin", None, "b",
           "Zigurat yalnız Mezopotamya'ya özgüdür.", "Ziguratlar yalnız Mezopotamya'da yapılmıştır; bu bir benzerlik değil farklılıktır. 3. madde yanlıştır. Cevap C.",
           {"A": "Tarım iki bölgede de yapılmıştır.", "B": "Çivi yazısı iki bölgede de kullanılmıştır.", "D": "Çok tanrılı inanç iki bölgede de vardır."}))

S.append(Q("Hititler Anadolu'da güçlü bir devlet kurmuş ve ortak mirasa önemli katkılar yapmıştır.\n\nAşağıdakilerden hangisi Hititlerin katkılarından biri DEĞİLDİR?",
           ["Kadeş Antlaşması'nı imzalamaları", "Yazılı kanunlar hazırlamaları", "Hattuşa'da Aslanlı Kapı'yı yapmaları", "Van'da Tuşpa Kalesi'ni yapmaları"], "D", "orta", "Tip3a", "bilgi + olumsuz", "metin", None, "a",
           "Tuşpa Urartuların başkentidir.", "Kadeş Antlaşması, yazılı kanunlar ve Aslanlı Kapı Hititlere aittir. Van'daki Tuşpa Kalesi ise Urartuların eseridir. Cevap D.",
           {"A": "Kadeş Antlaşması Hititlere aittir.", "B": "Hititlerin yazılı kanunları vardır.", "C": "Aslanlı Kapı Hattuşa'dadır."}, kok_tipi="olumsuz"))

G[f"{T}_13"] = kavram("Ortak mirasa katkılar", [("Yazı", "Sümerler"), ("Para", "Lidyalılar"), ("Antlaşma", "?"), ("Kanun", "Babilliler")])
S.append(Q("Görselde ortak mirasa yapılan bazı katkılar ve bu katkıları yapan medeniyetler bir şemada verilmiştir.\n\nŞemada soru işaretiyle gösterilen yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Sümerler", "Hititler", "Asurlular", "Urartular"], "B", "kolay", "Tip4a", "görselli + kavram", "şema", f"gorseller/{T}_13.svg", "a",
           "Bilinen en eski yazılı antlaşmalardan Kadeş Antlaşması'nı Hititler imzalamıştır.", "Kadeş Antlaşması'nı Hititler Mısırlılarla imzalamıştır. Cevap B.",
           {"A": "Sümerler yazıyı bulmuştur.", "C": "Asurlular ticaretle tanınır.", "D": "Urartular su kanallarıyla tanınır."}, cizim=cz("kavram haritası", "Katkılar", "kod (svg)")))

S.append(Q("Yazı, Mezopotamya'da Sümerler tarafından bulunmuştur. Anadolu'ya ise yaklaşık 4 bin yıl önce Asurlu tüccarlar aracılığıyla gelmiştir.\n\nBu bilgilere göre iki bölge arasındaki farklılık aşağıdakilerden hangisidir?",
           ["Yazı Mezopotamya'da ortaya çıkmış, Anadolu'ya dışarıdan gelmiştir.", "Yazı iki bölgede de aynı anda bulunmuştur.", "Anadolu'da yazı hiç kullanılmamıştır.", "Yazı önce Anadolu'da bulunmuş, sonra Mezopotamya'ya gitmiştir."], "A", "orta", "Tip3f", "bilgi + farklılık", "metin", None, "c",
           "Kültürel etkileşim, bir buluşun başka bölgelere yayılmasını sağlar.", "Yazı Mezopotamya'da bulunmuş, Anadolu'ya ticaret yoluyla gelmiştir. Cevap A.",
           {"B": "Yazı önce Mezopotamya'da bulunmuştur.", "C": "Anadolu'da da yazı kullanılmıştır.", "D": "Yön ters verilmiştir."}))

yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
