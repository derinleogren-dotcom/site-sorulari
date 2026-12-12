from s6_3_4_ortak import *
G = {}; S = []; T = "O3"

G[f"{T}_01"] = etiketle(vv("V04", bant={0: "I. Haçlı Seferi'nin yolu"}), [(820, 395, 70, 50, "1"), (920, 515, 70, 50, "2"), (990, 740, 70, 50, "3")])
S.append(OQ("Haritada I. Haçlı Seferi'nde Haçlı ordularının izlediği yol gösterilmiştir. Yol üzerindeki sarı işaretler 1, 2 ve 3 numarayla gösterilen üç şehirdir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Haçlıların ulaşmak istediği son hedefin numarasını ve adını yazınız.", "3, Kudüs (2).", 2, "a"),
             ("b", "1 ve 2 numaralı şehirlerin adlarını yazınız.", "1 İstanbul (2), 2 Konya (2). 2 için İznik yazan cevap 1 puan alır.", 4, "a"),
             ("c", "Haçlı Seferleri'nin Türkiye Selçuklu Devleti'ne ve Anadolu'nun Türkleşmesine etkisini yorumlayınız.", "İznik kaybedilmiş, başkent Konya'ya taşınmıştır (3); Türklerin batıya ilerleyişi bir süre yavaşlamıştır (2); Türk devletleri ortak düşmana karşı iş birliği yapmış, Türk varlığı Orta Anadolu'da güçlenmiştir (3).", 8, "c")],
            "orta", "K5", f"gorseller/{T}_01.svg", "harita", "Haçlıların yolu Anadolu'dan geçtiği için Türk devletlerini etkilemiştir.", "", cizim=cz("harita", "Haçlı yolu (V04)")))

G[f"{T}_02"] = vv("V07")
S.append(OQ("Görselde bir kalenin önüne kurulmuş ordugâh, çadırlar ve sancaklar gösterilmiştir. İki öğrencinin yorumu şöyledir:\n\nNil: \"Görsel bir siyasi faaliyeti, örneğin iki devlet arasında antlaşma yapılmasını gösterir.\"\nUmut: \"Görsel bir askerî mücadeleyi, örneğin bir kalenin kuşatılmasını gösterir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görsel hangi öğrencinin yorumunu destekler? Görseldeki iki ipucuyla açıklayınız.", "Umut (2). İpuçları (her biri 2): kalenin önüne kurulan ordugâh / çadırlar, sancaklar, kale.", 6, "b"),
             ("b", "Kalelerin kuşatılıp alınmasının Anadolu'nun Türkleşmesine etkisini yorumlayınız.", "Kalesi alınan bölge Türk yönetimine geçer (3); çevreye Türkmenler yerleşir, cami ve medreseler yapılır, Türkleşme ve İslamlaşma kalıcı hâle gelir (5).", 8, "c")],
            "orta", "K13", f"gorseller/{T}_02.svg", "resim", "Bir görselden çıkarılan yorum görseldeki ipuçlarına dayanmalıdır.", "", cizim=cz("sahne", "Ordugâh (V07)")))

G[f"{T}_03"] = vv("V10", bant={0: ""})
S.append(OQ("Haritada Türkiye Selçuklu Devleti ile ilgili bir değişiklik kesikli okla gösterilmiştir. Okun başladığı kale simgesi İznik'i, bittiği kale simgesi Konya'yı göstermektedir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Okla gösterilen değişikliğin ne olduğunu tahmin ediniz ve tahmininizi gerekçelendiriniz.\nTahminim: ______  Dayandığım ipucu: ______", "Başkentin İznik'ten Konya'ya taşınması (3). İpucu: İki şehir de kale simgesiyle (yönetim merkezi) gösterilmiş, ok birinden ötekine uzanmaktadır (3).", 6, "a"),
             ("b", "Bu değişikliğin nedenini ve Konya'ya etkisini açıklayınız.", "Neden (4): I. Haçlı Seferi sırasında Haçlılar Bizans'la birlikte İznik'i almıştır (1097). Etkisi (4): Konya'da saray, cami, medrese yapılmış; şehir önemli bir Türk-İslam kültür merkezi olmuştur.", 8, "c")],
            "orta", "K4", f"gorseller/{T}_03.svg", "harita", "Başkent değişiklikleri dönemin koşullarıyla açıklanır.", "", cizim=cz("harita", "Başkent değişimi (V10)")))

G[f"{T}_04"] = v12(["Olay", "Tarih", "Sonuç"], {})
S.append(OQ("Aşağıdaki metni okuyunuz.\n\n\"1071'de Alparslan Malazgirt'te Bizans'ı yendi; Anadolu'nun kapıları Türklere açıldı. 1075'te Süleyman Şah, İznik merkezli Türkiye Selçuklu Devleti'ni kurdu. 1176'da II. Kılıç Arslan Miryokefalon'da Bizans'ı yendi; Bizans Anadolu'yu geri alma umudunu kaybetti. 1243'te Türkiye Selçukluları Kösedağ'da Moğollara yenildi.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Metindeki bilgileri kullanarak tablodaki boş hücreleri doldurunuz.", "1. satır: Malazgirt Savaşı · 1071 · Anadolu'nun kapıları açıldı. 2. satır: Türkiye Selçuklu Devleti'nin kurulması · 1075 · Anadolu'da İznik merkezli Türk devleti kuruldu. 3. satır: Miryokefalon Savaşı · 1176 · Bizans Anadolu'yu geri alma umudunu kaybetti. 4. satır: Kösedağ Savaşı · 1243 · Türkiye Selçukluları Moğollara yenildi (\"Moğol egemenliği başladı\" da kabul edilir). Her satır 3 puan (üç hücre doğruysa 3, iki hücre doğruysa 2, bir hücre doğruysa 1).", 12, "a"),
             ("b", "Tablodaki olaylardan hangisinin siyasi bir faaliyet olduğunu yazınız.", "Türkiye Selçuklu Devleti'nin kurulması (2).", 2, "b")],
            "orta", "K3", f"gorseller/{T}_04.svg", "tablo", "Metindeki bilgiler tabloya aktarılarak düzenlenir.", "", cizim=cz("tablo", "Olay tablosu (V12)")))

G[f"{T}_05"] = tablo_svg(["Beylik", "Kurulduğu bölge"], [["Saltuklular", "Erzurum ve çevresi"], ["Mengücekliler", "Erzincan ve Divriği"], ["Danişmentliler", "İzmir ve çevresi"], ["Artuklular", "Diyarbakır, Mardin, Hasankeyf"], ["Çaka Beyliği", "Sivas, Tokat, Kayseri"]], genis=[300, 480], ust="Oğuz'un tablosu")
S.append(OQ("Oğuz, Malazgirt Savaşı'ndan sonra kurulan ilk Türk beylikleriyle ilgili bir tablo hazırlamıştır. Tabloda iki hata vardır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Tablodaki iki hatayı bulunuz ve doğrularını yazınız.", "Danişmentliler İzmir'de değil Sivas, Tokat, Kayseri çevresinde kurulmuştur (4). Çaka Beyliği Sivas çevresinde değil İzmir'de kurulmuştur (4). \"İki beyliğin bölgeleri yer değiştirmiş\" diyen ve doğru eşleştiren cevap tam puan alır.", 8, "a"),
             ("b", "Danişmentlilerin Haçlı Seferleri sırasındaki rolünü ve bunun Anadolu'daki Türk varlığına etkisini açıklayınız.", "Danişmentliler Türkiye Selçuklularıyla birlikte Haçlılara karşı savaşmıştır (3); bu iş birliği Anadolu'daki Türk varlığının korunmasını sağlamıştır (3).", 6, "c")],
            "orta", "K1", f"gorseller/{T}_05.svg", "tablo", "Tablodaki bilgiler doğru kaynaklarla kontrol edilir.", "", cizim=cz("tablo", "Oğuz'un tablosu", "kod (svg)")))

S.append(OQ("1243'te Türkiye Selçukluları ile Moğollar arasında Kösedağ Savaşı yapılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Kösedağ Savaşı'nın İKİ sonucunu yazınız.", "Her sonuç 4 puan: Türkiye Selçukluları Moğol egemenliğine girdi; devlet zayıfladı; Anadolu'da beylikler güçlendi; Moğollardan kaçan Türkmenler batıya, uç bölgelerine yöneldi.", 8, "a"),
             ("b", "Bu sonuçlardan birinin Anadolu'daki Türk varlığına etkisini yorumlayınız.", "Uygun yorum (6): Selçuklu yönetimi zayıflasa da Türk beylikleri kurularak Türk varlığı sürmüş; Osmanlı gibi yeni devletler ortaya çıkmış; uçlara yığılan Türkmenler Türkleşmeyi batıya taşımıştır.", 6, "c")],
            "orta", "K7", None, "metin", "Yenilgiler de yeni siyasi yapıların ortaya çıkmasına yol açabilir.", ""))

G[f"{T}_07"] = kartlar([("Model", "Ben Antalya'yım. 1207'de Türkiye Selçukluları beni aldı. Akdeniz'e açılan bir kapı oldum; Selçuklu ticareti benim limanımla denize ulaştı.", {})], sutun=1, baslik="Şehir konuşuyor")
S.append(OQ("Kartta Antalya kendini tanıtmaktadır. Bu bir model örnektir.\n\nAşağıdaki soruyu cevaplayınız.",
            [("a", "Siz de Sinop, Konya ya da Malazgirt'ten birini seçiniz. Modele uygun olarak, seçtiğiniz yerin ağzından ÜÇ cümle yazınız: Hangi olayla tarihe geçtiği, bu olayın ne zaman ve kim tarafından gerçekleştirildiği, Anadolu'nun Türkleşmesine etkisi.", "Her cümle 5 puan (olay, zaman ve gerçekleştiren, Türkleşmeye etkisi) + tarihsel doğruluk 1 puan. Örnekler: Sinop 1214'te alındı, Karadeniz ticareti ve Kırım'a açılan kapı oldu. Konya, Haçlılar İznik'i alınca başkent oldu, Türk-İslam kültür merkezi oldu. Malazgirt'te 1071'de Alparslan Bizans'ı yendi, Anadolu'nun kapıları açıldı. Antalya'yı seçen cevap puan almaz.", 16, "c")],
            "zor", "K18", f"gorseller/{T}_07.svg", "kart", "Bir yerin tarihi, yaşanan olaylar ve etkileriyle anlatılır.", "", cizim=cz("bilgi kartı", "Şehir konuşuyor", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 3", OC, S, G, oyss=True)
