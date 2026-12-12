from s7_1_3_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = v07("")
S.append(OQ("Haritada 1 ve 2 numaralı yerler gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1 ve 2 numaralı yerlerin adlarını ve 1 numaralı yerin bulunduğu denizi yazınız.", "1 Kıbrıs Adası (1), 2 Anadolu / Türkiye (1), Akdeniz (2).", 4, "b"),
             ("b", "Haritadan yararlanarak 1 numaralı adanın Türkiye için önemli olmasının İKİ nedenini yazınız.", "Her uygun neden 3 puan: Anadolu'nun güney kıyılarına çok yakın olması; Doğu Akdeniz'de önemli bir konumda bulunması; adada Kıbrıs Türklerinin yaşaması; Türkiye'nin güney kıyılarının güvenliği.", 6, "b"),
             ("c", "Türkiye'nin 1974'te bu adada gerçekleştirdiği harekâtın adını ve amacını yazınız.", "Kıbrıs Barış Harekâtı (2); Kıbrıs Türklerinin can ve mal güvenliğini sağlamak (2).", 4, "b")],
            "orta", "K15", f"gorseller/{T}_01.svg", "harita", "Kıbrıs, konumu ve Türk varlığı nedeniyle millî bir meseledir.", "", cizim=cz("harita", "Kıbrıs (V07)")))

G[f"{T}_02"] = v03()
S.append(OQ("Görselde Ali, Zeynep ve babası deprem bölgesine gıda kolisi getirmiştir. Zeynep babasına şöyle sormuştur:\n\nZeynep: \"Bizim getirdiğimiz tek bir koli ne değiştirir ki?\"\nBabası: \"Herkes böyle düşünseydi hiçbir yardım toplanamazdı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Babasının düşüncesini destekleyen bir gerekçe yazınız.", "Küçük katkılar birleşince büyük bir yardım oluşur; her ailenin bir koli getirmesiyle binlerce koli toplanır (4).", 4, "d"),
             ("b", "Bu ailenin davranışının toplumsal birlikteliğe İKİ etkisini açıklayınız.", "Her uygun etki 3 puan: afetzedelerin yalnız olmadıklarını hissetmesi; insanlar arasında güven ve dayanışma duygusunun güçlenmesi; çocukların yardımlaşmayı öğrenmesi; farklı bölgeler arasında bağın güçlenmesi.", 6, "d")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "Bireysel katkılar toplumsal dayanışmayı oluşturur.", "", cizim=cz("sahne", "Deprem yardımı (V03)")))

G[f"{T}_03"] = v09()
S.append(OQ("Grafikte bir okulun 7. sınıf şubelerinin deprem bölgesine gönderilmek üzere topladığı koli sayıları gösterilmiştir. Okul, en az 20 koli toplayan şubelere teşekkür belgesi verecektir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her şubenin topladığı koli sayısını yazınız ve teşekkür belgesi alacak şubeleri belirleyiniz.", "7-A 18, 7-B 24, 7-C 30, 7-D 12 (dördü doğru 2 puan, üçü doğru 1 puan). Teşekkür belgesi: 7-B ve 7-C (2).", 4, "b"),
             ("b", "7-D şubesinin hedefi 24 koli toplamaktı. Hedefe ulaşmak için kaç koli daha toplaması gerekirdi?", "24 − 12 = 12 koli (2).", 2, "b"),
             ("c", "Bir sonraki kampanyada bütün şubelerin teşekkür belgesi alabilmesi için İKİ öneri yazınız.", "Her uygun öneri 3 puan: şubeler arasında iş birliği yapmak, velilere ve mahalleye duyuru yapmak, ihtiyaç listesini sınıflarda paylaşmak, kampanya süresini uzatmak.", 6, "ç")],
            "orta", "K10", f"gorseller/{T}_03.svg", "grafik", "Veriler okunarak hedefler ve öneriler belirlenir.", "", cizim=cz("sütun grafik", "Koliler (V09)")))

G[f"{T}_04"] = v10("", "")
S.append(OQ("Görselde iki panel verilmiştir. Panellerden biri geçmişte cepheye malzeme taşınmasını, diğeri günümüzde yardım taşınmasını göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi panelin geçmişe ait olduğunu seçiniz ve seçiminizi görseldeki İKİ ayrıntıyla gerekçelendiriniz.\nSeçimim: ______  Gerekçelerim: ______", "1 numaralı panel (2). Her ayrıntı 2 puan: taşıma aracının öküzlerin çektiği kağnı olması; taşınan yükün cephane olması; çevrede şehir ve asfalt yol bulunmaması.", 6, "c"),
             ("b", "İki paneli karşılaştırarak dayanışmada değişen bir yönü ve değişmeyen bir yönü yazınız.", "Değişen (3): taşıma araçları ve yardımın türü (kağnı → kamyon, cephane → gıda kolisi). Değişmeyen (3): toplumun zor zamanda birbirine destek olması.", 6, "c")],
            "orta", "K4", f"gorseller/{T}_04.svg", "resim", "Araçlar değişse de dayanışma tutumu sürer.", "", cizim=cz("2 panel", "Geçmiş ve günümüz (V10)")))

G[f"{T}_05"] = tablo_svg(["Olay", "Yıl", "Toplumun tutumu"], [["Çanakkale Savaşı", "1915", "Farklı bölgelerden gelenler birlikte savaştı."], ["Tekâlif-i Milliye Emirleri", "1921", "Halk malının bir kısmını orduya verdi."], ["Marmara Depremi", "2009", "Gönüllüler arama kurtarmaya katıldı."], ["2021 orman yangınları", "2021", "Halk kağnılarla cepheye cephane taşıdı."]], genis=[290, 100, 480], ust="Selin'in tablosu")
S.append(OQ("Selin, bazı olayları, yıllarını ve Türk toplumunun bu olaylardaki tutumunu tabloya yazmıştır. Ancak tabloda İKİ hata yapmıştır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Tablodaki iki hatayı bulunuz ve doğrusunu yazınız.", "Marmara Depremi'nin yılı 1999 olmalıdır (hatayı bulma 2 + düzeltme 4). 2021 orman yangınlarında toplumun tutumu fidan bağışı, ağaçlandırma ya da söndürme çalışmalarına gönüllü katılım olmalıdır (hatayı bulma 2 + düzeltme 4). Son satırda tutumu koruyup olayı ve yılı \"Kurtuluş Savaşı, 1919-1922\" olarak düzelten öğrenci de tam puan alır.", 12, "b")],
            "orta", "K1", f"gorseller/{T}_05.svg", "tablo", "Olaylar doğru yıl ve tutumla eşleştirilmelidir.", "", cizim=cz("tablo", "Selin'in tablosu", "kod (svg)")))

S.append(OQ("Türk toplumu tarih boyunca savaş, afet ve salgın gibi farklı millî meseleler karşısında birlik göstermiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Gelecekte oluşabilecek, birbirinden farklı türde (ör. afet, salgın, çevre sorunu) ÜÇ millî mesele yazınız ve her biri için Türk toplumunun gösterebileceği bir tutum önerisi yazınız.", "Her satır 4 puan: mesele (1) + uygun tutum önerisi (3). Örnekler: kuraklık · su tasarrufu kampanyalarına katılım; sel felaketi · bağış ve gönüllülük; yeni bir salgın · kurallara uyma ve ihtiyaç sahiplerine destek; büyük bir orman yangını · söndürme ve ağaçlandırmaya destek. Aynı türden üç mesele yazılırsa 2 puan düşülür.", 12, "a")],
            "zor", "K7", None, "metin", "Geçmiş deneyimler gelecekteki tutumlar için yol gösterir.", ""))

G[f"{T}_07"] = kartlar([("MAHALLE YARDIM KOMİTESİ DUYURUSU", "Sel bölgesi için yardım topluyoruz. · İhtiyaç listesi: battaniye, bebek maması, temizlik malzemesi, su. · Teslim yeri: Mahalle muhtarlığı · Teslim saatleri: Hafta içi 09.00-17.00 · Kullanılmış giysi kabul edilmemektedir.", {})], sutun=1, numara=False, baslik="Duyuru")
S.append(OQ("Görselde bir mahalle yardım komitesinin duyurusu verilmiştir. Ayşe, cumartesi günü saat 11.00'de muhtarlığa iki battaniye ve bir torba kullanılmış giysi götürmek istemektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ayşe'nin planındaki İKİ yanlışı duyurudan yararlanarak yazınız.", "Cumartesi günü teslim alınmaz; teslim hafta içidir (3). Kullanılmış giysi kabul edilmemektedir (3).", 6, "b"),
             ("b", "Duyurudaki gibi ihtiyaç listesi hazırlanmasının yardımların etkili olmasına İKİ katkısını açıklayınız.", "İhtiyaç olmayan eşyaların gönderilmesini önler, gerçekten gerekli olanların bölgeye ulaşmasını sağlar, depolama ve dağıtım yükünü azaltır (6; iki ayrı katkı 3+3).", 6, "ç")],
            "kolay", "K8", f"gorseller/{T}_07.svg", "belge", "Yardımlar ihtiyaca göre ve düzenli biçimde yapılmalıdır.", "", cizim=cz("belge", "Duyuru", "kod (svg)")))

S.append(OQ("Aşağıda bir millî mesele için hazırlanmış bir inceleme model olarak verilmiştir.\n\nModel: Mesele: Çanakkale Savaşı · Toplumun tutumu: Farklı bölgelerden gelenler omuz omuza savaştı, halk cepheye yiyecek ve giysi gönderdi. · Birlikteliğe etkisi: Ortak tehlike karşısında birlik duygusu güçlendi.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak İKİ farklı millî mesele için \"Mesele · Toplumun tutumu · Birlikteliğe etkisi\" yazınız. Modeldeki meseleyi kullanmayınız.", "Her inceleme 8 puan: mesele (2), o meseleye uygun tutum (3), toplumsal birlikteliğe etkisi (3). Örnek: Mesele: 2023 depremleri · Tutum: ülkenin her yerinden yardım ve gönüllülük · Etki: afetzedeler yalnız kalmadı, birlik duygusu güçlendi. Modeldeki meseleyi kullanan inceleme puan almaz; setin diğer maddelerinde geçen meseleler kabul edilir.", 16, "d")],
            "zor", "K18", None, "metin", "Tutumlar toplumsal birliktelik açısından değerlendirilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
