from s7_3_1_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = v01()
S.append(OQ("Haritada Osmanlı Devleti'nin topraklarının genişleme aşamaları renklerle temsilî olarak gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritayı inceleyerek her dönemde Osmanlı topraklarına katılan bölgeleri yazınız.", "1. dönem: Anadolu (ve Trakya) (2). 2. dönem: Balkanlar / Rumeli (2). 3. dönem: Macaristan ile Mısır, Suriye ve Irak çevresi (Arap toprakları) (2).", 6, "c"),
             ("b", "Haritadan yola çıkarak Osmanlı Devleti'nin genişleme yönleriyle ilgili bir çıkarım yazınız.", "Uygun çıkarım (4): Osmanlı Devleti Anadolu'dan başlayarak hem batıya (Avrupa) hem de güneye ve doğuya (Asya ve Afrika) doğru genişlemiş, üç kıtada toprak sahibi olmuştur. Yalnızca tek yön belirtilirse 2 puan.", 4, "d"),
             ("c", "Haritayla ilgili merak ettiğiniz bir konuyu araştırma sorusu biçiminde yazınız.", "Haritayla ilgili, cevabı kaynaklarda aranabilecek uygun soru (4). Örnek: \"Osmanlı Devleti Balkanlarda nasıl bu kadar hızlı genişleyebildi?\" \"Osmanlı, Arap topraklarını hangi seferle ve neden aldı?\" Haritayla ilgisiz ya da evet-hayır cevaplı basit soru 2 puan.", 4, "a")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Osmanlı Devleti üç kıtaya yayılan bir cihan devleti olmuştur.", "", cizim=cz("harita", "Genişleme (V01)")))

G[f"{T}_02"] = v02()
S.append(OQ("İstanbul kuşatması sırasında Bizans, Haliç'in girişini büyük bir zincirle kapatmıştı. Görselde Osmanlı gemilerinin kütükler ve kızaklar üzerinde karadan yürütülerek Haliç'e indirilmesi temsilî olarak gösterilmiştir. Bir öğrenci şöyle demiştir:\n\nKaan: \"Gemilerin karadan yürütülmesi, Osmanlıların fethi iyi planladığını gösterir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kaan'ın yorumunu destekleyen bir gerekçe yazınız.", "Uygun gerekçe (6): Gemileri karadan taşımak için yol hazırlanması, kütüklerin yağlanması, çok sayıda insan ve hayvanın görevlendirilmesi gerekir; bu, önceden düşünülmüş bir plan olduğunu gösterir. Ayrıca zincir engeli aşılarak Bizans'ın beklemediği bir yerden saldırı yapılmıştır. Planla bağ kurulmadan yalnızca 'zekice bir fikir' yazılırsa 3 puan.", 6, "d"),
             ("b", "Bu olayla ilgili bilgi toplamak için başvurabileceğiniz İKİ kaynak türü yazınız.", "Her uygun kaynak 2 puan: fetih dönemini anlatan tarih eserleri (kroniklerin günümüz baskıları), tarih kitapları, müzelerdeki belgeler ve haritalar, akademik makaleler, Panorama 1453 Tarih Müzesi gibi müzeler.", 4, "c")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "İstanbul'un fethi planlı ve yaratıcı askerî yöntemlerle gerçekleşmiştir.", "", cizim=cz("sahne", "Gemilerin karadan yürütülmesi (V02)")))

G[f"{T}_03"] = v06()
S.append(OQ("Haritada İpek yolu ve Baharat yolunun Osmanlı topraklarından geçen bölümleri ile yollar üzerindeki kervansaraylar gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritada kervansarayları gösteren simgelerden birini daire içine alınız ve kervansarayların ticaret yollarındaki işlevini yazınız.", "Doğru simge işaretlenmiş (2). İşlev (4): tüccarların, yolcuların ve hayvanların güvenle konaklaması, malların korunması, yolculuğun güvenli ve düzenli sürmesi.", 6, "c"),
             ("b", "Bu ticaret yollarının Osmanlı denetiminde olmasının İKİ ekonomik sonucunu yazınız.", "Her uygun sonuç 3 puan: gümrük vergileriyle devlet gelirlerinin artması; Bursa, Halep gibi şehirlerin ticaret merkezi olması; esnaf ve zanaatkârın ürünlerini satabilmesi; yeni iş imkânları; kervansaray, han ve bedesten gibi yapıların yaygınlaşması.", 6, "d")],
            "orta", "K15", f"gorseller/{T}_03.svg", "harita", "Ticaret yollarının denetimi devlete ekonomik güç sağlar.", "", cizim=cz("harita", "Ticaret yolları (V06)")))

G[f"{T}_04"] = v12()
S.append(OQ("Görselde Defne ve Emre, Osmanlı Devleti'nin ticaret politikasını araştırmak için kütüphanede çalışmaktadır. Masada eski bir belge rulosu, eski bir harita rulosu ve bir sikke bulunmaktadır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Masadaki kaynaklardan birini seçiniz ve bu kaynağı ticaret politikasını araştırmak için nasıl kullanacağınızı açıklayınız.\nSeçimim: ______  Açıklamam: ______", "Seçim (1) ve uygun açıklama (5). Belge: ticaretle ilgili kurallar, vergiler, tüccarlara verilen izinler öğrenilir. Harita: ticaret yollarının ve ticaret şehirlerinin yerleri belirlenir. Sikke: dönemin parası, kullanılan madenler ve ticarette kullanılan para hakkında bilgi edinilir. Açıklama yoksa seçime puan verilmez.", 6, "c"),
             ("b", "Seçtiğiniz kaynaktaki bilgilerin doğru olup olmadığını nasıl kontrol edeceğinizi İKİ adımla yazınız.", "Her uygun adım 3 puan: kaynağın hangi döneme ait olduğunu ve kim tarafından hazırlandığını araştırmak; bilgileri başka güvenilir kaynaklarla karşılaştırmak; bir uzmana, öğretmene ya da müze görevlisine danışmak; kaynağın orijinal olup olmadığını öğrenmek.", 6, "ç")],
            "orta", "K4", f"gorseller/{T}_04.svg", "resim", "Kaynaklar seçilir, kullanılır ve doğruluğu değerlendirilir.", "", cizim=cz("sahne", "Kütüphane (V12)")))

G[f"{T}_05"] = tablo_svg(["Olay", "Yıl", "İlgili politika"], [["İstanbul'un fethi", "1453", "Askerî ve fetih politikası"], ["Bursa'nın fethi", "1326", "Fetih politikası"], ["Mısır seferi", "1526", "Ticaret yollarını denetleme"], ["Preveze Deniz Savaşı", "1538", "İskân politikası"]], genis=[300, 120, 380], ust="Kerem'in tablosu")
S.append(OQ("Kerem, Osmanlı tarihine ait bazı olayları, yıllarını ve ilgili politikaları tabloya yazmıştır. Ancak tabloda İKİ yanlış bilgi vardır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Tablodaki iki yanlış bilgiyi bulunuz ve doğrusunu yazınız.", "Mısır seferinin yılı yanlıştır; doğrusu 1516-1517 (bulma 3 + düzeltme 3). Preveze Deniz Savaşı'nın ilgili politikası yanlıştır; doğrusu deniz (donanma) politikası (bulma 3 + düzeltme 3). Yalnızca 1517 ya da 1516 yazılması da kabul edilir. Doğru satırlar yanlış gösterilirse her biri için 2 puan düşülür; puan 0'ın altına düşmez.", 12, "ç")],
            "orta", "K1", f"gorseller/{T}_05.svg", "tablo", "Toplanan bilgilerin doğruluğu değerlendirilir.", "", cizim=cz("tablo", "Kerem'in tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Model", "Kaynak: \"Osmanlı Devleti Rumeli'ye Türkmen aileleri yerleştirdi.\" → Araştırma sorusu: \"Bu ailelerin yerleştirilmesi fethedilen toprakların korunmasına nasıl katkı sağladı?\"", {}), ("1. kaynak", "\"Tımar sisteminde sipahiler, köylülerden topladıkları vergiyle atlı asker yetiştirirdi.\"", {}), ("2. kaynak", "\"Osmanlı Devleti fethettiği yerlerde halkın inanç ve geleneklerine saygı gösterirdi.\"", {})], sutun=1, numara=False, baslik="Kaynaklar ve model")
S.append(OQ("Görselde bir kaynaktan yola çıkılarak yazılmış bir araştırma sorusu model olarak verilmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak 1. kaynak ve 2. kaynak için birer araştırma sorusu yazınız.", "Her soru 6 puan: kaynaktaki bilgiye dayanması (3), cevabı kaynaklarda araştırılabilecek, neden-sonuç ya da katkı soran bir soru olması (3). Örnek 1: \"Tımar sistemi Osmanlı ordusunun güçlenmesine nasıl katkı sağladı?\" Örnek 2: \"Halkın inancına saygı gösterilmesi fethedilen yerlerde isyanları nasıl etkiledi?\" Kaynaktaki bilgiyi soru biçiminde tekrar eden basit soru (\"Sipahiler asker yetiştirir miydi?\") 2 puan alır.", 12, "b")],
            "zor", "K18", f"gorseller/{T}_06.svg", "kart", "Kaynaklara dayanarak araştırma soruları sorulur.", "", cizim=cz("kartlar", "Model ve kaynaklar", "kod (svg)")))

G[f"{T}_07"] = balonlar([("Selin", "Bir internet sitesinde \"Osmanlılar İstanbul'u 1071 yılında fethetti\" yazıyordu. İnternette yazdığına göre bu bilgi kesinlikle doğrudur.", dict(kiz=True, giysi=PAL[1], sac=0))])
S.append(OQ("Görselde Selin'in araştırma sırasında söylediği söz verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Selin'in düşüncesindeki hatayı açıklayınız.", "Uygun açıklama (4): İnternetteki her bilgi doğru değildir; bilginin kaynağı ve doğruluğu kontrol edilmelidir. Ayrıca bilgi yanlıştır: İstanbul 1453'te fethedilmiştir (1071 Malazgirt Savaşı'nın yılıdır). Yalnızca tarihin yanlış olduğu yazılırsa 2 puan.", 4, "ç"),
             ("b", "Selin'in bu bilginin doğruluğunu kontrol etmek için yapabileceği İKİ şeyi yazınız.", "Her uygun adım 3 puan: ders kitabına ve güvenilir tarih kitaplarına bakmak; bilgiyi birden fazla güvenilir kaynakla karşılaştırmak; sitenin kime ait olduğunu ve güvenilir olup olmadığını araştırmak; öğretmenine danışmak.", 6, "ç")],
            "kolay", "K2", f"gorseller/{T}_07.svg", "konuşma", "Bilgilerin doğruluğu güvenilir kaynaklarla kontrol edilir.", "", cizim=cz("konuşma balonu", "Selin'in sözü", "kod (svg)")))

S.append(OQ("Osmanlı Devleti, uyguladığı politikalarla küçük bir beylikten üç kıtaya yayılan bir cihan devleti hâline gelmiştir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan ÜÇ politikayı yazınız ve her birinin devlete bir katkısını açıklayınız.", "Her politika 6 puan: politika adı (2) + uygun katkı (4). İskân: fethedilen yerlerde Türk nüfusu artırıldı, topraklar kalıcı hâle geldi. İstimalet: halkın gönlü kazanıldı, isyanlar azaldı. Tımar: hazineye yük olmadan büyük atlı asker gücü elde edildi, tarım sürdü. Ticaret yollarını denetleme: gümrük gelirleri arttı. Donanma ve deniz politikası: Akdeniz'de üstünlük sağlandı. Lonca düzeni: üretimde kalite ve düzen sağlandı. Aynı politika iki kez yazılırsa bir kez puanlanır.", 18, "d")],
            "orta", "K7", None, "metin", "Birbirini tamamlayan politikalar Osmanlı'yı cihan devleti yapmıştır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
