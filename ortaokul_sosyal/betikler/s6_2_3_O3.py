from s6_2_3_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = vv("V07", bant=V07B)
S.append(OQ("Görseldeki şeritte Türkiye'nin Türk dünyasıyla yaptığı kültürel iş birliklerinden örnekler gösterilmiştir. Son iki örneğin yılları boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Şeritteki \"Ortak yayınlar\" örneği için bildiğiniz bir iş birliğini ve başladığı yılı yazınız.", "TRT Avaz (2), 2009 (2). TRT Avrasya (1992) gibi doğru başka bir ortak yayın örneği de kabul edilir.", 4, "a"),
             ("b", "Şeridin sonuna, sizin önerdiğiniz bir iş birliği için yeni bir kutu çiziniz. Kutunun içine bir simge çiziniz (simge yerine bir sözcük de yazabilirsiniz); altına iş birliğinin adını ve alanını yazınız.", "Çizim puanlanmaz. Uygun iş birliği adı (4) (örnek: ortak çizgi film, öğrenci müzik festivali, ortak dijital kütüphane). Doğru alan (4) (eğitim, yayın, kültür ve sanat).", 8, "b")],
            "orta", "K14", f"gorseller/{T}_01.svg", "şema", "Kültürel iş birlikleri zaman içinde farklı alanlarda gelişmiştir.", "", cizim=cz("zaman şeridi", "İş birlikleri (V07)")))

G[f"{T}_02"] = tablo_svg(["Şehir", "Tarihî yapı sayısı", "Konser salonu", "Yıllık festival sayısı"], [["K", "12", "Var", "3"], ["L", "25", "Yok", "5"], ["M", "18", "Var", "6"], ["N", "30", "Var", "1"]], genis=[140, 300, 260, 320], ust="Kültür başkenti adayları")
S.append(OQ("Bir sınıf etkinliğinde öğrenciler, Türk Dünyası Kültür Başkenti olmaya aday dört kurgusal şehri karşılaştırmaktadır. Seçilecek şehir şu üç koşulun hepsini sağlamalıdır:\n\n• Tarihî yapı sayısı 15'ten fazla olmalı.\n• Konser salonu bulunmalı.\n• Yılda en az 3 festival düzenlenmeli.\n\nTabloda dört aday şehrin özellikleri verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi şehir kültür başkenti seçilebilir?", "M (2).", 2, "a"),
             ("b", "Diğer üç şehrin hangi koşulu sağlamadığı için elendiğini yazınız.", "K: tarihî yapı sayısı 15'ten az (2). L: konser salonu yok (2). N: festival sayısı 3'ten az (2).", 6, "a"),
             ("c", "Koşulları sağlayan birden fazla şehir olsaydı seçim için hangi ek ölçütü önerirdiniz? Nedeniyle yazınız.", "Örnek: Türk dünyası etkinliklerine ev sahipliği deneyimi, ulaşım kolaylığı (havalimanı), konaklama olanakları, müze sayısı. Ölçüt 3, neden 3.", 6, "b")],
            "orta", "K10", f"gorseller/{T}_02.svg", "tablo", "Kararlar verilen ölçütlerin tamamına göre verilir.", "", cizim=cz("tablo", "Aday şehirler", "kod (svg)")))

G[f"{T}_03"] = v09_adlar(["Zeynep", "Can"])
S.append(OQ("Görselde Zeynep ve Can kütüphanede ödev hazırlamaktadır. Kaynakta şu bilgi yer almaktadır:\n\n\"TRT Avaz, Türk dünyasına yönelik yayın yapan bir televizyon kanalıdır.\"\n\nCan ödevine şu notu yazmıştır: \"TRT Avaz, yalnızca Türkiye'de izlenen bir radyo kanalıdır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Can'ın notunda bilgiyi değiştiren İKİ hatayı yazınız.", "TRT Avaz radyo değil televizyon kanalıdır (3). Yalnızca Türkiye'de değil, Türk dünyasına yönelik yayın yapar (3).", 6, "c"),
             ("b", "Can'ın notunu kaynağın anlamına uygun biçimde yeniden yazınız.", "Örnek: \"TRT Avaz, Türk dünyasına yayın yapan bir televizyon kanalıdır.\" Televizyon (2), Türk dünyasına yönelik (2), anlam bütünlüğü (2).", 6, "c")],
            "kolay", "K2", f"gorseller/{T}_03.svg", "resim", "Bilgi aktarılırken anlamı değiştirilmemelidir.", "", cizim=cz("sahne", "Kütüphane (V09)")))

G[f"{T}_04"] = sutun_grafik("Bir üniversitedeki Türk dünyası öğrencileri", ["2018", "2019", "2020", "2021", "2022"], [40, 55, 60, 75, 90], eksen="Öğrenci sayısı", ymax=100, adim=20, deger_yaz=True)
S.append(OQ("Grafikte bir üniversitede Türkiye Bursları ile okuyan Türk dünyası öğrencilerinin yıllara göre sayısı verilmiştir.\n\nEmre: \"Bu üniversitede Türk dünyasından gelen öğrenci sayısı her yıl artmıştır.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Grafikten Emre'nin yorumunu destekleyen İKİ veri yazınız.", "Her doğru veri 3 puan. Örnek: 2018'de 40 olan sayı 2019'da 55'e çıkmıştır; 2021'de 75 iken 2022'de 90 olmuştur; 2018'den 2022'ye 50 öğrenci artmıştır.", 6, "a"),
             ("b", "Bu artışın Türk dünyasıyla kültürel bağlara bir katkısını yazınız.", "Örnek: daha çok gencin Türkiye'nin kültürünü tanıması, ülkelerine döndüklerinde dostluk köprüsü olmaları (4).", 4, "b"),
             ("c", "Grafikteki bilgiyi bir okul gazetesi için haber başlığına dönüştürünüz.", "Örnek: \"Türk dünyasından öğrenci sayısı dört yılda iki katından fazlasına çıktı!\" Veriyle tutarlı (2), başlık biçiminde (2). Veriyle çelişen ya da abartan başlık 0.", 4, "c")],
            "orta", "K13", f"gorseller/{T}_04.svg", "grafik", "Bir yorum, verilerle desteklenmelidir.", "", cizim=cz("sütun grafik", "Öğrenci sayıları", "kod (svg)")))

G[f"{T}_05"] = tablo_svg(["Ülke", "Hazırlanan yiyecek", "Diğer gelenek"], [["Azerbaycan", "", ""], ["Kazakistan", "", ""], ["Kırgızistan", "", ""]], genis=[260, 360, 360], ust="Nevruz gelenekleri")
S.append(OQ("Bir dergide şu bilgiler yer almıştır:\n\n\"Azerbaycan'da Nevruz'da şekerbura adlı tatlı pişirilir ve ateş üzerinden atlanır. Kazakistan'da Nevruz köje adlı çorba hazırlanır ve büyükler ziyaret edilir. Kırgızistan'da sümölök adlı yiyecek hazırlanır ve at oyunları düzenlenir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Dergideki bilgileri görseldeki tabloya aktarınız.", "Azerbaycan: şekerbura – ateş üzerinden atlama. Kazakistan: Nevruz köje – büyükleri ziyaret. Kırgızistan: sümölök – at oyunları. Her doğru hücre 1,5 puan.", 9, "b"),
             ("b", "Tablodan yararlanarak Nevruz kutlamalarının üç ülkedeki benzer ve farklı bir yönünü yazınız. Ardından Nevruz'un ortak bir bayram olduğunu gösteren bir cümle yazınız.", "Benzer yön (2): üç ülkede de kutlanır, özel yiyecek hazırlanır. Farklı yön (2): yiyecekler ve diğer gelenekler farklıdır. Ortaklık cümlesi (3): \"Nevruz, gelenekleri biraz farklı olsa da üç ülkede de kutlanan ortak bir bayramdır.\"", 7, "c")],
            "orta", "K3", f"gorseller/{T}_05.svg", "tablo", "Ortak bayramlar farklı ülkelerde benzer ve farklı geleneklerle yaşatılır.", "", cizim=cz("boş tablo", "Nevruz gelenekleri", "kod (svg)")))

S.append(OQ("Türk Dünyası Kültür Başkenti etkinliklerinde okulunuzu temsil edeceksiniz. İki seçenek vardır; bunlardan istediğinizi seçebilirsiniz:\n\n1. seçenek: Türk dünyası halk dansları gösterisi\n2. seçenek: Türk dünyası masalları okuma saati\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Seçtiğim seçenek: ________\nTanıtacağı ortak kültür unsuru: ________\nÖrnek kullanacağım İKİ Türk devleti (Türkiye dışında): ________\nGerekçem: ________", "Seçim puanlanmaz. Uygun ortak kültür unsuru (3) (örnek: halk müziği ve dans / Dede Korkut, Manas, ortak masallar). İki Türk devleti (2 + 2). Gerekçe (9): somut bir örnek verme (3), ortak kültürü tanıtmaya katkıyı belirtme (3), bağları güçlendirmeyle ilişkilendirme (3).", 16, "b")],
            "orta", "K4", None, "metin", "Kültürel etkinlikler ortak mirası tanıtır.", ""))

G[f"{T}_07"] = kavram("Kültürel iş birliği", [("Eğitim", " "), ("Yayın", " "), ("Kültür ve sanat", " ")])
S.append(OQ("Görseldeki kavram haritasında Türkiye'nin Türk dünyasıyla kültürel iş birliği alanları verilmiş, örnekler boş bırakılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kavram haritasındaki her alana İKİŞER örnek yazınız.", "Her doğru örnek 2 puan. Eğitim: Büyük Öğrenci Projesi, öğrenci değişimi, ortak ders kitapları. Yayın: TRT Avaz, ortak radyo programları, ortak dergi. Kültür ve sanat: TÜRKSOY etkinlikleri, Türk Dünyası Kültür Başkenti, ortak konser ve sergiler.", 12, "b"),
             ("b", "Yazdığınız örneklerden birinin halklar arasındaki bağı nasıl güçlendirdiğini açıklayınız.", "Örnekle ilişkili açıklama (4): tanışma, ortak kültürü tanıma, dostluk.", 4, "b")],
            "orta", "K7", f"gorseller/{T}_07.svg", "şema", "Kültürel iş birlikleri eğitim, yayın ve kültür-sanat alanlarında yapılır.", "", cizim=cz("kavram haritası", "Boş örnekler", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
