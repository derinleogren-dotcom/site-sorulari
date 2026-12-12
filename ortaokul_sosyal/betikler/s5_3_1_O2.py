from s5_3_1_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V08", bant={0: "= 2 öğrenci"})
S.append(OQ("Resimli grafikte iki sınıftaki öğrencilerin ortak miras projesinde tanıttıkları ögeler verilmiştir. Her öğrenci yalnızca bir öge tanıtmıştır. Satırlar yukarıdan aşağıya kervansaray, kale, çini tabak ve ebru sanatını göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her ögeyi tanıtan öğrenci sayısını yazınız.\n\nKervansaray: ___  Kale: ___  Çini tabak: ___  Ebru sanatı: ___", "Kervansaray 12 · Kale 8 · Çini tabak 7 · Ebru 10. Her doğru cevap 2 puan.", 8, "a"),
             ("b", "Projeye katılan toplam öğrenci sayısını işlemle bulunuz.", "12 + 8 + 7 + 10 = 37. İşlem 1, sonuç 1 puan.", 2, "a"),
             ("c", "Grafikteki yapıları tanıtan öğrencilerin toplam sayısı kaçtır?", "Kervansaray ve kale: 12 + 8 = 20.", 2, "a")],
            "orta", "K10", f"gorseller/{T}_01.svg", "grafik", "Resimli grafikte simge sayısı anahtardaki değerle çarpılır.", "", cizim=cz("resimli grafik", "V08")))

G[f"{T}_02"] = vv("V09", bant={0: "Zeynep", 1: "Emre", 2: "Baba", 3: "Anne", 4: "Ece"})
S.append(OQ("Görselde öğrencilerin ilindeki miras ögelerini tanıtan posterlerini velilere sunduğu okul sergisi verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde öğrencilerin ürünlerini paylaştığını gösteren İKİ öge yazınız.", "Duvardaki posterler, posterleri anlatan Zeynep, sergiyi gezen veliler. Her doğru öge 2 puan.", 4, "c"),
             ("b", "Bu sergiyi okul dışındaki daha çok kişiye duyurmak için İKİ öneri yazınız.", "Okul sitesinde ve sosyal medya hesabında duyurmak, mahalle panolarına afiş asmak, yerel gazete/radyoya haber vermek, sergiyi belediyenin kültür merkezinde tekrarlamak vb. Her öneri 3 puan.", 6, "c")],
            "kolay", "K15", f"gorseller/{T}_02.svg", "görsel", "Ürün, farklı yollarla daha çok kişiye ulaştırılabilir.", "", cizim=cz("sahne", "Okul sergisi (V09)")))

G[f"{T}_03"] = vv("V10", isaret=N4)
S.append(OQ("Haritada dört ilimiz raptiyelerle gösterilmiştir: Kütahya, Uşak, Aksaray ve İstanbul. Haritanın altındaki miras ögeleri numaralandırılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Numaralı ögelerin adını ve özdeşleştiği ili yazınız.\n\n1: ______ → ______\n2: ______ → ______\n3: ______ → ______\n4: ______ → ______", "1: Çini → Kütahya · 2: Halı (kilim) → Uşak · 3: Kervansaray → Aksaray (Sultanhanı) · 4: Ebru → İstanbul. Her doğru eşleşme 2 puan.", 8, "a"),
             ("b", "Yaşadığınız ilin bir miras ögesini yazınız ve bu ögenin somut mu somut olmayan mı olduğunu belirtiniz.", "İle uygun öge 2, doğru tür 2 puan.", 4, "a")],
            "orta", "K5", f"gorseller/{T}_03.svg", "harita", "Her il kendine özgü miras ögeleriyle tanınır.", "", cizim=cz("harita", "İller ve miras ögeleri (V10)")))

G[f"{T}_04"] = vv("V11", bant={0: "Dede", 1: "Ali", 2: "Ece", 3: "Kerem", 4: ["Masallar unutulursa", "geçmişimizden bir parça", "kaybolur."]})
S.append(OQ("Görselde bir dedenin torunlarına masal anlattığı an verilmiştir. Dedenin sözü balonda yazılıdır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Dedenin görüşünü destekleyen İKİ gerekçe yazınız.", "Masallar geçmişteki insanların değerlerini, yaşayışını ve hayal dünyasını yansıtır; dilimizi ve kültürümüzü taşır; kuşaklar arasında bağ kurar. Her gerekçe 3 puan.", 6, "a"),
             ("b", "Masalları yaşatmak için hazırlanabilecek bir ürün öneriniz ve bu ürünü kimlerle paylaşacağınızı yazınız.", "Örnek: masal kitapçığı, ses kaydı, masal anlatma etkinliği, video. Ürün 2, paylaşılacak kişiler 2 puan.", 4, "b")],
            "kolay", "K13", f"gorseller/{T}_04.svg", "görsel", "Sözlü gelenekler kaydedilip paylaşılarak yaşatılır.", "", cizim=cz("sahne", "Dede masal anlatıyor (V11)")))

G[f"{T}_05"] = vv("V12", isaret=N4)
S.append(OQ("Görselde öğrencilerin tarihî bir kaleyi ziyaret ederken yaptıkları dört davranış numaralandırılmıştır: yerdeki çöpleri toplama (1), duvara karalama (2), rehberi dinleme (3), fotoğraf çekme (4).\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Davranışları aşağıdaki tabloya yerleştiriniz ve her davranışı birkaç kelimeyle yazınız.\n\nMirası korur ya da tanıtır: ______\nMirasa zarar verir: ______", "Korur/tanıtır: 1 (çöp toplama), 3 (rehberi dinleme), 4 (fotoğraf çekme) · Zarar verir: 2 (duvara karalama). Her doğru yerleştirme 2 puan.", 8, "a"),
             ("b", "Zarar veren davranışı yapan öğrenciye ne söylerdiniz? Bir cümleyle yazınız.", "Örnek: \"Duvara yazı yazmak tarihî kaleye zarar verir; bu kale hepimizin ortak mirası, onu korumalıyız.\"", 4, "a")],
            "kolay", "K3", f"gorseller/{T}_05.svg", "görsel", "Ortak mirası korumak herkesin sorumluluğudur.", "", cizim=cz("2×2", "Kale ziyaretinde davranışlar (V12)")))

G[f"{T}_06"] = vv("V13", bant=V13B)
S.append(OQ("Görselde bir öğrencinin miras ögelerini sınıflandırdığı tablo verilmiştir. Dördüncü satır, misafire çay ikram etme geleneğini göstermektedir ve henüz işaretlenmemiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Dördüncü satırın hangi sütuna işaretlenmesi gerektiğini gerekçesiyle yazınız.", "Somut olmayan kültürel miras (2); çay ikramı kuşaktan kuşağa aktarılan bir gelenektir (2).", 4, "a"),
             ("b", "Tabloya yaşadığınız ilden İKİ öge ekleyiniz ve hangi sütuna işaretlenmesi gerektiğini yazınız.", "Her öge için ile uygunluk 1, doğru sütun 2 puan.", 6, "a"),
             ("c", "Somut ve somut olmayan kültürel miras arasındaki farkı bir cümleyle açıklayınız.", "Somut miras elle tutulup gözle görülebilen eserlerdir; somut olmayan miras ise gelenek, bilgi, beceri ve anlatılardır.", 4, "a")],
            "orta", "K7", f"gorseller/{T}_06.svg", "tablo", "Gelenekler somut olmayan, yapı ve eşyalar somut mirastır.", "", cizim=cz("tablo", "Sınıflandırma (V13)")))

G[f"{T}_07"] = vv("V14", bant={0: "Usta", 1: "Can"})
S.append(OQ("Görselde Can, bir atölyede ustasından hat sanatını öğrenmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hat sanatının yaşatılması için yapılabilecek ÜÇ öneri yazınız.", "Atölye ve kurslar açmak, okullarda tanıtım etkinlikleri yapmak, sergiler düzenlemek, ustaları desteklemek, video ve belgesellerle tanıtmak vb. Her öneri 3 puan.", 9, "b"),
             ("b", "Usta-çırak ilişkisinin geleneksel sanatların aktarılmasındaki önemini açıklayınız.", "Usta bilgi ve becerisini uygulayarak çırağına öğretir; sanat kuşaktan kuşağa aktarılır.", 3, "a")],
            "orta", "K7", f"gorseller/{T}_07.svg", "görsel", "Geleneksel sanatlar usta-çırak ilişkisiyle yaşar.", "", cizim=cz("sahne", "Hat atölyesi (V14)")))

G[f"{T}_08"] = kartlar([("Yerel haber", "Sultanhanı Kervansarayı'nda yürütülen onarım çalışmaları tamamlandı. Kervansaray yeniden ziyarete açıldı. Kervansarayı gezen öğrenciler hazırladıkları broşürleri ziyaretçilere dağıttı. Öğrencilerden Ece, \"Bu yapı, atalarımızın ticaret yollarında nasıl yolculuk ettiğini gösteriyor. Onu korumak hepimizin görevi.\" dedi.", {})], sutun=1)
S.append(OQ("Görselde yerel bir gazetede yayımlanan haber verilmiştir.\n\nHaberi okuyarak aşağıdaki soruları cevaplayınız.",
            [("a", "Haberde söz edilen miras ögesini ve bu yapının geçmişteki işlevini yazınız.", "Sultanhanı Kervansarayı (2); ticaret yolları üzerinde tüccar ve yolcuların konaklama yeri (2).", 4, "a"),
             ("b", "Haberde ortak mirasın önemine ilişkin yapılmış bir çıkarımı bulup yazınız.", "\"Bu yapı, atalarımızın ticaret yollarında nasıl yolculuk ettiğini gösteriyor.\" ya da \"Onu korumak hepimizin görevi.\" Herhangi biri tam puan.", 6, "a"),
             ("c", "Haberde öğrencilerin ürünlerini paylaştığını gösteren cümleyi yazınız.", "\"Kervansarayı gezen öğrenciler hazırladıkları broşürleri ziyaretçilere dağıttı.\"", 4, "c"),
             ("d", "Siz de yaşadığınız ildeki bir miras ögesi için iki cümlelik kısa bir haber yazınız.", "Miras ögesinin adı ve önemine dair bir ifade içeren iki cümle. Her cümle 2 puan.", 4, "b")],
            "orta", "K8", f"gorseller/{T}_08.svg", "belge", "Haberler, ortak miras ürünlerinin paylaşılma yollarından biridir.", "", cizim=cz("kart", "Yerel haber", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
