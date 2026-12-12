from s6_2_3_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V02", isaret=N(5), bant={0: ""})
S.append(OQ("Haritada Ankara'dan Türk devletlerinin başkentlerine yapılan doğrudan uçuşlar çizgilerle gösterilmiş, başkentler numaralandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "2 numaralı başkentin adını ve hangi ülkenin başkenti olduğunu yazınız.", "Astana (Nur-Sultan da kabul edilir) (1), Kazakistan (1).", 2, "a"),
             ("b", "4 numaralı başkent hangi ülkenin başkentidir?", "Özbekistan (Taşkent) (2).", 2, "a"),
             ("c", "Bu doğrudan uçuşların Türkiye'nin Türk dünyasıyla kültürel iş birliklerine İKİ katkısını yazınız.", "Her doğru katkı 4 puan (katkı 2 + iş birliğiyle ilişkilendirme 2). Örnek: öğrenci değişimini (Büyük Öğrenci Projesi, Türkiye Bursları) kolaylaştırır; sanatçıların konser, sergi ve festivallere katılmasını kolaylaştırır; karşılıklı turizmi ve halkların tanışmasını artırır.", 8, "b")],
            "kolay", "K5", f"gorseller/{T}_01.svg", "harita", "Ulaşım olanakları kültürel iş birliklerini kolaylaştırır.", "", cizim=cz("harita", "Uçuş yayları (V02)")))

G[f"{T}_02"] = vv("V10", bant={0: "Türkiye", 1: "Azerbaycan"})
S.append(OQ("Şemada sol daire yalnızca Türkiye'de, sağ daire yalnızca Azerbaycan'da görülen kültür unsurlarını; kesişim bölgesi ise iki ülkede ortak olan unsurları (davul-zurna, halı, çay) göstermektedir.\n\nBilgi: Karagöz Türkiye'ye özgü bir gölge oyunudur. Mugam Azerbaycan'a özgü bir müzik türüdür.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "\"Karagöz\" ve \"Mugam\" sözcüklerini doğru dairedeki boş kutulardan birine yazınız. (Diğer kutular boş kalabilir.)", "Karagöz sol (Türkiye) dairesinde (1), Mugam sağ (Azerbaycan) dairesinde (1).", 2, "b"),
             ("b", "Kesişim bölgesindeki unsurlardan birini daire içine alınız ve adını yazınız. Bu unsurun iki ülkede de bulunmasının nedenini açıklayınız.", "Unsurun adı (1). Neden (5): iki halkın ortak geçmişi, ortak dil ve kökeni; Türk dünyasının ortak kültür mirası.", 6, "a"),
             ("c", "Kesişim bölgesine eklenebilecek bir kültür unsuru daha yazınız.", "Unsur (2) + iki ülkede de bulunduğunu gösteren kısa açıklama (2). Örnek: Nevruz (iki ülkede de ilkbaharda kutlanır), Dede Korkut hikâyeleri, kilim, ortak kelimeler.", 4, "a")],
            "orta", "K15", f"gorseller/{T}_02.svg", "şema", "Ortak geçmiş, Türk dünyasında ortak kültür unsurları oluşturmuştur.", "", cizim=cz("Venn şeması", "Türkiye–Azerbaycan (V10)")))

G[f"{T}_03"] = tablo_svg(["Çalışma", "Başlangıç yılı", "Alanı"], [["Büyük Öğrenci Projesi", "1992", "Eğitim"], ["TÜRKSOY", "2009", "Kültür ve sanat"], ["TRT Avaz", "2009", "Eğitim"], ["Dede Korkut mirasının UNESCO listesine alınması", "2018", "Kültür ve sanat"]], genis=[440, 240, 300], ust="Kaan'ın tablosu")
S.append(OQ("Kaan, Türkiye'nin Türk dünyasıyla yaptığı bazı iş birliklerini bir tabloda göstermiştir. Tabloda iki hata vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tablodaki iki hatayı bulunuz ve her birinin doğrusunu yazınız.", "TÜRKSOY'un kuruluş yılı 2009 değil 1993'tür (4). TRT Avaz'ın alanı eğitim değil yayındır (4).", 8, "a"),
             ("b", "Tablodaki iş birliklerinden en yeni olanı hangisidir?", "Dede Korkut mirasının UNESCO listesine alınması (2018) (2).", 2, "a")],
            "orta", "K1", f"gorseller/{T}_03.svg", "tablo", "İş birlikleri kuruluş yılları ve alanlarıyla birlikte doğru aktarılmalıdır.", "", cizim=cz("hatalı tablo", "İş birlikleri", "kod (svg)")))

G[f"{T}_04"] = vv("V05")
S.append(OQ("Görselde Türk devletlerini temsil eden renkli bayrakçıkların bulunduğu bir masanın çevresinde temsilciler bir araya gelmiştir.\n\nEce: \"Bu toplantı gibi ortak çalışmalar, Türk devletleri arasındaki kültürel bağları güçlendirir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ece'nin yorumunu destekleyen İKİ iş birliği örneği yazınız.", "Her doğru örnek 3 puan: TÜRKSOY'un etkinlikleri, Türk Dünyası Kültür Başkenti, Büyük Öğrenci Projesi, TRT Avaz, Dede Korkut ortak UNESCO başvurusu, ortak kitaplar.", 6, "a"),
             ("b", "Ece'nin yorumunu anlamını değiştirmeden kendi cümlenizle yeniden yazınız.", "Örnek: \"Türk devletlerinin birlikte yaptığı çalışmalar, aralarındaki kültür bağlarını kuvvetlendirir.\" Anlam korunmuş (4), kendi sözcükleriyle yazılmış (2). Anlamı daraltan ya da abartan cümle (\"bütün sorunları çözer\" gibi) 0.", 6, "c")],
            "orta", "K13", f"gorseller/{T}_04.svg", "resim", "Ortak çalışmalar kültürel bağları güçlendirir.", "", cizim=cz("sahne", "Toplantı (V05)")))

S.append(OQ("Okulunuzda Türk Dünyası Haftası düzenlenecektir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu hafta için ÜÇ etkinlik önerisi yazınız. Her önerinin hangi iş birliği alanına (eğitim, kültür ve sanat, yayın) girdiğini belirtiniz.", "Her öneri 2, doğru alan 1 puan; bir öneri birden çok alana uygunsa gerekçeli her alan kabul edilir. Örnek: Türk dünyası masalları okuma saati (kültür ve sanat), Türk devletlerinden bir okulla çevrim içi ders (eğitim), okul radyosunda Türk dünyası müzikleri programı (yayın).", 9, "b"),
             ("b", "Önerilerinizden birinin Türk dünyasıyla bağlara katkısını bir cümleyle yazınız.", "Öneriyle ilişkili, ortak kültürü tanıma ya da dostluğu güçlendirme vurgusu (3).", 3, "b"),
             ("c", "Önerilerinizden birini okul panosu için tek cümlelik bir duyuruya dönüştürünüz.", "Öneriyle tutarlı (2), duyuru biçiminde: ne, ne zaman ya da nerede bilgisi içeren kısa cümle (2).", 4, "b")],
            "orta", "K7", None, "metin", "Kültürel iş birlikleri okul düzeyinde etkinliklerle yaşatılabilir.", ""))

G[f"{T}_06"] = vv("V12", bant={0: "Fikir", 1: "Ortak kurul", 2: "Ortak ürün", 3: "Paylaşım"})
S.append(OQ("Görseldeki akış şemasında bir kültürel iş birliğinin aşamaları gösterilmiştir.\n\nTürk devletleri birlikte bir çizgi film hazırlamak istemektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görseldeki şemayı model alarak bu çizgi film projesi için dört kutulu bir akış şeması çiziniz. Her kutuya o aşamada yapılacak işi yazınız.", "Okla bağlı dört kutu (2). Her doğru aşama 1,5 puan: fikir (ortak çizgi film fikri), ortak kurul (ülkelerden çizer ve yazarlar), ortak ürün (çizgi filmin hazırlanması), paylaşım (televizyonda yayımlanması). Modele uygun sırada, çizgi filme özgü, mantıklı dört aşama (konu seçimi → senaryo → çizim ve seslendirme → yayın gibi) da kabul edilir.", 8, "b"),
             ("b", "Paylaşım aşaması yapılmasaydı proje amacına ulaşır mıydı? Nedeniyle yazınız.", "Ulaşmazdı (1); çizgi film izleyiciye ulaşmaz, halklar ortak ürünü göremez ve birbirini tanıyamazdı (3).", 4, "b")],
            "orta", "K14", f"gorseller/{T}_06.svg", "şema", "Bir iş birliği fikir, ortak kurul, ortak ürün ve paylaşım aşamalarıyla ilerler.", "", cizim=cz("akış", "Aşamalar (V12)")))

G[f"{T}_07"] = tablo_svg(["No", "İş birliği", "Kod"], [["1", "Burslu öğrenci programı", ""], ["2", "Ortak televizyon kanalı", ""], ["3", "Ortak tiyatro festivali", ""], ["4", "Öğretmen değişim programı", ""], ["5", "Türk dünyası haber sitesi", ""], ["6", "Ressamların ortak sergisi", ""]], genis=[90, 600, 160], ust="Kodlama tablosu")
S.append(OQ("Tabloda Türkiye'nin Türk dünyasıyla yaptığı bazı iş birlikleri verilmiştir.\n\nKural: Eğitim alanındaki iş birlikleri E, yayın alanındakiler Y, kültür ve sanat alanındakiler K ile kodlanacaktır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kurala göre tablodaki Kod sütununu doldurunuz.", "1 E, 2 Y, 3 K, 4 E, 5 Y, 6 K. Her doğru kod 1,5 puan.", 9, "b"),
             ("b", "Tabloya Y koduyla kodlanacak yeni bir iş birliği örneği ekleyiniz.", "Örnek: ortak haber programı, ortak belgesel, Türk dünyası dergisi, ortak radyo yayını (3). Gerekçeyle yayın alanına bağlanan her uygun örnek kabul edilir.", 3, "b")],
            "kolay", "K9", f"gorseller/{T}_07.svg", "tablo", "İş birlikleri alanlarına göre sınıflandırılabilir.", "", cizim=cz("tablo", "Kodlama", "kod (svg)")))

S.append(OQ("Sınıfınız Türk dünyasıyla ilgili bir proje seçecektir. İki öneri vardır; bunlardan istediğinizi seçebilirsiniz:\n\n1. öneri: Türk devletlerindeki okullardan öğrencilerle mektup arkadaşlığı\n2. öneri: Türk dünyası yemeklerinin tanıtıldığı bir okul şenliği\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim öneri: ________\nBu önerinin tanıtacağı ortak kültür unsuru: ________\nÖnerinin girdiği iş birliği alanı: ________\nGerekçem: ________", "Seçim puanlanmaz. Ortak kültür unsuru (3): 1. öneri için ortak dil ve kelimeler, Nevruz, ortak masallar; 2. öneri için ortak yemekler, çay ikramı. İş birliği alanı (3): mektup arkadaşlığı eğitim ya da kültür ve sanat; yemek şenliği kültür ve sanat. Gerekçe (8): somut bir örnek verme (3), halkların birbirini tanımasına katkıyı belirtme (3), örnekle katkıyı ilişkilendirme (2).", 14, "b")],
            "orta", "K4", None, "metin", "Kültürel iş birlikleri halkların birbirini tanımasını sağlar.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
