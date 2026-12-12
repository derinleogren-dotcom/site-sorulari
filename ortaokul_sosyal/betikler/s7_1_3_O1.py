from s7_1_3_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = v06(aciklama=("1", "2", "3", "4", "5"))
S.append(OQ("Zaman şeridinde Türk toplumunun birlik ve dayanışma gösterdiği beş olay simgeler ve yıllarla verilmiştir. Olayların adları yerine 1-5 arası numaralar yazılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1-5 numaralı olayların adlarını sırasıyla yazınız.", "1 Çanakkale Savaşı, 2 Kurtuluş Savaşı (Millî Mücadele), 3 Kıbrıs Barış Harekâtı, 4 Marmara Depremi, 5 Kahramanmaraş merkezli depremler (her biri 2 puan).", 10, "b"),
             ("b", "Bu olaylardan doğal afet olanların numaralarını yazınız ve birinde Türk toplumunun gösterdiği bir tutumu açıklayınız.", "4 ve 5 (2: ikisi birlikte). Tutum (2): ülkenin her yerinden gönüllülerin bölgeye gitmesi, yardım kolisi ve kan bağışı, arama kurtarmaya katılım.", 4, "b")],
            "orta", "K15", f"gorseller/{T}_01.svg", "zaman şeridi", "Millî meseleler kronolojik olarak sıralanabilir.", "", cizim=cz("zaman şeridi", "Olaylar (V06)")))

G[f"{T}_02"] = vv("V01")
S.append(OQ("Görselde Kurtuluş Savaşı yıllarında cepheye cephane taşıyan kağnılar temsilî olarak gösterilmiştir. Bir öğrenci şöyle demiştir:\n\nOğuz: \"Kurtuluş Savaşı'nı yalnızca cephede savaşan askerler kazanmıştır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Oğuz'un yorumuna katılıyor musunuz? Görselden yararlanarak gerekçenizi yazınız.", "Katılmıyorum (2). Görseldeki kağnılar, halkın cepheye cephane taşıyarak mücadeleye katıldığını gösterir; zafer ordu ile halkın birlikte çalışmasıyla kazanılmıştır (4).", 6, "d"),
             ("b", "Kurtuluş Savaşı'nda halkın orduya destek olduğunu gösteren görseldekinden farklı bir örnek yazınız.", "Uygun bir örnek (4): Tekâlif-i Milliye Emirleri ile halkın yiyecek, giyecek ve taşıma araçlarının bir kısmını orduya vermesi; kadınların askerler için giysi dikmesi, tarlalarda çalışması.", 4, "b")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "Millî Mücadele bütün milletin katkısıyla kazanılmıştır.", "", cizim=cz("sahne", "Kağnılar (V01)")))

G[f"{T}_03"] = vv("V02")
S.append(OQ("Görsel, kumbarada biriken küçük bağışların birleşerek büyük bir ortak ihtiyacı karşılayabileceğini anlatan bir afiş tasarımıdır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Afişteki düşünceye uygun olarak, günümüzde halkın bağışlarıyla karşılanabilecek ÜÇ farklı ortak ihtiyaç yazınız.", "Her uygun ihtiyaç 3 puan: afet bölgesine çadır ve konteyner, yanan ormanlar için fidan, deprem bölgesindeki okullara kitap ve kırtasiye, hastanelere kan bağışı, salgında geliri azalan ailelere destek.", 9, "ç"),
             ("b", "Bu tür kampanyaların toplumsal birlikteliğe bir etkisini yazınız.", "Uygun bir etki (3): insanların ortak bir amaç için bir araya gelmesi, zor durumdakilerin yalnız olmadıklarını hissetmesi, birbirine güvenin artması.", 3, "d")],
            "orta", "K7", f"gorseller/{T}_03.svg", "resim", "Küçük katkılar birleşince ortak ihtiyaçlar karşılanır.", "", cizim=cz("kompozisyon", "Bağış afişi (V02)")))

G[f"{T}_04"] = v12("?")
S.append(OQ("Kavram haritasında ortadaki bayrak millî birliği, çevredeki simgeler Türk toplumunun farklı dönemlerdeki tutumlarını göstermektedir. Kumbara simgesi için bir açıklama model olarak verilmiştir.\n\nModel: Kumbara · Olay: Türk Tayyare Cemiyeti'nin uçak bağışı kampanyası (1925) · Tutum: Halk ülkenin savunması için bağış yaptı.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Siz de kağnı ve koli simgeleri için modele uygun birer açıklama (\"Olay · Tutum\") yazınız.", "Kağnı: Kurtuluş Savaşı · halk cepheye cephane taşıdı (olay 2 + tutum 2). Koli: 1999 ya da 2023 depremleri, sel, salgın gibi bir afet ya da zor dönem · halk ihtiyaç sahiplerine yardım gönderdi (olay 2 + tutum 2).", 8, "b"),
             ("b", "Soru işaretli kutuya, Türk toplumunun bir millî mesele karşısındaki tutumunu gösteren kumbara, kağnı ve koli simgelerinden farklı yeni bir örnek yazınız ve bu örneğin millî birliği nasıl güçlendirdiğini açıklayınız.", "Uygun örnek (3): orman yangınlarından sonra fidan dikimi, salgında yardım kampanyası, 1974'te Kıbrıs Türklerine destek. Açıklama (3): ortak amaç için birlikte hareket etme, dayanışma duygusunun güçlenmesi. Haritadaki üç simgeden farklı olmalıdır.", 6, "d")],
            "zor", "K18", f"gorseller/{T}_04.svg", "şema", "Farklı dönemlerdeki tutumlar ortak bir değerde buluşur.", "", cizim=cz("kavram haritası", "Millî birlik (V12)")))

S.append(OQ("Bir öğrenci, Türk toplumunun millî meseleler karşısındaki tutumu hakkında şunu yazmıştır:\n\nDeniz: \"Türk toplumu yalnızca savaş zamanlarında birlik olur; barış zamanında böyle bir birliktelik görülmez.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Deniz'in yazdığı düşüncedeki hatayı açıklayınız.", "Türk toplumu yalnızca savaşta değil, depremler, orman yangınları, salgın gibi barış dönemindeki zor zamanlarda da birlik ve dayanışma gösterir (4).", 4, "c"),
             ("b", "Düşüncenizi barış döneminden İKİ örnekle destekleyiniz.", "Her uygun örnek 3 puan: 1999 Marmara Depremi'nde gönüllülerin bölgeye gitmesi; 2023 depremlerinde yardım kolileri ve kan bağışı; 2021 orman yangınlarından sonra fidan kampanyaları; 2020 salgınında yardım kampanyası. Setin diğer maddelerinde geçen örnekler de kabul edilir.", 6, "b")],
            "orta", "K2", None, "metin", "Dayanışma savaşta da barışta da görülür.", ""))

G[f"{T}_06"] = sutun_grafik("Okulun deprem bölgesi için topladığı koliler", ["5-A", "6-A", "7-A", "8-A", "8-B"], [26, 14, 32, 20, 18], eksen="Koli sayısı", ymax=35, adim=5, deger_yaz=True)
S.append(OQ("Grafikte bir okulun bazı şubelerinin deprem bölgesine gönderilmek üzere topladığı koli sayıları gösterilmiştir. Okul, en az 20 koli toplayan şubelere teşekkür belgesi verecektir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok ve en az koli toplayan şubeleri yazınız.", "En çok: 7-A (2); en az: 6-A (2).", 4, "b"),
             ("b", "Teşekkür belgesi alacak şubeleri yazınız.", "5-A, 7-A ve 8-A (3 şube doğru: 4 puan; 2 doğru: 2 puan; 1 doğru: 1 puan). 8-B (18) ya da 6-A yazılırsa 1 puan düşülür (en az 0).", 4, "b"),
             ("c", "En az koli toplayan şubenin katılımını artırmak için bir öneri yazınız.", "Uygulanabilir bir öneri (4): sınıfta ihtiyaç listesini paylaşmak, velilere duyuru yapmak, öğrencileri kampanya ekibine katmak. a'da en azı yanlış belirlese de seçtiği şubeye uygun öneri puan alır.", 4, "ç")],
            "orta", "K10", f"gorseller/{T}_06.svg", "grafik", "Veriler incelenerek katılımı artıracak öneriler üretilir.", "", cizim=cz("sütun grafik", "Koliler", "kod (svg)")))

G[f"{T}_07"] = tablo_svg(["Millî mesele", "Toplumun tutumu", "Birlikteliğe etkisi"], [["", "", ""], ["", "", ""], ["", "", ""]], genis=[260, 330, 300], ust="Millî meseleler tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"2021 yazında çıkan orman yangınlarından sonra ülkenin her yerinden insanlar fidan bağışladı; yanan alanlar yeniden ağaçlandırıldı. 2020'deki salgında geliri azalan aileler için başlatılan kampanyaya kısa sürede çok sayıda bağış yapıldı. 2023 depremlerinden sonra kan bağışı merkezlerinde uzun kuyruklar oluştu, gönüllüler bölgeye koştu.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki üç millî meseleyi, toplumun her birindeki tutumunu ve bu tutumun toplumsal birlikteliğe bir etkisini tabloya yazınız.", "Orman yangınları · fidan bağışı ve ağaçlandırma · ortak çevre sorumluluğu. Salgın · bağış kampanyası · zor durumdakilerin yalnız bırakılmaması. 2023 depremleri · kan bağışı ve gönüllülük · birlik duygusunun güçlenmesi. Her satır 4 puan: mesele 1, tutum 2, etki 1.", 12, "b")],
            "kolay", "K3", f"gorseller/{T}_07.svg", "tablo", "Benzer tutumlar farklı meselelerde de görülür.", "", cizim=cz("tablo", "Millî meseleler", "kod (svg)")))

G[f"{T}_08"] = tablo_svg(["Kod", "Millî meselenin türü"], [["S", "Savaş ya da ülke güvenliği"], ["A", "Doğal afet"], ["Ç", "Çevre sorunu"], ["H", "Salgın hastalık"]], genis=[120, 520], ust="Kodlama kuralı")
S.append(OQ("Tabloda millî meselelerin türlerine göre kodlanma kuralı verilmiştir.\n\nOlaylar: 1) Sakarya Meydan Muharebesi 2) 2011 Van Depremi 3) Büyük Taarruz 4) 2020 İzmir Depremi 5) Bir kentte hızla yayılan bulaşıcı hastalık 6) Bir ilçede yaşanan büyük sel felaketi 7) Bir dağ köyünün yakınındaki ormanda çıkan yangın 8) Bir gölün fabrika atıklarıyla kirlenmesi\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Her olayın numarasının yanına kurala uygun kodu yazınız.", "1 S, 2 A, 3 S, 4 A, 5 H, 6 A, 7 Ç (orman yangını çevre sorunu; A da kabul edilir), 8 Ç (her doğru kod 2 puan).", 16, "c")],
            "orta", "K9", f"gorseller/{T}_08.svg", "tablo", "Millî meseleler türlerine göre sınıflandırılabilir.", "", cizim=cz("tablo", "Kodlama kuralı", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
