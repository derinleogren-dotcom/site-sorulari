from s7_3_1_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = v04()
S.append(OQ("Görselde Osmanlı Devleti'ndeki tımar sistemini anlatan bir döngü gösterilmiştir. Kale devleti, tarla toprağı, köylü toprağı işleyip vergi veren halkı, asker ise sipahiyi temsil etmektedir. Bir öğrenci şöyle demiştir:\n\nEmir: \"Tımar sistemi hem orduyu hem de tarımı güçlendirmiştir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Döngüdeki devlet, köylü ve sipahinin tımar sistemindeki görevlerini yazınız.", "Her doğru görev 2 puan. Devlet: toprağın sahibidir, vergi gelirini sipahiye verir. Köylü: toprağı işler, vergisini öder. Sipahi: vergiyle geçinir, atlı asker yetiştirir, savaşa katılır, köylüyü korur.", 6, "c"),
             ("b", "Emir'in yorumunu İKİ gerekçeyle destekleyiniz.", "Her gerekçe 4 puan. Ordu: sipahiler topraktan gelen vergiyle atlı asker yetiştirdiği için hazineye yük olmadan büyük bir ordu oluşmuştur. Tarım: sipahiler toprağın boş kalmamasını ve işlenmesini denetlediği için üretim sürmüştür. Yalnızca bir alan (ordu ya da tarım) iki kez açıklanırsa en çok 4 puan.", 8, "d")],
            "orta", "K13", f"gorseller/{T}_01.svg", "şema", "Tımar sistemi askerî ve ekonomik düzeni birlikte sağlamıştır.", "", cizim=cz("döngü", "Tımar (V04)")))

G[f"{T}_02"] = v05()
S.append(OQ("Haritada Akdeniz'deki bazı önemli noktalar numaralarla gösterilmiştir: 1 Preveze, 2 Rodos, 3 Cezayir, 4 Kıbrıs.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritada Afrika kıyısında bulunan noktayı daire içine alınız ve adını yazınız.", "3 numaralı nokta, Cezayir (2).", 2, "c"),
             ("b", "1538'de 1 numaralı noktada yaşanan olayı ve bu olayın Osmanlı Devleti için önemini açıklayınız.", "Preveze Deniz Savaşı'nda Osmanlı donanması Haçlı donanmasını yenmiştir (2). Önemi (4): Osmanlı'nın Akdeniz'deki deniz üstünlüğü güçlenmiş, deniz ticaret yolları ve kıyılar daha güvenli hâle gelmiştir.", 6, "d"),
             ("c", "Bu haritayla ilgili merak ettiğiniz konularla ilgili İKİ araştırma sorusu yazınız.", "Her uygun soru 3 puan. Örnek: \"Osmanlı donanması Akdeniz'de nasıl bu kadar güçlendi?\" \"Cezayir Osmanlı Devleti'ne nasıl bağlandı?\" \"Rodos ve Kıbrıs'ın fethi Osmanlı'ya ne kazandırdı?\" Haritayla ilgisiz soru puan almaz.", 6, "b")],
            "orta", "K15", f"gorseller/{T}_02.svg", "harita", "Deniz politikası Osmanlı'nın Akdeniz'de güçlenmesini sağlamıştır.", "", cizim=cz("harita", "Akdeniz (V05)")))

G[f"{T}_03"] = v08()
S.append(OQ("Görselde Osmanlı Devleti'ndeki loncalarda meslek eğitiminin basamakları temsilî olarak gösterilmiştir. Çırak için bir açıklama model olarak verilmiştir.\n\nModel: Çırak · Ustanın yanında mesleğin temel işlerini gözlemleyerek ve yaparak öğrenir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Siz de modele uygun olarak kalfa ve usta için birer açıklama yazınız.", "Her açıklama 5 puan. Kalfa: mesleği büyük ölçüde öğrenmiştir, ustaya yardım eder, çıraklara yol gösterir. Usta: mesleğin en deneyimli kişisidir, kendi dükkânını açabilir, çırak ve kalfa yetiştirir. Basamağa uymayan açıklama puan almaz.", 10, "c"),
             ("b", "Loncalardaki bu düzenli meslek eğitiminin Osmanlı Devleti'ne bir katkısını yazınız.", "Uygun katkı (4): nitelikli usta yetişmesi ve üretimin kaliteli olması; ticaretin ve ekonominin güçlenmesi; mesleklerin kuşaktan kuşağa aktarılması; toplumda düzen ve güven sağlanması.", 4, "d")],
            "kolay", "K18", f"gorseller/{T}_03.svg", "resim", "Loncalar meslek eğitimini düzenleyerek ekonomiye katkı sağlamıştır.", "", cizim=cz("basamak", "Çırak-kalfa-usta (V08)")))

G[f"{T}_04"] = v11(("", "", ""))
S.append(OQ("Görseldeki kartlarda Osmanlı Devleti'nin politikalarını temsil eden simgeler verilmiştir: 1 donanma (deniz politikası), 2 top gülleleri (askerî güç ve fetih), 3 kervansaray (ticaret), 4 sikke (ekonomi ve ticaret), 5 Rumeli'de kurulan köy (iskân), 6 halka tanınan haklara ilişkin belge (istimalet), 7 kale (fetih ve savunma), 8 tarla (tımar). Görselin altındaki boş kutular bu soruda kullanılmayacaktır.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Kartlardan Osmanlı Devleti'nin cihan devleti hâline gelmesinde sizce en etkili olan politikayı temsil eden bir kart seçiniz. Seçiminizi İKİ gerekçeyle savununuz. Ardından seçmediğiniz bir politikanın da önemli olduğunu gösteren bir cümle yazınız.\nSeçimim: ______", "Seçim (2). Her uygun gerekçe 4 puan (politikanın devlete katkısını açıklayan, tarihî örneğe dayanan gerekçe). Seçilmeyen bir politikanın önemini gösteren uygun cümle (4). Hangi kart seçilirse seçilsin gerekçeler uygunsa tam puan verilir. Gerekçesiz seçim puan almaz.", 14, "d")],
            "zor", "K4", f"gorseller/{T}_04.svg", "kart", "Politikaların etkisi gerekçeyle değerlendirilir.", "", cizim=cz("kartlar", "Politika kartları (V11)")))

G[f"{T}_05"] = sutun_grafik("Bir tımar bölgesindeki köylerin verdiği buğday vergisi (temsilî)", ["A köyü", "B köyü", "C köyü", "D köyü"], [120, 90, 150, 60], eksen="Buğday (kile)", ymax=160, adim=20, deger_yaz=True)
S.append(OQ("Grafikte bir sipahinin tımar bölgesindeki köylerin bir yılda verdiği buğday vergisi temsilî olarak gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "En çok ve en az vergi veren köyler arasındaki farkı bulunuz.", "C köyü (150) ile D köyü (60) arasındaki fark 90 kile (4). Yalnızca köyler doğru yazılırsa 2 puan.", 4, "c"),
             ("b", "100 kileden fazla vergi veren köyleri yazınız.", "A ve C köyleri (her biri 2 puan; yanlış köy eklenirse 1 puan düşülür).", 4, "c"),
             ("c", "Sipahinin topladığı bu vergileri tımar sisteminde ne için kullandığını açıklayınız.", "Uygun açıklama (6): sipahi bu gelirle hem kendi geçimini sağlar hem de atlı asker (cebelü) yetiştirip donatır; savaş zamanı bu askerlerle sefere katılır. Yalnızca 'geçimini sağlar' yazılırsa 3 puan.", 6, "d")],
            "orta", "K10", f"gorseller/{T}_05.svg", "grafik", "Tımar sisteminde vergi geliri askerî güce dönüşür.", "", cizim=cz("sütun grafik", "Buğday vergisi", "kod (svg)")))

S.append(OQ("Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan politikaları araştıracaksınız.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Bu politikalarla ilgili merak ettiğiniz ÜÇ konuyu yazınız. Her konu için bilgi toplayabileceğiniz bir kaynak belirtiniz.", "Her konu 5 puan: politikalarla ilgili açık bir merak konusu (3) + konuya uygun kaynak (2). Örnek: \"İskân politikasıyla Rumeli'ye kimler yerleştirildi?\" · tarih kitapları, arşiv belgeleri. \"Kervansaraylar ticareti nasıl kolaylaştırdı?\" · kervansaray ziyareti, müze. \"Osmanlı donanması nasıl güçlendi?\" · Kitab-ı Bahriye, deniz müzesi. Aynı konu iki kez yazılırsa bir kez puanlanır.", 15, "a")],
            "orta", "K7", None, "metin", "Araştırma merak edilen konunun tanımlanmasıyla başlar.", ""))

G[f"{T}_07"] = balonlar([("Efe", "Tımar sisteminde toprak sipahinin malıydı; sipahi istediği zaman toprağı satabilir ya da çocuğuna miras bırakabilirdi.", dict(kiz=False, giysi=PAL[2], sac=1))])
S.append(OQ("Görselde Efe'nin tımar sistemiyle ilgili düşüncesi verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Efe'nin düşüncesindeki yanlışlığı açıklayınız.", "Uygun açıklama (5): Tımar sisteminde toprağın mülkiyeti devlete aittir; sipahiye yalnızca toprağın vergi geliri verilir. Sipahi toprağı satamaz ve miras bırakamaz. Yalnızca 'toprak devletindir' yazılırsa 3 puan.", 5, "ç"),
             ("b", "Efe'nin düşüncesi doğru olsaydı, yani sipahiler toprağı satabilseydi ya da miras bırakabilseydi, Osmanlı Devleti hangi İKİ sorunla karşılaşırdı?", "Her uygun sorun 5 puan: topraklar parçalanır ve el değiştirirdi; görevini yapmayan sipahinin tımarı geri alınamaz, devletin otoritesi zayıflardı; asker yetiştirmeyen kişilerin eline geçen topraklar yüzünden ordu küçülürdü; vergi gelirleri düzenli toplanamazdı; toprak boş kalabilir, üretim azalabilirdi.", 10, "d")],
            "orta", "K2", f"gorseller/{T}_07.svg", "konuşma", "Tımar sisteminde toprak devletindir.", "", cizim=cz("konuşma balonu", "Efe'nin düşüncesi", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
