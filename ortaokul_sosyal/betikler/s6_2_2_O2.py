from s6_2_2_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V03", isaret={0: "1", 1: "2", 2: "3", 3: "4"}, bant={0: "Yoğun", 1: "Orta", 2: "Seyrek"})
S.append(OQ("Haritada Türkiye'de nüfusun dağılışı renklerle gösterilmiştir. 1 numara İstanbul'u, 2 numara Tunceli'yi, 3 numara Konya'yı, 4 numara Gaziantep'i göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Lejanta göre 1, 2 ve 4 numaralı yerlerin nüfus yoğunluğunu yazınız.", "1 yoğun, 2 seyrek, 4 yoğun. Her doğru cevap 2 puan.", 6, "a"),
             ("b", "1 ve 2 numaralı yerler arasındaki nüfus yoğunluğu farkını bir doğal, bir beşerî nedenle açıklayınız.", "Doğal: Tunceli'de yükselti fazla, arazi engebeli, kışlar sert; İstanbul kıyıda ve iklimi ılımandır; illerden birinin doğal özelliğini doğru açıklamak yeterli (4). Beşerî: İstanbul'da sanayi, ticaret, ulaşım ve iş olanakları gelişmiştir (4).", 8, "b")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Nüfus dağılışında doğal ve beşerî etkenler birlikte rol oynar.", "", cizim=cz("harita", "Nüfus dağılışı (V03)")))

G[f"{T}_02"] = vv("V05", isaret={0: "1", 1: "2", 2: "3", 3: "K", 4: "L", 5: "M"}, bant={0: "", 1: "", 2: ""})
S.append(OQ("Görselde üç geleneksel konut türü (1, 2, 3) ve haritada bazı yerler (K, L, M) gösterilmiştir. Aşağıda bu konutlarla ilgili bilgi verilmiştir:\n\n\"Doğu Karadeniz'de ormanlar geniş yer kaplar. İç Anadolu ile Doğu Anadolu arasındaki yerlerde ağaç azdır ama taş boldur. Trakya'da ve bazı eski şehirlerde hem taş hem ağaç bulunur; buralarda alt katı taş, üst katları ahşap olan evler yapılmıştır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseli ve metni kullanarak her konut için \"Konut numarası – Yaygın olduğu yer (haritadaki harf) – Malzemeyi belirleyen doğal koşul\" sütunlarından oluşan bir tablo hazırlayınız.", "1 – K – ormanların geniş olması (ağacın bol olması). 2 – L – ağacın az, taşın bol olması. 3 – M – taş ve ağacın birlikte kullanılabilmesi. Her satırda harf 1, doğal koşul 2 puan.", 9, "a"),
             ("b", "Metinden yararlanarak konut yapımında malzemenin nasıl seçildiğini bir cümleyle genelleyiniz.", "Konut yapımında çevrede kolay ve bol bulunan doğal malzeme kullanılır (3).", 3, "b")],
            "orta", "K3", f"gorseller/{T}_02.svg", "resim", "Konut malzemesi çevrede bulunan doğal kaynaklara göre seçilir.", "", cizim=cz("kartlar + harita", "Konut türleri (V05)")))

G[f"{T}_03"] = vv("V06", bant={**V06B, 9: "", 10: ""}, kutu=[(990, 66, 160, 44, "2300 mm", True, 32), (1170, 373, 160, 44, "1100 mm", True, 32), (1350, 573, 160, 44, "320 mm", True, 32)])
S.append(OQ("Görselde Rize (yeşil), Antalya (turuncu) ve Konya (sarı) illerinin yaklaşık yıllık yağış miktarları verilmiştir. Bir tarım uzmanı şu önerilerde bulunmuştur:\n\n\"Yıllık yağışı 1000 mm'den fazla olan ve yağışı her mevsime dağılmış illerde çay tarımı yapılabilir. (Rize'de yağış her mevsime dağılmıştır; Antalya'da yağışın çoğu kışın düşer.) Yıllık yağışı 500 mm'den az olan illerde ise az su isteyen buğday ve arpa yetiştirilmelidir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Uzmanın önerilerine göre hangi ilde çay, hangi ilde buğday ve arpa yetiştirilmesi uygundur? Grafikteki değerleri kullanarak açıklayınız.", "Çay: Rize; 2300 mm, 1000'den fazla (3). Buğday ve arpa: Konya; 320 mm, 500'den az (3).", 6, "b"),
             ("b", "Antalya'nın yıllık yağışı 1000 mm'den fazla olduğu hâlde orada çay tarımının yaygın olmamasının nedenini açıklayınız.", "Antalya'da yağış her mevsime dağılmamıştır; yağışın çoğu kışın düşer, yazlar sıcak ve kurak geçer (4). Çay yaz kuraklığına dayanamaz (2). Yaz sıcaklığı ve kuraklığını öne çıkaran eşdeğer açıklamalar da kabul.", 6, "b")],
            "orta", "K10", f"gorseller/{T}_03.svg", "grafik", "Tarımda yalnızca yağış miktarı değil, yağışın mevsimlere dağılışı da önemlidir.", "", cizim=cz("harita + sütun", "Yağış ve tarım (V06)")))

G[f"{T}_04"] = vv("V10", isaret={0: "1", 1: "2"}, bant={0: "Önce", 1: "Sonra"})
S.append(OQ("Görselde bir vadinin baraj yapılmadan önceki (1) ve sonraki (2) hâli gösterilmiştir. Kaan bu görsel için şöyle demiştir:\n\n\"Baraj yapılması yalnızca olumlu sonuçlar doğurur; doğal çevreye hiçbir zararı yoktur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kaan'ın görüşü doğru mudur? Görseldeki değişiklikleri kullanarak gerekçesiyle açıklayınız.", "Doğru değildir (2). Vadinin bir bölümü baraj gölünün altında kalmış, akarsuyun doğal akışı değişmiştir; bu durum toprakları, bitkileri ve canlıların yaşam alanlarını etkiler (4).", 6, "b"),
             ("b", "Barajın insanlar için İKİ olumlu sonucunu yazınız.", "Örnek: elektrik üretimi, tarlaların sulanması, içme suyu sağlanması, taşkınların önlenmesi. Her sonuç 3 puan.", 6, "b")],
            "orta", "K2", f"gorseller/{T}_04.svg", "resim", "İnsanların doğal çevreyi değiştirmesinin olumlu ve olumsuz sonuçları vardır.", "", cizim=cz("önce-sonra", "Baraj (V10)")))

G[f"{T}_05"] = vv("V12")
S.append(OQ("Görselde yaz aylarında dağlık bir yerdeki otlakta kurulan çadır, çoban ve hayvanlar gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde doğal çevre ögelerinden İKİSİNİ, beşerî çevre ögelerinden BİRİNİ daire içine alınız ve adlarını yazınız.", "Doğal: dağlar, otlak, akarsu, ağaçlar (2 + 2). Beşerî: çadır ya da toprak yol (2).", 6, "a"),
             ("b", "Bu etkinliğin yaz aylarında yapılmasını hangi doğal koşulların sağladığını İKİ örnekle açıklayınız.", "Örnek: yazın yüksek yerlerde havanın serin olması; kar eridikten sonra otlakların gürleşmesi; suyun bol olması. Her örnek 3 puan.", 6, "b")],
            "orta", "K15", f"gorseller/{T}_05.svg", "resim", "Yaylacılık yaz mevsiminin doğal koşullarına bağlıdır.", "", cizim=cz("sahne", "Yayla (V12)")))

S.append(OQ("Türkiye'de deprem, sel ve heyelan gibi doğal afetler yaşanmaktadır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Deprem, sel ve heyelan için yerleşme yeri seçerken ya da ev yaparken alınabilecek BİRER önlem yazınız. Her önlemin neden işe yaradığını da kısaca belirtiniz.", "Deprem: binaları sağlam zemine, depreme dayanıklı yapmak (önlem 2, neden 2). Sel: evleri dere yataklarından uzağa kurmak (2 + 2). Heyelan: eğimli yamaçlara ev yapmamak ya da yamaçlara ağaç dikmek (2 + 2). Bunlar örnektir; eşdeğer doğru önlemler (ağaçlandırma, istinat duvarı vb.) kabul.", 12, "b")],
            "orta", "K7", None, "metin", "Doğal afet riski yerleşme yeri seçimini etkiler.", ""))

G[f"{T}_07"] = karsilastir(("Doğal çevre", ["Göller", "Dağlar", "Tüneller", "Ormanlar"]), ("Beşerî çevre", ["Köprüler", "Akarsular", "Limanlar", "Okullar"]))
S.append(OQ("Bir öğrenci çevre ögelerini doğal ve beşerî olarak iki sütuna ayırmıştır. Öğretmeni İKİ ögenin yanlış sütunda olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Yanlış sütunda olan iki ögeyi belirleyiniz ve nedenini açıklayınız.", "Tüneller beşerîdir; insanlar tarafından açılır (3). Akarsular doğaldır; kendiliğinden oluşur (3).", 6, "a"),
             ("b", "Her sütuna öğrencinin yazmadığı doğru birer öge ekleyiniz ve bu iki ögenin birbirini nasıl etkilediğini bir cümleyle yazınız.", "Örnek: doğal – ova; beşerî – fabrika / tarla (2 + 2). İlişki: düz ovalarda tarım ve fabrikalar kurulur (2).", 6, "b")],
            "kolay", "K1", f"gorseller/{T}_07.svg", "tablo", "Doğal ve beşerî çevre ögeleri ayırt edilir ve ilişkilendirilir.", "", cizim=cz("iki sütun", "Hatalı sınıflama", "kod (svg)")))

S.append(OQ("Arda yaşadığı yer için bir \"çevre kartı\" hazırlamıştır:\n\n\"Yaşadığım yer: Rize. Doğal özellikler: Her mevsim yağışlı, dağlık ve ormanlık. Beşerî özellikler: Çay bahçeleri ve çay fabrikaları, yamaçlara dağınık kurulmuş evler. İlişki: Bol yağış sayesinde çay yetiştiği için çay fabrikaları kurulmuştur.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de yaşadığınız yer için aynı düzende bir çevre kartı yazınız. Kartınızda en az İKİ doğal, en az İKİ beşerî özellik ve bunlar arasındaki en az BİR ilişki bulunmalıdır.", "Doğru doğal özellikler (2 + 2). Doğru beşerî özellikler (2 + 2). Doğal ve beşerî özellik arasında neden-sonuç kuran ilişki cümlesi (6). Arda'nın cümlelerini kelimesi kelimesine kopyalayan puan almaz; Rize'de yaşayıp kendi ifadeleriyle yazan öğrenci puan alır.", 14, "b")],
            "zor", "K18", None, "metin", "Bir yerin doğal ve beşerî özellikleri arasındaki ilişki örneklerle açıklanır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
