from s6_1_2_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V02", bant={0: "Öğretmen", 1: "Defne", 2: "Can", 3: "Zeynep"})
S.append(OQ("Görselde öğretmenleriyle birlikte şehitler anıtını ziyaret eden öğrenciler gösterilmiştir. Anıtın önüne çiçekler bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde ortak tarihimizi ya da millî değerlerimizi hatırlatan İKİ ögeyi daire içine alınız ve adlarını yazınız.", "Anıt, Türk bayrağı, anıtın önündeki çiçekler (anma ve saygı). İşaretleme ve ad birlikte, her öge 3 puan.", 6, "a"),
             ("b", "Bu tür bir ziyaretin toplumsal birliğe katkısını İKİ cümleyle açıklayınız.", "Örnek: Vatan için hayatını kaybedenleri birlikte anmak ortak tarih bilincini güçlendirir; farklı ailelerden öğrenciler aynı duyguyu paylaşır; vatan sevgisi gelecek kuşaklara aktarılır. Her uygun cümle 3 puan.", 6, "a")],
            "kolay", "K15", f"gorseller/{T}_01.svg", "resim", "Anıtlar ve anma ziyaretleri ortak tarih bilincini güçlendirir.", "", cizim=cz("sahne", "Anıt ziyareti (V02)")))

G[f"{T}_02"] = tablo_svg(["Öge", "Türü"], [["İstiklal Marşı", "Gelenek"], ["Türkçe", "Ortak dil"], ["Hıdrellez", "Ortak tarih"], ["Kurtuluş Savaşı", "Ortak tarih"], ["Türk bayrağı", "Millî sembol"]], genis=[450, 550], ust="Arda'nın tablosu")
S.append(OQ("Arda bazı ögeleri türlerine göre bir tabloya yazmıştır. Öğretmeni \"Türü\" sütununda İKİ hata olduğunu söylemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hatalı iki satırı belirleyiniz ve doğru türü yazınız.", "İstiklal Marşı – millî sembol (millî değer); Hıdrellez – gelenek. Her satır için hatayı bulma 2, doğru tür 2 puan.", 8, "a"),
             ("b", "Tablodaki doğru satırlardan birini seçiniz ve bu ögenin insanları nasıl birleştirdiğini bir cümleyle yazınız.", "Örnek: Türkçe sayesinde farklı yörelerden insanlar anlaşır; Kurtuluş Savaşı milletin birlikte mücadele ettiğini hatırlatır; bayrak hepimizin ortak sembolüdür. Uygun cümle 4 puan.", 4, "a")],
            "orta", "K1", f"gorseller/{T}_02.svg", "tablo", "Kültürel bağlar ve millî semboller farklı türlerde olsa da hepsi toplumu bir arada tutar.", "", cizim=cz("tablo", "Hatalı tür tablosu", "kod (svg)")))

S.append(OQ("Selin şöyle demiştir:\n\n\"Millî değerler yalnızca savaş zamanında önemlidir. Barış zamanında bu değerlerin toplum için bir anlamı yoktur.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Selin'in görüşü doğru mudur? Gerekçesiyle açıklayınız.", "Doğru değildir (2). Millî değerler barış zamanında da insanları ortak duygularda buluşturur, afetlerde dayanışmayı ve bayramlarda birlikteliği sağlar (4).", 6, "a"),
             ("b", "Barış zamanında millî değerlerin toplumu bir arada tuttuğunu gösteren İKİ örnek yazınız.", "Örnek: millî bayram törenleri, afetlerde yardım kampanyaları, millî maçlarda ortak heyecan, İstiklal Marşı'nın okullarda birlikte okunması. Her örnek 3 puan.", 6, "a")],
            "kolay", "K2", None, "metin", "Millî değerler barışta da toplumsal birliği güçlendirir.", ""))

G[f"{T}_04"] = akis([("Ne?", "Kardeş okul kampanyası"), ("Kim?", "6/B öğrencileri"), ("Nerede?", "Van'daki bir köy okulu"), ("Sonuç?", "800 kitap gönderildi")], yon='yatay')
S.append(OQ("Okul gazetesinde şu haber yer almıştır:\n\n\"6/B öğrencileri, Van'daki bir köy okuluyla kardeş okul oldu. Öğrenciler mart ayı boyunca topladıkları 800 kitabı köy okulunun kütüphanesine gönderdi. Köy okulundaki öğrenciler de teşekkür için resimler çizip yolladı.\"\n\nBir öğrenci haberin bir bölümünü görseldeki akışa dönüştürmüştür.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Akışa aktarılmamış İKİ bilgiyi haberden bularak yazınız.", "Zaman (mart ayı boyunca); köy okulundaki öğrencilerin teşekkür için resim göndermesi; kitapların kütüphaneye gönderilmesi de kabul. Her bilgi 3 puan.", 6, "b"),
             ("b", "Haberdeki bilgileri anlamını değiştirmeden \"Ne? · Kim? · Nerede? · Ne zaman?\" başlıklı bir tabloya aktarınız.", "Ne: kardeş okul kampanyası, 800 kitap gönderme; Kim: 6/B öğrencileri; Nerede: Van'daki köy okulu; Ne zaman: mart ayı boyunca. Her doğru satır 2 puan.", 8, "b")],
            "orta", "K3", f"gorseller/{T}_04.svg", "şema", "Bilgi başka biçime dönüştürülürken bağlamdan koparılmamalı, eksik aktarılmamalıdır.", "", cizim=cz("akış", "Haberden akış", "kod (svg)")))

G[f"{T}_05"] = sutun_grafik("Afet bölgesine gönderilen koli sayısı", ["5/A", "6/A", "6/B", "7/A"], [40, 55, 30, 75], eksen="Koli sayısı", ymax=80, adim=10, deger_yaz=True)
S.append(OQ("Bir okulda deprem bölgesine yardım için koli toplanmıştır. Grafikte sınıfların gönderdiği koli sayıları verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Okulun gönderdiği toplam koli sayısını işlemle birlikte bulunuz.", "40 + 55 + 30 + 75 = 200 koli. İşlem 2, sonuç 2 puan.", 4, "a"),
             ("b", "Grafikteki bilgiyi kişisel yorum eklemeden İKİ cümleyle ifade ediniz.", "Örnek: En çok koliyi 75 koliyle 7/A göndermiştir. En az koliyi 30 koliyle 6/B göndermiştir. 6/A, 5/A'dan 15 koli fazla göndermiştir. Sayıya dayanan ve yorum içermeyen her cümle 3 puan.", 6, "c"),
             ("c", "Bu kampanyanın toplumsal birliğe katkısını bir cümleyle yazınız.", "Örnek: Farklı sınıflardan öğrenciler zor durumdaki insanlar için birlikte çalışarak dayanışma göstermiştir. 4 puan.", 4, "a")],
            "orta", "K10", f"gorseller/{T}_05.svg", "grafik", "Yardımlaşma kampanyaları toplumun farklı kesimlerini ortak amaçta buluşturur.", "", cizim=cz("sütun grafiği", "40-55-30-75", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1", "Kızılay 1868 yılında kurulmuştur.", {}), ("2", "Bence en güzel bayram Cumhuriyet Bayramı'dır.", {}), ("3", "İstiklal Marşı 12 Mart 1921'de kabul edilmiştir.", {}), ("4", "Halk oyunları dünyanın en eğlenceli dansıdır.", {})], sutun=2, numara=False, baslik="Defterdeki cümleler")
S.append(OQ("Görselde bir öğrencinin defterine yazdığı dört cümle verilmiştir.\n\nKural: Doğrulanabilen bilgi veren cümlenin yanına N, kişisel görüş bildiren cümlenin yanına Ö yazılır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre her cümleyi kodlayınız.", "1 N, 2 Ö, 3 N, 4 Ö. Her doğru kod 1,5 puan.", 6, "c"),
             ("b", "Ö ile kodladığınız cümlelerden birini, kişisel görüş içermeyecek ve konusu değişmeyecek biçimde yeniden yazınız.", "Örnek: 2 → \"Cumhuriyet Bayramı her yıl 29 Ekim'de kutlanır.\" 4 → \"Halk oyunları birçok yörede düğün ve şenliklerde oynanır.\" Konuyu koruyup yargıyı çıkarma 6 puan; yargı kalırsa 2.", 6, "c")],
            "orta", "K9", f"gorseller/{T}_06.svg", "kart", "Nesnel ifadeler doğrulanabilir; öznel ifadeler kişisel görüş bildirir.", "", cizim=cz("kartlar", "Dört cümle", "kod (svg)")))

S.append(OQ("Okulunuzda toplumsal birliği güçlendirmek için bir etkinlik düzenlenecektir. Seçenekler şunlardır:\n\nMahalle sofrası · Kardeş okul kampanyası · Yöresel oyunlar şenliği · Büyüklerle anı sohbeti\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçimim: ________\nBu etkinlikte bir araya gelecek kişiler: ________\nEtkinliğin hangi kültürel bağı ya da millî değeri yaşattığı: ________\nToplumsal birliğe katkısı (İKİ gerekçe): ________", "Seçim puanlanmaz. Katılacak kişiler (3); etkinlikle uyumlu kültürel bağ ya da değer, örneğin yardımlaşma, gelenek, ortak tarih (3); iki uygun gerekçe (3 + 3).", 12, "a")],
            "orta", "K4", None, "metin", "Ortak etkinlikler insanları ortak değerlerde buluşturur.", ""))

S.append(OQ("Aras'ın yazdığı örnek aşağıda verilmiştir:\n\n\"Ailemde bayramlarda büyüklerin elini öperiz. Bu gelenek büyüklerimize saygımızı gösterir. Bayramlarda bütün akrabalar bir araya geldiği için aile bağlarımız güçlenir.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de ailenizde ya da yörenizde yaşatılan bir geleneği aynı düzende üç cümleyle anlatınız: gelenek, gösterdiği değer, birliğe katkısı. Ardından:\n1. Bu gelenekle ilgili kişisel görüşünüzü bildiren bir cümle yazınız.\n2. Bu cümlenin neden öznel olduğunu yazınız.", "Gelenek (3), gösterdiği değer (3) ve birliğe katkısı (3) cümlelerinin her biri uygun olmalı. Kişisel görüş bildiren cümle (2); \"bence\", \"en güzel\" gibi kişisel görüş bildirdiği için öznel olduğunu belirtme (1).", 12, "c")],
            "zor", "K18", None, "metin", "Gelenekler kuşaklar arasında aktarılarak birliği güçlendirir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
