from s5_2_1_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vk("V04")
S.append(OQ("Haritada Ankara'dan bazı illere uzanan ulaşım yolları şematik olarak gösterilmiştir. Yolların ulaştığı iller İstanbul, İzmir, Samsun, Sivas, Adana ve Konya'dır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Yolların ulaştığı illerden denize kıyısı olan dört ili yazınız.", "İstanbul, İzmir, Samsun, Adana. Her doğru il 1 puan.", 4, "a"),
             ("b", "Ankara'nın denize kıyısı yoktur. Haritaya bakarak Ankara'nın ulaşım bakımından önemli bir il olmasını göreceli konumuyla açıklayınız.", "Ankara ülkenin ortasında yer alır; dört bir yana giden yollar burada kesişir; bu yüzden pek çok ile ve kıyıya kolayca ulaşılır. Konum ile ulaşım ilişkisini kuran açıklama tam puan.", 6, "c"),
             ("c", "Ankara'dan kuzeye, Karadeniz kıyısına uzanan yol hangi ile ulaşır?", "Samsun.", 2, "a")],
            "orta", "K13 + K10", f"gorseller/{T}_01.svg", "harita", "Ülkenin ortasında, yolların kesiştiği yerde bulunmak bir ilin göreceli konumunu önemli kılar.", "", cizim=cz("harita", "Ankara merkezli yollar (V04)")))

G[f"{T}_02"] = vg("SB.5.2.1_V13", bant={0: "Öğretmen", 1: "Ali", 2: "Defne", 3: "Emre"})
S.append(OQ("Görselde, öğretmenin duvardaki Türkiye haritasında turuncu renkle bir il gösterdiği an verilmiştir. Öğretmen, öğrencilerden bu ilin adını söylemeden göreceli konumunu ipuçlarıyla anlatmalarını istemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritaya göre turuncu ilin denize kıyısı var mıdır? İl ülkenin hangi kesimindedir?", "Denize kıyısı yoktur (2 puan). Ülkenin orta kesimindedir (2 puan).", 4, "a"),
             ("b", "Arkadaşlarınızın bu ili bulabilmesi için göreceli konumla ilgili ÜÇ ipucu yazınız.", "Örnek: Denize kıyım yok. Ülkenin ortasındayım. Güneyimde Akdeniz kıyısındaki iller var. Komşu sayım çok fazla. Konum bilgisi içeren her doğru ipucu 2 puan.", 6, "c"),
             ("c", "Turuncu ilin adını tahmin ediniz.", "Konya.", 2, "a")],
            "orta", "K7 + K15", f"gorseller/{T}_02.svg", "resim", "Bir ilin göreceli konumu ipuçlarıyla anlatılabilir ve harita üzerinde bulunabilir.", "", cizim=cz("sınıf sahnesi", "Haritada Konya (V13)")))

G[f"{T}_03"] = vg("SB.5.2.1_V14", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Görseldeki numaralı haritaların her birinde Konya turuncu renkle, başka bir il ise sarı renkle gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi haritalarda sarı il Konya'nın komşusudur? Numaralarını yazınız.", "1 ve 3. Her doğru numara 2 puan.", 4, "a"),
             ("b", "Seçiminizi gerekçelendiriniz.", "Bu haritalarda sarı il ile Konya'nın ortak sınırı vardır; diğerlerinde aralarında başka iller bulunur.", 3, "a"),
             ("c", "2 numaralı haritadaki sarı il Konya'nın hangi yönündedir?", "Doğusunda / güneydoğusunda (ikisi de kabul edilir).", 3, "a")],
            "orta", "K4", f"gorseller/{T}_03.svg", "harita", "İki ilin komşu olması için ortak sınırlarının bulunması gerekir.", "", cizim=cz("4 harita", "Konya ve dört il (V14)")))

G[f"{T}_04"] = vk("V31", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Haritada Erzurum turuncu renkle gösterilmiş, dört il numaralandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı illerin Erzurum'a göre yönlerini yazınız.\n\n1: ______  2: ______  3: ______  4: ______", "1: batı (kuzeybatı da kabul edilir) · 2: güneybatı · 3: kuzeybatı · 4: güneydoğu. Her doğru yön 2 puan.", 8, "a"),
             ("b", "Numaralı illerden Erzurum'a en uzak olanı yazınız. Haritada bunu nasıl anladığınızı açıklayınız.", "1 numaralı il. Haritada Erzurum'dan en uzakta, ülkenin öbür ucunda yer almaktadır. Numara 2, açıklama 2 puan.", 4, "a")],
            "orta", "K10", f"gorseller/{T}_04.svg", "harita", "Yön ve uzaklık bilgisi, illerin birbirine göre konumunu anlatır.", "", cizim=cz("harita", "Erzurum ve 4 işaret (V31)")))

G[f"{T}_05"] = tablo_svg(["İl", "Kıyısındaki deniz", "Batısındaki komşu", "Doğusundaki komşu"], [["Antalya", "", "", ""], ["Samsun", "", "", ""], ["Erzurum", "", "", ""]],
                         genis=[190, 270, 270, 270], ust="Üç ilin göreceli konumu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\nAntalya, Akdeniz kıyısındadır. Batısında Muğla, doğusunda Mersin bulunur. Samsun'un kuzeyinde Karadeniz vardır; batısında Sinop, doğusunda Ordu yer alır. Erzurum'un ise denize kıyısı yoktur. Batısında Erzincan, doğusunda Ağrı bulunur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Metindeki bilgileri görseldeki tabloya yazınız.", "Antalya: Akdeniz · Muğla · Mersin. Samsun: Karadeniz · Sinop · Ordu. Erzurum: Yok · Erzincan · Ağrı. Her doğru hücre 1 puan.", 9, "b"),
             ("b", "Tabloya göre denize kıyısı olmayan il hangisidir?", "Erzurum.", 2, "a"),
             ("c", "Tablodaki bilgileri kullanarak Samsun'un göreceli konumunu bir cümleyle özetleyiniz.", "Samsun, Karadeniz kıyısındadır; batısında Sinop, doğusunda Ordu bulunur.", 3, "c")],
            "orta", "K3", f"gorseller/{T}_05.svg", "tablo", "Göreceli konum bilgileri tabloya aktarılarak karşılaştırılabilir.", "", cizim=cz("boş tablo", "3 il × 3 sütun", "kod (svg)")))

G[f"{T}_06"] = vk("V23")
S.append(OQ("Haritada turuncu renkle Bursa, sarı renkle Bursa'nın komşu illeri gösterilmiştir.\n\nHaritayı kullanarak aşağıdaki işlemleri yapınız.",
            [("a", "Bursa'nın kuzeyindeki denizi haritada M harfiyle işaretleyiniz ve adını yazınız.", "Bursa'nın hemen kuzeyindeki iç deniz işaretlenmiştir (1 puan). Adı: Marmara Denizi (2 puan).", 3, "b"),
             ("b", "Bursa'nın batısındaki sarı ili haritada B harfiyle işaretleyiniz.", "Bursa'nın solundaki (batısındaki) sarı il işaretlenmiştir (Balıkesir).", 3, "b"),
             ("c", "Bursa'nın güneyindeki sarı ili haritada G harfiyle işaretleyiniz.", "Bursa'nın altındaki (güneyindeki) sarı il işaretlenmiştir (Kütahya).", 3, "b"),
             ("ç", "Yaşadığınız ilin Bursa gibi bir denize kıyısı var mıdır? Varsa denizin adını ve yönünü, yoksa ilinizin denize kıyısı olmadığını yazınız.", "Öğrencinin iline göre doğru cevap tam puan.", 3, "c")],
            "kolay", "K15", f"gorseller/{T}_06.svg", "harita", "Harita üzerinde yönler kullanılarak denizler ve komşu iller gösterilebilir.", "", cizim=cz("harita", "Bursa ve komşuları (V23)")))

G[f"{T}_07"] = balonlar([("Ali", "İlimin nüfusu çok kalabalıktır. Yemekleri de çok lezzetlidir.", dict(giysi=PAL[0])),
                         ("Zeynep", "İzmir'in batısında Ege Denizi, kuzeyinde Balıkesir vardır.", dict(kiz=True, giysi=PAL[2]))])
S.append(OQ("Görselde, öğretmenlerinin \"Yaşadığınız ilin göreceli konumunu anlatınız.\" isteği üzerine iki öğrencinin söyledikleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrenci göreceli konumu doğru anlatmıştır? Gerekçesiyle yazınız.", "Zeynep. Çünkü İzmir'i bir denize ve komşu ile göre yönleriyle anlatmıştır. Ali ise nüfus ve yemek gibi konum dışı bilgiler vermiştir. Öğrenci 2, gerekçe 4 puan.", 6, "a"),
             ("b", "Ali'nin anlatımını göreceli konuma uygun hâle getirmesi için İKİ öneride bulununuz.", "İlinin hangi denize kıyısı olduğunu söylemesi, komşu illerini yönleriyle belirtmesi, yakınındaki dağ, göl veya ulaşım yollarını anlatması vb. Her uygun öneri 3 puan.", 6, "c")],
            "kolay", "K2 + K7", f"gorseller/{T}_07.svg", "konuşma", "Göreceli konum, bir yerin çevresindeki yerlere göre durumudur; nüfus ve yemek konum bilgisi değildir.", "", cizim=cz("konuşma balonları", "2 öğrenci", "kod (svg)")))

G[f"{T}_08"] = vg("SB.5.2.1_V22", bant={0: "Hızlı tren", 1: "Porsuk Çayı", 2: "Havalimanı", 3: "Üniversiteler", 4: "Dağlar"}, zemin={4})
S.append(OQ("Görselde, Eskişehir'i tanıtmak için hazırlanmış örnek bir kart verilmiştir. Karttaki okların yönü gerçek yönleri göstermez. Eskişehir'in doğusunda Ankara, batısında Kütahya bulunur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Karttaki özelliklerden hangileri ulaşım yollarıyla ilgilidir?", "Hızlı tren ve havalimanı. Her doğru cevap 2 puan.", 4, "a"),
             ("b", "Karta, Eskişehir'in komşu illerine göre konumunu anlatan iki bilgi ekleyiniz.", "Doğusunda Ankara vardır. Batısında Kütahya vardır. Her doğru bilgi 2 puan.", 4, "c"),
             ("c", "Örnek karta benzer biçimde kendi ilinizin göreceli konum kartını çiziniz. Ortaya ilinizin adını yazınız; çevresine deniz, komşu il, dağ, göl veya ulaşım yolu gibi EN AZ DÖRT özellik yerleştiriniz.", "Her doğru ve konumla ilgili özellik 2 puan (en çok 8 puan). Konum dışı özellikler puan almaz.", 8, "b")],
            "zor", "K18 + K7", f"gorseller/{T}_08.svg", "şema", "Bir ilin göreceli konumu; denizler, komşu iller, yer şekilleri ve ulaşım yollarıyla görselleştirilebilir.", "", cizim=cz("konum kartı", "Eskişehir kartı (V22)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
