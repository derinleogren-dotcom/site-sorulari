from s5_3_2_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V15", isaret=N4, bant=V15B)
S.append(OQ("Görselde ilk yerleşimlerde bulunan dört buluntu ve kalıntı numaralandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı buluntuları \"Ekonomik hayat (geçim ve üretim)\" ve \"Kültürel hayat (sanat ve inanç)\" başlıklı iki gruba ayırınız.", "Ekonomik hayat: 1, 2, 4 · Kültürel hayat: 3. Her doğru yerleştirme 2 puan. Dokuma parçasının (4) süsleme gerekçesiyle kültürel hayata konması da kabul edilir.", 8, "a"),
             ("b", "Hangi buluntu tarımın, hangisi hayvancılığın kanıtıdır?", "Tarım: 1 öğütme taşı (2). Hayvancılık: 2 ağıl (2).", 4, "a"),
             ("c", "3 numaradaki duvar resminin ne anlatıyor olabileceğine ilişkin bir yorum yazınız.", "Örnek: avcılığı, çevrelerindeki hayvanları, inançlarını ya da güçlü hayvanlara duydukları saygıyı anlatıyor olabilir. Görüş bildiren uygun her yorum 2 puan.", 2, "c")],
            "orta", "K3", f"gorseller/{T}_01.svg", "görsel", "Buluntular ekonomik ve kültürel hayata ışık tutar.", "", cizim=cz("2×2", "Dört buluntu (V15)")))

G[f"{T}_02"] = vv("V16")
S.append(OQ("Görselde ilk yerleşimlerde kullanılan kerpicin hazırlanış aşamaları verilmiştir. Kutuların altındaki alanlar boştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki dört aşamanın her birini boş alanlara yazınız.", "1. Toprak, su ve saman karıştırılır. 2. Çamur kalıba dökülür. 3. Kalıplar güneşte kurutulur. 4. Kerpiçlerle duvar örülür. Her doğru aşama 2 puan.", 8, "b"),
             ("b", "Çatalhöyük'te evlerin kerpiçten yapılmasının İKİ nedenini yazınız.", "Toprak, su ve saman kolay bulunur; yapımı kolay ve ucuzdur; ateş ya da maden gerektirmez; yazın serin, kışın sıcak tutar. Her neden 3 puan.", 6, "b")],
            "kolay", "K7", f"gorseller/{T}_02.svg", "şema", "Yapı malzemeleri çevrenin olanaklarına göre seçilir.", "", cizim=cz("akış", "Kerpiç yapımı (V16)")))

G[f"{T}_03"] = vv("V17", isaret=N3, bant={0: "Obsidyenin taşındığı yollar"})
S.append(OQ("Haritada Anadolu'da obsidyenin taşındığı yollar oklarla gösterilmiştir. 1 numara Kapadokya'daki obsidyen yataklarını, 2 numara Çatalhöyük'ü, 3 numara güneydeki yerleşimlere uzanan yolu göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Obsidyen yatakları (1), Çatalhöyük'ün (2) hangi yönündedir? 3 numaralı ok hangi yöne uzanmaktadır?", "1, Çatalhöyük'ün doğusunda ya da kuzeydoğusundadır (3). 3 numaralı ok güneye ya da güneydoğuya uzanır (3).", 6, "b"),
             ("b", "Okların yönü bize ne anlatmaktadır?", "Obsidyenin kaynağından (1) farklı yerleşimlere taşındığını, değiş tokuş yapıldığını gösterir.", 4, "a"),
             ("c", "Obsidyeni alan topluluklar karşılığında neler vermiş olabilir? İKİ örnek yazınız.", "Buğday, tahıl, çömlek, deri, dokuma, süs eşyası, hayvan. Her örnek 2 puan.", 4, "c")],
            "orta", "K5", f"gorseller/{T}_03.svg", "harita", "Değiş tokuş, yerleşimler arası ilişkiyi gösterir.", "", cizim=cz("harita", "Obsidyen yolları (V17)")))

G[f"{T}_04"] = vv("V18", bant=V18K)
S.append(OQ("Görselde Defne ve Emre, Çatalhöyük maketlerini sınıfta tanıtmaktadır. İkisi farklı yorumlar yapmıştır:\n\nDefne: \"Çatalhöyük'te insanlar arasında büyük farklar yoktu.\"\nEmre: \"Çatalhöyük'ü güçlü bir kral yönetiyordu.\"\n\nÖğretmenleri şu bilgiyi vermiştir: \"Çatalhöyük'te evlerin büyüklükleri ve eşyaları birbirine benzer. Saray ya da diğerlerinden çok büyük bir yapı bulunmamıştır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Öğretmenin verdiği bilgi hangi öğrencinin yorumunu destekler? Gerekçesiyle açıklayınız.", "Defne'nin (3). Evlerin ve eşyaların benzer olması, büyük zenginlik farkı olmadığını; saray bulunmaması kral yönetimine dair kanıt olmadığını gösterir (5).", 8, "c"),
             ("b", "Öğretmenin bilgisiyle desteklenen yorum kesin bir bilgi midir? Nedenini açıklayınız.", "Kesin bilgi değildir, bir yorumdur (2). Yazılı kaynak yoktur; yorum buluntulara dayanır ve yeni buluntularla değişebilir (4).", 6, "c")],
            "zor", "K13", f"gorseller/{T}_04.svg", "görsel", "Yorumlar kanıta dayanır ama yeni kanıtlarla değişebilir.", "", cizim=cz("sahne", "Maket sunumu (V18)")))

G[f"{T}_05"] = vv("V19", isaret=N3, bant={0: "10 metre"})
S.append(OQ("Görselde Göbeklitepe'deki üç yapının yukarıdan görünüşü (plan) verilmiştir. Planın sol altındaki çizgi 10 metreyi göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Üç yapının İKİ ortak özelliğini yazınız.", "Dairesel planlıdır; çevrelerinde dikilitaşlar sıralanmıştır; ortalarında iki büyük dikilitaş vardır; taş duvarla çevrilidir. Her özellik 3 puan.", 6, "a"),
             ("b", "Ölçek çizgisini kullanarak 1 numaralı yapının çapını yaklaşık olarak hesaplayınız.", "Yaklaşık 15 metre (13–17 metre arası tam puan; 12–18 metre arası işlem gösterilmişse kısmi puan) (4).", 4, "a"),
             ("c", "Plandaki hangi özellik, bu yapıların insanların toplandığı yerler olabileceğini düşündürür?", "Ortada geniş, dairesel ve ortak bir alanın bulunması; ortadaki büyük dikilitaşların çevresinde birçok kişinin durabilmesi. (a)'da yazılan bir özellik burada gerekçelendirilerek yeniden kullanılabilir.", 4, "c")],
            "orta", "K15", f"gorseller/{T}_05.svg", "şema", "Plan ve ölçek, yapıların işlevine ilişkin ipucu verir.", "", cizim=cz("plan", "Göbeklitepe yukarıdan (V19)")))

G[f"{T}_06"] = vv("V20", bant={0: "Arkeolog", 1: "Can", 2: "Elif", 3: ["1. gün: Ocak çevresinde yanmış", "buğday taneleri bulundu."], 4: ["2. gün: Bir evin duvarında", "boğa resmi ortaya çıktı."], 5: ["3. gün: Kemik iğneler ve", "dokuma izleri bulundu."]}, zemin={3, 4, 5})
S.append(OQ("Görselde bir arkeolog, kazı günlüğündeki notları Can ile Elif'e anlatmaktadır. Notları dinleyen Can şöyle demiştir:\n\n\"Duvarda boğa resmi olduğuna göre bu insanlar yalnızca avlanarak yaşıyordu.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can'ın yorumu doğru mudur? Kazı günlüğündeki notlardan yararlanarak gerekçesiyle açıklayınız.", "Doğru değildir (2). 1. günün notundaki yanmış buğday taneleri tarım yapıldığını (3), 3. günün notundaki kemik iğne ve dokuma izleri üretim yapıldığını gösterir (3). Avlanmış olabilirler ama yalnızca avcılıkla yaşamadıkları anlaşılır.", 8, "c"),
             ("b", "Üç notun hepsini kullanarak bu yerleşimde yaşayanların hayatıyla ilgili doğru bir yorum yazınız.", "Örnek: \"Bu insanlar buğday yetiştirip pişirmiş, kemik iğnelerle giysi dikmiş ve evlerinin duvarlarına resim yapmıştır.\" Üç nota da dayanan yorum 7, iki nota dayanan 4, bir nota dayanan 2 puan.", 7, "c")],
            "zor", "K2", f"gorseller/{T}_06.svg", "görsel", "Yorum, tüm kanıtlar birlikte değerlendirilerek yapılır.", "", cizim=cz("sahne", "Kazı günlüğü (V20)")))

S.append(OQ("Anadolu'daki ilk yerleşimler, insanlığın ortak mirasının önemli bir parçasıdır. Göbeklitepe ve Çatalhöyük bugün UNESCO Dünya Mirası Listesi'ndedir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Anadolu'daki ilk yerleşimlerden bugünkü hayatımıza kalan izleri anlatan DÖRT cümlelik bir paragraf yazınız. Paragrafınızda en az iki yerleşim adı ve bugün de sürdürdüğümüz en az iki uğraş ya da alışkanlık bulunsun.", "Dört cümle (3). En az iki doğru yerleşim adı (4). Bugün sürdürülen en az iki uğraş ya da alışkanlık; tarım, hayvancılık, ekmek yapımı, çömlekçilik, dokumacılık, bir arada yaşama, ev yapımı (6). Ortak mirası koruma bilinci içeren bir ifade (2).", 15, "b")],
            "orta", "K7", None, "metin", "İlk yerleşimlerin mirası bugünkü yaşayışımızda sürmektedir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
