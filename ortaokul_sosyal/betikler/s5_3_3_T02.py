from s5_3_3_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V04", bant={0: "Hattuşa (Çorum)"})
S.append(Q("Görselde Çorum'daki Hattuşa ören yerinde bulunan, iki yanında aslan başı kabartmaları olan ünlü bir kapı verilmiştir. Kapının yanındaki Ali, kapının büyüklüğünü göstermektedir.\n\nGörseldeki kapıyı yapan Anadolu medeniyeti aşağıdakilerden hangisidir?",
           ["Sümerler", "Hititler", "Lidyalılar", "Babilliler"], "B", "kolay", "Tip4a", "görselli + kavram", "resim", f"gorseller/{T}_01.svg", "a",
           "Aslanlı Kapı, Hititlerin başkenti Hattuşa'dadır.", "Hattuşa Hititlerin başkentidir; Aslanlı Kapı Hitit mimarisinin en bilinen örneklerinden biridir. Cevap B.",
           {"A": "Sümerler Mezopotamya'da kurulmuştur.", "C": "Lidyalıların başkenti Sardes'tir.", "D": "Babilliler Mezopotamya'da kurulmuştur."}, cizim=cz("sahne", "Aslanlı Kapı (V04)")))

G[f"{T}_02"] = vv("V07", bant=V07B)
S.append(Q("Görseldeki şemada sol daire Mezopotamya'nın, sağ daire Anadolu'nun ortak mirasa katkılarını göstermektedir. Ortadaki kesişim alanında kil tablet ve buğday demeti vardır.\n\nKesişim alanındaki ögeler aşağıdakilerden hangisini göstermektedir?",
           ["İki bölgedeki medeniyetlerin de yazı kullanıp tarım yaptığını", "Yalnız Anadolu'da yazı kullanıldığını", "Mezopotamya'da tarım yapılmadığını", "İki bölgenin hiçbir ortak özelliği olmadığını"], "A", "orta", "Tip5b", "görselli + şema okuma", "şema", f"gorseller/{T}_02.svg", "b",
           "Venn şemasında kesişim alanı ortak özellikleri gösterir.", "Kesişim alanındaki kil tablet yazıyı, buğday tarımı gösterir. İki bölgedeki medeniyetler de yazı kullanmış ve tarım yapmıştır. Cevap A.",
           {"B": "Yazı Mezopotamya'da bulunmuştur.", "C": "Mezopotamya tarımın en verimli yapıldığı yerlerdendir.", "D": "Kesişim alanı ortak özellikleri gösterir."}, cizim=cz("Venn", "Mezopotamya ve Anadolu (V07)")))

G[f"{T}_03"] = vv("V09")
S.append(Q("Görselde Zeynep, müzede Babil Kralı Hammurabi'nin kanunlarının yazılı olduğu büyük taş steli incelemektedir. Bu stel, kanunlar yazıldıktan sonra halkın görebileceği bir yere dikilmiştir.\n\nKanunların taşa yazılıp herkesin görebileceği bir yere dikilmesinin en önemli amacı aşağıdakilerden hangisidir?",
           ["Taşın süslenmesini sağlamak", "Kanunların gizli kalmasını sağlamak", "Herkesin kanunları bilmesini ve adaletin sağlanmasını", "Kralın heykelini yapmayı kolaylaştırmak"], "C", "orta", "Tip3e", "görselli + amaç", "resim", f"gorseller/{T}_03.svg", "a",
           "Yazılı ve herkese açık kanunlar keyfî uygulamaları önler.", "Kanunlar taşa yazılıp halkın görebileceği yere dikilince herkes kuralları bilir ve keyfî cezaların önüne geçilir. Cevap C.",
           {"A": "Amaç süsleme değildir.", "B": "Herkesin görebileceği yere dikilmiştir.", "D": "Stel bir kanun yazıtıdır."}, cizim=cz("sahne", "Kanun steli (V09)")))

G[f"{T}_04"] = vv("V10", bant={0: "Asur kralının kil tablet kütüphanesi"})
S.append(Q("Görselde Asurlu bir kralın Ninova'da kurdurduğu kütüphanenin canlandırması verilmiştir. Bu kütüphanede tarih, tıp, edebiyat ve gök bilimiyle ilgili binlerce kil tablet saklanmıştır.\n\nBu kütüphanenin günümüz araştırmacıları için önemi aşağıdakilerden hangisidir?",
           ["Mezopotamya'nın geçmişi hakkında yazılı kaynak sağlaması", "Bugünkü kitapların basılmasını sağlaması", "Asurluların yazıyı bilmediğini göstermesi", "Tabletlerin yalnızca süs eşyası olduğunu göstermesi"], "A", "orta", "Tip3h", "görselli + kaynak", "resim", f"gorseller/{T}_04.svg", "a",
           "Yazılı tabletler, geçmiş medeniyetler için en önemli kaynaklardandır.", "Kütüphanedeki tabletler Mezopotamya'nın tarihi, bilimi ve edebiyatı hakkında bilgi veren yazılı kaynaklardır. Cevap A.",
           {"B": "Matbaa çok sonra bulunmuştur.", "C": "Tabletler Asurluların yazıyı kullandığını gösterir.", "D": "Tabletlerde bilgi yazılıdır."}, cizim=cz("sahne", "Tablet kütüphanesi (V10)")))

G[f"{T}_05"] = vv("V11", isaret={0: "1", 1: "2"})
S.append(Q("Haritada 1 numara Mezopotamya'daki Asur şehrini, 2 numara Kayseri'deki Kültepe'yi göstermektedir. Sağ alttaki kutuda kil tablet ve kumaş topları vardır.\n\nHaritadaki kesikli yol aşağıdakilerden hangisini göstermektedir?",
           ["Hititlerin Mezopotamya'ya göç etmesini", "Asurlu tüccarların Anadolu ile ticaret yapmasını", "Sümerlerin Anadolu'da zigurat yapmasını", "Lidyalıların paralarını Mezopotamya'ya taşımasını"], "B", "orta", "Tip4b", "görselli + harita", "harita", f"gorseller/{T}_05.svg", "b",
           "Asurlular Kültepe'de ticaret merkezleri kurmuştur.", "Yol, Asur şehrinden Kültepe'ye uzanır. Asurlu tüccarlar Anadolu'ya kumaş getirmiş, Anadolu'dan maden götürmüş, yazışmalarını kil tabletlere yazmıştır. Cevap B.",
           {"A": "Ok Mezopotamya'dan Anadolu'ya yönelmiştir.", "C": "Zigurat Mezopotamya'ya özgüdür.", "D": "Lidyalılar çok daha sonra yaşamıştır."}, cizim=cz("harita", "Asur-Kültepe yolu (V11)")))

G[f"{T}_06"] = vv("V13", bant={0: "Bilim ve düşünceyi simgeleyen nesneler"})
S.append(Q("Görselde Batı Anadolu kıyılarında yaşayan İyonların bilim ve düşünceye katkısını simgeleyen bugünkü parşömen, papirüs, pergel ve küre örnekleri verilmiştir. Milet gibi İyon şehirlerinde doğa olaylarının nedenlerini araştıran düşünürler yetişmiştir.\n\nGörseldeki nesneler İyonların ortak mirasa daha çok hangi alanda katkı yaptığını göstermektedir?",
           ["Mimari", "Hukuk", "Hayvancılık", "Bilim ve felsefe"], "D", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_06.svg", "a",
           "İyonya, bilim ve felsefenin geliştiği bir merkezdir.", "Parşömen ve papirüs yazılı bilgiyi, pergel geometriyi, küre coğrafya ve gök bilimini çağrıştırır. Bu nesneler bilim ve felsefeyi gösterir. Cevap D.",
           {"A": "Görselde yapı yoktur.", "B": "Görselde kanunla ilgili öge yoktur.", "C": "Görselde hayvan yoktur."}, cizim=cz("nesne", "Bilim ve düşünce (V13)")))

G[f"{T}_07"] = zaman([("Yaklaşık 5200 yıl önce", "Sümerler yazıyı buldu.", ""), ("Yaklaşık 3750 yıl önce", "Hammurabi Kanunları yazıldı.", ""), ("Yaklaşık 3250 yıl önce", "Hititler Kadeş Antlaşması'nı imzaladı.", ""), ("Yaklaşık 2650 yıl önce", "Lidyalılar madenî parayı kullandı.", "")], baslik="Ortak mirasa katkılar")
S.append(Q("Görseldeki zaman şeridinde bazı medeniyetlerin ortak mirasa katkıları, günümüzden ne kadar önce gerçekleştiğiyle birlikte verilmiştir.\n\nZaman şeridine göre aşağıdakilerden hangisi doğrudur?",
           ["Madenî para, yazıdan önce kullanılmıştır.", "Kadeş Antlaşması, Hammurabi Kanunları'ndan önce imzalanmıştır.", "Yazı, madenî paradan önce kullanılmaya başlanmıştır.", "Hammurabi Kanunları, yazının bulunmasından önce yazılmıştır."], "C", "orta", "Tip3i", "görselli + sıralama", "zaman şeridi", f"gorseller/{T}_07.svg", "b",
           "Günümüzden daha uzak olan olay daha önce gerçekleşmiştir.", "Yazı yaklaşık 5200 yıl önce, madenî para yaklaşık 2650 yıl önce kullanılmaya başlanmıştır. Yazı daha önce gelir. Cevap C.",
           {"A": "Madenî para çok daha sonradır.", "B": "Kadeş Antlaşması daha sonradır.", "D": "Kanunlar yazıyla yazılmıştır; yazı daha öncedir."}, cizim=cz("zaman şeridi", "Dört katkı", "kod (svg)")))

S.append(Q("Hititlerle ilgili şu bilgiler verilmiştir:\n\nI. Başkentleri Hattuşa'dır.\nII. Mısırlılarla Kadeş Antlaşması'nı imzalamışlardır.\nIII. Madenî parayı ilk kullanan medeniyettir.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Hititlerin başkenti Hattuşa'dır; Kadeş Antlaşması bilinen en eski yazılı antlaşmalardandır.", "I ve II Hititler için doğrudur. Madenî parayı ilk kullananlar Lidyalılardır (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

G[f"{T}_09"] = daire_grafik("En ilginç bulunan katkı (40 öğrenci)", ["Yazı (%50)", "Tekerlek (%25)", "Para (%15)", "Kanun (%10)"], [50, 25, 15, 10])
S.append(Q("Bir sınıftaki 40 öğrenciye Mezopotamya ve Anadolu medeniyetlerinin katkılarından en ilginç bulduğu sorulmuş, sonuçlar daire grafiğinde gösterilmiştir.\n\nGrafiğe göre tekerleği ve parayı seçen öğrencilerin toplam sayısı kaçtır?",
           ["10", "16", "20", "24"], "B", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "a",
           "Yüzdelik dilim, toplamın o kadarlık kısmıdır.", "Tekerlek %25: 40'ın dörtte biri 10. Para %15: 40 × 15 ÷ 100 = 6. Toplam 10 + 6 = 16. Cevap B.",
           {"A": "Bu, yalnız tekerleği seçenlerdir.", "C": "Bu, yazıyı seçenlerdir.", "D": "Yüzdeler yanlış hesaplanmıştır."}, cizim=cz("daire grafiği", "50-25-15-10", "kod (svg)")))

S.append(Q("Urartular, Van çevresindeki dağlardan getirdikleri suyu kilometrelerce uzunluktaki kanallarla tarlalara ve şehirlere ulaştırmıştır. Bu kanallardan bazıları yaklaşık 2800 yıldır kullanılmaktadır.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Urartular suya hiç önem vermemiş, kanalları süs için yapmıştır.", "Urartular tarım yapmayıp yalnızca ticaretle geçimini sağlamıştır.", "Urartuların kanalları yapıldıktan kısa süre sonra yıkılmıştır.", "Urartular sağlam yapılarla suyu tarım için kullanmayı başarmıştır."], "D", "zor", "Tip3j", "uzun şıklı + bağlam", "metin", None, "a",
           "Sulama kanalları tarımı, sağlam yapım tekniği ise mimarlık becerisini gösterir.", "Suyun tarlalara taşınması tarım için önem verildiğini, kanalların bugün hâlâ kullanılması da sağlam yapıldığını gösterir. Cevap D.",
           {"A": "Kanallar suyu tarlalara taşımak için yapılmıştır.", "B": "Su tarlalara götürülmüştür; tarım yapılmıştır.", "C": "Bazıları hâlâ kullanılmaktadır."}))

S.append(Q("Mezopotamya'da ziguratlar ve evler çoğunlukla kerpiçten yapılmıştır. Anadolu'daki Hitit ve Urartu yapılarında ise büyük taşlar kullanılmıştır.\n\nİki bölgedeki yapı malzemesinin farklı olmasının en önemli nedeni aşağıdakilerden hangisidir?",
           ["Bölgelerin doğal kaynaklarının farklı olması", "Mezopotamya'da hiç usta bulunmaması", "Anadolu'da hiç toprak bulunmaması", "İki bölgede de aynı inancın olması"], "A", "orta", "Tip3f", "bağlam + farklılık", "metin", None, "c",
           "Medeniyetler yapılarında çevrelerinde kolay buldukları malzemeyi kullanır.", "Mezopotamya'daki ovalarda taş azdır ama kil çoktur; Anadolu'nun dağlık alanlarında ise taş boldur. Malzeme farkı doğal kaynak farkından doğar. Cevap A.",
           {"B": "Mezopotamya'da ziguratlar gibi büyük yapılar yapılmıştır.", "C": "Anadolu'da toprak da vardır.", "D": "İnanç, malzeme seçimini açıklamaz."}))

S.append(Q("Mezopotamya ve Anadolu medeniyetleri birbirleriyle ilişki kurmuş, birçok yönden benzerlik göstermiştir.\n\nAşağıdakilerden hangisi Mezopotamya ve Anadolu medeniyetlerinin benzer yönlerinden biri DEĞİLDİR?",
           ["Tarımla uğraşmaları", "Çivi yazısını kullanmaları", "Çok tanrılı inanca sahip olmaları", "İkisinde de madenî paranın ilk kez basılması"], "D", "orta", "Tip3a", "bilgi + olumsuz", "metin", None, "b",
           "Madenî parayı ilk kez Anadolu'daki Lidyalılar kullanmıştır.", "İki bölgedeki medeniyetler de tarım yapmış, çivi yazısını kullanmış ve çok tanrılı inanca sahip olmuştur. Madenî para ise yalnızca Lidyalılarla ilişkilidir. Cevap D.",
           {"A": "Tarım iki bölgede de yapılmıştır.", "B": "Hititler de çivi yazısını kullanmıştır.", "C": "İki bölgede de çok tanrılı inanç vardır."}, kok_tipi="olumsuz"))

G[f"{T}_13"] = kartlar([("I", "Zigurat", {}), ("II", "Kadeş Antlaşması", {}), ("III", "Hammurabi Kanunları", {}), ("IV", "Madenî para", {})], sutun=2, numara=False, baslik="Kart etkinliği")
S.append(Q("Öğretmen, kartlardaki katkılardan Mezopotamya'ya ait olanlara M, Anadolu'ya ait olanlara A harfi yazılmasını istemiştir.\n\nBu etkinliğin doğru yapılmış hâli aşağıdakilerden hangisidir?",
           ["M: I, II – A: III, IV", "M: II, IV – A: I, III", "M: I, III – A: II, IV", "M: III, IV – A: I, II"], "C", "orta", "Tip2b", "görselli + kodlama", "kart", f"gorseller/{T}_13.svg", "b",
           "Zigurat Sümerlerin, Hammurabi Kanunları Babillilerin; Kadeş Antlaşması Hititlerin, madenî para Lidyalıların katkısıdır.", "Zigurat (I) ve Hammurabi Kanunları (III) Mezopotamya'ya; Kadeş Antlaşması (II) ve madenî para (IV) Anadolu'ya aittir. Cevap C.",
           {"A": "II Anadolu'ya, III Mezopotamya'ya aittir.", "B": "Kodlar ters yazılmıştır.", "D": "I Mezopotamya'ya, IV Anadolu'ya aittir."}, cizim=cz("kartlar", "Dört katkı", "kod (svg)")))

S.append(Q("Arda, medeniyetlerle ilgili defterine şu notları yazmıştır:\n\n1. Sümerler yazıyı bulmuştur.\n2. Lidyalılar madenî parayı ilk kullanan medeniyettir.\n3. Hititler Mezopotamya'da kurulmuştur.\n4. Urartular sulama kanalları yapmıştır.\n\nArda'nın notlarından hangisi yanlıştır?",
           ["1", "2", "3", "4"], "C", "kolay", "Tip3d", "bilgi + hata bulma", "metin", None, "a",
           "Hititler Anadolu'da kurulmuştur.", "Hititler Orta Anadolu'da kurulmuş, başkentleri Hattuşa'dır. 3. not yanlıştır. Cevap C.",
           {"A": "Sümerler yazıyı bulmuştur.", "B": "Lidyalılar madenî parayı ilk kullanmıştır.", "D": "Urartular sulama kanallarıyla tanınır."}))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
