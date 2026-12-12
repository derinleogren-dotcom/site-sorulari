from s5_2_2_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V22", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görselde bazı ulaşım yatırımları numaralandırılarak verilmiştir.\n\nNumaralı yatırımlardan hangileri kara ulaşımıyla ilgilidir?",
           ["1 ve 2", "1 ve 3", "2 ve 4", "3 ve 4"], "D", "kolay", "Tip4c", "görselli", "resim", f"gorseller/{T}_01.svg", "a",
           "Ulaşım; kara, demir, hava ve deniz yoluyla yapılır.", "3 numaralı görselde tren (demir yolu), 4 numaralıda kamyon ve otobüs (kara yolu) vardır; ikisi de karada yapılan ulaşımdır. Cevap D.",
           {"A": "1 hava, 2 deniz ulaşımıdır.", "B": "1 hava ulaşımıdır.", "C": "2 deniz ulaşımıdır."}, cizim=cz("2×2", "Ulaşım yatırımları (V22)")))

G[f"{T}_02"] = vv("V21", isaret={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görselde, kentlerin büyümesinin bazı sonuçları numaralandırılarak verilmiştir.\n\nNumaralı sonuçlardan hangisi ildeki tarım ürünlerinin üretimini en çok azaltabilir?",
           ["1", "2", "3", "4"], "B", "orta", "Tip3e", "görselli + sonuç", "resim", f"gorseller/{T}_02.svg", "b",
           "Tarım alanlarına fabrika ve konut yapılması tarım üretimini azaltır.", "2 numaralı görselde buğday tarlasının yanına fabrika kurulmuştur; tarla alanı küçülür. Cevap B.",
           {"A": "Trafik tarım üretimini doğrudan azaltmaz.", "C": "Hava kirliliği tarlanın yok olmasına yol açmaz.", "D": "4'te tarla yoktur."}, cizim=cz("2×2", "Kentleşmenin sonuçları (V21)")))

G[f"{T}_03"] = vv("V03", isaret={0: "1", 1: "2", 2: "3"}, bant={0: "1. dönem", 1: "2. dönem", 2: "3. dönem"})
S.append(Q("Görselde bir yerin üç farklı dönemdeki görünümü verilmiştir.\n\n1. dönemden 3. döneme gelindiğinde burada yaşayanların temel geçim kaynağı nasıl değişmiş olabilir?",
           [["Sanayi", "Tarım"], ["Balıkçılık", "Tarım"], ["Tarım", "Sanayi"], ["Hayvancılık", "Balıkçılık"]], "C", "orta", "Tip3b", "görselli + sütunlu", "resim", f"gorseller/{T}_03.svg", "b",
           "Çevredeki değişim, insanların geçim kaynaklarını da değiştirir.", "1. dönemde buğday tarlası (tarım), 3. dönemde fabrika ve apartmanlar (sanayi) vardır. Cevap C.",
           {"A": "Sıra tersten yazılmıştır.", "B": "Görselde balıkçılık yoktur.", "D": "Görselde hayvancılık ve balıkçılık yoktur."}, sutun=["1. dönem", "3. dönem"], cizim=cz("üç dönem", "V03")))

G[f"{T}_04"] = vv("V23", bant={0: "Esnaf", 1: "Ece", 2: "Kerem", 3: ["Eskiden bu caddede bisikletle", "gezerdik. Şimdi araçlardan", "geçilmiyor."]})
S.append(Q("Görselde Ece ve Kerem'in mahallelerindeki bir esnafla konuştuğu an verilmiştir.\n\nEsnafın anlattığı değişimin nedeni aşağıdakilerden hangisidir?",
           ["Araç sayısının artması", "Caddenin genişletilmesi", "Bisiklet yollarının yapılması", "Mahallenin nüfusunun azalması"], "A", "kolay", "Tip3j", "görselli + bağlam", "konuşma", f"gorseller/{T}_04.svg", "a",
           "Araç sayısının artması kentlerde trafik sorununa yol açar.", "Esnaf, caddenin araçlardan geçilmez olduğunu söylemiştir; araç sayısı artmıştır. Cevap A.",
           {"B": "Genişletme trafiği azaltır.", "C": "Bisiklet yolu bisiklet kullanımını kolaylaştırır.", "D": "Nüfus azalsa trafik azalırdı."}, cizim=cz("sahne", "Esnafla görüşme (V23)")))

G[f"{T}_05"] = tablo_svg(["Yıl", "Köylerde yaşayanlar (%)", "Kentlerde yaşayanlar (%)"], [["1980", "60", "40"], ["2000", "40", "60"], ["2020", "25", "75"]], genis=[200, 400, 400], ust="Bir ilin nüfusunun dağılımı")
S.append(Q("Tabloda bir ilin nüfusunun köylerde ve kentlerde yaşayanlara göre dağılımı verilmiştir.\n\nTabloya göre,\nI. Kentlerde yaşayanların oranı her dönemde artmıştır.\nII. 2000 yılında köylerde ve kentlerde yaşayanların oranı eşittir.\nIII. Bu ilde köyden kente göç yaşanmış olabilir.\n\nyargılarından hangilerine ulaşılabilir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "orta", "Tip5a", "öncüllü + tablolu", "tablo", f"gorseller/{T}_05.svg", "ç",
           "Köyden kente göç, kentlerin büyümesine ve köylerin nüfusunun azalmasına yol açar.", "Kentlerde yaşayanlar %40 → %60 → %75 olmuştur (I). 2000'de oranlar %40 ve %60'tır, eşit değildir (II yanlış). Köylerin oranı azalmıştır; göç yaşanmış olabilir (III). Cevap C.",
           {"A": "III de çıkarılabilir.", "B": "II yanlıştır.", "D": "II yanlıştır."}, cizim=cz("tablo", "Köy/kent nüfusu", "kod (svg)")))

G[f"{T}_06"] = kavram("Kıyıya liman yapıldı", [("Sonuç", "Ticaret arttı"), ("Sonuç", "İş imkânı oluştu"), ("Sonuç", "Deniz suyu kirlendi"), ("Sonuç", "Ulaşım kolaylaştı")])
S.append(Q("Görselde bir ilde kıyıya liman yapılmasının bazı sonuçları verilmiştir.\n\nBu sonuçlardan hangisi limanın doğal çevreye etkisini göstermektedir?",
           ["Deniz suyu kirlendi.", "Ticaret arttı.", "İş imkânı oluştu.", "Ulaşım kolaylaştı."], "A", "kolay", "Tip3g", "görselli + sınıflandırma", "şema", f"gorseller/{T}_06.svg", "b",
           "Beşerî değişimler doğal çevreyi de etkiler.", "Deniz doğal bir unsurdur; gemi trafiği ve atıklar deniz suyunu kirletebilir. Diğerleri beşerî sonuçlardır. Cevap A.",
           {"B": "Ticaret beşerî bir unsurdur.", "C": "İş imkânı beşerîdir.", "D": "Ulaşım beşerîdir."}, cizim=cz("kavram haritası", "Liman ve 4 sonuç", "kod (svg)")))

S.append(Q("Bir ilde, verimli bir ovaya sanayi bölgesi kurulması planlanmaktadır. Ovada çiftçilik yapan Hasan Bey bu plana karşı çıkmaktadır.\n\nHasan Bey'in karşı çıkmasının en güçlü gerekçesi aşağıdakilerden hangisi olabilir?",
           ["Sanayi bölgesinin ilde yeni iş imkânları oluşturacağı ve gençlerin ilde kalacağı",
            "Verimli tarım topraklarının yok olacağı ve tarım ürünlerinin azalacağı",
            "Ovaya ulaşımın kolaylaşacağı ve ürünlerin pazara daha hızlı ulaşacağı",
            "Sanayi bölgesi sayesinde ildeki işletmelerin ve dükkânların artacağı"], "B", "zor", "Tip3k", "uzun şıklı + bağlam", "metin", None, "c",
           "Bir değişim farklı kişiler tarafından farklı biçimlerde değerlendirilebilir.", "Çiftçi için en önemli kayıp, verimli tarım topraklarının sanayiye açılmasıdır. Diğer seçenekler planı destekleyen gerekçelerdir. Cevap B.",
           {"A": "Bu, planı destekleyen bir gerekçedir.", "C": "Bu, planı destekleyen bir gerekçedir.", "D": "Bu, planı destekleyen bir gerekçedir."}))

G[f"{T}_08"] = daire_grafik("Bir ilde hava kirliliğinin kaynakları", ["Fabrikalar: %45", "Araçlar: %35", "Evlerde ısınma: %20"], [45, 35, 20])
S.append(Q("Grafikte bir ilde hava kirliliğine yol açan kaynakların payları verilmiştir.\n\nGrafiğe göre ildeki hava kirliliğini en çok azaltacak önlem aşağıdakilerden hangisidir?",
           ["Araçların daha az kullanılması", "Evlerde daha temiz yakıt kullanılması", "Kente yeni yollar yapılması", "Fabrika bacalarına filtre takılması"], "D", "orta", "Tip5d", "grafikli + çözüm", "grafik", f"gorseller/{T}_08.svg", "c",
           "Sorunun en büyük kaynağına yönelik önlemler en etkili sonucu verir.", "Kirliliğin en büyük kaynağı fabrikalardır (%45). Bacalara filtre takmak en çok azalma sağlar. Cevap D.",
           {"A": "Araçların payı %35'tir; fabrikalardan azdır.", "B": "Isınmanın payı %20'dir.", "C": "Yeni yollar araç sayısını artırabilir."}, cizim=cz("daire grafiği", "45, 35, 20", "kod (svg)")))

G[f"{T}_09"] = akis([("1", "Kuraklık oldu"), ("2", "?"), ("3", "Çiftçiler gelir kaybetti"), ("4", "Bazı aileler kente göç etti")])
S.append(Q("Görselde bir köyde yaşanan değişimin aşamaları neden-sonuç ilişkisine göre sıralanmıştır. 2. aşama boş bırakılmıştır.\n\n2. aşamaya aşağıdakilerden hangisi yazılmalıdır?",
           ["Tarım ürünleri azaldı", "Köye yeni bir okul açıldı", "Köyün nüfusu arttı", "Köye fabrika kuruldu"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_09.svg", "ç",
           "Doğal bir olay, zincirleme olarak insanların yaşamını değiştirebilir.", "Kuraklıkta yeterli su olmadığı için ürünler azalır; ürün azalınca çiftçilerin geliri düşer. Cevap A.",
           {"B": "Okul açılması gelir kaybını açıklamaz.", "C": "Nüfus artışı göçle çelişir.", "D": "Fabrika gelir kaybını açıklamaz."}, cizim=cz("akış şeması", "4 aşama, 2. boş", "kod (svg)")))

S.append(Q("Bir ilde yeni bir maden ocağı açılmıştır.\n\nBu değişimin sonuçları arasında aşağıdakilerden hangisi <u>yer almaz</u>?",
           ["İlde yeni iş imkânlarının doğması", "Madenin çevresindeki toprakların daha verimli hâle gelmesi", "Çevredeki bitki örtüsünün zarar görmesi", "Bölgede kamyon trafiğinin artması"], "B", "orta", "Tip3a", "olumsuz + bağlam", "metin", None, "c",
           "Madencilik iş imkânı sağlar ancak doğal çevreye zarar verebilir.", "Maden kazıları toprağı ve bitki örtüsünü bozar; toprağı verimli hâle getirmez. Cevap B.",
           {"A": "Madende çalışacak işçiler gerekir.", "C": "Kazılar bitki örtüsüne zarar verir.", "D": "Maden kamyonlarla taşınır."}, kok_tipi="olumsuz"))

G[f"{T}_11"] = tablo_svg(["Neden", "Sonuç"], [["1. Baraj yapıldı.", "a. Köye ulaşım kolaylaştı."], ["2. Ağaçlar kesildi.", "b. Hava kirlendi."], ["3. Fabrika kuruldu.", "c. Tarlalar sulandı."], ["4. Yol yapıldı.", "d. Erozyon arttı."]], genis=[460, 540], ust="Nedenler ve sonuçlar")
S.append(Q("Tabloda çevredeki bazı değişimlerin nedenleri ve sonuçları karışık olarak verilmiştir.\n\nNedenler ile sonuçlar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["1-a, 2-d, 3-b, 4-c", "1-c, 2-b, 3-d, 4-a", "1-c, 2-d, 3-a, 4-b", "1-c, 2-d, 3-b, 4-a"], "D", "orta", "Tip2c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_11.svg", "ç",
           "Her değişimin kendine özgü sonuçları vardır.", "Baraj sulamayı (1-c), ağaç kesimi erozyonu (2-d), fabrika kirliliği (3-b), yol ulaşımı (4-a) sağlar. Cevap D.",
           {"A": "Baraj sulamayla, yol ulaşımla ilgilidir.", "B": "Ağaç kesimi erozyona, fabrika kirliliğe yol açar.", "C": "Fabrika kirliliğe, yol ulaşıma yol açar."}, cizim=cz("tablo", "4 neden, 4 sonuç", "kod (svg)")))

G[f"{T}_12"] = balonlar([("Ali", "Kentimize yapılan köprünün sadece olumlu sonuçları oldu.", dict(giysi=PAL[0])),
                         ("Zeynep", "Köprü ulaşımı kolaylaştırdı ama yapımı sırasında kıyıdaki doğal alanlar zarar gördü.", dict(kiz=True, giysi=PAL[2]))])
S.append(Q("Görselde iki öğrencinin, kentlerine yapılan köprüyle ilgili yorumları verilmiştir.\n\nHangi öğrencinin yorumu değişimi daha doğru sorgulamaktadır? Neden?",
           ["Ali'nin; çünkü köprüler hiçbir zaman çevreye zarar vermez.", "Ali'nin; çünkü değişimin sadece bir yönüne bakmıştır.", "Zeynep'in; çünkü değişimin hem olumlu hem olumsuz yönünü düşünmüştür.", "Zeynep'in; çünkü köprünün hiç yapılmaması gerektiğini söylemiştir."], "C", "orta", "Tip3c", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_12.svg", "c",
           "Bir değişim sorgulanırken olumlu ve olumsuz sonuçları birlikte ele alınmalıdır.", "Zeynep hem ulaşımın kolaylaştığını (olumlu) hem de doğal alanların zarar gördüğünü (olumsuz) belirtmiştir. Cevap C.",
           {"A": "Köprüler çevreye zarar verebilir.", "B": "Tek yöne bakmak doğru sorgulama değildir.", "D": "Zeynep köprünün yapılmaması gerektiğini söylememiştir."}, cizim=cz("konuşma balonları", "2 öğrenci", "kod (svg)")))

G[f"{T}_13"] = sutun_grafik("Bir gölün yüzölçümü (km²)", ["1990", "2000", "2010", "2020"], [120, 100, 75, 50], eksen="Yüzölçümü (km²)", ymax=140, adim=20)
S.append(Q("Grafikte bir gölün yüzölçümünün yıllara göre değişimi verilmiştir. Bu dönemde gölün çevresindeki tarlaların sayısı artmış ve göl suyu sulamada kullanılmıştır.\n\nGrafiğe göre göl 1990'dan 2020'ye kadar kaç km² küçülmüştür?",
           ["50", "60", "70", "80"], "C", "orta", "Tip5c", "grafikli + bağlam", "grafik", f"gorseller/{T}_13.svg", "b",
           "Su kaynaklarının aşırı kullanılması göllerin küçülmesine yol açabilir.", "1990'da 120, 2020'de 50 km²'dir. 120 − 50 = 70. Cevap C.",
           {"A": "50, 2020'deki yüzölçümüdür.", "B": "120 − 50 = 70'tir.", "D": "120 − 50 = 70'tir."}, cizim=cz("sütun grafiği", "120, 100, 75, 50", "kod (svg)")))

yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
