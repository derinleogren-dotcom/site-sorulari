from s5_3_3_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V06", isaret={3: "1", 4: "2", 6: "3", 5: "4", 0: "5", 1: "6"})
S.append(OQ("Haritada Anadolu (turuncu) ve Mezopotamya (yeşil) ile eski medeniyetlerin bazı merkezleri numaralandırılmıştır. Numarasız daireler başka merkezlerdir. Mavi çizgiler Dicle ve Fırat nehirlerini göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı merkezlerden hangileri Mezopotamya'dadır?", "5 ve 6 (Ur ve Babil). Her doğru numara 2 puan.", 4, "a"),
             ("b", "1, 2, 3 ve 4 numaralı merkezler hangi Anadolu medeniyetlerinin başkentidir?", "1 Hattuşa – Hititler, 2 Sardes – Lidyalılar, 3 Tuşpa – Urartular, 4 Gordion – Frigler. Her doğru medeniyet 1 puan.", 4, "a"),
             ("c", "Dicle ve Fırat nehirlerinin Mezopotamya'daki medeniyetlerin gelişmesine bir etkisini yazınız.", "Toprakları verimli kılarak tarımı geliştirmiştir; sulama imkânı sağlamıştır; ulaşım ve ticareti kolaylaştırmıştır. Gerekçeli bir etki 4 puan.", 4, "b")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Medeniyetlerin konumu katkılarını ve yaşayışlarını etkiler.", "", cizim=cz("harita", "Anadolu ve Mezopotamya merkezleri (V06)")))

G[f"{T}_02"] = vv("V08", bant=V08B)
S.append(OQ("Tabloda Mezopotamya ve Anadolu medeniyetlerinin yazı, mimari, ekonomi ve hukuk alanlarındaki bazı katkıları resimlerle gösterilmiştir. Anadolu sütununun hukuk satırı boştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Anadolu sütununun hukuk satırına yazılabilecek bir katkıyı ve bu katkıyı yapan medeniyeti yazınız.", "Hititlerin yazılı kanunları ya da Hititlerin Kadeş Antlaşması (katkı 2, medeniyet 2).", 4, "a"),
             ("b", "Tablonun hangi satırında iki bölgede de aynı katkı görülmektedir? Bu benzerliği açıklayınız.", "Yazı satırı (2). İki bölgede de kil tablet üzerine çivi yazısı kullanılmıştır (2).", 4, "b"),
             ("c", "Mimari satırına göre iki bölge arasındaki bir farklılığı yazınız.", "Mezopotamya'da basamaklı zigurat (kerpiç), Anadolu'da taştan aslanlı kapı yapılmıştır. Yapı türü ya da malzeme farkını belirten cevap 4 puan.", 4, "c")],
            "orta", "K3", f"gorseller/{T}_02.svg", "tablo", "Tablolar katkıları karşılaştırmayı kolaylaştırır.", "", cizim=cz("tablo", "Katkılar tablosu (V08)")))

G[f"{T}_03"] = vv("V07", bant=V07B)
S.append(OQ("Görseldeki şemada sol daire Mezopotamya'nın, sağ daire Anadolu'nun katkılarını, kesişim alanı ise ortak özellikleri göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Şemanın üç bölümündeki ögeleri adlarıyla yazınız.", "Mezopotamya: zigurat, kanun steli · Ortak: kil tablet (yazı), buğday (tarım) · Anadolu: aslanlı kapı, sikke (para). Her bölüm 2 puan.", 6, "b"),
             ("b", "Tekerlek, Kadeş Antlaşması ve çok tanrılı inanç şemanın hangi bölümlerine eklenmelidir? Şema üzerinde gösteriniz.", "Tekerlek: Mezopotamya · Kadeş Antlaşması: Anadolu · Çok tanrılı inanç: Ortak. Her doğru yerleştirme 2 puan.", 6, "c")],
            "orta", "K15", f"gorseller/{T}_03.svg", "şema", "Venn şeması benzerlik ve farklılıkları birlikte gösterir.", "", cizim=cz("Venn", "Mezopotamya ve Anadolu (V07)")))

G[f"{T}_04"] = vv("V14", bant={i: str(i + 1) for i in range(6)})
S.append(OQ("Görselde altı eser numaralandırılmıştır (eserler zaman sırasına göre dizilmemiştir): 1 zigurat, 2 kanun steli, 3 kil tablet arşivi, 4 aslanlı kapı, 5 kale, 6 sikke.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her eseri yapan medeniyeti yazınız.", "1 Sümerler (başka bir Mezopotamya medeniyeti de kabul), 2 Babilliler, 3 Asurlular (Hitit arşivi de kabul), 4 Hititler, 5 Urartular (Hititler de kabul), 6 Lidyalılar. Her doğru eşleştirme 1 puan.", 6, "a"),
             ("b", "Bu eserlerden İKİSİNİ seçerek bugünkü hayatımızdaki karşılıklarını yazınız.", "Örnekler: stel – yazılı kanunlar, anayasa; tablet arşivi – kütüphane, arşiv; sikke – madenî para; kale – savunma yapıları; zigurat – gözlemevi, okul. Her doğru karşılık 3 puan.", 6, "a")],
            "orta", "K7", f"gorseller/{T}_04.svg", "görsel", "Eserler, medeniyetlerin ortak mirasa katkısını gösterir.", "", cizim=cz("zaman şeridi", "Altı eser (V14)")))

G[f"{T}_05"] = tablo_svg(["Medeniyet", "Katkısı"], [["Sümerler", "Madenî para"], ["Lidyalılar", "Yazı"], ["Hititler", "Kadeş Antlaşması"], ["Urartular", "Su kanalları"]], genis=[450, 550], ust="Arda'nın eşleştirmesi")
S.append(OQ("Tabloda Arda'nın medeniyetlerle katkılarını eşleştirmesi verilmiştir. Arda iki satırda hata yapmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve doğru biçimde yeniden yazınız.", "Sümerler – Yazı (4); Lidyalılar – Madenî para (4). Her satırda hatayı bulma 2, doğru yazma 2 puan.", 8, "a"),
             ("b", "Düzelttiğiniz katkılardan birinin bugünkü hayatımızdaki önemini açıklayınız.", "Yazı: bilgiler kaydedilir, eğitim ve iletişim sağlanır. Para: alışveriş kolaylaşır, ticaret yapılır. Gerekçeli açıklama 4 puan.", 4, "a")],
            "kolay", "K1", f"gorseller/{T}_05.svg", "tablo", "Bilgiler kaynaklarla karşılaştırılarak düzeltilir.", "", cizim=cz("tablo", "Hatalı eşleştirme", "kod (svg)")))

S.append(OQ("Kerem şöyle demiştir:\n\n\"Mezopotamya ve Anadolu medeniyetlerinin hiçbir benzerliği yoktur; çünkü farklı bölgelerde kurulmuşlardır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kerem'in görüşü doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Farklı bölgelerde kurulsalar da birbirleriyle ticaret yapmış ve etkileşim içinde olmuşlardır (2).", 4, "b"),
             ("b", "İki bölgedeki medeniyetlerin İKİ benzerliğini yazınız (3. sorudaki şemada gösterilen tarım ve yazı dışında).", "Çok tanrılı inanca sahip olmaları; yazılı kanunlar hazırlamaları; ticaret yapmaları; tapınaklar yapmaları; çok tanrılı inanca sahip olmaları; yazılı kanunlar hazırlamaları; şehirler kurmaları. Her benzerlik 4 puan.", 8, "b")],
            "orta", "K2", None, "metin", "Farklı bölgelerdeki medeniyetler etkileşimle benzer özellikler kazanabilir.", ""))

G[f"{T}_07"] = kartlar([("Katkı", "Yazı", {}), ("Katkı", "Tekerlek", {}), ("Katkı", "Yazılı kanun", {}), ("Katkı", "Antlaşma", {}), ("Katkı", "Madenî para", {})], sutun=3, numara=False, baslik="Ortak mirasa katkılar")
S.append(OQ("Görselde Mezopotamya ve Anadolu medeniyetlerinin ortak mirasa beş katkısı verilmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu katkılardan size göre insanlık için en önemli olanı seçiniz.\n\nSeçimim: ________\nSeçtiğim katkıyı yapan medeniyetin bölgesi: ________\nGerekçelerim (İKİ): ________", "Seçim herhangi biri olabilir (puan verilmez). Bölge doğru (4): yazı ve tekerlek (Sümerler), yazılı kanun (Babilliler; Hitit kanunları yazılırsa Anadolu da kabul) – Mezopotamya; antlaşma (Hititler) ve madenî para (Lidyalılar) – Anadolu. Bugünkü hayatla ilişkilendirilmiş iki gerekçe (5+5).", 14, "a")],
            "orta", "K4", f"gorseller/{T}_07.svg", "kart", "Katkıların önemi bugünkü hayatla ilişkilendirilerek değerlendirilir.", "", cizim=cz("kartlar", "Beş katkı", "kod (svg)")))

S.append(OQ("Bir öğrencinin yazdığı örnek aşağıda verilmiştir:\n\n\"Sümerler Mezopotamya'da yaşamıştır. Yazıyı bulmuşlardır. Bu sayede bilgiler kaydedilip sonraki kuşaklara aktarılmıştır.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de bir Anadolu medeniyeti seçerek aynı düzende ÜÇ cümle yazınız. Ardından seçtiğiniz medeniyetle Sümerler arasında bir benzerlik ve bir farklılık yazınız.", "Üç cümle: medeniyet ve bölgesi (2), katkısı (3), katkının sonucu (3). Benzerlik (3): seçilen medeniyete uygun olmalı; tarım, çok tanrılı inanç, ticaret, yazılı kanun (Hititler), çivi yazısı (Hititler; Lidyalılar ve Frigler alfabe kullanmıştır) vb. Farklılık (3): katkı türü, yapı malzemesi, bölge vb.", 14, "c")],
            "zor", "K18", None, "metin", "Medeniyetler katkıları üzerinden karşılaştırılır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
