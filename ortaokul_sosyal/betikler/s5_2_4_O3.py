from s5_2_4_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = harita("V15", isaret=N5, bant={0: "Bazı sınır illerimiz"})
S.append(OQ("Haritada Türkiye'nin bazı sınır illeri numaralandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı illerin adlarını ve sınırı olduğu komşu ülkeleri yazınız.\n\n1: ______ → ______\n2: ______ → ______\n3: ______ → ______\n4: ______ → ______\n5: ______ → ______", "1: Edirne → Yunanistan, Bulgaristan · 2: Artvin → Gürcistan · 3: Iğdır → Ermenistan, Azerbaycan (Nahçıvan), İran · 4: Hakkari → İran, Irak · 5: Hatay → Suriye. Her il için il adı 1, komşu(lar) 1 puan.", 10, "b"),
             ("b", "Numaralı illerden hangisi üç ülkeyle sınırdır?", "3 numaralı il, Iğdır.", 3, "b"),
             ("c", "Numaralı illerden hangisi hem bir komşu ülkeyle sınırdır hem de Akdeniz'e kıyıdır?", "5 numaralı il, Hatay.", 3, "b")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Sınır illerimiz komşu ülkelerle bağlantımızı gösterir.", "", cizim=cz("harita", "Sınır illeri (V15)")))

G[f"{T}_02"] = vv("V16", isaret=N4, bant={0: "Elif", 1: "Can", 2: "Zeynep", 3: "Emre"})
S.append(OQ("Görselde dört öğrencinin komşu ülkeler hakkında bilgi toplarken kullandıkları kaynaklar verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Öğrencilerin kullandığı kaynakları aşağıdaki tabloda doğru yere yazınız.\n\nBasılı kaynak: ______\nDijital kaynak: ______\nSözlü kaynak: ______", "Basılı: Elif (harita), Emre (gazete) · Dijital: Zeynep (tablet) · Sözlü: Can (yaşlı bir aile büyüğüyle görüşme; \"dede\", \"yaşlı biri\" gibi ifadeler kabul edilir). Her doğru yerleştirme 2 puan.", 8, "a"),
             ("b", "Sözlü kaynaktan elde edilen bilgilerin neden başka kaynaklarla da kontrol edilmesi gerektiğini açıklayınız.", "Kişiler bilgileri yanlış ya da eksik hatırlayabilir; kendi görüşlerini katabilir. Bu nedenle özellikle sayısal bilgiler yazılı kaynaklarla kontrol edilmelidir.", 6, "c")],
            "kolay", "K3", f"gorseller/{T}_02.svg", "görsel", "Kaynaklar basılı, dijital ve sözlü olarak gruplandırılabilir.", "", cizim=cz("2×2", "Dört kaynak (V16)")))

G[f"{T}_03"] = vv("V17")
S.append(OQ("Görselde bir öğrencinin defterine şekillerini çizdiği üç komşu ülke verilmiştir. Şekillerin yanındaki satırlar boştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Şekilleri verilen üç ülkenin adını yazınız.", "Yunanistan, Bulgaristan, Gürcistan. Her doğru ülke 1 puan.", 3, "b"),
             ("b", "Her ülke için defterin boş satırlarına yazılabilecek İKİ bilgi yazınız.", "Örnek: Yunanistan: başkenti Atina, Ege Denizi kıyısında. Bulgaristan: başkenti Sofya, Karadeniz kıyısında, Edirne ve Kırklareli ile sınırı var. Gürcistan: başkenti Tiflis, Karadeniz kıyısında, Artvin ve Ardahan ile sınırı var. Her doğru bilgi 1,5 puan.", 9, "ç"),
             ("c", "Yazdığınız bilgilerin güvenilir olduğunu göstermek için defterinize ne eklemeniz gerekir?", "Bilgilerin alındığı kaynağın adı ve tarihi.", 3, "ç")],
            "orta", "K7", f"gorseller/{T}_03.svg", "belge", "Bilgiler düzenli olarak ve kaynaklarıyla kaydedilir.", "", cizim=cz("defter", "Üç ülke (V17)")))

G[f"{T}_04"] = vv("V18", bant={0: "Can", 1: "Elif", 2: ["Bu sitede Irak'ın başkenti", "Basra yazıyor."], 3: ["Ansiklopedide ise", "Bağdat yazıyor."]})
S.append(OQ("Görselde Can ve Elif'in Irak hakkında bilgi toplarken yaptıkları konuşma verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can ve Elif'in bu durumda yapması gereken işi adım adım yazınız.", "Üçüncü güvenilir bir kaynağa (atlas, resmî site) bakarlar; bilgiyi iki kaynakla karşılaştırırlar; doğru bilgiyi belirlerler. Her adım 2 puan.", 6, "c"),
             ("b", "Irak'ın başkenti hangisidir? Hangi kaynak hatalıdır?", "Bağdat. Can'ın baktığı internet sitesi hatalıdır (Basra, Irak'ın bir liman şehridir). Başkent 2, hatalı kaynak 2 puan.", 4, "c"),
             ("c", "Doğrulanan bilgiyi nasıl kaydedersiniz? Bir örnek yazınız.", "Örnek: \"Irak – Başkent: Bağdat (Kaynak: Ansiklopedi ve okul atlası)\". Bilgi 2, kaynak 2 puan.", 4, "ç")],
            "orta", "K10", f"gorseller/{T}_04.svg", "görsel", "Çelişkili bilgiler üçüncü bir kaynakla doğrulanır.", "", cizim=cz("sahne", "Kütüphanede çelişkili bilgi (V18)")))

G[f"{T}_05"] = harita("V19", isaret={0: "K", 1: "L", 2: "M"}, bant={0: "Batı komşularımız"})
S.append(OQ("Haritada Türkiye'nin batısındaki bazı yerler harflerle gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "K ve L ile gösterilen ülkelerin adlarını ve başkentlerini yazınız.", "K: Yunanistan, Atina · L: Bulgaristan, Sofya. Her doğru bilgi 1,5 puan.", 6, "b"),
             ("b", "M ile gösterilen yer neresidir? Bu yerde K veya L ile sınırı olan illerimizden birini yazınız.", "M, Türkiye'nin Trakya bölümüdür (\"Doğu Trakya\", \"Avrupa yakası\" da kabul). Edirne (her iki ülkeyle) ya da Kırklareli (Bulgaristan ile). Yer 2, il 2 puan.", 4, "b"),
             ("c", "K ve L'nin kıyısı olduğu birer denizi yazınız.", "K: Ege Denizi (Akdeniz ya da İyon Denizi de kabul) · L: Karadeniz. Her biri 1,5 puan.", 3, "b")],
            "kolay", "K5", f"gorseller/{T}_05.svg", "harita", "Batı komşularımız Yunanistan ve Bulgaristan'dır.", "", cizim=cz("harita", "Batı komşuları (V19)")))

G[f"{T}_06"] = harita("V20", isaret=N3, bant={0: "Güney ve doğu komşularımız"})
S.append(OQ("Haritada Türkiye'nin güneyindeki ve doğusundaki komşular numaralandırılmıştır. Aşağıda bir ansiklopediden alınmış bilgiler verilmiştir:\n\n\"Akdeniz'e kıyısı olan ülkenin başkenti Şam'dır. Dicle ve Fırat nehirlerinin aktığı, Basra Körfezi'ne kıyısı olan ve ortada yer alan ülkenin başkenti Bağdat'tır. Hazar Denizi'ne de kıyısı olan, en doğudaki ülkede Farsça konuşulur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ansiklopediden alınan bilgileri kullanarak numaralı ülkelerin adlarını yazınız.", "1: Suriye · 2: Irak · 3: İran. Her doğru ülke 3 puan.", 9, "b"),
             ("b", "Metinde 3 numaralı ülkenin başkenti verilmemiştir. Bu bilgiyi bulmak için hangi kaynağa başvurursunuz? Başkenti yazınız.", "Atlas, ansiklopedi ya da resmî site. Başkent: Tahran. Kaynak 2, başkent 3 puan.", 5, "a")],
            "orta", "K8", f"gorseller/{T}_06.svg", "harita", "Yazılı belgelerdeki bilgiler haritayla birlikte yorumlanır.", "", cizim=cz("harita", "Güney komşuları (V20)")))

S.append(OQ("Arda, komşu ülkeler hakkındaki ödevini hazırlarken bütün bilgileri tek bir sosyal medya hesabındaki paylaşımlardan almıştır. Bilgileri hiçbir kaynakla karşılaştırmamış ve ödevinde kaynak belirtmemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Arda'nın bilgi toplarken yaptığı İKİ hatayı yazınız.", "1) Güvenilirliği belli olmayan tek bir kaynak kullanmıştır. 2) Bilgileri doğrulamamıştır. 3) Kaynak belirtmemiştir. Herhangi iki hata, her biri 3 puan.", 6, "c"),
             ("b", "Arda'ya bilgi toplamanın dört aşamasına göre birer öneri yazınız.", "Kaynak belirleme: atlas, ansiklopedi, resmî siteler gibi güvenilir kaynaklar seç. Bulma: bilgileri bu kaynaklarda ara. Doğrulama: bilgileri en az iki kaynakla karşılaştır. Kaydetme: bilgileri tabloya yaz ve kaynakları belirt. Her öneri 2 puan.", 8, "a")],
            "orta", "K2", None, "metin", "Güvenilir kaynaklardan toplanan bilgiler doğrulanır ve kaynaklarıyla kaydedilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
