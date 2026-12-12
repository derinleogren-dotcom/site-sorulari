from s5_3_3_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", bant={0: "Mezopotamya · Sümerler"})
S.append(Q("Görselde Mezopotamya'da Sümerlerin yaptığı basamaklı bir yapı verilmiştir. Bu yapılar tapınak, gözlem yeri, ambar ve okul olarak kullanılmıştır.\n\nGörseldeki yapıya ne ad verilir?",
           ["Zigurat", "Piramit", "Kervansaray", "Aslanlı Kapı"], "A", "kolay", "Tip4a", "görselli + kavram", "resim", f"gorseller/{T}_01.svg", "a",
           "Sümerlerin basamaklı tapınaklarına zigurat denir.", "Basamaklı, katlı yapı Sümerlerin ziguratıdır. Ziguratlar tapınak, gözlem yeri, ambar ve okul olarak kullanılmıştır. Cevap A.",
           {"B": "Piramitler Mısır'dadır ve sivri uçludur.", "C": "Kervansaraylar çok sonraki dönemde yapılmış konaklama yerleridir.", "D": "Aslanlı Kapı Hititlere aittir."}, cizim=cz("sahne", "Zigurat (V01)")))

G[f"{T}_02"] = vv("V02")
S.append(Q("Görselde Sümerlerin kullandığı bir kil tablet ve sivri uçlu bir kalem verilmiştir. Sümerler yaş kilden yaptıkları tabletlerin üzerine bu kalemle çivi biçimli işaretler çizmiştir.\n\nGörselde Sümerlerin insanlığa kazandırdığı hangi buluş gösterilmektedir?",
           ["Tekerlek", "Para", "Yazı", "Takvim"], "C", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "a",
           "Sümerler çivi yazısını bulmuştur; yazıyla tarih çağları başlamıştır.", "Kil tablet üzerine çivi biçimli işaretler çizmek, Sümerlerin bulduğu çivi yazısıdır. Yazının bulunmasıyla tarih çağları başlamıştır. Cevap C.",
           {"A": "Tekerlek araba görseliyle gösterilir.", "B": "Para Lidyalılarla ilişkilidir.", "D": "Takvim de Sümerlere aittir ama görselde yazı aracı vardır."}, cizim=cz("nesne", "Kil tablet ve kalem (V02)")))

G[f"{T}_03"] = vv("V03", bant={0: "Sümerlerin tekerlekli arabası"})
S.append(Q("Görselde Sümerlerin kullandığı tekerlekli bir araba verilmiştir. Tekerlek, Mezopotamya'da Sümerler tarafından icat edilmiştir.\n\nTekerleğin icadının insanların hayatına en önemli etkisi aşağıdakilerden hangisidir?",
           ["Yazının bulunmasını sağlamıştır.", "Yük ve insan taşımayı kolaylaştırıp ticareti geliştirmiştir.", "Tapınakların yapımını sona erdirmiştir.", "Tarımın tamamen bırakılmasına yol açmıştır."], "B", "orta", "Tip3j", "görselli + sonuç", "resim", f"gorseller/{T}_03.svg", "a",
           "Tekerlek ulaşımı ve ticareti kolaylaştırmıştır.", "Tekerlekli arabalarla ağır yükler ve insanlar daha kolay taşınmış, ürünler uzak yerlere götürülerek ticaret gelişmiştir. Cevap B.",
           {"A": "Yazı tekerlekle ilgili değildir.", "C": "Ziguratlar yapılmaya devam etmiştir.", "D": "Tekerlek tarımı da kolaylaştırmıştır."}, cizim=cz("sahne", "Tekerlekli araba (V03)")))

G[f"{T}_04"] = vv("V06", isaret={3: "1", 4: "2", 6: "3", 0: "4"})
S.append(Q("Haritada Anadolu (turuncu) ve Mezopotamya (yeşil) ile bazı medeniyetlerin merkezleri gösterilmiştir. Dört merkezin yanına numara yazılmıştır; numarasız daireler başka merkezlerdir.\n\nDoğu Anadolu'da, bugünkü Van ilinde kurulan ve Urartuların başkenti olan Tuşpa hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "4"], "C", "orta", "Tip4b", "görselli + harita", "harita", f"gorseller/{T}_04.svg", "b",
           "Tuşpa, Doğu Anadolu'da Van Gölü kıyısındadır.", "1 Hattuşa (Orta Anadolu), 2 Sardes (Batı Anadolu), 3 Tuşpa (Doğu Anadolu, Van), 4 Ur (Güney Mezopotamya) merkezidir. Cevap C.",
           {"A": "1 Hititlerin başkenti Hattuşa'dır.", "B": "2 Lidyalıların başkenti Sardes'tir.", "D": "4 Mezopotamya'daki Ur şehridir."}, cizim=cz("harita", "Anadolu ve Mezopotamya merkezleri (V06)")))

G[f"{T}_05"] = vv("V08", bant=V08B)
S.append(Q("Tabloda Mezopotamya ve Anadolu medeniyetlerinin bazı alanlardaki katkıları resimlerle gösterilmiştir. Anadolu sütununun hukuk satırı boş bırakılmıştır.\n\nBoş hücreye aşağıdakilerden hangisi yazılabilir?",
           ["Sümerlerin zigurat yapması", "Hititlerin yazılı kanunları", "Lidyalıların parayı kullanması", "Urartuların su kanalları"], "B", "orta", "Tip5b", "görselli + tablo tamamlama", "tablo", f"gorseller/{T}_05.svg", "a",
           "Hititler yazılı kanunlar hazırlamıştır.", "Hukuk satırına Anadolu'dan bir katkı yazılmalıdır. Hititler yazılı kanunlar hazırlamış, Kadeş Antlaşması'nı imzalamıştır. Cevap B.",
           {"A": "Sümerler Mezopotamya'dadır ve zigurat mimaridir.", "C": "Para ekonomiyle ilgilidir.", "D": "Su kanalları tarım ve mimariyle ilgilidir."}, cizim=cz("tablo", "Katkılar tablosu (V08)")))

G[f"{T}_06"] = vv("V05", bant={0: "Lidyalıların kullandığı ilk sikkeler", 1: "Bugünkü madenî paralar"})
S.append(Q("Görselde Lidyalıların kullandığı ilk madenî paralar (sikkeler) ile bugün kullandığımız madenî paralar verilmiştir.\n\nBu görsellerden ulaşılabilecek en kapsamlı yargı aşağıdakilerden hangisidir?",
           ["Lidyalılar bugünkü paraların aynısını kullanmıştır.", "Madenî paralar artık hiç kullanılmamaktadır.", "Para yalnızca Anadolu'da kullanılmaktadır.", "Geçmiş medeniyetlerin katkıları bugün de sürmektedir."], "D", "orta", "Tip3l", "görselli + genelleme", "resim", f"gorseller/{T}_06.svg", "a",
           "Ortak miras, geçmiş medeniyetlerin bugün de süren katkılarıdır.", "Lidyalıların ilk kullandığı madenî paranın benzerleri bugün de kullanılmaktadır. Bu, geçmiş medeniyetlerin katkılarının bugün de sürdüğünü gösterir. Cevap D.",
           {"A": "Biçimleri ve malzemeleri farklıdır.", "B": "Madenî paralar bugün de kullanılmaktadır.", "C": "Para bütün dünyada kullanılmaktadır."}, cizim=cz("karşılaştırma", "İlk sikke ve bugünkü para (V05)")))

G[f"{T}_07"] = kartlar([("1", "Sümerler – Çivi yazısı", {}), ("2", "Babilliler – Hammurabi Kanunları", {}), ("3", "Urartular – İlk madenî para", {}), ("4", "Hititler – Kadeş Antlaşması", {})], sutun=2, numara=False, baslik="Medeniyet – katkı kartları")
S.append(Q("Görseldeki kartlarda bazı medeniyetler ve ortak mirasa katkıları eşleştirilmiştir.\n\nKartlardan hangisinde hatalı bir eşleştirme yapılmıştır?",
           ["1", "2", "3", "4"], "C", "orta", "Tip3d", "görselli + hata bulma", "kart", f"gorseller/{T}_07.svg", "a",
           "İlk madenî parayı Lidyalılar kullanmıştır.", "Madenî parayı ilk kullanan medeniyet Lidyalılardır. Urartular su kanalları, kaleler ve maden işçiliğiyle tanınır. 3. kart hatalıdır. Cevap C.",
           {"A": "Çivi yazısını Sümerler bulmuştur.", "B": "Hammurabi Kanunları Babillilere aittir.", "D": "Kadeş Antlaşması'nı Hititler imzalamıştır."}, cizim=cz("kartlar", "Dört eşleştirme", "kod (svg)")))

S.append(Q("Mezopotamya medeniyetlerinin ortak mirasa yaptığı katkılarla ilgili şu bilgiler verilmiştir:\n\nI. Sümerler yazıyı bulmuştur.\nII. Sümerler tekerleği icat etmiştir.\nIII. Babilliler madenî parayı ilk kez kullanmıştır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "kolay", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Yazı ve tekerlek Sümerlerin, madenî para Lidyalıların katkısıdır.", "Sümerler yazıyı (I) ve tekerleği (II) insanlığa kazandırmıştır. Madenî parayı ilk kullananlar Anadolu'daki Lidyalılardır (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlıştır."}))

G[f"{T}_09"] = sutun_grafik("Müzenin eski medeniyetler salonundaki eser sayısı", ["Sümerler", "Babilliler", "Asurlular", "Hititler"], [45, 30, 25, 50], eksen="Eser sayısı", ymax=60, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir müzenin eski medeniyetler salonunda sergilenen eserlerin medeniyetlere göre sayısı verilmiştir.\n\nGrafiğe göre bu salonda Mezopotamya medeniyetlerine ait toplam kaç eser sergilenmektedir?",
           ["75", "100", "125", "150"], "B", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "b",
           "Sümerler, Babilliler ve Asurlular Mezopotamya'da; Hititler Anadolu'da kurulmuştur.", "Mezopotamya medeniyetleri Sümerler (45), Babilliler (30) ve Asurlulardır (25). 45 + 30 + 25 = 100. Hititler Anadolu medeniyetidir. Cevap B.",
           {"A": "Bu, Sümerler ile Babillilerin toplamıdır.", "C": "Hititler de eklenip Asurlular çıkarılmıştır.", "D": "Bu, dört medeniyetin toplamıdır."}, cizim=cz("sütun grafiği", "45-30-25-50", "kod (svg)")))

S.append(Q("Kayseri'deki Kültepe'de, Asurlu tüccarların yaklaşık 4 bin yıl önce yazdığı binlerce kil tablet bulunmuştur. Bu tabletler Anadolu'da bulunan en eski yazılı belgelerdir. Tabletlerde ticaret anlaşmaları ve mektuplar yer almaktadır.\n\nBu bilgilerden çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Anadolu'ya yazı, Asurlu tüccarlar aracılığıyla gelmiştir.", "Asurlular Anadolu'ya yalnızca savaş amacıyla gelmiştir.", "Anadolu'da yazı, Asurlulardan çok önce kullanılıyordu.", "Kil tabletler yalnızca dinî konularda yazılmıştır."], "A", "orta", "Tip3e", "uzun şıklı + bağlam", "metin", None, "a",
           "Ticaret, kültürlerin ve buluşların yayılmasını sağlar.", "Anadolu'daki en eski yazılı belgeler Asurlu tüccarların tabletleridir. Bu, yazının Anadolu'ya ticaret yoluyla Asurlularla geldiğini gösterir. Cevap A.",
           {"B": "Tabletler ticaret anlaşmalarıdır.", "C": "Bunlar Anadolu'daki en eski yazılı belgelerdir.", "D": "Tabletlerde ticaret ve mektuplar vardır."}))

S.append(Q("Babil Kralı Hammurabi'nin kanunlarında \"göze göz, dişe diş\" anlayışıyla ağır cezalar verilmiştir. Hititlerin kanunlarında ise suçların çoğunda suçlunun zararı para ya da mal ödeyerek karşılaması istenmiştir.\n\nBu bilgilere göre Babil ve Hitit kanunları ile ilgili aşağıdakilerden hangisi söylenebilir?",
           ["İki medeniyetin kanunları tamamen aynıdır.", "Babillilerin yazılı kanunları yoktur.", "Hititler suçları hiç cezalandırmamıştır.", "Hitit kanunları Babil kanunlarına göre daha yumuşaktır."], "D", "orta", "Tip3f", "bağlam + karşılaştırma", "metin", None, "c",
           "Hitit kanunlarında tazminat, Babil kanunlarında misilleme cezası öne çıkar.", "Babil kanunlarında ağır misilleme cezaları, Hitit kanunlarında ise zararı ödeme (tazminat) öne çıkar. Hitit kanunları daha yumuşaktır. Cevap D.",
           {"A": "Ceza anlayışları farklıdır.", "B": "Hammurabi Kanunları yazılıdır.", "C": "Hititler zararı ödeterek cezalandırmıştır."}))

S.append(Q("Anadolu'da kurulan medeniyetler, insanlığın ortak mirasına önemli katkılar yapmıştır.\n\nAşağıdakilerden hangisi Anadolu medeniyetlerinin ortak mirasa katkılarından biri DEĞİLDİR?",
           ["Sümerlerin zigurat yapması", "Lidyalıların madenî parayı kullanması", "Hititlerin Kadeş Antlaşması'nı imzalaması", "Urartuların sulama kanalları yapması"], "A", "kolay", "Tip3a", "bilgi + olumsuz", "metin", None, "a",
           "Sümerler Mezopotamya'da kurulmuştur.", "Lidyalılar, Hititler ve Urartular Anadolu medeniyetleridir. Sümerler ise Mezopotamya'da kurulmuştur; zigurat Mezopotamya'nın katkısıdır. Cevap A.",
           {"B": "Lidyalılar Anadolu'dadır.", "C": "Hititler Anadolu'dadır.", "D": "Urartular Anadolu'dadır."}, kok_tipi="olumsuz"))

S.append(Q("Dicle ve Fırat nehirleri arasında kalan bölgeye Mezopotamya denir. Bu bölgede birçok medeniyet kurulmuştur.\n\nAşağıdaki medeniyetlerden hangisi Mezopotamya'da kurulmuştur?",
           ["Hititler", "Frigler", "Babilliler", "Lidyalılar"], "C", "kolay", "Tip4c", "bilgi + sınıflama", "metin", None, "a",
           "Sümerler, Akadlar, Babilliler ve Asurlular Mezopotamya'da kurulmuştur.", "Babilliler Mezopotamya'da kurulmuştur. Hititler, Frigler ve Lidyalılar Anadolu medeniyetleridir. Cevap C.",
           {"A": "Hititler Orta Anadolu'da kurulmuştur.", "B": "Frigler Orta Anadolu'da kurulmuştur.", "D": "Lidyalılar Batı Anadolu'da kurulmuştur."}))

G[f"{T}_14"] = karsilastir(("Sümerler", ["Çivi yazısını buldu.", "Zigurat yaptı.", "Tarımla uğraştı."]), ("Hititler", ["Çivi yazısını kullandı.", "Aslanlı Kapı'yı yaptı.", "Tarımla uğraştı."]))
S.append(Q("Görselde Sümerler ile Hititler hakkında bazı bilgiler karşılaştırılmıştır.\n\nBu bilgilere göre iki medeniyetin benzer yönleri aşağıdakilerden hangisinde birlikte verilmiştir?",
           ["Çivi yazısını kullanmaları ve tarımla uğraşmaları", "Zigurat yapmaları ve tarımla uğraşmaları", "Aslanlı Kapı'yı yapmaları ve yazıyı bulmaları", "Zigurat yapmaları ve çivi yazısını kullanmaları"], "A", "orta", "Tip5d", "görselli + benzerlik", "kart", f"gorseller/{T}_14.svg", "b",
           "Benzerlik, iki tarafta da bulunan ortak özelliktir.", "İki medeniyet de çivi yazısını kullanmış (Sümerler bulmuş, Hititler kullanmış) ve tarımla uğraşmıştır. Cevap A.",
           {"B": "Zigurat yalnız Sümerlerdedir.", "C": "Aslanlı Kapı yalnız Hititlerdedir; yazıyı Sümerler bulmuştur.", "D": "Zigurat yalnız Sümerlerdedir."}, cizim=cz("karşılaştırma", "Sümerler ve Hititler", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
