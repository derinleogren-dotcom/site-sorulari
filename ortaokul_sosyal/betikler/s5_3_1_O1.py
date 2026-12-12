from s5_3_1_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V01", bant={0: "Rehber öğretmen", 1: "Zeynep", 2: "Emre", 3: "Can"})
S.append(OQ("Görselde öğrencilerin bir müzede vitrinlerdeki eserleri incelediği an verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Vitrinlerde sergilenen üç eseri yazınız.", "Çini tabak, vazo (seramik, toprak ya da çini vazo), eski kitap (el yazması). Her biri 1 puan.", 3, "a"),
             ("b", "Bu eserler hangi tür kültürel mirastır? Nedenini açıklayınız.", "Somut kültürel miras (2). Elle tutulur, gözle görülür eserlerdir (2).", 4, "a"),
             ("c", "Müzelerin ortak mirası korumadaki rolünü bir cümleyle açıklayınız.", "Müzeler eserleri güvenli ortamda saklar, korur ve herkesin görüp tanımasını sağlar.", 3, "a")],
            "kolay", "K15", f"gorseller/{T}_01.svg", "görsel", "Somut miras ögeleri müzelerde korunur ve sergilenir.", "", cizim=cz("sahne", "Müze gezisi (V01)")))

G[f"{T}_02"] = vv("V02", bant={0: "Öğretmen", 1: "Elif", 2: "Ali", 3: "Defne"})
S.append(OQ("Görselde öğretmenleriyle tarihî kervansarayı gezen öğrenciler verilmiştir. Gezi sırasında Ali şöyle demiştir:\n\n\"Kervansaray sadece eski bir bina. Artık kimse burada konaklamadığına göre bugün hiçbir önemi yok.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ali'nin görüşüne katılıyor musunuz? Görüşünüzü İKİ gerekçeyle destekleyiniz.", "Katılmam. Gerekçe örnekleri: Kervansaray geçmişteki ticaret ve yolculuk hayatını gösterir; atalarımızın mimarlık becerisini yansıtır; ortak kimliğimizin parçasıdır; turizm yoluyla ekonomiye katkı sağlar; gelecek kuşaklara aktarılmalıdır. Her gerekçe 4 puan.", 8, "a"),
             ("b", "Kervansarayın önemini başkalarına anlatmak için hazırlanabilecek bir ürün öneriniz ve bu ürünü nerede paylaşacağınızı yazınız.", "Örnek: maket, afiş, broşür, video, sunum (2). Paylaşım yeri: okul panosu, okul sitesi, muhtarlık, kütüphane vb. (2).", 4, "b")],
            "orta", "K13", f"gorseller/{T}_02.svg", "görsel", "Tarihî yapılar, işlevini yitirse de ortak mirasın parçası olarak önemlidir.", "", cizim=cz("sahne", "Kervansaray gezisi (V02)")))

G[f"{T}_03"] = vv("V03", isaret=N8, bant={2: "Kervansaray", 3: "Davul zurna müziği", 4: "Kale", 5: "Ebru sanatı", 6: "Çini tabak", 7: "Çay ikramı geleneği", 8: "Cami", 9: "Hat sanatı"})
S.append(OQ("Görselde sekiz kültürel miras ögesi numaralandırılmıştır. Üstteki iki kutu boştur.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Üstteki kutulara \"Somut kültürel miras\" ve \"Somut olmayan kültürel miras\" başlıklarını yazarak numaraları doğru kutuya yerleştiriniz.", "Somut: 1, 3, 5, 7 · Somut olmayan: 2, 4, 6, 8. Her doğru yerleştirme 1 puan.", 8, "a"),
             ("b", "Yaşadığınız ilden her gruba birer örnek yazınız.", "İle uygun her doğru örnek 2 puan (somut: cami, köprü, kale, han vb.; somut olmayan: halk oyunu, yemek, el sanatı, türkü vb.).", 4, "a")],
            "orta", "K3", f"gorseller/{T}_03.svg", "görsel", "Kültürel miras somut ve somut olmayan olarak ikiye ayrılır.", "", cizim=cz("sınıflandırma", "8 miras ögesi (V03)")))

G[f"{T}_04"] = vv("V04", bant={0: "Kale", 1: "Çini tabak", 2: "Davul zurna müziği", 3: "Kilim dokumacılığı", 4: "Kervansaray"})
S.append(OQ("Görselde bir ildeki miras ögelerini gösteren bir şema verilmiştir.\n\nAşağıdaki kurala göre soruları cevaplayınız.\n\nKural: Yapıların yanına Y, eşyaların yanına E, gelenek ve sanatların yanına G harfi yazılacaktır.",
            [("a", "Şemadaki beş ögenin yanına kurala uygun harfi yazınız.", "Kervansaray: Y · Kale: Y · Çini tabak: E · Davul zurna müziği: G · Kilim dokumacılığı: G. Her doğru harf 1 puan.", 5, "a"),
             ("b", "Y ve E ile kodlanan ögeler hangi tür kültürel mirastır? G ile kodlananlar hangi türdür?", "Y ve E: somut kültürel miras (2) · G: somut olmayan kültürel miras (1).", 3, "a"),
             ("c", "Yaşadığınız ilden Y ve G harfleriyle kodlanabilecek birer miras ögesi yazınız.", "İle uygun her öge 2 puan.", 4, "a")],
            "orta", "K9", f"gorseller/{T}_04.svg", "şema", "Miras ögeleri türlerine göre kodlanarak düzenlenebilir.", "", cizim=cz("şema", "Miras şeması (V04)")))

G[f"{T}_05"] = vv("V05", bant={0: "Önce", 1: "Sonra"})
S.append(OQ("Görselde tarihî bir kalenin onarım sırasındaki ve onarımdan sonraki durumu verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "İki görsel arasındaki İKİ farkı yazınız.", "Önce: iskele var, işçi çalışıyor, kale ziyarete kapalı. Sonra: iskele yok, ziyaretçiler geziyor. Her doğru fark 2 puan.", 4, "a"),
             ("b", "Tarihî yapıların aslına uygun onarılmasının (restorasyon) neden önemli olduğunu açıklayınız.", "Yapı yıkılmadan korunur, özgün hâli bozulmaz, gelecek kuşaklara aktarılır.", 4, "a"),
             ("c", "Kalenin ziyaretçilere açılmasının topluma bir yararını yazınız.", "İnsanlar geçmişi tanır, ortak mirasa sahip çıkma bilinci artar, turizm ve ekonomi canlanır vb.", 4, "a")],
            "kolay", "K10", f"gorseller/{T}_05.svg", "görsel", "Restorasyon, somut mirası gelecek kuşaklara aktarmanın yoludur.", "", cizim=cz("önce/sonra", "Kale restorasyonu (V05)")))

G[f"{T}_06"] = vv("V06", bant={0: ["Sultanhanı Kervansarayı", "Selçuklulardan kalmadır.", "Ticaret yollarının", "izlerini taşır.", "Bize geçmişte insanların", "nasıl yolculuk ettiğini", "anlatır."]}, zemin={0})
S.append(OQ("Görselde bir öğrencinin hazırladığı üç bölümlü broşür verilmiştir. Öğrenci yalnızca ilk bölümün metnini yazmıştır; diğer iki bölümde çini tabak ve ebru sanatının resimleri vardır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "İlk bölümü örnek alarak siz de broşürün diğer iki bölümüne çini tabak ve ebru sanatı için birer tanıtım metni yazınız. Her metinde ögenin adı, kısa bir bilgi ve ortak miras açısından önemi bulunmalıdır.", "Her bölüm için: ögenin adı 2, kısa bilgi 2 (örnek: çini desenli tabaklar Kütahya ve İznik'te yapılır; ebru su üzerine serpilen boyalarla yapılır), önem çıkarımı 4 puan (örnek: atalarımızın sanat anlayışını gösterir, kuşaktan kuşağa aktarılır). Öğrencinin yaşadığı ilden başka bir öge için yazdığı uygun metinler de aynı ölçütlerle puanlanır.", 16, "b")],
            "orta", "K18", f"gorseller/{T}_06.svg", "belge", "Ürün, ortak mirasın önemini açıklayan bilgiler içermelidir.", "", cizim=cz("broşür", "Üç bölümlü broşür (V06)")))

G[f"{T}_07"] = vv("V07", bant={0: "Nine", 1: "Elif"})
S.append(OQ("Görselde ninesi Elif'e ebru sanatını öğretmektedir. Elif, öğrendiği ebru sanatını okulunda tanıtmak için üç seçenek düşünmüştür:\n\n• Ebru afişi hazırlamak\n• Ebru yapımını anlatan bir video çekmek\n• Sınıfta ebru atölyesi düzenlemek\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu seçeneklerden birini seçiniz ve seçiminizi İKİ gerekçeyle açıklayınız.", "Herhangi bir seçim kabul edilir. Gerekçe örnekleri: atölyede herkes deneyerek öğrenir; video çok kişiye ulaşır ve tekrar izlenebilir; afiş kalıcıdır ve herkes görür. Seçim 2, her gerekçe 3 puan.", 8, "c"),
             ("b", "Ninenin Elif'e ebru öğretmesinin somut olmayan mirasın yaşatılmasındaki önemini açıklayınız.", "Bilgi ve beceri yeni kuşağa aktarılır; sanat unutulmaz ve yaşamaya devam eder.", 4, "a")],
            "orta", "K4", f"gorseller/{T}_07.svg", "görsel", "Somut olmayan miras öğretilip paylaşıldıkça yaşar.", "", cizim=cz("sahne", "Nine ebru öğretiyor (V07)")))

S.append(OQ("Kerem, ortak mirasla ilgili şöyle demiştir:\n\n\"Somut olmayan miras eşya değildir, o yüzden korunmasına gerek yoktur. Bayramlar, masallar, türküler zaten kendiliğinden yaşar.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kerem'in düşüncesindeki İKİ hatayı yazınız ve açıklayınız.", "1) Somut olmayan miras da korunmalıdır; öğretilmez ve uygulanmazsa unutulur. 2) Gelenekler kendiliğinden yaşamaz; kuşaktan kuşağa aktarılması, kaydedilmesi ve paylaşılması gerekir. Her hata 4 puan.", 8, "a"),
             ("b", "Kerem'in düşüncesini doğru hâle getirerek yeniden yazınız ve somut olmayan mirası korumak için bir yol öneriniz.", "Örnek: \"Somut olmayan miras da korunmalıdır; bayramlar, masallar ve türküler yeni kuşaklara öğretilerek yaşatılır.\" Yol: büyüklerden öğrenmek, kaydetmek, atölye düzenlemek, ürünle tanıtmak vb. Doğru ifade 3, yol 3 puan.", 6, "b")],
            "kolay", "K2", None, "metin", "Somut olmayan miras aktarılarak ve paylaşılarak korunur.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
