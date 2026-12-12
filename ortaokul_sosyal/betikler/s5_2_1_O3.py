from s5_2_1_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vk("V12", isaret={0: "1", 1: "2", 2: "3", 3: "4", 4: "5"})
S.append(OQ("Haritada Ankara'dan Samsun'a otobüsle yapılan bir yolculuğun güzergâhı gösterilmiştir. 1 numaralı durak Ankara, 5 numaralı durak Samsun'dur. Aradaki duraklar Amasya, Çorum ve Kırıkkale'dir; ancak bu iller karışık sırayla verilmiştir. Kırıkkale Ankara'ya, Amasya ise Samsun'a komşudur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "2, 3 ve 4 numaralı durakların hangi iller olduğunu yazınız.\n\n2: ______  3: ______  4: ______", "2: Kırıkkale · 3: Çorum · 4: Amasya. Her doğru cevap 2 puan.", 6, "a"),
             ("b", "Yolculuk boyunca otobüs genel olarak hangi yöne doğru ilerlemiştir?", "Kuzeydoğuya.", 4, "a"),
             ("c", "Yolculuğun sonunda hangi denizin kıyısına ulaşılır? Bu denizin Samsun'a göre yönünü yazınız.", "Karadeniz (2 puan) · Samsun'un kuzeyinde (2 puan).", 4, "a")],
            "orta", "K10", f"gorseller/{T}_01.svg", "harita", "Güzergâhlar, illerin birbirine göre konumunu ve yönleri gösterir.", "", cizim=cz("harita", "Ankara–Samsun güzergâhı (V12)")))

G[f"{T}_02"] = vk("V26", "Y", bant={0: "Ağrı", 1: "Ardahan", 2: "Artvin", 3: "Bayburt", 4: "Bingöl", 5: "Erzincan", 6: "Kars", 7: "Muş", 8: "Rize", 9: "Erzurum"}, bant_boy=30)
S.append(OQ("Haritada Erzurum ve komşu illeri gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Erzurum'un batısındaki komşu ili yazınız.", "Erzincan.", 3, "a"),
             ("b", "Erzurum'un denize kıyısı yoktur. Komşularından hangi ikisi denize kıyıdır?", "Rize ve Artvin. Her doğru il 2 puan.", 4, "a"),
             ("c", "Haritadan yararlanarak Erzurum'un göreceli konumunu ÜÇ cümleyle özetleyiniz.", "Örnek: Erzurum'un denize kıyısı yoktur. 9 komşu ili vardır. Kuzeyinde Artvin, güneyinde Muş, batısında Erzincan bulunur. Konum bilgisi içeren her doğru cümle yaklaşık 3 puan (en çok 8).", 8, "c")],
            "orta", "K5", f"gorseller/{T}_02.svg", "harita", "Denize kıyısı olmayan illerin göreceli konumu komşu illerle anlatılır.", "", cizim=cz("yakın harita", "Erzurum ve komşuları (V26)")))

G[f"{T}_03"] = vk("V25", "Y", bant={0: "Burdur", 1: "Isparta", 2: "Karaman", 3: "Konya", 4: "Mersin", 5: "Muğla", 6: "Antalya"}, bant_boy=32)
S.append(OQ("Haritada Antalya ve komşu illeri gösterilmiştir. Antalya'da yaşayan bir aile, deniz kıyısında olan komşu illerden birine taşınmak istemektedir. Babanın yeni işyeri Adana'dadır. Adana, Mersin'in doğusundaki komşu ildir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Antalya'nın denize kıyısı olan komşu illerini yazınız.", "Muğla ve Mersin. Her doğru il 2 puan.", 4, "a"),
             ("b", "Aile bu illerden hangisine taşınmalıdır? Göreceli konum bilgisiyle gerekçelendiriniz.", "Mersin. Çünkü Mersin, Antalya'nın doğusundadır ve Adana'ya komşudur; işyerine daha yakındır. Muğla ise batıda, Adana'dan uzaktadır. Seçim 2, gerekçe 4 puan.", 6, "a"),
             ("c", "Antalya'nın Akdeniz kıyısında olmasının insanların yaşamına bir etkisini yazınız.", "Turizm, balıkçılık, liman ve deniz ulaşımı, kıyıda tatil imkânı vb. Uygun her etki tam puan.", 4, "c")],
            "orta", "K4 + K13", f"gorseller/{T}_03.svg", "harita", "Yer seçimi yapılırken illerin denizlere ve birbirine göre konumu dikkate alınır.", "", cizim=cz("yakın harita", "Antalya ve komşuları (V25)")))

S.append(OQ("Kerem sınıfta şöyle söylemiştir:\n\n\"Denize kıyısı olmayan illerin göreceli konumu anlatılamaz. Çünkü göreceli konum yalnızca denizlere göre anlatılır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kerem'in görüşü doğru mudur? Gerekçesiyle yazınız.", "Doğru değildir. Göreceli konum; komşu illere, yönlere, dağlara, göllere, akarsulara ve ulaşım yollarına göre de anlatılabilir. Gerekçeli cevap tam puan.", 6, "a"),
             ("b", "Denize kıyısı olmayan bir il seçiniz. Bu ilin göreceli konumunu anlatan İKİ cümle yazınız.", "Örnek: Konya'nın kuzeyinde Ankara vardır. Konya'nın güneyinde Karaman bulunur. Seçilen ile ait doğru her cümle 3 puan.", 6, "c")],
            "orta", "K2", None, "metin", "Göreceli konum yalnızca denizlere göre değil, çevredeki her türlü yere göre anlatılabilir.", ""))

G[f"{T}_05"] = vk("V21", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(OQ("Haritada dört il farklı renklerle gösterilmiş ve numaralandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı illerin kıyısında bulunduğu denizleri yazınız. Denize kıyısı olmayan il için \"yok\" yazınız.\n\n1: ______  2: ______  3: ______  4: ______", "1: Karadeniz · 2: Akdeniz · 3: Ege Denizi · 4: yok. Her doğru cevap 2 puan.", 8, "a"),
             ("b", "4 numaralı ilin göreceli konumunu, haritadaki diğer illerden en az birini kullanarak iki cümleyle anlatınız.", "Örnek: 4 numaralı ilin denize kıyısı yoktur. 3 numaralı ilin doğusunda, 2 numaralı ilin kuzeyinde yer alır. Her doğru cümle 3 puan.", 6, "c")],
            "orta", "K5 + K3", f"gorseller/{T}_05.svg", "harita", "Kıyı illeri bulunduğu denize göre, iç kesimdeki iller ise çevresindeki illere göre anlatılır.", "", cizim=cz("harita", "Dört il ve denizler (V21)")))

G[f"{T}_06"] = vk("V15", "Y", bant={5: "Samsun"}, bant_kalin=True)
S.append(OQ("Haritada Samsun ve komşu illeri gösterilmiştir. Komşu illerin kutuları boş bırakılmıştır. Samsun'un komşuları hakkında şu bilgiler verilmiştir:\n\n• Batısında Sinop vardır.\n• Doğusunda Ordu vardır.\n• Güneyinde Amasya vardır.\n• Güneydoğusunda Tokat vardır.\n• Güneybatısında Çorum vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bilgileri kullanarak haritadaki boş kutulara komşu illerin adlarını yazınız.", "Batıdaki kutu Sinop, doğudaki Ordu, güneydeki Amasya, güneydoğudaki Tokat, güneybatıdaki Çorum. Her doğru kutu 2 puan.", 10, "b"),
             ("b", "Samsun hangi denizin kıyısındadır? Bu deniz Samsun'un hangi yönündedir?", "Karadeniz (2 puan) · kuzeyinde (2 puan).", 4, "a")],
            "kolay", "K5 + K15", f"gorseller/{T}_06.svg", "harita", "Yön bilgileri kullanılarak komşu iller harita üzerinde gösterilebilir.", "", cizim=cz("yakın harita", "Samsun, boş kutular (V15)")))

G[f"{T}_07"] = kartlar([("1", "Türkiye'nin en kuzey noktası olan İnceburun, Sinop'tadır.", None), ("2", "Sinop'ta balıkçılık yaygın bir geçim kaynağıdır.", None),
                        ("3", "Sinop'un batısında Kastamonu, doğusunda Samsun vardır.", None), ("4", "Sinop'ta yaz ayları serin ve nemli geçer.", None)], 2, numara=False,
                       baslik="Sinop ile ilgili notlar")
S.append(OQ("Görselde, Zehra'nın bir ansiklopediden Sinop ile ilgili aldığı notlar verilmiştir. Sinop'un kuzeyinde Karadeniz vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi notlar Sinop'un göreceli konumuyla ilgilidir? Numaralarını yazınız.", "1 ve 3 (1. not, Sinop'un ülkeye göre konumunu anlatır). Her doğru numara 2 puan. Konum dışı bir not (2 ya da 4) yazılırsa 1 puan düşülür.", 4, "a"),
             ("b", "Sinop'u ortaya yazarak bu notlardaki ve verilen bilgideki konum bilgilerini doğru yönlerine yerleştirdiğiniz bir şema çiziniz.", "Kuzeyde Karadeniz, batıda Kastamonu, doğuda Samsun gösterilmiş; yön oku veya K harfi var. Her doğru yerleşim 2 puan, yön belirtimi 2 puan.", 8, "b"),
             ("c", "Şemanızdaki bilgileri kullanarak Sinop'un göreceli konumunu iki cümleyle özetleyiniz.", "Örnek: Sinop Karadeniz kıyısındadır ve Türkiye'nin en kuzey noktası buradadır. Batısında Kastamonu, doğusunda Samsun bulunur.", 5, "c")],
            "zor", "K8 + K3", f"gorseller/{T}_07.svg", "belge", "Göreceli konum bilgileri, bir metindeki diğer bilgilerden ayırt edilerek şema ve özet hâline getirilebilir.", "", cizim=cz("not kartları", "Sinop notları", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
