from s5_2_2_ortak import *
G = {}; S = []; T = "O2"

G[f"{T}_01"] = vv("V02", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(OQ("Görselde bir kentin kenarındaki ormanlık alanın önceki ve sonraki durumu verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde yaşanan değişimi bir cümleyle açıklayınız.", "Ormanlık alanın büyük kısmı kesilmiş, yerine apartman ve ev yapılmıştır.", 3, "b"),
             ("b", "Bu değişimin doğal çevreye ÜÇ etkisini yazınız.", "Ağaçlar azalır, hayvanların yaşam alanı yok olur, hava kirliliği artar, toprak erozyona açık hâle gelir vb. Her doğru etki 2 puan.", 6, "c"),
             ("c", "Ormanın konut alanına dönüşmesinin bir nedenini yazınız.", "Nüfusun artması / göç / konut ihtiyacının artması.", 3, "a")],
            "kolay", "K7", f"gorseller/{T}_01.svg", "görsel", "Konut ihtiyacının artması, orman gibi doğal alanların azalmasına yol açabilir.", "", cizim=cz("önce-sonra", "Orman → konut (V02)")))

G[f"{T}_02"] = grafik_y("V06", ["1980", "1990", "2000", "2010", "2020"], "Bir ilçedeki orman alanı (bin dekar)", 10)
S.append(OQ("Grafikte bir ilçedeki orman alanının yıllara göre değişimi verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Orman alanı 1980 ile 2020 arasında kaç bin dekar azalmıştır? İşlemle gösteriniz.", "10 − 4 = 6 bin dekar. İşlem 2, sonuç 2 puan.", 4, "c"),
             ("b", "Orman alanının en çok azaldığı iki dönemi yazınız.", "1990–2000 (2 bin dekar) ve 2000–2010 (2 bin dekar). Her doğru dönem 2 puan.", 4, "c"),
             ("c", "Orman alanının azalmasına yol açmış olabilecek bir doğal, bir beşerî neden yazınız.", "Doğal: orman yangını (yıldırım), kuraklık, böcek zararı · Beşerî: ağaç kesimi, konut, yol veya fabrika yapımı. Her doğru neden 3 puan.", 6, "a")],
            "orta", "K10", f"gorseller/{T}_02.svg", "grafik", "Grafiklerdeki artış ve azalışlar çevredeki değişimi gösterir.", "", cizim=cz("çizgi grafik", "10-9-7-5-4 (V06)")))

G[f"{T}_03"] = vv("V10", bant={0: "Geçmiş", 1: "Bugün"}, bant_kalin=True)
S.append(OQ("Görseldeki tabloda bir ilçenin geçmişteki ve bugünkü durumu simgelerle gösterilmiştir. Zeynep tabloyu inceleyerek şu notları almıştır:\n\n1. Ormanlık alanlar artmıştır.\n2. Konut sayısı 3 katına çıkmıştır.\n3. Fabrika sayısında bir değişiklik olmamıştır.\n4. Otobüs sayısı artmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Zeynep'in notlarındaki İKİ hatayı bulup doğrularını yazınız.", "1. not yanlış: ormanlık alanlar azalmıştır (6 → 2). 3. not yanlış: fabrika sayısı artmıştır (0 → 2). Her hata ve doğrusu 4 puan.", 8, "b"),
             ("b", "Tablodaki değişimler arasında neden-sonuç ilişkisi kuran bir cümle yazınız.", "Örnek: Konut sayısı arttığı için ormanlık alanlar azalmıştır. / Fabrikalar kurulunca nüfus ve otobüs sayısı artmıştır. Doğru ilişki tam puan.", 6, "ç")],
            "orta", "K1 + K13", f"gorseller/{T}_03.svg", "tablo", "Değişimler birbirine bağlıdır; bir değişim başka değişimlere neden olur.", "", cizim=cz("simge tablosu", "Geçmiş-bugün (V10)")))

G[f"{T}_04"] = vv("V13", bant={0: "Köyde yaşam", 1: "Göç", 2: "Kentte ev", 3: "Fabrikada iş"})
S.append(OQ("Görselde bir ailenin yaşamındaki değişim, sırasıyla dört kutuda gösterilmiştir. Öğretmen bu akışı şöyle anlatmıştır:\n\n\"Aile köyde yaşıyordu. İş bulmak için kente göç etti. Kentte bir apartman dairesine yerleşti. Baba kentteki fabrikada işe başladı.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Öğretmenin anlatımını örnek alarak, siz de yaşadığınız ilde gerçekleşmiş ya da gerçekleşebilecek bir değişimi DÖRT basamaklı bir neden-sonuç zinciriyle yazınız.", "Örnek: Köye yol yapıldı → Ulaşım kolaylaştı → Ürünler kente kolay taşındı → Çiftçilerin geliri arttı. Her doğru ve birbirine bağlı basamak 2 puan.", 8, "ç"),
             ("b", "Akıştaki göçün köy üzerindeki bir etkisini yazınız.", "Köyün nüfusu azalır, tarlalar boş kalır, köyde yaşlı nüfus artar vb.", 4, "c")],
            "orta", "K18", f"gorseller/{T}_04.svg", "şema", "Bir değişim zincirleme olarak başka değişimlere yol açabilir.", "", cizim=cz("akış şeması", "Köy → göç → kent → fabrika (V13)")))

G[f"{T}_05"] = vv("V14", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(OQ("Görselde bir köyde yaşanan heyelan ve sonrasında yapılan çalışma gösterilmiştir. Muhtar, heyelan tehlikesine karşı köylülere üç seçenek sunmuştur:\n\nI. Yamaca beton duvar örmek\nII. Yamacı ağaçlandırmak\nIII. Yamaçtaki evleri başka yere taşımak\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Görselde hangi seçeneğin uygulandığını yazınız ve görselden bir kanıt gösteriniz.", "II. seçenek; sonraki görselde yamaca sıra sıra ağaç dikilmiştir.", 4, "c"),
             ("b", "Sizce en uygun seçenek hangisidir? Seçiminizi iki gerekçeyle açıklayınız.", "Gerekçeli her seçim kabul edilir. Örnek (II): Ağaç kökleri toprağı tutar, doğaya zarar vermez, ucuzdur. Seçim 2, her gerekçe 2 puan.", 6, "c"),
             ("c", "Heyelanın nedeni doğal mı, beşerî mi olabilir? Birer örnekle yazınız.", "Her ikisi de olabilir: yoğun yağış (doğal), yamaçtaki ağaçların kesilmesi (beşerî).", 2, "a")],
            "orta", "K4", f"gorseller/{T}_05.svg", "görsel", "Doğal afetlerin etkileri insanların aldığı önlemlerle azaltılabilir.", "", cizim=cz("önce-sonra", "Heyelan → ağaçlandırma (V14)")))

G[f"{T}_06"] = vv("V17", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True, yazi=[(1463, 527, "TOPLANMA", 19), (1463, 552, "ALANI", 19)])
S.append(OQ("Görselde bir mahallenin depremde hasar gördükten hemen sonraki durumu (Önce) ve yeniden yapılanmadan sonraki durumu (Sonra) verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Sonraki görselde, mahallede yapılan İKİ değişikliği bulup yazınız.", "Hasarlı binaların yerine yeni ve sağlam apartmanlar yapılmış; toplanma alanı tabelası konmuştur. Her doğru değişiklik 3 puan.", 6, "b"),
             ("b", "Toplanma alanının ne işe yaradığını açıklayınız.", "Deprem gibi afetlerden sonra insanların güvenle toplanıp yardım beklediği açık alandır.", 3, "c"),
             ("c", "Binaların hasar görmesine yol açan neden doğal mı, beşerî mi? Gerekçesiyle yazınız.", "Doğal; deprem doğal bir olaydır. Gerekçeli cevap tam puan.", 3, "a")],
            "kolay", "K15", f"gorseller/{T}_06.svg", "görsel", "Doğal afetler çevreyi değiştirir; insanlar afetlere karşı önlem alır.", "", cizim=cz("önce-sonra", "Deprem ve toplanma alanı (V17)")))

G[f"{T}_07"] = vv("V18", bant={0: "Geçmişte", 1: "Bugün"}, bant_kalin=True)
S.append(OQ("Görselde bir ilçenin ulaşımının geçmişteki ve bugünkü durumu verilmiştir. Aşağıda bu ilçeyle ilgili eski bir gazete haberi verilmiştir:\n\n\"İLÇEMİZE DEMİR YOLU GELDİ\nUzun süren çalışmalar sonunda ilçemize demir yolu ulaştı. Artık buğday ve pancarımız kağnılarla günlerce değil, trenle birkaç saatte büyük şehirlere taşınacak. Çiftçilerimiz büyük sevinç yaşıyor.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Habere göre ilçede değişime neden olan unsur nedir?", "Demir yolunun yapılması (tren yolu).", 3, "a"),
             ("b", "Haberden yararlanarak bu değişimden etkilenen İKİ unsuru yazınız.", "Tarım ürünlerinin taşınması, ulaşım süresi, çiftçilerin geliri, ticaret. Her doğru unsur 2 puan.", 4, "b"),
             ("c", "Demir yolunun gelmesinin ilçeye, haberde yazmayan bir olumlu ve bir olumsuz etkisini yazınız.", "Olumlu: yolcu taşımacılığı kolaylaşır, turist gelir, iş imkânı artar · Olumsuz: gürültü, yol yapımı için arazilerin kullanılması vb. Her doğru etki 2,5 puan.", 5, "c")],
            "orta", "K8", f"gorseller/{T}_07.svg", "belge", "Ulaşımdaki gelişmeler ekonomik ve sosyal hayatı değiştirir.", "", cizim=cz("önce-sonra", "Kağnı → tren (V18)")))

G[f"{T}_08"] = tablo_svg(["Unsur", "2005", "2025"], [["Orman alanı (km²)", "400", "250"], ["Konut sayısı (bin)", "20", "55"], ["Fabrika sayısı", "8", "30"], ["Göl alanı (km²)", "30", "18"]], genis=[400, 300, 300], ust="Bir ildeki değişim")
S.append(OQ("Tabloda bir ildeki bazı unsurların 2005 ve 2025 yıllarındaki durumu verilmiştir. Bir öğrenci değişimleri aşağıdaki sembollerle kodlamaktadır:\n\n↑ : artmış · ↓ : azalmış\nD : doğal unsur · B : beşerî unsur\n\nÖrnek: \"Fabrika sayısı: ↑ B\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Orman alanı, konut sayısı ve göl alanı için kodları yazınız.", "Orman alanı: ↓ D · Konut sayısı: ↑ B · Göl alanı: ↓ D. Her doğru kod 2 puan.", 6, "b"),
             ("b", "Tablodaki değişimlerden ikisi arasında bir neden-sonuç ilişkisi kurunuz.", "Örnek: Konut ve fabrika sayısı arttığı için orman alanı azalmıştır / Fabrikalar ve konutlar daha çok su kullandığı için göl alanı küçülmüştür. Doğru ilişki tam puan.", 6, "ç")],
            "orta", "K9 + K10", f"gorseller/{T}_08.svg", "tablo", "Beşerî unsurlardaki artış, doğal alanların azalmasına yol açabilir.", "", cizim=cz("tablo", "İl 2005/2025", "kod (svg)")))

yaz_set(KAZ, T, BAS + "OYSS 2", OC, S, G, oyss=True)
