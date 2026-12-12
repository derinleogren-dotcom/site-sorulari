from s6_3_4_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = etiketle(vv("V01", isaret={3: "4", 4: "5"}, bant={0: ""}), [(1344, 478, 60, 50, "1"), (446, 581, 60, 50, "2"), (1064, 383, 60, 50, "3")])
S.append(OQ("Haritada XI-XIII. yüzyıllarda Anadolu'da önemli olayların yaşandığı yerler numaralarla gösterilmiştir. 1, 2 ve 3 numaralı yerlerdeki çapraz kılıçlar savaşları, 4 ve 5 numaralı sarı işaretler ise iki şehri göstermektedir. 4 numara İznik, 5 numara Konya'dır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "1, 2 ve 3 numaralı yerlerde yapılan savaşların adlarını yazınız.", "1 Malazgirt (2), 2 Miryokefalon (2), 3 Kösedağ (2).", 6, "a"),
             ("b", "4 ve 5 numaralı şehirlerin Türkiye Selçuklu Devleti için önemini açıklayınız. Başkentin bu iki şehir arasında neden değiştiğini yazınız.", "İkisi de Türkiye Selçuklularının başkentidir: önce İznik, sonra Konya (2). I. Haçlı Seferi sırasında İznik kaybedilince (1097) başkent Konya'ya taşınmıştır (4).", 6, "a")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Harita, olayların ve merkezlerin yerini gösterir.", "", cizim=cz("harita", "Olay yerleri (V01)")))

G[f"{T}_02"] = v03(["1071", "1075", "1176", "1243"], ["Malazgirt Savaşı", "Türkiye Selçuklu Devleti kuruldu", "Kösedağ Savaşı", "Miryokefalon Savaşı"])
S.append(OQ("Selin, XI-XIII. yüzyıllarda Anadolu'da yaşanan olaylarla bir zaman şeridi hazırlamıştır. Yıllar doğrudur ama iki olayın adı yanlış yere yazılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Yanlış yere yazılan iki olayı bulunuz ve her birinin doğru yılını yazınız.", "Miryokefalon Savaşı 1176'da (4), Kösedağ Savaşı 1243'te yapılmıştır (4). Yalnızca olayların yer değiştirdiğini belirtip yılları yazmayan cevap 4 puan alır.", 8, "a"),
             ("b", "Bu iki savaşın Anadolu'daki Türk varlığına etkisini birer cümleyle yazınız.", "Miryokefalon: Bizans Anadolu'yu geri alma umudunu kaybetti, Anadolu'nun Türk yurdu olduğu kesinleşti (2). Kösedağ: Türkiye Selçukluları Moğol egemenliğine girdi, devlet zayıfladı, beylikler güçlendi (2).", 4, "c")],
            "orta", "K1", f"gorseller/{T}_02.svg", "şema", "Zaman şeridindeki bilgiler kaynaklarla kontrol edilir.", "", cizim=cz("zaman şeridi", "Selin'in şeridi (V03)")))

G[f"{T}_03"] = vv("V06", bant={0: ""})
S.append(OQ("Haritada Türkiye Selçuklu Devleti döneminde kullanılan bir ticaret yolu, yol üzerindeki kervansaraylar ve Selçukluların aldığı üç liman şehri (sarı işaretler) gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haritadaki liman şehirlerinden Akdeniz kıyısındaki ikisini ve Karadeniz kıyısındakini adlarıyla yazınız.", "Akdeniz: Antalya (1), Alanya (1); Karadeniz: Sinop (2).", 4, "a"),
             ("b", "Yol üzerindeki kervansarayların işlevini açıklayınız.", "Tüccar ve yolcuların güvenle konaklaması, mallarının ve hayvanlarının korunması (4).", 4, "a"),
             ("c", "Türkiye Selçuklularının ticarete önem vermesinin Anadolu'nun Türkleşmesine etkisini yorumlayınız.", "Ticaret yolları boyunca şehirler büyümüş, Türkler bu şehirlere yerleşmiş, Türk-İslam kültürü yayılmıştır (4).", 4, "c")],
            "orta", "K15", f"gorseller/{T}_03.svg", "harita", "Ticaret yolları yerleşmeyi ve kültürün yayılmasını destekler.", "", cizim=cz("harita", "Ticaret yolu (V06)")))

G[f"{T}_04"] = vv("V09", bant={0: "Türkmen göçleri"})
S.append(OQ("Haritada XI. yüzyılda Türkmenlerin Horasan'dan Anadolu'ya göç yolları oklarla, Malazgirt kırmızı noktayla gösterilmiştir. İki öğrencinin yorumu şöyledir:\n\nAli: \"Türkmen göçleri olmasaydı, savaşlarda kazanılan zaferler Anadolu'yu tek başına Türkleştiremezdi.\"\nEce: \"Anadolu'nun Türkleşmesi yalnızca Malazgirt zaferiyle gerçekleşti.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Hangi öğrencinin yorumu tarihsel bilgilerle desteklenir?", "Ali (4).", 4, "c"),
             ("b", "Seçiminizi Türkmen göçlerinin sonuçlarıyla açıklayınız.", "Zaferler yolu açmış, ama Anadolu'yu yurt edinen Türkmenlerdir (2): Türk nüfusu artmış (2), yeni köy ve kasabalar kurulmuş, yer adları Türkçeleşmiş (2), Türk dili ve kültürü yayılmıştır (2). Ece'nin yorumunun neden eksik olduğunu belirten cevap da bu puanları alabilir.", 8, "c")],
            "orta", "K13", f"gorseller/{T}_04.svg", "harita", "Türkleşme, askerî zaferler ve göçlerin birlikte sonucudur.", "", cizim=cz("harita", "Türkmen göçü (V09)")))

G[f"{T}_05"] = tablo_svg(["", "1. örnek", "2. örnek"], [["Siyasi faaliyet", "", ""], ["Askerî mücadele", "", ""]], genis=[300, 330, 330], ust="Sınıflandırma tablosu")
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"1071'de Malazgirt Savaşı kazanıldı. 1075'te Süleyman Şah Türkiye Selçuklu Devleti'ni kurdu. Ardından Miryokefalon Savaşı'nda Bizans yenildi. 1220'de I. Alaaddin Keykubat, Venediklilerle bir ticaret antlaşması imzaladı.\"\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Metindeki dört olayı tablodaki uygun hücrelere yazınız.", "Siyasi faaliyet: Türkiye Selçuklu Devleti'nin kurulması, Venediklilerle ticaret antlaşması. Askerî mücadele: Malazgirt Savaşı, Miryokefalon Savaşı. Her doğru yerleştirme 3 puan.", 12, "b")],
            "kolay", "K3", f"gorseller/{T}_05.svg", "tablo", "Olaylar türlerine göre sınıflandırılır.", "", cizim=cz("tablo", "Sınıflandırma", "kod (svg)")))

S.append(OQ("Öğretmen, Haçlı Seferleri'nin Anadolu'ya etkisini sormuştur. Bora şöyle cevap vermiştir:\n\nBora: \"Haçlı Seferleri, Türklerin Anadolu'ya gelmesine yol açtı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bora'nın cevabı doğru mudur? Gerekçenizle açıklayınız.", "Hayır (2). Türkler XI. yüzyılın başından beri Anadolu'ya akınlar yapıyordu ve Malazgirt'ten (1071) sonra kalıcı olarak yerleşmeye başlamıştı; Haçlı Seferleri ise 1096'da, bundan sonra başlamıştır (4).", 6, "a"),
             ("b", "Haçlı Seferleri'nin Türkiye Selçuklu Devleti'ne gerçek etkisini açıklayınız.", "İznik kaybedilmiş, başkent Konya'ya taşınmıştır (3); Türklerin batıya ilerleyişi bir süre yavaşlamış, Türk devletleri Haçlılara karşı iş birliği yapmıştır (3).", 6, "c")],
            "orta", "K2", None, "metin", "Olayların sırası, neden-sonuç ilişkisini kurarken dikkate alınır.", ""))

G[f"{T}_07"] = kartlar([("Olay 1", "Malazgirt Savaşı", {}), ("Olay 2", "Miryokefalon Savaşı", {}), ("Olay 3", "Kösedağ Savaşı", {})], sutun=3, baslik="Üç savaş")
S.append(OQ("Kartlarda Anadolu'da yapılan üç savaş verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Bu savaşlardan hangisinin Anadolu'nun Türk yurdu olduğunu kesinleştirdiğini tahmin ediniz ve gerekçelendiriniz.\nTahminim: ______  Dayandığım bilgi: ______", "Olay 2, Miryokefalon (2). Bizans bu yenilgiden sonra Türkleri Anadolu'dan çıkarma umudunu kaybetmiştir (4).", 6, "a"),
             ("b", "Olay 3'ün Anadolu'daki Türk siyasi yapısına etkisini yorumlayınız.", "Türkiye Selçukluları Moğol egemenliğine girmiş, devlet zayıflamış (3); Anadolu'da yeni beylikler güçlenmiş, Türk varlığı bu beyliklerle sürmüştür (3).", 6, "c")],
            "orta", "K4", f"gorseller/{T}_07.svg", "kart", "Savaşlar sonuçlarına göre karşılaştırılır.", "", cizim=cz("kartlar", "Üç savaş", "kod (svg)")))

S.append(OQ("Aşağıda bir olay, model olarak verilmiştir.\n\nModel: Olay: Malazgirt Savaşı · Türü: Askerî mücadele · Türkleşmeye etkisi: Anadolu'nun kapıları Türklere açıldı.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de modele uygun olarak, biri siyasi faaliyet, biri askerî mücadele olan İKİ olay için \"Olay · Türü · Türkleşmeye etkisi\" yazınız. Malazgirt'i kullanmayınız.", "Her olay 8 puan: olay (2), doğru tür (2), etki (4). Siyasi örnekler: Türkiye Selçuklu Devleti'nin kurulması (Anadolu'da kalıcı Türk yönetimi), ilk beyliklerin kurulması, başkentin Konya'ya taşınması, ticaret antlaşmaları. Askerî örnekler: Miryokefalon (Anadolu'nun Türk yurdu olduğu kesinleşti), Antalya/Sinop/Alanya'nın alınması (ticaret, yerleşme), Haçlılara karşı savaşlar. Türü yanlış gösterilen şemada tür puanı (2) verilmez; Malazgirt'i kullanan şema puan almaz.", 16, "b")],
            "zor", "K18", None, "metin", "Olaylar türleri ve etkileriyle birlikte değerlendirilir.", ""))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
