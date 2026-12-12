import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_sosyal/betikler")
from uretim import *
KAZ = "SB.5.1.2"; OC = "SB.5.1.2 Kültürel özelliklere saygı duymanın birlikte yaşamaya etkisini yorumlayabilme"
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vg("SB.5.1.2_V16", bant={0: "Ayla", 1: "Hasan", 2: "Hatice", 3: "Osman", 4: "Ahmet", 5: "Defne"})
S.append(OQ("Görselde bir mahallede düzenlenen kültür şenliği görülmektedir. Stantlarda farklı yörelerden gelen ailelerin getirdiği ürünler tanıtılmaktadır.\n\nGörsele göre aşağıdaki soruları cevaplayınız.",
            [("a", "Şenlikte tanıtılan iki kültürel ögeyi yazınız.", "Yöresel yemekler (sebze yemekleri, ekmek), halı, davul-zurna (herhangi ikisi).", 4, "a"),
             ("b", "Bu şenliğin mahallede birlikte yaşamaya bir etkisini yazınız.", "Komşuların birbirini tanıması, kültürlerin paylaşılması, kaynaşma ve dayanışmanın artması vb.", 4, "c"),
             ("c", "Şenliğe gelmeyen bir komşu aileyi gelecek yılki şenliğe çağırmak için iki cümlelik bir davet yazınız.", "Saygılı, katılıma çağıran ve şenliğin içeriğinden söz eden iki cümle. Örnek: \"Sevgili komşumuz, sizi mahalle şenliğimize bekliyoruz. Kendi yörenizden bir lezzetle gelirseniz çok seviniriz.\"", 5, "b")],
            "kolay", "K7", f"gorseller/{T}_01.svg", "resim", "Ortak şenlikler kültürlerin paylaşılmasını sağlar.", "", cizim=cz("resim", "V16: mahalle şenliği")))

G[f"{T}_02"] = vg("SB.5.1.2_V20", bant={0: "Osman Dede", 1: "Emre", 2: "Zeynep"})
S.append(OQ("Emre ile Zeynep, \"Mahallemizin büyükleri anlatıyor\" adlı bir çalışma için Erzurumlu Osman Dede ile röportaj yapmaktadır. Görüşmeyi telefonla kaydedip daha sonra paylaşacaklardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Emre ile Zeynep'in, Osman Dede'nin yöresinin kültürel özelliklerini öğrenmek için sorabileceği iki soru yazınız.", "Örnek: \"Köyünüzde düğünler nasıl yapılırdı?\" \"Yörenizin en sevilen yemeği nedir?\" Kültürel özellikle ilgili her uygun soru 2 puan.", 4, "a"),
             ("b", "Bu röportajı hangi ürüne dönüştürebileceklerini yazınız.", "Okul sitesinde yayımlanan video ya da ses kaydı, gazete haberi, pano, sunum, kitapçık vb.", 4, "b"),
             ("c", "Hazırladıkları ürünü paylaşmalarının birlikte yaşamaya bir katkısını yazınız.", "Farklı yörelerin kültürünün tanınması, kuşaklar arası bağın güçlenmesi, komşuların birbirini daha iyi anlaması vb.", 4, "c")],
            "orta", "K7 + K4", f"gorseller/{T}_02.svg", "resim", "Kültürel özellikler röportaj gibi yollarla öğrenilip ürüne dönüştürülür.", "", cizim=cz("resim", "V20: röportaj")))

G[f"{T}_03"] = vg("SB.5.1.2_V21", bant={0: "Ayşe", 1: "Can", 2: "Defne"})
S.append(OQ("Görselde, mahallenin parkında farklı yörelerden gelen ailelerin çocukları oyun oynamak için bir araya gelmiştir. Ailesi Rize'den gelen Ayşe ip atlamayı, Şanlıurfalı Can ise yöresinin bir sokak oyununu arkadaşlarına öğretmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Farklı yörelerden çocukların birlikte oynamasının iki yararını yazınız.", "Yeni oyunlar öğrenmeleri, arkadaşlık kurmaları, birbirlerinin kültürünü tanımaları, önyargıların azalması vb. Her doğru yarar 3 puan.", 6, "c"),
             ("b", "Can'ın kendi yöresinin oyununu arkadaşlarına öğretmesinin, kültürel özelliklerin paylaşılmasına nasıl örnek olduğunu açıklayınız.", "Geleneksel çocuk oyunlarının paylaşılması; yöresine ait bir kültürel özelliği başkalarına tanıtmasıdır.", 7, "a")],
            "kolay", "K7", f"gorseller/{T}_03.svg", "resim", "Oyunlar da kültürel özelliktir; paylaşılmaları kaynaşmayı sağlar.", "", cizim=cz("resim", "V21: parkta çocuklar")))

G[f"{T}_04"] = sutun_grafik("Komşularının çoğunu tanıdığını söyleyen aile sayısı", ["Ocak 2024", "Temmuz 2024", "Ocak 2025", "Temmuz 2025"], [12, 18, 25, 31], eksen="Aile sayısı", ymax=35, adim=5)
S.append(OQ("Bir mahallede 2024 yılının başından itibaren her ay bir \"komşu buluşması\" yapılmış, her buluşmada bir aile kendi yöresinin yemeğini ve geleneklerini tanıtmıştır. Grafikte mahallede yapılan anketlerin sonuçları verilmiştir.\n\nGrafiğe göre aşağıdaki soruları cevaplayınız.",
            [("a", "Grafikteki değişimi bir cümleyle yazınız.", "Komşularını tanıdığını söyleyen aile sayısı 12'den 31'e sürekli artmıştır.", 4, "a"),
             ("b", "Bu değişimin olası nedenini metinden yararlanarak yazınız.", "Her ay yapılan komşu buluşmalarında ailelerin birbirinin yöresel yemeklerini ve geleneklerini tanıması.", 4, "a"),
             ("c", "Ali, \"Kültürel paylaşım komşuluğu güçlendirir.\" demiştir. Grafik bu yorumu destekler mi? Gerekçesiyle yazınız.", "Destekler; buluşmalar başladıktan sonra komşularını tanıyan aile sayısı her ölçümde artmıştır.", 5, "c")],
            "orta", "K13 + K7", f"gorseller/{T}_04.svg", "grafik", "Grafik verisi kültürel paylaşımın etkisini yorumlamakta kullanılır.", "", cizim=cz("sütun grafiği", "12, 18, 25, 31", "kod (svg)")))

G[f"{T}_05"] = balonlar([("Ece", "Yöresel kıyafetler artık her gün giyilmiyor. Bu yüzden onları tanımamıza gerek yok.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(OQ("Görselde Ece'nin, okulda düzenlenecek \"yöresel kıyafetler sergisi\" hakkındaki görüşü verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Ece'nin görüşüne katılıyor musunuz? Gerekçesiyle yazınız.", "Katılmıyorum; yöresel kıyafetler kültürümüzün parçasıdır, onları tanımak farklı yörelerden insanları anlamamızı sağlar ve kültürün yaşatılmasına katkı sunar.", 6, "c"),
             ("b", "Yöresel kıyafetler sergisinin farklı yörelerden gelen öğrenciler arasındaki ilişkiye bir katkısını yazınız.", "Öğrencilerin birbirinin kültürünü tanıması, kendi kültürüyle gurur duyması, merak ve saygının artması vb.", 6, "c")],
            "orta", "K2", f"gorseller/{T}_05.svg", "belge", "Günlük hayatta kullanılmasa da kültürel ögeler tanınmalı ve yaşatılmalıdır.", "", cizim=cz("konuşma balonu", "Ece'nin görüşü", "kod (svg)")))

S.append(OQ("\"Ev alma, komşu al.\"\n\nYukarıdaki atasözüyle ilgili aşağıdaki soruları cevaplayınız.",
            [("a", "Atasözünün anlamını yazınız.", "Bir yere yerleşirken evden çok, iyi komşulara sahip olmak önemlidir; iyi komşuluk huzur getirir.", 4, "a"),
             ("b", "Bu atasözünün kültürel özelliklere saygı ve birlikte yaşama ile ilişkisini açıklayınız.", "Farklı yörelerden komşuların birbirinin kültürüne saygı göstermesi iyi komşuluğun temelidir; bu da birlikte huzurlu yaşamayı sağlar.", 4, "c"),
             ("c", "İyi komşuluğa örnek olabilecek bir davranış yazınız.", "Yeni gelen komşuya hoş geldin ziyareti, bayramlaşma, ikram, ihtiyaç anında yardım vb.", 4, "c")],
            "kolay", "K7", None, "metin", "Atasözleri birlikte yaşama değerlerini taşır.", ""))

S.append(OQ("Ece'nin annesi Kayserili, babası Trabzonludur. Ece'nin evinde bazen mantı, bazen hamsili pilav pişer. Düğünlerde annesinin akrabaları halay çeker, babasının akrabaları ise kemençe eşliğinde horon oynar. Ece iki yörenin türkülerini de bilir.\n\nMetne göre aşağıdaki soruları cevaplayınız.",
            [("a", "Metindeki bilgileri aşağıdaki tabloya aktarınız.\n\nYöre | Yemek | Oyun\nKayseri | ____ | ____\nTrabzon | ____ | ____", "Kayseri: mantı, halay · Trabzon: hamsili pilav, horon. Her doğru hücre 2 puan.", 8, "a"),
             ("b", "Ailesinde iki yörenin kültürünün bir arada yaşanmasının Ece'ye bir katkısını yazınız.", "İki yörenin geleneklerini öğrenmesi, farklılıklara saygılı olması, kültürel zenginlik kazanması vb.", 5, "c")],
            "orta", "K3", None, "metin", "Metinden tabloya aktarma; kültürel zenginliğin yorumlanması.", ""))

G[f"{T}_08"] = vg("SB.5.1.2_V15", bant={0: "Elif", 1: "Kerem", 2: "Ece", 3: "Yusuf"})
S.append(OQ("Görselde, okula yeni gelen Yusuf'un teneffüste yalnız oturduğu görülmektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kendinizi Yusuf'un yerine koyarak o anki duygularını iki cümleyle anlatınız.", "Yalnızlık, çekingenlik, arkadaş edinme isteği, merak gibi duyguları anlatan, empati içeren iki cümle.", 6, "c"),
             ("b", "Kerem'in Yusuf'a yönelik yapabileceği bir davranışı ve bu davranışın olası sonucunu yazınız.", "Davranış: Yusuf'u oyuna çağırmak, yöresini sormak. Sonuç: Yusuf kendini değerli hisseder, gruba katılır, arkadaşlık kurulur. Davranış 3, sonuç 3 puan.", 6, "b")],
            "zor", "K4 + K7", f"gorseller/{T}_08.svg", "resim", "Empati, kültürel farklılıklara saygının temelidir.", "", cizim=cz("resim", "V15")))

yaz_set(KAZ, T, "Sosyal Bilgiler 5 · SB.5.1.2 Kültürel Özelliklere Saygı · OYSS 2", OC, S, G, oyss=True)
