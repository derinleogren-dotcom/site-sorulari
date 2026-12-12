from s5_3_3_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V11", isaret={0: "1", 1: "2"})
S.append(OQ("Haritada Mezopotamya ile Anadolu arasındaki eski bir ticaret yolu kesikli çizgiyle gösterilmiştir. Sağ alttaki kutuda bu yolda taşınan ve kullanılan bazı ögeler vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1 ve 2 numaralı yerlerin adlarını yazınız.", "1 Asur (Mezopotamya), 2 Kültepe ya da Kaniş (Kayseri). Her biri 2 puan.", 4, "b"),
             ("b", "Kutudaki iki ögenin bu ticaretle ilişkisini yazınız.", "Kil tablet: anlaşmalar ve mektuplar tabletlere yazılmıştır (2). Kumaş topları: Asurlu tüccarların Anadolu'ya getirdiği ürünlerdir (2).", 4, "a"),
             ("c", "Bu ticaretin Anadolu'ya en önemli kültürel etkisini yazınız.", "Yazının Anadolu'ya gelmesi; Anadolu'da tarih çağlarının başlaması. 4 puan.", 4, "b")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Ticaret, kültürlerin etkileşimini sağlar.", "", cizim=cz("harita", "Asur-Kültepe yolu (V11)")))

G[f"{T}_02"] = vv("V12", bant={0: "Van çevresi · Urartular"})
S.append(OQ("Görselde Urartuların Van çevresinde yaptığı yapılar canlandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki su kanalını işaretleyiniz. Suyun nereden nereye taşındığını yazınız.", "İşaretleme (1). Su dağdan (dağ yamacından, kaynaklardan) tarlalara taşınmaktadır (3).", 4, "a"),
             ("b", "Urartuların su kanalı yapmasının İKİ nedenini yazınız.", "Tarlaları sulamak; tarımı geliştirmek; şehirlere içme suyu götürmek; kurak dönemlerde su ihtiyacını karşılamak. Her neden 2 puan.", 4, "a"),
             ("c", "Bazı Urartu kanallarının bugün de kullanılması ortak miras açısından neyi gösterir?", "Geçmiş medeniyetlerin eserlerinin bugün de yarar sağladığını; Urartuların sağlam ve kalıcı yapılar yaptığını; bu mirasın korunması gerektiğini. 4 puan.", 4, "a")],
            "orta", "K15", f"gorseller/{T}_02.svg", "görsel", "Ortak miras ögeleri bugün de hayatımıza katkı sağlar.", "", cizim=cz("sahne", "Urartu kanalı (V12)")))

G[f"{T}_03"] = vv("V15", isaret=N4)
S.append(OQ("Görselde dört katkı numaralandırılmıştır: 1 kil tablet, 2 tekerlekli araba, 3 sikkeler, 4 kanun steli.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Aşağıdaki tabloyu her katkı için doldurunuz.\n\nNumara | Medeniyet | Bölge (Mezopotamya / Anadolu) | Bugünkü karşılığı", "1: Sümerler – Mezopotamya (Anadolu'da da kullanıldığını yazan da kabul) – yazı, kitap, defter. 2: Sümerler – Mezopotamya – araba, otomobil, taşıt. 3: Lidyalılar – Anadolu – madenî para. 4: Babilliler – Mezopotamya – yazılı kanunlar, anayasa. Her doğru hücre 1 puan (12 hücre).", 12, "a")],
            "orta", "K3", f"gorseller/{T}_03.svg", "görsel", "Katkılar, bugünkü karşılıklarıyla ilişkilendirilir.", "", cizim=cz("2×2", "Dört katkı (V15)")))

G[f"{T}_04"] = vv("V16", bant=V16K)
S.append(OQ("Görselde öğretmen müzedeki vitrinleri anlatmaktadır. Elif'in önünde kil tablet, Can'ın önünde sikke, Defne'nin önünde Babil'e ait kanun steli vardır. Öğrenciler şunları söylemiştir:\n\nElif: \"Kil tablet yalnızca Mezopotamya'da kullanılmıştır.\"\nCan: \"Sikke Anadolu'nun ortak mirasa katkısıdır.\"\nDefne: \"Bu stel Hititlerin kanunlarını gösterir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin söylediği doğrudur? Gerekçesiyle açıklayınız.", "Can (2). Madenî parayı ilk kullanan Lidyalılar Anadolu'da kurulmuştur (2).", 4, "a"),
             ("b", "Diğer iki öğrencinin söylediklerini doğru biçimde yeniden yazınız.", "Elif: Kil tablet Anadolu'da da kullanılmıştır; Kültepe'de Asurlu tüccarların, Hattuşa'da Hititlerin tabletleri bulunmuştur (4). Defne: Bu stel Babil Kralı Hammurabi'nin kanunlarını gösterir (4).", 8, "c")],
            "orta", "K13", f"gorseller/{T}_04.svg", "görsel", "Yorumlar bilgilerle sınanarak düzeltilir.", "", cizim=cz("sahne", "Müzede vitrinler (V16)")))

G[f"{T}_05"] = kartlar([("Mektup", "Babama: Bana gönderdiğin 20 top kumaş ve 5 ölçü kalay kervanla buraya ulaştı. Kumaşların karşılığında 10 ölçü gümüş aldım. Gümüşü bir sonraki kervanla sana göndereceğim.", {})], sutun=1, numara=False, baslik="Kültepe tabletlerindeki mektuplara benzer bir örnek")
S.append(OQ("Görselde Kültepe'de bulunan tabletlerdeki mektuplara benzer biçimde hazırlanmış bir örnek verilmiştir. Mektubu Anadolu'daki bir ticaret merkezinde yaşayan Asurlu bir tüccar, Asur şehrindeki babasına yazmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tüccarın Anadolu'ya getirdiği ürünleri yazınız.", "Kumaş ve kalay. Her biri 2 puan.", 4, "a"),
             ("b", "Tüccar kumaşların karşılığında ne almıştır?", "Gümüş (10 ölçü).", 2, "a"),
             ("c", "Bu tür mektupların tarihçiler için önemini İKİ yönden açıklayınız.", "Anadolu'nun en eski yazılı belgeleridir; Asur-Anadolu ticaretini, ürünleri ve fiyatları gösterir; günlük hayat ve aile ilişkileri hakkında bilgi verir; yazının Anadolu'ya gelişini gösterir. Her yön 3 puan.", 6, "b")],
            "orta", "K8", f"gorseller/{T}_05.svg", "belge", "Yazılı belgeler geçmişin en önemli kaynaklarındandır.", "", cizim=cz("belge", "Tüccar mektubu", "kod (svg)")))

S.append(OQ("Mezopotamya ve Anadolu medeniyetleri birbirleriyle etkileşim içinde olmuş, ortak mirasa katkılar yapmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "İki bölgedeki medeniyetlerin İKİ benzerliğini ve İKİ farklılığını yazınız. Tarım, zigurat, madenî para ve çivi yazısı dışındaki örnekleri kullanınız.", "Benzerlik örnekleri: çok tanrılı inanç, yazılı kanunlar, ticaret yapılması, şehirler ve krallıklar kurulması, tapınaklar yapılması. Farklılık örnekleri: Mezopotamya'da kerpiç, Anadolu'da taş yapılar; Anadolu'da aslanlı kapı ve kaleler; Babil'de ağır cezalar, Hititlerde tazminat; yazı Mezopotamya'da bulunmuş, Anadolu'ya sonradan gelmiştir; Mezopotamya ovalarda, Anadolu dağlık bölgelerde. Her doğru madde 3 puan.", 12, "b")],
            "orta", "K7", None, "metin", "Karşılaştırma benzerlik ve farklılıkları birlikte içerir.", ""))

G[f"{T}_07"] = tablo_svg(["Özellik", "Elif'in kararı"], [["Tarım yapılması", "Benzerlik"], ["Zigurat yapılması", "Benzerlik"], ["Madenî para kullanılması", "Farklılık"], ["Çivi yazısı kullanılması", "Farklılık"]], genis=[550, 450], ust="Mezopotamya ve Anadolu")
S.append(OQ("Tabloda Elif'in Mezopotamya ve Anadolu medeniyetleriyle ilgili bazı özellikleri benzerlik ve farklılık olarak sınıflandırması verilmiştir. Elif iki satırda hata yapmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyip doğru biçimde yazınız.", "Zigurat yapılması: Farklılık (4). Çivi yazısı kullanılması: Benzerlik (4).", 8, "c"),
             ("b", "Her düzeltmenizin gerekçesini yazınız.", "Zigurat yalnız Mezopotamya'da yapılmıştır (3). Çivi yazısı Mezopotamya'da bulunmuş, Anadolu'da da (Asurlu tüccarlar, Hititler) kullanılmıştır (3).", 6, "c")],
            "orta", "K1", f"gorseller/{T}_07.svg", "tablo", "Benzerlik iki tarafta da olan, farklılık yalnız bir tarafta olan özelliktir.", "", cizim=cz("tablo", "Hatalı sınıflandırma", "kod (svg)")))

S.append(OQ("Bir öğrencinin yazdığı örnek cümle aşağıda verilmiştir:\n\n\"Sümerler yazıyı bulmasaydı, bugün geçmişi öğrenmemiz çok zor olurdu.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de Mezopotamya ya da Anadolu medeniyetlerinin bir katkısını seçerek \"… olmasaydı, bugün …\" biçiminde bir cümle yazınız. Ardından bu cümlenizi İKİ cümleyle açıklayınız.", "Katkı ve medeniyet doğru eşleşmiş (4). Cümle anlamlı ve bugünkü hayatla ilişkili (4). İki açıklama cümlesi gerekçeli (3+3). Örnek: \"Lidyalılar parayı kullanmasaydı, bugün alışveriş çok zor olurdu.\"", 14, "a")],
            "orta", "K18", None, "metin", "Katkıların önemi bugünkü hayatla ilişkilendirilerek anlaşılır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
