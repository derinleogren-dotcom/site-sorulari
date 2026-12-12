from s7_2_2_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = v01()
S.append(OQ("Haritada Türkiye'den yardım ulaştırılan bazı ülkeler numaralarla gösterilmiştir. Bu ülkelere kıtlık, sel, deprem ve iç karışıklık gibi sorunlar yaşandığında gıda, ilaç ve barınma yardımı gönderilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritadaki ülkeleri bulundukları kıtaya göre gruplandırınız (Afrika / Asya).", "Afrika: 1 Somali, 5 Libya. Asya: 2 Pakistan, 3 Afganistan, 4 Suriye. 5 ülke doğru 4 puan; 4 doğru 3; 3 doğru 2; 1-2 doğru 1 puan.", 4, "b"),
             ("b", "Türkiye'nin birbirinden uzak bu ülkelere yardım ulaştırmasının İKİ nedenini yazınız.", "Her uygun neden 3 puan: zor durumdaki insanlara yardım etmek (insani sorumluluk); ülkelerle dostluk ve iş birliğini güçlendirmek; bölgede barış ve istikrara katkı sağlamak; ortak tarih ve kültür bağları; küresel sorunların başka ülkelere yayılmasını önlemek; Türkiye'nin AFAD, Kızılay, TİKA gibi yardım kurumlarına sahip olması.", 6, "a"),
             ("c", "Haritadaki yardımların Türkiye'nin dünyadaki rolü hakkında ne gösterdiğini bir cümleyle yorumlayınız.", "Uygun yorum (4): Türkiye yalnızca kendi bölgesindeki değil, farklı kıtalardaki sorunların çözümüne de katkı sağlayan bir ülkedir. Abartılı yorum (\"bütün dünyanın sorunlarını Türkiye çözer\") 1 puan alır.", 4, "c")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Türkiye farklı kıtalardaki ülkelere insani yardım ulaştırır.", "", cizim=cz("harita", "Yardım okları (V01)")))

G[f"{T}_02"] = v02()
S.append(OQ("2022 yılında Rusya ile Ukrayna arasındaki savaş nedeniyle Ukrayna limanlarından tahıl taşınamaz hâle gelmişti. Türkiye ve Birleşmiş Milletlerin arabuluculuğuyla İstanbul'da imzalanan belgelerle Karadeniz tahıl koridoru açıldı. Haritada 1 numaralı nokta Ukrayna'daki Odesa Limanı'nı, 2 numaralı nokta İstanbul Boğazı'nı göstermektedir. Tahıl gemileri bu yoldan geçerek dünyanın farklı ülkelerine ulaşmıştır. Bir öğrenci şöyle demiştir:\n\nSelin: \"Tahıl koridoru yalnızca Ukrayna'yı ilgilendiren bir mesele değildi; bütün dünyayı ilgilendiriyordu.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Selin'in yorumunu destekleyen bir gerekçe yazınız.", "Uygun gerekçe (6): Tahıl ekmek gibi temel gıdaların hammaddesidir; gemiler durunca dünyanın birçok ülkesinde gıda sıkıntısı ve fiyat artışı yaşanabilir. Bu nedenle sorun küreseldir. Yalnızca \"tahıl önemlidir\" gibi eksik gerekçe 3 puan.", 6, "c"),
             ("b", "Türkiye'nin bu girişimde önemli bir rol üstlenmesini İKİ yönden açıklayınız.", "Her yön 3 puan: coğrafi konum (gemilerin geçtiği boğazların Türkiye'de olması); arabuluculuk (savaş hâlindeki tarafların uzlaşmasına yardım etmesi); denetim için İstanbul'da ortak merkez kurulması; iki tarafla da konuşabilen, güvenilen bir ülke olması.", 6, "a")],
            "orta", "K13", f"gorseller/{T}_02.svg", "harita", "Bölgesel bir savaş küresel bir gıda sorununa yol açabilir.", "", cizim=cz("harita", "Tahıl koridoru (V02)")))

G[f"{T}_03"] = v06()
S.append(OQ("Grafikte bir okulda sıfır atık uygulaması kapsamında bir ayda toplanan atıkların miktarı (kg) gösterilmiştir. Mavi kutu kâğıt, sarı kutu plastik, yeşil kutu cam, gri kutu metal atıklar içindir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bir ayda toplanan toplam atık miktarını ve en çok toplanan atık ile en az toplanan atık arasındaki farkı yazınız.", "Toplam 120 + 80 + 60 + 40 = 300 kg (2); fark 120 − 40 = 80 kg (2).", 4, "a"),
             ("b", "Miktarı 50 kg'dan fazla olan atık türlerini yazınız.", "Kâğıt, plastik, cam (3 tür 4 puan, 2 tür 2 puan, 1 tür 1 puan; metal eklenirse 1 puan düşülür, puan 0'ın altına inmez).", 4, "b"),
             ("c", "Bu okulun yaptığı çalışmanın küresel bir sorunun çözümüne nasıl katkı sağladığını yorumlayınız.", "Uygun yorum (4): Geri dönüşüm doğal kaynakların daha az tüketilmesini ve çevre kirliliğinin azalmasını sağlar; küçük çalışmalar birleşince küresel çevre sorunlarının çözümüne katkı sağlar. Küresel bağlantı kurulmadan yalnızca 'çevre temiz kalır' yazılırsa 2 puan.", 4, "c")],
            "orta", "K10", f"gorseller/{T}_03.svg", "grafik", "Bireysel ve okul çalışmaları küresel sorunlara katkı sağlar.", "", cizim=cz("sütun grafik", "Okul atıkları (V06)")))

G[f"{T}_04"] = tablo_svg(["Kod", "Rol"], [["İ", "İnsani yardım"], ["A", "Arabuluculuk"], ["K", "Kalkınma desteği"], ["Ç", "Çevre koruma"]], genis=[120, 400], ust="Kodlama kuralı")
S.append(OQ("Tabloda Türkiye'nin sorunların çözümündeki rolleri için kodlar verilmiştir.\n\nÖrnekler: 1) Deprem bölgesine çadır ve battaniye gönderilmesi 2) İki ülkenin temsilcilerinin İstanbul'da görüşmeye çağrılması 3) Yoksul bir bölgede gençlere meslek öğretecek bir okul yapılması 4) Paris İklim Anlaşması'nın onaylanması 5) Selden etkilenenlere gıda ve ilaç ulaştırılması 6) Çiftçilere modern tarım eğitimi verilmesi\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Her örneğin numarasının yanına kurala uygun kodu yazınız.", "1 İ, 2 A, 3 K, 4 Ç, 5 İ, 6 K (her doğru kod 2 puan).", 12, "b")],
            "kolay", "K9", f"gorseller/{T}_04.svg", "tablo", "Türkiye'nin katkıları türlerine göre sınıflandırılabilir.", "", cizim=cz("tablo", "Kodlama kuralı", "kod (svg)")))

G[f"{T}_05"] = v12()
S.append(OQ("Görseldeki akışta, kuraklık yaşayan bir ülkeye yapılan yardımın adımları gösterilmiştir. 1. adım için bir örnek model olarak verilmiştir.\n\nModel: 1. adım (Sorunu belirleme): Bölgede kaç ailenin temiz suya ihtiyacı olduğu araştırılır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Siz de modele uygun olarak 2, 3 ve 4. adımlar için birer örnek yazınız.", "Her uygun örnek 3 puan. 2. adım: okullarda ve kuruluşlarda bağış kampanyası düzenlenir. 3. adım: su arıtma cihazları ve malzemeler uçakla bölgeye taşınır. 4. adım: su kuyuları açılır, okul yapılır, bölge halkına eğitim verilir. Adımla uyumsuz örnek puan almaz; adıma uygun ama kuraklık bağlamına uymayan örnek 1 puan alır.", 9, "b"),
             ("b", "4. adımın sorunun çözümü için neden önemli olduğunu yorumlayınız.", "Uygun yorum (4): Kalıcı çözümler sorunun tekrar etmesini önler ve bölge halkının uzun süre yardıma ihtiyaç duymadan yaşamasını sağlar. Yalnızca 'kalıcı olduğu için' yazan gerekçesiz cevap 2 puan.", 4, "c")],
            "orta", "K18", f"gorseller/{T}_05.svg", "şema", "Kalıcı çözümler uzun vadede ihtiyacı azaltır.", "", cizim=cz("akış", "Yardım süreci (V12)")))

G[f"{T}_06"] = balonlar([("Zeynep", "İklim değişikliği gibi küresel sorunları her ülke kendi başına çözebilir; ülkelerin birlikte çalışmasına gerek yoktur.", dict(kiz=True, giysi=PAL[1], sac=0))])
S.append(OQ("Görselde Zeynep'in küresel sorunlarla ilgili düşüncesi verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Zeynep'in düşüncesindeki hatayı açıklayınız.", "Uygun açıklama (4): Küresel sorunlar birçok ülkeyi etkiler ve tek bir ülkenin gücü bu sorunları çözmeye yetmez; ülkelerin iş birliği gerekir. İş birliği gerektiğini söyleyip nedenini yazmayan cevap 2 puan.", 4, "c"),
             ("b", "Düşüncenizi Türkiye'nin katkılarından İKİ örnekle destekleyiniz.", "Her uygun örnek 3 puan: tahıl koridoru için arabuluculuk; Paris İklim Anlaşması'nı onaylaması; Sıfır Atık Günü'nün BM'de kabul edilmesine öncülük etmesi; salgın döneminde başka ülkelere sağlık malzemesi göndermesi; BM barışı koruma görevlerine katılması; afet ya da kıtlık yaşayan ülkelere insani yardım ulaştırması.", 6, "a")],
            "orta", "K2", f"gorseller/{T}_06.svg", "konuşma", "Küresel sorunlar iş birliğiyle çözülür.", "", cizim=cz("konuşma balonu", "Zeynep'in düşüncesi", "kod (svg)")))

G[f"{T}_07"] = tablo_svg(["Sorun", "Bölgesel / Küresel", "Türkiye'nin katkısı"], [["", "", ""], ["", "", ""], ["", "", ""]], genis=[300, 220, 380], ust="Sorunlar tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"İklim değişikliği dünyanın her yerinde kuraklık ve sellerin artmasına yol açmaktadır; Türkiye bu sorunla mücadele için Paris İklim Anlaşması'nı onaylamıştır. Komşu bir ülkede yaşanan iç savaş nedeniyle milyonlarca insan yurdunu terk etmiş, Türkiye bu insanlara barınma ve sağlık hizmeti sunmuştur. Bir Asya ülkesinde yaşanan büyük selde Türkiye çadır, gıda ve ilaç göndermiştir.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki üç sorunu, bölgesel mi küresel mi olduklarını ve Türkiye'nin katkısını tabloya yazınız.", "İklim değişikliği · küresel · Paris İklim Anlaşması'nı onaylaması. İç savaş nedeniyle göç · bölgesel · barınma ve sağlık hizmeti. Asya ülkesindeki sel · bölgesel · çadır, gıda ve ilaç gönderilmesi. Her satır 4 puan: sorun 1, bölgesel/küresel 1, katkı 2. Sorun sütununda 'iç savaş' ya da 'göç' yazılması kabul edilir; göç için 'bölgesel' ya da 'küresel' yazılması kabul edilir.", 12, "b")],
            "kolay", "K3", f"gorseller/{T}_07.svg", "tablo", "Sorunlar etki alanına göre sınıflandırılır.", "", cizim=cz("tablo", "Sorunlar", "kod (svg)")))

S.append(OQ("Küresel sorunların çözümüne yalnızca devletler değil, okullar ve bireyler de katkı sağlayabilir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Okulunuzda küresel bir sorunun çözümüne katkı sağlamak için yapılabilecek ÜÇ çalışma yazınız. Her çalışmanın hangi küresel soruna yönelik olduğunu belirtiniz.", "Her çalışma 5 puan: uygulanabilir çalışma (3) + ilgili küresel sorun (2). Örnekler: atık ayrıştırma ve geri dönüşüm (çevre kirliliği); okul bahçesine ağaç dikme (küresel ısınma); su ve elektrik tasarrufu kampanyası (küresel ısınma, su kıtlığı); afet bölgeleri için yardım kampanyası (afetler, insani kriz); gıda israfını önleme (gıda sıkıntısı). Aynı çalışma iki kez yazılırsa bir kez puanlanır.", 15, "a")],
            "orta", "K7", None, "metin", "Bireyler de küresel sorunların çözümünde sorumluluk taşır.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
