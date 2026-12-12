from s5_3_2_ortak import *
G = {}; S = []; T = "T06"

V16B = {0: ["Toprak, su ve", "saman karıştırılır"], 1: "Kalıba dökülür", 2: "Güneşte kurutulur", 3: "Duvar örülür"}
G[f"{T}_01"] = vv("V16", bant=V16B)
S.append(Q("Görselde ilk yerleşimlerde evlerin yapımında kullanılan bir yapı malzemesinin hazırlanış aşamaları verilmiştir.\n\nGörselde hazırlanışı gösterilen yapı malzemesi aşağıdakilerden hangisidir?",
           ["Kerpiç", "Mermer", "Beton", "Demir"], "A", "kolay", "Tip4a", "görselli + kavram", "şema", f"gorseller/{T}_01.svg", "a",
           "Kerpiç; toprak, su ve samanın karıştırılıp kalıplanması ve güneşte kurutulmasıyla yapılır.", "Toprak, su ve saman karışımının kalıba dökülüp güneşte kurutulmasıyla kerpiç elde edilir. Çatalhöyük'teki evler kerpiçten yapılmıştır. Cevap A.",
           {"B": "Mermer doğal bir taştır, kalıba dökülmez.", "C": "Beton çok daha sonra kullanılmıştır.", "D": "Demir o dönemde işlenmiyordu."}, cizim=cz("akış", "Kerpiç yapımı (V16)")))

G[f"{T}_02"] = vv("V17", isaret=N3, bant={0: "Obsidyenin taşındığı yollar"})
S.append(Q("Haritada 1 numara Kapadokya'daki obsidyen yataklarını göstermektedir. Obsidyen, lavların hızla soğumasıyla oluşan cam gibi bir taştır.\n\n1 numaralı yerin obsidyen kaynağı olmasını sağlayan doğal özellik aşağıdakilerden hangisidir?",
           ["Geniş ormanlarla kaplı olması", "Volkanik dağların bulunması", "Denize kıyısı olması", "Büyük göllerin bulunması"], "B", "orta", "Tip3e", "görselli + neden", "harita", f"gorseller/{T}_02.svg", "a",
           "Obsidyen volkanik bir kayaçtır; volkanik dağların çevresinde bulunur.", "Obsidyen lavların hızla soğumasıyla oluşur. Kapadokya'da Göllüdağ gibi volkanik dağlar bulunduğu için burası önemli bir obsidyen kaynağıdır. Cevap B.",
           {"A": "Orman obsidyen oluşumunu sağlamaz.", "C": "Kapadokya'nın denize kıyısı yoktur.", "D": "Göller obsidyen oluşturmaz."}, cizim=cz("harita", "Obsidyen yolları (V17)")))

G[f"{T}_03"] = vv("V18", bant=V18K)
S.append(Q("Görselde Defne ve Emre, Çatalhöyük maketlerini sınıfta tanıtmaktadır. Emre şöyle demiştir:\n\n\"Maketi yaparken bir kitapta evlerin tek katlı olduğunu okuduk. İnternetteki bir yazıda ise evlerin üç katlı olduğu yazıyordu.\"\n\nDefne ile Emre'nin bu durumda yapması gereken en doğru davranış aşağıdakilerden hangisidir?",
           ["İlk okudukları bilgiyi hiç sorgulamadan ve başka kaynağa bakmadan kullanmak", "Bilgileri müze ve kazı raporu gibi güvenilir kaynaklarla karşılaştırmak", "İki bilgiyi de araştırmadan maketlerinden ve sunumlarından tamamen çıkarmak", "Sınıfta en çok beğenilen bilgiyi seçip onu doğru kabul etmek"], "B", "orta", "Tip3h", "görselli + kaynak", "resim", f"gorseller/{T}_03.svg", "c",
           "Çelişen bilgiler, güvenilir kaynaklarla karşılaştırılarak doğrulanır.", "Kaynaklar farklı bilgi verdiğinde, müze, kazı raporu gibi güvenilir kaynaklara bakılarak hangisinin doğru olduğu araştırılmalıdır. Cevap B.",
           {"A": "Sorgulamadan kullanmak yanlış bilgi yayabilir.", "C": "Araştırmadan bilgiyi çıkarmak çözüm değildir.", "D": "Beğeni doğruluk ölçütü değildir."}, cizim=cz("sahne", "Maket sunumu (V18)")))

G[f"{T}_04"] = vv("V19", isaret=N3, bant={0: "10 metre"})
S.append(Q("Görselde Göbeklitepe'deki üç yapının yukarıdan görünüşü (plan) verilmiştir. Planın sol altındaki çizgi 10 metreyi göstermektedir. 1 numaralı yapının çapı bu çizginin yaklaşık bir buçuk katıdır.\n\nBuna göre 1 numaralı yapının çapı yaklaşık kaç metredir?",
           ["5", "10", "15", "30"], "C", "orta", "Tip5c", "görselli + ölçek", "şema", f"gorseller/{T}_04.svg", "b",
           "Ölçek çizgisi, plandaki uzunlukların gerçek karşılığını gösterir.", "Ölçek çizgisi 10 metredir. Çap bunun bir buçuk katı olduğuna göre 10 + 5 = 15 metredir. Cevap C.",
           {"A": "Bu, ölçeğin yarısıdır.", "B": "Bu, ölçeğin kendisidir.", "D": "Bu, ölçeğin üç katıdır."}, cizim=cz("plan", "Göbeklitepe yukarıdan (V19)")))

G[f"{T}_05"] = vv("V20", bant={0: "Arkeolog", 1: "Can", 2: "Elif", 3: ["1. gün: Duvar dibinde obsidyen", "ok uçları bulundu."], 4: ["2. gün: Evin tabanında boyalı", "çömlek parçaları bulundu."], 5: ["3. gün: Sekinin üzerinde kilden", "kadın heykelciği bulundu."]}, zemin={3, 4, 5})
S.append(Q("Görselde bir arkeolog, kazı günlüğüne yazdığı notları Can ile Elif'e anlatmaktadır.\n\nElif, bu yerleşimde yaşayanların inançlarıyla ilgili bir yorum yapmak istemektedir. Elif'in yorumunu desteklemek için kullanabileceği buluntu aşağıdakilerden hangisidir?",
           ["Obsidyen ok uçları", "Boyalı çömlek parçaları", "Duvar dibindeki toprak", "Kilden kadın heykelciği"], "D", "orta", "Tip3k", "görselli + kanıt", "resim", f"gorseller/{T}_05.svg", "c",
           "Kadın heykelcikleri, ilk yerleşimlerde bereket ve inançla ilişkilendirilir.", "Kilden kadın heykelcikleri birçok araştırmacı tarafından bereket ve inançla ilişkilendirilir. Ok uçları avcılığı, çömlekler gündelik hayatı ve zanaatı gösterir. Cevap D.",
           {"A": "Ok uçları avcılıkla ilgilidir.", "B": "Çömlekler gündelik hayat ve zanaatla ilgilidir.", "C": "Toprak bir buluntu değildir."}, cizim=cz("sahne", "Kazı günlüğü (V20)")))

G[f"{T}_06"] = vv("V05", bant={0: "Taş aletler", 1: "Ateşin kullanılması", 2: "Tarım", 3: "Yerleşik hayat", 4: "Çanak çömlek"})
S.append(Q("Görselde insanlık tarihindeki bazı gelişmeler oluş sırasına göre verilmiştir. Zaman şeridinde tarımın hemen ardından yerleşik hayat gelmektedir.\n\nTarımın başlamasının insanları yerleşik hayata geçirmesinin en önemli nedeni aşağıdakilerden hangisidir?",
           ["Ekilen ürünlerin bakımı ve hasadı için tarlanın yakınında kalma gereği", "Avlanacak yabani hayvanların sayısının her bölgede birden ve çok artması", "Barınılan mağaraların depremler sonucunda hepsinin yıkılıp kullanılamaz olması", "Çanak çömleklerin bir yerden bir yere taşınamayacak kadar ağır olması"], "A", "zor", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_06.svg", "a",
           "Tarım, toprağa bağlı bir uğraştır; tarla başında kalmayı gerektirir.", "Ekilen ürün aylarca bakım ister ve hasat zamanı toplanır. Bu nedenle insanlar tarlalarının yakınında evler yaparak yerleşik hayata geçmiştir. Cevap A.",
           {"B": "Av hayvanlarının artması göç etmeyi engellemez.", "C": "Mağaralar yıkılmamıştır.", "D": "Çanak çömlek yerleşik hayattan sonra yaygınlaşmıştır."}, cizim=cz("zaman şeridi", "Beş gelişme (V05)")))

G[f"{T}_07"] = vv("V13", bant=V13B)
S.append(Q("Tabloda ilk yerleşimlerde kullanılan bazı ögeler ile bugün aynı ihtiyaç için kullanılan ögeler yan yana verilmiştir. Üçüncü satırda taş balta ile traktör eşleştirilmiştir.\n\nBu eşleştirme hangi alandaki gelişmeyi göstermektedir?",
           ["Barınmada kullanılan yapı malzemelerinin gelişmesini", "Tarımda kullanılan araçların gelişmesini", "Yiyecek saklama yöntemlerinin gelişmesini", "Giyecek üretiminin gelişmesini"], "B", "orta", "Tip3f", "görselli + karşılaştırma", "tablo", f"gorseller/{T}_07.svg", "a",
           "Geçmişle bugünün karşılaştırılması, teknolojik değişimi gösterir.", "Taş balta ilk yerleşimlerde toprağı işlemek ve ağaç kesmek için kullanılan bir aletti. Bugün tarlada traktör kullanılır. Bu satır tarım araçlarının gelişmesini gösterir. Cevap B.",
           {"A": "Bu, kerpiç ev ve apartman satırıdır.", "C": "Bu, çömlek ve konserve satırıdır.", "D": "Tabloda giyecekle ilgili satır yoktur."}, cizim=cz("tablo", "Geçmiş ve bugün (V13)")))

S.append(Q("Anadolu'daki ilk yerleşimlerin kurulduğu dönemle ilgili şu bilgiler verilmiştir:\n\nI. Tarım ve hayvancılık başlamıştır.\nII. Yazı henüz bulunmamıştır.\nIII. Taştan ve kemikten aletler kullanılmıştır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + tarihsel bağlam", "metin", None, "b",
           "İlk yerleşimlerde tarım ve hayvancılık vardı, yazı yoktu, taş ve kemik aletler kullanılıyordu.", "Üç bilgi de bu dönemi doğru tanımlar. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "III de doğrudur.", "C": "I de doğrudur."}))

G[f"{T}_09"] = sutun_grafik("Müzedeki ilk yerleşimler salonunda sergilenen eser sayısı", ["Çatalhöyük", "Hacılar", "Çayönü", "Göbeklitepe"], [60, 35, 25, 40], eksen="Eser sayısı", ymax=70, adim=10)
S.append(Q("Grafikte bir müzenin ilk yerleşimler salonunda sergilenen eserlerin, bulundukları yerleşimlere göre sayıları verilmiştir.\n\nGrafiğe göre en çok eserin sergilendiği yerleşim ile en az eserin sergilendiği yerleşimin eser sayıları toplamı kaçtır?",
           ["60", "75", "85", "95"], "C", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "a",
           "Grafikte en büyük ve en küçük değer bulunup toplanır.", "En çok eser Çatalhöyük'ten (60), en az eser Çayönü'nden (25) sergilenmiştir. 60 + 25 = 85. Cevap C.",
           {"A": "Bu, yalnızca Çatalhöyük'ün eser sayısıdır.", "B": "Çatalhöyük ile Hacılar'ın farkı alınıp yanlış toplanmıştır.", "D": "Çatalhöyük ile Hacılar'ın toplamıdır."}, cizim=cz("sütun grafiği", "60-35-25-40", "kod (svg)")))

S.append(Q("Çatalhöyük'te yapılan kazılarda evlerin büyüklüklerinin ve evlerde bulunan eşyaların birbirine çok benzediği görülmüştür. Diğer evlerden çok büyük ya da çok süslü bir saray kalıntısına rastlanmamıştır.\n\nBu bilgilere dayanarak Çatalhöyük'teki toplum yapısıyla ilgili ileri sürülebilecek en uygun varsayım aşağıdakilerden hangisidir?",
           ["Toplumda insanlar arasında büyük zenginlik farkları olmayabilir.", "Toplum güçlü bir kral tarafından sıkı biçimde yönetiliyor olabilir.", "Halkın büyük bölümü çok zengin bir sınıftan oluşuyor olabilir.", "Evlerin hepsi tek bir kişiye ait bir sarayın odaları olabilir."], "A", "zor", "Tip3c", "uzun şıklı + bağlam", "metin", None, "c",
           "Ev ve eşyalardaki benzerlik, toplum içindeki eşitliğe ilişkin ipucu verir.", "Evlerin ve eşyaların birbirine benzemesi, saray kalıntısı bulunmaması insanlar arasında büyük zenginlik farkı olmadığını düşündürür. Cevap A.",
           {"B": "Saray kalıntısı bulunmamıştır.", "C": "Evler ve eşyalar sade ve benzerdir.", "D": "Evler ayrı ailelere aittir."}))

S.append(Q("Çatalhöyük'te ev içlerinde ocaklar, yiyecek saklanan çömlekler, kemik iğneler ve duvar resimleri bulunmuştur.\n\nBu buluntulara dayanarak Çatalhöyük'te yaşayanlarla ilgili aşağıdaki yargılardan hangisine ulaşılamaz?",
           ["Evlerde yemek pişirdiklerine", "Yiyeceklerini kaplarda sakladıklarına", "Giysilerini diktiklerine", "Bir kral tarafından yönetildiklerine"], "D", "orta", "Tip3a", "bağlam + olumsuz", "metin", None, "a",
           "Yargılar, buluntuların gösterdikleriyle sınırlıdır.", "Ocaklar yemek pişirmeyi, çömlekler saklamayı, kemik iğneler dikişi gösterir. Yönetimle ilgili bir buluntu yoktur. Cevap D.",
           {"A": "Ocaklar bunu gösterir.", "B": "Çömlekler bunu gösterir.", "C": "Kemik iğneler bunu gösterir."}, kok_tipi="olumsuz"))

G[f"{T}_12"] = kavram("Yerleşik hayat", [("Barınma", "Kerpiç evler"), ("Beslenme", "Tarım, hayvancılık"), ("Üretim", "Çömlek, dokuma"), ("?", "Figürin, duvar resmi")])
S.append(Q("Görselde yerleşik hayatın farklı yönleri ve bu yönlere ait örnekler bir şemada verilmiştir.\n\nŞemada soru işaretiyle gösterilen yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Ulaşım", "İnanç ve sanat", "Ticaret", "Savunma"], "B", "orta", "Tip4c", "görselli + sınıflama", "şema", f"gorseller/{T}_12.svg", "a",
           "Figürinler ve duvar resimleri inanç ve sanatla ilgilidir.", "Kilden heykelcikler (figürin) inançla, duvar resimleri sanatla ilgilidir. Bu dal inanç ve sanat olmalıdır. Cevap B.",
           {"A": "Örnekler ulaşımla ilgili değildir.", "C": "Örnekler değiş tokuşla ilgili değildir.", "D": "Örnekler savunmayla ilgili değildir."}, cizim=cz("kavram haritası", "Yerleşik hayatın yönleri", "kod (svg)")))

G[f"{T}_13"] = kartlar([("I", "T biçimli dikilitaşlar", {}), ("II", "Damdan girilen bitişik evler", {}), ("III", "Ev içinde ocaklar ve duvar resimleri", {}), ("IV", "Dairesel dizilmiş taş yapılar", {})], sutun=2, numara=False, baslik="Kart etkinliği")
S.append(Q("Öğretmen, kartlarda verilen özelliklerden Çatalhöyük'e ait olanlara Ç, Göbeklitepe'ye ait olanlara G harfi yazılmasını istemiştir.\n\nBu etkinliğin doğru yapılmış hâli aşağıdakilerden hangisidir?",
           ["Ç: I, II – G: III, IV", "Ç: I, IV – G: II, III", "Ç: III, IV – G: I, II", "Ç: II, III – G: I, IV"], "D", "orta", "Tip2b", "görselli + kodlama", "kart", f"gorseller/{T}_13.svg", "b",
           "Çatalhöyük bitişik kerpiç evleriyle, Göbeklitepe dairesel taş yapıları ve T biçimli dikilitaşlarıyla tanınır.", "Damdan girilen bitişik evler (II) ve ev içi ocak ve duvar resimleri (III) Çatalhöyük'e; T biçimli dikilitaşlar (I) ve dairesel yapılar (IV) Göbeklitepe'ye aittir. Cevap D.",
           {"A": "I Göbeklitepe'ye, III Çatalhöyük'e aittir.", "B": "Kodlar ters yazılmıştır.", "C": "I ve IV Göbeklitepe'ye aittir."}, cizim=cz("kartlar", "Dört özellik", "kod (svg)")))

S.append(Q("Arda, ilk yerleşimlerle ilgili defterine şu notları yazmıştır:\n\n1. Göbeklitepe Şanlıurfa'dadır.\n2. Çatalhöyük'te evlere damdan girilirdi.\n3. Çayönü Burdur'dadır.\n4. Obsidyen volkanik bir taştır.\n\nArda'nın notlarından hangisi yanlıştır?",
           ["1", "2", "3", "4"], "C", "kolay", "Tip3d", "bilgi + hata bulma", "metin", None, "b",
           "Çayönü Diyarbakır'da, Hacılar Burdur'dadır.", "Çayönü Diyarbakır'ın Ergani ilçesindedir; Burdur'da Hacılar vardır. 3 numaralı not yanlıştır. Cevap C.",
           {"A": "Göbeklitepe Şanlıurfa'dadır.", "B": "Çatalhöyük'te evlere damdan girilirdi.", "D": "Obsidyen volkanik bir taştır."}))

yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
