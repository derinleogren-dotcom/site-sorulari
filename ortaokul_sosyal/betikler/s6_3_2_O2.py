from s6_3_2_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V01", isaret=N(9), bant={0: ""})
S.append(OQ("Haritada VII-XIII. yüzyıllar arasında İslam medeniyetinin önemli ilim ve kültür merkezlerinden bazıları numaralarla gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritada Avrupa kıtasında bulunan ilim merkezinin numarasını ve adını yazınız. Bu merkezin Avrupa için neden önemli olduğunu açıklayınız.", "6 (1), Kurtuba / Endülüs (1). Önemi (4): Endülüs'teki Arapça bilim ve felsefe eserleri (Tuleytula'da) Latinceye çevrilerek Avrupa'ya aktarılmış; zengin kütüphaneleriyle bilginin Avrupa'ya ulaşmasında köprü olmuştur.", 6, "a"),
             ("b", "Haritadaki merkezlerin Endülüs'ten Orta Asya'ya kadar geniş bir alana yayılmasından nasıl bir çıkarım yapılabilir?", "Uygun çıkarım (4) ve haritaya dayalı gerekçe (2). Örnek: İslam medeniyeti farklı bölgelerdeki toplumların bilgisini bir araya getirmiştir; bilgi ve kitaplar bu merkezler arasında dolaşmıştır.", 6, "c")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "İlim merkezleri bilginin geniş bir alana yayılmasını sağlamıştır.", "", cizim=cz("harita", "İlim merkezleri (V01)")))

G[f"{T}_02"] = vv("V05", isaret=N(6), bant={0: "Cami", 1: "Kervansaray", 2: "Medrese", 3: "Şadırvan", 4: "Mihrap", 5: "Minber"})
S.append(OQ("Kartlarda İslam mimarisine ait bazı yapılar ve yapı bölümleri numaralarla ve adlarıyla gösterilmiştir.\n\nKural: Ağırlıklı olarak ibadetle ilgili olanlar İ, eğitimle ilgili olanlar E, ticaret ve yolculukla ilgili olanlar T ile kodlanacaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her kartın numarasının yanına kurala uygun kodu yazınız.", "1 İ (cami), 2 T (kervansaray), 3 E (medrese), 4 İ (şadırvan), 5 İ (mihrap), 6 İ (minber). İ kodları 1'er, E ve T kodları 2'şer puan.", 8, "b"),
             ("b", "E ve T koduyla işaretlediğiniz yapıların toplum yaşamına birer katkısını yazınız.", "Medrese: düzenli eğitim, bilgin yetiştirme (2). Kervansaray: ticaretin ve yolculuğun güvenle sürmesi (2).", 4, "c")],
            "orta", "K9", f"gorseller/{T}_02.svg", "kart", "Mimari yapılar toplumun farklı ihtiyaçlarına hizmet etmiştir.", "", cizim=cz("kartlar", "Mimari (V05)")))

G[f"{T}_03"] = vv("V07", bant={0: "1. vitrin", 1: "2. vitrin", 2: "3. vitrin"})
S.append(OQ("Görselde iki öğrenci müzede İslam medeniyetine ait eserleri incelemektedir: 1. vitrinde çini tabak, 2. vitrinde el yazması kitap, 3. vitrinde usturlap vardır.\n\nZeynep: \"Bu müzedeki eserler, İslam medeniyetinin hem bilime hem de sanata katkı sağladığını gösteriyor.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Zeynep'in yorumunu 1. ve 3. vitrindeki eserlerden kanıtlarla destekleyiniz. Her alan için bir kanıt yazınız.", "Bilim: usturlap gökyüzü gözleminde, zaman ve yön belirlemede kullanılan bir bilim aracıdır (4). Sanat: çini tabak desenleriyle bir sanat eseridir (4).", 8, "b"),
             ("b", "2. vitrindeki el yazması kitabın hangi alanlarla ilişkilendirilebileceğini İKİ alan yazarak açıklayınız.", "Her alan 2 puan: eğitim (bilgi aktarımı, ders kitabı), bilim (içeriği), sanat (hat ve tezhip). Gerekçesiz alan 1 puan.", 4, "b")],
            "orta", "K13", f"gorseller/{T}_03.svg", "resim", "Bir eser birden çok alanla ilişkilendirilebilir.", "", cizim=cz("sahne", "Müze (V07)")))

G[f"{T}_04"] = vv("V12", isaret={0: "4", 1: "1", 2: "5", 3: "2", 4: "6", 5: "3"}, bant={0: ""})
S.append(OQ("Haritada kırmızı kesik çizgi kâğıt üretiminin yolunu, mavi ok ise bir adadan İtalya'ya bilgi aktarımını göstermektedir. Kâğıt üretimi İslam dünyasında Semerkant'ta başlamış, Paris'e kadar uzanmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kırmızı kesik çizgiyi izleyerek kâğıdın geçtiği şehirlerin numaralarını Semerkant'tan Paris'e doğru sırasıyla yazınız. Bu yolun geçtiği bölgeleri belirtiniz.", "Numaralar: 4 → 1 → 5 → 2 → 6 (3 puan; her yanlış yer 1 puan düşürür). Bölgeler: Orta Asya, Irak (Bağdat), Mısır, Endülüs/İspanya, Avrupa (3 puan). Şehir adlarını doğru sırayla yazan da kabul edilir (Semerkant, Bağdat, Kahire, Kurtuba/Endülüs, Paris).", 6, "a"),
             ("b", "Kâğıdın Avrupa'ya ulaşmasının bilginin yayılmasına İKİ etkisini yazınız.", "Her etki 4 puan: kitaplar ucuzladı ve çoğaldı; daha çok kişi okuyup yazabildi; okullarda ve üniversitelerde kitap kullanımı arttı; çevrilen bilim eserleri daha kolay çoğaltıldı.", 8, "c")],
            "orta", "K16", f"gorseller/{T}_04.svg", "harita", "Kâğıt bilginin yayılmasını hızlandırmıştır.", "", cizim=cz("harita", "Kâğıdın yolu (V12)")))

G[f"{T}_05"] = balonlar([("Mehmet", "Beytülhikme'de yalnızca Arapça kitaplar okunurdu. Başka dillerdeki eserlerle hiç ilgilenilmezdi.", dict(kiz=False, giysi=PAL[2], sac=1))])
S.append(OQ("Görselde Mehmet'in Beytülhikme hakkında söyledikleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Mehmet'in bilgisindeki yanlışı açıklayınız ve doğrusunu yazınız.", "Beytülhikme bir çeviri merkezidir (2); Yunanca, Süryanice, Farsça, Hintçe (Sanskritçe) gibi dillerdeki eserler Arapçaya çevrilip incelenmiştir (4). Dillerden herhangi ikisini anan cevap tam puan alır.", 6, "a"),
             ("b", "Beytülhikme'deki çalışmaların insanlığın ortak mirasına katkısını açıklayınız.", "Eski bilgiler korunmuş (2), geliştirilmiş (2) ve sonraki yüzyıllarda başka toplumlara (Avrupa'ya) aktarılmıştır (2).", 6, "c")],
            "orta", "K2", f"gorseller/{T}_05.svg", "konuşma", "Çeviri faaliyetleri farklı medeniyetlerin bilgisini bir araya getirmiştir.", "", cizim=cz("konuşma balonu", "Mehmet'in hatası", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["Bilgin", "Yaşadığı yüzyıl", "Alan", "Katkı"], [["", "", "", ""], ["", "", "", ""], ["", "", "", ""]], genis=[200, 220, 220, 340], ust="Bilginler tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz:\n\n\"IX. yüzyılda yaşayan Harezmi, cebiri ayrı bir dal olarak ortaya koymuştur. X-XI. yüzyıllarda yaşayan İbn Sina, El-Kanun fi't-Tıb adlı eseriyle hastalıkların tedavisinde yüzyıllarca kaynak olmuştur. Aynı dönemde yaşayan Biruni ise gök cisimlerini incelemiş, Dünya'nın büyüklüğünü hesaplamıştır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Metindeki bilgileri görseldeki tabloya yerleştiriniz. \"Alan\" sütununu bilginin katkısına bakarak siz belirleyiniz.", "Harezmi – IX – Matematik – Cebir; İbn Sina – X-XI – Tıp – El-Kanun fi't-Tıb; Biruni – X-XI – Astronomi, coğrafya – Dünya'nın büyüklüğünü hesaplama. Her doğru satır 3 puan (her eksik ya da yanlış hücre 1 puan düşürür; satır puanı 0'ın altına inmez). Biruni için astronomi ya da coğrafya kabul edilir.", 9, "a"),
             ("b", "Tablodan yola çıkarak İslam medeniyetinde bilimle ilgili bir çıkarım yazınız.", "Uygun çıkarım (5). Örnek: İslam medeniyetinde bilim birçok farklı dalda gelişmiştir; bilginler farklı yüzyıllarda çalışmalarını sürdürmüştür.", 5, "c")],
            "orta", "K3", f"gorseller/{T}_06.svg", "tablo", "Metindeki bilgiler tabloya dönüştürülerek düzenlenir.", "", cizim=cz("boş tablo", "Bilginler", "kod (svg)")))

G[f"{T}_07"] = tablo_svg(["Müze bilgi kartı"], [["Yapı: Nureddin Zengi Darüşşifası"], ["Yer: Şam (Suriye)"], ["Yapım yılı: 1154"], ["Görevi: Hastaların tedavisi ve hekim yetiştirme"], ["Bugünkü durumu: Tıp ve bilim tarihi müzesi"]], genis=[760])
S.append(OQ("Görselde Şam'daki tarihî bir yapının bilgi kartı verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu yapı hangi alanlarla ilişkilendirilir? İKİ alan yazıp karttan birer kanıt gösteriniz.", "Her alan ve kanıtı 3 puan: tıp/bilim (hastaların tedavisi), eğitim (hekim yetiştirme), mimari (kökteki \"tarihî yapı\" ifadesi kanıt sayılır).", 6, "b"),
             ("b", "Yapının bugün müze olarak kullanılmasından ortak miras ile ilgili nasıl bir çıkarım yapılabilir?", "Uygun çıkarım (6). Örnek: Geçmişteki katkılar korunarak günümüz insanlarına tanıtılmaktadır; bu yapı yalnızca bir toplumun değil insanlığın ortak mirası olarak görülmektedir.", 6, "c")],
            "orta", "K8", f"gorseller/{T}_07.svg", "belge", "Tarihî yapılar ortak mirasın somut örnekleridir.", "", cizim=cz("belge", "Müze kartı", "kod (svg)")))

S.append(OQ("İslam medeniyetinde vakıflar aracılığıyla pek çok kurum kurulmuştur.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Vakıflar aracılığıyla kurulan ÜÇ farklı kurum ya da yapıyı (medrese, kervansaray ve darüşşifa dışında) yazınız. Her birinin hangi alanla ilişkili olduğunu ve topluma sağladığı yararı belirtiniz.", "Her kurum 4 puan: kurum (1), alan (1), yarar (2). Örnek: kütüphane – eğitim – kitaplara ücretsiz ulaşım; imaret – kültür/toplum hizmeti – yoksullara yemek; çeşme, sebil – kültür/mimari – suya ulaşım; köprü – mimari – ulaşım; mektep – eğitim – çocukların okuması.", 12, "b")],
            "orta", "K7", None, "metin", "Vakıflar toplumun ortak ihtiyaçlarını karşılamıştır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
