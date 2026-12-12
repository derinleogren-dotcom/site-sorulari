from s6_2_1_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V04", isaret={i: str(i + 1) for i in range(6)})
S.append(OQ("Görseldeki haritada bazı kıtalar ve denizler numaralarla gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1–6 numaralarla gösterilen kıta ve denizlerin adlarını yazınız.", "1 Avrupa, 2 Asya, 3 Afrika, 4 Akdeniz, 5 Karadeniz, 6 Hazar Denizi. Her doğru ad 1 puan.", 6, "a"),
             ("b", "Haritadaki denizlerden yalnızca Türkiye'nin kıyısı olanları numarasıyla birlikte yazınız.", "4 Akdeniz ve 5 Karadeniz (2 + 2). Hazar Denizi'nin Türkiye'ye kıyısı yoktur; 6'yı da yazan öğrenciden 1 puan kırılır.", 4, "a"),
             ("c", "Haritaya bakarak Afrika kıtasının ve Hazar Denizi'nin Türkiye'nin hangi yönünde olduğunu yazınız.", "Afrika: güneyde / güneybatıda (2). Hazar Denizi: doğuda / kuzeydoğuda (2).", 4, "b")],
            "kolay", "K5", f"gorseller/{T}_01.svg", "harita", "Bir yerin göreceli konumu çevresindeki kıta ve denizlere göre belirlenir.", "", cizim=cz("harita", "Kıtalar ve denizler (V04)")))

G[f"{T}_02"] = vv("V08", bant={0: "0", 1: "30", 2: "60", 3: "90", 4: "120", 5: "150", 6: "180", 7: "Pasifik", 8: "Atlas", 9: "Hint", 10: "Güney", 11: "Arktik"})
S.append(OQ("Grafikte okyanusların yaklaşık alanları milyon km² olarak verilmiştir. Bir öğrenci poster hazırlayacaktır. Postere yalnızca alanı 50 milyon km²'den büyük, 150 milyon km²'den küçük olan okyanusları koyacak ve her birinin göreceli konumunu yazacaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu koşula uyan okyanusları alanlarıyla birlikte yazınız.", "Atlas (yaklaşık 106; 100–110 arası kabul) ve Hint (yaklaşık 70; 65–75 arası kabul) (2 + 2). Pasifik 150'den büyük, Güney ve Arktik 50'den küçüktür.", 4, "a"),
             ("b", "Seçtiğiniz okyanusların her birinin göreceli konumunu yazınız.", "Atlas: Amerika kıtaları ile Avrupa ve Afrika arasındadır (4). Hint: Afrika ile Okyanusya arasında, Asya'nın güneyindedir (4).", 8, "c")],
            "orta", "K10", f"gorseller/{T}_02.svg", "grafik", "Okyanuslar alanlarına ve çevrelerindeki kıtalara göre tanıtılabilir.", "", cizim=cz("sütun grafiği", "Okyanus alanları (V08)")))

G[f"{T}_03"] = vv("V11", isaret={7: "1", 8: "2", 1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6"}, bant={0: "", 1: ""}, kutu=[(560, 222, 130, 46, "39° K", True, 34), (410, 440, 130, 46, "35° D", True, 34)])
S.append(OQ("Görselde Türkiye iki haritada gösterilmiştir. 1. haritada bir nokta işaretlenmiştir. 2. haritada Türkiye'nin çevresindeki denizler 1, 2 ve 3; komşu ülkeler 4, 5 ve 6 ile numaralandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1. haritada işaretli noktanın mutlak konumunu yazınız.", "39° kuzey paraleli ile 35° doğu meridyeninin kesiştiği yerdedir (4). Yön (kuzey/doğu) yazılmazsa 2.", 4, "a"),
             ("b", "2. haritada Türkiye'nin kuzeyindeki, batısındaki ve güneyindeki denizlerin numaralarını daire içine alınız ve adlarını yazınız.", "1 Karadeniz (kuzey), 3 Ege Denizi (batı), 2 Akdeniz (güney). Her deniz 2 puan.", 6, "b"),
             ("c", "Hangi haritanın göreceli konumu gösterdiğini, nedenini de belirterek yazınız.", "2. harita; Türkiye'yi çevresindeki denizlere ve ülkelere göre gösterir (2).", 2, "c")],
            "orta", "K15", f"gorseller/{T}_03.svg", "harita", "Mutlak konum koordinatlarla, göreceli konum çevredeki yerlerle gösterilir.", "", cizim=cz("2 panel", "Mutlak ve göreceli konum (V11)")))

G[f"{T}_04"] = karsilastir(("Mutlak konum", ["Asya ile Avrupa arasındadır.", "Kuzey yarım kürededir.", "Üç tarafı denizlerle çevrilidir."]), ("Göreceli konum", ["36°–42° kuzey paralelleri arasındadır.", "Doğusunda İran vardır.", "26°–45° doğu meridyenleri arasındadır."]))
S.append(OQ("Ege, Türkiye'nin konumuyla ilgili bilgileri iki sütuna ayırmıştır. Görselde Ege'nin hazırladığı tablo verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ege'nin sütunlara yerleştirdiği bilgilerden hangilerinin yanlış sütunda olduğunu yazınız ve neden yanlış olduklarını açıklayınız.", "Mutlak sütunundaki \"Asya ile Avrupa arasındadır\" ve \"Üç tarafı denizlerle çevrilidir\" göreceli konumdur; göreceli sütunundaki paralel ve meridyen bilgileri mutlak konumdur. Yanlış yerleştirilen her bilgi için belirleme 1, neden (mutlak konum paralel-meridyenle, göreceli konum çevredeki yerlerle anlatılır) 1 puan; toplam 8.", 8, "b"),
             ("b", "Her sütuna Ege'nin tablosunda olmayan doğru birer bilgi daha yazınız.", "Mutlak örnek: doğu yarım kürededir / Ankara 40° kuzey paraleline yakındır. Göreceli örnek: güneyinde Akdeniz vardır / batısında Yunanistan vardır. Her doğru bilgi 2 puan.", 4, "c")],
            "orta", "K2", f"gorseller/{T}_04.svg", "tablo", "Mutlak ve göreceli konum bilgileri ayırt edilerek sınıflandırılır.", "", cizim=cz("iki sütun", "Ege'nin sınıflandırması", "kod (svg)")))

G[f"{T}_05"] = vv("V03", bant={0: "1", 1: "2", 2: ""})
S.append(OQ("Görseldeki kürede Türkiye turuncu renkle gösterilmiştir. 1 numaralı ok kürenin ortasından geçen kırmızı çizgiyi, 2 numaralı ok kutuplardan geçen mavi çizgiyi göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1 ve 2 numaralı oklarla gösterilen çizgilerin adlarını yazınız.", "1 Ekvator, 2 Başlangıç meridyeni. Her biri 2 puan.", 4, "a"),
             ("b", "Aşağıdaki boşluğa bir daire çiziniz. Dairenin üzerine Ekvator'u ve Başlangıç meridyenini çiziniz. Türkiye'nin bulunduğu kuzey-güney ve doğu-batı yarım kürelerinin ortak bölümünü tarayınız ve Türkiye'yi bir noktayla gösteriniz.", "Yatay çizgi Ekvator, dikey çizgi Başlangıç meridyeni (2 + 2). Taranan bölüm kuzeydoğu çeyrektir, yani Ekvator'un üstü ve Başlangıç meridyeninin sağı (2). Nokta taralı bölümdedir (2).", 8, "b")],
            "orta", "K14", f"gorseller/{T}_05.svg", "küre", "Ekvator ve Başlangıç meridyeni Dünya'yı yarım kürelere ayırır.", "", cizim=cz("küre", "Ekvator ve Başlangıç meridyeni (V03)")))

S.append(OQ("Okyanusya kıtası Avustralya ve çevresindeki adalardan oluşur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Okyanusya kıtasının göreceli konumunu anlatan ÜÇ cümle yazınız. Her cümlede farklı bir okyanus ya da kıta adı geçmelidir.", "Örnek: Hint Okyanusu'nun doğusundadır. Hint ve Pasifik okyanusları arasındadır / Pasifik Okyanusu'nun güneybatısındadır. Asya'nın güneydoğusundadır. Antarktika'nın kuzeyindedir. Her doğru cümle 3 puan.", 9, "c"),
             ("b", "Okyanusya'nın büyük bölümünün bulunduğu yarım küreleri yazınız.", "Güney ve doğu yarım küreler (3).", 3, "a")],
            "orta", "K7", None, "metin", "Kıtaların göreceli konumu çevresindeki okyanus ve kıtalarla anlatılır.", ""))

G[f"{T}_07"] = yatay_grafik("Kıtaların yaklaşık yüzölçümü", ["Asya", "Afrika", "Kuzey Amerika", "Güney Amerika", "Antarktika", "Avrupa", "Okyanusya"], [45, 30, 25, 18, 14, 10, 9], eksen="Milyon km²", xmax=50, adim=10)
S.append(OQ("Grafikte kıtaların yaklaşık yüzölçümleri verilmiştir.\n\nAda: \"Asya, Afrika ve Kuzey Amerika'nın toplam yüzölçümü, diğer dört kıtanın toplamından büyüktür.\"\nCan: \"Avrupa ile Okyanusya'nın toplam yüzölçümü Güney Amerika'dan küçüktür.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Grafik hangi öğrencinin yorumunu destekler? Hesaplarınızı göstererek açıklayınız.", "Ada'nın yorumunu destekler (2). 45 + 30 + 25 = 100; 18 + 14 + 10 + 9 = 51; 100 > 51 (3). Can'ın yorumu yanlıştır: 10 + 9 = 19 > 18 (3).", 8, "b"),
             ("b", "Türkiye topraklarının bulunduğu iki kıtanın yaklaşık toplam yüzölçümünü yazınız.", "Asya 45 + Avrupa 10 = 55 milyon km² (kıtaları doğru seçme 2, toplam 2).", 4, "a")],
            "orta", "K13", f"gorseller/{T}_07.svg", "grafik", "Grafik verileri bir yorumu desteklemek ya da çürütmek için kullanılır.", "", cizim=cz("çubuk grafik", "Kıta yüzölçümleri", "kod (svg)")))

S.append(OQ("Arda yaşadığı şehir için bir konum kartı hazırlamıştır:\n\n\"Ben Trabzon'da yaşıyorum. Şehrim Karadeniz kıyısındadır. Türkiye'nin kuzeydoğusunda yer alır ve Gürcistan'a yakındır. Trabzon yaklaşık 41° kuzey paraleli ile 40° doğu meridyeni yakınındadır.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de yaşadığınız il için aynı düzende bir konum kartı yazınız. Kartınızda en az İKİ göreceli konum bilgisi ve en az BİR mutlak konum bilgisi (yaklaşık paralel-meridyen değeri ya da bulunduğu yarım küreler) bulunmalıdır. Hangi cümlenin hangi konum türüne ait olduğunu cümlenin sonuna (G) ya da (M) yazarak belirtiniz.", "Her doğru göreceli konum bilgisi 3 puan, en çok 6. Doğru mutlak konum bilgisi (yaklaşık paralel/meridyen ya da yarım küre) 4. Cümlelerin G/M olarak doğru işaretlenmesi 4.", 14, "c")],
            "zor", "K18", None, "metin", "Bir yerin konumu hem mutlak hem göreceli bilgilerle özetlenir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
