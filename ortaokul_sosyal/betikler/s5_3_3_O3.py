from s5_3_3_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V01", bant={0: "Mezopotamya"})
S.append(OQ("Görselde Mezopotamya'da yapılmış basamaklı bir yapı verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki yapının adını ve bu yapıyı yapan medeniyeti yazınız.", "Zigurat (2), Sümerler (2).", 4, "a"),
             ("b", "Bu yapının kullanım amaçlarından ÜÇÜNÜ yazınız.", "Tapınak, gözlemevi (gökyüzünü izleme), ambar (ürün deposu), okul. Her biri 2 puan.", 6, "a"),
             ("c", "Bu yapıyı Anadolu'daki Aslanlı Kapı ile karşılaştırarak bir farklılık yazınız.", "Zigurat basamaklı ve kerpiçten, tapınak olarak; Aslanlı Kapı taştan, şehrin giriş kapısı ve savunma amaçlı yapılmıştır. Malzeme, biçim ya da işlev farkı 4 puan.", 4, "c")],
            "orta", "K15", f"gorseller/{T}_01.svg", "görsel", "Yapılar, medeniyetlerin ihtiyaçlarını ve inançlarını yansıtır.", "", cizim=cz("sahne", "Zigurat (V01)")))

G[f"{T}_02"] = vv("V03", bant={0: "Sümerlerin tekerlekli arabası"})
S.append(OQ("Görselde Sümerlerin kullandığı tekerlekli bir araba verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tekerlek icat edilmeden önce yüklerin nasıl taşındığına ilişkin İKİ yol yazınız.", "İnsanların sırtında; hayvanların sırtında; kızakla sürükleyerek; teknelerle. Her yol 2 puan.", 4, "a"),
             ("b", "Tekerleğin bugün kullanıldığı ÜÇ alan yazınız.", "Otomobil, bisiklet, tren, uçak tekerleği, el arabası, saat dişlisi, çömlekçi çarkı, değirmen vb. Her alan 2 puan.", 6, "a"),
             ("c", "\"Tekerlek olmasaydı, bugün …\" cümlesini tamamlayınız.", "Bugünkü hayatla ilişkili anlamlı her tamamlama 4 puan (ulaşım, ticaret, sanayi vb.).", 4, "a")],
            "kolay", "K7", f"gorseller/{T}_02.svg", "görsel", "Buluşların etkisi bugüne kadar sürer.", "", cizim=cz("sahne", "Tekerlekli araba (V03)")))

G[f"{T}_03"] = vv("V04", bant={0: "?"})
S.append(OQ("Görselde Anadolu'daki bir ören yerinde bulunan ünlü bir kapı ve yanında Ali verilmiştir. Kapının iki yanında aslan başı kabartmaları vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu kapının hangi medeniyete ait olduğunu tahmin ediniz.\n\nTahminim: ________\nDayandığım ipucu: ________", "Hititler (3). İpucu: aslan kabartmaları, büyük taş bloklar, Anadolu'da bulunması, Aslanlı Kapı'nın Hattuşa'da olması (3).", 6, "a"),
             ("b", "Bu kapının yapılış amacına ilişkin İKİ görüş yazınız.", "Şehri korumak; şehre girişi denetlemek; gücü göstermek; şehri kötülüklerden koruma inancı. Her görüş 2 puan.", 4, "c"),
             ("c", "Bu eserin ortak miras olarak korunması için bir öneri yazınız.", "Restorasyon, ziyaretçilerin eserlere dokunmaması, koruma alanı, bilgilendirme tabelası, UNESCO listesinde tanıtım vb. 4 puan.", 4, "a")],
            "orta", "K4", f"gorseller/{T}_03.svg", "görsel", "Eserler ipuçlarıyla tanınır ve korunarak gelecek kuşaklara aktarılır.", "", cizim=cz("sahne", "Aslanlı Kapı (V04)")))

G[f"{T}_04"] = vv("V10", bant={0: "Asur kralının kil tablet kütüphanesi"})
S.append(OQ("Görselde Asurlu bir kralın kurdurduğu kütüphane canlandırılmıştır. Bu kütüphanede tarih, tıp, edebiyat ve gök bilimiyle ilgili binlerce kil tablet saklanmıştır. İki öğrenci şunları söylemiştir:\n\nZeynep: \"Asurlular yalnızca ticaretle uğraşmıştır.\"\nEmre: \"Asurlular bilgiye ve bilime de önem vermiştir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görsel ve verilen bilgiler hangi öğrencinin yorumunu destekler? Gerekçesiyle açıklayınız.", "Emre'nin (3). Binlerce tabletin toplanması, tıp, gök bilimi gibi konularda yazılması bilgiye önem verildiğini gösterir (5).", 8, "c"),
             ("b", "Diğer öğrencinin yorumunun neden eksik olduğunu açıklayınız.", "Asurlular ticaret de yapmıştır (Kültepe) ama kütüphane bilime ve bilgiye de önem verdiklerini gösterir; yalnızca ticaret demek eksiktir. 6 puan.", 6, "c")],
            "orta", "K13", f"gorseller/{T}_04.svg", "görsel", "Yorumlar kanıtlarla desteklenir; tek yönlü yorumlar eksik kalır.", "", cizim=cz("sahne", "Tablet kütüphanesi (V10)")))

G[f"{T}_05"] = kartlar([("1", "Tekerleğin icadı", {}), ("2", "Madenî paranın ilk kullanımı", {}), ("3", "Çivi yazısıyla yazma", {}), ("4", "Kadeş Antlaşması", {}), ("5", "Hammurabi Kanunları", {}), ("6", "Tarımla uğraşma", {}), ("7", "Urartu su kanalları", {})], sutun=4, numara=False, baslik="Katkı kartları")
S.append(OQ("Görselde yedi katkı ve özellik numaralandırılmıştır.\n\nAşağıdaki kurala göre soruyu cevaplayınız.\n\nKural: Bir medeniyetin ortaya koyduğu katkılara, o medeniyetin bölgesine göre M (Mezopotamya) ya da A (Anadolu) harfi; iki bölgede de görülen ortak özelliklere O harfi yazılacaktır.",
            [("a", "Yedi kartın her birine kurala uygun harfi yazınız.", "1 M · 2 A · 3 O · 4 A · 5 M · 6 O · 7 A. Her doğru harf 2 puan. 3 için M yazıp \"Sümerler buldu\" gerekçesi veren öğrenciye de puan verilir.", 14, "b")],
            "orta", "K9", f"gorseller/{T}_05.svg", "kart", "Katkılar bölgelerine göre sınıflandırılarak benzerlik ve farklılıklar belirlenir.", "", cizim=cz("kartlar", "Yedi katkı", "kod (svg)")))

S.append(OQ("Arda, sınav kâğıdına şunu yazmıştır:\n\n\"Hammurabi Kanunları ile Hitit kanunları aynıdır; ikisinde de suçlara çok ağır cezalar verilmiştir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Arda'nın yazdığı doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Hammurabi Kanunları'nda \"göze göz, dişe diş\" anlayışıyla ağır cezalar vardır; Hitit kanunlarında ise suçların çoğunda zararın ödenmesi (tazminat) istenmiştir; Hitit kanunları daha yumuşaktır (5).", 7, "c"),
             ("b", "İki kanun arasındaki bir benzerliği ve bir farklılığı yazınız.", "Benzerlik: ikisi de yazılıdır; ikisi de toplumda düzeni ve adaleti sağlamayı amaçlar (4). Farklılık: ceza anlayışı (misilleme – tazminat) ya da bölge (Mezopotamya – Anadolu) (4).", 8, "c")],
            "zor", "K2", None, "metin", "Kanunlar karşılaştırılırken amaç ve ceza anlayışı birlikte değerlendirilir.", ""))

S.append(OQ("Bir öğrencinin yazdığı karşılaştırma örneği aşağıda verilmiştir:\n\n\"Sümerler Mezopotamya'da, Lidyalılar Anadolu'da yaşamıştır. Sümerler yazıyı, Lidyalılar madenî parayı insanlığa kazandırmıştır. İkisi de tarımla uğraşmıştır. Sümerler ziguratlar yaparken Lidyalılar ticaret yollarını geliştirmiştir.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de bir Mezopotamya ve bir Anadolu medeniyeti seçerek (Sümerler ve Lidyalılar dışında) DÖRT cümlelik bir karşılaştırma yazınız. Yazınızda iki medeniyetin katkıları, bir benzerlik ve bir farklılık bulunsun.", "Dört cümle (3). İki medeniyet doğru bölgeyle (2). Her medeniyetin doğru katkısı (2+2). Doğru bir benzerlik (3). Doğru bir farklılık (3). Örnek: Babilliler – Hititler: ikisi de yazılı kanun hazırlamış; Babil'de ağır ceza, Hititlerde tazminat.", 15, "c")],
            "zor", "K18", None, "metin", "Karşılaştırma, katkılar, benzerlikler ve farklılıklar üzerinden yapılır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
