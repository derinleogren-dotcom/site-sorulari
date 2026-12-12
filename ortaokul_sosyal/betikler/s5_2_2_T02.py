from s5_2_2_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V02", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(Q("Görselde bir alanın konut yapılmadan önceki ve sonraki durumu verilmiştir.\n\nGörseldeki değişimden en çok etkilenen doğal unsur aşağıdakilerden hangisidir?",
           ["Akarsular", "Bitki örtüsü", "Dağların yüksekliği", "Deniz kıyısı"], "B", "kolay", "Tip4d", "görselli", "resim", f"gorseller/{T}_01.svg", "b",
           "Yapılaşma, doğal bitki örtüsünü azaltabilir.", "Önce ormanlık olan alana sonra apartmanlar yapılmış, ağaçların çoğu kesilmiştir. Cevap B.",
           {"A": "Görselde akarsu yoktur.", "C": "Dağlar görselde yoktur.", "D": "Görselde deniz yoktur."}, cizim=cz("önce/sonra", "Orman → konut (V02)")))

G[f"{T}_02"] = grafik_y("V06", ["1980", "1990", "2000", "2010", "2020"], "Bir ilçedeki orman alanı (bin dekar)", 10)
S.append(Q("Grafikte bir ilçedeki orman alanının yıllara göre değişimi verilmiştir.\n\nGrafiğe göre 1980 ile 2020 yılları arasında orman alanı kaç bin dekar azalmıştır?",
           ["4", "5", "6", "7"], "C", "orta", "Tip5c", "grafikli", "grafik", f"gorseller/{T}_02.svg", "b",
           "Orman alanlarındaki azalma, grafik üzerinden izlenebilir.", "1980'de 10, 2020'de 4 bin dekardır. 10 − 4 = 6. Cevap C.",
           {"A": "2020 değeri 4'tür; azalma miktarı değildir.", "B": "10 − 4 = 6'dır.", "D": "10 − 4 = 6'dır."}, cizim=cz("çizgi grafik", "Orman 10-9-7-5-4 (V06)")))

G[f"{T}_03"] = vv("V03", isaret={0: "1", 1: "2", 2: "3"}, bant={0: "1. dönem", 1: "2. dönem", 2: "3. dönem"})
S.append(Q("Görselde bir yerin üç farklı dönemdeki görünümü verilmiştir.\n\nGörsele göre bu yerde tarım alanlarının azalmasına yol açan yapılar, ortaya çıkış sırasına göre aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Fabrika", "Apartmanlar"], ["Köy evi", "Fabrika"], ["Apartmanlar", "Fabrika"], ["Köy evi", "Apartmanlar"]], "A", "orta", "Tip3i", "görselli + sıralama", "resim", f"gorseller/{T}_03.svg", "a",
           "Sanayi ve yapılaşma tarım alanlarını azaltabilir.", "2. dönemde tarlanın yanına fabrika, 3. dönemde apartmanlar yapılmış ve tarla tamamen kaybolmuştur. Cevap A.",
           {"B": "Köy evi 1. dönemde tarlayla birlikte vardır.", "C": "Önce fabrika, sonra apartmanlar gelmiştir.", "D": "Köy evi tarlayı azaltmamıştır."}, sutun=["Önce", "Sonra"], cizim=cz("üç dönem", "Tarla → fabrika → apartman (V03)")))

G[f"{T}_04"] = vv("V08", bant={0: "Dede", 1: "Can"})
S.append(Q("Görselde Can, yaşadığı köyün geçmişini öğrenmek için dedesini dinlemekte ve duvardaki eski fotoğrafı incelemektedir.\n\nCan'ın köyündeki değişimi öğrenirken yararlandığı bilgi kaynakları aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["Gazete ve harita", "İnternet ve ansiklopedi", "Televizyon ve dergi", "Sözlü anlatım ve eski fotoğraf"], "D", "kolay", "Tip1", "görselli + bağlam", "resim", f"gorseller/{T}_04.svg", "ç",
           "Çevredeki değişim; büyüklerin anlattıkları, eski fotoğraflar ve belgelerle öğrenilebilir.", "Can dedesinin anlattıklarını dinlemekte (sözlü anlatım) ve eski fotoğrafa bakmaktadır. Cevap D.",
           {"A": "Görselde gazete ve harita kullanılmamaktadır.", "B": "İnternet kullanılmamaktadır.", "C": "Televizyon kullanılmamaktadır."}, cizim=cz("sahne", "Dede ve Can (V08)")))

G[f"{T}_05"] = vv("V13", bant={0: "Köyde yaşam", 1: "Göç", 2: "Kentte ev", 3: "Fabrikada iş"})
S.append(Q("Görselde Ahmet'in ailesinin yaşadığı değişim aşamalar hâlinde gösterilmiştir.\n\nGörsele göre ailenin göç etmesinin temel nedeni aşağıdakilerden hangisi olabilir?",
           ["Köyde deprem olması", "Kentte deniz bulunması", "Köydeki evin çok büyük olması", "Kentte iş bulma isteği"], "D", "orta", "Tip3j", "görselli + neden", "şema", f"gorseller/{T}_05.svg", "ç",
           "İş imkânları, insanların köyden kente göç etmesinin önemli nedenlerindendir.", "Akış, kentte fabrikada işle sona ermektedir; aile iş bulmak için göç etmiştir. Cevap D.",
           {"A": "Görselde deprem yoktur.", "B": "Görselde deniz yoktur.", "C": "Evin büyüklüğü göç nedeni olarak gösterilmemiştir."}, cizim=cz("akış", "Köy → göç → kent → iş (V13)")))

G[f"{T}_06"] = vv("V14", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(Q("Görselde, heyelan yaşanan bir yamaçta köylülerin yaptığı çalışmadan önceki ve sonraki durum verilmiştir.\n\nKöylülerin yaptığı çalışma ve bu çalışmanın amacı aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Ağaç dikmek", "Toprağın kaymasını önlemek"], ["Ağaç dikmek", "Tarla açmak"], ["Ev yapmak", "Heyelanı izlemek"], ["Yol yapmak", "Ulaşımı kolaylaştırmak"]], "A", "orta", "Tip3h", "görselli + çözüm", "resim", f"gorseller/{T}_06.svg", "c",
           "Ağaçlandırma, toprağı tutarak heyelan ve erozyonu azaltır.", "Sonraki görselde yamaca sıra sıra ağaç dikilmiştir. Ağaç kökleri toprağı tutar. Cevap A.",
           {"B": "Yamaçta tarla açılmamıştır.", "C": "Çalışma ev yapmak değildir.", "D": "Görselde yol yapılmamıştır."}, sutun=["Çalışma", "Amaç"], cizim=cz("önce/sonra", "Heyelan → ağaçlandırma (V14)")))

G[f"{T}_07"] = vv("V15", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True)
S.append(Q("Görselde bir kıyı kesiminin önceki ve sonraki durumu verilmiştir.\n\nKıyıdaki bu değişime yol açan beşerî faaliyetler aşağıdakilerden hangisinde birlikte verilmiştir?",
           ["Ormancılık ve hayvancılık", "Madencilik ve arıcılık", "Tarım ve balıkçılık", "Turizm ve deniz ticareti"], "D", "orta", "Tip3c", "görselli + neden", "resim", f"gorseller/{T}_07.svg", "a",
           "Kıyılarda turizm ve deniz ticareti, yapılaşmayı ve liman inşasını artırır.", "Sonraki görselde kıyıda büyük yapılar (otel, konut) ve yük gemisi vardır. Cevap D.",
           {"A": "Görselde orman ve hayvan yoktur.", "B": "Maden ve arı görselde yoktur.", "C": "Tarla görselde yoktur."}, cizim=cz("önce/sonra", "Doğal kıyı → yapılaşmış kıyı (V15)")))

G[f"{T}_08"] = vv("V17", bant={0: "Önce", 1: "Sonra"}, bant_kalin=True, yazi=[(1463, 527, "TOPLANMA", 19), (1463, 552, "ALANI", 19)])
S.append(Q("Görselde bir mahallenin iki farklı zamandaki durumu verilmiştir.\n\nGörseldeki değişimi en doğru açıklayan ifade aşağıdakilerden hangisidir?",
           ["Deprem sonrası hasarlı binaların yerine dayanıklı binalar yapılmış, toplanma alanı belirlenmiştir.",
            "Sel sonrası dere yatağı genişletilmiş, kıyıya yüksek duvarlar örülerek mahalle korunmuştur.",
            "Heyelan sonrası yamaçlara ağaç dikilmiş, evler daha güvenli bir yere taşınmıştır.",
            "Kuraklık sonrası yeni barajlar yapılmış, mahallede su tasarrufu çalışmaları başlatılmıştır."], "A", "zor", "Tip3k", "uzun şıklı + görselli", "resim", f"gorseller/{T}_08.svg", "ç",
           "Doğal afetler çevreyi değiştirir; insanlar da afet sonrası önlemlerle çevreyi yeniden düzenler.", "Önce çatlak, hasarlı bir bina; sonra yeni binalar ve yeşil toplanma alanı tabelası vardır. Cevap A.",
           {"B": "Görselde dere yoktur.", "C": "Görselde yamaç ve ağaçlandırma yoktur.", "D": "Görselde baraj yoktur."}, cizim=cz("önce/sonra", "Hasarlı bina → yeni binalar (V17)")))

G[f"{T}_09"] = vv("V19", bant={0: "Geçmişte", 1: "Bugün"}, bant_kalin=True)
S.append(Q("Görselde bir köydeki tarım çalışmalarının geçmişteki ve bugünkü durumu verilmiştir.\n\nBu değişimin çiftçilere sağladığı kolaylık aşağıdakilerden hangisidir?",
           ["Tarlaların daha küçük olması", "Hayvanların daha çok çalışması", "Ürünlerin elle toplanması", "Daha kısa sürede daha çok ürün alınması"], "D", "kolay", "Tip4c", "görselli + sonuç", "resim", f"gorseller/{T}_09.svg", "c",
           "Teknolojik araçlar tarımda üretimi hızlandırır.", "Kağnının yerini traktör ve kamyon almıştır; işler daha hızlı yapılır ve ürün kolayca taşınır. Cevap D.",
           {"A": "Tarlalar küçülmemiştir.", "B": "Bugün hayvan gücü yerine makine kullanılmaktadır.", "C": "Ürünler makineyle toplanır."}, cizim=cz("önce/sonra", "Kağnı → traktör (V19)")))

G[f"{T}_10"] = vv("V21", isaret={0: "2", 1: "4", 2: "1", 3: "3"})
S.append(Q("Görselde, kentlerin büyümesinin bazı sonuçları numaralandırılarak verilmiştir. Aşağıda bu sonuçlar harflerle gösterilmiştir.\n\na) Trafik sorununun artması\nb) Tarım alanlarının azalması\nc) Hava kirliliğinin artması\nd) Yeşil alanların azalması\n\nNumaralı görseller ile sonuçlar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-c, 2-a, 3-d, 4-b", "1-d, 2-a, 3-c, 4-b"], "C", "orta", "Tip2c", "görselli + eşleştirme", "resim", f"gorseller/{T}_10.svg", "b",
           "Kentleşme; trafik, kirlilik ve doğal alanların azalması gibi sonuçlar doğurur.", "1 dumanlı fabrika (c), 2 araç kalabalığı (a), 3 sık apartmanlar (d), 4 tarlanın yanındaki fabrika (b). Cevap C.",
           {"A": "1 dumanı, 2 trafiği gösterir.", "B": "3 yapılaşmayı, 4 tarlayı gösterir.", "D": "1 dumanı, 3 yapılaşmayı gösterir."}, cizim=cz("2×2", "Kentleşmenin sonuçları (V21)")))

S.append(Q("Bir ilde yeni bir havalimanı yapılmıştır.\n\nBu değişimden,\nI. şehre gelen turist sayısı,\nII. havalimanının yapıldığı yerdeki tarım arazileri,\nIII. denizlerin tuzluluğu\n\nunsurlarından hangilerinin etkilenmesi beklenir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip4a", "öncüllü + bağlam", "metin", None, "b",
           "Bir beşerî değişim, hem insanları hem de doğal çevreyi etkileyebilir.", "Havalimanı ulaşımı kolaylaştırarak turist sayısını (I), yapıldığı araziyi (II) etkiler. Denizlerin tuzluluğu etkilenmez. Cevap B.",
           {"A": "II de etkilenir.", "C": "III etkilenmez.", "D": "III etkilenmez."}))

G[f"{T}_12"] = daire_grafik("\"İlimizde son 20 yılda en çok ne değişti?\" anketi", ["Konutlar: 40 kişi", "Ulaşım: 30 kişi", "Tarım alanları: 20 kişi", "Ormanlar: 10 kişi"], [40, 30, 20, 10])
S.append(Q("Grafikte bir ilde 100 kişiye sorulan \"İlimizde son 20 yılda en çok ne değişti?\" sorusunun cevapları verilmiştir.\n\nGrafiğe göre insanların yaptığı yapılarla ilgili cevap veren (konutlar ve ulaşım) kişi sayısı kaçtır?",
           ["50", "60", "70", "80"], "C", "orta", "Tip5b", "grafikli + bağlam", "grafik", f"gorseller/{T}_12.svg", "ç",
           "Konutlar ve ulaşım beşerî unsurlardır; ormanlar doğal unsurdur.", "Konutlar 40, ulaşım 30 kişidir. 40 + 30 = 70. Cevap C.",
           {"A": "40 + 30 = 70'tir.", "B": "40 + 30 = 70'tir.", "D": "Tarım alanları da eklenmiştir."}, cizim=cz("daire grafiği", "40, 30, 20, 10", "kod (svg)")))

G[f"{T}_13"] = vv("V22", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görselde bir ülkede yapılan bazı ulaşım yatırımları numaralandırılarak verilmiştir.\n\nBu yatırımlardan hangisi yalnızca denize kıyısı olan bir ilde yapılabilir?",
           ["1", "2", "3", "4"], "B", "zor", "Tip3e", "görselli + koşul", "resim", f"gorseller/{T}_13.svg", "a",
           "Bir ilin göreceli konumu, orada yapılabilecek yatırımları etkiler.", "2 numaralı görselde gemi ve liman vardır; liman yalnızca kıyıda yapılabilir. Cevap B.",
           {"A": "Havalimanı kıyısı olmayan illerde de yapılabilir.", "C": "Demir yolu iç kesimlerde de yapılabilir.", "D": "Kara yolu her yerde yapılabilir."}, cizim=cz("2×2", "Ulaşım yatırımları (V22)")))

S.append(Q("Aşağıdakilerden hangisi, yaşadığımız yerdeki değişimi öğrenmek için başvurulabilecek bilgi kaynaklarından biri <u>değildir</u>?",
           ["Hayal ürünü bir masal kitabı", "Belediyenin eski fotoğraf arşivi", "Mahallenin yaşlılarıyla yapılan görüşme", "Aynı yere ait eski ve yeni haritalar"], "A", "orta", "Tip3a", "olumsuz", "metin", None, "ç",
           "Çevredeki değişim; fotoğraflar, haritalar, belgeler ve büyüklerle yapılan görüşmelerle öğrenilir.", "Masal kitapları hayal ürünüdür; gerçek değişimi göstermez. Cevap A.",
           {"B": "Eski fotoğraflar değişimi gösterir.", "C": "Yaşlılar geçmişi anlatabilir.", "D": "Haritalar değişimi gösterir."}, kok_tipi="olumsuz"))

yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
