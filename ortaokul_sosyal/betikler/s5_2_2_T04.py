from s5_2_2_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V02", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(Q("Görselde bir alanın önceki ve sonraki durumu verilmiştir.\n\nBu değişimin nedeni aşağıdakilerden hangisi olabilir?",
           ["Nüfus artışıyla konut ihtiyacının artması", "Bölgede şiddetli bir kuraklık yaşanması", "Ormanın kendiliğinden genişlemesi", "Bölgedeki dağların aşınması"], "A", "kolay", "Tip3j", "görselli + neden", "resim", f"gorseller/{T}_01.svg", "a",
           "Nüfus arttıkça yeni konutlar için doğal alanlar kullanılır.", "Ormanlık alana apartmanlar yapılmıştır; bu, konut ihtiyacının artmasıyla ilgilidir. Cevap A.",
           {"B": "Kuraklık apartman yapılmasına yol açmaz.", "C": "Orman küçülmüştür.", "D": "Görselde dağ yoktur."}, cizim=cz("önce/sonra", "Orman → konut (V02)")))

G[f"{T}_02"] = grafik_y("V06", ["1980", "1990", "2000", "2010", "2020"], "Bir ilçedeki orman alanı (bin dekar)", 10)
S.append(Q("Grafikte bir ilçedeki orman alanının yıllara göre değişimi verilmiştir.\n\nGrafiğe göre,\nI. Orman alanı her dönemde azalmıştır.\nII. 1990–2000 arasındaki azalma, 2010–2020 arasındaki azalmadan azdır.\nIII. Orman alanının azalması, yaban hayvanlarının yaşam alanlarını daraltmış olabilir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "orta", "Tip5a", "öncüllü + grafikli", "grafik", f"gorseller/{T}_02.svg", "c",
           "Ormanların azalması, ormanda yaşayan canlıları da etkiler.", "Çizgi sürekli inmiştir (I). 1990–2000 arası 2, 2010–2020 arası 1 bin dekar azalmıştır; II yanlıştır. Ormanlar azalınca hayvanların yaşam alanı daralır (III). Cevap C.",
           {"A": "III de çıkarılabilir.", "B": "II yanlıştır.", "D": "II yanlıştır."}, cizim=cz("çizgi grafik", "Orman 10-9-7-5-4 (V06)")))

G[f"{T}_03"] = vv("V07", bant={0: "1", 1: "2", 2: "3", 3: "4", 4: "Fabrika kuruldu"}, bant_kalin=True)
S.append(Q("Görselde bir ilçede fabrika kurulmasının sonuçları numaralı simgelerle gösterilmiştir. 1 işçiyi, 2 apartmanı, 3 otobüsü, 4 duman bulutunu göstermektedir.\n\nNumaralı sonuçlardan hangisi doğal çevrenin olumsuz etkilenmesiyle ilgilidir?",
           ["1", "2", "3", "4"], "D", "orta", "Tip4c", "görselli", "şema", f"gorseller/{T}_03.svg", "b",
           "Fabrika dumanı havayı kirleterek doğal çevreyi olumsuz etkiler.", "Gri bulut (4) hava kirliliğini gösterir; hava doğal bir unsurdur. Diğerleri beşerî sonuçlardır. Cevap D.",
           {"A": "İş imkânı beşerî bir sonuçtur.", "B": "Konut beşerî bir sonuçtur.", "C": "Ulaşım beşerî bir sonuçtur."}, cizim=cz("neden-sonuç şeması", "Fabrika (V07)")))

G[f"{T}_04"] = vv("V09", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görselde çevrenin değişmesine yol açan dört durum numaralandırılmıştır.\n\nAşırı yağışlar sonucunda akarsuların taşmasıyla oluşan durum hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "4"], "C", "kolay", "Tip4d", "görselli", "resim", f"gorseller/{T}_04.svg", "a",
           "Sel, aşırı yağışlarda akarsuların taşmasıyla oluşan doğal bir olaydır.", "3 numaralı görselde sokaklar ve araç su altında kalmıştır; bu, seldir. Cevap C.",
           {"A": "1'de yol ve araçlar vardır.", "B": "2'de fabrika vardır.", "D": "4'te heyelan vardır."}, cizim=cz("2×2", "Dört neden (V09)")))

G[f"{T}_05"] = vv("V13")
S.append(Q("Görselde bir ailenin yaşadığı değişim aşamalar hâlinde resimlerle gösterilmiş, alttaki kutular boş bırakılmıştır.\n\nKutulara soldan sağa yazılması gereken ifadeler aşağıdakilerin hangisinde doğru sıralanmıştır?",
           ["Fabrikada iş – Göç – Kentte ev – Köyde yaşam", "Köyde yaşam – Göç – Kentte ev – Fabrikada iş", "Köyde yaşam – Kentte ev – Göç – Fabrikada iş", "Göç – Köyde yaşam – Fabrikada iş – Kentte ev"], "B", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_05.svg", "ç",
           "Değişimler, neden-sonuç ilişkisi içinde birbirini izler.", "Taş köy evi köyde yaşamı, otobüs göçü, apartman kentte evi, fabrika işi gösterir. Cevap B.",
           {"A": "Sıra tersten yazılmıştır.", "C": "Göç, kentte ev edinmeden önce gelir.", "D": "Akış köyde yaşamla başlar."}, cizim=cz("akış", "4 resim, boş kutular (V13)")))

G[f"{T}_06"] = vv("V14", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(Q("Görselde, heyelan yaşanan bir yamacın önceki ve ağaçlandırma çalışmasından sonraki durumu verilmiştir.\n\nYamaçta heyelan olmasında etkili olabilecek insan kaynaklı neden aşağıdakilerden hangisidir?",
           ["Yamaçtaki ağaçların kesilmesi", "Yamaca fidan dikilmesi", "Yamaçta kar yağması", "Yamacın eğimli olması"], "A", "orta", "Tip3b", "görselli + neden", "resim", f"gorseller/{T}_06.svg", "a",
           "Ağaçların kesilmesi, toprağın tutunmasını zorlaştırarak heyelana yol açabilir.", "Ağaç kökleri toprağı tutar; ağaçlar kesilince toprak kayabilir. Bu, insan kaynaklı bir nedendir. Cevap A.",
           {"B": "Fidan dikmek heyelanı önler.", "C": "Kar yağışı doğal bir olaydır.", "D": "Eğim doğal bir özelliktir."}, cizim=cz("önce/sonra", "Heyelan → ağaçlandırma (V14)")))

G[f"{T}_07"] = vv("V15", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(Q("Görselde bir kıyı kesiminin önceki ve sonraki durumu verilmiştir.\n\nBu değişimden,\nI. kıyının doğal görünümü,\nII. deniz trafiği,\nIII. şehre gelen turist sayısı\n\nunsurlarından hangilerinin etkilenmesi beklenir?",
           ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D", "orta", "Tip4a", "görselli + öncüllü", "resim", f"gorseller/{T}_07.svg", "b",
           "Kıyılardaki yapılaşma ve limanlar hem doğal çevreyi hem de insan faaliyetlerini etkiler.", "Kayalık kıyının yerini yapılar almıştır (I). Yük gemisi deniz trafiğini (II), otel ve konutlar turist sayısını (III) etkiler. Cevap D.",
           {"A": "II ve III de etkilenir.", "B": "III de etkilenir.", "C": "I de etkilenir."}, cizim=cz("önce/sonra", "Kıyı (V15)")))

G[f"{T}_08"] = vv("V16", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True, yazi=KUZEY)
S.append(Q("Görselde bir akarsu vadisinin baraj yapılmadan önceki ve sonraki kuşbakışı görünümü verilmiştir. Turuncu kareler evleri göstermektedir.\n\nBu değişimin köyde yaşayanlar için ortaya çıkardığı sorun aşağıdakilerden hangisidir?",
           ["Köye yeni bir okul yapılması", "Evlerini bırakıp başka yere taşınmak zorunda kalmaları", "Tarlalarını sulayacak su bulamamaları", "Elektrik ihtiyaçlarının karşılanması"], "B", "orta", "Tip3c", "görselli + sonuç", "resim", f"gorseller/{T}_08.svg", "c",
           "Barajların olumlu sonuçlarının yanında yerleşim yerlerinin su altında kalması gibi olumsuz sonuçları da olabilir.", "Önce akarsu kenarındaki evler, baraj gölü oluşunca kenarlara taşınmıştır. Cevap B.",
           {"A": "Görselde okul yoktur ve bu bir sorun değildir.", "C": "Baraj gölü suyu artırır.", "D": "Elektrik üretimi olumlu bir sonuçtur."}, cizim=cz("kuşbakışı", "Baraj (V16)")))

G[f"{T}_09"] = vv("V17", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True, yazi=[(1463, 527, "TOPLANMA", 19), (1463, 552, "ALANI", 19)])
S.append(Q("Görselde bir mahallenin iki farklı zamandaki durumu verilmiştir.\n\nSonraki görselde yapılan düzenlemelerin temel amacı aşağıdakilerden hangisidir?",
           ["Mahalleye gelen turist sayısını artırmak", "Mahalledeki dükkân sayısını azaltmak", "Olası bir depremde can kaybını azaltmak", "Mahalledeki trafiği tamamen kaldırmak"], "C", "orta", "Tip3h", "görselli + amaç", "resim", f"gorseller/{T}_09.svg", "c",
           "Afet sonrası yapılan düzenlemeler, gelecekteki afetlerin zararını azaltmayı amaçlar.", "Hasarlı binanın yerine sağlam binalar yapılmış, toplanma alanı belirlenmiştir. Bu düzenlemeler depremde insanları korumak içindir. Cevap C.",
           {"A": "Düzenleme turizmle ilgili değildir.", "B": "Dükkânlarla ilgili bir düzenleme yoktur.", "D": "Trafik kaldırılmamıştır."}, cizim=cz("önce/sonra", "Deprem dönüşümü (V17)")))

G[f"{T}_10"] = vv("V18", bant={0: "Geçmişte", 1: "Bugün"}, bant_kalin=True)
S.append(Q("Görselde bir yerleşim yerindeki ulaşımın geçmişteki ve bugünkü durumu verilmiştir.\n\nBu değişimin türü ve değişen unsur aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Beşerî", "Ulaşım"], ["Doğal", "Ulaşım"], ["Beşerî", "Bitki örtüsü"], ["Doğal", "Yer şekilleri"]], "A", "kolay", "Tip4b", "görselli + sütunlu", "resim", f"gorseller/{T}_10.svg", "a",
           "İnsanların yaptığı değişimler beşerî değişimlerdir.", "Kağnının yerini insanların yaptığı tren yolu ve tren almıştır; bu beşerî bir değişimdir ve ulaşımı değiştirmiştir. Cevap A.",
           {"B": "Tren yolu insan yapısıdır; değişim beşerîdir.", "C": "Değişen unsur ulaşımdır.", "D": "Değişim doğal değildir."}, sutun=["Değişimin türü", "Değişen unsur"], cizim=cz("önce/sonra", "Ulaşım (V18)")))

G[f"{T}_11"] = vv("V19", bant={0: "Geçmişte", 1: "Bugün"}, bant_kalin=True)
S.append(Q("Görselde bir köydeki tarım çalışmalarının geçmişteki ve bugünkü durumu verilmiştir.\n\nTarımda makine kullanılmasının sonuçları arasında aşağıdakilerden hangisi <u>yer almaz</u>?",
           ["Ürünün daha hızlı toplanması", "Çiftçilerin daha fazla hayvan gücüne ihtiyaç duyması", "Ürünlerin pazara kolay taşınması", "Daha az insanla daha çok iş yapılması"], "B", "orta", "Tip3a", "görselli + olumsuz", "resim", f"gorseller/{T}_11.svg", "b",
           "Tarımda makineler, insan ve hayvan gücünün yerini almıştır.", "Traktör kullanılınca hayvan gücüne daha az ihtiyaç duyulur. Cevap B.",
           {"A": "Makineler hasadı hızlandırır.", "C": "Kamyon taşımayı kolaylaştırır.", "D": "Makineler iş gücünü azaltır."}, kok_tipi="olumsuz", cizim=cz("önce/sonra", "Tarım (V19)")))

G[f"{T}_12"] = tablo_svg(["Yıl", "Fabrika sayısı", "Tarım alanı (bin dekar)"], [["2000", "5", "80"], ["2010", "12", "65"], ["2020", "20", "50"]], genis=[240, 340, 420], ust="Bir ovadaki değişim")
S.append(Q("Tabloda bir ovadaki fabrika sayısı ile tarım alanının yıllara göre değişimi verilmiştir.\n\nTabloya göre aşağıdakilerden hangisi söylenebilir?",
           ["Fabrika sayısı azaldıkça tarım alanı azalmıştır.", "Fabrika sayısı ile tarım alanı birlikte artmıştır.", "Tarım alanı her dönemde 20 bin dekar azalmıştır.", "Fabrika sayısı arttıkça tarım alanı azalmıştır."], "D", "orta", "Tip5b", "tablolu", "tablo", f"gorseller/{T}_12.svg", "ç",
           "Sanayi alanlarının genişlemesi tarım alanlarını azaltabilir.", "Fabrika sayısı 5'ten 20'ye çıkarken tarım alanı 80'den 50 bin dekara inmiştir. Cevap D.",
           {"A": "Fabrika sayısı artmıştır.", "B": "Tarım alanı azalmıştır.", "C": "Azalma 15'er bin dekardır."}, cizim=cz("tablo", "Fabrika ve tarım alanı", "kod (svg)")))

S.append(Q("Zeynep, köyündeki değişimi araştırmış ve şu bilgileri elde etmiştir:\n\n• Köyün nüfusu son 20 yılda yarıya inmiştir.\n• Öğrenci kalmadığı için köy okulu kapanmıştır.\n• Gençlerin çoğu iş bulmak için kente gitmiştir.\n\nZeynep'in bu bilgilere dayanarak yazabileceği en uygun sonuç cümlesi aşağıdakilerden hangisidir?",
           ["Gençlerin iş için kente göç etmesi köyün nüfusunu azaltmış ve okulun kapanmasına yol açmıştır.",
            "Köy okulunun kapanması gençlerin kente gitmesine ve köyün nüfusunun da hızla artmasına yol açmıştır.",
            "Köyün nüfusu son yıllarda artmış, bu yüzden köye yeni bir okul yapılması gerekmiştir.",
            "Köyde yaşayan gençler kente gitmemiş, köydeki tarlalarda çalışmaya devam etmiştir."], "A", "zor", "Tip3k", "uzun şıklı + bağlam", "metin", None, "ç",
           "Değişimin neden ve sonuçları, elde edilen bilgilere dayanarak ifade edilmelidir.", "Neden: gençlerin göçü. Sonuçlar: nüfusun azalması ve okulun kapanması. Cevap A.",
           {"B": "Nüfus artmamış, azalmıştır.", "C": "Nüfus azalmıştır.", "D": "Gençler kente gitmiştir."}))

G[f"{T}_14"] = vv("V08", bant={0: "Dede", 1: "Can"})
S.append(Q("Görselde Can, köyünün geçmişini dedesinden dinlemekte ve eski bir fotoğrafa bakmaktadır.\n\nCan'ın edindiği bilgileri kullanarak yapabileceği en uygun çalışma aşağıdakilerden hangisidir?",
           ["Köyün yemeklerini anlatan bir şiir yazmak", "Köyün geçmişini ve bugününü karşılaştıran bir sunum hazırlamak", "Dedesinin en sevdiği renkleri listelemek", "Köyün hava durumunu bir hafta boyunca ölçmek"], "B", "kolay", "Tip1", "görselli + bağlam", "resim", f"gorseller/{T}_14.svg", "ç",
           "Elde edilen bilgiler, değişimi karşılaştıran sunum, poster veya yazılarla paylaşılabilir.", "Can'ın edindiği bilgiler köyün geçmişiyle ilgilidir; bunlar bugünle karşılaştırılarak değişim gösterilebilir. Cevap B.",
           {"A": "Yemekler değişimle ilgili değildir.", "C": "Renkler değişimle ilgili değildir.", "D": "Hava ölçümü geçmişle ilgili değildir."}, cizim=cz("sahne", "Dede ve Can (V08)")))

yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
