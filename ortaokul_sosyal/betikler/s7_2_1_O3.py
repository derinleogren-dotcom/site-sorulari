from s7_2_1_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = v04()
S.append(OQ("Görselde markette alışveriş yapan Zeynep ve annesi gösterilmiştir. Annesi şöyle demiştir:\n\nAnnesi: \"Eskiden bir meyvenin mevsimi geçince onu bulamazdık. Şimdi farklı ülkelerden getirilen meyveleri her mevsim bulabiliyoruz.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Annenin sözlerini küreselleşmenin ekonomi ve ulaşım alanındaki etkileriyle ilişkilendirerek destekleyiniz.", "Uygun açıklama (8): ülkeler arasındaki ticaret artmış (4); hızlı ve soğutmalı taşımacılık sayesinde ürünler uzak ülkelerden kısa sürede getirilebilmektedir (4).", 8, "a"),
             ("b", "Bu durumun İKİ olumsuz yönünü yazınız.", "Her uygun yön 3 puan: uzun mesafeli taşımacılığın çevreye zararı (yakıt, hava kirliliği); yerel üreticilerin rekabette zorlanması; mevsimine uygun beslenme alışkanlığının azalması; ürünlerin daha pahalı olabilmesi.", 6, "a")],
            "orta", "K13", f"gorseller/{T}_01.svg", "resim", "Küresel ticaret tüketim alışkanlıklarını değiştirir.", "", cizim=cz("sahne", "Market (V04)")))

G[f"{T}_02"] = v05({0: "K", 1: "L", 2: "M", 3: "N"})
S.append(OQ("Grafikte Türkiye'de internet erişimi olan hanelerin oranı (%) yıllara göre gösterilmiştir. Grafikteki noktalar K, L, M ve N harfleriyle adlandırılmıştır. (Değerler TÜİK verilerinden yuvarlanmıştır.)\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "K, L, M ve N noktalarının gösterdiği yılları ve yaklaşık değerleri yazınız.", "K 2010 %42, L 2015 %70, M 2020 %91, N 2024 %96 (her nokta 1 puan; değerlerde ±2 kabul edilir).", 4, "a"),
             ("b", "Oranın en çok arttığı dönemi ve artış miktarını yazınız.", "2010-2015 (2); yaklaşık 28 (2). Yüzde 28 / %28 / 28 puan yazımları ve öğrencinin a maddesindeki okumalarıyla tutarlı 26-30 arası değerler kabul edilir.", 4, "b"),
             ("c", "Grafikteki değişimi, grafiği görmeyen birine anlamını değiştirmeden İKİ cümleyle anlatınız.", "Her uygun cümle 3 puan: Türkiye'de internet erişimi olan hanelerin oranı 2010'dan 2024'e sürekli artmıştır. Artış ilk yıllarda hızlı, son yıllarda daha yavaş olmuştur. / 2024'te hanelerin büyük çoğunluğunda internet erişimi vardır. \"Bütün hanelerde\" gibi verilere uymayan ifade puan almaz.", 6, "c")],
            "orta", "K15", f"gorseller/{T}_02.svg", "grafik", "Grafikteki veriler anlamı korunarak sözel ifadeye dönüştürülür.", "", cizim=cz("çizgi grafik", "İnternet erişimi (V05)")))

G[f"{T}_03"] = v08()
S.append(OQ("Görselde dünyanın farklı yerlerinden gönderilen sinyallerin uydu aracılığıyla televizyon ve telefonlara ulaştığı gösterilmiştir. Görseldeki 1 ve 2 numaralı noktalar sinyalin gönderildiği ve ulaştığı yerleri göstermektedir.\n\nKural: İletişimde iki taraf aynı anda bağlantıdaysa (karşılıklı konuşma ya da canlı yayın) E (eş zamanlı), değilse G (gecikmeli) yazılır.\n\nÖrnekler: a) Canlı maç yayını izlemek b) Mektup yazmak c) Görüntülü konuşma yapmak ç) E-posta göndermek d) Sesli mesaj bırakmak e) Çevrim içi canlı derse katılmak\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Her örneğin harfinin yanına kurala uygun kodu yazınız.", "a E, b G, c E, ç G, d G, e E (her doğru kod 2 puan).", 12, "b"),
             ("b", "Görselden yararlanarak canlı maç yayınının (a örneği) uzak ülkelerde aynı anda izlenebilmesinin nasıl mümkün olduğunu bir cümleyle açıklayınız.", "Maçın görüntüleri uydu aracılığıyla anında uzak yerlerdeki ekranlara iletilir (2).", 2, "a")],
            "orta", "K9", f"gorseller/{T}_03.svg", "resim", "İletişim teknolojileri eş zamanlı iletişimi mümkün kılar.", "", cizim=cz("uzay sahnesi", "Uydu (V08)")))

G[f"{T}_04"] = v11(("1", "2", "3", "4"), fs=44)
S.append(OQ("Kavram haritasında ortadaki dünya küreselleşmeyi göstermektedir. Gemi (1) ekonomiyi, telefon (2) iletişimi, pizza (3) kültürü, fabrika (4) çevreyi temsil etmektedir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Numaralı alanların her biri için küreselleşmenin yol açtığı birer değişim yazınız.", "Her uygun değişim 3 puan. 1 Ekonomi: ticaretin artması, çok uluslu şirketler, e-ticaret. 2 İletişim: anında haberleşme, sosyal medya, görüntülü konuşma. 3 Kültür: farklı mutfak, müzik ve dizilerin yaygınlaşması, yabancı kelimelerin dile girmesi. 4 Çevre: sınır aşan kirlilik, iklim değişikliği, ortak çevre anlaşmaları.", 12, "a")],
            "kolay", "K7", f"gorseller/{T}_04.svg", "şema", "Küreselleşme birçok alanı birlikte etkiler.", "", cizim=cz("kavram haritası", "Alanlar (V11)")))

G[f"{T}_05"] = sutun_grafik("Bir çarşıda internetten de satış yapan dükkân sayısı", ["2019", "2021", "2023", "2025"], [4, 12, 18, 21], eksen="Dükkân sayısı", ymax=30, adim=5, deger_yaz=True)
S.append(OQ("Grafikte 30 dükkânın bulunduğu bir çarşıda internetten de satış yapan dükkânların sayısı yıllara göre gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "2025 yılında internetten satış yapmayan kaç dükkân vardır?", "30 − 21 = 9 dükkân (4).", 4, "b"),
             ("b", "Çarşıdaki dükkânların en az yarısının internetten satış yaptığı yılları yazınız.", "2023 ve 2025 (her biri 2 puan; yanlış yıl eklenirse 1 puan düşülür).", 4, "b"),
             ("c", "Bu değişimin çarşıdaki esnafın çalışma biçimine İKİ etkisini yazınız.", "Her uygun etki 3 puan: daha uzak müşterilere ulaşma, kargo ve paketleme işlerinin artması, internet ve bilgisayar kullanmayı öğrenme, rekabetin artması.", 6, "a")],
            "orta", "K10", f"gorseller/{T}_05.svg", "grafik", "E-ticaret yerel esnafın çalışma biçimini değiştirir.", "", cizim=cz("sütun grafik", "Dükkânlar", "kod (svg)")))

G[f"{T}_06"] = tablo_svg(["Yerel kültürden dünyaya", "Dünyadan yerel kültüre"], [["", ""], ["", ""]], genis=[440, 440], ust="Kültürel etkileşim tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"Türk kahvesi kültürü ve geleneği 2013 yılında UNESCO'nun İnsanlığın Somut Olmayan Kültürel Mirası listesine alındı. Bugün birçok ülkede Türk kahvesi sunan kafeler bulunmaktadır. Türk dizileri de pek çok ülkede izlenmektedir. Öte yandan Türkiye'de farklı ülkelerin kahve türlerini sunan kafeler çoğalmış, yabancı müzik türleri gençler arasında yaygınlaşmıştır.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki örnekleri, kültürün hangi yönde yayıldığına göre tabloya yazınız (her sütuna İKİ örnek).", "Yerel kültürden dünyaya: Türk kahvesinin birçok ülkede sunulması, Türk dizilerinin yurt dışında izlenmesi. Dünyadan yerel kültüre: farklı ülkelerin kahve türlerini sunan kafelerin çoğalması, yabancı müzik türlerinin yaygınlaşması. Türk kahvesi kültürünün UNESCO listesine alınarak dünyada tanınması da 'Yerel kültürden dünyaya' sütununda kabul edilir; bu sütuna yazılan herhangi iki doğru örnek tam puan alır. Her doğru örnek 3 puan.", 12, "b")],
            "kolay", "K3", f"gorseller/{T}_06.svg", "tablo", "Kültürel etkileşim karşılıklıdır.", "", cizim=cz("tablo", "Kültürel etkileşim", "kod (svg)")))

S.append(OQ("Aşağıda sayısal bir bilginin, anlamı değiştirilmeden bir haber başlığına ve açıklamasına dönüştürülmesi model olarak verilmiştir.\n\nModel: Bilgi: \"Bir ailenin internetten yaptığı alışveriş sayısı 2021'de 8 iken 2024'te 26'ya çıktı.\" · Başlık: \"Ailenin internet alışverişi üç yılda üç katından fazla arttı\" · Açıklama: \"Aile, 2021'de internetten 8 alışveriş yaparken 2024'te 26 alışveriş yaptı.\"\n\nBilgi 1: \"Bir havalimanındaki uluslararası uçuş sayısı 2021'de 40 bin iken 2024'te 90 bine çıktı.\"\nBilgi 2: \"Bir okulda yabancı dil kursuna katılan öğrenci sayısı 2020'de 30 iken 2025'te 90'a çıktı.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak Bilgi 1 ve Bilgi 2 için birer başlık ve birer açıklama yazınız.", "Her dönüşüm 10 puan: başlığın bilgiyle uyumlu ve abartısız olması (4), açıklamanın sayıları doğru aktarması (4), bağlamın (yer, zaman) korunması (2). Örnek başlıklar: \"Uluslararası uçuşlar üç yılda iki katından fazla arttı\" (90/40 = 2,25); \"Dil kursuna katılım beş yılda üç katına çıktı\" (90/30 = 3). Sayıya uymayan başlık (ör. \"Uçuşlar üç katına çıktı\") başlık puanından (4) 0 alır; açıklama ayrıca puanlanır. Fark kullanan doğru başlıklar (\"Uçuşlar üç yılda 50 bin arttı\", \"Kursa katılan öğrenci 60 kişi arttı\") tam puan alır. Doğru ama sayı ya da oran içermeyen başlık 2 puan alır.", 20, "c")],
            "zor", "K18", None, "metin", "Bilgiler bağlamdan kopmadan farklı biçimlere dönüştürülebilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
