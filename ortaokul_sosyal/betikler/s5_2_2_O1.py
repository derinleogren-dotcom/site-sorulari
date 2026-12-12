from s5_2_2_ortak import *
G = {}; S = []; T = "O1"

G[f"{T}_01"] = vv("V01", bant={0: "Geçmişte", 1: "Bugün"}, bant_kalin=True)
S.append(OQ("Görselde bir yerleşim yerinin geçmişteki ve bugünkü görünümü verilmiştir.\n\nGörseli inceleyerek aşağıdaki soruları cevaplayınız.",
            [("a", "Görselde değişen ÜÇ unsuru yazınız.", "Konutlar (tek katlı taş evler → çok katlı apartmanlar), ulaşım aracı (kağnı → otobüs), toprak yol → asfalt yol, bahçeler ve tarlalar azalmış. Her doğru unsur 2 puan.", 6, "b"),
             ("b", "Bu değişime yol açmış olabilecek İKİ neden yazınız.", "Nüfusun artması, köyden kente göç, sanayi ve iş imkânları, yol yapılması vb. Her doğru neden 2 puan.", 4, "a"),
             ("c", "Bu değişimin bölgede yaşayanlar için bir olumsuz sonucunu yazınız.", "Yeşil alanların azalması, trafik ve gürültünün artması, kalabalık vb. Doğru sonuç 2 puan.", 2, "c")],
            "kolay", "K15 + K7", f"gorseller/{T}_01.svg", "görsel", "Beşerî çevredeki değişim; konut, ulaşım ve arazi kullanımında görülür.", "", cizim=cz("önce-sonra", "Köy → kent (V01)")))

G[f"{T}_02"] = grafik_y("V05", ["1980", "1995", "2010", "2025"], "Bir ilçenin nüfusu (bin kişi)", 12)
S.append(OQ("Grafikte bir ilçenin nüfusunun yıllara göre değişimi verilmiştir. Bu ilçede 1995 yılından sonra iki büyük fabrika açılmıştır.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "İlçenin nüfusu 1980 ile 2025 arasında kaç bin kişi artmıştır? İşlemle gösteriniz.", "11 − 3 = 8 bin kişi. İşlem 2, sonuç 2 puan.", 4, "c"),
             ("b", "Nüfusun en az arttığı dönemi yazınız.", "1980–1995 (2 bin kişi). Doğru cevap 2 puan.", 2, "c"),
             ("c", "Fabrikaların açılması ile nüfus artışı arasındaki ilişkiyi bir neden-sonuç cümlesiyle yazınız.", "Fabrikalar açıldığı için iş imkânı oluşmuş, iş bulmak isteyenler ilçeye göç etmiş ve nüfus artmıştır. Neden ve sonuç doğru bağlanmışsa tam puan.", 4, "ç"),
             ("ç", "Nüfus artışının ilçede yol açabileceği İKİ değişimi yazınız.", "Konut sayısı artar, yeni yollar ve okullar yapılır, tarım alanları azalır, trafik artar vb. Her doğru değişim 2 puan.", 4, "b")],
            "orta", "K10 + K13", f"gorseller/{T}_02.svg", "grafik", "Nüfus artışı, beşerî çevredeki birçok değişimin nedenidir.", "", cizim=cz("sütun grafiği", "3-5-8-11 (V05)")))

G[f"{T}_03"] = vv("V07", bant={0: "", 1: "", 2: "", 3: "", 4: "Fabrika kuruldu"}, bant_kalin=True)
S.append(OQ("Aşağıda bir kasabada fabrika kurulmasından sonra yaşananlar anlatılmıştır.\n\n\"Kasabaya kurulan fabrikada çalışmak için çevre köylerden birçok kişi geldi. Gelenler için yeni apartmanlar yapıldı. İşçileri taşımak için otobüs seferleri başladı. Ancak fabrika bacasından çıkan duman, kasabanın havasını kirletti.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Metinden yararlanarak görseldeki dört boş kutuya, her simgenin gösterdiği sonucu yazınız.", "İşçi: İş imkânı oluştu / göç arttı · Apartman: Konut ihtiyacı arttı · Otobüs: Ulaşım gelişti · Duman: Hava kirlendi. Her doğru kutu 2 puan.", 8, "ç"),
             ("b", "Bu sonuçlardan hangisi doğal çevrenin olumsuz etkilendiğini gösterir? Gerekçesiyle yazınız.", "Hava kirliliği. Hava doğal bir unsurdur ve dumanla kirlenmiştir. Gerekçeli cevap tam puan.", 3, "b"),
             ("c", "Hava kirliliğini azaltmak için fabrikaya bir öneri yazınız.", "Bacalara filtre takılması, temiz enerji kullanılması, çevreye ağaç dikilmesi vb.", 3, "c")],
            "orta", "K3 + K4", f"gorseller/{T}_03.svg", "şema", "Bir değişimin hem olumlu hem olumsuz sonuçları olabilir.", "", cizim=cz("neden-sonuç şeması", "Fabrika ve 4 boş kutu (V07)")))

G[f"{T}_04"] = vv("V12", bant={0: "Çiftçi", 1: "Dede", 2: ["Fabrika gelince", "sütümüzü fabrikaya", "satıyoruz."], 3: ["Ama bacadan çıkan", "duman meyve", "ağaçlarına zarar veriyor."]})
S.append(OQ("Görselde, köylerinin yakınına kurulan fabrika hakkında konuşan iki kişi verilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Konuşmalardan hangisi değişimin olumlu, hangisi olumsuz sonucunu anlatmaktadır?\n\nOlumlu: ______  Olumsuz: ______", "Olumlu: Çiftçi (sütü fabrikaya satabilme, gelir) · Olumsuz: Dede (dumanın ağaçlara zarar vermesi). Her doğru cevap 2 puan.", 4, "c"),
             ("b", "Konuşmalara göre fabrikanın köyde etkilediği bir doğal, bir beşerî unsuru yazınız.", "Doğal: hava, meyve ağaçları · Beşerî: hayvancılık / süt satışı, köylülerin geliri. Her doğru unsur 2 puan.", 4, "b"),
             ("c", "Sizce fabrikanın çevreye verdiği zararı azaltmak için ne yapılabilir? Gerekçesiyle yazınız.", "Bacaya filtre takılması, fabrikanın temiz enerji kullanması, çevresine ağaç dikilmesi vb. Öneri 2, gerekçe 2 puan.", 4, "c")],
            "orta", "K4 + K13", f"gorseller/{T}_04.svg", "görsel", "Beşerî faaliyetler doğal çevreyi değiştirir; değişimlerin sonuçları farklı açılardan değerlendirilir.", "", cizim=cz("diyalog", "Çiftçi ve dede (V12)")))

G[f"{T}_05"] = vv("V16", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True, yazi=KUZEY)
S.append(OQ("Görselde bir akarsu üzerinde baraj yapılmadan önceki ve yapıldıktan sonraki durum kuşbakışı gösterilmiştir.\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Baraj yapılınca değişen doğal unsuru yazınız.", "Akarsu (dere) önünde baraj gölü oluşmuş, akarsuyun yatağı göl altında kalmıştır.", 3, "b"),
             ("b", "Yön okundan yararlanarak baraj duvarının göle göre hangi yönde olduğunu yazınız.", "Güneyinde.", 2, "b"),
             ("c", "Barajın il halkına sağlayabileceği İKİ yararı yazınız.", "Tarlaların sulanması, elektrik üretilmesi, içme suyu sağlanması, taşkınların önlenmesi vb. Her doğru yarar 2 puan.", 4, "c"),
             ("ç", "Baraj gölünün altında kalan yerlerde yaşayanlar için İKİ olumsuz sonuç yazınız.", "Evlerin ve tarlaların su altında kalması, insanların başka yere göç etmek zorunda kalması, ağaçların yok olması vb. Her doğru sonuç 2,5 puan.", 5, "ç")],
            "orta", "K5 + K13", f"gorseller/{T}_05.svg", "harita", "Baraj gibi büyük yapılar hem doğal hem beşerî çevreyi değiştirir.", "", cizim=cz("kuşbakışı", "Baraj önce-sonra (V16)")))

S.append(OQ("Sınıfta Arda şöyle söylemiştir:\n\n\"Çevremizdeki bütün değişimlere insanlar neden olur. İnsan olmasaydı doğa hiç değişmezdi.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Arda'nın görüşü doğru mudur? Gerekçesiyle yazınız.", "Doğru değildir. Deprem, sel, heyelan, kuraklık gibi doğal olaylar da çevreyi değiştirir. Gerekçeli cevap tam puan.", 6, "a"),
             ("b", "İnsandan kaynaklanmayan ve çevreyi değiştiren İKİ doğal olay yazınız.", "Deprem, sel, heyelan, çığ, kuraklık, orman yangınının yıldırımla çıkması vb. Her doğru olay 2 puan.", 4, "a")],
            "kolay", "K2", None, "metin", "Çevredeki değişimin nedenleri doğal ve beşerî olabilir.", ""))

G[f"{T}_07"] = vv("V09", isaret={0: "1", 1: "2", 2: "3", 3: "4"}, bant={0: "Yol yapımı", 1: "Sanayi", 2: "Sel", 3: "Heyelan"})
S.append(OQ("Görselde çevrenin değişmesine yol açan dört durum numaralandırılarak verilmiştir.\n\nAşağıdaki tabloyu görselden yararlanarak doldurunuz.\n\nNo · Neden doğal mı, beşerî mi? · Bu nedenin çevrede yol açabileceği bir değişim\n1 · ______ · ______\n2 · ______ · ______\n3 · ______ · ______\n4 · ______ · ______",
            [("a", "Tablonun ikinci sütununu doldurunuz.", "1 beşerî, 2 beşerî, 3 doğal, 4 doğal. Her doğru 1 puan.", 4, "a"),
             ("b", "Tablonun üçüncü sütununu doldurunuz.", "Örnek: 1 ulaşım kolaylaşır / ağaçlar kesilir · 2 iş imkânı artar / hava kirlenir · 3 tarlalar ve evler zarar görür · 4 yollar kapanır, evler yıkılır. Her doğru değişim 2 puan.", 8, "ç")],
            "orta", "K3", f"gorseller/{T}_07.svg", "görsel", "Değişime neden olan unsurlar doğal ve beşerî olarak sınıflandırılabilir.", "", cizim=cz("2×2 görsel", "Yol, sanayi, sel, heyelan (V09)")))

G[f"{T}_08"] = vv("V20", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(OQ("Görselde bir ilin sanayi bölgesinin önceki ve sonraki durumu verilmiştir. Bir öğrenci bu değişim için şunu söylemiştir:\n\n\"Bu değişim, ilde yaşayan insanların sağlığını olumlu etkilemiştir.\"\n\nAşağıdaki soruları cevaplayınız.",
            [("a", "Öğrencinin yorumunu görselden İKİ kanıtla destekleyiniz.", "Dumanlı fabrika yerine güneş panelleri kurulmuş, hava kirliliği azalmış; çevreye ağaçlar dikilmiştir. Her doğru kanıt 3 puan.", 6, "c"),
             ("b", "Bu değişimin nedenini bir cümleyle yazınız.", "İnsanların temiz enerjiye yönelmesi / çevreyi koruma isteği / hava kirliliğini azaltma amacı.", 3, "a"),
             ("c", "Bu değişimden etkilenen bir doğal unsuru yazınız.", "Hava, bitki örtüsü (ağaçlar), toprak.", 3, "b")],
            "orta", "K13", f"gorseller/{T}_08.svg", "görsel", "İnsanlar çevreyi olumlu yönde de değiştirebilir.", "", cizim=cz("önce-sonra", "Fabrika → güneş paneli (V20)")))

yaz_set(KAZ, T, BAS + "OYSS 1", OC, S, G, oyss=True)
